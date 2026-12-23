# Project: the songs of Dumuzid and Inana

- **Scope:** 22 songs, 1,123 entries (ETCSL 4.08.*; the letters are Sefati's / ETCSL's): DIA 57, DIB 33, DIC 52, DID 23, DIE 11, DIF 42, DIG 17,
  DIH 48, DII 46, DIJ 38, DIO 34, DIP 132, DIR 62, DIT 48, DIW 40, DIY 54, DIZ 28, DIB1 59, DIC1 106, DID1 70, ENK 87, BAL 36. Five songs and one
  segment left out by a measured rule: `../corpus.md`.
- **Files:** one `annotated-<KEY>.rtl.md` and one `translation--intro-<KEY>.rtl.md` per song; the clean translation joins them.
- **Labels:** ETCSL's numbers; segments `A1`, `B1` … (DIH, DIP, DIZ, DIC1); DIR's three versions `1`, `B.1`, `C.1`. DIW starts at 5 and DIY at 6 (the
  first lines are lost).
- **Base, tools, gates, Emesal:** `../corpus.md`, `../renderings.md`.
- **Sources:** `../../sources/ETCSL/4.08.*`. © edition, record only: Sefati 1998, *Love Songs in Sumerian Literature*; Alster's and Jacobsen's
  translations.

## Part 1 (DIA, DIB, DIC, DID, DIE, DIG, DIH, DII, ENK)

**Progress.** All nine songs drafted, with headers, section headings and intros (2026-12-22/23): DIA 57, DIB 33, DIC 52, DID 23, DIE 11, DIG 17,
DIH 48, DII 46, ENK 87 = 374 entries. ETCSL's English read after our own reading. Self-review: `lexmap` over the nine keys, a reading of all `>`
lines (fidelity, consistency, Hebrew), the quote checker (0 problems). `verify`: 0 problems except two false positives of the tool (below).

**Gate bugs (the plain word was written):**
- DIB 8 *bappir* "beer-bread" = `לחם־השכר` (as Grain and Sheep 117, Summer and Winter 212): the myths' `שכר` gate (`(שכור|שיכור|שכר|…)`) lacks the
  licence `bappir`.
- DIH B14 `אַמָא־אוּשׁוּמְגַּל־אַנָּה, חתן סוּאֵן;`: "looks fully vocalized" fires on a short line made of two names at their first occurrence.
- Not written around, but noted: *šen* = `דּוּד` elsewhere in the folder; the `דוד` gate forbids it, and in a love song the word would be misread, so
  DIC 4 has `קלחת`.

