# The last reader of the Hebrew alone: Round 13 run 4 (2026-12-25)

You know nothing of these texts yet, and that is your worth: you hear the Hebrew as its reader will. All paths are relative to `שונות/תרגומי-טקסטים-קדומים/`; scripts with `python3 -I -B`. No git, no sub-agent, no background job. Do not edit a tool, a `renderings.md`, `units--akkade.tsv` or a `translation.rtl.md` (it is generated).
`$S` = `/tmp/claude-0/s/798554381046/scratchpad/`.

## Step 1: the Hebrew alone
Read `אגדות-מלכים/15-כתובות-סרגון-ובניו/translation.rtl.md` and then `אגדות-מלכים/16-כתובות-נרם-סין-ובנו/translation.rtl.md`, **from the first line to the last**, intros and footnotes too, as if aloud. Open nothing else: no annotated file, `project.md`, renderings, brief, English or Akkadian.
Write to `$S/B/HEB--heard.txt`, file by file, everything that stops you: `label | what I hear | what it may mean`:
- a word that reads as another word (plene spelling, a missing vowel, two words that join);
- a sentence you cannot parse: where does it begin, what is its verb, who does what to whom, whom does "he" / "his" mean;
- a name heard as an address, a word or a verb;
- a phrase that sounds modern, bureaucratic, comic or like a famous verse;
- an entry or section that ends in the air; a heading that says more than its lines; a footnote that does not help;
- an intro sentence that the lines do not bear out, or that a reader without background does not understand.
Save it before step 2.

## Step 2: against the source
Only now read `translation-guidelines.md` §6.1–§6.2 and §6.8, `אגדות-מלכים/renderings.md` §17, `reports/round-13/run-4--translator-brief.md` §2–§4, and go through your list with the entry of the annotated file (the Akkadian, its bullets) beside each. Change the `>` line where the Hebrew can be made clear **without leaving the Akkadian**: a vowel sign, a comma or dash, the word order inside a cell, a subject in `( )`, a truer word. One Hebrew segment per case; no word added outside `( )`; nothing smoothed that is dark in the Akkadian: there the fix is a footnote (`- **הערת שוליים:**`) or nothing.
A string that stands in several entries: change it in all of them, in both projects (`akkade_tools.py cases '<regex>'`, `grep`), the bullets' `("…")` with it. A fixed string of renderings §17.3: change it only if it is really misheard, and report it.
Then read both `project.md` files' **Key findings** and the notes of the entries you changed: a claim the lines do not carry is cut.

## Deliver
`akkade_tools.py verify all --strict` (it will say that `translation.rtl.md` differs from the entries you changed: only that) and `tools/check_bible_quotes.py` on what you changed: 0. In each `project.md` a section `## The last reader`: how many `>` lines changed, the notable ones, what stays open.
Report in under 300 words: order kept or not; lines read and changed; the list of **misheard words with the vocalized form** (I put them into the verifier); fixed strings changed; what a reader still will not understand.
