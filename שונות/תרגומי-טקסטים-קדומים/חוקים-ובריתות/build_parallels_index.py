# Merge the parallels-index tables of all projects of the corpus into ../parallels-index.md (this folder's
# parallels-index.md), ordered by Bible verse.
# usage: python3 -I build_parallels_index.py        (run from anywhere)
#   Reads the "Parallels index" tables of every "## Part …" section in each project's project.md (PROJECTS below).
#   Everything in parallels-index.md above the line "## The table" is kept (the coordinator's key findings);
#   the table part is regenerated. Rows are filed under their first biblical reference ("(שמות כא:כח)");
#   Exodus and Deuteronomy are grouped by chapter, Genesis, Leviticus and Numbers by book, then the rest of the Bible.
# Written 2026-10-17; projects 3-6 added 2026-10-18 (replaces 1-אמנת-הירושה-של-אסרחדון/build_parallels_index.py, which knew only project 1).
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'parallels-index.md')
PROJECTS = [('EST', '1-אמנת-הירושה-של-אסרחדון'), ('LH', '2-חוקי-חמורבי'), ('LE', '3-חוקי-אשנונה'),
            ('MAL', '4-החוקים-האשוריים-התיכונים-A'), ('LI', '5-חוקי-ליפית-אישתר'), ('UN', '6-חוקי-אור-נמה'),
            ('MALB', '7-החוקים-האשוריים-התיכונים-B'),
            ('HL', '8-החוקים-החתיים'),  # HL added 2026-10-25 (Round 4 run 6 sub 1): "HL1 §n, clause" / "PT § roman, clause"; HL2 rows "HL2 §n, row" (sub 2)
            ('IN', '9-הוראות-לאנשי-בית-האל')]  # IN added 2026-10-26 (Round 4 run 6 sub 3): rows "<§>.<n>" of our CTH 264 composite
# Projects 10-14 (Round 14 run 3, 2026-12-26): "## Parallels index (KEY)", 4 columns (Line | Tag | Bible | Note); the original and the
# Hebrew are read from annotated-<KEY>.rtl.md, so that they cannot drift.
KEYED = [('OS1', '10-השבועות-הצבאיות'), ('OS2', '10-השבועות-הצבאיות'), ('RD', '11-דברי-המלך-למשרתיו'), ('KS', '11-דברי-המלך-למשרתיו'),
         ('BG', '12-מושל-הגבול-ראש-העיר-והצבא'), ('TM', '12-מושל-הגבול-ראש-העיר-והצבא'), ('MI', '12-מושל-הגבול-ראש-העיר-והצבא'),
         ('PG', '13-שומרי-המלך'), ('OL', '14-שבועות-האדונים-והסריסים'), ('OC', '14-שבועות-האדונים-והסריסים')]
BOOKS = ['בראשית', 'שמות', 'ויקרא', 'במדבר', 'דברים', 'יהושע', 'שופטים', 'שמואל א', 'שמואל ב', 'מלכים א', 'מלכים ב',
         'ישעיהו', 'ירמיהו', 'יחזקאל', 'הושע', 'יואל', 'עמוס', 'עובדיה', 'יונה', 'מיכה', 'נחום', 'חבקוק', 'צפניה', 'חגי',
         'זכריה', 'מלאכי', 'תהלים', 'תהילים', 'משלי', 'איוב', 'שיר השירים', 'רות', 'איכה', 'קהלת', 'אסתר', 'דניאל',
         'עזרא', 'נחמיה', 'דברי הימים א', 'דברי הימים ב']
VAL = {c: v for c, v in zip('אבגדהוזחטיכלמנסעפצקרשת', [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400])}
VAL.update({'ך': 20, 'ם': 40, 'ן': 50, 'ף': 80, 'ץ': 90})
ENG = {'בראשית': 'Genesis', 'שמות': 'Exodus', 'ויקרא': 'Leviticus', 'במדבר': 'Numbers', 'דברים': 'Deuteronomy'}


def gem(s):
    return sum(VAL.get(c, 0) for c in s)


REF = re.compile(r'\((' + '|'.join(sorted(map(re.escape, BOOKS), key=len, reverse=True)) + r') ([א-ת"״׳\']+):([א-ת"״׳\']+)')


REFTEXT = re.compile(REF.pattern[2:])   # a verse named only in the comment, without the bracket


def key(row):
    m = REF.search(row[3]) or REFTEXT.search(re.sub(r'`[^`]*`', '', row[5]))
    if not m:
        return (999, 0, 0)
    return (BOOKS.index(m.group(1)), gem(m.group(2)), gem(m.group(3)))


