# Round 15 harmonization, batch C2 – the Zhuangzi (2026-12-28)

Corpora: `חכמי-סין-העתיקה/` (ZZ1–ZZ7); by the split of 功 also `סין-של-תקופת-הברונזה/`; in `שירי-הדרום-של-סין/` only a line in `renderings.md`. **12 `>` lines changed:** 8 of the reader's list, 1 beside it, 3 by the split. One has a new sense (ZZ4 278).

## 1. The reader

**The method, and where it fell short.** For each line the Chinese in its context and the commentaries were printed first; a reading of every line was written to disk (`blind.tsv` in the scratch folder, 70 lines); only then the Hebrew was opened, and `review-last-reading.md` after the verdicts. But:
- The run's report and `renderings.md`, read before, quote some of the Hebrew (the four 功 lines, ZZ2 131, and others). For those the reading was not blind.
- Guo Xiang (with Lu Deming) and Cheng were read at every line; Lin Xiyi at ZZ1, the first lines of ZZ5 and a few others only.
- ZZ4 278 I first let pass, though my own written reading was the right one. I found it when I checked the quotation in the note beside it. So one fault in eight nearly got through a reader who had the reading on disk.

| Chapter | Read | Stand | Changed |
|---|---|---|---|
| ZZ1 | 20 | 18 | 2 (69, 166) |
| ZZ2 | 13 | 12 | 1 (121) |
| ZZ3 | 3 | 3 | 0 |
| ZZ4 | 12 | 11 | 1 (278) |
| ZZ5 | 8 | 5 | 3 (54, 131, 239) |
| ZZ6 | 3 | 3 | 0 |
| ZZ7 | 11 | 10 | 1 (53) |
| **Together** | **70** | **62** | **8** |

(The last reader's 52, the coordinator's 4 after him that are not among them, and the 14 after the reviewers.)

