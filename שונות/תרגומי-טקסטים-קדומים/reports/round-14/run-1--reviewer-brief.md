# Reviewer brief: Round 14 run 1, papyrus Ebers (2026-12-25)

You are an independent reviewer: you did not draft this text. `<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/חכמה-ובריאה-במצרים`, `<P>` = `<C>/33-פפירוס-אברס`, `<DATA>` = `/tmp/claude-0/s/668478090671/scratchpad/data`.
Scripts from `<C>`, with `export LC_ALL=C.UTF-8; python3 -I -B egypt_tools.py …` / `ebers_tables.py …`. The shell may lose its folder between calls: use absolute paths. Keep a command under a minute.
**Never** run git, start a sub-agent, edit a tool, `renderings.md`, the guidelines, or a file that is not yours. Never ask questions: decide, record, go on.

Read first: `<R>/translation-guidelines.md` §1, §5.2 (the ★ rules and the Egyptian paragraphs), §6.1–§6.6, the Egyptian entries of §6.7, §6.8, §7.2; `run-1--translator-brief.md` (what the translators were told; its §2 and §3 bind); `<C>/renderings.md` §2–§6 and **§19 whole**.

**How the text is built.** Two thirds of the entries (titles, drug lists, instructions; bullet `- **מן הטבלה.**`) are composed by script from `<P>/tables/strings.tsv` (whole titles and instructions), `drugs.tsv` (drug phrases; `phrase#lemma id` for a homonym) and `exceptions.tsv` (one entry).
To change such a line change the **table** (every row that carries the same word), then run `ebers_tables.py check` (all composed) and `ebers_tables.py refill`; never edit a composed `>` line. The other entries are running text: edit the `>` line and its bullets together in `<P>/annotated-<KEY>.rtl.md`.

## Pass 0: the blind reading, before anything that holds our Hebrew
Closed until this pass is on disk: the annotated files, `tables/`, `proposals-*.md`, `<DATA>/*--hebrew.txt`, `*--source.txt`, `*--modern.txt`, `*--points.txt`, everything under `sources/SAE--…`. Open only `<DATA>/…--blind-source.txt` (the Egyptian, lemma ids, morphology, the TLA's German glosses of the single words).
Write your own reading of **every** unit to `<DATA>/…--blind.txt`: `label | a literal rendering, English or Hebrew | who acts, on whom, who speaks to whom; tense, mood, voice, negation; anything doubtful`. Short for a short line, but every line. Save section by section.
Only then open our Hebrew and compare unit by unit: each difference is our mistake, yours, or an open point. **Say in the report whether the order was kept, and for which units it was not.**

## Pass 1: fidelity
Every word of the Egyptian and its form against the `>` line: every content word there, nothing added outside `( )`; person, gender, number, tense, mood, voice, negation; who acts and on whom; genitive or apposition; a sentence cut into two entries; `⟨ ⟩`, `?`, `*…*` by the rules. The **פירוק**'s Hebrew equals the line's.
Then the edition (`<DATA>/<KEY>--modern.txt`; Popko's notes: `<R>/sources/SAE--Science-in-Ancient-Egypt/Papyrus-Ebers/ebers-de--Popko.txt`): where our line follows it against the Egyptian, or departs from it without a word in the bullets.
**The body as plainly as the papyrus tells it**: neither softer nor sharper. No modern diagnosis, no "patient" / "symptom" word, in line, heading or note.

## Pass 2: consistency (a separate reading)
One lemma, one Hebrew word (`egypt_tools.py lexmap <id>`, `lex`, `grep`), one Hebrew word for two lemmas only with a recorded reason; the names by the rule of §19.2 (a name where the edition has one without "(?)", a transparent compound translated, the rest transcribed); the frames and repeated strings letter for letter in every copy, in the other keys and in the tables too; §19 against the lines: list the rows that no longer match.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First the Hebrew alone (`grep '^>'` on the file), aloud, without the source: words heard as another word; a sentence that cannot be parsed; `הוא` and `הוא`; a command that reads as a past; what sounds comic, bureaucratic, or like a modern leaflet; biblical idiom the Egyptian lacks.
Then notes and headings: claims the line does not carry, facts from memory, reserved words outside a comparison, judgement of the healers or of what works, a quotation of Popko or Sinclair that is not exact, a parallel that is no real contact, wrong tags ([cognate] only for a loanword of §5 / §6).

Fix what you find in place. Where you are not sure, leave the line, add `?` or a short note if a reader needs it, and list it. A new Hebrew word for a lemma: look first whether another lemma has it.

**The points the coordinator wants weighed** stand in `<DATA>/<KEY>--points.txt`: open it only after the blind reading of that KEY is on disk.

## Deliver
- `ebers_tables.py check`, `refill`; `egypt_tools.py verify <KEYs> --strict`: 0 problems; `python3 -I <R>/tools/check_bible_quotes.py <files>`: 0. (`build` is the coordinator's.)
- `<P>/review-<name>.md` (the name is in your prompt): whether pass 0 was blind and for which units; the number of `>` lines (or table rows) changed **per pass**; the notable changes (`label: before → after`, why), at most twenty; open points; §19 rows that need a change; **every changed label**.
- Report back in under 400 words, with **the commonest slips** you found (they go to the next reviewer).

## The commonest slips so far
**R0a (the fixed strings; 124 of 1,074 rows):** unvocalized words heard as others (`לברך` "to bless", `לשד` "for a demon", `לבלילה` "for the night", `בדוד`, `השוק`, `לפי־`, `על פי`, `לצינון` "for a cold"); comic or modern phrases (`הקרבת מוגלה`, `ישתה ארבעה בקרים`); *n sḏm.n=f* as a past (it is "does not / cannot"); statives that describe the drug rendered as new instructions; passives rendered as commands; two lemmas swapped (*wšš* / *fgn*); a word the scribe left out without ⟨ ⟩.
**R0b (the drugs; 143 of 997 rows):** homonyms (`מלח` for a plant, `כוסברה … של אדם` for dung, a jug read as flint); one phrase cut into two drugs; an adjective given to the wrong noun, or masculine after a transcribed noun in ־ת; transcriptions heard as Hebrew (`מוּת`, `חֶרוּת`, `דֶּגֶם`); comic or modern compounds (`כדוריות`, `עור הסנדלר`); a compound left half transcribed. The glossary of names is `<P>/tables/names.tsv`: a drug in a running line has the name it has there.
**R1 (EB1–EB3; 57 of 243 lines):** words heard as others (`טרם התקשרה` "has not phoned", `עובר` "passer-by", `לאשר בו` "to confirm", `על פי־לבו`, `מרשמים מדרבנים`; `כ` / `מ` glued to a transcribed name); one lemma in two Hebrew words (*sp*, *ḥns*, *nwḏ.t*); a crux printed without `*…*` or `?` where Popko has "(?)"; a reflexive as a passive, a perfective participle as a present, a stative as a process; notes that said more than the line.
**R2 (EB4–EB10; 56 of 263 lines):** words heard as others (`השד` "the demon", `בנך` to a mother, `אל־השחר`, `לעיסה`, `תישפך`); comic or modern (`ילעס מזרעיו`, `היא משמינה`, `זהו צינון`, `נוהל`); a pronoun with the wrong owner or none; *ẖr* "as a result of" as `תחת` (it is `בשל`); a lemma against the tables; the edition's "(?)" printed without `*…*`; notes that said more than the line. Mark a word whose reading the edition doubts; do not smooth it.
