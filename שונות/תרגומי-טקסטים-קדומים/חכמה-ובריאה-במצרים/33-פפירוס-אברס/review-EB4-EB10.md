# Review R2: papyrus Ebers EB4–EB10 (Eb 242–853), the running entries (2026-12-25)

**Read:** all 263 running entries (EB4 56, EB5 46, EB6 37, EB7 20, EB8 2, EB9 43, EB10 59). Of the composed entries I read the Hebrew of Eb 572–692 as text, and elsewhere only what a running entry leans on.
**Pass 0 was blind for all 263.** The seven readings (`<DATA>/EB4--R2-blind.txt` … `EB10--R2-blind.txt`) were on disk before any annotated file, table, proposal, modern or points file was opened. Three deviations from the order: all seven keys were read blind first and compared afterwards, not key after key; `renderings.md` §19, which the brief orders read first, already quotes some of the Hebrew; and the edition was printed together with our Hebrew in the comparison, so passes 1 and "then the edition" were one step.
**One slip against the brief:** a read-only `git diff --stat` was run once. Nothing was changed by it.

## `>` lines changed: 56 (by the pass that changed the line first)
| | pass 1 (fidelity) | pass 2 (consistency) | pass 3 (Hebrew) | together |
|---|---|---|---|---|
| EB4 | 2: 251.5, 251.11 | 4: 251.9, 289.2, 307.4, 314.4 | 3: 251.10, 310.4, 313.6 | 9 |
| EB5 | 3: 385.2, 435.4, 436.2 | 0 | 1: 385.3 | 4 |
| EB6 | 2: 462.3, 476.1 | 2: 522.3, 522.6 | 5: 448.4, 499.2, 500.5, 509.6, 522.2 | 9 |
| EB7 | 1: 606.2 | 1: 620.4 | 0 | 2 |
| EB8 | 0 | 0 | 0 | 0 |
| EB9 | 3: 712.5, 766.15, 776.2 | 2: 766.11, 766.14 | 3: 763.2, 766.8, 767.2 | 8 |
| EB10 | 4: 794.4, 811.2, 811.3, 839.2 | 5: 796.2, 796.3, 840.2, 848.4, 853.2 | 15: 787.5, 808.4, 811.4, 811.6, 815.4, 821.4, 822.4, 832.2, 832.3, 833.1, 833.2, 833.5, 842.2, 852.1, 853.4 | 24 |
| all | 15 | 14 | 27 | 56 |

