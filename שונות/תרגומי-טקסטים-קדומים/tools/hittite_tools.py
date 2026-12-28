#!/usr/bin/env python3
"""hittite_tools.py – the tool of the Hittite texts (Round 4 run 6), shared by two corpus folders:
`חוקים-ובריתות/` (the Laws, projects 8; the Instructions for Temple Personnel, project 9) and `טקסים-חתיים/`
(the elimination rituals, project 1). Run with python3 -I -B from any folder.

  hittite_tools.py units                      the texts (KEYs), their folder, base and line counts
  hittite_tools.py data KEY [FROM [TO]] [--blind]  (--blind: without a word of our Hebrew – no similar lines, names, formulas or gates –, for a reviewer) a translator's line data: each base line (the composite), its words with
                                              lemma and German gloss (CHiL; else TLHdig, by manuscript line or by form),
                                              every manuscript's line, the names / formulas / gates that apply, the
                                              Old Hittite or variant version of the same § (HL1), and the lines of the
                                              Hittite texts that repeat it, with their Hebrew
  hittite_tools.py tr KEY [FROM [TO]]         the HPM editor's translation (rank 3: only after drafting)
  hittite_tools.py fill FILE…                 replace every `@` under a `### <label>` by the exact base line
  hittite_tools.py lemma '<regex>'            every line of the Hittite texts with a word (form, lemma or gloss) matching,
                                              with its Hebrew: how a word was rendered so far
  hittite_tools.py lexmap ['<regex>']         Hebrew ↔ lemma from the פירוק bullets (`form` – lemma … ("Hebrew"))
  hittite_tools.py chd WORD                   the Chicago Hittite Dictionary's free volumes, per word (a pointer only)
  hittite_tools.py comp-init KEY MS FROM TO SEC   starter rows of a composite (composite-<KEY>.tsv) from one TLHdig
                                              manuscript's lines FROM..TO (1-based), § numbers from SEC at each divider
  hittite_tools.py comp-check KEY             the composite's rows against TLHdig (every manuscript line exists and is
                                              unambiguous; a row whose text differs from its manuscript line must say why
                                              in its note). A joined manuscript's line is named with its fragment, as
                                              `tlh2md.py lines` prints it (`{5} Vs. 2′`); a label TLHdig repeats even so
                                              takes `#n` (`{1} 1′#2` = the 2nd such line). (2026-10-25)
  hittite_tools.py comp-wit KEY [--write]     fill the composite's witness column: every other manuscript of the CTH folder is
                                              aligned to the composite sign by sign (in order), each line put beside the row
                                              it shares most signs with. The Akkadian version of a bilingual is not touched:
                                              its lines stand, set by hand, in an 8th column, `akk`.
  hittite_tools.py comp-score KEY             per §: the preserved signs of the lead and of every aligned witness (the lead
                                              rule's evidence); the §s that end in the composite against every witness's own
                                              rulings; and every sign of a row that stands outside [ ] though neither the
                                              lead line nor a line beside it has it (2026-12-23, Round 12 run 3)
  hittite_tools.py verify [KEY…] [--strict]
  hittite_tools.py build [KEY…]               translation-<KEY>.rtl.md + each project's translation.rtl.md
  hittite_tools.py grep '<regex>' [--all]     the unvocalized `>` lines of the Hittite texts (--all: every corpus)
  hittite_tools.py gates                      print the reserved / gated words, traps, formulas and names
  hittite_tools.py selftest                   the checks on the test lines of the renderings files (§ "Selftest")

KEYs and bases:
  HL1  the Laws, first tablet, the standard text (CHiL CTH 291.2; labels = CHiL's clause numbers; § = HL n)
  HLPT the Laws, the late parallel text KBo 6.4 (CHiL CTH 291.PT; § I–XLI)
  HL2  the Laws, second tablet (CTH 292, HL 101–200): our composite, `8-…/composite-HL2.tsv` (labels "<§>.<n>")
  IN   the Instructions for Temple Personnel (CTH 264): our composite, `9-…/composite-IN.tsv` (labels "<§>.<n>")
  RC PB (kingship), D1 D8 D10 D12 BT JS (the dead), DG NG (the deep gods, the new temple), OA QV (oracle and vows):
       `טקסים-חתיים/` projects 2–5 (Round 11 run 4); OMIT = the sections left out as too damaged
  AT (Anitta), HA HT PC (Ḫattušili I), TP (Telipinu), AH (Ḫattušili III): `כתבי-המלכים-החתיים/` (Round 12 run 3), KINGS_KEYS; they read the
       law, ritual, myth and prayer tables and `כתבי-המלכים-החתיים/renderings.md`; NAME_ALIAS = names written with logograms
  TY (the Ten-Year Annals of Muršili II), TW (his case against the Tawananna), SP (his lost speech), DS (the Deeds of Šuppiluliuma):
       `כתבי-המלכים-החתיים/` projects 5–7 (Round 16 run 4), in KINGS_KEYS too
  MA1 MA2 MA3 (Maštigga), PK AL TU (Paškuwatti, Alli, Tunnawiya), PN BI AI1 AI2 (Kizzuwatna), ZR AB TA UR (plague, slander): `טקסים-חתיים/`
       projects 6–9 (Round 15 run 5), HEAL_KEYS; they read the law, ritual, myth and kingship tables and `renderings--healing-and-purity.md`
  AS   Ašḫella (HPM CTH 394)  UH Uḫḫamuwa (CTH 410)  PU Puliša (CTH 407)  AM Ambazzi (CTH 391.1)  AM2 (CTH 391.2)
Annotated file: <project>/annotated-<KEY>.rtl.md. The machine-read tables (names H2, reserved H3, gated H4, formulas H5,
traps H6, selftest H9) are read from BOTH corpus renderings files (`חוקים-ובריתות/renderings.md` §H…,
`טקסים-חתיים/renderings.md` §H…) and apply to every Hittite text.

verify checks, per file:
  1. every entry `### <label>` has exactly one `> ` line; entries follow the base's line list (a placeholder
     `<!-- טרם תורגם: … -->` makes missing lines a note unless --strict);
  2. the backticked line under each heading equals the base line exactly (use `@` + fill);
  3. translation-<KEY>.rtl.md (if built) equals the `>` lines;
  4. RESERVED Hebrew strings in the bracket-free unvocalized line: an error unless the licence text (the composite,
     lower case, brackets removed + the words' lemmas and glosses) matches the row's licence regex;
  5. NAMES (renderings §H2): a source name in the line → its Hebrew in the line; first occurrence vocalized;
  6. TRAPS: unvocalized strings that read as another Hebrew word;
  7. FORMULAS (renderings §H5): where the composite has a formula, the Hebrew has its fixed rendering;
  8. repeated lines (identical composite, 3+ words) with different Hebrew are listed (justify or fix);
  9. the fifth-day dossier's copies (`DOSSIER`): `verify IL` – our IL 8–17 = the dossier's annotated-IL (KBo 3.7 i 9–20,
     the Hebrew joined); `verify HE` – every entry of the dossier's annotated-HD (Ḫedammu) = our HE line of the same label
     (transliteration and `>` line, byte for byte); both after the pending revisions of the myth renderings §H8
     (`| KEY | the dossier's string | ours | why |`; an empty table = nothing pending).
Escapes, written in the entry: `[סטייה מן הנוסחה: <reason>]` (7), `[היתר שם: <name>]` (5), `[היתר שער: <word>]` (4).
A formula whose Note says `[keys: K1 K2 …]` applies to those KEYs only (F8, the Laws' *pāi* `ייתן`: HL1 HL2 HLPT).
"""
import csv
import difflib
import glob
import json
import os
import re
import sys
re._MAXCACHE = 50000  # the tables hold more than 512 patterns: the default cache recompiled them at every line (12× slower)
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
import tlh2md  # noqa: E402

SRC = os.path.join(ROOT, "sources")
LAWS = "חוקים-ובריתות"
RIT = "טקסים-חתיים"
P_HL = os.path.join(LAWS, "8-החוקים-החתיים")
P_IN = os.path.join(LAWS, "9-הוראות-לאנשי-בית-האל")
P_RIT = os.path.join(RIT, "1-טקסי-השילוח-החתיים")
MYTH = "מיתוסים-חתיים-וחוריים"  # Round 5 run 2 (2026-10-30): the Hurro-Hittite and Old Anatolian myths
P_SER = os.path.join(MYTH, "1-אילויאנקה-וחדמו")
P_KUM = os.path.join(MYTH, "2-מחזור-קומרבי")
P_SR = os.path.join(MYTH, "3-שירת-השחרור")
P_TALE = os.path.join(MYTH, "4-זלפה-אפו-ואלקונירשה")
P_TE = os.path.join(MYTH, "5-טליפינו-והאלים-הנעלמים")  # renamed 2026-11-14 (Round 8 run 5: the vanishing-god myths beside Telipinu)
P_GI = os.path.join(MYTH, "6-גילגמש-החתי")  # Round 8 run 5: the Hittite Gilgameš (CTH 341.III)
PRAY = "תפילות-חתיות"  # Round 10 run 4 (2026-12-21): the Hittite prayers (HPM "Hymnen und Gebete", CTH 371–387)
P_SUN = os.path.join(PRAY, "1-התפילות-לאלי-השמש")
P_MUR = os.path.join(PRAY, "2-תפילות-מורשילי-השני")
P_LATE = os.path.join(PRAY, "3-תפילות-המלוכה-המאוחרות")
P_KING = os.path.join(RIT, "2-טקסי-המלוכה-הקדומים")  # Round 11 run 4 (2026-12-23): rites of kingship and the dead
P_DEAD = os.path.join(RIT, "3-טקסי-המתים-של-המלכים")
P_DEEP = os.path.join(RIT, "4-האלים-הקדמונים-ואלת-הלילה")
P_VOW = os.path.join(RIT, "5-כעס-האל-ונדרי-המלכה")
KINGS = "כתבי-המלכים-החתיים"  # Round 12 run 3 (2026-12-23): the Hittite historical texts
P_ANI = os.path.join(KINGS, "1-אניתה")
P_HAT = os.path.join(KINGS, "2-ימי-חתושילי-הראשון")
P_TEL = os.path.join(KINGS, "3-הצהרת-תליפינו")
P_APO = os.path.join(KINGS, "4-האפולוגיה-של-חתושילי-השלישי")
P_TENY = os.path.join(KINGS, "5-דברי-עשר-השנים-של-מורשילי")  # Round 16 run 4 (2026-12-28): the Hittite kings speak (II)
P_STEP = os.path.join(KINGS, "6-מורשילי-המלכה-והדיבור-שהתמעט")
P_DEED = os.path.join(KINGS, "7-מעשי-שופילוליומה")
P_OATH = os.path.join(LAWS, "10-השבועות-הצבאיות")  # Round 14 run 3 (2026-12-26): the military oaths, the king's instructions
P_WORD = os.path.join(LAWS, "11-דברי-המלך-למשרתיו")
P_GOV = os.path.join(LAWS, "12-מושל-הגבול-ראש-העיר-והצבא")
P_GUARD = os.path.join(LAWS, "13-שומרי-המלך")
P_LORD = os.path.join(LAWS, "14-שבועות-האדונים-והסריסים")
P_MAS = os.path.join(RIT, "6-משתיגה-נגד-ריב-במשפחה")  # Round 15 run 5 (2026-12-26): healing and purification
P_OLD = os.path.join(RIT, "7-נשים-מרפאות")
P_KIZ = os.path.join(RIT, "8-לידה-וטהרה-בקיזוותנה")
P_AWAY = os.path.join(RIT, "9-מגפה-ולשון-רעה")


def _hpm_myth(cth, parts=None):
    """The base of a myth KEY: one HPM "Mythen der Hethiter" edition, or several (a list of (label prefix, folder)):
    the fragments of one composition (Ḫedammu's 29, Ullikummi's tablets) become one text, labelled `<prefix>:<clause>`."""
    if not parts:
        return f"HPM/MYTH--CTH-{cth}"
    return [(p, f"HPM/MYTH--CTH-{cth}.{p}") for p in parts]
