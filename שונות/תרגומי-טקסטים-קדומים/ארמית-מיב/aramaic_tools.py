#!/usr/bin/env python3
"""aramaic_tools.py – the corpus tool of `ארמית-מיב/` (Imperial Aramaic from Elephantine: Ahiqar and the archives).

Usage (from the folder `שונות/תרגומי-טקסטים-קדומים/`):
    python3 -I -B ארמית-מיב/aramaic_tools.py units                       # the keys, their bases and sizes
    python3 -I -B ארמית-מיב/aramaic_tools.py skeleton KEY                # a new annotated file (refuses to overwrite)
    python3 -I -B ארמית-מיב/aramaic_tools.py fill [KEY ...]              # write the base lines (square + Latin) into the entries
    python3 -I -B ארמית-מיב/aramaic_tools.py data KEY [FROM [TO]]        # Cowley's line + the matching DEAPS (Moore) line
    python3 -I -B ארמית-מיב/aramaic_tools.py tr KEY [FROM [TO]]          # rank 3 (Moore's English) – only AFTER drafting
    python3 -I -B ארמית-מיב/aramaic_tools.py grep REGEX [--src]          # the `>` lines (or the base lines) of every key
    python3 -I -B ארמית-מיב/aramaic_tools.py verify [KEY ...] [--strict]
    python3 -I -B ארמית-מיב/aramaic_tools.py build [KEY ...]             # translation files + parallels-index.md
    python3 -I -B ארמית-מיב/aramaic_tools.py selftest

The base is Cowley 1923 (public domain), read by us from the page images: one TSV per text under
`sources/Cowley-1923--Aramaic-Papyri/` (`label<TAB>square script`; no final letter forms; `[ ]` restored as Cowley
prints it; `...` lost; `{N}` a numeral sign, in digits). DEAPS (Moore's edition, no licence: git-ignored) is shown by
`data` / `tr` for consultation only; its line is matched to Cowley's by letter similarity (`~` = the ratio).

Entry format in annotated*.rtl.md (as `stone_tools.py`, translation mode):
    ### <Cowley line label>
    `<square-script base line>`
    `<Latin transliteration>`
    > <Hebrew translation>
    - **פירוק:** …   - **תרגומים:** …   - **הקבלה:** …   - **הערות:** …
A `## …` line between entries is a section heading (copied to the clean file). `@` as the base line of a new entry is
replaced by `fill`. Lines not yet drafted are `> …` (a note; an error only with --strict).
"""
import difflib
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SRC = ROOT / "sources"
CW = "Cowley-1923--Aramaic-Papyri"
sys.path.insert(0, str(ROOT / "tools"))

P1, P2, P3 = "1-דברי-אחיקר", "2-ארכיון-מבטחיה", "3-מכתבי-הקהילה"
# key: (base tsv, project folder, title, TAD, DEAPS record id)
TEXTS = {
    "AH": ("ahiqar.tsv", P1, "דברי אחיקר", "TAD C1.1", 12283),
    # the Mibtahiah archive, in TAD order (B2.1-4, 6-11; B2.5 = Cowley 48 is a 5-line fragment, left out)
    "C5": ("C05.tsv", P2, "היתר בנייה על קיר (קאולי 5)", "TAD B2.1", 11898),
    "C6": ("C06.tsv", P2, "ויתור על קרקע (קאולי 6)", "TAD B2.2", 12364),
    "C8": ("C08.tsv", P2, "מחסיה נותן בית לבתו מבטחיה (קאולי 8)", "TAD B2.3", 12365),
    "C9": ("C09.tsv", P2, "זכות שימוש לחתן (קאולי 9)", "TAD B2.4", 12366),
    "C15": ("C15.tsv", P2, "שטר האישות של מבטחיה ואסחור (קאולי 15)", "TAD B2.6", 12368),
    "C13": ("C13.tsv", P2, "מחסיה נותן בית לבתו מבטחיה (קאולי 13)", "TAD B2.7", 12369),
    "C14": ("C14.tsv", P2, "ויתור אחרי שבועה (קאולי 14)", "TAD B2.8", 12370),
    "C20": ("C20.tsv", P2, "ויתור על תביעה (קאולי 20)", "TAD B2.9", 12371),
    "C25": ("C25.tsv", P2, "ויתור על בית (קאולי 25)", "TAD B2.10", 12362),
    "C28": ("C28.tsv", P2, "חלוקת העבדים (קאולי 28)", "TAD B2.11", 12363),
    # the community's letters (TAD A4.1-5, 7-10; A4.6 is not in Cowley)
    "C21": ("C21.tsv", P3, "מכתב הפסח (קאולי 21)", "TAD A4.1", 12277),
    "C37": ("C37.tsv", P3, "מכתב על מעשי המצרים (קאולי 37)", "TAD A4.2", 12709),
    "C38": ("C38.tsv", P3, "מכתב על המאסר (קאולי 38)", "TAD A4.3", 12358),
    "C56": ("C56.tsv", P3, "ראשי היהודים במאסר (קאולי 56)", "TAD A4.4", 12279),
    "C27": ("C27.tsv", P3, "עתירה על מעשי וידרנג (קאולי 27)", "TAD A4.5", 12267),
    "C30": ("C30.tsv", P3, "העתירה לבגוהי על המקדש (קאולי 30)", "TAD A4.7", 12278),
    "C31": ("C31.tsv", P3, "העתירה לבגוהי – הטיוטה השנייה (קאולי 31)", "TAD A4.8", 12692),
    "C32": ("C32.tsv", P3, "תזכיר בגוהי ודליה (קאולי 32)", "TAD A4.9", 12281),
    "C33": ("C33.tsv", P3, "הצעת ראשי הקהילה (קאולי 33)", "TAD A4.10", 12566),
}
PROJECT_KEYS = {P1: ["AH"], P2: [k for k in TEXTS if TEXTS[k][1] == P2], P3: [k for k in TEXTS if TEXTS[k][1] == P3]}


