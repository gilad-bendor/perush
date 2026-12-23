# Project 7: Dumuzid and Ĝeštin-ana (ETCSL 1.4.1.1)

The translators' and reviewers' brief: `../../reports/round-12/run-2--translator-brief.md`.

## Scope
The whole composition: **73 entries**, all readable. The *galla* come to Unug for Inana, she gives them Dumuzid, he prays to Utu, his sister will not give him up, and they take him in the sheepfold: the same story as the end of Inana's Descent (project 2) and Dumuzid's Dream (project 6), told a third way.

## Base text
- ETCSL 1.4.1.1 (`../../sources/ETCSL/1.4.1.1--Dumuzid-and-Geshtin-ana/`, CC BY-NC-SA 3.0; TEI from the OTA bulk corpus). ETCSL's own lemmas stand in the TEI.
- **No ORACC** (unreachable from the cloud on 2026-12-23): no morphology; every verbal chain is our own analysis ("ניתוח שלנו").
- Rank 3: ETCSL's English (`translation.md`), read only after our own reading.

## Tools
`python3 -I -B ../../tools/sux_companions.py data|tr|rel|src|heb|lexmap …` (reading); `python3 -I ../netherworld_tools.py verify DGA [--strict]`, `build DGA`.

## Line numbering
ETCSL's composite numbers. One file, `annotated.rtl.md`.

## Decisions
### Repeated strings
| Sumerian | Lines | Hebrew |
|---|---|---|
| *gal₅-la₂ tur (…) gal₅-la₂ gu-la-ra gu₃ mu-na-de₂-e(-ne)* | 1; 48, 65 | `שֵׁד־גַּלָּה קטן …, אל שֵׁד־גַּלָּה גדול פונה:`; `שֵׁדֵי־גַּלָּה קטנים אל שֵׁד־גַּלָּה גדול פונים:` (the verb is plural) |
| *ĝa₂-nam-ma-an-ze₂-en X-še₃ ga-…-re₇-…-en* | 2, 66 (55) | `בואו! אל X נלכה!` (= DD 140, 216) |
| *kur-še₃ ed₃-de₃* | 4–10; 25, 26 | `– לרדת אל הארץ!`; `(עמדה) לרדת אל הארץ` |
| *šu … kur₂, ulutim₂ … bal* (request / granting) | 29 / 34 | `את ידי תְּשַׁנֶּה, את תוארי תהפוך` / `את ידיו שִׁנָּה וְשִׁנָּה, את תוארו הפך והפך` |
| *muš-saĝ-kal-gin₇ … mu-ni-in-bal-bal* | 31 = 35 | `כנחש־הַסַּגְכַּל, אשר את מרעה הרכס חצה וחצה –` |
| *a šeš-ĝu₁₀ ĝuruš X nu-tuku* | 42–46 | `הוֹי אחי, בחור ש… אין לו` |
| *inim-bi nu-mu-na-ab-be₂* | 59–63 | `את הדבר ההוא אינה אומרת להם` |

### Rulings
1. **Who speaks:** 1–2 the little *galla* to the big one; 3 the narrator; 4–11 the *galla* to Inana (*-zu*, *za-e*); 12–13 the narrator; 14–15 and 19 the *galla* among themselves ("we"). 48–55: the little ones (plural verb) to the big one and the whole band: they say "they have no …" (49, 52), "you" (51) and "we" (54–55), one speech.
2. 3, 47, 64, 67: the ergative stands on the one who is seized; the plural verb decides that the *galla* act.
3. 7 *nam-ba-* + marû prohibitive; 8 *u₃-* a polite command with *-ta-* "from"; 9 *la-ba-* a plain negation.
4. 13 *ni₂-te-na* = "in place of herself" (*-ani-a*, as *saĝ-ĝa₂-na* IN 289), not "in her fear" (recorded in the note).
5. 24 *ba-an-tuku-a* has a third-person *-n-*: "who was married"; not "whom I married".
6. 28 *nam-ba-lul-de₃*: no second-person ending, so `אל יהי שקר`.
7. 41 *ḫe₂-* + marû: affirmative, `אכן אומרת`.
8. 60–63: the torturer is singular (*-n-*), as the addressee of 59 (*-na-*); Hebrew impersonal plural.
9. 73 *me* read as Emesal *me-e* "I" (starred).

