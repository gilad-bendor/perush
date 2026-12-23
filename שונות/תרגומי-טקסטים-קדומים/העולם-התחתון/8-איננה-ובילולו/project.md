# Project 8: Inana and Bilulu, an *ulila* to Inana (ETCSL 1.4.4)

The translators' and reviewers' brief: `../../reports/round-12/run-2--translator-brief.md`.

## Scope
**126 of 137 entries.** Inana mourns Dumuzid, killed at the sheepfold, and turns the old woman Bilulu and her son Ĝirĝire into the waterskin and the spirits of the desert.
**Left out by the measured rule** (`../../tools/sux_companions.py damage`): 8–26 (11 surviving lines, none readable). ETCSL also counts about 40 lines lost in gaps (7, 9–11, 18–22, 46–64, 66, 125–135).

## Base text
- ETCSL 1.4.4 (`../../sources/ETCSL/1.4.4--Inana-and-Bilulu/`, CC BY-NC-SA 3.0; TEI from the OTA bulk corpus). ETCSL's own lemmas stand in the TEI.
- **No ORACC** (unreachable from the cloud on 2026-12-23): no morphology; every verbal chain is our own analysis ("ניתוח שלנו").
- Rank 3: ETCSL's English (`translation.md`), read only after our own reading.
- Not available: Jacobsen and Kramer 1953 (JNES 12), © and not owned.

## Tools
`python3 -I -B ../../tools/sux_companions.py data|tr|rel|src|heb|lexmap …` (reading); `python3 -I ../netherworld_tools.py verify IBL [--strict]`, `build IBL`.

## Line numbering
ETCSL's composite numbers. One file, `annotated.rtl.md`.

## Decisions
### Repeated strings
| Sumerian | Lines | Hebrew |
|---|---|---|
| *i-lu za-ra i-lu za-ra i-lu du₅-mu-ri-ib-dug₄* | (1), 155, 166, 167 | `נהי לך, נהי לך, נהי – לך אומַר!` |
| *X i-lu za-ra i-lu du₅-mu-ri-ib-dug₄* | 156–161, 168–173 | `X – נהי לך, ⟨נהי – לך אומַר⟩!` |
| *X mu-un-da-sa₂-sa₂* | 1–5 | `עם X משתווה` |
| *ne-nam ib₂-da-sa₂(-e)* | 162, 163, 174 (176) | `כך השתוותה` / `כך משתווה` (`השתוותה עִמּוֹ`) |
| *mu-lu nu₂ … en-nu-uĝ₃-ba me-gub* | 76–80 | `השוכב – על המשמרת ההיא עמדת!` |
| *šir₃ … u₃-tud šir₃ … dim₂-e* | 74, 75 | `שיר יולדת, שיר מעצבת` |
| *saĝ-a ra* | 68–70 | `ראשו נמחץ` |
| *šag₄-ga-ni (…) de₆* | 90–94 | `לבה (…) נשא` |
| *dumu na gu₅-li na šir₃-ru edin-lil₂-la₂* | 88, 97, 104, 115 | `לא בן הוא, לא רֵעַ הוא, שִׁירוּ של ערבת־המשב` |
| the doom and its fulfilment | 101–110 = 112–121 | the same words; *ḫe₂-* future → past (*-me*, *-ĝen*) or participle (marû): `תהיי / הייתה`, `יהיו / היו`, `יתהלך / התהלך`, `ימנה / מונה`, `יאמרו / אומרים`, `יימצא / נמצא`, `תשמח / משמחת` |
| *ama-ni {d}dur₇-tur-ra-am₃ i₃-ḫul₂-le* | 141, 142 | `אמו, דּוּרְטוּר היא – תשמח` |
| places: *edin*, *e₂ a-ra-li*, *du₆-šuba*, *bad₃-tibira*, *ki nam-sipad* | 1–5, 158–161, 169–173 | `ערבה`, `בית אֲרַלִּי`, `דוּ־שׁוּבָּה`, `בד־טיבירה`, `מקום הרועוּת` |

