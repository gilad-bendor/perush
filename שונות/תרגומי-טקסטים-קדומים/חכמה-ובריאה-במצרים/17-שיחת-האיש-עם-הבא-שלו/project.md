# Project 17: The Dialogue of a Man and his Ba (`שיחת האיש עם הבא שלו`)

## Scope (Round 10 run 3, 2026-12-21)
The whole papyrus (KEY BA, 164 lines): the fragments of its lost opening (pAmherst 3), the dispute with the ba, the
ba's two parables, the four poems ("my name reeks", "to whom shall I speak today?", "death is before me today", "he who is
yonder"), and the ba's last word. Middle Egyptian, 12th dynasty (c. 1850 BCE), a single manuscript.

## Base text
AED-TEI (TLA 2018, CC BY-SA 4.0): pBerlin 3024 + pAmherst 3. Labels: `../renderings.md` §15.1.

## What to look for (check the transliteration)
- The ba (not a "soul": the person's power to move and appear after death), the West, burial, the fear of a death
  without a tomb, the debated reading of suicide (fire? the "going over"?); the refrains.
- Bible: Job 3 and 7:15–16, Qoh 4:2–3, 9:4, Ps 88, Jer 9:3–5 (no friend to trust), 1 Kgs 19:4 – motifs, said so.

## BA AmF–155 (the whole text; Round 10 run 3, translator 2, 2026-12-20)

### Scope
All 164 base lines: the pAmherst 3 fragments (`AmF`, `AmL1`–`AmL4`, `AmJ-K.1`–`AmJ-K.4`, in the base's order), `x+1`, `2`–`155`.
pBerlin 3024 is well preserved from line 2 on (lacunae in 2, 8, 14, 28, 38–40, 48, 106); the fragments are a few words each
and are translated as they stand, `[…]` for the rest, nothing restored. Nine `## ` sections: the fragments; the man's
complaint (2–30); "you are no man" and the promise of burial (31–55); the ba's answer (56–67); the two parables (68–79,
80–85); the four poems (86–103, 104–129, 130–141, 142–147); the ba's last word and the colophon (148–155).

### Sources consulted
The AED-TEI base and the TLA's German (`tr BA`, read after drafting each section and quoted in every entry); the corpus
precedents (`lexmap`, `freq BA`, `grep --all`), `renderings.md` §15 and §15.6.1–§15.6.2 (PE). Modern translations known
from memory (Lichtheim AEL I; Allen 2011; Parkinson 1997) only as "the usual reading" or "others", never quoted.

### Decisions
- **The ba** `הַבָּא` ★ (with suffix `הַבָּא שלי`; "another ba" `בָּא אחר`), never `נפש` / `נשמה`; a first-occurrence note at 4.
- **The four refrains**, fixed after reading every copy and copied byte for byte (a split copy keeps each word in its line):
  P1 *m=k bꜥḥ rn=j m-ꜥ=k r stj X* `הנה, מבאיש שמי בגללך יותר מריח X` (87–102; 98–102 drop *stj*: `יותר מ־X`);
  P2 *ḏd=j n m mjn* `למי אוֹמַר היום?` (103–129; *ḏd* = `אמר` per §4, vocalized `אוֹמַר` so it is not read as the participle;
  104/105 split as the papyrus does: `אוֹמַר` / `למי היום?`); P3 *jw mwt m ḥr=j mjn mj X* `המוות לפניי היום, כמו X` (130–140;
  *mj* = `כמו`, not §3a's `כְּ`, because the papyrus breaks the refrain after *mj* in 136 and 138); P4 *wnn ms n.tj-jm m X*
  `אכן, יהיה אשר־שם X` (142–145). The minor refrain *sḏdm=k ky bꜣ* `ותקניא בָּא אחר` (44, 46, 49), the speech headings
  `ופתחתי / את פי אל הַבָּא שלי, לענות על אשר אמר:` (3–4 = 85–86; 55 in the third person) and `אשר אמר לי / הַבָּא שלי:` (30–31 = 147–148).
- **bꜥḥ** (tla55080) `הִבְאִישׁ` (participle `מבאיש`): the natural Hebrew and an exact [equivalent] of Ex 5:21 / Gen 34:30
  (a name or "smell" made to stink); alternatives `מסריח` (ḫnš is `הסריח`, §14.5.6), `נמאס` (sense, not image). **stj** `ריח` (corpus).
- **ms** (tla74800) `אכן`; therefore ḥm (151) `אך` (UN3), nḥm-n (34) `ודאי` (SI B46), tr (31) `האמנם` (UN5).
- **n.tj-jm** "he who is yonder" `אשר־שם` (NU9) and its counterpart **ḥrj-tꜣ** "the survivor, one on earth" `אשר־על־הארץ` (42, 64; new).
- **nṯr ꜥnḫ** `אל חי` (142): the plain words (*nṯr* `אל`, *ꜥnḫ* `חי`); tagged [divergence] Ps 42:3 / 84:3.
- **Follows PE (§15.6.1–2):** spr `עתר` (146), grg `כזב`, ḥꜥḏꜣ `בזז`, jw (tla21990) `פגע`, wꜣ.t `אורח`, nwy `גאות`, sn.nw `עמית`,
  wsf `התרשלות`, ḫsf `הדף` (§14.6), sꜣḥ tꜣ `ייגע בארץ` (PE B1.326), Ḫntj `חֶנְתִי`, ꜥwn jb `בוצע` (PH, PE), dmj `נמל`.
- **Splits by sense (recorded at the lines):** ḫꜣꜥ `השליך` (13, 58; corpus `עזב`); ḥtp `המרצה` (23, transitive; `נח` / `נוח` 108);
  wꜣḥ `מתמידה` (22) / wꜣḥ jb `הנח את לבך` (51); wdn `כבד` (28) / `זבח` (149); dmj (tla179330) `נמל` (38, 154) / `עיר` (102);
  sꜣi̯ (tla126200) `יצייד` (54; corpus `שבע`); jhm `דחק` (18, 49; PE B1.56 `לא תאט`); jni̯ m `פנה אל` (117, 124; corpus `הביא`);
  ḥwi̯ `מכה` (129) / `כבוש` (137, "trodden").
- **Gated words avoided:** `העצבה` (57 sjnd = `הדאבה`), `נמחקו` (119 ḥtm = `נשמדו?`), `רוח` for mḥ.yt (72 `הצפון`), `מרד`
  (sbj's) for bštw (102 `התקוממות`), `צדיקים` (122 mꜣꜥ.tj = `אמיתיים`), `שחת`, `בער` (13 `לשרוף`).
- **Departures from the TLA:** 2–3 (the unidentified word left `…`); 43–45 njꜣj `צינה?` (TLA "fan"); 89 sbn.w `דגה` (TLA "catfish");
  136 tḫ.t `השכרון` (TLA a place name "Paradies, Trunkenheitsland"); 119 ḥtm `נשמדו?` (corpus) for "ausdruckslos (?)".

### Open decisions for the user
- 13 "on the fire": suicide by burning, or an image? The note gives both; the line is literal.
- ꜥq-jb `מקורב־לב` (114, 124, 128) is new (built on PH's ꜥq `מְקֹרָב`); `איש־סוד` was the alternative.
- The refrain P2 `למי אוֹמַר היום?` keeps ḏd = `אמר`; the familiar Hebrew "אל מי אדבר היום" would break the corpus rule (mdwi̯ = `דבר`).

### Progress log
- Drafted in seven saved sections (fragments+2–30; 31–55; 56–79; 80–103; 104–155), `fill` and `verify BA` after each; `tr BA` read
  after drafting and a תרגומים bullet added to every entry (163 + AmL4, which the TLA leaves untranslated).
- Pass (a) fidelity: 17–19 restructured after the TLA (vocative "my ba," + "too foolish to"), 30 `בעד` removed (not in the
  Egyptian), 31 "you are no man!" (the *n … js* negation is a statement), 32/78 the prospective of mḥi̯ (`תדאג`, `אדאג`), 34–35
  "these are for the ground", 73–74 "Re enters and comes forth; and his wife and children perished", 76 past `לא בכיתי`,
  97 "more than sitting under …", 103 "when his (the ruler's) back is seen"; brackets of 39 and 43 corrected.
- Pass (b) consistency: the refrains checked by script against the transliteration (all copies identical); line 6 wsf aligned to
  PE (`התרשלות`); every new word grepped (`grep --all`, `lexmap`).
- Pass (c) Hebrew: the generated `translation-BA.rtl.md` read through; headings adjusted.
- `verify BA --strict`: 0 problems; `check_bible_quotes.py` on the annotated, intro and translation files: 0 problems (every
  verse printed with `--show` before quoting).

### The text on its own terms
- The person is plural: the man argues with his own ba as with another being, and calls it "my brother" (52); the ba answers
  in the same word (149). Unique in ancient literature (4, 52, 148–149).
- The ba needs a body and a tomb to "alight" on (*ḫni̯*: 37, 51, 153): without burial it is homeless; hence the man's promise of
  burial, coolness, water and shade, which will make "another ba" envious (43–49).
- The dispute is framed as a lawsuit before Thoth, Khonsu, Re and Isdes (23–29): the man pleads against his ba.
- The ba's scepticism about burial: the granite pyramids' offering-stones are as empty as the unburied dead on the riverbank,
  where only the fish talk to them (60–67) – a startling voice inside a culture of tombs.
- The "happy day" (*hrw nfr*, 68): the harpers' carpe diem, illustrated by two dark parables (68–85).
- The name is part of the person and can "stink" (P1, 86–103); death smells of myrrh and lotus (P3, 132, 135).
- Poem 2 is a lament for a world turned upside down (no brother, friend or "man of maat"; 103–129), the theme of Neferti and Ipuwer.
- Death as homecoming and release (P3: recovery, the trodden road, the captive's return, 130–141), and the dead as a living god
  in Re's bark (P4, 142–147).
- The reconciliation: the ba agrees that the man live on and die in his time; "then we shall make harbour together" (148–154).

### Key parallels
- 87: [equivalent] Ex 5:21 `אֲשֶׁר הִבְאַשְׁתֶּם אֶת רֵיחֵנוּ` / Gen 34:30 – the same image of a stinking name.
- 68: [motif] Qoh 9:7, 9 – enjoy life before death (the harpers' songs, Siduri).
- 60: [motif] Job 3:14 `הַבֹּנִים חֳרָבוֹת לָמוֹ` – the useless tombs of the great; 63: Ps 49:12.
- 103–129: [motif] Jer 9:3–4, Mic 7:2, 5, Ps 12:2, Ps 41:10, Ps 88:19 – no brother or friend to trust.
- 130, 141: [motif] Job 3:18, 21; Qoh 4:2 – death longed for as rest and release.
- 142: [divergence] Ps 42:3 `לְאֵל חָי` – the same words for the dead made god.
- 52: [motif] 2 Sam 18:18 – the heir who keeps the name alive; 77: 2 Sam 12:23 – no return from death.

### Lines shared with other texts
- 155 (with 154's end): the colophon `בא הוא, מתחילתו עד קצו, כפי שנמצא בכתב.` = SI B311, PH 19,9 (byte for byte, split over two lines).
- 55: `חלקת־האל` (§12.4.4). Within BA: 4 = 86 (+ `הנה,`), 12 = 19 ("אל המוות טרם באתי אליו"), 105–106 = 112, 103 = 117 ("האחים רָעִים").

### Proposals for the shared renderings
- bꜥḥ (tla55080) `הִבְאִישׁ` / `מבאיש`; stj (tla148990) `ריח` (stench and scent alike).
- bꜣ with a suffix: `הַבָּא שלי`; ky bꜣ `בָּא אחר` (vocalized: the trap).
- n.tj-jm (tla89900) `אשר־שם`; ḥrj-tꜣ (tla108880) `אשר־על־הארץ`.
- ms (tla74800) `אכן`; ḥm (tla104600) `אך`; tr (tla172720) `האמנם`; nḥm-n (tla650030) `ודאי`.
- ꜥq-jb (tla41260) `מקורב־לב`; mꜣꜥ.tj (tla500312) `אמיתי` (`צדיק` never); nḫt-ḥr (tla854612) `עזות־הפנים`; sf (tla851877) `עדינות`.
- sḏdm (tla150990) `הקניא`; njꜣj (tla650032) `צינה?`; mr.yt "crocodiles" (tla650038) `יושבי־הגדה` (mr.yt "bank" tla72540 `גדה`).
- qrs (tla161950) `קבורה`, qrs (tla161980) `ארון`, ḥꜣ.t (tla100280) `קבר`, ẖꜣ.t (tla122220) `גופה`.
- nḥꜣ.t-jb (tla86010) `מרירות־לב`; sjnd (tla128490) `הדאבה`; rm.yt (tla94200) `דמעה`; mꜣjr (tla67180) `מסכנות` (KP; NU9 `הדך`: a split for the finalization [2026-12-22 harmonization, renderings §15.6.8: the state `מסכנות`, the person `מדוכא`]).
- nḫ.wt (tla87000) `קובלנה` (KH); ẖꜣꜣ (tla650052) `יתד`; ꜥḫ (tla40500) `כירה`.
- Names: Ḫnsw `חוֹנְסוּ`, Jsds `אִסְדֶּס`, nḥp.w `נֶחֶפּוּ` (transliterated epithet).

### Lessons for the guidelines
- A refrain that the papyrus breaks in different places (P2: after *ḏd=j*, after *n m*, or whole) should be fixed so that most
  split copies are byte-identical substrings of the whole; list the copies by script from the transliteration before
  choosing, and note the one split the Hebrew order cannot keep (BA 104/105).

## Independent review (Round 10 run 3, reviewer 1): BA

All 164 lines read against the base (the verb form of every line; `tr` after the reading), the brackets checked by script,
the lemma map of BA against the corpus, the notes and the intro scanned for the reserved words. **4 `>` lines changed**;
6 places in the notes.

| Kind | Label | Old → new | Reason |
|---|---|---|---|
| brackets | AmF | `[רעה]?` → `רעה?` | only the first sign (*ḏ*) is restored |
| brackets | 39 | `[אין]?` → `אין?` | only the second *n* is restored |
| brackets | 40 | `[פשע]` → `פשע` | only *b* is restored (the note changed with it) |
| `?` after the base | 102 | `הריבון` → `הריבון?` | *jt⟨y⟩?* is marked `?` in the base |

**Notes (reserved words):** `דין צדק` → `דין אמת` (2), `להיות משוחד` → `להטות (דין)` (2, a gloss of nmꜥ), `במשפט המתים` →
`בדין המתים` and `בתביעה משפטית` → `בתביעה בבית דין` (23), `אולם המשפט` → `אולם הדין` (27), `המת המצדיק` → `המת הזכאי` (142).
The intro's comparison with Job, Qohelet, the Psalms and the prophets is the apparatus's (kept).

**Second opinions on the `?` readings** (a `סקירה` bullet in each entry): AmF, 18, 26, 28, 37, 39, 43, 47, 48, 52, 61, 76, 84,
87, 97, 102, 119 – all kept; at 37 *ꜥfd.t* "chest, coffin" (a resting place) is an alternative to `מוביל?`, not clearly
better on the base.

**Checked and kept:** the four refrains byte for byte (`verify`: 0 differences); *n sḏm.t=f* → `טרם` (12, 19, 80), *r sḏm.t=f*
→ `עד ש` (52), the *sḏm.tj=fj* futures (53), *n sḏm.n=f* (2–3, 104, 146), the Third Future (36, 41, 43, 45); `אֵל חַי` (142) is
the natural rendering of *nṯr ꜥnḫ* and is tagged [divergence] with Ps 42:3, 84:3.

**Left for the lead:** mꜣꜣ (tla66270) is `ראה` in BA [2026-12-22 harmonization, renderings §15.6.8: all now `חזה`] (AmL1, 59, 71, 79, 103, 141) and IP, `חזה` in PE and most of the corpus
(the PH, MR, BD lines with `ראה` too) – a corpus-wide decision, not changed line by line; mtj.t-n.t-jb (tla851285) keeps the
corpus's `דיוק־לב` (MR, PH), which shares `דיוק` with ꜥqꜣ (PE `דִּיֵּק`). `verify BA --strict`: 0 problems;
`check_bible_quotes.py`: 0 problems.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (BA)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4 | rʾ =j n bꜣ =j wšb =j ḏd.t.n =f | את פי אל הַבָּא שלי, לענות על אשר אמר: | `וַיַּעַן אִיּוֹב וַיֹּאמַר` (איוב ג:ב) | motif | גם כאן נפתחת שיחה של אדם הסובל עם בן־שיחו בנוסחת מענה קבועה; אבל כאן בן השיח הוא חלק מן האדם עצמו. מוטיב משותף של ויכוח, לא קשר ספרותי. |
| 10 | ḫpr m-ꜥ =f rwj =f hrw [q]s[n,t] | יקרה בגללו שיסתלק ביום [צרה]. | `וּקְרָאֵנִי בְּיוֹם צָרָה` (תהלים נ:טו) | equivalent | "יום צרה" בשני המקורות הוא יום הסכנה, כאן – יום המוות. הצירוף הטבעי לעברית, ולא שאילה. |
| 12 | n =f ḥr stꜣ{s} =j r m(w)t n jyi̯.t =⟨j⟩ n =f | לו, (והוא) גורר אותי אל המוות טרם באתי אליו, | `וַיִּשְׁאַל אֶת נַפְשׁוֹ לָמוּת` (מלכים א יט:ד) | divergence | אליהו מבקש למות; כאן הבָּא, חלק מן האדם, "גורר" אותו אל המוות לפני זמנו, והאיש מתנגד. השאלה – האם מותר לאדם להקדים את מותו – משותפת; הדמויות הפוכות. |
| 21 | pw ꜥnḫ jw ḫt.pl ḫr =sn ḫn{t}d r =k | הם החיים: העצים נופלים. דרוך, אפוא, | `אִם-יִכָּרֵת וְעוֹד יַחֲלִיף` (איוב יד:ז) | motif | העץ כדימוי לחיי האדם ולמותו; אצל איוב העץ שב ומצמיח והאדם לא, וכאן נפילת העצים היא חלק מן "המחזור". מוטיב משותף. |
| 23 | wḏꜥ wj Ḏḥwtj ḥtp | ידון אותי תְּחוּת, המרצה | `שָׁפְטֵנִי אֱלֹהִים וְרִיבָה רִיבִי` (תהלים מג:א) | motif | פנייה של אדם הנרדף אל האל שישפוט את ריבו. מוטיב משותף (כאן ארבעה אלים, כבבית דין). |
| 32 | ꜥnḫ.t(j) ptr km =k mḥi̯.y =k ḥr ⸢ꜥnḫ⸣ | חי אתה? מה תכליתך? תדאג לחיים | `מַה יִּתְרוֹן לָאָדָם` (קהלת א:ג) | motif | שאלת התכלית; אבל כאן השאלה מכוונת נגד הדאגה לחיים ולקבורה, ואצל קהלת – נגד העמל. מוטיב משותף. |
| 36 | jw =j r jṯi̯(.t) =k jw gr,t =k m(w)t(.tj) rn =k | "אקח אותך!" גם אתה – מת אתה, (ו)שמך | `וְשֵׁם רְשָׁעִים יִרְקָב` (משלי י:ז) | divergence | השם שחי (או נרקב) אחרי המוות. במשלי זה עניין של זיכרון ומוסר; במצרים השם הוא חלק ממשי מן האדם, ושמו הכתוב והנקרא מקיים אותו (השוו השיר הראשון: "מבאיש שמי"). |
| 44 | ẖꜣ,t.pl =k sḏdm =k ky bꜣ | גופתך – ותקניא בָּא אחר | `וַאֲנִי אַקְנִיאֵם בְּלֹא עָם` (דברים לב:כא) | equivalent | אותו פועל גורם ("להקניא", לעורר קנאה) באותה תבנית: הקנאה נעשית במי שאינו זוכה. ההקבלה היא של צורה בלבד. |
| 52 | jb =k bꜣ =j sn =j r ḫpr.t jwꜥ,w =j? | את לבך, הַבָּא שלי, אחי, עד שיהיה יורשי? | `אֵין לִי בֵן בַּעֲבוּר הַזְכִּיר שְׁמִי` (שמואל ב יח:יח) | motif | אבשלום, שאין לו בן "להזכיר את שמו", מקים לו מצבה. גם כאן היורש הוא מי שמקיים את המת: מקריב, עומד על הקבר, מזכיר את שמו. מוטיב משותף של המזרח הקדום. |
| 58 | z šdi̯.t z pw m pr =f ḫꜣꜥ ḥr | איש; הוצאת איש היא מביתו, מושלך על | `לֹא-יָשׁוּב עוֹד לְבֵיתוֹ` (איוב ז:י) | motif | המת יוצא מביתו ואינו שב אליו; אצל איוב אין אחרית למת, ובמצרים הבָּא יכול "לצאת ביום" – אבל הבָּא שלנו מדגיש דווקא את הצד האפל. מוטיב משותף. |
| 60 | Rꜥ{.pl} qd.w.pl m jnr n(,j) | את רַא. הבונים באבני | `הַבֹּנִים חֳרָבוֹת לָמוֹ` (איוב ג:יד) | motif | המלכים "הבונים חורבות לעצמם" (קברים או ארמונות שחרבו), שבמוות שווים לכל אדם. בשני המקורות הבנייה הגדולה אינה מועילה למת. מוטיב משותף; רבים קשרו את פסוק איוב לפירמידות. |
| 63 | nṯr.pl ꜥbꜣ.w.pl jr,j wš.w mj nn.w.pl | לָאֵלִים – אבני־הקרבן שלהם שוממות, כמו הנלאים | `קִרְבָּם בָּתֵּימוֹ לְעוֹלָם` (תהלים מט:יב) | motif | העשירים חושבים שקבריהם יהיו "בתיהם לעולם"; גם כאן הקברים המפוארים לא הבטיחו דבר. מוטיב משותף של ספרות החכמה. |
| 68 | šms hrw-nfr smḫ mḥ jw nḏs | לך אחר היום הטוב, שכח דאגה! איש פשוט | `לֵךְ אֱכֹל בְּשִׂמְחָה לַחְמֶךָ` (קהלת ט:ז); `רְאֵה חַיִּים עִם אִשָּׁה אֲשֶׁר אָהַבְתָּ` (קהלת ט:ט) | motif | וכן : הקריאה ליהנות מן החיים לנוכח המוות. זה המוטיב של "שירי הנבלן" המצריים ושל דברי סידורי בעלילות גילגמש; קהלת מכיר אותו מן המסורת המשותפת של חכמת המזרח הקדום. |
| 68 | šms hrw-nfr smḫ mḥ jw nḏs | לך אחר היום הטוב, שכח דאגה! איש פשוט | `שִׂמְחָה וּמִשְׁתֶּה וְיוֹם טוֹב` (אסתר ט:יט) | equivalent | "יום טוב" הוא בשתי הלשונות יום חג ושמחה. |
| 76 | psš =f m ḫrw ḥr ḏd n rmi̯ =j | וחלק? בקולו, באמרו: לא בכיתי | `רָחֵל מְבַכָּה עַל בָּנֶיהָ` (ירמיהו לא:יד) | divergence | האם מבכה את ילדיה; כאן האב אינו בוכה על האם אלא על ילדיה – ולא משום שמתו, אלא משום שמתו בטרם חיו (79). |
| 77 | n tfꜣ ms,t nn n =s pri̯.t m jmn,t | על היולדת ההיא: אין לה יציאה מן המערב | `אֲנִי הֹלֵךְ אֵלָיו וְהוּא לֹא יָשׁוּב אֵלָי` (שמואל ב יב:כג) | motif | דוד על בנו המת: אין שיבה מן המוות. מוטיב משותף. |
| 79 | sd.w m swḥ,t mꜣ.w.pl ḥr n(,j) Ḫntj | השבורים בביצה, אשר חזו את פני חֶנְתִי | `כְּעֹלְלִים לֹא-רָאוּ אוֹר` (איוב ג:טז) | motif | ילדים שמתו בטרם ראו אור; כאן ילדים "שבורים בביצה", שחזו את פני אל־התמסח "טרם חיו" (80). מוטיב משותף. |
| 87 | bꜥḥ rn =j m-ꜥ =k r st(j) ꜣs,w.pl | מבאיש שמי בגללך יותר מריח העיטים? | `אֲשֶׁר הִבְאַשְׁתֶּם אֶת רֵיחֵנוּ בְּעֵינֵי פַרְעֹה` (שמות ה:כא); `עֲכַרְתֶּם אֹתִי לְהַבְאִישֵׁנִי בְּיֹשֵׁב הָאָרֶץ` (בראשית לד:ל) | equivalent | וכן : אותו דימוי בדיוק – שם טוב כריח טוב, וקלקולו כהבאשה – בעברית ובמצרית. |
| 87 | bꜥḥ rn =j m-ꜥ =k r st(j) ꜣs,w.pl | מבאיש שמי בגללך יותר מריח העיטים? | `טוֹב שֵׁם מִשֶּׁמֶן טוֹב` (קהלת ז:א) | motif |  |
| 103 | mꜣꜣ sꜣ =f ḏd =j n m mjn sn.w.pl bjn | כשגבו נחזה. למי אוֹמַר היום? האחים רָעִים, | `וְעַל כָּל אָח אַל תִּבְטָחוּ` (ירמיהו ט:ג) | motif | האחים והרעים שאין לבטוח בהם. מוטיב משותף של "ספרות הקינה על העולם". |
| 104 | ḫnms.w.pl n.w mjn n mri̯.nj ḏd =j | הרֵעִים של היום – אין הם אוהבים. אוֹמַר | `אַל תַּאֲמִינוּ בְרֵעַ` (מיכה ז:ה) | motif | אין לבטוח ברע; אצל מיכה הסיבה היא השחתת הדור, וכאן – אותו "עולם הפוך" של ספרות הקינה המצרית (נפרתי, איפואר). מוטיב משותף. |
| 107 | jw sf ꜣq nḫt-ḥr hꜣi̯.w n bw-nb | העדינות אבדה, עזות־הפנים ירדה על כל אדם. | `אָבַד חָסִיד מִן הָאָרֶץ וְיָשָׁר בָּאָדָם אָיִן` (מיכה ז:ב) | motif | הטוב אבד מן הארץ; אותו מבנה של קינה על עולם שהטוב נעלם ממנו. מוטיב משותף. |
| 114 | ꜥq-jb sn jrr ḥnꜥ =f ḫpr | מקורב־לב (הוא); האח שעשו עמו נהיה | `גַּם-אִישׁ שְׁלוֹמִי אֲשֶׁר-בָּטַחְתִּי בוֹ` (תהלים מא:י) | motif | הרע הקרוב שנהפך לאויב. מוטיב משותף. |
| 115 | m ḫft(,j) ḏd =j n m mjn n sḫꜣ =t(w) sf | לאויב. למי אוֹמַר היום? אין זוכרים את האתמול, | `וְאָדָם לֹא זָכַר אֶת הָאִישׁ הַמִּסְכֵּן הַהוּא` (קהלת ט:טו) | motif | אין זוכרים טובה שנעשתה. מוטיב משותף. |
| 117 | sn.w.pl bjn jnn =tw m ḏrḏr.w.pl | האחים רָעִים; פונים אל נכרים | `וְאִישׁ בְּרֵעֵהוּ יְהָתֵלּוּ וֶאֱמֶת לֹא יְדַבֵּרוּ` (ירמיהו ט:ד) | motif | אין אמת בין קרובים. מוטיב משותף. |
| 122 | mjn nn mꜣꜥ,tj.pl tꜣ spi̯ n | היום? אין אמיתיים; הארץ נותרה בידי | `כִּי-פַסּוּ אֱמוּנִים מִבְּנֵי אָדָם` (תהלים יב:ב) | motif | אנשי האמת כלו מן הארץ. מוטיב משותף. |
| 128 | ẖr mꜣjr n-gꜣ,w ꜥq-jb | תחת מסכנות, באין מקורב־לב. | `הִרְחַקְתָּ מִמֶּנִּי אֹהֵב וָרֵעַ` (תהלים פח:יט); `חָדְלוּ קְרוֹבָי` (איוב יט:יד) | motif | וכן : הסובל שאין לו עוד רע. מוטיב משותף. |
| 130 | nn-wn pḥ,wj =fj jw m(w)t m ḥr =j mjn ⟨mj⟩ snb | אין לו קץ. המוות לפניי היום, כמו החלמת | `הַמְחַכִּים לַמָּוֶת וְאֵינֶנּוּ` (איוב ג:כא); `וְשַׁבֵּחַ אֲנִי אֶת הַמֵּתִים` (קהלת ד:ב) | motif | הסובל המייחל למוות; וכן . אצל איוב המוות הוא מנוחה מן הסבל; כאן המוות הוא דבר נעים ומבורך כשלעצמו – החלמה, ריח טוב, שיבה הביתה. מוטיב משותף. |
| 135 | mj st(j) sšn.w.pl mj ḥmsi̯.t ḥr mr,yt | כמו ריח שושנים, כמו ישיבה על גדת | `כְּשׁוֹשַׁנָּה בֵּין הַחוֹחִים` (שיר השירים ב:ב) | cognate | `שׁוֹשָׁן` / `שׁוֹשַׁנָּה` הוא המלה המצרית *sšn* (הלוטוס), שנשאלה לעברית. השם בלבד, לא הדימוי. |
| 141 | mj ꜣbb z mꜣꜣ z pr =sn jri̯.n =f rnp,t.pl ꜥšꜣ.t jṯi̯ | כמו שחפץ איש לחזות את ביתם, אחרי שעשה שנים רבות לקוח | `יַחַד אֲסִירִים שַׁאֲנָנוּ` (איוב ג:יח) | motif | המוות כשחרור האסיר. מוטיב משותף. |
| 142 | m nḏr,t wnn ms n,tj-jm m nṯr ꜥnḫ | במאסר. אכן, יהיה אשר־שם אל חי, | `לֵאלֹהִים לְאֵל חָי` (תהלים מב:ג); `יְרַנְּנוּ אֶל אֵל-חָי` (תהלים פד:ג) | divergence | וכן : "אל חי" בעברית הוא אלוהי ישראל, שאליו נכסף המשורר; כאן "אל חי" הוא המת עצמו, שנהיה אל בעולם שאחרי המוות. אותן מלים, הפוך העולם הדתי – ולכן התגית. |
| 143 | ḥr ḫsf jw n jrr sw wnn ms | הודף את הפגע אל העושה אותו. אכן, יהיה | `יָשׁוּב עֲמָלוֹ בְרֹאשׁוֹ` (תהלים ז:יז) | motif | הרע חוזר אל עושהו. מוטיב משותף של הגמול. |
| 148 | bꜣ =⟨j⟩ jmm r =k nḫ,wt ḥr ẖꜣꜣ n,j-sw | הַבָּא שלי: תן, אפוא, את הקובלנה על היתד, קרובי | `עַל עֲרָבִים בְּתוֹכָהּ תָּלִינוּ כִּנֹּרוֹתֵינוּ` (תהלים קלז:ב) | motif | תליית הכלי (כאן: הקובלנה) על יתד או עץ: להניח לו. בתהלים – הפסקת השיר בגלות; כאן – הפסקת הקינה. דימוי משותף. |
| 150 | dmj =k ḥr ꜥnḫ mj ḏd =k mri̯ wj | היצמד לחיים כפי שאמרת. אהב אותי | `כִּי לְכֶלֶב חַי הוּא טוֹב מִן הָאַרְיֵה הַמֵּת` (קהלת ט:ד) | motif | העדפת החיים על פני המוות; כאן הבָּא, שבראשית השיחה "גרר" את האיש אל המוות, מורה לו להיצמד לחיים. מוטיב משותף. |
| 152 | pḥ =k jmn,t sꜣḥ ḥꜥ.pl =k tꜣ | שתגיע אל המערב, כשיגע גופך בארץ; | `עַד שׁוּבְךָ אֶל הָאֲדָמָה` (בראשית ג:יט) | motif | הגוף השב אל האדמה במותו; במצרית הגוף "נוגע בארץ" (נקבר), ובעברית "שב" אליה. מוטיב משותף. |
| 154 | jḫ jri̯ =n dmj n-sp jwi̯ =f pw | ואז נעשה נמל יחד. בא הוא, | `וַיַּנְחֵם אֶל-מְחוֹז חֶפְצָם` (תהלים קז:ל) | motif | המנוחה כהגעה אל הנמל. מוטיב משותף. |
