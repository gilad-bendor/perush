"""The Sumerian myths of the gods (Round 10 run 2, 2026-12-21; Round 14 run 4, 2026-12-26): the corpus `מיתוסים-שומריים/`.

Five ETCSL composites (base, rank 1). ORACC does not answer from the cloud and its zip is not local, so the licence of
every gate is the ETCSL transliteration + ETCSL's own TEI lemmas (`lemma[label]`, the ORACC-like shape the inherited
gates read), aligned to the composite lines by content; every morphological analysis is "our analysis".
  1-מעשי-נינורתה (Ninurta's two epics):
    LUG  Lugal-e                 1.6.2   annotated-LUG.rtl.md
    ANG  Angim                   1.6.1   annotated-ANG.rtl.md
  2-אינאנה-ואנקי:
    IE   Inana and Enki          1.3.1   annotated-IE.rtl.md   (segments A–I: labels A1 …)
  3-נישואי-אנליל:
    ENL  Enlil and Ninlil        1.2.1   annotated-ENL.rtl.md
    SUD  Enlil and Sud           1.2.2   annotated-SUD.rtl.md  (Version A: A1 …, B1 …; Version B: V.1 …)
Round 14 run 4 (base: ETCSL's composite as ORACC epsd2/literary has it, with lemma AND morphology; ETCSL's site was down):
  4-אינאנה-ושוכלטודה    SKT  Inana and Šu-kale-tuda     1.3.3  Q000340
  5-מסע-ננה-לניפור      NSJ  Nanna-Suen's Journey       1.5.1  Q000349
  6-נישואי-מרטו         MTU  The Marriage of Martu      1.7.1  Q000354
  7-סיפורי-הביצה        HRT  The Heron and the Turtle   5.9.2  Q000794  (segments A, B)
                        FSH  The Home of the Fish       5.9.1  Q000793  (segments A, B, C)

Built on ../קנון-בית-הטבלה/canon_tools.py (imported: `verify`, `rel`, `lexmap`, the Psalm gates RESERVED_C, and through
it ../העולם-התחתון/netherworld_tools.py with the corpus-wide Sumerian gates, traps and formulas), as ur3_tools.py.
This corpus's own gates: RESERVED_M (renderings.md §4).

Usage (python3 -I -B, from any directory):
  myth_tools.py verify KEY|all [--strict]   entries = ETCSL's line list; backticked line = ETCSL's; gates licensed by the
        transliteration + the ETCSL lemma line; traps; formulas; translation = `>` lines.
  myth_tools.py score KEY FROM TO          what CDLI's single tablets have in these lines (Round 14's texts).
  myth_tools.py build [1|…|7]              each project's translation.rtl.md; then verify.
  myth_tools.py lines KEY FROM TO          the base lines with ETCSL's lemmas (the translator's data).
  myth_tools.py tr KEY FROM TO             ETCSL's English paragraphs for these lines (rank 3: AFTER drafting).
  myth_tools.py skel KEY                   write the skeleton annotated-KEY.rtl.md (once; never over a drafted file).
  myth_tools.py rel KEY FROM TO [--min R]  near-identical lines already translated anywhere in the folder.
  myth_tools.py grep all|KEY '<regex>'     `>` lines (niqqud stripped) of these keys.
  myth_tools.py lexmap [KEY…]              lemma ↔ Hebrew from the פירוק bullets.
  myth_tools.py selftest                   the gates on sample lines.
"""
import difflib
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
_spec = importlib.util.spec_from_file_location('canon_tools', os.path.join(ROOT, 'קנון-בית-הטבלה', 'canon_tools.py'))
ct = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ct)
nw = ct.nw
B, E, P = nw.B, nw.E, nw.P
_wspec = importlib.util.spec_from_file_location('sumerian_workbench', os.path.join(ROOT, 'tools', 'sumerian_workbench.py'))
wb = importlib.util.module_from_spec(_wspec)
_wspec.loader.exec_module(wb)

