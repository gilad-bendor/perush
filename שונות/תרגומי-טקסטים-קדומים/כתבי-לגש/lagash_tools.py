"""The writings of Lagaš beside the Gudea Cylinders (Round 13 run 1, 2026-12-23): the new keys of temple_tools.py.

  2-פסלי-גודאה:      GS   fifteen statue inscriptions of Gudea (RIME 3/1.1.7.StA–I, K, M–Q)
  3-לגש-הקדומה:      EN   Enmetena's border cone (RIME 1.9.5.1);  U1, U3  Uru-inimgina's reforms (1.9.9.1, 1.9.9.3);
                     U5   the lament over Lagaš (1.9.9.5)
  4-המנוני-הצדק:     NSA  Nanše A (ETCSL 4.14.1);  HSA  Ḫendursaĝa A (ETCSL 4.06.1)
Built on ../הימנוני-אינאנה-ושיריה/inana_tools.py (and through it myth_tools, canon_tools, netherworld_tools: the corpus-wide
Sumerian gates and traps), re-pointed at this folder; the Cylinders' own gates (temple_tools.RESERVED) are added.

An entry of GS, EN, U1, U3, U5 is a sense unit of several case lines (units.tsv): its label is their range (`B.28–33`), its
backticked line holds the cases joined by ` / `, and its `>` line has exactly as many segments joined by ` / `, in the same
order – so the Hebrew reads as a sentence and every case can still be counted.

Usage (python3 -I -B, from any directory; temple_tools.py passes these keys on):
  verify KEY|all [--strict]    as canon_tools, plus the segment count, and a report of case lines written alike and
                               rendered differently
  build [2|3|4]                translation.rtl.md of each project; then verify
  skel KEY                     the skeleton annotated-KEY.rtl.md (never over a drafted file)
  data KEY <dir>               KEY--source.txt (text, lemma and morphology, the other edition's readings; NO English) and
                               KEY--english.txt, two files
  cases KEY '<regex>'          the case lines whose transliteration matches, with their Hebrew
  grep KEY|all '<Hebrew>' | rel KEY FROM TO | lexmap [KEY…] | damage | selftest
"""
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
SRC = os.path.join(ROOT, 'sources')


def _load(path, name):
    sp = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


it = _load(os.path.join(ROOT, 'הימנוני-אינאנה-ושיריה', 'inana_tools.py'), 'inana_tools')
cb = _load(os.path.join(HERE, 'case_base.py'), 'case_base')
mt, ct, nw, B, E, P = it.mt, it.ct, it.nw, it.B, it.E, it.P

P1, P2, P3 = '2-פסלי-גודאה', '3-לגש-הקדומה', '4-המנוני-הצדק'
BASE = os.path.join(cb.C, 'base')
CASE = {'GS': [f'Gudea-Statue-{x}' for x in 'ABCDEFGHIKMNOPQ'], 'EN': ['Enmetena-1'], 'U1': ['Uru-inimgina-1'],
        'U3': ['Uru-inimgina-3'], 'U5': ['Uru-inimgina-5']}
TEXTS = {
    'GS': dict(d=P1, name='The statues of Gudea'), 'EN': dict(d=P2, name="Enmetena's border cone"),
    'U1': dict(d=P2, name="Uru-inimgina's reforms (1)"), 'U3': dict(d=P2, name="Uru-inimgina's reforms (3)"),
    'U5': dict(d=P2, name='The lament over Lagaš'),
    'NSA': dict(d=P3, name='Nanše A', no='4.14.1', slug='Nanshe-A', q='Q000690'),
    'HSA': dict(d=P3, name='Ḫendursaĝa A', no='4.06.1', slug='Hendursaga-A', q='Q000621'),
}
KEYS = list(TEXTS)
ORDER = {d: [k for k in KEYS if TEXTS[k]['d'] == d] for d in (P1, P2, P3)}
OUT = {'NSA': [('238', '242')], 'HSA': [('A55', 'A73')]}   # left out by the rule of `damage`
for _k, _t in TEXTS.items():
    _t['p'] = os.path.relpath(os.path.join(HERE, _t['d']), ct.HERE)
    if 'no' in _t:
        _b = f'ETCSL/{_t["no"]}--{_t["slug"]}'
        _t.update(etcsl=f'{_b}/transliteration.md', etr=f'{_b}/translation.md', cxml=f'{_b}/c.{_t["no"]}.xml')
    ct.TEXTS[_k] = _t
