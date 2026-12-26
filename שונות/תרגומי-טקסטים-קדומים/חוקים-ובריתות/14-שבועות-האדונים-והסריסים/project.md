# Project 14: the oaths of the lords and of the eunuchs (keys OL, OC)

Round 14 run 3 (2026-12-26). Read `../corpus.md`, `../renderings.md` §7, `../renderings--oaths-and-instructions.md`.

## Scope and base
- **OL**: the oath of the lords, the princes and the "men of the head" to Tudḫaliya IV, CTH 255.2, 167 lines; lead KBo 50.108+ (= KUB 21.42+), copy KUB 26.13+.
- **OC**: the oath of the "men of the head" (LÚ.SAG), CTH 255.1, 174 lines; lead KUB 26.1+, copies KUB 26.8, KBo 50.258+, KUB 31.97, KUB 23.67, KBo 22.46. TLHdig files both under one number; the witnesses were divided by their contents, and KBo 50.122 is left aside.
- No open modern translation is on disk (von Schuler 1957 and Miller 2013 are ©: not used).

**The measured rule (every project of this run).** A text is taken when its best copy, or its copies together, keep two whole words in at least 60 % of their lines, over some 30 lines or more. Inside a taken text a paragraph is left out when fewer than half of its lines are readable (a line is readable when it keeps at least half as many whole words as an ordinary intact line of its text, or has no real gap). Script: the run's scratchpad; the omitted paragraphs stand in the head of each `composite-<KEY>.tsv` (or `OMIT` in `tools/hittite_tools.py`). The paragraph numbers count the tablet's own rulings and keep their gaps.

## Progress
- 2026-12-26: bases built and checked (`comp-check` 0 problems, `comp-score`), renderings fixed (`../renderings--oaths-and-instructions.md`).
- 2026-12-26: **complete (first draft)**: every line translated, reviewed after a blind reading (`review-<KEY>.md`), read once more as Hebrew alone (`review-last-reading.md`), built; `verify --strict` 0 problems.

## Key findings
- **The offence is silence.** In paragraph after paragraph the one who heard and did not tell the king comes under the same oath as the one who spoke (OL 4–6, 9, 15, 22–23, 26, 40; OC 11–12, 18–20, 22, 26–27); so Deut 13:9 on the one who is tempted "to other gods".
- **The disloyal man is quoted**: "am I not your lord's son too?" (OL 4.3), "come, let us stand with another!" (OL 15.4), "if it goes hard with us, we shall stand behind that one" (OL 12.5–12.7), "he who made me swear – his day has come round" (OC 14.7–14.8), "on this tablet these words do not stand" (OC 29.1–29.2).
- **Two oaths, one set of clauses**: the refrain stands in 38 lines, letter for letter; where the Hittite is the same the Hebrew is the same.
- **The danger comes from the king's own family**: his brothers are many, the land is full of the seed of kingship (OC 2.4–2.8), and only one line is to be known "for lordship".
- **"Do not conceal it from me"** (OC 23.4) is close to 2 Sam 14:18, a king who questions.
- **The sense of LÚ.SAG** (eunuch, or courtier) is debated; the tablets do not decide.

## Proposals

