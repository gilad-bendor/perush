#!/usr/bin/env python3
"""One translator's front end for the Sumerian texts of Round 12 run 2, which live in four corpora with four tools.

Each corpus's own tool stays the verifier and the builder (lament_tools.py LNI LER; netherworld_tools.py DGA IBL;
kol_tools.py P4 P5 P8 P13 NAN NAW; wisdom_tools.py MH). This script reads their base lines and gives one shape of data:
  sux_companions.py data KEY [FROM TO]    label, transliteration, ETCSL's lemmas (`lemma[label]`); no English
  sux_companions.py tr KEY [FROM TO]      ETCSL's English, rank 3: AFTER your own reading is on disk
  sux_companions.py skel KEY              skeleton file(s) with the exact base lines and `> טרם תורגם` (never over a draft)
  sux_companions.py rel KEY [FROM TO]     near-identical lines already translated in the folder, with their Hebrew
  sux_companions.py src '<regex>' … [N]   how the whole folder rendered Sumerian words: up to N (6) lines a word, spread
                                          over the corpora, whole words (hyphens are borders); give many words at once
  sux_companions.py lexmap FILE…          lemma <-> Hebrew, both ways, from the פירוק bullets of annotated files
  sux_companions.py heb FILE… [FROM TO]   the `>` lines alone, niqqud kept: to read the Hebrew by itself
  sux_companions.py damage                the rule for leaving damaged pieces out, applied: what is out, and the near misses
Run with python3 -I -B.

The rule. A line is readable when at least 60 % of its words stand outside brackets and lacunae and at least two words
remain (a refrain's restored rubric counts as readable). Out: in a poem, a stretch of five or more consecutive lines that
begins and ends with an unreadable line, has fewer than a third readable, and never two readable in a row; in the proverbs,
a proverb with fewer than two readable words or fewer than 60 % of its words readable.
"""
import glob
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
SRC = os.path.join(ROOT, 'sources')

LAM, NET, KOL, WIS = 'קינות-על-ערים', 'העולם-התחתון', 'קולות-היום-יום', 'ספרות-החכמה-והצדיק-הסובל'
KEYS = {   # key: (corpus, ETCSL number, line ranges of the files or None)
    'LNI': (LAM, '2.2.4', [('1', '178'), ('179', '323')]), 'LER': (LAM, '2.2.6', None),
    'DGA': (NET, '1.4.1.1', None), 'IBL': (NET, '1.4.4', None),
    'NAN': (KOL, '5.5.2', None), 'NAW': (KOL, '5.5.3', None), 'MH': (WIS, '5.2.4', None),
    'P4': (KOL, '6.1.04', None), 'P5': (KOL, '6.1.05', [('A1', 'D46'), ('D47', 'D161')]),
    'P8': (KOL, '6.1.08', None), 'P13': (KOL, '6.1.13', None),
}


def load(path, name):
    sys.path.insert(0, os.path.dirname(path))
    sp = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def files(key):
    c, _, _ = KEYS[key]
    if c == LAM:
        P = load(os.path.join(ROOT, LAM, 'lament_tools.py'), 'lament_tools').PROJECTS[key]
        return [os.path.join(ROOT, LAM, P['dir'], a) for a in P['annotated']]
    if c == NET:
        P = load(os.path.join(ROOT, NET, 'netherworld_tools.py'), 'netherworld_tools').PROJECTS[key]
        return [os.path.join(ROOT, NET, P['dir'], a) for a in P['annotated']]
    if c == KOL:
        return load(os.path.join(ROOT, KOL, 'kol_tools.py'), 'kol_tools').unit_paths(key)
    return [load(os.path.join(ROOT, WIS, 'wisdom_config.py'), 'wisdom_config').annotated_path(key)]


def base(key):
    """([(label, transliteration)], {label: proverb number}) exactly as the corpus's own verifier wants them."""
    c, _, _ = KEYS[key]
    if c == LAM:
        m = load(os.path.join(ROOT, LAM, 'lament_tools.py'), 'lament_tools')
        P = m.PROJECTS[key]
        return m.etcsl_lines(P['etcsl'], P.get('versions', ()), P.get('skip', ())), {}
    if c == NET:
        return [(a, t) for a, t, _ in load(os.path.join(ROOT, NET, 'netherworld_tools.py'), 'netherworld_tools').source(key)], {}
    if c == KOL:
        ls, _, prov = load(os.path.join(ROOT, KOL, 'kol_tools.py'), 'kol_tools').base_lines(key)
        return [(x[0], x[1]) for x in ls], prov
    o, n = load(os.path.join(ROOT, WIS, 'wisdom_config.py'), 'wisdom_config').ebl_lines(key)[:2]
    return [(k, n[k]) for k in o], {}


def cut(rows, a, b):
    labels = [x[0] for x in rows]
    return rows[labels.index(a) if a else 0:labels.index(b) + 1 if b else None]


