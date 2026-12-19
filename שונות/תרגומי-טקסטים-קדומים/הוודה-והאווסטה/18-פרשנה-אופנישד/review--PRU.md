# Review of PRU (the Praśna Upaniṣad) – Round 9 run 3, reviewer R1

Scope: all 251 lines, against the GRETIL base (no morphology; forms checked where a fix depended on them) and Hume 1921
line by line; notes and intro scanned.

## Counts (lines fixed)
| Kind | Lines |
|---|---|
| fidelity | 2 |
| brackets | 1 |
| tense / mood / person / number | 5 |
| consistency | 4 |
| Hebrew / echo | 1 |
| notes and intro | 2 |
| **total** | **15** |

After the fixes: `build PRU`; `verify PRU --strict` 0 problems (one listed repeat, 2.4c / 2.4e, justified by the
translator: the breath / the king bee); `check_bible_quotes.py` on the annotated, intro and built files 0.

## Fixed lines
| Label | Before | After | Why |
|---|---|---|---|
| 1.2b | `"שבו (כאן) עוד שנה` | `"תשבו (כאן) עוד שנה` | *saṃvatsyatha* is a future (the note already said `תשבו`; the pun *saṃvatsara* / *saṃvatsyatha*) |
| 1.7a | `זה הוא – וַאישְׁוָנָרָה, … הנשימה – האש הזורחת.` | `זה הוא שעולה: וַאישְׁוָנָרָה, בעל כל הצורות, הנשימה, האש.` | *udayate* is the finite verb ("rises"); "shining fire" made it an attribute of *agni*; `עולה` as *udayati* in 1.8b |
| 1.11b | `(שוכן) בחצי התחתון` | `(שוכן) ב(חצי) התחתון` | "half" is not in this line (supplied from 1.11a): bracketed |
| 3.4a | `כמו שמלך־המלכים מפקיד` | `כמו שמלך עליון מפקיד` | *samrāj* `מלך עליון` (RV, AB 8); `מלך־המלכים` is also the Aramaic royal title of Ezra–Daniel |
| 3.4b | `'שלטו על היישובים האלה …'` | `'הנהג את היישובים האלה …'` | *adhitiṣṭhasva* is a 2 sg imperative (the translator had marked `(?)`); adhi-√*sthā* `הנהיג` (SVU) |
| 3.8c | `האלוהות שבארץ – היא תומכת` | `האֵל שבארץ – הוא תומך` | *devatā* in the singular is `האֵל` (AB 7.23–24); `אלוהות` was a third Hebrew |
| 4.6c | `אז, בגוף הזה, הנחת הזאת.` | `אז, בגוף הזה, נהיית הנחת הזאת.` | *bhavati* ("arises", Hume) was not rendered |
| 4.7a | `בעץ־המשכן` | `בעץ־הלינה` | *vāsavṛkṣa* "roosting tree" (the פירוק itself said `עץ הלינה`); `משכן` is the Tabernacle's word |
| 5.1b | `מי … שהוגה בצליל־האוֹם` | `מי … שיהגה בצליל־האוֹם` | *abhidhyāyīta* optative (Hume "should meditate") |
| 5.5a | `ומי שהוגה בשלושה יסודות` | `ומי שיהגה בשלושה יסודות` | the same optative |
| 5.1c | `איזה עולם הוא כובש בזה?` | `באיזה עולם הוא זוכה בזה?` | "winning a world": *abhijayante* `זוכים` at 1.9c, 1.10a – one Hebrew in the text |
| 6.3a | `הוא חשב:` | `הוא הרהר:` | *īkṣāṃ cakre* = √*īkṣ*, fixed as `הרהר` (§11.36, AIU) |
| 6.6b | `… – דעו, למען לא יפגע בכם המָוֶת` | `…, אני יודע – למען לא יפגע בכם המָוֶת` | *veda* is a perfect 1/3 sg (the 2 pl is *vida*), not an imperative; Hume "Him I know" |
| intro | `כאֵשׁוֹת מזבח` | `כאֵשׁוֹת הזבח` | `מזבח` is gated to *vedi*; the text speaks of the sacrificial fires |
| 4.3 note (l. 833) | `אֵשׁוֹת המזבח` | `אֵשׁוֹת הזבח (`מזבח` שמור ל־*vedi*)` | as above |

## Base gaps and problems
- Confirmed: no commentary words inside the root text (each section read against Hume).
- Confirmed the seven copying errors the translator corrected (1.7b, 1.10b, 2.1a, 4.4b, 4.5b, 5.5e, 6.4b) and the
  mis-segmentation of 4.10–4.11 (*yas tu somya* of 4.11 at the end of 4.10b; 4.10c *sa sarvaḥ*).
- 1.11b *pare*: the RV (1.164.12) reads *upare* "in the lower"; the translation follows the RV and Hume (noted).
- No further gap.

## Open questions
1. 1.10b, 4.5b etc. are translated as corrected without a sign in the `>` line (the notes say so); guidelines §6.8 has no
   mark for "emended"; the coordinator may want `⟨ ⟩` or `?` there.
2. *saṃ-ni-√dhā* `מניחה` (1.6a) vs `מעמידה` (3.4c): two senses ("collects" / "sets apart, appoints"); kept.
3. *prāṇa* fem. in the hymn (2.5–2.13) vs the masculine king bee (2.4e): kept as the translator justified it.
