#!/usr/bin/env python3
"""Tools of the Poetic Edda corpus (`האדה-השירית/`, Round 15 run 7). Run with python3 -I -B from any folder.

A thin layer over ../הסיודוס/hesiod_tools.py (its workflow: numbered words, `compile`, `verify`, `build`), as
../כתבי-כרכמיש-ושכנותיה/luwian_tools.py is: this file puts the Norse base, tables and checks in their place.

    edda_tools.py units                       the poems (KEYs), folder, stanzas, entries, printed half-lines, words
    edda_tools.py brief KEY [FROM [TO]] [--blind]   per entry: the text; its numbered words, each with its analysis where the
                                              corpus already has exactly one; what is fixed; like lines with their Hebrew. FROM
                                              and TO are entry labels ("22.1") or stanzas ("22"). --blind: no Hebrew at all
    edda_tools.py compile KEY DRAFT           a compact draft -> entries of annotated-KEY.rtl.md (one item per numbered word)
    edda_tools.py verify [KEY...] [--strict]  the checks of hesiod_tools.py, and: half-lines, gaps, brackets, tags, quotation
                                              marks, misheard words; the fifth-day dossier's Hymiskviða 22-24 against HM
    edda_tools.py build [KEY...]              translation-KEY.rtl.md and each project's translation.rtl.md
    edda_tools.py readings STANZA [STANZA]    Völuspá: the two manuscripts, R and H, and Bugge's Danish notes
    edda_tools.py bellows KEY [FROM [TO]]     Bellows 1923, for stanzas whose entries are all compiled; the others are refused
    edda_tools.py dict WORD                   Cleasby-Vigfusson 1874, headwords that begin with WORD (accents do not count)
    edda_tools.py lemma REGEX | lexmap [REGEX] | grep REGEX [--all] | gates | selftest

Base: ../sources/Bugge-1867--Saemundar-Edda/*.html (PD). The entry is the long line: two printed half-lines with ` / ` between
them, or a full line of ljóðaháttr alone; its label is <stanza>.<number of its first printed half-line>, as Bugge counts them.
The compiler's prose is `<stanza before it>p.<sentence>` ("0p.3"). A speaker's cue ("Þorr qvaþ:") is a segment of its own.
Völuspá: Bugge's normalized text I; a line that the Codex Regius lacks and Hauksbók has is marked H -> {הוקסבוק};
15.5, from the manuscripts of Snorri's Edda, S -> {סנורי}.
Tables: renderings.md, sections "3.1" (names), "7." (reserved, traps, misheard), "8." (formulas), "10." (self-test).
"""
import functools
import html
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
SRC = os.path.join(ROOT, "sources", "Bugge-1867--Saemundar-Edda")
CV = os.path.join(ROOT, "sources", "Cleasby-Vigfusson-1874", "oi_cleasbyvigfusson.txt")
DOSSIER = os.path.join(ROOT, "מיתוסים-אוגריתיים", "3-תיק-היום-החמישי", "annotated-HY.rtl.md")
sys.path[:0] = [os.path.join(ROOT, "הסיודוס"), os.path.join(ROOT, "tools")]
import hesiod_tools as H  # noqa: E402

P1, P2, P3 = "1-חזון-הרואה", "2-דברי-הרם", "3-חידות-העולם"
P4, P5, P6 = "4-מסעות-תור", "5-גידופי-לוקי-ומסע-סקירניר", "6-שירים-מחוץ-לקודקס"
# KEY: (project, Hebrew title, page)
TEXTS = {
    "VS": (P1, "וולוספה, חזון הרואה (Vǫluspá)", "voluspa/voluspa1"),
    "HV": (P2, "הוואמאל, דברי הרם (Hávamál)", "havamal"),
    "VM": (P3, "וַפְתְרוּדְנִיסְמָאל, דברי ופתרודניר (Vafþrúðnismál)", "vaftrudnis"),
    "GM": (P3, "גְרִימְנִיסְמָאל, דברי גרימניר (Grímnismál)", "grimnis"),
    "AL": (P3, "אַלְוִיסְמָאל, דברי אלוויס (Alvíssmál)", "alviss"),
    "HM": (P4, "הימיסקווידה, שירת הימיר (Hymiskviða)", "hymis"),
    "TK": (P4, "תְרִימְסְקווידה, שירת תרים (Þrymskviða)", "trymskvi"),
    "HB": (P4, "הַרְבַּרְדְסְליוֹד, שיר הרברד (Hárbarðsljóð)", "harbards"),
    "LS": (P5, "לוקסנה, ריב לוקי (Lokasenna)", "lokasenn"),
    "SK": (P5, "סקירניסמאל, דברי סקירניר (Skírnismál)", "skirnis"),
    "BD": (P6, "חלומות בלדר (Baldrs draumar)", "vegtams"),
    "RT": (P6, "ריגסתולה, מניין ריג (Rígsþula)", "rigstula"),
    "HL": (P6, "שיר הינדלה (Hyndluljóð)", "hyndlu"),
    "GS": (P6, "שיר גרוטי (Grottasǫngr)", "grotta"),
}