**Open decisions**
1. DIA 13–17, *ri*: retting (`*ישרה*`, with ETCSL) or combing. DIA 53–56: one bridegroom, farmer and shepherd at once (as ETCSL), or two choices.
2. DIB 13–14, *til₃*: "you who dwell (outside the city)" (ours) or "as long as you live" (ETCSL). DIB 26: *mu?* `שֵׁם?`, where ETCSL has "oath".
3. DIC 21, "your Inana": the addressee is a human girl (ours; ETCSL "your goddess" hides it). DIC 44, *ba-ba* = Bau (ours; ETCSL leaves it open).
4. DID: speakers. 1–6 a friend, 7–18 Inana in the first person, 19–22 the man; ETCSL gives 7–18 to the friend ("you", "her"). DID 22 is obscure.
5. DIH A15–A18: *-di-* "with me" / "with her" follows the glosses. *me-a-am* (DIH A9, DII 44) `*ידידי*`: only its slot proves a vocative.
6. DII 32–42, *a-ba-a*: "for whom" (with the answer of 37) or "who". DII 8, *ga-am₃-me-en-de₃-en* from *e* "say" (ETCSL's lemma: *me* "be").
7. ENK: *tuku* of a wife = `קנה` (Enlil and Sud; the canon), against `נישא` in Enki and Ninhursaga: for the lead. ENK 81–83, *na-* + ḫamṭu affirmative.
8. ENK 47–60B: the names of the beers and milks are mostly guesses (`*…*`, transliterations *ḫa-ḫa-la*, *nunuz-te*).

**Proposals for the corpus renderings**
- *Flax cycle (DIA):* *gu sar-ra* `פשתת הערוגה`; *a-ma-i-ra-ta* `אחרי שתביא לי`; *ga-mu-ra-de₆* `אביא (אותה) לך` (= ENK 84–87); *ri* `*ישרה*` / `*שרויה*`,
  *NU-NU* `יטווה` / `טוויה`, *tab* `ישזור` / `שזורה`, *ze₂-ze₂* (= *dun*) `ימתח לשתי` / `מתוחה לשתי`, *tuku₅* `יארוג` / `ארוגה`, *dan₃* `ינקה` / `מנוקה`;
  *gu* `פשתה` / *gada* `פשתן`; *gu-bi ma-a-ra a-ba-a …* `הפשתה ההיא – לי – מי …?`; *ḫe₂-da-an-nu₂* `ישכב עמך!`; *mi₂ (zid) na-mu-e* `בטיפוח (נאמן)
  אכן אומר` (= Angim 109).
- *Address:* *šeš i-bi₂ sag₉-sag₉-ĝu₁₀* `אח, נאה־העין שלי`; *ĝen nin₉ ki aĝ₂-ĝu₁₀* `לכי, אחותי האהובה`; *ka lal₃ ama-na-ĝu₁₀* `פי־הדבש של אִמָּהּ – שלי`;
  *sag₉-ga ama-na-ĝu₁₀* `הַנָּאֶה של אמו – שלי` (vocalize: unvocalized `הנאה` is "pleasure"); *lal₃ ama ugu-na-ĝu₁₀* `דבש אִמָּהּ יולדתה – שלי`; *ze₂-ba
  kal-la-ĝu₁₀* `הטוב היקר שלי`; *mu-lu ša₃-ab-ĝa₂(-kam)* `איש לבי (הוא)`; *lu₂-lal₃* `איש־הדבש`; *ḫi-li-zu ze₂-ba-am₃* `חִנְּךָ טוב הוא!`; *nin₉ mul-mul*
  `אחות מנצנצת`; *gu₅-li {d}DN* `רֵעַ DN`; *lu-bi*, *la-bi* `לוּבִּי`, `לַבִּי`; *me-a-am* `*ידידי*`.
- *Oath:* *na-aĝ₂-erim₂ ma-kud-de₃-en* `שבועה תכרות לי!`; *du₅-mu-ra-an-mar-mar* `שבועה אשים לך`. Never "curse".
- *Verbs:* *ḫi-li … te* `בחן קרב`; *ul … te* `בצהלה קרב`; *gaba … ri / de₅* `פגש` (gloss *maḫāru*); *šu ba-(am₃-)mu-u₈* `שחרר(י) אותי`; *ud … zal* with
  *-da-* `בילה יום עם` (gloss *šutebrûm*); *e-ne … dug₄* `שיחק`, *e-ne su₃-ud* `שעשוע ארוך`; *laḫ₅* (plural) `הביאם`; *du₁₄ … mu₂* `הצמיח ריב`; *ur₁₁-ru*
  `חרש`; *X-da nu-me-a* `אילולא X`; *in-ga-dim₂* `אף הוא עוצב`; *lul-la-še₃ … gub* `בשקר העמיד`.
- *Toilette and dress:* *šen-dilim₂* `קלחת`; *bur* `צלוחית`; *šeš₄* `סך`; *na-ma* `בורית`; *šem-bi-zid … mar* `פּוּךְ … שמתי ושמתי` (= Šulgi X 19); *gu₂-bar*
  `שׂער־העורף`; *suḫ* of the hair `נזר` (gloss *mušṭātu* "combs"; Jer 7:29), *suḫ … du₈* `התיר נזר`; *dim₃* `פסלון` (*alan* `פסל`); *niĝ₂-lam₂*
  `בגד־הנִיגְלָם`; *teš₂* `גאווה`; *unu₂* (jewellery) `*עדיים*`; *sun₄ za-gin₃* `זקן של ספיר` (vocalize `זְקָנוֹ`).
- *Dairy and food:* *i₃* = *u₅* `שמן` everywhere (one word, two dialects); *i₃-nun* alone `חמאה`; *gara₂* `שמנת`; *ga* `חלב`, *ga-ar₃* `גבינה`,
  *ga-ki-si-im-ma* `*החמוץ*`, *ga i₃-ti-ir-da* `המחובץ?`; *kaš* `שֵׁכָר` (vocalize `שֵׁכָרוֹ`), *sig₅* `מעולה`, *sa₂ gi₄-a* `מהול` (gloss *ḫīqu*), *kašbir*
  `דליל`; *gu₂* (pulse) `קטניות`; *bappir* `לחם־השכר`; *ḫi-is* `חסה`, *a … dug₄* `השקה מים`.
- *Fixed strings:* DIC `אל הבית אביאם עמך!`, `שמנים ושמנתם – הבה – יביאם!`; DIE `חסה הוא, אשר הושקתה מים.`; DII `כדבר נדברה!`, `כעצה נימלכה!`,
  `X – כ־Y – אף הוא עוצב;`, `איש אבני־השׁוּבָּה – אבני־שׁוּבָּה אכן חורש;`, `למי הוא חורש?`; ENK `את X – ייתן לי; / לאיכר – את Y – אתן לו תמורתו.` (*de₂*:
  `יצוק` / `אצוק`), `עליי – האיכר – במה הוא עולה?`, `את, מדוע אינך מסכימה?`, `הרועה בַּל יקנה אותי!`.
- *mussa* `חתן`; *niĝ₂ 5 / 10* `חמישה / עשרה דברים`; *ḫe₂-me-en* `תהיה!`; *mu-tin* `יין` (DIC 29) / `גבר` (DIC 44); *{d}ba-u₂* `בָּאוּ`, *ba-ba* `בַּבָּא`; Ninegala
  `נִין־אֵגַלָּה`.

**Key findings**
- *The ancient mind.* The flax song walks the craft from the plot to the bed, and its last question is the first that is not about work (DIA 43). A lover
  signs his fidelity with his body: the "oath of women" (DIB 21–26). A singer explains his own poem: the quarrel was desire (DII 23–24). The songs slide
  between goddess and girl: she puts on "being-Inana" (DIC 7) and is told "your Inana gave you pride" (DIC 21). The man teaches the woman "the lie of
  women" (DIH A14), and after the gap the lover stands openly at her mother's gate.
- *Ancient readers.* DIH's glosses decide the gender of the addressee (*-ki*, A13), "with her" (*ittiša*, A18, hence DID 18), and what is loosened (combs, A21).
- *ENK has no verdict.* Inana never changes her mind in the preserved lines; the farmer refuses to compete (75), opens his fields and becomes a wedding
  guest. Against Gen 4: the shepherd is the aggressor, and the one not chosen brings his gift without anger [divergence].
- *The Bible, all shared motifs.* DIB 22 ↔ Song 2:6 (left hand and head); DIB 21 ↔ Gen 24:2, 9 (an oath with the hand at the place of generation); DIC 42–43
  ↔ Ezek 16:7 (breasts, then hair, the same two signs in the same order); DIB 31–32 ↔ Song 5:14–15 (the man as a statue of pale stone and lapis);
  DIE 4 ↔ Song 2:3; DIC 3–9 ↔ Ruth 3:3, Ezek 23:40; DIH B3 ↔ Song 2:9; DID 19 ↔ Song 3:4 [divergence].
- *ETCSL's English corrected:* "your goddess" (DIC 21), "with" the *šuba* stones (DII 25: they are what is ploughed), "pour wine into his mouth" (DIC 29:
  "from the mouth"), "with me" (DIC 33: *-e-da-* "with you"), future for ḫamṭu (DIB 15, DIC 19–20).

