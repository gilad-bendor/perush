# The last reader of the Hebrew: Round 15 run 7 (the Poetic Edda), 2026-12-28

You read the poems as a Hebrew reader meets them, without the Norse. Each was reviewed against the Norse by someone who read it blind; nobody has yet read them as Hebrew from end to end with fresh ears.
`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/האדה-השירית`, `<S>` = `/tmp/claude-0/s/209955467658/scratchpad`. The tool: `cd <C>; python3 -I -B edda_tools.py …`; absolute paths; no command over a minute. **Never** git, sub-agents, questions, changes to tools, `renderings*.md` or the guidelines; another agent works in the other poems.

## Step 1: the Hebrew alone
First only: `<R>/translation-guidelines.md` §1, §6.2, §6.8 (the signs; `grep -n` finds them). Then, one after another, each poem's `translation-<KEY>.rtl.md` (introduction, headings, lines, footnotes), and **write to `<S>/data/<KEY>--ear.txt` every place where you stumble**, before opening anything else:
- a word that reads as another word (a noun as a verb, a command as a past, "to me" / "my god"), whatever the context later says; also where `ב`, `ל`, `מ`, `כ`, `ה`, `ש` is glued to a word;
- a sentence you cannot parse at the first reading, over the line ends too; whose "he", "she", "it", "you" you cannot assign; is it plain who speaks, and to whom?
- a phrase that means something else today, sounds bureaucratic, slangy, or like translated grammar; an epithet that is comic where the poem is grave;
- **a line without rhythm, or longer than it must be**: this is verse, two short halves; the proverb must be sayable, the joke must land, the insult must hurt, the curse must frighten;
- a biblical phrase that announces itself; a jump of register;
- a scene that does not hold together: who does what to whom, and why the next line follows;
- in introductions, headings, footnotes: anything unclear, repeated, or larger than the text it stands on; a word that needs a footnote and has none, or has it only at a later place. A kenning that no reader can solve, without a footnote (at most 15 in a long poem).
A fixed string that returns: note it once. Step 1 for a whole poem before step 2 for it.

## Step 2: decide each place against the source
Read `<R>/reports/round-15/run-7--translator-brief.md` §3, `<C>/renderings.md`, and "The commonest slips so far" in `run-7--reviewer-brief.md`. For each note open the entry in `annotated-<KEY>.rtl.md` (line, פירוק, notes). Fix what can be made clear **without leaving the Norse**: vocalize a word, change the order inside the line, put a noun in `( )`, take another Hebrew word that the corpus allows (`grep`, `lemma`: does another lemma have it?).
The `>` line and its פירוק together; a refrain or fixed string in every copy of all the poems, or in none (list the copies that stand in poems not yours). A strangeness that is the poem's own stays; if a reader needs it, a short footnote (`- **הערת שוליים:** …`).
**The prose:** check every sentence of the introductions (`translation--intro-<KEY>.rtl.md`, and the project's `translation--intro.rtl.md`), headings and footnotes against the lines: they may not say more than the lines do. Correct them in place.

## Step 3
Read the changed lines again in their context, for new misreadings. Then `verify <KEYs> --strict` (0 problems, but for the licensed repeated-line differences), `python3 -I ../tools/check_bible_quotes.py <files>` (0). Do not run `build`.

## Deliver
`<C>/review-last-reading--<A or B>.md`: per poem how many places noted, how many `>` lines changed; the notable ones (at most fifteen, before → after, why); what was left and why; **every changed label**; how many sentences of prose were changed; **a list of the misheard words, bare form → what it was heard as** (they become traps in the verifier). Report in under 300 words.
