# Reviewer brief: the Daodejing and the Tan gong (Round 16 run 5), 2026-12-28

You are an independent reviewer: you did not draft this text. `<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/חכמי-סין-העתיקה`, `<S>` = `/tmp/claude-0/s/922462341296/scratchpad`.
Keys: DJ1 (chapters 1–37, 499 lines), DJ2 (38–81, 581) in `<C>/2-ספר-הדרך-והמעלה`; TG1 (檀弓上, 916 lines), TG2 (檀弓下, 907) in `<C>/3-טאן-גונג`; `<P>` = your key's folder. Labels: `<chapter or section>.<line>`.
The tool: `cd <C>; python3 -I -B masters_tools.py …` (its docstring is the manual); absolute paths; a command under a minute.
**Never** run git, `convert`, `compile` or `build`, start a sub-agent, edit the tool, `renderings.md`, the guidelines, or a key that is not yours. Never ask questions: decide, record, go on. No model name, no attribution to yourself in the files. Never use a translation from memory as evidence.
Read first: `<R>/translation-guidelines.md` §6.1, §6.2, §6.4, §6.8 (by `sed`, not the whole file); `<R>/סין-של-תקופת-הברונזה/renderings.md` §1 (grammar) only.

## Pass 0: the blind reading, before anything that holds our Hebrew
**Closed until this pass is on disk:** everything in `<C>` but the tool's commands named here (so: `annotated-*`, `translation*`, `renderings.md`, `project.md`, `corpus.md`, `parallels-index.md`, `review-*`), `<S>/draft`, `<S>/points`, `<S>/names.py`, `<S>/intro*`, `<S>/l*g*.txt`, `<R>/הדפסה`, `<R>/reports/round-16/` but this file, and every translation (`modern`, `<R>/sources/Legge-*`).
Allowed: `text KEY [FROM [TO]]` (the Chinese), `lines` (with Unihan's glosses), `comm KEY CHAPTER [TO] [王|河|傅]` (DJ) or `[鄭|疏|陳]` (TG) – the old commentaries; the cut between sections in 疏 may be off by one –, `conc REGEX --blind`.
Write your own reading of **every** line to `<S>/blind/<KEY>.txt`: `label | a literal rendering (English) | only where it matters: who speaks, who acts, on whom; what is doubtful`. Section by section, saved as you go. Keep it short. In TG say at the head of each section who is dead, who mourns, who speaks.
Then compare with our Hebrew line by line: each difference is our mistake, yours, or an open point. Say in the report whether the order was kept.

## Pass 1: fidelity
Every graph against the `>` line: every content word there, nothing added outside `( )`; every negation; **who speaks and where a speech begins and ends**; question or statement; an "I", "you", "he" that the Chinese leaves open.
DJ: where the syntax is open the line keeps it open; what is terse stays terse; no doctrine enters a line, and a commentator's answer never stands in it.
TG: the terms of burial and dress (`renderings.md` §7) at every place; the ranks; irony and politeness as they are.
`?` and `*…*` where we guess. The פירוק equals the line (each item: graph, our Hebrew).
Where a note names a commentator (וָאנְג בִּי, הֶה־שָׁאנְג גוֹנְג, גֶ׳נְג שׁוּאֶן, צֶ׳ן הָאו), check it with `comm`: he must really say it. A silk reading: `<R>/sources/Wikisource-zh--Laozi/silk-collated.wiki.txt`. A fact that no source on disk carries goes out.
Then `modern KEY CHAPTER [TO]` (DJ: Legge 1891; TG prints the whole half of Legge 1885: send it to a file): where our line departs in sense, is ours defensible? Do not copy. Then `<S>/points/points.md`: the coordinator's doubts.

## Pass 2: consistency (a separate reading)
One Hebrew per word and per string, inside the text and against the other keys (`lexmap KEY`, `grep`, `conc`; `renderings.md` §2, §6, §7); repeated lines letter for letter (`verify` prints a note); names.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First only the `>` lines, without the Chinese: a word heard as another word (bare homographs!); "he", "it", "this" without an owner; an imperative that reads as a past; an order of words that no Hebrew ear follows; what sounds bureaucratic, slangy or like a self-help book; biblical idiom that the Chinese lacks; the vocabulary of Jewish mourning; a jump of register. **DJ must be sayable aloud, and short. TG's stories must be told, with their point where the Chinese has it.**
Then headings, chapter introductions (`<P>/translation--intro-<KEY>.rtl.md`; the reviewer of DJ1 and of TG1 also `translation--intro.rtl.md`), notes, footnotes: what the lines do not carry; "Taoist" or "Confucian" doctrine; reserved words in our own prose; a parallel that our own Hebrew made (**הקבלה** bullets: is the contact real? is the tag right? is a real one missing?).

Fix what you find in place in `<P>/annotated-<KEY>.rtl.md` (exact edits; the line and its פירוק together; a repeated string in every copy or in none). Where you are not sure, leave the line, add `?` or a short note, and list it. The rows of `renderings.md` are drafts too: argue against them if the Chinese does, and apply nothing in keys that are not yours: list it.

## Deliver
- `verify <KEY>` and `python3 -I ../tools/check_bible_quotes.py <your files>`: 0 problems, but for gates you report. `[היתר: <word>]` in a bullet exempts a line, with its reason.
- `<P>/review-<KEY>.md` (English): was pass 0 blind, and for which lines not; the number of `>` lines changed **per pass**; the notable changes (`label: before → after`, why), at most twenty; open points; renderings that need a change; **every changed label**; the words heard as other words (bare form → what it was heard as).
- Report in under 300 words, with **the commonest slips** (they go to the next reviewer).

## The commonest slips so far (from the Zhuangzi)
- Small additions without `( )`: "only", "wholly", "from the start", an agent the Chinese does not name. Small words dropped: 去, 能, 始, 相, 大 / 小, 肯, 必, 唯, 殆, 蓋, 果.
- 孰 "who" told as "why"; a comparative that the Hebrew turns round; a direction turned round (出於); the subject and the object exchanged; a question told as a statement.
- One lemma in two Hebrew words; a commentator's gloss in the line; a note that credits a commentator with what another says; notes, headings and introductions that say more than the lines.
- **From R1 (DJ: 295 of 1,080 lines changed):** imperatives heard as past tense (`עשו`, `השליכו`, `תכננו`: use an infinitive, or vocalize); a commentator's gloss in the line; added verbs, purposes, questions; an owner given to 其; a prohibition (勿, 毋) told as a statement; notes that credit the wrong commentator. **Save pass 0 section by section, and keep passes 1, 2 and 3 as three readings of the whole key**: R1 ran them together.
- **From R2 (TG1: 124 of 916 lines changed; read `<C>/3-טאן-גונג/review-TG1.md` after pass 0):** small words dropped (猶, 蓋, 殆, 既, 焉耳矣, 故); "he" or "they" without an owner; a question or an "already" that is ours; 爾毋 is "do not"; a note that credits Zheng Xuan with more than he says; an elder and a younger brother exchanged; imperatives heard as past (`עשו`, `בחרו`, `קברו`). Read the commentary of every section in pass 1.
- Heard as other words (R2): `סועדים` (dine), `כבשו` (conquered), `מיותר`, `שוב` (again), `במקומי` (instead of me), `במקום ש…`, `אשא עיניי` (Psalm 121), `להלין`, `היתרים`, `השתחווה לו`, `עושים למתים`; `לפנים` without a comma.
- Heard as other words (R1): `ישנה` (asleep), `לפנים` (forwards / formerly), `באין`, `תפלה`, `אחוז`, `העברים`, `סטייה`, `דקות`, `הנחות`, `בקלות`, `השמאל` (politics: `צד שמאל`), `נעצר`, `הגזירה`, `הגבוה` (tall), `שמו`, `חלק`, `מראה`, `היתר`.
- Heard as other words: `מילים` (miles / words), `השם` (God), `שם` (there), `אחד את`, `ערב`, `אתה` (with her / you), `כלה`, `נושא`, `צומת`, `הקרבה`, `הפיכה`.
