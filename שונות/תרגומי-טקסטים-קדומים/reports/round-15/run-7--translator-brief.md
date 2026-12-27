# Translator brief: the Poetic Edda, the mythological poems (Round 15 run 7), 2026-12-27

`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/האדה-השירית`, `<S>` = `/tmp/claude-0/s/209955467658/scratchpad`. The tool: `cd <C>; python3 -I -B edda_tools.py …`; absolute paths; no command over a minute.
**Never** run git or `build`, start a sub-agent, edit a tool, a `renderings*.md`, the guidelines, or a file that is not yours. Never ask questions: decide, record, go on.

## 1. Read first
`<R>/translation-guidelines.md` §1, §5.2 (the ★ rules; the blocks "The Hesiod", "The Homeric Hymns", "The Neo-Hittite kings", "The Dhammapada"), §6.1–§6.4, §6.8 (use `grep -n` for the headings; the file is long). **`<C>/renderings.md` whole.** Then `proposals-*.md` in the projects of `<C>` that are finished: their words bind you. A model of the voice: the first 40 `>` lines of `<R>/הסיודוס/1-תולדות-האלים/translation-TH.rtl.md`.

## 2. The texts
| Part | KEYs | Folder under `<C>` |
|---|---|---|
| 1 | VS Völuspá, HM Hymiskviða, TK Þrymskviða, BD Baldrs draumar | `1-חזון-הרואה`, `4-מסעות-תור`, `6-שירים-מחוץ-לקודקס` |
| 2 | HV Hávamál | `2-דברי-הרם` |
| 3 | VM Vafþrúðnismál, GM Grímnismál, AL Alvíssmál | `3-חידות-העולם` |
| 4 | LS Lokasenna, SK Skírnismál, HB Hárbarðsljóð | `5-גידופי-לוקי-ומסע-סקירניר`, `4-מסעות-תור` |
| 5 | RT Rígsþula, HL Hyndluljóð, GS Grottasǫngr | `6-שירים-מחוץ-לקודקס` |

## 3. How to work
- **`brief <KEY> <from> <to>`** (stanza numbers) prints every entry: its label; Bugge's text, in the scribe's spelling (`ꜹ` = *ǫ* / *au*, `ę` = *æ* / *ę*, `v` = *u* / *v*, `c` = *k*, `þ` and `d` also for *ð*); the numbered words, with ‹lemma, parse› where the corpus has it, or ‹lemma, ?›; `fixed?:` names and formulas that may apply (matched by letters: check); `=` / `~` lines like it, with their Hebrew where drafted.
- **There is no morphology to lean on: you parse every word** (Völuspá has Menota's, for the Codex Regius; the ‹lemma, ?› hints come from Wiktionary's tables and can be the wrong homograph: *er* "is / who / when", *at* "to / that / not", *á* "on / owns / river", *sér* "to himself / sees", *-at* a negation).
- `dict <WORD>` = Cleasby–Vigfusson (rank 2; it often cites the very stanza: `Hm. 12`, `Vsp. 3`, `Ls.`, `Hým.`, `Rm.` = Rígsþula, `Gm.`, `Vþm.`, `Skm.`, `Hbl.`, `Alm.`, `Hdl.`, `Vtkv.`, `Gs.`); long words: try their first part.
- The old commentary, Finnur Jónsson 1932, Danish: `<R>/sources/Finnur-Jonsson-1932--Eddadigte/eddadigte.txt` (OCR; read it in slices with `sed -n`). Its stanza notes stand under his text. Starts at line: VS 523, HV 1459, VM 3000, GM 3480, SK 3964, HB 4330, HM 4731, LS 5110, TK 5700, AL 6472, BD 6827, HL 6950, RT 7540, GS 7899. Read it beside your lines for cruxes, names, objects and customs: **it is your source for facts, with the dictionary and the Edda itself.** What it says is said as its opinion; its "indskud" (interpolation) is never ours. For Völuspá: `readings <from> <to>` gives both manuscripts and Bugge's notes.
- **The old English translation comes after your own compiled lines, by one command only:** `bellows <KEY> <from> <to>` (Bellows 1923; free, metrical, on an older text). It refuses what is not compiled. Never open `sources/Bellows*` yourself. Compare, mend, and where you follow him against your own reading say so in **תרגומים**. Never quote any other translation (Larrington, Dronke, Tchernichovsky, Stav): they are not on disk.
- **The draft is compact.** Write `<S>/draft/<KEY>-<n>.md`, some 30–60 entries at a time, then compile, then go on:

```
## <short Hebrew heading that says no more than its lines> (22–24)
### 22.1
> שם פיתיון על הקרס / הוא המציל את בני האדם,
= שם פיתיון :: egna, pt3s | על | הקרס :: ǫngull, as | הוא :: sá, ns | המציל :: er | בני האדם :: ǫld, dp | המציל :: bjarga, pr3s
- **הערות:** …
```
  `=` has **one item for every numbered word**, in the Norse order, split by ` | `: the Hebrew that renders it in your line (`-` when it has none), and `:: lemma, codes`, which you leave out where ‹…› already shows a full and right analysis, and shorten to `:: , codes` where ‹lemma, ?› shows the right lemma. The lemma in normalized spelling (*ǫ æ œ ð þ j*), names in the nominative as in renderings §3. Codes: verb `pr pt sj sp im` + person + `s`/`p` (+`m` for the middle): `pt3s`, `pr2sm`, `sj3p`; `inf`, `infm`, `sup`, `prp ns`, `pp as`; noun, adjective, pronoun: case `n a d g v` + `s p d`; `cp ns`, `sl ap`, `adv`. No `;`, `|`, brackets or quotation marks inside an item. This is your check that no word was lost: do it honestly for every line.
  Then `compile <KEY> <draft>`: it writes the full entries into `annotated-<KEY>.rtl.md`, or says what is missing. Then `verify <KEY>` and mend in the annotated file (the line and its פירוק together).
  The file head: `# ` title and one paragraph (text, base, how to read the signs), written by you into the annotated file before the first compile.
