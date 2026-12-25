# Project 3: Bīt mēseri, "the house of enclosure" (Round 14 run 5, 2026-12-25; key BM)

An exorcist's night rite that surrounds a sick man's house and bed with figures (sages of wood and clay, gods at the gate, dogs, a goat) and speaks to each of them.
Candidate akkad-05 (`../../curation-surveys/program-2026-11/region--akkad.md`), run AK7. The renderings: `../renderings.md` §13.

## Base text: our composite
**eBL withdrew its edition** (`Mag/4/1`) between 2026-11-02, when it showed 727 lines in three chapters, and 2026-12-25 (`chapters: []`, every chapter address 404). The single tablets are still public in its
Fragmentarium, so `composite.tsv` (label, text, tablets with their lines, the line of the series where a tablet or an old edition gives it) is **ours**, made by hand from them. The rules stand in `../rites_base.py`:
1. a line's wording is the best preserved tablet's; a word it lost comes from another tablet of the same line;
2. a word stands in `[ ]` only when no named tablet keeps at least a third of its signs; what stands there is the restoration of eBL's transliterations; `[...]` is a loss nobody fills;
3. a bilingual line is one entry, `Sumerian ‖ Akkadian`;
4. a text is taken when at least half its lines are readable (`rites_base.py measure`).
`rites_base.py check`: every unbracketed word stands on a named tablet (0 problems). Labels `BM<text>.<line>` are ours; the literature's numbering (tablet and line of the series) stands beside the line in the translator's data.

**What is missing:** eBL's Figurines text and most of Ritual Tablet A (only Sm.2004, = BM15, is public), and the incantations of which less than half is readable. The order of the texts inside the series is
the tablets' (IM.77046 carries BM5–BM14 one after another); where BM1, BM3 and BM15 stood is not certain.

| Text | Lines | What | Main tablets |
|---|---|---|---|
| BM1 | 16 | the watches of the night, Lugalgirra | Sm.172, BM.36755 |
| BM2 | 73 | "Lugalgirra, firmly founded" | K.2407, K.11198, K.10403 |
| BM3 | 18 | the standards | K.19957, K.2447 |
| BM4 | 11 | the lifted arms | |
| BM5 | 19 | the seven sages, the four of human birth | IM.77046, 1882,0522.559, VAT.13839 |
| BM6 | 12 | the seven days | IM.77046 |
| BM7 | 12 | the seven of tamarisk | |
| BM8 | 8 | the seven standards of gypsum | |
| BM9 | 16 | clay figures | |
| BM10 | 6 | dogs | |
| BM11 | 12 | the goat | |
| BM12 | 14 | the watch of day and night | |
| BM13 | 18 | Nuska in the night | K.7664 |
| BM14 | 27 | the slaughter of the evil | |
| BM15 | 35 | a ritual tablet | Sm.2004 |

**Tablets:** Nineveh and Aššur (Neo-Assyrian), Babylon, Sippar and Uruk (Neo-Babylonian; IM.77046, the largest, from Uruk, is catalogued as Persian). Sources: `../../sources/eBL-fragmentarium/Bit-meseri/`
(git-ignored; `rites_base.py fetch`). **Modern translations on disk:** almost none (`data/BM--modern.txt` of `incant_tools.py data BM`): the reading is ours.

## Progress
- 2026-12-25: composite, tool, renderings §13, brief, skeleton (coordinator).

## Decisions

## Proposals

## Key findings

## Parallels index
