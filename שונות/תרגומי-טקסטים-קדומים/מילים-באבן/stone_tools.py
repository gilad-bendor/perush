#!/usr/bin/env python3
"""stone_tools.py – the corpus tool of `מילים-באבן/` ("Words in stone": Northwest Semitic inscriptions).

Usage (from the folder `שונות/תרגומי-טקסטים-קדומים/`):
    python3 -I -B מילים-באבן/stone_tools.py fill   [KEY ...]   # write the base lines (square + Latin) into the entries
    python3 -I -B מילים-באבן/stone_tools.py verify [KEY ...] [--strict]
    python3 -I -B מילים-באבן/stone_tools.py build  [KEY ...]   # translation.rtl.md + parallels-index.md
    python3 -I -B מילים-באבן/stone_tools.py translit KEY        # print the Latin transliteration of the base
    python3 -I -B מילים-באבן/stone_tools.py blind  KEY          # the base alone (no Hebrew of ours), for a blind reader
    python3 -I -B מילים-באבן/stone_tools.py damage [KEY ...]    # whole words per line; the rule for taking a text
    python3 -I -B מילים-באבן/stone_tools.py grep REGEX [--src]  # over the `>` lines (niqqud ignored) or the base lines
    python3 -I -B מילים-באבן/stone_tools.py selftest

Two products (guidelines §6.7, 2026-10-22):
  * mode "reading" (Hebrew, Moabite): the `>` line is a cautious vocalized reading of the inscription's own words.
    `verify` checks that it has exactly the base's letters, in order, with the same letters inside [ ] – no letter
    added, dropped or moved in or out of a restoration (niqqud, maqaf, spaces, punctuation, final forms ignored).
  * mode "translation" (Phoenician / Punic, Aramaic): the `>` line is a Hebrew translation; `verify` runs the
    reserved-word gates (a Hebrew word allowed only where its licensing source word is in the line) and the traps
    (words that must be vocalized), and checks that every numeral of the base is in the translation.

Entry format in annotated*.rtl.md:
    ### <label>
    `<square-script base line>`
    `<Latin transliteration>`
    > <reading or translation>
    - **פירוק:** …   - **הקבלה:** …   - **הערות:** …   - **הערת שוליים:** … (a footnote of the clean file)
A `## …` line between entries is a section heading (copied to the clean file). Write `@` as the two base lines of a
new entry (`fill` replaces them). Lines of entries not yet drafted are `> …` (a note; an error only with --strict).
"""
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SRC = ROOT / "sources"

CK, EP3 = "Cooke-1903--North-Semitic-Inscriptions/", "Lidzbarski-1915--Ephemeris-III/"
WPH = "Wikipedia--Phoenician-inscriptions/"
P5, P6, P7, P8, P9 = "5-מלכי-גבל/", "6-מלכי-צידון/", "7-מלכי-שמאל/", "8-זכור-מלך-חמת/", "9-כומרי-נרב-ותימא/"

