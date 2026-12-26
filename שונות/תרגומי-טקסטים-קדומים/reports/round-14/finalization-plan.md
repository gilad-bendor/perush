# Round 14 – the lead's finalization: plan (2026-12-26)

The general brief is `reports/round-9/harmonization-brief.md` with §2 below. A batch agent never runs git; the lead commits each batch by path. In range A one batch at a time, after the last run; in range B up to three at once (the corpora are disjoint).
**Two jobs per batch:** (a) **the reader** of the lines that nobody independent has read since their last change (by label in each report, "Lines nobody read …"); (b) the splits. Read the full text of each item in the run's report.

## 1. The batches
**Batch E – Egyptian** (`run-1.md`). Corpus: `חכמה-ובריאה-במצרים/`.
- Reader: last reader 2's 57 running lines and 36 table rows (`33-פפירוס-אברס/review-last-reading-2.md`), last reader 1's 34 lines; 369.2, 198.2, 422.2, 855.88; the head, the twelve intros and the key findings against the lines. A table row is corrected in the table, never in a line.
- Splits, the lead's rulings: *kꜣ.w* `פגי־שקמה` in the Shipwrecked Sailor 49 and the love song too; *mt* `גיד` in Unas 232.1 if the line bears it; the tree *jmꜣ* `עץ־אִיאָם` in the Book of the Dead of Nu 151.2; *sšm* in "according to this procedure" `ההנהגה`: read BR4 26,6, BR6 and Ipuwer together and decide.
  *mꜣꜣ* the noun, *tꜣwr*, *bꜣq*: as they are.

**Batch R – ritual and exorcism** (`run-5.md`). Corpora: `כשפים-ולחשים/`, `הימנונות-ותפילות-אכדיים/`.
- Reader: the last reader's 51 lines, his 48 footnotes, the nine vocalized lines of project 2, the introductions, the key findings of the index. First the lines whose words or order changed (BM2.9 2.16 2.38 2.51 9.10 14.7; AK.27 201 213 424 447 468).
- Splits: *lānu* `קומה` in Maqlû too, if its lines bear it; *asurrû*: one word for the corpus (survey; the foot of a wall is where eBL's English puts it, `ביב` is a drain); *purussû* / *parāsu*: survey Maqlû, the creation corpus and the hymns; decide by the majority, or keep by corpus with the reason. The seven others: keep.

**Batch H – the Hittite oaths and instructions** (`run-3.md`). Corpus: `חוקים-ובריתות/` (its Hittite projects 8–14).
- Reader: the 168 lines and 49 footnotes; **MI (45 lines) whole, read blind**: from the source alone, on disk, before our Hebrew is opened; the four additions in `( )` (BG 15.5, 19.1, 27.1; MI 8.1); introductions, headings, key findings.
- Splits: *zammurai-* (look at IN 11.7, 18.19 beside MI 6.2: the lead leans to one word if both lines bear it). The others: keep, as proposed.

**Batch S – the Sumerian myths** (`run-4.md`, when it is done): its list of unread lines and its splits.

## 2. Changes to the Round 9 brief
- The model of the format is `harmonization--2026-12-25.md`; write `reports/round-14/harmonization-batch-<X>.md`; the renderings line opens "2026-12-26 harmonization (after Round 14): …".
- Scratch: `/tmp/claude-0/s/857225288348/scratchpad/batch-<X>/`. Run your corpora's verifiers once **before** the first edit (`tools/verify_all.sh <regex>`). Known failures: Etana, Erra I, Maqlû, `hymn` SK1.2 (eBL changed; never re-base).
- The sources are restored on this VM (not CAB, ORACC's site, zora, web.archive.org, the ETCSL bulk zip).
- **The reader's method:** the source of the line first (with the lemmas), then the `>` line in its context: is it right, and is each word heard as the right word? A line that stands is counted; a changed one goes into a table (before, after, why).
- Never edit a renderings file while its verifier runs. A sentence of an introduction or a key finding says no more than the lines.

## 3. After the batches
Every verifier and selftest; `check_bible_quotes.py` over the folder; the stubs; `harmonization--2026-12-26.md`; guidelines §5.2 / §6.7, STATUS, history, tools.md, `final.md`; `branches.py finish --into-main`; the watchdog deleted; the Round 15 session (ZH8 waits for the user's approval there).
