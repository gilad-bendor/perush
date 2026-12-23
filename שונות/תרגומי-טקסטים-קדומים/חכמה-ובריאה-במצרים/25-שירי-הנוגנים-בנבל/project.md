# Project 25: The Harpers' Songs (`שירי הנוגנים בנבל`)

## Scope (Round 12 run 4, 2026-12-23)
The songs that the harper sings in the tomb, 204 lines.
- **HR1**: the song from the tomb of king Antef (`A`, papyrus Harris 500, 6,2–7,3); the three songs of the priest Neferhotep, TT 50 (`B`, `G`, `J`); Paser, TT 106 (`C`); Inherkhau, TT 359 (`D`).
- **HR2**: Nefersekheru (`S`), Thotemhab TT 194 (`F`), Tjanefer TT 158 (`H`), Panniut TT 331 (`I`), Piay TT 263 (`K`), Amenemhet TT 163 (`L`).
Left out by the rule (`../renderings.md` §17.1): Djehutimes TT 32 (26 % lost), Tjanefer's first song, TT 355, and pieces too short.

## Base text
AED-TEI (TLA 2018, CC BY-SA 4.0): `../../sources/AED-TEI/Harpers-Songs/`. Other copies, for the apparatus (`egypt_tools.py data HR1 --wit`, `HR2`): the Antef song in Paatenemheb's tomb; `F` in TT 364 and TT 23; `H` in TT 373, 178, 159.
The letters of the songs are the TLA's, after Lichtheim 1945 (JNES 4; in copyright, not consulted).

Labels, names, key terms, fixed strings, gates: `../renderings.md` §17.

## HR1

The Antef song and the songs of Neferhotep (three), Paser and Inherkhau, 115 lines, drafted 2026-12-23 (one translator, three readings of their own), then reviewed independently ("Review", below). HR2 and CB2 were read in the Egyptian before the shared words were fixed. The German was opened only after A, B, G + J and C + D were on disk.

### Decisions
1. **The tomb words, one Hebrew each** (binding for HR2 and CB2): ḥw.t `אחוזת־קבר` (a god's ḥw.t: `בית`, J15), mꜥḥꜥ.t `בית־קבורה` (LR1 9.22; revises the draft `קבר` of §17.4, because js is `קבר` in AM, PH, LO1), ḥr.t `מתחם־קבר` (one man's tomb; SI B303 `בית־הקברות` is the cemetery), js `קבר`, mr `פירמידה`, ꜥꜥ `כוך`, ẖr.t-nṯr `חלקת־האל`, s.t `מקום`, jm.j-wr.t `צד־המערב` beside jmn.t(t) `המערב`.
2. zbi̯ of generations `עבר` (`דורות עוברים`), not `הלך`: šmi̯ `הלך` stands in the same song (A6,9, A7,2), and Qoh 1:4's `דּוֹר הֹלֵךְ` belongs to the apparatus. The TLA: "schwinden dahin".
3. mn `נשאר` everywhere (the other generations A6,4, the tombs C2, the name D6, CB2 v2,6): the texts answer each other with this word.
4. A6,3 ⟨wḏy⟩ "journey" with the base; the papyrus has "harm", and the note says so.
5. A6,6 `sḏdw=tj m sḏd.w=sn` "with whose sayings one converses" (after the TLA; first drafted "told in their sayings").
6. A6,9 two sentences: `ꜣḫ n=k šms jb=k` "it is useful for you to follow your heart" is one (revised in the review; the TLA divides otherwise, in the note).
7. A6,12 `m wḏ jb=k` "at your heart's command"; Paatenemheb's copy has `m ḥḏi̯ jb=k` "do not harm your heart" (= D9): in the note.
8. B21–B22 `[jw bn mꜣꜣ=f]` "and is not to be seen" (*bn* + infinitive + object), with the TLA; active in the note.
9. C11–C12 dmḏ.yt "the sum of their hours" is what `ḥr=s` refers to.
10. D2 `jnk` kept as written ("I am this noble"); that it may stand for wrd.wj (B1-2) is in the note. nfr opens the next clause ("good is what the god did for him").
11. D7 Nun and the north wind rendered with one verb pair, ḫdi̯ / ḫnti̯ `מפליג צפונה` / `דרומה`.
12. Split words of the base (`A6,4-6,5` …) stay lines of their own; a preposition at a line's end moves to the word it governs (A6,6, D5, J6).
13. `מִרְעֶה` for šꜣ (B13; the corpus has `ביצה`, which also reads "egg").

