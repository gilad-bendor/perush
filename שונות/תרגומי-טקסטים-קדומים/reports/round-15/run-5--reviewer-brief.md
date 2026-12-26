# Reviewer brief: healing and purity among the Hittites (Round 15 run 5), 2026-12-26

You are an independent reviewer: you did not draft this text. `<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/טקסים-חתיים`, `<S>` = `/tmp/claude-0/s/861325330667/scratchpad`.
Scripts from `<R>`: `python3 -I -B tools/hittite_tools.py …`; absolute paths; a command under a minute. **Never** run git or `build`, start a sub-agent, edit a tool, a `renderings*.md`, a composite, the guidelines, or a file that is not yours. Never ask questions: decide, record, go on.
Read first: `<R>/translation-guidelines.md` §1, §5.2 (the ★ rules, the Hittite blocks), §6.1–§6.4, §6.8, §7.2; `<R>/חוקים-ובריתות/translator-brief--hittite.md` §2; the table of texts in `run-5--translator-brief.md` §2 (only that for now).

## Pass 0: the blind reading, before anything that holds our Hebrew
**Closed until this pass is on disk:** `annotated-*`, `translation--*`, `proposals-*`, `parallels-*`, `table-*`, every `project.md`, `<C>/renderings--healing-and-purity.md`, `<S>/data/*--source.txt`, `<S>/data/*--modern.txt`, `<S>/points/`, `<S>/skel/`, `<S>/lexmap.txt`, `data` without `--blind`, and any search over them. Open only `<S>/data/<KEY>--for-blind.txt` (the clause, TLHdig's lemma proposals, often a list of guesses, and the copies).
Write your own reading of **every** clause to `<S>/data/<KEY>--blind.txt`: `label | a literal rendering (English) | who acts, on whom, who speaks; tense, mood, number; what is doubtful`. Section by section, saved. A clause identical to an earlier one: `= label`.
Then compare with our Hebrew clause by clause: each difference is our mistake, yours, or an open point. Say in the report whether the order was kept.

## Pass 1: fidelity
Every form against the `>` line: every content word there, nothing added outside `( )`; who acts, on whom; voice, tense, mood, person, number; negation; the clitics; brackets by the rule (a surviving stem: no bracket; never inside a word), a gap where the source has none; `?` and `*…*` where we guess; the other copies: a variant that changes the sense. The פירוק's lemma, morphology and Hebrew are right and equal the line's. Then the modern translation (`<S>/data/<KEY>--modern.txt`; TU has none): where our line follows it against the Hittite, or departs from it without a word.

## Pass 2: consistency (a separate reading)
One Hebrew per lemma and per string, in the text, across the run's texts and against the renderings (L1–L3 and later; K0–K5; R1–R5): `lexmap '<lemma regex>'`, `lemma '<regex>'`, `grep '<Hebrew regex>'`; repeated strings letter for letter in every copy; names; rows that no longer match the lines.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First only the `>` lines, without the source: a word heard as another word; "he", "it", "them" without an owner; an imperative that reads as a past; an object or a verb out of place; what sounds comic, bureaucratic or modern; biblical idiom the Hittite lacks.
Then headings, introduction, notes, footnotes, the parallels table: what the lines do not carry, background from memory, reserved words (L0, H3) in our own prose outside a quoted verse, wrong tags ([cognate] only through an Akkadogram, a loanword or a name), a parallel that our own Hebrew made.

Fix what you find in place (exact edits; the line and its פירוק together; a repeated string in every copy of the run's texts, or in none). Where you are not sure, leave the line, add `?` or a short note, and list it. The rulings of the coordinator and of the translator are drafts: argue against them if the tablet does.
**The coordinator's points** stand in `<S>/points/<KEY>--points.txt` (one file for MA): open them only after the blind reading of the whole text is on disk. They are guesses.

## Deliver
- `verify <KEY> --strict` and `python3 -I tools/check_bible_quotes.py <your files>`: 0 problems, but for gates you report.
- `<folder>/review-<KEY>.md`: was pass 0 blind, and for which lines not; the number of `>` lines changed **per pass**; the notable changes (`label: before → after`, why), at most twenty; open points; renderings that need a change; **every changed label**; the words heard as other words (bare form → what it was heard as).
- Report in under 350 words, with **the commonest slips** (they go to the next reviewer).

## The commonest slips so far
From the last Hittite run: the verb at the end for no reason; notes that draw a moral, explain a motive or say more than the lines; bare forms heard as other words; small additions without `( )`; `ואילו` for every -*ma*; "!" on a present; rare words that rest on TLHdig's gloss alone and are not marked; a clitic missing or wrong; brackets inside a word; one lemma in two Hebrew words; a present read as a past; a dative read as the subject; headings larger than their lines.
**R1 (MA1–MA3; 31 of 592 lines: fidelity 7, consistency 10, the Hebrew 14):** an iterative stem missed in the line or the פירוק; "and now" / "and behold" after an open "as / what / who –"; *=za* as a bare `לה` (`לעצמה`); in the פירוק: the case of the subject, singular / plural, clitics that are not there; a variant noted under the wrong line; notes that explain a motive; a bracket on a surviving stem, or none on a restored pronoun.
**R2 (PN, BI, AI1, AI2; 17 of 599 lines: fidelity 5, consistency 4, the Hebrew 8):** an object placed so that it reads as a second recipient or as one with its neighbour; `מעליו` heard as "off him"; "one … one …" without `(אחר)`; bare `כן` for `כַּן`; a subject in `( )` that contradicts the speech around it; notes and introductions that supply a time, a place or a motive; a title or foreign word explained only in the notes, not in a footnote; in the פירוק a wrong gloss of a Sumerogram.
**R3 (TU, PK, AL; 50 of 682 lines: fidelity 21, consistency 6, the Hebrew 23):** a clitic dropped, or "all / too" added; *-anza* ("by, from") taken as a subject; `כך כך`; objects before their nouns for no reason; masculine words left after a noun was replaced; bare forms heard as others (`והחזיר` the pig / gave back, `אחוז`, `יחיה`, `הרחק`, `או שלה`); introductions that give an act to the wrong person.
**R4 (ZR, AB, TA, UR; 35 of 409 lines: fidelity 19, consistency 1, the Hebrew 15):** a surviving word or clitic with no Hebrew (NAG, "all", -*a*); a guess without an asterisk; an added noun in `[ ]` instead of `( )`; `שוב` for "after", `ועוד` for "no more"; the object after the place (`מכה בשער … יתד`); footnotes and introductions that explain more than the lines say.
