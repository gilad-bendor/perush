"""Tools of the Vedic and Avestan corpus (`הוודה-והאווסטה/`). Run with python3 -I -B from any folder.

    python3 -I -B vedic_tools.py convert                  (re)build the line data of every unit from the raw sources
                                                          (VedaWeb TEI, TITUS, GRETIL, CAB) into ../sources/*/ TSVs
    python3 -I -B vedic_tools.py units                    the texts (KEYs), their project folder and line counts
    python3 -I -B vedic_tools.py data KEY [FROM [TO]]     a translator's line data: each base line, the Rigveda's Zurich
                                                          lemma + morphology per word, the names of the line with their
                                                          fixed Hebrew (renderings §3), the formulas that apply, and the
                                                          corpus lines that repeat it, with their Hebrew
    python3 -I -B vedic_tools.py tr KEY [FROM [TO]]       the rank-3 translations of the lines (AFTER drafting): the
                                                          Rigveda's Griffith / Geldner / Grassmann / Elizarenkova layers
    python3 -I -B vedic_tools.py fill FILE…               replace every `@` under a `### <label>` by the exact base line
    python3 -I -B vedic_tools.py mw WORD                  Monier-Williams (local csl-orig), headword in IAST or SLP1
    python3 -I -B vedic_tools.py gra WORD                 Grassmann's Wörterbuch zum Rig-Veda (local csl-orig)
    python3 -I -B vedic_tools.py ave FORM                 the CAB Avestan dictionary: a form's analyses (online, per word)
    python3 -I -B vedic_tools.py avelemma LEMMA           the CAB glossary + Bartholomae's lemma for an Avestan lemma
    python3 -I -B vedic_tools.py lemma '<regex>'          every Rigveda line with a Zurich lemma matching the regex
    python3 -I -B vedic_tools.py lexmap ['<regex>']       Hebrew ↔ lemma, from the פירוק bullets of every drafted file
    python3 -I -B vedic_tools.py freq KEY…                the commonest lemmas of the KEYs, with their Hebrew so far
                                                          (KEY may be RV7 = all of Book 7, or RV7.1-17 = a range; the
                                                          same for Book 2: RV2, RV2.1-10; also for verify and build)
    python3 -I -B vedic_tools.py verify [KEY…] [--strict]
    python3 -I -B vedic_tools.py build [KEY…]             translation-<KEY>.rtl.md + each project's translation.rtl.md
    python3 -I -B vedic_tools.py grep '<regex>' [--all]   the unvocalized `>` lines of this corpus (--all: every corpus)
    python3 -I -B vedic_tools.py gates                    the reserved words, traps, formulas and names
    python3 -I -B vedic_tools.py selftest                 run the checks on the test lines of renderings.md §10

KEYs (see UNITS): RV1.32, RV10.129, … (Rigveda hymns; labels = stanza + pāda: "1a"), SB1.8.1 and SB1.2.3 (Śatapatha
Brāhmaṇa; labels = kaṇḍikā + TITUS sentence: "1a", "1b"), MBH3.185 (labels = the BORI śloka + half: "1" (a speaker
line), "1a", "1c", "17e"), VD2 (Vīdēvdād 2; labels = the CAB stanza: "1"…"43"), AB7 (Aitareya Brāhmaṇa 7.13–18;
labels = khaṇḍa.sentence + line letter: "13.1a"), KU1, KU2 (Kaṭha Upaniṣad, adhyāya 1 = vallīs 1–3, adhyāya 2 = vallīs 4–6; labels "1.1a" = vallī 1, verse 1,
first half), BAU1.1-3 … BAU6.3-5 (the Bṛhadāraṇyaka Upaniṣad, Kāṇva: twelve parts, "BAU" = all; labels "2.4.5a" = adhyāya 2,
brāhmaṇa 4, section 5, first clause), CHU1 … CHU8 (the Chāndogya Upaniṣad, one key per prapāṭhaka, "CHU" = all; labels "6.8.7a"). Annotated file: <project>/annotated-<KEY>.rtl.md.

Bases (../sources/; the converter and its normalizations are described in ../sources/*/README.md):
  VedaWeb/rv_<B>.<HHH>--zurich.tsv   (committed; the Zurich text and morphology, CC BY 4.0), from rv_book_NN.tei
  TITUS/sb_1.8.1.tsv, sb_1.2.3.tsv, ab_7.13-18.tsv   (local; TITUS forbids republication) – Weber's ŚB, Aufrecht's AB,
                                    accented / unaccented as TITUS has them, aspirate ʰ written h
  GRETIL/mbh_3.185.tsv (local; the BORI critical text), GRETIL/katha_1-6.tsv (CC BY-NC-SA: committed)
  CAB/vd_2.tsv                      (local; the CAB basis edition, licence "CC" without a version)

verify checks, per file:
  1. every entry `### <label>` has exactly one `> ` line; entries follow the base's line list (a placeholder
     `<!-- טרם תורגם: … -->` makes missing lines a note unless --strict);
  2. the backticked line under each heading equals the base line exactly (use `@` + fill);
  3. translation-<KEY>.rtl.md (if built) equals the `>` lines;
  4. RESERVED Hebrew strings in the bracket-free unvocalized `>` line: an error unless the line's licence text (its
     folded transliteration + the Zurich lemmas + the neighbouring lines' edge words) matches the licence;
  5. NAMES (renderings §3): a name of the table in the line's source → its Hebrew in the line; the first occurrence of
     each name in the file is vocalized;
  6. TRAPS: unvocalized strings that read as another Hebrew word;
  7. FORMULAS (renderings §8): where the source has a formula, the Hebrew has its fixed rendering;
  8. RV 1.32: the lines of the fifth-day dossier's excerpt (../מיתוסים-אוגריתיים/3-תיק-היום-החמישי/annotated-RV.rtl.md)
     have the same Hebrew here (the full hymn and the excerpt are aligned by script);
  9. repeated lines (identical folded source, 3+ words) with different Hebrew are listed (justify or fix).
Escapes, written in the entry: `[סטייה מן הנוסחה: <reason>]` (7), `[היתר שם: <name>]` (5), `[היתר שער: <word>]` (4).
Exit code 1 on any error of 1–8.
"""
import difflib
import glob
import html
import json
import functools
import os
import re
import sys
import unicodedata
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
SRC = os.path.join(ROOT, "sources")
NIQ = "֑-ֽֿ-ׇ"
DOSSIER_RV = os.path.join(ROOT, "מיתוסים-אוגריתיים", "3-תיק-היום-החמישי", "annotated-RV.rtl.md")

P1 = "1-מזמורי-הראשית"
P2 = "2-אינדרה-והנחש"
P3 = "3-המבול"
P4 = "4-העקדה"
P5 = "5-יאמה-והמתים"
P6 = "6-המהמר-והצפרדעים"
P7 = "7-ריגוודה-ספר-ז"
P8 = "8-קטהה-אופנישד"
P9 = "9-ריגוודה-ספר-ב"
P10 = "10-ריגוודה-ספר-ג"
P21 = "21-ריגוודה-ספר-ד"
P23 = "23-ריגוודה-ספר-ה"
P25 = "25-ריגוודה-ספר-ו"
PROJECT_TITLES = {P1: "מזמורי הראשית של הריגוודה", P2: "אינדרה והנחש (ריגוודה א 32)", P3: "המבול ההודו־איראני",
                  P4: "העקדה: שונהשפה, הקרבן המחליף, נצ'יקטס", P5: "יאמה והמתים", P6: "המהמר והצפרדעים",
                  P7: "הריגוודה, ספר ז: ספר בית וסישטהה",
                  P8: "קטהה אופנישד: נצ'יקטס אצל המוות",
                  P9: "הריגוודה, ספר ב: ספר בית גְּרִטְסַמַדָה",
                  P10: "הריגוודה, ספר ג: ספר בית וִישְׁוָמִיטְרָה",
                  P21: "הריגוודה, ספר ד: ספר וָאמַדֵוָה",
                  P23: "הריגוודה, ספר ה: ספר בית אַטְרִי",
                  P25: "הריגוודה, ספר ו: ספר בית בְּהָרַדְוָאגָ'ה"}
# a project whose clean translation also embeds a text that lives in another project (Round 7 run 1: RV 7.103, the
# frogs, moved into the whole Book 7; project 6 keeps its title and embeds it)
PROJECT_EMBEDS = {P6: ["RV10.34", "RV7.103"],
                  # Round 7 run 3: the Kaṭha Upaniṣad lives whole in P8; the binding project embeds its first adhyāya
                  P4: ["AB7", "SB1.2.3", "KU1"]}

# KEY: (project, Hebrew title, kind, source spec)
UNITS = {
    "RV10.129": (P1, "ריגוודה י 129: \"לא היה אז אין, ולא היה יש\"", "rv", (10, 129)),
    "RV10.121": (P1, "ריגוודה י 121: עֻבַּר הזהב", "rv", (10, 121)),
    "RV10.72": (P1, "ריגוודה י 72: הולדת האלים", "rv", (10, 72)),
    "RV10.190": (P1, "ריגוודה י 190: הסדר והאמת מן הלהט", "rv", (10, 190)),
    "RV10.90": (P1, "ריגוודה י 90: האדם (פּוּרוּשָׁה)", "rv", (10, 90)),
    "RV1.32": (P2, "ריגוודה א 32: אינדרה והנחש", "rv", (1, 32)),
    "SB1.8.1": (P3, "שתפתה ברהמנה א 8 1: מָנוּ והדג", "titus_sb", (8, 1, 1, 10)),
    "MBH3.185": (P3, "מהבהארטה ג 185: סיפור הדג", "mbh", (3, 185)),
    "VD2": (P3, "וידבדאד 2: יִימָה והמתחם", "vd", (2,)),
    "AB7": (P4, "איתרייה ברהמנה ז 13–18: שׁוּנַהְשֵׁפָּה", "titus_ab", (236, 241)),
    "SB1.2.3": (P4, "שתפתה ברהמנה א 2 3 6–9: עצם הזבח עובר מן האדם לבהמות", "titus_sb", (2, 3, 6, 9)),
    "KU1": (P8, "קטהה אופנישד, פרק ראשון: נצ'יקטס אצל המוות", "katha", (1, 3)),
    "KU2": (P8, "קטהה אופנישד, פרק שני", "katha", (4, 6)),
    "RV10.10": (P5, "ריגוודה י 10: יָמִי ויָמָה", "rv", (10, 10)),
    "RV10.14": (P5, "ריגוודה י 14: יָמָה, דרך האבות", "rv", (10, 14)),
    "RV10.15": (P5, "ריגוודה י 15: האבות", "rv", (10, 15)),
    "RV10.16": (P5, "ריגוודה י 16: אש השריפה", "rv", (10, 16)),
    "RV10.17": (P5, "ריגוודה י 17: סַרַנְיוּ, פּוּשָׁן, המים", "rv", (10, 17)),
    "RV10.18": (P5, "ריגוודה י 18: אל אמא האדמה", "rv", (10, 18)),
    "RV10.34": (P6, "ריגוודה י 34: המהמר", "rv", (10, 34)),
}

# Rigveda Book 7 whole (Round 7 run 1): the addressees of VedaWeb's TEI (the Anukramaṇī), as fallback headings
B7_ADDRESSEES = (
    "אל אגני|שירי האפרי|אל אגני|אל אגני|אל אגני ואישוונרה|אל אגני ואישוונרה|אל אגני|אל אגני|אל אגני|אל אגני|"
    "אל אגני|אל אגני|אל אגני ואישוונרה|אל אגני|אל אגני|אל אגני|אל אגני|אל אינדרה: מלחמת עשרת המלכים|אל אינדרה|אל אינדרה|"
    "אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|"
    "אל אינדרה|אל אינדרה|וסישטהה ובניו|אל כל האלים|אל כל האלים|אל כל האלים|אל כל האלים|אל סויטר ואלים אחרים|אל כל האלים|אל כל האלים|"
    "אל בהגה ואלים אחרים|אל כל האלים|אל כל האלים|אל דדהיקרא|אל סויטר|אל רודרה|אל המים|אל הרבהו|אל המים|לאלים שונים|"
    "אל האדיטיה|אל האדיטיה|אל שמים וארץ|אל ואסטושפתי|לחש שינה|אל המרוטים|אל המרוטים|אל המרוטים|אל המרוטים|אל מיטרה ווָרונה|"
    "אל מיטרה ווָרונה|אל השמש, מיטרה ווָרונה|אל השמש, מיטרה ווָרונה|אל מיטרה ווָרונה|אל מיטרה ווָרונה|אל מיטרה ווָרונה, האדיטיה והשמש|אל האשווינים|אל האשווינים|אל האשווינים|אל האשווינים|"
    "אל האשווינים|אל האשווינים|אל האשווינים|אל האשווינים|אל השחר|אל השחר|אל השחר|אל השחר|אל השחר|אל השחר|"
    "אל השחר|אל אינדרה וורונה|אל אינדרה וורונה|אל אינדרה וורונה|אל אינדרה וורונה|אל ורונה|אל ורונה|אל ורונה|אל ורונה|אל הרוח (ואיו) ואינדרה|"
    "אל הרוח (ואיו) ואינדרה|אל הרוח (ואיו)|אל אינדרה ואגני|אל אינדרה ואגני|אל סרסוותי וסרסוונט|אל סרסוותי וסרסוונט|אל אינדרה וברהספתי|אל אינדרה|אל וישנו ואינדרה|אל וישנו|"
    "אל פרג'ניה|אל פרג'ניה|הצפרדעים|אל אינדרה וסומה, נגד השדים").split("|")
assert len(B7_ADDRESSEES) == 104
B7_NUM = {1: "א", 2: "ב", 3: "ג", 4: "ד", 5: "ה", 6: "ו", 7: "ז", 8: "ח", 9: "ט"}


