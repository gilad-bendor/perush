"""The Akkadian hymns and prayers corpus (Round 10 run 5, 2026-12-22): Old Babylonian texts from SEAL.

Built on ../אגדות-מלכים/kings_tools.py (imported: its `base.tsv` machinery – `verify`, `build`, `fill`, `pars` – and its
Akkadian gates RESERVED_R8, traps and proclitic regexes). Labels in the annotated files: `<TEXT>.<label>` (`AGA.v35'`);
the clean translation prints the label only, under the text's heading.

  KEY  project folder             texts
  AG   1-שירת-אגושיה              AGA Agušaya A · AGB Agušaya B
  HI   2-הימנונות-לאשתר           ISA Ammī-ditāna's hymn · ISL the Louvre hymn
  SF   3-תפילות-הסובל             MG Man and his God · IB Ištar Baghdad · AN Anuna · MD the prayer to Marduk · MM Mama
  RH   4-הימנונות-לאל-ולמלך       PG Papulegara · HM the hymn of Hammurabi CT 21 40–42
  DV   5-תפילות-הבוחן             DA YOS 11 22 · DB YOS 11 23

Usage (python3 -I -B, from any directory):
  hymn_tools.py verify KEY|all [--strict]   coverage, transliteration = base, reserved / gated words (RESERVED_H), traps,
        formulas, brackets inside a Hebrew word, over-vocalized lines, empty `[ ]`, translation.rtl.md = `>` lines.
  hymn_tools.py build KEY|all               translation.rtl.md from translation--intro.rtl.md + the annotated files.
  hymn_tools.py fill KEY                    write the base transliteration into every `` `@` `` line.
  hymn_tools.py skel TEXT                   write annotated-<TEXT>.rtl.md with every label (once, never over a file).
  hymn_tools.py data TEXT FROM TO OUT       the translator's data: line, SEAL lemmas, SEAL's English (rank 3), related
        lines of this corpus with their Hebrew; at the top, the PRECEDENTS of every lemma of the range.
  hymn_tools.py prec '<lemma regex>'        the Hebrew that earlier Akkadian corpora gave a lemma (from the פירוק bullets).
  hymn_tools.py pars KEY FROM TO            near-identical lines inside the corpus.
  hymn_tools.py grep KEY|all '<regex>'      `>` lines (niqqud stripped).
  hymn_tools.py lexmap [TEXT…]              lemma → Hebrew and Hebrew → lemmas of this corpus: the splits and collisions.
  hymn_tools.py notes KEY|all               reserved words in notes, intros and headings (outside `quotations`): to read.
  hymn_tools.py selftest                    the gates on sample lines.
"""
import collections
import glob
import importlib.util
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
_s = importlib.util.spec_from_file_location('kings_tools', os.path.join(ROOT, 'אגדות-מלכים', 'kings_tools.py'))
kt = importlib.util.module_from_spec(_s)
_s.loader.exec_module(kt)
B, E, P, strip, FN, NIQQUD = kt.B, kt.E, kt.P, kt.strip, kt.FN, kt.NIQQUD

_T = {
    'AG': ('1-שירת-אגושיה', [('AGA', 'Agushaya-A--node-7493', 'Agušaya A (VS 10 214)'),
                             ('AGB', 'Agushaya-B--node-7494', 'Agušaya B (RA 15 159)')]),
    'HI': ('2-הימנונות-לאשתר', [('ISA', 'Ishtar-Ammi-ditana--node-7495', 'Ammī-ditāna\'s hymn to Ištar (RA 22 170)'),
                                ('ISL', 'Ishtar-Louvre--node-7498', 'The Louvre hymn to Ištar (AO 6035)')]),
    'SF': ('3-תפילות-הסובל', [('MG', 'Man-and-his-God--node-1808', 'A man and his god (AO 4462)'),
                              ('IB', 'Ishtar-Baghdad--node-1813', 'A sufferer\'s prayer to Ištar (CM 8 pl. 27)'),
                              ('AN', 'Anuna-PBS-1-1-2--node-1829', 'A sufferer\'s prayer to Anuna-Ištar (PBS 1/1 2)'),
                              ('MD', 'Marduk-CT-44-21--node-1814', 'The prayer to Marduk (CT 44 21 and late copies)'),
                              ('MM', 'Mama--node-1815', 'The weeping of Mama (BM 29624 // BM 109164)')]),
    'RH': ('4-הימנונות-לאל-ולמלך', [('PG', 'Papulegara--node-7511', 'The songs to Papulegara (JRAS CSpl. pl. 6)'),
                                    ('HM', 'Hammurapi-CT-21-40--node-7521', 'The hymn of Hammurabi (CT 21 40–42)')]),
    'DV': ('5-תפילות-הבוחן', [('DA', 'YOS-11-22--node-26600', 'The diviner\'s prayer YOS 11 22'),
                             ('DB', 'YOS-11-23--node-26977', 'The diviner\'s prayer YOS 11 23 (with AO 7031, 7032)')]),
}
KEYS = list(_T)
kt.HERE = HERE
kt.PROJECTS.clear()
for _k, (_d, _t) in _T.items():
    kt.PROJECTS[_k] = dict(dir=_d, annotated=[f'annotated-{c}.rtl.md' for c, _, _ in _t], base='tsv',
                           texts=[(c, 'SEAL/' + f, t) for c, f, t in _t])
