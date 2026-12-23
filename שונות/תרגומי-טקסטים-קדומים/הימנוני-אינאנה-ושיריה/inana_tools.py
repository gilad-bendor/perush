"""Inana's hymns and songs (Round 11 run 2, 2026-12-22): the corpus `הימנוני-אינאנה-ושיריה/`.

ETCSL composites (base, rank 1); ORACC does not answer from the cloud, so the gates are licensed by the transliteration +
ETCSL's own TEI lemmas, exactly as ../מיתוסים-שומריים/myth_tools.py does (imported and re-pointed at this folder).
  1-אנחדואנה:               INC  Inana C (in-nin šag₄ gur₄-ra)  4.07.3;  TH  the Temple Hymns  4.80.1
  2-אידין-דגן-א:            IDA  Iddin-Dagan A                  2.5.3.1
  3-שירי-דומוזי-ואינאנה:    DIA … DID1  Dumuzid-Inana A–J, O, P, R, T, W, Y, Z, B1, C1, D1 (4.08.01–30; P without its
                            unplaced segment D; R's three versions: 1 …, B.1 …, C.1 …);  ENK  Dumuzid and Enkimdu
                            (4.08.33);  BAL  a balbale to Inana (4.08.a).  Left out as too short or too broken: L, M, V,
                            E1, F1 (`damage`; corpus.md).

Gates of this corpus: RESERVED_I (renderings.md §4): the Song of Songs (after קולות-היום-יום), the queen of heaven, Cain
and Abel, the Zion psalms.

Usage (python3 -I -B, from any directory): as myth_tools.py –
  inana_tools.py verify KEY|all [--strict] | build [1|2|3] | lines KEY FROM TO | tr KEY FROM TO | skel KEY
  inana_tools.py rel KEY FROM TO [--min R] | grep all|KEY '<Hebrew regex>' | lexmap [KEY…] | selftest
  inana_tools.py src '<Sumerian regex>' [N]   how the whole folder rendered a Sumerian word: up to N (12) lines spread over
        the corpora, whole word (hyphens and spaces are word borders).
  inana_tools.py damage                       the share of readable lines of every candidate text (the selection rule).
"""
import glob
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
_spec = importlib.util.spec_from_file_location('myth_tools', os.path.join(ROOT, 'מיתוסים-שומריים', 'myth_tools.py'))
mt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mt)
ct, nw, B, E, P = mt.ct, mt.nw, mt.B, mt.E, mt.P

P1, P2, P3 = '1-אנחדואנה', '2-אידין-דגן-א', '3-שירי-דומוזי-ואינאנה'
TEXTS = {
    'INC': dict(d=P1, name='Inana C', no='4.07.3', slug='Inana-C'),
    'TH': dict(d=P1, name='The Temple Hymns', no='4.80.1', slug='Temple-Hymns'),
    'IDA': dict(d=P2, name='Iddin-Dagan A', no='2.5.3.1', slug='Iddin-Dagan-A'),
}
SONGS = dict(zip('A B C D E F G H I J O P R T W Y Z B1 C1 D1'.split(),
                 '01 02 03 04 05 06 07 08 09 10 15 16 18 20 23 25 26 28 29 30'.split()))
for _l, _n in SONGS.items():
    TEXTS['DI' + _l] = dict(d=P3, name=f'Dumuzid-Inana {_l}', no=f'4.08.{_n}', slug=f'Dumuzid-Inana-{_l}')
TEXTS['DIR']['versions'] = [('Version A', ''), ('Version B', 'B.'), ('Version C', 'C.')]
TEXTS['DIP']['skip'] = 'D'   # ETCSL: "Unplaceable; possibly part of another composition" (13 line-beginnings)
TEXTS['ENK'] = dict(d=P3, name='Dumuzid and Enkimdu', no='4.08.33', slug='Dumuzid-and-Enkimdu')
TEXTS['BAL'] = dict(d=P3, name='A balbale to Inana', no='4.08.a', slug='Balbale-to-Inana')
KEYS = list(TEXTS)
ORDER = {d: [k for k in KEYS if TEXTS[k]['d'] == d] for d in (P1, P2, P3)}
for _k, _t in TEXTS.items():
    _b = f'ETCSL/{_t["no"]}--{_t["slug"]}'
    _t.update(p=os.path.relpath(os.path.join(HERE, _t['d']), ct.HERE), etcsl=f'{_b}/transliteration.md',
              etr=f'{_b}/translation.md', cxml=f'{_b}/c.{_t["no"]}.xml')
    ct.TEXTS[_k] = _t
