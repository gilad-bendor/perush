# Round 11, run 1 – the Rigveda, Book 5, whole

Child session `Round11/Run1: the Rigveda, Book 5`, branch `translation-round-11-run-1`; 2026-12-22 22:51 – 2026-12-23 ≈ 06:30 UTC,
outside the time ranges by the user's waiver, one agent at a time. Candidate `iran-india-04`. Model: Book 4 (Round 10 run 1).

## Done
- **The whole of Rigveda Book 5** (the family book of the Atris), a first draft: **87 hymns, 727 stanzas, 2,860 pādas**. Every pāda has a פירוק of each
  word from the Zurich morphology, rank-3 translations from the files on disk, the Bible parallels, and notes on the text's own terms. Every hymn has a Hebrew introduction.
  - Project `הוודה-והאווסטה/23-ריגוודה-ספר-ה/`: `annotated-RV5.<n>.rtl.md` and `translation--intro-RV5.<n>.rtl.md` (n = 1…87); the generated
    `translation-RV5.<n>.rtl.md` and the book's `translation.rtl.md` (head `translation--head.rtl.md`); `project.md` (ten translator sections, ten reviews, the
    consistency pass, the generated parallels tables); `translator-prompt.md`.
  - Print stub: `הדפסה/הוודה-והאווסטה/23-ריגוודה-ספר-ה.rtl.md`.
- **Workflow.** Ten parts, three translators resumed part by part, each part then read by an independent reviewer (one for parts 1–4, one for 5–10), and at the
  end a consistency pass over the five Rigveda books by a fresh agent.

| Part | Hymns | Pādas | Translator | Lines changed by the reviewer |
|---|---|---|---|---|
| 1 | 5.1–6 | 272 | 1 | 17 |
| 2 | 5.7–17 | 275 | 1 | 5 |
| 3 | 5.18–28 | 224 | 1 | 14 |
| 4 | 5.29–34 | 296 | 1 | 15 |
| 5 | 5.35–42 | 299 | 2 | 14 |
| 6 | 5.43–51 | 346 | 2 | 12 |
| 7 | 5.52–56 | 263 | 3 | 5 |
| 8 | 5.57–64 | 280 | 3 | 6 |
| 9 | 5.65–77 | 295 | 3 | 4 |
| 10 | 5.78–87 | 310 | 3 | 6 |
| **All** | **87** | **2,860** | | **98** |

  The consistency pass changed 81 more lines in Book 5 (9 in wording, 21 in spelling, 51 only vocalized).
- **Changed outside the new project:** 60 lines of the older Rigveda books (Book 7: 23, Book 2: 9, Book 3: 8, Book 4: 20 – 56 by the consistency pass, 4 slips
  fixed by the coordinator), and AB 7.6.3c (project 11), which quotes RV 5.8.3a and now has its Hebrew.
- **Tools:** `vedic_tools.py` keys `RV5.1` … `RV5.87`, project P23. `build_parallels_index.py` now reads the plene book names of the notes (`תהילים`, `קוהלת` …): about
  135 rows of Books 4 and 5 had been filed under "no verse". The generated tables of ten older `project.md` files changed with it (the same rows, now with their verse), those of the Upaniṣads included.
- **Renderings** (`הוודה-והאווסטה/renderings.md`): "(RV 5)" names in §3.1; §5.11; formulas F18–F30 in §8; §11.57–§11.67.
- **Shared files, once:** STATUS, the plan row, guidelines §5.2 (a block) and §6.7 (a line), history (story and changelog), tools.md, sources-registry.md,
  `fetch-recipes.tsv`, `MANIFEST.json`, corpus.md, the head of `parallels-index.md`. Committed sources: the 87 Zurich TSVs (CC BY 4.0). Git-ignored: `rv_book_05.tei`, Jamison's commentary.

## Verification
All run on 2026-12-23 after the last edit of a translation file:

| Check | Result |
|---|---|
| `vedic_tools.py verify RV5 --strict` | 0 problems; 3 repeated-line differences, each justified by the Sanskrit (5.23.1c / 4.7.4b; 5.72.1c, 2c / 3c; 5.79.6a / 4.32.12c) |
| `verify RV7`, `RV2 RV3`, `RV4 --strict` | 0 problems (3, 5 and 3 known differences) |
| `verify` BAU, AIU, TU, KSU, KENA, ISA, MUU, PRU, MAU, SVU, KU `--strict` | 0 problems (4 known differences) |
| `verify` RV 1/10, SB, MBH3.185, AB `--strict` | 0 problems |
| `vedic_tools.py selftest` | 28 lines, 0 failures |
| `check_bible_quotes.py`, every `.md` of the corpus and its print stubs, the guidelines and STATUS | 0 problems |
| `build_parallels_index.py` | 1,041 rows, 176 of Book 5 (117 equivalent, 59 divergence); a second run changes nothing |
| Base | 2,860 entries = the TEI's 2,860 `_zur_` lines |

