# Consistency pass (C1) over the whole Chāndogya Upaniṣad

The eight `translation-CHU*.rtl.md` files and `translation--head.rtl.md` read once, in order, with their headings, intros and footnotes. By script: quotation marks and bare homographs in all 2,529 lines; every word in more than one spelling or vocalization; one lemma with several Hebrew words, and Hebrew that no other Upaniṣad has for the lemma;
every run of three or more lemmas that recurs in another line of CHU, BAU, KSU, KU, MUU, PRU, TU, AIU, with both Hebrew lines (293 groups flagged, most of them chance runs of small words); about 3,000 cited labels (that they exist; the 300 that point to another chapter or text were read beside the line they cite); every Hebrew quotation of three words or more in notes and intros against the lines. No line was changed before its Sanskrit was looked up.

## Result
The eight parts read as one book: names, refrains and the passages shared with the Bṛhadāraṇyaka hold. What was left is small: one verb of the wrong gender, one compound and one shared phrase in two renderings, and homographs.

| Kind | `>` lines in CHU |
|---|---|
| the coordinator's decisions (*mahīyate* 11, 7.8.1c–e 3) | 14 |
| one lemma or one phrase in two renderings (*kva*, *lokadvāra*, *śrutaṃ hy eva me*, *yāvat … dhanam*) | 4 |
| wrong gender (4.6.3c) | 1 |
| *eva*: a better place or word | 4 |
| a line that could be misread, reworded, supplied or given a comma (3.6–3.10 frame 5, 4.17.7a, 6.8.4e = 6.8.6d, 8.3.2d, 8.4.1b) | 10 |
| a bracket inside a word (6.7.3a, 6.7.5b) | 2 |
| quotation marks (3.15.4a–7a) | 4 |
| the hyphen of `בני־האנוש`, `על־ידי` | 8 |
| vocalization only | 26 |
| **all** | **73** |

And 8 lines in four keys of the neighbours. Checks at the end: `build` of CHU, BAU1.1-3, BAU3.7-9, BAU6.3-5, TU1; `verify` of the same with `--strict`: 0 problems (two known repeated-line differences: 1.8.4e/g, BAU 3.9.12e/15e); `check_bible_quotes.py`: 0 over the project's files and the ones touched.