mt.HERE, mt.TEXTS, mt.KEYS, mt.ORDER, mt.TOOL = HERE, TEXTS, KEYS, ORDER, 'lagash_tools.py'
mt.P1, mt.P2, mt.P3 = P1, P2, P3
mt.paths = ct.paths = lambda key: [os.path.join(HERE, TEXTS[key]['d'], f'annotated-{key}.rtl.md')]


# ---- the bases
def rows(text):
    """[dict] of a base table (case_base.py)."""
    L = [ln.rstrip('\n').split('\t') for ln in open(os.path.join(BASE, text + '.tsv'), encoding='utf-8')]
    return [dict(zip(L[0], x)) for x in L[1:]]


def units(key):
    """[(label, [row …])]: the sense units, in order."""
    cut = {}
    for ln in open(os.path.join(HERE, 'units.tsv'), encoding='utf-8'):
        if not ln.startswith('#'):
            t, pre, st = ln.rstrip('\n').split('\t')
            cut[t] = (pre, [int(x) for x in st.split()])
    out = []
    for text in CASE[key]:
        pre, st = cut[text]
        R = rows(text)
        nums = [int(r['n'].rstrip('′')) for r in R]
        assert nums == list(range(1, len(R) + 1)) and st[0] == 1, text
        for a, b in zip(st, st[1:] + [len(R) + 1]):
            u = R[a - 1:b - 1]
            lab = u[0]['n'] if len(u) == 1 else f'{u[0]["n"]}–{u[-1]["n"]}'
            out.append((f'{pre}.{lab}' if key == 'GS' else lab, u))
    return out


def etcsl_lines(rel, versions=None):
    """ETCSL's lines, the lettered variant line of HSA C (`A.` after 30) as `C30a`, without the stretches of OUT."""
    out, seg = [], ''
    for ln in open(os.path.join(SRC, rel), encoding='utf-8'):
        m = re.match(r'^## Segment (\w+)', ln)
        if m:
            seg = m.group(1)
        m = re.match(r'^(\d+|[A-E])\. (.*?)\s*$', ln)
        if m:
            out.append((seg + m.group(1) if m.group(1).isdigit() else out[-1][0] + 'a', m.group(2)))
    key = next(k for k, t in TEXTS.items() if t.get('etcsl') == rel)
    labs = [x[0] for x in out]
    drop = {x for a, b in OUT[key] for x in labs[labs.index(a):labs.index(b) + 1]}
    return [x for x in out if x[0] not in drop]


ct.etcsl_lines = etcsl_lines
_source, _cache = ct.source, {}


def source(key):
    if key not in CASE:
        return _source(key)
    if key not in _cache:
        # `*` cannot stand in a source line (the parser reads *…* as a note); none of these bases has one
        _cache[key] = [(lab, ' / '.join(r['text'] for r in u),
                        ' '.join(f'{r["text"]} {r["cdli"]} {r["lem"]}' for r in u).replace('ŋ', 'ĝ').replace('Ŋ', 'Ĝ'))
                       for lab, u in units(key)]
    return _cache[key]


ct.source = source

