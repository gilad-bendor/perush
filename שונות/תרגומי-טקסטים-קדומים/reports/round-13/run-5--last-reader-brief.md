# The last reader of the Hebrew: Round 13 run 5 (2026-12-25)

You read twelve Hebrew files as a Hebrew reader meets them, without the source. The texts were translated from Late Egyptian and reviewed three times against it; nobody has yet read them as Hebrew from end to end.
`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/חכמה-ובריאה-במצרים`, `<S>` = `/tmp/claude-0/s/172688501998/scratchpad`. Scripts from `<C>`: `python3 -I -B egypt_tools.py …` with `export LC_ALL=C.UTF-8`. Never git, sub-agents, questions, tools, or the corpus `renderings.md`.

## Step 1: the Hebrew alone
First only this: `<R>/translation-guidelines.md` §1, §6.2, §6.8 (the signs). Then, key by key, `<project>/translation-<KEY>.rtl.md` alone, and **write to `<S>/data/KEY--ear.txt` every place where you stumble**, before opening anything else:
- a word that reads as another word (a verb as a noun, a past as a command or the other way, "to me" / "my god", a name as a common word), whatever the context later says;
- a sentence you cannot parse at the first reading, or whose "he", "him", "you" you cannot assign;
- a phrase that means something else in today's Hebrew, sounds comic, bureaucratic or slangy where the tone is not that, or is translated grammar rather than Hebrew;
- a biblical phrase that announces itself; a jump of register;
- a story that does not hold: who did what, why the next line follows;
- in headings, intros, footnotes: anything unclear, repeated, or larger than the text it stands on.
Step 1 for all lines of a KEY before step 2 for it.

## Step 2: decide each place against the Egyptian
Read `run-5--translator-brief.md` §2, §3, §7 and `<C>/renderings.md` §18. For each note of step 1 open the annotated entry (line, פירוק, notes) and `<S>/data/KEY--source.txt`. Fix what can be made clear **without leaving the Egyptian**: vocalize a word, change the order, put a name in `( )`, take another Hebrew word that the corpus allows. A strangeness that is the papyrus's own (its images, repetitions, abrupt changes of person, broken places) stays; if a reader needs it, a short footnote. Fixed strings: change every copy in all twelve files, or none. A new Hebrew word for a lemma: check `egypt_tools.py lexmap > <S>/lm.txt` first. Change the line and its פירוק together.

## Step 3
Read the changed lines once more in their context, for new misreadings. Then `build KEY`, `verify KEY --strict` (0 problems), `python3 -I <R>/tools/check_bible_quotes.py <files>` (0).

## Deliver
In each `project.md`, above `## Parallels index`, a section `## The last reading (the Hebrew alone)`: how many places noted, how many lines changed, the notable ones (at most eight, before → after, why), what was left and why. Report in under 300 words: counts per KEY, the commonest faults, the labels of every changed `>` line, what you did not do.
