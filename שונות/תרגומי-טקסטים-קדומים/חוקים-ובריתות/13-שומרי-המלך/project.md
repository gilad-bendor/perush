# Project 13: the king's bodyguard (key PG)

Round 14 run 3 (2026-12-26). Read `../corpus.md`, `../renderings.md` §7, `../renderings--oaths-and-instructions.md`.

## Scope and base
- **PG**: the instructions for the *MEŠEDI*, CTH 262, 262 lines; practically one tablet, IBoT 1.36. The colophon says "not finished": the second tablet is lost.
- No open modern translation is on disk (Güterbock – van den Hout 1991 and Miller 2013 are ©: not used).

**The measured rule (every project of this run).** A text is taken when its best copy, or its copies together, keep two whole words in at least 60 % of their lines, over some 30 lines or more. Inside a taken text a paragraph is left out when fewer than half of its lines are readable (a line is readable when it keeps at least half as many whole words as an ordinary intact line of its text, or has no real gap). Script: the run's scratchpad; the omitted paragraphs stand in the head of each `composite-<KEY>.tsv` (or `OMIT` in `tools/hittite_tools.py`). The paragraph numbers count the tablet's own rulings and keep their gaps. In §29 the foot of col. ii (lines 1–8) is left out and the head of col. iii (9–13) kept.

## Progress
- 2026-12-26: bases built and checked (`comp-check` 0 problems, `comp-score`), renderings fixed (`../renderings--oaths-and-instructions.md`).
- 2026-12-26: **complete (first draft)**: every line translated, reviewed after a blind reading (`review-<KEY>.md`), read once more as Hebrew alone (`review-last-reading.md`), built; `verify --strict` 0 problems.

## Key findings
- **Almost no reasons and no threats:** the text says who stands where, with what in his hand, who speaks to whom. Its order is of places (right, left, before, behind, one IKU apart), not of ranks alone.
- **Leave to go out passes from mouth to ear up to the chief of the guard, and comes back as "let him go!"** (§§6–8); the king himself counts the man (8.4).
- **The king is handed over**: from the chief of the palace servants to the chief of the guard when the coach sets out (19.6), and back when he steps down (47.2–47.3).
- **Petitioners are brought to the king during his outing, one by one** (§§29–39), and each man who stands there has his side and his way back.
- **34.2 and Ezek 46:9** are two orders for movement in a court, opposite to each other: back by the same way, never by the same gate.
- **Three languages by name**: the barber is called in Hattic (12.2), "aside!" is said in Nesite (41.5), one lost call is in Luwian (55.1).

## Proposals

### Translator, PG (2026-12-26; 262 lines)
**Tense:** the whole text is in the Hebrew present (stage directions; brief §3), prohibitions too (`אינו יוצא`, `אינם יורדים`); only the quoted `paiddu` is a wish (`ילך!`). If the reviewer prefers futures for the prohibitions, they are all lines with UL.

