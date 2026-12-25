#!/usr/bin/env python3
"""pali_tools.py – the corpus tool of `הבודהיזם-הקדום/` (early Buddhism, Pali). First text: the Dhammapada, one KEY per chapter, D1 … D26.

Usage (from any directory; KEY = D1 … D26, or `all`; REF = a verse number `103` or a range `103-105`):
    python3 -I -B pali_tools.py convert                 # rebuild the two committed tables from the raw sources (rarely needed)
    python3 -I -B pali_tools.py sisters                 # fetch the Gāndhārī and Patna collections (local only; for `par`)
    python3 -I -B pali_tools.py units                   # keys, chapter names, verses, lines, how much is drafted
    python3 -I -B pali_tools.py skeleton KEY …          # a new annotated-KEY.rtl.md (never overwrites)
    python3 -I -B pali_tools.py lines REF|KEY           # each line, its variants, the PTS 1995 reading, every word in the dictionary, related lines + their Hebrew
    python3 -I -B pali_tools.py lines REF|KEY --blind   # the same without any Hebrew: for a reviewer's first reading
    python3 -I -B pali_tools.py comm REF|KEY            # the old Pali commentary's word glosses on each verse (rank 4; its stories left out)
    python3 -I -B pali_tools.py par REF|KEY             # the same verse in the Gāndhārī, Patna and Sanskrit collections
    python3 -I -B pali_tools.py word appamāda …         # DPD (form or lemma), then the PTS dictionary's article
    python3 -I -B pali_tools.py conc 'brāhmaṇ'          # every line with that Pali string (diacritics may be left out), with our Hebrew
    python3 -I -B pali_tools.py grep 'ערנות'            # our `>` lines (niqqud ignored)
    python3 -I -B pali_tools.py lexmap [KEY …]          # lemma → Hebrew and back, from the פירוק bullets: only the splits
    python3 -I -B pali_tools.py lex 'appamāda'          # every Hebrew that one lemma got
    python3 -I -B pali_tools.py english REF|KEY         # Sujato, Suddhāso (CC0), Müller 1881 – ONLY after your own Hebrew is on disk
    python3 -I -B pali_tools.py verify KEY …|all [--strict]
    python3 -I -B pali_tools.py build                   # translation.rtl.md
    python3 -I -B pali_tools.py selftest

Tables (committed): `sources/SuttaCentral/dhp-base.tsv` (label, chapter, text, variants, PTS) and `sources/DPD/dhp-lexicon.tsv` (form, entries).
Labels: verse + half-verse (`1a` = pādas 1–2, `1b` = 3–4, `1c` = 5–6). Names, fixed strings, reserved and gated words, traps: read from `renderings.md`.
"""
import collections
import csv
import difflib
import html
import json
import re
import sys
import unicodedata
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "sources"
SC = SRC / "SuttaCentral"
BASE, LEX = SC / "dhp-base.tsv", SRC / "DPD" / "dhp-lexicon.tsv"
P1 = "1-דהמפדה"
UNDRAFTED = "טרם תורגם"
SIZES = [20, 12, 11, 16, 16, 14, 10, 16, 13, 17, 11, 10, 12, 18, 12, 12, 14, 21, 17, 17, 16, 14, 14, 26, 23, 41]  # verses per chapter: the text's own closing count
ALL = [f"D{i}" for i in range(1, 27)]
NIQ = re.compile("[֑-ֽֿ-ׇ]")


def bare(s):
    return NIQ.sub("", unicodedata.normalize("NFC", s))


def fold(s):
    """Pali without diacritics, punctuation or case."""
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[^a-z ]", " ", s)).strip()


def rng(key):
    i = int(key[1:])
    a = sum(SIZES[:i - 1])
    return range(a + 1, a + SIZES[i - 1] + 1)


# ---- convert ------------------------------------------------------------------------------------------------------------
def words(t):
    return [w for w in re.sub(r"[^\wāīūṁṃṅñṭḍṇḷĀĪŪṬḌṆḶṀṂṄÑ ]", " ", t.replace("’", "").replace("'", "")).lower().replace("ṃ", "ṁ").split()]


