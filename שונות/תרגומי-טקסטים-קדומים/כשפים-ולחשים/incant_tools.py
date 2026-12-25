"""The pre-canonical Akkadian incantations (Round 12 run 6, 2026-12-23): 92 texts from SEAL, beside Maqlû; and three ritual
texts (Round 14 run 5, 2026-12-25; keys BM MA AK, each its own project): Bīt mēseri, Marduk's Address to the Demons, the akītu.

Built on ../הימנונות-ותפילות-אכדיים/hymn_tools.py (imported: its `verify`, `fill`, `lexmap`, `prec`, `notes`, and the
Akkadian gates it inherits from kings_tools.py), with Maqlû's incantation gates added (renderings.md §8, §12).
One project (2-הקסמים-הקדומים/), one key per theme, one file annotated-<KEY>.rtl.md per key; labels `<TEXT>.<label>`
(`DG1.4`); the clean translation (one file per project) prints the label only, under the text's heading.
The bases of BM, MA and AK are made by rites_base.py; for them `data` writes four files: --source (lines, lemmas, related lines with
their Hebrew), --precedents, --modern (the modern translations: opened last) and --for-blind (the reviewer's: no Hebrew at all).

Usage (python3 -I -B, from any directory):
  incant_tools.py select [NODES-DIR]        measure every pre-canonical incantation on SEAL and print the selection (the rule: SELECT).
  incant_tools.py base                      sources/SEAL/<FOLDER>/base/<TEXT>/base.tsv from the node-*.md files there (after a fetch).
  incant_tools.py skel KEY                  write annotated-<KEY>.rtl.md with every text and label (once, never over a file).
  incant_tools.py data KEY OUT-DIR          the translator's files: KEY--source.txt (precedents, lines, lemmas, related lines
                                            with their Hebrew) and, apart, KEY--english.txt (SEAL's English: opened last).
  incant_tools.py fill KEY | all            write the base transliteration into every `` `@` `` line.
  incant_tools.py verify KEY|all [--strict] coverage, transliteration, reserved words, traps, formulas, brackets, the clean text.
  incant_tools.py build                     translation.rtl.md (translation--head + translation--intro-<KEY> + the `>` lines).
  incant_tools.py formulas                  every formula of FORMULAS: its copies in the base, its copies in the Hebrew.
  incant_tools.py heb KEY                   the Hebrew alone (to read aloud).
  incant_tools.py prec '<lemma regex>' | lexmap [KEY…] | grep KEY|all '<regex>' | src '<regex>' | notes KEY|all | selftest
"""
import collections
import importlib.util
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))


def _load(name, *path):
    s = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *path))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


ht = _load('hymn_tools', 'הימנונות-ותפילות-אכדיים', 'hymn_tools.py')
kt, B, E, P, strip, FN, NIQQUD, fold = ht.kt, ht.B, ht.E, ht.P, ht.strip, ht.FN, ht.NIQQUD, ht.fold

PROJ = '2-הקסמים-הקדומים'
FOLDER = 'Incantations--pre-canonical'
SRC = os.path.join(ROOT, 'sources', 'SEAL', FOLDER)
# key: (Hebrew theme, [SEAL nodes in reading order]); the text's code is the key + its place (DG1, DG2 …)
TEXTS = {
    'BR': ('הלידה', '7061 7054 7056 7059 7218 7063 7217 7058'),
    'BB': ('התינוק הבוכה', '7049 26519 7051 7053 7052'),
    'LM': ('למשתו ובנות־הרוח', '7131 7134 7224 7225 7135 7188'),
    'EE': ('העין הרעה', '7221 7102 7106 7105'),
    'DG': ('הכלב הנושך', '7082 7098 7081 7083 7094 7087 7084'),
    'SC': ('העקרב', '7171 7165 27568 27569 7175 13429 13484 7172 7604 7167'),
    'SN': ('הנחש', '7176 7180 7179'),
    'WM': ('זבוב, תולעת ועלוקה', '7109 7108 7174 7193 7192 7153'),
    'GA': ('הלב והבטן', '7117 7124 7125 7065 7216 7070 7069 7068 7067 7120 7112 7116'),
    'DS': ('מחלות ושדים', '7075 7076 7078 7077 7160 7074 7071 7072 7080 7154 7155 7184 7209 26467'),
    'FH': ('השדה, העדר והבית', '7115 7223 7222 7114 7157'),
    'AN': ('הכעס, המשפט והמכשפה', '7045 7046 7186 7187 7129 7190 7191 7158 26866 7210 7038 7169'),
}
KEYS = list(TEXTS)
CODE = {n: f'{k}{i}' for k, (_, ns) in TEXTS.items() for i, n in enumerate(ns.split(), 1)}   # node -> text code
NODE = {c: n for n, c in CODE.items()}
WITNESSED = {'7210', '7117', '7191', '7116'}     # pages with several witnesses: seal_base.py joins them
LEAD = {'7117': 'B'}

# key: (project folder, theme, [(text, base folder under sources/, English title)]) – Round 14 run 5
BMT = ['the watches of the night', 'Lugalgirra, firmly founded', 'the fourteen standards', 'the lifted arms', 'the seven sages', 'the seven days',
       'the seven of tamarisk', 'the seven standards of gypsum', 'the figures of clay', 'the dogs', 'the goat', 'the watch of day and night',
       'Nuska in the night', 'the slaughter of the evil', 'the ritual']