### Fixed strings
- `עֲשֵׂה יום טוב` (jri̯ hrw nfr); `לֵךְ אחר לבך` (šms jb=k); `בהיותך` (wnn=k), `בעת היותך` (m trj wnn=k), `לעת היותו`; `דורות עוברים` (ẖ.t.pl ḥr zbi̯.t), `ונוער בא אל מקומם`, `מאז ימי האל` (ḏr rk nṯr).
- `עד בוא היום ההוא, שעוגנים בו` (r jy.t hrw pfj n mnj jm=f: B9, D16); `היום ההוא של העגינה` (without jm=f: C5, J1).
- `אין הולך אשר בא שוב` (A7,2–7,3, C12); `התעלם מכל רעה, זכור (לך) שמחה` (B8–9, C5); `כמי שלא נהיו`; `תן שפע על` + the good (A6,11, B28, C11); `אל ייעף לבך` (m wrd jb=k); `זרי שושנים ודודאים אל חזך`; `שמן־קֶמְיוּ, שמן־הראשית`; `מוזגים הם אל הקרקע`.
- The opening: `אמר הזמר בַּנֵּבֶל, אשר ב<tomb word> של אוֹסִירִיס <title>, X אמיתי־הקול`.

### Proposals
- ẖ.t "generation" `דור`; ḏꜣm `נוער`; jm.j.w-ḥꜣ.t `הקדמונים`, ẖr.j-ḥꜣ.t `מקדם`; ꜣḫ, pl. always vocalized `אָחִים` ("brothers"); sꜥḥ `אציל` / `גוף חנוט`; jꜣkb `אֵבֶל`, nḫ.wt `קובלנה`, sbḥ `צעקה`; mnj `עגן` / `עגינה`; stꜣ of the coffin `גרר`; šꜣ.w `גורל` / the god `שַׁאי`; sw "date" `מועד`; dmḏ.yt `סכום`; ꜥḥꜥ.w `משך־הימים`; tp-tꜣ `חיי־הארץ`.
- mkḥꜣ `התעלם מ־`; ḥꜣ.w `שפע`; bꜣgi̯ `רפה`; wnḫ `לבש`; gs `סך`; wdḥ `מזג`; tpi̯ `שאף`; snḏm `שרוי בנועם`; wni̯ `חמק מ־`; jsq `התמהמה`; ṯnr `עַז` / ẖzj `עלוב`; pr-ꜥ `בעל־הזרוע`; nḫ.w `מגן`; nby `שומר`; sni̯ `עבר`; swꜣš `הוקיר`; sꜣḫ `עשה לאָח`; sjp `מסר`; tḫ.t `שיכרון`; mtj `מדייק` (a man) / `נכון` (a land); ꜥqꜣ `ישר`; qbḥ `רגוע`, hru̯ `שליו`, srf `מתרווח`.
- wꜥb-ꜥ.wj `טהור־הזרועות` (BD); sm `כוהן־הסֶם`; ꜣby `נמר`; s.t-mꜣꜥ.t `מקום־האמת`; ꜥꜣ-n-jz.t `גדול־הצוות`; nb.t-ꜥnḫ `גבירת־החיים`; ṯḥn.t `פאיינס`; Šsmw `שֶׁסְמוּ`; Ḏd.w `ג׳דו`; Jmn-m-jn.t `אֲמֶנֶמִינֶת`.

### Key findings
- One tomb holds the doubt and the reply: B repeats Antef's lines ("their houses are ruined, their place is not"), and G answers with Antef's own verb: "I have heard these songs that are in the tombs … why is the like done to the land of eternity?" (G3–G4). For G, life is the dream (G6).
- The same opening leads to opposite ends: "those who built tombs – their places are not" (A6,5), "remain in the West" (C2), "make yourself a tomb … your name will remain in it" (D5–D6).
- Death is a mooring; the lyric of the day (oils, lotus, mandrakes, "your sister who is in your heart", B6–B8, D10–D12) is the love songs' own.
- Bread for the man without land is what gives a name (B13): the good day is not the whole advice.
- Qohelet: D3 + D7 (a generation passes, the young come; the water goes north, the wind south, every man to his hour) stand beside Qoh 1:4–7, generation, wind and rivers in the same order of thought; A6,9–6,11 beside Qoh 9:7–10, 11:9; no return beside Job 7:9–10, 10:21. Shared motifs. Absent here: judgement (Qoh 11:9), vanity, a giver of the days. Absent there: the tombs, the harp, the embalmed dead.
- Amos 6:5–6 has the harp and the "first of oils" (tp.t, B6) at one feast, as a reproach.

### Open points
- Gate false positive: `במָאנוּ` B4 (read as the root מאן; licence Mꜣnw, tla67160); passed for now with the entry's `[היתר שער: …]`.
- Not understood: B17 ḥm, B19 nfr jr[_], B26 jw[_], B27 wg; J3, J15 jr.t jr.t "eye (to) eye".
- The renderings' §17.4 formula should take mꜥḥꜥ.t `בית־הקבורה`.

## HR2

Nefersekheru, Thotemhab, Tjanefer, Panniut, Piay, Amenemhet, 89 lines, drafted 2026-12-23; the German was opened after S, after F + H, and after I + K + L were on disk. Reviewed independently ("Review", below).

