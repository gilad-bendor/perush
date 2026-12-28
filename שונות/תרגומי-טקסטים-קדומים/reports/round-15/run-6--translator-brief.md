# Translator brief: the Homeric Hymns (Round 15 run 6), 2026-12-26

`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/הסיודוס`, `<S>` = `/tmp/claude-0/s/228559034563/scratchpad`. The tool: `cd <C>; python3 -I -B hesiod_tools.py …`; absolute paths; no command over a minute.
**Never** run git or `build`, start a sub-agent, edit a tool, a `renderings*.md`, the guidelines, or a file that is not yours. Never ask questions: decide, record, go on.

## 1. Read first
`<R>/translation-guidelines.md` §1, §5.2 (the ★ rules; the Greek, Shield and Round 14–15 blocks), §6.1–§6.4, §6.8; **`<C>/renderings--homeric-hymns.md` whole**; `<C>/renderings.md` §2–§8, §11, §14 (skim the merged lists: they hold the words of three poems); `<C>/translator-brief--greek.md` §3–§4 (what a note is for; the LXX layer). A model of the voice: the first 60 `>` lines of `<C>/1-תולדות-האלים/translation-TH.rtl.md`.

## 2. The texts
| Part | KEY | Text | Folder under `<C>` | Lines |
|---|---|---|---|---|
| 1 | DM | to Demeter | `4-ההימנון-לדמטר` | 498 |
| 2 | AP | to Apollo | `5-ההימנון-לאפולון` | 552 |
| 3 | HR | to Hermes | `6-ההימנון-להרמס` | 586 |
| 4 | AF, HY | to Aphrodite; hymns 1 and 6–33 | `7-ההימנון-לאפרודיטה`, `8-ההימנונות-הקצרים` | 293, 413 |

## 3. How to work
- `<S>/brief-<KEY>.txt` has every line: the Greek; its words, numbered, with lemma and parse (**AGDT in DM; automatic in the rest, wrong in about one word of thirty**: you parse); `fixed:` the names, formulas and required words; `=` / `~` lines that repeat it, with their Hebrew where they are drafted. Run `brief <KEY> <from> <to>` again when later copies must see your own Hebrew.
- Before you fix a new word: `lemma '<regex>'`, `grep '<Hebrew>'`, and `<S>/lexmap.txt` (lemma → Hebrew of the three finished poems). `lsj <lemma>` for a rare word.
- The old commentary (Allen and Sikes 1904; OCR, the Greek in it is garbled): `<S>/web/allen-sikes-1904.txt`; its place for each hymn is in your prompt. Read it beside your lines for cruxes, places, rites: it is your source for facts. What it says is said as its opinion.
- **The modern translation comes after your own compiled lines, by one command only:** `python3 -I <S>/modern.py <KEY> <from> <to>` (HY: `7.1 7.59`) prints Evelyn-White 1914 for lines that are already compiled, and refuses the rest. Never open `<S>/data/*--modern.txt` or `sources/*/english/` yourself (the first translator did, and 400 of his lines were not independent). Compare, mend, and where you follow it against your own reading, or depart from it in sense, say so in **תרגומים**. For AF, Nagy's translation (`<R>/sources/CHS--Homeric-Hymns--Nagy/aphrodite.html`) only when the whole hymn is drafted. Never quote a translation from memory.
- **The draft is compact.** Write `<S>/draft/<KEY>-<n>.md`, a section or two (40–90 lines) at a time:

```
## <short Hebrew heading that says no more than its lines> (1–14)
### 1
> את דֶּמֶטֶר יפת־השיער, האֵלָה הנשגבת, אתחיל לשיר,
= דמטר | יפת־השיער | הנשגבת | האלה | אתחיל | לשיר
- **הערות:** …
```
  `=` has **one item for every numbered word**, in the Greek order, split by ` | `: the Hebrew that renders it in your line; `-` when it has none; `Hebrew :: meaning` when the word's own sense differs from the Hebrew or is worth knowing; `Hebrew // corrected parse` when the analysis is wrong (in Hebrew, e.g. `// פרפקט 3 יחיד`). This is your check that no word was lost: do it for every line, honestly. No `|`, `;` or quotation marks inside an item.
  Then `compile <KEY> <draft>`: it writes the full entries (Greek line, פירוק) into `<C>/<folder>/annotated-<KEY>.rtl.md`, or says which line has a wrong number of items. Then `verify <KEY>` and mend; after compiling, mend in the annotated file itself (the line and its פירוק together).
  The file head: `# ` title and one paragraph, written by you into the annotated file before the first compile (AF and HY: each its own; in HY one `## ` per hymn: `## 7. לדיוניסוס`).