def _hpm_gebet(cth, parts=None):
    """The base of a prayer KEY: one HPM "Hymnen und Gebete" edition, or several (as `_hpm_myth`)."""
    if not parts:
        return f"HPM/GEBET--CTH-{cth}"
    return [(p, f"HPM/GEBET--CTH-{cth}.{p}") for p in parts]
# key: (project dir, title, kind, base, TLHdig CTH folder for glosses)
UNITS = {
    "HL1": (P_HL, "החוקים החתיים, הלוח הראשון: \"אם איש\" (CTH 291, נוסח התקן)", "chil", "HPM/CHiL--CTH-291.2", ""),
    "HLPT": (P_HL, "החוקים החתיים, הנוסח המקביל המאוחר (CTH 291.PT, KBo 6.4)", "chil", "HPM/CHiL--CTH-291.PT", ""),
    "HL2": (P_HL, "החוקים החתיים, הלוח השני: \"אם גפן\" (CTH 292)", "comp", "composite-HL2.tsv", "CTH-292"),
    "IN": (P_IN, "הוראות לאנשי בית האל (CTH 264)", "comp", "composite-IN.tsv", "CTH-264"),
    "AS": (P_RIT, "טקס אשחלה נגד מגפה במחנה (CTH 394)", "besrit", "HPM/BESRIT--CTH-394", "CTH-394"),
    "UH": (P_RIT, "טקס אוחמווה (CTH 410)", "besrit", "HPM/BESRIT--CTH-410", "CTH-410"),
    "PU": (P_RIT, "טקס פולישה נגד מגפה שהובאה מארץ האויב (CTH 407)", "besrit", "HPM/BESRIT--CTH-407", "CTH-407"),
    "AM": (P_RIT, "טקס אמבזי (CTH 391.1)", "besrit", "HPM/BESRIT--CTH-391.1", "CTH-391"),
    "AM2": (P_RIT, "טקס אמבזי, נוסח שני (CTH 391.2)", "besrit", "HPM/BESRIT--CTH-391.2", "CTH-391"),
    # the myths (Round 5 run 2): HPM "Mythen der Hethiter" (Rieken et al., CC BY-SA), else our TLHdig composites
    "IL": (P_SER, "מיתוס אִילוּיַנְקָה (CTH 321)", "myth", _hpm_myth("321"), "CTH-321"),
    "HE": (P_SER, "שירת חֶדַמּוּ (CTH 348.I)", "myth", _hpm_myth("348.I", [str(i) for i in range(1, 30)]), "CTH-348"),
    "KU": (P_KUM, "שירת ההתהוות: המלכות בשמים (CTH 344)", "myth", _hpm_myth("344"), "CTH-344"),
    "UL": (P_KUM, "שירת אוּלִּיקוּמִּי (CTH 345.I)", "myth",
           _hpm_myth("345.I", ["1", "2", "3.1", "3.2", "4", "5", "6", "7", "8", "9", "10"]), "CTH-345"),
    "SR": (P_SR, "שירת השחרור, הצד החתי (CTH 789)", "comp", "composite-SR.tsv", "CTH-789"),
    "ZA": (P_TALE, "סיפור זַלְפָּה (CTH 3.1)", "comp", "composite-ZA.tsv", "CTH-3"),
    "AP": (P_TALE, "סיפור אַפּוּ ובניו (CTH 360)", "myth", _hpm_myth("360", ["1", "2", "3", "4"]), "CTH-360"),
    "EL": (P_TALE, "אֶלְקוּנִירְשָׁא ואַשֶּׁרְתּוּ (CTH 342)", "myth",
           _hpm_myth("342", ["1.1", "1.2", "1.3", "2.1", "2.2", "2.3", "2.4", "2.5"]), "CTH-342"),
    "TE": (P_TE, "מיתוס תֶּלִיפִּינוּ, הנוסח הראשון (CTH 324.1)", "myth", _hpm_myth("324.1"), "CTH-324"),
    # Round 8 run 5 (2026-11-14): the vanishing-god myths beside Telipinu, the rest of the Kumarbi cycle, the Hittite Gilgameš
    "SG": (P_TE, "היעלמות אֵל הַשֶּׁמֶשׁ ושיבתו (CTH 323)", "myth", _hpm_myth("323", ["1", "2"]), "CTH-323"),
    "LI": (P_TE, "אֵל הַסְּעָרָה בלִיחְזִינָה (CTH 331)", "myth", _hpm_myth("331", ["1", "2"]), "CTH-331"),
    "AZ": (P_TE, "אַנְזִילִי וזוּקִּי (CTH 333)", "myth", _hpm_myth("333"), "CTH-333"),
    "MU": (P_TE, "המוּגָוָר של אֵל הַסְּעָרָה (CTH 325)", "myth", _hpm_myth("325"), "CTH-325"),
    "LA": (P_KUM, "מלכות אֵל הַמָּגֵן (CTH 343)", "myth",
           _hpm_myth("343", ["1", "2", "3.1", "3.2", "4", "5", "6"]), "CTH-343"),
    "SI": (P_KUM, "שירת כֶּסֶף (CTH 364)", "myth", _hpm_myth("364", ["1", "2", "3", "4", "5", "6"]), "CTH-364"),
    "GI": (P_GI, "גִּלְגָּמֶשׁ החתי (CTH 341.III)", "myth", _hpm_myth("341.III", [str(i) for i in range(1, 20)]), "CTH-341"),
    # Round 10 run 4 (2026-12-21): the Hittite prayers, HPM "Hymnen und Gebete" (Rieken et al., CC BY-SA)
    "ST": (P_SUN, "תפילה לאֵלַת־הַשֶּׁמֶשׁ שֶׁל הָאֲדָמָה (CTH 371)", "gebet", _hpm_gebet("371", ["1", "2"]), "CTH-371"),
    "SH": (P_SUN, "המזמור והתפילה לאֵל הַשֶּׁמֶשׁ (CTH 372)", "gebet", _hpm_gebet("372"), "CTH-372"),
    "KZ": (P_SUN, "תפילת קַנְטוּזִילִי (CTH 373)", "gebet", _hpm_gebet("373"), "CTH-373"),
    "KP": (P_SUN, "תפילת מלך לאֵל הַשֶּׁמֶשׁ (CTH 374)", "gebet", _hpm_gebet("374"), "CTH-374"),
    "AA": (P_SUN, "תפילת אַרְנוּוַנְדָּה ואַשְׁמוּנִיקַל (CTH 375)", "gebet",
           _hpm_gebet("375", [str(i) for i in range(1, 18)]), "CTH-375"),
    "AR": (P_MUR, "מורשילי השני לאֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה (CTH 376)", "gebet", _hpm_gebet("376", ["1", "2", "3", "4"]), "CTH-376"),
    "TL": (P_MUR, "מורשילי השני לתֶּלִיפִּינוּ (CTH 377)", "gebet", _hpm_gebet("377"), "CTH-377"),
    "PP": (P_MUR, "תפילות המגפה של מורשילי השני (CTH 378)", "gebet",
           _hpm_gebet("378", [str(i) for i in range(1, 9)]), "CTH-378"),
    "MP": (P_MUR, "תפילת מורשילי השני (CTH 379)", "gebet", _hpm_gebet("379"), ""),
    "GA": (P_MUR, "התפילות לגַּשּׁוּלִיַּוִיָּה (CTH 380)", "gebet", _hpm_gebet("380", ["1", "2", "3"]), "CTH-380"),
    "MW": (P_LATE, "תפילת מוּוַתַּלִּי השני אל אספת האלים (CTH 381)", "gebet", _hpm_gebet("381"), "CTH-381"),
    "MK": (P_LATE, "תפילת מוּוַתַּלִּי השני לאֵל הַסְּעָרָה של קוּמַנִּי (CTH 382)", "gebet", _hpm_gebet("382"), "CTH-382"),
    "HP": (P_LATE, "תפילת חַתּוּשִׁילִי השלישי ופּוּדוּחֶפָּה (CTH 383)", "gebet", _hpm_gebet("383", ["1", "2"]), "CTH-383"),
    "PD": (P_LATE, "תפילת פּוּדוּחֶפָּה (CTH 384)", "gebet", _hpm_gebet("384", ["1", "2", "3"]), "CTH-384"),
    "UT": (P_LATE, "תפילת מורשילי השלישי (אוּרְחִי־תֶּשּׁוּבּ) (CTH 387.1)", "gebet", _hpm_gebet("387.1"), "CTH-387"),
    # Round 11 run 4 (2026-12-23): the rites of kingship and the dead (HPM where it has an edition, else our composites)
    "RC": (P_KING, "ארבעת הטקסים לזוג המלכותי (CTH 416)", "besrit", "HPM/BESRIT--CTH-416", "CTH-416"),
    "PB": (P_KING, "טקס בניית ההיכל (CTH 414.1)", "besrit", "HPM/BESRIT--CTH-414.1", "CTH-414"),
    "D1": (P_DEAD, "טקס המתים המלכותי, הימים 1–2 (CTH 450.1.1.1)", "besrit", "HPM/BESRIT--CTH-450.1.1.1", "CTH-450"),
    "D8": (P_DEAD, "טקס המתים המלכותי, הימים 8–9 (CTH 450.1.1.2)", "besrit", "HPM/BESRIT--CTH-450.1.1.2", "CTH-450"),
    "D10": (P_DEAD, "טקס המתים המלכותי, הימים 10–11 (CTH 450.1.1.3)", "besrit", "HPM/BESRIT--CTH-450.1.1.3", "CTH-450"),
    "D12": (P_DEAD, "טקס המתים המלכותי, הימים 12–13 (CTH 450.1.1.4)", "besrit", "HPM/BESRIT--CTH-450.1.1.4", "CTH-450"),
    "BT": (P_DEAD, "העברת העצמות (CTH 451)", "besrit", "HPM/BESRIT--CTH-451", "CTH-451"),
    "JS": (P_DEAD, "מסע הנפש (CTH 457.7)", "besrit",
           [(p, f"HPM/BESRIT--CTH-457.7.{p}") for p in ("1", "2", "3")], "CTH-457"),
    "DG": (P_DEEP, "הטקס לאלים הקדמונים (CTH 446)", "comp", "composite-DG.tsv", "CTH-446"),
    "NG": (P_DEEP, "בית חדש לאֵלַת הַלַּיְלָה (CTH 481)", "comp", "composite-NG.tsv", "CTH-481"),
    "OA": (P_VOW, "חקירת האותות על האל של אַרוּשְׁנָה (CTH 566)", "hdivt", "HPM/HDIVT--CTH-566", ""),
    "QV": (P_VOW, "חלומות ונדרים של הזוג המלכותי (CTH 584)", "comp", "composite-QV.tsv", "CTH-584"),
    # Round 12 run 3 (2026-12-23): the Hittite kings speak – our composites, and HPM's score of the Apology
    "AT": (P_ANI, "דברי אַנִיתָּה, מלך קוּשָּׁרָה (CTH 1)", "comp", "composite-AT.tsv", "CTH-1"),
    "HT": (P_HAT, "הצוואה של חַתּוּשִׁילִי הראשון (CTH 6)", "comp", "composite-HT.tsv", "CTH-6"),
    "HA": (P_HAT, "מעשי חַתּוּשִׁילִי הראשון (CTH 4)", "comp", "composite-HA.tsv", "CTH-4"),
    "PC": (P_HAT, "סיפורי ההיכל (CTH 8)", "comp", "composite-PC.tsv", "CTH-8"),
    "TP": (P_TEL, "הצהרת תֶּלִיפִּינוּ (CTH 19)", "comp", "composite-TP.tsv", "CTH-19"),
    "AH": (P_APO, "האפולוגיה של חַתּוּשִׁילִי השלישי (CTH 81)", "hist", "HPM/HIST--CTH-81", "CTH-81"),
    # Round 16 run 4 (2026-12-28): Muršili II and his father's Deeds – our composites, and HPM's score of CTH 486
    "TY": (P_TENY, "דברי עשר השנים של מוּרְשִׁילִי השני (CTH 61.I)", "comp", "composite-TY.tsv", "CTH-61"),
    "TW": (P_STEP, "מוּרְשִׁילִי נגד תַּוַנַּנָּה (CTH 70)", "comp", "composite-TW.tsv", "CTH-70"),
    "SP": (P_STEP, "הדיבור שהתמעט למוּרְשִׁילִי (CTH 486)", "besrit", "HPM/BESRIT--CTH-486", "CTH-486"),
    "DS": (P_DEED, "מעשי שׁוּפִּילוּלִיוּמָה (CTH 40)", "comp", "composite-DS.tsv", "CTH-40"),
    # Round 14 run 3 (2026-12-26): the military oaths and the royal instructions – HPM for OS2 and RD, else our composites
    "OS1": (P_OATH, "השבועה הצבאית הראשונה (CTH 427)", "comp", "composite-OS1.tsv", "CTH-427"),
    "OS2": (P_OATH, "השבועה הצבאית השנייה (CTH 493)", "besrit", "HPM/BESRIT--CTH-493", "CTH-493"),
    "RD": (P_WORD, "תוכחת המלך לעבדיו (CTH 272)", "besrit", "HPM/KE--CTH-272", "CTH-272"),
    "KS": (P_WORD, "אל משרתי ההיכל: טוהרת המלך (CTH 265)", "comp", "composite-KS.tsv", "CTH-265"),
    "BG": (P_GOV, "החובות של מושל הגבול (CTH 261)", "comp", "composite-BG.tsv", "CTH-261"),
    "TM": (P_GOV, "החובות של ראש העיר חַתּוּשָׁה (CTH 257)", "comp", "composite-TM.tsv", "CTH-257"),
    "MI": (P_GOV, "דברי תּוּדְחַלִיָּה אל הצבא (CTH 259)", "comp", "composite-MI.tsv", "CTH-259"),
    "PG": (P_GUARD, "החובות של שומרי המלך (CTH 262)", "comp", "composite-PG.tsv", "CTH-262"),
    "OL": (P_LORD, "שבועת האדונים, בני המלך והסריסים (CTH 255.2)", "comp", "composite-OL.tsv", "CTH-255"),
    # Round 15 run 5 (2026-12-26): healing and purification – HPM's editions, and our composite of CTH 409
    "MA1": (P_MAS, "טקס מַשְׁתִּיגָה נגד ריב במשפחה, הנוסח הראשון (CTH 404.1.I)", "besrit", "HPM/BESRIT--CTH-404.1.I", "CTH-404"),
    "MA2": (P_MAS, "טקס מַשְׁתִּיגָה נגד ריב במשפחה, הנוסח השני (CTH 404.1.II)", "besrit", "HPM/BESRIT--CTH-404.1.II", "CTH-404"),
    "MA3": (P_MAS, "טקס מַשְׁתִּיגָה, הנוסח לאדם אחד (CTH 404.1.III)", "besrit", "HPM/BESRIT--CTH-404.1.III", "CTH-404"),
    "PK": (P_OLD, "טקס פַּשְׁקוּוַתִּי (CTH 406)", "besrit", "HPM/BESRIT--CTH-406", "CTH-406"),
    "AL": (P_OLD, "טקס אַלִּי נגד כישוף (CTH 402)", "besrit", "HPM/BESRIT--CTH-402", "CTH-402"),
    "TU": (P_OLD, "טקס הנהר של טוּנַּוִויָה (CTH 409.I)", "comp", "composite-TU.tsv", "CTH-409"),
    "PN": (P_KIZ, "טקס פַּפַּנִיקְרִי: כיסא הלידה שנשבר (CTH 476)", "besrit", "HPM/BESRIT--CTH-476", "CTH-476"),
    "BI": (P_KIZ, "טקס לידה (CTH 477)", "besrit", "HPM/BESRIT--CTH-477", "CTH-477"),
    "AI1": (P_KIZ, "טקס אַמִּיחַתְנָה לאדם שאכל דבר מקולקל (CTH 471)", "besrit", "HPM/BESRIT--CTH-471", "CTH-471"),
    "AI2": (P_KIZ, "טקס אַמִּיחַתְנָה, טוּלְבִּי ומָתִי לבית האל (CTH 472)", "besrit", "HPM/BESRIT--CTH-472", "CTH-472"),
    "ZR": (P_AWAY, "טקס זַרְפִּיָּה נגד מגפה (CTH 757)", "besrit", "HPM/BESRIT--CTH-757", "CTH-757"),
    "AB": (P_AWAY, "טקס אַמְבַּזִּי נגד לשון רעה (CTH 429.1)", "besrit", "HPM/BESRIT--CTH-429.1", "CTH-429"),
    "TA": (P_AWAY, "טקס תַּפַּלַזוּנַאוּלִי נגד מגפה (CTH 424.1)", "besrit", "HPM/BESRIT--CTH-424.1", "CTH-424"),
    "UR": (P_AWAY, "טקס אוּרוּוַנְדָה נגד לשון רעה (CTH 411)", "besrit", "HPM/BESRIT--CTH-411", "CTH-411"),
    "OC": (P_LORD, "שבועת הסריסים (CTH 255.1)", "comp", "composite-OC.tsv", "CTH-255"),
}
# Sections of an HPM edition left out by a measured rule (Round 11 run 4; the user's rule on damaged texts, guidelines §1):
# fewer than a quarter of the section's clauses keep two whole words (or are whole). {KEY: section ids, with the part prefix}
OMIT = {
    "RC": ["§1", "§2", "§6", "§38", "§47"],
    "D1": ["§ 7", "§ 8'", "§ 9'", "§ 32'''", "§ 33''''", "§ 35''''", "§ 36*"],
    "D8": ["§ 1", "§ 2", "§ 3", "§ 4'", "§ 21'''", "§ 22'''", "§ 23''''", "§ 24''''", "§ 25''''", "§ 27''''",
           "§ 29''''", "§ 30''''", "§ 36*", "§ 37**", "§ 38**"],
    "D10": ["§ 6''", "§ 9'''"],
    "D12": ["§ 18", "§ 28"],
    "JS": ["1 § 4'", "1 § 6''", "2 § 1", "2 § 3", "2 § 4'"],
    # Round 14 run 3: fewer than half of the paragraph's clauses are readable
    "OS2": ["§ 1", "§ 2", "§ 5", "§ 6", "§ 7", "§ 8", "§ 9", "§ 10", "§ 16", "§ 17"],
    "RD": ["§ 1'"],
    # Round 15 run 5: a clause is readable when it has no gap, or at least two words for each gap; a paragraph with fewer than half
    # readable clauses is left out (titles and colophons stay). Kuwanni, CTH 474.1 (55 % of its clauses readable), is not taken at all.
    "PK": ["§ 5", "§ 15"],
    "AL": ["§ 17", "§ 36", "§ 37'", "§ 39'"],
    "BI": ["§ 1", "§ 2", "§ 3", "§ 4", "§ 5", "§ 6", "§ 7", "§ 8", "§ 30", "§ 31", "§ 32"],
    "AB": ["§ 2'", "§ 3'", "§ 4'", "§ 26'", "§ 29'", "§ 31'"],
    "TA": ["§ 7'", "§ 8'"],
    "UR": ["§6''"],
}
PROJECT_ORDER = {P_HL: ["HL1", "HL2", "HLPT"], P_IN: ["IN"], P_RIT: ["AS", "UH", "PU", "AM", "AM2"],
                 P_SER: ["IL", "HE"], P_KUM: ["KU", "UL", "LA", "SI"], P_SR: ["SR"], P_TALE: ["ZA", "AP", "EL"],
                 P_TE: ["TE", "SG", "LI", "AZ", "MU"], P_GI: ["GI"],
                 P_SUN: ["ST", "SH", "KZ", "KP", "AA"], P_MUR: ["AR", "TL", "PP", "MP", "GA"],
                 P_LATE: ["MW", "MK", "HP", "PD", "UT"],
                 P_KING: ["RC", "PB"], P_DEAD: ["D1", "D8", "D10", "D12", "BT", "JS"], P_DEEP: ["DG", "NG"],
                 P_VOW: ["OA", "QV"], P_ANI: ["AT"], P_HAT: ["HA", "HT", "PC"], P_TEL: ["TP"], P_APO: ["AH"],
                 P_TENY: ["TY"], P_STEP: ["TW", "SP"], P_DEED: ["DS"],
                 P_OATH: ["OS1", "OS2"], P_WORD: ["RD", "KS"], P_GOV: ["BG", "TM", "MI"], P_GUARD: ["PG"],
                 P_LORD: ["OL", "OC"],
                 P_MAS: ["MA1", "MA2", "MA3"], P_OLD: ["PK", "AL", "TU"], P_KIZ: ["PN", "BI", "AI1", "AI2"],
                 P_AWAY: ["ZR", "AB", "TA", "UR"]}
