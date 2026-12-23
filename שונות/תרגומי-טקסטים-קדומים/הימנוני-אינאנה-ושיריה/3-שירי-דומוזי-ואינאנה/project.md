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
