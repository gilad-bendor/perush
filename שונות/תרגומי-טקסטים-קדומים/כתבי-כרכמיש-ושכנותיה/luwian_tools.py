#!/usr/bin/env python3
"""Tools of the Hieroglyphic Luwian corpus (`כתבי-כרכמיש-ושכנותיה/`, Round 15 run 1). Run with python3 -I -B from any folder.

A thin layer over ../הסיודוס/hesiod_tools.py (its drafting workflow: numbered words, `compile`, `verify`), which reads its
module globals: this file puts the Luwian base, tables and checks in their place.

    luwian_tools.py units                       the texts (KEYs), folder, number of §§
    luwian_tools.py measure                     the choice of texts by the measured rule (every Iron Age text), and the near misses
    luwian_tools.py brief KEY [FROM [TO]] [--blind]   per §: the form; its numbered words (lemma, gloss, parse); the second copy;
                                                what is fixed; similar §§ with their Hebrew. --blind: no Hebrew at all
    luwian_tools.py compile KEY DRAFT           a compact draft -> entries of annotated-KEY.rtl.md (one item per numbered word)
    luwian_tools.py verify [KEY...] [--strict]  the checks of hesiod_tools.py, and: brackets, gaps, misheard words
    luwian_tools.py build [KEY...]              translation-KEY.rtl.md and each project's translation.rtl.md
    luwian_tools.py lemma REGEX | lexmap [REGEX] | grep REGEX [--all] | gates | selftest

Base: ../sources/eDiAna/documents/<id>.json (git-ignored; `sources_sync.py fetch`). A label is the edition's §: sentence_no - 1.
Tables: renderings.md, sections "3.1" (names), "7." (reserved, gated, traps), "8." (formulas), "10." (self-test).
"""
import difflib
import functools
import glob
import html
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
DOCS = os.path.join(ROOT, "sources", "eDiAna", "documents")
sys.path[:0] = [os.path.join(ROOT, "הסיודוס"), os.path.join(ROOT, "tools")]
import hesiod_tools as H  # noqa: E402

P1, P2, P3 = "1-אזתיודה-ומלך-אדנה", "2-סוחי-וקתווה", "3-ירירי-וקמני"
P4, P5 = "4-מלכי-תל-אחמר", "5-מכתבי-אשור"
# KEY: (project, Hebrew title, document id, id of the second copy or None)
TEXTS = {
    "KT": (P1, "כתובת קרטפה של אזתיודה", 105, 106),
    "CN": (P1, "כתובת צ׳ינקוי של וריקה", 250, None),
    "SU": (P2, "כרכמיש A1a: סוחי", 4, None),
    "KA": (P2, "כרכמיש A11a: קתווה", 7, None),
    "KB": (P2, "כרכמיש A11b+c: קתווה", 9, None),
    "KC": (P2, "כרכמיש A2+3: קתווה", 10, None),
    "KD": (P2, "כרכמיש A12: קתווה", 11, None),
    "KE": (P2, "כרכמיש A23: קתווה", 13, None),
    "YA": (P3, "כרכמיש A6: ירירי", 16, None),
    "YB": (P3, "כרכמיש A15b: ירירי", 18, None),
    "YC": (P3, "כרכמיש A7: ירירי ובני הבית", 17, None),
    "MA": (P3, "כרכמיש A31: קמני", 21, None),
    "MB": (P3, "כרכמיש A4a: קמני", 23, None),
    "MC": (P3, "צ׳קה: קמני וסאסתורה", 22, None),
    "KO": (P3, "קורקון: קזופי", 34, None),
    "ZA": (P3, "כרכמיש A5a: מצבת זחנני", 39, None),
    "HA": (P4, "תל אחמר 6: חמיתה", 255, None),
    "HB": (P4, "בורובסקי 3: חמיתה", 111, None),
    "HC": (P4, "חלב 2: ארפה", 114, None),
    "AR": (P4, "תל אחמר 1: בן אריהינה", 115, None),
    "LA": (P5, "מכתב אשור a", 99, None),
    "LB": (P5, "מכתב אשור b", 100, None),
    "LC": (P5, "מכתב אשור c", 101, None),
    "LD": (P5, "מכתב אשור d", 102, None),
    "LE": (P5, "מכתב אשור e", 103, None),
    "LF": (P5, "מכתב אשור f+g", 104, None),
}
# the scope of the run by the plan and the survey: Karkamiš, Karatepe and Çineköy, Tell Ahmar, the Assur letters.
# eDiAna's `author` misfiles some, hence the ids.
SCOPE = {"Karkamiš", "Tell Ahmar", "Assur", "Cilicia"}
SCOPE_IDS, NOT_SCOPE_IDS = {"250", "255", "66"}, {"98", "249", "248", "109"}  # Boğça, Potoroo, Ereğli are Tabal
MIN_SECTIONS, MIN_SHARE = 10, 0.75


