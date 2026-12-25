# Translator brief: Round 13 run 1, the writings of Lagaš (2026-12-23)

One translator at a time; the coordinator's prompt says which texts are yours. All paths are relative to the folder root `שונות/תרגומי-טקסטים-קדומים/`; run every script from there with `python3 -I -B`.
Never run git or `build`; never edit a tool, `כתבי-לגש/renderings.md`, `units.tsv`, the guidelines or a text that is not yours. No sub-agent, no background job.

| Key | Text | File (skeleton on disk) | Entries |
|---|---|---|---|
| GS | fifteen statue inscriptions of Gudea (A–I, K, M–Q) | `כתבי-לגש/2-פסלי-גודאה/annotated-GS.rtl.md` | 246 units, 1,144 case lines |
| EN | Enmetena's border cone | `כתבי-לגש/3-לגש-הקדומה/annotated-EN.rtl.md` | 46 units, 223 |
| U1, U3 | Uru-inimgina's reforms, two versions | same folder, `annotated-U1`, `-U3` | 76 + 30 units, 334 + 144 |
| U5 | the lament over Lagaš | same folder, `annotated-U5` | 23 units, 105 |
| NSA | Nanše A | `כתבי-לגש/4-המנוני-הצדק/annotated-NSA.rtl.md` | 251 lines |
| HSA | Ḫendursaĝa A | same folder, `annotated-HSA` | 200 lines |

## 0. Read first (all of it binds you)
1. `translation-guidelines.md`: §1; §5.2 from its start to "Sumerian", and "The Sumerian companions", "Inana's hymns and songs", "Sumerian companions II", "Ur III kingship"; §6.1–6.6; in §6.7 the Sumerian rows and **every harmonization** (the last two above all); §6.8; §7.2.
2. `כתבי-לגש/renderings.md` whole: §11 is yours, §1–§10 (the Cylinders) bind it.
3. One finished stretch as the model of depth: `כתבי-לגש/1-גליליות-גודאה/annotated-A2.rtl.md`, entries A.xii.12 – A.xiv.13 (but be briefer, §3 below).
4. Your text whole in the Sumerian before its first line.

## 1. The data (your own reading first)
`<DATA>` = the folder named in the prompt.
- `KEY--source.txt`: every case line (or verse) with ePSD2's **lemma and morphology** (`lemma[gloss]POS{prefixes:~;suffixes;base}`) and the other edition's reading where it differs (`‹CDLI: …›`). Read the morphology before you parse a chain; where you depart from it write "ניתוח שלנו". A gloss is a dictionary's, not the sense in the line.
- `KEY--related.txt`: the lines of the folder that contain this line or nearly equal it, with their Hebrew. **Copy it where the Sumerian is the same.** (Similar letters are not always the same words: read the Sumerian.)
- `KEY--english.txt`: the modern English. **Do not open it until your own Hebrew of that whole text (or of the stretch, ≥ 30 entries) is on disk.** Then compare line by line; it is the main source of false echoes ("holy", "slave", "made a covenant", "righteous", "sacred").
- `tools/sux_companions.py src 'word1' 'word2' … 6`: how the folder rendered a Sumerian word (ETCSL spelling: *dug₄*, *šag₄*, *kug*, *ĝ*). Many words at once.
- `כתבי-לגש/lagash_tools.py cases KEY '<regex>'` (your case lines with their Hebrew so far), `grep KEY '<Hebrew>'`, `lexmap KEY`, `rel KEY FROM TO` (hymns), `verify KEY`.

