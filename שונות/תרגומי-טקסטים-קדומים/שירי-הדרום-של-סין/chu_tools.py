#!/usr/bin/env python3
"""chu_tools.py – the corpus tool of `שירי-הדרום-של-סין/` (the Chuci core: Li Sao, Nine Songs, Tianwen, the two Summons).

Usage (from any directory; KEY = LS JG TW ZH DZ, or `all`):
    python3 -I -B chu_tools.py convert                  # rebuild base.tsv and the Unihan rows from sources/ (committed: rarely needed)
    python3 -I -B chu_tools.py units                    # lines, graphs, how much is drafted
    python3 -I -B chu_tools.py lines KEY [FROM [TO]]    # the text, the variants, Wang Yi's note (2nd c.), Unihan's glosses. No Hebrew, no translation
    python3 -I -B chu_tools.py zhu KEY REGEX            # Zhu Xi's commentary (12th c.) around a string of the text
    python3 -I -B chu_tools.py hong KEY REGEX           # Wang Yi AND Hong Xingzu's supplement (12th c.) around a string
    python3 -I -B chu_tools.py old KEY                  # the old translations (Hervey 1870: LS; Waley 1918: JG 10; Waley 1919: DZ) – refused until KEY is drafted
    python3 -I -B chu_tools.py conc REGEX               # every occurrence in the five texts, with our Hebrew (--blind: without it)
    python3 -I -B chu_tools.py grep REGEX               # the drafted `>` lines (niqqud ignored)
    python3 -I -B chu_tools.py lexmap [KEY …]           # source word → Hebrew and back, from the פירוק bullets: only the splits
    python3 -I -B chu_tools.py compile KEY FILE         # a compact draft → entries of annotated-KEY.rtl.md (format below)
    python3 -I -B chu_tools.py verify KEY|all [--strict]
    python3 -I -B chu_tools.py build                    # translation.rtl.md of the four projects
    python3 -I -B chu_tools.py selftest

A draft: blocks of lines. `@ heading` before the first line of a section; `12 Hebrew line`; `= 帝 הריבון; 苗裔 צאצא :: descendant` (every
graph of the line but the particles in SMALL must stand in an item, in the text's order); then notes `ה: ` (הערות), `ק: ` (הקבלה), `נ: ` (נוסח),
`ת: ` (תרגומים), `ש: ` (a footnote under the clean text). The breath sign ` ·` at a line's end is added by the tool, inside a line by hand.
A repeated compile of a line replaces it.

The fixed names, terms and gates are read from renderings.md (tables with a `Chinese | Hebrew` head marked `[checked]`) and the tables below.
"""
import collections
import importlib.util
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "sources"
_spec = importlib.util.spec_from_file_location("zhou_tools", HERE.parent / "סין-של-תקופת-הברונזה" / "zhou_tools.py")
zhou = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(zhou)
bare, cj, P, E = zhou.bare, zhou.cj, zhou.P, zhou.E

