# Project 3-תפילות-הסובל

See `../corpus.md` (scope, base, what was left out) and `../renderings.md`. Base: SEAL, `../../sources/SEAL/` (© HUJI, git-ignored).
Each part below was written by its translator, each review by an independent reviewer.

## Part B1 (2026-12-22): MG, IB, AN
**Progress.** All 316 entries of three texts (translator B, part 1): **MG** 68, **IB** 92, **AN** 156. Three passes of my own: (a) fidelity: every form parsed by hand (the פירוק bullets were re-read form by form against the transliteration); SEAL's English of IB and AN was read after my own reading of the whole transliteration; for MG it stood at the end of the `data` print-out and was seen before the Hebrew was written down; (b) consistency: MG 3 = AN 84, MG 11 ~ AN 70, AN 59–60 = 61–62, AN 67 = 81, and `lexmap` over the whole corpus, its splits and collisions settled; (c) Hebrew and brackets. `verify SF`: four gate bugs (below), nothing else; quote checker 0; `notes SF`: my own prose reworded, what is left is names (Babylon, Lamentations). MD and MM are not drafted; the intro waits for part 2.

### Parallels index (B1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| MG 1 | *ruʾīš ana ilišu ibakki* | עלם, כעמית, אל אֵלוֹ בוכה; משווע הוא, *מתפלל* אליו בלי הרף. | תהלים לה:יד; שמות לג:יא | [equivalent] | weeping before the god as before a friend |
| MG 2 | *maruṣ* | לוהט לבו; חולה עמלו; | קהלת ה:יב; תהלים לט:ד | [equivalent] | "sick" of a grievous thing: רעה חולה |
| MG 6 | *kīma būrim … inaggag* | כְּעַיִר ⟨של⟩ חמורים שהופרד (מאמו) נוהק הוא; | איוב ו:ה; תהלים מב:ב | [equivalent] | the sufferer's cry as a hungry or orphaned animal's |
| MG 12 | *amtalkam ina kabattīya* | "אדוני, נמלכתי בִּכְבֵדִי; | נחמיה ה:ז | [cognate] | *malāku* ~ וימלך: counsel with an inner organ |
| MG 13 | *šēṭ īpušu lā īdi* | … […] … בלב; את החטא אשר עשיתי אינני יודע. | איוב יג:כג; תהלים יט:יג | [equivalent] | the unknown sin; no claim of innocence |
| MG 15 | *karṣī … lā akil* | 'אח אינו *מביט* באחיו; את קרצי הרֵעַ רֵעוֹ אינו *אוכל*.' | דניאל ג:ח | [cognate] | *karṣī akālu* ~ ואכלו קרציהון: the whole idiom |
| MG 26 | *lā amši* | … […] … כל החסד אשר עשית עמי, כל אשר … […] … – לא שכחתי. | תהלים קג:ב | [equivalent] | favours not forgotten |
| MG 27 | *dumqi … lumna … tušanmer* | *לפני* חסד הראית רוע; אדוני, מתי האַרְתָּ …? | איוב ל:כו | [equivalent] | good / evil, light / dark, in the same order |
| MG 29 | *tumarriram … dadaršu* | פה *מלא* המררת לי מאוד; … […] … היה ללענתו. | איכה ג:טו | [cognate] | *marāru* ~ מרר; *daddaru* = לענה [equivalent] (Ludlul II 88) |
| MG 30 | *tadluḫ māmī* | […] … … דלחת את המים; *ההתרה שלי* … […] … מאז קטן אני. | יחזקאל לב:ב | [cognate] | *dalāḫu* + *mû* ~ ותדלח מים |
| MG 32 | *tušummida šēpīya* | […] … … אל קרקעו הסמכת את רגליי. | תהלים מ:ג | [equivalent] | the god sets the feet on firm ground |
| MG 43 | *ušēliyaššu* | […] העלהו *מן* קרקעו. | תהלים קיג:ז | [equivalent] | raised from the ground |
| MG 45 | *lipissu iktum* | […] … לחם, ואת נגעו כיסה. | ויקרא יג:ב | [equivalent] | *liptu* from *lapātu* "touch", as נגע from נגע |
| MG 48 | *libbuk lā ilimmin* | "*תחלואך נעול*; לבך אל ירע! | שמואל א א:ח | [equivalent] | a "bad" heart is a sad one |
| MG 49 | *gamrā šanātu … tamlaʾūni* | גמורות השנים, הימים אשר מלאת עמל. | ישעיהו מ:ב; איוב ז:ג | [cognate] | *malû* ~ מלאה צבאה: comfort begins with a term fulfilled |
| MG 53 | *biltašu kabitta tašši* | גמרת, ואת משאו הכבד נשאת. | תהלים לח:ה | [equivalent] | the heavy burden; *našû* ~ נשא [cognate] |
| MG 55 | *šakin-ku rēmum* | ישר לך הנתיב, ומוּשָׂמִים לך רחמים. | ישעיהו מז:ו | [cognate] | *rēma šakānu* ~ שמת להם רחמים, both words, there said to Babylon |
| MG 55 | *išrat-ku ṭūdum* | ישר לך הנתיב, ומוּשָׂמִים לך רחמים. | משלי ג:ו | [cognate] | *ešēru* ~ יישר |
| MG 56 | *aḫrītiš ūmī lā tamaššû ilka* | באחרית הימים אל תשכח את אֵלְךָ, | דברים ח:יא; בראשית מט:א | [equivalent] | do not forget your god in good days; *aḫrītiš ūmī* ~ אחרית הימים [cognate] |
| MG 57 | *bānīka* | את בּוֹנְךָ, כאשר חסד יהיה לך, אתה! | דברים לב:יח | [equivalent] | the god who made him, forgotten in prosperity |
| MG 58 | *anāku ilka* | אני אֵלְךָ, בּוֹנְךָ, מבטחך; | ישעיהו מא:י; תהלים עא:ה | [equivalent] | "I am your god" said to one sufferer by a nameless personal god |
| MG 59 | *êrūkum maṣṣārūya* | ערים לך שומריי, וחזקים לך; | תהלים קכא:ד; תהלים צא:יא | [equivalent] | guards who do not sleep |
| MG 63 | *emṣa šūkil šiqi ṣamia māmī* | את הרעב הַאֲכֵל, הַשְׁקֵה את הצמא מים! | משלי כה:כא | [cognate] | four shared roots: *akālu* Š, *šaqû*, *ṣamû*, *mû* |
| MG 63 | *emṣa šūkil* | את הרעב הַאֲכֵל, הַשְׁקֵה את הצמא מים! | ישעיהו נח:ז; איוב כב:ז | [equivalent] | the duty laid on the healed man; not a rite |
| MG 67 | *erub ṣī lū šalmāt* | … אל קרבו היכנס, צא, ותהיה שלם!" | תהלים קכא:ח | [equivalent] | going in and out in safety; *šalāmu* ~ שלם [cognate] |
| MG 68 | *unnēn ardika līrid* | יַשֵּׁר את שבילו, פתח את נתיבו; שוועת עבדך תרד אל לבך! | שמות ב:כג | [divergence] | the cry goes down into the heart, not up |
| IB 2 | *ina qablītim* | [אעמוד נא] לפניה באשמורת *התיכונה*; | שופטים ז:יט; תהלים קיט:סב | [equivalent] | the middle watch; prayer at midnight |
| IB 6 | *tayyārat* | "שָׁבָה (מכעסך) את, בת סִין; תשמעי את מאמרי!" | יונה ג:ט | [equivalent] | mercy as a deity's return |
| IB 7 | *talḫīšī* | לחשי את מפתנה *יקיף*; | ישעיהו כו:טז; שמואל א א:יג | [cognate] | *talḫīšu* ~ לחש, a whispered prayer |
| IB 13 | *il abīya* | יעמוד נא לפנייך אֵל אבי; | בראשית מט:כה | [cognate] | *ilu* + *abu* ~ אל אביך; here a family god who pleads before a greater one |
| IB 14 | *alaktī limdī* | ישנה לך: "אֵלָתִי, את הליכתי לִמדי!" | תהלים קלט:ג | [equivalent] | the deity asked to study the man's ways |
| IB 16 | *lizziz-ma … liqbi* | יעמוד נא, לפטור את עונשי יאמר. | איוב לג:כג; איוב טז:כא | [equivalent] | the mediator: Job wishes for one, here there are three |
| IB 24 | *taḫtaṣṣī ṣillī* | קטמת את צילי, סילקת את רוח־המגן שלי; | במדבר יד:ט | [cognate] | *ṣillu* ~ סר צלם: protection as shade |
| IB 27 | *uḫḫurum ibuʾanni* | ההולך לפנים הייתי – המאחר צעד על פניי; | איוב ל:א | [equivalent] | overtaken by the lesser |
| IB 28 | *birkāya* | המהירות, ברכיי, מיעטו לי את הריצה. | תהלים קט:כד | [equivalent] | failing knees |
| IB 31 | *upūki* | על גבי הלכו ענניך; | איכה ג:מד | [equivalent] | the deity's cloud |
| IB 32 | *kaliāku* | כלוא אני בזרם הגשם, ולא ניגשתי אל סתר. | תהלים פח:ט | [cognate] | *kalû* ~ כלא ולא אצא: the same form in the same plight |
| IB 33 | *…baʾaḫ kīma immertim* | *נטבחתי* ככבשה בסבך הקנים. | תהלים מד:כג; ירמיהו יא:יט | [cognate] | *ṭabāḫu* ~ טבחה (the verb is half restored) |
| IB 38 | *qinnī* | […] את קִנִּי פיזרת *בזעמך*. | איוב כט:יח | [cognate] | *qinnu* ~ קן, the family |
| IB 49 | *bēriš atnallak* | אוכל אני [תמיד] שמן; ביום ברעב אני מתהלך. | חגי א:ו; תהלים לח:ז | [equivalent] | eating and not sated |
| IB 51 | *rēqet … alakti ilī* | [רחוקה] מאוד מן האנשים הליכת האלים; | ישעיהו נה:ט | [equivalent] | the gods' way is far from people (also AGA i10, Ludlul II 38) |
| IB 54 | *lumun libbim* | רוע־לב, יגון, חולי | נחמיה ב:ב | [equivalent] | רע לב "sadness", beside "sick" |
| IB 56 | *eliš … šaplānum* | למעלה – האיר אור את החלום, פניי [*מאירים*]; | משלי יד:יג | [equivalent] | a bright face over a dark liver (56–57) |
| IB 58 | *gimil lumnim irībam* | ואשר עשיתי לו חסד – תמיד גמול רוע גמל לי. | תהלים לה:יב; תהלים ז:ה | [equivalent] | evil for good |
| IB 60 | *ul maši šumki* | אל המנוחה לא נחפזתי; שמך לא נשכח. | תהלים מד:כא | [equivalent] | "we have not forgotten the name", as a sufferer's argument |
| IB 63 | *agû ša tiāmtim* | גלי הים מכסים אותי בלי הרף; | תהלים מב:ח | [equivalent] | the deity's waves |
| IB 66 | *āmiram lā īšu* | כבחורבה *צחה* – רואה אין לי. | תהלים קמב:ה; תהלים קב:ז | [equivalent] | nobody looks after me; *ḫarbu* ~ חרבות [cognate] |
| IB 67 | *mūdê udappir* | הסתכל בי מכירי – והסתלק, | תהלים לא:יב; איוב יט:יד | [equivalent] | the acquaintance who sees and turns away (= Ludlul I 91) |
| IB 70 | *ali-ma Ištar* | אַיֵּה, אשתר, אשר הבטחת לי: | תהלים פט:נ; תהלים מב:ד | [equivalent] | "where?": the promise thrown back at the deity |
| IB 71 | *uballaṭka-ma tadallalanni* | "אחייך, ותפאר אותי בארץ"? | תהלים נ:טו | [equivalent] | the deity's own words: I rescue you, you praise me |
| IB 73 | *kīma erītim ša … qurrubū ūmūša* | כהרה אשר מהר קרבו ימיה. | ישעיהו כו:יז | [cognate] | *erītu* ~ הרה, *qerēbu* ~ תקריב: the same simile |
| IB 75 | *šunātūya nappāṣam* | חלומותיי *מפץ* גזרו לי. | ירמיהו נא:כ; איוב ז:יד | [cognate] | *nappāṣu* ~ מפץ; frightening dreams [equivalent] |
| IB 77 | *ul arik balāṭum* | מעט, אשתר, לא ארוכים החיים. | איוב י:כ | [equivalent] | life is short: an argument for haste |
| IB 78 | *ātanḫam … adi mati* | נאנחתי, אשתר – עד מתי? את אשר נחטף ממני פטרי! | תהלים ו:ד; תהלים ו:ז | [cognate] | *anāḫu* ~ אנחתי and *adi mati* ~ עד מתי, both in one sick man's prayer |
| IB 79 | *tarṣā kappāya* | פרושות כפיי; רועדות אמותיי. | תהלים פח:י | [cognate] | *kappu* ~ כפי; also "wing", which opens the next line |
| IB 80 | *kīma iṣṣūrim napištī tebiat* | ברוח, כציפור, נפשי קמה (לעוף). | תהלים קכד:ז | [divergence] | the same simile; there the bird escapes, here it leaves the body; *napištu* ~ נפש |
| IB 82 | *iktari kišādī* | *יֵצַר*, אשתר! צווארי הארוך, אשתר, קצר. | במדבר כא:ד | [cognate] | *karû* ~ ותקצר נפש |
| IB 84 | *ul ālik itti ḫāwirī* | לא הלכתי עם החתנים אל בית החיתון; | דברים כ:ז; שופטים יא:לז | [equivalent] | the terror of dying unmarried |
| IB 89 | *kumma Ištar bulluṭum* | [שלך] הוא, אשתר, להחיות; אשתר … … …. | שמואל א ב:ו | [equivalent] | giving life is hers; the Louvre hymn's refrain |
| IB 92 | *ina ālim ludlul* | […] תפארות בעיר אפאר נא. | תהלים ט:טו; תהלים כב:כג | [equivalent] | the vow of public praise |
| AN 41 | *lā nanzāz iluš* | אֵלוֹ אינו עומד לצד … […] | תהלים כב:יב | [equivalent] | the god is not beside him |
| AN 44 | *yābiš* | מזעיפים אליו פנים כאויב … […] | איוב יג:כד | [cognate] | *ayyābu* ~ אויב |
| AN 46 | *kī šuʾi* | כל היום נפשו כְּשֶׂה … […] | ישעיהו נג:ז | [equivalent] | like a sheep (broken) |
| AN 47 | *ummu … rēmāša īzib* | האם אשר ילדה אותו עזבה את רחמיה; | ישעיהו מט:טו; תהלים כז:י | [cognate] | *rēmu* "womb, mercy" ~ מרחם; *ummu*, *ezēbu* ~ אמי עזבוני |
| AN 49 | *aḫḫū u ibrū* | אחים ורעים כועסים [עליו] תמיד; | איוב יט:יג; תהלים לה:יד | [cognate] | *aḫu* ~ אח; the alienated brothers |
| AN 51 | *īnaḫ-ma wardu* | נח העבד, והוא את סל־המשא *לוקח*; | איוב יט:טז | [equivalent] | the household turned over: the servant does not serve |
| AN 55 | *nāṣirat napištim* | אשתר, את היא הנוצרת [את הנפש]! | משלי כד:יב | [cognate] | *naṣāru* + *napištu* ~ נצר נפשך (also AN 137) |
| AN 57 | *lū-man lā kâti* | לולא את – מה […]? | תהלים קכד:א | [equivalent] | "were it not for you" |
| AN 60 | *išemme … ileqqe* | ישמע את תחנונו [ויקח]? | תהלים ו:י | [cognate] | *leqû* ~ יקח, of a prayer, after "hear" (*leqû* is restored) |
| AN 65 | *irmum* | נכנע, ונהם אל פני אשמתו; | תהלים לח:ט | [equivalent] | groaning over sin |
| AN 67 | *ištum qadmi* | מונה הוא כל אשר מקדם [נאנח עליהם]; | תהלים עז:ו | [cognate] | *qadmu* ~ קדם: reckoning from of old |
| AN 68 | *ša ḫassū u imšû* | אשר זוכר הוא ואשר שכח … […] | תהלים יט:יג | [equivalent] | sins remembered and forgotten |
| AN 69 | *iḫtīṭam alkātašu* | סקר את הליכותיו, ובוכה הוא [אלייך]; | איכה ג:מ | [equivalent] | searching one's ways |
| AN 71 | *ugallil-mi* | "פשעתי פשע […]! | תהלים נא:ו | [equivalent] | first-person confession, quoted by the intercessor |
| AN 93 | *ul ēzibam kittam* | לא שגשגתי; לא עזבתי את האמת; | משלי ג:ג; איוב לא:ה | [equivalent] | the list of "I did not"; *ezēbu* ~ עזב [cognate] |
| AN 97 | *dīnī ul arši* | את דיני לא קניתי; *אסמי* … […] | איוב כז:ב | [equivalent] | no verdict given |
| AN 103 | *īteši milik* | נדלחה דעתי, נבוכה עצת […]; | ישעיהו יט:ג | [equivalent] | counsel confounded |
| AN 106 | *zīmīya uttakkirū* | את זיוי עשו נוכרי, … […] | דניאל ה:ו | [cognate] | *zīmu* ~ זיוהי, a loan into Aramaic: the changed face |
| AN 109 | *wardu šū bēliššu* | 'עבד זה אל אדונו הביא את חטאו; | תהלים קכג:ב | [equivalent] | servant before lord |
| AN 110 | *likrûnim napšātuš* | מבלעדייך תקצר נפשו.' | במדבר כא:ד | [cognate] | *karû* + *napištu* ~ ותקצר נפש |
| AN 111 | *lippašra Ištar aggatum linūḫa* | תתפייס אשתר הקוצפת, תנוח; | יונה ג:ט | [equivalent] | anger turned back |
| AN 112 | *imnī līḫuzam* | את ימיני תאחז, *ותיצמד* [לצדי]! | תהלים עג:כג | [cognate] | *imnu* + *aḫāzu* ~ אחזת ביד ימיני: the presentation scene of the seals |
| AN 118 | *ullīšu bulliṭīšu* | הרימיהו, הַחֲיִיהוּ, וְיֵירָגַע! | הושע ו:ב | [equivalent] | revive and raise, of healing |
| AN 119 | *mannum … milkatuš* | מי לך את עצתו [יראה]? | ישעיהו מ:יד | [equivalent] | who advises the deity? here a request that Ea do so |
| AN 125 | *likkuš qudmukki teslītuš* | ילך לפנייך, תחנונו … […] | תהלים פח:יד | [cognate] | *qudmu* ~ תפלתי תקדמך |
| AN 138 | *damiqtam šittam* | שינה נאה לאנשים הרבים. | תהלים קכז:ב | [equivalent] | sleep as a deity's gift |
| AN 153 | *išī waradki mītam* | […] … שאי את עבדך המת. | ישעיהו כו:יט | [equivalent] | the sick man is "dead", healing is raising; *mītu* ~ מת [cognate] |