# ---------------------------------------------------------------- the base
def plain(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).replace("`", "ʼ").replace("|", "¦").strip()


def page_rows(page):
    """The rows of a page's table: [[(attributes, cell html)]]."""
    with open(os.path.join(SRC, page + ".html"), encoding="utf-8") as f:
        t = f.read()
    t = t[t.index("<table"):].split("</table>")[0]
    out = []
    for tr in re.split(r"<tr\b", t)[1:]:
        out.append([(m.group(1), m.group(2)) for m in re.finditer(r"([^>]*)>(.*)", "", re.S)] or
                   [(td.split(">", 1)[0], td.split(">", 1)[1]) for td in re.split(r"<td\b", tr)[1:]])
    return out


CUE = "\x01"  # opens a speaker's cue, which the page prints smaller, outside the verse: `Þorr qvaþ:<font size=4>`
GAP = re.compile(r"^[\[\]\s.*?]*[.*][\[\]\s.*?]*(?=“?$)")


def halves(numbers, n):
    """The first half-line of each half-stanza, from Bugge's marginal numbers."""
    return [1] + [x for x in numbers if 1 < x <= n]


def stanza(num, lines, numbers):
    """The printed lines of a stanza -> its entries (label, [segments])."""
    out, cue, n = [], [], 0
    starts, pend = set(halves(numbers, len(lines))), None
    for ln in lines:
        if ln.startswith(CUE):
            if pend:
                out.append(pend)
                pend = None
            cue.append(ln[1:])
            continue
        n += 1
        if pend is not None and n not in starts and not cue:
            out.append((pend[0], pend[1] + [ln]))
            pend = None
            continue
        if pend:
            out.append(pend)
        pend = (f"{num}.{n}", cue + [ln])
        cue = []
    if pend:
        out.append(pend)
    if cue:
        sys.exit(f"stanza {num}: a cue without a line")
    return out


SENT = re.compile(r"(?<=[.!?:“])\s+(?=[A-ZÞÐÁÓÚÝÍÉÆŒØĘǪꜸ„])")


def fold(s):
    """Any spelling -> one: the scribe's (ꜹ, þ, v, c) and the normalized (ǫ, ð, u, k) meet."""
    s = (s or "").lower().replace("ʼ", "").replace("’", "")
    for a, b in (("ꜳ", "a"), ("ꜹ", "o"), ("ꜵ", "o"), ("au", "o"), ("ǫ", "o"), ("ø", "o"), ("ö", "o"), ("œ", "e"), ("æ", "e"), ("ę", "e"), ("ð", "d"), ("þ", "d"),
                 ("q", "k"), ("c", "k"), ("w", "v"), ("u", "v"), ("j", "i"), ("y", "i")):
        s = unicodedata.normalize("NFC", s).replace(a, b)
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))
    s = re.sub(r"(.)\1", r"\1", re.sub(r"[^\w\s]", " ", s.replace("y", "i")))
    return re.sub(r"\s+", " ", re.sub(r"(?<=\w\w)o(?=m?k?\b)", "v", s)).strip()  # the scribe's -o, -om = -u, -um


def tokens(seg):
    return [w for w in (re.sub(r"^[^\w]+|[^\w]+$", "", x) for x in seg.split()) if re.search(r"\w", w)]


@functools.lru_cache(None)
def manuscript(which):
    """The half-lines of Völuspá in R (voluspa2) or H (voluspa3), folded, and its stanzas for `readings`."""
    out = []
    for r in page_rows({"R": "voluspa/voluspa2", "H": "voluspa/voluspa3"}[which])[1:]:
        if len(r) > 1:
            out.append((plain(r[0][1]).split()[0] if plain(r[0][1]) else "?", [plain(x) for x in r[1][1].replace("\n", " ").split("<br>")]))
    return out


def in_manuscript(which, seg):
    """Is the half-line in the manuscript? By likeness of the folded letters: spelling differs, words do not."""
    a = fold(seg).replace(" ", "")
    return max(H.difflib.SequenceMatcher(None, a, b, False).ratio() for b in _joined(which)) >= .72