KEYS = {  # key: (folder, Kanripo file, Zhu Xi's file, Hebrew title)
    "LS": ("1-לי-סאו", "001", "001", "לִי סָאו (離騷)"),
    "JG": ("2-תשעת-השירים", "002", "002", "תשעת השירים (九歌)"),
    "TW": ("3-שאלות-השמים", "003", "003", "שאלות השמים (天問)"),
    "ZH": ("4-הקריאות-לנפש", "009", "007", "הקריאה לנפש (招魂)"),
    "DZ": ("4-הקריאות-לנפש", "010", "007", "הקריאה הגדולה (大招)"),
}
PROJECTS = {d: [k for k in KEYS if KEYS[k][0] == d] for d in dict.fromkeys(v[0] for v in KEYS.values())}
BASE = HERE / "base.tsv"
BREATH = "兮些只"  # the cries without a sense: shown by one sign
SMALL = set("兮些只之而以其夫乎於于也矣焉哉者曰為乃則且所與與")
UND = "טרם תורגם"
# the TLS text cuts or joins a few lines wrongly (no graph is touched; the doubled half-line of JG 10.5 is dropped)
MEND = [("撰體協脅，鹿\n何膺之？", "撰體協脅，\n鹿何膺之？"), ("何親揆發\n足，", "何親揆發足，"), ("皆歸射𥷚，而無害厥躬。", "皆歸射𥷚，\n而無害厥躬。"),
        ("簡狄在臺，嚳何宜？", "簡狄在臺，\n嚳何宜？"), ("玄鳥致貽，女何喜？", "玄鳥致貽，\n女何喜？"), ("何聖人之一德，卒其異方？", "何聖人之一德，\n卒其異方？"),
        ("凌余陣兮躐余行，凌休陣兮躐余行，", "凌余陣兮躐余行，"), ("曰：\n遂古之初，", "曰：遂古之初，"), ("歸來！\n恐自遺災些。", "歸來！恐自遺災些。"),
        ("煎鰿𦞦雀，\n遽爽存只。", "煎鰿𦞦雀，遽爽存只。"), ("歸來兮！\n不可以久淫些。", "歸來兮！不可以久淫些。"), ("歸來兮！\n不可以久些。", "歸來兮！不可以久些。"), ("尚三王\n只。", "尚三王只。")]


# ---- the base ------------------------------------------------------------------------------------------------------------
def kan(sub, n):
    d = next((SRC / "Kanripo").glob(sub + "--*"))
    return (d / f"{sub}_{n}.txt").read_text(encoding="utf-8")


def tls(key):
    out = []
    for l in kan("KR4a0001", KEYS[key][1]).split("\n"):
        if l.startswith("#"):
            continue
        for x in re.sub(r"<pb:[^>]*>|<$", "\n", l).replace("¶", "\n").split("\n"):
            if cj(x) and not x.startswith("** "):
                out.append(x.strip())
    t = "\n".join(out)
    for a, b in MEND:
        t = t.replace(a, b)
    rows, song, n = [], 0, 0
    for l in t.split("\n"):
        m = re.match(r"2\.(\d+)(.+)$", l)
        if m:
            song, n = int(m.group(1)), 0
            continue
        n += 1
        rows.append((f"{song}.{n}" if key == "JG" else str(n), l))
    return rows


def songs():
    return dict(re.findall(r"2\.(\d+)([^<\n¶]+)", kan("KR4a0001", "002")))


def commentary(sub, n):
    """An old edition as one string: the text, each note in ( )."""
    raw = "".join(l.replace("¶", "") for l in kan(sub, n).split("\n") if not l.startswith(("#", "<pb"))).replace("　", "")
    return raw.replace(")(", "").replace("/", "")


def align(whole, other):
    """For each graph position of `whole` the difference of an edition's text (its notes removed) from it."""
    t = cj(re.sub(r"\([^)]*\)", "", other))
    return zhou.differences(whole, t)


def cmd_convert():
    rows = []
    for key, (_, f, z, _) in KEYS.items():
        rs = tls(key)
        whole = "".join(cj(t) for _, t in rs)
        wit = {"王": commentary("KR4a0002", f), "朱": commentary("KR4a0004", z)}
        name = {"LS": "離騷", "JG": "九歌", "TW": "天問", "ZH": "招魂"}.get(key)
        if name:
            w = (SRC / "Wikisource-zh--Chuci" / f"{name}.txt").read_text(encoding="utf-8")
            w = re.sub(r"\{\{header.*?\n\}\}", "", w, flags=re.S)
            wit["維"] = re.sub(r"〈[^〉]*〉|<[^>]*>|==+.*?==+|\{\{[^}]*\}\}|（[^）]*）", "", w)
        notes = collections.defaultdict(list)
        for w, t in wit.items():
            for a, b, x, y in align(whole, t):
                if len(y) <= 3 and len(x) <= 3 and (x or w != "維"):  # what Wikisource adds are its notes; longer runs are headings, prefaces, the other Summons
                    notes[a].append(f"{w} {x or '∅'}→{y or '∅'}")
        pos = 0
        for lab, t in rs:
            size = len(cj(t))
            rows.append((key, lab, t, "; ".join(v for a in sorted(notes) if pos <= a < pos + size for v in notes[a])))
            pos += size
        print(key, len(rs), "lines", len(whole), "graphs", sum(1 for r in rows if r[0] == key and r[3]), "lines with a variant")
    BASE.write_text("".join("\t".join(r) + "\n" for r in rows), encoding="utf-8")


