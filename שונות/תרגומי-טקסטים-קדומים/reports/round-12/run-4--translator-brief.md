# Translator brief: Round 12 run 4, the Egyptian love songs, the harpers' songs, papyrus Chester Beatty IV, the Aten hymns (2026-12-23)

One translator at a time; the coordinator's prompt says which KEYs are yours. `<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/חכמה-ובריאה-במצרים`,
`<DATA>` = `/tmp/claude-0/s/118575915170/scratchpad/data`. Run every script from `<C>` with `python3 -I -B egypt_tools.py …`. **Never** run git, never start a sub-agent, never edit a tool,
the corpus `renderings.md`, the guidelines, generated files or a text that is not yours. Never ask questions: decide, record, go on.

| Key | Text | File in `<C>` | Lines |
|---|---|---|---|
| LO1 LO2 LO3 | the love songs | `24-שירי-האהבה/annotated-<KEY>.rtl.md` | 76, 59, 102 |
| HR1 HR2 | the harpers' songs | `25-שירי-הנוגנים-בנבל/` | 115, 89 |
| CB1 CB2 | papyrus Chester Beatty IV: the hymns to Amun-Re; the scribe's teaching | `26-פפירוס-צסטר-ביטי-4/` | 81, 84 |
| AT1 AT2 | the Great and the Short Hymn to the Aten; the other Amarna hymns | `27-הימנוני-האטון/` | 23, 110 |

## 0. Read first, in this order (all of it binds you)
1. `<R>/translation-guidelines.md`: §1; in §5.2 the ★ rules and the Egyptian paragraphs ("The Egyptian Instructions", "The Egyptian discourses", "Papyrus Bremner-Rhind", "The Pyramid Texts of Unas"); §6 whole except the entries of §6.7 on other languages (read its Egyptian entries and "Cross-corpus harmonization after Round 10 / 11"); §7.2.
2. `<C>/translator-brief--egyptian.md` §3 (the entry, line by line), §4, §9 (brackets), §14 (brackets with examples).
3. `<C>/renderings.md`: §2, §3, §3a, §4, §5, §6, then **§15.6.8, §16.7.15 (the newest harmonizations) and §17 whole**. §17's tables are drafts to be checked at the first occurrence; "look for" is never "translate as".
4. The project's `project.md`, and as a model of format and depth one finished stretch of the same corpus: `20-פפירוס-ברמנר-רינד/annotated-BR1.rtl.md`, entries 1,1–2,20.
5. Your text whole in the Egyptian, before its first line.

## 1. The data: your own reading first
- `<DATA>/KEY--source.txt`: every line with each word's lemma id, morphology and the TLA's German gloss in context (a dictionary aid, not a translation: parse the form yourself), other copies, and the lines of the corpus that repeat it with their Hebrew.
- `<DATA>/KEY--precedents.txt`: every lemma of the text with the Hebrew the corpus already gave it, commonest first. **One Egyptian lemma = one Hebrew word**: follow it, or record the reason. `lexmap <tla id>`, `lex '<regex>'`, `grep '<Hebrew regex>' --all` for more.
- `<DATA>/KEY--german.txt`: the TLA's German sentences. ★ **Open it only after your own Hebrew of that song or section is on disk**, then compare sentence by sentence. It is the main source of false echoes: check its negations, tenses, "will", "möge", relative clauses and restorations against the forms.
- AT1: `/tmp/claude-0/s/118575915170/scratchpad/davies/cu31924020525394.txt` (Davies 1908, OCR, public domain; his translation of the Great Hymn is pp. 29–31): also only after drafting; you may quote it exactly, as Davies 1908.
- No other translation is on disk (not Fox, Lichtheim, Mathieu, Simpson, Allen, Vernus, Hornung): never quote or paraphrase one from memory, and never credit one.