# re-point myth_tools at this corpus: its build / skel / tr / grep read these globals
mt.HERE, mt.TEXTS, mt.KEYS, mt.ORDER, mt.TOOL = HERE, TEXTS, KEYS, ORDER, 'inana_tools.py'
mt.P1, mt.P2, mt.P3 = P1, P2, P3

_etcsl_lines = ct.etcsl_lines


def etcsl_lines(rel, versions=None):
    out = _etcsl_lines(rel, versions)
    skip = next((t['skip'] for t in TEXTS.values() if t['etcsl'] == rel and 'skip' in t), None)
    return [x for x in out if not (skip and x[0].startswith(skip))]


ct.etcsl_lines = etcsl_lines
# a rubric of transliterated genre and god names (`בַּלְבַּלֶה של אִינַנָּה הוא.`) is not a vocalized draft
ct.VOC_EXEMPT = lambda heb: len(re.findall(r'[א-ת]+', nw.strip(heb))) <= 6

_gate_view = ct.gate_view


def gate_view(heb):
    """the inherited view, and `מֶסְלַם` (Meslam, TH 462–463) is not מ + `סלם` "ladder"."""
    return re.sub(r'(?<![א-ת])(ו?[בלה]?)מסלם(?![א-ת])', r'\1מסלאם', _gate_view(heb).replace('מֶסְלַם', 'מסלם'))


ct.gate_view = gate_view

