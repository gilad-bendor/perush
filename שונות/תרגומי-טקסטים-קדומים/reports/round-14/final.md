# Round 14 – the lead's final report (2026-12-26)

Orchestrator: `session_01UnH1L4BiVsRtc27HgRhsgi` (2026-12-25, 15:01 UTC, on). Plan: `translation-program.md`, "Round 14". Log: `reports/round-14/orchestrator-log.md`.

## Done – the four approved runs (6,668 new entries, every one independently reviewed)

| Run | Texts | Where | Entries | Changed by the reviewers / by the last readers of the Hebrew | Report |
|---|---|---|---|---|---|
| 1 (EG7) | papyrus Ebers, whole: 877 recipes, the margin glosses, the calendar | `חכמה-ובריאה-במצרים/` 33 | 3,413 (2,624 composed from tables) | 190 of 789 running lines, 267 of 2,069 table rows / 91 lines, 147 rows | `run-1.md` |
| 3 (HI5) | the two Hittite Military Oaths, the king's instructions, the oaths of the lords and of the eunuchs: ten texts | `חוקים-ובריתות/` 10–14 | 1,286 | about 320 / 162 | `run-3.md` |
| 4 (SU7) | Inana and Šu-kale-tuda, Nanna-Suen's Journey, the Marriage of Martu, the Heron and the Turtle, the Home of the Fish | `מיתוסים-שומריים/` 4–7 | 1,087 | 158, and 96 in a pass against ETCSL's English / 101 | `run-4.md` |
| 5 (AK7) | Bīt mēseri, Marduk's Address to the Demons, the akītu ritual of Babylon | `כשפים-ולחשים/` 3–5 | 882 | 97 / 51 | `run-5.md` |

**Not started, waiting for the user's approval:** run 2 (NO1, the Poetic Edda) and run 6 (AK8, the omens).
**Left out by rules measured by script**, with the near misses in the reports: Pabilsaĝ's Journey and Ninurta B; a dozen broken Hittite instructions; damaged stretches of the ritual texts.
**Shorter than planned:** Bīt mēseri, 297 lines instead of 727: eBL has withdrawn its edition, and ours is put together from 40 single tablets.

## How blind the readings were
The reviewers were to read the source and write their own reading before opening our Hebrew. Reported exceptions: the Hittite TM and MI (both read blind again by someone new) and seven lines of PG; the tool's file for Hittite reviewers still showed some of our Hebrew names and formulas (repaired at the end); two Sumerian reviewers know ETCSL's English in outline.

## The finalization
- **Harmonization** (`harmonization--2026-12-26.md`), four batches: 100 `>` lines changed.
- **What nobody had read since its last change was read** by someone new: 492 lines and table rows, of which 9 were changed; 3 more lines beside them.
- **Introductions, footnotes and key findings** of all four runs said more than the lines in places, and were cut down.
- **Verifiers** (`tools/verify_all.sh`): 85 checks, 81 pass. The four failures are eBL's changed editions, none a line of this round (Etana, Erra I, Maqlû, and one line of a šuʾila, SK1.2). Not re-based.
- `check_bible_quotes.py` over the folder's `.md` files outside `sources/` (4,583): 0 problems. All 216 links of the print stubs point to existing files, and every `translation.rtl.md` has a stub.
- **Not checked:** the 100 lines changed in the finalization, by a reader other than the batch agent and the lead; photographs of tablets and papyri; Vīdēvdād 2 and the Old Avestan base (their host, CAB, is down); the HTML and PDF pages.

## What the round shows of the ancient mind (from the runs' reports)
The heart speaks in the vessels of every limb, and medicine and spell are one act: "strong is the magic because of the drug, and the reverse" (Ebers). To drive out an unknown demon, one says all that it can be, and the clay guards are made, fed, posted and released (Bīt mēseri, Marduk's Address). The king is stripped and struck before his god, and his tears decide (the akītu).
A curse is something one sees: wax melts, salt bursts, "this is not wine, it is your blood"; and whoever hears of disloyalty and is silent comes under the oath (the Hittites). A city counts what a nomad lacks, and the bride answers "I will marry Martu!" (Sumer).

## Questions for the user
`reports/round-14/questions-for-user.md`: the two approvals above, ZH8 of Round 15, and three matters of taste. Nothing is blocked.

## Quota
One range A, one agent at a time, no stop, no paid overage.

## Layout
The new translations have no layout module, and the source checksums of the rebuilt ones are stale: a layout session's work.

## Next
Round 15 (`translation-program.md`), launched as its own session after this round's squash into `main`, under the normal schedule. Its run 3 (ZH8) waits for the user's approval.