TOOL = 'myth_tools.py'   # named in the generated header; a tool that imports this one sets its own
P1, P2, P3 = '1-מעשי-נינורתה', '2-אינאנה-ואנקי', '3-נישואי-אנליל'
P4, P5, P6, P7 = '4-אינאנה-ושוכלטודה', '5-מסע-ננה-לניפור', '6-נישואי-מרטו', '7-סיפורי-הביצה'
TEXTS = {
    'LUG': dict(d=P1, name='Lugal-e', no='1.6.2', slug='Lugal-e'),
    'ANG': dict(d=P1, name='Angim', no='1.6.1', slug='Angim'),
    'IE': dict(d=P2, name='Inana and Enki', no='1.3.1', slug='Inana-and-Enki'),
    'ENL': dict(d=P3, name='Enlil and Ninlil', no='1.2.1', slug='Enlil-and-Ninlil'),
    'SUD': dict(d=P3, name='Enlil and Sud', no='1.2.2', slug='Enlil-and-Sud',
                versions=[('Version A', ''), ('Version B', 'V.')]),
    'SKT': dict(d=P4, name='Inana and Šu-kale-tuda', no='1.3.3', slug='Inana-and-Shu-kale-tuda', q='Q000340'),
    'NSJ': dict(d=P5, name="Nanna-Suen's Journey to Nibru", no='1.5.1', slug='Nanna-Suens-Journey-to-Nibru', q='Q000349'),
    'MTU': dict(d=P6, name='The Marriage of Martu', no='1.7.1', slug='Marriage-of-Martu', q='Q000354'),
    'HRT': dict(d=P7, name='The Heron and the Turtle', no='5.9.2', slug='Heron-and-the-Turtle', q='Q000794'),
    'FSH': dict(d=P7, name='The Home of the Fish', no='5.9.1', slug='Home-of-the-Fish', q='Q000793'),
}
ORDER = {P1: ['LUG', 'ANG'], P2: ['IE'], P3: ['ENL', 'SUD'], P4: ['SKT'], P5: ['NSJ'], P6: ['MTU'], P7: ['HRT', 'FSH']}
KEYS = [k for d in ORDER for k in ORDER[d]]

for _k, _t in TEXTS.items():
    _t['p'] = os.path.relpath(os.path.join(HERE, _t['d']), ct.HERE)   # canon_tools joins its own HERE with 'p'
    _t['etcsl'] = f'ETCSL/{_t["no"]}--{_t["slug"]}/transliteration.md'
    _t['etr'] = f'ETCSL/{_t["no"]}--{_t["slug"]}/translation.md'
    _t['cxml'] = f'ETCSL/{_t["no"]}--{_t["slug"]}/c.{_t["no"]}.xml'
    if 'q' in _t:
        _d = f'ORACC/epsd2-literary--{_t["q"]}--{_t["slug"]}'
        _t['etcsl'], _t['oracc'] = f'{_d}/transliteration.md', f'{_d}/{_t["q"]}--lemmatised-morph.md'
        _t['score'] = f'CDLI/Sumerian-myths-II/score-{_k}.tsv'
    ct.TEXTS[_k] = _t

