# Translator brief: Round 12 run 2, the Sumerian companions II (2026-12-23)

Texts in four corpora, one translator at a time. The coordinator's prompt says which texts are yours. All paths are relative to
the folder root `שונות/תרגומי-טקסטים-קדומים/`; run every script from there with `python3 -I -B`. Never run git, never run `build`,
never edit a tool, a corpus-level `renderings.md`, the guidelines or a text that is not yours.

| Key | Text | Files | Verify with |
|---|---|---|---|
| LNI, LER | the Laments for Nibru and Eridug | `קינות-על-ערים/4-הקינה-על-ניפור/annotated-1`, `-2`; `…/5-הקינה-על-ארידו/annotated` | `קינות-על-ערים/lament_tools.py verify KEY` |
| DGA, IBL | Dumuzid and Ĝeštin-ana; Inana and Bilulu | `העולם-התחתון/7-דומוזי-וגשתין-אנה/annotated`, `…/8-איננה-ובילולו/annotated` | `העולם-התחתון/netherworld_tools.py verify KEY` |
| NAN, NAW | Lu-diĝira's elegies on his father and his wife | `קולות-היום-יום/4-קינותיו-של-לו-דינגירה/annotated-NAN`, `-NAW` | `קולות-היום-יום/kol_tools.py verify KEY` |
| MH | A Man and his God | `ספרות-החכמה-והצדיק-הסובל/9-אדם-והאל-שלו/annotated-MH` | `ספרות-החכמה-והצדיק-הסובל/wisdom_tools.py verify MH` |
| P4 P5 P8 P13 | proverb collections 4, 5, 8, 13 | `קולות-היום-יום/2-משלים-שומריים/annotated-c4`, `-c5-1`, `-c5-2`, `-c8`, `-c13` | `קולות-היום-יום/kol_tools.py verify KEY` |

(All files end in `.rtl.md`. The skeletons are on disk with the exact base lines and `> [טרם תורגם]`.)

## 0. Read first, in this order (all of it binds you)
1. `translation-guidelines.md`: §1; §5.2 from its start to "Sumerian" and "Organizing a run", "The Sumerian companions", "Inana's hymns and songs", "The
   Sumerian myths of the gods"; §6 whole (in §6.7 the Sumerian rows and **every harmonization**, above all "after Round 10" and "after Round 11"); §7.2.
2. `harmonization--2026-12-23.md`, its batch B (Sumerian).
3. Your corpus: `renderings.md` whole (for the netherworld corpus: §1–§4, §10, §11 on the Sumerian text, §13, §14; for the wisdom corpus: §2, §3, §8, §11.5, §11.14–11.16),
   the project's `project.md`, and one finished annotated file of the same corpus as the model of format and depth.
4. Your text whole in the Sumerian before its first line.

## 1. The data (your own reading first)
`<DATA>` = the folder the coordinator names in the prompt. Per key:
- `KEY--source.txt`: every line with ETCSL's lemmas `lemma[label]`. The label is a dictionary gloss, not the sense in the line. No ORACC, so no morphology: parse every chain
  yourself and write "ניתוח שלנו" where a reading rests on it.
