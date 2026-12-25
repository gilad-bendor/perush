# Reviewer brief: the Ācārāṅga, Book I (Round 13 run 6, 2026-12-25)

You are an independent reviewer: you did not draft this text. Read `translator-brief.md` whole (paths, tool, rules: its rules bind you), but skip its §5 until pass 0 is done; then `translation-guidelines.md` §5.2 ("The Rigveda, Book 6", "The Zhouyi and the Western Zhou bronzes", "The writings of the Hittite kings", "The Dhammapada"), §6.4, §6.8.
`<T>` = `python3 -I -B כתבי-הפראקריט/prakrit_tools.py`, `<P>` = `כתבי-הפראקריט/1-אצאראנגה-ספר-א`. You edit the annotated files of your lectures, and write `<P>/review--<name>.md`. Never run git or `build`; never edit the tool, `renderings.md`, `project.md`, the intro, or a lecture that is not yours (others are at work there). No sub-agent, no background job, no questions.

## Pass 0: the blind reading (before you open an annotated file, `renderings.md`, `notes--*.md`, `<T> english` or `<T> german`)
From `<T> lines 1.2 --blind` and `<T> word …` (and `vedic_tools.py mw …` for a Sanskrit word) write your own reading of **every entry** to the file the coordinator names: `label | a literal rendering, English or Hebrew | case, number, tense, mood; who acts; where a sentence starts, ends or breaks off | what is doubtful`. A repeated entry: `= 1.2.2c`, after you have checked that every word is the same. Save it lesson by lesson. The glossary gives the editor's opinion, C and Ṭ that of commentators a thousand years younger: parse for yourself.
Then open the points file the coordinator names, and only then `renderings.md` and our Hebrew, and compare entry by entry: each difference is our mistake, yours, or an open point. **Say in the report whether the order was kept, and for which entries.**

## Pass 1: fidelity
Every word of the Prakrit against the `>` line: every content word there, and the small ones (`eva`, `pi`, `ca`, `hu`, `khalu`, `puḍho`, `ege`, `egayā`, `iha`); nothing added outside `( )`; case, number, tense, mood; who does what to whom; the order of the images; the **פירוק**'s form, lemma, Sanskrit and Hebrew. Is a break in the text bridged, a sentence joined that the Prakrit does not join, a crux without `?` or `*…*`? Now also Jacobi and Schubring 1926: where our line has their syntax, their added word or the late commentary's doctrine rather than the words, correct it, or say in the bullet that it follows them.

## Pass 2: consistency (a separate reading)
`<T> lexmap`: a lemma with two Hebrew words, a Hebrew word for two lemmas: align, unless the split is by sense and recorded in `renderings.md`. `<T> refrains`; the lists, the litany and every repeated entry letter for letter, in the other lectures too (`<T> conc`; report, do not edit there). `renderings.md` against the lines: list the rows that no longer match.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First the `>` lines alone (`grep '^>'`), aloud, without the Prakrit: a word heard as another word (vocalize it, or take another); a phrase nobody can parse at one hearing; a pronoun whose noun is lost; a word that sounds comic, bureaucratic or like slang; a preaching tone or a biblical idiom that the Prakrit lacks. The text is abrupt: keep the breaks, but each single entry must be Hebrew. Where a line is right and clumsy, find the plain sentence that keeps every word.
Then headings, notes, footnotes: a claim the line does not carry, later Jain doctrine or a "fact" without its source on disk, a commentator's opinion told as the text's, judgement or praise, a reserved word outside a quotation; a parallel that our Hebrew made, or with the wrong tag; every quotation, of the Bible (by script) and of Schubring, Jacobi, the Dhammapada (against the file on disk).

Fix what you find in place, the `>` line and its bullets together. Where you are not sure, leave the line, add a note if the reader needs it, and list it. A repeated line is changed in all its copies in your lectures, or not at all.

## Deliver
- `review--<name>.md` (English): whether pass 0 was blind and for which entries; the number of `>` lines changed **per pass** and in all; the notable changes (`label: before → after`, why), at most twenty; the rows of `renderings.md` to change; open points; a list of every changed `>` label.
- `<T> verify <your keys>`: 0; `<T> refrains`: no deviant copy; `python3 -I tools/check_bible_quotes.py <your files>`: 0.
- Report in under 300 words, with **the list of the commonest slips** you found (the next reviewer gets it), and every word whose change must be carried into other lectures.

## The commonest slips so far
Those of the translator brief §6, and:
- (R1, A1 + A2; 49 of 511 lines changed: fidelity 18, the Hebrew 31) 1. Small words lost, in every copy: *vā*, *te*, *se*, *ca*, *ya*. 2. An absolutive made a finite verb, which bridges a break in the text. 3. Plene Hebrew misheard: `שסבלו` "who suffered", `הסבלות` "forced labour", `כבר־דעת` "already", `מגנים` "protect", `שחרות` "youth", `נכונות` "readiness".
  4. `די ל… ב…` says the opposite of *alaṃ* "enough of". 5. Images, customs and uses of things in the notes without a source; a Bible parallel that only our Hebrew made.
- (R2, A3 + A4; 60 of 232 lines changed: fidelity 22, consistency 3, the Hebrew 35) 1. An adjective made a noun creates God: `רואה את העליון`. 2. Subject and object mistaken: *dukkhaṃ* 4.2.6d, *jaṃ* 3.3.4b, a relative *je* read as "these are" (4.4.4a), a singular absolutive before a plural subject. 3. Today's idioms: `מרוכז בעצמו`, `עסקים`, `מתקינים`, `המוטב`, `אחרת` "otherwise".
  4. `לא` + a *nifal* heard as a past (`לא נחתך`: write `אינו`). 5. Cruxes left unmarked; a translator's report about himself in the notes ("in my first reading …").
- (R3, A5 + A6; 64 of 367 lines changed: fidelity 23, consistency 2, the Hebrew 39) 1. Hard words left unmarked (*bhañjaga*, *āyattāe*, *niyāya*, *viggaha*, *vāsaga*). 2. Schubring's explanation put in place of the words (5.4.3d). 3. Small words or the subject lost (*eyaṃ*, *ca … ca*, *ee*). 4. Heard as something else: `בבקשה` "please", `מכולה` "container", `הבולען` "sinkhole", `קדים` "east wind", `החוזים הגדולים` "big contracts", `שלא כשורה`.
  5. Sentences nobody can follow at one hearing (5.3.4g–h, 5.5.3f–g).
