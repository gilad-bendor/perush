# Round 16 – the orchestrator's log

Parent session: `session_01UnH1L4kjrVCzb3uKQdXQoC` (title `Round16: …`), branch `translation-round-16` (from `origin/main` 852983a1).
Started by the Round 15 session. Plan: `translation-program.md`, "Round 16". The children's brief: `child-brief.md`.

| Run | Texts | Child session | Branch | Started | State |
|---|---|---|---|---|---|
| 1 (GR2) | the Linear B religious tablets | `session_01UnH1L1qPZjXRX5vPqt3P73` | `translation-round-16-run-1` | 2026-12-28 03:27 UTC | running (its base first) |
| 2 (AK9) | the Amarna letters of the great kings | – | – | – | **waits for the user's approval** |
| 3 (OP1) | the Old Persian royal inscriptions | `session_01UnH1L4kPmssG4dBaJugGJC` | `translation-round-16-run-3` | 2026-12-28 01:35 UTC | **done** 2026-12-28 02:58 UTC (20 texts, 798 units, the new corpus `כתבי-המלכים-הפרסיים/`; every unit read blind, 142 changed, then a last reader of the Hebrew, 65; report `run-3.md`, commit 7b5a3e1d) |
| 4 (HI8) | the Hittite kings speak (II) | `session_01UnH1L1ruMAd2uXqWUfC5Gi` | `translation-round-16-run-4` | 2026-12-28 01:35 UTC | **done** 2026-12-28 03:25 UTC (914 entries, `כתבי-המלכים-החתיים/` 5–7: the Ten-Year Annals, the case against the queen, the ritual for the speech, the Deeds in five connected passages; every entry read blind, 248 changed, then a last reader of the Hebrew, 54, and a second reader of the changed lines, 10; report `run-4.md`, commit 64939e12); archived |
| 5 (ZH9) | the Daodejing, the Tan gong | `session_01UnH1L4QbQ559wXTySA4img` | `translation-round-16-run-5` | 2026-12-28 01:35 UTC | **done** 2026-12-28 03:38 UTC (2,903 lines, `חכמי-סין-העתיקה/` 2–3; every line read blind, 622 changed, then a last reader of the Hebrew, 82; report `run-5.md`, commit 86005344); archived |
| 6 (LE3) | words in stone II | `session_01UnH1L2ktE2faH9ctVGuCkw` | `translation-round-16-run-6` | 2026-12-28 02:59 UTC | running |

**The schedule:** guidelines §5.1 in full. Range A: one agent over the whole tree, this session included. Range B: up to three.
**The watchdog:** three tasks named "Round16 watchdog": `trig_01Xe1iogkA6po66vivmftxc1` (Friday), `trig_01P7R2CjZZzjDgsjZo9vwKEc` (Saturday), `trig_0166wxy16naR82U4WWbG5nBt` (Monday). Delete them at the end.
**The depth of sessions:** 6 of 8 (`get_session`, `lineage`); children at 7. Round 17 stands at 7: it can start children, no working successor; Round 18 is started by hand (tell the user, and the Round 17 session).

## Log
- 2026-12-28 01:30 UTC: the round started in range B (until 07:00 UTC), three agents, a weekly warning since the range's first minute.
- Bases looked at and saved on this machine (scratchpad `bases/`): TITUS's Old Persian pages, the OCR of Tolman 1908, King–Thompson 1907, Weissbach 1911, Cooke 1903; the Daodejing (TLS), Wang Bi's text, the Liji (TLS) and its print with Zheng Xuan's notes. Findings: the TLS Daodejing prints an emended text (恒 for 常 in chapter 1); there are public-domain editions beside TITUS for Old Persian; HPM's historical index has none of run 4's texts; DAMOS refuses some pages to a script (403) and answered one named item.
- 2026-12-28 01:35 UTC: runs 4, 5 and 3 launched side by side, one agent each. The next free slots: run 6, then run 1, then the finalization batches.
- 2026-12-28 02:14 UTC: run 3 reported a mistake of its own: it had committed and pushed (its own branch only, cf52bf4c–8c5429ec) a base taken from TITUS, against the brief. Checked here: nothing on `main` or on this branch. It rebuilds the base from the public-domain editions; the old commits are a question for the user (`questions-for-user.md`). **Never merge the history of `translation-round-16-run-3`: only its squash.** Before accepting the run: compare its committed base with TITUS by script.
- 2026-12-28 01:37 UTC: the base of the waiting run AK9 is saved on this machine (CDLI JSON of EA 1–44; EA 24, Hurrian, has no text).
- 2026-12-28 02:22 UTC: run 3's repair (7cdb0c93) checked here by script: the TITUS-only texts stand in `base.tsv` as pointers without text; no committed file of the corpus has a run of four words of a TITUS line that is not also in the base (which follows Tolman 1908, with `corrections.tsv`). Not checked here: the base word by word against Tolman's pages. The same check again at `finish`. Its reviewers are next.
- 2026-12-28 02:50 UTC: the sources are restored here (30 files failed, the dead hosts and what is made from their files; 179 pages differ from our old copies, not re-based). **The baseline before any change:** `verify_all.sh` 95 checks, 91 pass, the four known eBL failures (`hymn`, Etana, Erra I, Maqlû).
- 2026-12-28 02:58 UTC: run 3 done, taken in as its squash only. Checked here: no committed file holds a four-word run of a TITUS line that is not also in the base from Tolman (only English commonplaces match); quotes 0 problems; its verifier passes once the git-ignored TITUS tables are made (`sources_sync.py fetch --only TITUS/apers`, then `titus_units.py`): **without them it reports 17 false problems.** For the finalization, batch P: the last reader's 65 lines and the coordinator's two; the introductions' facts without a source; "Iran" from *ariya*; AmH / AsH left out "from memory".
- 2026-12-28 02:59 UTC: its slot goes to run 6. Next free slot: run 1, then batch P.
- 2026-12-28 03:26 UTC: run 4 done; no question for the user. Checked here: the Hittite checks and `persian` (which failed on its machine for want of the TITUS text) 0 problems, quotes 0. 03:27: its slot goes to run 1. Every approved run is out. The next free slots: batches P and H (`finalization-plan.md`).
- 2026-12-28 03:33 UTC: run 1 settled its base: DAMOS refused after four named items (403) and is left alone (three tablets from it); the rest from LiBER (CNR Rome; all rights reserved, limited scholarly re-use), by name, local only, the Hebrew with a pointer. A scrape of DAMOS on GitHub is not used.
- 2026-12-28 03:38 UTC: run 5 done; no question for the user. Checked here: the Chinese checks 0 problems, quotes 0. 03:40: its slot goes to the finalization batches, one after another: H, then C, then P.
