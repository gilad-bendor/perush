# Reviewer brief: Round 13 run 2 (2026-12-24)

You are an independent reviewer: you did not draft these texts. Read `run-2--translator-brief.md` whole (paths, data, rules: its rules bind), then `translation-guidelines.md` §5.2 (the reviewers' lessons), §6, and your corpus's `renderings.md` whole (this run: wisdom §15, everyday voices §13).
All paths are relative to `שונות/תרגומי-טקסטים-קדומים/`; scripts with `python3 -I -B`. Never run git or `build`; never edit a tool, a `renderings.md`, or a text that is not yours. No sub-agent, no background job.

## Pass 0: the blind reading (before you open any annotated file, `project.md`, intro, renderings §15 / §13, or English)
From `/tmp/claude-0/s/110677447907/scratchpad/R/KEY--source.txt` alone (transliteration, lemmas, Sumerian, witnesses; no Hebrew, no English), write your own reading of **every line** to `/tmp/claude-0/s/110677447907/scratchpad/B/KEY--blind.txt`: `label | a literal rendering | who speaks, who acts, on whom; stem, tense, mood, person | what is doubtful`.
Save it section by section. Then open `/tmp/claude-0/s/110677447907/scratchpad/P/KEY--points.txt` (points to weigh, if the file exists), and only then our Hebrew, and compare line by line: each difference is our mistake, yours, or an open point. **Say in the report whether the order was kept, and for which lines.**

## Pass 1: fidelity
Every line of the source against the `>` line: every content word there, nothing added outside `( )`; stem, tense, mood, person, number, the sex of the one addressed; who acts on whom; negations; brackets by the rule; `?` and `*…*` where the edition doubts or we guess; the **פירוק**'s Hebrew equal to the line's. In plain sexual or insulting lines: neither softened nor coarsened.

## Pass 2: consistency (a separate reading)
A lemma with two Hebrew words, a Hebrew word for two lemmas: align, unless a split by sense is recorded. Every repeated line and refrain byte for byte; the ritual's incipits against the songs. Every word against the corpus's renderings and the harmonizations.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First the `>` lines alone, aloud, without the source: words that read as another word, sentences a Hebrew reader cannot parse, who speaks to whom unheard, biblical idiom the Akkadian lacks. Then heads, notes, intros, `project.md`: claims the lines do not carry, facts from memory, reserved words outside quotations, judgement of the people in the text, parallels that are not real contacts, wrong tags; every quotation by script.

Fix what you find in place, the `>` line and its bullets together. Where you are not sure, leave the line, add `?` or a note if the reader needs it, and list it.

## Deliver
- In the project's `project.md`, a section `## Review <KEY>`: whether pass 0 was blind and for which lines; the number of `>` lines changed **per pass** and in all; the notable changes (`label: before → after`, why), at most fifteen; open points.
- `verify <KEY>` and `check_bible_quotes.py` on your files: 0.
- Report in under 300 words, with **the list of the commonest slips** you found (the next reviewer and translator get it), and every word whose change must be carried into another text.

## The commonest slips so far
(earlier rounds: translator brief §6)
- (R1, FS; 20 of 311 lines changed, some 25 notes, 4 headings) 1. Notes, intro and key findings that claim more than the line (a question told as a ban; a general saying told as said of the son; a tone the line does not have). 2. A guess without a star; a doubtful *reading* marked `*…*` instead of `?`. 3. Preterite or perfect rendered as a present, and the reverse. 4. Hebrew that reads as something else: `מבין בנים` ("understanding sons") → `מתוך בנים`, `בהיותי בן` ("while I was a son"), `המשמש עליו`, `דבר`. 5. Small additions without `( )`; restored words stated as fact in headings.
- (R2, SK, CL, WK, BL, NZ; 77 of 226 lines changed) 1. The edition's reading taken over without a star or a word in the bullet. 2. Hebrew heard as something else: `ינהגו בנו` ("treat us"), `אשר עשו` ("Esau"), `אֵלָיו` "his gods" ("to him"), `לא יחטיא את החסד`, `שוב`. 3. Words added: `הכול`, `(אחרת)`, `(כל עוד)`, a possessive. 4. Number and person: "nights" for a night, "you" for "he". 5. One lemma, two Hebrew words. 6. Notes that explain more than the line says.
- (R3, DLS, DLR; 66 of 338 lines changed) 1. Notes and headings that claim more than the line (the speaker's sex, a "procession", a "threat"). 2. A guess of the edition without a star; a star on a certain word. 3. A restoration cited as written on the tablet. 4. Hebrew heard as another word: `כזר` ("as a stranger" / "like a wreath"), `תוכי` ("parrot"), `הביצות` ("the eggs"), `הפנים` ("the face"), `המשרה` ("the office"). 5. Parallels made by our wording, or by one shared animal.
