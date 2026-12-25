"""The Old and Middle Babylonian wisdom and humour texts: base.tsv from SEAL's pages (Round 13 run 2, 2026-12-23).

    python3 -I -B seal_texts.py base        write sources/SEAL/<folder>/base.tsv for the six texts, and print what is left out
    python3 -I -B seal_texts.py vocab KEY   SEAL's vocabulary by line at the end of the page (words without a lemma at the line)

base.tsv: label, Akkadian (witnesses joined `b: … ‖ a: …`), SEAL's lemmas, SEAL's English, the Sumerian (bilinguals).
  FS  A Father and his Son (two tablets, lead b; `ai1` = a line that only a has)   SK  the Scholars of Uruk (bilingual)
  CL  At the Cleaner's     WK  On Wolves and Kings     BL  the Ballad of Early Rulers (Emar E, Ugarit Ua Ub Uc)
  NZ  Enlil and Namzitara: S1–S27 the Old Babylonian Sumerian story (ETCSL 5.7.1), then the Akkadian of Emar and Ugarit
      (`l29` / `r29` = the two columns of the counsels)
Damage, by rule: a line is readable when at least 60 % of its words stand outside brackets (a word with `?` counts half);
stretches of six or more lines that begin and end unreadable, are less than one third readable and never have two readable
lines in a row are left out (the hymn corpus's rule, with six lines for its five: these lines are short).
"""
import html
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, '..', 'sources'))
FOLDER = {'FS': 'Father-and-Son--node-1738', 'SK': 'Scholars-of-Uruk--node-1751', 'CL': 'At-the-Cleaners--node-1655',
          'WK': 'Wolves-and-Kings--node-1754', 'BL': 'Ballad-of-Early-Rulers--node-1801', 'NZ': 'Enlil-and-Namzitara--node-1563'}
SUPER = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹ⁱ⁽⁾', '0123456789i()')


def page(key):
    f = os.path.join(SRC, 'SEAL', FOLDER[key])
    md = next(x for x in os.listdir(f) if x.endswith('.md'))
    t = unicodedata.normalize('NFC', open(os.path.join(f, md), encoding='utf-8').read())
    return t.split('\n## Text', 1)[1].split('\n## Translation', 1)


def tidy(s):
    return re.sub(r'\s+', ' ', s.replace('_', '')).strip()


def words(tr):
    """[(word, weight)]: 1 preserved, 0.5 doubtful, 0 lost."""
    out = []
    t = re.sub(r'\((?:ras\.|erasure|Text:[^)]*|or:[^)]*|sign traces)\)|\{\(erasure\)\}', '', tr)
    for w in re.findall(r'\S+', re.sub(r'\. \. \.|\.\.\.|…', ' … ', t.replace(' → ', ' '))):
        kept, lost, inside = 0, 0, getattr(words, 'inside', False)
        for ch in w:
            if ch in '[]':
                inside = ch == '['
            elif ch.isalpha() and ch not in 'x':
                kept, lost = kept + (not inside), lost + inside
        words.inside = inside
        if re.fullmatch(r'[\[\]⸢⸣⌈⌉…x.()?/!0→ ]+', w):
            if not out or out[-1][0] != '…':
                out.append(('…', 0))
        else:
            out.append((w, 0 if kept <= lost else 0.5 if '?' in w else 1))
    words.inside = False
    return out


def readable(tr):
    best = 0
    for part in tr.split(' ‖ '):
        ws = words(re.sub(r'^\w+: ', '', part))
        if ws:
            best = max(best, sum(k for _, k in ws) / len(ws))
    return best >= 0.6


