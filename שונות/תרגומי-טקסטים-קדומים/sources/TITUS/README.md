# TITUS – Thesaurus Indogermanischer Text- und Sprachmaterialien (Frankfurt), the mirror host

- **What:** TITUS's e-texts of the **Śatapatha Brāhmaṇa (Mādhyandina)** (Weber 1855, accented) and the **Aitareya
  Brāhmaṇa** (Aufrecht 1879), one HTML page per adhyāya (ŚB: `sbmNNN.htm`) or per khaṇḍa (AB: `abNNN.htm`).
- **URLs:** https://titus.fkidg1.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvw/sbm/sbm002.htm, `…/sbm008.htm` (ŚB 1.2, 1.8);
  https://titus.fkidg1.uni-frankfurt.de/texte/etcs/ind/aind/ved/rv/ab/ab236.htm … `ab241.htm` (AB 7.13–18 = adhyāya 33.1–6;
  the AB pages run 1–285 through the eight pañcikās: 30, 41, 50, 32, 34, 36, 34, 28 khaṇḍas). The main host
  titus.uni-frankfurt.de was down; the mirror works (a bogus path also answers 200).
- **Retrieved:** 2026-10-30 (Round 5 run 1).
- **Licence:** "No parts of this document may be republished in any form without prior permission by the copyright
  holder" (TITUS, 2013). The editions themselves (Weber 1855, Aufrecht 1879) are public domain. So the pages and our TSVs
  are **git-ignored** (local use); the annotated files quote the base line by line, as for eBL.
- **What is here:** the raw pages; `sb_1.8.1.tsv`, `sb_1.2.3.tsv`, `ab_7.13-18.tsv` made by
  `../../הוודה-והאווסטה/vedic_tools.py convert` (one row per TITUS sentence (ŚB) or per line inside a sentence (AB);
  TITUS's superscript aspiration ʰ written h; the page footer dropped). Re-fetch with the URLs above, then `convert`.
- **Line numbering:** ŚB kaṇḍikā + TITUS sentence (`1a`, `1b`); AB khaṇḍa.sentence + line letter (`13.1a`).
- **Usefulness:** the only accessible e-text of the AB (GRETIL has none); the ŚB with Weber's accents. The text is written
  without word division (Devanāgarī-style sandhi) in the ŚB; the AB is word-divided, with its gāthās marked (verse lines).

- **2026-11-09 (Round 7 run 2):** `avest028.htm` – the TITUS Avestan corpus, Yasna 27 (Geldner's text, Humbach 1991's
  line division): https://titus.fkidg1.uni-frankfurt.de/texte/etcs/iran/airan/avesta/avest028.htm (one page per
  chapter, `avest<NNN>.htm`). The base of the prayers Y 27.13–15 (`../../האווסטה/`). Local only.

- **2026-12-22 (Round 10 run 7):** `avest/avest001.htm` … `avest073.htm` – the whole Yasna (page = chapter + 1), from the
  **main host**, which answers again: https://titus.uni-frankfurt.de/texte/etcs/iran/airan/avesta/avest<NNN>.htm (the mirror
  `titus.fkidg1…` does not). Geldner 1886–96, "preliminary edition", with TITUS's own arrangement in sense and verse lines;
  small type = what Geldner abbreviates, written out; Y 9 carries a Pahlavi and a Sanskrit version (span classes `cept…`,
  `iip…`, `iit…`; Avestan is `iija…` / `iiaa…`, rubrics `iipzc12`). The control of `../Avesta-org/yasna.tsv`. Local only.
- **2026-12-23 (Round 10.2):** `avest/avest096.htm` – Vidēvdād 2 (chapter + 94), the control of our Vd 2. Local only.
- **2026-12-28 (Round 16 run 3):** `apers/apers001.htm` … `apers124.htm` – the Old Persian corpus (sign transliteration,
  normalization, cuneiform), main host: https://titus.uni-frankfurt.de/texte/etcs/iran/airan/apers/apers<NNN>.htm. Local only.
  `apers/units-local.tsv` and `apers/control.tsv` are made from it by `../../כתבי-המלכים-הפרסיים/titus_units.py`: the words of
  the units that no public-domain edition has whole, and the control of the rest. **None of this text may go into a
  committed file** (a word or two in a note may).
