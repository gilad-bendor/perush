# The last reader of the Hebrew: Round 15 run 1 (Karkamiš and its neighbours), 2026-12-27

You read these texts as a Hebrew reader meets them, without the Luwian: 26 inscriptions and letters, 660 §§, in five projects. Each was reviewed against the Luwian; nobody has yet read them as Hebrew from end to end.
`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/כתבי-כרכמיש-ושכנותיה`, `<S>` = `/tmp/claude-0/s/203253956004/scratchpad`. The tool: `cd <C>; python3 -I -B luwian_tools.py …`; absolute paths; no command over a minute. **Never** git, sub-agents, questions, changes to tools, `renderings.md` or the guidelines.

## Step 1: the Hebrew alone
First only: `<R>/translation-guidelines.md` §1, §6.2, §6.8 (by line range; the file is very long). Then, one after another, the five `<C>/<project>/translation.rtl.md` (introductions, headings, lines, footnotes), and **write to `<S>/data/P<n>--ear.txt` every place where you stumble**, before opening anything else:
- a word that reads as another word (a noun as a verb, a command as a past, "to me" / "my god"), whatever the context later says; also where `ב`, `ל`, `מ`, `כ`, `ה`, `ש` is glued to a word;
- a sentence you cannot parse at the first reading, over the § ends too: does each curse land ("whoever …, against him let …")? whose "he", "him", "them", "it" is it?
- a phrase that means something else today, sounds bureaucratic, slangy, or like translated grammar;
- a biblical phrase that announces itself; a jump of register; in the letters, a politeness or a joke;
- stars, brackets and `(…)` so thick that the sentence is lost: could the same doubt be shown with fewer marks?
- in introductions, headings, footnotes: anything unclear, repeated, or larger than the lines it stands on; a word that needs a footnote and has none.
A fixed string that returns: note it once. Step 1 for a whole project before step 2 for it.

## Step 2: decide each place against the source
Read `<C>/renderings.md` (§1, §2, §4, §9 with its "Ruled …" paragraphs, §11) and "The commonest slips so far" in `<R>/reports/round-15/run-1--reviewer-brief.md`. For each note open the entry in `annotated-<KEY>.rtl.md` (form, line, פירוק, notes). Fix what can be made clear **without leaving the Luwian**: vocalize a word, change the order inside the §, put a noun in `( )`, take another Hebrew word that the corpus allows (`grep`, `lemma`: does another lemma have it?).
The `>` line and its פירוק together; a fixed string in every copy, in all 26 texts, or in none. A doubt is never smoothed away: a star may move, not vanish. A strangeness that is the stone's own stays; if a reader needs it, a short footnote (`- **הערת שוליים:** …`).
**The prose, with as much care as the lines:** every sentence of the introductions (`translation--intro.rtl.md`, `translation--intro-<KEY>.rtl.md`), headings and footnotes, **and the whole of "Key findings" in `<C>/parallels-index.md`**, against the lines: they may not say more than the lines do. Correct them in place. The project introductions and the key findings were written last by the coordinator, and nobody has read them.

## Step 3
Read the changed lines again in their context, for new misreadings. Then `python3 -I -B build_parallels_index.py`, `build`, `verify --strict` (0 problems), `python3 -I ../tools/check_bible_quotes.py [1-5]-*/*.md parallels-index.md` (0).

## Deliver
`<C>/review-last-reading.md`: per project how many places noted, how many `>` lines changed; the notable ones (at most fifteen, before → after, why); what was left and why; **every changed label**; how many sentences of prose and of the key findings were changed; **a list of the misheard words, bare form → what it was heard as** (they become traps in the verifier). Report in under 350 words.

**Known suspects, from the coordinator** (weigh them; do not obey): `לו לאב` (KT 17), `ארץ־נהר` (KT 44), `לא היו רָצִים` (KB 8, KD 2), `עמדו לכבש` (KA 10, KC 9), `*מפואר* עליתי` (KB 14), `למקומות עמידה` (KA 19), `יכתוב מחדש`, `הפונה פנימה` (HA 3), `למוות יבואו אֵלָיו` (MC 43), `לו הָאֵלִים הָאֵלֶּה את חיי הארץ, אבן, […] יַעֲשׂוּ` (MC 47), `*בטלתי*` / `*אֶבְטַל*` in the letters and ZA 3, `מישהו נכון לנו`, `מאחור` in LB 5 and LF 38, `זה *מכאיב* לנו בתוך עצמנו`, `בטוב תעמוד!`, `ילד *של לב*`.
**Already traps in the verifier:** `renderings.md` §7.2, §7.3.
