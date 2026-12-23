# The theological hymns (`10-ההימנונות-התאולוגיים/`, key TH)

Round 12 run 5, opened 2026-12-23. Tool: `../hymn_tools.py verify|build TH`; renderings: `../renderings.md` (§7 is this run's table).

## Scope and base
NS Ninurta as Savior, eBL `L/3/10` (ed. T. D. N. Mitto; tr. Mitto, W. R. Mayer); NM the macranthropic hymn to Ninurta, `L/3/13`, and ESM *Eriš šummi*, `L/3/11` (ed. and tr. A. A. Fadhil, E. Jiménez); SYI the syncretistic hymn to Ištar, `L/3/8` (ed. Földi, tr. W. G. Lambert); QN the Queen of Nippur, `L/3/6` (ed. Földi, tr. Foster). Left out by the rule: NM 64–68; QN 17–B+2, B+27–C+1, C+41–C+50, C+76–C+92, D+51–E+4, E+23–E+37.

**The rule for leaving out** (`hymn_tools.py base all` prints it). A line is readable when at least 60 % of its words stand outside brackets and gaps, and at least two do. A prayer or hymn is left out when it has fewer than ten lines or under half of its lines are readable. Out of a taken text: a stretch of five or more lines that begins and ends unreadable, less than a third of it readable, never two readable lines in a row.

**Numbering:** eBL's labels, behind the text's code (`SI2.44`).

## TH-A (2026-12-23): ESM, NM, SYI, NS

247 entries, all drafted, with the four heads, the sections and the first version of `translation--intro.rtl.md` (the paragraph on QN was added in TH-B). **Readings, each a full pass:** (1) fidelity, Akkadian beside Hebrew, after the draft and again against the edition; (2) consistency (`lexmap ESM NM SYI NS`, `formulas`, `verify`, `notes`, and the lemmas against `prec`); (3) the `>` lines alone.
**The English** was opened only after the Hebrew of the whole text stood on disk; so the comparison came one text at a time, longer than 40 lines for ESM, NM and NS. One leak: the tables `manuscripts.md`, read for the heads, open with eBL's English of each text's first line. All by one translator; nobody else has read it before the independent review (Review 4 below).

### Parallels index (TH-A)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| ESM 3 | *hamim tašīlāti ahiz riddi ša šūturu hasīsa* | האוסף חגיגות, האוחז הגינות, אשר יָתֵר (הוא) בתבונה, | – | [cognate] | the words: *aḫāzu* ~ אחז; *šūturu* ~ יתר |
| ESM 6 | *marūtuk ina ilī atra hasīs palka uznī* | מַרְדּוּךְ, בין האלים – יתר־תבונה, רחב־אוזניים, | – | [cognate] | the words: *atru* ~ יתר; *uznu* ~ אוזן |
| ESM 7 | *beʾer ṣurrašu šadil karšāšu ṣemer niklāti* | *מובחרות* טוחותיו, מרווחת בטנו, תפוחה ממחוכמות, | איוב לח:לו | [equivalent] | wisdom sits in the inward parts of the body |
| ESM 8 | *rūq niṭlāšu arkā īnāšu ibarrâ gimra* | רחוק מבטו, ארוכות עיניו, בוחנות את הכול; | – | [cognate] | the words: *rêqu* ~ רחק; *arāku* ~ ארך; *īnu* ~ עין |
| ESM 9 | *niṭluššu mala tikip dešši kippatu ul imṣi* | למבטו, אפילו כדי טביעת *יתד* החוג אינו מגיע. | ישעיהו מ:כב | [equivalent] | seen from above everything is small: there the people, here the circle of the world itself |
| ESM 11 | *binût damgalnuna rubāti emuqti ummi ilī bānīti* | בְּנוּיָהּ של דַּמְגַּלְנוּנָה, הַנְּשִׂיאָה החכמה, אֵם האלים, הבונה, | – | [cognate] | the words: *binûtu*, *banû* ~ בנה; *ummu* ~ אם |
| ESM 13 | *bēl ilī malik šamê u erṣeti mumaʾʾer kibrāti* | אדון האלים, נסיך השמים והארץ, הַמְּצַוֶּה על הקצוות, | – | [cognate] | the words: *šamû* ~ שמים; *erṣetu* ~ ארץ |
| ESM 14 | *šarru ekdu ša rāšuššu agîš etpuru burummī ellūti* | מלך פרוע, אשר לראשו, ככתר, חבושים שמי־הכוכבים הטהורים, | – | [cognate] | the word: *rēšu* ~ ראש |
| ESM 15 | *iššēnu šapal šēpuššu palkāta dannina* | נוֹעֵל הוא תחת רגלו את *התחתיות* הרחבות; | ישעיהו סו:א | [equivalent] | the god fills heaven and earth from head to foot: throne and footstool there, crown and sandal here (as BG 133–134) |
| ESM 16 | *qarrādu marūtuk ša ana pāṭ šamāmī u qaqqari šupluhū zikrūšu* | הגיבור מרדוך, אשר עד גבול השמים והקרקע מפחיד זִכרו, | שמות ג:טו | [cognate] | the word: *zikru* ~ זכר, the name as it is spoken |
| ESM 18 | *šumka anšar baʾūlu abi ilī bēl kiššat šamê (u erṣeti) ša ina šikin ṭēmīšu* | שמך אַנְשַׁר – *הגדול*, אבי האלים, אדון כלל השמים והארץ, אשר בשׂומו טעם – | עזרא ד:כא | [cognate] | the idiom *ṭēma šakānu* ~ שׂים טעם, "to give an order" |
| ESM 20 | *zikrūšu bunnû melamma šurruhu puluhta labšu ana ilī maʾdiš šušqû rappu lāʾiṭ šurbû* | מיופה זִכרו, בזוהר מהודר, אימה לבוש, מוגבה מאוד על האלים, סד בולם, מרומם; | – | [cognate] | the word: *labāšu* ~ לבש |
| ESM 21 | *etellu naphar bēl ašarēd kiššat šarru ša ilī zikirka marūtuk-ma* | נגיד כלל האדונים, ראשון הכול, מלך האלים: זִכרך – מרדוך. | שמות ג:טו | [cognate] | *šumu* and *zikru* side by side, as שמי and זכרי; there one name, here many names and one *zikru* |
| ESM 21 | *etellu naphar bēl ašarēd kiššat šarru ša ilī zikirka marūtuk-ma* | נגיד כלל האדונים, ראשון הכול, מלך האלים: זִכרך – מרדוך. | שמות ג:טו | [divergence] | there the name and the *zikru* are one; here many names, one *zikru* |
| ESM 22 | *šumka dagān bēl kullati ša ina kabti šumīšu lā māgirīšu ikmû ikbusu šēpuššu* | שמך דָּגָן – אדון הכול, אשר בשמו הנכבד את המסרבים לו אסר, דרך ברגלו. | – | [cognate] | the words: *kabtu* ~ כבד; *kabāsu* ~ כבש |
| ESM 26 | *ninšīku mummu bān kal šumīšu ša ullânuššu naphar mimmāma lā ippatqu* | נִנְשִׁיכּוּ, מוּמּוּ, בונה כל אשר לו שם, אשר מבלעדיו לא עוצב דבר מן הכול; | ישעיהו מד:ו | [equivalent] | "apart from him": no god there, nothing made here |
| ESM 27 | *muʾallid ilī kāṣir binûti mubannû niklāti* | המוליד אלים, הקושר בנויים, הבונה מחוכמות, | – | [cognate] | the word: *alādu* ~ ילד |
| ESM 28 | *ša ina igigal(li) mērešīšu ibannû mithurta šamê u erṣeta uddišu anu (u) enlil īhuzū aširta* | אשר בשכל בינתו בונה הוא *התאמה*; את השמים ואת הארץ חידש, אָנוּ ואֶנְלִיל אחזו מקדש; | – | [cognate] | the word: *edēšu* ~ חדש |
| ESM 29 | *nagbu rikis kala qātuššu paqdu uznu rapaštu šumdulu (šūturu) hasīsu zikirka marūtuk-ma* | המעמקים, קשר הכול, בידו מופקדים; אוזן רחבה, תבונה מרווחת ויתרה: זִכרך – מרדוך. | – | [cognate] | the word: *paqādu* ~ פקד |
| ESM 30 | *šumka addu ērim sihip šamāmī ša ina kiṣir urpāti urtaṣṣanu ramīmšu* | שמך אַדּוּ – המחפה את כסות השמים, אשר בקשר העננים רועמת נהמתו. | תהלים עז:יט | [equivalent] | thunder as the god's voice |
| ESM 31 | *ana rigmīšu šamû u erṣetu irūbū šadû ītarrurū iddallahā tâmātu* | לקולו השמים והארץ רועדים, ההרים מזדעזעים, נדלחים הַיַּמִּים; | שמואל ב כב:ח | [equivalent] | heaven and earth shake at the god's storm: a shared motif |
| ESM 31 | *ana rigmīšu šamû u erṣetu irūbū šadû ītarrurū iddallahā tâmātu* | לקולו השמים והארץ רועדים, ההרים מזדעזעים, נדלחים הַיַּמִּים; | – | [cognate] | the words: *dalāḫu* ~ דלח; *tiāmtu* ~ תהום |
| ESM 32 | *nabnīt ayyaba iṭṭarrada ana šupli ina tirik qinnazīšu unammaru kibrāti* | בְּנוּי הים מגורש אל העומק; בהצלפת שוטו מאיר הוא את הקצוות; | איוב כו:יב | [equivalent] | the god against the sea and its creatures |
| ESM 33 | *gugal šamê u erṣeti mušaznin nuhši pātiq tiʾûti mudeššû urqīti zikirka marūtuk-ma* | מפקח התעלות של השמים והארץ, הממטיר שפע, המעצב מזון, המדשיא ירק: זִכרך – מרדוך. | – | [cognate] | the words: *dešû* ~ דשא; *urqītu* ~ ירק |
| ESM 34 | *šumka nannāru muddiš arhi mušaqqil middat ūmi u mūši munammer eṭûti* | שמך נַנָּר – המחדש את החודש, השוקל את מידת היום והלילה, המאיר עלטה, | – | [cognate] | the words: *edēšu* ~ חדש; *šaqālu* ~ שקל; *middatu* ~ מידה |
| ESM 34 | *šumka nannāru muddiš arhi mušaqqil middat ūmi u mūši munammer eṭûti* | שמך נַנָּר – המחדש את החודש, השוקל את מידת היום והלילה, המאיר עלטה, | בראשית א:טז | [equivalent] | the moon and the night: there it rules, here it weighs day against night |
| ESM 35 | *ša ana tāmartīšu purussâ inaddinu ana kullat dadmī ṣadda inaššû* | אשר בהיראותו הוא נותן הכרעה, לכלל היישובים נושא איתות, | – | [cognate] | the word: *našû* ~ נשא |
| ESM 36 | *bēl agê elli ittašu lā illammadu purussûšu lā innennû nāš qarnī ṣīrāti* | אדון הכתר הטהור; האות שלו לא יילמד, הכרעתו לא תוחלף; נושא קרניים נשגבות, | – | [cognate] | the words: *lamādu* ~ למד; *ittu* ~ אות; *qarnu* ~ קרן |
| ESM 38 | *šumka šamaš nūr šamāmī u qaqqari namar ilī rabûti dayyānu qardu šūpû [ina] naphar kala* | שמך שַׁמַשׁ – אור השמים והקרקע, בהיר האלים הגדולים, דיין גיבור, רב־יפעה בכלל הכול, | – | [cognate] | the word: *dayyānu* ~ דיין |
| ESM 40 | *šalummassu mātāti katmat namrirrūšu ihammaṭū sihip dadmī šākin šipṭi ana il[ī ( ... ) zikirka marūtuk-ma]* | הודו את הארצות מכסה, נגהותיו לוהטות על כסות היישובים, הַשָּׂם משפט לאלים […, זִכרך – מרדוך.] | – | [cognate] | the word: *šipṭu* ~ משפט |
| ESM 41 | *šumka utaʾūlu bēlu gašru ṣāmid abūbi rākib mehî dāʾiš raggi u ... [ ... ]* | שמך אוּתַאוּלוּ – אדון כביר, הרותם מבול, הרוכב על סופה, הַדָּשׁ את הרשע ו… […] | תהלים סח:ה | [cognate] | *rakābu* ~ רכב: the god who rides |
| ESM 41 | *šumka utaʾūlu bēlu gašru ṣāmid abūbi rākib mehî dāʾiš raggi u ... [ ... ]* | שמך אוּתַאוּלוּ – אדון כביר, הרותם מבול, הרוכב על סופה, הַדָּשׁ את הרשע ו… […] | תהלים קד:ג | [equivalent] | the storm as the god's mount; here the flood too is harnessed |
| ESM 42 | *ša ina tāhāzīšu danni zaqti munnarbu ana napšati lā uṣṣû* | אשר במלחמתו החזקה, המחודדת, (גם) המהיר אל החיים אינו יוצא, | – | [cognate] | the words: *aṣû* ~ יצא; *napištu* ~ נפש |
| ESM 44 | *šadû dannūtu kīma baṣṣi išahhuhū zikirka marūtuk-ma* | הרים חזקים כמו חול מתפוררים: זִכרך – מרדוך. | חבקוק ג:ו | [equivalent] | mountains crumble before the god |
| ESM 46 | *kāmû ēnûti ( ... ) lā ānihu ša kakkašu abūbu dabru maṣi lā īdû* | האוסר את *ההפכפכים* … שאינו עייף; אשר נשקו מבול תוקפן, "דַּי" אינו יודע; | ישעיהו מ:כח | [equivalent] | the god does not tire |
| ESM 50 | *māhiṣ mu[hhi ... ] ...* | המוחץ קודקוד […] … | תהלים סח:כב | [cognate] | *maḫāṣu* ~ מחץ, with the same object, the skull |
| ESM 53 | *šumka pa[lil š]ūturu ālik mahri ašar[ēdu ... ]* | שמך פָּלִיל – הַיָּתֵר, ההולך לפנים, הראשון […] | שמות יג:כא | [equivalent] | the god who goes in front |
| ESM 54 | *pētû urhi u ṭūdi ēsih isqi ... [ ... ]* | הפותח דרך ונתיב, המקצה חלק … […] | – | [cognate] | the word: *petû* ~ פתח |
| ESM 58 | *muṭahhid sattukkī mudeššû tiʾûti nišī murīš isinnī nādin isqāti u nindabê* | הגודש את קורבנות־התמיד, המדשיא מזון לאנשים, הַמֵּגִיל את החגים, הנותן חלקים ומנחות־לחם, | שמות כט:מב | [equivalent] | the daily offering |
| ESM 63 | *taštakan zikrīka ina kalîš māhāzī* | שַׂמְתָּ את זִכרך בכל המחוזות; | שמות כ:כ | [divergence] | the god sets his name in every cult city at once |
| ESM 63 | *taštakan zikrīka ina kalîš māhāzī* | שַׂמְתָּ את זִכרך בכל המחוזות; | דברים יב:ה | [divergence] | "to put his name there": one chosen place there, all the cities here |
| ESM 64 | *[ult]u išid šamê ana elât šamê ēma šamšu aṣû iziqqu šāru mû (u) gīru ukallū napša* | מיסוד השמים אל מרומי השמים, בכל מקום אשר השֶׁמֶשׁ יוצאת, נושבת הרוח, מים ואש מחזיקים נשימה – | מלאכי א:יא | [equivalent] | the god's name is great wherever the sun rises |
| ESM 64 | *[ult]u išid šamê ana elât šamê ēma šamšu aṣû iziqqu šāru mû (u) gīru ukallū napša* | מיסוד השמים אל מרומי השמים, בכל מקום אשר השֶׁמֶשׁ יוצאת, נושבת הרוח, מים ואש מחזיקים נשימה – | – | [cognate] | the word: *aṣû* ~ יצא |
| ESM 65 | *[šeṭ]û sapārūka zakru šarhu (šaqû) narbûka ēdukka kunnu* | [שטוחות] רשתותיך, זָכָר הדור וגבוה! גדולתך – לך לבדך היא מכוננת. | – | [cognate] | the words: *zakkāru* ~ זָכָר; *kânu* ~ כון |
| ESM 67 | *haṭṭa u palâ igmuru āšib parakkī ilī rabûti ušaššiqu šēpuššu* | אשר שרביט ותקופת־שלטון כָּלַל, את יושבי הדוכנים, האלים הגדולים, הביא לנשק את רגלו; | – | [cognate] | the word: *našāqu* ~ נשק |
| ESM 71 | *[nī]š īnīšu galtiš šupluhu gīru šār pîšu ušharmaṭu kabbābī* | נשיאת עיניו בבעתה מפחידה; אש, רוח פיו, ממוגגת את *החורכים*; | ישעיהו יא:ד | [equivalent] | the breath of the mouth kills |
| ESM 71 | *[nī]š īnīšu galtiš šupluhu gīru šār pîšu ušharmaṭu kabbābī* | נשיאת עיניו בבעתה מפחידה; אש, רוח פיו, ממוגגת את *החורכים*; | תהלים יח:ט | [equivalent] | fire from the god's mouth |
| ESM 73 | *[m]āmiš ištû muttakkip tâmti gallati gīriš ībubu* | כמו מים שתה *המנגח* את הים המתגלגל, כמו אש *צרב*; | – | [cognate] | the words: *šatû* ~ שתה; *mû* ~ מים |
| ESM 74 | *[n]ašât(a) gitmāliš ina qātīka ellēti ina parak šarrūtīka rašubbata malâta* | נושא אתה בשלמות, בידיך הטהורות; בדוכן מלכותך מורא מלא אתה. | – | [cognate] | the word: *malû* ~ מלא |
| ESM 75 | *[b]ēlu naklu šurbû ša ullânuššu bēlu lā ib(ba)šû lā šūpû ilu qurādu* | אדון מחוכם, מרומם, אשר מבלעדיו אדון לא היה, לא הופיע אל גיבור; | ישעיהו מג:י | [equivalent] | no lord came into being before / besides him (*ullânu* says both), said inside a world full of gods |
| ESM 77 | *[m]arūtuk bēlu āšib ēsagil bīt tašīlāti atman šarrūti* | מרדוך, האדון היושב באֵסַגִּיל, בית החגיגות, דביר המלכות, | – | [cognate] | the words: *bītu* ~ בית; *ašābu* ~ ישב |
| ESM 77 | *[m]arūtuk bēlu āšib ēsagil bīt tašīlāti atman šarrūti* | מרדוך, האדון היושב באֵסַגִּיל, בית החגיגות, דביר המלכות, | מלכים א ו:יט | [equivalent] | *atmanu*, the inmost room of the temple |
| ESM 79 | *[š]azu ša qibīssu ṣīrtu ina mahri illaku šūtuqat ṣīt pîšu* | שָׁזוּ, אשר אמירתו הנשגבת לפנים הולכת, עולה (על הכול) מוצא פיו, | תהלים פט:לה | [cognate] | *ṣīt pî* ~ מוצא שפתי |
| ESM 84 | *itepšu ilu mūdû rēʾû massû nāqidu ša eliš u šapliš* | *מומחה*, אל יודע, רועה, מנהיג, נוֹקֵד – אשר למעלה ולמטה, | – | [cognate] | the words: *rēʾû* ~ רועה; *nāqidu* ~ נוקד |
| ESM 86 | *lēʾû pāqid mimma šumšu mukīn uṣurāt šamê u erṣeti bēlu attā-ma* | רב־היכולת, הפוקד כל אשר לו שם, המכונן את צורות השמים והארץ, האדון – אתה! | – | [cognate] | the words: *paqādu* ~ פקד; *kânu* ~ כון; *attā* ~ אתה |
| ESM 88 | *šūpâ bēla šūpâ bēla qarrāda marūtuk ša ina emūqīšu ušarbû dannūssu šūpâ bēl bēlī* | גַּלּוּ את האדון, גַּלּוּ את האדון, הגיבור מרדוך, אשר בכוחו רומם את חוזקו; גַּלּוּ את אדון האדונים! | דברים י:יז | [equivalent] | "lord of lords" |
| NM 1 | *azammur zamāra ... [ ... ]* | אזמר זֶמֶר … […] | – | [cognate] | the word: *zamāru* ~ זמר |
| NM 5 | *talqī-ma parṣīšunu ... [ ... ]* | לָקַחְתָּ את פולחניהם … […] | – | [cognate] | the word: *leqû* ~ לקח |
| NM 9 | *bēlu pānūka šamaš qimmatka z[appu?]* | פניך, אדון – שַׁמַשׁ; בלוריתך – [כימה?]; | שיר השירים ה:יא | [divergence] | a body described limb by limb, there as gold and ivory, here as gods |
| NM 10 | *īnāka bēlu enlil u n[inlil]* | עיניך, אדון – אֶנְלִיל [ונִינְלִיל]; | – | [cognate] | the word: *īnu* ~ עין |
| NM 11 | *lamassat īnīka gula bēlet-il[ī ... ]* | אֵלַת עיניך (האישון) – גּוּלָה, בֵּלֶת־אִילִי […]; | תהלים יז:ח | [equivalent] | the pupil is a small figure in the eye: a little man in Hebrew, a little goddess in Akkadian |
| NM 13 | *kappi īnīka šarūr(ū) šamši ša šamê u erṣeta [sahpu?]* | כנפי עיניך (העפעפיים) – קרני־האור של השֶׁמֶשׁ, אשר על השמים והארץ [פרושות?]; | איוב מא:י | [equivalent] | eyelids that are the light of the rising sun (there of Leviathan) |
| NM 13 | *kappi īnīka šarūr(ū) šamši ša šamê u erṣeta [sahpu?]* | כנפי עיניך (העפעפיים) – קרני־האור של השֶׁמֶשׁ, אשר על השמים והארץ [פרושות?]; | – | [cognate] | the word: *kappu* ~ כנף |
| NM 14 | *šikin appīka bēlu ištar-kakkabī [ ... ]* | צורת אפך, אדון – אשתר הכוכבים […]; | – | [cognate] | the word: *appu* ~ אף |
| NM 15 | *uznāka (bēlu) ea u damkīna apkal nēmeq[i ... ]* | אוזניך, אדון – אֵאָה ודַמְכִּינָה, חכמי החוכמה […]; | – | [cognate] | the word: *uznu* ~ אוזן |
| NM 16 | *ānu u āntu šaptāka qibītka ul i[nnenni]* | אָנוּ ואַנְתּוּ – שפתיך; אמירתך לא תוחלף; | – | [cognate] | the word: *šaptu* ~ שפה |
| NM 16 | *ānu u āntu šaptāka qibītka ul i[nnenni]* | אָנוּ ואַנְתּוּ – שפתיך; אמירתך לא תוחלף; | תהלים פט:לה | [equivalent] | the lips' word is not changed |
| NM 17c | *šinnātūka sebettu mušamqitū lemnū[ti (...)]* | שיניך – השִּׁבְעָה, מפילי הרעים […]; | – | [cognate] | the words: *šinnu* ~ שן; *sebettu* ~ שבע |
| NM 21 | *napšatka zarpanītu bānât nišī ša rikis têrēti hammat* | גרונך – צַרְפָּנִיתוּ, בונת האנשים, אשר את קשר ההוראות היא אוספת; | תהלים סט:ב | [cognate] | *napištu* ~ נפש "throat" |
| NM 22 | *iratka nabû bārû libbi ilī nūr mātāti* | חָזְךָ – נָבוּ, הבוחן את לב האלים, אור הארצות; | תהלים ז:י | [equivalent] | the one who tests hearts |
| NM 32 | *lubšūka nusku gīru kābib kalāma* | לבושך – נוּסְכּוּ, האש החורכת את הכול; | – | [cognate] | the word: *lubšu* ~ לבוש |
| NM 33 | *tahmum kala ilī zikir šumīka bēlu* | אָסַפְתָּ את כל האלים, (ב)זֵכֶר שמך, אדון. | – | [cognate] | the word: *zikru*, *šumu* ~ זכר, שם |
| NM 39 | *mubaʾʾû lemnūti ša dannūti ṣīrūti kīma karpati uhappû* | מבקשי הרעים, אשר את החזקים, הנשגבים כמו כלי־חרס מנפצים, | תהלים ב:ט | [equivalent] | enemies shattered like pottery: the same image for the same thing |
| NM 40 | *ša šad abni danna ana ṭikmēni urbāti utarrū* | אשר הר אבן חזק לאפר גומא משיבים; | – | [cognate] | the word: *abnu* ~ אבן |
| NM 41 | *ina imnīka našatā-ma tâmta gallata kīma mê pappāsi tusarrip* | בימינך נושא אתה (אותם), ואת הים המתגלגל כמו מי *דייסה* גמעת; | איוב מא:כג | [equivalent] | the sea as something cooked in a pot |
| NM 46 | *gulgullāt lā māgirī kīma tīl baṣṣi ušappiku* | את גולגלות הסרבנים כמו תל חול עָרַם, | – | [cognate] | the words: *gulgullu* ~ גולגולת; *tīlu* ~ תל |
| NM 49 | *ina šumēlīka taṣbat-ma qašatka ašaretta* | בשמאלך תפסת את קשתך הראשונה, | – | [cognate] | the words: *šumēlu* ~ שמאל; *qaštu* ~ קשת |
| NM 51 | *šākinat sikipti kāšidat ayyābi mukannišat ašṭūti* | הַשָּׂמָה מפלה, הכובשת אויבים, המכניעה את הקשים, | – | [cognate] | the word: *ayyābu* ~ אויב |
| NM 59 | *ša ina nanmurīšu ilū iparrurū šadû itar[rurū šamû? ihallul]ū?* | אשר בהיראותו האלים מתפוררים, ההרים מזדעזעים, [השמים? *מהדהדים*?]; | נחום א:ה | [equivalent] | mountains quake when the god appears |
| NM 60 | *ilū ina puhrīšunu kīma qan m[ehê išubbū]* | האלים באספתם כמו קנה [בסופה מתנודדים]; | מלכים א יד:טו | [cognate] | *qanû* ~ קנה: swaying like a reed |
| NM 62 | *gappu šār erbetti muštālu ... [ ... ] muštēši[r ... ]* | נוצתו – ארבע הרוחות, מתון … […] המיישר […] | – | [cognate] | the word: *erbettu* ~ ארבע |
| SYI 7 | *ištarītu ša imna u šumēla gamrat kīma šigari māta parkat ereqqu* | אִשְׁתָּרִיתוּ, אשר ימין ושמאל היא כוללת, כמו בריח לרוחבה של הארץ היא מונחת – העֲגָלָה. | – | [cognate] | the word: *šumēlu* ~ שמאל |
| SYI 11 | *ištar bašmu ša imta ṣemru uzzušša illat gārî imessu ištar akkade* | אשתר, פֶּתֶן אשר תָּפוּחַ הוא מחֵמָה, אשר בזעמה את חבורת היריבים מועכת – אשתר של אַכַּד. | דברים לב:לג | [cognate] | *bašmu* ~ פתן and *imtu* ~ חמה, both words in one line |
| SYI 13 | *ilat qašti ūṣi u išpati ša ina tāhāzi ašamšān[iš] isurru ištar akkade* | אֵלַת הקשת, החץ והאשפה, אשר במלחמה כמו סופת־אבק היא מסתחררת – אשתר של אכד. | – | [cognate] | the words: *qaštu* ~ קשת; *išpatu* ~ אשפה |
| SYI 16 | *qarittu ša ina mithur kakkī petûti ana arkīša lā iturra gušēʾa* | גיבורה, אשר במפגש נשקים פתוחים (שלופים) לאחוריה אינה שבה – גּוּשֵׁאָה. | תהלים לז:יד | [cognate] | *petû* ~ פתח: "to open" a weapon is to draw it |
| SYI 17 | *ana tanūqātīša dūr šadî iquppūši aban šadî ihillūši (gušēʾa)* | לתרועותיה חומות ההרים קורסות לפניה, אבני ההרים נמסות לפניה – גושאה. | יהושע ו:כ | [equivalent] | a battle cry brings down a wall; here the wall is the mountains |
| SYI 19 | *ninninna alluhappu ša ina idi gišparrīša iṣṣūru lā ušp[arši]du bēltu ša urmahhī* | נִינִּינָּה, רשת־ציד, אשר ליד פחיה אינה מניחה לציפור להימלט – גבירת האריות. | קהלת ט:יב | [equivalent] | birds in the trap |
| SYI 22 | *uluh šarrūti iṣṣa ezza kak lā pīdi ana idīša u[šṭ]īb ša balṭi? ...* | את *מַטֵּה* המלכות, עץ זועם, נשק ללא חוס, היטיב לזרועה, של *החיים*? … | – | [cognate] | the words: *iṣu* ~ עץ; *ṭiābu* ~ טוב |
| SYI 25 | *kišād māti rapašti kīma ṣerri kubsī-ma ana šēpīki liknuš ištar akkade* | על צוואר הארץ הרחבה כמו (על) נחש דרכי, ולרגלייך ייכנע – אשתר של אכד! | יהושע י:כד | [equivalent] | the foot on the neck of the conquered |
| SYI 25 | *kišād māti rapašti kīma ṣerri kubsī-ma ana šēpīki liknuš ištar akkade* | על צוואר הארץ הרחבה כמו (על) נחש דרכי, ולרגלייך ייכנע – אשתר של אכד! | תהלים צא:יג | [equivalent] | treading on a snake |
| SYI 26 | *ayyu ilu ana idi meṣherūtīšu zitti athê sebet ihmum* | איזה אל, *בעודו נער*, חלק שבעה אחים אסף – | – | [cognate] | the word: *sebe* ~ שבע |
| SYI 27 | *bābili nippuru sippar aššur DAKsê uruk u akkade* | בבל, נִיפּוּר, סִיפַּר, אַשּׁוּר, *דַּכְּסוּ*, אוּרוּךְ ואַכַּד? | בראשית י:י | [cognate] | Babylon, Uruk and Akkad in one list |
| SYI 35 | *bēlet-ilī ša itâtīša ilu mamman lā ittiqu eru* | בֵּלֶת־אִילִי, אשר את גבולותיה שום אל אינו עובר – אֵרוּ. | ירמיהו ה:כב | [equivalent] | the boundary that is not crossed |
| SYI 36 | *( ... ) šumi ištarāti šūt pî mūdû <mūdâ> likallim lā mūdû ai īmur* | … שמות האלות, אשר בעל־פה; היודע ⟨ליודע⟩ יַרְאֶה, שאינו יודע – אל יִרְאֶה! | – | [cognate] | the words: *pû* ~ פה; *šumu* ~ שם |
| NS 4 | *bēl () ilī  pāšila  ina mahar lāsimi  tašakkan* | אדון האלים – את הזוחל לפני הרץ אתה שׂם. | קהלת ט:יא | [equivalent] | the race is not to the swift; there because of time and chance, here because of the god |
| NS 5 | *mutu  ša kakka  šitpurū-(ma)  uzza  labšu* | איש אשר בנשק מצויד הוא, זעם הוא לבוש – | – | [cognate] | the word: *labāšu* ~ לבש |
| NS 6 | *qarrād () qarrādī  tušatbak  akâm-ma  tušparakka  šâšu* | גיבור הגיבורים, לתשוש אתה נותן *להכותו ארצה*, ואותו אתה משבית. | שמואל א ב:ד | [equivalent] | the mighty fall and the weak are armed |
| NS 9 | *munnarbu  pētân-birki  ša lā-anīhā  birkāšu* | המהיר, פתוח־הברכיים, אשר אינן עייפות ברכיו – | – | [cognate] | the word: *birku* ~ ברך |
| NS 16 | *hāʾiṭ () kullat gimri  ina qereb ekleti  tukallamšu  nūra* | החוקר את הכול כולו, בקרב החשכה אתה מראה לו אור. | תהלים קמו:ח | [equivalent] | light for one who walks in darkness |
| NS 17 | *ša ina nāri  makūru  (u) ina urhi  marturrû  lā uqâšu* | אשר בנהר – דוברה, ובדרך – עגלונת אינן מחכות לו, | – | [cognate] | the words: *nāru* ~ נהר; *quʾʾû* ~ קיווה |
| NS 19 | *rēʾi  enšūti  musahhir  akûti* | רועה החלשים, הפונה אל התשושים – | – | [cognate] | the word: *rēʾû* ~ רועה |
| NS 20 | *bēlu  ninurta  ša ina naspanti  īzibu  rēhānī* | אדון, נינורתה, אשר בהרס הותיר נותרים! | ישעיהו א:ט | [equivalent] | the god who left a remnant |
| NS 22 | *bēlu  tahanāt ilī  ištu libbi () quppi  šubarrâšu  tašakkan* | אדון, עזרת האלים, מתוך הכלוב את פטורה אתה שׂם. | תהלים קכד:ז | [equivalent] | the bird that escapes |
| NS 23 | *ṣabīt  pasuntu  iktumūšī-ma  nârat  ina gišparri* | צבייה – רשת כיסתה אותה, מוכה היא בפח – | – | [cognate] | the word: *ṣabītu* ~ צבי |
| NS 24 | *abi abbī(šu)  šēmû zikri  ina qibītukka () (ṣīrti)  ina pīqti īnī  išallap  uṣṣi* | אבי אבותיו, השומע מאמר, באמירתך הנשגבת מתוך העין הצרה היא נשלפת, יוצאת. | – | [cognate] | the words: *šalāpu* ~ שלף; *īnu* ~ עין; *šemû* ~ שמע |
| NS 25 | *serrēm limīti  ša nīta  ilmûšū-ma  ṣubbutu  mūṣûšu* | חמור־בר מכותר, אשר מצור הקיף אותו, אחוזים מוצאיו – | – | [cognate] | the word: *mūṣû* ~ מוצא |
| NS 26 | *etel  zārîšu  tušpalakkâššum-ma  uṣṣâm-ma  iṣabbat  urha* | נגיד מולידו, פותח אתה לו לרווחה, והוא יוצא ואוחז בדרך. | תהלים לא:ט | [equivalent] | from the closed place to the wide one |
| NS 27 | *bēlu  ša ina namî  īpušu  amma* | אדון, אשר בְּנָוֶה עשה את אַמּוּ (החידקל), | – | [cognate] | the word: *nawû* ~ נווה |
| NS 27 | *bēlu  ša ina namî  īpušu  amma* | אדון, אשר בְּנָוֶה עשה את אַמּוּ (החידקל), | ישעיהו מג:יט | [equivalent] | rivers in the desert |
| NS 32 | *( ... ) ša (ana) šinīšu  imbû  šumšu  izkurū  zikiršu* | אשר (זו) הפעם השנית קראו בשמו, הזכירו את זִכרו, | שמות כ:כ | [cognate] | the idiom *zikra zakāru* ~ הזכיר שם |
| NS 34 | *eleppu  ša lā malāhi  ša mehû  ibaʾʾūšu* | ספינה ללא מַלָּח, אשר סופה צועדת עליה – | – | [cognate] | the word: *malāḫu* ~ מלח |
| NS 35 | *ayyum-ma  rēʾi  ṣalmāt () qaqqadi  manīt mīšari  tadekkâššum-ma  padāna  tušaṣbassu* | הוי, רועה שחורי הראש! רוח־קלה של מישרים אתה מעיר לה, ואת השביל אתה מאחיז אותה. | תהלים קז:כט | [equivalent] | the storm calmed for the ship |
| NS 35 | *ayyum-ma  rēʾi  ṣalmāt () qaqqadi  manīt mīšari  tadekkâššum-ma  padāna  tušaṣbassu* | הוי, רועה שחורי הראש! רוח־קלה של מישרים אתה מעיר לה, ואת השביל אתה מאחיז אותה. | תהלים קז:ל | [equivalent] | the god leads the ship on its way |
| NS 38 | *haššamû  ana emūqīšu  u anāku  akû  adallal  kâšu* | *המהודר* – את כוחו (הוא מפאר), ואני, התשוש, אפאר אותך. | ירמיהו ט:כב | [equivalent] | the strong man praises his strength |
| NS 39 | *šahhû  ša ina īnī  nemerkû  (u) ina uznī  rūqu* | *הסופר*, אשר בעיניים מתמהמה, ובאוזניים רחוק – | – | [cognate] | the word: *rūqu* ~ רחוק |
| NS 44 | *ūmu  ištēn manâ-(ma)  uṣṣab  urqa* | (לזה) מוסיף היום מָנֶה אחד של *צהוב* (זהב), | – | [cognate] | the words: *manû* ~ מָנֶה; *urqu* ~ ירק |
| NS 44 | *ūmu  ištēn manâ-(ma)  uṣṣab  urqa* | (לזה) מוסיף היום מָנֶה אחד של *צהוב* (זהב), | תהלים סח:יד | [equivalent] | gold called "green / yellow": *urqu* ~ ירקרק |
| NS 45 | *u šuātu  ana pîšu  ul ubbal  ūmšu* | ולאותו (איש) אפילו מוץ אינו מביא יומו. | קהלת ט:יא | [equivalent] | no bread for the wise |
| NS 47 | *našâ () rēši  šarrahû  ela kâtu  tiʾûssina  mīnu* | נישא הראש, המתהדר! בלעדיך – מזונם מהו? | תהלים קמה:טו | [equivalent] | all are fed by the god |
| NS 48 | *muštāmû  muntalku  ahiz riddi  mannu  šāninka  (ina ilī)* | השוקל דבריו, הנמלך בדעתו, האוחז הגינות – מי מתחרה לך בין האלים? | שמות טו:יא | [equivalent] | "who is like you among the gods?" |
| NS 50 | *ikkar  īkīšu  mê šahluqti  itbalū(šū)-ma  uštānihu  inīlu* | איכר, אשר את סוללתו מי כיליון נטלו, והוא התייגע ושכב – | – | [cognate] | the word: *ikkaru* ~ אִכָּר |
| NS 51 | *lēʾû  itpēšu  bēl () mērešti () kitti  tapaqqissū-ma  ana nindagar* | רב־היכולת, הנבון, אדון החריש הנאמן, אתה מפקיד אותו בידי נִינְדַּגַר. | – | [cognate] | the word: *paqādu* ~ פקד |
| NS 52 | *manīt () mīšari  iddekkâššum-ma  ša īṣa  uhalliqu  irâbšu  māda?* | רוח־קלה של מישרים מתעוררת לו; אשר מעט איבד – גומל הוא לו הרבה?. | איוב מב:י | [equivalent] | the loss repaid with more |
| NS 54 | *ezib  zērašū-ma  lā ihalliqa  rēhu* | הותר את זרעה, ולא יאבד הנותר. | – | [cognate] | the word: *zēru* ~ זרע |

### Key findings
1. **Three ways to set many gods beside one** (ESM, NM, SYI): as names ("your name is Adad … your mention is Marduk"), as limbs ("your eyes are Enlil and Ninlil"), as an answer after a gap ("torch of the settlements – Dilbat"). In none do the other gods vanish: they bow, wait and receive light (ESM 19, 24, 82). No line says that all the gods are one.
2. **Why there are many names** (ESM 61–65): "you have set your names in every cult city". Deut 12:5 has the same verb and object, and one place.
3. **No "like"** (NM 9–32): limb and god stand side by side, without "like" and without a verb. Language had prepared it: the pupil is "the goddess of the eye", the palate "the heaven of the mouth" (11, 17b). In 33 the verb of the title is "gather": *taḫmum kala ilī*.
4. **The world is as small as a wedge** (ESM 9): to the god's look the circle of the earth does not reach one impression of the stylus.
5. **The god helps without being asked** (NS): nobody in it prays or gives thanks. The one "I" (38) counts itself among the helpless; the requests at the end are for a city (54) and for the speaker (55).
6. **The race is not to the swift** (NS 3–10, 41–45) beside Eccl 9:11: the runner, the warrior and the scholar without bread, all three; there chance decides, here the god.
7. **Reversal works both ways** (NS 6, 43–45): the armed man falls by a cripple, and the master of all scribal learning earns less than chaff while the accountant earns gold.
8. **"I set my foot on the neck"** (SYI 25) and Josh 10:24; "opened" weapons (SYI 16) and Ps 37:14, the same root; *bašmu* and *imtu* (SYI 11), both words of Deut 32:33.
9. **Knowledge for those who know** (SYI 36): the identifications are "names of goddesses, by mouth", and the uninitiated may not see them.

### Decisions
- **The refrain of ESM** stands as in §7.2: `זִכרך – מרדוך.`, 11 of 11. The stanzas open `שמך X – …`, with a dash after the name; stanza 26–29 has no *šumka* on the tablets, and none was added.
- *zikru* plural ("your names", ESM 16, 20, 63) is `זֵכֶר` in the singular (the plural reads "males"); each note or פירוק says so. "At his *zikru*" (ESM 81) `למאמרו`, as BG.
- *šalbābu* ESM 1 `*מחוכם*` (as the Theodicy), not `*הרוגש*`: it stands between two words of wisdom. A split by sense.
- **NM's frame:** `<limb>, אדון – <god>, …;`. NM 16 has the gods first, as the Akkadian. "(אדון)" that only some copies have is translated without a mark, and the פירוק says so.
- **SYI's gap** is ` – X.`; "Ištar GN" is `אשתר של GN`. *enlilat ninlilat* `אנליל היא, נינליל היא`. SYI 28–29 follow GPI 26–27 (the same lines, restored there from here); SYI 30–31 follow SYG word for word.
- NM 45 *labbu* `*תמרים יבשים*` with eBL ("like a lion" in **תרגומים**); NM 27 *tillû* `*חגור הקרב*`; NM 63 *binâtu* `*איברי*`.
- *mêsu* `מעך` (ESM 43, NM 53, SYI 11), as GPN's N; Nergal has `דרס`. *naḫarmuṭu* Š `מוגג`. *nêru* `קטל`, but `מוכה` of the gazelle that is still alive (NS 23).
- *gamāru* "hold in full" `כלל` (ESM 2, 67; SYI 7), against `גמר` of verdicts. *binûtu* of a person `בנוי`, *nabnītu* of stature `מבנה`.
- *munnarbu* `המהיר` (ESM 42, NS 9: the runner), as SL1b. *šalû* Š NS 18 `*נותן לו להימלט*`, with eBL. NS 44–45 *urqu* gold and *pû* chaff, with eBL; the pun with "mouth" is in **תרגומים**.
- ESM 87 is translated from the Sumerian by its echo in 88, tagged `{שומרית}`; *e₃* `הוציאו` beside *šūpâ* `גַּלּוּ`.
- eBL's lemma slips, noted or silently corrected in the פירוק: ESM 24, NS 17 *quʾʾû* "wait"; NM 12 *māšu* "twin", *šūru* "eyebrow"; SYI 18 *erbu* (read as "entry").

### Proposals
**Gate bugs (right word kept; all nine are reported by `verify`):** ESM 58 `קורבנות־התמיד` (*sattukku*): licence `satt?ukk`; ESM 86 `הפוקד` (*pāqidu*): licence `p[aā]qid`; ESM 87 `הגיבור` (Sumerian *ur-saĝ*): licence `ur-sa[gĝ]`; NM 40 `גומא` (*urbatu*): licence `urb[aā]t`; NM 62 `נוצתו` (*gappu*): licence `gapp`; NS 23, SYI 19 `רשת`, `רשת־ציד` (*pasuttu*, *alluḫappu*): licence `pasu[nt]t|alluhapp`; SYI 11 `תָּפוּחַ` "swollen" (*ṣemēru*; the gate reads "apple"): licence `ṣem[eēr]`; SYI 14 `מגן־עור` (*tukšu*, caught as `גן`): licence `tukš`.
**Strings:** *rikis têrēti ḫamāmu* `אסף את קשר ההוראות`; *tâmtu gallatu* `הים המתגלגל`; *ṣerret X aḫāzu / tamāḫu* `אחז ברסן / את רסן X`; *appa labānu* `ליטף אף`; *ina aggi libbi* `בקצף לב`; *kīma mê silḫāti* `כמו מי הזאה`; *manīt mīšari* `רוח־קלה של מישרים`; *rēḫānī ezēbu* `הותיר נותרים`; *ela kâtu mannu mīnâ ippuš* `בלעדיך – מי יעשה, ומה?`; *mimma šumšu*, *kal šumīšu* `כל אשר לו שם`.
**Wisdom:** *igigallu* `שכל` / `בעל־שכל`; *mērešu* `בינה`; *ṣurru* `טוחות`; *mitḫurtu* `*התאמה*` / of weapons `מפגש`; *epēšu* Gt, *itepšu* `*מומחה*`; *šummu* `*הגה*`; *riddu* `הגינות`; *muntalku* `נמלך בדעתו`; *muštāmû* `השוקל דבריו`.
**The god:** *rappu* `סד`; *kašūšu* `מַפֵּץ`; *miṭṭu* `אַלָּה` (as Enūma eliš; Review 4); *taḫtû* `תבוסה`, *sikiptu* `מפלה`; *kaškaššu* `תקיף`; *šupluḫu* `מפחיד`; *arāmu* `חיפה`; *ramīmu* `נהמה`; *qinnāzu* `שוט`; *lā māgiru* `סרבן`; *gašrūtu* `כבירות`; *kiššūtu* `שררה`; *ruʾubtu* `חרון`; *šaḫāḫu*, *parāru* `התפורר`; *radādu* `רדף`; *ḫašû* `ריסק`; *laʾātu* `בלע`; *sarāpu* `גמע`; *salātu* `ביתר`.
**The body:** *qimmatu* `בלורית`; *lamassat īni* `אֵלַת העין (האישון)`; *šūru* `גבה`; *kappi īni* `כנפי העין (העפעפיים)`; *šamê pî* `שמי הפה (החך)`; *nakkaptu* `רקה`; *napištu* "throat" `גרון`; *naglabu* `שכם`; *abunnatu* `טבור` (of a bow too); *matnu* `מיתר`; *sikdu* `*זרוע* (הקשת)`.
**The animals and the field:** *serrēmu* `חמור־בר`; *ṣabītu* `צבייה`; *pasuttu* `רשת`, *alluḫappu* `רשת־ציד`; *quppu* `כלוב`; *absinnu* `מענית`, *šerʾu* `תלם`, *apkīsu* `חריץ`; *ṣimru* `הון`; *išpikū* `אסמים`; *makūru* `דוברה`; *marturrû* `עגלונת`; *malāḫu* `מַלָּח`; *mēreštu* `חריש`.
**The needy:** *pāšilu* `זוחל`, *lāsimu* `רץ`; *ḫašḫāšu* `צולע`; *akû* `תשוש`; *dunnamû* `אביון`; *muqqu* `רפה`; *pētân birki* `פתוח־הברכיים`; *miḫiltu* `סימני־הכתב`; *tupšarrūtu* `אומנות הסופרים`.
**Names:** Dagān דָּגָן; Addu אַדּוּ; Palil פָּלִיל; Andurunna אַנְדוּרוּנָּה; Ganzer גַּנְזֵר; Šarur שָׁרוּר, Šargaz שַׁרְגַּז; *Nēr-ē-tagmil* translated, `"קטול, אל תחמול!"`; Šukūdu שׁוּכּוּדוּ; Lā-tarāk לָאתָרַךְ; Nunamnir נוּנַמְנִיר; Dilbat דִּלְבַּת; the Wagon הָעֲגָלָה; Ninsikila נִינְסִיקִילָה; Šimaliya שִׁימַלִיָּה; Ninninna נִינִּינָּה; Ereškigal אֶרֶשְׁכִּיגַל; Opis אוּפִּי; Ninabdubur נִינַבְּדוּבּוּר; Ninabzu נִינַבְּזוּ; Ammu אַמּוּ, Gattu גַּתּוּ (the Tigris, the Euphrates); Nindagar נִינְדַּגַר.
**Splits for the lead:** *šerʾu* `תלם` (BG) / `מענה` (Enūma eliš VII); *mêsu*; *šalbābu*.
**Open:** ESM 9 *dešši*, 12 *munāmī*, 28 *mitḫurtu*, 43, 46 *ēnûti*, 56 *šubtu*, 71 *kabbābī*, 73 *ībubu*; NM 17, 27, 45, 54–55, 61; SYI 9 *āšišat*, 12 *šelûti*, 15, 18, 21 *nardappu*, 22, 26–27; NS 6, 11 *abrāti*, 15, 18, 21 *lēḫu*, 32–33, 38–40, 42–45, 53.

## TH-B (2026-12-23): QN

173 entries, all drafted, with the head, the sections, and the paragraph on QN in `translation--intro.rtl.md`; project 10 is now complete (420 entries). **Readings, each a full pass:** (1) fidelity, Akkadian beside Hebrew, after the draft and again against the edition; (2) consistency (`lexmap QN`, `formulas`: the refrain 17 of 17, `verify`, `notes`, and the lemmas against `prec`); (3) the `>` lines alone.
**The English** was opened only after all 173 Hebrew lines stood on disk (so in one comparison, longer than 40 lines). All by one translator; nobody else has read it before the independent review (Review 4 below).

### Parallels index (TH-B)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| QN 4 | *haṣin  utulša  ritpāšu  ... [ ... ] ...* | חיקה הרחב מחבק … […] … | – | [cognate] | the word: *ḫaṣānu* ~ חֹצֶן |
| QN 12 | *ē tazzakrā  teslīta  [ana šan]ītim-ma  ilti* | אל תאמרו תחנון [אל] אֵלָה [אחרת]; | שמות לד:יד | [equivalent] | "no other": there no other god at all; here no other goddess, in a world full of them |
| QN 14 | *[ ... ]  ramānkinā-ma  [ ( ... ) ]  ē tabtaṭlā* | […] את עצמכן, […] אל תִּבָּטְלוּ; | קהלת יב:ג | [cognate] | the word: *baṭālu* ~ בטל, "to stop working" |
| QN 16 | *[tan]aššiqā?  qaqqara  pāniš () šiprīša* | תנשקו? את הקרקע לפני *מלאכתה*; | – | [cognate] | the word: *našāqu* ~ נשק |
| QN B+3 | *[eṭlu]  u ardatu  isurrū  i[mmellū]* | [עלם] ועלמה מסתחררים, [משחקים]; | זכריה ח:ה | [equivalent] | young men and women play in the street: the city at peace, before the one who neglected her comes in |
| QN B+10 | *[ ...  il]šu  ištaršu  inaddīšu* | [… אֵלוֹ], אֵלָתוֹ משליכה אותו; | תהלים עא:ט | [equivalent] | to be thrown away by one's god; there a plea against it, here it happens |
| QN B+12 | *šīha  lānšu  gammalā-ma  ikappap* | את גזרתו התמירה כמו *מקל כפוף* הוא כופף; | ישעיהו נח:ה | [cognate] | the word: *kapāpu* ~ כפף; the bent man as a stick, there as a reed |
| QN B+15 | *ittanall[a]k  qaddadāniš  kamât () ālīšu* | מתהלך הוא שחוח מחוץ לעירו; | תהלים לח:ז | [equivalent] | the sick or guilty man walks about bent |
| QN B+15 | *ittanall[a]k  qaddadāniš  kamât () ālīšu* | מתהלך הוא שחוח מחוץ לעירו; | ויקרא יג:מו | [equivalent] | he lives outside the settlement |
| QN B+17 | *lā išteʾʾâ  ašraša  pāniš  lā izzizzu* | אשר לא ביקש את מקומה, לפניה לא עמד – | דברים יב:ה | [equivalent] | to serve a god is to seek his place |
| QN B+20 | *lemniš  aptiš  ušīr  [š]uāti  išme* | ברעה בחלון הציצה, אותו שמעה; | מלכים ב ט:ל | [equivalent] | the woman who looks out of the window, a threat |
| QN B+22 | *barīrīta  rābiṣu[š]  išakkan-ma* | את בָּרִירִיתוּ כמו רוֹבֵץ היא שׂמה, | בראשית ד:ז | [cognate] | the word: *rābiṣu* ~ רובץ, the evil that lies in wait |
| QN B+23 | *ušanna  ṭēmāšu  [ ... ]* | משנה היא את טעמו […] | שמואל א כא:יד | [cognate] | the same idiom, *ṭēma šunnû* ~ שינה טעם: to go out of one's mind |
| QN B+25 | *[ul] īde  bāšata  šan[âm-ma  ... ]* | [אינו] יודע *בושה*, אחר […] | צפניה ג:ה | [cognate] | the same idiom, "does not know shame", with a cognate word |
| QN B+26 | *[mēr]ânûš?  ittanallak  [ ... ]* | עירום? מתהלך הוא […] | איוב כד:י | [equivalent] | naked he goes about |
| QN C+16 | *[šu]šmû  pîšin  [ ... ]* | להשמיע את פיהם […] | – | [cognate] | the words: *šemû* ~ שמע; *pû* ~ פה |
| QN C+18 | *[g]amār () šipṭīšin  elš[in  ... ]* | לגמור את משפטיהם, עליהם […] | – | [cognate] | the words: *gamāru* ~ גמר; *šipṭu* ~ משפט |
| QN C+22 | *enēna  rêma  rummâ  [ ... ]* | להעניש, לרחם, להרפות […] | – | [cognate] | the words: *rêmu* ~ רחם; *ramû* ~ רפה |
| QN C+24 | *ašar () uzzi  n[ash]ura  [ ... ]* | במקום (שיש בו) זעם – לפנות […] | חבקוק ג:ב | [equivalent] | to turn back in the middle of anger |
| QN C+26 | *ina qaqqar () pu[šq]i  q[āta  ṣabā]ta* | בקרקע המצוקה [ביד לאחוז] | תהלים עג:כג | [equivalent] | the god takes the man in distress by the hand |
| QN C+28 | *innanu () qabri  pālihša  [t]urra* | *מן* הקבר את היָרֵא אותה להשיב | – | [cognate] | the word: *qabru* ~ קבר |
| QN C+28 | *innanu () qabri  pālihša  [t]urra* | *מן* הקבר את היָרֵא אותה להשיב | תהלים ל:ד | [equivalent] | brought back from the grave |
| QN C+30 | *[b]ulluṭ () mīti  šub[ura?]  kešēra* | להחיות מת, את השבור? לתקן | – | [cognate] | the words: *mītu* ~ מת; *šebēru* ~ שבר |
| QN C+30 | *[b]ulluṭ () mīti  šub[ura?]  kešēra* | להחיות מת, את השבור? לתקן | תהלים קמז:ג | [equivalent] | the broken are mended |
| QN C+32 | *[b]alāṭa  arka  ana šēmîša  nadāna* | חיים ארוכים לשומע לה לתת | משלי ג:טז | [equivalent] | a female figure gives long life |
| QN C+32 | *[b]alāṭa  arka  ana šēmîša  nadāna* | חיים ארוכים לשומע לה לתת | – | [cognate] | the word: *arku* ~ ארך |
| QN C+53 | *ištiyûm-ma  šumša  siqraša  rabû* | הראשון – שמה, גדול זִכרהּ, | – | [cognate] | the word: *šumu*, *zikru* ~ שם, זכר |
| QN C+54 | *ša qadmiš  izkurūši  abu  dādūša  ānu* | אשר מקדם הזכיר לה האב, אהובהּ, אָנוּ: | שמות כ:כ | [cognate] | the idiom *šuma zakāru* ~ הזכיר שם |
| QN C+55 | *ninanna  šarrat () šamāmī* | נִינַנָּה, מלכת השמים, | ירמיהו ז:יח | [equivalent] | the same title, "Queen of Heaven" |
| QN C+60 | *[ša] ušarbûši  āliduš  ili () duranki* | [אשר בו] רומם אותה מולידהּ, אל דּוּרַנְקִי: | – | [cognate] | the word: *ālidu* ~ ילד |
| QN C+64 | *... () šamāmī  kadratu  ilat () rēmi* | … השמים, המתנשאת, אֵלַת הרחמים. | – | [cognate] | the word: *rēmu* ~ רחם, רחמים |
| QN C+70 | *[muterr]et zikri  ana sinniš  u sinništi  ana zikri* | [ההופכת] זכר לאישה, ואישה לזכר, | דברים כב:ה | [divergence] | what the Torah forbids is here the praise of a goddess |
| QN C+70 | *[muterr]et zikri  ana sinniš  u sinništi  ana zikri* | [ההופכת] זכר לאישה, ואישה לזכר, | – | [cognate] | the word: *zikaru* ~ זכר |
| QN D+4 | *[īp]uš-ma  enlil  ramānuš  ašābu* | עשה (אותה) אנליל לעצמו לשבת. | – | [cognate] | the word: *ašābu* ~ ישב |
| QN D+9 | *[u]llû  rēšāšu  šānin () ēkur* | מורם ראשו, מתחרה באֵכּוּר, | בראשית יא:ד | [cognate] | the high head of the temple; the word: *rēšu* ~ ראש |
| QN D+13 | *kayyāna  qerbāšu  mali  rīšāti* | תמיד קרבו מלא גיל; | – | [cognate] | the word: *malû* ~ מלא |
| QN D+18 | *ūmišam-(ma)  ipahhurūši  ilū  anunnakkū  malākiš  milka* | יום יום נאספים אליה האלים, האנונכי, להימלך עצה, | – | [cognate] | the word: *malāku* ~ נמלך |
| QN D+26 | *binti  nannāri  gašratu  nūg libbi enlil* | בת נַנָּר, הכבירה, *צהלת* לב אנליל, | – | [cognate] | the word: *bintu* ~ בת |
| QN D+33 | *kallat () pirigbanda  bēlet () eridu* | כלת פִּירִיגְבַּנְדָּה, גבירת אֶרִידוּ, | – | [cognate] | the word: *kallātu* ~ כלה |
| QN D+36 | *zimrūša  duššupū  rabû  taknûša* | מדובשת זִמרתה, גדול טיפוחהּ. | – | [cognate] | the words: *zimru* ~ זמרה; *duššupu* ~ דבש |
| QN D+39 | *mannu  kunnu  mal(a) šarrat-nippur  ilīšin* | מי מטופח כמו מלכת ניפור בין האלים שלהם? | שמות טו:יא | [equivalent] | "who is like …among the gods?" |
| QN D+41 | *liṭīb  elki  annâ-ma  zamāru  ištar* | ייטב עלייך הזמר הזה, אשתר! | נחמיה ב:ה | [cognate] | the idiom *ṭiābu eli* ~ טוב על, "to please" |
| QN D+41 | *liṭīb  elki  annâ-ma  zamāru  ištar* | ייטב עלייך הזמר הזה, אשתר! | תהלים קד:לד | [equivalent] | the song asks to please the one it is sung to |
| QN D+42 | *ai ipparku  mahrāki  likūn  zikrukki* | אל יחדל לפנייך, ייכון במאמרך! | – | [cognate] | the word: *kânu* ~ כון |
| QN D+48 | *šimî-ma  bēltu  kabattuk  lihd[i]* | שמעי, גבירה, כְּבֵדֵךְ ישמח, | – | [cognate] | the words: *šemû* ~ שמע; *kabattu* ~ כבד |
| QN D+49 | *līliṣ  libbuk  līterriš  nigû[ta]* | יעלוץ לבך, רינה ישאל, | שמואל א ב:א | [cognate] | the same verb with the same heart: *elēṣu* ~ עלץ |
| QN D+50 | *[libbila]kki  urru  hidûta  mūšu  tapšu[hta]* | [יביא] לך היום שמחה, הלילה מרגוע! | תהלים מב:ט | [equivalent] | day and night each bring their gift |
| QN E+5 | *karāna?  ṭāba  šikar šadî  [ ... ]* | יין? טוב, שכר הרים […] | – | [cognate] | the words: *ṭābu* ~ טוב; *šikaru* ~ שכר |
| QN E+6 | *šikara  matqa  [k]urunna  [e]b[b]a  ...* | שכר מתוק, סובא מובחר, צח, … | – | [cognate] | the word: *matqu* ~ מתוק |
| QN E+11 | *liptiqū  kurunna  š[i]tâ  šitâ-ma* | יגמעו סובא מובחר! שתו, שתו! | שיר השירים ה:א | [cognate] | "drink, drink!": the call at a feast; the word: *šatû* ~ שתה |
| QN E+13 | *...  linnabā-ma?  zīm[ū]ku[n]* | … *יזהר* זִיוְכֶם, | – | [cognate] | the word: *zīmu* ~ זיו |
| QN E+21 | *ša uruk  [qita]bbî  šulumšu* | של אורוך – *אמרי תמיד* את שלומה, | תהלים קכב:ו | [equivalent] | "say its peace": a blessing asked for a city |
| QN E+21 | *ša uruk  [qita]bbî  šulumšu* | של אורוך – *אמרי תמיד* את שלומה, | תהלים קכב:ט | [equivalent] | after its peace, its good, in the same order |

### Key findings
1. **One goddess and no other, in a world full of goddesses** (QN 11–12): "turn to no other god, say no plea to another goddess". The wording stands close to Exod 34:14; the reason is not that the others do not exist, but what this one does to those who neglect her.
2. **The neglectful man** (QN B+4–B+26): he did not feed the goddess and did not bow. His own god and goddess throw him away, his family is far, his city turns from him, he walks bent outside the walls, and his mind is changed (*ṭēma šunnû* = 1 Sam 21:14). Religion is told here as a man's whole social life coming apart.
3. **The demoness at the window** (QN B+18–B+22): the punishment is sent as a woman who looks in, listens, and "pours a chill". Cf. 2 Kgs 9:30.
4. **"No one can"** (QN C+3–C+35, 17 times): a list of divine powers in infinitives; among them to rage *and* to turn back, to take by the hand in distress, to bring back from the grave.
5. **Names are gifts** (QN C+52–C+75): Anu, Enlil and Ea each give the goddess a name with a power in it, and a fourth follows. The first is "Queen of Heaven" (Jer 7:18).
6. **She turns man to woman and woman to man** (QN C+70), told as praise.
7. **The gods run to her house for their share** (QN D+18–D+24): the temple in Nippur as the place where the gods themselves are fed and ranked.
8. **The hymn speaks of itself** (QN D+41–D+44): may it please her, may it serve as a dirge where there is mourning and as a delight where there is a glad heart.
9. **It ends in a drinking party** (QN E+5–E+14) and with a blessing on two cities, "say its peace" (E+21, Ps 122).

### Decisions
- **The women addressed** (1–16): plural imperatives in the ordinary masculine form, as GPI 226–245; the feminine suffixes stay (`לבכן`). A note at QN 1 says so.
- **The refrain** *mamman ul ileʾʾi* `איש לא יוכל […]`, unchanged from §7.2; its end is lost in all copies.
- *bāštu* B+25 `*בושה*` against `הדר` (B+9), split by sense. *kânu* D `טיפח` / *kânu* G `ייכון`. *mala* `כדי מידתה` C+38.
- *bābu* `פתח` against *abullu* `שער` (EB 93, 94) where the two stand side by side.
- Cruxes, marked in the line: B+8 *malû* (eBL's lemma is *mēlulu*), B+16 *ziqnu* "beard", B+19 *kilīlu* taken as the demoness Kilīli, C+12 and D+3 *rēšēti*, C+28 *innanu*, D+40 *yammina* (eBL "seven").

### Proposals
**Gate bug:** QN D+29 `אהובת` (*rûmtu*): licence `r[uû]mt`.
**Words:** *egû* `הסיח דעת`; *baṭālu* N `נבטל`; *ramāmu* `נהם`; *kapāpu* `כופף`; *gamlu* `מקל כפוף`; *qūlu* `דומייה`; *enūtu* `כהונה`; *šibirru* `מקל־רועים`; *mēsū* `טקסי־הפולחן`; *malkātu* `נסיכות`; *uddû* `סימן`; *šiknat napišti* `בעלת הנפש`; *taknû*, *taknītu* `טיפוח`; *zimru* `זמרה`; *duššupu* `מדובש`; *ayyakku* `המקדש`; *nigûtu* `רינה`; *tapšuḫtu* `מרגוע`; *kurunnu* `סובא מובחר`; *matqu* `מתוק`; *patāqu* "drink" `גמע`; *elēṣu* `עלץ`; *ṣerḫu* `קינה`; *mitḫāriš* `כאחת`; uncertain: *šitqu* `*מחיצה*`, *duʾʾudu* `*מלטף*`, *nūgu* `*צהלה*`.
**Idioms:** *ṭēma šunnû* `שינה את טעמו`; *libbāti malû* `מלא עברה`; *šulma qabû* `אמר את שלומה`.
**Names:** Šiduri שִׁידוּרִי; Uzumua אוּזוּמוּאָה; Kilīli כִּילִילִי; Barīrītu בָּרִירִיתוּ; Ninanna נִינַנָּה; Minu-anna מִינוּ־אַנָּה; Minu-ulla מִינוּ־אוּלָּה; Ne-anna נֶאַנָּה; Zannaru זַנָּרוּ; Anunu אֲנוּנוּ; Ninšiku נִנְשִׁיכּוּ; Namraṣīt נַמְרַצִּית; Duranki דּוּרַנְקִי; Ebaradurgara אֵבַּרַדוּרְגַרָּה; Amazilla אַמַזִילָּה; Pirigbanda פִּירִיגְבַּנְדָּה; Eridu אֶרִידוּ; *zarbābu* זַרְבָּבּוּ.
**Open** (every line with `*…*` or `?` in the Hebrew): 2, 6, 16, B+7, B+11, B+12, B+16, B+18, B+24, B+25, B+26, C+12, C+28, C+30, C+36, C+39, C+40, C+58, C+62, C+73, C+74, D+1, D+2, D+3, D+6, D+7, D+12, D+14, D+26, D+32, D+39, D+40, D+46, E+5, E+7, E+12, E+13, E+15, E+16, E+20, E+21, E+22.

## Review 4 (2026-12-23, independent reviewer; all 420 lines)
**Pass 0, blind:** NS (55), NM (68), ESM (88) and QN from C+2 on, one short line each, written from the Akkadian and the lemmas alone and saved before any Hebrew, note, `project.md` or English of projects 10 and 11 was opened. `renderings.md` §7 had been read first, as the brief asks. SYI and QN 1–B+26 were not read blind.
**`>` lines changed: 37 of 420** – fidelity 14, consistency 4, the Hebrew 19. The count is by the kind of fault: the lines were read against the Akkadian, then by `lexmap` and a script (**פירוק** against line), then alone, but many faults of the last two kinds were already seen in the first reading. The index rows follow the new lines. `translation.rtl.md` is not rebuilt: until `build TH`, `verify TH` reports the mismatch.

**Notable changes**
- QN C+24, D+43, D+44: `במקום הזעם`, `במקום תאנייה`, `במקום טוב כבד` → `במקום (שיש בו) …`: it read "instead of" (*ašar* "where"); the intro had copied the misreading.
- QN B+7: `לא *התכופף*` → `לא *התכופפתי*`: *ekpû* is the first person, as *anāku* beside it.
- QN B+12: `תמיר גופו – … הוא נכפף` → `את גזרתו התמירה … הוא כופף`: *šīḫa lānšu* is the object, the verb is G.
- QN 1: `הרימו, שידורי` → `הרימו את שידורי`: an object, not a single woman addressed in the plural.
- QN C+57: `הפרועה, אימה` → `הפרועה באימה` (accusative of relation).
- SYI 26: `שבעה חלקי אחים` → `חלק שבעה אחים`: "the share of seven brothers".
- NS 50: `מיוגע ושוכב` → `התייגע ושכב`; NM 56: `אתה משליך` → `השלכת` (preterites).
- NS 49: *ḫašikku* `אילמים` → `חירשים`: "deaf", not "mute".
- ESM 12: *munāmī* `*לרווחה*` → `*בנועמו*` ("loveliness" or "abundance" in the dictionaries), *asmu* `ההולם`, as EB 146.
- ESM 24: `לדברו` → `לדבריו`; ESM 63: `כולם` deleted (a second "all" the line lacks); ESM 46: `*המחליפים*` ("exchangers") → `*ההפכפכים*`.
- ESM 72: *miṭṭu* `מִתּוּמְךָ` → `אַלָּתְךָ`, Enūma eliš's word.
- NM 5: `לקחת` ("to take") → `לָקַחְתָּ`; NM 24: *šākin* `המחולל` → `הַשָּׂם`, as everywhere else; NM 55: `אֲרַלּוּ`, as EB 94.
- NS 1: `מעבר הרציף` ("beyond the pier") → `מַעְבַּר`.

**Notes and intro:** sentences that made the hymns say that all the gods are one, or that every city worships Marduk under another name, are gone (ESM head, 21, 63; NM 24, 33; the intro; Key findings 1–3); so are remarks that no line and no source on disk carries (NM 30, 31, 37; QN 12, D+6), "the only request" of NS (55 asks too), and "what only she can do" of QN (the end of the refrain is lost; "but she" is eBL's restoration).

**Open:** QN C+22 *enēna* "to punish" (eBL's lemma, our line) or "to grant favour" (Foster); QN B+25 *bāštu* `*בושה*` beside `הדר` (B+9), and with it the parallel of Zeph 3:5; NS 33, who sets the offerings; NS 38 *ḫaššamû* "splendid" or "weak" (eBL's notes differ); NM 33, how *zikir šumīka bēlu* is divided.
**For the lead, collisions left:** *andullu* / *tabīnu* `סוכה`; *gērû* (SYI 11) / *zāmânû* (ESM 47) `יריב`; *riksu* / *kiṣru* `קשר`; *parāru* / *šaḫāḫu* `התפורר`; *bāštu*.
**Words that stand elsewhere:** `במקום` before a noun, "where", reads "instead of": GPN 184. `עמך` "with you" unvocalized: DA 22, 59, 63, MD aii7′.
