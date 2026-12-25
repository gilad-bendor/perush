"""Base tables for the royal inscriptions of the kings of Akkade (keys of akkade_tools.py).

  python3 -I -B akkade_base.py save <dir-of-CDLI-json>   P….json -> sources/CDLI/RIME--Akkade-inscriptions/P<n>--RIME-<no>.atf
                                                         (the composite, then every witness)
  python3 -I -B akkade_base.py                           base/<text>.tsv for every composite of twelve case lines or more, and the measure

<text> = the king's letter and RIME's number: S1 = Sargon 1 (RIME 2.1.1.1); R Rimuš, M Maništušu, N Narām-Sîn, K Šar-kali-šarrī. The
Sumerian version of a bilingual is its own table, S1x. Columns: n (CDLI's running number, ′ after a break) | sect (the heading
CDLI puts over the line: a colophon, a caption) | brk (`+` when the composite marks a break before the line) | ref (witness, column:line) |
text (the composite; logograms in capitals; [ ] what no copy keeps) | wit (the best copy's own reading where it differs) | en (CDLI's English).
"""
import difflib
import glob
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, '..', 'sources'))
C = os.path.join(SRC, 'CDLI', 'RIME--Akkade-inscriptions')
_s = importlib.util.spec_from_file_location('case_base', os.path.join(HERE, '..', 'כתבי-לגש', 'case_base.py'))
cb = importlib.util.module_from_spec(_s)
_s.loader.exec_module(cb)
KING = {'1': 'S', '2': 'R', '3': 'M', '4': 'N', '5': 'K'}
SUX = re.compile(r'Sumerian version|colophon', re.I)
LINE = re.compile(r"(\d*(?:-\d+)?'?)\.{1,2}\s+(.*)$")      # R6 numbers one line 74-75; R7 has 30..
MIN = 12                                             # case lines: below it stand labels, bricks, seals and short dedications


def code(path):
    k, n = re.search(r'RIME-2\.01\.0?(\d)\.x?0*(\w+)\.atf', path).groups()
    return KING[k] + n


def save(src):
    os.makedirs(C, exist_ok=True)
    pool = {}                                        # every tablet that names the composites it holds, whether CDLI links it or not
    for f in glob.glob(os.path.join(src, 'P*.json')):
        try:
            d = json.load(open(f, encoding='utf-8'))[0]
        except ValueError:
            continue
        for x in [d] + [w['witness'] for w in d.get('witnesses') or []]:
            a = ((x.get('inscription') or {}).get('atf') or '').replace('\r', '')
            if a:
                pool[x['id']] = (x.get('designation') or '', x.get('museum_no') or '', a)
    for i, (des, _, a) in sorted(pool.items()):
        m = re.match(r'RIME (2\.01\.0[1-5]\.x?\w+) .*composite', des)
        if not m:
            continue
        num = re.escape(m[1]).replace(r'\.0', r'\.0?')
        wits = [(j, v) for j, v in sorted(pool.items()) if 'composite' not in v[0] and re.search(num + r'(?!\d)', v[0].replace('067', '06') + ' ' + ' '.join(re.findall(r'\$ \((RIME [\d.x]+)', v[2])))]
        with open(os.path.join(C, f'P{i}--RIME-{m[1]}.atf'), 'w', encoding='utf-8') as f:
            f.write(a.rstrip() + '\n')
            for j, (d2, mus, a2) in wits:
                f.write(f'\n#### witness P{j} ({mus})\n{section(a2, m[1]).rstrip()}\n')
        print(m[1], len(wits))


def section(atf, num):
    """The part of a collective tablet that holds this composite (CDLI marks where each begins), else the whole."""
    num = num.replace('.0', '.')
    out, on, seen, col = [], False, False, ''
    for ln in atf.split('\n'):
        m = re.match(r'\$ \(RIME ([\d.x]+)', ln)
        if m:
            on = m[1].replace('.0', '.') == num
            if on and not seen:
                out.append(col)
            seen = seen or on
        if ln.startswith('@column'):
            col = ln
        if on or ln.startswith('&'):
            out.append(ln)
    return '\n'.join(out) if seen else atf


