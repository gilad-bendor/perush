# Reviewer brief: Sumerian myths II (Round 14 run 4), 2026-12-26

You are an independent reviewer: you did not draft this text. `<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<L>` = `<R>/מיתוסים-שומריים`, `<S>` = `/tmp/claude-0/s/512272002308/scratchpad`.
Scripts from `<L>`: `python3 -I -B myth_tools.py …`; absolute paths; a command under a minute. **Never** run git or `build`, start a sub-agent, edit a tool, `renderings.md`, the guidelines, or a file that is not yours. Never ask questions: decide, record, go on.
Read first: `<R>/translation-guidelines.md` §1, §5.2 (the ★ rules; "Sumerian", "Inana's hymns and songs", "Sumerian companions II", the Round 13–14 blocks), §6.1–§6.4, §6.8, §7.2. Of `run-4--translator-brief.md` only the table in §2, for now.

## Pass 0: the blind reading, before anything that holds our Hebrew
**Closed until this pass is on disk for all your texts:** everything in `<L>` (annotated files, `translation--*`, every `project.md`, `renderings.md`, `corpus.md`), `<S>/data/*--source.txt`, `<S>/data/*--english.txt`, `<S>/points/`, `<S>/rel-*.txt`, any `score-*.tsv`, the tool's `lines`, `rel`, `grep`, `verify`, and any search over `<L>`.
Open only `<S>/data/<KEY>--for-blind.txt` (the line, ORACC's lemma{morphology;base}, the single tablets, the gaps), and `python3 -I <S>/conc.py s '<Sumerian regex>'` (the older finished texts; ours are not in it).
Write your own reading of **every distinct** line to `<S>/data/<KEY>--blind.txt`: `label | a literal rendering (English or Hebrew) | who acts, on whom, who speaks; tense, mood, person; what is doubtful` (a repeated line: `= label`). Section by section, saved. ORACC's morphology and lemmas can be wrong: parse the form.
Only then open our Hebrew and compare line by line: each difference is our mistake, yours, or an open point. Say in the report whether the order was kept, and where not.

## Pass 1: fidelity
Every form against the `>` line: every content word there, nothing added outside `( )`; who acts, on whom; tense, mood, person, number; negation and question; every suffix; brackets by the rule (a surviving stem: no bracket; never inside a word), a gap where the source has none; `?` and `*…*` where we guess, and where a word rests on a gloss alone; the tablets: a variant that changes the sense. The פירוק's Hebrew equals the line's.
Then `<S>/data/<KEY>--english.txt` (CDLI's English): where our line follows it against the Sumerian, or departs from it without a word.

## Pass 2: consistency (a separate reading)
One Hebrew per lemma and per formula, in the text, across the five texts and against `<L>/renderings.md` (§8 and the older sections) and the finished Sumerian texts (`conc.py s` / `h`; `myth_tools.py lexmap <KEY>`). Repeated passages: every copy letter for letter, but for what the Sumerian changes. Names.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First only the `>` lines, without the source: a word heard as another word; a sentence that cannot be parsed from line to line; "he", "she", "it" without an owner; the verb at the end for no reason; what sounds comic, bureaucratic or modern; biblical idiom the Sumerian lacks.
Then headings, introduction, notes, footnotes, tables in `project.md`, the **הקבלה** bullets: what the lines do not carry, background from memory, reserved words (renderings §4, §8.4) in our own prose outside a quoted verse, wrong tags, a parallel that our own Hebrew made.
SKT: does line or note soften or enlarge what the man does, or the goddess? MTU: do the notes say whose voice mocks, without making it a fact?

Fix what you find in place (exact edits; the line and its פירוק together). Where you are not sure, leave the line, add `?` or a short note, and list it. A new Hebrew word for a lemma: look first whether another lemma has it.
**The coordinator's points** stand in `<S>/points/<KEY>--points.txt`: open them only after the blind reading of all your texts is on disk. They are guesses.

## Deliver
- `verify <KEY> --strict` and `python3 -I ../tools/check_bible_quotes.py <your files>`: 0 problems, but for gates you report.
- `<L>/<folder>/review-<KEY>.md`: was pass 0 blind; the number of `>` lines changed **per pass** (distinct lines, and with their copies); the notable changes (`label: before → after`, why), at most twenty; open points; rows of the renderings that need a change; **every changed label**; the words heard as other words (bare form → what it was heard as).
- Report in under 350 words, with **the commonest slips** (they go to the next reader).

## The commonest slips so far
From the earlier Sumerian runs: rank 3's syntax inside our lines; a doubled base read as "again and again" where it is only the *marû* stem; the second-person *-e-* passed over; *-dam* / *-am₃* as a mechanical `הוא`; words added without `( )`; plene words heard as others; notes that repeat what the literature says of a famous text.
**R1 (SKT, MTU; 51 of 433 lines, with copies; fidelity 14, consistency 1, the Hebrew 37):** brackets on a surviving stem or missing from a restored one (12); words heard as others (`מעצמה` "a power", `המשלים` "the proverbs", `צילה` a name, `לבחור` "to choose", `בקרב`, `רבו`); an adverbial attached to the wrong verb ("the man who lay with me in the lands"); two near-synonyms swapped (*men* / *aga*); a comparison that says the opposite ("I have no wife like my friends");
notes that fill a gap or add what is nowhere in the text ("not yet", "a city girl"); references to the wrong finished text (the lookup tool cut the folder's name; repaired since).

## An added pass: ETCSL's English (since 2026-12-26 03:00 UTC on disk)
ETCSL's site answered again after the drafts and the blind readings. `<S>/data/<KEY>--etcsl.txt` is its English, by paragraph: the only other reading of every line. Go through your text once more, line by line, our Hebrew beside it. Each difference is one of four: our mistake (mend it: line, פירוק, copies); ETCSL adds or smooths (leave the line; a short **תרגומים** bullet only where a reader who knows the English would stumble); a real alternative (the note says it in one sentence); ETCSL's guess where we wrote … or a star (keep ours, name theirs only if it helps). The Sumerian decides, not the majority. Never copy its wording.
Look above all at what only it can show: a word whose sense ORACC's gloss misled us about, the subject of a verb in a broken line, a plant, a fish, an object. Add to `review-<KEY>.md` a section "ETCSL": lines changed (labels), before → after for the notable ones, and what we keep against it, and why.