def pts_verses():
    t = html.unescape(re.sub("<[^>]*>", "", (SRC / "GRETIL" / "dhampdou.htm").read_text(encoding="utf-8")))
    t = t[t.index("1. Yamakavagga"):]
    keep, note = [], False
    for l in t.splitlines():
        if re.match(r"-{20,}", l): note = True
        elif l.startswith("[page"): note = False
        elif not note and re.search(r"[a-zāīū]", l) and not re.search(r"^\s*(\d+\s+Dhammapada|\d+\. \w+vagga(\s+\d+)?|Dhammapada|\w+vaggo?\s+.*)\s*$", l):
            keep.append(l)
    out, buf = {}, []
    for l in keep:
        m = re.search(r"//\s*Dhp_(\d+)", l)
        buf.append(re.sub(r"\.?\d*\s*//.*$|/\s*$", "", l).strip())
        if m:
            out[int(m[1])] = re.sub(r"\d+ ?ḥ?|\w*bhāṇavāraṃ", " ", " ".join(buf))
            buf = []
    return out


def trivial(a, b):
    """Spelling only: vowel length, niggahīta, doubled consonants, word division."""
    f = lambda s: re.sub(r"(.)\1", r"\1", fold(s).replace(" ", "").replace("m", "n").replace("vy", "by"))
    return f(a) == f(b)


