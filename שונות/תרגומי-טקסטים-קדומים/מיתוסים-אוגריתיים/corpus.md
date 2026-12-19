# Corpus: the Ugaritic myths (`מיתוסים-אוגריתיים/`)

Created 2026-10-23 by Round 4, run 1 (`../curated-translation-candidates.md`, "Round 4 plan"; the world list
`../curated-translation-candidates--world.md`, Tier 1 #1 and §5A). **The folder's first non-Mesopotamian corpus, and its
first Ugaritic.** It holds the mythological texts of Ugarit (Ras Shamra, on the Syrian coast; tablets of the late 13th
century BCE): the Baal Cycle, copied by the scribe Ilimilku, and the short myths, hymns and charms. Later candidates in
the same language ("Ugarit II": Aqhat, the Rephaim texts, Kirta; "Ugarit III": the ritual texts; the letters) would join
it, after checking Göttingen's EUPT edition.

## Why these texts (both purposes, guidelines §1)

- **The Bible.** Ugarit is the closest literature to the Bible's own: the same poetic pairs, the same divine names (El,
  Baal, Anat, Athirat / Asherah, Resheph, Dagan, Yam, Mot), and the monsters of the sea that Gen 1:21 makes into
  creatures: *tnn* (`תַּנִּין`), *ltn* (`לִוְיָתָן`), the twisting *bṯn* (Isa 27:1). The commentary is writing Gen 1:20–23
  now. Beyond the fifth day: Baal's window in the clouds and the "windows of the sky" (Gen 7:11, 8:2), El at the source of
  the two rivers (Gen 2:10), the seventy sons of Athirat (Gen 10; Deut 32:8), El drunk and carried home (Gen 9:20–27),
  the mourning rites the Torah forbids (Lev 19:27–28; Deut 14:1), Rapiʾu in Ashtaroth and Edrei (Deut 1:4, 3:11), Ex 15's
  mountain of inheritance.
