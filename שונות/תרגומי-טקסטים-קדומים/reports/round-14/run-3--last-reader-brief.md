# The last reader of the Hebrew: Round 14 run 3 (the Hittite oaths and the king's instructions), 2026-12-26

You read ten Hittite texts as a Hebrew reader meets them, without the source: two oaths sworn by an army, two addresses of a king to his servants, instructions to a governor of the border, a mayor, an army and a bodyguard, two oaths of lords and eunuchs. Each was reviewed against the Hittite (TM twice); nobody has yet read them as Hebrew from end to end. **Two readers, one after the other:** the first has OS1, OS2, RD, KS, BG; the second TM, MI, PG, OL, OC, and the misheard words of the first. A fixed string that also stands in the other reader's texts is changed in every copy, or in none.
`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<L>` = `<R>/חוקים-ובריתות`, `<S>` = `/tmp/claude-0/s/233353952536/scratchpad`. Scripts from `<R>`: `python3 -I -B tools/hittite_tools.py …`; absolute paths; no command over a minute. **Never** git, sub-agents, questions, tools, `renderings*.md`, composites, the guidelines.

## Step 1: the Hebrew alone
First only: `<R>/translation-guidelines.md` §1, §6.2, §6.8 (the signs). Then, one after another, `translation-<KEY>.rtl.md` (introduction, headings, lines, footnotes) in the order of your share, and **write to `<S>/data/<KEY>--ear.txt` every place where you stumble**, before opening anything else:
- a word that reads as another word (a noun as a verb, a command as a past, "to me" / "my god"), whatever the context later says; also where `ב`, `ל`, `מ`, `כ`, `ה`, `ש` is glued to a word;
- a sentence you cannot parse at the first reading, over the line ends too, or whose "he", "it", "them", "you" you cannot assign;
- a phrase that means something else today, sounds comic, bureaucratic, slangy; translated grammar rather than Hebrew;
- a biblical phrase that announces itself; a jump of register;
- a scene that does not hold together: who does what to whom, and why the next line follows;
- in introductions, headings, footnotes: anything unclear, repeated, or larger than the text it stands on; a word that needs a footnote and has none, or has it only at a later place.
A fixed string that returns: note it once. Step 1 for a whole text before step 2 for it.

## Step 2: decide each place against the source
Read `run-3--translator-brief.md` §3, `<L>/renderings--oaths-and-instructions.md`, and `run-3--reviewer-brief.md` "The commonest slips so far". For each note open the entry in `annotated-<KEY>.rtl.md` (line, פירוק, notes) and `<S>/data/<KEY>--for-blind.txt`. Fix what can be made clear **without leaving the source**: vocalize a word, change the order, put a noun in `( )`, take another Hebrew word that the corpus allows (`grep '<regex>'`, `lemma '<regex>'`, `lexmap '<regex>'`: does another lemma have it?).
The `>` line and its פירוק together; a fixed string in every copy, in all ten texts, or in none. A strangeness that is the text's own stays; if a reader needs it, a short footnote (`- **הערת שוליים:** …`, at the first occurrence).
Introductions: `translation--intro-<KEY>.rtl.md`; the project's head: `translation--intro.rtl.md`. Check every sentence of them, of the headings and of the **Key findings** in `project.md` against the lines: they may not say more than the lines do.

## Step 3
Read the changed lines again in their context, for new misreadings. Then `build <KEYs>` (it is yours this time; the lines after "Repeated lines …" concern older texts, not you), `verify <KEYs> --strict` (0 problems), `python3 -I tools/check_bible_quotes.py <files>` (0).

## Deliver
`<folder>/review-last-reading.md` for each project: per text how many places noted, how many `>` lines changed; the notable ones (at most twelve, before → after, why); what was left and why; every changed label; **a list of the misheard words, bare form → what it was heard as** (they become traps in the verifier). Report in under 400 words.

**Already traps in the verifier** (they need not be reported again): `עגלה`, `מצפה`, `פלך`, `לתת`, `חלב`, `מלח`, `מסכן`, `גלב`, `מצאנו`, `יאבדו`, `יכבו`, `יכבדו`, `חרט`, `הכרוז`, `נכרך`, `נאסף`, `הצידה`, `אחי`, `אדוני`, `פשפש` (now `השער הקטן`), `שכר`, `קרח`, `לקוח`, `שומים`, `שומה`, `מקדם`, `ערמה`, `במקומם`, `אסורים`.
**The apparatus may give a reader too little:** RD, TM, MI, PG, OL and OC have few footnotes or none. Where a line cannot be understood without knowing a thing (what `איקו` is, why the guard's going out is told up the chain, what "the oath seizes" means), one short footnote at the first place; not more than six or eight in a long text.
**What the first reader found (OS1–BG, 90 of 529 lines):** "and whoever" after an open "as this wax melts –"; the verb at the end of a long list; "goes no further from it" for "does not come out of it"; `יעשו אותו מחדש` of a missing priest; `השליך` of a bolt ("threw away"; now `הטיל`); participles as in tablets (`קרח לקוח יהיה` → `קֶרַח יילקח`); `במקום` + noun ("instead of"); `בר` alone (→ `שדה הַבָּר`); `בחזרה` for "again"; a soul or a thing with no owner. Introductions and findings: "each of them" where one has none; "his one argument" where there are two.
Does a reader of TM, PG, OL, OC learn who `שִׁמְשִׁי` is? (MI's introduction and a footnote at BG 1.1 say it.)