## 2. The rules that cost earlier runs the most
- ★ **Case lines (GS, EN, U1, U3, U5):** one segment per case line, joined by ` / `, in the order of the cases, none empty; the whole entry reads as one Hebrew sentence (renderings §11.1). `verify` counts the segments. If a unit is cut in the wrong place, say so in the report; do not merge or split entries.
- ★ **Draft unvocalized, in plene spelling, from the first line.** Vocalize a name at its first occurrence in the text (for GS: in each statue's first use of a name that is new in the file only), the ★ names and traps always, and a word that reads as another word.
- ★ **Brackets** (guidelines §6.8): `[ ]` marks a whole restored *word*, never part of one. A restored sign, prefix or ending in a clear word → no bracket; a restored verb stem or a wholly restored word → the whole Hebrew word. `[…]` lost; `…` written and not understood; `⟨ ⟩` left out by the scribe; `( )` what Hebrew needs and the Sumerian lacks (`את`, `של`, `אשר` required by grammar stay unmarked); `?` uncertain reading; `*…*` uncertain translation. ⸢ ⸣ is not marked. Where the source line has no bracket but CDLI's reading has one, the word is broken: bracket it.
- ★ **Every content word there, none added.** Small words get lost most: *-bi* "that", *-ani* "his", *u₃*, *-gin₇*, numerals, reduplication. A doubled *marû* stem (*gi₄-gi₄*) is one Hebrew verb; a doubled *ḫamṭu* or adjective is a real plural.
- ★ **Fix every repeated string at its first copy** and copy it letter for letter afterwards. Before the first line list the repeated strings of your text with their Hebrew in the `project.md` (a table under `## Decisions`), starting from renderings §11.3.
- ★ **Look a word up before fixing its Hebrew** (`src`). One source word = one Hebrew word in all the texts of this run; a split only by sense, and recorded.
- **Who acts, on whom; person; tense; mood.** The agent *-n-* is a person, *-b-* a thing or a group; the second person hides in *-e-* (*mu-e-*, *ba-e-*, *mu-ra-*). *ḫamṭu* → past, *marû* → present / future or participle; *ḫe₂-* + *marû* a wish, + *ḫamṭu* often affirmative (`אכן`); *na-* + *marû* `אַל`, + *ḫamṭu* affirmative; *nu-* `לא`; *ga-* cohortative; *u₃-* "when / after". A line-final *-a-am₃* is a plain past.
- **Early Dynastic writing** (EN, U1, U3, U5) leaves prefixes, endings and case markers unwritten (*e-*, *i₃-* for later *mu-un-*, …). What is written is translated; what we supply is said in the **פירוק** ("לא כתוב; ניתוח שלנו" or "לפי ORACC"). Where both readings of a line are possible, choose, mark `?` and give the other in **הערות**.
- ★ **Reserved words** are checked by `verify`; keep them out of headers, notes and intros too, except inside a quoted verse or when the note is about the word. If a gate stops the plain right word, that is a **gate bug**: write the plain word and report the licence it needs. Never paraphrase around a gate.
- ★ **Notes state what the line, a dictionary or a text on disk carries.** No background "facts" from memory (dates of excavation, rituals, economics, "the first … in history"), no famous claims, no moral judgement of the people in the text. A claim of the literature is named as such ("המחקר מכנה זאת …") and only if it is on disk. No quotation of a scholar from memory: on disk are only the English files.
- ★ **Print every verse before quoting it**: `python3 -I tools/check_bible_quotes.py --show דברים "כד יז"`; write `` `…` (דברים כד:יז) `` with the book's name (`שמואל ב`, no maqaf). Only real contacts: a parallel is a shared motif unless there is reason to say more. No tag on lines without one.
- **Hebrew that reads as another word**: read the `>` lines alone at the end. Known: `אלי`, `אלה`, `אור`, `איננה`, `אותו`, `עמה` / `עמו`, `אותה` / `אוֹתָהּ`, `מלכו` (they ruled), `באו`, `אומה`, `אשה`, `לשם` ("there"), `שמו` (they put), `נתנו`, `בנה` (her son), `אמה`, `שמן`, `עלה`, `כלה`, `שכר` (hire), `חלב`, `קב`, `עברה`, `ספר`, `שער` (barley / gate / hair).

## 3. The entry
```markdown
### 28–33
`case / case / case`                     ← as in the skeleton: never retype it
> העברית / של כל / שורת־תא,
- **פירוק:** `form` – lemma "gloss", the chain, case ("Hebrew"); `form` – … ("Hebrew")
- **תרגומים:** only where the English or the other edition's reading differs or decides something.
- **הקבלה:** [equivalent] `…` (ירמיהו כב:ג) – …
- **הערות:** the line on its own terms: the image, the realia, the wordplay; the rendering decision.
- **הערת שוליים:** (few) one sentence the clean translation should carry.
```
**פירוק** segments keep the shape `` `form` – lemma … ("Hebrew") `` joined by `; ` (`lexmap` reads them); the Hebrew in quotes equals the word in the `>` line. **Be brief**: explain a word once per text; for a repeated string write "כמו ב־B.21–27" and only what is new. A plain line needs only its פירוק.
The file's header, in Hebrew: `# … – תרגום מוער`, then short paragraphs **נוסח הבסיס**, **סימנים** (for the case lines: what ` / ` means), one paragraph on the text on its own terms, **שמות**; `---`; then a heading `## <from>–<to>: <Hebrew heading>` before each section (GS: `## A: פסל א – <what it is>` opens each statue, with sections inside the long ones, B and E; an episode; a law; a theme).
The introduction of the clean translation: `translation--intro.rtl.md` in the project folder for the project (title `# …`), and `translation--intro-KEY.rtl.md` for each text (title `## …`): 5–10 lines of Hebrew each: what the text is, who speaks, what happens, the object and date only as CDLI's or ETCSL's file has them, the marks, what was left out and by which rule. No claim the lines do not carry.

## 4. Deliver (each part)
1. Entries, header, headings, intros. **Save each section (≤ 25 entries) to disk as soon as it is drafted**; a stop can come at any time.
2. Three separate readings of your own: fidelity against the Sumerian; consistency (`lexmap`, `cases`, `verify`'s "one case line, n renderings" notes); the Hebrew alone, aloud (`tools/sux_companions.py heb FILE`).
3. The project's `project.md` (create it if missing; English): `# …`, `## Scope`, `## Decisions` (numbered, one line each, with the table of repeated strings), `## Proposals` (words and strings that will recur in the later texts), `## Key findings` (the ancient mind first, then the Bible; at most ten lines a text), `## Parallels index` with one table per text under `### Parallels index (KEY)`: `| Line | Sumerian | Hebrew rendering | Bible | Tag | Comment |`.
4. `lagash_tools.py verify KEY`: 0 problems but the ones you report as gate bugs; `python3 -I tools/check_bible_quotes.py <your files>`: 0.
5. Report back in under 300 words: entries done, strongest findings, gate bugs (the word and the licence it needs), rows of renderings §11 you changed, open points.

## 5. Fixed in this run (merged by the coordinator after each part)
After GS (renderings §11.2–§11.4 hold them; the table of strings with all its copies: `כתבי-לגש/2-פסלי-גודאה/project.md`, Decisions): `מַלְכּוֹ` always vocalized; the dative after the verb (`בנה לו`, never `לו בנה` / `לה בנה`); *niĝ₂-erim₂* `רֶשַׁע`; *zi-re* `שבר`, *la₂* `המעיט`, *us₂* of animals `אחריהם הוליך`; the offices *šagina* `מצביא`, *nu-banda₃* `ממונה`, *ugula* `מפקח`, *lu₂ zig₃-ga* `מגויס`.

After EN (renderings §11.4, the first three rows; the table with all copies: `כתבי-לגש/3-לגש-הקדומה/project.md`): *im-dub-ba* / *in-dub-ba* `תל־הגבול`; *a₂-zi* `אלימות` (the coordinator's alignment with the other corpora, was `חבלה`); *ḫa-lam* `איבד`; *saĝĝa* `מנהל־המקדש`; *šu … ti* `בידו לקח`; *barag* `דוכן`; *gul* `הרס`; *izi … sum* `אש נתן ב־`; *pad* `עקר`; *kar(-kar)* `נמלט` / `גזל`.

## 6. The commonest slips so far (check your own part for each)
From Round 12's reviews: the agent *-b-* given to a person; plene Hebrew that reads as another word; a *ḫamṭu* rendered as a participle; a second Hebrew for one lemma; unmarked additions, a lost locative; ETCSL's "when", "but", "me" added without a mark; an infinitive read as an imperative; notes that claim more than the line, that guess motive, realia or moral; a wholly restored word left unbracketed, or a bracket for one restored sign.
From GS: `לה בנה` ("her son"), `הַשָּׂם` for a passive, a subject-less `הוא` at a joint; a stray dash beside a comma.
From EN: a claim that a word "occurs nowhere else" after reading only the first hits of a search (read them all, or do not claim).
