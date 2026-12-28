# The last reading, A (Round 15 run 7): VS, HV, VM, GM, AL, and the introduction of project 3

The stumbles were written to `<S>/data/<KEY>--ear.txt` (one line may hold several copies of one place) before the annotated file of that poem was opened. **Not wholly fresh:** the reviews of VS and HV, `renderings.md` and the translator brief §3 were read after the reading of VS, and so before that of the other four; single lines of GM and AL had been printed by `grep` and `lemma`. The פירוק was read only in the entries opened for a note.

| Poem | Notes written | `>` lines changed | New footnotes | Footnotes corrected | Sentences of the introduction changed |
|---|---|---|---|---|---|
| VS | 16 | 12 | 6 | 0 | spelling only (`מלה` → `מילה`, also in the notes) |
| HV | 18 | 22 | 4 | 1 | 1 |
| VM | 13 | 18 | 4 | 1 | 1 |
| GM | 12 | 12 | 5 | 4 | 0 |
| AL | 7 | 4 | 2 | 0 | 2 |
| Project 3 | – | – | – | – | 1 |

Checks: `verify --strict`: 68 problems in the five poems, all "translation != annotated", one for each changed line (no `build` was run); the three repeated-line differences are the licensed ones (GM 25.3 / 26.3, AL 6.6 / 7.3, AL 24.3 / 26.3). `check_bible_quotes.py`: 0.

## Notable changes
- HV 102.1–3: `לא נערה טובה אחת … היא הפכפכת לב` → `רבות מן הנערות הטובות … הפכפכות לב הן לגברים`: heard as "not one good girl". For the same reason (*margr*, `לא אחד`) 30.4–6 and 75.3 → `רבים`.
- HV 162.4–6: `מן השירים האלה … תהיה / חסר זמן רב` → `בלי השירים האלה … תהיה / עוד זמן רב`: heard as "you will lack much time".
- HV 5.4, 30.1: `לקריצת עין` ("for an instant") → `לקריצות עיניים`. In 78.4 the instant is meant: unchanged.
- HV 150.1: `אם אראה, ירוי באיבה` ("I, shot") → `אם אראה נורֶה באיבה / כידון`.
- HV 146.4: `עזרה שם האחד` ("there") → `עזרה שמו של האחד`.
- GM 50.4–6: `כאשר הייתי, לבנו` ("I became his son") → `כאשר את בנו / המהולל של מִידְוִידְנִיר // הרגתי, אני לבדי`.
- GM 3.1–3: `כי שלום לך מבקש / וֶרָטִיר שיהיה` → `כי בשלום מבקש / וֶרָטִיר שתהיה`.
- GM 21.3: `דג שטוב לו בשיטפון` → `דג, וטוב לו בשיטפון`.
- VM 11, 13–14: `המושך כל / יום` → `המושך מדי יום / את היום`; `המושך מדי לילה / את הלילה`.
- VM 11.1, 13.1, 15.1, 17.1: `אמור זאת, כי על הרצפה אתה רוצה` ("say that") → `שהרי`.
- VM 2.4: `שחשבתי לחזק` ("I meant to strengthen") → `שחשבתיו חזק`.
- VS 35.5–7: `ולא על שלה – על בעלה – שמחה ביותר` → `ואינה, על שלה, / על בעלה, שמחה ביותר`.
- VS 39.5: `ומי שמפתה של אַחֵר / את לוחשת־אוזנו` → `ומי שמפתה את לוחשת־אוזנו / של אַחֵר`.
- VS 47.7: `לפני שאת ההוא / יבלע` → `לפני שיבלע אותו`. VS 32.1: `שנראה לי` ("it seems to me") → `שנגלה לי`.
- AL 6.4, 8.4: the line no longer breaks after `לא` and `מכל`. AL 17.6: the base lacks the closing quotation mark; added, with `[היתר מרכאות]`.

New footnotes: who is meant or what it is, where the reader could not know. VS 30.9, 51.7, 55.5, 56.1, 57.5, 60.7; HV 106.1, 109.5, 142.7, 155.1; VM 5.6, 41.1, 47.1, 51.6; GM 3.3, 5.6, 19.1, 32.6, 53.4; AL 3.4, 6.3. **VS now has 21 footnotes**, more than the 15 of the brief: some of the 15 it had explain no kenning; the coordinator may cut.
Prose that said more than the lines: HV 76.6 (note), GM 47.1, 54.1 (notes), GM 48.1 ("four" names with "father": 48 has three), VM introduction ("all" the last questions are about the end: 48–49 are not), AL introduction ("without a mistake").

## Left, and why
- HV 66.6 `קולע … לפרק`, 30.6 `בעור יבש`, 107.1; VM 10.6 `קר־צלעות`, 31.6, 43.8, 49.1; AL 5.6: strange in the Norse too; the working notes explain them.
- AL 28.3 `הגברים` among the peoples: *halir* can only mean "men" (Finnur Jónsson), who finds it superfluous.
- AL 8.1 `ממך לא / תימנע`: mending it moves a word into another entry.
- VS 37.7 `אולם־בירה` may be heard as "capital"; `אולם` and the drink are the poem's.

## For the coordinator
- `הנעלים` is heard as "the shoes". It is `הַנַּעֲלִים` now in HV 159.3, VM 38.1, 42.1, GM 5.6. Bare still, in poems not mine: HM 4.1, TK 14.5, BD 1.5 (each with an adjective that helps).
- `חזון הרואה` (`חזון` is reserved; the title is `חיזיון הרוֹאָה`) was mended in my five files; it still stands in the notes of LS (5 lines) and SK (1).

## Misheard words (bare form → heard as)
`הנעלים` → the shoes; `ומשוקי` → and markets of; `מעושר` → tithed; `אילו` (which) → if only; `לו` (if) → to him; `אפר` (I will break) → ash; `לקרב` (to battle) → to bring near; `אבריה`, `אבריך` → her / your wings; `אל לך` → to you; `לקריצת עין` → for an instant; `לא אחד`, `לא אחת` → not one; `שנראה לי` → it seems to me; `שחשבתי לחזק` → I meant to strengthen; `בגורל` → by lot; `צמא אל` → longing for; `שם ה…` (is called) → there; `ירוי` after `אראה` → I am shot; `מגודל` → oversized; `אחד מסוים` → officialese; `השם` → God (again, in the HV introduction).

## Changed labels
- **VS:** 9.7 14.1 14.3 31.5 32.1 35.5 35.7 39.5 40.5 41.1 47.7 59.1 
- **HV:** 5.4 8.4 10.4 30.1 30.4 30.6 67.3 67.4 75.3 100.1 102.1 102.3 113.7 124.6 129.5 136.6 146.4 150.1 156.1 159.3 162.4 162.6 
- **VM:** 2.4 5.4 8.3 11.1 11.4 11.6 13.1 13.6 14.1 14.3 15.1 16.4 17.1 23.4 38.1 39.4 42.1 50.4 
- **GM:** 3.1 3.3 5.6 7.1 8.1 11.1 21.3 22.1 25.4 31.3 50.4 50.6 
- **AL:** 4.1 6.4 8.4 17.6 
