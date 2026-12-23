# Project 4: the two elegies of Lu-diĝira (ETCSL 5.5.2, 5.5.3)

The translators' and reviewers' brief: `../../reports/round-12/run-2--translator-brief.md`.

## Scope
Two poems on one Old Babylonian tablet (Pushkin Museum) in the mouth of Lu-diĝira, whose message to his mother is in `../3-מכתבים/`:
- **NAN**, on the death of his father Nannaya: **102 of 112 entries**; left out by the measured rule (`../../tools/sux_companions.py damage`): 42–46 and 58–62;
- **NAW**, on the death of his wife Nawirtum: all **66 entries**.

## Base text
- ETCSL 5.5.2 / 5.5.3 (`../../sources/ETCSL/5.5.2--Elegy-on-the-death-of-Nannaya/`, `…/5.5.3--Elegy-on-the-death-of-Nawirtum/`, CC BY-NC-SA 3.0; TEI from the OTA bulk corpus). ETCSL's own lemmas stand in the TEI.
- **No ORACC** (unreachable from the cloud on 2026-12-23): no morphology; every verbal chain is our own analysis ("ניתוח שלנו").
- Rank 3: ETCSL's English (`translation.md`), read only after our own reading.
- Not available: Kramer 1960 (*Two Elegies on a Pushkin Museum Tablet*), © and not owned.

## Tools
`python3 -I -B ../../tools/sux_companions.py data|tr|rel|src|heb|lexmap …` (reading); `python3 -I ../kol_tools.py verify ELE [--strict]`, `build ELE`.

## Line numbering
ETCSL's numbers, each poem its own. Files: `annotated-NAN.rtl.md`, `annotated-NAW.rtl.md`.

## Decisions

## Progress
- 2026-12-23: base secured, skeleton generated, tools and brief ready (the coordinator, Round 12 run 2).

(The parallels: `../parallels-index.md`, generated from the **הקבלה** bullets.)
