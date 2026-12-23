# Project 4: the two elegies of Lu-diĝira (ETCSL 5.5.2, 5.5.3)

The translators' and reviewers' brief: `../../reports/round-12/run-2--translator-brief.md`.

## Scope
Two poems on one Old Babylonian tablet (Pushkin Museum) in the mouth of Lu-diĝira, whose message to his mother is in `../3-מכתבים/`:
- **NAN**, on the death of his father Nannaya: **102 of 112 entries**; left out by the measured rule (`../../tools/sux_companions.py damage`): 42–46 and 58–62;
- **NAW**, on the death of his wife Nawirtum: all **66 entries**.

## Base text
- ETCSL 5.5.2 / 5.5.3 (`../../sources/ETCSL/5.5.2--Elegy-on-the-death-of-Nannaya/`, `…/5.5.3--Elegy-on-the-death-of-Nawirtum/`, CC BY-NC-SA 3.0; TEI from the OTA bulk corpus). ETCSL's own lemmas stand in the TEI.
- **No ORACC** (unreachable from the cloud on 2026-12-23): no morphology; every verbal chain is our own analysis ("ניתוח שלנו").
- Rank 3: ETCSL's English (`translation.md`), read only after our own reading.
- Not available: Kramer 1960 (*Two Elegies on a Pushkin Museum Tablet*), © and not owned.

## Tools
`python3 -I -B ../../tools/sux_companions.py data|tr|rel|src|heb|lexmap …` (reading); `python3 -I ../kol_tools.py verify ELE [--strict]`, `build ELE`.

## Line numbering
ETCSL's numbers, each poem its own. Files: `annotated-NAN.rtl.md`, `annotated-NAW.rtl.md`.

## Decisions
### Repeated strings
| Sumerian | Lines | Hebrew |
|---|---|---|
| *X tur₅-ra gaba ba-ri* | NAN 3–9 | `X – החולי פגש` (3 `את האב …`) |
| *ab-ba ki-lul-la ba-an-ug₅* | NAN 15, 21 | `במקום־הרצח הומת` |
| *ma-ra-da-šub* | NAN 19, 34 | `לך נפל / נפלה` |
| *šag₄-zu ḫe₂-ḫuĝ-ĝe₂₆*, *ur₅-zu ḫe₂-sag₉* | NAN 63–64 = 87 | `לבך ינוח`, `כבדך נאה יהיה` |
| *nam-tag-ga e₂-…*, *šul-a-lum … du₈* | NAN 101–102, NAW 58 | `עוון הבית / ביתך`, `עונש … יפטור / ייפטר` |
| *dam-zu ḫe₂-til₃* | NAN 109, NAW 59 | `אשתך תחיה` / `בעלך יחיה` |
| *sud-aĝ₂ kal-la* | NAN 4, NAW 53 | `*נוגה* יקר` |
| *šilam bar-šu-ĝal₂ gakkul-gin₇* | NAW 5, 6 | `הפרה המניקה, בעלת־הנכסים – כגיגית־תסיסה` |
| *… re* | NAW 21, 23–25, 27, 33, 64, 66 | `… – ההיא!` |
| *iri-na nibru-a iri?* | NAW 40 = 42 | `בעירו, בניפור, העיר?` |
| *X me-am₃ ga-mu-ri-in-pad₃* | NAW 48–56 | `X – היכן? אמצאך נא!` |

