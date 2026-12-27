# The writings of Karkamiš and its neighbours (`כתבי-כרכמיש-ושכנותיה/`)

The folder's first Luwian: Iron Age inscriptions in the Hieroglyphic Luwian language, about 1000–700 BCE, from Karkamiš on the Euphrates, Tell Ahmar (Masuwari) beside it, Karatepe and Çineköy in Cilicia, and seven letters on lead strips found at Assur. After the fall of the Hittite empire its writing lived on in these small kingdoms, the Bible's own neighbours (Karkamiš, Hamath, Que).
Begun in Round 15 run 1 (HI7), 2026-12-26.

**Status (2026-12-27):** all 660 §§ drafted, reviewed after a blind reading, and read once more as Hebrew alone (`review-last-reading.md`). A first draft: the open points are in `../reports/round-15/run-1.md`.
**SU's speaker** is not named in what is left of it. That he is Suhi rests on its § 23, "my dear wife Wasti", beside Karkamiš A1b § 1, where Wasti calls herself the dear wife of Suhi, lord of the country (eDiAna, document 5; too short to be taken).

| Project | KEYs | Who speaks | §§ |
|---|---|---|---|
| `1-אזתיודה-ומלך-אדנה/` | KT (Karatepe 1, two copies), CN (Çineköy) | Azatiwada, a king's man who raised a kingdom; Warika, the king | 72 + 12 |
| `2-סוחי-וקתווה/` | SU, KA, KB, KC, KD, KE (Karkamiš A1a, A11a, A11b+c, A2+3, A12, A23) | Suhi; Katuwa, his son | 38 + 27 + 39 + 32 + 15 + 20 |
| `3-ירירי-וקמני/` | YA, YB, YC (A6, A15b, A7), MA, MB, MC (A31, A4a, Cekke), KO (Körkün), ZA (A5a) | Yariri, who ruled for the child Kamani; Kamani and his people; two gravestones and vows | 31 + 29 + 14 + 16 + 14 + 45 + 11 + 14 |
| `4-מלכי-תל-אחמר/` | HA, HB, HC (Tell Ahmar 6, Borowski 3, Aleppo 2), AR (Tell Ahmar 1) | Hamiyata, his "brother" Arpa, and a son of Ariyahina, whose house he had displaced | 35 + 11 + 26 + 31 |
| `5-מכתבי-אשור/` | LA, LB, LC, LD, LE, LF | a merchant to partners and family | 12 + 10 + 11 + 10 + 31 + 54 |

**660 §§.** One § = one entry. The plan's "1,160 §§" counted the fragments.

## The choice, by a measured rule (`luwian_tools.py measure`)
Scope: the texts that the plan and the survey name. Taken: at least 10 §§, and at least 75 % of them with two readable words that make 60 % of the §. The figure of 75 % was set after the shares were seen, between Karkamiš A15b (0.76, in) and A21 and Tell Ahmar 5 (0.71, out); no other text lies between 0.72 and 0.79.
- **Left out for damage (near misses first):** Karkamiš A21 (0.71), Tell Ahmar 5 (0.71), Karkamiš A13d (0.70), Tell Ahmar 2 (0.65), A24a (0.54), A15a, the 130 §§ of small Karkamiš fragments (0.17), the Tell Ahmar fragments (0.18).
- **Left out for length, though well preserved:** A4b (the Great King Uratarhunt), N1, Adana 1, Tilsevet, A14a, Tünp 1; and Karatepe 2–4. They say what the longer ones say; the notes may name them.
- **Out of the run's scope:** the texts of Tabal, Maraş, Malatya, Hama, Commagene, Amuq, Aleppo: a second part for a later round (Sultanhan, Bulgarmaden, Boybeypınarı, Arsuz 1–2, Kululu, Hama 4, Babylon 1 are well preserved).

## The base
eDiAna (`../sources/eDiAna/README.md`): text, lemma, gloss, parse; no translation. The licence is unclear, so the base is git-ignored with recipes. Karatepe 1: the line follows the first copy (Hu); the second (Ho) stands under it, aligned by content (the two are numbered differently).
**Not used:** the Phoenician of Karatepe and Çineköy (no open edition on disk).

## Tool
`luwian_tools.py` (a layer over `../הסיודוס/hesiod_tools.py`): `units`, `measure`, `brief`, `compile`, `verify`, `build`, `lemma`, `lexmap`, `grep`, `gates`, `selftest`.