### Translator, the repeated clauses of OL and OC (2026-12-26; fixed before the first line)
| Hittite | Hebrew |
|---|---|
| (*n=at*) GAM(-*an*) NÉ-EŠ DINGIR-LIM GAR-*ru* / *kittaru* | `(זה) תחת שבועת הָאֵל יונח!` |
| *n=at=ši* GAM(-*an*) … | `זה תחת שבועת הָאֵל יונח לו!` (D1 had `והוא`: heard as "and he", the man) |
| GAM NÉ-EŠ DINGIR-LIM-*at* GAR-*ru* | `תחת שבועת הָאֵל יונח זה!` (the clitic at the end) |
| *n=šmaš / n=ši apāš memiyaš* GAM … | `הדבר ההוא תחת שבועת הָאֵל יונח לכם / לו!` |
| ŠAPAL / GAM MĀMĪTU, no verb | `תחת השבועה!` |
| *n=an=kan / n=ta=kkan kūš* DINGIR.MEŠ *ḫarninkandu* | `הָאֵלִים האלה ישמידו אותו / אותך!` |
| *AŠŠUM EN-UTTI* {D}UTU-ŠI PAB-*ašten*; *katta(=ma)* NUMUN {D}UTU-ŠI | `שִׁמְרוּ את שִׁמְשִׁי לאדנות`; `ואחריו (שִׁמְרוּ) את זרע שִׁמְשִׁי` |
| *tamai* EN-*UTTA ilaliya-*; *tamēda au(š)-* | `חמד אדנות אחרת`; `הביט אל מקום אחר` |
| ANA LUGAL / {D}UTU-ŠI=*ma=at UL memai*; INA É.GAL … | `ולא יאמר זאת למלך / לשִׁמְשִׁי`; `ולא יאמר זאת בהיכל` |
| *munnāi-*; *šannā-*; *n=an=kan ḫantī UL tiyazi* | `הסתיר`; `העלים`; `ולא יסגיר אותו` |
| *našma=šmaš šumeš kuieš X*; *namma=šmaš …* | `או: אתם, אשר X (אתם)`; `ועוד: אתם, אשר …` |
| *araš ari* (*anda*) *ištamašzi*; *araš aran* | `חבר ישמע מפי חבר`; `חבר את חברו` |
| INIM LUGAL *waḫnu-*; *parā memai-*; *awan katta memai-* | `הפך את דבר(י) המלך`; `אמר הלאה`; `אמר *בסוד*` |
| ḪUL-*lu*; GÙB-*an uttar*, GÙB-*tar* | `רעה`, `דבר רע`; `דבר *פסול*`, `*פסלות*` (literally "left") |
| *kuwatka* | `בדרך כלשהי` (MI) |
| *apāt memai-* / *iya-* (pointing forward) | `יאמר / יעשה דבר כזה:` (OL 9.9, pointing back, keeps `את (הדבר) ההוא`) |

### Translator, OL (2026-12-26; 167 lines)
**Counts:** the refrain in 20 lines: with *n=at* `זה תחת שבועת הָאֵל יונח!` 3.11, 14.4, 16.8, 17.3, 18.5, 20.4 (and 13.6, broken); with *=ši* `… יונח לו!` 3.8, 4.5, 12.8 (and 19.3, broken); 1.3, 2.7, 5.6, 6.3, 7.5, 15.6, 25.5, 26.8, 40.5 by their own words. `תחת השבועה!` 3 (22.13, 23.17, 24.5). `הָאֵלִים האלה … !` 3 (9.10 `יַאֲבִידוּ` for *ḫarganu-*, 10.11 `כליל` for *arḫa*, 11.6). `שִׁמְרוּ` 7. `זאת למלך` 3, `זאת בהיכל` 2.
**Persons:** ŠEŠ {D}UTU-ŠI `אח של שִׁמְשִׁי`, pl. `אחי שִׁמְשִׁי`; *ḫaššanza* (IŠTU MUNUS.LUGAL) `שנולד (מן המלכה)`; *šakuwaššara* `(אחים) מלאים`; DUMU(.MEŠ) {MUNUS}NAPTARTI `בן / בני אשת־משנה`; DUMU.LUGAL `בן המלך`; MÁŠ LUGAL `משפחת המלך`, ŠÀ.MÁŠ (no LUGAL written) `משפחת (המלך)`; NUMUN LUGAL-UTTI `זרע המלוכה`; BE-LU, EN `אדון`; {LÚ}SAG `סריס`.
**New:** *nakkešš-* `היה קשה ל`; *warrešša-* `בא לעזרה`; *linganu- šēr* `השביע בעד`; *watku-* `נמלט`, `בריחה`; *aššu-* of a person `אהוב`; *pukkanu-* `השניא`; *aššul-* `טובה`; PUḪRU `אֲסֵפָה`; *daššanu-* `חיזק`; *mališkunu-* `החליש`; É.ŠÀ `החדר הפנימי`; *maršaštarri-* `*חילול*`; *šalik-* `נגע`; ZI-*it šekkantet* `בנפש יודעת` (IN).
**After the review (2026-12-26):** `אֲדוֹנֵי`, `אֲחֵי`, `אֲבִי` always vocalized before a noun ("my lord / brother / father"); EGIR-*an* / EGIR-*anda tiya-* `עמד מאחורי`; *šumaš kuit … -mi* `מפני שאני / שאתכם`; =*šmaš* … *šek-* `תכירו לכם`.
**Unknown, transliterated:** *ḫuḫḫupa-* 9.7, 26.7; *kugurniyaman* 22.4; *mazalla* 40.4; *aruša* 10.5. **Not translated:** *tišḫanteš* 24.3.
**Pre-set rows changed:** the refrain's `והוא` → `זה`.
**Cruxes:** 1.2, 5.4–5.5 *pariyan*; 2.6 *parā autteni*; 3.4–3.8 (the whole speech; who "this one" is); 10.5 *zāḫi*; 11.4 *kattan arḫa*; 12.1–12.4 (past or imperative); 14 (ŠA MĀMĪTI "of an oath"); 15.3; 16.2–16.7; 23.2 *awan katta ḫaššanteš*; 23.7–23.9; 25.1–25.2 (those "given back"); 26.4 *ḫarpiya-*.
**Escape:** 22.13 (the tablet has ME-ME-TUM for MĀMĪTUM). **Gate that changed a word:** 23.1 `שלמים` → `מלאים`.

