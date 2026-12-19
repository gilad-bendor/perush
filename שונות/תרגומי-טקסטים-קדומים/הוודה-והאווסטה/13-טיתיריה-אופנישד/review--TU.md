# Review of TU1, TU2, TU3 (the Taittirīya Upaniṣad) – Round 9 run 3, reviewer R3

Scope: all 508 DCS lines (TU1 196, TU2 154, TU3 158), every verb form against the DCS morphology (`data TU1/2/3`) and
every section against Hume 1921 (OCR lines 16417–17700); `lexmap` on every TU lemma; notes, headings and intros scanned
for the reserved and gated words; every Hume quotation in the תרגומים bullets compared with the OCR by script (the only
misses are OCR breaks: hyphenations, footnote numbers, "India" for Indra).

## Counts (lines fixed)
| Kind | Lines |
|---|---|
| fidelity | 0 |
| brackets | 1 (TU3 3.10.11a: a `ל־` added outside `( )`) |
| tense / mood | 15 (present *bhavati* read as past `נהיה`) |
| consistency | 5 (*yaśas* ×3, √*mṛj*, *svārājya*) |
| Hebrew | 0 |
| notes / intros | 14 (reserved and gated roots in notes, glosses and the TU1 intro) |
| **total** | **35** (21 `>` lines) |

After the fixes: `build TU1 TU2 TU3`; `verify TU1 TU2 TU3 --strict` 0 problems, 0 repeated-line differences (it had 1:
TU3 3.10.11a); `check_bible_quotes.py` on the annotated, intro and built files 0.

## Fixed lines
| Label | Before | After | Why |
|---|---|---|---|
| TU3 3.6.8a, 3.7.9a, 3.8.9a, 3.9.9a | `בעל־מזון, אוכל־מזון הוא נהיה;` | `… הוא נעשה;` | *bhavati* present (Hume "He becomes"); `הוא נהיה` reads "he became". `נעשה` is the corpus's present of √*bhū* in the same formula (AB7.1-12 12.6a `אוכל־מזון, אדון־מזון הוא נעשה`) |
| TU3 3.6.9a, 3.7.10a, 3.8.10a, 3.9.10a | `גדול הוא נהיה בצאצאים …` | `גדול הוא נעשה בצאצאים …` | as above |
| TU3 3.10.26a, 28a, 30a, 34a | `בעל־בסיס / גדול / בעל־מחשבה / בעל־הנֹּסַח הוא נהיה.` | `… הוא נעשה.` | as above (and the note at 3.10.25a) |
| TU2 2.6.1a | `אַיִן נהיה הוא עצמו` | `אַיִן נעשה הוא עצמו` | as above (Hume "does one become") |
| TU2 2.7.4a | `נהיה זה מתענג` | `נעשה זה מתענג` | as above |
| TU1 1.6.6a | `הוא נהיה מזה:` | `הוא נעשה מזה:` | as above (Hume "he becomes") |
| TU3 3.10.11a | `למי שיודע כך.` | `– מי שיודע כך.` | *yaḥ* is nominative; the `ל־` was added outside `( )`; F15 copied exactly as at 3.10.56a and MAU 12b (§11.38: a repeated line keeps its Hebrew; noted) |
| TU1 1.3.1a | `עם שנינו – התהילה!` | `עם שנינו – הכבוד!` | *yaśas* `כבוד` (§11.38, §11.43); `תהילה` is *kīrti*'s (TU1 1.10.1a, TU3 3.6.10a) |
| TU1 1.4.17a | `אהיה נא תהילה בעם!` | `אהיה נא לכבוד בעם!` | as above |
| TU3 3.10.21a | `"תהילה" – בבהמות;` | `"כבוד" – בבהמות;` | as above (and the note at 3.6.10a, which had recorded the merge) |
| TU1 1.4.21a | `בך אני מטהר את עצמי` | `בך אני ממרק את עצמי` | √*mṛj* `מירק` (RV, 9×); `טיהר` is √*pū*'s |
| TU1 1.6.4a | `שלטון עצמי` | `שלטון־עצמי` | *svārājya* as RV 2.8.5a and KSU4 4.20.14a |
| TU1 intro | `בברכה למורה ולתלמיד`; `ארבעת הביטויים הקדושים` | `באיחול אושר …`; `ארבעת ביטויי הטקס` | the roots ברך / קדש in the intro (*śam* is `אושר`) |
| TU1 header (ההקשר) | `ברכות …`; `הביטויים הקדושים` | `איחולי אושר …`; `ביטויי הטקס` | as above |
| TU1 1.1.3a (פירוק) | `הברת הקודש` | `ההברה הטקסית` | קדש in a gloss |
| TU1 1.1.3a (הערות) | `נכנסים אל הלימוד בברכה` | `… באיחול אושר` | ברך in a note |
| TU1 1.2.2a (הערות) | `ההגייה כקדושה`; `בית המדרש הוֵדי` | `חשיבות ההגייה`; `בית הספר הוֵדי` | קדש; a Jewish institution's name for the Vedic school |
| TU1 1.3.2a (פירוק) | `פאר הקדושה` | `עליונות בידיעת הנוסח` | קדש in a gloss (Hume "pre-eminence in sacred knowledge") |
| TU1 1.5.1a (הערות) | `שלוש מלים קדושות` | `שלוש מלים טקסיות` | קדש in a note |
| TU2 2.2.18a (פירוק) | `בדמות אדם` | `בצורת אדם` | `דמות` reserved (§7.1), in glosses too |
| TU2 2.6.8a (הקבלה) | `את הנבראים` | `את יצוריו` | the root ברא |
| TU2 2.6.13a (פירוק) | `מקום מנוחה, משכן` | `מקום מנוחה, מעון` | `משכן` (the Tabernacle's word; §11.42) |
| TU2 2.7.1a (הקבלה) | `ואין בורא` | `ואין עושה` | the root ברא |
| TU2 2.8.8a (הערות) | `חצי־אלוהיים, מוזיקאים שמימיים` | `שמימיים למחצה, מוזיקאים` | `אלוהי` in a note |
| TU3 3.7.1a (הערות) | `האוכל קדוש` | `המזון אינו דבר של מה בכך` | קדש in a note |
| TU3 3.10.18a (פירוק) | *daiva* "`אלוהי`, של האֵלִים" | "של האֵלִים" | `אלוהי` in a gloss |

## Checked and kept
- Tenses and moods against DCS: TU1 1.1 (futures *vadiṣyāmi* `אדבר`, imperatives *avatu* `יעזור`) and its past mirror
  1.12 (*avādiṣam*, *āvīt*); the subjunctives / precatives `אהיה נא`, `אכנס נא`, `נעשה נא`; *ha sma* + present (1.5.2a
  `הודיע`) past; the gerundives of 1.11 `יש ל־` / `אין ל־`; the optatives of rule in TU3 3.7–3.10 `לא יגנה (איש)`,
  `יסגוד לו (איש)`; the conditionals of TU2 2.7.5a `מי היה נושם … אילו לא היה`.
- The refrains copied exactly: the sheaths (2.2–2.5), the measure of bliss (2.8.8a–19a), Bhṛgu's refrain (3.2–3.5),
  the food rules (3.7–3.9), the peace chant 2.1 = 3.1.
- Kept on purpose: `מזבח האש` for the *agnicayana* in the TU2 intro and notes (it is an altar; AB8 958 uses the same
  words, kept by R2); TU1 1.8.1a note quoting Hume's "sacred word" as `המלה הקדושה` (a translation of Hume's own words).