# ---- the gates: the inherited ones, the Cylinders', and this run's (renderings.md §11.5)
tt = _load(os.path.join(HERE, 'temple_tools.py'), 'temple_tools')
RESERVED_L = {
    B + P + r'(ברית|בריתו|כרת ברית)' + E: [],                        # *inim ka … keš₂* (U1 318) "tied the word to the mouth"
    B + P + r'(יתום|יתומים|היתום)' + E: [r'nu-siki'],
    B + P + r'(אלמנה|אלמנות)' + E: [r'nu-mu-(un-)?su|nu-ma-kuš|na-ma-kuš|na-ma-su'],
    B + P + r'(איפה|נשך|תרבית|מרבית|שמיטה|יובל)' + E: [],            # the Torah's economy (Deut 15, 25; Lev 25)
    B + P + r'(שופר|ששר|חומס|חמס)' + E: [],
    B + P + r'(גאולה|גואל|פורענות|גזירה)' + E: [],
}
_MORE = {   # a word of these texts that licenses an inherited gate: (a string of the gate's pattern, the licence)
    '(שוב|שבה': r'gi₄', 'עוון|עוונ': r'nam-dag', '|עוון|עוונות': r'nam-dag', '|שיכור|': r'\bkas\b|kaš|BIxNIG₂|BI×GAR|ḫu[nĝ]',
    'עזב|עוזב': r'tak₄|TAG₄', '(יסוד|יסודות': r'suḫuš|suḫ₅', '(תמר|תמרים': r'gešimmar|nimbar', '|קונן|מקוננ': r'gala|er₂|um-ma',
    '(לקח|לקחה': r'de₆|tum₃|tum₂|\bDU\b|-DU', '(בוכה|': r'er₂|sa-šuš-gal', '(נבלה|ענה': r'mu-na-še₂₁|mu-na-ab-tag', '(הלל|הללו': r'gal-di', '|סלה': r'sal-la|ĝir₃-lam', '(מקדש|': r'sanga|saĝĝa', 'עבד|עבוד': r'\bsaĝ|⸢saĝ', '(פרת|': r'\bab₂', '(דוד|': r'aĝ₂', 'פדיון|פדה': r'pad₃-da', 'מלאכה|מלאכת': r'kin-ti|kiĝ₂-ti', '(אהב|': r'an-na-aĝ₂', '(ה?תנכר|': r'lu₂-kur', 'מצבה|מצבות': r'na-ru₂', '(גן|גנה': r'kiri₆',
    '(שד|שדי': r'gal₅', 'עפר': r'SAḪAR|IŠ\.|sahar',
}


def _widen(d):
    return {k: v + [lic for s, lic in _MORE.items() if s in k] for k, v in d.items()}


for _k in KEYS:
    nw.RESERVED_KEY[_k] = _widen(dict(tt.RESERVED) | nw.RESERVED_KEY['INC'] | RESERVED_L)
    nw.TRAPS_KEY[_k] = dict(nw.TRAPS_KEY['INC']) | tt.TRAPS
_ALL = _widen(nw.RESERVED)
nw.RESERVED.clear()
nw.RESERVED.update(_ALL)
for f in list(nw.FORMULAS):
    if f[0] == 'INC' and f[1:] in [x[1:] for x in ct.FORMULAS_C]:
        nw.FORMULAS += [(k,) + f[1:] for k in KEYS]

# fixed strings, read from renderings.md §11.3 (rows `| F.. | keys | source regex | Hebrew regex | what |`)
for _ln in open(os.path.join(HERE, 'renderings.md'), encoding='utf-8'):
    _c = [x.strip() for x in re.split(r'(?<!\\)\|', _ln)]
    if re.match(r'^F\d+$', _c[1] if len(_c) > 5 else ''):
        nw.FORMULAS += [(k, _c[3].strip('`').replace('\\|', '|'), _c[4].strip('`').replace('\\|', '|'), _c[1] + ' ' + _c[5])
                        for k in (KEYS if _c[2] == 'all' else _c[2].split())]


# ---- the checks of the case lines
def entries(key):
    return nw.parse_annotated([p for p in mt.paths(key) if os.path.exists(p)], [])


