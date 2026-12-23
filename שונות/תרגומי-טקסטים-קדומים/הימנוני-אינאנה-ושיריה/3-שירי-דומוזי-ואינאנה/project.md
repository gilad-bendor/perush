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
7. ENK: *tuku* of a wife = `קנה` (Enlil and Sud; the canon), against `נישא` in Enki and Ninhursaga: for the lead [2026-12-23: `נשא` / `נישא`, `../renderings.md` §6]. ENK 81–83, *na-* + ḫamṭu affirmative.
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
  `יצוק` / `אצוק`), `עליי – האיכר – במה הוא עולה?`, `את, מדוע אינך מסכימה?`, `לרועה בַּל אינשא!`.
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
has a footnote on `קנה` [2026-12-23: the footnote removed with the word].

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
- *Vulva song (DIP):* *ne-en* `הזה / הזאת`; *kislaḫ* `אדמת־הַבּוּר`; *uz* `ברווז`; *a ma-ra* `מושקה מים`; *du₆ du₈-du₈* `תל פתוח ופתוח`; `X אני – מי חורשהּ?`; *silim-e-eš e* `"בריא!" אמר` (canon; 2026-12-23, was `כשלם – משבח`).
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
- 5 *me-a-am* `*ידידי*`: two occurrences in the whole folder, both only by their slot. 7 *tuku* of a wife `קנה`: for the lead [2026-12-23: settled, `נשא`]. 8 the beers and milks: starred.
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
| 4 | in-nin₉ gu sar-ra ḫi-li gur₃-ru | "הגבירה – פשתת הערוגה חן טעונה; | `דָּרְשָׁה צֶמֶר וּפִשְׁתִּים; וַתַּעַשׂ בְּחֵפֶץ כַּפֶּיהָ` (משלי לא:יג) | equivalent | הפשתה כעניינה של אשת הבית; מוטיב משותף. בשיר האישה אינה עושה בכפיה דבר: היא מבקשת שהכול יבוא אליה עשוי. |
| 6 | še ab-sin₂-na ḫi-li ma-az dirig-ga | השעורה אשר בתלם – חן גואה, העולה על כל; | `בִּטְנֵךְ עֲרֵמַת חִטִּים סוּגָה בַּשּׁוֹשַׁנִּים` (שיר השירים ז:ג) | equivalent | הדגן כדימוי לגוף האהובה; מוטיב משותף. כאן השורה מדברת רק על שדה. |
| 13 | a-ba-a ma-e-ri a-ba-a ma-e-ri | מי *ישרה* לי? מי *ישרה* לי? | `וּבֹשׁוּ עֹבְדֵי פִשְׁתִּים שְׂרִיקוֹת; וְאֹרְגִים חוֹרָי` (ישעיהו יט:ט) | equivalent | עובדי הפשתה והאורגים נזכרים יחד כשתי קצות המלאכה; שם זו מלאכת מצרים, כאן מלאכת הבית. מוטיב משותף. |
| 18 | a-ba-a ma-ab-NU-NU a-ba-a ma-ab-NU-NU | מי יטווה לי? מי יטווה לי? | `יָדֶיהָ שִׁלְּחָה בַכִּישׁוֹר; וְכַפֶּיהָ תָּמְכוּ פָלֶךְ` (משלי לא:יט) | equivalent | הטוויה כמלאכת האישה |
| 18 | a-ba-a ma-ab-NU-NU a-ba-a ma-ab-NU-NU | מי יטווה לי? מי יטווה לי? | `יָדֶיהָ שִׁלְּחָה בַכִּישׁוֹר; וְכַפֶּיהָ תָּמְכוּ פָלֶךְ` (משלי לא:יט) | divergence | אשת החיל טווה בעצמה, אִינַנָּה שואלת מי יטווה לה. |
| 43 | a-ba-a mu-da-an-nu₂ a-ba-a mu-da-an-nu₂ | מי ישכב עמי? מי ישכב עמי? | `מַרְבַדִּים רָבַדְתִּי עַרְשִׂי; חֲטֻבוֹת אֵטוּן מִצְרָיִם` (משלי ז:טז) | equivalent | הפשתן שעל המיטה כהזמנה לאהבה. |
| 43 | a-ba-a mu-da-an-nu₂ a-ba-a mu-da-an-nu₂ | מי ישכב עמי? מי ישכב עמי? | `מַרְבַדִּים רָבַדְתִּי עַרְשִׂי; חֲטֻבוֹת אֵטוּן מִצְרָיִם` (משלי ז:טז) | divergence | במשלי האישה כבר פרשה את הבד והיא הקוראת לגבר, ודבריה הם סכנה; כאן הבד עוד בדרך, והיא שואלת את אחיה מי הוא. מוטיב משותף, לא מקור. |
| 52 | šeš mu-lu ša₃-ab-ĝu₁₀ im-mi-in-dug₄-ga-am₃ | אח, האיש אשר את לבי דיבר הוא! | `וַיֶּאֱהַב אֶת הַנַּעֲרָ וַיְדַבֵּר עַל לֵב הַנַּעֲרָ` (בראשית לד:ג) | equivalent | הדיבור והלב בחיזור. |
| 52 | šeš mu-lu ša₃-ab-ĝu₁₀ im-mi-in-dug₄-ga-am₃ | אח, האיש אשר את לבי דיבר הוא! | `וַיֶּאֱהַב אֶת הַנַּעֲרָ וַיְדַבֵּר עַל לֵב הַנַּעֲרָ` (בראשית לד:ג) | divergence | במקרא מדברים "על לב", כדי לשכנע; כאן הוא דיבר "את לבי", כלומר את מה שהיה בו. דמיון של ניב, לא מקור. |
| 55 | mu-un-gar₃ še-ni guru₇ šar₂-ra-kam | האיכר – שעורתו של רבבת כריים היא; | `וַיְהִי הֶבֶל רֹעֵה צֹאן וְקַיִן הָיָה עֹבֵד אֲדָמָה` (בראשית ד:ב) | divergence | איכר ורועה זה ליד זה. בבראשית הם שני אחים יריבים; כאן שני שמות של אהוב אחד. מוטיב משותף; ראו הערות. |

