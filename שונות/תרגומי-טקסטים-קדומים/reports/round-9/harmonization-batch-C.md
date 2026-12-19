# Round 9 harmonization – batch C: Vedic (2026-12-19; by the lead's delegation)

Items: `finalization-plan.md` §2, "Batch C – Vedic" (from `run-1.md` – Rigveda Books 7 / 2 against Book 3 – and `run-3.md`
– the Upaniṣads and AB 7–8). Principle as in `harmonization--2026-11-13.md` and the Round 8 batch C: one Hebrew per source
word; inside the Vedic corpus the lemma's corpus majority wins (Book 7 / the Rigveda is the earliest and the majority),
unless a recorded rule, a quoted verse or a collision decides; a different lemma or a real sense keeps its own Hebrew.
The corpus writes the lemma plain in the פירוק bullet, so the survey was by segment (a scratch script,
`batch-C/vs.py`, over every `annotated*.md` of `הוודה-והאווסטה/`: `` `form` – lemma "gloss" … ("Hebrew") ``), both
ways; `tools/harmonize_survey.py src / parse / heb` for the Upaniṣads (whose bullets often give no lemma) and for
collisions. No Vedic–Avestan cognate pair was touched: `האווסטה/` not edited.

## A. Changes

| # | Source word | Hebrew (binding) | Survey before | Lines changed | Reason |
|---|---|---|---|---|---|
| 1 | Skt √*yā* 2 "implore" (*ī́mahe*, *iyāná*, *īyate*) | `הִתְחַנֵּן` | Book 7 `התחנן` 9 (7.7.7a, 8.7a, 16.4d, 17.7b, 38.6b, 52.3b, 54.1c, 58.5d, 81.4c), `ביקש` 6; Book 2 `התחנן` 5 / 5; Book 3 `התחנן` 11 / 11. `ביקש` is √*iṣ* 2's ("three verbs of asking", §11.20) | `7-…/annotated-RV7.25` 5b `מתחננים לאִינְדְּרָה על עוז שהאֵלִים ממריצים;`; RV7.29 1d `… כשמתחננים לך.`; RV7.32 5a `ישמע (הוא); אל בעל־האוזן־השומעת מתחננים (על) טובות;`; RV7.91 2c `… השבח הטוב, המתחנן אליכם,`; RV7.94 9b `אשר עליו, של סוסים, אנו מתחננים לכם –`; RV7.95 4c `שמתחננים אליה נעוצי־הברכיים, ראויי־הקידה,` (+ פירוק, notes) – 6 lines | the majority of every book and run 1's proposal; the binding row of Book 7 (`project.md` part 5) already said `התחנן`. The passive / passive-sense middle (7.32.5a, 7.95.4c) is made active: `התחנן` has no passive. 7.39.2b `ממהרים (?)` (lemmatized √*yā* 2, "hasten") kept by sense |
| 2 | Skt √*jñā* "know, recognize" | `הִכִּיר` | the Rigveda `הכיר` ≈ 18 (Book 3 14, 7.44.4b, 7.54.1a …); `ידע` 2 (2.3.10c, 2.10.6a). `ידע` is √*vid*'s | RV2.3 10c `… ינהיג, המכיר (את הדרך),`; RV2.10 6a `יכיר נא את חלקו, המתעזז, לפי המבחר;` – 2 lines | the majority; the collision with √*vid*. (7.76.5b `מסכימים`, *sám* √*jñā*, kept by sense) |
| 3 | Skt *iḷás / iḷā́yās padé* (*padá*) | `בְּעִקְּבוֹת הָרְוָיָה` | Book 3 `בעקבות הרוויה` 2 (3.23.4b, 3.29.4a; renderings §5.7 row); Book 2 `במדרך הרוויה` 1 | RV2.10 1b `בעקבות הרוויה, כאשר הוצת בידי מָנוּ,` (+ פירוק, note) – 1 line | a fixed formula with a recorded rendering (§5.7: the cow-goddess's track). *padá* itself stays split by sense – section B |
| 4 | Skt √*vr̥* 1 "hold back" | `חָסַם` | `חסם` 4 (2.24.5b, 3.32.9d, 16b, 3.34.3a; *vr̥trá* `החוסם`); `עצר` 1 (7.32.16d) | RV7.32 16d `אין חוסמים אותך בפרות.` – 1 line | the majority; Vr̥tra's name is "the obstructor" |
| 5 | Skt *agrū́* "unmarried girl" | `רַוָּקָה` | Book 3 `הרווקות` (3.29.13c); Book 7 `כצעירות` (7.2.5d). `צעירה` is *yuvatí*'s (Round 8 batch C, #3) | RV7.2 5d `כרווקות בכנסים – קישטו (אותן).` – 1 line | the collision with *yuvatí*; Grassmann "unvermählt" |
| 6 | Skt √*vañc* "move crookedly" | `הִתְפַּתֵּל` | Book 3 `התפתל` 3 (3.6.1a, 2d, 3.39.1a); Book 7 `סטו` 1 (7.21.3c) | RV7.21 3c `מפניך התפתלו, כרוכבי־מרכבה, הזרמים;` – 1 line | the majority (Grassmann "sich krümmen"); the rivers wind away like chariots. SVU 4.3b `מתנודד` (an old man tottering on a staff) kept by sense |
| 7 | Skt *vástra* "garment, cover" | `בֶּגֶד` | `בגדים` 1 (3.39.2c), `בשמיכות` 1 (2.14.3d, horse-cloths in a simile) | RV2.14 3d `… כמו את (הסוסות) המהירות בבגדים!` – 1 line | one Hebrew per word; `בגד` is any cover (the note says horse-cloths) |
| 8 | Skt √*yā* 1 "go" | toward `בָּא`, away / along `הָלַךְ`, travel by chariot or steeds `נָסַע` | Book 7: `בא` the precedent (≈ 60, also with a chariot: 7.91.5b `במרכבה אחת בואו הנה`), `הלך` 7.9.5a, 74.6a, 83.1b, 95.1c, 98.1d, `נסע` 7.75.6c, 78.2c (§11.20); Book 3 by direction; Book 2 `נסע` 5 + `אסע` 2.27.16c | RV2.39 3d `הנה בואו – כשני רוכבי־מרכבה – יכולים!`; RV2.41 7b `עשיר־בסוסים – בואו, אַשְׁוִינִים –` – 2 lines | the rule by direction (Book 3's record, Book 7's practice). Book 2's other `נסע` lines (2.1.6c, 2.27.12c, 2.27.16c, 2.38.3a) are travel by chariot / steeds along a way, as Book 7's two: kept, and the rule now names `נסע` (renderings §11.45) |
| 9 | the 3rd-person imperative (Hebrew jussive) | **without `נא`**; niqqud where the bare form reads as a past | without `נא` ≈ 300 (Book 7 186, Book 3 61, RV 10 38, Book 2 12, AB 52, TU 8 …); with `נא` 48 (Book 2 26, Book 7 19 incl. the Āprī 7.2 = 3.4 copies, AB8 1) | 48 lines: RV 7.1.10b, 14a, 18c; 7.2.6d, 8d, 11d; 3.4.8d, 11d (the copies, kept identical); 7.3.10c; 7.4.2a, 8d, 10c; 7.20.10c; 7.21.9c, 10c; 7.22.9c; 7.23.6c; 7.25.3b; 7.28.1b; 7.97.3c, 4a; 2.2.5a; 2.3.1d, 2d, 5a, 5c, 8d, 9c, 9d, 10c; 2.4.2c; 2.5.7b; 2.11.15a; 2.20.3b; 2.23.6d; 2.28.1b; 2.33.1a; 2.34.12b, 15d; 2.37.3a, 4d; 2.40.4d, 6a, 6b, 6c; 2.41.20c, 21b; AB 8.19.1a (`יִצְקוּ` ×6 in the line). Niqqud: `יֵשֵׁב` (7.97.4a), `יֵשְׁבוּ` (7.2.8d, 3.4.8d, 2.41.21b), `יִצְקוּ` (AB 8.19.1a) | the plan's item; one corpus rule by the majority, applied mechanically (a script over the פירוק segments marked ציווי … 3, removing `נא` from the segment and the `>` line). The one reason for `נא` (R2's AB 8.19.1a: bare `יצקו` read as a past) is met by niqqud, as the corpus already does (`בּוֹאוּ`, `הַכֵּר`). The rule covers the imperative only: `נא` stays with the optative / precative / 1st person (7.88.4c, 2.10.6a, 7.94.9c) and MBh 3.185.25c `שמע נא` (a 2nd-person Hebrew for *śrūyatām*) |
| 10 | Skt *araṇí* "fire-drill stick" | `עֵץ־הַשִּׁפְשׁוּף` (dual `עצי־השפשוף`) | RV `עצי־השפשוף` 2 (7.1.1a, 3.29.2a; §5.7); KU2 4.8a `מקלות האש` (the Kaṭha quotes RV 3.29.2); SVU 1.14a `מקל־האש`, 1.15a `מקלות־האש`; AB 7.7.4b `עצי־ההצתה` – which is KSU1's *samidh* "fuel sticks" | KU2 4.8a `יודע־הנולדים, המונח בשני עצי־השפשוף, …`; SVU 1.14a `… לעץ־השפשוף (התחתון), ואת צליל־האוֹם – לעץ־השפשוף העליון,`; SVU 1.15a `… וכאש בעצי־השפשוף –`; AB7.1-12 7.4b `יעלה (אותן) יחד על עצי־השפשוף, …` (+ פירוק, notes) – 4 lines; the KU2 intro, RV 3.29's title and section heading, RV 3.23's intro (`מקלות האש` → `עצי השפשוף`), RV 3.29.2a's note | one Hebrew per word; a quoted verse keeps its source's Hebrew; the AB collision with *samidh*. SVU 1.14b's "rubbing of meditation" (`שפשוף־ההגות`) now matches |
| 11 | Skt *avyaya* "undiminishing" | `שֶׁאֵינוֹ פּוֹחֵת` | `שאינו פוחת` 5 (KSU1 1.7.1a, MUU 1.1.9a, 1.2.17a, 3.2.14a, SVU 3.12b); KU1 3.15a `אינו כלה`. `בלתי־כלה` is *akṣara*'s (≈ 20 lines, MUU, PRU, SVU) | KU1 3.15a `… אין בו צורה, אינו פוחת, וכך גם …` (+ פירוק; printed also in project 4) – 1 line | the majority, and the collision with *akṣara* |
| 12 | Skt *śastra* "recitation (of the soma rite)" | `דִּקְלוּם` | AB8 `דקלומים` 3 (1.1a, 4.3a, 4.6a, beside *stotra* `זמרים`); TU1 1.8.5a, KSU2 2.6.11a `דברי השבח` | TU1 1.8.5a `ב"אוֹם שוֹם" מדקלמים את הדקלומים;`; KSU2 2.6.11a `… הזוהרת ביותר בין הדקלומים –` – 2 lines | the majority; one technical sense in all three texts; TU's line is itself a figura (*śastrāṇi śaṃsanti*) |
| 13 | Skt *dhī* "(inspired) thought" in the Saṃhitā verses of SVU 2 | `הֲגוּת` (pl. `הגויות`) | the Rigveda `הגות` ≈ 25 (Books 7, 3, 2); SVU 2.1a, 2.3a, 2.4a `מחשבה` / `המחשבות` – beside *manas* `מחשבה` in the same line | SVU 2.1a `רותם תחילה את המחשבה ומותח את ההגויות, סַוִיטָר –`; 2.3a `… בהגות (אֶל) השמים,`; 2.4a `רותמים את המחשבה וגם רותמים את ההגויות הנלהבים …` (+ פירוק, note) – 3 lines | SVU 2.1–2.5 are White Yajurveda 11.1–5, 2.4 = RV 5.81.1 (the note says so): the RV's word; and two source words in one line need two Hebrews. KSU's *dhī* in the *prajñā* lists kept – section B |