def segments(key):
    """(problems, notes, [(label, n, case text, Hebrew segment)])"""
    problems, notes, seen, out = [], [], {}, []
    _, ent = entries(key)
    for lab, u in units(key):
        e = ent.get(lab)
        if not e or not e['heb'] or 'טרם תורגם' in e['heb'][0]:
            continue
        seg = [x.strip() for x in nw.FN.sub('', e['heb'][0]).split(' / ')]
        if len(seg) != len(u):
            problems.append(f'{lab}: {len(u)} case lines, {len(seg)} Hebrew segments')
            continue
        for r, h in zip(u, seg):
            if not h:
                problems.append(f'{lab}: empty segment (case {r["n"]})')
            out.append((lab, r['n'], r['text'], h))
            hh = re.sub(r'[\[\]"“”⟨⟩?*.,;:!–()]', '', nw.strip(h)).strip()
            seen.setdefault(re.sub(r'[\[\]⸢⸣?!]', '', r['text']), {}).setdefault(re.sub(r'\s+', ' ', hh), []).append(f'{lab}({r["n"]})')
    for t, d in seen.items():
        if len(d) > 1:
            notes.append(f'one case line, {len(d)} renderings: `{t}`: ' + '; '.join(f'{h} {v[:3]}{"…" if len(v) > 3 else ""}' for h, v in d.items()))
    return problems, notes, out


# bare words that the reviewers heard as other words (thither, quickly, whether, the morning, lost, asleep); vocalized they pass
MISHEARD = re.compile(r'(?<![א-ת])(לשם קרא|מהר מ[ָ]?ג|מהר מ[ֶ]?לוח|האם|הבוקר|איבד|ישנה|אשר שמו אוצר|מלכו)(?![ְ-ׇא-ת])')
_verify = ct.verify


def verify(key, strict=False):
    ok = _verify(key, strict)
    for lab, e in entries(key)[1].items():
        for m in MISHEARD.finditer((e['heb'] or [''])[0]):
            ok = False
            print(f'  - {lab}: heard as another word, vocalize: {m.group()}')
    if key in CASE:
        p, n, _ = segments(key)
        for x in p:
            print('  - ' + x)
        for x in n:
            print('  · ' + x)
        ok = ok and not p
    return ok


ct.verify = verify


def cases(key, pat):
    rx = re.compile(pat)
    for lab, n, t, h in segments(key)[2]:
        if rx.search(t):
            print(f'{lab} ({n}) `{t}` > {h}')


# ---- the translator's data
def data(key, out):
    os.makedirs(out, exist_ok=True)
    s, e = [], []
    if key in CASE:
        for lab, u in units(key):
            s.append(f'### {lab}   [{u[0]["ref"]} – {u[-1]["ref"]}]')
            e.append(f'### {lab}')
            for r in u:
                s.append(f'{r["n"]} {r["text"]}' + (f'    ‹CDLI: {r["cdli"]}›' if r['cdli'] and r['cdli'] != 'CDLI only' else ''))
                s.append('      ' + (r['lem'].replace('ŋ', 'ĝ').replace('Ŋ', 'Ĝ') or '(no ORACC line)'))
                e.append(f'{r["n"]} {r["en"]}')
    else:
        L = ct.etcsl_lines(TEXTS[key]['etcsl'])
        ol = cb.oracc(os.path.join(SRC, 'ORACC', f'epsd2-literary--{TEXTS[key]["q"]}--{TEXTS[key]["slug"]}',
                                   f'{TEXTS[key]["q"]}--lemmatised-morph.md'))
        al = cb.align([cb.fold(nw.clean_tr(t)) for _, t in L], [cb.fold(x[1]) for x in ol])
        el = mt.etcsl_aligned(key, L)
        for i, (lab, t) in enumerate(L):
            o = [ol[j] for j in al.get(i, [])]
            s.append(f'### {lab}\n{t}\n      ETCSL: {el[i]}')
            s += ['      ORACC: ' + cb.oracc_text(' '.join(y[1] for y in o)), '      ' + ' '.join(y[2] for y in o).replace('ŋ', 'ĝ').replace('Ŋ', 'Ĝ')] if o else []
        e = [ln.rstrip() for ln in open(os.path.join(SRC, TEXTS[key]['etr']), encoding='utf-8')]
    for name, x in (('source', s), ('english', e)):
        open(os.path.join(out, f'{key}--{name}.txt'), 'w', encoding='utf-8').write('\n'.join(x) + '\n')
    print(f'{key}: {len(ct.source(key))} entries -> {out}')