WITNESSES_HL1 = {"291.1": "HPM/CHiL--CTH-291.1", "291.3": "HPM/CHiL--CTH-291.3", "291.4": "HPM/CHiL--CTH-291.4",
                 "291.5": "HPM/CHiL--CTH-291.5"}
NIQ = "֑-ֽֿ-ׇ"
RITUAL_GLOSS_FOLDERS = ["CTH-394", "CTH-410", "CTH-407", "CTH-391", "CTH-757"]
REND = [os.path.join(ROOT, LAWS, "renderings.md"), os.path.join(ROOT, RIT, "renderings.md"),
        os.path.join(ROOT, MYTH, "renderings.md"), os.path.join(ROOT, PRAY, "renderings.md"),
        os.path.join(ROOT, RIT, "renderings--kingship-and-dead.md"), os.path.join(ROOT, KINGS, "renderings.md"),
        os.path.join(ROOT, LAWS, "renderings--oaths-and-instructions.md"),
        os.path.join(ROOT, RIT, "renderings--healing-and-purity.md")]
MYTH_KEYS = ("IL", "HE", "KU", "UL", "SR", "ZA", "AP", "EL", "TE", "SG", "LI", "AZ", "MU", "LA", "SI", "GI")  # the myth renderings' H-tables apply to these only;
# the law and ritual files' H-tables apply to every Hittite text (2026-10-30, Round 5 run 2)
PRAYER_KEYS = ("ST", "SH", "KZ", "KP", "AA", "AR", "TL", "PP", "MP", "GA", "MW", "MK", "HP", "PD", "UT")
# the prayers (Round 10 run 4) read all four files: the law and ritual tables, the myth tables (their names, the Gen 1–11
# reservations, the dark earth) and their own (the Psalms' and Job's vocabulary, renderings §H…)
RITE_KEYS = tuple(k for p in (P_KING, P_DEAD, P_DEEP, P_VOW) for k in PROJECT_ORDER[p])
# the rites of kingship and the dead (Round 11 run 4) read the law, ritual and myth tables and their own (the fifth file)
KINGS_KEYS = tuple(k for p in (P_ANI, P_HAT, P_TEL, P_APO, P_TENY, P_STEP, P_DEED) for k in PROJECT_ORDER[p])
# the historical texts (Round 12 run 3) read the first four files and their own (the sixth); part II adds its projects here
DUTY_KEYS = tuple(k for p in (P_OATH, P_WORD, P_GOV, P_GUARD, P_LORD) for k in PROJECT_ORDER[p])
# the oaths and instructions (Round 14 run 3) read the law and ritual tables, the kings' and their own (the seventh file)
HEAL_KEYS = tuple(k for p in (P_MAS, P_OLD, P_KIZ, P_AWAY) for k in PROJECT_ORDER[p])
# healing and purification (Round 15 run 5) read the law, ritual and myth tables, the kingship rites' and their own (the eighth file)
NAME_ALIAS = [  # names written with logograms, whose parts would fire the gods' and cities' rows (KINGS_KEYS only)
    (r"\{m\} ?(?:\{d\} ?(?:sîn|xxx|30)|arma)-\{d\} ?(?:[iị]škur|u)\b", "{m}armatarḫunta"),
    (r"\{uru\} ?\{d\} ?u-", "{uru}tarḫuntašša-"), (r"\{m\}urḫi-\{d\} ?u\b", "{m}urḫiteššup"),
    (r"\{m\} ?\{d\} ?lamma", "{m}kurunta"), (r"\{f\} ?dingir(?:\{meš\})?-ir", "{f}maššanauzzi"),
    (r"\{m\}šip+a-lú", "{m}šippaziti"), (r"\{m\.d\}(?:10|u)-mi-im-ma", "{m}tarḫumimma"),
    (r"\{d\}utu-me-et", "{d}utu-ši"),  # PC 4.4 "my Sun", the title
    # Round 16 run 4 (TY, TW, SP, DS)
    (r"\{m\}sum-ma-\{d\}kal", "{m}piyamakurunta"), (r"\{m\}ma-na-pa-\{d\}10", "{m}manapatarḫunta"),
    (r"\{m\.d\}10-(?=za-)", "{m}tarḫunta"), (r"\{m\}lugal-\{d\}30-u[ḫh]", "{m}šarrikušuḫ"),
    (r"\{ḫur\.sag\}a-ri-in-na-an-", "{ḫur.sag}arnan"), (r"\{uru\}ga-aš-ki-lu-", "{uru}gaš˽kilu")]
