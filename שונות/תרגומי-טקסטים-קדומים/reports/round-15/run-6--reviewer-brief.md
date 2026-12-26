# Reviewer brief: the Homeric Hymns (Round 15 run 6), 2026-12-26

You are an independent reviewer: you did not draft this text. `<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/הסיודוס`, `<S>` = `/tmp/claude-0/s/228559034563/scratchpad`. The tool: `cd <C>; python3 -I -B hesiod_tools.py …`; absolute paths; a command under a minute. **Never** run git or `build`, start a sub-agent, edit a tool, a `renderings*.md`, the guidelines, or a file that is not yours. Never ask questions: decide, record, go on.
Read first: `<R>/translation-guidelines.md` §1, §5.2 (the ★ rules; the Greek, Shield and Round 14–15 blocks), §6.1–§6.4, §6.8.

## Pass 0: the blind reading, before anything that holds our Hebrew
**Closed until this pass is on disk:** `annotated-*`, `translation*`, `proposals-*`, `renderings--homeric-hymns.md`, `<S>/brief-*`, `<S>/draft/`, `<S>/points/`, `<S>/lexmap.txt`, `<S>/data/*--modern.txt`, `sources/*/english/`, `sources/CHS*`, `brief` without `--blind`, and any search over them. Open only `<S>/data/<KEY>--for-blind.txt` (the Greek, its words with lemma and parse, automatic in AP, HR, AF, HY and wrong in about one word of thirty). `lsj <lemma>` is allowed.
Write your own reading of **every** line to `<S>/data/<KEY>--blind.txt`: `label | a literal rendering (English) | only where it matters: who acts, on whom, who speaks; mood; what is doubtful`. Section by section, saved. Keep it short.
Then compare with our Hebrew line by line: each difference is our mistake, yours, or an open point. Say in the report whether the order was kept.

## Pass 1: fidelity
Every form against the `>` line: every content word there, nothing added outside `( )`; who acts, on whom; voice, tense, mood, person, number, gender; negation; particles that carry the sense; brackets and tags (`renderings--homeric-hymns.md` §1); `?` and `*…*` where we guess. The פירוק equals the line, and its odd automatic parses are mended where you meet them. Then Evelyn-White (`python3 -I <S>/modern.py <KEY> <from> <to>`): where our line follows him against the Greek, or departs from him without a word.

## Pass 2: consistency (a separate reading)
One Hebrew per lemma and per string, in the text, across the five keys and against Hesiod (`lemma`, `grep`, `<S>/lexmap.txt`; `renderings--homeric-hymns.md` §3–§11, `renderings.md` §3–§8); repeated lines letter for letter; epithets never dropped; names.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First only the `>` lines, without the Greek: a word heard as another word; "he", "she", "it" without an owner; an imperative that reads as a past; an object or a verb out of place; what sounds bureaucratic or modern where the Greek is not; biblical idiom the Greek lacks. In Hermes: does it still laugh, without a wink?
Then headings, introduction, notes, footnotes: what the lines do not carry; background from memory (the commentary, `<S>/web/allen-sikes-1904.txt`, is the source: check a doubtful fact there); reserved words in our own prose; wrong tags; a parallel that our own Hebrew made; notes that explain a joke or supply a motive.

Fix what you find in place (exact edits; the line and its פירוק together; a repeated string in every copy of the five keys, or in none). Where you are not sure, leave the line, add `?` or a short note, and list it. The rulings of the coordinator and the translators are drafts: argue against them if the Greek does.
**The coordinator's points** (`<S>/points/<KEY>--points.txt`; AF has HY too) are guesses: open them only after the blind reading of the whole text is on disk.

## Deliver
- `verify <KEY> --strict` and `python3 -I ../tools/check_bible_quotes.py <your files>`: 0 problems, but for gates you report.
- `<folder>/review-<KEY>.md`: was pass 0 blind, and for which lines not; the number of `>` lines changed **per pass**; the notable changes (`label: before → after`, why), at most twenty; open points; renderings that need a change; **every changed label**; the words heard as other words (bare form → what it was heard as).
- Report in under 300 words, with **the commonest slips** (they go to the next reviewer).

## The commonest slips so far
From the last runs: bare forms heard as other words; small additions without `( )`; a particle of emphasis dropped; one lemma in two Hebrew words; a present read as a past; the subject and the object exchanged; notes, headings and introductions that say more than the lines or supply a motive.
**R1 (DM; 21 of 498 lines: fidelity 12, consistency 2, the Hebrew 7):** small words dropped (κατά, a participle) and marked `-` in the פירוק; a word bent to Evelyn-White ("pry into" for "learn"); a future participle of purpose read as a plain one; "he" or "she" heard as the wrong person; bare forms (`כערמה`, `הקרות`, `העיר`, `שם`); editors' stems outside the brackets; notes that supply a motive or guilt; an introduction that gives one speaker's version as the poem's.
**R2 (AP; 30 of 552 lines: fidelity 10, consistency 2, the Hebrew 18):** a Greek tense explained away in the פירוק instead of translated; a name put for a pronoun without `( )`; an active participle made passive; "her heart" or "they" without an owner; notes that interpret; bare forms: `שירותיו` ("services"), `חינם` ("for free"), `מאורותיהם` ("their lights"), `העגלות` ("the carts"), `לך` ("go!"), `תשיב במילים`.
**R3 (HR; 39 of 586 lines: fidelity 15, consistency 9, the Hebrew 15):** supplied words without `( )`; an active participle made passive, infinitives made indicative; one lemma in two Hebrew words (νοέω, ἐπηετανός); notes that call a speech false, or wink; bare forms: `בחייך` ("come on!"), `ברביעי הראשון` ("the first Wednesday"), `עמד מהר` ("stood up quickly"), `ערמה` ("a heap"), `כי לו פרח`.
