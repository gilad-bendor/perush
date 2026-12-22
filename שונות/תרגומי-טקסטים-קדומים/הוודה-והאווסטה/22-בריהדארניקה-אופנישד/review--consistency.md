# Consistency pass (C1) over the whole Bṛhadāraṇyaka Upaniṣad

The twelve `translation-BAU*.rtl.md` files read once, in order, with their headings and intros; the two script lists (one lemma – several Hebrew words; one Hebrew – several lemmas) gone through; two further lists
made for this pass (every run of three or more lemmas that recurs in another line, with both Hebrew lines; lemmas that occur 2–12 times, with their Hebrew). Every difference was looked up in the Sanskrit before a change.
BAU6.3-5 was read and not edited.

## Result
The two translators' halves already agree. The refrains hold; `verify` finds no difference beyond the three known ones (3.9.12e/15e, 5.10.1e/i, 6.1.12b).

| Kind | `>` lines |
|---|---|
| wording: decisions of the coordinator (*purāṇa*, the metronym) | 3 |
| wording: a lemma split without a reason (*sva*, *prajā*), a referent made clear, two spellings of one word | 5 |
| defective spelling | 1 |
| quotation marks inside a speech | 3 |
| vocalization only (`אל` → `אֶל` 13, `הָאֵל` → `האֵל` 2, a name on its second occurrence 1) | 16 |
| **all, in eleven keys** | **28** |

Checks at the end: `build` of the eleven keys and of MAU, SVU, MUU, TU1, TU2; `verify BAU MAU SVU MUU TU1 TU2 --strict`: 0 problems; `check_bible_quotes.py`: 0. By script: double quotation marks open and close in all 2,707 lines; every BAU label cited in the annotated
files, intros and notes exists; each note `= X` (655 entries with a parallel) points to a line with that source, or with the part of it the note names.

## Every changed line
| Label | Before | After | Why |
|---|---|---|---|
| 1.5.20f | `שהצאצאים האלה מצטערים` | `שהצאצאים האלה (כל מי שנולד) מצטערים` | after the father and son of 1.5.17 a reader takes them for the man's own children; the note alone said otherwise |
| 2.1.17c | `"האָדָם ישן."` | `'האָדָם ישן.'` | a quotation inside the king's speech (2.1.17a–20c) |
| 2.1.20b | `"האמת של האמת"` | `'האמת של האמת'` | the same |
| 2.4.12a, 12d, 14a, 14b | `אל` | `אֶל` | the text writes `אֶל` in 150 places and `אַל` for "do not"; these few were bare |
| 4.2.2b | `"אִינְדְּרָה"` | `'אִינְדְּרָה'` | a quotation inside a speech, as everywhere in 3–4 |
| 4.3.13a | `הָאֵל` | `האֵל` | one form (29×) |
| 4.4.8a | `פרושה, עתיקה` | `פרושה, קדמונה` | *purāṇa* (decision) |
| 4.4.15a | `הָאֵל` | `האֵל` | one form |
| 4.4.18b | `בנֹּסַח העתיק` | `בנֹּסַח הקדמון` | *purāṇa* (decision) |
| 4.5.13c, 15a, 15b | `אל` | `אֶל` | with 2.4.12d, 14a–b, which they copy |
| 4.6.3b | `מפָּארָאשַׁרְיָאיַנָה` | `מפאראשריאינה` | second occurrence in the file (first 4.6.2f) |
| 5.1.1f | `בן קָאוּרַוְיָאיַנִי` | `בֶּן־קָאוּרַוְיָאיַנִי` | metronym (decision) |
| 5.3.1f, 5.3.1h | `בני־ביתו והאחרים` | `אנשיו והאחרים` | *svāḥ* is `אנשיו` in 1.3.18 and 6.1.1–5; in this key `בני־הבית` explains *gaya* (5.14.4m) |
| 5.5.2d | `(מן הגוויה)` | `(מן הגווייה)` | the spelling of the whole text |
| 6.1.7a, 6.2.1b, 3c, 4e, 7d, 14a | `אל` | `אֶל` | the key itself has `אֶל` 24× |
| 6.2.1a | `אל האספה` | `אֶל האסיפה` | one spelling (`אסיפה`, 6.3.4e, 6.4.18a) |
| 6.2.2a | `היצורים הָאֵלֶּה` | `הצאצאים הָאֵלֶּה (כל מי שנולד)` | *prajā* is `צאצאים` in the whole corpus and in the same phrase *imāḥ prajāḥ* 1.5.20f; `יצור` is *bhūta* (45×) |

The פירוק was changed with the line where a word changed.

## Notes and intros
- Reserved words: grepped in all annotated and intro files. No use as if the text said it: `גלגול` (1.2.7o, 3.2.10c: "older than the idea"), `אשליה`, `ממשי`, `בראשית` and `צלע` are comparisons or denials; `גיהינום` (1.5.17l) is Manu's etymology. No `נשמה`, `גאולה`, `תודעה`, `צלם`, `דמות`, `עזר כנגדו`, root ברא.
- Superlatives softened: 2.3.6d "the most famous line in the book", the intro of BAU2.1-3 "the best known teaching", 5.14.1a "the best known verse of the Veda"; 4.4.5c and 6.2.15a "the oldest complete statement / description" → "one of the oldest" (the Chāndogya has parallels, and the order of the two is not certain);
  2.6.3e Yāska's commentary: "the oldest **that has reached us**".