- `KEY--related.txt`: near-identical lines already translated in the folder, with their Hebrew. **Copy it where the Sumerian is the same**; change exactly what differs.
- `KEY--etcsl-english.txt`: ETCSL's English. **Open it only after your own Hebrew of that section is on disk**, then compare line by line; it has served as the main source of false echoes.
- `tools/sux_companions.py src 'word1' 'word2' … 6`: how the whole folder rendered each Sumerian word (one second for many words: give a section's words at once).
  `lexmap FILE…`: your lemmas ↔ Hebrew both ways. `heb FILE FROM TO`: the Hebrew alone.

## 2. The rules that cost earlier runs the most
- ★ **Draft unvocalized, in plene spelling, from the first line.** Vocalize only a name at its first occurrence in the text, the ★ names and traps always, and a word that reads as another word.
- ★ **Brackets** (guidelines §6.8). `[ ]` marks a whole restored *word*, never part of one: a restored sign, prefix or ending in a clear word → no bracket; a restored verb stem or a wholly restored word → the
  whole Hebrew word; never `ה[בית]`. A lost word or stretch `[…]`; a written sign nobody reads (X) `…`; `⟨ ⟩` what the scribe left out; `( )` what Hebrew needs and the Sumerian lacks
  (every added `את`/`של`/`אשר` that Hebrew grammar simply requires stays unmarked); `?` uncertain reading; `*…*` uncertain translation. ⸢ ⸣ is not marked.
- ★ **One Sumerian line = one Hebrew line**, in the order of its images; every content word there, none added. Small words get lost most: *-bi* "that", *-ani* "his", *u₃* "and", *e-ne*, *re* "that one", *-gin₇*, reduplication.
- ★ **Fix every refrain and repeated string at its first copy** and copy it letter for letter afterwards. Before the first line of a text list its repeated strings with their Hebrew, in its `project.md` (a table under `## Decisions`).
- ★ **Look a word up before fixing its Hebrew** (`src`). One source word = one Hebrew word through all the texts of this run; a split only by sense, and recorded. The words fixed by the translators before you stand in §5 below.
- **Person, tense, mood.** Look for the second person *-e-* (*mu-e-ši-*, *mu-e-da-*, *ba-e-*, *mu-ra-*, *ma-ra-*): both ETCSL and translators passed over it. Narrative *marû* → participle by default, *ḫamṭu* → past; *ḫe₂-* with *ḫamṭu* is often
  affirmative (`אכן`), with *marû* a wish; *na-* + *marû* `אַל`, *na-* + *ḫamṭu* affirmative unless the context needs a negation; *ba-ra-* `בל` (or, before a *ḫamṭu* verb of motion, the ablative "out of": decide and say so); *ga-* cohortative; *nu-* `לא`;
  *u₃-* "when / after"; a line-final *-a-am₃* or *-dam* is not mechanically `הוא`: *-dam* is what is about to be done. Who acts, on whom, and who speaks: decide, and say so in **הערות** where it is open.
- **Emesal** forms take the main dialect's Hebrew; the **פירוק** names the form.
- ★ **Reserved words** are checked by `verify`; keep them out of headers, notes and intros too, except inside a quoted verse or when the note is about the word. If the gate stops the plain right word, that is a **gate bug**: write the plain word, and report the licence it needs. Never paraphrase around a gate.
- ★ **Notes state what the line, a dictionary or a text on disk carries.** No background "facts" from memory, no famous claims, no moral judgement of the people in the text. A claim of the literature is named as such. No quotation of a scholar from memory: only ETCSL's English is on disk.
- ★ **Print every verse before quoting it**: `python3 -I tools/check_bible_quotes.py --show איכה "א א"`; write `` `…` (איכה א:א) `` with the book's name (`שמואל ב`, no maqaf). Only real contacts; a parallel is a shared motif unless there is reason to say more.
- **Hebrew that reads as another word**: read the `>` lines alone (`heb`) at the end. Known: `אלי`, `אלה`, `אור`, `איננה`, `אותו`, `עמה`/`עמו`, `רע` (friend), `כלה`, `שמים` (*ĝar*), `מצאת`, `ישן`, `לשאול`, `באו`, `גלה`, `כחי`, `לבניך`, `אמה`.

## 3. The entry (guidelines §7.2)
```markdown
### 21
`the ETCSL line, as in the skeleton: never retype it`
> העברית
- **פירוק:** `form` – lemma "gloss", the verbal chain, case ("Hebrew"); `form` – … ("Hebrew")
- **תרגומים:** ETCSL: "…" – only where it differs or decides something.
- **הקבלה:** [equivalent] `…` (איוב ג:ג) – …
- **הערות:** the line on its own terms: the image, the realia, the wordplay; the rendering decision.
- **הערת שוליים:** (few) one sentence the clean translation should carry.
```
**פירוק** segments keep the shape `` `form` – lemma … ("Hebrew") `` joined by `; ` (`lexmap` reads them); the Hebrew in quotes equals the word in the `>` line. A repeated line: "כמו בשורה N" and only what is new. **Be brief:** a plain line
needs only its פירוק. The file's header, in Hebrew: `# … – תרגום מוער`, then short paragraphs **נוסח הבסיס**, **סימנים**, a paragraph on the text on its own terms, **מה הושמט** (where something was: the `project.md` has it), **שמות**; `---`; then a heading
`## <from>–<to>: <Hebrew heading>` before each section (a *kirugu* with its *ĝišgiĝal*; an episode; for the proverbs a theme, every 10–25 entries).
Keep the `<!-- proverb N -->` comments of the proverb files. The introduction of the clean translation goes to `translation--intro.rtl.md` in the project folder (wisdom: `translation--intro-MH.rtl.md` and `translation--head.rtl.md`; elegies: one file for both; proverbs:
the file exists, extend it): 5–10 lines of Hebrew: what the text is, who speaks, what happens, date and copies only as ETCSL's header has them, the marks, what was left out and by which rule. No claim the lines do not carry.

## 4. Deliver (each part)
1. Entries, header, headings, intro. **Save each section (≤ 30 lines) to disk as soon as it is drafted**; a stop can come at any time.
2. Three separate readings of your own: fidelity against the Sumerian; consistency (`lexmap`, the refrain table, `verify`'s "different Hebrew" notes); the Hebrew alone, aloud (`heb`).
3. In `project.md`, above `## Parallels index`: **Decisions** (numbered, one line each); **Proposals** (fixed strings and words that will recur, one line each); **Key findings** (the ancient mind first, then the Bible; at most ten lines).
4. `verify KEY`: 0 problems but the ones you report as gate bugs; `python3 -I tools/check_bible_quotes.py <your files>`: 0.
5. Report back in under 300 words: lines done, strongest findings, gate bugs (with the word and the licence it needs), open points.

## 5. Fixed in this run (merged by the coordinator after each part)
- **Rubrics:** *ki-ru-gu₂ N-kam-ma-am₃* `קִירוּגוּ ראשון.` …; *ĝiš-gi₄-ĝal₂-bi-im* `הגישגיגל שלו.` (the older laments' strings). Nibru is `נִיפּוּר` (first occurrence), then `ניפור`; Eridug `אֶרִידוּ`; Isin `אִיסִין`; Išme-Dagan `אִישְׁמֶה־דָּגָן` (`דָּגָן` always vocalized).
- **Ĝeštin-ana** in the netherworld corpus: `גֶּשְׁתִּין־אַנָּה`. Dumuzid: `דּוּמוּזִי`. The *galla*: Inana's Descent's Hebrew.
- **Nannaya** `נַנָּיָה` (the father; not the goddess Nanaya, and the note says so); **Nawirtum** `נַוִּירְתּוּם`; Lu-diĝira `לוּ־דִּינְגִּירָה`.
- **From LNI 1–178 (T1; its `project.md` has the whole table):** *lil₂* `משב`; *a₂-še* `הנה עתה` / *i₃-ne-eš₂* `עתה`; *en(₃)-še₃* `עד מתי`, *en-na-me-še₃* `עד אימתי`, *me-na* `מתי`; *ki-bi gi₄* `למקומו השיב / שב`, *ki-bi-še₃ ĝar* `במקומו שָׂם`; *arḫuš* `רחמים`, *šag₄-ne-ša₄* `תחינה`
  (laments; `תחנונים` in the letters and proverbs: keep each corpus's own); *u₅-a* / *u₈-a* `"אוּ־אָה"`; *balaĝ di* `אומר הַבָּלַג`; *ib₂-si* `די!`, *muš₃-am₃* `רַב!`; *ur₅* `כבד` (*ur₅ sag₉* `כבד נאה`, *ur₅ uš₂* `כבד מת`); *šag₄ sag₃* `לב נכה`; *šu ḫul dug₄* `יד רעה שלח ב־`; *suḫ₃* `נבוך / בלבל`; line-final *-a-am₃* = the plain past.
- **Coordinator:** *niĝ₂-gig (nu-)ak* in the main dialect = `תועבה (לא) עשה` (every corpus's *niĝ₂-gig*); the Emesal *aĝ₂-gig* of the laments = `מרירות`: a split by sense, recorded. *ze₂-ba* licenses `טוב`.
- **From DGA, IBL, NAN, NAW, MH (T2):** *ki-ĝar* `תמורה`; *-da-sa₂* `השתווה עם`; *i-lu za-ra* `נהי לך`; *edin-lil₂* `ערבת־המשב`; *šu ĝar gi₄* `גמול השיב`; *ummud* `נאד`; *ki-ulutim₂* `מקום העיצוב`; *gaba ri* `פגש`; *ki-lul-la* `מקום־הרצח`; *sa₂-ĝar* `תושייה`; *šul-a-lum* `עונש`; *a-pap* `צינור־הנסך`; *sud-aĝ₂* `נוגה`; *si-il* `פילח`; *su-gu₇* `מחסור`; *zaraḫ* `אנקה`; *la₂* "be less" `פָּחוּת`; *gal-an-zu* `רב־דעת`.
- **Coordinator:** *niĝ₂-gig* suffered (MH 75, sickness or grief) = `הדבר המר`; *niĝ₂-gig* done, or "of a god" = `תועבה`.

## 6. The commonest slips so far (check your own part for each)
- (R1, the two laments; 58 of 506 lines changed) 1. The agent: *-b-* given to a person, or *-n-* missed. 2. Plene Hebrew that reads as another word (`מלכה`, `עמה`, `עמך`, `שינה`, `הרסה`, `דבריה הלבנים`). 3. A *ḫamṭu* rendered as a participle. 4. A second Hebrew for one lemma (*kud*, *sud*, *sag₉*, *dirig*). 5. Unmarked additions ("before him", "days") and a lost locative. 6. Notes that claim more than the line says. 7. A wholly restored word left unbracketed; a bracket for one restored sign.
