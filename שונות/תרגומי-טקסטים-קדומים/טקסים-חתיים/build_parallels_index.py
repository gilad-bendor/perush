#!/usr/bin/env python3
"""build_parallels_index.py – the parallels indexes of the ritual corpus (טקסים-חתיים/).

  python3 -I -B build_parallels_index.py

1. For every annotated file of the nine projects (PROJECTS) it reads the הקבלה bullets and writes one row per tagged
   segment ("[tag] … (Book ch:v) …") into the project's `project.md`, section "## Part <KEY>: parallels index"
   (regenerated; everything else in project.md is kept).
2. It merges all rows into this folder's `parallels-index.md`, grouped by Bible book and ordered by verse. Everything above
   the line "## The table" (the key findings) is kept.
Written 2026-10-30 (Round 4 run 6 sub 4); projects 2–5 added 2026-12-23 (Round 11 run 4), 6–9 2026-12-26 (Round 15 run 5).
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECTS = {
    "1-טקסי-השילוח-החתיים": [("AS", "Ašḫella, CTH 394"), ("UH", "Uḫḫamuwa, CTH 410"), ("PU", "Puliša, CTH 407"),
                             ("AM", "Ambazzi, CTH 391.1"), ("AM2", "Ambazzi, second version, CTH 391.2")],
    "2-טקסי-המלוכה-הקדומים": [("RC", "the rituals for the royal couple, CTH 416"), ("PB", "the palace-building ritual, CTH 414.1")],
    "3-טקסי-המתים-של-המלכים": [("D1", "the royal funerary ritual, days 1–2, CTH 450"), ("D8", "days 8–9"), ("D10", "days 10–11"),
                               ("D12", "days 12–13"), ("BT", "the bones, CTH 451"), ("JS", "the Journey of the Soul, CTH 457.7")],
    "4-האלים-הקדמונים-ואלת-הלילה": [("DG", "the primeval gods, CTH 446"), ("NG", "the Deity of the Night, CTH 481")],
    "5-כעס-האל-ונדרי-המלכה": [("OA", "the deity of Arušna, CTH 566"), ("QV", "dreams and vows, CTH 584")],
    "6-משתיגה-נגד-ריב-במשפחה": [("MA1", "Maštigga, first version, CTH 404.1.I"), ("MA2", "second version, CTH 404.1.II"), ("MA3", "third version, CTH 404.1.III")],
    "7-נשים-מרפאות": [("PK", "Paškuwatti, CTH 406"), ("AL", "Alli, CTH 402"), ("TU", "Tunnawiya, CTH 409.I")],
    "8-לידה-וטהרה-בקיזוותנה": [("PN", "Papanikri, CTH 476"), ("BI", "a birth ritual, CTH 477"), ("AI1", "Ammiḫatna, CTH 471"), ("AI2", "Ammiḫatna, Tulbi and Mati, CTH 472")],
    "9-מגפה-ולשון-רעה": [("ZR", "Zarpiya, CTH 757"), ("AB", "Ambazzi, CTH 429.1"), ("TA", "Tapalazunauli, CTH 424.1"), ("UR", "Uruwanda, CTH 411")],
}
KEYS = [kn for ks in PROJECTS.values() for kn in ks]
FOLDER = {k: os.path.join(HERE, p) for p, ks in PROJECTS.items() for k, _ in ks}
BOOKS = ['בראשית', 'שמות', 'ויקרא', 'במדבר', 'דברים', 'יהושע', 'שופטים', 'שמואל א', 'שמואל ב', 'מלכים א', 'מלכים ב',
         'ישעיהו', 'ירמיהו', 'יחזקאל', 'הושע', 'יואל', 'עמוס', 'עובדיה', 'יונה', 'מיכה', 'נחום', 'חבקוק', 'צפניה', 'חגי',
         'זכריה', 'מלאכי', 'תהלים', 'תהילים', 'משלי', 'איוב', 'שיר השירים', 'רות', 'איכה', 'קהלת', 'אסתר', 'דניאל',
         'עזרא', 'נחמיה', 'דברי הימים א', 'דברי הימים ב']
VAL = dict(zip('אבגדהוזחטיכלמנסעפצקרשת', [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400]))
REF = re.compile(r'\((' + '|'.join(sorted(map(re.escape, BOOKS), key=len, reverse=True)) + r') ([א-ת"״׳\']+):([א-ת"״׳\']+)')
REFTEXT = re.compile(REF.pattern[2:])
TAG = re.compile(r'\[(equivalent|divergence|absent|cognate)[^\]]*\]')


def gem(s):
    return sum(VAL.get(c, 0) for c in s)


def cell(s, n=260):
    s = s.replace("|", "\\|").strip()
    return s if len(s) <= n else s[:n].rstrip() + " …"


def entries(key):
    path = os.path.join(FOLDER[key], f"annotated-{key}.rtl.md")
    lab = src = heb = None
    for l in open(path, encoding="utf-8"):
        l = l.rstrip("\n")
        m = re.match(r"^### (\S+)\s*$", l)
        if m:
            lab, src, heb = m.group(1), None, None
        elif lab and src is None and l.startswith("`"):
            src = l.strip("`")
        elif lab and l.startswith("> "):
            heb = l[2:]
        elif lab and l.startswith("- **הקבלה:**"):
            yield lab, src or "", heb or "", re.sub(r" ?\[היתר [^\]]*\]", "", l[len("- **הקבלה:**"):]).strip()


def rows(key):
    out = []
    for lab, src, heb, text in entries(key):
        cuts = [m.start() for m in TAG.finditer(text)] or [0]
        for i, a in enumerate(cuts):
            seg = text[a:cuts[i + 1] if i + 1 < len(cuts) else len(text)]
            t = TAG.match(seg)
            tag = t.group(0) if t else ""
            refs = ["%s %s:%s" % m.groups() for m in REF.finditer(seg)]
            if not refs:  # a verse named only in the running text, not as "(reference)"
                refs = ["%s %s:%s" % m.groups() for m in REFTEXT.finditer(re.sub(r"`[^`]*`", "", seg))]
            out.append([lab, f"`{cell(src, 120)}`", cell(heb, 120), "; ".join(dict.fromkeys(refs)) or "–", tag,
                        cell(seg[len(tag):] if tag else seg)])
    return out


def sortkey(r):
    m = re.match(r"(.+) ([א-ת\"״׳']+):([א-ת\"״׳']+)", r[4].split(";")[0]) if r[4] != "–" else None
    if not m or m.group(1) not in BOOKS:
        return (999, 0, 0)
    return (BOOKS.index(m.group(1)), gem(m.group(2)), gem(m.group(3)))


def write_project(folder, keys, allrows):
    p = os.path.join(HERE, folder, "project.md")
    t = open(p, encoding="utf-8").read()
    t = re.sub(r"\n## Part [A-Z0-9]+: parallels index.*?(?=\n## (?!Part [A-Z0-9]+: parallels)|\Z)", "", t, flags=re.S).rstrip("\n")
    add = []
    for key, name in keys:
        add += ["", "", f"## Part {key}: parallels index ({name})", "",
                f"Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-{key}.rtl.md` (one row per tagged "
                "segment; the full discussion is in the entry).", "", "### Parallels index",
                "| Line | Original | Hebrew rendering | Bible | Tag | Comment |", "|---|---|---|---|---|---|"]
        add += ["| " + " | ".join(r) + " |" for r in allrows[key]]
    open(p, "w", encoding="utf-8").write(t + "\n".join(add) + "\n")


def write_corpus(allrows):
    out_p = os.path.join(HERE, "parallels-index.md")
    keep = ""
    if os.path.exists(out_p):
        t = open(out_p, encoding="utf-8").read()
        m = re.search(r"^## The table\s*$", t, re.M)
        keep = t[:m.start()] if m else t
    rs = [[f"{k} {r[0]}"] + r[1:3] + [r[3], r[4], r[5]] for k, _ in KEYS for r in allrows[k]]
    rs.sort(key=lambda r: sortkey([None, None, None, None, r[3]]))
    n = {k: len(allrows[k]) for k, _ in KEYS}
    out = [keep.rstrip("\n"), "", "## The table", "",
           f"Generated by `build_parallels_index.py` (this folder) from the projects' Part tables ({len(rs)} rows: "
           + ", ".join(f"{k} {n[k]}" for k, _ in KEYS) + "). Labels are the HPM clause numbers (DG, NG, QV: paragraph and tablet line). Rows are filed under "
           "their first Bible reference; rows without one under \"No specific verse\".", ""]
    cur = None
    for r in rs:
        b = sortkey([None, None, None, None, r[3]])[0]
        h = "No specific verse" if b == 999 else BOOKS[b]
        if h != cur:
            out += ["", f"### {h}", "", "| Text, line | Original | Hebrew rendering | Bible | Tag | Comment |", "|---|---|---|---|---|---|"]
            cur = h
        out.append("| " + " | ".join(r) + " |")
    open(out_p, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("rows", len(rs), n)


if __name__ == "__main__":
    allrows = {k: rows(k) for k, _ in KEYS}
    for folder, keys in PROJECTS.items():
        write_project(folder, keys, allrows)
    write_corpus(allrows)