MORE = {
    'BM': ('3-בית-מסרי', 'בית מסרי', [(f'BM{i}', f'eBL-fragmentarium/Bit-meseri/base/BM{i}', t) for i, t in enumerate(BMT, 1)]),
    'MA': ('4-פניית-מרדוך-לשדים', 'פניית מרדוך לשדים', [('MA', 'eBL/Marduks-Address-SB', "Marduk's Address to the Demons")]),
    'AK': ('5-טקס-האכיתו', 'טקס האכיתו', [('AK', 'SEAL/Akitu-Ritual/base', 'the akītu ritual of Babylon')]),
}
OLD = list(TEXTS)                        # the keys of project 2
KEYS += list(MORE)

ht.HERE = kt.HERE = HERE
ht.AKK = [c for c in ht.AKK if c != os.path.basename(HERE)] + ['הימנונות-ותפילות-אכדיים']   # `prec`, related lines: this corpus is added by HERE
ht._T.clear()
kt.PROJECTS.clear()
for _k, (_h, _ns) in TEXTS.items():
    _t = [(CODE[n], f'SEAL/{FOLDER}/base/{CODE[n]}', f'SEAL {n}') for n in _ns.split()]
    ht._T[_k] = (PROJ, _t)
    kt.PROJECTS[_k] = dict(dir=PROJ, annotated=[f'annotated-{_k}.rtl.md'], base='tsv', texts=_t)
for _k, (_d, _h, _t) in MORE.items():
    ht._T[_k] = (_d, _t)
    kt.PROJECTS[_k] = dict(dir=_d, annotated=[f'annotated-{_k}.rtl.md'], base='tsv', texts=_t)
ht.EBL.clear()
ht.EBL['MA'] = 'Marduks-Address-SB'
if not os.path.exists(os.path.join(kt.SRC, 'eBL', ht.EBL['MA'], 'base.tsv')) and os.path.exists(os.path.join(kt.SRC, 'eBL', ht.EBL['MA'], '_raw', 'chapter-display.json')):
    ht.ebl_base('MA')
ht.KEYS[:] = KEYS
ht.KEY_OF.clear()
ht.KEY_OF.update({c: k for k, (_, t) in ht._T.items() for c, _, _ in t})

# ---- the selection (guidelines §1: very short or badly damaged texts are never interesting)
SELECT = dict(words=20, share=70, akkadian=50)   # readable words; % of the words that are readable; % of them Akkadian


# ---- gates: the hymns' (inherited) + Maqlû's, licensed by the transliteration, its folded form and SEAL's lemmas
R = dict(ht.RESERVED_H)
for _k in list(R):
    if '(אוב|' in _k or 'את מי אשלח' in _k or _k == B + P + r'(נביא|נביאים|נבואה|ניבא)' + E:
        del R[_k]
R.update({
    B + P + r'(אוב|אובות|ידעוני|ידעונים|מעונן|תרפים|עזאזל|שעיר|שעירים|סוטה)' + E: [],
    B + P + r'(נביא|נביאים|נבואה|ניבא)' + E: [],
    r'ילך לנו|מי ילך': [],
    r'את מי אשלח': [r'mannam lušpur|mannam lušpuram|mannam.*lušpur|mannam luwa|ma-na-?m? lá-áš-pur|mannam lašpur|manam lašpur|šapāru'],   # Isa 6:8, word by word
    B + P + r'(כשף|כשפים|כשפיה|כשפיו|כשפי|מכשף|מכשפה|מכשפת|מכשפים|מכשפות|כישוף|כישף|כישפה|מכושף)' + E: [r'kaš+[aā]p|kiš+?p|kišip|kušāp|uš₇|uš₁₁|ki-iš-p'],
    B + P + r'(קסם|קסמים|קסמי|קסמו|קסמה|קסמך|קסמת|קוסם)' + E: [r'šipt|šipat|šipāt|ši-ip-t|ší-ip-t|ší-pá-at|én|TU₆|tu₆|tuen|tu\.en|en\.?nu|ni-?i?n-nu|nin?\.nu|en-n[ei]-nu|in-ne-nu|nam-šub'],
    B + P + r'(לחש|לחשים|לחשו|לחשה|לחשי|מלחש|מלחשת|מלחשים|לוחש)' + E: [r'\btû\b|tu₆|TU₆|\btu\b|⌈tu⌉|tu-en|tu-un|tuen|mašmaš|t[uū]\b|tê\b|tu-ú|te-e|ti-i'],
    B + P + r'(אשף|אשפים|אשפות|אשפית)' + E: [r'uš-ša-[ap]|[aā]šip|a-ši-p|wāšip|išippu|wašāp|ušap'],
    B + P + r'(חובר|חבר)' + E: [r'tapp|ibr'],
    B + P + r'(לילית)' + E: [],
    B + P + r'(פשר|פושר|פתר|פותר)' + E: [],
    B + P + r'(מרים|המרים)' + E: [],
    B + P + r'(שד|שדים|השד|שדי|שדיה)' + E: [r'tul|še-e-du-?u|zīz|serret|ṣirt|irt'],
    B + P + r'(תמורה|תמורת)' + E: [r'pūḫ|nigsagil|dinān'],
    B + P + r'(גפרית)' + E: [r'kibrīt'],
    # the Bible's own words for this corpus's subjects: the apparatus only
    B + P + r'(גולם|גלמי|רוקם|רוקמתי|תחתיות)' + E: [],                                   # Ps 139 (the child in the dark)
    B + P + r'(צרעת|שחין|אבעבועות|קטב|רשף|שחפת|קדחת|ירקון|מגפה|נגף)' + E: [r'awurriq|amurriq|a-wu-ri|a-mu-ri|SIG₇|urīq'],   # Exod 9, Lev 13, Deut 28, Ps 91
    r'נחש הנחושת|נחש שרף|משבר': [],                                                      # Num 21; 2 Kgs 19:3
})
_ADD = {   # licences of the inherited gates on this corpus's words and spellings
    '(נחש|': [r'ṣ[eē]r+|MUŠ|muš|bašm|mušḫuš|šibb|ni-ra|nirāḫ|ni-ra-aḫ'],
    '(זרע|': [r'z[eē]r|n[iī]l|ni-il-|ni-i-il'],
    '(מלאכה|': [r'šipr'],
    '(נהר|': [r'ÍD|n[aā]r|na-a?-r|íd|Idiglat|IDIGNA|u₄?-la-a|Ulāya|Araḫt'],
    '(קדוש|': [r'qadišt|qá-di-iš'],
    '(רחם|': [r'[šs]as+[uū]r|ša-sú-ra|ša-sú-ur|šà-sú|rēmu|re-mi|re-e-mi|ARḪUŠ|r[ēe]m'],
    '(ברך|': [r'birk|bi-ir-k|bi-ir-ki|bu-ur-k|kar[aā]b|ik-?ri-?b'],
}
for _f, _l in _ADD.items():
    for _k in [k for k in R if _f in k]:
        R[_k] = R[_k] + _l
