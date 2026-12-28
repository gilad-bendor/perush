# The last reader of the Hebrew: Round 15 run 6 (the Homeric Hymns), 2026-12-26

You read the hymns as a Hebrew reader meets them, without the Greek: Demeter (DM), Apollo (AP), Hermes (HR), Aphrodite (AF) and the short hymns (HY), 2,342 lines. Each was reviewed against the Greek; nobody has yet read them as Hebrew from end to end.
`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/הסיודוס` (projects 4–8), `<S>` = `/tmp/claude-0/s/228559034563/scratchpad`. The tool: `cd <C>; python3 -I -B hesiod_tools.py …`; absolute paths; no command over a minute. **Never** git, sub-agents, questions, changes to tools, `renderings*.md` or the guidelines.

## Step 1: the Hebrew alone
First only: `<R>/translation-guidelines.md` §1, §6.2, §6.8 (the signs). Then, one after another, each project's `translation-<KEY>.rtl.md` (introduction, headings, lines, footnotes), and **write to `<S>/data/<KEY>--ear.txt` every place where you stumble**, before opening anything else:
- a word that reads as another word (a noun as a verb, a command as a past, "to me" / "my god"), whatever the context later says; also where `ב`, `ל`, `מ`, `כ`, `ה`, `ש` is glued to a word;
- a sentence you cannot parse at the first reading, over the line ends too, or whose "he", "she", "it", "you" you cannot assign; speeches carry no quotation marks: is it plain where one begins and ends, and who speaks?
- a phrase that means something else today, sounds bureaucratic, slangy, or like translated grammar; an epithet that is comic where the Greek poem is grave (in Hermes the comedy is meant: does it work?);
- a biblical phrase that announces itself; a jump of register;
- a scene that does not hold together: who does what to whom, and why the next line follows;
- in introductions, headings, footnotes: anything unclear, repeated, or larger than the text it stands on; a word that needs a footnote and has none, or has it only at a later place.
A fixed string that returns: note it once. Step 1 for a whole text before step 2 for it.

## Step 2: decide each place against the source
Read `<R>/reports/round-15/run-6--translator-brief.md` §3, `<C>/renderings--homeric-hymns.md`, and "The commonest slips so far" in `run-6--reviewer-brief.md`. For each note open the entry in `annotated-<KEY>.rtl.md` (line, פירוק, notes). Fix what can be made clear **without leaving the Greek**: vocalize a word, change the order inside the line, put a noun in `( )`, take another Hebrew word that the corpus allows (`grep`, `lemma`: does another lemma have it?).
The `>` line and its פירוק together; a fixed string in every copy, in all five keys, or in none. A strangeness that is the poem's own stays; if a reader needs it, a short footnote (`- **הערת שוליים:** …`; at most 15 in a long hymn).
**The prose:** check every sentence of the introductions (`translation--intro-<KEY>.rtl.md`), headings and footnotes, and **"The Homeric Hymns" under "Key findings" in `<C>/parallels-index.md`**, against the lines: they may not say more than the lines do. Correct them in place. The key findings were written last, and nobody has read them.

## Step 3
Read the changed lines again in their context, for new misreadings. Then `build DM AP HR AF HY`, `verify --strict` (0 problems), `python3 -I ../tools/check_bible_quotes.py <files>` (0).

## Deliver
`<C>/review-last-reading--hymns.md`: per text how many places noted, how many `>` lines changed; the notable ones (at most fifteen, before → after, why); what was left and why; **every changed label**; how many sentences of prose were changed; **a list of the misheard words, bare form → what it was heard as** (they become traps in the verifier). Report in under 350 words.

**Known suspects, from the coordinator** (weigh them; do not obey): `מפרט` (the plectrum: "a specification"), `ניצן`, `רב־התועלת`, `זבחי־מאה שלמים`, `פועל־מרחוק` ("a remote worker"), `נולדה מכבר`, `תמת־המחשבות`, `נוהג־פרות`, `כלבי` (DM 90), `מתייחד` (HR 7), `פסק את הדין`, `דיימונים`.
**Already traps in the verifier:** `כערמה`, `חינם`, `שירותיו`, `הערבים`, `במראה`, `שש`, `ויראה`, `בחייך`, `איתן`, `נשלח`, `בגודלה`, `האם ה…`, `קריסה`, `הדלי`.