### Rulings
1. *sa₂* with *-da-* is "be equal with" in both places (as CA 227 *a-nir ḫe₂-em-da-sa₂*), not "reach" in 1–5; so the first and the last verb of the poem are one.
2. *du₅-mu-ri-ib-dug₄*: Emesal *ga-* + *ḫamṭu* + *-ri-* "to you": a cohortative, first person ("I" stands in 156).
3. *me-gub* (76–80) = *mu-e-gub*, second person.
4. *ma-ra-bu₇* (39–40) has *-ra-* "to you": the moon shines for the mother, not "for me" (ETCSL). *sun₅* there = "humble", as 36, not "lordly".
5. *da-[X]-dib* (37–38) and *ga-da-[X]-dib* (39–40): cohortatives of *dib* "to pass" (starred).
6. 71–73 are a messenger's report to Inana ("my king's sheep"); 76–80 are the song.
7. 100 *ba-ug₅-ge-en*: *ba-* without an agent + *-en*: "you have been put to death"; ETCSL "I have killed you".
8. 106 "the lad who walks in the desert" is Dumuzid, the receiver of the water (`(לו)`): the *lad* of 29 and 122, and the only antecedent of "his vanishing" and "his heart".
9. 88 *na* = *nu* "is not".
10. 143–148: one string of epithets for Ĝeštin-ana.
11. *udug* and *lamma* as a pair = `רוּחַ־הַמָּגֵן`, `אֵלַת־הַמָּגֵן` (NG 87); GEN's `רוֹבֵץ` is another *udug*.

## Proposals
- `השתווה עם` *-da- sa₂* · `נהי לך` *i-lu za-ra* · `ערבת־המשב` *edin-lil₂* · `נאד` *ummud* · `מים צוננים` *a sed* · `גמול השיב` *šu ĝar gi₄* · `לידו נמסר` *šu-a … si* · `אל עצמו נמלך` *ni₂-bi-a ad gi₄* · `מקום ההולדת` *ki-ulutim₂* (as LER C11) · `חוגלה` (starred) *buru₅-ḫabrud* · `דוּ־שׁוּבָּה` · `אוּלִילָה` *u₃-lil₂-la₂* · `על המשמרת עמד` *en-nu-uĝ₃ gub* · `היעלמו` *saḫ₆* · `חיפזון` *ul₄-ul₄*.

## Key findings
- **The ancient mind.** Vengeance here is not only killing: the killer is made into something useful, the skin of cold water of the desert, and her son and Širru into the spirits beside whom water and flour are offered. The doomed keep the dead man fed; the old woman "gladdens his heart" (110, 121).
- The dead man is fetched back by an offering: "in the place where he vanished … he is found" (109, 120).
- Inana is the opposite of the Inana of the Descent: there she hands Dumuzid over in anger (IN 354–358; DGA 13 "in place of herself"), here she weeps until she is tired, gives birth to a song and avenges. "Thus she became equal to him."
- "To make the bed good", the language of love, is said of a grave (94, 164).
- The old woman: in Dumuzid's Dream Belili gives him water and flour (207–209); here Bilulu, whose name the scribe once wrote as Belili (67, ETCSL's note), becomes herself the waterskin.
- Širru, "no child, no friend", belongs to the same kind as the *galla* (DGA 49).
- **The Bible.** `עַל מִשְׁמַרְתִּי אֶעֱמֹדָה` (Hab 2:1) for *en-nu-uĝ₃ … gub*; to obliterate the name (Ps 83:5); Širru, who walks in the desert in the dead shepherd's service, beside the shepherd's killer condemned to roam (Gen 4:12): a divergence.

## Progress
- 2026-12-23: 126/126 drafted, read three times, verified; header and `translation--intro.rtl.md` written (translator T2). ETCSL's English was opened after the draft; it changed 45 and 106 = 117 (re-read from the Sumerian). Its first paragraph (1–5) was seen a moment before that section was saved; the reading differs from it.
- 2026-12-23: base secured, skeleton generated, tools and brief ready (the coordinator, Round 12 run 2).

## Review
Reviewer R2 (independent), 2026-12-23. **Pass 0 was blind for 65–124 and 137–177**: read from `IBL--source.txt` and saved before any annotated file, this file, the translation or ETCSL's English was opened (the shared word list in §5 of the translators' brief had been seen). 1–45 and 136 were read beside the Hebrew.

**Changed `>` lines per pass:** pass 1 (fidelity) 12; pass 2 (consistency) 2; pass 3 (the Hebrew) 10; 24 different lines of 126.

