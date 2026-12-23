# Brief supplement: the Chāndogya Upaniṣad (Round 11 run 5)

Read `translator-brief--vedic.md`, `translator-brief--upanishads.md` and `translator-brief--bau.md` first: they bind you whole, the Bṛhadāraṇyaka's brief above all (this text is its neighbour, and
its base was made the same way). This file says only what differs. No sub-agents, no git, no questions. Python always `python3 -I -B`; every command short-running.

## 1. The parts
One project (`24-צהאנדוגיה-אופנישד/`), eight keys = the eight prapāṭhakas. Each key has its own files, as in the Bṛhadāraṇyaka: `annotated-<KEY>.rtl.md`, `translation--intro-<KEY>.rtl.md`, `notes--<KEY>.md`.

| KEY | clauses | Hume 1921 (OCR lines of `../sources/Archive-org--PD-translations/Hume-1921--Upanishads_djvu.txt`) |
|---|---|---|
| CHU1 | 389 | 10707–11487 |
| CHU2 | 365 | 11487–12281 |
| CHU3 | 298 | 12281–12978 |
| CHU4 | 306 | 12978–13630 |
| CHU5 | 342 | 13630–14446 |
| CHU6 | 279 | 14446–15040 |
| CHU7 | 293 | 15040–15705 |
| CHU8 | 257 | 15705–16391 |

## 2. The base
- `vedic_tools.py data <KEY> [FROM [TO]] 2>/dev/null` (labels `6.8.7a`; a bare `6.8.7` works). The clause line (GRETIL, with sandhi) is the text; DCS's words stand under it, aligned by script. DCS has no analysis of 2.13, 2.14, 7.16 and of
  the restored sections 3.15.5, 4.7.1–2, 6.2.4: parse them yourself (`mw`). `BASE NOTE` tells what was restored or repaired.
- **The base was compared with TITUS in both directions:** the only sections missing were the five restored ones. Compare each section with Hume all the same, after drafting it, for a sentence all three may lack.
- Local control files (read them, never copy them into the repository; TITUS forbids republication): `<scratch>/chu-check/titus_clean.json` (TITUS's text by section; in it `( A S B )` = the edition reads A, Senart reads B), `variants.txt` (every
  difference by script), `parallels-external.txt` (each clause of this text with its nearest clauses in the corpus and their Hebrew). `<scratch>` = `/tmp/claude-0/s/661177266195/scratchpad`.
- The commentary ascribed to Śaṅkara is in the TEI (`../sources/GRETIL/sa_chAndogyopaniSad-comm.xml`, "START ChUp a,b.c"): read it on hard words, name it as the later tradition.

## 3. Renderings
- **`renderings.md` §5.12** (this text), then §5.8, §5.10, §7, §8, §11.36–§11.45, §11.54–§11.56. They are drafts for this text: read the Sanskrit first, overrule a row when the text or MW demands it, and say so in your notes with the reason.
- **§5.12.3: the shared passages take the Bṛhadāraṇyaka's Hebrew wherever the Sanskrit is the same**, and change exactly what the Sanskrit changes. Read BAU's annotated entry (`22-…/annotated-BAU6.1-2.rtl.md` for 5.1, 5.3–5.10) and its `notes--` before you draft.
  Where this text tells the same story in other words, the difference is the finding: say it in the note.
- **`אֶל` "to" is vocalized everywhere in this text** (beside `אַל`, `אֵל`), from the first line; so are `אֵלֶּה` / `הָאֵלֶּה` beside `אֵלִים` where BAU does it, `מָוֶת`, `סוֹמָה`, `בְּרַהְמַן` in all its forms (§11.56).
- *bráhman* is `בְּרַהְמַן`, no article, masculine; never `נֹסַח` (that word may stand only in a verse of the Rigveda quoted inside the text).
- Names: §3.1 and the convention §2.3; `22-…/names--lineages.md` and `grep` first. List every new name in your notes.

## 4. Entries
As in the Bṛhadāraṇyaka's brief §4 (`` `@` `` + `fill`; a full **פירוק** for a new clause; for a clause that repeats an earlier one, the changed words in full and `- **מקבילה:** = 2.11.2c`). About a third of this text is litany (2.2–2.20, 3.6–3.10, 5.19–5.23, 7.1–7.15, 8.2):
fix the frame, write the `>` line whole, keep the apparatus short. The notes explain the text on its own terms: this is the book of the **singers** (the Sāmaveda), and its first question is always "what is the chant?".
- An **intro or notes paragraph never opens with bold**. Quote Hume only from the OCR file, a verse only after printing it, any other scholar only from a file on disk; name a scholar's reading without quotation marks only when you are sure of it.
- **Save each section to disk as you finish it**, then `fill` and `verify <KEY> 2>/dev/null`.

## 5. When a key is done
As in the Bṛhadāraṇyaka's brief §5: the intro (`## <title with the khaṇḍa range>`, 1–3 short paragraphs, nothing the lines do not say); the three passes; `build <KEY>`, `verify <KEY> --strict 2>/dev/null` = 0, `../tools/check_bible_quotes.py` = 0 on the annotated,
intro and built files; `notes--<KEY>.md` in the same sections (Decisions with the refrains' table; New words and names; Base slips; Open readings; The text on its own terms; Key parallels; For the consistency pass). Final message: ten lines at most.
