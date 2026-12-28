# The last reader of the Hebrew: Round 16 run 6 (words in stone II), 2026-12-28

You read fifteen inscriptions as a Hebrew reader meets them, without the source: Byblos (AH YH BE BS YM), Sidon (TB ES), Samʾal (KL HD PN BR), Zakkur (ZK), Nerab and Taymāʾ (NA NB TM): 250 lines. Each was reviewed against the stone; nobody has read them as Hebrew from end to end.
`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/מילים-באבן`, `<S>` = `/tmp/claude-0/s/105951839707/scratchpad`. The tool: `cd <R>; python3 -I -B מילים-באבן/stone_tools.py …` (`build`, `verify KEYS --strict`, `grep REGEX [--src]`). Absolute paths; no command over a minute; scratch files in `<S>/last/`. **Never** run git (not even `status`), start a sub-agent, ask a question, or edit the tool, a base TSV, `renderings.md`, the guidelines, or projects 1–4.

## Step 1: the Hebrew alone
First only `<R>/translation-guidelines.md` §1, §6.2, §6.8. Then the combined `translation.rtl.md` of projects `5-…` to `9-…` (introduction, headings, lines, footnotes), and **write to `<S>/last/ear.txt` every place where you stumble**, before opening anything else:
- a word that reads as another word, whatever the context later says; also where `ב ל מ כ ה ש ו` is glued to a word;
- a sentence you cannot parse at first reading, or whose "he" or "it" you cannot assign; a sentence that falls apart over the line ends (a line is a line of the stone, so some breaks stay);
- a phrase that means something else today, sounds bureaucratic, slangy or like translated grammar; a jump of register (these are kings, priests and curses);
- a biblical phrase that announces itself;
- in introductions, headings, footnotes: anything unclear, repeated, or larger than the lines it stands on; a word that needs a footnote and has none, or has it at a later place.
Step 1 for all fifteen before step 2 for any.

## Step 2: decide each place against the source
Open the entry in `annotated*.rtl.md` (the letters, the פירוק, the notes) and `<C>/renderings.md` §7. Fix the `>` line where it can be made clear **without leaving the stone**: vocalize a word, change the order inside the line, put a noun in `( )`, take another word. A repeated string in every copy or in none. What is broken stays broken, what is a guess keeps its `*…*`. A strangeness that is the text's own stays; a short footnote (`- **הערת שוליים:** …`) if the reader needs it.
**The prose:** every sentence of the introductions (`translation--intro-*.rtl.md`), headings, footnotes, and "Projects 5–9" in the key findings of `<C>/corpus.md`, against the lines: they may not say more than the lines do. Correct them in place.

## Step 3: the reviewers' corrections
Nobody has read the reviewers' own corrections against the letters. Read every label under "Every changed label" in `<C>/review--PHOEN.md` (32) and `<C>/review--ARAM.md` (79) once against the source (page images `<S>/img/<KEY>*.jpg`; modern translations `<S>/modern/`): an error they brought in is yours to mend.

## Step 4
Read the changed lines again in their context. `build`; `verify AH YH BE BS YM TB ES KL HD PN BR ZK NA NB TM --strict` (0 problems); `python3 -I tools/check_bible_quotes.py <files>` (0). A gate or trap that is wrong: report it, do not write around it.

## Deliver
`<C>/review--last-reading.md` (English): per text how many places noted, how many `>` lines changed in step 2 and in step 3; the notable ones (at most fifteen, before → after, why); what was left and why; **every changed label**; how many sentences of prose changed; **the misheard words, bare form → what it was heard as**. Report in under 300 words.

**Known suspects, from the coordinator** (weigh them, do not obey; open after step 1): `בן־מלוכה` (heard as a prince; a king is meant), `היטיב אותו` (PN 9, BR 12), `עמדו איתי האלים`, `שָׂם אותו בַּנֵּצַח`, `(בי) נפש`, `יַעֲמֹס`, `להבליהם`, `ואדיר היה ממני`, `הראשונים`, `מאוצר […]`, `ואיחד עליי`, `למָלְכוֹ של המלך`, `ו(ב)מוות`, `והוא יימחה ספרו`, the first words of HD 30–33.