def plain(s):
    """An HTML form -> plain text: superscript determinative I as {I}, subscript digits as subscripts, italics dropped."""
    s = re.sub(r'<span class="c_sup">(.*?)</span>', r"{\1}", s or "")
    s = re.sub(r'<span class="c_sub">(.*?)</span>', lambda m: m.group(1).translate(str.maketrans("0123456789x", "₀₁₂₃₄₅₆₇₈₉ₓ")), s)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).replace("`", "ʼ").replace("|", "¦").strip()


def fold(s):
    s = unicodedata.normalize("NFD", (s or "").lower())
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s=*-]", "", "".join(c for c in s if not unicodedata.combining(c)))).strip()


@functools.lru_cache(None)
def doc(i):
    p = os.path.join(DOCS, f"{i}.json")
    if not os.path.exists(p):
        sys.exit(f"missing base {p}: run tools/sources_sync.py fetch")
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def lemma_name(m):
    return re.sub(r"\s*\([^)]*\)\s*$", "", m["lemma_form"] or "?").replace(" ", "_") or "?"


NOISE = re.compile(r"(?:\(?(?:[A-D]|obv\.|rev\.|figure|\d+|blank|continuity|erased)\??\)|—|[¦\s]*)")


def readable(w):
    return any(m["translation"] and m["translation"] not in ("?", "-", "gram") for m in w["morphemes"])


def is_name(w):
    """A name, not the common noun of the same letters (Nanni / nanni- "lord")."""
    return w["lemma"][:1].isupper() or re.search(r"\((?:PN|DN|GN)\)|Assyr|Sabri", w["gloss"]) is not None


@functools.lru_cache(None)
def sentences(i):
    """The §§ of a document: label, text, transcription, words (tokens with their morphemes)."""
    out = []
    for s in doc(i)["sentences"]:
        toks = []
        for w in s["words"]:
            f = plain(w["form"])
            if NOISE.fullmatch(f):
                continue
            tr = w["transcription"] if w["transcription"] not in (None, "", "-") else f
            toks.append({"form": f, "tr": tr, "ok": readable(w), "words": [
                {"form": m["segment"] or f, "lemma": lemma_name(m), "gloss": m["translation"] or "?", "postag": m["grammar"] or "",
                 "parse": f"'{m['translation'] or '?'}' {m['grammar'] or m['lexical'] or ''}".strip()} for m in w["morphemes"]]})
        if toks:
            out.append({"label": str(s["sentence_no"] - 1), "text": " ".join(t["form"] for t in toks), "mark": "", "toks": toks,
                        "tr": " ".join(fold(t["tr"]) for t in toks), "words": [x for t in toks for x in t["words"]]})
    return out


def rows(key):
    return sentences(TEXTS[key][2])


