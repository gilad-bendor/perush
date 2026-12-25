# Round 13, run 6 (PR1): the Ācārāṅga, Book I, whole

2026-12-25. The folder's first Prakrit and first Jain text, in a new corpus: `כתבי-הפראקריט/`, project `1-אצאראנגה-ספר-א/`.

## Done
**All eight surviving lectures (keys A1–A6, A8, A9): 1,554 entries, drafted, reviewed and built**, with an introduction, 33 footnotes, 25 Bible parallels and a print stub. Of the seventh lecture only the title is left; the clean text says so in its place.

- **Base:** Schubring's critical edition (1910) in GRETIL's e-text. The e-text had lost letters (every `ṭṭ`, many `ṇ`, the ends of three verses): about 190 words are repaired from the scan, after a comparison of all 44 text pages. 221 entries are refrains that the edition only points back to, spelled out by script.
- **The line** is a verse line of the edition or a clause of its prose; the numbers are Schubring's, which are Jacobi's too (his lectures 7 and 8 are our 8 and 9).
- **Tool:** `prakrit_tools.py`, for one text; Hāla (PR3) must generalize it. **Aids:** Schubring's own glossary, transcribed from the page images (1,568 entries, not proofread), and Sheth's Prakrit dictionary.
- **New sources:** Schubring 1910 and 1926, Jacobi 1884, Pischel 1900, Sheth 1928, GRETIL's file: all git-ignored, with recipes and manifest items.

## Verification
- `prakrit_tools.py verify all --strict`: 0 problems, 1,554 of 1,554; `refrains`: no deviant copy of the 22 fixed strings; `selftest`: OK. `check_bible_quotes.py` on the corpus and the guidelines: 0.
- **Four independent reviewers read every entry blind**, each writing its own reading to disk before opening our Hebrew; then one reader took the clean Hebrew alone.

| Reader | Entries | Changed | For the Prakrit | Consistency | For the Hebrew |
|---|---|---|---|---|---|
| R1 | A1–A2, 511 | 49 (10 %) | 18 | 0 | 31 |
| R2 | A3–A4, 232 | 60 (26 %) | 22 | 3 | 35 |
| R3 | A5–A6, 367 | 64 (17 %) | 23 | 2 | 39 |
| R4 | A8–A9, 444 | 96 (22 %) | 45 | 3 | 48 |
| L, the Hebrew alone | all 1,554 | 120 (8 %) | | | 120 |

- About 370 entries differ from the merged drafts (counted by script before the last seven changes).
- **Not run to the end:** `verify_all.sh` for the other corpora. This run changed none of their files. A sample here gave `pali` and `dossier` 0; `vedic` stopped on a source file that is not on this machine.

## Key findings
**The ancient mind**
1. **The book opens with what people do not know** (1.1): from which side they came, whether they have a self that comes again. Whoever learns it says of the one who wanders through all the sides: "he is I".
2. **Earth, water, fire, plants and wind are among the living** (lecture 1); whatever is used against them is a "weapon". Nine times two things stand side by side, "this too is born … this too withers when it is cut" (1.5.6): the text says only "this" and "this"; by the place of the lines they are man and plant.
3. **The ground for not killing is likeness.** The opponents are asked: "is pain pleasant to you, or not?" (4.2.6); and "you are indeed he of whom you think: he is to be killed" (5.5.4), nearly in the words of the Chāndogya's *tat tvam asi*.
4. **A deed is a stuff**: it is a "body of deeds" that a man can shake off (2.6.3).
5. **Where words turn back** (5.6.3–4): not long, not short, not black, not woman, not man; "for the wordless there is no word".
6. **The price is told too:** the parents weep, "do not leave us!" (6.1.5–6); pupils turn back and speak harshly to their teacher (6.4).
7. **Dying is told in small plain acts** (8.6–8.8): he eats less, asks for grass, spreads it where nothing lives, lies down; "he should not long for life, nor ask for death" (8.8.4).
8. **The wanderer of lecture 9**, on whom people set dogs, walks slowly past hungry crows and a dog, so as not to cut off their living (9.4.10–12).

**The Bible** (shared motifs only; 13 equivalents, 12 divergences)
1. Prov 16:32 // 5.3.2: the war within. Ps 34:14 // 5.4.5: the guarded tongue.
2. Ps 39:7 // 2.3.5: a man hoards, others take. Ps 146:3 // 2.1.2: no man rescues a man.
3. Qoh 12:3 // 2.1.2: old age as the senses failing.
4. Job 14:7 // 1.5.6, a divergence: Job's felled tree sprouts again; here man and plant both wither.
5. Lev 19:18 // 3.3.1 and Exod 20:12 // 4.1.1, divergences: here the ban on killing covers all that lives.
6. Lev 21:18 // 2.3.2, a divergence: a list of blemishes like it (three agree), there a bar from the altar, here what a careless man may be born into.
7. **Dropped in review:** Num 19:17 (`מים חיים`), which only our Hebrew had made, and Isa 50:6 (the torn hair), which stood on two uncertain words.

