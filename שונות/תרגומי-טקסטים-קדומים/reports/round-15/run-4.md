# Round 15, run 4 – Greek sacred law and the afterlife (report)

Session `Round15/Run4`, branch `translation-round-15-run-4`, 2026-12-27, 22:02 to ≈ 23:40 UTC (range B, under a weekly warning), one agent at a time, no quota stop.

## Done
Plan row GR1: a new corpus, `חוק-ומוות-ביוון/` ("law and death in Greece"), **382 units, a first draft. Each unit was reviewed by a reader who first read the Greek blind; then one more reader read the Hebrew alone.**

| Project | KEY | Text | Units | Base |
|---|---|---|---|---|
| `1-לוחיות-הזהב/` | GT | the gold tablets, 39 leaves | 157 verses | Tzifopoulos 2010 (CC BY) |
| `2-חוק-הטהרה-של-קירנה/` | CY | the cathartic law of Cyrene, 158 stone lines | 59 clause groups | IGCyr 016700 (CC BY-NC) |
| `3-חוקת-גורטין/` | GO | the Law Code of Gortyn, twelve columns | 166 clause groups | Buck 1910 (PD), keyed by us |

- **Gortyn awaits a check against Willetts 1967** (©, not in the folder); the introduction says so.
- **Left out, by name:** tablet C1 (most of its letters are not read as words); G1–G4 (no text on them); every tablet published after 2010, which stands only in copyrighted editions.
- **A new corpus, not the old ones:** two of the texts are neither epic (`הסיודוס/`) nor cuneiform or Hittite law (`חוקים-ובריתות/`), and the three share a tool, a lexicon and the words of oath, sacrifice and purity. The renderings of both older corpora bind them and are checked by script.
- **Files:** `corpus.md`, `renderings.md`, `lexicon.tsv` (every word form with lemma and parse), `greek_law_tools.py`, `make_bases.py`, `parallels-index.md`, three print stubs; four source folders with READMEs; the shared files.

## Readers
| Reader | Read | `>` lines changed | fidelity / consistency / Hebrew |
|---|---|---|---|
| R1: GO | 166, blind first; the keying against sixteen page images | 65 (39 %) | 27 / 7 / 31 |
| R2: GT | 157, blind first | 67 (43 %) | 32 / 7 / 41 (some lines in two passes) |
| R2: CY | 59, blind first | 51 (86 %) | 37 / 10 / 23 (some lines in two passes) |
| Last reader, the Hebrew alone, then the reviewers' corrections against the Greek | 382 | 116 (GT 30, CY 31, GO 55) | and 17 sentences of prose, 4 headings, 30 footnotes |

Their files: `review.md` in each project, `חוק-ומוות-ביוון/review-last-reading.md`.
**What they found that mattered:** "you shall be a god" was heard as "do not be" (A1.9); a keying error had made a trading venture into a voyage "overseas" (GO IX.43); the uncles, not the heiress, take the half (GO VIII.42; the Greek leaves it open); "if he stops a child" for "if a child stops" (CY 127); "sold for a talent" for "sold in the market" (CY 33); a footnote that gave the tablets a doctrine of rebirth.

## Verification
- `greek_law_tools.py verify --strict`: 0 problems; `selftest` ok; `check_bible_quotes.py` on the corpus and the shared files: 0. One pair of lines has the same Greek and different Hebrew on purpose (B1.6 / B2.8, a woman and a man).
- `tools/verify_all.sh` (two new checks): 83 pass, 4 fail, all known before this run (`hymn`, Etana, Maqlû, Erra I: eBL changed its editions; not re-based).
- **The keying of Gortyn:** 12,093 of 13,258 letters fell on identical ones in the OCR of Solmsen 1905; the rest was OCR noise or rows the OCR dropped. The reviewer then compared by eye: one error and one accent, both mended.
- The index: 43 rows, none without a tag or a verse.
- **Not checked:** the lexicon's lemmas and parses are ours; the reviewers mended what they met, not every form. The notes in the annotated files were not all re-read after the last reader. The HTML and PDF pages were not looked at, and no layout modules were made.

## Key findings
With the units: `חוק-ומוות-ביוון/parallels-index.md`.