def ann_path(key):
    return HERE / TEXTS[key][1] / ("annotated.rtl.md" if key == "AH" else f"annotated-{key}.rtl.md")


def tr_path(key):
    return HERE / TEXTS[key][1] / ("translation.rtl.md" if key == "AH" else f"translation-{key}.rtl.md")


NIQQUD = re.compile(r"[֑-ֽֿ-ׇ]")  # keeps the maqaf (U+05BE)
FINALS = str.maketrans("ךםןףץ", "כמנפצ")
LATIN = dict(zip("אבגדהוזחטיכלמנסעפצקרשת",
                 ["ʾ", "b", "g", "d", "h", "w", "z", "ḥ", "ṭ", "y", "k", "l", "m", "n", "s", "ʿ", "p", "ṣ", "q", "r", "š", "t"]))

# ---------------------------------------------------------------------------------------------------------------------
# Gates (renderings.md §6): a Hebrew word only where its licensing Aramaic word is in the line (letters, finals
# normalized, brackets removed); "(?!)" = never in a line. Anchored on whole words, with the Hebrew prefixes.
PFX = r"(?:^|(?<=[\s\[(⟨:;,.\"״'׳־]))ו?(?:ש|כש)?[בלהמכ]?ה?"
END = r"(?=$|[\s\]),.:;!?\"״'׳־⟩…])"


def W(stem):
    return re.compile(PFX + "(?:" + stem + ")" + END)


