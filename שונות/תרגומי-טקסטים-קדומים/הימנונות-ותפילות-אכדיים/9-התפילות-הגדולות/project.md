# The Great Prayers to Nabû and to Ištar (`9-התפילות-הגדולות/`, key GP)

Round 12 run 5, opened 2026-12-23. Tool: `../hymn_tools.py verify|build GP`; renderings: `../renderings.md` (§7 is this run's table).

## Scope and base
GPN: eBL `L/3/5` (ed. G. Rozzi, tr. B. R. Foster); GPI: eBL `L/3/9` (ed. and tr. G. Rozzi). Beside both, G. Rozzi, *The Akkadian Great Hymns and Prayers* (Venice 2024, CC BY 4.0; `../../sources/Rozzi-2024--Akkadian-Great-Hymns/`): the same editor's book. A collation by script found no preserved line in the book that eBL lacks, so eBL is the base and the book's transliteration and translation stand beside each line. Left out by the rule: GPN 9–16, 106–113, 129–141, 199–204; GPI 1–8, 30–72, 102–111, 122–147, 150–154, 188–209. **Home:** here and not in the wisdom corpus (the survey's suggestion): they share the šuʾilas' formulas, plea and vocabulary and this corpus's tool and gates; the wisdom corpus's personal-religion terms bind them all the same.

**The rule for leaving out** (`hymn_tools.py base all` prints it). A line is readable when at least 60 % of its words stand outside brackets and gaps, and at least two do. A prayer or hymn is left out when it has fewer than ten lines or under half of its lines are readable. Out of a taken text: a stretch of five or more lines that begins and ends unreadable, less than a third of it readable, never two readable lines in a row.

**Numbering:** eBL's labels, behind the text's code (`SI2.44`).

## GP (2026-12-23): GPN, GPI

286 entries, all drafted, with the two heads and `translation--intro.rtl.md`. **Readings, each a full pass:** (1) fidelity, the Akkadian line beside the Hebrew, for brackets, `?`, stems and persons; (2) consistency (`lexmap GPN GPI`, `formulas`, `notes`, and the lemmas against `prec` and the wisdom corpus); (3) the `>` lines alone.
**The English and Rozzi's commentary** were opened only after the Hebrew of that text stood on disk, each text whole, so in one stretch longer than 40 lines; the lines were then revised. Nobody else has read the part before the independent review (Review 3 below).
**Who speaks** is not marked on the tablets; the heads give our division (the sufferer "I"; a mediator, "your servant", "he"; "she" in praise; "you", feminine plural, GPI 226–245).

### Parallels index (GP)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| GPN 21 | *[...] ... lā pādûk girru* | […] …, היותך לא חס – אש; | תהלים כא:י | [equivalent] | the god himself as fire |
| GPN 25 | *[bēlu šibbu? amā]ruk? urpatu nekelmûk* | [האדון, הנחש שִׁבּוּ?] – מראך?, ענן – הזעפת פניך; | משלי כה:כג | [equivalent] | the angry face, there beside wind and rain, here a cloud |
| GPN 26 | *[ša? ...] išari tukān išdīšu* | [אשר? …] ישר, תכונן את יסודו. | תהלים מ:ג | [cognate] | *kânu* ~ כון, of the feet / foundation; *išaru* ~ ישר |
| GPN 29 | *[bēlu? ... edē]dka rību* | [האדון?, …] – הסתערותך – רעידת הארץ; | תהלים יח:ח | [equivalent] | the earth shakes at the god's anger |
| GPN 30 | *[... ša qin]na tamhu* | […, אשר] את הקן אוחז. | – | [cognate] | the word: *qinnu* ~ קן, nest and household |
| GPN 37 | *[bēlu?] rēštû nūh ana surri* | [האדון?] הראשון, נוּחַ מיד; | – | [cognate] | the word: *nâḫu* ~ נוח, of a god's anger |
| GPN 38 | *[bū]nūka? lipšahā riši tīrānī* | תווי פניך? יירגעו, קְנֵה שיבת־רחמים. | מיכה ז:יט | [cognate] | *târu* ~ שוב: mercy as a turning back |
| GPN 42 | *rapša uznī āšiš () šukāmi* | רחב האוזן, מלקט אומנות הכתיבה. | מלכים א ה:ט | [equivalent] | of Solomon the heart is wide, here the ear |
| GPN 49 | *ina gipiš () edê nadī-ma agû elīš itta[kkip]* | בשצף הנחשול הוא מושלך, והגל עליו מנגח; | יונה ב:ד | [equivalent] | the man thrown into the deep, the waves over him |
| GPN 50 | *kibru rūqšu nesîš nābal[u]* | החוף רחוק ממנו, מרוחקת ממנו היבשה. | תהלים סט:ג | [equivalent] | no foothold, the shore far off; *rūqu* ~ רחוק |
| GPN 52 | *ittatīl ina nāriṭṭi kali ina rušumti* | נשכב הוא ב(קרקע) *הרוטטת*, כלוא ברפש. | תהלים סט:טו | [equivalent] | held in the mire; a shared motif |
| GPN 53 | *ahuz qāssu lā immês aradk[a]* | אחוז את ידו, שלא יימעך עבדך; | תהלים עג:כג | [cognate] | *aḫāzu* ~ אחז: the god takes the man's hand |
| GPN 54 | *šutbi šērtuš šūlīš ina nariṭṭ[i]* | הָקֵם (מעליו) את אשמתו, העלהו מן (הקרקע) *הרוטטת*. | תהלים מ:ג | [equivalent] | the same movement, up out of the mire |
| GPN 57 | *[k]īma lê ša ina naplāqi palqu irammum ši[gmiš]* | כמו פר אשר בסכין־הטֶּבַח נטבח, נוהם הוא בשאגה; | ישעיהו נג:ז | [divergence] | the slaughtered animal as a figure of the sufferer: there silent, here roaring |
| GPN 58 | *[in]a pī () lēʾî dabri nadī-ma uganna[n? ...]* | בפי רב־יכולת, תוקפן, הוא מושלך, ו*סוגר עליו*? […]. | תהלים סט:טז | [equivalent] | the mouth that closes over the drowning man |
| GPN 78 | *kī taltalti luttaggiš ina k[amâti]* | כאבקת התמר אנדוד בחוץ. | תהלים א:ד | [equivalent] | chaff in the wind is the wicked, there; pollen in the wind is the sufferer, here |
| GPN 81 | *bēlu attā-ma tabbi [šumī?]* | האדון – אתה; קראת [את שמי?]; | ישעיהו מט:א | [equivalent] | the name called before birth, and the womb at once |
| GPN 82 | *qibītukka šassūra ... [...]* | באמירתך הבטן … […]. | תהלים כב:י | [equivalent] | the god who brings out of the womb |
| GPN 85 | *ina anna () abī ... [...]* | ב"הֵן" של אבי … […], | תהלים נא:ז | [divergence] | birth and what comes with it: guilt there; here (by this reading) the father's "yes" |
| GPN 91 | *teleʾû bēlu ennētī paṭāra?* | מיומן (אתה), האדון, לפטור? את עונשי; | – | [cognate] | the word: *paṭāru* ~ פטר, of sin and punishment |
| GPN 92 | *temēšu gilla[tī lā] ṭābta tīgi?* | המתעלם, מפשעי [הלא] טוב *תסיח דעת*?. | מיכה ז:יח | [equivalent] | the god who passes over a crime |
| GPN 97 | *an[a? mīni? i]mkû? mēš ara[nšu?]* | [למה?] הזניח? התעלם מעוונו?! | איוב ז:כ | [equivalent] | "what have I done" and at once the request to overlook it |
| GPN 97 | *an[a? mīni? i]mkû? mēš ara[nšu?]* | [למה?] הזניח? התעלם מעוונו?! | איוב ז:כא | [equivalent] | the request itself: why not bear my crime? |
| GPN 98 | *[mimma? mala?] išēṭu ukkiš hīp? () li[bbīšu?]* | [כל אשר?] התרשל – גָּרֵשׁ את שֶׁבֶר? לבו?! | תהלים קמז:ג | [equivalent] | the broken heart as an illness the god drives out |
| GPN 99 | *[ela k]âti bēlu ul ibbašši [rēmu?]* | מבלעדיך, האדון, אין [רחמים?]; | דניאל ט:ט | [equivalent] | mercy is with him alone |
| GPN 104 | *[ina r]ittīka? tattadi du[šmâka]* | בכפך? השלכת את יליד־ביתך. | תהלים קטז:טז | [equivalent] | "I was born in your house" as a claim on the lord |
| GPN 116 | *adi ma[ti ka]la? () šatti ginâ ...* | עד מתי, כל? השנה, תמיד …? | תהלים ו:ד | [cognate] | *mati* ~ מתי: the cry of the prayers |
| GPN 117 | *[ludl]ul bēla nalbābuk ezēz[u]* | אפאר את האדון: זעפך – זעם; | מיכה ז:ט | [equivalent] | the sufferer accepts and even praises the anger |
| GPN 118 | *[lītel]i? rašubbatuk ana šamê ahrât[iš]* | [יעלה?] מוראך אל השמים, לאחרית הימים. | חבקוק ג:ג | [equivalent] | splendour that fills the heaven |
| GPN 126 | *[...] ... ul ineʾʾi inassah šahšahh[ī]* | […] … לא יסב לאחור, ינסח את הָרְכִילָאִי. | תהלים קא:ה | [equivalent] | the slanderer cut off; *nasāḫu* ~ נסח |
| GPN 128 | *[...] ... bitrê unamgarū karṣ[ī(šu)]* | […] … *עצומים*, מלשינים את קרציו. | דניאל ו:כה | [cognate] | *karṣu* ~ קרץ: the idiom of slander |
| GPN 143 | *zāqīqu ina šat () m[ūši ...]* | הַמַּשָּׁב בשעת הלילה […], | שמואל א כח:ו | [equivalent] | dreams, lots and diviners tried one after the other, without an answer |
| GPN 150 | *abdūšu ippa[l ...]* | עבדו עונה […]. | איוב יט:טז | [divergence] | the slave who does not answer, there; here he answers (the rest is lost); *abdu* ~ עבד |
| GPN 152 | *nangul libba[šu ...]* | גוחל לבו […], | תהלים לט:ד | [equivalent] | the heart burns within |
| GPN 153 | *uṣṣarrip ka[battašu? ...]* | נצרב כְּבֵדוֹ? […]. | – | [cognate] | the word: *ṣarāpu* ~ צרב, צרף |
| GPN 154 | *dimāšu ikta[li? ...]* | את דמעותיו כלא? […]. | ירמיהו לא:טו | [equivalent] | tears held back |
| GPN 154 | *dimāšu ikta[li? ...]* | את דמעותיו כלא? […]. | בראשית ח:ב | [cognate] | *kalû* ~ כלא |
| GPN 155 | *maṣi bēlī ... [...]* | די, אדוני, … […]! | שמואל ב כד:טז | [equivalent] | "enough!" said to a god, and by God |
| GPN 157 | *tušāma zāmânû [...]* | כאילו יריב […], | איוב יט:יא | [equivalent] | the god treats the man as an enemy |
| GPN 173 | *puṭur qunnabrašu hipi illu[rtaš?]* | פטור את שלשלאותיו, שבור את אזיקו?; | תהלים קמו:ז | [equivalent] | the god frees the bound; *paṭāru* ~ פטר |
| GPN 174 | *ana danān () iriyāti bašim dūr[u]* | לעוז הקור – מְתֻכֶּנֶת חומה; | ישעיהו כה:ד | [equivalent] | a wall against storm and a shade against heat, in one breath |
| GPN 176 | *šēru () rēṣūtīya šuršurrū () hinzūri* | בוקר עזרתי, *רימון*, תפוח, | תהלים ל:ו | [equivalent] | help comes with the morning |
| GPN 177 | *meṣheru šīd[ītu?] mārtu mār[u?]* | צעיר, צעירה?, בת, בן?. | – | [cognate] | the word: *ṣeḫēru* ~ צעיר |
| GPN 178 | *ahrâtaš pisnuqiš lallāriš udašš[ap]* | לאחרית הימים את האומלל כדבש ימתיק. | שמות טו:כה | [equivalent] | the bitter made sweet by the god |
| GPN 178 | *ahrâtaš pisnuqiš lallāriš udašš[ap]* | לאחרית הימים את האומלל כדבש ימתיק. | שמות טו:כג | [equivalent] | bitter water, before it is sweetened |
| GPN 179 | *alamittu uhenša daddariš mā[r]* | דֶּקֶל־הַבָּר – תמריו הבוסר מרים כלענה; | שמות טו:כג | [cognate] | *marru* ~ מר |
| GPN 180 | *arka tadmīqša damiq perʾu nu[haš?]* | אחר כך תמרי־הַנּוֹי שלו נאים, החוטר שופע?. | איוב יד:ז | [equivalent] | hope for what grows; *perʾu* ~ פרח |
| GPN 182 | *ikūš ina rabêšū-ma bilta u[tār?]* | *מתאחרת* היא בְּגָדְלָהּ, ומשא (תבואה) [תשיב?]. | קהלת ג:ב | [equivalent] | each stage has its time |
| GPN 183 | *mūṣu ša libbi () urullātīšu ikkib () ilī kalāma ana nišī ... [...]* | ההפרשה שבתוך ערלתו – תועבת כל האלים, לאנשים … […]. | ויקרא טו:ב | [equivalent] | the same discharge: unclean there, an abomination to the gods here |
| GPN 184 | *ašar eklet namrat šēzuzu tayy[ār]* | במקום (שיש בו) חשכה – בהיר; הזועם – שב (מכעסו). | עמוס ה:ח | [equivalent] | darkness turned to morning |
| GPN 185 | *māru ašru sanqu ahammu zārûšu ikar[rab]* | בן עניו, מרוסן – במיוחד מולידו מברך (אותו); | משלי י:א | [equivalent] | the good son and his father |
| GPN 186 | *māru lā ašru lā sanqu adi enêšu irrar b[ānīšu?]* | בן לא עניו, לא מרוסן – עד השתנותו אורר (אותו) בונהו?. | דברים כא:יח | [divergence] | the rebellious son: death there, here a curse that ends when he changes; *arāru* ~ ארר |
| GPN 187 | *tasanniq aradka nappaša šu[pte?]* | מרסן אתה את עבדך; פֶּתַח לְהִנָּפֵשׁ [פְּתַח?]! | ירמיהו לא:יז | [equivalent] | discipline by the god |
| GPN 187 | *tasanniq aradka nappaša šu[pte?]* | מרסן אתה את עבדך; פֶּתַח לְהִנָּפֵשׁ [פְּתַח?]! | איכה ג:נו | [equivalent] | room to breathe; *napāšu* ~ נפש |
| GPN 206 | *[nabû?] būnūka namrūtu littarriṣā elīšu* | [נָבוּ?], תווי פניך הבהירים ייפרשו עליו! | במדבר ו:כה | [equivalent] | the shining face and the mercy together |
| GPN 208 | *[halq]ātu? eqlētu litūrā annummiš* | השדות [האבודים?] ישובו הנה; | איוב מב:י | [equivalent] | property restored after the mercy; *târu* ~ שוב |
| GPN 213 | *[ana kal] () dadmī lištēpâ narbīka* | [לכל] היישובים יציג ביפעה את גדולתך. | תהלים צו:ג | [equivalent] | the god's greatness told to all peoples |
| GPN 217 | *[kīma? qī]šati? atnūš likūn teslīssu* | [כמו?] מתנות? – תפילתו; ייכון תחנונו. | תהלים קמא:ב | [cognate] | *kânu* ~ תכון, of the prayer itself, offered in place of a gift |
| GPN 220 | *[bēlu? in]a ilī šurbû narbûka* | [האדון?], באלים מרוממת גדולתך; | תהלים צו:ד | [equivalent] | great among the gods |
| GPI 15 | *[uznāk]i? ritpašā kī šamaš t[alīmīki?]* | [אוזנייך?] רחבות מאוד, כמו שַׁמַשׁ, אחיך החביב?. | מלכים א ה:ט | [equivalent] | breadth of ear, breadth of heart; *uznu* ~ אוזן |
| GPI 18 | *[kīma?] adad ... [...] šagīmuk* | [כמו?] אֲדַד … […] שאגתך; | תהלים כט:ה | [equivalent] | the voice of the storm god |
| GPI 21 | *[šušqâ šušpula?] šadāda u nêʾa* | [להגביה, להשפיל?], למשוך ולהסב לאחור. | שמואל א ב:ז | [equivalent] | to raise and to bring low are his / hers |
| GPI 22 | *[...] šadid qûki* | […] מתוח חוטך; | איוב לח:ה | [cognate] | *qû* ~ קו, the measuring line stretched |
| GPI 23 | *[kīma qanê? tu]haṣṣiṣī šadî bērūti* | [כמו קנים?] קטמת את ההרים הרחוקים. | חבקוק ג:ו | [equivalent] | the mountains broken |
| GPI 26 | *[petê idīki? šu]beʾê šūti* | [פתיחת זרועותייך?] – שַׁעֲטַת רוח־הדרום; | תהלים קד:ג | [equivalent] | the winds as the deity's wings or arms |
| GPI 74 | *[...] ... atmê () pīya ittaṣb[at]* | […] … שיחת פי נתפסה; | תהלים לח:יד | [equivalent] | mouth and ears closed together |
| GPI 77 | *ēgi ahṭi ešēṭ ugalli[l]* | שגיתי, חטאתי, התרשלתי, פשעתי; | תהלים לב:ה | [equivalent] | confession, sin named beside sin; *ḫaṭû* ~ חטא |
| GPI 79 | *emtēš ul īdi šiparraki ēte[q]* | התעלמתי, לא ידעתי; על *הנחייתך* חלפתי. | ויקרא ה:יז | [equivalent] | guilt without knowing |
| GPI 81 | *[kal]a? annīya ina qaqqari ukabba[s]* | כל? עווניי – בקרקע דורכת היא (עליהם), | מיכה ז:יט | [cognate] | *kabāsu* ~ כבש, of sins, in the sense of pardon |
| GPI 84 | *anūna k[u]llumat eṭēra īd[e]* | פחד היא מראה, לחלץ היא יודעת. | דברים לב:לט | [equivalent] | the one who frightens is the one who saves |
| GPI 85 | *ayyû ina ilī imṣa malāk[i]* | איזהו באלים שָׁוָה לָךְ? | שמות טו:יא | [equivalent] | "who is like you among the gods?" |
| GPI 85 | *ayyû ina ilī imṣa malāk[i]* | איזהו באלים שָׁוָה לָךְ? | תהלים פט:ז | [equivalent] | the same question |
| GPI 86 | *lā amra kīma kâti māhir teslīt[i]* | לא נראָה כמוך מקבל תחנון. | תהלים סה:ג | [equivalent] | the one who hears prayer |
| GPI 91 | *ultu abdukki tamšî [...]* | מאז שכחת את עבדך […] | תהלים יג:ב | [equivalent] | the god who forgets; *abdu* ~ עבד |
| GPI 92 | *ul irši aba ema? [umma? emēta?]* | לא קנה אב, חותן?, [אם, חותנת?]; | תהלים כז:י | [equivalent] | no father, no mother |
| GPI 94 | *gallû lā ādiru r[abiṣ ittīšu?]* | גַּלּוּ שאינו חרד רובץ [עמו?], | בראשית ד:ז | [cognate] | *rabāṣu* ~ רבץ, of an evil that lies in wait beside a man |
| GPI 97 | *muqqā kinṣāšu kitmus[ā birkāšu?]* | רפות שוקיו, כורעות [ברכיו?]; | ישעיהו לה:ג | [equivalent] | knees that fail |
| GPI 100 | *kīma igāri ša iquppu [iʾabbat?]* | כמו קיר נוטה לקרוס [ייהרס?]. | תהלים סב:ד | [equivalent] | a man like a leaning wall |
| GPI 121 | *ul īde bēltī [...]* | לא ידע, גבירתי, […] | תהלים יט:יג | [equivalent] | errors nobody knows |
| GPI 155 | *bullul ina dimāti ibakk[i ṣarpiš?]* | בלול בדמעות בוכה הוא [בצריבה?]; | תהלים קב:י | [equivalent] | tears mixed in; *balālu* ~ בלל, *bakû* ~ בכה |
| GPI 156 | *lallarīšu kimtašu iha[ššaš?]* | את מקונניו משפחתו *מקבצת*?; | ירמיהו ט:טז | [equivalent] | the professional mourners summoned |
| GPI 158 | *urra ūtakkak mūša inahh[is]* | ביום הוא מתגרד, בלילה מתייפח; | איוב ב:ח | [equivalent] | scratching himself in his misery |
| GPI 159 | *ina ṣērīšu itkušū rēmu unnī[ni]* | מעליו הלכו להם רחמים, שוועות. | ירמיהו טז:ה | [equivalent] | mercy withdrawn from people |
| GPI 160 | *ṣurrup šussuk arim kalā[šu]* | צרוב, מוטל, מכוסה כולו. | – | [cognate] | the word: *ṣarāpu* ~ צרב |
| GPI 161 | *ina lā ṭābi šār () ili mahhûtiš tab[la?]* | ברוח־אֵל לא טובה כמשוגע ניטל? (ממקומו); | שמואל א טז:יד | [equivalent] | an evil spirit or wind from the god that takes away a man's mind; *lā ṭābu* ~ לא טוב |
| GPI 163 | *ittahbaš iratuš lišānšu itg[urat?]* | רוסק חזהו, לשונו מפותלת?; | תהלים כב:טז | [cognate] | *lišānu* ~ לשון: the tongue that fails |
| GPI 164 | *isīq ikri ittatbakā idā[šu]* | צרה, קצרה (נשימתו), נשפכו זרועותיו. | תהלים כב:טו | [equivalent] | the body poured out like water |
| GPI 171 | *kibsuš dunninī išdūš k[innī]* | את שבילו חזקי, את יסודו כונני! | תהלים מ:ג | [cognate] | *kânu* ~ כון, of the feet and the path |
| GPI 172 | *sīq enšu liptaṭṭirā mi[nātīšu?]* | צר לחלש; ייפטרו מידותיו?! | תהלים ד:ב | [equivalent] | the narrow place and the release; *paṭāru* ~ פטר |
| GPI 173 | *pāiš karāši pidīšu ai [innadi?]* | בפי האסון – חוסי עליו – אַל [יושלך?]! | תהלים סט:טז | [equivalent] | the pit's mouth |
| GPI 177 | *ai uzabbil napištašu ir[tuššu?]* | אל תִּשְׁתַּהֶה נפשו בחזהו?! | – | [cognate] | the word: *napištu* ~ נפש |
| GPI 178 | *ai ibāʾ ša lā kâti u[ruhšu]* | אל יצעד בלעדייך בדרכו! | שמות לג:טו | [equivalent] | not to go without the deity |
| GPI 179 | *iparrasma arkatuš ina[mmir? ittīšu?]* | יחתוך הוא את אחורי (דברו), יאיר? [הָאוֹת שלו?]. | – | [cognate] | the word: *ittu* ~ אות |
| GPI 181 | *ištīssu tappû ruʾû uš[širūšu?]* | לבדו (הוא); חבר, עמית שילחוהו?. | תהלים פח:ט | [equivalent] | friends gone |
| GPI 210 | *[dalāt () šam]ê? pitê šupalkîma* | [דלתות השמים?] פתחי, הרחיבי לרווחה! | תהלים עח:כג | [cognate] | *petû*, *daltu*, *šamû* ~ פתח, דלת, שמים (two of the three are restored) |
| GPI 211 | *[kīma? šam]ši šuhlî ṣītiš* | [כמו? הַשֶּׁמֶשׁ] הבהירי במוצאו! | ישעיהו ס:א | [equivalent] | "shine!" said to a woman / a goddess |
| GPI 216 | *[liqê unn]īnī? puššihī kīšīya* | [קחי] את שוועותיי?, הרגיעי את מכאוביי! | תהלים ו:י | [equivalent] | *leqû* ~ לקח, of prayer |
| GPI 218 | *[...] kīma abu ālidīya* | […] כמו אב מולידי, | תהלים קג:יג | [equivalent] | like a father |
| GPI 219 | *[kīma ummi ālit]tīya rišî rēma* | [כמו אם] יולדתי, קני רחמים! | ישעיהו מט:טו | [equivalent] | like the mother who bore; *rēmu* ~ רחם, *alādu* ~ ילד |
| GPI 220 | *[mīta? bul]luṭ? puššuha ileʾʾi* | [את המת?] להחיות?, להרגיע היא יכולה; | שמואל א ב:ו | [equivalent] | gives life to the dead; *mītu* ~ מת |
| GPI 221 | *[zikir? () māra]t () sîn ana dalāli ṭābu* | [זכר? בת] סִין – לפארו טוב. | תהלים קמז:א | [cognate] | *ṭābu* ~ טוב: praising is good |
| GPI 222 | *[ṣabta umaššir k]asâ urammi* | [את התפוס שילחה?], את הכפות הרפתה, | ישעיהו סא:א | [equivalent] | the captive and the bound set free |
| GPI 223 | *[ana ša bīt () ṣibitt]i ukallam nūra* | [לאשר בבית־האחיזה] תראה אור. | ישעיהו מב:ז | [equivalent] | light for the man in prison |
| GPI 224 | *[...] ... qerub enēnša* | […] … קרובה חנינתה; | תהלים קמה:יח | [cognate] | *qerēbu* ~ קרב, *enēnu* ~ חנן |
| GPI 225 | *[kāšat? šē]rtaša? aruh napšurša* | [מתאחרת?] האשמה? (הבאה) ממנה, מהירה התפייסותה. | תהלים ל:ו | [equivalent] | anger short, favour quick |
| GPI 225 | *[kāšat? šē]rtaša? aruh napšurša* | [מתאחרת?] האשמה? (הבאה) ממנה, מהירה התפייסותה. | תהלים קג:ח | [equivalent] | slow to anger |
| GPI 226 | *[...]-ši ilī šukennāši* | […] … הָאֵלִים, השתחוו לה! | תהלים צז:ז | [equivalent] | the gods told to bow down |
| GPI 228 | *[ištu ṣīt () šam]ši ana šalāmu šamši* | [ממוצא] הַשֶּׁמֶשׁ עד שקיעת הַשֶּׁמֶשׁ | תהלים קיג:ג | [equivalent] | from sunrise to sunset; *šamšu* ~ שמש |
| GPI 229 | *[...]-ši kitrabāši šâši* | […] … ברכו אותה, אותה! | – | [cognate] | the word: *karābu* ~ ברך (disputed) |
| GPI 231 | *[...] šumu šadûššin zakru* | […] … השֵׁם, בהריהן נזכר. | ישעיהו יב:ד | [cognate] | *šumu* ~ שם, *zakāru* ~ זכר |
| GPI 232 | *[...] ēdiš ṣīrat* | […] לבדה נשגבה, | ישעיהו ב:יא | [equivalent] | exalted alone |
| GPI 236 | *[...] ... pe[d]â kâša azāra* | […] … לִפְדּוֹת, לסעוד, לעזור, | – | [cognate] | the words: *padû* ~ פדה, *azāru* ~ עזר |
| GPI 239 | *[pir]ʾa u zēra qātuš muhrāni* | חוטר וזרע מִיָּדָהּ קבלו! | שמואל א א:יא | [cognate] | *zēru* ~ זרע, asked and received; *perʾu* ~ פרח |
| GPI 240 | *[( ... )] ē taklāši? kadrê zībīkin* | […] אל תכלאו? ממנה תשורות, מנחותיכן! | תהלים מ:יב | [cognate] | *kalû* ~ כלא: there God does not withhold, here the worshippers must not |
| GPI 244 | *[qud]dišā? šaptīša mussâ idīša* | קַדְּשׁוּ? את שפתיה, רחצו את זרועותיה, | ישעיהו ו:ז | [equivalent] | lips made clean; *qadāšu* ~ קדש |
| GPI 245 | *[š]ubat išta[r ku]nnîš kinnā rēšiš killā* | את מושב אשתר בטיפוח כוננו, *ראשו החזיקו*! | שמות טו:יז | [cognate] | *kânu* ~ מכון, the deity's seat |
| GPI 247 | *ištar ahulapki* | אשתר, "רַב!" (מפיך). | שמואל ב כד:טז | [equivalent] | the word that stops the anger |

### Key findings
- **The praise has no "like"** (GPN 17–32): your anger – a dragon, your frown – a cloud, your charge – an earthquake. A quality of the god and a force of nature are set side by side as one thing.
- **Three ways of not moving** (GPN 49–58): thrown into the wave, caught in threads that "refuse" to be cut, sunk in ground that trembles. Ps 69:3, 15–16 has the same water and mire, down to the mouth that closes over the man.
- **The beast roars** (GPN 57): the slaughtered bull is a figure of the sufferer as in Isa 53:7, with the opposite point; there he is silent.
- **What is a sin in a man is mercy in a god** (GPN 92, 97; GPI 79, 168): *egû*, *mekû*, *mêšu*, "neglect, disregard". The man confesses it, and asks the god to do it with his guilt.
- **The wisdom of the unripe** (GPN 174–186): wall and cold, breeze and heat, bitter early dates and fine late ones, blighted barley and its yield. *lallāriš* "like honey" is also heard "like a mourner" (Ludlul II 42): the ear waits for weeping and gets honey.
- **The son and the servant** (GPN 185–187): the modest son is *sanqu*, "disciplined"; the next line says of the god *tasanniq*, "you discipline your servant". There he asks not for an end of it but for "an opening to breathe" (Lam 3:56 `לְרַוְחָתִי`); the lifting of the punishment comes in 191. The curse on the immodest son lasts "until he changes"; Deut 21:18–21 has no such end.
- **Treading on sins is pardon** (GPI 81): *kabāsu*, the cognate of `יִכְבֹּשׁ עֲוֹנֹתֵינוּ` (Mic 7:19), with the same object.
- **Mourned while alive** (GPI 155–158, 167): his kin gather the mourners, he scratches himself like one of them, and he has "forgotten himself", as the goddess forgot him (91).
- **A private prayer turns into a call to all** (GPI 226–245), and ends with the one word only the goddess can say, *aḫulap*.

### Decisions
- **No fixed string of §7.2 was changed.** `קחי את שוועותיי` (GPI 216) and `"רַב!" (מפיך)` (GPI 247) occur; the refrain `– שלך הוא, אשתר.` (ISL) returns in GPI 246.
- *nāriṭu* `(הקרקע) *הרוטטת*` after MD 154, with a footnote "the swamp"; *rušumtu* `רפש` (wisdom).
- *edēdu* G `הסתער` (GPN 29, 31: "your charge", with Rozzi); Ludlul I 19 has `התחדד` for the same verb: a split for the lead.
- *šukāmu* `אומנות הכתיבה`; the Theodicy (205) has the guess `*חֶרֶט*`: for the lead.
- *ḫiādu* "utter" `הגיד` (GPN 151, with eBL and Rozzi). MD 129 has the same form and translates it `סקר` (from *ḫiāṭu*; AN 69 is read *iḫ-ti-ṭam-ma* by SEAL): for the lead.
- *anna* "yes" GPN 79, 85, 86 (eBL, Rozzi), not "guilt": the other reading stands in the notes; *amû* `*גידם*` is uncertain.
- *šêṭu* `התרשל` (as SS6; SN1 `התרשלות`), because *ḫaṭû* `חטא` stands beside it in GPI 77; *egû* `שגה`, but of the god `*הסיח דעת*` (GPN 92).
- *ukabbas* GPI 81: third person, "she", with eBL; "I" is in the notes. GPI 121 *ul īde*: third person, open.
- GPN 185–186: the father is the subject, with eBL and Rozzi; von Soden's opposite reading is in **תרגומים**.
- *šamāru* Gtn `העריץ`; *wapû* Št `הציג ביפעה` in GPN 213, 215, as MD 158, 186 (the same line), not `גילה`.
- eBL's lemma slips, corrected in the notes: GPN 58 *lēʾû* ("bull"), 103 *sakāpu*, 212 / 214 *šamāru*, 218 *abbūtu*; GPI 12 *ramû*, 161 *tabālu*, 224 *enēnu* I, 236 *kiʾāšu*, 241 *ḫasāsu*. eBL's English of GPI 168 is a copy of 178's.

### Proposals
**Gate bugs (right word kept; all nine are still reported by `verify`):** GPN 38, 40 `שיבת־רחמים` (*tīrānu*): licence `t[iī]rān`; GPN 122 `קרקע־הבור` (*kišubbû*, uncultivated land, not a pit): licence `kišubb`; GPN 150, GPI 91 `עבדו`, `עבדך` (*abdu*, the cognate): licence `abd[uū]`; GPN 176 `תפוח` (*ḫinzūru*): licence `[hḫ]inz[uū]r`; GPN 217 `תפילתו` (*atnu*): licence `atn[uū]`; GPI 87 `בתחינה` (*tespītu*): licence `tesp[iī]t`; GPI 174 `השואל` (*ensû* = *šāʾilu*): licence `ens[uû]`.
**The god:** *ušumgallu* `דרקון־ענק` (Enūma eliš); *tīrānu* `שיבת־רחמים`; *nakruṭu* `חס`; *temēšu* `המתעלם`; *teleʾû* `מיומן`; *šalbābu* `*הרוגש*` (MD); *nalbābu* `זעף`; *nekelmû* `הזעיף פנים`; *kubukku* `כוח`; *šagīmu* `שאגה`; *šubeʾʾû* `שעטה`; *mukkallu* `מלומד`, *ešeštu* `*לקט*`, *ašāšu* `ליקט`; *rēštû* `הראשון`; *meṭlūtu* `עלומים`; *uršānūtu* `לוֹחֲמוּת`, *ašarēdūtu* `רִאשׁוֹנוּת`; *anūnu* `פחד`; *kunnîš* `בטיפוח`.
**The waters and the ground:** *gipšu* `שצף`; *edû* `נחשול`; *agû* `גל`; *kibru* `חוף`; *nābalu* `יבשה`; *rību* `רעידת הארץ`; *šūtu* … `רוח־הדרום`, `רוח־הצפון`, `רוח־המזרח`, `רוח־המערב`; *manītu* `רוח־קלה`.
**The sufferer:** *mêsu* N `נמעך`; *nasāku* `מוטל`; *nakmu* `*מוגלה*`; *ašuštu* `דאבון`; *dušmû* `יליד־בית`; *abdu* `עבד`; *zāmânû* `יריב`; *šaḫšaḫḫu* `רכילאי`; *nagāru* D `הלשין`; *ḫupšu* `אספסוף`; *qunnabru* `שלשלאות`; *mutqu* `כינה`; *upāṭu* `נזלת`; *manû* "bed" `יצוע`; *seʾû* `כפוף`; *ekēku* `התגרד`; *naḫāsu* "sob" `התייפח`; *karru* `מעטה־אבל`; *malû* `שיער פרוע`; *qâpu* `נוטה לקרוס`; *emu* `חותן`; *magrītu* `נאצה` (Counsels), *taššītu* `גידוף`; *mekû* `הזניח`; *samnu* `שבועה`; *šipāru* `*הנחיה*`; *arkata parāsu* `חתך את אחורי (הדבר)` (Ludlul); *uzabbil napišta* `השתהה` (the fables).
**The field and the son:** *alamittu* `דֶּקֶל־בר`; *uḫinnu* `תמר בוסר`; *tadmīqu* `תמרי־נוי`; *ligimû* `אֵב`; *kišubbû* `קרקע־בור`; *zakû* `זך`; *isqūqu* transcribed; *isqu* `חלק`; *ašru* `עניו`, *sanqu* `מרוסן`, *sanāqu* `ריסן`; *zārû* `מוליד`; *nappašu* `פֶּתַח לְהִנָּפֵשׁ`.
**Prayer:** *atnu* `תפילה`; *utnēnu* `התפללות` (Ludlul); *damāṣu* `השתטחות`; *balāṣu* `נעיצת־מבט`; *tespītu* `תחינה`; *zību* `מנחה`; *ensû* `השואל`; *qadmu* `הקדום` (Theodicy).
**Open:** GPN 33, 35 *ḫuḫum*; 41 *ešeštu*; 77 *nakmu*; 79 *amû*; 92 *tīgi*; 115 *ušabraršu*; 123; 128 *bitrê*; 181 *immarḫa*; 183, its lost end; 219 *iṣratu*. GPI 79 *šipāru*; 80 *mêki*; 90 *rubbu*; 112 *gabrû*; 114; 156 *ḫašāšu*; 176 *neʾellû*; 180 *turturru*; 183 *daʾāmu*; 213; 241; 245 *rēšiš killā*.

## Review 3 (2026-12-23, independent reviewer; all 286 lines)
**Pass 0, blind:** GPN (153) and GPI (133) whole, one short line each, written from the Akkadian, the lemmas and Rozzi's transliteration, and saved before any Hebrew, note, `project.md`, English or commentary was opened. `renderings.md` §7 had been read first, as the brief asks. Rozzi's commentary was read after the first comparison.
**`>` lines changed: 34 of 286** – pass 1 (fidelity) 14, pass 2 (consistency) 2, pass 3 (the Hebrew) 18. The index rows follow the new lines. `translation.rtl.md` is not rebuilt: until `build GP`, `verify GP` reports the mismatch.

**Notable changes**
- GPI 13, 14, 101: `את` "you" → `אַתְּ`; 13 read "giving the people of Ea".
- GPN 175: `לכל הארץ, (בימי) החום, מבהירה` → `לכל הארץ את ימי החום מבהירה`: the heat is the object (Rozzi on GPI 110: "brighten the summer heat").
- GPI 75: `אוזניי – סתימה מקיפה (אותן)` → `אוזניי בסתימה מוקפות`: the stative is of the ears.
- GPI 82, 90: a "my" and a "her" that the Akkadian lacks removed (*mekīti*, *rubbu*).
- GPI 88: `הנוצרת אותו [הפקידיהו?]` → `הנוצרת – אותו [הפקידי]`: *šâšu* stands after the caesura, as the object of "entrust".
- GPI 112: `מחכה` → `חיכה` (preterite). GPI 114: `חטאו? יימחה?` → `את החטא? ימחה?` (accusative and G, with eBL).
- GPI 212: `עם עצמי` → `אני עצמי`: there is no "with".
- GPN 191 `[יקנה]`, GPI 175 `[יאכל?]`, GPI 185 `[אמרתי?]`: only the prefix is preserved. GPI 76, 88, GPN 180: `?` as eBL has it.
- GPN 114: `כבדה מעליו` → `כָּבְדָה ממעל לו` ("from upon him" is the opposite). GPI 173: `לפי האסון` → `בפי האסון` ("according to"), as MD 153.
- GPN 89: `העריץ` → `הֶעֱרִיץ` (it read "the tyrant"). GPN 38, 40, 205, 207: `קנה` → `קְנֵה`, as project 7. GPN 54, 56: `הָקֵם`.
- GPN 174 `מְתֻכֶּנֶת` ("programmed"), 188, 190 `לֶחְיְךָ`, 105 `אֵל רע`, 182 `בְּגָדְלָהּ`, 210 `דְּבִירוֹ`, GPI 174 `יְכַלֶּה`: pointed.
- GPN 18, 20: *kamāru* `עורם` → `צובר`, as 34, 36 and the other corpora.
- Notes: GPN 187 (and the intro, the key finding) said he does not ask for the end of the punishment; line 191 asks for it. GPN 17, 151, 157, 188, 191, GPI 162 cut to what the line carries; the head of GPI: almost half of the 247 lines are lost, not a third; GPI 20 AGA iv3, not iv5; the quotations at GPI 19, 177 made exact.

**Open points**
- *padû* and *nakruṭu* are both `חס`, side by side at GPI 236–237: both are fixed elsewhere, left.
- GPN 205, 207 *nakruṭa*: an imperative `חוס` here, a noun after "acquire" for Rozzi. GPN 92 *tīgi*, 115, 123, 128, 164, GPI 80, 121, 180 stay as marked.
- GPI 156, GPN 185: the subject follows Rozzi against the case endings; the other view is in the notes.

**For the coordinator, elsewhere**
- `קנה` "acquire!": MD 150, 206. `הקם`: MD 154. `לחייך` "your cheek": SI3 6, NM 18. `אל ואנושות`: SI13 x+11. `את לוקחת`: ISL ii26.
