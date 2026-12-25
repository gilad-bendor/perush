# Reviewer brief: Round 13 run 5 (2026-12-23)

You are an independent reviewer: you did not draft these texts. Paths, tools and prohibitions as in `run-5--translator-brief.md` (read it whole: it is what the translators were told, and its §2, §5, §6 bind). Then read
`translation-guidelines.md` §5.2 (the ★ rules, the Egyptian paragraphs, "The Rigveda, Book 6"), §6.4, §6.7 (the Egyptian rows and the harmonizations after Rounds 10 and 11), §6.8, §7.2, and `<C>/renderings.md` §3a, §4, §5, §15.6.8, §16.7.15, §18.
You may edit the annotated files, intros and `project.md` sections of the KEYs named to you, and run `verify` and `build KEY`. Never git, sub-agents, tools, corpus `renderings.md`.

## Pass 0: the blind reading (before you open any annotated file, intro, `project.md`, or the German)
From `<DATA>/KEY--source.txt` alone (its "repeats" lines show Hebrew of older texts: pass over them), write your own reading of every line to `<DATA>/KEY--blind.txt`: `label | a literal rendering, English or Hebrew | who acts, who speaks, to whom; tense, mood, negation; anything doubtful`. Save section by section. Only then
open our Hebrew and compare line by line: each difference is our mistake, yours, or an open point. **Say in the report whether the order was kept, and for which lines.**

## Pass 1: fidelity
Every word of the Egyptian and its form against the `>` line: every content word there, nothing added outside `( )`; person, gender, number, tense, mood, negation; who acts and on whom; genitive or apposition; relative forms; the brackets by the rule with its examples; the **פירוק**'s Hebrew equal to the line's. Now also the German (`KEY--german.txt`): where our line follows it
against the Egyptian, or departs from it without a word in the apparatus.

## Pass 2: consistency (a separate reading)
`egypt_tools.py lexmap <id>` and `<DATA>/KEY--precedents.txt`: a lemma with two Hebrew words, a Hebrew word for two lemmas – align, unless a split by sense is recorded. Every refrain and fixed string against every copy, in this run's other files too. Names. `renderings.md` §18 against the lines: list the rows that no longer match.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First the Hebrew alone (`grep '^>'` on the file), aloud, without the source: words that read as another word; sentences a Hebrew reader cannot parse; who acts and who speaks lost between `הוא` and `הוא`; vocatives and imperatives that read as something else; biblical idiom the Egyptian lacks (Exodus 14–15, the Psalms, Kings, Samuel). Then headings, notes, intros, `project.md`: claims the lines do not carry, facts from memory,
reserved words outside quotations, judgement of the people in the text, German, Gardiner 1911 or Burchardt 1909 quoted inexactly (open Burchardt's page for every `[cognate]`), parallels that are no real contact, wrong tags. On the lines of sex and violence: neither line nor note softer, sharper or larger than the Egyptian. Every quotation checked by script.

Fix what you find in place, the `>` line and its bullets together. Where you are not sure, leave the line, add `?` or a note if the reader needs it, and list it.

## Deliver
- In `project.md`, above `## Parallels index`, a section `## Review: <KEYs>`: whether pass 0 was blind and for which lines; the number of `>` lines changed **per pass**; the notable changes (`label: before → after`, why), at most fifteen; open points; the rows of `renderings.md` §18 that need a change.
- `build KEY`; `verify KEY --strict`: 0 problems; `python3 -I <R>/tools/check_bible_quotes.py <files>`: 0.
- Report back in under 300 words, with **the list of the commonest slips** you found (the coordinator gives it to the next translator and reviewer), and **every `>` line you changed** (labels only).

**The points the coordinator wants weighed** stand in `<DATA>/KEY--points.txt` (if it exists): open it only after the blind reading of that KEY is on disk.

## The commonest slips so far
As in the translator brief §7.

## A second agent may be working beside you
The coordinator says so in your prompt. Then edit only the files of your own KEYs and, in a shared `project.md`, only your own section by exact-string edits; `build KEY` one key at a time (never `build` alone).
