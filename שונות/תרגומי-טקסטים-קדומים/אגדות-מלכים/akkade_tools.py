"""The royal inscriptions of the kings of Akkade (Round 13 run 4, 2026-12-25): projects 15 and 16 of the legends-of-kings corpus.

  15-כתובות-סרגון-ובניו       SR   Sargon (S…), Rimuš (R…), Maništušu (M…)
  16-כתובות-נרם-סין-ובנו      NS   Narām-Sîn (N…), Šar-kali-šarrī (K…)
Built on kings_tools.py (its parser, verify, build, gates RESERVED_R8, traps), with the bases of akkade_base.py (CDLI's composites
of RIME 2, checked against the tablets). A text is the king's letter and RIME's number: `N10` = RIME 2.1.4.10, the Bassetki statue.

An entry is a sense unit of several case lines (units--akkade.tsv): its label is `<text>.<first case>–<last>`; its backticked line
holds the cases joined by ` / `, and its `>` line has exactly as many segments joined by ` / `, in the same order.
`S11.x38…` are cases of the Sumerian version that the Akkadian lacks (tag `{שומרית}` before the Hebrew).

Usage (python3 -I -B, from any directory):
  verify SR|NS|all [--strict]   kings_tools' checks + the segment count + words heard as other words + the formulas of
                                renderings.md §17.3; reports a case line written alike and rendered differently
  build SR|NS|all               translation.rtl.md, then verify
  skel SR|NS                    the skeletons (never over a drafted file)
  data <dir>                    per text: <T>--source.txt (cases, the tablets' own readings, the Sumerian version; no English),
                                <T>--copies.txt (the inscriptions this one stands for), and english/<T>--english.txt
  cases '<regex>' [text]        the case lines whose transliteration matches, with their Hebrew
  count                         every fixed formula: how often its source stands in the texts, how often its Hebrew
  lexmap | damage | selftest | grep '<Hebrew regex>'
"""
import importlib.util
import os
import re
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, '..', 'sources'))


def _load(path, name):
    sp = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


kt = _load(os.path.join(HERE, 'kings_tools.py'), 'kings_tools')
ab = _load(os.path.join(HERE, 'akkade_base.py'), 'akkade_base')
B, E, P = kt.B, kt.E, kt.P
BASE = os.path.join(ab.C, 'base')
P15, P16 = '15-כתובות-סרגון-ובניו', '16-כתובות-נרם-סין-ובנו'
FILES = {'SR': [('S', 'S2 S3 S6 S8 S9 S11 S16'), ('R', 'R2 R4 R5 R6 R8 R9 R18'), ('M', 'M1 M6')],
         'NS': [('N1', 'N6 N2 N3 N5'), ('N2', 'N9 N10 N13 N23 N25 N26'), ('K', 'K2 K4 K5 K6')]}
DIR = {'SR': P15, 'NS': P16}
KEYS = ['SR', 'NS']
TEXTS = [t for k in KEYS for _, ts in FILES[k] for t in ts.split()]


def rows(text):
    L = [ln.rstrip('\n').split('\t') for ln in open(os.path.join(BASE, text + '.tsv'), encoding='utf-8')]
    return [dict(zip(L[0], x)) for x in L[1:]]


def num(n):
    return int(re.match(r'\d+', n)[0])


CUT = {}
for _ln in open(os.path.join(HERE, 'units--akkade.tsv'), encoding='utf-8'):
    if not _ln.startswith('#'):
        _t, _s = _ln.rstrip('\n').split('\t')
        CUT[_t] = [int(x) for x in _s.split()]


def units(text):
    """[(label, [row …])] of a text, the Sumerian-only cases of S11 at their place before the colophon."""
    out = []
    for t, pre in ((text, ''), (text + 'x', 'x')):
        if t not in CUT:
            continue
        R = rows(t)
        pos = {num(r['n']): i for i, r in enumerate(R)}
        st = [pos[x] for x in CUT[t]]
        for a, b in zip(st, st[1:] + [len(R)]):
            u = R[a:b]
            x, y = re.sub(r'-\d+', '', u[0]['n']), re.sub(r'\d+-', '', u[-1]['n'])
            out.append((f'{text}.{pre}{x}' + ('' if len(u) == 1 else f'–{y}'), u))
    return out