## 2. The rules that cost earlier runs the most
- ★ **Draft unvocalized, in plene spelling, from the first line.** Vocalize only a name at its first occurrence in the file, the ★ words always, and a word that would be read as another word.
- ★ **Brackets by word**: the word, or most of it, restored → the whole Hebrew word in `[ ]`; a sign, an ending or a suffix restored → nothing; `[…]` for a lost stretch; never a bracket inside a Hebrew word. `⟨ ⟩`, `( )`, `⸢ ⸣` of the base are not carried over; `{ }` is left out. `( )` in Hebrew = what you added. `…?` = written but not understood.
- ★ **One source line = one Hebrew line**, every content word there, none added, in the order of its images. Small words get lost most: *ꜥn* "again", *gr* "too", *m-mj.tt* "likewise", *grt*, *ḏs* "himself", *nb* "every", *pꜣy=j* "my", *rʾ-pw*.
- ★ **Who speaks, to whom, man or woman.** Egyptian suffixes tell (=k / =t, *sn* / *sn.t*, *jri̯.t=j* …); vocalize where the plene Hebrew hides the gender (`לָךְ`, `שֶׁלָּךְ`, `אוֹתָךְ`, `אַתְּ`) so that a reader of the clean text always hears which lover speaks. Head every song with its speaker.
- ★ **Tense and mood** (`renderings.md` §3a, and the corpus practice of §15.6.8): the First Present → a participle; *jw=f r sḏm* and *sḏm=f* prospective → a future or a wish; statives → a state; the negative *bn* / *bw* by its form; *ḫr* / *kꜣ*. A wish that is a wish must sound like one; a fact must not.
- ★ **Reserved words** are checked by `verify`; keep them out of headings, notes and intros too, except inside a quoted verse or where the note is about the word. If a gate stops the plain right word, **write the plain word and report the gate bug with the licence it needs**; never paraphrase around a gate.
- ★ **Notes state what the line, a dictionary (the lemma's gloss) or a text on disk carries.** No background "facts" from memory, no famous claims, no reading of the lovers' motives, no moral judgement, no "the first in history". A claim of the literature is named as such, and only if you are sure of it.
- ★ **Erotic lines:** the line says what the text says, plainly; the note says it in one plain sentence. Neither softened nor sharpened.
- ★ **Print every verse before quoting it**: `python3 -I <R>/tools/check_bible_quotes.py --show "שיר השירים" "ב ו"`; write `` `…` (שיר השירים ב:ו) `` with the book's name, whole words, exactly as printed. Only real contacts. Song of Songs, Psalm 104, Qohelet: a **shared motif** unless the line and a named source say more; and say what is *absent* on each side.
- ★ **Fix every refrain, title and repeated string at its first copy** (read all copies first), and copy it letter for letter. List them in `project.md`.
- **Hebrew that reads as another word**: read the `>` lines alone at the end. Known here: `אחותי`, `אחי`, `לבי`, `כלה`, `שר`, `נבל`, `דוד`, `אלי`, `אלה`, `עמי`, `עמו`, `שדי` "my breasts" / Shaddai, `ירד` / `ירך`, `אהבתי` "my love" / "I loved", `יפתי`, `כחי`, `בא`, `מת`, `שב` / `ישב`, `פתח` (Ptah / opening), `הנוער`, `אור`, `צלם`, `שער`, `באי`.

## 3. The entry
```markdown
### 1,3
`@`
> העברית
- **פירוק:** `form` – *lemma* "gloss" in Hebrew, the form where it decides ("Hebrew"); `form` – … ("Hebrew")
- **תרגומים:** TLA: „…" – only where it differs or decides something.
- **הקבלה:** [equivalent] `…` (שיר השירים ב:ו) – …
- **הערות:** the line on its own terms: the image, the wordplay, the realia the line itself shows; the decision taken.
- **הערת שוליים:** (few) one sentence the clean translation should carry.
```
`fill` replaces `` `@` `` by the base line (never retype it). **פירוק** segments keep the shape `` `form` – … ("Hebrew") `` joined by `; ` (`lexmap` reads them): the Hebrew in quotes equals the word in the `>` line; a grammar note never stands in `("…")`. Every content word and every form that
decides a tense; a suffix pronoun or a plain article needs no segment of its own. A repeated line: "כמו בשורה N" and only what is new. **Be brief**: a plain line needs only its פירוק. A long wall column (AT, HR1) holds many sentences: separate them in the Hebrew with `;` or `.`, and parse in their order.
The file's header, in Hebrew: `# <title> – תרגום מוער`, then short paragraphs (**נוסח הבסיס**, **סימנים**, **מה הושמט**, **שמות**), `---`, then a heading `## <from>–<to>: <Hebrew heading>` before each song or section (LO: `## 1,1–1,6: שיר 1 – היא מדברת: …`; where a song ends inside a line, say so in the first entry's note). The entries' labels are exactly the
labels of the source file, in its order.
The introduction of the clean translation: `<project>/translation--intro-<KEY>.rtl.md`: a title line `# …`, then 5–10 lines of Hebrew: what the text is, who speaks, what happens, the manuscript and date as the record has them, the signs, what was left out and by which rule. No paragraph opens with bold text. No claim the lines do not carry.