def uni(t, sux=False):
    """CDLI's ATF in the folder's spelling; the logograms (`_…_`) in capitals, determinatives small."""
    on, out = False, ''
    for part in re.split(r'(_|\{[^}]*\})', t):
        if part == '_':
            on = not on
        elif on and not sux and not part.startswith('{'):
            out += re.sub(r'\d*\([^)]*\)|[^()\d]+|.', lambda m: m[0] if '(' in m[0] else m[0].replace('sz', 'š').upper(), part)
        else:
            out += part
    out = re.sub(r's,', 'ṣ', re.sub(r't,', 'ṭ', out)).replace('S,', 'Ṣ').replace("'a3", 'ʾa3')
    out = re.sub(r'(?<=REC)[₀-₉]+', lambda m: m[0].translate(str.maketrans('₀₁₂₃₄₅₆₇₈₉', '0123456789')), re.sub(r'[|]|\(\)', '', cb.uni(out)))
    return re.sub(r'\s+', ' ', out).strip()


def lines(atf):
    """[(n, sect, brk, ref, raw, en)] and the breaks inside / at the ends."""
    out, sect, brk, col, breaks = [], '', '', '', []
    for ln in atf.split('\n'):
        ln = ln.rstrip()
        if ln.startswith('@m=division'):
            sect = ln[12:].strip()
        elif ln.startswith('@column'):
            col = ln.split()[1]
        elif re.match(r'\$.*broken', ln):
            brk = '+'
            breaks.append(len(out))
        elif re.match(r'\$ *\(', ln) and 'RIME' not in ln and 'dividing' not in ln:
            sect = ln[1:].strip(' ()')
        m = LINE.match(ln)
        if m:
            n = m[1].replace("'", '′')
            if out and '′' not in n and out[-1][0].isdigit() and n.isdigit() and int(n) < int(out[-1][0]):
                n = str(int(out[-1][0]) + 1)         # S6 48 is numbered 4
            out.append([n, sect, brk, f'{col}:{n}', m[2].strip(), ''])
            brk = ''
        elif ln.startswith('#tr.en:') and out:
            out[-1][5] = ln[7:].strip()
    return out, breaks


def divisions(path):
    """{'': (rows, breaks), 'x': (…)}: the Akkadian text and, in a bilingual, the Sumerian one."""
    txt = open(path, encoding='utf-8').read()
    comp, *wits = re.split(r'\n#### witness ', txt)
    W = []
    for w in wits:
        # a collective tablet on which CDLI does not mark where this composite begins stands here whole (S3, S11, N6 …)
        num = re.search(r'--RIME-([\d.x]+)\.atf$', path)[1].replace('.0', '.')
        whole = num not in [m.replace('.0', '.') for m in re.findall(r'^\$ \(RIME ([\d.x]+)', w, re.M)] and '&' in w.split('\n')[1][1:]
        W.append((w.split('\n')[0].split(' ')[0], lines(w)[0], whole))
    parts = re.split(r'(?=@m=division (?:Sumerian|Akkadian))', comp)
    out = {}
    for p in parts:
        L, br = lines(p)
        if not L:
            continue
        if any(' %a ' in x[4] for x in L):           # one line, two columns: Sumerian %a Akkadian (K4 12 has the Sumerian only)
            two = [(x, (x[4].split(' %a ') + ['...'])[:2]) for x in L]
            out['x'] = ([x[:4] + [t[0], x[5]] for x, t in two], br)
            L = [x[:4] + [t[1], x[5]] for x, t in two]
        out['x' if 'Sumerian version' in p[:60] else ''] = (L, br)
    return out, W


def table(path):
    div, W = divisions(path)
    res = {}
    for d, (L, br) in div.items():
        a = [cb.fold(x[4].replace('_', '')) for x in L]
        best = [None] * len(L)
        for name, wl, whole in W:
            b = [cb.fold(x[4].replace('_', '')) for x in wl]
            pairs = []
            if whole:                                    # look only around the longest common stretch: another inscription's lines are no variants
                m = difflib.SequenceMatcher(None, a, b, autojunk=False).find_longest_match()
                lo = max(0, m.b - m.a - 5)
                wl, b = wl[lo:lo + len(a) + 10], b[lo:lo + len(a) + 10]
            sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
            for op, i1, i2, j1, j2 in sm.get_opcodes():
                if op == 'equal':
                    pairs += list(zip(range(i1, i2), range(j1, j2)))
                elif op == 'replace':                # pair what is most alike, in order
                    j = j1
                    for i in range(i1, i2):
                        c = max(range(j, j2), key=lambda y: difflib.SequenceMatcher(None, a[i], b[y], autojunk=False).ratio(), default=None)
                        if c is not None and difflib.SequenceMatcher(None, a[i], b[c], autojunk=False).ratio() > .6:
                            pairs.append((i, c))
                            j = c + 1
            for i, j in pairs:
                w = wl[j]
                k = (cb.lost(w[4])[0], w[4].count('['), a[i] != b[j])
                if best[i] is None or k < best[i][0]:
                    best[i] = (k, name, w)
        rows, bad, n = [], 0, 0
        for x, b in zip(L, best):
            sux = d == 'x' or bool(SUX.search(x[1]))
            t = uni(x[4], sux)
            w = uni(b[2][4], sux) if b else ''
            ls, k = cb.lost(x[4])
            bad, n = bad + ls, n + k
            same = cb.fold(x[4].replace('_', '')) == (cb.fold(b[2][4].replace('_', '')) if b else None)
            show = '' if not w or (same and w.count('[') <= t.count('[')) else w
            rows.append([x[0] or '30a', x[1], x[2], f'{b[1]} {b[2][3]}' if b else '', t, show, x[5]])
        res[d] = (rows, br, bad, n)
    return res


