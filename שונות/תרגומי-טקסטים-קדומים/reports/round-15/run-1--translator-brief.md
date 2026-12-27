# Translator brief: Karkamiš and its neighbours (Round 15 run 1), 2026-12-26

`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/כתבי-כרכמיש-ושכנותיה`, `<S>` = the scratch folder named in your prompt. The tool: `cd <C>; python3 -I -B luwian_tools.py …`; absolute paths; no command over a minute.
**Never** run git or `build`, start a sub-agent, edit a tool, `renderings.md`, the guidelines, or a file that is not yours. Never ask questions: decide, record, go on.

## 1. Read first
`<R>/translation-guidelines.md` §1, §5.2 (the ★ rules; the blocks on the Hittite kings, the kings of Akkade, Round 14–15), §6.1–§6.4, §6.8; **`<C>/renderings.md` whole**; `<C>/corpus.md`. A model of the voice: 40 `>` lines of `<R>/כתבי-המלכים-החתיים/4-האפולוגיה-של-חתושילי-השלישי/annotated-AH.rtl.md`.

## 2. How to work
- `brief <KEY> <from> <to>` gives each §: the form on the stone; its words, numbered, with eDiAna's lemma, gloss and parse; for KT the second copy; `fixed:` names and formulas; `=` / `~` other §§ like it, with their Hebrew once drafted. Run it again when later copies should see your own lines.
- **eDiAna's gloss is the lemma's first meaning, not a translation, and its parse is an editor's opinion.** Parse every clause yourself: subject, object, whom each clitic (`mu`, `mi`, `du`, `di`, `as`, `an`, `ada`, `mmanz`) means. `lemma '<regex>'` shows every place of a word in all 26 texts: use it for each rare word before you fix it.
- **There is no modern translation on disk, and you do not supply one from memory** (Hawkins, Payne, the Phoenician of Karatepe). If you remember how a passage is usually read and the glosses do not carry it, translate the glosses and write the doubt as a doubt.
- **Before a scene with several actors, write down who does what to whom.** Where the stone leaves it open: `(…)` or a note.
- Draft in `<S>/draft/<KEY>-<n>.md`, 20–40 §§ at a time:

```
## <short Hebrew heading that says no more than its §§> (1–5)
### 1
> אני אֲזַתִיוַדָה, …
= אני | אזתיודה | … 
- **הערות:** …
```
  `=` has **one item for every numbered word**, in the source's order, split by ` | `: the Hebrew that renders it in your line; `-` when it has none; `Hebrew :: meaning` when the word's own sense differs; `Hebrew // corrected parse` when eDiAna's analysis is wrong. It is your check that no word was lost. No `|`, `;` or quotation marks inside an item.
  Then `compile <KEY> <draft>` (it refuses a § with a wrong count) and `verify <KEY>`; after compiling, mend in `<C>/<project>/annotated-<KEY>.rtl.md` itself, line and פירוק together. The file head (`# ` title and one paragraph) is written by you into the annotated file before the first compile.
- **Bullets only where there is something to say:** **תרגומים** is not used here. **הקבלה** (tag [cognate] / [equivalent] / [divergence] / [absent], then the verse), **הערות** (the god, the rite, the building, the image, the kin, what a sign shows: a man, a horse), **הערת שוליים** (goes under the clean text: at most 8 in KT, 1–3 elsewhere). About one § in three. A fact stands on the text, eDiAna's lemma, or another text of this folder; never on general knowledge.

## 3. The rules that matter most
- ★ **Unvocalized and plene from the first line.** Vocalize: a name at its first occurrence in the file, the ★ names always; `אֵל`, `אֵלִים`; imperatives that read as a past; any word a reader would hear as another.
- ★ **Every content word is in the line, nothing is added outside `( )`.** `-ha` and `-ba` are shown. The openers `a-`, `-wa`, `-tta` are not.
- ★ **One Hebrew per lemma, one string per formula** (`renderings.md` §4, §8). A string that is wrong for its place: `[סטייה מן הנוסחה: <reason>]`. A gate that blocks the right word is a gate bug: write the right word, `[היתר שער: <word>]`, and report it. A name: `[היתר שם: <reason>]`. Never write around a gate.
- ★ **Marks** (`renderings.md` §2): whole words in `[ ]`; `[…]` where words are lost; `*…*` where eDiAna doubts the sense or knows only the kind of thing; a sign of unknown reading by its sense, between `*…*`, with a note.
- ★ **Print each verse before quoting it** (`python3 -I ../tools/check_bible_quotes.py --show <book> "<ch> <v>"`), and write `` `…` (ספר פרק:פסוק) ``, the reference after the quotation. A tag needs a real contact: ask whether our Hebrew made it.
- **A curse is one sentence over several §§.** Join them so that a reader hears who is cursed: "whoever …, or …, against him let …". Do not close a § with a full stop where the condition runs on.
- **Headings, introductions and notes say no more than the lines**: no motives, no praise, no "for the first time in history".
- When a text is drafted, read its `>` lines alone and mend what is heard wrongly.

## 4. Hand-off (per text)
- `verify <KEY> --strict` and `python3 -I ../tools/check_bible_quotes.py <file>`: 0, but for what you report.
- `<project>/proposals-<KEY>.md` (English): strings and words you fixed (Luwian → Hebrew, §§), rows of `renderings.md` you changed and why, gate or tool bugs, cruxes, parses you corrected.
- `<project>/translation--intro-<KEY>.rtl.md`: `# ` title and a short Hebrew introduction (what the stone is, who speaks, how to read the marks; the edition: eDiAna, after Hawkins 2000).
- Report in under 250 words.

## 5. After KT and CN (translator 1, reviewer 1)
`renderings.md` §9 binds you, and its last paragraph overrides the rest. Your model of the voice is now `1-אזתיודה-ומלך-אדנה/annotated-KT.rtl.md`. The slips to avoid: a `ו־` for the bare opener *-wa* / *a-*; `וגם` for one *-ha*; one lemma in two Hebrew words; a wish that sounds like a prediction; notes and headings that claim more than the lines.
A paragraph of an introduction never opens with bold (it is read as a numbered line); the book names are `מלכים א`, `שמואל ב`, never with a maqaf (the quote checker skips them).
