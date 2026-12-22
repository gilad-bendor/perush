# Round 10 – the lead's final report (2026-12-22)

Orchestrators: the Round 10 session of 2026-12-19 … 22, then `session_01UnH1L4NYNhsDFT8cR79pXS` (2026-12-22, 18:15 UTC on). Plan:
`translation-program.md`, "Round 10". Log: `reports/round-10/orchestrator-log.md`.

## Done – all seven runs (16,078 new lines, every text independently reviewed)

| Run | Texts | Where | Lines | Report |
|---|---|---|---|---|
| 1 (RV4) | the Rigveda, Book 4, whole (58 hymns) | `הוודה-והאווסטה/21-…` | 2,247 | `run-1.md` |
| 2 (SU3) | Lugal-e, Angim, Inana and Enki, Enlil and Ninlil, Enlil and Sud | the new corpus `מיתוסים-שומריים/` | 1,859 | `run-2.md` |
| 3 (EG3) | the Eloquent Peasant, the Man and his Ba, Ipuwer, the Late Ramesside Letters | `חכמה-ובריאה-במצרים/` 16–19 | 1,854 | `run-3.md` |
| 4 (HI2) | the Hittite prayers (15 texts) | the new corpus `תפילות-חתיות/` | 2,708 | `run-4.md` |
| 5 (AK2) | the Old Babylonian hymns and prayers (13 texts) | the new corpus `הימנונות-ותפילות-אכדיים/` | 1,649 | `run-5.md` |
| 6 (UP2) | the Bṛhadāraṇyaka Upaniṣad, whole | `הוודה-והאווסטה/22-…` | 2,707 | `run-6.md` |
| 7 (AVS1) | the Young Avestan Yasna: the Yasna is now whole | `האווסטה/` 4–7 | 3,054 | `run-7.md` |

Left out: the Hammurabi fragments UET 1 146 // VS 24 41 (too damaged).

## The finalization
- **Harmonization** (`harmonization--2026-12-22.md`): A Egyptian 110 lines, B Sumerian / Akkadian / Hittite 113, C Vedic / Avestan 91.
  No independent reader went over these 314 lines.
- **Verifiers**: 63 runs (every corpus tool, ten selftests), 60 pass. The three failures are eBL's changed editions, none a line of this
  round: Etana OBM.13; Erra I (51 source lines, and the gates that lose their licence with them); Maqlû VII 31 and RT 170′. Not re-based.
- **Not checked**: Vīdēvdād 2 and the Old Avestan lines against their base (CAB refuses connections; for the Old Avestan lines the tool tests the
  annotated files only). Atra-ḫasīs has no verifier (its build reports 0 problems).
- `check_bible_quotes.py` over every `.md` of the folder: 0 problems.

## What the round shows of the ancient mind (from the runs' reports)
Hunger is Death and the first word is "I am" (the Bṛhadāraṇyaka); a god's wildness is answered by a double, not by a punishment (Agušaya); the
sufferer who does not know his sin gets a task, not a reason; the Hittite king pleads with his gods as in a lawsuit; the peasant's
eloquence is kept talking for its own sake; faith is a spoken choice, and the war of good and evil is fought at home (the Yasna).

## Questions for the user
`reports/round-10/questions-for-user.md`. None blocks anything.

## Layout
The new translations have no layout module, and the source checksums of the rebuilt ones are stale: a layout session's work.

## Next
Round 11 (`translation-program.md`), launched as its own session after this round's squash into `main`; the user's waivers of 2026-12-22 go with it.
