#!/usr/bin/env python3
"""Tools of the Old Persian corpus (`כתבי-המלכים-הפרסיים/`, Round 16 run 3). Run with python3 -I -B from any folder.

A thin layer over ../הסיודוס/hesiod_tools.py (its `verify` and files), which reads its module globals: this file puts the
Old Persian base, tables and checks in their place.

    persian_tools.py units                       the texts (KEYs), folder, number of units
    persian_tools.py brief KEY [FROM [TO]] [--blind]   per unit: the text; its words (lemma, gloss, parse); --blind: no Hebrew at all
    persian_tools.py compile KEY DRAFT           a draft (`## heading @§`, `### label`, `> Hebrew`, bullets) -> entries of
                                                 annotated-KEY.rtl.md; a unit left out is copied from an identical one
    persian_tools.py rank3 KEY §                 the modern English (Livius) of a § : refused until the § is compiled
    persian_tools.py verify [KEY...] [--strict]  the checks of hesiod_tools.py, and: brackets, the stems of hebrew.tsv, misheard words
    persian_tools.py build [KEY...]              translation-KEY.rtl.md and each project's translation.rtl.md
    persian_tools.py control                     base.tsv against TITUS, word by word (needs ../sources/TITUS/apers/)
    persian_tools.py repiruk [KEY...]            the source lines and פירוק bullets anew, after a change in the tables
    persian_tools.py grep REGEX [--all] | lemma REGEX | lexmap [REGEX] | gates | selftest

Base: base.tsv (key, label, line, words, text): the words and brackets of Tolman 1908, in today's spelling; corrections.tsv names
every place where it does not print what he prints. `@TITUS`: a unit that no public-domain edition has whole; its words are read
from ../sources/TITUS/apers/units-local.tsv (git-ignored) and are never printed into a committed file. lexicon.tsv: lemma, gloss, forms with their parse (ours). hebrew.tsv: lemma, Hebrew, required stems.
renderings.md: 3.1 (names), 7 (reserved, traps), 8 (formulas), 10 (self-test).
"""
import functools
import html
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
SRC = os.path.join(ROOT, "sources")
LOCAL = os.path.join(SRC, "TITUS", "apers", "units-local.tsv")
sys.path[:0] = [os.path.join(ROOT, "הסיודוס"), os.path.join(ROOT, "tools")]
import hesiod_tools as H  # noqa: E402

P1, P2, P3, P4 = "1-כתובת-ביסותון", "2-כתובות-דריוש", "3-כתובות-אחשורוש", "4-המלכים-האחרונים"
# KEY: (project, Hebrew title, siglum, the page of Livius)
TEXTS = {
    "DB": (P1, "כתובת דריוש בביסותון", "DB", "behistun-persian-text"),
    "DC": (P1, "הכתובות הקטנות שליד הדמויות בביסותון", "DBb–k", "behistun-persian-text"),
    "NA": (P2, "נקש־י־רוסתם, על הקבר (DNa)", "DNa", "dna"),
    "NB": (P2, "נקש־י־רוסתם, ליד הפתח (DNb)", "DNb", "dnb"),
    "NC": (P2, "שני נושאי הכלים (DNc, DNd)", "DNc–d", "dnc"),
    "NE": (P2, "נושאי הכיסא (DNe)", "DNe", "dne"),
    "PD": (P2, "פרספוליס, הקיר הדרומי (DPd)", "DPd", "dpd"),
    "PE": (P2, "פרספוליס, הקיר הדרומי (DPe)", "DPe", "dpe"),
    "PH": (P2, "לוחות הזהב והכסף (DPh)", "DPh", "dph"),
    "SE": (P2, "שושן (DSe)", "DSe", "dse"),
    "SF": (P2, "שושן, בניין הארמון (DSf)", "DSf", "dsf"),
    "SA": (P2, "פסל דריוש (DSab)", "DSab", "dsab"),
    "ZC": (P2, "אסטלת התעלה (DZc)", "DZc", "dzc"),
    "XA": (P3, "שער כל הארצות (XPa)", "XPa", "xpa"),
    "XF": (P3, "אחשורוש ואחיו (XPf)", "XPf", "xpf"),
    "XH": (P3, "כתובת הדיווים (XPh)", "XPh", "xph"),
    "XL": (P3, "מידותיו של המלך (XPl)", "XPl", "xpl"),
    "XV": (P3, "ואן (XV)", "XV", "xv"),
    "DH": (P4, "דריוש השני, אחמתא (D²Ha)", "D2Ha", "d2ha"),
    "AS": (P4, "ארתחששתא השני, שושן (A²Sa)", "A2Sa", "a2sa"),
}