CURSE = {cb.fold(x) for x in """sza dub|su4-a|sza dub su4-a|u-sa-sa3-ku-ni|u-sa2-sa3-ku-ni|{d}en-lil2|u3|{d}utu|{d}inanna|suhusz-su|li-su2-ha|li-su2-hu
li-su3-ha|sze-numun-su|u3 sze-numun-su|li-il-qu3-ta2|li-il-qu3-tu|li-il-qu3-ut""".replace('\n', '|').split('|')}


def similar(tabs):
    """{text: [(share, other) …]}: of the case lines that are unbroken and do not belong to the common curse, the share that stands
    letter for letter in another text, the longer one of the two (R8 and N29 write several cases on a line: a substring counts)."""
    raw = {k: [cb.fold(r[4]) for r in v[0]] for k, v in tabs.items()}
    own = {k: [cb.fold(r[4]) for r in v[0] if '[' not in r[4] and '…' not in r[4] and cb.fold(r[4]) not in CURSE] for k, v in tabs.items()}
    size = {k: len(''.join(v)) for k, v in raw.items()}
    out = {}
    for k, a in own.items():
        r = []
        for j, b in raw.items():
            if j != k and j.rstrip('x') != k.rstrip('x') and (size[j], j) > (size[k], k):
                t = ''.join(b)
                r.append((sum(x in b or len(x) > 7 and x in t for x in a) / max(len(a), 1), j))
        out[k] = sorted(r, reverse=True) or [(0, '')]
    return out


def measure(tabs):
    """{text: dict(n, kept, piece, like, whole)}; a bilingual (S11, R18, K4) counts a case as kept when either version keeps it."""
    sim, out = similar(tabs), {}
    for k, (R, br, bad, n) in tabs.items():
        if k.endswith('x'):
            continue
        X = tabs.get(k + 'x')
        if X and len(X[0]) == len(R):                # the versions stand line beside line
            bad = sum(min(cb.lost(r[4])[0], cb.lost(x[4])[0]) for r, x in zip(R, X[0]))
        cut = [0] + sorted(b for b in br if 0 < b < len(R)) + [len(R)]
        out[k] = dict(n=len(R), kept=1 - bad / max(n, 1), breaks=len(cut) - 2, ends=len(br) - len(cut) + 2,
                      piece=max(y - x for x, y in zip(cut, cut[1:])), like=sim[k])
    return out


def all_tables():
    T = {}
    for p in sorted(glob.glob(C + '/P*.atf')):
        for d, v in table(p).items():
            T[code(p) + d] = v
    return T


def main():
    if len(sys.argv) > 2 and sys.argv[1] == 'save':
        return save(sys.argv[2])
    T = all_tables()
    os.makedirs(os.path.join(C, 'base'), exist_ok=True)
    for k, (rows, _, _, _) in T.items():
        if len(rows) >= MIN:
            with open(os.path.join(C, 'base', k + '.tsv'), 'w', encoding='utf-8') as f:
                f.write('n\tsect\tbrk\tref\ttext\twit\ten\n' + ''.join('\t'.join(r) + '\n' for r in rows))
    print('text | case lines | words kept | breaks inside, at the ends | longest piece | most like')
    for k, m in sorted(measure(T).items(), key=lambda x: ('SRMNK'.index(x[0][0]), int(re.sub(r'\D', '', x[0][1:]) or 0))):
        if m['n'] >= MIN:
            print(f"{k} | {m['n']} | {100 * m['kept']:.1f} % | {m['breaks']}, {m['ends']} | {m['piece']} | " + ', '.join(f'{100 * a:.0f} % {j}' for a, j in m['like'][:2]))


if __name__ == '__main__':
    main()
