# eBL – electronic Babylonian Library (LMU Munich)

- **Site:** https://www.ebl.lmu.de  (corpus: https://www.ebl.lmu.de/corpus , dictionary: https://www.ebl.lmu.de/dictionary , fragmentarium: https://www.ebl.lmu.de/fragmentarium)
- **API (public, no key):** `https://www.ebl.lmu.de/api/...` – verified 2026-10-16:
  - `GET /api/texts` – all corpus texts with their chapters (~84 texts: Gilgameš, Atraḫasīs, Enūma eliš, Erra, Ludlul, Theodicy, Anzû, Etana, Adapa, Descent of Ištar, hymns, prayers, omen series…).
  - `GET /api/texts/{genre}/{category}/{index}` – text metadata + scholarly introduction. Gilgameš = `L/1/4`; Atraḫasīs = `L/1/1`; Enūma eliš = `L/1/2`.
  - `GET /api/texts/{g}/{c}/{i}/chapters/{stage}/{chapter}/display` – the full chapter: per line the normalized reconstruction (lemmatized), translation, notes, parallels, and every manuscript's transliteration; plus the whole edition as ATF in the `atf` field.
  - `GET /api/words/{lemma}` – dictionary entry (e.g. `zak%C4%81ru%20I`); meanings largely from CDA (Black–George–Postgate), with stems, logograms, forms.
  - `GET /api/bibliography/{id}` – bibliography item (CSL-JSON).
  - (`/api/corpus/...` paths return 404 – the working prefix is `/api/texts/...`.)
- **Retrieved:** 2026-10-16
- **License:** not stated on the API; the corpus editions are scholarly publications with DOIs (`hasDoi: true`). **Treat as copyrighted scholarly work** (edition and translation by A. R. George et al.) – fine for study and quotation with attribution; ask before republishing wholesale. TODO: verify the license on the eBL site / Zenodo.

## Tool

