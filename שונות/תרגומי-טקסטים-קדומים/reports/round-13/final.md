# Round 13 – the lead's final report (2026-12-25)

Orchestrator: `session_01UnH1L2yjtW59fc4hnZTRgj` (2026-12-23, 21:04 UTC on). Plan: `translation-program.md`, "Round 13". Log: `reports/round-13/orchestrator-log.md`.

## Done – all six runs (5,645 new entries, every one reviewed by someone who first read the source alone)

| Run | Texts | Where | Entries | Changed by the reviewers / by a last reader of the Hebrew | Report |
|---|---|---|---|---|---|
| 1 (SU6) | Lagaš: the statues of Gudea, Enmetena's cone, Uru-inimgina's reforms and lament, the hymns to Nanše and Ḫendursaĝa | `כתבי-לגש/` 2–4 (until now `בניין-המקדש/`) | 872 | 296 / 59 | `run-1.md` |
| 2 (AK5) | six Akkadian texts of wisdom and humour; the Divine Love Lyrics of Babylon (our own composite of 46 tablets) | `ספרות-החכמה-והצדיק-הסובל/` 10–12, `קולות-היום-יום/` 5 | 875 | 163 / 27 | `run-2.md` |
| 3 (PA1) | the Dhammapada, whole (423 verses) | the new corpus `הבודהיזם-הקדום/` | 885 | 123 / 32 | `run-3.md` |
| 4 (AK6) | thirty inscriptions of the kings of Akkade (2,327 case lines) | `אגדות-מלכים/` 15–16 | 525 | 86 / 86 | `run-4.md` |
| 5 (EG6) | Horus and Seth, the Doomed Prince, Truth and Falsehood, the Taking of Joppa, Wenamun, Kadesh, the letter of Hori | `חכמה-ובריאה-במצרים/` 28–32 | 934 | 262 / 58 | `run-5.md` |
| 6 (PR1) | the Ācārāṅga, Book I, whole (the seventh lecture is lost) | the new corpus `כתבי-הפראקריט/` | 1,554 | 269 / 120 | `run-6.md` |

**Left out**, by rules measured by script, with the near misses named in the reports: the Stele of the Vultures, Uru-inimgina 2 and the broken statues; damaged stretches of the wisdom texts and the Lyrics; 28 inscriptions of Akkade (17 broken, 10 near-copies, a list of towns); the scraps of Truth and Falsehood.

## The finalization
- **Harmonization** (`harmonization--2026-12-25.md`), four batches: 132 `>` lines changed, 56 of them only `הָאֵם` "the mother" vocalized.
- **What nobody had read since its last change was read** by someone new: 405 lines, 25 of them changed. Some fifteen sentences of introductions and key findings were cut down to what the lines say.
- **The indexes of Bible verses:** sixteen builders repaired; 92 rows that named a verse had stood under "no verse".
- **Verifiers** (`tools/verify_all.sh`): 82 checks, 79 pass. The three failures are eBL's changed editions, known since Round 9 and none a line of this round (Etana, Erra I, Maqlû). Not re-based.
- `check_bible_quotes.py` over the folder's `.md` files: 0 problems. All 203 links of the print stubs point to existing files, and every `translation.rtl.md` has a stub.
- **Not checked:** the lines that the four batches changed, by a reader other than the batch agent and the lead; the 1,427 entries of the Ācārāṅga outside batch J's list, a second time; Vīdēvdād 2 by its own verifier (its base host, CAB, is down); the HTML and PDF pages.

## What the round shows of the ancient mind (from the runs' reports)
A statue is born, named and sent to the god with a message (Gudea). Reforms are told by one verb, "seize", and each undoing speaks in the words of its abuse, though not everything is undone (Uru-inimgina). War is a god's verdict, and a king becomes a god because his city asks for it (Akkade).
A son asks why Enlil never decreed that sons should love their fathers (A Father and his Son). A court of gods sits eighty years and cannot judge (Horus and Seth). A king alone in battle reminds his god of what he has given him (Kadesh).
Two Indian books forbid killing for the same reason, likeness: "is pain pleasant to you, or not?" (the Ācārāṅga; the Dhammapada 129–130). A deed ripens and nobody judges it (the Dhammapada).

## Questions for the user
`reports/round-13/questions-for-user.md`: two matters of taste, nothing blocked; and the two approvals Round 14 needs.

## For a later pass
The list stands in `STATUS.md`, under "Round 13 is complete". The largest item: some 1,400 verses (a rough count) named in the line notes of ten older corpora never reached their indexes.

## Quota
- 23 December, about 21:26–21:32 UTC: the limit stopped runs 1, 2 and 5, until the user's full reset on 24 December, 06:58.
- 24 December, 07:20 UTC, to 25 December, 07:18: a pause the user asked for.
- 25 December, about 10:51–12:10 UTC: the 5-hour limit stopped runs 3, 4 and 6.
- 25 December, 14:02 UTC: the normal schedule is back, by the user's word. No paid overage; nothing drafted was lost.

## Layout
The new translations have no layout module, and the source checksums of the rebuilt ones are stale: a layout session's work.

## Left behind
Run 6's session is not archived: its machine holds the only copy of our transcription of Schubring's glossary (copyright doubtful, so it is not in the repository). `verify` and `build` do not need it.

## Next
Round 14 (`translation-program.md`), launched as its own session after this round's squash into `main`, under the normal schedule of guidelines §5.1. Its runs 2 (NO1) and 6 (AK8) wait for the user's approval.
