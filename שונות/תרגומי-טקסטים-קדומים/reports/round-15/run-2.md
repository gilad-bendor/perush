# Round 15, run 2 – the Songs of the South: the Chuci core (report)

Session `Round15/Run2`, branch `translation-round-15-run-2`, 2026-12-27, 22:02 to ≈ 23:25 UTC (range B), one agent at a time, under a weekly warning from the start; no quota stop.

## Done
Plan row ZH7: the new corpus `שירי-הדרום-של-סין/`; **1,309 lines, 7,704 graphs, a first draft. Each line was reviewed by a reader who first read the Chinese blind, then read once more as Hebrew alone.**

| Project | KEY | Text | Lines |
|---|---|---|---|
| `1-לי-סאו/` | LS | the Li Sao 離騷 | 376 |
| `2-תשעת-השירים/` | JG | the Nine Songs 九歌, eleven songs | 255 |
| `3-שאלות-השמים/` | TW | the Tianwen 天問 | 373 |
| `4-הקריאות-לנפש/` | ZH, DZ | the Summons of the Soul 招魂, the Great Summons 大招 | 172 + 133 |

- **Base:** Kanripo KR4a0001 (the TLS text), compared by script with Wang Yi's text, Zhu Xi's and zh.wikisource: 290 lines with a variant, all shown by `lines`. The plan's 1,320 lines counted headings and one line printed in halves.
- **Commentary on disk:** Wang Yi (2nd c.), Hong Xingzu and Zhu Xi (12th c.).
- **The cries 兮, 些, 只** are one sign, ` · `, exactly where they stand; a script counts them.
- **Files:** `corpus.md`, `renderings.md` (binding for later Chinese poetry), `chu_tools.py`, `parallels-index.md`, four print stubs, six source folders (three in `Kanripo/`), rows added to `sources/Unihan/` for the new characters, the shared files.

## Readers
| Reader | Read | `>` lines changed | fidelity / consistency / Hebrew |
|---|---|---|---|
| R1: LS | 376, blind first | 58 (15 %) | 24 / 3 / 31 |
| R2: TW | 373, blind first | 144 (39 %) | 119 / 13 / 17 (five lines twice) |
| R3: JG | 255, blind first | 47 (18 %) | 18 / 5 / 24 |
| R3: ZH | 172, blind first | 48 (28 %) | 24 / 5 / 19 |
| R3: DZ | 133, blind first | 17 (13 %) | 4 / 3 / 10 |
| Coordinator, after R3 | the lines found | 5 | – |
| Last reader, the Hebrew alone: all five | 1,309 | 48 | 36 new footnotes, 5 rewritten, 23 places of prose |
| Coordinator, from the traps | the lines found | 3 (one word vocalized in each) | – |

Their files: `review-<KEY>.md` in the projects, `review-last-reading.md`.
**What they found that mattered:** in the Tianwen our draft had often let a commentator answer the question inside the line; a comparison in the Nine Songs could be heard the wrong way round; "may the evening not reach the fair one" for "will reach" (LS 20); "chewing of meat" for minced flesh, in three places; nine hills called "Doubts" that came out as guests without a word; a footnote that counted four rulers for five; key findings larger than their lines.

## Verification
- `chu_tools.py verify all --strict`: 0 problems; `selftest`: OK; `check_bible_quotes.py` on the corpus and the shared files: 0.
- `tools/verify_all.sh` (87 checks now, `chuci` and `chuci-self` new): four fail, the four that the brief names as known (`hymn`, Etana, Maqlû, Erra I). Not re-based.
- The index: 23 rows, none without a verse.
- **Not checked:** the HTML and PDF pages were not looked at, and no layout modules were made. No open modern translation or commentary was at hand, so nothing was compared with modern scholarship.

## Key findings
With the lines: `שירי-הדרום-של-סין/parallels-index.md`.

**The ancient mind**
- **To be good is to be beautiful:** one word, 脩, is a dress of flowers and a conduct; those who fall are plants that lose their scent.
- **Heaven is a place with a gate and a gatekeeper.** At the height of his second journey the traveller sees his old village below, and his horses will not go on.
- **In many of the Nine Songs the spirit does not come, or does not stay:** a rite full of longing.
- **The dead of a war:** both their souls are heroes among the dead; the song names no enemy and tells of no victory.
- **A whole poem may be questions,** from the time before heaven and earth to the rule by which Heaven punishes and helps; it gives no answer.
- **Everywhere is worse than home:** the Summons frighten the soul with the four quarters, with heaven and with the dark city, and then show it a house, a table and music.