@functools.lru_cache(None)
def _joined(which):
    return [fold(x.replace("¦", "")).replace(" ", "") for _, ls in manuscript(which) for x in ls]


# Völuspá lines that the Codex Regius lacks (by script, each checked by eye against `readings`)
VS_FROM_H = {"11.5", "13.5", "34.5", "34.7", "47.5", "47.7", "60.5", "65.1", "65.3"}


@functools.lru_cache(None)
def rows(key):
    out, last, block = [], "0", 0
    for r in page_rows(TEXTS[key][2])[1:]:
        num = plain(re.sub(r"<font size=2>.*?(?=<br>|$|<font size=4>)", "", r[0][1], flags=re.S)) if len(r) > 1 else ""
        if len(r) > 1 and re.fullmatch(r"\d+", num):
            small = [int(x) for x in re.findall(r"<font size=2>\s*(\d+)", r[0][1])]
            lines = [(CUE if re.search(r"\w[^<]*<font size=4>\s*$", x) else "") + plain(x) for x in re.split(r"<br>", r[1][1])]
            ents = stanza(num, [x for x in lines if x.strip(CUE)], small)
            last, block = num, 0
        elif len(r) == 1 and "align=center" not in r[0][0]:
            t = plain(r[0][1])
            if not t or key == "VS":
                continue
            if t.startswith("Anmærkning"):
                break
            ents = []
            for s in SENT.split(t):
                block += 1
                ents.append((f"{last}p.{block}", [s]))
        elif any(plain(c[1]).startswith("Anmærkning") for c in r):
            break
        else:
            continue
        for lab, segs in ents:
            segs = [re.sub(r"(?:\. ?){3,}(?=\w)", "[…] ", GAP.sub("[…]", x)) for x in segs]
            toks = [t for s in segs for t in tokens(s)]
            mark = "H" if key == "VS" and lab in VS_FROM_H else "S" if key == "VS" and lab == "15.5" else "P" if "p." in lab else ""
            out.append({"label": lab, "text": " / ".join(segs), "segs": segs, "mark": mark, "toks": toks, "words": []})
    return out


MARK = {"H": "{הוקסבוק}", "S": "{סנורי}", "P": "{מסגרת}"}
_BY_TEXT = {}


def flat(s):
    return _BY_TEXT.setdefault(s, fold(s.replace(" / ", " ")))


# ---------------------------------------------------------------- the analyses, read back from the annotated files
# the parse codes of a draft -> Hebrew
PARSE = {"pr": "הווה", "pt": "עבר", "sj": "קוניונקטיב הווה", "sp": "קוניונקטיב עבר", "im": "ציווי", "inf": "שם הפועל", "infpt": "שם הפועל עבר", "sup": "סופינום",
         "prp": "בינוני פועל", "pp": "בינוני סביל", "cp": "יתרון", "sl": "הפלגה", "adv": "תואר הפועל"}
CASES = {"n": "נושא", "a": "מושא", "d": "דאטיב", "g": "קניין", "v": "פנייה"}
NUM = {"s": "יחיד", "p": "רבים", "d": "זוגי"}


def parse_he(code):
    """'pt3sm' -> 'עבר 3 יחיד מדיום'; 'cp ns' -> 'יתרון נושא יחיד'; anything else stays as it is."""
    out = []
    for c in code.split():
        if m := re.fullmatch(r"(pr|pt|sj|sp|im)([123])([spd])(m?)", c):
            out.append(f"{PARSE[m.group(1)]} {m.group(2)} {NUM[m.group(3)]}" + (" מדיום" if m.group(4) else ""))
        elif m := re.fullmatch(r"([nadgv])([spd])", c):
            out.append(f"{CASES[m.group(1)]} {NUM[m.group(2)]}")
        elif m := re.fullmatch(r"(inf|infpt|sup|prp|pp|cp|sl|adv)(m?)", c):
            out.append(PARSE[m.group(1)] + (" מדיום" if m.group(2) else ""))
        else:
            out.append(c)
    return " ".join(out)


@functools.lru_cache(None)
def lemmas():
    """Folded form -> lemma, for the forms that have one lemma only: lemmas.tsv (Wiktionary's inflection tables)."""
    out = {}
    with open(os.path.join(HERE, "lemmas.tsv"), encoding="utf-8") as f:
        for ln in f:
            if not ln.startswith("#") and ln.strip():
                a, b = ln.rstrip("\n").split("\t")
                out[a] = b
    return out