KEY_OF = {c: k for k, (_, t) in _T.items() for c, _, _ in t}

# ---- gates (renderings.md §4): kings_tools' Akkadian gates (licensed by the transliteration, the folded transliteration
# and SEAL's lemmas), then the Psalms', Job's, Lamentations', Leviticus's and the Song of Songs' own words.
RESERVED_H = dict(kt.RESERVED_R8)
for _k in list(RESERVED_H):   # Exod 2 / Gen 11 rows of the kings corpus that hit plain words here; rows re-gated below
    if _k == r'מקדש' or '(סוף|' in _k or '(משה|' in _k or _k == r'איכה|קינה|קינת' or 'שאול' in _k and 'שואל' not in _k:
        del RESERVED_H[_k]
RESERVED_H[r'איכה'] = []
RESERVED_H.update({
    # never: the genre's biblical counterpart has the word, the Akkadian has no counterpart
    B + P + r'(מזמור|מזמורי|מזמורים|סלה|הללויה)' + E: [],
    B + P + r'(צדק|צדיק|צדיקים|צדקה|צדקתו|צדקתך|צדקתי|יצדק|נצדק)' + E: [],
    B + P + r'(ישועה|ישועת|ישועתי|ישועתך|הושיע|הושיעה|הושיעני|הושיעי|מושיע|יושיע|תושיע|תשועה|תשועת)' + E: [],
    B + P + r'(גאל|גואל|גואלי|גאולה|יגאל|גאלני)' + E: [],
    B + P + r'(סלח|סליחה|יסלח|תסלח|סלחי|נסלח|סולח)' + E: [],
    B + P + r'(משיחו|משיחי)' + E: [], B + P + r'(תורה|תורת|תורתך|מוסר)' + E: [],
    B + P + r'(תם|תמים|תמימים|תמימה|תומתי)' + E: [], B + P + r'(שטן|השטן)' + E: [], B + P + r'(הבל|הבלים)' + E: [],
    B + P + r'(שאול|שאולה)' + E: [], B + P + r'(אנוש)' + E: [], r'יהוה|צבאות': [],
    B + P + r'(קורבן|קרבן|קורבנות|קרבנות|חטאת|אשם|ניחוח|אזכרה|תנופה|תרומה)' + E: [],   # Leviticus
    B + P + r'(נביא|נביאים|נבואה|ניבא)' + E: [],
    B + P + r'(שושנה|שושנים|לבנון|תפוח|תפוחים|רעיתי|נרד|כרכום)' + E: [],                # the Song of Songs
    B + P + r'(פרי|פריה|פריך|פרייה)' + E: [],                                            # *inbu* = תנובה
    r'עזר כנגד|עד אנה|למה עזבתני': [],
    # gated to the real counterpart
    B + P + r'(תהילה|תהילת|תהילתו|תהילתה|תהילתך|תהילתי|תהילות|תהילותיך|תהלה|תהלת)' + E: [r'tanitt|tanatt|tanadd|ta-ni-it|ta-ni-da|ta-na-d|ta-na-t'],
    B + P + r'(הלל|הללו|הללי|יהלל|אהלל|מהלל|מהולל|מהוללת|הילל|נהלל|התהלל|התהללי|תתהלל)' + E: [r'al[aā]lu I\b|atl[aā]l|at-la-l|šūlulu|šu-li-il|alālu'],
    B + P + r'(זמר|זמרו|זמרי|אזמר|נזמר|זימר|יזמר|תזמר|זמרת|זמרה|מזמר|זמרים)' + E: [r'zam[aā]r|zammar|za-ma-r|zu-um-ra|az-mu-ur|ŠÌR|ŠIR₃|šèr|za-am-me|nāru|na-ru-um|mē?re-lu'],
    B + P + r'(שיר|שירי|שירים|שירה|שירת)' + E: [r'š[iīeē]ru|ŠÌR|ŠIR₃|šèr'],
    B + P + r'(תפילה|תפילת|תפילתו|תפילתי|תפילתך|תפילות|התפלל|יתפלל|אתפלל|מתפלל|מתפללים|התפללי|תפילתי)' + E: [r'ikrib|ik-ri-b|karābu|a-ka-ra-b|ak-ru-bu|suppû|su-pi|utn[eē]nn?|ut[eē]nn|ú-te-ne|unn[iī]n|takrib|tak-ri-b'],
    B + P + r'(תחינה|תחינת|תחינתו|תחינותיו|תחנון|תחנונו|תחנוני|תחנונים|תחנוניו|תחנוניי|התחנן|מתחנן|אתחנן)' + E: [r'tesl[iī]t|te-es-li|tés-li|tes-<li|te-<es|sull[uû]|unn[iī]n|un-ni|supp?û|su-pi|supê|t[eē]m[iī]q|te-mi-q|ut[eē]nn?|karābu'],
    B + P + r'(ישר|ישרה|ישרים|מישרים|מישור|יושר|יישר|יישרה|הישר|ישרו|ליישר|יישרת|יישרי)' + E: [r'i[šs]ar|eš[eē]ru|šūšur|m[iī]šar|mi-ša-r|šu-še|šu-šu-r|šutēšur|te-eš-še|liš-te-ši|eš-ru|iš-ra-at|še-er'],
    B + P + r'(משפט|משפטו|משפטים|שפט|שופט|ישפוט|שפטה|נשפט)' + E: [r'šipṭu|šapāṭu'],
    B + P + r'(רחם|רחמים|רחום|רחמיו|ירחם|ריחם|ריחמה|מרחם|רחמי|רחמך|רחמייך|רחמנו|רחמיך|רחמה|תרחם|רחומה)' + E: [r'r[eēiī]mu|r[eê]mu|re-m|re-e-m|ri-m|r[eē]m[eē]nû|rēmūtu|taj?yā?r|ta-a-a-ra'],
    B + P + r'(חנון|חנן|יחון|חונן|חנינה|יחונן|חונני|חנני|חנינת)' + E: [r'en[eē]nu|e-né-na|e-nin|unn[iī]n|ḫinnu'],
    B + r'ו?[להמכש]?חן' + E: [r'ḫinnu|en[eē]nu|e-né-na|e-nin|kuzb'],
    B + P + r'(חסד|חסדו|חסדי|חסדך|חסדים|חסדייך|חסדיך)' + E: [r'du[mn]q|dam[iī]q|damq|dam[aā]q|du-um-q|du-mu-u?q|du-mu-qa|SIG₅|usātu|gimil|damiqtu'],
    B + P + r'(חטא|חטאים|חטאו|חטאי|חטאתי|חטאיו|חטאה|חוטא|חטאותיו|חטאותי)' + E: [r'ḫ[aā]ṭû|ḫaṭ[uû]|ḫ[iī]ṭu|ḫiṭ[iī]t|ḫi-ṭ|aḫ-ta-ṭi|iḫ-ta-ṭ|iḫ-ti-ṭ|še-eṭ|šēṭu|ḫi-ṭi|ḫīṭ'],
    B + P + r'(פשע|פשעים|פשעו|פשעי|פשעיו|פושע)' + E: [r'gill|gi-il-la|gíl-la|gil-la'],
    B + P + r'(עוון|עוונו|עוונות|עוונותיו|עווני|עוונותי|עוונך|עוונותיי)' + E: [r'\barn|annu|ar-n|a-ra-an|a-ar-n|ar-nu|an-nu-u-a|ar-an'],
    B + P + r'(אשמה|אשמת|אשמתו|אשמתי|אשמתך|אשמתה)' + E: [r'šērt|šèr-t|še-er-t'],
    B + P + r'(עונש|עונשו|עונשי|ענש|נענש)' + E: [r'enn[eē]tt?|en-net|en-ni|né-ti|e-né-t|e-né-ti|en[eē]nu|ennittu'],
    B + P + r'(פקד|פקדו|יפקוד|פקוד|פוקד|פקודה|הפקיד|הפקד|פקדהו|הפקידהו)' + E: [r'paq[aā]d|pi-qid|pa-q[iī]|paqd|piqitt|pu-q'],
    B + P + r'(פדה|פדות|יפדה|פדויים|פדיון)' + E: [r'pad[uû]|ip-?ṭ[iī]r|pi-de-e|napṭ|pidû'],
    B + P + r'(סבל|סובל|יסבול|סבלות|סבלו)' + E: [r'zab[aā]l|biltu|za-b'],
    B + P + r'(כיפר|כפרה|לכפר|מכפר|יכפר|כיפרתי|כפרתי)' + E: [r'kap[aā]r|ak-pu-ur|kuppur'],
    B + P + r'(קטורת|הקטיר|יקטיר)' + E: [r'qutr|qú-ut-r|qatār'],
    B + P + r'(עד מתי)' + E: [r'adi mati|a-di ma-ti|⸢di⸣ ma-ti|a-di_ _ma-ti|mati I'],
    B + P + r'(דוד|דודי|דודים|דודיה|דודך|דודייך)' + E: [r'd[aā]d[uū]|da-a-d|da-di'],
    r'אהב|אוהב|אהוב': [r'r[aâ]mu|râm|ru.?[aā]m|ru-à-m|nar[aā]m|na-ra-m|ta-ra-a-m|ra-i-m|raʾ|ar-ú-mu|ar-ta-m|li-ra-am|tartām|rāʾ|dādu|ḪU-um|raʾ?ūm'],
    B + P + r'(עירום|ערום|ערומה|עירומה|ערווה|ערוה|עריה)' + E: [r'er[uû]\b|erû|mērênu|eri[šs]|ḫabāṣ'],
    B + P + r'(דמות|דמותה|כדמות|בדמות|דמותו)' + E: [r'tamš[iī]l|muššulu|maš[aā]lu|ma-aš-ša|mašālu|ma-aš-lu'],
    B + P + r'(קינה|קינות|קינת|קונן|מקונן|קוננתי|מקוננת)' + E: [r'qub[bûu]|qú-ba|qu-bé|nub[ûu]|nu-bé|dam[aā]m|da-ma-m|dimm|lallar|la-al-la-r|lal-la-r|ṣer[iḫ]|ma-mi-iš|mamiš|dumām'],
    B + P + r'(ריב|ריבו|ריבה|מריבה)' + E: [r'ṣ[aāe]lt|ṣa-al-t|ṣe?lû|ṣé-lu|ṣ[eê]lu|teṣ[iī]t|dīn|te-ṣ[iíe]|šutēṣ|teṣi'],
    B + P + r'(מקדש|מקדשו|מקדשה|מקדשך|מקדשים)' + E: [r'ay+ak|a-a-ka|ešert|ešret|aš-ra-ti|sagû|sà-a-gi|iširt|ajjak'],
    B + P + r'(יונה|יונים|כיונה)' + E: [r'summ|sú-um-m|TU\{?mušen'],
    B + P + r'(אהל|אוהל)' + E: [], B + P + r'(משכן|משכנה|משכנו)' + E: [r'maškan|šubt|šu-ba-at|šu-ub-t|šu-bat|ma-aš-ka-n'],
})
# licences of the inherited gates on SEAL's spellings (h / ḫ, contracted forms)
_ADD = {
    '(טוב|': [r'ṭi[aâ]bu|ṭâbu|ṭa-?b|ṭū?b|ṭi-ib|ṭu-ub|ṭi-a|SIG₅|ṭā?b'], '(מבול|': [r'a-bu-b|a-ba-bi'], '(זרע|': [r'z[eē]r'],
    '(גורל|': [r'šīmt|ši-ma|ši-im-?\s?_?ti-ša|ši-im ti|ši-im-t|isq|sí-q|NAM'], 'שוב' + E: [r'tâ?ru|tu[aā]ru|tur|ú-ta-ar|ú-te|te-e-er|i-ta-a|ta-a-ar|naḫs|nah[aā]su'],
    '(גבור|': [r'qarr?[aā]d|qard|qar-d|qá-ra-a?[dt]|qú-ra-d|qur[aā]du|qurd|qú-?ur-?d|UR\.SAG|eṭl|eṭ-l|qar-du'],
    '(כבד|': [r'a-mu-ut|amūt|kabat|ka-ba-at|kab-ta|ka-ab-t|kab[aā]tu|kabit|ka-bi-i'], 'היכל': [r'ekall|É\.GAL|e-?ka-?l'],
    '(צלם|': [r'ṣal[am]|ALAN|tamšīl'], '(נהר|': [r'nawirt|na-me-e?r|na-wi|n[aā]r[ui]|na-ri|id₂|íd|Idiglat|IDIGNA|BURANUN'], 'עבד|עבוד': [r'ÌR|ar?-?di|ard|wardu|IR₃'],
    'ארור|ארר': [r'ar[aā]ru|arrat|erret|izz[ie]r'], '(נוצה|': [r'kappu|nāṣ'], 'כבוד': [], '(השליך|': [r'nadû|na-d|id-d|ta-ad-d|it-ta-d|na-du|šu-ud-d'],
    '(נחש|': [r'ṣ[eē]r|MUŠ|šibb|bašm|mušḫuš'], '(לבנה|': [r'libn|li-ib-na|libitt'], '(מלאכה|': [r'šipr|ši-ip-r|ši-p|ši-pí|šip-r'],
    'קרא|קורא': [r'nab[uûi]|na-ab|i-na-ab|ta-ab-b|it-ta-b|zak[aā]r|šas[uû]|qer[uû]|li-iq-ri|iq-ra|ib-bi|šumu'],
    '(ברך|': [r'kar[aā]b|ku-ur-b|ik-?ri-?b|birk|bi-ir-k|ka-ra-b|ak-ta-ra|ik-ta-na-r|lik-tar'], '(שפה|': [r'š[aā]pt|ša-ap|šap'],
    '(לוח|': [r'ṭupp|ṭú-?up|DUB'], '(טיט|': [r'ṭi-ṭ|ṭ[iī][dṭ]'], '(גבול|': [r'miṣr|mi-iṣ-r|itû|pāṭ|kudurr'],
    '(בור|': [r'būr', r'ḫe-pí|ḫepû|šebēru'], '(מצבה|': [r'narû'], '(גן|': [r'ṣipp|ṣi-ip-p|kir', r'lamass|la-ma-as|šēd|še-e-d|KAL'], '(שבועה|': [r'm[aā]m[iī]t|n[iī]šu|ni-iš'],
    '(משיח|': [r'pašāš|pu-šu-|šaman|il-ta-pa'], '(תועבה|': [r'ikkib|anzill|an-zi-il'], '(נשבע|': [r'ta-?m[aūu]|ta-mi|tamû'],
    '(עוף|': [r'naprušu|n[eê]?p?r[iu]|tē?bi-a|tebû|iṣṣūr'], '(רשת|': [r'šēt|šaškall|ša-aš-ka|šuškall'], '(פח|': [r'gišparr|ḫuḫār'],
    '(חמר|': [r'iṭṭ|ESIR'], '(אבר|': [r'abru|kapp'], '(צריח|': [r'aṣ-rap|ṣar[aā]p|ṣarāḫu'], 'שרף|': [r'za-?.-i|zā?ʾ?u|zaʾ'],  '(גנן|': [],
}
for _f, _l in _ADD.items():
    for _k in [k for k in RESERVED_H if _f in k]:
        if RESERVED_H[_k] or _l:   # (a "never" row with a licence here becomes a gate: `שרף` "resin", *zāʾu*)
            RESERVED_H[_k] = RESERVED_H[_k] + _l
