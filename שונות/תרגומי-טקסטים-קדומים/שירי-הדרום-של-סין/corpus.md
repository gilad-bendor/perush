# שירי הדרום של סין – the Songs of the South: the Chuci core (corpus)

Round 15 run 2 (2026-12-27/28; plan row ZH7 in `../translation-program.md`; candidates east-asia-07, -04, -08, -15 in `../curation-surveys/program-2026-11/region--east-asia.md`).
The poetry of Chu, the great state of the Yangzi, about 330–200 BCE: another voice than the northern classics, full of flowers, spirits and longing.
Bound by the grammar mapping, general terms, transcription and reserved words of `../סין-של-תקופת-הברונזה/renderings.md`; its own words: `renderings.md` here.

| # | Project | Key | Text | Lines | Graphs |
|---|---|---|---|---|---|
| 1 | `1-לי-סאו/` | LS | the Li Sao 離騷 | 376 | 2,486 |
| 2 | `2-תשעת-השירים/` | JG | the Nine Songs 九歌, eleven songs | 255 | 1,561 |
| 3 | `3-שאלות-השמים/` | TW | the Tianwen 天問 | 373 | 1,565 |
| 4 | `4-הקריאות-לנפש/` | ZH | the Summons of the Soul 招魂 | 172 | 1,204 |
| 4 | `4-הקריאות-לנפש/` | DZ | the Great Summons 大招 | 133 | 888 |

Together 1,309 lines, 7,704 graphs. (The plan's 1,320 counted headings and a line that the TLS text prints in halves.)

## The line
- **The unit is the line of the TLS text** (Kanripo KR4a0001), which prints the half-couplet in LS, JG and TW, and in the two Summons now the half, now the couplet. `chu_tools.py` mends eleven places where the file cuts a line wrongly (`MEND`; no graph is touched) and leaves out one half-line that it prints twice (JG 10.5 凌休陣兮躐余行: in no other edition).
- **Labels:** LS, TW, ZH, DZ are counted through; JG `<song>.<line>`.

## Base, controls, tools
- **Rank 1:** Kanripo KR4a0001 (the TLS text, CC BY-SA 4.0), files 001–003, 009, 010. **Compared by script** with Wang Yi's text (王: KR4a0002, Sibu congkan print), Zhu Xi's (朱: KR4a0004) and zh.wikisource (維: LS, JG, TW, ZH; its page of the Great Summons did not answer): 290 lines with a variant, most of them graph forms; `lines` shows them all.
- **Rank 4:** Wang Yi (2nd c.) and, in the same file, Hong Xingzu's supplement (12th c.); Zhu Xi (12th c.).
- **Added by the finalization (batch C, 2026-12-28):** Jiang Ji's commentary of 1727 (Kanripo KR4a0007; the Li Sao and the Tianwen), read only at the lines whose modern readings had been recalled; Wang Guowei's study of the Shang ancestors (1917) and three modern pages for TW 55, 125, 217–240 (`../sources/Tianwen--modern-readings/`).
- **Rank 2:** Unihan; usage (`conc`).
- **Old translations, opened only after the whole text was drafted:** Hervey-Saint-Denys 1870 (LS, French), Waley 1918 (JG 10), Waley 1919 (DZ). For the Tianwen, ten of the Nine Songs and the Summons no open translation was found. Hawkes, Yang Xianyi and other modern translations: ©, not opened; an upload of Hawkes at archive.org was not used.
- **Tool:** `chu_tools.py` (its docstring is the manual). **Parallels:** `build_parallels_index.py` → `parallels-index.md`.

## Status and readers
First draft, 2026-12-28. Every line was read blind and then reviewed (LS: R1, TW: R2, JG, ZH, DZ: R3; `review-<KEY>.md` in the projects), then read as Hebrew alone (`review-last-reading.md`). Report: `../reports/round-15/run-2.md`.

## Decisions
- **兮, 些, 只 are one sign, ` · `**, exactly where they stand (`renderings.md` §1).
- **魂 `נפש`, 魄 `נשמה`; 神 `רוח`, 靈 the root פלא** (§2). 脩, the Li Sao's key word, is the root הדר (§3).
- **Plants:** what no source on disk identifies keeps its Chinese name; 蘭 is `עשב־הבושם`, not "orchid" (§4).
- **What the literature says and the text does not** stands in notes and introductions, by the name of who says it: Qu Yuan and his drowning; who is man and who is woman in the Nine Songs; who wrote the Summons.

## Reading order
The Nine Songs first (short, and they teach the longing), then the Li Sao, the Summons, and the Tianwen last, with its notes.