def _heb_num(n):
    """1..199 in Hebrew letters (15 = טו, 16 = טז)."""
    h = "ק" if n >= 100 else ""
    n %= 100
    tens = {1: "י", 2: "כ", 3: "ל", 4: "מ", 5: "נ", 6: "ס", 7: "ע", 8: "פ", 9: "צ"}
    if n in (15, 16):
        return h + {15: "טו", 16: "טז"}[n]
    return h + (tens[n // 10] if n >= 10 else "") + (B7_NUM[n % 10] if n % 10 else "")


for _h in range(1, 105):
    UNITS[f"RV7.{_h}"] = (P7, f"ריגוודה ז {_heb_num(_h)}: {B7_ADDRESSEES[_h - 1]}", "rv", (7, _h))
B7_KEYS = [f"RV7.{_h}" for _h in range(1, 105)]

# Rigveda Book 2 whole (Round 8 run 3): the addressees of VedaWeb's TEI (the Anukramaṇī), as fallback headings
B2_ADDRESSEES = (
    "אל אגני|אל אגני|שיר האפרי|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|"
    "אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|"
    "אל אינדרה|אל אינדרה|אל ברהמנספתי|אל ברהמנספתי|אל ברהמנספתי|אל ברהמנספתי|אל האדיטיה|אל ורונה|אל כל האלים|אל אינדרה ואלים אחרים|"
    "אל כל האלים|לאלים שונים|אל רודרה|אל המרוטים|אל נכד המים|סבב האלים של העונות|סבב האלים של העונות|אל סויטר|אל האשווינים|אל סומה ופושן|"
    "לאלים שונים|אל ציפור הסימן|אל ציפור הסימן").split("|")
assert len(B2_ADDRESSEES) == 43
for _h in range(1, 44):
    UNITS[f"RV2.{_h}"] = (P9, f"ריגוודה ב {_heb_num(_h)}: {B2_ADDRESSEES[_h - 1]}", "rv", (2, _h))
B2_KEYS = [f"RV2.{_h}" for _h in range(1, 44)]
# Rigveda Book 3 whole (Round 9 run 1): the addressees of VedaWeb's TEI (the Anukramaṇī), as fallback headings
B3_ADDRESSEES = (
    "אל אגני|אל אגני ואישוונרה|אל אגני ואישוונרה|שיר האפרי|אל אגני|אל אגני|אל אגני|אל עמוד הזבח|אל אגני|אל אגני|"
    "אל אגני|אל אינדרה ואגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני או אל כל האלים|"
    "אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני ואישוונרה|אל אגני|אל אגני|אל אגני|אל אינדרה|"
    "אל אינדרה|אל אינדרה|וישוומיטרה והנהרות|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|"
    "אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|"
    "אל אינדרה|אל אינדרה|אל אינדרה|אל כל האלים|אל כל האלים|אל כל האלים|אל כל האלים|אל האשווינים|אל מיטרה|אל הרבהו ואינדרה|"
    "אל השחר|לאלים שונים").split("|")
assert len(B3_ADDRESSEES) == 62
for _h in range(1, 63):
    UNITS[f"RV3.{_h}"] = (P10, f"ריגוודה ג {_heb_num(_h)}: {B3_ADDRESSEES[_h - 1]}", "rv", (3, _h))
B3_KEYS = [f"RV3.{_h}" for _h in range(1, 63)]
# Rigveda Book 4 whole (Round 10 run 1): the addressees of VedaWeb's TEI (the Anukramaṇī), as fallback headings
B4_ADDRESSEES = (
    "אל אגני|אל אגני|אל אגני|אל אגני הורג השדים|אל אגני ואישוונרה|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|"
    "אל אגני|אל אגני|אל אגני|אל אגני ואלים אחרים|אל אגני|אל אינדרה|אל אינדרה|אינדרה, אדיטי ווָאמַדֵוָה|אל אינדרה|אל אינדרה|"
    "אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|הסומה והנץ|אל אינדרה וסומה|אל אינדרה|אל אינדרה|"
    "אל אינדרה|אל אינדרה|אל הרבהו|אל הרבהו|אל הרבהו|אל הרבהו|אל הרבהו|אל דדהיקרא|אל דדהיקרא|אל דדהיקרא|"
    "אל אינדרה וורונה|טרסדסיו, אינדרה וורונה|אל האשווינים|אל האשווינים|אל האשווינים|אל הרוח (ואיו) ואינדרה|אל הרוח (ואיו) ואינדרה|אל הרוח (ואיו)|אל אינדרה וברהספתי|אל ברהספתי|"
    "אל השחר|אל השחר|אל סויטר|אל סויטר|אל כל האלים|אל שמים וארץ|אל אלי השדה|אל החמאה").split("|")
assert len(B4_ADDRESSEES) == 58
for _h in range(1, 59):
    UNITS[f"RV4.{_h}"] = (P21, f"ריגוודה ד {_heb_num(_h)}: {B4_ADDRESSEES[_h - 1]}", "rv", (4, _h))
B4_KEYS = [f"RV4.{_h}" for _h in range(1, 59)]
# Rigveda Book 5 whole (Round 11 run 1): the addressees of VedaWeb's TEI (the Anukramaṇī), as fallback headings
B5_ADDRESSEES = (
    "אל אגני|אל אגני|אל אגני|אל אגני|שיר האפרי|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|"
    "אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|"
    "אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אינדרה|אל אינדרה|"
    "אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה, השמש ואַטְרִי|"
    "אל כל האלים|אל כל האלים|אל כל האלים|אל כל האלים|אל כל האלים|אל כל האלים|אל כל האלים|אל כל האלים|אל כל האלים|אל כל האלים|"
    "אל כל האלים|אל המרוטים|אל המרוטים|אל המרוטים|אל המרוטים|אל המרוטים|אל המרוטים|אל המרוטים|אל המרוטים|אל המרוטים|"
    "המרוטים ושְׁיָאוָואשְׁוָה|אל מיטרה ווָרונה|אל מיטרה ווָרונה|אל מיטרה ווָרונה|אל מיטרה ווָרונה|אל מיטרה ווָרונה|אל מיטרה ווָרונה|אל מיטרה ווָרונה|אל מיטרה ווָרונה|אל מיטרה ווָרונה|"
    "אל מיטרה ווָרונה|אל מיטרה ווָרונה|אל האשווינים|אל האשווינים|אל האשווינים|אל האשווינים|אל האשווינים|אל האשווינים|אל השחר|אל השחר|"
    "אל סויטר|אל סויטר|אל פרג'ניה|אל הארץ|אל ורונה|אל אינדרה ואגני|אל המרוטים").split("|")
assert len(B5_ADDRESSEES) == 87
for _h in range(1, 88):
    UNITS[f"RV5.{_h}"] = (P23, f"ריגוודה ה {_heb_num(_h)}: {B5_ADDRESSEES[_h - 1]}", "rv", (5, _h))
B5_KEYS = [f"RV5.{_h}" for _h in range(1, 88)]
# Rigveda Book 6 whole (Round 12 run 1): the addressees of VedaWeb's TEI (the Anukramaṇī), as fallback headings
B6_ADDRESSEES = (
    "אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני ואישוונרה|אל אגני ואישוונרה|אל אגני ואישוונרה|אל אגני|"
    "אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אגני|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|"
    "אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|הפרות ואינדרה|אל אינדרה|אל אינדרה|"
    "אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|"
    "אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל אינדרה|אל סומה, אינדרה ואלים אחרים|לאלים שונים|אל כל האלים|אל כל האלים|"
    "אל כל האלים|אל כל האלים|אל פושן|אל פושן|אל פושן|אל פושן|אל פושן|אל פושן|אל אינדרה ואגני|אל אינדרה ואגני|"
    "אל סרסוותי|אל האשווינים|אל האשווינים|אל השחר|אל השחר|אל המרוטים|אל מיטרה ווָרונה|אל אינדרה וורונה|אל אינדרה ווישנו|אל שמים וארץ|"
    "אל סויטר|אל אינדרה וסומה|אל ברהספתי|אל סומה ורודרה|ברכת כלי המלחמה").split("|")
assert len(B6_ADDRESSEES) == 75
for _h in range(1, 76):
    UNITS[f"RV6.{_h}"] = (P25, f"ריגוודה ו {_heb_num(_h)}: {B6_ADDRESSEES[_h - 1]}", "rv", (6, _h))
B6_KEYS = [f"RV6.{_h}" for _h in range(1, 76)]
# Round 9 run 3: the Aitareya Brāhmaṇa 7–8 whole (DCS; 7.13–18 = AB7, moved here from P4, which embeds it) and the
# principal Upaniṣads (DCS / GRETIL), each its own project beside the Kaṭha (P8). kind "tsv": (path under ../sources,
# first section from, to) – a base made by `convert` (convert_dcs, convert_gretil_up)
P11 = "11-איתרייה-ברהמנה-טקס-המלכות"
UP_PROJECTS = {
    "12-איתרייה-אופנישד": "איתרייה אופנישד: הנפש שבראשית, האדם־העולם",
    "13-טיתיריה-אופנישד": "טַיְתִּירִיָּה אופנישד",
    "14-קאושיתקי-אופנישד": "קָאוּשִׁיתַקִי אופנישד",
    "15-קנה-אופנישד": "קֵנָה אופנישד: \"על ידי מי?\"",
    "16-אישאוואסיה-אופנישד": "אִישָׁאוָואסְיָה אופנישד",
    "17-מונדקה-אופנישד": "מוּנְדַּקָה אופנישד",
    "18-פרשנה-אופנישד": "פְּרַשְׁנָה אופנישד: שש השאלות",
    "19-מנדוקיה-אופנישד": "מָאנְדּוּקְיָה אופנישד: הֲבָרַת אוֹם",
    "20-שווטאשווטרה-אופנישד": "שְׁוֵתָאשְׁוַתַרָה אופנישד",
}
PROJECT_TITLES[P11] = "איתרייה ברהמנה, ספרים ז–ח: טקס המלכות"
PROJECT_TITLES.update(UP_PROJECTS)
_UPP = list(UP_PROJECTS)
UNITS["AB7"] = (P11,) + UNITS["AB7"][1:]
UNITS.update({
    "AB7.1-12": (P11, "איתרייה ברהמנה ז 1–12: הזבח של המלך", "tsv", ("DCS/dcs_ab_7.tsv", 1, 12)),
    "AB7.19-34": (P11, "איתרייה ברהמנה ז 19–34: המלך והמשקה", "tsv", ("DCS/dcs_ab_7.tsv", 19, 34)),
    "AB8": (P11, "איתרייה ברהמנה ח: היציקה הגדולה, המועמד־בראש של המלך", "tsv", ("DCS/dcs_ab_8.tsv", None, None)),
    "AIU": (_UPP[0], "איתרייה אופנישד", "tsv", ("DCS/dcs_aitareya_up.tsv", None, None)),
    "TU1": (_UPP[1], "טַיְתִּירִיָּה אופנישד, פרק א: פרק ההוראה", "tsv", ("DCS/dcs_taittiriya.tsv", 1, 1)),
    "TU2": (_UPP[1], "טַיְתִּירִיָּה אופנישד, פרק ב: פרק הנוסח והעונג", "tsv", ("DCS/dcs_taittiriya.tsv", 2, 2)),
    "TU3": (_UPP[1], "טַיְתִּירִיָּה אופנישד, פרק ג: פרק בְּהְרִגוּ", "tsv", ("DCS/dcs_taittiriya.tsv", 3, 3)),
    "KSU1": (_UPP[2], "קָאוּשִׁיתַקִי אופנישד, פרק א: הדרך אל הירח ואל עולם הנוסח", "tsv", ("DCS/dcs_kausitaki.tsv", 1, 1)),
    "KSU2": (_UPP[2], "קָאוּשִׁיתַקִי אופנישד, פרק ב: הנשימה", "tsv", ("DCS/dcs_kausitaki.tsv", 2, 2)),
    "KSU3": (_UPP[2], "קָאוּשִׁיתַקִי אופנישד, פרק ג: פְּרַתַרְדַּנָה אצל אינדרה", "tsv", ("DCS/dcs_kausitaki.tsv", 3, 3)),
    "KSU4": (_UPP[2], "קָאוּשִׁיתַקִי אופנישד, פרק ד: בָּאלָאקִי ואַגָ'אתַשַׁתְרוּ", "tsv", ("DCS/dcs_kausitaki.tsv", 4, 4)),
    "KENA": (_UPP[3], "קֵנָה אופנישד", "tsv", ("DCS/dcs_kena.tsv", None, None)),
    "ISA": (_UPP[4], "אִישָׁאוָואסְיָה אופנישד", "tsv", ("GRETIL/gretil_isa.tsv", None, None)),
    "MUU": (_UPP[5], "מוּנְדַּקָה אופנישד", "tsv", ("DCS/dcs_mundaka.tsv", None, None)),
    "PRU": (_UPP[6], "פְּרַשְׁנָה אופנישד", "tsv", ("GRETIL/gretil_prasna.tsv", None, None)),
    "MAU": (_UPP[7], "מָאנְדּוּקְיָה אופנישד", "tsv", ("GRETIL/gretil_mandukya.tsv", None, None)),
    "SVU": (_UPP[8], "שְׁוֵתָאשְׁוַתַרָה אופנישד", "tsv", ("GRETIL/gretil_svetasvatara.tsv", None, None)),
})
PROJECT_EMBEDS[P11] = ["AB7.1-12", "AB7", "AB7.19-34", "AB8"]
UP_KEYS = ["AIU", "TU1", "TU2", "TU3", "KSU1", "KSU2", "KSU3", "KSU4", "KENA", "ISA", "MUU", "PRU", "MAU", "SVU"]
# Round 10 run 6: the Bṛhadāraṇyaka Upaniṣad (Kāṇva) whole, one key per part (adhyāya + brāhmaṇas); the "from"/"to" of the
# spec are (adhyāya, brāhmaṇa) pairs
P22 = "22-בריהדארניקה-אופנישד"
PROJECT_TITLES[P22] = "בְּרִיהַדָארַנְיַקָה אופנישד"
BAU_PARTS = {
    "BAU1.1-3": ("א 1–3: סוס הזבח, המוות הרעב, השיר הגבוה", (1, 1), (1, 3)),
    "BAU1.4-6": ("א 4–6: הנפש לבדה, שבעת המזונות, השם והצורה והמעשה", (1, 4), (1, 6)),
    "BAU2.1-3": ("ב 1–3: הברהמין אצל המלך, הנשימה, שתי הצורות", (2, 1), (2, 3)),
    "BAU2.4-6": ("ב 4–6: מַיְטְרֵיִי, הדבש, שושלת המורים", (2, 4), (2, 6)),
    "BAU3.1-6": ("ג 1–6: הוויכוח בחצר המלך גַ'נַקָה, חלק ראשון", (3, 1), (3, 6)),
    "BAU3.7-9": ("ג 7–9: הוויכוח בחצר המלך גַ'נַקָה, חלק שני", (3, 7), (3, 9)),
    "BAU4.1-2": ("ד 1–2: יָאגְ'נַוַלְקְיָה וגַ'נַקָה", (4, 1), (4, 2)),
    "BAU4.3-4": ("ד 3–4: החלום, השינה, המוות", (4, 3), (4, 4)),
    "BAU4.5-6": ("ד 5–6: מַיְטְרֵיִי בשנית, שושלת המורים", (4, 5), (4, 6)),
    "BAU5": ("ה: ההשלמות", (5, 1), (5, 15)),
    "BAU6.1-2": ("ו 1–2: מריבת הנשימות, חמש האישים", (6, 1), (6, 2)),
    "BAU6.3-5": ("ו 3–5: התערובת, ההולדה, שושלת המורים", (6, 3), (6, 5)),
}
for _k, (_t, _a, _b) in BAU_PARTS.items():
    UNITS[_k] = (P22, "בְּרִיהַדָארַנְיַקָה אופנישד " + _t, "tsv", ("GRETIL/gretil_bau.tsv", _a, _b))
BAU_KEYS = list(BAU_PARTS)
# Round 11 run 5: the Chāndogya Upaniṣad whole, one key per prapāṭhaka
P24 = "24-צהאנדוגיה-אופנישד"
PROJECT_TITLES[P24] = "צְ'הָאנְדּוֹגְיָה אופנישד"
CHU_PARTS = ["א: ההברה, השיר, הנשימה", "ב: הנעימה שבכול", "ג: השמש היא דבש", "ד: סַטְיַקָאמָה והאֵשים", "ה: הנשימות, חמש האישים, הנפש שבכול",
             "ו: אוּדָּאלַקָה ובנו", "ז: מן השם אל השפע", "ח: העיר הקטנה, אִינְדְּרָה אצל פְּרַגָ'אפַּתִי"]
CHU_KEYS = [f"CHU{_i}" for _i in range(1, 9)]
for _i, _t in enumerate(CHU_PARTS, 1):
    UNITS[f"CHU{_i}"] = (P24, "צְ'הָאנְדּוֹגְיָה אופנישד " + _t, "tsv", ("GRETIL/gretil_chu.tsv", _i, _i))
BOOK_KEYS = {7: B7_KEYS, 2: B2_KEYS, 3: B3_KEYS, 4: B4_KEYS, 5: B5_KEYS, 6: B6_KEYS}
# the whole-book projects: their name rows "(RV 7)" / "(RV 2)" / "(RV 3)" and the stricter short licences apply to all
RV_BOOK_PROJECTS = (P7, P9, P10, P21, P23, P25)


def expand_keys(ks):
    """'RV7' (or 'B7') = all of Book 7; 'RV7.1-17' = a range of its hymns; the same for Book 2 ('RV2', 'RV2.1-10')."""
    out = []
    for k in ks:
        if k == "BAU":  # the Bṛhadāraṇyaka whole
            out += BAU_KEYS
            continue
        if k == "CHU":  # the Chāndogya whole
            out += CHU_KEYS
            continue
        m = re.fullmatch(r"(?:RV|B)([2-7])(?:\.(\d+)-(\d+))?", k)
        if m:
            bk = int(m.group(1))
            a, b = (int(m.group(2)), int(m.group(3))) if m.group(2) else (1, len(BOOK_KEYS[bk]))
            out += [f"RV{bk}.{h}" for h in range(a, b + 1)]
        else:
            out.append(k)
    return out


# ---------------------------------------------------------------- folding (licences, repeated lines)
FOLD = {"ə": "e", "ϑ": "th", "β": "b", "γ": "g", "δ": "d", "ŋ": "ng", "ɱ": "m", "ᵛ": "v", "x": "x", "ʰ": "h",
        "ś": "s", "ṣ": "s", "š": "s", "ž": "z", "č": "c", "ṇ": "n", "ñ": "n", "ṅ": "n", "ń": "n", "ṃ": "m", "ṁ": "m",
        "ḥ": "h", "ṭ": "t", "ḍ": "d", "ḷ": "l", "ṛ": "r", "ṝ": "r", "ą": "a", "ē": "e", "ō": "o", "ī": "i",
        "ū": "u", "ā": "a", "ẏ": "y", "t̰": "t"}


def fold(s):
    """Transliteration → lower-case ASCII letters with single spaces (accents, diacritics, the CAB word dots and
    punctuation dropped; r̥ = ṛ; Avestan ϑ = th, ə = e …). The licence and repeated-line text."""
    s = unicodedata.normalize("NFC", s.lower())
    s = s.replace("r̥", "r").replace("l̥", "l").replace("̰", "")
    s = "".join(FOLD.get(c, c) for c in s)
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^a-z\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def fold_lemma(s):
    return fold(re.sub(r"[√\-\d]", "", s or ""))


# ---------------------------------------------------------------- converters (raw sources → TSV line data)
def _rv_tsv_path(b, h):
    return os.path.join(SRC, "VedaWeb", f"rv_{b}.{h:03d}--zurich.tsv")


def _rv_tr_path(b, h):
    return os.path.join(SRC, "VedaWeb", f"rv_{b}.{h:03d}--translations.tsv")


def convert_rv(b, h):
    tei = os.path.join(SRC, "VedaWeb", f"rv_book_{b:02d}.tei")
    t = open(tei, encoding="utf-8").read()
    m = re.search(rf'<div xml:id="b{b:02d}_h{h:03d}"[^>]*type="hymn">(.*?)(?=<div xml:id="b{b:02d}_h{h + 1:03d}"|</body>)', t, re.S)
    if not m:
        sys.exit(f"hymn {b}.{h} not found in {tei}")
    hy = m.group(1)
    rows, trs = [], []
    for st in range(1, 60):
        sid = f"b{b:02d}_h{h:03d}_{st:02d}"
        if f'xml:id="{sid}"' not in hy:
            break
        for p in "abcdefghij":  # RV 2.22.1 and 2.22.4 have 8 pādas ("h"; the converter stopped at "g" until Round 8 run 3)
            mm = re.search(rf'<l xml:id="{sid}_zur_{p}">(.*?)</l>', hy)
            if not mm:
                continue
            tok = re.search(rf'<l xml:id="{sid}_zur_{p}_tokens">(.*?)</l>', hy, re.S)
            morph = []
            for fs in re.findall(r'<fs type="zurich_info"[^>]*>(.*?)</fs>\s*(?=<fs type="zurich_info"|$)', tok.group(1) if tok else "", re.S):
                surf = (re.search(r'name="surface">\s*<string>(.*?)</string>', fs) or [None, ""])[1]
                lem = (re.search(r'name="gra_lemma">\s*<string[^>]*>(.*?)</string>', fs) or [None, ""])[1]
                feats = re.findall(r'<f name="([^"]+)">\s*<symbol value="([^"]+)"/>', fs)
                fx = ".".join(v for k, v in feats if k not in ("gra_gramm",))
                gram = (re.search(r'name="gra_gramm">\s*<symbol value="([^"]+)"', fs) or [None, ""])[1]
                morph.append(f"`{surf}` – {lem} ({gram}{'; ' + fx if fx else ''})")
            rows.append((f"{st}{p}", html.unescape(mm.group(1)), " ‖ ".join(morph)))
        for src in ("griffith", "geldner", "grassmann", "elizarenkova", "macdonell", "renou"):
            lg = re.search(rf'<lg xml:id="{sid}_{src}"[^>]*>(.*?)</lg>', hy, re.S)
            if lg:
                txt = " / ".join(html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<l[^>]*>(.*?)</l>", lg.group(1), re.S))
                trs.append((str(st), src, txt))
    with open(_rv_tsv_path(b, h), "w", encoding="utf-8") as fh:
        fh.write(f"# Rigveda {b}.{h} – the Zurich text and morphology of VedaWeb (CC BY 4.0), one pāda per row:\n"
                 "# label<TAB>pāda<TAB>tokens (surface – lemma (grammar; features), joined by ' ‖ ').\n"
                 f"# Made by הוודה-והאווסטה/vedic_tools.py convert from ../VedaWeb/rv_book_{b:02d}.tei.\n")
        for r in rows:
            fh.write("\t".join(r) + "\n")
    with open(_rv_tr_path(b, h), "w", encoding="utf-8") as fh:
        fh.write(f"# Rigveda {b}.{h} – VedaWeb's translation layers (git-ignored: Geldner 1951, Elizarenkova and Renou are ©;\n"
                 "# Griffith 1889–92 and Grassmann 1876–77 are public domain). stanza<TAB>source<TAB>text\n")
        for r in trs:
            fh.write("\t".join(r) + "\n")
    return len(rows)


def _titus_text(frag):
    s = re.sub(r"<BR>", "\n", frag, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s).replace("\xa0", " ").replace("ʰ", "h")
    out = []
    for x in s.split("\n"):
        x = re.sub(r"\s+", " ", x).strip()
        if x.startswith("This text is part of the TITUS"):
            break  # the page footer
        if x:
            out.append(x)
    return out


def convert_sb(part, br, k1, k2, name):
    t = open(os.path.join(SRC, "TITUS", f"sbm{part:03d}.htm"), encoding="utf-8", errors="replace").read()
    rows = []
    for k in range(k1, k2 + 1):
        for s in "abcdefgh":
            anc = f'NAME="YVW_SBM_1_{part}_{br}_{k}_{s}"'
            i = t.find(anc)
            if i < 0:
                continue
            j = t.find("<span id=h", i + len(anc))
            frag = t[i + len(anc):j if j > 0 else len(t)]
            frag = frag.split("</sPAN>", 1)[1] if "</sPAN>" in frag else frag
            frag = re.split(r"This text is part of the TITUS edition", frag)[0]  # the page footer
            lines = _titus_text(frag)
            rows.append((f"{k}{s}", " ".join(lines)))
    _write_tsv(os.path.join(SRC, "TITUS", name), rows,
               f"Śatapatha Brāhmaṇa (Mādhyandina) 1.{part}.{br}.{k1}–{k2}, TITUS (Weber 1855; local only: TITUS forbids republication). label = kaṇḍikā + TITUS sentence; ʰ written h.")
    return len(rows)


def convert_ab(p1, p2):
    rows = []
    for part in range(p1, p2 + 1):
        t = open(os.path.join(SRC, "TITUS", f"ab{part:03d}.htm"), encoding="utf-8", errors="replace").read()
        kh = part - 223  # pañcikā 7 begins after 223 khaṇḍas
        for m in re.finditer(r'NAME="RV_AB_7_(\d+)_(\d+)">', t):
            kk, sn = m.group(1), m.group(2)
            j = t.find("<span id=h5>", m.end())
            frag = t[m.end():j if j > 0 else len(t)]
            frag = frag.split("</sPAN>", 1)[1] if "</sPAN>" in frag else frag
            frag = re.split(r"This text is part of the TITUS edition", frag)[0]  # the page footer
            kind = "verse" if "iovml" in frag else "prose"
            for n, ln in enumerate(_titus_text(frag)):
                if re.fullmatch(r"\{.*\}", ln):
                    continue
                rows.append((f"{kk}.{sn}{'abcdefghijklmnop'[n]}", ln, kind))
        assert kh >= 13
    _write_tsv(os.path.join(SRC, "TITUS", "ab_7.13-18.tsv"), rows,
               "Aitareya Brāhmaṇa 7.13–18 (= adhyāya 33), TITUS (Aufrecht 1879; local only: TITUS forbids republication). label = khaṇḍa.sentence + line letter; kind = prose / verse (the gāthās); ʰ written h.")
    return len(rows)


def convert_mbh():
    t = open(os.path.join(SRC, "GRETIL", "mbh_03_u.htm"), encoding="utf-8").read()
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    rows = []
    for ln in t.split("\n"):
        m = re.match(r"^03,185\.(\d{3})([a-z]?)\t(.*)$", ln.rstrip())
        if m:
            rows.append((f"{int(m.group(1))}{m.group(2)}", m.group(3).strip()))
    _write_tsv(os.path.join(SRC, "GRETIL", "mbh_3.185.tsv"), rows,
               "Mahābhārata 3.185 (the BORI critical text, GRETIL e-text; local only: 'for reference purposes only'). label = śloka + half (a / c / e; no letter = a speaker line).")
    return len(rows)


def convert_katha():
    t = open(os.path.join(SRC, "GRETIL", "sa_kathopaniSad.xml"), encoding="utf-8").read()
    rows = []
    # a verse is the <l> lines up to the one that carries its number; the refrain "etad vai tat // KaU_4.3 //"
    # (vallīs 4–5) is a loose <l> after an unnumbered <lg>, and becomes that verse's last line (Round 7 run 3)
    pending = []
    for l in re.findall(r"<l>(.*?)</l>", t[t.find("<body"):], re.S):
        pending.append(html.unescape(re.sub(r"<[^>]+>", "", l)).strip())
        m = re.search(r"KaU_(\d+)\.(\d+)", pending[-1])
        if not m:
            continue
        ls, pending = pending, []
        v, n = m.group(1), m.group(2)
        for i, l in enumerate(ls):
            l = re.sub(r"\s*//\s*KaU_[\d.]+\s*//\s*$", "", l)
            l = re.sub(r"\s*/+\s*$", "", l).strip()
            rows.append((f"{v}.{n}{'abcdef'[i]}", l))
    _write_tsv(os.path.join(SRC, "GRETIL", "katha_1-6.tsv"), rows,
               "Kaṭha Upaniṣad, vallīs 1–6 (= adhyāyas 1–2, the whole), GRETIL TEI (the Vienna University Student Team; CC BY-NC-SA 4.0). label = vallī.verse + half; the daṇḍas and verse numbers dropped.")
    return len(rows)


def convert_vd():
    t = open(os.path.join(SRC, "CAB", "cab_corpus_plain.txt"), encoding="utf-8").read()
    rows = []
    for m in re.finditer(r"^VS2\.(\d+) \(#GV2\.\d+\)\s*\n(.*?)\n", t, re.M):
        rows.append((m.group(1), m.group(2).strip()))
    _write_tsv(os.path.join(SRC, "CAB", "vd_2.tsv"), rows,
               "Vīdēvdād 2 (the Vīdēvdād Sāde chapter 2 of the CAB linguistic corpus = Geldner's numbering; local only: licence 'CC' without a version). label = the stanza.")
    return len(rows)


# ---------------------------------------------------------------- Round 9 run 3: the Upaniṣads and AB 7–8
# DCS (Hellwig's Digital Corpus of Sanskrit, CC BY 4.0; ../sources/DCS/): the analysed text (sandhi resolved, compounds
# split) with a lemma and morphology per word. label = the text's own sections + DCS's line within the last section +
# a letter per DCS sentence ("13.2b" = khaṇḍa 13, DCS line 2, second sentence).
DCS_DIR = os.path.join(SRC, "DCS", "conllu")
DCS_TEXTS = {
    "dcs_ab_7.tsv": ("Aitareyabrāhmaṇa", r"AB, 7, (\d+)$", lambda m: m.group(1), "Aitareya Brāhmaṇa, pañcikā 7 (khaṇḍas 1–34)"),
    "dcs_ab_8.tsv": ("Aitareyabrāhmaṇa", r"AB, 8, (\d+)$", lambda m: m.group(1), "Aitareya Brāhmaṇa, pañcikā 8 (khaṇḍas 1–28)"),
    "dcs_kena.tsv": ("Jaiminīya-Upaniṣad-Brāhmaṇa", r"JUB, 4, (1[89]|2[01])$", lambda m: str(int(m.group(1)) - 17),
                     "Kena (Talavakāra) Upaniṣad = Jaiminīya Upaniṣad Brāhmaṇa 4.18–21 (khaṇḍas 1–4)"),
    "dcs_kausitaki.tsv": ("Śāṅkhāyanāraṇyaka", r"ŚāṅkhĀ, ([3-6]), (\d+)$", lambda m: f"{int(m.group(1)) - 2}.{m.group(2)}",
                          "Kauṣītaki Upaniṣad = Śāṅkhāyana Āraṇyaka 3–6 (adhyāyas 1–4)"),
    "dcs_taittiriya.tsv": ("Taittirīyopaniṣad", r"TU, (\d), (\d+)$", lambda m: f"{m.group(1)}.{m.group(2)}",
                           "Taittirīya Upaniṣad (vallī.anuvāka)"),
    "dcs_aitareya_up.tsv": ("Aitareyopaniṣad", r"AU, (\d), (\d+)$", lambda m: f"{m.group(1)}.{m.group(2)}",
                            "Aitareya Upaniṣad (DCS's chapters: 1.1–3, 2.1–6, 3.1–4)"),
    "dcs_mundaka.tsv": ("Muṇḍakopaniṣad", r"MuṇḍU, (\d), (\d+)$", lambda m: f"{m.group(1)}.{m.group(2)}",
                        "Muṇḍaka Upaniṣad (muṇḍaka.khaṇḍa)"),
}
LETTERS = "abcdefghijklmnopqrstuvwxyz"


def convert_dcs(name):
    folder, crx, lab, what = DCS_TEXTS[name]
    chapters = []
    for f in glob.glob(os.path.join(DCS_DIR, folder, "*.conllu")):
        t = unicodedata.normalize("NFC", open(f, encoding="utf-8").read()).replace("ﾱ", "ḷ")  # DCS's broken ḷ (kḷp)
        m = re.search(r"^## chapter: (.*)$", t, re.M)
        cm = m and re.search(crx, m.group(1).strip())
        if cm:
            chapters.append((tuple(int(x) for x in lab(cm).split(".")), lab(cm), t))
    rows = []
    for _, pre, t in sorted(chapters):
        line_ids, cur, nsub = [], None, 0
        for blk in t.split("\n\n"):
            mt = re.search(r"^# text = (.*)$", blk, re.M)
            ms = re.search(r"^# sent_id = (\d+)(?:_(\d+))?\s*$", blk, re.M)
            if not (mt and ms):
                continue
            if ms.group(1) != cur:
                cur, nsub = ms.group(1), 0
                line_ids.append(cur)
            words, blanks = [], []
            for ln in blk.split("\n"):
                c = ln.split("\t")
                if len(c) < 10 or not c[0].isdigit():
                    continue
                un = re.search(r"Unsandhied=([^|]*)", c[9])
                form = un.group(1) if un and un.group(1) != "_" else c[1]
                if c[1] == "_":
                    blanks.append(c[2])
                if form == "_":
                    form = c[2]
                words.append(f"`{form}` – {c[2]} ({c[3]}{'; ' + c[5] if c[5] != '_' else ''})")
            text = mt.group(1).strip().replace("āūm", "oṃ")  # DCS spells the syllable āūm
            if re.fullmatch(r"(?:oṃ )?śrī gurubhyaḥ namaḥ|hariḥ oṃ", text):  # a modern edition's invocation, not the text
                continue
            for b in blanks:  # DCS writes "_" for some particles (vā, hanta, vi …): their lemma is the word
                text = re.sub(r"(?:(?<=\s)|^)_(?=\s|$)", b, text, count=1)
            rows.append((f"{pre}.{len(line_ids)}{LETTERS[nsub]}", text, " ‖ ".join(words)))
            nsub += 1
    if not rows:  # the raw conllu/ is git-ignored: without it, keep the committed TSV (Round 9 harmonization: a bare `convert` emptied them)
        print(f"(note: {name}: no DCS CoNLL-U in {DCS_DIR} – the committed TSV kept)", file=sys.stderr)
        return 0
    _write_tsv(os.path.join(SRC, "DCS", name), rows,
               f"{what}, DCS (Hellwig, Digital Corpus of Sanskrit, CC BY 4.0; github.com/OliverHellwig/sanskrit, dcs/data/conllu). "
               "label = section + DCS line + sentence letter; text = DCS's analysed text (sandhi resolved, compounds split; DCS's '_' "
               "replaced by the word's lemma); words = `form` – lemma (UPOS; features).")
    return len(rows)


def _gr_clean(s):
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    s = re.sub(r"\s*(?:\|\||//)\s*(?:IsUp|PrUp|SvetUp)_[\d.]+\s*(?:\|\||//)?\s*", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def _gr_split(s):
    """Split a GRETIL root passage at its daṇḍas (| / // ||) into sentences or half-verses."""
    return [x.strip() for x in re.split(r"\s*(?:\|\||//|\||/)\s*", s) if x.strip()]


def convert_gretil_up():
    out = {}
    g = lambda f: unicodedata.normalize("NFC", open(os.path.join(SRC, "GRETIL", f), encoding="utf-8").read())
    # Śvetāśvatara: one <lg xml:id="SvetUp_A.V"> per verse, one <l> per half
    t = g("sa_zvetAzvataropaniSad.xml")
    rows = []
    for m in re.finditer(r'<lg xml:id="SvetUp_(\d+)\.(\d+)">(.*?)</lg>', t, re.S):
        for i, l in enumerate(re.findall(r"<l>(.*?)</l>", m.group(3), re.S)):
            rows.append((f"{m.group(1)}.{m.group(2)}{LETTERS[i]}", re.sub(r"\s*/+\s*$", "", _gr_clean(l)).strip()))
    out["gretil_svetasvatara.tsv"] = (rows, "Śvetāśvatara Upaniṣad, GRETIL TEI (CC BY-NC-SA 4.0). label = adhyāya.verse + half.")
    # Īśa (Kāṇva): the bold root verses inside Śaṅkara's commentary, "… | … || IsUp_N ||"
    t = g("sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.xml")
    rows = []
    for m in re.finditer(r'<hi rend="bold">(.*?)</hi>', t, re.S):
        n = re.search(r"IsUp_(\d+)", m.group(1))
        if n:
            for i, h in enumerate(_gr_split(_gr_clean(m.group(1)))):
                rows.append((f"{n.group(1)}{LETTERS[i]}", h))
    out["gretil_isa.tsv"] = (rows, "Īśā Upaniṣad (Kāṇva recension), GRETIL TEI with Śaṅkara's commentary (CC BY-NC-SA 4.0): the root verses. label = verse + half.")
    # Praśna: the bold root text of each "START PrUp X.Y" section (hi / lg / l rend="bold"); split at the daṇḍas
    t = g("sa_praznopaniSad-comm.xml")
    rows = []
    for m in re.finditer(r"START PrUp (\d+)\.(\d+)(.*?)</div>", t, re.S):
        root = " ".join("".join(x) for x in re.findall(r'<lg rend="bold">(.*?)</lg>|<hi rend="bold">(.*?)</hi>|<l rend="bold">(.*?)(?:</l>|$)',
                                                         m.group(3), re.S))
        root = PRASNA_FIX.get(f"{m.group(1)}.{m.group(2)}", _gr_clean(root))
        for i, h in enumerate(_gr_split(root)):
            rows.append((f"{m.group(1)}.{m.group(2)}{LETTERS[i]}", h))
    out["gretil_prasna.tsv"] = (rows, "Praśna Upaniṣad, GRETIL TEI with Śaṅkara's commentary (CC BY-NC-SA 4.0): the bold root text of each section "
                                "(PRASNA_FIX in vedic_tools.py corrects the sections where the input bolded commentary). label = praśna.section + sentence.")
    # Māṇḍūkya: the twelve sections of the Upaniṣad in the "alt" file (Gauḍapāda's Kārikā between them left out)
    t = g("sa_mANDUkyopaniSad-alt.xml")
    rows = []
    for part in re.findall(r"<p>Māṇḍūkya Upaniṣad</p>(.*?)(?=<p>Māṇḍūkya Kārikā</p>|</body>)", t, re.S):
        for m in re.finditer(r"Verse (\d+)(.*?)(?=Verse \d+|$)", re.sub(r"<[^>]+>", " ", part), re.S):
            for i, h in enumerate(_gr_split(_gr_clean(m.group(2)).replace("avyapa deśyam", "avyapadeśyam"))):  # a word broken at a line end
                rows.append((f"{m.group(1)}{LETTERS[i]}", h))
    out["gretil_mandukya.tsv"] = (rows, "Māṇḍūkya Upaniṣad, GRETIL TEI (\"alt\", CC BY-NC-SA 4.0): the twelve sections, without Gauḍapāda's Kārikā. label = section + sentence.")
    for name, (rows, head) in out.items():
        _write_tsv(os.path.join(SRC, "GRETIL", name), rows, head)
    return {k: len(v[0]) for k, v in out.items()}


# ---------------------------------------------------------------- Round 10 run 6: the Bṛhadāraṇyaka Upaniṣad (Kāṇva)
# The base is GRETIL's root text (the bold passages inside Śaṅkara's commentary, checked by its editors against Limaye–
# Vadekar 1958 and TITUS), one row per clause (its daṇḍas): the transmitted text, with sandhi. DCS's analysis (a lemma
# and morphology per word) is aligned to it by characters, brāhmaṇa by brāhmaṇa, and fills the words column.
BAU_NOTES = {  # shown by `data`: GRETIL's own editorial marks, taken out of the line, and its copying slips (corrected by DCS / the parallel)
    "2.1.19e": "GRETIL marks the first *vā* as an addition (`kumāro add. vā`).",
    "3.8.8a": "GRETIL notes a variant for *agātram*: *amātram*; DCS lacks the word.",
    "3.9.26q": "GRETIL marks *aṣṭau devā(ḥ)* as an addition (`aṣṭau lokā add. aṣṭau devā aṣṭau puruṣāḥ`).",
    "4.3.7c": "GRETIL marks *mṛtyo rūpāṇi* as an addition (`atikrāmati add. mṛtyo rūpāṇi`).",
    "4.4.22o": "from here to the end of the section GRETIL's root text is missing; restored from Śaṅkara's lemmas in the same file and from 3.5.1f–h and 4.2.4h–m.",
    "4.5.6f": "slip: *paśavaḥ priyaṃ bhavati* for *priyā bhavanti* (twice).",
    "4.5.7a": "slip: *vedān veda* for *brahma veda* (= 2.4.6a).",
    "6.3.12a": "slip of word division: *uktvova -- acāpi* = *uktvovācāpi* (= 6.3.7a).",
}
BAU_TEI = "sa_bRhadAraNyakopaniSadkANva-recension-comm.xml"
CHU_TEI = "sa_chAndogyopaniSad-comm.xml"
# Round 11 run 5: the sections of the Chāndogya that GRETIL's root text leaves without a number (they stand in the same file only as
# unnumbered bold lines in the commentary's run-on spelling). Word division and daṇḍas as in the neighbouring sections; checked against TITUS and Hume.
CHU_ADD = {
    (3, 15, 5): "atha yad avocaṃ bhūḥ prapadya iti pṛthivīṃ prapadye 'ntarikṣaṃ prapadye divaṃ prapadya ity eva tad avocam",
    (4, 7, 1): "haṃsas te pādaṃ vakteti | sa ha śvo bhūte gā abhiprasthāpayāṃ cakāra | tā yatrābhisāyaṃ babhūvus tatrāgnim upasamādhāya gā uparudhya "
               "samidham ādhāya paścād agneḥ prāṅ upopaviveśa",
    (4, 7, 2): "taṃ haṃsa upanipatyābhyuvāda satyakāma 3 iti | bhagava iti ha pratiśuśrāva",
    (6, 2, 4): "tā āpa aikṣanta | bahvyaḥ syāma prajāyemahīti | tā annam asṛjanta | tasmād yatra kva ca varṣati tad eva bhūyiṣṭham annaṃ bhavati | "
               "adbhya eva tad adhy annādyaṃ jāyate",
    (8, 3, 5): "tāni ha vā etāni trīṇy akṣarāṇi satīyam iti | tad yat sat tad amṛtam | atha yat ti tan martyam | atha yad yaṃ tenobhe yacchati | "
               "yad anenobhe yacchati tasmād yam | ahar ahar vā evaṃvit svargaṃ lokam eti",
}
CHU_NOTES = {  # label prefix (a section or a clause) → the note `data` shows
    "3.15.5": "GRETIL's root text has no numbered 3.15.5, nor has DCS: restored from the unnumbered bold line in the same file (its slip `avīcam` = avocam). No DCS analysis.",
    "4.7.1": "GRETIL's root text has no numbered 4.7.1–2, nor has DCS: restored from the unnumbered bold lines in the same file. No DCS analysis (= 4.6.1, 4.8.1).",
    "4.7.2": "restored, as 4.7.1 (= 4.8.2 with the goose for the diver-bird).",
    "6.2.4": "GRETIL's root text has no numbered 6.2.4, nor has DCS: restored from the unnumbered bold lines in the same file. No DCS analysis.",
    "8.3.5": "GRETIL's root text has no numbered 8.3.5: restored from the unnumbered bold lines in the same file; DCS has it.",
    "2.13": "DCS has no analysis of 2.13: parse it yourself.",
    "2.14": "DCS has no analysis of 2.14: parse it yourself.",
    "7.16": "DCS has no analysis of 7.16: parse it yourself.",
    "7.2.1b": "GRETIL cuts the clause at a misplaced daṇḍa (`cādharmaṃ | ca satyaṃ`): joined here.",
}


def bold_sections(tei, ref):
    """({(adhyāya, chapter, section): root text}, the loose bold lines) from a GRETIL TEI whose root text is the bold of the commentary."""
    t = unicodedata.normalize("NFC", open(os.path.join(SRC, "GRETIL", tei), encoding="utf-8").read())
    out, loose = {}, []
    for m in re.finditer(r'<(hi|l)\b[^>]*rend="bold"[^>]*>(.*?)</\1>', t[t.find("<body"):], re.S):
        x = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", m.group(2)))).strip()
        n = re.search(rf"\|+\s*{ref}_(\d+),(\d+)\.(\d+)(?::\d+)?\s*\|\|\s*$", x)
        if not n:
            loose.append(x)
            continue
        key = tuple(int(v) for v in n.groups())
        x = x[:n.start()].strip(" |")
        if ref == "BrhUp" and key == (5, 13, 4):  # its first clauses stand in a bold passage of their own, without a number
            x = "kṣatram | prāṇo vai kṣatram | prāṇo hi vai kṣatram | " + x
        if ref == "BrhUp" and key == (3, 9, 28) and x.startswith("tiṣṭhamānasya"):  # the last half-verse, printed after the seventh
            x = x.removesuffix("iti").strip() + " iti"
        out[key] = (out[key] + " || " + x) if key in out else x  # 3.9.28: eight numbered verses
    return out, loose


def _bau_align(a, b):
    """Global alignment of two strings; for each index of b the aligned index of a (or -1)."""
    import numpy as np
    A, B = np.frombuffer(a.encode("ascii"), dtype=np.uint8), np.frombuffer(b.encode("ascii"), dtype=np.uint8)
    n, m, gap = len(A), len(B), 1
    ramp = np.arange(m + 1, dtype=np.int32) * gap
    H = -ramp.copy()
    way = np.zeros((n + 1, m + 1), dtype=np.int8)  # 0 diagonal, 1 up (skip a), 2 left (skip b)
    way[0, 1:] = 2
    for i in range(1, n + 1):
        up = H - gap
        diag = np.full(m + 1, -10 ** 8, dtype=np.int32)
        diag[1:] = H[:-1] + np.where(B == A[i - 1], 2, -2)
        best = np.maximum(up, diag)
        w = np.where(diag >= up, 0, 1).astype(np.int8)
        run = np.maximum.accumulate(best + ramp) - ramp
        w[run > best] = 2
        way[i], H = w, run
    out, i, j = [-1] * m, n, m
    while i > 0 or j > 0:
        w = way[i, j] if i else 2
        if j == 0:
            w = 1
        if w == 0:
            i, j = i - 1, j - 1
            if a[i] == b[j]:
                out[j] = i
        elif w == 1:
            i -= 1
        else:
            j -= 1
    return out


def _dcs_words(folder, chapter_rx):
    """{chapter key: [(form, "`form` – lemma (UPOS; features)")]} of a DCS text."""
    out = {}
    for f in glob.glob(os.path.join(DCS_DIR, folder, "*.conllu")):
        t = unicodedata.normalize("NFC", open(f, encoding="utf-8").read()).replace("ﾱ", "ḷ")
        cm = re.search(chapter_rx, t, re.M)
        if not cm:
            continue
        ws = out.setdefault(tuple(int(x) for x in cm.groups()), [])
        for ln in t.split("\n"):
            c = ln.split("\t")
            if len(c) < 10 or not c[0].isdigit():
                continue
            un = re.search(r"Unsandhied=([^|]*)", c[9])
            form = un.group(1) if un and un.group(1) != "_" else c[1]
            form = (c[2] if form == "_" else form).replace("āūm", "oṃ")
            ws.append((form, f"`{form}` – {c[2]} ({c[3]}{'; ' + c[5] if c[5] != '_' else ''})"))
    return out


# 4.4.22: GRETIL's bold root text breaks off after its clause n; Śaṅkara, in the same file, goes on to explain the rest. The clauses are restored from his
# lemmas and from their copies in 3.5.1 and 4.2.4 (checked against Hume 1921 and the Kāṇva text); words = the copy's label, or our own analysis
BAU_ADD = {"4.4.22n": [
    ("etad dha sma vai tat pūrve vidvāṃsaḥ prajāṃ na kāmayante",
     "`etad` – etad (PRON; Case=Acc|Gender=Neut|Number=Sing) ‖ `ha` – ha (PART) ‖ `sma` – sma (PART) ‖ `vai` – vai (PART) ‖ `tat` – tad (PRON; Case=Acc|Gender=Neut|Number=Sing) ‖ "
     "`pūrve` – pūrva (ADJ; Case=Nom|Gender=Masc|Number=Plur) ‖ `vidvāṃsaḥ` – vid (VERB; Case=Nom|Gender=Masc|Number=Plur|Tense=Past|VerbForm=Part) ‖ "
     "`prajām` – prajā (NOUN; Case=Acc|Gender=Fem|Number=Sing) ‖ `na` – na (PART) ‖ `kāmayante` – kāmay (VERB; Mood=Ind|Number=Plur|Person=3|Tense=Pres)"),
    ("kiṃ prajayā kariṣyāmo yeṣāṃ no 'yam ātmāyaṃ loka iti",
     "`kim` – ka (PRON; Case=Acc|Gender=Neut|Number=Sing) ‖ `prajayā` – prajā (NOUN; Case=Ins|Gender=Fem|Number=Sing) ‖ `kariṣyāmaḥ` – kṛ (VERB; Mood=Ind|Number=Plur|Person=1|Tense=Fut) ‖ "
     "`yeṣām` – yad (PRON; Case=Gen|Gender=Masc|Number=Plur) ‖ `naḥ` – mad (PRON; Case=Gen|Number=Plur) ‖ `ayam` – idam (PRON; Case=Nom|Gender=Masc|Number=Sing) ‖ "
     "`ātmā` – ātman (NOUN; Case=Nom|Gender=Masc|Number=Sing) ‖ `ayam` – idam (PRON; Case=Nom|Gender=Masc|Number=Sing) ‖ `lokaḥ` – loka (NOUN; Case=Nom|Gender=Masc|Number=Sing) ‖ `iti` – iti (PART)"),
    ("te ha sma putraiṣaṇāyāś ca vittaiṣaṇāyāś ca lokaiṣaṇāyāś ca vyutthāyātha bhikṣācaryaṃ caranti",
     "`te` – tad (PRON; Case=Nom|Gender=Masc|Number=Plur) ‖ `ha` – ha (PART) ‖ `sma` – sma (PART) ‖ @3.5.1f:`putra`"),
    ("yā hy eva putraiṣaṇā sā vittaiṣaṇā yā vittaiṣaṇā sā lokaiṣaṇā", "@3.5.1g:"),
    ("ubhe hy ete eṣaṇe eva bhavataḥ", "@3.5.1h:"),
    ("sa eṣa neti nety ātmā", "@4.2.4h:"), ("agṛhyo na hi gṛhyate", "@4.2.4i:"), ("aśīryo na hi śīryate", "@4.2.4j:"),
    ("asaṅgo na hi sajyate", "@4.2.4k:"), ("asito na vyathate", "@4.2.4l:"), ("na riṣyati", "@4.2.4m:"),
    ("etam u haivaite na tarata iti",
     "`etam` – etad (PRON; Case=Acc|Gender=Masc|Number=Sing) ‖ `u` – u (PART) ‖ `ha` – ha (PART) ‖ `eva` – eva (PART) ‖ `ete` – etad (PRON; Case=Nom|Gender=Neut|Number=Dual) ‖ "
     "`na` – na (PART) ‖ `tarataḥ` – tṛ (VERB; Mood=Ind|Number=Dual|Person=3|Tense=Pres) ‖ `iti` – iti (PART)"),
    ("ataḥ pāpam akaravam iti",
     "`atas` – atas (ADV) ‖ `pāpam` – pāpa (NOUN; Case=Acc|Gender=Neut|Number=Sing) ‖ `akaravam` – kṛ (VERB; Mood=Ind|Number=Sing|Person=1|Tense=Impf) ‖ `iti` – iti (PART)"),
    ("ataḥ kalyāṇam akaravam iti",
     "`atas` – atas (ADV) ‖ `kalyāṇam` – kalyāṇa (NOUN; Case=Acc|Gender=Neut|Number=Sing) ‖ `akaravam` – kṛ (VERB; Mood=Ind|Number=Sing|Person=1|Tense=Impf) ‖ `iti` – iti (PART)"),
    ("ubhe u haivaiṣa ete tarati",
     "`ubhe` – ubh (PRON; Case=Acc|Gender=Neut|Number=Dual) ‖ `u` – u (PART) ‖ `ha` – ha (PART) ‖ `eva` – eva (PART) ‖ `eṣa` – etad (PRON; Case=Nom|Gender=Masc|Number=Sing) ‖ "
     "`ete` – etad (PRON; Case=Acc|Gender=Neut|Number=Dual) ‖ `tarati` – tṛ (VERB; Mood=Ind|Number=Sing|Person=3|Tense=Pres)"),
    ("nainaṃ kṛtākṛte tapataḥ",
     "`na` – na (PART) ‖ `enam` – enad (PRON; Case=Acc|Gender=Masc|Number=Sing) ‖ `kṛtākṛte` – kṛtākṛta (NOUN; Case=Nom|Gender=Neut|Number=Dual) ‖ "
     "`tapataḥ` – tap (VERB; Mood=Ind|Number=Dual|Person=3|Tense=Pres)"),
]}


def bau_add(rows):
    """The restored clauses put in after their label; labels go on (o … z, za …)."""
    words, out = {r[0]: r[2] for r in rows}, []
    for r in rows:
        out.append(r)
        for i, (x, w) in enumerate(BAU_ADD.get(r[0], []), LETTERS.index(r[0][-1]) + 1):
            m = re.search(r"@([\d.]+[a-z]):(.*)$", w)
            if m:
                src = words[m.group(1)]
                w = w[:m.start()] + src[src.index(m.group(2)):]
            out.append((r[0][:-1] + (LETTERS[i] if i < 26 else "z" + LETTERS[i - 26]), x, w))
    return out


def convert_bau():
    """gretil_bau.tsv + a report of what each source has and the other lacks (stderr)."""
    return _convert_bold("gretil_bau.tsv", BAU_TEI, "BrhUp", "Bṛhadāraṇyakopaniṣad", "BĀU",
               "Bṛhadāraṇyaka Upaniṣad (Kāṇva recension), GRETIL TEI (CC BY-NC-SA 4.0): the bold root text inside Śaṅkara's commentary, split at its "
               "daṇḍas (4.4.22o–zd restored: BAU_ADD). label = adhyāya.brāhmaṇa.section + clause. words = DCS's analysis (Hellwig, CC BY 4.0), aligned by script: `form` – lemma (UPOS; features).")


def convert_chu():
    """gretil_chu.tsv, in the same way (Round 11 run 5)."""
    return _convert_bold("gretil_chu.tsv", CHU_TEI, "ChUp", "Chāndogyopaniṣad", "ChU",
               "Chāndogya Upaniṣad, GRETIL TEI (CC BY-NC-SA 4.0): the bold root text inside the commentary ascribed to Śaṅkara, split at its "
               "daṇḍas (3.15.5, 4.7.1–2, 6.2.4, 8.3.5 restored: CHU_ADD). label = prapāṭhaka.khaṇḍa.section + clause. words = DCS's analysis (Hellwig, CC BY 4.0), aligned by script: `form` – lemma (UPOS; features).")


def _convert_bold(name, tei, ref, dcs_folder, dcs_ref, head):
    path = os.path.join(SRC, "GRETIL", name)
    dcs = _dcs_words(dcs_folder, rf"^## chapter: {dcs_ref}, (\d+), (\d+)\s*$")
    if not dcs:  # the raw conllu/ is git-ignored: keep the committed TSV
        print(f"(note: {name}: no DCS CoNLL-U – the committed TSV kept)", file=sys.stderr)
        return len(_read_tsv(path))
    secs, loose = bold_sections(tei, ref)
    if ref == "ChUp":
        assert not set(CHU_ADD) & set(secs)
        secs.update(CHU_ADD)
        secs[7, 2, 1] = secs[7, 2, 1].replace("cādharmaṃ | ca satyaṃ", "cādharmaṃ ca satyaṃ")
    out, report = [], []
    for ch in sorted({k[:2] for k in secs}):
        cl = []
        for k in sorted(k for k in secs if k[:2] == ch):
            x = secs[k].replace(" (VAR for agātram: amātram)", "")  # 3.8.8 – BAU_NOTES
            x = x.replace(" add. ", " ")  # GRETIL's mark of words one of its two editions adds (2.1.19, 3.9.26, 4.3.7) – BAU_NOTES
            for i, x in enumerate(_gr_split(x)):
                cl.append((f"{k[0]}.{k[1]}.{k[2]}{LETTERS[i] if i < 26 else 'z' + LETTERS[i - 26]}", x))
        a, own = "", []
        for ci, (_, x) in enumerate(cl):
            z = fold(x).replace(" ", "")
            a += z
            own += [ci] * len(z)
        b, wown = "", []
        for wi, (form, _) in enumerate(dcs.get(ch, [])):
            z = fold(form).replace(" ", "")
            b += z
            wown += [wi] * len(z)
        al = _bau_align(a, b)
        hits, wlen, covered = {}, {}, set()
        for j, i in enumerate(al):
            wlen[wown[j]] = wlen.get(wown[j], 0) + 1
            if i >= 0:
                hits.setdefault(wown[j], []).append(own[i])
                covered.add(i)
        words, last, lost = {}, 0, []
        for wi, (form, desc) in enumerate(dcs.get(ch, [])):
            h = hits.get(wi, [])
            if h and len(h) * 2 >= wlen.get(wi, 1):
                last = max(set(h), key=h.count)
            elif wlen.get(wi, 0) > 2:
                lost.append(form)
                report.append(f"DCS only  {ch[0]}.{ch[1]} near {cl[last][0]}: {form}")
            words.setdefault(last, []).append(desc)
        run = 0
        for i in range(len(a) + 1):
            if i < len(a) and i not in covered:
                run += 1
                continue
            if run >= 6:
                report.append(f"GRETIL only {cl[own[i - run]][0]}: …{a[max(0, i - run - 8):i - run]}[{a[i - run:i]}]{a[i:i + 8]}…")
            run = 0
        out += [(lab, x, " ‖ ".join(words.get(ci, []))) for ci, (lab, x) in enumerate(cl)]
    if ref == "BrhUp":
        out = bau_add(out)
    _write_tsv(path, out, head)
    print("\n".join(report), file=sys.stderr)
    print("loose bold passages left out: " + " ¦ ".join(x[:90] for x in loose), file=sys.stderr)
    return len(out)


# sections whose GRETIL input bolded words of Śaṅkara's commentary: the root text, checked against Hume 1921
PRASNA_FIX = {"2.9": "indras tvaṃ prāṇa tejasā rudro 'si parirakṣitā / tvam antarikṣe carasi sūryas tvaṃ jyotiṣāṃ patiḥ"}


def _write_tsv(path, rows, head):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(f"# {head}\n# Made by הוודה-והאווסטה/vedic_tools.py convert.\n")
        for r in rows:
            fh.write("\t".join(r) + "\n")


def cmd_convert(only=None):
    """Every unit, or only the KEYs given (Round 9 run 1: `convert RV3` – a fresh VM need not have every TEI)."""
    for key, (proj, title, kind, spec) in UNITS.items():
        if only and key not in only:
            continue
        if kind == "rv":
            n = convert_rv(*spec)
        elif kind == "titus_sb":
            n = convert_sb(spec[0], spec[1], spec[2], spec[3], f"sb_1.{spec[0]}.{spec[1]}.tsv")
        elif kind == "titus_ab":
            n = convert_ab(*spec)
        elif kind == "mbh":
            n = convert_mbh()
        elif kind == "katha":
            n = convert_katha()
        elif kind == "vd":
            n = convert_vd()
        elif kind == "tsv" and proj == P22:
            n = convert_bau() if key == BAU_KEYS[0] else len(rows(key))
        elif kind == "tsv" and proj == P24:
            n = convert_chu() if key == CHU_KEYS[0] else len(rows(key))
        elif kind == "tsv":
            n = (convert_dcs(os.path.basename(spec[0])) if spec[0].startswith("DCS/")
                 else convert_gretil_up()[os.path.basename(spec[0])])
        print(f"{key}: {n} lines")


# ---------------------------------------------------------------- base texts
_DATA = {}


def _read_tsv(path):
    out = []
    for ln in open(path, encoding="utf-8"):
        if ln.startswith("#") or not ln.strip():
            continue
        out.append(ln.rstrip("\n").split("\t"))
    return out


def _read_tsv_or_annotated(key, path):
    """A TITUS base (local only) – or, while TITUS cannot be reached and the page was never saved on this VM, the base
    lines as the committed annotated file quotes them (they were checked against the TITUS base when it was drafted;
    Round 9 run 3, TITUS down since 2026-12-14). Check 2 of verify is then trivially true: say so."""
    if os.path.exists(path):
        return _read_tsv(path)
    a = read_annotated(key)
    if not a:
        raise FileNotFoundError(2, "missing", path)
    print(f"(note: {key}: TITUS base {os.path.basename(path)} missing – its lines read from annotated-{key}.rtl.md)", file=sys.stderr)
    out = []
    for lab in a[1]:
        t = a[2].get(lab, "").strip().strip("`")
        out.append([lab, t, "verse" if re.search(r"\\+$", t) else "prose"])
    return out


def _parse_tokens(s):
    out = []
    for seg in (s or "").split(" ‖ "):
        m = re.match(r"^`([^`]*)` – (.*?) \(([^;)]*)(?:; ([^)]*))?\)$", seg.strip())
        if m:
            out.append({"form": m.group(1), "lemma": m.group(2), "gram": m.group(3), "feats": m.group(4) or ""})
    return out


def _lab2(lab):
    """The first two numbers of a label: "2.4.5a" → (2, 4)."""
    a, b = lab.split(".")[:2]
    return int(a), int(b)


def rows(key):
    if key in _DATA:
        return _DATA[key]
    proj, title, kind, spec = UNITS[key]
    if kind == "rv":
        rs = [{"label": c[0], "text": c[1], "words": _parse_tokens(c[2] if len(c) > 2 else "")} for c in _read_tsv(_rv_tsv_path(*spec))]
    elif kind == "titus_sb":
        rs = [{"label": c[0], "text": c[1], "words": []} for c in _read_tsv_or_annotated(key, os.path.join(SRC, "TITUS", f"sb_1.{spec[0]}.{spec[1]}.tsv"))]
    elif kind == "titus_ab":
        rs = [{"label": c[0], "text": c[1], "kind": c[2], "words": []} for c in _read_tsv_or_annotated(key, os.path.join(SRC, "TITUS", "ab_7.13-18.tsv"))]
    elif kind == "tsv":
        rs = [{"label": c[0], "text": c[1], "words": _parse_tokens(c[2] if len(c) > 2 else "")}
              for c in _read_tsv(os.path.join(SRC, spec[0]))
              if spec[1] is None or spec[1] <= (_lab2(c[0]) if isinstance(spec[1], tuple) else int(c[0].split(".")[0])) <= spec[2]]
    elif kind == "mbh":
        rs = [{"label": c[0], "text": c[1], "words": []} for c in _read_tsv(os.path.join(SRC, "GRETIL", "mbh_3.185.tsv"))]
    elif kind == "katha":
        rs = [{"label": c[0], "text": c[1], "words": []} for c in _read_tsv(os.path.join(SRC, "GRETIL", "katha_1-6.tsv"))
              if spec[0] <= int(c[0].split(".")[0]) <= spec[1]]
    elif kind == "vd":
        rs = [{"label": c[0], "text": c[1], "words": []} for c in _read_tsv(os.path.join(SRC, "CAB", "vd_2.tsv"))]
    _DATA[key] = rs
    return rs


def order(key):
    return [r["label"] for r in rows(key)]


def row(key, lab):
    for r in rows(key):
        if r["label"] == lab:
            return r
    return None


def lemmas_of(key, lab):
    r = row(key, lab)
    return [fold_lemma(w["lemma"]) for w in (r or {}).get("words", []) if w.get("lemma")]


def license_text(key, lab):
    r = row(key, lab)
    if not r:
        return ""
    rs = rows(key)
    i = rs.index(r)
    t = fold(r["text"])
    lems = " ".join(sorted(set(lemmas_of(key, lab))))
    extra = ""
    if i > 0 and fold(rs[i - 1]["text"]).split():
        extra += " " + fold(rs[i - 1]["text"]).split()[-1]
    if i + 1 < len(rs) and fold(rs[i + 1]["text"]).split():
        extra += " " + fold(rs[i + 1]["text"]).split()[0]
    return f" {t} | {lems} |{extra} "


# ---------------------------------------------------------------- annotated files
def annotated_path(key):
    return os.path.join(HERE, UNITS[key][0], f"annotated-{key}.rtl.md")


def translation_path(key):
    return os.path.join(HERE, UNITS[key][0], f"translation-{key}.rtl.md")


def read_annotated(key, path=None):
    """({label: hebrew}, label sequence, {label: source line}, {label: entry text}, problems) or None."""
    p = path or annotated_path(key)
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
    """Hebrew without the line tags, brackets, editorial marks, footnote refs, quotes and niqqud (keeps the maqaf)."""
    s = re.sub(r"\[\^[^\]]+\]", "", s)
    s = re.sub(r"\{[^}]*\}", "", s)
    s = re.sub(r"[\[\]⟨⟩*?\"'“”״]", "", s)
    s = re.sub(rf"[{NIQ}]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def nopunct(h):
    return re.sub(r"\s+", " ", re.sub(r"[.,;:!–—]", " ", h)).strip()


# ---------------------------------------------------------------- gates (renderings §5)
W = r"(?<![א-ת])ו?(?:ש|כש)?[בלהמכ]?"     # optional prefixes at a word start (never a class that swallows the root: §5.2)
E = r"(?![א-ת])"


def alt(*forms):
    return "(?:" + "|".join(forms) + ")"


# (regex on the bracket-free unvocalized line, licence regex on the licence text or None = never, why)
RESERVED = [
    # --- never (renderings §5.1): the words of Gen 1–3, 6–9 and 22 that no Indo-Iranian word licenses ---
    (W + alt("אלוהים", "אלהים", "אלהי", "אלוהיו", "אלוהינו", "אלוהיך") + E, None, "deva = אֵל, devāḥ = אֵלִים: אֱלֹהִים never"),
    (W + alt("ברא", "בורא", "בראו", "בראה", "בראתי", "נברא", "נבראו", "בריאה", "בריאת", "יברא", "בראם", "בוראו", "בריאתו", "הבריאה", "בריות", "בריה", "הבריות") + E, None, "the root ברא never (√sr̥j = שִׁלַּח, visŕ̥ṣṭi = הַשְׁלָחָה; √jan = הוֹלִיד; √kr̥ = עָשָׂה; √takṣ = חִשֵּׁל)"),
    (W + alt("תהום", "תהומות", "התהום", "תהומה") + E, None, "תְּהוֹם never (salilá = נַחְשׁוֹל; gambhīra = עָמֹק)"),
    (W + alt("תהו", "ותהו", "בהו", "ובהו") + E, None, "תֹּהוּ / בֹּהוּ never"),
    (W + alt("רקיע", "הרקיע", "רקיעים") + E, None, "רָקִיעַ never (antárikṣa = חֲלַל־הָאֲוִיר; dyú = שָׁמַיִם)"),
    (W + alt("ראשית", "בראשית", "מראשית", "ראשיתו", "ראשיתם") + E, None, "רֵאשִׁית never: ágre = בַּתְּחִלָּה, prathamá = רִאשׁוֹן (Gen 1:1 in the apparatus)"),
    (W + alt("מבול", "המבול", "למבול", "במבול", "מבולו") + E, None, "מַבּוּל never: ógha = שֶׁטֶף, saṃplava = הֲצָפָה (Gen 6–9 in the apparatus)"),
    (W + alt("תבה", "תיבה", "התבה", "התיבה", "בתיבה", "בתבה", "לתיבה") + E, None, "תֵּבָה never (an Egyptian loanword): nau = סְפִינָה"),
    (W + alt("תנין", "תנינים", "התנין", "התנינים", "לויתן", "לוויתן", "רהב") + E, None, "תַּנִּין / לִוְיָתָן / רַהַב never (áhi = נָחָשׁ, the dossier's comparison word)"),
    (W + alt("שאול", "שאולה", "לשאול") + E, None, "שְׁאוֹל never (Yama's realm in the source's own words)"),
    (W + alt("עדן", "בעדן") + E, None, "עֵדֶן never"),
    (W + alt("צלע", "הצלע", "צלעו", "צלעות", "מצלעותיו") + E, None, "צֵלָע never"),
    (r"עזר כנגד", None, "עֵזֶר כְּנֶגְדּוֹ never"),
    (W + r"(?:צלמ|צלם|דמות|דמויות)(?:ו|ה|ם|ן|נו|ך|כם|י|יו|יה|יהם)?" + E, None, "צֶלֶם / דְּמוּת never (rūpá = צוּרָה; Gen 1:26 in the apparatus)"),
    (W + alt("עקד", "ויעקד", "עקדה", "העקדה", "עקדו", "עקוד", "נעקד", "לעקוד", "עקידה", "העקידה") + E, None, "the root עקד never (√bandh = כָּפַת; Gen 22:9 in the apparatus)"),
    (W + alt("מאכלת", "המאכלת") + E, None, "מַאֲכֶלֶת never (así = חֶרֶב; Gen 22:6, 10 in the apparatus)"),
    (W + alt("שה", "השה", "שיו") + E, None, "שֶׂה never (Gen 22:7–8)"),
    (W + alt("העולה", "עולות", "העולות", "לעולה") + E, r"(?!)", "עֹלָה never (āhuti = נֶסֶךְ; yajñá = זֶבַח); the bare string עולה 'rising' is not gated – vocalize it עוֹלֶה"),
    (W + alt("ניחוח", "ניחח", "הניחוח") + E, None, "נִיחוֹחַ never (Gen 8:21)"),
    (W + alt("נשמה", "נשמת", "נשמתו", "נשמות", "הנשמה") + E, None, "נְשָׁמָה never: prāṇá = נְשִׁימָה, √an = נָשַׁם, ātmán = נֶפֶשׁ (Gen 2:7 in the apparatus)"),
    (W + alt("ערוה", "ערוות", "ערותה", "ערותו") + E, None, "עֶרְוָה never (Lev 18 in the apparatus)"),
    (W + alt("מאור", "מאורות", "המאורות", "המאור", "מאורים") + E, None, "מָאוֹר never (sū́rya = שֶׁמֶשׁ, candrámas = יָרֵחַ)"),
    (W + alt("כפר", "כפרה", "כופר", "יכפר", "הכפורים", "כפורים") + E, r" gram| maha\w*gram|(?:iva| na |nna ).*(?:gav| go| ga| dhen|vrs|vats|usr)|(?:gav| go| ga| dhen|vrs|vats|usr).*(?:iva| na )", "the root כפר never – except `כְּפָר` 'village' for grāma, and the simile כְּ־ + פַּר / פָּרָה 'like a bull / cow' where the source has iva / ná with a cattle word (write it vocalized)"),
    # --- only for the source's own counterpart (renderings §5.2) ---
    (W + alt("נחש", "הנחש", "נחשים", "הנחשים", "נחשי", "נחשה") + E, r" ahi| ahe| azh| azi| sarp| ahin", "נָחָשׁ only for áhi / Av. aži / sarpá"),
    (W + alt("חושך", "חשך", "החושך", "החשך", "חשכה", "חשיכה", "בחושך", "בחשך", "מחושך") + E, r"tama|tamis|tamas|(?<![a-z])tamo|andha|temah|tqma|tqm", "חֹשֶׁךְ only for támas / andhá (Av. təmah)"),
    (W + alt("רוח", "רוחות", "הרוח", "הרוחות", "רוחו", "ברוח", "רוחי", "לרוח") + E, r"vat|vay|vaat|vayu|mainii|mainy|manyu", "רוּחַ only for vā́ta / vāyú (Av. vāta) – the wind – and Av. mainiiu 'spirit'; ātmán = נֶפֶשׁ, prāṇá = נְשִׁימָה"),
    (W + alt("זרע", "הזרע", "זרעו", "זרעים", "זרעה", "זרעם", "לזרע", "מזרע") + E, r"ret|rait|bij|taoxm|tauxm|taox|garbh|vap", "זֶרַע only for rétas / bī́ja / Av. taoxman (and √vap 'sow')"),
    (W + alt("קשת", "הקשת", "קשתו", "בקשת", "קשתי") + E, r"dhanu|dhanv|thanva|indradhan", "קֶשֶׁת only for dhánus (Gen 9:13 in the apparatus)"),
    (W + alt("איל", "האיל", "אילים", "האילים") + E, r"mes|vrsn|aja |ura", "אַיִל only for meṣá (ram)"),
    (W + alt("עפר", "העפר", "עפרה", "לעפר") + E, r"pams|panc", "עָפָר only for pāṃsú (reṇú = אָבָק, §11.1)"),
    (W + alt("אדמה", "האדמה", "באדמה", "לאדמה", "אדמתו", "מאדמה", "מהאדמה") + E, r"bhum|bhu|zam|zem|kse|ksa|ksm", "אֲדָמָה only for bhū́mi (and Av. zam 'ground' where by sense)"),
    (W + alt("אדם", "האדם", "לאדם", "באדם", "מאדם", "כאדם") + E, r"purus|purs|puru|nar|nr|mas|masy|purusa", "אָדָם only for púruṣa (Av. maṣ̌iia 'man')"),
    (W + alt("טוב", "טובה", "טובים", "טובות", "הטוב", "הטובה", "הטובים", "הטובות", "טובו", "טובת", "מיטב", "היטיב", "וטוב") + E,
     r"bhadr|vasu|vasv|vasy|vasis|vam|sadh|srey|siva|\bsu|\bsvadhvar|\bsvoj|\bsvapi|\bsvap|saubh|antivam|vohu|vanh|vahis|srir|sri|hu|sev|sobh|kalya|bhavya|jyes|sres", "טוֹב only for bhadrá / vásu / vāmá / sādhú / su- (Av. vohu, vahišta)"),
    (W + alt("ברך", "בירך", "ברכה", "ברכת", "מבורך", "יברך", "ברוך", "ברכו", "ברכם", "ברכות") + E, r"asis|asir|svast|vand|bhadr|janu|jnu|jnubhih", "the root ברך only for āśís (and `בֶּרֶךְ` 'knee' for jā́nu) ('blessing, wish') / svastí"),
    (W + alt("ארור", "ארורה", "ארר", "אורר", "מארה") + E, r"sap|abhisap|nirrt", "the root ארר only for √śap"),
    (W + alt("שבת", "השבת", "שבתו", "שביתה", "שבתה", "וישבות", "שבות") + E, None, "the root שבת never"),
    (W + alt("קדוש", "קדושה", "קדושים", "הקדוש", "קודש", "הקודש", "קדש", "קידש", "מקדש", "המקדש", "הקדשה", "הקדשות", "הקדיש", "מוקדש", "מוקדשת", "מוקדשים", "התקדש", "מתקדש") + E, r"medhy|yajniy|pavitr|puny|suc|yasniy|yazat|spent", "the root קדש only for médhya / yajñíya / Av. spəṇta / yazata"),
    (W + alt("מזבח", "המזבח", "מזבחות", "מזבחו") + E, r"vedi|uttaraved|yup", "מִזְבֵּחַ only for védi (the altar-ground) – yū́pa = עַמּוּד־הַזֶּבַח"),
    (r"(?<![א-ת])ו?(?:נח|נוח|ינוח|לנוח)(?![א-ת])", r"(?!)", "נָח never (the string of Noah): √śī = שָׁכַב, √viś = שָׁקַע"),
    (W + alt("חי", "חיה", "חיים", "החיים", "חית", "חיות") + E, r"jiv|jiva|asu|ayu|ayus|visvayu|bhoj|prana|jav|gaya|gay|gai|gaeth|pasu|svap|mrg|bhu|jan|vaj|ji|vita|stao|pasv|vay|tiryag", "חַי / חַיָּה / חַיִּים only for jīvá / ásu / ā́yus / mr̥gá (animal) / Av. gaiia"),
]

# --- the Rigveda only (the 2026-11-13 harmonization, table A row 8): the biblical vocabulary of sin, forgiveness and
# confession never in a Rigveda line (the RV keys of projects 1, 2, 5, 6, 7 = kind "rv"; AB 7 and MBh 3.185 keep `חטא` for
# pāpá / pāpmán). The Varuṇa hymns ask for loosening and mercy: ā́gas `אשמה`, énas `עוון`, √muc `שחרר`, √mr̥ḍ `רחם`.
# Anchored at a word start (W); the verbal prefixes are a separate optional group after W, so no class swallows the
# root's first letter (ח, פ, ס, ת, ו); words that merely contain the letters are exempt (RV_EXEMPT).
VP = r"(?:[יתאנ]|הת|נת|מת|לה|ה|מ)?"   # imperfect / participle / infinitive / hitpael prefixes, after the W prefixes
RV_RESERVED = [
    (W + VP + r"ח[וי]?ט[יו]?א", None, "the root חטא never in the Rigveda (ā́gas = אשמה, énas = עוון; 2026-11-13, row 8)"),
    (W + alt("חיטוי", "חטוי") + E, None, "the root חטא never in the Rigveda (2026-11-13, row 8)"),
    (W + VP + r"פו?ש[וי]?ע", None, "פשע never in the Rigveda (2026-11-13, row 8)"),
    (W + VP + r"סו?ל[יו]?ח", None, "סלח / סליחה never in the Rigveda (√mr̥ḍ = רִחֵם; 2026-11-13, row 8)"),
    (W + alt("וידוי", "וידויים", "וידויו", "ווידוי", "ווידויים") + E, None, "וידוי never in the Rigveda (2026-11-13, row 8)"),
    (W + r"(?:[יתאנ]|מ|לה|ה)?תוו?ד(?:ה|ו|ות|ים|ינו|תי|ית|ת|תם)" + E, None, "התוודה never in the Rigveda (2026-11-13, row 8)"),
    (W + r"חרו[ןנ]", None, "חרון (אף) never in the Rigveda (√hr̥̄ = זעף, héḷas = רוגז; 2026-11-13, row 8)"),
]
# whole words that contain a gated string of RV_RESERVED but are another word
RV_EXEMPT_RX = r"[ובלמהכש]{0,3}(?:מפשע(?:ה|ות|תו|תה)|תודה|תודות|התודה|לתודה|בתודה|אסלוחי)"  # groin, thanks, Asalluḫi


V = NIQ
RW = rf"(?<![{V}א-ת])[ובלמהכש]?"
RE_ = rf"(?![{V}א-ת])"
# (regex on the RAW line, condition regex on the licence text: if it matches, the unvocalized string is an error; why)
TRAPS = [
    (RW + r"(?:אל|אלים|אלה|אלות|אלי|אלת)" + RE_, r" dev| daev| sura| yazat", "deva: אֵל / אֵלִים / אֵלָה / אֵלוֹת always vocalized ('to', 'these')"),
    (RW + r"(?:ימה)" + RE_, r"yama|yima", "Yama / Yima: always vocalized יָמָה / יִימָה ('to the sea')"),
    (RW + r"(?:ימי)" + RE_, r"yami", "Yamī: always vocalized יָמִי ('days of')"),
    (RW + r"(?:מנו)" + RE_, r"manu|manav|manor|manos|mano", "Manu: always vocalized מָנוּ ('they counted', 'from us')"),
    (RW + r"(?:סומה)" + RE_, r"som", "Soma: always vocalized סוֹמָה ('blind')"),
    (RW + r"(?:מיטרה)" + RE_, r"mitr|mithr", "Mitra: always vocalized מִיטְרָה ('mitre')"),
    (RW + r"(?:אגני)" + RE_, r"agn", "Agni: vocalized אַגְנִי at its first occurrence in each file"),
    (RW + r"(?:אשה|אישה)" + RE_, r"agn|svah|svaha", "אִשֶּׁה ('fire-offering') / אִשָּׁה ('woman'): vocalize where both are possible"),
    (RW + r"(?:מות)" + RE_, r"mrtyu|mrty|mrt|mar", "מָוֶת / מוֹת / מוּת: vocalize the unvocalized מות"),
    (RW + r"(?:אדיטי|אדיתי)" + RE_, r"aditi", "Aditi: always vocalized אַדִיטִי"),
    (RW + r"(?:אורה|אורא)" + RE_, r"ahur|ahura", "Ahura: write אֲהוּרָה, vocalized"),
    (RW + r"(?:מרוטים)" + RE_, r"marut", "the Maruts: always vocalized מַרוּטִים ('plucked')"),
    (RW + r"(?:אריה|אריים|אריות)" + RE_, r" ary", "ā́rya: always vocalized אָרְיָה ('lion')"),
]


# ---------------------------------------------------------------- renderings tables
@functools.cache  # read once per run: verify asks for it at every line
def _table(section_prefix):
    p = os.path.join(HERE, "renderings.md")
    out = []
    if not os.path.exists(p):
        return out
    insec = False
    for l in open(p, encoding="utf-8"):
        if l.startswith("## ") or l.startswith("### "):
            insec = l.lstrip("#").strip().startswith(section_prefix)
            continue
        if insec and l.startswith("|") and not l.startswith("|---"):
            cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", l.strip().strip("|"))]
            out.append(cells)
    return out


def names():
    """[(source regex on the folded text, hebrew_vocalized, hebrew_plain, star, what)] from renderings §3.1:
    | Source name | folded-source regex | Hebrew | ★ | note |."""
    out = []
    for cells in _table("3.1"):
        if len(cells) < 4 or cells[0].lower().startswith("source"):
            continue
        rx = cells[1].strip("`")
        heb = cells[2].strip("`")
        if not rx or not heb:
            continue
        out.append((rx, heb, strip_marks(heb), cells[3] == "★", cells[0]))
    return out


def formulas():
    """renderings §8: | F<n> | folded-source regex | Hebrew regex | lines |"""
    out = []
    for cells in _table("8."):
        if len(cells) < 4 or not re.match(r"^F\d+$", cells[0]):
            continue
        out.append((cells[0], cells[1].strip("`"), cells[2].strip("`"), cells[3]))
    return out


# ---------------------------------------------------------------- the checks of one line
def lic(rx, key, lab):
    if rx is None:
        return False
    if UNITS[key][0] in RV_BOOK_PROJECTS:
        # Book 7 and Book 2 (Round 7 run 1): a short licence (1–3 letters) must start a word – an unrelated word that contains it (the *vam* of
        # *tvám*, the *nr* of *satyānr̥té*) no longer licenses; the Avestan *gaiia* "life" licences do not apply to Vedic
        # *gáya* "household"
        alts = rx.split("|") if "(" not in rx else [rx]
        alts = [a for a in alts if a not in ("gaya", "gay", "gai", "gaeth")]
        alts = [(r"(?<![a-z])" + a) if re.fullmatch(r"[a-z]{1,3}", a) else a for a in alts]  # short ones start a word
        return re.search("|".join(alts), license_text(key, lab)) is not None
    return re.search(rx, license_text(key, lab)) is not None


def _heb_has(plain, h):
    h = strip_marks(h)
    words = re.split(r"[\s,.;:!?–—…()\[\]]+", plain)
    cands = {h}
    if len(h) > 3 and h.startswith("ה"):
        cands.add(h[1:])
    for c in cands:
        if " " in c or "־" in c:
            if re.search(r"(?<![א-ת])[ובלמהכש]{0,3}" + re.escape(c) + r"(?![א-ת])", plain) or \
                    re.search(r"(?<![א-ת])[ובלמהכש]{0,3}" + re.escape(c.replace("־", " ")) + r"(?![א-ת])", plain.replace("־", " ")):
                return True
            continue
        for w in words:
            for part in w.split("־"):
                for k in range(0, 4):
                    stem = part[k:] if k <= len(part) else ""
                    if stem == c or (stem.startswith(c) and stem[len(c):] in ("ים", "ות", "ית", "יות", "יים", "ה", "י", "ן")) \
                            or (c.endswith("י") and stem == c + "ם"):  # a name in -י with the plural -ים (אגני → אגנים)
                        if re.fullmatch(r"[ובלמהכש]{0,3}", part[:k]):
                            return True
    return False


def _find_word(heb, hp):
    first = hp.split()[0].split("־")[0]
    cands = {first} | ({first[1:]} if len(first) > 3 and first.startswith("ה") else set())
    for w in re.split(r"[\s־,.;:!?–—…()\[\]]+", heb):
        p = strip_marks(w)
        for c in cands:
            for k in range(0, 4):
                if not re.fullmatch(r"[ובלמהכש]{0,3}", p[:k]):
                    continue
                stem = p[k:]
                if stem == c or (stem.startswith(c) and stem[len(c):] in ("ים", "ות", "ית", "יות", "יים", "ה", "י", "ן")) \
                        or (c.endswith("י") and stem == c + "ם"):  # as in _heb_has: אגני → אגנים (Round 7 part 7)
                    return w
    return ""


# whole words that contain a gated string but are another word (guidelines §5.2: exempt them, do not make translators
# write around them); Round 7 run 1: the forms of בִּקֵּשׁ contain קשת
EXEMPT_RX = r"[ובלמהכש]{0,3}(?:מ|נ|ת|י)?בי?קש(?:ת|תי|תם|תן|ות|תו|תה)"  # every form of בִּקֵּשׁ / בַּקָּשָׁה (קשת)
EXEMPT_WORDS = {"לשבת", "ולשבת", "שמחי", "שבחי", "ושבחי", "לשאול", "לשאל", "מבקשת", "בקשת", "ביקשת", "מבקשות", "בקשתי", "ביקשתי", "בקשתם", "ביקשתם", "ובקשת", "ומבקשת"}


def _whole_word(s, m):
    a, b = m.start(), m.end()
    while a > 0 and "\u05d0" <= s[a - 1] <= "\u05ea":
        a -= 1
    while b < len(s) and "\u05d0" <= s[b] <= "\u05ea":
        b += 1
    return s[a:b].strip()


def check_line(key, lab, heb, body, out, first_seen=None):
    """Run the gates on one entry; append messages to out; return the number of errors."""
    bad = 0
    plain = strip_marks(heb)
    r = row(key, lab) or {"text": "", "words": []}
    src = r["text"]
    srcf = " " + fold(src) + " "
    rv = UNITS[key][2] == "rv"
    for rx, allow, why in RESERVED + (RV_RESERVED if rv else []):
        m = next((x for x in re.finditer(rx, plain) if _whole_word(plain, x) not in EXEMPT_WORDS
                  and not re.fullmatch(EXEMPT_RX, _whole_word(plain, x))
                  and not (rv and re.fullmatch(RV_EXEMPT_RX, _whole_word(plain, x)))), None)
        if m and not lic(allow, key, lab):
            if re.search(r"\[היתר שער: [^\]]*" + re.escape(m.group(0).strip()), body):
                continue
            out.append(f"RESERVED {key} {lab}: «{m.group(0).strip()}» – {why}\n    {heb}\n    src: {src}")
            bad += 1
    for rx, hv, hp, star, what in names():
        if not re.search(rx, srcf) or ("(RV)" in what and UNITS[key][2] != "rv") or (re.search(r"\(RV \d+\)", what) and UNITS[key][0] not in RV_BOOK_PROJECTS) \
                or ("(AB)" in what and not key.startswith("AB")) \
                or ("(BAU)" in what and UNITS[key][0] != P22) \
                or ("(CHU)" in what and UNITS[key][0] != P24) \
                or ("(BAU, CHU)" in what and UNITS[key][0] not in (P22, P24)) \
                or (UNITS[key][0] == P24 and what == "Vasiṣṭha") \
                or (UNITS[key][0] == P22 and what == "Vasiṣṭha" and lab.startswith("6.")):  # 6.1, 6.3: vasiṣṭha "most excellent", no name
            continue
        if not _heb_has(plain, hp):
            if f"[היתר שם: " in body:
                continue
            out.append(f"NAME {key} {lab}: {what} → {hv} (renderings §3) is not in the line\n    {heb}")
            bad += 1
        elif first_seen is not None and hp not in first_seen:
            first_seen.add(hp)
            if not re.search(rf"[{NIQ}]", _find_word(heb, hp)):
                out.append(f"VOCALIZE {key} {lab}: the first occurrence of {hv} in the file must be vocalized\n    {heb}")
                bad += 1
    for rx, cond, why in TRAPS:
        if re.search(rx, heb) and lic(cond, key, lab):
            out.append(f"UNVOCALIZED {key} {lab}: {why}\n    {heb}")
            bad += 1
    # the prohibitive mā́ (accented: not the enclitic mā "me"): אַל always vocalized (renderings §7.3)
    if re.search(r"(?<!\S)(?:mā́|mó|mā́kiḥ|mā́kis|mā́kiṣ|mā́kīm)(?!\S)", src) and re.search(RW + "אל" + RE_, heb) \
            and not re.search("אַל|לבל", heb):
        out.append(f"UNVOCALIZED {key} {lab}: the prohibitive mā́: always vocalized אַל ('to')\n    {heb}")
        bad += 1
    for fid, grx, hrx, _ in formulas():
        if re.search(grx, srcf) and not re.search(nopunct(hrx), nopunct(plain)) and "[סטייה מן הנוסחה" not in body:
            out.append(f"FORMULA {key} {lab}: {fid} `{grx}` → `{hrx}` (renderings §8)\n    {heb}\n    src: {src}")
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


def check_dossier():
    """RV 1.32: the dossier's excerpt and the full hymn must carry the same Hebrew line by line."""
    a = read_annotated("RV1.32")
    d = read_annotated("RV1.32", DOSSIER_RV)
    if a is None or d is None:
        return 0
    bad = 0
    for lab in d[1]:
        if lab in a[0] and a[0][lab] != d[0][lab]:
            print(f"DOSSIER RV1.32 {lab}: the full hymn and the fifth-day dossier differ\n   here:    {a[0][lab]}\n   dossier: {d[0][lab]}")
            bad += 1
        if lab in a[2] and lab in d[2] and a[2][lab] != d[2][lab]:
            print(f"DOSSIER RV1.32 {lab}: source lines differ\n   {a[2][lab]}\n   {d[2][lab]}")
            bad += 1
    return bad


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
    if "RV1.32" in keys:
        bad += check_dossier()
    allh = all_hebrew()
    groups = {}
    for k2, lab2, nk in _corpus():
        if nk and len(nk.split()) >= 3:
            groups.setdefault(nk, []).append((k2, lab2))
    nd = 0
    print("\nRepeated lines (identical folded source) with different Hebrew (justify in the apparatus or fix):")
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
    print(f"\n{nd} repeated-line difference(s); problems: {bad}")
    return bad == 0


# ---------------------------------------------------------------- data, tr, fill, dictionaries, lemma, lexmap, grep
def _corpus():
    """Every unit's folded lines. A unit whose git-ignored local base is missing (a fresh VM where TITUS is unreachable:
    `sources_sync.py fetch` cannot restore its pages) is skipped with a note, so the other units' work goes on (Round 9 run 1)."""
    out = []
    for k2 in UNITS:
        try:
            out += [(k2, r["label"], fold(r["text"])) for r in rows(k2)]
        except FileNotFoundError as e:
            print(f"(note: {k2} skipped in the repeated-line search – its local base is missing: {e.filename})", file=sys.stderr)
    return out


def _similar(key, lab, nk, corpus, allh, thr=0.8):
    out = []
    for k2, l2, n2 in corpus:
        if (k2, l2) == (key, lab) or not n2:
            continue
        if n2 == nk:
            rr = 1.0
        elif len(nk.split()) >= 4 and abs(len(n2) - len(nk)) < 0.4 * len(nk):
            sm = difflib.SequenceMatcher(None, n2, nk)
            rr = sm.ratio() if sm.real_quick_ratio() >= thr and sm.quick_ratio() >= thr else 0
            if rr < thr:
                continue
        else:
            continue
        out.append((rr, k2, l2, n2, allh.get(k2, {}).get(l2) or "(not yet drafted)"))
    out.sort(key=lambda x: -x[0])
    return out


def cmd_units():
    for k, u in UNITS.items():
        print(f"{k}\t{u[0]}\t{len(rows(k))} lines\t{u[1]}\t{'drafted' if os.path.exists(annotated_path(k)) else ''}")


def _span(key, a=None, b=None):
    rs = rows(key)
    labs = [r["label"] for r in rs]
    def _ix(x, last=False):
        if x in labs:
            return labs.index(x)
        cand = [n for n, l in enumerate(labs) if re.match(rf"{re.escape(x)}[a-z]{{1,2}}$", l)]  # a bare stanza number
        if not cand:
            sys.exit(f"no label {x} in {key}")
        return cand[-1] if last else cand[0]
    i = _ix(a) if a else 0
    j = _ix(b, True) if b else ((_ix(a, True) if a else len(rs) - 1))
    return rs[i:j + 1]


def cmd_data(key, a=None, b=None):
    corpus = _corpus()
    allh = all_hebrew()
    nm = names()
    fs = formulas()
    sp = _span(key, a, b)
    print(f"# {key} ({UNITS[key][1]}): line data {sp[0]['label']}–{sp[-1]['label']}\n")
    if UNITS[key][2] == "rv":
        print("Words: form – Zurich lemma (grammar; features) – a human-made annotation, but check every form that carries "
              "a tense, a parallel or a gate (`gra <lemma>`, `mw <lemma>`).\n")
    for r in sp:
        kind = f"   [{r['kind']}]" if r.get("kind") == "verse" else ""
        print(f"### {r['label']}{kind}")
        print(f"`{r['text']}`")
        for w in r["words"]:
            print(f"- `{w['form']}` – {w['lemma']} ({w['gram']}{'; ' + w['feats'] if w['feats'] else ''})")
        srcf = " " + fold(r["text"]) + " "
        nn = [(what, hv) for rx, hv, hp, st, what in nm if re.search(rx, srcf)]
        if UNITS[key][0] == P22 and r["label"] in BAU_NOTES:
            print("- BASE NOTE: " + BAU_NOTES[r["label"]])
        if UNITS[key][0] == P24:
            for pre, note in CHU_NOTES.items():
                if re.match(rf"{re.escape(pre)}(?!\d)", r["label"]):
                    print("- BASE NOTE: " + note)
        if nn:
            print("- NAMES (renderings §3): " + "; ".join(f"{w} = {hv}" for w, hv in nn))
        for fid, grx, hrx, _ in fs:
            if re.search(grx, srcf):
                print(f"- FORMULA {fid}: `{hrx}`")
        nk = fold(r["text"])
        if nk and len(nk.split()) >= 3:
            for rr, k2, l2, n2, h in _similar(key, r["label"], nk, corpus, allh)[:5]:
                print(f"- {'identical' if rr == 1.0 else f'similar {rr:.2f}'}: {k2} {l2} → {h}")
        if key == "RV1.32":
            d = read_annotated("RV1.32", DOSSIER_RV)
            if d and r["label"] in d[0]:
                print(f"- THE DOSSIER'S HEBREW (copy, revise only with a reason, and then revise the dossier too): {d[0][r['label']]}")
        print()


def cmd_tr(key, a=None, b=None):
    proj, title, kind, spec = UNITS[key]
    if kind != "rv":
        print("No aligned rank-3 translation for this text: read the PD translation in ../sources/Archive-org--PD-translations/ "
              "(see the translator brief, §5), after drafting.")
        return
    sp = _span(key, a, b)
    sts = []
    for r in sp:
        st = re.match(r"\d+", r["label"]).group(0)
        if st not in sts:
            sts.append(st)
    trs = _read_tsv(_rv_tr_path(*spec))
    for st in sts:
        print(f"## {key} stanza {st}")
        for c in trs:
            if c[0] == st:
                print(f"- {c[1]}: {c[2]}")
        print()


def cmd_fill(path):
    path = os.path.abspath(path)
    m = re.search(r"annotated-([A-Z0-9.-]+)\.rtl\.md$", path)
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


# IAST / ISO → SLP1 (for the csl-orig keys)
_SLP = [("r̥̄", "F"), ("r̥", "f"), ("l̥", "x"), ("ṝ", "F"), ("ṛ", "f"), ("ḷ", "x"), ("ai", "E"), ("au", "O"),
        ("kh", "K"), ("gh", "G"), ("ch", "C"), ("jh", "J"), ("ṭh", "W"), ("ḍh", "Q"), ("th", "T"), ("dh", "D"),
        ("ph", "P"), ("bh", "B"), ("ā", "A"), ("ī", "I"), ("ū", "U"), ("ṅ", "N"), ("ñ", "Y"), ("ṭ", "w"), ("ḍ", "q"),
        ("ṇ", "R"), ("ś", "S"), ("ṣ", "z"), ("ṃ", "M"), ("ṁ", "M"), ("ḥ", "H"), ("ē", "e"), ("ō", "o")]


def to_slp1(w):
    w = unicodedata.normalize("NFC", w.strip().lower())
    w = re.sub(r"[√\-\d\s]", "", w)
    w = unicodedata.normalize("NFD", w)
    w = "".join(c for c in w if c not in "́̀")  # accents
    w = unicodedata.normalize("NFC", w)
    for a, b in _SLP:
        w = w.replace(unicodedata.normalize("NFC", a), b)
    return w


def _csl(fname, word, limit=6):
    k = word if re.fullmatch(r"[A-Za-z]+", word) and re.search(r"[A-Z]", word) else to_slp1(word)
    p = os.path.join(SRC, "Sanskrit-lexicon--csl-orig", fname)
    out, cur, keep = [], [], False
    for ln in open(p, encoding="utf-8"):
        if ln.startswith("<L>"):
            keep = re.search(r"<k1>([^<]+)<", ln) is not None and re.search(r"<k1>([^<]+)<", ln).group(1) == k
            cur = [ln.rstrip()] if keep else []
            continue
        if ln.startswith("<LEND>"):
            if keep and cur:
                out.append("\n".join(cur))
                if len(out) >= limit:
                    break
            keep = False
            continue
        if keep:
            cur.append(ln.rstrip())
    if not out:
        print(f"{fname}: no entry for {word} (SLP1 {k})")
    for e in out:
        print(e[:3000] + ("…" if len(e) > 3000 else "") + "\n")


def _cab(params):
    url = "https://cab.geschkult.fu-berlin.de/exist/apps/cab/dictionary/dictionary-data.xql?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as f:
        return json.load(f)


def cmd_ave(form):
    d = _cab({"op": "word", "form": form})
    for r in d.get("results", []) if isinstance(d.get("results"), list) else [d]:
        print(json.dumps(r, ensure_ascii=False)[:8000])
    if not d.get("results"):
        d = _cab({"op": "search", "query": form, "mode": "contains", "limit": 15})
        for r in d.get("results", []):
            print(f"{r.get('cabLemma')}  (AIW {r.get('aiwLemma')} {r.get('aiwId')}): {r.get('meaning')}")


def cmd_avelemma(lemma):
    d = _cab({"op": "glossary", "lemma": lemma})
    print(json.dumps(d, ensure_ascii=False, indent=1)[:4000])
    d = _cab({"op": "lemma-words", "lemma": lemma})
    for r in d.get("results", []):
        print(f"- {r.get('word')}: " + "; ".join(m.get("text", "") for m in r.get("morphologies", [])))


def cmd_lemma(pat):
    rx = re.compile(pat)
    allh = all_hebrew()
    n = 0
    for k in UNITS:
        if UNITS[k][2] != "rv":
            continue
        for r in rows(k):
            hit = [w for w in r["words"] if rx.search(w["lemma"]) or rx.search(fold_lemma(w["lemma"]))]
            if hit:
                n += 1
                h = allh.get(k, {}).get(r["label"])
                print(f"{k} {r['label']}: {', '.join(w['form'] for w in hit)}  `{r['text']}`\n    {h or '(not yet drafted)'}")
    print(f"{n} line(s)")


_PIRUK = re.compile(r"`([^`]+)`\s*–\s*\*?([^\s(\"„“,;*]+)\*?[^;]*?\(\"([^\"]+)\"\)")


def lexmap_dict():
    """{folded lemma: {Hebrew: [KEY:label …]}} from the פירוק bullets of every drafted file."""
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
                        lem = fold_lemma(mm.group(2))
                        hb = strip_marks(mm.group(3))
                        if lem:
                            m.setdefault(lem, {}).setdefault(hb, []).append(f"{k}:{lab}")
    return m


def cmd_freq(keys, top=150):
    """The commonest Zurich lemmas of KEYs (RV only), each with its count there, in Book 7 and in the drafted files'
    Hebrew (lexmap): the shared words a translator must keep one Hebrew for (Round 7 run 1)."""
    from collections import Counter
    here, b7 = Counter(), Counter()
    for k in B7_KEYS:
        for r in rows(k):
            for w in r["words"]:
                b7[fold_lemma(w["lemma"])] += 1
    shown = {}
    for k in keys:
        for r in rows(k):
            for w in r["words"]:
                fl = fold_lemma(w["lemma"])
                here[fl] += 1
                shown.setdefault(fl, w["lemma"])
    lm = lexmap_dict()
    print(f"# The commonest lemmas of {keys[0]}…{keys[-1]} ({len(keys)} text(s)): lemma – count here / in Book 7 – the Hebrew of the drafted files\n")
    for fl, n in here.most_common(int(top)):
        hs = lm.get(fl, {})
        h = "; ".join(f"{hb} ×{len(v)} ({v[0]})" for hb, v in sorted(hs.items(), key=lambda x: -len(x[1]))[:4]) or "—"
        print(f"- {shown[fl]} – {n} / {b7[fl]} – {h}")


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
                        lem = fold_lemma(mm.group(2))
                        hb = strip_marks(mm.group(3))
                        if lem:
                            m.setdefault(lem, {}).setdefault(hb, []).append(f"{k}:{lab}")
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
    print("RESERVED (Hebrew regex | licensed by | why):")
    for rx, allow, why in RESERVED:
        print(f"  {rx}\n      ← {allow or 'NEVER'}  ({why})")
    print("\nRESERVED in the Rigveda keys only (kind rv; exempt words: " + RV_EXEMPT_RX + "):")
    for rx, allow, why in RV_RESERVED:
        print(f"  {rx}\n      ← {allow or 'NEVER'}  ({why})")
    print("\nTRAPS:")
    for rx, cond, why in TRAPS:
        print(f"  {rx}  [{cond}]  {why}")
    print("\nFORMULAS:")
    for fid, g, h, lines in formulas():
        print(f"  {fid}: {g}  →  {h}   ({lines})")
    print("\nNAMES:")
    for rx, hv, hp, st, what in names():
        print(f"  {what} [{rx}] = {hv}{' ★' if st else ''}")


def cmd_selftest():
    n, fails = 0, 0
    for cells in _table("10."):
        if len(cells) < 3:
            continue
        m = re.match(r"^([A-Z0-9.]+) (\S+)$", cells[0])
        if not m or m.group(1) not in UNITS:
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


GENERATED = ("<!--\nGENERATED FILE. Do not edit by hand.\nBuilt by ../vedic_tools.py build from {src}.\n"
             "To change the text, edit those files and run: python3 -I -B ../vedic_tools.py build\n-->\n\n")


def build_one(key):
    pdir = os.path.join(HERE, UNITS[key][0])
    ip = os.path.join(pdir, f"translation--intro-{key}.rtl.md")
    intro = open(ip, encoding="utf-8").read().rstrip("\n") if os.path.exists(ip) else f"## {UNITS[key][1]}"
    out, notes, n = [], [], 0
    secs = sections(key)
    for s in secs:
        if s[0] == "h":
            out.append(f"\n### {s[1]}\n")
        else:
            ref = ""
            if s[3]:
                n += 1
                ref = f"[^{key}-{n}]"
                notes.append(f"[^{key}-{n}]: {s[3]}")
            out.append(f"**{s[1]}** {s[2]}{ref}  ")
    body = intro + "\n" + "\n".join(out) + "\n" + ("\n" + "\n\n".join(notes) + "\n" if notes else "")
    head = GENERATED.format(src=f"translation--intro-{key}.rtl.md and the `## ` headings, `>` lines and `הערת שוליים` bullets of annotated-{key}.rtl.md")
    open(translation_path(key), "w", encoding="utf-8").write(head + body)
    print(f"translation-{key}.rtl.md: {sum(1 for s in secs if s[0] == 'l')} lines, {n} footnotes")
    return body


def build(keys=None):
    done = {}
    for k in [k for k in present_keys() if not keys or k in keys]:
        done[k] = build_one(k)
    # each project's translation.rtl.md: its head + its texts, in the UNITS order
    for proj in PROJECT_TITLES:
        ks = [k for k in (PROJECT_EMBEDS.get(proj) or [k for k in UNITS if UNITS[k][0] == proj]) if os.path.exists(translation_path(k))]
        if not ks or (keys and not set(keys) & set(ks)):  # `build KEY` touches only the projects that hold KEY (Round 10 run 6)
            continue
        pdir = os.path.join(HERE, proj)
        hp = os.path.join(pdir, "translation--head.rtl.md")
        head = open(hp, encoding="utf-8").read().rstrip("\n") if os.path.exists(hp) else f"# {PROJECT_TITLES[proj]}"
        parts = []
        for k in ks:
            t = open(translation_path(k), encoding="utf-8").read()
            t = re.sub(r"^<!--.*?-->\n\n", "", t, flags=re.S)
            parts.append(t.rstrip("\n"))
        src = ", ".join(f"translation-{k}.rtl.md" for k in ks)
        text = GENERATED.format(src=f"translation--head.rtl.md and {src}") + head + "\n\n" + "\n\n---\n\n".join(parts) + "\n"
        open(os.path.join(pdir, "translation.rtl.md"), "w", encoding="utf-8").write(text)
        print(f"{proj}/translation.rtl.md: {len(ks)} text(s)")
    return verify([k for k in present_keys() if (not keys or k in keys) and _base_ok(k)])


def _base_ok(k):
    """False (with a note) for a unit whose git-ignored local base is missing (a fresh VM; Round 9 run 1)."""
    try:
        rows(k)
        return True
    except FileNotFoundError as e:
        print(f"(note: {k} not verified – its local base is missing: {e.filename})", file=sys.stderr)
        return False


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    cmd, rest = a[0], [x for x in a[1:] if not x.startswith("--")]
    if cmd in ("verify", "build", "convert"):
        rest = expand_keys(rest)
    if cmd == "convert":
        return cmd_convert(rest)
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
    if cmd == "mw" and rest:
        return _csl("mw.txt", rest[0])
    if cmd == "gra" and rest:
        return _csl("gra.txt", rest[0])
    if cmd == "ave" and rest:
        return cmd_ave(rest[0])
    if cmd == "avelemma" and rest:
        return cmd_avelemma(rest[0])
    if cmd == "lemma" and rest:
        return cmd_lemma(rest[0])
    if cmd == "freq" and rest:
        return cmd_freq(expand_keys(rest))
    if cmd == "lexmap":
        return cmd_lexmap(rest[0] if rest else None)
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
