"""The bases of three ritual texts (Round 14 run 5, 2026-12-25): Bīt mēseri, Marduk's Address to the Demons, the akītu ritual.

  BM  Bīt mēseri. eBL's edition (Mag/4/1) was withdrawn between 2026-11-02 and 2026-12-25, so this is OUR composite, made by hand from
      the single tablets that eBL still shows: 3-בית-מסרי/composite.tsv (label, text, witnesses, line of the series). Its rules:
      1. a line's wording is the best preserved tablet's; a word it lost is taken from another tablet of the same line;
      2. a word is bracketed only when no named tablet keeps at least a third of its signs; what stands in [ ] is the restoration
         of eBL's transliterations (they follow D. Schwemer's unpublished edition), `[...]` a loss nobody fills;
      3. bilingual lines are one entry, `Sumerian ‖ Akkadian`;
      4. a text is taken when at least half of its lines are readable (hymn_tools.readable: 60 % of the words, and two); `measure`.
  AK  the akītu ritual: SEAL's pages of the four tablets joined in Thureau-Dangin's order and with his continuous line numbers (1921,
      pp. 127–146), which the literature quotes; where two tablets have a line, each word from the one that keeps it (AK_JOIN).
  MA  Marduk's Address: eBL L/3/3, by hymn_tools.ebl_base.

Usage (python3 -I -B, from any directory):
  rites_base.py fetch            the tablets (eBL), the pages (SEAL) and the OCR of Thureau-Dangin into sources/ (what is missing)
  rites_base.py build            the three base.tsv files, and witnesses.txt for BM
  rites_base.py check            every unbracketed word of the BM composite stands on a named tablet; every reference exists
  rites_base.py measure          readable lines per text (BM) and what the rule leaves out of AK
"""
import collections
import difflib
import html
import json
import os
import re
import sys
import unicodedata
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, '..', 'sources'))
FRAG = os.path.join(SRC, 'eBL-fragmentarium', 'Bit-meseri')
SEAL = os.path.join(SRC, 'SEAL', 'Akitu-Ritual')
RACC = os.path.join(SRC, 'Thureau-Dangin-1921--Rituels-accadiens', 'rituelsaccadiens00thuruoft_djvu.txt')
COMP = os.path.join(HERE, '3-בית-מסרי', 'composite.tsv')
NODES = {'D15': '38079', 'D114': '37964', 'D109': '37757', 'MNB': '39359'}


