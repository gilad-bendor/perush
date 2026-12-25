# Round 13 – the lead's finalization: plan (2026-12-25)

Started while runs 4 (`אגדות-מלכים/`) and 6 (a new Jain corpus) still work: each batch owns corpora that no running run touches, one batch agent at a time beside
them. The agents never run git; the lead commits each batch by path. The general brief is `reports/round-9/harmonization-brief.md`, with §2 below; read the full
text of each item in the run's report.

**A batch has two jobs:** (a) **the reader** of the lines nobody independent has read since their last change (lists in the reports, "Lines nobody read after the reviews");
(b) the splits.

## 1. The batches
**Batch S – Sumerian and Akkadian** (`run-1.md`, `run-2.md`). Corpora: `כתבי-לגש/`, `ספרות-החכמה-והצדיק-הסובל/`, `קולות-היום-יום/`, `חוקים-ובריתות/`, `קינות-על-ערים/`, `קנון-בית-הטבלה/`,
`מיתוסים-שומריים/`, `העולם-התחתון/`, `הימנוני-אינאנה-ושיריה/`, `סיפורי-הבריאה-המסופוטמיים/`, `סיפורי-המבול-המסופוטמיים/`, `אפוס-גילגמש/`, `נבואה-ומלכות/`, `הימנונות-ותפילות-אכדיים/`.
- Reader: run 1's entries (GS, U1, U3, NSA, HSA, and the vocalized lines of the Cylinders), first the four it names; run 2's 27 lines; the key findings that run 2's coordinator wrote above the two parallels indexes.
- *ḫiāṭu* `חקר` (run 2's table; the lead's ruling: as proposed; the D stem of SAA 9 2 ii 32' by sense, decide). The flood references and Gilgameš change together. Etana I.23 is in run 4's corpus: leave it for the lead.
- The Sumerian rows of run 1: *in-dub-ba* `תל־הגבול` and *su(g₆)* `שילם` as proposed; *gar₃ dar*: read both lines together; *asil₃-la₂*, *ĝir₃-lam*: survey, decide; *sud-sud* in Šulgi C: report (run 4's corpus). The rows "keep, by sense" stand.
- `הָאֵם` "the mother" at the head of a line or a clause, where the bare word is heard as "whether": the ≈ 25 lines of the older corpora (not `אגדות-מלכים/`); check each that it is the noun.

**Batch E – Egyptian, Pali, the indexes** (`run-5.md`, `run-3.md`). Corpora: `חכמה-ובריאה-במצרים/`, `הבודהיזם-הקדום/`; and the index builders of all corpora but `אגדות-מלכים/` and the Jain one.
- Reader: run 5's 58 lines and Sinuhe B29; run 3's 33 lines, its five footnotes and its key findings.
- The chariot words: survey, one Hebrew per Egyptian word where the sense agrees. *ꜥq,w*, *wꜥwꜥ*, *jmw*: kept as run 5 suggests.
- Run 3's fourteen splits from the Vedic corpus **stand** (the lead's ruling: the Buddhist sense differs, or the Vedic Hebrew would mislead there); nothing to change.
- **The index builders:** in each corpus compare the number of `הקבלה` bullets with the index's rows, and look for rows whose verse was not recognized (`תהילים` beside `תהלים`, both spellings of Joshua, `[cognate: loanword]`, every tag): fix the builder, rebuild, give the counts before and after.

**Batch K – the kings** (`run-4.md`), when a slot is free. Corpus: `אגדות-מלכים/` only.
- Reader: run 4's 86 entries (first the 17 changed in words, and the four it names), the 35 headings, the 20 footnotes and the sentence in each introduction; its key findings.
- Its splits, the lead's ruling: as proposed – *rābiṣum* `נציב` (RB.7) and *šakkanakkum* `מצביא` (RB.5) in the legend, if the line bears them; *dunnum* `עוצמה`; the "keep" rows stand.
- From batch S (`harmonization-batch-S.md`, "For the lead" 1: read it): three notes of Etana that quote Gilgameš I 19 in its old wording; seven lines with a bare `האם`.
- From the other batches: Etana I.23 *ḫiāṭu* `חוקר` (and the renderings rows 383, 388); Šulgi C A7 *sud-sud*; the bare `האם` "the mother" at the head of a line; the index builder (batch E's list).

**Batch J – the Jain text** (`run-6.md`). Corpus: `כתבי-הפראקריט/` (and `הבודהיזם-הקדום/` only if a split is settled its way).
- Reader: the 127 `>` lines (120 at the end of `1-אצאראנגה-ספר-א/review--L.md`, 7 in the report), the nine footnotes, the three headings, the introduction and the key findings (report and `parallels-index.md`) against the lines; the two choices the report names (`va` in 2.1.2g and copies; `(עליו)` in 1.2.4b and copies).
- Splits: the report's rows above the line stand (the lead's ruling: each has a reason in the text). The five below it: weigh each over all the lines of both corpora; the Dhammapada's word where the sense agrees and no other word of the text already has it; else a recorded split.

## 2. Changes to the Round 9 brief
- The model of the format is `harmonization--2026-12-23--round-12.md`; write `reports/round-13/harmonization-batch-<X>.md`; the renderings line opens "2026-12-25 harmonization (after Round 13): …".
- Scratch: `/tmp/claude-0/s/832409192467/scratchpad/batch-<X>/`. Run your corpora's verifiers once **before** the first edit (`tools/verify_all.sh <regex>`; the whole takes 45 seconds). Known failures: Etana, Erra I, Maqlû (eBL changed).
- The sources are restored on this VM (not CAB, ORACC's site, zora, web.archive.org).
- **The reader's method:** read the source of the line first (with the lemmas), then the `>` line in its context: is it right, and is each word heard as the right word? A line that stands is counted, a line that is changed goes into a table (before, after, why).
- Never edit a renderings file while its verifier runs. A Hebrew word, vocalized, must not read as another word; a name between commas reads as an address.

## 3. After the batches
Every verifier and selftest; `check_bible_quotes.py` over the folder; `harmonization--2026-12-25.md`; guidelines §5.2 / §6.7, STATUS, history, tools.md, `final.md`; `branches.py finish --into-main`; the watchdog deleted; the Round 14 session.
