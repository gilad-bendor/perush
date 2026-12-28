# Round 15, run 3 – the Zhuangzi, the seven Inner Chapters (report)

Session `Round15/Run3`, branch `translation-round-15-run-3`, 2026-12-27, 23:23 to ≈ 00:55 UTC (range B), one agent at a time, under a weekly warning from the start; no quota stop.

## Done
Plan row ZH8: the new corpus `חכמי-סין-העתיקה/`, project `1-הפרקים-הפנימיים-של-גואנג-דזה/`; **2,467 lines, 13,776 graphs, a first draft. Each line was reviewed by a reader who first read the Chinese blind, then read once more as Hebrew alone.**

| KEY | Chapter | Lines |
|---|---|---|
| ZZ1 | 逍遙遊, the fish and the bird | 263 |
| ZZ2 | 齊物論, "this" and "not this" | 549 |
| ZZ3 | 養生主, the cook | 105 |
| ZZ4 | 人間世, among men; the useless tree | 514 |
| ZZ5 | 德充符, the maimed and their power | 307 |
| ZZ6 | 大宗師, the Way, the dying | 536 |
| ZZ7 | 應帝王, rulers; Hundun | 193 |

- **Base:** Kanripo KR5c0126 (the punctuated TLS text), not the plan's Sibu congkan print, which has no punctuation. It was compared by script with that print (Guo Xiang), the Siku copy, Cheng Xuanying's text and zh.wikisource. **It prints modern emendations silently:** in twenty places all four editions stand against it, and there the transmitted reading is translated.
- **Commentary on disk:** Guo Xiang (3rd c.), Lu Deming (6th–7th c.), Cheng Xuanying (7th c.), Lin Xiyi (13th c.).
- **Modern translation:** Eno 2019, opened only when the whole text was in draft; then every line was held against it (about eleven lines or notes changed). Giles 1889 was read by the reviewers.
- **The plan's 2,970 clauses** counted every bare "he said"; here they join a neighbour.
- **Files:** `corpus.md`, `renderings.md` (binding for the Daodejing and the later Masters), `masters_tools.py`, `parallels-index.md`, the print stub, eight source folders, 314 rows added to `sources/Unihan/`, the shared files.

## Readers
| Reader | Read | `>` lines changed | fidelity / consistency / Hebrew |
|---|---|---|---|
| R1: ZZ1 | 263, blind first | 93 (35 %) | 81 / 2 / 24 |
| R1: ZZ2 | 549, blind first | 106 (19 %) | 86 / 1 / 26 |
| R2: ZZ3 | 105, blind first | 40 (38 %) | 27 / 5 / 9 |
| R2: ZZ4 | 514, blind first | 128 (25 %) | 80 / 12 / 39 |
| R2: ZZ7 | 193, blind first | 51 (26 %) | 37 / 2 / 15 |
| R3: ZZ5 | 307, blind first | 82 (27 %) | 67 / 7 / 15 |
| R3: ZZ6 | 536, blind first | 147 (27 %) | 119 / 2 / 29 |
| Coordinator, after each reviewer | the reviewers' rulings in the other chapters | 30 | – |
| Last reader, the Hebrew alone | 2,467 | 52 | 15 new footnotes, 5 changed, 5 sentences of prose |
| Coordinator, after the last reader | one word (功) | 5 | – |

Some lines were changed in more than one pass. Their files: `review-ZZ<n>.md` and `review-last-reading.md` in the project.
**What they found that mattered:** a direction turned round (ZZ7 10: Shun never got *out of* "what is not man"); "hate" told as "bad" (ZZ4 45); two modern readings in the lines against all the old commentators (ZZ3 39, 81); "on the seventh day", which our Hebrew had from Genesis (ZZ7 193); "the desert has speech" (ZZ2 131); one Hebrew root for two key words, 順 and 應; and everywhere small words added or dropped.

## Verification
- `masters_tools.py verify all --strict`: 0 problems; `selftest`: OK; `check_bible_quotes.py` on the corpus and the shared files: 0.
- `tools/verify_all.sh` (91 checks on this branch, `masters` and `masters-self` new): four fail, the four that the brief names as known (`hymn`, Etana, Maqlû, Erra I). Not re-based.
- The index: 9 rows, none without a verse.
- **Not checked:** the HTML and PDF pages were not looked at, and no layout modules were made. Mair's notes were searched, not read.

## Key findings
With the lines: `חכמי-סין-העתיקה/parallels-index.md`.

**The ancient mind**
- **Nobody stands outside a dispute:** whoever is asked to decide already agrees with one side, with neither, or with both. The chapter argues it and then doubts its own words.
- **What is right for whom?** Loach, monkey and man each have their own right place to sleep; the beauty before whom fish dive and deer run.
- **Uselessness saves a life:** the oak that no carpenter wants explains itself in a dream, with contempt.
- **Men punished by the loss of a foot are the teachers** of a whole chapter; one of them says that it is Confucius whom Heaven has punished.
- **Death is a change of shape, met with curiosity and jokes;** friends sing beside a corpse. Yet the love of one's parents "cannot be undone from the heart", and the chapter on death ends with a poor man who weeps or sings, and asks who brought him to this.
- **Who dreams?** A man who was a butterfly, or a butterfly that is a man; and whoever says "you are dreaming" is dreaming too.

