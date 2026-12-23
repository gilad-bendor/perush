# Round 12 – the lead's finalization: plan (2026-12-23)

Started while runs 4 (Egyptian) and 5 (the Akkadian hymns) still work: each batch owns corpora that no running run touches. The agents never run git;
the lead commits each batch by path. The general brief is `reports/round-9/harmonization-brief.md`, with §2 below; read the full text of each item in the run's report.

## 1. The batches
**Batch V – Vedic** (`הוודה-והאווסטה/`; `run-1.md`). First a reading, then three small items:
- **An independent reader of the older-book lines that run 1's consistency pass changed** (535 of its 577 only vocalized, largely by script, and never read in
  context). For each: read the Sanskrit's form (Zurich's tag in the פירוק), then the Hebrew: is it the right mood, tense, person, number and gender, and is the vocalized
  word the right word in its sentence? Fix what is wrong.
- Masculine Dawns in lines of the older books (*uṣás* is feminine): search, fix.
- The headers of Book 5 (5.1, 5.31, 5.37–51) that name Elizarenkova among the translations compared while no note cites her: remove the name.

**Batch S – Sumerian and Hittite** (`run-2.md`, `run-3.md`):
- *suḫ* of branches `נסח`: Lugalbanda in the Mountain Cave 295, 310, 322 (the lead's ruling: as proposed).
- *silim-eš₂ dug₄ / e*: `"בריא!" אמר` where the verb is "say"; `שיבח` only where a verb of praise stands beside it (LZ 97–98). Survey, decide, apply.
- Ĝeštin-ana: one spelling in the Sumerian texts.
- **A reader for the twelve lines undoubled after the reviews** (LNI 110, 118, 153, 165, 214, 221; LER A7, A8; P5 B11, D65; P8 B17; P4 B25).
- Hittite: *parā ḫandandatar* `ההנהגה הישרה` (PP 2:176 too: the lead's ruling); *uppa-*, *ḫaḫḫal-*, *karāp-*, GAL of an office, *šarā dā-*: align one lemma in one sense, keep a real split by sense.

**Batch A – Akkadian** (`run-6.md`; `run-5.md`, when merged): *qimmatu*, *šērtu*, *bāštu*, *ernittu*, *sūqu* / *sulû*, *kapāru*, *anzanuzû*, and run 5's items (the table at the end of its report, and
the lines aligned after its reviews: 21 in the Round 10 texts of the hymn corpus, SI3 6, SI8 4, SI13 x+11, NM 18, ESM 31, EB 28, GPN 184, and the index's new key findings); **a reader
for FH1.6, FH1.7, SC9.11, GA1.iii19, DS5.9**, the head of the incantations' translation and the key findings of their index.

**Batch E – Egyptian** (`run-4.md`), when merged.

## 2. Changes to the Round 9 brief
- The model of the format is `harmonization--2026-12-23.md`; write `reports/round-12/harmonization-batch-<X>.md`; the renderings line opens "2026-12-23 harmonization (after Round 12): …".
- Scratch: `/tmp/claude-0/s/934645468152/scratchpad/batch-<X>/`. Run your corpora's verifiers once **before** the first edit.
- The sources are restored on this VM (not CAB, ORACC, zora, web.archive.org). `tools/verify_all.sh <regex>` runs verifiers, four at a time; known failures: Etana, Erra I, Maqlû (eBL changed).
- A Hebrew word, vocalized, must not read as another word; a name between commas reads as an address; read the `>` lines alone at the end.

## 3. After the batches
Every verifier and selftest; `check_bible_quotes.py` over the folder; `harmonization--2026-12-24.md` (or the day's date); guidelines §5.2 / §6.7, STATUS, history, tools.md, `final.md`;
`branches.py finish --into-main`; the watchdog deleted; the Round 13 session.