# key: (base file, annotated file, translation file, mode, title)
TEXTS = {
    "MS": ("Compston-1919--Mesha-Stele/mesha.tsv", "1-מצבת-מישע/annotated.rtl.md", "1-מצבת-מישע/translation.rtl.md",
           "reading", "מצבת מישע"),
    "AJ": ("Merlo-1994--Kuntillet-Ajrud/ajrud.tsv", "2-ברכות-באבן-ובכסף/annotated-ajrud.rtl.md",
           "2-ברכות-באבן-ובכסף/translation-ajrud.rtl.md", "reading", "כונתילת עג׳רוד: ברכות הפיטסים"),
    "KH": ("Wikipedia--Hebrew-inscriptions/ketef-hinnom-2.tsv", "2-ברכות-באבן-ובכסף/annotated-ketef-hinnom.rtl.md",
           "2-ברכות-באבן-ובכסף/translation-ketef-hinnom.rtl.md", "reading", "כתף הינום: הקמיע השני"),
    "MH": ("Wikipedia--Hebrew-inscriptions/mesad-hashavyahu.tsv", "3-קול-הקוצר-ולוח-השנה/annotated-mesad-hashavyahu.rtl.md",
           "3-קול-הקוצר-ולוח-השנה/translation-mesad-hashavyahu.rtl.md", "reading", "חרס מצד חשביהו"),
    "GZ": ("Wikipedia--Hebrew-inscriptions/gezer-calendar.tsv", "3-קול-הקוצר-ולוח-השנה/annotated-gezer.rtl.md",
           "3-קול-הקוצר-ולוח-השנה/translation-gezer.rtl.md", "reading", "לוח גזר"),
    "MT": ("Cooke-1903--North-Semitic-Inscriptions/marseille-tariff.tsv", "4-תעריף-הקורבנות/annotated.rtl.md",
           "4-תעריף-הקורבנות/translation-marseille.rtl.md", "translation", "תעריף הקורבנות ממרסיי"),
    "CT": ("Cooke-1903--North-Semitic-Inscriptions/carthage-tariff.tsv", "4-תעריף-הקורבנות/annotated-carthage.rtl.md",
           "4-תעריף-הקורבנות/translation-carthage.rtl.md", "translation", "תעריף הקורבנות מקרתגו"),
    # Round 16 run 6: Phoenician and Old Aramaic (projects 5-9)
    "AH": ("Dussaud-1924--Ahiram/ahiram.tsv", P5 + "annotated-ahiram.rtl.md", P5 + "translation-ahiram.rtl.md", "translation", "ארון אחירם"),
    "YH": (WPH + "yehimilk.tsv", P5 + "annotated-yehimilk.rtl.md", P5 + "translation-yehimilk.rtl.md", "translation", "יחימלך בונה בית"),
    "BE": (WPH + "elibaal.tsv", P5 + "annotated-elibaal.rtl.md", P5 + "translation-elibaal.rtl.md", "translation", "הפסל של אליבעל"),
    "BS": (WPH + "shipitbaal.tsv", P5 + "annotated-shipitbaal.rtl.md", P5 + "translation-shipitbaal.rtl.md", "translation", "הקיר של שפטבעל"),
    "YM": (CK + "yehawmilk.tsv", P5 + "annotated-yehawmilk.rtl.md", P5 + "translation-yehawmilk.rtl.md", "translation", "יחומלך וגבירת גבל"),
    "TB": (CK + "tabnit.tsv", P6 + "annotated-tabnit.rtl.md", P6 + "translation-tabnit.rtl.md", "translation", "ארון תבנת"),
    "ES": (CK + "eshmunazar.tsv", P6 + "annotated-eshmunazar.rtl.md", P6 + "translation-eshmunazar.rtl.md", "translation", "ארון אשמונעזר"),
    "KL": (EP3 + "kilamuwa.tsv", P7 + "annotated-kilamuwa.rtl.md", P7 + "translation-kilamuwa.rtl.md", "translation", "כלמוה"),
    "HD": (CK + "hadad.tsv", P7 + "annotated-hadad.rtl.md", P7 + "translation-hadad.rtl.md", "translation", "פנמוה בן קרל מקים פסל להדד"),
    "PN": (CK + "panamuwa.tsv", P7 + "annotated-panamuwa.rtl.md", P7 + "translation-panamuwa.rtl.md", "translation", "בר־רכב לזכר אביו פנמוה"),
    "BR": (CK + "bar-rakib.tsv", P7 + "annotated-bar-rakib.rtl.md", P7 + "translation-bar-rakib.rtl.md", "translation", "בר־רכב בונה את ביתו"),
    "ZK": (EP3 + "zakkur.tsv", P8 + "annotated.rtl.md", P8 + "translation-zakkur.rtl.md", "translation", "זכור מלך חמת"),
    "NA": (CK + "nerab-1.tsv", P9 + "annotated-nerab-1.rtl.md", P9 + "translation-nerab-1.rtl.md", "translation", "סין־זר־אבני, כומר בנרב"),
    "NB": (CK + "nerab-2.tsv", P9 + "annotated-nerab-2.rtl.md", P9 + "translation-nerab-2.rtl.md", "translation", "סיא־גברי, כומר בנרב"),
    "TM": (CK + "tayma.tsv", P9 + "annotated-tayma.rtl.md", P9 + "translation-tayma.rtl.md", "translation", "צלמשזב, כומר בתימא"),
}
NEW = ["AH", "YH", "BE", "BS", "YM", "TB", "ES", "KL", "HD", "PN", "BR", "ZK", "NA", "NB", "TM"]
# The combined clean files of the projects with several texts (built from the per-text files, in this order).
COMBINED = {
    "2-ברכות-באבן-ובכסף/translation.rtl.md": ["AJ", "KH"],
    "3-קול-הקוצר-ולוח-השנה/translation.rtl.md": ["MH", "GZ"],
    "4-תעריף-הקורבנות/translation.rtl.md": ["MT", "CT"],
    P5 + "translation.rtl.md": ["AH", "YH", "BE", "BS", "YM"],
    P6 + "translation.rtl.md": ["TB", "ES"],
    P7 + "translation.rtl.md": ["KL", "HD", "PN", "BR"],
    P8 + "translation.rtl.md": ["ZK"],
    P9 + "translation.rtl.md": ["NA", "NB", "TM"],
}

NIQQUD = re.compile(r"[֑-ֽֿ-ׇ]")  # keeps the maqaf (U+05BE)
FINALS = str.maketrans("ךםןףץ", "כמנפצ")
LATIN = dict(zip("אבגדהוזחטיכלמנסעפצקרשת",
                 ["ʾ", "b", "g", "d", "h", "w", "z", "ḥ", "ṭ", "y", "k", "l", "m", "n", "s", "ʿ", "p", "ṣ", "q", "r", "š", "t"]))

# ---------------------------------------------------------------------------------------------------------------------
# Reserved words of the translation mode (Punic). Each row: (Hebrew regex on the plain Hebrew word, licensing regex on
# the base line, note). Anchored on whole words; the Hebrew prefix class is tested in selftest.
PFX = r"(?:^|(?<=[\s\[(⟨:;,.\"״'׳־]))ו?(?:ש|כש)?[בלהמכ]?ה?"
END = r"(?=$|[\s\]),.:;!?\"״'׳־⟩…])"


