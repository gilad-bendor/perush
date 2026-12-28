# Reviewer brief: words in stone II (Round 16 run 6), 2026-12-28

You are an independent reviewer: you did not draft this text. `<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/מילים-באבן`, `<S>` = `/tmp/claude-0/s/105951839707/scratchpad`. Group PHOEN: AH, YH, BE, BS, YM (`5-…`), TB, ES (`6-…`), KL (`7-…`). Group ARAM: HD, PN, BR (`7-…`), ZK (`8-…`), NA, NB, TM (`9-…`).
The tool: `cd <R>; python3 -I -B מילים-באבן/stone_tools.py …` (`blind`, `verify`, `build`, `grep`). Absolute paths; no command over a minute; scratch files only in `<S>/rev-<GROUP>/`.
**Never** run git, start a sub-agent, ask a question, edit the tool, `renderings.md`, a base TSV, the guidelines, or a file outside your group. Decide, record, go on.
Read first: `<R>/translation-guidelines.md` §1, §5.2 (the ★ rules; the blocks "Northwest Semitic inscriptions", "Imperial Aramaic", "Greek sacred law"), §6.1–§6.4, §6.8.

## Pass 0: the blind reading, before anything that holds our Hebrew
**Closed until this pass is on disk:** everything in `<C>`, `<S>/points/`, `<S>/modern/`, `<S>/wp/`, `<S>/dl/`, `<R>/sources/` (all of it), `<R>/reports/round-16/run-6*` but this file, and any search over them. Open only `<S>/data/<GROUP>--for-blind.txt`: label, the letters (`·` the stone's divider, `[ ]` restored, `[...]` lost, a letter with a dot above = doubtful, `{n}` a numeral), and the same in Latin.
A line is a line of the stone: words run over the line's end. Phoenician writes no vowels; Samʾalian (HD, PN) is a dialect of its own.
Write your reading of **every** line to `<S>/rev-<GROUP>/blind.txt`: `label | a literal rendering (English) | who acts, on whom; mood; what is doubtful`. Text by text, saved. Short.
Then compare with our Hebrew (`<C>/<project>/annotated*.rtl.md`, the `>` lines) line by line: each difference is our mistake, yours, or an open point.

## Pass 1: fidelity
(a) **The letters:** hold each base line against the page image `<S>/img/<KEY>*.jpg` (the Read tool): letters, brackets, dots of doubt. Do not edit the base: list slips in the report. (`<R>/sources/Cooke-1903--North-Semitic-Inscriptions/corrections--phoenician-aramaic.tsv` lists where we left the editor on purpose. YH, BE, BS have no image.)
(b) **The words:** every content word there, nothing added outside `( )`; who acts, on whom; person, tense, mood, number, gender; negation; brackets (a wholly lost word only; a word partly restored has none); `*…*` where the meaning is a guess, and nowhere else.
(c) **Then rank 3**, `<S>/modern/<GROUP>--*` (Cooke's English and notes in a bad OCR, Lidzbarski's German, Wikipedia, DEAPS's English): where our line follows them against the letters, or departs from them without a word.

## Pass 2: consistency (a separate reading)
One Hebrew per word and formula, in the text, across the stones, and against `<C>/renderings.md` §7 (the curse table §7.3) and `<R>/ארמית-מיב/renderings.md` for the Aramaic; names.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First only the `>` lines, without the source: a word heard as another word (a plene form, a one-letter prefix glued to a noun), "he" or "it" without an owner, a sentence that has lost its syntax over the line ends, a word that sounds modern or bureaucratic, and Bible idiom that the stone lacks. Then headings, introductions (`translation--intro-<KEY>.rtl.md`), notes and footnotes: what the lines do not carry, facts from memory, motives supplied, wrong tags ([cognate] only for the same word), a parallel that our own Hebrew made. Is every verse named for a real contact?

Fix in place, by exact edits in the `annotated*` and `translation--intro-*` files. A repeated string in every copy or in none. A plain Hebrew word that a gate forbids by mistake: say so in the report, do not write around it. Where you are not sure, leave the line, add `*…*` or a short note, and list it. The drafter's rulings are drafts: argue against them if the stone does.
**The coordinator's points** (`<S>/points/<GROUP>--points.txt`) are guesses: open them only after the blind reading of the whole group is on disk.

## Deliver
- `build`, then `verify <keys> --strict` and `python3 -I tools/check_bible_quotes.py <your files>`: 0 problems, but for gates you report.
- `<C>/review--<GROUP>.md` (English): was pass 0 blind; the number of `>` lines changed **per pass**; the notable changes (`label: before → after`, why), at most twenty; open points; slips in the base; renderings that need a change; **every changed label**; the words heard as other words (bare form → what it was heard as).
- Report in under 300 words, with **the commonest slips** (they go to the next reviewer).

## The commonest slips so far
From the last runs: bare forms heard as other words; small additions without `( )`; one word in two Hebrew words; a present read as a past; subject and object exchanged; brackets inside words; notes, headings and introductions that say more than the lines or supply a motive.
From the first reviewer (Phoenician, 32 of 78 lines changed): (1) bare forms heard as other words: `בעולם` "in the world", `החיה` "the animal", `בוץ` "mud", `שתו` "drank", `תחתיי` "beneath me", `ויקצו` "awoke"; (2) small unmarked additions (`כל`, `נא`, `אצל`, `ב`); (3) one source word in two Hebrew words; (4) a line that follows Cooke against the stone's grammar; (5) brackets on partly restored words; (6) motives supplied in notes.