RESERVED = [
    # the Torah's cult words: each only for its Aramaic cognate
    (W(r"מנחה|מנחת|מנחות"), r"מנח", "מִנְחָה only for mnḥh"),
    (W(r"לבונה|לבונת"), r"לבונ|לבנ", "לְבוֹנָה only for lbwnh"),
    (W(r"עולה|עולת|עולות"), r"עלו|עלת", "עוֹלָה (offering) only for ʿlwh / ʿlt"),
    (W(r"מזבח|מזבחות"), r"מדבח", "מִזְבֵּחַ only for mdbḥ"),
    (W(r"זבח|זבחים|נזבח|יזבחו"), r"דבח|זבח", "זֶבַח only for dbḥ"),
    (W(r"מקדש|מקדשו|מקדשנו"), r"אגור", "מִקְדָּשׁ only for ʾgwr (Akk. ekurru)"),
    (W(r"היכל|היכלו"), r"היכל|הכל", "הֵיכָל only for hykl (the palace)"),
    (W(r"כוהן|כהן|כוהנים|כהנים|כוהני|כהני"), r"כהנ", "כֹּהֵן only for khn"),
    (W(r"כומר|כמרים|כומרי|כמרי"), r"כמר", "כֹּמֶר only for kmr (Egyptian priests; 2 Kgs 23:5)"),
    (W(r"פסח|הפסח"), r"פסח", "פֶּסַח only for psḥ"),
    (W(r"מצות|מצה"), r"פטיר", "מַצּוֹת only for pṭyr"),
    (W(r"חמץ|חמוץ"), r"חמיר|חמע", "חָמֵץ only for ḥmyr"),
    (W(r"צדקה|צדק|צדיק"), r"צדי?ק", "the root צדק only for ṣdq"),
    (W(r"עולם|עולמים|לעולם|העולם"), r"עלמ", "עוֹלָם only for ʿlm"),
    (W(r"שנא|שנאתי|שנאה|שונא|שנאת|ישנא|תשנא|שונאי|שונאיך"), r"שנא|שאנ", "שׂנא only for śnʾ (the divorce formula; Deut 24:3)"),
    (W(r"מוהר|מהרה"), r"מהר", "מֹהַר only for mhr"),
    (W(r"חוטר|חטר"), r"חטר", "חֹטֶר only for ḥṭr"),
    (W(r"עצה|עצתו|עצתי|יועץ|יעץ|ייעץ"), r"עטה|עטת|יעט|עטת", "עֵצָה / יָעַץ only for ʿṭh / yʿṭ"),
    (W(r"סופר|הסופר|ספר|ספרא|ספרים"), r"ספר", "סֵפֶר / סוֹפֵר only for spr"),
    (W(r"עזקה|עזקת|עזקתו"), r"עזק", "עִזְקָה only for ʿzqh"),
    (W(r"שליט|שליטה|שליטים"), r"שליט|שלט", "שַׁלִּיט only for šlyṭ"),
    (W(r"אלוהי|אלהי"), r"אלה", "אֱלֹהֵי (הַשָּׁמַיִם) only for ʾlh (šmyʾ)"),
    # never in a line (the apparatus discusses them)
    (W(r"שבט"), r"שבט", "שֵׁבֶט never: Ahiqar has ḥṭr (Prov 13:24 has שבט: the apparatus); the month שְׁבָט is licensed by its own name"),
    (W(r"אלוהים|אלהים|האלוהים|האלהים"), r"(?!)", "אֱלֹהִים never (ʾlhyʾ = הָאֵלִים / ʾlhʾ = הָאֵל)"),
    (W(r"ברית|תורה|מצוה|מצווה"), r"(?!)", "ברית / תורה / מצווה never (none in these texts)"),
    (W(r"משיח|נביא|מלאך"), r"נרשה", "משיח / נביא / מלאך never (licence: נרשה, whose Hebrew is the verb נָבִיא 'we shall bring (suit)')"),
    (W(r"שאול|גיהנום"), r"(?!)", "שאול never (Ahiqar's dead go to no named place)"),
]
# words that must be vocalized in a `>` line (unvocalized they read as another word)
TRAPS = [
    (W(r"יב"), "יֵב (Elephantine) – always vocalized"),
    (W(r"יהו"), "יָהוּ (the god YHW) – always vocalized"),
    (W(r"נדן|נדין"), "נָדִן (Ahiqar's nephew) reads 'sheath' – vocalize"),
    (W(r"כרש|כרשים"), "כַּרְשׁ (the weight) reads 'Cyrus' – vocalize"),
    # no ש prefix: `שאל` "asked" is a common verb, not ש + אל
    (re.compile(PFX.replace("(?:ש|כש)?", "(?:כש)?") + "(?:אל)" + END), "אֵל (a god) / אֶל (to): vocalize the god"),
    (W(r"מהר"), "מֹהַר (bride-price) reads 'quickly' – vocalize"),
    (W(r"ענני"), "עֲנָנִי (a name) reads 'my cloud' – vocalize"),
    (W(r"חנום|חנוב"), "חְנוּם (Khnum) – vocalize"),
    (W(r"סון"), "סְוֵן (Syene) – vocalize"),
    (W(r"אשור"), "אַשּׁוּר – vocalize"),
]


def strip_niqqud(s):
    return NIQQUD.sub("", unicodedata.normalize("NFC", s))


def plain_word_text(s):
    return strip_niqqud(s).replace("־", " ")


def letters(s):
    return re.sub(r"[^א-ת]", "", strip_niqqud(s).translate(FINALS))


# ---------------------------------------------------------------------------------------------------------------------
def read_base(key):
    path = SRC / CW / TEXTS[key][0]
    rows = []
    if not path.exists():
        return rows
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        label, text = line.split("\t", 1)
        rows.append((label.strip(), text.strip()))
    return rows


