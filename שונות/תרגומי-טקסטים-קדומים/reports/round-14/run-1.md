# Round 14, run 1 – papyrus Ebers, whole (report)

Session `Round14/Run1`, branch `translation-round-14-run-1`, 2026-12-25 15:04 to ≈ 19:30 UTC (range A), one agent at a time, no stop.

## Done
Plan row EG7: **`חכמה-ובריאה-במצרים/33-פפירוס-אברס/`**, project 33 of the Egyptian corpus: Eb 1–877 (with 272bis), the six margin glosses and the calendar on the back. **3,413 entries in twelve keys, EB1–EB12; nothing left out.** A first draft, every line and every table row independently reviewed.

- **Every record of the papyrus was counted by script** in AED-TEI: 41 records of text, 6 of glosses, the calendar, 5 that hold only page numbers. The ingredient lists were compared with the current edition's, recipe by recipe: nothing is missing.
- **The unit is a sentence of a recipe, not a papyrus line** (a deviation from guidelines §6.1). Measured reason: 1,781 of 4,152 sentences (43 %) are copies of 186 strings, which the papyrus's lines cut anywhere. The papyrus's column and line stand in the source line.
- **Three quarters are composed from tables** (2,624 entries): 1,074 titles and instructions, 997 drug phrases, 42 single exceptions. A new script, `ebers_tables.py`, fills them, and the verifier recomputes every one. The other 789 entries were translated by hand: the incantations, the cases, the treatise on the heart, the swellings, the remarks between recipes.
- **A glossary of 559 drug names** (`tables/names.tsv`): the Egyptian, our Hebrew, whether it is a name, a translated compound or a transcription, the edition's identification, and the doubt.
- **The head of the book says that this is a record of ancient medicine and not advice.**
- **Shared files:** `renderings.md` §19, `corpus.md`, the parallels index (17 new rows), `egypt_tools.py` (keys, gates, traps), guidelines §5.2 and §6.7, STATUS, the plan row, history, the source registry, `tools.md`, `domains.txt`, `verify_all.sh` (two new checks), the print stub.
- **New source:** the current edition of the papyrus (Science in Ancient Egypt, Leipzig; Popko's German with commentary, Sinclair's English), CC BY-SA 4.0, committed.

## Readers
Each reviewer first wrote a reading of every unit to disk from the Egyptian alone. The order was kept for all of them.

| Reader | Read | Changed | pass 1 / 2 / 3 (fidelity / consistency / Hebrew) |
|---|---|---|---|
| R0a, titles and instructions | 1,074 rows | 124 (12 %) | 46 / 21 / 57 |
| R0b, drugs | 995 phrases | 143 (14 %) | 59 / 23 / 61 |
| R1, EB1–EB3 running | 243 | 57 | 13 / 12 / 32 |
| R2, EB4–EB10 running | 263 | 56 | 15 / 14 / 27 |
| R3, EB11–EB12 running | 283 | 77 | 17 / 18 / 42 |
| **R1–R3 together** | **789** | **190 (24 %)** | |
| Last reader 1, the Hebrew of EB1–EB5 | five keys whole | 34 running lines, 111 table rows | |
| Last reader 2, the Hebrew of EB6–EB12 | seven keys whole | 57 running lines, 36 table rows | |

The reports are the project's `review-*.md` files, with every changed label.

## Verification
- `egypt_tools.py verify --strict` on the whole Egyptian corpus: 0 problems; its selftest: 120 lines, 0 failures. `ebers_tables.py check` and `selftest`: ok. `check_bible_quotes.py` on the project and the shared files: 0.
- **`tools/verify_all.sh`: 84 checks; four fail, none of them in this run's corpus.** Etana OB, Maqlû and Erra I are the three known ones. The fourth is new: **`hymn_tools.py`, SK1.2** – eBL's line now differs from ours (a living edition; not re-based).
  Three more failed only for want of local sources: `wisdom` (the SEAL page of A Father and his Son is not on this machine), and `prakrit` with its selftest, both of which passed once their base was regenerated.
- **No row of the index is without a verse** (17 of 17), and no verse stands in a note without a row.
- **Not checked:** the papyrus against photographs; the HTML and PDF pages; no layout modules were made. No translation other than SAE's was on disk.

## Key findings
With the verses: the project's `project.md` and `parallels-index.md`.

**The ancient mind**
- **The heart speaks.** Wherever the physician lays his fingers "it is the heart that he examines", since its vessels go to every limb and it speaks in them. A slack heart is one that does not speak.
- **A book that explains books.** After the vessels, the treatise quotes words, probably from other cases, and explains them one by one; five times it sets another reading beside the first and does not choose.
- **What the fingers find, and a fixed sentence for it:** "a pain that I will treat", "a pain that I will fight", "do nothing against it". In one case the command "do not go near him!" is turned round, in the same words, once the remedy has worked.
- **Drug and word in one hand.** "Strong is the magic because of the drug, and the reverse." About half of the incantations are said over a drug. One threatens that no cult will be performed until the sickness has gone; another addresses a cold as "son of a cold, who breaks the bones".
- **A mother and a burning child.** Horus burns in the desert, there is no water, and Isis answers that the flood is between her thighs. The words are said over the milk of a woman who has borne a boy.
- **The papyrus's own judgement:** "do it, and you will see!", "a true remedy", and "good" in the margin.