for _k in [k for k in RESERVED_H if '(קדוש|' in k]:      # the cognate itself: *qadištu* (wisdom, everyday voices)
    RESERVED_H[_k] = [r'qá-di-iš|qadišt|qa-di-iš']
for _k in KEYS:
    kt.RESERVED[_k] = RESERVED_H

kt.TRAPS.update({
    'אלי': ('"my god" (אֵלִי; unvocalized "to me")', r'i-li-ia|ì-lí-ia|\bil[iī]\b|i-li\b|i-li_|be?-li_? _?i-li|ì-lí'),
    'אלה': ('"goddess" (אֵלָה; unvocalized "these")', r'il-t|iltum|il-ta|ištar[uū]|iš-ta-ra'),
    'אנו': ('Anu (אָנוּ; "we")', r'(^|[\s|(\[_])(anum|ānum|anim|ānim)\b|A[nN]-?n[iu]m|A-n[iu]m|an-nim|An-nu-um|A-ni|a-ni-im|d\}[aA]-?nim'),
    'סין': ('Sîn (סִין)', r'EN\.ZU|ZUEN|S[îi]n\b|NANNA'), 'שמש': ('Šamaš / the sun (שַׁמַשׁ / שֶׁמֶשׁ)', r'UTU|Šamaš|šamš|ša-am-š|ša-an-š|ša-am-ša|ša-aš-ša'),
    'אשתר': ('Ištar (אִשְׁתַּר; or plene אישתר)', r'(?!x)x'), 'ממי': ('Mami (מָמִי; "from me")', r'ma-mi|Ma-mi'),
    'אנונה': ('Anuna (אֲנוּנָה)', r'(?!x)x'), 'רע': ('*ibru* "friend" (רֵעַ; unvocalized "evil")', r'\bib-r|ibru'),
    'אדד': ('Adad', r'(?!x)x'), 'אמי': ('"my mother"', r'(?!x)x'),
})
FORMULAS_H = [
    ('ISL', r'\bkuma ištar', r'שלך הוא, אשתר', 'the refrain *kūm-ma Ištar*'),
    ('AGA AGB', r'^kirugu', r'קירוגו', 'the rubric *ki-ru-gú*'),
    ('AGA AGB ISA', r'^gišgigalbi', r'גישגיגל שלו', 'the rubric *giš-gi₄-gál-bi*'),
    ('DA DB', r'šamaš bel dinim adad bel ikribi', r'אדון הדין; אדד, אדון התפילות', 'the diviner\'s address'),
]  #   # (keys or '*', regex on the folded transliteration, required Hebrew regex, what): renderings.md §3
for _k in KEYS:
    kt.FORMULAS[_k] = []


