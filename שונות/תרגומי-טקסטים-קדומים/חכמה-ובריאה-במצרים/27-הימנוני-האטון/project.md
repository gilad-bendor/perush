# Project 27: The hymns to the Aten (`הימנוני האטון`)

## Scope (Round 12 run 4, 2026-12-23)
The hymns and prayers on the walls of the tombs at Tell el-Amarna, c. 1350–1335 BCE: 133 columns.
- **AT1**: the Great Hymn, in the tomb of Ay (`G`, 13 columns); the Short Hymn, from the tomb of Apy (`S`, 10).
- **AT2**: the shorter hymns and prayers: Ahmes `H`; Parennefer `P`; Meryra `M`, `N`, `O`; Ay `A` (east wall), `D` (doorjamb), `E` (ceiling); Ramose `R`; Apy `Y`.
Left out by the rule (`../renderings.md` §17.1): Huya, Meryra's second prayer and a damaged piece from the tomb published by Bouriant. The hymns of Tutu, May and Suty are not in the TLA's corpus of 2018.

## Base text
AED-TEI (TLA 2018, CC BY-SA 4.0): `../../sources/AED-TEI/Amarna-hymns/`; the Great Hymn is AED `OMHRPP2KC5B5NNXEUP34OYYX44`.
**Checked against** N. de G. Davies, *The Rock Tombs of El Amarna* VI, 1908 (public domain; pp. 18–19, 29–31, pls. xxvii, xli). His account of the wall: Bouriant uncovered the text in 1883 and revised his copy in 1884, the only complete one; a few years later "a full third of the inscription was destroyed";
Davies fills the lost parts from Bouriant, whose copy he does not wholly trust. The columns broken today therefore rest on one copy of the 1880s. The Short Hymn has five more copies on disk (Meryra, and four in Mahu's tomb): `egypt_tools.py data AT1 --wit`.

Labels, names, key terms, fixed strings, gates: `../renderings.md` §17.

## AT1

The Great Hymn (`G1`–`G13`) and the Short Hymn (`S1`–`S10`), 23 columns, drafted 2026-12-23 (one translator, three readings of their own), then reviewed independently ("Review: AT1, AT2"). The German was opened three times: after G1–G6, G7–G13 and S1–S10 were each on disk; Davies 1908 (pp. 18–19, 29–31) after the whole draft.

### Decisions
1. **`האל היחיד, אין אחר חוץ ממנו`**, not §17's draft `האל האחד`: G8 has wꜥ.tj (tla44230), the corpus's `יחיד` (UN5 245.7), as Amun's wꜥ.w (BR1 8,25, CB1 9,8). The suffix is *=f* "him", against the TLA's German "außer dir".
2. ḥr-ḫw `חוץ מ־`, wpw-ḥr `פרט ל־` (G12): two prepositions, two words; the corpus's `מלבד` for wpw-ḥr (MR E48, NU10 149.59) is reserved here (§17.5).
3. stw.t `קרני־אור`, with the suffix always vocalized `קרני־אוֹרְךָ` ("your length"); the article `הָאָטוֹן` only where the Egyptian has pꜣ.
4. The words for shining kept apart: wbn `זרח`, ḫꜥi̯ `הופיע`, psḏ `זהר`, sḥḏ `האיר`, tḥn `נצץ`, twk `הבריק`, wbḫ `הבהיק`; ꜥn `נאה`, nfr(.w) `יפה`, `יופי`.
5. ḥtp `נח` of the setting god (G3, G4); of the flocks, ḥtp ḥr "content with" `מרוצה` (G5; so CB1 10,1).
6. G3 m ḥr.w `בַּפָּנִים`, literal; G7 m ḥr `מן הפנים`.
7. G6 `jri̯ mw m rmṯ` "who makes the water into people" (with the TLA; first drafted, like Davies, "makes seed in men"): the other reading in the note.
8. G7 ṯꜣ `אפרוח` (the corpus's `גור` is of other animals); jnr `אבן` of the shell, literal, for the image.
9. G8 `s⟨n⟩ n Km,t` as the base reads, `לכֵּמֶת הן`; the usual reading "the land of Egypt" (Davies too) in the note.
10. G9 wrd jm=sn `המתעייף בהם`; the TLA has "abgemüht".
11. G10 `m dmj=sn` "as befits them" (the base's lemma 179320); "in their settlements" (Davies) in the note.
12. G2 "he says": the TLA supplies the king; Davies saw Ay's name and titles run on from the end of column 1. The line stays `אומר הוא`.
13. mnꜥ.t `מינקת` / mnꜥ `היניק` (HC, TB `אומנת`), to keep G6 and G10 together.

### Fixed strings
- The royal protocol as §17.4; `אָטוֹן החי, הגדול, אשר בחג־הסֶד, אדון כל אשר אָטוֹן מקיף, אדון־השמים, אדון־הארץ, אדון בית־אָטוֹן באַחֶת־אָטוֹן` (G1 = AT2 D1).
- `עשית את השמים רחוקים, לזרוח בהם, לחזות בכל אשר אתה עושה, כשאתה לבדך` (G11 = S9); `חיים הם, בזורחך להם` (G6 = S3–S4); `תזרח – והם חיים` (G10 = CB1 11,8), `זרחת – והם חיים; תנוח – והם מתים` (G12); `בהלל לכָּא שלך` (G5, S5); `כל הצאן מקפץ` (G5, S10); `בלי הפסק`.

### Proposals
- jnḥ `עטף`, wꜥf `כופף`, rʾ-ꜥ `קצה`, šm.t `הילוך`, sḫr "state" `מצב`, ꜥm "notice" `הרגיש`, ḥꜣw `מעטה`, rrw.t `מאורה`, ḏdf.t `זוחלים`, sgr `דממה`; ṯbhn `קיפץ`, tfi̯ `קפץ`; sš `קן`; šn.w `אילנות`, sm.w `עשב`, šꜣ `צמח`, ḥrr.t `פרח`.
- mꜣy `זרע`, dmḏ.yt `מועד`, tpr `שאף`; stni̯ `שונה`, jnm `עור`; tḫb `הרווה`, hnw `גלים`, tr `עונה`, pr.t `חורף`, hh `להט`; ḥḥ.w `אלפי אלפי`; wnm.j `ימין`; wni̯ `חיפזון`; snṯi̯ `ייסד`; srd `הצמיח`; tj.t `דמות`; ḥw `צידה`; ḏbꜣ `חסם`; jtn "ground" `קרקע`.

### Key findings
- The night is "in the manner of death" (G3), and beside the lions, the bites, the darkness and the hush stands one clause: `אשר עשה אותם נח באופקו` (G4).
- He is far and in every face, seen by all and his way known to none (G3), and "none knows you but your son" (G12).
- The unborn are his work: a nurse in the womb, a voice inside the stone of the egg, a term set for breaking it (G6–G7).
- Tongue, character, skin: the differences between peoples are his doing, set between each man's food and his length of days (G8–G9). Rain is a second Nile, hung in the sky for foreigners (G9–G10).
- G10 `wbn=k ꜥnḫ=sn` recurs in the Ramesside hymn to Amun-Re (CB1 11,8).
- **Psalm 104, verse by verse.** Closest: 104:20–23 (night, lions, sunrise, man to his work: the same order, G3–G5). Also 104:1–2 (G2), 12, 14, 17 (G5), 24 (G7), 25–26 (G6), 27–28 (G8), 13 (G9), 19 (G10), 29–30 (G7, G12). **Only in the hymn:** the thieves, the biting snakes, washing and dressing, the embryo and the nurse, the chick, the peoples, tongues and skins, the two floods, the son who alone knows, the king. **Only in the psalm:** the waters driven back (6–9), bread, wine and oil (15), the cedars, goats and badgers (16–18), the moon, the lions asking food of God, wisdom (24), Leviathan, the trembling earth (32), the sinners (35). In the psalm God makes the darkness; in the hymn it comes when the god sets. Beside G12 "you are lifetime itself, one lives by you" stands Deut 30:20, not the psalm.
- G8 says of the Aten that he is "the only god, there is no other but him", in praise of a maker who was alone when he made. It denies no god by name, and the hymn addresses him as Re (G3).

### Open points
- Gate notes: S9 the "better X than Y" formula fires on the verb ꜣḫ (tla200), as in CB2 v1,12: passed by the entry's mark; exempt it when tla600475 is absent. S1 `מֵאֵת` "from" had to be vocalized because of the Maat trap.
- G12 the first sentence ("no eye exists …") rests on Bouriant's copy and is hardly understood; G13 a gap after "you make grow".

## AT2

The other Amarna hymns and prayers, 110 columns, drafted 2026-12-23 (one translator, three readings of their own), then reviewed independently ("Review: AT1, AT2"). The German was opened four times: after H–P, M–O, A1–A30 and D–Y were each on disk; Davies 1908 on the hymn of Ay (his pp. 28–29) had been read before A was drafted, with his pages on the Great Hymn.

### Decisions
1. šrj `ילד` (the god's "young one") beside zꜣ `בן`; ms.y `יליד` (A10).
2. swḏ `הוריש` (A3; SI, CB2), of a father's years to his son; `מוסר אתה` would read as "instruction".
3. hrr.t jb / kꜣ `הנעים ל־` (H5, M5), hrw of the god at rest `שלו` (AT1 S7–S8, D1): one lemma, by sense.
4. kꜣ `מזון` / ḏfꜣ `מחיה` (N2, S7, R6): the corpus has `מזון` for both; here they stand side by side.
5. jꜥi̯ jb `רחץ את הלב`, literal (M4, A8), with a note: the idiom for contentment.
6. H12–H16 the two birds transcribed (`עוף־הַנַּחְנֶת`, `עוף־הַסְּנֶפְרוּ`): the TLA says only "a bird"; the line shows a white one and a black one.
7. A16 `jri̯ šꜣ,y nfr n ḥz.y=f` a participle, "who makes a good fate for his favourite", because of *=f*; the TLA has an imperative and "the one *you* praise". `n ꜥnḫ zp-2` `מוסר־החיים, החיים` (§16.7.1's ruling).
8. A10 `wsr m kꜣ=f` taken of the land; the TLA takes it of the king.
9. wr-mꜣ.w `גדול־החוזים`, wbꜣ `מוזג`, ḥꜣb-sd pl. `חגי־סֶד`; -W- (a written word the edition does not read) `…?`.
10. Changed after the German: H10 "as your heart wishes", P1 "and for the king's ka", P2 "on whose day of thriving men are strong", A21 the jubilees are the queen's too, A29, R5–R6 "useful to him who bore | him".

### Fixed strings
- The protocol of §17.4 in every copy; `נושא־המניפה לימין המלך`, `הממונה על כל סוסי הוד מלכותו`, `סופר־המלך האמיתי, אהובו`, `אבי־האל`, `משובח האל הטוב`, `נושא־חותם מלך־הצפון`, `אהוב־אדונו`, `גדול־החוזים של הָאָטוֹן בבית־אָטוֹן באַחֶת־אָטוֹן`, `ממונה־הבית`; `תן שאשבע מראות אותך בלי הפסק` (A9, D4); `אשר יצא מקרני־אוֹרְךָ` (A3, EO); `כשם שהוא ילד אותך` (A10, A26); `ברוך הבא`; `מֵאֵת היחיד`.

### Proposals
- sn tꜣ `נשיקת הארץ`; sn.w `חלות`, zp.yt `שארית`; ssꜣ `שבע`, qnj `חיבק`, ḫrp `הנהיג` / `הגיש`; sꜥꜣ `הגדיל`, sḫnti̯ `קידם`, šb `התערב`; smr `רֵעַ`, šms.w `מלווה`; jmꜣḫ `הכבוד (של המת)`; zmꜣ-tꜣ `חבירה־לארץ`; ḥꜣ n=j `הלוואי לי`; rn nfr `שם טוב`; ḏꜣ.t `חופן`, rḫt `רשימה`, jp.t `מניין`, ḏrḏ `עלה`, šnf.t `קשקשת`, šꜥy `חול`; nmꜥ `ישן`; ẖkr.t-nzw `עדי־המלך`; mḥ-jb `איש־אמון`; jnp `נסיך צעיר`.

### Key findings
- EW, on a ceiling: "he is in our faces, and we do not know his body": the Great Hymn's "far, and in the faces" (G3) said as a riddle.
- Two words for eternity, one for each end of the day: "you rise, to give him *nḥḥ*; you set, you give him *ḏ.t*" (A4).
- Never, in four pictures (H12–H15): until the white bird is black, the black bird white, the mountains get up and walk, and the flood sails upstream.
- The officials' life is the king: he "built", "made" and "brought me into being" (N3), he is my breath, my north wind, my million Niles (A14). They ask for old age, a burial, leftovers from the god's table (A26–A27), and that their names be said (A30).
- What each asks: Ahmes, to serve until the king grants a burial; Parennefer, old age in the king's favour; Meryra, that his eye need never look for the king, and a tomb; Ay, bread, a tomb, the king's voice; Tiy, a lasting ka; Ramose, a burial; Apy, a good name and offering loaves.
- A18–A19 the sea measured by the handful and the mountains weighed in the balance, in the order of `מִי מָדַד בְּשָׁעֳלוֹ מַיִם … וְשָׁקַל … וּגְבָעוֹת בְּמֹאזְנָיִם` (Isa 40:12): there only God can do it, here it is a figure for numberless jubilees. A shared motif, and the closest contact in this text.
- Other shared motifs: the king in the god's likeness, each morning (A4 / Gen 1:27, everyone, once); enemies under the king's sandals (M6 / Ps 110:1); the king's light is life (N4 / Prov 16:15).

### Open points
- `verify`: no gate had to be passed in AT2.
- Unread or broken: D3–D5, EM, EO, R4–R10, Y3–Y4; EW the verb before "his son" (the TLA guesses "revealed"); A29.
- The spelling `רַעְמֶס` (Ramose) stands beside `רַעְמְסֵס` (LR3).

## Review: AT1, AT2

An independent reviewer (2026-12-23), who did not draft the texts. **Pass 0 was blind for all 23 columns of AT1 and all 110 of AT2**: read from the `--source.txt` files alone, before the Hebrew, this file, the German and Davies 1908 were opened. `>` lines changed, each counted once, in the first pass that touched it: **AT1 9 of 23** (fidelity 5, consistency 1, Hebrew 3); **AT2 28 of 110** (fidelity 15, consistency 2, Hebrew 11). Psalm 104 was printed whole and every bullet read against it.

Notable changes:
- G8: `יוצר אתה את הארץ כלבך` → `יצרת את הארץ על פי לִבְּךָ`: `כלבך` reads "your dog"; and "when you were alone" belongs to the making.
- G5: `נח על עשבו` → `מרוצה מעשבו` (ḥtp ḥr "content with").
- G10: `בראוי להם` → `במה שראוי להם`. G9: `העייף בהם` → `המתעייף בהם`.
- G12: `[עצמך] בגופך [כ]אחד, אשר עשית` → `בגופך [עצמך], [כ]יחיד אשר עשית`: the order and the predicate.
- S2: `עורך` ("editor") → `עוֹרְךָ`. S3: `אהבתך` → `באהבתך`. S6: `וחיים בו` → `וחיים` (added word); `בית־אל` (Bethel) → `בתי־האל`.
- S8, A4: `מוליד` → `יולד` (msi̯, as A10, A26, D5).
- M6: `שהוא תחתיך` → `שהייתה תחתיך`: the suffix is the land, not the king; the note's "ladder" is gone.
- H10: `שנות נחת` → `בשנות נחת`; `כאשר אוהב לבך` ("when") → `כפי שאוהב לבך`.
- P3: `בליווי המלך` ("escorted by the king") → `בין מלווי המלך`. P7, A21: `מְרַצֶּה`, `הַמְרַצָּה` ("lecturer"). R2: `אני שר` ("I sing") → `שַׂר אני`. D6: `עֲדִי־המלך` ("witnesses").
- A12–A13: three presents → pasts (`נתן`, `הכפיל`, `עשה`), beside `לימד אותי`, with the TLA.
- A15–A16: `ויגיע | אל הזקנה` → `בהגיעו | אל הזקנה`.
- A19–A20: `כמניין ההרים … בחגי־הסֶד` → `רשימת מניין ההרים … הם חגי־הסֶד`: a lost word, a new sentence, *m* of identity.
- A28: `כהיותי` → `כי הייתי`. A30: `הוגים בו את שמי` → `ייהגה שמי בעבורה`: *r=s* is the truth, not the mouth. A17: `מקום המשובחים` → `המקום המשובח`.
- Brackets: P8 `[ב]חסד`, P13 `[ל]כָּא`, D5 `בהופעתך`, EM `[חיים] הם`.
- Parallels: at G8, Isa 45:7 replaced by 45:5, the verse that says "no other"; at G12, Deut 30:20 added. "The closest contact" (G4) now speaks of the order of things only. Notes on what the king alone sees, on creation "harnessed" for him, on the one who makes the many, on rays with hands (A2) and on taxes (A5) cut back to the line.

Open points:
- **ḏi̯ ꜥnḫ after the god's name** (S1 first, H3, M3, A1, D1): the base parses an active participle, a passive only after the king. **Settled by the coordinator after the review:** `הנותן חיים` for the god, `נתון חיים` for the king; also S6 `וחיים (הכול)` (*ꜥnḫ=tw*, impersonal) and P5, P13 `טהור־הזרועות` (BD, HR1).
- G8 `לכֵּמֶת הן` rests on the base's emendation `s⟨n⟩ n Km,t`; the usual reading is in the note. G12's first sentence remains hardly understood.
- A16 `מוסר־החיים, החיים` (zp-2) and the participle `העושה`; A10 who is strong; R3 `עם הכָּא של כל יום` may be "food of every day"; A29.
- `גדול־החוזים` (wr-mꜣ.w) can be heard as "contracts"; kept because of mꜣꜣ `חזה`.
- `renderings.md` §17: 17.4 the ḏi̯ ꜥnḫ row (above); 17.6.4 ḥtp `נח` "never `שקע`" needs "`מרוצה` when it means content (G5, CB1 10,1)", and jmꜣḫ is now `הכבוד (של המת)`.

## Parallels index