**The Bible** (no contact; motifs only)
- The openings of breath: in Genesis 2:7 they give life; here seven openings, bored out of kindness, kill Hundun.
- The clay that speaks to its maker (Isa 45:9): there a charge, here a dying man's joke about himself.
- Ecclesiastes: a time to come and a time to go; neither too good nor too bad; what the dead know. He states it; here the speaker says that he himself does not know.

## Decisions taken (minor; `renderings.md`)
- 是 / 非 are `"זה"` / `"לא זה"`: the argument of chapter 2 stands on the one word, and `נכון` would lose it. A footnote at its first place tells the reader.
- 德 `מעלה` and 天 `השמים`, the bronzes' words, carry this book too.
- 不材 `לא־יוצלח` and 散 `של כלום` are colloquial on purpose: the tree is scolded.
- 功 is `הישג`, not the Zhouyi's `מפעל`: the last reader heard "he had no factory".
- 順 the root סכם, 應 the root ענה; 機 `הדק` (the crossbow's trigger).
- 名 is written `שֵׁם`, without the article where `השם` would be heard as God.
- Confucius is a figure of the book, and the introduction says so.

## Questions for the user
None.

## Problems and skipped items
- **The coordinator drafted all seven chapters itself**; no separate translator. The blind reviewers are the independent control.
- Pass 2 (consistency) found little in the reviews; what was inconsistent came out mostly when one reader read several chapters.
- **The blind readings had small leaks:** the tool's source shows the seven Hebrew chapter titles, and the brief quotes some misheard Hebrew words.
- `masters_tools.py modern` shows only fragments of Eno and finds no chapters in Mair; the reviewers read `eno.txt` and Giles directly. Not mended.
- Eno omits several passages of ZZ6 (67–84, 98–110, 177–209): there only the old commentators and Giles stand behind the lines.
- **Marked as guesses or noted as doubtful:** ZZ1 19, 53, 175, 179, 188–196 (who tells); ZZ2 40, 76, 211, 260, 273–274, 318, 345 / 354, 443–448; ZZ3 73, 75, 88, 104; ZZ4 12, 97, 130, 169, 202, 423, 503–505; ZZ5 7–8, 29, 56, 65, 112, 225, 303; ZZ6 20–22, 86–97, 109, 171, 239–240, 339–340, 423–425, 439–445, 453–456; ZZ7 10 / 16, 35, 48, 64, 132.
- The sources' fetch: 29 items failed (hosts that are down: CAB, ETCSL's bulk zip, zora and others), 179 differ from our copies. None of them serves this run.

## Lines nobody read after their last change
- **The last reader's 52 lines** were read only by me, in a list of before and after, not again beside the Chinese: ZZ1 52, 66, 69, 99, 101, 119, 128, 130, 144, 157, 166, 180, 187, 193, 245, 252, 258; ZZ2 52, 75, 103, 121, 131, 167, 212, 229, 276, 313, 443, 480; ZZ4 44, 78, 210, 276, 278, 370, 426, 442, 462, 490; ZZ5 54, 56, 62, 66, 85, 131, 239; ZZ6 88, 124, 234; ZZ7 78, 82, 172. The ones that change the sense: ZZ5 56, 62, 239.
- **Changed by me after him:** ZZ1 119, ZZ2 104, ZZ5 206, ZZ7 74 (功 `הישג`), ZZ7 176.
- His 15 new footnotes were read by me and not checked one by one against the commentaries.
- The coordinator's changes after each reviewer were read by the last reader as Hebrew only: ZZ1 87, 137, 138; ZZ3 81, 100, 101; ZZ4 63, 448; ZZ7 53, 115, 127, 128, 138, 179.

## Cross-corpus splits left for the lead
| Word | Here | Elsewhere | Suggested |
|---|---|---|---|
| 功 | `הישג` | the Zhouyi `מפעל` | `הישג` in both, if the Zhouyi's lines bear it |
| 氣 | `נשימה` | the Chuci `אוויר` (weather) | keep: two senses |
| 靈 | by its place (`מחסן הפלא`) | the Chuci: the root פלא | keep: the root is the same |
| 遊 | the root שוט | the Chuci: `לשוטט` was 逍遙's | keep; 逍遙 is `באין דאגה` here |
| 正 | `ישר`, `נכון` | – | never `יושר`, which is 義's |
| 道 | `הדרך`, never `טאו` | the older corpora `דרך` | binding for the Daodejing (ZH9) |

## Rows without a verse
None.
