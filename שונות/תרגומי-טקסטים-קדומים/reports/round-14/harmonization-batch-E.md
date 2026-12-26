# Round 14 harmonization, batch E – Egyptian (2026-12-26)

Corpus: `חכמה-ובריאה-במצרים/`. The reader's method: the Egyptian with its lemmas first, then the `>` line in its context (two lines before and after), then the current edition (SAE) on the doubtful places.

## 1. The reader

| What | Read | Stand | Changed |
|---|---|---|---|
| Last reader 2's running lines (57 in EB6–EB12, and EB3 201.4) | 58 | 57 | 1 (462.3) |
| Last reader 2's table rows (`strings` 25, `drugs` 8, `exceptions` 2, `names` 1) | 36 | 35 | 1 (599.3) |
| Last reader 1's running lines | 34 | 33 | 1 (201.2) |
| 369.2, 198.2, 422.2, 855.88 | 4 | 4 | 0 |
| **Together** | **132** | **129** | **3** |

### Lines changed
| Line | Before | After | Why |
|---|---|---|---|
| EB3 201.2 | `…, אשר תשבור אותה;` | `…, אשר אתה תשבור אותה;` | *ngg=k* "which you shall break"; bare, `תשבור` is heard as "which she will break" (after the feminine `חסימה`, `הָאִית`) |
| EB6 462.3 | `תשים עליו בכל יום` | `תשים על זה בכל יום` | *r=s* is `על זה` in the tables; `עליו` had nothing to refer to (the title has the eyebrows) |
| EB7 599.3 (in `strings.tsv`) | `לחבוש פעולה (מזיקה), כל דבר, כל מכאוב מעל זה.` | `לחבוש (מקום) פעולת כל דבר, כל מכאוב, מעל זה.` | *s.t-ꜥ jḫ.t nb.t* is a genitive, as in 131.8 and in SAE ("Die Einwirkung jeder Sache") |

### The head and the twelve introductions
- **The head:** stands; the dates, the length, the purchase, the war damage and "copies of probably older texts" were checked against SAE's description.
- **EB3, EB4, EB7, EB8, EB9, EB11, EB12:** stand.
- **Corrected (5):**

| Intro | Before | After | The lines |
|---|---|---|---|
| EB1 | the healer says all three spells "in his work" | they are said during the treatment: when a drug is put on, a bandage loosed, a drug drunk | 1.16, 2.1, 3.8 do not say who speaks |
| EB1 | `"כשם שהוּתַּרְתְּ" מלידת בנה` | `…, והכוונה כנראה ללידת בנה חורוס` | 2.7 has only "from your son Horus" |
| EB2 | `המרפא מאיים` | `הדובר מאיים` | 131.9 "in this my body" |
| EB5 | Re's crew "whose heads fell into the water"; all three spells are said over the drug | the crew, and heads that fell; only 360 and 385 | 360.4; 356.6 has "say as magic" |
| EB6 | `שיער שנושר` | `חיזוק השיער והצמחתו` | no title is for falling hair (464, 468) |
| EB10 | the newborn: "by the side of his face" | by his syllable, his voice, and whether he turns his face down | 838–839 |

### The key findings
- **`project.md`, 1–4, 6–10:** stand. **5** corrected: the spells are said over a drug in 360, 385, 499, 763, 776, 811; beside one in 356; with spitting on the sore place in 131.
- **`parallels-index.md`:** the 17 Ebers rows were read; it has no key-findings section for Ebers. Two comments corrected, in the annotated files: 360.3 ↔ Job 26:11 (it called Job 26 a psalm; the thunder is in 26:14, and here in the line before); 855.69 ↔ Ps 102:5 (the lines say "he eats little", in the explanation of another phrase, not "he does not eat").
- **`run-1.md`:** not edited; two sentences say more than the lines (§5).

## 2. Splits applied

| Word | Line | Before | After |
|---|---|---|---|
| *kꜣ.w* (163060) | SS 49 | `פירות־שקמה שם, עם בלוסים` | `פגי־שקמה שם, עם בלוסים` |
| | LO2 T2,3 | `טעונה היא פירות־שקמה` | `טעונה היא פגי־שקמה` |
| *mt* (77310) | UN5 232.1 and its section heading | `*עורק*?, *עורק*?!` | `*גיד*?, *גיד*?!` |
| | HR2 L4 **(not in the plan)** | `יהיו עורקיך איתנים` | `יהיו גידיך איתנים` |
| *jmꜣ* the tree (24810) | NU9 151.2,14 | `עץ־אִימָא` | `עץ־אִיאָם` |
| | NU3 68.10, NU4 82.6 **(not in the plan)** | `ענפי השיזף של חַתְחוֹר` | `ענפי עץ־אִיאָם של חַתְחוֹר` |
| *sšm* (144990) | BR4 26,6 | `לפי הנוהל הזה אשר בכתב` | `לפי ההוראה הזאת אשר בכתב` |
| | BR5 28,19 **(not in the plan)** | `יותר מכל נוהל` | `יותר מכל הוראה` |
| | BR6 29,16 | `את הנוהל הזה של רַא` | `את ההוראה הזאת של רַא` |
| | EB10 853.2 | `לפי ההנהגה הזאת` | `לפי ההוראה הזאת` |
| | IP 6,11 | `נחשף הנוהל ההוא של בית־השלשים` | `נחשפה ההוראה ההיא של בית־השלשים` |
| | IP 15,1 | `את נוהל הארץ` | `את הנהגת הארץ` |

