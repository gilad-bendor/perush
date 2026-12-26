# Round 14 – the orchestrator's log

Parent session: `session_01UnH1L4BiVsRtc27HgRhsgi` (title `Round14: …`), branch `translation-round-14` (from `origin/main` b2c85096).
Started by the Round 13 session. Plan: `translation-program.md`, "Round 14". The children's brief: `child-brief.md`.

| Run | Texts | Child session | Branch | Started | State |
|---|---|---|---|---|---|
| 1 (EG7) | papyrus Ebers, whole | `session_01UnH1L1hPrUwJ2nFmu7qukP` | `translation-round-14-run-1` | 2026-12-25 15:04 UTC | **done** 2026-12-25 19:11 UTC (papyrus Ebers whole, Eb 1–877 with the glosses and the calendar: 3,413 entries, 2,624 of them composed from reviewed tables; every line and table row reviewed from a blind reading, then two last readers of the Hebrew; report `run-1.md`, commit b52defca); archived |
| 2 (NO1) | the Poetic Edda, the mythological poems | | | | **waits for the user's approval** |
| 3 (HI5) | the Hittite oaths and instructions | `session_01UnH1L46feHKGxQ8j6Ybsw6` | `translation-round-14-run-3` | 2026-12-25 21:53 UTC | **done** 2026-12-26 01:10 UTC (ten texts, 1,286 lines: the two Military Oaths, the king's reprimand, the palace servants, the border governor, the mayor, the army, the bodyguard, the oaths of the lords and of the eunuchs; eight in our own composites; every line reviewed – MI not quite blind – and two last readers of the Hebrew; report `run-3.md`, commit d992e221); archived |
| 4 (SU7) | Sumerian myths II | `session_01UnH1L1udoydTDvdmNEr86Y` | `translation-round-14-run-4` | 2026-12-26 01:12 UTC | **done** 2026-12-26 03:25 UTC (five texts whole, 1,087 lines: Šu-kale-tuda 298, Nanna-Suen's Journey 328, the Marriage of Martu 135, the Heron and the Turtle 198, the Home of the Fish 128; every line reviewed from a blind reading, held once more against ETCSL's English, and a last reader of the Hebrew, 101; report `run-4.md`, commit a41b9dd1); archived |
| 5 (AK7) | Bīt mēseri, Marduk's Address to the Demons, the akītu ritual | `session_01UnH1L1buxcNwyyNW2Cn7Yh` | `translation-round-14-run-5` | 2026-12-25 19:12 UTC | **done** 2026-12-25 21:52 UTC (882 lines: Bīt mēseri 297, in our own composite, since eBL has withdrawn its edition; Marduk's Address 245; the akītu 340; every line reviewed from a blind reading – 97 changed – and a last reader of the Hebrew, 51; report `run-5.md`, commit 98698ff1); archived |
| 6 (AK8) | the omens | | | | **waits for the user's approval** |

**The schedule:** guidelines §5.1 in full (the waivers of 2026-12-22 ended on 2026-12-25). Range A: one agent over the whole tree, this session included. Range B: up to three.
**The watchdog:** three tasks named "Round14 watchdog": `trig_01QmHVFw6sB94Y8noeoEFQBs` (Friday), `trig_01CYBDabj9hDEr3J8MM9tLKh` (Saturday), `trig_01TvuSD4xz77WrVCRRBhLTcU` (Monday). Delete them at the end.

## Log
- 2026-12-25 15:01 UTC: the round started in range A (until Saturday 26 December 11:23 UTC); quota `allowed` (five_hour, reset 17:10 UTC). Bases probed: ETCSL's site answers for all five texts of run 4, its bulk zip host does not; AED, TLHdig, eBL and SEAL answer; ORACC, CAB, web.archive.org, zora, sabaweb do not. HPM has no section with the oaths or the instructions.
- Order of launch: 1 (the longest), 5, 3, 4: one at a time in range A, side by side in range B (four corpora that share no open renderings).
- 2026-12-25 15:04 UTC: run 1 launched (one agent). Next: run 5, when run 1 is done; its branch is made then (`new-child`), its prompt is run 1's with the number, the texts and the section changed.
- 2026-12-25: the sources are restored here (28 files failed, all on hosts that are down, but not each looked into) and the generated tables rebuilt. **The baseline before any change:** `verify_all.sh` 82 checks, 78 pass; Etana, Erra I, Maqlû as known, and `hymn` SK1.2, where eBL now has `[ša? anu …]` for our `[anu …]` (met by Round 13 run 2 too; it passes where the older eBL copy is on disk). Not re-based. The Avestan `convert` needs CAB and did not run to its end.
- 2026-12-25 19:11 UTC: run 1 done; no question that blocks (two matters of taste: the literal drug names, the transcribed illnesses). For the finalization: a reader for last reader 2's 57 lines and 36 table rows and last reader 1's 34 lines (lists in the report), and its seven splits. Run 5 is next.
- 2026-12-25 19:12 UTC: verified here after run 1's merge: `verify_all.sh`: only the four known eBL failures; quotes in the Egyptian corpus and the guidelines 0 problems. Run 1 archived, run 5 launched (one agent). Next: run 3, then run 4.
- 2026-12-25 21:52 UTC: run 5 done; no question that blocks (one matter of taste: `אדוני, אדוני, נוּחַ!`). **eBL's edition of Bīt mēseri, 727 lines at the survey of 2026-11-02, is gone** (404); the run built 297 lines from 40 tablets that eBL still shows. For the finalization: a reader for the last reader's 51 lines and 48 footnotes and for nine vocalized lines of project 2; ten splits. Next: run 3, then run 4.
- **A lesson for the coming rounds:** a planned base can disappear. When a round starts, save the bases of its waiting runs too.
- 2026-12-25 21:53 UTC: run 5 archived, run 3 launched (one agent). The bases of run 6 (AK8) are still on eBL: `D/2/6` with 33 chapters, `D/1/4` with EAE 55–57.
- 2026-12-25 ≈ 22:10 UTC: run 5's sources restored here (51 files, none changed); its three checks pass, so its recipes work.
- 2026-12-26 01:10 UTC: run 3 done; no question for the user. The plan's CTH 428 was a wrong number (the Second Military Oath is CTH 493). Verified here: the checks of the corpora it touched pass; quotes 0 problems. For the finalization: 168 lines and 49 footnotes to read, MI's 45 lines blind, four additions in `( )`, eight splits. Run 4 is launched next: the last approved run. The finalization's batches can follow it in the same range.
- 2026-12-26 01:12 UTC: run 4 launched: **every approved run is out.** `finalization-plan.md` written; its batches wait for run 4 (range A allows one agent), then E, R, H, S one after another.
- 2026-12-26 03:25 UTC: run 4 done: **all four approved runs are done** (6,668 entries: 3,413 + 882 + 1,286 + 1,087). No question for the user. Verified here: the Sumerian checks pass; quotes 0 problems.
- 2026-12-26 03:30 UTC: the finalization starts, one batch agent at a time (range A): E, R, H, S. The plan has run 4's items.
