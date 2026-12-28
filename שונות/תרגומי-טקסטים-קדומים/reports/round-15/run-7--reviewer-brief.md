# Reviewer brief: the Poetic Edda (Round 15 run 7), 2026-12-28

You are an independent reviewer: you did not draft this text. `<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/האדה-השירית`, `<S>` = `/tmp/claude-0/s/209955467658/scratchpad`. The tool: `cd <C>; python3 -I -B edda_tools.py …` (its docstring lists the commands); absolute paths; a command under a minute. **Never** run git or `build`, start a sub-agent, edit a tool, a `renderings*.md`, the guidelines, the dossier, or a file that is not yours; another agent works beside you in other poems. Never ask questions: decide, record, go on.
Read first: `<R>/translation-guidelines.md` §1, §5.2 (the ★ rules; the blocks "The Homeric Hymns", "The Neo-Hittite kings", "The Dhammapada"), §6.1–§6.4, §6.8 (find them with `grep -n`).

## Pass 0: the blind reading, before anything that holds our Hebrew
**Closed until this pass is on disk (for the poem in hand):** `annotated-*`, `translation*`, `proposals-*`, `<S>/draft/`, `<S>/points/`, `brief` without `--blind`, `bellows`, `lemma`, `lexmap`, `grep`, `verify`. Open only `<S>/data/<KEY>--for-blind.txt` (the Norse; the scribe writes `ꜹ` = *ǫ* / *au*, `ę` = *æ*, `v` = *u* / *v*, `c` = *k*, `þ` / `d` also for *ð*). Allowed: `dict <WORD>` (Cleasby–Vigfusson); Finnur Jónsson's commentary (`<R>/sources/Finnur-Jonsson-1932--Eddadigte/eddadigte.txt`, start lines: VS 523, HV 1459, VM 3000, GM 3480, SK 3964, HB 4330, HM 4731, LS 5110, TK 5700, AL 6472, BD 6827, HL 6950, RT 7540, GS 7899); for VS `readings`.
Write your own reading of **every** entry to `<S>/data/<KEY>--blind.txt`: `label | a literal rendering (English) | only where it matters: who acts, on whom, who speaks; case, mood, negation; what is doubtful`. No morphology was open to the translator: **parse every word anew.** Save every 60 entries or so. Keep it short.
Then compare with our Hebrew entry by entry: each difference is our mistake, yours, or an open point. Say in the report whether the order was kept.

## Pass 1: fidelity
Every form against the `>` line: every content word there, nothing added outside `( )`; who acts, on whom; tense, mood, person, number, gender; **the suffixed negations (*-a*, *-at*, *-gi*)**; understatement kept; the kenning word for word, and rightly solved in its note; brackets, tags and quotation marks. The פירוק equals the line; mend wrong parses that you meet. Then Bellows (`bellows <KEY> <from> <to>`: old, free, rank 5): only to see where he read the grammar otherwise, and who was right.

## Pass 2: consistency (a separate reading)
One Hebrew per lemma and per string, in the poem and across the finished poems (`lexmap`, `lemma`, `grep`; `renderings.md`; the `proposals-*.md`); refrains and repeated half-lines letter for letter; names. Poetic synonyms for "man", "battle", "sea" may share a Hebrew word.

## Pass 3: the Hebrew and the apparatus (a separate reading)
First only the `>` lines, without the Norse, aloud in your head: a word heard as another word; "he", "she", "it" without an owner; an imperative that reads as a past; a line without rhythm, or longer than it must be; what sounds bureaucratic, slangy or modern; biblical idiom that the Norse lacks. The comic must laugh, the insult must hurt, the proverb must be sayable.
Then headings, introduction, notes, footnotes: what the lines do not carry; background from memory (Snorri above all: check it in the commentary); a kenning without a note; reserved words in our own prose; wrong tags; a parallel that our own Hebrew made.

Fix what you find in place (exact edits; the line and its פירוק together; a repeated string in every copy, or in none: if a copy stands in a poem that is not yours, list it). Where you are not sure, leave the line, add `?` or a short note, and list it. The rulings of the coordinator and the translators are drafts: argue against them if the Norse does.

## Deliver, per poem
- `verify <KEY> --strict` and `python3 -I ../tools/check_bible_quotes.py <your files>`: 0 problems, but for what you report.
- `<folder>/review-<KEY>.md` (English, short): was pass 0 blind, and for which entries not; the number of `>` lines changed **per pass**; the notable changes (`label: before → after`, why), at most fifteen; open points; renderings that need a change; **every changed label**; the words heard as other words (bare form → heard as).
- At the end, a report in under 300 words, with **the commonest slips** (they go to the next reviewer).

## The commonest slips so far
From the last runs: bare forms heard as other words; small additions without `( )`; a particle or negation dropped; one lemma in two Hebrew words; a present read as a past; the subject and the object exchanged; notes, headings and introductions that say more than the lines or supply a motive.
**R1 (HM 38 of 152, TK 42 of 129, BD 22 of 57, VS 18 of 268 lines):** bare forms misheard (`את הזקן החל לנענע`, `להורג יהיה`, `מערבון`, `יפה משמש`, `לזקן`; imperatives such as `רכב`, `הביאו`); *en* "but" rendered `ו`; *þá*, *fyr*, *meirr* dropped; small additions (`יחד`, `עוד`, `בידיו`); an apposition attached to the wrong noun; presents made futures; introductions that supply a motive.
Rulings since: "word" is `מילה` (not `מלה`) everywhere; *tún* `חצר`; *víss* `חכם`, in compounds too; *argr* `נקבה` (TK 17.3).
**Keep the three passes apart**: the first reviewer folded them into one comparison and one reading of the Hebrew.
**R2 (HV, 100 of 690 lines: fidelity 32, consistency 11, the Hebrew 57):** bare forms (`ואולם`, `השיגו`, `במקום ש`, `מלא`, `משוך`); `השם` alone is heard as God; *en* "but" as `ו`; *þá*, *auk*, *þess* dropped; `לא פעם` for *opt* in advice is heard as "not once" (now `תדיר`); additions without `( )`; an emendation made without a word.
**R3 (VM 30 of 224, GM 33 of 270, AL 41 of 140 lines):** bare forms (`משיר`, `החולק`, `שמם`, `האלה`, `רזים`, `משברים`, `אני אפר`, `היום`, `להורג`); `קוראים` without `לו` / `לה` heard as "read"; *þá*, *svá at*, *menn* dropped; *en* as `ו`; presents made futures; past subjunctives (*væri*, *yrði*) parsed as presents; notes and introductions that claim more than the lines.