12 lines. With each: its פירוק, the notes that quote it, the project's word lists, the renderings row.

**Reasons**
- *mt*: 232.1 bears it (the line has only the word, twice, with a question mark); HR2 L4 cited 232.1 for its word.
- *jmꜣ*: `שיזף` is *nbs*'s (UN2 166.3; ten drug phrases of Ebers), and Ebers 663.2 has both trees in one list.
- ***sšm*: this differs from the plan's leaning (`ההנהגה`); please confirm.** The word has two senses. (a) An instruction that is written or carried out, which the TLA glosses "Anweisung" in all six places (NU9, BR4, BR5, BR6, EB10, IP 6,11): `הוראה`. NU9 144.48 already had `ההוראה הזאת` for the same phrase, *sšm pn*. (b) The conduct or guidance of a man or a land: `הנהגה` (PH, NH, HK, HO1, and now IP 15,1, TLA "leadership").
  `לפי ההנהגה הזאת אשר בכתב` is heard as "according to this leadership". The cost: `הוראה` is also the word for orders in the Late Ramesside Letters and in Hori. To overrule it, only the four lines BR4, BR5, BR6 and EB10 need the other word.

## 3. Kept
| Word | As it is | Reason |
|---|---|---|
| *mꜣꜣ*, the noun | `הראייה` | the lead's ruling: the eye's power, not the act |
| *tꜣwr* | `קנה־תֶּוֶר` / `הקנים` (BA 92) | the lead's ruling |
| *bꜣq* | `שמן־בָּאק` / the tree `עצי־השמן` | the lead's ruling |
| *sšm* in PH 7,7 8,11 10,1 11,13; NH 12,8; HK 5.5; HO1 5.3 | `הנהגה` | sense (b); in PH 11,13 ("command only according to the *sšm*") both senses fit, and Ptahhotep keeps one word |
| *sšm* in SI R18, B173 (`המצב`), NU6 123.3 (`הולכתי`) | as they are | other senses: "situation"; "leading" |
| *Jmꜣw*, the town | `אִימָאוּ` (HC 24, BR3) | a place name; not heard as another word |

## 4. Verification
| Command | Result |
|---|---|
| `bash tools/verify_all.sh 'egypt\|ebers\|dossier'`, before the first edit | 5 checks, 0 failures |
| `ebers_tables.py refill`, `check` | 1 composed line changed (599.3); every phrase in a table |
| `egypt_tools.py build` for the 19 changed keys | gate problems: 0; exit code 1 for project 33, a false alarm (§5) |
| `build_parallels_index.py` | 3,068 rows, as before; run on a copy first: no difference without my changes |
| `bash tools/verify_all.sh 'egypt\|ebers\|dossier'`, at the end | 5 checks, 0 failures |
| `python3 -I tools/check_bible_quotes.py` on every changed `.md` file of the corpus | 0 problems |

**Not checked:** the HTML and PDF pages. The Ebers lines outside the reader's list were read only where a claim of an introduction or a finding rests on them.

## 5. For the lead
1. ***sšm* `הוראה`: confirm or overrule** (§2).
2. **`run-1.md` and any copy of its findings** (`final.md`, STATUS, history): "Most incantations are said over a drug" → about half (360, 385, 499–500, 763, 776, 811, 848); "is dry beside a man who does not eat (Ps 102:5)" → "who eats little" (855.68).
3. **Guidelines §6.7:** the Egyptian rows for *kꜣ.w*, *mt*, *jmꜣ*, *sšm* (the text is in `renderings.md` §19.6 item 11).
4. **`egypt_tools.py build` always ends with "combined numbered lines differ" for project 33:** the seven bold paragraphs of the head are counted as numbered lines. It was so before this batch; not repaired.
5. **`להיהיות`** (for `להיווצר` or `להיות`), the gloss of *ḫpr*, stands in the פירוק of 22 annotated files of this corpus. No `>` line has it. Not touched.
6. Nothing outside this corpus carries the changed words.
