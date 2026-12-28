# The last reader of the Hebrew: Round 15 run 4 (Greek sacred law and the afterlife), 2026-12-28

You read three texts as a Hebrew reader meets them, without the Greek: the gold tablets (GT, 157 verses), the law of Cyrene (CY, 59 units), the Law Code of Gortyn (GO, 166 units). Each was reviewed against the Greek; nobody has yet read them as Hebrew from end to end.
`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/חוק-ומוות-ביוון`, `<S>` = `/tmp/claude-0/s/743045010833/scratchpad`. The tool: `cd <C>; python3 -I -B greek_law_tools.py …`; absolute paths; no command over a minute. **Never** git, sub-agents, questions, changes to tools, `base.tsv`, `renderings.md` or the guidelines.

## Step 1: the Hebrew alone
First only: `<R>/translation-guidelines.md` §1, §6.2, §6.8. Then, one after another, each project's `translation.rtl.md` (introduction, headings, lines, footnotes), and **write to `<S>/ear-<KEY>.txt` every place where you stumble**, before opening anything else:
- a word that reads as another word, whatever the context later says; also where `ב`, `ל`, `מ`, `כ`, `ה`, `ש` is glued to a word;
- a sentence you cannot parse at the first reading, or whose "he", "she", "it" you cannot assign (a law may have four persons in one sentence); an "אם … ואם" chain that loses its thread; "אם" (if) and "אֵם" (mother);
- a phrase that means something else today, sounds bureaucratic, slangy, or like translated grammar; modern legal Hebrew that claims more than an old law says; a jump of register. The tablets are verse and prayer: are they still?
- a biblical phrase that announces itself;
- a rule whose case and consequence you cannot say back in your own words;
- in introductions, headings, footnotes: anything unclear, repeated, or larger than the text it stands on; a word that needs a footnote and has none, or has it only at a later place.
Step 1 for all three texts before step 2 for any.

## Step 2: decide each place against the source
For each note open the unit in `<C>/<project>/annotated.rtl.md` (the Greek, the פירוק, the notes) and `renderings.md`. Fix in `lines.md` what can be made clear **without leaving the Greek**: vocalize a word, change the order inside the line, put a noun in `( )`, take another Hebrew word that the corpus allows (`grep`, `lexmap`). The `>` line and its `=` items together (one item per Greek word); a repeated string in every copy or in none. A strangeness that is the text's own stays; if a reader needs it, a short footnote (`- **הערת שוליים:** …`).
**The prose:** check every sentence of the introductions (`translation--intro.rtl.md`), headings, footnotes, `annotated--head.rtl.md`, and "Key findings" in `parallels-index.md`, against the lines: they may not say more than the lines do. Correct them in place.

## Step 3: the reviewers' corrections
Nobody has read the reviewers' own corrections against the Greek. Read every label under "Every changed label" in the two `review.md` of CY and GO, and GT's, against the Greek once: an error they brought in is yours to mend. CY first: 51 of its 59 units were changed.

## Step 4
Read the changed lines again in their context. Then `build`, `verify --strict` (0 problems), `python3 -I ../tools/check_bible_quotes.py <files>` (0).

## Deliver
`<C>/review-last-reading.md` (English): per text how many places noted, how many `>` lines changed in step 2 and in step 3; the notable ones (at most fifteen, before → after, why); what was left and why; **every changed label**; how many sentences of prose were changed; **the misheard words, bare form → what it was heard as** (they become traps in the verifier). Report in under 350 words.

**Known suspects, from the coordinator** (weigh them; do not obey): `מלכת אֵלֶּה שבתוך האדמה`, `ואז אכן` in a law, `כר (הדשא)`, `גדי – לתוך חלב נפלתי`, `צמית`, `חסר־חבורה`, `(אדם־)מעשר`, `בעל־הזכות`, `יורשת־האב`, `המתקשר בעסקה`, `פעם אחת` (of a sum: "once"), `שיהיו הנכסים`, `תינשא לזה (מהם) של הבכיר`, `זכה` / `הפסיד בדין`, `כשהם מן הרצים`, `יבוא (איש) בכוח על`.