def translit(square):
    return unicodedata.normalize("NFC", "".join(LATIN.get(ch, ch) for ch in square))


def parse_annotated(key):
    path = ann_path(key)
    if not path.exists():
        return None, []
    lines = path.read_text(encoding="utf-8").splitlines()
    entries, cur, pending = [], None, []
    for i, line in enumerate(lines):
        if line.startswith("### "):
            cur = {"label": line[4:].strip(), "idx": i, "base": [], "tr": None, "headings": pending, "body": []}
            pending = []
            entries.append(cur)
            continue
        if line.startswith("## "):
            pending.append(line[3:].strip())
            cur = None
            continue
        if cur is None:
            continue
        if cur["tr"] is None and line.startswith("`") and line.endswith("`"):
            cur["base"].append(line.strip("`"))
        elif cur["tr"] is None and line.startswith(">"):
            cur["tr"] = line[1:].strip()
        else:
            cur["body"].append(line)
    return lines, entries


# ---------------------------------------------------------------------------------------------------------------------
_DEAPS = {}


def deaps_lines(key):
    if key in _DEAPS:
        return _DEAPS[key]
    p = SRC / "DEAPS" / "raw" / f"{TEXTS[key][4]}.html"
    if not p.exists():
        _DEAPS[key] = []
        return []
    from deaps2md import parse
    _, ed = parse(str(p))
    if key == "AH":  # the upper (Ahiqar) text: the recto columns of the plates, not the erased customs account
        ed = [l for l in ed if l["side"] == "recto" and "pal" not in l["part"]]
    _DEAPS[key] = ed
    return ed


def match_deaps(key, text):
    a = letters(text)
    best, br = None, 0.0
    for l in deaps_lines(key):
        r = difflib.SequenceMatcher(None, a, letters(l["text"]), autojunk=False).ratio()
        if r > br:
            best, br = l, r
    return best, br


def in_range(label, frm, to, labels):
    if frm is None:
        return True
    i = labels.index(label)
    lo = labels.index(frm) if frm in labels else 0
    hi = labels.index(to) if to in labels else len(labels) - 1
    return lo <= i <= hi


def cmd_data(key, frm, to, with_tr=False):
    rows = read_base(key)
    labels = [l for l, _ in rows]
    _, entries = parse_annotated(key)
    heb = {e["label"]: e["tr"] for e in entries}
    for label, text in rows:
        if not in_range(label, frm, to, labels):
            continue
        d, r = match_deaps(key, text)
        print(f"### {label}")
        print(f"  Cowley: {text}")
        if d:
            where = " ".join(x for x in (d['part'], d['side'], d['column'], d['line']) if x) or f"line {d['seq']}"
            print(f"  DEAPS ({where}, ~{r:.2f}): {d['text']}")
            if with_tr:
                print(f"  Moore: {d['tr']}")
        if heb.get(label) and not heb[label].startswith("…"):
            print(f"  > {heb[label]}")


def cmd_units():
    for k, t in TEXTS.items():
        rows = read_base(k)
        _, e = parse_annotated(k)
        done = sum(1 for x in e if x["tr"] and not x["tr"].startswith("…"))
        print(f"{k:4} {t[3]:10} {t[1]}/{ann_path(k).name:24} base {len(rows):4} lines, drafted {done:4}, DEAPS {len(deaps_lines(k))}")


def cmd_skeleton(key):
    p = ann_path(key)
    if p.exists():
        sys.exit(f"{p} exists: not overwritten")
    rows = read_base(key)
    if not rows:
        sys.exit(f"no base for {key}: {SRC / CW / TEXTS[key][0]}")
    out = [f"# {TEXTS[key][2]} – annotated ({TEXTS[key][3]}; Cowley 1923)", ""]
    for label, text in rows:
        out += [f"### {label}", "`@`", "> …", ""]
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(out), encoding="utf-8")
    cmd_fill([key])


def cmd_fill(keys):
    for key in keys:
        base = dict(read_base(key))
        path = ann_path(key)
        if not path.exists():
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        out, i = [], 0
        while i < len(lines):
            line = lines[i]
            out.append(line)
            i += 1
            if line.startswith("### "):
                label = line[4:].strip()
                while i < len(lines) and lines[i].startswith("`") and lines[i].endswith("`"):
                    i += 1
                if label in base:
                    out += ["`" + base[label] + "`", "`" + translit(base[label]) + "`"]
        path.write_text("\n".join(out) + "\n", encoding="utf-8")
        print(f"{key}: filled {path.relative_to(ROOT)}")


