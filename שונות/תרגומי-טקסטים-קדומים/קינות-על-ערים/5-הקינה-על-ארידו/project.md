# Project 5: the Lament for Eridug (ETCSL 2.2.6)

The translators' and reviewers' brief: `../../reports/round-12/run-2--translator-brief.md`.

## Scope
The Nibru version (segments A, B, C) and the version from Urim (UET 6 142; labels `U.A1`…, `U.B1`…): **180 of 191 entries**.
**Left out by the measured rule** (`../../tools/sux_companions.py damage`; the rule stands in its docstring): A75–A80 and C54–C58 (11 lines). ETCSL also counts lost lines: A1–4, A38, and unknown numbers after A99, B15 and U.A14.

## Base text
- ETCSL 2.2.6 (`../../sources/ETCSL/2.2.6--Lament-for-Eridug/`, CC BY-NC-SA 3.0; TEI from the OTA bulk corpus). ETCSL's own lemmas stand in the TEI.
- **No ORACC** (unreachable from the cloud on 2026-12-23): no morphology; every verbal chain is our own analysis ("ניתוח שלנו").
- Rank 3: ETCSL's English (`translation.md`), read only after our own reading.
- Not available: Green 1978 (*The Eridu Lament*, JCS 30), © and not owned.

## Tools
`python3 -I -B ../../tools/sux_companions.py data|tr|rel|src|heb|lexmap …` (reading); `python3 -I ../lament_tools.py verify LER [--strict]`, `build LER`.

## Line numbering
ETCSL's segment letter + number (`A5`); the Urim version with the prefix `U.` (`U.A1`). One file, `annotated.rtl.md`.

## Decisions

## Progress
- 2026-12-23: base secured, skeleton generated, tools and brief ready (the coordinator, Round 12 run 2).

## Parallels index