@functools.lru_cache(None)
def menota():
    """Völuspá: [(folded form, analysis)] in the order of the Codex Regius (the annotation of the Codex Regius project)."""
    case = {"cN": "n", "cA": "a", "cD": "d", "cG": "g"}
    with open(os.path.join(ROOT, "sources", "Menota--Voluspa", "GKS-2365-4to-Vsp.xml"), encoding="utf-8") as f:
        t = f.read()
    out = []
    for at, body in re.findall(r"<w ([^>]*)>(.*?)</w>", t, re.S):
        msa, lm, nm = re.search(r'msa="([^"|]*)', at), re.search(r'lemma="([^"|]*)', at), re.search(r"<me:norm>(.*?)</me:norm>", body, re.S)
        if not (msa and lm and nm) or not plain(nm.group(1)):
            continue
        m = msa.group(1).split()
        num = "p" if "nP" in m else "s"
        cs = next((case[x] + num for x in m if x in case), "")
        if m and m[0] == "xVB":
            if "fI" in m:
                c = "inf"
            elif "fP" in m:
                c = ("prp" if "tPS" in m else "pp") + (" " + cs if cs else "")
            else:
                c = ("im" if "mIP" in m else ("sj" if "tPS" in m else "sp") if "mSU" in m else "pr" if "tPS" in m else "pt") + next((x[1] for x in m if x in ("p1", "p2", "p3")), "3") + num
            c += "m" if "vR" in m else ""
        else:
            c = ("cp " if "rC" in m else "sl " if "rS" in m else "") + cs
        l = re.sub(r"(?:\b|(?<=[bdðfghklmnprstvþ]))i(?=[aǫuúóéø])", "j", lm.group(1).replace("ǿ", "œ").replace("ǽ", "æ"))
        out.append((fold(plain(nm.group(1))), l + (", " + parse_he(c.strip()) if c.strip() else "")))
    return out


SEG = re.compile(r"`([^`]+)` – ([^;]*?) \((?:\"([^\"]*)\"|–)\)(?=[;.])")


@functools.lru_cache(None)
def analyses(key):
    """{label: [(form, analysis, Hebrew)]} from the פירוק bullets."""
    a, out = H.read_annotated(key), {}
    for lab, body in (a[3] if a else {}).items():
        for ln in body.split("\n"):
            if ln.startswith("- **פירוק:**"):
                out[lab] = [m.groups() for m in SEG.finditer(ln)]
    return out


def seed():
    out = {}
    for c in cells("9."):
        for x in c[1].strip("`").split(" · ") if c[0] == "forms" else ():
            f, _, a = x.partition("=")
            lm, _, code = a.partition(",")
            if lm != "value":
                out[fold(f)] = lm + (", " + parse_he(code) if code else "")
    return out


@functools.lru_cache(None)
def known():
    """{folded form: the set of its analyses so far}; a form with one analysis is filled in by `compile`."""
    out = {f: {a} for f, a in seed().items()}
    for f, a in menota():
        if f not in out or len(out[f]) > 1 or f not in seed():
            out.setdefault(f, set()).add(a)
    for k in TEXTS:
        for v in analyses(k).values():
            for f, a, _ in v:
                out.setdefault(fold(f), set()).add(a)
    return out


def lemma_known(form):
    """The one lemma of a form, by the corpus so far or by lemmas.tsv; or ''."""
    ls = {a.split(",")[0].strip() for a in known().get(fold(form), ())}
    return ls.pop() if len(ls) == 1 else "" if ls else lemmas().get(fold(form), "")


def lemma_of(an):
    return fold(re.split(r"[,\"“]", an)[0])


def lemmas_of(key, lab):
    return [lemma_of(a) for _, a, _ in analyses(key).get(lab, [])]


def license_text(key, lab):
    r = H.row(key, lab)
    return "" if not r else " | ".join([flat(r["text"]), " ".join(lemmas_of(key, lab))])


# ---------------------------------------------------------------- tables of renderings.md
def cells(section):
    return [c for c in H._table(section) if len(c) > 1 and not set(c[0]) <= set("-: ")]


def bt(c):
    return c.strip().strip("`")


@functools.lru_cache(None)
def names(key=None):
    """3.1: | lemma (or `a / b`) | Hebrew | ★ | note |; a Hebrew that starts with (T) is a translated name."""
    out = []
    for sec in ("3.1", "3.2"):
        for c in cells(sec):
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


# ---------------------------------------------------------------- checks
_check = H.check_line


