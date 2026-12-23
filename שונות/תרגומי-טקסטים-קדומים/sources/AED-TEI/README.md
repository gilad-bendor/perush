# AED-TEI – the Egyptian texts of the TLA (snapshot 2018) in TEI

- **What:** S. D. Schweitzer, *AED-TEI: Corpus of Egyptian Texts for the AED – Ancient Egyptian Dictionary* (2019), a TEI
  conversion of the Thesaurus Linguae Aegyptiae database snapshot of January 2018 ("Teilauszug der Datenbank des Vorhabens
  Strukturen und Transformationen des Wortschatzes der ägyptischen Sprache", urn:nbn:de:kobv:b4-opus4-29190): about 11,400
  Egyptian texts, each in four files – the lemmatized transliteration (`<ID>.xml`), the German sentence translations
  (`<ID>_st.xml`), the German word translations in context (`<ID>_wt.xml`) and the hieroglyphs (`<ID>_hiero.xml`; not
  downloaded).
- **URL:** https://github.com/simondschweitzer/aed-tei (files through
  `https://raw.githubusercontent.com/simondschweitzer/aed-tei/master/files/<ID>.xml`, `<ID>_st.xml`, `<ID>_wt.xml`; the
  concordance of names and IDs: `concordance_name_text_id.csv`); the whole corpus: Zenodo 10.5281/zenodo.3580939 (177 MB
  zip; **zenodo.org was unreachable from the cloud on 2026-10-23**, and raw GitHub was enough). `dictionary.xml` (the
  lemma list) is **not** in the GitHub repository (only in the Zenodo zip): the corpus tools use the TLA lemma ids and
  the `_wt` glosses instead (`egypt_tools.py lemma`).
- **Licence:** **CC BY-SA 4.0** (stated in every file header) – committed, with attribution. **Never scrape the live TLA
  website** (`thesaurus-linguae-aegyptiae.de`): it sits behind a JavaScript wall and shows crawlers a decoy page of fake
  records (the Egypt survey, 2026-10-21).
- **Retrieved:** 2026-10-23 (Round 4 run 1 for Merikare; Round 4 run 3 for the rest); the Instructions 2026-11-16 (Round 9 run 4: raw GitHub, `<ID>.xml`, `_st`, `_wt`).
- **What is here** (one folder per text; the TLA ID in the file names):

