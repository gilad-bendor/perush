#!/usr/bin/env python3
"""prakrit_tools.py – the corpus tool of `כתבי-הפראקריט/`. First text: the Ācārāṅga, Book I; one KEY per lecture: A1 … A6, A8, A9 (the seventh is lost).

Usage (from any directory; REF = a lesson `1.2`, a section `1.2.4`, an entry `1.2.4c`, a range `1.2.1a-1.2.4c`, or a KEY):
    python3 -I -B prakrit_tools.py base               # rebuild the local base.tsv from GRETIL's file + the committed base-build.tsv (after sources_sync fetch)
    python3 -I -B prakrit_tools.py units              # keys, names, entries, how much is drafted
    python3 -I -B prakrit_tools.py skeleton KEY …     # a new annotated-KEY.rtl.md (never overwrites)
    python3 -I -B prakrit_tools.py lines REF          # each line, Schubring's glossary for its words, the lines like it + their Hebrew
    python3 -I -B prakrit_tools.py lines REF --blind  # the same without any Hebrew: for a reviewer's first reading
    python3 -I -B prakrit_tools.py word kheyanna …    # the word in Schubring's glossary and in Sheth's Prakrit dictionary (then: vedic_tools.py mw <Sanskrit>)
    python3 -I -B prakrit_tools.py conc 'kheyann'     # every line with that string (diacritics may be left out), with our Hebrew
    python3 -I -B prakrit_tools.py grep 'מעשה'         # our `>` lines (niqqud ignored)
    python3 -I -B prakrit_tools.py lexmap [KEY …]     # lemma → Hebrew and back, from the פירוק bullets: only the splits
    python3 -I -B prakrit_tools.py lex 'kamma'        # every Hebrew that one lemma got
    python3 -I -B prakrit_tools.py prefill KEY        # copy the Hebrew of drafted lines into the undrafted lines with the same Prakrit, and the litany with its element changed
    python3 -I -B prakrit_tools.py english 1.2        # Jacobi's lesson (1884); `german 1` = Schubring's lecture (1926) – ONLY after your own Hebrew is on disk
    python3 -I -B prakrit_tools.py verify KEY …|all [--strict]
    python3 -I -B prakrit_tools.py refrains           # every string of the F table: its copies and the deviant ones
    python3 -I -B prakrit_tools.py build | selftest

Labels: lecture.lesson.section + a letter per clause; the sections are Schubring's (= Jacobi's); a Roman section number is his count of a run of verses.
Names, fixed strings, reserved and gated words, traps, element words: read from `renderings.md`.
"""
import collections
import html
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "sources"
P1 = HERE / "1-אצאראנגה-ספר-א"
RAW, SPEC, BASE = SRC / "GRETIL" / "ayarangu.htm", P1 / "base-build.tsv", SRC / "GRETIL" / "ayaranga-base.tsv"
SCH = SRC / "Schubring-1910--Acaranga-Sutra"
UNDRAFTED = "טרם תורגם"
ALL = ["A1", "A2", "A3", "A4", "A5", "A6", "A8", "A9"]
NIQ = re.compile("[֑-ֽֿ-ׇ]")


def bare(s):
    return NIQ.sub("", unicodedata.normalize("NFC", s))


def fold(s):
    """Prakrit without diacritics, punctuation or case (a hyphen joins, an elision mark is dropped)."""
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[^a-z ]", " ", re.sub(r"['’]", "", s))).strip()


# ---- the base -----------------------------------------------------------------------------------------------------------
def cmd_base():
    """base-build.tsv: label, v(erse) / p(rose), page.line, the entry it repeats, then ranges of the words of GRETIL's file (`268+7`) and repaired words (`=aṭṭe`)."""
    raw, out = html.unescape(re.sub("<[^>]*>", "", RAW.read_text(encoding="utf-8"))).split(), []
    for l in SPEC.read_text(encoding="utf-8").splitlines():
        lab, kind, ref, rep, spec = l.split("\t")
        ws = []
        for x in spec.split():
            if x[0] == "=": ws.append(x[1:])
            else:
                a, n = map(int, x.split("+"))
                ws += raw[a:a + n]
        t = re.sub(r"(^|[\s(—,])`", r"\1‘", " ".join(ws).replace("Ō", "—")).replace("`", "’")
        out.append("\t".join((lab, kind, ref, rep, t)))
    BASE.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"{BASE.name}: {len(out)} entries, {sum(1 for x in out if x.split(chr(9))[3])} of them spelled-out repetitions")