## Parallels index (OL)

| Line | Tag | Bible | Note |
|---|---|---|---|
| 2.6 | [equivalent] | עובדיה א:יא | `בְּיוֹם עֲמָדְךָ מִנֶּגֶד` (עובדיה א:יא) – מי שהיה חייב לעזור עמד והביט – אם *parā au(š)-* הוא אכן "להביט מן הצד". |
| 4.4 | [equivalent] | דברים יג:ט | `וְלֹא תַחְמֹל וְלֹא תְכַסֶּה עָלָיו` (דברים יג:ט) – גם שם החטא הוא של השומע ומסתיר, ולא רק של המדבר. שם מדובר באלוהים אחרים, וכאן באדון אחר. |
| 4.5 | [equivalent] | שמואל א כב:ח | `וְאֵין גֹּלֶה אֶת אָזְנִי` (שמואל א כב:ח) – גם שאול מאשים את אנשיו בכך שאיש לא סיפר לו. |
| 7.1 | [equivalent] | שמואל א כד:כא | `אִם תַּכְרִית אֶת זַרְעִי אַחֲרָי` (שמואל א כד:כא) – גם שם מלך משביע אדם אחד על הזרע שיבוא אחריו. |
| 11.5 | [equivalent] | קהלת י:ב | `לֵב חָכָם לִימִינוֹ וְלֵב כְּסִיל לִשְׂמֹאלוֹ` (קהלת י:ב) – בשתי הלשונות הימין הוא הצד הטוב, והשמאל – הרע. |
| 15.4 | [equivalent] | דברים יג:ז | `נֵלְכָה וְנַעַבְדָה אֱלֹהִים אֲחֵרִים` (דברים יג:ז) – אותו מבנה של דיבור: אדם קרוב, הזמנה בלשון רבים, ו"אחר". שם האחר הוא אל, וכאן הוא אדון. |
| 22.1 | [equivalent] | מלכים ב ו:יב | `הַדְּבָרִים אֲשֶׁר תְּדַבֵּר בַּחֲדַר מִשְׁכָּבֶךָ` (מלכים ב ו:יב) – גם שם יוצאים החוצה דברים מחדרו הפנימי של מלך. |
| 22.11 | [equivalent] | משלי כה:יג | `צִיר נֶאֱמָן לְשֹׁלְחָיו` (משלי כה:יג) – גם שם נמדד השליח בנאמנותו לשולח. |

