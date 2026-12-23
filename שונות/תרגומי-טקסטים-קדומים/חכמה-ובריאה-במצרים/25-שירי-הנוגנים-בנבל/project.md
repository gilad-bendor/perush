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