| Folder | Text (TLA title) | TLA ID | Lines (`<lb>`) | Used in |
|---|---|---|---|---|
| `Amenemope--pBM-EA-10474/` | Rto: Die Lehre des Amenemope (ed. P. Dils) | 5JO44VJZERAB3HQUHMFSMNXH6I | 551 (`1.1`–`28.1`) | `חכמה-ובריאה-במצרים/1-…` (AM) |
| `Amenemope--tLouvre-E-17173/` | Die Lehre des Amenemope 2.15–18 | J54RCGRIM5CYLB5T27RUS5G7D4 | 8 | witness |
| `Amenemope--oKairo-SR-1840/` | … 3.11–4.10 | WWBWAINUHFAXBCPM4JT7CR4EZA | 11 | witness |
| `Amenemope--tMoskau-I.1.d.324/` | … 6.10–7.1 | IC4YJ45UHFF53NCIOCBKQZ4UXE | 8 | witness |
| `Amenemope--pStockholm-MM-18416/` | … 10.18–14.5 | HRK4O53VK5GX7AKGVDXUWXIQEU | 34 | witness |
| `Amenemope--tTurin-CGT-58005/` | … 24.1–25.9 | BG2HK57AOVAXPLDFLPF2LEN3ZE | 33 | witness |
| `Merikare--pPetersburg-1116A/` | Verso: Die Lehre für Merikare | YZSISQLOINELTMJDPXQ45O5IUU | 149 (Helck's E 1–144 = the n-th `<lb>`) | dossier MK; project 2 (MK) |
| `Merikare--pMoskau-4658/`, `Merikare--pCarlsberg-VI/` | Die Lehre für Merikare (other witnesses) | Z3IP3NIFJVGTNIV47MWEMXKQJQ, FTVMO4SFGBHHBA4RTMZITSRNAM | 100, 55 | witnesses |
| `Heavenly-Cow--KV17-Seti-I/` | Das Buch von der Himmelskuh (KV 17) | WHEOIX5P5ZAVVFU4BGO6OWASV4 | 95 columns | project 3 (HC) |
| `Heavenly-Cow--Tutankhamun-shrine/`, `Heavenly-Cow--KV9-Ramses-VI/` | the same (the oldest copy; KV 9) | 62AD3D3IY5EMTHDDJZ5UV42RWM, ENW4HOGRDVHFFB4UNYYQZQ4ZKY | 21, 23 | witnesses |
| `PT-571--West-wall/`, `PT-571--West-wall-south/` | PT 571 (Pepi I; a damaged second copy) | RKYIL56JTJFP3JAJI2FTEWARKA, PFW6EIFCGRBQ5KWI44CEVLMVAI | 4, 4 | project 2 (PT571) |
| `PT-486--West-wall/`, `PT-486--East-wall/` | PT 486 (Pepi I; Pepi II) | ZAV2GQBVWBDSBOQIX4JNXP3DYI, 43NPRIN3UJGCJN7UOHQKGNYJLA | 3, 9 | project 2 (PT486) |
| `PT-527--West-wall/` | PT 527 (Merenre) | UY2LJNHE4JEFLMATP2CN3YLXH4 | 4 | project 2 (PT527) |
| `PT-600--East-wall/` | PT 600 (Pepi II) | NHY7Q7ERPNEWTK5BWG7KELURNU | 7 | project 2 (PT600) |
| `Westcar--pBerlin-P-3033/` | Die Erzählungen des pWestcar | J4EXGHLCL5DR7JHSPDWTVEKMDY | 305 | the dossier's WC (2,21–4,7); the whole text: project 5 (WE; Round 5 run 6) |
| `Two-Brothers--pDOrbiney-BM-EA-10183/` | Recto: Das Zweibrüdermärchen (pD'Orbiney = pBM EA 10183) | C6HNRC4K7FAYBHNDS3LV24EANI | 185 (`1,1`–`20,1`) | project 4 (TB; Round 5 run 6) |
| `Sinuhe--pBerlin-P-10499-R/`, `Sinuhe--pBerlin-P-3022-B/` | Sinuhe (R; B with the Amherst fragments) | QZCOZWR7YVAGNLPTMZIMHL6TYQ, JIPPXMXOTNCQDIKJIQVYWMKOWU | R 1–23 used + B 1–311 | project 7 (SI) |
| `Sinuhe--oAshmolean-1945.40-AOS/` | Sinuhe (the Ashmolean ostracon) | RP2F6BGNDBAARDBNDHGFSFPIEM | 129 | witness (SI) |
| `Shipwrecked-Sailor--pPetersburg-1115/` | Die Geschichte des Schiffbrüchigen | QUFWZTEPLRE4NHKCPAJXGSAOSQ | 191 | project 8 (SS) |
| `BD-125--pNu-BM-EA-10477/` | Tb 125 (pNu) | FGGZPRDYGBHV3AFOH5EXBPKDQY | 115 | project 6 (BD) |
| `BD-125--pJuja-CG-51189/`, `BD-125--pMaiherperi-CG-24095/` | Tb 125 (pJuja; pMaiherperi) | ZJ45MN6I2BEBXIOF4E2OH4PK64, S4KP2OGKXFCPPK7Q5MHFEE6R7A | 121, 98 | witnesses (BD) |
| `BD--pNu-BM-EA-10477/` | the other 135 TLA texts of pNu (Tb 1 … Tb 189, (Tb 190); TLA titles `pLondon BM EA 10477 (pNu)//Tb NNN`), each `<ID>.xml` + `_st` + `_wt`; retrieved 2026-11-06 (Round 6 run 2) | see `concordance_name_text_id.csv` | 1,778 (each text numbered from 1; Tb 149: "N. Stätte" headings; Tb 150: "N. Darstellung"; Tb 151: `1,1`…) | project 6 (NU1–NU10; the papyrus's order: `חכמה-ובריאה-במצרים/renderings.md` §12.1) |
| `BD-175--pCha-Turin-8438/` | Tb 175 (pTurin Museo Egizio 8438, pCha) | PHHTCP56KNFFXCKMBRE6SCOCGU | 65 | project 6 (CH, the appendix) |
| `Bremner-Rhind--4-Overthrowing-Apophis/`, `Bremner-Rhind--5-Names-of-Apophis/` | pBM 10188: the Book of Overthrowing Apophis; the Names of Apophis | A2PTGDCYB5E4XK6OORW6V4QHOE, 2Z3OHH5EKZEUTAFMAIWR2PXTGE | 264, 60 | the dossier (AP); project 20 (BR4–BR7; Round 11 run 3) |

| `Kagemni--pPrisse/`, `Ptahhotep--pPrisse/` | pPrisse (pBN 183–194): the Instruction for Kagemni (cols. 1–2), the Instruction of Ptahhotep, version P (cols. 4–19) | KI7QRD7K55C6PJRUN5AFW6OFLI, DKAFDVSXYFADJDS3Z3AOISAP4U | 21, 196 | project 11 (KG, PH; Round 9 run 4) |
| `Ptahhotep--pBM-EA-10371-L1/`, `Ptahhotep--pBM-EA-10509-L2/`, `Ptahhotep--tCarnarvon-1/` | Ptahhotep, versions L1, L2+L2G, C | 3W45TQYQ3RCX5DXZ7DIZ43JWNQ, KETLFI2GYFFA5BT77EZJJRIEGQ, VPAOENGVZFEZ5G5MZFIAJUBKTQ | 174, 137, 7 | witnesses (PH) |
| `Amenemhat--pSallier-II/`, `Khety--pSallier-II/`, `Nile-Hymn--pSallier-II/` | pSallier II (pBM EA 10182): Amenemhat (1–3), Khety (3–11), the great Nile hymn (11–14) | 2SOSQYN3XZGMJPPSFL2PE53ONY, L4M2NZM2YZAZRBIKQQBAVX743U, PMARXRST45A6PL4SDWQ7URKABI | 28, 70, 35 | project 12 (AH, KH, NH; Round 9 run 4) |
| `Amenemhat--pMillingen/`; `Nile-Hymn--pChester-Beatty-V/`, `Nile-Hymn--pAnastasi-VII/` | Amenemhat (pMillingen); the Nile hymn (pChester Beatty V, pAnastasi VII) | SBXNEXLFQZFVZDN7QNQEUOYMDY; LZJHQUCT6VBN7JV4GD4ZNUJ6ZM, GIBRRJQX7JG7REZJDTBQFXGAUQ | 38; 56, 41 | witnesses (AH, NH). Khety's 18 other witnesses and the Nile hymn's ostraca are in AED, not downloaded |
| `Any--pBoulaq-4/` | pBoulaq 4 recto: the Instruction of Any, version B | PPIUFRFOXZBOXHEUKTWUNM4UYA | 180 (`13.x+1`–`23.17`) | project 13 (AN; Round 9 run 4) |
| `Any--pDeM-1/` | pDeM 1 recto: Any, version D | B6NZVDDMZBGXHISVKURTB7QNK4 | 58 | project 13 (AD: x+1.1–x+7.6, the opening lost in B); witness (AN) |
| `Any--tBerlin-8934/`, `Any--pGuimet-16959/`, `Any--pSaqqara-EES-75-S-45/`, `Any--pChester-Beatty-V/`, `Any--oDeM-1063/`, `Any--oDeM-1259/`, `Any--oDeM-1639/`, `Any--oDeM-1658/`, `Any--oDeM-1659/`, `Any--oGardiner-357/` | Any, the other versions (tB, G, S, L, oD1, oD4, oD5, oD6, oD7, oG) | see `concordance_name_text_id.csv` ("Die Lehre des Ani") | 8, 23, 16, 6, 4, 5, 10, 2, 6, 15 | witnesses (AD, AN) |
| `Neferti--pPetersburg-1116B/` | pPetersburg 1116B verso: Die Prophezeiungen des Neferti | SSUM6V6CCVGJLB2DIIB5DQ4I6U | 72 | project 14 (NF; Round 9 run 4) |
| `Khakheperreseneb--tBM-EA-5645/`, `Khakheperreseneb--oKairo-JE-50249/` | the Complaints of Khakheperreseneb (the writing board; an ostracon) | ES5N6FKJQFCO5GTR4DVDAAUS6U, UIJINU5ZIRFNRFODPVMJDQZUYM | 20, 4 | project 15 (KP; Round 9 run 4); witness |
| `Eloquent-Peasant--pRamesseum-A-R/`, `…--pBerlin-P-3023-B1/`, `…--pBerlin-P-3025-B2/` | the Eloquent Peasant, versions R, B1 (+ pAmherst I), B2 (+ pAmherst II) | 2NTZNJ65V5FZBCZ3BM55HZEQDQ, PVLMEE7Y45FPXBSMF47T6PNPEE, TTH5MM5DPRBI5MM2U5M5YT3RME | 195, 358, 148 | project 16 (PE: R 1,1–8,3 + B1 1–326 + B2 91–142; Round 10 run 3) |
| `Man-and-his-Ba--pBerlin-P-3024/` | pAmherst 3 + pBerlin P 3024: Der Lebensmüde | XZIG534KFVGODK6N7G5RP7SSDE | 165 | project 17 (BA) |
| `Ipuwer--pLeiden-I-344-recto/` | pLeiden I 344 recto: Admonitions = Ipuwer | GJA5VMSJDFAOPG6TP6ZYY3KCRI | 226 | project 18 (IP) |
| `LRL--Late-Ramesside-Letters/` | the 61 TLA letter records (`bbawbriefe`, ed. I. Hafemann) dated Ramesses XI, with text | see `egypt_tools.py` `LR_ORDER` and `19-…/project.md` | 1,037 | project 19 (LR1–LR3) |
| `Bremner-Rhind--1-Songs-of-Isis-and-Nephthys/`, `--2-Colophon/`, `--3-Bringing-out-Sokar/` | pBM EA 10188: 1. Gesänge von Isis und Nephthys; 2. Kolophon; 3. Ritual des Herausbringens von Sokar | 45APBFH7ENHZVHELL64L5XSRBY, N37VGOQ35ZENJBCOH5XXVLY5TQ, 5IIW4OYCGJHHLBVVN4RV436BDM | 455, 41, 101 | project 20 (BR1–BR3; Round 11 run 3); with `--4-…` and `--5-…` above: BR4–BR7 |
| `Piye--Victory-Stela-Cairo-JE-48862/` | Siegesstele des Piye: the text field and the 17 records of the picture field | 66ATQAWY55BNBFZYHSRGQK5RG4 (text); the others: `egypt_tools.py` `PI_ORDER` | 159 + 19 | project 21 (PI) |
| `Heqanakht--letters/` | pMMA Hekanakhte I–IV; pCairo 31061 (CG 58045), Brief des Nechet | 7TJ2A6REXFGQRCQ4BIGHZS7SBQ, BXBN32WCKVGFVNI4AHW335JG3Y, RD55QJYC25AQNJXGO2R57C64VA, 3FDL33YHQRFGBFDPHX4PWAUE2M, NUO3VZSWOJC47JNC4ASNNGR3FY | 43, 58, 12, 6, 16 | project 22 (HK) |
| `Letters-to-the-Dead/` | pLeiden I 371 (Brief an die Tote Anchiri); oLouvre 698 (Brief an den Sarg der toten Ichtai) | 35YX25CHO5FOFH5WUOQEG6DCHA, BCENVWDQJRGYTGLDTYHTUA6R4I | 37, 44 | project 23 (LD) |
- **The order of pNu's chapters** (not in AED: each chapter is its own text): the Bonn Totenbuch-Projekt's object record
  TM 134299 (`https://totenbuch.awk.nrw.de/objekt/tm134299`, field "Inhalt"; retrieved 2026-11-06 with curl – the site's
  lists load by JavaScript, but an object page is plain HTML), matched to AED in `egypt_tools.py` `NU_ORDER`.
- **Line numbering:** the `<lb n="[…]"/>` of each manuscript (page.line for papyri; columns for the Cow; the wall,
  register and line for the Pyramid Texts, e.g. `[P/V/W 34 = 663]`, which the corpus tool shortens to `P/V/W.34`).
- **Markup:** see `../../tools/aed2md.py` (`[ ]` lost, `( )` defective writing, `⟨ ⟩` omitted, `{ }` superfluous,
  `⸢ ⸣` damaged). In Amenemope, the TLA's `<gap/>` between two analyses of one written word is not a loss.
- **Usefulness:** high: a lemmatized, morphologically tagged transliteration with damage marks. The German translations
  are the TLA's (rank 3) – read them only after drafting (`egypt_tools.py tr`).
