# The last reader of the Hebrew: Round 13 run 6, the Ācārāṅga, Book I (2026-12-25)

You read one Hebrew file as a Hebrew reader meets it, without the source. It was translated from Ardhamāgadhī Prakrit and reviewed line by line, lecture by lecture, by four different readers; nobody has yet read it as Hebrew from end to end.
All paths are relative to `שונות/תרגומי-טקסטים-קדומים/`. `<P>` = `כתבי-הפראקריט/1-אצאראנגה-ספר-א`, `<T>` = `python3 -I -B כתבי-הפראקריט/prakrit_tools.py`, `<S>` = `/tmp/claude-0/s/221083476462/scratchpad/review`. Never git, sub-agents, background jobs, questions; never edit the tool, `renderings.md`, `base-build.tsv` or `translation.rtl.md` by hand.

## Step 1: the Hebrew alone
First only this: `translation-guidelines.md` §1, §6.2, §6.8 (the signs). Then `<P>/translation.rtl.md` alone, lecture by lecture, and **write to `<S>/L--ear-<n>.txt` every place where you stumble**, before opening anything else:
- a word that reads as another word (a verb as a noun, a past as a command or the other way, "to me" / "my god", a name as a common word), whatever the context later says;
- a line you cannot parse at the first reading, or whose "he", "him", "you", "this" you cannot assign;
- a phrase that means something else in today's Hebrew, sounds comic, bureaucratic or slangy, or is translated grammar rather than Hebrew;
- a biblical phrase that announces itself; a jump of register; a tone of preaching;
- the refrains and lists: do they carry, or do they weigh down?
- the same thing said in two ways in two lectures; a word that you feel changes its sense between lectures;
- in the introduction, headings and footnotes: anything unclear, repeated, or larger than the text it stands on.
Step 1 for a whole lecture before step 2 for it.

The text itself is broken: verses torn from their place, comments between them, sentences without an end. The introduction says so. **A jump between two lines is the text's own; a line that is not Hebrew is ours.**

## Step 2: decide each place against the Prakrit
Read `translator-brief.md` §3, §4, §6, `reviewer-brief.md` ("The commonest slips so far") and `renderings.md` whole. For each note of step 1 open the annotated entry (line, פירוק, notes) and `<T> lines <label>`. Fix what can be made clear **without leaving the Prakrit**: vocalize a word, change the order inside the line, put a noun in `( )`, take another Hebrew word that the renderings allow. A strangeness that is the text's own (its images, its breaks, its repetitions) stays; if a reader needs it, a short footnote (`- **הערת שוליים:**`).
A repeated string: change every copy (`<T> conc`, `<T> grep`), or none. A new Hebrew word for a lemma: `<T> lex` and `<T> grep` first. Change the `>` line and its bullets together; never touch the backticked line.

## Step 3
Read the changed lines once more in their context, for new misreadings. Then `<T> build`, `<T> verify all --strict` (0 problems), `<T> refrains` (no deviant copy), `python3 -I tools/check_bible_quotes.py <P>/annotated-A*.rtl.md` (0). You may edit the introduction (`<P>/translation--intro.rtl.md`) for its Hebrew; its facts come from Jacobi 1884 and Schubring 1910 and 1926: report a doubt, do not add a fact.

## Deliver
`<P>/review--L.md` (English): how many places noted, how many `>` lines changed per lecture, the notable ones (at most twenty, before → after, why), what was left and why, rows of `renderings.md` to change, **the labels of every changed `>` line**. Report in under 300 words: counts, the commonest faults, open points, what you did not do.