def lemmas(key, rows):
    nw = load(os.path.join(ROOT, NET, 'netherworld_tools.py'), 'netherworld_tools')
    no = KEYS[key][1]
    x = glob.glob(os.path.join(SRC, 'ETCSL', no + '--*', f'c.{no}.xml'))[0]
    return nw.align_content(rows, nw.etcsl_lem(os.path.relpath(x, SRC)))


def data(key, a=None, b=None):
    rows, prov = base(key)
    lem, last = dict(zip([r[0] for r in rows], lemmas(key, rows))), None
    for lab, t in cut(rows, a, b):
        if prov.get(lab) and prov[lab] != last:
            last = prov[lab]
            print(f'\n=== proverb {last}')
        print(f'{lab} | {t}\n    {lem[lab]}')


def tr(key, a=None, b=None):
    """ETCSL's paragraphs; for the proverbs by proverb number, for a poem by the paragraph's first line."""
    rows, prov = base(key)
    want = {x[0] for x in cut(rows, a, b)}
    if KEYS[key][0] == KOL:
        t3 = load(os.path.join(ROOT, KOL, 'kol_tools.py'), 'kol_tools').base_lines(key)[1]
        for lab, _ in rows:
            if lab in t3 and lab in want:
                print(f'{prov.get(lab) or lab}: {t3[lab]}')
        return
    for ln in open(glob.glob(os.path.join(SRC, 'ETCSL', KEYS[key][1] + '--*', 'translation.md'))[0], encoding='utf-8'):
        if ln.startswith(('**', '## ')):
            m = re.match(r'^\*\*(\d+)[A-Za-z]*(?:[-–](\d+))?', ln)
            if m and a and b:
                n = lambda s: int(re.search(r'\d+', s).group())
                if int(m.group(2) or m.group(1)) < n(a) or int(m.group(1)) > n(b):
                    continue   # segments restart the count: a wider hit is only more context
            print(ln.rstrip())


def skel(key):
    rows, prov = base(key)
    fs = files(key)
    parts = [cut(rows, a, b) for a, b in KEYS[key][2]] if KEYS[key][2] else [rows]
    for f, part in zip(fs, parts, strict=True):
        if os.path.exists(f) and any(x.startswith('> ') and 'טרם תורגם' not in x for x in open(f, encoding='utf-8')):
            sys.exit(f'{f} has drafted lines: not overwritten')
        os.makedirs(os.path.dirname(f), exist_ok=True)
        out, last = ['# ' + key + ' – תרגום מוער\n\n(הכותרת, הפסקאות והכותרות `## `: המתרגם.)\n\n---\n'], None
        for lab, t in part:
            if prov.get(lab) and prov[lab] != last:
                last = prov[lab]
                out.append(f'<!-- proverb {last} -->')
            out.append(f'### {lab}\n`{t}`\n> [טרם תורגם]\n')
        open(f, 'w', encoding='utf-8').write('\n'.join(out))
        print(f'{os.path.relpath(f, ROOT)}: {len(part)} entries')


def rel(key, a=None, b=None):
    import difflib
    sr = load(os.path.join(HERE, 'sumerian_rel.py'), 'sumerian_rel')
    mine = {os.path.abspath(f) for f in files(key)}
    pool = [(os.path.relpath(p, ROOT), lab, sr.key(t), h, os.path.abspath(p) in mine, set(sr.key(t).split()))
            for p in glob.glob(os.path.join(ROOT, '**', 'annotated*.rtl.md'), recursive=True)
            for lab, t, h in sr.entries(p) if 'טרם תורגם' not in h]
    for lab, t in cut(base(key)[0], a, b):
        k = sr.key(t)
        if len(k) < 8:
            continue
        hits, ks = [], set(k.split())
        sm = difflib.SequenceMatcher(None, '', k)   # difflib caches its second sequence
        for f, l2, k2, h, own, k2s in pool:
            # a ratio of .7 needs a good share of common signs: a cheap filter before difflib
            if own and l2 == lab or 5 * len(ks & k2s) < 2 * max(len(ks), len(k2s)):
                continue
            sm.set_seq1(k2)
            if sm.real_quick_ratio() >= .7 and sm.quick_ratio() >= .7 and sm.ratio() >= .7:
                hits.append((sm.ratio(), f, l2, k2, h))
        if hits:
            print(f'### {lab}  `{k}`')
            for r, f, l2, k2, h in sorted(hits, reverse=True)[:5]:
                print(f'  {r:.2f} {f} {l2}: `{k2}`\n       > {h}')


