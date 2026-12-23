## Round 11 harmonization – batch C (Vedic: the Rigveda, the Brāhmaṇas, the epic), 2026-12-23

Batch agent C, by the lead's delegation (`../round-9/harmonization-brief.md`, `finalization-plan.md` §1–§2). Items: the seven of `run-1.md`
("Cross-corpus splits left for the lead"), and *majjan*, *mahīyate*, *gati* and the "recorded" rows of `run-5.md`. Corpus: `הוודה-והאווסטה/`,
projects 1–7, 9–11, 21, 23 (project 4 without the Kaṭha); the Upaniṣads belong to the independent reader. Counts are `>` lines.
The binding log is `הוודה-והאווסטה/renderings.md` §11.69.

### A. Changes

| # | Source word | Hebrew (binding) | Survey before | Lines changed | Reason |
|---|---|---|---|---|---|
| 1 | *bráhmaṇas páti*, the god | `בְּרַהְמַנַסְפַּתִי` | the name in Book 2 (≈ 25), 5.46.3c, 10.72.2a, AB, BAU; `אדון הנוסח` 4 | 4: RV 7.41.1c, 7.44.1c, 7.97.3b, 9a | majority; one god, one name. The name row of §3.1 now matches the two-word spelling too (it matched none of the Rigveda lines before) |
| 2 | √*bhuj* 2 + *mā́* "pay for" | `שילם על` | `נשלם על` 4 (7.52.2c, 7.88.6c, 4.3.13d, 5.70.4b); `אֶזּוֹן` 1 | 1: RV 2.28.9b | the same construction; Grassmann puts all five under "büssen". The note of the Ezek 18:20 row follows |
| 3 | *sū́rya*, *sū́ra* | masculine | masculine in all books; feminine in 6 lines | 6: RV 2.24.9d, 4.25.4b, 7.104.24d (run 1's), 7.3.6d, 10.90.13b, 10.121.6c (found by the survey) | the Sun is a male god there; the two *sū́ryam uccárantam* are now one Hebrew |
| 4 | *mā́*, *mó*, *mā́kis* (prohibitive) | `אַל`, vocalized everywhere | Book 5 21 vocalized, 0 bare; Books 7, 2, 3, 4 mixed (90 vocalized, 54 bare lines); RV 10 1 / 9; AB 23 / 2 | 65: RV 7.1.11a, 11b, 19a–d, 21c, 21d; 7.4.4c, 6c, 6d, 7d; 7.32.1a, 9a, 27a, 27b; 7.34.17a, 17b; 7.36.7c; 7.89.1a; 7.93.8c; 7.100.6c; 7.104.7c, 23a, 24d; 2.11.1a, 21c; 2.15.10c; 2.16.9c; 2.17.9c; 2.18.3c, 4d, 9c; 2.19.9c; 2.20.9c; 2.23.8d, 10c, 12c, 16a; 3.35.5a; 3.36.9a; 3.41.8a; 3.45.1c; 3.53.2a, 17b, 19d, 20b; 4.3.13a–c; 4.4.3d; 4.32.20b, 22c; 4.35.1b; 10.15.6c; 10.16.1a, 1b, 8a; 10.18.1d, 11a, 13b; 10.34.13a, 14b; AB7 7.1c, 27.1d | vowels only. "Only where it could be read otherwise" cannot be applied evenly: a bare `אל` can always be "to", the books were already mixed inside one hymn, and the particle often stands far from its verb. New gate in `verify` |
| 5 | the names of Book 5 | 49 rows in `renderings.md` §3.1 | written by hand, no row; the five books agree but for two names | 3 (vowels): Yadu `יַדוּ` RV 7.19.8c (was `יָדוּ`; `יַדוּ` 4.30.17a, 5.31.8a: *yádu* has a short *a*); Vayya `וַיְיָה` RV 2.13.12b, 4.19.6b (were `וַיְּיָה`; `וַיְיָה` in 5.79.1–3d and in the §3.1 row) | now checked by `verify` in all books; nine names or groups stay by hand, because the folded text cannot tell them from a common word (listed in §11.69) |
| 6 | the 48 index rows without a verse | – (no `>` line) | 21 bullets with a tag the builder does not know (`[motif]`, `[shared]`, `[shared motif]`, `[תמונה משותפת]`), which quote a verse; 6 that name a verse in the running text; 21 that name none | 0. 16 bullets re-tagged: RV 7.99.2c, 3c; 7.100.4b; 7.104.3b, 7c, 9d, 10d, 11c, 12d, 14d, 15a, 17c, 21d, 24d; 4.56.3b; 4.57.8a (`[equivalent]` 11; `[divergence]` 5, where the note states the difference) | only the four tags of guidelines §6.4 exist. `build_parallels_index.py` now also reads a verse named without a quotation, and quotations under an unknown tag. **27 rows have a verse now; no parallel was added** |
| 7 | *majján* "marrow" | `מוח־העצם` | `מוח־העצם` in TU1, BAU, CHU; `המח` 1 | 1: SB1.2.3 8b (and the notes and the introduction) | unvocalized `המח` reads "the brain" in modern Hebrew; majority |

**Total: 79 `>` lines** (12 in wording, 67 only in vowel signs; RV 7.104.24d is in rows 3 and 4). Also adjusted: the word analyses, the headings, introductions, footnotes
and notes that quote a changed word, and the notes of RV 7.97, 2.28, 4.3, 10.16. Superseded statements in the `project.md` files of Books 7 and 2 and in `renderings.md` §11.67 are annotated, not rewritten.
Tools: one new check in `vedic_tools.py` (bare `אל` for an accented *mā́*), the regex of the Brahmaṇaspati row, 49 name rows, two selftest lines; two small changes in `build_parallels_index.py`.

### B. Kept, with reasons

| Source word | Kept | Reason |
|---|---|---|
| √*bhuj* 2, the other sense | `ניזון` (RV 7.81.5d), `נהנה` (2.24.10d, 5.42.9b) | "enjoy", without *mā́* and a fault |
| the sun in AB 7–8 | feminine (`השמש היא …`; AB7 15.5e, 12.1a, 20.2–3; AB8 27.1a, 28.9a, 28.13a) | prose, and the everyday Hebrew gender, as in all the Upaniṣads; the masculine belongs to the Rigveda's god |
| notes and introductions that speak of the sun in their own words | feminine | modern prose, not the poet's line; only quotations follow the line |
| *maíṣām* RV 10.18.4b | `לבל ילך` | already unmistakable |
| *mahīyate* | RV `התגדל` (4.30.9b, 5.56.9c) / `זכה לגדולה` KU, TU, CHU / `התפאר` KENA | by sense: a goddess who grows great (a play with *mahā́n* in 4.30.9b) / a man raised to greatness / gods who boast. No line of mine needs a change |
| *gati* | RV 5.64.3a `הליכה` / `יעד` CHU / `המטרה העליונה` KU, BAU | the only plain *gáti* in the Rigveda books is a going, not a goal. The Upaniṣads' split is a fixed phrase; nothing to do |
| run 5's "recorded" rows, in my texts | *pāda* `רבע` RV 10.90.3–4 (= CHU 3.12.6) and `רגל` AB (always a leg or a foot); *śrī* AB `הצלחה`; *prajā́ḥ* `צאצאים` (ŚB, AB); no *citta*, *tīrtha*, *saṃstāva*, noun *sattva*, *puṇḍarīka* or noun *smara* | the splits are by sense; nothing to do |
| names that are also common words | by hand, no row: Āyu, Pūru, Iḷā, Rodasī, Sindhu, Pr̥śni, Sūryā | the folded text cannot tell them from *ā́yu*, *purú*, *íḷā* "refreshment", *ródasī* …; a row would fire on dozens of right lines |
| the opaque words of 5.44.10–12, *viśiśiprá* 5.45.6c | no row | it is not certain that they are names |
| 21 index rows | no verse | their notes name none: comparisons with Babylon, Hesiod or another Vedic text, or "nothing like it in Genesis" (RV 10.129.4a, 6c, 10.121.8b, 10.72.4d, 5c, 1.32.7d ×2, 10.14.2b, 10.15.14a, 14b, 10.18.12c, 7.88.3a, 4.1.10d, 4.36.4b; MBH3.185 6c, 9c, 11c, 37c, 48c, 51c; VD2 43) |
| the recorded collisions of §11.57–§11.66 | as is | surveyed by run 1's consistency pass; no better word proposed, and none was looked for here |

### Verification

| Command | Before | After |
|---|---|---|
| `vedic_tools.py verify <my 374 keys> --strict` (projects 1–7, 9–11, 21, 23; without VD2 and the Kaṭha) | 0 problems, 11 repeated-line differences | 0 problems, the same 11 |
| `vedic_tools.py selftest` | 28 lines, 0 failures | 30 lines, 0 failures |
| `vedic_tools.py verify BAU1.1-3 SVU KU1 KU2 --strict` (the changed Brahmaṇaspati row reaches BAU) | – | 0 problems |
| `check_bible_quotes.py`, every `.md` changed in my projects, `renderings.md`, `parallels-index.md`, this report | – | 0 problems |
| `vedic_tools.py build <my keys>` | – | done; the translations equal the `>` lines |
| `build_parallels_index.py` | 1,094 rows, 48 without a verse | 1,094 rows, 21 without a verse |

- `convert MBH3.185 SB1.8.1 SB1.2.3 AB7` was run first (the saved TITUS and GRETIL pages are on this disk), so these four texts were compared with their real bases, not with themselves. The TSVs are git-ignored.
- **Not run:** `verify VD2` (CAB is down; nothing of it was changed). The other corpora's verifiers: none of their files changed.
- The index was built through a scratch wrapper that writes the `project.md` tables of my projects only.
- No independent reader went over the changed lines. The rank-3 translations of RV 2.28 are not on this disk; √*bhuj* rests on Grassmann's dictionary and the four earlier lines.

### For the lead

1. **Run `build_parallels_index.py` once, whole, after both agents are done:** the tables in the `project.md` files of the Upaniṣads were not written by me, and the merged index already holds the other agent's unfinished state.
2. **For the owner of the Upaniṣads (nothing changed there):**
   - AIU 1.2.14a's note quotes RV 10.90.13b as `מעינו נולדה השמש`; the line is now `מעינו נולד השמש`.
   - A bare prohibitive `אל` stands in 27 lines: TU1 1.11.4a, 5a; TU2 2.1.4a; TU3 3.1.4a; KSU2 2.10.3a, 2.11.13a; KSU4 4.3.2a–4.18.2a (16); ISA 1b; PRU 2.3b; SVU 3.6b, 4.22a, 4.22b. BAU, CHU and the Kaṭha's first part have `אַל`. My recommendation: vocalize them too. The new gate does not reach them (their texts have no accents).
   - Five **הקבלה** bullets have a tag outside guidelines §6.4: KU2 4.9a, 5.15b (`[shared motif]`), SVU 3.2a, 4.19b, 6.20a (`[תמונה משותפת]`). The index now shows their verses, but with the tag "—".
3. The layout modules' source checksums of the rebuilt `translation.rtl.md` files are stale where a project has a module (a layout session's work).
4. **Judgement calls:** `אַל` everywhere, also in RV 10 and AB, beyond run 1's four books; `[divergence]` for five of the sixteen re-tagged rows; the sun feminine in AB.
5. For the shared guidelines §6.7: `בְּרַהְמַנַסְפַּתִי` in every book; √*bhuj* + *mā́* `שילם על`; the Rigveda's sun masculine; the prohibitive `אַל` always vocalized (checked by script); *majján* `מוח־העצם`. For `tools.md`: the two changes of the index builder, and the new check.