def W(stem):
    return re.compile(PFX + "(?:" + stem + ")" + END)


RESERVED_PUN = [
    # the sacrificial vocabulary of Lev 1-7: a Hebrew word only for its Punic cognate
    (W(r"כליל|כלילה"), r"כלל", "כליל only for kll (Lev 6:15-16, Deut 33:10)"),
    (W(r"שלם|שלמים|שלמיו"), r"שלמ", "שלם / שלמים only for šlm"),
    (W(r"כוהנ(?:ים|י)|כהנ(?:ים|י)|כוהן|כהן"), r"כהנ", "כהן only for khn"),
    (W(r"זבח|זבחים|יזבח|לזבוח|לזבח|הזבח"), r"זבח", "זבח only for zbḥ"),
    (W(r"מנחה|מנחת"), r"מנח", "מנחה only for mnḥt"),
    (W(r"עור|העור"), r"ערת", "עור only for ʿrt (Lev 7:8)"),
    (W(r"צפור|ציפור|צפורים|ציפורים"), r"צפר", "צפור only for ṣpr"),
    (W(r"דל"), r"דל", "דל only for dl (Lev 14:21)"),
    (W(r"מקנה"), r"מקנא", "מקנה only for mqnʾ"),
    (W(r"קדושה|קדוש|קודש|קדש"), r"קדש", "the root קדש only for qdš"),
    (W(r"שאר|שארה"), r"שאר", "שְׁאֵר (flesh) only for šʾr"),
    (W(r"משאת|משאות"), r"משא", "מַשְׂאֵת only for mšʾt"),
    (W(r"אגורות|אגורה|אגורת"), r"אגרת", "אֲגוֹרָה only for ʾgrt (1 Sam 2:36)"),
    (W(r"שופט|שופטים|השופט"), r"שפט", "שׁוֹפֵט only for špṭ (the suffete)"),
    (W(r"בליל"), r"בלל", "בְּלִיל only for bll"),
    (W(r"מרזח"), r"מרזח", "מַרְזֵחַ only for mrzḥ"),
    (W(r"פעמים|פעמי"), r"פעמ", "פְּעָמִים (feet) only for pʿm"),
    (W(r"עגל"), r"עגל", "עֵגֶל only for ʿgl"),
    (W(r"יובל"), r"יבל", "יוֹבֵל (ram) only for ybl (Josh 6:4)"),
    (W(r"איל|אייל|איילים"), r"איל", "אַיָּל only for ʾyl"),
    (W(r"אימר|אמר"), r"אמר", "אִמַּר (lamb) only for ʾmr"),
    (W(r"גדי"), r"גדא", "גְּדִי only for gdʾ"),
    (W(r"עז|עיזים|עזים"), r"עז", "עֵז only for ʿz"),
    (W(r"חלב"), r"חלב", "חָלָב / חֵלֶב only for ḥlb"),
    (W(r"שמן"), r"שמנ", "שֶׁמֶן only for šmn"),
    (W(r"משפחה|משפחת"), r"שפח", "מִשְׁפָּחָה only for špḥ"),
    (W(r"ייענש|ייענשו|נענש"), r"ענש", "ענש only for nʿnš"),
    (W(r"חבריהם|חברים|חבר"), r"חבר", "חבר only for ḥbr"),
    # Leviticus words the tariff does NOT have: never in a line (the absences are findings for the apparatus)
    (W(r"עולה|עולת|העולה"), r"(?!)", "עוֹלָה never: the tariff has kll (and עלת = 'over, besides')"),
    (W(r"חטאת|אשם|אשמה"), r"(?!)", "חַטָּאת / אָשָׁם never (absent from the tariff)"),
    (W(r"תנופה|תרומה|חזה|שוק"), r"(?!)", "the priest's breast and thigh never (absent; Lev 7:31-34)"),
    (W(r"קרבן|קורבן|אשה|ניחוח|כפר|כיפר"), r"(?!)", "Leviticus's קָרְבָּן / אִשֶּׁה / נִיחוֹחַ / כִּפֶּר never"),
    (W(r"ביכורים|בכורים|ראשית"), r"(?!)", "ביכורים / ראשית never (qdmt is not bkr)"),
    (W(r"מולך|מלך"), r"(?!)", "מֹלֶךְ never in the tariff (no mlk)"),
]
# Words that must be vocalized in a translation line (they read as another word unvocalized).
TRAPS_PUN = [
    (re.compile(PFX + r"(?:זר)" + END), "זָר (a coin) reads 'stranger': vocalize"),
    (re.compile(PFX + r"(?:שאר)" + END), "שְׁאֵר (flesh) reads 'remainder': vocalize"),
    (re.compile(PFX + r"(?:חלב)" + END), "חָלָב / חֵלֶב (milk / fat): vocalize"),
    (re.compile(PFX + r"(?:מזרח)" + END), "מִזְרַח (a guild) reads 'east': vocalize"),
    (re.compile(PFX + r"(?:אמר|אימר)" + END), "אִמַּר (lamb) reads 'said': vocalize"),
    (re.compile(PFX + r"(?:איל|אייל)" + END), "אַיָּל / אַיִל: vocalize"),
    (re.compile(PFX + r"(?:פעמים)" + END), "פְּעָמִים (feet) reads 'times': vocalize"),
    (re.compile(PFX + r"(?:יובל)" + END), "יוֹבֵל (ram) reads 'jubilee': vocalize"),
]


