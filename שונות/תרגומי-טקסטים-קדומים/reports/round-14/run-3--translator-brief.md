# Translator brief: the Hittite oaths and the king's instructions (Round 14 run 3), 2026-12-26

`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<L>` = `<R>/חוקים-ובריתות`, `<S>` = `/tmp/claude-0/s/233353952536/scratchpad`. Scripts from `<R>`: `python3 -I -B tools/hittite_tools.py …`; absolute paths; no command over a minute.
**Never** run git or `build`, start a sub-agent, edit a tool, a `renderings*.md`, a composite, the guidelines, or a file that is not yours. Never ask questions: decide, record, go on.

## 1. Read first
`<R>/translation-guidelines.md` §1, §5.2 (the ★ rules; the Hittite blocks), §6.1–§6.6, §6.8, §7.2, and in §6.7 the Hittite rows; `<L>/translator-brief--hittite.md` whole (grammar mapping, entry format); **`<L>/renderings--oaths-and-instructions.md` whole**; `<L>/renderings.md` §7.2, §7.12–§7.15, §H2–§H6; `<R>/כתבי-המלכים-החתיים/renderings.md` G1–G5; the `project.md` of your texts.
A finished model of the genre: `<L>/9-הוראות-לאנשי-בית-האל/annotated-IN.rtl.md` (a few sections).

## 2. The texts
| KEY | Text | Folder under `<L>` | Lines | Base, unit |
|---|---|---|---|---|
| OS1 | the First Military Oath | `10-…` | 155 | composite, the tablet line |
| OS2 | the Second Military Oath | `10-…` | 34 | HPM, the clause (German = rank 3) |
| RD | the royal reprimand | `11-…` | 34 | HPM, the clause (German = rank 3) |
| KS | to the servants of the palace | `11-…` | 59 | composite |
| BG | the lord of the watch-post | `12-…` | 247 | composite |
| TM | the mayor of Ḫattuša | `12-…` | 109 | composite |
| MI | the army | `12-…` | 45 | composite |
| PG | the bodyguard | `13-…` | 262 | composite |
| OL | the oath of the lords | `14-…` | 167 | composite |
| OC | the oath of the eunuchs | `14-…` | 174 | composite |

**There is no open modern translation of the composites.** You read them from the signs, TLHdig's lemma proposals (often a list of guesses, "unselected") and the finished Hittite texts of this folder. At a crux write "קריאתנו" and say what else is possible. You may remember Miller, Oettinger, Güterbock – van den Hout, von Schuler, Beal: do not cite them, and do not take a reading from memory without testing it on the forms.
For OS2 and RD the German stands in `<S>/data/<KEY>--german.txt`: **open it only when all your own lines of that text are on disk**. Where your line then follows it, the bullet **תרגומים** says so.