## Part 2 (DIT, DIW, DIY, DIZ, BAL, DIO, DIF, DIJ)

**Progress.** All eight songs drafted, with headers, headings and intros (2026-12-23): DIT 48, DIW 40, DIY 54, DIZ 28, BAL 36, DIO 34, DIF 42, DIJ 38 =
320 entries. ETCSL's English read after our own reading. ENK (part 1) was revised as asked: the guessed milk and beer names are starred in the line, and 12
has a footnote on `קנה`.

**Gate bug (the plain word was written):**
- DIJ 16 `אל פונדק ההיכל – (את דרכה) יישרה.` for *si ba-ni-in-sa₂*: the `ישר` gate knows `si-sa₂`, `si sa₂`, `sa₂-sa₂` …, not the split verb. The myths'
  tool licenses it by `\bsi ⸢?ba⸣?-(ni-)?(in-)?sa₂|sa₂\[to equal`, but only for its own keys. (*si bi₂-sa₂*, DIC 10, passes only because its Hebrew is `יישרתי`.)

**Open decisions** (numbered on from Part 1)
9. DIW: the speaker is taken as the shepherd (main dialect, *udu*, *ḫa-ma-*), so that "my long hair" is the beloved's; a woman's voice is not excluded.
10. DIY 9–18: the speaker is not named (ETCSL supplies Utu). DIY 34 ff.: *suḫur* = `צמרת` (tree-top and hair-crest, one word in Sumerian).
11. DIT 11–24: `תכשיט־הערווה` and the "well of honey" (21) stand as written; six of the ornaments are guesses (starred). DIT 37–39 *BU*: `*ימתחו*`.
12. DIO 11: a blessing to a man as "womb" and "mother" – or a line to a woman. DIO 33: *šag₄ kuš₂* "take counsel" (canon), not "soothe".
13. DIF 14–16: indicative ("he grows", "he sprinkled"), where ETCSL has "I will make … grow", "I will sprinkle".
14. DIJ: what the text is about (below). DIJ 15 *nu-u₆-di*: *u₆* taken as superfluous, as in Inana's Descent 180. *nam-en* = `אדנות` (canon), here the
    en-ship of Uruk.

