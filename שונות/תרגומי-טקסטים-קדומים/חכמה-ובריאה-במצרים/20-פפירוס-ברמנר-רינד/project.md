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

## BR1 1,1–9,12

### Scope
Columns 1,1–9,12 of the Songs of Isis and Nephthys: 225 of the key's 455 lines (the opening rubric; the first songs, up to the heading
of 9,13). Well preserved: lost are a sign in 1,4, a word in 1,24 and 4,27; restored whole words in 1,2, 1,25, 1,27, 1,28, 5,26. Two women, "not opened",
shaven and bewigged, a drum in their hands and the goddesses' names on their shoulders, call the dead Osiris home.

### Sources consulted
The base (AED-TEI) with its lemmas and glosses; the TLA's German (`tr`), read only after each stretch was drafted, quoted in every entry. The
corpus's renderings through `lexmap`, `lex`, `grep`. No commentary or other translation is in the folder and none is cited. The notes on ritual
(the kites, the shaven priests, the Khoiak feast, Isis in the marshes, the dismembered Osiris) rest on common knowledge, not on a source; they say no more than that.

### Decisions
- **Refrains** (copied byte for byte): `הוֹ אִיחִי היפה, בוא אל ביתך!` (1,12 = 6,24; 8,14); `תבוא בנחת, אדוננו, ונחזה אותך!` (1,26 = 3,19; split over 2,7–2,8);
  `תבוא אל ביתך, לא תירא!` (2,18, 6,22, 9,12); `אֵבֶל גדול בין הָאֵלִים!` (2,2 = 4,16; 7,23); `תתחבר עמנו כגבר!` (2,9 = 3,22); `בוא לכאן אל נגנותיך!` (4,8 = 4,10; 5,1);
  `סֵת נהדף בשל כל הרע אשר עשה.` (2,19 = 6,21); `כאילו לא נהיה` (1,28, 6,3; 6,13 feminine, of `הבדידות`).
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
  8,11, 8,17–8,19, 8,22, 8,23, 9,6, 9,8–9,10. 7,23 (mꜣṯ "thought" for pr.t "mourning") may be a variant rather than a slip.

### Open decisions for the user
None that stops the work. 3,1 and 7,19 are the two lines whose sense stays doubtful.

### Progress log
- 2026-12-23: 1,1–1,28 drafted, checked by the coordinator. 2,1–9,12 drafted in four saves, `fill` and `verify` after each.
- Pass (a), fidelity: a script matched every base word to the פירוק and every Hebrew gloss to its line; then the lines against the TLA. Changed: 4,19 (one question), 5,9 (the
  genitive "of the rebels"), 7,20, 8,10–8,11, 7,6 (an added "for" removed), glosses in the פירוק.
