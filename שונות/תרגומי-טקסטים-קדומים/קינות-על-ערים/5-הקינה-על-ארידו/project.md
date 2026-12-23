# Project 5: the Lament for Eridug (ETCSL 2.2.6)

The translators' and reviewers' brief: `../../reports/round-12/run-2--translator-brief.md`.

## Scope
The Nibru version (segments A, B, C) and the version from Urim (UET 6 142; labels `U.A1`…, `U.B1`…): **180 of 191 entries**.
**Left out by the measured rule** (`../../tools/sux_companions.py damage`; the rule stands in its docstring): A75–A80 and C54–C58 (11 lines). ETCSL also counts lost lines: A1–4, A38, and unknown numbers after A99, B15 and U.A14.

## Base text
- ETCSL 2.2.6 (`../../sources/ETCSL/2.2.6--Lament-for-Eridug/`, CC BY-NC-SA 3.0; TEI from the OTA bulk corpus). ETCSL's own lemmas stand in the TEI.
- **No ORACC** (unreachable from the cloud on 2026-12-23): no morphology; every verbal chain is our own analysis ("ניתוח שלנו").
- Rank 3: ETCSL's English (`translation.md`), read only after our own reading.
- Not available: Green 1978 (*The Eridu Lament*, JCS 30), © and not owned.

## Tools
`python3 -I -B ../../tools/sux_companions.py data|tr|rel|src|heb|lexmap …` (reading); `python3 -I ../lament_tools.py verify LER [--strict]`, `build LER`.

## Line numbering
ETCSL's segment letter + number (`A5`); the Urim version with the prefix `U.` (`U.A1`). One file, `annotated.rtl.md`.

## Decisions
### Repeated strings
| Sumerian | Lines | Hebrew |
|---|---|---|
| *tug₂-gin₇ ba-e-dul gada-gin₇ ba-e-bur₂* | A5, A6 | `כבגד כיסתה, כפשתן פרשה` (LU 203) |
| *ud ḫuš-e šeg₁₁ mi-ni-ib-gi₄-gi₄* | A7, A8 | `הסערה הנוראה שואגת ושואגת` |
| *niĝ₂-me-ĝar u₁₈-lu-gin₇ ba-e-dul* | A9, A10 | `דממה, כרוח הדרום, כיסתה` |
| *iri-ni iri kur₂-gin₇ bar-ta ba-ra-gub / ba-da-gub* | A11, A12; B6 | `מחוץ לעירו, כעיר נכריה, עמד` |
| *er₂ gig mu-un-še₈-še₈* | A11–A13 | `דמעות מרות הוא בוכה` |
| *ud zalag-ga e₃-a ud ba-da-ku₁₀-ku₁₀* | A22, A23 | `אשר יום מאיר בה יצא – היום חשך וחשך` |
| *zag ḫe₂-bi₂-in-tag* | C5, C7, C10, C13, C16, C19, C22, C24 | `הצידה אכן דחף / דחפה` |
| *šu li-bi₂-in-dag* (C13 *-tag*) | C7, C19, C24 | `(אך) את ידו / ידה לא הסיט(ה)` (C13 `ידה בו לא נגעה`) |
| *kiĝ₂-sig unu₂ gal-ni mu-ni ḫe₂-pad₃-de₃* | C8, C14, C20, C25; negated C33 | `בסעודת הערב, באולמו / באולמה הגדול, שמו / שמה אכן נזכר.` (gender by the god); C33 `שמו אינו נזכר.` |
| *a-ba-a (igi) mu-ni-in-du₈* | C26, C30, C31 | `מי (בעין) שזף?` |
| *ur₅ nam-ba-ug₇-e šag₄ nam-ba-sag₃-ge* | C37, C38 | `הכָּבֵד אַל ימות, הלב אַל יוכה!` (as the Death of Gilgameš) |
| *iri-zu / e₂-zu(-še₃) muštug₂-zu(-še₃)* | C39–C43 | `אל עירך / ביתך אוזנך!` |
| *X-a ḫu-mu-ra-ab-be₂* | C45–C48 | `"…!" – יאמר / תאמר לך!` (as INC 261) |
| *a-e ba-da-ri* | U.A1, U.A3 | `המים ממנה *הורחקו*` |