@functools.lru_cache(None)
def second_copy(key):
    """{label of the first copy: §§ of the second}: a monotone alignment by the likeness of the transcriptions."""
    i = TEXTS[key][3]
    if not i:
        return {}
    a, b = rows(key), sentences(i)

    def like(x, y):
        return difflib.SequenceMatcher(None, x["tr"], y["tr"], False).ratio() if x["tr"] and y["tr"] else 0
    sc = [[like(x, y) for y in b] for x in a]
    n, m = len(a), len(b)
    best = [[0.0] * (m + 1) for _ in range(n + 1)]
    for p in range(n - 1, -1, -1):
        for q in range(m - 1, -1, -1):
            best[p][q] = max(best[p + 1][q], best[p][q + 1], best[p + 1][q + 1] + sc[p][q] - 0.4)
    out, p, q, last = {}, 0, 0, None
    while p < n and q < m:
        if best[p][q] == best[p + 1][q + 1] + sc[p][q] - 0.4 and sc[p][q] > 0.4:
            last = a[p]["label"]
            out.setdefault(last, []).append((b[q], round(sc[p][q], 2)))
            p, q = p + 1, q + 1
        elif best[p][q] == best[p][q + 1]:
            out.setdefault(last or a[0]["label"], []).append((b[q], 0))  # no counterpart: shown after the last pair
            q += 1
        else:
            p += 1
    for y in b[q:]:
        out.setdefault(last or a[0]["label"], []).append((y, 0))
    return out


_TR = {}


def flat(s):
    """A § -> its folded transcription (free of the signs' spelling): the text on which formulas and likeness are tested."""
    if not _TR:
        for k in TEXTS:
            if os.path.exists(os.path.join(DOCS, f"{TEXTS[k][2]}.json")):
                _TR.update({r["text"]: r["tr"] for r in rows(k)})
    return _TR.get(s) or fold(s)


def license_text(key, lab):
    r = H.row(key, lab)
    if not r:
        return ""
    return " | ".join([r["tr"], fold(" ".join(w["lemma"] for w in r["words"])), fold(" ".join(w["gloss"] for w in r["words"])), fold(r["text"])])


# ---------------------------------------------------------------- the choice
def share(i):
    ss = sentences(i)
    good = sum(1 for s in ss if (n := sum(t["ok"] for t in s["toks"])) >= 2 and n / len(s["toks"]) >= .6)
    return len(ss), good


def measure():
    chosen = {t[2] for t in TEXTS.values()}
    bad = 0
    lines = []
    for f in glob.glob(os.path.join(DOCS, "*.json")):
        i = os.path.basename(f)[:-5]
        d = doc(int(i))
        if (d["author"] not in SCOPE and i not in SCOPE_IDS) or i in NOT_SCOPE_IDS or i == "106":
            continue
        n, g = share(int(i))
        ok = n >= MIN_SECTIONS and g / n >= MIN_SHARE
        if ok != (int(i) in chosen):
            bad += 1
        lines.append((not ok, -(g / n if n else 0), d["title"], i, d["word_count"], n, g, ok, ok != (int(i) in chosen)))
    for no, sh, title, i, w, n, g, ok, clash in sorted(lines):
        if ok or n >= 7:
            print(f"{'TAKEN' if ok else 'out  '} {title} ({i}): {w} words, {n} §§, {g} readable = {-sh:.2f}{'  <- differs from TEXTS' if clash else ''}")
    print(f"rule: at least {MIN_SECTIONS} §§, and {MIN_SHARE:.0%} of them with two readable words that are 60% of the §; "
          f"{sum(len(rows(k)) for k in TEXTS)} §§ in {len(TEXTS)} texts; clashes: {bad}")
    return bad == 0


# ---------------------------------------------------------------- tables of renderings.md
def cells(section):
    return [c for c in H._table(section) if len(c) > 1 and not set(c[0]) <= set("-: ")]


def bt(c):
    return c.strip().strip("`")


@functools.lru_cache(None)
def names(key=None):
    """3.1: | lemma (or `a / b`) | Hebrew | ★ | note |; a Hebrew that starts with (T) is a translated name."""
    out = []
    for c in cells("3.1"):
        if len(c) < 3 or c[0] == "Lemma":
            continue
        t = c[1].startswith("(T)")
        h = bt(c[1].replace("(T)", "").strip())
        out += [(fold(x), h, H.strip_marks(h), c[2] == "★", t) for x in c[0].split(" / ")]
    return out