# ---------------------------------------------------------------------------------------------------------------------
# Phoenician and Old Aramaic (projects 5-9): renderings.md §7-§9.
def N(stem, note):  # never in a line
    return (W(stem), r"(?!)", note)


RESERVED_NEW = [
    (W(r"רפאים"), r"רפאמ", "רפאים only for rpʾm (Isa 14:9, Ps 88:11)"),
    (W(r"נפש|נפשו|נפשי|נפשות"), r"נבש", "נפש only for nbš"),
    (W(r"צלם|צלמו|צלמי"), r"צלמ", "צלם only for ṣlm (Gen 1:26)"),
    (W(r"חוזים|חוזה"), r"חזינ", "חוזים only for ḥzyn (Amos 7:12)"),
    (W(r"צדק|צדקו|צדקי|צדקתי|צדקה|צדיק"), r"צדק", "the root צדק only for ṣdq"),
    (W(r"ישר"), r"ישר", "יָשָׁר only for yšr"),
    (W(r"חן"), r"חנ", "חן only for ḥn"),
    (W(r"משכב|משכבי|משכבו"), r"משכב", "מִשְׁכָּב only for mškb (Isa 57:2)"),
    (W(r"ארון|ארונו|ארוני"), r"ארנ|חלת|ארצת", "ארון only for ʾrn, ḥlt and the Nerab ʾrṣth"),
    (W(r"חוטר|חטר"), r"חטר", "חֹטֶר only for ḥṭr; שבט never"),
    (W(r"כומר|כומרים"), r"כמר", "כומר only for kmr (2 Kgs 23:5)"),
    (W(r"כוהן|כוהנת|כהן|כהנת"), r"כהנ", "כהן only for khn"),
    (W(r"מזבח"), r"מזבח| מז$", "מזבח only for mzbḥ"),
    (W(r"זבח|זבחו|יזבח|ויזבח|לזבוח"), r"זבח", "זבח only for zbḥ"),
    (W(r"תועבת|תועבה"), r"תעבת", "תועבה only for tʿbt (Deut 7:25)"),
    (W(r"קדוש|קדושים|קודש|קדש"), r"קדש", "the root קדש only for qdš"),
    (W(r"עולם"), r"עלמ", "עולם only for ʿlm"),
    (W(r"שרש|שורש"), r"שרש|ש\[?ר\]?שה", "שורש only for šrš"),
    (W(r"פרי"), r"פ.?ר", "פרי only for pr"),
    (W(r"אחרית|אחריתו"), r"אחרת", "אחרית only for ʾḥrt (Ps 109:13)"),
    (W(r"סוכן|סוכנים"), r"סכנ", "סוכן only for skn (Isa 22:15)"),
    (W(r"חרוץ"), r"חרצ", "חָרוּץ (gold) only for ḥrṣ"),
    (W(r"(?<!מ)ספר|ספרו"), r"ספר", "ספר (an inscription) only for spr (Exod 32:32)"),
    (W(r"בוץ"), r"^צ |ב$", "בוץ only for bṣ (KL 12-13: b|ṣ, cut by the line's end)"),
    (W(r"ברך|יברך|תברך|ברכה"), r"ברכ", "the root ברך only for brk"),
    N(r"אלוהים|אלהים|אלוהי|אלהי", "אֱלֹהִים never: ʾlhy, ʾlnm = הָאֵלִים"),
    N(r"ברית|תורה|חסד|נביא|נביאים|נבואה|משיח|מלאך|שאול|כבוד|אשרה|מלך המשיח", "the Bible's own words the stones do not have"),
    N(r"שבט|שבטו", "שבט never (Gen 49:10 stays in the apparatus)"),
    N(r"קטל|קטלו|יקטלו", "qṭl / kṭl = הרג"),
    N(r"תבנית|דמות|פסלו", "תבנית / דמות never (Gen 1:26; Exod 25:9)"),
    N(r"תפילה|התפלל|תפילתי", "no word of prayer stands on these stones"),
]
TRAPS_NEW = [
    (re.compile(PFX + r"(?:גבל)" + END), "גְּבַל (Byblos) reads 'border': vocalize"),
    (re.compile(PFX + r"(?:אלים)" + END), "אֵלִים reads 'violent ones': vocalize"),
    (re.compile(PFX + r"(?:אלי|אל)" + END), "אֵל / אֶל / אַל / אֵלֵי: vocalize"),
    (re.compile(PFX + r"(?:שמש)" + END), "שֶׁמֶשׁ / שַׁמַשׁ: vocalize"),
    (re.compile(PFX + r"(?:שור)" + END), "שׁוּר (a wall) reads 'ox': vocalize"),
    (re.compile(PFX + r"(?:חרוץ|חריץ)" + END), "חָרוּץ (gold; 'diligent') / חָרִיץ: vocalize"),
    (re.compile(PFX + r"(?:חוטר|חטר)" + END), "חֹטֶר: vocalize"),
    (re.compile(PFX + r"(?:שורה)" + END), "שׂוֹרָה (a grain, Isa 28:25) reads 'line': vocalize"),
    (re.compile(PFX + r"(?:בעל)" + END), "בַּעַל: vocalize"),
    (re.compile(PFX + r"(?:מסגרות)" + END), "מַסְגְּרוֹת (prisons) reads 'frames': vocalize"),
    (re.compile(PFX + r"(?:אם)" + END), "אִם / אֵם: vocalize"),
    # heard as other words by the first reviewer (2026-12-28)
    (re.compile(PFX + r"(?:החיה|תחיה)" + END), "הֶחֱיָה / תְּחַיֶּה: 'the animal' / 'she will live': vocalize"),
    (re.compile(PFX + r"(?:יעמיס|לבדיהם|לבדיו|פיתוח|פיתוחי)" + END), "heard as 'loads (a truck)' / 'alone' / 'development': another word"),
    (re.compile(PFX + r"(?:תחתיי|תחתי|תחתיו|תחתיהם)" + END), "'beneath': write במקום־"),
    (re.compile(PFX + r"(?:יקצו)" + END), "וִיקַצּוּ reads 'awoke': vocalize"),
    (re.compile(PFX + r"(?:שתו)" + END), "'drank' / 'they set': vocalize or write שמו"),
    (re.compile(r"(?<![א-ת])ו?(?:בעולם)" + END), "'in the world': write בנצח or לעולם"),
    # by the second reviewer (2026-12-28)
    (re.compile(PFX + r"(?:בידי)" + END), "בְּיָדַי 'into my hands' reads 'in the hands of': vocalize"),
    (re.compile(PFX + r"(?:ברוגז|זכור|חרבות|בחמה|ברגש|פחות|פרש|זבחו|בעתה|אמרתו|בצדק|בקרב|נוסכו|לבנות|וישב)" + END), "heard as another word (review--ARAM.md): vocalize or change"),
    # by the last reader (2026-12-28)
    (re.compile(PFX + r"(?:תאריך|עצומות|שינה|אציל|זקן|בוץ|הגם|מחרם|שנגלא|אוצר|שהר|עבד|נותרים)" + END), "heard as another word (review--last-reading.md): vocalize or change"),
    (re.compile(r"ב\S*עלי רכב"), "'car owners': write מרכבות"),
    (re.compile(r"תאכל נפש"), "'you will eat a soul': the soul first"),
    (re.compile(PFX + r"(?:רשף|עמק|קוה|חמת|ארם|אשור|יפו|תימא|גבר|במה|דגן|נכל)" + END), "a name that reads as a common word: vocalize"),
]
FORMULAS = [  # (base regex, Hebrew regex on the plain line, note): identical words on the stones get identical Hebrew
    (r"ש?מלכ גבל", r"מלך גבל", "mlk gbl"),
    (r"מלכ צדנמ", r"מלך הצידונים", "mlk ṣdnm"),
    (r"רבתי בעלת", r"גבירתי, בעלת", "rbty bʿlt gbl"),
    (r"את רפאמ", r"עם הרפאים", "ʾt rpʾm"),
    (r"(?:^| )(?:מי|מנ|קנמי) (?:· )?את(?: |$)", r"מי שאתה", "my ʾt / mn ʾt / qnmy ʾt: whoever you are"),
    (r"תחת שמ?ש", r"תחת השמש", "tḥt šmš"),
    (r"בל עתי", r"לא בעיתי", "bl ʿty"),
    (r"יתמ בנ אלמת", r"יתום בן אלמנה", "ytm bn ʾlmt"),
    (r"בצדק · אבי", r"בצדק אבי", "bṣdq ʾby"),
    (r"רכבאל · בעל · בי?ת", r"רכבאל בעל הבית", "rkbʾl bʿl b(y)t"),
    (r"בעלשמינ", r"בעל שמין", "bʿlšmyn"),
]


