# Reviewer brief: the Songs of the South (Round 15 run 2), 2026-12-28

You are an independent reviewer: you did not draft this text. `<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/שירי-הדרום-של-סין`, `<S>` = `/tmp/claude-0/s/445353686709/scratchpad`. The tool: `cd <C>; python3 -I -B chu_tools.py …` (its docstring is the manual); absolute paths; a command under a minute.
**Never** run git, `convert`, `compile` or `build`, start a sub-agent, edit the tool, `renderings.md`, the guidelines, or a file that is not yours. Never ask questions: decide, record, go on.
Read first: `<R>/translation-guidelines.md` §1, §5.2 (the ★ rules; the block "The Zhouyi and the Western Zhou bronzes"; the Round 14–15 blocks), §6.1, §6.2, §6.4, §6.8; `<R>/סין-של-תקופת-הברונזה/renderings.md` §1 (grammar) only.

## Pass 0: the blind reading, before anything that holds our Hebrew
**Closed until this pass is on disk:** everything in `<C>` but the tool's commands named here (so: `annotated-*`, `translation*`, `renderings.md`, `project.md`, `corpus.md`, `parallels-index.md`), `<S>/draft`, `<S>/points`, `<S>/lexmap.txt`, the other keys' files, `<R>/reports/round-15/`, and the old translations. Allowed: `lines KEY [FROM [TO]]` (the Chinese, the variants, Wang Yi's note, Unihan's glosses; no Hebrew), `zhu KEY REGEX`, `hong KEY REGEX`, `conc REGEX --blind`.
Write your own reading of **every** line to `<S>/blind/<KEY>.txt`: `label | a literal rendering (English) | only where it matters: who acts, on whom, who speaks; what is doubtful`. Section by section, saved as you go. Keep it short.
Then compare with our Hebrew line by line: each difference is our mistake, yours, or an open point. Say in the report whether the order was kept.

## Pass 1: fidelity
Every graph against the `>` line: every content word there, nothing added outside `( )`; every negation; who acts, on whom; question or statement; number. No tense, sex or subject that the Chinese leaves open where the Hebrew could leave it open too. Doubled words doubled. `·` stands exactly where 兮 / 些 / 只 stand. `?` and `*…*` where we guess. The פירוק equals the line (each item: graph, our Hebrew, sometimes a gloss).
Where a note says "וָאנג יִי", "הונג שִׁינְג־דְזוּ" or "ג׳וּ שִׁי", check it against `lines`, `hong`, `zhu`: he must really say it. A fact that no source on disk carries goes out, or is marked as the modern reading it is.
Then the old translation, where there is one (`old LS`, `old JG`, `old DZ`; print only what you need): where our line departs from it in sense, is ours defensible?

## Pass 2: consistency (a separate reading)
One Hebrew per word and per string, in the text and across the five keys (`lexmap`, `grep`, `conc`; `renderings.md` §2–§6; the older corpus's renderings §5–§6, §8); repeated lines letter for letter (`verify` prints a note); names.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First only the `>` lines, without the Chinese: a word heard as another word (bare homographs!); "he", "she", "it", "you" without an owner; an imperative that reads as a past; an order of words that no Hebrew ear follows; what sounds bureaucratic, slangy or modern; biblical idiom that the Chinese lacks; a jump of register. It is poetry: terse, but it must be heard.
Then headings, introductions (`translation--intro*.rtl.md`), notes, footnotes: what the lines do not carry; Qu Yuan's life, "shamans", the sexes of the Nine Songs told as facts; reserved words in our own prose; wrong tags; a parallel that our own Hebrew made.

Fix what you find in place (exact edits; the line and its פירוק together; a repeated string in every copy or in none). Where you are not sure, leave the line, add `?` or a short note, and list it. The rows of `renderings.md` are drafts too: argue against them if the Chinese does, and apply nothing across keys that are not yours: list it.

## Deliver
- `verify <KEY>` and `python3 -I ../tools/check_bible_quotes.py <your files>`: 0 problems, but for gates you report. `[היתר: <word>]` in a bullet exempts a line, with its reason.
- `<project folder>/review-<KEY>.md` (English): was pass 0 blind, and for which lines not; the number of `>` lines changed **per pass**; the notable changes (`label: before → after`, why), at most twenty; open points; renderings that need a change; **every changed label**; the words heard as other words (bare form → what it was heard as).
- Report in under 300 words, with **the commonest slips** (they go to the next reviewer).

## The commonest slips so far
From the last runs: bare forms heard as other words; small additions without `( )`; a particle of emphasis dropped; one lemma in two Hebrew words; the subject and the object exchanged; a question told as a statement; notes, headings and introductions that say more than the lines or supply a motive.
**R1 (LS; 58 of 376 lines: blind reading 4, fidelity 20, consistency 3, the Hebrew 31):** bare forms heard as other words (`חשים` "feel", `עלה ורד` "a rose leaf", `על פי המצוק` "according to", `הרצתי` "I lectured", `הרכב` "the vehicle", `לצידה` "to her side", `ירד` for a future); small additions without `( )` (`אנשים`, `עלי`, `כל סדר`); a particle tied to the wrong word (固, 又) or dropped; one 不 that governs two verbs; a commentator's reading set into the line, or told as a fact in a note; a wrong attribution or cross-reference.
**R2 (TW; 144 of 373 lines: fidelity 119, consistency 13, the Hebrew 17):** a commentator's or a modern reading set into the line as a fact; notes that credit a commentator with what he does not say; an actor, a "why" or a "them" added without `( )`; 卒 as "suddenly" (it is "in the end"); an echo of Genesis that only the Hebrew had made; bare forms: `לנו` ("to us"), `חברו`, `היכן אין מתים`, `לא ניצל`, `מזהירים`, `קורא` ("reads").
**R3 (JG 47 of 255, ZH 48 of 172, DZ 17 of 133: fidelity 46, consistency 13, the Hebrew 53):** a word of kind or place added without `( )`; a comparison that reads the other way round (`אין שמח מ…`); the commentator's sense in the line; bare forms: `הכינו` (we beat a drum: "they prepared"), `הימים` ("the days"), `אהה`, `לב הולם`, `אקלע`, `סטיו`, `שלדגים`, `אודם`, `רגלים`, `הכו`, `עליהם`, `קיטור`.
