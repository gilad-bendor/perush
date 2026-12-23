# Project 14: Neferti (`נבואת נפרתי`; the Egyptian has no word "prophecy")

## Scope (Round 9 run 4, 2026-11-16)
The whole text of "Neferti" on its main witness pPetersburg 1116B verso (18th dynasty, c. 1420 BCE; composed under
Amenemhat I, c. 1940 BCE), KEY `NF`, 71 lines: King Snefru summons a lector-priest to entertain him; Neferti foretells a
land in chaos – the sun veiled, the river dry, Asiatics in the Delta, a son as an enemy – and a king from the south,
Ameny, who will restore Maat. Labels: `renderings.md` §14.1.

## Base text
AED-TEI (TLA 2018, CC BY-SA 4.0): `../../sources/AED-TEI/Neferti--pPetersburg-1116B/` (SSUM6V6CCVGJLB2DIIB5DQ4I6U). The
many New Kingdom ostraca and writing boards are not in this run (recorded in the AED README). Rank 3: `tr NF` after
drafting.

## What to look for
- The frame: a king asks for "fine words, choice speeches" – a court entertainment, like Westcar (`5-פפירוס-וסטקר/`).
- The chaos: "I show you the land in calamity; what had not happened has happened" – Isa 19:1–15 (the oracle on
  Egypt: the Nile dries, brother against brother, Isa 19:2, 5–7), Mic 7:6, Amos 8:9, Joel 3:4.
- The saviour king "Ameny, the son of a woman of Ta-Seti", who unites the two crowns: Isa 11:1–9, 9:5–6 – the gates
  keep `משיח` and the root ישע out of the lines: the apparatus compares.
- The "vaticinium ex eventu": the text was written to praise Amenemhat I (say so plainly in the intro).

## NF 1–71 (Round 9 run 4, translator 2, 2026-11-16)

