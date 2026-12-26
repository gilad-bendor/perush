# Project 20: Papyrus Bremner-Rhind (`פפירוס ברמנר־רינד`)

## Scope (Round 11 run 3, 2026-12-23)
The whole papyrus (pBM EA 10188), as the TLA edits it: the Songs of Isis and Nephthys (BR1, 455 lines), the colophon of the
priest Nesmin (BR2, 41), the ritual of Bringing out Sokar (BR3, 101), the Book of Overthrowing Apophis (BR4–BR6, 264), the
Names of Apophis (BR7, 60): 921 lines, 12,348 words. Written c. 310–305 BCE at Thebes (the colophon: year 12 of Alexander
IV); the compositions are older temple liturgy, in Middle Egyptian of the learned, late kind.

## Base text
AED-TEI (TLA 2018, CC BY-SA 4.0): `../../sources/AED-TEI/Bremner-Rhind--1-…` to `--5-…`. The cut into keys and the labels:
`../renderings.md` §16.1. **Checked against the papyrus's column numbers (2026-12-23):** no line is missing in 1,1–17,12, 22,1–33,18; in
the Sokar ritual the TLA has no 20,1–2 and sets 19,32 after 19,25; six labels of the TLA are slips, corrected by the tool (42,20
= 24,20; 23,25–23,30 = 32,25–32,30). The standard edition (Faulkner 1933; his translation, JEA 22–24, 1936–1938) is in copyright: not consulted.

## The fifth-day dossier
BR4 26,8–26,20 and BR7 32,43–32,45, 32,50 are the dossier's excerpt AP (`../../מיתוסים-אוגריתיים/3-תיק-היום-החמישי/`), kept identical by
`egypt_tools.py verify BR4` / `verify BR7`: a revision goes to both files at once.

## What to look for (check the transliteration)
- The Songs: two priestesses *are* Isis and Nephthys; desire and mourning in one voice; the sky fallen on the earth; Seth's crime
  never told straight out. Bible (motifs): Song 3, 5; Ezek 8:14; Lam 1.
- Apophis: the uncreated enemy who must be destroyed every day, by words, spit, the left foot, knife and fire; the enemies of the
  king burnt with him; erasing the name, the shadow, the children. Bible: Isa 27:1, Ps 74:13–14, Gen 3:14–15, Jer 51:63–64.
- The creation told twice: a god alone, who thinks, spits, masturbates, weeps mankind; ḫpr as the one verb of being. Bible: Gen 1–2, Ps 33:6.

## BR1 1,1–17,12

### Scope
The Songs of Isis and Nephthys whole, columns 1–17: 455 lines. Well preserved: lost are a sign in 1,4 and 9,28, a word in 1,24 and 4,27; restored
whole words in 1,2, 1,25, 1,27, 1,28, 5,26. Two women, "not opened", shaven and bewigged, a drum in their hands and the goddesses' names on their shoulders, call
the dead Osiris home; the lector priest speaks at 1,7 and 9,13. Files: `annotated-BR1.rtl.md`, `translation--intro-BR1.rtl.md`, and the built `translation-BR1.rtl.md`.

### Sources consulted
The base (AED-TEI) with its lemmas and glosses; the TLA's German (`tr`), read only after each stretch was drafted, quoted in every entry. The
corpus's renderings through `lexmap`, `lex`, `grep`. No commentary or other translation is in the folder and none is cited. The notes on ritual
(the kites, the shaven priests, the Khoiak feast, Isis in the marshes, the dismembered Osiris) rest on common knowledge, not on a source; they say no more than that.

### Decisions
- **Refrains** (copied byte for byte): `הוֹ אִיחִי היפה, בוא אל ביתך!` (1,12 = 6,24 = 9,14 = 11,20; 8,14); `תבוא בנחת, אדוננו, ונחזה אותך!` (1,26 = 3,19; split over 2,7–2,8);
  `תבוא אל ביתך, לא תירא!` (2,18, 6,22, 9,12, 11,16, 12,1); `אֵבֶל גדול בין הָאֵלִים!` (2,2 = 4,16; 7,23); `תתחבר עמנו כגבר!` (2,9 = 3,22); `בוא לכאן אל נגנותיך!` (4,8 = 4,10; 5,1);
  `סֵת נהדף בשל כל הרע אשר עשה.` (2,19 = 6,21); `כאילו לא נהיה` (1,28, 6,3, 14,26; 6,13 feminine, of `הבדידות`).