# This corpus's gates (renderings.md §4). Gen 1–4 and 6–9 (the corpus-wide gates of netherworld_tools cover the creation
# words), the chaos-battle psalms (Ps 74, 89, 104; Job 26, 38), the rivers of Eden, the laws of the seized girl
# (Deut 22:23–29; Gen 34), the bride-price and the betrothal, the exile from the garden (Gen 3:23–24; 4:12–16).
RESERVED_M = {
    B + P + r'(מבול|המבול|מבולו|מבולה)' + E: [r'a-ma-ru|amaru'],
    B + P + r'(חדקל|החדקל)' + E: [r'idigna|idigna\['],
    B + P + r'(פרת|הפרת)' + E: [r'buranun|buranuna'],
    B + P + r'(רהב|לויתן|תנין|תנינים|התנין)' + E: [],
    B + P + r'(גער|גערה|גערתו|יגער|בגערתו|בגערה)' + E: [],
    B + P + r'(נבלה|ענה|ענוה|עינה|עינוה|ויענה|וענה)' + E + r'|(?<![א-ת])(ו?)(שכב עמה|ושכב עמה|שכב איתה)(?![א-ת])': [r'\bigi\b|igi-|igi\['],  # `עינה` "her eye" (LUG 720)
    B + P + r'(טמא|טמאה|טמאים|הטמא|נטמא|טומאה|טימא)' + E: [r'uzug₃?|uzug\[|u₂-zug₄'],   # ENL 59–60 spell it *u₂-zug₄* (ETCSL lemma u2-zug4 "polluter")
    # the plene `מוהר` only: unvocalized `מהר` is also "quickly" / `מיהר` (*ul₄*, LUG 90; SUD A43)
    B + P + r'(מוהר|מוהרה|מוהרו|מֹהַר)' + E: [],
    B + P + r'(אירש|ארש|ארושה|מאורשה|אורש)' + E: [r'ereš₂\{ki\}|ereš₂\[', r'\{d\}uraš|uraš\['],   # the city Ereš `אֵרֵשׁ` (SUD), the goddess Uraš `אוּרַשׁ` (IE C30; the canon's name), never the verb
    B + P + r'(גרש|גירש|גורש|יגרש|ויגרש|נגרש|גרשו|גירשו|גירשוהו|מגורש)' + E: [],
    B + P + r'(גורל|גורלו|גורלה|גורלות|גורלם|הגורל|הגורלות|גורלך)' + E: [r'(^|[\s-])nam(-|\s|$)|nam\[|nam-tar|nam tar'],
    B + P + r'(מלאך|מלאכי|מלאכים)' + E: [],
    B + P + r'(נביא|נביאים|נבואה|ניבא)' + E: [],
    B + P + r'(שכור|שיכור|שכר|השתכר|שיכרון|ישכר)' + E: [r'kaš|kaš\[|kurun|kurun₂|šu-ru-ub|nam-kaš'],
    B + P + r'(עירם|עירום|ערום|ערומה|עירומה|ערמה)' + E: [r'\bbar\b|bar-|bar\[|šu-ga-lam|ni₂-te'],
    B + P + r'ערוו(ה|ת|תי|תך|תה|תו|תם|תן|תנו)' + E: [r'gal₄-la|gal₄\[|gal₄⸣-la'],   # the plene forms, missing from the corpus-wide list
}
TRAPS_M = {
    'סוד': ('Sud (סוּד; unvocalized "secret")', r'\{d\}sud₃|sud₃'),
    'ארורו': ('Aruru (אָרוּרוּ; unvocalized ~ "cursed")', r'a-ru-ru|aruru'),
}
# `רֶחֶם` "womb" (`רחמי`, `ברחמה`) is *šag₄* / *ša₃*, not mercy: the canon's `רחמים` gate licensed by it here (ENL)
# `כְּפָרָה` "like a cow" (*ab₂*, SUD A8) is not `כַּפָּרָה`
_RC = {k: (v + [r'šag₄|ša₃'] if '(רחמים|' in k else v + [r'(^|[\s-])ab₂(-|\s|$)|ab₂\['] if '|כפרה)' in k else v) for k, v in ct.RESERVED_C.items()}
for _k in KEYS:
    nw.RESERVED_KEY[_k] = _RC | RESERVED_M
    nw.TRAPS_KEY[_k] = dict(ct.TRAPS_C) | TRAPS_M