def base(key=None):
    rows = [l.split("\t") for l in BASE.read_text(encoding="utf-8").splitlines()]
    return [tuple(r[1:]) for r in rows if r[0] == key]


def pick(key, a=None, b=None):
    rows = base(key)
    labs = [r[0] for r in rows]
    if not a:
        return rows
    i = labs.index(a) if a in labs else next(i for i, x in enumerate(labs) if x.startswith(a + "."))
    b = b or a
    j = labs.index(b) if b in labs else max(i for i, x in enumerate(labs) if x.startswith(b + "."))
    return rows[i:j + 1]


_NOTE = {}


def wang(key, full=False):
    """label → Wang Yi's note that follows the line (with full=True Hong Xingzu's supplement too)."""
    if (key, full) in _NOTE:
        return _NOTE[key, full]
    t = commentary("KR4a0002", KEYS[key][1])
    text, notes = [], {}
    for m in re.finditer(r"\(([^)]*)\)|([^()]+)", t):
        if m.group(2):
            text += [c for c in cj(m.group(2))]
        elif text:
            s = m.group(1) if full else re.split("[補𥙷]曰", m.group(1))[0]
            notes[len(text) - 1] = notes.get(len(text) - 1, "") + s
    rows = base(key)
    whole = "".join(cj(r[1]) for r in rows)
    import difflib
    a2b = {}
    for bl in difflib.SequenceMatcher(None, whole, "".join(text), autojunk=False).get_matching_blocks():
        for k in range(bl.size):
            a2b[bl.a + k] = bl.b + k
    out, pos = {}, 0
    for lab, tx, _ in rows:
        n = len(cj(tx))
        out[lab] = " ".join(notes[a2b[i]] for i in range(pos, pos + n) if i in a2b and a2b[i] in notes and notes[a2b[i]])
        pos += n
    _NOTE[key, full] = out
    return out


def cmd_lines(key, a, b):
    w, seen = wang(key), set()
    for lab, t, var in pick(key, a, b):
        print(f"### {lab}  {t}" + (f"    ‖ {var}" if var else ""))
        if w.get(lab):
            print("    王: " + w[lab])
        new = [c for c in dict.fromkeys(cj(t)) if c not in seen]
        seen.update(new)
        print("    " + " · ".join(f"{c} {zhou.gloss(c)[0]} {zhou.gloss(c)[1][:60]}" for c in new))


def cmd_comm(sub, key, rx):
    t = commentary(sub, KEYS[key][1] if sub == "KR4a0002" else KEYS[key][2])
    for m in list(re.finditer(rx, t))[:4]:
        print("… " + t[max(0, m.start() - 60):m.end() + 900] + " …\n")


def cmd_old(key):
    es = parse(key)
    if len([e for e in es if e["heb"]]) < len(base(key)):
        raise SystemExit("refused: the old translations open only when every line of the text is drafted")
    if key == "LS":
        print((SRC / "Hervey-Saint-Denys-1870--Li-sao" / "ocr.txt").read_text(encoding="utf-8"))
    for k, f in (("JG", "battle"), ("DZ", "great-summons")):
        if key == k:
            print((SRC / "Waley-1918-1919--Gutenberg" / f"{f}.txt").read_text(encoding="utf-8"))


# ---- the annotated files ---------------------------------------------------------------------------------------------------
def ann(key):
    return HERE / KEYS[key][0] / f"annotated-{key}.rtl.md"


