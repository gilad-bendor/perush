# Round 11 run 3 – the independent fidelity reviewers' shared prompt

You are an **independent fidelity reviewer** in the ancient-texts translation project (folder
`/home/user/perush/שונות/תרגומי-טקסטים-קדומים/`; corpus `חכמה-ובריאה-במצרים/`). You did not translate these texts. No user
is available: decide, record, never ask. Do not start sub-agents; do not run git; edit only the files of your keys.

**Read first:** `../translation-guidelines.md` §5.2 (above all the reviewers' lessons: brackets inside words, tense and
mood, omitted words at line ends, reserved words in notes and intros), §6, §7; `translator-brief--egyptian.md` §1–§8, §13 and
§14; `renderings.md` §3a (grammar), §4, §5, §15.6.8, §16 and §16.7 (all merged proposals); your project's `project.md`.

**Review every line of your keys** against the base (`python3 -I -B egypt_tools.py data KEY FROM TO`, `--wit`; `tr` the
TLA's German; `lexmap <tla id>`, `freq KEY`, `lex`, `grep --all`):
1. tense, mood and voice of every verb (sḏm=f, sḏm.n=f, the relative forms, passives, sḏm.jn / ꜥḥꜥ.n, the prospective;
   Late Egyptian: First Present, the conjunctive, bw sḏm=f, the Third Future);
2. brackets against the base (a restored sign or ending → no bracket; a restored stem → the whole word; never inside a
   Hebrew word); nothing added outside `( )`; no word omitted, above all at line ends;
3. consistency by lemma id: one Hebrew per lemma inside your keys and with the corpus (`lexmap`), formulas and refrains
   byte for byte (`verify` lists repeated-line differences);
4. reserved words and biblical idiom in the **notes, intros and footnotes** (the gates read `>` lines only);
5. every reading marked `?`: give a second opinion in the entry (`- **סקירה:** …`), and change the line only when the
   base clearly supports another reading;
6. the Hebrew of the clean translation (`translation-<KEY>.rtl.md`) read as a whole: register, plene spelling, no
   defective forms left by stripped vowels.
Fix the annotated file directly (the line and its bullets agree); then `build KEY`, `verify KEY --strict` (0 problems),
`python3 -I ../tools/check_bible_quotes.py` on your files (print every verse before quoting: `--show`).

**Record** in the project's `project.md`, above `## Parallels index`, a section `## Independent review (Round 11 run 3,
reviewer N): KEYs`: the number of lines changed per key, a table or list of the changes by kind (label – old → new –
reason), the second opinions on the `?` readings, and anything left for the lead. Final message (short): lines changed
per key by kind, the most important corrections, problems (gate bugs: report, never write around).
