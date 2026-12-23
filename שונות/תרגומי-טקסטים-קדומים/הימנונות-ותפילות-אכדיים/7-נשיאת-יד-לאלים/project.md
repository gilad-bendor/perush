# The šuʾila prayers to the other gods (`7-נשיאת-יד-לאלים/`, key UG)

Round 12 run 5, opened 2026-12-23. Tool: `../hymn_tools.py verify|build UG`; renderings: `../renderings.md` (§7 is this run's table).

## Scope and base
eBL `Mag/2/1–31`, `Šui/1/14` (A. Lenzi's CASPo editions; eBL names him only at the Adad prayers). Taken: Anu 1, Enlil 1a, 1b, Ea 1a, 2, Damkina 1, Bēlet-ilī 1, 2, Gula 1a, 1b, Adad 1a, 1b, 2, 4, Šamaš 1, 2, 3, 5, 6, the Stars (Kakkabu) 1, 5. Left out by the rule: Adad 3, Guanna, Gud, Ninlil 1, 2, 5, Išḫara 2 (1 line each), Ea 1b (8), Enlil 2 (6), Gula 2 (6); too damaged: **Dilbat 1** (22 lines, 41 % readable), **Šamaš 4** (14 lines, 36 %). Out of the taken texts: SD1 11–16; SA1b 15–7'; SA4 3–9, 38–43; SS3 19–28; SS6 32'–36'. eBL lists further šuʾilas (Marduk, Nabû, Sîn, Nergal, Nusku, Tašmētu …, 79 chapters in all) without a line: check again.

**The rule for leaving out** (`hymn_tools.py base all` prints it). A line is readable when at least 60 % of its words stand outside brackets and gaps, and at least two do. A prayer or hymn is left out when it has fewer than ten lines or under half of its lines are readable. Out of a taken text: a stretch of five or more lines that begins and ends unreadable, less than a third of it readable, never two readable lines in a row.

**Numbering:** eBL's labels, behind the text's code (`SI2.44`).

## UG-A (2026-12-23): SN1, SL1a, SL1b, SE1a, SE2, SD1, SB1, SB2

248 entries, all drafted, with the heads, the sections and the first version of `translation--intro.rtl.md` (to be extended with Gula, Adad, Šamaš and the stars). SG1a and SG1b were read in Akkadian before SB1. **Readings, each a full pass:**
(1) fidelity, Akkadian beside Hebrew; (2) consistency (`lexmap`, `formulas`, `notes`); (3) the `>` lines alone. **The English:** opened only after the Hebrew of that text stood on disk; SE1a and SB1 in two parts, SL1b (41 lines) in one.

### Parallels index (UG-A)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| SN1 7 | *pāšir šunāti lemn[ēti]* | המתיר חלומות רעים, | דניאל ב:ו | [cognate] | *pašāru* ~ פשר |
| SN1 7 | *pāšir šunāti lemn[ēti]* | המתיר חלומות רעים, | דניאל ב:ו | [divergence] | there the verb interprets a dream; here it undoes it, so that it does not come true |
| SN1 9 | *idāti ittāti lemnēti* | סימנים ואותות רעים, | ירמיהו י:ב | [cognate] | *ittu* ~ אות |
| SN1 9 | *idāti ittāti lemnēti* | סימנים ואותות רעים, | ירמיהו י:ב | [divergence] | there: do not fear the signs of heaven; here the god of heaven is asked to undo them |
| SN1 9b | *maru[štu] hūṣ hīp libbi ša iššak[nūnim]* | תלאה, דכדוך שבר־לב אשר הושמו עליי, | תהלים קמז:ג | [equivalent] | the heart is "broken" in both, by another root; a name of an affliction |
| SN1 13 | *mimmû mala ana ilīya [u ištarīya] ahṭû lipp[ašra]* | כל אשר חטאתי לְאֵלִי [ולְאֵלָתִי] – יוּתַּר! | תהלים נא:ו | [cognate] | *haṭû* ~ חטא |
| SN1 13 | *mimmû mala ana ilīya [u ištarīya] ahṭû lipp[ašra]* | כל אשר חטאתי לְאֵלִי [ולְאֵלָתִי] – יוּתַּר! | תהלים נא:ו | [divergence] | there the sin is only against the one addressed, here against two others, and Anu undoes it |
| SL1a 5 | *[e]ddēšû ša lā uttakkaru epēš pīšu* | המתחדש תמיד, אשר לא יוּמַר מעשה פיו, | תהלים פט:לה | [equivalent] | the utterance of a god that is not changed |
| SL1a 7 | *bēl bēlī šar šarrī abu ālid ilī rabûti* | אדון האדונים, מלך המלכים, אב, מוליד האלים הגדולים, | דברים י:יז | [equivalent] | the superlative genitive: lord of lords |
| SL1a 7 | *bēl bēlī šar šarrī abu ālid ilī rabûti* | אדון האדונים, מלך המלכים, אב, מוליד האלים הגדולים, | – | [cognate] | the word: *ālid* ~ ילד |
| SL1a 11a | *ina lumun attalî sîn ša ina arhi ūmi iššakna* | מפני רוע ליקוי סִין אשר בחודש (פלוני), ביום (פלוני), הושם, | ירמיהו י:ב | [divergence] | the same signs: there not to be feared, here named with their date |
| SL1a 11b | *ina lumun idāti ittāti lemnēti lā ṭābāti* | מפני רוע סימנים ואותות רעים, לא טובים, | – | [cognate] | the word: *ittu* ~ אות; *ṭābu* ~ טוב |
| SL1a 13 | *ša šarri u šakkanakki šumīšunu tazakkar* | של המלך והמושל – את שמותיהם אתה מזכיר; | ישעיהו מה:ג | [equivalent] | a god who utters the name of a king makes him king |
| SL1a 13 | *ša šarri u šakkanakki šumīšunu tazakkar* | של המלך והמושל – את שמותיהם אתה מזכיר; | – | [cognate] | the word: *zakāru* ~ זכר; *šumu* ~ שם |
| SL1a 15 | *u enša tušamṣû mala danni* | ואת החלש אתה משווה אל החזק; | שמואל א ב:ד | [equivalent] | the weak made equal to the strong |
| SL1a 15 | *u enša tušamṣû mala danni* | ואת החלש אתה משווה אל החזק; | שמואל א ב:ח | [equivalent] | the poor raised, beside nobles |
| SL1a 17 | *aštammarka ibšâka uznāya* | מעריץ אני אותך, לך אוזניי; | תהלים קכג:ב | [divergence] | the servant waits: there with the eyes on the hand, here with the ears for the word |
| SL1a 24 | *āmiru libāšanni ina puhri lū šemât qibītī* | הרואה (אותי) יֵבוֹשׁ מפניי, באספה תהי נשמעת אמירתי; | תהלים ו:יא | [cognate] | *bâšu* ~ בוש; there the enemies; here "who sees me", not said to be one |
| SL1b 17 | *ša šarri u šakkanakki šumīšunu tanambi* | של המלך והמושל – את שמותיהם אתה קורא. | ישעיהו מה:ג | [equivalent] | the king called by name |
| SL1b 17 | *ša šarri u šakkanakki šumīšunu tanambi* | של המלך והמושל – את שמותיהם אתה קורא. | ישעיהו מה:ג | [cognate] | *šumu* ~ שם |
| SL1b 19 | *šumka azkur [i]bšâka uznāya* | את שמך הזכרתי, לך אוזניי; | – | [cognate] | the word: *šumu* ~ שם; *zakāru* ~ זכר; *uznu* ~ אוזן |
| SL1b 24 | *[ina] pī nišī liššakin tanitt[ī]* | בפי האנשים תושם תהילתי; | משלי כז:ב | [equivalent] | one's praise in the mouth of others |
| SL1b 27 | *ilī lizziz ina imittīya* | אֵלִי יעמוד לימיני, | תהלים קט:לא | [equivalent] | a god who stands at the right hand |
| SL1b 27 | *ilī lizziz ina imittīya* | אֵלִי יעמוד לימיני, | תהלים קט:לא | [divergence] | here a god on the right and a goddess on the left, sent by a third |
| SL1b 28 | *ištarī lizziz ina šumēlīy[a]* | אֵלָתִי תעמוד לשמאלי, | – | [cognate] | the word: *šumēlu* ~ שמאל |
| SL1b 37 | *ūmīšam-ma adi ūm balṭāku* | יום יום, כל ימי חיי, | תהלים קמו:ב | [equivalent] | praise as long as life |
| SE1a 6 | *bābil mīli u hengalli murīš nārāti* | מביא הגאות והַשִּׁפְעָה, הַמֵּגִיל את הנהרות; | – | [cognate] | the word: *nāru* ~ נהר |
| SE1a 7 | *ina tâmāti u ṣuṣê tudešši nuhša* | בַּיַּמִּים ובסבכי־הקנים אתה מדשיא שפע, | בראשית א:יא | [cognate] | *dešû* ~ דשא: there the earth, here Ea, in the waters |
| SE1a 8 | *ina qerbēti tušabši napišti nišī ašnan* | בנאות אתה מביא לכלל הוויה את נפש האנשים, את הדגן. | תהלים קד:יד | [equivalent] | water, growth and bread for man, in one order |
| SE1a 8 | *ina qerbēti tušabši napišti nišī ašnan* | בנאות אתה מביא לכלל הוויה את נפש האנשים, את הדגן. | – | [cognate] | the word: *napištu* ~ נפש |
| SE1a 12 | *ana ilī rabûti tanamdin milka* | לאלים הגדולים אתה נותן עצה. | ישעיהו מ:יד | [divergence] | there God needs no counsellor; here all the gods need Ea's counsel |
| SE1a 13 | *ea ina têka ša balāṭi inêš mītu* | אֵאָה, בלחש החיים שלך חי המת. | שמואל א ב:ו | [equivalent] | the god who gives life to the dead |
| SE1a 13 | *ea ina têka ša balāṭi inêš mītu* | אֵאָה, בלחש החיים שלך חי המת. | – | [cognate] | the word: *mītu* ~ מת |
| SE1a 15 | *ulli rēšīya ibi šumī* | הַעֲלֵה את ראשי, קרא את שמי! | תהלים ג:ד | [equivalent] | the raised head |
| SE1a 15 | *ulli rēšīya ibi šumī* | הַעֲלֵה את ראשי, קרא את שמי! | ישעיהו מג:א | [equivalent] | called by name |
| SE1a 15 | *ulli rēšīya ibi šumī* | הַעֲלֵה את ראשי, קרא את שמי! | – | [cognate] | the word: *rēšu* ~ ראש; *šumu* ~ שם |
| SE1a 19 | *atmûya liṭīb eli ili u šarri* | שיחתי תיטב על אֵל ומלך, | תהלים קד:לד | [equivalent] | speech that pleases a god |
| SE1a 19 | *atmûya liṭīb eli ili u šarri* | שיחתי תיטב על אֵל ומלך, | אסתר ג:ט | [cognate] | *ṭiābu eli* ~ טוב על, the same idiom, of a king |
| SE1a 21 | *pû u lišānu lištēmiqūni* | פה ולשון יעתירו בעדי; | – | [cognate] | the word: *pû* ~ פה; *lišānu* ~ לשון |
| SE1a 22 | *ai iqribanni? ai ikšudanni mimma lemnu mimma lā ṭāb[u]* | אל יקרב אליי?, אל ישיגני כל רע, כל לא־טוב, | תהלים צא:י | [cognate] | *qerēbu* ~ קרב: evil that shall not come near |
| SE1a 23 | *u šunu upīš kaššāpi u kaššapti* | והם, מַעֲבָדֵי המכשף והמכשפה – | שמות כב:יז | [cognate] | *kaššaptu* ~ מכשפה |
| SE1a 23 | *u šunu upīš kaššāpi u kaššapti* | והם, מַעֲבָדֵי המכשף והמכשפה – | שמות כב:יז | [divergence] | there the law is on her person, here only her works are undone |
| SE1a 28 | *šamû lihdûka apsu lirīška* | השמים ישמחו בך, האַפְּסוּ יגיל בך, | תהלים צו:יא | [equivalent] | heaven rejoices; the Apsû in the place of the earth |
| SD1 17 | *[ ... lā] pālih ilīšu u ištarīšu ina qātīya l[īmur]* | [… מי שאינו] יָרֵא את אֵלוֹ ואת אֵלָתוֹ – בידיי יִרְאֶה! | תהלים מ:ד | [equivalent] | what happens to one teaches others to fear |
| SD1 18 | *[dannat qātki] ātamar šēret[ki]* | [חזקה ידך]! ראיתי את האשמה (הבאה) ממך, | שמות יד:לא | [equivalent] | to see the hand of a god (the hand is the editor's restoration) |
| SD1 20 | *šamû lihdûki apsu lirīš[ki]* | השמים ישמחו בך, האַפְּסוּ יגיל בך, | תהלים צו:יא | [equivalent] | as SE1a 28 |
| SB1 1 | *en₂ bēlet-ilī bēltu šurbūtu ummu rēmēnītû [ ... ]* | קסם. בֵּלֶת־אִילִי, הגבירה המרוממת, האֵם הרחומה […], | – | [cognate] | the word: *ummu* ~ אם; *rēmēnû* ~ רחום |
| SB1 2 | *alsīki bēltī izizzīm-ma šimî [yâti]* | צעקתי אלייך, גבירתי; עמדי לי ושמעי [אותי]! | תהלים פו:ג | [equivalent] | I call to you |
| SB1 2 | *alsīki bēltī izizzīm-ma šimî [yâti]* | צעקתי אלייך, גבירתי; עמדי לי ושמעי [אותי]! | – | [cognate] | the word: *šemû* ~ שמע |
| SB1 3 | *ešʾēki ashurki kīma sissikti ilīya u ištarīya sissiktaki [aṣbat]* | ביקשתיך, פניתי אלייך; ככנף בגד אֵלִי ואֵלָתִי בכנף בגדך [אחזתי]; | זכריה ח:כג | [equivalent] | to seize the hem is not to let go |
| SB1 3 | *ešʾēki ashurki kīma sissikti ilīya u ištarīya sissiktaki [aṣbat]* | ביקשתיך, פניתי אלייך; ככנף בגד אֵלִי ואֵלָתִי בכנף בגדך [אחזתי]; | שמואל א טו:כז | [equivalent] | the hem of the robe |
| SB1 4 | *aššu dīna dânu purussâ parāsu* | כי לדון דין, להכריע הכרעה, | – | [cognate] | the word: *dīnu*, *dânu* ~ דין, דון |
| SB1 5 | *aššu bulluṭu u šullumu bašû ittīk[i]* | כי להחיות ולהשלים – עִמָּךְ, | תהלים לו:י | [equivalent] | "with you" is life: the same clause as a reason for turning to the god |
| SB1 5 | *aššu bulluṭu u šullumu bašû ittīk[i]* | כי להחיות ולהשלים – עִמָּךְ, | תהלים קל:ד | [equivalent] | "with you", the same clause |
| SB1 5 | *aššu bulluṭu u šullumu bašû ittīk[i]* | כי להחיות ולהשלים – עִמָּךְ, | – | [cognate] | the word: *šullumu* ~ שלם |
| SB1 6 | *aššu eṭēra gamāla u šūzuba tīdî* | כי לחלץ, לחמול ולהציל – אַתְּ יודעת; | – | [cognate] | the word: *edû* ~ ידע |
| SB1 8 | *ina maʾdūti kakkabī šamāmī* | בין כוכבי השמים הרבים | – | [cognate] | the word: *kakkabu* ~ כוכב; *šamāmū* ~ שמים |
| SB1 9c | *ina lumun attalî sîn ša ina arah šabāṭi hamiššerû ūmu iššakna* | מפני רוע ליקוי סִין אשר בחודש שְׁבָט, ביום החמישה עשר, הושם, | – | [cognate] | the word: *Šabāṭu* ~ שבט |
| SB1 9c | *ina lumun attalî sîn ša ina arah šabāṭi hamiššerû ūmu iššakna* | מפני רוע ליקוי סִין אשר בחודש שְׁבָט, ביום החמישה עשר, הושם, | ירמיהו י:ב | [divergence] | the signs of heaven, feared |
| SB1 9h | *ai iṭhâ ai isniq ai iqriba ai ikšudann[i]* | אל ייגש, אל יגיע, אל יקרב, אל ישיגני! | תהלים צא:י | [cognate] | *qerēbu* ~ קרב; the man and his house: there a promise, here a request |
| SB1 10 | *maṣhata muhrīnnī-ma leqî unnīnīya* | קמח־מַצְחַתּוּ קבלי ממני, וקחי את שוועותיי; | – | [cognate] | the word: *leqû* ~ לקח |
| SB1 11 | *lušpurki ana ilīya zenî ištarīya zenīti* | אשלח אותך אל אֵלִי המתאנף, אל אֵלָתִי המתאנפת, | איוב לג:כג | [divergence] | an intercessor before the god: there a messenger, here the man himself sends a goddess |
| SB1 13 | *ina bīri u šutti ittanaškanam-ma* | בבחינה ובחלום הוא מושם עליי פעם אחר פעם. | שמואל א כח:ו | [equivalent] | dream and oracle as the two channels |
| SB1 13 | *ina bīri u šutti ittanaškanam-ma* | בבחינה ובחלום הוא מושם עליי פעם אחר פעם. | שמואל א כח:ו | [divergence] | Saul gets no answer, here the answer keeps coming, and is evil |
| SB1 16 | *ilī šabsu l[itūra ištarī zenītu lissahra]* | אֵלִי הכועס ישוב, [אֵלָתִי המתאנפת תפנה אליי]; | שמות לב:יב | [equivalent] | "return" from anger; asked of God himself, here brought about by another deity |
| SB1 16 | *ilī šabsu l[itūra ištarī zenītu lissahra]* | אֵלִי הכועס ישוב, [אֵלָתִי המתאנפת תפנה אליי]; | הושע יד:ה | [equivalent] | "return" from anger |
| SB1 16 | *ilī šabsu l[itūra ištarī zenītu lissahra]* | אֵלִי הכועס ישוב, [אֵלָתִי המתאנפת תפנה אליי]; | הושע יד:ה | [divergence] | there asked of God himself; here another deity brings it about |
| SB1 19 | *bēlet-ilī bēltu šu[rbūtu ṣābitat abbūt enši]* | בֵּלֶת־אִילִי, הגבירה המרוממת, [האוחזת באבהות החלש], | – | [cognate] | the word: *abbūtu* ~ אב |
| SB1 19 | *bēlet-ilī bēltu šu[rbūtu ṣābitat abbūt enši]* | בֵּלֶת־אִילִי, הגבירה המרוממת, [האוחזת באבהות החלש], | תהלים סח:ו | [equivalent] | fatherhood towards the weak |
| SB1 22 | *ṣulūlki rapšu ta[yyarātūki kabtātu? libšânim-ma]* | צילך הרחב, שיבות־רחמייך [הנכבדות? – יהיו לי], | תהלים לו:ח | [equivalent] | shade as shelter |
| SB1 22 | *ṣulūlki rapšu ta[yyarātūki kabtātu? libšânim-ma]* | צילך הרחב, שיבות־רחמייך [הנכבדות? – יהיו לי], | – | [cognate] | the word: *ṣulūlu* ~ צל |
| SB1 27 | *[šikara? rēša?] tanaq[qi? šipta?] šalāšī[šu?] tama[nnū-ma? teslīssu? iššemmi?]* | [שיכר? מובחר?] תנסך?; [את הקסם?] שלוש פעמים? תמנה?, [ותחנונו? יישמע?]. | – | [cognate] | the word: *manû* ~ מנה |
| SB2 9 | *[ ... ] šipta muballiṭat mī[ti]* | […] קסם, המחיה את המת, | שמואל א ב:ו | [equivalent] | the deity who gives life to the dead |
| SB2 9 | *[ ... ] šipta muballiṭat mī[ti]* | […] קסם, המחיה את המת, | – | [cognate] | the word: *mītu* ~ מת |
| SB2 10 | *[ina pī]ki iballuṭ marṣu inessi tānēhšu* | [מפיך] חי החולה, מתרחקת אנחתו. | – | [cognate] | the word: *tānēhu* ~ אנחה |
| SB2 13 | *[šaqâ]ti manzāza ina šamê šubatki [ṣ]īrat* | [גבוהה אַתְּ] במעמד, בשמים מושבך נשגב. | תהלים קיג:ה | [cognate] | *šubtu*, root ישב: the high seat in heaven |
| SB2 16 | *[ana nī]š qātīya qūlīm-ma šemî yât[i]* | [לנשיאת] ידיי האזיני, ושמעי אותי! | תהלים כח:ב | [equivalent] | hearing, supplication and lifted hands together |
| SB2 16 | *[ana nī]š qātīya qūlīm-ma šemî yât[i]* | [לנשיאת] ידיי האזיני, ושמעי אותי! | – | [cognate] | the word: *nīšu* ~ נשא |
| SB2 20 | *[ ... us]hī? murṣī ša bašû ina zumrī[ya?]* | […] נִסְחִי? את חָלְיִי אשר בגופי; | – | [cognate] | the word: *nasāhu* ~ נסח |

### Key findings
- **One verb from the dream to the sin** (SN1 5–16): *pašāru*, the verb of dream-interpretation (פשר, Dan 2), is said of the day, of evil dreams and signs, then of the sin and of the god's liver. To interpret, to forgive and to be appeased are one act of untying.
- **Prayer for a king's fear** (SB1 9a–9h, SD1 9a–9d, SL1a 11a–c): the eclipse lines enter a ready prayer at a different place in every copy. One names Šamaš-šumu-ukīn and the 15th of Šabāṭu, one Assurbanipal with the date still "so-and-so". Jer 10:2 says not to fear these very signs.
- **"In my palace and my land" / "in my house"** (SL1a 11c / SE1a 14d): the same formula in the mouth of a king and of a private man, Banītu-tēreš, whose god is Sîn.
- **The goddess is sent** (SB1 11–12, 20–21): the man sends Bēlet-ilī to his own angry god, his goddess and the god of his city, and then to Marduk. The personal god is nearer and smaller, and he is the one who does not listen.
- **"With you" as a reason** (SB1 4–6, SL1a 14): *bašû ittīki* "is with you" gives the ground of the plea, as in Ps 36:10 and 130:4.
- **Speech is what is asked for** (SL1a 18–25, SL1b 23–25, SE1a 16–21): that what I say be heard, done, agreed to. "Speaking, hearing, consenting" becomes a guardian spirit that walks beside the man.
- **A god who needs counsel** (SE1a 12): Ea's greatness is that all the gods need his advice; Isa 40:14 makes the opposite the proof of greatness.
- **To see in my hands** (SD1 17): the sufferer as a lesson for whoever does not fear his god; word for word an idiom of Ludlul.

### Decisions
- **A fixed string changed:** *lumunšu yâši u bītīya* is `הרוע שלו אליי ואל ביתי –` (was `רועו אליי …`): plain `רועו` reads "his shepherd". All other strings of §7.2 that have a copy here bear their Akkadian and stand.
- *aššum banî ili u šarri bašû ittīka* (SL1a 14): an infinitive, by the pattern of SB1 5 (eBL's lemma: the participle). *banî šumīya* (18): "the beauty of my name", with eBL and the dictionaries; "to build my name" is in **תרגומים**.
- *zikir šaptīšu lā ušamsaku*: Š of *masāku* `מאס ב־` (eBL's lemma *nasāku* is a slip). *atkalka* SL1b 18 is eBL's emendation: `?`.
- *šērtu* + the goddess's suffix (SD1 18): `האשמה (הבאה) ממך` – the word is both guilt and its punishment; `אשמתך` would say that she is guilty.
- *šurbû zikirka* (SE2 10): stative plural, "exalt", by the parallel statives of 11–13.
- *mār ilšu* `בן אֵלוֹ`; a name in the form is written as the copy has it, and the note says no more of the man than the copy does.
- *anu u ellil hadiš rīšūka* `יגילו בך`: a future form for the stative, because the root `גיל` has no usable present.
- *bīt ayyakki* `בית מקדש`, without the article (the article would name the Temple of Jerusalem).
- `חכם` renders both *apkallu* and *eršu* (both by the precedents); `חי` both *balāṭu* and *nêšu* (a note at SE1a 13); `הכול` *kiššatu*, *kalāma*, and *kullatu* where it stands alone.

### Proposals
**Gate bugs (right word kept):** SE1a 3 `המבורך` (*karūbu*): licence `kar[uū]b`; SL1b 26 `בהֵן הנאמן שלך` (*ina annīka*, no *u*): make the `ו` of the formula optional; SD1 9a, five names and two suffixed gods in seven words: the vocalization count should skip names.
**Strings:** *bēlu šurbû* `האדון המרומם`; *bēltu šurbūtu / šaqūtu / rēmēnītû* `הגבירה המרוממת / הגבוהה / הרחומה`; *ummu rēmēnītû* `האֵם הרחומה`; *ša qabêya līpušū* `יעשו את אשר אומַר`; *ina têka ša balāṭi* `בלחש החיים שלך`; *anu (u) ellil hadiš rīšūka* `בשמחה יגילו בך`; *ina bīri u šutti ittanaškanam-ma* `בבחינה ובחלום הוא מושם עליי פעם אחר פעם`; *maṣhata muhrīnnī-ma leqî unnīnīya* `קמח־מַצְחַתּוּ קבלי ממני, וקחי את שוועותיי`; *ana marduk šarri ilī bēli rēmēnî* `אל מרדוך, מלך האלים, האדון הרחום`; *adi ūm balṭāku* `כל ימי חיי`; *hūṣ hīp libbi* `דכדוך שבר־לב` (Maqlû; SS6 18); *ina qātīya līmur* `בידיי יִרְאֶה` (Ludlul).
**Epithets:** *muštālu* `מתון`; *eddēšû* `המתחדש תמיד`; *mumaʾʾiru* `הַמְּצַוֶּה על`; *gāmir dīnī* `הגומר דינים`; *mušīm šīmāti* `גוזר הגורלות`; *gišhurru* `צורה`; *šakkanakku* `מושל`; *hāʾiṭu* `החוקר`; *munnarbu* (of a god) `מהיר`; *tašīmtu* `תושייה`, *nēmequ* `חוכמה`, *hasīsu* `תבונה`, *itpēšu* `נבון`; *massû* `מנהיג`; *usmu* `הראוי ל־`; *karūbu* `המבורך`; *uršānu* `לוחם`; *tizqāru* `רם־המעלה`; *hīrtu* `האישה הבחירה`; *mušallimu* `המשלים (אותי)`.
**The god acts:** *etēqu* Š `העביר`; *kullumu* `הראה`; *ṣaddu* `איתות`; *tabālu* `נטל`; *hengallu* `שפעה` beside *nuhšu* `שפע`; *dešû* D `הדשיא`; *riāšu* D `הֵגִיל`; *qerbetu* `נאות`; *ṣuṣû* `סבכי־קנים`; *napišti nišī* `נפש האנשים`; *nêʾu irta* `הסב את חזהו לאחור`; *alālu* "acclaim" `הריע`; *mimma šumšu* `כל אשר לו שם`.
**The man:** *šettu* `התרשלות`; *haṭû* (adjective) `פגום`; *pardu* `מבעית`; *kasû* D `כפת`; *atwû* `שיחה`; *emēqu* Št `העתיר בעד`; *bâru* "endure" `התקיים`; *ebēbu* G `נקה`; *minâtu* `מידות`, *mešrêtu* `איברים`; *kummulu* `רוגז מאוד`; *nashuru* `פנייה`; *šassūru* `בטן`; *riksu* of witchcraft `קשר` (in the rite `מערך`); *upīš* `מַעֲבָדֵי`.
**Open:** SN1 5 *pāšir ūmi*; SN1 11 *šupṭuru*; SL1b 2 *munnerbu*, 23 *taqbû*; SE1a 17 *qībīka*; SE2 7–8, 15 *namtar*; SB1 13, what "is set" in divination and dream; SB2 4.

## UG-B (2026-12-23): SG1a, SG1b, SA1a, SA1b, SA2, SA4, SS1, SS2, SS3, SS5, SS6, SK1, SK5

395 entries, all drafted; the project is whole (643), and `translation--intro.rtl.md` covers all of it. **Readings, each a full pass:** (1) fidelity, Akkadian beside Hebrew; (2) consistency (`lexmap`, `formulas`, `notes`, SG1a / 1b against SB1, SA1a against SA1b); (3) the `>` lines alone.
**The English:** opened only after the Hebrew of that text stood on disk; SS1 in two parts, the others whole, so SG1b (43 lines) and SS6 (46) went over the 40 lines of a section. All by one translator; nobody else has read it before the independent review (Review 2 below).

### Parallels index (UG-B)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| SG1a 1 | *en₂ gula bēltu šurbūtu ummu rēmēnītû āšibat šamê ellūti* | קסם. גּוּלָה, הגבירה המרוממת, האֵם הרחומה, היושבת בשמים הטהורים, | – | [cognate] | the word: *ašābu* ~ ישב; *ummu* ~ אם |
| SG1a 20 | *gula bēltu šurbūtu ṣābitat abbūt enši* | גּוּלָה, הגבירה המרוממת, האוחזת באבהות החלש, | – | [cognate] | the word: *abbūtu* ~ אב |
| SG1b 5 | *dīna dīnī purussâ pursī hibilta šullimī* | דין דוּני, הכרעה הכריעי, את החבלה השלימי! | – | [cognate] | the word: *šalāmu* D ~ שילם |
| SG1b 11 | *ibšâki uznāya eṭrīnnī-ma ilūtki lud[lul]* | לך אוזניי; חלצי אותי, ואת אֵלוּתֵךְ אפאר! | תהלים נ:טו | [equivalent] | rescue and then praise: there in the mouth of God, here of the man |
| SG1b 15' | *murṣu dannu linnassih-ma namirta lūmur* | החולי החזק יינסח, ונהרה אראה נא! | – | [cognate] | the word: *nasāhu* ~ נסח |
| SG1b 17' | *[u anāku] āšipu aradki dalī[līki ludlul]* | [ואני], האשף, עבדך, את תפארתך [אפאר]! | דניאל א:כ | [cognate] | *āšipu* ~ אשף: the exorcist, here the one who recites, "your servant" |
| SA1a 5 | *šākin upê bēl abūbi mušabriq berqi [an]zâ [ ... ]* | הַשָּׂם עֲנָנָה, אדון המבול, המבריק ברקים, את אַנְזוּ […], | תהלים עז:יט | [cognate] | *berqu*, *barāqu* ~ ברק: the storm god's lightning |
| SA1a 5 | *šākin upê bēl abūbi mušabriq berqi [an]zâ [ ... ]* | הַשָּׂם עֲנָנָה, אדון המבול, המבריק ברקים, את אַנְזוּ […], | – | [equivalent] | the word: *abūbu* ~ מבול |
| SA1a 11 | *[mu]šabriq berqi nāš aban [šam]ê u išāti* | המבריק ברקים, הנושא אבן שמים ואש, | יהושע י:יא | [equivalent] | stones from heaven |
| SA1a 11 | *[mu]šabriq berqi nāš aban [šam]ê u išāti* | המבריק ברקים, הנושא אבן שמים ואש, | תהלים יח:יד | [equivalent] | hail and fire together |
| SA1a 11 | *[mu]šabriq berqi nāš aban [šam]ê u išāti* | המבריק ברקים, הנושא אבן שמים ואש, | – | [cognate] | the word: *našû* ~ נשא; *išātu* ~ אש |
| SA1a 13 | *[ilu kāṣir]i erpeti ina qereb šamê* | [האל הקושר] ענן בקרב השמים, | תהלים קמז:ח | [equivalent] | clouds and then rain, in one order (13–14) |
| SA1a 14 | *šāqû anqulli mušaznin nuhši* | המשקה את החורב, הממטיר שפע, | – | [cognate] | the word: *šaqû* ~ השקה |
| SA1a 17 | *ilu ša ana rigmīšu nišī ušharrara* | האל אשר לקולו יקפאו האנשים, | תהלים קד:לב | [equivalent] | the earth trembles: there at a look, here at a voice |
| SA1a 18 | *uhtappâ qerbētu ihillū ṣērū* | יישברו הנאות, יָחִילוּ השדות, | תהלים כט:ח | [cognate] | *hiālu* ~ חיל: the voice makes the open land writhe, the same verb and agent |
| SA1a 18 | *uhtappâ qerbētu ihillū ṣērū* | יישברו הנאות, יָחִילוּ השדות, | תהלים כט:ה | [equivalent] | the voice breaks: there cedars, here meadows |
| SA1a 23 | *mugur ikribīya šeme teslītī* | הַתְרַצֵּה לתפילותיי, שמע את תחנוני! | – | [cognate] | the word: *šemû* ~ שמע |
| SA1a 27a | *anāku šarru-kīn mār ilīšu arad pālihka* | אני, סַרְגּוֹן, בן אֵלוֹ, עבדך הירא אותך, | ישעיהו כ:א | [cognate] | *Šarru-kīn* ~ סרגון: the same name |
| SA1b 13' | *rēmannī-ma bēlu šime tes[lītī]* | רחם עליי, אדון, שמע את תחנוני; | – | [cognate] | the word: *rêmu* ~ רחם |
| SA1b 14' | *hulliq ayyābīya ṭurud lem[nūtīya]* | הַאֲבֵד את אויביי, גָּרֵשׁ את מְרֵעַי; | – | [cognate] | the word: *ayyābu* ~ אויב |
| SA1b 23' | *[du₃-du₃]-bi enūma adad ina qereb šamê rigimšu ittanandû* | [מעשהו]: כאשר אדד בקרב השמים את קולו משליך ומשליך, | תהלים יח:יד | [equivalent] | thunder is a god's voice: there "given", here "thrown" |
| SA2 3 | *[ ... e]rpēti muṣallil ūmi* | […] עננים, הַמֵּצֵל על היום, | – | [cognate] | the word: *ṣullulu* ~ צל |
| SA2 7 | *[šu]mūka [ ... ] šemû zikirka* | שמותיך […] נשמע זִכרך. | – | [cognate] | the word: *šumu* ~ שם; *zikru* ~ זכר |
| SA2 8 | *[in]a rigmī[ka h]adû hursānū* | בקולך שמחים הָרָמוֹת, | תהלים עז:יט | [equivalent] | the voice of thunder and what it does to the earth |
| SA2 8 | *[in]a rigmī[ka h]adû hursānū* | בקולך שמחים הָרָמוֹת, | תהלים עז:יט | [divergence] | there the earth shakes; here the mountains rejoice |
| SA2 9 | *[qe]rbētu [h]uddâ rīšū ugārū* | הנאות משומחות, השדמות יגילו, | תהלים צו:יב | [equivalent] | the field rejoices at a god's coming |
| SA2 12 | *tašammid urqītu tusallam šabsa* | *מרבה* אתה את הירק, משלים עם הכועס. | – | [cognate] | the word: *urqītu* ~ ירק |
| SA2 15 | *šumka ṭāba lultammara ana nišī rapšāti* | את שמך הטוב אעריץ לאנשים הפרושים לרוחב! | – | [cognate] | the word: *šumu ṭābu* ~ שם טוב |
| SA4 12 | *... [ ... ] ... mudeššû hegal[li]* | … […] … המדשיא שפעה, | – | [cognate] | the word: *dešû* ~ דשא |
| SA4 22 | *[adad ... ] turdam-ma ina ālīya ta[mqut]* | [אֲדַד, …] ירדה ובעירי נפלה; | מלכים א יח:לח | [equivalent] | a god's fire falls |
| SA4 22 | *[adad ... ] turdam-ma ina ālīya ta[mqut]* | [אֲדַד, …] ירדה ובעירי נפלה; | מלכים א יח:לח | [divergence] | there the fire answers the prayer; here it is the reason for praying |
| SA4 23 | *[ina] qab[īka išātu ištu] šamê turda[m-ma]* | בְּאָמְרְךָ [אש מן] השמים ירדה, | מלכים ב א:י | [equivalent] | fire comes down from heaven ("fire from" is restored here) |
| SA4 23 | *[ina] qab[īka išātu ištu] šamê turda[m-ma]* | בְּאָמְרְךָ [אש מן] השמים ירדה, | – | [cognate] | the word: *warādu* ~ ירד |
| SA4 26 | *[i]l ālīya u l[ū ila ma]mma uqallû[šu]* | את אֵל עירי או [אֵל] כלשהו קָלוּ; | – | [cognate] | the word: *qalû* ~ קלה |
| SA4 32 | *[lū l]ā iqarriba lū lā ikaššadanni yâ[ti]* | שלא יקרב, שלא ישיגני, אותי! | תהלים צא:י | [cognate] | *qerēbu* ~ קרב: evil that shall not come near |
| SS1 2 | *nūru eddēšû pētû pān nišī mukallim nūri* | אור מתחדש תמיד, הפותח את פני האנשים, הַמַּרְאֶה אור, | – | [cognate] | the word: *petû* ~ פתח; *pānū* ~ פנים |
| SS1 10 | *eṭla ēda tappâ tušarši* | לְעֶלֶם יחיד – חבר אתה מַקְנֶה, | תהלים סח:ז | [equivalent] | the god gives the lonely someone to be with |
| SS1 12 | *edlūti sikkūr šamê tupatti* | את נִגְרֵי השמים הנעולים אתה פותח, | – | [cognate] | the word: *petû* ~ פתח |
| SS1 12 | *edlūti sikkūr šamê tupatti* | את נִגְרֵי השמים הנעולים אתה פותח, | דברים כח:יב | [equivalent] | heaven is opened: there for rain, here for the sun |
| SS1 13 | *ana lā nāṭili tašakkan nūra* | לְמִי שאינו מביט אתה שם אור, | תהלים קמו:ח | [equivalent] | light for those who do not see |
| SS1 15 | *ina libbi immeri tašaṭṭar šīra* | בקרב הכבש אתה כותב בשר, | – | [cognate] | the word: *šaṭāru* ~ שוטר; *šīru* ~ שאר |
| SS1 17'c | *lū mimma huṣāb narkabtīy[a] iššebir-ma* | אם כל שבב ממרכבתי נשבר – | – | [cognate] | the word: *narkabtu* ~ מרכבה; *šebēru* ~ שבר |
| SS1 19 | *līširā idātūya lidmiqā šunātūya* | יתיישרו סימניי, ייעשו לחסד חלומותיי; | – | [cognate] | the word: *šuttu* (pl. *šunātu*) ~ שנה |
| SS1 25 | *ina ulṣi u rīšāti lubil ūmī* | בעליצות ובגיל אוביל את ימיי! | – | [cognate] | the word: *wabālu* ~ הוביל; *ulṣu* ~ עלץ |
| SS1 26 | *kittu lizziz ina imittīya* | האמת תעמוד לימיני, | תהלים פט:טו | [equivalent] | truth as a standing figure |
| SS1 26 | *kittu lizziz ina imittīya* | האמת תעמוד לימיני, | תהלים פט:טו | [divergence] | there before God, here beside the man |
| SS1 27 | *mīšaru lizziz ina šumēlīya* | המישרים יעמדו לשמאלי; | – | [cognate] | the word: *mīšaru* ~ מישרים; *šumēlu* ~ שמאל |
| SS1 29 | *ai ipparku rābiṣ šulmi ina arkīya* | אל יחדל רוֹבֵץ השלום מאחוריי; | בראשית ד:ז | [cognate] | *rābiṣu* ~ רובץ |
| SS1 29 | *ai ipparku rābiṣ šulmi ina arkīya* | אל יחדל רוֹבֵץ השלום מאחוריי; | בראשית ד:ז | [divergence] | there he lies in wait; here a *rābiṣu* of well-being guards the man's back |
| SS1 33 | *šamû lihdûka erṣetu lirīška* | השמים ישמחו בך, הארץ תגיל בך, | תהלים צו:יא | [equivalent] | the whole line: heaven rejoices, earth exults, in one order |
| SS1 33 | *šamû lihdûka erṣetu lirīška* | השמים ישמחו בך, הארץ תגיל בך, | – | [cognate] | the word: *šamû* ~ שמים; *erṣetu* ~ ארץ |
| SS1 33 | *šamû lihdûka erṣetu lirīška* | השמים ישמחו בך, הארץ תגיל בך, | תהלים צו:יג | [divergence] | there they rejoice because the judge is coming; here it is a blessing the man gives the god |
| SS2 3 | *šamaš rēʾû ša nišī ilu muttallu* | שַׁמַשׁ, רועה האנשים, האל הנעלה, | – | [cognate] | the word: *rēʾû* ~ רועה |
| SS2 5 | *muštēšir urhi munnarbi* | המיישר את דרך הבורח, | – | [cognate] | the word: *urhu* ~ אורח |
| SS2 7 | *muštēšir igigî nādin qutrinni ana ilī rabûti* | המיישר את האִיגִיגִי, הנותן קטורת לאלים הגדולים! | – | [cognate] | the word: *qutrinnu* ~ קטורת |
| SS2 10 | *ina paššuri mākālê ilī rabûti šumka azkur* | ליד שולחן המאכל של האלים הגדולים את שמך הזכרתי; | – | [cognate] | the word: *mākālu* ~ מאכל |
| SS2 13 | *[ša ēpu]ša ištu ṣehrīya [adi] rabīya* | [אשר] עשיתי מקטנותי [ועד] גדלותי – | תהלים כה:ז | [equivalent] | deeds of youth still pursue the grown man |
| SS2 13 | *[ša ēpu]ša ištu ṣehrīya [adi] rabīya* | [אשר] עשיתי מקטנותי [ועד] גדלותי – | תהלים כה:ז | [divergence] | here the word "sin" is not said |
| SS2 14 | *ai ikšudanni yâti [li]ssi šār bēr ina zumrīy[a]* | אל ישיגני, אותי! ירחק שלושת אלפים ושש מאות בֵּרוּ מגופי! | תהלים קג:יב | [equivalent] | deeds removed to an uncrossable distance |
| SS3 7 | *ipšu pīka ilū iqul[lū]* | למעשה פיך האלים מאזינים, | – | [cognate] | the word: *pû* ~ פה |
| SS3 15 | *tušteššir dunnamâ tadân ekūti* | אתה מיישר את האביון, דן את היתומה, | תהלים קמו:ט | [equivalent] | the god looks after the orphan |
| SS3 15 | *tušteššir dunnamâ tadân ekūti* | אתה מיישר את האביון, דן את היתומה, | – | [cognate] | the word: *dânu* ~ דין |
| SS3 16 | *enša tuqarrad lā išānâ tušašra* | את החלש אתה עושה גיבור, את מי שאין לו אתה מעשיר. | שמואל א ב:ז | [equivalent] | the god makes rich |
| SS3 16 | *enša tuqarrad lā išānâ tušašra* | את החלש אתה עושה גיבור, את מי שאין לו אתה מעשיר. | שמואל א ב:ז | [divergence] | there he also makes poor; here he only gives |
| SS3 35 | *ša [taqabb]û ina pīka liṣâ damāq[i]* | אשר [תאמר], מפיך ייצא חסדי; | – | [cognate] | the word: *aṣû* ~ יצא |
| SS5 1 | *en₂ šamaš bēlu rabû ša annašu anna ullašu ulla* | קסם. שַׁמַשׁ, האדון הגדול, אשר "הֵן!" שלו – הֵן, "לא!" שלו – לא, | במדבר כג:יט | [equivalent] | a god whose word does not change |
| SS5 3 | *mušpēl idāti ittāti mal[a bašâ d]umqa* | ההופך סימנים (ו)אותות, ככל [אשר יהיו], לחסד, | דניאל ו:ט | [divergence] | there a royal word that nobody can change; here the god of the unchanging word is asked to change signs |
| SS5 7 | *inanni ittu lemuttu ša ina ṣērīya ibbašû* | עתה, האות הרע אשר עליי היה – | – | [cognate] | the word: *ittu* ~ אות |
| SS5 10 | *lumnu šū šupṭir eṭir napišta pusus ina zumrīya* | את הרוע ההוא הַפְטֵר, חַלֵּץ את הנפש, מְחֵה (אותו) מגופי! | ישעיהו מג:כה | [equivalent] | to wipe away |
| SS5 10 | *lumnu šū šupṭir eṭir napišta pusus ina zumrīya* | את הרוע ההוא הַפְטֵר, חַלֵּץ את הנפש, מְחֵה (אותו) מגופי! | ישעיהו מג:כה | [divergence] | there sin, from memory; here evil, from the body |
| SS5 12 | *šalmiš ina mahar ilū[t]īka rabīti luttallak ina ṣērīya* | בשלום לפני אֵלוּתְךָ הגדולה אתהלך *בשדה שלי*; | תהלים קטז:ט | [cognate] | *alāku* ~ הלך: to walk about before the god after the rescue, an iterative stem in both |
| SS5 13 | *nūrka lūmur ṣētka luš[tahhun]* | את אוֹרְךָ אראה, בשָׁרָבְךָ [אתחמם]; | קהלת יא:ז | [equivalent] | to live is to see the sun |
| SS5 15 | *ūmīya urrik [ ... ]* | את ימיי הַאֲרֵךְ […] | – | [cognate] | the word: *arāku* ~ ארך |
| SS5 16 | *itta lemutta usuh kiṣir lumni idi ina ṣērīya* | את האות הרע נְסַח, את קשר הרוע השלך מעליי! | – | [cognate] | the word: *nasāhu* ~ נסח |
| SS6 4 | *[šamaš] mīta bulluṭu kasâ paṭāru ina qātīkā-ma* | [שַׁמַשׁ], להחיות מת, לפטור כָּפוּת – בידך! | תהלים קמו:ז | [equivalent] | the god sets the bound free |
| SS6 6 | *ṣibit māmīti u ṣibit tulîya ša rūʾa itbārī iṣbatu* | אחיזת השבועה ואחיזת שָׁדַיי, אשר עמיתי, ידידי, אחז, | בראשית כד:ב | [divergence] | an oath by touching the body: there it is asked for, here the seizing is the trouble |
| SS6 7 | *lū qātīšu iššâ [lū] ina pīšu uṣṣâ lū ahu lū ahātu* | בין שאת ידיו נשא, [בין] שמפיו יוצא, בין אח, בין אחות, | – | [cognate] | the word: *našû qāta* ~ נשא יד; *ahu*, *ahātu* ~ אח, אחות |
| SS6 16 | *eli āmarīya marṣāku* | על רוֹאַיי קשה אני, | תהלים לח:יב | [equivalent] | those around the sufferer cannot bear him |
| SS6 19 | *ina ūmi annî adi sebēšu u sebēšu lū pašir lū paṭ[ir]* | ביום הזה, עד שבע פעמים ושבע פעמים, יהי מותר, יהי פטור! | ויקרא כו:כא | [divergence] | seven as the measure of punishment there, of release here |
| SS6 20 | *annû ṣalam bu[nnanīšu] ša annanna mār annanna [ ... ]* | זה צלם תווי־הפנים של פלוני בן פלוני […] | – | [cognate] | the word: *ṣalmu* ~ צלם |
| SS6 23 | *lū ša ahṭû uqalli[lu ešēṭu]* | בין שחטאתי, הֵקַלְתִּי, [התרשלתי], | – | [cognate] | the word: *haṭû* ~ חטא; *qalālu* ~ קלל, הקל |
| SS6 26 | *amsi qātīya u tulîya ana mu[hhīšu] u lānīšu ašpuk* | רחצתי את ידיי ואת שָׁדַיי, על קודקודו ועל גזרתו שפכתי; | דברים כא:ו | [equivalent] | hands washed over another body |
| SS6 26 | *amsi qātīya u tulîya ana mu[hhīšu] u lānīšu ašpuk* | רחצתי את ידיי ואת שָׁדַיי, על קודקודו ועל גזרתו שפכתי; | – | [cognate] | the word: *šapāku* ~ שפך |
| SS6 27 | *epšētē[šu] ana muhhīšu u lānīšu lillikū* | מעשיו על קודקודו ועל גזרתו ילכו! | תהלים ז:יז | [equivalent] | the deed comes back on the doer's head |
| SS6 28 | *anāku lubbib luzku* | אני אֶנָּקֶה, אזכה; | תהלים עג:יג | [cognate] | *zakû* ~ זכה, with washing and cleanness |
| SS6 28 | *anāku lubbib luzku* | אני אֶנָּקֶה, אזכה; | תהלים עג:יג | [divergence] | there an image of an upright life; here an act, poured over a figure |
| SS6 33 | *mersa sebe akal tilpā[nāti sebe akal kamān]āti* | מֶרְסוּ, שבעה לחמי מקלות־הטלה, [שבעה לחמי] כַּוָּנִים, | ירמיהו ז:יח | [cognate] | *kamānu* ~ כוון: the same word, in an offering to a deity of heaven |
| SS6 34 | *akal kamān zīzi [ ... ] ina mahar šamaš tašakkan* | לחם־כַּוָּן של כוסמין […] לפני שַׁמַשׁ תשים; | – | [cognate] | the word: *kamānu* ~ כַּוָּן |
| SS6 38 | *[kay]yāna qātīšu u tulîšu ina šamni tamessi* | תמיד את ידיו ואת שָׁדָיו בשמן תרחץ, | – | [cognate] | the word: *šamnu* ~ שמן |
| SK1 1 | *en₂ attunu kakkab[ū gašrūtu?]* | קסם. אתם הכוכבים [הכבירים?], | – | [cognate] | the word: *kakkabu* ~ כוכב; *attunu* ~ אתם |
| SK1 1 | *en₂ attunu kakkab[ū gašrūtu?]* | קסם. אתם הכוכבים [הכבירים?], | דברים ד:יט | [divergence] | the turning to the stars that the verse warns of |
| SK1 2 | *[anu (u?)] ellil ibnûkunūši* | [אָנוּ] (ו)אנליל בנו אתכם, | תהלים ח:ד | [equivalent] | the stars are a god's work |
| SK1 2 | *[anu (u?)] ellil ibnûkunūši* | [אָנוּ] (ו)אנליל בנו אתכם, | תהלים ח:ד | [divergence] | there they are not addressed |
| SK5 4 | *alsīkunūši aššu annanna rēʾû binû[t qātīkunu]* | צעקתי אליכם למען פלוני, הרועה, בניין [ידיכם]: | – | [cognate] | the word: *rēʾû* ~ רועה; *banû* ~ בנה |
| SK5 5 | *kussâ agâ haṭṭa <šemer> hurāṣi šibirra [qašta]* | כיסא, כתר, ⟨צמיד⟩ זהב, שרביט, מקל־רועים, [קשת] | – | [cognate] | the word: *kussû* ~ כיסא; *qaštu* ~ קשת |
| SK5 8 | *ana annanna mār annanna rēʾî binût qātīkunu luddin-[ma]* | ולפלוני בן פלוני, הרועה, בניין ידיכם, אתן. | תהלים עב:א | [divergence] | asking a god to give to the king: there directly, here through the hands of the one who prays |
| SK5 12 | *ka-inim-ma šu-il₂-la₂ kaskal-meš-ke₄* | נוסח: נשיאת־יד לָאֳרָחוֹת. | שופטים ה:כ | [equivalent] | the stars have roads |

### Key findings
- **Two faces of one voice** (SA1a 17–20, SA2 8–10): at Adad's voice people freeze and the fields writhe; at the same voice the mountains rejoice and people cheer. *hiālu* is the verb of Ps 29:8 (`יָחִיל`), with the same agent, the voice.
- **The thunder answers** (SA1b 20', 23'): the prayer is recited while Adad "throws his voice", and it asks the god to cry out to the man; elsewhere the man cries to the god.
- **Protection from the god, asked of the god** (SA4 22–32): fire has come down from heaven on the city, and the man asks Adad to keep "the evil of your voice" away from him.
- **Heaven rejoices, earth exults** (SS1 33): Ps 96:11 whole, two subjects and two verbs in one order. Only Šamaš has the earth here, and only in most of his copies; the other prayers with this blessing (and three copies of this one) have the Apsû.
- **Reading and writing** (SS1 14–15): Šamaš reads a sealed tablet without opening it, and writes his answer in flesh inside the sheep: the god's text is read in a body.
- **What makes a man pray** (SS1 17a–17'H): the copies insert an eclipse, a splinter of Šamaš-šumu-ukīn's chariot, or red ants in the house of a private man, Aplūtu, in the same place and with the same words of fear.
- **The unchanging word asked to change** (SS5 1–3, 8–10): the god whose "yes" is yes is "he who turns signs to good".
- **The trouble is a grip** (SS6): an oath-gesture that will not let go; the man washes his hands and breasts, pours over a figure, and says "may his deeds go upon his head" (Ps 7:17; Deut 21:6).
- **Kingship from the stars** (SK5 5–8): throne, crown, sceptre were given "on a former day" and are asked for again, to pass through the hands of the one who prays.

### Decisions
- **No fixed string of §7.2 was changed.** SG1a repeats SB1, and SA1b repeats SA1a, word for word wherever the Akkadian does.
- *ūmu lā anīhu* `סערה שאינה עייפה` ("storm", by the sense; "day" is in **תרגומים**). *upû* `עֲנָנָה` beside *erpetu* `ענן`.
- *muttabbil* `המוליך(ה)` of battle and of the lands, against `הנושאת` of weapons (SI2 6): a split by sense.
- SA4 22: the lost subject is the fire (3 fem., by 23 and 25), with eBL; "you came down" (Adad) is in **תרגומים**.
- SA2 12, tablet *[t]u-šam-id*: read as *mâdu* Š, `*מרבה*`; eBL leaves the verb open. SA1b 11 *muballû*: D of *belû* `המכבה` (eBL's lemma *wabālu* is a slip).
- SS1 11 *ana lā išari* `למי שאין בו *כוח־גברים*`, because an heir is asked for; SI2 41 has the same words as "not upright".
- *ina ṣērīya* `עליי` / `מעליי` (SA1a 25a, SS5 7, 16), but `*בשדה שלי*` with "let me walk about" (SS5 12); eBL has "in my steppe" in all of them. The note is at SS5 7.
- SS6 20: "so-and-so" on the figure is probably the one who seized, not the one who prays. SS6 26: what is poured is not named (eBL: the oil of line 38). SS6 13a: two words out of place in one copy, kept.
- SK5 5 follows the order of the tablet (the bracelet before the sceptre), not of eBL's normalized line.
- Names filled in a copy (Sargon, Šamaš-šumu-ukīn, Assurbanipal, Aplūtu, Upāqa-ana-ištarāti): the notes say only what the line or the copy's data say.

### Proposals
**Gate bugs (right word kept; all six are still reported by `verify`):** SA2 9 `השדמות` (*ugāru*) is caught as `דמות`: except `שדמות`, or licence `ug[aā]r`; SS1 6 `בָּבֶל` (*Babili*): licence `b[aā]bil`; SS5 10 `מְחֵה` (*pasāsu*): licence `pas[aā]s|pusus`; SS5 15 `הַאֲרֵךְ` (*arāku* D): licence `ar[aā]k|urrik`; SK1 6 `השדוד` (*habtu*) is caught as `דוד`: licence `habt`; SA1b 16' `בנאמנות הבט בי`, to a god: the formula's regex needs `(הביטי?|הבט)`.
**The storm:** *kaškaššu* `תקיף`; *lā padû* `שאינו חס`; *lā nēʾû* `שאינו נסב לאחור`; *šamru* `סוער`; *rašbu / rašubbu* `נורא`; *dapīnu* `עריץ`; *kadru* `מתנשא`; *sakāpu* `הדף`; *rappu* `סד`; *lâṭu* `בלם`; *šuharruru* `קפא`; *hiālu* `חיל`; *anqullu* `חורב`; *rigma nadû* `השליך קול`; *murtaṣnu* `רועם`; *huršānu* `רָמוֹת`; *ugāru* `שדמות`; *tamirtu* `אחו`; *gugallu* `מפקח התעלות`; *samītu* `מסד החומה`; *niphu* `דליקה`; *andullu* `סוכה`; *namurratu* `נוראות`; *gattu* `קומה`.
**The sun:** *talīmu* `האח החביב`; *sikkūr šamê* `נִגְרֵי השמים`; *rābiṣ šulmi* `רובץ השלום`; *šutlumu* `הרעיף`; *alaktī dummiq* `את הליכתי עשה לחסד`; *elâti (u) šaplâti* `המרומים (ו)התחתיות`; *šupêlu* `הפך`; *namburbû* `נַמְבּוּרְבּוּ`; *ṣētu* `שָׁרָב`; *tāmītu* `מענה`; *ruššû* `אדמדם`; *šār bēr* `שלושת אלפים ושש מאות בֵּרוּ`.
**The man and the rite:** *hibiltu* `חבלה`; *utnēnu* `שיווע`; *gillatu* + *tebû* Š `הסר`; *ṣibit māmīti / tulî* `אחיזת השבועה / השדיים`; *huṣābu* `שבב`; *kulbābu* `נמלים`; *mašaddu* `יצול`; *sihiltu* `עוקץ`; *paris* `גזור`, *paṭir* `פטור` at the end of a rite; *kamānu* `כַּוָּן`; *lū ina riksi lū ina nignakki teppuš* `אם במערך, אם במקטרת תעשה (זאת)`; *kaskal-meš* (of heaven) `אורחות`.
**Open:** SA1a 25 *pî kabti*; SA2 4 *gam-ra-a-ti*, 11–12; SA4 14–15, 27–28; SS1 11; SS3 3–4; SS5 7, 12, 16 *ina ṣērīya*; SS6 13a, 32; SK1 5–6 (singular verbs on the tablet).

## Review 2 (2026-12-23, independent reviewer; all 643 lines)
**Pass 0, blind:** SB1, SS1, SA1a, SE1a, SS6, SA4, SL1a, SS3 (325 lines), each written from the Akkadian and the lemmas alone before any Hebrew, note or English of this project was opened; the renderings (§2, §4, §6, §7, with the fixed strings) had been read first, as the brief asks, so a formula was not blind. The other thirteen prayers were not read blind. eBL's English was opened after the first comparison with our Hebrew.
**`>` lines changed: 48 of 643** – pass 1 (fidelity) 17, pass 2 (consistency) 9, pass 3 (the Hebrew) 22. The index rows follow the new lines. `translation.rtl.md` is not rebuilt: until `build UG`, `verify UG` reports the mismatch.

**Notable changes**
- SS6 6: `אשר עמית, ידידיי, אחזו` → `אשר עמיתי, ידידי, אחז`: *itbārī* is a singular subject with "my", the verb is singular, as in line 7.
- SL1a 21: `ושים עליי` → `שים עליי`: the `ו` came from *-ma*; now identical to SL1b 21.
- SB1 6, SG1a 6, SG1b 8, SD1 5, SB2 13: `את` "you" → `אַתְּ` (R1's rule); the first three are a fixed string.
- SB1 5, SG1a 5, SG1b 9, SL1a 14, SN1 11: `– עמך` → `עִמָּךְ` / `עִמְּךָ`: it read "your people"; the first three are a fixed string.
- SS3 10, SA2 6: `הימים` → `הַיַּמִּים` (*tâmāti* "seas", not "days").
- SL1b 4, 11: `תומר` → `תוּמַר`, as the other copies.
- SE1a 27, SS6 28: `יינקו`, `אינקה` → `יִנָּקוּ`, `אֶנָּקֶה` (they read as `ינק` "suck").
- SA1a 24: `את שפעה` → `את שִׁפְעָתָהּ`: *hegallaša*, "its abundance"; the suffix was lost.
- SE1a 6, SL1a 20: `והשפעה`, `ושפעה הענק` → `והַשִּׁפְעָה`, `ושִׁפְעָה הַעֲנֵק` ("the influence", "the giant").
- SA1b 14': `מרעיי` → `מְרֵעַי` (not "my friends").
- SB2 20: `את החוליים` → `את חָלְיִי` (*murṣī*, "my illness", with eBL).
- SK1 5: *uklu* `האופל` → `החושך` (renderings §6.3).
- SS3 35, SS5 3, SS5 8: preserved words freed from brackets; SS3 18, SS5 6, SS6 2, SA4 33, SA1b 21': a word whose root is wholly restored bracketed.
- SS6 18: `עמי` → `עִמִּי`; SS1 18: `עשה` → `עֲשֵׂה`; SS1 17'b: `עול` → `עֹל`.
- Notes and heads: about twenty claims cut or softened (four verbs "each a step nearer", "the answer is bad", "Anu is the sky", the Igigi as "gods of heaven", the sea read as days at SS3 10).

**Open points**
- *ina ṣērīya*: "on me" stands at SS5 7 and 16. SA1a 25a has lost its context: now `עליי?`, with eBL's "in my steppe" in the note. SS5 12 stays `*בשדה שלי*`, marked: "on me" does not join "let me walk about", and eBL itself is unsure what the steppe is.
- `הנאות` (*qerbētu*, SA1a 18, 20, SA2 9) can be read "the pleasant ones"; pointing does not tell them apart. Left.
- SK1 4 `צרו?` (*eṣēru*) can be read "besieged"; the older corpora have it, so it is left.
- SA4 22 (fire or Adad), SA4 14–15, SA2 4, 11–12, SL1b 23, SS1 11, SS3 4 stay as marked.

**For the coordinator, elsewhere**
- `renderings.md` §7.2: the strings `את יודעת`, `– עמך` need the pointing.
- `הימים` "seas": SI8 4, ESM 31. `השפעה`: EB 28. *hegallaša* `את שפעה`: Maqlû VII 77e, 136 (the same line as SA1a 24).
- `את` "you": AN 55, ISL v27', v39', v40', AGA vi47', IB 20. `עמי` "with me": MG 26. `אל ואדם`, `אל ומלך`: SYG 30, 27. `המראה`: MD 108, AN 135.