for _k in [k for k in R if '(שיר|שירי|' in k]:               # `הכשיר` "made ready" is not ה־כ־שיר (BR2)
    R[_k.replace('(שיר|שירי|', '(?<!הכ)(שיר|שירי|')] = R.pop(_k)
for _k in [k for k in R if '(לוח|לוחות|' in k]:              # `השלוח` "the envoy" is not ה־ש־לוח (SC6)
    R[_k.replace('(לוח|לוחות|', '(?<!הש)(לוח|לוחות|')] = R.pop(_k)
for _k in [k for k in R if '(דוד|דודי|' in k]:                # `מדודים` "measured" (GA8)
    R[_k.replace('(דוד|דודי|', '(?<!מ)(דוד|דודי|')] = R.pop(_k)
for _k in [k for k in R if '|בראו|' in k]:                    # `בראותו` "when he saw" (FH1)
    R[_k.replace('|בראו|', '|בראו(?!ת)|')] = R.pop(_k)
for _f, _l in {'(השליך|': r'liddi|di-ší-im|dí-ší|\bi-di\b', '(בור|': r'ši-it-pi|šitp', '(ראם|': r'ri-mi-ni|ri-mi', '(טוב|': r'sa₆', 'קרא|קורא': r'i-si-ma'}.items():
    for _k in [k for k in R if _f in k]:
        R[_k] = R[_k] + [_l]
for _k in [k for k in R if 'שוב' + E in k and 'ישובו' in k]:   # Sumerian *gi₄* (BR8)
    R[_k] = R[_k] + [r'gi₄']
for _k in KEYS:
    kt.RESERVED[_k] = R
    kt.FORMULAS[_k] = []
R5 = dict(R)                             # Round 14 run 5: renderings.md §13.4
R5.update({
    B + P + r'(כפורת|פרוכת|(?<!מ)קודש|קדושים|מקטרת הסמים|איש עתי|ארץ גזרה|מחנה)' + E: [],                     # Lev 16
    r'קודש הקודשים|יום הכיפורים|כוהן גדול|הכוהן הגדול|האח הגדול|ראש השנה|מלך המשיח': [],
    B + P + r'(מסכן|אביון|אביונים)' + E: [r'muškēn|lapn|l[aā]pn'],
})
for _f, _l in {'(צלם|': [r'\bNU\b|NU-MEŠ|alan'], '(מלאכה|': [r'\bKIN\b|KIN-'], '(משפט|': [r'šip-ṭ|šipṭ'], '|נהרה)': [r'zálag|namirt|nam[iā]r'], '|נהרה|': [r'zálag|namirt|nam[iā]r'], 'הפיץ': [r'sap[aā]ḫ|sa-pa-ḫ'], '(מרים|': [r'dek|naš|íl'], '(מבול|': [r'ab[uū]b'], '(ברך|': [r'kārib|kar[aā]b'], '(קסם|': [r'en₂|EN₂|ÉN|šipt'], '(טיט|': [r'\bIM\b|IM\.GI₆|ṭi-i?-id|ṭiṭ|ṭīd'], 'תחנון': [r'tes₂-li|teslīt|a-ra-zu|a-ra-'], '(טוב|': [r'DUG₃|sag₉|sig₅|SIG₅'], '(חסד|': [r'sig₅|SIG₅|dam[qi]|dum'], '(גן|': [r'LAMA₃|LAMMA|ALAD|lama[₂₃]?|lamass|udug sig₅'], '(מגן|': [r'LAMA₃|LAMMA|ALAD|lama[₂₃]?|lamass|udug sig₅']}.items():
    for _k in [k for k in R5 if _f in k]:                     # logograms of BM (translator 1's report)
        R5[_k] = R5[_k] + _l
for _k in MORE:
    kt.RESERVED[_k] = R5
ht.RESERVED_H.clear()
ht.RESERVED_H.update(R)      # `notes` reads it