def gates_of(key):
    return (RESERVED_NEW, TRAPS_NEW, FORMULAS) if key in NEW else (RESERVED_PUN, TRAPS_PUN, [])


def strip_niqqud(s):
    return NIQQUD.sub("", unicodedata.normalize("NFC", s))


def plain_word_text(s):
    """Hebrew without niqqud, maqaf to space, for the gates."""
    return strip_niqqud(s).replace("־", " ")


# ---------------------------------------------------------------------------------------------------------------------
def read_base(key):
    rows = []
    path = SRC / TEXTS[key][0]
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        label, text = line.split("\t", 1)
        rows.append((label.strip(), text.strip()))
    return rows


def translit(square):
    out = []
    for ch in square:
        if ch in LATIN:
            out.append(LATIN[ch])
        elif ch == "ׄ":
            out.append("̊")  # uncertain letter: a ring above, as epigraphic editions do
        else:
            out.append(ch)
    return unicodedata.normalize("NFC", "".join(out))


def letters_with_brackets(s, state=False):
    """[(letter, inside_brackets)], ignoring everything but the consonants; returns (list, state at the end)."""
    s = strip_niqqud(s).translate(FINALS)
    seq = []
    for ch in s:
        if ch == "[":
            state = True
        elif ch == "]":
            state = False
        elif "א" <= ch <= "ת":
            seq.append((ch, state))
    return seq, state


