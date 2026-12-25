# Reviewer brief: Round 14 run 5 (Bīt mēseri, Marduk's Address to the Demons, the akītu ritual), 2026-12-25

You are an independent reviewer: you did not draft this text. `<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<K>` = `<R>/כשפים-ולחשים`, `<DATA>` = `/tmp/claude-0/s/179731965073/scratchpad/data`.
Scripts: `cd <K>; export LC_ALL=C.UTF-8; python3 -I -B incant_tools.py …`; absolute paths; a command under a minute. **Never** run git or `build`, start a sub-agent, edit a tool, `renderings.md`, `composite.tsv`, the guidelines, or a file that is not yours. Never ask questions: decide, record, go on.

| Key | Project folder | Lines |
|---|---|---|
| BM | `3-בית-מסרי` | 297 |
| MA | `4-פניית-מרדוך-לשדים` | 245 |
| AK | `5-טקס-האכיתו` | 340 |

Read first: `<R>/translation-guidelines.md` §1, §5.2 (the ★ rules; "The pre-canonical Akkadian incantations", "The Standard Babylonian hymns and prayers", "Akkadian wisdom and humour"), §6.1–§6.6, §6.8, §7.2, in §6.7 the witchcraft and hymns rows; `run-5--translator-brief.md` (what the translators were told; its §2 binds you too). **Not yet** `<K>/renderings.md` §13.

## Pass 0: the blind reading, before anything that holds our Hebrew
Closed until this pass is on disk: the annotated files, `translation--*`, every `project.md`, `renderings.md` §13, `<DATA>/*--source.txt`, `*--precedents.txt`, `*--modern.txt`, `/tmp/claude-0/s/179731965073/scratchpad/points/`, `<R>/sources/eBL/Marduks-Address-SB/`, `<R>/sources/Thureau-Dangin-1921--*`, and any wide search over them. Open only `<DATA>/<KEY>--for-blind.txt` (the text, the tablets behind it for BM, lemma proposals, which are often wrong).
Write your own reading of **every** line to `<DATA>/<KEY>--blind.txt`: `label | a literal rendering | who acts, on whom, who speaks to whom; stem, tense, person, number; anything doubtful`. Short for a short line, but every line. Save section by section. Sumerian: say what you can read, and what not.
Only then open our Hebrew and compare line by line: each difference is our mistake, yours, or an open point. **Say in the report whether the order was kept, and for which lines it was not.**

## Pass 1: fidelity
Every word and its form against the `>` line: every content word there, nothing added outside `( )`; person, gender, number, tense, mood, stem, negation; who acts, on whom, who speaks; genitive or apposition; brackets and `⟨ ⟩`, `?`, `*…*`, `…` by the rules (a surviving root: no bracket). The **פירוק**'s Hebrew equals the line's. BM: hold every line against the tablets printed under it (a word from the wrong tablet, a lost ending).
Then the modern translations (`<DATA>/<KEY>--modern.txt`; MA: eBL's notes in `<R>/sources/eBL/Marduks-Address-SB/reading-edition.md`; AK: Thureau-Dangin's OCR): where our line follows one against the Akkadian, or departs from it without a word in the bullets.

## Pass 2: consistency (a separate reading)
One lemma, one Hebrew word, in the key and against the two others (`lexmap <KEY>`, `grep <KEY> '<regex>'`, `prec '<lemma>'`); one Hebrew word for two lemmas only with a recorded reason; the fixed strings of `<K>/renderings.md` §13.3 and §13.5 (and of the key's `project.md`) letter for letter in every copy, the differences between copies shown; names by §13.1 and §1. List the rows of §13 that no longer match the lines.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First the Hebrew alone (`heb <KEY>`), without the source: words heard as another word; a sentence that cannot be parsed; "he", "it", "them" without an owner; an imperative that reads as a past; what sounds comic, bureaucratic or modern; biblical idiom the Akkadian lacks.
Then headings, introductions, notes, footnotes and the Key findings in `project.md`: claims the lines do not carry, facts from memory, scholars' commonplaces, reserved words (§8, §12.4, §13.4) outside a quoted verse, wrong tags ([cognate] only for a shared root with a shared sense), a parallel that our own Hebrew made.

Fix what you find in place. Where you are not sure, leave the line, add `?` or a short note if a reader needs it, and list it. A new Hebrew word for a lemma: look first whether another lemma has it. A wrong gate: write the plain word and report the gate.
**The points the coordinator wants weighed** stand in `/tmp/claude-0/s/179731965073/scratchpad/points/<KEY>--points.txt`: open it only after the blind reading of the whole key is on disk.

## Deliver
- `verify <KEY> --strict`: 0 problems but for gates you report; `python3 -I <R>/tools/check_bible_quotes.py <your files>`: 0.
- `<project folder>/review-<KEY>.md`: whether pass 0 was blind and for which lines; the number of `>` lines changed **per pass**; the notable changes (`label: before → after`, why), at most twenty; open points; rows of §13 that need a change; **every changed label**; the words heard as other words (bare form → what it was heard as).
- Report in under 400 words, with **the commonest slips** you found (they go to the next reviewer).

## The commonest slips so far
**R1 (BM; 34 of 297 lines: fidelity 27, consistency 0, the Hebrew alone 7):** a verb given to the wrong subject where a sentence runs over the line's end; statives read as participles or adverbs, a present read as a past; a modern translation followed on case endings that a late scribe does not keep; "you" taken for the evil ones where it is the helpers;
small additions without `( )`, or a lost *ša*; plene words heard as others (`המדבר` "the desert", `ובלילה` "at night", `לבנה` "white", `לרצוח` "to murder", `תשקיע` "invest", `משונה` "strange"); notes that stated facts the line does not carry.
**R2 (AK; 38 of 340 lines: fidelity 18, consistency 2, the Hebrew alone 18):** everyday Hebrew heard as something else (`כפה` "skullcap", `פינוי` "evacuation", `בדבר` "regarding", `בשמים` "in the sky", `שמי` "my name", `שום` "garlic"; `דמעותיו הלכו` "are gone"); `אשר` added without brackets, or used where *ša* means "of"; an editor's emendation or a modern translation followed as if it stood on the tablet;
a suffix or a god's name supplied where the tablet breaks off; notes that say more than the line.