### Rulings
1. ***ḫe₂-* in C4–C25 is affirmative** (`אכן`). C4–C24 have *ḫe₂-* + ḫamṭu with the agent *-n-* before the base: deeds done. C8's *ḫe₂-pad₃-de₃* is marû, and by the default rule would be a wish; but its negative twin C33 is the plain indicative *li-bi₂-in-pad₃-de₃* (not *na-*), so it states a fact: the other gods are still named at dinner, Enki is not. In C45–C51 *ḫu- / ḫe₂- / ḫa-* + marû is a wish.
2. *ba-ra-* = "out of" (A11, A14, A15, A19, A47, A52); no negation in this text.
3. The storm is the subject of A30–A47 (feminine).
4. *tuš-a*, *nu₂-a*, *ten-na-ab* in C45–C48 are quoted imperatives, spoken by the furniture and the house.
5. B9: the blades "eat" (*teš₂-bi … gu₇*, the corpus's `יחד אוכל`); ETCSL "clashed together".
6. C11 *ki-ulutim₂* = `מקום ההולדת` (Grain and Sheep 26).
7. C39 *ki-ur₃* is said of Enki's own place, not Nibru's.

## Proposals
- `נזכר שם` *mu pad₃* at a meal · `אוזנך אל` *ĝeštug₂-zu X-še₃* without a verb · `מקום־הקורבן` *ki-šu-tag* · `צום` *šag₄-ka-tab* · `פגיון וסכין` *ĝiri₂ ba-da-ra* (as IDA 74) · `שאג` *šeg₁₁ gi₄* · `דממה` *niĝ₂-me-ĝar* · `זיקורת` *u₆-nir*, `אֵ־אוּנִיר` *e₂-u₆-nir* · `ערמת עפר` *saḫar-tu₁₁* · `מעולה` *sig₅* · `אִירִי־סַגְרִיג`, `אֲרוּרוּ`, `סִירְסִיר`.

## Key findings
- **The ancient mind.** A god's presence in his city is his name said at the evening meal: Enlil, Aruru, Nanna and Inana pushed their own cities aside, but "did not let go", and their names are still said in the hall; Enki's is not (C5–C33).
- The storm makes no distinction: "there is no good in it, no evil in it; it knows no good, it knows no evil" (A20).
- A god in exile: outside his city "as (outside) a strange city"; "to live in a strange city is bitter" (C40) is said to him, not to the people.
- His own chair, bed and house call him home: "Sit!", "Lie down!", "Rest!" (C45–C48).
- Defilement is being looked at: the crowd sees the dark chamber (C12), the Elamites the kettle no one may look at (A86–87).
- **The Bible.** `טוֹב וָרָע` not known (Deut 1:39: children) / a storm; `רָאֲתָה גוֹיִם בָּאוּ מִקְדָּשָׁהּ` (Lam 1:10); `אִבַּד וְשִׁבַּר בְּרִיחֶיהָ` (Lam 2:9); Ps 137:4 on foreign soil: there the people, here the god.

## Progress
- 2026-12-23: **LER** whole (180 entries) drafted, read three times, verified (translator T1); header and `translation--intro.rtl.md` written. C28–C59 and U: ETCSL's English was printed by mistake before those lines were on disk (after their reading was decided).
- 2026-12-23: base secured, skeleton generated, tools and brief ready (the coordinator, Round 12 run 2).

## Review
Reviewer R1 (independent), 2026-12-23. **Pass 0 was blind** for C2–C53 and U.A1–U.B8 (and C59): read from `LER--source.txt` and saved before any annotated file, this file, the translation or ETCSL's English was opened. Segments A and B were read beside the Hebrew.

**Changed `>` lines per pass:** pass 1 (fidelity) 9; pass 2 (consistency) 4; pass 3 (the Hebrew) 11; 24 different lines of 180. Four footnotes added (A16, B11, C7, C35); two section headings (B1–B4, B5–B15), whose lines stood under "A81–A99".

Notable changes:
- A5: `סערה אשר נאמרה יחד` → `סערה רועשת`: *ud te-eš dug₄* as in the Temple Hymns 97.
- C4: `*במעבר הרגל*` → `*בשטף*`: *ĝiri₃-bal* "flood", as in Gilgameš, Enkidu and the Netherworld U58.3.
- C17: `הארץ ההיא אכן כלתה` → `את הארץ ההיא אכן כילה`: *ḫe₂-en-til* has the agent *-n-*, Nanna.
- C44: `רחקו ורחקו` → `ארכו וארכו`: *sud* as in the Lament for Nibru 199; the other reading is in the note.
- C26: the bracket on `בן־זוגי` removed (one sign restored in a clear word).
- C2: `לימים רחוקים` → `למרחוק`: "days" is not in the line.
- C48: `השופעת` → `הגואה`: *dirig*; `שפע` is *ḫe₂-ĝal₂*.
- A16, A17: `טהורים, טהורים`, `הגדולים, הגדולים` → once: a plural reduplication, as everywhere else in the folder.
- A72: `נגוע` ("infected") → `מעוטר`. U.A3: `מדירה הרציף *נעקר*` → `את דִּירָהּ הרציף *הבריח*`: no "from", and *kar* is not *bur₁₂*.
- A11 `מלכה` ("queen") → `מַלְכָּהּ`; A49 `הרסה` → `הֶרְסָהּ`; A46 `נגרו` → `נִגְרוֹ`; A39–40 `שינתה` → `שִׁנְּתָה`; B8 `חזה` → `חָזָהּ`.
- The intro said the storm "is not a punishment and not an enemy" and that Damgalnuna scratches her face; the lines say neither.

**Affirmative and optative:** confirmed. C4–C24 *ḫe₂-* + ḫamṭu are deeds; C8 = C14 = C20 = C25 (marû) rest only on the contrast with C33; C45–C51 are wishes.

**Echoes of ETCSL** in the lines whose English was seen before drafting: U.A1 = U.A3 (*a-e ba-da-ri*, "the waters have receded") and U.A4 ("hurled down in front of them") lean on it; they are starred, and the notes now say so. None found in C28–C59.

Open points: A21; A24 and A43 (*ba-an-*: passive or the storm's deed); A52 (*guz*, who crushes); C13 (*tag* for *dag*); C18 (no *-n-*: active or passive); C23 (who flees or carries off); C36 (*i-si-iš … la₂*).

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated file(s); merged by Bible verse into `../parallels-index.md`. Do not edit the table by hand.

### Parallels index (LER)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| A20 | ud sig₅ ḫul nu-ĝal₂-la sag₉-ga nu-zu ḫul nu-zu-e | סערה אשר אין בה מעולה, אין בה רע, אשר נאה אינה יודעת, רע אינה יודעת; | `וּבְנֵיכֶם אֲשֶׁר לֹא יָדְעוּ הַיּוֹם טוֹב וָרָע` (דברים א:לט) | divergence | אותו ביטוי: שם ילדים תמימים, וכאן כוח שאין לו הבחנה. |
| A33 | [abul-la-bi {ĝiš}]⸢si⸣-ĝar bi₂-in-kud {ĝiš}ig-bi ud-de₃ im-ma-gub | [בשער העיר שלה את] הבריח גדעה, בדלתה הסערה עמדה. | `אִבַּד וְשִׁבַּר בְּרִיחֶיהָ` (איכה ב:ט) | equivalent | שם אדוני הוא שובר הבריחים, וכאן הסערה. |
| A87 | ⸢šimaški⸣{ki} elam{ki} lu₂ ḫa-⸢lam⸣-[ma igi i-ni]-in-bar | שִׁימַשְׁכִּי ועֵילָם, המאבדים, [בו בעין] הביטו. | `כִּי רָאֲתָה גוֹיִם בָּאוּ מִקְדָּשָׁהּ` (איכה א:י) | equivalent | המבט הזר לתוך המקום האסור הוא עצמו החילול; כך גם בקללת אכד 129. |
| C40 | iri kur₂-ra tuš-a gig-ga-am₃ iri-zu-še₃ muštug₂-zu-še₃ | לשבת בעיר נכריה – מר הוא – אל עירך אוזנך! | `אֵיךְ נָשִׁיר אֶת שִׁיר יְהוָה עַל אַדְמַת נֵכָר` (תהלים קלז:ד) | equivalent | הישיבה במקום נכרי; אבל שם יושבים שם האנשים, וכאן האל. |