def parse(key):
    p = ann(key)
    if not p.exists():
        return []
    out, cur, heads = [], None, []
    for l in p.read_text(encoding="utf-8").splitlines():
        if l.startswith("### "):
            cur = {"label": l[4:].strip(), "src": None, "heb": None, "body": [], "heads": heads}
            heads = []
            out.append(cur)
        elif l.startswith("## "):
            heads.append(l[3:].strip())
            cur = None
        elif cur is not None:
            if cur["src"] is None and l.startswith("`"):
                cur["src"] = l.strip().strip("`")
            elif cur["heb"] is None and l.startswith("> "):
                cur["heb"] = l[2:].strip()
            elif l.strip():
                cur["body"].append(l)
    return out


BUL = {"ה": "הערות", "ק": "הקבלה", "נ": "נוסח", "ת": "תרגומים", "ש": "הערת שוליים"}


def cmd_compile(key, path):
    texts = {r[0]: r[1] for r in base(key)}
    order = [r[0] for r in base(key)]
    old = {e["label"]: e for e in parse(key)}
    cur, head, new, bad = None, [], {}, 0
    for l in Path(path).read_text(encoding="utf-8").splitlines():
        if not l.strip():
            continue
        if l.startswith("@ "):
            head.append(l[2:].strip())
        elif re.match(r"\d", l):
            lab, heb = l.split(" ", 1)
            if lab not in texts:
                raise SystemExit(f"no line {lab}")
            if cj(texts[lab])[-1] in BREATH:
                heb = heb.rstrip().rstrip(",") + " ·"
            cur = {"label": lab, "src": texts[lab], "heb": heb.strip(), "body": [], "heads": head or old.get(lab, {}).get("heads", [])}
            head = []
            new[lab] = cur
        elif l.startswith("= "):
            t, at, items = cj(texts[cur["label"]]), 0, []
            for it in l[2:].split(";"):
                zh, _, he = it.strip().partition(" ")
                he, _, gl = he.partition("::")
                i = t.find(zh, at)
                if i < 0:
                    print(f"{cur['label']}: `{zh}` is not in the line (after the item before it)"); bad += 1
                    continue
                miss = [c for c in t[at:i] if c not in SMALL]
                if miss:
                    print(f"{cur['label']}: no item for {''.join(miss)}"); bad += 1
                at = i + len(zh)
                items.append(f'`{zh}`' + (f' – "{gl.strip()}"' if gl.strip() else "") + f' ("{he.strip()}")')
            miss = [c for c in t[at:] if c not in SMALL]
            if miss:
                print(f"{cur['label']}: no item for {''.join(miss)}"); bad += 1
            cur["body"].append("- **פירוק:** " + "; ".join(items) + ".")
        else:
            m = re.match(r"([הקנתש]): (.*)$", l)
            if not m:
                raise SystemExit(f"cannot read: {l}")
            cur["body"].append(f"- **{BUL[m.group(1)]}:** {m.group(2).strip()}")
    old.update(new)
    top = f"# {KEYS[key][3]} – תרגום מוער\n\n---\n"
    if ann(key).exists():
        top = ann(key).read_text(encoding="utf-8").split("\n---\n")[0] + "\n---\n"
    out = [top]
    for lab in order:
        e = old.get(lab)
        if not e:
            continue
        out += [f"## {h}\n" for h in e["heads"]]
        out += [f"### {lab}\n`{e['src']}`\n> {e['heb']}\n" + "\n".join(e["body"]) + "\n"]
    ann(key).parent.mkdir(exist_ok=True)
    ann(key).write_text("\n".join(out), encoding="utf-8")
    print(f"{key}: {len(new)} lines compiled, {len(old)}/{len(order)} in the file, {bad} faults")