### What this version keeps, changes and leaves out (its main finding)
| | Inana's Descent (IN) | Dumuzid's Dream (DD) | here |
|---|---|---|---|
| Where the *galla* come from | out of the netherworld with her (290–305) | sent to the king (110) | they come to Unug for Inana and order her down (2–11) |
| The stripping | seven gates | – | four orders beforehand: robe, crown, face, feet (7–10) |
| Why Dumuzid | he does not mourn; the eye of death (349–358) | – | no reason: "in place of herself" (13) |
| The prayer to Utu | gifts, kinship; snake's hands | gifts, kisses; gazelle's hands, three times | friendship and a legal plea: a substitute for one who had to go down (23–28); "change my form", the snake a simile (29–35) |
| The sister | shares the year (407) | reads the dream, refuses the river and the field | laments him alive (42–46), is tortured and does not tell (59–63), offers to carry the evil (73) |
| Friend | – | takes the bribe and tells | "he has no friend" (45); the *galla* do not even go there (54) |
| Demons | know no plant, no water; eat, drink, love nothing (297–305) | the same list (111–118) | in their own mouth: no family, no kindness, no good or evil (49–52); detectives (53–55) |
| Bribe; dream; fly; half-years; doxology | the river and the field to Enki's envoys (273–274); fly; half-years; praise | bribe; dream | none of them |
| The end | half a year each | the *galla* fulfil the dream; "Dumuzid is dead" | the fold; the death is not told; the sister like a bird in the city |

## Proposals
- `תמורה` *ki-ĝar(-ra)* "substitute" · `התיר` *du₈* (feet, sandals) / `שחרר` *bur₂* (a person) · `כנחש־הַסַּגְכַּל` *muš-saĝ-kal* · `מרעה הרכס` *šag₄-tum₂ ḫur-saĝ-ĝa₂* · `הלב נשא` *šag₄-ge … de₆* (also IBL 90–94) · `הוֹי אחי` *a šeš-ĝu₁₀* · `ימיו מלאו` *ud … si* · `בחור המרירות` *ĝuruš aĝ₂-gig* · `גמול` *šu ĝar* · `גיסו` *mussa* (IN keeps `בעל־אחותך`) · `ניפח` *kar₂* · `סד־צוואר` *ĝiš-gu₂* · `ידיד` *dub₃-us₂-sa* (= *dub₃-sa*).

## Key findings
- **The ancient mind.** The demons define themselves: no mother, no wife, no child, no good or evil, standing at a man's side "like a reed fence" since heaven left earth (49–52). The hunted man is described in the same words by his sister, "no wife, no child" (44).
- They catch him by reasoning, not by betrayal: a man without a house does not survive alone, so he is with his sister (53–55).
- The sister's scratching in mourning (39) is answered by the demons' scratching of her body (61), the same verb *ḫur*; her silence has a refrain of its own.
- The substitute argues in court: she had to go down, I was given for her; judge, let there be no falsehood (24–28). Nothing in the poem answers the argument, only the tears are "taken" (33).
- **The Bible.** *a šeš-ĝu₁₀* is the mourning cry `הוֹי אָחִי` itself (Jer 22:18; 1 Kgs 13:30); "fill one's days" (Isa 65:20); `אֲסוֹבְבָה בָעִיר` (Song 3:2) said of a sister; the queen told to go down and take off her finery (Isa 47:1).

## Progress
- 2026-12-23: 73/73 drafted, read three times, verified; header and `translation--intro.rtl.md` written (translator T2). ETCSL's English was opened after the draft of each section; it changed one line (13).
- 2026-12-23: base secured, skeleton generated, tools and brief ready (the coordinator, Round 12 run 2).

## Review
Reviewer R2 (independent), 2026-12-23. **Pass 0 was blind for all 73 lines**: read from `DGA--source.txt` and saved before any annotated file, this file, the translation or ETCSL's English was opened (the shared word list in §5 of the translators' brief had been seen).

**Changed `>` lines per pass:** pass 1 (fidelity) 7; pass 2 (consistency) 0; pass 3 (the Hebrew) 3; 10 different lines of 73.

