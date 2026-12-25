# Translator brief: Round 13 run 4, the royal inscriptions of the kings of Akkade (2026-12-25)

All paths are relative to `שונות/תרגומי-טקסטים-קדומים/`; run scripts from there with `python3 -I -B`. One translator, in three parts. You write only the `annotated-*` files of your part, the intro files and the project's `project.md`.
Never run git or `build`; never edit a tool, a `renderings.md`, `units--akkade.tsv` or another text. No sub-agent, no background job.

| Part | File (skeleton on disk) | Texts, in this order | Entries |
|---|---|---|---|
| 1 | `אגדות-מלכים/15-כתובות-סרגון-ובניו/annotated-S`, `-R`, `-M.rtl.md` | S2 S3 S6 S8 S9 S11 S16; R2 R4 R5 R6 R8 R9 R18; M1 M6 | 247 |
| 2 | `אגדות-מלכים/16-כתובות-נרם-סין-ובנו/annotated-N1.rtl.md` | N6 N2 N3 N5 (the Great Revolt, Magan, the curse) | 137 |
| 3 | same folder, `annotated-N2`, `-K.rtl.md` | N9 N10 N13 N23 N25 N26; K2 K4 K5 K6 | 141 |

## 0. Read first (all of it binds you)
1. `translation-guidelines.md`: §1; §5.2 from its start to "Sumerian", and "Anzû, the Akkade legends …", "The writings of Lagaš", "Akkadian wisdom and humour"; §6.1–§6.6; in §6.7 the legends, law, prophecy, Lagaš and hymns lines and every harmonization; §6.8; §7.1–§7.3.
2. `אגדות-מלכים/renderings.md` **§17 whole (this run's table: names, fixed strings, titles, gates)**, §13, §11.1–§11.4; `כתבי-לגש/renderings.md` §11.1, §11.3–§11.4.
3. The model of format and depth: `כתבי-לגש/3-לגש-הקדומה/annotated-EN.rtl.md` (case lines in units).
4. Your texts whole in Akkadian before their first line, and §3–§5 here.

## 1. The data (your own reading first)
`<D>` = `/tmp/claude-0/s/798554381046/scratchpad/D/`
- `T--source.txt`: each entry's cases with CDLI's reading; `‹P227509 7:42: …›` = what the tablet itself has where it differs (brackets, a variant); after them the **Sumerian version** and the Sumerian colophons with ePSD2's lemmas and verbal chains.
- `T--copies.txt` (S2, R2, R6, K5, K2): the near-identical inscriptions this one stands for; `+` = a case that does not stand in ours. List the differences that say something in the **נוסחים** bullet of the entry they belong to (`S1`, `R3`, `N28`), and sum them up in the text's head.
- `legend--RA-RB.txt`: the Old Babylonian legend of the Great Revolt with our Hebrew. **It quotes N3's titles and tells N6's revolt**: read it beside them (part 2), and note what the legend kept, changed and misread.
- Dictionaries: `sources/Gelb-1957--Glossary-of-Old-Akkadian--MAD-3/mad3.txt` (**the** Old Akkadian glossary; it quotes these inscriptions as S, R, M, NS., Sks.; an OCR: search by consonants or by a piece of the spelling, `grep -n -i "u-gal-li-ib"`); the eBL dictionary `https://www.ebl.lmu.de/api/words/<lemma> <I|II>` (URL-encode; per word).
- `tools/akk_prec.py '<regex>' …`: how the whole folder rendered a word (give a lemma as the פירוק writes it, or a spelling). `אגדות-מלכים/akkade_tools.py cases '<regex>'` your own case lines so far; `count` the fixed strings; `lexmap`; `verify SR|NS`.
- ★ **The English is apart: `/tmp/claude-0/s/798554381046/scratchpad/E/T--english.txt`. Open it only after your own Hebrew of that whole text is on disk**, then compare case by case. Where you then follow it against your own reading, say so in the bullet (`לפי CDLI`). Do not open `sources/CDLI/…` itself: the English stands beside the lines there. Say in your report if the order was not kept.

## 2. Old Akkadian: what the spelling and the grammar do
- **Signs:** voiced, voiceless and emphatic are not told apart (*ga/ka₃/qa₂*, *ba/pa*, *du/tu₃/ṭu*): *i-di₃-sum₆* = *iddiššum* "gave to him", *a-ka₃-de₃* = *Akkade*. Doubled consonants and long vowels are not written: *u-sa-am-qi₂-it* = *ušamqit*, *i-ik-mi* = *ikmi*. The *s*-signs (*sa si su*) write the later *š* of the suffix *-šu*, of the Š-stem (*u-sa-*) and of *šarrum* (*sar*); the *š*-signs (*ša ši šu*) the determinative pronoun.
- **Logograms** stand in capitals: SAG-GEŠ-RA *enʾar*, ŠU-DU₈-A *ikmi*, I₃-GUL-GUL *iqqur* / *ītabat* "destroyed", I₃-LUḪ *imsi*, A MU-RU *išruk*, REC169 (= KASKAL.ŠUDUL) *tāḫāzum*, KALAM *mātum*, KIŠ *kiššatum*, SUḪUŠ *išdum*, ŠE-NUMUN *zērum*, DUB *ṭuppum*, DUL₃ *ṣalmum*, SA-TU *šadûm* (a pseudo-logogram).
- **The dual is alive**, in verbs (*-ā*: *li-su₂-ḫa*, *li-il-qu₃-ta₂* of two gods; plural *-ū* *li-su₂-ḫu*, *li-il-qu₃-tu* of three) and in the suffix *-šunī* "of the two" (*BAD₃-su-ni*, *IRI{ki}-su-ni*, *u-sa₂-ḫi-su-ni*) beside *-šunu* "of them". Do not take it for a slip. Say it in the פירוק; show it in the Hebrew where the line needs it (`שתי עריהם`).
- **The subjunctive** ends in *-u* or *-ni* (*u-sa-sa₃-ku-ni* "who removes", *i-za-zu-ni*): this *-ni* is not "me".
- **The determinative pronoun is declined:** *šu* (nom.), *ši* (gen.: *in kārim ši Akkade* "at the quay of Akkade"), *ša* (acc.), plural *šūt* (m.), *šāt* (f.). *šu {d}Enlil māḫira lā iddinu-šum* "he to whom Enlil gave no rival".
- **Terminative *-iš*:** *maḫriš* "before", *iliš* "as a god, to be the god", *qātiššu* "into his hand". **Prepositions:** *in* "in, by", *iš-te₄* "with, from", *al* "over", *a-di₃-ma* "as far as", *iš-tum-ma* "from".
- **Moods:** precative *li-*; vetitive *ay / e* + preterite (*a i-di₃-na-sum₆*, *e* DU) `אַל` + future; *lū* + preterite is an assertion about the past, "truly" (`אכן`), not a wish; *lū* + stative likewise. **Quotation:** *-mi*, and *en-ma* (= *umma* "thus") before the speech. Ventive *-am / -nim*.
- **Preterite = past.** *-ma* links; it is not "and then" every time.

## 3. The rules that cost earlier runs the most
- ★ **One segment per case**, joined by ` / `, in the order of the cases, none empty, the entry reads as one Hebrew sentence. `verify` counts. A case with only *u₃*: `ואת` before a definite object, else `ו־`. Where Hebrew cannot keep a word in its case, the smallest word moves and the **הערות** say so. If a unit is cut in the wrong place, say so in the report.
- ★ **Draft unvocalized, in plene spelling, from the first line.** Vocalize a name at its first occurrence in each text, the ★ names always, and a word that reads as another word. Nothing else.
- ★ **Brackets:** `[ ]` marks a whole restored *word*, never part of one: a word with its root signs kept → no bracket; wholly restored → the whole Hebrew word, prefixes inside. `[…]` lost; `…` written and not understood; `⟨ ⟩` left out by the scribe; `( )` what Hebrew needs and the Akkadian lacks (`את`, `של`, `אשר` required by grammar stay unmarked); `?` uncertain reading; `*…*` uncertain translation.
- ★ **The fixed strings of renderings §17.3–§17.4 letter for letter.** They are drafts until you have read the first copy: if the Akkadian does not bear one, change it there and in every copy, and report it. A string not in the table that comes twice: fix it at its first copy and add it to the table in `project.md`.
- ★ **One Akkadian word = one Hebrew word** in both projects; a split only by sense, and recorded. Look a word up (`akk_prec.py`) before fixing it.
- **Who acts, on whom; person; number; tense; stem.** The king's name often stands far before its verb; the object before the verb; a clause has no word for "whom he defeated".
- **Numbers.** The signs of the big numbers are damaged and disputed. Write CDLI's figure (it is in the English file: take the figure after your own line stands), in digits above ten, with `?` where the transliteration has one; a different figure of RIME that CDLI quotes goes into **הערות**. Do not compute a figure of your own in the line. At the end of R4, R6, N2 and N6 say in a note whether the parts add up to the total the king gives.
- ★ **Reserved words** (§17.5, §13.4) are checked by `verify`; keep them out of heads, headings, notes and intros too, except inside a quoted verse or when the note is about the word. If a gate stops the plain right word, that is a **gate bug**: write the plain word and report the licence it needs. Never paraphrase around a gate.
- ★ **Notes state what the line, a dictionary or a text on disk carries.** No background from memory (dates, excavations, statues, routes, "the first … in history"), no famous claims, no guess at motive, no moral judgement of the king or the slain. A claim of the literature only if it is on disk, and named as such.
- ★ **Print every verse before quoting it**: `python3 -I tools/check_bible_quotes.py --show יחזקאל "יט ט"`; write `` `…` (יחזקאל יט:ט) `` with the book's name (`שמואל ב`, no maqaf). Only real contacts, tagged `[cognate]`, `[equivalent]`, `[divergence]`, `[absent]`: a parallel is a shared motif unless there is reason to say more. Ask of each [equivalent] whether your Hebrew made it. Once per motif and text is enough.
- **Hebrew that reads as another word**: read the `>` lines alone at the end. Known: `אלו` (these), `אלה`, `אור`, `סין`, `אומה`, `כיש`, `מרי`, `אבלה`, `בשר`, `נתנו`, `שלו`, `שמו` (they put), `קרב`, `ספר`, `שער` (barley / gate / hair), `עברה`, `בנה` (her son), `הרס` (noun), `לשם` (there), `שנו`.

## 4. The entry and the files
```markdown
### S2.25–30
`case / case / case`                     ← as in the skeleton: never retype it
> ואת / לוגל־זגסי / מלך / …,
- **פירוק:** `ŠU-DU₈-A` – *kamûm* G pret. 3sg "to capture" ("אסר"); `form` – *lemma* … ("Hebrew")
- **שומרית:** only where the Sumerian version says something else, or keeps what the Akkadian lost.
- **נוסחים:** only where a copy or a twin inscription differs in a way that matters.
- **תרגומים:** only a difference from CDLI worth knowing.
- **הקבלה:** [cognate] `…` (יחזקאל יט:ט) – …
- **הערות:** the line on its own terms: the image, the act, the formula; the rendering decision.
- **הערת שוליים:** (few) one sentence the clean translation should carry.
```
**פירוק** segments keep the shape `` `form` – *lemma* … ("Hebrew") `` joined by `; ` (`lexmap` and the gates read them); the Hebrew equals the word in the `>` line. **Be brief:** explain a word once per text; for a repeated string write `כמו ב־S2.12–14` and only what is new. A plain line needs only its פירוק.
The Sumerian-only units (`S11.x38–39` …) open the `>` line with `{שומרית} `. Colophons and captions are part of the witness: translate them; a heading says what they are.
In each file, `<!-- כותרת־נוסח: S2 -->` opens a text: replace `S2` by its Hebrew title (`כתובת 2 של סרגון: …`, what it is about), and after it write `## <from>–<to>: <Hebrew heading>` before each section (the war; the curse; `כתובת הסופר` for a colophon; `כתובות ליד הדמויות` for captions).
Head of each annotated file: `# … – תרגום מוער`, then short paragraphs **נוסח הבסיס** (which tablets or monuments, from the source file's P-numbers; original or Old Babylonian copy, as CDLI says), **סימנים** (what ` / ` means), one on the texts on their own terms, **מה הושמט** (the twins each text stands for), **שמות**; `---`.
`translation--intro.rtl.md` in each project folder (opens `# <title>`): 10–16 lines of Hebrew: who the kings are (only what the texts say of them), what the texts are and how they reached us, how to read the cases and the marks, what was left out and by which rule (the coordinator adds the rule's figures). No claim the lines do not carry.

## 5. Look for (a coordinator's guess until you read the line; never "translate as")
- S2 12–34 the captured king led in a neck-stock to Enlil's gate; 59–61 the weapons washed in the sea; 100–108 Kiš restored, and who settles whom; 120–131 the statue "set aside" and the last curse, walking before the god. The Sumerian says "Uruk, its city he destroyed" first: compare the order.
- S8, S9: captions of a relief: booty bearers, governors, a judge, a brother of the king. S11: ships of far lands at the quay of Akkade; Sargon bows to Dagan; 5,400 men eat before him daily. The Sumerian curse stands alone. S16: Enḫeduana's disc.
- R4, R6: what happens to the men led out of the cities (*karāšum*); the oath by Šamaš and Ilaba that the numbers are no lies; the man who says "this is my image". R8: which allies R6 does not name; the stones. R9 what the king "holds" for Enlil. R18 a statue of a metal no one had used; what *DA-iš ilī* and *šum-šu ušāmid* mean.
- M1: the crossing of the sea; "to the mines of silver"; the black stones. M6 the temple.
- N6, N2: the kings the rebels raised; the lists of cities; the battle in the fields of Sîn; the river filled with the dead; Amar-girid's appeal to the lords of the Upper Lands and why they refuse; what is said of the emblems of the gods.
- N3: the name of the object is a sentence; "since the creation of the people"; the *andurārum*; the two versions of the curse (N3, N5): the furrow (*si-ri₂-iḫ-su*) and the offspring (*pi-ri₂-iḫ-su₄*) are one sign apart.
- N10 (Bassetki): who asks whom, for what; the list of cities and gods; the house in the midst of Akkade. N13 the lord of Magan and the stone. N23 the wild bull, struck down by the king himself, and his image. N25 the road no king had gone. N26: Dagan's weapon; from the front of the Euphrates to Ulisum; "thus Narām-Sîn"; the heights of the walls in cubits: a description of the picture.
- K5 the sources of the Tigris and the Euphrates; K4 their water; K6 the man who tells another to erase the king's name.
- The ancient mind, for the notes and key findings: a victory counted, sworn to and shown to a god; the name as a thing that can be erased, exchanged, set; the image that says "I"; the city as a person that is slain; the god chosen as a people chooses a king.

## 6. The commonest slips so far (check your own part for each)
1. Notes, headings and intros that claim more than the line. 2. Plene Hebrew that reads as another word. 3. Brackets inside a word, a restored word unbracketed, a doubt that stands only in the note. 4. The edition's reading taken over without a star or a word in the bullet. 5. Person, number, tense; an object read as a subject. 6. Small words lost (*-ma*, *u₃*, *su₄-a*, suffixes, *ka₃-la*) or added without `( )`. 7. One formula in two wordings; a second Hebrew for one lemma. 8. The dative before the verb (`לו בנה` reads "his son"). 9. A Hebrew idiom that builds the parallel the note then records. 10. "Occurs nowhere else" after reading the first hits only.

## 7. Deliver (each part)
1. **Save each text to disk as soon as it is drafted** (a long one: each section, ≤ 25 entries): a stop can come at any time.
2. Three separate readings of your own: fidelity against the Akkadian (and the Sumerian); consistency (`count`, `lexmap`, `verify`'s "one case line, n renderings"); the Hebrew alone, aloud.
3. `project.md` (create it if missing, English): `# …`, `## Scope`, `## Decisions` (numbered, one line each; the table of repeated strings beyond §17.3), `## Proposals` (words and strings that will recur), `## Key findings` (the ancient mind first, then the Bible; at most ten lines a king), `## Parallels index` with one table under `### Parallels index (<file key: S, R, M, N1, N2, K>)`: `| Line | Source | Hebrew rendering | Bible | Tag | Comment |`.
4. `akkade_tools.py verify SR|NS`: 0 problems but gate bugs you report; `python3 -I tools/check_bible_quotes.py <your files>`: 0.
5. Report in under 300 words: entries done, strongest findings, changed strings, gate bugs (the word and the licence it needs), open points, whether the English waited.