_AG = r'ki(-ig|-ga|-ig-ga)?[- ]aĝ₂|ki-ig aĝ₂|aĝ₂\[to (measure|love)'
RESERVED_I = {
    # the Song of Songs' own words: never, or gated to their Sumerian counterpart (קולות-היום-יום/renderings.md §3.1, §5)
    B + P + r'(דוד|דודי|דודה|דודו|דודך|דודים|דודיך|דודייך|דודיו)' + E: [],
    B + P + r'(שושנה|שושנים|חבצלת|לבנון|מור|לבונה|נרד|כרכם|קנמון|צוף|רעיה|רעייה|רעיתי|רעייתי|רעייתו|כרם|כרמי|כרמים)' + E: [],
    B + P + r'(יפה|יפתי|יפים|יפות|יפיך|יפייך|יופי|יפהפה|יפהפייה)' + E: [],
    B + P + r'(ערש|ערשנו|מנעול|צחק|צחקה|צחוק|מצחק)' + E: [],
    B + P + r'(תפוח|תפוחים)' + E: [r'ḫašḫur'],
    B + P + r'(תמר|תמרים|דקל|דקלים)' + E: [r'zu₂-lum|nim-mar|nimbar|NIMBAR'],
    B + P + r'(יונה|יונתי|יונים)' + E: [r'tum₁₂|(^|[\s-])tu(-|\s|\{)'],
    B + P + r'(אהב|אהבה|אהבתי|אהבת|אהבתו|אוהב|אוהבת|אהוב|אהובי|אהובה|אהובתי|אהובו|אוהבים|אהובך|אהוביה|אהבתה)' + E: [_AG],
    B + P + r'(חיבק|חיבקה|חיבקני|מחבק|מחבקת|נחבק|נתחבק|יחבק|תחבק|חיבוק|חבוקים|התחבק)' + E: [r'gu₂.*la₂|gu₂-la₂'],
    B + P + r'(משכב|משכבי|משכבה|משכבו|משכבך|משכבם)' + E: [r'ki-nu₂|ki nu₂|nu₂'],
    B + P + r'(שיר|שירים|שירי|שירו|שירה|שירתי|שירו)' + E: [r'šir₃|sir₃'],
    # Inana in the evening sky and Jer 7:18, 44:17–19; the New Year; Ezek 23
    r'מלכת השמי?ים|ראש[ ־]השנה|כוונים': [],
    B + P + r'(זונה|זונות|זנות|זימה|זמה|נאף|נואף|נואפת|ניאוף)' + E: [],
    # the shepherd and the farmer (Gen 4:2–5)
    B + P + r'(קין|הבל)' + E: [],
    B + P + r'(מנחה|מנחתו|מנחות)' + E: [r'sa₂-dug₄'],
    # the Zion psalms (48, 84, 87, 122, 132)
    B + P + r'(ציון|משכן|משכנות|משכנך|משכנותיך|הדום)' + E: [],
}
TRAPS_I = {
    'לבניך': ('*šeg₁₂* (לְבֵנֶיךָ; unvocalized "to your sons")', r'šeg₁₂'),
    'לבני': ('*šeg₁₂* (write הלבנים של; unvocalized "to the sons of")', r'šeg₁₂'),
    'הקרב': ('*te* (הַקְרֵב; unvocalized "the battle")', r'(?:^|-|\s)te(?:-|\s|$)'),
    'הרים': ('*kur* (הָרִים; unvocalized "lifted")', r'(?:^|\s)kur-kur'),
    'נישאת': ('*il₂* / *u₁₈-ru* (נִשֵּׂאת; unvocalized "marries")', r'il₂|u₁₈-ru'),
    'עמה': ('*uĝ₃-bi* (עַמָּהּ; unvocalized "with her")', r'uĝ₃-bi'),
    'עריה': ('*uru₂-bi* (עָרֶיהָ)', r'uru₂?-bi'),
    'בשבילך': ('*in-di₃* "path" (בִּשְׁבִילֵךְ; unvocalized "for your sake")', r'in-di'),
    'גבירות': ('*nam-nin* (גְּבִירוּת; unvocalized "ladies")', r'nam-nin'),
    'מזה': ('*su₃* / *sud* "sprinkle" (מַזֶּה; unvocalized "from this")', r'su₃|sud'),
    'בחן': ('*ḫi-li* (בְּחֵן; unvocalized "tested")', r'ḫi-li'),
    'מצאת': ('*e₃-ta* (מִצֵּאת; unvocalized "you found")', r'e₃'),
    'שמנו': ('*i₃-ni* (שַׁמְנוֹ; unvocalized "they grew fat")', r'i₃'),
    'מושבה': ('*ki-tuš* (מוֹשָׁבָהּ; unvocalized "a colony")', r'ki-|tuš|dur₂'),
    'שרא': ('Šara (שַׁרָא)', r'šara₂?'),
    'באו': ('Bau (בָּאוּ; unvocalized "they came")', r'\{d\}ba-u₂|ba-u₂\['),
    'אשמח': ('Eš-maḫ (אֵשְׁמַח; unvocalized "I shall rejoice")', r'eš₃-maḫ'),
    'דר': ('Dēr (דֵּר)', r'BAD₃\.AN'),
    'כותה': ('Gudua = Kutha (כּוּתָה)', r'gu₂-du₈-a'),
    'שובה': ('the *šuba* stone (שׁוּבָּה; unvocalized "return!")', r'šuba'),
    'השובה': ('the *šuba* stone (הַשּׁוּבָּה)', r'šuba'),
    'רע': ('*gu₅-li* (רֵעַ; unvocalized "evil")', r'gu₅-li|guli\['),
    'רעי': ('*gu₅-li* (רֵעִי)', r'gu₅-li|guli\['),
    'רעו': ('*gu₅-li* (רֵעוֹ)', r'gu₅-li|guli\['),
    'כלה': ('*e₂-gi₄-a* (כַּלָּה; unvocalized "finished")', r'gi₄-a'),
    'אלי': ('*diĝir* "my god" (אֵלִי; unvocalized "to me")', r'diĝir-(ĝu₁₀|ĝa₂)'),
    'אלך': ('*diĝir-zu* (אֵלְךָ; unvocalized "I shall go")', r'diĝir-z'),
    'שמים': ('*ĝar* (שָׂמִים; unvocalized "heaven")', r'^(?!.*(?:^|\s)an(?:-|\s|$)).*ĝa₂-ĝa₂'),
    'מס': ('the *meš₃* tree (מֵס; unvocalized "tax")', r'meš₃'),
}
# *mussa* "son-in-law, brother-in-law" = `חתן` (the proverbs); the plain word, never around the gate
for _k in list(nw.RESERVED):
    if '(חתן|חתני' in _k:
        nw.RESERVED[_k] = nw.RESERVED[_k] + [r'mussa']
    if _k == B + P + r'בור' + E:   # *kislaḫ* "fallow ground" = `אדמת־בור` (DIP B22)
        nw.RESERVED[_k] = nw.RESERVED[_k] + [r'kislaḫ']
    if _k == r'קטרת|קטורת':   # *na-izi* (Lugalbanda; IDA 147, 196)
        nw.RESERVED[_k] = nw.RESERVED[_k] + [r'na-izi']
    if '(בוכה|' in _k:   # `מבוכה` (*ga-ba-ra-ḫum*, INC 22) is not מ + `בוכה`
        nw.RESERVED[_k] = nw.RESERVED[_k] + [r'ga-ba-ra-ḫum']
    if '(לקח|' in _k:   # *šu … te / tiĝ₄ / teĝ₃* = *šu … ti* (INC 171)
        nw.RESERVED[_k] = nw.RESERVED[_k] + [r'šu (tiĝ₄|teĝ₃|te)']

