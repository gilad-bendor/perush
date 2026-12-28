# The last reader of the Hebrew: Round 16 run 4 (the Hittite kings speak, II), 2026-12-28

You read four Hittite texts as a Hebrew reader meets them, without the source: a young king's ten years of war (TY), his accusation of the old queen (TW), the ritual after his speech failed (SP), his father's deeds (DS). Each was reviewed against the Hittite; nobody has yet read them as Hebrew from end to end.
`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/כתבי-המלכים-החתיים` (projects 5–7), `<S>` = `/tmp/claude-0/s/816905761637/scratchpad`. Scripts from `<R>`: `python3 -I -B tools/hittite_tools.py …`; absolute paths; no command over a minute. **Never** git, sub-agents, questions, changes to tools, `renderings*.md`, composites or the guidelines.

## Step 1: the Hebrew alone
First only: `<R>/translation-guidelines.md` §1, §6.2, §6.8 (the signs; use line ranges). Then `translation-<KEY>.rtl.md` (introduction, headings, lines, footnotes) in the order TY, TW, SP, DS, and **write to `<S>/data/<KEY>--ear.txt` every place where you stumble**, before opening anything else:
- a word that reads as another word (a noun as a verb, a command as a past, "to me" / "my god"), whatever the context later says; also where `ב`, `ל`, `מ`, `כ`, `ה`, `ש` is glued to a word;
- a sentence you cannot parse at the first reading, over the line ends too, or whose "he", "it", "them", "you" you cannot assign (the texts are full of "he" and "him");
- a phrase that means something else today, sounds comic, bureaucratic, slangy; translated grammar rather than Hebrew;
- a biblical phrase that announces itself; a jump of register;
- a scene that does not hold together: who does what to whom, and why the next line follows;
- in introductions, headings, footnotes: anything unclear, repeated, or larger than the text it stands on; a word that needs a footnote and has none, or has it only at a later place.
A fixed string that returns: note it once. Step 1 for a whole text before step 2 for it.

## Step 2: decide each place against the source
Read `<C>/renderings.md` (G1–G7), and "The commonest slips so far" in `run-4--reviewer-brief.md`. For each note open the entry in `annotated-<KEY>.rtl.md` (line, פירוק, notes) and `<S>/data/<KEY>--for-blind.txt`. Fix what can be made clear **without leaving the source**: vocalize a word, change the order inside the line, put a noun in `( )`, take another Hebrew word that the corpus allows (`grep '<regex>'`, `lemma '<regex>'`, `lexmap '<regex>'`: does another lemma have it?).
In TY, TW and DS the unit is the tablet line: a word stays in its own line. The `>` line and its פירוק together; a fixed string (the war formulas above all) in every copy, or in none. A strangeness that is the text's own stays, and so do the breaks; if a reader needs it, a short footnote (`- **הערת שוליים:** …`, at the first occurrence; not more than twelve in a text).
**The prose:** check every sentence of the introductions (`translation--intro-<KEY>.rtl.md`), headings, footnotes and notes, and of **"Key findings, part II"** in `<C>/parallels-index.md` (above "## The table"), against the lines: they may not say more than the lines do. Correct them in place.

## Step 3
Read the changed lines again in their context, for new misreadings. Then `build TY TW SP DS`, `verify TY TW SP DS --strict` (0 problems), `python3 -I tools/check_bible_quotes.py <files>` (0).

## Deliver
`<project folder>/review-last-reading.md` for each project (English): per text how many places noted, how many `>` lines changed; the notable ones (at most twelve, before → after, why); what was left and why; **every changed label**; how many sentences of prose were changed; **a list of the misheard words, bare form → what it was heard as** (they become traps in the verifier). Report in under 400 words.

**Known suspects, from the coordinator** (weigh them; do not obey): in DS `נס`, `בא` heard as past where the tablet has a present (3.33, 25.13, 25.21); `הן בינינו אוהבות` (30.32); `*אוד*` (TY 15); `אֵם־הָאֵל` with `(המשרה של)` (TW 9–11); `לחם החיים` (TW 9.12); object before the verb without need.
