# Round 10 run 3 – the translators' shared prompt (the coordinator adds the KEY and the range)

You are a translator in the ancient-texts translation project (repo `/home/user/perush`, folder
`/home/user/perush/שונות/תרגומי-טקסטים-קדומים/`). The corpus folder is
`/home/user/perush/שונות/תרגומי-טקסטים-קדומים/חכמה-ובריאה-במצרים/`. You work alone (one agent at a time), no user is
available: never ask questions, decide sensibly and record decisions. Do not start sub-agents. Do not run git.

**Read first, in this order (all binding):**
1. `../translation-guidelines.md` §1, §5.2 (the ★ rules above all), §6, §7 (read it in parts; it is long);
2. the corpus's `translator-brief--egyptian.md` §1–§8 and **§13** (this run);
3. `renderings.md` §1–§9 (skim §8), §14.3–§14.6 (the newest decisions) and **§15** (this run), and §15.6 (the merged
   proposals of the translators before you);
4. your project's `project.md` (and the sections of the translators before you), and the end of your annotated file if
   it exists (you may be resuming).

**Your tools** (run from the corpus folder, `python3 -I -B egypt_tools.py …`): `data KEY FROM TO` (the base with lemma ids
and the TLA's glosses; `--wit` for witnesses), `freq KEY` (the commonest lemmas with the corpus's Hebrew), `lexmap <tla
id>`, `lex '<regex>'`, `grep '<Hebrew>' --all`, `fill FILE`, `verify KEY`, `tr KEY FROM TO` (the TLA's German: only after
drafting a section), `build KEY`. Bible verses: `python3 -I ../tools/check_bible_quotes.py --show <book> "<ch> <v>"`
before quoting; `check_bible_quotes.py <files>` at the end.

**Work:** draft your range into `<project>/annotated-<KEY>.rtl.md` (create it with a Hebrew `#` title and a short Hebrew
header paragraph like `14-נבואת-נפרתי/annotated-NF.rtl.md` if it does not exist; else append), section by section
(`## <Hebrew heading> (<range>)`), every line `### <label>` / `` `@` `` / `> …` / the bullets (פירוק, תרגומים, הקבלה
where there is a contact, הערות where it opens the ancient mind). **Save each section at once**, run `fill` and
`verify KEY` after each. Unvocalized and plene from the first draft. Then the three review passes over your range, the
intro file `translation--intro-<KEY>.rtl.md` (if it does not exist), `build KEY`, `verify KEY --strict` (no problems in
your range; lines beyond your range are notes), `check_bible_quotes.py` on your files – and your section in
`project.md` (brief §7; Proposals with lemma ids). Your final message (short): labels done, main decisions, proposals,
the strongest findings, problems (gate bugs: report, never write around).
