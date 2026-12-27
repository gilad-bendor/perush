# The last reader of the Hebrew: Round 15 run 2 (the Songs of the South), 2026-12-28

You read these poems as a Hebrew reader meets them, without the Chinese: Li Sao (LS, 376 lines), the Nine Songs (JG, 255), the Questions of Heaven (TW, 373), the two Summons of the Soul (ZH 172, DZ 133): 1,309 lines. Each was reviewed against the Chinese; nobody has yet read them as Hebrew from end to end.
`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/שירי-הדרום-של-סין`, `<S>` = `/tmp/claude-0/s/445353686709/scratchpad`. The tool: `cd <C>; python3 -I -B chu_tools.py …` (its docstring is the manual); absolute paths; no command over a minute. **Never** git, sub-agents, questions, changes to the tool, `renderings.md` or the guidelines.

## Step 1: the Hebrew alone
First only: `<R>/translation-guidelines.md` §1, §6.2, §6.8 (the signs). Then, one after another, the four `<C>/<project>/translation.rtl.md` (introductions, headings, lines, footnotes), and **write to `<S>/blind/<KEY>--ear.txt` every place where you stumble**, before opening anything else:
- a word that reads as another word (a noun as a verb, a command as a past), whatever the context later says; also where `ב`, `ל`, `מ`, `כ`, `ה`, `ש` is glued to a word;
- a sentence you cannot parse at the first reading, over the line ends too; a "he", "she", "it", "you" you cannot assign; who speaks, and where a speech begins and ends;
- a line that can be read as the opposite of what is meant;
- a phrase that means something else today, sounds bureaucratic, slangy, or like translated grammar;
- a biblical phrase that announces itself; a jump of register;
- a scene that does not hold together: who does what to whom, and why the next line follows (the Questions jump on purpose: there ask only whether each question is a sentence);
- in introductions, headings, footnotes: anything unclear, repeated, or larger than the text it stands on; a word that needs a footnote and has none.
A string that returns: note it once. Finish step 1 for a whole project before its step 2.

## Step 2: decide each place against the source
Read `<C>/renderings.md` and "The commonest slips so far" in `<R>/reports/round-15/run-2--reviewer-brief.md`. For each note open the entry in `annotated-<KEY>.rtl.md` (line, פירוק, notes) and the Chinese (`lines KEY FROM TO`). Fix what can be made clear **without leaving the Chinese**: vocalize a word, change the order inside the line, put a noun in `( )`, take another Hebrew word that the corpus allows (`grep`, `conc`, `lexmap`: does another graph have it?).
The `>` line and its פירוק together; a repeated string in every copy, in all five keys, or in none. ` · ` stands exactly where the Chinese has its cry. What the Chinese leaves open (sex, number, who speaks) stays open: a strangeness that is the poem's own stays, with a short footnote if a reader needs it (`- **הערת שוליים:** …`).
**The prose:** check every sentence of the introductions (`translation--intro*.rtl.md`), headings and footnotes, and **"Key findings" in `<C>/parallels-index.md`**, against the lines: they may not say more than the lines or a source on disk do (`zhu`, `hong`, `lines`). Qu Yuan's life, "shamans", the sexes of the Nine Songs are what the commentators say, never facts. Correct them in place.

## Step 3
Read the changed lines again in their context, for new misreadings. Then `build`, `verify all --strict` (0 problems), `python3 -I ../tools/check_bible_quotes.py <files you touched>` (0).

## Deliver
`<C>/review-last-reading.md` (English): per text how many places noted, how many `>` lines changed; the notable ones (at most fifteen, before → after, why); what was left and why; **every changed label**; how many sentences of prose were changed; **the misheard words, bare form → what it was heard as** (they become traps). Save as you go. Report in under 350 words.
