# Round 10 harmonization – batch A (Egyptian), 2026-12-22

Batch agent A, by the lead's delegation (`../round-9/harmonization-brief.md`, `finalization-plan.md` §1–§2). Items: every split
of `run-3.md` "Cross-corpus splits left for the lead" and the notation questions. Corpus touched: `חכמה-ובריאה-במצרים/` only.
Surveyed by TLA lemma id over the corpus's base data (which lines carry the lemma, with which Hebrew). Egyptian is
non-Semitic, so synonyms may share a Hebrew; one lemma in one sense takes one Hebrew. Counts are `>` lines.
The binding log is `renderings.md` §15.6.8; superseded rows there and in the `project.md` files are annotated, not rewritten.

## A. Changes

| # | Source word | Hebrew (binding) | Survey before | Lines changed | Reason |
|---|---|---|---|---|---|
| 1 | mꜣꜣ "see" (tla66270) | `חזה` (passive `נחזה`) | `חזה` in AM, MK, HC, SS, NU, BD, CH, MR, UN, PE (≈ 185 of 249 lines); `ראה` in the others | 63: WE 1,16, 3,20, 4,16, 5,5, 5,6, 6,21, 8,11, 9,17, 10,5; SI B18, B52, B59, B108, B117, B158, B188, B225, B278; MR E82; PH 10,11, 11,6, 14,9, 16,1, 17,2, 17,5, 18,3, 18,5; AH 1,6, 1,8, 2,7; KH 4,2, 4,4, 4,6, 4,7, 10,8; NH 13,7, 13,8; AN 18.8; NF 11, 25, 71; KP R6; UN5 239.2; UN6 249.10; BA AmL1, 59, 71, 79, 103, 141; IP 1,5, 4,5, 4,9, 5,13, 8,1, 8,11, 9,8, 12,6, 12,7, 12,11, 13,4, 13,14; LR1 15.11 | majority and earliest; `ראה` is ptr's (and the particle m=k's), `הביט` nw's and dgi̯'s |
| 2 | ḥmw "steering oar" (tla105300, and in the rudder names tla550391–550394) | `משוט־ההגה` (indefinite `משוט־הגה`) | `משוט` 12 lines + 6 lines of names; `משוט־ההגה` PE 6, PH 1 | 18: AM 1.10, 5.1, 15.6, 20.4, 20.5; SI B13; NU4 122-1.3; NU5 148.8, 148.9, 148.18, 64L.3; NU6 141.25–28; NU8 64K.3, 99B.7, 99B.25 | plain `משוט` is wsr's, the rowing oar (WE, NF, LR1), another tool; here the collision, not the majority, decides |
| 3 | ḥḏi̯ "destroy" (tla112660) | `חרב` / `החריב` | NF, IP `חרב`; PE `נהרס` / `הורס` | 3: PE B1.197, B1.201, B1.274 | one sense; NF 30 has the same phrase ḥḏi̯ bw-nfr with `חרב` |
| 4 | ḥḏ / ḥt "harm" (tla112400) | `נזק` in the letters' prayer | LR3 `נזק` 3, LR2 `חבלה` 1 | 1: LR2 16.9 | the same formula |
| 5 | wšd "address" (tla50700) | `פנה אל` | SS, WE, PH, PE `פנה`; PE `נשאל` 2 | 2: PE B1.216, B1.220 | one sense inside one text |
| 6 | jy.t "the coming (evil)" (tla21340) | `פורענות` | PE throughout; PH `(הרעה) הבאה` 2, MR `הרעה (הבאה)`, `[רעה]?` | 4: MR E30, E33; PH 15,6, 17,9 | majority; `רעה` is ḏw.t's |
| 7 | smꜣy.t "band" (tla134600) | `חבורה` | NU `חבורת סת` 6; PE `פלוגה` | 1: PE B1.191 | `פלוגה` is skw's |
| 8 | mꜣjr, the person (tla67170) | `המדוכא` | PE, MR E52; KP, IP `מסכן`; NU9 `הַדַּךְ` | 3: KP V4; IP 8,10; NU9 126.4 | majority |
| 9 | mꜣjr, the state (tla67180) | `מסכנות` | KP R14, BA 2, IP 2; PE `דכאות` | 1: PE B1.280 | majority |
| 10 | qd.t "kite" (tla162490) | `קֶדֶט`, pl. `קדטים` | AM 2 (binding, `renderings.md` §4.3); LR `קדת` | 2: LR1 2.v2; LR2 36.v9 | the recorded word |
| 11 | šdi̯ "rescue" | `חילץ` | AM, LR, PE; `הציל` 2 | 2: PH 13,2; LR3 54.v10 | `הציל` is nḥm's |
| 12 | sḫr "fell, cast down" (tla142780) | `הפיל` | `הפיל` in all other texts; `הכריע` 3 | 3: HC 33; WE 8,25; NU4 86.13 | one sense, majority |
| 13 | mr.t "serfs" (tla72040) | `נתינים` | NU4, CH `נתינים`; SI `צמיתים`; IP `משועבדים` | 2: SI B155; IP 9,5 | `צמית` is ḏ.t's (PE, IP 6,7–6,8) |
| 14 | notation: a written word that is not understood | `…?` | LR3 `[…]?`, as if lost | 5: LR3 40.6, 43.1, 44.10, 47.13, 58.7 | guidelines §6.8; the other corpora have `…?` (34 lines) |

