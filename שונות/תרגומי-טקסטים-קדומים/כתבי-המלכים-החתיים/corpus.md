# Corpus: the writings of the Hittite kings → Hebrew (`כתבי-המלכים-החתיים/`)

Read `../translation-guidelines.md` first, then this file, `renderings.md`, `translator-brief--kings.md` and the project's `project.md`.

## Goal
The Hittite kings in their own voice: the first historical writing in an Indo-European language, and some of the first anywhere to argue, remember and
regret. Part I (Round 12 run 3, 2026-12-23) runs from Anitta to the Apology of Ḫattušili III. **Part II** (a later round) can take the texts that HPM's own
section "Historische Texte" has in open critical editions (`../sources/HPM/README.md`: CTH 63, 72, 82–86, 90, 101) and the annals of Muršili II if an
open edition appears; it adds its keys to `KINGS_KEYS` in `../tools/hittite_tools.py` and its rows to `renderings.md`.

## The texts
| # | Project folder | Text (key) | Date | Base |
|---|---|---|---|---|
| 1 | `1-אניתה/` | The text of Anitta, king of Kuššara (AT, CTH 1), 79 lines | events 18th c., tablet 16th c. BCE | our composite (TLHdig 0.3) |
| 2 | `2-ימי-חתושילי-הראשון/` | The Annals of Ḫattušili I (HA, CTH 4), 153; his Testament (HT, CTH 6), 158; the Palace Chronicle (PC, CTH 8), 121 | 17th–16th c. BCE, copies later | our composites; Akkadian versions of HA and HT |
| 3 | `3-הצהרת-תליפינו/` | The Proclamation of Telipinu (TP, CTH 19), 241 | c. 1500 BCE, copies 13th c. | our composite; Akkadian version |
| 4 | `4-האפולוגיה-של-חתושילי-השלישי/` | The Apology of Ḫattušili III (AH, CTH 81), 377 clauses | 13th c. BCE | HPM (G. Stivala, CC BY-SA) |

## Shared conventions
- The Hittite tables (names, gates, formulas, traps) of the law, ritual, myth and prayer corpora, and `renderings.md` here, are read by
  `../tools/hittite_tools.py` for these keys. The danger and the method: `renderings.md` G0 (Samuel and Kings).
- `[ ]` in our composites = lost in every copy; the tag `{אכדית}` / `{אכדית: …}` = the words come from the Akkadian version.
- Parallels index: each project's in its `project.md`, merged in `parallels-index.md` by verse (`build_parallels_index.py`).

## Status
| # | Project | Status |
|---|---|---|
| 1 | `1-אניתה/` (AT 79) | **Complete (first draft)** 2026-12-23 (Round 12 run 3); independently reviewed |
| 2 | `2-ימי-חתושילי-הראשון/` (HA 153, HT 158, PC 121) | same |
| 3 | `3-הצהרת-תליפינו/` (TP 241) | same; the reading is ours (no open modern translation), as in projects 1 and 2 |
| 4 | `4-האפולוגיה-של-חתושילי-השלישי/` (AH 377) | same; checked against HPM's German |

1,129 entries, two translators, four independent reviewers (303 lines changed), 181 parallels rows, print stubs. Report: `../reports/round-12/run-3.md`. Verify: `python3 -I -B tools/hittite_tools.py verify AT HA HT PC TP AH --strict`.
