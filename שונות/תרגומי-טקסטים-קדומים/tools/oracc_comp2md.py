#!/usr/bin/env python3
"""An ORACC epsd2/literary composite (= ETCSL's) -> the `transliteration.md` shape of tools/etcsl2md.py, for texts whose
ETCSL files cannot be fetched. Labels, breaks and variants as ETCSL's; letters in this folder's form (ŋ -> ĝ, h -> ḫ).

    python3 -I tools/oracc_comp2md.py <corpus.zip> <member.json> <Q…--lemmatised-morph.md> <transliteration.md> <title> <url>

The words come from the .md (tools/cdl2md.py --morph), the variants and the counted gaps from the JSON: a line with an
ETCSL variant note has no label there, and its variant words (word numbers from 1001) follow the main line. ORACC keeps the
words of the note, not its wording ("has instead" / "adds"): `(*variant:* …)`.
"""
import json
import re
import sys
import zipfile

# ORACC prints a compound sign twice, by its picture and by its name (`EŠ₂besideUŠ|EŠ₂.UŠ|`): only the name is kept
PICTURE = re.compile(r'[^\s{}-]*?(?:beside|above)[^|\s]*(?=\|)')


def letters(s):
    s = PICTURE.sub('', s.replace('A-ZIabove', 'a-ZIabove'))
    return s.translate(str.maketrans('ŋŊhH', 'ĝĜḫḪ'))


def scan(d):
    """[(label or None, number of variant words, [gaps after the line])]"""
    out = []

    def walk(ns):
        for n in ns:
            if n.get('node') == 'd' and n.get('type') == 'line-start':
                out.append([n.get('label'), 0, []])
            elif n.get('node') == 'd' and n.get('type') == 'nonx':
                gap = ' '.join(n[x] for x in ('extent', 'scope', 'state') if n.get(x))
                (out[-1][2] if out else []).append(gap)
            elif n.get('node') == 'l' and out:
                m = re.search(r'\.(\d+)$', n.get('ref', ''))
                out[-1][1] += bool(m and int(m.group(1)) > 1000)
            walk(n.get('cdl', []))
    walk(d['cdl'])
    return out


def main():
    zf, member, morph, out, title, url = sys.argv[1:7]
    info = scan(json.loads(zipfile.ZipFile(zf).read(member)))
    rows = [m.groups() for m in (re.match(r'^\*\*(.+?)\*\* (.*?)\s*$', x) for x in open(morph, encoding='utf-8')) if m]
    assert len(rows) == len(info), (len(rows), len(info))
    labs = []
    for lab, _ in rows:
        m = re.match(r'(?:Seg\.(\w), )?(\w+)$', lab)
        labs.append([m.group(1) or '', m.group(2)])
    for i, (seg, n) in enumerate(labs):
        if n == 'None':        # the line before the next number
            seg, nxt = labs[i + 1]
            labs[i] = [seg, str(int(re.match(r'\d+', nxt).group()) - 1)]
        elif n.isalpha():      # 79, A, B = 79, 79A, 79B
            labs[i] = [seg, re.match(r'\d+', labs[i - 1][1]).group() + n]
    assert len({tuple(x) for x in labs}) == len(labs), 'double labels'
    L = [f'# {title} -- a composite transliteration\n',
         f'ETCSL\'s composite as ORACC epsd2/literary republishes it (CC0; export 2022-12-07): {url}',
         'Converted with `tools/oracc_comp2md.py`; lemmas and morphology in the file beside it.\n',
         'Conventions: ĝ/ḫ/š; sign indices as subscripts; determinatives in {braces}; [ ] = restored; ⸢ ⸣ = damaged; … = lost',
         'sign(s) or word(s); X = illegible sign; `(*variant:* …)` = another manuscript\'s words (replacing or adding).',
         'Line numbers = ETCSL\'s composite; lines lost in every manuscript are counted in the notes, not numbered as entries.\n']
    cur = None
    for (seg, n), (_, tr), (_, var, gaps) in zip(labs, rows, info):
        if seg != cur and seg:
            L.append(f'\n## Segment {seg}\n')
        cur = seg
        w = letters(tr).split(' ')
        if var:
            w = w[:-var] + ['(*variant:*'] + w[-var:]
            w[-1] += ')'
        L.append(f'{n}. {" ".join(w)}  ')
        L += [f'*[note: {g}]*  ' for g in gaps]
    open(out, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(f'{out}: {len(rows)} lines')


if __name__ == '__main__':
    main() if len(sys.argv) == 7 else sys.exit(__doc__)
