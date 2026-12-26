# Project 12: the governor of the border, the mayor of Ḫattuša, the army (keys BG, TM, MI)

Round 14 run 3 (2026-12-26). Read `../corpus.md`, `../renderings.md` §7, `../renderings--oaths-and-instructions.md`.

## Scope and base
- **BG**: Arnuwanda's instructions to the "lords of the watch-posts" (*auriyaš išḫāš*, *BĒL MADGALTI*), CTH 261, 247 lines. Our composite from TLHdig 0.3; the lead changes by paragraph (KBo 50.280a+, KBo 22.44+ = KUB 13.2+, KBo 50.272+); some twenty other fragments.
- **TM**: Arnuwanda's instructions to the mayor (*ḪAZANNU*) of Ḫattuša, CTH 257, 109 lines, from five tablets; the order of three of them is not known, and the numbers only count.
- **MI**: Tudḫaliya's instructions to the army, CTH 259, 45 lines; lead KUB 13.20.
- No open modern translation is on disk (Miller 2013 is ©: not used).

**The measured rule (every project of this run).** A text is taken when its best copy, or its copies together, keep two whole words in at least 60 % of their lines, over some 30 lines or more. Inside a taken text a paragraph is left out when fewer than half of its lines are readable (a line is readable when it keeps at least half as many whole words as an ordinary intact line of its text, or has no real gap). Script: the run's scratchpad; the omitted paragraphs stand in the head of each `composite-<KEY>.tsv` (or `OMIT` in `tools/hittite_tools.py`). The paragraph numbers count the tablet's own rulings and keep their gaps.

## Progress
- 2026-12-26: bases built and checked (`comp-check` 0 problems, `comp-score`), renderings fixed (`../renderings--oaths-and-instructions.md`).
- 2026-12-26: **complete (first draft)**: every line translated, reviewed after a blind reading (`review-<KEY>.md`), read once more as Hebrew alone (`review-last-reading.md`), built; `verify --strict` 0 problems.

## Key findings
- **BG 36: the same offence, two penalties, by the custom of each town**: where they used to kill, let them kill; where they used to banish, let them banish.
- **BG 38: no judgement bent for a master, a brother, a sister or a friend, and no bribe**; the two warnings of Deut 16:19 in the same order.
- **BG 39: the governor goes to the towns to judge**, and the slave, the slave woman and the woman alone(?) are named among those whose case he must hear.
- **BG 34: an old standing stone that nobody has looked after is to be checked and set up**, and its old offering made; Exod 23:24 orders such stones broken.
- **BG 30–35**: the king's officer counts priests, repairs houses of gods, lists cult vessels, and sees that the springs, mountains and rivers that have an offering get it; a spring without one is visited too (35.3–35.4).
- **TM**: the city's seal on the great gate is examined every morning, and the locks go back to the mayor's house (§5); a dead man found in the town is the fault of the commissioner who did not go round (§8; cf. Deut 21).
- **MI**: the army is to obey the man the king appoints as it obeys the king (3.6, 4.3; Josh 1:17); a man who runs away on the road is handed over to the palace (1.4–1.5), where Deut 20:8 sends the fearful home.

## Proposals