def check_translation(key, label, text, tr, problems):
    heb = plain_word_text(tr).replace("[", " ").replace("]", " ")
    lic = strip_niqqud(text).translate(FINALS).replace("[", "").replace("]", "")
    for rx, licence, note in RESERVED:
        for m in rx.finditer(heb):
            if not re.search(licence, lic):
                problems.append(f"{key} {label}: reserved word `{m.group(0).strip()}` without its source word – {note}")
    raw = unicodedata.normalize("NFC", tr).replace("־", " ")
    for tok in re.findall(r"[א-ת֑-ׇ]+", raw):
        if NIQQUD.search(tok):
            continue
        for rx, note in TRAPS:
            if rx.search(" " + tok + " "):
                problems.append(f"{key} {label}: trap `{tok}` – {note}")
    for num in re.findall(r"\{(\d+)\}", text):
        if num not in re.findall(r"\d+", tr):
            problems.append(f"{key} {label}: the numeral {num} of the base is not in the translation")


def build_clean(key, entries):
    title = TEXTS[key][2]
    intro = HERE / TEXTS[key][1] / f"translation--intro-{key}.rtl.md"
    out = [f"# {title}", ""]
    if intro.exists():
        out += intro.read_text(encoding="utf-8").rstrip().splitlines() + [""]
    for e in entries:
        for h in e["headings"]:
            out += [f"## {h}", ""]
        if not e["tr"]:
            continue
        out.append(f"**{e['label']}** {e['tr']}")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def combined_text(ks):
    return "\n\n".join(tr_path(k).read_text(encoding="utf-8").rstrip() for k in ks) + "\n"


def cmd_verify(keys, strict):
    total = 0
    for key in keys:
        problems, notes = [], []
        base_rows = read_base(key)
        lines, entries = parse_annotated(key)
        if lines is None:
            print(f"{key}: no annotated file yet")
            total += 1 if strict else 0
            continue
        if [e["label"] for e in entries] != [l for l, _ in base_rows]:
            problems.append(f"{key}: the entries are not the base's labels (in order)")
        base = dict(base_rows)
        for e in entries:
            if e["label"] in base and e["base"] != [base[e["label"]], translit(base[e["label"]])]:
                problems.append(f"{key} {e['label']}: the base lines differ from the source (run fill)")
            if not e["tr"]:
                problems.append(f"{key} {e['label']}: no `>` line")
                continue
            if e["tr"].startswith("…"):
                (problems if strict else notes).append(f"{key} {e['label']}: not drafted yet")
                continue
            if e["tr"].count("[") != e["tr"].count("]"):
                notes.append(f"{key} {e['label']}: unbalanced brackets (a restoration across lines?)")
            if e["label"] in base:
                check_translation(key, e["label"], base[e["label"]], e["tr"], problems)
        tp = tr_path(key)
        if not tp.exists() or tp.read_text(encoding="utf-8") != build_clean(key, entries):
            problems.append(f"{key}: {tp.name} is not the build of the annotated file (run build)")
        for n in notes:
            print("  note:", n)
        for p in problems:
            print("  PROBLEM:", p)
        print(f"{key}: {len(entries)} entries, {len(problems)} problems")
        total += len(problems)
    for proj, ks in PROJECT_KEYS.items():
        if proj == P1 or not set(ks) <= set(keys) or not all(tr_path(k).exists() for k in ks):
            continue
        p = HERE / proj / "translation.rtl.md"
        if not p.exists() or p.read_text(encoding="utf-8") != combined_text(ks):
            print(f"  PROBLEM: {proj}/translation.rtl.md is not the build of its texts (run build)")
            total += 1
    print(f"TOTAL: {total} problems")
    return 1 if total else 0


TAG = re.compile(r"\[(cognate|equivalent|divergence|absent)\]")