UNITS = {k: [u for _, ts in FILES[k] for t in ts.split() for u in units(t)] for k in KEYS}
for _k in KEYS:
    kt.PROJECTS[_k] = dict(dir=DIR[_k], annotated=[f'annotated-{f}.rtl.md' for f, _ in FILES[_k]], base='tsv', texts=[])
    kt._CACHE[('tsv', _k)] = ([lab for lab, _ in UNITS[_k]],
                              {lab: dict(label=lab, T=' / '.join(r['text'] for r in u), lem='', trn='', text=lab.split('.')[0], full=lab)
                               for lab, u in UNITS[_k]})


# ---- the gates (renderings.md §17.5): the inherited ones, licensed by the ATF, by the Sumerian version and by the פירוק's lemmas
RESERVED_A = {
    B + P + r'(כבש|כבשו|כובש|כיבוש|נכבש|נכבשה)' + E: [],                      # "conquer" would hide *nêru* `קטל`
    B + P + r'(נחלה|נחלת|נחלתו|נחל|הנחיל)' + E: [],
    B + P + r'(גלות|הגלה|הוגלו|גולה|הגלות)' + E: [],                          # *ana karāšim iškun*: no exile
    B + P + r'(צדק|צדיק|צדקה|צדיקים)' + E: [], B + P + r'(חסד|חסדו|חסדי)' + E: [],
    B + P + r'(נגיד|נגידים|שופט|שופטים|נביא|נביאים)' + E: [],
    B + r'ו?(בחר|בחרו|בחרה|נבחר|יבחר)' + E: [],
    B + P + r'(תפילה|תפילתו|התפלל|מתפלל)' + E: [],
    B + P + r'(סוגר|סוגרים)' + E: [r'SI-GAR|si-gar'],                          # [cognate] Ezek 19:9
    B + P + r'(תבנית|תבניתו|תבניתי)' + E: [r'tam₂-si'],                        # *tamšīlu*
    B + P + r'(שלל|שללו|השלל)' + E: [r'NAM-RA'],                               # *šallatu* [cognate]
    B + P + r'(ירד|מרד|מרדו|מורד|מרדה)' + E: [r'nabalk|i-kir|i-ta₂-kir|warād|mar₂-da'],
}
_LIC = {   # a string of an inherited gate's pattern: what licenses it here
    '(צלם|': r'DUL₃|ALAM|alan', '(זרע|': r'NUMUN|numun', 'מלאכה': r'si-ip-ri₂|si-pi₂-ir', '(מחה|': r'pi-ši₂|pi₅-šix|pašāṭ',
    '(נהר|': r'I₇|i₇', 'שוב': r'gi₄|i-ni\b|târ', '(לוח|': r'DUB', '(גבור|': r'KAL|GURUŠ|qarrād|qurād|eṭl', 'עבד': r'ARAD₂|kin\b',
    '(טוב|': r'damq|ṭāb', '(השליך|': r'nadû|id-di', 'קרא': r'še₂₁|sa₄|nabû', '(תועבה|': r'ikkib', '(גבול|': r'pāṭ|bala-ri',
    '(משיח|': r'PA₄-ŠEŠ|pašīš|gudu₄', '(סוף|': r'—', '(כבד|': r'DUGUD|kabt', '(צלם': r'DUL₃|ALAM|alan', 'ברך|': r'ik-ru-ub|karāb|šu₁₂',
    '(אבר|': r'—', 'עולם': r'—', '(נשבע': r'u[₂₃]-ma|tamû|it-ma₂', '(שבועה': r'māmīt|tamû', '(גן|': r'ma₂-gan|kiri₆',
    '(עליון|': r'a-li₂|igi-nim|an-ta', '(בור|': r'bu₂-ra-at', '(לבנה|': r'SIG₄|libn', '(היכל': r'E₂-GAL', '(נכרי|': r'na-ka₃?-r|nakr|LU₂-lam', '(ראם|': r'AM\b|rīm', '(גורל|': r'šīmt|NAM-TAR',
}
_G = {k: v + [lic for s, lic in _LIC.items() if s in k and lic != '—'] for k, v in kt.RESERVED_R8.items()}
for _k in KEYS:
    kt.RESERVED[_k] = _G | RESERVED_A