Notable changes:
- 39–40: `לך זורח` → `לך זרח`: *ḫamṭu*.
- 73 `שב ושב` → `שב`, 154 `השיבה והשיבה` → `משיבה`: *gi₄-gi₄* is the marû stem, not a doubling.
- 95: `אל בִּילוּלוּ` → `(אל) בִּילוּלוּ`: no case is written.
- 100: `ואת שמך` → `את שמך`.
- 102 = 113: `והיא, שניהם` → `יחד עִמָּהּ`: *e-ne-bi-da* is "together with her"; "both" was added.
- 106 = 117: `כשמים (לו) ינסכו` (reads "like the sky") → `מים (לו) כשינסכו וינסכו, קמח כשיצברו ויצברו`, as Dumuzid's Dream 207–208.
- 162, 174: a restored verb bracketed.
- 138, 168: `מקום העיצוב` → `מקום ההולדת`, as the Lament for Eridug C11 and Grain and Sheep 26.
- 109, 120 `היעלמו` ("did they vanish?") → `הֵיעָלְמוֹ`; 110, 141, 142 `תשמח` → `תְּשַׂמַּח`; 35, 41 `אמה` → `אִמָּהּ`.
- Notes: Širru is not said to be a killer (105, Gen 4:12).

**The doom and its fulfilment** (101–110, 111–121): word for word the same, and only mood and tense differ.

Open points: 1–5 *sa₂* ("equal" or "reach"); 33–34; 37–40 *dib*, *sun₅* (ETCSL "lordly"); 79–80 *DI*; 100 *ba-ug₅-ge-en* (passive, or "I have killed you"); 105 *ŠID*; 106 (who pours); 137–140 (the bird, *nam il₂*).

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated file(s); merged by Bible verse into `../parallels-index.md`. Do not edit the table by hand.

### Parallels index (IBL)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 27 | [{d}dumu]-⸢zid⸣ ka kug igi sag₉-sag₉ i-si-iš-bi mu-un-kuš₂-u₃ | דּוּמוּזִי, הפה הטהור, נאה־העין – ביללה ההיא יגעה היא; | `יָגַעְתִּי בְּאַנְחָתִי` (תהלים ו:ז) | equivalent |  |
| 76 | [mu]-⸢lu⸣ nu₂ su₈-ba mu-lu nu₂ en-nu-uĝ₃-ba me-gub | "השוכב, הרועה, השוכב – על המשמרת ההיא עמדת! | `עַל מִשְׁמַרְתִּי אֶעֱמֹדָה` (חבקוק ב:א) | equivalent | אותו צירוף, "עמד על משמרת". |
| 100 | ĝen-na ba-ug₅-ge-en na-nam-ma-am₃ mu-zu ga-ba-da-ḫa-lam-e | "לכי! הומתְּ – כך אכן הוא; את שמך עִמָּךְ אכחיד! | `לְכוּ וְנַכְחִידֵם מִגּוֹי וְלֹא-יִזָּכֵר שֵׁם-יִשְׂרָאֵל עוֹד` (תהלים פג:ה) | equivalent | להכחיד ולמחות את השם. |
| 101 | {kuš}ummud a sed niĝ₂ edin-na ḫe₂-me-en | נאד של מים צוננים, דבר הערבה, תהיי! | `הָיִיתִי כְּנֹאד בְּקִיטוֹר` (תהלים קיט:פג) | divergence | שם דימוי של סובל; כאן הפיכה של ממש. |
| 105 | edin-na ḫa-mu-ni-ib₂-du zid₂ ḫu-mu-ni-ib₂-ŠID-e | בערבה יתהלך, קמח *ימנה*! | `נָע וָנָד תִּהְיֶה בָאָרֶץ` (בראשית ד:יב) | divergence | שם הרוצח של רועה נידון לנוד; כאן שִׁירוּ, שלא נאמר עליו שהרג, הולך בערבה ומשרת את המת. |
| 139 | tum₁₂{mušen}-gin₇ ab-lal₃-ba ni₂-bi-a ad-e-eš ba-ni-ib₂-gi₄ | כיונה, בארובתה, אל עצמה נמלכה; | `וִהְיוּ כְיוֹנָה תְּקַנֵּן בְּעֶבְרֵי פִי פָחַת` (ירמיהו מח:כח) | equivalent | היונה בנקיק; מוטיב משותף. |
| 165 | [šu] ⸢ĝar⸣ gi₄-a ga-ša-an-an-na-ra? ⸢šu⸣-[a ba]-⸢na⸣-an-si | גמול להשיב, לאִינַנָּה? – לְיָדָהּ נמסר. | `כִּי אֵל גְּמֻלוֹת יְהוָה שַׁלֵּם יְשַׁלֵּם` (ירמיהו נא:נו) | equivalent |  |