_B = []


def base():
    if not _B:
        if not BASE.exists(): sys.exit("no base.tsv: run `python3 -I tools/sources_sync.py fetch --only GRETIL/ayarangu`, then `prakrit_tools.py base`")
        _B.extend(l.split("\t") for l in BASE.read_text(encoding="utf-8").splitlines())
    return _B


def key_of(lab):
    return "A" + lab[0]


def pick(ref):
    rows = base()
    if ref in ALL: return [r for r in rows if key_of(r[0]) == ref]
    if "-" in ref:
        a, b = ref.split("-")
        i = next(i for i, r in enumerate(rows) if r[0].startswith(a))
        j = max(j for j, r in enumerate(rows) if re.match(re.escape(b) + r"(\.|[a-z]|$)", r[0]))
        return rows[i:j + 1]
    return [r for r in rows if re.match(re.escape(ref) + r"(\.|[a-z]|$)", r[0])]


# ---- the dictionaries ---------------------------------------------------------------------------------------------------
_G = []


def glossary():
    """Schubring's glossary (our transcription): headword, Sanskrit, references, rest, the set of page.line it names."""
    if not _G and (SCH / "glossar.tsv").exists():
        for l in (SCH / "glossar.tsv").read_text(encoding="utf-8").splitlines():
            h, skt, refs, rest = l.split("\t")
            _G.append((h, skt, refs, rest, {f"{a}.{b}" for a, b in re.findall(r"(\d+),(\d+)(?!\d|\*)", refs + " " + rest)}))
    return _G


