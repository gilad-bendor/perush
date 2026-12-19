# Final consistency pass over the twelve new keys – Round 9 run 3, reviewer R4

Keys: AB7.1-12, AB7.19-34, AB8, AIU, TU1–3, KSU1–4, KENA, ISA, MUU, PRU, MAU, SVU. AB7 (7.13–18, Round 5) was touched
only for the rows named in renderings §11.44.
Method:
1. The coordinator's six rulings (§11.44) were applied to every line whose source carries the word. The lines were
   found by a scan of the base lines for *raśm-*, *pāp-*, *yaj[uū]ṣ/yajur*, *yogakṣem-*, *ślokakṛt* and
   *bhava(ti|nti|si…)*; the plain `grep` of the Hebrew was not used for this.
2. `lexmap` was run over the whole corpus and reduced by script to the lemmas whose Hebrew differs in root across the
   twelve keys or against the earlier corpus (668 lemmas; 251 that differ between projects of this run). Each one was
   read; most are verbs rendered by context, particles, or splits recorded in §11.36–§11.44. The table lists every
   lemma that was aligned. The rule: choose the earlier precedent unless it collides.

After the changes: `build` for all eighteen keys, then `verify <KEY> --strict` 0 problems for each. PRU keeps its one
known repeated-line difference, 2.4c/e, gender by context. `check_bible_quotes.py` on every annotated, intro and built
file of the eleven projects gives 0.

## Counts (`>` lines changed, by row)
| Row | Lines |
|---|---|
| 1. *raśmi* of the sun `קרן` | 4 |
| 2. *pāpman* `חטא` / *pāpa* `רע` | 2 |
| 3. *yajus* `אמרת־הזבח` | 9 |
| 4. *yogakṣema* `רכישה ושמירה` | 2 |
| 5. *ślokakṛt* `מחבר־הבית` | 1 |
| 6. present of √*bhū* `נעשה` | 11 |
| 7. `lexmap` alignments | 40 (28 of them in KSU, listed in `14-…/review--KSU.md`) |
| **total** | **69** |