### Parallels index (DIB)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3 | ĝeštin duru₅-ĝu₁₀ lal₃ ku₇-⸢ku₇⸣-ĝu₁₀ ka lal₃ ama-na-ĝu₁₀ | גפני הלחה, דבשי המתוק ומתוק, פי־הדבש של אִמָּהּ – שלי! | `נֹפֶת תִּטֹּפְנָה שִׂפְתוֹתַיִךְ כַּלָּה; דְּבַשׁ וְחָלָב תַּחַת לְשׁוֹנֵךְ` (שיר השירים ד:יא) | equivalent | הדבש שבפה האהובה |
| 3 | ĝeštin duru₅-ĝu₁₀ lal₃ ku₇-⸢ku₇⸣-ĝu₁₀ ka lal₃ ama-na-ĝu₁₀ | גפני הלחה, דבשי המתוק ומתוק, פי־הדבש של אִמָּהּ – שלי! | `וְיִהְיוּ נָא שָׁדַיִךְ כְּאֶשְׁכְּלוֹת הַגֶּפֶן` (שיר השירים ז:ט) | equivalent | הגפן. מוטיב משותף של שירת האהבה במזרח הקדום, לא ציטוט. |
| 4 | igi-za igi du₈-ru-na-bi ma-dug₃ ĝen nin₉ ki aĝ₂-ĝu₁₀ | מבט עינייך – לי טוב; לכי, אחותי האהובה! | `לִבַּבְתִּנִי אֲחֹתִי כַלָּה; לִבַּבְתִּנִי בְּאַחַד (בְּאַחַת) מֵעֵינַיִךְ` (שיר השירים ד:ט) | equivalent | "אחותי" כפניית אוהבים, ועיניה |
| 4 | igi-za igi du₈-ru-na-bi ma-dug₃ ĝen nin₉ ki aĝ₂-ĝu₁₀ | מבט עינייך – לי טוב; לכי, אחותי האהובה! | `קוּמִי לָךְ רַעְיָתִי יָפָתִי וּלְכִי לָךְ` (שיר השירים ב:י) | equivalent | הקריאה "לכי". מוטיבים משותפים. |
| 5 | ka-za gu₃ di-di-bi ma-dug₃ ka lal₃ ama-na-ĝu₁₀ | השמעת הקול של פיך – לי טובה; פי־הדבש של אִמָּהּ – שלי! | `הַשְׁמִיעִנִי אֶת קוֹלֵךְ: כִּי קוֹלֵךְ עָרֵב וּמַרְאֵיךְ נָאוֶה` (שיר השירים ב:יד) | equivalent | הקול והמראה, כמו העין והפה ב־4–5; מוטיב משותף. |
| 6 | nundum-za ne su-ub-bi ma-dug₃ ĝen nin₉ ki aĝ₂-ĝu₁₀ | נשיקת שפתייך – לי טובה; לכי, אחותי האהובה! | `יִשָּׁקֵנִי מִנְּשִׁיקוֹת פִּיהוּ` (שיר השירים א:ב) | equivalent | הנשיקה בראש השבחים; מוטיב משותף. כאן אומר אותה הגבר, שם האישה. |
| 12 | za-e dumu lugal-la LA? X X X X X X-ĝu₁₀ | את, בת מלך – … – שלי!" | `מַה יָּפוּ פְעָמַיִךְ בַּנְּעָלִים בַּת נָדִיב` (שיר השירים ז:ב) | equivalent | האהובה כבת מושלים; מוטיב משותף. |
| 13 | mu-un-til₃-le-na mu-un-til₃-le-na na-aĝ₂-erim₂ ma-kud-de₃-en | "אתה השוכן, אתה השוכן – שבועה תכרות לי! | `לְעָבְרְךָ בִּבְרִית יְהוָה אֱלֹהֶיךָ וּבְאָלָתוֹ: אֲשֶׁר יְהוָה אֱלֹהֶיךָ כֹּרֵת עִמְּךָ הַיּוֹם` (דברים כט:יא) | equivalent | גם העברית "כורתת" ברית ואלה, כמו השומרית *kud* "לחתוך". ניב משותף לשתי הלשונות; אין כאן ברית, רק שבועה. |
| 20 | šeš-ĝu₁₀ na-aĝ₂-erim₂-ma du₅-mu-ra-an-mar-mar šeš i-bi₂ sag₉-sag₉-ĝu₁₀ | אחי, שבועה אשים לך, אח, נאה־העין שלי! | `וְהוּא אַדְמוֹנִי עִם יְפֵה עֵינַיִם וְטוֹב רֹאִי` (שמואל א טז:יב) | equivalent | העיניים כסימן ליופיו של רועה צעיר |
| 20 | šeš-ĝu₁₀ na-aĝ₂-erim₂-ma du₅-mu-ra-an-mar-mar šeš i-bi₂ sag₉-sag₉-ĝu₁₀ | אחי, שבועה אשים לך, אח, נאה־העין שלי! | `עֵינָיו כְּיוֹנִים עַל אֲפִיקֵי מָיִם` (שיר השירים ה:יב) | equivalent | מוטיב משותף. |
| 21 | šu zid-da-zu gal₄-la-ĝa₂ de₃-em-mar | יד ימינך – על ערוותי תושם! | `שִׂים נָא יָדְךָ תַּחַת יְרֵכִי` (בראשית כד:ב); `וַיָּשֶׂם הָעֶבֶד אֶת יָדוֹ תַּחַת יֶרֶךְ אַבְרָהָם אֲדֹנָיו; וַיִּשָּׁבַע לוֹ` (בראשית כד:ט) | equivalent | שבועה שהנשבע נשבע ויד שלו על מקום ההולדה של המשביע, באותו פועל, "לשים יד". |
| 21 | šu zid-da-zu gal₄-la-ĝa₂ de₃-em-mar | יד ימינך – על ערוותי תושם! | `שִׂים נָא יָדְךָ תַּחַת יְרֵכִי` (בראשית כד:ב); `וַיָּשֶׂם הָעֶבֶד אֶת יָדוֹ תַּחַת יֶרֶךְ אַבְרָהָם אֲדֹנָיו; וַיִּשָּׁבַע לוֹ` (בראשית כד:ט) | divergence | בבראשית נשבעים כך לאב זקן, על אשת בנו ועל קברו (גם בראשית מז:כט), והמלה היא "ירך"; כאן נשבעים לאהובה, והערווה נקראת בשמה. מוטיב משותף של שבועה בגוף; אין ראיה לקשר ישיר. |
| 22 | gab₂-bu-zu saĝ-ĝu₁₀-uš im-ši-ri | שמאלך – אל ראשי מוטלת; | `שְׂמֹאלוֹ תַּחַת לְרֹאשִׁי וִימִינוֹ תְּחַבְּקֵנִי` (שיר השירים ב:ו) | equivalent | אותה תנוחה עצמה: שמאל אצל ראשה, ימין בגופה. |
| 22 | gab₂-bu-zu saĝ-ĝu₁₀-uš im-ši-ri | שמאלך – אל ראשי מוטלת; | `שְׂמֹאלוֹ תַּחַת לְרֹאשִׁי וִימִינוֹ תְּחַבְּקֵנִי` (שיר השירים ב:ו) | divergence | בשיר השירים הימין מחבקת, כאן היא על הערווה, בתוך שבועה; והסדר הפוך. מוטיב משותף של המשכב בשירת המזרח הקדום. |
| 27 | ul gur₃-ru-ĝu₁₀ ul gur₃-ru-ĝu₁₀ ḫi-li-zu ze₂-ba-am₃ | טעון־הצהלה שלי, טעון־הצהלה שלי, חִנְּךָ טוב הוא! | `חִכּוֹ מַמְתַקִּים וְכֻלּוֹ מַחֲמַדִּים` (שיר השירים ה:טז) | equivalent | האישה משבחת את גוף הגבר, שלא כרגיל; מוטיב משותף. |
| 28 | {ĝiš}kiri₆ {ĝiš}ḫašḫur-a ul gur₃-ru-ĝu₁₀ ḫi-li-zu ze₂-ba-am₃ | גן התפוחים טעון־הצהלה שלי, חִנְּךָ טוב הוא! | `כְּתַפּוּחַ בַּעֲצֵי הַיַּעַר כֵּן דּוֹדִי בֵּין הַבָּנִים` (שיר השירים ב:ג) | equivalent | הגבר כתפוח |
| 28 | {ĝiš}kiri₆ {ĝiš}ḫašḫur-a ul gur₃-ru-ĝu₁₀ ḫi-li-zu ze₂-ba-am₃ | גן התפוחים טעון־הצהלה שלי, חִנְּךָ טוב הוא! | `גַּן נָעוּל אֲחֹתִי כַלָּה` (שיר השירים ד:יב) | divergence | שם הגן הוא היא, כאן הגן הוא הוא. מוטיב משותף: העץ, הפרי והגן כגוף האהוב. |
| 32 | dim₃ ĝiš-nu₁₁-gal suḫ za-gin₃ keše₂ ḫi-li-zu ze₂-ba-am₃ | פסלון הבהט, אשר נזר ספיר קשור לו, חִנְּךָ טוב הוא!" | `יָדָיו גְּלִילֵי זָהָב מְמֻלָּאִים בַּתַּרְשִׁישׁ; מֵעָיו עֶשֶׁת שֵׁן מְעֻלֶּפֶת סַפִּירִים` (שיר השירים ה:יד); `שׁוֹקָיו עַמּוּדֵי שֵׁשׁ מְיֻסָּדִים עַל אַדְנֵי פָז` (שיר השירים ה:טו) | equivalent | האישה מתארת את אהובה כפסל של אבן לבנה מצופה ספיר. מוטיב משותף, וקרוב במיוחד: בשני השירים זה שבח של אישה לגבר, ובשניהם אבן בהירה וספיר (*za-gin₃*, הלפיס). אין ראיה לתיווך. |

### Parallels index (DIC)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3 | a im-ma-tu₅ na-ma im-ma-su-ub | "במים רחצתי, בבורית שפשפתי; | `וְרָחַצְתְּ וָסַכְתְּ וְשַׂמְתְּ שִׂמְלֹתִַךְ (שִׂמְלֹתַיִךְ) עָלַיִךְ` (רות ג:ג) | equivalent | אותו סדר: רחצה (3–5), סיכה בשמן (6), בגד (7), לפני הפגישה עם הגבר |
| 3 | a im-ma-tu₅ na-ma im-ma-su-ub | "במים רחצתי, בבורית שפשפתי; | `וָאֶרְחָצֵךְ בַּמַּיִם וָאֶשְׁטֹף דָּמַיִךְ מֵעָלָיִךְ; וָאֲסֻכֵךְ בַּשָּׁמֶן` (יחזקאל טז:ט) | equivalent | סדר של טיפוח משותף לכל המזרח הקדום. |
| 9 | šem-bi-zid i-bi₂-ĝa₂ mu-ni-mar-mar | פּוּךְ – על עיניי – שמתי ושמתי; | `וַתָּשֶׂם בַּפּוּךְ עֵינֶיהָ וַתֵּיטֶב אֶת רֹאשָׁהּ` (מלכים ב ט:ל) | equivalent | אותו פועל ("לשים"), אותו חומר, ואחריו הראש, כמו כאן (9–15) |
| 9 | šem-bi-zid i-bi₂-ĝa₂ mu-ni-mar-mar | פּוּךְ – על עיניי – שמתי ושמתי; | `לַאֲשֶׁר רָחַצְתְּ כָּחַלְתְּ עֵינַיִךְ וְעָדִית עֶדִי` (יחזקאל כג:מ) | equivalent | רחצה, כחל, עדי, הסדר של 3–18. |
| 9 | šem-bi-zid i-bi₂-ĝa₂ mu-ni-mar-mar | פּוּךְ – על עיניי – שמתי ושמתי; | `לַאֲשֶׁר רָחַצְתְּ כָּחַלְתְּ עֵינַיִךְ וְעָדִית עֶדִי` (יחזקאל כג:מ) | divergence | בשני המקראות ההתקשטות היא אשמה; כאן אין בה שום רע. |
| 14 | suḫ-ĝu₁₀ ba-bur₂-bur₂ mu-dub-dub | נזרי הותר והותר – ערמתי וערמתי; | `גָּזִּי נִזְרֵךְ וְהַשְׁלִיכִי` (ירמיהו ז:כט) | equivalent | גם בעברית "נזר" הוא גם עטרה וגם השיער עצמו, כמו *suḫ* כאן. דמיון של משמעות, לא קשר. |
| 17 | za-gin₃ di₄-di₄ gu₂-ĝa₂ im-mi-sig₉ | את הספיר הקטן – על צווארי הושבתי; | `לִבַּבְתִּנִי בְּאַחַד (בְּאַחַת) מֵעֵינַיִךְ בְּאַחַד עֲנָק מִצַּוְּרֹנָיִךְ` (שיר השירים ד:ט) | equivalent | העין והענק שבצוואר, שני התכשיטים שהיא מונה כאן (9, 17); מוטיב משותף. |
| 22 | nin₉ mul-mul lal₃ ama ugu-za-me-en | אחות מנצנצת, דבש אמך יולדתך את; | `נֹפֶת תִּטֹּפְנָה שִׂפְתוֹתַיִךְ כַּלָּה; דְּבַשׁ וְחָלָב תַּחַת לְשׁוֹנֵךְ` (שיר השירים ד:יא) | equivalent | האהובה כדבש; מוטיב משותף. |
| 29 | [me]-e ka-ta mu-tin ga-mu-[X]-⸢de₂⸣ | אני – מן הפה – יין אצוק; | `יִשָּׁקֵנִי מִנְּשִׁיקוֹת פִּיהוּ כִּי טוֹבִים דֹּדֶיךָ מִיָּיִן` (שיר השירים א:ב); `אַשְׁקְךָ מִיַּיִן הָרֶקַח מֵעֲסִיס רִמֹּנִי` (שיר השירים ח:ב) | equivalent | יין, פה, ואישה שמשקה את אהובה; מוטיב משותף. |
| 33 | nin₉-ĝu₁₀ e₂-a ga-mu-u₈-da-⸢laḫ₅⸣ | "אחותי, אל הבית אביאם עמך!" | `אֶנְהָגְךָ אֲבִיאֲךָ אֶל בֵּית אִמִּי` (שיר השירים ח:ב) | equivalent | ההבאה אל הבית כהבטחה של אוהבים; שם האישה מביאה את הגבר, כאן הגבר את המתנות. מוטיב משותף. |
| 36 | ud₅-gin₇ maš₂ ḫe₂-em-tum₂ ḫe₂-[em-tum₂] | "כעז – גדי יביא! [יביא!]" | `צְאִי לָךְ בְּעִקְבֵי הַצֹּאן וּרְעִי אֶת גְּדִיֹּתַיִךְ` (שיר השירים א:ח) | equivalent | הצאן והגדיות בדו־שיח של רועה ואהובתו; מוטיב משותף. |
| 40 | ud₅-gin₇ maš₂ gun₃-gun₃-a ḫe₂-a | "כעז – גדי מנומר ומנומר יהי!" | `וַתֵּלַדְןָ הַצֹּאן עֲקֻדִּים נְקֻדִּים וּטְלֻאִים` (בראשית ל:לט) | equivalent | הצאן המנומר כצאן המבוקש, בסיפור של רועה ונישואין; מוטיב משותף. |
| 42 | i-da-lam gaba-me ba-gub-gub | "עתה – חזנו ניצב וניצב; | `שָׁדַיִם נָכֹנוּ וּשְׂעָרֵךְ צִמֵּחַ` (יחזקאל טז:ז) | equivalent | שני סימני הבגרות, באותו סדר: החזה "עמד" (*gub* / "נכונו"), השיער "צמח" (43; *mu₂* / "צִמֵּחַ"). הקרבה הגדולה ביותר של השיר למקרא. |
| 42 | i-da-lam gaba-me ba-gub-gub | "עתה – חזנו ניצב וניצב; | `שָׁדַיִם נָכֹנוּ וּשְׂעָרֵךְ צִמֵּחַ` (יחזקאל טז:ז) | divergence | שם אומר אותם האל על העיר־הנערה, "וְאַתְּ עֵרֹם וְעֶרְיָה", כהקדמה להאשמה; כאן אומרות אותם הנערות על עצמן, בשמחה. מוטיב משותף: שני הסימנים היו ידועים בכל המזרח הקדום. |
| 45 | gu₄-ud-an-ze₂-en gu₄-ud-an-ze₂-en | קפצו! קפצו! | `מְדַלֵּג עַל הֶהָרִים מְקַפֵּץ עַל הַגְּבָעוֹת` (שיר השירים ב:ח) | equivalent | הקפיצה של האהבה; שם קופץ האהוב. מוטיב משותף. |

