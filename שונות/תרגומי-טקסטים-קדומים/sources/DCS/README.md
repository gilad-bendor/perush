# DCS – the Digital Corpus of Sanskrit (Oliver Hellwig)

- **What:** the DCS's analysed texts (CoNLL-U: each word with its lemma, part of speech and morphology, sandhi resolved,
  compounds split) of the **Aitareya Brāhmaṇa 7–8**, the **Kena Upaniṣad** (= Jaiminīya Upaniṣad Brāhmaṇa 4.18–21), the
  **Kauṣītaki Upaniṣad** (= Śāṅkhāyana Āraṇyaka 3–6), the **Taittirīya**, **Aitareya** and **Muṇḍaka Upaniṣads**.
- **Since 2026-12-22 (Round 10 run 6) also the Bṛhadāraṇyaka Upaniṣad** (`conllu/Bṛhadāraṇyakopaniṣad/`, git-ignored): used only for the lemma and
  morphology of each word, aligned to GRETIL's clauses in `../GRETIL/gretil_bau.tsv`. It lacks the end of 4.4.22, half of 2.2.3b and a few small words, doubles
  1.5.3c and 3.9.28m–n, and tags every imperfect and aorist "Past".
- **Since 2026-12-23 (Round 11 run 5) also the Chāndogya Upaniṣad** (`conllu/Chāndogyopaniṣad/`, git-ignored), used in the same way for `../GRETIL/gretil_chu.tsv`. It lacks
  3.15.5, 4.7.1, 4.7.2 and 6.2.4 and any analysis of 2.13, 2.14 and 7.16, and cuts a few words wrongly (*apīta*, *vāva*).
- **URL:** https://github.com/OliverHellwig/sanskrit (`dcs/data/conllu/files/<Text>/`; commit 8aeed5a1, 2026-08-24).
- **Retrieved:** 2026-12-19 (Round 9 run 3: TITUS, the plan's base for the Kena, the Muṇḍaka, the Kauṣītaki and the AB,
  had not answered since 2026-12-14; GRETIL lists those texts as "restricted download from TITUS").
- **Licence:** CC BY 4.0 ("The data of the DCS … are licensed under the Creative Common BY 4.0") – cite "Oliver Hellwig:
  Digital Corpus of Sanskrit (DCS), 2010–2024". The TSVs (`dcs_*.tsv`) are **committed**; the raw CoNLL-U chapters
  (`conllu/`, 3.2 MB) are git-ignored (recipe: `../fetch-recipes.tsv`).
- **What is here:** `dcs_ab_7.tsv`, `dcs_ab_8.tsv`, `dcs_kena.tsv`, `dcs_kausitaki.tsv`, `dcs_taittiriya.tsv`,
  `dcs_aitareya_up.tsv`, `dcs_mundaka.tsv`, made by `../../הוודה-והאווסטה/vedic_tools.py convert` (`convert_dcs`):
  label, text, words (`form` – lemma (UPOS; features)).
- **Line numbering:** the text's sections + DCS's line within the last section + a letter per DCS sentence (`13.2b`;
  `1.2.3a`). DCS lines are verses, half-verses or prose sentence groups – **not** the editions' verse numbers: the
  translations' headings give Hume's numbering.
- **Problems (found by comparing with Hume 1921 / Keith 1920):** DCS omits passages here and there (Muṇḍaka 1.1.2ab,
  1.1.6 *agrāhyam avarṇam*; Kena 4.1, 4.10, 4.15; Taittirīya 1.4.10, 2.1.19; Kauṣītaki 2.3, 3.4.11, 4.19; AB 7.11.1,
  8.11.2) – each recorded at its line in the annotated file; a few old-format chapters (AB 8) keep the sandhi text;
  `ﾱ` for ḷ (fixed by the converter); `āūm` for oṃ (fixed); `_` for an unanalysed particle (replaced by its lemma); the
  modern invocation of TU 1.1 dropped.
- **Usefulness:** high – an open, lemmatized, morphologically analysed text of Vedic prose that no other open source
  gives; but an analysed text, to be checked against an edition where one becomes reachable (TITUS).