def check_line(key, lab, heb, body, out, first_seen=None):
    bad = _check(key, lab, heb, body, out, first_seen)
    r = H.row(key, lab)
    if not r:
        return bad
    bare = re.sub(r"\[\^[^\]]+\]", "", heb)
    src = r["text"]

    def err(what):
        nonlocal bad
        out.append(f"{what}\n    {heb}\n    src: {src}")
        bad += 1
    if bare.count(" / ") != src.count(" / "):
        err(f"HALF-LINES {key} {lab}: {src.count(' / ')} ` / ` in the base, {bare.count(' / ')} in the Hebrew")
    if ("[…]" in src) != ("[…]" in bare):
        err(f"GAP {key} {lab}: the base's gap and the Hebrew's differ")
    if ("[" in src.replace("[…]", "")) != ("[" in bare.replace("[…]", "")) and "[היתר סוגריים" not in body:
        err(f"BRACKETS {key} {lab}: base and Hebrew differ in [ ]")
    if re.search(r"[א-ת]\[|\][א-ת]", re.sub(rf"[{H.NIQ}]", "", bare)):
        err(f"BRACKETS {key} {lab}: a bracket inside a Hebrew word")
    q = src.count("„") + src.count("“")
    if q != bare.count('"') and "[היתר מרכאות" not in body:
        err(f"QUOTES {key} {lab}: {q} quotation mark(s) in the base, {bare.count(chr(34))} in the Hebrew")
    for c in cells("7.3"):
        m = re.search(H.RW + "(?:" + bt(c[0]) + ")" + H.RE_, heb) if c[0].startswith("`") else None
        if m and f"[היתר מלכודת: {H.strip_marks(m.group(0))}" not in body:
            err(f"MISHEARD {key} {lab}: «{m.group(0)}» is heard as another word ({c[1]})")
    return bad


def dossier():
    """The fifth-day dossier's Hymiskviða 22-24 = ours, half-line by half-line."""
    a = H.read_annotated("HM")
    if not a or "22.1" not in a[0]:
        return 0
    cur, theirs = None, {}
    with open(DOSSIER, encoding="utf-8") as f:
        for ln in f:
            if m := re.match(r"### (\S+)", ln):
                cur = m.group(1)
            elif ln.startswith("> "):
                theirs[cur] = ln[2:].strip()
    bad = 0
    for lab, h in a[0].items():
        s, n = lab.split(".")
        for i, seg in enumerate(h.split(" / ") if s in ("22", "23", "24") else []):
            if theirs.get(f"{s}.{int(n) + i}") != seg.strip():
                print(f"DOSSIER {s}.{int(n) + i}: ours «{seg.strip()}» / the dossier «{theirs.get(f'{s}.{int(n) + i}')}»")
                bad += 1
    print(f"dossier HY = HM 22–24: {bad} difference(s)")
    return bad


def verify(keys, strict=False):
    return H.verify(keys, strict) & (not dossier() if not keys or "HM" in keys else True)


# ---------------------------------------------------------------- brief, compile, build
def span(key, a=None, b=None):
    rs = rows(key)
    labs = [r["label"] for r in rs]

    def at(x, end):
        if x in labs:
            return labs.index(x)
        hit = [i for i, l in enumerate(labs) if l.split(".")[0] in (x, x + "p")]
        if not hit:
            sys.exit(f"{key} has no {x}")
        return hit[-1] if end else hit[0]
    if not a:
        return rs
    return rs[at(a, False):at(b or a, True) + 1]


def token_words(r):
    return [(t, [{"lemma": "?", "postag": "", "form": t}]) for t in r["toks"]]


def brief(key, a=None, b=None, blind=False):
    corpus, allh = [(k, r["label"], flat(r["text"])) for k in TEXTS for r in rows(k)], ({} if blind else H.all_hebrew())
    for r in span(key, a, b):
        tag = MARK.get(r["mark"], "")
        print(f"### {r['label']}" + (f"  [the Hebrew opens with {tag}]" if tag and not blind else f"  [{r['mark']}]" if tag else ""))
        print(r["text"])
        sim = H._similar(key, r["label"], flat(r["text"]), corpus, allh)[:4] if len(r["toks"]) >= 3 else []
        if blind:
            if sim:
                print("  like: " + ", ".join(f"{k} {l}" for _, k, l, _, _ in sim))
            continue
        ws = []
        for i, t in enumerate(r["toks"], 1):
            an, lm = known().get(fold(t), set()), lemma_known(t)
            ws.append(f"{i} {t}" + (f" ‹{next(iter(an))}›" if len(an) == 1 else f" ‹{lm}, ?›" if lm else ""))
        print(" | ".join(ws))
        f = flat(r["text"])
        x = [hv for lm, hv, _, _, _ in names() if re.search(rf"(?<!\w){re.escape(lm[:-1] if len(lm) > 4 else lm)}", f)]
        x += [f"{i} `{h}`" for i, g, h, _ in formulas() if re.search(g, f)]
        if x:
            print("  fixed?: " + " ; ".join(dict.fromkeys(x)))
        for q, k, l, t, h in sim:
            print(f"  {'=' if q == 1 else '~'} {k} {l} {H.row(k, l)['text'] if q < 1 else ''} → {h}")