## Decisions taken
- **The breaks of the text are left open.** Schubring showed that it is a mosaic; no connecting word is added, and a sentence without an end stays without one.
- **Two loans:** `דהרמה` and `נירוונה`, with titles and names. *parinnā* is `הבנה שלמה`, its verb `הבין … עד תום`; *jīva* is `חי`, never "soul".
- **Barred by script:** the root רצח, Leviticus's purity words, Isaiah 53's words of the beaten man, `חטא`, `תורה`, `קדוש`, `גלגול`, `קרמה`.
- **The monk's death by fasting** has no term of its own in our lines, headings or notes, and no judgement.
- *hiccā uvasamaṃ* (4.4.1, 6.2.1, 6.4.1) is `אחרי שעזב את השקט`, marked as doubtful; the old commentary has the opposite, "having come to it".
- *samattam* (6.3.2 and its copies) is `במלואה`, by Schubring's text and glossary, against both translators ("the right").
- 9.1.20–21 stay in the past, of the wanderer; both translators read a rule for monks.
- `לזה קשור העולם` (seven copies) replaces `אֶל זה`, after the last reader's proposal.

## Questions for the user
None.

## Problems and skipped items
- **Stops:** the 5-hour limit, ≈ 10:51 to 12:10 UTC. No line was lost. Three agents were allowed from 13:02 to 14:02 UTC; since then one at a time, by §5.1.
- **The blind readings were not perfectly kept:** all four reviewers saved them in larger pieces than lesson by lesson, and R1 and R4 had first printed the translator brief's hints. Every reading was on disk before our Hebrew was opened. R4 also ran one read-only `git status`.
- **About a hundred lines carry a mark of doubt** (`*…*` or `?`); the main cruxes are listed by lecture in `renderings.md` §10 and the reviews. The settlement names (8.6.4) and foods (9.4.4, 9.4.13) are approximate.
- **The glossary transcription is ours, unproofed and local:** a fresh machine will not have it, and no command remakes it. `verify` and `build` do not need it.
- **Not done:** a systematic comparison of our words with the Dhammapada's by lemma; Schubring's list of corrections (p. 109) is used in notes, not in the base.
- `notes--A*.md` keep the drafts' strings, and say so at their heads.

## Lines nobody read after the reviews
- **127 lines:** the last reader's 120, listed by label at the end of `review--L.md`, and my seven (`לזה קשור העולם`: 1.2.4e, 1.3.6e, 1.4.5j, 1.5.5j, 1.6.4n, 1.7.3j, 2.1.1h). I read each change and accept it. The wording changed most in 2.1.2g, 2.1.3h, 2.1.4c, 2.4.1b (the family's four turns), 2.5.3f, 4.3.2f–g, 4.4.1g and 5.2.3d.
- **Two of them rest on a choice:** in 2.1.2g and its copies `va` is read as *eva* "themselves"; `(עליו)` in 1.2.4b and its copies takes *āyāṇīya* as what a man takes upon himself.
- **Seven new footnotes and two reworded** (2.5.2c, 2.5.3e, 3.1.4c, 5.3.1e, 5.4.5a, 6.5.5b, 9.4.11b; 1.2.2d, 2.5.2d) and three headings (2.5, 2.6, 4.3).
- **The key findings** here and in `parallels-index.md` are mine; no independent reader has checked them. The introduction was read by L for its Hebrew only.

## Cross-corpus splits left for the lead
The Pali corpus's Hebrew comes first. Those above the line are deliberate, with reasons in `renderings.md` §3 and §10; those below it were noticed at the end and not weighed.

| Word | Dhammapada | Here |
|---|---|---|
| *āsava* | `זליגות` | `מה שזורם פנימה` (it turns on *parissava*) |
| *attā* / *āyā* | `עצמו` | `נפש` where it is spoken of, else `עצמו` |
| *titikkhati* / *tiikkhai* | `נשא` | `היה סבלן` (`נשא את` is *ahiyāsei*) |
| *yoga* / *saṃjoga* | `רתימה` | `זיקה` ("seeks yokes" cannot be read) |
| *disā* | `כיוון` | `צד` (`מכיוון` is heard "because") |
| *akkhāti* / *akkhāi* | `אמר` | `הגיד` |
| *sāta* / *sāya* | | `נעים`, `נועם` (by Schubring from *svad*) |
| **not weighed:** *santi* | `שקט` | `שלווה` |
| *bandhana* | `מוסרות` | `כבל` |
| *pabbajita* / *pavvaiya* | `יצא מן הבית` | `יצא לנדודים` |
| *viññāṇa* / *vinnāṇa* | `הכרה` | `הבנה` (4.2.1e; `הכרה` is *sannā* here) |
| *sabbaso* / *savvaso* | `מכל צד`, `בכל` | `מכול וכול` |
