# הבודהיזם הקדום – early Buddhism (corpus)

The folder's first Pali corpus (Round 13 run 3, 2026-12-25; plan row PA1 in `../translation-program.md`, candidates iran-india-19 and -20 in `../curation-surveys/program-2026-11/region--iran-india.md`). It is meant to take the plan's other Pali verse texts, the Sutta Nipāta (PA2, PA3) and the Therīgāthā (PA4), as further projects.

| # | Project | Text | Size |
|---|---|---|---|
| 1 | `1-דהמפדה/` | **The Dhammapada, whole**: 423 verses in 26 chapters (keys D1–D26) | 885 lines (half-verses), 1,769 pādas |

The sayings were transmitted by memory; the plan dates the collection to about the 3rd century BCE (sayings older), its writing down to the 1st century BCE in Sri Lanka, the Pali manuscripts to the 18th–19th centuries CE. Sister collections stand beside it: a Gāndhārī one on birch bark (1st–2nd century CE), the Patna Dharmapada and the Sanskrit Udānavarga.

## Base, controls, tools
- **Base (rank 1):** SuttaCentral's *bilara-data*, branch `published`, the Mahāsaṅgīti edition of the Pali (CC0), `../sources/SuttaCentral/`. Left out, by script: the commentary's story titles, the chapter colophons, the closing index with its count of chapters and verses (423:7–57), and 416, which the edition prints twice because the commentary has two stories for it.
- **Control:** the critical edition of the Pali Text Society (O. von Hinüber and K. R. Norman, 1995) in GRETIL's e-text (CC BY-SA 4.0). Every reading that is more than spelling is shown at its line (147 lines). It has the same 423 verses; it cuts 143–144 and 375–376 elsewhere. GRETIL's Sri Lankan text counts otherwise because it splits verses.
- **Rank 2:** the Digital Pali Dictionary (CC BY-NC-SA 4.0), which knows the inflected forms: `../sources/DPD/dhp-lexicon.tsv` holds our text's words; the PTS Pali–English Dictionary (1921–25), local. **The sister texts:** Udānavarga (GRETIL, CC BY-NC-SA), Gāndhārī and Patna (local copies).
- **Rank 4:** the old Pali commentary's word glosses (`pali_tools.py comm`; local): centuries younger than the verses, named wherever it is used; its stories are not.
- **Rank 3, after drafting:** Sujato, Suddhāso (both CC0); rank 5 Müller 1881 (public domain).
- **Tool:** `pali_tools.py`. **Renderings:** `renderings.md`; its §3 is the table of shared Indian words for the corpora after this one. **Briefs:** `translator-brief.md`, `reviewer-brief.md`.

## Reading order
The book has no story. A reader who wants its range first: chapters 1–2, 8, 11, 13, 24, 26.

## Status
First draft complete (2026-12-25), every line read blind by an independent reviewer (R1: D1–D13, R2: D14–D26) and then by a last reader of the Hebrew; not yet reviewed by the user. `pali_tools.py verify all --strict`: 0 problems. Report: `../reports/round-13/run-3.md`.

## Key findings
In `parallels-index.md`: the ancient mind first, then the Bible.