def fold(t):
    """`li-nu-uḫ` → `linuḫ`: no hyphens, brackets or markup; doubled and accented vowels merged; NFC."""
    t = unicodedata.normalize('NFC', t)
    t = re.sub(r"[_\[\]⌈⌉⸢⸣{}()<>?!°*⟨⟩'’ʾʼ]", '', t).replace('-', '')
    t = t.translate(str.maketrans('áàéèíìúùâêîûāēīū₂₃₄', 'aaeeiiuuaeiuaeiu   ')).replace(' ₂', '')
    return re.sub(r'\s+', ' ', re.sub(r'([aeiu])\1+', r'\1', t)).strip().lower()


def licence(key):
    order, res = kt.tsv_all(key)
    out = {}
    for k in order:
        t, lem = (unicodedata.normalize('NFC', x) for x in (res[k]['T'], res[k]['lem']))   # SEAL mixes `š` and `s` + háček
        names = ' '.join(re.findall(r'= ([^"]+?) ?"', lem))
        out[k] = ' || '.join([re.sub(r'[_{}⌈⌉⸢⸣\[\]]', '', t), kt.atf_fold(t).replace('_', ''), fold(t), names,
                              names.replace('h', 'ḫ')])
    return out


kt.licence = licence


def tsv_pool():
    pool = {}
    for k in KEYS:
        order, res = kt.tsv_all(k)
        heb = kt.et_hebrew(k) if any(os.path.exists(os.path.join(HERE, _T[k][0], a)) for a in kt.PROJECTS[k]['annotated']) else {}
        for x in order:
            pool[f'{k}:{x}'] = (res[x]['T'], heb.get(x))
    return pool