- **Bullets** only where there is something to say: **תרגומים**, **הקבלה** (a tag [equivalent] / [divergence] / [absent], [cognate] only for a shared name; then the verse), **הערות**, **הערת שוליים** (goes under the clean text: at most 15 in a long poem, 5 in a short one). About one entry in four needs a note: **every kenning is solved in a note**; the god's deed that the poem only hints at; the custom; the pun; who speaks. Do not pad.
- ★ **Unvocalized and plene from the first line.** Vocalize: a name at its first occurrence in the file; the ★ names and kinds always; any word that a reader would hear as another (an imperative that looks like a past; `אַל` / `אֶל` / `אֵל`; `עֵד` / `עַד`; `לְךָ` / `לָךְ`).
- ★ **The entry is a long line: two short half-lines with ` / ` between them** (as many as in the base; the script counts). Keep each half-line's words in its half where Hebrew allows; inside the long line you may move a word over the ` / `, never into another entry. **It must sound like verse: short, hard, few words.** Do not swell a half-line of three words into seven; no `אשר` where `ש…` will do; no explaining words.
- ★ **It is poetry of understatement and of jokes.** Leave the irony standing; the comic poems must be allowed to laugh, and the insults of Lokasenna and Hárbarðsljóð stay insults, in plain words, sexual ones too: neither softened nor made coarser. No modern slang.
- ★ **Brackets:** `[ ]` only where the base has them, whole words; `[…]` where it has a gap; `( )` for a word added for sense; `*…*` for a guess, `?` for a doubtful word. Quotation marks `"` exactly where the base opens and closes a speech („ “). A speaker's cue is a segment of its own. `{מסגרת}`, `{הוקסבוק}`, `{סנורי}` open the line where `brief` says so.
- ★ **Reserved words** (`gates`; renderings §7) bind lines, headings, notes and introductions. A gate that blocks the right word is a gate bug: write the right word, put `[היתר שער: <word>]` into the entry, and report it. Never write around it. For a formula: `[סטייה מן הנוסחה: <reason>]`; a name: `[היתר שם: <reason>]`; a trap: `[היתר מלכודת: <word>]`; quotation marks: `[היתר מרכאות]`.
- ★ **Refrains and repeated half-lines: identical Norse, identical Hebrew** (inside a poem and across the poems; `=` and `~` show them; `grep '<Hebrew>'`, `lemma '<Norse>'`). A change of one word in the Norse is a change of one word in the Hebrew.
- ★ **Print each verse before quoting it** (`python3 -I ../tools/check_bible_quotes.py --show <book> "<ch> <v>"`), and write `` `…` (ספר פרק:פסוק) ``, the reference after the quotation. A tag needs a real contact; ask whether our Hebrew made it. Few and good.
- **A scene with several actors: before its lines, write down who is the subject of every verb** and whom each pronoun means. Where the Norse leaves it open, `(…)` or a note.
- **Notes say what the lines say.** A fact stands on the text, the dictionary, Finnur Jónsson, another poem of the Edda; never on general knowledge, never on Snorri from memory ("Snorri tells" only where the commentary says so). Where scholars suspect a Christian echo, "some scholars", in one sentence.
- When a poem is drafted: read its `>` lines alone and mend what is heard wrongly.

## 4. Hand-off (per poem)
- `verify <KEY> --strict` and `python3 -I ../tools/check_bible_quotes.py <file>`: 0, but for what you report.
- **`<folder>/proposals-<KEY>.md`** (English, short): fixed strings (Norse → Hebrew, entries); new words and names; rows of `renderings.md` you changed, and why; gate or tool bugs; cruxes; what you took from Bellows.
- **`<folder>/translation--intro-<KEY>.rtl.md`**: a `# ` title, then a short Hebrew introduction: what the poem tells and does; its age and the manuscript (the poems are thought to be of about 900–1050, the Codex Regius of about 1270; BD: AM 748, about 1300; RT, HL, GS: later codices, by the page's own notes or the commentary); the edition; how to read ` / `, `( )`, `[ ]`, `*`, `?`. No paragraph opens with bold; nothing that the lines do not carry.
- Report in under 250 words: the numbers, what you decided, what is doubtful.

## 5. What reviewers of the last runs corrected most
Bare forms heard as other words; small additions without `( )`; a particle or a negation dropped; one lemma in two Hebrew words; a present read as a past; the subject and the object exchanged; notes, headings and introductions that say more than the lines or supply a motive; biblical idiom in notes; "!" on what is no order or wish; a hard line bent to the modern translation without a word.