def rows(key):
    """[[label, Akkadian, lemmas, Sumerian]] in page order."""
    body = page(key)[0]
    out = []
    if key in ('FS',):
        for ln in open(os.path.join(SRC, 'SEAL', FOLDER[key], 'base-raw.tsv'), encoding='utf-8'):
            lab, tr, lem, _ = (ln.rstrip('\n') + '\t\t\t').split('\t')[:4]
            if re.search(r'\d', lab) and not re.fullmatch(r'\(.*\)|vacat', tr) and '–' not in lab:
                out.append([lab, tidy(tr), lem, ''])
        return out
    if key in ('CL', 'WK'):
        for ln in body.splitlines():
            m = re.match(r"^\*\*(\d+)\*\* (.*)$", ln)
            if m:
                out.append([m.group(1), tidy(m.group(2).replace('|', ' ')), '', ''])
            elif ln.strip().startswith('lemmas:') and out:
                out[-1][2] += ln.strip()[7:].strip() + '; '
            elif ln.strip().startswith('↳') and out:              # the subscript of the Cleaner's
                out.append(['sub', tidy(ln.strip()[1:]), '', ''])
        return out
    if key == 'SK':
        for ln in body.splitlines():
            m = re.match(r"^\*\*(\d+)\*\* (.*)$", ln) or re.match(r'^- (\d+)()$', ln)      # `- 15`: no Sumerian on the line
            if m:
                out.append([m.group(1), '', '', tidy(m.group(2))])
            elif ln.strip().startswith('↳') and out:
                out[-1][1] = (out[-1][1] + ' ' + tidy(ln.strip()[1:])).strip()
            elif ln.strip().startswith('lemmas:') and out:
                out[-1][2] += ln.strip()[7:].strip() + '; '
        return out
    if key == 'BL':
        cur, wit = None, None
        for ln in body.splitlines():
            s = ln.strip()
            m = re.match(r'^- (\d+)$', s)
            if m:
                cur, wit = [m.group(1), {}, '', ''], None
                out.append(cur)
                continue
            m = re.match(r'^(?:- |\*\*)(E|U[abc])\s*(?:\*\*)?\s*$', s)
            if m:
                wit = m.group(1)
                continue
            if not cur or s.startswith('- '):
                continue
            if s.startswith('lemmas:'):
                cur[2] += s[7:].strip() + '; '
                continue
            t = s[1:].strip() if s.startswith('↳') else re.sub(r'^\*\*[^*]*\*\*\s*', '', s)
            if wit and re.search(r'[a-zšṣṭḫA-Z]', t):
                cur[1].setdefault(wit, []).append(t)
        for c in out:
            c[1] = ' ‖ '.join(f'{w}: {tidy(" / ".join(t))}' for w, t in c[1].items())
        return [c for c in out if c[1]]
    # NZ
    for ln in open(os.path.join(SRC, 'ETCSL', '5.7.1--Enlil-and-Namzidtara', 'transliteration.md'), encoding='utf-8'):
        m = re.match(r'^(\d+)\. (.*?)\s*$', ln)
        if m:
            out.append(['S' + m.group(1), re.sub(r'\s*\(\*.*?\*\)', '', m.group(2)), '', ''])
    side, cur, last, seen = '', None, '', set()
    for ln in body.splitlines():
        s = ln.strip()
        if s.startswith('- Akkadian advices'):
            side = 'l'
        elif s.startswith('- Right'):
            side = 'r'
        elif s.startswith('- left column'):
            side = 'l'
        elif s.startswith('- Section C'):
            side = 'c'
        m = re.match(r'^\*\*(?:\((\w+)\)|(\d+a?))?\s*(E1|E2|E|U|OB)?\*\*\s*(.*)$', s)
        if m:
            n, w, t = m.group(1) or m.group(2), m.group(3) or last or 'E1', m.group(4)
            if n and (cur is None or cur[0] != side + n):
                cur = [side + n, [], '', []]
                out.append(cur)
            last = w
        elif s.startswith('↳') and cur:
            w, t = last, s[1:].strip()
        elif s.startswith('lemmas:') and cur:
            if last != 'OB':
                cur[2] += s[7:].strip() + '; '
            continue
        else:
            continue
        if cur is None or not re.search(r'[a-zA-Zšṣṭḫĝ]', re.sub(r'\bx\b', '', t)):
            continue
        akk = w != 'OB' and '_' in t and 'nam-lú' not in t
        (cur[1] if akk else cur[3]).append(('U' if w == 'U' else 'E' if w != 'OB' else 'OB') + ': ' + tidy(t))
    for c in out:
        if isinstance(c[1], list):
            c[1], c[3] = ' ‖ '.join(c[1]), ' ‖ '.join(c[3])
    return [c for c in out if c[1]]


def left_out(rs):
    r, out, i = [readable(x[1]) for x in rs], set(), 0
    while i < len(r):
        end = None
        if not r[i]:
            for j in range(i, len(r)):
                if j > i and r[j] and r[j - 1]:
                    break
                if not r[j] and j - i >= 5 and sum(r[i:j + 1]) < (j - i + 1) / 3:
                    end = j
        if end is not None:
            out |= set(range(i, end + 1))
        i = (end if end is not None else i) + 1
    return out, r


def english(key):
    d = {}
    for ln in page(key)[1].split('\n## Notes')[0].splitlines():
        m = re.match(r"^(\d+)(?:[–-]\d+)?'?\s+(.*)$", ln.strip())
        if m:
            d.setdefault(m.group(1), tidy(m.group(2)))
    return d


def base(key):
    rs = rows(key)
    gone, r = left_out(rs)
    en = {} if key in ('FS', 'BL') else english(key)     # FS: by paragraph; BL: another numbering – see the page itself
    with open(os.path.join(SRC, 'SEAL', FOLDER[key], 'base.tsv'), 'w', encoding='utf-8') as f:
        for i, (lab, akk, lem, sux) in enumerate(rs):
            if i not in gone:
                f.write('\t'.join([lab, akk, html.unescape(lem).strip('; '), en.get(lab.lstrip('l'), ''), sux]) + '\n')
    runs = [(a, next(b for b in range(a, len(rs)) if b + 1 not in gone)) for a in sorted(gone) if a - 1 not in gone]
    print(f'{key}: {len(rs)} lines, {sum(r)} readable; left out {len(gone)}: ' + (', '.join(f'{rs[a][0]}–{rs[b][0]}' for a, b in runs) or '–') + f'; base {len(rs) - len(gone)}')


def vocab(key):
    """SEAL's table `Translation | Semantic | Line`, saved in the page's catalogue block."""
    f = os.path.join(SRC, 'SEAL', FOLDER[key])
    p = open(os.path.join(f, next(x for x in os.listdir(f) if x.endswith('.html'))), encoding='utf-8').read()
    n = 0
    for row in re.findall(r'<tr[^>]*>(.*?)</tr>', p, re.S):
        c = [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip() for x in re.findall(r'<td[^>]*>(.*?)</td>', row, re.S)]
        if len(c) == 4 and c[1] and re.search(r'\d', c[3]):
            print(f'{c[0]} | {c[1]} | {c[3]}')
            n += 1
    print(f'{key}: {n} words')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['base']:
        for k in FOLDER:
            base(k)
    elif len(a) == 2 and a[0] == 'vocab':
        vocab(a[1])
    else:
        sys.exit(__doc__)