kt.tsv_pool = tsv_pool


def paths(key):
    return [p for p in (os.path.join(HERE, _T[key][0], a) for a in kt.PROJECTS[key]['annotated']) if os.path.exists(p)]


def form_checks(key):
    """What the inherited verifier does not read: brackets, niqqud density, formulas on the folded transliteration."""
    bad = []
    order, ent = kt.parse_annotated(paths(key), [])
    srcd = dict(kt.base_lines(key))
    for k in order:
        for h in ent[k]['heb']:
            if 'טרם תורגם' in h:
                continue
            for m in re.finditer(r'[א-ת֑-ׇ]*[א-ת][֑-ׇ]*[\[\]][֑-ׇ]*[א-ת]+[א-ת֑-ׇ]*', h):
                bad.append(f'{k}: a bracket inside a Hebrew word: "{m.group(0)}"')
            if re.search(r'\[\s*\]', h):
                bad.append(f'{k}: an empty lacuna is `[…]`, not `[ ]`')
            ws = [w for w in re.split(r'[\s־]+', re.sub(r'[\[\](),.;:!?–"…]', ' ', h)) if re.search(r'[א-ת]', w)]
            voc = [w for w in ws if NIQQUD.search(w)]
            if len(ws) >= 5 and len(voc) > 0.6 * len(ws):
                bad.append(f'{k}: {len(voc)} of {len(ws)} words vocalized: write plene, unvocalized (names, traps, ambiguous words only)')
            t = fold(srcd.get(k, ''))
            hs = re.sub(r'[\[\]⟨⟩"]', '', strip(FN.sub('', h)))
            for keys, rx, hrx, what in FORMULAS_H:
                if (keys == '*' or k.split('.')[0] in keys.split()) and re.search(rx, t) and not re.search(hrx, hs):
                    bad.append(f'{k}: formula {what}: expected /{hrx}/ in "{h}"')
    return bad


