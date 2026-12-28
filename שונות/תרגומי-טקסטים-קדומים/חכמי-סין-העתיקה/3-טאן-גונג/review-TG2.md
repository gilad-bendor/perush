# Review of TG2 (檀弓下)

## Pass 0
Kept: the reading (`blind/TG2.txt`, all 907 labels, one row each) was on disk before any closed file was opened. Its limits:
- It was saved in three groups (sections 1–25, 26–50, 51–75), not section by section.
- It was made from the bare text with Zheng Xuan beside it (`comm … 鄭`, allowed); for 46, 47 and 53, where the edition of his commentary lacks a leaf or the section cut is off, from the bare text only.
- The text is well known from modern translations; nobody reads it blind in that sense.

## How passes 1–3 were done
Pass 1: every line against the blind reading and the Chinese; Zheng Xuan and Chen Hao whole; Kong Yingda only at doubtful places (2–3, 15 in part, 23–25, 30–31, 40–41, 43, 46–48, 51, 61, 63–64, 71–72); Legge 1885 whole. Pass 2: a map of every graph that TG1 and TG2 share and render differently, and `lexmap TG2` (its commonest rows by eye). Pass 3: the `>` lines alone, all 907, after pass 2; then headings, notes, introduction, table. Many of the Hebrew slips had been noted during the first comparison and were applied in pass 3.

## Lines changed
**203 `>` lines of 907 differ from the draft.** Per pass: 1 (fidelity) 114; 2 (consistency) 28; 3 (Hebrew) 71. Some lines were changed in two passes. `verify TG2`: 0 problems; `check_bible_quotes.py`: 0.

## Notable changes
- 1.1, 1.3, 1.5: `צעיר ובוגר` contradicted itself → `מן הגדולים שבמתים הצעירים`, as TG1 12.5.
- 5.9: `נשען על שערו` was heard "on his hair" → `על השער שלו`.
- 13.14–16, 13.23–25: 父死之謂何 was tied to the next clause as "what will they say of it, if…" → `מות האב – איך קוראים לדבר כזה?`; 說 `ללמד עליך זכות` → `להסביר` (Zheng Xuan: 解).
- 13.28: `עוד` was ours; now letter for letter as 13.36.
- 15.7–8: 求 `לבקש מ` was heard as a request → `לחפש`.
- 15.25: `לב החיים … לבן` (the heart of life, a pure heart) → `לבם של החיים הוא לב של צער, בלי קישוט`.
- 15.47: `חוזרים לבכות` (cry again) → `שבים (מן הקבר), בוכים`.
- 15.56, 15.63, 65.10: 封 is read 窆 (Zheng Xuan): `נסגר הקבר`, `תערום עפר` → `הורדת הארון`, `תוריד אותו (לקבר)`.
- 20.2, 20.7: 舊君 `שליט ישן` (asleep) → `שליט קודם`.
- 28.19: `בא על עירי` → `בא להעניש את עירי`; 28.16, 28.19: the two bare 曰 now name their speakers.
- 31.34: 是以飲之也 `ולכן שתה` → `ולכן השקיתי אותו`: the cook speaks of himself as of the other two, in the same words.
- 31.11, 31.12, 31.36, 43.7: `שתה`, `השקה`, `ירה` were heard as past tense: vocalized.
- 40.7–8: `עמודי האבן`: Zheng Xuan says they are of wood → `העמודים העבים`, `עמודי האולם`. 40.10: 豈不得以 → `וכי אי אפשר לך לחדול?`
- 41.3–4: `המיסים` was the commentator's gloss → `מעמיסים עליו משא כבד`; the gloss is in the note.
- 48.8: `מוהל` (a circumciser) → `מיץ`. 70.17: `מיותר משבעים` → `יותר משבעים`.
- 50.7: 以吾為邑長 belongs to what follows, not to what precedes.
- 59.7: `להסתכל בקבורה שלו` (his own burial) → `לראות איך הוא קובר`. 60.11, 60.15: 祖 `סבו` → `אבותיו`.
- 62.7: 嗟 `הנה!` → `הי!`: a call without respect (Zheng Xuan). 62.11: `עד הלום` echoed 2 Samuel 7:18. 62.13: `לא אכל עד הסוף` was heard "did not finish his food".
- 70.15: 退然 `נסוג`, `קורס` → `מכונס`, `אינו יכול לשאת את בגדיו`.
- 71.5–9: who speaks, after Zheng Xuan: 衍 tells 子柳, 子柳 asks, 衍 answers (71.7).

## Notes, headings, introduction, table
- Notes: 15.21 (pots of gruel) and 15.64 ("mostly a grandson") had no source on disk: rewritten after Chen Hao. 39.3: 仲遂 made exact. 19.10 retagged. New notes at 1.1, 2.2, 3.8, 13.10, 13.29, 15.56, 24.10, 24.14, 27.18, 30.1, 31.28, 33.4, 34.4, 38.6, 40.10, 41.4, 49.1, 52.6, 55.3, 60.16, 62.15, 64.11, 64.13, 65.10, 71.3.
- **הקבלה**: all six stand; none added.
- Headings changed: 1, 13, 20, 21, 28, 29, 32, 39 (no feast in the lines), 60, 62, 67 (no tears in the lines). The heading of 35 stood twice, before 35.7: the second is deleted.
- Introduction: "cooks, refugees and hungry men" made exact: one of each.
- `project.md`: 28 and 71 corrected, 24 completed; rows added for 8, 10–12, 22, 23, 26, 32, 44–46, 48–50, 60, 64, 66, 73, 74.