### Parallels index (DID)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | di-⸢da⸣-ĝu₁₀-ne di-da-ĝu₁₀-ne | "בלכתי, בלכתי, | `אָקוּמָה נָּא וַאֲסוֹבְבָה בָעִיר בַּשְּׁוָקִים וּבָרְחֹבוֹת` (שיר השירים ג:ב) | equivalent | האישה ההולכת ברחוב כפתיחה של שיר אהבה; מוטיב משותף. |
| 10 | šeš-e e₂-ni-a im-ma-ni-in-kur₉-re-en | האח – אל ביתו הכניסך, | `שֶׁהֲבֵיאתִיו אֶל בֵּית אִמִּי וְאֶל חֶדֶר הוֹרָתִי` (שיר השירים ג:ד) | equivalent | ההכנסה אל הבית לפני המשכב |
| 10 | šeš-e e₂-ni-a im-ma-ni-in-kur₉-re-en | האח – אל ביתו הכניסך, | `שֶׁהֲבֵיאתִיו אֶל בֵּית אִמִּי וְאֶל חֶדֶר הוֹרָתִי` (שיר השירים ג:ד) | divergence | שם מביאה האישה את הגבר, אל בית אמה. מוטיב משותף. |
| 11 | mu-nu₂ lal₃ ḫab₂-ba bi₂-in-nu₂-en | על מיטה סמיכת דבש השכיבך.'" | `נֹפֶת תִּטֹּפְנָה שִׂפְתוֹתַיִךְ כַּלָּה` (שיר השירים ד:יא); `מַרְבַדִּים רָבַדְתִּי עַרְשִׂי` (משלי ז:טז) | equivalent | הדבש, והמיטה המוכנה; מוטיב משותף. |
| 12 | ze₂-ba kal-la-ĝu₁₀ ša₃-ab-ĝu₁₀ a-ba-nu₂ | "הטוב היקר שלי – אחרי שעל לבי שכב – | `צְרוֹר הַמֹּר דּוֹדִי לִי בֵּין שָׁדַי יָלִין` (שיר השירים א:יג) | equivalent | האהוב שוכב על החזה; מוטיב משותף. |
| 12 | ze₂-ba kal-la-ĝu₁₀ ša₃-ab-ĝu₁₀ a-ba-nu₂ | "הטוב היקר שלי – אחרי שעל לבי שכב – | `צְרוֹר הַמֹּר דּוֹדִי לִי בֵּין שָׁדַי יָלִין` (שיר השירים א:יג) | divergence | שיר השירים נשאר בדימוי, והשורות הבאות כאן אינן נשארות בו. |
| 19 | šu ba-am₃-mu-u₈ nin₉-ĝu₁₀ šu ba-am₃-mu-u₈ | "שחררי אותי, אחותי, שחררי אותי! | `אֲחַזְתִּיו וְלֹא אַרְפֶּנּוּ` (שיר השירים ג:ד) | divergence | האישה אוחזת בגבר ולא מרפה: אותה תמונה משני צדיה. כאן הגבר מבקש ללכת, שם היא מכריזה שלא תניח לו. מוטיב משותף. |

### Parallels index (DIE)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | ba-lam ba-lam-lam ḫi-iz{sar}-am₃ a ba-an-dug₄ | "פָּרַח, פָּרַח ופָרַח; חסה הוא, אשר הושקתה מים. | `וְהִשְׁקִיתָ בְרַגְלְךָ כְּגַן הַיָּרָק` (דברים יא:י) | divergence | ערוגה מושקית, שם כסימן של עמל מצרים, כאן כשבח. |
| 4 | {ĝiš}ḫašḫur aĝ₂ saĝ-ĝa₂ gurun il₂-la-ĝu₁₀ ḫi-iz{sar}-am₃ a ba-an-dug₄ | עץ התפוח, דבר־הראש, נושא־התנובה שלי – חסה הוא, אשר הושקתה מים. | `כְּתַפּוּחַ בַּעֲצֵי הַיַּעַר כֵּן דּוֹדִי בֵּין הַבָּנִים; בְּצִלּוֹ חִמַּדְתִּי וְיָשַׁבְתִּי וּפִרְיוֹ מָתוֹק לְחִכִּי` (שיר השירים ב:ג) | equivalent | האישה אומרת על אהובה שהוא תפוח הטוב מכל, ונושא פרי; ובשורות הבאות – שהוא מתוק. הקרוב מכול בין השירים כאן; מוטיב משותף. |
| 5 | lu₂-lal₃-e lu₂-lal₃-e me-e mu-ku₇-ku₇-de₃-en | איש־הדבש, איש־הדבש – אותי הוא ממתיק; | `חִכּוֹ מַמְתַקִּים וְכֻלּוֹ מַחֲמַדִּים; זֶה דוֹדִי וְזֶה רֵעִי` (שיר השירים ה:טז) | equivalent | גוף האהוב כדבר מתוק, מפי אישה; מוטיב משותף. |
| 9 | en₃-dur šu-niĝin₂ tukum ku₇-ku₇-ĝu₁₀ ⸢sag₉⸣-[ga ama-na-ĝu₁₀] | הטבור כולו – *פתאום* מתוק ומתוק שלי – הַנָּאֶה [של אמו – שלי]. | `שָׁרְרֵךְ אַגַּן הַסַּהַר אַל יֶחְסַר הַמָּזֶג` (שיר השירים ז:ג) | equivalent | הטבור בשבח הגוף, עם משהו שנשתה או נטעם; שם של האישה, כאן של הגבר. מוטיב משותף. |
| 10 | ⸢ḫaš₄⸣ sag₉-sag₉ a₂ buluĝ₅ e-ru-ĝu₁₀ ḫi-iz{sar}-am₃ [a ba-an-dug₄] | ירך נאה ונאה, זרוע גדלה, … שלי – חסה הוא, [אשר הושקתה מים]." | `שׁוֹקָיו עַמּוּדֵי שֵׁשׁ` (שיר השירים ה:טו) | equivalent | הירך והשוק בשבח הגבר; מוטיב משותף. |

### Parallels index (DIF)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 14 | [(X)] ⸢lugal⸣-ĝu₁₀ {ĝiš}meš₃-gin₇ kisal-la bi₂-in-mu₂-mu₂ | [(…)] מלכי – כעץ־מֵס – בחצר צומח; | `צַדִּיק כַּתָּמָר יִפְרָח; כְּאֶרֶז בַּלְּבָנוֹן יִשְׂגֶּה` (תהלים צב:יג); `שְׁתוּלִים בְּבֵית יְהוָה; בְּחַצְרוֹת אֱלֹהֵינוּ יַפְרִיחוּ` (תהלים צב:יד) | equivalent | אדם כעץ מפואר, נטוע בחצר המקדש ופורח שם. אותה תמונה כמעט: בית האל, חצר, עץ, צמיחה. |
| 14 | [(X)] ⸢lugal⸣-ĝu₁₀ {ĝiš}meš₃-gin₇ kisal-la bi₂-in-mu₂-mu₂ | [(…)] מלכי – כעץ־מֵס – בחצר צומח; | `צַדִּיק כַּתָּמָר יִפְרָח; כְּאֶרֶז בַּלְּבָנוֹן יִשְׂגֶּה` (תהלים צב:יג); `שְׁתוּלִים בְּבֵית יְהוָה; בְּחַצְרוֹת אֱלֹהֵינוּ יַפְרִיחוּ` (תהלים צב:יד) | divergence | בתהלים זה הצדיק, ובלשון רבים; כאן המלך האהוב, אחד. מוטיב משותף של המזרח הקדום, אין ראיה לתיווך. |

