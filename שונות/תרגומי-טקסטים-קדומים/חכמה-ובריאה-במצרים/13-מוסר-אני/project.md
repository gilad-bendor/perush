# Project 13: the Instruction of Any (`מוסר אני`)

## Scope (Round 9 run 4, 2026-11-16)
The Instruction of Any (18th dynasty, c. 1400 BCE; the scribe Any of Nefertari's temple teaches his son Khonshotep):
KEY `AN`, its main witness pBoulaq 4 recto (Cairo; 21st–22nd dynasty), 13,x+1–23,17, 179 lines, with the son's reply
and the father's answer at the end; and KEY `AD`, the opening, lost in pBoulaq 4, from pDeM 1 (Quack's D) x+1,1–x+7,6
(50 lines; it joins B at D x+7,7 = B 13,x+3). Labels and the join: `renderings.md` §14.1.

## Base text
AED-TEI (TLA 2018, CC BY-SA 4.0): `../../sources/AED-TEI/Any--pBoulaq-4/` (PPIUFRFOXZBOXHEUKTWUNM4UYA) and
`Any--pDeM-1/` (B6NZVDDMZBGXHISVKURTB7QNK4); the other witnesses (`data AN --wit`, `data AD --wit`): tBerlin 8934 (the
title), pGuimet 16959, pSaqqara EES 75-S-45, pChester Beatty V, six Deir el-Medina ostraca and oGardiner 357. pBoulaq 4
is a corrupt copy: the TLA's emendations follow Quack 1994. Rank 3: `tr KEY` after drafting.

## What to look for
- The woman "from outside", unknown in her town: "do not go after her … a deep water whose course is unknown" – Prov
  2:16–19, 5:3–6, 7:5–27 (`אִשָּׁה זָרָה`, `נָכְרִיָּה`): gated; the apparatus decides what is shared.
- Double the bread your mother gave you; she carried you, nursed you three years, took you to school – Ex 20:12, Prov
  1:8, 23:22, 31:1.
- Do not drink beer to excess; do not enter a stranger's house; keep away from the hot man; the god of the house, the
  offerings and the festival; build a house; marry young and have a son.
- The son's reply (AN 22–23): "a teaching cannot change a nature" – and the father's answer: the crooked stick is
  straightened, the lion and the monkey learn – Prov 22:6, 22:15, Jer 13:23.

## AD Dx+1.1–Dx+7.6 and AN 13.x+1–17.17 (Round 9 run 4, translator 3, 2026-12-18)

### Scope
- **AD** (pDeM 1, x+1,1–x+7,6): all 50 entries, including the two dates written between the lines (`Dx+2.0`, which
  in the base also carries the rest of its line; `Dx+5.0`), both translated as dates (`החודש הראשון של עונת־ההצפה,
  היום השלישי`, SI R5's pattern). The text: thrift and the household (store, garden, house of one's own), the elder
  and the official, the scribe's office, the tongue and the belly, the god's festival, the mother's bread, the
  turning year. Top of every column lost.
- **AN** (pBoulaq 4, 13,x+1–17,17): 70 entries; 13,x+1–14,18 are fragments (13,x+3 = D x+7,7, the join); 15,1–17,17
  complete. `<!-- טרם תורגם: 18.1–23.17 -->` left at the end (to be resumed).
- `translation--head.rtl.md`, `translation--intro-AD.rtl.md` (quotes tBerlin 8934's title in Hebrew:
  `רֵאשִׁית הַמּוּסָר וְהַהַדְרָכָה […] אֲשֶׁר עָשָׂה הַסּוֹפֵר אָנִי שֶׁל בֵּית נֶפֶרְתָּרִי […] אָמוֹן־רַא, מֶלֶךְ הָאֵלִים […]`),
  and `translation--intro-AN.rtl.md` (needed by `build AN`; says 18–23 are not yet translated).

### Sources consulted
AED-TEI through `egypt_tools.py data AD|AN --wit` (tBerlin 8934, pGuimet 16959, pSaqqara, pChester Beatty V,
oDeM 1259/1659/1063/1658/1639, oGardiner 357); the TLA's German (`tr`) after drafting each key; Quack 1994 only as
the TLA's emendations. No other translation quoted.

### Decisions
- Names: `אָנִי` ★ (title, intro, head); the pronoun `אֲנִי` vocalized wherever it occurs (AN 15.1, 15.11, 16.15).
  Nefertari `נֶפֶרְתָּרִי` (new); Khonshotep `חוֹנְסוּ־חֹתֶפּ` (§14.2).
- Title (tBerlin) `sbꜣ.yt mtr.t` = `הַמּוּסָר וְהַהַדְרָכָה` (AM 1.2 mtr.w `ההדרכה`); mtr verb "testify" `העיד`
  (AN 15.3, 17.13; AM 16.1), "instruct" `הדריך` (AN 16.2), mtr.w "witness" `עֵד` ★ (16.4, 16.15).
- rmṯ with a suffix ("your people") = `אנשיך` / `אנשיו` (AD 1.2, 4.2; AN 16.3); bare rmṯ `בני האדם` (§4.1);
  in "a man is ruined by his tongue" (AD 5.2) and "to be a man" (AN 16.2) `אדם`.
- wn.w "what one has" `נכסים` (AD 1.4, 3.3, 7.4; AN 15.18); ḫ.t `רכוש`; nkt `קניין` (precedent).
- gmḥ `הציץ` (AD 2.5; AN 16.10); nḏnḏ `שאל` everywhere (AD 3.6, 5.5; AN 15.7, 17.10; `לִשְׁאָלְךָ` at 17.10:
  `לשאול` trips the Sheol gate, see Problems); qnd `כעס` (AD 6.1, AN 16.4), ꜣd `זעם` (AN 15.13, NU precedent);
  qꜣb `כפל` (AD 1.7, 6.3); wstn `צעד חופשי` (precedent; AD 5.6, AN 15.8); wṯs `הכריז` (AD 4.7, AN 15.2).