### Decisions
1. The tomb words, zbi̯, wni̯, ḥn, wꜣḥ, sḫꜣ.tw=k, the opening: as HR1.
2. S7 `n jsq.t ḏfꜣ.pl=k` is n sḏm.t=f, "before your food is withheld", `טרם` (after the TLA; first drafted as a plain negation).
3. S8–S9 "'dead' and 'akhs' one says to them" (after the TLA's division), so S9's `sr pw` opens the address to the tomb's owner.
4. S13 `swt zp-2` the word twice, `ואולם, ואולם` (§16.7.1), though the base has the lemma of the repetition mark.
5. F9 `ḥ~n~r ḫru̯=tw` "'If only!' they say" (after the TLA), not a wish of the singer.
6. F10–F12 the possessive before its noun stands on a line of its own; the Hebrew changes the two words' places: `הלבב | שלי` (revised in the review). F12 `m gḥ=f` "from its exhaustion"; "in its exhaustion" in the note.
7. F13 wꜣḥ "lay down" `הניח`, F4 "cease" `חדל` (and HR1 C11): by sense.
8. H, I, K, L: the chains of sḏm=f are futures, wishes or promises (the form does not decide).
9. I3, I4 `n jy=f n=k` "for he comes to you" (the base's n is the conjunction), not a negative.
10. `אֵלְךָ` K3, `תַּמִּים` H9, L6, vocalized: unvocalized "I will go", "innocent".

### Fixed strings
- `תקיץ בשלום` (rs.ṯ m-ḥtp: S1, K2); `יקראו לך` (njs.tw=k: H13, K2; with a named caller `תִּיקָּרֵא`, L3-4); `יזכרו אותך` (sḫꜣ.tw=k: HR1 J8, S13, L3); `יענה לך אָתוּם` (H2, I8); `עם בוקר` (HR1 B4, I6, K6); `אמיתי־קול תהיה` (H9, L2).

### Proposals
- wḥm + infinitive "do again" `חזר ל־`; ḫꜣꜥ `עזב`; wšb `ענה`; ꜥš / njs both `קרא`; spr.t `עתירה`; ḏm `הגה` (a name); fqꜣ `שכר`; ẖr.t `חלק`; bjꜣ "firmament" `כיפת־השמים`; mt `עורק`, ḏ.t `גווייה`, ꜥ.t `איבר`; sḫni̯ `שכן`; gḥ `תשישות`; r-tr.wj `בשתי־העתות`.
- wḥm-ꜥnḫ (the frog) `השב־לחיות`: the same string as the epithet of §17.4; Mꜣ-ḥḏ `הראם־הלבן`; Mnṯw `מוֹנְתוּ`; Ḥzꜣ.t `חֶסָאת`; Pqr `פֶּקֶר`; Nšm.t `נֶשְׁמֶת`; Mr.t `מֶרֶת`; ṯꜣs `מימרה` (sḏd.w `אמרה`).

### Key findings
- S8–S9, S14: even the first gods have lost their names and are only "akhs"; the dead man's hope is that his is uttered twice a day "in the mouth of men": the subject of CB2 v3.
- S11 plays on the owner's name: *nfr sḫr.w* `אשר טוב עניינו`, Nefer-sekheru.
- S13 "Who is here for ever?" stands alone among blessings.
- F6–F8: they are asked for by name, and there is not a brick; "their goods are left to others", beside `וְעָזְבוּ לַאֲחֵרִים חֵילָם` and `קָרְאוּ בִשְׁמוֹתָם` (תהילים מט:יא–יב): the closest verbal contact of the two keys; a shared motif.
- H and K answer the Antef song in detail: one eats there "as on earth", goes out to be fed, hears the children's requests at the door.
- K3 "follow your god" uses the verb of "follow your heart".

### Open points
- S6 jbr, S7 `[t]w[ti̯]` and L12: uncertain or lost. I2–I4 are broken; who "comes to you" is not said.
- No gate bug in this key.

## Review: HR1, HR2 (2026-12-23, an independent reviewer)

**Hebrew reading by a second reader: 27 lines changed** (HR1 21, HR2 6; 2026-12-23), nearly all by a vowel. The five most telling:
- Bare imperatives heard as a past or a participle: `ראה` → `רְאֵה` (A6,5, A6,7), `זכור` → `זְכוֹר` (B9, B23, J1, C5, C8, D13), `התעלם` → `הִתְעַלֵּם` (B8-9, C5).
- B16 `באה בעתה` ("terror came") → `בְּעִתָּהּ`; B26 `מיד בעל־הזרוע` ("at once") → `מִידֵי`.
- B8 `תן זמר ונגן` ("a song, and play") → `זַמָּר וְנַגָּן`.
- J4 `יפנו הם את טובך` ("they will clear away") → `יַפְנוּ`; D3 a dash before the predicate: `נהיו לדור – עוברים`.
- HR2 K6 `תרצה את אָתוּם` ("you will want") → `תְּרַצֶּה`; S11 `תבוא כמו | שהנך` → `כפי | שהנך`.

**Pass 0 was blind for all 204 lines** (HR1 115, HR2 89): the reading was written to disk from the source file alone, before any annotated file, intro, this file or the German; the coordinator's points and `renderings.md` §17 were opened after it.

`>` lines changed per pass: **HR1** 18 (fidelity), 1 (consistency), 3 (the Hebrew), 21 lines in all; **HR2** 17, 0, 5, 21 lines in all. Some 60 bullets of the apparatus were changed, most of them cut down to what the lines or the base say; three rows of comparison were dropped or reworded (B23 rests on a gap; S12 / Prov 27:1; D16).

Notable changes:
- A6,9 `תהיה שלם! לבך (נתון) להשכיח זאת מן הלב; מועיל לך. לֵךְ אחר לבך בהיותך` → `יהיה לבך שלם, להשכיח זאת מן הלב; מועיל לך ללכת אחר לבך בהיותך`: the division was the TLA's and left "useful for you" without a subject. Paatenemheb's copy lacks the whole passage from *wḏꜣ* on, not only these words, so it does not decide.
- J9 `יעבור את ארונך` → `יעבור ארונך`: the coffin passes, the ba does not pass it.
- J9-10 `מסור` → `מסור אתה`: the stative's person.
- C11 `לא חדל שַׁאי` → `אין שַׁאי חדל` (*bw sḏm.n=f*); B19 `לא יונח` → `לא הונח` (*n sḏm.tw=f*).
- B18 "works of the storehouses" → `לאוצרות`; B10 `ל־[…]ו` → `לאלה אשר לו […]`; J3 `אליהם` dropped (it is J4's `לפניהם`).
- D3 `תארים אשר נהיו כדור` → `תֳּאָרִים אשר נהיו לדור`: "titles", "a ball".
- B15 `מועמדים גופיהם` ("candidates") → `מעמידים את גופיהם`; B8 `משורר` ("poet") → `נגן`, as CB1 7,3; B21 `[החוזה]` ("the contract") → `[מי] [שחוזה]`.
- S10–S11 `בצו האל, חורוס. תהיה חי; | טוב העניין` → `בצו־האל של חורוס. תהיה חי, | אשר טוב עניינו`: a genitive read as an apposition, and an epithet like *nfr ꜥḥꜥ.w* in S2.
- S12 `אשר אינן באות` → `אשר לא יבואו` (*nn sḏm=f*); S7 the ka `עובר` → `עבר`, F8 `ממהרים` → `מיהרו` (statives).
- F9–F10 `אומרים הם` → `אומרים`; `מאשר אני חוזה` ("than what I see") → `את אשר חזיתי`.
- F10-11, F11 `זה שלי, | לבבי` → `הלבב | שלי` (the two words change places, and the note says so).
- I3–I5 `אז יאמרו | [לך]: תהלל` → `… אליך" – יאמרו | [לך]. תהלל`: *kꜣ=tw* closes its quotation, as *ḫru̯=tw* in F9; I3-4 `נִתֵּן`.
- H12 `כשכר` ("as beer") → `כְּשָׂכָר`; I10 `פניות` → `פָּנִיוּת`; L3-4 `יקראו לך` → `תִּיקָּרֵא`, because the caller is named (L4, "by Re").

Open: G1, D1 *n* "of" or "to" the owner of the tomb; J3, J15 "eye"; S8–S9 whether "[the dead]?" belongs to "their names are forgotten"; F7 the second *r*; I2–I4 who comes; B22 `[spr]=[f]` may be "when he arrives".

`../renderings.md` §17 rows to change: §17.6.3 `לֵךְ אחר לבך` (imperative; A6,9 has the infinitive), `יקראו לך` (not with a named caller: L3-4), add šmꜥ.w `נגן`; §17.3 ḥs / šmꜥ likewise. For the finalization: wꜥb-ꜥ.wj is `טהור־הזרועות` (BD 73, HR1) but `טהור־הידיים` in AT2 P5, P13; ẖzj is `עלוב` (KG, MR, PH, HR1) but `חלש` in CB1 7,12.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (HR1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| A6,2 | ḥs,w[,pl] [n],tj ⸢m⸣ ḥw,t Jni̯.tw≡f mꜣꜥ-ḫrw n,tj m-bꜣḥ pꜣ | השיר אשר באחוזת־הקבר של אִנְתֶּף אמיתי־הקול, אשר לפני | `אֲחֻזַּת קֶבֶר` (בראשית כג:ד) | equivalent | שם חלקת אדמה הנקנית לקבורה, וכאן מבנה הקבר עצמו; צירוף עברי טבעי, ולא זיקה. |
| A6,3 | ḥs,yw m ⟨bn,t⟩ wꜣḏ pw wr pn nfr ={j} šꜣ,w nfr ⟨wḏy⟩ ẖ,t⟨.pl⟩ ḥr sbi̯.t k,t.pl ⟨ẖ,t.pl⟩ ḥr | הזמר בַּנֵּבֶל. רענן הוא הגדול הזה! טוב הגורל, טוב המסע. דורות עוברים, ודורות אחרים | `דּוֹר הֹלֵךְ וְדוֹר בָּא וְהָאָרֶץ לְעוֹלָם עֹמָדֶת` (קהלת א:ד) | equivalent | אותו משפט פתיחה, "דורות עוברים"; אבל כאן נשארים דורות אחרים, ואין מלה על הארץ. מוטיב משותף. |
| A6,5 | ꜣḫ.w.pl m-mj,tt qrs.w m mḥr{,t}.pl =sn qd⟨.pl⟩ ḥw,wt.pl nn-wn s,t.pl =sn ptrj | האָחִים, כמו כן, קבורים בפירמידות שלהם. בוני אחוזות־הקבר – מקומותיהם אינם. רְאֵה | `עִם-מְלָכִים וְיֹעֲצֵי אָרֶץ;    הַבֹּנִים חֳרָבוֹת לָמוֹ` (איוב ג:יד) | equivalent | מלכים ויועצים הבונים לעצמם מה שיהיה לחורבה; שם הם נחים, וכאן גם המקום איננו. מוטיב משותף. |
| A6,7 | rsj ptrj s,t.pl jr,j jnb.w.pl =sn fḫ.w nn-wn s,t.pl =sn mj n,tj n{n} | מאוד. רְאֵה את המקומות אשר להם: חומותיהם הרוסות, מקומותיהם אינם, כמי שלא | `וְהָיוּ כְּלוֹא הָיוּ` (עובדיה א:טז); `כַּאֲשֶׁר לֹא הָיִיתִי אֶהְיֶה` (איוב י:יט) | equivalent | אותו דימוי, על הגויים ולא על המתים; ראו גם . מוטיב משותף. |
| A6,8 | bw jy =⟨tw⟩ jm sḏd =f qd =sn sḏd =f ḫ⟨r⟩,t =sn stm{.tw} =f jb⟨.pl⟩ =n r | אין בא משם, שיספר את אופיים, שיספר את צורכיהם, שירגיע את לבותינו, עד אשר | `כֵּן יוֹרֵד שְׁאוֹל לֹא יַעֲלֶה. לֹא-יָשׁוּב עוֹד לְבֵיתוֹ` (איוב ז:ט-י) | equivalent | איוב אומר שהמת לא ישוב; כאן נאמר גם מה היינו רוצים לשמוע ממנו. מוטיב משותף. |
| A6,9 | r bw šmi̯{.pl} =sn jm ={j} wḏꜣ =k jb =k r sm~hꜣ.t jb ={j} ḥr =s ꜣḫ n =k šms jb =k wnn =kw | אל המקום אשר הלכו לשם. יהיה לבך שלם, להשכיח זאת מן הלב; מועיל לך ללכת אחר לבך בהיותך. | `וְהַלֵּךְ בְּדַרְכֵי לִבְּךָ` (קהלת יא:ט) | equivalent | אותה עצה; שם באה מיד אחריה אזהרת הדין, וכאן היום שאין בו שומע. |
| A6,9 | r bw šmi̯{.pl} =sn jm ={j} wḏꜣ =k jb =k r sm~hꜣ.t jb ={j} ḥr =s ꜣḫ n =k šms jb =k wnn =kw | אל המקום אשר הלכו לשם. יהיה לבך שלם, להשכיח זאת מן הלב; מועיל לך ללכת אחר לבך בהיותך. | `וְלֹא תָתוּרוּ אַחֲרֵי לְבַבְכֶם` (במדבר טו:לט) | divergence | התורה אוסרת את מה שהזמר ממליץ עליו. מוטיב משותף. |
| A6,10 | jmm ꜥnt,jw ḥr tp =kw wnḫ =k m p(ꜣ)q,t gs{w} tj m bjꜣ(,t).pl mꜣꜥ.wt | תן מור על ראשך, תלבש מלמל, סוך את עצמך בפלאים אמיתיים | `בְּכָל עֵת יִהְיוּ בְגָדֶיךָ לְבָנִים; וְשֶׁמֶן עַל רֹאשְׁךָ אַל יֶחְסָר` (קהלת ט:ח) | equivalent | הבגד והשמן על הראש, באותו צירוף, בתוך אותה עצה. מוטיב משותף. |
| A6,12 | jri̯ (j)ḫ,t.pl =k tp tꜣ m wḏ jb =k ⟨r⟩ jwi̯⟨.t⟩ n =k hrw ={j} pfꜣw n sbḥ{,wt}.pl bw sḏm{.n} ={j} | עֲשֵׂה את אשר לך על הארץ בצו לבך, עד אשר יבוא אליך היום ההוא של הצעקה. אינו שומע | `כֹּל אֲשֶׁר תִּמְצָא יָדְךָ לַעֲשׂוֹת בְּכֹחֲךָ עֲשֵׂה` (קהלת ט:י) | equivalent | עשה כל עוד אתה יכול, כי במקום שאתה הולך לשם אין. מוטיב משותף. |
| A7,2 | jri̯ h[r]w nfr m wrd.w n ={j} =⟨k⟩ jm =f m =k nn rḏi̯.n ={j} jṯi̯⟨.tw⟩ ={j} (j)ḫ,t.pl.ṱ =f ḥnꜥ =f ={j} m =kw nn-wn šmi̯ | עֲשֵׂה יום טוב, אל תיעף בו! הנה, לא ניתן שיילקח רכושו של (איש) עִמּוֹ; הנה, אין הולך | `וּמְאוּמָה לֹא יִשָּׂא בַעֲמָלוֹ שֶׁיֹּלֵךְ בְּיָדוֹ` (קהלת ה:יד) | equivalent | `כִּי לֹא בְמוֹתוֹ יִקַּח הַכֹּל` (תהילים מט:יח) ו־ – אין לוקחים דבר עמנו. מוטיב משותף. |
| A7,3 | ꜥnw | שוב. | `בְּטֶרֶם אֵלֵךְ וְלֹא אָשׁוּב` (איוב י:כא); `אֲנִי הֹלֵךְ אֵלָיו וְהוּא לֹא יָשׁוּב אֵלָי` (שמואל ב יב:כג) | equivalent | אותה הליכה בלא שיבה. מוטיב משותף. |
| B2 | sr pw mꜣꜥ pꜣ šꜣ,w nfr ḫpr ẖ,t.pl ḥr zbi̯.t ḏr rk | השַּׂר האמיתי הזה! הגורל הטוב נהיה. דורות עוברים מאז ימי | `דּוֹר הֹלֵךְ וְדוֹר בָּא` (קהלת א:ד) | equivalent | כאן, עם B3, שני האברים: הדורות עוברים, והנוער בא במקומם; קהלת מוסיף את הארץ העומדת. מוטיב משותף. |
| B5 | ḥr šzp fnḏ nb ḥr tpj ṯꜣw ḥḏ tꜣ msi̯ =sn rssj | מתעברות, כל אף שואף רוח. האירה הארץ – כל אשר ילדו, כולם | `נִשְׁמַת חַיִּים` (בראשית ב:ז) | equivalent | הנשימה כסימן החיים; כאן היא של כל אף, בכל בוקר, ואין מי שנופח. מוטיב משותף. |
| B6 | jwi̯ =sn r s,t jr.pl jri̯ hrw nfr pꜣ jt-nṯr jmm qmy tp,t | באים אל המקום אשר להם. עֲשֵׂה יום טוב, אבי־האל! תן שמן־קֶמְיוּ, שמן־הראשית, | `הַפֹּרְטִים עַל פִּי הַנָּבֶל` (עמוס ו:ה); `וְרֵאשִׁית שְׁמָנִים יִמְשָׁחוּ` (עמוס ו:ו) | equivalent | הנבל, השיר ו"ראשית השמנים" בסעודה אחת: עמוס מוכיח את הסועדים, והזמר מזמין אליה. מוטיב משותף. |
| B7 | twt r fnḏ =k mꜣḥ.w.pl sšn.pl rrm,t.pl r šnb,t [=k] sn,t =k | יחדיו אל אפך, זרי שושנים ודודאים אל חזך. אחותך, | `הַדּוּדָאִים נָתְנוּ רֵיחַ` (שיר השירים ז:יד) | equivalent | אותו פרי, גם שם בסביבת האהבה. מוטיב משותף. |
| B9 | ḏw,t nb.t sḫꜣ n =k rš,wt r jy.t hrw pfj n mnj jm =f r pꜣ tꜣ mr sgr jw,tj […] […] | מכל רעה, זְכוֹר לך שמחה, עד בוא היום ההוא, שעוגנים בו אל הארץ האוהבת דממה, אשר אין […] […] | — | equivalent | `וְלֹא כָּל-יֹרְדֵי דוּמָה` (תהילים קטו:יז) – גם שם ארץ המתים היא מקום של דממה; שם אין בה הלל, וכאן היא "אוהבת" אותה. מוטיב משותף. |
| B11 | pr.pl =sn fḫ n wn s,t =sn st mj n,tj n ḫpr =w ḏr rk nṯr nꜣ nb.pl […] […] | בתיהם הרוסים, מקומם איננו; הם כמי שלא נהיו מאז ימי האל. האדונים […] […] | — | equivalent | `וְלֹא-יַכִּירֶנּוּ עוֹד מְקוֹמוֹ` (תהילים קג:טז; כך גם איוב ז:י) – המקום שאינו זוכר את יושבו; כאן המקום עצמו איננו. מוטיב משותף. |
| B13 | jmm tʾ.pl n jw,tj šꜣ =f ḫpr n =k rn nfr n m-ḫt nḥḥ nw n =k r sm? […] […] [m] [jnm] | תן לחמים למי שאין לו מִרְעֶה, ויהיה לך שם טוב לעתיד, לנצח. הבט לך אל כוהן־הסֶם? […] […] [בעור] | `טוֹב-עַיִן הוּא יְבֹרָךְ:    כִּי-נָתַן מִלַּחְמוֹ לַדָּל` (משלי כב:ט); `טוֹב שֵׁם מִשֶּׁמֶן טוֹב` (קהלת ז:א) | equivalent | הלחם לעני והשם הטוב: כאן הם סיבה ותוצאה. מוטיב משותף. |
| B16 | ḥr jy.t r trj =s Šꜣy ḥr ḥ{b}s⟨b⟩ sw =f srs.n =k? […] […] | באה בְּעִתָּהּ; שַׁאי סופר את מועדיו. הֵעַרְתָּ? […] […] | `אִם חֲרוּצִים יָמָיו מִסְפַּר-חֳדָשָׁיו אִתָּךְ` (איוב יד:ה) | equivalent | ימי האדם ספורים אצל מי שקבע אותם; כאן סופר אותם אל הגורל. מוטיב משותף. |
| B22 | sw hrw ḥḏi̯ ḥꜣ,t(j).w.pl pꜣ ḏi̯ pr ḥr [ptḫ] [ḥr] [tꜣ] [spr] =[f] […] | מועד, היום המחריב לבבות, הנותן את הבית [מושלך] [על] [הארץ]; [יגיע] [הוא] […] | `וְאֵין שִׁלְטוֹן בְּיוֹם הַמָּוֶת` (קהלת ח:ח) | equivalent | יום שאין לאדם יד בקביעתו; השיר מוסיף שאין לו מועד ידוע. מוטיב משותף. |
| B24 | wr.t n wn jy.t ꜥnn ꜣḫ n [=k] [wn] […] | מאוד. אין בא ושב. מועיל לך [היות] […] | `וְאֹרַח לֹא-אָשׁוּב אֶהֱלֹךְ` (איוב טז:כב) | equivalent | הדרך שאין ממנה שיבה. מוטיב משותף. |
| B26 | ẖzj m-ꜥ pr-ꜥ n ⟨jsq⟩ n,tj m […] ḏi̯? =k jw[_] […] […] | העלוב מִידֵי בעל־הזרוע; לא מתמהמה אשר ב־[…] …? […] […] | `וְאִישׁ זְרוֹעַ לוֹ הָאָרֶץ` (איוב כב:ח) | equivalent | אותה מטונימיה לאדם האלים. מוטיב משותף. |
| G4 | ẖr,t-nṯr ḥr-m pw jri̯.t m-mj,tt r pꜣ tꜣ n{.t} (n)ḥḥ mtj ꜥqꜣ jw,tj ḥr(,w) bw,t =f pw ẖnn(,w) nn-wn ḥr | חלקת־האל. למה זה לעשות כך לארץ הנצח, הנכונה, הישרה, אשר אין בה פחד? תועבתה היא המהומה, אין המכין | `שָׁם רְשָׁעִים חָדְלוּ רֹגֶז;    וְשָׁם יָנוּחוּ יְגִיעֵי כֹחַ` (איוב ג:יז) | equivalent | גם שם ארץ המתים היא מקום בלי מהומה; איוב אומר זאת מתוך משאת המוות, והזמר מתוך הגנה עליה. מוטיב משותף. |
| G6 | tm n ḫpr.n jsq m Tꜣ-mrj nn wꜥ tm spr n =f jr ꜥḥꜥ jrr.t.pl tp tꜣ sp ⟨pw⟩ n{.t} rs,wt ḏd.tw jy,j ꜥd wḏꜣ n pḥ | כולם. אין התמהמהות נהיית בתָּא־מֶרִי, אין אחד שאינו מגיע אליה. הנה, משך־הימים של הנעשה על הארץ – עניין של חלום הוא. אומרים "באת תקין ושלם!" למגיע אל | `כַּחֲלוֹם יָעוּף וְלֹא יִמְצָאֻהוּ` (איוב כ:ח) | equivalent | שם חלום הם חיי הרשע, וכאן חיי כל אדם על הארץ. מוטיב משותף. |
| J3 | pꜣ jt-nṯr ḫy pꜣy =k wḏ(j) ẖnm =k nb,pl-(n)ḥḥ ḏd.wj rn =k n-ḏ,t sꜣḫ m ẖr,t-nṯr nṯr(.pl) nb(.pl) šms =k ḏr wn =k ꜥq =k jr,t? jr,t? | אבי־האל, הוי, מסעך! תתאחד עם אדוני־הנצח; מה מתמיד שמך לעד, עשוי אָח בחלקת־האל! כל הָאֵלִים אשר הלכת אחריהם מאז היותך, נכנסת עין בעין? | `עַיִן בְּעַיִן נִרְאָה` (במדבר יד:יד) | equivalent | אם הקריאה נכונה, זה אותו ביטוי: מלת "עין" הכפולה לראייה פנים אל פנים של אל. מוטיב משותף, לא זיקה. |
| J14 | nn s{nf}⟨mḫ⟩.tw rn =k mj ntk mꜣꜥ | לא יישכח שמך, כי אתה האמיתי | `זֵכֶר צַדִּיק לִבְרָכָה` (משלי י:ז); `כִּי נִשְׁכַּח זִכְרָם` (קהלת ט:ה) | equivalent | השם נשמר לאדם הישר; ובניגוד לשניהם . מוטיב משותף. |
| C12 | r w[n]w,t⟨.pl⟩ =s⟨n⟩ n rḏi̯ ḥr =s (n)n-wn šmi̯.w{.pl} jy ꜥn jri̯ hrw nfr […] sḫpr? tj? | של שעותיהם – אין נותנים עליו (עוד). אין הולך אשר בא שוב. עֲשֵׂה יום טוב, […] הִוָּה? אותך | `מִסְפַּר-חֳדָשָׁיו אִתָּךְ:    חֻקָּו עָשִׂיתָ וְלֹא יַעֲבֹר` (איוב יד:ה) | equivalent | מספר ימים שאין מוסיפים עליו. מוטיב משותף. |
| D7 | jmn,tt nnw ḫdi̯ mḥ,yw.pl ḫnty z nb r wnw,t =f jri̯ | המערב. נוּן מפליג צפונה, רוח הצפון – דרומה, כל איש – אל שעתו. עֲשֵׂה | `הוֹלֵךְ אֶל דָּרוֹם וְסוֹבֵב אֶל צָפוֹן` (קהלת א:ו); `כָּל הַנְּחָלִים הֹלְכִים אֶל הַיָּם` (קהלת א:ז) | equivalent | אחרי הדור ההולך והדור הבא (כאן D3, שם א:ד) באים בשני הטקסטים הרוח והמים במסלולם. בקהלת הם סובבים וחוזרים בלי סוף; כאן יש לכל אחד כיוון אחד, ולאדם שעתו. מוטיב משותף; אין הוכחה לזיקה. |
| D12 | r-gs =k jmi̯ ={k} ḥḏnw jb =k ḥr ḫpr.t.pl nb(.t.pl) jmm ḥs,y.pl | לצדך. אל יכעס לבך על כל אשר נהיה; תן שירים | `אַל תְּבַהֵל בְּרוּחֲךָ לִכְעוֹס` (קהלת ז:ט) | equivalent | אותה עצה. מוטיב משותף. |
| D16 | n jb =k m-{grj.pl}⟨ẖr,t⟩-hrw r jy⟨.t⟩ hrw pꜣfj n mnj jm =f | ללבך יום יום, עד בוא היום ההוא, שעוגנים בו. | `אָכוֹל וְשָׁתוֹ כִּי מָחָר נָמוּת` (ישעיהו כב:יג) | equivalent | השתייה מפני המוות הקרב: שם הדברים בפי החוגגים שהנביא מוכיח, וכאן זו עצה לישר־הלב. מוטיב משותף. |

### Parallels index (HR2)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| S8 | wꜣḏ.wj jr(r) tp-tꜣ =f ḥr n z nb r šmi̯.t nṯr.pl ḫpr.pl r-ḥꜣ,t ḥtp m ḥw,t[.pl]-kꜣ? =sn smḫ rn.pl =sn [mt.pl]? | מה רענן העושה את חיי־הארץ שלו! פני כל איש אל ההליכה. הָאֵלִים אשר נהיו בתחילה נחים בבתי־הכָּא? שלהם; נשכחו שמותיהם. ["מתים"]?, | `כִּי נִשְׁכַּח זִכְרָם` (קהלת ט:ה) | equivalent | גם שם נשכחים המתים; כאן נשכחו אפילו שמות האלים הקדמונים. מוטיב משותף. |
| S14 | sq(r).t(w) ⟨n⟩ =⟨k⟩ tʾ-ḥḏ dm.tw rn =k r-tr.wj ḏdi̯.ṯ m rʾ n [r](m)t.pl | יוגש לך לחם לבן, ייהגה שמך בשתי־העתות, מתמיד אתה בפי בני האדם. | — | equivalent | `יְהִי שְׁמוֹ לְעוֹלָם` (תהילים עב:יז) – השם הנישא בפי הבריות. מוטיב משותף. |
| F6 | jy wḫꜣ =tw rn⟨.pl⟩ =s(n) m nḏnḏ n(n) db,t n | לבוא. מבקשים את שמותיהם בשאלה, ואין לבנה | — | equivalent | `קָרְאוּ בִשְׁמוֹתָם עֲלֵי אֲדָמוֹת` (תהילים מט:יב) – שם קראו להם אדמות על שמם, וכאן שואלים לשמם, ולא נשארה לבנה. מוטיב משותף. |
| F8 | (j)ḫ,t =⟨w⟩ ḫꜣꜥ n ktḫ st ḥnw | רכושם עזוב לאחרים; מיהרו הם, | — | equivalent | `וְעָזְבוּ לַאֲחֵרִים חֵילָם` (תהילים מט:יא) – כמעט אותו משפט: הרכוש נעזב לאחרים. מוטיב משותף. |
| I7 | [r] [ḥ]r,t? mj nr.w.pl šps,j(.w) ḏi̯ =k ḫrw =k mj | [אל] המרום? כנשרים נהדרים, תיתן את קולך כמו | `יַעֲלוּ אֵבֶר כַּנְּשָׁרִים` (ישעיהו מ:לא) | equivalent | העלייה ככנפי נשרים; שם של אנשים חיים, וכאן של המת. מוטיב משותף. |