### Scope
All 71 lines of pPetersburg 1116B verso: the frame at Snefru's court (1–19), Neferti's lament for the land (20–57),
the king from the south, Ameny (57–70), the colophon (71). The only real lacuna is the end of 71 (and small
restorations). **Base peculiarity:** in about twenty lines the TLA gives two analyses of one written stretch, and the
tool prints the switch between them as `[…]` (e.g. NF 33 `ḫpr […] r ḫpr`, 23 `šꜣ.t.pl =f […] šꜣ.t.pl =f`); these are
not lacunae (cf. `renderings.md` §1 on Amenemope's `/`): each stretch is translated once, both analyses in the פירוק.
The file header and the intro say so.

### Sources consulted
`data NF`, `tr NF` (read after drafting the frame, then used line by line for the doubled analyses), `lexmap` / `lex`
/ `grep --all`; WE (the lector priest), SI (the Walls of the Ruler, Tjemehu, Ta-Seti), KP (the shared chaos words).

### Decisions
- Title in the clean text and the file: `דברי נפרתי`; the root נבא kept out (sr = `הִגִּיד מֵרֹאשׁ`, NF 26); the intro
  says plainly that the "prophecy" was written after the event to legitimate Amenemhat I.
- Names: `סְנֶפְרוּ`, `נֶפֶרְתִּי`, `בָּאסְטֶת` [2026-12-23; was `בַּסְטֶת`], `אָמֵנִי`, `הָעַאמוּ`, `הַסֶּטִיּוּ`, Ḥqꜣ-ꜥnḏ `חֶקָא־עַנְגֶ׳` (the Heliopolitan nome),
  Tꜣ-sty `תָּא־סֶטִי` (SI), Ḫn-nḫn `חֶן־נֶחֶן`, Tjmḥw `הַתְּמֶחוּ` (SI R12), jꜥrꜥ.t `אוּרֵאוּס` (AM), Jtn `אָטוֹן`.
- Corpus terms: ẖry-ḥb `הַכּוֹהֵן־הַקּוֹרֵא` (WE's spelling); ḫtmw `נושא־החותם` (licensed, ḫtm); gstj `קֶסֶת` [cognate];
  jtrw `יְאֹר` [cognate] (26, 35); jp.t `אֵיפָה` [cognate] (51); pr-ꜥꜣ `פַּרְעֹה` (2, the palace); nḏs `איש פשוט`; sꜣꜣ
  `חכם` (licensed, 6); rḫ-ḫ.t `יודע־דבר`; ḫnms `רֵעַ` ★; mꜣꜥ.t / jsf.t `אמת` / `עוול` (68–69); sbj `מרד`; qd `בנה`;
  smꜣm `הרג`; ẖr.t-nṯr `חלקת־האל`; sꜣ-ꜥ `חֲלַשׁ־זְרוֹעַ`; ḫpr.t `הַנִּהְיֶה`; nt "flood" `שטף` (`מבול` never).
- The chaos words aligned with KP: mn.t `מכאוב`, ḥḏi̯ `חרב` / `חורבן`, shꜣ `מבוכה`, ḫsf `דחה` (28), ptḫ `השליך` /
  `הושפל`, jmj.w-ḥꜣ.t `הראשונים`, sḫr "affairs" `עניין`, grg "found" `השתית`, ḏrḏr `נכרי`, rwtj `מבחוץ` (§14.3).
- nḥm: `הִצִּיל` in 19 (in the old sense "snatch", Gen 31:9) but `נטל` in 47, where "they will save a man's property"
  would invert the sense – a split, recorded.
- rḏi̯ n=k "I show you" (38, 44, 47, 54, 55) = `אציג לפניך`, not `אתן לך` (which would sound like Gen 13:15).
- ngꜣ (33) `נפרץ` (the root בקע is gated); sbṯ "laugh" `צחק` (licensed, 41); ḏfꜣw `מחיה` (NH); psd "shine" `הזהיר`.
- The colophon (71) `בא הוא, [בנחת],` – §14.5.4 without `בטוב` (no nfr), m-[ḥt]p partly restored.

### Open decisions for the user
- The doubled-analysis `[…]` (≈ 20 lines): translated once and the `[…]` dropped from the Hebrew; if the lead prefers
  to keep a mark, `/` would be the corpus's sign (§1).
- 20 "silence is irrigation" and 21 `כדבר־מורא` (stryt): the TLA's "??".
- 55 `יחיו בחלקת־האל` (life in the necropolis): literal.

### Progress log
- Drafted 1–71; `fill`, `verify`: gate hit `נבקע` (33) → `נפרץ`; quotes fixed (Prov 14:13, 29:2 with maqaf and plene,
  Isa 16:5 cut to the quoted half). Pass (a): brackets (8 `[הוד]`, 16 `[הכוהן־הקורא]`, 59 `[הכתר] הלבן`, 69 `[העוול]`,
  71); pass (b): the repeated frame lines 5 / 12, 7–8 / 13–14, 38 / 54 (each differing exactly where the Egyptian does),
  31 = 45 `כל טוב חלף`; pass (c): the clean text read. `verify NF --strict` 0, quotes 0, `build NF`.

### The text on its own terms
- 1–16: the court frame: a king bored, officials prostrate "on their bellies", the king himself writing down the words.
- 14–15: "What has happened, or what will happen?" – "What will happen! Today has already come about."
- 20, 38: the speaker addresses his heart; the proverb reversed: "the hearer is deaf, the silent one is first".
- 24–25, 51–53: the sun (Aten) clothed in cloud, Re separated from mankind, shining like the moon.
- 26–28: the Nile crossed on foot; the south wind against the north wind – the world's order inverted.
- 29–33, 66–67: the Asiatics "nesting" in the Delta; the "Walls of the Ruler" built – a fact the hearer knew.
- 39–49: the inverted society: laughter at pain, no mourning, son as enemy, the poor rich, the great begging.
- 50–51: the large oipe of the tax collector: unjust measuring as a sign of chaos.
- 57: Heliopolis, "the birthplace of every god", is gone – the centre of the world lost.
- 58–68: the saviour king of humble birth ("son of a woman of Ta-Seti"), who unites the crowns and brings Maat back.
- 70–71: the wise man of the future will pour water for Neferti when he sees it come true.

### Key parallels
- 26: [equivalent] Isa 19:5 – the river dried (the oracle on Egypt); 44: Isa 19:2 and Mic 7:6 – brother against brother.
- 24, 53: [equivalent] Amos 8:9, Joel 3:4, Isa 50:3 – the darkened sun, the heavens clothed in blackness.
- 58: [equivalent] Isa 9:5, 11:1 – the coming king of modest origin (`משיח` / ישע out of the lines).
- 51: [cognate] Deut 25:15 `אֵיפָה` – the loanword and the unjust measure.
- 19: [equivalent] Gen 31:9 – `הִצִּיל` "to snatch away".
- 67: [equivalent] Gen 12:10 – Asiatics coming down to Egypt for water and food.

### Lines shared with other texts
- The colophon (71) with AH / KH / NH (shortened as the Egyptian is). The chaos vocabulary with KP.

### Proposals for the shared renderings
1. The doubled-analysis gap: the tool should print ` / ` (as for Amenemope) for NF's multi-word double analyses; until
   then `[…]` inside a repeated stretch is not a lacuna (a tool item for the finalization).
2. rḏi̯ n=k "I show you" = `אציג לפניך` (Neferti, Ipuwer, any "I show you the land" text).
3. Names: `חֶקָא־עַנְגֶ׳`, `חֶן־נֶחֶן`, `אָמֵנִי` (§14.2), `הַתְּמֶחוּ`; jꜥrꜥ.t `אוּרֵאוּס`; ḫtmw `נושא־החותם`.
4. nḥm: `הציל` (deliver, snatch) / `נטל` (take property) – a split for the finalization.
5. shꜣ `מבוכה` / `נבוך`; mn.t `מכאוב`; ḏfꜣw `מחיה`; nt "flood" `שטף`.

## Independent review (Round 9 run 4, reviewer 2)
NF 1–71 read line by line against the base and checked for consistency across the run. A careful draft: no negation,
tense or person error. The base's `[…]` between two words is mostly the TLA's double analysis (§14.5.5), not a loss; the
translator rightly rendered one analysis there. 4 `>` lines changed.

**Brackets**
- 51 `[wb]n=f`: the stem mostly restored – `זורח הוא` → `[זורח] הוא`.
- 59 `H̱n-[nḫn]` → `חֶן־[נֶחֶן]`; `[ḥḏ],t` (one word, "the White Crown") `[הכתר] הלבן` → `[הכתר הלבן]`.

**Consistency**
- mnḫ (tla400110) 1 `המלך המצוין` → `המלך המיטיב` (reviewer 1's ruling: mnḫ `מיטיב`, KG/PH; AN aligned too).
- jmj.w-ḥꜣ.t "the ancestors" (tla500051) 54 `הראשונים` → `הקדמונים` (PH 5,3; KP R3 aligned).

**Checked and kept**
- nḥm 19 `מצילים … מן החריש` (the robbers "snatch away" the oxen): the split `הציל` / `נטל` of §14.5.5, for the finalization.
- ḫsf 28 `תדחה` (the south wind repels the north wind; KP V5 `דחיית`) – a third Hebrew beside AH `הרחיק`, PH `יסר`:
  added to the ḫsf split of §14.5.4 for the finalization.
- wṯs 59 `ירים` (the Red Crown): a sense split (see `../12-פפירוס-סאלייה-2/project.md`, reviewer 2).
- 62 `לנצח ועד` for nḥḥ ḥnꜥ ḏ.t: the corpus formula (§4.4).

**For the coordinator**
- `build_parallels_index.py` not run. `build`, `verify NF --strict` (0), `check_bible_quotes.py` (0).

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (NF)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2 | m nn […] hrw ḫpr ꜥq pw jri̯.n qnb,t n.t ẖnw r pr-ꜥꜣ [ꜥnḫ-wḏꜣ]-snb r nḏ ḫr,t pri̯.t | מן הימים האלה נהיה: כניסה היא שעשתה המועצה של הבירה אל (בית) פַּרְעֹה, [חיים, שלום], בריאות, לברך; יציאה | `וַיֹּאמֶר פַּרְעֹה אֶל יוֹסֵף` (בראשית מא:מא) | cognate | `פַּרְעֹה` הוא *pr-ꜥꜣ*, "הבית הגדול"; כאן עדיין במובנו הראשון, הארמון. |
| 6 | m =tn rḏi̯.n =j jꜣꜥš =tw n =tn r rḏi̯.t ḏꜥr =tn n =j zꜣ =tn m s[ꜣ]ꜣ sn =tn m jqr | הנה, גרמתי שיקראו לכם, כדי שתדרשו לי בן מכם, חכם, אח מכם, מעולה, | `וַיִּשְׁלַח וַיִּקְרָא אֶת כָּל חַרְטֻמֵּי מִצְרַיִם וְאֶת כָּל חֲכָמֶיהָ` (בראשית מא:ח) | equivalent | מלך מצרים קורא לחכמים שיפרשו לו; מוטיב משותף של חצר פרעה (ושל וסטקר, `../5-פפירוס-וסטקר/`). |
| 16 | ẖr,t-ꜥ ꜥḥꜥ.n šdi̯.n =f n =f šfd,w ḥnꜥ gstj wn.jn{.n} =f ḥr jri̯.t m zẖꜣ.pl ḏd.t.n ẖr(,j)-ḥ[ꜣb(,t]) | כלי־הכתיבה; אז לקח לו מגילת־פפירוס וקֶסֶת, והיה כותב את אשר אמר [הכוהן־הקורא] | `וְקֶסֶת הַסֹּפֵר בְּמָתְנָיו` (יחזקאל ט:ב) | cognate | `קֶסֶת` שאולה מן המצרית *gstj*, לוח הסופר. |
| 19 | sh =sn jb.pl [n.w]? n,tj.pl ḥr šmw nḥm =sn ḥtr.w.pl ḥr skꜣ | מבהילים את לבם [של] אשר בקציר, מצילים את צמדי־הבקר מן החריש. | `וַיַּצֵּל אֱלֹהִים אֶת מִקְנֵה אֲבִיכֶם וַיִּתֶּן לִי` (בראשית לא:ט) | equivalent | `הִצִּיל` במובן "לקחת מידי": המלה הקבועה ל־*nḥm* (§14.3) נושאת כאן את מובנה העתיק, החטיפה. |
| 20 | ḏd =f ḫwzi̯ jb =j rmi̯.w =k tꜣ pn šꜣꜥ.n =k jm =f gr m jwḥ m =k wn ḏd.tj r =f | אומר הוא: "התעורר, לבי, שתבכה את הארץ הזאת שבה החילות! השתיקה – השקיה היא. הנה, יש אשר ייאמר עליו | `מִי יִתֵּן רֹאשִׁי מַיִם וְעֵינִי מְקוֹר דִּמְעָה וְאֶבְכֶּה יוֹמָם וָלַיְלָה אֵת חַלְלֵי בַת עַמִּי` (ירמיהו ח:כג) | equivalent | הבכי על הארץ; מוטיב משותף של קינה. |
| 22 | ꜥḥꜥ =k r n,tt m-bꜣḥ =k m =k r =f ⟨nn⟩-wn wr.w.pl m sḫr.w.pl n.w tꜣ jri̯.yt.pl m tm.t […] tm⟨m⟩.t jri̯ šꜣꜥ ⟨Rꜥ⟩ m grg […] | קום נגד אשר לפניך! הנה, אין גדולים בענייני הארץ; הנעשה – כאילו לא נעשה; יתחיל רַא בהשתתה! | `וַיִּנָּחֶם יְהוָה כִּי עָשָׂה אֶת הָאָדָם בָּאָרֶץ` (בראשית ו:ו) | divergence | בורא המתחיל מחדש אחרי השחתה; כאן משאלה שרַא "ישתית" מחדש, בלי מבול ובלי חרטה. |
| 23 | tꜣ ꜣq.w r-ꜣw.pl n ḫpr ḏꜣ,t.pl n spi̯ km.pl n(,j) ꜥn,t m šꜣ.t.pl =f […] šꜣ.t.pl =f […] | הארץ אבדה כולה, לא נהיה שריד, לא נשאר (אף) השחור של הציפורן ממה שנקבע לה. | `לוּלֵי יְהוָה צְבָאוֹת הוֹתִיר לָנוּ שָׂרִיד כִּמְעָט` (ישעיהו א:ט) | equivalent | "שריד"; מוטיב משותף של ארץ חרבה. |
| 24 | ḥḏi̯ tꜣ pn nn mḥj ḥr =f nn ḏd nn jri̯ rm,w wnn tꜣ pn m m […] mj m jtn ḥbs.w | נחרבה הארץ הזאת – אין דואג לה, אין מדבר, אין בוכה. מה תהיה הארץ הזאת? האָטוֹן מלובש (בענן), | `אַלְבִּישׁ שָׁמַיִם קַדְרוּת וְשַׂק אָשִׂים כְּסוּתָם` (ישעיהו נ:ג) | equivalent | השמים "מולבשים" חושך; מוטיב משותף. |
| 24 | ḥḏi̯ tꜣ pn nn mḥj ḥr =f nn ḏd nn jri̯ rm,w wnn tꜣ pn m m […] mj m jtn ḥbs.w | נחרבה הארץ הזאת – אין דואג לה, אין מדבר, אין בוכה. מה תהיה הארץ הזאת? האָטוֹן מלובש (בענן), | `וְהֵבֵאתִי הַשֶּׁמֶשׁ בַּצָּהֳרָיִם וְהַחֲשַׁכְתִּי לָאָרֶץ בְּיוֹם אוֹר` (עמוס ח:ט) | equivalent | השמש החשוכה כסימן לפורענות. |
| 26 | m […] n gꜣ =f jw =j r ḏd n,t{j}⟨t⟩ ḫf[t]-ḥr =j n sr.n =j […] nn sr =j n,tt n jy⟨.t⟩ jtrw⟨.pl⟩ ⟨šwi̯⟩ n.w Km,t ḏꜣi̯ =tw | בהיעדרו. אומר אני את אשר לפניי; לא אגיד מראש את אשר טרם בא. יאורי כֵּמֶת יבשים, חוצים | `וְנִשְּׁתוּ מַיִם מֵהַיָּם וְנָהָר יֶחֱרַב וְיָבֵשׁ` (ישעיהו יט:ה) | equivalent | המשא על מצרים: הנילוס היבש; כאן – בפי מצרי, כ"נבואה" על ימי אנרכיה. |
| 27 | mw ḥr rd.du tw r [ḥḥ]j mw n ꜥḥꜥ.w.pl r sqdi̯{.pl} =f wꜣ,t =⸢f⸣? [ḫp]r.tj m wḏb jw wḏb | את המים ברגל; [יחפשו] מים לספינות, לשוט בו; דרכו [נהייתה] לחוף, החוף | `וּבְנֵי יִשְׂרָאֵל הָלְכוּ בַיַּבָּשָׁה בְּתוֹךְ הַיָּם` (שמות יד:כט) | divergence | חציית מים ברגל; במקרא – נס הצלה, כאן – אסון של יובש. הקבלה חיצונית בלבד. |
| 41 | znf sbt =tw m s⟨b⟩t n m(ḥ)r nn rm.w =tw n m(w)t nn sḏr =tw | דם; יצחקו צחוק על הכאב; אין בוכים על מוות, אין לנים | `גַּם-בִּשְׂחֹק יִכְאַב-לֵב` (משלי יד:יג) | equivalent | צחוק וכאב; כאן – צחוק על הכאב, היפוך הרגש. |
| 44 | sꜣ =f ky ḥr smꜣm ky di̯ =j n =k zꜣ m ḫrwy,w sn m ḫft(,j) z | את גבו – אחד הורג אחר. אציג לפניך בן כצר, אח כאויב, איש | `כִּי בֵן מְנַבֵּל אָב בַּת קָמָה בְאִמָּהּ … אֹיְבֵי אִישׁ אַנְשֵׁי בֵיתוֹ` (מיכה ז:ו) | equivalent | הבן כאויב; מוטיב משותף של "הארץ ההפוכה". |
| 44 | sꜣ =f ky ḥr smꜣm ky di̯ =j n =k zꜣ m ḫrwy,w sn m ḫft(,j) z | את גבו – אחד הורג אחר. אציג לפניך בן כצר, אח כאויב, איש | `וְסִכְסַכְתִּי מִצְרַיִם בְּמִצְרַיִם וְנִלְחֲמוּ אִישׁ בְּאָחִיו וְאִישׁ בְּרֵעֵהוּ` (ישעיהו יט:ב) | equivalent | המשא על מצרים: אח באחיו; מוטיב משותף, ואולי הד רחוק לספרות המצרית עצמה. |
| 47 | m tmm.t jri̯ tw ⟨r⟩ nḥm ḫ,t[.pl] z r =f rdi̯.w n n,tj m rw,tj di̯ =j n =k nb m nh[p.pl]? […] nh[,w] rw,tj ḥtp | נעשה. ייטלו את רכוש האיש ממנו, ויינתן לאשר מבחוץ. אציג לפניך את הבעלים בחסרון, ואשר מבחוץ – בנחת. | `נַחֲלָתֵנוּ נֶהֶפְכָה לְזָרִים בָּתֵּינוּ לְנָכְרִים` (איכה ה:ב) | equivalent | הנחלה עוברת לזרים; מוטיב משותף (`זר` אינו בשורה, §14.3). |
| 49 | ṯ(ꜣ)s ꜥ pri̯.w ẖr ḫt [mdwi̯] =[t]w m smꜣm sw ḫn [n(,j]) md,t.pl ḥr jb mj ḫ,t | על מימרה – יוצאת יד עם מקל; [מדברים] – כהורגים אותו. ניב הדברים על הלב – כאש. | `וְהָיָה בְלִבִּי כְּאֵשׁ בֹּעֶרֶת` (ירמיהו כ:ט) | equivalent | הדבר בלב כאש; מוטיב משותף. |
| 51 | wr jp,t ḫꜣi̯.tw =s m wbn [jw] Rꜥ jwd =f sw r(m)t.pl [wb]n =f wn wnw,t nn | גדולה הָאֵיפָה, מודדים בה בגדישה. רַא נפרד מבני האדם; [זורח] הוא – יש שעה; אין | `אֵיפָה שְׁלֵמָה וָצֶדֶק יִהְיֶה לָּךְ` (דברים כה:טו) | cognate | `אֵיפָה` שאולה מן המצרית *jp.t* (§4.2); כאן – איפה "גדולה" במדידת המס: עוול המדידה שהתורה אוסרת. |
| 53 | jr,t.du ={j} m mw wnn =f m p,t mj jꜥḥ [nn] thi̯ nw =f n.w ⟨sšsꜣ(,t)⟩ wnn js st[w,t].pl =f | העיניים במים. יהיה בשמים כירח; [לא] יעבור על עת הערב; אכן קרניו | `הַשֶּׁמֶשׁ יֵהָפֵךְ לְחֹשֶׁךְ וְהַיָּרֵחַ לְדָם` (יואל ג:ד) | equivalent | שיבוש המאורות כסימן לפורענות; מוטיב משותף. |
| 55 | ⟨r⟩ nḏ ḫr,t.pl nḏ ḫr,t.pl di̯ =j n =k [ẖr,j] r-ḥr,j pẖr.tj m-sꜣ pẖr ẖ,t ={j} ꜥnḫ =tw m ẖr(,t)-nṯr jw […] | מברכים את המברך. אציג לפניך את [התחתון] למעלה, הסובב אחרי הסובב את הבטן; יחיו בחלקת־האל; | `מְקִימִי מֵעָפָר דָּל מֵאַשְׁפֹּת יָרִים אֶבְיוֹן` (תהלים קיג:ז) | divergence | היפוך מעמדות; בתהלים – חסד האל, כאן – אסון. |
| 58 | pw r jy.yt […] jy.t n(,j) […] n rsj Jmn,y mꜣꜥ-ḫrw rn =f zꜣ ḥm,t pw n(,j) Tꜣ-ztj | הוא שיבוא מן הדרום – אָמֵנִי, אמיתי־הקול, שמו; בן אשה הוא מתָּא־סֶטִי, | `כִּי יֶלֶד יֻלַּד לָנוּ בֵּן נִתַּן לָנוּ וַתְּהִי הַמִּשְׂרָה עַל שִׁכְמוֹ` (ישעיהו ט:ה) | equivalent | המלך הבא, שבימיו ישוב הסדר; במצרית – מלך היסטורי ושמו מפורש, והחזון נכתב אחרי עלייתו. `משיח` והשורש ישע אינם בשורה (§14.4). |
| 58 | pw r jy.yt […] jy.t n(,j) […] n rsj Jmn,y mꜣꜥ-ḫrw rn =f zꜣ ḥm,t pw n(,j) Tꜣ-ztj | הוא שיבוא מן הדרום – אָמֵנִי, אמיתי־הקול, שמו; בן אשה הוא מתָּא־סֶטִי, | `וְיָצָא חֹטֶר מִגֵּזַע יִשָׁי` (ישעיהו יא:א) | equivalent | מלך ממוצא צנוע; כאן – "בן אשה מתא־סטי", לא בן מלך. |
| 61 | {f}ḫ⟨f⟩ꜥ wsr m nwd,t rš.y.pl r(m)t.pl n.t hꜣw =f zꜣ n(,j) z | אגרופו, המשוט בתנועה. ישמחו בני האדם של זמנו; בן־האיש | `בִּרְבוֹת צַדִּיקִים יִשְׂמַח הָעָם` (משלי כט:ב) | equivalent | שמחת העם במלך טוב; מוטיב משותף. |
| 67 | r Km,t dbḥ =sn mw mj sḫr.w.pl sšsꜣ.w.pl […] sšꜣ | אל כֵּמֶת; ידרשו מים כדרך המתחננים, | `וַיְהִי רָעָב בָּאָרֶץ וַיֵּרֶד אַבְרָם מִצְרַיְמָה לָגוּר שָׁם` (בראשית יב:י) | equivalent | רועי כנען היורדים למצרים בשנות בצורת; המקור המצרי מראה את הצד השני: הם מבקשים מים בחומה. |
| 68 | r rḏi̯.t swrj ꜥw,t =sn jw mꜣꜥ,t.pl r jy.t r s,t =s | להשקות את צאנם. האמת תבוא אל מקומה, | `שֹׁפֵט וְדֹרֵשׁ מִשְׁפָּט וּמְהִר צֶדֶק` (ישעיהו טז:ה) | equivalent | המלך הבא משיב משפט וצדק; כאן – האמת (*mꜣꜥ.t*) שבה "אל מקומה". (`צֶדֶק`, `מִשְׁפָּט` אינם בשורה, §5.1.) |