## Base gaps (DCS against Hume)
Confirmed, as the translator listed them: TU1 1.4.10a lacks *annapāne ca sarvadā* (Hume "And food and drink alway");
TU2 2.1.19a lacks *annād retaḥ, retasaḥ* (the chain food → semen → person); the peace chant *saha nāv avatu* at 2.1.1a–5a
and 3.1.1a–5a is not in Hume. No other gap found.

## Open questions (for the coordinator)
1. √*bhū* present: `נעשה` (AB, now TU and AIU 2.1.1a) vs `נהיה` (the past, and lexmap's commoner Hebrew). The same
   present-as-past reading does not occur in KSU / PRU / MUU / SVU / MAU (grep: their `נהיה` lines are all past).
2. *yajus*: TU `אמרת־הזבח` (§11.37, "aligned to the RV") vs AB8 `נוסח־הזבח` (16×).
3. *yogakṣema*: TU3 3.10.13a `רכישה ושמירה` (= KU1 2.2b) vs AB8 6.8a, 9.12a `השלום־והקניין`.
4. *pāpa*: TU2 2.9.5a `את החטא` (beside *sādhu* `את הטוב`) vs AB `רע` 8× – see review--AIU.md.
5. TU3 3.10.49a *ślokakṛt* `עושה־הבית`: *śloka* `בית` (§11.37) reads here as "house-maker"; Hume "fame-maker". A note
   says so, but the clean translation alone misleads.
6. TU1 1.1.13a–16a *avatu* `הוא יעזור לי` reads as a future; `יעזור נא` would mark the wish (kept: the peace chant
   2.1.1a has the same form).