### Parallels index (DIG)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 9 | mussa niĝ₂ 5 mussa niĝ₂ 10 ⟨ḫe₂-me-en⟩ | חתן חמישה דברים, חתן עשרה דברים ⟨תהיה⟩! | `וַיּוֹצֵא הָעֶבֶד כְּלֵי כֶסֶף וּכְלֵי זָהָב וּבְגָדִים וַיִּתֵּן לְרִבְקָה; וּמִגְדָּנֹת נָתַן לְאָחִיהָ וּלְאִמָּהּ` (בראשית כד:נג) | equivalent | מתנות החתן אל הכלה, אל אחיה ואל אמה; כאן "הדברים" נמנים, ובני הבית הם המדברים. מוטיב משותף של נישואין במזרח הקדום. |
| 14 | e₂-a kur₉-ra-zu ḫe₂-ĝal₂-la-am₃ | היכנסך אל הבית – שפע הוא; | `בָּרוּךְ אַתָּה בְּבֹאֶךָ; וּבָרוּךְ אַתָּה בְּצֵאתֶךָ` (דברים כח:ו) | equivalent | הבאת הברכה עם ביאתו של אדם; מוטיב כללי של ברכת בית. |

### Parallels index (DIH)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| A5 | gaba mu-un-ri gaba mu-un-ri (gloss: im-ḫur-an-ni) | פגש אותי, פגש אותי; | `כִּמְעַט שֶׁעָבַרְתִּי מֵהֶם עַד שֶׁמָּצָאתִי אֵת שֶׁאָהֲבָה נַפְשִׁי` (שיר השירים ג:ד) | equivalent | הפגישה ברחוב, בלילה |
| A5 | gaba mu-un-ri gaba mu-un-ri (gloss: im-ḫur-an-ni) | פגש אותי, פגש אותי; | `כִּמְעַט שֶׁעָבַרְתִּי מֵהֶם עַד שֶׁמָּצָאתִי אֵת שֶׁאָהֲבָה נַפְשִׁי` (שיר השירים ג:ד) | divergence | שם היא מוצאת אותו, כאן הוא פוגש אותה. מוטיב משותף. |
| A8 | {d}ušumgal-an-na gu₂-ĝa₂-a gu₂-da ba-an-la₂ (gloss: ki-ša-di i-di-ir) | אוּשׁוּמְגַּל־אַנָּה – את צווארי חיבק. | `שְׂמֹאלוֹ תַּחַת לְרֹאשִׁי וִימִינוֹ תְּחַבְּקֵנִי` (שיר השירים ב:ו) | equivalent | מוטיב משותף. |
| A20 | me-en-de₃ iti₆-še₃ e-ne su₃-ud ga?-da-e (gloss: i-na ri-ša-tim i nim-me-li-il) | אנחנו – לאור הירח – שעשוע ארוך נעשה! | `לְכָה נִרְוֶה דֹדִים עַד-הַבֹּקֶר; נִתְעַלְּסָה בָּאֳהָבִים` (משלי ז:יח) | equivalent | ההזמנה ללילה שלם, בגוף ראשון רבים |
| A20 | me-en-de₃ iti₆-še₃ e-ne su₃-ud ga?-da-e (gloss: i-na ri-ša-tim i nim-me-li-il) | אנחנו – לאור הירח – שעשוע ארוך נעשה! | `לְכָה נִרְוֶה דֹדִים עַד-הַבֹּקֶר; נִתְעַלְּסָה בָּאֳהָבִים` (משלי ז:יח) | divergence | שם מזמינה האישה, והדבר הוא מלכודת; כאן מזמין הגבר, והסוף הוא נישואין. מוטיב משותף. |
| B3 | ⸢kan₄ ama⸣-me-da nam-mi-gub | בשער אמנו – הוא אכן עומד; | `הִנֵּה זֶה עוֹמֵד אַחַר כָּתְלֵנוּ מַשְׁגִּיחַ מִן הַחַלֹּנוֹת` (שיר השירים ב:ט) | equivalent | האהוב עומד בפתח הבית, והיא מבפנים מכריזה עליו, באותו פועל, "עומד"; מוטיב משותף. |
| B11 | ki-tuš-a-ni ir-bi ze₂-ba-am₃ | מוֹשָׁבָהּ – ריחו טוב הוא; | `וְרֵיחַ שְׁמָנַיִךְ מִכָּל בְּשָׂמִים` (שיר השירים ד:י) | equivalent | ריח טוב כשבח; מוטיב משותף. |

### Parallels index (DII)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 25 | {na₄}šuba-⸢ke₄⸣ {na₄}šuba-ke₄ {na₄}šuba na-ur₁₁-ru | איש אבני־השׁוּבָּה, איש אבני־השׁוּבָּה – אבני־שׁוּבָּה אכן חורש; | `לוּלֵא חֲרַשְׁתֶּם בְּעֶגְלָתִי לֹא מְצָאתֶם חִידָתִי` (שופטים יד:יח) | equivalent | חרישה כמשל לאישה, בסיפור של נישואין. |
| 25 | {na₄}šuba-⸢ke₄⸣ {na₄}šuba-ke₄ {na₄}šuba na-ur₁₁-ru | איש אבני־השׁוּבָּה, איש אבני־השׁוּבָּה – אבני־שׁוּבָּה אכן חורש; | `לוּלֵא חֲרַשְׁתֶּם בְּעֶגְלָתִי לֹא מְצָאתֶם חִידָתִי` (שופטים יד:יח) | divergence | שמשון אומר זאת בכעס, על אחרים שחרשו בשלו; כאן האהוב הוא החורש, והאישה גאה בו. מוטיב משותף: החריש והמשגל הם דימוי אחד בשירה השומרית (שיר P, `מי יחרוש?` על הערווה). |
| 29 | PI-na-ni ⸢ur₃⸣-ra la₂-la₂-a ur₃-ra ⸢mu⸣-na-ab-la₂-[la₂] | אל … שלו, הנתלית על הגג – על הגג לה הוא תולה ותולה; | `כִּי בְּחַלּוֹן בֵּיתִי בְּעַד אֶשְׁנַבִּי נִשְׁקָפְתִּי` (משלי ז:ו) | equivalent | אישה במקום גבוה, מביטה אל החוץ; מוטיב משותף (האישה שבחלון). אותו פועל, *la₂*, משמש פעמיים: היא נתלית, הוא תולה. |
| 34 | {na₄}šuba-[na] ⸢{na₄}šuba⸣ tur-tur-bi ši-pa-aĝ₂-me de₃-a | מאבני־השׁוּבָּה שלו – אבני־השׁוּבָּה הקטנות – על גרגרותינו תהיינה! | `בְּאַחַד עֲנָק מִצַּוְּרֹנָיִךְ` (שיר השירים ד:ט) | equivalent | ענק הצוואר כמשיכה; מוטיב משותף. |
| 43 | ma-ab-du₃-da-a-ĝa₂ ma-ab-du₃-da-a-ĝa₂ sun₄-a-ni {na₄}za-gin₃-na (gloss: ba-a-ni-i) | אשר יבנה לי – שלי, אשר יבנה לי – שלי – זְקָנוֹ של ספיר הוא! | `מֵעָיו עֶשֶׁת שֵׁן מְעֻלֶּפֶת סַפִּירִים` (שיר השירים ה:יד) | equivalent | גוף האהוב כפסל עם ספיר (כמו שיר B 32); מוטיב משותף. |

### Parallels index (DIJ)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 14 | igi mu-un-na-ḫur giri₁₇ mu-un-⸢na⸣-[ḫur] | את העין שרטה לו, את האף [שרטה] לו; | `וְשֶׂרֶט לָנֶפֶשׁ לֹא תִתְּנוּ בִּבְשַׂרְכֶם` (ויקרא יט:כח); `לֹא תִתְגֹּדְדוּ וְלֹא תָשִׂימוּ קָרְחָה בֵּין עֵינֵיכֶם לָמֵת` (דברים יד:א); `וְלֹא יִסְפְּדוּ לָהֶם וְלֹא יִתְגֹּדַד` (ירמיהו טז:ו) | divergence | השריטה על המת, אותו מעשה: התורה אוסרת מה שהשיר משבח. ובכל זאת נזכר המנהג בישראל: . מנהג משותף, והמחלוקת עליו. |
| 17 | sukkal lu₂ e₂-gal-la-ta e₃-a ki-sikil-e en₃(gloss: en) mu-un-tar-re-«en» | את הווזיר, האיש היוצא מן ההיכל – העלמה שואלת; | `מְצָאוּנִי הַשֹּׁמְרִים הַסֹּבְבִים בָּעִיר: אֵת שֶׁאָהֲבָה נַפְשִׁי רְאִיתֶם` (שיר השירים ג:ג) | equivalent | אישה השואלת את אנשי העיר על אהובה; כאן אחות על אחיה. מוטיב משותף. |
| 26 | šir₃ dug₄-dug₄ unug{ki}-ga 7-me-eš | אומרי השיר של אוּרוּךְ – שבעה הם; | `וְאֵלֶּה הַמְשֹׁרְרִים רָאשֵׁי אָבוֹת` (דברי הימים א ט:לג) | equivalent | חבורת זמרים קבועה של מקדש, הנמנית במספר ובשם; מוטיב כללי של מקדשים. |
| 27 | zabalam{ki} ad ša₄-ša₄ 50-me-eš | נוהי־הקול של זַבַּלַם – חמישים הם; | `וּמִסְפֵּד אֶל יוֹדְעֵי נֶהִי` (עמוס ה:טז); `וְקִרְאוּ לַמְקוֹנְנוֹת וּתְבוֹאֶינָה` (ירמיהו ט:טז) | equivalent | נוהים שזה מקצועם; מנהג משותף. |
| 28 | e-ne-ne an-na mul zu-me-eš ki ḫar-ra-an zu-me-eš | הם – בשמים כוכבים יודעים הם, בארץ אורח יודעים הם; | `הֲיָדַעְתָּ חֻקּוֹת שָׁמָיִם; אִם-תָּשִׂים מִשְׁטָרוֹ בָאָרֶץ` (איוב לח:לג) | equivalent | ידיעת השמים והארץ כחכמה עליונה; שם שאלה שאדם אינו יכול להשיב עליה בחיוב. מוטיב משותף. |
| 35 | me-e-de₃ šir₃ ⸢im-zi⸣-zi-de₃ šir₃? [im-ĝa₂]-⸢ĝa₂⸣-ze₂-en | "אנחנו – שיר מרימים; אתם – שיר? מניחים!" | `וַיֹּאמְרוּ כָל הַשָּׁרִים וְהַשָּׁרוֹת בְּקִינוֹתֵיהֶם עַל יֹאשִׁיָּהוּ עַד הַיּוֹם וַיִּתְּנוּם לְחֹק עַל יִשְׂרָאֵל` (דברי הימים ב לה:כה) | equivalent | ייסודה של קינה קבועה על מלך שמת, בפי שרים ושרות. מוטיב משותף; וראו גם הנשים המבכות את התמוז, הוא דומוזי (יחזקאל ח:יד). |

