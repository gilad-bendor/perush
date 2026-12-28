# Reviewer brief: the Hittite kings speak (II) (Round 16 run 4), 2026-12-28

You are an independent reviewer: you did not draft this text. `<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/כתבי-המלכים-החתיים`, `<S>` = `/tmp/claude-0/s/816905761637/scratchpad`.
Scripts from `<R>`: `python3 -I -B tools/hittite_tools.py …`; absolute paths; a command under a minute. **Never** run git or `build`, start a sub-agent, edit a tool, a `renderings*.md`, a composite, the guidelines, or a file that is not yours. Never ask questions: decide, record, go on. You have some 35 minutes: save as you go.

| KEY | Text | Project | Entries | Base |
|---|---|---|---|---|
| TY | Muršili II, the Ten-Year Annals (CTH 61.I) | `5-…` | 286 | our composite; unit = tablet line; no open modern translation |
| TW | Muršili II against the Tawananna (CTH 70) | `6-…` | 171 | the same |
| SP | the ritual after his lost speech (CTH 486) | `6-…` | 79 | HPM; unit = clause; German = rank 3 |
| DS | the Deeds of Šuppiluliuma, five passages (CTH 40) | `7-…` | 378 | our composite; unit = tablet line; no open modern translation |

Read first: `<R>/translation-guidelines.md` §1, §5.2 (only the ★ rules and the blocks headed "Hittite", "The writings of the Hittite kings"), §6.1–§6.4, §6.8, §7.2 (use line ranges: the file is long); `<R>/חוקים-ובריתות/translator-brief--hittite.md` §2.

## Pass 0: the blind reading, before anything that holds our Hebrew
**Closed until this pass is on disk:** `annotated-*`, `translation*`, every `project.md`, `parallels-index.md`, every `renderings*.md`, `translator-brief--kings.md`, `<S>/w/`, `<S>/points/`, `<S>/data/*--modern.txt`, `data` without `--blind`, and any search over them. Open only `<S>/data/<KEY>--for-blind.txt` (the line, TLHdig's lemma proposals, often a list of guesses, the copies, and a note that names each restoration).
Write your own reading of **every** line to `<S>/data/<KEY>--blind.txt`: `label | a literal rendering (English) | who acts, on whom, who speaks; tense, mood, number; what is doubtful`. Section by section, saved. Repeated formulas may be `= label`.
Then compare with our Hebrew, line by line: each difference is our mistake, yours, or an open point. Say in the report whether the order was kept.

## Pass 1: fidelity
Every form against the `>` line: every content word there **in its own line**, nothing added outside `( )`; who acts, on whom; voice, tense, mood, person, number; negation; the clitics; irrealis *man*; iteratives; brackets by the rule (a surviving stem: no bracket; never inside a word; `[ ]` = lost in every copy), a gap where the source has none or none where it has one; `?` and `*…*` where we guess. The composite itself: does a restoration (its `note`) deserve its place? The פירוק's lemma, gloss, morphology and Hebrew are right and equal the line's: the bullets were assembled by script from a lexicon, so look above all for a wrong homograph (*eš-* "sit" / "be", *dai-* / *dā-*, *pai-* "go" / "give") and a Hebrew word beside the wrong form.
For SP then `<S>/data/SP--modern.txt`: where our line follows it against the Hittite, or departs from it without a word.

## Pass 2: consistency (a separate reading)
Read `<C>/renderings.md` (G0–G7, H3–H6) now. One Hebrew per lemma and per string, in the text, across TY, TW, SP, DS and against the corpus: `lexmap '<lemma regex>'`, `lemma '<regex>'`, `grep '<Hebrew regex>'`. The war formulas of TY letter for letter in every copy; names; rows that no longer match the lines.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First only the `>` lines, without the source: a word heard as another word; "he", "it", "them" without an owner; an imperative that reads as a past; an object or a verb out of place; what sounds comic, bureaucratic or modern; biblical idiom the Hittite lacks.
Then headings, introduction (`translation--intro-<KEY>.rtl.md`), notes, footnotes: what the lines do not carry, background from memory, reserved words (renderings §H3) in our own prose outside a quoted verse, wrong tags ([cognate] only through a name or an Akkadian word), a parallel that our own Hebrew made. **What the literature says and the tablet may not** ("meteorite" for *kalmišana-*, "stroke", "aphasia", "eclipse", "Tutankhamun", "Akhenaten", "Ankhesenamun"): line and heading say what the tablet says; one note may name the readings as the literature's.

Fix what you find in place (exact edits; the line and its פירוק together; a repeated string in every copy, or in none). Where you are not sure, leave the line, add `?` or a short note, and list it. The coordinator was also the translator here: his rulings are drafts, argue against them if the tablet does.
**His points** stand in `<S>/points/<KEY>--points.txt`: open them only after your blind reading of the whole text is on disk. They are guesses.

## Deliver
- `verify <KEY> --strict` and `python3 -I tools/check_bible_quotes.py <your files>`: 0 problems, but for gates you report (`build` will be run by the coordinator, so a "translation != annotated" message is expected).
- `<project folder>/review-<KEY>.md` (English): was pass 0 blind, and for which lines not; the number of `>` lines changed **per pass**; the notable changes (`label: before → after`, why), at most twenty; open points; renderings that need a change; **every changed label**; the words heard as other words (bare form → what it was heard as).
- Report in under 350 words, with **the commonest slips** (they go to the next reviewer).

## The commonest slips so far
From the last Hittite runs: the verb at the end for no reason; notes that draw a moral, explain a motive or say more than the lines; bare forms heard as other words; small additions without `( )`; `ואילו` for every -*ma*; a present read as a past; a clitic missing or wrong; an iterative stem missed; *=za* as a bare `לה`; a dative read as the subject; *-anza* taken as a subject or missed as one; brackets inside a word; one lemma in two Hebrew words; objects before their nouns for no reason; a guess without an asterisk; `ועוד` for "no more"; introductions that give an act to the wrong person or speak of what is lost as if it had never been there.
**R1 (TY; 68 of 286 lines: fidelity 62, consistency 2, the Hebrew 4):** *namma* + UL is "no more" (`לא … עוד`), and *namma* after a "when" clause opens the main clause (`אז`, not `ועוד:`); a participle + *ḫark-* is a perfect, not a continuous past; brackets inside a word or round a word of which a sign survives; words restored that the composite does not have; -*pat* dropped; a present read as a past; a common-gender -*aš* given to a land; bare `ואדוני` ("and my lord"), `ירא`, `בנהר`; the supine's *dāer* is *dai-*, not *dā-*; notes and introduction with motives and titles that the lines do not have.
**R2 (TW, SP; 44 of 171 and 15 of 79 lines: fidelity 45, consistency 4, the Hebrew 10):** a small word missing ("them", "to him", *kuitki*, *awan katta*); brackets round words of which signs survive, and lost words without brackets; our own `אשר` or a second `לא` without `( )`; two Hittite words in one Hebrew word; `לחגי`, `החזיקו`, `מאז` heard as others; headings that "quote" words the lines do not have; an introduction that contradicts its line.
**R3 (DS; 121 of 378 lines: fidelity 95, consistency 15, the Hebrew 11):** *namma* again ("not yet" for "no more", "moreover" for "again"); who acts on whom; small words missing ("his", "from me", *kuwapi*, -*pat*); `(ו)` where -*a* / -*ya* is written; *dai-* read as *dā-*; an active read as a passive; `הדביק` heard as "glued"; headings that call a prince king.
