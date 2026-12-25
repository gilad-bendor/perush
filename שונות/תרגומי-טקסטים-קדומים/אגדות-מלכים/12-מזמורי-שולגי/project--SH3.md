# Part SH3: Šulgi E and Šulgi X (translator B′; Round 9 run 2, 2026-12-18)

## Progress
- **Drafted:** all 221 entries of `annotated-SHE.rtl.md` (ETCSL 1–257; 69, 106–108, 124–148, 167–173 are not in the
  composite) and all 155 entries of `annotated-SHX.rtl.md` (1–160; 96–100 not in the composite); both Hebrew file
  headers (base, parsing, numbering, signs, comparisons, tags, two paragraphs on the text, reserved words, names);
  11 + 7 `## ` section headings; `translation--intro-SHE.rtl.md`, `translation--intro-SHX.rtl.md`.
- **Read before drafting:** the brief, renderings §14 (§14.7 whole), the canon's renderings, SA's `>` lines, SH1/SH2
  proposals, SHB's header and the SHB–SHD headings and key lines; both bases whole (`lines`), `rel` for every range
  (exact copies: SHE 6 = SHB 154, 33 = SHB 185, 52 = SHB 319 (end), 86 = SHB 18; SHX 4 = 92 = SHD 377, 46 = canon EB 53,
  81 = 133, 160 = SHB 385), `lexmap SHB SHC SHD`; precedents grepped across the corpora for every new word.
- **Review passes:** (a) fidelity – every `>` line against the transliteration: SHE 212 *ba-gi₄-me-en* is intransitive
  (`שב אני`, was `משיב`), 222 an added `(על)` removed, 237 the *mi₂ … dug₄* segmentation; SHX 93 a quote mark that
  never closes (the speech is lost) removed, 117 *dug₄* ḫamṭu `התפעל` (was present), 137 *-ĝa₂* "my" (`הַ־מֶה שלי`:
  Nanna's, not the king's); (b) consistency – `lexmap SHE SHX`, the formulas and the first-occurrence vocalization
  (SHE 12, 176, 243, 244, 250 and SHX 126, 132, 141 un-vocalized; SHX 72 Enlil vocalized at its first occurrence;
  SHX 143–144 *ki-bi-še₃* `אל מקומו` as SHE 19); (c) Hebrew aloud – SHE 248 (gate rewrite, below), SHX 113, 159.
- **Checks:** `ur3_tools.py verify SHE` – 221 entries, OK; `verify SHX` – 155 entries, OK (0 problems).
  `check_bible_quotes.py` on both annotated files, both intros and this file – 0 problems (every verse printed first).