## 4. Deliver (each KEY)
1. **Save each song or section to disk as soon as it is drafted** (a stop can come at any time); then `fill`, then open the German for that section, compare, correct; then `verify KEY`.
2. Three separate readings of your own: fidelity against the Egyptian; consistency (precedents, repeated strings, `verify`'s notes); the Hebrew alone, aloud, without the source.
3. In `project.md`, above `## Parallels index`, a section `## <KEY>` with **Decisions** (numbered, one line each: the choice, the alternative, the reason), **Fixed strings**, **Proposals** (words that will recur, one line each), **Key findings** (the ancient mind first, then the Bible; at most ten lines), **Open points**.
4. `build KEY`; `verify KEY --strict`: 0 problems but the ones you report as gate bugs; `python3 -I <R>/tools/check_bible_quotes.py <your files>`: 0.
5. Report back in under 300 words: lines done, the strongest findings, gate bugs (the word, the licence), open points.

## 5. What to look for, by text
- **LO1–LO3.** Songs of a "brother" and a "sister": speakers, places and hours change from song to song. The wordplay is often on the plant or thing that opens the line (LO1 7,3 ff.: each song of the third collection opens with a plant whose name sounds like the first verb: name the pun in the note, never
  bend the line). The stanzas of LO3 C are numbered "houses", and in each the first and last word plays on the number: say so where the line shows it. The title of a collection (*ḥꜣ.t-ꜥ m ḥs.wt n.t sḫmḫ-jb*) is one string. The trees of LO2 T speak, drink and threaten to tell. *grḥ* = `הפסקה.`.
- **HR1–HR2.** The good day against the tomb: *šms jb*, *jri̯ hrw nfr*; the scepticism of `A` ("no one comes from there") and its answer in `G` ("I have heard these songs … why?"). Keep each song's own voice; no `הבל`, no `תחת השמש`. `bn.t` = `נֵבֶל` ★.
- **CB1.** A god who hears the poor, the judge, the craftsman, the herdsman; the *tjw* litany `הֵן` and the sunrise refrain: fixed at the first copy.
- **CB2.** Heirs of flesh and of writing: the pyramids fall, the names of the writers are said; keep each building's word apart. Neferti's note: *sr* "foretell" never the root נבא.
- **AT1.** The Great Hymn ↔ Psalm 104 **verse by verse, with what is absent on each side**, in the הקבלה bullets of the columns: write nothing in the line that the psalm says and the wall does not. "One god": *nṯr wꜥ nn ky ḥr-ḫw=f* is `האל האחד, אין אחר חוץ ממנו`; say in the note exactly what the line states (of whom, against what), and claim no monotheism.
  The wall is partly destroyed: which words rest on Bouriant's copy of the 1880s (Davies 1908) belongs in the header, not in brackets that the base does not have. Tag nothing "source" or "borrowed": the relation of the two hymns is debated.
- **AT2.** Formula and variation: the royal protocol is fixed (§17.4). Each official asks for his own things (bread, a burial, the king's favour); say which.

## 6. Fixed in this run (merged by the coordinator after each part)

## 7. The commonest slips so far (check your own part for each)
- (From Round 11's Egyptian run and Round 12 run 2.) 1. Words added without `( )`, small words lost at line ends. 2. A present read as a past, a wish as a fact, *n sḏm=f* as a future. 3. A second Hebrew for one lemma. 4. Plene Hebrew that reads as another word. 5. Notes that claim more than the line, or guess motive, realia or moral. 6. The syntax of
  the German inside the Hebrew line. 7. A bracket for one restored sign, or a wholly restored word unbracketed. 8. `הוא` / `היא` as a needless copula. 9. Reserved words in headings, notes and intros.
- (R1, the love songs; 72 of 237 lines changed: fidelity 35, consistency 7, Hebrew 30.) 1. Relative forms and participles rendered as futures or imperatives. 2. Subject or object misassigned across a line break or a gap. 3. Small words lost: *wj* "me", *m-jm* "there", *m=k* beside *ptr*, *gr* "also". 4. Hebrew that reads as another word (`הכוכבת`, `גווייתי`,
  `ענקיה`, `כדיה`, `שומעי`, `היה` for `הֱיֵה`). 5. Plene suffixes that flip the sex (`מיופייך` said to a man: `מִיָּפְיְךָ`). 6. *m* of identity ("is") read as "in" or "like". 7. *X.wj* / *rḫ wsj* as `מה …`, which reads as a question. 8. Realia added. 9. Notes and headings that guess a motive or say more than the line.
- (R2, the harpers and the writers; 69 of 288 lines changed.) 1. Plene words that read as another word (`לאחר`, `ואחר`, `חתי` "Hittite", `כדור`, `כשכר`, `מועמדים`, `עושן`, `הנוצרת`, `החוזה`, `משורר`). 2. The TLA's sentence division or passive taken over. 3. Statives and negatives in the wrong tense (*n sḏm=f*, *bw sḏm.n=f*, *nn sḏm=f*).
  4. A person ending lost, or a pronoun added. 5. Notes from general knowledge, or claiming more than the line (Khety as author of the *Teaching of Amenemhet*).
- (R3, the hymns; 62 of 214 lines changed.) 1. Hebrew that reads as another word (`כלבך` "your dog", `עורך` "editor", `אני שר` "I sing", `מרצה` "lecturer", `עדי` "witnesses", `ישנה` "old"). 2. *m* of identity or an apposition read as "like" or "in". 3. Genitives and clauses cut at the line end. 4. A suffix given to the wrong noun. 5. Purpose written for cause.
  6. A past *sḏm=f* given as a present. 7. Notes that add doctrine.