### Parallels index (DIO)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 6 | ⸢za⸣-pa-aĝ₂ u₃-mu-un-e gub-ba-ĝu₁₀-ne | *לקול* האדון בעומדי, | `קוֹל דּוֹדִי הִנֵּה זֶה בָּא` (שיר השירים ב:ח) | equivalent | האישה הנעצרת לקול; מוטיב משותף. |
| 12 | ama-za NE.KA {ĝiš}ĝeštin? ḫe₂-me-en | לאמך … גפן? תהיה! | `אֶשְׁתְּךָ כְּגֶפֶן פֹּרִיָּה בְּיַרְכְּתֵי בֵיתֶךָ` (תהלים קכח:ג) | equivalent | הגפן בברכת בית ובנים; שם האישה, כאן הבן. מוטיב משותף. |

### Parallels index (DIP)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| A23 | {d}dumu-zid nam-diĝir kalam-ma-še₃ mu-pad₃ | את דּוּמוּזִי – לאלוהות הארץ – בחרתי; | `הֲרִימוֹתִי בָחוּר מֵעָם` (תהלים פט:כ) | equivalent | המלך נבחר בידי האל מתוך העם |
| A23 | {d}dumu-zid nam-diĝir kalam-ma-še₃ mu-pad₃ | את דּוּמוּזִי – לאלוהות הארץ – בחרתי; | `הֲרִימוֹתִי בָחוּר מֵעָם` (תהלים פט:כ) | divergence | שם הבחירה היא למלך ולעבד האל, כאן לאלוהות. מוטיב משותף. |
| A28 | a mu-ši-tu₅ na-ma mu-ši-su-ub | במים לקראתו רחצתי, בבורית לקראתו שפשפתי; | `וְרָחַצְתְּ וָסַכְתְּ וְשַׂמְתְּ שִׂמְלֹתִַךְ` (רות ג:ג) | equivalent | הרחצה והלבוש לפני הפגישה; מוטיב משותף. |
| B21 | ud-sakar gibil-gin₇ ḫi-li ⸢gur₃⸣-[ru-ĝu₁₀] | כסהר החדש – טעונת החן שלי; | `שָׁרְרֵךְ אַגַּן הַסַּהַר` (שיר השירים ז:ג) | equivalent | גוף האישה מתואר בצורת הסהר, ומיד אחריו תבואה (שם ערימת חיטים, כאן שדה); מוטיב משותף. |
| B26 | ki-sikil-ĝen a-ba-a ur₁₁-ru-a-bi | עלמה אני – מי חורשהּ? | `לוּלֵא חֲרַשְׁתֶּם בְּעֶגְלָתִי` (שופטים יד:יח) | equivalent | החרישה כדימוי לאישה בפי חתן |
| B26 | ki-sikil-ĝen a-ba-a ur₁₁-ru-a-bi | עלמה אני – מי חורשהּ? | `לוּלֵא חֲרַשְׁתֶּם בְּעֶגְלָתִי` (שופטים יד:יח) | divergence | אצל שמשון גבר מתלונן על אחרים, וכאן האישה עצמה שואלת מי יחרוש. מוטיב משותף של חברות איכרים. |
| C10 | gu mu-un-da-zig₃ še mu-un-da-zig₃ | הפשתה קמה עמה, השעורה קמה עמה; | `יְהִי פִסַּת-בַּר בָּאָרֶץ` (תהלים עב:טז) | equivalent | התבואה העולה עם המלך |
| C10 | gu mu-un-da-zig₃ še mu-un-da-zig₃ | הפשתה קמה עמה, השעורה קמה עמה; | `יְהִי פִסַּת-בַּר בָּאָרֶץ` (תהלים עב:טז) | divergence | שם מתוך צדק המלך וברכת האל, כאן מתוך קימת האֵלה מחיק המלך. מוטיב משותף. |
| C11 | ⸢edin⸣ {ĝiš}kiri₆ giri₁₇-zal-gin₇ mu-un-da-ab-si | הערבה – כגן חדווה – עמה נמלאה; | `וַיָּשֶׂם מִדְבָּרָהּ כְּעֵדֶן וְעַרְבָתָהּ כְּגַן יְהוָה` (ישעיהו נא:ג) | equivalent | הערבה הנעשית גן, ושמחה בצדה; מוטיב משותף. |
| C19 | mu-ud-na-ĝu₁₀ me-e ga de₃-e-da-⸢na₈⸣-[na₈] | בן־זוגי, אני – חלב עמך אשתה! | `שָׁתִיתִי יֵינִי עִם חֲלָבִי` (שיר השירים ה:א) | equivalent | שתיית החלב כסעודת האוהבים; שם הוא שותה, כאן היא מבקשת לשתות עמו. מוטיב משותף. |
| C24 | {d}dumu-zid ga am-si-ḫar-ra-⸢an⸣-[na …] | דּוּמוּזִי, חלב גמלים […] | `גְּמַלִּים מֵינִיקוֹת וּבְנֵיהֶם שְׁלֹשִׁים` (בראשית לב:טז) | equivalent | גם רכוש הרועה יעקב כולל נאקות חולבות; מוטיב משותף של חיי הרועים. |
| C46 | nam-til₃ ud su₃-ra₂-aš du₅-mu-ra-ab-ze₂-eĝ₃ | "חיים לימים ארוכים – אתן לך! | `חַיִּים שָׁאַל מִמְּךָ נָתַתָּה לּוֹ אֹרֶךְ יָמִים עוֹלָם וָעֶד` (תהלים כא:ה) | equivalent | מתנת האל למלך: חיים, באורך ימים, באותו פועל "נתן"; מוטיב משותף של ברכת המלך במזרח הקדום. |

### Parallels index (DIR)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3 | [{lu₂}ki-sikil] kun-sig₃ taraḫ X ⸢lu?⸣-lim X lu-lim-ma | [עלמה], רעמת יעל, … אייל?, … אייל; | `שַׂעְרֵךְ כְּעֵדֶר הָעִזִּים` (שיר השירים ד:א) | equivalent | השיער מתואר בחיות ההר; מוטיב משותף. |
| 5 | ⸢{lu₂}⸣ki-sikil še-zar-maš-gin₇ gun₃-⸢a⸣ lugal-ra tum₂-ma | עלמה, מנומרת כערימת אלומות, יאה למלך; | `בִּטְנֵךְ עֲרֵמַת חִטִּים` (שיר השירים ז:ג) | equivalent | האישה כערימת תבואה; מוטיב משותף. |
| 12 | u₅ ze₂?-ba u₅? ze₂?-ba X X X ir?-⸢si?⸣-im ze₂-ba-ĝen | שמן טוב?, שמן טוב? … ריח טוב – אני; | `לְרֵיחַ שְׁמָנֶיךָ טוֹבִים שֶׁמֶן תּוּרַק שְׁמֶךָ` (שיר השירים א:ג) | equivalent | האדם הוא עצמו שמן, וריחו טוב; שם היא אומרת זאת עליו, כאן היא על עצמה. מוטיב משותף. |
| 20 | mu-ti-in-e ga-⸢ĝu₁₀⸣ ga-ga-ĝu₁₀ di-di du₅-mu-u₅-zu | אל הגבר – חלבי, *חלב־חלבי* – ללכת אדע! | `הַגִּידָה לִּי שֶׁאָהֲבָה נַפְשִׁי אֵיכָה תִרְעֶה אֵיכָה תַּרְבִּיץ בַּצָּהֳרָיִם` (שיר השירים א:ז); `אִם לֹא תֵדְעִי לָךְ` (שיר השירים א:ח) | equivalent | אישה מבקשת לדעת את הדרך אל הרועה, אל מקום המרעה, אל מקום הצל; התשובה שם: , באותו פועל. מוטיב משותף, מן הקרובים שבכל השירים. |
| 27 | amaš kug-ga amaš mu-ti-in-na-ĝa₂-še₃ di-di du₅-mu-u₅-zu | אל הדיר הטהור, דיר הגבר שלי – ללכת אדע! | `צְאִי לָךְ בְּעִקְבֵי הַצֹּאן` (שיר השירים א:ח) | equivalent | סוף הדרך הוא מקום הצאן; מוטיב משותף. |