**Proposals for the corpus renderings**
- *DIT:* the frame `את X היא בוחרת – על Y־ה היא שָׂמָה;`; *du₆* (heap) `תל`; *nunuz* `חרוזים`; *mu₆-sub₃* `רועה־העדר`; *na-gada* `נוקד`; *araḫ₄* `מחסן` (*ĝa₂-nun* `אסם`);
  *i-lu-lam-ma* `האִילוּלַמָּה`; *de₃-ma-ab-…-ne* `… לי!`, *de₃-ma-ni-ib-ku₄-ku₄-ne* `יכניסו אליי!`; *ĝiš-nu₂ / mu-nu₂ gi-rin-na* `מיטת־הפרחים`; *gi-rin* `פרחים`.
- *DIW:* the refrain `עשבי, X שלי – צאני יאכל לי!`; plants: known in Hebrew, unknown transliterated (`קנה־האֶנְבַּר`, `קנה־האוּבְּזַל`, `קנה־הגִּיזִי`, `עשב־הַתֵּמֶה`,
  `עשב־הלִילַנְגִּי`), guesses starred (`*השמיר*`, `*השַׁכְרוֹנִית*`, `*קישוא־הטִיכִּיל*`, `*השוּשׁ*`, `*החרוב*`); *numun₂* `חלפה`, *sas* `עשב־הטרשים`, *išin* `גבעולים`;
  *šudu₃ … ša₄* `ברכה בירך`.