# Round 14's five texts (renderings §8.4): the words of Gen 3:8, 4:14 (hiding), Exod 7 (the plague), Exod 12:9, 23:8,
# Deut 22 / 2 Sam 13; the Amorite stays in the notes; `אנס` never in a line (the Sumerian verb is the plain one).
KEYS14 = ['SKT', 'NSJ', 'MTU', 'HRT', 'FSH']
RESERVED_14 = {
    B + P + r'(שוחד|השוחד|שוחדו)' + E + r'|בשר נא(?![א-ת])': [],
    B + P + r'(מגפה|נגף|נוגף|ייגף)' + E: [],
    B + P + r'(אמורי|אמורים|האמורי)' + E: [],
    B + P + r'(נסתר|הסתתר|אסתתר|מסתתר|יסתתר|הסתיר|התחבא|מתחבא|נחבא|יתחבא|נחבאים|החביא)' + E: [],
    B + P + r'(אנס|אנסה|אונס|נאנסה|אנסני|אנסו)' + E: [],
    B + P + r'(קבר|קברו|קבורה|קבור|נקבר|ייקבר|קברים)' + E: [r'ki-maḫ|ki nu-tum₂|ki-mu-ra'],
    B + P + r'(עורב|עורבים)' + E: [r'uga|U₂\.NAGA'],
}
TRAPS_14 = {
    'כלכל': ('Kalkal (כַּלְכַּל; unvocalized "fed", "economics")', r'kal-kal'),
    'שרידה': ('Šerida (שֵׁרִידָה; unvocalized "a survivor")', r'še-ri₅-da'),
    'אבלה': ('Ebla (אֶבְּלָה; unvocalized "a mourner")', r'eb₂-la'),
}
# Words that the readers of Round 14 heard as other words when bare (the four review-last-reading.md files): vocalize them.
MISHEARD = {
    'הנאה': ('"the fair one" (הַנָּאָה / הַנָּאֶה; bare "pleasure")', r'sag₉|sag₁₀'),
    'העלם': ('*šul* (הָעֶלֶם; bare "he hid it")', r'\bšul\b'),
    'שפעך': ('*ḫe₂-ĝal₂* (שִׁפְעֲךָ; bare "your flu")', r'ḫe₂-ĝal₂'),
    'חלפת': ('the marsh grass (חַלְפַת; bare "suit of")', r'ZI&ZI|numun₂'),
    'הפלה': ('*pe-el-la₂* (הַ־פֵּלָּה; bare "abortion")', r'pe-el-la₂'),
    'צבר': ('*dub* (צָבַר; bare "a sabra")', r'\bdub|-dub'),
    'לבנת': ('*šeg₁₂* (לְבֵנַת; bare "white")', r'šeg₁₂'),
    'לבני': ('*šeg₁₂* (לִבְנֵי / הַלְּבֵנִים; bare "to the sons of")', r'šeg₁₂'),
    'בלבני': ('*šeg₁₂* (bare "in the white ones of")', r'šeg₁₂'),
    'התגר': ('*dam-gar₃* (הַתַּגָּר; bare "the challenge")', r'dam-gar₃'),
    'זמר': ('*nar* (זַמָּר; bare "a song")', r'(^|\s)nar(\s|-|$)'),
    'צילה': ('*ĝissu* (צִלָּהּ; bare the name Zillah)', r'ĝissu'),
    'מעצמה': ('*ni₂* (מֵעַצְמָהּ; bare "a power")', r'ni₂'),
    'מאימה': ('*ni₂* (מֵאֵימָה; bare "from her mother")', r'ni₂'),
    'קני': ('*gi* (קְנֵי; bare "the nests of")', r'(^|\s)gi(\s|-|$)'),
    'שקנה': ('*gi* (קָנֶה; bare "that he bought")', r'(^|\s)gi(\s|-|$)'),
    'המשלים': ('*šu … du₇* (bare "the proverbs")', r'du₇'),
    'הכמר': ('the *ka-mar* fish (bare "the priest")', r'ka-mar'),
    'ביצים': ('*nunuz* (בֵּיצִים; bare "marshes")', r'nunuz'),
    'סוף': ('reeds (סוּף; bare "end")', r'ĝiš-gi'),
    'שיגעה': ('*kuš₂* (שֶׁיָּגְעָה; bare "that touched")', r'kuš₂'),
}
for _k in KEYS:
    nw.TRAPS_KEY[_k] = nw.TRAPS_KEY[_k] | MISHEARD
for _k in KEYS14:
    nw.RESERVED_KEY[_k] = nw.RESERVED_KEY[_k] | RESERVED_14
    nw.TRAPS_KEY[_k] = nw.TRAPS_KEY[_k] | TRAPS_14
# the canon's formulas (doxology, *gu₃ de₂*, *inim gi₄*) apply to these keys too
for keys, trx, hrx, what in ct.FORMULAS_C:
    for k in KEYS:
        nw.FORMULAS.append((k, trx, hrx, what))

# shortcut: the inherited corpus-wide gates are licensed here by the ETCSL lemma line too; a name or plain word that
# trips one is licensed below with its reason (as ur3_tools.py), never written around.
for _k in list(nw.RESERVED):
    if '(גן|גנה' in _k:
        nw.RESERVED[_k] = nw.RESERVED[_k] + [r'kiri₆|kiri6|gana₂|mu₂-sar']
    if _k == B + P + r'בור' + E or '(בור|' in _k:
        nw.RESERVED[_k] = nw.RESERVED[_k] + [r'bur₃']
    if _k == r'עפר':   # *ḫa-šum* "ore" (`עפרות`, SUD A124)
        nw.RESERVED[_k] = nw.RESERVED[_k] + [r'ḫa-šum']
    if '(טוב|טובה|' in _k:   # Emesal *ze₂-ba* = *dug₃* (SKT 249; as in inana_tools)
        nw.RESERVED[_k] = nw.RESERVED[_k] + [r'(^|[\s-])ze₂-b']
    if 'קטרת|' in _k:   # *na-izi* "incense" (FSH A4)
        nw.RESERVED[_k] = nw.RESERVED[_k] + [r'na-izi']
    if '(חתן|חתני' in _k:   # *ušbar* "relative by marriage" = son-in-law `חתן` (SUD A68, A97; the canon's `חותן/חותנת`)
        nw.RESERVED[_k] = nw.RESERVED[_k] + [r'ušbar']