_TRAP = {'שמש': r'\{d\}utu', 'אשתר': r'\{d\}inanna', 'מגן': r'ma₂-gan', 'כותה': r'gu₂-du₈-a', 'אור': r'uri[₂₅]?\{ki\}', 'סין': r'suen',
         'אנו': r'\bAN\b|an-nim|(^| )an( |$)', 'בשר': r'ba-sa-ar', 'מלוחה': r'me-luḫ', 'נרם': r'na-ra-am-\{d\}', 'מרי': r'ma-ri₂'}
for _t, _rx in _TRAP.items():
    kt.TRAPS[_t] = (kt.TRAPS[_t][0], kt.TRAPS[_t][1] + '|' + _rx)
kt.TRAPS.update({'אומה': ('Umma (אוּמָּה; "nation")', r'ummax|umma\{ki\}|UMMA\{ki\}'), 'כיש': ('Kiš (כִּישׁ)', r'kiš\{ki\}|kiš-'),
                 'אבלה': ('Ebla (אֶבְּלָה)', r'eb-la\{ki\}'), 'אלו': ('"his god" (אֵלוֹ; "these")', r'il-su|i₃-li₂?-su|i₃-li₂-su'),
                 'אלים': ('"gods" (אֵלִים, or with the article)', r'\bMAŠ₂\b'), 'ננה': ('Nanna (נַנָּה)', r'\{d\}nanna'),
                 'אלת': ('the mace (אַלַּת; "goddess of")', r'ŠITA₂')})

FORM = []        # renderings.md §17.3, rows `| F.. | source regex | Hebrew regex | what |`
for _ln in open(os.path.join(HERE, 'renderings.md'), encoding='utf-8'):
    _c = [x.strip() for x in re.split(r'(?<!\\)\|', _ln)]
    if len(_c) > 5 and re.match(r'^FA\d+$', _c[1]):
        FORM.append((_c[1], _c[2].strip('`').replace('\\|', '|'), _c[3].strip('`').replace('\\|', '|'), _c[4]))
for _k in KEYS:
    kt.FORMULAS[_k] = [(s, h, f'{n} {w}') for n, s, h, w in FORM]

# bare words that readers of the last rounds heard as other words; vocalized they pass
MISHEARD = re.compile(r'(?<![א-ת])(האם|הבוקר|איבד|אשר שמו אוצר|מלכו|לשם קרא|מהר מ[ָ]?ג|יסחו|באלת|אותם את|ינסחו|נסח|צלמי|צלם|גברים / הפיל|קשר|בנשקי|ממוני|בורות|בתגרת|עירם|כונן|בטין|אסורים|בסוגר)(?![ְ-ׇא-ת])')


def paths(key):
    return [os.path.join(HERE, DIR[key], a) for a in kt.PROJECTS[key]['annotated']]


def bullets(key):
    """{label: the text of the פירוק and שומרית bullets}"""
    out, lab = {}, None
    for p in paths(key):
        for ln in open(p, encoding='utf-8') if os.path.exists(p) else []:
            m = re.match(r'^### (\S+)\s*$', ln)
            if m:
                lab = m[1]
            elif lab and ln.startswith(('- **פירוק:**', '- **שומרית:**')):
                out[lab] = out.get(lab, '') + ' ' + ln.strip()
    return out


_licence = kt.licence


def licence(key):
    if key not in KEYS:
        return _licence(key)
    b = bullets(key)
    return {lab: ' '.join(r['text'] for r in u) + ' || ' + re.sub(r'[\[\]]', '', ' '.join(r['text'] for r in u)) + ' || ' + b.get(lab, '')
            for lab, u in UNITS[key]}


kt.licence = licence


def entries(key):
    return kt.parse_annotated([p for p in paths(key) if os.path.exists(p)], [])[1]


