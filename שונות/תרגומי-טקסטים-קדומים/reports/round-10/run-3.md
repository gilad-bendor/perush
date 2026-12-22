# Round 10, run 3 – the great Egyptian discourses and the Late Ramesside Letters (report)

Session: Round10/Run3 (child of the Round 10 orchestrator). Branch `translation-round-10-run-3`. Worked in range B
(2026-12-20 22:01 – 2026-12-21 ≈ 01:30 UTC, stopped by the 5-hour limit) and, by the user's one-time instruction relayed by
the parent, outside the ranges on 2026-12-22 (04:26 – 06:09 UTC the drafting; 06:10 – 06:40 UTC the independent review,
asked for by the parent). One agent at a time for the drafting, two reviewers at once (the parent's share) for the review.

## Done

Four new projects in `חכמה-ובריאה-במצרים/`, seven keys, **1,854 lines**, every line drafted and reviewed three times by
its translator, then by an independent fidelity reviewer (**326 `>` lines changed**, counted by the parent from the merged diff: PE 11, BA 4, IP 60, LR1 86, LR2 74, LR3 91):

| Project | KEY | Text | Lines |
|---|---|---|---|
| `16-הכפרי-צח-הלשון/` | PE | the Eloquent Peasant, whole: a composite of R (pRamesseum A) 1,1–8,3, B1 (pBerlin 3023) 1–326, B2 (pBerlin 3025) 91–142 | 428 |
| `17-שיחת-האיש-עם-הבא-שלו/` | BA | the Dialogue of a Man and his Ba (pBerlin 3024 + the pAmherst 3 fragments) | 164 |
| `18-דברי-איפואר/` | IP | the Admonitions of Ipuwer (pLeiden I 344 recto) | 225 |
| `19-מכתבי-סוף-ימי-רעמסס/` | LR1, LR2, LR3 | the Late Ramesside Letters: the 61 AED letters dated Ramesses XI (letters 1–15, 16–37, 38–61) | 321 + 346 + 370 |

Files per project: `project.md` (scope, base, the translators' sections, the parallels index; project 19 also the
concordance of our numbers with Černý 1939 and Wente 1967), `annotated-<KEY>.rtl.md`, `translation--intro-<KEY>.rtl.md`
(project 19 also `translation--head.rtl.md`), the generated `translation-<KEY>.rtl.md` and `translation.rtl.md`; print
stubs `הדפסה/חכמה-ובריאה-במצרים/16-…`–`19-….rtl.md`. Corpus files: `renderings.md` §15 (the coordinator's keys, names,
key terms, draft formulas, gates) and §15.6.1–§15.6.6 (every translator's proposals merged), `translator-brief--egyptian.md`
§13, `corpus.md` (four rows), `parallels-index.md` (regenerated: 2,408 rows, +158), `egypt_tools.py` (seven keys, three new
kinds, new gates, licence and exemption fixes), `build_parallels_index.py`. Sources: 5 literary AED-TEI texts and 61
letter records (`sources/AED-TEI/`, CC BY-SA 4.0, committed; README rows added). The shared prompt of the translators:
`reports/round-10/run-3--translator-prompt.md`.

## Verification

- `python3 -I -B egypt_tools.py verify --strict` (the whole corpus, every key): **0 problems, 0 repeated-line differences**
  (the three pre-existing Round 9 issues in UN7 / UN8 / NU5 were fixed in the Round 9 finalization).
- `egypt_tools.py selftest`: 59 lines, 0 failures.
- `egypt_tools.py build PE BA IP LR1 LR2 LR3`: all generated files equal the `>` lines; `build_parallels_index.py`: 2,408 rows.
- `python3 -I tools/check_bible_quotes.py` over every `.md` of projects 16–19 and `parallels-index.md`: **0 problems**.
- **Independent fidelity review** (two reviewers who did not translate; sections "Independent review (Round 10 run 3,
  reviewer N)" in each `project.md`; renderings §15.6.7): reviewer 1 – PE 11, BA 4, IP 61 lines (mostly brackets; two lemma
  slips; `לעשות תשובה` → `להשיב תשובה`; biblical justice words removed from 31 places in notes and intros); reviewer 2 –
  LR1 92, LR2 74, LR3 92 lines (≈ 120 brackets, ≈ 47 tense and mood – the Third Future after "when my letter reaches you",
  `j:jri̯ X sḏm` "until", a misreading repeated in four letters – ≈ 65 names unified, 4 omitted / added words); every `?`
  reading got a second opinion (161 entries; 3 changed). After it: `verify --strict` 0 problems, `selftest` 59 / 0,
  `check_bible_quotes.py` 0 problems, `parallels-index.md` 2,409 rows.
- Allen's JSON regenerated on the fresh VM (`allen-convert`, 842 spells) before any verifier; `sources_sync.py fetch` ran.

## Key findings

**What the texts show of the ancient mind**
- *Maat is something done, and the official is its instrument.* The Peasant's nine petitions describe the magistrate as the
  balance (his tongue the plummet, his heart the weight), the rudder of the land, the Nile flood that gives life to all or
  drowns – and every guardian turned into his opposite (the washerman who soils, the ferryman who takes the fare and does
  not ferry). "Doing maat is breath for the nose" (B1 146); maat "goes down with its doer into the necropolis, and his name
  is not wiped out" (B1 310).
- *Eloquence as a gift that prolongs suffering:* the king orders the steward to stay silent so that the peasant keeps
  speaking, and has his words written down – the tale describes its own making (B1 80); "Lord of Silence" is a threat.
- *Death between burial and despair:* the Ba needs a tomb to alight on, yet mocks burial (the granite offering-stones as
  empty as the unburied dead whom only the fish address); the man's poems – "my name reeks", "to whom shall I speak
  today?", "death is before me today, like the smell of myrrh", "he who is yonder will be a living god" – are framed as a
  lawsuit before Thoth, Khonsu, Re and Isdes; line 13's "fire" may mean suicide by burning (both readings in the note).
- *The world upside down, and a reproach to the creator:* Ipuwer's refrains ("indeed", 63 copies; "behold", 52) list
  reversals (the poor own treasures, the noble glean, burial is lost – the measure of order); silence is order, noise
  chaos; "remember" works as a repair; the creator is a shepherd who did not see the nature of men "in the first
  generation" – "where is he today? is he asleep?".
- *Real people at the end of the New Kingdom:* the necropolis scribe Dhutmose writes from Nubia to his son Butehamun about
  grain, spears weighed in copper, the documents left in a tomb that the rain soaked, the grandchildren kept at school; "I
  am alive today; tomorrow is in the god's hands"; a scribe's eye "blind, not seeing you"; the crew sheltering behind
  Medinet Habu's walls from the Meshwesh; the deified Amenhotep I answering by oracle; and Piankh's three letters ordering
  two Medjay-policemen killed – conditional to the scribe, plain to the official ("throw them into the water at night;
  let no one in this land know"), after a warm greeting to the lady Nodjmet.

**Bible parallels the apparatus records** (tags in the הקבלה bullets; tables in each `project.md` and the corpus
`parallels-index.md`)
- The Peasant: Job 1:1's opening formula (R 1,1); "father of the poor, husband of the widow" ↔ Ps 68:6, Job 29:16 (nmḥ
  stays `דל`, `יתום` gated); judges who rob ↔ Isa 1:23, Mic 3:11; the grain-measurer ↔ Amos 8:5; the plummet and the
  plumb-line ↔ Isa 28:17, 2 Kgs 21:13 `מִשְׁקֶלֶת`, Amos 7:7 `אֲנָךְ`; theft that befits the hungry ↔ Prov 6:30; "do not prepare
  for tomorrow" ↔ Prov 27:1; "breath of our nose" ↔ Lam 4:20; death longed for like water by the thirsty ↔ Job 3:21; the
  oppressor as fisherman ↔ Hab 1:14–15; "shade, not sun; a refuge" ↔ Isa 25:4; the name remembered for good ↔ Prov 10:7.
  Loanwords and names [cognate]: Herakleopolis `חָנֵס` (Isa 30:4), the hin `הִין` (Ex 29:40), `קֶסֶת`, `יְאֹר`.
- The Ba: "my name reeks" `מבאיש` ↔ Ex 5:21 `הִבְאַשְׁתֶּם אֶת רֵיחֵנוּ`, Gen 34:30; the pyramid-builders ↔ Job 3:14; the happy
  day ↔ Qoh 9:7–9; no one to trust ↔ Jer 9:3–4, Mic 7:2, 5, Ps 12:2, 41:10; the dead as a "living god" ↔ Ps 42:3 [divergence].
- Ipuwer: "the river is blood, one drinks from it" ↔ Ex 7:20–21 [divergence: the blood of civil war, and people drink] –
  the "Exodus plagues" reading (Velikovsky) recorded only as rejected; "is he asleep?" ↔ Ps 44:24 [equivalent]; the
  shepherd of all ↔ Ezek 34, Ps 23 [divergence: the reproach goes to the divine shepherd]; the nature of men in the first
  generation ↔ Gen 6:5 [divergence]; the potter's wheel ↔ Jer 18:3; the gashed sycomore figs ↔ Amos 7:14; ebony `הובנים` ↔
  Ezek 27:15 [cognate]; Byblos, Keftiu, ḏbꜣ.t `תבה`.
- The letters: Panehsy `פָּנֶחְסִי` = `פִּינְחָס` [cognate]; Nʾ.t `נֹא` (Nah 3:8); the greeting ↔ 1 Sam 25:6; old age ↔ Gen
  15:15 `בְּשֵׂיבָה טוֹבָה`; the secret order to kill ↔ 2 Sam 11:14–15 (motif); the oipe `אֵיפָה` (Deut 25:14) [cognate];
  the chief of the cupbearers ↔ Gen 40:2; Heliopolis `אוֹן` (Gen 41:45).

## Decisions taken (minor, by the coordinator)

- **Scope and bases:** the Peasant as one composite (R 1,1–8,3 until B1 1 begins; B1 by Parkinson's numbers = the TLA's
  "alt"; B2 91–142 after B1 ends); R 8,4 ff., the pAmherst I rows of B1 and B2 1–90 are witnesses. The Ba with its
  pAmherst 3 fragments. The letters: every TLA letter record dated Ramesses XI with text (61; the survey's 62 included one
  empty record), found by the TEI `<origDate>`, in Černý's order (our numbers 1–50) then the later-published letters
  (51–61, including the royal order to Panehsy, pTurin 1896); Wente's numbers are not ours – the concordance gives both pages.
- **Names and titles:** sḫ.tj `הַכַּפְרִי` (not `אִכָּר`, the loanword of Sum. *engar*, nor `אִישׁ שָׂדֶה`); the project folder
  `16-הכפרי-צח-הלשון` accordingly; (j)m.j-rʾ-pr-wr `רַב־הַבַּיִת`; Nn-nswt `חָנֵס`; the god Anubis stays `אנוביס` (corpus).
- **Gates added** (`DISC`, `LETTERS`, `WISE`): the Instructions' gates extended to these texts; `איכה`, `תחת השמש`,
  `מכות` / `נגף` / the plague names never; `הין` only for hnw. **Tool fixes at each merge** (the translators' reports):
  `tr` for PE and LR; licences (six `6`, šp, mꜣ.w, ḥḏi̯ for `חרבה`, snb for `בריאה`, Jwnw for `האוני`); exemptions
  (`שלחתם`, `שנביא`, `הלכתם`); the `n ḫpr.t` formula no longer fires on `=n`; `מכה` "strikes" freed.
- **Corrections of my pre-set renderings by the translators, kept:** grg `כָּזָב` (corpus) not `שֶׁקֶר`; the petition heading
  `אז בא` (sḏm.jn) not `ואז בא`.

## Questions for the user

None that block. Readings left open with `?` and recorded in the projects: PE B1 14, 115, 153–155, 212–213, 258, B2 97;
BA 13 (the "fire": suicide or image?); IP 3,8 (`חרב` against the TLA's "be lacking"), 15,13 (the king or the creator
addressed?); the letters 30.7, 30.10–11, 37.15–17, 46.v1–v2, 47.5–6, 47.13 (obscure; literal with notes), 37.v4 and 47.v2
(the TLA's emendations of the pronoun not followed).

## Problems and skipped items

- **Quota stop:** the letters' first translator hit the **5-hour limit (HTTP 429)** on 2026-12-21 at ≈ 01:30 UTC inside
  range B, before writing anything; the session's turn failed with it and the VM restarted. The parent resumed the run on
  2026-12-22 04:26 UTC outside the ranges by the user's one-time instruction; the part was restarted from scratch
  (nothing was on disk) and finished, with LR2 and LR3 by the same translator resumed. Nothing else lost (every merge
  committed and pushed). Recorded in `history.md`.
- The independent review was first left for the finalization; the parent asked for it in this run, and it was done
  (Verification). The LR1 translator's skimmed third pass was redone by reviewer 2 (the Hebrew of LR1 read as a whole).
- Gate bug found by the review: the נסג gate missed inflected forms (`ונסוגים`, LR2 29.v13) – fixed.
- **Layout:** the four new `translation.rtl.md` files have no layout module yet (a layout session's work).
- Process slips caught by the checker: translators quoted 12 verses from memory before printing them; all corrected.

## Cross-corpus splits left for the lead

Inside the Egyptian corpus (recorded in renderings §15.6.x):
- jy.t `פורענות` (PE) / PH `(הרעה) הבאה`; ṯꜣi̯ and nḥm both `נטל` (older); skw / smꜣy.t both `פלוגה` (PE).
- mꜣjr `מסכנות` (BA, KP) / NU9 `הדך`.
- ḥwi̯ by sense in IP (`הכה` / `מציף` / `מוטחים` / `כבושות`); wꜣi̯ r, sḫr, šdi̯ (`חלץ` / `הוציא` / `משך` / `חפר`), mr.t, sḏr.
- pḥ `הגיע` / `השיג` and spr "arrive" `הגיע`; qd.t `קדת` (LR) / AM 17.18; ꜣtj `חסר` (LR) / AN 18.17 `אומלל`; nḥi̯ / wḫꜣ both `בקש`.
- ḥmw `משוט־ההגה` (PE, PH) / AM's `משוט`.
- mꜣꜣ "see" `ראה` (BA, IP) / `חזה` (PE and most of the corpus); ḥḏi̯ `חרב` (IP, NF) / PE `הזיק` / `הרס`; wšd in PE (`נשאל` / `פנה`).
- Notation (corpus-wide ruling wanted): a lost stem with a surviving suffix (`[…]ו`, ≈ 10 IP lines); a wholly restored one-letter
  prefix word (`[ו]`, `[ל]`, LR); obscure written words shown `[…]?` (LR3 43.1, 47.13, 58.7).
No split with another corpus was opened (the `אִכָּר` reservation of the Sumerian *engar* was respected).
