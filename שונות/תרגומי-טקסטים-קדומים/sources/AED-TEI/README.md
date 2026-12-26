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
| `Love-Songs/` | the love songs of the New Kingdom | pHarris 500 1–4 LKHDBPGV3BF2TKDYQKKCLGRB2Y (LO1); pHarris 500 4–6 BPDD4GCB5FFWBFALLSNU34H5EA (LO1); pHarris 500 7–8 6XPQVMR7ONHF5LQ7FU5QARPW2U (LO1); oCairo CG 25218 + oDeM 1266, group A EQIBN475XNAFHFIAIKSY7UOX7E (LO2); oCairo CG 25218 + oDeM 1266, group B EKIFOLBAJBBRDHLFXULHWTRLLI (LO2); pTurin Cat. 1966 3ED4YHZWSNELZNSXUIT5TYOJKM (LO2); pChester Beatty I vso C R47DMKUHQRCMBK7Q7UHBQCANTM (LO3); pChester Beatty I vso G QJODJSHPVVDW5PS6NQLLJOT7YI (LO3); pChester Beatty I rto 16–17 WLCXZZBZKJHJ3HHONGRCH6R2DA (LO3); oBorchardt 1 7SHAMTWA7RHSTHNZFXN2TKMCUA (LO3); oGardiner 304 MKEMAJAAVFBCHLAAYB5SDOE6YU (LO3); oLeipzig 6 5TLPIRZA6FDKZHEPAL66ECQI4U (LO3); oNash 12 YUGM4PLIDJDM7LET3XUJE3CRVQ (LO3) | 237 | project 24 (LO1–LO3; Round 12 run 4) |
| `Harpers-Songs/` | the harpers' songs (texts A–L; the other ids: further copies of A, F and H, `data HR1 --wit`, `HR2 --wit`) | pHarris 500 6–7 (text A) CRNQNNDNPNBYNNLJCWIBBH3PNY (HR1); TT 50, song 1 (text B) 765C6N5PVNEORN5DEHL6WG3CVA (HR1); TT 50, song 2 (text G) 522DM4N7M5ACNJP7XNYS67A5DY (HR1); TT 50, song 3 (text J) REZHGPEWMBBZJOYJCMFGVEPFDY (HR1); TT 106 (text C) H6Z5TORPQFFZXOU6CJODODZHYQ (HR1); TT 359 (text D) LI2DSUZ53RDGFCSXTR75S3ZVLE (HR1); Zawyet el-Maiyitin (Nefersekheru) RIIJ4RYBENDH3BP7UBAETPJMSI (HR2); TT 194 (text F) F44BBAWVMRCDFAGTKR5XS2HJ5E (HR2); TT 158, song 2 (text H) MI4X56V63ZF3BNYR5J4OJIJ4DY (HR2); TT 331 (text I) W6NIQJOSU5AK3EXHOERNIZFWPQ (HR2); TT 263 (text K) YAZ4UC2BZ5HCPHLLA4BQ6GXAJY (HR2); TT 163 (text L) SWR3J3XHONEOTBLEBKUG2LRVJM (HR2) | 204 | project 25 (HR1, HR2) |
| `pChester-Beatty-IV/` | pBM EA 10684, recto (all 145 lines) and verso | pBM EA 10684 rto AOIMS4GPWNHIJAQBXCQ6YENXFY (CB1); pBM EA 10684 vso 7FDMTLPMUNBJBISDY7GBZUD6QM (CB2); pBM EA 10684 vso X2NOT5BNYZGHRAPYUO42HD2MRA (CB2); pBM EA 10684 vso IBK6BDNXVNGERGJ3UJ7UN6GQ2E (CB2); pBM EA 10684 vso V2A66SL4K5DZRBEUWCTP5YXK2I (CB2); pBM EA 10684 vso LGLONUYVPNAIHMLI7DEXF5QLW4 (CB2); pBM EA 10684 vso ZFOM3ZD53ZEP3NB6P7WRRJLRQE (CB2); pBM EA 10684 vso LXIJGM24PNAW3L2ATHH2LZ2QLA (CB2) | 165 | project 26 (CB1 = columns 6–11; CB2) |
| `Amarna-hymns/` | the hymns and prayers of the tombs of Amarna (the other ids: copies of the Short Hymn, `data AT1 --wit`) | tomb of Ay (TA 25), west wall OMHRPP2KC5B5NNXEUP34OYYX44 (AT1); tomb of Apy (TA 10) VZCANMEK45DWXK53GMFZI5J4GE (AT1); tomb of Ahmes (TA 3) JC2QAKPNPNDHRHWSTI4SCOSISY (AT2); tomb of Parennefer (TA 7) AHWOVKY54FDQ3IG3XIPVIBY7DM (AT2); tomb of Meryra (TA 4), west wall TJKS7OPJ3ZDURNA44Q4E54UUTI (AT2); tomb of Meryra (TA 4), south wall east OB7SN7EVI5GUHN5J6ISMATD74M (AT2); tomb of Meryra (TA 4), south wall west XC6QAUTJCVHPLDGRSYE6AQR4AM (AT2); tomb of Ay (TA 25), east wall, hymn 1 IZS6YZFIIFH3NPD2VGZU4CQBYE (AT2); tomb of Ay (TA 25), east wall, hymn 2 4LXXQOTAV5DWPJZ5XPS6EV7RH4 (AT2); tomb of Ay (TA 25), east wall, prayer CHXQZFEZPFFRTGT7QALPHXTLFU (AT2); tomb of Ay (TA 25), doorjamb Q4RZXCLSGNDP3PTKDQSSZBGP4E (AT2); tomb of Ay (TA 25), ceiling N7N6MDXUFBFIHMB4IVREFEFJZE (AT2); tomb of Ramose (TA 11) Q53LNJAIPRHGXHUI2S4BPN3WZU (AT2); tomb of Apy (TA 10), doorjamb HAIRUHGX4VH6LKWWAVSANWV2A4 (AT2) | 133 | project 27 (AT1, AT2) |
| `Horus-and-Seth--pChester-Beatty-I/` | pChester Beatty I recto: Horus und Seth | W25WDE27ZVAFXBDULVGJH7CHUQ | 199 | project 28 (HS1, HS2; Round 13 run 5) |
| `Doomed-Prince--pHarris-500/`, `Taking-of-Joppa--pHarris-500/`, `Truth-and-Falsehood--pChester-Beatty-II/` | the three tales | MTBRL3MIIJDKXAOF2336WRLMZA, SSS2W6HDXFA23OBG2ER6DYGGCY, 5UEPUHOXE5CCRF5VQGC4V7SQWQ | 72, 41, 71 taken | project 29 (DP, JP, TF) |
| `Wenamun--pMoskau-120/` | pMoskau 120: Wenamun | HSPTIJABEREHFI6HCEUABYSFGE | 144 | project 30 (WN1, WN2) |
| `Kadesh/` | the Poem (pRaifé – pSallier III KAMEJLADXBCYBBJS7452FPF4BM, its colophon 6TVRZUM4J5DGXF22RUHAXEJFYA, Luxor L2 ZGA6QTAVA5FJTPJEJFFDNROTFY) and the Bulletin (Abu Simbel M6LKX7RT3NHBLNMKBKRJOOTZTI); the other copies | the list: `egypt_tools.py`, `MX` and `WITNESSES` | 131, 45 | project 31 (KD1, KD2, KB) |
| `Hori--pAnastasi-I/`, `Hori--ostraca/` | the letter of Hori; 24 ostraca | YSMXWV2H3NBALAHHT6CK3FNKGE; the ostraca: `WITNESSES` | 231 | project 32 (HO1, HO2) |
| `Ebers--pLeipzig/` | Papyrus Ebers (ed. L. Popko): 41 records of the text, 6 `nfr` glosses, 5 page numbers, the calendar on the back; retrieved 2026-12-25 (Round 14 run 1) | see `concordance_name_text_id.csv` ("Papyrus Ebers") | 2,340 | project 33 (EB1–EB12) |
- **The order of pNu's chapters** (not in AED: each chapter is its own text): the Bonn Totenbuch-Projekt's object record
  TM 134299 (`https://totenbuch.awk.nrw.de/objekt/tm134299`, field "Inhalt"; retrieved 2026-11-06 with curl – the site's
  lists load by JavaScript, but an object page is plain HTML), matched to AED in `egypt_tools.py` `NU_ORDER`.
- **Line numbering:** the `<lb n="[…]"/>` of each manuscript (page.line for papyri; columns for the Cow; the wall,
  register and line for the Pyramid Texts, e.g. `[P/V/W 34 = 663]`, which the corpus tool shortens to `P/V/W.34`).
- **Markup:** see `../../tools/aed2md.py` (`[ ]` lost, `( )` defective writing, `⟨ ⟩` omitted, `{ }` superfluous,
  `⸢ ⸣` damaged). In Amenemope, the TLA's `<gap/>` between two analyses of one written word is not a loss; the same in Hori (two readings of the same words), and at Kadesh the mark can stand for a numbered passage that the copy never had.
- **Usefulness:** high: a lemmatized, morphologically tagged transliteration with damage marks. The German translations
  are the TLA's (rank 3) – read them only after drafting (`egypt_tools.py tr`).