### Parallels index (DIT)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 11 | nunuz dur₂-ra in-pad₃-de₃ dur₂-ra-na mu-un-ĝa₂-ĝa₂ | את חרוזי־הישבן היא בוחרת – על ישבנה היא שָׂמָה; | `וָאֶתֵּן נֶזֶם עַל אַפֵּךְ וַעֲגִילִים עַל אָזְנָיִךְ; וַעֲטֶרֶת תִּפְאֶרֶת בְּרֹאשֵׁךְ` (יחזקאל טז:יב) | equivalent | אותה מסגרת בדיוק, "תכשיט – על – אבר", לאישה המוכנה לנישואין, ושם גם אף (18), אוזן (15–16), ראש (12). |
| 11 | nunuz dur₂-ra in-pad₃-de₃ dur₂-ra-na mu-un-ĝa₂-ĝa₂ | את חרוזי־הישבן היא בוחרת – על ישבנה היא שָׂמָה; | `וָאֶתֵּן נֶזֶם עַל אַפֵּךְ וַעֲגִילִים עַל אָזְנָיִךְ; וַעֲטֶרֶת תִּפְאֶרֶת בְּרֹאשֵׁךְ` (יחזקאל טז:יב) | divergence | ביחזקאל האל נותן ושם, והיא מקבלת; כאן היא הבוחרת והיא השמה. ראו גם הסרת התכשיטים בשערים בירידת אִינַנָּה. מוטיב משותף. |
| 15 | kug-sig₁₇ ĝeštug₂-ĝeštug₂ sal-la in-pad₃-de₃ ĝeštug₂-na(gloss: ĝeš-du-X) mu-un-ĝa₂-ĝa₂ | את זהב־האוזניים הדק היא בוחרת – על אוזניה היא שָׂמָה; | `פָּרְקוּ נִזְמֵי הַזָּהָב אֲשֶׁר בְּאָזְנֵי נְשֵׁיכֶם` (שמות לב:ב) | equivalent | זהב האוזן; מוטיב משותף. |
| 20 | tum₁₂-šu-gur₄ sag₉-ga in-pad₃-de₃ en₃-dur-ra-na mu-un-ĝa₂-ĝa₂ | את *טבעת־היונה* הנאה היא בוחרת – על טבורה היא שָׂמָה; | `שָׁרְרֵךְ אַגַּן הַסַּהַר אַל יֶחְסַר הַמָּזֶג` (שיר השירים ז:ג) | equivalent | הטבור כמקום של כלי עגול; מוטיב משותף. |
| 21 | pu₂ lal₃ a dug₃-ga in-pad₃-de₃ ib₂-ib₂-a-ni mu-un-ĝa₂-ĝa₂ | את באר הדבש, המים הטובים, היא בוחרת – על מותניה היא שָׂמָה; | `מַעְיַן גַּנִּים בְּאֵר מַיִם חַיִּים` (שיר השירים ד:טו) | equivalent | האישה כבאר של מים טובים; מוטיב משותף. |
| 22 | {na₄}ĝiš-nu₁₁-gal zalag-ga in-pad₃-de₃ ḫaš₄-na mu-un-ĝa₂-ĝa₂ | את הבהט המאיר היא בוחרת – על ירכה היא שָׂמָה; | `שׁוֹקָיו עַמּוּדֵי שֵׁשׁ` (שיר השירים ה:טו) | equivalent | רגל ואבן לבנה; שם גוף הגבר, כאן גוף האישה. מוטיב משותף. |
| 24 | ḪUB₂-ḪUB₂-be₂(gloss: {kuš}e-sir₂) du₇-a in-pad₃-de₃ me-ri-si-na mu-un-ĝa₂-ĝa₂ | את הנעליים הראויות היא בוחרת – על אצבעות רגליה היא שָׂמָה. | `מַה יָּפוּ פְעָמַיִךְ בַּנְּעָלִים בַּת נָדִיב; חַמּוּקֵי יְרֵכַיִךְ כְּמוֹ חֲלָאִים מַעֲשֵׂה יְדֵי אָמָּן` (שיר השירים ז:ב) | equivalent | נעליים, ירכיים, תכשיט: אותם אברים, מן הרגל ומעלה. מוטיב משותף. |
| 30 | {ĝiš}ig {na₄}za-gin₃-na ĝi₆-par₄-ra gub-ba en gaba-na mu-ri | אצל דלת הספיר, העומדת בַּגִּיפָּר – האדון – פגש אותה; | `וְאִם דֶּלֶת הִיא נָצוּר עָלֶיהָ לוּחַ אָרֶז` (שיר השירים ח:ט) | equivalent | הדלת כמקום הפגישה של אוהבים, ובחומר יקר; מוטיב משותף. |
| 40 | ĝiš-nu₂ gi₄-rin-na-ĝu₁₀ de₃-ma-ab-gub-bu-ne(!) | את מיטת־הפרחים שלי יעמידו לי! | `הִנְּךָ יָפֶה דוֹדִי אַף נָעִים אַף עַרְשֵׂנוּ רַעֲנָנָה` (שיר השירים א:טז) | equivalent | מיטה של ירק; מוטיב משותף. |
| 45 | ša-ba-ni ša₃-ab-ĝu₁₀-ta de₃-ĝa₂-da-ma-ma-ne | את לבו עם לבי יָשִׂימוּ! | `שִׂימֵנִי כַחוֹתָם עַל לִבֶּךָ` (שיר השירים ח:ו) | equivalent | אותו פועל, "לשים", לב ויד/זרוע; מוטיב משותף. |
| 46 | šu ⸢saĝ⸣-še₃ ⸢ma⸣-al-la-na u₃ ku-bi ze₂-ba an-ga | בהיות היד אל הראש – השינה ההיא טובה אף היא; | `שְׂמֹאלוֹ תַּחַת לְרֹאשִׁי וִימִינוֹ תְּחַבְּקֵנִי` (שיר השירים ב:ו) | equivalent | היד אצל הראש במשכב; מוטיב משותף (ראו גם שיר B 22). |

### Parallels index (DIW)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 8 | [u₂-ĝu₁₀] ⸢{ĝiš}⸣deḫi₃-ĝu₁₀ udu-ĝu₁₀ ḫa-⸢ma⸣-[gu₇-e] | [עשבי], *השמיר* שלי – צאני [יאכל] לי! | `דּוֹדִי לִי וַאֲנִי לוֹ הָרֹעֶה בַּשּׁוֹשַׁנִּים` (שיר השירים ב:טז) | equivalent | הרועה שמרעהו הוא האהובה. |
| 8 | [u₂-ĝu₁₀] ⸢{ĝiš}⸣deḫi₃-ĝu₁₀ udu-ĝu₁₀ ḫa-⸢ma⸣-[gu₇-e] | [עשבי], *השמיר* שלי – צאני [יאכל] לי! | `דּוֹדִי לִי וַאֲנִי לוֹ הָרֹעֶה בַּשּׁוֹשַׁנִּים` (שיר השירים ב:טז) | divergence | שם רעייה אחת בשושנים; כאן קטלוג שלם של צמחי מרעה, רובם פשוטים וקוצניים, ולא פרח אחד. מוטיב משותף. |
| 13 | ⸢nu⸣-siki il₂-il₂-ĝu₁₀ nu-mu-un-su da-ri-ĝu₁₀ | נושא היתומים – שלי – תומך האלמנות – שלי – | `יָתוֹם וְאַלְמָנָה יְעוֹדֵד` (תהלים קמו:ט) | equivalent | הצמד יתום ואלמנה; במקרא שבח של האל, בשׁוּמֶר של המלך (חוקי אוּר־נַמָּה) ושל האל. מוטיב משותף. |
| 16 | u₂-ĝu₁₀ ukuš₂-ti-ki-il-ĝu₁₀ udu-ĝu₁₀ ḫa-ma-gu₇-e | עשבי, *קישוא־הטִיכִּיל* שלי – צאני יאכל לי! | `וַיְלַקֵּט מִמֶּנּוּ פַּקֻּעֹת שָׂדֶה מְלֹא בִגְדוֹ` (מלכים ב ד:לט) | equivalent | הפקועה, אם זה הצמח: מאכל בר מר, הנלקט בשדה. מוטיב כללי. |
| 21 | {ĝiš}kiri₆ {ĝiš}ḫašḫur-a ul gur₃-ru-ĝu₁₀ | גן התפוחים טעון־הצהלה שלי – | `רַפְּדוּנִי בַּתַּפּוּחִים: כִּי חוֹלַת אַהֲבָה אָנִי` (שיר השירים ב:ה) | equivalent | התפוח כעץ האהבה; מוטיב משותף. |
| 33 | ⸢en⸣-te-en nu-zu e₂-me-eš nu-zu-ĝu₁₀ | אשר חורף לא ידע, אשר קיץ לא ידע – שלי – | `כִּי הִנֵּה הַסְּתָו עָבָר; הַגֶּשֶׁם חָלַף הָלַךְ לוֹ` (שיר השירים ב:יא) | equivalent | העונות בשיר האהבה |
| 33 | ⸢en⸣-te-en nu-zu e₂-me-eš nu-zu-ĝu₁₀ | אשר חורף לא ידע, אשר קיץ לא ידע – שלי – | `כִּי הִנֵּה הַסְּתָו עָבָר; הַגֶּשֶׁם חָלַף הָלַךְ לוֹ` (שיר השירים ב:יא) | divergence | שם האהבה מחכה לעונתה, כאן היא מחוץ לעונות. מוטיב משותף. |
| 39 | […] ⸢bi₂⸣-in-gi₄ ga lal₃ šu bi₂-in-gur | […] השיב; חלב ודבש *מרח* ביד. | `דְּבַשׁ וְחָלָב תַּחַת לְשׁוֹנֵךְ` (שיר השירים ד:יא) | equivalent | הצמד דבש וחלב באהבה; מוטיב משותף. |