def verify(key, strict=False):
    ok = kt.verify(key, strict)
    bad = form_checks(key)
    for b in bad:
        print('  - ' + b)
    print(f'{key}: form checks ' + ('OK' if not bad else f'{len(bad)} problem(s)'))
    return ok and not bad


def build(key):
    ok = kt.build(key)
    p = os.path.join(HERE, _T[key][0], 'translation.rtl.md')
    s = open(p, encoding='utf-8').read().replace('../kings_tools.py build', '../hymn_tools.py build')
    open(p, 'w', encoding='utf-8').write(s)
    return verify(key) and ok


AKK = ['סיפורי-המבול-המסופוטמיים', 'סיפורי-הבריאה-המסופוטמיים', 'אפוס-גילגמש', 'חוקים-ובריתות', 'ספרות-החכמה-והצדיק-הסובל',
       'העולם-התחתון', 'אגדות-מלכים', 'קולות-היום-יום', 'נבואה-ומלכות', 'כשפים-ולחשים']
_seg = re.compile(r'\*([^*]+)\*')
_PREC = {}


def norm_lemma(x):
    x = re.sub(r'\s+[IVX]+$', '', x.strip()).lower().replace('ḫ', 'h').replace('j', 'y')
    x = re.sub(r"['ʾ’]", '', re.sub(r'm$', '', x) if re.search(r'[uū]m$', x) else x)
    return kt.unaccent(x)


def parse_map(files):
    """{normalized lemma: Counter[(corpus, Hebrew)]} from the פירוק bullets: `form` – *lemma* … ("Hebrew")."""
    out = collections.defaultdict(collections.Counter)
    for f in files:
        corp = os.path.relpath(f, ROOT).split(os.sep)[0]
        for ln in open(f, encoding='utf-8'):
            if not ln.startswith('- **פירוק:**'):
                continue
            for seg in ln.split(';'):
                m = _seg.search(re.sub(r'\*\*', '', seg)) or re.search(r'` – ([a-zšṣṭḫāēīūâêîûʾʿ]+) ', seg)
                if not m:
                    continue
                q = re.findall(r'[("“]"?([^"“”()]*[א-ת][^"“”()]*)"', seg)
                if q:
                    out[norm_lemma(m.group(1))][(corp, strip(q[-1]).strip())] += 1
    return out