def fold(s):
    s = unicodedata.normalize("NFD", (s or "").lower().replace("ϑ", "th"))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s=*-]", "", s)).strip()


def tsv(name):
    for l in open(os.path.join(HERE, name), encoding="utf-8"):
        if l.strip() and not l.startswith("#"):
            yield l.rstrip("\n").split("\t")


@functools.lru_cache(None)
def lexicon():
    out = {}
    for lem, gloss, forms in tsv("lexicon.tsv"):
        for f in re.split(r" ; ?", forms):
            k, _, par = f.strip().partition(" ")
            if k:
                out.setdefault(k.strip("?"), []).append((lem, gloss, par))
    return out


@functools.lru_cache(None)
def hebrew():
    return {r[0]: (r[1], r[2] if len(r) > 2 else "") for r in tsv("hebrew.tsv")}


NUM = {"I": 1, "II": 2, "V": 5, "VII": 7, "VIII": 8, "IX": 9, "X": 10, "XII": 12, "XIII": 13, "XIV": 14, "XV": 15, "XVIII": 18, "XIX": 19,
       "XX": 20, "XXII": 22, "XXIII": 23, "XXV": 25, "XXVI": 26, "XXVII": 27, "XL": 40}


def parse_words(text):
    out, toks = [], text.split()
    for i, t in enumerate(toks):
        f = t.replace("(?)", "").strip("[]")
        w = {"form": f, "lost": t.startswith("["), "unsure": "(?)" in t}
        if "..." in f:
            w.update(lemma="…", gloss="broken", postag="", parse="broken")
        elif f in NUM:
            w.update(lemma=str(NUM[f]), gloss="numeral", postag="numeral", parse="numeral")
        else:
            c = lexicon().get(f, [("?", "?", "?")])
            nxt = toks[i + 1].strip("[]") if i + 1 < len(toks) else ""
            if f == "jatā" and len(c) > 1:  # "smite!" / "a smiter": before biyā it is the noun
                c = [x for x in c if (x[0] == "jantar-") == (nxt == "biyā")]
            if f == "martiya" and nxt in ("nāma", "adurujiya"):  # DB 22, 52, DBf: the man named Martiya
                c = [("Martiya", "name of a man", "nom sg")]
            w.update(lemma=c[0][0], gloss=c[0][1], postag=c[0][2], parse=f"'{c[0][1]}' {c[0][2]}")
        out.append(w)
    return out


@functools.lru_cache(None)
def base():
    loc = {}
    if os.path.exists(LOCAL):
        for l in open(LOCAL, encoding="utf-8"):
            k, lab, _, t = l.rstrip("\n").split("\t")
            loc[(k, lab)] = t
    out = {}
    for k, lab, line, n, text in list(tsv("base.tsv"))[1:]:
        full = loc.get((k, lab), "") if text == "@TITUS" else text
        shown = f"{TEXTS[k][2]} {line} (TITUS)" if text == "@TITUS" else text
        out.setdefault(k, []).append({"label": lab, "line": line, "text": shown if text != "@TITUS" else f"{shown} § {lab}", "src": full,
                                      "local": text == "@TITUS", "mark": "", "words": parse_words(full), "n": int(n)})
    return out


def rows(key):
    return base()[key]


def is_name(w):
    return any(w["lemma"] == x for x in raw_names())


@functools.lru_cache(None)
def raw_names():
    return {c[0]: c for c in H._table("3.1") if len(c) > 2 and c[1].startswith("`")}


_FLAT = {}


def flat(s):
    if not _FLAT:
        for k in base():
            for r in rows(k):
                _FLAT[r["text"]] = fold(re.sub(r"[\[\]]|\(\?\)", "", r["src"]))
    return _FLAT[s] if s in _FLAT else fold(s)


def license_text(key, lab):
    r = H.row(key, lab)
    return "" if not r else flat(r["text"]) + " | " + fold(" ".join(w["lemma"] for w in r["words"]))


def bt(c):
    return c.strip().strip("`")


