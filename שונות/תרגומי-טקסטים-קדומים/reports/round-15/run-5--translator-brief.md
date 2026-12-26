# Translator brief: healing and purity among the Hittites (Round 15 run 5), 2026-12-26

`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/טקסים-חתיים`, `<S>` = `/tmp/claude-0/s/861325330667/scratchpad`. Scripts from `<R>`: `python3 -I -B tools/hittite_tools.py …`; absolute paths; no command over a minute.
**Never** run git or `build`, start a sub-agent, edit a tool, a `renderings*.md`, a composite, the guidelines, or a file that is not yours. Never ask questions: decide, record, go on. Put helper scripts into `<S>/work-<your part>/`.

## 1. Read first
`<R>/translation-guidelines.md` §1, §5.2 (the ★ rules; the Hittite blocks), §6.1–§6.4, §6.8, §7.2; `<R>/חוקים-ובריתות/translator-brief--hittite.md` whole (grammar mapping, entry format); **`<C>/renderings--healing-and-purity.md` whole**; `<C>/renderings--kingship-and-dead.md` K0–K5; `<C>/renderings.md` R1–R5. A model of the genre: `<C>/1-טקסי-השילוח-החתיים/annotated-AM.rtl.md`, a few sections.

## 2. The texts
| Part | KEY | Text | Folder under `<C>` | Lines | Base |
|---|---|---|---|---|---|
| 1 | MA1, MA2, MA3 | Maštigga against a family's quarrel, three versions (CTH 404.1.I–III) | `6-…` | 256, 215, 121 | HPM (French) |
| 2 | PN | Papanikri: the birth-stool that broke (CTH 476) | `8-…` | 209 | HPM (French) |
| 2 | BI | a birth ritual (CTH 477) | `8-…` | 88 | HPM (French) |
| 2 | AI1 | Ammiḫatna: a man who was given spoiled food (CTH 471) | `8-…` | 224 | HPM (German) |
| 2 | AI2 | Ammiḫatna, Tulbi, Mati: a god who fled his house (CTH 472) | `8-…` | 78 | HPM (German) |
| 3 | PK | Paškuwatti (CTH 406) | `7-…` | 141 | HPM (French) |
| 3 | AL | Alli against sorcery (CTH 402) | `7-…` | 311 | HPM (French) |
| 3 | TU | Tunnawiya's river ritual (CTH 409.I) | `7-…` | 230 | **our composite, the tablet line; no modern translation** |
| 4 | ZR, AB, TA, UR | Zarpiya (757), Ambazzi for a slandered child (429.1), Tapalazunauli (424.1), Uruwanda (411) | `9-…` | 118, 208, 58, 25 | HPM (German) |

