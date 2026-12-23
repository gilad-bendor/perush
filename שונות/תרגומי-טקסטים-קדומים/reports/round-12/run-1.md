# Round 12, run 1 – the Rigveda, Book 6, whole

Child session `Round12/Run1: the Rigveda, Book 6`, branch `translation-round-12-run-1`; 2026-12-23, 11:28 – ≈ 17:10 UTC, outside the time ranges by the user's waiver, one agent at a time. Candidate `iran-india-05`. Model: Book 5 (Round 11 run 1).

## Done
- **The whole of Rigveda Book 6** (the family book of the Bharadvājas), a first draft: **75 hymns, 765 stanzas, 2,919 pādas**. Every pāda has a פירוק of each word from the Zurich morphology; comparisons with Griffith, Grassmann, Geldner,
  Renou (where the source has him) and Jamison where they matter; the Bible parallels; notes on the text's own terms. Every hymn has a Hebrew introduction.
  - Project `הוודה-והאווסטה/25-ריגוודה-ספר-ו/`: `annotated-RV6.<n>.rtl.md` and `translation--intro-RV6.<n>.rtl.md` (n = 1…75); the generated `translation-RV6.<n>.rtl.md` and the book's `translation.rtl.md`; `project.md` (eleven part sections with their reviews, the
    second reading, the consistency pass, the parallels tables); `translator-prompt.md`. Print stub: `הדפסה/הוודה-והאווסטה/25-ריגוודה-ספר-ו.rtl.md`.
- **Workflow.** Eleven parts, three translators resumed part by part; each part then read by an independent reviewer in three readings, after a **blind reading** of the source written to disk; a second reading of 6.1–6.34 by a third reviewer, who then made the consistency pass over the six Rigveda books.

| Part | Hymns | Pādas | Translator | Reviewer | Lines changed (fidelity / consistency / Hebrew) |
|---|---|---|---|---|---|
| 1 | 6.1–8 | 273 | 1 | 1 | 26 (4 / 7 / 15) |
| 2 | 6.9–15 | 230 | 1 | 1 | 9 (1 / 4 / 4) |
| 3 | 6.16–18 | 266 | 1 | 1 | 12 (3 / 2 / 7) |
| 4 | 6.19–24 | 276 | 1 | 1 | 17 (7 / 7 / 3) |
| 5 | 6.25–34 | 257 | 2 | 1 | 11 (5 / 2 / 4) |
| 6 | 6.35–44 | 264 | 2 | 2 | 39 (15 / 6 / 18) |
| 7 | 6.45–47 | 277 | 2 | 2 | 19 (6 / 5 / 8) |
| 8 | 6.48–52 | 336 | 2 | 2 | 19 (5 / 6 / 8) |
| 9 | 6.53–61 | 270 | 3 | 2 | 13 (2 / 2 / 9) |
| 10 | 6.62–68 | 265 | 3 | 2 | 14 (3 / 5 / 6) |
| 11 | 6.69–75 | 205 | 3 | 2 | 5 (1 / 0 / 4) |
| **All** | **75** | **2,919** | | | **184 (52 / 46 / 86)** |
| Second reading | 6.1–34 | 1,302 | | 3 | 52 (3 / 2 / 47) |

- **Changed outside the new project:** the consistency pass changed 577 `>` lines, 42 of them in wording and 535 only vocalized: Book 7: 137, Book 2: 103, Book 3: 152, Book 4: 110, Book 5: 44, Book 6: 30, RV 10.18: 1. Before it, the coordinator changed five older lines (Varcin, Cumuri; *stavā́n* in
  2.19.5b and 2.20.5c). The heads of all six books no longer call a pāda "a quarter of a stanza".