**The three that came first:** ZZ5 56 stands (two noun phrases; "the sign … is" is one possible reading, and Eno's too). ZZ5 62 stands, and has a note now: he uses ears and eyes as others do and does not need them (Guo, Cheng). ZZ5 239 changed.

### Lines that changed
| Line | Before | After | Why |
|---|---|---|---|
| **ZZ4 278** 實喪易以危 | `את הממש האובד קל לסכן.` | `וכשהממש אובד, קל לבוא לידי סכנה.` | **sense.** The lost real is not what is endangered: where it is lost, danger comes easily (Guo, Cheng, Lin; Eno "easily turn to danger"). A note added |
| ZZ1 69 湯之問棘也是已 | `זו הייתה גם שאלתו` | `זו הייתה שאלתו` | "also" is not in the Chinese |
| ZZ1 166 不疵癘 | `ולא יינגעו` | `ולא יהיו נגועים` | heard as "will not be touched" |
| ZZ2 121 未成乎心 | `לפני שמשהו נגמר בלב` | `לפני שמשהו נעשה גמור בלב` | heard as "came to an end"; `גמור` keeps the word of 117, `לבנו הגמור` |
| ZZ5 54 幸能正生 | `ובמזלו` | `ולמזלו` | "luckily"; `במזלו` is also "in his zodiac sign" |
| ZZ5 131 猶若是 | `שהמורה עוד כזה` | `שהמורה עדיין כזה` | 猶 "still"; heard as "one more of that kind" |
| ZZ5 239 至通 | `שהגיע אל ההבנה` | `שהגיע אל ההבנה הגמורה` | 至 "utmost" was lost, and "the understanding" waited for a "that …" |
| ZZ7 53 順物自然 | `הסכם לדברים` | `הַסְכֵּם לדברים` | heard as "an agreement on the things" |
| ZZ4 476 (beside the list) 不受功 | `אינו מקבל תפקיד` | `אינו מקבל מטלה` | 功 is the share of forced labour (Cheng 功程); heard as "is not given a post" |

**The new trap** in `masters_tools.py` (`הסכם`, `במזלו`, `עוד כזה`, `יינגעו`, `נגמר בלב`) fires on the old form of the five lines it is meant for; run over all seven chapters, and once over the two older Chinese corpora: no other line. Three asserts in `selftest`.

## 2. The prose
Read: the general introduction, the seven chapter introductions, all headings, all footnotes, the key findings, `corpus.md`, `project.md`. **No modern notion of "Taoism" was found in the prose** (a search by words, and the reading).

**Footnotes.** The last reader's list has 15 new ones; 14 are there (ZZ1 119, on `מפעל`, went out with the word). With the 5 changed, 19 were held against their commentaries: 15 stand, 4 changed. One older note changed too:

| Place | Before | After | Why |
|---|---|---|---|
| ZZ1 131 (new) | a living man sat in the place of the dead "in the rite of the ancestors" | a boy sat in his place, silent and still (Giles 1889); Cheng reads the word here as "master" | reviewer 1 had taken this fact out as unsourced, and it had come back without a source |
| ZZ2 297 (new) | the "new" autumn hairs are "the thinnest" | the hair becomes soft and thin in autumn, and so stands for the small | Lu Deming says no more |
| ZZ6 181 (new) | the Dipper is the Great Bear | the Northern Dipper (Li Yi, Cheng), of the stars of the Great Bear | a part, not the whole |
| ZZ4 1 (changed) | Yan Hui, his "beloved" pupil | his pupil | no commentary here says "beloved" |
| ZZ2 266 (older) | whether hardness and whiteness are one thing or two | Sima Biao: the hard stone and the white horse | the older wording had no source on disk |

Notes added: ZZ4 278, ZZ5 62, ZZ6 88 (觚: "angle", or "alone"). The other older footnotes were compared with Guo and Cheng quickly, not one by one; I saw nothing else that they contradict.

**Introductions, findings**
| Place | Before | After |
|---|---|---|
| General introduction | a bird "for whom whole skies are too narrow" | "whose wings are like clouds" (ZZ1 10) |
| the same | a speaker "is not always right in the book's eyes, and the book does not say when" | not all that a figure says is the book's opinion |
| the same | "the one the book looks at" | the man whom it sets up as an example |
| ZZ1 | gourd and tree "have no use" | Master Hui finds no use in them (Zhuangzi disputes it) |
| ZZ2 | the arguments "sometimes laugh at themselves" | doubt themselves too (ZZ2 278–280) |
| Finding on chapter 5 | "Punished men are the teachers"; ZZ5 5–150 | the *first* teachers are men whose foot was cut off; the man without toes is ZZ5 118–150 |
| Finding on the cook | "Skill is a way of knowing"; "he is afraid" | he loves the Way, "beyond skill" (ZZ3 25–26: he says so); at every knot he starts, takes care, slows down |
| Eccl 7:16–17, finding and ZZ3 11 | "neither too much good nor too much evil" | that is Ecclesiastes; here: good without coming near fame, evil without coming near punishment. In both, the years given to a man |
| `corpus.md` | one Hebrew word for each key word | "as far as the lines allow" (情 is split) |
| `project.md` | cruxes carry `?` | only `*…*` or a note |

The introductions to ZZ3–ZZ7 and all headings stand.

## 3. Splits
**功: `הישג` in the Zhouyi and the bronzes, `מפעל` kept in the Tianwen.** This follows the lead for one corpus and argues for the other.

| Line | Before | After |
|---|---|---|
| Zhouyi 17.1c 出門交有功 | `יש מפעל הדדי` | `יש הישג הדדי` |
| BG 27 廣成厥功 | `והשלים לרוחב את מפעלו` | `והשלים לרוחב את הישגו` |
| GZ 4 壯武于戎功 | `ולוחם במפעל החמושים` | `ולוחם, בהישגי החמושים` |

- The first and the third were heard as a joint plant and an arms factory. In GZ 4 the comma is needed: without it he fights *against* the achievements.
- **TW 15, 51, 58, 113 stay.** There 功 is a work undertaken: the building of the sky, the taming of the flood. Gun failed and was punished (51–52), and Yu completes his father's 功 (58): `הישגו של אביו` would say that the father had succeeded. `השלים את מפעלו של אביו` is heard rightly. The reason stands in the Chuci's `renderings.md` §8.

**Kept, as proposed:** 氣 `נשימה` / `אוויר`; 靈 the root פלא (in the Zhuangzi ZZ1 60, 5.220; elsewhere a duke's name); 遊 the root שוט; 道 `הדרך`; 德, 天. A script over the seven chapters: every 氣, 遊 and 道 has its root, and `יושר` never stands without 義, so never for 正.

## 4. Verification
| Command | Result |
|---|---|
| `masters_tools.py verify all --strict`, `selftest`, before the first edit | 0 problems; OK |
| `tools/verify_all.sh 'masters\|zhou\|chuci'`, before | all six pass |
| `masters_tools.py build`, `build_parallels_index.py`, `zhou_tools.py build`, before | no byte changed, so the later differences are all mine |
| the same builds after the edits | 2,467 lines, 9 rows; 1,343 and 473 lines |
| `tools/verify_all.sh 'masters\|zhou\|chuci'`, at the end | all six pass, 0 problems |
| `python3 -I tools/check_bible_quotes.py` on the changed `.md` files | 0 problems |
| every annotated file against a copy | 12 `>` lines differ, all listed here |

**Not checked:** the HTML and PDF pages, the print stubs. `sources/Eno-2019--…/eno.txt` is git-ignored and not on this machine; I downloaded the PDF from its recorded address into my scratch folder only, looked up the lines in doubt, and did not hold every note that cites Eno against it (not ZZ4 45 and the note on 迷陽 near the end of ZZ4).

## 5. For the lead
1. **`run-3.md`, "Key findings"** (not mine to edit): "the teachers of a whole chapter" and "neither too good nor too bad" should follow the index.
2. **Guidelines §6.7:** the Masters' row says 功 `הישג` "(the Zhouyi: `מפעל`)": now `הישג` in the Zhouyi and the bronzes, `מפעל` in the Tianwen. New traps: `הסכם` (imperative), `במזלו`, `עוד כזה`, `יינגעו`, `נגמר ב…`.
3. **Nobody independent has read** my 12 lines, the three new notes and the changed prose.
4. **For §5.2, perhaps:** a last reader who adds footnotes can bring back what a reviewer had taken out as unsourced (ZZ1 131): give him the reviewers' lists of what went out.