# *si … sa₂* split by its prefix chain (SUD A113 *si ba-ni-in-sa₂*); ETCSL's lemma line reads sa₂[to equal]
for _k in KEYS:
    for _g in list(nw.RESERVED_KEY[_k]):
        if '(ישר|' in _g:
            nw.RESERVED_KEY[_k] = dict(nw.RESERVED_KEY[_k])
            nw.RESERVED_KEY[_k][_g] = nw.RESERVED_KEY[_k][_g] + [r'\bsi ⸢?ba⸣?-(ni-)?(in-)?sa₂|sa₂\[to equal']

_gate_view = ct.gate_view


def gate_view(heb):
    """canon_tools.gate_view, and the verb `שבר` "break" (`שבור`, `לשבור`) is not ש / ל + `בור` "pit" (ur3_tools);
    `מָגֵן` "shield" is not Magan's `גן` gate."""
    heb = re.sub(r'(?<![א-ת])(ו?[לנמ]?)ש(בור|בורה|בורים)(?![א-ת])', lambda m: m.group(1) + 'שבר', _gate_view(heb))
    heb = re.sub(r'(?<![א-ת])(ו?[הבכל]?)מ([ָ]?)גֵ?ן(?![א-ת])', lambda m: m.group(0) if 'ָ' in m.group(0) else m.group(1) + 'צינה', heb)
    # the vocalized relative `שֶׁבָּהּ` / `שֶׁבּוֹ` "that is in it" is not `שָׁבָה` / `שָׁבוּ` (the `שוב` gate; ENL 2026-12-21)
    heb = re.sub(r'(?<![א-ת])(ו?)שֶׁ?בָּהּ(?![א-ת])', r'\1אשר בה', heb)
    heb = re.sub(r'(?<![א-ת])(ו?)שֶׁ?בּוֹ(?![א-ת])', r'\1אשר בו', heb)
    heb = re.sub(r'(?<![א-ת])(ו?[ה]?)(מרטיט|מרטיטה|מרטיטים|הרטיט|הרטיטה|ירטיט)(?![א-ת])', r'\1רעד', heb)
    heb = re.sub(r'קרפד', 'קרפ־ד', heb)   # "toad" is not `פדה` (HRT A29)
    return heb


ct.gate_view = gate_view


def _lem_lines(key):
    """[(forms, lemma line)] per ETCSL <l> of the TEI file, lemma line in the shape `form=lemma[label]`."""
    out = []
    for lab, ws in wb.parse_etcsl(os.path.join(ct.SRC, TEXTS[key]['cxml'])):
        forms = ' '.join(f for f, _, _, _ in ws if f)
        lem = ' '.join(f'{wb.sux(lm)}[{lb}]' for f, lm, lb, p in ws if lm and lm != 'X')
        out.append((forms, lem))
    return out