def precedents():
    if not _PREC:
        fs = [f for c in AKK for f in glob.glob(os.path.join(ROOT, c, '**', 'annotated*.rtl.md'), recursive=True)]
        _PREC.update(parse_map(fs))
    return _PREC


SHORT = {'סיפורי-המבול-המסופוטמיים': 'מבול', 'סיפורי-הבריאה-המסופוטמיים': 'בריאה', 'אפוס-גילגמש': 'גילגמש', 'חוקים-ובריתות': 'חוק',
         'ספרות-החכמה-והצדיק-הסובל': 'חכמה', 'העולם-התחתון': 'תחתון', 'אגדות-מלכים': 'מלכים', 'קולות-היום-יום': 'קולות',
         'נבואה-ומלכות': 'נבואה', 'כשפים-ולחשים': 'כשפים'}


def prec_line(lem, n=7):
    c = precedents().get(norm_lemma(lem))
    if not c:
        return None
    by = collections.defaultdict(collections.Counter)
    for (corp, h), k in c.items():
        by[h][SHORT[corp]] += k
    top = sorted(by.items(), key=lambda x: -sum(x[1].values()))[:n]
    return '; '.join(f'{h} ({", ".join(f"{a} {b}" for a, b in cs.most_common(3))})' for h, cs in top)


STOP = {'ana', 'ina', 'u', 'ša', 'la', 'ul', 'ki', 'kima', 'eli', 'itti', 'šu', 'ši', 'ai', 'lu', 'anaku', 'atta', 'atti', 'inuma'}


def data(text, a, b, out):
    key = KEY_OF[text]
    a, b = (x if '.' in x else f'{text}.{x}' for x in (a, b))
    kt.tsv_data(key, a, b, out)
    order, res = kt.tsv_all(key)
    lems = collections.Counter()
    for k in order[order.index(a):order.index(b) + 1]:
        for x, g in re.findall(r'= ([^"]+?) ?"([^"]*)"', res[k]['lem']):
            if norm_lemma(x) not in STOP:
                lems[(x, g)] += 1
    L = ['# PRECEDENTS: the Hebrew that the finished Akkadian corpora gave each lemma of this range (from their פירוק bullets,',
         '# with counts per corpus: inflected forms, dictionary senses mixed in). Follow the corpus tables (renderings.md §0);',
         '# this list says where to look. A lemma marked "–" is new to the folder.', '']
    for (x, g), n in sorted(lems.items(), key=lambda z: norm_lemma(z[0][0])):
        L.append(f'- *{x}* "{g}" ×{n}: {prec_line(x) or "–"}')
    s, cur, eng = [], '', []
    for ln in open(out, encoding='utf-8').read().split('\n'):      # SEAL's English last: read it after your own reading
        cur = ln[3:] if ln.startswith('## ') else cur
        (eng.append(f'{cur} {ln[len("- **SEAL:** "):]}') if ln.startswith('- **SEAL:**') else s.append(ln))
    open(out, 'w', encoding='utf-8').write('\n'.join(L + [''] + s + ['# RANK 3: SEAL\'s English (only after your own reading)', ''] + eng) + '\n')


def skel(text):
    key = KEY_OF[text]
    p = os.path.join(HERE, _T[key][0], f'annotated-{text}.rtl.md')
    if os.path.exists(p):
        sys.exit(f'{p} exists')
    order, _ = kt.tsv_all(key)
    with open(p, 'w', encoding='utf-8') as f:
        for k in order:
            if k.startswith(text + '.'):
                f.write(f'### {k}\n`@`\n> טרם תורגם\n\n')
    print(p)


def lexmap(texts):
    fs = [p for k in KEYS for p in paths(k) if not texts or os.path.basename(p)[len('annotated-'):-len('.rtl.md')] in texts]
    m = parse_map(fs)
    rev = collections.defaultdict(collections.Counter)
    print('## lemma → more than one Hebrew')
    for lem in sorted(m):
        hs = collections.Counter()
        for (_, h), n in m[lem].items():
            hs[h] += n
            rev[h][lem] += n
        if len(hs) > 1:
            print(f'{lem}: ' + '; '.join(f'{h} ×{n}' for h, n in hs.most_common()))
    print('\n## one Hebrew ← more than one lemma')
    for h in sorted(rev):
        if len(rev[h]) > 1:
            print(f'{h}: ' + '; '.join(f'{x} ×{n}' for x, n in rev[h].most_common()))