def compile_(key, path):
    """Draft: `## heading`, `### label`, `> Hebrew`, `= item | item …` (one item per numbered word), bullets as they are.
    item: `Hebrew` (the analysis is filled in where the corpus has exactly one), `Hebrew :: lemma, codes`, or
    `Hebrew :: , codes` (the lemma that `brief` shows); `-` for a word that has no Hebrew of its own. Codes: parse_he."""
    ap = H.annotated_path(key)
    os.makedirs(os.path.dirname(ap), exist_ok=True)
    old = open(ap, encoding="utf-8").read().rstrip("\n") if os.path.exists(ap) else f"# {TEXTS[key][1]} – תרגום מוער"
    have = set(re.findall(r"^### (\S+)$", old, re.M))
    new, out, bad, n, cur, k = {}, [], 0, 0, None, known()
    for ln in open(path, encoding="utf-8"):
        ln = ln.rstrip("\n")
        if m := re.match(r"^### (\S+)\s*$", ln):
            cur = m.group(1)
            r = H.row(key, cur)
            if not r or cur in have:
                print(f"{cur}: {'already in the annotated file' if r else 'no such entry'}")
                bad += 1
            n += 1
            out += ["", ln, "`" + (r["text"] if r else "") + "`"]
        elif ln.startswith("= ") and cur and H.row(key, cur):
            toks, items = H.row(key, cur)["toks"], [x.strip() for x in ln[2:].split("|")]
            if len(items) != len(toks):
                print(f"{cur}: {len(items)} items for {len(toks)} words: " + " | ".join(toks))
                bad += 1
                continue
            seg = []
            for it, t in zip(items, toks):
                hb, _, an = (x.strip() for x in it.partition("::"))
                an = an.replace(";", ",").replace("(", "").replace(")", "")
                lm, _, code = (x.strip() for x in an.partition(","))
                if an and not lm:
                    lm = lemma_known(t)
                    if not lm:
                        print(f"{cur}: `{t}`: which lemma?")
                        bad += 1
                an = lm + (", " + parse_he(code) if code else "") if an else ""
                if not an:
                    ks = new.get(fold(t), set()) | k.get(fold(t), set())
                    if len(ks) != 1:
                        print(f"{cur}: `{t}` needs `:: lemma, parse` ({'unknown' if not ks else 'several: ' + ' / '.join(sorted(ks))})")
                        bad += 1
                        continue
                    an = next(iter(ks))
                new.setdefault(fold(t), set()).add(an)
                hb = hb.replace('"', "״")
                seg.append(f"`{t}` – {an} (" + ("–" if hb in ("-", "–", "") else f'"{hb}"') + ")")
            out.append("- **פירוק:** " + "; ".join(seg) + ".")
        elif ln.startswith("## "):
            out += ["", ln]
        elif ln.strip():
            out.append(ln)
    if bad:
        sys.exit(f"{bad} problem(s): nothing written")
    with open(ap, "w", encoding="utf-8") as f:
        f.write(old + "\n" + "\n".join(out) + "\n")
    print(f"{n} entries added to {os.path.basename(ap)}")


def build(keys=None):
    for k in [k for k in H.present_keys() if not keys or k in keys]:
        H.build_one(k)
    for p in dict.fromkeys(t[0] for t in TEXTS.values()):
        parts = [open(H.translation_path(k), encoding="utf-8").read() for k in TEXTS if TEXTS[k][0] == p and os.path.exists(H.translation_path(k))]
        if not parts:
            continue
        body = [re.sub(r"^<!--.*?-->\s*", "", x, flags=re.S) for x in parts]
        ip = os.path.join(HERE, p, "translation--intro.rtl.md")
        head = [open(ip, encoding="utf-8").read().rstrip("\n")] if os.path.exists(ip) else []
        if len(body) > 1:
            body = [re.sub(r"\[\^(\d+)\]", lambda m, n=n: f"[^{n}-{m.group(1)}]", x) for n, x in enumerate(body, 1)]
        if head:
            body = [re.sub(r"^(#+ )", r"#\1", x, flags=re.M) for x in body]
        with open(os.path.join(HERE, p, "translation.rtl.md"), "w", encoding="utf-8") as f:
            f.write("<!--\nGENERATED FILE. Do not edit by hand. Built by ../edda_tools.py build.\n-->\n\n" + "\n\n".join(head + body).rstrip("\n") + "\n")
    return verify(H.present_keys())


