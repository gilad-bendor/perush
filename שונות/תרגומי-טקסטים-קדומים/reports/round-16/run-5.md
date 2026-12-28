# Round 16, run 5 – the Daodejing, and the Liji's Tan gong (report)

Session `Round16/Run5`, branch `translation-round-16-run-5`, 2026-12-28, 01:35 to ≈ 03:45 UTC (range B), one agent at a time, under a weekly warning from the start; no quota stop.

## Done
Plan row ZH9: two new projects in `חכמי-סין-העתיקה/`; **2,903 lines, 15,612 graphs, a first draft. Each line was reviewed by a reader who first read the Chinese blind, then read once more as Hebrew alone.**

| Key | Text | Lines |
|---|---|---|
| DJ1 | the Daodejing 1–37 | 499 |
| DJ2 | the Daodejing 38–81 | 581 |
| TG1 | 檀弓上, 113 sections | 916 |
| TG2 | 檀弓下, 75 sections | 907 |

(The plan's 1,179 + 2,242 counted every bare "he said"; here they join a neighbour.)
- **Which Daodejing:** the received text, as Wang Bi's. The TLS edition silently mixes some 240 graphs of the silk manuscripts into it; `masters_editions.py` compared it graph by graph with Wang Bi, Heshang Gong and Fu Yi and put the received reading back. Ten notes give the silk text's readings, from a source on disk.
- **The Tan gong's base:** Kanripo KR1d0052, with 14 emended places restored. Commentary: Zheng Xuan, Kong Yingda, Chen Hao.
- **Modern translation:** Legge 1891 and 1885, opened when each text stood whole; every line held against him: no line of the Daodejing changed, one of the Tan gong (62.1).
- **Files:** in each project `annotated-*`, `translation*`, `project.md` (the Tan gong's has the table of who is dead, who mourns, who speaks), `review-*`; `renderings.md` §6–§7; the print stubs; ten source folders; 126 rows in `sources/Unihan/`; the shared files.

## Readers
| Reader | Read | `>` lines changed | fidelity / consistency / Hebrew |
|---|---|---|---|
| R1: DJ1 | 499, blind first | 169 (34 %) | 59 / 39 / 74 |
| R1: DJ2 | 581, blind first | 126 (22 %) | 25 / 27 / 76 |
| R2: TG1 | 916, blind first (three lines have no row) | 124 (14 %) | 72 / 13 / 42 |
| R3: TG2 | 907, blind first | 203 (22 %) | 114 / 28 / 71 |
| Coordinator, after the reviewers | their rulings in the other keys | 9 | – |
| Last reader, the Hebrew alone | 2,903 | 82 (DJ 57, TG 25) | 30 new footnotes, 5 sentences of prose |

Some lines were changed in more than one pass.
**What they found that mattered:** commands heard as the past tense (all three reviewers); "who loves to talk" for "how he prizes his words" (DJ1 17.6); a rite told "one after another" that is done all at once (TG1 98.1); the elder brother taken for the younger (57.2, in a note); "they conquered him" for "they made him into minced meat" (TG1 7.4); a commentator's "taxes" in the line (TG2 41.4); an echo of Psalm 121 that our Hebrew had made (TG1 44.10). **In the Tan gong the lines were clear, but the point of many stories stood only in a working note;** 28 footnotes now carry it.

## Verification
- `masters_tools.py verify all --strict`: 0 problems; `selftest`: OK (extended to the new keys); `check_bible_quotes.py` on the corpus and the shared files: 0.
- `tools/verify_all.sh` (95 checks): four fail, the four that the brief names as known (`hymn`, Etana, Maqlû, Erra I). Not re-based.
- **Not checked:** the HTML and PDF pages were not looked at; no layout modules were made.

## Key findings
With the lines: `חכמי-סין-העתיקה/parallels-index.md`.

**The ancient mind**
- **What is not there is what serves:** the hub, the pot and the room are of use by their empty middle (DJ1 11). The soft wears down the hard (DJ2 43, 78).
- **A victory is a funeral:** who wins a battle stands in the mourner's place (DJ1 31).
- **The same book is harsh:** it wants the people without knowledge (DJ1 3, DJ2 65), and the lines keep it so.
- **Do the dead know?** To treat them as dead lacks humanity, to treat them as living lacks sense; so they are given vessels that cannot be used (TG1 69, 72; TG2 19).
- **Why not simply cry?** The rite gives a feeling its steps; others want much grief and little rite (TG2 27; TG1 50).
- **The small are right:** a boy with a torch, a cook who makes his lord drink a penalty, a son who disobeys his dying father and spares two girls, a brother who stops a human sacrifice by naming the two who proposed it (TG1 18; TG2 31, 38, 34).
- **A cruel government is worse than a tiger** (TG2 56).

**The Bible** (no contact; motifs only; 22 rows from the two texts)
- The body returns to the earth (Eccl 12:7; TG2 59): there the spirit returns to God, here there is no place that the breath does not go.
- Food for the dead (Deut 26:14; TG2 27): there denied, here given though nobody ever saw them eat. Does the spirit eat the offering? (Ps 50:13; TG2 15).
- The avenger of blood (Num 35:19; TG1 47): here graded by kinship, and no city of refuge is named.
- The low raised and the high brought down (Ezek 21:31; DJ2 77); good for evil (Prov 25:21; DJ2 63).
- Before heaven and earth (Prov 8:22, Ps 90:2; DJ1 4, 25): the speaker does not know its name.

## Decisions taken (minor; `renderings.md` §6–§7)
- 玄 `אפל`, 樸 `העץ שלא גולף`, 無事 `בלי התעסקות`, 無欲 `בלי רצונות`; 知 and 智 are kept apart.
- 君子 stays `האציל`, weighed again for Confucius: the Hebrew word went the same way, from a rank to a character.
- The five grades of mourning dress are named by the cloth (`הגזורים`, `התפורים`, `הגסים`, `העדינים`, `הדקים`), the stations by the rite; each has a footnote.
- The words of Jewish mourning are reserved. The one place where a custom was compared without a verse (the yearly day of death, TG1 9.13) was taken out by the reviewer.
- DJ2 79.6 徹 follows both old commentators ("faults"), not the reading "tax"; the note names it.

## Questions for the user
None.

## Problems and skipped items
- **The coordinator drafted everything itself**; the blind reviewers are the independent control. The Daodejing is known to everyone from modern translations, and nobody reads it blind in that sense. The coordinator had seen the opening of Legge's Tan gong (TG1 1–6) before the draft, while looking for the file.
- **R1 ran its three passes together**: most edits were noted in one comparison, and one more reading of the Hebrew followed. R2 wrote some of Zheng Xuan's glosses into its blind reading from memory, and did not hold sections 18–20 against Legge (the coordinator had).
- **The last reader's step 1 was not fully clean:** through a failed write of mine its brief was not on disk when it started, and it had opened the reviewers' brief with the list of misheard words first. It saw no Chinese.
- **Sources not had:** the Guodian slips and the two silk copies one by one (zh.wikisource answered 429 to a script that waited a minute between requests). The silk text used is a collated reading text without an apparatus. One leaf of the Zheng Xuan print is missing (TG2 46–48): read in the 禮記注疏.
- The sources' fetch: 32 items failed (hosts that are down), 178 differ from our copies; none serves this run. The Avestan conversions could not run (CAB is down).
- **Marked as guesses:** DJ1 15.17; DJ2 39.8, 51.9, 61.11, 76.8, 79.6; TG1 17.6. **Noted as open:** DJ1 1.10, 4.1, 13.12–15, 28.19; DJ2 50.2, 59.4; TG1 5.2, 5.4, 25.9, 31.6, 44.12, 54.1, 71.10, 97.3; TG2 24.14, 27.18, 28 (two names perhaps exchanged), 40.11–12, 46.4, 51.2, 62.15.

## Lines nobody read after their last change
- **The last reader's 82 lines** were read by me beside the Chinese, in a list of before and after, and not by anyone new:
  DJ1 2.18, 5.2, 5.4, 5.9, 7.5, 8.5–8.11, 15.14, 17.6, 26.7, 28.19, 29.7, 30.8, 32.2, 32.6, 34.1, 36.11, 36.12, 37.8;
  DJ2 38.5–38.8, 38.17, 46.1, 46.3, 46.6, 48.6, 48.7, 49.9, 50.8, 50.11, 52.12, 53.10, 57.1–57.3, 57.17, 59.12, 60.3, 60.4, 60.9, 62.10, 63.2, 66.10, 67.1, 67.2, 67.15, 69.8, 72.3, 72.6, 80.9;
  TG1 2.4, 2.8, 2.12, 4.1, 9.3, 9.7, 9.13, 34.5, 40.12, 47.12, 56.4, 64.2, 64.9, 86.2, 89.3, 100.2, 100.3;
  TG2 8.3, 27.7, 44.4, 57.6, 57.7, 57.10, 57.12, 70.1.
- His 30 footnotes were read by me and not checked one by one against the commentaries.
- **The reviewers' 622 changed lines** were read afterwards by the last reader as Hebrew only, not again beside the Chinese by a second person.
- The coordinator's changes after the reviews, read by the last reader as Hebrew only: DJ2 79.6; TG1 18.20, 50.4, 50.5, 107.5; TG2 19.9, 31.8, 31.9, 52.8.

## Cross-corpus splits left for the lead
| Word | Here | Elsewhere | Suggested |
|---|---|---|---|
| 臣 | `משרת` (TG), `עבד` (DJ1 18.8, 32.2) | the Zhuangzi `עבד` | `משרת` for a minister, `עבד` where it is set against a ruler as such |
| 樂 "joy" | `שמחה` | the Zhuangzi mostly `עליזות` | keep, or `שמחה` in all |
| 昔者 | `לפנים,` (TG) | the Zhuangzi `פעם` | keep: tale against report |
| 尺 | `רגל` (TG), `אמה` (DJ2 69.3) | – | keep; the note at TG1 6.8 |
| 翣 | `מניפות` (TG) | ZZ5 `מניפות נוצה` | `מניפות`: Chen Hao has painted fans |
| 福 | `אושר` | the older Chinese corpora `אושר` | aloud it cannot be told from `עושר`; one ruling for all |

## Rows without a verse
None.