`../../tools/ebl_fetch.py` downloads any eBL corpus chapter and generates a working edition from it (see the script's docstring). It caches everything under `_raw/`.

## Contents

### `Gilgamesh-SB-XI/` – Poem of Gilgameš, Standard Babylonian Tablet XI (the Flood story = ll. 1–206 approx.; ll. 207–328 = the sleep test, the plant of rejuvenation, return to Uruk)

The critical edition by **Andrew R. George** (editor and translator), revised by Geraldina Rozzi and Enrique Jiménez – an updated, digital successor of George, *The Babylonian Gilgamesh Epic* (OUP 2003; cited in the notes as RN117), including joins and NABU notes up to 2026. 328 lines, 18 manuscripts (Nineveh, Aššur, Kalḫu, Babylon), 112 philological notes, 518 lemmas.

| File | What |
|---|---|
| `reading-edition.md` | **Start here.** Per line: normalized Akkadian, George's English translation, lemma glosses, notes, parallel lines, all manuscript transliterations. |
| `chapter.atf` | The same edition in ATF (the standard cuneiform transliteration format). |
| `glossary.md` | All 518 lemmas with eBL dictionary meanings (incl. stem-specific meanings) and the lines where they occur. Note: the short gloss in the reading edition is the lemma's main (usually G-stem) meaning – check the glossary for D/Š/N stems (e.g. *umaššar* is D of *wašāru* = "to release"). |
| `manuscripts.md` | Sigla ↔ museum numbers ↔ George 2003 sigla (e.g. NinNA2a = K 3375 = George's J₁ – the famous "Flood Tablet"). |
| `bibliography.md` | Resolves the `[RN117: 889]`-style keys in the notes (RN117 = George 2003, with page). |
| `_raw/` | Raw API responses (chapter JSON 9 MB, text metadata, 518 dictionary entries, bibliography items). |

**Usefulness:** this is the best available base text for Tablet XI – better than any printed edition, as it is George's own edition updated through 2026. What it lacks: George's full line commentary (in the 2003 book, vol. 2, pp. 878–897 for Tablet XI) – the notes here quote it only selectively.

### Added 2026-10-16 (second fetch, for the flood corpus)
| Folder | Text | Lines | Editors / translator |
|---|---|---|---|
| `Atrahasis-OB-I/` | Atra-ḫasīs OB Tablet I, "When Gods Were Man" | 333 | E. Jiménez, G. Rozzi (ed.); translation B. R. Foster |
| `Atrahasis-SB-I/`, `-SB-II/`, `-SB-III/` | Atra-ḫasīs, SB/Assyrian recension tablets | 120 / 116 / 60 | (see each file's header) |
| `Atrahasis-MB-Bab2/`, `-MB-Priv/`, `-MB-Ug2/` | MB Atra-ḫasīs fragments (Babylon, private collection, Ugarit) | 25 / 9 / 13 | |
| `Erra-SB-I/` | Erra and Išum, Tablet I (Marduk: "in my anger … I caused a flood", I 132ff) | 191 | |
| `Gilgamesh-SB-I/` | Gilgameš SB I (prologue: "he brought back a report from before the flood") | | George |

The other eBL Atra-ḫasīs chapters (OB II, OB III, OB Schøyen, SB IV–X, NA, other MB) had **no lines** on 2026-10-16: the edition is in progress. Re-check with `ebl_fetch.py`.

### Added 2026-10-16 (third fetch: Enūma eliš, for the creation corpus)
| Folder | Text | Lines | Editors / translator |
|---|---|---|---|
| `Enuma-elish-SB-I/` … `Enuma-elish-SB-VII/` | *Enūma eliš* ("Poem of Creation", eBL `L/1/2`), Standard Babylonian, Tablets I–VII | 162 / 162 / 138 / 146 / 158 / 166 / 166 = 1,098 | A. C. Heinrich (ed.), with Z. J. Földi and E. Jiménez (revision); translation B. R. Foster (with A. A. Fadhil; Arabic for I and VII) |

- 23–75 manuscripts per tablet (Nineveh, Aššur, Kiš, Sippar, Babylon, Uruk, school tablets and commentaries). Each folder has the usual files (`reading-edition.md`, `glossary.md`, `manuscripts.md`, `bibliography.md`, `chapter.atf`, `_raw/`).
- **Variant reconstructions:** eBL gives some lines two reconstructions (e.g. I 40: *qūlu liššakin-ma i niṣlal nīnu* and, in other manuscripts, *[…] mūšiš lū nēḫet*). `ebl_fetch.py` was fixed on 2026-10-16 to print them (`**N (variant, other manuscripts):**`) with their manuscripts; before, the second variant and its manuscripts were silently dropped. Count per tablet: I 8, II 2, III 2, IV 3, V 3, VI 11, VII 7.
- **Parallel lines:** eBL lists, per line, the other lines of the poem that repeat it (Tiāmat's army I 129–162 = II 15–48 = III 19–52 = III 77–110, Marduk's conditions II 156–162 = III 58–64 = III 116–122, etc.). The project uses them to verify that repeated lines are translated identically.
- **Usefulness:** the base text of the creation corpus project `סיפורי-הבריאה-המסופוטמיים/1-אנומה-אליש/`. It supersedes King 1902, Langdon 1923 and Talon 2005, and incorporates many fragments that Lambert 2013 and Kämmerer & Metzler 2012 did not have. The eBL translation (Foster) is a rank-3 check; Lambert 2013 (*Babylonian Creation Myths*) is not available (paid).
- **License:** as for the other eBL editions (treated as copyrighted; gitignored by `eBL/*/`).

### Added 2026-10-16 (creation corpus, project 2)
| Folder | Text | Lines | Editors / translator |
|---|---|---|---|
| `Adapa-MB/` | *Adapa*, Middle Babylonian (Amarna, VAT 348 = EA 356), eBL `L/1/7` | 78 (primed numbering 1′–78′; obv. 1′–37′, rev. 38′–78′ approx.) | T. D. N. Mitto (ed.), rev. Z. J. Földi, A. C. Heinrich, E. Jiménez; translation B. R. Foster |
| `Adapa-SB/` | *Adapa*, Standard Babylonian / NA fragments (MLC 1296, K 15072, K 8743, K 8214, K 9994; Rm 618 quotation) | 97 | same |
Fetched with `tools/ebl_fetch.py L 1 7 "Middle Babylonian" -` and `… "Standard Babylonian" -`. Gitignored (§8). The eBL introduction mentions the Sumerian Adapa (Meturan and Nippur) and parallels to it in the notes; that version is not in eBL's corpus and was not fetched.

### Added 2026-10-17 (the Gilgameš corpus, `אפוס-גילגמש/`)
| Folder | Text | Lines (eBL labels) | Editors / translator |
|---|---|---|---|
| `Gilgamesh-SB-II/` … `Gilgamesh-SB-X/`, `Gilgamesh-SB-XII/` | *Poem of Gilgameš* (eBL `L/1/4`), Standard Babylonian Tablets II–X, XII (I and XI were fetched on 2026-10-16) | II 187, III 209, IV 175, V 274, VI 183, VII 219, VIII 206, IX 137, X 325, XII 139 | A. R. George (ed.), rev. G. Rozzi, E. Jiménez; translation George |
| `Gilgamesh-OB-VA-BM/`, `-OB-II/`, `-OB-III/`, `-OB-Schoeyen2/`, `-OB-Nippur/`, `-OB-Harmal1/`, `-OB-Ishchali/`, `-OB-Harmal2/`, `-OB-IM/` | the Old Babylonian chapters (`"Old Babylonian" "VA+BM"`, `"II"`, `"III"`, `"Schøyen₂"`, `"Nippur"`, `"Harmal₁"`, `"Ishchali"`, `"Harmal₂"`, `"IM"`) | 87, 145, 219, 94, 26, 21, 47, 59, 45 | George (with A. C. Heinrich, M. Schlegelmilch and others, per file header) |
Fetched with `tools/ebl_fetch.py L 1 4 "Standard Babylonian" <T> …` and `… "Old Babylonian" "<name>" …` (folder names ASCII: ₁ → 1, ø → oe, + → -). eBL also has OB UM, Schøyen₁, Schøyen₃, CUNES, SM and thirteen MB/NA chapters (`curation-surveys/availability-survey--2026-10-16.md`), not fetched. Gitignored (§8). **Usefulness:** the base texts of the Gilgameš corpus; the `Parallels:` field links every repeated line across SB tablets and to the OB/MB versions, which `אפוס-גילגמש/verify.py` uses. Note: lemma slips occur (I 100 *ṣēri* lemmatized "back").

### Added 2026-10-19 (the wisdom corpus, `ספרות-החכמה-והצדיק-הסובל/`)
| Folder | Text | Lines (eBL labels) | Editors / translator |
|---|---|---|---|
| `Ludlul-SB-I/` … `Ludlul-SB-V/` | *Ludlul bēl nēmeqi* ("Righteous Sufferer", eBL `L/2/2`), Standard Babylonian, Tablets I–V | I 120, II 120, III 121 (110, then `a+1`, `a+2`, `b+1`, 113–120), IV 53 (1, `a+1`–`a+30`, `b+1`, `c+1`–`c+17`, `d+1`–`d+10`; very fragmentary), V 120 = 534 | A. Hätinen (ed.), rev. Z. J. Földi, A. C. Heinrich, E. Jiménez, T. D. N. Mitto; translation B. R. Foster |
| `Theodicy-SB/` | *The Babylonian Theodicy* (eBL `L/2/1`, ancient title "O sagacious [brother], come, let me tell you"), 27 stanzas of 11 lines | 288 labels, 1–297 (`109-110` and `111-119` are range labels for lost lines) | A. C. Heinrich and T. D. N. Mitto (ed.), rev. E. Jiménez; translation B. R. Foster, W. Khatabe, W. Zerkly |
Fetched 2026-10-19 with `tools/ebl_fetch.py L 2 2 "Standard Babylonian" <I…V> …` and `L 2 1 "Standard Babylonian" - …`. 8–41 manuscripts per Ludlul tablet (Nineveh, Aššur, Kalḫu, Ḫuzirīna, Sippar, Babylon, school tablets, the Nineveh commentary quoted as `NinNAQuo2`); 25 for the Theodicy, including **the ancient commentary `BabaLBCom1`** (= BM 66882+, the Borsippa commentary of CCP 1.4; each line's gloss is in its ATF). eBL numbering follows Hätinen's new edition: Tablets IV and V differ from Lambert 1960 and partly from Oshima 2014 (eBL notes such as "Previous line numbers as section e (e+1-12)" give the old numbers). **Usefulness:** the base texts of the wisdom corpus; more complete than Lambert (BWL) and Oshima 2014. Gitignored (§8).

### Added 2026-10-21 (the wisdom corpus, Round 3 run 4)
| Folder | Text | Lines (eBL labels) | Editors / translator |
|---|---|---|---|
| `Shamash-Hymn-SB/` | *Great Prayer to Šamaš* (eBL `L/3/4`, "Illuminator of the whole of heaven") | 200 | G. Rozzi (ed.), rev. T. D. N. Mitto, A. C. Heinrich, E. Jiménez; translation B. R. Foster |
| `Counsels-of-Wisdom-SB/` | *Counsels of Wisdom* (eBL `L/2/3`) | 159 (1–54, A+1–A+105) | Zs. J. Földi (ed.), rev. Heinrich, Jiménez, Mitto; translation Foster |
| `Dialogue-of-Pessimism-SB/` | *Dialogue of Pessimism* (eBL `L/2/4`, "Servant, do what I say") | 93 (1–38, a+1–a+7, 39–86) | A. A. Fadhil (ed.), rev. Mitto, Földi, Hätinen, Jiménez, Rozzi; translation Foster, E. A. Sarabia, W. Khatabe (+ Latin, Arabic) |
Fetched 2026-10-21 with `tools/ebl_fetch.py L 3 4 …`, `L 2 3 …`, `L 2 4 "Standard Babylonian" - …`; regenerated 2026-10-22 after the `ebl_fetch.py` fix for logogram-initial lines (no normalization changed). Translated in `../../ספרות-החכמה-והצדיק-הסובל/` projects 3–5.

### Added 2026-10-21 (the netherworld corpus, `העולם-התחתון/`)
| Folder | Text | Lines (eBL labels) | Editors / translator |
|---|---|---|---|
| `Descent-of-Ishtar-SB/` | *Ištar's Descent* (eBL `L/1/8`), Standard Babylonian | 148 (1–138, 11a, 12a, 18a, 23a, 97a, 103a, 118a–c, 137a) | A. Setälä (ed.), rev. Z. J. Földi, A. Hätinen, E. Jiménez, G. Rozzi; translation B. R. Foster |
| `Descent-of-Ishtar-NA/` | the Neo-Assyrian chapter (AššNA1 = VAT 13833, the *nargallu*'s tablet from Assur: another opening of the poem) | 11 | (as above) |
Fetched with `tools/ebl_fetch.py L 1 8 "Standard Babylonian" -` and `… "Neo-Assyrian" -`. Manuscripts: NinNA1 (K 162), NinNA2 (K 7600), AššNA1a (VAT 9729 = KAR 1), AššNA1b (VAT 11269). eBL links its lines to Gilgameš VII 184–191 (= 4–11), VII 102–119 (≈ 103–108), Nergal and Ereškigal (L I.6) and an incantation (BM 41291, 70–74), and to an "MA" chapter it does not publish. Lemma slips met: *ḫazīqatu* "headcloth" for *ḫalziqqu* "waterskin" (98–99); line 137a has an empty normalization. **Usefulness:** the base text of `העולם-התחתון/1-ירידת-אישתר/`. Gitignored (§8).

### Added 2026-10-21 (the netherworld corpus, Round 3 run 5: Nergal and Ereškigal, `העולם-התחתון/3-נרגל-וארשכיגל/`)
| Folder | Text | Lines (eBL labels) | Manuscripts |
|---|---|---|---|
| `Nergal-and-Ereshkigal-MB/` | *Nergal and Ereškigal* (eBL `L/1/6`), Middle Babylonian, Tell el-Amarna | 87 (1–17, a+1–a+44, b+1–b+26) | AmaMB1a = BM E29865, AmaMB1b = VAT 1611 |
| `Nergal-and-Ereshkigal-SB/` | Standard Babylonian (Sultantepe, Uruk, Babylon) | 333 (a+1–a+51, b+1–b+50, c+1–c+65, d+1–d+115, e+1–e+51, f+1) | HuzNA1a–c (SU 1951/108, 163, 18A), UrkHel1 = IM 74391, BabLB1 = BM 39743 and others |
Fetched with `tools/ebl_fetch.py L 1 6 "Middle Babylonian" -` and `… "Standard Babylonian" -`. Editor T. D. N. Mitto (rev. Hätinen, Jiménez, Rozzi, Földi). The MB has only **Mitto's German** translation, the SB Foster's / Mitto's English and Mitto's German: `ebl_fetch.py` prints a non-English translation as `**T (de):**` since 2026-10-21 (before, it printed only English, so the MB looked untranslated). Lemma slip met: *agû* "crown" for a tool (SB b+20). **Usefulness:** the base text of `העולם-התחתון/3-נרגל-וארשכיגל/`. Gitignored (§8; built-in `sources_sync.py` rule).

### Added 2026-10-21 (the legends-of-kings corpus, project 3: Etana, `אגדות-מלכים/3-אגדת-אתנה/`)
| Folder | Text | Lines (eBL labels) | Manuscripts |
|---|---|---|---|
| `Etana-OB-Morgan/` | *Etana* (eBL `L/1/9`), Old Babylonian, the "Morgan" tablet | 54 (1–16, a+1–a+13, b+1–b+16, c+1–c+9) | BabaOB1 = MLC 1363 |
| `Etana-OB-Susa/` | Old Babylonian, the Susa tablet | 48 (1–24, a+1–a+24) | SusOB1 = Sb 9469 |
| `Etana-MA-Assur/` | Middle Assyrian, Aššur | 160 (a+1 … i+18) | AššMA1–4 = Ist-A 142, VAT 10291, VAT 10137, VAT 10529 (Haul 2000 MA-I–IV) |
| `Etana-SB-I/`, `-SB-II/`, `-SB-III/` | Standard Babylonian, Tablets I–III (Nineveh) | 40 / 152 / 131 | NinNA1–7 per tablet (K 2606, K 8563, K 8572 + the "Marsh tablet", K 2527, K 1547, 1882,0323.6, K 3651, Rm 522 …; Novotny 2001's sigla in `manuscripts.md`) |
Fetched 2026-10-21 with `tools/ebl_fetch.py L 1 9 "Old Babylonian" Morgan|Susa`, `… "Middle Assyrian" Aššur`, `… "Standard Babylonian" I|II|III` (slow: one request per dictionary word, ~15 min in all). Edition: Z. J. Földi (ed.), rev. A. Hätinen, E. Jiménez, G. Rozzi, with J. Novotny's digital edition; translation B. R. Foster. 585 lines in all; the end of the epic is lost. eBL's `Parallels:` field links the versions line by line (OB Morgan 1–14 ≈ SB I 8–16; OB Susa ≈ MA b ≈ SB II 1–72; MA d–f ≈ SB II 133–152; MA h–i ≈ SB III). Not available: Kinnier Wilson 1985/2007, Haul 2000, Novotny 2001 (SAACT 2), Dalley 1989 (cited through eBL's notes only). License: as the other eBL editions (gitignored by `eBL/*/`; restored by the built-in `sources_sync.py` rule).

### Added 2026-10-21 (the prophecy-and-kingship corpus, `נבואה-ומלכות/2-עצה-לנסיך/`)
| Folder | Text | Lines (eBL labels) | Manuscripts |
|---|---|---|---|
| `Advice-to-a-Prince/` | *Advice to a Prince* (eBL `L/2/5`), Standard Babylonian, chapter `-` | 55 (1–55; 45 has no normalization) | NinNA1 = DT 1, NipNB1 = IM 77087, NinNBQuo1 = K 8681, NinNAQuo1 = K 10182 |

Fetched with `tools/ebl_fetch.py L 2 5 "Standard Babylonian" -`. Edition T. D. N. Mitto (rev. Z. J. Földi, A. Hätinen, A. C. Heinrich, E. Jiménez); translation B. R. Foster.

### Added 2026-10-21 (the witchcraft-and-incantations corpus, `כשפים-ולחשים/1-מקלו/`)
| Folder | Text | Lines (eBL labels) | Manuscripts |
|---|---|---|---|
| `Maqlu-I/` … `Maqlu-VIII/`, `Maqlu-RT/` | *Maqlû* (eBL `Mag/1/1`), Standard Babylonian, Tablets I–VIII and the Ritual Tablet | I 152, II 231, III 202, IV 155, V 181, VI 161, VII 198, VIII 133 (63 numbered lines, then the fragments `A+1`–`A+46`, `B+1`–`B+22`), RT 182 (`1`, then `2'`–`180'`) = 1,595 | Nineveh (NinNA…), Aššur, Ḫuzirīna, Sippar, Nippur, Babylon, Uruk, school tablets and the Aššur commentary (`AššNACom…`); `manuscripts.md` per tablet |

Fetched 2026-10-21 (re-generated 2026-10-23) with `tools/ebl_fetch.py Mag 1 1 "Standard Babylonian" <I…VIII|RT> …`. Edition T. Abusch (ed.), D. Schwemer (revision); translation Abusch. **eBL lemmatized only Tablet I** (152 lines, 335 dictionary words): for II–RT, `glossary.md` is empty and the reading edition has no **L:** lines – use `כשפים-ולחשים/maqlu_tools.py lem` (ORACC cmawro's glossary, same editors). **Converter fix:** Maqlû's incantation-opening lines (`1. %sb EN₂ %n …`), its rubrics (`36a. %sb KA.INIM.MA …`) and lines with no language marker (`160b. KA.INIM.MA ina muhhi …`, `121a. [...] ...`) were missed by `ebl_fetch.py`, and their manuscripts glued to the line before; fixed 2026-10-21/23 (`tools.md`). The reading edition prints N without the `%sb` / `%n` markers (`EN₂ nuska šurbû …`, `… TU₆ EN₂`). **Usefulness:** the base text of Maqlû; the only complete open edition (Abusch 2016, *The Magical Ceremony Maqlû*, AMD 10, Brill, is paid; Abusch 2015, SBL WAW 37, is not ours, guidelines §2.3). Gitignored (§8; built-in `sources_sync.py` rule).

### Added 2026-11-14 (Round 8 run 4: the legends-of-kings corpus, project 8: Anzû, `אגדות-מלכים/8-אפוס-אנזו/`)
| Folder | Text | Lines | Notes |
|---|---|---|---|
| `Anzu-OB-II/`, `Anzu-OB-III/` | *Anzû* (eBL `L/1/10`), Old Babylonian II, III (Susa) | 82 / 35 | ed. Heinrich, rev. Mitto, Jiménez, Hätinen; tr. Foster |
| `Anzu-SB-I/`, `-SB-II/`, `-SB-III/` | Standard Babylonian I–III | 201 / 154 / 155 | |
| `Anzu-NA/` | Neo-Assyrian, Sultantepe (Ḫuzirina) | 67 | cited by eBL as NA "-" |
© eBL, git-ignored; restored by `sources_sync.py` (built-in rule). No empty N lines (checked).

### Added 2026-12-23 (Round 12 run 5: the hymns-and-prayers corpus, projects 6–11, `הימנונות-ותפילות-אכדיים/`)
All "Standard Babylonian"; © eBL, git-ignored; restored by `sources_sync.py` (built-in rule). The code is the text's key in `hymn_tools.py`; `base.tsv` in each folder is made by that tool.

| Folder | eBL text and chapter | Code |
|---|---|---|
| `Shuila-Ishtar-1/` | `Mag/2/13`, chapter `1` | SI1 |
| `Shuila-Ishtar-2/` | `Mag/2/13`, chapter `2` | SI2 |
| `Shuila-Ishtar-3/` | `Mag/2/13`, chapter `3` | SI3 |
| `Shuila-Ishtar-4/` | `Mag/2/13`, chapter `4` | SI4 |
| `Shuila-Ishtar-5/` | `Mag/2/13`, chapter `5` | SI5 |
| `Shuila-Ishtar-8/` | `Mag/2/13`, chapter `8` | SI8 |
| `Shuila-Ishtar-10/` | `Mag/2/13`, chapter `10` | SI10 |
| `Shuila-Ishtar-11/` | `Mag/2/13`, chapter `11` | SI11 |
| `Shuila-Ishtar-12/` | `Mag/2/13`, chapter `12` | SI12 |
| `Shuila-Ishtar-13/` | `Mag/2/13`, chapter `13` | SI13 |
| `Shuila-Ishtar-23/` | `Mag/2/13`, chapter `23` | SI23 |
| `Shuila-Ishtar-31/` | `Mag/2/13`, chapter `31` | SI31 |
| `Shuila-Adad-1a/` | `Mag/2/1`, chapter `1a` | SA1a |
| `Shuila-Adad-1b/` | `Mag/2/1`, chapter `1b` | SA1b |
| `Shuila-Adad-2/` | `Mag/2/1`, chapter `2` | SA2 |
| `Shuila-Adad-4/` | `Mag/2/1`, chapter `4` | SA4 |
| `Shuila-Anu-1/` | `Mag/2/2`, chapter `1` | SN1 |
| `Shuila-Belet-ili-1/` | `Mag/2/3`, chapter `1` | SB1 |
| `Shuila-Belet-ili-2/` | `Mag/2/3`, chapter `2` | SB2 |
| `Shuila-Damkina-1/` | `Mag/2/4`, chapter `1` | SD1 |
| `Shuila-Ea-1a/` | `Mag/2/6`, chapter `1a` | SE1a |
| `Shuila-Ea-2/` | `Mag/2/6`, chapter `2` | SE2 |
| `Shuila-Enlil-1a/` | `Mag/2/7`, chapter `1a` | SL1a |
| `Shuila-Enlil-1b/` | `Mag/2/7`, chapter `1b` | SL1b |
| `Shuila-Gula-1a/` | `Mag/2/11`, chapter `1a` | SG1a |
| `Shuila-Gula-1b/` | `Mag/2/11`, chapter `1b` | SG1b |
| `Shuila-Shamash-1/` | `Mag/2/31`, chapter `1` | SS1 |
| `Shuila-Shamash-2/` | `Mag/2/31`, chapter `2` | SS2 |
| `Shuila-Shamash-3/` | `Mag/2/31`, chapter `3` | SS3 |
| `Shuila-Shamash-5/` | `Mag/2/31`, chapter `5` | SS5 |
| `Shuila-Shamash-6/` | `Mag/2/31`, chapter `6` | SS6 |
| `Shuila-Kakkabu-1/` | `Šui/1/14`, chapter `1` | SK1 |
| `Shuila-Kakkabu-5/` | `Šui/1/14`, chapter `5` | SK5 |
| `Shuila-Dilbat-1/` | `Mag/2/5`, chapter `1` | – (not translated: 41 % readable) |
| `Bullussa-rabi-Gula-SB/` | `L/3/7`, chapter `-` | BG |
| `Syncretistic-Gula-SB/` | `L/3/12`, chapter `-` | SYG |
| `Great-Prayer-Nabu-SB/` | `L/3/5`, chapter `-` | GPN |
| `Great-Prayer-Ishtar-SB/` | `L/3/9`, chapter `-` | GPI |
| `Ninurta-as-Savior-SB/` | `L/3/10`, chapter `-` | NS |
| `Macranthropic-Ninurta-SB/` | `L/3/13`, chapter `-` | NM |
| `Syncretistic-Ishtar-SB/` | `L/3/8`, chapter `-` | SYI |
| `Eris-summi-Marduk-SB/` | `L/3/11`, chapter `-` | ESM |
| `Queen-of-Nippur-SB/` | `L/3/6`, chapter `-` | QN |
| `Elevation-of-Babylon-SB/` | `L/1/3`, chapter `-` | EB |