def readings(a, b=None):
    rs = page_rows("voluspa/voluspa1")[1:]
    for r in rs:
        n = plain(r[0][1]).split()[0] if len(r) > 1 and plain(r[0][1]) else ""
        if not n.isdigit() or not int(a) <= int(n) <= int(b or a):
            continue
        print(f"== {n}")
        segs = [plain(x) for x in r[1][1].split("<br>")]
        for w in ("R", "H"):
            hit = {}
            for s, ls in manuscript(w):
                m = sum(1 for x in ls for y in segs if fold(x) and H.difflib.SequenceMatcher(None, fold(x.replace("¦", "")).replace(" ", ""), fold(y).replace(" ", ""), False).ratio() > .75)
                if m:
                    hit[s] = (m, ls)
            for s, (m, ls) in sorted(hit.items(), key=lambda x: -x[1][0])[:2]:
                if m >= 2 or len(ls) <= 4:
                    print(f"  {w} {s}: " + " / ".join(x.replace("¦", "") for x in ls))
        if len(r) > 2:
            print("  Bugge: " + plain(r[2][1])[:1500])


def dictionary(word):
    if not os.path.exists(CV):
        sys.exit("no dictionary: run tools/sources_sync.py fetch")

    def acc(s):
        s = html.unescape(re.sub(r"<[^>]+>", "", s)).lower().replace("ö", "ǫ").replace("æ", "ae").replace("œ", "ae")
        return re.sub(r"[^\wþð]", "", "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)))
    w, n = acc(word), 0
    for ln in open(CV, encoding="latin-1"):
        m = re.match(r"<B>(.*?)</B>", ln.strip(), re.I)
        if m and acc(m.group(1)).startswith(w):
            n += 1
            t = plain(ln)
            print("- " + t[:1200] + (" …" if len(t) > 1200 else ""))
            if n >= 8:
                break
    print(f"{n} headword(s)")


BELLOWS = ("VS", "HV", "VM", "GM", "SK", "HB", "HM", "LS", "TK", "AL", "BD", "RT", "HL")  # his order; he has no Grottasǫngr


def bellows(key, a=None, b=None):
    if key not in BELLOWS:
        sys.exit(f"Bellows has no {key}")
    with open(os.path.join(ROOT, "sources", "Bellows-1923--Poetic-Edda", "pg73533.txt"), encoding="utf-8") as f:
        part = f.read().split("INTRODUCTORY NOTE")[1 + BELLOWS.index(key)]
    drafted, done, cur = H.read_annotated(key), {}, None
    for r in rows(key):
        n = r["label"].split(".")[0].rstrip("p")
        done[n] = done.get(n, True) and bool(drafted) and r["label"] in drafted[0]
    nums = [n for n in done if n != "0"]
    want = nums[nums.index(a) if a else 0:nums.index(b or a) + 1 if a else None]
    no = [n for n in want if not done[n]]
    if no:
        print(f"refused, not compiled yet: {', '.join(no)}")
    for ln in part.split("\n"):
        if m := re.match(r"\s*(\d+)\.\s.*\|", ln):
            cur = m.group(1)
        elif not ln.strip():  # a stanza ends with an empty line; its full lines have no `|`
            cur = None
        if cur in want and cur not in no:
            print(ln)


def cmd_lemma(pat):
    allh, n = H.all_hebrew(), 0
    for k in H.present_keys():
        for lab, v in analyses(k).items():
            hit = [f"{f} = {a}" for f, a, _ in v if re.search(pat, a) or re.search(fold(pat), lemma_of(a))]
            if hit:
                n += 1
                print(f"{k} {lab}: {'; '.join(hit)}\n    {allh[k].get(lab)}")
    print(f"{n} entries")


def lexmap(pat=None):
    m, inv = {}, {}
    for k in H.present_keys():
        for lab, v in analyses(k).items():
            for _, a, h in v:
                if h:
                    lm, hb = re.split(r",", a)[0].strip(), H.strip_marks(h)
                    m.setdefault(lm, {}).setdefault(hb, []).append(f"{k}{lab}")
                    inv.setdefault(hb, set()).add(lm)
    for lm in sorted(m):
        if not pat or re.search(pat, lm) or any(re.search(pat, h) for h in m[lm]):
            print(f"{lm}: " + "; ".join(f"{h} ({', '.join(v[:3])}{'…' if len(v) > 3 else ''})" for h, v in m[lm].items()))
    if not pat:
        print("\nOne Hebrew for several lemmas:")
        for h, ls in sorted(inv.items()):
            if len(ls) > 1:
                print(f"  {h}: {', '.join(sorted(ls))}")


def units():
    tot = [0, 0, 0, 0]
    for k, t in TEXTS.items():
        rs = rows(k)
        verse = [r for r in rs if r["mark"] != "P"]
        c = [len({r["label"].split(".")[0] for r in verse}), len(rs), sum(len([s for s in r["segs"] if not re.search(r"(?:v\S*|segir|q\.?):$", s)]) for r in verse), sum(len(r["toks"]) for r in rs)]
        tot = [x + y for x, y in zip(tot, c)]
        print(f"{k}\t{t[0]}\t{c[0]} stanzas, {c[1]} entries ({len(rs) - len(verse)} of prose), {c[2]} half-lines, {c[3]} words\t{t[1]}\t{'drafted' if os.path.exists(H.annotated_path(k)) else ''}")
    print("total: {} stanzas, {} entries, {} half-lines, {} words".format(*tot))


def selftest():
    ok = H.cmd_selftest()
    for k in ("VS",):
        for r in rows(k):
            miss = [s for s in r["segs"] if s != "[…]" and not in_manuscript("R", s)]
            if miss and len(miss) == len(r["segs"]) and not r["mark"] or r["mark"] and not miss:
                print(f"SELFTEST: VS {r['label']}: in R by script: {not miss}; marked H: {r['label'] in VS_FROM_H}: {r['text']}")
                ok = False
    if fold("fꜹþvr") != fold("fǫður") or fold("oc") != fold("ok") or [r["label"] for r in span("HV", "6")] != ["6.1", "6.3", "6.4", "6.6", "6.7", "6.9"]:
        print("SELFTEST FAIL: fold or the division of Hávamál 6")
        ok = False
    return ok


H.HERE, H.UNITS, H.HYMN_KEYS = HERE, {k: (t[0], t[1], None, None) for k, t in TEXTS.items()}, ()
H.fl, H.flat, H.rows, H.license_text, H.lemmas_of = fold, flat, rows, license_text, lemmas_of
H.mark_tag = lambda key, mark: MARK.get(mark)
H.caps_of = lambda r: _All()
H.token_words, H.names, H.formulas, H.check_line = token_words, names, formulas, check_line
H.REQUIRED[:] = []
H.GENERATED = H.GENERATED.replace("hesiod_tools", "edda_tools")


class _All(dict):
    """Every lemma of the names table counts as a name (the analysis writes a name with its capital)."""
    def get(self, k, d=None):
        return True


H.WHOLE_WORDS.update({"לשאול", "ולשאול", "מלשד"})  # "to ask"; bare, it is a trap of 7.3
load_gates()


def main():
    a = sys.argv[1:]
    cmd, rest = (a[0] if a else ""), [x for x in a[1:] if not x.startswith("--")]
    if cmd == "units":
        return units()
    if cmd == "brief" and rest:
        return brief(*rest[:3], blind="--blind" in a)
    if cmd == "compile" and len(rest) == 2:
        return compile_(*rest)
    if cmd == "verify":
        sys.exit(0 if verify(rest, "--strict" in a) else 1)
    if cmd == "build":
        sys.exit(0 if build(rest) else 1)
    if cmd == "readings" and rest:
        return readings(*rest[:2])
    if cmd == "bellows" and rest:
        return bellows(*rest[:3])
    if cmd == "dict" and rest:
        return dictionary(rest[0])
    if cmd == "lemma" and rest:
        return cmd_lemma(rest[0])
    if cmd == "lexmap":
        return lexmap(rest[0] if rest else None)
    if cmd == "grep" and rest:
        return H.cmd_grep(rest[0], "--all" in a)
    if cmd == "selftest":
        sys.exit(0 if selftest() else 1)
    if cmd == "gates":
        for x in ("7.1", "7.2", "7.3", "8.", "3.1", "3.2"):
            for c in cells(x):
                print(" | ".join(c))
        return None
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