def src(pats, n):
    sr = load(os.path.join(HERE, 'sumerian_rel.py'), 'sumerian_rel')
    pool = [(os.path.relpath(p, ROOT), lab, re.sub(r'[\[\]⸢⸣?!⟨⟩]', '', t), h)
            for p in sorted(glob.glob(os.path.join(ROOT, '**', 'annotated*.rtl.md'), recursive=True))
            for lab, t, h in sr.entries(p) if 'טרם תורגם' not in h]
    for pat in pats:
        rx = re.compile(r'(^|[\s\-{}])(' + pat + r')($|[\s\-{}])')
        hits = [x for x in pool if rx.search(x[2])]
        print(f'== {pat}: {len(hits)} lines')
        for f, lab, t, h in hits[::max(1, -(-len(hits) // n))]:
            print(f'  {f} {lab}: `{t}`\n      > {h}')


def damage():
    def rows(no):
        ver = seg = ''
        for ln in open(glob.glob(os.path.join(SRC, 'ETCSL', no + '--*', 'transliteration.md'))[0], encoding='utf-8'):
            if re.match(r'^\*\*[^*]+\*\*\s*$', ln):
                ver = 'U.' if 'from Urim' in ln else ''
            m = re.match(r'^## Segment (\w+)', ln)
            if m:
                seg = m.group(1)
            m = re.match(r'^(\d+[A-Za-z]*|[A-E])\. (.*)', ln)
            if m:
                yield ver + seg + m.group(1), m.group(2).rstrip()

    def measure(t):
        t = re.sub(r'\(gloss:.*?\)|\(\*.*?\*[^)]*\)|\*[^*]*\*|———', '', t)
        res = len(' '.join(re.findall(r'\[([^\]]*)\]', t)).split())
        w = re.sub(r'[⸢⸣?]', '', re.sub(r'\[[^\]]*\]', '', t)).split()
        good = [x for x in w if not re.fullmatch(r'[X…\-()«»]+', x) and not re.search(r'-X|X-', x)]
        return len(good), len(w) + res

    total = 0
    for key, (corpus, no, _) in KEYS.items():
        L = list(rows(no))
        if not key.startswith('P'):
            ok = []
            for _, t in L:
                g, n = measure(t)
                rubric = re.search(r'ki-ru-gu₂|ĝiš-gi₄-ĝal₂', re.sub(r'[\[\]⸢⸣]', '', t))
                ok.append(bool(rubric or (n and g >= min(2, n) and g / n >= .6)))
            i, out = 0, []
            while i < len(L):
                end = None
                if not ok[i]:
                    for j in range(i + 4, len(L)):
                        w = ok[i:j + 1]
                        if any(w[k] and w[k + 1] for k in range(len(w) - 1)):
                            break
                        if not ok[j] and 3 * sum(w) < len(w):
                            end = j
                if end is None:
                    i += 1
                else:
                    out.append((i, end))
                    i = end + 1
            left = sum(b - a + 1 for a, b in out)
            print(f'{key}: {len(L)} lines, {len(L) - sum(ok)} unreadable; out {left}: '
                  + (', '.join(f'{L[a][0]}–{L[b][0]}' for a, b in out) or 'none'))
        else:
            x = open(glob.glob(os.path.join(SRC, 'ETCSL', no + '--*', f'c.{no}.xml'))[0], encoding='utf-8', errors='replace').read()
            P = {}
            for rest, (lab, t) in zip(re.findall(r'<l n="[^"]+" id="c[0-9]+\.(?:[A-Z]+\.)?([^"]*)"', x), L, strict=True):
                g, n = measure(t)
                p = P.setdefault('.'.join(rest.split('.')[:2]), [0, 0, 0])
                p[0], p[1], p[2] = p[0] + g, p[1] + n, p[2] + 1
            out = {p: v for p, v in P.items() if v[0] < 2 or v[0] / v[1] < .6}
            left = sum(v[2] for v in out.values())
            print(f'{key}: {len(P)} proverbs, {len(L)} lines; out {len(out)} ({left} lines): ' + ' '.join(out))
            print('   near misses, kept (60–70 % readable): ' + ' '.join(p for p, v in P.items() if p not in out and v[0] / v[1] < .7))
        mine = base(key)[0]
        assert len(mine) == len(L) - left, (key, len(mine), len(L) - left)   # the corpus tool leaves out exactly these
        total += len(mine)
    print(f'kept: {total} lines')


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == 'damage':
        return damage()
    if a[0] in ('data', 'tr', 'rel') and len(a) > 1:
        return globals()[a[0]](a[1], *a[2:4])
    if a[0] == 'skel':
        return skel(a[1])
    if a[0] == 'heb':
        fs = [x for x in a[1:] if os.path.exists(x)]
        rng = [x for x in a[1:] if x not in fs]
        for f in fs:
            rows = re.findall(r'^### (\S+)\n(?:(?!### ).*\n)*?> (.*)$', open(f, encoding='utf-8').read(), re.M)
            for lab, h in cut(rows, *rng) if rng else rows:
                print(f'{lab}  {h}')
        return
    if a[0] == 'src' and len(a) > 1:
        n = int(a.pop()) if a[-1].isdigit() else 6
        return src(a[1:], n)
    if a[0] == 'lexmap':
        it = load(os.path.join(ROOT, 'הימנוני-אינאנה-ושיריה', 'inana_tools.py'), 'inana_tools')
        it.ct.paths = lambda k: [k]
        return it.ct.lexmap([os.path.abspath(x) for x in a[1:]])
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
