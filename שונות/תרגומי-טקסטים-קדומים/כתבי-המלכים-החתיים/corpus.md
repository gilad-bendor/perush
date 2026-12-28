# Corpus: the writings of the Hittite kings → Hebrew (`כתבי-המלכים-החתיים/`)

Read `../translation-guidelines.md` first, then this file, `renderings.md`, `translator-brief--kings.md` and the project's `project.md`.

## Goal
The Hittite kings in their own voice: the first historical writing in an Indo-European language, and some of the first anywhere to argue, remember and
regret. Part I (Round 12 run 3, 2026-12-23) runs from Anitta to the Apology of Ḫattušili III. **Part II** (Round 16 run 4, 2026-12-28) is Muršili II and his
father Šuppiluliuma I: the Ten-Year Annals, the queen's case, the lost speech, the Deeds. **A later part** can take what HPM's section "Historische Texte" has
in open editions (`../sources/HPM/README.md`: CTH 63, 72, 82–86, 90, 101) and Muršili's Comprehensive Annals (CTH 61.II, in TLHdig, no composite yet); it adds
its keys to `KINGS_KEYS` in `../tools/hittite_tools.py` and its rows to `renderings.md`.

## The texts
| # | Project folder | Text (key) | Date | Base |
|---|---|---|---|---|
| 1 | `1-אניתה/` | The text of Anitta, king of Kuššara (AT, CTH 1), 79 lines | events 18th c., tablet 16th c. BCE | our composite (TLHdig 0.3) |
| 2 | `2-ימי-חתושילי-הראשון/` | The Annals of Ḫattušili I (HA, CTH 4), 153; his Testament (HT, CTH 6), 158; the Palace Chronicle (PC, CTH 8), 121 | 17th–16th c. BCE, copies later | our composites; Akkadian versions of HA and HT |
| 3 | `3-הצהרת-תליפינו/` | The Proclamation of Telipinu (TP, CTH 19), 241 | c. 1500 BCE, copies 13th c. | our composite; Akkadian version |
| 4 | `4-האפולוגיה-של-חתושילי-השלישי/` | The Apology of Ḫattušili III (AH, CTH 81), 377 clauses | 13th c. BCE | HPM (G. Stivala, CC BY-SA) |
| 5 | `5-דברי-עשר-השנים-של-מורשילי/` | The Ten-Year Annals of Muršili II (TY, CTH 61.I), 286 lines | late 14th c. BCE | our composite (TLHdig 0.3) |
| 6 | `6-מורשילי-המלכה-והדיבור-שהתמעט/` | Muršili and the queen, the Tawananna (TW, CTH 70), 171 lines; the ritual after his speech "grew small" (SP, CTH 486), 79 clauses | late 14th c. BCE | TW our composite; SP HPM (S. Görke, CC BY-SA) |
| 7 | `7-מעשי-שופילוליומה/` | The Deeds of Šuppiluliuma I, written under Muršili (DS, CTH 40), 378 lines in 31 paragraphs: the connected passages only | late 14th c. BCE | our composite (TLHdig 0.3) |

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
| 5 | `5-דברי-עשר-השנים-של-מורשילי/` (TY 286) | **Complete (first draft)** 2026-12-28 (Round 16 run 4); reviewed after a blind reading, then read as Hebrew alone; no open modern translation |
| 6 | `6-מורשילי-המלכה-והדיבור-שהתמעט/` (TW 171, SP 79) | same; SP checked against HPM's German |
| 7 | `7-מעשי-שופילוליומה/` (DS 378) | same; the passages that pass the measured rule (its `project.md`) |

Part I: 1,129 entries, two translators, four independent reviewers (303 lines changed). Report: `../reports/round-12/run-3.md`.
Part II: 914 entries, drafted by the coordinator, three blind reviewers (248 lines changed), a last reader of the Hebrew alone (54), a second reader of the changed lines (10). Report: `../reports/round-16/run-4.md`.
Together 2,043 entries, 222 parallels rows, print stubs. Verify: `python3 -I -B tools/hittite_tools.py verify AT HA HT PC TP AH TY TW SP DS --strict`.