- **Bullets** only where there is something to say: **תרגומים**, **הקבלה** (a tag [equivalent] / [divergence] / [absent] / [cognate], then the verse), **הערות**, **הערת שוליים** (goes under the clean text: at most 15 in a long hymn, 1–2 in a short one). About one line in three or four needs a note: the god's rite, the image, the pun, the geography, who speaks. Do not pad.
- ★ **Unvocalized and plene from the first line.** Vocalize: a name at its first occurrence in the file; `אֵל`, `אֵלִים`, `אֵלָה`, `אֵלוֹת` always; the ★ names; any word that a reader would hear as another (an imperative that looks like a past; `הָאֵם`; `אַל` / `אֶל`).
- ★ **One Greek line, one Hebrew line**, its words in it, and a sentence that can be read on over the line ends. The verb stands where Hebrew has it; do not copy Greek order against Hebrew ears.
- ★ **Epithets every time**, in the fixed form. Repeated lines byte for byte.
- ★ **Grammar:** aorist → past; imperfect of a state or habit → `היה` + participle; no vav-consecutive; optative → wish or potential; participles by sense. A god's speech in the imperative: vocalize where the bare form reads as a past.
- ★ **Brackets** (`renderings--homeric-hymns.md` §1): `[ ]` only where the base has them, whole words; `{השלמה} [the whole line]`; `[…]` at the head of the line where the base has it. Words added for sense: `( )`.
- ★ **Reserved words** (`gates`; both renderings files §7) bind lines, headings, notes and introductions. A gate that blocks the right word is a gate bug: write the right word, put `[היתר שער: <word>]` into the entry, and report it. Never write around it. The same for a formula that does not fit its place: `[סטייה מן הנוסחה: <reason>]`; for a name: `[היתר שם: <reason>]`.
- ★ **Print each verse before quoting it** (`python3 -I ../tools/check_bible_quotes.py --show <book> "<ch> <v>"`), and write `` `…` (ספר פרק:פסוק) ``, the reference after the quotation. A tag needs a real contact; ask whether our Hebrew made it. The LXX: `python3 -I -B ../tools/lxx_verses.py show genesis 2:7`, `lxx '<regex>'`; never from memory.
- **A scene with several actors: before its lines, write down who is the subject of every verb** and whom each pronoun means. Where Greek leaves it open, `(…)` or a note.
- **Notes say what the lines say.** A fact stands on the text, the commentary on disk, LSJ, or another text of this folder; never on general knowledge. No morals, no motives the poet does not give.
- When a text is drafted: read its `>` lines alone and mend what is heard wrongly.

## 4. Hand-off (per text)
- `verify <KEY> --strict` and `python3 -I ../tools/check_bible_quotes.py <file>`: 0, but for what you report.
- **`<folder>/proposals-<KEY>.md`** (English): fixed strings and epithets you made (Greek → Hebrew, lines); new words and names; pre-set rows you changed, and why; gate or tool bugs; cruxes; lines where you followed the modern translation.
- **`<folder>/translation--intro-<KEY>.rtl.md`**: a `# ` title, then a short Hebrew introduction (what the hymn tells and does, its age and transmission, the edition, how to read the signs). No paragraph opens with bold; nothing that the lines do not carry.
- Report in under 250 words: the numbers, what you decided, what is doubtful.

## 5. What reviewers of the last runs corrected most
Bare forms heard as other words; small additions without `( )`; a clitic or a particle of emphasis dropped; one lemma in two Hebrew words; a present read as a past; notes, headings and introductions that say more than the lines or supply a motive; biblical idiom in notes; objects before their nouns for no reason; "!" on what is no order or wish; a hard line bent to the modern translation without a word.

## 6. After translator 1 (DM)
- The strings of the earlier parts bind you: `<C>/renderings--homeric-hymns.md` §11 (11.1 DM, 11.2 AP, 11.3 HR). For any word, `lemma '<regex>'` and `grep` now show DM too. His `>` lines are your model of the voice.
- Lines carry no quotation marks round speeches (as in the whole corpus): let the line before make the speaker plain.
- Bare `אל` ("to") is an error in a line that has θεός: write `אֶל`. A line whose brackets touch only endings: `[היתר סוגריים: רק סופים]`.