DOSSIER_DIR = os.path.join(ROOT, "מיתוסים-אוגריתיים", "3-תיק-היום-החמישי")
# The fifth-day dossier's excerpts copied from the myth corpus (checked by `verify <KEY>`): KEY → (the dossier's annotated
# file, span). IL: the dossier's KBo 3.7 i 9–20 (tablet lines, TLHdig) = our clauses 8–17, compared with the Hebrew joined
# (a clause may span two tablet lines). HE: the dossier's key HD (the Round 5 finalization, 2026-11-02) has our own labels
# and base lines, so each of its entries is compared line by line (the transliteration and the `>` line, byte for byte).
DOSSIER = {"IL": (os.path.join(DOSSIER_DIR, "annotated-IL.rtl.md"), (("i9", "i20"), ("8", "17"))),
           "HE": (os.path.join(DOSSIER_DIR, "annotated-HD.rtl.md"), None)}
DOSSIER_IL = DOSSIER["IL"][0]


def pdir(key):
    return os.path.join(ROOT, UNITS[key][0])


def flat(s):
    """A composite / form → lower case, brackets, half-brackets and marks removed (for the licence and formula regexes)."""
    s = unicodedata.normalize("NFC", s)
    s = re.sub(r"[\[\]⸢⸣⟨⟩〈〉«»?!*()<>]", "", s)
    s = s.replace("…", " ").replace("‑", "-")
    s = re.sub(r"\s+", " ", s).strip().lower()
    return s.replace("h", "ḫ")  # some HPM editions (CTH 402, 477) print ḫ as h; Hittite has no other h


_FOLD = str.maketrans("áàéèíìúùÁÀÉÈÍÌÚÙ", "aaeeiiuuaaeeiiuu", "₀₁₂₃₄₅₆₇₈₉")


def fold(s):
    """A TLHdig transliteration (flat) → a normalized form for the regexes written on CHiL's normalized text: the
    syllables joined (`ták-ku` → `takku`), the sign-index accents and subscripts dropped, runs of one vowel written once
    (`ḫu-u-ur-ki-il` → `ḫurkil`, `pa-a-i` → `pai`, `ka-ru-ú` → `karu`). Used beside the raw form, for the composite
    texts (HL2, IN) only (2026-10-25, Sub2: the formulas and gate licences never fired on hyphenated text)."""
    out = []
    for t in s.split():
        t = t.translate(_FOLD)
        if "-" in t and not t.startswith("{"):
            t = t.replace("-", "")
        elif "-" in t:  # keep a determinative's word: {d}utu-ši → {d}utuši
            t = t.replace("-", "")
        t = re.sub(r"([aeiu])\1+", r"\1", t)
        out.append(t)
    return " ".join(out)


def alias(f):
    for rx, name in NAME_ALIAS:
        f = re.sub(rx, name, f)
    return f


def src_forms(key, text):
    """The forms of a base line the names / formulas regexes are tried on: the flat line, and for a composite also folded."""
    f = alias(flat(text)) if key in KINGS_KEYS else flat(text)
    return [f, fold(f)] if UNITS[key][2] == "comp" else [f]


# ---------------------------------------------------------------- base texts
_DATA = {}
_TLH = {}


def tlh_ms(cth, stem):
    k = (cth, stem)
    if k not in _TLH:
        p = os.path.join(SRC, "TLHdig", cth, stem + ".xml")
        _TLH[k] = tlh2md.parse(p) if os.path.exists(p) else []
    return _TLH[k]


def full_label(ln):
    """A TLHdig line's label with its fragment, as `tlh2md.py lines` prints it (`{5} Vs. 2′`): the bare label repeats
    in a join of several fragments (KBo 25.85+ has ten), so a composite names a joined manuscript's lines this way."""
    return f"{{{ln['frag']}}} {ln['label']}" if ln.get("frag") else ln["label"]


def find_lines(cth, stem, lab):
    """The lines of a TLHdig manuscript with this label: the full label (with the fragment) first, else the bare one."""
    lab = lab.strip()
    k = 0
    if "#" in lab:  # `{1} 1′#2`: the 2nd line with that label (TLHdig repeats some labels even with the fragment)
        lab, k = lab.rsplit("#", 1)[0].strip(), int(lab.rsplit("#", 1)[1])
    L = tlh_ms(cth, stem)
    hit = [ln for ln in L if full_label(ln) == lab] or [ln for ln in L if ln["label"] == lab]
    return hit[k - 1:k] if k else hit


_FORMIDX = {}


def form_index(cth):
    """{plain hyphenated form: [(lemma, gloss, morph)]} over every TLHdig manuscript of the CTH folder."""
    if cth in _FORMIDX:
        return _FORMIDX[cth]
    idx = {}
    folders = RITUAL_GLOSS_FOLDERS if cth in RITUAL_GLOSS_FOLDERS else [cth]
    for f in [x for c in folders for x in glob.glob(os.path.join(SRC, "TLHdig", c, "*.xml"))]:
        for ln in tlh2md.parse(f):
            for w in ln["words"]:
                g = tlh2md.gloss(w)
                if g:
                    idx.setdefault(_plainform(w["form"]), [])
                    if g not in idx[_plainform(w["form"])]:
                        idx[_plainform(w["form"])].append(g)
    _FORMIDX[cth] = idx
    return idx


def _plainform(f):
    return re.sub(r"[\[\]⸢⸣?!*〈〉⟨⟩]", "", f).strip()


def read_comp(key):
    p = os.path.join(pdir(key), UNITS[key][3])
    out = []
    if not os.path.exists(p):
        return out
    with open(p, encoding="utf-8") as f:
        for r in csv.reader(f, delimiter="\t"):
            if not r or r[0].startswith("#") or r[0] == "label":
                continue
            r += [""] * (8 - len(r))
            out.append({"label": r[0].strip(), "sec": r[1].strip(), "ms": r[2].strip(), "mslines": r[3].strip(),
                        "text": r[4].strip(), "wit": r[5].strip(), "note": r[6].strip(), "akk": r[7].strip()})
    return out


def rows(key):
    """[{label, sec, hl, text, words:[(form, lemma, gloss)], mss:[(sig, label, text)], tr}]"""
    if key in _DATA:
        return _DATA[key]
    proj, title, kind, base, cth = UNITS[key]
    out = []
    if kind in ("chil", "besrit", "myth", "gebet", "hdivt", "hist"):
        parts = base if isinstance(base, list) else [("", base)]
        idx = form_index(cth) if cth else {}
        for pre, b in parts:
            out += _hpm_rows(key, kind, pre, b, idx, out)
    else:
        for r in read_comp(key):
            words = []
            mss = []
            for part in r["mslines"].split(" + "):
                for ln in find_lines(cth, r["ms"], part)[:1]:
                    words += [(w["form"], "", tlh2md.gloss(w)) for w in ln["words"]]
                    mss.append((r["ms"], full_label(ln), ln["text"]))
            if words and " ".join(t for _, _, t in mss) != r["text"]:
                # a row that is part of a manuscript line (split at a § boundary) or restored: keep only the words of
                # its own text, so that a neighbouring §'s word cannot license a gate here (2026-10-25, Sub2)
                own = {_plainform(t) for t in r["text"].split()}
                kept = [w for w in words if _plainform(w[0]) in own]
                words = kept if kept else words
            for wtn in [x.strip() for x in r["wit"].split(";") if x.strip()]:
                if ":" in wtn:
                    st, lab = wtn.split(":", 1)
                    for ln in find_lines(cth, st.strip(), lab)[:1]:
                        mss.append((st.strip(), full_label(ln), ln["text"]))
            for part in [x.strip() for x in r["akk"].split(";") if x.strip()]:  # the Akkadian version of a bilingual
                st, lab = part.split(":", 1)
                for ln in find_lines(cth, st.strip(), lab)[:1]:
                    mss.append(("Akk. " + st.strip(), full_label(ln), ln["text"]))
            out.append({"label": r["label"], "sec": r["sec"], "hl": r["sec"], "sectitle": r["sec"], "text": r["text"],
                        "words": words, "mss": mss, "tr": "", "trlang": "", "note": r["note"]})
    _DATA[key] = out
    return out


def _hpm_rows(key, kind, pre, base, idx, done):
    """The rows of one HPM edition (CHiL, BESRIT, MYTH); `pre` = the label prefix of a multi-edition KEY."""
    out = []
    d = json.load(open(os.path.join(SRC, base, "edition.json"), encoding="utf-8"))
    secs = {s["id"]: s for s in d["sections"]}
    for c in d["clauses"]:
        if (f"{pre} {c['sec']}" if pre else c["sec"]) in OMIT.get(key, ()):
            continue
        if key == "RD" and not c["master"].strip():
            continue  # HPM's closing "the text breaks off", printed as a second clause 35
        if kind == "hist" and not c["master"].strip() and out:
            out[-1]["mss"] = out[-1]["mss"] + c["mss"]  # HPM misnumbered one copy's line of CTH 81 [27] as [7]
            continue
        words = []
        if c["words"]:
            words = [(w[0], w[2] if len(w) > 2 else "", w[1]) for w in c["words"] if w[0] not in ("…", "[…]", "[…", "…]")]
        elif idx:
            seen = set()
            for sig, lab, tx in c["mss"]:
                for fm in tx.split():
                    pf = _plainform(fm)
                    if pf in idx and pf not in seen:
                        seen.add(pf)
                        words.append((fm, "", " | ".join(idx[pf][:3])))
        if not c["master"].strip() and any(m[0] == "--" for m in c["mss"]):
            # hpm2md read the composite as a manuscript named "--" (LA 1:82; 2026-11-14, Round 8 run 5)
            c = dict(c, master=[m[2] for m in c["mss"] if m[0] == "--"][0], mss=[m for m in c["mss"] if m[0] != "--"])
        s = secs.get(c["sec"], {})
        sec = c["sec"]
        hl = c.get("hl") or s.get("hl", "")
        lab = c["n"]
        if kind == "chil" and not sec and (done or out):
            # the colophons: CHiL numbers each one's clauses from 1 again (HL1: 1, 1, 2, 3), so give them
            # unique labels col1, col2 … in the edition's order (fixed 2026-10-25, Round 4 run 6 sub 1)
            ncol = sum(1 for o in done + out if o["label"].startswith("col")) + 1
            lab, hl, sec = "col%d" % ncol, "colophon", "colophon"
            s = {"title": "Colofone"}
        elif kind == "chil" and not sec and key == "HL1":
            hl = "1"  # CHiL has no heading before HL 1
        if any(o["label"] == lab for o in out) and kind in ("myth", "gebet", "besrit", "hist"):
            lab = lab + "b"  # HPM numbers a clause twice (MU 178 / 178: the second stands for 180): 178b (2026-11-14)
        if pre:
            lab, sec = f"{pre}:{lab}", f"{pre} {sec}"
            s = {"title": f"{pre} {s.get('title', c['sec'])}"}
        out.append({"label": lab, "sec": sec, "hl": hl, "sectitle": s.get("title", sec), "text": c["master"],
                    "words": words, "mss": c["mss"], "tr": c["tr"], "trlang": c.get("trlang", "")})
    return out