kt.TRAPS.update({
    'גולה': ('Gula (גּוּלָה; "exile")', r'[Gg]u-la'), 'אלו': ('the *alû* demon (אַלּוּ)', r'a-lu-ú|\ba-la-a'),
    'גלו': ('the *gallû* demon (גַּלּוּ)', r'gal-l'), 'שכן': ('Šakkan (שַׁכַּן; "neighbour")', r'[Šš]a-?a?k-ka-|GÌR|Šákkan|Šakkan|Sumuqan|Su-mu-q'),
    'גירה': ('Girra (גִּירָה; "cud")', r'[Gg]i-?ra|GIBIL|BIL\.GI'), 'חלב': ('*šizbu* חָלָב / *lipû* חֵלֶב', r'ši-iz-b|li-pi|li-pa|GA\b|Ì\.UDU'),
    'אט': ('*eṭemmu* (אִט; "slowly")', r'e-ṭe-em|GIDIM'), 'גלה': ('Gula', r'[Gg]u-la'),
    'דמו': ('Damu (דָּמוּ; "his blood")', r'\bDa-?₇?\(?U?D?\)?-?mu|\{d\}Da'), 'אולי': ('the river Ulāya (אוּלַי; "perhaps")', r'[ÚúUu]₂?-la-a'),
    'סיכתו': ('*sikkatu* (סִיכַּתּוּ; "his pin")', r'si-(ik-)?ka|gag'), 'מרחו': ('*merḫu* (מֶרְחוּ; "they smeared")', r'm[ei]-e?r-ḫ'), 'שוינו': ('*šawinu* (שַׁוִינוּ)', r'ša-wi'),
    'אשו': ('the disease *ašû* (אַשּׁוּ; "his fire")', r'a-šu-|a-ša-'),
    'ציר': ('*ṣerru* "door pivot" (צִיר)', r'ṣ[eé]-e?r'), 'ארה': ('Erra (אֶרָּה)', r'Èr-ra|Er-ra'),
})
kt.TRAPS.update({                        # Round 14 run 5: renderings.md §13.1, §13.4
    'בל': ('Bēl (בֵּל; "not")', r'[Bb]ēl|\{d\}EN\b|\{d\}en\b'), 'נבו': ('Nabû (נָבוּ; "they prophesied")', r'[Nn]ab[uû]|\{d\}AG|\{d\}ag|\{d\}na-bi'),
    'כוסו': ('Kusu (כּוּסוּ; "his cup")', r'[Kk]u₃?-su₁?₃|[Kk][uù]su'), 'בידו': ('Bidu (בִּידוּ; "in his hand")', r'[Bb]i-du|[Bb]idu|NE\.DU|ne-du'),
    'אישום': ('Išum (אִישׁוּם; "indictment")', r'[Ii]-šum|[Ii]šum'), 'כיש': ('Kiš (כִּישׁ)', r'ki-ši|kiš\{ki\}'), 'ינסח': ('*nasāḫu* (יִנְסַח; "will draft")', r'is-?s[uû][hḫ]|issu[hḫ]|zi-zi'),
    'ינסחו': ('*nasāḫu* (יִנְסְחוּ; "will draft it")', r'is-?s[uû][hḫ]|issu[hḫ]|zi-zi'), 'צלמי': ('*ṣalmu* (צַלְמֵי; "photograph!")', r'NU|ṣa-?lam|alan'),
})

# ---- formulas (renderings.md §12.3): (key, regex on the folded base line, regex on the bare Hebrew, what)
FORMULAS = [
    ('own', r'\b(ul|ula|la|ulnu) i+[aā]?at+[iu]', r'אינו שלי', '*šiptum ul yattum* `הקסם אינו שלי:`'),
    ('conj', r'\but+am+ik', r'השבעתי(ך|כם|כן|ו| אתכם)|השביע אתכם', '*utammīka* `השבעתיך`'),
    ('sworn', r'\btamuati', r'מושבעת את', '*tamuʾāti* `מושבעת את`'),
    ('whom', r'\bman+am?e? ?:? ?l[ua] ?[uš]?š?pur', r'את מי אשלח', '*mannam lušpur* `את מי אשלח`'),
    ('seven', r'\b(sebe|sibi|sebet|sibit|siba|seba)t?+ (u )?(sebe|sibi|sebet|sibit|siba|seba)|7 (u )?7', r'שבע ושבע', '*sebe u sebe* `שבע ושבע`'),
    ('rubric', r'\bka\.?inim', r'נוסח', 'KA.INIM.MA `נוסח`'),
    ('tuen', r'^(tu₆?|t\[?u₆\]?)? ?[eé]?n?[- ]?[eé]?n+[eé]?(in)?nur[aiu]$', r'(לחש, )?קסם, אנורו|…', 'TU₆ ÉN É.NU.RU `לחש, קסם, אֵנוּרוּ.`'),
]


# ---- the base
def _norm_label(s):
    return re.sub(r'\s+', '', s.replace('’', "'").replace('ʼ', "'").replace('′', "'"))