# ---- the checks ------------------------------------------------------------------------------------------------------------
def tables():
    """The [checked] tables of renderings.md: [(Chinese regex, [Hebrew strings], both ways?)]."""
    out, on = [], False
    for l in (HERE / "renderings.md").read_text(encoding="utf-8").splitlines():
        if l.startswith("#"):
            on = "[checked]" in l
        elif on and l.startswith("| ") and not l.startswith("| Chinese"):
            c = [x.strip() for x in re.split(r"(?<!\\)\|", l)[1:-1]]
            heb = re.findall(r"`([^`]+)`", c[1])
            if heb:
                out.append((c[0].replace("\\|", "|"), [bare(h) for h in heb]))
    return out


def rx(h):
    """A fixed Hebrew string, its prefixes allowed, final letters eased."""
    s = re.escape(h).replace(r"\ ", "[ ־]").replace("\\־", "[ ־]")
    for a, b in ("ךכ", "םמ", "ןנ", "ףפ", "ץצ"):
        s = re.sub(f"{a}$", f"[{a}{b}]", s)
    return r"(?<![א-ת׳])[ושכבלמה]{0,4}" + s


TERMS = [("天", "天", P + r"(?:שמים|שמי)" + E), ("帝", "帝", r"ריבון"), ("德", "德", r"(?<![א-ת])ו?(?:ש|כש)?[במכ]?ה?(?:מעלה|מעלת|מעלתו|מעלתם|מעלתן|מעלות|מעלתי)" + E),
         ("龍", "[龍虬螭蛟]", r"דרקו[ןנ]"), ("魂", "魂", r"נפש"), ("魄", "魄", P + r"נשמ(?:ה|ות|ת)" + E), ("靈", "[靈藑]", r"פלא"), ("鬼", "鬼", r"רוח(?:ות)?־ה?מת")]
NEVER = [r for r in zhou.NEVER if 'יאנג' not in r[0]] + [
    (r'(?<![א-ת׳־])ו?[בהלמ]?ה?(?:יין ויאנג|קארמה|אנרגיה|הרמוניה)' + E, 'never: the later cosmology (陰陽 is `הצל והשמש`)'),
    (P + r"(?:דודי|דודים|רעיתי|רעיה|שושנה|שושנים|כרם|כרמים|תפוח|נרד|כרכום|אפריון|ערוגה|ערוגת)" + E, "the Song of Songs' word: the apparatus's"),
    (P + r"(?:הללויה|מזמור|תפילה|תהילים|ישועות)" + E, "the Psalms' word"),
    (r"אשרי" + E, "the Psalms' word"), (P + r"רקיע" + E, "never"), (P + r"ניחוח" + E, "never: 芳 is `ריחני`"), (P + r"(?:גן עדן|עדן)" + E, "never"),
    (P + r"(?:דרדר|קוץ)" + E, "Gen 3:18: never"),
]
GATED = [
    (P + r"(?:נחש|נחשים|נחשי)" + E, "蛇|虺|蝮", "נחש only for 蛇, 虺, 蝮"),
    (P + r"(?:בושם|הבושם)" + E, "蘭", "בושם only in 蘭 `עשב־הבושם`"),
    (P + r"(?:קינמון|הקינמון)" + E, "桂", "only for 桂"), (P + r"לענה" + E, "艾|蕭|蒿", "only for 艾"),
]
# bare strings that are heard as another word; every misheard word a reader finds is added here
TRAPS = [
    (r"(?<![א-ת֑-ׇ])לאן(?![א-ת֑-ׇ])", "לאן ('whither'): 蘭 is `עשב־הבושם`"),
    (r"(?<![א-ת])ירקן(?![א-ת֑-ׇ])", None),
    (r"(?<![א-ת])לשאול(?![א-ת֑-ׇ])", "`לשאול` reads 'to Sheol'"),
    (r"(?<![א-ת])בקושי(?![א-ת֑-ׇ])", "`בקושי` 'barely'"),
    # misheard words of the readers (R1: LS)
    (r"(?<![א-ת])ו?(?:חשים|חשה|חשתי|יחוש|אחוש|שיחוש)(?![א-ת])", "heard as 'feel': `מיהר`"),
    (r"(?<![א-ת])על פי (?:המצוק|הבריכה|הנהר|הבאר)", "'according to': `על שפת`"),
    (r"(?<![א-ת])ו?(?:הרצתי|הרכב|לצידה)(?![א-ת])", "'I lectured' / 'the vehicle' / 'to her side'"),
    (r"(?<![א-ת])ו?(?:עלה ורד|בית יין)(?![א-ת])", "'a rose leaf' / 'a wine-house'"),
    (r"(?<![א-ת])חשוב(?![א-ת])", "'important': `חֲשֹׁב`"),
    # R2: TW
    (r"היכן אין מתים|(?<![א-ת])בשמשות(?![א-ת])|לא ניצל(?![א-ת])|(?<![א-ת])מזהירים(?![א-ת])|נדחקו להישבע|(?<![א-ת])הזוטר(?![א-ת])", "misheard, or too modern (R2)"),
    (r"(?<![א-ת])ששם(?![א-ת])", "'that there': `ששֵׁם`"),
    (r"(?<![א-ת])ויישרו(?![א-ת])|יצהיבו פניי|איבד את עצמו|דבר ישר:|שאלתי לי", "misheard (R1)"),
    # R3: JG, ZH, DZ
    (r"(?<![א-ת])ו?(?:הכינו|סטיו|הסטיו|שגגה|שלדגים|אקלע|מזומן|אודם|אהה|סלסלה)(?![א-ת])|ארבעת הימים|נעים, נעים|רגלים ורוכבים|לב הולם|לפי משרתים|אין שמח ·", "misheard (R3)"),
    # the last reader of the Hebrew alone
    (r"(?<![א-ת֑-ׇ])ו?(?:לעיסת|מעצב|הוכחתי|אמות|האשמה|והאשמה|וללבן|זמני|חשבונות|רתמו|לוויתי|נשמח|ניצבה|נישאת|מבטנו|מנידה|עז|טעמי|שליו|צעדן|קדים|מקדירות)(?![א-ת֑-ׇ])|יוצא לאור|אל היפה תגיע|דבק בעיקר|עת השמים נפלה|על שפת מ|הר התות", "misheard (the last reader)"),
    (r"(?<![א-ת֑-ׇ])(?:יו|יי|הו|הווי|גון|גי)(?![א-ת֑-ׇ])", "a one-syllable name: vocalize"),
    (r"(?<![א-ת])ו?שם של(?![א-ת])", "'there of': `שֵׁם של` (batch C, TW 373)"),
]