**Total: 72 `>` lines** (2.3.10c in items 2 and 9), their פירוק segments and notes; the intros of KU2, RV 3.23, RV 3.29
(title and heading); one AB8 note (19.1a). Rebuilt with `vedic_tools.py build` (all keys; 51 generated files changed,
among them project 4's `translation.rtl.md`, which prints the Kaṭha); `build_parallels_index.py` (2 rows changed: RV 2.23.6d,
KU1 3.15a). Renderings: §11.45 "2026-12-19 harmonization (after Round 9)" (the rules, the `נא` rule, every changed line).

## B. Kept / recorded, with reasons

| Source words | Hebrew | Reason |
|---|---|---|
| *jániman* | `דורות` (≈ 10, the binding §11.17) / `לידה` (3.1.4d, 3.1.20a, AIU 2.5.1a) | by sense and number: the plural "races, generations" `דורות`, the singular "birth" of one god (3.1.4d "at his birth") `לידה`; Grassmann gives both |
| *yogyā́* | `רתמה` (3.6.6a) / `מפעל` (7.70.4b) | homograph-like split by sense (harness / undertaking), recorded in Book 3 |
| *sápti* / *átya* | *sápti* `סוס־מרוץ` (7.43.2a, 2.31.7d, 3.35.2a), `רתום` (3.22.1c) / *átya* `סוס־מרוץ` (≈ 16) | two words for the courser on one Hebrew, as *ucátha* / *ukthá* (kept 2026-11-15); 3.22.1c has both (*átyaṃ ná sáptim*), so *sápti* takes `רתום` there. A new word for *sápti* would hit *yogyā́* `רתמה`. Lead may rule |
| *pakvá* | `אפוי` (3.30.14b, 2.40.2c: the cooked milk in the cow) / `בשל` (3.45.4c: ripe fruit) | by sense |
| *padá* | `עקבות` (track, footprint: 3.5, 3.7, 3.55, RV 10.18) / `מדרך` (place, station: 7.41.6b, 7.87.4c, 2.23.16a, 2.35.14a, the Kaṭha 2.15a, 3.7b) | by sense (§5.7 for the formula *iḷás padé*, changed above) |
| *védas* | `ידע` / `רכוש` | homonyms (*védas* 1 "knowledge", 2 "property") |
| ví √*muc* / √*muc* | `התיר` / `שחרר` | by sense (unyoke / release), Book 3's record; the noun *vimócana* `התרה` |
| *ásta* / *sadhástha* | both `משכן` (*ásta* 5 RV lines; RV 10.14.8c, 10.34.10d `בית`, KU2 4.9a *astam* "setting") | every free word is another lemma's (`בית` *gr̥há*, `דירה`, *dám*, *gáya*); "home" and "seat" are one domain. Kept as recorded by run 1; a rule for the lead |
| *sunīthá* / *supráṇīti* | both `טוב־ההנהגה` | two compounds of *√nī* in one sense ("good guidance"), as *ucátha* / *ukthá* |
| *subhága* / *śuná* | `טוב־המזל` / `מזל` | the RV 10.10.10d precedent for *subhága*; *śuná* "good fortune" is the noun of the same sense – a shared Hebrew stem, not one word for two |
| *śloka* | `בית` (Upaniṣads: a verse) / `שמע` (RV: call, fame) | by period and sense |
| *svārājya* | `מלכות־עצמית` (AB ×16) / `שלטון־עצמי` (TU1 1.6.4a, KSU4 4.20.14–15; RV 2.8.5a *svarā́jya*) | recorded by review R3 (`review--consistency.md`): AB's series of kinds of rule all rest on `מלכות־X`; the Upaniṣads follow the RV. **For the lead:** KSU4's triad *śraiṣṭhya svārājya ādhipatya* is AB 7.18 / 8's formula (its note says so) and could take AB's `מלכות־עצמית` |
| *śarīra* | `גוף` (most) / `גוויה` (ISA 17a "ending in ashes", AIU 2.6.1a the body breaking at death, KU2 5.7a re-embodiment) / AB 7.2 `שרידי־הגוף` (the dead man's remains) | by sense: the mortal or dead body |
| *varcas* | `זוהר` (RV, *brahmavarcasa* `זוהר־הנסח` everywhere) / `הדר` (AB8 6.10a, 7.5a, 7.7a, 7.9a) | AB 8.7's formula sets *agnes tejasā* `בזוהר` beside *sūryasya varcasā* – both cannot be `זוהר`; but `הדר` is the RV's *dyumná*. **For the lead:** *tejas* (KSU `הזוהרת`) and *varcas* share `זוהר` outside AB |
| *payas* | `חלב` (AB ritual: the milk drunk) / `לשד` (RV: the swelling sap of cows, plants, waters) | by sense and genre |
| *indriya* | `עוצמה` (AB: Indra's power) / `חוש` (KU: a sense faculty) | by sense and period |
| *āditya* | `שמש` (Upaniṣads, the sun = *sūrya*) / RV the Ādityas, a name | the Upaniṣadic sun-word; two synonyms on one Hebrew, as *ucátha* / *ukthá* |
| *samṛdh* | `הצליח` (AB *samṛddha* `מוצלח` ×9) / `קיים` | by sense (succeed / fulfil a wish), as recorded by run 3 |
| *dhī* / *manas* / *citta* | *manas* `מחשבה`; *dhī* `הגות` in SVU's Saṃhitā verses (changed, #13), `מחשבה` in KSU's *prajñā* lists (KSU1 1.7.24a, 2.15.25–26a, 3.5.20a, 3.7.28a); *citta* `דעת` / `מחשבת` / `תודעה` (KSU, MUU, PRU, one each) | KSU's lists name the faculties, where *manas* does not stand beside it; *citta* has three single lines in three texts – left to the lead (a rule for new work: *citta* `תודעה`?) |
| *vaiśvānara* (MAU) | transcribed / *taijasa*, *prājña* translated | the name rule (Agni Vaiśvānara is a name in the RV); recorded by run 3 |

## Verification
- `vedic_tools.py convert`: the bare command stops at the TITUS units (ŚB 1.8.1: `sources/TITUS/sbm008.htm` missing; TITUS
  unreachable) – run instead with every non-TITUS key. **It emptied the seven committed DCS TSVs** (`sources/DCS/dcs_*.tsv`:
  the raw `conllu/` is git-ignored and absent, so `convert_dcs` wrote header-only files; verify then reported 207
  problems). Restored byte-identical from the HEAD commit (`gh api …/contents/…?ref=ac6125f4`; git blob SHA checked: same),
  and `convert_dcs` now keeps the committed TSV when no CoNLL-U is present (a 3-line guard in `vedic_tools.py`, checked
  with `convert KENA`). The regenerated GRETIL / VedaWeb TSVs are identical to the committed blobs.
  `avesta_tools.py convert` stops at `sources/TITUS/avest028.htm` (TITUS): not run further; `האווסטה/` not touched.
- `vedic_tools.py verify --strict` (whole corpus): before **0 problems** (after the DCS restore); after **0 problems**;
  the 8 repeated-line differences identical before and after (the ŚB 1.8.1 and AB7 TITUS bases read from their annotated
  files – check 2 trivially true there, as the tool says).
- `vedic_tools.py selftest`: 26 lines, 0 failures.
- `vedic_tools.py build` (all keys) and `build_parallels_index.py`: done; 51 generated `translation*.rtl.md` changed, all
  from the edits (project 4 prints KU1 3.15a); `parallels-index.md` 2 rows, `9-…/project.md` and `8-…/project.md` index rows.
- `python3 -I tools/check_bible_quotes.py` on every changed `.md` (64 hand-edited / regenerated source files + the generated
  ones, 332 files) and on `renderings.md`: **0 problems**. No Bible verse was added or quoted.
- Old strings: none left outside the historical records (Book 3 / Book 7 `project.md` hand-off lists, `review--*.md` tables,
  `reports/`).

## For the lead
- **A tool bug, fixed in the corpus tool:** a bare `vedic_tools.py convert` on a fresh VM overwrote the committed
  `sources/DCS/dcs_*.tsv` with empty files (no `conllu/`). Restored, and guarded (`convert_dcs` keeps the TSV when no
  CoNLL-U chapter is found). Worth a line in the round-start note: the brief's "run convert" step would have broken the
  Upaniṣad / AB verification for every agent.
- **Shared files** (yours): §6.7 / §5.2 may record the `נא` rule for 3rd-person imperatives (renderings §11.45) and the
  √*yā* direction rule with `נסע` for chariot travel.
- **Open, not changed** (section B): *svārājya* in KSU4's AB triad; *tejas* / *varcas* both `זוהר` outside AB, and AB's
  `הדר` = *dyumná*'s; *ásta* / *sadhástha* `משכן`; *sápti* / *átya*; *citta* (three Hebrews in three lines); *śarīra* /
  *deha* both `גוף` (SVU 1.14a *svadeha* `הגוף שלך`).
- The AB8 review table (`11-…/review--AB8.md`, 19.1a) still records R2's `יצקו נא`: a historical record, not edited.
- Nothing outside `הוודה-והאווסטה/` was edited (besides this report); no git command was run.