- *DIY:* *suḫur-e du₇-ĝu₁₀* `ראוי־הצמרת שלי!`; *mussa-me* `חתננו`; *bad₃-si* `מעקה`; *gakkul₃* `גיגית־התסיסה`; *me-dim₂* `מבנה`; *zabar-šu* `מראת־יד`; *gi-ru* `*גִּירוּ*`;
  *ud me-zal*, *ĝi₆ me-sa₂* `היום יחלוף`, `הלילה ישווה לו`; *saĝ-kul* `בריח`; *diĝir-zu* `אֵלְךָ` (always vocalized).
- *DIZ:* *gu₂-da ĝa₂-la₂-e-en-de₃-en* `נתחבק!`; *ĝa₂-nu e-ne di de₃-ḫul₂-…* `בוא, בשעשוע נשמח!`; *šag₄-ge … pad₃* `בלב בחר`; *ma-ra-* `לך`.
- *BAL:* *{dug}šakir₃* `מחבצה`; *gu₃ ḫe₂-em-me* `קול תשמיע!`; *ur₅-re ša-mu-u₈-ḫul₂-le* `כך – הֲרֵי תשמחי!`; *ša-* `הֲרֵי`; *ki … sud* `הזה על הארץ` (= DIH B8).
- *DIO:* *X ḫe₂-me-en* `X תהיה!`; *i₃-ma-al* / *nu-ma-al* `יש` / `אין`; *di-da-ĝu₁₀-ne* `בלכתי` (= DID 1). *DIF:* *meš₃-gin₇ kisal-la* `כעץ־מֵס – בחצר`; *pa … e₃*
  `הופיע`; *a … su₃* `הזה מים`; *balaĝ er₂* `בָּלַג של דמעות`.
- *DIJ:* *er₂-šem₃* `אֵרְשֶׁמָּה`; *šir₃ zig₃ / ĝar* `הרים / הניח שיר`; *ad ša₄-ša₄* `נוהה־קול`; *išib* `אִישִׁיבּ`, *susbu* `אנשי־הסוּסְבּוּ`; the mourning gestures copied from
  Dumuzid's Dream 242–244.

**Key findings**
- *DIJ is not a love song.* Inana is absent. Ĝeštin-ana scratches face and thighs for her brother in the lines of Dumuzid's Dream, hears that he "laid a hand on
  the en-ship", and then divides a song between two choirs whose singers "cannot find its head". We read it as a story of how the lament for Dumuzid
  began (an interpretation, marked as such).
- *DIO is a blessing* on a young man, "son of his god" (a human being); only its opening and subscription belong to the love songs.
- *The lament inside the love song:* DIF 37 "I shall bring you a *balaĝ* of tears" – the verb of the lovers' gifts.
- *The body listed without shame:* DIT gives each limb its stone and passes, in the same frame, from jewels to the body itself; DIY 49–50 equates mouth and vulva.
- *A brother of the canon's royal language:* DIZ B11–13 (chosen in the heart, crown and diadem) makes the bridegroom a king.
- *The Bible, all shared motifs:* DIF 14–16 ↔ Ps 92:13–14 (a tree in the court of the god's house); DIY 34–47 ↔ Song 5:10–16 (hair, gold, ivory, the
  craftsman's work); DIZ B13 ↔ Song 3:11; DIT 11–24 ↔ Ezek 16:11–12; DIY 64–65 ↔ Isa 40:4; BAL 25–26 ↔ Job 29:6; DIJ 14 ↔ Lev 19:28, Deut 14:1, Jer
  16:6 (one custom, forbidden and practised); DIJ 35 ↔ 2 Chr 35:25, Ezek 8:14.
- *ETCSL corrected:* BAL 25 ("extensive": the verb is "sprinkle on the ground"), BAL 32 ("produce": "speak"), DIF 1 ("queen", "foliage"), DIF 14–15 (first
  person), and its lemmas at DIY 33 ("summer"), DIO 32 (*nu-gig*), DII 27.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (DIA)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DIB)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DIC)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DID)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DIE)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DIF)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DIG)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DIH)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DII)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DIJ)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DIO)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DIP)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DIR)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DIT)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DIW)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DIY)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DIZ)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DIB1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DIC1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DID1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (ENK)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (BAL)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