**Bullets only (12):** 247.4, 252.3, 337.2, 342.1 (a note added), 356.4, 356.7, 482.9, 499.6, 717.3, 763.7, 767.1 (a note added), 848.5.
**Table rows, `strings.tsv` (5; composed entries 308.4, 766.7, 766.17, 811.5, 841.3):** `לעשות לעיסה` → `לעשות עיסה` ("to chewing"); `לשים עליו` → `עליה` and `שיידבק בדמו` → `שתידבק בדמה` (the ear, feminine in every line around); `על פעולת מת` → `על (מקום) פעולת מת` (*s.t-ꜥ*, the TLA „Einwirkungsstelle"); `עד שיסתלקו` → `עד שיסורו`.
**Heading (`sections.tsv` and EB10):** 840.1 `קטורת לבית` → `סם־עשן לבית ולבגד` (*kꜣp.t*; `קטורת` is *snṯr*).

## Notable changes
1. 251.5: `ילעס מעט מזרעיו` ("chews some of his seed") → `יכורסם מעט מזרעיו, … על ידי איש…`: passive, the plant's seeds first, as in the Egyptian; *wšꜥ* is `כרסם` (25.3), so 314.4 too.
2. 251.11: the sentence of 123.3, now with its words: `בשל *זרמים* וריקבון; קשה לו לקום…`.
3. 499.2: `בנך` → `בְּנֵךְ`: the one word that tells the hearer that a mother is addressed.
4. 500.5: `מעל שפת הגאות` ("above the bank") → `משפת הגאות`.
5. 763.2: `תישפך, נזלת` (heard as "she will be spilt") → `תישפך אתה, נזלת`: the cold is addressed, and is masculine.
6. 811.2: `השד הוא אשר` ("the demon is the one") → `הַשַּׁד הוא זה אשר` (*nn-n* had been left out). 811.3: `להם` could be Shu and Tefnut → `להם (לשדיים)`, after the edition. 811.4 / 811.6: the quotation closes before the instruction 811.5 and opens again after it.
7. 385.3: `בא הוא אליו` → `בא (הוא) אליו`: the Egyptian names no subject; the note no longer sends the stone "to the eye" (*n=f* is the man). 385.2: `היוצאת` → `אשר יצאה` (perfective participle).
8. 766.11: `היא משמינה תחת זאת` ("she gets fat instead") → `היא שמנונית בשל זאת`. 766.8: `פיה` → `פִּיהָ` ("fairy"). 767.2: `תסובב אותה בסכין` ("rotate it") → `תקיף`.
9. 522.3, 522.6: `תחתיו / מתחתיו` → `בשל זה` (*ẖr* 850794); `מקולקל` → `מותסס`; 522.2: `עד שיירקב (הפצע)`: the fat was heard as rotting.
10. 815.4: `זהו צינון` ("it is a cold") → `זוהי הצננה`. 821.4, 822.4: `זהו כינוס` ("it is a conference") → `זהו כינוס (הרחם)`.
11. 852.1: `עישון` ("smoking") → `סם־עָשָׁן`; 853.4: `הן יעשנו` → `הן יאפפו (את עצמן) בעשן מהם`; 853.2: `הנוהל` (bureaucratic) → `ההנהגה` (PH, NH, HK).
12. 832.3: `נתנה את ראשה` → `את ראשיתה` (*dp* "beginning"). 833.1: `אשר לקחו לה שנים רבות` ("it took her") → `אשר עברו עליה`, the frame of 861.3, 862.2. 833.2: `כמי שתחת להבה, והוא חדל` → `כדבר…, והדבר חדל`.
13. 832.2: `היעדר סדר הוא לה מידי וסתה` → `היעדר הסדר שלה הוא, בידי וסתה`.
14. 787.5: `בצאת אל־השחר` ("going out to the dawn") → `אֵל־הַשַּׁחַר`. 833.5: `שוק` ("market") → `שׁוֹק`.
15. 796.2: `כטחינת` (heard as tahini) → `כפקעות־גומא מרוסקות`, as 49.2.
16. 794.4: `לפי מה שהיא סובלת` → `אל אשר היא סובלת ממנו` (*r* of place).
17. 606.2: `עליה` → `עִמָּהּ`; 435.4: `שומן על שעווה` → `עם שעווה` (*ḥr* of mixing).
18. 307.4: `שיימזג` (the word of *ꜣbḫ*) → `שיוּגַר` (*stf*, BR6). 620.4: `משיחה` → `משחה`. 840.2: `יסתלקו` → `יסורו` (*rwj*; `סילק` is *srwjj*).
19. `*…*` added where the edition itself doubts: 436.2, 462.3, 476.1, 712.5, 766.15, 776.2, 839.2.
20. Notes that said more than the line: 247.4 (six remedies: the line speaks of the sixth), 356.4 and 356.7 (a double meaning, "eye for eye"), 763.7 (a reserved word), 848.5.

## The incantations: who speaks to whom
- **356.7–8, 360.2–11, 763.2–7, 776.2:** one speaker, the healer. 360.8–11 `ראשיכם … אתכם`: the owners of the heads; the lines do not name them.
- **499:** healer – mother – healer – mother; **500:** mother (500.2–4), healer (500.5). The division follows Popko; the pronouns (`בְּנֵךְ`, `בני`, `תביאי`) let the reader hear it.
- **811.6–9:** masculine imperatives, the addressee unnamed; a note says so.

## Open points
- **Eb 296 = Eb 102:** identical, unchanged. *tm* (296.8 = 102.5) "not" / "wholly" stays open.
- 360.10–11: the TLA calls *tn* a dual; Popko translates a plural.
- 337.6, 356.8, 463.4, 482.9, 493.2 = 831.3, 733.4, 766.6, 766.19, 766.24, 811.4, 833.3, 837.4: doubtful, left with their marks. 766.19: the SAE edition emends ("untie … the other side"); the bullet has both views in short.
- `להבאת המים / מוגלה` (565.2, 731.4, 557.1, 858.7) for *jnj.t*: "to bring" is right by the lemma, but one hears "fetching water"; `להוצאת` is *šdj*'s.
- `הפרשה` stands for *wsš.t* (811.6) and *rḏ.w* (385.2); `רצועה` for *kꜣp* (831.4) and *sšn.t* (766.25); `נפוח` for *šfw* and *ẖn* (767.1–2): no reason is recorded.
- 385.3 *mw.yt* `*נוזל*`: the lemma is "urine"; 855.43 has `שתן`, 855.20 `נוזל`.
- 251 and Jonah 4:6: no note added. The line carries the plant's Egyptian name *dgm*, not the Hebrew word; `קיקיון` is our choice for it.
- 729.2 `זרע של *טמא*, של *טמאה*`: no better reading found on disk.
- Not checked: the composed drug lists of EB4–EB6, EB9, EB10 as text.

## For others
- **EB1 2.7** `בנך חורוס`: addressed to Isis; `בְּנֵךְ`, as 499.2?
- **BR4 26,6** `לפי הנוהל הזה` (*sšm*): the same phrase as 853.2, now `לפי ההנהגה הזאת`.
- **EB12:** no shared frame was changed.

## `renderings.md` §19 rows to change
- §19.6.2: *mrj*, *šꜣ* and the frames stand. None of the numbered rows is contradicted.
- `proposals-EB4-EB10.md` has older words for: 50270 *wšꜥ* `כרסם`; 42410 *wꜣm* `*באש*`; 148240 *stf* `הגיר`; 35940 *ꜥwꜣ* `מותסס`; 48060 *wrḥ.t* `משחה`; 80700 *nꜥg.w* `מרוסק`; 163400 *kꜣp.t* `סם־עָשָׁן`, 163310 *kꜣp* `אפף בעשן`; 144990 *sšm* `הנהגה`; 854585 *dbn* `הקיף`; 146050 *sqb.w* `הצננה`; 160890 *qnj* `שמנוני`.
- Always vocalized, too: `הַשַּׁד`, `בְּנֵךְ`, `אֵל־הַשַּׁחַר`, `שׁוֹק`, `פִּיהָ`. Never: `לעיסה` for "into a paste", `זהו צינון`, `עישון`.

## Every changed label
Lines: the table above. Composed: 308.4, 766.7, 766.17, 811.5, 841.3. Bullets: the list above; also 776.2 and 385.3 beside their lines.

## Checks
`ebers_tables.py check`: all composed; `refill`: done, 5 lines; `verify EB4 … EB10 --strict`: 0 problems; `check_bible_quotes.py`: 0. The German quotations were compared with the edition by script, and every פירוק with its line.
