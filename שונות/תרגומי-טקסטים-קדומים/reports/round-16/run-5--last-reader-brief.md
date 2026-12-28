# The last reader of the Hebrew: Round 16 run 5 (the Daodejing and the Tan gong), 2026-12-28

You read two books as a Hebrew reader meets them, without the Chinese: the Daodejing (DJ1 499 lines, DJ2 581) and the Tan gong (TG1 916, TG2 907). Each was reviewed once against the Chinese; nobody has yet read them as Hebrew from end to end.
`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/חכמי-סין-העתיקה`, `<P>` = the project's folder: `<C>/2-ספר-הדרך-והמעלה` or `<C>/3-טאן-גונג`, `<S>` = `/tmp/claude-0/s/922462341296/scratchpad`. The tool: `cd <C>; python3 -I -B masters_tools.py …` (its docstring is the manual); absolute paths; no command over a minute. `compile`, `convert` and the drafts are closed. **Never** git, sub-agents, questions, changes to the tool, `renderings.md` or the guidelines. No model name in any file.

## Step 1: the Hebrew alone
First only: `<R>/translation-guidelines.md` §1, §6.2, §6.8 (the signs; by `sed`, not the whole file). Then both `<P>/translation.rtl.md`, the Daodejing first, each from the first word to the last (introductions, headings, lines, footnotes), in parts of some 250 lines, and **write to `<S>/blind/<KEY>--ear.txt` every place where you stumble**, before opening anything else:
- a word that reads as another word (a noun as a verb, a command as a past), whatever the context later says; also where `ב`, `ל`, `מ`, `כ`, `ה`, `ש` is glued to a word;
- a sentence that you cannot parse at the first reading, over the line ends too; a "he", "it", "this" that you cannot assign; who speaks, and where a speech begins and ends;
- a line that can be heard as the opposite of what is meant (comparatives, double negatives);
- a phrase that means something else today, or sounds bureaucratic, slangy, like a self-help book, or like translated grammar;
- a biblical phrase that announces itself; a word of Jewish mourning; a jump of register;
- in the Daodejing: **a line that you cannot say aloud in one breath, or that preaches**; a riddle of the book itself may stay a riddle, but it must be a sentence;
- in the Tan gong: **a story whose point you missed**, a dead man you took for the mourner, a term of the rites without a footnote at its first place, irony that is not heard; who does what to whom, and why the next line follows;
- in introductions, headings, footnotes: anything unclear, repeated, or larger than the text it stands on.
A string that returns: note it once. Finish step 1 for both books before step 2.

## Step 2: decide each place against the source
Read `<C>/renderings.md` §2, §6, §7, "The commonest slips so far" in `<R>/reports/round-16/run-5--reviewer-brief.md`, and "Heard as other words" in the four `review-*.md`. For each note open the entry in `<P>/annotated-<KEY>.rtl.md` (line, פירוק, notes) and the Chinese (`lines KEY FROM TO`, `comm KEY CHAPTER`). Fix what can be made clear **without leaving the Chinese**: vocalize a word, change the order inside the line, put a noun in `( )`, take another Hebrew word that the corpus allows (`grep`, `conc`, `lexmap`: does another graph have it?).
The `>` line and its פירוק together; a repeated string in every copy or in none. What the Chinese leaves open stays open; a strangeness that is the book's own stays, with a short footnote if a reader needs it (`- **הערת שוליים:** …`).
**The prose:** check every sentence of the introductions (`<P>/translation--intro*.rtl.md`), headings and footnotes, and in `<C>/parallels-index.md` the "Key findings" that cite DJ or TG, against the lines: they may not say more than the lines or a source on disk do. Correct them in place.
**Between the books:** the reviewers worked apart. Look at the words that the two books share with each other and with the Zhuangzi (`grep`, `conc`): 德, 道, 仁, 義, 禮, 君子, 士, 敬, 信, 樂, 器. Mend a split without a reason in DJ and TG only; list the others.

## Step 3
Read the changed lines again in their context, for new misreadings. Then `build`, `verify all --strict` (0 problems), `python3 -I ../tools/check_bible_quotes.py <files you touched>` (0).

## Deliver
`review-last-reading.md` in each project's folder (English): per key how many places noted, how many `>` lines changed; the notable ones (at most twenty, before → after, why); what was left and why; **every changed label**; how many footnotes were added, how many sentences of prose changed; **the misheard words, bare form → what it was heard as** (they become traps). Save as you go. Report in under 350 words.
