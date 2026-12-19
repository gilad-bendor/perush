# Round 9 – the lead's final report (2026-12-19)

Orchestrator: session `Round9: …` (branch `translation-round-9`), from 2026-11-15 22:26 UTC to 2026-12-19. Plan:
`translation-program.md`, "Round 9". Log: `reports/round-9/orchestrator-log.md`.

## Done – all six runs (≈ 10,700 new lines, every one independently reviewed)

| Run | Texts | Where | Lines | Report |
|---|---|---|---|---|
| 1 (RV3) | the Rigveda, Book 3, whole (62 hymns) | `הוודה-והאווסטה/10-ריגוודה-ספר-ג/` | 2,357 pādas | `run-1.md` |
| 2 (SU2) | Ur III kingship: Šulgi B, C, D, E, X; the Death of Ur-Namma; the Sumerian King List whole + the Rulers of Lagaš | `אגדות-מלכים/` 12–14 (the flood references' excerpts kept identical) | 2,256 | `run-2.md` |
| 3 (UP1) | the Aitareya, Taittirīya, Kauṣītaki, Kena, Īśā, Muṇḍaka, Praśna, Māṇḍūkya, Śvetāśvatara Upaniṣads, each whole; the Aitareya Brāhmaṇa 7–8 whole | `הוודה-והאווסטה/` 11–20 | 2,725 | `run-3.md` |
| 4 (EG2) | papyrus Prisse (Kagemni's end, Ptahhotep), papyrus Sallier II (Amenemhat, the Satire of the Trades, the Nile hymn), Any, Neferti, Khakheperreseneb | `חכמה-ובריאה-במצרים/` 11–15 | 668 | `run-4.md` |
| 5 (LE1) | the Ugaritic corpus completed: the remaining myths and charms, divination and horse medicine, 20 rituals, 51 letters (89 tablets) | `מיתוסים-אוגריתיים/` 2, 7, 8, 9 | 2,069 | `run-5.md` |
| 6 (LE2) | the Words of Ahiqar whole; the Mibtaḥiah archive (10 deeds); the community letters (9) – the folder's first Aramaic | the new corpus `ארמית-מיב/` | 608 | `run-6.md` |

Not done: the Ananiah archive (in run 6's plan; no open base); the passages DCS omits in run 3 (marked at their lines).

## The lead's finalization
- **Harmonization** (`harmonization--2026-12-19.md`; brief `harmonization-brief.md`, plan `finalization-plan.md`):
  three batches one after another in range A – A Egyptian (9 rows, 19 `>` lines; four gate workarounds fixed in
  `egypt_tools.py`), B Sumerian / Akkadian / Ugaritic / Aramaic (5 rows, 78 lines in 8 corpora: *nam-lugal* `מַלְכוּת`,
  *unken* `אֲסֵפָה`, *šukur* `חֲנִית`, *mitum* `מִתּוּם`, Ninsumun `נִינְסוּן`), C Vedic (13 rows, 72 lines; the `נא` and √yā
  rules). Guidelines §6.7 ("after Round 9") and §5.2 ("The Round 9 finalization").
- **Every verifier** (one agent, one script: 60 runs): 55 pass; `check_bible_quotes.py` over all 2,565 `.md` files of
  the folder: 0 problems. The 5 failures, none a line of this round:
  - eBL changed three editions under finished translations since our copies of 2026-10-24: Etana OB (OBM.13 `<ana>`),
    Erra I (190 lines against our 191), Maqlû RT 170′ (`(u)`) – recorded in each `project.md`, not re-based;
  - the Avestan prayers Y 27.13–15 (`avesta_tools.py verify` and `selftest`): their base is TITUS's, unreachable.
  The ŚB 1.2.3 / 1.8.1 and AB 7.13–18 base checks of the Vedic tool read their annotated files while TITUS is down.
- **A tool bug caught**: on a fresh VM `vedic_tools.py convert` emptied the committed DCS tables (a missing git-ignored
  input); restored and guarded.
- STATUS, history (changelog), the plan rows (by the runs), this report; `questions-for-user.md`.

## The quota and the four-week gap
Range B, 15–16 Nov: runs 1, 2, 4 side by side (one agent each) until all three hit the 5-hour limit at ≈ 01:00 UTC
(HTTP 429; reset 03:00 UTC). **No session – children or parent – was woken again until Mon 14 Dec 20:17 UTC**, outside
the ranges, on fresh VMs: four weeks of ranges unused, cause unknown (every later state read `allowed`). Nothing was
lost (every branch pushed). Range A, 18–19 Dec: runs 4, 2, 1 resumed one at a time (most advanced first), then 5, 6, 3
launched as slots freed (run 3 last, because its base host TITUS was down – its coordinator found the texts in DCS),
then the finalization; no further stop.

## What the round shows of the ancient mind (from the runs' reports)
The Egyptian father teaching his son to *hear*, and Any's son arguing nature against teaching; Šulgi's kingship sung
as superhuman feats, and Ur-Namma's death as a cosmic wrong; the King List's measured time from the descent of kingship;
Viśvāmitra's hymns to Agni and Indra and the Upaniṣads' turn from the rite to the self; Ugarit's horse doctors, diviners
and letter-writers, and Elephantine's Judean families, their deeds and their temple petition. The Bible parallels are
in each corpus's `parallels-index.md`.

## Questions for the user
`reports/round-9/questions-for-user.md`: Jamison's commentary (a person must save it); the network (TITUS and four
other hosts); run 3's two renderings settled by the lead (*bráhman* `נֹסַח`, *abhiṣeka* `יציקה`). Still open from
Round 8: AVS1 (the Yasna's Young Avestan chapters) waits for the user's approval.

## Layout
New translations have no layout module, and several changed ones have an obsolete `SOURCE_MD5` (Egyptian projects 1, 4,
6, 9, 10; the flood references; others touched by the harmonization): a layout session's work.

## Next
Round 10 (`translation-program.md`), launched as its own session after this round's squash into `main`.