### Key findings
- **MG: the god answers with a deadline, a title and a task.** The years are over (49); "I am your god, your maker, your trust" (58); feed the hungry, water the thirsty (63). He does not explain and does not ask for a rite. Each act of the god undoes a line of the opening: prostrate / raised (4, 43), dark liver / lit heart (3, 46), and "I have not forgotten" (26) comes back as "do not forget" (56).
- **MG 63 and Prov 25:21 share four roots** in one sentence; MG 55 and Isa 47:6 share the idiom *rēma šakānu* / `שים רחמים`.
- **Illness is a touch, and so is healing** (MG 44–45): *lapātu* / *liptu*, as `נגע` / `נֶגַע`.
- **IB: the personal god is a lawyer.** "The god of my father" stands before Ištar with the vizier and asks for release (13–16): the mediator Job wishes for has a name and a place at court.
- **IB: the images come from outside the house** – rush, cloudburst, cloud, thicket, sea, strange quay; the last is death (76). The bird of 80 grows out of the hands of 79 (*kappu* "hand, wing").
- **IB's climax is the unmarried death** (83–85): the mourners already sing, and the song says he never went with the bridegrooms.
- **IB 70–71: he quotes Ištar's promise to her** and pays his part in the last word, *ludlul* – the first word of Ludlul.
- **AN: two voices.** An intercessor speaks of "your servant" (39–70, 77–90, 117–) and quotes the sufferer (71–76, 91–116). Confession (71, 75) and protest (93–97) stand side by side, unresolved.
- **AN 47: the mother abandons her *rēmu*** – womb and mercy in one word, the wordplay of Isa 49:15.
- **AN 112: the hand taken on the right** (Ps 73:23, both words) is the presentation scene of the cylinder seals.

