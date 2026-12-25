# Project 23: Letters to the dead (`מכתבים אל המתים`)

## Scope (Round 11 run 3, 2026-12-23)
Two Ramesside letters to dead wives (KEY LD, 81 lines, 1,013 words): 1 = pLeiden I 371, a widower and army officer to "the excellent spirit" Ankhiry
(37 lines, almost whole); 2 = oLouvre 698, the necropolis scribe Butehamun – the son of the Late Ramesside Letters (project 19) – to the coffin of his wife
Akhtay (44 lines; 23 of them with a gap). Late Egyptian, 19th dynasty and c. 1075 BCE.

**Taken (the survey's option), and why:** the first is whole and one of the most open private voices of antiquity; the second is damaged, but every line
keeps readable words, its refrain and its end are clear, and it completes the archive of project 19. It is translated with its gaps, never filled.

## Base text
AED-TEI (TLA 2018, CC BY-SA 4.0): `../../sources/AED-TEI/Letters-to-the-Dead/`. In letter 1 the TLA has no line 16 (its line 15 runs into 17).

## What to look for (check the transliteration)
- The dead as a party to a lawsuit before the gods of the West; an illness taken for the dead wife's anger; what a decent husband thinks he owes; the coffin as messenger.
- Bible (motifs, and the Bible's refusal of the practice): Deut 26:14, 1 Sam 28, Isa 8:19, Ps 88:11–13, Qoh 9:5–6.

## LD 1.1–2.v22 (Round 11 run 3, translator 5)

### Table (a): the frames, fixed before the first line (copied byte for byte)
| Egyptian | Hebrew | Lines |
|---|---|---|
| jri̯=j jḫ r=t (the refrain) | `מה עשיתי נגדך` | 1.1, 1.2, 1.4, 1.5, 1.8 |
| bw jri̯=j btꜣ.w r=t | `לא עשיתי פשע נגדך` | 1.3 |
| bw-pw=j X "I did not X" | `לא X־תי`, always the plain past | 1.9, 1.12, 1.17, 1.18, 1.20, 1.24, 1.38 |
| wpi̯ tw ḥnꜥ=j; jw=j r wpi̯.t ḥnꜥ=t | `ישפטו אותך עמי`; `אני אישפט עמך` | 1.7, 1.38; 1.13–14 |
| ḫr ptr | `הרי ראי` | 1.13, 1.14, 1.26, 1.35, 1.37 (twice), 1.38 |
| m sḫr n X | `כמנהג X` (TB 3,10) | 1.19, 1.20, 1.31 |
| ẖr-s.t-rʾ=t | `כחפץ־פיך` | 1.12, 1.37 |
| jw=j m ꜥḏd | `כשהייתי עלם` | 1.8, 1.10 |
| wy bw rwḏ Jḫ-tꜣj (the refrain) | `אוי, לא איתנה אִיחְתַּאי` | 2.4 (without the name), 2.9, 2.15, 2.17, 2.19, 2.v5–6 |

### Table (b): names
| Egyptian (TLA id) | Hebrew | Note |
|---|---|---|
| Ꜥnḫ-jr.j (711192) | `עַנְחִירִי` | the dead wife of letter 1; the widower does not give his own name |
| Jḫ-tꜣj (712410) | `אִיחְתַּאי` | the dead wife of letter 2: **the form of LR1 3.v2**, not §16.2's draft `אָחְתָּאִי` (one name, one Hebrew) |
| Bw-th-Jmn (600191) | `בּוּתֶהָאָמוֹן` | as in LR; `הסופר בותהאמון של הקבר` |
| Mn-nfr; Pꜣ-Rꜥ; Wsjr | `מֹף`; `פָּרַא`; `אוֹסִירִיס` | |

### Scope
Both letters, 81 of 81 base labels: letter 1 (1.1–1.38, 37 lines; the TLA has no line 16: 1.15 runs into 1.17) and letter 2 (2.1–2.22, 2.v1–2.v22, 44 lines, 23 with a gap).

### Sources consulted
AED-TEI (TLA 2018), `data`, and `tr` only after drafting; the Late Ramesside Letters (project 19) for the names and formulas of letter 2; the corpus through `lexmap` and `grep`.

### Decisions
1. **The refrain of letter 1** `מה עשיתי נגדך` stands literally in every copy; the protestations are plain pasts (`לא עזבתי`, `לא נתתי`, `לא הסתרתי`). In 1.5 the first copy has lost its verb (`…? מה נגדך?`): kept as written.
2. **wpi̯ "part, judge" = the root `שפט`** (TB 7,1; 19,5): `ישפטו אותך עמי`, `אני אישפט עמך`; sḫn (142520) `התדיין`. The biblical noun is not used.
3. **ẖr-s.t-rʾ=t** `כחפץ־פיך`; **m sḫr n X** `כמנהג X` (TB); sḫr elsewhere by sense: `מצב` (1.2), `עניין` (1.30, 2.v20, 2.v22).
4. **1.7, 1.11, 1.15 …**: the pronouns the scribe left out (`⟨=j⟩`, `⟨=t⟩`) are the TLA's; read whole, unmarked (renderings §2.1).
5. **1.21 `n.tj tw`**: "where *you* are" (reviewer 4; the draft had "where *I* am"): the writing of 1.2.
6. **1.28, 1.32**: the TLA's "(sent)", "(came)" are guesses: `[…]`. **1.30** *pꜣ sḫr* "this matter": his euphemism for her death; the TLA adds "evil".
7. **2: the coffin** is feminine in Egyptian, masculine in Hebrew (`ארון`, LR3 51.3): it is addressed in the masculine; note.
8. **The refrain of letter 2** `אוי, לא איתנה אִיחְתַּאי` (rwḏ is `איתן` in the corpus), brackets by the word in 2.15, 2.17, 2.v6; 2.v9 `אוי, אִיחְתַּאי` is not a copy (no *bw rwḏ*).
9. **Words written but not understood** `…?` (1.5 *j*, 1.23 *ḫn*, 2.v8 *sḥq.n*, 2.v11 *tḥt*); a lost noun after a written article or possessive is `ה־[…]` (reviewer 4: project 19's practice).
10. **2.v13** *nswt.yw* "the kings" (the TLA's German has "Götter").
11. **2.v10** ḫꜣm "bend": `לא כופפה את אחיה`, against the TLA's "never parted from".

### Open decisions for the user
- 1.5: `מגיד עלייך` (against you) or "about you"; 1.22 `לצאת החוצה כמנהגי` or "get out of my affairs".
- 2.10–2.18, 2.v1–2.v8: fragments, translated word by word with no connected sense claimed.

### Progress log
- 2026-12-23: the frames fixed first (table a), then letters 1 and 2 drafted in four sections, `fill` + `verify LD` after each; every word parsed (checked by script).
  Pass (a): brackets and gaps against the base, word by word (2.9 `[…]ו`, 2.14, 2.v3, 2.v17). Pass (b): frames byte for byte, two-way `lexmap`. Pass (c): read aloud.
  `verify LD --strict`: 81/81, 1 problem, a gate false positive (below). `check_bible_quotes`: 0.

### The text on its own terms
- **The dead are a party at law.** One court, "the Ennead that is in the West", has power over the living and the dead (1.6); the letter itself is the document to be laid before it (1.7).
- **An illness or a run of bad luck has an author**: "you laid a hand on me" (1.3). He never says what he suffers.
- **"I did not"** (1.9–1.24, 1.38): the pattern of BD 125's declaration, said by a living man to his wife.
- **What a decent husband owes**: not to leave her when he rises in rank (1.9–1.11), to show her off to his officers (1.15), oil, bread and clothes (1.23–1.24; PH 10,9), a doctor (1.28), linen and tears (1.33–1.35), and three years alone, which no one could demand (1.36).
- **He does not write "you died"**: "this matter happened to you" (1.30).
- **The coffin as messenger** (2.1–2.4): it lies nearer to her than any living man.
- **Butehamun greets her with the letters' own `איך את?`** (2.3 = LR1 1.5), and signs with title and office (2.v12).
- **Consolation is a procession**: sun, kings, mankind "in one body", "there is none who will stay standing" (2.v13–2.v15).
- **The dead wife as advocate** before "the lords of eternity" (2.v16–2.v19). The letter ends with "if I am heard" (2.v22).

### Key parallels
- 1.1 ↔ Mic 6:3 [equivalent]: "what have I done to you?" opens a lawsuit between partners.
- 1.7 ↔ Jer 2:35 [equivalent / divergence]: "to be judged with" a wife. 1.6 ↔ Job 23:4; 1.3 ↔ Job 9:33 (no arbiter there; here there is one). 1.9, 1.20 ↔ Job 31:9.
- 1.26 ↔ Qoh 9:5 [divergence]; 1.27 ↔ Isa 8:19 [divergence]; 1.35 ↔ Deut 26:14 [divergence]; 2.7 ↔ Ps 88:11, 2.v16 ↔ Ps 88:13 [divergence]; 2.v19 ↔ 1 Sam 28:15 [divergence]: the Bible's refusal of the practice, each at the one line it answers.
- 1.33 ↔ Gen 23:2 [equivalent]: the husband comes, weeps, buries. 1.37 ↔ Deut 1:39 [equivalent]: "knowing good from bad".

### Lines shared with other texts
2.3 ↔ LR1 1.5 (*ḫr-ꜥ*); 2.v12 the title and name of LR; 2.v19 `חלקת־האל` (§12.4.4). Inside the letters: the frames of table (a).

### Proposals for the shared renderings
- Frames: table (a). sḫn (142520) `התדיין`; wpi̯ (45640) with *ḥnꜥ* `נשפט עם`; btꜣ (58130) `פשע` (corpus); ṯḥr (176730) `עלבון`; ṯꜣy (174280) `נזף ב־`; smj (134820) `הגיד על`; ẖr-s.t-rʾ (852482) `כחפץ־פי־`.
- znn (137560) `לוחם־רכב` (since 2026-12-25); (j)m.j-rʾ-zwn.w (852481) `הממונה על הרופאים`; tꜣ-n.t-ḥtr `חיל־הרכב` (TB 11,10; since 2026-12-25); ꜥḥ.wtj (40490) `חוכר` (AM, KH; PI 9 has `עובדי־השדה`: for the finalization); wt (50980) `חבש` (LR2); šmꜥ (154720) `דק`; jwꜥ.y (22320) `שכונה` (IP; KH `רובע`).
- wy (44110) `אוי`; ꜥfd.t (37490) `ארון`; nb.w-nḥḥ (852707) `אדוני־הנצח`; ḥn (854531) `מיהר`; ḫꜣm (114010) `כופף`; mꜣwḏ (67040) `מוט־משא`; s.t-wꜣḥ (853030) `מקום־הנחה`; ꜥrq (39650) `נשבע`; shꜣ (858549) `תעה`; sḏd (150940 / 150950) `סיפר` / `סיפור`.
- **Could collide:** the name `אִיחְתַּאי` replaces §16.2's `אָחְתָּאִי`; `חוכר` beside HK's `חכר` / `חכירה` (qdb): the same Hebrew root for two Egyptian ones, in different texts; sgnn (147240) `שמן` (TB 10,10 `משחה`) beside HK's mrḥ.t `שמן`.
- **Gate false positive (1):** 1.1: the formula "ꜣḫ X r Y" (better … than) fires on the title *ꜣḫ-jqr* followed by *r* "against".

### Lessons for the guidelines
- Fix a lawsuit's frames (question, denial, verdict) before the first line, as one would a hymn's refrain: the plea's force is in the repetition.
- In a broken text parse the bare article or possessive before a gap, but print only `[…]`: a dangling Hebrew prefix suggests a reading that nobody has.

## Independent review (Round 11 run 3, reviewer 4): LD
**35 of 81 `>` lines changed** (letter 1: 16; letter 2: 19), against `data` and `tr`, every line and every bracket.

| Kind | Lines | Old → new, reason |
|---|---|---|
| Reading, person (8) | 1.5 | `זה אשר עשיתי` → `זה אשר נעשה`: no *=j* on j:jri̯ |
| | 1.12, 1.13 | `לא קיבלתי אותם (אלא) כחפץ־פיך` → `האם לא קיבלתי אותם כחפץ־פיך … ?`: `(אלא)` reversed a sentence that is a question (so the TLA) |
| | 1.21 | `אשר אני בו` → `אשר את בו`: the same *n.tj tw* as 1.2; the scribe always writes "I" *tw=j* |
| | 2.2 | `הַנָּחָה תחתיך` → `הַנָּח תחתיה`: *=st* is the third person, "her", as in 2.3; the coffin lies under her |
| | 2.7 | `תשובה` → `עֲנִי?`: a verb |
| | 2.v17–2.v18 | the closing quotation mark after `קטנים הם`: the plural imperative still speaks to the lords of eternity |
| Tense, number (8) | 1.9, 1.29, 2.v15 | `ואת היית עמי`, `היית אומרת` (a present inside a past), `נהיה אנחנו אחרייך` (Third Future) |
| | 1.38, 2.v1, 2.v7, 2.14, 2.v20 | `אחיותיהם` (nꜣ=w, as `אנשיהם` 1.33), `הם` (st plural), `אותו`, `זאת`, `ענייני` and `עשה` (singular) |
| Brackets, gaps, omitted words (10) | 1.10, 1.21, 1.32 | `עשיתי זאת` (=f is written); `(על)`, `(אל) המקום` |
| | 1.23, 1.28 | `והוא …?`, `ואני […]`: jw=f, jw=j are written |
| | 2.11, 2.v3, 2.v6, 2.14 | a **written** article or possessive before a lost noun is `ה־[…]`, the practice of project 19 (LR2 29, LR3 38–61); a restored one stays `[…]` |
| | 2.13 | `šd` is written: `…?`, not `[…]` |
| | 2.15 | `[ה]מביאה` → `המביאה`: no bracket inside a word |
| | 2.v11 | `כל …?, כל …?` (the Hebrew order) |
| Hebrew aloud (9) | 1.8, 1.10 | `ועשיתי בכל משרה` → `ושימשתי` (jri̯ m jꜣw.t) |
| | 1.11, 1.22, 1.30, 1.36 | `לפרעה`; `(כך ש)איני יודע`; `נהיה לך העניין (הזה)`; `עד עתה` (`הנה` reads "look") |
| | 2.1, 2.v2, 2.v7, 2.v9, 2.v18–19 | no comma after `אוֹסִירִיס`; `חֲבֵרָהּ`, `וּמִשְׂרָתָהּ`, `קָרֵב הַקָּרֵב`, `[הַנָּאָה]` vocalized (company, servant, battle, pleasure); the bare `ב` at the line end moved to `בחלקת־האל` |

A line with two kinds is counted once, under the first.

**Decisions amended:** 3 (1.12 is a question), 5 (1.21 "you"), 9 (a written article is `ה־[…]`). Frames of table (a): unchanged, all copies identical. The refrain: six copies identical but for their brackets.
**The addressee:** feminine in every verb and suffix of letter 1; in letter 2 the coffin is masculine (2.1–2.4) and the woman feminine wherever she is addressed or spoken of: consistent.
**Notes and intro:** one sentence at the head of the file; the statuette softened (no source on disk); "guilt after guilt", "clean hands", "beyond the letter of the law", "the court does not judge by grace" cut as descriptions of the Egyptian; Dhutmose in project 19's form.
**Second opinions** (bullets `סקירה`): 1.5, 1.21, 1.23, 2.2, 2.7, 2.11, 2.13, 2.14, 2.v8, 2.v10 (`כופפה` stands), 2.v11.
**For the lead:** the gate reads `>` lines only; nothing else open. 1.21 and 2.2 are the two readings where another translator may differ.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (LD)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1.1 | n ꜣḫ-jqr Ꜥnḫ-jr,j jri̯ =j jḫ r{r} =t m btꜣ(,w) | אל הָאָח המצוין עַנְחִירִי: מה עשיתי נגדך, (איזה) פשע, | `עַמִּי מֶה עָשִׂיתִי לְךָ וּמָה הֶלְאֵתִיךָ עֲנֵה בִי` (מיכה ו:ג) | equivalent | אותה שאלה בפתח ריב: הנפגע תובע מן השותף שיאמר מה פשעו. |
| 1.1 | n ꜣḫ-jqr Ꜥnḫ-jr,j jri̯ =j jḫ r{r} =t m btꜣ(,w) | אל הָאָח המצוין עַנְחִירִי: מה עשיתי נגדך, (איזה) פשע, | `עַמִּי מֶה עָשִׂיתִי לְךָ וּמָה הֶלְאֵתִיךָ עֲנֵה בִי` (מיכה ו:ג) | divergence | במיכה שואל האל את עמו; כאן אדם חי שואל אישה מתה. |
| 1.3 | jri̯.n pꜣj =t ḏi̯.t ḏr,t j:m =j jw bw jri̯ =j btꜣ(,w) r{r} =t jr m-ḏr wnn =j m-ꜥ =t | עשית הוא ששמת יד בי, ואני לא עשיתי פשע נגדך. מאז היותי עמך | `לֹא יֵשׁ-בֵּינֵינוּ מוֹכִיחַ יָשֵׁת יָדוֹ עַל-שְׁנֵינוּ` (איוב ט:לג) | equivalent | הנפגע בידי מי שאינו נראה מבקש שופט שיכריע ביניהם. |
| 1.3 | jri̯.n pꜣj =t ḏi̯.t ḏr,t j:m =j jw bw jri̯ =j btꜣ(,w) r{r} =t jr m-ḏr wnn =j m-ꜥ =t | עשית הוא ששמת יד בי, ואני לא עשיתי פשע נגדך. מאז היותי עמך | `לֹא יֵשׁ-בֵּינֵינוּ מוֹכִיחַ יָשֵׁת יָדוֹ עַל-שְׁנֵינוּ` (איוב ט:לג) | divergence | איוב אינו מוצא שופט כזה; לאלמן יש: תשיעיית המערב (1.6). |
| 1.6 | jw =j ⟨r⟩ sḫn ḥnꜥ m md(w),t rʾ =j m-bꜣḥ tꜣ psḏ,t n,tj jmn,t | אתדיין עמך בדברי פי לפני התשיעייה אשר (ב)מערב, | `אֶעֶרְכָה לְפָנָיו מִשְׁפָּט וּפִי אֲמַלֵּא תוֹכָחוֹת` (איוב כג:ד) | equivalent | טוען שבא לפני בית הדין האלוהי בפיו. |
| 1.7 | mtw =tw wpi̯.wt tw ḥnꜥ ⟨=j⟩ ⟨m⟩ pꜣ zẖꜣ,w pꜣ wnn md(w),t ḥnꜥ ⟨=t⟩ pꜣ hꜣb | וישפטו אותך עמי על פי הכתב הזה. (הרי) יש דבר (ריב) עמך, אשר שלחתי | `הִנְנִי נִשְׁפָּט אוֹתָךְ עַל אָמְרֵךְ לֹא חָטָאתִי` (ירמיהו ב:לה) | equivalent | אותו צירוף משפטי, "להישפט עם" אישה, בריב שבין בעל לאשתו. |
| 1.7 | mtw =tw wpi̯.wt tw ḥnꜥ ⟨=j⟩ ⟨m⟩ pꜣ zẖꜣ,w pꜣ wnn md(w),t ḥnꜥ ⟨=t⟩ pꜣ hꜣb | וישפטו אותך עמי על פי הכתב הזה. (הרי) יש דבר (ריב) עמך, אשר שלחתי | `הִנְנִי נִשְׁפָּט אוֹתָךְ עַל אָמְרֵךְ לֹא חָטָאתִי` (ירמיהו ב:לה) | divergence | בירמיהו היא הטוענת לחפותה; כאן הבעל. |
| 1.9 | m jꜣw,t nb jw =t ḥnꜥ =j bw-pw =j ḫꜣꜥ bw-pw =j rḏi̯.t šni̯.tw | בכל משרה, ואת היית עמי; לא עזבתי (אותך), לא נתתי שיסבול | `אִם-נִפְתָּה לִבִּי עַל-אִשָּׁה וְעַל-פֶּתַח רֵעִי אָרָבְתִּי` (איוב לא:ט) | equivalent | רשימת הכחשות של בעל, מעשה אחר מעשה, לפני בית דין שאינו נראה; כאן ההכחשות הן "לא …תי" ישירות, כבספר המתים 125. |
| 1.20 | j:m =t m sḫr n(,j) ꜥḥ,wtj ḥr ꜥq r ky pr bw-pw =j ḏi̯.t | בך, כמנהג חוכר, נכנס אל בית אחר. לא נתתי | `וְעַל-פֶּתַח רֵעִי אָרָבְתִּי` (איוב לא:ט) | equivalent | ביתו של אחר ככינוי לניאוף, וההכחשה בפי הבעל. |
| 1.26 | jri̯.t m ṯḥr j:m =t ḫr ptr bn tw=t rḫ nfr jri̯.y =j m =t | אעשה עלבון בך. הרי ראי, אינך יודעת את הטוב אשר עשיתי עמך. | `וְהַמֵּתִים אֵינָם יוֹדְעִים מְאוּמָה וְאֵין עוֹד לָהֶם שָׂכָר כִּי נִשְׁכַּח זִכְרָם` (קהלת ט:ה) | divergence | לקהלת המת אינו יודע דבר, ומה שהיה בינו לבין החיים אבד: "גם אהבתם גם שנאתם"; לאלמן המצרי המתה יודעת, זוכרת ושונאת, ואי־ידיעתה היא עוול שאפשר לתבוע עליו. |
| 1.27 | jw =j ḥr hꜣb [=t] r ḏi̯.t ꜥmꜣm m nꜣ n,tj tw=t ḥr jri̯.t ḫr-jr tw⟨=t⟩ | ואני שולח אלייך לתת (לך) להבין את אשר את עושה. וכאשר | `יִדְרֹשׁ בְּעַד הַחַיִּים אֶל הַמֵּתִים` (ישעיהו ח:יט) | divergence | המעשה עצמו, פנייה של חי אל מת, הוא זה שהנביא מגנה; במצרים הוא מנהג של בית, בלי בעל־אוב ובלי סתר: מכתב. |
| 1.33 | n,tj tw=t jm jw =j ḥr rmi̯ r-jqr ḥnꜥ nꜣy =w r(m)ṯ m-bꜣḥ tꜣy =j | אשר את שם, ובכיתי מאוד עם אנשיהם לפני | `וַיָּבֹא אַבְרָהָם לִסְפֹּד לְשָׂרָה וְלִבְכֹּתָהּ` (בראשית כג:ב) | equivalent | בעל שאשתו מתה במקום אחר בא אליה, בוכה לפניה, ודואג לקבורתה. |
| 1.35 | qn,w jw =j tm wꜣḥ nfr r tm ḏi̯.t jri̯.t =f n =t ḫr ptr jri̯ =j | רבים; לא הנחתי (דבר) טוב לבלי לתת שייעשה לך. הרי ראי, עשיתי | `וְלֹא נָתַתִּי מִמֶּנּוּ לְמֵת` (דברים כו:יד) | divergence | שתי הצהרות בגוף ראשון על מה שניתן למת: האיכר הישראלי מעיד לפני האל שלא נתן מן המעשר, האלמן המצרי מעיד לפני אלי המערב שנתן הכול. |
| 1.37 | mj-qd ḫr ptr jri̯ =j sw =t ẖr-s,t-rʾ =t ḫr ptr bn tw=t rḫ nfr r bjn | שכמותי. הרי ראי, עשיתי זאת כחפץ־פיך. הרי ראי, אינך יודעת טוב מרע. | `אֲשֶׁר לֹא יָדְעוּ הַיּוֹם טוֹב וָרָע` (דברים א:לט) | equivalent | "לדעת טוב ורע" כבשלות של מי שאפשר לדרוש ממנו; כאן הטענה שהמתה אינה מבחינה בין הטוב לה לבין הרע לה. |
| 1.38 | jw =tw r wpi̯.t tw ḥnꜥ ⟨=j⟩ ḫr ptr nꜣ =w sn,t.pl m pꜣ pr bw-pw =j ꜥq n wꜥ j:m =sn | ישפטו אותך עמי. הרי ראי, אחיותיהם אשר בבית – לא נכנסתי אל אחת מהן. | `אֶת שׁוֹר מִי לָקַחְתִּי וַחֲמוֹר מִי לָקַחְתִּי` (שמואל א יב:ג) | equivalent | סיום של הצהרת חפות: האדם מזמין את השופט לבדוק, ומונה מה לא עשה. |
| 2.5 | n pꜣy =t sn pꜣy =t jr,y wy tꜣ [nfr,t] ḥr =st | אחיך, חברך. אוי, [היפה] בפניה – | `צַר לִי עָלֶיךָ אָחִי יְהוֹנָתָן נָעַמְתָּ לִּי מְאֹד` (שמואל ב א:כו) | equivalent | הבכי על המת הקרוב כ"אח" ועל נועמו. |
| 2.6 | nn ky,t m-qd =st bw gmi̯ ⟨=j⟩ zp bw,t […] gmi̯ st n =t | אין אחרת כמותה; לא מצאתי מעשה תועבה […] נמצא בך. | `כֻּלָּךְ יָפָה רַעְיָתִי וּמוּם אֵין בָּךְ` (שיר השירים ד:ז) | equivalent | שבח האישה: יפה, ואין בה פגם. |
| 2.6 | nn ky,t m-qd =st bw gmi̯ ⟨=j⟩ zp bw,t […] gmi̯ st n =t | אין אחרת כמותה; לא מצאתי מעשה תועבה […] נמצא בך. | `כֻּלָּךְ יָפָה רַעְיָתִי וּמוּם אֵין בָּךְ` (שיר השירים ד:ז) | divergence | שם אישה חיה; כאן השבח הוא גם עדות זכות למתה. |
| 2.7 | ꜥš =j m jꜣd,t nb ḥꜥ =t wšb.t […] ꜣḫ | קורא אני בכל רגע, (אל) עצמך; עֲנִי? […] מועילים | `הֲלַמֵּתִים תַּעֲשֶׂה-פֶּלֶא אִם-רְפָאִים יָקוּמוּ יוֹדוּךָ` (תהלים פח:יא) | divergence | למשורר התהילים המתים אינם עונים ואינם מודים, והוא אומר זאת לאל; בותהאמון קורא למתה "בכל רגע" ומצפה לתשובתה. |
| 2.14 | m jp,t 52 jw wpi̯ […] st nꜣy […] ḏi̯.t | של חמישים ושתיים אֵיפָה; ושפט? […] זאת; ה־[…] לתת | `אֵיפָה וְאֵיפָה` (דברים כה:יד) | cognate | *jp.t* היא המלה המצרית שעברה לעברית; כאן מידת התבואה של בעלת בית. |
| 2.v15 | mn wꜥ jw jw =f ꜥḥꜥ jw =n m-sꜣ =t ḏr jnn tw=tw | אין אחד אשר יעמוד (במקומו); נהיה אנחנו אחרייך, לבסוף. אם | `דּוֹר הֹלֵךְ וְדוֹר בָּא` (קהלת א:ד) | equivalent | תהלוכת הדורות אל המוות; במצרית השמש עצמה, המלכים וכל האדם הולכים בה. |
| 2.v16 | sḏm n =j pꜣ n,tj =t jm j:ḏd nꜣ nb,w-nḥḥ jmi̯ spr.n | שומעים לי במקום אשר את שם, אמרי אל אדוני־הנצח: "תנו שיגיע | `הֲיִוָּדַע בַּחֹשֶׁךְ פִּלְאֶךָ` (תהלים פח:יג) | divergence | ארץ המתים שאין בה קול ואין בה ידיעה; אצל בותהאמון היא מקום שבו מתה יכולה לדבר בעדו לפני אדוני הנצח. |
| 2.v19 | ẖr,t-nṯr yꜣ bw jri̯.w =j bw,t j:r =t jw ⟨=t⟩ ḥr tꜣ ḫr mḥ pꜣy [=j] | בחלקת־האל: אכן, לא עשיתי תועבה נגדך כשהיית על הארץ. והרי מלאי את | `לָמָּה הִרְגַּזְתַּנִי לְהַעֲלוֹת אֹתִי` (שמואל א כח:טו) | divergence | גם שם חי מבקש דבר מן המת; שם זו עבירה, המת רוגז, ובשורתו מוות; כאן הבקשה גלויה ורכה, והמתה היא סנגורית. |
