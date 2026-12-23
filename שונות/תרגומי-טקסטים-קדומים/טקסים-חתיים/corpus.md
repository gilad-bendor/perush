# Corpus: Hittite rites → Hebrew (`טקסים-חתיים/`)

Read `../translation-guidelines.md` first, then this file, then `renderings.md` here and the Hittite tables of
`../חוקים-ובריתות/renderings.md` (§7, §H2–§H9), the translator brief `../חוקים-ובריתות/translator-brief--hittite.md`,
and the project's `project.md`.

**Renamed 2026-12-23** (Round 11 run 4) from `טקסי-שילוח-וטיהור/` ("rites of sending away and purification"): the corpus now holds
the Hittites' rites of kingship, of the dead, of the deep gods and the oracle too. Projects 2–5 have their own tables
(`renderings--kingship-and-dead.md`) and brief (`translator-brief--kingship-and-dead.md`).

## Goal
The rites that remove evil from a person, a camp, a house or a land by loading it on a carrier and sending it away, or
by purifying with blood, water and substitutes: the ancient world's answers to the question of Lev 14 and 16 (the goat
for Azazel, the released bird) and Lev 4, 8, 12, 15 (purification). Founded 2026-10-24 (Round 4 run 6) with the Hittite
elimination rituals; the place for the later dossier of world list §5E (`../curated-translation-candidates--world.md`:
Ebla ARET 11, KTU 1.40, the Kizzuwatna blood rites, the Norito Ōharae, the Iguvine Tables …) and for Muršili's Plague
Prayers if a later round wants them beside the rites.

## The texts
| # | Project folder | Text | Language, date | Relation to the Torah |
|---|---|---|---|---|
| 1 | `1-טקסי-השילוח-החתיים/` | The elimination rituals of **Ašḫella** (CTH 394), **Uḫḫamuwa** (CTH 410), **Puliša** (CTH 407), **Ambazzi** (CTH 391.1–2) | Hittite with Luwian words; Arzawa / Kizzuwatna traditions, NS copies (14th–13th c. BCE) | Lev 16:8–10, 20–22 (Azazel); Lev 14:4–7; 1 Sam 6; Zech 5:5–11 |
| 2 | `2-טקסי-המלוכה-הקדומים/` | The four rituals for the royal couple (RC, CTH 416); the palace-building ritual (PB, CTH 414.1) | Old Hittite, 17th–16th c. BCE | Lev 14, 16; the royal psalms |
| 3 | `3-טקסי-המתים-של-המלכים/` | The royal funerary ritual *šalliš waštaiš* (D1, D8, D10, D12, CTH 450); the bones (BT, 451); the Journey of the Soul (JS, 457.7) | Hittite, older roots, NS copies | 1 Sam 31; Amos 6; Jer 9, 16; Isa 14 |
| 4 | `4-האלים-הקדמונים-ואלת-הלילה/` | The primeval gods (DG, CTH 446); the new temple of the Deity of the Night (NG, CTH 481) | Middle Hittite, Kizzuwatna | 1 Sam 28; Lev 14:33–53; Exod 29; Ezek 43 |
| 5 | `5-כעס-האל-ונדרי-המלכה/` | The oracle inquiry on the deity of Arušna (OA, CTH 566); dreams and vows of the royal couple (QV, CTH 584) | Hittite, 13th c. BCE | 1 Sam 14; 2 Sam 21; Gen 28; 1 Sam 1 |

## Shared conventions
- The Hittite language tables (names, gates, formulas, traps) are shared with the law corpus and read by
  `../tools/hittite_tools.py` from both renderings files; this folder's `renderings.md` adds the ritual terms (§R1) and
  the ritual names (§H2).
- The danger and the method: `renderings.md` (intro). The Lev 14 / 16 words are gated to their real Hittite counterparts
  or reserved; the comparison lives in the apparatus.
- Parallels index: each project's in its `project.md`, merged here in `parallels-index.md` by Bible verse.

## Status
| # | Project | Status |
|---|---|---|
| 1 | `1-טקסי-השילוח-החתיים/` (AS 109, UH 33, PU 56, AM 260, AM2 23 clauses) | **Complete** 2026-10-30 (Round 4 run 6 sub 4): drafted by one Opus translator in four parts, three review passes, intros, built (`translation.rtl.md`), 102 parallels rows, print stub `../הדפסה/טקסים-חתיים/1-טקסי-השילוח-החתיים.rtl.md`. |

| 2 | `2-טקסי-המלוכה-הקדומים/` (RC 268, PB 224) | **Complete (first draft)** 2026-12-23 (Round 11 run 4) |
| 3 | `3-טקסי-המתים-של-המלכים/` (D1 170, D8 139, D10 62, D12 271, BT 25, JS 132) | same |
| 4 | `4-האלים-הקדמונים-ואלת-הלילה/` (DG 255, NG 255) | same; our reading, no modern translation to check against |
| 5 | `5-כעס-האל-ונדרי-המלכה/` (OA 486, QV 402) | same; QV is our reading |

Projects 2–5: 2,689 entries, four translators, four independent reviewers (314 lines changed), 171 parallels rows, print stubs. Report: `../reports/round-11/run-4.md`.

The corpus tool is `../tools/hittite_tools.py` (keys AS, UH, PU, AM, AM2; RC, PB; D1, D8, D10, D12, BT, JS; DG, NG; OA, QV); the parallels index is built by
`build_parallels_index.py` here (it also writes each text's "Part <KEY>: parallels index" into the project's `project.md`).