def rows_of(node, md):
    """[(label, transliteration, lemmas)] of a SEAL page (seal2md.py's Markdown). A continuation (`↳`): in a bilingual the
    Akkadian, joined `Sum. ‖ Akk.`; else the rest of the line. A numbered line that SEAL set as a separator is a line."""
    if node in WITNESSED:
        sb = _load('seal_base', 'tools', 'seal_base.py')
        return [(r['raw'], r['tr'], r['lem']) for r in sb.seal(md, LEAD.get(node))[0]]
    body = open(md, encoding='utf-8').read().split('\n## Text', 1)[1].split('\n## Translation', 1)[0]
    rows, sec, pre = [], '', False
    for ln in body.splitlines():
        ln = unicodedata.normalize('NFC', ln)
        m = re.match(r'^\*\*([^*]+)\*\*\s?(.*)$', ln) or re.match(r"^- ((?:\d+)['’]?) (.*[a-zš].*)$", ln)
        if m:
            lab, t = m.group(1).strip(), m.group(2).strip()
            k = re.match(r"^(\d+['’]?) (.+)$", lab)
            if k and not re.match(r"^[–-]", k.group(2)):        # "**17 ka-inim-ma …** ka-inim-ma …": the label swallowed the line
                lab = k.group(1)
            if lab in ('Lo.', 'Left'):                          # "**Lo.** Ed.", "**Left** Edge": a heading
                continue
            if not re.sub(r'[|\s:.\[\]()]', '', t):             # nothing on the line
                t = '[...]'
            rows.append([_norm_label(lab), t.lstrip('| ').strip(), '', sec])
            pre = True
            continue
        s = ln.strip()
        if s.startswith('↳') and rows:
            s = s[1:].strip()
            if re.sub(r'[-\s]', '', s):
                rows[-1][1] += (' ‖ ' if not s.startswith('/') else ' ') + s
        elif s.startswith('lemmas:') and rows and pre:
            rows[-1][2] = (rows[-1][2] + '; ' + s[7:].strip()).lstrip('; ')
        elif s.startswith('- '):
            c = re.match(r"- col\.? ?([ivx]+)", s, re.I)
            sec = c.group(1).lower() if c else sec
    seen, out = collections.Counter(r[0] for r in rows), []
    cnt = collections.Counter()
    for lab, t, lem, sec in rows:
        if seen[lab] > 1 or lab.startswith('['):                # repeated or lost numbers: the column, else a running letter
            stem = 'x' if lab.startswith('[') else lab
            cnt[stem] += 1
            lab = sec + lab if sec and stem != 'x' else f'{stem}{chr(96 + cnt[stem])}'
        out.append((lab, re.sub(r'\s+', ' ', t), lem))
    assert len({r[0] for r in out}) == len(out), (node, [r[0] for r in out])
    return out


def base():
    n = 0
    for node, c in CODE.items():
        rows = rows_of(node, os.path.join(SRC, f'node-{node}.md'))
        d = os.path.join(SRC, 'base', c)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'base.tsv'), 'w', encoding='utf-8') as f:
            f.writelines('\t'.join([a, b.replace('\t', ' '), l.replace('\t', ' '), '']) + '\n' for a, b, l in rows)
        n += len(rows)
    print(f'{len(CODE)} texts, {n} lines in {os.path.relpath(SRC, ROOT)}/base/')


def title(node):
    return re.match(r'# (.*?) \|', open(os.path.join(SRC, f'node-{node}.md'), encoding='utf-8').readline()).group(1)


# ---- the selection: measured on SEAL's pages
def measure(rows):
    readable = lost = akk = lines = 0
    for r in rows:
        depth, any_ = 0, False
        for w in unicodedata.normalize('NFC', r[1]).replace('…', '...').replace('_ _', '_ _').split():
            inside = outside = x = 0
            for s in re.split(r'(\[|\]|-|\.\.\.)', w.replace('_', '')):
                if s in '[]' and s:
                    depth = s == '['
                elif s == '...':
                    x += 2
                elif s and s != '-':
                    c = re.sub(r'[⌈⌉⸢⸣?!()<>{}.,:]', '', s)
                    if re.fullmatch(r'[xX]+', c):
                        x += 1
                    elif c and depth:
                        inside += 1
                    elif c:
                        outside += 1
            if outside > inside and x <= outside:
                readable, any_ = readable + 1, True
                akk += '_' in w
            elif inside or x:
                lost, any_ = lost + 1, True
        lines += any_
    return lines, readable, round(100 * readable / (readable + lost)) if readable + lost else 0, round(100 * akk / readable) if readable else 0


def select(d):
    out = []
    for f in sorted(os.listdir(d)):
        m = re.match(r'(?:node-)?(\d+)\.md$', f)
        if m:
            s = open(os.path.join(d, f), encoding='utf-8').read()
            body = s.split('\n## Text', 1)[1].split('\n## Translation', 1)[0]
            rows = [(0, x) for x in re.findall(r'(?m)^\*\*[^*]+\*\*\s?(.*)$', body)]
            cont = [(0, x) for x in re.findall(r'(?m)^\s+↳ (.*)$', body)]
            li, w, sh, ak = measure(cont if len(cont) >= 15 else rows)      # a bilingual: its Akkadian
            ok = w >= SELECT['words'] and sh >= SELECT['share'] and ak >= SELECT['akkadian']
            out.append((ok, m.group(1), re.match(r'# (.*?) \|', s).group(1), li, w, sh, ak))
    for o in sorted(out, key=lambda o: (not o[0], -o[4])):
        print('\t'.join(map(str, o)))
    print(f'selected {sum(o[0] for o in out)} of {len(out)}')


# ---- the translator's files
def modern(key):
    """The modern translations of a key of MORE: opened only after one's own Hebrew."""
    src = kt.SRC
    if key == 'BM':        # eBL has English for two tablets only (IM 77046; the colophons)
        d = json.load(open(os.path.join(src, 'eBL-fragmentarium', 'Bit-meseri', 'IM.77046.json'), encoding='utf-8'))
        return "eBL's English of the Uruk tablet IM 77046 (BM5, BM7-BM9, BM13, BM14); the other tablets have no modern translation here.\n\n" + d['atf']
    if key == 'AK':
        out = ["SEAL's English of the four tablets (by tablet and column), then Thureau-Dangin's French of 1921 (OCR, transliteration and translation mixed; his numbers are ours)."]
        rb = _load('rites_base', os.path.basename(HERE), 'rites_base.py')
        sm = rb._seal2md()
        for t, n in rb.NODES.items():
            s = open(os.path.join(rb.SEAL, f'node-{n}.html'), encoding='utf-8').read()
            a = s.index('field--name-field-translation')
            out.append(f'\n## {t}\n' + (sm.block_text(re.sub(r'\s+', ' ', s[a:a + 60000]).split('<table', 1)[0]) if t != 'D114' else '(SEAL has none)'))
        o = open(rb.RACC, encoding='utf-8').read().splitlines()
        out.append('\n## Thureau-Dangin 1921\n' + '\n'.join(x for x in o[6540:8420] if x.strip()))
        return '\n'.join(out)


