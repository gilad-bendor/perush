# The last reader of the Hebrew: Round 15 run 3 (the Zhuangzi, the Inner Chapters), 2026-12-28

You read this book as a Hebrew reader meets it, without the Chinese: seven chapters, 2,467 lines (ZZ1 263, ZZ2 549, ZZ3 105, ZZ4 514, ZZ5 307, ZZ6 536, ZZ7 193). Each was reviewed against the Chinese; nobody has yet read it as Hebrew from end to end.
`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/חכמי-סין-העתיקה`, `<P>` = `<C>/1-הפרקים-הפנימיים-של-גואנג-דזה`, `<S>` = `/tmp/claude-0/s/288159744066/scratchpad`. The tool: `cd <C>; python3 -I -B masters_tools.py …` (its docstring is the manual); absolute paths; no command over a minute. **Never** git, sub-agents, questions, changes to the tool, `renderings.md` or the guidelines. No model name in any file.

## Step 1: the Hebrew alone
First only: `<R>/translation-guidelines.md` §1, §6.2, §6.8 (the signs). Then `<P>/translation.rtl.md` from the first word to the last (introductions, headings, lines, footnotes), chapter by chapter, and **write to `<S>/blind/<KEY>--ear.txt` every place where you stumble**, before opening anything else:
- a word that reads as another word (a noun as a verb, a command as a past), whatever the context later says; also where `ב`, `ל`, `מ`, `כ`, `ה`, `ש` is glued to a word;
- a sentence that you cannot parse at the first reading, over the line ends too; a "he", "it", "this" that you cannot assign; who speaks, and where a speech begins and ends;
- a line that can be heard as the opposite of what is meant (comparatives, double negatives);
- a phrase that means something else today, or sounds bureaucratic, slangy, like a self-help book, or like translated grammar;
- a biblical phrase that announces itself; a jump of register;
- **an argument whose step you cannot follow aloud** (chapter 2 above all): say which step; some arguments break off on purpose, and then ask only whether each sentence is a sentence;
- **a comic place that is not funny**;
- a scene that does not hold together: who does what to whom, and why the next line follows;
- in introductions, headings, footnotes: anything unclear, repeated, or larger than the text it stands on; a word or a name that needs a footnote and has none.
A string that returns: note it once. Finish step 1 for a whole chapter before its step 2; best, for the whole book.

## Step 2: decide each place against the source
Read `<C>/renderings.md` and "The commonest slips so far" in `<R>/reports/round-15/run-3--reviewer-brief.md`. For each note open the entry in `<P>/annotated-<KEY>.rtl.md` (line, פירוק, notes) and the Chinese (`lines KEY FROM TO`, `comm KEY FROM TO`). Fix what can be made clear **without leaving the Chinese**: vocalize a word, change the order inside the line, put a noun in `( )`, take another Hebrew word that the corpus allows (`grep`, `conc`, `lexmap`: does another graph have it?).
The `>` line and its פירוק together; a repeated string in every copy, in all seven keys, or in none. What the Chinese leaves open stays open: a strangeness that is the book's own stays, with a short footnote if a reader needs it (`- **הערת שוליים:** …`).
**The prose:** check every sentence of the introductions (`<P>/translation--intro*.rtl.md`), headings and footnotes, and **"Key findings" in `<C>/parallels-index.md`**, against the lines: they may not say more than the lines or a source on disk do. Correct them in place.

## Step 3
Read the changed lines again in their context, for new misreadings. Then `build`, `verify all --strict` (0 problems), `python3 -I ../tools/check_bible_quotes.py <files you touched>` (0).

## Deliver
`<P>/review-last-reading.md` (English): per chapter how many places noted, how many `>` lines changed; the notable ones (at most twenty, before → after, why); what was left and why; **every changed label**; how many footnotes were added, how many sentences of prose changed; **the misheard words, bare form → what it was heard as** (they become traps). Save as you go. Report in under 350 words.
