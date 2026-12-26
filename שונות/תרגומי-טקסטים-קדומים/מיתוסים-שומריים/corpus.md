# מיתוסים שומריים – the Sumerian myths of the gods (corpus)

**What:** the great narrative poems about the gods of Sumer, as the Old Babylonian schools of Nibru and Urim copied them
(c. 1800 BCE; the compositions are older): how a young god fought the mountain and made the land's order out of its
stones (Lugal-e), how he came home to his father's city in triumph (Angim), how a goddess took the arts of civilisation
from the god of wisdom by drinking with him (Inana and Enki), and how the chief god got his wife – once by force, and
punished for it, once by courtship and bride-gifts (Enlil and Ninlil; Enlil and Sud). Round 10 run 2 (2026-12-21),
plan row SU3 (`translation-program.md`), candidates sumer-02, sumer-08, sumer-04
(`curation-surveys/program-2026-11/region--sumer.md`). Round 14 run 4 (2026-12-26, SU7) added five tales: a goddess's
search for the man who lay with her asleep, a son's voyage to his father, a nomad god's wedding, a heron's lawsuit, a song to a fish.

## Projects
| # | Folder | Texts (key, ETCSL, entries) | Status |
|---|---|---|---|
| 1 | `1-מעשי-נינורתה/` – Ninurta's two epics | Lugal-e (LUG, 1.6.2, 712), Angim (ANG, 1.6.1, 208) | Round 10 run 2 |
| 2 | `2-אינאנה-ואנקי/` – Inana and Enki | Inana and Enki (IE, 1.3.1, 592; segments A–I, about 240 lines lost in ten gaps) | Round 10 run 2 |
| 3 | `3-נישואי-אנליל/` – Enlil's marriages | Enlil and Ninlil (ENL, 1.2.1, 154), Enlil and Sud (SUD, 1.2.2, 193: Version A in segments A–B, Version B `V.`) | Round 10 run 2 |
| 4 | `4-אינאנה-ושוכלטודה/` | Inana and Šu-kale-tuda (SKT, 1.3.3, 298) | Round 14 run 4 |
| 5 | `5-מסע-ננה-לניפור/` | Nanna-Suen's Journey to Nibru (NSJ, 1.5.1, 328) | Round 14 run 4 |
| 6 | `6-נישואי-מרטו/` | The Marriage of Martu (MTU, 1.7.1, 135) | Round 14 run 4 |
| 7 | `7-סיפורי-הביצה/` – tales of the marsh | The Heron and the Turtle (HRT, 5.9.2, 198; segments A–B, the end broken), The Home of the Fish (FSH, 5.9.1, 128; segments A–C) | Round 14 run 4 |

1,859 + 1,087 entries (ETCSL's composite lines; its variant lines inside the manuscript notes are not entries). The Enki myths
translated earlier stay in the creation corpus (`../סיפורי-הבריאה-המסופוטמיים/`: Enki and Ninḫursaĝa, Enki and Ninmaḫ,
Enki and the World Order), Enki's Journey to Nibru and Inana and Ebiḫ in the school canon (`../קנון-בית-הטבלה/`),
Inana's Descent and Dumuzid's Dream in the netherworld corpus.

## Base, tools
- **Base (rank 1):** ETCSL composites (`../sources/ETCSL/<no>--…/`, from the local OTA 2518 zip; CC BY-NC-SA 3.0).
- **Projects 4–7:** base = the same composites in ORACC's copy (`../sources/ORACC/epsd2-literary--Q000340 …`, CC0), **with lemma and morphology**;
  control: CDLI's single tablets (`../sources/CDLI/Sumerian-myths-II/`); rank 3: ETCSL's English, opened after the blind reviews. For projects 1–3 the zip that the fetch restores now holds the same data, unused so far.
- **Rank 2 (projects 1–3):** ETCSL's own TEI lemmas (`lemma[label]` per word), the ePSD2 glossary when reachable. **ORACC does not
  answer from the cloud and its zip is not local**: no ORACC morphology for these texts – every analysis of a verbal
  chain is ours, and the annotated files say so ("ניתוח שלנו").
- **Rank 3:** ETCSL's English (`myth_tools.py tr`), checked after drafting. The bilingual 1st-millennium recensions of
  Lugal-e and Angim (van Dijk 1983, Cooper 1978) and the editions of Inana and Enki (Farber-Flügge 1973), Enlil and
  Ninlil (Behrens 1978) and Enlil and Sud (Civil 1983) are © and not reachable: records only (`project.md`).
- **Tool:** `myth_tools.py` (verify, build, lines, tr, skel, rel, grep, lexmap, selftest; built on
  `../קנון-בית-הטבלה/canon_tools.py`, as `../אגדות-מלכים/ur3_tools.py`).
- **Renderings:** `renderings.md` (binding for every project); the translators' brief `translator-brief.md`; the
  reviewers' `reviewer-brief.md`.
- **Parallels:** `build_parallels_index.py` → `parallels-index.md` (from the annotated **הקבלה** bullets).

## Reading order
Enlil and Ninlil, Enlil and Sud (the gods' family: Enlil, his wife, their children Suen, Nergal, Ninazu, Enbilulu and
Ninurta); Lugal-e and Angim (Ninurta, Enlil's son); Inana and Enki (Eridug and Unug).