@functools.lru_cache(None)
def formulas(key=None):
    return [(c[0], bt(c[1]), bt(c[2]), c[3] if len(c) > 3 else "") for c in cells("8.") if re.fullmatch(r"F\d+", c[0])]


def load_gates():
    H.RESERVED[:] = [(H.W + "(?:" + bt(c[0]) + ")" + H.E, None if c[1] == "NEVER" else bt(c[1]), c[2]) for c in cells("7.1") if len(c) > 2 and c[0].startswith("`")]
    H.TRAPS[:] = [(H.RW + "(?:" + bt(c[0]) + ")" + H.RE_, bt(c[1]), c[2]) for c in cells("7.2") if len(c) > 2 and c[0].startswith("`")]


HEB = [("nom", "נושא"), ("acc", "מושא"), ("dat", "ל/ב"), ("abl", "מן/באמצעות"), ("gen", "קניין"), ("poss-adj", "תואר קניין"), ("pret", "עבר"),
       ("pres", "הווה־עתיד"), ("impv", "ציווי/משאלה"), ("med", "מדיום"), ("part", "בינוני סביל"), ("inf", "שם הפועל"), ("ger", "חובה/תוצאה"),
       ("1sg", "1 יחיד"), ("2sg", "2 יחיד"), ("3sg", "3 יחיד"), ("1pl", "1 רבים"), ("2pl", "2 רבים"), ("3pl", "3 רבים"), ("sg", "יחיד"), ("pl", "רבים"), ("n", "סתמי")]


def heb_parse(tag):
    t = re.split(r"[\s/]+", tag or "")
    return " ".join(h for g, h in HEB if g in t)


_check = H.check_line


def check_line(key, lab, heb, body, out, first_seen=None):
    bad = _check(key, lab, heb, body, out, first_seen)
    r = H.row(key, lab) or {"text": "", "toks": []}
    if re.search(r"[א-ת]\[|\][א-ת]", re.sub(rf"[{H.NIQ}]", "", heb)):
        out.append(f"BRACKETS {key} {lab}: a bracket inside a Hebrew word\n    {heb}")
        bad += 1
    whole = r["toks"] and all(t["ok"] for t in r["toks"]) and not re.search(r"[\[\]…]|\.\.\.", r["text"])
    if whole and re.search(r"[\[\]]", re.sub(r"\[\^[^\]]*\]", "", heb)):
        out.append(f"BRACKETS {key} {lab}: [ ] in a § that the stone has whole\n    {heb}\n    src: {r['text']}")
        bad += 1
    if any(not t["ok"] for t in r["toks"]) and not re.search(r"[\[?*⟨]", heb) and "[היתר פער" not in body:
        out.append(f"GAP {key} {lab}: a word nobody reads, and the Hebrew shows no [ ], ? or *…*\n    {heb}\n    src: {r['text']}")
        bad += 1
    for c in cells("7.3"):
        m = re.search(H.RW + "(?:" + bt(c[0]) + ")" + H.RE_, heb) if c[0].startswith("`") else None
        if m and f"[היתר מלכודת: {H.strip_marks(m.group(0))}" not in body:
            out.append(f"MISHEARD {key} {lab}: «{m.group(0)}» is heard as another word ({c[1]})\n    {heb}")
            bad += 1
    return bad