## Every changed line
| Label | Before | After | Why |
|---|---|---|---|
| 1.1.6b | `זה אל זה` | `זה אֶל זה` | `אֶל` is vocalized everywhere (156×) |
| 1.6.8c | `ולכן ממש – כוהן־הזמרה,` | `ולכן דווקא – כוהן־הזמרה,` | *tasmāt tv eva*; `לכן ממש` stumbles |
| 1.11.7d | `אילו שרת` | `אילו שַׁרְתָּ` | else "served" |
| 2.24.2a | `איפה אז` | `היכן אז` | *kva* is `היכן` in 6.8.4a, 6.8.6a, BAU, KSU |
| 3.6.3a, 7.3a, 8.3a, 9.3a, 10.3a | `… הוא פיו הוא רק רואה` | `… הוא פיו, הוא רק רואה` | without the comma the eye runs on; the frame, all five |
| 3.15.4a–7a | `'אני חוסה ב"בְּהוּר"'` | `"אני חוסה ב'בְּהוּר'"` | the only lines with single marks outside and double inside; now as 3.15.3 |
| 4.6.3c | `אמר לו:` | `אמרה לו:` | the fire speaks (`פנתה אליו האש`, 4.6.2a) |
| 4.8.1a, 4.8.2a | `השלך` | `הַשָּׁלָךְ` | else "yours" or "throw!" (6.13.2k) |
| 4.9.3a | `כי שמעתי מפי הדומים לנכבד:` | `כי אכן שמעתי מאֵלֶּה הדומים לנכבד:` | *śrutaṃ hy eva me bhagavaddṛśebhyaḥ* = 7.1.3b; *eva* was left out; `מפי` stood twice |
| 4.10.1b, 2a, 4b | `שירת` | `שֵׁירֵת` | beside `שירת־הרום` it reads "the song of" |
| 4.17.7a | `כמו שיאחו זהב` | `כמו שיאחה (איש) זהב` | *saṃdadhyāt* is singular; the frame of 5.24.1a |
| 5.2.7c | `הָאֵל` | `האֵל` | one form (22×) |
| 5.10.3a, 5.10.8a | `ואלה` | `ואֵלֶּה` | as everywhere |
| 5.10.6c | `ומאש` | `וּמָאש` | the bean, not "and from fire" |
| 5.11.5f | `כמה שאתן הון לכל אחד מן הכוהנים – כך אתן לנכבדים.` | `כשיעור ההון שאתן לכל אחד מן הכוהנים – כן אתן לנכבדים.` | *yāvat … dhanaṃ … tāvat* as 1.11.3d |
| 6.1.1b | `שב בהליכה־בִּבְרַהְמַן` | `שֵׁב …` | imperative; else "returned" (6.1.2a) |
| 6.3.2b, 6.3.3b; 8.14.1a | `שם וצורה`; `את השם` | `שֵׁם וצורה`; `את השֵׁם` | else "there" |
| 6.7.3a, 6.7.5b | `שמ(אש) גדולה`; `מ(אש) גדולה` | `שמן (אש) גדולה`; `מן (אש) גדולה` | no bracket inside a word |
| 6.8.4e = 6.8.6d; 8.3.2d | `כל הצאצאים הָאֵלֶּה` | the same with `(כל מי שנולד)` | after a father and his son it reads "descendants"; the bracket of 1.3.1c, 5.3.2a, BAU 6.2.2a |
| 6.9.2a, 6.10.1d | `כמו שאלה` | `כמו שאֵלֶּה` | else "a question" |
| 7.1.1a | `למד אותי` | `לַמֵּד אותי` | as 4.2.2b; else "learned" |
| 7.2.1b, 6.1g, 6.1h, 7.1b, 8.1g, 10.1d | `בני האנוש` | `בני־האנוש` | the form of the other seven parts and of BAU |
| 7.5.1b | `כששם לב` | `כששָׂם לב` | else "when there" |
| 7.8.1c | `נעשה קם;` | `נעשה מי שקם;` | decision |
| 7.8.1d | `נעשה משרת (את המורה);` | `נעשה מי שמשרת (את המורה);` | decision |
| 7.8.1e | `נעשה ניגש (אליו);` | `נעשה מי שניגש (אליו);` | decision |
| 7.16.1a, 1b | `על ידי` | `על־ידי` | as 1.7.7b, 1.7.8a |
| 7.24.1f, 7.24.2a | `גדולה` | `גדוּלה` | the noun, as 7.6.1h; else "big" |
| 8.2.1c–9c, 8.2.10d | `הוא מתפאר.` | `הוא זוכה לגדולה.` | decision (KU 2.17, 3.16) |
| 8.2.6a, 6b, 6c | `הזרים` | `הזֵּרִים` | garlands, not strangers |
| 8.3.1a, 8.3.2b; 8.3.1b | `מכסה להם`; `המכסה` | `מִכסֶה להם`; `המִּכסֶה` | the noun "cover"; `מכסה להם` as a verb is no Hebrew |
| 8.4.1b | `אינם עוברים יום ולילה, לא זקנה` | `אינם עוברים היום והלילה, לא זקנה` | day and night are the subject; the old line said "do not cross it by day and night" |
| 8.6.5e | `זה שער העולם:` | `זו דלת העולם:` | *lokadvāra* is `דלת העולם` in the song of 2.24 (4×), *dvārapa* `שומר־הדלת` in 3.13 |
| 8.8.1d | `אנחנו רואים ממש את כל זה` | `אנחנו רואים את כל זה ממש` | *sarvam eva*, not "really see" |
| 8.10.1a | `ומתפאר` | `וזוכה לגדולה` | decision |
| 8.11.1g, 8.11.2e | `אֶל הכיליון ממש הוא נכנס.` | `אֶל הכיליון עצמו הוא נכנס.` | *vināśam eva*; the form of 1.4.3b |

The פירוק follows the line wherever a word changed.