- Cross-references: 1.5.2n pointed to 6.4.24 for the newborn's butter → 6.4.25b; 4.2.4h counted 2.3.6 among the copies of the six lines, but it has the first only. The others I read (about 350) say what they are cited for.
- `מלה / מלים / מלות` → `מילה / מילים / מילות` (72, notes, intros and head; both spellings stood side by side).
- The intros called a brāhmaṇa `פרק`, but the head defines `פרק` as the adhyāya and `תת־פרק` as the brāhmaṇa: now `תת־הפרק` (BAU1.1-3, 1.4-6, 2.1-3, 2.4-6, 4.5-6, 5), and `סעיף` for the section in BAU1.1-3.
- "Five fires" `אישים` reads "persons": `אִשִּׁים` in the intro of BAU6.1-2 and the heading of 6.2.9.
- `names--lineages.md`: `בֶּן־` always, with 5.1.1f. One word each in the `notes--` of BAU1.4-6, BAU5, BAU6.1-2.

## The neighbour texts (annotated files edited, keys built)
| Line | Before | After |
|---|---|---|
| MAU 6 | `זה המנהיג־מבפנים` | `זה המרסן־מבפנים` |
| SVU 3.2b | `בעת הקץ הוא מכווץ` | `בשעת הסוף הוא מכווץ` |
| MUU 3.2.12a | `בעת הקץ האחרון` | `בשעת הסוף האחרון` |
| TU1 1.7.4 | `"בן חמישה, באמת, כל זה; בחמישי מצילים את החמישי."` | `"מחומש, באמת, כל זה; במחומש מצילים את המחומש."` |
| TU2 2.8.13a | `שבמעשה הגיעו אֶל האֵלִים` | `שבמעשה מגיעים אֶל האֵלִים` |

The פירוק, the note of TU1 and the table line of `13-…/project.md` follow. The intros did not have the words. (`קץ לסבל`, SVU 6.20b, is *anta* of suffering: left.)

## What should change in BAU6.3-5 (not edited)
1. **6.3.5b, 5c** *īśāna* `השולט` → `האדון`: it is `אדון` in 4.4.15b, 4.4.22d, 5.6.1c, and there too beside *adhipati* `שַׂר`; the only recorded split is the god's name in 1.4.11c.
2. **6.4.12k** `בקי־וֵדָה` → `בקי־הוֵדָה` (4.3.33, 6.1.14j, TU2, MUU).
3. **6.4.23a** *puṣkariṇī* `בריכת־הלוטוסים`; 4.3.10e–f has `אגמי־לוטוס` beside `בריכות` (*veśānta*). Either `אגם־הלוטוס` here, or record the split.
4. **6.3.4f, 4g** `ה"הִים"` inside a speech → `ה'הִים'`.
5. **6.3.6e** `הָאֵל` → `האֵל`.
6. `אל` → `אֶל`, 30 times: 6.3.2a–g, 6.3.3a–m, 6.4.5a, 6c, 9a, 10a, 11a, 21b, 25a, 28a.
7. Intro: `הפרק הראשון כאן`, `הפרק השני` → `תת־הפרק …`.

## Refrains I would punctuate differently (not changed)
- *neti neti* inside a speech (3.9.26k, 4.2.4h, 4.4.22t, 4.5.15d) and the twelve lines `"Y" – כך אני סוגד לו."` (2.1.2c–13c): double quotation marks inside double ones. Single ones would be clearer: `הנפש הזאת היא 'לא כך, לא כך'.` The wording is right.

## Splits and collisions to record (renderings §11.54)
- *soma rājan*: `המלך סוֹמָה` in 2.1 (KSU4's frame) / `סוֹמָה המלך` in 6.2 (AB).
- *anūcāna* (2.1.1a, KSU4) and *śrotriya* (4.3.33, 6.1.14, 6.4.12) both `בקי־הוֵדָה`; never in one passage.
- *yajus* `אמרת־זבח`; *vara* `משאלה` / *āśā* `תקווה`; *pūrve* `הקדמונים` (4.4.22o, 6.2.7e) now shares its root with *purāṇa* `קדמון`: different passages.
- *apa-√an* `נשם פנימה` (1.5.23e, 3.4.1e) / `שאף` in the rite 6.4.10–11 (already in the notes of that key).
- *purāṇa* is now `קדמון` in all the Upaniṣads and RV 4.51.6a; the literature `מסורת־הקדם`. RV 4.18.1a still has `העתיקה` (not in my list; for the next harmonization).

## Open questions for the coordinator
1. Do you want the single quotation marks in the two refrains above? It is one replacement per frame, but §5.10.2 prints them double.
2. ISA 17a = 5.15.1e, KU and AIU spell `הגוויה`; this text `הגווייה`. 5.15.1e stays as ISA's copy. Align the older texts at the next harmonization?
3. Two vocalizations are forced by `verify`, not by the reader: `שָׁאַל` in 3.9.1a (the trap `אל` fires inside `שאל` when the line has *deva*), and `גָּארְגְּיָה` in 4.6.2c (the prefixed first occurrence in 4.6.2b is not counted). Left as they are; the tool could be corrected.
4. 3.2.10c `הוא מנצח את המָוֶת החוזר.` has no subject, as in the Sanskrit; the note supplies "he who knows thus". A bracket `(היודע כך)` would help the reader, but it touches the refrain.