# *(u₃-)sumun₂* "wild cow" = `פרת־הבר` (IDA 20) is not the Euphrates;
# *bappir* "beer-bread" = `לחם־השכר` (DIB 8) is not drunkenness
_RM = {k: v + [r'bappir'] if '|שיכור|' in k else v + [r'u₃-sumun₂|sumun₂|immal₂'] if '(פרת|' in k else v for k, v in mt.RESERVED_M.items()}
for _k in KEYS:
    nw.RESERVED_KEY[_k] = dict(mt._RC) | _RM | RESERVED_I
    nw.TRAPS_KEY[_k] = dict(ct.TRAPS_C) | mt.TRAPS_M | TRAPS_I

# *si … sa₂* split by its prefix chain (DIJ 16 *si ba-ni-in-sa₂*), as myth_tools does for its own keys
for _k in KEYS:
    for _g in [g for g in nw.RESERVED_KEY[_k] if '(ישר|' in g]:
        nw.RESERVED_KEY[_k][_g] = nw.RESERVED_KEY[_k][_g] + [r'\bsi ⸢?\S*sa₂|sa₂\[to equal']

# fixed strings (renderings.md §3): (keys, source regex on the cleaned transliteration, Hebrew regex on the stripped line, what)
FORMULAS_I = [
    ('TH', r'muš₃-za e₂ (bi₂-)?⟨?(bi₂-)?(in⟩?-)?gub barag(-za)? dur₂ bi₂?-in-ĝar$',
     r'במתחמך בית הציב(ה)?, על (דוכנך|הדוכן) – מושב (שם|שמה)\.$', 'the refrain of the Temple Hymns'),
    ('TH', r'^\[?\d+\??\]? (taḫ-ḫu-um )?e₂', r'^\d+\?? שורות', "the hymn's line count and address"),
    ('INC', r'\{d\}?\[?⸢?\{?d?\}?⸢?inana⸣?\]? \[?za-a?-?(⟨)?kam', r'שלך הוא, איננה\.$', '*{d}inana za-(a-)kam* (as the Louvre hymn to Ištar)'),
    ('IDA', r'kug \{d\}inana-ra igi-ni-še₃ i₃-dib-be₂$', r'לפני איננה הטהורה, לעיניה – הם עוברים\.$', 'the procession refrain'),
    ('IDA', r'silim-ma ga-na-ab-be₂-en$', r'– "שלום!" אומר לה\.$', 'the greeting refrain'),
    ('IDA', r'an-šag₄-ta u₆ dug₃-ge-eš im-me$', r'גבירתי – מלב השמים – בהתפעלות טובה מתפעלת\.$', "the lady's gaze"),
    (' '.join(ORDER[P3]), r'^bal-bal-e \{d\}inana-kam$', r'^בלבלה של איננה הוא\.$', 'the subscription *bal-bal-e*'),
]
for keys, trx, hrx, what in list(ct.FORMULAS_C) + FORMULAS_I:
    for k in (KEYS if (keys, trx, hrx, what) in ct.FORMULAS_C else keys.split()):
        nw.FORMULAS.append((k, trx, hrx, what))