### Translator, BG (2026-12-26; 247 lines)
**One word per object (keep it in TM, MI, PG):** *auri-*, *awari-*, MADGALTU `מִצְפֶּה` ★; `אדון הַמִּצְפֶּה` (15 in the nominal formula, 1.2 pl.); {LÚ}NÍ.ZU `סייר`, `ŠA KASKAL GÍD.DA` `סיירי הדרך הארוכה`; {LÚ}EN.NU.UN, *ḫāliyatalla-* `שומר`; *ḫāli-* `משמרת`; *kuranna-* `גזרה`; KÁ.GAL `השער הגדול`; *luštani-* `השער הקטן`; *ḫatalwai-* `נעל`; *zakki-* `מנעול`; *ḫattalwant-* `בריח`; {GIŠ}IG `דלת`; BÀD `חומה`; URU BÀD `עיר מבוצרת`; AN.ZA.GÀR `מגדל`; *ilana-* `מדרגה`; *ḫūtanu-* `חפירה`; ḪIRĪTU `חפיר`; *mariyawanna-* `גדר`; *artaḫḫi-* `ביב`; *ḫuppidanu-* `צינור`; PA₅ `פלג`; *šuḫḫa-* `גג`; *kutt-* `קיר`; *šamana-* `יסוד`; *purut* `חומר`; *wilan-* `טיט`; *ḫaniššuwar* `טיח`, *ḫaneš-* `טח`; KISLAḪ `גורן`; É.IN.NU.DA `בית התבן`; ÉSAG `אסם`; É {NA₄}KIŠIB `בית החותם`; {GIŠ}MÚ.SAR `גן הירק`; {GIŠ}KIRI₆.GEŠTIN `כרם`; {GIŠ}TIR `יער`; PÚ `מעיין`; *luliya-* `בריכה`; {NA₄}*ḫuwaši-* `מצבה`; UNŪTU `כלי`; GIŠ.ḪUR `שטר`; *pietta-* `חלקה`; *arnuwala-*, NAM.RA `שבוי`; LÚ KIN `איש המלאכה`; *šekan* `שֶׁקַן` (NG 5.4; D1 had `שֶׁכָן`).
**Verbs:** *kappuwai-* `ספר`, EGIR-*an kappuwai-* `בדק` (the pre-set `ספר ובדק` is two different verbs' work: 15.4, 16.1, 30.2 count people and roads; 18.2, 27.2, 31, 34, 52.8, 54.1 check a thing); GUL-*ašš-* `רשם` (the selftest's 33.1); EGIR-*an arḫut* `עֲמֹד מאחורי`; IGI.ḪI.A-*wa ḫark* `הַחְזֵק עיניים`; *šanḫ-* of a sector `סרק`, *šarā šanḫ-* `ניקה`; *warš-* of roads `גרף`; EGIR-*pa* SIG₅-*aḫḫ-* `תיקן`; EGIR-*pa iya-* / *wete-* `עשה` / `בנה מחדש`; *aššanu-* `הסדיר`; *anda waḫnu-* `הקיף`; *ešša-* DINGIR `עבד`; *šarazziyaḫḫ-* / *katterraḫḫ-* `עשה עליון` / `עשה תחתון`; *ninink-* `השתולל` (people), `הניע` (cattle); *uppa-* `העביר`; *tarna-* `שילח`.
**Transliterated, unknown:** *ḫurupa-* 18.2, *ḫeyawalli-* 19.2, *ḫakkunnai-* 22.2, *ḫarduppi-* 25.1, 26.6, *tarnu-* 27.3, 28.4, *armannant-* 49.2, *tiyeššar* 56.5. **Not translated (`…?`):** *allān* 21.4, *šakuwanza* 36.8, 47.2 (two words), *perešḫanna-* 54.2.
**Cruxes:** 1.2 (the place of "the front watch-posts"); 12.1 (who holds whom); 13.2 *wakkareškeddu*; 19 (what is measured); 27.2 *šaramnit*; 36.8; 37.8 *šuwattari*; 39.3 *wannumiyaš* (`יתום` of a child in SI; of a woman `*בודדה*`); 40.4 ("leaves the land" or "comes from the land"); 46.2 *ne-et-ta*; 52.7 GÙB-*laš*; 54.2 *warpi*; 54.3 *kallaranni*; 56.1 *zalkanu-*.
**Gate bugs:** none met. `ירא` bars `ייראו` of seeing: written `יהיו רואים`.

## Parallels index (BG)