def parse_annotated(key):
    path = HERE / TEXTS[key][1]
    if not path.exists():
        return None, []
    lines = path.read_text(encoding="utf-8").splitlines()
    entries = []  # dict(label, idx, base=[...], tr=..., heading_before)
    cur = None
    pending_heading = []
    for i, line in enumerate(lines):
        if line.startswith("### "):
            cur = {"label": line[4:].strip(), "idx": i, "base": [], "tr": None, "headings": pending_heading, "body": []}
            pending_heading = []
            entries.append(cur)
            continue
        if line.startswith("## "):
            pending_heading.append(line[3:].strip())
            cur = None
            continue
        if cur is None:
            continue
        if cur["tr"] is None and line.startswith("`") and line.endswith("`"):
            cur["base"].append(line.strip("`"))
        elif cur["tr"] is None and line.startswith(">"):
            cur["tr"] = line[1:].strip()
        else:
            cur["body"].append(line)
    return lines, entries


# ---------------------------------------------------------------------------------------------------------------------
def cmd_fill(keys):
    for key in keys:
        base = dict(read_base(key))
        path = HERE / TEXTS[key][1]
        lines = path.read_text(encoding="utf-8").splitlines()
        out, label, i = [], None, 0
        while i < len(lines):
            line = lines[i]
            if line.startswith("### "):
                label = line[4:].strip()
                out.append(line)
                i += 1
                # drop the old base lines (or the `@` placeholder) and write fresh ones
                while i < len(lines) and lines[i].startswith("`") and lines[i].endswith("`"):
                    i += 1
                if label in base:
                    out.append("`" + base[label] + "`")
                    out.append("`" + translit(base[label]) + "`")
                continue
            out.append(line)
            i += 1
        path.write_text("\n".join(out) + "\n", encoding="utf-8")
        print(f"{key}: filled {path.relative_to(ROOT)}")


def check_reading(key, base_rows, entries, problems):
    state_b = state_r = False
    by_label = {e["label"]: e for e in entries}
    for label, text in base_rows:
        e = by_label.get(label)
        if not e or not e["tr"] or e["tr"].startswith("…"):
            continue
        b, state_b = letters_with_brackets(text, state_b)
        r, state_r = letters_with_brackets(e["tr"], state_r)
        if b != r:
            bl = "".join(c if not br else c + "̲" for c, br in b)
            rl = "".join(c if not br else c + "̲" for c, br in r)
            # find the first difference
            k = next((n for n, (x, y) in enumerate(zip(b, r)) if x != y), min(len(b), len(r)))
            problems.append(f"{key} {label}: the reading's letters differ from the base at letter {k + 1} "
                            f"(base {len(b)} letters, reading {len(r)}; underlined = in [ ]):\n      base:    {bl}\n"
                            f"      reading: {rl}")


def check_translation(key, base_rows, entries, problems):
    reserved, traps, formulas = gates_of(key)
    by_label = {e["label"]: e for e in entries}
    for label, text in base_rows:
        e = by_label.get(label)
        if not e or not e["tr"] or e["tr"].startswith("…"):
            continue
        new = key in NEW  # a word half in brackets is read whole; the Punic texts keep their older rule
        heb = plain_word_text(e["tr"]).replace("*", "")
        heb = heb.replace("[", "" if new else " ").replace("]", "" if new else " ")
        lic = text.replace("[", "").replace("]", "").replace("ׄ", "")
        for rx, licence, note in reserved:
            for m in rx.finditer(heb):
                if not re.search(licence, lic):
                    problems.append(f"{key} {label}: reserved word `{m.group(0).strip()}` without its source word – {note}")
        raw = unicodedata.normalize("NFC", e["tr"]).replace("־", " ")
        for tok in re.findall(r"[א-ת֑-ׇ]+", raw):
            if NIQQUD.search(tok):
                continue
            for rx, note in traps:
                if rx.fullmatch(tok) or rx.search(" " + tok + " "):
                    problems.append(f"{key} {label}: trap `{tok}` – {note}")
        one = re.sub(r"[,;:.!?]", "", heb)
        one = re.sub(r"\s+", " ", one)
        for src, hb, note in formulas:
            if re.search(src, lic) and not re.search(re.sub(r"[,;:]", "", hb), one):
                problems.append(f"{key} {label}: formula {note} – its fixed Hebrew `{hb}` is not in the line")
        for num in re.findall(r"\{(\d+)\}", text):
            if num not in re.findall(r"\d+", e["tr"]):
                problems.append(f"{key} {label}: the numeral {num} of the base is not in the translation")