def span(row):
    """The page.line numbers that an entry covers (it may begin one line before or end two lines after its number)."""
    p, l = map(int, row[2].split("."))
    return {f"{p}.{n}" for n in range(l, l + 1 + len(row[4]) // 55 + 1)}


def gloss_line(row):
    ws, sp = fold(row[4]).split(), span(row)
    joined = " ".join(ws)
    for h, skt, refs, rest, at in glossary():
        f = fold(re.sub(r"^\d+ ", "", h))
        stem = f.rstrip("aiu") if len(f) > 3 else f
        named = at & sp
        hit = any(w == f or len(stem) > 2 and w.startswith(stem) for w in ws)
        forms = any(len(x) > 3 and fold(x) in joined for x in re.findall(r"[^\W\d_]+", rest)) if named else False
        if hit and (named or len(stem) > 3) or named and forms:
            yield f"{'★ ' if named else ''}{h} = {skt or '–'} {('| ' + rest[:330]) if rest else ''}"


DEVA = {"kh": "ख", "gh": "घ", "ch": "छ", "jh": "झ", "ṭh": "ठ", "ḍh": "ढ", "th": "थ", "dh": "ध", "ph": "फ", "bh": "भ", "k": "क", "g": "ग", "ṅ": "ङ", "c": "च", "j": "ज", "ñ": "ञ", "ṭ": "ट", "ḍ": "ड",
        "ṇ": "ण", "t": "त", "d": "द", "n": "न", "p": "प", "b": "ब", "m": "म", "y": "य", "r": "र", "l": "ल", "v": "व", "ś": "श", "ṣ": "ष", "s": "स", "h": "ह"}
VOW = {"a": ("अ", ""), "ā": ("आ", "ा"), "i": ("इ", "ि"), "ī": ("ई", "ी"), "u": ("उ", "ु"), "ū": ("ऊ", "ू"), "e": ("ए", "े"), "o": ("ओ", "ो"), "ṛ": ("ऋ", "ृ")}


def deva(w):
    out, i, cons = "", 0, False
    w = re.sub(r"ṅ(?=[kg])|ñ(?=[cj])|ṇ(?=[ṭḍ])|n(?=[td])|m(?=[pb])", "ṃ", w.lower())
    while i < len(w):
        c = w[i:i + 2] if w[i:i + 2] in DEVA else w[i]
        if c in DEVA: out, cons = out + ("्" if cons else "") + DEVA[c], True
        elif c in VOW: out, cons = out + VOW[c][1 if cons else 0], False
        elif c == "ṃ": out += "ं"
        i += len(c)
    return out


def cmd_word(ws):
    p = SRC / "Sheth-1928--Paia-sadda-mahannavo" / "2015.348701_djvu.txt"
    sheth = p.read_text(encoding="utf-8").splitlines() if p.exists() else []
    norm = lambda s: s.replace("न", "ण").replace("य", "").replace("°", "")
    for w in ws:
        print(f"== {w}")
        f = fold(w)
        for h, skt, refs, rest, _ in glossary():
            x = fold(re.sub(r"^\d+ ", "", h))
            if x == f or len(f) > 3 and (x.startswith(f) or f in fold(rest).split()): print(f"Schubring: {h} = {skt or '–'} {refs} {('| ' + rest[:900]) if rest else ''}")
        d, n = norm(deva(w)), 0
        for i, l in enumerate(sheth):
            m = re.match(r"\s*([ऀ-ॿ]+)", l)
            if m and norm(m[1]) == d and re.search(r"[\[(]|वि|पुं|न |त्री|सक|अक|अ ", l[:60]) and n < 6:
                n += 1
                print("Sheth: " + " / ".join(x.strip() for x in sheth[i:i + 6] if x.strip()))
        if not n: print(f"Sheth: nothing at a line's start for {deva(w)} (the OCR is fair: try the stem, ṇ for n, or grep)")


# ---- the annotated files ------------------------------------------------------------------------------------------------
def ann(key):
    return P1 / f"annotated-{key}.rtl.md"


def parse(key):
    p, out, cur, heads = ann(key), [], None, []
    for l in p.read_text(encoding="utf-8").splitlines() if p.exists() else []:
        if l.startswith("### "):
            cur = {"label": l[4:].strip(), "src": None, "heb": None, "body": [], "heads": heads}
            heads = []
            out.append(cur)
        elif l.startswith("## "): heads, cur = heads + [l[3:].strip()], None
        elif cur is not None:
            if cur["src"] is None and l.startswith("`"): cur["src"] = l.strip().strip("`")
            elif cur["heb"] is None and l.startswith(">"): cur["heb"] = l[1:].strip()
            elif l.strip(): cur["body"].append(l)
    return out


def hebrew():
    return {e["label"]: e["heb"] for k in ALL for e in parse(k) if e["heb"] and UNDRAFTED not in e["heb"]}


def cmd_lines(ref, blind):
    heb = {} if blind else hebrew()
    folded = [(r, set(fold(r[4]).split())) for r in base()]
    for row in pick(ref):
        lab, kind, pl, rep, text = row
        print(f"\n### {lab}  [{'verse' if kind == 'v' else 'prose'}, p. {pl}{', = ' + rep if rep else ''}]  {text}" + (f"\n    > {heb[lab]}" if lab in heb else ""))
        if rep: print("    (the edition abbreviates here; spelled out from its first copy)")
        else:
            for g in gloss_line(row): print("    " + g)
        ws, near = set(fold(text).split()), []
        for r, w in folded:
            if r[0] != lab and not r[3] and len(ws & w) >= max(2, 0.6 * len(ws | w)): near.append((len(ws & w) / len(ws | w), r))
        for s, r in sorted(near, key=lambda x: -x[0])[:6]: print(f"    {'=' if s == 1 else '~'} {r[0]} {r[4]}" + (f"  > {heb[r[0]]}" if r[0] in heb else ""))


def cmd_conc(rx):
    f, h = fold(rx), hebrew()
    for lab, _, _, rep, text in base():
        if f in fold(text) or re.search(rx, text): print(f"{lab}{' (=' + rep + ')' if rep else ''}: {text}  > {h.get(lab, '')}")


def cmd_english(ref):
    lec, _, les = ref.partition(".")
    t = (SRC / "Jacobi-1884--Gaina-Sutras-I" / "gainasutras01jacouoft_djvu.txt").read_text(encoding="utf-8")
    t = t[t.index("FIRST   LECTURE^"):]
    names = ["FIRST", "SECOND", "THIRD", "FOURTH", "FIFTH", "SIXTH", None, "SEVENTH", "EIGHTH"]
    a = re.search(names[int(lec) - 1] + r"\s+LECTURE", t).start()
    nx = [n for n in names[int(lec):] if n]
    m = re.search(nx[0] + r"\s+LECTURE", t[a + 20:]) if nx else re.search(r"SECOND\s+BOOK|BOOK\s+II", t[a + 20:])
    t = t[a:a + 20 + m.start()] if m else t[a:a + 60000]
    if les:  # the lesson headings are lost in the OCR: cut by the running heads, with a page more on each side
        at = {n: m.start() for m in reversed(list(re.finditer(r"LESSON\s+(\w)\.", t))) for n in [m[1].replace("I", "1")]}
        lo = 0 if les == "1" else at.get(les, 0)
        t = t[max(0, lo - 3000):min((v for n, v in at.items() if v > lo and n > les), default=len(t)) + 2500]
    print(re.sub(r"\n\s*\n+", "\n", t))


def cmd_german(lec):
    t = (SRC / "Schubring-1926--Worte-Mahaviras" / "wortemahvraskrit00unse_djvu.txt").read_text(encoding="utf-8")
    heads = ["1. Absage an das Werkzeug", "2. Welt-Besiegung", "3. Kalt und hei", "4. Rechtheit", "5. Welt-Erinnern", "6. Vom Fallenlassen", "8. Befreiung", "9. Die Überlieferung", "4, Verständigung"]
    n = "12345689".index(lec)
    a = t.index("\n" + heads[n]) if n else t.index(heads[0])
    print(re.sub(r"\n\s*\n+", "\n", t[a:t.index("\n" + heads[n + 1], a)]))


# ---- renderings.md: names, tables ---------------------------------------------------------------------------------------
W0, W1 = r"(?<![א-ת])ו?(?:ש|כש|מש|לכש)?[בלהמכ]?ה?", r"(?:י|יו|ו|ה|ך|ם|נו|ותיו|ותיה|ותיהם|יהם)?(?![א-ת])"
_T = {}


def tables():
    """`| F | Prakrit regex | Hebrew regex |` (a fixed string), `| R | Hebrew |` (never), `| G | Hebrew | Prakrit regex |` (gated), `| T | bare form |` (vocalize), `| E | element | Hebrew |` (the litany)."""
    if not _T:
        _T.update({k: [] for k in "FRGTE"})
        for l in (HERE / "renderings.md").read_text(encoding="utf-8").splitlines():
            m = re.match(r"\| ([FRGTE]) \| `([^`]+)` \|(?: `([^`]*)` \|)?", l)
            if m: _T[m[1]].append((m[2].replace("\\|", "|"), (m[3] or "").replace("\\|", "|")))
    return _T


def names():
    return {f"A{m[1]}": (m[2].strip(), m[3].strip()) for m in re.finditer(r"(?m)^\| A(\d) \| ([^|]+) \| ([^|]+) \|", (HERE / "renderings.md").read_text(encoding="utf-8"))}


def check_line(text, heb):
    out, t, h, raw, T = [], fold(text), re.sub(r"[\[\]⟨⟩*]", "", bare(heb)), unicodedata.normalize("NFC", heb), tables()
    hp = re.sub(r"\s+", " ", re.sub(r"[^א-ת׳״ ]", " ", h)).strip()
    out += [f"fixed string: /{src}/ needs `{he}`" for src, he in T["F"] if re.search(src, t) and not re.search(he, hp)]
    for he, _ in T["R"]:
        m = re.search(W0 + f"(?:{he})" + W1, h)
        if m: out.append(f"reserved: `{m[0].strip()}` never stands in a line")
    for he, src in T["G"]:
        m = re.search(W0 + f"(?:{he})" + W1, re.sub(r"\([^)]*\)", "", h))
        if m and not re.search(src, t): out.append(f"gated: `{m[0].strip()}` only for /{src}/")
    out += [f"trap: vocalize `{he}`" for he, _ in T["T"] if re.search(rf"(?<![א-ת֑-ׇ])(?:{he})(?![א-ת֑-ׇ])", raw)]
    out += [f"unbalanced {a}{b}" for a, b in ("[]", "()", "⟨⟩") if heb.count(a) != heb.count(b)] + (["an odd number of *"] if heb.count("*") % 2 else [])
    return out


# ---- writing ------------------------------------------------------------------------------------------------------------
def cmd_skeleton(keys):
    for key in keys:
        if ann(key).exists():
            print(f"{key}: exists, not overwritten")
            continue
        pra, heb = names()[key]
        out = [f"# אצ'אראנגה, ספר א, פרק {key[1:]}: {heb} ({pra}) – תרגום מוער", "", "---", ""]
        for r in pick(key): out += [f"### {r[0]}", f"`{r[4]}`", f"> {UNDRAFTED}", *([f"- **פירוק:** כמו ב־{r[3]}."] if r[3] else []), ""]
        ann(key).write_text("\n".join(out), encoding="utf-8")
        print(f"{key}: {len(pick(key))} entries")


def cmd_prefill(key):
    """Identical Prakrit takes the Hebrew already written; the litany of lecture 1 takes the earth's Hebrew with its element word changed (table E)."""
    els = {e: h for e, h in tables()["E"]}
    done, n = {}, 0
    for k in ALL:
        for e in parse(k):
            if e["heb"] and UNDRAFTED not in e["heb"]: done.setdefault(e["src"], e["heb"])
    lines = ann(key).read_text(encoding="utf-8").splitlines()
    for i, l in enumerate(lines):
        if l == f"> {UNDRAFTED}":
            src = lines[i - 1].strip("`")
            heb = done.get(src)
            for e, h in els.items():
                for form in ("satth", "kamma"):
                    s = src.replace(f"{e}-{form}", f"puḍhavi-{form}")
                    if not heb and s != src and s in done: heb = done[s].replace(els["puḍhavi"], h)
            if heb: lines[i], n = f"> {heb}", n + 1
    ann(key).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{key}: {n} lines filled – read each one in its place")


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
            if len(d[k]) > 1 and (d is b or len({stem(x) for x in d[k]}) > 1): print(f"{k}: " + " | ".join(f"{h} ({len(v)}: {', '.join(v[:4])})" for h, v in d[k].items()))


def cmd_lex(rx):
    d = collections.defaultdict(list)
    for lem, heb, lab in pairs(ALL):
        if re.search(fold(rx), fold(lem)): d[(lem, heb)].append(lab)
    for (lem, heb), v in sorted(d.items()): print(f"{lem}: {heb} ({len(v)}: {', '.join(v[:12])})")


def clean():
    out = [(P1 / "translation--intro.rtl.md").read_text(encoding="utf-8").rstrip(), ""]
    for key in ALL:
        es = [e for e in parse(key) if e["heb"] and UNDRAFTED not in e["heb"]]
        if not es: continue
        if key == "A8": out += ["## 7. ההבנה השלמה הגדולה (Mahā-parinnā)", "", "הפרק אבוד. נותר ממנו רק שמו.", ""]
        out += [f"## {key[1:]}. {names()[key][1]}", ""]
        les, sec, notes = None, None, []
        for e in es:
            m = re.match(r"(\d\.\d)\.([IVX]+|\d+)", e["label"])
            for h in e["heads"]: out += ["", f"### {h}", ""]
            if m[2] != sec and not e["heads"]: out.append("")
            les, sec = m[1], m[2]
            for l in e["body"]:
                if l.startswith("- **הערת שוליים:**"):
                    notes.append(f"[^{e['label']}]: {l[len('- **הערת שוליים:**'):].strip()}")
                    e["heb"] += f"[^{e['label']}]"
            out.append(f"**{e['label']}** {e['heb']}")
        out += [""] + [x for n in notes for x in (n, "")]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).rstrip() + "\n"


def cmd_verify(keys, strict):
    total, seen = 0, collections.defaultdict(lambda: collections.defaultdict(list))
    for key in keys:
        es, rows, probs, todo = parse(key), pick(key), [], 0
        if [e["label"] for e in es] != [r[0] for r in rows]: probs.append(f"the entries are not the base's labels, in order ({len(es)} / {len(rows)})")
        texts = {r[0]: r[4] for r in rows}
        for e in es:
            lab, heb = e["label"], e["heb"]
            probs += [f"{lab}: trap in the heading: vocalize `{he}`" for hd in e["heads"] for he, _ in tables()["T"] if re.search(rf"(?<![א-ת֑-ׇ])(?:{he})(?![א-ת֑-ׇ])", hd)]
            if e["src"] != texts.get(lab): probs.append(f"{lab}: the source line is not the base's")
            if not heb or UNDRAFTED in heb:
                todo += 1
                continue
            probs += [f"{lab}: {x}" for x in check_line(e["src"] or "", heb)]
            if not any(l.startswith("- **פירוק:**") for l in e["body"]): probs.append(f"{lab}: no פירוק bullet")
            seen[fold(e["src"] or "")][re.sub(r"[^א-ת ]", "", bare(heb)).strip()].append(lab)
        if todo and strict: probs.append(f"{todo} entries not drafted")
        for p in probs: print(f"  {key} {p}")
        total += len(probs)
        print(f"{key}: {len(rows) - todo}/{len(rows)} drafted, {len(probs)} problems")
    for k, d in seen.items():
        if len(d) > 1: print(f"  note: `{k}` – the same Prakrit, different Hebrew: " + " | ".join(f"{h} ({', '.join(v)})" for h, v in d.items()))
    p = P1 / "translation.rtl.md"
    if strict and (not p.exists() or p.read_text(encoding="utf-8") != clean()):
        print("  translation.rtl.md is not the current build")
        total += 1
    print(f"TOTAL {total} problems")
    return 1 if total else 0


def cmd_refrains():
    h = hebrew()
    for src, he in tables()["F"]:
        labs = [r[0] for r in base() if re.search(src, fold(r[4]))]
        bad = [l for l in labs if l in h and not re.search(he, re.sub(r"\s+", " ", re.sub(r"[^א-ת׳״ ]", " ", re.sub(r"[\[\]*]", "", bare(h[l])))))]
        print(f"{len(labs):3} copies, {sum(l in h for l in labs)} drafted, deviant: {', '.join(bad) or 'none'}  /{src}/")


def cmd_selftest():
    n = 0
    for m in re.finditer(r"(?m)^\| (ok|bad) \| ([^|]*) \| ([^|]+) \|", (HERE / "renderings.md").read_text(encoding="utf-8")):
        got = check_line(m[2], m[3].strip())
        assert bool(got) == (m[1] == "bad"), (m[0], got)
        n += 1
    assert n >= 10 and len(base()) == 1554 and len({r[0] for r in base()}) == 1554 and list(names()) == ALL
    assert fold("jass’ ee puḍhavi-satthaṃ") == "jass ee pudhavi sattham" and deva("parinnā") == "परिन्ना" and deva("jhāṇa") == "झाण"
    print(f"selftest: OK ({n} lines)")


def main(a):
    cmd, rest = (a[0] if a else ""), [x for x in a[1:] if not x.startswith("--")]
    keys = ALL if rest[:1] in ([], ["all"]) else rest
    if cmd == "base": cmd_base()
    elif cmd == "units":
        h = hebrew()
        for k in ALL: print(k, *names()[k], f"{len(pick(k))} entries, drafted {sum(r[0] in h for r in pick(k))}", sep=" · ")
    elif cmd == "skeleton": cmd_skeleton(keys)
    elif cmd == "lines": cmd_lines(rest[0], "--blind" in a)
    elif cmd == "word": cmd_word(rest)
    elif cmd == "conc": cmd_conc(rest[0])
    elif cmd == "grep": [print(f"{l}: {h}") for l, h in hebrew().items() if re.search(rest[0], bare(h))]
    elif cmd == "lexmap": cmd_lexmap(keys)
    elif cmd == "lex": cmd_lex(rest[0])
    elif cmd == "prefill": [cmd_prefill(k) for k in keys]
    elif cmd == "english": cmd_english(rest[0])
    elif cmd == "german": cmd_german(rest[0])
    elif cmd == "refrains": cmd_refrains()
    elif cmd == "verify": return cmd_verify(keys, "--strict" in a)
    elif cmd == "build":
        t = clean()
        (P1 / "translation.rtl.md").write_text(t, encoding="utf-8")
        print(f"translation.rtl.md: {len(re.findall(r'(?m)^[*][*]', t))} lines")
    elif cmd == "selftest": cmd_selftest()
    else: print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