@functools.lru_cache(None)
def names(key=None):
    return [(fold(lm), bt(c[1]), H.strip_marks(bt(c[1])), c[2] == "★", False) for lm, c in raw_names().items()]


@functools.lru_cache(None)
def formulas(key=None):
    return [(c[0], bt(c[1]), bt(c[2]), "") for c in H._table("8.") if re.fullmatch(r"F\d+", c[0])]


def load_gates():
    t = [c for c in H._table("7.1") if len(c) > 2 and c[0].startswith("`")]
    H.RESERVED[:] = [(H.W + "(?:" + bt(c[0]) + ")" + H.E, None if c[1] == "NEVER" else bt(c[1]), c[2]) for c in t]
    t = [c for c in H._table("7.2") if len(c) > 2 and c[0].startswith("`")]
    H.TRAPS[:] = [(H.RW + "(?:" + bt(c[0]) + ")" + H.RE_, bt(c[1]), c[2]) for c in t]


ALT = {"אחמני": ["אחמנים"], "יון": ["יוון", "יווני", "יוונים", "יונים", "יוני"], "הדו": ["הודו", "הודי", "הדי"], "בבל": ["בבלי", "בבלים"], "סכה": ["סכים", "סכי"], "מאכה": ["מאכים", "מאכי"], "סוגודה": ["סוגודי"],
       "כוש": ["כושי"], "פוט": ["פוטים"], "ספרדה": ["ספרדי", "ספרדים"], "ארמניה": ["ארמני"], "הריוה": ["הריוי"], "זרנכה": ["זרנכי"], "פרתוה": ["פרתוי", "פרתווי", "פרתווים"],
       "מרגו": ["מרגוי", "מרגווי", "מרגווים"], "עילם": ["עילמי", "עילמים"], "קארים": ["קארי"], "אסגרתה": ["אסגרתי"], "סכודרה": ["סכודרים"], "מצרים": ["מצרי", "מצריים"], "לבנון": []}
_has = H._heb_has


def heb_has(plain, h):
    p = H.strip_marks(h)
    one, q = plain.replace("וו", "ו"), p.replace("וו", "ו")
    return _has(plain, h) or _has(one, q) or any(_has(plain, a) for a in ALT.get(p, []))


_find = H._find_word


def find_word(heb, hp):
    return _find(heb, hp) or next((w for a in [hp.replace("וו", "ו")] + ALT.get(hp, []) for w in heb.split() if a in H.strip_marks(w).replace("וו", "ו") or a in H.strip_marks(w)), "")


HEB = [("adv", "תואר הפועל"), ("nom", "נושא"), ("acc", "מושא"), ("gen/dat", "קניין/ל־"), ("gen", "קניין"), ("abl", "מן"), ("loc", "ב־"), ("ins", "באמצעות"), ("voc", "פנייה"),
       ("impf", "עבר"), ("aor", "עבר"), ("pres", "הווה"), ("subj", "קוניונקטיב"), ("opt", "אופטטיב"), ("impv", "ציווי"), ("inj", "אינג׳ונקטיב"), ("perf", "פרפקט"), ("inf", "שם הפועל"),
       ("ptc", "בינוני"), ("mid", "מדיום"), ("pass", "סביל"), ("1sg", "1 יחיד"), ("2sg", "2 יחיד"), ("3sg", "3 יחיד"), ("1pl", "1 רבים"), ("2pl", "2 רבים"), ("3pl", "3 רבים"),
       ("3du", "3 זוגי"), ("sg", "יחיד"), ("pl", "רבים"), ("du", "זוגי")]


def heb_parse(tag):
    tag = re.sub(r"\([^)]*\)|\"[^\"]*\"", "", tag or "")
    t = [x for x in re.split(r"[\s/]+", tag) if x]
    s = [h for g, h in HEB if g in t or (g == "gen/dat" and "gen/dat" in tag)]
    cl = re.findall(r"=(\w+)", tag)
    if "gen/dat" in tag:
        s = [x for x in s if x != "קניין"]
    return " ".join(s) + (f" + =`{cl[0]}`" if cl else "")


def piruk(r):
    seg = []
    for w in r["words"]:
        n = raw_names().get(w["lemma"])
        he = bt(n[1]) if n else hebrew().get(w["lemma"], (w["lemma"] if w["gloss"] in ("numeral", "broken") else "?",))[0]
        par = heb_parse(w["postag"])
        seg.append(f"`{w['form']}` – {w['lemma']}" + (f", {par}" if par else "") + (" (המלה משוחזרת)" if w["lost"] else "") + f' ("{he}")')
    return "- **פירוק:** " + "; ".join(seg) + "."