### Parallels index (SH3)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| SHE 8 | ĝidru ma-ni-in-šum₂ | שרביט לי נתן | בראשית מט:י | [equivalent] | The sceptre given from above as the sign of kingship; a shared motif. |
| SHE 31 | nam-dub-sar-ra niĝ₂ galam-galam-ma-ba šu tam-tam-ma-ĝa₂ | על הסופרוּת – בדבריה המחוכמים והמחוכמים – ידי הבוררת ובוררת | מלכים א ה:יב | [equivalent] | The wise king as the subject (and patron) of songs. |
| SHE 32 | ud-sakar mu₂-mu₂ šudum niĝ₂-šid-de₃ ĝal₂ ba-ab-taka₄-a-ĝa₂ | את הסהר הצומח וצומח, את החשבון והמניין – פתחתי | תהלים קד:יט | [equivalent] | The moon as the reckoner of time; for Šulgi the calendar is royal knowledge. |
| SHE 41 | iri nam ku₅-ra₂-ni šeg₁₂-bi nu-il₂-i-da | העיר אשר ארר, את לבניה לא ירימו | דברים יג:יז | [equivalent] | The cursed city that will not be rebuilt. |
| SHE 42 | niĝ₂-gig-saḫar-ra | מחלת־העפר | שמואל ב ג:כט | [equivalent] | The skin disease as a curse; rendered literally, not `צרעת` (echo control). |
| SHE 57 | ĝeštug₂-ge nu-dib-be₂ ka-ta nu-šub-bu-de₃ | שלא יעבור מן הבינה, שמן הפה לא ייפול | דברים לא:כא; יהושע א:ח | [equivalent] | The text kept in the mouth across generations. |
| SHE 63 | lu₂ ĝe₂₆-gin₇ | איש כמוני | דברים יח:טו | [divergence] | "One like me" as the future heir of the text: a king, not a prophet. |
| SHE 74–81 | tukum-bi en₃-du-ĝu₁₀ mu-ĝu₁₀ um-ta-ĝa₂-ar | אם את זמרותיי – את שמי ממנו יסיר | דברים כט:יט | [equivalent] | The erasure of a name as the gravest offence and its curse. |
| SHE 85 | še na-ni-ib-dim₂-e | שעורה אַל יעצב | דברים כח:לח | [equivalent] | The barren field in the covenant and inscription curses. |
| SHE 96 | niĝ₂ 2 giĝ₄ … 1 sila₃ še ḫe₂-sam₂-e | בדבר של 2 שקלים – בעירו – 1 סִילָה שעורה יקנה | מלכים ב ו:כה; מלכים ב ז:א | [equivalent] | Famine told by the price of food – about 600 times the Ur III price. |
| SHE 155 | nar gal nu-banda₃ nam-nar-ra | הזמר הגדול, ממונה הזמרוּת | מלכים א ה:יב | [equivalent] | The king as musician (David's tradition too). |
| SHE 197–199 | numun nam-lu₂-ulu₃ ba-i-i-ta … ĝidru nam-lugal-la₂ nu-mu-na-ta-an-šum₂ | מאז יצא זרע האנושות … שרביט מלכות לא נתן לו | מלכים א ג:יב | [equivalent] | The king without equal since the beginning. |
| SHE 205 | ud su₃-ra₂-aš šu-a bal-e-de₃ | לימים ארוכים – להעביר ביד | תהלים קב:יט | [equivalent] | Fame transmitted to later generations. |
| SHE 215 | piriĝ umbin-še-ba sumun₂ dab₅-dab₅-gin₇ | כלביא האוחז ואוחז פרת־בר בציפורניו | מיכה ה:ז | [equivalent] | The lion tearing its prey as the image of overwhelming force. |
| SHE 235 | gu₂-ba ĝiri₃ bi₂-gub | על צווארו רגל הצבתי | יהושע י:כד | [equivalent] | The foot on the neck of the defeated (= SHB 26). |
| SHE 246 | mul-an kug-gin₇ bi₂-sar | ככוכבי שמים טהורים – כתבתי | איוב יט:כג; דניאל יב:ג | [equivalent] / [divergence] | Writing to defeat oblivion (Job); stars and permanence – for Šulgi the script is the stars, in Daniel the people. |
| SHE 249 | nar-e dub-sar ḫe₂-en-ši-tum₂ | הזמר – אל הסופר – *יבוא* | ירמיהו לו:יח | [equivalent] | Mouth and book: singer and scribe (in Šulgi from the tablet to the voice). |
| SHE 257 | za₃-mi₂-ĝu₁₀ dug₃-ga muš₃ nam-ba-an-tum₂-mu | תהילתי המתוקה – אַל תחדל | תהלים עב:יז | [equivalent] | The plea that the king's fame last for ever. |
| SHX 15–16 | a mu-na-tu₁₇-a-gin₇ | כאשר במים רחצתי לו | רות ג:ג; יחזקאל טז:ט | [equivalent] | Washing and anointing before the night. |
| SHX 19 | šembi₂-zid i₃-bi₂-ĝa₂ mi-ni-mar-mar-ra-gin₇ | כאשר פּוּךְ – על עיניי – שמתי ושמתי | מלכים ב ט:ל | [cognate] | The same eye-paint custom; *šembi₂* / *guḫlu* and `פּוּךְ`. |
| SHX 29 | siki-pa-ĝu₁₀ a-ne in-da-an-dug₄-ga-gin₇ | כאשר עם שער ראשי שעשע | שיר השירים ז:ו | [equivalent] | The beloved's hair and the king caught in it; the Song as a whole is a [divergence] (no rite, no fate). |
| SHX 34 | ki-nu₂-a mi₂ ĝa₂-ni-dug₄-ga-a-gin₇ | כאשר על המשכב – אותי חיבב | שיר השירים ג:א | [equivalent] | The bed in the woman's voice. |
| SHX 36 | na-aĝ₂ ze₂-eb₂ du₁₀-mu-ni-ib₂-tar | גורל טוב – אגזור לו | תהלים מה:ג | [divergence] | In the royal wedding psalm God "blesses" the king; here the goddess decrees a fate – *nam tar* is not `ברך`. |
| SHX 49 | me₃-a igi-še₃ ĝen-zu ĝe₂₆-me-en₃ | בקרב – ההולכת לפניך – אני היא | דברים כ:ד | [equivalent] | The deity who goes with the army. |
| SHX 69 | gaba kug-ĝa₂ a-ne di-de₃ ba-ab-du₇-u₃ | על חזי הטהור לשעשע – ראוי לך | שיר השירים א:יג | [equivalent] | The beloved at the breast; here the last item of the regalia list. |
| SHX 80 | saĝ-ki zalag-ga-ni mu-ši-ib₂-zi-zi | את מצחו המאיר אליו הרים | במדבר ו:כה | [equivalent] | The shining face of the god as favour; for Utu also literal. |
| SHX 89 | mu-zu zag an-na-še₃ mu-u₃-ĝar | את שמך – עד גבול השמים – שַׂמְתָּ | שמואל ב ז:ט | [equivalent] | The great name as a divine gift to the king. |
| SHX 112 | a₂ sud-sud-da-zu | זרועך הנמתחת והנמתחת | דברים ה:יד | [equivalent] | The outstretched arm of decisive power. |
| SHX 113 | igi-zu-u₃ a-ba ba-gub | לפניך מי יעמוד | נחום א:ו | [equivalent] | "Who can stand before" the terrifying power. |
| SHX 121 | ig gal iri-a-me-en₃ bad₃ gal kalam-ma-me-en₃ | דלת גדולה של העיר אתה; חומה גדולה של הארץ אתה | שיר השירים ח:ט; שיר השירים ח:י | [equivalent] | Wall and door as images of a person – the same pair; our proposal. |
| SHX 124 | saĝ-za an-dul₃-eš₂ ḫe₂-em-ak | על ראשך סכך יעשה | תהלים קכא:ה | [equivalent] | The deity as shade over the protégé's head. |
| SHX 136 | e₂-bi du₆-du₆-ra₂ mi-ni-ĝar-ĝar | את בתיה לתילים שַׂמְתָּ ושַׂמְתָּ | דברים יג:יז | [equivalent] | The cursed land reduced to tells. |
| SHX 143–145 | di kalam-ma … a₂-tuku sig₉-ga | דין הארץ … בעל־הזרוע את החלש | תהלים עב:ד | [equivalent] | The king who judges and shields the weak from the strong; `דין`, not `משפט`. |
| SHX 146–147 | ama dumu-ni-ir … dumu a-a-ni-ir niĝ₂-gen₆-na | הָאֵם – לבנה … הבן – לאביו – נכונה משיב | מלאכי ג:כד | [equivalent] | Peace between parents and children as the sign of a righted world. |

## Key findings
**The ancient mind.**
1. **Šulgi E is a poem about poems** – the only royal hymn that lists its own genres (*adab*, *tigi*, *malgatum*,
   *šir-gida*, *šumunša*, *kunĝar*, *balbale*, *gigid*, *zamzam*), assigns them topics (election; war; knowledge) and
   names its composers – "my experts" (*um-mi-a*), at the command of Ĝeštin-ana, and finally Enki himself (243, the
   same verb *mu-ši-ĝar-ĝar* as the refrain 22 = 30 = 38). The Ur III court is a literary institution, and the hymn
   knows it.
2. **The oath of truthfulness** (39–52) sworn by An, Enlil, Suen and Utu that the songs hold no lie and no exaggeration
   ("nothing that exceeds my arm", 46) – the king's fame as a record, not as flattery.
3. **The curse of the inscriptions moves into literature** (74–123): the man "who removes my name and sets his own" is
   cursed with famine (two shekels for one *sila* of barley, ≈ 600× the Ur III price), disease, wandering, and "crime as
   the judge of the city" (110) – the world turned upside down. The text, not the temple, is what is protected.
4. **Writing as the answer to death** (240–257): the songs written "like the stars of heaven" in the House of the Wisdom
   of Nisaba – script that "cannot be scattered" and has "acquired a lasting name" (248); the singer comes to the scribe
   and reads from a "lapis-lazuli tablet". The OB school copies are the fulfilment.
5. **Šulgi X is a ritual voyage of four fates**: at each temple (Inana at Uruk, Utu at the E-babbar, Ninazu at Enegir,
   Nanna at Urim) a god decrees *nam tar* for the king. Inana's song (14–41, Emesal) is the sacred marriage in the
   goddess's own voice – bathing, kohl, bed – ending not in love but in a *fate*: the shepherdship of all lands. The
   fourteen-line "it suits you" (56–69) puts the goddess's breast among the regalia.
6. **Justice reaches the household** (SHX 143–147): the king judges, the strong do not oppress the weak, the mother
   speaks kindly and the son answers his father rightly – the cosmic order measured in family speech.

**The Bible (shared motifs, never sources, except the cognate kohl).** Solomon the author of songs (1 Kgs 5:12); the
curse on whoever blots out a name (Deut 29:19) and famine prices (2 Kgs 6:25; 7:1); the song not forgotten from the
mouth (Deut 31:21); Job's wish to have his words written (Job 19:23). In SHX the Song of Songs gives the bed, the hair,
the breast, and – most strikingly – the pair "wall" and "door" (Song 8:9–10 ↔ SHX 121); Ps 45 is a [divergence] (God
"blesses", the goddess "decrees a fate"); Ps 72:4 ↔ the king who protects the weak. Corrected false echoes of ETCSL:
"holy" (*kug* `טהור`), "good shepherd" (*zid* `נאמן`), "justice" (*si sa₂* `יושר`, *niĝ₂-gen₆-na* `נכונה`), "judgments"
(*di* `דין`), "go in peace" (*silim* `בריא` [2026-12-23: now `שלום`, `../renderings.md` §15]), "leprosy" (`מחלת־העפר`), "scoundrel" (*šer₇-da* `עבֵרה`).

## Open decisions
1. **SHX's description in the coordinator's plan** (renderings §14.5/§14.6, the brief's summary) names An and Gilgameš
   "his brother": neither is in Šulgi X (An only as the one who "made" the fate, 71). The text is the voyage Uruk – Larsa
   (E-babbar) – Enegir – Urim. The SHX header says so; the plan's line may be corrected.
2. **The marriage words**: SHX has none of *dam*, *nitalam*, *e₂-gi₄-a*, *mu-ud-na*, so `דודי`, `רעיתי`, `חתן` were not
   used; the love is *mi₂ dug₄* `חיבב` and *šag₄ ki aĝ₂* `לב אוהב`. The §14.3 question (*dam* `בן־זוג` / `רעיה`) remains
   open for a text that has *dam*.
3. **SHE 249** *nar-e dub-sar ḫe₂-en-ši-tum₂*: read with the morphology (the singer, ergative, comes *to* the scribe);
   ETCSL reverses the roles. `*יבוא*` marked uncertain.
4. **SHE 20** *gur₄-gur₄?*, **25** *dul*, **28** *šu tuku₄*, **94** *šu dag*, **102**, **206**, **225**; **SHX 24**, **39**,
   **61**, **75** (*umbin kiĝ₂*, ETCSL "sheared"), **88**, **119** (*ka ba*), **129**, **145** (*LAGAB*) – translated word
   for word with `*…*` / `?`; readings open.
5. **SHX 84** *sumun₂ tur*: kept `פרה צעירה` (the cow, as SHE 215 and SHX 94 *gud-sumun₂*); ETCSL "young wild bull".
6. **Splits by sense (deliberate):** *mu* `שם` / `שנה` / `שורה` (SHE 51, 246); *šag₄* `לב` / `בטן` / `רחם` (SHX 31, 93);
   *bal* `חצה` (SHE 23: the sea) beside *bal* `הפך` and *šu bal* `העביר ביד`; *gi₄* intransitive `שב` (SHE 201, 212) /
   `השיב`; *pad₃* `בחר` (SHX 105–106) / `הזכיר` (SHX 126, SHE 67, 76) in adjacent lines; *kug* `כסף` (noun) / `טהור`;
   *tak₄* `זנח` also for "leave behind" (SHE 209); *ud* `ימים` / `סערה`; *e₂* `בית` / *ĝa₂* `ביתן` (SHE 160 / 255).
7. **Two words for blood kept apart** as SH2 decided: *uš₂* and *u₃-mun* both `דם` (SHX 119–120 adjacent; noted).

## Proposals for the corpus renderings
**Formulas (fixed here; to copy letter for letter):**
- SHE refrain of the genre list *mu-ši-in-ĝar-ĝar-re-eš* = `– עליהם שמו ושמו.` (22 = 30 = 38; 243 `שָׂם ושָׂם עליו`).
- The topic series *X-ĝu₁₀-a* "about my X" = `על …` (SHE 16–37).
- *ĝeštug₂-ge nu-dib-be₂ ka-ta nu-šub-bu-de₃* = `שלא יעבור מן הבינה, שמן הפה לא ייפול` (SHE 57; 157 affirmative
  `נופלות מן הפה, עוברות מן הבינה`; 241 `מן הבינה – אַל יעבור!`; 247).
- *ki-šu-ke₄ … na-…-tak₄-tak₄* = `במקום־הטקס – איש אַל יזנח אותן!` (SHE 58; 253 `בכל מקומות־הטקס – ינוגנו!`).
- *eš₃ ud-sakar-ra* = `מקדש־הסהר` (SHE 60, 254).
- *šir₃-gid₂-da ar₂ nam-lugal-la* = `שירים ארוכים, קילוס המלכות,` (SHE 29 = 54).
- *lul ba-ra-na ḫe₂-ge-en* = `שקר בל הוא; אכן נכון הוא!` (SHE 52 = SHB 319).
- *mu DN* (oath) = `בשם DN` (SHE 39, 41, 43).
- *X ba-ab-du₇-u₃* = `X – ראוי לך;` / *ba-ab-du₇-me-en* = `ראוי אתה` (SHX 56–69).
- *šul-gi sipad zid ki-en-gi-ra-ra nam mu-ni-ib₂-tar-re* = `לשולגי, הרועה הנאמן של שׁוּמֶר – גורל גוזר:` (SHX 81 = 133);
  Inana `גורל גוזרת:` (48).
- *na-aĝ₂ ze₂-eb₂ du₁₀-mu-ni-ib₂-tar* = `גורל טוב – אגזור לו!` (SHX 36 = 38; = SHD 384 `גורל טוב אגזור לך!`).
- *ma₂ na-ga-am₃-mi-in-us₂* = `את הספינה – אכן קשר.` (SHX 4, 92 = SHD 377).
- The Emesal *-a-gin₇* series = `כאשר …` (SHX 14–34); *mi₂ da-an-dug₄* = `אחבבה!`.
- *ĝe₂₆-me-en* in a goddess's mouth = `אני היא` (SHX 49, 52; SH1's `אני הוא`).
- *-me-en* addressed to the king = `X אתה` (SHX 53–55, 104, 121–122; the canon).

**Words (new or fixed here; grep showed no conflicting precedent unless noted):**
*um-mi-a* `אוּמָּן`; *ki-šu* `מקום־הטקס` (≠ *mar-za* `פולחן`, ≠ *eš₃* `מקדש`); *ud-sakar* `סהר`; *šudum* `חשבון`,
*niĝ₂-šid* `מניין`; *ĝal₂ taka₄* `פתח`; *šu tam* `יד בוררת`; *aga šu-si* `אחורי האצבע` (SHB 164); *gi-gid₂* `גִּיגִיד`;
*kun-ĝar* `כּוּנְגַּר`; *bal-bal-e* `בַּלְבַּלֶה`; *nam ku₅* `ארר`; *niĝ₂-gig-saḫar-ra* `מחלת־העפר`; *maškim* `ממונה`;
*niĝ₂-lul* `דבר־שקר`; *silim-eš₂ dug₄* `אמר "בריא!"`; *gu-kur* `משאלה`; *gug-kal* `רעב?`, *še-ĝar* `כפן`; *a-naĝ* `צמא`;
*garadin* `אלומה`; *im-šu* `כיסוי־טיט`; *dam-gar* `סוחר`; *šen* `קדרה`; *zabar* `ארד`; *niĝ₂-dim₂-dim₂-ma* `המעוצבים`;
*giĝ₄* `שקל`, *sila₃* `סִילָה`; *al* `מעדר`; *gag* `יתד`; *nam-gilim-ma* `חורבן`; *a-zu* `רופא`; *šer₇-da* `עבֵרה`;
*nu-banda₃* `מפקח`; *ki-nu₂* `משכב` (also "music room" context); *e₂ tigi* `בית התִּגִי`, *ĝa₂ tigi* `ביתן־התִּגִי`;
*za-ra* `ציר`; *eg₂* `סוללה`; *u₂-a* `מכלכל`; *mitum* `מִיטוּם`; *dur₃* `עַיִר`; *gaba ri* `התייצב מול`; *an-zag*
`קצה השמים`, *an-ur₂* `שולי השמים`, *zag an* `גבול השמים`; *muš-ĝiri₂* `נחש־הפגיון` (ETCSL "scorpion"); *ama erin₂*
`אם־חיל`; *igi bar-ra* (noun) `מביט` (scout); *ušum* `דרקון`; *dub₂* `הרטיט` (≠ *tuku₄* `הרעיד`); *za-pa-aĝ₂* `שאון`;
*šu-nir* `דגל`; *ilar* `מקל־זריקה`; *deḫi₂* `*שיח־קוצים*`; *ki-(in-)dar* `נקיק`; *ḫul-du* `איש־הרע`; *ir-pag* `מזימה`;
*ḫar-ra-an* `אורח` (≠ *kaskal* `דרך`); *mubum* `מוּבּוּם`; *laḫ₄/₆* `הוליך`; *rib* `מופלג`; *gi₁₆-sa* `אוצר`; *ĝizzal* `קשב`;
*mul-an* `כוכבי השמים` (the script); *niĝ₂-umun₂-a* `מופת`; *kiĝ₂-sig* / *kiĝ₂-nim* `סעודת הערב` / `סעודת הבוקר`;
SHX: *u₅* (a boat) `רכב`; *us₂* (a boat) `קשר` (SHD); *tug₂-ba₁₃* `גלימה?`; *a tu₁₇* `רחץ במים`; *šembi₂(-zid)* `פּוּךְ`
(always vocalized); *šembulug* `שמן־השרף`; *ib₂* `מותן`; *siki-ur₂* `שער־החיק`; *siki-pa* `שער הראש`; *gal₄* `ערוה`
(the proverbs' precedent); *mu-uš* `אֵבר?`; *a-ne dug₄ / di* `שעשע`; *sudraĝ* `נוגה`; *ka-mud-ĝal₂* `מליץ`; *šuba*
`זוהר`; *zulumḫi* `בגד צמר ארוך`; *e-sir₂* `נעל`; *ninda₂* `פר־ההרבעה`; *gaba-ĝal₂* `תקיף`; *u₃-ma* `עוז`; *lal₃*
`דבש`; *i₃-nun* `חמאה`; *KI.LUGAL.GUB* `מקום עמידת המלך`; *agrun* `החדר`; *ab₂* `פרה` (≠ *sumun₂* `פרה (בר)`);
*ud₅* `עז`; *šaĝa* `עושק?`. Emesal: *u₃-mu-un* `אדון`, *su-ba* `רועה`, *na-aĝ₂* `גורל`, *ze₂-eb* `טוב` / `מתוק`.
Names: Ĝeštin-ana `גֶּשְׁתִּין־אַנָּה` (SHC); Ubšu-unkena `אוּבְּשׁוּאוּנְכֵּנָה` (the canon); Asag `אַסַג`; Gira `גִּירָא`;
E-šumeša `אֵשׁוּמֵשָׁה`; Gutium `גּוּטִיּוּם`; Ninazu `נִינְאָזוּ` (§14.1); Ninegala `נִין־אֵגַלָּה` (the canon); Ašimbabbar
`אַשִׁימְבַּבַּר`; Enegir `אֵנֶגִיר`; E-babbar `אֵבַּבַּר`; E-ana `אֵאַנָּה`; Iri-gal `אִירִיגַל`; Tidnum `תִּידְנוּם`; E-temen-ni-guru
`אֵטֶמֶנְנִיגוּרוּ`; E-gal-maḫ `אֵגַלְמַח`; Uraš `אוּרַשׁ`; Anzud `אַנְזוּד`.

## Gate bugs
- **`טיט` is not anchored at the start of a word**: `מרטיט` "makes tremble" (SHX 113, *dub₂*) tripped it; written
  `מרטט` (a natural form, no change of meaning). Anchor the gate (`(^|[\s־…])ו?[הבלמכש]{0,2}טיט`).
- `ידעו` (SHE 248) tripped the `ידע` gate correctly (no *zu*): the line was re-read – *sag₂ nu-di* is "scattering is not
  said", now `פיזור לא ייאמר להם?`; not a bug.
- `פוך` unvocalized is flagged (reads `הפוך`): written `פּוּךְ` as the verifier asks – fine.
- None forced a paraphrase of meaning.

## Review (R2)
Independent fidelity review of **Šulgi E** (221 entries) and **Šulgi X** (155) (reviewer R2, Round 9 run 2,
2026-12-18), three passes each: (a) every `>` line against the transliteration and the ORACC morph (`ur3_tools.py
lines`), ETCSL after; a script check of the **פירוק** Hebrew against the `>` lines; (b) consistency with SHB–SHD and with
the canon, which binds the hymns whole (§14.0) – `lexmap SHB SHC SHD SHE SHX`, and a script that looks up every ORACC
lemma of SHE/SHX in `../קנון-בית-הטבלה/renderings.md`; the self-praise *X-me-en* `X אני` / `X אתה`, the fate formulas
(SHX 36 = 38, 81 = 133 = SHD 383), the refrain `– עליהם שמו ושמו.`, SHX 4 = 92 = SHD 377 – all held; (c) Hebrew, echo
control and the reserved words in lines, notes, header and intros. **SHE 17 lines, SHX 8 lines changed.**

**Lines changed per kind:** SHE – brackets 2 (80, 102), wording / consistency 15; SHX – brackets 2 (2, 81), wording /
consistency 6 (incl. 106, a missing dash). Apparatus: SHE 1 (`הטקס` → `הטקסט`), the headers' word lists (SHE `המִתּוּם`,
`ממונה הזמרוּת`, `כצפע`; SHX `המִתּוּם`), both intros' legend (`[…]` – חסר), SHX intro `מברך אותו וגוזר לו גורל` →
`גוזר לו גורל` (the hymns keep `בֵּרַךְ` out; SHX 36's own note), parallels rows SHE 155, 215.

**Notable fixes – SH3's words that drifted from SH1–SH2 or the canon (`before → after`, why):**
- *maškim* SHE 43, 81 `ממונה` → `נציב` (the canon's 2026-11-15 harmonization: *maškim* = `נְצִיב` in every corpus);
  *nu-banda₃* SHE 155 `מפקח` → `ממונה` (the canon: *nu-banda₃* keeps `ממונה`).
- *an-ur₂* SHE 221 `שולי שמים` → `שורש שמים` (the canon IB 112 `שורש השמים`; SHD 248).
- *ilar* SHE 224, SHX 65 `מקל־הזריקה` → `מקל־הקלע` (the canon `מקל־קלע`; SHD 188 has the same pair `במקל־הקלע ובצִנָּה`).
- *ušum* SHE 216 `כדרקון` → `כצפע` (SHD 171; *ušumgal* keeps `דרקון־ענק`).
- *dub₂* SHE 218 `הרטטתי` → `הרעשתי`, SHX 113 `מרטט` → `מרעיש` (SA 66 *gu₃ … dub₂* `קול אכן הרעיש`; SHD 137) – also
  removes SHX 113's gate workaround.
- *ki-(in-)dar* SHE 228 `בנקיקים` → `בסדקי־הסלע`, 252 `מן הנקיק` → `מסדק־הסלע` (SHC C4, SHD 196, Enmerkar 335).
- *ḫul-du* SHE 232 `איש־הרע` → `עושה־הרע` (the canon); *rib* SHE 238 `מופלג` → `נעלה` (the canon); *šita₂* SHE 196
  `אַלָּה` → `מַפֵּץ` (the canon KH 52, EB 19; `אַלָּה` is *šita*'s).
- *sumun₂* SHE 215 `פרה` → `פרת־בר`, SHX 84 `פרה צעירה` → `פרת־בר צעירה` (SHB 341A, SHD 302, the canon; SH3's own list
  keeps *ab₂* `פרה` apart); *tuku₄* SHE 28 `*המנענעים*` → `*המרעידים*` (SH3's own *tuku₄* `הרעיד`).
- *a* "water, semen" SHE 116 `*זרע* השודדים` → `*מֵי* השודדים`, SHX 93 `זרע … ברחם הטהור` → `מים … בבטן הטהורה`
  (SHB 11, SHC A4, SHD 40 `מימיך – ב[בטן] הטהורה – הוטלו`; the headers reserve `זרע` for *numun*).
- *mitum* SHE 196, SHX 62 `מִיטוּם` → `מִתּוּם` (SHD 158, 190, drafted first; *t* → `ת`, `ט` is for *ṭ*).
- Brackets: SHE 80 `[יצאו]`, 102 `*ביד [יטילו]*` (the stem restored); SHX 81 `גורל [גוזר]` (*mu-ni-[ib₂-tar-re]*);
  SHX 2 `[אל אוּרוּךְ]` → `[אל] אוּרוּךְ` (*unug{ki}-⸢ge⸣* stands in part).

**Checked and kept:** SHE 249 (the coordinator's decision); SHE 240 *ḫe₂-ĝal₂*; the na- lines (58, 83–87, 115–117, 241,
254) and *bara-* (44–46); SHE 85, SHX 138 Ezina `דָּגָן` (the canon); SHX 14–41 the Emesal *-a-gin₇* series and
*du₁₀-* = *ga-*; SHX 104 `[גיבור] אתה` (the noun restored, *-me-en* stands); the **הקבלה** bullets and rows (Hebrew changed
only in SHE 155, 215); `verify SHE --strict`, `verify SHX --strict` OK; `check_bible_quotes` 0 problems.

**Open points for the coordinator:**
1. The **Proposals** list above still has the superseded strings (*maškim* `ממונה`, *nu-banda₃* `מפקח`, *an-ur₂*
   `שולי השמים`, *ilar* `מקל־זריקה`, *ki-(in-)dar* `נקיק`, *ušum* `דרקון`, *dub₂* `הרטיט`, *mitum* `מִיטוּם`, *rib*
   `מופלג`, *ḫul-du* `איש־הרע`); the §14.7 SH3 paragraph ("≈ 90 words bind") should take the forms above. The gate fix
   for `מרטיט` (§14.7 (4)) is no longer needed by SHX.
2. *mitum*: I chose SHD's `מִתּוּם` over SH3's merged `מִיטוּם` (two merged forms conflicted); reverse all four if the
   coordinator prefers `מִיטוּם`.
3. SHC A109 (R1's key) has `איש הרע` for *ḫul-du*; the canon has `עושה־הרע`.
4. Restored verb stems bracketed (see `project--SH2.md`, Review R2, open point 1).
5. SHX's notes and intro still speak of the "sacred marriage" (SHX 9 `כחתן הפולחן`, 15 `הכנת הכלה`, 139 `כחתן`) as the
   scholars' frame; no marriage word is in a `>` line, so I left them; the coordinator may want them softened after
   §14.7 (1).