### Rulings
1. NAN 2 *ba-ra-an-bad*: ablative ("went far away"), not a negation: 16 goes "to a distant road, to his son".
2. NAN 15, 21, 77: *ki-lul-la* = `מקום־הרצח` (the folder's Hebrew) and *ug₅* = `הומת`; the illness of 3–14 stands beside it, and the poem does not reconcile the two.
3. NAN 19, 34, 24, 41: *-ra-* "to you": the narrator addresses the dead man before the son speaks.
4. NAN 23: *nitalam-a-ni* is "her spouse": "your wife – her husband is indeed a thing of former days".
5. NAN 53 *i-im-sig₇-sig₇* = *šex-šex* "weep" (as NAW 16, DD 152), against the lemma "to be green".
6. NAN 66 *kar* = "escape", against the lemma "quay".
7. *kur* in both = `הארץ`, the netherworld (as the netherworld corpus), with a footnote; NAW 62 "or the mountain".
8. NAN 90: *{d}nanna-a* without the person's sign is the moon god; his name is written as the father's.
9. NAW 48–56 *pad₃* = "find" after *me-am₃* "where?"; "call" (as 57) in a footnote.
10. NAW 20–27: *re* "that one", closing relative clauses about the dead woman; ETCSL "because".
11. Words left unread stay `…`; only a sense in doubt is starred.

## Proposals
- `פגש` *gaba ri* · `מקום־הרצח` *ki-lul-la* · `המית / הומת` *ug₅* · `טעם` *dim₂-ma*, `שינה את טעמו` *dim₂-ma kur₂* · `תדהמה` *al-lib* · `תושייה` *sa₂-ĝar* · `עונש` *šul-a-lum* (the canon's `פגיעה` is *šul-a-lum ak*) · `צינור־הנסך` *a-pap* · `מקום־השתייה` *ki-naĝ* · `שבט` *im-ri-a* · `לנצח` *du-ri₂-še₃* · `ערפל` *muru₉* · `אשפה` *mar-uru₅* · `גיגית־תסיסה` *gakkul* · `עין רעה` *igi ḫul* · `מינקת` *emeda* · `סופת־אבק` *dal-ḫa-mun* · `הגָּגִיָּה` *ga-gi₄-a* · `שיר־זמרוּת` *šir₃ nam-nar*.

## Key findings
- **The ancient mind.** Illness is a person who "meets" the father face to face; seven lines of praise each break on the same three words. His piety is in the list and does not protect him.
- The dead go before judges: at night the sun "gives birth" to the dark place as day, and judges there; the moon, on the day it vanishes, decrees; Gilgameš and Etana, who sought life and heaven, are now the helpers of the newly dead.
- The guilt of the house has a count, and the prayer is that it be broken (NAN 102).
- The dead still drink: the libation pipe (111), the name spoken together with the feeding (92).
- "Death is a good thing of the god" (68), in the middle of a lament; the rest of the line is lost.
- The son of "one who knows tablets" *writes* his lament (20). His wife's body is "like a golden statue" (NAW 15); so had he described his living mother (5.5.1, 28–30).
- The husband's nine-fold "where? let me find you!" ends with her dancing (48–56).
- **The Bible.** `וַיְשַׁנּוֹ אֶת טַעְמוֹ` (1 Sam 21:14) = *dim₂-ma-ni in-kur₂*; deliverance "from the hand of death" (Ps 89:49); `אִם-עֲוֹנוֹת תִּשְׁמָר-יָהּ` (Ps 130:3) beside the counted guilt of NAN 102; `רַב` (2 Sam 24:16) = *muš₃-am₃*; `אַחֲרִית` for *eĝer* (Num 23:10); `בִּקַּשְׁתִּיו וְלֹא מְצָאתִיו` (Song 3:2).

## Gate bugs (the plain word is written)
- NAN 6 `קומה` "stature" (*alan sud*) is stopped by the imperative gate `קום…`: license by `alan`.
- NAW 51, 55 `הנשק?` "the weapon" (*ĝiš-dim₃*) is stopped by the kiss gate: license by `ĝiš-?dim₃` (and `tukul`).

## Progress
- 2026-12-23: NAN 102/102 and NAW 66/66 drafted, read three times, verified; headers and one `translation--intro.rtl.md` for both (translator T2). ETCSL's English was opened after the draft of each poem; it changed NAN 23 (re-parsed from the Sumerian).
- 2026-12-23: base secured, skeleton generated, tools and brief ready (the coordinator, Round 12 run 2).

## Review
Reviewer R2 (independent), 2026-12-23. **Pass 0 was blind for NAW 1–66 and NAN 63–112**: read from the source files and saved before any annotated file, this file, the translation or ETCSL's English was opened (the shared word list in §5 of the translators' brief had been seen). NAN 1–57 was read beside the Hebrew.

**Changed `>` lines per pass:** NAN: pass 1 (fidelity) 11, pass 2 (consistency) 5, pass 3 (the Hebrew) 8; 22 different lines of 102. NAW: 12, 4, 4; 19 different lines of 66.

Notable changes:
- NAN 13 starred: nothing in the line says who eats whom (ETCSL: he "was consumed with wailing for his children").
- NAN 16: `בדרך רחוקה` → `אל דרך רחוקה` (*-še₃*). NAN 51: `לפניו` → `עִמּוֹ` (*-da-*). NAN 34: `מושבה` → `מושבם` (a plural stem).
- NAN 25: `כבת־אומנה` → `כילד־אומנה`: the Sumerian has no gender.
- NAN 92: `*המקום ההוא*` → `*מקום* …`: *TAR* is not understood. NAN 103: a `[…]` that the source lacks removed, `*נכונה*` starred.
- NAN 41: `קורעת וקורעת` → `מפלחת ומפלחת`: *si-il*, as MH.
- NAW 18: `אומרי השיר` → `השיר, הראש … …`: "sayers" was a guess at a broken word.
- NAW 20: `[אומרים]`; NAW 29: `ממלא` → `מילא` (*ḫamṭu*); NAW 28 `*יורדת*` starred.
- NAW 53: the lost `…־שלי` restored; NAW 30, 31, 65: *-bi* rendered once, and not dropped.
- NAW 29, 62: *ud zalag* `היום המאיר` / `יום מאיר`, as the laments, INC 49 and MH 70.
- Read as another word: NAN 27, NAW 46 `כפרה` ("atonement") → `כְּפָרָה`; NAN 25 `שינתה` ("her sleep") → `שִׁנְּתָה`; NAW 63 `עמך` ("your people") → `עִמָּךְ`; NAW 22 `אָבְדָה`; NAN 89 `אחרי שאת`.
- Notes: "forgiveness is breaking the tablet" (NAN 102), "in both texts no one escapes" (NAN 66) and Gilgameš and Etana as "judges" (intro) are not in the lines.

Open points: NAN 11, 17 (ETCSL the opposite), 24, 53, 69, 91–95, 103, 110; NAW 8, 13, 21, 25 (whose *nin-diĝir*: hers or Ninurta's), 26, 28, 30, 43, 48–56 (*pad₃* "find" or "call").

(The parallels: `../parallels-index.md`, generated from the **הקבלה** bullets.)