Notable changes:
- 13: `במקום עצמה` starred: *ni₂-te-na* can also be "in her fear" (the note has both).
- 39: `שרטה` → `שרטה ושרטה`: reduplicated, as 61.
- 42: `לא מלאו` → `לא [מלאו]`: the stem *si* is restored.
- 43, 49, 58: three "and"s that are not in the lines removed.
- 62: `עור במקום ישבנה שלה` → `את עורה שלה, במקום ישבנה`: *ni₂-te* belongs to the skin.
- 29: `כשאת ידי` (reads "when you (f.)") → `את ידי כשתְּשַׁנֶּה`; 7 `גבירותך` ("your ladies") → `גְּבִירוּתֵךְ`; 9 `בחן` → `בְּחֵן`.
- Notes: the *galla* do not find him "through his sister" (49), she does not tell; *ka silim* is known elsewhere in the folder (8: Ninurta's Exploits 151).

**Against Inana's Descent and Dumuzid's Dream:** 1, 2, 22, 30, 32, 33, 51, 65 and 66 agree wherever the Sumerian does.

Open points: 5; 8 *ka silim-ma*; 10 (the verb's prefix is lost); 36 *zi-ni ur₅-da i₃-šub-ba*; 50; 60–62 (*ni₂-te* "her own" or "body"; the torturer is singular); 71 *ki-sig₉-ga*; 73 *me ga-an-te*.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated file(s); merged by Bible verse into `../parallels-index.md`. Do not edit the table by hand.

### Parallels index (DGA)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4 | ĝa₂-nu {d}inana kaskal-zu-še₃ ni-ba ĝen-na kur-še₃ ed₃-de₃ | "בואי, אִינַנָּה! אל דרכך – מעצמך – לכי – לרדת אל הארץ! | `רְדִי וּשְׁבִי עַל עָפָר בְּתוּלַת בַּת בָּבֶל` (ישעיהו מז:א) | equivalent | גם שם מצווים על גבירה לרדת ולהסיר את מה שעליה (7–8); מוטיב משותף. |
| 8 | men kug me-te ka silim-ma saĝ-zu-a um-ta-ĝa₂-ar kur-še₃ ed₃-de₃ | את הכתר הטהור, עֲדִי *פִּי־הַשָּׁלוֹם* – מעל ראשך הסירי – לרדת אל הארץ! | `כִּי יָרַד מַרְאֲשׁוֹתֵיכֶם עֲטֶרֶת תִּפְאַרְתְּכֶם` (ירמיהו יג:יח) | equivalent | דברים אל המלך והגבירה. |
| 22 | ĝuruš-e {d}utu-ra an-še₃ šu-ni ba-an-ši-zig₃(!) | הבחור – אל אוּתוּ, אל השמים – את ידיו הרים: | `וַיִּפְרֹשׂ כַּפָּיו הַשָּׁמָיִם` (מלכים א ח:כב) | equivalent | ידיים אל השמים בתפילה. |
| 30 | šu gal₅-la₂-ĝu₁₀-ne ga-ba-e-da-an-ze-er nam-mu-ḫa-a-za-aš | מידי שֵׁדֵי־גַּלָּה שלי אשתמטה – אל יחזיקו בי! | `נַפְשֵׁנוּ כְּצִפּוֹר נִמְלְטָה מִפַּח יוֹקְשִׁים` (תהלים קכד:ז) | equivalent | ראו 36; מוטיב משותף. |
| 42 | a šeš-ĝu₁₀ a šeš-ĝu₁₀ ĝuruš ud-bi nu-um-[si] | "הוֹי אחי, הוֹי אחי, בחור שימיו לא [מלאו]! | `הוֹי אָחִי` (ירמיהו כב:יח); `וַיִּסְפְּדוּ עָלָיו הוֹי אָחִי` (מלכים א יג:ל) | equivalent | אותה קריאת הספד עצמה. |
| 42 | a šeš-ĝu₁₀ a šeš-ĝu₁₀ ĝuruš ud-bi nu-um-[si] | "הוֹי אחי, הוֹי אחי, בחור שימיו לא [מלאו]! | `וְזָקֵן אֲשֶׁר לֹא יְמַלֵּא אֶת יָמָיו` (ישעיהו סה:כ) | equivalent | אותו ביטוי, "למלא ימים", על מי שמת לפני זמנו. |
| 52 | šu ĝar sag₉-ga nu-tuku-me-eš sag₉-ga ḫul nu-zu-me-eš | גמול נאה אין להם; נאה ורע אינם יודעים. | `אֲשֶׁר לֹא יָדְעוּ הַיּוֹם טוֹב וָרָע` (דברים א:לט) | divergence | שם ילדים, שעוד לא ידעו; כאן מי שלא ידעו לעולם. בשומרית *sag₉* "נאה", לא *dug₃* "טוב". |
| 72 | nin₉-e na-aĝ₂ šeš-na-še₃ iri-a mušen-gin₇ im-ma-an-niĝin₂-niĝin₂ | האחות, בשל אחיה, בעיר כציפור סבבה וסבבה: | `אָקוּמָה נָּא וַאֲסוֹבְבָה בָעִיר` (שיר השירים ג:ב) | divergence | אותן מלים, "סבבה בעיר"; שם אוהבת מחפשת את אהובה, כאן אחות את אחיה. |
