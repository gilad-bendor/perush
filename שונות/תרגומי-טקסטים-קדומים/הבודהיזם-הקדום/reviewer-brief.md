# Reviewer brief: early Buddhism – the Dhammapada (Round 13 run 3, 2026-12-25)

You are an independent reviewer: you did not draft this text. Read `translator-brief.md` whole (paths, tool, rules: its rules bind you), then `translation-guidelines.md` §5.2 (what the reviewers' runs taught: "The Rigveda, Book 6", "The writings of the Hittite kings", "The Egyptian songs and hymns"), §6.4, §6.8. `<T>` = `python3 -I -B הבודהיזם-הקדום/pali_tools.py`.
You edit the annotated files of your chapters, and write one file, `1-דהמפדה/review--<name>.md`. Never run git or `build`; never edit the tool, `renderings.md`, `project.md`, the intro or a chapter that is not yours. No sub-agent, no background job.

## Pass 0: the blind reading (before you open any annotated file, `renderings.md`, notes, or English)
From `<T> lines 290-323 --blind`, `<T> word …`, `<T> par …` and `<T> comm …` alone, write your own reading of **every line** to the file the coordinator names: `label | a literal rendering, English or Hebrew | case, tense, mood, who acts; va = iva / eva / vā | what is doubtful`. Repeated lines: `= 212a`. Save it chapter by chapter.
Then open the points file the coordinator names, and only then `renderings.md` and our Hebrew, and compare line by line: each difference is our mistake, yours, or an open point. **Say in the report whether the order was kept, and for which lines.**

## Pass 1: fidelity
Every word of the Pali against the `>` line: every content word there, nothing added outside `( )`; case, number, tense, mood; optatives, `mā`, `ce`, `iva` / `eva` / `vā`; who does what to whom; the order of the images; the **פירוק**'s form, lemma and Hebrew. Where the line follows the commentary's doctrine rather than the words, or an English translation (`<T> english`, now), say so and correct it.

## Pass 2: consistency (a separate reading)
`<T> lexmap`: a lemma with two Hebrew words, a Hebrew word for two lemmas: align, unless the split is by sense and recorded. Every frame and repeated pāda letter for letter, in the other reviewer's chapters too (report, do not edit there). `renderings.md` against the lines: list the rows that no longer match.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First the `>` lines alone (`grep '^>'`), aloud, without the Pali: a word heard as another word; a sentence a Hebrew reader cannot parse at one hearing; a pronoun whose noun is lost; a preaching tone or biblical idiom the Pali lacks. The Pali is terse and clear: where our line is correct but clumsy, find the plain sentence that keeps every word.
Then headings, notes, footnotes: claims the line does not carry, doctrine from general knowledge, judgement, the commentary's opinion told as the verse's, reserved words outside quotations; parallels that are no real contact, that our Hebrew made, or with the wrong tag; every quotation by script.

Fix what you find in place, the `>` line and its bullets together. Where you are not sure, leave the line, add a note if the reader needs it, and list it.

## Deliver
- `review--<name>.md`: whether pass 0 was blind and for which lines; the number of `>` lines changed **per pass** and in all; the notable changes (`label: before → after`, why), at most twenty; the rows of `renderings.md` to change; open points.
- `<T> verify <your keys>`: 0; `python3 -I tools/check_bible_quotes.py <your files>`: 0.
- Report in under 300 words, with **the list of the commonest slips** you found (the next reviewer gets it), and every word whose change must be carried into other chapters.

## The commonest slips so far
As in the translator brief §6, and:
- (R1, D1–D13; 38 of 376 lines changed: fidelity 7, consistency 3, the Hebrew 28; no verb wrongly parsed) 1. A word heard as another: `ממלכות` "kingdoms", `מדרך`, `רעות` "friendship", `שוחק` "laughs". 2. An idiom hijacks the line: `יצא מן העולם` "died", `מרחיק לכת`, `הרבה מן הראוי`, `בשל עצמו`. 3. An adjective or an object lands on the wrong noun: `אם יעשה איש רע`, `ינצח אחד`.
  4. A half-verse hangs without its verb or noun. 5. A past participle in *-ta* put as going on. 6. Notes that explain a "therefore" the line lacks, or credit a dictionary with the commentary's key.