### Parallels index (DIY)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 17 | ig-ta saĝ-kul | מן הדלת – את הבריח | `קַמְתִּי אֲנִי לִפְתֹּחַ לְדוֹדִי; וְיָדַי נָטְפוּ מוֹר וְאֶצְבְּעֹתַי מוֹר עֹבֵר עַל כַּפּוֹת הַמַּנְעוּל` (שיר השירים ה:ה) | equivalent | הדלת הנעולה, הלילה והאהוב בחוץ |
| 17 | ig-ta saĝ-kul | מן הדלת – את הבריח | `קַמְתִּי אֲנִי לִפְתֹּחַ לְדוֹדִי; וְיָדַי נָטְפוּ מוֹר וְאֶצְבְּעֹתַי מוֹר עֹבֵר עַל כַּפּוֹת הַמַּנְעוּל` (שיר השירים ה:ה) | divergence | שם היא קמה לפתוח והוא חמק, כאן מבטיחים לו מראש שייפתח. מוטיב משותף. |
| 30 | bad₃-si-me al-ĝal₂ bad₃-si-me gul-lu | מעקנו – ישנו, את מעקנו הרוס! | `אִם חוֹמָה הִיא נִבְנֶה עָלֶיהָ טִירַת כָּסֶף` (שיר השירים ח:ט); `אֲנִי חוֹמָה וְשָׁדַי כַּמִּגְדָּלוֹת` (שיר השירים ח:י) | equivalent | הנערה כחומה שאפשר לעבור או לבנות. |
| 30 | bad₃-si-me al-ĝal₂ bad₃-si-me gul-lu | מעקנו – ישנו, את מעקנו הרוס! | `אִם חוֹמָה הִיא נִבְנֶה עָלֶיהָ טִירַת כָּסֶף` (שיר השירים ח:ט); `אֲנִי חוֹמָה וְשָׁדַי כַּמִּגְדָּלוֹת` (שיר השירים ח:י) | divergence | האחים בשיר השירים בונים על החומה ונועלים את הדלת; הנערות כאן מבקשות שיהרוס. מוטיב משותף. |
| 32 | šu u₈-ub-dab₅-be₂-en ta-me mu-un-ĝal₂ | אם ביד תיתפס – מה יהיה לנו? | `מְצָאֻנִי הַשֹּׁמְרִים הַסֹּבְבִים בָּעִיר` (שיר השירים ה:ז) | equivalent | הסכנה שבפגישת הלילה: מי שתופסים בחוץ; שם נתפסת היא. מוטיב משותף. |
| 34 | suḫur-e du₇-ĝu₁₀ suḫur-e du₇-ĝu₁₀ | ראוי־הצמרת שלי, ראוי־הצמרת שלי! | `רֹאשׁוֹ כֶּתֶם פָּז; קְוֻצּוֹתָיו תַּלְתַּלִּים שְׁחֹרוֹת כָּעוֹרֵב` (שיר השירים ה:יא) | equivalent | השיר משבח את האהוב מראשו ומשערו, מפי אישה, וקהל של נערות שומע. הקרבה למבנה של שיר השירים ה:י–טז היא הגדולה בין שירי הקורפוס: שיער (34–44), זהב (45), שן (45), עיצוב של אמן (46–47). מוטיב משותף: שבח גוף הגבר כפסל; אין ראיה לתיווך. |
| 36 | mu-nim-mar-gin₇ suḫur-e du₇-ĝu₁₀ | כדקל – ראוי־הצמרת שלי! | `זֹאת קוֹמָתֵךְ דָּמְתָה לְתָמָר` (שיר השירים ז:ח) | equivalent | העץ הגבוה כדימוי לגוף |
| 36 | mu-nim-mar-gin₇ suḫur-e du₇-ĝu₁₀ | כדקל – ראוי־הצמרת שלי! | `זֹאת קוֹמָתֵךְ דָּמְתָה לְתָמָר` (שיר השירים ז:ח) | divergence | שם היא הדקל בקומתה, כאן הוא הדקל בצמרתו. מוטיב משותף. |
| 45 | dim₃ zu₂-ĝu₁₀ me-dim₂ kug-sig₁₇-ga-ĝu₁₀ | פסלון־השן שלי, מבנה־הזהב שלי, | `יָדָיו גְּלִילֵי זָהָב מְמֻלָּאִים בַּתַּרְשִׁישׁ; מֵעָיו עֶשֶׁת שֵׁן מְעֻלֶּפֶת סַפִּירִים` (שיר השירים ה:יד) | equivalent | שן, זהב וספיר (42) בגוף האהוב, אותם שלושה חומרים; מוטיב משותף (גם שיר B 31–32). |
| 46 | niĝ₂ nagar kug-zu dim₂-ma-ĝu₁₀ | הדבר אשר נגר חכם עיצב – שלי, | `חַמּוּקֵי יְרֵכַיִךְ כְּמוֹ חֲלָאִים מַעֲשֵׂה יְדֵי אָמָּן` (שיר השירים ז:ב) | equivalent | הגוף כמעשה ידי אמן; שם של האישה, כאן של הגבר. מוטיב משותף. |
| 49 | ka-ga₁₄-ni-gin₇ gal₄-⸢la⸣-[ni dug₃-ga-am₃] | כפיה – ערוותה [טובה היא]; | `כְּחוּט הַשָּׁנִי שִׂפְתוֹתַיִךְ וּמִדְבָּרֵךְ נָאוֶה` (שיר השירים ד:ג) | divergence | שבח הפה; שיר השירים מונה פה, צוואר ושדיים, ועובר לדימויים של גן; כאן נאמרת הערווה בשמה. מוטיב משותף, גבול אחר של אמירה. |
| 65 | il₂-la₂ du₅-la₂ ḫa-ra-ab-sa₂-sa₂-«en» | את הרמים ואת השפלים לך יישר!" | `כָּל גֶּיא יִנָּשֵׂא וְכָל הַר וְגִבְעָה יִשְׁפָּלוּ; וְהָיָה הֶעָקֹב לְמִישׁוֹר` (ישעיהו מ:ד) | equivalent | אל שמיישר דרך, הרמים והשפלים; בישעיהו לאל עצמו ולעמו, כאן לאהוב אחד שבא בלילה. מוטיב משותף: ברכת הדרך. |

### Parallels index (DIZ)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| B2 | mu-⸢ud-na⸣-ĝu₁₀ ⸢gu₂⸣-[da ĝa₂-la₂-e-en-de₃-en] | בן־זוגי, [נתחבק]! | `לְכָה נִרְוֶה דֹדִים עַד-הַבֹּקֶר; נִתְעַלְּסָה בָּאֳהָבִים` (משלי ז:יח) | equivalent | הזמנת אישה בגוף ראשון רבים |
| B2 | mu-⸢ud-na⸣-ĝu₁₀ ⸢gu₂⸣-[da ĝa₂-la₂-e-en-de₃-en] | בן־זוגי, [נתחבק]! | `לְכָה נִרְוֶה דֹדִים עַד-הַבֹּקֶר; נִתְעַלְּסָה בָּאֳהָבִים` (משלי ז:יח) | divergence | במשלי זו האישה הזרה, וכאן הכלה, בברכת הוריה. מוטיב משותף. |
| B13 | aga zid men kug saĝ-za ma-ra-ni-ma-al | כתר נאמן, עטרה טהורה – על ראשך לך שָׂם; | `בַּמֶּלֶךְ שְׁלֹמֹה בָּעֲטָרָה שֶׁעִטְּרָה לּוֹ אִמּוֹ בְּיוֹם חֲתֻנָּתוֹ` (שיר השירים ג:יא) | equivalent | חתן שהוא מלך, ועטרה על ראשו ביום חתונתו; שם מעטרת אם החתן, כאן אבי הכלה. מוטיב משותף, מן הקרובים בקורפוס. |
| B17 | mu-nu₂ gi-rin-ĝa₂-da ga-ba-e-nu₂-en-de₃-en | במיטת־הפרחים שלי נשכב! | `אַף עַרְשֵׂנוּ רַעֲנָנָה` (שיר השירים א:טז) | equivalent | מיטת ירק ופרחים; מוטיב משותף. |

### Parallels index (DIB1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 7 | ga-ša-an an-na ga-ša-an ki-a-ra(!) | אל גבירת השמים, גבירת הארץ, | `לִמְלֶכֶת הַשָּׁמַיִם` (ירמיהו מד:יז) | equivalent | התואר שבו נקראה האֵלה הזאת ביהודה, אלף שנה ויותר אחרי השיר. בשומרית *nin* / *ga-ša-an* היא "גבירה", ולא "מלכה" (*lugal* הוא תמיד "מלך"); "מלכה" באה מתרגומה האכדי. מגע היסטורי אפשרי בין הפולחנים. |
| 40 | ba-ši-in-u₅ X ĝiš mi-ni-in-⸢du⸣ | רכב עליה, … בָּעַל אותה. | `וְהִנֵּה הָעַתֻּדִים הָעֹלִים עַל הַצֹּאן` (בראשית לא:י) | equivalent | הרועה רואה את הזדווגות הצאן, ולמראה יש משמעות: שם רכוש, כאן מה שהאח מלמד. מוטיב משותף של חיי הרועים. |
| 55 | ĝar-ra šeš-ĝu₁₀ su-lum ma-ra e-ne bad ba-u₅ | "לי?, אחי – בוז מרוח; *שעשוע פתוח – רכב*! | `אַל אָחִי אַל תְּעַנֵּנִי` (שמואל ב יג:יב) | divergence | גם שם אחות עונה לאחיה ופותחת ב"אחי"; אבל שם ברור מה הוא דורש ומה היא אומרת, וכאן מלות התשובה אינן מובנות. מוטיב משותף לכל היותר. |

### Parallels index (DIC1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| A12 | [i₃] saĝ ⸢ga⸣ saĝ mi₂ ⸢de₃-ĝa₂-ab⸣-be₂ (gloss: li-ka-an-ni-a-am) | [שמן] ראש, חלב ראש – יטפח לי! | `קַח לְךָ בְּשָׂמִים רֹאשׁ` (שמות ל:כג); `רָאשֵׁי בְשָׂמִים` (שיר השירים ד:יד) | equivalent | "ראש" אחרי שם החומר, במובן הטוב שבו: אותו ניב בשתי הלשונות. גם . |
| A31 | [e₂] ĝal₂-lu nin-ĝu₁₀ e₂ [ĝal₂-lu] | "פתחי את [הבית], גבירתי, [פתחי] את הבית! | `פִּתְחִי לִי אֲחֹתִי רַעְיָתִי` (שיר השירים ה:ב) | equivalent | האהוב בפתח, אותו ציווי |
| A31 | [e₂] ĝal₂-lu nin-ĝu₁₀ e₂ [ĝal₂-lu] | "פתחי את [הבית], גבירתי, [פתחי] את הבית! | `פִּתְחִי לִי אֲחֹתִי רַעְיָתִי` (שיר השירים ה:ב) | divergence | שם הוא בא בלילה ובסתר, וכשהיא פותחת הוא איננו; כאן הוא בא ביום מתנותיו, והיא תצא אליו (B20). מוטיב משותף. |
| B7 | i-⸢gi₄⸣-in-zu₇ a-a-zu na-⸢nam⸣ | כאילו אביך אכן הוא; | `עַל כֵּן יַעֲזָב אִישׁ אֶת אָבִיו וְאֶת אִמּוֹ` (בראשית ב:כד) | divergence | בשני המקומות הנישואין נמדדים באב ובאם; בבראשית האיש עוזב אותם, כאן האישה עוזבת, והבעל בא במקומם. מוטיב משותף. |
| B13 | a mu-un-tu₅ i₃ dug₃-ga mu-⸢un⸣-šeš₂ | במים רחצה, בשמן הטוב סָכָה; | `וְרָחַצְתְּ וָסַכְתְּ וְשַׂמְתְּ שִׂמְלֹתִַךְ` (רות ג:ג) | equivalent | רחצה, סיכה, לבוש, באותו סדר, ובפי אישה מבוגרת השולחת צעירה אל בעלה |
| B13 | a mu-un-tu₅ i₃ dug₃-ga mu-⸢un⸣-šeš₂ | במים רחצה, בשמן הטוב סָכָה; | `וְרָחַצְתְּ וָסַכְתְּ וְשַׂמְתְּ שִׂמְלֹתִַךְ` (רות ג:ג) | divergence | אצל אִינַנָּה הוא בפתח ביתה, ורות הולכת אליו. מוטיב משותף. |
| B19 | {d}dumu-zid-de₃ {ĝiš}ig im-ma-ni-in-us₂ (gloss: ip te X X) | דּוּמוּזִי – את הדלת דחף; | `דּוֹדִי שָׁלַח יָדוֹ מִן הַחֹר` (שיר השירים ה:ד) | divergence | שניהם שולחים יד אל הדלת הסגורה; שם היא נשארת סגורה עד שהיא קמה, כאן הדלת נפתחת. מוטיב משותף. |
| B20 | e₂-e iti₆-gin₇ im-ma-na-ra-e₃ (gloss: iš X X X) | מן הבית – כאור הירח – אליו יצאה; | `מִי זֹאת הַנִּשְׁקָפָה כְּמוֹ שָׁחַר: יָפָה כַלְּבָנָה` (שיר השירים ו:י) | equivalent | האישה המופיעה כירח; מוטיב משותף. |
| C11 | e₂ diĝir-ĝa₂-še₃ mu-e?-tum₃-en | אל בית אֵלִי אביאך; | `הֱבִיאַנִי אֶל בֵּית הַיָּיִן` (שיר השירים ב:ד) | equivalent | האהוב מביא אותה אל "בית" |
| C11 | e₂ diĝir-ĝa₂-še₃ mu-e?-tum₃-en | אל בית אֵלִי אביאך; | `הֱבִיאַנִי אֶל בֵּית הַיָּיִן` (שיר השירים ב:ד) | divergence | שם בית משתה, כאן בית אל. מוטיב משותף. |
| D5 | [nam]-geme₂-ĝu₁₀-še₃ la-ba-e-de₃-ri | "להיות לי לאָמָה – לא הובלתיך! | `וְכִי יִמְכֹּר אִישׁ אֶת בִּתּוֹ לְאָמָה` (שמות כא:ז) | divergence | שני הטקסטים מכירים את הגבול בין אישה לאמה בבית הבעל, וקובעים אותו לפי מזון ובגד; שם חוק מגן על האמה, כאן בעל מבטיח שאשתו אינה אמה. מוטיב משותף. |
| D14 | nitalam-ĝu₁₀ tug₂ na-ma-TUKU₅-TUKU₅-an | בת־זוגי, בגד – אל תארגי לי! | `דָּרְשָׁה צֶמֶר וּפִשְׁתִּים; וַתַּעַשׂ בְּחֵפֶץ כַּפֶּיהָ` (משלי לא:יג) | divergence | שם הצמר והפשתים הם שבח האישה, כאן הפטור מהם הוא מעמדה. מוטיב משותף. |

