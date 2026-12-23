# Round 12 – the lead's final report (2026-12-23)

Orchestrator: `session_01UnH1L3P377RfKrSeUFoc7S` (2026-12-23, 11:25 UTC on). Plan: `translation-program.md`, "Round 12". Log: `reports/round-12/orchestrator-log.md`.

## Done – all six runs (10,262 new lines, every text independently reviewed)

| Run | Texts | Where | Lines | Report |
|---|---|---|---|---|
| 1 (RV6) | the Rigveda, Book 6, whole (75 hymns) | `הוודה-והאווסטה/25-…` | 2,919 | `run-1.md` |
| 2 (SU5) | the Laments for Nibru and Eridug, Dumuzid and Ĝeštin-ana, Inana and Bilulu, Lu-diĝira's two elegies, A Man and his God, proverb collections 4, 5, 8, 13 | four corpora | 1,471 | `run-2.md` |
| 3 (HI4) | Anitta, the Annals and Testament of Ḫattušili I, the Palace Chronicle, the Proclamation of Telipinu, the Apology of Ḫattušili III | the new corpus `כתבי-המלכים-החתיים/` | 1,129 | `run-3.md` |
| 4 (EG5) | the love songs, the harpers' songs, papyrus Chester Beatty IV, the Aten hymns | `חכמה-ובריאה-במצרים/` 24–27 | 739 | `run-4.md` |
| 5 (AK3) | 43 Standard Babylonian hymns and prayers | `הימנונות-ותפילות-אכדיים/` 6–11 | 2,374 | `run-5.md` |
| 6 (AK4) | 92 pre-canonical Akkadian incantations | `כשפים-ולחשים/2-…` | 1,630 | `run-6.md` |

**Left out**, by rules measured by script, with the near misses named in the reports: badly damaged lines, stretches and texts of every run but the Rigveda. eBL lists 79 šuʾila prayers without lines yet;
the great snake incantation TIM 9 65 // 66a has no open transliteration; the hymns of Tutu, May and Suty are not in our Egyptian base.

## The finalization
- **Harmonization** (`harmonization--2026-12-23--round-12.md`): 282 lines – the Rigveda 183, Sumerian and Hittite 47, Akkadian 52.
- **What no reviewer had seen was read**: the 553 lines of the older Rigveda books that run 1's consistency pass had changed (25 of them corrected, and 85 other lines with the same faults), the lines each run changed after its reviews,
  and the heads and key findings of the incantations and the hymns (twenty claims cut down to what the lines say).
- **Verifiers** (`tools/verify_all.sh`): 73 checks, 70 pass. The three failures are eBL's changed editions, known since Round 9 and none a line of this round: Etana OBM.13; Erra I; Maqlû VII 31 and RT 170′. Not re-based.
- `check_bible_quotes.py` over the folder's `.md` files: 4,152 files, 0 problems (and the 1,079 notes under `sources/`: one false alarm, two references after two words, rewritten). All 187 links of the print stubs point to existing files, and every `translation.rtl.md` has a stub.
- **Not checked:** the harmonization's lines by a reader other than the batch agent and the lead; the HTML and PDF pages; Vīdēvdād 2 by its own verifier (its base host, CAB, is down); Atra-ḫasīs has no verifier (its builder reports 0 problems).
- **Sources online that differ from our copies:** 138 items, nearly all eBL; nothing was re-based.

## What the round shows of the ancient mind (from the runs' reports)
A poet doubts the god to his face, and answers himself (Rigveda 6.18). A city is destroyed by its own lord, and "what did it do?" is never answered (Nibru). A land is as strong as a family, and blood inside the house brings it down (Telipinu).
The writers' books outlast their tombs, and the harper sees only that the tombs are gone (Chester Beatty IV and the Antef song). A prayer is a form with a blank for the name (the šuʾilas). To heal is to say the harm again, and undo it (the incantations).

## Questions for the user
`reports/round-12/questions-for-user.md`: one word (*taráṇi*). Nothing is blocked.

## Quota
Two 5-hour stops (14:21–15:20 and 19:10–20:20 UTC); the hourly watchdog resumed everything within five minutes of each reset, and nothing was lost. A weekly `allowed_warning` from about 12:00 UTC on. No paid overage.

## Layout
The new translations have no layout module, and the source checksums of the rebuilt ones are stale: a layout session's work.

## Next
Round 13 (`translation-program.md`), launched as its own session after this round's squash into `main`; the user's waivers of 2026-12-22 go with it ("until I say otherwise").