rows = []
for sig, folder in PROJECTS:
    proj = os.path.join(HERE, folder, 'project.md')
    if not os.path.exists(proj):
        continue
    part = None; intable = False
    for l in open(proj, encoding='utf-8'):
        if l.startswith('## Part '):
            part = l[3:].split(':')[0].strip(); intable = False
        elif l.startswith('## '):
            part = None
        if l.startswith('### '):
            intable = 'parallels index' in l.lower()
        if part and intable and l.startswith('|') and not l.startswith('|---') and not re.match(r'\|\s*Line\s*\|', l):
            cells = [c.strip() for c in l.strip().strip('|').split('|')]
            if len(cells) >= 6:
                cells = cells[:5] + [' | '.join(cells[5:])]
                cells[0] = f'{sig} {cells[0]}'
                rows.append(cells)
for sig, folder in KEYED:
    ann = open(os.path.join(HERE, folder, f'annotated-{sig}.rtl.md'), encoding='utf-8').read()
    line = {m[1]: (m[2], m[3]) for m in re.finditer(r'^### (\S+)\n(`[^\n]*`)\n> ([^\n]*)', ann, re.M)}
    text = open(os.path.join(HERE, folder, 'project.md'), encoding='utf-8').read()
    table = re.search(rf'^## Parallels index \({sig}\)\n(.*?)(?=^#|\Z)', text, re.M | re.S)[1]
    for l in table.splitlines():
        cells = [c.strip() for c in l.strip().strip('|').split('|', 3)]
        if len(cells) == 4 and cells[0] in line:   # the heading and the ruling have no entry
            lab, tag, bible, note = cells
            rows.append([f'{sig} {lab}', *line[lab], f"({bible.replace('קוהלת', 'קהלת')})", tag, note])
        elif len(cells) == 4 and cells[0] != 'Line' and set(cells[0]) != {'-'}:
            raise SystemExit(f'{sig} {cells[0]}: no such entry')
rows.sort(key=key)
keep = ''
if os.path.exists(OUT):
    t = open(OUT, encoding='utf-8').read()
    m = re.search(r'^## The table\s*$', t, re.M)  # the heading line, not the phrase in the header text
    if m:
        keep = t[:m.start()]
if not keep:
    keep = '# Parallels index: cuneiform law and treaty and the Bible\n\n(Key findings: to be written by the coordinator.)\n\n'
n = {s: sum(1 for r in rows if r[0].startswith(s + ' ')) for s, _ in PROJECTS + KEYED}
out = [keep.rstrip('\n'), '', '## The table', '',
       f'Generated by `build_parallels_index.py` (this folder) from the Part tables in the projects\' `project.md` files '
       f'({len(rows)} rows: ' + ', '.join(f'{s} {n[s]}' for s, _ in PROJECTS + KEYED) + '). '
       'EST = Esarhaddon\'s Succession Treaty (composite line; "T col line" = Tell Tayinat); '
       'LH = the Laws of Hammurabi (§ and CDLI composite line; "prol." / "epil." = prologue / epilogue); '
       'LE = the Laws of Eshnunna (§ and CDLI composite line); MAL = the Middle Assyrian Laws, Tablet A (§ and tablet line, ORACC); '
       'MALB = the Middle Assyrian Laws, Tablet B; LI = the Laws of Lipit-Ištar; UN = the Laws of Ur-Namma (§ (Roth 1997) and CDLI composite line); '
       'HL = the Hittite Laws ("HL1 §n, clause" = the first tablet, CHiL CTH 291.2; "PT § roman, clause" = the late parallel text KBo 6.4; "HL2 §n, row" = the second tablet, our composite from the TLHdig manuscripts, rows "<§>.<n>"); '
       'IN = the Instructions for Temple Personnel (CTH 264; rows "<§>.<n>" of our composite from the TLHdig manuscripts, lead KUB 13.4); '
       'OS1, OS2 = the First and the Second Military Oath (CTH 427, 493); RD = the king\'s reprimand (CTH 272); KS = the palace servants (CTH 265); BG = the governor of the border (CTH 261); '
       'TM = the mayor of Ḫattuša (CTH 257); MI = the army (CTH 259); PG = the bodyguard (CTH 262); OL, OC = the oaths of the lords and of the eunuchs (CTH 255.2, 255.1).', '']
cur = None
for r in rows:
    b, c, v = key(r)
    if b == 999:
        h = 'No specific verse'
    elif BOOKS[b] in ('שמות', 'דברים'):
        h = f'{ENG[BOOKS[b]]} {c}'
    elif b < 5:
        h = ENG[BOOKS[b]]
    else:
        h = 'The rest of the Bible'
    if h != cur:
        out += ['', f'### {h}', '', '| Text, line | Original | Hebrew rendering | Bible | Tag | Comment |', '|---|---|---|---|---|---|']
        cur = h
    out.append('| ' + ' | '.join(r) + ' |')
open(OUT, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('rows', len(rows), n)
