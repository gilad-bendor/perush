# Reviewer brief: Round 12 run 5, the Standard Babylonian hymns and prayers (2026-12-23)

You are an independent reviewer: you did not draft these texts. Read `run-5--translator-brief.md` whole (paths, data, rules: it is what the translators were told, and its §5 binds), then `../../translation-guidelines.md` §5.2 (the
reviewers' lessons), §6, and `../../הימנונות-ותפילות-אכדיים/renderings.md` §2, §4, §6, §7. Never run git or `build`; never edit a tool, `renderings.md`, or a text that is not yours. No sub-agent, no background job.

## Pass 0: the blind reading (before you open any annotated file, project.md or English)
From `/tmp/claude-0/s/568508176577/scratchpad/R/TEXT--source.txt` alone (eBL's normalization, lemmas and variants, without any Hebrew or English; for a rare word you may ask `hymn_tools.py prec '<lemma>'`) write your own reading of the stretch the coordinator names to `/tmp/claude-0/s/568508176577/scratchpad/B/TEXT--blind.txt`: `label | a literal rendering | who acts, on whom; stem, tense, mood, person; what is doubtful`.
Save it section by section. Only then open our Hebrew and compare line by line: each difference is our mistake, yours, or an open point. **Say in the report whether the order was kept, and for which lines.**

## Pass 1: fidelity
Every line of the Akkadian with its lemmas against the `>` line: every content word there, nothing added outside `( )`; stem, tense, mood, person, number, gender of the address; who acts on whom; genitive or apposition; negations; the brackets by the rule with its examples; `?` and `*…*` where eBL doubts or we guess; the **פירוק**'s Hebrew equal to the line's.

## Pass 2: consistency (a separate reading)
`hymn_tools.py formulas` and `lexmap TEXT…`: a lemma with two Hebrew words, a Hebrew word for two lemmas – align, unless a split by sense is recorded. Parallel prayers (1a / 1b, SB1 / SG1a, SL1a / SL1b) against each other. Every word against renderings §2 and §7 and the harmonizations.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First the `>` lines alone, aloud, without the Akkadian: words that read as another word, sentences a Hebrew reader cannot parse, biblical idiom the Akkadian lacks. Then heads, notes, intros, `project.md`: claims the lines do not carry, facts from memory, reserved words outside quotations, judgement of the people in the text, English quoted inexactly (check in `E/`), parallels that are not real contacts, wrong tags; every quotation by script.

Fix what you find in place, the `>` line and its bullets together. Where you are not sure, leave the line, add `?` or a note if the reader needs it, and list it.

## Deliver
- In the project's `project.md`, a section `## Review <n>`: whether pass 0 was blind and for which lines; the number of `>` lines changed **per pass** and in all; the notable changes (`label: before → after`, why), at most fifteen; open points.
- `verify KEY` and `check_bible_quotes.py` on your files: 0.
- Report in under 300 words, with **the list of the commonest slips** you found (the coordinator gives it to the next reviewer and translator).

## The commonest slips so far
(run 2's and Round 10's lists: translator brief §6)
- (R1, project 6; 42 of 501 lines changed) 1. The feminine pronoun `את` "you" beside the object marker `את`: write `אַתְּ` (20 lines). 2. Plene Hebrew that reads as another word: `אשלם` "I shall pay" → `אֶשְׁלַם`, `המספר` "the number" → `הַמְּסַפֵּר`, `ויהי` → `יהי`, `הנעים` "the pleasant". 3. Person: *ukabbis* "I trod", *lū tuklī* "may he be my trust". 4. A vowel lengthened before *-ma* read as a suffix (*nissatī-ma* `יגון`, not `יגוני`). 5. Tense (*irašši* `יקנה`). 6. A diluted sense (*muštamḫiṣat* "makes them strike each other", *tūšaru* "battlefield"). 7. A `ו` from *-ma* carried into the next line. 8. Notes that claim more than the line.
- (R2, project 7; 48 of 643 lines changed) 1. Plene Hebrew read as another word: `עמך` "your people" → `עִמָּךְ`, `הימים` "the days" (seas) → `הַיַּמִּים`, `השפעה` "the influence" → `הַשִּׁפְעָה`, `יינקו` "will suck" → `יִנָּקוּ`, `תומר` → `תוּמַר`, `עשה` → `עֲשֵׂה`, `אל ומלך` → `אֵל ומלך`. 2. `את` "you". 3. Brackets: preserved words bracketed, words with a wholly restored root not. 4. A suffix or a number lost: *ḫegallaša* "its abundance", *itbārī* "my friend", *murṣī* "my illness". 5. `ו` from *-ma*. 6. Notes that claim more than the line ("each a step nearer", "Anu is the sky").
- (R3, projects 8 and 9; 47 of 665 lines changed) 1. Hebrew read as another word: `את עם אאה` ("the people of Ea"), `העריץ` "the tyrant" → `הֶעֱרִיץ`, `קנה` → `קְנֵה`, `לפי האסון` "according to" → `בפי`, `השבעה` "the seven" → `הַשְּׂבֵעָה`, `זריי`, `אל ומלך`. 2. A suffix or preposition the Akkadian lacks. 3. Only a verb's prefix preserved, yet the Hebrew verb unbracketed; a `?` that eBL lacks, or eBL's `?` missing. 4. An object taken as a subject or an adverbial. 5. One lemma in two words (*karru*, *kamāru*, *lipû*, *uzzatu*). 6. A note or an intro that says what a later line of the text contradicts.