### Open decisions
- **MG:** 7 *rēšīšu* (`*ראשו*`); 15 (fact or reproach); 28 *wa-ta-ti-ma*; 31 *aš-ru*; 43 "from" or "to" the ground; 44 *asîm* myrtle or physician; 48 *šibbu* "illness" or "belt"; 54 *ikku* "door" or "mood"; 64; 65 *li-ṣú-ub*.
- **IB:** 5 *lu-ši-i-il*; 7 *lu-yi-sé-er*; 9 Ninšubur is feminine here by the form *rapšat*, against SEAL's "he" and AGB i11–12; 17; 21–23 (a condition, after SEAL); 34; 66 *ebbu*; 69; 81–82 *siāqu* "narrow"; 84 *ḫāwirī* taken as plural "bridegrooms" (his peers), not "my husband"; 87.
- **AN:** 24; 43 *ab-bu*; 45 (who divides the oil); 48 *qa-a-mi-ša*; 50 *naʾīlu*; 53–54 (where the diviner's words end); 56; 76 (whose words: SEAL gives them to Ištar); 77 *rēma* "womb" or "mercy"; 79–80; 86; 94 *mu-ti-ta-am*; 102, 113–116.
- MG 14 has *anzillu* and *ikkibu* together: `תועבה` and `איסור` in that line only; AN 45 *ikkibu* `תועבה`.

### Proposals
**Fixed strings:** `קדרה כְּבֵדוֹ באנחות;` (MG 3, AN 84); `את האנחות אשר נאנח` (MG 11, AN 70); `מי מבלעדייך את דרכו [יפתח],` / `ישמע את תחנונו [ויקח]?` (AN 59–62); `[מונה הוא] כל אשר מקדם נאנח עליהם;` (AN 67, 81); `חסמתי, אשתר, את יקוד פנייך` (IB 21, 23); `תתפייס … תנוח` (AN 111; for MD: *pašāru* N `התפייס`, *nâḫu* `נח`, *pašāḫu* `נרגע`); the personal god with suffixes always vocalized (`אֵלוֹ`, `אֵלְךָ`, `אֵלַיי`), and `אֵל אבי`.
**New or revised:** *dullu* `עמל`; *marāṣu* of a thing `חולה`; *rūʾu* `עמית`; *utnēnu* `משווע`, *unnīnu* `שוועה`; *karābu* Gtn `מתפלל בלי הרף`; *šēṭu* `חטא`; *tayyāru* `שב (מכעסו)` (decides §2's open row, with Ludlul I 8); *rēma rašû* `קנה רחמים` (as the Poor Man 130), *rēma šakānu* `שׂם רחמים`; *leqû* of prayer `לקח`; *nuggatu* `קצף` (root of *agāgu*), *aggiš* `בקצף`, *šibbatu* `יקוד`; *duppuru* `סילק` / `הסתלק`; *ekēmu* `חטף`, *nēkemtu* `אשר נחטף`; *parāku* `חסם`; *siāqu* `צר`; *haṣāṣu* `קטם`; *bâʾu* `צעד`; *kalû* `כלא`; *talḫīšu* `לחש`; *uklu*, *eklu* `חושך`, `חשוך`, *eṭû* D `האפיל`, *adāru* (of the mood) `קדר`, *adirtu* `קדרות`, *adāru* II (of praise, a god) `חרד`; *tānēḫu*, *inḫu* `אנחה`; *padānu* `שביל`, *ṭūdu* `נתיב`, *urḫu* `דרך`; *abullu* `שער־העיר`; *marqītu* `מחבוא`; *tapšuḫtu* `מרגוע`; *liptu* `נגע`; *daddaru* `לענה`; *musku* `פגע`; *lētu* (mountain) `צלע`; *mutūtu* `זַכְרוּת` (*zikrūtu* is `גבריות`, *dūtu* `און`); *ḫāwiru* pl. `חתנים` (a third sense beside ISA 45 `אישהּ`); *eṭlūtu* `עלומים`; *emūtu* `חיתון`; *lallaru* `מקונן`, *lallartu* `מקוננת`, *nubû*, *qubû*, *dimmatu* `קינה`; *kappu* `כף`; *šanūru* `זוהר`; *gimillu* `גמול`, *riābu* `גמל`; *ḫarbu* `חורבה`; *mūdû* `מכיר`; *šatammu* `ממונה`; *maššû* `סל־משא`; *ḫiāṭu* `סקר`; *ramāmu* `נהם`; *mānaḫtu* `יגיע`, *anḫūtu* `עייפות`; *ḫasāsu* "remember" `זכר` (AGA iv10 "think of" `הגה`: by sense); *(w)apû* Š of making known `גילה` (of display `הציג ביפעה`: by sense); *parāsu* by sense (`הופרד`, `נעצר`, `חילק`); *šaqû* f. `הגבוהה`; *ummānu* `חיל`; *tenēšētu* `בני האדם` (decides §2's open row).
**Gate bugs (right word kept):** IB 1 `האהובה` (*[ru]-ʾu-um-tam*, *raʾūmtu*): licence `raʾ?ūm|ra.ūmtu`; IB 39 `נהרה` (*na-me-er-tum*, *nawirtu*) hits the river gate: licence `nawirt|na-me-er`; AN 33 `שבור` (*ḫe-pí*) is read as `ש` + `בור`: take `שבור` out; AN 86 `קינה` (*du-ma-mi-iš*, from *damāmu*): licence `du-ma-m|dumām`.
**SEAL's slips (lemmas):** MG 17 *mūšu* against its own "who decrees"; MG 27 *mātu* against its "when"; MG 48 *eṭēlu* against its "locked"; MG 65 *waṣābu* against its "suck"; IB 14 *šanû* III is "repeat" and is translated so; IB 27 *nabû* against its "passed"; IB 17, 83 *nabû* II for *šapû* Gtn / *nubbû*; AN 19 *nādu* "waterskin" against its "laid"; AN 43 *abbu* "swamp" against its "fathers"; AN 84, 89 *nadāru* against its "apprehensive" (*adāru*); AN 153 *išû* against its "raised" (*našû*). Its English leaves IB 11 and IB 15 untranslated.

## Part B2 (2026-12-22): MD, MM and the intro
**Progress.** **MD** 205 entries and **MM** 55 (translator B, part 2), three passes of my own: (a) fidelity: every form parsed by hand and the פירוק bullets re-read against the transliteration; the English was read after my own reading of the whole transliteration (in MD it is Oshima's, of a fuller text with other line numbers; nothing was imported from it); (b) consistency: the MD couplets are identical but for the name, `lexmap` over the whole corpus settled; (c) Hebrew and brackets. `verify SF`: 576 of 576 entries, three gate bugs (below), nothing else; quote checker 0; `notes SF`: my own prose reworded, what is left is names. The intro (`translation--intro.rtl.md`) covers all five texts.

**MD, the two witnesses.** The entries follow the late copies (b). The Old Babylonian tablet (a) confirms: the "father" of 10 and 12, "lift the face" (13, 15), the flood in the belly (17, 19: only the end of the word, *-i-lu*, against Oshima's "good"), the verb "destroy" (66), "a living one" (68) and "dead dust" (69). It differs in 9 and 11 (*kiʾāša(m)* "to help", where b has *kâša*, readable as "you"), in 18 and 20 (*bāblāta*, second person), in 67 (another beginning) and in ii7'–18', a list of what is "with" Marduk.

### Parallels index (B2)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| MD 5 | *šibbu gapaš [abūbi]* | אשר מראך – הנחש שִׁבּוּ, שצף [המבול]; | ישעיהו נד:ח | [equivalent] | anger as a flood, and mercy at once after it (5 → 10) |
| MD 6 | *ali māḫirka* | דו־קרב של גִּירָּה, אַיֵּה מתחרך? | שמות טו:יא | [equivalent] | who is your equal? |
| MD 10 | *kī abi rēmūk* | […] כאב רחמיך. | תהלים קג:יג | [cognate] | *abu* + *rēmu* ~ כרחם אב: both words; the Old Babylonian tablet has it too |
| MD 13 | *pāna babāla* | יודע אתה, בפי [האשמה], לשאת פנים, | בראשית יט:כא; איוב מב:ט | [cognate] | *pānu* ~ פנים; "lift the face" = forgive, the same idiom |
| MD 14 | *ina šapšāqī* | לפטור עונש בַּמֵּצַר. | תהלים קיח:ה | [equivalent] | release in the straits (also 138) |
| MD 25 | *lēqû teslīti* | לוקח תחנון, מקבל שוועה, | תהלים ו:י | [cognate] | *leqû* ~ יקח, of a prayer |
| MD 26 | *nāṣir napšāti* | נוצר נפשות, אל מתון. | משלי כד:יב | [cognate] | *naṣāru* + *napištu* |
| MD 29 | *šēmû takribi* | שומע תפילה, מעניק חיים, | תהלים סה:ג | [equivalent] | "hearer of prayer", the same participle title |
| MD 30 | *napšuru bašû ittīšu* | אשר להתפייס מהר – יש עמו. | תהלים קל:ד | [equivalent] | forgiveness is something "with" the god: the same sentence |
| MD 38 | *mannum-ma ina ilī* | מי באלים [יסב לאחור את חזך]? | שמות טו:יא; איוב כג:יג | [equivalent] | who among the gods can turn him back |
| MD 54 | *ṭīṭiš-ma īteme* | לטיט נהיה; […] …. | איוב י:ט | [equivalent] | back to clay; *ṭīdu* ~ טיט [cognate] |
| MD 58 | *līzīqa šārka* | תנשב רוחך, וחיש התפייס לו; | תהלים קד:ל | [equivalent] | the god's breath revives |
| MD 60 | *rumme maksîšu* | הרפה את כבליו, ינפוש מיד! | תהלים קטז:טז; שמות לא:יז | [equivalent] | bonds loosed; *napāšu* ~ וינפש [cognate] |
| MD 63 | *uggukka ayy-iššagiš* | בקצפך אל ייהרג; חמול על נפשו! | תהלים לח:ב | [equivalent] | not in your anger |
| MD 66 | *ē tābut … binût qātīka* | אל תהרוס את העבד, בניין ידיך! | איוב י:ח; תהלים קלח:ח | [equivalent] | do not destroy what your hands made |
| MD 67 | *mīnû nēmelšu* | אשר לטיט נהיה – מה רווחו? | תהלים ל:י | [equivalent] | מה בצע: the same commercial question |
| MD 68 | *balṭum-ma wardu* | חי – והעבד את אדונו ירא; | ישעיהו לח:יט | [equivalent] | only the living revere |
| MD 69 | *epru mītum … mīnâ uṣṣab* | עפר מת – לאל מה יוסיף? | תהלים ל:י; תהלים קטו:יז; תהלים פח:יא | [cognate] | *epru* ~ עפר, *mītu* ~ מתים, in the same argument; the opening words are on the Old Babylonian tablet |
| MD 104 | *mannu … lā [iḫtaṭi]* | מי … […] … לא [חטא]? | מלכים א ח:מו; קהלת ז:כ | [equivalent] | who has not sinned? (104–106; the verb is restored) |
| MD 105 | *mannu … lā iršû ḫiṭītu* | מי אשר … […] … לא קנה חטא? | תהלים קמג:ב | [equivalent] | nobody is clear before the deity |
| MD 108 | *ša damqat … ilu mušakallim* | את אשר נאה ואת *המגונה* – אל הוא המראה. | מיכה ו:ח | [equivalent] | the god shows what is good |
| MD 109 | *ša īšû ilšu* | אשר יש לו אֵלוֹ – מגורשים חטאיו; | תהלים לב:ב | [equivalent] | the man whose sins are not counted |
| MD 110 | *ša ilšu lā īšû* | אשר אֵלוֹ אין לו – רבים עוונותיו. | ישעיהו נט:ב | [divergence] | there guilt drives the deity away; here his absence multiplies guilt |
| MD 112 | *atmûšu nussuq* | שיחתו נבחרת, ומאמרו מיושר. | שמות ד:יב | [equivalent] | the god gives right speech |
| MD 131 | *dimta … ušaznin* | *נאחז הוא (באש)*; דמעה, כערפל, הוא ממטיר; | איוב טז:כ | [equivalent] | the eye drips toward the god |
| MD 136 | *lubla pîšu* | אביא נא את פיו של אשר לא ידע: | שמות ד:טז | [equivalent] | the mediator as a mouth |
| MD 137 | *maʾdū annūʾa aḫtaṭi* | "רבים עוונותיי; חטאתי בכול. | תהלים כה:יא; שמואל ב יב:יג | [cognate] | *ḫaṭû* ~ חטאתי; "my guilt is great" |
| MD 141 | *nizirta naši* | קללה נשוא הוא, אשמה חבוש הוא … […]. | תהלים קט:יח | [equivalent] | the curse as a garment |
| MD 144 | *īdi lā īdi* | מתיר הוא לך: את אשר ידע, את אשר לא ידע. | תהלים לב:ה; תהלים יט:יג | [equivalent] | confession of known and unknown sins |
| MD 151 | *aḫuz qāssu* | אחוז את ידו, פטור את עוונו! | תהלים עג:כג | [cognate] | *aḫāzu* ~ אחזת ביד |
| MD 154 | *ina nāriṭi eṭraššu* | הקם (מעליו) את האשמה (אשר הטלת); מן (הקרקע) *הרוטטת* חלצהו! | תהלים סט:ג; תהלים סט:טו | [equivalent] | drawn out of the morass |
| MD 156 | *piqissu iliš bānîšu* | האר [לו …]; הפקידהו ביד אֵלוֹ, בונהו! | תהלים לא:ו | [cognate] | *paqādu* ~ אפקיד: here a great god entrusts him to a small one |
| MD 157 | *bulliṭ … littaʾid* | החיה את עבדך, ישבח את גבורתך; | תהלים קיט:קעה | [equivalent] | let him live, so that he may praise |
| MD 159 | *liqi pidêšu* | קבל את תשורתו, קח את פדיונו; | איוב לג:כד | [cognate] | *pidû* ~ פדעהו: ransom of a sick man, with a mediator |
| MD 160 | *ina qaqqar šulmi maḫraka littallak* | בקרקע השלום לפניך יתהלך. | תהלים קטז:ט | [cognate] | *alāku* Gtn ~ אתהלך לפני … בארצות החיים |
| MD 171 | *damqāti īnāka* | עיניך הנאות תהיינה עליו; | תהלים לג:יח | [equivalent] | the kind eye |
| MD 175 | *ulli rēšīšu* | הָרֵם את ראשו, קרא … […] | תהלים ג:ד | [equivalent] | raising the head |
| MD 181 | *āmiršu ina sūqi* | רואהו ברחוב [ישבח] את אלוהותך: | תהלים מ:ד | [equivalent] | those who see him will revere |
| MD 184 | *Marduk-ma mīta bulluṭa ileʾʾi* | "מרדוך הוא – את המת להחיות יכול!" יזכירו. | דברים לב:לט; שמואל א ב:ו | [equivalent] | "he and no other revives the dead", said of a healed man; *mītu* ~ מת [cognate] |
| MD 187 | *ukallimūšu nūra* | יפאר את אשר במיתתו […] הראהו אור; | איוב לג:ל | [equivalent] | shown the light out of death |
| MD 203 | *azāru* | […] הצג ביפעה עזרה; | תהלים מו:ב | [cognate] | *azāru* ~ עזרה, a rare word in Akkadian |
| MM 5 | *tarbaṣa suppuḫam supūram mašiʾam* | את המרבץ המפוזר, את הדיר השכוח! | ירמיהו נ:ו | [cognate] | *tarbaṣu* ~ רבצם: the scattered flock, the forgotten fold |
| MM 12 | *kīma summi ittaṣi apānum* | כיונה יצאה דרך החלון, | תהלים נה:ז; ישעיהו ס:ח | [equivalent] | flight like a dove, from a wicked man (14; Ps 55:4) |
| MM 13 | *amursānim … nigiṣṣānum* | כיונת־בר יצאה דרך הסדק; | ירמיהו מח:כח; שיר השירים ב:יד | [equivalent] | the rock dove in the cleft |
| MM 15 | *īzib bītam* | עזבה את הבית, יצאה לאי־שם. | ירמיהו יב:ז | [cognate] | *ezēbu* + *bītu* ~ עזבתי את ביתי: a deity leaves his house |
| MM 15 | *ittaṣi ayyišam* | עזבה את הבית, יצאה לאי־שם. | יחזקאל י:יח | [divergence] | there the deity leaves because of guilt, here she flees |
| MM 17 | *ina puzur kisîm … itteʾal* | בסתר הקיר *התומך* בלילה שכבה: | ירמיהו יד:ח | [equivalent] | the deity as a wayfarer looking for a night's shelter |
| MM 25 | *ūšib ibki* | נכנסה אל ביתה, ישבה, בכתה; | איכה א:א; איכה א:ב | [cognate] | *ašābu* ~ ישבה, *bakû* ~ בכו תבכה: there the city, here its goddess |
| MM 26 | *uštānīḫ* | יצאה אל החצר, נאנחה: | איכה א:ח | [cognate] | *anāḫu* ~ נאנחה |
| MM 35 | *issuḫū simāt bītim* | אֵשׁוּ־אִימְגוּר – נסחו את צביון הבית; | תהלים עד:ו | [equivalent] | the ornaments of the temple torn out |
| MM 36 | *uparriʾū pitnīki* | את אַדְגִּיגִי, את מיתרייך, גדעו; | תהלים קלז:ב; ישעיהו כד:ח | [equivalent] | the silenced instruments (36–37) |
| MM 38 | *ippuḫam išātam* | *לפתע* הפיח אש עליו. | תהלים עד:ז | [equivalent] | the temple set on fire; *išātu* ~ אש [cognate] |
| MM 41 | *simmu dāri* | פצע נצחי אשר שׂם *בלבי*. | ירמיהו טו:יח; ירמיהו ח:יח | [equivalent] | a wound that does not end |
| MM 42 | *itti bākîʾa abakkīkum* | עם בוכיי אני בוכה לך, | ירמיהו ח:כג | [cognate] | *bakû* ~ ואבכה: a deity who weeps with the weepers (the speaker is a guess) |
| MM 43 | *itti dāmimātim* | עם המקוננות אני מקוננת לך; | ירמיהו ט:טז | [equivalent] | the wailing women |
| MM 44 | *ul amšīka* | לא שכחתיך; לבך אל ירע! | ישעיהו מט:טו; איכה ה:כ | [equivalent] | "I have not forgotten you", of a deity to her house |
| MM 46 | *bikītam u gerrānam* | ואני – גמרתי לך בכי ותַאֲנִיָּה. | איכה ב:ה | [equivalent] | the pair of words for lament |

### Key findings
- **MD 69: the argument of Ps 30:10 is probably already Old Babylonian.** Of "Dead dust – what can it add to the god?" only the first two words, the cognates *epru* and *mītum*, stand on the tablet of the eighteenth or seventeenth century; the question itself is in the late copies. The reasoning is that of an owner: *nēmelu* "profit" (67), as `בֶּצַע`.
- **MD 109–110: the difference between people is not their sins but whether their god walks with them.** The one who has a god has his sins chased away. Marduk is then asked to be that god himself ("you, his god", 111).
- **MD: the speaker is a mediator.** "Let me bring the mouth of one who does not know" (136); the confession (137–140) is quoted.
- **MD: opposites answer each other:** the flood of anger (5) and the flood in the belly (17); the quaking ground (154) and "the ground of peace" (160); chains (155) and ransom (159).
- **MD 208 is a catch-line**, the opening of the Great Šamaš Hymn, the next tablet of the series; its Hebrew is copied from that translation.
- **MM: a goddess without a home.** She leaves like a dove, drinks marsh water and sleeps at the foot of her own temple wall. No sin and no anger are named: a contrast to Ezek 10 and to Lamentations.
- **MM: the scribes interchange *parakku* and *perekku*** in parallel lines (21–23): one word, "dais", not SEAL's "divine emblem".

### Open decisions
- **MD:** 2 *itapšaḫ* taken as an Ntn imperative; 9 *kâša* / *kiʾāša*; 21 *[bānî]*; 47–56 (broken; 54 *uppu*); 70–103 (broken); 125 *ṭe-ḫu*; 129 *iḫ-ti-dam-ma* read as *ḫiāṭu*, after AN 69; 131 *nanḫuz*; 135; 138 *lū ētiq* "I have passed through" or "transgressed"; 149; 166 *armannu*; 172; 177 *epšu pîšu*; 192 *šalbabu*.
- **MM:** all the speakers; 10; 37; 39 *ūlu* "or" or a cry; 40; 47–48; 49–52 (the "stand" and the mirror); 53 *amirakūtum*.
- *utukkatu* (MM 18–19), the temple's spirit, is `רוח`, which is also *šāru*'s word; the wisdom corpus transliterates the demon *utukku*.
- `{הלוח הקדום}` (MD aii) and `{לוח B}` (MM) are recension tags in the `>` line; the coordinator may prefer to keep them in the apparatus.

### Proposals
**Fixed strings:** `האדון הזועם, ינוח לבך;` / `הֵירָגַע בִּכְבֵדְךָ …`; every couplet of MD 1–32 as printed; `בקצפך אל ייהרג; חמול על נפשו!`; `את אזיקו; פטור את כבליו!`; `רואהו ברחוב ישבח את אלוהותך:`; `קנה לו רחמים`; MM 2–5 = 21–24; `שאלתי אותך: אראה נא את … ההוא,`.
**New or revised:** *šēzuzu* `זועם`; *gapāšu* `שצף`; *šašmu* `דו־קרב`; *māḫiru* `מתחרה`; *kiʾāšu* `סעד` (Ludlul I 10), *azāru* `עזרה`; *nasḫuru* `פנייה`; *pāna babālu* `נשא פנים`; *šapšāqu* `מצר`; *šērtu* `אשמה`, and when the god laid it on the man `האשמה (אשר הטלת)` ("your guilt" would accuse Marduk); *mīlu* `גאות`; *tašīmtu* `תושייה`; *muštālu* `מתון`, *šitūlu* `שיקול דעת`; *takribtu* `תפילה`; *minsu* `מדוע`, *yammin* `איזהו`; *irta nêʾu* `הסב לאחור את החזה`; *maksû* `כבלים`, *illurtu* `אזיקים`; *zamar* `חיש`, *surriš* `מיד`; *abātu* `הרס`; *binûtu* `בניין`; *nēmelu* `רווח`; *epru* `עפר`; *masku* `מגונה`; *kuššudu* `מגורש`; *atwû* `שיחה`; *anūnu* `פחד`, *ḫattu* `חתית`, *pirittu* `בהלה`, *apuḫḫu* `מורך`; *nizmatu* `משאלה`; *nangulu* `גוחל`; *ṣarāpu* Š `הצריח`; *tēnīnu* `יללה`; *etēqu* `חלף`; *kasû* `כפת`; *šiṭru* `כתב`; *tēmīqu* `עתירה`; *karāšu* `אסון`; *nāriṭu* `רוטטת` (from *narāṭu*); *pidû* `פדיון`; *kadrû* `תשורה`; *nuḫšu* `שפע` (as in the Louvre hymn; not `עתרת`), *ḫiṣbu* `יבול`; *ramāku* Š `הטביל`; *zaʾû* `שרף`; *šalbabu* `רוגש` (revises the draft `שלהבת־זעם`: no fire in the root); *aḫrâtaš* `לאחרית הימים`; *nakruṭu* `לחוס`. MM: *suppuḫu* `מפוזר`; *parakku*, *perekku* `דוכן`; *tarbaṣu* `מרבץ`, *supūru* `דיר`; *summu* `יונה`, *amursānu* `יונת־בר`; *širiktu* `מתנה`; *appāru* `בִּצָּה`; *kisallu* `חצר`; *makkūru* `רכוש`; *simtu* `צביון`; *nasāḫu* `נסח`; *parāʾu* `גדע`; *pitnu* `מיתרים`; *simmu* `פצע`; *gerrānu* `תאנייה`; *wuššuru* `שילח`; *taqqītu* `נסך`; *zittu* `חלק`.
**Gate bugs (right word kept):** MD 104 `חטא` (*i[ḫ-ta-ṭi]*, *ḫaṭû*): licence `ḫ-ta-ṭi`; MD 133 `מצריח` (*ušaṣrap*, Ludlul I 108) is read as `צריח` "tower"; MD 165 `שרף` (*za-ʾ-i*, resin) is read as the seraph: licence `za.*ʾ-i|zaʾû`.
**SEAL's slips (lemmas):** MD 29 / 31 one word with two lemmas (*ikribu*, *taqrību*); aii7' *ištu* for *ištī-ka*; 129 *ḫadû* "rejoice"; 142 *urru* "day" for *ūrûšu* "they led him"; 147 *kalû* for *kullu*; 171 *pānu* for *īnā* "eyes". MM 12 *pānu* for *apānu* "window"; 13 *nesû* for *aṣû*; 21–23 B *parakku*, 2–5 *pirikku* for the same word; 37 *inūma* for *enû*; 49 *kannu* for *kankannu*.

## Review R2 (MG, IB, AN, MD, MM, the intro), 2026-12-22
Independent reviewer; all 576 lines read against the transliteration, then SEAL's lemmas and English. **82 `>` lines changed** (MG 11, IB 11, AN 16, MD 36, MM 8), with their bullets and their rows in the parallels index:

| Kind | Lines | Which |
|---|---|---|
| brackets and lacuna marks | 34 | MG 14, 21, 26; IB 37, 46, 50, 74, 91; AN 35, 36, 38, 113; MD 11, 13, 21, 55, 107, 120–122, 155, 167–170, 177, 185, 187–190; MM 1, 3, 30 |
| meaning | 15 | MG 20, 28, 30; AN 83, 133, 139, 155; MD 47, 54, 56, 132; MM 15, 40, 41, 48 |
| doubt not shown (asterisk added or moved) | 12 | MG 25, 48; IB 21, 52; MD 34, 36, 78, 103, 141, aii7′, aii9′, aii11′ |
| tense, person, gender, number, case | 10 | MG 15, 18, 46; IB 15, 81; AN 53, 63, 68, 89; MD 52 |
| words added outside `( )` | 6 | IB 64, 88; AN 48, 146; MD 59; MM 35 |
| Hebrew | 5 | AN 106, 107; MD 33, 35, 149 |
| omission | 0 | |

**Notable fixes**
- MG 14 `אני […] איסור` → `אני, איסור`: there is no gap in *a-na-k[u i]k-ki-ba-am*.
- MG 15 `לא *יאכל*!` → `אינו *אוכל*.`: *lā ākil* is a participle like *dāgil*; the command was SEAL's "should".
- MG 18 `את לבו הנבחר` → `לבו הנבחר`: *nasqum* is nominative.
- MG 28 `*נצמדו*` → `…`: *wa-ta-ti-ma* fits no verb "attach"; it was SEAL's guess.
- MG 30 `*התרתי*` → `*ההתרה שלי*`: a noun (*pišrī*); the old word read as "I loosed".
- MG 46 `עמד` → `עומד`: *izzassum* is present.
- IB 15 `הוזיר, אֵל אבי` → `הווזירה, אֵל אבי`: the masculine made the vizier and the family god one figure, against line 9.
- IB 64 `הולכות אליי` → `הולכות`; IB 88 one *mannum*, not two; IB 81 `החלון` → `החלונות` (*apātim*).
- AN 53 `נטולה` → `נטול` (*tabil*); AN 68 `זכר` → `זוכר הוא` (stative *ḫassu*); AN 89 *uwassi* is preterite.
- AN 83 `*אומר*` → `*מקונן*`: *uqabba* is *qubbû* "lament"; *qabû* has no D stem (SEAL's lemma is wrong, its English right).
- MD 13 the brackets were on the wrong word: *šērti* is restored, *pānī* stands on the Old Babylonian tablet. MD 21 *[bānî]* is wholly restored.
- MD 47 `סתום, מזוהם` → `*סתימה, רפיון*`: *-um* and *-tum* are not statives; *luʾtu* is `רפיון` in the wisdom corpus and Gilgameš.
- MD 52 `אחוזות רגליו` → `אוחזים את רגליו`: *iḫḫazū* is active; the subject is lost.
- MD 54, 56 `*צינורו*` → `….`: *uppu* "tube" makes no sense and Oshima's *ḫuppu* "pit" needs another sign; both are in the note.
- MD 132 `*את אשר לא*` removed: *la a rim x* are unread signs.
- MM 1 the brackets were reversed (*š[a-a-ti bi-tam]*); MM 3 *Emaḫ* is restored on both tablets.
- MM 15 `יצאה אל אשר יצאה` → `יצאה לאי־שם`: *ayyišam* is one adverb.
- MM 40–41 `הלב`, `בלב` → `לבי`, `*בלבי*`: a singular without a suffix would be *libbam* in 40; SEAL's "hearts" (plural) is in the note.
- MM 48 `כבעת הנסך` → `*כמו נסך*`: *kīma* before a noun is "like".

**Notes, headings and intro.** The intro now says what each text names: MG an unknown sin and no surviving word of anger; IB anger and "my penalty", but no named sin; AN and MD both; MM none of them. Also corrected there: Job 33:23 was given as Job's own wish (it is Elihu's speech; now 16:21); the street scene of MD is a request, not an event; MM sits "in her house", not "in a ruin"; the strange quay is "probably" death. MD 69: only "dead dust" stands on the Old Babylonian tablet, not the question (note, footnote, key finding). MD 17: the tablet has only *-i-lu*. MM 5: witness B has "dais" for "fold". MM header: the "golden mirror" removed (no gold in the text).

**Witnesses of MD.** Every `b: … ‖ a: …` entry translates b, and every `{הלוח הקדום}` line is on a alone: the tags are right. In 9 the Hebrew takes a's *kiʾāša(m)* for b's *kâša*; the note says so.

**Open.** MG 13 *i-pu-šu* looks third person ("he did") inside a first-person speech; IB 17, 69; IB 21–23 (no word for "if" is written); AN 76 (whose words); AN 97 *sissiru* "granary", but "children" in 21; MD 78 *ašar appi* "place of the nose" or "lowering the nose"; MD 82 *kabtuš*; MD 125; MM 39 *ūlu*; all the speakers of MM.

**Checks.** Quote checker 0. `verify SF`: one report only, that `translation.rtl.md` is older than the annotated files; it needs the coordinator's `build SF`.