def etcsl_aligned(key, src):
    """ETCSL's lemma lines aligned to the composite lines by content (difflib), as canon_tools.oracc_aligned."""
    lem = _lem_lines(key)
    otr = [ct._norm_sum(a) for a, _ in lem]
    etr = [ct._norm_sum(t) for _, t in src]
    out = [''] * len(src)
    sm = difflib.SequenceMatcher(None, etr, otr, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            for d in range(i2 - i1):
                out[i1 + d] = lem[j1 + d][1]
        elif tag == 'replace':
            for i in range(i1, i2):
                best, bj = 0, None
                for j in range(j1, j2):
                    r = difflib.SequenceMatcher(None, etr[i], otr[j], autojunk=False).ratio()
                    if r > best:
                        best, bj = r, j
                if bj is not None and best >= 0.5:
                    out[i] = lem[bj][1]
    return out


_oracc_aligned = ct.oracc_aligned
ct.oracc_aligned = lambda key, src: (_oracc_aligned if 'oracc' in TEXTS[key] else etcsl_aligned)(key, src)


def score(key, a, b, english=False):
    """What the single tablets have under the composite lines a..b (tools/cdli_score.py); english=True: CDLI's English."""
    p = os.path.join(ct.SRC, TEXTS[key].get('score', '-'))
    if not os.path.exists(p):
        return print(f'(CDLI has no transliterated tablet of {key})')
    want = [x[0] for x in ct._range(key, a, b)]
    for ln in open(p, encoding='utf-8'):
        lab, pn, place, t, en, how = ln.rstrip('\n').split('\t')
        if lab in want and (en or not english):
            print(f'{lab} {pn} {place}: ' + (en if english else t))


def paths(key):
    return [os.path.join(HERE, TEXTS[key]['d'], f'annotated-{key}.rtl.md')]


def build(which=None):
    ok = True
    for d in ORDER:
        if which and not d.startswith(which):
            continue
        Pd = os.path.join(HERE, d)
        head = (f'<!--\nGENERATED FILE. Do not edit by hand.\nBuilt by ../{TOOL} build from translation--intro.rtl.md, '
                'translation--intro-<KEY>.rtl.md and the annotated `>` lines\n(section headings = the annotated `## ` '
                'lines; footnotes = the `הערת שוליים` bullets). To change the text, edit the annotated files and rebuild.\n'
                '-->\n\n')
        ip0 = os.path.join(Pd, 'translation--intro.rtl.md')
        parts = [open(ip0, encoding='utf-8').read().rstrip('\n')] if os.path.exists(ip0) else []
        notes, n = [], 0
        for key in ORDER[d]:
            ap = [p for p in paths(key) if os.path.exists(p)]
            if not ap:
                continue
            ip = os.path.join(Pd, f'translation--intro-{key}.rtl.md')
            intro = open(ip, encoding='utf-8').read().rstrip('\n') if os.path.exists(ip) else f'# {TEXTS[key]["name"]}'
            out = [f'<!-- text: {key} -->', intro]
            order, ent = nw.parse_annotated(ap, [])
            for kind, v in nw.sections(ap):
                if kind == 'h':
                    out.append(f'\n### {re.sub(r"^[0-9A-Za-z.+]+(?:[–-][0-9A-Za-z.+]+)?: ", "", v)}\n')
                else:
                    e = ent[v]
                    ref = ''
                    if e['fn']:
                        n += 1
                        ref = f'[^{n}]'
                        notes.append(f'[^{n}]: {e["fn"]}')
                    out.append(f'**{v}** {e["heb"][0]}{ref}  ')
            parts.append('\n'.join(out))
        text = head + '\n\n'.join(parts) + '\n' + ('\n---\n\n' + '\n\n'.join(notes) + '\n' if notes else '')
        open(os.path.join(Pd, 'translation.rtl.md'), 'w', encoding='utf-8').write(text)
        print(f'{d}/translation.rtl.md written, {n} footnotes')
        ok = all([ct.verify(k) for k in ORDER[d]]) and ok
    return ok


def skel(key):
    p = paths(key)[0]
    if os.path.exists(p) and any(l.startswith('> ') and 'טרם תורגם' not in l for l in open(p, encoding='utf-8')):
        sys.exit(f'{os.path.basename(p)} has drafted lines: not overwritten')
    out = [f'# {TEXTS[key]["name"]} – תרגום מוער\n\n(הכותרות `## ` והפסקאות: המתרגם.)\n\n---\n']
    for lab, t, _ in ct.source(key):
        out.append(f'### {lab}\n`{t}`\n> טרם תורגם\n')
    open(p, 'w', encoding='utf-8').write('\n'.join(out))
    print(f'{os.path.basename(p)}: {len(ct.source(key))} entries')


def tr(key, a, b):
    """ETCSL's English paragraphs covering the labels a..b (segment / version prefixes read by their numbers)."""
    src = ct.source(key)
    labels = [x[0] for x in src]
    i, j = labels.index(a), labels.index(b)
    num = lambda lab: int(re.search(r'(\d+)', lab.split('.')[-1]).group(1))
    if 'score' in TEXTS[key]:
        score(key, a, b, english=True)
    if not os.path.exists(os.path.join(ct.SRC, TEXTS[key]['etr'])):
        return print(f'(ETCSL\'s English of {key} is not on disk)')
    lo, hi = num(labels[i]), num(labels[j])
    seg = re.match(r'^(V\.)?([A-Z]?)', labels[i]).group(2)
    on = not seg
    for ln in open(os.path.join(ct.SRC, TEXTS[key]['etr']), encoding='utf-8'):
        s = ln.strip()
        if re.match(r'^#+ Segment (\w+)', s):
            on = (not seg) or re.match(r'^#+ Segment (\w+)', s).group(1) == seg
            continue
        m = re.match(r'^\*?\*?[A-Z]?(\d+)[A-Za-z]*(?:[-–][A-Z]?(\d+)[A-Za-z]*)?\.?\*?\*?', s)
        if m and on:
            s_, e_ = int(m.group(1)), int(m.group(2) or m.group(1))
            if e_ >= lo and s_ <= hi:
                print(ln.rstrip())


def grep(key, pat):
    rx = re.compile(pat)
    for k in (KEYS if key == 'all' else [key]):
        for p in paths(k):
            if not os.path.exists(p):
                continue
            order, ent = nw.parse_annotated([p], [])
            for lab in order:
                for h in ent[lab]['heb']:
                    if rx.search(nw.strip(h)):
                        print(f'{k} {lab}: {h}   ‹{ent[lab]["tr"][0] if ent[lab]["tr"] else ""}›')


def selftest():
    """The gates on sample lines: each (Hebrew, licence) must give the expected number of problems."""
    cases = [
        ('המבול גרף את ההר', 'a-ma-ru ba-ur₃-ra', 0),
        ('המבול גרף את ההר', 'a-ma-ru-gin₇ ur₃', 0),
        ('המים גרפו את ההר', 'a ba-ur₃-ra', 0),
        ('המבול גרף את ההר', 'a-gal ba-ur₃-ra', 1),
        ('את החדקל מילא', '{id₂}idigna-še₃ si', 0),
        ('את החדקל מילא', 'id₂-da si', 1),
        ('ורהב בגערתו', 'x', 2),
        ('את אנליל – הטמא – הוציאו', 'en-lil₂ uzug₃-ga', 0),
        ('את אנליל – הטמא – הוציאו', 'en-lil₂ uzu', 1),
        ('ומוהר נתן', 'niĝ₂-de₂-a', 1),
        ('ממהר ללכת', 'ul₄', 0),
        ('גזר את גורלו', 'nam-bi ḫe₂-tar', 0),
        ('גזר את גורלו', 'ḫe₂-tar', 1),
        ('ואת שבורה השליך', 'x', 0),
        ('כְּפָרָה גבוהה', 'ab₂ maḫ', 0),
        ('כפרה על הארץ', 'maḫ', 1),
        ('*עפרות* חרלי', 'ḫa-šum ḫa-ra-li', 0),
        ('*עפרות* חרלי', 'ḫa-ra-li', 1),
        ('על ערוותה', 'gal₄-la-ni-še₃', 0),
        ('על ערוותה', 'x', 1),
    ]
    bad = 0
    for heb, lic, want in cases:
        probs = []
        nw.check_reserved('t', gate_view(heb), lic, probs, 'LUG')
        if len(probs) != want:
            bad += 1
            print(f'FAIL: {heb} | {lic}: {len(probs)} != {want}: {probs}')
    print('selftest: ' + ('OK' if not bad else f'{bad} failure(s)'))
    return not bad


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    ct.paths = paths   # canon_tools.verify / rel / lexmap read the annotated files through paths()
    ct.KEYS = KEYS
    if a[0] == 'verify' and len(a) > 1:
        keys = KEYS if a[1] == 'all' else [a[1]]
        sys.exit(0 if all([ct.verify(k, '--strict' in a) for k in keys]) else 1)
    if a[0] == 'build':
        sys.exit(0 if build(a[1] if len(a) > 1 else None) else 1)
    if a[0] == 'lines' and len(a) > 3:
        return ct.lines(a[1], a[2], a[3])
    if a[0] == 'tr' and len(a) > 3:
        return tr(a[1], a[2], a[3])
    if a[0] == 'score' and len(a) > 3:
        return score(a[1], a[2], a[3])
    if a[0] == 'skel' and len(a) > 1:
        return skel(a[1])
    if a[0] == 'rel' and len(a) > 3:
        m = float(a[a.index('--min') + 1]) if '--min' in a else 0.6
        return ct.rel(a[1], a[2], a[3], m)
    if a[0] == 'grep' and len(a) > 2:
        return grep(a[1], a[2])
    if a[0] == 'lexmap':
        return ct.lexmap(a[1:] or KEYS)
    if a[0] == 'selftest':
        sys.exit(0 if selftest() else 1)
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
