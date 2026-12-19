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

## AN 18.1–23.17 (Round 9 run 4, translator 3, part 2, 2026-12-18)

### Scope
AN 18.1–23.17: 109 entries, all complete (the placeholder is removed). The text: death's messenger; the maxims of the
opening repeated in B's wording (18.4–21.10 ≈ AD Dx+1.1–7.6); the crowd and the court; the akh; the wife in her
house; the angry superior and the district commander; then the epilogue – Khonshotep's reply ("everyone follows his
nature"), Any's answer (the bull, the lion, the horse, the dog, the monkey, the goose, the Nubian; the crooked stick),
the son's second objection ("man is the god's second"; wisdom is the god's gift), the father's last word (the infant
who "finds his mouth" and asks for bread). **No colophon**: pBoulaq 4 ends with 23.17, so the §14.5.1 colophon string
is not used. `translation--intro-AN.rtl.md` now describes the whole text.

### Sources consulted
AED-TEI (`data AN 18.1 23.17`), the witnesses (pDeM 1, pGuimet, pSaqqara, pChester Beatty V, oDeM, oGardiner 357),
the TLA's German (`tr`) after drafting.

### Decisions
- **The repeated passages** (18.4 = 15.1; 18.9–21.10 ≈ AD Dx+1.1–7.6): AD's Hebrew copied wherever the Egyptian agrees,
  each entry marked `[מקבילה: …]`, every difference of B named (e.g. 18.11 ꜣḫ.t `אחוזותיך` for D's ḫ.t; 20.9 B's jqꜣt
  "loss" against D's jqr "excellent"; 21.4 B `לנצח` against D `בכל יום`; 21.10 B *wšb n nb-ꜥnḫ* "answers to the Lord
  of Life" against D *šbn m ꜥnḫ 2.nw* "mixed with a second life" – one a corruption of the other).
- **AD aligned to B** after the TLA's reading: AD Dx+2.0/2.2 `"[אכן], | מה (זה)?" – בעל־ריבך חזק הוא` (jḫ closes the cry,
  as AN 18.17 "מה אעשה?"); AD Dx+4.1 rwj `הסתלקות` (AN 18.7, 20.1, 21.19, 22.7).