**The table of offices, places and positions (one Hebrew each)**
| Hittite | Hebrew |
|---|---|
| {LÚ}*MEŠEDI*; GAL *MEŠEDI*; UGULA 10 (*MEŠEDI*) | `שומר־המלך`, `שומרי־המלך`, one of them `אחד משומרי־המלך`; `ראש שומרי־המלך`; `ממונה העשרה (של שומרי־המלך)` |
| *duyanalli-*, *tarriyanalli-*; *ara-* | `השני במעלה`, `השלישי במעלה`; `חבר` |
| LÚ ŠUKUR KÙ.SI₂₂; UGULA 10 ŠUKUR KÙ.SI₂₂ | `איש חנית־הזהב`, pl. `אנשי …`; `ממונה העשרה של חנית־הזהב` |
| LÚ ŠUKUR; LÚ ŠUKUR DUGUD; GAL LÚ.MEŠ ŠUKUR | `איש החנית`, pl. `אנשי החנית`; `אנשי החנית הנכבדים`; `ראש אנשי החנית` |
| DUMU.É.GAL; GAL DUMU.MEŠ.É.GAL; ŠA {GIŠ}ŠUKUR DUMU.É.GAL | `נער ההיכל`, `נערי ההיכל`; `ראש נערי ההיכל`; `נער ההיכל של החנית` |
| (LÚ.MEŠ) LIM ṢĒRI; UGULA LIM ṢĒRI; UGULA LIM | `אנשי אלף השדה`; `ממונה אלף השדה`; `ממונה האלף` |
| NIMGIR.ÉRIN.MEŠ; UGULA NIMGIR.ÉRIN.MEŠ | `כרוז הצבא`; `ממונה כרוזי הצבא` |
| Ì.DU₈; KISAL.LUḪ; ŠU.I; A.ZU; ŠÀ.TAM; KUŠ₇; UGULA DUMU.MEŠ KIN; KARTAPPU | `שוער`; `שוטף החצר`; `גַּלָּב`; `רופא`; `גזבר`; `רַכָּב`; `ממונה השליחים`; `נֶהָג` |
| *šalašḫa-*; *kīta-*; ALAM.ZU₉; LÚ {GIŠ}GU.ZA; *ḫaggazuwašši-* | `איש הַשַּׁלַשְׁחָה`, pl. `אנשי הַשַּׁלַשְׁחָה`; `איש־הַקִּיתָה`; `השחקנים`; `איש־הכיסא`; `חַגַּזוּוַשִּׁי(?)` |
| DUGUD; SIG₅; *BĒLU*; *šarkanti-* | `נכבד`; `קצין`; `אדון`; `תובע` |
| *ḫalentu-*; *ḫila-*; *ḫilammar*; KÁ.GAL (GAL); KÁ; *luštani-*; *kaškaštipa-*; *arkiu-*; *aška-*; *tunnakkeššar*; É.GAL | `ארמון`; `חצר`; `בית־השער`; `השער הגדול`; `פתח`; `השער הקטן`; `כַּשְׁכַּשְׁתִּפָּה`; `אַרְכִּיוּ`; `שער`; `החדר הפנימי`; `היכל` |
| ZAG-*az*; GÙB-*laz*; EGIR-*an*, EGIR-*pa*, EGIR-*anda*; *peran*; *peran ḫuwai-* with no object; *menaḫḫanda*; *tapuš(z)a*; *andurza* / *araḫza*; *kattan*; *manninkuwan* | `מימין`; `משמאל`; `מאחור(י)`; `לפני`; `רץ בראש`; `מול`; `מן הצד`, `לצד`; `מבפנים` / `מבחוץ`; `ליד`, `עם`; `סמוך ל` |
| *ištarna 1* IKU; *šāriya-*; *ḫandant-*, *ḫandai-* of place; *ḫandaittari* of a person | `ברווח של איקו אחד`; `שורה`; `בקו אחד (עם)`; `נוכח` |
| *peran arḫa pai-* / EGIR-*an arḫa pai-* / *awan arḫa pai-* | `עבר לפני` / `עבר מאחורי` / `חלף על פני` |
| *ar-*; *tiya-*; *iya-*, *pai-*; *iyannai-*; *ḫuwai-*, *pittai-* | `עמד`; `נעמד`; `הלך`; `צעד`; `רץ` |
| *ḫink-* mid.; *ḫink-* act.; *UŠKĒN* | `הרכין ראש`; `מסר` (the king, from one chief to the other); `השתחווה` |
| *karp-* / *peššiya-* + *zakki-* | `הרים` / `השליך` + `מנעול` |
| GU.ZA; *ḫuluganni-*; GIGIR; UMBIN; ŠUKUR (GAR.RA); GIDRU; *kalmuš*; *IŠTUḪḪU* | `כיסא`; `עֲגָלָה`; `מרכבה`; `גלגל`; `חנית (מצופה)`; `שרביט`; `קַלְמוּשׁ`; `שוט` |

