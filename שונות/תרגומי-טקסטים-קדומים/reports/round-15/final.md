# Round 15 – the lead's final report (2026-12-28)

Orchestrator: `session_01UnH1L1dhc4NXBMG7aAiGo1` (2026-12-26, 04:23 UTC, on). Plan: `translation-program.md`, "Round 15". Log: `reports/round-15/orchestrator-log.md`.

## Done – seven runs (12,486 new entries, every one independently reviewed from a blind reading)

| Run | Texts | Where | Entries | Changed by the blind reviewers / by the last readers of the Hebrew | Report |
|---|---|---|---|---|---|
| 1 (HI7) | the Neo-Hittite kings, 26 Hieroglyphic Luwian texts: Karatepe, Çineköy, Karkamiš, Tell Ahmar, the Assur letters | `כתבי-כרכמיש-ושכנותיה/` (new; the first Luwian) | 660 | 91 / 65 | `run-1.md` |
| 2 (ZH7) | the Songs of the South: the Li Sao, the Nine Songs, the Tianwen, the two Summons | `שירי-הדרום-של-סין/` (new) | 1,309 | 314 / 48 | `run-2.md` |
| 3 (ZH8) | the Zhuangzi, the seven Inner Chapters | `חכמי-סין-העתיקה/` (new) | 2,467 | 647 / 52 | `run-3.md` |
| 4 (GR1) | the gold tablets, the purity law of Cyrene, the Law Code of Gortyn | `חוק-ומוות-ביוון/` (new) | 382 | 183 / 116 | `run-4.md` |
| 5 (HI6) | Hittite healing and purification: Maštigga, Paškuwatti, Alli, Tunnawiya, Papanikri, Ammiḫatna, Zarpiya, Ambazzi … (14 texts) | `טקסים-חתיים/` 6–9 | 2,282 | 133 / 83 | `run-5.md` |
| 6 (HH1) | the Homeric Hymns, all 33 | `הסיודוס/` 4–8 | 2,342 | 150 / 144 | `run-6.md` |
| 7 (NO1, from Round 14) | the Poetic Edda, the 14 mythological poems | `האדה-השירית/` (new; the first Old Norse) | 3,044 | 503 / 104 | `run-7.md` |

**The user's decisions of 2026-12-27:** the Zhuangzi and the Edda approved; the Babylonian omens (AK8) declined for good.
**Smaller than planned:** the Luwian texts, 660 §§ instead of ≈ 1,160 (the plan had counted small fragments).
**Left out by measured rules**, with the near misses in the reports: Kuwanni's ritual (CTH 474.1), Karkamiš A21, Tell Ahmar 2 and 5, one gold tablet; broken paragraphs of the Hittite rituals.

## The finalization
- **Harmonization** (`harmonization--2026-12-28.md`), seven batches: 130 `>` lines changed or added.
- **What nobody had read since its last change was read** by someone new: 961 readings of lines, 25 changed.
- **Two clauses of a finished text were missing, and are back:** the Old Hittite ritual for the royal couple (CTH 416, 250 and 285). A mended converter was run over all 198 older Hittite editions; 225 transliteration lines were repaired, the Hebrew of one other line gained a word.
- **Introductions, footnotes and key findings** again said more than the lines in places, in every run, and were cut down.
- **Verifiers** (`tools/verify_all.sh`): 95 checks, 91 pass. The four failures are eBL's changed editions, none a line of this round (Etana, Erra I, Maqlû, one line of a šuʾila). Not re-based.
- `check_bible_quotes.py` over the folder's `.md` files outside `sources/` (5,104): 0 problems. All 244 links of the print stubs point to existing files, and no `translation.rtl.md` is without a stub.

## Not checked, and weak points
- **No modern translation or edition stood beside the Luwian texts, the Songs of the South and Tunnawiya's ritual:** the blind reading is their main control. The Edda was held only against old public-domain help.
- **The Law Code of Gortyn** was keyed from an edition of 1910 and waits for a check against Willetts 1967 (©).
- **The Tianwen, line 125,** rests on an unsigned page; it is starred.
- The word analysis printed under the lines of the Homeric Hymns (outside Demeter) is automatic and errs in about one word of thirty.
- **How blind the readings were:** several translators saw some modern translation before their own lines, and several readers saw some of our Hebrew too early; each report names the places. The blind reviewers and the later readers are the control there.
- The last changes of batches L and C2 (16 lines) were read by nobody but their author and the lead. The HTML and PDF pages were not looked at. The Old Avestan base and Vīdēvdād 2 could not be verified (their host, CAB, is down).

## What the round shows of the ancient mind (from the runs' reports)
A spoken word is a thing: it is kneaded into dough, pegged down, spat into a sheep's mouth, and a family's quarrel is treated, not judged (the Hittite healers). A safe road is the sign of good days: "in my days even women walk about with a spindle" (Azatiwada). The dead must know what to say: "I am a child of Earth and of starry Heaven" (the gold tablets).
A mother's grief stops the harvest of the world, and a newborn thief makes the king of the gods laugh (the Homeric Hymns). Everywhere is worse than home, the soul is told, and called back by food and music (the Songs of the South). The useless oak outlives the carpenters, and friends sing beside a corpse (the Zhuangzi). The gods know that they will die; "cattle die, kinsmen die", and the judgement on each dead man does not (the Edda).

## Questions for the user
`reports/round-15/questions-for-user.md`: one approval for Round 16 (the Amarna letters of the great kings), and one book that would help. Nothing is blocked.

## Quota
Range A with one agent, range B with up to three, under a weekly warning from its first minute. No stop, no paid overage.

## Layout
The new translations have no layout module, and the layouts of the changed older ones are obsolete by checksum: a layout session's work.

## Next
Round 16 (`translation-program.md`), launched as its own session after this round's squash into `main`. **The chain's end is near:** sessions nest to a depth of 8; Round 16 stands at 6, Round 17 at 7, and Round 18 must be started by hand (guidelines §5.1c).
