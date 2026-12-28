# Round 15 harmonization, batch C – Chinese (2026-12-27/28)

Corpus: `שירי-הדרום-של-סין/`, all five texts. `סין-של-תקופת-הברונזה/` was surveyed and not changed. **5 `>` lines changed:** TW 125, 222, 233, 373, DZ 39.

## 1. The readings from memory

Eight web searches of the forty. The main find is **Wang Guowei, 殷卜辭中所見先公先王考 (1917)**, public domain, in full on two sites; the Tianwen passage was read in both. Nothing in the lines rests on memory any longer.

| Line | The reading | Result |
|---|---|---|
| TW 217, 229 | 該, 恆 are Shang ancestors, sons of 季 | **found**: Wang Guowei; the names stay. Hong Xingzu (12th c.) already asks whether 恆 is a man's name |
| 219, 225, 234 | 有扈, 有狄 are Youyi, the neighbours who killed 該 | **found**: Wang Guowei, with the Shanhaijing (ch. 14) and the Bamboo Annals that he quotes. The Hebrew keeps the names as the line writes them |
| 233 | 昏微 is Wei, son of 該 | **found**: Wang Guowei: he followed "his forefathers". `(אביו)` → `(אבותיו)` |
| 230 | 朴牛 "draught oxen" | **found**: Wang Guowei. The line keeps Wang Yi's `הגדולים`; the reading stands in the note |
| 227 | the killing of 該 | **found**: Wang Guowei, who says "seems" |
| 221–222 | a woman is drawn to the dancer | **found only in an unsigned page** (maigoo.com). `(את ליבה)` left the line; the note names all three readings |
| 223–224 | the body is a woman's | **found at second hand**: Wen Yiduo, quoted in an unsigned page (dugushici.com). The line names nobody |
| 232 | "and did not return" | **found only in the unsigned page's version**; Wen Yiduo, at second hand, reads "returned before dawn". The line follows Wang Yi, as before |
| 235–240 | – | the lines already followed Wang Yi. Wang Guowei thinks that they too are about Wei, and declines to explain them |
| 55 | Yu came out of Gun's belly | **found**: Zhao Bingxiang (2022, open to read, ©) reports it from Gu Jiegang and Tong Shuye (1937) and Wen Yiduo, and rejects it himself. The Shanhaijing (ch. 18) and the Chuxueji (ch. 22) were read. The line stays, with its asterisks |
| 125 | 射𥷚 as weapons | **found at second hand**: Jin Kaicheng, quoted in the unsigned page. He reads "handed over", not our "returned to"; the line now says that, with its asterisks |
| 134, 151, and LS 138 | the "or" in the notes | **found**: Jiang Ji's commentary (1727) |

**Returned to Wang Yi or Zhu Xi: none.** At 222 the woman was taken out of the line.
**The weak ones:** Wen Yiduo's and Jin Kaicheng's books were not seen; the two unsigned pages share most of their notes, so they are one witness, not two. If the lead wants only signed sources in a line, TW 125 is the one line that must go back to Wang Yi ("their deeds all led to evil").

**Shared source files touched**
| File | Change |
|---|---|
| `sources/Tianwen--modern-readings/` | new: README; Wang Guowei's two sections, extracts from zh.wikisource, three Wikipedia pages (to be committed); three HTML pages without an open licence (git-ignored) |
| `sources/Kanripo/KR4a0007--Jiang-Ji/` | new: files 002 (Li Sao) and 004 (Tianwen), CC BY-SA |
| `sources/Kanripo/README.md` | one row |
| `sources/.gitignore` | two lines at the end |
| `sources/fetch-recipes.tsv` | three rows at the end |

Refused, and not worked around: zh.wikisource's search (429) and its page of the essay (404), zhihu.com and eternalinkpoems.com (403).

## 2. The reader

**The method, and where it fell short.** The prose came first. Then, for each line, the Chinese with its glosses, Wang Yi and Hong were printed without the Hebrew, and the Hebrew in its context after that. But:
- the before-and-after words of the 48 lines stand in `review-last-reading.md`, which I had been told to read first; the Hebrew of the lines with a footnote was on the screen with the prose; and I had read TW 141–216 and 241–373 in Hebrew to check the headings;
- I wrote no blind translation to disk. This was a check against the source, not an independent translation.

| Text | Read | Stand | Changed |
|---|---|---|---|
| LS | 26 | 26 | 0 |
| JG | 9 | 9 | 0 |
| TW (30, 55, 295, 332; 264, 339) | 6 | 6 | 0 |
| ZH | 2 | 2 | 0 |
| DZ | 7 | 6 | 1 (39) |
| **Together** | **50** | **49** | **1** |

JG 4.2 is one of the 48.

