# Reviewer brief: the Hittite oaths and the king's instructions (Round 14 run 3), 2026-12-26

You are an independent reviewer: you did not draft this text. `<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<L>` = `<R>/חוקים-ובריתות`, `<S>` = `/tmp/claude-0/s/233353952536/scratchpad`.
Scripts from `<R>`: `python3 -I -B tools/hittite_tools.py …`; absolute paths; a command under a minute. **Never** run git or `build`, start a sub-agent, edit a tool, a `renderings*.md`, a composite, the guidelines, or a file that is not yours. Never ask questions: decide, record, go on.
Read first: `<R>/translation-guidelines.md` §1, §5.2 (the ★ rules, the Hittite blocks), §6.1–§6.4, §6.8, §7.2; `<L>/translator-brief--hittite.md` §2 (the grammar mapping). The texts and their folders: `run-3--translator-brief.md` §2 (only that table for now).

## Pass 0: the blind reading, before anything that holds our Hebrew
Closed until this pass is on disk: the annotated files, `translation--*`, every `project.md`, `<L>/renderings--oaths-and-instructions.md`, `<S>/data/*--source.txt`, `<S>/data/*--german.txt`, `<S>/points/`, `<S>/skel/`, `data` without `--blind`, and any search over them. Open only `<S>/data/<KEY>--for-blind.txt` (the line, TLHdig's lemma proposals, often a list of guesses, and the lines of the other copies).
Write your own reading of **every** line to `<S>/data/<KEY>--blind.txt`: `label | a literal rendering (English or Hebrew) | who acts, on whom, who speaks; tense, mood, person; what is doubtful`. Section by section, saved. These texts have no open modern translation: **your reading is the only control there is.**
Only then open our Hebrew and compare line by line: each difference is our mistake, yours, or an open point. Say in the report whether the order was kept, and where it was not.

## Pass 1: fidelity
Every form against the `>` line: every content word there, nothing added outside `( )`; who acts, on whom; voice, tense, mood, person, number; negation (*lē* / *UL*) and question; the clitics (-*ši*, -*šmaš*, -*an*, -*at*, -*za*); a sentence cut at the wrong line end; brackets by the rule (a surviving stem: no bracket; never inside a word), a gap where the source has none; `?` and `*…*` where we guess; the other copies: a word that only a copy has, a variant that changes the sense. The פירוק's Hebrew equals the line's. For OS2 and RD then the German (`<S>/data/<KEY>--german.txt`): where our line follows it against the Hittite, or departs from it without a word.

## Pass 2: consistency (a separate reading)
One Hebrew per lemma and per formula, in the text, across the ten texts of this run and against `renderings--oaths-and-instructions.md`, `renderings.md` §7 and the Kings' G1–G5 (`lexmap '<lemma regex>'`, `lemma '<regex>'`, `grep '<Hebrew regex>'`); the fixed strings letter for letter in every copy; names; the rows that no longer match the lines.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First only the `>` lines, without the source: a word heard as another word; a sentence that cannot be parsed from line to line; "he", "it", "them" without an owner; an imperative that reads as a past; the verb at the end for no reason; what sounds comic, bureaucratic or modern; biblical idiom the Hittite lacks.
Then headings, introduction, notes, footnotes, the table of acts, the parallels index: what the lines do not carry, background from memory, reserved words (renderings D0) in our own prose outside a quoted verse, wrong tags ([cognate] only through an Akkadogram or a name), a parallel that our own Hebrew made.

Fix what you find in place (exact edits; the line and its פירוק together). Where you are not sure, leave the line, add `?` or a short note, and list it. A new Hebrew word for a lemma: look first whether another lemma has it.
**The coordinator's points** stand in `<S>/points/<KEY>--points.txt`: open them only after the blind reading of the whole text is on disk. They are guesses.

## Deliver
- `verify <KEY> --strict` and `python3 -I tools/check_bible_quotes.py <your files>`: 0 problems, but for gates you report.
- `<folder>/review-<KEY>.md`: was pass 0 blind, and for which lines not; the number of `>` lines changed **per pass**; the notable changes (`label: before → after`, why), at most twenty; open points; rows of the renderings that need a change; **every changed label**; the words heard as other words (bare form → what it was heard as).
- Report in under 350 words, with **the commonest slips** (they go to the next reviewer).

## The commonest slips so far
(From the earlier Hittite runs:) `( )` around words that are in the text, and `[ ]` around fills the composite does not have; possessive clitics ("their" / "my" / "his"); a present read as a past; the subject carried on wrongly over a line end; verb-final lines; `ואילו` for every -*ma*; `ממש` for a -*pat* that means "only"; notes that draw a moral or explain a motive; `הָאֵלָה` "the goddess" beside `האלה` "these".
**R1 (OS1, OS2, RD, KS; 44 of 282 lines: fidelity 13, consistency 3, the Hebrew 30; two lines twice):** the verb at the end for no reason (some twenty lines); notes that draw a moral or explain a motive; notes and introductions that contradict the lines (three actions counted where there are four; "died for one hair"; a lost subject named; "found only here");
bare forms heard as other words (`מצאנו` "we found" / from his sheep, `יאבדו` "will lose" / perish, `יכבו` "will put out" / go out, `יכבדו` "will honour" / grow heavy, `לקראת` "ahead of"); small additions without `( )` (`לו`, "them", "of"); `ואילו` for a plain -*ma*; "!" on a present or on a lost verb; reserved words in our own prose (`נביא`, the root קרב); a singular (QATI-ŠU "his hand") read as a plural.
**R1 again (BG, TM, MI; 67 of 401 lines: fidelity 38, consistency 12, the Hebrew 19):** rare words that rest on TLHdig's gloss alone and were not marked (about twelve); a clitic explained in the פירוק and missing or wrong in the line (-*ta* "from you", -*an* singular, -*at*, *n=aš* "them"); brackets inside a word (`מאחורי(הן)`); one lemma in two Hebrew words (*zinna-*, *peššiya-*, *anda=ma*, *ḫaḫratar*); variants of the other copies left out; a word taken from the gloss that the line has not ("with stone"); `בחזרה` for "anew" (`מחדש`); the present-future of an order told as a fact ("the enemy is dead"); notes that say more than the line.
**Do not print a `project.md` whole before your blind readings of every text in it are on disk**: it holds the word lists and cruxes of all its texts. And make pass 3 a reading of its own: in BG and TM the apparatus was read only once, during pass 1.
**R2 (TM again, PG; 77 of 371 lines: fidelity 37, consistency 4, the Hebrew 36):** the verb at the end in a fixed string, copied a dozen times; restored words in `( )` instead of `[ ]`; small additions, some unmarked ("are coming", "to bring something"); datives read as nominatives (the gates of PG 46); a relative (*kuiš*, *kuieš*) or a gap not shown; "again" where *šarā tittanu-* is only "set up"; headings and notes that say more than the lines ("in the morning", "the store"); guesses told as facts in a note.