def composite():
    """[(text, label, words, [(tablet, line)], series line)]"""
    out, text = [], None
    for ln in open(COMP, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if re.match(r'# BM\d+$', ln):
            text = ln[2:]
        elif ln and not ln.startswith('#'):
            f = ln.split('\t') + ['', '', '']
            out.append((text, f[0], f[1], [tuple(w.split(' ', 1)) for w in f[2].split('; ') if w], f[3]))
    return out


def get(url, path):
    if os.path.exists(path):
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    r = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'})
    data = urllib.request.urlopen(r, timeout=60).read()
    open(path, 'wb').write(data)
    print(path)


def fetch():
    tabs = sorted({t for *_, w, _ in composite() for t, _ in w})
    jobs = [('https://www.ebl.lmu.de/api/fragments/' + urllib.parse.quote(t.replace('_', ',')), os.path.join(FRAG, t + '.json')) for t in tabs]
    jobs += [(f'https://seal.huji.ac.il/node/{n}', os.path.join(SEAL, f'node-{n}.html')) for n in NODES.values()]
    jobs.append(('https://archive.org/download/rituelsaccadiens00thuruoft/rituelsaccadiens00thuruoft_djvu.txt', RACC))
    with ThreadPoolExecutor(4) as x:
        list(x.map(lambda j: get(*j), jobs))


# ---- the tablets of Bīt mēseri
ROM = {1: 'i', 2: 'ii', 3: 'iii', 4: 'iv'}
_TAB = {}


def tablet(t):
    """{label: [(transliteration, tokens)]}: `i5'` with columns, `r5'` on a reverse without columns; the bare number too."""
    if t in _TAB:
        return _TAB[t]
    d = json.load(open(os.path.join(FRAG, t + '.json'), encoding='utf-8'))
    out, side, col = collections.defaultdict(list), '', ''
    for l in d['text']['lines']:
        typ = l['type']
        if typ == 'SurfaceAtLine':
            side, col = ('r' if 'REVERSE' in json.dumps(l).upper() else ''), ''
        elif typ == 'ColumnAtLine':
            m = re.search(r'\d+', l['content'][0]['value'])
            col = ROM[int(m.group(0))]
        elif typ == 'TextLine':
            lab = l['prefix'].rstrip('.')
            toks = [x for x in l['content']]
            s = re.sub(r'\s+', ' ', ' '.join(x['value'] for x in toks)).strip()
            for k in {(col or side) + lab, lab}:
                out[k].append((s, toks))
    _TAB[t] = out
    return out


def fold(w):
    w = re.sub(r'\{[^}]*\}', lambda m: m.group(0) if len(re.sub(r'\{[^}]*\}', '', w)) < 2 else '', w)
    w = unicodedata.normalize('NFC', w).lower().translate(str.maketrans('₀₁₂₃₄₅₆₇₈₉ₓĝḫ', '0123456789xgh'))
    return re.sub(r'[^a-zšṣṭʾ0-9⅔]', '', re.sub(r'[#?!*°\\<>⟨⟩⸢⸣+]|@v', '', w)).replace('aš2', 'aš').replace('aš3', 'aš')


def words(s):
    """[(word, preserved?)] – preserved: at least a third of its signs outside [ ]."""
    out, depth = [], 0
    for w in s.split():
        ins = outs = 0
        for c in re.split(r'([\[\]\-. ])', w):
            if c == '[':
                depth = 1
            elif c == ']':
                depth = 0
            elif re.search(r'[A-Za-zšṣṭḫŠṢṬḪĝĜʾ0-9⅔]', c):
                ins, outs = (ins + 1, outs) if depth else (ins, outs + 1)
        if ins + outs:
            out.append((w, 2 * outs >= ins and outs > 0))
    return out


def check():
    bad = 0
    for text, lab, s, wit, _ in composite():
        have = []
        for t, l in wit:
            rows = tablet(t).get(l)
            if not rows:
                print(f'{text}.{lab}: no line {t} {l}')
                bad += 1
                continue
            for r, _ in rows:
                have += [fold(w) for w, ok in words(r) if ok]
        if not wit:
            continue
        for w, ok in words(re.sub(r'⟨[^⟩]*⟩', ' ', s).replace('‖', ' ')):
            f = fold(w)
            if not ok or not f or f in have or f in ''.join(have):
                continue
            m = difflib.get_close_matches(f, have, 1, 0.72)
            if not m:
                bad += 1
                print(f'{text}.{lab}: "{w}" is unbracketed and on no named tablet; nearest {difflib.get_close_matches(f, have, 1, 0.3)}')
    print(f'check: {bad} problem(s)')
    return not bad


def lemmas():
    """form (folded) -> commonest lemma of eBL's lemmatized tablets: the reading aid where a tablet has no lemmas."""
    c = collections.defaultdict(collections.Counter)
    for t in {t for *_, w, _ in composite() for t, _ in w}:
        for k, rows in tablet(t).items():
            for _, toks in rows:
                for x in toks:
                    for lem in x.get('uniqueLemma') or []:
                        c[fold(x['value'])][lem] += 1
    return {f: v.most_common(1)[0][0] for f, v in c.items() if f}


def build_bm():
    lem = lemmas()
    d = os.path.join(FRAG, 'base')
    by, wits = collections.defaultdict(list), []
    for text, lab, s, wit, ser in composite():
        L = '; '.join(f'{w} = {lem[fold(w)]} ""' for w, _ in words(s.replace('‖', ' ')) if fold(w) in lem)
        eng = []
        wits.append(f'## {text}.{lab}' + (f'  (line {ser} of the series)' if ser else '') + f'\n{s}')
        for t, l in wit:
            for r, _ in tablet(t).get(l, []):
                wits.append(f'  {t.replace("_", ",")} {l}: {r}')
        by[text].append('\t'.join([lab, s, L, '']))
    for text, rows in by.items():
        os.makedirs(os.path.join(d, text), exist_ok=True)
        open(os.path.join(d, text, 'base.tsv'), 'w', encoding='utf-8').write('\n'.join(rows) + '\n')
    open(os.path.join(FRAG, 'witnesses.txt'), 'w', encoding='utf-8').write('\n'.join(wits) + '\n')
    print(f'BM: {len(by)} texts, {sum(map(len, by.values()))} lines')


# ---- the akītu ritual
def seal_field(node):
    """{label: line} of a SEAL page whose text stands in one long field (`i 5`, `v 3'`), and {label: [(lemma, gloss)]}."""
    s = open(os.path.join(SEAL, f'node-{node}.html'), encoding='utf-8').read()
    sm = _seal2md()
    a = s.index('field--name-field-text ')
    body = re.sub(r'\s+', ' ', s[a:s.index('field--name-field-translation', a)]).split('</div>', 1)[1]
    out = {}
    for ln in sm.block_text(body).splitlines():
        ln = unicodedata.normalize('NFC', ln)
        m = re.match(r"^((?:[ivx]+ )?\d+'?)(?: |$)(.*)$", ln)
        if m:
            t = m.group(2).replace('. . .', '...').replace('…', '...').replace('_', '').replace('⌈', '').replace('⌉', '')
            t = re.sub(r'\{\(interlinear\)\}|\{\(erasure\)\}|<div.*', '', t)
            t = t.replace('<', '⟨').replace('>', '⟩').replace('⟨⟨', '⟪').replace('⟩⟩', '⟫')
            out[m.group(1)] = re.sub(r'\s+', ' ', t).strip()
    voc = collections.defaultdict(list)
    tab = re.search(r'<table class="table views-table views-view-table cols-4">.*?</table>', s, re.S)
    for ln in sm.block_text(re.sub(r'\s+', ' ', tab.group(0))).splitlines() if tab else []:
        f = [x.strip() for x in ln.split('|')]
        if len(f) < 4 or not f[3]:
            continue
        col = ''
        for x in f[3].split(','):
            x = re.sub(r'\(x\d+\)|[\[\]]', '', x).strip()
            m = re.match(r"^(?:([ivx]+) )?(\d+'?)$", x)
            if m:
                col = m.group(1) or col
                voc[f'{col} {m.group(2)}'].append((f[0], f[1]))
    return out, voc


def _seal2md():
    import importlib.util
    sp = importlib.util.spec_from_file_location('seal2md', os.path.join(HERE, '..', 'tools', 'seal2md.py'))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


# RAcc's number = the tablet's line (Thureau-Dangin 1921, 127–129); col, first line, last line, number of the first
AK_ORDER = [('D15', 'i', 1, 40, 1), ('D15', 'ii', 5, 39, 45), ('D15', 'v', 1, 34, 154), ('D15', 'vi', 1, 27, 190), ('D15', 'vi', 28, 29, 1001),
            ('D114', 'i', 1, 18, 217), ("D109", 'i', 1, 30, 235), ('MNB', 'ii', 7, 42, 265), ('MNB', 'iii', 1, 43, 301),
            ('MNB', 'iv', 1, 41, 344), ('MNB', 'v', 1, 30, 385), ('MNB', 'v', 31, 31, 415), ('MNB', 'v', 32, 40, 417), ('MNB', 'v', 41, 41, 426),
            ('MNB', 'v', 42, 42, 428), ('D114', 'v', 1, 7, 434), ('D109', 'vi', 1, 31, 441), ('D114', 'vi', 1, 7, 473)]
RELABEL = {'415': '415-416', '426': '426-427', '1001': '216a', '1002': '216b', **{str(472 + i): f'c{i}' for i in range(1, 8)}}   # colophons: 216a-b, c1-c7
AK_JOIN = {   # number: the line joined from its two tablets (each word from the one that keeps it)
    '262': 'šá ardi({lú}ìr) qābû(e-u) damqāt(sig₅) šumi(mu)-ku qí-bi-i damqāti(sig₅)-šú',
    '263': 'ana šarri(lugal) pa-liḫ-ḫi-ku šīmta(nam)-šú šīm(nam)',
    '264': 'ana mārī({lú}dumu.meš) bābili(e{ki}) ṣāb({lú}érin) ki-din-nu šu-ruk-šú-nu-ti balāṭu(tin)',
    '265': 'ina pān(igi) šar(lugal) ilāni(diĝir.diĝir) marduk({d}amar.utu) ṣa-bat a-bu-su-nu',
    '266': 'liq-bu-ú ta-nit-⟨ta⟩-ku lu-šar-bu-u bēlūt(umun-ut)-ku',
    '267': 'lid-bu-bu-ú qur-di-ku li-šá-pu-u zik-ri-ku',
    '268': 'ana ardi({lú}ìr) qa-bu-u damqāti(sig₅)-ku reše(tuku-e) rēmu(arḫuš)',
    '269': 'ina pu-uš-qa u dan-nát ṣa-bat qātī(šu{ii})-šú',
    '270': 'ina murṣi(gig) u ta-ni-ḫu šu-ruk-šú balāṭu(tin)',
    '271': 'lit-tal-lak ginâ(gì-a) ina ḫi-da-a-tú u ri-šat',
    '272': 'lid-bu-ub qur-di-ku ana nišī(un{meš}) kal kalâma(dù.dù.a)',
    '273': 'ana kisalmāḫi(kisal.maḫ) uṣṣī(è)-ma pāni(igi)-šú ana ištāni(im.2) išakkan(gar-an)-ma',
    '274': 'ikû({múl}aš.iku) é-sag-íl tam-šil šamê(an) u erṣeti(ki)',
    '275': 'šalūšīšu(3-šú) ana é-sag-íl i-kar-rab',
    '276': 'dalāti({giš}ig{meš}) ipette(bad-te) ērib({lú}ku₄) bītāti(é.meš) gab-bi',
    '277': 'irrubū(ku₄.meš)-ma parṣī(me)-šú-nu kīma(gim) šá ginâ(gì-a) ippušū(dù.meš)',
    '278': 'kalû({lú}gala.meš) u nārū({lú}nar.meš) ki.min',
    '283': 'ana bēl({d}en) i-na-áš-šu-u pānu(igi) šá agê(aga) šá anim({d}60)',
    '284': 'u šubtu(ki.tuš) šá {d}en-líl ku-ut-tu-mu-u',
    '285': 'DIŠ ina nisanni({iti}bár) ūm(ud) 5.kam 2 bēr(danna) mūši(ge₆) šešgallu({lú}šeš.gal)',
    '286': 'itebbī(zi)-ma [mê(a.meš) nārī(íd)] idiqlati({íd}idigna) puratti({íd}buranun) irammuk(i-tu₅)',
    '287': '[ana pān(igi) bēl({d}en) irrub(ku₄)-ma] gadalû({túg}gada.lal) ina pān(igi) bēl({d}en) u bēlti({d}gašan)-iá i-de-⟨ek⟩-ku',
    '289': 'umun-ĝu₁₀ e-ne umun-ĝu₁₀ e-nu-nu',
    '290': 'umun-ĝu₁₀ ni [...] umun-ĝu₁₀ nu-mu-na', '291': 'umun-ĝu₁₀ ma [...] umun-ĝu₁₀ bára kur-kur',
    '292': 'umun-ĝu₁₀ x [...] umun-ĝu₁₀ giš-en-na', '293': 'umun-ĝu₁₀ nu [za?-pa?]-áĝ umun-ĝu₁₀ nu-gíd-en',
    '294': 'umun-ĝu₁₀ x [...] umun-ĝu₁₀ a-a-al-ni', '295': 'umun-ĝu₁₀ [...] umun-ĝu₁₀ nu kéšda{da}',
    '296': 'umun-ĝu₁₀ [...] umun-ĝu₁₀ tuš é-u₄-ul', '297': 'umun-ĝu₁₀ [...] umun-ĝu₁₀ nu dib-dib',
    '298': 'umun-ĝu₁₀ [...] umun-ĝu₁₀ zé-èĝ', '299': 'umun-ĝu₁₀ [...] umun-ĝu₁₀ bára tuš-a',
    '300': 'umun-ĝu₁₀ [...] umun-ĝu₁₀ umun-ĝu₁₀ e-ne',
}
# Left out by the rule of hymn_tools.omitted(): stretches of five and more lines that are almost wholly lost (`measure`); but the
# frame of a day (its first lines, the opening of the gates) stays, since the other days have it word for word, and the last words of
# a prayer that is gone (day 3, 160-183) go with it.
FRAME = {'40', '157', '158', '159', '184', '185', '186', '187'}
LOST = {'160', '174', '175'}


def ak_lines():
    """[(number, tablet and line, text, lemmas)]"""
    page = {k: seal_field(n) for k, n in NODES.items()}
    out = []
    for tab, col, a, b, first in AK_ORDER:
        rows, voc = page[tab]
        if (tab, col) == ('D114', 'i'):      # the upper edge of the 23rd tablet
            out.append(('216c', 'D114 upper edge', 'ina a-mat bēl({d}en) u bēlti({d}gašan)-iá liš-lim', [('amatum', 'word'), ('Bēl', 'DN'), ('bēltum', 'lady'), ('šalāmum', 'to be whole, succeed')]))
        for n in range(a, b + 1):
            key = next((k for k in (f"{col} {n}", f"{col} {n}'") if k in rows), None)
            if key is None:
                if tab == 'D114' and col == 'vi':
                    continue
                raise SystemExit(f'no line {tab} {col} {n}')
            num = str(first + n - a)
            num = RELABEL.get(num, num)
            v = voc.get(key) or voc.get(key.rstrip("'")) or []
            out.append((num, f'{tab} {key}', AK_JOIN.get(num, rows[key]), v))
    return out


def ak_readable(s):
    s = s.split('‖')[-1]
    ws = words(s)
    lost = s.count('...') + len(re.findall(r'\bx\b', s))
    ok = sum(o for w, o in ws if not re.fullmatch(r'[x\[\]().?]+', w))
    return ok >= 2 and ok >= 0.6 * (len(ws) + lost)


def ak_omitted(rows):
    r, out, i = [ak_readable(x[2]) for x in rows], set(), 0
    while i < len(r):
        end = None
        if not r[i]:
            for j in range(i, len(r)):
                if j > i and r[j] and r[j - 1]:
                    break
                if not r[j] and j - i >= 4 and sum(r[i:j + 1]) < (j - i + 1) / 3:
                    end = j
        if end is not None:
            out |= set(range(i, end + 1))
        i = (end if end is not None else i) + 1
    return {i for i, x in enumerate(rows) if (i in out or x[0] in LOST) and x[0] not in FRAME}


def build_ak():
    rows = ak_lines()
    gone = ak_omitted(rows)
    keep = [r for i, r in enumerate(rows) if i not in gone]
    assert len({r[0] for r in rows}) == len(rows)
    os.makedirs(os.path.join(SEAL, 'base'), exist_ok=True)
    with open(os.path.join(SEAL, 'base', 'base.tsv'), 'w', encoding='utf-8') as f:
        for num, ref, t, v in keep:
            f.write('\t'.join([num, t, '; '.join(f'{x} = {x} "{html.unescape(g)}"' for x, g in v), ref]) + '\n')
    print(f'AK: {len(rows)} lines, {len(gone)} left out ({", ".join(rows[i][0] for i in sorted(gone))}), base {len(keep)}')


def measure():
    c = collections.defaultdict(list)
    for text, lab, s, _, _ in composite():
        c[text].append((lab, ak_readable(s)))
    for t, r in c.items():
        n = sum(o for _, o in r)
        print(f'{t}: {n} of {len(r)} lines readable ({round(100 * n / len(r))} %)' + ('' if 2 * n >= len(r) else '  – BELOW THE RULE') + ': not ' + ' '.join(l for l, o in r if not o))
    rows = ak_lines()
    gone = ak_omitted(rows)
    print(f'AK: {sum(ak_readable(x[2]) for x in rows)} of {len(rows)} readable; kept though broken: ' + ' '.join(x[0] for i, x in enumerate(rows) if i not in gone and not ak_readable(x[2])))


if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else ''
    if c == 'fetch':
        fetch()
    elif c == 'build':
        build_bm()
        build_ak()
    elif c == 'check':
        sys.exit(0 if check() else 1)
    elif c == 'measure':
        measure()
    else:
        sys.exit(__doc__)
