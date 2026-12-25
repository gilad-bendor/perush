"""Regenerate the parallels indexes of the netherworld corpus.

Usage (from any directory):  python3 -I build_parallels_index.py

1. Reads the **הקבלה** bullets of the annotated files (1-ירידת-אישתר/annotated.rtl.md = IS; 2-ירידת-אינאנה/annotated-1,
   annotated-2.rtl.md = IN). Each bullet is split at its tags ([cognate], [equivalent], [divergence], [absent]); a
   segment's Bible cell is every "`vocalized quotation` (Hebrew reference)" in it, the rest of the segment is the comment.
2. Rewrites, in each project.md, everything after the heading `## Parallels index` with a table under
   `### Parallels index (<KEY>)` (columns: Line | Source | Hebrew rendering | Bible | Tag | Comment).
3. Rewrites everything after the line `## The table` in parallels-index.md (the key findings above it are kept): every
   row filed under its highest-priority Bible reference – Genesis, Exodus, the rest of the Torah, the Former Prophets,
   Isaiah–Jeremiah–Ezekiel, the Twelve, Psalms, Wisdom and the Writings, rows without a verse; labels "IS <line>"
   (the Descent of Ištar, eBL line), "IN <line>" (Inana's Descent, ETCSL line), "NE <line>" (Nergal and Ereškigal, eBL
   line; MB.… for the Amarna version) and "GEN <line>" (Bilgameš, Enkidu and the Netherworld, ETCSL line).
Adapted (2026-10-21) from ../אגדות-מלכים/build_parallels_index.py (the merge step) – here the per-project tables are
generated from the annotated files instead of written by hand.
"""
import os
import re
import sys

A = os.path.dirname(os.path.abspath(__file__))
PROJECTS = [
    ('IS', os.path.join(A, '1-ירידת-אישתר'), ['annotated.rtl.md']),
    ('IN', os.path.join(A, '2-ירידת-אינאנה'), ['annotated-1.rtl.md', 'annotated-2.rtl.md']),
    # Round 3, run 5 (2026-10-21)
    ('NE', os.path.join(A, '3-נרגל-וארשכיגל'), ['annotated-MB.rtl.md', 'annotated-SB-1.rtl.md', 'annotated-SB-2.rtl.md']),
    ('GEN', os.path.join(A, '4-גילגמש-אנקידו-והעולם-התחתון'),
     ['annotated-1.rtl.md', 'annotated-2.rtl.md', 'annotated-3.rtl.md', 'annotated-4.rtl.md']),
    # Round 4, run 5 (2026-10-24)
    ('ER', os.path.join(A, '5-ארה-ואישום'), ['annotated.rtl.md']),
    ('DD', os.path.join(A, '6-חלומו-של-דומוזיד'), ['annotated-1.rtl.md', 'annotated-2.rtl.md']),
    # Round 12, run 2 (2026-12-23)
    ('DGA', os.path.join(A, '7-דומוזי-וגשתין-אנה'), ['annotated.rtl.md']),
    ('IBL', os.path.join(A, '8-איננה-ובילולו'), ['annotated.rtl.md']),
]
OUT = os.path.join(A, 'parallels-index.md')
G = {'א': 1, 'ב': 2, 'ג': 3, 'ד': 4, 'ה': 5, 'ו': 6, 'ז': 7, 'ח': 8, 'ט': 9, 'י': 10, 'כ': 20, 'ל': 30, 'מ': 40, 'נ': 50,
     'ס': 60, 'ע': 70, 'פ': 80, 'צ': 90, 'ק': 100, 'ר': 200, 'ש': 300, 'ת': 400}
BOOKS = ['בראשית', 'שמות', 'ויקרא', 'במדבר', 'דברים', 'יהושע', 'שופטים', 'שמואל א', 'שמואל ב', 'מלכים א', 'מלכים ב',
         'ישעיהו', 'ירמיהו', 'יחזקאל', 'הושע', 'יואל', 'עמוס', 'עובדיה', 'יונה', 'מיכה', 'נחום', 'חבקוק', 'צפניה', 'חגי',
         'זכריה', 'מלאכי', 'תהלים', 'משלי', 'איוב', 'שיר השירים', 'רות', 'איכה', 'קהלת', 'אסתר', 'דניאל', 'עזרא', 'נחמיה',
         'דברי הימים א', 'דברי הימים ב']