**Total: 110 `>` lines** in 25 annotated files (27 with the two whose notes alone changed, NU3 and NU10). Also adjusted: the word analyses, notes and footnotes that quote a changed
word, the NU9 intro. No gate or test of `egypt_tools.py` was changed: none blocked a right word.

## B. Kept, with reasons

| Source word | Kept | Reason |
|---|---|---|
| **Notation:** lost stem + surviving suffix (`[…]ו`; IP 10 lines, also MR, AD, AN, BA, PH) | as is | the older practice decides: outside this corpus the attached form is on ≈ 110 lines, the word (`[…] שלו`) on ≈ 42 (counted by pattern, so approximate). LR's `[…] שלו` also stays |
| **Notation:** wholly restored one-letter word (`[ו]`, `[ל]`, `[ב]`; LR and others) | as is | the older corpora do the same (≈ 70 lines outside this corpus) |
| LR1 14.v2 `[…]? […]?`; LR1 4.v16, LR3 50.8, 59.v5 | as is | there the signs are lost or restored in the base |
| ḥḏi̯ "harm" | `הזיק` (AM, MR, MK, BD, CH, PE B1.14, 169); WE 6,4 `הפריעה` | a sense split recorded in `renderings.md` (after Round 7); only "destroy" was split |
| ḥḏ "harm" | AM `היזק`, AN / LR `נזק`; KP, IP `חורבן` "ruin" | one root, two forms; the second sense is the TLA's context |
| AH 2,6 jy.t | `לא באה הבאה` | the source's pun jwi̯ … jy.t, recorded in the entry |
| NU6 78.36 mꜣjr | `העלוב` | an epithet of the enemy, not the oppressed man |
| smꜣy.t MR E93, IP 2,1, 7,7 | `כנופיה` | robber gangs |
| AH 2,5 sꜣk.yw | `גדוד?` | a different word, uncertain |
| mr.t IP 4,13 / "street" | `האורגים` / `רחוב` | the TLA's "Weber" / another lemma (tla72740) |
| wšd "greet" (AM, SI), AN 16.3 `מכבדים` | `ברך` / `מכבדים` | another sense; the TLA has "begrüßt/geschätzt" |
| ṯꜣi̯ / nḥm `נטל`; nḥi̯ / wḫꜣ `בקש`; pḥ / spr `הגיע` | shared | synonyms; nḥm "save" `הציל`, pḥ "overtake" `השיג`, "attack" `תקף`, spr "petition" `עתר` by sense |
| ḥwi̯, wꜣi̯, sḏr | by sense | strike / flood / dash / tread; be far / be about to; lie / sleep / spend the night |
| šdi̯, other senses | `הוציא`, `משך`, `חפר`, `קרא`, `גידל`; LR3 41.7 `ייטלו` | take out, pull, dig, read, raise; 41.7 is the TLA's "(über)nehmen" |
| ꜣtj LR `חסר` / jꜣd AN 18.17, AM `אומלל` | split | lacking a thing / a person's state |

## Verification

| Command | Before | After |
|---|---|---|
| `egypt_tools.py verify --strict` (all keys) | 2 problems (UN7 271.6 `סולם`, UN8 284.1 `נשך`), only because Allen's JSON was missing; after `allen-convert` 0 problems, 0 repeated-line differences | 0 problems, 0 repeated-line differences; the shared lines (MK 7, WE 27, MR 9) identical |
| `egypt_tools.py selftest` | 59 lines, 0 failures | 59 lines, 0 failures |
| `build_parallels_index.py` | not run before the changes (2,409 rows by `run-3.md`) | 2,409 rows |
| `tools/check_bible_quotes.py`, the 85 changed `.md` files | not run | 0 problems |

## For the lead

1. The layout modules' source checksums of the rebuilt `translation.rtl.md` files are now stale (a layout session's work).
2. `allen-transcription.json` (git-ignored) was missing on this machine again; a fresh clone shows the 2 false problems until
   `egypt_tools.py allen-convert` is run.
3. Judgement calls worth a look: item 2 goes against the count; item 13 rests on few lines (2 against 1 and 1);
   `חזה` now also stands in plain narrative (WE, KH, IP), where `ראה` reads more simply.
4. The note under the dossier's WC (`מיתוסים-אוגריתיים/3-תיק-היום-החמישי/`) that retells WE 3,17–3,20 says `לראות` in free
   prose; its quoted words did not change. Not touched.
