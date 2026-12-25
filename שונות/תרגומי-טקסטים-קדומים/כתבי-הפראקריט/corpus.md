# כתבי הפראקריט – the Prakrit writings (corpus)

The folder's first Prakrit corpus (Round 13 run 6, 2026-12-25; plan row PR1 in `../translation-program.md`, candidate iran-india-23 in `../curation-surveys/program-2026-11/region--iran-india.md`). It is meant to take the plan's other Prakrit texts, Hāla's *Sattasaī* (PR3) and perhaps Aśoka's edicts (PR2), as further projects.

| # | Project | Text | Size |
|---|---|---|---|
| 1 | `1-אצאראנגה-ספר-א/` | **The Ācārāṅga (Āyāraṅga), Book I, whole**: the *Bambhacerāiṃ*, the oldest text of the Jains; eight lectures (the seventh is lost), keys A1–A6, A8, A9 | 1,554 entries (221 of them refrains that the edition abbreviates, spelled out) |

The plan dates the content to about the 4th–3rd century BCE; it was handed on by memory, written down at Valabhī in the 5th century CE, and the manuscripts are of the 2nd millennium.

## Base, controls, tools
- **Base (rank 1):** W. Schubring's critical edition (Leipzig 1910) in the e-text of Y. Ousaka and M. Yamazaki on GRETIL ("for reference purposes only": local). Its conversion had lost every `ṭṭ`, several `ṇ` and `ṇṭ`, and the ends of three verses (8.8.20, 8.8.23, 9.4.11): repaired from the page images of the printed edition, all 44 text pages compared. `prakrit_tools.py base` rebuilds the local table from GRETIL's file and `1-…/base-build.tsv`.
- **The refrains:** where the edition says "as at 2,7, with *udaya* for *puḍhavi*", the base spells the passage out, by script; such an entry names its first copy.
- **Rank 2:** Schubring's own glossary (transcribed from the page images, local), Sheth's Prakrit–Hindi dictionary, Pischel's grammar, Monier-Williams through the Sanskrit. **Rank 3, after drafting:** Schubring's German (1926), Jacobi's English (1884, by the late commentaries).
- **Renderings:** `renderings.md`. **Briefs:** `translator-brief.md`, `reviewer-brief.md`.

## Status
See `1-אצאראנגה-ספר-א/project.md` and `../reports/round-13/run-6.md`.