def check(key, e, tabs):
    out, t, heb = [], cj(e["src"] or ""), e["heb"]
    h = bare(heb).replace("[", "").replace("]", "").replace("*", "").replace("?", "")
    ok = {x for l in e["body"] for x in re.findall(r"\[היתר: ([^\]]+)\]", l)}
    for name, zh, he in TERMS:
        a, b = re.search(zh, t), re.search(he, h)
        if name in ok:
            continue
        if a and not b:
            out.append(f"term {name}: its fixed Hebrew is missing")
        if b and not a:
            out.append(f"term {name}: `{b.group(0).strip()}` without {zh}")
    for zh, hs in tabs:
        if zh not in ok and re.search(zh, t) and not any(re.search(rx(x), h) for x in hs):
            out.append(f"fixed {zh}: `{'` / `'.join(hs)}` is missing")
    for he, why in NEVER:
        b = re.search(he, h)
        if b and b.group(0).strip() not in ok:
            out.append(f"reserved `{b.group(0).strip()}`: {why}")
    for he, zh, why in GATED:
        b = re.search(he, h)
        if b and not re.search(zh, t) and b.group(0).strip() not in ok:
            out.append(f"gated `{b.group(0).strip()}`: {why}")
    raw = unicodedata.normalize("NFC", heb)
    for he, why in TRAPS:
        for m in re.finditer(he, raw):
            if why is None:
                if raw[max(0, m.start() - 4):m.start()].strip("־ ").endswith("אבן"):
                    continue
                why2 = "`ירקן` alone is a greengrocer: `אבן ירקן`"
            else:
                why2 = why
            if m.group(0) not in ok:
                out.append(f"trap `{m.group(0)}`: {why2}")
    n = sum(t.count(c) for c in BREATH)
    if heb.count("·") != n:
        out.append(f"{n} breath(s) in the Chinese, {heb.count('·')} in the Hebrew")
    if heb.count("(") != heb.count(")") or heb.count('"') and False:
        out.append("unbalanced brackets")
    if not any(l.startswith("- **פירוק:**") for l in e["body"]):
        out.append("no פירוק")
    return out