- The genre's words as fixed: sbꜣ `לימד` (`המלומד`, `תלומד`), sḏm `שמע`, rḫ `ידע` / jꜣ:rḫ `יודע` (not `חכם`;
  sšsꜣ "skilled" `מיומן`, AD 4.3), gr `שתק` (`שתוק`, `שותק`), ḫm (verb) `לא ידע` (AN 17.5, 17.11), ḫnš `הסריח`
  (KH; not `הבאיש`), ṯnḥ `מצמץ` (AM; not Proverbs' `קרץ`), m-rʾ-rwtj `מִבַּחוּץ` (§14.3), ḥnq.t `שֵׁכָר` ★,
  jry `חבר` (`חבריך לשתייה`), bw.t `תועבה` (`תועבת האל`, §6.6).
- New words: ẖ.t "generation" `דורות` (AD 7.2; precedent `דור`, a sense split from `בטן`); snnw "second-rate"
  `פסול` (AD 5.1; AN 16.11, 17.7); ṯꜣy "reproach" `גינוי` (AD 3.4, 6.7; AN 17.17), sḫd `נזיפה` (AN 16.17); bꜣk.w
  "dues" `תמורה` (AN 15.18: `שָׂכָר` is fqꜣ's, `שֵׁכָר` beer); jn.t `גיא־המתים` (AN 17.4, 17.14); ꜥḏd `עלם` (TB),
  rnn `בחור`, ḥwn `צעיר`; snf `אשתקד`; qꜣrw `נווד`; wꜣḥ mw `נסך מים`; šnꜥ `חדרי־קבורה`; sšm.w `צורות` (`צלם` /
  `דמות` reserved); fꜣ.t `סַפַּת־הַנְּשִׂיאָה`; bjꜣy.t `פלא`; jri̯ ḥm.t "marry" `קח לך אשה` (an idiom by sense).
- Sense splits kept and noted: hꜣd `פלש` (AM) → `הפריז` (AN 17.6, "sich übernehmen"); zni̯ `חרג` (§14.5.1) →
  `חולפת` (AN 16.14, "pass by"); pḥ `הגיע` → `תוקף` (AN 15.12); ky-ḏd `נוסח אחר` (BD) → `במלים אחרות` (AN 17.5);
  dwꜣ.t `הַדּוּאַת` (AN 17.14) but "abyss" `מעמקים` (AD 7.6; `תהום` never).
- jqr as an adverb `כראוי` (AD 5.2: `היטב` avoided, `טוב` is nfr's).

### Open decisions for the user
- AD 2.5–2.6 *m mḥ | jb=k m ḫ.t n ky*: rendered literally across the break (`אל תמלא | [את לבך] ברכוש של אחר`); the
  idiom is "trust" (`בטח`, AH 1,3). Keep the literal or move `בטח` into 2.5?
- AD 4.6 `שר הוא? – הסופר בידו` is obscure (TLA: "the scribe with his hand is an official").
- AN 16.1 `קח לך אשה` for *jri̯ ḥm.t* (jri̯ = `עשה` elsewhere): an idiom by sense.

### Progress log
- Drafted AD (50) and AN 13.x+1–17.17 (70) section by section; `fill`, `verify` after each key.
- Pass (a) fidelity: TLA German read after drafting; corrected the readings that the line breaks had hidden (AD 1.4
  "[from] the fool's house" ends 1.3's sentence; 5.3 "the pen and the field … their gatekeeper"; 5.6–5.7 "the one who
  holds the oracle"; 7.3 "bread is his companion"; 7.5–7.6 "a second life"; AN 15.10–15.11 "they did not | hear";
  16.13–16.14 the editor's "when she passes"); every תרגומים bullet quotes `tr`.
- Pass (b) consistency: one Hebrew per lemma across AD and AN (nḏnḏ, gmḥ, qnd/ꜣd, wstn, wṯs, mtr, rmṯ, wn.w, ẖ.t);
  precedents followed (ḫnš, ṯnḥ, ḥrj, ꜥn, sp, ḥsi̯); no repeated-line differences.
- Pass (c) Hebrew: read the generated `translation-AD/AN.rtl.md`; smoothed AD 3.2, 4.6, AN 16.13–14.
- `verify AD --strict`: 0 problems; `verify AN`: 0 problems (placeholder 18.1–23.17 noted); `build AD AN` done;
  `check_bible_quotes.py` on all files: 0 problems (11 quotations corrected after the first check).

### The text on its own terms
- The household as the unit of life: store, garden, sycamores, a house of one's own – "the rich man of last year is a
  vagrant this year" (AD 2.3–2.7, 7.3).
- The mother's debt: double the bread she gave; she carried you, nursed you three years, sent you to school; do not
  let her raise her arms to her god against you (AD 6.3–7.1).
- Office is not inherited: "the office has no child"; the scribe's hand makes the official (AD 4.3–4.6).
- The belly as the storehouse of words, wider than a granary, deeper than a well, with the heart as its gatekeeper
  (AD 5.2–5.4); "words are many, life is short".
- The personal god who hears complaints – the mother's (AD 7.1), and not the son's against his superior (AN 15.14).
- Silent prayer "with a loving heart, all of whose words are hidden" (AN 17.2–17.3); the god hates shouting.
- The festival as bureaucracy: witnesses, fees, being "written down on the roll" (AN 16.4–16.7); the god eats song
  and incense, men get drunk (16.8–16.9).
- The woman "from outside", unknown in her town: "deep water whose circuit is unknown", the one crime with no escape
  (AN 16.13–16.17).
- Water for the dead parents in the valley; preparing one's own tomb among the great old ones (AN 17.4, 17.14–17.16).
- The world itself is unstable: the river changes course, seas harden, banks become depths (AD 7.5–7.6).
- Scribal practice: the two interlinear dates of a Deir el-Medina pupil's daily stint (AD 2.0, 5.0).

### Key parallels
- AN 16.14 "deep water … a woman far from her husband" ↔ `כִּי-שׁוּחָה עֲמֻקָּה זוֹנָה וּבְאֵר צָרָה נָכְרִיָּה` (משלי כג:כז)
  and Prov 7:19 (the absent husband); AN 16.13 ↔ Prov 2:16 (`אִשָּׁה זָרָה` kept to the apparatus).
- AN 17.6–17.10 (the drunkard fallen, not knowing what he said) ↔ Prov 23:20, 23:33–35.
- AN 17.2 silent prayer ↔ 1 Sam 1:13; Qoh 5:1.
- AD 6.3–6.5 the mother's bread and nursing ↔ Ex 20:11 (this edition's numbering), Prov 23:22, 1 Sam 1:23.
- AD 7.2 "one goes while another remains" ↔ `דּוֹר הֹלֵךְ וְדוֹר בָּא` (קהלת א:ד); AD 7.4 ↔ Qoh 9:12.
- AD 7.1 the wronged one's cry heard by the god ↔ Ex 22:22.
- AN 17.4 water libation ↔ 2 Sam 23:16, and [divergence] Deut 26:14 (no gift to the dead).
- AD 2.3, 2.7 house and garden ↔ Jer 29:5, Prov 24:27.

### Lines shared with other texts
- AD Dx+1.2 ~ AN 18.11, Dx+2.5 ~ AN 19.4, Dx+3.3 ~ AN 19.10, Dx+4.3 ~ AN 20.4 (the 18–23 translator should copy
  AD's Hebrew where the Egyptian agrees); AN 15.1 ~ AN 18.4 (near-identical). AN 13.x+3 = D x+7,7 (noted, not
  translated twice). AD 2.3–2.5 = pChester Beatty V 2.9–11 (noted). AD 3.5 / AN 15.16 `לך על פי המנהג … כל יום`.

### Proposals for the shared renderings
1. Jnj `אָנִי` ★ confirmed; the pronoun `אֲנִי` vocalized in every Any file (not only in lines naming him).
2. Nefertari (Ḥw.t Nfr-trj) `נֶפֶרְתָּרִי`.
3. The date formula `ꜣbd N ꜣḫ.t/pr.t/šmw sw N` = `החודש ה־N של עונת־X, היום ה־N` (SI R5, WE 9,15; AD 2.0, 5.0).
4. ẖ.t "generation" `דור` (a recorded sense split from `בֶּטֶן`).
5. snnw / spi-sn.nw "second-rate" `פסול`; ṯꜣy "reproach" `גינוי`; sḫd `נזיפה`; bꜣk.w "dues, wages" `תמורה`.
6. jn.t "the necropolis valley" `גיא־המתים`; šnꜥ (tomb chamber) `חדר־קבורה`; wꜣḥ mw `נסך מים`.
7. ꜥḏd `עלם`, rnn `בחור`, ḥwn `צעיר` (three words for "young man", one each).
8. gmḥ `הציץ`; nḏnḏ `שאל`; qnd `כעס` vs ꜣd `זעם`; wṯs `הכריז`; wstn `צעד חופשי` (precedent).
9. mtr.t (title) `הדרכה` (AM 1.2), mtr (verb) `העיד`, "instruct" `הדריך`, mtr.w `עֵד` ★.
10. For the finalization: hꜣd `פלש` / `הפריז`, zni̯ `חרג` / `חלף`, ky-ḏd `נוסח אחר` / `במלים אחרות` (splits by sense);
    ḥrj and wꜣi̯ both `רחק` in the corpus (a precedent collision, kept).

### Lessons for the guidelines
- The `שאול` gate fires on the infinitive `לשאול` ("to ask"): a homograph the prefix class cannot tell apart.
  Either the gate should exempt `לשאול` / `לשאל` when the line has a verb of asking (nḏnḏ, šnj), or the translator
  writes `לִשְׁאָלְךָ` (done here). Not bent: the reading "to ask you" is the Egyptian's.
- Read the TLA's German **label by label** only after drafting, but before the review pass: its sentences cross the
  papyrus lines, and several of our first readings had cut a sentence at the wrong place (AD 1.3/1.4, 5.3, 5.6/5.7).
- Print every verse before quoting it – again: 11 quotations from memory failed the first check (Ex 20:12 is
  כ:יא in this Tanakh's numbering).

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (AD)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| Dx+2.3 | grg pr jri̯ n =k ḥsp,t jnḥ [n] =k bꜣndw m-ḥꜣ[,w] [t]ꜣy =k s,t skꜣ [dgꜣ] | לכונן בית: עשה לך גינה, גדור לך ערוגה מעבר לשדה־החריש שלך; [נטע] | `בְּנוּ בָתִּים וְשֵׁבוּ; וְנִטְעוּ גַנּוֹת וְאִכְלוּ אֶת פִּרְיָן` (ירמיהו כט:ה) | equivalent | בית, גינה ונטיעה כעצת יישוב; מוטיב משותף של חיי בית תקינים, בלי קשר ספרותי. ראו גם Dx+2.7 ("בנה לך בית"). |
| Dx+2.7 | dns{mn} =f m pr =k jqd{nw} n =k pr gmi̯ =[k] [jn,w] ⸢msdd⸣ [ḏrḏr]jtw | כבד הוא בביתך. בנה לך בית – תמצא [תוצרת]; שנא (להיות) [נכרי]. | `הָכֵן בַּחוּץ מְלַאכְתֶּךָ וְעַתְּדָהּ בַּשָּׂדֶה לָךְ אַחַר וּבָנִיתָ בֵיתֶךָ` (משלי כד:כז) | equivalent | עצת השדה והבית בספרות החכמה; מוטיב משותף. |
| Dx+3.3 | ḥꜣpw =f jmi̯ =k jri̯.t jw,tj ḥꜣ,tj =f jw ḏi̯.w n =k nṯr wn[,w] [jmi̯] =[k] [ḥm]si̯ j[w] ky ꜥḥꜥ jw =f m j[ꜣ]w | מסתירות אותו. אל תעשה עצמך כמי שאין לו לבב, כשנתן לך האל נכסים; [אל] [תשב] כשאחר עומד, והוא זקן | `מִפְּנֵי שֵׂיבָה תָּקוּם וְהָדַרְתָּ פְּנֵי זָקֵן` (ויקרא יט:לב) | equivalent | לקום לפני הזקן; כאן גם לפני הצעיר שנתעלה במשרה (Dx+3.4): הכבוד שייך לגיל ולמעמד גם יחד. |
| Dx+4.5 | [nb.t] […] […] jt mw,t ⸢zẖꜣ,w⸣ j:jri̯{.t} sr jw jt =(f) mw,t =f | [כל] […] […] אב, אם; הסופר – הוא הנעשה לשר, (אף) כשאביו ואמו | `חָזִיתָ אִישׁ מָהִיר בִּמְלַאכְתּוֹ לִפְנֵי-מְלָכִים יִתְיַצָּב` (משלי כב:כט) | divergence | המיומנות מעמידה אדם לפני מלכים; כאן הכתב הוא שעושה את האיש לשר, בלי תלות במוצאו. |
| Dx+5.2 | r(m)ṯ ḥr ns{,t} =f ḥr.y tw jri̯.y =k jq{t}⟨r⟩ jr ẖ,t wsḫ{t} sw r šnw,t mḏ{.ṱ} […] sw | אדם בגלל לשונו. הכן את עצמך, ותעשה כראוי. הנה בטן האדם – רחבה היא מאסם, עמוקה […] היא | `נֵר יְהוָה נִשְׁמַת אָדָם חֹפֵשׂ כָּל-חַדְרֵי-בָטֶן` (משלי כ:כז); `מַיִם עֲמֻקִּים עֵצָה בְלֶב-אִישׁ` (משלי כ:ה) | equivalent | הבטן כמקום הנסתר של מחשבות האדם; גם : עומק הלב כמים עמוקים (Dx+5.3, "מבאר"). מוטיב משותף. |
| Dx+5.4 | šdi̯ m stp nb{.t} ḏdḥ.w bjn r m(w)t =k mdw,t.pl ꜥšꜣ ꜥḥꜥ,w ḥ⟨w⟩ꜥ.w j:ḏd | הוצאה מכל מובחר; כלא את הרע עד מותך. הדברים רבים, ימי־החיים קצרים. אמור | `אַל-תְּבַהֵל עַל-פִּיךָ … עַל-כֵּן יִהְיוּ דְבָרֶיךָ מְעַטִּים` (קהלת ה:א) | equivalent | הדברים רבים והאדם צריך למעט; מוטיב משותף של עצת הדיבור. |
| Dx+5.5 | ⟨p⟩ꜣ [nḏ]m mri̯.w.tw =k wdn n nṯr zꜣw tw ḥr b,tw.ṱ =f jmi̯ =k nḏnḏ sšm,w.pl =f | את הנעים – ויאהבו אותך. הקרב לאל; הישמר מפני תועבתו; אל תשאל את צורות־התהלוכה שלו. | `תּוֹעֲבַת יְהוָה` (משלי יא:א) | equivalent | "תועבת האל" (§4.1: *bw.t* = `תּוֹעֵבָה`); המושג המצרי של איסור פולחני משותף לספר משלי. |
| Dx+6.3 | […] [j]:q(ꜣ)b [p]ꜣ ꜥq,w j:ḏi̯.w n =k [mw,t] =[k] […] | […] כפול את הלחם אשר נתנה לך [אמך], […] | `כַּבֵּד אֶת אָבִיךָ וְאֶת אִמֶּךָ לְמַעַן יַאֲרִכוּן יָמֶיךָ` (שמות כ:יא) | equivalent | חובת הבן לכבד ולכלכל את אמו; המצווה המצרית מנומקת בגמול (הלחם שנתנה – כפול), כמו "למען יאריכון ימיך". |
| Dx+6.3 | […] [j]:q(ꜣ)b [p]ꜣ ꜥq,w j:ḏi̯.w n =k [mw,t] =[k] […] | […] כפול את הלחם אשר נתנה לך [אמך], […] | `שְׁמַע לְאָבִיךָ זֶה יְלָדֶךָ וְאַל-תָּבוּז כִּי-זָקְנָה אִמֶּךָ` (משלי כג:כב) | equivalent | כבוד האם הזקנה; מוטיב משותף. |
| Dx+6.5 | m ꜣbd[.pl] =k jw =[s] [ḥr] [nḥb] =st [m]-rʾ-ꜥ mnd.du =st m ⸢rʾ⸣ =⸢k⸣ m tꜣ 3 [rnp,t] […] [___]w | חודשיך, [ו]היא [רתמה] את עצמה שוב: שדיה בפיך שלוש [שנים] […] … | `וַתֵּינֶק אֶת-בְּנָהּ עַד-גָמְלָהּ אֹתוֹ` (שמואל א א:כג) | equivalent | ההנקה הממושכת עד הגמילה; בספרות היהודית המאוחרת (ספר מקבים ב, פרק ז, מחוץ לתנ"ך) האם מזכירה לבנה שהניקה אותו שלוש שנים – אותו מספר. מוטיב משותף של העולם העתיק. |
| Dx+7.1 | [mtw] =[st] [tm] fꜣi̯ ꜥ.wj.du =st m-ḏi̯.yt sw{ꜣ}ḏ{.tw} =sw ⟨tw⟩ n nṯr =st mtw =f sḏm j:ḏd =sw jmi̯ =k w(n)m.w jw k[y] | [ו][שלא] תרים את זרועותיה; אל תניח שתמסור אותך לאל, וישמע את אשר תאמר. אל תאכל כשאחר | `כִּי אִם צָעֹק יִצְעַק אֵלַי שָׁמֹעַ אֶשְׁמַע צַעֲקָתוֹ` (שמות כב:כב) | equivalent | החלש המתלונן אל האל, והאל שומע; כאן – האם, שהבן הזניח אותה. מוטיב משותף (ראו גם דברים כד:טו). |
| Dx+7.2 | [ꜥḥꜥ] [mtw] =[k] tm ꜣwi̯ n =f ḏr,t =k jr ꜥq,w sw dj rꜥ-nb r(m)ṯ pꜣ n,tj m ẖ,t.pl wꜥ zbi jw | [עומד], [ו]לא תושיט לו את ידך. הנה הלחם – כאן הוא בכל יום; בני האדם – הם אשר בדורות: אחד הולך, כש | `דּוֹר הֹלֵךְ וְדוֹר בָּא וְהָאָרֶץ לְעוֹלָם עֹמָדֶת` (קהלת א:ד) | equivalent | הדורות הולכים, ומשהו אחר נשאר (כאן הלחם, בקהלת הארץ). *zbi* "ללכת" הוא הפועל הטבעי, והניגוד "הולך / נשאר" משותף; מוטיב משותף, בלי תלות ספרותית ידועה. |
| Dx+7.3 | [ky] [ḥr] [mn] ꜥq,w n =f r? 2.nw pꜣ wsr n-ḏr snf [m] [qꜣ]~⸢rw~jw⸣ m tꜣ rnp,t m-jri̯ ꜣꜥf | [אחר] [נשאר]; הלחם – לו לעמית?; העשיר מאשתקד – [נווד] השנה. אל תאכל בגרגרנות; | `כִּי לֹא לְעוֹלָם חֹסֶן` (משלי כז:כד) | equivalent | העושר אינו קבוע; מוטיב משותף. |
| Dx+7.4 | [jw] =[k] [___].ṱ r ẖ,t =k bw rḫ r(m)ṯ pḥ,wj =f mj jw,tj ⸢pꜣy⸣ =k wn ḏi̯.w n =k ky nfr | [כש]אתה […] לבטנך. אין בני האדם יודעים את קצם; כמי שאין לו – (כך) נכסיך: ייתן לך אחר טוב. | `כִּי גַּם לֹא-יֵדַע הָאָדָם אֶת-עִתּוֹ` (קהלת ט:יב) | equivalent | האדם אינו יודע את קצו; מוטיב משותף. |
| Dx+7.6 | _ ḫpr.w m [dw]ꜣ,t bw ḫpr.w r(m)ṯ ⟨m⟩ wꜥ sḫr.w sw šbn m ꜥnḫ 2.nw jmm tw ḥr =[k] | … נהיה למעמקים. אין בני האדם נהיים לעניין אחד: מעורב הוא בחיים שניים?. תן את פניך | `עֵת לָלֶדֶת וְעֵת לָמוּת … עֵת לַעֲקוֹר נָטוּעַ` (קהלת ג:ב) | equivalent | חילוף הזמנים ועירוב הגורלות; מוטיב משותף. |

### Parallels index (AN)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 15.6 | bw wsr dns{mn} j jb jꜣ =tw (ḥr) mdwi̯ m-jri̯ tpj ⟨m⟩? rʾ […] ⟨jri̯⟩ ⟨tp-rʾ⟩ | מקום העושר. היה כבד־משקל בלבך כשמדברים; אל תשאף בפה […] לעשות אמרה | `חָזִיתָ אִישׁ אָץ בִּדְבָרָיו` (משלי כט:כ) | equivalent | המהיר בדבריו; עצת הכובד והמתינות בדיבור, מוטיב משותף. |
| 15.9 | jw ns{,t} =f (r) wḏꜣ r ḥḏ zꜣw tw r spi (n) sꜥḏꜣ r srj | תהיה לשונו שלמה מנזק. הישמר ממקרה של זיוף נגד שר | `שֹׁמֵר פִּיו וּלְשׁוֹנוֹ שֹׁמֵר מִצָּרוֹת נַפְשׁוֹ` (משלי כא:כג) | equivalent | הלשון השמורה שומרת את בעליה; מוטיב משותף. |
| 15.11 | sḏm =[w]? sḏm j:ḏd.ṱ =j gmi̯ =k ꜣḫ(,t) =w bꜥj =k sw jri̯.y =k | שמעו. שמע את אשר אֲנִי אומר – תמצא את המועיל שבהם; תבוז להם – תעשה | `שְׁמַע בְּנִי וְקַח אֲמָרָי וְיִרְבּוּ לְךָ שְׁנוֹת חַיִּים` (משלי ד:י) | equivalent | ציווי השמיעה לדברי האב עם הבטחת התועלת; הניסוח המצרי בלי "בני" (הבן אינו מוזכר בשורה). |
| 15.12 | jw,tj jmi̯ =k ḥr.y =k jw [kꜣy] m ẖ,t =⟨k⟩ jw =f (ḥr) ⟨pḥ⟩ jr =k | כמי שאיננו. אל תכין את עצמך נגד אחר בבטנך כשהוא תוקף אותך. | `אַל-תֹּאמַר אֲשַׁלְּמָה-רָע קַוֵּה לַיהוָה וְיֹשַׁע לָךְ` (משלי כ:כב) | equivalent | לא להשיב לתוקף; כאן הנימוק: הלקיחה בזעם – תועבת האל (15.13). |
| 15.13 | b,tw n nṯr jṯi̯ ⟨m⟩ ⟨ꜣd,w⟩ zꜣ[w] tw n =k jmi̯ =k jri̯ =f m-jri̯ swḏ | תועבת האל – הלקיחה בזעם. הישמר לך, אל תעשה אותה. אל תמסור | `תּוֹעֲבַת יְהוָה כָּל-גְּבַהּ-לֵב` (משלי טז:ה) | equivalent | נוסחת "תועבת האל" לחטא של מידות; [מקבילה: AM 13.16 `תועבת האל`]. |
| 15.16 | r r[ḏi̯.t] fꜣj =[f] [n] =[k] mꜣw[ḏ] […] mꜣw[,t] j:šm ⟨r⟩ n,t-ꜥ{.wj.du} rꜥ-nb | כדי לגרום שירים [לך] מוט? […] מקל. לך על פי המנהג בכל יום, | — | — | [מקבילה: AD Dx+3.5] "לך על פי המנהג של כל יום" – אותו ביטוי (שם: `[של כל יום]`). |
| 15.17 | n,tj [jp] m {n}kꜣ~wꜣ~wj ⸢tj~rʾ⸣ [m] [sḫ],t m trj n skꜣ | הנחשב בעיני האחרים. היה חרוץ [ב]שדה בעת החריש, | `מֵחֹרֶף עָצֵל לֹא-יַחֲרֹשׁ` (משלי כ:ד) | equivalent | החריש בעתו, ואם לא – אין קציר (15.18); מוטיב משותף של חכמת האיכר. |
| 16.1 | jwnꜣ jri̯ n =k ḥm,t jw =[k] (m) ꜥḏd,jw jri̯.y =st n =k zꜣ =k jr =k | קח לך אשה כשאתה עלם, ותלד לך את בנך, כמותך; | `וּשְׂמַח מֵאֵשֶׁת נְעוּרֶךָ` (משלי ה:יח); `כְּחִצִּים בְּיַד-גִּבּוֹר כֵּן בְּנֵי הַנְּעוּרִים` (תהלים קכז:ד) | equivalent | אשת הנעורים; וגם  – הבנים שנולדו בנעורים (16.2). מוטיב משותף. |
| 16.3 | jw r(m)ṯ.ṱ =f ꜥšꜣ wšd.jw =f r ms,w =f jri̯ ḥ(ꜣ)b ⟨n⟩ nṯr =kwj | כשאנשיו רבים: מכבדים אותו בגלל ילדיו. עשה חג לאלך, | `לֹא-יֵבֹשׁוּ כִּי-יְדַבְּרוּ אֶת-אוֹיְבִים בַּשָּׁעַר` (תהלים קכז:ה) | equivalent | איש שבניו רבים מכובד בשער; מוטיב משותף. |
| 16.8 | sntrj m kꜣ,y =f šzp ⟨sn-tꜣ⟩ m ꜣḫ,t.ṱ =f | הקטרה – למזונו, קבלת ההשתחוויה – לאחוזתו. | `תִּכּוֹן תְּפִלָּתִי קְטֹרֶת לְפָנֶיךָ מַשְׂאַת כַּפַּי מִנְחַת-עָרֶב` (תהלים קמא:ב) | equivalent | התפילה, השיר וההשתחוויה כקרבן במקום המזון; מוטיב משותף. |
| 16.10 | ꜥq r pr kꜣy jw sꜥq =f […] sꜥq⟨ꜣ⟩ =f trj.ṱ =k m-jri̯ gmḥ | תיכנס אל בית אחר, עד שיכניס אותך […] ויכבד אותך. אל תציץ | `הֹקַר רַגְלְךָ מִבֵּית רֵעֶךָ פֶּן-יִשְׂבָּעֲךָ וּשְׂנֵאֶךָ` (משלי כה:יז) | equivalent | נימוסי הכניסה לבית אחר; מוטיב משותף. |
| 16.11 | ⟨r⟩ spi-sn.nw m pr ={k} =⟨f⟩ j:nw ⟨m⟩ jr,t.ṱ =k jw =k gr.ṱ m-jri̯ sḏd.jw =f m kꜣy | אל הפסול שבביתו; הבט בעיניך כשאתה שותק. אל תספר עליו לאחר | `הוֹלֵךְ רָכִיל מְגַלֶּה-סּוֹד וְנֶאֱמַן-רוּחַ מְכַסֶּה דָבָר` (משלי יא:יג) | equivalent | שמירת סוד הבית; מוטיב משותף. |
| 16.13 | zꜣw tw r z(,t)-ḥm,t m-rʾ-rwj.ṱ jw bw rḫ =sw m nʾ,t =st m-jri̯ ṯnḥ =st m-ḫt | הישמר מן האשה מִבַּחוּץ, שאין יודעים אותה בעירה; אל תמצמץ לה | `לְהַצִּילְךָ מֵאִשָּׁה זָרָה מִנָּכְרִיָּה אֲמָרֶיהָ הֶחֱלִיקָה` (משלי ב:טז) | equivalent | האשה הזרה והנכרייה של משלי: הצירוף `אִשָּׁה זָרָה` שמור למקרא (§14.4); כאן "אשה מבחוץ", שאינה מוכרת בעירה – אשה שבאה מעיר אחרת, ואולי בעלה בדרך (16.14). קשר ספרותי אפשרי (כמו מוסר אמנמופה), אבל אין בו ראיה. |
| 16.14 | ={st} ⟨zni̯⟩ =⟨s⟩ m-jri̯ rḫ =sw m-ḥꜥrʾ mw mḏ bw rḫ =tw pẖr ={s} =⟨f⟩ z(,t)-ḥm,t wꜣi̯.y.ṱ | כשהיא חולפת; אל תדע אותה בגזל. מים עמוקים, שאין יודעים להקיף אותם – אשה הרחוקה | `כִּי-שׁוּחָה עֲמֻקָּה זוֹנָה וּבְאֵר צָרָה נָכְרִיָּה` (משלי כג:כז) | equivalent | האשה הנכרייה כמים / באר עמוקה; אותה תמונה, מקרה מובהק של מוטיב משותף לספרות החכמה של מצרים ושל ישראל. |
| 16.14 | ={st} ⟨zni̯⟩ =⟨s⟩ m-jri̯ rḫ =sw m-ḥꜥrʾ mw mḏ bw rḫ =tw pẖr ={s} =⟨f⟩ z(,t)-ḥm,t wꜣi̯.y.ṱ | כשהיא חולפת; אל תדע אותה בגזל. מים עמוקים, שאין יודעים להקיף אותם – אשה הרחוקה | `כִּי אֵין הָאִישׁ בְּבֵיתוֹ הָלַךְ בְּדֶרֶךְ מֵרָחוֹק` (משלי ז:יט) | equivalent | האשה שבעלה רחוק; כאן "האשה הרחוקה מבעלה" (16.15). |
| 16.15 | ⟨r⟩ hꜣy =st [j]nk nꜥ ḫr =st n =k rꜥ-nb jw bn n =sst mtrtw jw =st ꜥḥꜥ.ṱ sḫt.ṱ ⟨m⟩ btꜣ | מבעלה. "אֲנִי רכה", אומרת היא לך בכל יום, כשאין לה עֵד; עומדת היא, לכודה בפשע | `לְשַׁחֵר פָּנֶיךָ וָאֶמְצָאֶךָּ` (משלי ז:טו); `לְכָה נִרְוֶה דֹדִים עַד-הַבֹּקֶר` (משלי ז:יח) | equivalent | דברי הפיתוי של האשה |
| 16.15 | ⟨r⟩ hꜣy =st [j]nk nꜥ ḫr =st n =k rꜥ-nb jw bn n =sst mtrtw jw =st ꜥḥꜥ.ṱ sḫt.ṱ ⟨m⟩ btꜣ | מבעלה. "אֲנִי רכה", אומרת היא לך בכל יום, כשאין לה עֵד; עומדת היא, לכודה בפשע | `כִּי נֹפֶת תִּטֹּפְנָה שִׂפְתֵי זָרָה וְחָלָק מִשֶּׁמֶן חִכָּהּ` (משלי ה:ג) | equivalent | הרכות והחלקות. |
| 16.17 | ⟨m⟩ btꜣ nb{.t} ḥr[,w]-(r) pꜣj ⟨m⟩ wꜥ =f jmi̯ =k š(m) ꜥq r qnb,t tm rn =k ḫnš ḫpr sḫd | מכל פשע מלבד זה, לבדו. אל תלך להיכנס אל מועצת־השופטים, פן יסריח שמך; נהיית נזיפה. | `הִבְאַשְׁתֶּם אֶת-רֵיחֵנוּ בְּעֵינֵי פַרְעֹה` (שמות ה:כא); `טוֹב שֵׁם מִשֶּׁמֶן טוֹב` (קהלת ז:א) | equivalent | השם / הריח המסריח כתמונת שם רע; גם . מוטיב משותף (בתרגום `יסריח`, לפי KH, ולא `יבאיש`). |
| 16.17 | ⟨m⟩ btꜣ nb{.t} ḥr[,w]-(r) pꜣj ⟨m⟩ wꜥ =f jmi̯ =k š(m) ꜥq r qnb,t tm rn =k ḫnš ḫpr sḫd | מכל פשע מלבד זה, לבדו. אל תלך להיכנס אל מועצת־השופטים, פן יסריח שמך; נהיית נזיפה. | `אַל-תֵּצֵא לָרִב מַהֵר` (משלי כה:ח) | equivalent | אל תמהר לבית הדין; מוטיב משותף. |
| 17.1 | m-ḏi̯.ꜣyt ꜥšꜣ mdw,t gr tw ḫpr =k m nfr m-jri̯ jri̯ ḫrw{tw} | אל תניח שירבו הדברים; שתוק – ותהיה טוב. אל תעשה רעש | `בְּרֹב דְּבָרִים לֹא יֶחְדַּל-פָּשַׁע; וְחוֹשֵׂךְ שְׂפָתָיו מַשְׂכִּיל` (משלי י:יט) | equivalent | ריבוי הדברים מול השתיקה; ראו גם AD Dx+5.4 ("הדברים רבים"). |
| 17.2 | ⟨m⟩ ḫn,w n nṯr b,tw.ṱ =f pw s⟨b⟩ḥ{b} snmḥ n =k m jb ={j} mri̯ jw mdw,t.ṱ =f | במקום־המנוחה של האל: תועבתו היא הצעקה. התחנן לך בלב אוהב, אשר כל דבריו | `וְחַנָּה הִיא מְדַבֶּרֶת עַל-לִבָּהּ רַק שְׂפָתֶיהָ נָּעוֹת וְקוֹלָהּ לֹא יִשָּׁמֵעַ` (שמואל א א:יג) | equivalent | התפילה החרישית; מוטיב משותף של תפילת הלב. |
| 17.2 | ⟨m⟩ ḫn,w n nṯr b,tw.ṱ =f pw s⟨b⟩ḥ{b} snmḥ n =k m jb ={j} mri̯ jw mdw,t.ṱ =f | במקום־המנוחה של האל: תועבתו היא הצעקה. התחנן לך בלב אוהב, אשר כל דבריו | `אַל-תְּבַהֵל עַל-פִּיךָ וְלִבְּךָ אַל-יְמַהֵר לְהוֹצִיא דָבָר לִפְנֵי הָאֱלֹהִים` (קהלת ה:א) | equivalent | מעט דברים לפני האל. |
| 17.3 | nb.t jmn jri̯.y =f ḫr(,t).ṱ =k sḏm =f j:ḏd.ṱ =k šzp =f w[d]n,ṱ =k | נסתרים: יעשה הוא את צרכך, ישמע את אשר תאמר, יקבל את הקרבתך. | `רְצוֹן-יְרֵאָיו יַעֲשֶׂה וְאֶת-שַׁוְעָתָם יִשְׁמַע וְיוֹשִׁיעֵם` (תהלים קמה:יט) | equivalent | האל עושה את רצון המתפלל ושומע; מוטיב משותף. |
| 17.4 | j:wꜣḥ mw ⟨n⟩ jt =k mw,t =k n,tj ḥtp m tꜣ jn(,t) mtrtw mw jri̯ ⸢m-di̯⸣.ꜣyt | נסוך מים לאביך ולאמך, הַנָּחִים בגיא־המתים; נכונים המים הנעשים אצל | `וְלֹא אָבָה לִשְׁתּוֹתָם וַיַּסֵּךְ אֹתָם לַיהוָה` (שמואל ב כג:טז) | equivalent | ניסוך מים |
| 17.4 | j:wꜣḥ mw ⟨n⟩ jt =k mw,t =k n,tj ḥtp m tꜣ jn(,t) mtrtw mw jri̯ ⸢m-di̯⸣.ꜣyt | נסוך מים לאביך ולאמך, הַנָּחִים בגיא־המתים; נכונים המים הנעשים אצל | `לֹא-אָכַלְתִּי בְאֹנִי מִמֶּנּוּ … וְלֹא-נָתַתִּי מִמֶּנּוּ לְמֵת` (דברים כו:יד) | divergence | התורה אוסרת לתת מן המעשר למת, ואני מצווה להשקות את המתים: הפולחן לאבות במצרים, שהמקרא מתרחק ממנו. |
| 17.6 | jri̯.y st n =k zꜣ =k my,tj jmi̯ =k hꜣd =k m swrj ḥ(n)q{n}(,t) bn | ייעשה זאת לך בנך כמו כן. אל תפריז בשתיית שֵׁכָר; לא | `אַל-תְּהִי בְסֹבְאֵי-יָיִן בְּזֹלְלֵי בָשָׂר לָמוֹ` (משלי כג:כ) | equivalent | אזהרת השתייה המופרזת; מוטיב משותף (ראו 17.7–17.10 ומשלי כג:29–35). |
| 17.7 | tw⟨t⟩ ḫrw{tw}? smy sn.nw pri̯ m rʾ =k nn rḫ =kwj ḏd =sw tw≡k hꜣi̯.y.tj ḥꜥ,t =k | תמים קול השמועה הפסולה היוצאת מפיך; אינך יודע שאמרת אותה. יורד אתה – גופך | `עֵינֶיךָ יִרְאוּ זָרוֹת וְלִבְּךָ יְדַבֵּר תַּהְפֻּכוֹת` (משלי כג:לג) | equivalent | דברי השיכור שאינו יודע מה הוא אומר |
| 17.7 | tw⟨t⟩ ḫrw{tw}? smy sn.nw pri̯ m rʾ =k nn rḫ =kwj ḏd =sw tw≡k hꜣi̯.y.tj ḥꜥ,t =k | תמים קול השמועה הפסולה היוצאת מפיך; אינך יודע שאמרת אותה. יורד אתה – גופך | `הִכּוּנִי בַל-חָלִיתִי הֲלָמוּנִי בַּל-יָדָעְתִּי` (משלי כג:לה) | equivalent | השיכור הנופל ואינו יודע. התמונה המצרית קרובה מאוד לשיר השיכור במשלי כג:29–35; מוטיב משותף. |
| 17.14 | smnḫ s,t.ṱ =k n,tj m tꜣ jn(,t) ⟨dwꜣ,t⟩ ḥꜣp(.t) ẖꜣ,t.ṱ =k | שפר את מקומך אשר בגיא־המתים, הַדּוּאַת המסתירה את גופתך; | `לְאַבְרָהָם לַאֲחֻזַּת קָבֶר` (בראשית כג:כ) | equivalent | הכנת הקבר בחיים |
| 17.14 | smnḫ s,t.ṱ =k n,tj m tꜣ jn(,t) ⟨dwꜣ,t⟩ ḥꜣp(.t) ẖꜣ,t.ṱ =k | שפר את מקומך אשר בגיא־המתים, הַדּוּאַת המסתירה את גופתך; | `לְאַבְרָהָם לַאֲחֻזַּת קָבֶר` (בראשית כג:כ) | divergence | בתנ"ך הקבר הוא אחוזה משפחתית ותו לא, ואילו כאן הוא "מקום" שיש לשפר ולצייד לחיי המת. |
| 17.16 | jꜣ{t}w⟨.pl⟩ ꜥꜣ⟨.pl⟩ ḥtp =k m-ẖnw šnꜥ =sn bw ḫpr | הזקנים הגדולים – תנוח בתוך חדרי־קבורתם. לא נהיה | `וַיִּשְׁכַּב דָּוִד עִם-אֲבֹתָיו וַיִּקָּבֵר בְּעִיר דָּוִד` (מלכים א ב:י) | equivalent | המנוחה עם האבות, ליד קבריהם; מוטיב משותף. |
