# Review of DJ1

## Pass 0
Kept: all lines were read from the Chinese (`text`) with Wang Bi (`comm … 王`), and the reading (`blind/DJ1.txt`, 499 lines) was on disk before any closed file was opened. Three limits:
- The file was written in one save for the whole key, not chapter by chapter.
- A directory listing showed the names of closed files, not their text.
- The book is known from modern translations; nobody reads it blind in that sense. Heshang Gong was read after pass 0.

## How passes 1–3 were done
Every line was compared with the blind reading, and most edits of all three passes were noted during that one comparison; they were then applied as three batches. The Hebrew was read once more by itself (the `>` lines only), after the edits; in the two keys it found only two more lines (28.11, 53.3) and one heading (43). So the counts by pass show the kind of the change, not three fully independent readings. A line changed in two passes is counted in each.

## Lines changed
169 `>` lines differ from the draft. By kind: fidelity (1) 59, consistency (2) 39, Hebrew (3) 74. `verify DJ1` and `check_bible_quotes.py`: 0 problems.

## Notable changes
- 3.8–3.11: "their heart, their belly" → `מרוקן את הלב, ממלא את הבטן…`. 其 is open: Heshang Gong reads it of the sage himself too.
- 4.3–4.6: `חודה … אבקהּ` → `החוד, הסבכים, האור, האבק`: the same Chinese as 56.5–56.8, and whose they are is open.
- 4.7: `וכאילו ישנה` → `כאילו אולי קיימת`: heard "as if asleep"; 或 was dropped.
- 7.7: `שאין לו שלו` → `שאין לו דבר משלו`.
- 10.1–10.12: "will he be able" → infinitives and `האם אפשר…`: the Chinese names no person.
- 11.2–11.11: 有 was dropped; `באין` vocalized; `היש … והאַיִן` as nouns.
- 13.12, 13.14: `יותר מאשר לעסוק ב…` → `כמו את כל שתחת השמים`: "more than" is one interpretation; it is now in the note.
- 14.9–14.10: "above it / below it" → `מלמעלה אינו מאיר, מלמטה אינו חשוך`: 其上 is its own upper side.
- 19, 20.1: `כַּלּוּ`, `השליכו`, `הראו` → `לגדוע`, `להשליך`, `להראות`: heard as past tense.
- 21.15–21.16: `אבי הכול` → `תחילת הכול`: it sounded like God the father; both old commentators have "beginning".
- 22.1–22.6: `ונשאר`, `ונעשה` → `ואז` (則): the verbs were ours.
- 22.11, 24.6: 長 `נשאר בראש` → `מאריך ימים` (Heshang Gong: "lasts long"); note.
- 24.8, 31.2: 物或惡之 → `אולי הדברים שונאים את זה`: the Hebrew could be heard as "things that people hate".
- 26.8: `בקלות` → `בקלות ראש`: heard "one easily loses the root".
- 28.20: `הגזירה` → `הגוזר`: heard "decree". The footnote's garment "cut without cutting" had no source and is out.
- 30.10–30.14: 勿 is a prohibition; it was told as a statement.
- 31.4–31.16: `השמאל`, `הימין` → `צד שמאל`, `צד ימין`: heard as politics.
- 31.10–31.11: 美 is a verb in both ("finds it beautiful"); the two lines now answer each other.
- 36.12: 利器 `המועילים` → `החדים`: the draft followed Wang Bi's gloss.
- 37.5: the question mark was ours; now a condition.

## Introduction (`translation--intro.rtl.md`)
Out, for want of a source on disk: "among the most translated books in the world", the bamboo slips and their date, "read in China for some two thousand years"; "most chapters rhyme" → "some". Out as interpretation: "not-doing is not idleness".

