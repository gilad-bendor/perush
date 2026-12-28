# Review of DJ2

## Pass 0
Kept: all lines were read from the Chinese (`text`) with Wang Bi (`comm … 王`), and the reading (`blind/DJ2.txt`, 581 lines) was on disk before any closed file was opened. Three limits:
- The file was written in one save for the whole key, not chapter by chapter.
- A directory listing showed the names of closed files, not their text.
- The book is known from modern translations; nobody reads it blind in that sense. Heshang Gong was read after pass 0.

## How passes 1–3 were done
Every line was compared with the blind reading, and most edits of all three passes were noted during that one comparison; they were then applied as three batches. The Hebrew was read once more by itself (the `>` lines only), after the edits; in the two keys it found only two more lines (28.11, 53.3) and one heading (43). So the counts by pass show the kind of the change, not three fully independent readings. A line changed in two passes is counted in each.

## Lines changed
126 `>` lines differ from the draft. By kind: fidelity (1) 25, consistency (2) 27, Hebrew (3) 76. `verify DJ2` and `check_bible_quotes.py`: 0 problems.

## Notable changes
- 38.15: `דקותם` → `שנעשו דקים`: heard "minutes".
- 39.8 其致之: "the matter comes to this" → `*הוא שמביא אותם לכך*` (Wang Bi: the one brings it about); marked, with a note.
- 39.21–39.22: `אלא` is out: the Chinese has no "but", and both old commentators read "neither jade nor stone". The other reading is in the note.
- 41.1, 41.5: `הגבוה`, `הנמוך` → `העליון`, `התחתון`: heard as a tall and a short scholar.
- 42.10–42.11: 損 and 益 now have one Hebrew each, crosswise as in the Chinese.
- 43.4, 43.6: `ברכה` → `תועלת`: 益 is no blessing.
- 45.8: 躁 `תנועה` → `חיפזון`, as in 26.
- 46.6, 69.8: 禍 `צרה` → `אסון`, as in 58.
- 49.10: `נותנות את אוזניהן` → `פוקחות כולן אוזניים ועיניים`.
- 52, 56, 63, 64.5–64.6: the imperatives (`עשו`, `טעמו`, `השיבו`, `תכננו`) are infinitives now: they were heard as past tense.
- 53.3: `סטייה` → `לצאת ממנה`: heard "perversion".
- 57.8: 利器 `מועילים` → `חדים` (with 36.12).
- 59.6–59.11: the chain is shortened so that it can be said aloud.
- 61.14: "so that both may get" → `שתיהן משיגות`: the purpose was ours.
- 62.1: `המחסן` → `החדר הפנימי`: "storehouse" was Heshang Gong's gloss.
- 62.10: the direction was turned round: the jade goes before the horses.
- 64.8: `מסל של עפר` → `מעפר נערם`; 64.22: `ומשיב את האנשים` → `ושב אל מה ש…`: the causative was Heshang Gong's.
- 72.8: `ואינו מכבד את עצמו` → `ואינו עושה את עצמו נכבד`: heard "has no self-respect".
- 77.13: a question that was ours → a statement (Wang Bi).
- 81.5–81.6: `רחב ידיים` → `בקיא`: heard "spacious".

## Notes and parallels
- Corrected credits: 60.1 (the crumbling fish is Heshang Gong's, not Wang Bi's), 43.2 (metal and stone), 79.4 (the creditor had no source).
- Two **הקבלה** added: 77.3 with Ezek 21:31 [equivalent], 78.2 with Job 14:19 [divergence]. The index in `project.md` must be rebuilt.
- 49.5: Fu Yi's 得 for 德 noted.

## Open points
- 50.2 十有三: three in ten, or thirteen: in the note.
- 51.9 亭之毒之, 59.4 服, 76.8 共: cruxes.
- 58, 65.9 福 `אושר`: aloud it cannot be told from `עושר`; the older corpora use it, so it stays.
- 65.16 大順 `ההסכמה הגדולה`: sounds legal; bound by the Zhuangzi's row.
- 65.3 愚 stays harsh (`שוטה`), as in 20.17.
- 78.12 with Isa 53:4 as [equivalent]: a loose contact; [divergence] would do as well.
- 79.6 徹 as a tithe "by the custom of Zhou": no source found on disk; left, please check.

## Renderings to change (`renderings.md` §6; not touched)
- 無欲 `בלי רצונות`; 曰 `נקרא`; 上士 / 下士 `המלומד העליון` / `התחתון`; 禍 `אסון`; 玄同 `האיחוד האפל`; 奧 `החדר הפנימי`; 盜賊 `גנבים ושודדים`; 昧 `חשוך` (`אפל` is 玄's); 益 `תועלת` where it is a benefit.

## Heard as other words
`דקות` → minutes; `הנחות` → discounts; `סטייה` → perversion; `הגבוה / הנמוך` → tall / short; `דוהר בקשה` (heading) → a request; `שלו` → his (vocalized); `רחב ידיים` → spacious; `המבוססת` → drunk; `עשו`, `טעמו`, `השיבו`, `תכננו` → past tense; `קשה לסידור` → office language; `המון` → slang; `אושר` → wealth (left).

## Every changed label (`>` line)
38.10, 38.15, 38.19, 39.1, 39.8, 39.15, 39.18, 39.20, 39.21, 39.22, 41.1, 41.4, 41.5, 41.9, 41.15, 41.22, 42.10, 42.11, 43.4, 43.6, 44.1, 44.5, 44.6, 44.8, 45.8, 45.10, 46.4, 46.5, 46.6, 46.7, 47.8, 48.8, 49.9, 49.10, 49.11, 51.8, 52.8, 52.9, 52.10, 52.11, 52.12, 52.13, 52.14, 52.15, 52.16, 52.17, 52.18, 53.3, 53.5, 53.11, 53.12, 55.1, 55.8, 55.10, 55.11, 55.12, 55.13, 55.14, 56.3, 56.4, 56.5, 56.6, 56.7, 56.8, 56.9, 57.8, 57.13, 57.18, 58.11, 59.6, 59.7, 59.8, 59.9, 59.10, 59.11, 59.12, 60.2, 60.9, 61.14, 61.15, 62.1, 62.10, 63.1, 63.2, 63.3, 63.5, 63.6, 63.7, 63.12, 64.1, 64.5, 64.6, 64.8, 64.16, 64.20, 64.22, 65.4, 65.7, 65.9, 66.1, 66.2, 66.3, 66.9, 67.7, 67.8, 67.9, 69.8, 70.1, 70.2, 71.2, 71.3, 72.4, 72.8, 73.10, 75.4, 75.5, 75.10, 76.9, 76.10, 77.12, 77.13, 78.1, 80.3, 80.4, 81.5, 81.6
