# Reviewer brief: Karkamiš and its neighbours (Round 15 run 1), 2026-12-26

You are an independent reviewer: you did not draft this text. `<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/כתבי-כרכמיש-ושכנותיה`, `<S>` = the scratch folder named in your prompt. The tool: `cd <C>; python3 -I -B luwian_tools.py …`; absolute paths; a command under a minute. **Never** run git or `build`, start a sub-agent, edit a tool, `renderings.md`, the guidelines, or a file that is not yours. Never ask questions: decide, record, go on.
Read first: `<R>/translation-guidelines.md` §1, §5.2 (the ★ rules; the Hittite kings, the kings of Akkade, Round 14–15), §6.1–§6.4, §6.8.

## Pass 0: the blind reading, before anything that holds our Hebrew
**Closed until this pass is on disk:** `annotated-*`, `translation*`, `proposals-*`, `renderings.md`, `corpus.md`, `<S>/draft/`, `<S>/points/`, `brief` without `--blind`, and any search over them. Open only `<S>/data/<KEY>--for-blind.txt` (the output of `brief <KEY> --blind`: the forms, eDiAna's lemma, gloss and parse, the like §§ by label). `lemma` prints Hebrew: closed too.
Write your own reading of **every** § to `<S>/data/<KEY>--blind.txt`: `§ | a literal rendering (English) | only where it matters: who acts, on whom, who speaks; mood; what is doubtful`. No translation from memory (Hawkins, the Phoenician of Karatepe). Then compare with our Hebrew § by §: each difference is our mistake, yours, or an open point. Say in the report whether the order was kept.

## Pass 1: fidelity
Every word against the `>` line: nothing dropped, nothing added outside `( )`; subject and object; each clitic pronoun; person, tense, mood; negation (`na` / `ni`); `-ha` and `-ba` shown; brackets and `*…*` by `renderings.md` §2; where the line knows more than eDiAna's glosses, ask where it knows it from. KT: the line follows copy 1, and words from copy 2 are marked.

## Pass 2: consistency (a separate reading)
One Hebrew per lemma and per formula, in the text and across the 26 (`lemma`, `lexmap`, `grep`; `renderings.md` §3, §4, §8); like §§ letter for letter where the Luwian is the same; the curses of KA, KB, KC, YA, MA, MC, HA, HB, HC side by side.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First only the `>` lines, without the Luwian: a word heard as another; "he", "him", "it" without an owner; an imperative that reads as a past; a curse whose condition never lands; what sounds bureaucratic. Then headings, introduction, notes, footnotes: what the lines do not carry; facts from memory; reserved words in our prose; wrong tags; a parallel that our own Hebrew made.

Fix what you find in place (exact edits; the line and its פירוק together; a repeated string in every copy, or in none). Where you are not sure, leave the line, add `?` or a short note, and list it. The rulings of the coordinator and the translator are drafts: argue against them if the Luwian does.
**The coordinator's points** (`<S>/points/<KEY>--points.txt`) are guesses: open them only after the blind reading of the whole text is on disk.

## Deliver
- `verify <KEY> --strict` and `python3 -I ../tools/check_bible_quotes.py <your files>`: 0 problems, but for gates you report.
- `<project>/review-<KEY>.md`: was pass 0 blind, and for which §§ not; the number of `>` lines changed **per pass**; the notable changes (`label: before → after`, why), at most twenty; open points; renderings that need a change; **every changed label**; words heard as other words (bare form → heard as).
- Report in under 300 words, with **the commonest slips** (they go to the next reviewer).

## The commonest slips so far (from the last runs)
Bare forms heard as other words; small additions without `( )`; a particle of emphasis dropped; one lemma in two Hebrew words; the subject and the object exchanged; a present read as a past; notes, headings and introductions that say more than the lines or supply a motive.
**R1 (KT, CN; 17 of 84 §§: fidelity 11, consistency 3, the Hebrew 3):** a `ו־` for the bare opener *-wa* / *a-*; `וגם` for one *-ha*; one lemma in two Hebrew words (*usnu-*, *haniyatta-*, *ta-*); a wish that sounds like a prediction (`אכן יהיה`); a verb of the curse used for another in a heading; notes that claim more than the lines.
**R1 (KA, KB, KC; 5 of 98 §§):** bare forms heard as imperatives (`עשו`, `ראה`) or as another word (`בפנים`); a dropped *-ha*; a sense guessed from a sign's number; notes too sure of a parse.
**R2 (KD, KE, SU, project 3; 37 of 247 §§: fidelity 17, consistency 8, the Hebrew 12):** bare forms misheard (`שמבנה`, `יושמו`, `ופסלי`, `כיסו`); a dropped *-ba*, *-ha* or dative; a genitive made of two datives, or a possessive the stone lacks; eDiAna's query not starred; notes and introductions that say more than the lines.