**Counts of fixed strings:** `ברווח של איקו אחד` 5 (16.1, 23–26; 21.7 has no *ištarna*); `בקו אחד` 8; `מחזיק (מקום) מבחוץ` 4 and `מבפנים` 1; `הם מחזיקים שרביטים` 4; `(ו)מחזיקים חניתות` 7; `הולכים איתם` 3.
**Unknown, transliterated:** *galāma-* 12.5, *mukar* 17.4, 23.2, *parduganni-* 22.2, *kāpur* 40.4, *ḫaggazuwašši-* 52.1. **Not translated:** *akkurriya-* 40.5. **On TLHdig's gloss or our guess alone, marked in the line:** *kalti-* 6.4, *innarā* 9.1, *widuli-* 20.3, *takšulān* 27.1, *tatrant-* 28.2, *šurzi-* 40.3, *iškidaḫḫ-* 41.5, *duddu-* 3.9, *waggaššizzi* 3.5, *ḫilammili* 24–26, *karšuwaš* 40.2, 47.7.
**Subjects added in ( ) or fixed by a note:** 13.4 (the guards?), 18.2 (the king is held), 22.3 (the treasurer gives), 31.6 (someone brings), 35.4, 38.2 (the staff-holders), 39.2 (the king, before whom the petitioner passes), 43.1, 47.6 (the king).
**Cruxes:** 1.6 *tameššanzi*; 2.4 *šarā arta*; 3.5–3.14 (the reed; the broken end); 9.1; 10.5 *ḫandāizzi*; 11.3 *parā piyeškezzi* (give / send); 13.1; 27; 30.3 and the like (*ḫarzi* "holds": his place, or the petitioner); 30.6 *parā karpanzi*; 31.4–31.6 (where the sentence ends); 34.3–34.4; 36.5, 39.4 *ḫulaliya-*; 37.3–38.4 (who is in line with whom); 40.2–40.5; 44.9; 45.1–45.2; 50.1.
**Echo gates that changed a word:** 28.2 (`נגחן` is reserved for Exod 21), 44.6 (`שרים` → `מזמרים`), 4.3 (`מזבח` → `כַּן`).

## Parallels index (PG)

| Line | Tag | Bible | Note |
|---|---|---|---|
| 2.7 | [equivalent] | מלכים א יד:כח | `יִשָּׂאוּם הָרָצִים וֶהֱשִׁיבוּם אֶל תָּא הָרָצִים` (מלכים א יד:כח) – גם שם לשומרי המלך יש מקום קבוע לכלי הנשק, ומחזירים אותם אליו. |
| 4.1 | [equivalent] | שמות יח:כא | `וְשַׂמְתָּ עֲלֵהֶם שָׂרֵי אֲלָפִים שָׂרֵי מֵאוֹת שָׂרֵי חֲמִשִּׁים וְשָׂרֵי עֲשָׂרֹת` (שמות יח:כא) – גם כאן יש ממונה על עשרה, ובהמשך (11.4) ממונים על אלף. |
| 10.2 | [equivalent] | דברים כה:ט | `וְחָלְצָה נַעֲלוֹ מֵעַל רַגְלוֹ` (דברים כה:ט) – גם שם אדם אחר מסיר את נעלו של מי שלא עשה את חובתו. |
| 16.4 | [equivalent] | שמואל ב טו:א | `וַחֲמִשִּׁים אִישׁ רָצִים לְפָנָיו` (שמואל ב טו:א) – גם שם אנשים רצים לפני מי שנוסע במרכבה. |
| 21.7 | [equivalent] | מלכים ב יא:ח | `וְהִקַּפְתֶּם עַל הַמֶּלֶךְ סָבִיב אִישׁ וְכֵלָיו בְּיָדוֹ` (מלכים ב יא:ח) – גם שם ניתנת לשומרי המלך הוראה איפה לעמוד ומה להחזיק. שם הם סביבו, וכאן לפניו ומאחוריו. |
| 29.11 | [equivalent] | שמואל ב טו:ב | `כָּל הָאִישׁ אֲשֶׁר יִהְיֶה לּוֹ רִיב לָבוֹא אֶל הַמֶּלֶךְ לַמִּשְׁפָּט` (שמואל ב טו:ב) – גם שם אנשים באים אל המלך עצמו להישפט. כאן כתוב מי מביא אותם, באיזה צד ובאיזה סדר. |
| 34.2 | [divergence] | יחזקאל מו:ט | `לֹא יָשׁוּב דֶּרֶךְ הַשַּׁעַר אֲשֶׁר בָּא בוֹ` (יחזקאל מו:ט) – שתי הוראות על תנועה מסודרת בחצר, והן הפוכות: שם אין חוזרים בדרך שבאו בה, וכאן חוזרים דווקא בה. |
| 43.5 | [equivalent] | בראשית מא:מג | `וַיִּקְרְאוּ לְפָנָיו אַבְרֵךְ` (בראשית מא:מג) – גם שם קוראים לפני המרכבה קריאה קבועה של מילה אחת, שפירושה אינו נאמר. |