The unit is the clause (HPM's kolon), in TU the tablet line: there a sentence runs over line ends, and each Hebrew line carries its own line's words, in an order that can be read on from line to line.

## 3. How to work
- `<S>/data/<KEY>--source.txt`: every line's data (lemma proposals, often a list of guesses; the copies; the names, formulas and gates; similar lines of finished texts with their Hebrew). `lemma '<regex>'` before you fix a new word: how was it rendered so far? `<S>/lexmap.txt` is the lemma → Hebrew list of all finished Hittite texts (grep it).
- The modern translation stands in `<S>/data/<KEY>--modern.txt`. **Write and save your own lines of a whole section group first (some 40–60 lines), then open it for exactly those lines** and compare. Where your line then follows it, the bullet **תרגומים** says so; where you depart from it against the sense, too. The French and German carry false echoes ("bouc émissaire", "Sündenträger", "entsühnen", "Zunge" for slander, "Impotenz").
- The skeleton is `<S>/skel/<KEY>.md`. Your file: `<C>/<folder>/annotated-<KEY>.rtl.md`: `# title`, one Hebrew paragraph, then section by section. **Save after every section or two.** Give each `## § n – ` a short Hebrew title that says no more than its lines.
- `` `@` `` for the base line, then `fill <file>`; `verify KEY` after each few sections (the lines after "Repeated lines …" from older texts are not yours).
- **The entry**: the line, then **פירוק** (every content word: `` `form` – lemma "gloss", morphology ("Hebrew") ``), and only where there is something to say **נוסחים**, **תרגומים**, **הקבלה**, **הערות**, **הערת שוליים** (at most a dozen in a text). A repeated line: `- **פירוק:** כמו <label>.` and its new words. Do not pad: these texts are full of repeated acts.
- ★ **Unvocalized and plene from the first line.** Vocalize a name at its first occurrence in the file, the ★ words and the traps always, and any word that a reader would hear as another (an imperative that looks like a past; `הָאֵם`; `אַל` / `אֶל` / `אֵל`; `שָׂם`, `שָׂמָה`; `נִשְׁבָּר`).
- ★ **Brackets**: a restored ending → none; a restored stem → the whole Hebrew word; never inside a word. `…` / `[…]` in the source is a loss: `[…]`. Words added for sense: `( )`.
- ★ **Strings that repeat** are fixed at their first copy and then copied byte for byte; identical Hittite, identical Hebrew, small differences equally small. Count the copies at the end by script and list them in Proposals.
- ★ **Reserved words** (L0, H3, H4, and the older tables) bind the lines, the headings, the notes and the introductions. A gate that blocks the right word is a gate bug: write the right word, put `[היתר שער: <word>]` into the entry, and report it; never write around it.
- ★ **Print each verse before quoting it** (`python3 -I tools/check_bible_quotes.py --show <book> "<ch> <v>"`); write `` `…` (ספר פרק:פסוק) ``, the reference after the quotation. A tag needs a real contact: ask whether our Hebrew made it.
- **The verb stands where Hebrew has it.** The Hittite puts it last; do not copy that order. An object may open a line where the text sets it against another one, not as a habit.
- **Tense and mood:** a prescription (*-zi*, *-anzi*) → participle (`לוקחת`, `שוחטים`); "I" → `אני לוקח/ת`; preterite → past; imperative -*du*, -*ten* → wish or imperative; *lē* → `אַל` + future; *UL* → `לא`; -*šk-*: a plain verb, `אחד אחד` or `בכל פעם` only where the text shows it.
- **Who does it?** Before each scene write down who is the subject of every verb and whom each clitic means: the old woman (3sg, feminine), her helpers (3pl), the patients, the speaker. Mostly it is not written: keep the Hebrew as open as the Hittite, or put a noun in `( )`. A Sumerogram has no gender: look for DUMU, LÚ, MUNUS, and say in a note what decides.
- **Notes say what the lines say.** Background comes from the text, another text in this folder, a dictionary or an edition on disk; never from general knowledge or memory. Explain the thing on its own terms: why the tongues are of clay, why a fish is "the bull of the sea", what a gate of hawthorn does.
- When a text is drafted: read its `>` lines alone, without the source, and mend what is heard wrongly. Then `verify KEY --strict` and `check_bible_quotes.py <file>`: 0.

## 4. Hand-off (per text)
- **`<folder>/proposals-<KEY>.md`** (not `project.md`: a reviewer must be able to stay blind): the fixed strings with their counts; new renderings (Hittite → Hebrew, lines); pre-set rows you changed, and why; gate or name bugs; cruxes.
- **`<folder>/parallels-<KEY>.md`**: `## Parallels index (<KEY>)`, a table `| Line | Tag | Bible | Note |`, one row per tagged parallel (the coordinator merges it into `project.md`).
- **`<folder>/translation--intro-<KEY>.rtl.md`**: a `# ` title, then a short Hebrew introduction (what the text is, its tablets, the edition, what is left out, how to read the signs); no paragraph opens with bold.
- Report in under 250 words: the numbers, what you decided, what is doubtful.

## 5. What the reviewers of the last Hittite run corrected most (do not repeat it)
The verb at the end for no reason; notes that draw a moral or explain a motive, or say more than the lines; bare forms heard as other words; small additions without `( )`; `ואילו` where -*ma* only links; "!" only on an order or a wish; a rare word that rests on TLHdig's gloss alone without its mark in the line (`?` or `*…*`); clitics of the פירוק missing or wrong in the line; a bracket inside a word; one lemma in two Hebrew words; a present read as a past; a dative read as the subject; a gap not shown, or one invented; a heading larger than its lines.
**R1 (MA1–MA3; 31 of 592 lines: fidelity 7, consistency 10, the Hebrew 14):** an iterative stem missed in the line or the פירוק; "and now" / "and behold" after an open "as / what / who –"; *=za* as a bare `לה` (`לעצמה`); in the פירוק: the case of the subject, singular / plural, clitics that are not there; a variant noted under the wrong line; notes that explain a motive; a bracket on a surviving stem, or none on a restored pronoun.
**R2 (PN, BI, AI1, AI2; 17 of 599 lines: fidelity 5, consistency 4, the Hebrew 8):** an object placed so that it reads as a second recipient or as one with its neighbour; `מעליו` heard as "off him"; "one … one …" without `(אחר)`; bare `כן` for `כַּן`; a subject in `( )` that contradicts the speech around it; notes and introductions that supply a time, a place or a motive; a title or foreign word explained only in the notes, not in a footnote; in the פירוק a wrong gloss of a Sumerogram.
**R3 (TU, PK, AL; 50 of 682 lines: fidelity 21, consistency 6, the Hebrew 23):** a clitic dropped, or "all / too" added; *-anza* ("by, from") taken as a subject; `כך כך`; objects before their nouns for no reason; masculine words left after a noun was replaced; bare forms heard as others (`והחזיר` the pig / gave back, `אחוז`, `יחיה`, `הרחק`, `או שלה`); introductions that give an act to the wrong person.