**Weaker than it looks:** the TITUS bases of the ŚB and AB units are missing on this VM, so their lines are compared with the annotated files' own transliteration (that check is trivial there).

**Not run:**
- `verify VD2`: its CAB base is missing here and the host did not answer. No VD2 file changed, except the generated table of project 3.
- `האווסטה/avesta_tools.py` and the other corpora's verifiers: no file of theirs changed.
- The print page was not rendered, and Book 5 has no layout module (work for a layout session).

## Key findings
**The ancient mind**
- **Guilt is a knot, not a sin (5.85).** Varuṇa "measured out the earth with the sun", and the rivers he pours do not fill the one sea. The hymn ends by asking him to untie whatever was done to a
  companion, a brother, a neighbour or a stranger, or by cheating at dice. One root, "loosen", stands in three of its stanzas. Nobody confesses, and nobody is forgiven.
- **The sun pierced with darkness (5.40).** A rival "pierced" the sun with darkness; the creatures looked about like a man who does not know the place. Atri found the hidden sun "with the fourth formulation": the right words
  repair the sky. "Eclipse" is the commentators' word; the text never says it.
- **Immortality through children (5.4.10).** The mortal calls on the immortal and asks: "through offspring, Agni, may I reach immortality".
- **A precedent in court (5.2.7).** Śunaḥśepa, bound for sacrifice and set free, is cited to the god as a reason to free us too. The same hymn opens with a riddle: a boy whom his young mother hides and does not give to the father.
- **Order works, and untruth has guardians (5.12, 5.62, 5.68).** Order is a stream to be cut open and a thing "locked by order"; the poet asks who guards the seat of untruth.
- **Poetry is paid work (5.18, 5.27, 5.30.12–15).** The poets write their receipts into the hymns: cows by the thousand, horses, a cauldron, and the patrons' names.
- **A god who does not run from his guilt (5.34.4).** Indra has killed a man's father, mother and brother, and does not flee from him; he even seeks his offerings.
- **The storm as a parade (5.52–61).** The Maruts are young men in gold and bracelets who drive out "to beauty"; the lightning laughs, the earth reels as if drunk, none of them is eldest or youngest. In the
  middle a generous woman is called better than many a man who gives nothing, and Night is asked to carry the poem to its patron.
- **"The one who is awake, him the verses love" (5.44.14–15).** The book's darkest hymn ends with its clearest line.
- **Birth and rain (5.78, 5.83).** A charm for a child who has lain ten months: let him come out alive, as wind stirs a lotus pond (the Bṛhadāraṇyaka 6.4.23 still uses it). Parjanya the rain is a roaring bull who lays seed in the plants, and "our father".

**The Bible in the apparatus.** India never met Israel: every row is a shared motif, and says so.
- 5.85.6 and Qoh 1:7 – the sea that all the rivers do not fill: in Qohelet the sign of a cycle, here a god's device.
- 5.85.5 and Isa 40:12, Job 38:5 – the god who measures the earth; 5.85.1 and Isa 42:5; 5.85.7 and Isa 58:6 [divergence]; 5.85.8 and Ps 19:13 [divergence].
- 5.40.5 and Amos 8:9 [divergence]; 5.40.8 and Gen 1:17 [divergence] – there God sets the lights in the sky, here a priest puts the sun back.
- 5.2.7 and Gen 22:9 [divergence], Ps 116:16; 5.2.1 and Exod 2:2 [divergence]; 5.4.10 and Gen 3:22 [divergence], 2 Sam 18:18.
- 5.14.4 and Gen 1:4 [divergence] – the light does not part from the darkness, it kills it.
- 5.45.1 and Num 20:8 – a rock opened by speech; 5.45.10 and Josh 3:16 – waters that stand.
- 5.34.4 and Job 13:15 [divergence]; 5.30.1 and Job 23:3; 5.53.6, 5.83.7 and Job 38:37; 5.83.6 and Job 38:28 [divergence].
- 5.61.6–7 and 1 Sam 25:3, Prov 31:20; 5.44.14 and Prov 8:17; 5.44.15 and Ps 121:4; 5.51.11 and Num 6:26.
- 5.52.9 and 1 Kgs 19:11; 5.54.6 and Ps 29:9; 5.56.3 and Isa 24:20 [divergence]; 5.78.9 and Ps 22:10, Job 39:2 [divergence].
- **Left out on purpose:** Jonah beside the hidden sun, and Ps 51 and 130 beside 5.85 – each would bring in a confession or a rescue that the lines do not have.