- **New words:** wšb (verb) `ענה` – the dialogue formula *jw wšb zẖꜣ.w X n jt=f / zꜣ=f* = `ואז ענה הסופר X לאביו / לבנו`
  (22.13, 22.17, 23.7, 23.11; `השיב` stays ꜥn's); ꜣḫ "the spirit of the dead" `אָח` (22.1–22.2, 23.11; formula
  exemption noted); ḥꜥwy `שֵׁבֶט` (20.10, the beating stick, [equivalent] Prov 10:13), šꜣbd `מטה`, tjwr `מטה` (a split
  to settle); mnḥ `נער`; jnw "nature" `טבע`; ꜥrq "cleverness" `תבונה`; ḫꜣnj "foolish" `טיפש`; ḥtꜣ `קרע`; ꜥšꜣ.t
  `המון`, mšꜥ `קהל`, ꜥḥꜥw `קהל` (two lemmas, one Hebrew: for review); bw-rḫ=j `מי־שאינני־מכיר`; Ḫꜣrw `החָארוּ`;
  kꜣjry.t `הקָּאִירִית` (`קוֹף` is gf's); twt (statues) `דמויות` (licensed); snq `היניקה`; šw.w "dry land" `ארץ צחיחה`
  (`יבשה` is šwi̯'s).
- **Sense splits recorded:** fꜣi̯ `הרים` (arms) / `נשא` (carry); šdi̯ `הוציא` / `גידול` / `קרא`; jṯꜣ `שלל` / `נטל`;
  mtrtw `נכון` / `ישר`; tjr `חריצות` / `עזות`; hꜣd `פלש` (18.6, as AM) / `הפריז` (17.6); bjꜣy.t `פלא` (D) / `אורקל` (B).
- **Gate workarounds (not bends):** 18.10 `במצוקה` (`בעוני` trips the Deut 26:14 `באוני` gate), 22.4 `היכן` (`איפה`
  is the oipe's), 22.10 `כְּרַע` vocalized (the prefix class reads `כרע` as כ+`רע`), `הִתְרוֹעֵעַ` vocalized.
- Two formula exemptions written in the entries: 19.4 (`m-jri̯` at the line end), 22.1 (ꜣḫ = the akh, not "better").

### Open decisions for the user
- 22.6 `ראשה. כל השלול – מוכן בבית` and 22.12–22.13 (the district commander's men) are obscure; translated with `?`.
- tjwr and šꜣbd both `מטה`; ꜥḥꜥw and mšꜥ both `קהל`: pick one each at the finalization.

### Progress log
- Drafted 18.1–23.17 (rough Hebrew first), then read `tr`, then wrote the entries; `fill`, `verify AN --strict`.
- Pass (a) fidelity: the TLA's speaker attribution in 23.15–23.16 adopted (son: "the infant wants only the breast";
  father: "he finds his mouth"); 21.12 `אחרי שהודיעו עליך`; 22.10 *sḫ.t* "blow" kept against the TLA's emendation.
- Pass (b) consistency: every 18–21 line checked against its AD counterpart (copied Hebrew, differences annotated);
  one read of AD + AN together: AD 2.0/2.2, 4.1 aligned; nḏnḏ, gmḥ, mḥ jb, ḫnms, mtr, rmṯ, wn.w, sbꜣ.yt consistent.
- Pass (c) Hebrew: read `translation-AN.rtl.md` 18–23; 19.6 `לא ייעשה הוא לאדון`, quotation marks of the dialogue.
- `verify AD AN --strict`: 0 problems; `build AD AN`; `check_bible_quotes.py` on all files: 0 problems.

### The text on its own terms (Any as a whole)
- A teaching for the ordinary official: house, wife, son, festival fees, neighbours, the district commander – the
  world of a temple scribe in New Kingdom Thebes (AD 2.2–2.7; AN 16.1–16.8, 22.10–22.13).
- Thrift and the turning year: the river changes course, "the rich man of last year is a vagrant this year"; bread
  stays, men pass (AD 7.2–7.6; AN 21.4–21.10).
- The mother's debt and the mother's god: double her bread, carry her as she carried you; her raised arms are heard
  (AD 6.3–7.1; AN 20.17–21.3).
- Office is not inherited but learned: "the office has no child"; the scribe's hand makes the official (AD 4.3–4.6;
  AN 20.4–20.7), and the son wishes he could "be brought to his father's place" (22.14).
- Speech: the belly is a storehouse wider than a granary, the heart its gatekeeper; the hard answer "stands under the
  stick", the sweet word is a "remedy" for an angry superior (AD 5.1–5.5; AN 20.8–20.11, 22.7–22.9).
- Personal piety: silent prayer, revenge left to the god ("give him to the god … you will see what the god does"),
  the god who judges the true man when his fate comes (AN 17.2–17.3, 20.11–20.12, 21.14–21.16).
- "The god of this land is the light in the sky, his images are on earth" (AN 20.16): a solar theology on the eve of
  Amarna.
- The dead are present: water for the parents, a tomb prepared in time, and the akh who steals cattle and troubles
  the household unless appeased (AN 17.4, 17.14, 22.1–22.3).
- The wife as mistress of her house: do not inspect her; "joy – when your hand is with hers" (AN 22.3–22.5).
- The epilogue's question – can teaching change nature? – answered with the trained animals, the foreigner who learns
  Egyptian and the crooked stick straightened (AN 22.14–23.17): a defence of education unique among the Instructions.

### Key parallels (Any as a whole)
- AN 16.13–16.16, the woman "from outside", deep water ↔ Prov 2:16, 5:3, 7:5–27, 23:27 (the strongest literary contact).
- AN 23.13–23.14, the crooked stick straightened ↔ [divergence] `מְעֻוָּת לֹא יוּכַל לִתְקֹן` (קהלת א:טו); [equivalent] Prov 22:15;
  the son's "nature" (22.14–22.15) ↔ Prov 22:6 and Jer 13:23.
- AN 21.14 revenge left to the god ↔ Prov 20:22 (and Amenemope 22.7).
- AN 20.10, 22.7–22.8, the soft answer and the stick ↔ Prov 15:1, 16:24 (`מַרְפֵּא`), 25:15, 10:13.
- AN 17.6–17.10, the drunkard ↔ Prov 23:20, 23:29–35.
- AD 6.3–7.1 / AN 20.17–21.3, the mother ↔ Ex 20:11 (this edition), Prov 23:22, Ex 22:22.
- AD 7.2 / AN 21.4, bread stays, men pass ↔ Qoh 1:4; AN 18.1–18.3 death's hour ↔ Qoh 9:12.
- AN 23.6, the Nubian taught Egyptian ↔ Dan 1:4; AN 23.1–23.4 the animals ↔ Isa 1:3, 11:7.
- AN 17.2 silent prayer ↔ 1 Sam 1:13.

### Lines shared with other texts
AN 18.4 = AN 15.1; AN 18.9–21.10 ≈ AD Dx+1.1–Dx+7.6 (all marked); AN 21.11 ≈ D x+7,7 (the join line); AN 21.16–21.20,
22.1–22.4 ≈ pDeM 1 x+8 and pGuimet 1–2 (noted); AN 20.17–20.19 ≈ pSaqqara 13–15.

### Proposals for the shared renderings
1. The dialogue formula `jw wšb zẖꜣ.w X n jt=f / n zꜣ=f zẖꜣ.w Y` = `ואז ענה הסופר X לאביו / לבנו, הסופר Y:`; wšb (verb)
   `עָנָה` (ꜥn keeps `הֵשִׁיב`).
2. ꜣḫ "spirit of the dead" `אָח` (vocalized), with the formula exemption when the ꜣḫ … r gate fires.
3. ḥꜥwy "beating stick" `שֵׁבֶט`; šꜣbd / tjwr `מַטֶּה` (one of them to move); mꜣw.t `מַקֵּל`.
4. jnw "nature" `טֶבַע`; ꜥrq `תְּבוּנָה`; ḫꜣnj `טִפֵּשׁ`; mnḥ `נַעַר`.
5. kꜣjry.t (a monkey) `קָאִירִית` (transliterated: `קוֹף` is gf's); Ḫꜣrw `חָארוּ`.
6. Gate refinements for the tool: the `באוני` gate should not fire on `בעוני`; the ḫnms trap's prefix class reads
   `כרע` ("kneel") as כ+`רע` (both handled here by other words / vocalization).

### Lessons for the guidelines
- Where one text survives in two keys (AD / AN), draft the earlier key with the later one's parallels in view: the TLA
  reads some cruces only in the fuller witness (AD 2.0/2.2 corrected from AN 18.17).

## Independent review (Round 9 run 4, reviewer 2)
AD Dx+1.1–7.6 and AN 13.x+1–23.17 read line by line against the base and checked for consistency across the run
(a script over `lexmap` for every content lemma). The drafts are faithful in tense, mood and negation; the fixes are
brackets (a restored stem left unmarked, or a restored sign marked), the run's settled words, and the two collisions.
36 `>` lines changed (AD 11, AN 25); the פירוק / הערות of each entry updated with it.

**Brackets**
- Restored stem, now bracketed: AD Dx+2.3 `גדור [לך]` ([n]), Dx+3.5 `[נוטלת]` (j[ṯꜣ]), Dx+5.5 `את [הנעים]` ([nḏ]m),
  Dx+7.6 `ל[מעמקים]` ([dw]ꜣ.t), Dx+4.4 `[ב]מעשים` ([m]); AN 14.12 `[תילחם]?` ([ꜥḥ]ꜣ), 14.16 `[תן]` (j[mm]), 15.8
  `[בלקיחה]` (j[ṯi̯]), 15.12 `[אחר]` ([kꜣy]), 15.14 `[תהיה]` ([wnn]), 15.15 `[התחנן] [אל]` (sn[mḥ], [n]), 15.16
  `[לגרום]` (r[ḏi̯.t]), 15.17 `[הנחשב]`, `[בשדה]` ([jp], [m] [sḫ],t), 22.19 `[קטנים]` ([šr]j); AN 15.1 gained its
  opening `[…]`.
- Restored sign or ending, bracket removed: AD Dx+4.4 `תכשל?` ([w]hꜣ), Dx+6.5 `והיא` (jw=[s]), Dx+6.6 `שתלומד` ([s]bꜣ);
  Dx+3.7 `[ה][התחברות]` → `[ההתחברות]` (pꜣy=k is not restored).
- AN 15.16 `mꜣw[ḏ] […] mꜣw[,t]`: two analyses of one written word (the `[…]` is their separator, not a loss) were
  translated twice (`מוט? […] מקל`): now `מוט?`, the alternative in the פירוק.

**Consistency (one Hebrew per lemma)**
- mnḫ (tla400110) `מצוין` → `מיטיב` (reviewer 1's ruling): AN 14.11, 15.1, 15.7, 18.4, 20.5, 22.4, 23.10 (NF 1 too); the
  noun mnḫ.t `מעלה` (which is jqr's) → `הטבה`: AN 22.3, 22.16. Section headings of 15.1 and 18.4 aligned.
- smnḫ (tla135360) AN 17.14 `שפר` → `שכלל` (AH 3,7).
- ꜣḫ.t / ḫ.t "property" (tla30750) AN 18.10, 18.11 `אחוזות` → `רכוש` (AD Dx+1.2, AN 19.5; the [מקבילה] note aligned).
- ṯꜣ.wt (tla174500) AD Dx+2.1 `החרמה` → `גזלה` (PH 10,3, 11,7).
- bjꜣy.t (tla54480) AD Dx+5.7 `בפלא` → `באורקל` (= AN 20.14, the parallel line; the sense split recorded at AN 20.14 is
  withdrawn: both lines speak of the god's answer in procession).
- nhꜣm (tla85580) AD Dx+4.1, AN 20.2 `צוהלים` → `מריעים` (NH 12,8, 14,2).
- ṯsj "commander" (tla177110) AN 19.6 `לאדון` → `למפקד` (PH 8,7; `אדון` is nb's).
- ꜥšꜣ.t (tla41020) AN 22.16 `המון` → `רוב` (PH 17,9; NH 14,4 aligned).

**Collisions settled**
- tjwr / šꜣbd: AN 22.8 šꜣbd `מטה` → `מקל` (AM 15.1 `המקל`); tjwr keeps `מטה` (23.14). The note of 23.14 aligned.
- ꜥḥꜥw / mšꜥ: AN 21.20 mšꜥ `קהל` → `צבא` (the corpus: SI R11, R22, MR E27); ꜥḥꜥw keeps `קהל` (23.10).

**Checked and kept**
- AN 18.9–21.10 against AD: every changed AD word has its AN counterpart changed with it (Dx+2.1 has none in B;
  Dx+5.7 ↔ 20.14; Dx+4.1 ↔ 20.2); the other differences are the Egyptian's (named in the [מקבילה] notes).
- wṯs AD/AN `הכריז` against NH `המפארת`, NF `ירים`: a sense split by object (heart / gods / crown), for the finalization.
- mḥ jb (AD Dx+2.5–2.6 `אל תמלא | [את לבך]`): AN 19.4–5 `אל | תבטח` (§14.3 mḥ jb `בטח`); AD keeps the literal "fill the
  heart" because the idiom is split across the line end (the base's break) – for the finalization.
- ḥm AD Dx+1.5, AN 18.15–16 `איש־השררה`: italic in AD, the TLA's "Autoritätsperson"; consistent.
- swgꜣ `השוטה` (AD Dx+1.4, AN 18.13): its own lemma; `שוטה` is now no other lemma's (PH's wḫꜣ is `כסיל`).

**For the coordinator**
- `build_parallels_index.py` not run (the index tables still show the old Hebrew of the changed lines). `build`,
  `verify AD AN --strict` (0 problems), `check_bible_quotes.py` on every touched file (0).

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (AD)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| Dx+2.3 | grg pr jri̯ n =k ḥsp,t jnḥ [n] =k bꜣndw m-ḥꜣ[,w] [t]ꜣy =k s,t skꜣ [dgꜣ] | לכונן בית: עשה לך גינה, גדור [לך] ערוגה מעבר לשדה־החריש שלך; [נטע] | `בְּנוּ בָתִּים וְשֵׁבוּ; וְנִטְעוּ גַנּוֹת וְאִכְלוּ אֶת פִּרְיָן` (ירמיהו כט:ה) | equivalent | בית, גינה ונטיעה כעצת יישוב; מוטיב משותף של חיי בית תקינים, בלי קשר ספרותי. ראו גם Dx+2.7 ("בנה לך בית"). |
| Dx+2.7 | dns{mn} =f m pr =k jqd{nw} n =k pr gmi̯ =[k] [jn,w] ⸢msdd⸣ [ḏrḏr]jtw | כבד הוא בביתך. בנה לך בית – תמצא [תוצרת]; שנא (להיות) [נכרי]. | `הָכֵן בַּחוּץ מְלַאכְתֶּךָ וְעַתְּדָהּ בַּשָּׂדֶה לָךְ אַחַר וּבָנִיתָ בֵיתֶךָ` (משלי כד:כז) | equivalent | עצת השדה והבית בספרות החכמה; מוטיב משותף. |
| Dx+3.3 | ḥꜣpw =f jmi̯ =k jri̯.t jw,tj ḥꜣ,tj =f jw ḏi̯.w n =k nṯr wn[,w] [jmi̯] =[k] [ḥm]si̯ j[w] ky ꜥḥꜥ jw =f m j[ꜣ]w | מסתירות אותו. אל תעשה עצמך כמי שאין לו לבב, כשנתן לך האל נכסים; [אל] [תשב] כשאחר עומד, והוא זקן | `מִפְּנֵי שֵׂיבָה תָּקוּם וְהָדַרְתָּ פְּנֵי זָקֵן` (ויקרא יט:לב) | equivalent | לקום לפני הזקן; כאן גם לפני הצעיר שנתעלה במשרה (Dx+3.4): הכבוד שייך לגיל ולמעמד גם יחד. |
| Dx+4.5 | [nb.t] […] […] jt mw,t ⸢zẖꜣ,w⸣ j:jri̯{.t} sr jw jt =(f) mw,t =f | [כל] […] […] אב, אם; הסופר – הוא הנעשה לשר, (אף) כשאביו ואמו | `חָזִיתָ אִישׁ מָהִיר בִּמְלַאכְתּוֹ לִפְנֵי-מְלָכִים יִתְיַצָּב` (משלי כב:כט) | divergence | המיומנות מעמידה אדם לפני מלכים; כאן הכתב הוא שעושה את האיש לשר, בלי תלות במוצאו. |
| Dx+5.2 | r(m)ṯ ḥr ns{,t} =f ḥr.y tw jri̯.y =k jq{t}⟨r⟩ jr ẖ,t wsḫ{t} sw r šnw,t mḏ{.ṱ} […] sw | אדם בגלל לשונו. הכן את עצמך, ותעשה כראוי. הנה בטן האדם – רחבה היא מאסם, עמוקה […] היא | `נֵר יְהוָה נִשְׁמַת אָדָם חֹפֵשׂ כָּל-חַדְרֵי-בָטֶן` (משלי כ:כז); `מַיִם עֲמֻקִּים עֵצָה בְלֶב-אִישׁ` (משלי כ:ה) | equivalent | הבטן כמקום הנסתר של מחשבות האדם; גם : עומק הלב כמים עמוקים (Dx+5.3, "מבאר"). מוטיב משותף. |
| Dx+5.4 | šdi̯ m stp nb{.t} ḏdḥ.w bjn r m(w)t =k mdw,t.pl ꜥšꜣ ꜥḥꜥ,w ḥ⟨w⟩ꜥ.w j:ḏd | הוצאה מכל מובחר; כלא את הרע עד מותך. הדברים רבים, ימי־החיים קצרים. אמור | `אַל-תְּבַהֵל עַל-פִּיךָ … עַל-כֵּן יִהְיוּ דְבָרֶיךָ מְעַטִּים` (קהלת ה:א) | equivalent | הדברים רבים והאדם צריך למעט; מוטיב משותף של עצת הדיבור. |
| Dx+5.5 | ⟨p⟩ꜣ [nḏ]m mri̯.w.tw =k wdn n nṯr zꜣw tw ḥr b,tw.ṱ =f jmi̯ =k nḏnḏ sšm,w.pl =f | את [הנעים] – ויאהבו אותך. הקרב לאל; הישמר מפני תועבתו; אל תשאל את צורות־התהלוכה שלו. | `תּוֹעֲבַת יְהוָה` (משלי יא:א) | equivalent | "תועבת האל" (§4.1: *bw.t* = `תּוֹעֵבָה`); המושג המצרי של איסור פולחני משותף לספר משלי. |
| Dx+6.3 | […] [j]:q(ꜣ)b [p]ꜣ ꜥq,w j:ḏi̯.w n =k [mw,t] =[k] […] | […] כפול את הלחם אשר נתנה לך [אמך], […] | `כַּבֵּד אֶת אָבִיךָ וְאֶת אִמֶּךָ לְמַעַן יַאֲרִכוּן יָמֶיךָ` (שמות כ:יא) | equivalent | חובת הבן לכבד ולכלכל את אמו; המצווה המצרית מנומקת בגמול (הלחם שנתנה – כפול), כמו "למען יאריכון ימיך". |
| Dx+6.3 | […] [j]:q(ꜣ)b [p]ꜣ ꜥq,w j:ḏi̯.w n =k [mw,t] =[k] […] | […] כפול את הלחם אשר נתנה לך [אמך], […] | `שְׁמַע לְאָבִיךָ זֶה יְלָדֶךָ וְאַל-תָּבוּז כִּי-זָקְנָה אִמֶּךָ` (משלי כג:כב) | equivalent | כבוד האם הזקנה; מוטיב משותף. |
| Dx+6.5 | m ꜣbd[.pl] =k jw =[s] [ḥr] [nḥb] =st [m]-rʾ-ꜥ mnd.du =st m ⸢rʾ⸣ =⸢k⸣ m tꜣ 3 [rnp,t] […] [___]w | חודשיך, והיא [רתמה] את עצמה שוב: שדיה בפיך שלוש [שנים] […] … | `וַתֵּינֶק אֶת-בְּנָהּ עַד-גָמְלָהּ אֹתוֹ` (שמואל א א:כג) | equivalent | ההנקה הממושכת עד הגמילה; בספרות היהודית המאוחרת (ספר מקבים ב, פרק ז, מחוץ לתנ"ך) האם מזכירה לבנה שהניקה אותו שלוש שנים – אותו מספר. מוטיב משותף של העולם העתיק. |
| Dx+7.1 | [mtw] =[st] [tm] fꜣi̯ ꜥ.wj.du =st m-ḏi̯.yt sw{ꜣ}ḏ{.tw} =sw ⟨tw⟩ n nṯr =st mtw =f sḏm j:ḏd =sw jmi̯ =k w(n)m.w jw k[y] | [ו][שלא] תרים את זרועותיה; אל תניח שתמסור אותך לאל, וישמע את אשר תאמר. אל תאכל כשאחר | `כִּי אִם צָעֹק יִצְעַק אֵלַי שָׁמֹעַ אֶשְׁמַע צַעֲקָתוֹ` (שמות כב:כב) | equivalent | החלש המתלונן אל האל, והאל שומע; כאן – האם, שהבן הזניח אותה. מוטיב משותף (ראו גם דברים כד:טו). |
| Dx+7.2 | [ꜥḥꜥ] [mtw] =[k] tm ꜣwi̯ n =f ḏr,t =k jr ꜥq,w sw dj rꜥ-nb r(m)ṯ pꜣ n,tj m ẖ,t.pl wꜥ zbi jw | [עומד], [ו]לא תושיט לו את ידך. הנה הלחם – כאן הוא בכל יום; בני האדם – הם אשר בדורות: אחד הולך, כש | `דּוֹר הֹלֵךְ וְדוֹר בָּא וְהָאָרֶץ לְעוֹלָם עֹמָדֶת` (קהלת א:ד) | equivalent | הדורות הולכים, ומשהו אחר נשאר (כאן הלחם, בקהלת הארץ). *zbi* "ללכת" הוא הפועל הטבעי, והניגוד "הולך / נשאר" משותף; מוטיב משותף, בלי תלות ספרותית ידועה. |
| Dx+7.3 | [ky] [ḥr] [mn] ꜥq,w n =f r? 2.nw pꜣ wsr n-ḏr snf [m] [qꜣ]~⸢rw~jw⸣ m tꜣ rnp,t m-jri̯ ꜣꜥf | [אחר] [נשאר]; הלחם – לו לעמית?; העשיר מאשתקד – [נווד] השנה. אל תאכל בגרגרנות; | `כִּי לֹא לְעוֹלָם חֹסֶן` (משלי כז:כד) | equivalent | העושר אינו קבוע; מוטיב משותף. |
| Dx+7.4 | [jw] =[k] [___].ṱ r ẖ,t =k bw rḫ r(m)ṯ pḥ,wj =f mj jw,tj ⸢pꜣy⸣ =k wn ḏi̯.w n =k ky nfr | [כש]אתה […] לבטנך. אין בני האדם יודעים את קצם; כמי שאין לו – (כך) נכסיך: ייתן לך אחר טוב. | `כִּי גַּם לֹא-יֵדַע הָאָדָם אֶת-עִתּוֹ` (קהלת ט:יב) | equivalent | האדם אינו יודע את קצו; מוטיב משותף. |
| Dx+7.6 | _ ḫpr.w m [dw]ꜣ,t bw ḫpr.w r(m)ṯ ⟨m⟩ wꜥ sḫr.w sw šbn m ꜥnḫ 2.nw jmm tw ḥr =[k] | … נהיה ל[מעמקים]. אין בני האדם נהיים לעניין אחד: מעורב הוא בחיים שניים?. תן את פניך | `עֵת לָלֶדֶת וְעֵת לָמוּת … עֵת לַעֲקוֹר נָטוּעַ` (קהלת ג:ב) | equivalent | חילוף הזמנים ועירוב הגורלות; מוטיב משותף. |

### Parallels index (AN)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 15.6 | bw wsr dns{mn} j jb jꜣ =tw (ḥr) mdwi̯ m-jri̯ tpj ⟨m⟩? rʾ […] ⟨jri̯⟩ ⟨tp-rʾ⟩ | מקום העושר. היה כבד־משקל בלבך כשמדברים; אל תשאף בפה […] לעשות אמרה | `חָזִיתָ אִישׁ אָץ בִּדְבָרָיו` (משלי כט:כ) | equivalent | המהיר בדבריו; עצת הכובד והמתינות בדיבור, מוטיב משותף. |
| 15.9 | jw ns{,t} =f (r) wḏꜣ r ḥḏ zꜣw tw r spi (n) sꜥḏꜣ r srj | תהיה לשונו שלמה מנזק. הישמר ממקרה של זיוף נגד שר | `שֹׁמֵר פִּיו וּלְשׁוֹנוֹ שֹׁמֵר מִצָּרוֹת נַפְשׁוֹ` (משלי כא:כג) | equivalent | הלשון השמורה שומרת את בעליה; מוטיב משותף. |
| 15.11 | sḏm =[w]? sḏm j:ḏd.ṱ =j gmi̯ =k ꜣḫ(,t) =w bꜥj =k sw jri̯.y =k | שמעו. שמע את אשר אֲנִי אומר – תמצא את המועיל שבהם; תבוז להם – תעשה | `שְׁמַע בְּנִי וְקַח אֲמָרָי וְיִרְבּוּ לְךָ שְׁנוֹת חַיִּים` (משלי ד:י) | equivalent | ציווי השמיעה לדברי האב עם הבטחת התועלת; הניסוח המצרי בלי "בני" (הבן אינו מוזכר בשורה). |
| 15.12 | jw,tj jmi̯ =k ḥr.y =k jw [kꜣy] m ẖ,t =⟨k⟩ jw =f (ḥr) ⟨pḥ⟩ jr =k | כמי שאיננו. אל תכין את עצמך נגד [אחר] בבטנך כשהוא תוקף אותך. | `אַל-תֹּאמַר אֲשַׁלְּמָה-רָע קַוֵּה לַיהוָה וְיֹשַׁע לָךְ` (משלי כ:כב) | equivalent | לא להשיב לתוקף; כאן הנימוק: הלקיחה בזעם – תועבת האל (15.13). |
| 15.13 | b,tw n nṯr jṯi̯ ⟨m⟩ ⟨ꜣd,w⟩ zꜣ[w] tw n =k jmi̯ =k jri̯ =f m-jri̯ swḏ | תועבת האל – הלקיחה בזעם. הישמר לך, אל תעשה אותה. אל תמסור | `תּוֹעֲבַת יְהוָה כָּל-גְּבַהּ-לֵב` (משלי טז:ה) | equivalent | נוסחת "תועבת האל" לחטא של מידות; [מקבילה: AM 13.16 `תועבת האל`]. |
| 15.16 | r r[ḏi̯.t] fꜣj =[f] [n] =[k] mꜣw[ḏ] […] mꜣw[,t] j:šm ⟨r⟩ n,t-ꜥ{.wj.du} rꜥ-nb | כדי [לגרום] שירים [לך] מוט?. לך על פי המנהג בכל יום, | — | — | [מקבילה: AD Dx+3.5] "לך על פי המנהג של כל יום" – אותו ביטוי (שם: `[של כל יום]`). |
| 15.17 | n,tj [jp] m {n}kꜣ~wꜣ~wj ⸢tj~rʾ⸣ [m] [sḫ],t m trj n skꜣ | [הנחשב] בעיני האחרים. היה חרוץ [בשדה] בעת החריש, | `מֵחֹרֶף עָצֵל לֹא-יַחֲרֹשׁ` (משלי כ:ד) | equivalent | החריש בעתו, ואם לא – אין קציר (15.18); מוטיב משותף של חכמת האיכר. |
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
| 17.14 | smnḫ s,t.ṱ =k n,tj m tꜣ jn(,t) ⟨dwꜣ,t⟩ ḥꜣp(.t) ẖꜣ,t.ṱ =k | שכלל את מקומך אשר בגיא־המתים, הַדּוּאַת המסתירה את גופתך; | `לְאַבְרָהָם לַאֲחֻזַּת קָבֶר` (בראשית כג:כ) | equivalent | הכנת הקבר בחיים |
| 17.14 | smnḫ s,t.ṱ =k n,tj m tꜣ jn(,t) ⟨dwꜣ,t⟩ ḥꜣp(.t) ẖꜣ,t.ṱ =k | שכלל את מקומך אשר בגיא־המתים, הַדּוּאַת המסתירה את גופתך; | `לְאַבְרָהָם לַאֲחֻזַּת קָבֶר` (בראשית כג:כ) | divergence | בתנ"ך הקבר הוא אחוזה משפחתית ותו לא, ואילו כאן הוא "מקום" שיש לשפר ולצייד לחיי המת. |
| 17.16 | jꜣ{t}w⟨.pl⟩ ꜥꜣ⟨.pl⟩ ḥtp =k m-ẖnw šnꜥ =sn bw ḫpr | הזקנים הגדולים – תנוח בתוך חדרי־קבורתם. לא נהיה | `וַיִּשְׁכַּב דָּוִד עִם-אֲבֹתָיו וַיִּקָּבֵר בְּעִיר דָּוִד` (מלכים א ב:י) | equivalent | המנוחה עם האבות, ליד קבריהם; מוטיב משותף. |
| 18.1 | jpw,t(j) j ṯꜣy =k gmi̯{.ṱ} =f ⟨tw⟩ grg.ṱ j~yꜣ bw srf =⟨f⟩ n =k ⟨r⟩-ḏd m =k jyi̯ | השליח, ליטול אותך – ימצא אותך מוכן. אכן, אין הוא נרגע בשבילך, לאמור: "הנה הבא | `כִּי גַּם לֹא יֵדַע הָאָדָם אֶת עִתּוֹ` (קהלת ט:יב) | equivalent | המוות בא בלי הודעה; מוטיב משותף. |
| 18.7 | rwj r r(m)ṯ rq.ꜣy{,t} m-jri̯ jri̯ =f n =k ⟨m⟩ jr,j ḫnms wꜥ mtrtw mꜣꜥj | הסתלקות מאדם עוין; אל תעשה אותו לך חבר. הִתְרוֹעֵעַ עם אחד נכון, אמיתי, | `אַל-תִּתְרַע אֶת-בַּעַל אָף` (משלי כב:כד) | equivalent | אל תתרועע עם איש כעס; מוטיב משותף (ובמוסר אמנמופה, AM 11.13). |
| 18.12 | ḏḏ.tj pꜣ šrj jni̯.tw =f m pꜣ ꜥꜣ mj ḏbꜣ jni̯ [bs]w? ꜥnḫ sbꜣ.y | נותנים את המעט – מובא הוא כגדול, כמתנה המביאה [תוצאה]?; יחיה המלומד | `מַתָּן אָדָם יַרְחִיב לוֹ וְלִפְנֵי גְדֹלִים יַנְחֶנּוּ` (משלי יח:טז) | equivalent | המתנה הקטנה המביאה תועלת גדולה; מוטיב משותף. |
| 18.14 | pri̯ dbḥ⟨.ṱ⟩ bw ḫpr z jw =f ꜥšꜣ nni̯ ḥsi̯[.tw] =k m z (n)? sḫr.w =f | תצא מבקש. אין איש מגיע (לכלום) כשהוא מרבה ברפיון; ישבחו אותך כאיש של עצתו. | `עַד-מָתַי עָצֵל תִּשְׁכָּב` (משלי ו:ט) | equivalent | העצל שאינו מגיע לכלום; מוטיב משותף. |
| 20.3 | rnmm =sn jw jb.pl =sn tw≡k nfr.ṱ nw n =k qn,w tw≡k wꜥ.wj.ṱ ={k} […] tw≡k ⟨m⟩ wꜥ.wj{.ṱ} =k gmi̯ =k mhꜣ,tjw.ṱ =k | בוכים הם כפי לבותיהם. טוב לך? – מביטים אליך הרבים; לבדך אתה? […] אתה בבדידותך – תמצא את משפחתך. | `טוֹב שָׁכֵן קָרוֹב מֵאָח רָחוֹק` (משלי כז:י) | equivalent | מי נמצא לצדך בעת צרה; מוטיב משותף (כאן להפך: בבדידות – המשפחה). |
| 20.6 | n (j)m(,j)-r(ʾ)-ḫtm(,t) wr.w.pl (ḥr) jp zẖꜣ,w ⟨m⟩? ḏr,t.ṱ =f jꜣ,tw nn-wn ⟨m⟩-dj =st šrj pꜣy =sn nmḥ | לממונה־על־החותם. הגדולים מחשיבים את הסופר (בעבור) ידו. המשרה – אין לה ולד; הדל שלהם – | `וַיֹּאמֶר מָה הָעֵרָבוֹן אֲשֶׁר אֶתֶּן-לָךְ וַתֹּאמֶר חֹתָמְךָ` (בראשית לח:יח) | cognate | `חוֹתָם` – מלת השאלה המצרית *ḫtm* (§4.2):  – החותם כסמל סמכות. |
| 20.9 | r(m)ṯ ḥr ns{,t} =f zꜣw tw jri̯.y =k jqꜣt jr ẖ,t r(m)ṯ wsḫ ⟨st⟩ r šnw.tj.pl jw =st mḥ.ṱ ⟨m⟩ wšb,t nb.t | אדם בגלל לשונו. הישמר, פן תעשה הפסד. הנה בטן האדם – רחבה היא משני אסמים, ומלאה בכל תשובה. | `מַיִם עֲמֻקִּים עֵצָה בְלֶב-אִישׁ` (משלי כ:ה) | equivalent | הבטן / הלב כמחסן עמוק של דברים; מוטיב משותף (ראו AD Dx+5.2). |
| 20.10 | j:jri̯.j =k stp tꜣ nfr j ḏd =sw? jw tꜣ b{w}j⟨n⟩ ḏdḥ.ṱ m ẖ,t.ṱ =k wšb,t nḫt.ṱ ꜥḥꜥ.ṱ ⟨ẖr⟩ ḥꜥwjy | תבחר את הטובה לאמרה, והרעה כלואה בבטנך. תשובה חזקה – עומדת תחת שבט. | `מַעֲנֶה-רַּךְ יָשִׁיב חֵמָה; וּדְבַר-עֶצֶב יַעֲלֶה-אָף` (משלי טו:א) | equivalent | התשובה הרכה מול הקשה |
| 20.10 | j:jri̯.j =k stp tꜣ nfr j ḏd =sw? jw tꜣ b{w}j⟨n⟩ ḏdḥ.ṱ m ẖ,t.ṱ =k wšb,t nḫt.ṱ ꜥḥꜥ.ṱ ⟨ẖr⟩ ḥꜥwjy | תבחר את הטובה לאמרה, והרעה כלואה בבטנך. תשובה חזקה – עומדת תחת שבט. | `וְשֵׁבֶט לְגֵו חֲסַר-לֵב` (משלי י:יג) | equivalent | השבט לגב מי שמדבר בלי לב. *ḥꜥwy* – `שֵׁבֶט`, המלה הטבעית למקל ההכאה; תיוג |
| 20.10 | j:jri̯.j =k stp tꜣ nfr j ḏd =sw? jw tꜣ b{w}j⟨n⟩ ḏdḥ.ṱ m ẖ,t.ṱ =k wšb,t nḫt.ṱ ꜥḥꜥ.ṱ ⟨ẖr⟩ ḥꜥwjy | תבחר את הטובה לאמרה, והרעה כלואה בבטנך. תשובה חזקה – עומדת תחת שבט. | `וְשֵׁבֶט לְגֵו חֲסַר-לֵב` (משלי י:יג) | equivalent |  |
| 20.12 | pꜣ nṯr (ḥr) wpi̯ pꜣ mꜣꜥ,ṱ jw pꜣy =f šꜣy,t jwi̯ ⟨r⟩ jṯꜣy =f wdn ⟨n⟩ nṯr =kwj zꜣw tw r | האל – שופט הוא את האמיתי, כשגורלו בא ליטול אותו. הקרב לאלך, הישמר מ | `אֶת-הַצַּדִּיק וְאֶת-הָרָשָׁע יִשְׁפֹּט הָאֱלֹהִים` (קהלת ג:יז) | equivalent | האל שופט ברגע הקץ; מוטיב משותף. |
| 20.16 | pꜣ n,tj (ḥr) sꜥꜣi̯{srj} =⟨f⟩ jr nṯr tꜣ pn pꜣ šw ⟨m⟩ ḥr(,t) jw nꜣy =f tjtwy ḥr-tp tꜣ ḏḏ.tj sntrj | את המגדל אותו. הנה אל הארץ הזאת – האור שבשמים, ודמויותיו על הארץ; נותנים קטורת | `וַיִּבְרָא אֱלֹהִים אֶת-הָאָדָם בְּצַלְמוֹ` (בראשית א:כז) | divergence | במקרא האדם הוא "צלם" האל; כאן הפסלים במקדשים הם "דמויותיו" על הארץ, והקטורת היא מזונם. *twt* = `דְּמוּת` (§4.4, מורשה). |
| 20.17 | m kꜣy =st m-mn(,t) ⟨r⟩ sꜣrd nb{t}-ḫꜥ j:q(ꜣ)b pꜣ ꜥq j:ḏi̯ ={j} n =k mw,t =k fꜣj sw mj fꜣj =sw | כמזונן בכל יום, לחזק את אדון־ההופעות. כפול את הלחם אשר נתנה לך אמך; שא אותה כפי שנשאה אותך. | `כַּבֵּד אֶת אָבִיךָ וְאֶת אִמֶּךָ לְמַעַן יַאֲרִכוּן יָמֶיךָ` (שמות כ:יא) | equivalent | ראו AD Dx+6.3. |
| 20.19 | sw m-rʾ-ꜥ mndjdj =st m rʾ =k m 3 rnp,t jw =⟨st⟩ r(w)d.ṱ f{ꜣn}⟨t⟩ ḥs =k bw f{ꜣn}⟨t⟩ jb =⟨st⟩ (r)-ḏd jri̯.y =j | את עצמה שוב: שדיה בפיך שלוש שנים, כשהיא מתמידה; נגעלה צואתך – לא נגעל לבה, לאמור: "אעשה | `וַתֵּינֶק אֶת-בְּנָהּ עַד-גָמְלָהּ אֹתוֹ` (שמואל א א:כג) | equivalent | ראו AD Dx+6.5. |
| 21.3 | mtw =st tm fꜣj ꜥ.wj.du =st n pꜣ nṯr mtw =f sḏm sbḥ =st jmi̯ =k w(n)m ꜥq,w | ושלא תרים את זרועותיה אל האל, וישמע את צעקתה. אל תאכל לחם | `כִּי אִם צָעֹק יִצְעַק אֵלַי שָׁמֹעַ אֶשְׁמַע צַעֲקָתוֹ` (שמות כב:כב) | equivalent | ראו AD Dx+7.1; כאן "צעקתה" כמו במקרא. |
| 21.4 | jw kꜣy ꜥḥꜥ mtw =k tm jꜣwi̯ n =f ḏr,t.ṱ =k ⟨j⟩r pꜣ ꜥq,w sw d(j) r-(n)ḥḥ jw r(m)ṯ | כשאחר עומד, ולא תושיט לו את ידך. הנה הלחם – כאן הוא לנצח, ובני האדם – | `דּוֹר הֹלֵךְ וְדוֹר בָּא וְהָאָרֶץ לְעוֹלָם עֹמָדֶת` (קהלת א:ד) | equivalent | ראו AD Dx+7.2. |
| 21.7 | r mḥ ẖ,t =k jw bw rḫ ⟨pḥ.wj⟩ =k (m)-my,tj? my,tj? jyꜣj pꜣy =k wn ḏi̯ ={j} n =k kꜣy nfr | למלא את בטנך, כשאינך יודע את קצך; כמו כן – כבא הם נכסיך; ייתן לך אחר טוב. | `כִּי גַּם לֹא יֵדַע הָאָדָם אֶת עִתּוֹ` (קהלת ט:יב) | equivalent | ראו AD Dx+7.4. |
| 21.9 | ꜥꜣ.wy ḫpr m šw,w wḏb,y ḫpr m dwꜣ,wwt bw ḫpr r(m)ṯ ⟨m⟩ wꜥ | הגדולים נהיו לארץ צחיחה, הגדות נהיו למעמקים. אין בני האדם נהיים ל(עניין) אחד: | `יָשֵׂם מִדְבָּר לַאֲגַם-מַיִם` (תהלים קז:לה) | equivalent | הפיכת המים ליבשה ולהפך; במקרא – מעשה האל, כאן – מהלך הנהר. מוטיב משותף. |
| 21.12 | r(m)ṯ m pr ={k} =⟨f⟩ ꜥq =k jw =k smy.ṱ wnn =f (ḥr) ḏd n =k jꜣtw.ṱ m rʾ =f jw =k pw~ṯꜣ.ṱ | אצל אדם בביתו; תיכנס אחרי שהודיעו עליך. יאמר לך: "מהולל!" בפיו, כשאתה נלעג | `בְּפִיו שָׁלוֹם אֶת-רֵעֵהוּ יְדַבֵּר וּבְקִרְבּוֹ יָשִׂים אָרְבּוֹ` (ירמיהו ט:ז) | equivalent | שלום בפה ולעג בלב; מוטיב משותף. |
| 21.14 | ⟨m-jri̯⟩ sḫsḫ ⟨r⟩ pḥww pꜣ ⟨pḥ⟩ tw jmm sw n pꜣ nṯr wḥꜣm =k sw m-mn,t n pꜣ nṯr | אל תחיש לתקוף את התוקף אותך: תן אותו לאל; חזור עליו בכל יום לאל, | `אַל-תֹּאמַר אֲשַׁלְּמָה-רָע; קַוֵּה לַיהוָה וְיֹשַׁע לָךְ` (משלי כ:כב); `לִי נָקָם וְשִׁלֵּם` (דברים לב:לה) | equivalent | אל תנקום, השאר זאת לאל; אותה עצה בדיוק, מוטיב משותף (ובמוסר אמנמופה, AM 22.7: `שב לך בזרועות האל`). גם . |
| 22.3 | (ḥr) ḏi̯.t ẖny m pr ={f} jw ḥꜣ,ty⟨.pl⟩ (ḥr)? tjmḥ st (ḥr) nḥi̯.ṱ =f r-ḏr,ww m-rʾ-ꜥ jmi̯ =k r(w)d z(,t)-ḥm,t m pr =st jw =k rḫ.ṱ mnḫ(,t) =sw | מהומה בבית, הלבבות מתפלגים, ומבקשים אותו כולם גם כן. אל תפקח על אשה בביתה, כשאתה יודע את הטבתה. | `בָּטַח בָּהּ לֵב בַּעְלָהּ; וְשָׁלָל לֹא יֶחְסָר` (משלי לא:יא) | equivalent | האשה המוכשרת שבעלה סומך עליה; מוטיב משותף. |
| 22.6 | ḥꜣwt,tj m-rʾ-ꜥ jṯꜣy nb{.t} grg m pr smn ḥꜣ,ty ꜣs jmi̯ =⸢k⸣ šm m-sꜣ z(,t)-ḥm,t m-ḏi̯.ꜣyt ṯꜣy =st […] ṯꜣy =st ⟨n⟩ | ראשה. כל השלול – מוכן בבית. קבע את הלבב הממהר. אל תלך אחרי אשה; אל תניח שתיטול […] תיטול | `הוֹלֵךְ אַחֲרֶיהָ פִּתְאֹם: כְּשׁוֹר אֶל-טֶבַח יָבֹא` (משלי ז:כב) | equivalent | ההולך אחרי האשה; מוטיב משותף (ראו 16.13–16.17). |
| 22.7 | ḥꜣ,tj =k jmi̯ =k wšb n ḥr(,j) qnd jmm jri̯.y =tw n =f m rwj j:ḏd pꜣ nḏm jw =f (ḥr) ḏd pꜣ dḥꜣj pẖr(,t) sḥtp | את לבבך. אל תענה לממונה כועס; תן שיפעלו למענו בהסתלקות. אמור את הנעים כשהוא אומר את ה… – תרופה המרצה | `צוּף-דְּבַשׁ אִמְרֵי-נֹעַם; מָתוֹק לַנֶּפֶשׁ וּמַרְפֵּא לָעָצֶם` (משלי טז:כד) | equivalent | הדבר הנעים כתרופה ("מַרְפֵּא") |
| 22.7 | ḥꜣ,tj =k jmi̯ =k wšb n ḥr(,j) qnd jmm jri̯.y =tw n =f m rwj j:ḏd pꜣ nḏm jw =f (ḥr) ḏd pꜣ dḥꜣj pẖr(,t) sḥtp | את לבבך. אל תענה לממונה כועס; תן שיפעלו למענו בהסתלקות. אמור את הנעים כשהוא אומר את ה… – תרופה המרצה | `מַעֲנֶה-רַּךְ יָשִׁיב חֵמָה` (משלי טו:א) | equivalent | התשובה הרכה לכועס |
| 22.7 | ḥꜣ,tj =k jmi̯ =k wšb n ḥr(,j) qnd jmm jri̯.y =tw n =f m rwj j:ḏd pꜣ nḏm jw =f (ḥr) ḏd pꜣ dḥꜣj pẖr(,t) sḥtp | את לבבך. אל תענה לממונה כועס; תן שיפעלו למענו בהסתלקות. אמור את הנעים כשהוא אומר את ה… – תרופה המרצה | `בְּאֹרֶךְ אַפַּיִם יְפֻתֶּה קָצִין` (משלי כה:טו) | equivalent | השר הכועס מתפתה בסבלנות. |
| 22.15 | z-nb{.t} r jnw =f mntwk z pw m-rʾ-pw qꜣj nꜣy =f ꜣb,w jw mdw,t =f nb.t stp zꜣ (ḥr) jp bjn m-ḥꜥ,t =f j:ḏd =f ḫnw | כל אדם לפי טבעו. אתה – "איש הוא!", או "רמות משאלותיו!", וכל דבריו מובחרים; הבן מחשב רע מעצמו, אומר הוא פתגם | `חֲנֹךְ לַנַּעַר עַל-פִּי דַרְכּוֹ גַּם כִּי-יַזְקִין לֹא-יָסוּר מִמֶּנָּה` (משלי כב:ו) | equivalent | החינוך לפי טבע הנער |
| 22.15 | z-nb{.t} r jnw =f mntwk z pw m-rʾ-pw qꜣj nꜣy =f ꜣb,w jw mdw,t =f nb.t stp zꜣ (ḥr) jp bjn m-ḥꜥ,t =f j:ḏd =f ḫnw | כל אדם לפי טבעו. אתה – "איש הוא!", או "רמות משאלותיו!", וכל דבריו מובחרים; הבן מחשב רע מעצמו, אומר הוא פתגם | `הֲיַהֲפֹךְ כּוּשִׁי עוֹרוֹ וְנָמֵר חֲבַרְבֻּרֹתָיו` (ירמיהו יג:כג) | divergence | כאן הבן טוען שהטבע אינו ניתן לשינוי, ומשלי – שהחינוך קובע לכל החיים. ראו גם  – הטבע שאינו משתנה. |
| 22.18 | ⟨n⟩ zꜣ =f zẖꜣ,w Ḫnsw-ḥtp m-jri̯ mḥ jb =k ⟨m⟩ nꜣy spi.y whꜣy zꜣw tw jri̯.y =k n =k nꜣy =k sbḥy st gꜣ~wꜣ~šw | לבנו, הסופר חוֹנְסוּ־חֹתֶפּ: "אל תבטח במעשים הכושלים האלה. הישמר מלעשות לך את צעקותיך – עקומות הן | `מְעֻוָּת לֹא יוּכַל לִתְקֹן` (קהלת א:טו) | divergence | קהלת: העקום לא ייתקן; אני: הטענות "העקומות" של הבן ייושרו, כמו העץ העקום (23.13–23.14). |
| 23.1 | ꜥḥꜣ.w smꜣm ⟨m⟩ tꜣ mḏ,t ḫm =f ḫꜣꜥ bꜣy dḫ{.t} =f bjꜣ,t.ṱ =f smn =f sbꜣ,yt.ṱ =f | הלוחם, ההורג בדיר – אינו יודע לעזוב את הזירה; משיל הוא את התנהגותו, מקבע את מוסרו, | `יָדַע שׁוֹר קֹנֵהוּ וַחֲמוֹר אֵבוּס בְּעָלָיו` (ישעיהו א:ג) | equivalent | השור והחמור "יודעים" את בעליהם; גם בישעיהו החיות לומדות טוב מן האדם. מוטיב משותף. |
| 23.2 | sw m jꜣrw n ⟨wšꜣ⟩ pꜣ mꜣj ḥs(ꜣ) ḫꜣꜥ =f m {r}⟨n⟩šny =f snj =f ꜥꜣ | והוא במראה בהמת־פיטום. האריה הפרא – עוזב את רוגזו, נדמה הוא לחמור | `וְאַרְיֵה כַּבָּקָר יֹאכַל-תֶּבֶן` (ישעיהו יא:ז) | equivalent | האריה שנעשה כבהמת בית; בישעיהו – חזון אחרית הימים, כאן – אילוף. |
| 23.2 | sw m jꜣrw n ⟨wšꜣ⟩ pꜣ mꜣj ḥs(ꜣ) ḫꜣꜥ =f m {r}⟨n⟩šny =f snj =f ꜥꜣ | והוא במראה בהמת־פיטום. האריה הפרא – עוזב את רוגזו, נדמה הוא לחמור | `וְאַרְיֵה כַּבָּקָר יֹאכַל-תֶּבֶן` (ישעיהו יא:ז) | divergence |  |
| 23.6 | mdw,t r(m)ṯ n Km,t Ḫꜣrw ḫꜣs,ty nb.t my,tj j:ḏd ={j} jri̯.y =j m jꜣ,tw nb.t sḏm =k | את דברי בני האדם של כֵּמֶת, את החָארוּ, כל בן־ארצות־החוץ כמו כן. אמור: "אעשה כל משרה", ותשמע, | `וּלְלַמְּדָם סֵפֶר וּלְשׁוֹן כַּשְׂדִּים` (דניאל א:ד) | equivalent | הנערים הזרים לומדים את לשון הממלכה וכתבה; מוטיב משותף של חינוך הזר בחצר. |
| 23.9 | n nṯr pꜣy =sn n,t-ꜥ sḏm z ẖri wšb,t.ṱ =f ⟨jn⟩ rḫ wꜥ sn,nw =f ḫpr ꜥšꜣ,t m wnḏw.w nb{.t} ⟨jn⟩ rḫ wꜥ | של האל: מנהגם – לשמוע איש בתשובתו. היודע אחד את עמיתו? נהיה ההמון לכל הקבוצות; היודע אחד | `וַתְּחַסְּרֵהוּ מְּעַט מֵאֱלֹהִים` (תהלים ח:ו) | equivalent | האדם "שני לאל" (23.8–23.9); מוטיב משותף של מעמד האדם. |
| 23.13 | pꜣ ḫt gꜣ~wꜣ~šw ḫꜣꜥ m sḫ,t jw ḥ(w)i̯ =f ⟨n⟩ šw ḫꜣb(,t) jni̯ n =f sw pꜣ ḥmꜣm jri̯.y =f | העץ העקום, העזוב בשדה, כשמשליכים אותו לשמש ולצל – מביא אותו האומן, ו | `מְעֻוָּת לֹא יוּכַל לִתְקֹן` (קהלת א:טו) | divergence | העקום אינו ניתן לתיקון; אני – האומן מיישר את העץ העקום. המשל המצרי עונה הפוך לקהלת. |
| 23.13 | pꜣ ḫt gꜣ~wꜣ~šw ḫꜣꜥ m sḫ,t jw ḥ(w)i̯ =f ⟨n⟩ šw ḫꜣb(,t) jni̯ n =f sw pꜣ ḥmꜣm jri̯.y =f | העץ העקום, העזוב בשדה, כשמשליכים אותו לשמש ולצל – מביא אותו האומן, ו | `אִוֶּלֶת קְשׁוּרָה בְלֶב-נָעַר; שֵׁבֶט מוּסָר יַרְחִיקֶנָּה מִמֶּנּוּ` (משלי כב:טו) | equivalent | החינוך גובר על טבע הנער; מוטיב משותף. |
| 23.16 | pꜣ nḫn n,tj m qnj m mw,t =f jw ḥꜣ,tj =f pw snq =f ptrj ḫr =f gmi̯ =f rʾ =f | התינוק אשר בחיק אמו – משאלת לבבו היא היניקה". "ראה", אומר הוא, "מוצא הוא את פיו | `כְּגָמֻל עֲלֵי אִמּוֹ` (תהלים קלא:ב) | equivalent | התינוק על אמו |
| 23.16 | pꜣ nḫn n,tj m qnj m mw,t =f jw ḥꜣ,tj =f pw snq =f ptrj ḫr =f gmi̯ =f rʾ =f | התינוק אשר בחיק אמו – משאלת לבבו היא היניקה". "ראה", אומר הוא, "מוצא הוא את פיו | `גְּמוּלֵי מֵחָלָב עַתִּיקֵי מִשָּׁדָיִם` (ישעיהו כח:ט) | equivalent | הגמול מן החלב כמי שמוכן ללמוד. מוטיב משותף. |
