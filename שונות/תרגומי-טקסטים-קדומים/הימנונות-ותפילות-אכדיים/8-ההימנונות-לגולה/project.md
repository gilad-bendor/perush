# The great hymns to Gula (`8-ההימנונות-לגולה/`, key GU)

Round 12 run 5, opened 2026-12-23. Tool: `../hymn_tools.py verify|build GU`; renderings: `../renderings.md` (§7 is this run's table).

## Scope and base
BG: Bullussa-rabi's hymn, eBL `L/3/7` (ed. Zs. J. Földi, tr. B. R. Foster), whole. SYG: the syncretistic hymn, eBL `L/3/12` (ed. and tr. E. Bennett). Left out by the rule: SYG 42–48, 53–A+9, A+33–A+52, B+16–C+6.

**The rule for leaving out** (`hymn_tools.py base all` prints it). A line is readable when at least 60 % of its words stand outside brackets and gaps, and at least two do. A prayer or hymn is left out when it has fewer than ten lines or under half of its lines are readable. Out of a taken text: a stretch of five or more lines that begins and ends unreadable, less than a third of it readable, never two readable lines in a row.

**Numbering:** eBL's labels, behind the text's code (`SI2.44`).

## GU (2026-12-23): BG, SYG

379 entries, all drafted (BG 200, SYG 179), with the heads, the sections and `translation--intro.rtl.md`. **Readings, each a full pass:** (1) fidelity, Akkadian beside Hebrew, line by line; (2) consistency (`lexmap BG SYG`, `formulas`, `verify`, `notes`); (3) the `>` lines alone.
**The English:** opened only after the Hebrew of those lines stood on disk; but the batches compared were larger than a section: BG 1–53, 54–129, 130–169, 170–200; SYG 1–52, A+10–A+74, A+75–A+108, A+109–A+139, B+1–C+15. All by one translator; nobody else has read it before the independent review (Review 3 below).

### The names of SYG (Sumerian form → Hebrew; fixed before the first line)
**Goddesses and gods:** Ninisin(a) נִינְאִיסִינָה; Lugaldimmerankia לוּגַל־דִּימֶר־אַנְקִיָּה (Enūma eliš); Panunnaki פָּנוּנַּכִּי; Ninbaragesi נִינְבַּרַגֶסִי; Zarpānītu צַרְפָּנִיתוּ; Eru(a) אֵרוּ; Ama אַמַה; Mamê מָמִי; Asar-alim אֲסַר־אָלִים; Amautuanki אֲמַאוּתוּאַנְקִי; Šuzianna שׁוּזִיאַנָּה; Namma נַמָּה; Šuzabarku שׁוּזַבַּרְכּוּ; Ninkarnunna נִינְקַרְנוּנָּה; Utaʾulu אוּתַאוּלוּ; Ninsun נִינְסוּן; Ningirim נִינְגִּירִימָה (as Maqlû); Nintinugga נִינְתִּינוּגָּה; Ninkarrak נִינְכַּרַּכּ; Kurribba כּוּרִיבָּה; Memê מֵמֶה; Memesigga מֵמֶסִיגָּה; Amašuḫalbi אֲמַשׁוּחַלְבִּי; Udugsigga אוּדוּגְסִיגָּה; Lammasigga לַמַּסִיגָּה; Dingirmaḫ דִּינְגִּירְמַח; Ninmaḫ נִינְמַח; Ninšar נִינְשַׁר; Sigzaginna סִיגְזַגִינָּה; Bēlet-ilī בֵּלֶת־אִילִי; Ningal נִינְגַּל; Ningikuga נִינְגִיכּוּגָה; Aya אַיָּה; Ulsigga אוּלְסִיגָּה; Nineumuša נִינְאֵאוּמוּשָׁה; Ninzilzille נִינְזִילְזִילֶה; Ninegal נִינֶגַל; Ninlil נִינְלִיל; Ninigara נִינִיגַרָה; Ungal-Nibru אוּנְגַל־נִיבְּרוּ; Ninnuattim נִינּוּאַתִּים; Ninpanigingarra נִינְפָּנִיגִינְגַרָּה; Qibî-dumqī קִיבִּי־דוּמְקִי; Ukulla אוּכּוּלָּה; Namtar נַמְתָּר; Šarrat-Dēr מלכת דֵּר; Bau בָּאוּ; Lugalnirgal לוּגַלְנִירְגַל.
**Temples and gates:** Egišnugal אֵגִּשְׁנוּגַל; Ebabbar אֵבַּבַּר; Eḫili-Inanna אֵחִילִי־אִינַנָּה; Esagil אֵסַגִּיל; Kasilimma כַּסִילִימָּה; Kaḫilisu כַּחִילִיסוּ; Eumuša אֵאוּמוּשָׁה; Eturkalamma אֵתוּר־כַּלַמָּה; Enamtila אֵנַמְטִילָה; Enamḫe אֵנַמְחֶה; Esabad אֵסַבַּד; Ekitušgirzal אֵכִּיטוּשׁ־גִּירְזַל; Ezida אֵזִידָה; E-ibbi-Anu אֵ־אִבִּי־אָנוּ; Egallammalugal אֵגַלַּמַלוּגַל; Edubba אֵדוּבָּה; Emeteursag אֵמֶטֶאוּרְסַג; Ḫursagkalamma חֻרְסַגְקָלַמָּה; Ekurnizu אֵכּוּרְנִיזוּ; Emeslam אֵמֶסְלָם; Euruamaki אֵאוּרוּאַמַכִּי; Edimgalanna אֵדִימְגַלַנָּה; Egissubidugga אֵגִיסוּבִּידוּגָּה; Egula אֵגוּלָה; Egainunšaršar אֵגַאִינוּנְשַׁרְשַׁר; Eigikalamma אֵאִיגִיכַּלַמָּה; Ezibatila אֵזִיבַּטִילָה; Egašantinna אֵגַשַׁנְטִינָּה; Ekinašatenna אֵכִּינַשַׁטֶנָּה; Ekiur אֵקִי־אוּר; Ešumeša אֵשׁוּמֶשָׁה; Ebaradurgarra אֵבַּרַדוּרְגַרָּה; Eurusagga אֵאוּרוּסַגָּה; Enigalapsubianus אֵנִיגַלַפְּסוּבִּיאַנוּס; Eʾeʾanki אֵאֵאַנְקִי; Ešagara אֵשַׁגַרָה; Esikilla אֵסִיקִילָה; Edadaglal אֵדַדַגְלַל; Ešeb אֵשֶּׁב; Enunmaḫ אֵנוּנְמַח; Enamzu אֵנַמְזוּ; Edimgalkalamma אֵדִימְגַלְכַּלַמָּה; Eḫalanki אֵחַלַנְכִּי; Duku דּוּכּוּ; Duranki דּוּרַנְקִי; lalgar לַלְגַר; Ganzer גַּנְזֵר. BG: Eninnu אֵנִינּוּ; Ekašbar אֵכַּשׁבַּר.
**Places:** Dunni-sāʾidu דּוּנִּי־סָאִידוּ; Marda מַרְדָּה; Damru דַּמְרוּ; Šandalipur שַׁנְדַלִיפּוּר; Šadunni שַׁדוּנִּי; Larak לָרַךְ; Parak-Māri פָּרַכְּמָארִי; Malgium מַלְגִּיּוּם; Dadmuš דַּדְמוּשׁ; Diniktu דִּינִיכְּתוּ; Adab אֲדַב; Dēr דֵּר.

### The praise of the husband and of the goddess (BG; fixed before the first line, one Hebrew per lemma)
| Lemma | Hebrew | Lemma | Hebrew |
|---|---|---|---|
| *gašru* | כביר | *mugdašru* | אדיר |
| *dannu*; *dannūtu* | חזק; חוזק | *emūqu* | כוח |
| *abāru* | איתנות | *umāšu* | היאבקות |
| *qarrādu* | גיבור | *dapīnu* | עריץ |
| *ezzu* | זועם | *šamru* | סוער |
| *nêru* | קטל | *diāšu* | דש |
| *kašādu* (an enemy, mountains) | כבש | *kašādu* (a victory) | השיג |
| *šīḫu* | תמיר | *šaqû* | גבוה |
| *elû* | רם | *ṣīru* | נשגב |
| *šurbû* | מרומם | *šūturu* | יתר |
| *šūtuqu* | העולה על | *ašarēdu* | ראשון |
| *etellu* | נגיד | *bēlu* | אדון |
| *šūpû* | רב־יפעה | *šarḫu*; *šurruḫu* | הדור; מהודר |
| *nebû* | זוהר | *nawru* | בהיר |
| *puggulu*; *gapšu* | עצום | *kunnû*; *kanû* D | מטופח; טיפח |
| *namurratu* | נוראות | *melammu* | זוהר |
| *namrirrū* | נגהות | *puluḫtu* | אימה |
| *qablu*; *tāḫāzu*; *tamḫāru* | קרב; מלחמה; מערכה | *ṣāltu*; *tuqumtu*; *anantu* | ריב; תגרה; מדון |
| *ayyābu*; *zāʾiru*; *zayyāru* | אויב; שונא; צורר | *ūmu* (storm); *abūbu* | סערה; מבול |
| *mummilu* | מסעיר | *nakāpu* | ניגח |
| *kuzbu*; *ulṣu*; *lulû* | עגבים; עליצות; חמדה | *ḫību* | חביב |
| *ḫāwiru*; *mutu*; *rāmu* | אִישִׁי; בעלי; אהובי | *ḫīrtu*; *aššatu* | אישה בחירה; אשת |

### Parallels index (GU)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| BG 1 | *iltu leʾât ina gimir ilī āšib parakkī* | האֵלָה רבת־היכולת מכלל האלים יושבי הדוכנים – | – | [cognate] | the word: *ašābu* ~ ישב |
| BG 2 | *etellēku bēlēku šūpâku u ṣīrāku* | נגידה אני, גבירה אני, רבת־יפעה אני ונשגבה. | משלי ח:יד | [equivalent] | a woman who praises herself in the first person, title after title: a shared motif |
| BG 5 | *ina šamê kakkabī ina erṣeti rabi zikrī* | בשמים – כוכבי, בארץ – גדול זִכרי; | תהלים קלה:יג | [cognate] | *zikru* ~ זכר: the name as what is spoken of |
| BG 6 | *ṭābat hissatī šulmu balāṭu* | טובה הזכרתי: שלום, חיים; | – | [cognate] | the words: *ṭiābu* ~ טוב, *šulmu* ~ שלום |
| BG 10 | *dapīnu mudaʾʾiš zāʾeri* | עריץ, הַדָּשׁ שונאים, | מיכה ד:יג | [cognate] | *diāšu* ~ דוש: threshing as war |
| BG 11 | *hātû ayyābi mušzīz kīni* | המכה אויב, המעמיד נאמן, | – | [cognate] | the word: *ayyābu* ~ אויב |
| BG 19 | *ulli rēšīšu ( ... ) irāmanni* | העלה את ראשו … אוהב הוא אותי; | – | [cognate] | the word: *rēšu* ~ ראש |
| BG 20 | *ana kallūtīšu ( ... ) īhiranni* | להיות כלתו … בחר אותי; | – | [cognate] | the word: *kallātu* ~ כלה |
| BG 21 | *têrēt ešarra ... ana qātīya umanni* | את הוראות אֵשַׁרָּה … מָנָה אל ידיי, | – | [cognate] | the word: *manû* ~ מנה |
| BG 27 | *ellu? nūr šamê nābû alāla* | טהור?, אור השמים, הקורא "הֵידָד", | ישעיהו טז:י | [equivalent] | *alāla*, the cry of those who work the field, like הידד; a field without it is waste |
| BG 29 | *rēdû rīmu šaqû rēšu* | הנוהג, רְאֵם, גבוה ראש, | – | [cognate] | the words: *rīmu* ~ ראם, *rēšu* ~ ראש |
| BG 30 | *ṣābit ellu ... pāṣid abnī muallid ašnan* | האוחז טהור …, המבקע אבנים, המוליד דגן, | – | [cognate] | the words: *abnu* ~ אבן, *alādu* ~ ילד |
| BG 32 | *muṭahhid nišī apâti mušēšib tīlī nadûti* | הממלא בשפע את האנשים הרבים, המושיב תילים נטושים, | ישעיהו נח:יב | [equivalent] | settling abandoned mounds again: there the work of men, here of the god; the words *tīlu* ~ תל, *ašābu* Š ~ הושיב |
| BG 35 | *pētât šerʾi muštēširat namāri* | הפותחת את התלם, המיישרת את אור־הבוקר, | ישעיהו כח:כד | [cognate] | *petû* ~ פתח, of opening the ground by the plough |
| BG 37 | *ruʾūmat kakkabī idāt erēši* | אהובת הכוכבים, סימני החריש, | – | [cognate] | the word: *erēšu* ~ חרש |
| BG 38 | *šāpikat imrî ana alpī* | העורמת מספוא לשוורים, | – | [cognate] | the word: *šapāku* ~ שפך |
| BG 39 | *nādinat damiqti ana ikkari* | הנותנת חסד לאיכר, | – | [cognate] | the word: *ikkaru* ~ איכר |
| BG 40 | *bēlet quppi zēri epinni harbi kakki u rēdî* | גבירת תיבת הזרע, המחרשה, מחרשת־הַנִּיר, *המטה* והנוהג, | – | [cognate] | the word: *zēru* ~ זרע |
| BG 41 | *muttabbilat ašli ammat qanâti ginindanakki* | הנושאת חבל, אַמַּת קנים, מוט־מידה, | יחזקאל מ:ה | [cognate] | *ammatu* ~ אמה, *qanû* ~ קנה: the reed and the cubit in the hand of the heavenly measurer |
| BG 41 | *muttabbilat ašli ammat qanâti ginindanakki* | הנושאת חבל, אַמַּת קנים, מוט־מידה, | זכריה ב:ה | [equivalent] | the measuring rope in his hand |
| BG 42 | *šiprussa nāšât qantuppi ēpišat nikkassī* | במלאכתה נושאת קנה־לוח, עושה חשבון – | – | [cognate] | the word: *našû* ~ נשא |
| BG 43 | *ummu nanše bēlet kudurri anākū-ma* | האֵם נַנְשֶׁה, גבירת אבן־הגבול – אני! | משלי טו:כה | [equivalent] | the boundary of the field stands under the god's care |
| BG 45 | *labiš namurrati u melammi* | לבוש נוראות וזוהר, | תהלים קד:א | [cognate] | *labāšu* ~ לבש: the god clothed in splendour |
| BG 46 | *muraʾʾib šamê u erṣeti šaqû ina igīgī* | המרעיד את השמים והארץ, הגבוה באיגיגי, | חגי ב:ו | [equivalent] | the god who makes heaven and earth shake |
| BG 48 | *hāʾiṭ elât šamê bāri šupul erṣeti* | החוקר את מרומי השמים, הבוחן את עומק הארץ, | משלי כה:ג | [equivalent] | the height of heaven and the depth of the earth, there beyond searching out, here searched by the god |
| BG 50 | *hāmim nēmeqi rapaš uzni* | האוסף חוכמה, רחב האוזן, | מלכים א ה:ט | [equivalent] | wide of ear, as Solomon is wide of heart; the word *uznu* ~ אוזן |
| BG 52 | *rākib šārī gimrīšunu bēl qabli u tāhāzi* | הרוכב על כלל הרוחות, אדון הקרב והמלחמה, | תהלים יח:יא | [cognate] | *rakābu* ~ רכב: the god who rides on the winds |
| BG 53 | *ūmū rabûtu zīmū ruššûtu bēl bēlī ninazu* | סערות גדולות, זיו אדמדם – אדון האדונים, נִינַאזוּ. | דברים י:יז | [equivalent] | lord of lords |
| BG 59 | *itûʾa ul innettiq* | גבולי לא ייעבר, | ירמיהו ה:כב | [equivalent] | the boundary a god has set and none crosses |
| BG 61 | *ṣīt pîya ul uštapella* | מוצא פי לא ייהפך; | תהלים פט:לה | [cognate] | *ṣīt pî* ~ מוצא שפתי: what has gone out of the god's mouth is not changed; the god speaks in the first person |
| BG 65 | *mārāku kallāku hīrāku u abarakkāku* | בת אני, כלה אני, אישה בחירה אני וסוכנת אני, | ישעיהו כב:טו | [equivalent] | *abarakku*, the one set over the house: a goddess counts it among her titles |
| BG 67 | *ninkarrak bēlet milki anākū-ma* | נִינְכַּרַּכּ, גבירת העצה – אני! | משלי ח:יד | [equivalent] | counsel is hers, in the first person |
| BG 73 | *ašarēd qarrād šīh etel zikar namir (u) šūpu* | ראשון, גיבור, תמיר, נגיד, זכר, בהיר ורב־יפעה, | – | [cognate] | the word: *zikaru* ~ זכר |
| BG 79 | *asâkū-ma bulluṭa aleʾʾi* | רופאה אני; להחיות אני יכולה. | שמות טו:כו | [equivalent] | a god who says "I am a physician" in the first person |
| BG 79 | *asâkū-ma bulluṭa aleʾʾi* | רופאה אני; להחיות אני יכולה. | דברים לב:לט | [equivalent] | "I make alive … I heal": there with "I kill", here only the healing |
| BG 80 | *našâku šammī kullassunu anessi murṣa* | נושאת אני עשבים כולם, מרחיקה חולי. | שמות כג:כה | [equivalent] | the god who takes sickness away |
| BG 82 | *našâku masdara ša šalāmi* | נושאת אני *להב* של שלמות. | – | [cognate] | the word: *šalāmu* ~ שלם |
| BG 84 | *ellu riksī simma unāh* | טהורה תחבושתי; לפצע אני נותנת מנוח. | ישעיהו א:ו | [equivalent] | the wound bound up and softened: there it was not, here it is (84–85) |
| BG 85 | *rabbu ṣindī marṣa upaššah* | רכה חבישתי; חולה אני מרגיעה. | תהלים קמז:ג | [equivalent] | the god who heals and binds up |
| BG 86 | *ina nīš īnīya mītu iballuṭ* | בנשיאת עיניי – יחיה המת, | ישעיהו כו:יט | [equivalent] | the dead live by the god; the word *mītu* ~ מת |
| BG 88 | *rēmēnâku gammalāku tayyārāku u ...* | רחומה אני, חומלת אני, שָׁבָה (מכעסי) אני ו…; | שמות לד:ו | [cognate] | *rēmēnû* ~ רחום: a row of titles of mercy, spoken by the god of himself |
| BG 93 | *gašru rāš emūqi itût kūn libbi enlil* | הכביר, רב־הכוח, בחיר לבו הנכון של אנליל, | תהלים נז:ח | [cognate] | *kūn libbi* ~ נכון לבי: there the man's heart, here the god's, out of which he chooses |
| BG 96 | *hīpu ša kuzba zaʾnu (u) lulâ malû* | החביב, אשר עטור עגבים ומלא חמדה, | – | [cognate] | the word: *malû* ~ מלא |
| BG 106 | *erêm enša dunnamâ ušašra* | מרחמת אני על חלש, אביון אני מעשירה. | שמואל א ב:ז | [equivalent] | the god makes the poor rich |
| BG 106 | *erêm enša dunnamâ ušašra* | מרחמת אני על חלש, אביון אני מעשירה. | תהלים קיג:ז | [equivalent] | the poor man raised; the word *rêmu* ~ רחם |
| BG 108 | *ana mušteʾʾi alkakātīya ušeššer urha* | למבקש את הליכותיי מיישרת אני דרך. | משלי ג:ו | [cognate] | *urḫa šūšuru* ~ יישר אורח: for the one who seeks the god's ways the god makes the way straight; both roots |
| BG 109 | *šurbūtu mārat āni ummu bau napšat nišī anākū-ma* | המרוממת, בת אָנוּ, האֵם בָּאוּ, נֶפֶשׁ האנשים – אני! | – | [cognate] | the word: *napištu* ~ נפש: she is the life of the people |
| BG 112 | *muzaʾʾir abūbi* | המסחרר את המבול, | בראשית ו:יז | [equivalent] | *abūbu* ~ מבול: not an event but a weapon in the god's hand |
| BG 114 | *rēmēnû supî išemmi* | הרחום, השומע תחינות, | תהלים סה:ג | [cognate] | *šemû* ~ שמע: the god who hears prayer |
| BG 115 | *ragga ayyāba ušemmi! ṭiṭṭiš* | רשע ואויב הוא עושה לטיט, | תהלים יח:מג | [cognate] | *ṭiṭṭu* ~ טיט: the enemy made into mud |
| BG 116 | *šuršī kullat lā māgirī iqammi abiš* | את שורשי כלל הסרבנים הוא מבעיר כמו קני־סוף – | מלאכי ג:יט | [equivalent] | the fire that burns the wicked to the root; the word *šuršu* ~ שורש |
| BG 121 | *šūsumāku ina damqāti* | הולמת־מאוד אני בין הנאות; | שיר השירים ב:ב | [equivalent] | beautiful "among" the others: there the lover says it, here she herself |
| BG 123 | *ana bēli ša ilī ašarēdi erreddi* | אל אדון האלים, הראשון, אני מובלת. | תהלים מה:טו | [equivalent] | the bride led to the king |
| BG 133 | *apir šamê kīma agê* | חובש הוא שמים כמו כתר, | תהלים קד:ב | [equivalent] | the god dressed in the world: there light and sky, here the sky as his crown |
| BG 134 | *šēnu erṣeta kīma šēni* | נוֹעֵל הוא את הארץ כמו נעל; | ישעיהו סו:א | [equivalent] | heaven above, the earth under the foot: there throne and footstool of one who sits, here crown and sandal of one who stands |
| BG 137 | *etellu ... aruh duššu nuhša* | נגיד …, מהיר, מודשא שפע, | – | [cognate] | the word: *dešû* ~ דשא |
| BG 139 | *uldanni antu kīniš ukannânni* | ילדה אותי אַנְתּוּ, בנאמנות טיפחה אותי; | – | [cognate] | the word: *alādu* ~ ילד |
| BG 143 | *ina athê(ya) ušātiranni* | בין אַחַי נתן לי יתרון. | – | [cognate] | the word: *atāru* ~ יתרון |
| BG 149 | *ezzu nāʾeru šadû rāhiṣ tâmti* | הזועם, הקוטל הר, השוטף ים, | חבקוק ג:ח | [equivalent] | the warrior god's fury against mountain and sea |
| BG 161 | *[šuk]ānīya zaʾināku* | בתכשיטיי עטורה אני, | ישעיהו סא:י | [equivalent] | the bride and her jewels |
| BG 165 | *ina šadāhīya kuzbu inalluš* | בפסיעתי עגבים יורדים כמו טל; | שיר השירים ה:ב | [equivalent] | dew in a song of love: there on the lover's head, here from the step of the goddess |
| BG 168 | *[š]a kī yâti ul ibašši* | מי שכמותי – אין! | ישעיהו מו:ט | [equivalent] | "there is none like me": there no other god, here no other beloved |
| BG 171 | *apir agâ ša qarnī karpaṣāti* | חובש הוא כתר של קרניים *נאדרות*, | – | [cognate] | the word: *qarnu* ~ קרן |
| BG 178 | *rēmēnâkū-ma ašemmi rūqiš* | רחומה אני, ושומעת מרחוק; | תהלים יח:ז | [equivalent] | the god hears from far away |
| BG 179 | *mīta ultu erṣeti utarra* | מת מן הארץ אני משיבה. | תהלים ל:ד | [equivalent] | the god who brings a dead man back from the netherworld |
| BG 181 | *ahâṭ anha abarri marṣa apetti simma* | חוקרת אני עייף, בוחנת חולה, פותחת פצע – | – | [cognate] | the word: *petû* ~ פתח, of a wound |
| BG 183 | *asâku bārâku āšipāku nikkassī arê! hīṭāku* | רופאה אני, בוחנת אני, אשפית אני; בחשבונות, בכפולות חוקרת אני. | דניאל א:כ | [cognate] | *āšipu* ~ אשף: physician, diviner and exorcist, all three in one goddess |
| BG 189 | *[r]ēmā arda pālih ilūtīkun[u] rabīti* | רַחֲמוּ על העבד, הירא את אֵלוּתכם הגדולה! | – | [cognate] | the word: *rêmu* ~ ריחם |
| BG 190 | *[an]a epēš pîšu qūlā ana nīš qātīšu izizzā* | למעשה פיו האזינו, לנשיאת ידו עמדו! | תהלים קמא:ב | [equivalent] | the lifting of the hand is the prayer |
| BG 192 | *tišbā(šum)-ma šutēšerā dīnšu* | שְׁבוּ לו וְיַשְּׁרוּ את דינו! | – | [cognate] | the words: *dīnu* ~ דין, *ešēru* ~ ישר |
| BG 193 | *[da]lhūssu tuqqinā nummerā eṭûssu* | את דליחותו תַּקְּנוּ, האירו את עלטתו! | תהלים יח:כט | [equivalent] | the god who lights up a man's darkness |
| BG 194 | *lišhuṭ karra linnediq ṣubātiš* | יפשוט את מעטה האבל, יעטה לבוש! | תהלים ל:יב | [equivalent] | the mourning garment taken off, another put on |
| BG 195 | *lizqup ša iqdudu kišāssu* | יזקוף את צווארו אשר קָד; | תהלים קמו:ח | [cognate] | *zaqāpu* ~ זקף: the bowed made upright; *qadādu* ~ קדד |
| BG 196 | *ina amāt ilūtīkunu rabûti ša lā uttakkaru balāssu līrik* | בדבר אֵלוּתכם הגדולה, אשר לא יומר, יֶאֶרְכוּ חייו! | דברים ה:טו | [cognate] | *arāku* ~ ארך, of a man's days |
| BG 198 | *ana gašri šūpî hāmiri narāmīki abbūssu ṣabtī* | אל הכביר, רב־היפעה, אִישֵׁךְ אהובך – אחזי באבהותו! | – | [cognate] | the word: *abbūtu* ~ אב: the wife speaks for the man before her husband |
| SYG 1 | *[m]ukinnat [šamê erṣeti bēlet kala ilat nabnīti]* | המכוננת [את השמים והארץ, גבירת הכול, אֵלַת הבנויים], | ישעיהו מה:יח | [cognate] | *kânu* D ~ כונן, of the earth |
| SYG 2 | *rapšat uzni b[ānât ... muṣṣirat gišhurri]* | רחבת האוזן, הבונה את […, המציירת את הצורות], | – | [cognate] | the words: *uznu* ~ אוזן, *banû* ~ בנה |
| SYG 5 | *ibnī-ma šamû u erṣeta gimir hursānī* | היא בנתה את השמים ואת הארץ, את כלל הָרָמוֹת, | בראשית א:א | [equivalent] | heaven and earth made: Akkadian "built" (*banû*), and the builder is a goddess |
| SYG 9 | *ûrti anūti šipṭa u purussâ [parṣī? u] têrēti* | צו האָנוּת, משפט והכרעה, [פולחנים?], הוראות, | – | [cognate] | the word: *šipṭu* ~ משפט |
| SYG 15 | *igigallūt gimri niṣirti apsî pir[išti ... ]* | בינת הכול, נצורות האַפְּסוּ, סוד […], | ישעיהו מח:ו | [cognate] | *niṣirtu* ~ נצורות: the guarded thing no one knows |
| SYG 21 | *zarpanītu ša kīma šumīšā-ma bānât zēri [ ... ap]âti* | צַרְפָּנִיתוּ, אשר כשמה היא בונה זרע […] הרבים, | בראשית ג:כ | [equivalent] | a name explained by motherhood: the mother of all that lives; the word *zēru* ~ זרע |
| SYG 26 | *namma naphar pirišti ilī mušēniqat an[šar]* | נַמָּה, כלל סוד האלים, המיניקה את אַנְשַׁר; | – | [cognate] | the word: *enēqu* Š ~ היניק |
| SYG 29 | *ninsun bēlet mušpalī ša ina šamê manzāssa šalṭ[u]* | נִינְסוּן, גבירת הַשְּׁפֵלוֹת, אשר בשמים מעמדה שולט; | – | [cognate] | the word: *mušpalu* ~ שפלה |
| SYG 34 | *memê bānīt parṣī memesigga šāpikat erṣeti šamāmī* | מֵמֶה, בונת הפולחנים; מֵמֶסִיגָּה, העורמת את הארץ והשמים; | ישעיהו לז:לג | [cognate] | *šapāku* ~ שפך, of heaping up earth: so the earth is made |
| SYG A+17 | *ina qutrinni lipî šīr immeri uṣurāt iṣṣurī [ ... ]* | בקטורת, בחֵלֶב, בבשר הכבש, בצורות הציפורים […], | יחזקאל כא:כו | [equivalent] | a list of the ways of asking the gods, in the hand of the king of Babylon: there seen from outside, here from inside |
| SYG A+19 | *ašar salīmēša ṭūdu u padānu šutē[šurū]* | מקום השלמתה – נתיב ושביל מיושרים. | תהלים כז:יא | [cognate] | *ešēru* ~ ישר, of a path |
| SYG A+20 | *ušpatti uznīšina arkassina i[parras]* | פתחה את אוזניהם, את עניינם היא חוקרת; | ישעיהו נ:ה | [cognate] | *uzna petû* ~ פתח אוזן: the god opens a man's ear to understanding |
| SYG A+21 | *inūšu libbiša īteliṣ? ... [ ... ]* | אז לבה עלץ? … […], | שמואל א ב:א | [cognate] | *libbu īteliṣ* ~ עלץ לבי |
| SYG A+25 | *uštepêl gillassina ipaṭṭar arnī* | הופכת היא את פשעם, פוטרת עוונות; | שמות לד:ז | [equivalent] | a god who takes away guilt, its names side by side: there he bears it, here she unties it |
| SYG A+26 | *bēlet rêši utninni ana šisīt hanṭat* | גבירת הגיל והשיווע, לצעקה היא ממהרת; | תהלים לא:ג | [equivalent] | the god asked to be quick, here praised for being quick |
| SYG A+27 | *išemme teslīt nišī inamdin bulṭu* | שומעת היא את תחנון האנשים, נותנת חיים, | תהלים סה:ג | [cognate] | *šemû* ~ שמע: the god who hears the prayer of all |
| SYG A+29 | *ipaṭṭar rikis namrāṣi muruṣ tazbilti* | פוטרת היא קשר של קושי, חולי מתמשך. | תהלים קג:ג | [equivalent] | guilt taken away and illness healed, side by side (here lines A+25 and A+29, with one verb) |
| SYG A+32 | *sākipat sēk[erat] ēninat rēmēnât* | הודפת היא, סוכרת, עונשת, רחומה. | שמות לד:ו–ז | [equivalent] | mercy and punishment in one list of titles; the word *rēmēnû* ~ רחום |
| SYG A+54 | *tâmta ušraqqam ina nagbi mīlī ugappa[š]* | את הים היא מרוקנת, במעמקים גאות היא מעצימה; | נחום א:ד | [equivalent] | the god who dries up the sea; here she also makes the deep rise |
| SYG A+65 | *itti ninurta qarrād ilī šūhuzat anunta* | עם נִינוּרְתָּה, גיבור האלים, מלומדת היא מדון. | שיר השירים ג:ח | [equivalent] | war as something learned; the word *aḫāzu* ~ אחז |
| SYG A+68 | *esagil ēkal ilī šubassa gašrat* | אֵסַגִּיל, היכל האלים – כביר מושבה; | – | [cognate] | the word: *ēkallu* ~ היכל |
| SYG A+69 | *duku pirišti ilī milikša lamdat* | דוּכּוּ, סוד האלים – למודה היא בעצתה; | – | [cognate] | the word: *lamādu* ~ למד |
| SYG A+73 | *ina ṣītaš u šīlān šitakkunū qurdūša* | במזרח ובמערב מושמות גבורותיה, | תהלים קיג:ג | [equivalent] | from the east to the west the god's name is praised (here lines A+73–A+74) |
| SYG A+75 | *ina uri ningal ahāt ilī rabûti* | באוּר – נִינְגַּל, אחות האלים הגדולים, | בראשית יא:לא | [cognate] | the city Ur |
| SYG A+77 | *ina egišnugal nāṣirat kiššat nišī nūr šamê rabûti* | באֵגִּשְׁנוּגַל – הנוצרת את כלל האנשים, אור השמים הגדולים; | – | [cognate] | the word: *naṣāru* ~ נצר |
| SYG A+81 | *ina bābili nēreb ilī ningirim* | בבָּבֶל, מבוא האלים – נִינְגִּירִימָה; | בראשית יא:ט | [divergence] | the name of Babylon explained: here *bāb ili*, "entrance of the gods", there from בלל |
| SYG A+92 | *ina ezida našât lēʾu kitti inašši rēša* | באֵזִידָה – נושאת היא לוח של אמת, נושאת ראש; | – | [cognate] | the word: *lēʾu* ~ לוח: the writing board of truth |
| SYG A+96 | *[mu]šparirrat šēt zāʾirī āšibat [ ... ]* | הפורשת רשת לשונאים, היושבת […]. | יחזקאל יב:יג | [equivalent] | the god's net spread over the enemy |
| SYG A+104 | *bēltu nādinat zēri mušaqqât rēš[u]* | הגבירה הנותנת זרע, המגביהה ראש, | תהלים ג:ד | [equivalent] | the god who lifts the head; the words *zēru* ~ זרע, *rēšu* ~ ראש |
| SYG A+113 | *ṭāb ṣillaša ina egissubidugga muṭibbat samsam ...* | טוב צִלָּהּ באֵגִיסוּבִּידוּגָּה, המיטיבה *סַמְסַם* …; | תהלים לו:ח | [cognate] | *ṣillu* ~ צל: the good shade of a god |
| SYG A+117 | *ina egainunšaršar mālilat šizbi u himēti šumuh rēʾûti* | באֵגַאִינוּנְשַׁרְשַׁר – הַשְּׂבֵעָה בחָלָב ובחמאה, שִׁפְעַת הָרוֹעוּת; | ישעיהו ז:כב | [cognate] | *ḫimētu* ~ חמאה: milk and butter as plenty |
| SYG A+120 | *ṭāb ṣulūlša ina ezibatila qāʾišat napišti balāṭi* | טוב צִלָּהּ באֵזִיבַּטִילָה, המעניקה נפש חיים; | בראשית ב:ז | [cognate] | *napišti balāṭi* ~ נפש חיה, given by the god: there once, to the first man; here to whoever is healed |
| SYG A+131 | *ninpanigingarra bēlet naphar ṣīt šamši āšibat ... [ ... ]* | נִינְפָּנִיגִינְגַרָּה, גבירת כלל מוצא הַשֶּׁמֶשׁ, היושבת … […]; | תהלים יט:ז | [cognate] | *ṣīt šamši* ~ מוצא, of the sun |
| SYG A+136 | *ina dadmuš šar[rat] šamāmē šubat šuluhhī ... [ ... ]* | בדַּדְמוּשׁ – מלכת השמים, מושב טקסי־הטהרה … […]; | ירמיהו ז:יח | [equivalent] | *šarrat šamāmē* "queen of heaven", word for word: there the unnamed goddess of the women of Jerusalem |
| SYG A+137 | *qibî-dumqī ... lamassi ešaga[ra ... ]* | קִיבִּי־דוּמְקִי … אֵלַת־המגן של אֵשַׁגַרָה … […]; | – | [absent] | the goddess whose name is a prayer: *Qibî-dumqī* "speak my good!" |
| SYG B+3 | *ina esikilla kiṣṣi elli lā māgiri šēressa [naši]* | באֵסִיקִילָה, המעון הטהור – הסרבן את אשמתה [נושא]; | ויקרא ה:א | [cognate] | *šērta našû* ~ נשא עוון: the guilty man bears it |
| SYG B+4 | *ina edadaglal mubbibat hiṭâti ina āl narām [ištar]* | באֵדַדַגְלַל – המנקה חטאים, בעיר שאהובה על [אִשְׁתַּר]; | תהלים נא:ד | [equivalent] | sins washed clean by the god |
| SYG C+8 | *šipir ikkari u kullizi ... [ ... ]* | מלאכת האיכר ונוהג השוורים … […] | – | [cognate] | the word: *ikkaru* ~ איכר |
| SYG C+9 | *ina balīša ul ippetâ ... [ ... ]* | בלעדיה לא ייפתח … […] | בראשית מא:מד | [equivalent] | "without her nothing opens" |

### Key findings
1. **SYG reads name after name as a statement.** What the goddess does is often already in her name, or in the name of her temple: "Zarpānītu, who as her name builds seed" (21), "in the House of Life she gives life" (A+87), "pleasant is her shade in the House whose shade is pleasant" (A+113; the meanings are eBL's).
2. **Babylon, "entrance of the gods"** (SYG A+81): the same name-explaining as Gen 11:9, with the opposite result. [divergence] So also Zarpānītu beside Eve, "mother of all that lives" (Gen 3:20).
3. **A god who says "I am a physician"** (BG 79, 183) beside `כִּי אֲנִי יְהוָה רֹפְאֶךָ` (Exod 15:26); the bandage and the softening (84–85) are the reverse of Isa 1:6.
4. **"The going-out of my mouth is not changed"** (BG 61) = `וּמוֹצָא שְׂפָתַי לֹא אֲשַׁנֶּה` (Ps 89:35), the same root, in the god's first person.
5. **Heaven is the god's crown and the earth his sandal** (BG 133–134): Isa 66:1 has throne and footstool.
6. **"For the one who seeks my ways I make the path straight"** (BG 108) and Prov 3:6: both roots, `ישר` and `אורח`.
7. **The physician writes and counts:** stylus, measuring reed and multiplication table belong to her (BG 41–42, 145–146, 183–184; SYG 32); the reed and the cubit as in Ezek 40.
8. **"Queen of heaven"** (SYG A+136), word for word the title of Jer 7:18.
9. **Mercy and punishment in one list** (SYG A+32) as in Exod 34:6–7; guilt and illness are one knot, untied by one verb (A+25, A+29; Ps 103:3).

### Decisions
- **The refrain** *anākū-ma*: `– אני!`, after the name or an epithet (BG 102, 182 have no name), in all ten copies. `אני היא` / `אני הוא` was rejected: it would import Isa 43:10. BG 102 has the word without closing the stanza (eBL's note: one scribe ruled a line there by mistake).
- *šarrat-nippuri*, *šarrat-dēr*, *bēlet bābili* are plain Akkadian titles and are translated (`מלכת ניפור`); Ungal-Nibru is transcribed.
- BG 18: Enlil chooses her (as the edition's restored *e[nl]il*, and 147); eBL's English has Ninurta. BG 167 *uktanna* 1st person. BG 5 *kakkabī* "my star" (eBL: "starry heaven"). BG 110 a stative-like epithet, `גיבור אהובי`, as 9.
- *nabnītu* `הבנוי`, *binûtu* + a god or a temple `בנוית` (the root of *banû* `בנה`; `בניין` reads "a building"); of grain `יבול`.
- *šapāku* "heap up" `ערם` (fodder BG 38; the earth SYG 34, 37). *upšaššû* of the healer `תחבולות`, of the witch `מזימות`. *riksu* bandage `תחבושת`, else `קשר`. *redû* `נהג`, of the bride `הובל`.
- *napišti balāṭi* `נפש חיים`; *niṣirtu* `נצורות` [cognate].
- SYG 2 and 4 have the same line with different breaks, so the brackets differ and the words do not.
- *qiāšu* and *šarāku* are both `העניק`, *ṣillu* and *ṣulūlu* both `צל`, *puggulu* and *gapšu* both `עצום`, *iššiakku* and *šakkanakku* both `מושל` (the precedents have them so).

### Proposals
**Strings:** *anākū-ma* at the end of a stanza `– אני!`; *ṣīt pîya* `מוצא פי`; *ina nīš īnīya* `בנשיאת עיניי`; *ina epēš pîya* `במעשה פי`; *šubat nēhti* `מושב המנוחה`; *markas šamê u erṣeti* `מוֹסֵרַת השמים והארץ`; *kīma šumīšā-ma* `כשמה`; *mimma šumšu* `כל אשר לו שם`; *bēlet balāṭi* `גבירת החיים`; *muballiṭat mīti* `המחיה מת`.
**Gate bugs (right word kept):** BG 37 `אהובת` (*ruʾūmat*, *raʾūmtu*): licence `ru.?ūm`; SYG A+92 `לוח` (*lēʾu*, the cognate): licence `lēʾu`; SYG B+14 `אות־הגנה` (*kidinnu*) is caught as `גן`: licence `kid[iī]n`; SYG A+80, A+94, A+137 (names only): the vocalization count should skip names.
**The physician:** *tukkannu* `תיק־עור`; *masdaru* `*להב*`; *naglabu* `תער`; *quppû* `אזמל`; *ṣimdu* `חבישה`; *bulṭu* `חיים`; *asûtu* `רפואה`; *simmu* `פצע`; *wussû* `*בירר*`.
**The field and the measure:** *alāla* `הידד`; *šerʾu* `תלם`; *arbu* `שומם`; *epinnu* `מחרשה`; *ḫarbu* `מחרשת־הניר`; *karû* `כרי`; *ašlu* `חבל`; *ginindanakku* `מוט־מידה`; *qan ṭuppi* `קנה־לוח`; *nikkassu* `חשבון`; *arû* `כפולות`; *santakku* `יתד` (of writing); *kudurru* `אבן־גבול`; *kullizu* `נוהג השוורים`.
**The goddess:** *talīmtu* `האחות החביבה`; *abarakkatu* `סוכנת`; *hīrtu* `האישה הבחירה`; *kallūtu* `היות כלה`; *itûtu* `בחיר`; *ḫiāru* `בחר`, *nasāqu* `בירר`; *nibûtu* `קרואה`; *tālittu* `המלטה`; *riḫûtu* `ולד`; *būnu*, *bunnannû* `תווי פנים`, `תואר פנים`; *igigallūtu* `בינה`; *ḫimmatu* `אסופה`; *kigallu* `כן`; *anūtu* `אָנוּת`, *enlilūtu* `אנלילות`; *māḫāzu* `מחוז`; *kiṣṣu* `מעון`; *ṭuḫdu* `גודש`; *ḫiṣbu* `יבול`; *igisû* `תשורה`; *simtu* `הראוי ל־`; *šītān u šīlān* `במזרח ובמערב`; *adnātu* `שוכני תבל`; *nērebu* `מבוא`.
**Open:** BG 8 *šuʾu*; 15 *bišīt uzni*; 70 *gapšu*; 90 *litiktu*; 118 *ruṣṣunu*; 151 *zākip* (*sakāpu* or *zaqāpu*); 159–164; 170 *šutaṣbu*. SYG 14 *atê*; A+11; A+22 *šutābulā*; A+97–A+98; A+107 *arattê*; A+113 *samsam*; A+116 *nākidat*; B+11 *namtar*.

## Review 3 (2026-12-23, independent reviewer; all 379 lines)
**Pass 0, blind:** BG 1–120, one short line each, written from the Akkadian and the lemmas alone and saved before any Hebrew, note, `project.md` or English of projects 8 and 9 was opened. `renderings.md` §7 had been read first, as the brief asks. BG 121–200 and SYG were not read blind.
**`>` lines changed: 13 of 379** – pass 1 (fidelity) 5, pass 2 (consistency) 3, pass 3 (the Hebrew) 5. The index rows follow the new lines. `translation.rtl.md` is not rebuilt: until `build GU`, `verify GU` reports the mismatch.

**Notable changes**
- BG 131: `נגהותיו מרוממים (על) כלל הארצות` → `נגהותיו מרעידות את כלל הארצות`: eBL's lemma (*raʾābu*) and English, and the object without a preposition; the reading *šurbû* "exalted" is in the note.
- BG 70: `*העצום* ⟨של⟩` → `העצום? ⟨של?⟩`; BG 159: `*חמודה*` → `חמודה?`: the doubt is eBL's, about the reading.
- BG 162: `זריי` → `זֵרַיי` ("my wreaths", not "my strangers").
- BG 194: *karru* `בגד האבל` → `מעטה האבל`, as GPI 169 and Adapa.
- SYG 33: *uzzātu* `חֵמָה` → `זעם` (the word of *uzzu*; `חמה` is *imtu*'s, SYI 11).
- SYG A+17: *lipû* `בשומן` → `בחֵלֶב`, as Maqlû and NM 47.
- SYG A+108: `קרניו` → `קרניה`: the horns are hers, the copy writes *-šu* for her as in A+74.
- SYG A+117: `השבעה … שופע הרועות` → `הַשְּׂבֵעָה … שִׁפְעַת הָרוֹעוּת`: it read "the seven" and "the shepherdesses".
- SYG B+15: `המטופחת, בָּאוּ, של כלל שוכני תבל` → `מטופחת כלל שוכני תבל, בָּאוּ`: the split phrase could not be parsed.
- SYG 27, 30: `אל` → `אֵל` (R2's list). SYG A+97: a `?` that eBL does not have removed.
- Notes: BG 5 now gives eBL's other reading ("in starry heaven"); BG 184 (the script as a secret only she knows), SYG 1 and the head ("almost every line"), SYG A+32 (the count) softened or corrected.

**Open points**
- BG 5 *kakkabī* "my star" or "of the stars"; BG 151 *zākip*; BG 184 *santakkī* "the wedges" or "my wedges" (eBL); the rest as in the translator's list.
- `ראשון` stands for *ašarēdu* and *rēštû*; *puggulu* / *gapšu*, *ṣillu* / *ṣulūlu* share a word: recorded, left.

**For the coordinator, elsewhere**
- *uzzatu* `חֵמָה` also in the laws of Hammurapi (the epilogue; `prec 'uzzatu'`).