### Parallels index (DID1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 28 | [X X ki]-⸢nu₂?⸣ mu-un-na-barag₂-ge ki-nu₂ mu-un-na-barag₂-ge | […] את המשכב? היא פורשת לו, את המשכב היא פורשת לו; | `מַרְבַדִּים רָבַדְתִּי עַרְשִׂי` (משלי ז:טז) | equivalent | אישה המציעה את משכבה לקראת גבר |
| 28 | [X X ki]-⸢nu₂?⸣ mu-un-na-barag₂-ge ki-nu₂ mu-un-na-barag₂-ge | […] את המשכב? היא פורשת לו, את המשכב היא פורשת לו; | `מַרְבַדִּים רָבַדְתִּי עַרְשִׂי` (משלי ז:טז) | divergence | שם פיתוי, כאן טקס של מלכות. מוטיב משותף. |
| 34 | kišib-la₂?(gloss: ki-še-eb-la₂) zid-da-na im-ma-an-dab₅ | בפרק ידו הימנית אחזה; | `אָחַזְתָּ בְּיַד-יְמִינִי` (תהלים עג:כג); `לִמְשִׁיחוֹ לְכוֹרֶשׁ אֲשֶׁר הֶחֱזַקְתִּי בִימִינוֹ` (ישעיהו מה:א) | equivalent | אחיזה ביד ימין והולכה אל לפני האל; ובמלך: . שם האל אוחז, כאן וזירת האֵלה. מוטיב משותף. |
| 37 | lugal-e nitalam ki aĝ₂-zu ur₂ kug niĝ₂ dug₃-zu ud ḫa-ba-ni-ib-su₃-ud-de₃ | המלך, בן־זוגך האהוב – בחיקך הטהור, הדבר הטוב שלך – ימים שם יאריך! | `לְמַעַן יַאֲרִיךְ יָמִים עַל מַמְלַכְתּוֹ` (דברים יז:כ) | equivalent | "להאריך ימים" כשכרו של מלך |
| 37 | lugal-e nitalam ki aĝ₂-zu ur₂ kug niĝ₂ dug₃-zu ud ḫa-ba-ni-ib-su₃-ud-de₃ | המלך, בן־זוגך האהוב – בחיקך הטהור, הדבר הטוב שלך – ימים שם יאריך! | `לְמַעַן יַאֲרִיךְ יָמִים עַל מַמְלַכְתּוֹ` (דברים יז:כ) | divergence | שם בזכות קריאת התורה, כאן בחיק האֵלה. מוטיב משותף. |
| 42 | {d}utu e₃-ta {d}utu šu₂-še₃ | מִצֵּאת אוּתוּ עד בוא אוּתוּ, | `מִמִּזְרַח-שֶׁמֶשׁ עַד-מְבוֹאוֹ` (תהלים קיג:ג) | equivalent | מקצה ממזרח עד קצה ממערב, לפי השמש; מוטיב משותף. |
| 44 | a-ab-ba igi-nim-ta a-ab-ba sig-še₃ | מן הים העליון עד הים התחתון, | `וְיֵרְדְּ מִיָּם עַד-יָם` (תהלים עב:ח) | equivalent | גבולות השלטון בברכת המלך: אותה נוסחה, מים עד ים. לשון מלכים משותפת למזרח הקדום. |
| 47 | saĝ gig₂ dur₂-ru-na-bi nam-sipad-bi ḫe₂-ak-e | שחורי הראש היושבים – את רוֹעוּתם יעשה! | `לִרְעוֹת בְּיַעֲקֹב עַמּוֹ` (תהלים עח:עא) | equivalent | המלך כרועה העם, הלקוח מן הצאן; מוטיב משותף. |
| 50 | gu ḫe₂-en-da-ĝal₂ še ḫe₂-en-da-ĝal₂ | פשתה עמו תהיה! שעורה עמו תהיה! | `יְהִי פִסַּת-בַּר בָּאָרֶץ` (תהלים עב:טז) | equivalent | תבואה בארץ כחלק מברכת המלך, אחרי "מים עד ים" (44); אותו סדר. לשון משותפת לברכות מלכים. |
| 70 | mu-⸢gi₁₇⸣-[ib] [gu₂-da mu-un]-da-la₂ | את הַנּוּגִיג [חיבק]. | `שְׂמֹאלוֹ תַּחַת לְרֹאשִׁי וִימִינוֹ תְּחַבְּקֵנִי` (שיר השירים ב:ו) | equivalent | מוטיב משותף. |

### Parallels index (ENK)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 12 | nin₉-ĝu₁₀ ḫe₂-tuku-tuku su₈-ba-de₃ | "אחותי, לרועה תינשאי! | `אָחוֹת לָנוּ קְטַנָּה וְשָׁדַיִם אֵין לָהּ; מַה נַּעֲשֶׂה לַאֲחֹתֵנוּ בַּיּוֹם שֶׁיְּדֻבַּר בָּהּ` (שיר השירים ח:ח) | equivalent | האח מדבר בנישואי אחותו (גם בראשית כד:נה); מוטיב משותף. |
| 44 | engar-ra u₈ gig₂-ĝu₁₀ ĝe₂₆-e ga-mu-na-ši-ib-šum₂ | לאיכר – את רחלי השחורה – אני אתן לו תמורתו. | `וַיָּבֵא קַיִן מִפְּרִי הָאֲדָמָה מִנְחָה לַיהוָה` (בראשית ד:ג); `וְהֶבֶל הֵבִיא גַם הוּא מִבְּכֹרוֹת צֹאנוֹ וּמֵחֶלְבֵהֶן; וַיִּשַׁע יְהוָה אֶל הֶבֶל וְאֶל מִנְחָתוֹ` (בראשית ד:ד) | divergence | תבואת האדמה מול הצאן ושומנו, זה כנגד זה. בבראשית שניהם מביאים לאל והאל בוחר, בלי לנמק; כאן הרועה מודד את שתי המלאכות זו בזו, והבוחרת היא אישה. הסוף שונה לגמרי (ראו 74–87). מוטיב משותף, לא מקור. |
| 73 | su₈-ba {d}dumu-zid-de₃ edin-a-na du₁₄ mu-un-di-ni-ib-mu₂-mu₂ | הרועה דּוּמוּזִי – בערבתו – ריב מצמיח עמו. | `וַיְהִי בִּהְיוֹתָם בַּשָּׂדֶה וַיָּקָם קַיִן אֶל הֶבֶל אָחִיו וַיַּהַרְגֵהוּ` (בראשית ד:ח) | divergence | שניהם נפגשים בחוץ, והתוקף קם על השני. שם התוקף הוא עובד האדמה, והסוף דם; כאן התוקף הוא הרועה, והמותקף אינו משיב. מוטיב משותף. |
| 84 | gig ga-mu-ra-de₆ gu₂ ga-mu-ra-de₆ | "חיטה אביא לך, קטניות אביא לך, | `וַיָּבֵא קַיִן מִפְּרִי הָאֲדָמָה מִנְחָה לַיהוָה` (בראשית ד:ג); `וְאֶל קַיִן וְאֶל מִנְחָתוֹ לֹא שָׁעָה; וַיִּחַר לְקַיִן מְאֹד וַיִּפְּלוּ פָּנָיו` (בראשית ד:ה) | divergence | גם כאן עובד האדמה מביא מפריה, אבל אחרי שלא נבחר, כמתנה של רֵעַ לחתונה, ובלי כעס. אותן דמויות, סיפור הפוך; מוטיב משותף, לא מקור. |

### Parallels index (BAL)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 25 | amaš kug-ge i₃ ki ḫa-ra-sud-e | הדיר הטהור – שמן על הארץ לך יזה! | `בִּרְחֹץ הֲלִיכַי בְּחֵמָה; וְצוּר יָצוּק עִמָּדִי פַּלְגֵי-שָׁמֶן` (איוב כט:ו) | equivalent | חמאה ושמן על הארץ תחת הרגליים, כסימן לשפע של בעל צאן; מוטיב משותף. |