_check = H.check_line


def check_line(key, lab, heb, body, out, first_seen=None):
    bad = _check(key, lab, heb, body, out, first_seen)
    r = H.row(key, lab)
    if not r or not r["words"]:
        return bad
    bare = re.sub(rf"[{H.NIQ}]", "", heb)
    plain = H.strip_marks(heb)
    if re.search(r"[א-ת]\[|\][א-ת]", bare):
        out.append(f"BRACKETS {key} {lab}: a bracket inside a Hebrew word\n    {heb}")
        bad += 1
    lost = any(w["lost"] for w in r["words"])
    if lost != ("[" in re.sub(r"\[\^[^\]]*\]", "", heb)) and "[היתר סוגריים" not in body:
        out.append(f"BRACKETS {key} {lab}: base and Hebrew differ in [ ]\n    {heb}\n    src: {r['src']}")
        bad += 1
    for w in r["words"]:
        rx = hebrew().get(w["lemma"], ("", ""))[1]
        if rx and not re.search(rx, plain) and f"[סטייה: {w['lemma']}" not in body:
            out.append(f"STEM {key} {lab}: {w['form']} ({w['lemma']} '{w['gloss']}'): none of {rx}\n    {heb}")
            bad += 1
    for lm, hv, hp, star, _ in names(key):
        if star and re.search(H.RW + re.escape(hp) + H.RE_, heb):
            out.append(f"UNVOCALIZED {key} {lab}: {hv} is always vocalized\n    {heb}")
            bad += 1
    for c in H._table("7.3"):
        m = re.search(H.RW + "(?:" + bt(c[0]) + ")" + H.RE_, heb) if c[0].startswith("`") and len(c) > 1 and c[1] and '/ `אֵל`' not in c[1] else None
        if m and f"[היתר מלכודת: {H.strip_marks(m.group(0))}" not in body:
            out.append(f"MISHEARD {key} {lab}: «{m.group(0)}» is heard as another word ({c[1]})\n    {heb}")
            bad += 1
    return bad


def brief(key, a=None, b=None, blind=False):
    allh = {} if blind else H.all_hebrew()
    for r in H._span(key, a, b):
        print(f"### {r['label']}  ({r['line']})\n{r['src'] or r['text']}")
        print(" | ".join(f"{w['form']}{' [lost, restored]' if w['lost'] else ''}{' [reading uncertain]' if w['unsure'] else ''}: {w['lemma']} {w['parse']}" for w in r["words"]))
        same = [(k, x["label"]) for k in base() for x in rows(k) if (k, x["label"]) != (key, r["label"]) and flat(x["text"]) == flat(r["text"]) and len(r["words"]) > 3]
        if same:
            print("  same words: " + ", ".join(f"{k} {l}" for k, l in same[:8]))
        if not blind and allh.get(key, {}).get(r["label"]):
            print("  → " + allh[key][r["label"]])


def pkey(r):
    return flat(r['text']), tuple(w['lost'] for w in r['words'])


