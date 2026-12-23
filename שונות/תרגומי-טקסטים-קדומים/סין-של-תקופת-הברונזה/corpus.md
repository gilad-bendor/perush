# סין של תקופת הברונזה – Western Zhou China (corpus)

The folder's first Chinese corpus (Round 11 run 6, 2026-12-23; plan row ZH4 in `translation-program.md`, candidates east-asia-05 and east-asia-14 in
`curation-surveys/program-2026-11/region--east-asia.md`). China between about 1045 and 771 BCE speaks here in its own words, in two ways: in a book of
omens, and in metal. The Shangshu's authentic chapters (Rounds 19 and 23, ZH5–ZH6) are to join as further projects.

| # | Project | Texts | Entries |
|---|---|---|---|
| 1 | `1-ספר-התמורות/` | **The Zhouyi**, the core of the Yijing: 64 hexagram statements and 386 line statements, without the Ten Wings (keys Z1–Z8, eight hexagrams each) | 1,340 clauses |
| 2 | `2-כתובות-הברונזה/` | **Twelve great bronze inscriptions**, HE DY BG SQ W5 DK SP HG ZZ MG XJ GZ, in the order of the reigns | 468 clauses, 2,731 graphs |

**The count of the Zhouyi** (by script): 64 + 386 = 450 statements, 4,167 graphs without the names of the lines. The plan's "≈ 1,780 clause-lines, 5,300 characters" still held parts of the Wings.

## The bronzes: selection by a measured rule
An inscription is taken when it has at least 100 graphs, two independent open transcriptions, and at most 2% of its graphs missing from either.

| Key | Vessel | Reign (usual dating) | Graphs |
|---|---|---|---|
| HE | He zun 何尊 | Cheng, year 5 | 122 |
| DY | Da Yu ding 大盂鼎 | Kang, year 23 | 291 |
| BG | Ban gui 班簋 | early to middle | 198 |
| SQ | Shi Qiang pan 史牆盤 | Gong | 284 |
| W5 | the fifth-year ding of Qiu Wei 五祀衛鼎 | Gong, year 5 | 207 |
| DK | Da Ke ding 大克鼎 | late | 290 |
| SP | San shi pan 散氏盤 | late | 350 |
| HG | Hu gui 㝬簋 | Li, year 12 (the king himself) | 124 |
| ZZ | the Bell of Zhou 宗周鐘 | Li (the king himself) | 122 |
| MG | Mao Gong ding 毛公鼎 | Xuan | 499 |
| XJ | Xi Jia pan 兮甲盤 | Xuan, year 5 | 133 |
| GZ | Guo Ji Zi Bai pan 虢季子白盤 | Xuan, year 12 | 111 |

**Left out:** the ninth-year ding of Qiu Wei 九年衛鼎 (nine graphs, 4.6%, missing from one transcription; mostly names of leather gear); Hu ding 曶鼎 and Duo You ding 多友鼎 (one open transcription each; Hu ding also damaged); Zhen yi / Xun yi 㑇匜 (no open transcription
found, though the plan names it); the bells of Su of Jin 晉侯穌編鐘 (one, rated 25%); Li gui 利簋, Tian Wang gui 天亡簋, Yu gui 遹簋 (under 100 graphs).

## Base, controls, tools
- **Zhouyi (rank 1):** Kanripo KR1a0001 (the TLS text), CC BY-SA 4.0; compared by script with three old editions in Kanripo (Wang Bi's, Li Dingzuo's *Zhouyi jijie*, Zhu Xi's *Benyi*): 42 clauses with a real variant, shown by `lines`.
  Our clause division (`REDIVIDE` in the tool) departs from the TLS text in 51 statements, never in a graph. 51.5 意 stands against 億 in all three.
- **Bronzes (rank 1):** `2-…/consensus.txt`, our consensus transcription in interpreted (modern) graphs, from **W** (zh.wikisource; zh.wikipedia for XJ) and **B** (BIRD, Hua et al. 2025, MIT / Apache 2.0, after the CASS corpus). Every difference is listed by script in `bronzes-base.tsv`. The number of graphs of each text
  equals the number the Wikisource and Wikipedia pages give for the vessel wherever they give one (291, 284, 198, 207, 290, 350, 124, 133, 111; the Mao Gong ding 497–500; the Bell 123 against our 122). Not a critical edition: no rubbing was read graph by graph.
- **Rank 2:** Unihan, Wiktionary, usage (`conc`, with BIRD's 806 inscriptions); **rank 4:** the three commentaries; **control after drafting:** Legge 1882 (PD). For the bronzes there is no open translation into a Western language; zh.wikipedia has a free rendering of the Mao Gong ding into modern Chinese (CC BY-SA), named in its notes.
- **Not used:** the excavated Zhouyi (Shanghai Museum, Mawangdui, Fuyang): no open source; Rutt, Shaughnessy, Kunst and the other modern translations: ©.
- **Tool:** `zhou_tools.py` (its docstring is the manual). **Renderings:** `renderings.md`, meant to be reused by every later Chinese corpus: the grammar mapping (§1), the general terms (§5), the transcription (§6), the reserved words (§7).
- **Briefs:** `translator-brief.md`, `reviewer-brief.md`. **Parallels:** `build_parallels_index.py` → `parallels-index.md`.

## Reading order
The Da Yu ding (why Shang fell), the He zun (the state in the middle), then the Zhouyi's first hexagrams beside them; the San shi pan for a boundary walked and sworn; the Mao Gong ding for a frightened king.

## Status
First draft complete (2026-12-23), every line independently reviewed: R1 and R2 (the Zhouyi), R3 and R4 (the bronzes; R4 blind), and a consistency pass over the whole Zhouyi (R5); not yet reviewed by the user. `zhou_tools.py verify all --strict`: 0 problems. Report: `../reports/round-11/run-6.md`.

## Key findings
- **The Zhouyi asks what will happen, not what is right.** Read by its own usage, its fixed words are an offering (亨), a question to the oracle (貞), luck and harm (吉, 凶, 咎): no guilt, no cosmology. The moral book is the Wings' work.
- **One sign, two verdicts:** by rank or sex (20.1, 23.6, 32.5, 33.4). It speaks to people who set up lords, march and marry; the commoner is told not to act.
- **What is lost comes back by itself** (24.0, 38.1, 51.2, 63.2): the advice is often not to chase.
- **The mandate is a thing one holds, and drops** (DY 15): Shang's fall through drink is the victor's word in a speech of appointment, and the first gift in the same speech is ale.
- **The king is afraid** (MG 14–20, 37): the same Heaven that "does not weary" turns to autumn; he fears for his dead as much as for the state.
- **中國 in the He zun** is a place that King Wu points to, "this one in the centre", not the name of a state.
- **Land is walked** (W5, SP): the boundary is trodden, marked and sworn to; the word is the "treading" of hexagram 10.
- **The Bible:** eleven parallels, all shared motifs, none a source (`parallels-index.md`).