- Pass (b), consistency: `lexmap` both ways. Changed: 8,27 sḫm (`עוצמה` is bꜣ.w's) to `הַסֶּחֶם`; 8,11; jty `ריבון` and ḥqꜣ-ḏ.t `שליט־העד` by the corpus.
- Pass (c), Hebrew: the lines read through as one text; `זְכַר` and `חֲזוֹת` vocalized. `build` is not run yet (the key is half done), so this pass will be repeated on the built file.
- `verify BR1`: four problems, all false positives of two gates (below). `check_bible_quotes.py`: clean.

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

### Lines shared with other texts
None. Inside the key: the refrains above; 1,20 ~ 8,5; 1,21 ~ 5,27; 2,4 ~ 1,15; 5,21 ~ 8,20; 3,12–3,13 ~ 8,8; 5,7 ~ 12,12; 6,25–6,26 = 11,21 (one line there).

### Proposals for the shared renderings
Beyond §16.7.1 (tla ids):
- **Gods, epithets:** ḫy (852398, 114450) `עולל`; ḥwn (500417) `עלם`; sḏ.tj (858943) `נער`; nww `ילד`; msṯ `יליד`; kꜣ `שור`; jd.t "cow" `פרה`, "womb" `רחם`; njk (80280) `בן־העונש`; Tebeh (170740) `תֶּבֶּהּ` ★;
  dšr.w (858938) `האדומים`; rp.t.du (851932) `שתי הגבירות`; rḥ.tj (95510) `שתי הָרֵעוֹת`; jty (852609) `ריבון`; ḥqꜣ-ḏ.t (851552) `שליט־העד`; nb-nḥḥ (400869) `אדון־הנצח`; bj.tj (853220) `מלך־הצפון`; nfr-ḥr `יפה־הפנים`;
  ꜥšꜣ-mrw.t (858937) `רב־האהבה`; wšb (50420) `וֶשֶׁבּ`; ꜣdj (856358) `אָדִי`; pr-ḥn `בית־חֶנוּ`; Mdnj.t `מֶדֶנִית`; ꜣw.tj (41) `אָאוּתִי`; nn-rḫ (858948) `הלא־נודע`.
- **Mourning:** pr.t (60330) `אֵבֶל` ★; bjf (54590) `התייפח` (rmi̯ stays `בכה`); nḫi̯ (86920) `ספד`; jꜣs (20900) `קרחת`; tp-mꜣs.t (850576) `ראש על ברך`; wꜥ.w (44360) `בדידות`; mḥi̯ (73360) `דאג`, mḥj (73370) `דאגה`; ꜣb (72) `נפרד`, m ꜣb `בפרידה`;
  mꜣṯ (67590) `הגה`, `הגיג`; wfḥ (853374) `יקד`; tꜣ of the heart (854574) `רתח`; smꜣ.wt (134740) `עלטה`; wni̯ (46280) `הזניח`; gꜣ.w (166220) `חיסרון`; jhꜣy (853243, 30160) `הוֹי`; hy n=k (97780) `הידד לך`.
- **Verbs:** pẖr (61900) `סבב`, pẖr n `סבב סביב`; ḫsf (854535) `הדף`; wdi̯ + sḏm=f (854503) `גרם ש־`; hbi (98020) `צנח`; jnq (27880) `כרך`; sꜣḥ (126980) `נגע`; ms (74700) `הוביל`; ḫpi̯ (116050) `חלף`; sḫn (142440) `נספח`; sqn (146130) `פצע`; ꜣpd (110) `אץ`;
  wšb ḥr (50340) `ענה בעד`; mki̯ (77020) `נצר`; ḥtm (111590) `השלים`; jꜥb (21680) `קיבץ`; sꜣq (127330) `אסף`; twt r (170480) `הלם`; ḫni̯ (117680) `נחת`; nmt (84490) `צעד`; pšš (62680) `פרש`; sfḫ (133780) `נשמט`; bṯ (854510) `נטש`; tnm (172530) `תעה`, passive `הותעה`; sḥꜣp (140410) `החביא`;
  jmn (26030) `הסתיר`; nbj (82520) `יצק`; ẖkr (124730) `קישט`; bꜥḥ (55080) `הציף` (jwḥ, 23000, too: a collision); wrḏ (48260) `יעף` / `עייף`; mḥ jb m (854514) `בטח`; qni̯ (854565) `ניצח`; rḫ ḥnꜥ `מיודע עם`.
- **Nouns:** nn.t (84660, 80950) `שחקים`; sꜣṯ.w (127650) `קרקע`; šn (155200, 155350) `חוג`; ḫb.t (115450, 98070) `גרדום`; ꜥḏ (42040) `שחיטה`; st.t (147400) `מיחוש`; jm.j.t-pr (854489) `שטר־הבית`; nh.t (85220) `מחסה`; qn (160970) `מצוקה`; nf (83280) `זדון`; ꜣd `זעם`, nšnj `רוגז` (§16.3); rḏw (97200) `הפרשה`; ḫm (116930) `דביר`;
  sꜥšꜣ (129290) `לחש־הגנה`; sḫm (858956) `הַסֶּחֶם`; ḏr-bꜣḥ (184800) `כמאז`; tp-ꜥ (171010) `כמלפנים`; ḫnt.w (119350) `קודם`.
- **Splits by sense:** ꜣḫ `זהר` (4,20) / `מועיל` (6,27); ḫsr `הוסר` (hair) / `גירש`; ḫpr.w `צורה` here / `הוויה` in BR5; ṯꜣy `גבר` / `זְכַר` (3,10, of the cows).

### Gate reports (not written around)
- `תֶּבֶּהּ` (2,10, 2,17, 7,13) trips the ark gate (`תבה`): license it by `tbh` / tla170740.
- `לשבת` "to sit" (4,11) trips the שבת gate: exempt the infinitive, or license it by tla177080.

### Lessons for the guidelines
- In a refrain text, read all copies before the first line: three pre-set refrains changed then, none after.
- The TLA prints a sentence under the label of the line where the last one ended: shift by one when quoting it beside a line.

## Parallels index