### Changed lines
| Line | Before | After | Why |
|---|---|---|---|
| DZ 39 | `(הקור) ממלא עד קצה הצפון` | `(הקור) ממלא את קצה הצפון` | 盈北極: "fills the northern limit" (so Zhu Xi); "fills up to" had no object |
| TW 125 | `*כולם חזרו אל החץ ואל הקשת,*` | `*כולם מסרו את החץ ואת הקשת,*` | section 1 |
| TW 222 | `במה משך אליו (את ליבה)?` | `במה משך אליו את הלב?` | the line does not say whose heart; the insertion answered the question |
| TW 233 | `בעקבות (אביו)` | `בעקבות (אבותיו)` | section 1 |
| TW 373 | `שם של נאמן` | `שֵׁם של נאמן` | heard as "there"; found beside the list |

**New trap** in `chu_tools.py`: bare `שם של`, with a line in the selftest; run over all five texts, no other hit.

### Prose
Read: the introductions, all headings, all footnotes, the key findings, the comments of the 23 rows of parallels, `corpus.md`.

| Place | Before | After |
|---|---|---|
| TW, introduction | modern readings "from memory" | the names follow Wang Guowei (1917); this too is a conjecture |
| TW, heading 113 | "Yu, Qi, Yi and Ao" | "Yu, Qi, Yi the archer, and Gun again": Ao comes only at 169 |
| TW, heading 153 | "Wonders" | "Wonders, and after them Ao and Shaokang" (169–176) |
| TW, heading 269 | "The kings of Zhou, and after them" | "The kings of Zhou, and rulers before and after them": the last king of Shang, Tang and others stand there |
| TW 111, footnote | the ten suns told as a fact | "by a story that the commentators bring" |
| TW 217, footnote | "a modern reading" | Wang Guowei by name, and the brother who recovered the oxen |
| TW 249, footnote | none; heard as a real spring | new: "the Double Spring" is a place, where Tang was imprisoned (Wang Yi) |
| LS 12, footnote; JG, introduction; `corpus.md` | plants that "cannot be identified" | that **we** cannot identify |
| LS 218, footnote | the poet courts "goddesses and princesses" | the speaker; one goddess, and girls of ruling houses |
| TW 45, parallel | the Chinese flood "is not a punishment" | no line here calls it one |
| TW 62, parallel | "a man" fills the springs | someone whom the line does not name (Wang Yi: Yu) |
| ZH 54, parallel | a monster in every place | a danger in every place: in the north there is only ice and snow |
| ZH 62, parallel | "one can still return from there, and that is the whole poem" | the soul is warned not to go down |
| ZH 151, parallel | the feast is "the best thing one can offer a soul" | a part of what draws the soul back |

The introductions of LS and of the two Summons stand, and so do the other headings and footnotes and all the key findings. One footnote (JG 9.17) I changed and then restored: Wang Yi's note at the next line supports it.

## 3. Splits
All as proposed; no line changed.

| Word | Decision | Survey |
|---|---|---|
| 醴 (a river) / 厲 (a man) | keep `לִיי` for both | JG 3.34, 4.9, 4.36 / the bronze W5; they never meet |
| 益 | keep `בּוֹ־יִי` | TW 121, 127; in 127 he stands near 羿 `יִי` (133). W5 has an unrelated `בּוֹ־יִי־פוּ` |
| 魄 | keep `נשמה` | four lines, always beside 魂 `נפש`; not in a line of the Western Zhou corpus |
| 反 | keep by sense | eleven lines: `פנה` as in the Zhouyi (LS 123, 217, JG 7.21, ZH 75, 123, 156), `שב` (LS 108, JG 10.11), `התהפך` (TW 263, 281), a mere "but" (LS 40) |
| 靈, 德 | not touched | the Zhuangzi run decides |

## 4. Verification
| Command | Result |
|---|---|
| `chu_tools.py verify all --strict`, before the first edit | 0 problems |
| the same at the end | 0 problems, exit code 0 |
| `chu_tools.py selftest` | OK, before and after |
| `chu_tools.py build`, `build_parallels_index.py` | built; 23 rows |
| `python3 -I tools/check_bible_quotes.py` on the changed `.md` files outside `sources/` | 0 problems |
| the annotated files against a copy made at the start | 5 `>` lines differ, all listed here |

**Not done or not checked:**
- the notes (**הערות**) were read only at the lines treated here;
- `tools/sources_sync.py snapshot` was not run: it calls git, and it rewrites a shared file;
- the HTML and PDF pages and the print stubs were not looked at;
- the two sites' copies of Wang Guowei were compared by eye, in the Tianwen passage only.

## 5. For the lead
1. **Run `tools/sources_sync.py snapshot`** (three new recipe rows), and add the two new source folders to `sources-registry.md`.
2. **`run-2.md`, "Readings from memory",** is out of date, and so is item 1 of the questions in `review-TW.md` ("rest on modern readings that are recalled"); I left both as records.
3. **Guidelines §5.2, a line for the finalization block:** look for the source of a recalled reading before the line is drafted; finding it corrects it. The three lines whose wording changed here (TW 125, 222, 233) had each said more than the source, or something else.
4. **TW 125** rests on an unsigned page's report of a book (section 1): the lead may prefer Wang Yi.
5. **My own changes** (the five lines, the footnotes of TW 111, 217, 249 and LS 218) have been read by nobody else.
