# ePSD2/royal: the inscriptions of Lagaš, lemmatised, with morphology

- **Texts:** Gudea's statues A–I, K, M–S (`Q001540`–`Q001557`) and L (`Q005312`); Enmetena 1 (`Q001103`); Uru-inimgina 1, 2, 3, 5 (`Q001124`, `Q001123`, `Q001125`, `Q001133`).
- **Source:** ORACC project `epsd2/royal`, exported 2022-12-07; from `../_bulk/epsd2-royal.zip`, which `tools/sources_sync.py fetch` restores even when ORACC's site does not answer. Converted with `tools/cdl2md.py … --morph`, 2026-12-23.
- **Licence:** CC0 (committed).
- **Numbering:** column and line as on the object; the composite numbers of CDLI are matched by `כתבי-לגש/case_base.py`. The converter prints some compound signs twice (`NEbesideRU|NE.RU|`); `case_base.py` drops the first.
- **Usefulness:** rank 1 for the readings shown in `כתבי-לגש/2-…` and `3-…`, rank 2 for lemma and morphology.
