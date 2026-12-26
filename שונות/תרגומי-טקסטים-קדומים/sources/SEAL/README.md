# SEAL — Sources of Early Akkadian Literature (Atra-ḫasīs and Flood texts)

- **Site:** https://seal.huji.ac.il — "A Text Corpus of Babylonian and Assyrian Literary Texts from the 3rd and 2nd Millennia BCE"
- **Editors:** Michael P. Streck (Leipzig) & Nathan Wasserman (Hebrew University of Jerusalem); Atra-ḫasīs Flood pages catalogued/edited by N. Wasserman (2018–2021), indexing Y. Tulaikova.
- **Retrieved:** 2026-10-16 (all pages below).
- **License:** unknown. Free online access; the site footer links only to the Hebrew University's generic copyright page. Treat as © SEAL / HUJI; cite as "SEAL no. NNNN". Tablet photos are © the owners (British Museum / Simmonds collection for the Ark Tablet; Penn Museum for CBS 13532).

## Folder layout
Each text = raw page `node-NNNN--<name>.html` + clean extraction `node-NNNN--<name>.md` (UTF-8; diacritics and ⌈ ⌉ [ ] exactly as on the site; `<sup>` kept for determinatives; manuscript subscripts as Unicode C₀/C₁; under every line a `lemmas:` line with SEAL's lemma + English gloss). Italics (Akkadian vs. logogram) are only in the HTML.

| Sub-folder | SEAL no. | Text | Content |
|---|---|---|---|
| `Atrahasis-OB/` | 1515 | Atraḫasis I (all periods) | composite score of Tablet I, all manuscripts, with translation (large) |
| | 39732 | Atraḫasis II (all periods) | composite score of Tablet II |
| | 1516 | Atraḫasis OB II (Sippar) | catalogue entry only (no text) |
| | **1517** | **Atraḫasis OB III (Sippar)** | **Flood section, Ms. C1 + C2 (Ipiq-Aya), ~300 lines, transliteration + translation** |
| | 1518 | Atraḫasis OB II–III (Larsa) | Ms. C0 = Schøyen MS 5108, flood section (iv 1'–20') |
| | 1519 | Atraḫasis OB II excerpt | catalogue entry only |
| `Atrahasis-MB/` | 1520 | MB Flood (The Ark Tablet) | Ms. Ark, 60 lines, full translit. + translation (begins "Wall, wall! Reed fence, reed fence!") |
| | 1562 | MB Flood (Nippur) | Ms. J, CBS 13532 |
| | 1561 / 27122 / 27124 | MB Flood (Ugarit 1/2/3) | Mss. I (RS 22.421), I1, I2 |
| | 1559 | MB Flood (Ḫattuša) | Ms. J1, KBo 36, 26 |
| | 1560, 27123, 27126 | MB I / I–II / II (Babylon) | catalogue entries only (text in the "all periods" composites) |
| | `images/` | | Ark Tablet photos (obv., rev., edges; from SEAL, originally BM) and CBS 13532 photo |
| `Atrahasis-Later-SB-NA-LB/` | 27127 | SB Flood (Nineveh) | Ms. W (DT 42) |
| | 27128 | NA Flood (Nineveh) | Ms. U (BM 98977+99231) |
| | 27129 | LB Flood | Ms. z (MMA 86.11.378A) |
| `Gilgamesh-XI-Flood/` | 27120 | Gilg. XI Flood | Gilgameš XI flood section (lines numbered "Gilg. XI n"), translit. + translation |

## Line numbering
Manuscript siglum + column + line exactly as on the tablet (`C₁ i 2`, `C₂ i 11'`, `Ark 12`, `Gilg. XI 1`); identical to Wasserman 2020 (OBO 290). Translations are given per line-group (e.g. `C₀ iv 3'–4'`). The "all periods" composites interleave manuscripts per line (`B i 1`, `D i 1`, `Q-NA obv. 9`, …) using Lambert & Millard sigla.

## Assessment
Excellent for translation work: authoritative (= Wasserman 2020 edition), every word lemmatised with gloss, fully searchable text. Best machine-readable base for OB Atra-ḫasīs III (node 1517) and all MB/NA/LB flood fragments, and for Tablets I–II via the composites. Caveats: sign-level conventions slightly idiosyncratic (e.g. erasures as `{AT{`); some catalogue nodes are empty; no Tablet III "all periods" composite (the Flood is split by manuscript).

## Added 2026-10-16 (creation corpus, project 2)
| Sub-folder | SEAL no. | Text | Content |
|---|---|---|---|
| `KAR-4/` | **1600** | **KAR 4** ("When heaven had been separated from earth"), bilingual Sumerian–Akkadian, MA/NA | mss. A = VAT 9307 (Assur), B = K 4175+ (Nineveh), C = A 17643 (Chicago); 191 SEAL lines = about 75 composite lines with Sumerian line + Akkadian line (empty label `↳` = the Akkadian line), lemmatised Akkadian, line-by-line English translation (with "Akk." / "B" variants) |
| `Adapa-MB-EA-356/` | 1557 | EA 356, Adapa and the South Wind (MB, Amarna) | transliteration only (no translation), 71 lines; second opinion on eBL `L/1/7` MB |
Downloaded with a browser User-Agent (SEAL returns an error page to curl's default UA) and converted with the new `../../tools/seal2md.py`.

## Added 2026-10-17: `CH-Prologue-Epilogue--node-7520/`
- **SEAL 7520**, "CH Prologue and Epilogue (Hammurāpi)" (M. P. Streck): the prologue (col. i–v) and epilogue (col. xlvii–li) of the Laws of Hammurabi on the Louvre stele, 800 lines, transliteration, **per-word lemmas**, and Streck's English translation (one paragraph, numbered by line). Raw `node-7520.html` (930 KB) + `node-7520.md` (`tools/seal2md.py`). Gitignored (SEAL/*).
- **Numbering:** SEAL's columns use the continuous stele numbering (I–XXIII obverse, XXIV–LI reverse): col. i–v = CDLI stele obv. 1–5 = composite lines 1–303; col. xlvii–li = stele rev. 24–28 = composite 3144′–3641′. Lines match the stele lines one to one.
- **Readings differ from CDLI in places** (e.g. epilogue xlvii 1 *ki-na-a-at* where CDLI reads *di-na-a-at*): compare both.
- Used as the second opinion and the lemmatisation for the prologue and epilogue of `חוקים-ובריתות/2-חוקי-חמורבי/`.

## Added 2026-10-17 (Gilgameš corpus, `אפוס-גילגמש/`)
| Sub-folder | SEAL no. | Text | Content |
|---|---|---|---|
| `Gilgamesh-OB/` | 1830 | Gilg. OB II (Penn, UM 29.13.570) | transliteration with per-word lemmas, translation (George 2003's, as on SEAL) |
| | 1831 | Gilg. OB III (Yale, YBC 2178) | the same (the SEAL page has only part of the text) |
| | 1534 | Gilg. OB VA+BM (Sippar; Šiduri) | the same |
| | 1532 | Gilg. OB Schøyen 2 | the same |
| | 1530 | Gilg. OB Nippur | the same |
| | 1526 | Gilg. OB Harmal 1 | the same |
Retrieved with a browser User-Agent and converted by `tools/seal2md.py`. Second opinion on the eBL OB chapters (`eBL/Gilgamesh-OB-*`, the base texts): the SEAL translation is George's, so it is not an independent rank-3 check; its lemmas and line labels (by column) are the value. Line labels: by column (`i 1'`), against eBL's running labels (`1'`, `a+1`, `b+1`): align by content.

### Added 2026-11-14 (Round 8 run 4: `אגדות-מלכים/` projects 9–10)
One folder per text, `<Text>--node-<N>/`: `node-<N>.html` (saved with a browser UA), `node-<N>.md` (`tools/seal2md.py`),
`base.tsv` (`tools/seal_base.py seal`: label, transliteration, SEAL lemmas, SEAL's numbered English line; labels made
unique by a column / side prefix where SEAL's restart; SEAL's typo "ii5" for ii51 in Zimrī-Lîm fixed; leaked HTML
attributes in Erra and Narām-Sîn 59 cleaned). Nodes: 1548 Sargon the Conquering Hero (123), 1547 Sargon in Foreign
Lands (83), 7525 Sargon the Lion (40: obv. 18 + a two-witness score of 22 composite lines), 1540 / 1542 the Great Revolt
A (41) / B (38), 7255 Narām-Sîn and the Lord of Apišal (71), 1539 Erra and Narām-Sîn (72), 1552 the Zimrī-Lîm Epic (162),
1551 the Song of Bazi (64), 1597 the Gulkišar epic (95). © HUJI: git-ignored; html/md restored by `sources_sync.py`
(built-in rule), `base.tsv` by its recipe (regenerate). SEAL's lemmas have slips (the translators listed ≈ 20).

### Added 2026-12-22 (Round 10 run 5: `הימנונות-ותפילות-אכדיים/`)
Same layout, `<Text>--node-<N>/` with `node-<N>.html`, `node-<N>.md`, `base.tsv` (entries): 7493 Agušaya A (277), 7494
Agušaya B (140), 7495 Ammī-ditāna's hymn (60), 7498 the Louvre hymn (198), 1808 a man and his god (68), 1813 Ištar Baghdad
(92), 1829 Anuna, PBS 1/1 2 (156), 1814 Marduk, CT 44 21 and the late copies (205; made with `--lead b`), 1815 Mama (55, two
witnesses), 7511 Papulegara (123), 7521 Hammurabi, CT 21 40–42 (67, bilingual), 26600 YOS 11 22 (66), 26977 YOS 11 23 (142,
three witnesses, no English), 7523 Hammurabi, UET 1 146 // VS 24 41 (kept, not translated). © HUJI: git-ignored; html / md by
`sources_sync.py`, `base.tsv` by its recipe. The lemmas slip in ≈ 80 places (listed in the five `project.md` files).

### Added 2026-12-23 (Round 12 run 6: `כשפים-ולחשים/2-הקסמים-הקדומים/`)
`Incantations--pre-canonical/`: the 92 selected pages of SEAL's "Incantations" (taxonomy term 74: 470 nodes on 24 list pages, `?page=0…23`), `node-<N>.html` / `.md`, and
`base/<TEXT>/base.tsv` (`python3 -I -B כשפים-ולחשים/incant_tools.py base`; the text codes and nodes are in its `TEXTS`). © HUJI: git-ignored; html / md by `sources_sync.py`, the base files by
their one recipe. Six pages have no English: 7112, 26467, 27568, 27569, 7179, 7169. **A page's "Vocabulary" (in the md: "Catalogue") lists words by line and sometimes glosses one that has no line lemma.** 28 pages of the three
oldest periods have no transliteration (the Ebla texts; TIM 9 65 // 66a, the great snake incantation; CUSAS 32 56). SEAL's lemmas slip in ≈ 60 places (listed in the `project.md`).

### Added 2026-12-25 (Round 13 run 2: `ספרות-החכמה-והצדיק-הסובל/` projects 10–12, `קולות-היום-יום/` project 5)
**Wisdom and humour**, `<Text>--node-<N>/` with `node-<N>.html`, `node-<N>.md`, `base.tsv` (label, transliteration, lemmas, English, Sumerian; `python3 -I -B ספרות-החכמה-והצדיק-הסובל/seal_texts.py base`,
which also holds the measured damage rule and prints what it leaves out): 1738 A Father and his Son (311 entries; **no translation on the page**), 1751 the Scholars of Uruk (63, bilingual), 1655 At the
Cleaner's (43), 1754 On Wolves and Kings (35), 1801 the Ballad of Early Rulers (28; Emar and Ugarit), 1563 Enlil and Namzitara (57, of which 27 are ETCSL 5.7.1's Sumerian). For 1738 `base-raw.tsv` is the output of `tools/seal_base.py`.
**The Divine Love Lyrics**, `Divine-Love-Lyrics/`: 46 pages `node-<N>.html`; `base.tsv` and `witnesses.txt` are **our composite** (`python3 -I -B קולות-היום-יום/dll_base.py build`; rules, near misses and mended typing slips in its
docstring and `FIX`). `tools/seal2md.py` finds no text on these pages (another layout). © HUJI: git-ignored; html by `sources_sync.py`, the tables by their recipes. The manuscripts (our siglum, node, museum number, findspot by SEAL):

- **Sippar** (7): C1 31667 BM 74141 (1882-09-18, 14153); C2 31687 BM 77196 (1883-1-18, 2576); RT6 32592 BM 73907 (1882-09-18, 13918) + BM 78163 (1888-04-19, 16); RT7 32711 Si 741 (+) Si 834; B14 33429 BM 66579 (1882-09-18, 6572); B15 33489 BM 67554 (1882-09-18, 7552); B17 34164 Si 861 + Si 870.
- **Nineveh** (18): C3 31713 K 4657 + K 7038 + K 9427 + K 9911 + K 10008 + K 12102 + K 16818 + Sm 747; C4 31697 K 13705; A1 33621 K 4247 + K 8492 + K 13760 + K 15375 + 1881-02-04, 382; A2 33745 K 5694 + K 11621; A3 33746 K 6082 + 1881-07-27, 241; A4 33837 K 6606 + K 9944 + Sm 1891 + 1882-05-22, 569; A5 33936 K 7817; A6 34006 K 7924; A7 33520 K 11210; A8 33543 K 18674; A9 33549 K 19616; A10 33562 K 19618; A11 33570 K 19639; A12 34065 Ki 1902-05-10, 26; A14 34139 Rm II 385; A15 32774 1881-02-04, 294 (mislabeled in CT 15 as 1881-07-04, 294); A16 32813 1883-01-18, 464; B16 33611 K 20942 (1883-01-18).
- **Babylon** (20): RT1 31727 BM 34407 (Sp. 526); RT2 31774 BM 40090 + 41005 + 41107 (1881-02-01, 55 + 1881-04-28, 552 + 1881-04-28, 654); RT3 31976 BM 43879 (1881-07-01,1640); RT4 32157 BM 45525 (1881,0701.3286); RT5 32264 BM 46280 (1881-07-28, 5) + BM 46342 (1881-07-28, 67) + BM 46359 (1881-07-28, 84) + BM 46486 (1881-07-28, 212) [+ 3 unnumbered fragments from 1881-7-21??]; RT8 34297 VAT 17351 (BE 38633); B1 32857 BM 33879 (Rm IV 441); B2 32919 BM 34138 (Sp. 240); B3 32978 BM 34347 (Sp. 462); B4 33003 BM 37064 (1880-06-17, 809); B5 33065 BM 38425 (1880-11-12, 308); B6 33100 BM 38809 (1880-11-12, 693); B7 33123 BM 45381 (1881-07-01, 3142) + BM 45384 (1881-07-01,3145) + BM 45390 (1881-07-01, 3151) + BM 45406 (1881-07-01, 3167) + BM 46500 (1881-07-28, 226, LF 10097) + 3 unnumbered fragments from 1881-7-21; B8 33124 BM 46293 (81-07-28, 18) + BM 46334 (81-07-28, 59); B9 33208 BM 46336 (1881-07-28, 61) + BM 46371 (1881-07-28, 97); B10 33292 BM 46415 (1881-07-28, 141) + BM 46493 (1881-07-28, 219) + BM 46523 (1881-07-28, 249); B11 33322 BM 47032 (1881-08-30, 498); B12 33353 BM 47675 (1881-11-03, 380); B13 33385 BM 51591 (1882-03-23, 2625); B18 34229 VAT 17114 (BE 38632).
- **Assur** (1): A13 34082 A 152 (Photo K 212a).

## Added 2026-12-25: `Akitu-Ritual/` (Round 14 run 5, `כשפים-ולחשים/5-טקס-האכיתו/`)
The akītu ritual of Babylon, Nisannu 2–5, four pages of SEAL's project "Late Babylonian Priestly Literature": `node-38079.html` (BM 92704 = DT 15), `node-37964.html` (BM 92686 = DT 114, no English), `node-37757.html`
(BM 32485 + 92707 = DT 109), `node-39359.html` (MNB 1848). © HUJI, git-ignored; `כשפים-ולחשים/rites_base.py fetch` gets them and `… build` joins them (`base/base.tsv`) with Thureau-Dangin's continuous line numbers.
**`tools/seal2md.py` misses this text**: the page has it in one long field (`rites_base.seal_field` reads it).