def segments(key):
    """(problems, notes, [(label, n, case, Hebrew segment)])"""
    problems, notes, out, seen, ent = [], [], [], {}, entries(key)
    for lab, u in UNITS[key]:
        e = ent.get(lab)
        if not e or not e['heb'] or 'טרם תורגם' in e['heb'][0]:
            continue
        seg = [x.strip() for x in re.sub(r'^\{[^}]*\}\s*', '', kt.FN.sub('', e['heb'][0])).split(' / ')]
        if len(seg) != len(u):
            problems.append(f'{lab}: {len(u)} case lines, {len(seg)} Hebrew segments')
            continue
        for r, h in zip(u, seg):
            if not re.search(r'[א-ת0-9…]', h):
                problems.append(f'{lab}: empty segment (case {r["n"]})')
            out.append((lab, r['n'], r['text'], h))
            hh = re.sub(r'\s+', ' ', re.sub(r'[\[\]"“”⟨⟩?*.,;:!–()]', '', kt.strip(h))).strip()
            seen.setdefault(re.sub(r'[\[\]?!]', '', r['text']), {}).setdefault(hh, []).append(f'{lab}({r["n"]})')
        if any('x' in lab.split('.')[1][:1] for _ in [0]) and not e['heb'][0].startswith('{שומרית}'):
            problems.append(f'{lab}: a Sumerian-only unit opens with {{שומרית}}')
    for t, d in seen.items():
        if len(d) > 1:
            notes.append(f'one case line, {len(d)} renderings: `{t}`: ' + '; '.join(f'{h} {v[:3]}{"…" if len(v) > 3 else ""}' for h, v in d.items()))
    return problems, notes, out


def verify(key, strict=False):
    ok = kt.verify(key, strict)
    p, notes, _ = segments(key)
    for lab, e in entries(key).items():
        for m in MISHEARD.finditer((e['heb'] or [''])[0]):
            p.append(f'{lab}: heard as another word, vocalize or change: {m.group()}')
    for x in p:
        print('  - ' + x)
    for x in notes:
        print('  · ' + x)
    print(f'{key}: case lines ' + ('OK' if not p else f'{len(p)} problem(s)'))
    return ok and not p


def skel(key):
    for f, ts in FILES[key]:
        path = os.path.join(HERE, DIR[key], f'annotated-{f}.rtl.md')
        if os.path.exists(path):
            sys.exit(f'{path} exists')
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as o:
            o.write(f'# {f} – תרגום מוער\n\n---\n')
            for t in ts.split():
                o.write(f'\n<!-- כותרת־נוסח: {t} -->\n')
                for lab, u in units(t):
                    o.write(f'\n### {lab}\n`{" / ".join(r["text"] for r in u)}`\n> טרם תורגם\n')
        print(path)


# ---- the translator's data
REPR = {'S2': ['S1', 'S7'], 'R2': ['R1', 'R3'], 'R6': ['R7', 'R11', 'R13', 'R14', 'R15', 'R16'], 'K5': ['N28'], 'K2': ['K1']}
SUM = {'S2': 'S1x', 'S11': 'S11x', 'R18': 'R18x', 'K4': 'K4x'}
ORC = {'S1x': 'Q000834', 'S11x': 'Q001403', 'R18x': 'Q000842', 'K4x': 'Q001431', 'S16': 'Q000835'}
COL = {'S2': 'Q001397', 'S3': 'Q001398', 'S6': 'Q001399', 'S8': 'Q001401', 'S9': 'Q001402', 'S11': 'Q001404', 'R2': 'Q001414',
       'R4': 'Q001416', 'R5': 'Q001417', 'R6': 'Q001418', 'R8': 'Q001419', 'R9': 'Q001420'}


def _oracc(q):
    p = os.path.join(SRC, 'ORACC', 'epsd2-royal--Akkade-inscriptions', q + '.md')
    return ab.cb.oracc(p) if os.path.exists(p) else []


