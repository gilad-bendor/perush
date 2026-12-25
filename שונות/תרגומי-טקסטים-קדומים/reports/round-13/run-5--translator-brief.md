# Translator brief: Round 13 run 5, the Late Egyptian tales, Wenamun, Kadesh, the letter of Hori (2026-12-23)

One translator at a time; the coordinator's prompt says which KEYs are yours. `<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/חכמה-ובריאה-במצרים`, `<DATA>` = `/tmp/claude-0/s/172688501998/scratchpad/data`. Run every script from `<C>` with `python3 -I -B egypt_tools.py …` (with `export LC_ALL=C.UTF-8`).
**Never** run git (not even `status`), never start a sub-agent, never edit a tool, the corpus `renderings.md`, the guidelines, generated files or a text that is not yours. Never ask questions: decide, record, go on.

| Key | Text | File in `<C>` | Lines |
|---|---|---|---|
| HS1 HS2 | the Contendings of Horus and Seth | `28-מריבת-חורוס-וסת/annotated-<KEY>.rtl.md` | 94, 105 |
| DP TF JP | the Doomed Prince; Truth and Falsehood; the Taking of Joppa | `29-סיפורי-הממלכה-החדשה/` | 72, 71, 41 |
| WN1 WN2 | the Report of Wenamun | `30-מסע-ון-אמון/` | 60, 84 |
| KD1 KD2 KB | the Poem (two parts) and the Bulletin of the battle of Kadesh | `31-קרב-קדש/` | 73, 58, 45 |
| HO1 HO2 | the letter of Hori, pAnastasi I | `32-מכתבו-של-חורי/` | 130, 101 |

## 0. Read first, in this order (all of it binds you)
1. `<R>/translation-guidelines.md`: §1; in §5.2 the ★ rules and the Egyptian paragraphs ("Egyptian tales", "The Egyptian discourses and the Late Ramesside Letters", "Papyrus Bremner-Rhind", "The Egyptian songs and hymns"); §6 whole except the entries of §6.7 on other languages (read its Egyptian entries and "Cross-corpus harmonization after Round 10 / 11 / 12"); §7.2.
2. `<C>/translator-brief--egyptian.md` §3 (the entry, line by line), §4, §9 (brackets), §14 (brackets with examples).
3. `<C>/renderings.md`: §2, §3, §3a (Late Egyptian above all), §4, §5, §6, §11 (the tales: §11.6–§11.7 the Two Brothers), §15.6.5–§15.6.8, §16.7.15, and **§18 whole**. §18's tables are drafts to be checked at the first occurrence; "look for" is never "translate as".
4. Your project's `project.md` (and the sections of the translators before you), and as a model of format one finished stretch of Late Egyptian prose: `4-מעשה-בשני-האחים/annotated-TB.rtl.md`, entries 1,1–3,10.
5. Your text whole in the Egyptian, before its first line.

## 1. The data: your own reading first
- `<DATA>/KEY--source.txt`: every line with each word's lemma id, morphology and the TLA's German gloss in context (a dictionary aid, not a translation: parse the form yourself), the lines of the corpus that repeat it with their Hebrew, and at the end the other copies (Kadesh, Hori).
- `<DATA>/KEY--precedents.txt`: every lemma of the text with the Hebrew the corpus already gave it, commonest first. **One Egyptian lemma = one Hebrew word**: follow it, or record the reason. `lexmap <tla id>`, `lex '<regex>'`, `grep '<Hebrew regex>' --all` for more.
- `<DATA>/KEY--german.txt`: the TLA's German sentences. ★ **Open it only after your own Hebrew of that section (a column, a scene) is saved to disk**; then compare sentence by sentence. It is the main source of false echoes: check its negations, tenses, "will", "möge", relative clauses and restorations against the forms. **Where your line follows it on a point you could not decide yourself, say so in the line's bullet** (`לפי TLA`).
- **Loanwords and Canaanite names:** a Hebrew cognate is a finding, never a guess. Check it in `Burchardt 1909` (page images `/tmp/claude-0/s/172688501998/scratchpad/burch/p-NNN.png`, open them with Read; **NNN = page of Part II + 76**; the head of each page gives its numbers: p-082 has 85–103, p-110 has 640–658; the entries stand in the Egyptian order ỉ y ʿ w b p f m n r h ḥ ḫ s š q k g t ṯ d ḏ; the Canaanite index by the Hebrew alphabet begins at p-140) and cite it `Burchardt 1909, מס' N`. If the word is not there or he doubts, the note says that. `[cognate]` only when the dictionary has the equation; and the verse only if the Hebrew word stands in it.
- Hori only, **after drafting a section**: `<R>/sources/Gardiner-1911--Egyptian-Hieratic-Texts/gardiner-1911_ocr.txt` (public domain; the Hebrew in its notes is garbled): you may quote it exactly, as Gardiner 1911.
- No other translation is on disk (not Lichtheim, Simpson, Wente, Gardiner 1932, Schipper, Fischer-Elfert, Kitchen, von der Way, Hoch): never quote or paraphrase one from memory, and never credit one.

