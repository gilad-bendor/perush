# Review of TG1 (檀弓上)

## Pass 0
Kept: the reading (`blind/TG1.txt`, 913 of the 916 labels) was on disk before any closed file was opened. Its limits:
- It was saved in three groups (sections 1–25, 26–70, 71–113), not section by section.
- It was made from the bare text (`text`). The commentaries were read only after the Hebrew was open; the glosses of Zheng Xuan in it are from memory.
- Some rows take several labels together, mostly repeated lines: 53.8–11, 54.16–18, 70.26–27, 74.11–14, 82.4–5, 91.1–2, 91.3–4, 100.7–9. No row of their own: 72.9, 77.5, 77.6.
- The text is well known from modern translations; nobody reads it blind in that sense.

## How passes 1–3 were done
Pass 1: every line against the blind reading and the Chinese, then Zheng Xuan whole, Kong Yingda and Chen Hao at the doubtful places, and Legge 1885 (but for sections 18–20). Pass 2: `lexmap TG1` whole, `conc` against the other keys. Pass 3: the `>` lines alone, all of them, after passes 1 and 2 were applied. Many of the Hebrew slips had been noted during the first comparison and were applied in pass 3.

## Lines changed
**124 `>` lines of 916 differ from the draft.** Per pass: 1 (fidelity) 72; 2 (consistency) 13; 3 (Hebrew) 42. Three lines (34.5, 69.12, 97.3) were changed in two passes. `verify TG1`: 0 problems; `check_bible_quotes.py`: 0.

## Notable changes
- 1.9, 1.12: 猶 "still" was dropped → `עוד הלך בדרכם`.
- 2.2, 2.6, 2.10: `סועדים` was heard "dine" → `ניגשים ומטפלים`.
- 4.3, 4.7: 先君子 `אביך המנוח` → `אבי ביתך המנוח`: Kong Yingda says it is Confucius, the grandfather.
- 7.4: `כבשו אותו כבשר` → `עשו ממנו בשר כבוש`: heard "they conquered him".
- 15.19: `אם בו לא יצא` → `בו אינו יוצא`: 不出 is told as a fact (Zheng Xuan), the condition is only in 15.20.
- 17.4, 17.7, 17.8: 敗績 `המרכבה התהפכה` → `פרצו מן השורה` (Zheng Xuan: 驚奔失列); no old commentary at hand has an overturned chariot.
- 18.16: 起 `הרם אותי` → `קום`: it is said to the son. 18.17–18: 夫子 is `המורה`, not `אבי`; the note says it is the son who speaks.
- 21.3–4: 爾毋 is a prohibition to "you" → `אל תעשי אותו…`.
- 34.12–16, 99.1: 寢 `חדר השינה` → `בית המגורים`: one does not wail for a teacher in a bedroom.
- 44.10: `אשא עיניי` beside a mountain made an echo of Psalm 121 → `ארים את מבטי`.
- 50.2–5: `במקום שחסר…`, `מיותר`, `וייוותר` could not be followed aloud → `במקום צער חסר וטקס עודף – / מוטב טקס חסר וצער עודף`.
- 51.7: `להלין אותו` → `להחזיר אותו לעוד לילה`: a reserved word of Jewish burial law.
- 57.2, note: the elder brother is 子柳, not 子碩: Zheng Xuan's 子碩兄 is said of 子柳.
- 62.1: the question was ours; now `כשתומכים…`.
- 69.12: `הם` was heard as the vessels → `כי (המתים) נחשבים לרוחות בהירות`.
- 70.2: 問 `שמעת` → `שאלת`; 70.4–5: 欲 `מוטב` → `רוצים`, as in 70.20 and 70.26.
- 72.13: `עושים את הוריהם למתים` → `נוהגים בהוריהם כבמתים`: heard "how did they kill their parents".
- 76.5, 88.11: `עשו`, `בחרו`, `וקברו` were heard as past tense.
- 98.1: 並作 `בזה אחר זה` → `הכול יחד`: the opposite (Chen Hao: 一時並起).
- 107.5: 尼父 `אבא ני` → `ני־פו`: 父 is read 甫, a respectful word for a man (Kong Yingda), not "father".

## Notes, parallels, headings
- **הקבלה** out: 9.13 (Jewish custom, no verse and no source on disk), 69.12 (Isaiah 26:14: only the word "dead" in common). Moved: Qohelet 9:5 from 72.13 to 72.3, where the Chinese has 無知.
- 15.1: Zheng Xuan has the slander, not the poison. 67.2: the Analects are not on disk; Chen Hao's remark on the missing name took its place. 75.7: now says who reads it so.
- Headings changed: 16, 36 ("blind from weeping": the lines do not say it), 54, 63, 68, 84, 89.
- Introductions: read against the lines; no change. `project.md`: 55 and 57 made exact, 44 completed; rows added for 3, 7, 14, 43, 73, 74, 80.