def build_parallels():
    rows = []
    for key, t in TEXTS.items():
        _, entries = parse_annotated(key)
        for e in entries:
            for line in e["body"]:
                if line.startswith("- **הקבלה:**") and TAG.search(line):
                    rows.append((t[2], e["label"], line[len("- **הקבלה:**"):].strip()))
    out = ["# Parallels index – ארמית מיב", "",
           "Generated by `aramaic_tools.py build` from the **הקבלה** bullets of every annotated file (do not edit by hand;",
           "the key findings are in `corpus.md`).", "", "| Text | Line | Parallel |", "|---|---|---|"]
    out += [f"| {t} | {l} | {p.replace('|', '¦')} |" for t, l, p in rows]
    (HERE / "parallels-index.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"parallels-index.md: {len(rows)} rows")


def cmd_build(keys):
    for key in keys:
        _, entries = parse_annotated(key)
        if not entries:
            continue
        tr_path(key).write_text(build_clean(key, entries), encoding="utf-8")
        print(f"{key}: wrote {tr_path(key).relative_to(HERE)}")
    for proj, ks in PROJECT_KEYS.items():
        if proj != P1 and all(tr_path(k).exists() for k in ks):
            (HERE / proj / "translation.rtl.md").write_text(combined_text(ks), encoding="utf-8")
            print(f"wrote {proj}/translation.rtl.md")
    build_parallels()


def cmd_grep(rx, src):
    r = re.compile(rx)
    for key in TEXTS:
        if src:
            for l, t in read_base(key):
                if r.search(t):
                    print(f"{key} {l}: {t}")
        else:
            _, entries = parse_annotated(key)
            for e in entries:
                if e["tr"] and r.search(strip_niqqud(e["tr"])):
                    print(f"{key} {e['label']}: {e['tr']}   ‖ {e['base'][0] if e['base'] else ''}")


def cmd_selftest():
    fails = 0

    def expect(cond, what):
        nonlocal fails
        if not cond:
            fails += 1
            print("FAIL:", what)

    def hits(heb, base):
        p = []
        check_translation("T", "1", base, heb, p)
        return p
    expect(hits("מִנְחָה וּלְבוֹנָה וְעוֹלָה", "מנחה ולבונה ועלוה") == [], "the cult triad licensed")
    expect(hits("וְעוֹלָה", "ומנחה") != [], "עולה without עלוה fails")
    expect(hits("אַל תַּחְשׂךְ בִּנְךָ מִן הַשֵּׁבֶט", "אל תהחשכ ברכ מנ חטר") != [], "שבט never")
    expect(hits("מִן הַחֹטֶר", "מנ חטר") == [], "חטר licensed")
    expect(hits("הַמִּקְדָּשׁ אֲשֶׁר לְיָהוּ", "אגורא זי יהו") == [], "מקדש licensed by אגורא; יהו vocalized")
    expect(hits("המקדש אשר ליהו", "אגורא זי יהו") != [], "unvocalized יהו is a trap")
    expect(hits("בְּיֵב הַבִּירָה", "ביב בירתא") == [], "יב vocalized passes")
    expect(hits("ביב הבירה", "ביב בירתא") != [], "unvocalized יב is a trap")
    expect(hits("עַד עוֹלָם", "עד עלמ") == [], "עולם licensed by עלמ")
    expect(hits("לְעוֹלָם", "כל יומ") != [], "עולם without עלמ fails")
    expect(hits("שָׂנֵאתִי", "שנאת") == [], "שנא licensed")
    expect(hits("כֶּסֶף 5 שְׁקָלִים", "כספ {5} שקלנ") == [], "numeral present")
    expect(hits("כֶּסֶף שְׁקָלִים", "כספ {5} שקלנ") != [], "numeral missing")
    expect(hits("בְּשֻׁלְחָנוֹ", "") == [], "no stray hit")
    expect(hits("וְהָאֱלֹהִים", "אלהיא") != [], "אלהים never")
    expect(hits("לֵאלֹהֵי הַשָּׁמַיִם", "לאלה שמיא") == [], "אלהי השמים licensed")
    print(f"selftest: {fails} failures")
    return 1 if fails else 0


def main(argv):
    if not argv:
        print(__doc__)
        return 0
    cmd, rest = argv[0], argv[1:]
    strict = "--strict" in rest
    args = [a for a in rest if not a.startswith("--")]
    keys = args or list(TEXTS)
    if cmd == "units":
        cmd_units()
    elif cmd == "skeleton":
        cmd_skeleton(args[0])
    elif cmd == "fill":
        cmd_fill(keys)
    elif cmd in ("data", "tr"):
        cmd_data(args[0], args[1] if len(args) > 1 else None, args[2] if len(args) > 2 else (args[1] if len(args) > 1 else None), cmd == "tr")
    elif cmd == "grep":
        cmd_grep(args[0], "--src" in rest)
    elif cmd == "verify":
        return cmd_verify(keys, strict)
    elif cmd == "build":
        cmd_build(keys)
    elif cmd == "selftest":
        return cmd_selftest()
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
