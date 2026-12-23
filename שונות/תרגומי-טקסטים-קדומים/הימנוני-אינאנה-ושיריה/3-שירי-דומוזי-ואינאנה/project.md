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

## Part 3 (DIC1, DIP, DIR, DIB1, DID1)

**Progress.** All five long songs drafted, with headers, headings and intros (T2, 2026-12-23): DIC1 106, DIP 132 (A–C), DIR 62 (three versions), DIB1 59, DID1 70 =
429 entries; the project is complete (1,123). ETCSL's English read after our own reading. Three passes (every `>` line against its source; consistency, with a
script comparing each line with the Hebrew of its **פירוק**; the Hebrew read through). Quote checker: 0. `verify`: 0 except the gate bug below.

**Gate bug (the plain word was written):**
- DIP B22 `אדמת־הַבּוּר הזאת, בערבה *מושלכת* […]` for *kislaḫ* "uncultivated land" (`בּוּר` in Enki and Ninḫursaĝa 155, the Farmer's Instructions 91, Summer and Winter 144):
  the gate `(^|[\s־"\'(\[–—])ו?[הבלמכש]{0,2}בור($|…)` is licensed only by `bur₃`; it needs `kislaḫ`.

**Open decisions** (numbered on from Part 2)
15. DIC1 C7 *kur₉-ra-ma(!)-ni*: "come in to me" (ours, *-ma-* "to me"), where ETCSL has "take me into the house". DIC1 C12: he lays her down, or she lies down.
16. DIC1 D10–D12 *la-ba-ni-ib-gu₇* read as ḫamṭu, "has not eaten there" (ETCSL: "does not eat"). DIC1 D21 *nam*: perhaps a fifth prohibition (bread); left open.
17. DIP B31 *ur₁₁-ru … -kam*: "he who ploughs … is the man of my heart" (the copula), against ETCSL's imperative "Plough!".
18. DIP B24 *a-šag₄ an-na* `שדה השמים` (as *ma₂ an-na* `ספינת השמים`), or "the high field". DIP C9: "as she rises" (Sumerian has no gender).
19. DIR 7–8 *-ĝen*: Inana already speaks ("I"), as in 9–12; ETCSL translates "you" in 7–8 and "I" from 9.
20. DIR *ga-ga-ĝu₁₀* `*חלב־חלבי*`: a noun in any case (*-ĝu₁₀* rules out the prefix *ga-*); ETCSL "my cream"; a third possibility, "my bringing" (Emesal *ga* = *de₆*).
21. DIB1 44, 52 *i-lu mu-un-du-du*: "she cries *ilu*" (ours) – the same words are "he goes in lament" in Dumuzid's Dream 4. DIB1 55–56 stay obscure.
22. DID1 28–29 *mu-un-na-barag₂-ge*: "she spreads for him" (with ETCSL), or "he (the officiant of line 10) spreads for her".

**Proposals for the corpus renderings**
- *Wedding (DIC1):* the summons `X – איש אשלח!` / `Y – יטפח לי!` (*mi₂ de₃-ĝa₂-ab-be₂*, gloss *likanniam*); *i₃ saĝ*, *ga saĝ* `שמן ראש`, `חלב ראש`; *mušen-du₃* `צייד־הציפורים`; *šu-ku₆*
  `דייג`; *ĝiš-gi* / *mu-gi* `סבך־הקנים`; *suḫur{ku₆}* `דג־סוחור`; *niĝ₂-de₂-a* `מתנות־הכלולות` (= Enlil and Sud); *zag* `כתף` (gloss *būdu*); *šu-še₃ … la₂* `אל ידו תלה` (= Inana's Descent
  15); *e₂ ĝal₂-lu nin-ĝu₁₀ e₂ ĝal₂-lu* `פתחי את הבית, גבירתי, פתחי את הבית!` (= the Descent 76); *i-gi₄-in-zu* `כאילו`; *mu-lu-ug* (= *bulug*) `מחט`; *kišib* `חותם`; *šen* `צח`; *zag gu-la* `הצד הגדול`.
- *na-ma-* + marû `אל … לי!`: `אל תארגי לי!`, `אל תטווי לי!`, `אל … תמתחי לי לשתי!` – the verbs of DIA.
- *Vulva song (DIP):* *ne-en* `הזה / הזאת`; *kislaḫ* `אדמת־הַבּוּר`; *uz* `ברווז`; *a ma-ra* `מושקה מים`; *du₆ du₈-du₈* `תל פתוח ופתוח`; `X אני – מי חורשהּ?`; *silim-e-eš e* `כשלם – משבח` (canon).
- *E-namtila (DIP C):* the refrain `X, אני – לך אעמיד; / באֵ־נַמְתִּילָה שלך – לפנייך שם אעמיד`; *ga sig₇-a-ma-ab* `חלב *הצהב* לי!`; *am-si-ḫar-ra-an* `גמל`; *nam-til₃ ud su₃-ra₂* `חיים לימים ארוכים`; *pa-pa-al* `שריג`.
- *DIR:* the refrain `אל X – חלבי, *חלב־חלבי* – ללכת אדע!`; *kun-sig₃* `רעמה`; *še-zar-maš* `ערימת אלומות`; *mu-un-da-an-di-di-in* `עמו אני הולכת והולכת`; *u₅ / ga gur₃-ru* `טעון־השמן`, `טעון־החלב`; *lu* `הִרְבָּה`;
  *asal₂* `צפצפה`, *in-nu-uš* `עשב־הָאִינּוּשׁ`, *rib-ba* `עשב־הָרִיבּ`; *pa-paḫ* `הַפַּפָּח` (= *papāḫu*); *unud* `רועה־הבקר`.
- *DIB1:* `X אכן היה`; *šag₄ kug-ga na-an-tum₄* `בלב טהור – אכן נשא (זאת)`; *itid* in a list of times `ירח`; *en₃ tar* `דרש`; *niĝ₂-me-ĝar … dab₅* `דממה אחזה`; *lu₃* `נעכר`; *u₅* (animals) `רכב`, *ĝiš₃ du₃* `בָּעַל`
  (vocalized); *a … ri* `מים … הטיל` (= Šulgi B 11); *nin an-na* / *ga-ša-an an-na* `גבירת השמים`; E-tur-kalama as preset.
- *The royal blessing (DID1; IDA shares it):* `X … תני לו!` (*šum₂-mu-na-ab*); *ešgiri₂ šibir* `מטה ומקל־רועים` (= Inana and Enki); `X עמו יהיה! / יצמח! / ירבה!` (*ḫe₂-en-da-*, always "with him"); *ud … su₃-ud* `ימים (שם) יאריך`;
  *saĝ il₂-la … ĝen* `ראש מורם – הלך` (= Bird and Fish 133; **IDA 187–188 has the same line**); *al … dug₄* `ביקשה`; *ze₂-ba-ni-da* `בהיטיבה`; *ki-nu₂ … barag₂* `פרש משכב`; *ud ba-an-nu₂* `היום שכב` (cf. IDA 175); *i-bi₂ /
  igi kar₂-kar₂* `בחן ובחן` (cf. IDA 174); *kišib-la₂ zid-da* `פרק ידו הימנית`; *pu₂-kiri₆* `פרדס`; *mu₂-sar* `ערוגה`; *utu e₃-ta utu šu₂-še₃* `מצאת אוּתוּ עד בוא אוּתוּ` (= Grain and Sheep 187).

**Key findings**
- *DIC1 answers DIA.* What she must not do in his house (D14–D17) is the work of cloth: weaving, spinning, (combing?) goat hair, warping – the crafts the bride of DIA asks about one by one, with the same verbs. No cooking is
  named. The first promise explains it: "not as my slave-girl" (D5). Before that, her mother calms her: he is "as if your father, as if your mother" (B7–B8).
- *DIP: the body as farmland.* The vulva is named plainly, and all the images from B22 on are the farmer's; "who is its plougher?" is a question about the harvest, answered when flax and barley rise "with her" from the king's lap (C10).
  Inana chooses a man of the people "for the godship of the Land" (A22–A23).
- *DIR:* a town girl asks to *know the way* to the shepherd; version B is its mirror, where the shepherd cannot find his own fold.
- *DIB1: what is on the tablet.* A lamb and its mother, a kid and its sister; the brother explains, "her heart did not grasp it"; her answer (55–56) is unintelligible, and the tablet breaks at "he speaks to his sister". No act between them and no
  invitation is preserved: the incest is the literature's inference.
- *DID1: what the rite says and does not say.* An officiant prepares the bed, Inana asks for it and spreads it, Ninšubur leads the king by the right wrist (the scene of the seals) and asks for rule and growth "with him". Not said: a human woman in
  Inana's place, an act beyond the embrace, the New Year, the king's name, or even the name Dumuzid.
- *The Bible, shared motifs:* DIR 20–28 ↔ Song 1:7–8 (to know where the shepherd is; the same verb); DIR 12 ↔ Song 1:3; DIC1 A31, B19 ↔ Song 5:2–4 (the door) [divergence]; DIC1 B13 ↔ Ruth 3:3; DIC1 D14 ↔ Prov 31:13 [divergence]; DIP B26 ↔ Judg 14:18
  (ploughing); DIP C11 ↔ Isa 51:3; DIP C24 ↔ Gen 32:16 (milch camels); DIB1 40 ↔ Gen 31:10; DID1 37–59 ↔ Ps 72:8, 16 and Deut 17:20 (sea to sea, grain, long days: the common royal blessing); DID1 34 ↔ Ps 73:23, Isa 45:1. DIB1 7: *ga-ša-an an-na*
  and Jeremiah's `מלכת השמים` – the same goddess, "lady" and not "queen".
- *ETCSL corrected:* DIC1 C7, D10; DIP B31; DIR 7–8; DIB1 55 (*ba-u₅* is not an imperative); DID1 15 ("make love": *mi₂* is tender care), DID1 50–59 ("under him": "with him").

## Review R1 (DIA DIB DIC DID DIE DIG DIH DII ENK DIT DIW DIY)

**Scope.** 516 lines, in one full reading song by song, each line read against the transliteration before the Hebrew and before ETCSL's English; then `lexmap` over the twelve keys, a script comparison of every
repeated Sumerian line of the project with its Hebrew (no difference left), a script check of brackets, of quotation marks and of ETCSL's quoted English, and the headers,
notes and intros.

**Lines changed: 32 of 516** (4 of them only a quotation mark), and the notes, headers or intros of 9 songs.

| Key | `>` lines | Which |
|---|---|---|
| DIA | 2 | 53 (voice), 54 (wording) |
| DIB | 3 | 4 (wording), 22, 23 (person) |
| DIC | 1 | 12 (grammar) |
| DID | 9 | 5 (consistency), 6 (wording), 8–11 (person), 17 (added word); 7, 12 (quotation marks) |
| DIE | 2 | 1 (vocalization), 10 (quotation mark) |
| DIG | 1 | 16 (added word) |
| DIH | 2 | B11, B12 (vocalization) |
| DII | 1 | 2 (grammar) |
| ENK | 5 | 14, 17A (vocalization), 18 (tense), 24, 25 (grammar) |
| DIT | 2 | 19 (notation), 47 (wording) |
| DIW | 2 | 43 (tense), 44 (brackets) |
| DIY | 2 | 27 (brackets), 55 (quotation mark) |

By kind: person 6; tense / mood / voice 3; brackets 2; words added without `( )` 2; grammar, wording, consistency 9; vocalization of ambiguous words 5; notation 1; quotation marks 4.

**Notable fixes**
- **DID 8–11** `פגש אותי`, `אליי קרב, עמי לבדי שמח`, `הכניסני`, `השכיבני` → `פגש אותך`, `אלייך קרב, עמך לבדך שמח`, `הכניסך`, `השכיבך`. *mu-e-ši-* and *mu-e-da-* in 9 are second person
  (*-e-da-* is `עמך` in DIC 33 and DIH A25), and the **פירוק** had passed over the *-e-*; *-en* (10–11) fits "you" as well as "me". So the friend of 1–6 goes on to 11, and Inana speaks from 12. Header,
  notes and intro follow. "My beloved" (8) in the friend's mouth is what speaks against it: marked as probable, not certain.
- **DIA 53** `לא עדור הוא – וכרי נערם ונערם הוא` → `אינו עודר – וכרי נערם ונערם (לו)`: *nu-ak-am₃* without *-a* is the active participle, the man and not the field.
- **DIB 22** `אל ראשי הטלת` → `אל ראשי מוטלת`: *im-ši-ri* marks no agent. **DIB 23** `שפיך אל פי יקרב` → `שאת פיך אל פי תקרב`: *u₃-mu-e-*, "you", as in 24.
- **DIC 12** `הַנָּאֶה לתקופתו` → `אשר (בו) התקופה לו נאה`: *-na-* "for him" belongs to the verb, as in 48.
- **DID 5** `לב אהוב` → `לב אוהב` (= DIC 20). **DID 17** `עם אחי` → `אחי`: the "with" comes only in 18. **DIG 16** `לנו` → `(לנו)`.
- **DII 2** `העלם! אילולא …` → `העלם – אילולא …`: *šul-e* is the subject of "chase", not a vocative.
- **ENK 18** `עמך הוא אוכל` → `עמך – יאכל`: *marû* in a proposal. **ENK 24–25** `הפשתה מנומרת` → `(איש) הפשתה המנומרת`: a genitive under *-da*, not a clause.
- **DIW 44** `[דּוּמוּזִי – ברכה עמה]` → `[דּוּמוּזִי – ברכה] עמה`: *-da-* is preserved. **DIY 27**: a `[…]` that the line does not have, removed.
- Words that read as others without vowels: `שמנו` ("they grew fat"), `מושבה` ("colony"), `דברה`, `פרח` ("a flower") → `שַׁמְנוֹ`, `מוֹשָׁבָהּ`, `דְּבָרָהּ`, `פָּרַח`.
- Claims the lines do not carry, removed or marked as ours: DID "a night" (the text has only *ud*); DIB 25 "he swears without words"; DIH A14 "the song knows it is funny"; ENK 19 "who marries her becomes king";
  ENK 73 "the winner"; DIY header "among the longest in Sumerian"; DIY 59 "to see herself in him"; DIC intro "rejoice because of Bau" (she is addressed).

**Decisions settled** (numbers as in Parts 1–2)
- 1 (second half): one bridegroom, farmer and shepherd: 53–56 continue "he is the man of my heart" (51), and nothing in them offers a choice.
- 2: *til₃* `השוכן`: the locative *uru₂ bar-ra* (14) governs the verb. 3: *{d}inana-zu* is "your Inana" (the name stands on the tablet), and *ba-ba* fills the slot of *{d}ba-u₂* (46).
- 4: as above: 1–11 the friend, 12–18 Inana, 19–20 the man. 5: *-di-* as the glosses have it (*ittiša*, 3rd person feminine verbs in A15–A16).
- 6: `למי`, by *e-ne-er* in the answer (37); *ga-am₃-me-* < *ga-b-e-* "speak", not "be". 7 (second half): *na-* + ḫamṭu affirmative, by 84–87. 10 (second half): `צמרת` everywhere.

**Open points**
- 1 *ri* (retting or combing): no other flax line with the verb; the star stays. 2 *mu?* (DIB 26): the reading itself is uncertain. 4 DID 22: obscure.
- 5 *me-a-am* `*ידידי*`: two occurrences in the whole folder, both only by their slot. 7 *tuku* of a wife `קנה`: for the lead. 8 the beers and milks: starred.
- 9 DIW: the shepherd as speaker is the better reading (*udu* and *ḫa-ma-*, not *e-ze₂* and *de₃-*), not proved. 10 DIY 9–18: "I shall make the stars small" (12) suits Utu; no name in the lines.
- 11 DIT 37–39 *BU*, and the six ornaments: starred. DIC 26 *na-de₆*: "she" or "I" brought.
- ENK 67–68 *lu* `הִרְבָּה` (ETCSL's lemma "to be abundant", its English "pasturing"): one word with DIR; if DIR's reviewer changes it, these two lines follow.

**Proposals**
- `renderings.md` §5.1: *mu-e-ši-*, *mu-e-da-*, *-u₈-da-* = second person (`אליך`, `עמך`): name the *-e-* in the **פירוק**. *šag₄ ki aĝ₂* = `לב אוהב` (DIC 20, DID 5).
- `inana_tools.py`: traps for `שמנו` (*i₃-ni*) and `מושבה` (*ki-tuš*); a check that quotation marks close within a song (four did not).
- No false alarm of the tool was met.

## Review R2 (DIZ BAL DIO DIF DIJ DIP DIR DIC1 DIB1 DID1)

**Scope.** 607 entries, song by song. The passes made: (1) fidelity: `lines` for a whole song (DIZ: the transliteration in the file itself), our own reading of the chains, then the Hebrew with its bullets, then ETCSL's English;
(2) consistency: `lexmap` over the ten keys, a script comparing every repeated line of the project's 22 songs (no difference left), and a script for near-identical lines in the whole folder (`rel` took more than two minutes
for ten songs and was stopped after DIZ); (3) the `>` lines alone, read in sequence; (4) headers, notes, intros; scripts for quotation marks, brackets and ETCSL's quoted English.

**Lines changed: 42 of 607**, and 4 more in R1's songs (one word, vocalized). Headers, notes or intros of all ten songs except DIO.

| Key | `>` lines | Which |
|---|---|---|
| DIZ | 1 | B12 (person) |
| BAL | 2 | 26 (vocalization), 34 (copula) |
| DIO | 0 | – |
| DIF | 3 | 1, 39 (person), 13 (case) |
| DIJ | 1 | 8 (brackets) |
| DIP | 11 | A1 (quotation mark), A5, A6 (gender), B6, B7 (person), B28 (word order), C1 (copula), C9, C16, C53 (vocalization), C26 (syntax) |
| DIR | 3 | 7, 8 (person), C.8 (quotation mark) |
| DIC1 | 4 | B13, D11 (vocalization), D13 (punctuation), D17 (quotation mark) |
| DIB1 | 8 | 4 (omitted suffix), 17, 19 (vocalization), 44, 45, 52, 53 (brackets), 46 (wording) |
| DID1 | 9 | 8 (copula), 14, 15 (mood, copula), 11 (consistency), 30, 31 (wording), 35, 42 (vocalization), 57 (syntax) |

By kind: person / gender 9; copula, mood 5; brackets 5; omission 1; case, syntax, word order 4; wording, consistency 4; vocalization of ambiguous words 10; quotation marks and punctuation 4.

**Notable fixes**
- **DIZ B12** `בלבי נבחרת – לי – איש הלב אתה` → `בלבי בחרתי בך אני; איש הלב אתה`: *me-e* is "I", the one who chooses, and *-en* is "you", as in B11.
- **DIF 1** `אתפעל` → `אתפעל עמך`: *-e-da-* passed over (R1's error). **DIF 39** `ישמח (בך)` → `ישמח לו`: *-n-ši-* is third person. **DIF 13** `הָאֵכּוּר – מים אזה (בו)` → `בָּאֵכּוּר – מים אזה` (*-a*).
- **DIP B6, B7** `[…] אותה`, `[אומר] אותה` → `[…]`, `[אומר]`: *-b-* does not refer to a person. **DIP A5, A6** feminine, as the "I" of A2 and A7. **DIP C26** `שמן חלבם טוב הוא` → `שמנם וחלבם טובים`: two nouns side by side, as in C53.
- **DIR 7–8** `אני` → `את`: they continue the pair "maiden" / "Inana" of 1–6 inside the same speech; when she speaks of herself the ending is on the title and the name (9, 16).
- **DIB1 4** `את הכבד להאיר` → `את כְּבֵדָהּ להאיר`: *-bi*, the liver of the stall. **DIB1 44, 45, 52, 53** `אחרי ש[רכב]` → `אחרי [שרכב]`: no bracket inside a word. **DIB1 46** `[תקע]` → `[נטע]`: *du₃* "erect, plant"; `תקע` is coarse in today's Hebrew.
- **DID1 14–15** `היום אשר בו עין בוחנת ובוחנת את המשכב הוא`, `היום אשר בו האדון *בטיפוח ינהג* הוא` → `… עין תבחן ותבחן את המשכב`, `… האדון *טיפוח נאמן יעלה*`: *-dam* is what is about to be done, not `הוא`; the second is
  the phrase of IDA 190 (*mi₂ zid … i-i*). **DID1 8** the same `הוא` removed. **DID1 11** `תקע` → `הניח` (*sig₉*, as IDA 196). **DID1 30–31** `(לבוא)` added: she calls him to the bed; the line read as if she turned to it.
  **DID1 57** `בפרדס … יינשאו` → `הפרדס … יישא`: *pu₂-kiri₆* has no locative, and `יינשאו` reads "will marry".
- Words that read as others without vowels: `מזה` ("from this"), `בקומה` ("upright"), `השמחה` ("the joy"), `סכה` ("a pin"), `מושבה`, `הכניסה` ("the entrance"), `מצאת` ("you found"), `בחן` ("tested") → vocalized. `בְּחֵן` also in R1's songs: **DIA 7, 8, DID 9, DIE 3**.
- *Quotation marks:* DIP A1, DIR C.8 opened; DIC1 closed at D17, the last prohibition whose verb is clear. No song has an odd number now.
- *Claims the lines do not carry, removed or marked as ours:* DIF 37 (the listener "knew" what would happen to Dumuzid), DIF header (she "brings" him to the temple); DIJ 19 (whoever becomes *en* becomes Dumuzid); DIP B22 ("virginity"), B26 ("a question about the
  harvest"), C54; DIR 24, 28 ("a town girl"), B.8 (Dumuzid's death); DIC1 C18 ("her first prayer"), D24 (the evening star); DIB1 2, 20, 24, 47, 58; DID1 14 (a check that all is "proper"), 34. The header of DID1 said that she embraces him, the line that he embraces her:
  the verb does not mark it, and the header and note now say so.

**Decisions settled**
- 13: indicative in DIF 14–16. 15: C7 `היכנס אליי`; C12 `אשכיבך`, the same chain as C11 (*mu-e-…-en*). 16: *la-ba-ni-ib-gu₇* ḫamṭu (D7, D9 and D13 have the *marû* ending), D21 stays open.
- 17: DIP B31, the copula *-kam*: a statement, not a command. 18: `שדה השמים`, beside `ספינת השמים` (B20), and C9 "she", marked in the note. 19: "you" in DIR 7–8 (above).
- 22: "she spreads for him": *mu-un-na-* is "to him" in 30–32 too. 21, first half: `אִילוּ … משמיעה` in DIB1: the subject is the ewe, as ETCSL has it. IDA's decision 8: the note of DID1 11 corrected (the rushes, not the bed, are purified with cedar).
- *mi₂ … dug₄* is a split by sense: `בטיפוח דיבר / אמר` of speech (DIA, DIF 4, 35), `טיפח` where the gloss has *likanniam* and the object is food (DIC1).

**Open points**
- 12: DIO 11 ("womb", "mother", to a man?): the signs are clear, the addressee is not. 14: DIJ: what joins the mourning, the en-ship and the singers is our reading; *nu-u₆-di* as before. 20: *ga-ga-ĝu₁₀*: no second occurrence in the folder.
- 21, second half: DIB1 55–56 stay obscure. DIB1 11–14 *ga-me-ši-*: we read *-ši-* "to it"; a hidden *-e-* ("for you") cannot be excluded.
- DIR 20–28 *du₅-mu-u₅-zu*: the sign *-u₅-* before the root is unexplained. DID1 16 *ze₂-eĝ₃-ĝa₂-a*: imperative (with 17) or "to give". DID1 18–32: the asking and spreading woman is not named.
- DID1 70: who embraces whom; IDA 199–200 has "she embraced him".
- **For the other reviewers:** `מזה` for *sud / su₃* "sprinkles" stands unvocalized in INC 48 and IDA 78, 186: it reads "from this" (`מַזֶּה` here). `מצאת אוּתוּ` in Grain and Sheep 187 has the trap of DID1 42.
- **For the tool:** traps worth adding: `מזה` (*su₃ / sud*), `בחן` (*ḫi-li*), `מצאת` (*e₃-ta*). `rel` over a whole song is too slow to use as a pass.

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