def compile_draft(key, path):
    ap = H.annotated_path(key)
    os.makedirs(os.path.dirname(ap), exist_ok=True)
    old = open(ap, encoding="utf-8").read().rstrip("\n") if os.path.exists(ap) else f"# {TEXTS[key][1]} – תרגום מוער"
    have = set(re.findall(r"^### (\S+)$", old, re.M))
    ent, heads, cur, order = {}, {}, None, []
    for l in open(path, encoding="utf-8"):
        l = l.rstrip("\n")
        if m := re.match(r"^## (.*?)\s*@(\w+)$", l):
            heads[m.group(2)], cur = m.group(1), None
        elif m := re.match(r"^### (\S+)$", l):
            cur = m.group(1)
            ent[cur] = []
            order.append(cur)
        elif cur and l.strip():
            ent[cur].append(l)
    labs = [r["label"] for r in rows(key)]
    bad = [f"{x}: no such unit" for x in order if x not in labs] + [f"{x}: already compiled" for x in order if x in have]
    pool = {}
    for k in H.present_keys():
        hb, *_ = H.read_annotated(k)
        for r in rows(k):
            if hb.get(r["label"]):
                pool.setdefault(pkey(r), hb[r["label"]])
    for x in order:
        if x in labs and ent[x] and ent[x][0].startswith("> "):
            pool[pkey(H.row(key, x))] = ent[x][0][2:]
    for x in ent:  # Media is always vocalized; `מָדִי` "a Mede" is written so in the draft
        ent[x] = [re.sub(rf"(?<![{H.NIQ}א-ת])([ובלמהכש]?)מדי(?![{H.NIQ}א-ת])", r"\1מָדַי", y) if y.startswith("> ") else y for y in ent[x]]
    if bad or not order:
        sys.exit("\n".join(bad) or "empty draft")
    secs = [x.split(".")[0] for x in order]
    i0 = next(i for i, x in enumerate(labs) if x.split(".")[0] == secs[0])
    i1 = max(i for i, x in enumerate(labs) if x.split(".")[0] == secs[-1])
    out, copied = [], []
    for r in rows(key)[i0:i1 + 1]:
        lab, sec = r["label"], r["label"].split(".")[0]
        e = ent.get(lab)
        if not e:
            if pkey(r) not in pool:
                bad.append(f"{lab}: not in the draft, and no identical unit: {r['src']}")
                continue
            e = ["> " + re.sub(r"\[\^[^\]]*\]", "", pool[pkey(r)])]
            copied.append(lab)
        if sec in heads:
            out += ["", f"## {heads.pop(sec)}"]
        out += ["", f"### {lab}", f"`{r['text']}`", e[0]] + ([] if r["local"] else [piruk(r)]) + e[1:]
    if bad:
        sys.exit("\n".join(bad) + "\nnothing written")
    open(ap, "w", encoding="utf-8").write(old + "\n" + "\n".join(out) + "\n")
    print(f"{key}: {len(order)} written, {len(copied)} copied: {' '.join(copied)}")


def repiruk(keys):
    """Write the source line and the פירוק of every entry anew from base.tsv, lexicon.tsv, hebrew.tsv (none for a TITUS text)."""
    for key in keys or H.present_keys():
        ap, r, out = H.annotated_path(key), None, []
        for l in open(ap, encoding="utf-8").read().split("\n"):
            if m := re.match(r"^### (\S+)$", l):
                r = H.row(key, m.group(1))
            elif l.startswith("## "):
                r = None
            if l.startswith("- **פירוק:**"):
                continue
            if r and l.startswith("`"):
                l = f"`{r['text']}`"
            out.append(l)
            if r and l.startswith("> ") and not r["local"]:
                out.append(piruk(r))
        open(ap, "w", encoding="utf-8").write("\n".join(out))


def rank3(key, sec):
    a = H.read_annotated(key)
    if not a or not any(x.split(".")[0] == sec for x in a[1]):
        sys.exit(f"{key} § {sec} is not compiled yet: your own line first")
    d = os.path.join(SRC, "Livius", "old-persian")

    def page(f):
        s = re.sub(r"(?s)<(script|style|nav|header|footer).*?</\1>", "", open(os.path.join(d, f), encoding="utf-8").read())
        s = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"</(p|tr|td|li|h\d|div)>|<br */?>", "\n", s)))
        return re.sub(r"\s*\n\s*", "\n", re.sub(r"[ \t\xa0]+", " ", s))
    if key == "DB":  # one page for some nine lines of the rock: "Column i, lines 1-8"
        r = [x for x in rows(key) if x["label"].split(".")[0] == sec]
        c, n, files = r[0]["line"].split()[0].lower(), [int(x) for q in (r[0], r[-1]) for x in re.findall(r"\d+", q["line"])], []
        for f in sorted(x for x in os.listdir(d) if x.startswith("db-")):
            m = re.search(r"Column (\w+),? lines? (\d+)\s*[-–]\s*(\d+)", page(f), re.I)
            if m and m.group(1).lower() == c and int(m.group(2)) <= n[-1] and int(m.group(3)) >= n[0]:
                files.append(f)
    else:
        files = [TEXTS[key][3] + ".html"]
    for f in files:
        if not os.path.exists(os.path.join(d, f)):
            print(f"no page {f}")
            continue
        x = page(f)
        i = x.find("Column ")
        print(f"--- Livius {f}\n" + x[max(0, i):][:5000])


