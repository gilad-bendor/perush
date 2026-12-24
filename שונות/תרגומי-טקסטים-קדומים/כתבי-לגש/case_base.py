"""Base tables for the case-line inscriptions of Lagaš (keys GS EN UR UL of temple_tools.py).

  python3 -I -B case_base.py            write sources/CDLI/RIME--Lagash-inscriptions/base/<TEXT>.tsv for every text,
                                        and print per text: case lines, words lost on the artifact, unaligned ORACC lines
Columns: n (the CDLI composite's running number, ′ after a break) | ref (column.line of the best witness = RIME's numbering)
| text (ePSD2/royal's line, its [ ] kept, ĝ and ḫ as in ETCSL; CDLI's line where ORACC has none) | cdli (CDLI's reading where it
differs, with the [ ] of the best-preserved witness: the composite itself hides most restorations) | witness (which one)
| lem (ePSD2/royal: lemma[gloss]POS{morph;base}) | en (CDLI's English).
"""
import difflib
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, '..', 'sources'))
C = os.path.join(SRC, 'CDLI', 'RIME--Lagash-inscriptions')
O = os.path.join(SRC, 'ORACC', 'epsd2-royal--Lagash-inscriptions')
SUB = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
LINE = re.compile(r"(\d+)('?)\.\s*(.*)")


def fold(t):
    """One spelling for both editions: no damage marks, no determinatives' borders, the commonest sign-value pairs."""
    t = t.replace('sz', 'š').replace('SZ', 'Š').translate(str.maketrans('₀₁₂₃₄₅₆₇₈₉ŋĝḫŊ', '0123456789gghg')).lower()
    t = re.sub(r'\([a-zšʾ\'0-9]*@[cv]\)|\(aš\)|\(diš\)|\(u\)|[\[\]#?!<>⟨⟩⸢⸣*\s…{}.()|-]', '', t)
    for a, b in (('du11', 'dug4'), ('sa6', 'sag9'), ('ba6', 'u2'), ('i7', 'id2'), ('ku3', 'kug'), ('u4', 'ud'), ('sipa', 'sipad'),
                 ('sipadd', 'sipad'), ('gidri', 'gidru'), ('bala', 'bal'), ('sig4', 'šeg12'), ('mu10', 'mu'), ('gu10', 'mu'),
                 ('kalagga', 'kalga'), ('šag4', 'ša3'), ('šagga', 'ša3ga'), ('zid', 'zi'), ('tud', 'tu'), ('dug3', 'du10')):
        t = t.replace(a, b)
    return t


def uni(t):
    t = t.replace('sz', 'š').replace('SZ', 'Š').replace('_', '')
    t = re.sub(r'(?<=[a-zA-ZšŠ])h|h(?=[a-zA-ZšŠ])', 'ḫ', t)
    t = re.sub(r'(?<=[A-ZŠ])H|H(?=[A-ZŠ])', 'Ḫ', t)
    t = re.sub(r"(\d+(?:/\d+)?)\((asz|disz|u|gesz2|gesz'u|szar2|szar'u|šar'u|šar2|geš2|geš'u|aš|diš|barig|ban2|gur|iku|esze3|eše3|bur3)?@?[cvt]?\)",
               lambda m: m.group(1) + '(' + (m.group(2) or '') + ')', t)
    t = re.sub(r'(?<=[A-Za-zšŠḫḪ])(\d+)', lambda m: m.group(1).translate(SUB), t)
    return re.sub(r'\s+', ' ', re.sub(r'[#!*]', '', t).replace('...', '…')).strip()


def cdli(path):
    blocks, cur, col, surf = [], None, '', ''
    for ln in open(path, encoding='utf-8'):
        ln = ln.rstrip()
        if ln.startswith('&'):
            cur = dict(name=ln[1:].strip(), lines=[], gaps=[])
            blocks.append(cur)
            col = surf = ''
        elif ln.startswith('@column'):
            col = ln.split()[1]
        elif ln.startswith(('@obverse', '@reverse')):
            surf = {'@o': 'o', '@r': 'r'}[ln[:2]]
        elif ln.startswith('$'):
            cur['gaps'].append((len(cur['lines']), ln[1:].strip()))
        elif LINE.match(ln):
            m = LINE.match(ln)
            cur['lines'].append(dict(n=m[1] + ('′' if m[2] else ''), ref=surf + col + ':' + m[1] + m[2].replace("'", '′'), t=m[3], q='', en=''))
        elif ln.startswith('>>') and cur['lines']:
            q = ln.split()
            cur['lines'][-1]['q'] = re.sub(r'^0+(?=\d)', '', q[1] if len(q) > 1 else '').replace("'", '′')
        elif ln.startswith('#tr.en:') and cur['lines']:
            cur['lines'][-1]['en'] = ln[7:].strip()
    return blocks


def oracc(path):
    out = []
    for ln in open(path, encoding='utf-8'):
        m = re.match(r'^\*\*(.+?)\*\* (.*?)\s*$', ln)
        if m:
            out.append([m[1], m[2], ''])
        m = re.match(r'^\s*<sub>lem: (.*)</sub>', ln)
        if m and out:
            out[-1][2] = m[1]
    return [x for x in out if x[1]]


def lost(t):
    """(lost, all) words of an ATF line: a word wholly inside [ ], or an ellipsis, is lost."""
    depth, n, ls = 0, 0, 0
    for w in t.split():
        kept = ''
        for ch in w:
            if ch == '[':
                depth = 1
            elif ch == ']':
                depth = 0
            elif not depth:
                kept += ch
        n += 1
        ls += not re.sub(r'[\W_x.]', '', kept.replace('...', ''))
    return ls, n