def notes(key):
    """Reserved words with no licence at all ([]), in notes, intros and headings, outside backticks."""
    never = [p for p, a in RESERVED_H.items() if not a]
    d = os.path.join(HERE, _T[key][0])
    for f in sorted(glob.glob(os.path.join(d, '*.rtl.md'))):
        if f.endswith('translation.rtl.md'):
            continue
        for i, ln in enumerate(open(f, encoding='utf-8'), 1):
            if ln.startswith('> ') or 'מלים שמורות' in ln:
                continue
            h = strip(re.sub(r'`[^`]*`', ' ', ln))
            for p in never:
                m = re.search(p, h)
                if m:
                    print(f'{os.path.basename(f)}:{i}: "{m.group(0).strip()}" … {h[max(0, m.start() - 40):m.end() + 30].strip()}')


def selftest():
    S = [('ישועתי באה', 'x', False), ('לבך ינוח', 'li-nu-uḫ', True), ('תהילתך אזמר', '_ta-ni-da-ta-ša lu-az-mu-ur_', True),
         ('תהילתך', 'x', False), ('חסד', 'du-um-qí', True), ('רחם עליו', 're-e-mu', True), ('עוונותיו', 'ar-nu-šú', True),
         ('עוונותיו', 'gil-la-ti', False), ('טובל', 'x', True), ('מריבה', 'Ṣa-al-tum', True), ('המשפחה', 'x', True),
         ('כיפרתי את פי', 'ak-pu-ur pi-ia', True), ('צדיק', 'ki-nu-um', False), ('שבו בו', 'x', True), ('עולם', 'x', False),
         ('אתם שם', 'x', True), ('אהבה', 'ru-à-ma-am', True), ('קינות', 'qú-ba-am', True), ('כמקדש', 'a-a-ka-am', True), ('מלאכתה', 'ši-ip-ru-uš', True),
         ('חטאי', 'ḫi-ṭi', True), ('אשמתך', 'šèr-ta-ka', True), ('עונש', 'en-net-ta', True), ('עד מתי', 'a-⸢di⸣ ma-ti', True), ('גיבורה', 'qá-ra-at-tum', True),
         ('בחן', 'bi-ri', True), ('שב', 'ta-a-a-ra-at', True), ('ורוח־מגן', 'še-e-du-um', True), ('לריב', 'aš-šu-te-ṣí-i', True), ('הקדשה', 'qá-di-iš-tum', True), ('קדוש', 'el-lam', False), ('בקינה', '_du_{?}-_ma-mi_-⸢_iš_', True), ('שבור', '_ḫe-pí_', True), ('נהרה', 'na-me-er-tum', True), ('שרף', '_za-’-i_', True), ('שרף', 'x', False), ('מצריח', 'ú-šá-aṣ-rap', True), ('כבד', 'a-mu-ut', True), ('גורלו', '[_ši-im_ _ti-ša_!', True), ('חטא', 'i[ḫ-ta-ṭi]', True), ('יושר', '_eš-ru-tum_', True), ('להשליך', '_šu-ud-du-um_', True), ('התפלל', 'a-ka-ra-bu', True), ('לוח', 'DUB-pí', True), ('נחשו', 'MUŠ', True), ('בסוף', 'x', True), ('משני', 'x', True), ('מבול', 'a-bu-bi', True), ('שלום', 'šu-ul-mu-um', True)]
    bad = 0
    for h, t, ok in S:
        pr = []
        kt.check_reserved('AG', 'AGA.x', h, t + ' || ' + re.sub(r'[_\[\]]', '', t) + ' || ' + kt.atf_fold(t) + ' || ' + fold(t), pr)
        if (not pr) != ok:
            bad += 1
            print('FAIL', h, '|', t, pr)
    print(f'selftest: {len(S)} lines, {bad} failures')
    assert fold('_li-ns\u030c_') == 'linš'
    return not bad


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    ks = KEYS if len(a) > 1 and a[1] == 'all' else [a[1]] if len(a) > 1 else []
    if a[0] == 'verify':
        sys.exit(0 if all([verify(k, '--strict' in a) for k in ks if paths(k) or '--strict' in a]) else 1)
    if a[0] == 'build':
        sys.exit(0 if all([build(k) for k in ks]) else 1)
    if a[0] == 'fill':
        return [kt.fill(k) for k in ks]
    if a[0] == 'skel':
        return skel(a[1])
    if a[0] == 'data':
        return data(*a[1:5])
    if a[0] == 'pars':
        return kt.pars(*a[1:4])
    if a[0] == 'prec':
        for x in sorted(precedents()):
            if re.search(norm_lemma(a[1]), x):
                print(f'{x}: {prec_line(x, 12)}')
        return
    if a[0] == 'grep':
        kt.EXTRA_GREP, kt.EXTRA_GREP_AKK = [], []
        return [kt.grep(k, a[2]) for k in ks]
    if a[0] == 'lexmap':
        return lexmap(a[1:])
    if a[0] == 'notes':
        return [notes(k) for k in ks]
    if a[0] == 'selftest':
        sys.exit(0 if selftest() else 1)
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