def cmd_convert():
    root, var = {}, {}
    for p in (SC / "dhp" / "root").glob("*.json"):
        root.update(json.loads(p.read_text(encoding="utf-8")))
    for p in (SC / "dhp" / "variant").glob("*.json"):
        var.update({k: v.strip() for k, v in json.loads(p.read_text(encoding="utf-8")).items() if v.strip()})
    verses = collections.defaultdict(dict)
    for k, t in root.items():
        t, m = t.strip(), re.match(r"dhp(\d+):(\d+)$", k)
        n, i = (int(m[1]), int(m[2])) if m else (0, 0)
        # left out: the commentary's story titles (:0…), chapter ends, the closing index (423:7-57), 416 printed a second time
        if i and not re.search(r"vaggo \w+\.$|bhāṇavāra", t):
            if not (n == 423 and i > 6 or n == 416 and i > 4):
                verses[n][i] = (t, var.get(k, ""))
    verses[208][2] = (verses[208].pop(1)[0] + " " + verses[208][2][0], "")  # "Tasmā hi—" stands before the verse and is no pāda of it
    verses[208] = {i - 1: x for i, x in verses[208].items()}
    pts, rows, forms, bad = pts_verses(), [], set(), []
    assert sorted(verses) == list(range(1, 424)) == sorted(pts), (len(verses), len(pts), sorted(set(range(1, 424)) - set(pts)))
    assert sum(SIZES) == 423
    for ch, key in enumerate(ALL, 1):
        for n in rng(key):
            v = verses[n]
            if len(v) not in (4, 6): bad.append((n, len(v)))
            ours, theirs, diff = words(" ".join(t for t, _ in v.values())), words(pts[n]), collections.defaultdict(list)
            pos = [i for i in sorted(v) for _ in words(v[i][0])]
            for op, i, j, k, l in difflib.SequenceMatcher(None, ours, theirs, autojunk=False).get_opcodes():
                a, b = " ".join(ours[i:j]), " ".join(theirs[k:l])
                if op != "equal" and not trivial(a, b):
                    diff[(pos[min(i, len(pos) - 1)] - 1) // 2].append(f"{a or '∅'} → {b or '∅'}")
            for h in range((len(v) + 1) // 2):
                ps = [v[i] for i in (2 * h + 1, 2 * h + 2) if i in v]
                rows.append((f"{n}{'abcd'[h]}", key, " | ".join(p[0] for p in ps), "; ".join(p[1] for p in ps if p[1]), "; ".join(diff.get(h, []))))
                forms.update(words(" ".join(p[0] for p in ps)))
    BASE.write_text("".join("\t".join(r) + "\n" for r in rows), encoding="utf-8")
    print(f"{len(verses)} verses, {sum(map(len, verses.values()))} pādas, {len(rows)} lines, {len(forms)} forms; not 4 or 6 pādas: {bad}; "
          f"lines where the PTS edition differs: {sum(1 for r in rows if r[4])}")
    dpd = {x["entry"]: x["definition"] for x in json.loads((SRC / "DPD" / "pli2en_dpd.json").read_text(encoding="utf-8"))}
    more, todo = {}, set(forms)
    while todo:  # a sandhi form brings its parts
        nxt = set()
        for f in todo:
            more[f] = [re.sub("</?b>", "", d) for d in dpd.get(f, [])]
            for d in more[f]:
                if re.fullmatch(r"[\w' ]+(\+ [\w' ]+)+", d):
                    nxt.update(w.strip().strip("'") for w in d.split("+"))
        todo = nxt - set(more)
    # the headword table: which sense DPD itself illustrates from the Dhammapada; the Sanskrit; the old commentary's gloss
    csv.field_size_limit(10 ** 9)
    head = {}
    for i in (1, 2, 3):
        lines = (SRC / "DPD" / f"dpd_headwords_part_{i:03d}.tsv").open(encoding="utf-8", newline="")
        rd = csv.reader(lines, delimiter="\t")
        if i == 1: cols = next(rd)
        for r in rd:
            if len(r) == len(cols) and r[0] != "id":
                d = dict(zip(cols, r))
                dhp = sorted({x for a in ("source_1", "source_2") for x in re.findall(r"^DHP ?(\d+)", d[a])}, key=int)
                gl = re.sub(r"\s+", " ", re.sub("<[^>]*>", "", d["commentary"])).strip(" -")
                head[d["lemma_1"]] = (d["sanskrit"], dhp, gl[:240] if dhp else "", d["grammar"])
    with LEX.open("w", encoding="utf-8") as f:
        for w in sorted(more):
            out = []
            for d in more[w]:
                m = re.match(r"([^:+]+): ", d)
                h = head.get(m[1]) if m else None
                if h:
                    d += (f" (Skt {h[0]})" if h[0] else "") + (f" ★Dhp {','.join(h[1])}" if h[1] else "") + (f" «{h[2]}»" if h[2] else "")
                out.append(re.sub(r"\s+", " ", d))
            f.write(w + "\t" + " ¦ ".join(out) + "\n")
    print(f"lexicon: {len(more)} forms, {sum(1 for w in more if not more[w])} not in DPD: {' '.join(w for w in sorted(more) if not more[w])[:1500]}")


def cmd_sisters():
    """The Gāndhārī and Patna collections from SuttaCentral's API → two local tables, one verse per line (editions under copyright: never committed)."""
    def get(path):
        return json.loads(urllib.request.urlopen(urllib.request.Request("https://suttacentral.net/api/" + path, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())
    out = {"gandhari": {}, "patna": collections.defaultdict(list)}
    for c in get("menu/gdhp")[0]["children"]:
        for m in re.finditer(r"id='jb(\d+)'[^>]*>Brough[^<]*</a>(.*?)</p>", (get(f"suttas/{c['uid']}/brough?lang=en")["root_text"] or {}).get("text") or "", re.S):
            out["gandhari"][int(m[1])] = [re.sub(r"\s*\n\s*", " / ", html.unescape(re.sub("<[^>]*>", "", m[2])).strip())]
    for c in get("menu/pdhp")[0]["children"]:
        for k, t in get(f"bilarasuttas/{c['uid']}/anandajoti")["root_text"].items():
            m = re.match(r"pdhp(\d+):[1-9]\d*$", k)
            if m: out["patna"][int(m[1])].append(re.sub("<[^>]*>", "", t).strip())
    assert (len(out["gandhari"]), len(out["patna"])) == (344, 414), "the number of verses changed: look at the site before overwriting"
    (SC / "other-dharmapadas").mkdir(exist_ok=True)
    for n, d in out.items():
        (SC / "other-dharmapadas" / f"{n}.tsv").write_text("".join(f"{k}\t{' '.join(d[k])}\n" for k in sorted(d)), encoding="utf-8")


# ---- reading ------------------------------------------------------------------------------------------------------------
_B = []


def base():
    if not _B:
        _B.extend(l.split("\t") for l in BASE.read_text(encoding="utf-8").splitlines())
    return _B


def vnum(label):
    return int(re.match(r"\d+", label)[0])


def pick(ref):
    if ref in ALL:
        return [r for r in base() if r[1] == ref]
    a, _, b = ref.partition("-")
    return [r for r in base() if int(a) <= vnum(r[0]) <= int(b or a)]


_L = {}


def lexicon():
    if not _L:
        for l in LEX.read_text(encoding="utf-8").splitlines():
            w, _, d = l.partition("\t")
            _L[w] = [x for x in d.split(" ¦ ") if x]
    return _L


def ann(key):
    return HERE / P1 / f"annotated-{key}.rtl.md"


def parse(key):
    """The entries of an annotated file: dict(label, src, heb, body, heads)."""
    p, out, cur, heads = ann(key), [], None, []
    for l in p.read_text(encoding="utf-8").splitlines() if p.exists() else []:
        if l.startswith("### "):
            cur = {"label": l[4:].strip(), "src": None, "heb": None, "body": [], "heads": heads}
            heads = []
            out.append(cur)
        elif l.startswith("## "):
            heads, cur = heads + [l[3:].strip()], None
        elif cur is not None:
            if cur["src"] is None and l.startswith("`"): cur["src"] = l.strip().strip("`")
            elif cur["heb"] is None and l.startswith(">"): cur["heb"] = l[1:].strip()
            elif l.strip(): cur["body"].append(l)
    return out


def hebrew():
    return {e["label"]: e["heb"] for k in ALL for e in parse(k) if e["heb"] and UNDRAFTED not in e["heb"]}


def related(label, text, heb):
    """Lines that share a pāda, or most of the words."""
    ps, ws, out = {fold(p) for p in text.split("|")}, set(fold(text).split()), []
    for r in base():
        if r[0] != label:
            q, w = {fold(p) for p in r[2].split("|")}, set(fold(r[2]).split())
            same = ps & q
            if same or len(ws & w) >= max(3, 0.6 * len(ws | w)):
                out.append((2 if ps == q else 1 if same else 0, r))
    return [f"{'=' if s == 2 else '½' if s else '~'} {r[0]} {r[2]}" + (f"  > {heb[r[0]]}" if r[0] in heb else "") for s, r in sorted(out, key=lambda x: -x[0])[:8]]


def cmd_lines(ref, blind):
    heb, lex, seen = {} if blind else hebrew(), lexicon(), set()
    for lab, key, text, var, pts in pick(ref):
        print(f"\n### {lab}  {text}")
        if var: print(f"    var. {var}")
        if pts: print(f"    PTS 1995: {pts}")
        todo = words(text)
        while todo:
            w = todo.pop(0)
            if w in seen:
                continue
            seen.add(w)
            ds = [d for d in lex.get(w, []) if not re.search(r"\(gram\)|: letter\.", d)]
            stars = [d for d in ds if re.search(rf"★Dhp [\d,]*\b{vnum(lab)}\b", d)]
            print(f"    {w}: " + ("; ".join(d[:260 if stars else 150] for d in (stars or ds)[:4]) or "— not in DPD") + (f" … +{len(ds) - 4}" if not stars and len(ds) > 4 else ""))
            for d in ds:
                if re.fullmatch(r"[\w' ]+(\+ [\w' ]+)+", d):
                    todo[:0] = [x.strip().strip("'") for x in d.split("+")]
        for x in related(lab, text, heb): print("    " + x)


def cmd_par(ref):
    par = json.loads((SC / "parallels.json").read_text(encoding="utf-8"))
    tabs = {n: dict(l.split("\t", 1) for l in (SC / "other-dharmapadas" / f"{n}.tsv").read_text(encoding="utf-8").splitlines()) for n in ("gandhari", "patna")
            if (SC / "other-dharmapadas" / f"{n}.tsv").exists()}
    uv = collections.defaultdict(list)
    for m in re.finditer(r'<l xml:id="Uv_([\d.]+?)[a-z]*">(.*?)</l>', (SRC / "GRETIL" / "sa_udAnavarga.xml").read_text(encoding="utf-8")):
        uv[m[1]].append(m[2])
    for n in dict.fromkeys(vnum(r[0]) for r in pick(ref)):
        print(f"\n== {n}  " + " ‖ ".join(r[2] for r in pick(str(n))))
        ids = {x for g in par if "parallels" in g for s in [g["parallels"]] if any(re.fullmatch(rf"~?dhp{n}", y) for y in s) for x in s}
        for x in sorted(ids):
            for rx, name, tab in ((r"#jb(\d+)$", "Gāndhārī", tabs.get("gandhari", {})), (r"#pdhp(\d+)$", "Patna", tabs.get("patna", {})), (r"#uv([\d.]+)$", "Udānavarga", uv)):
                m = re.search(rx, x)
                if m and m[1] in tab:
                    t = tab[m[1]]
                    print(f"  {'~' if x[0] == '~' else ''}{name} {m[1]}: {' '.join(t) if isinstance(t, list) else t}")
        print("  also: " + ", ".join(x for x in sorted(ids) if re.match(r"~?(snp|sn|an|mn|dn|ud|iti|thag|thig|ja|cp|mil)\d", x)))


def commentary():
    """verse → the commentary's paragraphs between the verse (or its group of verses) and the end of the lesson."""
    t = (SRC / "VRI--Dhammapada-commentary" / "s0502a.att.xml").read_text(encoding="utf-16")
    out, group, state = {}, [], "story"
    for rend, n, body in re.findall(r'<p rend="(\w+)"(?: n="([\d-]+)")?>(.*?)</p>', t, re.S):
        body = re.sub(r"\s+", " ", re.sub("<[^>]*>", "", re.sub(r'</?hi rend="bold">|(?<=.)</hi>', "", body))).strip()
        if rend == "hangnum":
            nums = [int(x) for x in re.findall(r"\d+", n or body)]
            group = (group if state == "verse" else []) + list(range(nums[0], nums[-1] + 1))
            state = "verse"
        elif rend == "bodytext" and state in ("verse", "gloss"):
            if re.search(r"^Desanā|^Gāthāpariyosāne", body):
                state = "story"
                continue
            state = "gloss"
            for g in group: out.setdefault(g, []).append(body)
        elif rend in ("centre", "subhead", "chapter"): state = "story"
    return out


def cmd_comm(ref):
    c, last = commentary(), None
    for n in dict.fromkeys(vnum(r[0]) for r in pick(ref)):
        g = c.get(n)
        print(f"\n== {n}  " + ("(with the verse before)" if g and g == last else "\n".join(x[:3000] for x in g or ["(nothing found)"])))
        last = g


def cmd_word(ws):
    ped = json.loads((SRC / "PTS-Pali-Dictionary" / "pli2en_pts.json").read_text(encoding="utf-8")) if (SRC / "PTS-Pali-Dictionary" / "pli2en_pts.json").exists() else []
    for w in ws:
        print(f"== {w}\nDPD: " + "\n     ".join(lexicon().get(w.lower(), []) or ["(not a form of the text)"]))
        for d in {x for ds in lexicon().values() for x in ds if re.match(rf"{re.escape(w)}( [\d.]+)?: ", x)}: print("     " + d)
        for x in ped:
            if re.sub(r"\W|\d", "", x["word"].lower()).replace("ŋ", "ṁ") == re.sub(r"\W", "", w.lower()):
                print("PTS: " + re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]*>", "", x["text"])))[:2500])


def cmd_conc(rx):
    r, h = re.compile(fold(rx) if rx.isalpha() or " " in rx else rx), hebrew()
    for lab, key, text, *_ in base():
        if r.search(fold(text)) or r.search(text): print(f"{key} {lab}: {text}  > {h.get(lab, '')}")


def cmd_english(ref):
    tr = {}
    for who in ("en-sujato", "en-suddhaso"):
        tr[who] = collections.defaultdict(list)
        for p in (SC / "dhp" / who).glob("*.json"):
            for k, t in json.loads(p.read_text(encoding="utf-8")).items():
                m = re.match(r"dhp(\d+):(\d+)$", k)
                if m and not (m[1] == "423" and int(m[2]) > 6): tr[who][int(m[1])].append((int(m[2]), t.strip()))
    mu = (SRC / "Mueller-1881--Dhammapada" / "pg2017.txt").read_text(encoding="utf-8")
    for n in dict.fromkeys(vnum(r[0]) for r in pick(ref)):
        print(f"\n== {n}")
        for who in tr: print(f"  {who[3:]}: " + " / ".join(t for _, t in sorted(tr[who][n])))
        m = re.search(rf"(?m)^\s*(?:\d+, )?{n}(?:, \d+)?\. (.*?)(?=\n\s*\n)", mu, re.S)
        print("  müller 1881: " + (re.sub(r"\s+", " ", m[1]) if m else "(joined with a neighbour)"))


# ---- writing ------------------------------------------------------------------------------------------------------------
def chapters():
    """KEY → (Pali name, Hebrew name), from renderings.md."""
    return {f"D{m[1]}": (m[2].strip(), m[3].strip()) for m in re.finditer(r"(?m)^\| D(\d+) \| ([^|]+) \| ([^|]+) \|", (HERE / "renderings.md").read_text(encoding="utf-8"))}


def cmd_skeleton(keys):
    for key in keys:
        if ann(key).exists():
            print(f"{key}: exists, not overwritten")
            continue
        pali, heb = chapters()[key]
        out = [f"# דהמפדה, פרק {key[1:]}: {heb} ({pali}) – תרגום מוער", "", "---", ""]
        for lab, _, text, *_ in pick(key):
            out += [f"### {lab}", f"`{text}`", f"> {UNDRAFTED}", ""]
        ann(key).write_text("\n".join(out), encoding="utf-8")
        print(f"{key}: {len(pick(key))} entries")


SEG = re.compile(r"`([^`]+)`((?:[^`\"]|\"(?!\)))*?)\(\"([^\"]+)\"\)")


def pairs(keys):
    for key in keys:
        for e in parse(key):
            for l in e["body"]:
                if l.startswith("- **פירוק:**"):
                    for form, mid, heb in SEG.findall(l):
                        m = re.search(r"\*([^*]+)\*", mid)
                        yield (m[1].strip() if m else form), bare(heb).strip(" ,.;:!?–"), e["label"]


def stem(h):
    return re.sub(r"^[והבלמכש]+(?=..)|(?<=..)(ים|ות|יו|ו|ה|ת|י|ם|ן|ך)$", "", h)


def cmd_lexmap(keys):
    a, b = (collections.defaultdict(lambda: collections.defaultdict(list)) for _ in "ab")
    for lem, heb, lab in pairs(keys):
        a[lem][heb].append(lab)
        b[heb][lem].append(lab)
    for title, d in (("lemma → Hebrew", a), ("Hebrew → lemma", b)):
        print(f"==== {title}: more than one")
        for k in sorted(d, key=lambda k: -len(d[k])):
            if len(d[k]) > 1 and (d is b or len({stem(x) for x in d[k]}) > 1):
                print(f"{k}: " + " | ".join(f"{h} ({len(v)}: {', '.join(v[:4])})" for h, v in d[k].items()))


def cmd_lex(rx):
    d = collections.defaultdict(list)
    for lem, heb, lab in pairs(ALL):
        if re.search(rx, lem) or re.search(fold(rx), fold(lem)): d[(lem, heb)].append(lab)
    for (lem, heb), v in sorted(d.items()): print(f"{lem}: {heb} ({len(v)}: {', '.join(v[:12])})")


# ---- verify: the tables of renderings.md ---------------------------------------------------------------------------------
W0, W1 = r"(?<![א-ת])ו?(?:ש|כש|מש|לכש)?[בלהמכ]?ה?", r"(?:י|יו|ו|ה|ך|ם|נו|ותיו|ותיה|ותיהם|יהם)?(?![א-ת])"
_T = {}


def tables():
    """`| F | source regex | Hebrew regex |`, `| R | Hebrew | – |` (never), `| G | Hebrew | source regex |` (gated), `| T | bare form | why |` (traps)."""
    if not _T:
        _T.update({k: [] for k in "FRGT"})
        for l in (HERE / "renderings.md").read_text(encoding="utf-8").splitlines():
            m = re.match(r"\| ([FRGT]) \| `([^`]+)` \| ?(?:`([^`]*)` |(?:[^|]|(?<=\\)\|)*)\|", l)
            if m: _T[m[1]].append((m[2].replace("\\|", "|"), (m[3] or "").replace("\\|", "|")))
    return _T


def check_line(label, text, heb):
    out, t, h, raw = [], fold(text), re.sub(r"[\[\]⟨⟩*]", "", bare(heb)), unicodedata.normalize("NFC", heb)
    hp = re.sub(r"\s+", " ", re.sub(r"[^א-ת־׳״ ]", " ", h)).strip()
    T = tables()
    for src, he in T["F"]:
        if re.search(src, t) and not re.search(he, hp): out.append(f"fixed string: /{src}/ needs `{he}`")
    for he, _ in T["R"]:
        m = re.search(W0 + f"(?:{he})" + W1, h)
        if m: out.append(f"reserved: `{m[0].strip()}` never stands in a line")
    if re.search(r"\bma\b|^ma[a-z]*(etha|ittha)", t) and " אל " in " " + re.sub(r"[^א-ת֑-ׇ ]", " ", raw) + " ": out.append("trap: is `אל` here the prohibition `אַל` (Pali mā)? write `אַל`, or `אֶל`")
    for he, src in T["G"]:
        m = re.search(W0 + f"(?:{he})" + W1, re.sub(r"\([^)]*\)", "", h))  # an added word needs no licence
        if m and not re.search(src, t): out.append(f"gated: `{m[0].strip()}` only for /{src}/")
    for he, _ in T["T"]:
        if re.search(rf"(?<![א-ת֑-ׇ])(?:{he})(?![א-ת֑-ׇ])", raw): out.append(f"trap: vocalize `{he}`")
    for a, b in ("[]", "()", "⟨⟩"):
        if heb.count(a) != heb.count(b): out.append(f"unbalanced {a}{b}")
    if heb.count("*") % 2 or heb.count('"') % 2 and '"' not in text: out.append("an odd number of * or \"") if heb.count("*") % 2 else None
    return out


def clean():
    d, ch = HERE / P1, chapters()
    out = [(d / "translation--intro.rtl.md").read_text(encoding="utf-8").rstrip(), ""]
    for key in ALL:
        es = [e for e in parse(key) if e["heb"] and UNDRAFTED not in e["heb"]]
        if not es:
            continue
        out += [f"## {key[1:]}. {ch[key][1]}", ""]
        prev, notes = None, []
        for e in es:
            if prev and vnum(e["label"]) != prev: out.append("")
            prev = vnum(e["label"])
            for l in e["body"]:
                if l.startswith("- **הערת שוליים:**"):
                    notes.append(f"[^{e['label']}]: {l[len('- **הערת שוליים:**'):].strip()}")
                    e["heb"] += f"[^{e['label']}]"
            out.append(f"**{e['label']}** {e['heb']}")
        out += [""] + ([x for n in notes for x in (n, "")])
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).rstrip() + "\n"


def cmd_verify(keys, strict):
    total, seen = 0, collections.defaultdict(lambda: collections.defaultdict(list))
    for key in keys:
        es, rows, probs, todo = parse(key), pick(key), [], 0
        if [e["label"] for e in es] != [r[0] for r in rows]: probs.append(f"the entries are not the base's labels, in order ({len(es)} / {len(rows)})")
        texts = {r[0]: r[2] for r in rows}
        for e in es:
            lab, heb = e["label"], e["heb"]
            probs += [f"{lab}: trap in the heading: vocalize `{he}`" for hd in e["heads"] for he, _ in tables()["T"] if re.search(rf"(?<![א-ת֑-ׇ])(?:{he})(?![א-ת֑-ׇ])", hd)]
            if e["src"] != texts.get(lab): probs.append(f"{lab}: the source line is not the base's")
            if not heb or UNDRAFTED in heb:
                todo += 1
                continue
            probs += [f"{lab}: {x}" for x in check_line(lab, e["src"] or "", heb)]
            if not any(l.startswith("- **פירוק:**") for l in e["body"]): probs.append(f"{lab}: no פירוק bullet")
            seen[fold(e["src"] or "")][re.sub(r"[^א-ת ]", "", bare(heb)).strip()].append(lab)
        if todo and strict: probs.append(f"{todo} entries not drafted")
        for p in probs: print(f"  {key} {p}")
        total += len(probs)
        print(f"{key}: {len(rows) - todo}/{len(rows)} drafted, {len(probs)} problems")
    for k, d in seen.items():
        if len(d) > 1: print(f"  note: `{k}` – the same Pali, different Hebrew: " + " | ".join(f"{h} ({', '.join(v)})" for h, v in d.items()))
    p = HERE / P1 / "translation.rtl.md"
    if strict and (not p.exists() or p.read_text(encoding="utf-8") != clean()):
        print("  translation.rtl.md is not the current build")
        total += 1
    print(f"TOTAL {total} problems")
    return 1 if total else 0


def cmd_selftest():
    n = 0
    for m in re.finditer(r"(?m)^\| (ok|bad) \| ([^|]*) \| ([^|]+) \|", (HERE / "renderings.md").read_text(encoding="utf-8")):
        got = check_line("0", m[2], m[3].strip())
        assert bool(got) == (m[1] == "bad"), (m[0], got)
        n += 1
    assert n >= 10 and sum(SIZES) == 423 and len(chapters()) == 26 and len({vnum(r[0]) for r in base()}) == 423
    assert trivial("sammantīdha", "sammant idha") and not trivial("ajjhagā", "ajjhagū taṁ")
    print(f"selftest: OK ({n} lines)")


def main(a):
    cmd, rest = (a[0] if a else ""), [x for x in a[1:] if not x.startswith("--")]
    keys = ALL if rest[:1] in ([], ["all"]) else rest
    if cmd == "convert": cmd_convert()
    elif cmd == "sisters": cmd_sisters()
    elif cmd == "units":
        for k in ALL: print(k, *chapters()[k], f"verses {rng(k)[0]}–{rng(k)[-1]}", f"{len(pick(k))} lines, drafted {sum(1 for r in pick(k) if r[0] in hebrew())}", sep=" · ")
    elif cmd == "skeleton": cmd_skeleton(keys)
    elif cmd == "lines": cmd_lines(rest[0], "--blind" in a)
    elif cmd == "par": cmd_par(rest[0])
    elif cmd == "comm": cmd_comm(rest[0])
    elif cmd == "word": cmd_word(rest)
    elif cmd == "conc": cmd_conc(rest[0])
    elif cmd == "english": cmd_english(rest[0])
    elif cmd == "grep": [print(f"{l}: {h}") for l, h in hebrew().items() if re.search(rest[0], bare(h))]
    elif cmd == "lexmap": cmd_lexmap(keys)
    elif cmd == "lex": cmd_lex(rest[0])
    elif cmd == "verify": return cmd_verify(keys, "--strict" in a)
    elif cmd == "build":
        t = clean()
        (HERE / P1 / "translation.rtl.md").write_text(t, encoding="utf-8")
        print(f"translation.rtl.md: {len(re.findall(r'(?m)^[*][*]', t))} lines")
    elif cmd == "selftest": cmd_selftest()
    else: print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
