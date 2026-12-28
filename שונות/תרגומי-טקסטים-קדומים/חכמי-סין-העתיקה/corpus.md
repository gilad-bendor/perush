# חכמי סין העתיקה – the Masters of ancient China (corpus)

Round 15 run 3 (2026-12-27/28; plan row ZH8 in `../translation-program.md`; candidate east-asia-10 in `../curation-surveys/program-2026-11/region--east-asia.md`). The Daodejing and the Liji's *Tan gong* (ZH9) came in Round 16 run 5; their base, controls and method stand in each `project.md`.
The thinkers of the Warring States (about 450–221 BCE). Bound by `../סין-של-תקופת-הברונזה/renderings.md` (grammar mapping, general terms, transcription, reserved words) and by `../שירי-הדרום-של-סין/renderings.md`; its own words: `renderings.md` here.

| # | Project | Key | Chapter of the Zhuangzi 莊子 | Lines |
|---|---|---|---|---|
| 1 | `1-הפרקים-הפנימיים-של-גואנג-דזה/` | ZZ1 | 逍遙遊 | 263 |
| 1 | | ZZ2 | 齊物論 | 549 |
| 1 | | ZZ3 | 養生主 | 105 |
| 1 | | ZZ4 | 人間世 | 514 |
| 1 | | ZZ5 | 德充符 | 307 |
| 1 | | ZZ6 | 大宗師 | 536 |
| 1 | | ZZ7 | 應帝王 | 193 |
| 2 | `2-ספר-הדרך-והמעלה/` | DJ1 | 道德經 1–37 | 499 |
| 2 | | DJ2 | 道德經 38–81 | 581 |
| 3 | `3-טאן-גונג/` | TG1 | 禮記, 檀弓上 (113 sections) | 916 |
| 3 | | TG2 | 禮記, 檀弓下 (75 sections) | 907 |

The Zhuangzi: 2,467 lines, 13,776 graphs; projects 2 and 3 (Round 16 run 5, 2026-12-28; row ZH9): 2,903 lines. All three: 5,370. (The plan's 2,970 clauses counted every bare "he said" and one-word clause; here they join a neighbour.)

## The line
A clause of the base's punctuation. A bare 曰 and words of one or two graphs join the neighbouring clause. Labels are counted through each chapter. `MEND` in the tool corrects the clause cuts that are plainly wrong; no graph is touched by it.

## Base, controls, tools
- **Rank 1, the base:** Kanripo KR5c0126 (the punctuated TLS text, CC BY-SA 4.0). **It prints modern emendations without a word.** `convert` compares it, graph by graph, with four editions: 郭 KR5c0051 (Guo Xiang and Lu Deming, Sibu congkan), 庫 KR5c0138 (Guo Xiang, Siku), 成 KR5c0139 (Cheng Xuanying), 維 zh.wikisource. Where all of them stand against the base, the table `RESTORE` puts the transmitted reading back (twenty places; `base.tsv` marks what the base had with 底).
- **Rank 4, on disk:** Guo Xiang (3rd c.); Lu Deming's glosses (6th–7th c., with Cui Zhuan, Sima Biao, Li Yi and others); Cheng Xuanying (7th c.); Lin Xiyi (13th c., KR5c0128). Where they agree against a modern reading, the line follows them and the note names the modern one.
- **Rank 2:** Unihan; usage (`conc`).
- **Rank 3, opened only after the whole text was drafted:** Eno 2019 (©, git-ignored). The reviewers also read Giles 1889 (public domain). Mair 1994 (Sino-Platonic Papers 48: notes, not the translation) was searched only.
- **Tool:** `masters_tools.py`, a thin layer over `../שירי-הדרום-של-סין/chu_tools.py` (its docstring is the manual). **Parallels:** `build_parallels_index.py` → `parallels-index.md`.

## Status and readers
First draft, 2026-12-28. The coordinator drafted all of it from the Chinese and the old commentaries, then held every line against Eno. Every line was then read by an independent reviewer, blind first (ZZ1–2: R1; ZZ3, 4, 7: R2; ZZ5–6: R3; `review-ZZ<n>.md` in the project), and last read as Hebrew alone (`review-last-reading.md`). Report: `../reports/round-15/run-3.md`.

**Projects 2 and 3** (first draft, 2026-12-28): drafted by the coordinator from the Chinese and the old commentaries; each line read by one reviewer, blind first (R1 DJ, R2 TG1, R3 TG2), then by a last reader of the Hebrew alone. Report: `../reports/round-16/run-5.md`.

## Decisions
- **One Hebrew word for each key word, as far as the lines allow** (情 is split; `renderings.md` §2, argued there from all the places): 道 `הדרך`, 德 `מעלה`, 天 `השמים`, 知 the root ידע, 是 / 非 `"זה"` / `"לא זה"`, 化 the root הפך. The modern vocabulary of "Taoism" is reserved.
- **An argument that breaks off stays broken, a joke stays a joke**, and no commentator answers inside a line.
- **Confucius here is a figure of the book.** No note takes what he says for a report of what he said.
- **The Daodejing is the received text** (Wang Bi's), not the TLS edition's mixture with the silk manuscripts; the silks speak in the notes.
- **In the Tan gong the stations and the dress of mourning are fixed terms**, each with a footnote at its first place; the words of Jewish mourning stay out (`renderings.md` §7).
- **The later chapters** (the dead wife, the happy fishes, the skull) are not here, and no note speaks as if they were.

## Reading order
Chapter 3 first (short: the cook), then 1, 4, 5, 6 and 7, and chapter 2, the hardest, last.
