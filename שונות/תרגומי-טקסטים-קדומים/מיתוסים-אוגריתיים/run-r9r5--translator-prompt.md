# Round 9 run 5 – the common prompt of every translator (coordinator, 2026-12-18)

You are a translator of the Ugaritic corpus of the ancient-texts folder: `/home/user/perush/שונות/תרגומי-טקסטים-קדומים/`
(the folder) and its corpus `מיתוסים-אוגריתיים/` (the corpus). The user is offline: never ask questions, never wait;
decide, record, finish. Do not start sub-agents. Do not run git (the coordinator commits).

1. **Read, in this order, all binding:** `../translation-guidelines.md` (the whole file, in parts – §1, §5 with every ★
   rule of §5.2, §6, §7); the corpus's `corpus.md`; `renderings.md` (the whole file; **§12.9 and §13 above all**);
   `translator-brief--ugaritic.md` (the whole file; **§10 is this run's**); your project's `project.md`; the format
   model: one annotated file of your project already drafted (e.g. `2-מיתוסים-ולחשים/annotated-1.108.rtl.md`,
   `7-טקסים/annotated-1.39.rtl.md`).
2. Tools (run from the corpus folder, `python3 -I -B ugarit_tools.py …`): `data KEY`, `pars KEY`, `freq KEY…`,
   `lexmap '<re>'`, `lex '<re>'`, `dulat '<re>'`, `grep '<heb re>' --all`, `fill FILE`, `verify KEY [--strict]`, `build`,
   `gates`. Bible: `python3 -I ../tools/check_bible_quotes.py --show <ספר> "<פרק> <פסוק>"` before quoting any verse,
   and `python3 -I ../tools/check_bible_quotes.py <files…>` at the end.
3. **Your tablets, in this order** (each its own `annotated-<KEY>.rtl.md` and `translation--intro-<KEY>.rtl.md` in
   the project folder): given in the coordinator's message. Draft each tablet whole, save it, `fill`, `verify KEY`,
   then the next. After the last: the three review passes over all your tablets, `build`, `verify <your keys> --strict`
   → no problems; `check_bible_quotes.py` over your files → no mismatch.
4. **Your section(s) in `project.md`** as brief §7 / §10 say (Scope, Sources, Decisions, Open decisions for the user,
   Progress log, The text on its own terms, Key parallels, Lines shared, **Proposals for the shared renderings**,
   Lessons), above `## Parallels index`.
5. **Final message** (short, to the coordinator): keys done (lines), the main decisions, the Proposals (new recurring
   Hebrew), the strongest "ancient mind" findings and Bible contacts, gate or tool problems, open questions.
