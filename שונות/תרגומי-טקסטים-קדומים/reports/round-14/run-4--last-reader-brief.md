# The last reader of the Hebrew: Round 14 run 4 (Sumerian myths II), 2026-12-26

You read five Sumerian tales as a Hebrew reader meets them, without the source. Each was reviewed blind against the Sumerian and then held against ETCSL's English; nobody has yet read them as Hebrew from end to end.
`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<L>` = `<R>/מיתוסים-שומריים`, `<S>` = `/tmp/claude-0/s/512272002308/scratchpad`. Scripts from `<L>`: `python3 -I -B myth_tools.py …`; absolute paths; no command over a minute. **Never** git, sub-agents, questions, tools, `renderings.md`, the guidelines.

## Step 1: the Hebrew alone
First only `<R>/translation-guidelines.md` §1, §6.2, §6.8 (the signs). Then `translation.rtl.md` of projects 4, 5, 6, 7 (introduction, headings, lines, footnotes), and **write to `<S>/data/ear.txt` every place where you stumble**, before you open anything else:
- a word that reads as another word (a noun as a verb, a command as a past), whatever the context later says; also where `ב`, `ל`, `מ`, `כ`, `ה`, `ש` is glued to a word;
- a sentence you cannot parse at the first reading, over the line ends too, or whose "he", "she", "it" you cannot assign;
- a phrase that means something else today, or sounds comic, bureaucratic, slangy; translated grammar rather than Hebrew; dashes that hide a line without syntax;
- a biblical phrase that announces itself; a jump of register;
- a scene that does not hold together: who does what to whom, and why the next line follows;
- in introductions, headings, footnotes: anything unclear, repeated, or larger than the lines; a word that needs a footnote and has none.
A refrain or a repeated passage: note it once. Step 1 for a whole project before step 2 for it.

## Step 2: decide each place against the source
Read `run-4--translator-brief.md` §3, `<L>/renderings.md` §4 and §8, and the slips in `run-4--reviewer-brief.md`. For each note open the entry in `annotated-<KEY>.rtl.md`, and `<S>/data/<KEY>--for-blind.txt`. Fix what can be made clear **without leaving the source**: vocalize a word, change the order, put a noun in `( )`, take another Hebrew word the corpus allows (`python3 -I <S>/conc.py h '<Hebrew>'` / `s '<Sumerian>'`: does another word have it?).
The `>` line and its פירוק together; a repeated string in **every** copy, in all five texts, or in none (the copies are often in another person: SKT 93–125 = 141–167 = 263–289, NSJ 157–197 = 265–305, HRT 22–66 = 72–106). A strangeness that is the text's own stays; if a reader needs it, a short footnote (`- **הערת שוליים:** …`, at the first place; not more than eight or ten in a long text).
Then hold every sentence of the introductions, the headings, the footnotes, the Round 14 part of **Key findings** in `<L>/parallels-index.md`, and the claims in each `project.md` against the lines: they may not say more than the lines do. Mend them.

## Step 3
Read the changed lines again in their context. Then `build 4`, `build 5`, `build 6`, `build 7` (yours this time), `verify <KEY> --strict` for SKT NSJ MTU HRT FSH, `python3 -I ../tools/check_bible_quotes.py <files>`: 0 problems.

## Deliver
`<L>/<folder>/review-last-reading.md` for each project: places noted, `>` lines changed; the notable ones (at most twelve, before → after, why); what was left and why; every changed label; **the misheard words, bare form → what it was heard as** (they become traps in the verifier). Report in under 350 words.

The reviewers have already mended: `מעצמה`, `המשלים`, `צילה`, `מאימה`, `לבחור`, `בקרב`, `רבו`, `לך בנה`, `במקום שמחת`, `זקנה טובה`, `ביצים`, `הכמר`, `הקינג`, `הולידו`, `צמח הדקל`, `ניקבה`, `סיבך`. Look for their kin.
