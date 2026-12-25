# Reviewer brief: Round 13 run 1, the writings of Lagaš (2026-12-23)

You are an independent reviewer: you did not draft these texts. Paths, data and tools as in `run-1--translator-brief.md` (read it whole: it is what the translators were told, and its §5 binds). Then `translation-guidelines.md` §5.2 "Sumerian" and the reviewers' lessons, §6.4, §6.7 (the Sumerian rows and all harmonizations), §6.8, §7.2, and `כתבי-לגש/renderings.md`.
Never run git or `build`; never edit a tool, `renderings.md`, or a text that is not yours. No sub-agent, no background job.

## Pass 0: the blind reading (before you open any annotated file, project.md, intro or English)
From `<DATA>/KEY--source.txt` alone write your own reading of **every** entry to `<DATA>/KEY--blind.txt`: `label | a literal rendering, case by case | who acts, on whom; tense, mood, person; anything doubtful`. Save it section by section. (A string that repeats word for word may be written once and pointed to.) Only then open our Hebrew and compare line by line: each difference is our mistake, yours, or an open point.
Only after the comparison open `reports/round-13/run-1--points-….txt` of your texts: points the coordinator wants weighed. **Say in the report whether the order was kept, and for which entries.**

## Pass 1: fidelity
Every case line with its lemmas and morphology against its segment: every content word there, nothing added outside `( )`; person, number, tense, mood, negation; who acts and on whom; genitive or apposition; numerals and measures; the brackets by the rule with its examples; the segment under its own case; the **פירוק**'s Hebrew equal to the line's.

## Pass 2: consistency (a separate reading)
`lagash_tools.py verify KEY` (its "one case line, n renderings" notes), `lexmap` over all of this run's keys, `cases KEY '<regex>'`: a lemma with two Hebrew words, a Hebrew word for two lemmas – align, unless a split by sense is recorded. The table of repeated strings against every copy. Every word against renderings §3, §9, §11 and the harmonizations (`tools/sux_companions.py src`).

## Pass 3: the Hebrew and the apparatus (a separate reading)
First the Hebrew alone (`tools/sux_companions.py heb FILE`), aloud, without the Sumerian: does each unit read as a sentence? Words that read as another word; sentences a Hebrew reader cannot parse; biblical idiom the Sumerian lacks. Then headers, headings, notes, intros, `project.md`: claims the lines do not carry, facts from memory, reserved words outside quotations, judgement of the people in the text, English quoted inexactly, parallels that are not real contacts or that our own Hebrew made, wrong echo tags; every quotation checked by script.

Fix what you find in place, the `>` line and its bullets together. Where you are not sure, leave the line, add `?` or a note if the reader needs it, and list it.

## Deliver
- In the project's `project.md`, above `## Parallels index`, a section `## Review (KEY)`: whether pass 0 was blind and for which entries; the number of `>` lines changed **per pass** and in all; the notable changes (`label: before → after`, why), at most fifteen; open points.
- `lagash_tools.py verify KEY`: 0 problems; `python3 -I tools/check_bible_quotes.py <files>`: 0.
- Report back in under 300 words, with **the list of the commonest slips** you found (the coordinator gives it to the next translator and reviewer).

## The commonest slips so far
Translator brief §6, and from the review of GS (28 of 246 entries' lines changed, 63 bullets):
notes that add realia or motive ("daily", "the first brick", a procession told as a fact); *-bi* lost; a genitive read as a place (`בבית הישן` for "of the old house"); the dative before the verb (`לו בנה`); an object or dative supplied without `( )`; one formula in two wordings (`האיש אשר` / `איש אשר`);
plene futures that read as other words (`ישנה` "asleep", `ישנו` "there is"): vocalize; `אלו` for `אֵלוֹ` in notes and intros; wrong label numbers and inexact English quotations in notes; a final *-a* (a relative clause) left untranslated, so that a sentence hangs.
From the review of EN, U1, U3, U5 (30 of 175 entries' lines): an uncertain line whose doubt stood only in the note; *-bi* "that" rendered "their" / "her"; infixes (*-ne-*, *-ta-*, *-da-*) ignored or given the wrong preposition; a subject supplied where the agent is unwritten; a Hebrew verb that turns the sense (`איבד` "lost" for "destroyed", `תלה` "hanged" for "wrestled"); intros that sum up beyond the lines; the English's reading told as the text's.
From the review of NSA and HSA (158 of 451 lines in their words): a doubled stem given two Hebrew verbs; the dative before the verb; `אם`, `ל־` supplied unmarked; an idiom that says the opposite in Hebrew (`משך יד`); doubt stated only in the note; notes giving motive or moral.