def order(key):
    return [r["label"] for r in rows(key)]


def row(key, lab):
    for r in rows(key):
        if r["label"] == lab:
            return r
    return None


def license_text(key, lab):
    r = row(key, lab)
    if not r:
        return ""
    lems = " ".join(f"{flat(w[1])} {w[2].lower()}" for w in r["words"])
    if UNITS[key][2] == "comp":  # TLHdig lemmas are written `ḫurk=el-`, `ḫara=ttar`: add them without the `=`
        lems += " | " + lems.replace("=", "") + " | " + fold(flat(r["text"]))
    # an empty composite (HPM's `b` clauses, MW 131b …): the manuscripts' lines license the gates (2026-12-22)
    txt = r["text"] if r["text"].strip() else " ".join(m[2] for m in r["mss"])
    txt = alias(flat(txt)) if key in KINGS_KEYS else flat(txt)
    if key in KINGS_KEYS:  # the Akkadian version's line licenses the words translated from it
        txt += "".join(" | " + flat(m[2]) for m in r["mss"] if m[0].startswith("Akk"))
    return f"{txt} | {lems}"


# ---------------------------------------------------------------- annotated files
def annotated_path(key):
    return os.path.join(pdir(key), f"annotated-{key}.rtl.md")


def translation_path(key):
    return os.path.join(pdir(key), f"translation-{key}.rtl.md")


def read_annotated(key):
    p = annotated_path(key)
    if not os.path.exists(p):
        return None
    heb, seq, src, body, probs = {}, [], {}, {}, []
    cur = None
    for l in open(p, encoding="utf-8"):
        l = l.rstrip("\n")
        m = re.match(r"^### (\S+)\s*$", l)
        if m:
            cur = m.group(1)
            if cur in heb:
                probs.append(f"duplicate entry {cur}")
            heb[cur], body[cur] = [], []
            seq.append(cur)
            continue
        if l.startswith("## ") or l.startswith("# "):
            cur = None
            continue
        if cur is None:
            continue
        body[cur].append(l)
        if l.startswith("> "):
            heb[cur].append(l[2:].strip())
        elif l.startswith("`") and cur not in src and not heb[cur]:
            src[cur] = l.strip()
    for k, v in heb.items():
        if len(v) != 1:
            probs.append(f"entry {k}: {len(v)} '>' lines")
    return ({k: (v[0] if v else "") for k, v in heb.items()}, seq, src,
            {k: "\n".join(v) for k, v in body.items()}, probs)


def present_keys():
    return [k for k in UNITS if os.path.exists(annotated_path(k))]


def all_hebrew():
    out = {}
    for k in present_keys():
        a = read_annotated(k)
        out[k] = a[0] if a else {}
    return out