### Translator, OC (2026-12-26; 174 lines)
The clauses: the table above. **Counts:** the refrain in 18 lines: `זה תחת שבועת הָאֵל יונח!` 15.6, 18.8, 20.9, 21.4, 27.4 (in 20.9 `יונח` is restored) and, over two lines, 12.5–12.6; `תחת שבועת הָאֵל יונח זה!` 6.6, 11.5, 16.5, 19.5, 20.11; without a clitic 22.4, 24.9, 25.9, 26.4, 28.3, 29.5; `הדבר ההוא תחת … לו!` 10.6. `הָאֵלִים האלה ישמידו אותך!` 1 (17.8). `שִׁמְרוּ` 5, `הִשָּׁבְעוּ` 2, `אחים רבים` 2, `אַל תעלים אותו` 2 (23.4, 24.4).
**Same as OL, letter for letter:** `חבר ישמע מפי חבר` (22.1 = OL 22.3), `ולא יסגיר` (22.3, 27.4; OL 15.6), `הפך את דברי` (10.3–10.4 = OL 22.11), `אמר הלאה` (20.8 = OL 23.16), `אחריו / ואחריו … זרע שִׁמְשִׁי`, `אדנות של אדם אחר` (21.3; OL has `אדנות אחרת`, *tamai* for *tamel* UN-*aš*), `דבר רע`, `*פסלות*`.
**New:** LUGAL-*izziya-* `נעשה מלך`; SAG.DU `ראש`; *ḫašša ḫanzašša* `נכדים (ו)נינים`; *andan pai-* + d.-l. `עבר אל`; *šarā dā-* of a lord `הֵרִים`; *šak-* of a lord `הִכִּיר`, of a woman `יָדַע`; *šannā-* `העלים` (*munnāi-* `הסתיר`); *kutruwaḫḫ-* `הֵעִיד`; *laknu-* `הִפִּיל`; *ḫuwapp-* `התאכזר`; *tapariya-* `*לפי החלטה*` (HP `החלטה`); *markiya-* `*גינה*` (UT); EGIR *katta karš-* `*יינתק*`; *para tarna-* (part.) `מותר`; {MUNUS}SUḪUR.LA₅ `משרתת`; ELLU of a woman `בת חורין` (HL); *armizziya-* `*העביר כעל גשר*`.
**On TLHdig's gloss alone, marked:** *ḫalli-* 14.8, *kuništayalli-* 23.2, 23.7, *šeknu-* 28.1, *kukupalatar* 29.4.
**Cruxes:** 10.1–10.2 *kuit*; 11.2; 12–13 (half-lost lines); 14.4–14.5 (the "long day"); 14.6–14.15 (the oath and the death of the one who took it, or of the king); 15.3–15.5; 17.2–17.4 (who takes whom); 20.1–20.8 (who is sent, who treats whom well, who "breaks the mouth"); 23.6–23.8 (whose words); 25; 28; 29.4.
**Escape:** 20.9 (the repeated line of the refrain, `יונח` restored here). **Gate bugs:** none.

## Parallels index (OC)

| Line | Tag | Bible | Note |
|---|---|---|---|
| 1.4 | [equivalent] | שמואל א כד:כא | `אִם תַּכְרִית אֶת זַרְעִי אַחֲרָי` (שמואל א כד:כא) – גם שם השבועה למלך כוללת את מי שיבוא אחריו. |
| 10.3 | [equivalent] | משלי כה:יג | `צִיר נֶאֱמָן לְשֹׁלְחָיו` (משלי כה:יג) – גם שם נמדד השליח בנאמנותו לשולח. |
| 17.4 | [equivalent] | משלי ל:י | `אַל-תַּלְשֵׁן עֶבֶד אֶל-אֲדֹנָו` (משלי ל:י) – גם שם מדובר באדם שמוצג לרעה לפני אדונו בלי שעשה רע. |
| 18.5 | [equivalent] | אסתר ב:כב | `וַיִּוָּדַע הַדָּבָר לְמָרְדֳּכַי וַיַּגֵּד לְאֶסְתֵּר הַמַּלְכָּה` (אסתר ב:כב) – גם שם מי ששמע על רעה למלך מביא את הדבר עד אליו. |
| 23.4 | [equivalent] | שמואל ב יד:יח | `אַל נָא תְכַחֲדִי מִמֶּנִּי דָּבָר אֲשֶׁר אָנֹכִי שֹׁאֵל אֹתָךְ` (שמואל ב יד:יח) – אותו משפט כמעט: מלך ששואל, ומבקש שלא יעלימו ממנו. |
| 25.4 | [equivalent] | בראשית ד:א | `וְהָאָדָם יָדַע אֶת חַוָּה אִשְׁתּוֹ` (בראשית ד:א) – גם בחתית הפועל "ידע" (*šak-*) משמש ליחסי איש ואשה. |
| 28.1 | [equivalent] | נחמיה ה:יג | `גַּם חָצְנִי נָעַרְתִּי` (נחמיה ה:יג) – גם שם מעשה בבגד נלווה לשבועה; שם הוא מאיים על מי שלא יקיים אותה, וכאן כנראה מזלזלים בה. |
