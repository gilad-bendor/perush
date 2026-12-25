# Round 13 finalization, batch J: the Jain text (2026-12-25)

Corpus: `כתבי-הפראקריט/`. Nothing was written in `הבודהיזם-הקדום/`.

## A. The reading
**127 lines read, 14 changed (113 stand).** Order: the Prakrit of all the listed lines first, with two or three lines of context and no Hebrew; then our lines and bullets; Jacobi and Schubring 1926 last. The glossary transcription is not on this machine: Schubring's glossary was read in the raw OCR of the scan, which is poor. Sheth's OCR helped little.

| Line | Before | After | Why |
|---|---|---|---|
| 1.2.4b, 1.3.6b, 1.4.5g, 1.5.5g, 1.6.4k, 1.7.3g, 2.6.1a | `הדבר הזה שיש ליטול (עליו)` | `… (על עצמו)` | `עליו` is also "on it". The sense is confirmed: Schubring 1926 "zu dem, was man annehmen soll" (now in the note of 1.2.4b) |
| 2.1.5a, 2.4.2a, 5.2.2b | `את הסבל ואת הנועם לכל אחד ואחד` | `… של כל אחד ואחד` | *patteya-sāya*: the pleasure that is each one's own; "knew … to each one" cannot be parsed |
| 5.3.4a | `בנועם לכל אחד ואחד` | `בנועם של כל אחד ואחד` | the same compound |
| 2.2.3a | `ניטל המקל` | `הוא נוטל מקל` | `ניטל` is heard "was taken away", the opposite; and "when he thinks" in the next line had only the stick to refer to. The note gives the literal passive |
| 3.3.2a | `אי־תאווה בצורות, בגדולות או בקטנות` | `אי־תאווה לצורות, לגדולות או לקטנות` | `בצורות` is also "droughts" and "fortified" |
| 9.3.12b | `שגופו מושלך, היה מסור` | `מי שהשליך את גופו היה מסור` | after "they threw him from his seat" the attackers seemed to have thrown the body; it is he who has given it up (as 9.3.7a) |

**The two choices of the report**
- `va` in 2.1.2g and copies: *eva* **stands**. The pair "or … or" is already complete (*jehiṃ vā … so vā*), and Schubring 1926 has "diese [seine] Angehörigen"; his note finds the *vā* of the next clause out of place.
- `(עליו)`: the sense stands, the word is now `(על עצמו)`.

**The nine footnotes:** seven stand. 2.5.2d: "forbidden to the monk" is not in the source named, now `הנזיר נמנע ממנו`, as the line says. 9.4.11b: `לבן מעמד` → `לבן מעמד נמוך`.
**The three headings** (2.5, 2.6, 4.3) stand.
**The introduction:** two sentences changed. No line says that deeds are "gathered" or shaken off "like dust"; and *dhamma* has one more Hebrew, `מנהגי הכפר`. The dates (Jacobi, Valabhi, the manuscript) agree with the sources.
**Three parallels notes:** 6.1.6c (`אינו פונה אליהם` → `אינו בא לחסות שם`), 6.2.3a and 8.7.1g (the old `נשא ב־`; in 8.7.1g also "the only thing **in the list**").

**The key findings in `parallels-index.md`:** seven places said more than the lines.
- Man and plant: the text says only "this" and "this".
- The deed "sticks, is gathered … like a body": it *is* a "body of deeds".
- Fire and thieves do not "share out" the hoard, and "for another's sake" is said of the cruel deeds.
- "He does not turn to them": the line says that he does not come there for shelter.
- Qoh 3:19 is [equivalent], not [divergence].
- Lev 21:18 is not "nearly the same list": three blemishes agree.
- Two parallels were dropped in review, not one (Num 19:17 was missing).

## B. The splits
| Word | Decision | Lines | Reason |
|---|---|---|---|
| *bandhaṇa* | **changed** to the Dhammapada's `מוֹסֵרוֹת` | 4.4.2f | the same image, bonds that are cut; no other word had it |
| *bandha*, *baddha* | kept: `כבלים`, `כבול` | 2.6.5m, 5.2.5b, 4.4.3d | another lemma; 2.6.5i–n turns on the pair |
| *pavvaiya* | **changed** to `יצא מן הבית` | 9.1.1b | the same act; no other word had it |
| *santi* | kept: `שלווה` | 1.7.1f, 2.4.4a, 6.5.3a | `שקט` is *uvasama*, beside it in the list of 6.5.3a |
| *vinnāṇa* | kept: `הבנה` | 4.2.1e | understanding that men reach; there, what leaves the body. `הכרה` is *sannā* here |
| *savvaso* | kept: `מכול וכול` | 8 lines | `צד` is *disā* and `מכל עבר` is *savvao* here; the Dhammapada itself has three renderings |

The rows are in `renderings.md` §3, the line of this pass in §10.7. The rows above the line in the run's report stand, by the lead's ruling.
**In all 16 `>` lines changed:** 14 of the reading, 2 of the splits.

## C. The index
25 `הקבלה` bullets, 25 rows, 0 rows without a verse; 13 [equivalent], 12 [divergence]. The builder needs no change.

## Verification
- Before the first edit: `prakrit_tools.py verify all --strict` 0 problems.
- After the last: `tools/verify_all.sh 'prakrit|pali'`: `prakrit`, `pali` 0 problems, both selftests OK. `prakrit_tools.py refrains`: no deviant copy. `check_bible_quotes.py` on the corpus's files: 0. The Hebrew quoted from Dhammapada 103, 129, 160, 184 and 421 agrees with that corpus.
- `translation.rtl.md` and the indexes were rebuilt by the tools.

## For the lead
1. **`run-6.md`, "Key findings", has the same overstatements** (not my file): man and plant "nine times"; the deed "shaken off like a body"; Lev 21:18 "nearly the same list". Correct them before they go into `final.md` or STATUS.
2. **One motif, two tags:** Lev 19:18 is [equivalent] at Dhammapada 129b and [divergence] here at 3.3.1b, for nearly the same words ("he should not kill nor cause to kill"). Each note gives its reason; I left both.
3. ***lābha***: `רווח` in the Dhammapada, `הושג!` here (2.5.3l). It was not in the run's table; I kept it and recorded it in §10.7.
4. **Not read:** the 1,427 entries outside the list, except as context.