def align(a, b):
    """{i: [j …]}: the best monotone alignment of two line lists; one line of a may stand for two or three of b."""
    # line by line only when the two really run in step: Statues D, E, F, N, O have as many lines in both editions, but
    # ORACC puts the caption first and CDLI last (2026-12-24)
    if a and len(a) == len(b) and min(difflib.SequenceMatcher(None, x, y, autojunk=False).ratio() for x, y in zip(a[:6], b[:6])) > .6:
        return {i: [i] for i in range(len(a))}

    def best(ia, ib):
        A, B, memo = [a[i] for i in ia], [b[j] for j in ib], {}

        def sim(x, y):
            if (x, y) not in memo:
                memo[x, y] = 1.0 if x == y else difflib.SequenceMatcher(None, x, y, autojunk=False).ratio()
            return memo[x, y]
        n, m = len(A), len(B)
        S, W = [[0.0] * (m + 1) for _ in range(n + 1)], {}
        for i in range(n - 1, -1, -1):
            for j in range(m, -1, -1):
                S[i][j], W[i, j] = S[i + 1][j], 0
                if j < m and S[i][j + 1] > S[i][j]:
                    S[i][j], W[i, j] = S[i][j + 1], -1
                if abs((i - j) - (n - m) / 2) > 45:
                    continue
                for k in (1, 2, 3):
                    if j + k <= m:
                        r = sim(A[i], ''.join(B[j:j + k]))
                        v = (r - .45) * (1 + min(len(A[i]), 12) / 12) + S[i + 1][j + k]
                        if r > .45 and v > S[i][j] + 1e-9:
                            S[i][j], W[i, j] = v, k
        i = j = 0
        while i < n and j <= m:
            k = W[i, j]
            if k == -1:
                j += 1
            else:
                if k:
                    yield ia[i], [ib[x] for x in range(j, j + k)]
                i, j = i + 1, j + k
    out = dict(best(list(range(len(a))), list(range(len(b)))))
    used = {j for v in out.values() for j in v}   # a block that stands elsewhere in the other edition (Statue B 1-20)
    out.update(best([i for i in range(len(a)) if i not in out], [j for j in range(len(b)) if j not in used]))
    if len(a) == len(b):   # a line whose two readings share no sign (E 102 *libir* / *sumun*), between two matched ones
        for i in range(1, len(a) - 1):
            j = out.get(i - 1, [-9])[-1] + 1
            if i not in out and out.get(i + 1) == [j + 1] and j not in {y for v in out.values() for y in v}:
                out[i] = [j]
    return out


def oracc_text(t):
    """ORACC's reading in the corpus's spelling (ETCSL's: ĝ, ḫ), without cdl2md's doubled compound names."""
    t = re.sub(r'[^\s{}\-]*?(?:beside|containing)[^\s|]*(?=\|)', '', t).replace('|NE.RU|', 'erim₂')
    t = re.sub(r"(\d+(?:/\d+)?)\((aš|diš)(?:@c)?\)", r'\1', t)
    return t.translate(str.maketrans('ŋŊhH', 'ĝĜḫḪ')).replace('’', "'").strip()


def table(path):
    blocks = cdli(path)
    comp, wits = blocks[0], blocks[1:]
    by = {}
    for w in wits:
        if not any(x['q'] for x in w['lines']) and len(w['lines']) == len(comp['lines']):   # a lone witness without links
            for x, c in zip(w['lines'], comp['lines']):
                x['q'] = c['n']
        for x in w['lines']:
            by.setdefault(x['q'], []).append((w['name'], x))
    og = glob.glob(os.path.join(O, '*--' + os.path.basename(path)[9:-4] + '.md'))
    ol = oracc(og[0]) if og else []
    al = align([fold(x['t']) for x in comp['lines']], [fold(x[1]) for x in ol])
    rows, bad, all_ = [], 0, 0
    for i, x in enumerate(comp['lines']):
        ws = by.get(x['n'], [])
        ws = sorted(ws, key=lambda w: (lost(w[1]['t'])[0], w[1]['t'].count('['), wits and [b['name'] for b in wits].index(w[0])))
        name, w = ws[0] if ws else ('', None)
        t = w['t'] if w and fold(w['t']) == fold(x['t']) else x['t']
        ls, n = lost(w['t'] if w else x['t'])
        bad, all_ = bad + ls, all_ + n
        o = [ol[j] for j in al.get(i, [])]
        ot = oracc_text(' '.join(y[1] for y in o))
        rows.append([x['n'], w['ref'] if w else '', ot or uni(t), '' if ot and fold(ot) == fold(x['t']) else uni(t) if ot else 'CDLI only',
                     re.sub(r'.*= *', '', name).strip(), ' '.join(y[2] for y in o), x['en']])
    return rows, comp['gaps'], bad, all_, len(ol), len({j for v in al.values() for j in v})


def main():
    os.makedirs(os.path.join(C, 'base'), exist_ok=True)
    print('text | case lines | words lost on the artifact | breaks | ORACC lines (aligned)')
    for p in sorted(glob.glob(C + '/P*.atf')):
        rows, gaps, bad, n, ol, oa = table(p)
        name = os.path.basename(p)[9:-4]
        if rows:
            with open(os.path.join(C, 'base', name + '.tsv'), 'w', encoding='utf-8') as f:
                f.write('n\tref\ttext\tcdli\twitness\tlem\ten\n' + ''.join('\t'.join(r) + '\n' for r in rows))
        inner = sum(1 for g in gaps if 0 < g[0] < len(rows))
        print(f'{name} | {len(rows)} | {bad}/{n} = {100 * bad // max(n, 1)}% | {inner} | {ol} ({oa})')


if __name__ == '__main__':
    main()