def brief(key, a=None, b=None, blind=False):
    corpus, allh, ho = [(k, r["label"], r["tr"]) for k in TEXTS for r in rows(k)], ({} if blind else H.all_hebrew()), second_copy(key)
    for r in H._span(key, a, b):
        print(f"### {r['label']}\n{r['text']}")
        print(" | ".join(f"{i} {t['form']}: " + " + ".join(f"{w['lemma']} {w['parse']}" for w in t["words"]) for i, t in enumerate(r["toks"], 1)))
        for y, s in ho.get(r["label"], []):
            print(f"  copy 2 §{y['label']}{'' if s else ' (no counterpart in copy 1)'}: {y['text']}  ‹{y['tr']}›")
        sim = H._similar(key, r["label"], r["tr"], corpus, allh)[:6] if len(r["tr"].split()) >= 3 else []
        if blind:
            if sim:
                print("  like: " + ", ".join(f"{k} {l}" for _, k, l, _, _ in sim))
            continue
        lems = [fold(w["lemma"]) for w in r["words"] if is_name(w)]
        x = [hv for lm, hv, _, _, _ in names() if lm in lems] + [f"{f} `{h}`" for f, g, h, _ in formulas() if re.search(g, r["tr"])]
        if x:
            print("  fixed: " + " ; ".join(dict.fromkeys(x)))
        for q, k, l, t, h in sim:
            print(f"  {'=' if q == 1 else '~'} {k} {l} {t if q < 1 else ''} → {h}")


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
            if head:  # the project's introduction says how to read the marks, once
                body = [re.sub(r"^איך לקרוא: .*?(?=המהדורה: )", "", x, flags=re.M) for x in body]
                body = [re.sub(r"^(#+ )", r"#\1", x, flags=re.M) for x in body]
            with open(os.path.join(HERE, p, "translation.rtl.md"), "w", encoding="utf-8") as f:
                f.write("<!--\nGENERATED FILE. Do not edit by hand. Built by ../luwian_tools.py build.\n-->\n\n" + "\n\n".join(head + body).rstrip("\n") + "\n")
    return H.verify(H.present_keys())


def selftest():
    ok = H.cmd_selftest()
    ho = second_copy("KT")
    pairs = {lab: y["label"] for lab, v in ho.items() for y, s in v if s}
    for lab, want in {"5": "5", "8": "8", "17": "18", "35": None, "44": "48", "70": "74"}.items():
        if pairs.get(lab) != want:
            print(f"SELFTEST FAIL: Karatepe Hu §{lab} is aligned with Ho §{pairs.get(lab)}, not {want}")
            ok = False
    n = sum(len(v) for v in ho.values())
    if n != len(sentences(106)):
        print(f"SELFTEST FAIL: {n} of {len(sentences(106))} §§ of the second copy are shown")
        ok = False
    for k in TEXTS:
        for r in rows(k):
            if len(H.token_words(r)) != len(r["toks"]) or "`" in r["text"]:
                print(f"SELFTEST FAIL: {k} {r['label']}")
                ok = False
    return ok


H.HERE, H.UNITS, H.HYMN_KEYS = HERE, {k: (t[0], t[1], None, None) for k, t in TEXTS.items()}, ()
H.fl, H.flat, H.rows, H.license_text = fold, flat, rows, license_text
H.caps_of = lambda r: {fold(w["lemma"]): True for w in r["words"] if is_name(w)}
H.token_words = lambda r: [(t["form"], t["words"]) for t in r["toks"]]
H.names, H.formulas, H.heb_parse, H.check_line = names, formulas, heb_parse, check_line
H.REQUIRED[:] = []
H.GENERATED = H.GENERATED.replace("hesiod_tools", "luwian_tools")
load_gates()


def main():
    a = sys.argv[1:]
    cmd, rest = (a[0] if a else ""), [x for x in a[1:] if not x.startswith("--")]
    if cmd == "measure":
        sys.exit(0 if measure() else 1)
    if cmd == "brief" and rest:
        return brief(*rest[:3], blind="--blind" in a)
    if cmd == "build":
        sys.exit(0 if build(rest) else 1)
    if cmd == "selftest":
        sys.exit(0 if selftest() else 1)
    if cmd in ("units", "compile", "verify", "lemma", "lexmap", "grep"):
        return H.main()
    if cmd == "gates":
        for x in ("7.1", "7.2", "7.3", "8.", "3.1"):
            for c in cells(x):
                print(" | ".join(c))
        return None
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