## Open points
- 15.17 蔽不新成: a crux, now in `*…*`.
- 4.1 或: "perhaps" or "again" (Wang Bi 又); 1.10 同謂之玄: the cut; 28.19: who is made head of the officers. Alternatives in notes.
- 13.12–13.15: the syntax stays open; the commentators disagree.
- 16.8 命 `הצו`: bound by the older rows, but a modern ear hears a call-up order.
- 17.6 悠 `מהורהר`: also "far off".
- 20.2, footnote (polite "yes" / rude "yeah") and 5.2 ("later commentators" on the straw dogs): no source found on disk; left, please check.
- 12.9 (= 38.22, 72.9) `מסיר את ההוא`: stiff; left because 彼 / 此 is a fixed pair.

## Renderings to change (`renderings.md` §6; not touched)
- 無欲 `בלי רצון` → `בלי רצונות`: the singular is heard "unwillingly", and it is the word of 志 (3.10, 33.6).
- 恬澹 / 澹: add `רוגע`, `רגוע`. 強為之: add `בדוחק`. 篤: `עד תום`.
- 功成: one string, `ההישג נשלם`. 貨: `רכוש`. 盜賊: `גנבים ושודדים` (盜 the thief, 賊 the robber).
- 曰 "is called": `נקרא`, not `שמו` (heard "they put", or "his name").
- 知 in 28.1, 28.7, 28.13: `להכיר`, an exception; `לדעת את הזכר` is heard sexually.
- 長: add `מאריך ימים`.

## Heard as other words
`ישנה` → asleep / old; `לפנים` → formerly; `באין` → in the absence of; `לשים` → to put; `חלק` → a part; `שמו` → they put; `מראה` → mirror; `העברים` → the Hebrews; `רוח העמק` → the valley wind; `בקלות` → easily; `הגזירה` → the decree; `סוטה` → a pervert; `היתר` → the rest; `אחוז` → percent; `תפלה` → prayer; `נעצר` → arrested; `נח` → Noah; `גולשת` → surfing; `מכיל` → the therapists' "containing"; `מרפסת` → a flat's balcony; `כלו`, `השליכו`, `הראו`, `חבקו` → past tense.

## Every changed label (`>` line)
1.3, 1.7, 1.8, 1.10, 1.11, 2.4, 2.10, 2.11, 2.16, 3.3, 3.5, 3.8, 3.9, 3.10, 3.11, 3.12, 3.14, 4.1, 4.3, 4.4, 4.5, 4.6, 4.7, 5.8, 6.1, 6.5, 7.2, 7.3, 7.7, 8.2, 9.4, 9.8, 10.1, 10.2, 10.3, 10.4, 10.5, 10.6, 10.7, 10.8, 10.10, 10.11, 10.12, 11.2, 11.3, 11.4, 11.5, 11.6, 11.8, 11.9, 11.10, 11.11, 12.6, 12.7, 13.12, 13.13, 13.14, 14.2, 14.4, 14.6, 14.9, 14.10, 14.13, 15.2, 15.5, 15.7, 15.14, 15.17, 16.2, 16.7, 16.9, 16.10, 16.13, 16.14, 16.18, 17.1, 19.1, 19.3, 19.5, 19.6, 19.9, 19.10, 19.11, 20.1, 20.7, 20.11, 20.12, 20.16, 20.19, 20.20, 20.21, 20.22, 20.23, 20.26, 20.27, 21.1, 21.15, 21.16, 22.1, 22.2, 22.3, 22.4, 22.5, 22.6, 22.11, 22.14, 22.16, 23.2, 24.1, 24.2, 24.6, 24.8, 24.9, 25.9, 26.8, 28.1, 28.7, 28.11, 28.13, 28.16, 28.20, 29.1, 29.7, 29.11, 30.5, 30.10, 30.11, 30.12, 30.13, 30.14, 31.2, 31.3, 31.4, 31.5, 31.8, 31.9, 31.10, 31.11, 31.15, 31.16, 31.19, 31.22, 32.6, 32.11, 32.12, 34.1, 34.4, 34.6, 35.1, 35.2, 35.3, 35.4, 35.6, 35.8, 35.9, 35.10, 36.1, 36.2, 36.3, 36.4, 36.5, 36.6, 36.7, 36.8, 36.11, 36.12, 37.5, 37.8, 37.9