## Open points
- 24.14: narration (Chen Hao) or the end of the speech (the edition's quotation mark): the line is narration, the note gives both.
- 27.18 舞斯慍: the ladder turns from joy to anger without a step; Chen Hao records proposals to emend.
- 28.5–21: Chen Hao cites the objection that Wu, not Chen, had a 大宰嚭; the names may be exchanged. Not in a note.
- 40.11–12: after Zheng Xuan; Chen Hao also has "your own mother" (其母).
- 46.4 忌: enmity (Zheng Xuan) or the day of death; both in the note.
- 51.2 君有饋焉: a gift to the ruler (Zheng Xuan, Kong Yingda) or from him; the line has the first.
- 52.6 宰夫: an official here, the cook in 31.31: two Hebrew words, on purpose.
- 62.15 微與: "not so!" or "a small thing"; both in the note.
- 63.8, 63.10: "everyone may kill him" (Zheng Xuan), not "everyone is killed".
- 28.10 / 28.18 則謂之何 keep two tenses, as their sentences ask.

## Renderings that need a change (not applied outside TG2)
- §7.1 封 read 窆 → `הורדת הארון`; as a mound `תל`. TG1 83.8 already agrees.
- §7.1 殤: add 長殤 `הגדולים שבמתים הצעירים`. 殉葬 → `להמית מלווים למת`.
- §7.3: 祖 `סב`, of a line of rulers `אבות`; 舊君 `שליט קודם`; 達禮 `הטקס המקובל`; 邑長, and 宰 of a town, `הממונה על העיר`; 書 (the book) `מסמכים`; 事 in mourning `עניין`.
- 敬 is the root כבד throughout TG2; `כובד ראש` is left for 儼然.
- `translation.rtl.md` and the generated parallels table are out of date until `build` runs.

## Words heard as other words
`על שערו`, `בשערו` (hair) · `שליט ישן` (asleep) · `מוהל` (circumciser) · `מיותר` (superfluous) · `בא על` (assaulted) · `שתה`, `השקה`, `ירה`, `הודיעו`, `עשו`, `עזבו`, `הרשה` (past) · `לב החיים`, `לב לבן` · `חוזרים לבכות` (again) · `לשבת באבל` (the Jewish seven days) · `כתבים` (the Hagiographa) · `כחישה` (denial) · `מצעים` (platforms) · `המדריך` (a guide) · `שם` (there) · `שמה` (to there) · `לא אכל עד הסוף` · `קבורה שלו` · `באמצע המעשה` · `רווח` for "customary" (profit) · `ראויה להלל` (to Hillel) · `עד הלום`, `על אם הדרך` (biblical) · `אבל אם כבר`, `פשוט` (slang).

## Every changed label
- Pass 1: 1.1, 1.3, 1.5, 2.2, 3.8, 7.3, 12.1, 12.2, 13.9, 13.12, 13.14, 13.15, 13.16, 13.20, 13.21, 13.22, 13.23, 13.24, 13.25, 13.28, 13.32, 13.35, 13.37, 15.5, 15.7, 15.8, 15.24, 15.25, 15.48, 15.56, 15.63, 16.3, 16.4, 19.4, 19.7, 19.13, 19.14, 20.12, 20.13, 21.6, 21.9, 21.10, 23.5, 24.8, 24.9, 24.10, 27.4, 27.5, 27.11, 27.35, 27.38, 27.39, 28.7, 28.8, 28.14, 28.15, 28.16, 28.19, 28.20, 29.4, 31.2, 31.3, 31.4, 31.16, 31.23, 31.28, 31.33, 31.34, 31.38, 34.5, 34.9, 36.5, 36.8, 38.4, 40.7, 40.8, 40.10, 41.3, 41.4, 41.5, 41.6, 41.11, 41.14, 46.4, 47.2, 47.3, 50.6, 50.7, 50.8, 52.6, 55.1, 55.3, 55.4, 56.5, 57.3, 57.6, 58.1, 58.3, 59.6, 59.12, 59.21, 60.11, 60.15, 61.10, 65.10, 65.11, 67.7, 68.2, 70.15, 71.5, 71.6, 71.7, 71.9, 74.6
- Pass 2: 5.6, 6.2, 7.4, 13.16, 15.58, 15.61, 15.73, 19.13, 19.14, 20.2, 20.7, 21.4, 21.5, 23.2, 25.9, 28.7, 29.1, 40.5, 41.7, 41.15, 52.4, 57.7, 57.12, 71.4, 71.6, 71.9, 72.2, 74.18
- Pass 3: 5.5, 5.7, 5.8, 5.9, 8.1, 9.1, 13.4, 13.10, 13.29, 15.1, 15.3, 15.30, 15.47, 15.52, 15.79, 15.82, 19.4, 19.11, 22.4, 24.2, 24.5, 27.10, 27.26, 27.28, 27.31, 28.5, 28.8, 28.21, 30.1, 31.7, 31.11, 31.12, 31.36, 32.5, 35.6, 37.4, 37.10, 38.5, 38.6, 40.6, 41.2, 41.3, 41.4, 42.4, 43.7, 43.14, 48.8, 50.9, 52.3, 52.7, 53.2, 56.8, 57.17, 58.2, 58.5, 59.7, 60.2, 60.19, 62.2, 62.7, 62.10, 62.11, 62.13, 62.16, 63.12, 70.7, 70.10, 70.14, 70.17, 73.4, 73.5
- Only the פירוק or a note: 15.21, 15.64, 19.10, 24.14, 27.2, 27.18, 33.4, 34.4, 39.3, 49.1, 60.16, 62.15, 64.11, 64.13, 71.1, 71.3
