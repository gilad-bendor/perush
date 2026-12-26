#!/usr/bin/env python3
"""CDLI's transliterations of single tablets, laid under the lines of a composite: what each copy has, with its English.

    python3 -I tools/cdli_score.py <transliteration.md> <out.tsv> <witness.atf> …

A witness line goes to the composite line that its `>>Q… n` / `>>A n` link names; without links, to the line whose signs hold
the largest share of its preserved signs (at least 0.6, >= 4 signs, in the order of the text where two lines tie).
out.tsv: label, tablet (P number), surface and line, transliteration (folder letters), CDLI's English, how it was placed.
"""
import collections
import re
import sys

LET = [('sz', 'š'), ('SZ', 'Š'), ('h', 'ḫ'), ('H', 'Ḫ')]
SUB = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')


def folder(s):
    s = s.replace('#', '').replace('*', '')
    s = re.sub(r'\bsz(?=[aeiu])', 'š', s)
    for a, b in LET:
        s = s.replace(a, b)
    s = re.sub(r'(?<=[a-zšḫĝA-Z])(\d+)', lambda m: m.group(1).translate(SUB), s)
    for a, b in (('ĝesz', 'ĝiš'), ('{geš}', '{ĝiš}'), ('{giš}', '{ĝiš}'), ('...', '…')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()


CANON = {'ku₃': 'kug', 'u₄': 'ud', 'za₃': 'zag', 'du₁₀': 'dug₃', 'du₁₁': 'dug₄', 'ša₃': 'šag₄', 'gu₁₀': 'ĝu₁₀', 'mu': 'mu',
         'ku₄': 'kur₉', 'keš₂': 'keše₂', 'uri₂': 'urim₂', 'unu': 'unug', 'sag': 'saĝ', 'gen': 'ĝen', 'gen₆': 'gen₆', 'giri₃': 'ĝiri₃',
         'gal₂': 'ĝal₂', 'nig₂': 'niĝ₂', 'geštu₂': 'ĝeštug₂', 'geš': 'ĝiš', 'geš₃': 'ĝiš₃', 'gar': 'ĝar', 'du₈': 'du₈', 'duḫ': 'du₈'}


def signs(s):
    s = re.sub(r'[\[\]⸢⸣?!⟨⟩<>…{}|]', ' ', s.lower())
    out = [CANON.get(x, x) for x in re.split(r'[\s.\-]+', s) if x and x != 'x']
    return [x.replace('ĝ', 'g') for x in out]


def composite(p):
    seg, out = '', []
    for ln in open(p, encoding='utf-8'):
        m = re.match(r'^## Segment (\w+)', ln)
        if m:
            seg = m.group(1)
        m = re.match(r'^(\d+[A-Za-z]*)\. (.*?)\s*$', ln)
        if m:
            out.append((seg + m.group(1), m.group(2)))
    return out


def witness(p):
    """[(P number, place, text, link or None, english)]"""
    pn, surf, col, out = re.search(r'P\d+', p).group(), '', '', []
    for ln in open(p, encoding='utf-8'):
        ln = ln.rstrip()
        if re.match(r'@(obverse|reverse|surface|left|edge|fragment)', ln):
            surf, col = ln[1:4], ''
        elif ln.startswith('@column'):
            col = ' ' + ' '.join(ln.split()[1:])
        elif re.match(r"^\d[^ ]*\. ", ln):
            n, t = ln.split('. ', 1)
            out.append([pn, f'{surf}{col} {n}', folder(t), None, ''])
        elif ln.startswith('>>') and out:
            out[-1][3] = ln.split()[-1].lstrip('0')
        elif ln.startswith('#tr.en:') and out:
            out[-1][4] = (out[-1][4] + ' ' + ln[7:].strip()).strip()
    return out


def main():
    comp = composite(sys.argv[1])
    by = {re.sub(r'^A(?=\d)', '', lab).lower(): lab for lab, _ in comp}
    csig = [collections.Counter(signs(t)) for _, t in comp]
    rows = []
    order = {lab: i for i, (lab, _) in enumerate(comp)}
    for w in sys.argv[3:]:
        last, first = -1, len(rows)
        for pn, pl, t, link, en in witness(w):
            lab, how = by.get((link or '').lower()), 'link'
            sg = collections.Counter(signs(t))
            if lab is None and sum(sg.values()) >= 4:
                sc = [(sum((sg & c).values()) / sum(sg.values()), -abs(i - last - 1), i) for i, c in enumerate(csig)]
                b = max(sc)
                if b[0] >= 0.6:
                    lab, how, last = comp[b[2]][0], f'{b[0]:.2f}', b[2]
            rows.append((lab or '?', pn, pl, t, en, how if lab else 'unplaced'))
        # an unplaced stretch between two placed lines, as long as the composite's own stretch there: placed by the order
        i = first
        while i < len(rows):
            j = i
            while j < len(rows) and rows[j][0] == '?':
                j += 1
            if j > i > first and j < len(rows):
                a, b = order[rows[i - 1][0]], order[rows[j][0]]
                if b - a == j - i + 1:
                    for x in range(i, j):
                        rows[x] = (comp[a + 1 + x - i][0],) + rows[x][1:5] + ('order',)
            i = j + 1
    rows.sort(key=lambda r: order.get(r[0], 10 ** 6))
    open(sys.argv[2], 'w', encoding='utf-8').write('label\ttablet\tplace\ttransliteration\tenglish\tplaced\n' + ''.join('\t'.join(r) + '\n' for r in rows))
    print(f'{sys.argv[2]}: {len(rows)} tablet lines, {sum(r[0] == "?" for r in rows)} unplaced, '
          f'{len({r[0] for r in rows if r[4] and r[0] != "?"})} of {len(comp)} composite lines with English')


if __name__ == '__main__':
    main() if len(sys.argv) > 3 else sys.exit(__doc__)