**The ancient mind**
- **The dead must know what to say.** Which spring to pass by, whom to answer, and one sentence: "I am a child of Earth and of starry Heaven", Hesiod's words for the gods. What saves is a drink from the lake of Memory.
- **The tablets speak of becoming a god,** and never say how the literature's doctrine explains it. The word "Orphic" is on none of them.
- **At Cyrene purity is a matter of roofs, thresholds and days,** and a person can be owed to the god as a tithe.
- **When the one who sent a visitor against a house is dead and his name unknown,** two figures are made, male and female, given a meal, and carried to an untilled wood.
- **Gortyn asks of everything in whose hands it is.** A wife's property stays hers; a daughter inherits half a son's share beside her brothers; a serf has cattle that his master's heirs may not touch.
- **Force is paid for by rank,** for a man wronged and a woman wronged alike (but an adulterer whom nobody ransoms is in his captors' hands, II.33); a slave woman's price is the lowest, and her oath is preferred.
- **The judge either follows the witnesses or decides and swears himself**; the law says which.

**The Bible** (no evidence of contact; motifs, and words through the Septuagint)
- Cyrene 47–50 and Deut 26:14: nothing for the dead from what is still under tithe. Cyrene 26 and Lev 6:4: the ash to "a clean place". Cyrene 106 and the Septuagint's Exod 21:22: is the child "distinct"?
- Gortyn VII–IX and Num 27 and 36: the heiress marries inside the kin; but it is no levirate, and at Gortyn she may refuse at a price.
- A1 and A4 against Gen 3:22 and Ps 82:6–7.

## Decisions taken (minor; `renderings.md`)
- The unit is the verse in GT, the clause group in CY and GO; the label is the stone line where it begins.
- `אם` for every αἰ; the classes of persons one word each; the root יבם and `אנס` in no line.
- τόκα δή `ורק אז` is a shade stronger than the particle. CY 22 rests on our reading of a hard sentence; its footnote says so.
- `מבקש־מקלט`, `חזיז` and `נהדרת` have a modern ring; they are the older corpus's words, kept with footnotes.
- IX.43 follows Buck's "venture"; II.16 follows DGE's "guarding", with "hearing" in the note.

## Questions for the user
None that stops the work. If a copy of **R. F. Willetts, *The Law Code of Gortyn* (Berlin 1967)** can be had, a session could check the twelve columns against it.

## Problems and skipped items
- **The coordinator drafted all three texts.** Of Gortyn, Buck's English of I.1–39 was seen while the pages were cut, before our lines; there R1's blind reading is the only independent control. R1 also says that Willetts's version was known to it in outline.
- R1 read §5.2 of the guidelines in part and after its blind reading, and joined passes 1 and 2; R2's passes overlapped. R2 ran read-only git commands and the operator's hook against its brief; nothing was changed by them.
- **Still doubtful, marked or noted at the line:** GT A1.4, A5.4, B5.1, B10.4, B12; CY 22, 30, 38, 93, 100, 111–123, 132b–137; GO I.34, I.45, II.16, III.9, III.37, IV.14, V.22, V.25, VI.46, VII.10, VIII.42, IX.24–31, IX.43.
- Hosts that were down (llds, CAB, web.archive, zora) cost this run nothing; CHS refused the fetcher, and its page was read in the browser.

## Lines nobody read after their last change
- **The last reader's 116 lines** were read afterwards only by the coordinator, against the Greek, in one list; no independent reader has seen them. By label: `review-last-reading.md`, "Every changed label".
- His footnotes (22 new, 8 rewritten), introductions and key findings were read by the coordinator; his seven changes in the working notes by nobody.

## Cross-corpus splits left for the lead
| Word | Here | Elsewhere | Suggested |
|---|---|---|---|
| λύω | `שחרר` (D2: Dionysus "released you") | `התיר` (Hesiod) | keep: `התיר אותך` is heard "permitted you" |
| ἁγνός / καθαρός / εὐαγής | `זך` / `טהור` / `נקי` | see Hesiod and the hymns | compare once |
| νηός, ἱερόν | `מקדש` both | `מקדש` (hymns, νηός) | keep |
| εὐδαίμων | `של אושר` | `בר־מזל` (Hesiod) | by sense |
| δοῦλος, δούλη | `עבד`, `אמה` | the law corpus's `עבד`, `אמה` | the same |
| oath of denial, ἀπόμνυμι | `נשבע שבועת הכחשה` | – | new |
| fine, ζαμία | `קנס` | Aram. *ʾbgrn*, Hitt. *zankilatar* `קנס` | the same |

Rows without a verse: none.
