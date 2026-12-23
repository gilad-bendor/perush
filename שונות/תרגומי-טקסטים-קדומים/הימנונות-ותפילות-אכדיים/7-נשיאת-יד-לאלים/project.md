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
| SE1a 6 | *bābil mīli u hengalli murīš nārāti* | מביא הגאות והשפעה, הַמֵּגִיל את הנהרות; | – | [cognate] | the word: *nāru* ~ נהר |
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
| SB1 5 | *aššu bulluṭu u šullumu bašû ittīk[i]* | כי להחיות ולהשלים – עמך, | תהלים לו:י | [equivalent] | "with you" is life: the same clause as a reason for turning to the god |
| SB1 5 | *aššu bulluṭu u šullumu bašû ittīk[i]* | כי להחיות ולהשלים – עמך, | תהלים קל:ד | [equivalent] | "with you", the same clause |
| SB1 5 | *aššu bulluṭu u šullumu bašû ittīk[i]* | כי להחיות ולהשלים – עמך, | – | [cognate] | the word: *šullumu* ~ שלם |
| SB1 6 | *aššu eṭēra gamāla u šūzuba tīdî* | כי לחלץ, לחמול ולהציל – את יודעת; | – | [cognate] | the word: *edû* ~ ידע |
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
| SB2 13 | *[šaqâ]ti manzāza ina šamê šubatki [ṣ]īrat* | [גבוהה את] במעמד, בשמים מושבך נשגב. | תהלים קיג:ה | [cognate] | *šubtu*, root ישב: the high seat in heaven |
| SB2 16 | *[ana nī]š qātīya qūlīm-ma šemî yât[i]* | [לנשיאת] ידיי האזיני, ושמעי אותי! | תהלים כח:ב | [equivalent] | hearing, supplication and lifted hands together |
| SB2 16 | *[ana nī]š qātīya qūlīm-ma šemî yât[i]* | [לנשיאת] ידיי האזיני, ושמעי אותי! | – | [cognate] | the word: *nīšu* ~ נשא |
| SB2 20 | *[ ... us]hī? murṣī ša bašû ina zumrī[ya?]* | […] נִסְחִי? את החוליים אשר בגופי; | – | [cognate] | the word: *nasāhu* ~ נסח |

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