def data(out):
    os.makedirs(os.path.join(out, 'english'), exist_ok=True)
    fold = ab.cb.fold
    for t in TEXTS:
        s, e, c = [], [], []
        for lab, u in units(t):
            h = f'### {lab}' + (f'   ‹{u[0]["sect"]}›' if u[0]['sect'] else '') + ('   (a break before this)' if u[0]['brk'] else '')
            s.append(h)
            e.append(f'### {lab}')
            for r in u:
                s.append(f'{r["n"]}  {r["text"]}' + (f'      ‹{r["ref"]}: {r["wit"]}›' if r['wit'] else '' if r['ref'] else '      ‹on no copy CDLI gives›'))
                e.append(f'{r["n"]} {r["en"]}')
        for x in [SUM.get(t), t if t in ORC else None]:
            if x:
                R, O = rows(x), _oracc(ORC[x])
                al = ab.cb.align([fold(r['text']) for r in R], [fold(o[1]) for o in O]) if O else {}
                s.append(f'\n===== the Sumerian version ({x})' if x != t else '\n===== ePSD2 on these Sumerian lines')
                for i, r in enumerate(R):
                    s.append(f'{r["n"]}  {r["text"]}' + (f'   ‹{r["sect"]}›' if r['sect'] and 'version' not in r['sect'] else ''))
                    s += ['      ' + O[j][2] for j in al.get(i, [])]
        if t in COL:
            s.append('\n===== ePSD2 on the Sumerian colophons')
            s += [f'{o[0].strip()}  {o[1]}\n      {o[2]}' for o in _oracc(COL[t])]
        for x in REPR.get(t, []):
            R, mine = rows(x), {fold(r['text']) for r in rows(t)}
            c.append(f'===== {x} (`+` = this case line does not stand in {t})')
            c += [f'{"+" if fold(r["text"]) not in mine else " "} {r["n"]}  {r["text"]}' + (f'   ‹{r["sect"]}›' if r['sect'] else '') for r in R]
            e.append(f'===== {x}')
            e += [f'{r["n"]} {r["en"]}' for r in R]
        for name, x, d in (('source', s, out), ('copies', c, out), ('english', e, os.path.join(out, 'english'))):
            if x:
                open(os.path.join(d, f'{t}--{name}.txt'), 'w', encoding='utf-8').write('\n'.join(x) + '\n')
    print(sum(len(u) for u in UNITS.values()), 'entries ->', out)


def cases(pat, text=None):
    rx = re.compile(pat)
    for k in KEYS:
        for lab, n, t, h in segments(k)[2]:
            if rx.search(t) and (not text or lab.split('.')[0] == text):
                print(f'{lab} ({n}) `{t}` > {h}')


def count():
    """The formulas of renderings §17.3 over all drafted entries: source found, Hebrew kept, and the deviant entries."""
    for n, s, h, w in FORM:
        tot, dev = 0, []
        for k in KEYS:
            ent = entries(k)
            for lab, u in UNITS[k]:
                e = ent.get(lab)
                if e and e['heb'] and 'טרם תורגם' not in e['heb'][0] and re.search(s, kt.norm_tr(' / '.join(r['text'] for r in u))):
                    tot += 1
                    if not re.search(h, re.sub(r'[\[\]⟨⟩"\'“”?*]', '', kt.strip(kt.FN.sub('', e['heb'][0])))):
                        dev.append(lab)
        print(f'{n} {w}: {tot} entries' + (f'; deviant: {dev}' if dev else ''))


def lexmap():
    by, rev = defaultdict(Counter), defaultdict(Counter)
    for k in KEYS:
        for t in bullets(k).values():
            for m in re.finditer(r'– \*?([^*;"“(]+?)\*?[ ,;(][^;"“]*?[("“]+([א-ת][^"”)]*)["”)]', t):
                a, b = m[1].strip(), re.sub(r'\s+', ' ', kt.strip(m[2])).strip()
                by[a][b] += 1
                rev[b][a] += 1
    for name, d in (('lemma -> Hebrew', by), ('Hebrew -> lemmas', rev)):
        print('=====', name)
        for a in sorted(d):
            if len(d[a]) > 1:
                print(f'{a}: ' + '; '.join(f'{b} ×{n}' for b, n in d[a].most_common()))