**The Bible** (no contact; motifs only)
- The Tianwen beside Job 38: measures, pillars, the place of light, the father of rain, all as questions; in Job God asks man, here the asker is not named and nobody answers.
- The flood of Gun and Yu is work, and no line calls it a punishment (Gen 8:2). The rivers run and do not overflow, and the reason is asked (Eccl 1:7). An offering does not please, and the reason is asked (Gen 4:5).

## Decisions taken (minor; `renderings.md`)
- 魂 `נפש`, 魄 `נשמה`; 靈 the root פלא, so that the Hebrew does not choose between a spirit and a shaman; 脩 the root הדר.
- 蘭 is `עשב־הבושם`, not "orchid"; a plant that no source on disk identifies keeps its Chinese name. `צָ׳אי` (茝) is heard as tea: kept, with a footnote in each text where it stands.
- 裳, the lower garment, is `חלוק` for want of a better word (a note at LS 116).
- Who is man and who is woman in the Nine Songs, Qu Yuan's death, the author of the Summons: in notes and introductions, by the name of who says it.
- 敗績 of a chariot (LS 36) is `תתהפך`, after Wang Yi.

## Questions for the user
None.

## Problems and skipped items
- **The coordinator drafted all five texts itself**; no separate translator. The blind reviewers are the independent control.
- **Readings from memory:** TW 55, 125 and 217–240 (mostly the names of the Shang ancestors) follow modern readings that I recalled and could not read on disk. The notes and a footnote call them modern readings. They should be held against a modern commentary, or go back to Wang Yi. **(Done at the finalization, 2026-12-28: every one has a source on disk now, `harmonization-batch-C.md`; TW 125 only an unsigned page.)**
- R1 did not keep the three passes apart: the numbers per pass are its own division afterwards. R3 found most slips of all three kinds in its first reading.
- **Gaps in the file of Wang Yi and Hong** at TW 111, 159–164, 205–210, 298–303: there the notes lean on Zhu Xi.
- The Great Summons has no zh.wikisource control (429 at every try). KR4a0005, a 12th-century book on the plants of the Li Sao, was not used. An upload of Hawkes 1959 (©) was not opened.
- Marked as guesses or noted as doubtful: LS 72, 138, 172, 303; JG 3.14, 4.26; TW 36, 111, 125, 127–128, 151–152, 163–164, 231–232, 260, 263–264, 301–304, 345–348; ZH 11–14, 77, 92, 155; DZ 49, 54, 67–68.
- The last reader ran `git status` and `git diff --stat` against its brief, and the operator's script fetched; nothing was changed by it.
- The sources' fetch: 31 items failed (mostly hosts that are down: CAB, ETCSL's bulk zip and others), 179 differ from our copies. None of them serves this run.

## Lines nobody read after their last change
- **The last reader's 48 lines** were read only by me, in a list of before and after, not again beside the Chinese: LS 15, 20, 28, 35, 36, 50, 69, 81, 82, 85, 86, 94, 95, 104, 105, 113, 122, 161, 172, 178, 179, 180, 257, 284, 339, 366; JG 1.2, 1.3, 1.12, 4.2, 4.33, 5.6, 5.28, 9.18, 10.9; TW 30, 55, 295, 332; ZH 83, 118; DZ 39, 48, 53, 65, 66, 127, 131.
- One word vocalized by me after him: JG 4.2; TW 264, 339. The footnote to LS 246 and the note to TW 2 were mended.
- His 36 new footnotes and 23 places of prose were read by me; I checked against the commentary only a few of them.

## Cross-corpus splits left for the lead
| Word | Here | Elsewhere | Suggested |
|---|---|---|---|
| 醴 (a river) / 厲 | `לִיי` | the Western Zhou `לִיי` for 厲 | keep: two words, one sound |
| 益 | `בּוֹ־יִי`, to tell him from the archer 羿 `יִי` | none | keep, also in the Shangshu |
| 魄 `נשמה` | a soul | reserved in the Vedic and other corpora | keep: the only second word for a soul |
| 靈 | the root פלא | none | binding for the Zhuangzi? the run decides |
| 反 | `התהפך` (TW 263, 281) | the Zhouyi `מפנה, פונה` | keep by sense |

## Rows without a verse
None.
