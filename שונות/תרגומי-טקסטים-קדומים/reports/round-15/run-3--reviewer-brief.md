# Reviewer brief: the Zhuangzi, the Inner Chapters (Round 15 run 3), 2026-12-28

You are an independent reviewer: you did not draft this text. `<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/חכמי-סין-העתיקה`, `<P>` = `<C>/1-הפרקים-הפנימיים-של-גואנג-דזה`, `<S>` = `/tmp/claude-0/s/288159744066/scratchpad`. The tool: `cd <C>; python3 -I -B masters_tools.py …` (its docstring is the manual); absolute paths; a command under a minute.
**Never** run git, `convert`, `compile` or `build`, start a sub-agent, edit the tool, `renderings.md`, the guidelines, or a chapter that is not yours. Never ask questions: decide, record, go on. No model name, no attribution to yourself in the files.
Read first: `<R>/translation-guidelines.md` §1, §5.2 (the ★ rules; the blocks "The Zhouyi and the Western Zhou bronzes", "The Songs of the South"), §6.1, §6.2, §6.4, §6.8; `<R>/סין-של-תקופת-הברונזה/renderings.md` §1 (grammar) only.

## Pass 0: the blind reading, before anything that holds our Hebrew
**Closed until this pass is on disk:** everything in `<C>` but the tool's commands named here (so: `annotated-*`, `translation*`, `renderings.md`, `project.md`, `corpus.md`, `parallels-index.md`), `<S>/draft`, `<S>/points`, `<R>/reports/round-15/` but this file, and every translation (`modern`, `<R>/sources/Eno-2019…`, `Mair-1994…`, `Giles-1889…`).
Allowed: `text KEY [FROM [TO]]` (the Chinese and the variants), `lines` (with Unihan's glosses), `comm KEY FROM [TO] [guo|cheng|lin]` (the old commentaries; `guo` also has Lu Deming's glosses after ○), `conc REGEX --blind`.
Write your own reading of **every** line to `<S>/blind/<KEY>.txt`: `label | a literal rendering (English) | only where it matters: who speaks, who acts, on whom; what is doubtful`. Section by section, saved as you go. Keep it short.
Then compare with our Hebrew line by line: each difference is our mistake, yours, or an open point. Say in the report whether the order was kept.

## Pass 1: fidelity
Every graph against the `>` line: every content word there, nothing added outside `( )`; every negation; **who speaks and where a speech begins and ends** (the Chinese often leaves the speaker out); question or statement; an "I", "you", "he" that the Chinese leaves open. In the arguments: does the line say exactly this step, no more and no less? An argument that breaks off stays broken; a joke stays a joke; a commentator's answer never stands in a line.
`?` and `*…*` where we guess. The פירוק equals the line (each item: graph, our Hebrew, sometimes a gloss).
Where a note names a commentator (גוו שׁיאנג, לו דה־מינג and those he quotes, צ׳נג, לין שׁי־יי), check it with `comm`: he must really say it. A fact that no source on disk carries goes out, or is marked as the modern reading it is.
Then `modern KEY FROM TO [eno|mair|giles]` (rank 3): where our line departs in sense, is ours defensible? Do not copy.

## Pass 2: consistency (a separate reading)
One Hebrew per word and per string, in the text and across the seven keys (`lexmap`, `grep`, `conc`; `renderings.md` §2–§3); repeated lines letter for letter (`verify` prints a note); names.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First only the `>` lines, without the Chinese: a word heard as another word (bare homographs!); "he", "it", "this" without an owner; an imperative that reads as a past; an order of words that no Hebrew ear follows; what sounds bureaucratic, slangy or like a self-help book; biblical idiom that the Chinese lacks; a jump of register. **The comic places must be funny, and the arguments must be followable aloud.**
Then headings, chapter introductions (`<P>/translation--intro-<KEY>.rtl.md`), notes, footnotes: what the lines do not carry; "Taoist" doctrine; what belongs to the later chapters; reserved words in our own prose; a parallel that our own Hebrew made (**הקבלה** bullets: is the contact real? is the tag right?).

Fix what you find in place in `<P>/annotated-<KEY>.rtl.md` (exact edits; the line and its פירוק together; a repeated string in every copy or in none). Where you are not sure, leave the line, add `?` or a short note, and list it. The rows of `renderings.md` are drafts too: argue against them if the Chinese does, and apply nothing in chapters that are not yours: list it.

## Deliver
- `verify <KEY>` and `python3 -I ../tools/check_bible_quotes.py <your files>`: 0 problems, but for gates you report. `[היתר: <word>]` in a bullet exempts a line, with its reason.
- `<P>/review-<KEY>.md` (English): was pass 0 blind, and for which lines not; the number of `>` lines changed **per pass**; the notable changes (`label: before → after`, why), at most twenty; open points; renderings that need a change; **every changed label**; the words heard as other words (bare form → what it was heard as).
- Report in under 300 words, with **the commonest slips** (they go to the next reviewer).

## The commonest slips so far
From the last runs: bare forms heard as other words; small additions without `( )`; a particle of emphasis dropped; one lemma in two Hebrew words; the subject and the object exchanged; a question told as a statement; a commentator's reading set into the line; notes, headings and introductions that say more than the lines.

**From R1 (ZZ1, ZZ2: 199 of 812 lines changed, most of them in pass 1; pass 2 found only three, so read for consistency in earnest):**
- Small additions: "only", "wholly", "from the start", an agent the Chinese does not name.
- Small words dropped: 去, 能, 始, 相, 大 / 小, 肯.
- 孰 "who" told as "why" or "how"; a comparative that the Hebrew turns round (`אין גדול מ…`).
- A note that credits a commentator with what another says; a fact in a note that no source on disk has.
- Heard as other words: `מילים` (miles / words), `הביצות` (marshes / eggs), `כפה`, `בערותם`, `משכן`, `מאין יש`, `אין־סוף`, `ערב`, `בגדה`, `כמו רוח`, `אתה` (with her / you).
- New rows in `renderings.md` §2 from this review: 寓, 達, 待, 成 / 虧 / 毀, 正, 天倪, 彈, 圖, 笑之. They bind your chapters too (after pass 0).

**From R2 (ZZ3, ZZ4, ZZ7: 219 of 812 lines changed):**
- 必, 唯, 殆, 蓋, 果 dropped or blurred ("of necessity" is not "always"; "only" carries a joke). "Why" told for "that it is so".
- A direction turned round (出於 "out of", not "out to"). 惡 "to hate" told as "bad".
- Eno's (modern) reading in the line where all the old commentators agree on another: the line follows them, the note names Eno.
- `נשען` used for words other than 待; `מגיע` for words other than 至.
- A commentator's gloss in the line ("small", "deep"); unsourced facts in notes.
- Heard as other words: `השם` (God), `שם` (there), `אחד את`, `ביצה`, `ולהבה`, `צומת`, `ערומים`, `הפיכה`, `הקרבה`, `כלה`, `נושא`, `היה ריק`, `פרחה רוחו`.
- Rows new in `renderings.md` §2: 順, 應, 機, 戒, 不肖, 恃, 必, 氏, 旬, 不祥, 名.
- `modern KEY … eno` prints only fragments and `mair` finds no chapters: after pass 0 read Eno and Giles from their own text files.