def cmd_verify(keys, strict):
    total, tabs, same = 0, tables(), collections.defaultdict(lambda: collections.defaultdict(list))
    for key in keys:
        es, rows, probs = parse(key), base(key), []
        texts, done = {r[0]: r[1] for r in rows}, 0
        if [e["label"] for e in es] != [r[0] for r in rows if r[0] in {e["label"] for e in es}]:
            probs.append("the entries are not in the base's order")
        for e in es:
            if e["src"] != texts.get(e["label"]):
                probs.append(f"{e['label']}: the source line is not the base's")
            if not e["heb"]:
                continue
            done += 1
            probs += [f"{e['label']}: {x}" for x in check(key, e, tabs)]
            k = cj(e["src"])
            if len(k) > 3:
                same[k][re.sub(r"[^א-ת ]", "", bare(e["heb"])).strip()].append(f"{key} {e['label']}")
        if strict and done < len(rows):
            probs.append(f"{len(rows) - done} lines not drafted")
        for p in probs:
            print(f"  {key} {p}")
        total += len(probs)
        print(f"{key}: {done}/{len(rows)} drafted, {len(probs)} problems")
    for k, d in same.items():
        if len(d) > 1:
            print(f"  note: {k} – the same Chinese, different Hebrew: " + " | ".join(f"{h} ({', '.join(v)})" for h, v in d.items()))
    if strict:
        for d in {KEYS[k][0] for k in keys}:
            p = HERE / d / "translation.rtl.md"
            if not p.exists() or p.read_text(encoding="utf-8") != clean(d):
                print(f"  {d}: translation.rtl.md is not the current build"); total += 1
    print(f"TOTAL {total} problems")
    return 1 if total else 0


def clean(d):
    p = HERE / d / "translation--intro.rtl.md"
    out, n, foot = [p.read_text(encoding="utf-8").rstrip() if p.exists() else "", ""], 0, []
    for key in PROJECTS[d]:
        if len(PROJECTS[d]) > 1:
            out += [f"## {KEYS[key][3]}", ""]
            q = HERE / d / f"translation--intro-{key}.rtl.md"
            out += [q.read_text(encoding="utf-8").rstrip(), ""] if q.exists() else []
        stz = None
        for e in parse(key):
            for hd in e["heads"]:
                out += ([""] if out[-1] else []) + [("### " if len(PROJECTS[d]) > 1 else "## ") + hd, ""]
            mark = ""
            for l in e["body"]:
                if l.startswith("- **הערת שוליים:**"):
                    n += 1
                    mark += f"[^{n}]"
                    foot.append(f"[^{n}]: " + l[len("- **הערת שוליים:**"):].strip())
            out.append(f"**{e['label']}** {e['heb']}{mark}")
        out.append("")
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out + [""] + foot)).strip() + "\n"


def cmd_build():
    for d in PROJECTS:
        if any(ann(k).exists() for k in PROJECTS[d]):
            t = clean(d)
            (HERE / d / "translation.rtl.md").write_text(t, encoding="utf-8")
            print(f"{d}/translation.rtl.md: {len(re.findall(r'(?m)^[*][*]', t))} lines")


SEG = re.compile(r'`([^`]+)`(?: – "[^"]*")? \("([^"]+)"\)')


