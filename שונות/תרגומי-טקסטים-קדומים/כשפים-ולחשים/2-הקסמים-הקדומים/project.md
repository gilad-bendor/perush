# Project 2: the pre-canonical Akkadian incantations (Round 12 run 6, 2026-12-23)

The oldest Akkadian magic outside the canon: Old Akkadian (AN11), Old Assyrian (BR5, BR7, LM3, LM4, EE1, GA5, FH2, FH3) and Old Babylonian
(the rest), about 2300–1600 BCE. Candidate akkad-04 (`../../curation-surveys/program-2026-11/region--akkad.md`), run AK4.

## Scope and selection
**Source:** every node of SEAL's "Incantations" (taxonomy term 74, 470 nodes, read 2026-12-23) that SEAL files under Archaic / Old Akkadian / Ebla,
Old Assyrian or Old Babylonian: 215. The 17 love incantations are not repeated here: the well-preserved ones stand in
`../../קולות-היום-יום/1-שירי-אהבה/` (LAOS 4). *Mama* and the diviner's prayers stand in `../../הימנונות-ותפילות-אכדיים/`. Left: 198 nodes, 28 of them without a transliteration.

**The rule** (`incant_tools.py select`; a word counts as readable when more of its signs stand outside `[ ]` than inside or lost): **at least 20 readable words,
at least 70 % of the words readable, at least half of them Akkadian** (in a bilingual the Akkadian lines are measured). It keeps **92 texts, 1,630 lines**.

**Left out**
- **No transliteration on SEAL (28):** the Ebla incantations (ARET 5; Krebernik 1996; Bonechi / Durand 1992), MAD 1 186, 6N-105, NBC 11470, SANER 9 77, OECT 15 260, LB 1002, and two
  that would have qualified: CUSAS 32 56 (English only) and **TIM 9 65 // 66a, the great snake incantation** (English only; CDLI has no ATF).
- **Mostly not Akkadian (3):** YOS 11 67a // NABU 2019/43a, YOS 11 9a, CUSAS 32 25b.
- **Near misses (28; readable words, share):** CUSAS 32 7g // 8c, evil eye (60, 68 %); CT 44 32(+)33 (56, 64 %); Fs. de Meyer 87 (52, 68 %); ZA 75 198ff.g, anger (46, 60 %); Fs. Hirsch 427, Old Assyrian,
  a black dog (41, 60 %); AMD 1 247 fig. 12 (40, 63 %); Elamica 10 65ff. (39, 62 %); RA 88 161a (38, 66 %); YOS 11 13 (36, 67 %); OECT 11 4 (32, 62 %); CUSAS 32 32b (23, 66 %); and, too short:
  AMD 1 286a (19), VS 17 4 (19), BiOr 75 15f. (18), CT 42 6e (18), AMD 1 287b (18), VS 17 9 (18), BiOr 11 pl. II fig. 2 (17), TIM 9 73b (17), CUSAS 32 24a (17), NATN 917 (16), YOS 11 69c (16), CUSAS 10 19 (16), YOS 11 12d (16),
  YOS 11 17 (15), BiOr 11 pl. II fig. 1 (15), ZA 71 62c (15), CUSAS 32 30a (15).
- **Too short (35) or too damaged (12):** the rest; among the damaged CUSAS 32 21l (54 %), 27a (59 %), 49 (57 %).

## Base text and line numbers
SEAL (© HUJI; git-ignored: `../../sources/SEAL/Incantations--pre-canonical/`, `node-<N>.html` / `.md`; `base/<TEXT>/base.tsv` by `incant_tools.py base`). Labels: `<TEXT>.<SEAL's label>`; the text's code is its
theme and its place in it (`TEXTS` in `incant_tools.py` gives the SEAL node). Labels of a lost number: `xa`, `xb`. `A: … ‖ B: …` two witnesses; `Sumerian ‖ Akkadian` in a bilingual (FH1, GA4, AN6, BR8). SEAL has no
English for GA11, DS14, SC3, SC4, SN3, AN12: there the reading is ours alone.

| Key | Theme | Texts | Lines |
|---|---|---|---|
| BR | birth | 8 | 183 |
| BB | the crying baby | 5 | 90 |
| LM | Lamaštu and the spirit-maiden | 6 | 129 |
| EE | the evil eye | 4 | 90 |
| DG | the biting dog | 7 | 92 |
| SC | the scorpion | 10 | 140 |
| SN | the snake | 3 | 46 |
| WM | flies, worms, leeches | 6 | 74 |
| GA | the heart and the belly | 12 | 211 |
| DS | diseases and demons | 14 | 281 |
| FH | field, herd and house | 5 | 62 |
| AN | anger, the trial, the witch, the speaker's power | 12 | 232 |

## Progress
- 2026-12-23: sources, selection, tool, renderings §12, brief, skeletons.

## Decisions

## Proposals

## Key findings

## Review

## Parallels index