def build_clean(key, entries):
    title = TEXTS[key][4]
    intro_path = HERE / Path(TEXTS[key][2]).parent / ("translation--intro-" + key + ".rtl.md")
    out, notes = [f"# {title}", ""], []
    if intro_path.exists():
        out += intro_path.read_text(encoding="utf-8").rstrip().splitlines() + [""]
    for e in entries:
        for h in e["headings"]:
            out += [f"## {h}", ""]
        if not e["tr"]:
            continue
        sq = e["base"][0] if e["base"] else ""
        note = next((l[len(FN):].strip() for l in e["body"] if l.startswith(FN)), None)
        ref = ""
        if note:
            ref = f"[^{key}-{e['label']}]"
            notes.append(f"{ref}: {note}")
        out.append(f"**{e['label']}** {e['tr']}{ref}  ")
        out.append(f"<span dir=\"rtl\" style=\"color:#777\">{sq}</span>")
        out.append("")
    if notes:
        out += notes
    return "\n".join(out).rstrip() + "\n"


def cmd_verify(keys, strict):
    total = 0
    for key in keys:
        problems, notes = [], []
        base_rows = read_base(key)
        lines, entries = parse_annotated(key)
        if lines is None:
            print(f"{key}: no annotated file yet")
            if strict:
                total += 1
            continue
        labels_b = [l for l, _ in base_rows]
        labels_a = [e["label"] for e in entries]
        if labels_a != labels_b:
            problems.append(f"{key}: entries ≠ base labels\n      base: {labels_b}\n      file: {labels_a}")
        base = dict(base_rows)
        for e in entries:
            if e["label"] in base:
                want = [base[e["label"]], translit(base[e["label"]])]
                if e["base"] != want:
                    problems.append(f"{key} {e['label']}: the base lines differ from the source (run fill)")
            if not e["tr"]:
                problems.append(f"{key} {e['label']}: no `>` line")
            elif e["tr"].startswith("…"):
                (problems if strict else notes).append(f"{key} {e['label']}: not drafted yet")
            if e["tr"] and e["tr"].count("[") != e["tr"].count("]") and TEXTS[key][3] == "translation":
                notes.append(f"{key} {e['label']}: unbalanced brackets in the translation (a restoration across lines?)")
        if TEXTS[key][3] == "reading":
            check_reading(key, base_rows, entries, problems)
        else:
            check_translation(key, base_rows, entries, problems)
        # the clean file
        tpath = HERE / TEXTS[key][2]
        if not tpath.exists() or tpath.read_text(encoding="utf-8") != build_clean(key, entries):
            problems.append(f"{key}: {TEXTS[key][2]} is not the build of the annotated file (run build)")
        for n in notes:
            print("  note:", n)
        for p in problems:
            print("  PROBLEM:", p)
        print(f"{key}: {len(entries)} entries, {len(problems)} problems")
        total += len(problems)
    for comb, ks in COMBINED.items():
        if set(ks) <= set(keys):
            want = combined_text(ks)
            p = HERE / comb
            if not p.exists() or p.read_text(encoding="utf-8") != want:
                print(f"  PROBLEM: {comb} is not the build of its texts (run build)")
                total += 1
    print(f"TOTAL: {total} problems")
    return 1 if total else 0


def combined_text(ks):
    parts = []
    for k in ks:
        parts.append((HERE / TEXTS[k][2]).read_text(encoding="utf-8").rstrip())
    return "\n\n".join(parts) + "\n"


FN = "- **הערת שוליים:**"
TAG = re.compile(r"\[(cognate|equivalent|divergence|absent)\]")


