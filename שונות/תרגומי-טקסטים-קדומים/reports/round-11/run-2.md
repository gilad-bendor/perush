# Round 11, run 2 – Inana's hymns and songs (report)

Session `Round11/Run2: Inana – Enheduana, Iddin-Dagan A, the Dumuzid–Inana songs`, branch `translation-round-11-run-2`;
2026-12-22 22:51 – 2026-12-23 ≈ 04:00 UTC, outside the time ranges by the user's waiver, one agent at a time.

## Done
The new corpus **`הימנוני-אינאנה-ושיריה/`** (plan row SU4; candidates sumer-03, sumer-10, sumer-05): 25 texts, 2,134 entries, a first draft.

| Project | Text (key, ETCSL) | Entries |
|---|---|---|
| `1-אנחדואנה/` | Inana C (INC, 4.07.3; 41 of its 274 lines are lost) | 233 |
| | The Temple Hymns (TH, 4.80.1; 42 hymns) | 537 |
| `2-אידין-דגן-א/` | Iddin-Dagan A (IDA, 2.5.3.1) | 241 |
| `3-שירי-דומוזי-ואינאנה/` | Dumuzid–Inana A–J, O, P, R, T, W, Y, Z, B1, C1, D1 (DIA … DID1) | 1,000 |
| | Dumuzid and Enkimdu (ENK, 4.08.33); a balbale to Inana (BAL, 4.08.a) | 87 + 36 |

**Why a corpus of its own**, not `קולות-היום-יום/`: that corpus holds unguarded human voices, and its tool licenses the love vocabulary by Akkadian lemmas; these are hymns and sung cult
poetry of one goddess, all Sumerian. **Left out by a measured rule** (`inana_tools.py damage`; table in `corpus.md`): Dumuzid–Inana L, M, V, E1, F1 and segment D of P – so 22 of the plan's 27 songs.

Files: per project `annotated-<KEY>.rtl.md`, `translation--intro[-KEY].rtl.md`, `translation.rtl.md` (generated), `project.md` (decisions, proposals, reviews, the generated parallels tables);
corpus `corpus.md`, `renderings.md` (§5.1–§5.11), the two briefs, `inana_tools.py`, `build_parallels_index.py`, `parallels-index.md` (271 rows, key findings); 30 texts under `sources/ETCSL/`
(committed, CC BY-NC-SA); 3 print stubs in `הדפסה/הימנוני-אינאנה-ושיריה/`. Shared files updated once: STATUS, the plan row, guidelines §5.2 (a block) and §6.7 (a line), history, tools.md,
sources-registry §4.4ae. **Changed outside the corpus:** `מיתוסים-שומריים/myth_tools.py` takes the tool name printed in generated headers from a global (`TOOL`); its verifier and selftest pass.

Process: three translators, resumed part by part (seven parts); then **four fresh reviewers, none of whom had drafted**, for every text:

