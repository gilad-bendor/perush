# הימנוני אִינַנָּה ושיריה – Inana's hymns and songs (corpus)

**What:** the goddess whom the Sumerians sang more than any other. Inana overturns: she makes a man a woman and a woman a
man, darkens noon, gives and takes the crown (Inana C, a hymn that names Enheduana, daughter of Sargon). Her temples and
those of every great god are addressed one by one as living beings (the Temple Hymns, whose colophon names Enheduana as
the one who "tied the tablet together"). As the evening star she comes out over the land, the people pass before her, and
at the New Year the king lies with her (Iddin-Dagan A). And she is a girl with a lover, a mother and a door to be opened:
the songs of Dumuzid and Inana, among the oldest love songs we have – flax and lettuce, butter and milk, the bed, the oath of
women, the shepherd and the farmer. Round 11 run 2 (2026-12-22), plan row SU4 (`translation-program.md`), candidates
sumer-03, sumer-10, sumer-05 (`curation-surveys/program-2026-11/region--sumer.md`).

**Why a corpus of its own**, and not `קולות-היום-יום/`: that corpus is of unguarded human voices (Akkadian lyrics,
proverbs, letters) and its tool licenses the love vocabulary by Akkadian lemmas; these are hymns and sung cult poetry of
one goddess, all Sumerian, half of them royal or temple hymns. The love songs' reserved vocabulary was carried over from
there (`renderings.md` §4). Inana B and Inana and Ebiḫ stay in the school canon (`../קנון-בית-הטבלה/`), Inana and Enki
in the myths (`../מיתוסים-שומריים/`), Inana's Descent and Dumuzid's Dream in the netherworld corpus. The other Inana
hymns and Šu-Suen's love songs, if a later round takes them, belong here.

## Projects
| # | Folder | Texts (key, ETCSL, entries) |
|---|---|---|
| 1 | `1-אנחדואנה/` – the works that name Enheduana | Inana C (INC, 4.07.3, 233), the Temple Hymns (TH, 4.80.1, 537: 42 hymns) |
| 2 | `2-אידין-דגן-א/` – the hymn to Inana as the evening star | Iddin-Dagan A (IDA, 2.5.3.1, 241) |
| 3 | `3-שירי-דומוזי-ואינאנה/` – the songs of Dumuzid and Inana | 22 songs, 1,123: Dumuzid–Inana A–J, O, P, R, T, W, Y, Z, B1, C1, D1 (DIA … DID1, 4.08.01–30), Dumuzid and Enkimdu (ENK, 4.08.33), a balbale to Inana (BAL, 4.08.a) |

2,134 entries (ETCSL's composite lines).

**Left out, by a measured rule** (`inana_tools.py damage`; guidelines §1: a very short or highly damaged text is not a
candidate). A line is *readable* when at least 60% of its words stand outside brackets and lacunae and at least two words
remain. A song is left out when fewer than 60% of its lines are readable, or when it has fewer than 25 lines of which
fewer than a quarter are undamaged:

| Song | Lines | Readable | Undamaged | |
|---|---|---|---|---|
| Dumuzid–Inana L (4.08.12) | 6 | 50% | 0% | five line-middles |
| Dumuzid–Inana M (4.08.13) | 16 | 31% | 6% | line-beginnings of a *šir-namšub* |
| Dumuzid–Inana V (4.08.22) | 15 | 53% | 20% | |
| Dumuzid–Inana E1 (4.08.31) | 51 | 56% | 0% | no undamaged line; its readable part (B 4–16) is the toilette of Dumuzid–Inana C 3–18 in the third person: noted there |
| Dumuzid–Inana F1 (4.08.32) | 23 | 82% | 8% | every line loses its verb |
| Dumuzid–Inana P, segment D | 13 | 3 of 13 | | ETCSL: "unplaceable; possibly part of another composition" |

The near misses kept: P (64% readable), C1 (63%), F (64%), R (70%) – long songs with whole passages between their gaps.

## Status
First draft complete (Round 11 run 2, 2026-12-22/23): three translators' chains, then four independent reviews (R1–R4: 195 of 2,134 `>` lines changed; the sections "Review R…" of the
`project.md` files), not yet reviewed by the user. `inana_tools.py verify all --strict` and the quote checker: 0 problems. Report: `../reports/round-11/run-2.md`.

## Base, tools
- **Base (rank 1):** ETCSL composites (`../sources/ETCSL/<no>--…/`, from the OTA 2518 zip; CC BY-NC-SA 3.0).
- **Rank 2:** ETCSL's own TEI lemmas (`lemma[label]` per word). ORACC does not answer from the cloud: every analysis of a
  verbal chain is ours ("ניתוח שלנו"). The Akkadian glosses of Dumuzid–Inana A, H, I, T, C1, ENK and Inana C are ancient
  evidence for single words (rank 4).
- **Rank 3:** ETCSL's English (`inana_tools.py tr`), checked after drafting. The © editions (Sefati 1998, *Love Songs in
  Sumerian Literature*; Sjöberg 1969 and 1975; Reisman 1973; Helle 2023, *Enheduana*) are records only.
- **Tool:** `inana_tools.py` (built on `../מיתוסים-שומריים/myth_tools.py`); its `src` command shows how the whole folder
  rendered a Sumerian word.
- **Renderings:** `renderings.md` (binding); `translator-brief.md`, `reviewer-brief.md`.
- **Parallels:** `build_parallels_index.py` → `parallels-index.md`.

## Reading order
Project 3 first for the goddess as a girl (A, C, H, ENK), then Iddin-Dagan A for the goddess in the sky and the king in
her bed, then Inana C for her power; the Temple Hymns are a map to be read one house at a time.