- **The ancient mind.** How a Levantine city imagined the rain and its absence (Baal's death and return), kingship won
  and a palace built, the old father-god and the young king, a fierce maiden goddess, death as a throat that is never
  full; the feast, the drunken god, the haggling over a bride-price, a mare's plea for her bitten foal, the dead kings
  invited to drink.

## The texts

| Project | Text | Base text | Lines | Status |
|---|---|---|---|---|
| `1-מחזור-בעל/` | **The Baal Cycle**, KTU 1.1–1.6 (Ilimilku's six tablets; the order of 1.1–1.2 is debated) | CUC v0.2.8 (KTU³), `../sources/CUC/` | 1,372 (1.1 118, 1.2 132, 1.3 258, 1.4 447, 1.5 172, 1.6 245) | **first draft, 2026-10-23** (Round 4 run 1; three passes, `ugarit_tools.py verify --strict`) |
| `2-מיתוסים-ולחשים/` | **The short myths and charms**: KTU 1.23 (Šaḥar and Šalim), 1.24 (Nikkal and Yarikh), 1.114 (El's banquet), 1.100 and 1.107 (the serpent charms), 1.108 (Rapiʾu, king of eternity), 1.82 and 1.83 (charms against the serpent and the *tnn*) | CUC v0.2.8 | 377 (1.23 76, 1.24 50, 1.114 31, 1.100 79, 1.107 54, 1.108 27, 1.82 43, 1.83 17) | **first draft, 2026-10-23** (Round 4 run 1) |
| `3-תיק-היום-החמישי/` | **The fifth-day dossier** (Gen 1:20–23): short excerpts from the other cultures (world list §5A), each from its own language | per excerpt (see its `project.md`) | 100 (six excerpts: Egyptian, Greek, Hittite, Vedic, Old Norse, Old Japanese) | **first draft, 2026-10-23** (`dossier_tools.py verify --strict`) |
| `4-אקהת/` | **The Aqhat epic**, KTU 1.17–1.19 (Danel's son, Anat's bow, the eagles; Ilimilku) | CUC v0.2.8 (KTU³); EUPT not out yet | 489 (1.17 189, 1.18 76, 1.19 224) | **first draft, 2026-10-31** (Round 5 run 3; three passes + an independent fidelity review) |
| `5-כרתא/` | **The Kirta epic**, KTU 1.14–1.16 (the king without heirs, the campaign for Ḥurriya, the vow, the illness, Yaṣṣib) | **EUPT 2025** (Göttingen, CC BY-SA; rank 1 for readings, `../sources/EUPT/`) on CUC's line skeleton | 703 (1.14 300, 1.15 136, 1.16 267) | **first draft, 2026-10-31** (Round 5 run 3; reviewed) |
| `6-הרפאים/` | **The Rephaim texts** KTU 1.20–1.22 and the royal funerary liturgy KTU 1.161 | CUC v0.2.8 | 131 (1.20 23, 1.21 14, 1.22 60, 1.161 34) | **first draft, 2026-10-31** (Round 5 run 3; reviewed) |
| `7-טקסים/` | **Rituals**: KTU 1.40 (atonement / purification of the city), 1.119 (a month's sacrifices and the prayer for a besieged city), 1.39 (a sacrifice list) | CUC v0.2.8 | 101 (1.40 43, 1.119 36, 1.39 22) | **first draft, 2026-10-31** (Round 5 run 3; reviewed) |
| `8-ניחוש-ורפואת-סוסים/` | **Divination and horse medicine**: KTU 1.85 (+ its copies 1.71, 1.72), 1.103, 1.140, 1.163, 1.78, 1.86, 1.127 | CUC v0.2.8 | 264 | **first draft, 2026-12-18** (Round 9 run 5; reviewed) |
| `9-מכתבים/` | **The letters**: 51 of KTU 2 (≥ 6 lines, ≤ 20% heavily lost; list in its `project.md`) | CUC v0.2.8 | 1,030 | **first draft, 2026-12-18/19** (Round 9 run 5; reviewed) |

## How the parts relate

The Baal Cycle tells how Baal, the storm god, became king: his fight with Yam (Sea) / Nahar (River) (1.1–1.2), Anat's
feast, slaughter and boast of the monsters she smote (1.3), the building of his palace with its window (1.3–1.4), his
descent into the throat of Mot (Death) and the mourning of El and Anat (1.4 VIII–1.5), Anat's destruction of Mot, Baal's
return and the last fight (1.6), and a hymn to Šapšu with the sea monsters (1.6 VI). The short texts share its gods,
formulas and epithets (El's banquet, the *tnn* charms, the "birds of heaven and fish of the sea" of 1.23). Reading order:
1.1 → 1.6, then the short texts; for the fifth day: 1.3 III 38–46, 1.5 I 1–8, 1.6 VI 44–53, 1.83, 1.82, 1.23:58–64.

## Tools and files

- `ugarit_tools.py` (in this folder): `units`, `data`, `fill`, `pars`, `lex`, `dulat`, `eupt` (Kirta), `verify [--strict]`, `build`,
  `grep [--all]`, `gates`, `selftest`. It reads CUC through `../tools/cuc2md.py` (the converter from CUC's Text-Fabric
  dataset). See its docstring and `../tools.md`.
- `renderings.md` binds every translator; `translator-brief--ugaritic.md` is the common brief.
- `parallels-index.md`: generated from the annotated **הקבלה** bullets by `build_parallels_index.py`.

## Round 5 run 3 (2026-10-31): the epics and the rituals

Read after the cycle: Aqhat (1.17 → 1.19), then the Rephaim texts (1.20–1.22: Danel again, inviting the dead kings),
then 1.161 (the Rephaim in the royal cult); Kirta (1.14 → 1.16) stands alone (its scribe is Ilimilku too); the rituals
show the cult the myths presuppose. **Left for later:** the rest of 1.39–1.148 (1.41 / 1.87 the month of the first wine,
1.43, 1.46 …), the letters, the other Rephaim-related texts (1.113 the king list); EUPT's editions of Aqhat and the
Rephaim when they appear (re-check the readings then).


## Round 9 run 5 (2026-12-18/19): the corpus completed

Project 2 + nine myths, hymns and charms (KTU 1.92, 1.101, 1.133, 1.96, 1.169, 1.124, 1.65, 1.93, 1.179; 202 lines: every
mythic and magical tablet CUC holds); project 7 + twenty rituals (1.41 + 1.87, 1.43, 1.46, 1.104–1.106, 1.109, 1.111,
1.112, 1.115, 1.130, 1.132, 1.162, 1.164, 1.168, 1.173, 1.175, 1.90, 1.91; 573); new project 8 (divination and horse
medicine, 264); new project 9 (51 letters, 1,030). Renderings §13; report `../reports/round-9/run-5.md`. **Left:**
the other 54 KTU 2 tablets (short or broken), the administrative texts (KTU 4), 1.10–1.13 and 1.145 (not in CUC); EUPT's
editions of the epics when they appear.