def data_more(key, outdir):
    os.makedirs(outdir, exist_ok=True)
    p = os.path.join(outdir, key)
    order, res = kt.tsv_all(key)
    if key == 'MA':
        ht.ebl_data('MA', order[0], order[-1], p)
        os.replace(p + '--english.txt', p + '--modern.txt')
    wit = {}
    if key == 'BM':
        cur = None
        for ln in open(os.path.join(kt.SRC, 'eBL-fragmentarium', 'Bit-meseri', 'witnesses.txt'), encoding='utf-8'):
            if ln.startswith('## '):
                cur = ln[3:].split()[0]
                wit[cur] = [ln[3 + len(cur):].strip()]
            elif ln.startswith('  '):
                wit[cur].append('  ' + ln.strip())
    lems, S, L = collections.Counter(), [], []
    for k in order:
        lem = re.sub(r'(?:^|; )[^=;]+ = (?:ina|ana|u|ša|lā|ul|kīma|itti|anāku) I "[^"]*"', '', res[k]['lem']).lstrip('; ').replace(' ""', '')
        head = [f'## {k}' + (f'  ({res[k]["trn"]})' if key == 'AK' else ''), res[k]['T']] + (['lemmas: ' + lem] if lem else []) + [w for w in wit.get(k, []) if w]
        L += head + ['']
        S += head + [f'  = {pl}: `{t}` → {h}' for _, pl, t, h in ht.related(res[k]['T'], k)] + ['']
        lems.update((x, g) for x, g in re.findall(r'= ([^"]+?) "([^"]*)"', res[k]['lem']) if ht.norm_lemma(x) not in ht.STOP)
    open(p + '--for-blind.txt', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    if key != 'MA':
        open(p + '--source.txt', 'w', encoding='utf-8').write('\n'.join(S) + '\n')
        open(p + '--precedents.txt', 'w', encoding='utf-8').write('# PRECEDENTS: what the finished Akkadian corpora wrote for each lemma (counts per corpus; "–" = new)\n\n' + '\n'.join(
            f'- {x} "{g}" ×{n}: {ht.prec_line(x, 5) or "–"}' for (x, g), n in sorted(lems.items(), key=lambda z: ht.norm_lemma(z[0][0]))) + '\n')
        open(p + '--modern.txt', 'w', encoding='utf-8').write(modern(key) + '\n')
    print(f'{p}: {len(order)} lines, {len(lems)} lemmas')


def data(key, outdir):
    if key in MORE:
        return data_more(key, outdir)
    os.makedirs(outdir, exist_ok=True)
    p = os.path.join(outdir, f'{key}--source.txt')
    order, _ = kt.tsv_all(key)
    ht.kt.tsv_data(key, order[0], order[-1], p)
    lems = collections.Counter()
    _, res = kt.tsv_all(key)
    for k in order:
        for x, g in re.findall(r'= ([^"]+?) ?"([^"]*)"', res[k]['lem']):
            if ht.norm_lemma(x) not in ht.STOP:
                lems[(x, g)] += 1
    L = ['# PRECEDENTS: the Hebrew that the finished Akkadian corpora gave each lemma (from their פירוק bullets, with counts per',
         '# corpus; senses and inflected forms mixed in). They say where to look; renderings.md binds. "–" = new to the folder.', '']
    L += [f'- *{x}* "{g}" ×{n}: {ht.prec_line(x) or "–"}' for (x, g), n in sorted(lems.items(), key=lambda z: ht.norm_lemma(z[0][0]))]
    s = open(p, encoding='utf-8').read()
    s = re.sub(r"# Translator data.*?\n(?=# )", '', s, flags=re.S)
    for c in [c for c, _, _ in ht._T[key][1]]:
        s = s.replace(f'# {c}: SEAL {NODE[c]} – base', f'# {c}: {title(NODE[c])} (SEAL {NODE[c]}) – base')
    open(p, 'w', encoding='utf-8').write('\n'.join(L) + '\n\n' + s)
    with open(os.path.join(outdir, f'{key}--english.txt'), 'w', encoding='utf-8') as f:
        f.write("SEAL's English (rank 3). Open it only after your own Hebrew of the text is on disk.\n")
        for c, _, _ in ht._T[key][1]:
            m = open(os.path.join(SRC, f'node-{NODE[c]}.md'), encoding='utf-8').read()
            t = m.split('\n## Translation', 1)[1].split('\n## Notes', 1)[0] if '\n## Translation' in m else '\n(SEAL has no English for this text)'
            f.write(f'\n# {c}: {title(NODE[c])}\n' + re.sub(r'<[^>]*>', '', t, flags=re.S).strip().replace('Translation\n', '', 1) + '\n')
    print(p)


def skel(key):
    p = os.path.join(HERE, dir_of(key), f'annotated-{key}.rtl.md')
    if os.path.exists(p):
        sys.exit(f'{p} exists')
    order, res = kt.tsv_all(key)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(f'# {TEXTS[key][0] if key in TEXTS else MORE[key][1]} – תרגום מוער\n\n---\n')
        cur = None
        for k in order:
            c = k.split('.')[0]
            if c != cur:
                f.write(f'\n## {c}: [כותרת] ({title(NODE[c])})\n<!-- תת־כותרת: … -->\n\n' if c in NODE else f'\n## {c}: [כותרת]\n<!-- תת־כותרת: … -->\n\n')
                cur = c
            f.write(f'### {k}\n`@`\n> טרם תורגם\n\n')
    print(p)


# ---- verify and build (one clean file for all the keys)
def dir_of(key):
    return MORE[key][0] if key in MORE else PROJ


def present():
    return [k for k in KEYS if os.path.exists(os.path.join(HERE, dir_of(k), f'annotated-{k}.rtl.md'))]


def _marker(k):
    return f'<!-- key: {k} -->'


_cur = [None]


def _lines_of_key(path):
    s = open(path, encoding='utf-8').read()
    m = re.search(re.escape(_marker(_cur[0])) + r'(.*?)(?=<!-- key: |\n---\n\n\[\^|\Z)', s, re.S)
    return [(a, FN.sub('', h).rstrip()) for a, h in re.findall(r'(?m)^\*\*([^*]+)\*\* (.*)$', m.group(1))] if m else []


kt.translation_lines = _lines_of_key


def check_formulas(key):
    bad = []
    order, ent = kt.parse_annotated(ht.paths(key), [])
    src = dict(kt.base_lines(key))
    for k in order:
        if len(ent[k]['heb']) != 1 or 'טרם תורגם' in ent[k]['heb'][0]:
            continue
        t, h = fold(src.get(k, '')), re.sub(r'[\[\]⟨⟩"?*(){}]', '', strip(FN.sub('', ent[k]['heb'][0]))).strip()
        for _, rx, hrx, what in FORMULAS:
            if re.search(rx, t) and not re.search(hrx, h):
                bad.append(f'{k}: formula {what}: expected /{hrx}/ in "{ent[k]["heb"][0]}"')
    return bad


# words that the reviewers and the last reader of Round 14 run 5 heard as other words when bare: vocalize them, or take another word
MISHEARD = re.compile(r'(?<![א-ת֑-ׇ])(ו?נוצר|ו?בכירה|ישנו|ישנם|[והל]?טבח(?! אותם)|והטבח|תומר|השביע|פיה|שערכם|בצל|בשביל|במהלך|הכפות|מחוצים|ש?באלות|קרצים|כובס|גורש|ו?בשמים(?= ו?ברוש)|לבנה|המדבר|איבדתי|גזרתם|'
                      r'דמעותי[א-ת]* (?:לא )?הלכו|[בה]קשר|שום(?! דבר)|בדבר|מוסרת|משונה|תשקיע|מי (?:הים|הנהר|באר|ידי)|אף [ית]לטף|כאחד הלילות|מלווה ומלווה)(?![֑-ׇא-ת])')


def verify(key, strict=False):
    _cur[0] = key
    ok = kt.verify(key, strict)
    bad = [b for b in ht.form_checks(key)             # a line that is a list of gods: its names are vocalized (DS6, DS7)
           if not (m := re.search(r'(\d+) of (\d+) words vocalized', b)) or int(m.group(1)) > 0.85 * int(m.group(2))
           and dict(kt.base_lines(key))[b.split(':')[0]].count('{d}') < 3] + check_formulas(key)
    for p in ht.paths(key):
        s = open(p, encoding='utf-8').read()
        if strict and re.search(r'\[כותרת\]|<!-- תת־כותרת: … -->', s):
            bad.append(f'{key}: a text without its heading or sub-heading')
    _, ent = kt.parse_annotated(ht.paths(key), [])
    for k, e in ent.items():
        for m in MISHEARD.finditer((e['heb'] or [''])[0].replace('[', '').replace(']', '')):
            bad.append(f'{k}: "{m.group(1)}" is heard as another word (MISHEARD): vocalize it or take another word')
    for b in bad:
        print('  - ' + b)
    print(f'{key}: form and formula checks ' + ('OK' if not bad else f'{len(bad)} problem(s)'))
    return ok and not bad


def build(d=None):
    if d is None:
        return all([build(x) for x in dict.fromkeys(dir_of(k) for k in present())])
    keys = [k for k in present() if dir_of(k) == d]
    d = os.path.join(HERE, d)
    out = ['<!--\nGENERATED FILE. Do not edit by hand.\nBuilt by ../incant_tools.py build from translation--head.rtl.md, translation--intro-<KEY>.rtl.md and the\n'
           'annotated-<KEY>.rtl.md `>` lines (headings = the `## ` lines; footnotes = the `הערת שוליים` bullets).\n-->\n',
           open(os.path.join(d, 'translation--head.rtl.md'), encoding='utf-8').read().rstrip('\n')]
    notes, n = [], 0
    for key in keys:
        _, ent = kt.parse_annotated(ht.paths(key), [])
        intro = os.path.join(d, f'translation--intro-{key}.rtl.md')
        out.append(f'\n{_marker(key)}\n' + (f'\n# {TEXTS[key][0]}\n' if key in TEXTS else ''))
        if os.path.exists(intro):
            out.append(open(intro, encoding='utf-8').read().strip('\n'))
        for p in ht.paths(key):
            for ln in open(p, encoding='utf-8'):
                ln = ln.rstrip('\n')
                if ln.startswith('## '):
                    out.append('\n' + re.sub(r'^## (MA|AK): ', '## ', ln) + '\n')          # with the text's code: the intros refer to it
                elif ln.startswith('<!-- תת־כותרת: '):
                    out.append('*' + ln[len('<!-- תת־כותרת: '):-4].strip() + '*\n')
                elif re.match(r'^### (\S+)\s*$', ln) and ln[4:].strip() in ent:
                    k = ln[4:].strip()
                    ref = ''
                    if ent[k]['fn']:
                        n += 1
                        ref = f'[^{n}]'
                        notes.append(f'[^{n}]: {ent[k]["fn"]}')
                    out.append(f'**{k.split(".", 1)[1]}** {ent[k]["heb"][0]}{ref}  ')
    text = '\n'.join(out) + '\n' + ('\n---\n\n' + '\n\n'.join(notes) + '\n' if notes else '')
    open(os.path.join(d, 'translation.rtl.md'), 'w', encoding='utf-8').write(text)
    print(f'{os.path.basename(d)}/translation.rtl.md: {len(keys)} key(s), {n} footnotes')
    return all([verify(k) for k in keys])


def formulas():
    for name, rx, hrx, what in FORMULAS:
        tot, hebs = 0, collections.Counter()
        for key in KEYS:
            heb = kt.et_hebrew(key) if key in present() else {}
            for k, t in kt.base_lines(key):
                if re.search(rx, fold(t)):
                    tot += 1
                    hebs[re.sub(r'[\[\]?*]', '', strip(heb.get(k) or '(not drafted)'))] += 1
        print(f'## {what}: {tot} copies')
        for h, n in hebs.most_common():
            print(f'  {n} × {h}')


def src(rx):
    for key in KEYS:
        heb = kt.et_hebrew(key) if key in present() else {}
        _, res = kt.tsv_all(key)
        for k, t in kt.base_lines(key):
            if re.search(rx, unicodedata.normalize('NFC', t)) or re.search(rx, fold(t)) or re.search(rx, unicodedata.normalize('NFC', res[k]['lem'])):
                print(f'{k}\t{t.replace("_", "")}\t{heb.get(k) or ""}')


def selftest():
    S = [('את מי אשלח', 'ma-an-nam lu-uš-pu-ur', True), ('את מי אשלח', 'x', False), ('קסם', 'ši-ip-tum', True), ('קסם', 'x', False),
         ('לחש', 'tu-en-ni-in-nu-ri', True), ('מכשפה', 'ka-aš-ša-ap-tim', True), ('מכשפה', 'x', False), ('זרעו', 'ni-il-šu', True),
         ('עולם', 'x', False), ('לילית', 'li-li-tum', False), ('נחש', 'ṣe-ru-um', True), ('שבו', 'x', True), ('בטן', 'x', True), ('שדה', 'x', True), ('רחם', 'ša-sú-ra-tim', True), ('קדחת', 'i-ša-tum', False), ('הכשיר', 'x', True), ('השלוח', 'x', True), ('מדודים', 'x', True), ('דודים', 'x', False), ('בראותו', 'x', True), ('בראו', 'x', False), ('הלוח', 'x', False), ('שיר', 'x', False), ('משיב', 'gi₄-gi₄', True)]
    bad = 0
    for h, t, ok in S:
        pr = []
        kt.check_reserved('DG', 'DG1.1', h, t + ' || ' + fold(t), pr)
        if (not pr) != ok:
            bad += 1
            print('FAIL', h, '|', t, pr)
    F = [('own', 'ši-ip-tum ú-ul ia-tu-un', True), ('own', 'ši-ip-tum ú-ul ia-a-tum', True), ('whom', 'ma-an-na-am lu-uš-pu-ur', True),
         ('conj', 'ú-ta-mi-ka', True), ('tuen', 'tu-en-ni-in-nu-ri', True), ('tuen', 'TU₆ én-é-nu-ru', True), ('tuen', 'tu-ut-tu', False), ('own', 'ší-ip-tum lá i-a-tum', True), ('conj', 'úḫ-ta-mi-iṭ', False), ('rubric', 'ka-inim-ma nim-ma-kam', True)]
    for name, t, ok in F:
        if any(n == name and re.search(rx, fold(t)) for n, rx, _, _ in FORMULAS) != ok:
            bad += 1
            print('FAIL formula', name, t, fold(t))
    assert measure([(0, '_a-na_ [_bi-tim_] x')])[1:3] == (1, 33)
    print(f'selftest: {len(S) + len(F)} checks, {bad} failures')
    return not bad


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    ks = KEYS if len(a) > 1 and a[1] == 'all' else [x for x in a[1:] if x in KEYS]
    c = a[0]
    if c == 'verify':
        sys.exit(0 if all([verify(k, '--strict' in a) for k in ks if k in present() or '--strict' in a]) else 1)
    if c == 'build':
        sys.exit(0 if build() else 1)
    if c == 'selftest':
        sys.exit(0 if selftest() else 1)
    if c == 'heb':
        for k in ks:
            order, ent = kt.parse_annotated(ht.paths(k), [])
            print('\n'.join(f'{x}\t{ent[x]["heb"][0]}' for x in order if ent[x]['heb']))
        return
    if c == 'lexmap':
        return ht.lexmap([os.path.basename(p)[len('annotated-'):-len('.rtl.md')] for k in ks for p in ht.paths(k)])
    if c == 'prec':
        for x in sorted(ht.precedents()):
            if re.search(ht.norm_lemma(a[1]), x):
                print(f'{x}: {ht.prec_line(x, 12)}')
        return
    if c == 'grep':
        kt.EXTRA_GREP, kt.EXTRA_GREP_AKK = [], []
        return [kt.grep(k, a[2]) for k in ks]
    one = {'select': lambda: select(a[1] if len(a) > 1 else SRC), 'base': base, 'formulas': formulas, 'src': lambda: src(a[1]),
           'data': lambda: data(a[1], a[2]), 'skel': lambda: skel(a[1]), 'fill': lambda: [kt.fill(k) for k in ks],
           'notes': lambda: [ht.notes(k) for k in ks]}
    if c not in one:
        sys.exit(__doc__)
    one[c]()


if __name__ == '__main__':
    main()