def damage():
    """The rule. The king's own inscription (RIME's numbers below 1000: the thousands are doubtful pieces and the dedications of his
    servants), of 12 case lines or more; at least 5/6 of its words on the monument or a copy (in a bilingual: in either version), or,
    when it is broken inside, 9/10 and a piece of 20 case lines; and less than 2/3 of its own case lines (without the common curse) the
    same as a longer one that is taken. N30 passes, and is left out for its substance: a list of conquered towns, two cases to a town."""
    T = ab.all_tables()
    M = {k: m for k, m in ab.measure(T).items() if m['n'] >= 12 and num(k[1:]) < 1000}
    ok = {k for k, m in M.items() if m['kept'] >= (.9 - 1e-9 if m['breaks'] else 5 / 6) and (not m['breaks'] or m['piece'] >= 20)}
    take = set()
    for k in sorted(ok, key=lambda x: -sum(len(ab.cb.fold(r[4])) for r in T[x][0])):
        like = max((s for s, j in M[k]['like'] if j in take), default=0)
        if like < 2 / 3 and k != 'N30':
            take.add(k)
    assert take == set(TEXTS), (take - set(TEXTS), set(TEXTS) - take)
    for k in sorted(M, key=lambda x: ('SRMNK'.index(x[0]), num(x[1:]))):
        m = M[k]
        lk = next(((s, j) for s, j in m['like'] if j in take), (0, '–'))
        why = 'IN ' if k in take else f'like {lk[1]}' if k in ok and lk[0] >= 2 / 3 else 'a list of towns' if k == 'N30' else 'damage'
        print(f"{k}: {why} | {m['n']} case lines, {100 * m['kept']:.1f} % kept, {m['breaks']} breaks inside, longest piece {m['piece']}, {100 * lk[0]:.0f} % in {lk[1]}")
    print(sum(len(u) for t in TEXTS for _, u in units(t)), 'case lines in', sum(len(u) for u in UNITS.values()), 'entries')


def selftest():
    bad = 0

    def t(ok, what):
        nonlocal bad
        if not ok:
            bad += 1
            print('FAIL', what)

    def gate(heb, lic):
        p = []
        kt.check_reserved('SR', 't', heb, lic, p)
        return not p
    for x in TEXTS:
        U = units(x)
        t(sum(len(u) for l, u in U if '.x' not in l) == len(rows(x)), f'{x}: every case line is in one unit')
        t(max(len(u) for _, u in U) <= 10, f'{x}: a unit is too long')
        t(not any(' / ' in r['text'] or not r['text'] for _, u in U for r in u), f'{x}: a case without text, or with the separator')
        # the composite says a word is written: some copy must have the case (a reading without a copy is marked in the data)
        far = [r['n'] for r in rows(x) if r['wit'] and ab.cb.difflib.SequenceMatcher(None, ab.cb.fold(r['text']), ab.cb.fold(r['wit'])).ratio() < .3]
        t(len(far) <= 3, f'{x}: misaligned {far}')
        n = [num(r['n']) for r in rows(x)]
        t(n == sorted(set(n)), f'{x}: the case numbers run')
    t(any(r['n'] == '74-75' for r in rows('R6')), 'a line numbered 74-75 (dropped by a stricter pattern)')
    labs = [l for k in KEYS for l, _ in UNITS[k]]
    t(len(labs) == len(set(labs)), 'labels are unique')
    t(gate('ואת / זרעו / ילקטו', 'u₃ / ŠE-NUMUN-su / li-il-qu₃-ta₂'), 'seed')
    t(gate('את צלמו / בנה', 'DUL₃-su / ib-ni-ma') and not gate('את צלמו / בנה', 'šum-su / ib-ni'), 'image only for DUL₃')
    t(gate('בסוגר', 'in SI-GAR-im') and not gate('את הארץ כבש', 'KALAM SAG-GEŠ-RA'), 'neck-stock; conquer')
    t(not gate('כרת ברית', 'u₂-ma₂'), 'covenant')
    t(len(FORM) >= 10, 'formulas read from the renderings')
    for _, s, h, _ in FORM:
        re.compile(s), re.compile(h)
    print('selftest:', 'OK' if not bad else f'{bad} failures')
    return not bad


def main():
    a = sys.argv[1:]
    ks = KEYS if len(a) < 2 or a[1] == 'all' else [a[1]]
    if not a:
        sys.exit(__doc__)
    if a[0] == 'verify':
        sys.exit(0 if all([verify(k, '--strict' in a) for k in ks]) else 1)
    elif a[0] == 'build':
        sys.exit(0 if all([kt.build(k) and verify(k, True) for k in ks]) else 1)
    elif a[0] == 'skel':
        skel(a[1])
    elif a[0] == 'data':
        data(a[1])
    elif a[0] == 'cases':
        cases(a[1], a[2] if len(a) > 2 else None)
    elif a[0] == 'grep':
        for k in KEYS:
            kt.grep(k, a[1])
    elif a[0] == 'selftest':
        sys.exit(0 if selftest() else 1)
    elif a[0] in ('count', 'lexmap', 'damage'):
        {'count': count, 'lexmap': lexmap, 'damage': damage}[a[0]]()
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