def control():
    """Every word of base.tsv against units-local-all.tsv, the same units as TITUS prints them."""
    p = os.path.join(os.path.dirname(LOCAL), "control.tsv")
    if not os.path.exists(p):
        return print(f"no {p}: see project.md")
    t = {tuple(l.rstrip("\n").split("\t")[:2]): l.rstrip("\n").split("\t")[2] for l in open(p, encoding="utf-8")}
    n = d = 0
    for k in base():
        for r in rows(k):
            if r["local"]:
                continue
            a, b = flat(r["text"]).split(), fold(t.get((k, r["label"]), "")).split()
            n += len(a)
            for x, y in zip(a, b):
                if x != y:
                    d += 1
                    print(f"{k} {r['label']}: base {x} / TITUS {y}")
            if len(a) != len(b):
                print(f"{k} {r['label']}: {len(a)} words / TITUS {len(b)}")
    print(f"{n} words compared, {d} differ")


def build(keys=None):
    for k in [k for k in H.present_keys() if not keys or k in keys]:
        H.build_one(k)
    for p in dict.fromkeys(t[0] for t in TEXTS.values()):
        parts = [open(H.translation_path(k), encoding="utf-8").read() for k in TEXTS if TEXTS[k][0] == p and os.path.exists(H.translation_path(k))]
        if parts:
            ip = os.path.join(HERE, p, "translation--intro.rtl.md")
            head = [open(ip, encoding="utf-8").read().rstrip("\n")] if os.path.exists(ip) else []
            body = [re.sub(r"^<!--.*?-->\s*", "", x, flags=re.S) for x in parts]
            body = [re.sub(r"\[\^(\d+)\]", lambda m, n=n: f"[^{n}-{m.group(1)}]", x) for n, x in enumerate(body, 1)]
            if head:
                body = [re.sub(r"^(#+ )", r"#\1", x, flags=re.M) for x in body]
            with open(os.path.join(HERE, p, "translation.rtl.md"), "w", encoding="utf-8") as f:
                f.write("<!--\nGENERATED FILE. Do not edit by hand. Built by ../persian_tools.py build.\n-->\n\n" + "\n\n".join(head + body).rstrip("\n") + "\n")
    return H.verify(H.present_keys())


def selftest():
    ok = H.cmd_selftest()
    for k in base():
        for r in rows(k):
            if r["src"] and (len(r["words"]) != r["n"] or any(w["lemma"] == "?" for w in r["words"])):
                print(f"SELFTEST FAIL: {k} {r['label']}: {r['src']}")
                ok = False
    n = len({r["label"].split(".")[0] for r in rows("DB")})
    if n != 76:
        print(f"SELFTEST FAIL: {n} paragraphs in DB, not 76")
        ok = False
    for lem in {x[0] for v in lexicon().values() for x in v}:
        if lem not in hebrew() and lem not in raw_names():
            print(f"SELFTEST FAIL: no Hebrew for the lemma {lem}")
            ok = False
    return ok


H.HERE, H.UNITS, H.HYMN_KEYS = HERE, {k: (t[0], t[1], None, None) for k, t in TEXTS.items()}, ()
H.fl, H.flat, H.rows, H.license_text, H._heb_has, H._find_word = fold, flat, rows, license_text, heb_has, find_word
H.caps_of = lambda r: {fold(w["lemma"]): True for w in r["words"] if is_name(w)}
H.names, H.formulas, H.check_line = names, formulas, check_line
H.REQUIRED[:] = []
H.GENERATED = H.GENERATED.replace("hesiod_tools", "persian_tools")
load_gates()


def main():
    a = sys.argv[1:]
    cmd, rest = (a[0] if a else ""), [x for x in a[1:] if not x.startswith("--")]
    if cmd == "brief" and rest:
        return brief(*rest[:3], blind="--blind" in a)
    if cmd == "compile" and len(rest) == 2:
        return compile_draft(*rest)
    if cmd == "repiruk":
        return repiruk(rest)
    if cmd == "rank3" and len(rest) == 2:
        return rank3(*rest)
    if cmd == "control":
        return control()
    if cmd == "build":
        sys.exit(0 if build(rest) else 1)
    if cmd == "selftest":
        sys.exit(0 if selftest() else 1)
    if cmd in ("units", "verify", "lemma", "lexmap", "grep"):
        return H.main()
    if cmd == "gates":
        for x in ("7.1", "7.2", "7.3", "8.", "3.1"):
            for c in H._table(x):
                print(" | ".join(c))
        return None
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