## Open points
- 5.2, 5.4 (頹, 頎): two sound words; ours follow Zheng Xuan's glosses (順, 至), which only repeat the next word.
- 17.6 末之卜也: kept after Zheng Xuan, now in `*…*`.
- 25.9 行道之人: "who walks the way" or "any man on the road"; Zheng Xuan has the first; the Hebrew leaves both open.
- 31.6 婦人: the wife (Chen Hao) or the women of the house.
- 44.12 放: "to lean on" or "to imitate"; ours is the second.
- 54.1 司寇: transcribed as a clan name (Kong Yingda, from the Shiben); it may be the office (`השופט`, as 70.36).
- 71.10 交政: free; the exact sense is a guess.
- 97.3 藏焉: "store something in it" (Kong Yingda) or "hide it away"; both in the note.

## Renderings that need a change (not applied outside TG1)
- §7.4 尼父 `אבא נִי` → `נִי־פוּ`; 107.5 carries `[היתר: 尼父]` until then.
- 寢 (the building) → `בית המגורים`: TG2 31.8, 31.9, 52.8 have `חדר השינה`; the same for both halves.
- 神明之也: TG2 19.9 `כי הם רוחות והם בהירים` against TG1 69.12 `כי (המתים) נחשבים לרוחות בהירות`.
- 敗績 of horses → `פרצו מן השורה`; of an army `תבוסה`.
- 尺 is `רגל` here and `אמה` in DJ2 69.3; `רגל` has a note at 6.8.
- 昔者 is `לפנים` in TG and `פעם` in the Zhuangzi; after it put a comma, or it is heard "forwards" (1.10).
- The generated parallels table in `project.md` is out of date until `build` runs (9.13, 69.12, 72.3).

## Words heard as other words
`סועדים` (dine) · `כבשו` (conquered) · `למרגלות המיטה` (at the feet, where the sons sit) · `אשא עיניי` (Psalm 121) · `במקום ש…` (in a place where) · `מיותר` (superfluous) · `שוב` (again, for "go back") · `מארח ישן` (a sleeping host) · `השתחווה לו` (he bowed) · `עשו`, `בחרו`, `קברו` (past) · `כלי האבל האציל` (the noble mourning) · `במקומי` (instead of me) · `עושים למתים` (kill) · `להלין` (Jewish law) · `היתרים` (halakhic permits) · `הוא` in 19 (no owner) · `לזה` in 74 (no owner).

## Every changed label
- Pass 1: 1.6, 1.9, 1.12, 2.2, 2.6, 2.10, 4.3, 4.7, 9.4, 9.8, 12.4, 14.5, 15.16, 15.19, 15.20, 16.1, 16.9, 17.4, 17.6, 17.7, 17.8, 18.6, 18.8, 18.11, 18.16, 18.17, 18.18, 18.21, 18.23, 20.2, 21.3, 21.4, 31.3, 31.6, 33.1, 34.5, 34.19, 35.3, 39.3, 41.5, 41.8, 44.13, 44.27, 44.29, 47.13, 53.2, 53.8, 53.9, 55.3, 55.8, 55.9, 57.2, 62.1, 62.3, 69.12, 70.2, 70.4, 70.5, 72.13, 79.1, 83.8, 84.1, 84.6, 85.3, 88.7, 88.8, 97.3, 98.1, 107.2, 107.3, 107.5, 113.1
- Pass 2: 34.12, 34.13, 34.16, 40.2, 40.7, 40.12, 75.4, 75.6, 77.1, 77.2, 82.1, 92.1, 99.1
- Pass 3: 1.10, 7.4, 12.5, 12.6, 15.5, 15.6, 15.18, 18.3, 18.27, 19.1, 19.2, 22.3, 23.3, 31.2, 34.5, 34.21, 37.2, 43.2, 43.3, 43.6, 44.10, 46.5, 50.2, 50.3, 50.4, 50.5, 51.7, 65.1, 66.6, 67.1, 68.6, 69.12, 71.10, 74.8, 74.9, 74.11, 74.12, 74.13, 76.5, 80.4, 88.11, 97.3
- Only the פירוק or a note: 6.8, 9.13, 15.1, 29.1, 67.2, 72.3, 75.7, 80.2