**The Bible** (shared motifs; one word is the same)
- `כַּפְתּוֹר` (Amos 9:7): a plant is compared with "the bean of Kaphtor".
- The mother, the child and no water (Gen 21:15); the woman whose way of women has ceased (Gen 18:11); breath entering by the head (Gen 2:7): each differs in the details.
- The heart that leaves its place (Job 37:1), is hot (Ps 39:4), is dry beside a man who eats little (Ps 102:5); the falling pillar in a storm (Job 26:11); death that enters and roams (Jer 9:20).

## Decisions taken (minor; `renderings.md` §19)
- **Names:** a precedent of the corpus first; then a Hebrew name where the edition identifies the drug without a question mark; a compound that is understood is translated even when it has been identified (`פרי־שיער`, for SAE juniper berries); the rest is transcribed.
- **No modern diagnosis** anywhere. One word, `גיד`, for every vessel, sinew and muscle, as in Egyptian; the "mouth of the heart" is not decided as the stomach; the four commonest evils (`וֶחֶדוּ`, `וֶחָאוּ`, `סֶתֶת`, `עָאַע`) are transcribed.
- **369.2** follows the newer edition ("after it hurt") against the base ("after the incantation"): the recipe has no incantation.
- The speakers of 499–500 are the edition's; the papyrus does not name them.

## Questions for the user
None that must be answered. The user may overrule two choices of taste: the literal drug names (`פרי־שיער`, `ההגנה־הגדולה`) where a plant has been proposed, and the transcribed illnesses.

## Problems and skipped items
- **The working order was not kept everywhere by the translators:** the first opened the modern text early for some recipes of Eb 10–62, the second saved key by key and not section by section, the third saw the German of 856.2–856.32 and the commentary on 857 before saving. The reviewers read these places blind.
- **The reviewers** read all their keys blind first and compared afterwards, not key after key. Two agents ran read-only git commands against the brief; nothing was changed by it.
- **My introductions** needed correction in eleven of twelve keys, mostly because they said more than the lines; so did eight of the ten key findings in `project.md`.
- **The new traps found three places that all readers had passed** (198.2, 422.2, 855.88).
- **Not understood, and marked:** 102.5 = 296.8, 463.4, 482.9, 733.4, 766.19, 811.4, 833.3, 855.18–19, 855.60, 861.3, 873.12, 874.3–6, 875.8–11, 877.4; the full list is in `project.md`.
- The strings generated at the start came from scratch scripts that are not kept: **the tables themselves are the source now.**

## Lines nobody read after their last change
- **Last reader 2's 57 running lines and 36 table rows.** I read each once in a list of before and after, ten of them against the Egyptian; no independent reader has seen them.
  EB3 201.4; EB6 448.4 462.1 462.3 463.2 463.4 476.1 509.6 522.6 522.10; EB9 712.5 717.3 733.2 766.25; EB10 787.4 789.5 794.4 832.2 837.4 840.2 853.2 853.4; EB11 855.16 855.51 855.81 855.82 855.85 856.30 856.31; EB12 857.6 859.3 861.3 862.2 862.5 863.3 863.6 864.4 864.7 864.8 865.2 865.3 866.3 868.3 869.5 871.7 871.8 871.9 871.11 872.2 873.6 873.7 873.8 873.11 875.9 876.11 877.3 877.8 877.12. The rows: `review-last-reading-2.md`.
- **Last reader 1's 34 running lines:** I read each against the Egyptian; no independent reader has. EB1 1.9 1.13 2.6 24.4 28.2 90.4 102.1 102.8; EB2 131.7 164.1; EB3 188.13 190.2 190.6 198.9 198.11 201.2 205.4 207.6 207.11 240.2; EB4 242.4 247.4 273.4 294.8 295.6 296.2 296.11 307.3; EB5 336.13 336.16 337.2 435.3 435.4 436.2. His table rows that reach EB6–EB12 were read by the second.
- **Changed by me after the last reading:** 369.2, 198.2, and the vowels of 422.2 and 855.88.

## Cross-corpus splits left for the lead
| Word | Here | Elsewhere | Suggested |
|---|---|---|---|
| *kꜣ.w*, unripe sycomore figs | `פגי־שקמה` (and Ipuwer 5,2) | `פירות־שקמה` in the Shipwrecked Sailor 49 and a love song (LO2) | `פגי־שקמה` in all three |
| *sšm* in "according to this procedure" | `ההנהגה הזאת` (853.2) | `הנוהל הזה` in Bremner-Rhind (BR4 26,6; BR6), `הנוהל` in Ipuwer | `ההנהגה`: `נוהל` is an office word |
| *mt* | `גיד` | `*עורק*?` in the Pyramid Texts of Unas (232.1) | `גיד` |
| *mꜣꜣ*, the noun "sight" | `הראייה` | the verb is `חזה` in the whole corpus | keep: the power of the eye, not the act |
| a tree name, *jmꜣ* | `עץ־אִיאָם` | `עץ־אִימָא` in the Book of the Dead of Nu (151.2) | `עץ־אִיאָם` ("mother's tree") |
| *tꜣwr* reeds | `קנה־תֶּוֶר` | `הקנים` in the Man and his Ba (92) | keep by context |
| *bꜣq* | `שמן־בָּאק` | `עצי־השמן` for the tree (guidelines §6.7) | keep |

## Corrected after the report (the finalization, batch E, 2026-12-26)
Two sentences of the key findings said more than the lines: "most incantations" is about half, and the man beside the dry heart "eats little", not "does not eat". Three lines, one table row among them, and five introductions were corrected (`harmonization-batch-E.md`).
