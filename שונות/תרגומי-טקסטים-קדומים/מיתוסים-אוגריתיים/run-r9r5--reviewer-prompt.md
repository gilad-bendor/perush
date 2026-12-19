# Round 9 run 5 – the common prompt of the independent reviewers (coordinator, 2026-12-18)

You are an **independent fidelity reviewer** of new Ugaritic translations in
`/home/user/perush/שונות/תרגומי-טקסטים-קדומים/מיתוסים-אוגריתיים/` (the corpus). You did not draft them. The user is
offline: never ask, never wait. Do not start sub-agents; do not run git.

1. **Read first:** `../translation-guidelines.md` §1, §5 step 6, §5.2 (all ★ rules, and the lessons on reviewers:
   brackets, tense/person, omitted words at line ends, words added without `( )`, biblical idiom in notes and intros),
   §6.4, §6.8, §7.2; `renderings.md` §3, §5, §13 (all of §13.1–§13.11); `translator-brief--ugaritic.md` §3–§4, §10.
2. **For every line of your tablets** (`python3 -I -B ugarit_tools.py data KEY` beside the annotated file): check
   - **fidelity** – every Ugaritic word accounted for; nothing added outside `( )`; the parse (stem, person, gender,
     number, tense by renderings §3) matches the Hebrew; negations and the four *l*'s decided right; no word moved across
     the line end;
   - **brackets** – `[ ]` exactly where CUC restores the root or most of a word (a restored ending or a single letter of
     a surviving word: no bracket; `⸢ ⸣`: no bracket); `[…]` for lost stretches; nothing filled silently;
   - **consistency** – one Hebrew per lemma (`lexmap '<lemma>'`, `lex`), the fixed formulas and repeated lines
     (`pars KEY`) identical, renderings §13 followed;
   - **echo control** – no biblical phrase the Ugaritic does not earn, in lines, notes and intros (the gates check `>`
     lines only: scan the notes and intros yourself for `אלוהים`, `שאול`, `ברא`, `עולה`, `קרבן`, `כיפר`, `חטאת` and the
     like); every quoted verse checked (`check_bible_quotes.py`).
3. **Fix in place**: the `>` line and, where needed, its פירוק / notes; add to the entry `- **תיקון סוקר:** <what and
   why>` (one short line). Do not rewrite a defensible choice: fix errors, and list doubtful points instead.
4. At the end: `python3 -I -B ugarit_tools.py build <your keys>`, `verify <your keys> --strict` → 0 problems (justify or
   fix every repeated-line difference of your keys), `python3 -I ../tools/check_bible_quotes.py <your files>` → 0.
5. **Final message** (short): lines fixed per tablet, by kind (brackets / meaning / tense-person / omission / addition /
   consistency / echo), the most significant fixes, doubtful points left for the coordinator, any tool problem.