- **Litany frames** (each fixed before its first line): the gods called to help, `הוֹ הָאֵלִים אשר ב…!` (12,2–12,6); `שלך …` (10,24, 11,4, 11,5); the body of precious stuff, `X – חומר` (15,21–16,1).
- **ḥw.t** `בית` of the stanzas in 1,1, `שיר` in 9,19, where one song is named.
- **10,17**: Imi-sehti "and his heir" are against "you", with the TLA (then Seth is addressed); `ו` added for Hebrew.
- **11,10** tm sḫꜣ.w=k: `(פן) ייתם זכרונך`, "lest" supplied, with the TLA. **11,26**, **12,7** n without a suffix: read "to us", in `( )`.
- **13,25** wr r=k: "he who is greater than you" (Seth), with the TLA.
- **15,5, 15,28** ky-ḏd `נוסח אחר`: the scribe's two variant readings, kept in the line.
- **2,18 jw=k jw pr=k**: the TLA reads the particle jw ("you are at your temple"); taken as a spelling of jwi̯=k (11,16 has the same jw pr=k after jwi̯=k), so the refrain stays one.
- **ḫsf = `הדף`** throughout (Seth, the rebels, the Reds, but also the worry of 4,9 and the scattering of 5,20). The TLA has "punish" in 2,19, 6,21, 4,7.
- **pr / ḥw.t / s.t**: `בית` / `בית` / `מקום`. The TLA has "temple", "song", "throne"; the plain words are kept because the songs play on them (home and temple; house and
  stanza; the seat and Isis's name). 3,21 and 4,9 ḥw.t=n is therefore `ביתנו`, with the TLA's "our song" in the apparatus.
- **sky words**: p.t `שמים`, nn.t `שחקים`; hbi "sink, tread" (2,20) `צנח`; 5,7 hꜣb "send" follows the TLA's lemma, though it may be the same verb.
- **3,1 sṯꜣ sṯꜣ.w** `*נגררה גרירה*`: the pun kept, starred, the sense ("an attack was brought on") in a footnote.
- **3,16, 7,11 mḥi̯** `דאג`, with the TLA; "I flood this land" (with tears) is recorded as the other reading.
- **7,20 rḫ.kw ḥnꜥ** "am acquainted with" `מיודעת עם`; **7,21 tnm.n=j** taken as a main clause ("I strayed"), against the TLA's relative ("the ways that I confused").
- **8,4 spꜣ.t-jqr.t** `המחוז המעולה`, as written; the TLA translates jgr.t "silence": the pun is in the note.
- **8,10–8,11** one sentence ("the seas and the isles of the north recall | what you received in them"); jꜣr.t is rare: `*מחלפות*`, starred.
- **Emended lines** follow the TLA; the הערות or the פירוק give what the scribe wrote (the larger ones in the הערות): 2,3, 2,17, 2,19, 3,3, 3,12, 3,13, 3,15, 4,19, 4,25, 5,1, 5,5, 5,14, 5,25, 6,4, 6,11, 6,13, 6,17, 6,21, 6,28, 7,2, 7,13, 7,21, 7,23, 7,25,
  8,11, 8,17–8,19, 8,22, 8,23, 9,6, 9,8–9,10; from 9,13 on every one is in the הערות (e.g. 11,3, 11,25, 13,2, 13,6, 14,16, 15,26, 17,9). 7,23 (mꜣṯ "thought" for pr.t "mourning") may be a variant rather than a slip.

### Open decisions for the user
None that stops the work. Doubtful in sense: 3,1, 7,19, 10,17, 15,20; rare words, starred: jꜣr.t (8,11, 9,21), bt (15,13, 15,14).

### Progress log
- 2026-12-23: 1,1–1,28 drafted, checked by the coordinator. 2,1–9,12 drafted in four saves, `fill` and `verify` after each.
- Pass (a), fidelity: a script matched every base word to the פירוק and every Hebrew gloss to its line; then the lines against the TLA. Changed: 4,19 (one question), 5,9 (the
  genitive "of the rebels"), 7,20, 8,10–8,11, 7,6 (an added "for" removed), glosses in the פירוק.
- Pass (b), consistency: `lexmap` both ways. Changed: 8,27 sḫm (`עוצמה` is bꜣ.w's) to `הַסֶּחֶם`; 8,11; jty `ריבון` and ḥqꜣ-ḏ.t `שליט־העד` by the corpus.
- Pass (c), Hebrew: the lines read through as one text; `זְכַר` and `חֲזוֹת` vocalized. 
- 9,13–17,12 drafted in three saves; then the three passes over the whole key. (a) The same script over all 455 lines, and the TLA: 9,19, 9,24, 10,16, 10,17, 11,10, 11,26, 12,13–12,14, 13,25 changed.
  (b) `lexmap` both ways: 11,6 mꜣwj has the lemma of mꜣṯ, so `הגה`; the noun mꜣꜣ `חזות` (10,21, 10,22, 13,9), since `מראה` is jr.w's. (c) 9,13–17,12 read through as one text:
  10,13, 13,18, niqqud on six ambiguous words. 1,1–9,12 re-read as one text in the built file: no change.
- Intro written; `build BR1`: 455 lines, 9 footnotes. `verify BR1 --strict`: 0 problems, no repeated-line differences. `check_bible_quotes.py`: clean on the four files.

### The text on its own terms
- **The death is never told.** "The evil", "as if it had not happened" (1,28, 6,3); he "went", "vanished", "is far" (1,13–1,14, 3,15). Seth is seldom named without a curse.
- **Mourning is a call to come home** (1,10, 2,18, 5,18, 8,13): the house is the marriage house and the temple; the empty seat itself looks for him (5,18).
- **Desire is a means of raising the dead**, said outright: "join with us as a man" (2,9, 3,22), "lord of pleasure" (1,23, 5,24, 7,26), "the bull" (2,6, 3,6).
- **He is brother, husband and child at once** (2,4, 3,11, 6,27–6,28): the child who begets (3,26).
- **Grief turns to anger at the dead** (7,5–7,7, 7,21, 8,3): "you turned your back on me", "there is no fault you found in me".
- **The mourner's darkness**: "darkness is here for us, in my face, while Re is in the sky" (7,3).
- **The world comes undone with the death**: the sky sinks, the earth touches us (2,20–2,22, 5,7, 7,4).
- **Illness and healing go both ways**: the sisters take the affliction from him (1,27–1,28); he is to drive the pains from Isis's body, in a physician's word (5,26).
- **Solitude is the evil of death** (4,11, 6,13, 7,12, 7,17): the same word for the dead man and for the widow.
- **Tenderness and execution stand side by side** (2,9–2,17, 5,3–5,9): his return and Seth's removal are one act.
- **The complaint is answered in its own words**: he who went "at no appointed time", "not at his time" (1,14–1,15) "shines at his time, rises at his appointed time" (10,4–10,5); the darkness of 7,3 gets
  its light in 16,13; the fallen sky (12,12) is carried again (16,24).
- **The dead god is the moon and the flood**: the left eye of Atum, which wanes and fills (10,7, 10,13, 10,21); the Nile is what flowed from his body and feeds everyone (9,26).
- **The new body cannot decay**: turquoise, lapis, silver, metal (15,21–16,1), and yet "you are a child" (15,26).
- **The scribe is visible**: he copies "found damaged" (1,13), sets two variants side by side (15,5, 15,28), and writes "abomination" for "she who came forth" (17,9).

### Key parallels
All are shared motifs, none a source, except the loanword of 1,7.
- 7,7 "no fault you found in me" ↔ Jer 2:5 `מַה מָּצְאוּ אֲבוֹתֵיכֶם בִּי עָוֶל כִּי רָחֲקוּ מֵעָלָי`: the forsaken partner's plea, with the same verb; 7,6 ↔ Jer 2:27.
- 4,11 "to sit in solitude does not become you" ↔ Lam 1:1 `יָשְׁבָה בָדָד`, Gen 2:18; 4,3 the two widows ↔ Lam 1:1 `כְּאַלְמָנָה`.
- 7,9, 7,17, 7,21 the woman who goes about seeking ↔ Song 3:1–2, 5:6; 1,21 the embrace ↔ Song 3:4.
- 1,14–1,15 "not at his time" ↔ Qoh 7:17 `לָמָּה תָמוּת בְּלֹא עִתֶּךָ`, Job 22:16.
- 2,23 baldness for the dead ↔ Deut 14:1, where the custom is forbidden.
- 3,3 the burning thought ↔ Ps 39:4 `בַּהֲגִיגִי תִבְעַר-אֵשׁ`.
- 6,28 wife and sister ↔ Gen 20:12 [divergence: there not the mother's daughter, here just that].
- 1,3–1,4 shaving, drum, names on the shoulders ↔ Num 8:7, Ex 15:20, Ex 28:12; 1,7 `חַרְטֹם` [cognate], Gen 41:8.
- 12,14 the townspeople asked to join the search ↔ Song 5:8; 13,6 love as fire ↔ Song 8:6; 15,21–16,1 the beloved's body as precious stuff ↔ Song 5:14.
- 15,7, 15,9 flesh back on the bones ↔ Ezek 37:6–7; 16,28 the dead come to meet a king ↔ Isa 14:9 [divergence: there in mockery, here in joy].
- 9,28 `עץ־החיים` ↔ Gen 2:9: the same phrase, but a title of the god who feeds others. 14,29 grief without equal ↔ Lam 1:12.

### Lines shared with other texts
None. Inside the key: the refrains above; 1,20 ~ 8,5; 1,21 ~ 5,27; 2,4 ~ 1,15; 5,21 ~ 8,20; 3,12–3,13 ~ 8,8; 5,7 ~ 12,12; 6,25–6,26 = 11,21 (one line there); 1,15 = 13,3; 1,9 = 11,19; 8,22 = 11,24 (~ 14,14); 2,12 ~ 13,16; 5,27 ~ 14,22; 5,4 ~ 11,25; 6,2 ~ 14,28; 6,27 ~ 14,3; 7,4 ~ 12,10–12,11; 8,6–8,7 = 15,15–15,16; 9,18 ~ 16,7; 5,17 ~ 16,18; 15,14 ~ 15,28.

### Proposals for the shared renderings
Up to 9,12 (merged as §16.7.2; tla ids):
- **Gods, epithets:** ḫy (852398, 114450) `עולל`; ḥwn (500417) `עלם`; sḏ.tj (858943) `נער`; nww `ילד`; msṯ `יליד`; kꜣ `שור`; jd.t "cow" `פרה`, "womb" `רחם`; njk (80280) `בן־העונש`; Tebeh (170740) `תֶּבֶּהּ` ★;
  dšr.w (858938) `האדומים`; rp.t.du (851932) `שתי הגבירות`; rḥ.tj (95510) `שתי הָרֵעוֹת`; jty (852609) `ריבון`; ḥqꜣ-ḏ.t (851552) `שליט־העד`; nb-nḥḥ (400869) `אדון־הנצח`; bj.tj (853220) `מלך־הצפון`; nfr-ḥr `יפה־הפנים`;
  ꜥšꜣ-mrw.t (858937) `רב־האהבה`; wšb (50420) `וֶשֶׁבּ`; ꜣdj (856358) `אָדִי`; pr-ḥn `בית־חֶנוּ`; Mdnj.t `מֶדֶנִית`; ꜣw.tj (41) `אָאוּתִי`; nn-rḫ (858948) `הלא־נודע`.
- **Mourning:** pr.t (60330) `אֵבֶל` ★; bjf (54590) `התייפח` (rmi̯ stays `בכה`); nḫi̯ (86920) `ספד`; jꜣs (20900) `קרחת`; tp-mꜣs.t (850576) `ראש על ברך`; wꜥ.w (44360) `בדידות`; mḥi̯ (73360) `דאג`, mḥj (73370) `דאגה`; ꜣb (72) `נפרד`, m ꜣb `בפרידה`;
  mꜣṯ (67590) `הגה`, `הגיג`; wfḥ (853374) `יקד`; tꜣ of the heart (854574) `רתח`; smꜣ.wt (134740) `עלטה`; wni̯ (46280) `הזניח`; gꜣ.w (166220) `חיסרון`; jhꜣy (853243, 30160) `הוֹי`; hy n=k (97780) `הידד לך`.
- **Verbs:** pẖr (61900) `סבב`, pẖr n `סבב סביב`; ḫsf (854535) `הדף`; wdi̯ + sḏm=f (854503) `גרם ש־`; hbi (98020) `צנח`; jnq (27880) `כרך`; sꜣḥ (126980) `נגע`; ms (74700) `הוביל`; ḫpi̯ (116050) `חלף`; sḫn (142440) `נספח`; sqn (146130) `פצע`; ꜣpd (110) `אץ`;
  wšb ḥr (50340) `ענה בעד`; mki̯ (77020) `נצר`; ḥtm (111590) `השלים`; jꜥb (21680) `קיבץ`; sꜣq (127330) `אסף`; twt r (170480) `הלם`; ḫni̯ (117680) `נחת`; nmt (84490) `צעד`; pšš (62680) `פרש`; sfḫ (133780) `נשמט`; bṯ (854510) `נטש`; tnm (172530) `תעה`, passive `הותעה`; sḥꜣp (140410) `החביא`;
  jmn (26030) `הסתיר`; nbj (82520) `יצק`; ẖkr (124730) `קישט`; bꜥḥ (55080) `הציף` (jwḥ, 23000, is `השקה`: ruled in §16.7.2); wrḏ (48260) `יעף` / `עייף`; mḥ jb m (854514) `בטח`; qni̯ (854565) `ניצח`; rḫ ḥnꜥ `מיודע עם`.
- **Nouns:** nn.t (84660, 80950) `שחקים`; sꜣṯ.w (127650) `קרקע`; šn (155200, 155350) `חוג`; ḫb.t (115450, 98070) `גרדום`; ꜥḏ (42040) `שחיטה`; st.t (147400) `מיחוש`; jm.j.t-pr (854489) `שטר־הבית`; nh.t (85220) `מחסה`; qn (160970) `מצוקה`; nf (83280) `זדון`; ꜣd `זעם`, nšnj `רוגז` (§16.3); rḏw (97200) `הפרשה`; ḫm (116930) `דביר`;
  sꜥšꜣ (129290) `לחש־הגנה`; sḫm (858956) `הַסֶּחֶם`; ḏr-bꜣḥ (184800) `כמאז`; tp-ꜥ (171010) `כמלפנים`; ḫnt.w (119350) `קודם`.
- **Splits by sense:** ꜣḫ `זהר` (4,20) / `מועיל` (6,27); ḫsr `הוסר` (hair) / `גירש`; ḫpr.w `צורה` here / `הוויה` in BR5; ṯꜣy `גבר` / `זְכַר` (3,10, of the cows).

**New in 9,13–17,12** (tla ids):
- **Light and sky:** sšp noun (144860) `אור`, verb (144850) `האיר`; mꜣw.t (66870) `אלומה`; jꜣḫ.w (20880) `אורה`; jtn verb (33100) `קרן`; ḥꜣi̯ (100730) `האיר`; sḥḏ `האיר`; wpš (45820) `מואר`; ḥḏḏ.wt (112940) `נוגה`; snk.w (138410) `אפלה` (smꜣ.wt is `עלטה`); psḏ (62420) `זהר`; wbn (854500) `זרח`; ꜥpi̯ (37000) `דאה`;
  jꜣb.t-n-Jtm (853224) `עינו השמאלית של אתום`; jꜣḫḫ.w `דמדומים`; ḥꜣtj (101690) `עננים`; sp-tpj (132610) `הפעם הראשונה`; ngj (89630) `פרץ`; wbꜣ (44890) `פער`; smꜣ.tj (134350) `שביל`.
- **Mourning, joy, love:** jꜣkb (21010) `התאבל`, ḥꜣb (103320) `אבל על`; gmw (167180) `דכדוך`; nnw (84700) `לאות`; nḥm tp (86430) `ניטל ראשן`; ḥꜥj (102060) `עלז`; hnw (98720) `צהל`, hn (98730) `צהלה`; ḫntš (119380, 119400) `חדה`, `חדווה`; ṯḥḥw.t `שמחה`; ꜣbi̯ (73) `חפץ`; hꜣy call (97760) `הֵי`; swꜣš (129900) `הוקיר`; dwꜣ (854584) `הילל`.
- **The body:** qs (162200) `עצם`; jnm (27420) `עור`; ṯz.t (176810) `חוליה`; bjꜣ (54290) `מתכת`; mfkꜣ.t (69410) `טורקיז`; ḫsbḏ (120700) `ספיר`; sꜥḥ (129130) `גוף חנוט`; swḏꜣ (130960) `השלים` (a collision with ḥtm, 111590); ṯꜣz (176800) `קשר`; qd `בנה`; jpi̯ (24070) `מנה` (limbs) / `עשה חשבון` (an enemy); ꜥntjw `מור`; kꜣp (163320) `מוגמר`; bt (58100) `*שמן־ריח*`.
- **Seth and his band:** sḏb (150450) `תקלה`; jri̯-ḏw (853221) `עושה־הרע`; hꜣy "brayer" (97800) `הַנּוֹעֵר`; mt-qn (859270) `אכזריות`; nkn (89340) `חבלה`; bw.t (55150) `תועבה`; ḥtm "destroy" (111600) `הכחיד` (§16.3); smꜣ.yt-Nbḏ (853237) `חבורת נבג׳`; spḥ.w (132990) `פלצור`; sḫr `הפיל` (§15.6.8).
- **Names, epithets:** mꜣꜣ-sḏm `החוזה־השומע`; rs-wḏꜣ (95980) `המקיץ שלם`; mnḫ `מיטיב` (of the king, the heir, counsel); wtṯ-sw (859269) `אשר הוליד את עצמו`; Jm.j-sḥ.tj (858534) `אִימִי־סֶחְתִי`; Wp-wꜣ.wt (45580) `וֶפְּוָאוּת`; Jsdn (31880) `אִסְדֶּן`; Ꜣh.t (30130) `אִיהֶת`; šnty.t (156310) `שֶׁנְתָּאִית`; nb.t-Sꜣw (853793) `גבירת־סָאוּ`; mꜣkꜣtj (77010) `אשר־על־האלונקה`;
  tꜣ-nṯr (169180) `ארץ־האל`; Tp-jḥ.w (171000) `ראש־הבקר`; ḥr.t-tp (108930) `זו־שעל־ראשך`; Ḏd (859261) `המתמיד`; ḥw (102270) `חוּ`; tp-rʾ (171130) `אמרה`; ṯsi̯ tw (854581) `הרם את עצמך`.
- **Splits by sense:** twt `הלם` (4,11) / `תמים` (10,21) / `כינס` (170500); nḏ ḥr "greet" (90910) `ברך` / "protect" `שמר על`; mꜣꜣ noun (66280) `חזות` / in 14,23 `לחזות`; ꜥq `נכנס`; jri̯ ṯꜣy (17,7) `עשתה זָכָר`; šꜣ `נטה ל־`.
- **To check against BR3–BR7:** ḥꜥj is `עלז` here (and in NU, UN), but §16.4 drafts `צהלו` for it in BR5, and `צהל` is hnw's; psḏ `זהר` stands beside the `הַזּוֹהֶרֶת` of §16.3; ḥtm / swḏꜣ `השלים`; ḥꜣi̯, sšp, sḥḏ all `האיר`.

### Gate reports
None open. The two false positives of 1,1–9,12 (`תֶּבֶּהּ`, `לשבת`) were licensed at the merge; 9,13–17,12 met none.

### Lessons for the guidelines
- In a refrain text, read all copies before the first line: three pre-set refrains changed then, none after.
- The TLA prints a sentence under the label of the line where the last one ended: shift by one when quoting it beside a line.

## BR2 1–39 (the colophon of the priest Nesmin)

### Scope
41 labels, whole (one preposition restored, in 15-18). The date, about twenty priestly titles, the parents, the blessing on the three names, the curse on a foreigner who takes the
scroll, the blessing on the reader who keeps the name. Files: `annotated-BR2.rtl.md`, `translation--intro-BR2.rtl.md`, the built `translation-BR2.rtl.md`.

### Sources consulted
The base (AED-TEI) with its lemmas and glosses; the TLA's German (`tr`), read once the parse was made, quoted in every entry. The corpus's renderings through `lexmap` and `grep`. No commentary is
in the folder and none is cited; notes on the priesthood (the monthly phyles, the wab, the sistrum), on Alexander IV's posthumous dates and on Hu rest on common knowledge.

### Decisions
- **The frame of the titles:** `ḥm-nṯr-n-X` = `כוהן X,` (construct; the letters' `כוהן מונתו`), never `נביא` (the TLA's "Prophet" is the Greek title); ḥm-nṯr alone and ḥm-nṯr-tp.j with the article, `הכוהן (הראשון)`. An epithet follows
  after a comma (`חד־הקרניים`, `גבה־הנוצות`), `ḥr.j-jb` = `אשר בתוך` (UN). wꜥb `הכוהן־הטהור` (KP, IP), jt-nṯr `אבי־האל` (AM, PH, LR), ḥꜣ.tj-ꜥ `הנגיד` (SI, SS; PH has `הרוזן`), sẖꜣ.w `סופר`, sꜣ "phyle" `משמרת`, jtn.w (= jdn.w) `סגן` (LR).
- **ḫtm.t-nṯr** `אוצר־האל` ("what is sealed"), by sense; the note keeps the seal.
- **26, 28**: the inserted `jpw`; 28 `jw jr=sn hi̯ rn jpw`: "as they descend – these names": apposition; the TLA adds "(with)".
- **33–38**: every blessing word returns in the curse, so each lemma has one Hebrew in both (`מי־צינה`, `קטורת`, `קרני־האור`, `גופותיהם`, `המגילה הזאת`, `הנה, כל אדם`). hi̯ `ירד` three times (28, 32, 33).
- **34 mnmn** transitive `טלטל` (`הזיז` is rmni̯'s; the TLA has "take away"). Nḥs `נוּבְּיָה`, Kš `כּוּשׁ`, Ḫꜣrw `חָארוּ` (AN): the lands, as the lemmas have them, not the peoples.
- **35 jꜥb** `קיבץ` (BR1), not "bury": it is Ezekiel's own verb for the same thing (29:5).
- **38 jri̯.n=f mn …** "who has made that … last": `עשה ש־`, so that jri̯ keeps one Hebrew in 38–39 (did, will do, did).

### Open decisions for the user
None.

### Progress log
- 2026-12-23: drafted in two saves; after 1–24 re-read against the bracket and the plene rules (two notes corrected). `fill` and `verify` after each.
- (a) a script matched every base word to the פירוק and every Hebrew gloss to its line: clean. (b) `lexmap` / `grep` of every title word. (c) the built file read as one text; the intro's last sentence changed (it echoed Lev 24:19).
- `build BR2`; `check_bible_quotes.py` clean; `verify BR2 --strict`: 2 problems, both gate false positives (below).

### The text on its own terms
- A scribe signs with everything he is: some twenty offices, and only then a name (3–19).
- An office for the forgotten: "priest of the gods who have no priest" (15-18).
- The scroll of the temple becomes a private book of the dead: the gods of the Songs (Osiris, Horus, Isis, Nephthys) are the gods he serves at Hu (11-12) and the witnesses of his name (25–26).
- What a name needs: to be firm, to last, not to perish, "before Osiris" (25). The names themselves go down to the netherworld (28).
- A priest's family hopes for what kings have (31).
- The curse is the blessing undone word by word: water, incense, a son, the name, the sun (35–38). Nothing is said of the thief's life, only of his death.
- The reader is paid in his own coin: "it shall be done for him likewise" (39). Reading the line fulfils it.

### Key parallels
Shared motifs, except the two names.
- 35 "their corpses shall not be gathered" ↔ Ezek 29:5 `לֹא תֵאָסֵף וְלֹא תִקָּבֵץ` (said to Pharaoh), Jer 8:2: the same idiom, "gather" for bury.
- 25 the name that will not perish, in the temple ↔ Isa 56:5 `שֵׁם עוֹלָם אֶתֶּן לוֹ אֲשֶׁר לֹא יִכָּרֵת`.
- 37 the name not remembered on earth, no light ↔ Job 18:17, Ps 49:20. 36 the son who keeps the name ↔ 2 Sam 18:18.
- 20-21 the father's name is built like `פּוֹטִי פֶרַע` (Gen 41:45), also a priest in Egypt. 34 `כּוּשׁ` [cognate], Gen 10:6. 1 `פַּרְעֹה` before the king's name ↔ Jer 44:30.

### Lines shared with other texts
None. The date's formula is BR1 1,2's; `m-ẖr.t-hrw n.t rꜥ-nb` §16.3's.

### Proposals for the shared renderings
ḥm-nṯr-n-X `כוהן X` (855724, 104940; NU2 1.13 `משרת־האל` for the finalization); sꜣ "phyle" `משמרת`; jtn.w / jdn.w `סגן`; jḥy.t (852592) `נגנת־המנענע`; ẖrd `ילד`; wꜣḥ (43010) of a name `מתמיד` (PH; ḏdi̯ is `מתמיד` too: synonyms); nn ski̯ (854552) `בלי אובדן`; stj.t (147910)
`קרני־אור` (NU); mnmn (70710) transitive `טלטל`; rwj (93540) `הסיר`; ssn (144080) `נשם` (UN8); mnj (854513) `עגינה` (MR); qbḥ (160330) `מי־צינה`; ꜥbꜣ (36530) `אבן־הקורבן`; sbḫ.t (131970) `מבוא` (NU; IP 2,10 `אכסדרה`); wjꜣ (44020) `צי`.
Names: Neferhotep `נֶפֶרְחֹתֶפּ`, Horus-pa-Re `חוֹרוּס־פָּרַא`, Benenet `בֶּנֶנֶת`, Asheru `אִישֶׁרוּ`, Hu `חוּ`, Hut-sekhem `חוּת־סֶחֶם`, Mehit `מֶחִית`; the parents `פֶּטֶ־אָמוֹן־נֶבּ־נֶסוּת־תָּאוִי`, `תָּא־שֶׁרִית־אֶן־תָּא־אִיחֶת` called `אִירֶתוּ־אֶרוּ`.

### Gate reports
- BR2 7: `אִיפֶּת־סוּת` (the form §16.2 fixes) trips the `איפה` gate: license `jpy-s,t` (Jp.t-s.wt, tla852580).
- BR2 13: the name `מֶחִית` (Mḥy.t, tla852587) trips the `מחה` gate: license `Mḥy,t`.

### Lessons for the guidelines
- A curse built from the words of the blessing must be drafted with the blessing, one Hebrew per lemma, or the reversal disappears.

## BR3 18,1–21,6 (the ritual of Bringing out Sokar)

### Scope
101 labels. Whole words restored only in 18,31 (n[hꜣj]s) and 19,32 ([wnn]=[t]). A title; 42 calls "O …" to the god (18,2–19,12); Isis's announcement and the names of Hathor, each with its deed
(19,13–19,31); twelve greetings to Hathor by her towns (20,3–20,14); the lifting of the bark and the cries of the procession (20,15–21,4); two directions (21,5–21,6).
**Numbering:** the TLA has no 20,1–20,2; 19,32 stands after 19,25, in two labels (`19,32a`, `19,32b`). Files: `annotated-BR3.rtl.md`, `translation--intro-BR3.rtl.md`, the built `translation-BR3.rtl.md`.

### Sources consulted
As BR2. Each litany was read whole and its table fixed before the entries were written; the TLA's German was read against the finished table.

### Decisions
**The litanies: one frame, one Hebrew per lemma**
| Place | Frame | Fixed words |
|---|---|---|
| 18,2–19,12 | `הוֹ <epithet>!`; with mj `…, בוא אל X!` | nb-X `אדון X`; ꜥšꜣ `רב־`; ꜥꜣ- `גדול־`; ḫpr.w `צורות`; psḏ `זהר`, wbn `זרח`, ḥtp `נח`; srwḏ `חיזק`; snḏ `יראה`; štꜣ.yt `מקום־הסתר`; šps `נכבד` (BR1); m ẖr.t-nṯr `בחלקת־האל` |
| 19,13–19,31 | `<deed>, בשמה זה, "X".`; pfy `בשמה ההוא` | jji̯.tj m-ḥtp `באה בנחת`; nb.t-X `גבירת X`; Nbw.t `הזהובה`; sḫm `שלט` |
| 20,3–20,14 | `שלום לפנייך, חתחור, גבירת X! הָאֵלִים נוצרים אותו.` | mki̯ `נצר` (BR1); ḥn.wt `גברת` (nb.t is `גבירת`) |
| 20,17–21,4 | `הוֹ, <call>!` (a comma where a sentence follows, none before an epithet) | ḥꜣbi `חגג`; ḏdi̯ `התמיד`; sꜣ-tꜣ `חסות־הארץ`; stp-sꜣ `פרישת־חסות` |
- **Town names that are words are translated** where the ritual plays on them, as BR1 has `ראש־הבקר` and `שדה־הטורקיז`: Tp-jḥ.w `ראש־הבקר` (19,16–19,17 "heads cut off": the pun survives), Mfk `הטורקיז`, Jnb `החומה`,
  š-dšr `האגם האדום`, Nh.t `השקמה`; the others are transcribed. The TLA's place names are in the apparatus.
- **štꜣ.yt** `מקום־הסתר`, not a transcription: the title, 18,16, 18,27 and 19,10 turn on hiding. In 19,10 jmn and štꜣ share the root `סתר` (BR1's practice).
- **18,1 n.t-ꜥ** `מנהג` (AM, AD, AN). **18,10 jḥ.tj** `גרון` (AM 14.7). **18,16 sšm** `צורת־התהלוכה` (AN 20.13).
- **18,5 pẖr** passive `המוקף` (a split: pẖr is `סבב`). **18,25 kkw.t** starred and transcribed; `קיקיון` only in the apparatus (the plant is not certain).
- **19,15 wp.t** `הקרניים` in the epithet nb.t-wp.t (with the TLA), `קדקוד` elsewhere. **19,30** the TLA's emendation (nfr.t for Wꜣḏ.t) followed: HC 24 has "the beautiful one in Imau".
- **20,16 jji̯ nṯr** an infinitive heading a direction: `ביאת האל:`. **20,17, 20,20 ḥꜣbi** `חגג`, the verb of ḥꜣb "feast"; the TLA's "triumph" in the apparatus.
- **21,3 ḥwi̯=⟨tw⟩ mnj.t** a wish (`יכו`), against the TLA's past; 21,4 ḥwi̯.n=f is the past that answers it.

### Open decisions for the user
None. Rare words, starred: kkw.t (18,25), ḥn (19,16).

### Progress log
- 2026-12-23: drafted in three saves (18,1–19,12; 19,13–19,31; 20,3–21,6), `fill`, `verify` and the quote check after each.
- (a) the same script over the 101 lines: clean; the lines against the TLA: 18,9, 19,29, 20,16 (notes). (b) `lexmap` / `grep`: 19,14 pḫꜣ `הפריד` (BD 2). (c) the built file read as one text: `עד הָאִיר` vocalized (18,24).
- `build BR3`; quotes clean; `verify BR3 --strict`: 2 problems, one gate false positive (below).

### The text on its own terms
- The whole event is one adverb, "out" (18,1): the hidden one comes out once a year.
- A god is called by what he does, never by name: child and first-born, crowned king and weary dead, self-made and son (18,2–18,18).
- "Come!" asks him back to his own house, by widening circles: the hidden place, the city, the house, the offerings, the houses (18,16–18,23).
- The people "do not know him" (18,30): rḫ and rḫ.yt.
- Deed and name are one: she is Sekhmet because she has power, Wadjet because she makes green (19,28–19,29). Hathor's rage and her beauty in one verb (19,29–19,30), as in the Heavenly Cow.
- Birth and execution in one line: the egg, the cut heads (19,16), as in the Songs.
- The bearers are sons carrying their father (20,15): a funeral that is a festival.
- "I, Pharaoh" is said by a priest's son (20,24, 20,26).
- Everyone on the road is sorted (21,1–21,4): the servant who follows is safe from Bastet's plague; the one the temple hates gets the mooring post in his neck.
- "Come!" is answered: "he has come" (21,4, 21,6).

### Key parallels
Shared motifs, except the names and loanwords.
- 18,1, 19,12 fixed words at the going out of the god, and his enemies fallen ↔ Num 10:35.
- 20,15 the bearers ↔ 1 Chr 15:15. 18,30 the hidden god ↔ Isa 45:15 `אֵל מִסְתַּתֵּר`.
- 21,1 "who puts the fear of him in the crooked of heart" ↔ Deut 2:25 `תֵּת פַּחְדְּךָ וְיִרְאָתְךָ`: the same phrase. 21,3 the peg ↔ Judg 4:21. 19,7 ↔ Ps 104:5. 20,21 ↔ Isa 49:23.
- [cognate]: `יְאֹר` (19,13), `פַּרְעֹה` (20,26), `חָנֵס` (19,1).

### Lines shared with other texts
None whole. Epithets of BR1 kept: 18,2 ~ 16,15; 18,18, 20,28 = 16,21; 18,9 ~ 10,11; 18,21 ~ 6,2, 14,28; 21,6 = 17,12. 19,30 ~ HC 24. Inside the key: the two litanies; 18,4 ~ 18,12; 18,11 ~ 18,17.

### Proposals for the shared renderings
- **Sokar:** Skr (146890) `סוֹכַּר` ★; Skr-Wsjr (852610) `סוכר־אוסיריס`; štꜣ.yt (158440) `מקום־הסתר`; ḥnw `הַחֶנוּ`; mskt.t `מֶסְקְטֶת` (UN); wjꜣ-n-ḥḥ `צִי־אלפי־האלפים` (CH); 9-smr.w (853348) `תשעת הָרֵעִים`.
- **Epithets:** pꜣw.tj `קדמון`; nb-ḥr.w (851771) `אדון־הפנים`; nb-snḏ (851375) `אדון־היראה`; wrd-jb (48310) `עייף־הלב` (BR1); gꜣḥ `יגע`; stni̯ `מוכתר`; sfj `תינוק` (nḫn is `פעוט` in BR1, `תינוק` in AN and IP: for the finalization); sjp.y `בודק`; nṯr.j `אֵלִי`, nṯr.jt `אֵלִית` (NU, CH).
- **Hathor:** nb.t-wp.t (853330) `גבירת־הקרניים`; Nbw.t (81770) `הזהובה` (SI B270 `הזהב`); ḥn.wt `גברת`; Tꜣy.t (169440) `תָּאיִת` (NU, SI); Bꜣs.t (53640) `בָּאסְטֶת` (NU1; NF 9 `בַּסְטֶת`, for the finalization); Šsm.t (157450) `שֶׁסְמֶת`; Wꜣḏ.t `וָאגֶ׳ת`; Sḫm.t `סֶחְמֶת`; Nj.t `נֵית`.
- **Words:** hꜣy noun (97780) `הידד`; ꜣḫꜣḫ `רענן` (AM); wꜣḏ causative sense `הוריק` (NH); qꜣb `כפל`; mn.w "endowments" `מתנות־הקבע`; smn `קבע`; pḫꜣ (61730) `הפריד`; swḥ.t (130630) `ביצה`; ḥn (106050) `*מי־השוליים*`; ḥsq (110200) `כרת`; smꜣ (134360) `קדקוד`; ḫnm (118230) `ריח` (with sṯj: synonyms); ḥꜣbi (103560) `חגג`;
  snj tꜣ (136240) `נשק את הארץ`; sꜣ-tꜣ (126140) `חסות־הארץ`; stp-sꜣ (853352) `פרישת־חסות`; bsj `הכניס`; šdi̯ "recite" (854561) `קרא`; ḥꜣb "festival roll" (103410) `סדר־החג` (NU2); ḫḫ (120510) `צוואר`; mnj.t (70140) `יתד־עגינה` (SS); šsp.w-dḫn (851322) `מקהלת מכי־הקצב`.
- **Places:** Jm.t `אִימֶת`, Jmꜣ.w `אִימָאוּ` (HC), Nꜥr.t `נַעֶרֶת`, Rʾ-ḥsꜣ.w `רֶא־חֶסָאוּ`, Wꜣwꜣ `וָאוָא`, Ḥtp.t `חֶתֶפֶּת`, Ḏd.t-ḥr.t `גֶ׳דֶת־העליונה`, pr-wr `פֶּר־וֶר`.

### Gate reports
- BR3 20,14, 21,5: `שש־עשרה` "sixteen" trips the `שש` gate: license the numeral `16` as `6` is.
- **Labels:** fixed at the merge (2026-12-23): the TLA's two parts of line 19,32 are `19,32a`, `19,32b`; the three false positives above are licensed too.
- 19,14: pḫꜣ was drafted `בוקע` (barred, root בקע); `מפריד` is the corpus's own word for the lemma (BD 2), so nothing is needed.

### Lessons for the guidelines
- In a ritual that plays on names, translate a place name that is an ordinary word: otherwise the text's own explanation of the name is lost.
- A label with a bracket character must be compared by code point: U+2329 / U+232A turn into U+3008 / U+3009 when a tool normalizes the text.

## BR4–BR7: the litany's table (translator 3; fixed before the first line of BR4, binding for BR5–BR7)
§16.3 checked against the TLA's lemma ids and glosses at the first occurrences in BR4, completed from `freq` and a list of every violence word in BR4–BR7. One Hebrew per lemma id. **C** = changed
against §16.3 (reason given); **N** = new. A noun and a verb of one Egyptian root get one Hebrew root wherever Hebrew has it, because the litany plays on it (25,5–25,9).

**Falling, going, removing**
| Egyptian (tla) | Hebrew | |
|---|---|---|
| ḫr (119610) / ḫr.ṱ; sḫr (142780) / sḫr.ṱ | `נפל`, imp. `נפול!`; stative `נפול אתה`; `הפיל`, `מופל אתה` | |
| ḥmi̯ (105200); sḥmi̯ (140700) | `סר`, imp. `סור!`, stative `סר אתה`; with an object and sḥmi̯ `הסיר`, passive `הוסר`, `הוסרת` (`מוסר` reads as sbꜣ.yt's word) | ḥꜣ=k `אחורה!` |
| ḫti̯ (854832); sḫtḫt (143240) | `הסתלק!`, `מסתלק אתה`; with an object and sḫtḫt `סילק` | |
| ḫsf (854535); dr (180130); ḥri̯ (108340) | `הדף`; `הרחיק`; `רחוק` | dr and ḥri̯ share a root (older corpus) |
| sbn / snb (131760); sjn "run" (128370); hꜣrp (99170); sḫd (143250) | `זחל`; `רץ`; `שקע`; `צלל` | |
| nḥm (86430) | `נטל` (an enemy's power); `הציל` + m-ꜥ (23,16) | corpus |
| stnm (148360) | `התעה` | **N** (BR1 tnm) |

**Ceasing to be**
| Egyptian (tla) | Hebrew | |
|---|---|---|
| tm / dm (854578) | `כלה`: imp. `כְּלֵה אפוא!`, pl. `כְּלוּ!`; `כָּלֶה אתה`, `כָּלִים אתם`; `תִּכְלֶה`; with an object `כילה` | dm.ṱ tm=k `כָּלֶה אתה, תִּכְלֶה` |
| sḥtm (141190); ḥtm (111600) | `השמיד`; `הכחיד` | |
| ski̯ (854552) | `אבד` / `איבד` | |
| šp (153630) | `נספה` (`תיספה`) | **C** §16.3 had `אבד` for ski̯ and šp both; ski̯ keeps it (BR2, UN), so the dossier's `תאבד` goes |
| šp "be blind" (153620) | `סומא`, pl. `סומים` | |
| sksk (147010); wšr (854502); ꜣqꜣ (290) | `התפורר`; `יבש`; `אבד` | **N** (ꜣqꜣ, BR6: the older corpus's word; a synonym of ski̯) |
| nn wn / nn wnn=k / nn ḫpr=tn | `לא יהיה` / `לא תהיה` / `לא תהיו` | prospective; wn and ḫpr are one Hebrew future (corpus): say so where both stand in one line (25,1) |

**Cutting, striking**
| Egyptian (tla) | Hebrew | |
|---|---|---|
| bḥn (56830); šꜥd (152600), noun šꜥd (152610) | `גדע`; `חתך`, `חיתוך` | the noun as a tool in the hand (30,18) `כלי־חיתוך` (R2) |
| ḥsq (110200); snj (854546); jw (21960) | `כרת`; `התיז`; `ניתק` | |
| mds (78280); ds verb (180630); sjꜣt (127960) | `ערץ`; `דקר`; `קיצץ` | ds **N** |
| wsḥ (49780); wsḥ (49010) | `שדף`; `גזם` | **C** two lemmas: 49780 (25,6) is "burn" in the TLA; `גזם` stays for 49010 "slaughter" (31,11) |
| ḥwi̯ (854530); qnqn (161450); mḏd (78770) | `הכה`; `חבט`; `פגע ב־` | qnqn, mḏd **N** |
| sswn (143890); sꜣw (126330); sd (150110) | `ריסק`; `ניפץ`; `שבר` | sꜣw, sd **N**: both `שבר` in the older corpus |
| srq of a throat (139770); nkn (89330); sjꜣd (128640) | `שיסף`; `חבל`; `שיתק` | **N** |
| ꜥd verb (41940) and noun (42040); njk (80270), noun (80280); sjkn (128600) | `שחט`, `שחיטה`; `ענש`, `בן־העונש`; `הוציא להורג` | the dossier's `הנענש` goes (BR1) |
| sjn "crush" (128320); pgꜣs ḥr (62340) | `מחץ`; `ירק על` | |

**Burning** (verb and noun by pairs)
| Egyptian (tla) | Hebrew | |
|---|---|---|
| snwḫ(t) (136860); ss (143720) | `שרף`; `כילה באש` | |
| wbd (45410), wbdy (45430) | `חרך`, `חריכה` | |
| ntb (852755) | `צרב` | |
| ꜣm(m) (128), ꜣmm (142); nb.t-ꜣmm | `כווה`, `כווייה`; `גבירת־הכווייה` | **C** §16.3 `להט`, which is hh's; NU1 17.119 has `נכווה` |
| rkḥ (96440, 96450) | `הצית`, `הצתה` | |
| nsr verb (88270), nsr.t (88300); nsr (88280) | `לִהֵב`, `להבה`; `להב` | verb **N** |
| ḫnfy verb (854701), noun (118010) | `הוקיד`, `יקוד` | **N** |
| hwt verb (854725), noun (97960) | `פיחם`, `פיחום` | **N** |
| wps (45800), with the name Wps.t | `קלה` | **N**; Hebrew cannot keep the pun: a note |
| psi̯ (62180); sti̯ (854553) | `בישל`; `ירה ב־` (fire) | **N** |
| ḫ.t (113020); sḏ.t (150140); hh (99260); nbj.t (82650); wꜣwꜣ (42730); tkꜣ.w; bs (856590) | `אש`; `שלהבת`; `להט`; `דליקה`; `גחלת`; `אבוקה`; `לפיד` | |
| ꜣfy.t (120) | `חמימות` | **N** |
| ꜣḫ.t (223); wnm.yt (46800, 852396) | `הזוהרת`; `האוכלת` | with a suffix `הזוהרת שלה` |
| wnm (46710); qq (162310); psḥ (62220); wšꜥ (50270) | `אכל`; `כרסם`; `נשך`; `לעס` | |

**Binding, handing over**
| Egyptian (tla) | Hebrew | |
|---|---|---|
| qꜣjs (159470); snḥ (137850); ntt (90670); ḫnj (118320) | `כפת`; `אסר`; `כבל`; `נעל` | ḫnj **N** (NU2, NU3) |
| sjp n (854525); wḏ n (51970); wdi̯ sḏb=k (854503, 150450) | `מסר ל־`; `ציווה`; `הטיל תקלה` | sḏb `תקלה` (BR1): the dossier's `פורענות` goes (it is jy.t's) |
| ḏbꜣ (854590); šrj (156670) | `חסם`; `סגר` | |

**Rage, attack**
| Egyptian (tla) | Hebrew | |
|---|---|---|
| ꜣ.t (5, 6) | `הסתערות` | "at the moment of her wish" (25,16) `ברגע` |
| ꜣd (346) | `זעם` | BR1 7,18 |
| dndn (180050, 180040) | `זעף` | **C** §16.3 gave `זעם` to ꜣd and dndn both; the dossier's `זעם` for dndn goes |
| nšnj (88780); ḫꜥr; rdḥ (96540); wnwn (46490) | `רגז`, `רוגז`; `קצף`; `הבעית`; `התקדם נגד` | the last two **N** |
| dbdb (858677) | `תקף` | AM |

**Weapons and places**
| Egyptian (tla) | Hebrew | |
|---|---|---|
| ds (180620); mꜥbꜣ (68700) n bjꜣ; mtꜣ (77400, verb 77380) | `סכין`; `רומח`, `רומח־המתכת`; `שיפוד`, `שיפד` | |
| nm.t (84050); ḫb.t (115450), ḫb.tjw (115950); mn.t (69820) | `בית־המטבחיים`; `גרדום`, `אנשי־הגרדום`; `כור` | |

**The enemy and his parts**
| Egyptian (tla) | Hebrew | |
|---|---|---|
| ḫft (116800), ḫft-n-Rꜥ (853111); sbj (131530); ḫr.y (119960); ẖꜣk-jb (122640); kꜣṯy (163840) | `אויב`, `אויב־רַא`; `מורד`; `הנופל`; `נלוזי־הלב`; `אחרים` | |
| ḏw-qd; hmhm.tj; nḥꜣ-ḥr; Wnwtj (47150); štꜣ (860769) | `רע־האופי`; `השואג`; `אֲיֹם־הפנים`; `הכובש`; `הצב`. Vocalize `רַע־האופי` (the Re trap). His fighter ꜥḥꜣ-ꜥ (851742) `הלוחם` (NU5) | |
| ms.w-bdš.t (850485); wr.w-bdš (860843); smꜣy.t (134600) | `בני־העייפה` (plene, as NU1); `גדולי־העייפה`; `חבורה` | |
| bꜣ; ẖꜣ.t; ꜣḫ; šw.t; rn; ḥkꜣ.w; ꜣḫ.w; ḥꜥ.w; ḏ.t (181350); jwf | `הבָּא שלך` ★ (pl. `הבָּאִים שלכם`); `גופה`; `האָח שלך` ★; `הצל שלך` (`צילך` reads "saved you"); `שם`; `קסמים`; `גבורות`; `גוף`; `גווייה`; `בשר` | the dossier's `פגר` goes |
| ḫnt.j of a serpent (118790); ṯꜣs.t (176930); nḥb.t (86210); wsr.t (49650); jḥ.tj (111160); qs; ꜥ.t; šnb.t | `קדמת־הגוף`; `חוליות`; `צוואר`; `עורף`; `גרון`; `עצם`; `איבר`; `חזה` | |
| jr.w (29610); ḫpr.w (116300) | `מראה`; `צורה` | |
| bnbn (55770); tꜣtꜣ (855348); nhp (854520); jwr; ms | `הזדקר`; `הזדווג`; `בעילה`; `הרה`; `ילד` | |

**Formulas and particles**
| Egyptian | Hebrew |
|---|---|
| `mꜣꜥ-ḫrw X r Y sp 4` | `אמיתי קול X נגד Y – ארבע פעמים!`; smꜣꜥ-ḫrw (134670) `אימת את קול`, without a subject `מאומת קול X` (23,6, 27,20, 28,4; R2); the noun (66740) `אמיתות־קול` |
| `ḫr ḥr ḥr=k` | `נפול על פניך`; pl. `נפלו על פניכם` |
| `dp=k` / `tp=k` (178970) | `תטעם` |
| the particle `jr=k` / `jr=f` (28170) | `לך` after an imperative of going (`סור לך!`, `בוא לך`); else `אפוא` |
| `jw=k ḫr.ṱ n X` | `נפול אתה בידי X`, of a fire `נפול אתה בשלהבת`; `ḫr=tn n` `תיפלו ב־` |
| `ṯsi̯ tw jr=k` | `הרם את עצמך אפוא` |
| `r` / `jw` of the enemy | `נגד`; of the fire that comes down `על`; sḫm r `שלט על` (22,7–22,8), sḫm m `שלט ב־` (R2) |
| jmi̯=k + infinitive | `אל` + future (`אל תדע`, `אל תהיו`, `אל תפליג`; subordinate `פן`), never `לא`, which is nn (R2) |
| ḫft Rꜥw + sḏm=f | `כאשר רַא …` (23,7, 23,13, 24,20, 26,4–26,5, 28,19) (R2) |
| `m-ẖr.t-hrw n.t rꜥ-nb`; `rꜥ-nb` (93320) | `במשך כל יום ויום`; `בכל יום ויום` (the dossier's `יום יום` goes) |
| `m mwt m ꜥnḫ` | `במתים ובחיים` |
| `m s.t=sn nb m bw nb n.tj-jw=sn jm` | `בכל מקומותיהם, בכל מקום אשר הם שם` |
| `sẖꜣ.w` (600375) of a figure / of a name | `מצויר` / `כתוב`; `mtn` (77560) `רשום` |
| `mj.tt` (851472); `ꜥšꜣ sp-2`; `m wn-mꜣꜥ` (46200) | `כמו כן`; `הרבה, הרבה`; `באמת` |
| mḏꜣ.t (78470, and in the titles) | `ספר` (§16.3's title; šfd is `מגילה`, BR2): the dossier's `מגילת הסרת` goes |
| sb-n-sḏ.t (852379) / sb-n-ḫ.t (131461) | `שילוח־לשלהבת` (SS) / `שילוח־לאש`: the dossier's `קורבן־` goes ("what is sent to the fire"; ḥtp.w is `קורבנות`) |
| jm.j-krjw=f (860765) | `אשר־במקדשו` (krjw is `מקדש` in the corpus, BR1): the dossier's `היכלו` goes |
| ḥꜥꜥ (102120); ꜣw.t-jb (42) | `עליצה` (NU, BR1); `שמחת־לב` (NU1): the dossier's `צהלה`, `שמחה` go |

**Added in BR5** (each checked at its first line, binding for BR6–BR7): tꜣ.w (168950) `רתיחה` (29,12); ꜥḫm (40630) `כבה` / `כיבה` (28,2, 29,15); smꜣ (134370) `הרג` (27,25; smꜣ 134180 is `חיבר`); ḫbꜣ (115490) `ניתץ` (27,11); ḫtm (121710) `חתם` (27,11);
qꜥ (159200) `הקיא`; šdi̯ (854561) `חילץ`; ḥngg (107350) `לוע`; sjn (128320) of a name or a writing `מחק`, of the enemy `מחץ`; hnw (98760) `תומכים`; rwy (93420) `שער־קברו`; mꜥḥꜥ (68920) `בית־קבורה`; tkn m (173680) `נגע ב־ (לרעה)`;
jm.jw-sꜣ.w (860789) `אשר־במשמרות`; mk.t (76890) `מעמד`; Wnm-wꜣḏ (860791) `אוכל־הנא`; ṯꜣs.t (500155) `צרור`; mnḥ `שעווה`; sꜣtꜣ (127650) `קרקע`.
**Settled in BR6** (each checked at its first line): ssf verb (144000) `הפך לאפר` (31,19), noun (144010) `אפר` (30,23); ḏꜣf (182120) `צלה` (31,15); pꜥ (59660) `זיק` (30,23); sḥm (140710) `מעך` (29,22, 31,11); sꜥm (128840) `גמע` (30,21); štb (158290) `סתם` (31,17); ḫnp (117850) `חטף` (31,19);
šꜥ.t "slaughter" (152300) `טבח` (30,4, 30,15, 31,15, 31,25), nb.t-šꜥ.t (501007) `גבירת־הטבח`; ds "flint" (180610) `צור` (30,18); ḫtḫt (121890) `הסתלק` (with ḫti̯); wsḥ (49010) `גזם` (31,11); ꜣqꜣ (290) `אבד` (31,10), ꜣq (291) `אובדן`; bjn (54605) `מרושע`; jw=k n X `של X אתה`; ḥꜣ=k `אחורה`, ḥꜣ=k jr=k `אחורה לך`; gr (167750) `שתק`; nḏri̯ (91670) `לכד`; šꜣs (151900, 151920) `שט`, `שיטוט`;
wp.t (45530) `קדקוד`; wꜣ.t (42490) `אורח`; ḫmt (117300) `קלשון`; bḥn "knife" (56870) `מגדעת`; tpḥ.t (175280) `מערה`, bꜣbꜣ (53420) `מאורה`; js (31010) `קבר`, ꜥꜥ (21480) `כוך`; ršw (96220) `שמחה`; jhꜣy (30170) `רינה`.

## BR4 22,1–26,20 (the Book of Overthrowing Apophis: the ritual)

### Scope
115 labels, 3,209 words; no lacuna in the TLA's text, but many emendations of the scribe's slips. The title (22,1); six short spells, each with its act: spitting, the left foot, the spear, binding, the knife, fire (22,2–23,4);
the directions, the hours, the storm (23,5–23,16); "the first book" (23,17–24,21); "the second house", to the whole band of rebels (24,21–25,18); the report "I have felled", god by god (25,18-19–26,2); the wax figures and the furnace (26,2–26,7);
the shorter book for every day (26,7–26,11) and the book of the morning (26,11-12–26,20). Files: `annotated-BR4.rtl.md`, `translation--intro-BR4.rtl.md` (for the whole Apophis part), the built `translation-BR4.rtl.md`.

### Sources consulted
The base (AED-TEI) with its lemmas and glosses; the TLA's German (`tr`), read once a section's parse was made; the corpus through `lexmap`, `lex`, `grep`. The dossier's AP for 26,8–26,20. No commentary is in the folder and none is cited;
the notes on ritual (execration figures, the two boats, Seth in the prow, the turtle, Horus of Letopolis) rest on common knowledge.

### Decisions
The words: the table above. Beyond it:
- **Forms are kept apart**: stative `נפול אתה`, `סר אתה`; sḏm.n=f `הפלתי`, `הסירה היא`; sḏm=f of a running act `אוכלת היא`, of a wish or promise `תטעם`, `תסור`, `תִּכְלֶה`; sḏm.ḫr=f (23,5–23,15) an instruction, `תמחץ`, `תיתן`; infinitives of the rubrics as nouns, `יריקה עליו`, `נתינתו`; nn + sḏm=f `לא` + future.
- **22,2 dp=k** "taste", with the TLA (UN1 34.3); it may be a spelling of a verb "spit" (the note).
- **22,18–22,19** who "wounded himself" and "whose throat is cut": left open; the TLA thinks of Horus.
- **šꜥd jrw m** (22,11, 22,12) `נעשה חיתוך ב־`, on the model of jri̯ ꜥd, not the TLA's "the sword did it".
- **23,3 tm** opens the next clause (as in 23,4), against the TLA's "total evil". **23,6 smꜣꜥ-ḫrw** a verb without a subject: `תאמת`.
- **23,13 rdi̯** stands alone and the TLA passes over it: `*נתינתו (אל האש)*`, after 23,12.
- **ꜣḫ.t** `הזוהרת`, the Eye's name, also with a suffix (25,7, 25,9) and in 24,16, where the TLA starts a new sentence with it.
- **25,16 ꜣ.t** `ברגע`, everywhere else `הסתערות`. **25,20 r sḫr.n=j**: r written for jw.
- **25,14, 25,15, 25,22, 26,18 J** = Thoth, `תחות`: 25,22 calls him lord of Hermopolis.
- **sẖꜣ.w** `מצויר` of a figure, `כתוב` of a name; 26,20 is left at `כתוב`.
- **Lost puns, each in a note:** sꜣw "guard / smash" (24,5), ds "knife / to knife" (25,7), wps ~ Wps.t (25,9), mrw.t ~ Mr.t (25,16), šp "perish / blind" (26,11-12). sd ~ sḏ.t survives by chance (`שוברת` / `שלהבת`).
- **The dossier's lines:** all 13 changed (marks in the הערות): the table (`זחל`, `חיתוך`, `זעף`, `תיספה`, `בית־המטבחיים`, `התיז`, `ניתק`, `הסתערות`, `להבה`, `תקלה`, `שילוח־ל־`, `בן־העונש`, `גופה`, `עליצה`, `שמחת־לב`), the names (`סופדת`, `תחות`), `מקדשו`, `ספר`,
  `דרכיך`, `בדכדוך`, `יצעד`, `תביט`, `לוקח`, `חדי־הסכין`. The dossier's headings (26,11-12 "מגילת הסרת"), its list of fixed words and the notes built on `קורבן` (Lev 6:2) and `להט` (Ex 7:11) need the same revision; those two contacts are not repeated here.

### Open decisions for the user
None. Uncertain and starred: 23,10 and 26,4 ḫsꜣ.w (a plant), 23,13, 23,18, 26,8 "who comes out of not-knowing", 26,17.

### Progress log
- 2026-12-23: the table fixed first; then twelve saves, `fill` and `verify` after each; the first section re-read against the bracket, plene and table rules.
- (a) a script matched every base word to the פירוק and every gloss to its line; a second script counted each table lemma in the base against its Hebrew in the line (111 lemmas), and the repeat signs (sp 2, sp 4): no repeat missing. Changed: 23,3, and four counts in the notes.
- (b) `lexmap` / `grep` for every new word. Changed: krjw to `מקדש`, ḫni̯ to `נעל`, mr.t to `הכאב` (`מכאוב` is mn.t), `הוסר` for the passive of ḥmi̯.
- (c) the built file read as one text. Changed: 22,18, 22,20, `תְּאַבֵּד`, `צוּוָה`; the names unvocalized after their first occurrence.
- `build BR4`; `check_bible_quotes.py` clean on the three files; `verify BR4 --strict`: 4 problems, all gate false positives (below).

### The text on its own terms
- **The enemy was never made.** He has no arms, no legs (23,17), no moment of his own (26,13); he is sent back to Nun, not killed (26,8).
- **Won, and to be won again**: "for ever and ever" stands beside "your binding is repeated" (24,4), "your place of yesterday" (26,13), "again – twice" (26,14).
- **Speech is the weapon**: Isis repels with her utterance (23,19), Thoth with his magic (25,14); "this magic that comes out of my mouth" (24,18) uses the verb of the flame that comes out of the Eye (24,7-8).
- **Command and report**: "Fall! … I have driven you back" (23,2). The spell says the end before the fight: Re "has come" ten times (22,2–22,4).
- **The battle is a lawsuit**: "true of voice", testimony against the enemy (22,18, 22,23), Truth herself vindicated (25,18).
- **A person is taken apart**: flesh from body, ba from shadow, then name and magic (24,3); the name locked, silenced, fallen, unknown (24,11-12–24,13). It is the reverse of what is done for Osiris.
- **Not to be, in every negation of the language** (25,1, 25,12–25,13), just before the book of coming into being (BR5).
- **Fire has as many verbs as Egyptian owns** (25,5–25,9), each with its noun; the goddess's name is her act (25,3, 25,9).
- **Seth, the murderer of the Songs, fights for the sun** (23,21, 23,22).
- **The storm is the serpent** (23,9–23,15): the rite ends "until the disk shines".
- **The king's living enemies burn too**, with the names of father, mother and children (26,2–26,4); and the performer gains power against his superior (23,16).
- **Magic and disgust together**: green ink on new papyrus, and a pot of urine (23,6, 23,10).

### Key parallels
Shared motifs, except the names.
- 23,15 the sky clears and the serpent is beaten ↔ Job 26:13 `בְּרוּחוֹ שָׁמַיִם שִׁפְרָה; חֹלְלָה יָדוֹ נָחָשׁ בָּרִחַ`: the same two things in one breath.
- 23,7 wax in the fire ↔ Ps 68:3 `כְּהִמֵּס דּוֹנַג מִפְּנֵי-אֵשׁ`: there a simile, here an act.
- 26,3 the written curse, bound and thrown ↔ Jer 51:63. 26,2 father and mother in the curse ↔ Ps 109:14. 26,17 the name not remembered ↔ Jer 11:19, Ps 109:13. 24,3 ↔ Deut 25:19.
- 25,1 "you are not, you shall not be" ↔ Obad 16 `וְהָיוּ כְּלוֹא הָיוּ`.
- 22,5 the foot on the serpent ↔ Gen 3:15, and 23,17 the serpent without legs ↔ Gen 3:14 [divergence]. 26,16 "you shall not bear" ↔ Gen 1:22 [divergence].
- 22,16 "they are not in peace" ↔ Isa 48:22. 22,18 "bound is he who bound" ↔ Jer 30:16.
- [cognate]: `פַּרְעֹה` (22,2), `אֹן` (23,21), `פִי בֶסֶת` (25,23).

### Lines shared with other texts
The dossier's AP (26,8–26,20, revised). Inside the key: 22,9 ~ 22,10; 22,11 ~ 22,12; 24,20 ~ 26,4–26,5; the vindication formula (22,17, 23,2, 23,4, 23,5, 24,17, 25,18, 25,18-19); the report (25,18-19–26,2). NU1 17.6 `בני־העייפה`; SS 56 `שילוח־לשלהבת`.

### Proposals for the shared renderings
The whole table above. Also: swtwt (130890) `התהלך`; js.t (31120) `צוות`; mꜣꜥ (66510) `הפליג`, mꜣꜥ (66790) `משב נכון`; ꜥḥꜥ (40380) `צהריים`; ꜥnḫ.t (38780) `ארץ־החיים`; pẖr-šw.t (860585) `סיבוב־הצל`; ẖꜣ.tj (122690) `סערה`, šnꜥ (155760) `עבים`, dšr.t (180800) `אודם`; sšm (144990) `הוראה` (2026-12-26 harmonization);
srḫ.y (139680) `מלשין`; mj-n.tj-r ḥꜣ.t (854116) `כאמור לפני כן`; r-ḏr-n-ḥr (860763) `כרצונה`; mn.w (70510) `חוט`, šn (155940) `חבל`; ḥr-sꜣ `אחרי ש־`; twr (854576) `מזוקק`; wsr.t (858850) `החסינה`; mꜣꜣ-Ḥr (860768) `חזות־חורוס`; nb.t-rkḥ (501036) `גבירת־ההצתה` (NU9).
**Names:** Wps.t `וֶפְּסֶת`, Nsr.t `נֶסֶרֶת`, ꜣsby.t (279) `אַסְבִּית`, Mr.t (72050) `מֶרֶת`, Jwi̯=s-ꜥꜣ=s (23080) `אִיוּסְעָאס`, Ḫwꜣw (115120) `חוּאוּ`, Jn-ḥr.t-Šw (400804) `אוֹנוּרִיס־שׁוּ`, Ḥr-mr.tj (852442) `חורוס־שתי־העיניים`, Ḥr-mḫnt.j-jr.tj (852420) `חורוס־אשר־בראש־שתי־העיניים`, Ḥr-smꜣ-tꜣ.wj (858652) `חורוס־מאחד־שתי־הארצות`,
Ḥr-wr (550351) `חורוס הגדול`, Mnḥ.w `הטבח`; places: Bꜣs.t `בָּאסְט`, Ḏd.t `גֶ׳דֶת`, Zmꜣ-Bḥd.t `סְמָא־בֶּחְדֶת`, Šdn.w `שֶׁדֶנוּ`, Šn.wt `שֶׁנוּת`, Ḫꜣ-dj `חָאדִי`, Jꜣ.t-pgꜣ `תֵּל־פֶּגָא`, ꜥnḫ-tꜣ.wj `עַנְח־תָּאוִי`.
**For the finalization:** dndn is `זעם` in NU9 145.58, here `זעף` (which NU3 14 has for špt); sꜣw `ניפץ` here, `שבר` in AM, AN; mḏꜣ.t `ספר` here and in §16.3, `מגילה` in HC, UN, LR; mṯn `דרך` / wꜣ.t `אורח` hold.

### Gate reports
- 22,1, 25,21: `איפת־סות` trips the `איפה` gate, because the source writes Jpj-s,t.pl: license tla550406 / `Jpj-s,t`.
- 23,16: `כל דבר רע` trips the Re trap: the line has no Rꜥ; `license_text` joins the edge word of 23,17 (…-Rꜥw). The joined edges should not feed the traps.
- 25,15: `מוסר הוא אתכם` "he hands you over" trips the `מוסר` gate: license sjp (tla854525).

### Lessons for the guidelines
- In a litany, count lemmas by script, base against Hebrew, not only strings: it finds the one place where a verb slipped.
- A Hebrew suffix can turn a fixed noun into another word (`צילך` → `מצילך` "saves you", `מוסר` "removed" / "instruction"): test a table's words with their suffixes and prepositions before fixing them.

## BR5: the creation, telling 1 / telling 2 (translator 3; fixed before the first line)
**Limits.** Telling 1: 26,21 (after the title) – 27,6 ("to fell that evil enemy"); telling 2: 28,20 (after the same title) – 29,6 ("for the felling of Apophis"). Inside telling 2 the scribe wrote one passage twice: 28,26 `ḫpr.n=j m nṯr wꜥ` – 29,1
`{n}sn m-ḫt ḥn.tj` is copied again as 29,1 `ḫpr.n=j m nṯr wꜥ` – 29,2, with the preceding "sneezed / spat". The same Egyptian has the same Hebrew byte for byte; a line break may fall inside it.
**ḫpr** (858535) `נהיה` in every form, the infinitive `היהיות` (CH 57), but infinitive + pw `כך נהיה …` (27,2, 28,21, 29,3); **ḫpr.w** (116300) `הֲוָויָה`, construct `הֲוָויַת`, plural `הֲוָויוֹת`, always vocalized, in plene spelling (it must strip to `הוויה`, not to the substitute of the Name): plural where the scribe wrote plural strokes; **Ḫpr.j** `חֶפְּרִי`.

(R2) = the row changed by reviewer 2, with its lines.

| Clause | Telling 1 | Telling 2 | Hebrew |
|---|---|---|---|
| Who speaks | 26,21 ḏd=f m-ḫt ḫpr=f | 28,20 ḏd=f | `אדון הכל, אומר הוא אחרי שנהיה:` / `אדון הכל, אומר הוא:` |
| I and Khepri | 26,21 jnk pw ḫpr m Ḫpr.j | 28,20 ḫpr.kw m ḫpr.w n Ḫpr.j ḫpr m sp-tp.j (again 28,20–28,21, 28,23) | `אני הוא אשר נהיה כחפרי` / `נהייתי בהֲוָויַת חפרי, אשר נהיה בפעם הראשונה` |
| Being | 26,21–26,22 ḫpr.n=j ḫpr ḫpr | 28,20 ḫpr=j ḫpr ḫpr.w; 28,21 ḫpr=j ḫpr ḫpr.w pw | `נהייתי – נהייתה ההֲוָויָה` / `כשנהייתי – נהייתה ההֲוָויָה`; `כשנהייתי – כך נהייתה ההֲוָויָה` (R2) |
| All being after me | 26,22 ḫpr ḫpr nb m-ḫt ḫpr=j | 28,23 nn ḫpr ḫpr.w nb m tꜣ pn | `נהייתה כל הֲוָויָה אחרי שנהייתי` / `לא נהייתה כל הֲוָויָה בארץ הזאת` |
| The many out of the mouth | 26,22 ꜥšꜣ.t ḫpr.w m pri̯ m rʾ=j | 28,23 ḫpr ꜥšꜣ ḫpr.w m-tp-ꜥ | `רבות ההֲוָויוֹת בצאתן מפי` / `נהיה ריבוי הֲוָויוֹת מלפנים` |
| No sky, no earth | 26,22 nn ḫpr p.t nn ḫpr tꜣ nn qmꜣ sꜣtꜣ ḏdf.t m bw pwy | – | `לא נהיו השמים, לא נהייתה הארץ, לא נוצרו הקרקע והזוחלים במקום הזה` |
| Older than the oldest | – | 28,21 pꜣu̯.n=j r pꜣ.tjw jri̯.n=j … | `קדמתי לקדמונים אשר עשיתי` … |
| Knotted out of Nun | 26,22–26,23 ṯꜣs.n=j jm=sn m nw.w m nnw | 28,24 the same | `קשרתי אותם מתוך נוּן, מתוך הלֵּאוּת` (R2) |
| No place to stand | 26,23 nn gmi̯.n=j bw ꜥḥꜥ.n=j jm | 28,24 the same | `לא מצאתי מקום אשר אעמוד בו` |
| In my heart | 26,23 ꜣḫ.n=j m jb=j | 28,24 the same | `גברתי בלבי` (R2) |
| With my face | 26,23 snti̯.n=j m ḥr=j | 28,24–28,25 the same | `ייסדתי בפניי` |
| All, alone | 26,23 jri̯.n=j jr.w nb wꜥi̯.kw | 28,23, 28,25 the same | `עשיתי את כל העשויים לבדי` |
| Not yet Shu, Tefnut | 26,23 nn jšš.n=j m Šw nn tf.n=j m Tfn.t | 28,22 nn msi̯=sn + the same | `לא עטשתי את שׁוּ, לא ירקתי את תפנות` (28,22 before it: `לא נולדו הם`) |
| No other | 26,23–26,24 nn ḫpr ky jri̯.n=f ḥnꜥ=j | 28,23–28,24 the same + m bw pwy | `לא נהיה אחר אשר עשה עמי` (+ `במקום הזה`) |
| With my heart | 26,24 snti̯.n=j m jb=j ḏs=j | 28,25 snti̯.n=j m jb=j | `ייסדתי בלבי שלי עצמי` / `ייסדתי בלבי` |
| Beings of beings | 26,24 ḫpr ꜥšꜣ ḫpr.w n.w ḫpr.w m ḫpr.w n.w ms.w m ḫpr.w n.w ms.w=sn | 28,25 the first half; ḫpr.jn ms.w=sn m ḫpr.w n.w ms.w=sn; 29,5–29,6 the second half | `נהיה ריבוי הֲוָויוֹת של הֲוָויוֹת, כהֲוָויוֹת הילדים, כהֲוָויוֹת ילדיהם`; `ואז נהיו ילדיהם כהֲוָויוֹת ילדיהם` |
| The fist | 26,24 jnk pw hꜣj m ḫfꜥ=j | 28,27, 29,2 m-ḫt hꜣj.n=j m ḫfꜥ=j | `אני הוא אשר אוֹנֵן באגרופי` / `אחרי שאוֹנַנְתִּי באגרופי` |
| The hand | 26,24–27,1 dꜣdꜣ.n=j m ḏr.t=j | 28,27, 29,2 jji̯ n=j jb=j m ḏr.t=j (28,22 ṯꜣs.n=j ḏr.t=j) | `הזדווגתי עם ידי` / `בא אליי לבי בידי` (`קשרתי את ידי`) |
| The seed, the mouth | 27,1 ḫr n=j ꜥꜣꜥ m rʾ=j ḏs=j | 28,27, 29,2 ꜥꜣꜥ ḫr m rʾ=j | `נפלה לי טיפת־זרע מפי שלי עצמי` / `טיפת־זרע נפלה מפי` |
| Sneezed, spat | 27,1 jšš.n=j m Šw tfn.n=j m Tfn.t | 28,26, 28,27–29,1, 29,2 the same | `עטשתי את שׁוּ, ירקתי את תפנות` |
| Nun, the Eye behind them | 27,1 jn jtj=j Nw.w ꜣtj sn jr.t=j m-sꜣ=sn ḏr ḥn.tj + wꜣw=sn r=j | 29,2–29,3 the same without wꜣw=sn | `אבי נוּן הוא אשר גידל אותם; עיני אחריהם מאז זמן אין־תכלית` (R2) (+ `ברחקם ממני`) |
| One and three | 27,1–27,2 m-ḫt ḫpr=j m nṯr wꜥ nṯr 3 pw r=j | 28,26, 29,1 ḫpr.n=j m nṯr wꜥ nṯr 3 pw r=j | `אחרי שנהייתי כְּאֵל אחד, שלושה אֵלִים הם לי` / `נהייתי כְּאֵל אחד; שלושה אֵלִים הם לי` |
| In this land | 27,2 ḫpr.n=j m tꜣ pn | 28,26, 29,1 ḫpr nṯr.wj m tꜣ pn | `נהייתי בארץ הזאת` / `נהיו שני הָאֵלִים בארץ הזאת` |
| Joy in Nun | 27,2 ḥꜥꜥ jr=f Šw Tfn.t m nw.w wn=sn jm=f | 28,26, 29,1 … wnn=sn jm=f | `עלזו אפוא שׁוּ ותפנות בנוּן, אשר היו בו` / `… אשר הם בו` |
| Who brings whom | 27,2 jni̯=sn n=j jr.t=j m-ḫt=sn | 28,26–28,27, 29,1 jn jr.t=j jni̯ n=j sn m-ḫt ḥn.tj wꜣw=sn r=j | `הביאו הם לי את עיני אחריהם` / `עיני היא אשר הביאה לי אותם אחרי זמן אין־תכלית, ברחקם ממני` (R2) |
| My limbs | 27,2 m-ḫt jr=f smꜣ.n=j ꜥ.t=j | 28,27, 29,2 smꜣ.n=j m ꜥ.t=j pri̯=sn jm=j ḏs=j | `אחרי שחיברתי אפוא את איבריי` / `התחברתי עם איבריי; יצאו הם ממני עצמי` |
| Tears and mankind | 27,2–27,3 rmi̯.n=j ḥr=sn ḫpr rmṯ pw m rm.wt pri̯ m jr.t=j | 29,3 (serpents out of the tears) kꜣ rmi̯.n jr.t=j ḫpr rmṯ pw | `בכיתי עליהם: כך נהיו בני האדם, מן הדמעות אשר יצאו מעיני` / `אז בכתה עיני: כך נהיו בני האדם` |
| The Eye's anger | 27,3 ḫꜥr=s r=j m-ḫt jji̯=s gmi̯=s jri̯.n=j k.t m s.t=s | 29,4 ḫꜥr.n=s r=j m-ḫt jji̯=s gmi̯=s k.t rd.tj m s.t=s | `קצפה היא עליי אחרי בואה, במצאה כי עשיתי אחרת במקומה` / `… במצאה אחרת אשר צמחה במקומה` |
| The replacement | 27,3 ḏbꜣ.w=s m ꜣḫ.t jri̯.n=j | 29,4 ḏbꜣ.n=j sw m ꜣḫ.t | `תמורתה היא הזוהרת אשר עשיתי` / `המרתי אותה בזוהרת` |
| Her place on my face | 27,3 sḫnti̯ jr=f s.t=s m-ḥr=j | 29,5 the same | `קוּדַּם אפוא מקומה לפניי` (R2) |
| She rules | 27,3–27,4 m-ḫt jr=f ḥqꜣ=s tꜣ pn r-ḏr=f | 29,5 ḥqꜣ.n=s tꜣ ḏr=f | `אחרי שמשלה אפוא בארץ הזאת כולה` / `משלה היא בארץ כולה` |
| The rage to its roots | 27,4 ḫr.n ꜣd=s r wꜣb.w=s | 29,4 ḫr.n dndn=s jw wꜣb.w=f | `נפל זעמה אל שורשיה` / `נפל זעפה אל שורשיו` |
| Taken and replaced | 27,4 ḏbꜣ.n=j jṯi̯=s jm=s spri̯.n=j m wꜣb.w=s | 29,4 spri̯.n=j st m wꜣb.w=s ḏbꜣ.n=j jm=s nꜥꜥ.n=j jm=s | `*המרתי את אשר לקחה, בזו אשר הוצאתי משורשיה*` / `הוצאתי אותה משורשיה; המרתי בה, שיככתי בה` |
| Serpents | 27,4 qmꜣ.n=j ḏdf.t nb.t ḫpr nb.t jm=sn | 29,3 qmꜣ.n=j? ḥfj.w pri̯=sn m rm.wt n jr.t=j | `יצרתי את כל הזוחלים, כל אשר נהיה מהם` / `יצרתי? את הנחשים: יצאו הם מן הדמעות של עיני` |
| The gods | 27,4–27,5 msi̯.jn Šw Tfn.t Gb Nw.t … ms=sn ꜥšꜣ.t=sn | 29,5–29,6 msi̯ Šw … msi̯.jn=sn qmꜣ=sn ḫpr.w ꜥšꜣ.w | `ואז ילדו שׁוּ ותפנות את גֶּבּ ואת נוּת` … `ילדו הם את המונם` / `נולדו שׁוּ, תפנות, גֶּבּ, נוּת` … `ואז ילדו הם; יוצרים הם הֲוָויוֹת רבות` |
| My name is Magic | 27,5 kꜣ=j pw ḥkꜣ.w | 28,22 rn=j pw ḥkꜣ.w | `הכָּא שלי הוא הקסם` / `שמי הוא הקסם` |
| What it is for | 27,5–27,6 wḏ=w n=sn r ḥtm ḫft.w=j … r sḫr ḫft pfj ḏw | 29,6 šni̯=sn ḥr rn=j sḫr=sn ḫft.w=sn qmꜣ=sn ḥkꜣ.w n sḫr ꜥꜣpp | `מצווים אותם להכחיד את אויביי בגבורות אמרותיהם` … / `משביעים הם בשמי, מפילים הם את אויביהם, יוצרים הם קסמים להפלת אפופיס` |

**Changed against §16.4** (reasons): `m pri̯` an infinitive, `בצאתן` (not "that come out"); `bw pwy` `הזה` (pwy is `זה` in this papyrus, 16.7.4); ṯꜣs `קשר … מתוך נוּן, מתוך הלֵּאוּת` (the second m in apposition to the first; R2); `ꜥḥꜥ.n=j` a relative form, `אשר אעמוד בו`; `ḫpr m nṯr wꜥ`
`כְּאֵל אחד` ("as", with the lemma's use; "from one god" would need the count to run on); jr.w "what is made" `העשויים`, the figure of jri̯ kept (`מראה` elsewhere); `ההֲוָויָה` in the singular where no plural is written; `קשרתי מהם` → `אותם` with the TLA (the partitive is in the note).

## BR5 26,21–29,15 (the Book of Knowing the Beings of Re, told twice)

### Scope
72 labels. The title (26,21); telling 1 (26,21–27,6); the enemy sent back to nothing (27,7–27,19); gods, stars and mankind against him (27,20–28,3); "they shall not be there", the enemies of Pharaoh (28,4–28,9); the decree and the sun's voyage (28,10–28,15);
what is written and what is burnt (28,16–28,19); the same title and telling 2 (28,20–29,6); the enemy in the earth's keeping, and the directions (29,7–29,15; the last sentence runs into BR6 29,16). Files: `annotated-BR5.rtl.md`, `translation--intro-BR5.rtl.md`, the built `translation-BR5.rtl.md`.

### Sources consulted
The base (AED-TEI) with its lemmas and glosses; the TLA's German; the corpus: PT527, PT600, PT571, MT, MK E130–138, NU BD17 and BD85. No commentary is in the folder and none is cited. "Some have read *with Maat* for *with my face*" (note 26,23) is from general knowledge.

### Decisions
The clauses of the two tellings: the table above. Beyond it:
- **ḫpr stays one verb** although Hebrew would vary it; the notes call the event "ההתהוות / ההיהיות". **nn ḫpr** of the future (29,11) is `לא יהיו`, the same letters as nn wn: the difference is in the פירוק.
- **28,26–29,2 written twice**: kept; the two copies have the same Hebrew.
- **27,5 kꜣ=j**: `הכָּא שלי`, as written; the TLA reads the late word *kꜣ* "name", which telling 2 supports (rn=j, 28,22).
- **26,24, 28,27, 29,2 hꜣi̯** `אוֹנֵן`, plain and not coarse; the note parts it from Onan. **jji̯ n=j jb=j** `בא אליי לבי`, literal.
- **29,3** the serpents out of the tears stand on the TLA's emendation (the scribe wrote "roots" twice): `יצרתי?` and a note.
- **29,4 sw, =f**: masculine in the Egyptian; "her" for the Eye in the Hebrew, "its" for the rage, with the TLA.
- **28,6 dbdb** `מותקף`, by the table (the TLA: pierced). **28,10 ḥwn-wr.t** `העלמה־הגדולה`: "lioness" is only the TLA's gloss. **29,14 ds** `סכין`: "flint" is only the TLA's gloss.
- **28,17–28,18 sḫ.tjw / sḫ.wt** `המכים`, `(הנשים) המַכּוֹת`. **29,15 ḥsb.w** `*במשחת מלכיט*`, starred as in the TLA.
- **29,7 ꜣkr** `אכר` (UN7). **29,8 "the tears of my eye"** = mankind (27,25, with the TLA).

### Open decisions for the user
None. Uncertain and marked: 27,4 (what the Eye "took"), 27,7, 29,3, 29,15.

### Progress log
- 2026-12-23: the table of the two tellings first; then six saves, `fill` and `verify` after each.
- (a) a script matched every base word to the פירוק and every gloss to its line; another matched every German quotation to the TLA's text. (b) a script looked up every string of the table in both tellings: all found, on the right side; the two copies of 28,26–29,2 are identical. Changed: 28,6 `מנוקב` to `מותקף`.
  (c) the built file read as one text. Changed: 28,18.
- `build BR5`; `check_bible_quotes.py`: 0 problems; `verify BR5 --strict`: 1 problem, a gate false positive (below).

### The text on its own terms
- **Why tell it to a serpent?** Both tellings end in Apophis inside their last sentence: the god's children are sent to fell him (27,6), or make the spells that do (29,6). The story gives the speech its power, "my name is Magic": what brought things into being by the mouth can send one back.
- **The curses are the story reversed.** He begot in his fist (26,24), the enemy shall not copulate (29,13); he knotted things out of Nun (26,22), the enemy's seed is not knotted (27,13); he had room (28,22), the enemy's name has none (29,11); the god's name is older than the oldest (28,21), the enemy's is wiped out (27,18).
- **Telling 1** wants the beginning: no sky, no earth, no crawling things; the seed, the births by couples; the children bring back the Eye; "I made another"; it ends in a mission.
- **Telling 2** wants priority and power: four times "I was before"; the ba as partner; "my name is Magic"; the Eye brings back the children; the other eye "grew" by itself, and the god soothes the first; the births are a list; it ends in the making of spells.
- **Mankind is a by-product, and then an army**: people come from tears (27,2–27,3, 29,3), and the tears are called up against the enemy (27,25, 29,8).
- **Not from nothing**: Nun is there, slack, and the god has a father in it (27,1). The first act is thought, "in my heart".
- **28,7–28,9 the good life by its negatives**: grave, house, pool, trees, water, bread, lamp, children.
- **28,14** a quiet voyage in the middle of the fire; **28,19** "the light flees to the mountain"; **28,18** "of whom your heart is afraid": the priest's own fears go into the bundle.

### Key parallels
Shared motifs only.
- 26,22 being out of the mouth ↔ Ps 33:6; the negative description ↔ Gen 2:5 [divergence]. 26,23 "all … alone" ↔ Isa 44:24; the waters ↔ Gen 1:2 [divergence]. 26,24 [absent]. 27,3 mankind from tears ↔ Gen 2:7 [divergence].
- 28,8 no bread, no lamp ↔ Jer 25:10. 28,21 before all ↔ Prov 8:22; ↔ Isa 43:10 [divergence]. 29,7 the serpent without legs ↔ Gen 3:14 [divergence].
- 27,2 "one god … three gods" is a family's count; one sentence in the note says it is not a Trinity.

### Lines shared with other texts
26,23, 27,1, 28,22, 28,26 "sneezed, spat" ~ PT600; 26,24 the fist ~ PT527; 28,20 ~ NU4 85.4 `נהייתי מעצמי עם הנוּן, בשמי זה של חפרי`; 27,6, 29,10 "from my body" ~ MK E131; 29,6 ~ MK E135 `קסמים לנשק`; 28,16 ~ 23,6; 28,19 ~ 23,7, 23,15.

### Proposals for the shared renderings
The table's added words above. Also: ḫpr.w (116300) `הֲוָויָה` in this book; jr.w `העשויים`; ꜥꜣꜥ (35170) `טיפת־זרע`; hꜣi̯ (97400) `אוֹנֵן`; ḫfꜥ (116640) `אגרוף`; ḥn.tj (106120) `תכלית־הזמן`; snṯ (138620) `ייסד`; ḏbꜣ `המיר`, ḏbꜣ.w (183350) `תמורה`; wꜣb (42770) `שורש`; nꜥꜥ (80460) `שיכך`; sḫnti̯ (142720) `קידם`;
pꜣu̯ (58790) `קדם`, pꜣ.wtj (59140) `קדמון`, pꜣ.wt (58830) `קדמות`; sp-tp.j (132610) `הפעם הראשונה`; nb-r-ḏr (82220) `אדון הכל`; rwd (93780) `איתן`; mtr (77760) `עד`; ḫꜣw.t (113720) `מזבח`; pꜥ.t (59610) `האצולה`; rḫ.yt (95820) `העם`; ḥmw.t-rʾ (105450) `וכן הלאה`; rḫ.w-jḫ.t (860802, 860803) `יודעי־הדבר`;
mn (69660) `חלה`; my.t (69240) `מי־רגליים`; ꜥmꜥ.t (37730) `בתולה`; ḥsb.w (860804) `*משחת מלכיט*`.
**Names:** Ḫpr.j `חֶפְּרִי`, Sꜣḥ `סָאח`, Msḫ.tjw `מֶסְחֶתְיוּ`, Wsr.t `וֹסֶרֶת`, Pḫꜣ.t `פֶּחָאת`, Wꜣḏ.yt `וָאגֶ׳ת`, Ḥnbw `חֶנְבּוּ`, Pḏ.tjw-Šw `קשתי־שׁוּ`, ḥnmm.t `החֶנְמֶמֶת`, nb.t-Jšrw `גבירת־אִישֶׁרוּ`.
**For the finalization:** §16.4's strings and the gate's own test line for 26,22 (`במקום ההוא`) are superseded by the table (`במקום הזה`). The BR4 intro uses `סיפור הבריאה`, which the BR5 rule bars in notes.

### Gate reports
- 28,17: `כתבת` "you have written" trips the `תֵּבָה` gate, read as `כ` + `תבת`: license sẖꜣ. The Hebrew is kept.

### Lessons for the guidelines
- Two tellings of one story: fix a clause table first and look its strings up by script at the end; what still differs is then the text's own difference, and the notes can rest on it.
- Check quotations of the reference translation by script too, not only the Bible's.

## BR6 29,16–32,12 (the secret book of Overthrowing Apophis, and two short books)

### Scope
77 labels, 2,630 words. The secret book (29,16–32,3): its contents and the list of what goes (29,16–29,22); the fall (29,23–29,26-27); "you belong to X" (30,1–30,16); the Ennead and the fire (30,17–30,26); "you shall not come to be" (31,1–31,13); fire from the four quarters, and the water (31,14–32,2).
The Book of Overthrowing Apophis (32,3–32,6), a report to the gods; another book (32,6–32,12), against men and gods who speak against Pharaoh. Files: `annotated-BR6.rtl.md`, `translation--intro-BR6.rtl.md`, the built `translation-BR6.rtl.md`.

### Sources consulted
The base (AED-TEI), its lemmas and glosses; the TLA's German; the corpus. No commentary is in the folder and none is cited. Notes from general knowledge: Selket, Mahes, the House of Life, Apophis as an umbilical cord (only as a question).

### Decisions
- **The refrain 31,4–31,10** is `nn ḫpr=k nn ḫpr X=k` thirty times (not 27: counted by script), `לא תהיה, לא יהיה / תהיה / יהיו X`, the frame of 25,12–25,13 and 28,7–28,9. ḫpr and wn are one Hebrew future; the note at 31,4 says that the verb is the creation story's. ḏ.t stands twice (31,5, 31,9), as in the text.
- **mtw.t** `זרע` in 31,7, `ארס` in 31,10 beside the teeth (one Egyptian word: a note). **šp** (153620) "be blind" 31,10, 31,18, 31,24 `תיסמא`, against 153630 `תיספה`.
- **30,1 dbdb** `תקף`, against the TLA's "slurp". **30,18 šꜥd** of a blade `חיתוכים`, the same word as elsewhere (29,24 too), against its "swords".
- **30,19 ḥkꜣ** `קסום אתה` (the TLA: cursed); 29,24 `מקסימה אותך`. **30,20 šni̯** `מושבע`, as BR4.
- **29,22 np** `המעי` (the TLA translates "umbilical cord", its lexicon "gut"); qꜣb `הכרוך`.
- **30,13 jmi̯=k ṯꜣs** `לא תקשור`, literal: the verb of 26,22. **30,3–30,4 dp=k ṯꜣw** `טעימתך רוח`.
- **31,16–31,17** šrj taken with the ears; the TLA stops after `stop!`. **32,7** Pr-ꜥꜣ, with the TLA's translation, against its lemma ("evil"). **32,11 dšr** `אדום`: the TLA leaves it out.
- **32,10 Mꜣꜥ.t** `מַאַת`. **jwi̯=f-pw** `בא הוא` (SI B311).

### Open decisions for the user
None. Starred or with `?`: 30,18, 31,12 (sb-ꜣqꜣ-n-mdw.w=f), 31,17 (ḥmi̯ of the spear), 32,6 (Ḥw.t-msq).

### Progress log
- 2026-12-23: six saves, `fill` and `verify` after each. (a) every base word in the פירוק, every gloss in its line, every German quotation in the TLA's text: by script. (b) the last pass over BR4–BR7, below. (c) the built file read as one text; names unvocalized after their first occurrence.
- `build BR6`; `check_bible_quotes.py`: 0 problems; `verify BR6 --strict`: 2 problems, gate false positives.

### The last consistency pass, BR4–BR7 (324 lines)
Three scripts: every lemma of the table, base against Hebrew; every phrase that recurs, its Hebrew side by side; every other lemma that occurs twice or more, with its Hebrew. No verb of the litany was found missing or doubled. Drifted and fixed:
- BR4 25,5 `קולה אתכם` → `קולה היא אתכם` (as 25,9); BR4 26,9 `קודקוד` → `קדקוד` (BR1, BR3, NU9). BR5: nothing.
- BR6, drafts brought back to BR4's word: `אחורה לך` → `אחורה` (ḥꜣ=k alone); `אשר־בְּאוֹן` → `אשר בְּאוֹן` (23,21); `דום` → `שתוק` (24,13); `נס` → `מוט` (26,10); `דרכיך` → `אורחותיך` (26,13); `תהלך` → `תשוט` (26,15); `אוחזים` → `לוכדים` (22,20); 30,21 `בפניך` → `בקדמת־גופך` (23,18).
Left on purpose: ḏbꜣ `חסם` (26,13) / `המיר` (BR5); ḥtp `נח` / `נחת`; ḫpr.w `צורה` of the enemy / `הֲוָויָה` of the god; the r of protection `מפני` (32,11) / of the enemy `נגד`.

### The text on its own terms
- **A secret book with a table of contents** (29,16–29,17): "no eye shall see it", and the user's instructions beside it.
- **Belonging as punishment** (30,6–30,16): the one who has no place gets a dozen owners.
- **The serpent that eats itself** (29,22, 30,16) is a punishment, and the figure of 32,44 is this line drawn.
- **The creation run backwards** (31,4–31,10): thirty members, from the ba to "any place where you are".
- **The map of Egypt closes on him** (31,21–31,22): Sothis and Anukis, Wadjet, Ha, Sopdu.
- **Fire, then water** (31,14–32,2): "the water from which you came": the only plain word on where he comes from.
- **The last book forgets the serpent** (32,6–32,12): the battle for the sun is the battle for the kingship, against voices and eyes; it ends with every one in his place, and the mk.t of the Raw-eater (27,19) is now Re's (32,10).

### Key parallels
Shared motifs only: 30,26 a sleep without waking ↔ Jer 51:39; 31,1 the fish-trap on the head ↔ Job 40:31; 31,10 the teeth, the venom ↔ Ps 58:7, 58:5; 31,18 "you shall die, you shall not live" ↔ Ps 118:17; 31,25 the god as author of evil ↔ Isa 45:7; 32,2 sinking and not rising ↔ Jer 51:64.

### Lines shared with other texts
31,24 ~ 27,8 (the names of the Eye); 31,26 ~ 24,3; 31,3 ~ 27,13; 32,6, 32,11, 32,12 ~ 28,15; 32,9 ~ BR3 19,14.

### Proposals for the shared renderings
The table's "Settled in BR6". Also: pr-ꜥnḫ (550421) `בית־החיים`; štꜣ (400452) `נסתר`; ḏꜣjs (182000) `מאמר`; mẖtw (74690) `קרביים`, qꜣb (159270) `מעיים`; ḫꜣy.tjw (860812, 860814) `שדי־המגפה`; ꜥḫ (40500) `כירה`; ḫnm (854533) `הריח`; twt (170470) `דמות`; qꜣ.j (159670) `תואר`; grg (168020) `ציוד`; gnn (167540) `רפה`; jdi̯ (33890) `חירש`; ẖn.w `חותרים`; wjꜣ-n-ḥḥ `צי־אלפי־האלפים` (CH);
ḫrw.yw (120070) `אנשי־ריב`; mki̯ `נצר`, mk.t (76880) `הגנה`; snḫḫ (138000) `הצעיר`; ḏꜣḏꜣ.t (854673) `מועצה`; Mr-nḫꜣ.wj `תעלת־שתי־הסכינים` (NU8).
**Names:** Srq.t `סֶרְקֶת`, Mꜣj-ḥsꜣ `מָאחֶס`, ꜥnq.t `עַנְקֶת`, Ḥꜣ `חָא`, Sḫm (Letopolis) `סֶחֶם`, P-Dp `פֶּ־וּדֶפּ`, Ḥw `חוּ`, Sjꜣ `סִיָא`, Jmn-m-jp.t=f `אָמוֹן־בְּאִיפָּתוֹ`, Jwn.w-šmꜥ.w / -mḥ.w `אוֹן־הדרום` / `אוֹן־הצפון`.

### Gate reports
- 29,26 (and BR7 32,44, 32,46): `נחש` for ḥf: license tla104390; the papyrus writes `ḥf`, the gate looks for `ḥfꜣw`.
- 32,7: `רוח הצפון` for mḥ.w (73860), as NF 28.

### Lessons for the guidelines
- After a long litany, compare the Hebrew of every recurring phrase, not only of the listed verbs: all the drift was in words nobody had put in the table.

## BR7: the names of Apophis, and the frame of the hymn (translator 3; fixed before the first line)
**The rule for a name.** (1) If the TLA gives its sense and that sense is an ordinary word, the name is translated, with the word the litany's table or the corpus already has. (2) If the TLA itself marks the sense as doubtful, "(?)", the translation stands in asterisks. (3) If the TLA only transcribes it, the name is transcribed and vocalized,
and the note says it is opaque. `ꜥꜣpp ḫr` is `אפופיס הנופל` in all 29 names and in the figures; `ḫr` as a statement is `נפול` (33,14). One lemma has one Hebrew (500299: nos. 8 and 23; the TLA doubts the sense at no. 8 but not at no. 23, so neither is starred). The same rule moves the dossier's `בֶּצ׳` (32,45 bṯ, "poisonous snake") to `הארסי`.

| No. | Line | Name | tla | TLA's sense | Hebrew | |
|---|---|---|---|---|---|---|
| 1 | 32,14 | mnšd | 71390 | Zerfleischter (?) | `*הקרוע*` | sense? |
| 2 | 32,15 | ḏwḏw | 183100 | sehr Böser | `רַע־הרעים` | sense |
| 3 | 32,16 | ⟨n⟩ḥꜣ-ḥr | 86020 | Wildgesicht | `אֲיֹם־הפנים` | sense |
| 4 | 32,17 | hmhm,dj | 98510 | Brüller | `השואג` | sense |
| 5 | 32,18 | ḏw-qd | 871019 | Bösartiger | `רַע־האופי` | sense |
| 6 | 32,19 | qrnr | 161750 | Qerner(?) | `קֶרְנֶר` | opaque |
| 7 | 32,20 | yw~bꜣ~ny | 23750 | Yubani(?) | `יוּבָּנִי` | opaque |
| 8 | 32,21 | ꜥmꜣ | 500299 | Verschlinger (?) | `הבולע` | sense |
| 9 | 32,22 | wbꜣ-jdb.pl | 860978 | der die Ufer heimsucht | `פורץ־הגדות` | sense |
| 10 | 32,23 | sjꜣ,d(j)-tꜣ | 860980 | Verstümmler des Landes | `מקצץ־הארץ` | sense |
| 11 | 32,24 | ḫrw,{wtj}⟨y⟩ | 860993 | Aufrührer | `הרועש` | sense |
| 12 | 32,25 | knm,tj | 164870 | (Sohn) der Finsternis | `בן־החושך` | sense |
| 13 | 32,26 | štꜣ | 860769 | 'Schildkröte' | `הצב` | sense |
| 14 | 32,27 | srm | 139520 | Serm(?) | `סֶרֶם` | opaque |
| 15 | 32,28 | sḫm-ḥr | 500227 | Machtgesicht | `תקיף־הפנים` | sense |
| 16 | 32,29 | wntj | 47150 | Usurpator | `הכובש` | sense |
| 17 | 32,30 | krjw-mmtj | 860981 | Kar-memti (?) | `קָרִיוּ־מֶמֶתִי` | opaque |
| 18 | 32,31 | ḫsf-ḥr | 860982 | Abweisenden Gesichtes | `הודף־הפנים` | sense |
| 19 | 32,32 | sbꜣ-n-sbꜣ | 131170 | Seba-en-Seba(?) | `סֶבָּא־אֶן־סֶבָּא` | opaque |
| 20 | 32,33 | ẖꜣk-jb | 860983 | Übelgesinnter | `נְלוֹז־הלב` | sense |
| 21 | 32,34 | ḫꜣ~n~rʾ-ꜥꜣ | 860984 | großer Heiserer - andere Lesart: Syrer | `*הצרוד הגדול* – נוסח אחר: איש־חָארוּ` | sense? |
| 22 | 32,35 | nꜥy | 80510 | sich Windender | `המתפתל` | sense |
| 23 | 32,36 | ꜥm | 500299 | Verschlinger | `הבולע` | sense |
| 24 | 32,37 | tw~rw~⟨ꜥꜣ⟩ | 860986 | Wurm | `התולעת` | sense |
| 25 | 32,38 | yw~bꜣ~⟨tʾ⟩ | 23310 | Vernichteter(?) | `*המשמיד*` | sense? |
| 26 | 32,39 | wꜣ,y | 42600 | Unheil Sinnender | `החורש־רעה` | sense |
| 27 | 32,40 | ḫꜣ~rw~bw-ḏw | 860987 | üble Gestalt | `צורת־הרוע` | sense |
| 28 | 32,41 | sꜣ,w | 126310 | Gefangener(?) | `*השמור*` | sense? |
| 29 | 32,42 | sbj | 131530 | Frevler | `המורד` | sense |

In the figures: bṯ (58320) `הארסי`; štꜣ-mdw.w (860988) `נסתר־הדברים`; ꜥꜣ~gꜣ~rw~yw~wꜣ~bꜣ (860989) `עָאגָרְיוּבָּא` (opaque).

**The hymn: 33,1–33,18**, from the heading `Hymning Re after these things` to the colophon `jwi̯=f-pw`. Its frame: address (33,1–33,3) · "come, Re, see me with your eyes": `בוא נא, רַא, תחזה … בעיניך` (33,4–33,5, again 33,8–33,9) · report on the enemy, `מפיל אני`, `משמיד אני` · blessing in the stative, `X אתה`, the negative of the litany's `X אתה` (33,10–33,12) · Apophis's mistake (33,12–33,14) · joy (33,14–33,15) · the four vindications.
The words of joy: ršw (96220) `שמחה` (the corpus's word: NH, AN, IP), ꜣw.t-jb (42) `שמחת־לב`, ꜣwi̯ of the heart (49) `רחב`, nḏm (500020) `נעם`. BR1's ḥꜥj, hnw, ḫntš, ṯḥḥw.t **do not occur** in the hymn, so `עלז`, `צהל`, `חדה` are not used in it.

## BR7 32,13–33,18 (the names of Apophis, the figures, the hymn)

### Scope
60 labels, 497 words: the names (32,13–32,42), the figures to draw and burn (32,43–32,54), the hymn (33,1–33,18). Files: `annotated-BR7.rtl.md`, `translation--intro-BR7.rtl.md`, the built `translation-BR7.rtl.md`; `translation--head.rtl.md` for the whole project.

### Sources consulted
The base, its lemmas; the TLA's German; the corpus; the dossier's AP (32,43–32,45, 32,50).

### Decisions
- The names and the hymn's frame: above. **32,15 ḏwḏw** `רַע־הרעים` keeps the doubling. **32,34** two readings, the scribe's own. **32,37 tw~rw~ꜥꜣ** `התולעת`; the likeness to `תּוֹלָע` is only noted.
- **The dossier's lines, all four changed:** 32,43 `הכרע` → `הפל`; 32,44 `ושים` → `ותן` (rdi̯); 32,45 `בֶּצ׳` → `הארסי`; 32,50 `מסוכן־הפנים` → `אֲיֹם־הפנים`. Marked `[סטייה מן התיק: …]`. The half brackets ⸢ ⸣ are not carried.
- **32,51 mꜣ-ḥḏ** `דישון לבן` (the white oryx; `ראם` is smꜣ's, NU1 17.94).
- **33,1-2** `נהייתה כל הֲוָויָה אחרי שנהיה` = 26,22 in the third person. **33,3 nṯri̯** `של אֵל`. **33,8 sp-2** the intensifier, `בשמחה, בשמחה`; **33,11 sp 2** the direction, `– פעמיים`.

### Open decisions for the user
None. Starred names: nos. 1, 21, 25, 28.

### Progress log
- 2026-12-23: the names' rule first, then three saves; the passes with BR6. `build BR7`; `check_bible_quotes.py`: 0 problems; `verify BR7 --strict`: 2 problems, both the gate on `נחש` (BR6).

### The text on its own terms
- **A list made to be erased**: the title says "who shall not be", and no name is written without "the Fallen".
- **Word, picture, fire**: what the spell said (30,16) the painter draws (32,44) and the flame finishes.
- **The hymn gives back what the litany took**: house, body, cities, children, sailing; the same `– twice` that beat (31,11) now blesses (33,11).
- **"He thought you were far from him"** (33,12–33,13): the serpent's one thought in the whole book, and a wrong one.
- **The last victor is Thoth**, lord of the god's words: the writing wins.

### Key parallels
32,44 ↔ Isa 27:1; 32,50 ↔ Ezek 32:2 [divergence]; 33,11 new every morning ↔ Lam 3:23; 33,13 the evil turned on its planner ↔ Ps 7:17.

### Lines shared with other texts
33,1-2 ~ 26,22, 28,23; 33,15 ~ 26,19; 33,15-16 ~ 22,1, 22,17; 32,50 ~ WE 4,1 (nḥꜣ).

### Proposals for the shared renderings
The names' table; ṯz.t (860994) `פסלון־הקללה`; mtn (77560) `רישום`; sꜣḫ.w (127220) `לחשי־האָח` (NU9); mnḫ (71080) `מצטיין`, `מצוין`; ḥzi̯ (109620) `שיבח`; ḏdi̯ (854593) `התמיד`; ꜥḏ (41890) `תקין`; rnpi̯ (95000) `התחדש`; grg (854571) `כונן`; wꜣs (43410) `חרב`; wꜣi̯ "plot" (42420, 42600) `חרש`; qn (160970) `עבירה`; mdw-nṯr `דברי־האל`; Wꜣmm.tj `וָאמֶמְתִּי` (BD 42).

### Gate reports
See BR6.

## Independent review (Round 11 run 3, reviewer 1): BR1, BR2, BR3

All 597 lines read against the base (`data`, the morphology, `tr`); every change and every second opinion is a `- **סקירה:**` bullet of its
entry. `verify --strict` 0 problems and 0 repeated-line differences in the three keys; `check_bible_quotes.py` 0 problems. **Lines changed: BR1 19 of 455, BR2 0 of 41, BR3 0 of 101.**
Where this section differs from "BR1 … Decisions" above (3,1; ḫsf; 11,9; 13,1), this section holds.

### BR1: the lines changed
| Kind | Line | Old → new | Reason |
|---|---|---|---|
| sense | 2,19 = 6,21 | `סֵת נהדף` → `סֵת יוּסַּר` (`בשל כל הרע אשר עשה.`) | the verb is the editor's own supplement, in the sense "punished"; with *m* + the misdeed ḫsf is `ייסר` in PE, PH, MR (§14.6). 4,5, 4,9, 5,3, 5,20 stay `הדף`; 4,7 too, beside 4,5 |
| sense | 3,1 | `*נגררה גרירה*` → `*הובאה ההתקפה*` | sṯꜣ.w (148870) is `התקפה` in AH 2,3, sṯꜣ `הובא` in NF 4, 11; the old line said nothing to a reader. The pun is in the note |
| voice | 11,9 | `היה ראש למקדשנו!` → `קַדֵּם את מקדשנו!` | sḫnti̯ is a causative with an object, as 16,3 and PH 8,5 |
| tense | 4,15 | `מכה הוא` → `היכה הוא` | one narrative with 4,13–4,14; its parallel 5,6 is a sḏm.n=f |
| mood | 6,2, 14,28 | `מוגן אתה` → `תהיה מוגן` | sḏm=f, a promise; the stative is 13,12 |
| one lemma, one Hebrew | 11,12 | `זעמך` → `זעפך` | dndn is `זעף` in BR5 29,4 (§16.7.5); `זעם` is ꜣd's |
| | 13,1 | `לברך` → `לקבל` | nḏ (90910), as 12,20 |
| | 10,19 | `בקרבתך` → `בהתקרבך` | ḫsf.w "approach", as NU9 144.35; the old word reads "beside you" |
| doubt marked | 3,16, 7,19, 10,17, 13,25, 15,20 | the same words, now starred | the clean text gave them as certain |
| vocalized | 3,17, 8,1, 12,18, 16,11 | `תִּיגַּע`, `עוּף`, `שְׁאַף`, `פְּתַח` | read as "grow weary", "poultry", "he aspired", "he opened" |

### The refrains and the speakers
Checked in every copy: `תבוא` is always jwi̯=k (sḏm=f, a wish; written jw=k in 2,18, and rightly read so), `בוא` always the imperative mj; `לא תירא` always nn sḏm=f; `ישמור` where *r* is written or supplied, `שומר` in 2,13, where it is not; `ונחזה` / `ואחזה` follow the
number of the suffix. Genders and persons (one sister, two, the priest, the townspeople) agree with the base throughout.

### Second opinions on the doubtful readings
- **3,16 mḥi̯**: everywhere else "care" takes a preposition (ḥr, n); here it has a direct object, as "flood" does. The syntax favours "I flood this land (with tears)"; the base's lemma is "care", so the line stands, starred, with the other reading in a new footnote. **7,11**: *n* supports "care".
- **7,19**: "a woman before them, though he is a male" (the hidden child) is as possible as the TLA's "against this man". **7,23**: ꜥꜣ is masculine and fits the written mꜣṯ, not the emended pr.t: probably a variant ("great brooding"), not a slip; the emendation is followed.
- **8,11, 9,21 jꜣr.t**, **15,13–15,14 bt**: starred rightly. **10,17**: also "Imi-sehti – his heir is against you", without the unwritten "and". **11,10**: tm is the verb "cease" here, not "lest"; `(פן)` is rightly in brackets.
- **13,4 ḏr**: the TLA gives it a lemma of its own ("so that"); elsewhere in the Songs ḏr is "because", which also gives good sense. **13,25**: wr is the title "the Great One"; "the Great One is against you" is as good as "greater than you". **15,20**: a word attested once. **17,7**: "bore a male" / "acted the man" cannot be decided; the Hebrew keeps both.
- **BR2 28**: the apposition is right. **BR2 35**: jꜥb "gather" is right. **BR3 18,25, 19,16**: starred rightly. **19,30**: the emendation is likely (19,28 already explains Wadjet; HC 24). **20,17**: `חגוג` is right. **21,3**: a wish (beside the promise of 21,2; the past of 21,4 is written with *n*).

### Notes and intros
- A sentence at the head of each annotated file says that the notes on myth, cult and custom rest on common knowledge. Claims that said more than the lines were softened or cut: BR1 1,2, 1,6, 2,10, 2,12, 5,19, 5,20, 5,26, 6,15, 7,7, 7,8, 9,28, 13,25, 15,5, 16,17; BR2 8, 14-15, 24, 34, 39; BR3 18,1, 18,21 (and its footnote), 20,16, 20,33; one clause in each intro.
- Descriptions in the Bible's reserved words: `רעיה` (3,14, 7,2, 7,7, 15,5), `צודק` (6,15, 7,5), `נכרת` of the name (the intro of BR2) replaced. 15,20 `ואין בלעדיו` had no parallel recorded: ישעיהו מה:כא, [divergence].
- Emendations followed silently are now told: BR1 2,21, 6,20, 7,14, 8,8, 8,9, 9,2, 9,4, 9,22, 10,9, 12,7, 13,10, 13,27, 14,8, 16,13; BR2 28, 29–32, 39; BR3 18,13, 18,24, 20,24, 21,2, 21,3.
- "כמו כאן" said of a TLA past that we render as a present: corrected at BR1 11,7, 17,6 (other slips of this kind may remain).

### Left for the lead
- Not changed, because the word also stands in BR4–BR7: the noun `עליצה` for ḥꜥꜥ (BR1 16,28; BR4 22,3, 22,8, 26,19) beside the verb `עלז`. nnw (84700) is `לאות` in BR1 11,9, `רפיון` in BR5 26,23.
- §16.7.2–16.7.3 to amend: ḫsf `הדף`, but "punish" `ייסר` (2,19, 6,21); sṯꜣ.w `התקפה`; sḫnti̯ `קידם`; nḏ (90910) `קיבל`; dndn `זעף`; ḫsf.w `התקרבות`.
- The parallels index was not rebuilt (one new row, BR1 15,20; the Hebrew of 12,18 changed by its niqqud).

## Independent review (Round 11 run 3, reviewer 2): BR4, BR5, BR6, BR7

All 324 lines read against the base (`data`, the morphology, `tr`); every change of sense or grammar and every second opinion is a `- **סקירה:**` bullet of its entry (a word that was only vocalized has none). By script: every base word
against the פירוק, every gloss against its line, every repeated phrase with its Hebrew side by side, every lemma id against the rest of the corpus. `verify --strict` 0 problems and 0 repeated-line differences; `check_bible_quotes.py` 0 problems.
**Lines changed: BR4 16 of 115, BR5 21 of 72, BR6 17 of 77, BR7 4 of 60 (58 of 324).** Table rows changed: six of the clause table, and in the litany's table two rows amended and two added, all marked (R2). Where this section
differs from the translator's "Decisions" and "Proposals" above, this section holds.

### The lines changed
| Kind | Lines | Old → new | Reason |
|---|---|---|---|
| sense | BR5 26,23, 28,24 | `קשרתי אותם מתוך נוּן, ברפיון` → `מתוך נוּן, מתוך הלֵּאוּת` | the old line reads "I tied them loosely"; the second m is in apposition. nnw (84700) is **one word** here and in BR1 11,9: `לאות` in all three places |
| sense | BR5 26,23, 28,24 | `הייתי לאָח בלבי` → `גברתי בלבי` | the verb ꜣḫ (200, "become effective"), not the noun "akh" (203); keeps the root of ꜣḫ.w `גבורות` |
| sense | BR5 27,1, 28,27, 29,1, 29,3 | `תכלית־הזמן` → `זמן אין־תכלית` | in Hebrew the old phrase is the end of time; ḥn.tj is duration without limit (SI B212) |
| sense | BR5 27,3, 29,5 | `קוּדַּם … על פניי` → `לפניי` | "preferred to me"; m-ḥr (65170) is `לפני`, as 32,7–32,8. The forehead is in the note |
| sense | BR5 28,22, 28,18, 28,24 | `רחבתי בה, …; לבדי;` → `היה לי מרחב בה, …, לבדי;`; `ככל אויב` → `כל אויב`; `עם הבָּא` → `בבָּא` | "had room"; the stative belongs to "I knotted"; m of identity; m of means (the partner's word, ḥnꜥ, stands in the same line) |
| sense | BR6 29,24, 30,19 | `מקסימה אותך`, `קסום אתה` → `מטילה בך קסם`, `מוטל בך קסם` | the old words are praise in Hebrew |
| sense | BR6 30,5, 30,18, 31,13, 31,16–31,17; BR7 33,3, 33,13 | `אין צעקתך; הוֹי,` → `אין צעקתך "הוֹי";` · `בחיתוכים` → `בכלי־חיתוכם` · `להניח את לבה` → `למען ינוח לבה` · `סגור אפוא את / חירשות אוזניך` → `סגור אפוא: / חֵירְשׁוֹת אוזניך` · `של אֵל הלב הזה` → `(לב) של אֵל הוא הלב הזה,` · `עשה הוא חרישת רָע` → `חרש הוא רָעָה,` | jhꜣy is a noun here; a tool in the hand, with its suffix; readings a Hebrew ear got wrong |
| preposition | BR4 22,8 | `שולט … באויבך` → `על אויבך` | sḫm r, not sḫm m |
| conjunction | BR4 23,7, 23,13, 24,20, 26,4, 26,5; BR5 28,19 | `מול רַא, כשהוא …` → `כאשר רַא …` | ḫft Rꜥw + sḏm=f, a clause of time (the TLA: *wenn*) |
| tense | BR5 28,20, 28,21 | `נהיה אני – נהיית ההֲוָויָה` → `כשנהייתי – נהייתה ההֲוָויָה`; `זו היהיות ההֲוָויָה` → `כך נהייתה ההֲוָויָה` | two sḏm=f in balance, in a past story; infinitive + pw as `כך נהיו בני האדם` (27,2) |
| tense | BR5 28,6, 28,21, 28,24; BR4 26,9; BR7 32,44 | `ערץ הוא` → `עורץ הוא`; `עושה אני` → `עשיתי אני` (twice); `יוצאת` → `יצאה`; `ואז עושים` → `יעשו` | sḏm=f of the litany / in a past story; the one stative among 26,9–26,10; sḏm.ḫr=tw an instruction (BR1 1,2) |
| voice | BR4 23,6 | `תאמת את קול רַא` → `מאומת קול רַא` | no subject is written; the same form as 27,20 |
| mood | BR6 30,11-12, 30,13, 30,19 | `לא תפליג`, `לא תשוט`, `לא תהיה`, `לא תקשור`, `לא תתקוף` → `אל …` | jmi̯=k is a prohibition, as 25,12–25,17 |
| omitted word | BR4 26,14 | `עושים בך` → `עושים הם בך` | =sn |
| brackets | BR6 29,18, 30,21, 32,11 | `תומכיו` → `[תומכיו]`; `[בקסמי]` → `בקסמי`; `[כל]` → `כל` | the stem lost; the stem written; ⟨ ⟩ is never carried over |
| one lemma, one Hebrew | BR4 26,6; BR6 30,21 | `הספינה` → `האונייה`; `הידד` → `הוֹי` | dp.t (AM, SS); jhꜣy (30160), as 22,15 |
| reserved word | BR6 30,26 | `תתעצב` → `תִּדְאַב` | the root עצב (§5.1) |
| doubt marked | BR4 22,18–22,19 | `של אשר חבל בעצמו, אשר שוסף גרונו`, now starred | the clean text gave it as certain |
| vocalized, or moved for clarity | BR4 22,7, 25,5, 25,9, 26,9, 26,13; BR5 27,6, 27,23, 28,16, 29,7, 29,13, 29,14, 29,15; BR6 30,9, 30,23, 31,21, 31,22; BR7 33,14 | `רוֹגֵז`, `קוֹלָה`, `וֶפְּסֶת`, `הַמְּצַווֶּה`, `מְצוּוֶּה`, `הָרַע`, `מְחַץ`, `אָכֶר`, `וּמַרְאֵי`, `וֹסֶרֶת`, `מִצֵּאתְךָ`, `הַמְּצַוּוֹת`, `הוֹי`; `מיד הָאֵלִים` → `הָאֵלִים מייד` | read as "rage", "her voice", "commandment", "farmer", "mirrors", "she found you", "from the hand of the gods" |

### The refrains and the tables
- The refrain 31,4–31,10: thirty members, each in the base's order, ḏ.t twice. sp 2 and sp 4: none missing. The two copies of 28,26–29,2 are still identical.
- The 29 names: each checked against the TLA's lexicon and its translation; no change. No. 8 needs no star (the lexicon has no question mark, and nos. 8 and 23 are one lemma); no. 11: the lexicon says "Lärmmacher", so `הרועש`; no. 24: "Wurm", without doubt; the stars of 1, 21, 25 and 28 are right.

### Second opinions on the doubtful readings
- **22,2 dp**: "taste". The form is active with "you", and the book has its own verb for spitting; "spit" would need a passive. **22,18–22,19**: nkn=f sw ḏs=f may be a clause of its own, "he wounds himself, his throat is cut", said of Apophis, who bites his own flesh in 29,22 and 30,16.
- **23,13 rdi̯**: the supplement is likely (23,11–23,12); starred rightly. **23,18, 26,8, 26,17**: starred rightly; 26,17 may also be "nor (shall) your removal (be remembered)", with the TLA.
- **27,4**: "in this one" is the new, glowing Eye (29,4 supports it); what the first Eye "took" is not said. **27,5**: the base's lemma is kꜣ "name" (162900), and telling 2 has rn=j; but the papyrus itself calls Heka "the ka of Re" (32,4), so `הכָּא שלי` stands. **27,7**: likely; the question mark stays. **29,3**: rests on 27,4; the question mark stays.
- **`כְּאֵל אחד`**: right, the same ḫpr m as `נהיה כחפרי`. **`ייסדתי בפניי`**: literal; the note has the alternatives.
- **29,22 np**: `המעי`, with the base's lexicon and "of the bowels" in the same line. **30,1 dbdb**: "attack"; "slurp" is only a gloss for the blood. **31,10 šp**: "be blind" ("you shall not see" follows). **31,18 šp**: the base says "be blind", but the fixed pair šp=k + dm / tm (26,20, 30,2, 30,15, 30,22) is always "perish", so `תיספה` is as likely. **31,24**: "be blind".
- **31,12, 31,17 (ḥmi̯), 32,6**: starred rightly; for 32,6 compare msq.t, a region of the night sky (NU1 17.99). **32,7**: "singing against him" is the base's own sense. **32,11 dšr**: `אדום` is right.

### Notes and intros
- A sentence at the head of each annotated file says that the notes rest on common knowledge. Claims softened or cut: BR4 22,9, 22,10, 22,16, 23,8 (the hour of the attack), 23,10 (a "thorny" plant), 23,15, 26,4; BR5 28,24 (the ba as a partner; also in the intro); BR6 30,10, 31,11.
- `הבריאה`, `הבורא` of the Egyptian became `ההתהוות` or the god's name (BR4 22,2, 23,3, 25,1, 25,22, 26,20 and its intro). `נפש`, `נשמות`, `תורה`, `נכרתים` replaced (BR4 26,17; BR5 27,2, 29,6; BR6 30,13; BR7 33,8). The head of the whole: Seth is Osiris's enemy in the Songs, not his "murderer" (the Songs never say it straight out).
- "כמו כאן" said of a TLA past that we render as a present may remain in places.

### Left for the lead
- **The dossier** (17 lines, all with their marks): changed after the translator's revision – 26,9, 26,13, 26,14, 32,44.
- **§16.7.5–16.7.7 to amend:** nnw `לאות` (not `רפיון`); ꜣḫ.n=j m jb=j `גברתי בלבי`; ḥn.tj `זמן אין־תכלית`; m-ḥr `לפני`; ḥkꜣ (verb) `הטיל קסם ב־`; nqm `דאב`; jmi̯=k `אל`; ḫft + sḏm=f `כאשר`; infinitive + pw `כך נהיה`; šꜥd in the hand `כלי־חיתוך`; dp.t `אונייה`. §16.4 has the superseded drafts.
- **For the harmonization:** nn.wt `רפיון` in NU5 64L.36, if it is the same word as nnw; mds `ערץ` (UN7, NU9, here): `ערוצים אתם` (25,6), `ערוץ אתה` (31,11) can be heard as "channels"; the noun `עליצה` beside the verb `עלז` (reviewer 1).
- **Gate:** `תתעצב` passed; the pattern for the root עצב does not catch the hitpaʿel.
- The parallels index was not rebuilt (the texts of 22,10, 23,15, 26,17 changed slightly; no row added or removed).

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (BR1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1,1 | ḥꜣ,t-ꜥ-m ḥw,t.pl n,w ḥ(ꜣ)b Ḏr,tj.du jri̯ m pr Wsjr ḫnt,j-jmn,tt.pl nṯr-ꜥꜣ nb-ꜣbd m | ראשית הבתים של חג שתי הַדַּיּוֹת, הנעשה בבית אוֹסִירִיס, אשר־בראש־המערביים, האל הגדול, אדון אַבְּגֶ׳ו, | `וְהִנֵּה שָׁם הַנָּשִׁים יֹשְׁבוֹת מְבַכּוֹת אֶת הַתַּמּוּז` (יחזקאל ח:יד) | equivalent | נשים המבכות אל מת בבית מקדש, במועד קבוע. מוטיב משותף (שם אל מסופוטמי), לא מקור. |
| 1,3 | ḥꜥ,(w) nn wpi̯ =sn ḫsr šn n ḥꜥ,(w) =sn mḏḥ tp =sn m sr | גוף, לא נפתחו הן; הוסר שיער גופן, ראשן חבוש פאה, | `וְהֶעֱבִירוּ תַעַר עַל כָּל בְּשָׂרָם` (במדבר ח:ז) | equivalent | הסרת שיער הגוף כטהרה לפני עבודת הקודש, שם ללויים. |
| 1,3 | ḥꜥ,(w) nn wpi̯ =sn ḫsr šn n ḥꜥ,(w) =sn mḏḥ tp =sn m sr | גוף, לא נפתחו הן; הוסר שיער גופן, ראשן חבוש פאה, | `וַיִּפְתַּח אֶת רַחְמָהּ` (בראשית כט:לא) | equivalent | "פתיחה" כלשון ללידה ראשונה; כאן שלילתה. |
| 1,4 | [_]? sr m ꜥ.du.wj =sn mtn rn =sn ḥr rmn.du =sn r ꜣs,t Nb,t-ḥw,t | […] תוף בידיהן; שמותיהן רשומים על כתפיהן: אִיסִיס, נֶפְתִּיס. | `וַתִּקַּח מִרְיָם הַנְּבִיאָה אֲחוֹת אַהֲרֹן אֶת הַתֹּף בְּיָדָהּ` (שמות טו:כ) | equivalent | אשה, אחות, ותוף בידה, בראש שירה פולחנית. |
| 1,4 | [_]? sr m ꜥ.du.wj =sn mtn rn =sn ḥr rmn.du =sn r ꜣs,t Nb,t-ḥw,t | […] תוף בידיהן; שמותיהן רשומים על כתפיהן: אִיסִיס, נֶפְתִּיס. | `וְנָשָׂא אַהֲרֹן אֶת שְׁמוֹתָם לִפְנֵי יְהוָה עַל שְׁתֵּי כְתֵפָיו` (שמות כח:יב) | equivalent | שמות על הכתפיים בעבודת הקודש; שם נושא הכוהן שמות של אחרים, וכאן השם הוא זהותה של הנושאת. |
| 1,7 | ḏd-mdw.pl jn ẖr,(j)-ḥꜣb,t-ḥr,(j)-tp n pr pn | דברים לאמר, בפי הכוהן־הקורא החרטום של הבית הזה: | `וַיִּקְרָא אֶת כָּל חַרְטֻמֵּי מִצְרַיִם` (בראשית מא:ח) | cognate | `חַרְטֹם` הוא *ḥrj-tp*, תוארו של הכוהן הזה עצמו (מלה שאולה מן המצרית). |
| 1,8 | ꜥꜣ-n-p,t-n-tꜣ sp 4 | גדול השמים והארץ – ארבע פעמים. | `קֹנֵה שָׁמַיִם וָאָרֶץ` (בראשית יד:יט) | equivalent | "שמים וארץ" כתואר האל; צורת תואר נפוצה במזרח הקדום. |
| 1,10 | ḥwn-nfr mj r pr =k | העלם היפה, בוא אל ביתך! | `עַד שֶׁהֲבֵיאתִיו אֶל בֵּית אִמִּי` (שיר השירים ג:ד) | equivalent | האהוב המובא הביתה. מוטיב משותף; כאן הבית הוא מקדשו של המת, והבקשה היא שיחזור. |
| 1,11 | ḏr-ꜥ sp-2 nn mꜣꜣ =n tj | מכבר, מכבר לא חזינו אותך. | `בִּקַּשְׁתִּיו וְלֹא מְצָאתִיו` (שיר השירים ג:א) | equivalent | הגעגוע לאהוב שאיננו. מוטיב משותף. |
| 1,14 | ḥwn-nfr šmi̯ n(n) nw | העלם היפה, שהלך בלא מועד; | `לָמָּה תָמוּת בְּלֹא עִתֶּךָ` (קהלת ז:יז) | equivalent | מוות לפני הזמן באותו ציור: "לא בעת". כאן אומרים "הלך" ולא "מת". |
| 1,15 | rnp nn-js r tr =f | הצעיר, לא בעתו; | `אֲשֶׁר-קֻמְּטוּ וְלֹא-עֵת` (איוב כב:טז) | equivalent | "לא עת" כתיאור של מוות קודם זמנו. |
| 1,16 | snn-ḏsr-n,t-jt(j)≡f-Tnn | הַצֶּלֶם המקודש של אביו טֶנֶן; | `וַיּוֹלֶד בִּדְמוּתוֹ כְּצַלְמוֹ` (בראשית ה:ג) | equivalent | הבן כצלם אביו; אותו רעיון, במלה אחרת לגמרי. |
| 1,18 | nb =j sp 2 tn-sw-r-jt(j).pl≡f | אדוני – פעמיים – המנשא את עצמו מעל אבותיו; | `וְהַמִּתְנַשֵּׂא לְכֹל לְרֹאשׁ` (דברי הימים א כט:יא) | equivalent | התנשאות כשבח של אל, לא כגאווה. |
| 1,21 | ḥꜣpt =n tw nn ḥri̯ =k r =n | נחבק אותך, לא תתרחק ממנו. | `אֲחַזְתִּיו וְלֹא אַרְפֶּנּוּ` (שיר השירים ג:ד) | equivalent | החיבוק שאינו מניח לאהוב ללכת. מוטיב משותף. |
| 1,24 | […] m wpi̯-ẖ,t | […] כְּפֶטֶר־בטן, | `כָל בְּכוֹר פֶּטֶר כָּל רֶחֶם` (שמות יג:ב) | equivalent | הבכור כ"פותח" גוף אמו: אותו ביטוי בשתי השפות. |
| 1,27 | [ẖnm] sn,tj.du ḥꜥ,w =k nn jm =k s,t-ꜥ | [יתאחדו] שתי האחיות עם גופך; אין בך נֶגַע. | `וּמוּם אֵין בָּךְ` (שיר השירים ד:ז) | equivalent | שלמות הגוף האהוב בלשון שלילה; שם שבח ליופי, וכאן ריפוי של גוף מת. |
| 2,2 | pr,t ꜥꜣ.t m-m nṯr.pl | אֵבֶל גדול בין הָאֵלִים! | `אֵבֶל כָּבֵד זֶה לְמִצְרָיִם` (בראשית נ:יא) | equivalent | קריאה קצרה של מי שרואה אבל של אחרים; שם זה אבל על מת חנוט, בעיני הכנעני. |
| 2,12 | mn.ṱ m pr =k nn snḏ =k | קבוע אתה בביתך, לא תירא! | `לֹא-תִירָא מִפַּחַד לָיְלָה` (תהלים צא:ה) | equivalent | הבטחה למי שיושב בצל אל. כאן האל הוא זה שזקוק להבטחה. |
| 2,16 | šꜥd rn =f m-m nṯr.pl nb.w.pl | נחתך שמו מבין כל הָאֵלִים. | `וְהִכְרִיתוּ אֶת שְׁמֵנוּ מִן הָאָרֶץ` (יהושע ז:ט) | equivalent | "חיתוך" השם כהשמדה גמורה: אותו ציור בשתי השפות. |
| 2,23 | j[ꜣ]s ḥr wp,t =[n] | קרחת על קדקודנו. | `וְלֹא תָשִׂימוּ קָרְחָה בֵּין עֵינֵיכֶם לָמֵת` (דברים יד:א) | equivalent | הקרחת כסימן אבל על המת: המנהג עצמו, הנאסר שם. |
| 3,3 | wfjḥ mꜣṱ ={mw}⟨n⟩ | יוקד הגיגנו. | `בַּהֲגִיגִי תִבְעַר-אֵשׁ` (תהלים לט:ד) | equivalent | ההגות הבוערת בלב של אדם סובל: אותו ציור, במלים אחרות. מוטיב משותף. |
| 3,14 | jnk sn,t =k ꜣs,t mrw,t jb =k | אני אחותך איסיס, אהבת לבך. | `לִבַּבְתִּנִי אֲחֹתִי כַלָּה` (שיר השירים ד:ט) | equivalent | "אחות" כלשון אהובה. אצל איסיס היא גם אחות ממש, וגם אשתו (6,28). |
| 4,3 | jwi̯ =k n ḫꜣr,t.du.pl | תבוא אל שתי האלמנות! | `הָיְתָה כְּאַלְמָנָה` (איכה א:א) | equivalent | האבלה המדברת כאלמנה; שם העיר היא הנמשלת, וכאן אלו נשיו של המת עצמן. |
| 4,11 | nn twt r =k tjs m wꜥ,w | לא הולם אותך לשבת בבדידות. | `יָשְׁבָה בָדָד` (איכה א:א) | equivalent | "לשבת לבד" כמצבו של אבל; כאן המת הוא היושב לבדו. |
| 4,11 | nn twt r =k tjs m wꜥ,w | לא הולם אותך לשבת בבדידות. | `לֹא טוֹב הֱיוֹת הָאָדָם לְבַדּוֹ` (בראשית ב:יח) | equivalent | הבדידות כדבר שאינו ראוי לאדם. מוטיבים משותפים. |
| 4,17 | Psḏ,t n =k m tp-mꜣs,t | התשיעייה בגללך ראשה על ברכיה, | `וַיָּשֶׂם פָּנָיו בֵּין בִּרְכָּו` (מלכים א יח:מב) | equivalent | אותה תנוחת גוף, הפנים אל הברכיים; אצל אליהו לא באבל אלא בציפייה לגשם. |
| 4,23 | pꜣ bꜣ ꜥnḫ =k m-wḥm | הַבָּא, תחיה שוב! | `יִחְיוּ מֵתֶיךָ` (ישעיהו כו:יט) | equivalent | הבטחת חיים למתים בלשון עתיד. כאן היא נאמרת לאל אחד, שכל מת מקווה להיות כמוהו. |
| 4,26 | nḫi̯ =⸢tw⸣ n =k m šn | סופדים לך בחוג (הארץ), | `הַיֹּשֵׁב עַל חוּג הָאָרֶץ` (ישעיהו מ:כב) | equivalent | העולם כעיגול: אותה תמונה. |
| 5,17 | sbjw =k nn wnn =f | המורד בך – איננו. | `יִהְיוּ כְאַיִן וְיֹאבְדוּ אַנְשֵׁי רִיבֶךָ` (ישעיהו מא:יא) | equivalent | ביטול קיומו של האויב כהבטחה למי שמפחד. |
| 6,9 | jwi̯ =k n mw,t =k Nw,t pš s(j) ḥr =k m jwi̯ =k n =s | תבוא אל אמך נוּת, הפורשת את עצמה עליך בבואך אליה. | `וּפָרַשְׂתָּ כְנָפֶךָ עַל אֲמָתְךָ` (רות ג:ט) | equivalent | פרישה על אדם כחסות. מוטיב משותף. |
| 6,25 | qꜣi̯ sp-2 sꜣ =k r pr =k | גבוה, גבוה גבך מביתך, | `מִשִּׁכְמוֹ וָמַעְלָה גָּבֹהַּ מִכָּל הָעָם` (שמואל א ט:ב) | equivalent | גובה הקומה כסימן למלך, הנמדד בגב ובכתף. |
| 6,28 | ḥm,t =k sn =⟨k⟩ n mw,t =k | אשתך, אחותך מאמך. | `אֲחֹתִי בַת אָבִי הִוא אַךְ לֹא בַת אִמִּי וַתְּהִי לִי לְאִשָּׁה` (בראשית כ:יב) | divergence | גם שם אשה ואחות כאחת, אלא שאברהם מדגיש שאינה בת אמו, ואיסיס מזכירה דווקא את האם המשותפת. |
| 7,2 | ḏr jb =j n-⟨sꜣ⟩ mꜣꜣ ḥr =k r-sꜣ nn mꜣꜣ =j ḥr =k | כי לבי אחרי חֲזוֹת פניך, אחרי שלא חזיתי את פניך. | `אֶת-פָּנֶיךָ יְהוָה אֲבַקֵּשׁ` (תהלים כז:ח) | equivalent | "פנים" כמושא הגעגוע של הלב, בשפת מתפלל לאלוהיו. כאן מי שמבקשת היא אשתו, והמבוקש הוא אל ובעל כאחד. |
| 7,3 | smꜣ,wt d(y) n =n m ḥr =j jw Rꜥw m p,t | עלטה כאן לנו, בפניי, ורַא בשמים. | `וְהַחֲשַׁכְתִּי לָאָרֶץ בְּיוֹם אוֹר` (עמוס ח:ט); `וְשַׂמְתִּיהָ כְּאֵבֶל יָחִיד` (עמוס ח:י) | equivalent | חושך בצהריים, ומיד אחריו שם . כאן החושך הוא בעיני האבלה, והשמש עצמה לא כבתה. |
| 7,6 | tꜣw jb =j rdi̯.n =k sꜣ =k r =j | רותח לבי: הפנית אליי את גבך, | `כִּי פָנוּ אֵלַי עֹרֶף וְלֹא פָנִים` (ירמיהו ב:כז) | equivalent | הפניית הגב כבגידה ביחסי אהבה: אותו ציור. |
| 7,7 | jw nn sp gmi̯.n =k sw r =j | ואין עניין אשר מצאת נגדי. | `מַה מָּצְאוּ אֲבוֹתֵיכֶם בִּי עָוֶל כִּי רָחֲקוּ מֵעָלָי` (ירמיהו ב:ה) | equivalent | טענת הנעזב: לא נמצא בי דבר שיצדיק את ההתרחקות. אותו פועל, "מצא", ואותו טיעון; מוטיב משותף, לא מקור. |
| 7,9 | jw =j ḥḥ n-mrw,t mꜣꜣ =k | מבקשת אני, כדי לחזות אותך. | `אֲבַקְשָׁה אֵת שֶׁאָהֲבָה נַפְשִׁי` (שיר השירים ג:ב) | equivalent | האשה היוצאת לבקש את אהובה. מוטיב משותף; שם אהוב חי. |
| 7,14 | jmn =(j) wj m b⟨ꜣ⟩jꜣ r sḥꜣpw sꜣ =k r wšb =k | הסתרתי את עצמי בשיח, להחביא את בנך, כדי שיענה בעדך, | `וַתִּצְפְּנֵהוּ שְׁלֹשָׁה יְרָחִים` (שמות ב:ב) | equivalent | אם המחביאה את בנה מפני שליט המבקש את נפשו, והסוף הוא קנים שעל שפת המים. מוטיב משותף; הסיפור של איסיס היה מוכר מאוד במצרים. |
| 7,17 | šmi̯ =j m wꜥ,w pẖr m b⟨ꜣ⟩jꜣ | הולכת אני בבדידות, סובבת בשיח, | `וַאֲסוֹבְבָה בָעִיר` (שיר השירים ג:ב) | equivalent | האשה הסובבת לבדה ומחפשת: אותו פועל, "לסובב", שם ברחובות וכאן בסבך. |
| 7,21 | pẖr.n =j wꜣ,t.pl tnm.n =j ḥr sn =j bṯ ⟨wj⟩ m nfj | סבבתי באורחות, תעיתי בגלל אחי, הנוטש אותי בזדון. | `בִּקַּשְׁתִּיהוּ וְלֹא מְצָאתִיהוּ` (שיר השירים ה:ו) | equivalent | החיפוש אחר האהוב שחמק. מוטיב משותף. |
| 8,12 | ḫm =k m ꜥn,tj | דבירך במור. | `מֹר וַאֲהָלוֹת קְצִיעוֹת כָּל-בִּגְדֹתֶיךָ` (תהלים מה:ט) | equivalent | המור כריחו של החתן המלך; כאן המור הוא ריח המקדש והחניטה. |
| 8,21 | jwi̯ =k m ḥtp nb =n rnp-m-wḥm | תבוא בנחת, אדוננו, הצעיר־שוב! | `תִּתְחַדֵּשׁ כַּנֶּשֶׁר נְעוּרָיְכִי` (תהלים קג:ה) | equivalent | השיבה לנעורים כמתנת חיים. |
| 9,6 | ḫsr =k nšn,j =k sḥri̯ =k ꜣd =⟨k⟩ | תגרש את רוגזך, תרחיק את זעמך; | `וְהָפֵר כַּעַסְךָ עִמָּנוּ` (תהלים פה:ה) | equivalent | תפילה לאל שיסיר את כעסו וישוב אל אנשיו. |
| 9,11 | m wrd.w m wrd.w jb =k nb =n | אל תיעף, אל ייעף לבך, אדוננו! | `לֹא יִיעַף וְלֹא יִיגָע` (ישעיהו מ:כח) | equivalent | אי־העייפות כסימן האל החי; כאן מבקשים אותה מאל מת. |
| 9,28 | [_]? wr ḫt-n-ꜥnḫ dd-ḥtp.pl-⟨n⟩-nṯr.pl | […] הגדול, עץ־החיים, הנותן קורבנות לָאֵלִים, | `וְעֵץ הַחַיִּים בְּתוֹךְ הַגָּן` (בראשית ב:ט) | equivalent | אותו צירוף. כאן הוא תואר של אל המזין אחרים, ולא אילן שאוכלים מפריו. |
| 10,7 | sšp =k n jꜣb,t-n-Jtm | תאיר כעינו השמאלית של אָתוּם. | `וְיָרֵחַ יָקָר הֹלֵךְ` (איוב לא:כו) | divergence | הירח המהלך ביקרו: שם פיתוי שאין להיענות לו, וכאן האל עצמו. |
| 11,26 | ḥꜣy n ḥr =k m ḫntš =k | יאירו (לנו) פניך בחדוותך, | `יָאֵר יְהוָה פָּנָיו אֵלֶיךָ` (במדבר ו:כה) | equivalent | פנים מאירות כסימן לרצון טוב של אל. מוטיב משותף. |
| 12,14 | ṯꜣ,y.pl ḥm,t.pl m nʾ,t ⟨tn⟩ ḥḥ nb =n | גברים ונשים בעיר הזאת, לבקש את אדוננו! | `הִשְׁבַּעְתִּי אֶתְכֶם בְּנוֹת יְרוּשָׁלִָם אִם תִּמְצְאוּ אֶת דּוֹדִי` (שיר השירים ה:ח) | equivalent | פנייה אל אנשי העיר לסייע בחיפוש האהוב. מוטיב משותף. |
| 12,18 | snsn m ṯꜣw r fnḏ =k | שְׁאַף את הרוח אל אפך! | `וַיִּפַּח בְּאַפָּיו נִשְׁמַת חַיִּים` (בראשית ב:ז) | equivalent | חיים כאוויר באף. מוטיב משותף; כאן זהו מת החוזר לנשום. |
| 13,5 | ḫn⟨d⟩ =j tꜣ nn wrdw =j m ḥḥ =k | דורכת אני על הארץ, ולא איעף מלבקש אותך. | `אָקוּמָה נָּא וַאֲסוֹבְבָה בָעִיר` (שיר השירים ג:ב) | equivalent | האשה המשוטטת ומחפשת. מוטיב משותף; שם לילה אחד, וכאן כל הארץ. |
| 13,6 | jw nbj,t {r}⟨m-ẖnw⟩ =j n mrw,t =k | דלקה בתוכי מאהבתך! | `רְשָׁפֶיהָ רִשְׁפֵּי אֵשׁ` (שיר השירים ח:ו) | equivalent | אהבה כאש, ליד המוות. מוטיב משותף. |
| 14,1 | tꜣ sdd n ḥr,y =k | הארץ רועדת מאימתך. | `הַמַּבִּיט לָאָרֶץ וַתִּרְעָד` (תהלים קד:לב) | equivalent | רעדת הארץ מפני אל. מוטיב נפוץ במזרח הקדום. |
| 14,12 | sꜣ =k Ḥr jḥy šn n p,t | בנך חורוס מקיף את חוג השמים, | `וְחוּג שָׁמַיִם יִתְהַלָּךְ` (איוב כב:יד) | equivalent | השמים כעיגול שהאל עובר בו: אותה תמונה. |
| 14,17 | mꜣꜣ =j tj mjn jw stj n ḥꜥ,w =k n Pwn,t | אחזה אותך היום, וריח גופך מִפּוּנְט. | `מְקֻטֶּרֶת מֹר וּלְבוֹנָה מִכֹּל אַבְקַת רוֹכֵל` (שיר השירים ג:ו) | equivalent | ריח של בשמים מארץ רחוקה סביב גוף אהוב. מוטיב משותף. |
| 14,29 | pr,t ꜥꜣ.t sp qsn nn mj,tt =f | אֵבֶל גדול, עניין קשה, אין כמוהו! | `אִם יֵשׁ מַכְאוֹב כְּמַכְאֹבִי` (איכה א:יב) | equivalent | האבל הטוען שאין כמוהו. מוטיב משותף. |
| 15,7 | swḏꜣ =s n =k jwf =k r qs.pl =k | תשלים היא לך את בשרך על עצמותיך, | `וְהַעֲלֵתִי עֲלֵיכֶם בָּשָׂר` (יחזקאל לז:ו) | equivalent | הבשר השב אל העצמות בתחיית המת. מוטיב משותף; כאן אשה מחברת את גוף אישהּ בידיה. |
| 15,9 | sꜣq =s n =k qs.pl =k tm.ṱ | תאסוף היא לך את עצמותיך כולן. | `וַתִּקְרְבוּ עֲצָמוֹת עֶצֶם אֶל עַצְמוֹ` (יחזקאל לז:ז) | equivalent | חיבור העצמות. |
| 15,11 | qdjw =s tw m ꜥnḫ n ẖ,t =s | תבנה היא אותך בחיים מבטנה. | `וַיִּבֶן יְהוָה אֱלֹהִים אֶת הַצֵּלָע` (בראשית ב:כב) | equivalent | "בנייה" כלשון ליצירת גוף. |
| 15,14 | bt r šn =k m ꜥntj pri̯ ḏs =f | *שמן־ריח* על שערך, ממור אשר יצא מעצמו. | `בְּשָׂמִים רֹאשׁ מָר דְּרוֹר` (שמות ל:כג) | equivalent | מור משובח; במצרית נאמר במפורש שהוא נוטף מעצמו, בלי שחותכים את העץ. |
| 15,20 | mkꜣtj jw nn-wn ḥr ḫw =f | *אשר־על־האלונקה*, ואין בלעדיו. | `וְאֵין עוֹד אֱלֹהִים מִבַּלְעָדַי` (ישעיהו מה:כא) | divergence | לשון דומה מאוד; שם היא שוללת אלים אחרים, וכאן היא רק מפארת אל אחד בין אלים. |
| 15,21 | šnj =k m mfk m ḏ,t =f m jwi̯ =k m Sḫ,t-mfk | שערך – טורקיז, מגופו, בבואך משדה־הטורקיז; | `מֵעָיו עֶשֶׁת שֵׁן מְעֻלֶּפֶת סַפִּירִים` (שיר השירים ה:יד) | equivalent | גוף האהוב מתואר איבר אחר איבר כחומר יקר. מוטיב משותף; כאן התיאור מונה אל שגופו באמת מתכת ואבן. |
| 16,23 | ḥw pw tp-rʾ =k | חוּ הוא אמרתך; | `כִּי הוּא אָמַר וַיֶּהִי` (תהלים לג:ט) | equivalent | דיבור שמתקיים מיד. מוטיב משותף. |
| 16,28 | šsp tw jmj,w.pl-dwꜣ,t m ḥꜥꜥ | מקבלים אותך אשר בַּדּוּאַת בעליצה, | `שְׁאוֹל מִתַּחַת רָגְזָה לְךָ לִקְרַאת בּוֹאֶךָ` (ישעיהו יד:ט) | divergence | המתים היוצאים לקראת מלך שבא אליהם: שם ללעג על נפילתו, וכאן בשמחה על מלכותו. |

### Parallels index (BR2)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | sẖꜣ.ww n rnp,t 12 ꜣbd 4 ꜣḫ,t n Pr-ꜥꜣ | כתוב בשנה ה־12, בחודש הרביעי של עונת־ההצפה, של פרעה | `הִנְנִי נֹתֵן אֶת פַּרְעֹה חָפְרַע מֶלֶךְ מִצְרַיִם` (ירמיהו מד:ל) | cognate | `פַּרְעֹה` הוא *pr-ꜥꜣ*, מלה שאולה מן המצרית; וכמו כאן, בזמן המאוחר התואר עומד לפני שמו של המלך. |
| 8 | wꜥb-n-p(r)-Rꜥw-tp,(j)-ḥw,t-n-pr-Jmn-ḥr-sꜣ-2,nw | הכוהן־הטהור של בית־רַא אשר על גג בית אמון, במשמרת השנייה, | `וַיַּעֲמֵד יְחִזְקִיָּהוּ אֶת מַחְלְקוֹת הַכֹּהֲנִים וְהַלְוִיִּם עַל מַחְלְקוֹתָם` (דברי הימים ב לא:ב) | equivalent | כוהנים המחולקים לקבוצות משרתות. מוסד דומה, במלה אחרת. |
| 20-21 | sꜣ n ḥm-nṯr P(ꜣ)-dj-Jmn-⟨nb⟩-nswt-tꜣ.du | בן הכוהן פֶּטֶ־אָמוֹן־נֶבּ־נֶסוּת־תָּאוִי, | `בַּת פּוֹטִי פֶרַע כֹּהֵן אֹן` (בראשית מא:מה) | equivalent | שמו של חותן יוסף, גם הוא כוהן במצרים, בנוי באותה תבנית: *pꜣ-dj-pꜣ-rꜥ*, "אשר נתן רַא". |
| 25 | jw rn =sn mn wꜣḥ nn ski̯ r nḥḥ m-bꜣḥ Wsjr | שמותיהם קבועים, מתמידים, בלי אובדן, לנצח, לפני אוסיריס, | `שֵׁם עוֹלָם אֶתֶּן לוֹ אֲשֶׁר לֹא יִכָּרֵת` (ישעיהו נו:ה) | equivalent | שם שאינו נכרת, הניתן בתוך בית האל. גם כאן מקומו של השם הוא המקדש; שם האל מבטיח, וכאן הכוהן כותב זאת בעצמו. מוטיב משותף. |
| 32 | ⟨n⟩ =sn pri̯ hi̯ m-ẖr ḥs n,t Wsjr-ḫnt,j-jmn,tt.pl jw rdi̯ =⟨tw⟩ ⟨n⟩ =sn | להם לצאת ולרדת בחסדו של אוסיריס־אשר־בראש־המערביים; נותנים להם | `יִשְׁמָר-צֵאתְךָ וּבוֹאֶךָ` (תהלים קכא:ח) | equivalent | חירות התנועה כמתנת אל, בצמד פעלים. שם לחי, וכאן למת. מוטיב משותף. |
| 34 | nb Nḥs Kš Ḫꜣ~rw mnmn šft pn | כלשהי – נוּבְּיָה, כּוּשׁ, חָארוּ – אשר יטלטל את המגילה הזאת, | `וּבְנֵי חָם כּוּשׁ וּמִצְרַיִם` (בראשית י:ו) | cognate | `כּוּשׁ` הוא *Kš*, אותו שם. בתנ"ך כוש ומצרים אחים, וכאן כוש היא ארץ הנכר. |
| 35 | rwjꜣ ḥnꜥ =j nn ꜥb.tw ẖꜣ,t =sn nn šsp =sn | אשר יסיר (אותה) מֵעִמִּי – לא תקובצנה גופותיהם, לא יקבלו | `לֹא תֵאָסֵף וְלֹא תִקָּבֵץ` (יחזקאל כט:ה) | equivalent | קללה בלשון זו עצמה, "לא תקובץ" במובן "לא תיקבר", והיא נאמרת שם דווקא לפרעה. |
| 35 | rwjꜣ ḥnꜥ =j nn ꜥb.tw ẖꜣ,t =sn nn šsp =sn | אשר יסיר (אותה) מֵעִמִּי – לא תקובצנה גופותיהם, לא יקבלו | `לֹא יֵאָסְפוּ וְלֹא יִקָּבֵרוּ` (ירמיהו ח:ב) | equivalent | מוטיב משותף: אימת הגופה המושלכת. |
| 36 | qbḥ nn ssnj ={tw}⟨w⟩ snṯr nn ꜥḥꜥ n =w sꜣ sꜣ,t r sti̯ n =w | מי־צינה, לא ינשמו קטורת, לא יעמדו להם בן ובת לשפוך להם | `אֵין לִי בֵן בַּעֲבוּר הַזְכִּיר שְׁמִי` (שמואל ב יח:יח) | equivalent | הבן כמי שמחזיק את שמו של אביו אחרי מותו. שם, בהעדר בן, עומדת מצבה; כאן – מגילה. |
| 37 | mw nn sḫꜣw.tw rn =sn tp tꜣ jw-ꜣw =f nn mꜣꜣ =w stt | מים, לא ייזכר שמם על הארץ כולה, לא יחזו בקרני־האור של | `זִכְרוֹ-אָבַד מִנִּי-אָרֶץ;    וְלֹא-שֵׁם לוֹ` (איוב יח:יז) | equivalent | אובדן השם מן הארץ כסופו של הרשע. |
| 37 | mw nn sḫꜣw.tw rn =sn tp tꜣ jw-ꜣw =f nn mꜣꜣ =w stt | מים, לא ייזכר שמם על הארץ כולה, לא יחזו בקרני־האור של | `עַד-נֵצַח לֹא יִרְאוּ-אוֹר` (תהלים מט:כ) | equivalent | המתים שאינם רואים אור. מוטיבים משותפים. |

### Parallels index (BR3)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 18,1 | n,t-ꜥ n jni̯ Skr r-bnr n štꜣy ḏd-mdw | מנהג הבאת סוֹכַּר אל החוץ, ממקום־הסתר. דברים לאמר: | `וַיְהִי בִּנְסֹעַ הָאָרֹן וַיֹּאמֶר מֹשֶׁה` (במדבר י:לה) | equivalent | דברים קבועים הנאמרים בשעה שהארון יוצא לדרכו. מוטיב משותף. |
| 18,25 | j kkwt.pl-šps-n,w-ḥw,t-ꜥꜣ.t | הוֹ *צמחי־הכֶּכּוּת* הנכבדים של הבית־הגדול! | `וַיְמַן יְהוָה אֱלֹהִים קִיקָיוֹן` (יונה ד:ו) | equivalent | יש המקשרים את השם `קִיקָיוֹן` אל שם הצמח המצרי *kꜣkꜣ* (IP 13,2); הזיהוי עם הצמח שבשורה הזאת אינו ודאי, ולכן שמו כאן בתעתיק. |
| 18,30 | j pꜣ jmn-nn-rḫ-sw-rḫ,y | הוֹ הנסתר, אשר אין העם יודע אותו! | `אָכֵן אַתָּה אֵל מִסְתַּתֵּר` (ישעיהו מה:טו) | equivalent | הנסתרות כשבח של אל, בפנייה אליו. מוטיב משותף. |
| 19,1 | j pꜣ nb-ꜣtf-wr-m-Ḥw,t-nn-n(j)swt | הוֹ אדון כתר־האָטֶף הגדול בְּחָנֵס! | `וּמַלְאָכָיו חָנֵס יַגִּיעוּ` (ישעיהו ל:ד) | cognate | לפי הזיהוי המקובל, `חָנֵס` היא העיר הזאת. |
| 19,7 | j smn-tꜣ-ḥr-s,t≡f | הוֹ הקובע את הארץ על מקומה! | `יָסַד-אֶרֶץ עַל-מְכוֹנֶיהָ` (תהלים קד:ה) | equivalent | ייצוב הארץ על מקומה כשבח של אל. מוטיב משותף. |
| 19,12 | j ḥtp-bꜣ≡f-n-p,t-jw-ḫft⟨.pl⟩≡f-ḫr | הוֹ אשר נח הַבָּא שלו בשמים, ואויביו נפלו! | `קוּמָה יְהוָה וְיָפֻצוּ אֹיְבֶיךָ` (במדבר י:לה) | equivalent | האל היוצא ונפילת אויביו, בלשון אחת. שם זו בקשה בתחילת המסע, וכאן האויבים כבר נפלו. מוטיב משותף. |
| 19,13 | ḏd n =k ꜣs,t-nṯr,(j)t ḫrw hꜣy m jtr,w | אומרת לך אִיסִיס האֵלִית: קול הידד ביאור! | `וְהִנֵּה עֹמֵד עַל הַיְאֹר` (בראשית מא:א) | cognate | `יְאֹר` הוא *jtr.w*, מלה שאולה מן המצרית. |
| 20,15 | pꜣ 9-smry.pl mj≡n ꜥ.du.wy =tn ẖr jt(j) =tn ⟨Skr⟩-Wsjr | תשעת הָרֵעִים, בואו! זרועותיכם תחת אביכם, סוכר־אוסיריס! | `וַיִּשְׂאוּ בְנֵי הַלְוִיִּם אֵת אֲרוֹן הָאֱלֹהִים` (דברי הימים א טו:טו) | equivalent | הארון נישא בידי אנשים שזו משרתם. מוטיב משותף; כאן הנושאים נקראים ילדיו של הנישא. |
| 20,21 | j snj tꜣ wbꜣ wꜣ,t.pl | הוֹ, נשוקה הארץ, פעורות האורחות! | `אַפַּיִם אֶרֶץ יִשְׁתַּחֲווּ לָךְ` (ישעיהו מט:כג) | equivalent | כריעה עד עפר לפני העובר. מוטיב משותף. |
| 20,26 | j m≡k wj Pr-ꜥꜣ ḥr jri̯ mri̯ =k | הוֹ, הנה אני, פרעה, עושה את אשר אתה אוהב! | `הִנְנִי נֹתֵן אֶת פַּרְעֹה חָפְרַע` (ירמיהו מד:ל) | cognate | `פַּרְעֹה` הוא *pr-ꜥꜣ*. |
| 21,1 | j di̯-snd≡f-m-ẖꜣk-jb.pl | הוֹ הנותן את יראתו בנלוזי־הלב! | `אָחֵל תֵּת פַּחְדְּךָ וְיִרְאָתְךָ עַל פְּנֵי הָעַמִּים` (דברים ב:כה) | equivalent | "לתת יראה" באויב: אותו ביטוי בשתי השפות. |
| 21,3 | j ẖꜣk-jb{.pl} msdi̯ ḥw,t-nṯr ḥwi̯ =⟨tw⟩ mnjnjw r ḫḫ =f | הוֹ, נלוז־הלב, אשר בית־האל שונא אותו – יכו יתד־עגינה אל צווארו! | `וַתִּתְקַע אֶת הַיָּתֵד בְּרַקָּתוֹ` (שופטים ד:כא) | equivalent | יתד בראשו של אויב. מוטיב משותף: כלי של יום יום ככלי הריגה. |

### Parallels index (BR4)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 22,2 | Rʾ-n-pgꜣs-r-ꜥꜣpp ḏd-mdw.pl dp =k ꜥꜣpp sp 4 jw nn n Rꜥw ḥnꜥ kꜣ =f jw nn n Pr-ꜥꜣ ḥnꜥ kꜣ =f jj.n Rꜥw wsr jj.n Rꜥw | לחש לירוק על אפופיס. דברים לאמר: תטעם, אפופיס – ארבע פעמים! אלה לרַא עם הכָּא שלו, אלה לפרעה עם הכָּא שלו. בא רַא, חסין הוא; בא רַא, | `הִנְנִי עָלֶיךָ פַּרְעֹה מֶלֶךְ מִצְרַיִם הַתַּנִּים הַגָּדוֹל` (יחזקאל כט:ג) | cognate | `פַּרְעֹה` הוא *pr-ꜥꜣ*, "הבית הגדול", מלה שאולה מן המצרית. בספר הזה פרעה עומד עם השמש נגד הנחש; אצל יחזקאל הוא עצמו התנים. |
| 22,5 | swꜣš{tw} =f ⟨tw⟩ m ḫꜥ.pl =k nb wbn =k n =f jm =sn mj sḫr =f n =k ḫft.pl =k nb m-ẖr,t-hrw n,t rꜥw-nb Rʾ-n-sjn-ꜥꜣpp-m-rd-jꜣb,j ḏd-mdw.pl ṯsi̯ tw jr =k Rꜥw | מוקיר הוא אותך בכל הופעותיך, אשר תזרח לו בהן, כשם שמפיל הוא לך את כל אויביך במשך כל יום ויום. לחש למחוץ את אפופיס ברגל השמאלית. דברים לאמר: הרם את עצמך אפוא, רַא! | `הוּא יְשׁוּפְךָ רֹאשׁ וְאַתָּה תְּשׁוּפֶנּוּ עָקֵב` (בראשית ג:טו) | divergence | גם שם רגל נגד נחש. בבראשית זו איבה בין זרע לזרע, ושני הצדדים נפגעים; כאן זהו מעשה של כוהן, והנחש לבדו נמחץ. |
| 22,6 | dr =⟨k⟩ ḫft.pl =k psd jr =k Rꜥw ḫft.pl =k ḫr m≡k dr n =k Pr-ꜥꜣ ꜥnḫ-wḏꜣ-s(nb) ḫft.pl =k nb Rꜥw dr =k ḫft.pl =f m mwt m ꜥnḫ m≡k Rꜥw sḫm =f jm =k ꜥꜣpp | תרחיק את אויביך! זהור לך, רַא – אויביך נפולים! הנה, מרחיק לך פרעה, חיים, שלום, בריאות, את כל אויביך; רַא, תרחיק את אויביו, במתים ובחיים! הנה, רַא – שולט הוא בך, אפופיס; | `יָקוּם אֱלֹהִים יָפוּצוּ אוֹיְבָיו; וְיָנוּסוּ מְשַׂנְאָיו מִפָּנָיו` (תהלים סח:ב) | equivalent | קימת האל ונפילת האויבים כרוכות זו בזו גם במזמור. |
| 22,7 | nšnj nsr =f r =k sḫm =s jm =k spd hh =s r =k hi̯ sḏ,t =s r ḫft.pl nb n,w Rꜥw sp 4 hꜣi̯ sḏ,t =⟨s⟩ r ḫft.pl nb n,w Pr-ꜥꜣ ꜥnḫ-wḏꜣ-s(nb) sḫm =k (j)r =k | רוֹגֵז להבו נגדך, שולטת היא בך, חד להטה נגדך; יורדת שלהבתה על כל אויבי רַא – ארבע פעמים; יורדת שלהבתה על כל אויבי פרעה, חיים, שלום, בריאות. שולט אתה אפוא, | — | equivalent | `וַתֵּרֶד אֵשׁ מִן הַשָּׁמַיִם וַתֹּאכַל אֹתוֹ` (מלכים־ב א:י) – אש היורדת על אויב בדבר איש האל. |
| 22,10 | tp.pl ḫft.pl n,w Rꜥw šsp.n Ḥr mꜥbꜣ =f n bjꜣ qnqn.n =f tp.pl ḫft.pl n,w Pr-ꜥꜣ ꜥnḫ-wḏꜣ-s(nb) m≡k Ḥr šsp.n =f mꜥbꜣ =f n bjꜣ ḥwi̯.n =f | את ראשי אויבי רַא; קיבל חורוס את רומח־המתכת שלו, חבט הוא את ראשי אויבי פרעה, חיים, שלום, בריאות. הנה חורוס – קיבל הוא את רומח־המתכת שלו, הכה הוא | `אַךְ אֱלֹהִים יִמְחַץ רֹאשׁ אֹיְבָיו` (תהלים סח:כב) | equivalent | האל המכה את ראש האויב. מוטיב משותף. |
| 22,16 | ḥꜥꜥ.ṱ m mꜣꜣ =f sḫr.n =f sbjw.pl sḫm sḏ,t m ꜥꜣpp hmhm,tj ḏw-qd bn st m ḥtp sp 2 Rꜥw-Ḥr-ꜣḫ,tj jmm ḥr =k nfr n Pr-ꜥꜣ ꜥnḫ-wḏꜣ-s(nb) | עולזים בחזותם אותו. הפיל הוא את המורדים; שולטת שלהבת באפופיס, השואג, רַע־האופי. לא בנחת הם – פעמיים! רא־חראחתי, תן את פניך היפים לפרעה, חיים, שלום, בריאות, | `אֵין שָׁלוֹם אָמַר יְהוָה לָרְשָׁעִים` (ישעיהו מח:כב) | equivalent | אותה גזרה, בסיום של חלק בספר, על מי שמחוץ לסדר. *ḥtp* הוא נחת, שלווה ושלום. מוטיב משותף. |
| 22,18 | qꜣjs qꜣjs{.pl} qꜣs ꜥꜣpp ḫft pfj n Rꜥw jmi̯ =k rḫ jri̯.n =k ꜥꜣpp ḫsf jr =k mtr jm =k j:ḥmi̯ m ꜣ,t =f nkn =f | כפות מי שכפת! כפות אפופיס, האויב ההוא של רַא! אל תדע את אשר עשית, אפופיס! תהדוף אותך העדות עליך! סור מפני הסתערותו *של אשר חבל* | `וְהָיוּ שֹׁאסַיִךְ לִמְשִׁסָּה וְכָל בֹּזְזַיִךְ אֶתֵּן לָבַז` (ירמיהו ל:טז) | equivalent | מידה כנגד מידה, והפועל עצמו מתהפך על עושהו. מוטיב משותף. |
| 23,5 | jr-m-ḫt sjn.ḫr =k ꜥꜣpp sp 4 m rd =k jꜣb ḏd.ḫr =k jw-ḫft-ḥr Rꜥw r ꜥ.du.wj =k ḫꜣb.w m-ḫt wbn =f mꜣꜥ-ḫrw Rꜥw r =k ꜥꜣpp sp 4 | אחרי כן תמחץ את אפופיס – ארבע פעמים – ברגלך השמאלית, ותאמר לפני רַא, כשזרועותיך מורכנות, אחרי זריחתו: אמיתי קול רַא נגדך, אפופיס – ארבע פעמים! | `עַל-שַׁחַל וָפֶתֶן תִּדְרֹךְ; תִּרְמֹס כְּפִיר וְתַנִּין` (תהלים צא:יג) | equivalent | הדריכה על הנחש כאות לביטחון. במזמור זו הבטחה לבוטח באל; כאן הוראה לכוהן, ומספר הפעמים קבוע. |
| 23,7 | mtn.w rn =f ḥr =f m ry wꜣḏ rdi̯.t jw sḏ,t ꜣmm =f ḫft Rꜥw di̯ =f sw m dwꜣ,w m ꜥḥꜥ mj,tt m mšr,w ḫft Rꜥw ḥtp =f | רשום שמו עליו בדיו ירוק, ונתינתו אל השלהבת: ייכווה הוא כאשר רַא נותן את עצמו (להיראות) בבוקר, בצהריים, וכמו כן בערב, כאשר רַא נח | `כְּהִמֵּס דּוֹנַג מִפְּנֵי-אֵשׁ יֹאבְדוּ רְשָׁעִים מִפְּנֵי אֱלֹהִים` (תהלים סח:ג) | equivalent | שעווה נמסה באש ואובדן האויבים. במזמור זה דימוי; כאן זה מעשה שעושים ביד. מוטיב משותף. |
| 23,9 | m hrw m ⟨tp⟩-ꜣbd m 6,nt 15,nt mj,tt rꜥw-nb sḫr-ꜥꜣpp-ḫft-n-Rꜥw-m-ẖꜣp,t-ḫr-psd-Rꜥw sḫr ꜥꜣpp m wn-mꜣꜥ | ביום ראש־החודש, בחג־השישי, בחג־החמישה־עשר, וכמו כן בכל יום ויום. הפלת אפופיס, אויב־רַא, בסערה, כאשר זוהר רַא: הפלת אפופיס באמת – | `וּבְיוֹם שִׂמְחַתְכֶם וּבְמוֹעֲדֵיכֶם וּבְרָאשֵׁי חָדְשֵׁיכֶם` (במדבר י:י) | equivalent | לוח של פולחן לפי הירח: ראש החודש ואמצעו, יחד עם יום־יום. |
| 23,15 | qrjw m p,t jr.ḫr =k ⟨mj,tt⟩ nn ꜥšꜣ sp-2 r ẖꜣ,⟨tj⟩ r psd jtn sḫr ꜥꜣpp m wn-mꜣꜥ ꜣḫ.t n jri̯ s ḥr tp-tꜣ ꜣḫ.t | רעם בשמים. תעשה כמו כן את אלה הרבה, הרבה, נגד סערה, עד שיזהר האָטוֹן. מופל אפופיס באמת. מועיל (הדבר) לעושה אותו על הארץ, מועיל | `בְּרוּחוֹ שָׁמַיִם שִׁפְרָה; חֹלְלָה יָדוֹ נָחָשׁ בָּרִחַ` (איוב כו:יג) | equivalent | גם באיוב השמים מתבהרים ובאותה נשימה נדקר הנחש: שמים בהירים הם שמים שהנחש הובס בהם. מוטיב משותף. |
| 23,17 | mḏꜣ,t-tp,j-n,t-sḫr-ꜥꜣpp-ḫft-n,w-Rꜥw ḏd-mdw.pl ḫr ḥr ḥr =k ꜥꜣpp ḫft pfj n Rꜥw ḥmi̯ ḥꜣ =k ḫr,y sbjw jw,tj ꜥ.du.ṱ =f jw,tj | הספר הראשון של הפלת אפופיס, אויב־רַא. דברים לאמר: נפול על פניך, אפופיס, האויב ההוא של רַא! סור אחורה, הנופל, המורד, אשר אין לו זרועות, אשר אין לו | `עַל גְּחֹנְךָ תֵלֵךְ וְעָפָר תֹּאכַל כָּל יְמֵי חַיֶּיךָ` (בראשית ג:יד) | divergence | הנחש בלי הרגליים. בבראשית זה עונש שנגזר פעם אחת על חיה מן הבריאה; כאן זו תכונה של מי שאינו חלק ממנה, והיא נאמרת כעלבון. |
| 23,21 | sḫtḫt.⟨n⟩ tw Psḏ,t-ꜥꜣ.t-jm,jw.pl-Jwn,w sḥmi̯.n Ḥr ꜣd =k sjꜣdi̯.n ⟨tw⟩ Stš ⟨m⟩ ꜣ,t ={k}⟨f⟩ ḫsf tw ꜣs,t bḥni̯ tw Nb,t-ḥw,t sḫtḫt tw | סילקה אותך התשיעייה הגדולה אשר בְּאוֹן; הסיר חורוס את זעמך; שיתק אותך סֵת בהסתערותו; הודפת אותך איסיס, גודעת אותך נֶפְתִּיס, מסלקת אותך | `אָסְנַת בַּת פּוֹטִי פֶרַע כֹּהֵן אֹן` (בראשית מא:מה) | cognate | אוֹן, עירו של אל השמש, היא *Jwnw* המצרית. |
| 24,3 | ꜣd =k nḥm{k} {jdn}⟨nmt,⟩t =k ḥwi̯ jwf =k jw ḥꜥ,w =k stnm bꜣ =k r šw,t =k ski̯ rn =k dr ḥkꜣ,w =k | זעמך, ניטל צעדך, הוכה בשרך מגופך, הותעה הבָּא שלך מן הצל שלך, אבד שמך, הורחקו קסמיך; | `תִּמְחֶה אֶת זֵכֶר עֲמָלֵק מִתַּחַת הַשָּׁמָיִם` (דברים כה:יט) | equivalent | האויב נגמר רק כששמו נגמר. שם הזיכרון נמחק פעם אחת ולתמיד; כאן השם "אבד" בכל יום מחדש, והלחש עצמו חייב להזכירו. |
| 25,1 | ḫr =f tp.pl =tn ḥr ḥr =tn js{p}⟨t⟩w ḥtm =f tn sw jr ꜥd =tn j:tm tw tm tn sḥtm tn jw,tj tn nn twtn nn ḫpr =tn nn wn =tn dr tp.pl =tn | יפיל הוא את ראשיכם על פניכם. והרי יכחיד הוא אתכם, עושה הוא את שחיטתכם. כְּלֵה אתה, כְּלוּ אתם, הישמדו אתם! אשר אינכם – אין אתם; לא תהיו, לא תהיו! הורחקו ראשיכם, | `וְהָיוּ כְּלוֹא הָיוּ` (עובדיה א:טז) | equivalent | גזרת אי־ההוויה על אויבים. מוטיב משותף; כאן היא נאמרת כבר בזמן הווה: "אין אתם". |
| 25,23 | n,w Ḫwꜣw ḥbs,t-nṯr ḫft⟨.pl⟩ nb n,w Bꜣs,t ꜥꜣ,t nb,t-Bꜣs,t ḫft⟨.pl⟩ nb n,w Wsjr nb-Ḏd,w ḫft⟨.pl⟩ nb Bꜣ-nb-Ḏdw nṯr-ꜥꜣ ꜥnḫ-n-Rꜥw jw sḫr.n =j ḫft⟨.pl⟩ nb n,w Jn-ḥr,t-Šw sꜣ-Rꜥw | חוּאוּ, פילגש־האל; כל אויבי בָּאסְטֶת הגדולה, גבירת־בָּאסְט; כל אויבי אוסיריס, אדון־גֶ׳דוּ; כל אויבי הבָּא אדון־גֶ׳דֶת, האל הגדול, חיי־רַא; הפלתי את כל אויבי אוֹנוּרִיס־שׁוּ, בן־רַא, | `בַּחוּרֵי אָוֶן וּפִי בֶסֶת בַּחֶרֶב יִפֹּלוּ` (יחזקאל ל:יז) | cognate | `פִי בֶסֶת` היא "בית באסטת", עירה של האלה־החתולה הנזכרת כאן, יחד עם און. |
| 26,2 | m s,t =sn nb m b(w) nb n,tj-jw =sn jm ḏd-mdw.pl jn s wꜥb twr js jri̯.n =k ḫft⟨.pl⟩ nb n,w Rꜥw ḫft⟨.pl⟩ nb n,w Pr-ꜥꜣ ꜥnḫ-wḏꜣ-s(nb) m m(w)t m ꜥnḫ ḥnꜥ srḫ,y.pl nb n,tj m jb =f rn⟨.pl⟩ n jt(j)⟨.pl⟩ =sn mw,t.pl =sn | בכל מקומותיהם, בכל מקום אשר הם שם. דברים לאמר, בפי איש טהור, מזוקק. והרי עשית את כל אויבי רַא, כל אויבי פרעה, חיים, שלום, בריאות, במתים ובחיים, עם כל המלשינים אשר בלבו: שמות אבותיהם, אמותיהם, | `יִזָּכֵר עֲוֹן אֲבֹתָיו אֶל-יְהוָה; וְחַטַּאת אִמּוֹ אַל-תִּמָּח` (תהלים קט:יד) | equivalent | קללה המונה את האויב יחד עם אביו ואמו, ובהמשכה את זרעו. במזמור מבקשים זאת מן האל; כאן כותבים את השמות וזורקים לאש. |
| 26,3 | ms.pl =sn m ꜣb,t nb sẖꜣ.w m ry wꜣḏ ḥr šww n mꜣw mtn rn⟨.pl⟩ =sn ḥr šnb,t =sn jrw m mnḥ mj,tt snḥ.w m šn⟨.pl⟩ n,t mn,w⟨.pl⟩ km pꜣgjs ḥr =sn | ילדיהם, עם כל משפחתם, כתובים בדיו ירוק על גיליון חדש; רשומים שמותיהם על חזם, עשויים שעווה, וכמו כן אסורים בחבלים של חוט שחור. יְרוֹק עליהם! | `תִּקְשֹׁר עָלָיו אֶבֶן וְהִשְׁלַכְתּוֹ אֶל תּוֹךְ פְּרָת` (ירמיהו נא:סג) | equivalent | קללה כתובה על ספר, קשורה ומושלכת, כדי שהאויב יאבד כמוה. שם הספר שוקע במים וזהו אות נבואי חד־פעמי; כאן הוא נשרף, והמעשה חוזר בכל יום. מוטיב משותף. |
| 26,4 | sjn m rd jꜣb,j sḫr m mꜥbꜣ m ds rdi̯ ḥr ḫ,t m mn,t n,t ḥmtjw.pl ḥr-sꜣ rn n ꜥꜣpp snwḫt m ḫ,t n,t ḫsꜣ,w ḫft Rꜥw di̯ =f sw ḫft Rꜥw m ꜥḥꜥ | מחיצה ברגל השמאלית, הפלה ברומח, בסכין; נתינה על האש, בכור של חרשי־הנחושת, אחרי ששם אפופיס שרוף באש של *חסאו*, כאשר רַא נותן את עצמו (להיראות), כאשר רַא בצהריים, | `תְּשִׁיתֵמוֹ כְּתַנּוּר אֵשׁ לְעֵת פָּנֶיךָ` (תהלים כא:י) | equivalent | אויבי המלך בתנור של אש, במזמור למלך. |
| 26,4 | sjn m rd jꜣb,j sḫr m mꜥbꜣ m ds rdi̯ ḥr ḫ,t m mn,t n,t ḥmtjw.pl ḥr-sꜣ rn n ꜥꜣpp snwḫt m ḫ,t n,t ḫsꜣ,w ḫft Rꜥw di̯ =f sw ḫft Rꜥw m ꜥḥꜥ | מחיצה ברגל השמאלית, הפלה ברומח, בסכין; נתינה על האש, בכור של חרשי־הנחושת, אחרי ששם אפופיס שרוף באש של *חסאו*, כאשר רַא נותן את עצמו (להיראות), כאשר רַא בצהריים, | `וַיּוֹצִא אֶתְכֶם מִכּוּר הַבַּרְזֶל מִמִּצְרָיִם` (דברים ד:כ) | equivalent | כור המתכת כתמונה של מצרים; כאן הכור הוא כלי ממשי. |
| 26,8 | ḥr ḥr =k ꜥꜣpp ḫft-n-Rꜥw hꜣrp sp 2 pri̯ m ḫm snb sp 2 sjn tw sjn m sjn =f ꜥq =f pri̯ =f sḫ{r}⟨d⟩ (j)r =k jw š nw,w | על פניך, אפופיס, אויב־רַא! שקע – פעמיים! *היוצא מאי־ידיעה*, זחל – פעמיים! רוץ לך! הרץ – בריצתו נכנס הוא, יוצא הוא. צלול לך אל אגם נוּן! | `צָלְלוּ כַּעוֹפֶרֶת בְּמַיִם אַדִּירִים` (שמות טו:י) | equivalent | האויב הצולל אל המים העמוקים; שם הם המצרים עצמם. מוטיב משותף. |
| 26,9 | Rꜥw pw wṱ jrw šꜥyd =⟨k⟩ jw ꜣ ḫꜥi̯ Nsr,t wr,t r =k Spt pri̯ m wp,t Ḥkꜣ wn-jr,ṱ {ẖ}⟨p⟩(t)r tꜣ.du.pl pri̯ Nḥ⟨b⟩-kꜣ wr r =k m sḥ n jm,j-krjw≡f pri̯ bjꜣk | רַא הוא הַמְּצַווֶּה לעשות את חיתוכך. הנה, מופיעה נסרת הגדולה נגדך; סופדת יצאה מקדקוד חֶקָא, פוקח־העיניים – רואות שתי הארצות; יוצא נֶחֶבְּכָּאוּ הגדול נגדך מן האולם של אשר־במקדשו; יוצא הבז | `יִפְקֹד יְהוָה בְּחַרְבּוֹ הַקָּשָׁה וְהַגְּדוֹלָה וְהַחֲזָקָה עַל לִוְיָתָן נָחָשׁ בָּרִחַ` (ישעיהו כז:א) | equivalent | האל יוצא בנשקו נגד הנחש. שם האל לבדו, "ביום ההוא"; כאן יוצא צבא של אלים, בכל יום. |
| 26,10 | r =k dndn jꜥrꜥ,t ⟨r⟩ =⟨k⟩ pri̯ ḫ,t r =k m rʾ n Sꜣ,w.pl-n,w-sbḫ,t⟨.pl⟩-štꜣ.pl dm ḫft sbjw dꜣjr ꜥꜣpp ḥtp Rꜥw ḥr jꜣ =f m-ẖnw krjw =f | נגדך; זועפת האוּרֵאוּס נגדך; יוצאת אש נגדך מפי שומרי־השערים־הנסתרים. כָּלֶה האויב, המורד; מוכנע אפופיס; נח רַא על מוטו בתוך מקדשו. | `וַיָּנַח בַּיּוֹם הַשְּׁבִיעִי` (שמות כ:י) | divergence | גם רא "נח" אחרי שהעולם במקומו; אבל מנוחתו באה אחרי קרב, והיא תופר שוב הלילה. |
| 26,11-12 | mdꜣ,t-n,t-sḥmi̯-ꜥꜣpp-ḫft-wr-jrw-m-tr-n-dwꜣ,w ḏd-mdw šp =k ꜥꜣpp ḫft-n-Rꜥw sp 4 kꜣ ḥri̯.ṱ r jm,j-krjw≡f dm tw sbjw ḫr ḥr ḥr =k šp ḥr =k ḥmi̯.ṱ | ספר הסרת אפופיס, האויב הגדול, הנעשה בעת הבוקר. דברים לאמר: תיספה, אפופיס, אויב־רַא – ארבע פעמים! רחוק אתה אפוא מאשר־במקדשו. כָּלֶה אתה, מורד! נפול על פניך! סומים פניך! סר אתה | `יִקְּבֻהוּ אֹרְרֵי-יוֹם; הָעֲתִידִים עֹרֵר לִוְיָתָן` (איוב ג:ח) | equivalent | גם המקרא מכיר בעלי מקצוע של קללה הנוגעים בנחש הגדול; כאן הכוהן קם אליו בכל בוקר. |
| 26,14 | jm,jw.pl-nm,t Mnḥ.w⟨.pl⟩ spd ds snj =sn tp =k jw =sn nḥb,t =k jry =sn tw m-whm sp 2 hꜣi̯ =sn tw r sḏ,t dndn.ṱ ḥrjw =sn tw r Nsr,t m ꜣ,t =s | אשר בבית־המטבחיים – הטבחים חדי־הסכין: מתיזים הם את ראשך, מנתקים הם את צווארך, עושים הם בך שוב – פעמיים; מורידים הם אותך אל השלהבת הזועפת; מרחקים הם אותך אל נסרת בהסתערותה. | `אַתָּה רִצַּצְתָּ רָאשֵׁי לִוְיָתָן; תִּתְּנֶנּוּ מַאֲכָל לְעָם לְצִיִּים` (תהלים עד:יד) | equivalent | ריסוק ראשי הנחש, וגופו נעשה מאכל. במזמור זה מעשה מקדם; כאן "שוב – פעמיים". |
| 26,16 | {šs}⟨ḫp⟩r ⟨jw⟩ꜥꜥ⟨.pl⟩ =k m tꜣ pn ꜥꜣpp ḫft-n-Rꜥw sḥtm tw Ḥr-wrw sꜣ-ꜣs,t nn jwr =k nn msi̯ =tw n =k nn nmtꜣ bꜣ =k m sṯs-Šw nn mꜣꜣ =k nn dgꜣ =k jw =k sḥtm.ṱ | יהיו יורשיך בארץ הזאת. אפופיס, אויב־רַא, משמיד אותך חורוס הגדול, בן איסיס. לא תהרה, לא ייוולד לך; לא יצעד הבָּא שלך אל מרחב־שׁוּ; לא תחזה, לא תביט; מושמד אתה. | `פְּרוּ וּרְבוּ וּמִלְאוּ אֶת הַמַּיִם בַּיַּמִּים` (בראשית א:כב) | divergence | היפוך גמור: יצורי המים של בראשית, ובהם התנינים, מבורכים בפריון; נחש המים המצרי מקולל בעקרות. |
| 26,17 | nn wn šw,t =k ꜥꜣpp ḫft,j-n-Rꜥw šp =k sbjw tm rn =k nn sḫꜣw.tw =k n jri̯ {n}ḏrjw =k pgꜣs =tw ḥr =k tnw sḫꜣw.tw =k ḥwi̯ Rꜥw sḏb =k qꜣjs tw≡k ꜣs,t | לא יהיה הצל שלך. אפופיס, אויב־רַא, תיספה, מורד! כָּלֶה שמך; לא תיזכר, *בשל עשיית הרחקתך*. יורקים עליך בכל פעם שתיזכר. מכה רַא את תקלתך; כופתת אותך איסיס, | `וְנִכְרְתֶנּוּ מֵאֶרֶץ חַיִּים וּשְׁמוֹ לֹא יִזָּכֵר עוֹד` (ירמיהו יא:יט) | equivalent | השם שלא ייזכר כסוף האמיתי של אדם. |
| 26,17 | nn wn šw,t =k ꜥꜣpp ḫft,j-n-Rꜥw šp =k sbjw tm rn =k nn sḫꜣw.tw =k n jri̯ {n}ḏrjw =k pgꜣs =tw ḥr =k tnw sḫꜣw.tw =k ḥwi̯ Rꜥw sḏb =k qꜣjs tw≡k ꜣs,t | לא יהיה הצל שלך. אפופיס, אויב־רַא, תיספה, מורד! כָּלֶה שמך; לא תיזכר, *בשל עשיית הרחקתך*. יורקים עליך בכל פעם שתיזכר. מכה רַא את תקלתך; כופתת אותך איסיס, | `יְהִי-אַחֲרִיתוֹ לְהַכְרִית; בְּדוֹר אַחֵר יִמַּח שְׁמָם` (תהלים קט:יג) | equivalent | צאצאים ושם נעלמים יחד, כמו כאן ב־26,16–26,17. |
| 26,19 | ꜥꜣpp ḫft-n-Rꜥw jw Rꜥw m ḥꜥꜥ Jtm m ꜣw-jb Ḥr-wrw jb =f nḏm ꜥꜣpp m sb-n-sḏ,t njk m sb-n-ḫ,t nn wnn =f rsj nn wn šw,t =f m p,t m tꜣ | אפופיס, אויב־רַא! רַא בעליצה, אתום בשמחת־לב, חורוס הגדול – לבו נעים. אפופיס – שילוח־לשלהבת, בן־העונש – שילוח־לאש. לא יהיה הוא כלל; לא יהיה הצל שלו בשמים ובארץ. | `לִוְיָתָן זֶה-יָצַרְתָּ לְשַׂחֶק-בּוֹ` (תהלים קד:כו) | divergence | שם יצור הים הגדול הוא חלק משמחת הבריאה; כאן שמחת האלים היא על שריפתו. |
| 26,20 | ꜥꜣpp ḫft-n-Rꜥw šp =k dm ⟨tw⟩ ꜥꜣpp sp 4 ḏd-mdw ḥr ꜥꜣpp jrw m mnḥ mj,tt sẖꜣ.w ḥr šww n mꜣw di̯ r ḫ,t jw-ḫft-ḥr-n Rꜥw rꜥw-nb mj,tt hrw ⟨tp⟩-ꜣbd hrw.pl 6,nt 15,nt | אפופיס, אויב־רַא, תיספה! כָּלֶה אתה, אפופיס – ארבע פעמים! דברים לאמר על אפופיס עשוי שעווה, וכמו כן כתוב על גיליון חדש; נתינה אל האש לפני רַא בכל יום ויום, וכמו כן ביום ראש־החודש, בימי חג־השישי וחג־החמישה־עשר. | `וַיִּבְרָא אֱלֹהִים אֶת הַתַּנִּינִם הַגְּדֹלִים` (בראשית א:כא) | divergence | בבראשית נחשי המים הגדולים הם מעשה ידי האל, והוא רואה בהם טוב; כאן נחש המים מקבל גוף מידי אדם, גוף של שעווה, רק כדי שיישרף. |

### Parallels index (BR5)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 26,22 | ḫpr ḫpr ḫpr nb m-ḫt ḫpr =j ꜥšꜣ.t.pl ḫpr,w.pl m pri̯ m rʾ =j nn ḫpr p,t nn ḫpr tꜣ nn qmꜣ sꜣtꜣ ḏdf,t.pl m b(w) pwy ṯ(ꜣ)s.n =j jm =sn m nw,w | ההֲוָויָה; נהייתה כל הֲוָויָה אחרי שנהייתי; רבות ההֲוָויוֹת בצאתן מפי; לא נהיו השמים, לא נהייתה הארץ, לא נוצרו הקרקע והזוחלים במקום הזה; קשרתי אותם מתוך נוּן, | `בִּדְבַר יְהוָה שָׁמַיִם נַעֲשׂוּ; וּבְרוּחַ פִּיו כָּל-צְבָאָם` (תהלים לג:ו) | equivalent | הפה כמוצא של כל הנהיה. מוטיב משותף; כאן ההוויות עצמן יוצאות מן הפה, ולא דבר או ציווי. |
| 26,22 | ḫpr ḫpr ḫpr nb m-ḫt ḫpr =j ꜥšꜣ.t.pl ḫpr,w.pl m pri̯ m rʾ =j nn ḫpr p,t nn ḫpr tꜣ nn qmꜣ sꜣtꜣ ḏdf,t.pl m b(w) pwy ṯ(ꜣ)s.n =j jm =sn m nw,w | ההֲוָויָה; נהייתה כל הֲוָויָה אחרי שנהייתי; רבות ההֲוָויוֹת בצאתן מפי; לא נהיו השמים, לא נהייתה הארץ, לא נוצרו הקרקע והזוחלים במקום הזה; קשרתי אותם מתוך נוּן, | `וְכֹל שִׂיחַ הַשָּׂדֶה טֶרֶם יִהְיֶה בָאָרֶץ` (בראשית ב:ה) | divergence | תיאור על דרך השלילה של מה שאין. שם הארץ כבר ישנה וחסרים בה צמח ואדם; כאן חסרים השמים והארץ עצמם. |
| 26,23 | m nnw nn gmi̯.n =j b(w) ꜥḥꜥ.n =j jm ꜣḫ.n =j m jb =j snti̯.n =j m ḥr =j jri̯.n =j jr,w.pl nb wꜥi̯.k(w) nn jšš.n =j m Šw nn tf.n =j m Tfn,t nn ḫpr ky | מתוך הלֵּאוּת; לא מצאתי מקום אשר אעמוד בו; גברתי בלבי; ייסדתי בפניי; עשיתי את כל העשויים לבדי; לא עטשתי את שׁוּ, לא ירקתי את תֶּפְנוּת; לא נהיה | `אָנֹכִי יְהוָה עֹשֶׂה כֹּל נֹטֶה שָׁמַיִם לְבַדִּי` (ישעיהו מד:כד) | equivalent | "כול" ו"לבדי" באותו משפט, מפי האל עצמו. בישעיהו זו טענה כנגד אלים אחרים; כאן זהו תיאור של בדידות, לפני שהיה "אחר". |
| 26,23 | m nnw nn gmi̯.n =j b(w) ꜥḥꜥ.n =j jm ꜣḫ.n =j m jb =j snti̯.n =j m ḥr =j jri̯.n =j jr,w.pl nb wꜥi̯.k(w) nn jšš.n =j m Šw nn tf.n =j m Tfn,t nn ḫpr ky | מתוך הלֵּאוּת; לא מצאתי מקום אשר אעמוד בו; גברתי בלבי; ייסדתי בפניי; עשיתי את כל העשויים לבדי; לא עטשתי את שׁוּ, לא ירקתי את תֶּפְנוּת; לא נהיה | `וְחֹשֶׁךְ עַל פְּנֵי תְהוֹם` (בראשית א:ב) | divergence | המים שלפני הסדר משותפים לשני הטקסטים; אבל בפפירוס האל הוא מתוך המים ואין לו עליהם מקום לעמוד, ואין בו חושך. |
| 26,24 | jri̯.n =f ḥnꜥ =j snti̯.n =j m jb =j ḏs =j ḫpr ꜥšꜣ ḫpr,w.pl n,w ḫpr,w.pl m ḫpr,w.pl n,w ms.pl m ḫpr,w.pl n,w ms.pl =sn jnk pw hꜣ{d}⟨j⟩ m ḫfꜥ =j dꜣdꜣy.n =j | אחר אשר עשה עמי; ייסדתי בלבי שלי עצמי; נהיה ריבוי הֲוָויוֹת של הֲוָויוֹת, כהֲוָויוֹת הילדים, כהֲוָויוֹת ילדיהם. אני הוא אשר אוֹנֵן באגרופי; הזדווגתי | — | absent | אין במקרא מעשה גוף כזה של האל. המלה העברית "אונן" באה משמו של אונן בן יהודה (בראשית לח), שמעשהו היה אחר; אין כאן קשר. |
| 27,3 | pw m rm.pl pri̯ m jr,t =j ḫꜥr =s r =j m-ḫt jji̯ =s {ꜣḫ}⟨g⟩mi̯ =s jr.n =j k,t m s,t =s ḏb(ꜣ),w =s m ꜣḫ,t jrw.n =j sḫnti̯ jr =f s,t =s m-ḥr =j m-ḫt jr =f ḥq(ꜣ) =s | מן הדמעות אשר יצאו מעיני. קצפה היא עליי אחרי בואה, במצאה כי עשיתי אחרת במקומה; תמורתה היא הזוהרת אשר עשיתי; קוּדַּם אפוא מקומה לפניי; אחרי שמשלה אפוא | `וַיִּיצֶר יְהוָה אֱלֹהִים אֶת הָאָדָם עָפָר מִן הָאֲדָמָה` (בראשית ב:ז) | divergence | חומרו של האדם: שם עפר ונשימה, במעשה מכוון; כאן דמעות של האל, כבדרך אגב, בתוך סיפור על עין ועל ילדים. |
| 27,12 | ḥꜣ,tj =f n s,t =f ns,t =f mꜥḥꜥ =f jrw =j sw m dm wn nn wn rn =f nn wn ms.pl =f nn wnn =f nn wn hnw.pl =f nn wnn =f nn wn rwy =f nn wnn =f nn wn jwꜥꜥ =f | לבבו ממקומו, מכסאו, מבית־קבורתו; עושה אני אותו לְאַיִן! לא יהיה שמו, לא יהיו ילדיו; לא יהיה הוא, לא יהיו תומכיו; לא יהיה הוא, לא יהיה שער־קברו; לא יהיה הוא, לא יהיה יורשו; | `לֹא נִין לוֹ וְלֹא-נֶכֶד בְּעַמּוֹ; וְאֵין שָׂרִיד בִּמְגוּרָיו` (איוב יח:יט) | equivalent | סופו של הרשע: בלי שם, בלי צאצא ובלי בית. מוטיב משותף. |
| 27,18 | jm,jw-sꜣ,w⟨.pl⟩ ḥsq =sn bꜣ =f ẖꜣ =f šw,t =f ꜣḫ,{t}⟨w⟩ =f ḥkꜣ,w =f šdi̯ =sn ḥꜣ,tj =f n s,t =f sjn rn =f jw =f ḫr nn wnn =f r wṱ.n =j wšr =f wšr | אשר־במשמרות; כורתים הם את הבָּא שלו, גופתו, הצל שלו, גבורותיו, קסמיו; חולצים הם את לבבו ממקומו; נמחק שמו; נפול הוא, לא יהיה הוא! ציוויתי שייבש, שייבש | `וּמָחָה יְהוָה אֶת שְׁמוֹ מִתַּחַת הַשָּׁמָיִם` (דברים כט:יט) | equivalent | מחיקת שם כתוב. שם זהו עונשו של עובר על הכתוב בספר; כאן הכוהן מוחק בידו, או ברגלו, את השם שכתב. |
| 27,23 | ḥꜥ,w =f wbdj =s jnm =f sḫr s(w) ḥr-ꜥ,{ṱ}⟨wj⟩ nṯr.pl nn wn rn =f m rʾ n r(m)t.pl nn sḫꜣ{tw}.tw =f m jb n nṯr.pl pgꜣs =tw ḥr =f dnw sḫꜣw.tw =f | את גופו, חורכת היא את עורו; מפילים אותו הָאֵלִים מייד. לא יהיה שמו בפי בני האדם, לא ייזכר הוא בלב הָאֵלִים; יורקים עליו בכל פעם שייזכר. | `זִכְרוֹ-אָבַד מִנִּי-אָרֶץ; וְלֹא-שֵׁם לוֹ עַל-פְּנֵי-חוּץ` (איוב יח:יז) | equivalent | שם שאין אומרים אותו עוד. מוטיב משותף. |
| 28,2 | m rs,j mḥ,tt jmn,tt jꜣb,tt nn di̯ =tn nṯr.pl wnn =f m tꜣ-tmm jw =f n sḏ,t n ꜣḫ,t twy n,t Ḥr sḫm =s jm =f m-ẖr,t-hrw n,d rꜥw-nb wnn =s jm =f nn ꜥḫm =s jm =f r nḥḥ | בדרום, בצפון, במערב, במזרח; לא תיתנו, הָאֵלִים, שיהיה הוא בכל בני־הארץ! הוא של השלהבת, של הזוהרת הזאת של חורוס; שולטת היא בו במשך כל יום ויום; תהיה היא בו, לא תכבה היא בו לנצח | `וְאִשָּׁם לֹא תִכְבֶּה` (ישעיהו סו:כד) | equivalent | אש שאינה כבה בגופם של מורדים. מוטיב משותף, וכמעט אותן מלים. |
| 28,3 | ḏ,t nḥm =s ꜣ,t =f ḫsf =s ꜣd =f ss =f dm =f wnn{f} ḫr s(w) ꜥꜣpp ḫr s(w) n sḏ,t sḫr s(w) Rꜥw ḏs =f mꜣꜥ-ḫrw Rꜥw r =k ꜥꜣpp m =k bḥni̯.n =j tw m =k sjn.n =j rn =k | ולעד! נוטלת היא את הסתערותו, הודפת היא את זעמו; יכלה הוא באש, לא יהיה. נפול הוא, אפופיס! נפול הוא בשלהבת! מפיל אותו רַא עצמו! אמיתי קול רַא נגדך, אפופיס! הנה, גדעתי אותך; הנה, מחקתי את שמך; | `וְאֶמְחֶה אֶת שְׁמָם מִתַּחַת הַשָּׁמָיִם` (דברים ט:יד) | equivalent | מחיקת השם כהשמדה גמורה. שם זהו איום של האל שלא קוים; כאן זהו דיווח של כוהן, החוזר בכל יום. |
| 28,8 | js =sn pr =sn bꜣbꜣ =sn ⟨m⟩ꜥḥꜥ =sn jm nn wn š =sn nh.pl =sn bꜣ⟨.pl⟩ =sn ⟨jm⟩ nn wn mw =sn tʾ =sn tkꜣ,w =sn nbj,t =sn jm nn wn ms.pl =sn | קברם, ביתם, מאורתם, בית־קבורתם שם; לא יהיו אגמם, עציהם, שיחיהם שם; לא יהיו מימיהם, לחמם, אבוקתם, דליקתם שם; לא יהיו ילדיהם, | `קוֹל רֵחַיִם וְאוֹר נֵר` (ירמיהו כה:י) | equivalent | חורבן נמדד בדברים הקטנים שאינם עוד, הלחם והאור. מוטיב משותף. |
| 28,21 | n Ḫpr,j ḫpr =j ḫpr ḫpr,w pw n pꜣu̯.n =j jw pꜣ,ṱ.pl jrw.n =j pꜣu̯.n =j m pꜣ,ṱ.pl pꜣu̯⟨.n⟩ rn =j jw =s⟨n⟩ jri̯.{s}n =j pꜣ,ṱ pꜣ,ṱ.pl jr =j mr,yṱ =⟨j⟩ | חפרי; כשנהייתי – כך נהייתה ההֲוָויָה; כי קדמתי לקדמונים אשר עשיתי, קדמתי בקדמונים, קדם שמי להם; עשיתי את קדמות הקדמונים; עשיתי אני את כל אשר אהבתי | `קֶדֶם מִפְעָלָיו מֵאָז` (משלי ח:כב) | equivalent | הקדימה בזמן כמעלה, מפי הדובר עצמו. מוטיב משותף; שם הדוברת היא החכמה, שיש מי שקנה אותה, וכאן הדובר קודם לכול. |
| 28,21 | n Ḫpr,j ḫpr =j ḫpr ḫpr,w pw n pꜣu̯.n =j jw pꜣ,ṱ.pl jrw.n =j pꜣu̯.n =j m pꜣ,ṱ.pl pꜣu̯⟨.n⟩ rn =j jw =s⟨n⟩ jri̯.{s}n =j pꜣ,ṱ pꜣ,ṱ.pl jr =j mr,yṱ =⟨j⟩ | חפרי; כשנהייתי – כך נהייתה ההֲוָויָה; כי קדמתי לקדמונים אשר עשיתי, קדמתי בקדמונים, קדם שמי להם; עשיתי את קדמות הקדמונים; עשיתי אני את כל אשר אהבתי | `לְפָנַי לֹא נוֹצַר אֵל וְאַחֲרַי לֹא יִהְיֶה` (ישעיהו מג:י) | divergence | גם שם אל האומר שאין קודם לו; אבל כאן אחריו נהיים אלים רבים, והוא מתגאה בהם. |
| 29,7 | sꜣw ḥr-ꜥ,{ṱ}⟨wj⟩.du.pl ꜣkr nn wn ꜥ.{ṱ}⟨wj⟩.du =f nn wn rd.du =f sꜣdd =f n s,t wꜥ,t(j) mj ḥwi̯ Rꜥw sḏb =f wṱ.n =f jw sḫr.ṱ =f ḥr qd =f pwy ḏw snpw | שמור בידי אָכֶר; לא יהיו זרועותיו, לא יהיו רגליו; נמשך הוא אל מקום יחיד, כפי שהיכה רַא את תקלתו; ציווה הוא להפיל אותו על אופיו הָרַע הזה; הותזו | `עַל גְּחֹנְךָ תֵלֵךְ` (בראשית ג:יד) | divergence | נחש, קללה וגוף בלי רגליים נזכרים בשני המקומות. שם נקבע לנחש כיצד יהלך; כאן אפופיס, נחש מעצם טבעו, מתואר כאסיר שאין לו במה לנוע או להיאחז. |

### Parallels index (BR6)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 30,26 | ꜥꜣpp ḫft-n-Rꜥw wnm tw jm,jw.pl-krjw≡⟨sn⟩ Psḏ,t-ꜥꜣ.t-tp-wjꜣ tm =k ḫpr nn ḫpr =k nqm =k sḏrjw{n} =k nn nhjs =k sḫr.n tw Rꜥw r nḥḥ nn wꜣ[ḥ] =k m | אפופיס, אויב־רַא, אוכלים אותך אשר־במקדשיהם, התשיעייה הגדולה אשר־על־הצי. תִּכְלֶה להיות, לא תהיה! תִּדְאַב, תישן, לא תתעורר! הפיל אותך רַא לנצח! לא תתמיד | `וְיָשְׁנוּ שְׁנַת עוֹלָם וְלֹא יָקִיצוּ` (ירמיהו נא:לט) | equivalent | מפלת האויב כשינה שאין ממנה יקיצה. מוטיב משותף. |
| 31,1 | p,t nn wnn =k m tꜣ jw =k sktj{k}.ṱ n ds pwy ꜥꜣ šꜥyd.ṱ m-wḥm-sp 2 ḫr jr =k m ds n nṯr jw ḥꜣdj ḥr tp =k mꜥbꜣ n psd =k ḫmt n Rꜥw | בשמים, לא תהיה בארץ! אבוד אתה בסכין הגדולה הזאת, חתוך אתה שוב – פעמיים. נפול לך בסכין האל! מלכודת־דגים על ראשך, רומח בגבך; קלשונו של רַא | `הַתְמַלֵּא בְשֻׂכּוֹת עוֹרוֹ וּבְצִלְצַל דָּגִים רֹאשׁוֹ` (איוב מ:לא) | equivalent | כלי דיג בעורו ובראשו של יצור המים. שם זו שאלה לאדם, והתשובה היא "לא"; כאן האל עושה זאת. |
| 31,10 | jm ꜥꜣpp ḫft-n-Rꜥw mwt =k sp 2 ꜣqꜣ =k ꜣqꜣ rn =k gnn jbḥw.pl =k ṯtf mtw,t =k šp =k nn gmḥw =k ḫr ḥr ḥr =k sḫr tw | שם! אפופיס, אויב־רַא, תמות – פעמיים! תאבד, יאבד שמך! ירפו שיניך, שפוך ארסך; תיסמא, לא תביט! נפול על פניך! מופל אתה | `אֱלֹהִים הֲרָס שִׁנֵּימוֹ בְּפִימוֹ` (תהלים נח:ז); `חֲמַת לָמוֹ כִּדְמוּת חֲמַת נָחָשׁ` (תהלים נח:ה) | equivalent | שיני האויב נשברות, במזמור המדמה את הרשעים לנחש: . מוטיב משותף. |
| 31,18 | ḫr jr =k m(w)t =k nn ꜥnḫ =k sḫr tw ꜣs,t Nb,t-ḥw,t twt =sn ḥmi̯ =sn ꜣd =k ḫti̯ ḥmi̯ ṯ(ꜣ)s-pẖr šp =k dm tw ṯ(ꜣ)s-pẖr sḥtm bꜣ =k nn ꜥnḫ =k | נפול לך! תמות, לא תחיה! מפילות אותך איסיס, נֶפְתִּיס יחדיו, מסירות הן את זעמך. הסתלק! סור! – ולהפך. תיסמא, כָּלֶה אתה! – ולהפך. מושמד הבָּא שלך; לא תחיה | `לֹא-אָמוּת כִּי-אֶחְיֶה` (תהלים קיח:יז) | equivalent | אותו צמד, חיוב ושלילה, כנוסחה. במזמור אומר זאת הניצול על עצמו; כאן נאמר לאויב היפוכו. |
| 31,25 | nḥm =s ꜥ.du.{ṱ}⟨wj⟩ =k jṯi̯ =s rd.du =k wṱ =⟨s⟩ sḏb =k jn Rꜥw ḫpr ḏw jm =k jn Ḥr jrw šꜥyd jm =k qꜣjs.ṱ ntt.ṱ ḫr.ṱ ⸢dr⸣ bꜣ =k r šw,t =k | נוטלת היא את זרועותיך, לוקחת היא את רגליך, שולחת היא את תקלתך. רַא הוא המהווה רָע בך; חורוס הוא העושה טבח בך: כפות אתה, כבול אתה, נפול אתה. מורחק הבָּא שלך מן הצל שלך; | `עֹשֶׂה שָׁלוֹם וּבוֹרֵא רָע` (ישעיהו מה:ז) | equivalent | הרע שבא על אדם מיוחס במפורש לאל. שם הוא אומר זאת על עצמו כטענה כללית; כאן רַא מהווה רע לאויבו בלבד. |
| 32,2 | ⸢mj,t⸣.pl =k sꜣ =s Ḥr ḫnj =f rn =k jn Djfn,t ḏd stf mw r =k sswnu̯.⟨ṱ⟩ ḥr mw pri̯.n =k jm =f di̯ Šw mꜥbꜣ =f jm =k hrp =k nn bsi̯ =k ꜥꜣpp ḫft-n-Rꜥw | את שביליך; בנה חורוס – נועל הוא את שמך; תֶּפְנוּת היא האומרת: ייגרו מים נגדך! מרוסק אתה על המים אשר יצאת מהם; נותן שׁוּ את רומחו בך; תשקע, לא תגיח, אפופיס, אויב־רַא! | `כָּכָה תִּשְׁקַע בָּבֶל וְלֹא תָקוּם` (ירמיהו נא:סד) | equivalent | דברים הנאמרים על שקיעה במים, שממנה האויב לא יעלה. מוטיב משותף של קללה; בירמיהו מוטל ספר אל הנהר, וכאן הקול לבדו עושה זאת. |

### Parallels index (BR7)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 32,44 | tw≡w rdi̯ ḥr sḏ,t jrw.ḫr =tw wꜥ ḥf jw sd =f m rʾ =⸢f⸣ ⸢ḥr⸣ =f | אותם, ותן על השלהבת! יעשו נחש אחד, וזנבו בפיו, פניו | `וְעַל לִוְיָתָן נָחָשׁ עֲקַלָּתוֹן` (ישעיהו כז:א) | equivalent | הנחש הגדול, הכרוך, שעליו האל פוקד; כאן "נחש" היא המלה המצרית הכללית *ḥf*. |
| 32,50 | jri̯ ky m ḥr n msḥ mdn =f m-ḏd ⟨n⟩ḥꜣ-{nꜥḥr}ḥr jrw ky | עשה אחר בעל פני תמסח, ורישומו לאמור: אֲיֹם־הפנים. עשה אחר | `וְאַתָּה כַּתַּנִּים בַּיַּמִּים` (יחזקאל לב:ב) | divergence | יחזקאל מדמה את מלך מצרים עצמו ליצור המים, שהמצרים ציירו כאויב ושרפו. |
| 33,11 | ⸢ꜥd.ṱ⸣ snb.ṱ rnpi̯.ṱ sp 2 wbn.ṱ sp 2 psd.ṱ sp 2 rꜥw-nb ḫꜥi̯ =k m wjꜣ =⟨k⟩ | תקין אתה, בריא אתה; מתחדש אתה – פעמיים! זורח אתה – פעמיים! זוהר אתה – פעמיים, בכל יום ויום! תופיע בציך, | `חֲדָשִׁים לַבְּקָרִים רַבָּה אֱמוּנָתֶךָ` (איכה ג:כג) | equivalent | התחדשות בכל בוקר, הנאמרת אל האל. מוטיב משותף; שם מתחדשים חסדיו, וכאן האל עצמו. |
| 33,13 | ⸢kꜣ.n⸣ =⸢f⸣ ḥrw.ṱ r =f jri̯.n =f wꜣww ḏw r nm,t =f wḏb sw qn =f | חשב הוא כי רחוק אתה ממנו; חרש הוא רָעָה, אל בית־המטבחיים שלו; פנתה עבירתו | `יָשׁוּב עֲמָלוֹ בְרֹאשׁוֹ` (תהלים ז:יז) | equivalent | הרעה חוזרת אל מי שזמם אותה. מוטיב משותף. |