- **Tools:** `vedic_tools.py` keys `RV6.1` … `RV6.75`, project P25. **Renderings:** 47 name rows "(RV 6)"; §5.13; formulas F31–F37; §11.71–§11.82.
- **Shared files, once:** STATUS, the plan row, guidelines §5.2 (a block) and §6.7 (a line), history, tools.md, sources-registry.md, `fetch-recipes.tsv`, `MANIFEST.json` (one item), corpus.md, the head of `parallels-index.md`. Committed sources: the 75 Zurich TSVs (CC BY 4.0). Git-ignored: `rv_book_06.tei`, Jamison's commentary on Book VI
  (both parts, read-only from the user's Drive).

## Verification
All run on 2026-12-23 after the last edit of a translation file:

| Check | Result |
|---|---|
| `vedic_tools.py verify RV6 --strict` | 0 problems; 4 repeated-line differences, each justified by the Sanskrit (6.16.40c, 6.19.2b, 6.47.13b, 6.61.9a) |
| `verify` RV2, RV3, RV4, RV5, RV7 `--strict` | 0 problems (1, 6, 3, 5, 3 known differences) |
| `verify` BAU, CHU, the other Upaniṣads, RV 1/10, ŚB, AB, MBh `--strict` | 0 problems |
| `selftest` | 30 lines, 0 failures |
| the fifth-day dossier's `verify --strict` (RV 1.32) | 0 problems |
| `check_bible_quotes.py`: every `.md` of the corpus, its print stubs, the shared files | 0 problems |
| Base | 2,919 entries = the TEI's 2,919 `_zur_` lines, counted before the first line |
| Parallels index | 1,191 rows, 97 of Book 6 (68 equivalent, 29 divergence) |

**Weaker than it looks:**
- The second reading compared 184 lines of 6.1–6.34 fully with the Sanskrit (one slip found); the other 1,118 only for vocatives, moods, infinitives, ablatives and √*dhā*.
- 396 imperatives in the six books were vocalized by a script. The coordinator read the 147 distinct forms and compared the ambiguous ones with Zurich's tags: twelve presents had become pasts (`נִהְיָה` for `נִהְיֶה`) and three forms were wrong; all corrected. The other forms were judged as Hebrew, not line by line in context.
- The older books were not re-read; only the listed words were searched.

**Not run:** `verify VD2` (its CAB base is missing here, the host does not answer; no VD2 file changed); the Avestan and the other corpora's verifiers (no file of theirs changed). The print page was not rendered, and Book 6 has no layout module (work for a layout session); no translation of the older books gained or lost a line.

## Key findings
**The ancient mind**
- **The light that is set for seeing (6.9).** A young poet knows "neither the thread nor the weft", and asks whose son could speak beyond his father. The fire is "a steady light set for seeing"; his ears, his eye and his mind fly off in all directions, and the gods bow, afraid, to the fire standing in the dark. The hymn does not call the light "inner".
- **Doubt spoken to the god's face (6.18.3–4, 6.21.4, 6.22.4).** "Is it there now, Indra, this might of yours? Or is it not?" – and the poet answers himself: "It does exist, I think."
- **The god is the thirsty one (6.34.4).** He is the man in the desert, and the offerings are the water.
- **Question and answer in the same words (6.27.1–2).** "What?" five times; then "it is" five times, in the same places. What it is, is not said.
- **The cows are the god (6.28.5)**, with no "like": "the cows are Bhaga, the cows are Indra."
- **Homage rules the gods (6.51.8).** The bow holds up earth and heaven and is master of the gods themselves.
- **Once (6.48.22).** Heaven was born once, earth once, one cow's milk was milked once; nothing is born after them.
- **The god who takes every form (6.47.18)**, "to be looked at". The Upaniṣad later read the One in it; the hymn says nothing of a One. In the same hymn the poet asks for "a wide world" and finds that the wide earth "has become narrow" (6.47.8, 20).
- **The finder of what is lost (6.53–58).** Pūṣan is asked that no cow be lost, hurt or broken in a pit, and, with the same awl that "impels the formulation", to tear the hearts of those who give nothing. One of those misers, Br̥bu, is praised elsewhere as the greatest giver (6.45.31–33).
- **The weapons have bodies and kin (6.75).** The bowstring whispers at the ear like a woman, the quiver is a father of many, the arrow has a tooth. The last armour is speech: "the formulation is my inner armour."

**The Bible in the apparatus.** India never met Israel: every row is a shared motif, and says so.
- 6.34.4 and Ps 63:2 (reversed); 6.54.7 and Ezek 34:16; 6.54.1 and 1 Sam 9:20; 6.13.5 and Ps 104:21; 6.7.4 and Job 38:7; 6.6.4 and Isa 7:20 [divergence].
- 6.48.22 and Eccl 1:9 [divergence]; 6.51.7 and Jer 31:28; 6.47.20 and Ps 118:5 [divergence]; 6.47.18 and Deut 4:15 [divergence]; 6.17.9 and Job 26:11–13; 6.18.3 and Judg 6:13.
- 6.53.7 and Hos 13:8; 6.61.3 and Jer 8:14; 6.62.7 and Gen 30:22; 6.74.3 and Prov 5:22; 6.75.5 and Ps 127:5; 6.75.15 and Job 6:4; 6.75.19 and Isa 59:17.
- Nearer in kind: the Hittite prayers to the Sun, "father and mother are you" (6.1.5); Kothar's clubs for Baal, KTU 1.2 IV (6.17.10).

## Decisions taken
Minor ones, by the coordinator, under the user's standing rule; the full lists are in renderings §5.13, §11.71–§11.82 and `project.md`.
- **The family refrain (F31):** `נתבסם נא, בני־מאה־חורפים, רבי־גיבורים.`
- **6.47.18 *prátirūpa* stays `תואם`**, as in the Upaniṣads that quote or share the formula; the wordplay is told in the note.
- **6.18.13b:** a verb that the draft had supplied from another hymn was taken out.
- ***stavā́n* `המשובח (?)`** (Geldner, Jamison), against Grassmann: 6.24.8b, 2.19.5b, 2.20.5c.
- **6.66.7a *anená* "without deer (?)"**, not "without guilt" (that would be *anenā́ḥ*). **6.16.13–15, 6.20, 6.26:** names by §3.1; an unclear relation stays unclear in the line.
- **6.75.6d *raśmí* `המיתרים`** for the reins, the fixed word of all the books, beside `יֶתֶר` "the bowstring".
- **For the later Rigveda books:** √*puṣ*, √*tr̥̄*, *prámati*, √*sādh*, *dā́nu*, *dādhāra*, and which bare words are vocalized (renderings §11.82).

## Questions for the user
None blocks anything: each line stands with a choice, and the note gives the other reading.
1. **6.47.15d:** "he makes the first last" (chosen: the text's own order; Geldner, Grassmann) or "the last first" (Jamison)?
2. **6.44.23d:** the "third" realms of light (chosen, with `(?)`) or the Tritas, as a name (Zurich, Geldner)?
3. **6.2.3d:** the people "poured" (chosen) or "called" (Jamison)?
4. **6.16.47:** are the verses themselves the bulls and cows that are offered (Geldner), or do real animals stand beside them (Grassmann)? The line leaves it open.
5. ***taráṇi* `הֶחָשׁ`** ("the swift") can be heard as "who feels", in every book; no free word was found. A suggestion is welcome.

The Drive folder that gave Jamison's Book VI also holds Books VIII and IX, which later runs will need; please keep it.

## Problems and skipped items
- **The 5-hour limit** stopped the run once, ≈ 14:21 UTC (reset 15:20); the parent resumed it, and nothing was lost. A weekly warning stood from ≈ 12:05 on; no paid overage.
- **The blind readings** were written before our files were opened in every part. For parts 1–5 the coordinator's message had already named the doubtful places (from part 6 on they stood in a file opened afterwards).
- **Order not kept by a translator:** Jamison was read before the lines were written in 6.24, 6.31, 6.33, 6.34.1–4 and, for two stanzas, 6.67. The reviewers were told.
- **A false credit, corrected:** the headers of 6.1–6.34 named Elizarenkova (and, from 6.17, Renou) among the translations compared; nobody had compared them. In Book 5, whose report says that Elizarenkova was not consulted for 5.52–87, only 5.52 named her: corrected. Seventeen earlier headers of Book 5 (5.1, 5.31, 5.37–51) name her and no note cites her; whether she was read there is not known.
- **Format:** from 6.35 to 6.52 the comparisons with the older translations stand inside the `הערות` bullets, not in a `תרגומים` bullet of their own.
- **Reading:** no translator re-read the whole guidelines after its context was compacted, and translators 1 and 3 had read only parts of them at the start. Three agents ran one or two read-only git commands against the brief.

## Cross-corpus splits left for the lead
- **RV 1.32.6c** √*tr̥̄* keeps `על`: the sense is "withstood", and the line is the fifth-day dossier's.
- **Masculine Dawns** in lines of the older books: corrected at 6.52.4a only, not searched for elsewhere.
- **6.64.6 = 1.124.12, 6.18.13 ~ 1.53.10:** for the day Book 1 is translated.
- **The recorded collisions** (two Sanskrit lemmas in one Hebrew word) are listed in renderings §11.71–§11.81; the script that finds splits does not flag two Hebrew words with the same consonants.