SECTIONS = [("Genesis", ['בראשית']), ("Exodus", ['שמות']), ("Leviticus, Numbers, Deuteronomy", ['ויקרא', 'במדבר', 'דברים']),
            ("The Former Prophets", ['יהושע', 'שופטים', 'שמואל א', 'שמואל ב', 'מלכים א', 'מלכים ב']),
            ("Isaiah, Jeremiah, Ezekiel", ['ישעיהו', 'ירמיהו', 'יחזקאל']),
            ("The Twelve", ['הושע', 'יואל', 'עמוס', 'עובדיה', 'יונה', 'מיכה', 'נחום', 'חבקוק', 'צפניה', 'חגי', 'זכריה', 'מלאכי']),
            ("Psalms", ['תהלים']),
            ("Wisdom and the Writings", ['משלי', 'איוב', 'קהלת', 'שיר השירים', 'רות', 'איכה', 'אסתר', 'דניאל', 'עזרא', 'נחמיה',
                                         'דברי הימים א', 'דברי הימים ב'])]
# plene spellings used in the notes; without them their rows were filed under "no verse"
ALIAS = {'תהילים': 'תהלים', 'קוהלת': 'קהלת', 'יהושוע': 'יהושע', 'דנייאל': 'דניאל',
         'ישעיה': 'ישעיהו', 'ירמיה': 'ירמיהו'}
BOOKRX = '|'.join(b.replace(' ', '[ \\-]') for b in sorted(BOOKS + list(ALIAS), key=len, reverse=True))
refre = re.compile(r'(%s)[\s\-]+([א-ת]{1,3}):([א-ת]{1,3})' % BOOKRX)
TAG = re.compile(r'\[((?:cognate|equivalent|divergence|absent|motif)[^\]]*)\]')   # with what a tag adds: `cognate?`, `cognate: loanword`
PAIR = re.compile(r'`([^`]*[֑-ׇ][^`]*)`\s*\(((?:%s)[\s\-]+[א-ת]{1,3}:[א-ת]{1,3}[^)]*)\)' % BOOKRX)
NIQ = re.compile('[֑-ֽֿ-ׇ]')


def gem(s):
    return sum(G.get(c, 0) for c in s)


def refs(cell):
    out = []
    for m in refre.finditer(re.sub(r'`[^`]*`', '', cell)):
        b = re.sub(r'\s+', ' ', m.group(1).replace('-', ' '))
        b = ALIAS.get(b, b)
        if b in BOOKS:
            out.append((b, gem(m.group(2)), gem(m.group(3)), m.group(2), m.group(3)))
    return out


def cell(s):
    return s.replace(' || ', ' ‖ ').replace(' | ', ' · ').replace('|', '·').strip()


def entries(paths):
    """Yield (label, source, hebrew, parallels-bullet) for every entry with a הקבלה bullet."""
    for p in paths:
        if not os.path.exists(p):
            continue
        lab = src = heb = None
        for l in open(p, encoding='utf-8'):
            l = l.rstrip('\n')
            m = re.match(r'^### (\S+)\s*$', l)
            if m:
                lab, src, heb = m.group(1), None, None
                continue
            if lab and src is None and l.startswith('`'):
                s = re.sub(r'\s*\(\*[^)]*\)', '', l.strip('`'))
                s = re.sub(r'\s*\*[^*]*\*\s*$', '', s)
                src = s
                continue
            if lab and heb is None and l.startswith('> '):
                heb = l[2:]
                continue
            if lab and l.startswith('- **הקבלה:**'):
                yield lab, src or '', heb or '', l[len('- **הקבלה:**'):].strip()


def segments(bullet):
    """Split a הקבלה bullet at its tags: [(tag, bible, comment)].

    A tag inside a parenthesis of the previous segment's comment (the segment starts with ")") is folded back into that
    comment; a tag segment with no quotation of its own (e.g. "[divergence]: …" after the verses) takes the previous
    segment's verses."""
    marks = list(TAG.finditer(bullet))
    if not marks:  # no tag: keep the verses it quotes
        return [('—', '; '.join(f'`{q}` ({r})' for q, r in PAIR.findall(bullet)), bullet)]
    out = []
    for i, m in enumerate(marks):
        seg = bullet[m.end(): marks[i + 1].start() if i + 1 < len(marks) else len(bullet)]
        pairs = PAIR.findall(seg)
        if not pairs and out and (seg.lstrip().startswith(')') or out[-1][2].count('(') > out[-1][2].count(')')):
            tag0, bible0, com0 = out[-1]
            out[-1] = (tag0, bible0, (com0 + ' [' + m.group(1) + ']' + seg).strip())
            continue
        bible = '; '.join(f'`{q}` ({r})' for q, r in pairs)
        if not pairs and out:
            bible = out[-1][1]
        rest = PAIR.sub('', seg)
        rest = re.sub(r'^[\s;,.:–—]+|[\s;,]+$', '', rest)
        rest = re.sub(r'\s*;\s*(;\s*)+', '; ', rest)
        rest = re.sub(r'^(ובפסוק [^–]*|ושם)?\s*[–—]\s*', '', rest)
        out.append((m.group(1), bible, rest))
    # a verse named in the segment's own running text, not as "`quotation` (reference)" (after the loop: never inherited)
    return [(t, b or '; '.join(m.group(0) for m in refre.finditer(re.sub(r'`[^`]*`', '', c))), c) for t, b, c in out]