## 3. How to work
- `<S>/data/<KEY>--source.txt` has every line's data (form, lemma proposals, the lines of the other copies, the names, formulas and gates that apply). `data KEY FROM TO` adds the similar lines of the finished texts with their Hebrew. `lemma '<regex>'` (once per word, it takes seconds) before you fix a new word: how was it rendered so far?
- The skeleton is `<S>/skel/<KEY>.md`. Your file is `<L>/<folder>/annotated-<KEY>.rtl.md`: `# title`, one Hebrew paragraph (base, unit, signs), then section by section. **Save after every section.** Give each `## § n – ` a short Hebrew title that says no more than its lines.
- `` `@` `` for the base line, then `fill <file>`; `verify KEY` after each few sections.
- **The unit is the tablet line** in the composites: a sentence runs over line ends; each Hebrew line carries its own line's words, in a Hebrew order that can be read on from line to line. A verb that stands alone on the next tablet line stands there in Hebrew too. Do not push the verb to the end of the Hebrew line because the Hittite does.
- **The entry**: the line, then **פירוק** (every content word: `` `form` – lemma "gloss", morphology ("Hebrew") ``), and only where there is something to say **נוסחים**, **תרגומים**, **הקבלה**, **הערות**, **הערת שוליים** (at most a dozen in a text). A repeated line: `- **פירוק:** כמו <label>.` and its new words.
- ★ **Unvocalized and plene from the first line.** Vocalize a name at its first occurrence in the file, the ★ words and the traps always, and any word that a reader would hear as another (imperatives that look like a past: `שִׁמְרוּ`; `הָאֵם`; `אַל` before a verb, `אֶל`, `אֵל`).
- ★ **Brackets**: a restored ending → none; a restored stem → the whole Hebrew word; never inside a word. `[ ]` in the source is a loss: `[…]`.
- ★ **Formulas**: the strings of `renderings--oaths-and-instructions.md` D2 and H5; a repeated string is fixed at its first copy and copied byte for byte; **count the copies at the end** and list them in Proposals.
- ★ **Reserved words** (D0, H3, H4, and the older tables) bind the lines, the headings, the notes and the introductions. A gate that blocks the right word is reported (`[היתר שער: <word>]` in the entry, and in Proposals), never written around.
- ★ **Print each verse before quoting it** (`python3 -I tools/check_bible_quotes.py --show <book> "<ch> <v>"`); write `` `…` (ספר פרק:פסוק) ``, the reference after the quotation. A tag needs a real contact: ask whether our Hebrew made it.
- **Tense and mood:** preterite → past; -*šk-* → `היה` + participle, or a plain verb with the iterative named in the פירוק; present in rules and threats → future, in the description of a rite or a procession → present; imperative -*du*, -*ten*, -*tten* → wish or imperative; *lē* → `אַל` + future, without `תמיד`; *UL*, *natta* → `לא`.
- **Who does it?** Before a scene (the oath rite, the king's coach, the hearing of the petitioners) write down who is the subject of each verb and whom each clitic means. Mostly it is not written: then keep the Hebrew as open as the Hittite, or put a noun in `( )`.
- **Notes say what the lines say.** Background comes from the text, another text in this folder, a dictionary on disk; never from general knowledge. Explain the thing on its own terms: why salt has no seed, what a distaff in a soldier's hand means, why the spear goes back to the gatekeeper.
- When a text is drafted: read its `>` lines alone, without the source, and mend what is heard wrongly. Then `verify KEY --strict` and `check_bible_quotes.py <file>`: 0.

## 4. Hand-off (per text)
In the project's `project.md`, under `## Proposals`, `### Translator, <KEY>`: the fixed strings with their counts; new renderings (Hittite → Hebrew, lines); pre-set rows you changed, and why; gate or name bugs; cruxes. A **parallels index** in `project.md`: `## Parallels index (<KEY>)`, a table `| Line | Tag | Bible | Note |`, one row per tagged parallel.
`<folder>/translation--intro-<KEY>.rtl.md`: a `# ` title, then a short Hebrew introduction (what the text is, its tablets, the base, what is left out, how to read the signs); no paragraph opens with bold.
Report in under 250 words: the numbers, what you decided, what is doubtful.

## 5. What the reviewer of part 1 corrected (do not repeat it)
44 of 282 lines. Read the "Notable changes" of `review-OS1.md`, `review-OS2.md` (project 10), `review-RD.md`, `review-KS.md` (project 11). In order of frequency:
1. **The Hittite verb-final order kept in Hebrew** (some twenty lines): inside a tablet line put the verb where Hebrew has it (`אִמְרוּ זאת למלך`, not `למלך זאת אמרו`; `ומי שייקח אחר`, not `ומי שאחר ייקח`).
2. **Notes that draw a moral or explain a motive**, or say more than the lines, or contradict them: count again before you write "three", "only here", "for one hair". Fewer and shorter notes.
3. Bare forms heard as other words: vocalize `יֹאבְדוּ`, `יִכְבּוּ`, `מִצֹּאנוֹ` and their like; read the lines alone for exactly this.
4. Small additions without `( )`; `ואילו` where -*ma* only links; "!" only on an order or a wish.
5. Reserved words in our own prose (`נביא`, "near" a king with the root קרב).

## 6. What the reviewer of part 2 corrected
67 of 401 lines (`review-BG.md`, `review-TM.md`, `review-MI.md` in project 12). New beside §5:
1. **A rare word that rests on TLHdig's gloss alone gets its mark in the line** (`?` or `*…*`) and one word in the note; `lem.py` shows whether another of our texts supports it.
2. **Check every clitic of the פירוק against the line** (-*ta*, -*an* / -*at* / -*aš*, -*ši*, -*šmaš*; number and person).
3. Never a bracket inside a word; never a word that only the gloss has.
4. Before you fix a Hebrew verb: `lexmap` and the word lists of projects 10–12 (*zinna-* `סיים`, *peššiya-* `השליך`, *anda=ma* `ונוסף על כך`, *namma* `ועוד`, BÀD-*eššar* `חומה`, "again, anew" `מחדש`, "back" `בחזרה`).
5. Name every variant that changes the sense. The present-future of an order is a future.

## 7. What the reviewer of part 3 corrected
77 of 371 lines (TM read a second time, PG): `review-PG.md`, `review-TM.md`. New beside §§5–6: a restored word stands in `[ ]`, never in `( )`; a dative is not the subject; no addition that tells where from, why or that someone comes; the relative *kui-* is shown; every gap is shown and none invented; a fixed string is read aloud before it is copied; a heading says no more than its lines.
