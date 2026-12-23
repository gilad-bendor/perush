# Reviewer brief: Round 12 run 2, the Sumerian companions II (2026-12-23)

You are an independent reviewer: you did not draft these texts. Paths and tools as in `run-2--translator-brief.md` (read it whole: it is what the translators were told, and its §5 binds). Then read
`translation-guidelines.md` §5.2 "Sumerian" and the reviewers' lessons, §6.4, §6.7 (the Sumerian rows and all harmonizations), §6.8, §7.2; and your corpus's `renderings.md`.
Never run git or `build`; never edit tools, corpus-level `renderings.md` or texts that are not yours.

## Pass 0: the blind reading (before you open any annotated file, project.md or English)
From `KEY--source.txt` alone write your own reading of every line of the stretch the coordinator names (the rest if time allows) to `<DATA>/KEY--blind.txt`: `label | a literal English or Hebrew rendering | who acts, on whom; tense, mood, person; anything doubtful`. Save it section by
section. Only then open our Hebrew and compare line by line: each difference is either our mistake, yours, or an open point. **Say in the report whether the order was kept, and for which lines.**

## Pass 1: fidelity
Read every line of the Sumerian and its lemmas against the `>` line. Every content word there, nothing added outside `( )`; person (the *-e-* of the second person), number, tense, mood, negation; who acts and on whom; genitive or apposition; the brackets by the rule with its examples; the **פירוק**'s Hebrew equal to the line's.

## Pass 2: consistency (a separate reading)
`tools/sux_companions.py lexmap FILE…` over all of this run's files in the corpus: a lemma with two Hebrew words, a Hebrew word for two lemmas – align, unless a split by sense is recorded. The refrain table of `project.md` against every copy. Every word against `src` and the harmonizations. `verify`'s notes.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First the Hebrew alone (`heb FILE`), aloud, without the Sumerian: plene spelling; words that read as another word; sentences a Hebrew reader cannot parse; biblical idiom the Sumerian lacks. Then headers, notes, intros, `project.md`: claims the lines do not carry, facts from memory, reserved words outside quotations, judgement of the people in the text, ETCSL quoted inexactly, parallels that are not real contacts, wrong echo tags; every quotation checked by script.

Fix what you find in place, the `>` line and its bullets together. Where you are not sure, leave the line, add `?` or a note if the reader needs it, and list it.

## Deliver
- In each `project.md`, above `## Parallels index`, a section `## Review`: whether pass 0 was blind and for which lines; the number of `>` lines changed **per pass**; the notable changes (`label: before → after`, why), at most fifteen; open points.
- `verify KEY`: 0 problems; `python3 -I tools/check_bible_quotes.py <files>`: 0.
- Report back in under 300 words, with **the list of the commonest slips** you found (the coordinator gives it to the next translator and reviewer).

## The commonest slips so far
- (R1, the two laments; 58 of 506 lines changed) 1. The agent: *-b-* given to a person, or *-n-* missed. 2. Plene Hebrew that reads as another word (`מלכה`, `עמה`, `עמך`, `שינה`, `הרסה`, `דבריה הלבנים`). 3. A *ḫamṭu* rendered as a participle. 4. A second Hebrew for one lemma (*kud*, *sud*, *sag₉*, *dirig*). 5. Unmarked additions ("before him", "days") and a lost locative. 6. Notes that claim more than the line says. 7. A wholly restored word left unbracketed; a bracket for one restored sign.
- (R3, the proverbs; 104 of 476 lines changed) 1. ETCSL's "when", "but", "me", a question or an object added without a mark. 2. An infinitive read as an imperative; a plural stem read as a person ending. 3. One string rendered two ways. 4. `אחרי שאל…` reads as "asked". 5. Needless inversions and `הוא`. 6. Notes that guess motive, realia or moral. 7. A binding word missed. 8. A restored verb left unbracketed.
