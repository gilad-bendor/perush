# TLHdig – Thesaurus Linguarum Hethaeorum digitalis, Beta 0.3 (Hittite)

- **What:** transliterations of essentially every published Hittite tablet and fragment (23,937 XML files, by CTH
  number), with morphological analyses and German glosses for many words (Mainz / Würzburg, HPM).
- **URL:** Zenodo 10.5281/zenodo.20328284 (`TLHbasisONLINE25_1_ZENODO_Beta_03.zip`, 74 MB, md5
  `f9acbc8db3111cc7dd88d82f7819a912`; published 2026-05-21), `https://zenodo.org/api/records/20328284/files/TLHbasisONLINE25_1_ZENODO_Beta_03.zip/content`.
  Zenodo answered 403 ("unusual traffic") once on 2026-10-23 and 200 a minute later; on 2026-10-24 it answered at once.
- **Licence:** **CC BY 4.0** – the zip is git-ignored (size; recipe in `fetch-recipes.tsv`); the folders below are committed.
- **Retrieved:** 2026-10-23 (Round 4 run 1, the fifth-day dossier: `CTH-321/`), 2026-10-24 (Round 4 run 6: the rest).
- **What is here** (extracted with `unzip -j`, one folder per CTH; `CTH 9xx_XML_*` sub-folders merged):
  - `CTH-321/` – the Illuyanka myth (KBo 3.7 etc.), for the dossier;
  - `CTH-292/` – the Laws, second tablet "If a vine" (37 manuscripts: KBo 6.10+, 6.11, 6.12, 6.13+, 6.26, KBo 25.85+,
    KUB 29.23+, 29.33+ …), the base of our composite of HL 101–200 (CHiL has not edited it yet);
  - `CTH-264/` – the Instructions for Temple Personnel (19 manuscripts; KUB 13.4 = 307 lines), the base of our composite;
  - `CTH-3/` (the Tale of Zalpa: KBo 22.2 leads; KBo 3.38 is not in TLHdig), `CTH-789/` (the Song of Release, 123
    files; each line carries `lg="Hit"` or `lg="Hur"`: the Hittite side is read by script), `CTH-324/`, `CTH-342/`,
    `CTH-344/`, `CTH-345/`, `CTH-348/`, `CTH-360/` (the myths' manuscripts, for the word glosses of the HPM editions)
    – added 2026-10-30, Round 5 run 2; `CTH-323/`, `325/`, `331/`, `333/`, `341/`, `343/`, `364/` – added 2026-11-14, Round 8 run 5 (the new myth keys' manuscripts); `CTH-371/` … `CTH-384/`, `CTH-387/` – added 2026-12-21, Round 10 run 4 (the prayers' manuscripts); `CTH-414/`, `416/`, `446/`, `450/`, `451/`, `457/`, `481/`, `566/`, `584/` – added 2026-12-23, Round 11 run 4 (the rites of kingship and the dead; 446, 481 and 584 are the bases of our composites); `CTH-1/`, `4/`, `6/`, `8/`, `19/`, `81/` – added 2026-12-23, Round 12 run 3 (the king texts; the first five are the bases of our composites, 4 and 19 with the Akkadian versions KBo 10.1 and KBo 71.215+); `CTH-255/`, `257/`, `259/`, `261/`, `262/`, `265/`, `272/`, `427/`, `493/` – added 2026-12-25, Round 14 run 3 (the oaths and the royal instructions; all but 272 and 493 are the bases of our composites);
  - `CTH-402/`, `404/`, `406/`, `409/`, `411/`, `424/`, `429/`, `471/`, `472/`, `474/`, `476/`, `477/` – added 2026-12-26, Round 15 run 5 (healing and purification; `409/` is the base of our composite TU);
  - `CTH-40/`, `61/`, `70/`, `486/` – added 2026-12-28, Round 16 run 4 (the Deeds of Šuppiluliuma, the annals of Muršili II, the Tawananna: the bases of our composites; `486/` for word glosses);
  - `CTH-391/`, `CTH-394/`, `CTH-407/`, `CTH-410/`, `CTH-757/` (KUB 9.31, the collective tablet with Uḫḫamuwa, Zarpiya and
    Ašḫella) – the elimination rituals' manuscripts, for the word glosses (the composites are HPM's, `../HPM/`).
- **Format notes:** `<lb lnr="Vs. I 9"/>` lines (`{€n}` = which joined fragment); `<w trans=… mrp0sel=… mrp1=…>`: the
  selected analysis is the number in `mrp0sel` (`lemma@gloss@form@…`; often blank = unselected); `<del_in/> … <del_fin/>`
  = `[ ]`, `<laes_in/> … <laes_fin/>` = `⸢ ⸣`, `<d>` = determinative (`{D}`), `<parsep/>` = a paragraph divider (a § end in
  the Laws). Read with `python3 -I tools/tlh2md.py summary|lines|words|md`.
- **Caveat (TLHdig's own words):** "neither a dictionary, nor a critical text edition"; per manuscript, so a project
  builds its own composite; "epigraphical and philological quality … is uneven". HT 1 (Ašḫella B / Uḫḫamuwa A) is present
  only for its col. I–II 16 (CTH 757).