# ---- what is left out
def damage():
    """The rule. An inscription is taken when at least 14 case lines survive, at least 75 % of its words stand on the
    artifact, and it is unbroken; one in pieces (breaks of unknown length) when at least 90 % of the words of its pieces
    can be read. A hymn: Round 12's rule (tools/sux_companions.py): out goes a stretch of five or more lines that begins and
    ends unreadable (< 60 % of the words), under a third of it readable, never two readable lines in a row."""
    taken = {t for v in CASE.values() for t in v}
    for f in sorted(os.listdir(cb.C)):
        if not f.endswith('.atf'):
            continue
        R, gaps, bad, n, _, _ = cb.table(os.path.join(cb.C, f))
        br = sum(1 for g in gaps if 0 < g[0] < len(R))
        share = 1 - bad / max(n, 1)
        ok = len(R) >= 14 and share >= (.9 if br else .75)
        assert ok == (f[9:-4] in taken), f
        print(f'{"in " if ok else "OUT"} {f[9:-4]}: {len(R)} case lines, {100 * share:.1f}% of the words on the artifact, {br} breaks')
    print('hymns: left out', OUT)


def selftest():
    bad = 0

    def t(ok, what):
        nonlocal bad
        if not ok:
            bad += 1
            print('FAIL', what)
    def gate(key, heb, lic):
        p = []
        nw.check_reserved('t', ct.gate_view(heb), lic, p, key)
        return not p
    t(gate('U1', 'את היתום לבעל הכוח לא ימסור', 'nu-siki lu₂ a₂-tuku'), 'orphan licensed')
    t(not gate('U1', 'כרת ברית עם נינגירסו', 'inim-bi ka e-da-keš₂'), 'covenant reserved')
    t(gate('U5', 'העוון ההוא על צווארה תישא', 'nam-dag-bi gu₂-na'), 'nam-dag')
    t(not gate('NSA', 'הנביא אמר', 'niĝir'), 'prophet reserved')
    t(gate('U1', 'חמישה כדי שכר לו', 'kas-ni 7 dug'), 'kas')
    t(gate('EN', 'את המצבה עקר', 'na-ru₂-a-bi i₃-pad'), 'stele')
    t(MISHEARD.search('לשם קרא לו') and MISHEARD.search('האם ננשה') and not MISHEARD.search('לְשֵׁם קרא לו, הָאֵם, מַלְכּוֹ'), 'misheard words')
    for k in CASE:
        t(all(x[1] for x in ct.source(k)) and len({x[0] for x in ct.source(k)}) == len(ct.source(k)), f'{k} units')
        t(sum(len(u) for _, u in units(k)) == sum(len(rows(x)) for x in CASE[k]), f'{k} covers every case line')
        t(max(len(u) for _, u in units(k)) <= 10, f'{k}: a unit is too long')
        t(not any(' / ' in r['text'] for _, u in units(k) for r in u), f'{k}: the separator inside a case')
    for k in CASE:   # the two editions' readings of a line must be readings of the same line (Statues D, E, F, N, O were not)
        for x in CASE[k]:
            far = [r['n'] for r in rows(x) if r['cdli'] not in ('', 'CDLI only')
                   and cb.difflib.SequenceMatcher(None, cb.fold(r['text']), cb.fold(r['cdli']), autojunk=False).ratio() < .3]
            t(len(far) <= 4, f'{x}: misaligned lines {far}')
    t(len(ct.source('NSA')) == 251 and len(ct.source('HSA')) == 200, 'hymn lines')
    print('selftest:', 'OK' if not bad else f'{bad} failures')
    return not bad


def main():
    a = sys.argv[1:]
    if a and a[0] == 'data' and len(a) > 2:
        return [data(k, a[2]) for k in (KEYS if a[1] == 'all' else [a[1]])]
    if a and a[0] == 'cases' and len(a) > 2:
        return cases(a[1], a[2])
    if a and a[0] == 'damage':
        return damage()
    if a and a[0] == 'selftest':
        sys.exit(0 if selftest() else 1)
    if not a:
        sys.exit(__doc__)
    mt.main()


if __name__ == '__main__':
    main()