def build_parallels():
    rows = []
    for key, t in TEXTS.items():
        _, entries = parse_annotated(key)
        for e in entries:
            for line in e["body"]:
                if line.startswith("- **הקבלה:**") and TAG.search(line):
                    rows.append((t[4], e["label"], line[len("- **הקבלה:**"):].strip()))
    out = ["# Parallels index – מילים באבן", "",
           "Generated by `stone_tools.py build` from the **הקבלה** bullets of every annotated file (do not edit by hand;",
           "the key findings are in `corpus.md`).", "",
           "| Text | Line | Parallel |", "|---|---|---|"]
    for t, l, p in rows:
        out.append(f"| {t} | {l} | {p.replace('|', '¦')} |")
    (HERE / "parallels-index.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"parallels-index.md: {len(rows)} rows")


def cmd_build(keys):
    for key in keys:
        _, entries = parse_annotated(key)
        if not entries:
            continue
        p = HERE / TEXTS[key][2]
        p.write_text(build_clean(key, entries), encoding="utf-8")
        print(f"{key}: wrote {p.relative_to(HERE)}")
    for comb, ks in COMBINED.items():
        if all((HERE / TEXTS[k][2]).exists() for k in ks):
            (HERE / comb).write_text(combined_text(ks), encoding="utf-8")
            print(f"wrote {comb}")
    build_parallels()


def whole_words(text, state=False):
    """The number of words of a base line that have no lost, restored or doubtful letter."""
    n, word, bad = 0, 0, False
    for ch in text + " ":
        if ch == "[":
            state = bad = True
        elif ch == "]":
            state = False
        elif ch == "ׄ":
            bad = True
        elif "א" <= ch <= "ת":
            word += 1
            bad = bad or state
        elif ch in " ·":
            n += bool(word and not bad)
            word, bad = 0, state
    return n, state


def cmd_damage(keys):
    print("rule: a text is taken when at least 60% of its lines keep two whole words")
    for key in keys:
        state, counts = False, []
        for label, text in read_base(key):
            n, state = whole_words(text, state)
            counts.append((label, n))
        good = sum(n >= 2 for _, n in counts)
        print(f"{key}: {len(counts)} lines, {sum(n for _, n in counts)} whole words, {good} lines ({100 * good // len(counts)}%) "
              f"with two or more; under two: {', '.join(l for l, n in counts if n < 2) or '-'}")


def cmd_grep(rx, src):
    for key in TEXTS:
        for e in parse_annotated(key)[1]:
            line = (e["base"] or [""])[0] if src else (e["tr"] or "")
            if re.search(rx, line if src else strip_niqqud(line).replace("[", "").replace("]", "")):
                print(f"{key} {e['label']}: {line}")


def cmd_selftest():
    fails = 0

    def expect(cond, what):
        nonlocal fails
        if not cond:
            fails += 1
            print("FAIL:", what)

    # 1. the consonant identity of a reading, with brackets and finals
    b, _ = letters_with_brackets("אנכ · משע · בנ · כמש[..] · מלכ")
    r, _ = letters_with_brackets("אָנֹכִי מֵשַׁע")
    expect(b != r, "a reading that adds a yod must fail")
    r, _ = letters_with_brackets("אָנֹךְ מֵשַׁע בֶּן־כְּמֹשׁ[…] מֶלֶךְ")
    expect(b == r, "finals, maqaf and niqqud are ignored")
    b, _ = letters_with_brackets("ב[מת · י]")
    r, _ = letters_with_brackets("בָּמ[ַת יֵ]")
    expect(b != r, "a letter moved out of a restoration must fail")
    r, _ = letters_with_brackets("בְּ[מַת יֵ]")
    expect(b == r, "brackets around niqqud are fine")
    # 2. gates
    def hits(heb, base):
        p = []
        check_translation("T", [("1", base)], [{"label": "1", "tr": heb, "base": []}], p)
        return p
    expect(hits("לַכֹּהֲנִים כֶּסֶף", "לכהנמ כספ") == [], "כהנים licensed by כהנמ")
    expect(hits("הָעוֹלָה", "עלת פנ") != [], "עולה is never allowed")
    expect(hits("וְהָעוֹר", "וכנ הערת") == [], "עור licensed by ערת")
    expect(hits("וְהָעוֹר", "וכנ הקצרת") != [], "עור without ערת fails")
    expect(hits("מִזְרַח", "כל מזרח") == [], "vocalized מזרח passes")
    expect(hits("מזרח", "כל מזרח") != [], "unvocalized מזרח is a trap")
    expect(hits("כֶּסֶף 10", "כספ {10}") == [], "numeral present")
    expect(hits("כֶּסֶף", "כספ {10}") != [], "numeral missing")
    expect(hits("בְּשֻׁלְחָנוֹ", "שלמ") == [], "a word containing שלם letters is not a hit")
    expect(hits("וּלְזֶבַח", "זבח") == [], "prefixes ול")
    expect(hits("שֶׁבַּמִּזְבֵּחַ", "") == [], "מזבח is not זבח")
    # 3. the Phoenician and Aramaic gates: one line that must fail for each kind
    def hits2(heb, base):
        p = []
        check_translation("AH", [("1", base)], [{"label": "1", "tr": heb, "base": []}], p)
        return p
    expect(hits2("עם הרפאים", "את רפאמ") == [], "rephaim licensed")
    expect(hits2("עם המתים", "את רפאמ") != [], "the formula of the rephaim must fail")
    expect(hits2("הרפאים", "מת") != [], "rephaim unlicensed fails")
    expect(hits2("שבט", "חטר") != [], "שבט never")
    expect(hits2("לִפְנֵי הָאֵלִים", "לפנ אל") == [], "vocalized gods pass")
    expect(hits2("לפני האלים", "לפנ אל") != [], "unvocalized gods are a trap")
    expect(hits2("הָאָרוֹן", "ארנ ז") == [], "ארון licensed")
    expect(whole_words("אנכ [תב]נת כהׄנ מלכ")[0] == 2, "whole words")
    for rx, _, note in RESERVED_NEW:
        expect(rx.pattern.count("(") == rx.pattern.count(")"), note)
    print(f"selftest: {fails} failures")
    return 1 if fails else 0


def main(argv):
    if not argv:
        print(__doc__)
        return 0
    cmd, rest = argv[0], argv[1:]
    strict = "--strict" in rest
    keys = [a for a in rest if not a.startswith("--")] or list(TEXTS)
    if cmd == "fill":
        cmd_fill(keys)
    elif cmd == "verify":
        return cmd_verify(keys, strict)
    elif cmd == "build":
        cmd_build(keys)
    elif cmd == "translit":
        for l, t in read_base(keys[0]):
            print(l, translit(t))
    elif cmd == "blind":
        for l, x in read_base(keys[0]):
            print(l, x, "|", translit(x))
    elif cmd == "damage":
        cmd_damage([k for k in keys if k in NEW] or NEW)
    elif cmd == "grep":
        cmd_grep(keys[0], "--src" in rest)
    elif cmd == "selftest":
        return cmd_selftest()
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
