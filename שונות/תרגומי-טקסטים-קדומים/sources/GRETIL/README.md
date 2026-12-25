# GRETIL – Göttingen Register of Electronic Texts in Indian Languages

- **What:** the **Mahābhārata, book 3** (the BORI critical text, e-text `mbh_03_u.htm`), the **Śatapatha Brāhmaṇa 1**
  (`sb_01_u.htm`, unaccented, input by Ananthanarayana and Lehman; not our base: TITUS has the accents), and the
  **Kaṭha Upaniṣad** (TEI `sa_kathopaniSad.xml`, the Vienna University Student Team, 2016).
- **URLs:** https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/mbh_03_u.htm ;
  https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/2_bra/satapath/sb_01_u.htm ;
  https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_kathopaniSad.xml . The Aitareya Brāhmaṇa is **not** on GRETIL
  ("restricted download from TITUS": see `../TITUS/`).
- **Retrieved:** 2026-10-30 (Round 5 run 1).
- **Licence:** the HTML e-texts say "for reference purposes only; copyright as for source file" → **git-ignored**; the
  Kaṭha TEI is **CC BY-NC-SA 4.0** → committed (`sa_kathopaniSad.xml`, `katha_1-6.tsv`).
- **What is here:** the three files; `mbh_3.185.tsv` (local) and `katha_1-6.tsv` (committed) made by
  `../../הוודה-והאווסטה/vedic_tools.py convert`.
- **Line numbering:** MBh: śloka + half (`17e`; a bare number = the speaker line "X uvāca"), the BORI numbering.
  Kaṭha: vallī.verse + half (`1.1a`); the TEI's `KaU_1.1` = vallī 1, verse 1 (adhyāya 1 = vallīs 1–3).
- **Usefulness:** high (the critical MBh text; a clean Kaṭha).

- **2026-12-19 (Round 9 run 3):** the TEIs (CC BY-NC-SA 4.0, committed) of the **Īśā** (Kāṇva, with Śaṅkara's
  commentary: the root verses are bold), **Aitareya**, **Taittirīya** (with Śaṅkara's bhāṣya), **Praśna** (the root text
  bold inside the commentary – the input bolded commentary in 2.9: `vedic_tools.py` `PRASNA_FIX`), **Māṇḍūkya** ("-alt":
  the Upaniṣad's twelve sections between Gauḍapāda's Kārikā; and "-comm") and **Śvetāśvatara** (clean `<lg>`s with pāda
  segments), from https://gretil.sub.uni-goettingen.de/gretil/corpustei/<file>.xml. `convert_gretil_up` makes
  `gretil_isa.tsv` (verse + half), `gretil_prasna.tsv` (praśna.section + sentence), `gretil_mandukya.tsv` (section +
  sentence), `gretil_svetasvatara.tsv` (adhyāya.verse + half) – committed. The Aitareya and Taittirīya TEIs were not
  used (DCS has them with morphology). GRETIL has **no** Kena, Muṇḍaka, Kauṣītaki or Aitareya Brāhmaṇa ("restricted
  download from TITUS"). The Praśna has copying slips (1.7 *dacā-*, 1.10 *ayam*, 2.1 *ata*, 4.4, 4.5, 5.5, 6.4) – noted at
  their lines and translated as corrected.

- **2026-12-22 (Round 10 run 6):** the **Bṛhadāraṇyaka Upaniṣad, Kāṇva recension** (TEI
  `sa_bRhadAraNyakopaniSadkANva-recension-comm.xml`, CC BY-NC-SA 4.0, committed), from
  https://gretil.sub.uni-goettingen.de/gretil/corpustei/<file>.xml : the bold root text inside Śaṅkara's commentary. `convert_bau`
  makes `gretil_bau.tsv` (adhyāya.brāhmaṇa.section + a letter per daṇḍa; 2,707 clauses; the words column from DCS, aligned by
  script). **Its defects:** the end of 4.4.22 is missing from the root text (restored in the table from the commentary's own lemmas
  and the parallels in 3.5.1 and 4.2.4: `BAU_ADD`); 4.3.1b and 4.6.3b–c print the Mādhyandina reading; many copying slips, noted at their
  lines (`BAU_NOTES` and the annotated files). The bold text is printed twice for some 25 sections (a count of `<hi>` / `<l>` overstates it).

- **2026-12-23 (Round 11 run 5):** the **Chāndogya Upaniṣad** (TEI `sa_chAndogyopaniSad-comm.xml`, CC BY-NC-SA 4.0, committed), the same corpus and
  address: the bold root text inside the commentary ascribed to Śaṅkara. `convert_chu` makes `gretil_chu.tsv` (prapāṭhaka.khaṇḍa.section + a letter per
  daṇḍa; 2,529 clauses; the words column from DCS). **Its defects:** 3.15.5, 4.7.1, 4.7.2, 6.2.4 and 8.3.5 stand without a number, in the commentary's
  run-on spelling (restored in the table: `CHU_ADD`); a misplaced daṇḍa at 7.2.1b (repaired); a few words missing (5.10.5a *yathetam*, 7.8.2a *brahmety*,
  8.4.1b *na duṣkṛtam*) and many copying slips, noted at their lines (`CHU_NOTES`, the annotated files, `notes--CHU<n>.md`).

- **2026-12-25 (Round 13 run 3):** the **Dhammapada**: `dhampdou.htm`, the Pali Text Society's edition of 1995 (O. von Hinüber, K. R. Norman) with its critical notes and lists of parallels (© the PTS and the Dhammakaya Foundation 2015, **CC BY-SA 4.0**, committed), from https://gretil.sub.uni-goettingen.de/gretil/2_pali/1_tipit/2_sut/5_khudd/dhampdou.htm ;
  `dhamma1u.htm`, the Sri Lankan edition (reference only, git-ignored; it counts otherwise). The **Udānavarga** (TEI `sa_udAnavarga.xml`, after Bernhard 1965, input Tokunaga; CC BY-NC-SA 4.0, committed), from `gretil/corpustei/`. Used by `../../הבודהיזם-הקדום/pali_tools.py`.

- **2026-12-25 (Round 13 run 6):** the **Ācārāṅga, Book I** (`ayarangu.htm`, input by Y. Ousaka and M. Yamazaki from Schubring's edition of 1910), from https://gretil.sub.uni-goettingen.de/gretil/2_prakrt/ayarangu.htm .
  Its header says "for reference purposes only; copyright and terms of usage as for source file" → **git-ignored**. **Its defects:** every `ṭṭ` is missing, many `ṇ` and `ṇṭ`, and the ends of 8.8.20, 8.8.23 and 9.4.11; lecture 9 is headed "Vimoho". `../../כתבי-הפראקריט/prakrit_tools.py base` makes `ayaranga-base.tsv` (local):
  lecture.lesson.section + a letter per clause, verse or prose, the edition's page.line, the repaired text, the refrains spelled out.