| Review | Texts | Lines changed |
|---|---|---|
| R1 | A B C D E G H I T W Y, Enkimdu | 32 of 516 |
| R2 | Z, BAL, O F J P R C1 B1 D1 | 42 of 607 (+ 4 in R1's songs) |
| R3 | Iddin-Dagan A; Inana C | 43 of 241; 30 of 233 |
| R4 | the Temple Hymns | 47 of 537 |

Then a consistency check by script (`lexmap` over all the texts): two lines aligned with the folder (IDA 95 `הבהמות הרבות של שַׁכַּן`, TH 436 `הרע`); the other pairs are splits by sense or were settled before.

## Verification
- `python3 -I -B הימנוני-אינאנה-ושיריה/inana_tools.py verify all --strict`: 25 keys, 0 problems. One note, justified: the Temple Hymns' refrain differs by the god's gender and one bracket (37, 133, 167, 196, 292, 301, 466).
- `inana_tools.py selftest`: OK. `build`: the three `translation.rtl.md` written from the `>` lines.
- `מיתוסים-שומריים/myth_tools.py verify all --strict` (5 keys) and `selftest`: OK, after the `TOOL` change. `קנון-בית-הטבלה/canon_tools.py verify all`: runs clean (not changed by this run).
- `tools/check_bible_quotes.py` on every `.md` of the corpus, the stubs and the six shared files: 0 problems.
- Not checked: the HTML / PDF pages of the stubs; no layout module (they print by the folder's default rule). No other corpus's verifier was run.

## Key findings
**The ancient mind.**
- *Love told through work*: the flax song walks from the garden plot to the bed, craft by craft, and only then asks "who will lie with me?"; the bride of C1 must *not* weave, spin or warp – she was not brought "to be my slave-girl".
- *The women's own oath* (B 13–26): right hand on the vulva, left hand at the head. *A quarrel is desire*, says the singer (I 23–24).
- *Dumuzid and Enkimdu*: the farmer will not fight, and brings gifts to the wedding; the song gives no verdict between shepherd and farmer.
- *J is not a love song*: Ĝeštin-ana mourns her brother and the singers are appointed (that this is the origin of the lament is our reading).
- *No one stands in for the goddess* in Iddin-Dagan A or D1; the bed has one stated purpose, "to decide the fate of the lands" (IDA 173), not the crops. "Sacred marriage" is the scholars' name.
- *Inana C* gives the goddess every power with its opposite, each "is yours, Inana", and the speaker says the same of herself: "I am yours" (246). The Louvre hymn to Ištar has the same refrain in Akkadian.
- *The Temple Hymns* address each house as a living being. The scribe's line counts, where they survive, fit ours in all but hymn 24 (7 for 8); the hymn to Šulgi's temple is marked "addition". The colophon (543–544,
  outside the count) says that Enheduana *tied* the tablet, not that she composed it.

**The Bible in the apparatus** (271 rows: 200 [equivalent], 67 [divergence], 4 [cognate]; none a source):
- 84 rows on the Song of Songs: "my sister", the honey of the mouth, the apple tree, the left hand at the head, the lover at the door, the body as ivory and lapis – the roles often changed (here he is the garden and the palm);
- the oath by the loins (B 21 ↔ Gen 24:2); Ezek 16:7–12 (C 42–43, T 11–24); Cain and Abel reversed (ENK ↔ Gen 4:2–8); the Queen of Heaven's roofs, cakes and libations (IDA 145–160 ↔ Jer 7:18; 19:13; 44:17–19);
- "I form light and create darkness" (INC 160 ↔ Isa 45:7); "do I not fill heaven and earth?" (TH 481 ↔ Jer 23:24); Kutha and Nergal (TH 180, 465 ↔ 2 Kgs 17:24, 30).
- English echoes with no Sumerian behind them: "male prostitutes" (IDA 45), "holy" for *kug*; no castration and no named rite in INC 80–90; *mar-uru₅* (INC 19, 29) is a storm, not the flood.

## Decisions taken (minor; recorded in `renderings.md` and the `project.md` files)
- Emesal words take the main dialect's Hebrew (*ze₂-ba* = *dug₃* `טוב`); *gal₄-la* `ערווה`, *ĝiš₃* `זכרות`: sexual lines say what the Sumerian says, the notes one plain sentence.
- *tuku* of a wife `קנה` (footnote: not a purchase); *šer₇-da* `עונש` (suffered) / `עבירה` (a deed); *šag₄-zig₃-ga* `נשיאת־הלב`, after Maqlû's *nīš libbi*; *šen* `קלחת`.
- The Temple Hymns: *muš₃* `מתחם`; the house addressed is masculine, a relative clause on a city's name feminine; 543 `קושרת הלוח – אֶנְחֶדּוּאַנָּה.`
- D 8–11: the friend, not Inana, speaks ("met *you*"), marked as probable. IDA 131: she, not the king, is chosen. INC 250: "you have made your great punishment known to my flesh".

## Questions for the user
None.

## Problems and skipped items
- **Quota:** the 5-hour limit (`rejected`) stopped the first translator at ≈ 23:15 UTC on 22 Dec, after one song; reset 00:20, the parent's RESUME at 00:26; nothing lost. From ≈ 03:15 UTC `allowed_warning` (five_hour); no
  overage. Two VM restarts, nothing lost.
- **The reviews were not all three separate passes:** R1 made one full reading and checked consistency by script; R4 read the Sumerian and the Hebrew side by side. R2 and R3 made separate passes.
- ORACC unreachable: no morphology; every verbal chain is our own analysis. The © editions (Sefati 1998, Sjöberg 1969 and 1975, Reisman 1973, Helle 2023) were not consulted; ETCSL's readings and emendations were not checked against them.
- Passages that stay uncertain, starred in the lines: the flax verb *ri* (retting or combing), the beers and milks of ENK 47–60, the ornaments of T, B1 55–56, INC 80–98, TH 328–362 and 407–415 (broken).
- `tools/check_bible_quotes.py` silently skips a book name written with a maqaf (`שמואל־ב`). One such reference was rewritten here; the tool itself was not changed (shared with the parallel runs) – a small fix for the lead.
- `sources_sync.py fetch` was started and not followed to its end (nothing in this run needs it); its first part listed eBL items as CHANGED and web.archive.org items as FAILED.

## Cross-corpus splits left for the lead
- *zeb* / *ze₂-ba*: `טוב` (here) / `ערב` (proverbs, letters). *tuku* (a wife): `קנה` (here, Enlil and Sud) / `נישא` (Enki and Ninhursaĝa).
- *nesaĝ*: `ביכורים` (here, the Lament for Sumer and Urim) / `ראשית` (the school canon, Gudea).
- *maš₂-anše*: `בהמות` (here, Hoe and Plough, Summer and Winter, Lugal-e) / `חיות` (the Lament for Sumer and Urim, Enlil A, Enki and the World Order).
- *muš₃*: `מתחם` (TH, INC 106) / `מראה` (canon). *silim* (a greeting): `שלום` / `בריא` (canon). *šer₇-da*: `עונש` / `עבירה`.
- *nitalam*, *mu-ud-na*: `בן־זוג` / `אשה`, `איש` (canon), `בעל` (Inana's Descent 384). *šen*: `קלחת` / `דּוּד`.
- *ni₂ te-en* `הצטנן` (the harmonization of 2026-12-22) also reads "caught a cold": IDA 103, TH 429, 459, Enlil A 76, Enmerkar; perhaps `צינן את עצמו`.
- *na-gada* / *nāqidu*: which way the loan went. Grain and Sheep 187 `מצאת אוּתוּ` is unvocalized and reads "you found Utu": `מִצֵּאת`.
