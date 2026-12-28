# Reviewer brief: Greek sacred law and the afterlife (Round 15 run 4), 2026-12-27

You are an independent reviewer: you did not draft this text. `<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/חוק-ומוות-ביוון`, `<S>` = `/tmp/claude-0/s/743045010833/scratchpad`. The keys: GT the gold tablets, CY the law of Cyrene, GO the Law Code of Gortyn. The tool: `cd <C>; python3 -I -B greek_law_tools.py …`; absolute paths; a command under a minute; your scratch files only in `<S>/rev-<KEY>/`.
**Never** run git, start a sub-agent, ask a question, edit a tool, `renderings.md`, `base.tsv`, the guidelines, or a file that is not yours. Decide, record, go on.
Read first: `<R>/translation-guidelines.md` §1, §5.2 (the ★ rules; the Greek, Homeric Hymns and Round 14 blocks), §6.1–§6.4, §6.8.

## Pass 0: the blind reading, before anything that holds our Hebrew
**Closed until this pass is on disk:** everything in `<C>` (also `renderings.md`, `corpus.md`, `project.md`, `parallels-index.md`), `<S>/points/`, `<S>/data/*--modern*`, `<R>/sources/IGCyr/`, `<R>/sources/Tzifopoulos*/`, `<R>/sources/Gortyn*/`, `<R>/reports/round-15/run-4*` but this file, and any search over them. Open only `<S>/data/<KEY>--for-blind.txt`: the Greek (`|` the end of a stone line, `[ ]` restored, `⟨ ⟩` left out by the mason, `{ }` cut in error) and every word with our lemma. The lemmas are ours, not an edition's: doubt them. `cd <R>/הסיודוס; python3 -I -B hesiod_tools.py lsj <lemma>` (LSJ, DGE, Bailly; needs the net) is allowed.
Write your own reading of **every** unit to `<S>/rev-<KEY>/blind.txt`: `label | a literal rendering (English) | only where it matters: who acts, on whom; mood; what is doubtful`. Section by section, saved. Short.
Then compare with our Hebrew (`<C>/<project>/lines.md`) unit by unit: each difference is our mistake, yours, or an open point. Say in the report whether the order was kept.

## Pass 1: fidelity
Every word against the `>` line and its `=` items: every content word there, nothing added outside `( )`; who acts, on whom; voice, tense, mood, number, gender; negation; `αἴ κα` conditions; the classes of persons; sums; brackets (a wholly lost word only) and `?`, `*…*` where we guess. Then rank 3: `<S>/data/GO--modern-buck.txt` (English and notes in a bad OCR), `GO--modern-buecheler.txt` (German, 1885, OCR), `CY--modern.txt` (French, English, Italian), for GT chapter 1 of `<R>/sources/Tzifopoulos-2010--Paradise-Earned/1--edition.txt` (the Cretan tablets only): where our line follows them against the Greek, or departs from them without a word.

## Pass 2: consistency (a separate reading)
One Hebrew per lemma and per formula, in the text, across the three keys and against `<C>/renderings.md` (`lexmap`, `grep`); repeated phrases letter for letter; names.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First only the `>` lines, without the Greek: a word heard as another word; "he", "she", "it" without an owner (a law with four persons in a sentence!); an object or a verb out of place; what sounds bureaucratic or modern; modern legal Hebrew that says more than the Greek; biblical idiom the Greek lacks. Then headings, introduction, notes, footnotes: what the lines do not carry; background from memory; motives and judgements supplied; wrong tags; a parallel that our own Hebrew made.

Fix in place: exact edits in `lines.md` (the `>` line and its `=` items together; the number of items is the number of Greek words), in the introduction and heads. A repeated string in every copy or in none. A plain Hebrew word that a gate forbids by mistake: say so in the report, and use the escape `[היתר: <word>]` in the **הערות** bullet. Where you are not sure, leave the line, add `?` or a short note, and list it. The rulings of the drafter are drafts: argue against them if the Greek does.
**The coordinator's points** (`<S>/points/<KEY>--points.txt`) are guesses: open them only after the blind reading of the whole text is on disk.

## Deliver
- `build`, then `verify <KEY> --strict` and `python3 -I ../tools/check_bible_quotes.py <your files>`: 0 problems, but for gates you report.
- `<C>/<project>/review.md` (English): was pass 0 blind, and for which units not; the number of `>` lines changed **per pass**; the notable changes (`label: before → after`, why), at most twenty; open points; renderings that need a change; **every changed label**; the words heard as other words (bare form → what it was heard as).
- Report in under 300 words, with **the commonest slips** (they go to the next reviewer).

## The commonest slips so far
From the last runs: bare forms heard as other words; small additions without `( )`; a particle of emphasis dropped; one lemma in two Hebrew words; a present read as a past; the subject and the object exchanged; an active participle made passive; notes, headings and introductions that say more than the lines or supply a motive.
**R1 (GO; 65 of 166 units: fidelity 27, consistency 7, the Hebrew 31):** brackets around words only partly lost, or on the wrong word; "he" without an owner; rank 3 followed against the Greek ("secretly", "according to the source"); a subjunctive with κα put in the future for a dead man's acts; bare forms (`רץ` "is running", `אמה` "a cubit", `תפס את הכתוב`); notes that supply a motive, or "others think" without a source.
