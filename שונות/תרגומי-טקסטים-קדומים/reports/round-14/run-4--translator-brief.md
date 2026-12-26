# Translator brief: Sumerian myths II (Round 14 run 4), 2026-12-26

`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<L>` = `<R>/מיתוסים-שומריים`, `<S>` = `/tmp/claude-0/s/512272002308/scratchpad`. Scripts from `<L>`: `python3 -I -B myth_tools.py …`; absolute paths; no command over a minute.
**Never** run git or `build`, start a sub-agent, edit a tool, `renderings.md`, the guidelines, or a file that is not yours. Never ask questions: decide, record, go on.

## 1. Read first
`<R>/translation-guidelines.md` §1, §5.2 (the ★ rules; the blocks "Sumerian", "The Sumerian myths of the gods", "Inana's hymns and songs", "Sumerian companions II", and the Round 13–14 blocks), §6.1–§6.4, §6.8, §7.2, and in §6.7 the Sumerian rows; `<L>/translator-brief.md` §1–§2 (the rules, the entry format; its remark that there is no morphology does not hold here); **`<L>/renderings.md` whole, above all §8**; `<R>/קנון-בית-הטבלה/renderings.md` (skim); the `project.md` of your texts.
A finished model: `<L>/3-נישואי-אנליל/annotated-ENL.rtl.md` (a few sections).

## 2. The texts
| KEY | Text | Folder under `<L>` | Lines | English on disk |
|---|---|---|---|---|
| SKT | Inana and Šu-kale-tuda | `4-…` | 298 | 44 lines |
| MTU | the Marriage of Martu | `6-…` | 135 | every line |
| NSJ | Nanna-Suen's Journey to Nibru | `5-…` | 328 | a few, badly placed |
| HRT | the Heron and the Turtle | `7-…` | 198 | none |
| FSH | the Home of the Fish | `7-…` | 128 | 79 lines |

The base is ETCSL's composite in ORACC's form, with lemma **and morphology** for each word; under many lines stands what single tablets have (CDLI). ETCSL's own English cannot be reached. You may remember it, or an edition (Volk, Klein, Ferrara, Gragg, Civil): do not cite them, and take no reading from memory without testing it on the forms.
**The English on disk is `<S>/data/<KEY>--english.txt`: open it only when all your own lines of that text are saved.** Where a line then follows it against your own reading, the bullet **תרגומים** says so.

