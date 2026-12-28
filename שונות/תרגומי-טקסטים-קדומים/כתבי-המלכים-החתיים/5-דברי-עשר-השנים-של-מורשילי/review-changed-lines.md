# The reader of the changed lines (TY, TW, SP, DS), Round 16 run 4, 2026-12-28

**Read:** all 281 listed lines, each with its neighbours, and the notes of the listed lines. My short reading was on disk before our Hebrew for TW, SP and DS. **For TY it was not:** I read the Hittite of TY first, but wrote no reading down, and part of the Hebrew was printed together with it. No dictionary or edition was opened; the grammar arguments below are mine.

| Text | Listed lines read | `>` lines changed | Every changed label |
|---|---|---|---|
| TY | 75 | 3 | 11.9 25.8 33.2 |
| TW | 58 | 1 | 11.15 |
| SP | 19 | 1 | 74 |
| DS | 129 | 5 | 3.23 3.24 13.12 29.13 30.15 |

TY 11.9 was not on the list (a neighbour of 11.8).

## Before → after
- **DS 3.23–24:** `ומאחוריו את הנַּהָגִים שלו, / שישה צמדי סוסים, הוא מחזיק` → `ומאחוריו הנַּהָגִים שלו, / (ו)שישה צמדי סוסים *מלווים* אותו`. Against Reviewer 3: both copies have EGIR-*an-na-an*, with an enclitic "him" that the old line dropped. The verb is singular, so the other reading stays in the note.
- **DS 13.12:** `[…]… *ממך* אני הולך` → `[…]…מִיתָּה מטה הלאה אני הולך`. *-mi-it-ta* looks like the end of a place name (Durmitta?); *kattan arḫa* had no Hebrew (now as in 25.21).
- **DS 29.13, 30.15:** `אי־שם` → `אי־פעם`. *kuwapi* with irrealis *man*: "if I ever had a son"; "somewhere" asks where he is. *kuwapikki* is of time in 26.19 and 30.11 too.
- **SP 74:** `כפי שאותו שָׁם […]` → `וכאשר הם שָׁם […]`. The lost verb was a plural present; -*at* can be "they" (as TY 24.6), and HPM reads it so. Noted as our reading.
- **TW 11.15:** `אשר על השולחן` → `שולחן אשר עליו`: "at which table", not "which is on the table".
- **TY 11.9:** `והָאֵלִים` → `הָאֵלִים`: no -*ia* here, as in 8.4.
- **TY 25.8:** `ממנה` → `(ממנה)`: our word.
- **TY 33.2:** `[קצרה מדי]` → `[קצרה]`: "too" is not in the restored word.

## Notes and פירוק
- Notes added: TY 15.7 (a footnote: `שוב … לא` is "no more", also 24.4, 24.8, 34.1), SP 74, DS 3.11 (*apūš* may be the object), 13.12, 27.4. Rewritten: DS 3.24, 13.13.
- DS 13.8, 13.11: written *man*, not *mān*. `אם` is kept, since the verbs are present (potential); gloss and note now say so.
- Wrong glosses: "divine name" stood beside the king's title (`שִׁמְשִׁי`), the town Aštata and Manapa-Tarḫunta; German lemmas for the Storm-god and the Sun-deity replaced. DS 3.30 *mekki* is `רב`, not `מאוד`.
- Ten unlisted entries of each text, drawn by script: besides DS 3.30, only the "divine name" glosses (SP 22, TY 25.2) were wrong.

## Prose
- TY introduction: "two tablets" → two tablets and a small scrap of a third (KBo 16.4); `[ ]` = lost in every copy.
- `parallels-index.md`: **part II had been pasted into the middle of the sentence in line 3** (at the words "## The table"). The sentence is whole again, and part II stands after part I, above the real "## The table". "The queen's letter" → "the queen's first message": it came by a messenger (DS 26.9).
- The other introductions, the headings and the rest of part II: no sentence found that says more than its lines. DS's "the son was killed" comes from the plague prayers, as the introduction itself says.

## Weighed and left
- *namma*: DS 2.11, 8.1 `הבריא שוב`; 15.12 `ושוב לא`; 16.8 `לא עמד עוד`: right. TY 7.2 `גם` for *namma* is weak, but I found no better word.
- Irrealis *man*: TY 24.2, DS 15.10 `עמד ל־`; TW 5.13 `לוּ`; DS 29.12–15, 30.15–17: right.
- IKŠUD `מצא`; *ištarni-šummi* `בינינו`: right in every listed copy.
- DS 24.6 *arānzi*: the spelling *a-ra-a-an-zi* differs from "arrive" in 25.12 (*a-ra-an-zi*), and -*an* is an object: "stop, hold" stays, starred.

## Doubtful
- DS 3.11 *apūš*; 3.24 the subject of *ḫarzi*; 8.2–8.3 whether Kammala is a second subject ("and Kammala") or only its troops; 13.8–13.13 as a whole.
- DS 27.3–27.6: INA UD 7.KAM is "seven days" once and "on the seventh day" once; the second numeral is damaged.
- TW 5.6–5.14 (questions or narrative), 7.19 `(לא)`, 10.18 -*ši* ("about it" or "against her"), 11.10–11.16.
- TW 7.3 stands inside speech (-*wa*); we have no quotation mark there, since its beginning and end are lost.

## For the coordinator
- `build` for all four; then `build_parallels_index.py`.
- `review-DS.md` proposes *kuwapi* with *man* = `אי־שם` for the renderings: now `אי־פעם`.

## Checks
`verify TY TW SP DS --strict`: 10 problems, all "translation != annotated" (the ten lines above). `check_bible_quotes.py`: 0.