| Line | Tag | Bible | Note |
|---|---|---|---|
| 9.3 | [equivalent] | נחמיה ז:ג | `לֹא יִפָּתְחוּ שַׁעֲרֵי יְרוּשָׁלִַם עַד חֹם הַשֶּׁמֶשׁ` (נחמיה ז:ג) – סדר של פתיחה, נעילה ומשמרות בעיר מוקפת חומה, מפי הממונה עליה. |
| 31.4 | [equivalent] | מלכים ב יב:ח | `מַדּוּעַ אֵינְכֶם מְחַזְּקִים אֶת בֶּדֶק הַבָּיִת` (מלכים ב יב:ח) – השליט שואל את הכוהנים על בית אל שלא תוקן. שם הם הממונים על הכסף; כאן נשלח אליהם פקיד. |
| 34.1 | [divergence] | שמות כג:כד | `וְשַׁבֵּר תְּשַׁבֵּר מַצֵּבֹתֵיהֶם` (שמות כג:כד) – אבן זקופה של פולחן קדום בעיר. שם מצווים לשבור אותה, כאן לבדוק אותה ולהעמיד אותה. |
| 36.2 | [equivalent] | דברים טז:יח | `שֹׁפְטִים וְשֹׁטְרִים תִּתֶּן לְךָ בְּכָל שְׁעָרֶיךָ` (דברים טז:יח) – דין בכל עיר. שם ממנים לו אנשים; כאן יושבים בו פקיד המלך, נציב העיר וזקניה יחד. |
| 36.6 | [equivalent] | דברים כא:ו | `וְכֹל זִקְנֵי הָעִיר הַהִוא הַקְּרֹבִים אֶל הֶחָלָל יִרְחֲצוּ אֶת יְדֵיהֶם` (דברים כא:ו) – רחצה אחרי מעשה שנעשה בעיר. שם רוחצים הזקנים בשמה, על הרג שלא נודע מי עשה אותו; כאן העיר כולה, אחרי ההריגה או הגירוש. |
| 37.8 | [equivalent] | שמות יח:כב | `כָּל הַדָּבָר הַגָּדֹל יָבִיאוּ אֵלֶיךָ וְכָל הַדָּבָר הַקָּטֹן יִשְׁפְּטוּ הֵם` (שמות יח:כב) – השופט המקומי מכריע, ומה שמעבר לכוחו עולה למעלה. |
| 38.2 | [equivalent] | דברים טז:יט | `לֹא תַכִּיר פָּנִים; וְלֹא תִקַּח שֹׁחַד` (דברים טז:יט) – אותן שתי אזהרות לשופט, ובאותו סדר: קודם הקרבה אל בעל הדין, אחר כך המתנה. |
| 39.2 | [equivalent] | שמואל א ז:טז | `וְהָלַךְ מִדֵּי שָׁנָה בְּשָׁנָה וְסָבַב בֵּית אֵל וְהַגִּלְגָּל וְהַמִּצְפָּה; וְשָׁפַט אֶת יִשְׂרָאֵל` (שמואל א ז:טז) – שופט שהולך אל הערים, ולא בעלי הדין אליו. |
| 39.4 | [equivalent] | איוב לא:יג; דברים י:יח | `אִם-אֶמְאַס מִשְׁפַּט עַבְדִּי וַאֲמָתִי: בְּרִבָם עִמָּדִי` (איוב לא:יג) … `עֹשֶׂה מִשְׁפַּט יָתוֹם וְאַלְמָנָה` (דברים י:יח) – לעבד ולאמה יש דין, ויש מי שחייב לשמוע אותו; והאשה שאין מי שיגן עליה נמנית איתם. |
| 39.5 | [cognate] | יחזקאל כז:יד | `מִבֵּית תּוֹגַרְמָה סוּסִים וּפָרָשִׁים וּפְרָדִים` (יחזקאל כז:יד) – תַּגַרַמָה היא, לפי הדעה המקובלת, תוגרמה המקראית. |
| 40.5 | [equivalent] | ויקרא יט:לד | `כְּאֶזְרָח מִכֶּם יִהְיֶה לָכֶם הַגֵּר הַגָּר אִתְּכֶם` (ויקרא יט:לד) – דאגה לאדם שבא מארץ אחרת. שם הטעם הוא זיכרון; כאן הוא מתואר רק במה שיש לתת לו: זרע, שדות, גבינה וצמר. |
| 45.2 | [equivalent] | זכריה ד:י | `עֵינֵי יְהוָה הֵמָּה מְשׁוֹטְטִים בְּכָל הָאָרֶץ` (זכריה ד:י) – עיניים שרצות ממקום למקום כתמונה של השגחה. בנבואה הן עיני אלוהים; כאן – עיני הפקיד. |