## 3. How to work
- `<S>/data/<KEY>--source.txt`: every line with lemma{morphology;base}, the tablets, the gaps, the same line elsewhere in the text, and the similar lines of the finished texts with their Hebrew. Read your text whole before the first line.
- `python3 -I <S>/conc.py s '<Sumerian regex>'` / `h '<Hebrew regex, no niqqud>'`: all 25,000 Sumerian lines already translated, at once. Use it before you fix a word. (`rel` does the same by whole lines, slowly.)
- The skeleton is in place: `<L>/<folder>/annotated-<KEY>.rtl.md`. Replace `> טרם תורגם`, add the bullets, put `## <from>–<to>: <Hebrew heading>` before the first entry of each section, and replace the head (a title, one or two paragraphs: base, signs, numbering, gaps). **Save after every section.**
- **Repeated lines** (a third of SKT and NSJ): draft the first copy with care, then `python3 -I -B <S>/rep.py <KEY>` carries it to every later identical line, with `פירוק: כמו N`. Lines marked `⁂` have breaks of their own: set the brackets, take the mark away. Near-copies (another person, another verb form) are yours: change only what the Sumerian changes. Look at each copy: a first-person retelling changes the Hebrew.
- `verify KEY` after every few sections.
- **The entry:** the line; **פירוק** (every content word: `` `form` – lemma "gloss", chain, case ("Hebrew") ``); and only where there is something to say **נוסחים** (what the tablets or a variant have), **תרגומים**, **הקבלה**, **הערות**, **הערת שוליים** (at most a dozen in a text: what a reader of the clean page must know).
- ★ **Unvocalized and plene from the first line.** Vocalize: a name at its first occurrence, the ★ words always, and any word a reader would hear as another (an imperative that looks like a past, `הָאֵם`, `אַל` / `אֶל` / `אֵל`, `בֵּיצִים`).
- ★ **Brackets:** a restored ending → none; a restored stem → the whole Hebrew word; never inside a word. A loss is `[…]`. No word in a gap that the source does not have.
- ★ **Who does it?** Before each scene write down the subject of every verb and whom each suffix means (the morphology tag shows agent and case; it can be wrong). Sumerian has no gender: "she" and "he" are your decision, and a doubtful one is said in the note.
- **Tense:** *ḫamṭu* → past; narrative *marû* → participle; speech and decree → future or wish. *na-* + *ḫamṭu* in a story is affirmative ("indeed"), *nam-* + *marû* a prohibition. A doubled base is often only the *marû* stem: one Hebrew verb. *-dam*, *-am₃* are not a mechanical `הוא`. Look for the second-person *-e-*.
- **The unit is the line.** A sentence may run on; each Hebrew line carries its own words, in an order that can be read on. Do not keep the Sumerian verb at the end where Hebrew does not put it; a dash between every two phrases hides a line without syntax.
- ★ **Reserved words** (renderings §4, §8.4) bind lines, headings, notes and introductions alike. A gate that blocks the right word is reported (`[היתר שער: <word>]` in the entry and in Proposals), never written around.
- ★ **Print each verse before quoting it** (`python3 -I ../tools/check_bible_quotes.py --show <book> "<ch> <v>"`); write `` `…` (ספר פרק:פסוק) ``. A tag needs a real contact: ask whether our Hebrew made it.
- **A crux** (a rare word that rests on the lemma's gloss alone, a line whose syntax you only guess) gets `?` or `*…*` in the line and one word in the note: "קריאתנו".
- **Notes say what the lines say**, on the text's own terms: how the palm is made to grow, why a boat carries bran. Background from this folder's texts, the dictionary, the tablet; never from general knowledge. No moral, no motive that is not told.
- **SKT:** a man lies with a sleeping goddess, and she turns the land's wells to blood to find him. The Sumerian verb is the plain one; line and note say what the text says, neither softer nor larger. **MTU:** the words on Martu (127–138) belong to a girl's friend in a city's poem: the note says whose voice it is, and does not repeat the mockery as a fact about a people.
- When a text is drafted: read its `>` lines alone, without the source, and mend what is heard wrongly. Then `verify KEY --strict` and `python3 -I ../tools/check_bible_quotes.py <file>`: 0.

## 4. Hand-off (per text)
In the project's `project.md`, under `## Proposals`, `### Translator, <KEY>`: the fixed strings with their counts; new renderings (Sumerian → Hebrew, lines); rows of §8 you changed, and why; gate bugs; cruxes. NSJ, HRT, FSH: the tables of reeds, fish, birds (Sumerian | Hebrew | what is known | lines).
`translation--intro-<KEY>.rtl.md`: `# <Hebrew title>`, then a short Hebrew introduction (what the text is, its date and tablets, the base, the gaps, how to read the signs); no paragraph opens with bold.
Report in under 250 words: the numbers, what you decided, what is doubtful.

## 5. Slips of the earlier runs (do not repeat them)
1. The verb at the end for no reason; `ואילו` where the source only links; "!" where nobody orders or wishes.
2. Notes that draw a moral, explain a motive, or count wrongly; headings and introductions larger than their lines.
3. Plene words heard as other words: `לשם` "thither", `מהר` "quickly", `עמך`, `לקחת`, `במקום` + noun "instead of", `נעשה`, `יאבדו`, `תלך לך`, a one-letter prefix glued to a noun.
4. Small additions without `( )`; restored words in `( )` instead of `[ ]`; brackets inside a word.
5. A dative read as the subject; `his` / `my` / `their` confused; a relative or a gap not shown.
6. A paraphrase "because the gate forbids".