## Decisions taken
Minor ones, by the coordinator, under the user's standing rule; the full lists are in renderings §11.57–§11.67.
- ***kīrí*, *kīrín* = `דל`** in all five books (Geldner, Monier-Williams, Jamison, against Grassmann's "singer"); only 5.52.12b keeps `מזמר`. ***śávas* = `עוצמה`**, always plene. **The sun is masculine.**
- **5.29.10c *anā́s* = `חסרי־הפה`** ("mouthless"), with "noseless" in the note.
- **5.44.10–13:** words whose sense is clear are translated, and five opaque ones transliterated with `(?)`.
- **5.54.11 *śíprā* = `שָׂפוֹת`** on the head, with a footnote ("visors"). **5.87, the cry *evayā́marut* = `המַרוּטִים הולכי־המסלול!`** (F30).
- **5.40.5–9:** √*vyadh* `נקב`; "eclipse" appears only as the commentators' word, in the notes.
- Where a line reads a form differently from Zurich, the note says so at the word.
- **The Aśvin closing stanza (F21):** the pre-set draft was wrong (*amr̥tā* is an unaccented vocative dual) and was corrected at its first copy.

## Questions for the user
None blocks anything: each line stands with a choice, and the note gives the other reading.
1. **5.29.10c:** "mouthless" (chosen) or the famous "noseless"?
2. **5.44.10–13:** words (chosen where the sense is clear) or personal names throughout, as Griffith and Geldner have?
3. **5.54.11d:** `שָׂפוֹת` with a footnote (chosen), or plainly `קסדות`?
4. **5.61.3c, 5.61.9:** how plainly should the notes explain the sexual similes? Now: both readings, one sentence each.
5. ***aratí* `סוכן`:** it reads oddly at 5.2.1d, where Thieme and Jamison have "spoked wheel". Keep one Hebrew word in all the books?
6. **Smaller readings:** 5.7.5cd, 5.7.8; 5.17.2 *vidharman*; 5.19 (Śvaitreya, a man or the fire); 5.27.3 ("ninth", and who Trasadasyu is); 5.33.4cd (Indra "made" or "cut away" the name); 5.41.17e; 5.48.1a; 5.64.7b (words or a patron's name);
   5.70.4b (`נשלם על` or `נהנה מ־`); 5.72.3c (two forms, as in the Sanskrit, or one); 5.85.4d; 5.85.8b.

The Drive folder that gave Jamison's Book V also holds Books VI, VIII and IX, which later rounds will need; please keep it.

## Problems and skipped items
- **The 5-hour limit stopped the run twice:** ≈ 23:15 UTC (reset 00:20) and ≈ 03:31 UTC (reset 05:20), about three hours in all. The parent resumed it both times. Only part 9 had to be started again. No paid overage was used.
- **The VM rebooted several times**, and the source fetch was restarted twice; it ended with 17 items failed and 34 changed upstream. None of them is a base of Book 5.
- **Limits of the process, for whoever revises the draft:**
  - in part 3 the translator read the rank-3 translations before writing the lines; the reviewer was told so;
  - the translators and reviewers did not consult Elizarenkova for parts 7–10;
  - the word notes were compared with Zurich by script, and only the key pādas by eye;
  - some sub-agents did not re-read the full guidelines after their context was compacted, and some ran a read-only git command against the brief.

## Cross-corpus splits left for the lead
- ***bráhmaṇas páti*:** `אדון הנוסח` in 7.41.1c, 7.44.1c, 7.97.3b and 9a, against the name `בְּרַהְמַנַסְפַּתִי` elsewhere.
- **2.28.9b √*bhuj*:** `אֶזּוֹן`, while the same construction is "pay for" (`נשלם על`) in 5.70.4b, 7.52.2c, 7.88.6c and 4.3.13d.
- **The prohibitive** is a bare `אל` in 53 lines of Books 7, 2, 3 and 4; Book 5 writes `אַל`.
- **The sun is feminine** in 2.24.9d, 4.25.4b and 7.104.24d.
- **Names written by hand** in Book 5 (the patrons of 5.18–5.36 and others) have no row in §3.1.
- **The recorded collisions** (two Sanskrit lemmas in one Hebrew word, no better word found) are listed in renderings §11.57–§11.66.
- **48 rows of the parallels index have no verse:** their notes name none that can be parsed.