def strip_marks(s):
    s = re.sub(r"\[\^[^\]]+\]", "", s)
    s = re.sub(r"\{[^{}:]*: ?([^{}]*)\}", r"\1", s)  # `{אכדית: words}`: the words are checked, the tag is not
    s = re.sub(r"\{[^}]*\}", "", s)
    s = re.sub(r"[\[\]⟨⟩*?\"'“”״]", "", s)
    s = re.sub(rf"[{NIQ}]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def nopunct(h):
    return re.sub(r"\s+", " ", re.sub(r"[.,;:!–—]", " ", h)).strip()


# ---------------------------------------------------------------- renderings tables (hittite-renderings.md)
_TCACHE = {}


def _rend_for(key):
    if key is None:
        return REND
    if key in RITE_KEYS:
        return REND[:3] + REND[4:5]  # not the prayers' tables
    if key in HEAL_KEYS:
        return REND[:3] + REND[4:5] + REND[7:8]
    if key in KINGS_KEYS:
        return REND[:4] + REND[5:6]
    if key in DUTY_KEYS:
        return REND[:2] + REND[5:7]
    if key in PRAYER_KEYS:
        return REND[:4]
    return REND[:3] if key in MYTH_KEYS else REND[:2]


def _table(section_prefix, paths=None):
    out = []
    for path in (paths or REND):
        if os.path.exists(path):
            ck = (section_prefix, path, os.path.getmtime(path))
            if ck not in _TCACHE:
                _TCACHE[ck] = _table1(section_prefix, path)
            out += _TCACHE[ck]
    return out


def _table1(section_prefix, path):
    out = []
    insec = False
    for l in open(path, encoding="utf-8"):
        if l.startswith("## ") or l.startswith("### "):
            insec = l.lstrip("#").strip().startswith(section_prefix)
            continue
        if insec and l.startswith("|") and not l.startswith("|---"):
            cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", l.strip().strip("|"))]
            out.append(cells)
    return out


def _bt(c):
    """A table cell `regex` → regex (the backticks stripped)."""
    c = c.strip()
    m = re.fullmatch(r"`(.*)`", c)
    return m.group(1) if m else c


def names(key=None):
    """[(source regex on flat composite, Hebrew vocalized, Hebrew plain, ★)] from renderings §H2. A Hebrew cell may give
    alternatives, `` `A` \\| `B` `` (the Sun-deity {D}UTU: `אֵל הַשֶּׁמֶשׁ` or, in a prayer to a Sun-goddess, `אֵלַת הַשֶּׁמֶשׁ`;
    2026-12-21, Round 10 run 4): then the plain field is a tuple and any alternative satisfies the check."""
    out = []
    for cells in _table("H2.", _rend_for(key)):
        if len(cells) < 3 or cells[0].lower().startswith("source") or not cells[1].strip("` "):
            continue
        alts = [a.strip().strip("`").replace(" ★", "") for a in cells[1].split(" | ")]
        heb = alts[0]
        hp = strip_marks(heb) if len(alts) == 1 else tuple(strip_marks(a) for a in alts)
        out.append((_bt(cells[0]), heb, hp, "★" in cells[2] or "★" in cells[1]))
    if key in HEAL_KEYS:  # Zarpiya: the Sumerogram of Marduk writes Šanta (this file's own row)
        out = [n for n in out if n[1] != "מַרְדּוּךְ"]
    return out


def reserved(key=None):
    """[(Hebrew regex, licence regex or None, why)] from §3 (reserved: licence 'NEVER') and §4 (gated)."""
    out = []
    for sec in ("H3.", "H4."):
        for cells in _table(sec, _rend_for(key)):
            if len(cells) < 3 or cells[0].lower().startswith("hebrew"):
                continue
            hx = _bt(cells[0])
            lx = _bt(cells[1])
            if not hx:
                continue
            out.append((hx, None if lx.upper() == "NEVER" else lx, cells[2]))
    return out


def traps(key=None):
    out = []
    for cells in _table("H6.", _rend_for(key)):
        if len(cells) < 3 or cells[0].lower().startswith("unvocalized"):
            continue
        out.append((_bt(cells[0]), _bt(cells[1]), cells[2]))
    return out


def formula_scope(note):
    """The KEYs a formula is scoped to, from `[keys: HL1 HL2 HLPT]` in its Note cell (None = every key that reads the
    table). F8, *pāi* `ייתן`, is the Laws' formula: in the myths and rituals *pāi* is also "give!" and the narrative
    present (the Round 5 finalization, 2026-11-02)."""
    m = re.search(r"\[keys: ([A-Z0-9 ]+)\]", note)
    return m.group(1).split() if m else None


def formulas(key=None):
    out = []
    for cells in _table("H5.", _rend_for(key)):
        if len(cells) < 4 or not re.match(r"^F\d+$", cells[0]):
            continue
        sc = formula_scope(cells[3])
        if key is not None and sc is not None and key not in sc:
            continue
        out.append((cells[0], _bt(cells[1]), _bt(cells[2]), cells[3]))
    return out


W = r"(?<![א-ת])"
E = r"(?![א-ת])"


def lic(rx, key, lab):
    return rx is not None and re.search(rx, license_text(key, lab)) is not None


def _heb_has(plain, h):
    h = strip_marks(h)
    # plene spelling of a name whose table form strips to the defective (`גִּלְגָּמֶשׁ` → `גלגמש`, plain `גילגמש`;
    # 2026-11-14, Round 8 run 5): a mater lectionis may stand between any two letters
    rx = "".join(re.escape(c) + ("[יו]?" if c not in " ־" else "") for c in h)
    if re.search(r"(?<![א-ת])[ובלמהכש]{0,3}" + rx + r"(?![א-ת])", plain):
        return True
    for c in {h, h.replace("־", " ")}:
        if re.search(r"(?<![א-ת])[ובלמהכש]{0,3}" + re.escape(c) + r"(?![א-ת])", plain.replace("־", " ") if " " in c else plain):
            return True
    words = re.split(r"[\s,.;:!?–—()\[\]־]+", plain)
    for w in words:
        for k in range(0, 4):
            if re.fullmatch(r"[ובלמהכש]{0,3}", w[:k]) and w[k:] == h:
                return True
    return False


def _find_word(heb, hp):
    """The word of `heb` that begins the name `hp` (for the first-occurrence vocalization check). Brackets inside a word
    are ignored (`[לִיחְ]זִינָה`), and a word equal to the name's first word counts only where the name's other words follow
    (an unvocalized preposition `אל` before `אֵל הַסְּעָרָה` is not the name: fixed 2026-11-14, Round 8 run 5)."""
    heb = re.sub(r"\{[^{}:]*: ?([^{}]*)\}", r"\1", heb)
    parts = [x for x in re.split(r"[\s־]+", strip_marks(hp)) if x]
    ws = [w for w in re.split(r"[\s־,.;:!?–—()]+", heb) if w]
    same = lambda p, q: re.fullmatch("".join(re.escape(c) + "[יו]?" for c in q), p)  # the matres that _heb_has allows
    ps = [strip_marks(w.replace("[", "").replace("]", "")) for w in ws]
    for i, p in enumerate(ps):
        for k in range(0, 4):
            if re.fullmatch(r"[ובלמהכש]{0,3}", p[:k]) and same(p[k:], parts[0]) and ps[i + 1:i + len(parts)] == parts[1:]:
                return ws[i]
    return ""


def check_line(key, lab, heb, body, out, first_seen=None):
    bad = 0
    plain = strip_marks(heb)
    r = row(key, lab) or {"text": "", "words": []}
    sfs = src_forms(key, r["text"])
    for rx, allow, why in reserved(key):
        try:
            m = re.search(rx, plain)
        except re.error as e:
            out.append(f"BAD REGEX {rx}: {e}")
            bad += 1
            continue
        if m and not lic(allow, key, lab):
            if re.search(r"\[היתר שער: [^\]]*" + re.escape(m.group(0).strip()), body):
                continue
            out.append(f"RESERVED {key} {lab}: «{m.group(0).strip()}» – {why}\n    {heb}\n    src: {r['text']}")
            bad += 1
    for srx, hv, hp, star in names(key):
        if not any(re.search(srx, f) for f in sfs):
            continue
        if isinstance(hp, tuple):  # alternatives: the first one the line has (else the first)
            hp = next((h for h in hp if _heb_has(plain, h)), hp[0])
        if not _heb_has(plain, hp) and "[היתר שם: " not in body:
            out.append(f"NAME {key} {lab}: `{srx}` → {hv} (renderings §H2) is not in the line\n    {heb}")
            bad += 1
        elif first_seen is not None and hp not in first_seen and _heb_has(plain, hp):
            first_seen.add(hp)
            if not re.search(rf"[{NIQ}]", _find_word(heb, hp)):
                out.append(f"VOCALIZE {key} {lab}: the first occurrence of {hv} in the file must be vocalized\n    {heb}")
                bad += 1
    for rx, cond, why in traps(key):
        if re.search(rx, heb) and (not cond or cond == "." or re.search(cond, license_text(key, lab))):
            out.append(f"UNVOCALIZED {key} {lab}: {why}\n    {heb}")
            bad += 1
    for fid, grx, hrx, _ in formulas(key):
        if any(re.search(grx, f) for f in sfs) and not re.search(hrx, nopunct(plain)) and "[סטייה מן הנוסחה" not in body:
            out.append(f"FORMULA {key} {lab}: {fid} `{grx}` → `{hrx}` (renderings §H5)\n    {heb}\n    src: {r['text']}")
            bad += 1
    return bad


def translation_lines(key):
    p = translation_path(key)
    if not os.path.exists(p):
        return None
    out, seq = {}, []
    for l in open(p, encoding="utf-8"):
        m = re.match(r"^\*\*([^*]+)\*\* (.*)$", l.rstrip("\n"))
        if m:
            out[m.group(1)] = re.sub(r"\[\^[^\]]+\]", "", m.group(2)).rstrip()
            seq.append(m.group(1))
    return out, seq


def verify(keys, strict=False):
    keys = keys or present_keys()
    bad = 0
    for key in keys:
        if key not in UNITS:
            print(f"unknown KEY {key}")
            bad += 1
            continue
        a = read_annotated(key)
        if a is None:
            print(f"{key}: no annotated file yet")
            bad += strict
            continue
        heb, seq, src, body, probs = a
        ordr = order(key)
        txt = open(annotated_path(key), encoding="utf-8").read()
        for p in probs:
            print(f"{key}: {p}")
            bad += 1
        missing = [x for x in ordr if x not in heb]
        extra = [x for x in seq if x not in ordr]
        if missing:
            if "טרם תורגם" in txt and not strict:
                print(f"{key}: note: {len(missing)} line(s) not yet drafted (placeholder): {missing[0]} … {missing[-1]}")
            else:
                print(f"{key}: missing in annotated: {missing[:30]}{' …' if len(missing) > 30 else ''}")
                bad += 1
        if extra:
            print(f"{key}: entries not in the base: {extra}")
            bad += 1
        if [x for x in seq if x in ordr] != [x for x in ordr if x in heb]:
            print(f"{key}: entries out of the base's order")
            bad += 1
        msgs, first_seen = [], set()
        for k in seq:
            if not heb[k].strip():
                print(f"{key} {k}: empty '>' line")
                bad += 1
            s = src.get(k)
            r = row(key, k)
            if s is None:
                print(f"{key} {k}: no backticked source line")
                bad += 1
            elif s == "`@`":
                print(f"{key} {k}: `@` not filled (run fill)")
                bad += 1
            elif r and s.strip("`") != r["text"]:
                print(f"{key} {k}: source line differs from the base\n    A: {s}\n    B: `{r['text']}`")
                bad += 1
            bad += check_line(key, k, heb[k], body.get(k, ""), msgs, first_seen)
        for m in msgs:
            print(m)
        tr = translation_lines(key)
        if tr is not None:
            tl, tseq = tr
            if tseq != seq:
                print(f"{key}: translation line list differs from annotated ({len(tseq)} vs {len(seq)})")
                bad += 1
            for k in seq:
                if k in tl and tl[k] != heb[k]:
                    print(f"{key} {k}: translation != annotated\n   T: {tl[k]}\n   A: {heb[k]}")
                    bad += 1
        print(f"{key}: {len(seq)} annotated entries (base {len(ordr)})" + ("" if tr is None else f", {len(tr[1])} translation lines"))
    allh = all_hebrew()
    groups = {}
    for k2 in UNITS:
        for r in rows(k2):
            nk = flat(r["text"])
            if nk and len(nk.split()) >= 3:
                groups.setdefault(nk, []).append((k2, r["label"]))
    nd = 0
    print("\nRepeated lines (identical composite) with different Hebrew (justify in the apparatus or fix):")
    for nk, lst in groups.items():
        hs = [(k2, lab, allh.get(k2, {}).get(lab)) for k2, lab in lst]
        hs = [h for h in hs if h[2]]
        if len(hs) < 2 or (keys and not any(h[0] in keys for h in hs)):
            continue
        if len({nopunct(strip_marks(h[2])) for h in hs}) > 1:
            nd += 1
            print(f"- {nk}")
            for k2, lab, h in hs:
                print(f"    {k2} {lab}: {h}")
    for dk in DOSSIER:
        if dk in keys or not keys:
            bad += dossier_check(dk)
    print(f"\n{nd} repeated-line difference(s); problems: {bad}")
    return bad == 0


# ---------------------------------------------------------------- the fifth-day dossier's excerpts (IL, HE)
IL_DOSSIER_SPAN = DOSSIER["IL"][1]  # KBo 3.7 i 9–20 (the dossier's tablet lines) = HPM CTH 321 clauses 8–17


def _join_heb(heb, seq, a, b):
    i, j = seq.index(a), seq.index(b)
    return re.sub(r"\s+", " ", " ".join(heb[x] for x in seq[i:j + 1])).strip()


def dossier_revisions(key="IL"):
    """[(the dossier's string, our string, why)] from the myth renderings §H8: revisions of a dossier excerpt made here
    and recorded for the lead (who applies them to the dossier and deletes the rows). A row is `| KEY | dossier | ours |
    why |` (KEY = IL or HE); a three-column row (the table before 2026-11-02) is IL's. An empty table = nothing pending."""
    out = []
    for cells in _table("H8.", [REND[2]]):
        if len(cells) >= 4 and cells[0] in DOSSIER and cells[1].startswith("`"):
            if cells[0] == key:
                out.append((_bt(cells[1]), _bt(cells[2]), cells[3]))
        elif len(cells) >= 3 and cells[0].startswith("`") and key == "IL":
            out.append((_bt(cells[0]), _bt(cells[1]), cells[2]))
    return out


def _read_dossier(path):
    """The dossier file's entries: ({label: `>` line}, [labels], {label: the backticked base line})."""
    dh, dseq, dsrc = {}, [], {}
    cur = None
    for l in open(path, encoding="utf-8"):
        l = l.rstrip("\n")
        m = re.match(r"^### (\S+)\s*$", l)
        if m:
            cur = m.group(1)
            dseq.append(cur)
        elif l.startswith("## ") or l.startswith("# "):
            cur = None
        elif cur and l.startswith("> "):
            dh[cur] = l[2:].strip()
        elif cur and l.startswith("`") and cur not in dsrc and cur not in dh:
            dsrc[cur] = l.strip()
    return dh, dseq, dsrc


def dossier_check(key):
    """The dossier's copy of our KEY's lines must equal ours, after the pending revisions of §H8 are applied to the
    dossier's text. IL: our IL 8–17 = the dossier's KBo 3.7 i 9–20, the Hebrew joined. HE: every entry of the dossier's
    annotated-HD has our label, and its transliteration and `>` line equal ours, byte for byte. Returns the problems."""
    path, span = DOSSIER[key]
    tag = f"{key} ↔ dossier ({os.path.basename(path)})"
    if not os.path.exists(path) or not os.path.exists(annotated_path(key)):
        return 0
    dh, dseq, dsrc = _read_dossier(path)
    heb, seq, src, _, _ = read_annotated(key)
    revs = dossier_revisions(key)
    if span:
        (da, db), (oa, ob) = span
        if oa not in seq or ob not in seq or any(not heb.get(x) for x in seq[seq.index(oa):seq.index(ob) + 1]):
            print(f"{tag}: {oa}–{ob} not drafted yet")
            return 0
        d = _join_heb(dh, dseq, da, db)
        for a, b, why in revs:
            if a not in d:
                print(f"{tag}: the pending revision's dossier string is not in the dossier (applied already?): «{a}»")
                return 1
            d = d.replace(a, b, 1)
        o = _join_heb(heb, seq, oa, ob)
        if d != o:
            sm = difflib.SequenceMatcher(None, d, o)
            print(f"{tag}: {oa}–{ob} differ from the dossier's {da}–{db} (+ §H8 revisions):")
            for op, i1, i2, j1, j2 in sm.get_opcodes():
                if op != "equal":
                    print(f"    {op}: dossier «{d[max(0, i1 - 15):i2 + 15]}» / ours «{o[max(0, j1 - 15):j2 + 15]}»")
            return 1
        print(f"{tag}: identical ({len(revs)} pending revision(s) for the lead, renderings §H8)")
        return 0
    bad = 0
    used = set()
    for lab in dseq:
        if lab not in seq:
            print(f"{tag}: the dossier's entry {lab} is not one of our labels")
            bad += 1
            continue
        if dsrc.get(lab) != src.get(lab):
            print(f"{tag} {lab}: transliteration differs\n    dossier: {dsrc.get(lab)}\n    ours:    {src.get(lab)}")
            bad += 1
        d = dh.get(lab, "")
        for n, (a, b, why) in enumerate(revs):
            if a in d:
                d = d.replace(a, b, 1)
                used.add(n)
        if d != heb.get(lab, ""):
            print(f"{tag} {lab}: '>' line differs (+ §H8 revisions)\n    dossier: {d}\n    ours:    {heb.get(lab, '')}")
            bad += 1
    for n, (a, b, why) in enumerate(revs):
        if n not in used:
            print(f"{tag}: the pending revision's dossier string is not in the dossier (applied already?): «{a}»")
            bad += 1
    if not bad:
        print(f"{tag}: {len(dseq)} entries identical ({len(revs)} pending revision(s) for the lead, renderings §H8)")
    return bad


def dossier_il_check():
    return dossier_check("IL")


# ---------------------------------------------------------------- data, tr, fill, lemma, lexmap, grep
def _corpus():
    return [(k2, r["label"], flat(r["text"])) for k2 in UNITS for r in rows(k2)]


def _similar(key, lab, nk, corpus, allh, thr=0.82):
    out = []
    for k2, l2, n2 in corpus:
        if (k2, l2) == (key, lab) or not n2:
            continue
        if n2 == nk:
            rr = 1.0
        elif len(nk.split()) >= 4 and abs(len(n2) - len(nk)) < 0.35 * len(nk):
            sm = difflib.SequenceMatcher(None, nk, n2)
            if sm.real_quick_ratio() < thr or sm.quick_ratio() < thr:  # cheap upper bounds first
                continue
            rr = sm.ratio()
            if rr < thr:
                continue
        else:
            continue
        out.append((rr, k2, l2, n2, allh.get(k2, {}).get(l2) or "(not yet drafted)"))
    out.sort(key=lambda x: -x[0])
    return out


def _span(key, a=None, b=None):
    rs = rows(key)
    labs = [r["label"] for r in rs]
    i = labs.index(a) if a else 0
    j = labs.index(b) if b else (i if a else len(rs) - 1)
    return rs[i:j + 1]


_WIT = {}


def witnesses_by_hl(hl):
    if not _WIT:
        for v, b in WITNESSES_HL1.items():
            p = os.path.join(SRC, b, "edition.json")
            if not os.path.exists(p):
                continue
            d = json.load(open(p, encoding="utf-8"))
            secs = {s["id"]: s for s in d["sections"]}
            for c in d["clauses"]:
                h = secs.get(c["sec"], {}).get("hl", "") or ("1" if v == "291.1" and not c["sec"] else "")
                for one in re.split(r"\s+e\s+|,\s*", h):
                    _WIT.setdefault(one.strip(), []).append((v, c["n"], c["master"]))
    return _WIT.get(hl, [])


def cmd_units():
    for k, u in UNITS.items():
        n = len(rows(k))
        print(f"{k}\t{u[0]}\t{n} lines\t{u[2]}:{u[3]}\t{u[1]}\t{'drafted' if os.path.exists(annotated_path(k)) else ''}")


def cmd_data(key, a=None, b=None):
    corpus = _corpus()
    allh = all_hebrew()
    nm, fs, rs_ = names(key), formulas(key), reserved(key)
    sp = _span(key, a, b)
    print(f"# {key} ({UNITS[key][1]}): line data {sp[0]['label']}–{sp[-1]['label']}\n")
    print("Words: form – lemma \"German gloss\" morphology (CHiL / TLHdig: a machine-assisted annotation, often "
          "unselected: check every form that carries a tense, a parallel or a gate; CHD per word: `chd <word>`).\n")
    lastsec = None
    for r in sp:
        if r["sec"] != lastsec:
            lastsec = r["sec"]
            print(f"## § {r['sectitle'] or r['sec']}" + (f"  [HL {r['hl']}]" if r.get("hl") and key.startswith("HL") else ""))
            if key == "HL1" and r.get("hl"):
                for one in re.split(r"\s+e\s+", r["hl"]):
                    w = witnesses_by_hl(one.strip())
                    if w:
                        print(f"- other versions of HL {one} (CHiL; for the apparatus: note every difference):")
                        for v, n, t in w:
                            print(f"    {v} {n}: `{t}`")
            print()
        print(f"### {r['label']}")
        print(f"`{r['text']}`")
        if r.get("note"):
            print(f"- composite note: {r['note']}")
        for w in r["words"]:
            print(f"- `{w[0]}` – {w[1]} \"{w[2]}\"" if w[1] else f"- `{w[0]}` – {w[2]}")
        for sig, lab, tx in r["mss"]:
            print(f"- ms {sig} {lab}: `{tx}`")
        srcf = flat(r["text"])
        sfs = src_forms(key, r["text"])
        nn = [(h, st) for srx, h, hp, st in nm if any(re.search(srx, f) for f in sfs)]
        if nn and "--blind" not in sys.argv:
            print("- NAMES (renderings §H2): " + "; ".join(h for h, st in nn))
        for fid, grx, hrx, note in fs:
            if "--blind" not in sys.argv and any(re.search(grx, f) for f in sfs):
                print(f"- FORMULA {fid}: `{hrx}` ({note})")
        lt = license_text(key, r["label"])
        gated = [why for hx, lx, why in rs_ if lx and re.search(lx, lt)]
        if gated and "--blind" not in sys.argv:
            print("- GATES licensed here: " + "; ".join(gated))
        if srcf and len(srcf.split()) >= 3 and "--blind" not in sys.argv:
            for rr, k2, l2, n2, h in _similar(key, r["label"], srcf, corpus, allh)[:5]:
                print(f"- {'identical' if rr == 1.0 else f'similar {rr:.2f}'}: {k2} {l2} → {h}")
        print()


def cmd_tr(key, a=None, b=None):
    for r in _span(key, a, b):
        print(f"**{r['label']}** {r['tr'] or '(no rank-3 translation in the base)'}")


def cmd_fill(path):
    path = os.path.abspath(path)
    m = re.search(r"annotated-([A-Z0-9]+)\.rtl\.md$", path)
    if not m or m.group(1) not in UNITS:
        sys.exit("not an annotated-<KEY>.rtl.md file")
    key = m.group(1)
    text = open(path, encoding="utf-8").read().split("\n")
    cur, n = None, 0
    for i, ln in enumerate(text):
        mm = re.match(r"^### (\S+)\s*$", ln)
        if mm:
            cur = mm.group(1)
            continue
        if ln.strip() == "`@`" and cur:
            r = row(key, cur)
            if r:
                text[i] = "`" + r["text"] + "`"
                n += 1
            else:
                print(f"no base line {cur}")
    open(path, "w", encoding="utf-8").write("\n".join(text))
    print(f"{os.path.basename(path)}: {n} lines filled")


def cmd_lemma(pat):
    rx = re.compile(pat, re.I)
    allh = all_hebrew()
    n = 0
    for k in UNITS:
        for r in rows(k):
            hit = [w for w in r["words"] if rx.search(w[0]) or rx.search(w[1]) or rx.search(w[2])] or \
                  ([("(composite)", "", "")] if rx.search(r["text"]) else [])
            if hit:
                n += 1
                h = allh.get(k, {}).get(r["label"])
                print(f"{k} {r['label']}: {', '.join(w[0] for w in hit)}  `{r['text']}`\n    {h or '(not yet drafted)'}")
    print(f"{n} line(s)")


_PIRUK = re.compile(r"`([^`]+)`\s*–\s*([^\s(\"„“,;]+)[^;]*?\(\"([^\"]+)\"\)")


def cmd_lexmap(pat=None):
    m = {}
    for k in present_keys():
        heb, seq, src, body, _ = read_annotated(k)
        for lab in seq:
            for l in body[lab].split("\n"):
                if not l.startswith("- **פירוק:**"):
                    continue
                for seg in re.split(r";\s+(?=`)", l[len("- **פירוק:**"):]):
                    mm = _PIRUK.search(seg)
                    if mm:
                        lem = mm.group(2).strip().lower()
                        hb = strip_marks(mm.group(3))
                        if lem:
                            m.setdefault(lem, {}).setdefault(hb, []).append(f"{k} {lab}")
    rx = re.compile(pat) if pat else None
    for lem in sorted(m):
        if rx and not (rx.search(lem) or any(rx.search(h) for h in m[lem])):
            continue
        hs = m[lem]
        flag = "  ← more than one Hebrew" if len(hs) > 1 else ""
        print(f"{lem}: " + "; ".join(f"{h} ({len(v)}: {', '.join(v[:4])}{'…' if len(v) > 4 else ''})" for h, v in hs.items()) + flag)
    inv = {}
    for lem, hs in m.items():
        for h in hs:
            inv.setdefault(h, set()).add(lem)
    coll = {h: ls for h, ls in inv.items() if len(ls) > 1}
    if coll and not pat:
        print("\nOne Hebrew word for several lemmas (check each):")
        for h, ls in sorted(coll.items()):
            print(f"  {h}: {', '.join(sorted(ls))}")


def cmd_chd(word):
    print("The Chicago Hittite Dictionary (CHD) – free volumes L–N, P, Š and the supplements (ISAC):\n"
          "  https://isac.uchicago.edu/publications/hittite-dictionary-volume-l-n (-p, -s) → PDFs on\n"
          "  https://isac-assets.s3.amazonaws.com/isac-publications/chd_l-n.pdf, chd_p.pdf, chd_s.pdf, chds1/3/4/5/6.pdf\n"
          f"consult it per word only (its terms: no bulk extraction, no datasets; never commit it). Word: {word}\n"
          "For words outside L–Š: HW² (©), Kloekhorst 2008 (©), Tischler (©) are records only; TLHdig's German glosses "
          "(`lemma`) and the HPM editions' translations are the open evidence.")


def cmd_grep(pat, every=False):
    rx = re.compile(pat)
    if not every:
        for k in present_keys():
            heb, seq, src, _, _ = read_annotated(k)
            for lab in seq:
                if rx.search(strip_marks(heb[lab])):
                    print(f"{k} {lab}: {heb[lab]}   ‹{(row(k, lab) or {}).get('text', '')}›")
        return
    for f in sorted(glob.glob(os.path.join(ROOT, "*", "**", "annotated*.rtl.md"), recursive=True)):
        srcl, lab = None, None
        for ln in open(f, encoding="utf-8"):
            if ln.startswith("### "):
                srcl, lab = None, ln[4:].strip()
            elif ln.startswith("`") and srcl is None:
                srcl = ln.strip()
            elif ln.startswith("> ") and rx.search(strip_marks(ln[2:])):
                print(f"{os.path.relpath(f, ROOT)} {lab}: {ln[2:].strip()[:140]}   ‹{(srcl or '')[:100]}›")


def cmd_gates():
    print("RESERVED / GATED (Hebrew regex ← licence | why):")
    for rx, allow, why in reserved():
        print(f"  {rx}\n      ← {allow or 'NEVER'}  ({why})")
    print("\nTRAPS:")
    for rx, cond, why in traps():
        print(f"  {rx}  [{cond}]  {why}")
    print("\nFORMULAS:")
    for fid, g, h, note in formulas():
        print(f"  {fid}: {g}  →  {h}   ({note})")
    print("\nNAMES:")
    for srx, hv, hp, st in names():
        print(f"  {srx} = {hv}{' ★' if st else ''}")


def cmd_selftest():
    n, fails = 0, 0
    for cells in _table("H9."):
        if len(cells) < 3:
            continue
        m = re.match(r"^([A-Z0-9]+) (\S+)$", cells[0])
        if not m:
            continue
        key, lab = m.groups()
        heb = cells[2].strip("`")
        msgs = []
        b = check_line(key, lab, heb, "", msgs, None)
        got = "err" if b else "ok"
        n += 1
        if got != cells[1]:
            fails += 1
            print(f"SELFTEST FAIL {key} {lab}: expected {cells[1]}, got {got}\n    {heb}\n    src: {(row(key, lab) or {}).get('text')}")
            for x in msgs:
                print("   ", x.replace("\n", "\n    "))
    print(f"selftest: {n} lines, {fails} failure(s)")
    return fails == 0


# ---------------------------------------------------------------- composites
_OL, _OC = ("KUB 26.13+", "KUB 40.24", "KBo 50.108+"), ("KUB 26.1+", "KUB 26.8", "KBo 50.258+", "KUB 31.97", "KUB 23.67", "KBo 22.46")
NOT_WITNESS = {"HA": ("KBo 50.198",), "OL": _OC + ("KBo 50.122",), "OC": _OL + ("KBo 50.122",), "BG": ("KUB 26.17+",)}
# CTH 61 also holds the Comprehensive Annals: only these tablets are copies of the Ten-Year Annals (Round 16 run 4)
ONLY_WITNESS = {"TY": ("KUB 23.125+", "KUB 31.137+", "KBo 16.4"),
                "TW": ("KUB 14.4", "KBo 4.8+", "KBo 50.43+", "ABoT 2.3", "KBo 19.84"),
                "DS": ("KUB 19.18", "KBo 40.293+", "KBo 22.12+", "KBo 50.14+", "KBo 50.187", "KBo 50.13+", "KBo 5.6", "KBo 14.12+", "KBo 14.9",
                       "KBo 42.72", "KBo 14.10", "KBo 14.11", "KUB 31.7", "KBo 50.11+")}  # filed under the same CTH number, another text (Akkadian versions are skipped by lg="Akk")


def cmd_comp_init(key, ms, a, b, sec):
    cth = UNITS[key][4]
    L = tlh_ms(cth, ms)
    if not L:
        sys.exit(f"no TLHdig manuscript {ms} in {cth}")
    s, n = int(sec), 0
    print("label\tsec\tms\tms_lines\ttext\twitnesses\tnote")
    for x in L[int(a) - 1:int(b)]:
        n += 1
        print(f"{s}.{n}\t{s}\t{ms}\t{full_label(x)}\t{x['text']}\t\t")
        if x["par"]:
            s, n = s + 1, 0


def cmd_comp_check(key):
    cth = UNITS[key][4]
    bad = 0
    labs = set()
    for r in read_comp(key):
        if r["label"] in labs:
            print(f"duplicate label {r['label']}")
            bad += 1
        labs.add(r["label"])
        parts = [p.strip() for p in r["mslines"].split(" + ") if p.strip()]
        found = []
        for p in parts:
            hit = find_lines(cth, r["ms"], p)
            if not hit:
                print(f"{r['label']}: no line `{p}` in {r['ms']}")
                bad += 1
            elif len(hit) > 1:
                print(f"{r['label']}: `{p}` is ambiguous in {r['ms']} ({len(hit)} lines): add the fragment (`{{n}} {p}`)")
                bad += 1
            else:
                found.append(hit[0]["text"])
        if found and " ".join(found) != r["text"] and not r["note"]:
            print(f"{r['label']}: text differs from {r['ms']} {r['mslines']} without a note\n    C: {r['text']}\n    T: {' '.join(found)}")
            bad += 1
        for wtn in [x.strip() for x in (r["wit"] + ";" + r["akk"]).split(";") if x.strip()]:
            st, _, lab = wtn.partition(":")
            hit = find_lines(cth, st.strip(), lab)
            if not hit:
                print(f"{r['label']}: witness `{wtn}` not found")
                bad += 1
            elif len(hit) > 1:
                print(f"{r['label']}: witness `{wtn}` is ambiguous ({len(hit)} lines): add the fragment")
                bad += 1
    print(f"{key}: {len(labs)} composite rows, {bad} problem(s)")
    return bad == 0


_SIGN = re.compile(r"[-\s=.˽]+")


def signs(text, keep_restored=True):
    """A line's signs, normalized (accents and marks off); `keep_restored=False` drops what stands inside [ ]."""
    if not keep_restored:
        text = re.sub(r"\[[^\]]*\]", lambda m: " " if " " in m.group(0) else "-", "\u0000" + text)
        text = re.sub(r"\u0000[^\[\]]*\]", "", text)  # a line that opens inside a break
        text = re.sub(r"\[[^\]]*$", "", text).replace("\u0000", "")
    t = flat(text).translate(_FOLD).replace("{", "-").replace("}", "-")
    return [x for x in _SIGN.split(t) if x and x not in ("x", "¶") and not re.fullmatch(r"[()x.,?〈〉]+", x)]


def comp_align(key):
    """{(stem, line index): [row indices, the best first]} – every manuscript of the CTH folder against the composite."""
    cth = UNITS[key][4]
    R = read_comp(key)
    S, own = [], []
    for i, r in enumerate(R):
        for x in signs(r["text"]):
            S.append(x)
            own.append(i)
    out = {}
    for f in sorted(glob.glob(os.path.join(SRC, "TLHdig", cth, "*.xml"))):
        stem = os.path.basename(f)[:-4]
        W, wown = [], []
        L = tlh_ms(cth, stem)
        for j, ln in enumerate(L):
            if ln["lg"] == "Akk" or stem in NOT_WITNESS.get(key, ()) or stem not in ONLY_WITNESS.get(key, (stem,)):
                continue
            for x in signs(ln["text"]):
                W.append(x)
                wown.append(j)
        hits = {}
        for a, b, n in difflib.SequenceMatcher(None, S, W, autojunk=False).get_matching_blocks():
            if n < 2:
                continue
            for k in range(n):
                hits.setdefault(wown[b + k], {}).setdefault(own[a + k], 0)
                hits[wown[b + k]][own[a + k]] += 1
        for j, h in hits.items():
            best = sorted(h, key=lambda i: (-h[i], i))
            out[(stem, j)] = [i for i in best if i == best[0] or h[i] >= max(2, h[best[0]] / 3)]
    return R, out


def cmd_comp_wit(key, write=False):
    cth = UNITS[key][4]
    R, al = comp_align(key)
    wit = {i: [] for i in range(len(R))}
    lead = {(r["ms"], p.strip()) for r in R for p in r["mslines"].split(" + ")}
    for (stem, j), rowsi in sorted(al.items(), key=lambda x: (x[0][0], x[0][1])):
        ln = tlh_ms(cth, stem)[j]
        if (stem, full_label(ln)) in lead:
            continue
        for i in rowsi:
            wit[i].append(f"{stem}:{full_label(ln)}")
    p = os.path.join(pdir(key), UNITS[key][3])
    out, i = [], 0
    for l in open(p, encoding="utf-8").read().split("\n"):
        if l and not l.startswith("#") and not l.startswith("label\t"):
            c = l.split("\t")
            c += [""] * (7 - len(c))
            c[5] = "; ".join(wit[i])
            l = "\t".join(c).rstrip("\t") if len(c) > 7 and not "".join(c[7:]).strip() else "\t".join(c)
            i += 1
        out.append(l)
    if write:
        open(p, "w", encoding="utf-8").write("\n".join(out))
    print(f"{key}: {sum(1 for i in wit if wit[i])} of {len(R)} rows have a witness" + (" (written)" if write else ""))


def cmd_comp_score(key):
    cth = UNITS[key][4]
    R, al = comp_align(key)
    secs = list(dict.fromkeys(r["sec"] for r in R))
    last = {r["sec"]: i for i, r in enumerate(R)}
    tab = {s: {} for s in secs}
    for (stem, j), ri in al.items():
        s = R[ri[0]]["sec"]
        tab[s][stem] = tab[s].get(stem, 0) + len(signs(tlh_ms(cth, stem)[j]["text"], False))
    for s in secs:
        lead = ", ".join(dict.fromkeys(r["ms"] for r in R if r["sec"] == s))
        best = sorted(tab[s].items(), key=lambda x: -x[1])
        flag = "" if not best or best[0][0] == lead or tab[s].get(lead, 0) == best[0][1] else "  <-- not the fullest"
        print(f"§{s}: lead {lead}{flag} | " + ", ".join(f"{a} {n}" for a, n in best[:5]))
    print("\nRulings of the witnesses against the composite's §s:")
    ends = set(last.values())
    for stem in sorted({k[0] for k in al}):
        extra, n = [], 0
        for j, ln in enumerate(tlh_ms(cth, stem)):
            if ln["par"] and (stem, j) in al:
                n += 1
                if not any(i in ends for i in al[(stem, j)]):
                    extra.append(f"{full_label(ln)} (after {R[al[(stem, j)][0]]['label']})")
        print(f"  {stem}: {n} aligned rulings; inside a § of ours: {', '.join(extra) or 'none'}")
    print("\nSigns outside [ ] that no line beside the row has:")
    bad = 0
    for i, r in enumerate(R):
        have = []
        for p in r["mslines"].split(" + "):
            have += [x for ln in find_lines(cth, r["ms"], p) for x in signs(ln["text"], False)]
        for (stem, j), ri in al.items():
            if i in ri or i - 1 in ri or i + 1 in ri:
                have += signs(tlh_ms(cth, stem)[j]["text"], False)
        miss = [x for x in signs(r["text"], False) if x not in have]
        if miss:
            bad += 1
            print(f"  {r['label']}: {' '.join(miss)}   | {r['text']}")
    print(f"{bad} row(s)")


# ---------------------------------------------------------------- build
def sections(key):
    out, cur = [], None
    for l in open(annotated_path(key), encoding="utf-8"):
        l = l.rstrip("\n")
        if l.startswith("## "):
            out.append(("h", l[3:].strip()))
            cur = None
        elif l.startswith("# "):
            cur = None
        elif re.match(r"^### (\S+)\s*$", l):
            cur = l[4:].strip()
            out.append(["l", cur, "", ""])
        elif cur and l.startswith("> "):
            out[-1][2] = l[2:].strip()
        elif cur and l.startswith("- **הערת שוליים:**"):
            out[-1][3] = l[len("- **הערת שוליים:**"):].strip()
    return out


GENERATED = ("<!--\nGENERATED FILE. Do not edit by hand.\nBuilt by tools/hittite_tools.py build from {src}.\n"
             "To change the text, edit those files and run: python3 -I -B tools/hittite_tools.py build\n-->\n\n")


def build_one(key):
    pd = pdir(key)
    ip = os.path.join(pd, f"translation--intro-{key}.rtl.md")
    intro = open(ip, encoding="utf-8").read().rstrip("\n") if os.path.exists(ip) else f"# {UNITS[key][1]}"
    out, notes, n = [], [], 0
    secs = sections(key)
    for s in secs:
        if s[0] == "h":
            out.append(f"\n## {s[1]}\n")
        else:
            ref = ""
            if s[3]:
                n += 1
                ref = f"[^{key}{n}]"
                notes.append(f"[^{key}{n}]: {s[3]}")
            out.append(f"**{s[1]}** {s[2]}{ref}  ")
    head = GENERATED.format(src=f"translation--intro-{key}.rtl.md and the `## ` headings, `>` lines and `הערת שוליים` bullets of annotated-{key}.rtl.md")
    text = head + intro + "\n" + "\n".join(out) + "\n" + ("\n---\n\n" + "\n\n".join(notes) + "\n" if notes else "")
    open(translation_path(key), "w", encoding="utf-8").write(text)
    print(f"translation-{key}.rtl.md: {sum(1 for s in secs if s[0] == 'l')} lines, {n} footnotes")


def build_project(proj):
    keys = [k for k in PROJECT_ORDER[proj] if os.path.exists(translation_path(k))]
    if not keys:
        return
    pd = os.path.join(ROOT, proj)
    ip = os.path.join(pd, "translation--intro.rtl.md")
    parts = []
    for k in keys:
        t = open(translation_path(k), encoding="utf-8").read()
        t = re.sub(r"^<!--.*?-->\n\n", "", t, flags=re.S)
        if len(keys) > 1:  # one project, several texts: each text's title becomes a ## heading
            t = re.sub(r"^## ", "### ", t, flags=re.M)
            t = re.sub(r"^# ", "## ", t, count=1, flags=re.M)
        parts.append(t.rstrip("\n"))
    intro = open(ip, encoding="utf-8").read().rstrip("\n") + "\n\n" if os.path.exists(ip) and len(keys) > 1 else ""
    head = GENERATED.format(src="translation-<KEY>.rtl.md of " + ", ".join(keys) + (" and translation--intro.rtl.md" if intro else ""))
    open(os.path.join(pd, "translation.rtl.md"), "w", encoding="utf-8").write(head + intro + "\n\n".join(parts) + "\n")
    print(f"{proj}/translation.rtl.md: {', '.join(keys)}")


def build(keys=None):
    for k in [k for k in present_keys() if not keys or k in keys]:
        build_one(k)
    for proj in PROJECT_ORDER:
        build_project(proj)
    return verify(present_keys())


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    cmd, rest = a[0], [x for x in a[1:] if not x.startswith("--")]
    if cmd == "units":
        return cmd_units()
    if cmd == "data" and rest:
        return cmd_data(*rest[:3])
    if cmd == "tr" and rest:
        return cmd_tr(*rest[:3])
    if cmd == "fill" and rest:
        for p in rest:
            cmd_fill(p)
        return
    if cmd == "lemma" and rest:
        return cmd_lemma(rest[0])
    if cmd == "lexmap":
        return cmd_lexmap(rest[0] if rest else None)
    if cmd == "chd" and rest:
        return cmd_chd(rest[0])
    if cmd == "comp-init" and len(rest) >= 5:
        return cmd_comp_init(*rest[:5])
    if cmd == "comp-check" and rest:
        sys.exit(0 if cmd_comp_check(rest[0]) else 1)
    if cmd == "comp-wit" and rest:
        return cmd_comp_wit(rest[0], "--write" in a)
    if cmd == "comp-score" and rest:
        return cmd_comp_score(rest[0])
    if cmd == "verify":
        sys.exit(0 if verify(rest, "--strict" in a) else 1)
    if cmd == "build":
        sys.exit(0 if build(rest) else 1)
    if cmd == "grep" and rest:
        return cmd_grep(rest[0], "--all" in a)
    if cmd == "gates":
        return cmd_gates()
    if cmd == "selftest":
        sys.exit(0 if cmd_selftest() else 1)
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