def project_rows(key, d, files):
    rows = []
    for lab, src, heb, b in entries([os.path.join(d, f) for f in files]):
        for tag, bible, com in segments(b):
            rows.append((lab, src, heb, bible, tag, com))
    return rows


def write_project(key, d, rows):
    p = os.path.join(d, 'project.md')
    t = open(p, encoding='utf-8').read()
    head = t.split('\n## Parallels index')[0].rstrip('\n')
    table = [f'## Parallels index',
             f'Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated file(s); merged by Bible '
             f'verse into `../parallels-index.md`. Do not edit the table by hand.',
             '', f'### Parallels index ({key})', '| Line | Source | Hebrew rendering | Bible | Tag | Comment |',
             '|---|---|---|---|---|---|']
    for lab, src, heb, bible, tag, com in rows:
        table.append(f'| {lab} | {cell(src)} | {cell(heb)} | {cell(bible) or "—"} | {cell(tag)} | {cell(com)} |')
    open(p, 'w', encoding='utf-8').write(head + '\n\n' + '\n'.join(table) + '\n')


def main():
    groups, n = {}, 0
    order = {k: i for i, (k, _, _) in enumerate(PROJECTS)}
    for key, d, files in PROJECTS:
        rows = project_rows(key, d, files)
        write_project(key, d, rows)
        print(f'{key}: {len(rows)} rows in project.md')
        for i, (lab, src, heb, bible, tag, com) in enumerate(rows):
            rs = refs(bible)
            sec, ref = None, None
            for si, (title, books) in enumerate(SECTIONS):
                hit = [r for r in rs if r[0] in books]
                if hit:
                    sec, ref = si, min(hit, key=lambda r: (BOOKS.index(r[0]), r[1], r[2]))
                    break
            if sec is None and rs:
                sec, ref = len(SECTIONS), min(rs, key=lambda r: (BOOKS.index(r[0]), r[1], r[2]))
            if sec is None:
                sec, ref = len(SECTIONS) + 1, ('—', 0, 0, '', '')
            sk = (sec, BOOKS.index(ref[0]) if ref[0] in BOOKS else 99, ref[1], ref[2])
            groups.setdefault(sk, []).append((ref, order[key], i, f'{key} {lab}', src, heb, bible, tag, com))
    titles = [t for t, _ in SECTIONS] + ['The rest of the Bible', 'No specific verse']
    out, cur = [], None
    for sk in sorted(groups):
        if sk[0] != cur:
            cur = sk[0]
            out.append(f'\n### {titles[cur]}\n\n| Verse | Text, line | Source | Hebrew rendering | Bible | Tag | Comment |\n'
                       f'|---|---|---|---|---|---|---|')
        for (ref, ko, i, label, src, heb, bible, tag, com) in sorted(groups[sk], key=lambda x: (x[1], x[2])):
            verse = f'{ref[0]} {ref[3]}:{ref[4]}' if ref[0] != '—' else '—'
            out.append(f'| {verse} | {label} | {cell(src)} | {cell(heb)} | {cell(bible) or "—"} | {cell(tag)} | {cell(com)} |')
            n += 1
    head = open(OUT, encoding='utf-8').read().split('\n## The table\n')[0] + '\n' if os.path.exists(OUT) else \
        '# Parallels index: the netherworld corpus\n\n'
    open(OUT, 'w', encoding='utf-8').write(head + '## The table\n' + '\n'.join(out) + '\n')
    print(n, 'rows in parallels-index.md')
    return 0


if __name__ == '__main__':
    sys.exit(main())