## The neighbour texts
| Line | Before | After | Why |
|---|---|---|---|
| BAU 1.3.24a | `מבני צֶ'קִיטָאנָה` | `מבני צַ'יְקִיטָאנָה` | *ai*; decision |
| BAU 3.9.28f | `המוח עשוי כמו מוח (העץ).` | `מוח־העצם עשוי כמו מוח (העץ).` | *majjan*; decision |
| BAU 6.3.13d | `ומאש` | `וּמָאש` | as 5.10.6c |
| TU1 1.7.3a | `העצם, המוח.` | `העצם, מוח־העצם.` | the same *majjan*, in a list of the body where `המוח` reads "the brain" |
| TU1 1.5.10a, 15a | `מתפארים` | `זוכים לגדולה` | *mahīyante*; decision |
| TU1 1.5.20a, 25a | `מתפארות` | `זוכות לגדולה` | the same |

The note of TU1 1.5.10a and `notes--BAU1.1-3.md` follow.

## The head, notes and intros
- **Head**, checked claim by claim against the lines; the seven citations (א 7.5, ג 5.1, ג 14.1, ד 10.4, ה 11.1, ג 11.4, ח 15.1) are right, and so is the statement that *brahman* never stands alone in chapter 6. Three things changed: Jānaśruti was a "king" (the lines do not say it; only the commentary does), and the man he looks for was "lying" under the cart (4.1.8a says only that he scratches himself there);
  "the famous sentence" (3.14.1a) is now "the line". `אֶל` vocalized (8), the title spelt as in the eight parts.
- **Intros:** CHU5 said that its last part "belongs to this book alone"; this pass has no source for it, and the Śatapatha Brāhmaṇa is known to tell of Aśvapati too (10.6.1; not on disk, not checked): now "has no parallel in the Bṛhadāraṇyaka". CHU2: "ten famous melodies" → "ten of the melodies of the sacrifice, by their names". CHU4: "sitting" under the cart out.
- **Notes:** superlatives out ("the most famous sentence in the Upaniṣads" 6.8.7d; "famous" 5.2.7a, 7.25.1d); 5.11.1a "a king mocks him" → what the king proves to him (BAU 5.14.8); 8.5.3f `הקדוש` (the root קדש) out. No other reserved word stands as if the text said it; the rest are Bible verses, comparisons or denials.
- 8.2.1c, 8.8.4d, 8.10.1a: *mahīyate* and *mahay-* share the Sanskrit root, not the Hebrew one.
- **Cross-references:** all labels exist. Seven notes cited the Muṇḍaka by Hume's section numbers, which are not the labels of our file: now 1.1.4a, 1.2.2a, 1.2.17a, 2.2.16a, 3.1.4a, 3.1.5b, 3.1.6a, 3.2.17c. 5.2.7a cited RV 3.62.10 without the name of the book.
- The Taittirīya was written in three ways: `טיתיריה`; Senart in two: `סֶנַאר`.
- `notes--CHU1, 2, 4, 5, 6, 7, 8.md`: the rows that the changes made untrue.