## Table of changes
| Row | Key label | Before | After | Note |
|---|---|---|---|---|
| 1 | ISA 16a | `פזר את מיתריך` | `פזר את קרניך` | note and the 16a commentary updated |
| 1 | PRU 1.6a, 1.6b | `במיתריה` | `בקרניה` | the note now cites §11.44 and MUU 1.2.8–9 (`קרני השמש`) |
| 1 | PRU 1.8b | `בעל אלף המיתרים` | `בעל אלף הקרניים` | *sahasraraśmi* |
| 2 | TU2 2.9.5a | `מדוע עשיתי את החטא?` | `מדוע עשיתי את הרע?` | *pāpam*; it pairs with 2.9.4a *sādhu* `הטוב` |
| 2 | ISA 8a | `שלא ננקב בחטא` | `שלא ננקב ברע` | *a-pāpa-viddha* |
| 3 | AB7.19-34 21.2a, 22.4a | `נוסחי־הזבח המסכמים` | `אמרות־הזבח המסכמות` | *samiṣṭayajus*; agreement fixed |
| 3 | AB8 12.3a, 17.2a | `נוסחי־הזבח` | `אמרות־הזבח` | |
| 3 | AB8 13.2a, 14.1a, 14.3a, 18.1a, 19.1a | `בנוסח־הזבח הזה` | `באמרת־הזבח הזאת` | 14.3a and 19.1a hold the phrase several times; agreement fixed |
| 4 | AB8 6.8a | `נעשה ראוי לו השלום־והקניין` | `נעשות ראויות לו הרכישה והשמירה` | the note now cites TU3 3.10.13a |
| 4 | AB8 9.12a | `יסודר לי השלום־והקניין` | `יסודרו לי הרכישה והשמירה` | |
| 5 | TU3 3.10.49a | `אני עושה־הבית!` ×3 | `אני מחבר־הבית!` ×3 | |
| 6 | AB7 14.3c | `כשבהמה נהיית בת … אז היא נהיית ראויה לזבח` | `נעשית … נעשית` | *bhavati* ×2 |
| 6 | AB7 14.4e, 14.5d, 14.6d | `אז היא נהיית ראויה לזבח` | `אז היא נעשית ראויה לזבח` | refrain |
| 6 | AB7 14.7d | `נהיה ראוי לשריון, אז הוא נהיה ראוי לזבח` | `נעשה … נעשה` | |
| 6 | AB7 16.13b | `נהיית קטנה יותר` | `נעשית קטנה יותר` | *kanīyo bhavati* |
| 6 | AB7.19-34 23.1c, 24.1c | `אחר מאתנו הוא נהיה; נֹסַח/שלטון הוא נהיה` | `… הוא נעשה` ×2 | *bhavati*: "he becomes another than us" |
| 6 | KENA 1.3a, 2.11a | `נהיים בני־אלמוות` | `נעשים בני־אלמוות` | *bhavanti*; refrain |
| 6 | PRU 4.6c | `נהיית הנחת הזאת` | `נעשית הנחת הזאת` | |
| 7 | KSU (28 lines) | | | *avyaya*, *vicakṣaṇa*, the throne / couch parts (as AB8 12.3a), *bali*, singular *devatā* `האֵל`, *śraiṣṭhya* `מעלה`, *ādhipatya* `שרות`, *aiśvarya* `ריבונות`, *adhipati* `שר`, *īśa* `השליט`: see `14-קאושיתקי-אופנישד/review--KSU.md` |
| 7 | SVU 5.3b | `מקיים את השררה על הכול` | `… את השרות על הכול` | *ādhipatya* `שרות` (AB7 18.9b, §11.43) |
| 7 | TU1 1.5.29a | `מביאים … מנחת־מס` | `מביאים … מס` | *bali*: RV 7.18.19d `כמס`, AB7.19-34 `מס` (earlier). `מנחה` is also a Temple word |
| 7 | PRU 2.7b | `מביאים היצורים הָאֵלֶּה מנחת־מס` | `… מס` | as above |
| 7 | AB8 4.1a, 5.4a, 14.4a, 19.2a | `(את כל / שתי) המשאלות` | `החשקים` | *kāma*: RV, KU `חשק`. In the KU `משאלה` is *vara*'s (a collision) |
| 7 | AB8 21.14a (*kāmapri*) | `ממלא־המשאלות` | `ממלא־החשקים` | as above |
| 7 | AB7.1-12 1.2b | `כמו בז` | `כמו נץ` | *śyena*: RV 1.32.14d, 7.15.4b …, AIU, KSU `נץ` |
| 7 | TU3 3.10.36a | `שונאיו, יריביו` | `שונאיו, מתחריו` | *sapatna*: AB8 26.3a, 26.11a, 28.1a `המתחרים` |
| 7 | SVU 2.11a | `משב` | `הנושב` | *anila*: ISA 17a (§11.36) |
| 7 | SVU 1.15a | `כחמאה מזוקקת בחלב־חמוץ` | `כחמאה בחלב־חמוץ` | *sarpis*: RV 10.18.7b, AB8 `חמאה` (`חמאה מזוקקת` is *ājya*'s) |

The פירוק glosses and the notes that named the old Hebrew were changed with each line.

## Two Hebrew words, left for the coordinator (both recorded, or a change too wide for this pass)
| Lemma | Hebrew | Where | Why left |
|---|---|---|---|
| *svārājya* | `שלטון־עצמי` / `מלכות־עצמית` | TU1 1.6.4a, KSU4 4.20.14–15 (RV 2.8.5a) / AB7.19-34, AB8 (×18) | AB's whole series of kinds of rule rests on `מלכות` (§11.41). The Upaniṣads follow the RV (§11.44). Both are recorded |
| *śastra* | `דקלום` / `דברי השבח` | AB8 (§11.41) / TU1 1.8.5a, KSU2 2.6.11a | both recorded (§11.41; KSU's project section). One word is needed |
| *śarīra* | `גוויה` / `גוף` | KU (older), AIU 2.6.1a / TU, KSU, PRU (many) | the older precedent `גוויה` would change dozens of lines and reads "corpse"; flagged in §11.40 |
| sam-√*bhū* | `נהיה` / `נעשה` / `נוצר` | AIU, TU, MUU / AB8 / KSU2 2.11.2a (cf. ISA *sambhūti* `היווצרות`) | needs one ruling on the verb |
| *avyaya* | `אינו כלה` / `שאינו פוחת` | KU1 3.15a / SVU, KSU1 1.7.1a (now) | §11.39 ruled `שאינו פוחת`. KU1 (not one of these keys) still has `אינו כלה` |
| *vara* | `מתנה` / `משאלה` | AB8 9.5a, 9.7a / KU1, KSU3 3.1.2a | AB's "gift to the priest" against "boon": a split by sense, not yet recorded |
| *prajāti* | `הריבוי` / `הולדה` | TU1 1.9.12a / AB8, ŚB | TU 1.9 lists *prajana* `ההולדה` beside it: a split by sense, not yet recorded |
| *rasa* | `מיץ` / `טעם` | AB8 / TU, KSU | AB's plant sap against the Upaniṣads' "essence, taste": a split by sense, not yet recorded |

## For the coordinator
- `../build_parallels_index.py` should be rerun, because the generated tables are stale. `parallels-index.md` still
  shows the old AB7 14.3c / 14.7d Hebrew. KSU2–4's 17 re-tagged **הקבלה** bullets are now readable by the builder
  (they had Hebrew tags).
- SVU has 3 **הקבלה** bullets with non-standard tags (`[תמונה משותפת]` / `[motif]`), and RV7.99, RV7.100, RV7.104 and
  KU2 have a few more. They were not changed here.