### Translator, TM (2026-12-26; 109 lines)
**BG's word list holds**; the shared words are the same (`השער הגדול`, `מנעול`, `דלת`, `מִצְפֶּה`, `ריצף באבן`, `החליק`, `חידש`, `בריכה`, `מעיין`, `קיר`, `כרם`, `יער`).
**New (Hittite → Hebrew):** *ḫattant-* `חכם` (1.10, 5.3); *kappueššar* `מניין` (1.11); *lukkatta* `כשעולה השחר` (AS); {NA₄}KIŠIB `חותם`; *weḫ-* `סבב` (5.5, 8.2); *katta au(š)-* `בחן` (5.8); *ḫeš-* `פתח`; *waštul* `חטא`; *kištanu-* `כיבה`; *ištarniya-* `אמצעי`; *ḫalenzu-* `עדשת המים` (TE 30 `העדשה`); *zinna-* `סיים` (as KU, AZ, MW, BG 20.4); *ḫaḫratar* `עידור(?)` (IN, SR); *kamaršuwar* `עשיית הצרכים`; *ḫašš-* `אפר`; *ḫuššil-* `*בור הטיט*`; *šiššuriya-* `השקה`; ÉRIN.MEŠ KIN `אנשי המלאכה`; LÚ.MEŠ A ŠA KUŠ `אנשי המים (עם) נאדות העור`; *lamniya-* `נקב`; *šamenu-* `*הניח שיעבור*`; *waggaššiya-* `נעדר`; NAGAR `נגר`; *miyaḫuntešš-* `הזדקן` (PP); *tekkuš(ša)nu-* `הראה`; the rank in *-(l)atar* `מעמד`; *uiya-*, *peya-*, ŠAPĀRU `שיגר`.
**Unknown, transliterated:** *kungali-* 9.7, 9.9; *kueluwana-* 21.1; *tiyeššar* 22.1, 22.3 and BG 56.5; *uralla-* 33.4, 40.1; *ḫuprala-* 40.2; *ippiya-* 35.3. **Not translated:** *wanalliške-* 21.3; 35.2 *pippiašmaš*.
**Cruxes:** 1.6–1.9 (whom they must not let past the mayor: the pronoun is singular); 5.4–5.8 (what the seal does when it "turns"; `ú-wa-an-du` "inspect" or "come"); 8.1–8.6 (the commissioner is the subject after KBo 10.5); 9.11–9.12 (the grain or the goddess); 16.1; 16.4; 16.5 *ḫapalliyanda*; 32 (a list of men who are not to be taken?); 33.11 *waggaššiyanza* (TLHdig divides the word); 34.3–34.5; 40.5–40.7; 51.1 (the mayor of Ḫatti, or the obligation of Ḫatti); 51.3 *karpzi*.
**Escapes:** 5.3 `החכם` (the restoration is TLHdig's in another copy, so the gate does not see *ḫatt-*); 16.5 (name gate: `ḫa-pal-li-` is taken for the land Ḫapalla); 40.7 `יַרְאֶה` (the *naḫḫ-* gate takes "will show" for "will fear": *tekkuš(ša)nu-* should be a licence).

## Parallels index (TM)

| Line | Tag | Bible | Note |
|---|---|---|---|
| 1.10 | [equivalent] | נחמיה ז:ב | `וָאֲצַוֶּה אֶת חֲנָנִי אָחִי וְאֶת חֲנַנְיָה שַׂר הַבִּירָה עַל יְרוּשָׁלִָם` (נחמיה ז:ב) – גם שם משמרת העיר נמסרת לבן המשפחה ולאיש נאמן. |
| 5.4 | [equivalent] | נחמיה ז:ג | `לֹא יִפָּתְחוּ שַׁעֲרֵי יְרוּשָׁלִַם עַד חֹם הַשֶּׁמֶשׁ` (נחמיה ז:ג) – גם שם הממונים על העיר מקבלים הוראה מתי ואיך השערים נפתחים. |
| 8.5 | [equivalent] | דברים כא:א | `כִּי יִמָּצֵא חָלָל בָּאֲדָמָה` (דברים כא:א) – מת שנמצא הוא עניינם של ראשי העיר; שם זקני העיר הקרובה, וכאן הנציב שלא סבב בה. |
| 9.4 | [equivalent] | שופטים ז:יט | `רֹאשׁ הָאַשְׁמֹרֶת הַתִּיכוֹנָה` (שופטים ז:יט) – גם שם הלילה נחלק למשמרות, ואחת מהן היא האמצעית. |
| 20.1 | [equivalent] | דברים כג:יג | `וְיָד תִּהְיֶה לְךָ מִחוּץ לַמַּחֲנֶה; וְיָצָאתָ שָּׁמָּה חוּץ` (דברים כג:יג) – גם שם יש הוראה בדבר הצרכים, במחנה ולא בעיר; שם היא על המקום, וכאן השורה שבורה. |
| 33.10 | [divergence] | דברים כג:טז | `לֹא תַסְגִּיר עֶבֶד אֶל אֲדֹנָיו` (דברים כג:טז) – כאן הבורח מוחזר, ובו ביום. |

### Translator, MI (2026-12-26; 45 lines)
**Fixed strings:** `וכאשר ימות האויב, או שתוסדר המלאכה` (3.1, 5.3); `(ו)הילחמו באויב *בנחרצות*!` (2.2, 4.4); `עִמְדוּ בה!` (2.3, 5.1); `והיא תהיה מלאכה שתישמר לעתיד!` (2.4, 5.2); `וכל הצבא יהיה שומע לו!` (3.6, 4.3); `אני, שִׁמְשִׁי` with a verb in the 1st person, `שִׁמְשִׁי` alone with the 3rd; `בנפש שלמה` (5.2, 6.4; divided over 2.3–2.4); `אשלח הלאה` (3.2, 5.4), `אשאיר בחיל־המצב` (3.2, 5.5).
**New (Hittite → Hebrew):** {LÚ}SIG₅ `קצין` (1.1, 1.3; D1 left it open); *laḫḫima-* `*סיור*`; *appezzi- antuwaḫḫa-* `אדם פשוט`; *munnai-* `הסתיר`; ÉRIN.MEŠ ANŠE.KUR.RA `אנשי הצבא (ו)הסוסים` (as PP); *ḫuda-* `מוכנות`; *karši* with fighting `*בנחרצות*` (`בגלוי` of speech); *wetummar* `בנייה`; *zaluganu-* `עיכב`; *kurur ḫark-* `החזיק באיבה`; *arḫa ariya-* `שאל באות`; *zammurai-* `פגע ב־`; *kattan tiya-* `עמד לצד`; *genzu ḫark-* `יש ל… רחמים`; *ḫaššannašši-* `בן משפחתו`; *pankunašši-* `בן שבטו`; *kaenant-* `מחותן` (HL); *maniyaḫḫiyatt-* `מנה`; *kinai-* `*בירר*`.
**Same as BG:** `דין עליון` / `תחתון` (8.3–8.4 = BG 38.3–38.4), `חבר`, `הסדיר`, `העביר`, `אדון הַמִּצְפֶּה`.
**Cruxes:** 1.1 *laḫḫimaš*; 1.2–1.3 (what he must not take); 3.3–3.4 (TLHdig's restoration "to do … for the gods"); 4.2 *kuit* ("what" or "because"); 5.4 *arḫa ariyami*; 6.1 *peran arḫa peḫutezzi* ("brings out", of a word; or leads away); 8.1–8.3 (all these datives and genitives depend on "let no one do it"); 9.3 *zi-ia-du*.
**Escape:** 1.5 `יַרְאוּ` (the *naḫḫ-* gate against "will show": as TM 40.7).

## Parallels index (MI)

| Line | Tag | Bible | Note |
|---|---|---|---|
| 1.4 | [divergence] | דברים כ:ח | `מִי הָאִישׁ הַיָּרֵא וְרַךְ הַלֵּבָב יֵלֵךְ וְיָשֹׁב לְבֵיתוֹ` (דברים כ:ח) – שם הירא רשאי לשוב הביתה לפני הקרב; כאן מי שבורח מן הדרך נמסר להיכל. |
| 3.6 | [equivalent] | יהושע א:יז | `כְּכֹל אֲשֶׁר שָׁמַעְנוּ אֶל מֹשֶׁה כֵּן נִשְׁמַע אֵלֶיךָ` (יהושע א:יז) – אותו מבנה: כמו לראשון, כך גם למי שממונה תחתיו. |
| 4.1 | [equivalent] | שמואל ב יא:א | `וַיִּשְׁלַח דָּוִד אֶת יוֹאָב וְאֶת עֲבָדָיו עִמּוֹ וְאֶת כָּל יִשְׂרָאֵל` (שמואל ב יא:א) – גם שם המלך נשאר, ואחר מוביל את הצבא. |
| 7.2 | [equivalent] | ויקרא יט:יח | `וְאָהַבְתָּ לְרֵעֲךָ כָּמוֹךָ` (ויקרא יט:יח) – גם שם היחס של אדם אל עצמו הוא המידה; כאן מודדים בו את היחס אל מנהג המלך, ולא אל הרֵעַ. |
| 8.4 | [equivalent] | ויקרא יט:טו | `לֹא תַעֲשׂוּ עָוֶל בַּמִּשְׁפָּט לֹא תִשָּׂא פְנֵי דָל וְלֹא תֶהְדַּר פְּנֵי גָדוֹל` (ויקרא יט:טו) – גם שם האיסור כפול, ושני צדדיו הפוכים זה לזה. |
| 8.5 | [equivalent] | דברים א:יז | `וְהַדָּבָר אֲשֶׁר יִקְשֶׁה מִכֶּם תַּקְרִבוּן אֵלַי וּשְׁמַעְתִּיו` (דברים א:יז) – אותו סדר: השופטים דנים, ומה שקשה להם עולה אל מי שמינה אותם. |