def src(pat, n=12):
    """Every annotated entry of the folder whose Sumerian has the word `pat`, spread evenly over the corpora."""
    rx = re.compile(r'(^|[\s\-{}])(' + pat + r')($|[\s\-{}])')
    hits = []
    for f in sorted(glob.glob(os.path.join(ROOT, '*', '**', 'annotated*.rtl.md'), recursive=True)):
        order, ent = nw.parse_annotated([f], [])
        for lab in order:
            e = ent[lab]
            if e['tr'] and e['heb'] and 'טרם תורגם' not in e['heb'][0]:
                t = re.sub(r'[\[\]⸢⸣?!⟨⟩]', '', e['tr'][0])
                if rx.search(t):
                    hits.append((os.path.relpath(f, ROOT), lab, t, e['heb'][0]))
    print(f'{pat}: {len(hits)} lines')
    for f, lab, t, h in hits[::max(1, len(hits) // n)][:n]:
        print(f'  {f} {lab}: `{t}`\n      > {h}')


def damage():
    """A line is readable when >= 60% of its words stand outside brackets and lacunae and at least two words remain."""
    for d in sorted(glob.glob(os.path.join(ct.SRC, 'ETCSL', '4.0[78].*')) + glob.glob(os.path.join(ct.SRC, 'ETCSL', '4.80.1*'))
                    + glob.glob(os.path.join(ct.SRC, 'ETCSL', '2.5.3.1*'))):
        n = ok = clean = 0
        for ln in open(os.path.join(d, 'transliteration.md'), encoding='utf-8'):
            m = re.match(r'^\d+[A-Za-z]*(?:-\d+)?\. (.*)', ln)
            if not m:
                continue
            t = re.sub(r'\(gloss:.*?\)|\(\*.*?\*[^)]*\)|———', '', m.group(1))
            res = len(' '.join(re.findall(r'\[([^\]]*)\]', t)).split())
            w = re.sub(r'[⸢⸣?]', '', re.sub(r'\[[^\]]*\]', '', t)).split()
            good = [x for x in w if not re.fullmatch(r'[X…\-]+', x)]
            n += 1
            ok += len(good) >= 2 and len(good) / (len(w) + res) >= .6
            clean += not re.search(r'…|X\b|\[', t)
        print(f'{os.path.basename(d):34} {n:4} lines, readable {100 * ok // n:3}%, undamaged {100 * clean // n:3}%')


def selftest():
    cases = [
        ('INC', 'את דודי אהבתי', 'ki aĝ₂-ĝu₁₀', 1),
        ('DIB', 'אחותי האהובה עליי', 'nin₉ ki aĝ₂-ĝu₁₀', 0),
        ('DIB', 'אחותי האהובה עליי', 'nin₉ aĝ₂', 1),
        ('DIB', 'גן התפוחים שלי', '{ĝiš}kiri₆ {ĝiš}ḫašḫur-a', 0),
        ('DIG', 'חתן אבינו', 'mussa ad-da-me', 0),
        ('DIP', 'ערוותי, מי יחרוש?', 'gal₄-la-ĝu₁₀ ur₁₁', 0),
        ('ENK', 'הבל והמנחה', 'udu', 2),
        ('IDA', 'במשכבה הטהור', 'ki-nu₂ kug', 0),
        ('TH', 'במקדש הנשגב', 'eš₃ maḫ', 0),
        ('TH', 'משכנך בציון', 'ki-tuš', 1),
        ('DIC', 'השיר והשושנה', 'šir₃', 1),
        ('DIC', 'חיבקני על צווארי', 'gu₂-ĝa₂-a gu₂-da ba-an-la₂', 0),
    ]
    bad = 0
    for key, heb, lic, want in cases:
        probs = []
        nw.check_reserved('t', ct.gate_view(heb), lic, probs, key)
        if len(probs) != want:
            bad += 1
            print(f'FAIL {key}: {heb} | {lic}: {len(probs)} != {want}: {probs}')
    n = len(ct.source('DIP'))
    if n != 132:
        bad += 1
        print(f'FAIL: DIP has {n} entries, not 132 (segment D skipped)')
    print('selftest: ' + ('OK' if not bad else f'{bad} failure(s)'))
    return not bad


def main():
    a = sys.argv[1:]
    if a and a[0] == 'src' and len(a) > 1:
        return src(a[1], int(a[2]) if len(a) > 2 else 12)
    if a and a[0] == 'damage':
        return damage()
    if a and a[0] == 'selftest':
        sys.exit(0 if selftest() else 1)
    if not a:
        sys.exit(__doc__)
    mt.main()


if __name__ == '__main__':
    main()