## Splits kept, with the reason (renderings §11.68)
- ***gati*: BAU 4.3.32d was not changed.** *paramā / parā gatiḥ* is `המטרה העליונה` in KU 3.11b, 6.10b, and BAU 4.3.32d is the same phrase (`מטרתו העליונה`). `היעד העליון` is not free: `יעד` is *artha* in KU 2.1, 3.10 (the line before 3.11), and `היעד העליון / האחרון` is *parāyaṇa* in PRU and BAU 3.9. CHU keeps `יעד` for *gati* alone, "what it goes to" (1.8–1.9, 4.14.1c), where `מטרה` would read "purpose" (and is *ākhaṇa*, 1.2.7).
- ***śuddha*** `נקי` (BAU 5.5.2, 5.14.8; CHU 5.10.10, 7.26.2), beside *pūta* `מטוהר`; `טהור` in the verse Upaniṣads for *śuddha* / *viśuddha* (KU 4.15a, ISA 8a, SVU 2.15b, MUU 3.1.13a, 15a, 16a) and also for *śuci* (KU 3.7a, 3.8a, SVU 2.10a) and *pavitra* (TU1 1.10.1a). At least six lines in four texts, two of them compounds: recorded, not changed.
- *mahīyate* in KENA 3.2a, 4.1a stays `התפאר`: there the gods say "ours is this victory".
- *majjan* in SB1.2.3 8b `המח`: the Brāhmaṇa's own spelling, not touched.
- *kutas* `מניין` (6.2.2a, 5.11.5d) / `מאין`: in 6.2 `מאין` would read "from non-being". *jakṣ* `סועד` 3.17.3 / `צוחק` 8.12.3 (BAU 4.3.13b): two roots. *ātmakrīḍa* `שמח בנפש` (= MUU 3.1.6a) / *krīḍ* `משחק` 8.12.3.
- *aham evedaṃ sarvam* `אני עצמי כל זה` (7.25.1d) / BAU 4.3.20e `אני הכול` (*sarvo 'smi*): two sentences.
- By the coordinator's list: Uṣasti / Uṣasta; Ara / Āra; Gāyatra; *pāda* `רבע` / BAU `רגל`; *puṇḍarīka*; *saṃstāva*; *sattva*; *citta*; *smara*; *śrī*; *tīrtha*; *prajāḥ* `האנשים` of people (4.1, 8.1.5e); *so 'ham* `אני, אפוא`; `השפע` *bhūman* / *maghavan*.
- By sense: *sam-√pad* (`התאחד עם` / `נשלם` / `משופע ב־` / `החליט`), *vi-√jñā* (`הבין` / `הכיר` / `הבחין`), *sam-√sṛj*, *anu-√jñā* / TU, *pari-√hṛ*, *pari-√i*, *vāyu* and *ātman*, *cakṣus* and *śrotra* as power and organ, *nis-√sthā* (6.9.1 / 7.20), *upa-√tap* / *upatāpin*, *bāla* / KSU, *kośa* / RV, *vasu*, *svara* 1.3 / 2.22, *hiṅkāra* 1.13.2d / 2.2.
- Collisions, never in one passage: `פתח` *kha*, *suṣi*, *bila*; `כבוד` *yaśas*, *arhā*; `הזיכרון` *smara*, *smṛti*; `זכה ב־` √*ji*, *abhi-√sidh*; `אסיפה` *samiti*, *pariṣad*.
- 5.2.7d `הכל` (not `הכול`) is the copy of RV 5.82.1c.

## For the coordinator
**Rows of `renderings.md` to change**
1. §11.68 CHU8: *mahīyate* `זוכה לגדולה` (KU; TU1 1.5; KENA `התפאר`), *mahay-* `פיאר`; add *lokadvāra* `דלת העולם`.
2. §11.68 CHU1: *gati*: the phrase *paramā gatiḥ* `המטרה העליונה` (KU, BAU 4.3.32d), *gati* alone `יעד`: a recorded split.
3. §11.68 CHU2 (and §11.54, BAU3.7-9): *majjan* `מוח־העצם` in BAU 3.9.28 and TU1 1.7.3 too.
4. §11.68 CHU7: *saṃ-√kḷp* `התכוון` → `התכונן` (R4; the CHU7 item still has the old word); 7.8.1c–e `נעשה מי ש…`.
5. §11.68 CHU8: "8.4.1b lacks 'nor evil-doing' (only Hume has it)" → supplied, the commentary glosses it (R4).
6. §5.12.2, the row 7.16–7.23: `אבל את X עצמו / עצמה יש לבקש להבין."`; the row 8.2: the third member `משופע בעולם X הזה, הוא זוכה לגדולה.`; §5.12.1 *bahu syām*: `אהיה נא רבים` (as §11.68 CHU6).
7. §11.54 or §11.68: Caikitāneya `צַ'יְקִיטָאנָה`; *śuddha* `נקי` / `טהור` as above; always vocalized: `הַשָּׁלָךְ`, `שֵׁירֵת` (√*car* + *pari*), `שֵׁב` imperative, `וּמָאש`.

**Open**
- *śuddha* `טהור` → `נקי` in the verse Upaniṣads, or not: a harmonization of its own if you want it.
- The head keeps `המילה הקדושה` of the Rigveda's *bráhman*, as the head of the Bṛhadāraṇyaka does (the root קדש, but about the Rigveda, not in a line).
- Notes in the other Upaniṣads that cite the Muṇḍaka by Hume's numbers were not checked.
