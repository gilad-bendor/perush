# Corpus: witchcraft and incantations (`כשפים-ולחשים/`)

Created 2026-10-21/23 by Round 3, run 6 (`curated-translation-candidates.md`, "Round 3 plan"). The corpus holds texts
against witchcraft and the rites of the exorcist: how a Mesopotamian who believed himself bewitched named his fear,
went to law with the witch before the gods, and burned her in effigy. The first text is the great anti-witchcraft
ceremony **Maqlû**; the second (2026-12-23) the **pre-canonical incantations**, the oldest Akkadian magic; three **ritual texts** joined them on 2026-12-25 (Bīt mēseri, Marduk's Address to the Demons, the akītu); later candidates (Udug-ḫul, Šurpu, the CMAwRo rituals, the Lamaštu incantations, Hittite elimination
rituals) would join it.

## Why these texts (both purposes, guidelines §1)

- **The Bible.** Exod 22:17 `מְכַשֵּׁפָה לֹא תְחַיֶּה` names the Akkadian *kaššāptu* with its own cognate; Deut 18:10–11
  lists the practitioners; 2 Kgs 9:22 and Nah 3:4 accuse Jezebel and Nineveh of *kešāfîm*; Isa 47:9–14 mocks Babylon's
  sorceries that the fire will consume; Ezek 13:17–23 attacks the women who "hunt souls"; Lev 14 and 16 purify with
  cedar, sprinkling and a substitute that carries sin away; Num 5 makes words dissolve in water. Maqlû is the fullest
  ancient script of the world those laws forbid.
- **The ancient mind.** Maqlû shows what a Babylonian feared (the neighbour's evil eye, a stolen hem or footprint, an
  image buried with a corpse), how he imagined justice (a night court before the gods, the witch as defendant, the
  sentence executed by fire), and how a body was cleansed and handed back to life at dawn.

## The texts

| Project | Text | Base text | Lines | Status |
|---|---|---|---|---|
| `1-מקלו/` | **Maqlû** ("Burning"), Tablets I–VIII and the Ritual Tablet (Standard Babylonian, 1st millennium BCE; manuscripts from Nineveh, Assur, Huzirina, Sippar, Nippur, Babylon, Uruk) | eBL `Mag/1/1` (ed. T. Abusch, rev. D. Schwemer; translation Abusch): `../sources/eBL/Maqlu-I/` … `Maqlu-RT/` | 1,595 eBL labels (I 152, II 231, III 202, IV 155, V 181, VI 161, VII 198, VIII 133, RT 182) | **done (first draft), 2026-10-23**: all lines, three passes per tablet, verified (`maqlu_tools.py verify --strict`), 567 parallels rows; print stub `../הדפסה/כשפים-ולחשים/1-מקלו.rtl.md` |
| `2-הקסמים-הקדומים/` | **The pre-canonical incantations** (Old Akkadian, Old Assyrian, Old Babylonian, about 2300–1600 BCE): 92 texts in twelve themes – birth, the crying baby, Lamaštu, the evil eye, dogs, scorpions, snakes, flies and worms, the belly, diseases, field and house, anger and the witch | SEAL (`../sources/SEAL/Incantations--pre-canonical/`), selected by script | 1,630 (BR 183, BB 90, LM 129, EE 90, DG 92, SC 140, SN 46, WM 74, GA 211, DS 281, FH 62, AN 232) | **done (first draft), 2026-12-23**: every line independently reviewed after a blind reading; `incant_tools.py verify all --strict`; print stub `../הדפסה/כשפים-ולחשים/2-הקסמים-הקדומים.rtl.md` |
| `3-בית-מסרי/` | **Bīt mēseri** ("house of enclosure"): an exorcist's night rite with figures, the seven sages among them; Akkadian, partly bilingual; Neo-Assyrian to Late Babylonian copies | **our composite** (`composite.tsv`) of the single tablets on eBL, whose edition was withdrawn in 2026: 15 texts, those of which half the lines can be read | 297 | **done (first draft), 2026-12-25**: every line independently reviewed after a blind reading, then a last reader of the Hebrew; print stub |
| `4-פניית-מרדוך-לשדים/` | **Marduk's Address to the Demons**: one long incantation, the god speaks; Standard Babylonian | eBL `L/3/3` (Peterson): `../sources/eBL/Marduks-Address-SB/` | 245 | the same |
| `5-טקס-האכיתו/` | **The akītu**, the New Year ritual of Babylon, Nisannu 2–5: instructions and prayers; late copies (not before the Greek conquest, it seems) | SEAL's four tablets, joined with Thureau-Dangin's line numbers: `../sources/SEAL/Akitu-Ritual/` | 340 | the same |

The love incantations of the same tablets are in `../קולות-היום-יום/1-שירי-אהבה/` (LAOS 4); *Mama* and the diviner's prayers in `../הימנונות-ותפילות-אכדיים/`.

## How the parts relate
**Projects 3–5** (Round 14 run 5) are rites and not only words. Bīt mēseri shows the exorcist of Maqlû at another task: he does not accuse a witch, he posts guards round a bed; at the end the figures are thrown into the river and the drawings wiped off. Marduk's Address is the exorcist's word put into the mouth of the god whom Maqlû and the old spells quote ("the spell is not mine").
The akītu is a temple's rite, not a house's, but its fifth day is an exorcist's work (censer, torch, holy water, the sheep's carcass), and its scouring recites an incantation of the same art, "the house is adjured" (AK.355; BM12.9). It also shows when Enūma eliš was recited (AK.280–284; `../סיפורי-הבריאה-המסופוטמיים/`).
**Project 2 and Maqlû.** The short Old Babylonian spells are the soil from which the series grew: the same *šiptum*, the same gods who own it, the same reversal; but nearly always one trouble, one tablet, and rarely a witch (AN6 is the one text built around her). Maqlû's words for the witch bind both.


The eight incantation tablets are the words of one ceremony; the Ritual Tablet (RT) prescribes the acts that go with
each incantation, quoting its first line. Every tablet ends with the first line of the next (a catch-line), and
Tablet VIII recalls incipits of the earlier tablets. Reading order: I–VIII, then RT (or RT beside each incantation it
quotes). Night (I–V: the witch's figurines are burned before Nuska and Girra, then the fire is quenched) gives way to
morning (VI–VIII: fumigation, washing, the substitute, the sunrise prayers).

## Tools and files

- `maqlu_tools.py` (in this folder): `fill`, `pars`, `lem` (lemma candidates from ORACC cmawro: eBL lemmatized only
  Tablet I), `norm`, `incipits`, `lines`, `verify [--strict]`, `build`, `grep [--all]`. See its docstring and
  `../tools.md`.
- `incant_tools.py` (project 2, on `hymn_tools.py`): `select`, `base`, `skel`, `data`, `fill`, `verify all [--strict]`, `build`, `formulas`, `heb`, `src`, `lexmap`, `prec`, `selftest`.
- `rites_base.py` (projects 3–5): the bases (`fetch`, `build`, `check`, `measure`); `incant_tools.py` has their keys BM, MA, AK.
- `renderings.md` binds every translator (§12: project 2; §13: projects 3–5); `translator-brief.md` is Maqlû's brief, `translator-brief--incantations.md` project 2's (its §5–§6 for reviewers).
- `parallels-index.md`: generated from the annotated **הקבלה** bullets by `build_parallels_index.py`.