## 2. The rules that cost earlier runs the most
- ★ **Draft unvocalized, in plene spelling, from the first line.** Vocalize only a name at its first occurrence in the file, the ★ words always, and a word that would be read as another word.
- ★ **Brackets by word**: the word, or most of it, restored → the whole Hebrew word in `[ ]`; a sign, an ending or a suffix restored → nothing; `[…]` for a lost stretch; never a bracket inside a Hebrew word. `⟨ ⟩`, `( )`, `⸢ ⸣` of the base are not carried over; `{ }` is left out. `( )` in Hebrew = what you added. `…?` = written but not understood.
- ★ **One source line = one Hebrew line**, every content word there, none added, in the order of its images; a sentence that runs over the line end keeps its break. Small words get lost most: *ꜥn* "again", *gr* "too", *m-rʾ-ꜥ* "also", *ḏs* "himself", *nb* "every", *yꜣ* "indeed", *pꜣy=j* "my", *zp-2*.
- ★ **Tense and mood** (`renderings.md` §3a, and the corpus practice of §15.6.8): Late Egyptian narrative *jw=f ḥr sḏm* that continues a past story is a **past** (`והוא שמע`), not a participle; the First Present (*tw=j*, *sw*) → a participle; *jw=f r sḏm* → a future; the conjunctive *mtw=f* carries on the form before it; *j:jri̯=f sḏm* stresses the adverb; *bw-pw=f sḏm* → a past negation; *bw jri̯=f sḏm* → "he does not / never"; statives → a state; *jmi̯* / *m-jri̯* → a command. A wish must sound like a wish; a fact must not.
- ★ **Who speaks, to whom, about whom.** These tales are dialogue: `=f` after `=f` changes its man inside a line. Where the Egyptian is ambiguous keep it so, or put the name in `( )`; name the speaker in the section's heading, not in the line.
- ★ **Reserved words** are checked by `verify`; keep them out of headings, notes and intros too, except inside a quoted verse or where the note is about the word. If a gate stops the plain right word, **write the plain word and report the gate bug with the licence it needs**; never paraphrase around a gate.
- ★ **Notes state what the line, a dictionary (the lemma's gloss, Burchardt) or a text on disk carries.** No background "facts" from memory (dates, reigns, geography, what "scholars think"), no famous claims, no reading of motives, no moral judgement, no "the first in history". If a claim of the literature must be named, name it as the literature's, and only if you are sure of it.
- ★ **Sex and violence** (HS1 4,2; HS2 9,7–9,9, 11,2–12,12; TF 4,4–4,5): the line says what the papyrus says, plainly; the note says it in one plain sentence. Neither softened nor sharpened, no comment, no joke added.
- ★ **Print every verse before quoting it**: `python3 -I <R>/tools/check_bible_quotes.py --show "שמואל א" "י י"`; write `` `…` (שמואל א י:י) `` with the book's name, whole words, exactly as printed. Only real contacts: a **shared motif** unless the line and a dictionary say more; and say what is *absent* on each side. The literature's famous parallels are checked in the very line first.
- ★ **Fix every refrain, title and repeated string at its first copy** (read all copies first), and copy it letter for letter. List them in `project.md`.
- **Hebrew that reads as another word**: read the `>` lines alone at the end. Known here: `חתי`, `מהיר`, `קדש`, `גבל`, `צר`, `חורי`, `אמת` (the brother), `שלח` / `שלך`, `הנה` / `הֵנָּה`, `ענה`, `שר`, `נגר`, `עצמו`, `אחר`, `היה` for `הֱיֵה`, `בוא`, `קרא`, `לקח`, `עליו`, `ידו`, `כלי`, `עם`, `אם`, `אלי`, `דין`, `כתב` / `כתבו`.

## 3. The entry
```markdown
### 1,3
`@`
> העברית
- **פירוק:** `form` – *lemma* "gloss" in Hebrew, the form where it decides ("Hebrew"); `form` – … ("Hebrew")
- **תרגומים:** TLA: „…" – only where it differs or decides something.
- **הקבלה:** [equivalent] `…` (שמואל א י:י) – …
- **הערות:** the line on its own terms: the image, the wordplay, the realia the line itself shows; the decision taken.
- **הערת שוליים:** (few) one sentence the clean translation should carry.
```
`fill` replaces `` `@` `` by the base line (never retype it). **פירוק** segments keep the shape `` `form` – … ("Hebrew") `` joined by `; ` (`lexmap` reads them): the Hebrew in quotes equals the word in the `>` line; a grammar note never stands in `("…")`. Every content word and every form that decides a tense; a suffix pronoun or a plain article needs no segment of its own. A repeated line: "כמו בשורה N" and only what is new. **Be brief**: a plain line needs only its פירוק.
The file's header, in Hebrew: `# <title> – תרגום מוער`, then short paragraphs (**נוסח הבסיס**, **סימנים**, **מה הושמט**, **שמות**), `---`, then a heading `## <from>–<to>: <Hebrew heading>` before each scene (where a scene ends inside a line, the heading stands before the first line that is wholly the new one's, and a note says so). The entries' labels are exactly the labels of the source file, in its order.
The introduction of the clean translation: `<project>/translation--intro-<KEY>.rtl.md`: a title line `# …`, then 5–10 lines of Hebrew: what the text is, who speaks, what happens, the manuscript and date as the TLA's record has them, the signs, what was left out. No paragraph opens with bold text. No claim the lines do not carry. For the second key of a text: two lines only.

