# Review R1 – BAU1.1-3 (225 clauses, 1.1.1a–1.3.28p; 2026-12-22)

Read clause by clause: the Sanskrit first, then the Hebrew, the פירוק and the notes, then Hume 1921 (OCR lines 4514–4966) and, for four disputed points, Śaṅkara's
commentary in the GRETIL file. No sentence is missing; no refrain and no shared word was changed.

**Counts:** 18 `>` lines changed: a small word missing 3, a word added 2, a pronoun made a noun 2, case 1, deixis 2, ambiguous unvocalized words 6, Hebrew 2.
Also 6 entries with a wrong gloss, lemma or case in the פירוק, 7 notes, one **תרגומים** bullet added, and one passage of the intro.
After the fixes: `build`, `verify --strict` 0 problems (0 repeated-line differences), `check_bible_quotes.py` 0; every Hume quotation compared with the OCR by script, and the 10 that did not match
literally (OCR garbling, page headers, diacritics) by eye: all right.

## Changed `>` lines
| Label | Before | After | Why |
|---|---|---|---|
| 1.2.1h | `… את "השייך לזמר" לזמר.` | `… את "השייך לזֶמֶר" לזֶמֶר.` | *arka* is the song; unvocalized `זמר` also reads "singer" |
| 1.2.1i | the same words | `לזֶמֶר` (twice) | the same |
| 1.2.2a | `המים הם הזמר.` | `המים הם הזֶּמֶר.` | the same: the line read "the waters are the singer" |
| 1.2.2b | `מה שהיה הקרום על המים –` | `מה שהיה קרום המים –` | *apām* is a genitive |
| 1.2.3c | `זה וזה – שתי זרועותיו.` | `ההוא וההוא – שתי זרועותיו.` | *asau … asau*, "yonder" (the far intermediate directions); *adas* is `ההוא` elsewhere (1.3.14c, 1.3.16c) |
| 1.2.3d | `זה וזה – שתי ירכיו.` | `ההוא וההוא – שתי ירכיו.` | the same |
| 1.2.5c | `כל מה ששילח – התחיל לאכול.` | `כל מה ששילח – אותו התחיל לאכול.` | *tat-tad* was missing, and the line read "all that he let go began to eat" |
| 1.2.7k | `… היא הזמר;` | `… היא הזֶּמֶר;` | as 1.2.2a |
| 1.2.7m | `הזמר וזבח־הסוס` | `הזֶּמֶר וזבח־הסוס` | as 1.2.2a |
| 1.2.7n | `אֵל אחד: מָוֶת.` | `אֵל אחד בלבד: מָוֶת.` | *ekaiva*: *eva* was missing |
| 1.3.8a | `היכן היה זה, שנצמד` | `היכן היה זה שנצמד` | a restrictive relative clause |
| 1.3.17b | `– על־ידיה הוא נאכל,` | `– רק על־ידיה הוא נאכל,` | *anenaiva*: the emphasis carries the argument (Śaṅkara: "by the breath only"); so `רק` in 1.3.24c |
| 1.3.17c | `וכאן היא מתבססת.` | `כאן היא מתבססת.` | no "and" in the source |
| 1.3.18g | `– שבעים גם אלה.` | `– אלה שבעים.` | no "also" in the source |
| 1.3.18h | `אוכל־מזון, שר –` | `אוכל־מזון, שַׂר –` | *adhipati*; `שר` is "sang" all through this chapter |
| 1.3.20c | `והנשימה – אדונו;` | `והיא (הנשימה) – אדונו;` | *eṣa* is a pronoun |
| 1.3.21c | `והנשימה – אדונו;` | `והיא (הנשימה) – אדונו;` | the same |
| 1.3.28j | `אין כאן דבר כמו־נסתר.` | `אין כאן דבר שהוא כמו נסתר.` | *tirohitam iva*; the old line was not Hebrew |

## פירוק, notes, intro
- **What breaks on the breath (1.3.7e):** the note and the intro said that the *sin* shatters; the text says the asuras do (*vidhvaṃsamānāḥ … vineśuḥ*, plural). Both corrected.
- **What is missing in 1.3.7:** two lines (the enjoyment for the gods, the beautiful for itself), not one; the note (1.3.7b) and the intro say so now, and no longer claim that the breath "keeps nothing" (in 1.3.17a it sings food for itself).
- פירוק: 1.3.19d *kasmāt* had the gloss of *ka* "pleasure" (the interrogative *ka*); wrong cases in 1.2.4b (*mithunam*, *aśanāyā*), 1.3.16a, 1.3.17a; 1.3.9a lemma *dūr* (DCS `dū`); 1.3.18i one *prati*, not two.
- 1.3.18i note: it quoted *prati pratir* as the text; the base has *pratir* once, DCS has it twice. 1.3.9b: "known only from here" dropped (not checked). 1.3.25e `הבריות` (root ברא) → `אנשים`.
  1.3.28d: "whispered to the chant itself" → "during the chant" (the text names no addressee); the causative's gloss.

## Base
- Confirmed: no corrected reading is needed; DCS's *arkasya* (1.2.1h–i) and *aśanāyām* (1.2.4b) are not the base's. 1.2.7r is not in Hume.
- **Added:** 1.2.5e – Hume ("eater of everything here") and Śaṅkara's commentary read *sarvasyaitasya*; the base (and DCS) *sarvasya*. Translated as the base has it; a **תרגומים** bullet says so.

## Left as they are
- 1.2.6g *eva* as `אבל`; 1.3.1a `הבכורים` (*jyāyasa*, beside AB *jyaiṣṭhya* `בכורה`); 1.2.5a `התנכל` (MW "intend to injure": the sense; Gen 37:18 has the verb, no contact meant);
  1.3.6j `שילחו חטאים ב־` (MW "afflict", from this passage; √*sṛj* stays visible).

## For the coordinator
1. `translation--head.rtl.md` (not my file) has `הדמות הגדולה שלה` and `המילה המקודשת של הזבח`: two reserved roots; suggested `הדובר הגדול שלה`, `מילת הכוח של הזבח`.
2. If *arka* comes again in a later key, vocalize it (`הזֶּמֶר`); *adhipati* `שַׂר` too. *asau* `ההוא`, also where the teacher points.