def cmd_lexmap(keys):
    a, b = (collections.defaultdict(lambda: collections.defaultdict(list)) for _ in range(2))
    for key in keys:
        for e in parse(key):
            for l in e["body"]:
                if l.startswith("- **פירוק:**"):
                    for s, h in SEG.findall(l):
                        h = bare(h).strip(" ,.;:!?")
                        a[s][h].append(f"{key} {e['label']}")
                        b[h][s].append(f"{key} {e['label']}")
    for title, d in (("source → Hebrew", a), ("Hebrew → source", b)):
        print(f"==== {title}: more than one")
        for k in sorted(d, key=lambda k: -sum(map(len, d[k].values()))):
            if len(d[k]) > 1:
                print(f"{k}: " + " | ".join(f"{h} ({', '.join(v[:3])}{'…' if len(v) > 3 else ''})" for h, v in d[k].items()))


def cmd_conc(r, blind):
    r = re.compile(r)
    for key in KEYS:
        heb = {} if blind else {e["label"]: e["heb"] for e in parse(key)}
        for lab, t, _ in base(key):
            if r.search(cj(t)):
                print(f"{key} {lab}: {t}" + (f"  > {heb[lab]}" if lab in heb else ""))


def cmd_selftest():
    e = lambda src, heb: {"label": "1", "src": src, "heb": heb, "body": ['- **פירוק:** x']}
    ok = lambda src, heb: not check("LS", e(src, heb), [("湘", ["שיאנג"])])
    assert ok("魂兮歸來！", "נפש, · חזרי ובואי!") and not ok("魂兮歸來！", "נפש, חזרי ובואי!")
    assert not ok("魂兮歸來！", "רוח, · חזרי ובואי!") and not ok("望美人兮未來，", "אני צופה אל דודי · ואיננו בא,")
    assert ok("濟沅湘以南征兮，", "חוצה אני את יְוָואן ואת שְׁיָאנְג דרומה ·") and not ok("濟沅湘以南征兮，", "חוצה אני את הנהר דרומה ·")
    assert not ok("朝搴蘭，", "לאן אלך,") and not ok("玉佩，", "ירקן") and ok("玉佩，", "אבן ירקן")
    assert not ok("忠名彌彰？", "שם של נאמן") and ok("忠名彌彰？", "שֵׁם של נאמן")
    assert re.search(rx("אדון הנהר"), "ואדון הנהר") and not re.search(rx("יו"), "אביו")
    n = {k: len(base(k)) for k in KEYS}
    assert n == {k: len(tls(k)) for k in KEYS}, n
    assert not re.search("[א-ת]", "".join("".join(wang(k).values()) for k in KEYS))
    print("selftest: OK", n)


def main(a):
    cmd, rest = (a[0] if a else ""), [x for x in a[1:] if not x.startswith("--")]
    keys = list(KEYS) if rest[:1] in ([], ["all"]) else rest
    if cmd == "convert": cmd_convert()
    elif cmd == "units":
        for k in KEYS:
            print(k, len(base(k)), "lines", sum(len(cj(r[1])) for r in base(k)), "graphs, drafted", sum(1 for e in parse(k) if e["heb"]))
    elif cmd == "lines": cmd_lines(rest[0], *(rest[1:] + [None, None])[:2])
    elif cmd == "zhu": cmd_comm("KR4a0004", rest[0], rest[1])
    elif cmd == "hong": cmd_comm("KR4a0002", rest[0], rest[1])
    elif cmd == "old": cmd_old(rest[0])
    elif cmd == "conc": cmd_conc(rest[0], "--blind" in a)
    elif cmd == "grep":
        for k in KEYS:
            for e in parse(k):
                if e["heb"] and re.search(rest[0], bare(e["heb"])):
                    print(f"{k} {e['label']}: {e['heb']}  ‖ {e['src']}")
    elif cmd == "lexmap": cmd_lexmap(keys)
    elif cmd == "compile": cmd_compile(rest[0], rest[1])
    elif cmd == "verify": return cmd_verify(keys, "--strict" in a)
    elif cmd == "build": cmd_build()
    elif cmd == "selftest": cmd_selftest()
    else: print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