## 4. Deliver (each KEY)
1. **Save each scene to disk as soon as it is drafted** (a stop can come at any time); then `fill`, then open the German for that scene, compare, correct; then `verify KEY`.
2. Three separate readings of your own: fidelity against the Egyptian; consistency (precedents, repeated strings, `verify`'s notes); the Hebrew alone, aloud, without the source.
3. In `project.md`, above `## Parallels index`, a section `## <KEY>` with **Decisions** (numbered, one line each: the choice, the alternative, the reason), **Fixed strings**, **Proposals** (words that will recur, one line each, with lemma ids), **Key findings** (the ancient mind first, then the Bible; at most ten lines), **Open points**.
4. `build KEY`; `verify KEY --strict`: 0 problems but the ones you report as gate bugs; `python3 -I <R>/tools/check_bible_quotes.py <your files>`: 0.
5. Report back in under 300 words: lines done, whether the German stayed closed until each scene was on disk, the strongest findings, gate bugs (the word, the licence), open points.

## 5. What to look for, by text
- **HS1–HS2.** A lawsuit told as a comedy of the gods: letters, islands, ferries, oaths, changes of shape. The registers shift (a hymn in a letter's address, slang in a quarrel): let them. jꜣw,t "office" and jꜣw,t "herd" sound the same, and Isis's trap in 6,8–7,12 stands on it: find a way that a Hebrew reader catches it, in the line if the Hebrew allows it honestly, else by a footnote. Eighty years, and the same formulas each time: every "great cry", every "to the place where … was" one string.
- **DP.** Fates and names of beasts; the frame formulas of the Two Brothers. The end is lost: do not guess it. **TF.** Two brothers named Truth and Falsehood; the ox of 9,1–9,5 answers the knife of 10,3–10,5, word for word: build a table of the two before the first line. **JP.** A ruse of war; the opening is lost.
- **WN1–WN2.** The report of a man in trouble, in the plain Late Egyptian of the letters (§15.6.5): dry, precise, with sums. Its ironies are in what the men say; never explain a joke in the line. The youth seized by the god (1,38–1,40): what the verb says, no more. Lines 1,23–1,35 are broken: never bridge them.
- **KD1–KD2, KB.** Two accounts of one day: the Poem and the Bulletin. Where both tell the same thing in the same words, the same Hebrew. The prayer (S2,3–S3,5) and its answer are the heart: the king reproaches a god with his gifts. The papyrus is a school copy with slips: say what the stone has where the sense hangs on it. The epithets of the king are strings.
- **HO1–HO2.** A scribe mocks a colleague: politeness, then acid. The arithmetic problems (13.5–17.2) to the last digit; the tour of Canaan (18.7–27.9): every town its Hebrew name where the dictionary has one; 23.5 holds a Canaanite sentence in Egyptian letters: give the Egyptian spelling, Burchardt's words one by one, and leave open what he leaves open. Rhetorical negatives ("you have not gone to …") are negatives.

## 6. Fixed in this run (merged by the coordinator after each part)
- The whole run: `renderings.md` §18.5 items 1–5 (read them whole), and the fixed strings in the `project.md` of projects 28–32. They bind you wherever the Egyptian is the same.

## 7. The commonest slips so far (check your own part for each)
- (Translator 1.) Footnotes that explain with general knowledge ("Seth fights the serpent every night") instead of the line; reserved words in headings (`משפט`); `lexmap` run on half the shared words only: run it over all of them.
- **(Review 1: Horus and Seth, the tales; 84 of 383 lines changed, 22 %.)** 1. Unvocalized Hebrew that reads as another word (`נעשה` "was done", `לא אוכל` "I cannot", `לנחש` "to guess", `לחזק` "to strengthen", `מוצא` "origin", `וגבר` "and a man"). 2. Small words lost or swapped: ḫr `והרי`, jstw `ואכן`, a second ḏs, ḥr "face", mjnꜣ "so". 3. A genitive *n* read as "for" or "to". 4. Brackets on written words, or missing on restored ones. 5. A second Hebrew word for one lemma (ꜥš, ḫtm, mjnꜣ, mw, nḥm). 6. *m-ḏr* + past and past relatives put in the present. 7. A verb sharpened, or a word added without `( )`. 8. Notes and intros with general knowledge or motives; a date misread from the TLA's record. 9. A departure from the TLA not stated.
- **(Review 2: Wenamun, Kadesh; 79 of 320 lines changed, 25 %.)** 1. Unvocalized words misread (`כוחו כשל` "his strength failed", `מתת` "gift", `אבני עד`, `היו` / `היה` for a command, `ירד`). 2. The TLA followed in silence against the grammar (a relative clause made a future). 3. Another copy's text, or a guess, put in this copy's line or heading. 4. *m* "namely, consisting of" read as "with". 5. Restored words without brackets. 6. Past forms as presents. 7. ḫpr "begin" lost. 8. Facts from memory in the notes. 9. `[…]` of the base that is not a loss.
- (Translators 2 and 3.) A `[…]` of the base that stands between two readings of the same words (the TLA's "or") taken for a lacuna, or both readings translated; `נתן ל…` for "caused that" (it reads "allowed"); late scenes read fewer times than the first; notes not read separately; comparisons known only from the literature.
- (Round 12 run 4, three reviews, 203 of 739 lines changed.) 1. Relative forms and participles rendered as futures or imperatives. 2. Subject or object misassigned across a line break or a gap. 3. Small words lost: *wj* "me", *m-jm* "there", *gr* "also". 4. Hebrew that reads as another word. 5. *m* of identity ("is") read as "in" or "like". 6. Words added without `( )`, realia added. 7. The TLA's sentence division or passive taken over.
  8. Statives and negatives in the wrong tense. 9. Genitives and clauses cut at the line end; a suffix given to the wrong noun. 10. A second Hebrew for one lemma. 11. `הוא` / `היא` as a needless copula. 12. Notes, headings and intros that guess a motive, bring a fact from memory, or say more than the line. 13. A bracket for one restored sign, or a wholly restored word unbracketed.
