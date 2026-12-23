# Part UN1: the Death of Ur-Namma, both versions (translator C, Round 9 run 2, 2026-12-18)

## Progress
- **All 396 entries drafted** in `annotated-UN.rtl.md`: the Nibru version 1–242 with 105A–105C and the single-manuscript
  lines A, B (247 entries), then the Susa version S.A1–S.A19, S.B1–S.B22, S.C1–S.C88, S.D1–S.D20 (149 entries), the Susa
  Hebrew copied from the Nibru lines wherever the Sumerian is the same, with every keep / change / lack said in its
  **הערות** ("= ניפור N", "≈ ניפור N: …", "שורה של שושן בלבד").
- File header (Hebrew), 19 `## ` section headings, `translation--intro-UN.rtl.md` written.
- **Three review passes**, each a separate read-through: (1) fidelity – brackets by the partial-restoration rule (37, 70,
  105C, 111, 165, 177, 203, 217, 223, 231, S.A11, S.C17, S.D5 fixed), the *-bi* "its" (22), tense and negation; (2)
  consistency – `lexmap UN` (the פירוק segments carry `("…")`), the Susa / Nibru near-identical lines (`rel UN S.A1 S.D20`),
  greps of every new Hebrew word in all corpora (`כֵּילַף` turned out to be the Assyrian prophecies' cognate of *kalappu*:
  *za-ḫa-da* moved to `מַעֲצָד`), line 72 revised from the Susa evidence; (3) Hebrew read aloud, notes and intros
  scanned for reserved words (`קבר`, `שאול`, `קינה` kept out of lines, intro and header; unvocalized `אור` for Urim
  vocalized in notes).
- `python3 -I -B ur3_tools.py verify UN` – **OK, 0 problems** (also `--strict`); the four "same source, different Hebrew"
  notices are the gift formula with `בהיכלו` / `בהיכלה` by the god's gender – intended.
- `python3 -I ../tools/check_bible_quotes.py` on `annotated-UN.rtl.md`, `translation--intro-UN.rtl.md`, this file –
  **0 problems**. Every verse was printed before quoting.

### Parallels index (UN1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 6 | `⸢urim₅⸣{ki}-ma ḫul-ĝal₂ im-ši-DU sipad zid ba-ra-ab-e₃` | אל אוּר – הרע בא אליה; את הרועה הנאמן – הוציא. | בראשית לה:יח | [equivalent] | המוות כ"יציאה": בבראשית – של הנפש; כאן *e₃* "הוציא" את המלך עצמו |
| 7 | `⸢sipad zid⸣ ur-{d}⸢namma⸣ ⸢ba⸣-ra-ab-e₃ sipad zid ba-ra-ab-e₃` | את הרועה הנאמן, אוּר־נַמָּה – הוציא; את הרועה הנאמן – הוציא. | דברי הימים ב לה:כה | [equivalent] | מלך שנפל בקרב, ונהי ציבורי שנעשה מסורת קבועה (יאשיהו) |
| 8 | `⸢an⸣-ne₂ inim kug-ga du₃-a mu-un-kur₂ šag₄ AN X sug₄-ga-am₃` | אַן – את הדבר הטהור, העשוי – שינה; הלב … … ריק הוא. | במדבר כג:יט | [divergence] | אַן "שינה" את דברו הטהור – מול האל שאינו מכזב |
| 9 | `⸢{d}en⸣-lil₂-le nam tar-ra du₃-a ⸢šu⸣ lul [mi]-ni-ib-bal` | אֶנְלִיל – את הגורל הנגזר, העשוי – ביד כוזבת העביר. | איוב ט:כב | [divergence] | אֶנְלִיל העביר את הגורל "ביד כוזבת": תלונה על צדקת האלים |
| 12 | `{d}nu-⸢dim₂-mud⸣ ⸢itima⸣(gloss: ma)-a-ka ba-an-kur₉ šag₄-ka-tab-ba ba-an-nu₂` | נוּדִימּוּד אל חדר־המשכב נכנס, בצום שכב. | שמואל ב יב:טז | [equivalent] | צום ושכיבה של אבל (אֶנְקִי; דוד) |
| 14 | `{d}utu an-⸢na?⸣ nu-um-ed₂-e ud-de₃ i-si-iš im-la₂` | אוּתוּ בשמים אינו יוצא; היום – יללה תלה. | עמוס ח:ט; עמוס ח:י | [equivalent] | השמש שאינה יוצאת ביום האבל |
| 16 | `⸢ama lugal⸣-la ⸢kug⸣ {d}nin-sumun₂-na a šag₄-ĝu₁₀ im-me` | אם המלך, הטהורה נִינְסוּמוּן – "הוי, לבי!" אומרת. | שמואל ב יט:א | [equivalent] | זעקת ההורה על הבן המת |
| 19 | `⸢sila⸣ daĝal ki-a-ne-di ĝal₂-la-ba ⸢er₂ gig⸣ i₃-še₈-še₈` | בכיכר, מקום־השעשוע אשר בה – דמעות מרות בוכה. | איכה ב:כא | [equivalent] | הכיכר כמקום הבכי |
| 20 | `nam-lu₂-ulu₃ X li-bi […] X X u₃ dug₃ nu-mu-un-ku-ku` | האנושות – … שמחתה? […] … … – שינה טובה אינם ישנים. | אסתר ו:א | [equivalent] | השינה הנודדת |
| 21 | `i-⸢lu sipad⸣ zid ba-dab₅-ba-na ud mi-ni-ib-zal-e` | בנהי על הרועה הנאמן אשר נאחז – את היום מעבירה. | ירמיהו לא:יד | [equivalent] | *i-lu* = `נְהִי`; האם הבוכה על בנה |
| 23 | `[še gu]-nu a-gar₃-re mu₂-a-⸢bi⸣ zi kalam-ma ba-su` | [השעורה] המנומרת, אשר באחו צמחה, חיי המולדת – טבעה. | יואל א:י | [equivalent] | היבול כחלק מן האבל |
| 28 | `edin-edin-e u₂ ⸢sag₉?⸣-[ga] nu-mu-⸢un-mu₂⸣ u₂-a-nir ba-an-mu₂` | בערבות – עשב נאה לא צמח; עשב־האנחה צמח. | איוב לא:מ | [equivalent] | צמח רע במקום הטוב; "עשב־האנחה" |
| 35 | `mas-su ⸢ki-en-gi-ra-ke₄?⸣ [(X) i₃]-nu₂ tur₅-ra-am₃` | מנהיג שׁוּמֶר – [(…)] שוכב, חולה הוא. | ישעיהו לח:א | [equivalent] | המלך החולה למוות |
| 41 | `⸢urim₂⸣[{ki}]-⸢ma⸣ im-te ur-{d}namma e₂-zu₂-ra-aḫ-⸢a⸣ X-kur₉` | לאוּר קרב; אוּר־נַמָּה – אל בית־הזוּרָח? – נכנס. | מלכים ב כג:ל | [divergence] | יאשיהו מובא מת מן הקרב אל עירו; אוּר־נַמָּה עוד חי (הערות) |
| 45 | `teš₂ kalam-ma-ka ba-šub(gloss: ub) ḫur-saĝ-gin₇ ba-gul` | בגאון המולדת – נפל; כרכס – נהרס. | שמואל ב א:יט | [equivalent] | המלך הנופל כ"צבי"/"גאון" העם, בקינה על מלך שנפל בקרב |
| 46 | `⸢tir⸣ [ḫa-šu]-⸢ur₂⸣-ra-gin₇ im-ma-sug₄ me-dim₂-bi ba-kur₂` | כיער [עצי־החַשּׁוּר] – התרוקן; מבנהו – שֻׁנָּה. | ישעיהו י:לד | [equivalent] | המלך כיער הנכרת |
| 51 | `ud ⸢dug₄⸣-ga-ni sa₂ mu-ni-⸢ib?⸣-dug₄ a-la-na ba-ra-⸢e₃⸣` | יומו האמור – השיגו; מעליצותו יצא. | תהלים פט:מו; תהלים קב:כה | [equivalent] | מות המלך בעודו צעיר |
| 52 | `⸢sizkur₂⸣ niĝ₂ dug₃-ga la-ba-an-tag-ge šu gig ba-ni-X-[gid₂]` | התפילה, הדבר הטוב – לא נוגעים (בה); יד מרה – … [הושיטו]. | בראשית ד:ה | [equivalent], [divergence] | המנחה שאינה מתקבלת – בלי סיבה (קין: בגלל מעשהו) |
| 54 | `an ⸢muš₃?-am₃⸣ X ⸢la-ba-e-gub⸣ ud-bi la-ba-ni-ib-si` | אַן – ב"רַב!" … לא עמד; את ימיו לא מילא. | שמות כג:כו; שמואל ב כד:טז | [divergence], [equivalent] | "רב!" שעוצר מכה; האל ש"ממלא" ימים – כאן לא מילא |
| 55 | `inim {d}⸢en⸣-lil₂-la₂ dug₄-ga-še₃ ur₅ ⸢zi-zi⸣ la-ba-ĝal₂` | בעבור הדבר אשר אֶנְלִיל אמר – קימה – אין. | איוב יד:יב | [equivalent] | שכיבה בלי קימה; = פזמון "מות גִּלְגָּמֶשׁ" |
| 58 | `a-⸢gin₇ ki-lul⸣-la ur-{d}namma dug gaz-gin₇ a-ba-ni-in-taka₄-aš` | איך – במקום הרצח – את אוּר־נַמָּה, ככד רצוץ, עזבו! | ירמיהו כב:כח; תהלים לא:יג; מלכים ב כג:כט | [equivalent], [divergence] | "ככד רצוץ" נעזב ↔ "כלי אין חפץ בו" (כניהו); מלך שנפל בקרב (יאשיהו) |
| 63 | `ur-{d}namma dumu ⸢{d}⸣nin-sumun₂-ka ḫi-li-na ba-da-de₆` | אוּר־נַמָּה, בן נִינְסוּמוּן – בחִנּוֹ – נישא. | ישעיהו לח:י | [equivalent] | המלך היורד בעודו באמצע ימיו |
| 64 | `erin₂ lugal-da ⸢i₃⸣-re₇-eš-a er₂ mu-da-ab-us₂-e` | הצבא, אשר עם המלך הלכו – דמעה עמו מלווים. | דברי הימים ב לה:כד | [equivalent] | אבל הצבא והעם על מלך שנפל |
| 65 | `dilmun{ki}-gin₇ ⸢kur⸣ ki nu-zu-na {ĝiš}ma₂-bi ba-da-ab-su` | כדִּלְמוּן – בארץ, מקום שאינם יודעים – ספינתם טבעה. | ירמיהו כב:כח | [equivalent] | "מקום שאינם יודעים" ↔ "הארץ אשר לא ידעו" – באותו פסוק של "כלי אין חפץ בו" (58): שתי התמונות יחד |
| 70 | `lugal X [anše]-ni ba-da-dur₂-ru anše ki mu-un-di-ni-ib-tum₂` | המלך – … [חמוריו] עמו ישבו; את החמורים ארצה עמו נשאו. | ישעיהו יד:יח | [absent] | קבורת בהמות עם המלך (ממצאי קברי אוּר); אין במקרא |
| 73 | `⸢kaskal⸣ [kur]-ra in-di₃ sug₄-ga-am₃` | הדרך אל [הארץ] – שביל ריק הוא. | איוב טז:כב | [equivalent] | הדרך אל המוות כדרך שאין חוזרים בה |
| 74 | `⸢lugal⸣-[da] {ĝiš}gigir ba-da-šu₂ ḫar-ra-an im-ma-da-suḫ₃ šu nu-um-ma-ni₁₀-ni₁₀` | עם המלך – המרכבה עֻטְּפָה, האורח שובשה; אין סובב (בה). | דברי הימים ב לה:כד | [divergence] | מרכבת המלך הפצוע (יאשיהו) – כאן היא "עֻטְּפָה" עמו |
| 76 | `⸢i₃-du₈ gal kur⸣-ra 7-bi niĝ₂-ba ba-ab-šum₂-mu` | לשוערים הגדולים של הארץ, לשבעתם – מַתַּת נותן. | ישעיהו לח:י | [divergence] | שערי השאול: במקרא אין שוערים שמקבלים מתנות |
| 77 | `lugal mu tuku ba-ug₅-ge-eš-a` | המלכים בעלי־השם אשר מתו, | ישעיהו יד:ט; איוב ג:יד | [equivalent] | המלכים המתים בעולם התחתון |
| 78 | `išib lu₂-⸢maḫ⸣ nin-diĝir ug₅-ga maš₂-e ba-dab₅-ba` | כוהני־האִישִׁיבּ, כוהני־הלוּמַח, כוהנות־הנִינְדִּינְגִּר המתים, אשר הגדי אחז בהם, | יונה א:ז | [divergence] | בחירה מנטית (בדיקת גדי / גורל) |
| 79 | `lugal ĝen-na-ni uĝ₃ mu-un-zu-uš kur-ra za-pa-aĝ₂ mu-un-ĝar` | המלך – את לכתו לעם הודיעו; בארץ – המיה שָׂם. | ישעיהו יד:ט | [equivalent] | העולם התחתון נרעש לקראת המלך הבא: בישעיהו בלעג, כאן בקבלת פנים |
| 83 | `u₂ kur-ra sis-am₃ a kur-ra mun₄-na-am₃` | עשב הארץ – מריר הוא; מי הארץ – מלוחים הם. | דברים כו:יד | [absent], [equivalent] | מזון המתים: המקרא אינו מתארו; התורה אוסרת לתת מן המעשר למת |
| 84 | `sipad zid ĝarza kur-ra-ke₄ šag₄-ga-ni mu-un-zu` | הרועה הנאמן – את פולחן הארץ – בלבו ידע. | דברים יח:ט; דברים יח:יא | [absent] | ידיעת "פולחן הארץ" – בתורה תועבה, כאן מעלת המלך |
| 87 | `gud du₇ maš₂ du₇ udu niga en-na ab-laḫ₄-a` | שור שלם, גדי שלם, כבש מפוטם – ככל אשר הובאו. | ויקרא כב:כא | [equivalent] | הקרבן השלם (`שלם`; `תמים` שמור) |
| 88 | `{ĝiš}mitum₂ {ĝiš}pan gal e₂-mar-uru₅ {ĝiš}gag-pan ĝiri₂ zu₂ galam` | מִתּוּם, קשת גדולה, אשפה, חצי־קשת, פגיון־שן העשוי בתחכום, | איוב לט:כג; יחזקאל לב:כז | [equivalent] | הגיבורים היורדים עם כלי נשקם; `אַשְׁפָּה` |
| 90 | `{d}nergal {d}en-lil₂ kur-ra-ra` | לנֵרְגַּל, אֶנְלִיל של הארץ – | מלכים ב יז:ל | [cognate] | נֵרְגַּל – אותו אל, בשמו, במקרא |
| 95 | `⸢{d}⸣gilgameš₃ lugal kur-ra-ke₄` | לגִּלְגָּמֶשׁ, מלך הארץ – | איוב יח:יד | [absent] | אין במקרא מלך בעולם התחתון מלבד המוות |
| 98 | `tug₂ dugud {tug₂}zulumḫi {tug₂}pala₃ nam-nin-a` | בגד כבד, בגד־זוּלוּמְחִי, הפַּלָּה – בגד הגבירות, | בראשית כד:נג | [equivalent] | בגדים כמתנה לאשה נכבדה |
| 103 | `ĝidru kug-⸢sig₁₇⸣ nam-en-na šu za-gin₃-še₃ X X` | שרביט זהב של אדנות, אל יד ספיר … … | שמות כד:י | [equivalent] | *za-gin₃* = לזורית = `סַפִּיר` המקראי |
| 104 | `{d}dumu-zid dam ki aĝ₂ {d}inana-ra` | לדּוּמוּזִי, בעלה האהוב של אִינַנָּה – | יחזקאל ח:יד | [cognate], [absent] | דּוּמוּזִי = "התמוז" של יחזקאל (השם); דּוּמוּזִי המקבל מתנות בארץ – אין במקרא; `תַּמּוּז` לא נכתב |
| 106 | `gi₁₆-sa šu du₇-a ḫar kug-sig₁₇ ma₂-gur₈ BI X sig₁₀?-ga` | אוצר שלם־המעשה, צמיד זהב, … ספינת־המָגוּר … *מוטל*?, | בראשית כד:מז | [equivalent] | הצמיד כמתנת כבוד |
| 107 | `{na₄}gug kug? ⸢niĝ₂⸣ gaba diĝir-re-e-ne` | אֹדֶם טהור, דבר (ל)חזה האלים – | שמות כח:יז | [equivalent] | האודם על החזה (החושן) |
| 120 | `{na₄}kišib za-gin₃ ba-da-ra i₃-la₂-a` | חותם ספיר, התלוי על מחט, | ירמיהו כב:כד | [equivalent] | החותם כחפץ אישי יקר |
| 123 | `{tug₂}saĝšu ĝeštug₂ maḫ lu₂ zu ĝiš-nu₁₁-gal` | מצנפת – האוזן הנשגבה של איש היודע – של בַּהַט, | יחזקאל ט:ב | [equivalent] | הסופר וכליו |
| 125 | `eš₂-gana₂ ⸢za⸣-gin₃ gi-1-nindan X X` | חבל־המידה של ספיר, קנה־המידה … …, | יחזקאל מ:ג | [equivalent] | חבל וקנה המידה |
| 136 | `ur-{d}namma barag gal kur-ra-ke₄ mu-ni-ib-tuš-u₃-ne` | את אוּר־נַמָּה – על הדוכן הגדול של הארץ – מושיבים, | ישעיהו יד:ט | [divergence] | כיסאות המלכים המתים: בישעיהו קמים ללעוג, כאן מושיבים בכבוד |
| 139 | `erin₂ {ĝiš}tukul X en-na ba-ug₅-ga` | הצבא – הנשק … ככל אשר מתו, | יחזקאל לב:כא | [equivalent] | חללי החרב כקבוצה בעולם התחתון |
| 141 | `lugal-la šu-ni-še₃ ⸢im⸣-ma-ab-šum₂-mu-ne` | לידי המלך – נותנים. | איוב ג:יז | [divergence] | בשאול של איוב אין דין; כאן המלך המת שופט |
| 143 | `šeš ki aĝ₂-ĝa₂-ni {d}⸢gilgameš₃⸣-[da]` | עם אחיו האהוב, גִּלְגָּמֶשׁ, | שמואל ב א:כו | [equivalent] | "אחי" – אהבה בין גיבורים |
| 144 | `e-ne di kur-ra i₃-⸢kud⸣-de₃ ka-aš kur-ra ⸢i₃-bar⸣-re` | הוא – את דין הארץ דן, את הכרעת הארץ מכריע. | בראשית יח:כה | [absent] | במקרא השיפוט לאל לבדו; כאן המת שותף לשיפוט |
| 145 | `ud 7 ud 10-am₃ ba-zal-la-ba` | שבעה ימים, עשרה ימים – כשעברו, | שמואל א לא:יג | [equivalent] | שבעת ימי האבל על מלך שנפל בקרב |
| 148 | `bad₃ urim₂{ki}-ma ⸢nu⸣-mu-un-til-la-ni` | אשר את חומת אוּר לא כִּלָּה, | דברים כ:ה | [equivalent] | הבית החדש שלא נחנך, והחשש למות במלחמה |
| 149 | `e₂-gal gibil na-mu-un-du₃-a-ni nu-mu-un-ḫul₂-ḫul₂-⸢la⸣-ni` | אשר את ההיכל החדש, אשר אכן בנה – בו לא שמח, | דברים כח:ל | [equivalent] | בית שנבנה ואין בונהו נהנה ממנו |
| 151 | `dam-a-ni ur₂-ra-na a-la nu-mu-un-gi₄-a-ni` | אשר לאשתו – בחיקו – עליצות לא השיב, | דברים כ:ז; דברים כח:ל | [equivalent] | האשה שבעלה מת במלחמה |
| 152 | `dumu-ni dub₃-ba-na li-bi₂-in-peš-a-ni` | אשר את בנו – על ברכיו – לא עִבָּה, | בראשית נ:כג | [equivalent] | הילד על ברכי האב |
| 156 | `ĝe₂₆-e niĝ₂ ⸢ne⸣-e ba-ak-a-ĝu₁₀` | "אני, אשר כזאת נעשה לי – | במדבר יא:יא | [equivalent] | התלונה לפני האל על מה שנעשה לעבדו |
| 160 | `⸢diĝir⸣ ki-ĝa₂ la-ba-e-gub šag₄-ĝu₁₀ la-ba-ni-ib-sed` | – אל במקומי לא עמד, את לבי לא צינן. | תהלים כב:ב; איוב יג:ג | [equivalent] | האל שאינו עומד לצד העובד הנאמן ("הצדיק הסובל") |
| 162 | `[(X)] ⸢ud⸣-da gub-ba sa₂-a-ĝa₂ a-na šu ba-ni-ti` | [(…)] – על העמידה ביום, בעבודתי – מה בידי הגיע? | קהלת א:ג; קהלת ט:ב | [equivalent] | השאלה על שכר העמל; "מקרה אחד" |
| 163 | `⸢ĝi₆⸣-da gub-ba u₃ nu-ku-ĝa₂-a ud im-ma-ni-til` | העמידה בלילה, בלא שינה – את ימי כִּלְּתָה. | תהלים קכז:ב | [equivalent] | העבודה בלילות |
| 164 | `[i₃]-ne-eš₂ im an-ta šeĝ₃-ĝe₂₆-gin₇` | עתה – כגשם היורד מן השמים – | ישעיהו נה:י | [equivalent] | הגשם שאינו שב השמימה (ישעיהו: דבר האל; כאן: המת) |
| 165 | `[me]-⸢li⸣-e-a šeg₁₂ urim₂{ki}-ma-še₃ šu nu-um-ma-ni₁₀-ni₁₀` | אוי לי – אל לִבְנַת אוּר לא אסוב!" | שמואל ב יב:כג | [equivalent] | המת שאינו שב |
| 166 | `⸢a₂?⸣-še nitalam-ĝu₁₀ ⟨nu⟩-mu-un-⸢su⸣-am₃` | "עתה בת־זוגי – אלמנה היא! | איכה א:א | [equivalent] | האלמנה כתמונת האבל |
| 182 | `{ĝiš}ma₂-gin₇ tum₉ sumur-ra ba-ra-ab-dirig {ĝiš}dimgul nu-mu-na-kalag` | כספינה – ברוח זועפת – נסחפה; עמוד־הקשירה – לא חזק לה. | ישעיהו נד:יא | [equivalent] | האשה העזובה כספינה בסערה |
| 184 | `⸢piriĝ⸣-gin₇ a-RU-ub-ba ba-šub-ba en-nu lu₂ mu-un-du₃` | כלביא אשר אל המלכודת נפל – משמר אדם העמיד; | יחזקאל יט:ט | [equivalent] | האריה הלכוד בקינה על נסיכים |
| 187 | `tigi a-⸢da⸣-ab gi-gid₂ za-am-za-am-ĝu₁₀ a-⸢nir?⸣-ra mu-da-an-kur₉` | התִּיגִי, האַדַבּ, החליל, הזַמְזַם שלי – באנחה עמי נכנסו; | איוב ל:לא | [equivalent] | כלי השמחה שהפכו לאבל |
| 188 | `ĝiš-gu₃-di e₂ ⸢nam-nar⸣-ra-ka zag e₂-ĝar₈-e i-ni-in-us₂` | כלי־הקול של בית הזמרה – לצד הקיר הִשְׁעִינוּ. | תהלים קלז:ב | [equivalent] | הכינורות התלויים בצד |
| 192 | `edin bar sug₄-ga-ka lu₂ im-mi-in-nu₂-u₃-da` | בערבה, בחוץ הריק – אדם השכיב אותי – | ישעיהו יד:יט | [equivalent] | המלך המת שאינו שוכב בכבוד |
| 193 | `me-li-e-a dam-ĝu₁₀ er₂-ra dumu-ĝu₁₀ a-nir-ra` | אוי לי – אשתי בדמעות, בני באנחה! | ירמיהו לא:יד | [equivalent] | הבוכים על המת |
| 205 | `an i₃-dub₂-be₂ ⸢ki i₃⸣-sag₃-ge` | שמים – מרעידה; ארץ – מכה. | ירמיהו י:י | [equivalent] | זעם האל המרעיד את הארץ |
| 207 | `an lugal diĝir-re-e-ne-ke₄ in-še₃ ga-mu-un-⸢dub₂⸣` | "את אַן, מלך האלים – אחרף! | איוב ב:ט | [divergence] | הקריאה לחרף את האל לנוכח הסבל – כאן אלה מחרפת אל |
| 209 | `an lugal inim maḫ dug₄-ga-ni inim-⸢bi a⸣-ba mu-un-kur₂` | אַן, המלך – הדבר הנשגב אשר אמר – את דבר זה מי שינה? | במדבר כג:יט | [equivalent] | דבר האל שאינו משתנה – כאן נתבע, ושונה |
| 213 | `sipad-ĝu₁₀ ḫi-li-a-ni nu-uš-ma-an-⸢ku₄⸣-ku₄ ĝe₂₆-e ba-ra-ku₄-ku₄-de₃-en (*some mss. have instead:* a-na-aš mu-ku₄-⸢ku₄?⸣)` | לוּ רועי – בחִנּוֹ – יבוא לי (בו)! אני – בל אבוא! | שמואל ב יט:א; שיר השירים ח:ו | [equivalent] | משאלה בלתי מציאותית מול מות האהוב; אהבה מול מוות |
| 214 | `kalag-ga-ĝu₁₀ u₂-šim-gin₇ edin-⸢na⸣ nu-uš-ma-da-mu₂-am₃` | לוּ חזקי – כירק בערבה – יצמח לי! | איוב יד:ז | [equivalent] | הצמח המתחדש מול האדם שאינו קם |
| 222 | `[(X)] [ur]-⸢{d}namma⸣ X [X]-⸢ge?⸣-en mu maḫ-zu ḫe₂-pad₃` | "[(…)] אוּר־נַמָּה, … […] … – את שמך הנשגב – אכן ינקבו! | ישעיהו יד:כ | [equivalent], [divergence] | גורל המת – זכירת שמו או מחיקתו |
| 225 | `id₂ ba-al-la-zu […] X-zu` | הנהרות אשר חפרת […] …־ך, | מלכים ב כ:כ | [equivalent] | מפעל המים של המלך כזיכרון למלכותו |
| A | `saĝ-kal a-ma-ru mar-⸢uru₅⸣ […]` | הראשונה, המבול, הסופה […] | בראשית ז:יז | [equivalent] | *a-ma-ru* `מבול` – כאן תואר של אִינַנָּה |
| 239 | `iri-zu-ta mi₂ ⸢zid⸣ dug₄-ga di si sa₂ kud-kud` | מעירך – טיפוח של אמת נאמר?; דין של יושר דן. | תהלים עב:ב | [equivalent] | המלך השופט ביושר; `צדק`, `משפט` לא נכתבו |
| 240 | `dumu ḪI RI X [(X)] en {d}nin-ĝiš-zid-da za₃-mi₂` | בן … … … [(…)] – האדון נינגישזידה – תְּהִלָּה! | תהלים מא:יד | [equivalent] | חתימת שיר בברכת האל; *za₃-mi₂* `תְּהִלָּה` |
| S.A7 | `nam ur-{d}namma ⸢mu⸣-un-bal-e-eš-am₃` | את גורל אוּר־נַמָּה – הפכו, | במדבר כג:יט | [divergence] | שושן: "את הגורל הפכו" – מחריף את ניפור 17 |
| S.B8 | `ḫur nu-un-da-an-zig₃ igi-ĝal₂ kur-kur-ra i₃-nu₂ ĝiš-⸢la₂?⸣-[bi …]` | לא יקום עוד; הנבון של הארצות – שוכב; שלוותו? […] | איוב יד:יב | [equivalent] | שושן: "לא יקום עוד" – קרוב יותר לפזמון "מות גִּלְגָּמֶשׁ" ולאיוב |
| S.B18 | `[X X (X)] X (X) [(X X)] [ur]-⸢{d}⸣namma dug ⸢gaz⸣ im-mi-ni-taka₄-e` | [… … (…)] … (…) [(… …)] את אוּר־נַמָּה – כד רצוץ – עוזבים. | ירמיהו כב:כח | [equivalent] | שושן: הוא עצמו "כד רצוץ" (בלי "כ") |
| S.C35 | `ešgiri₂ šibir {ĝiš}ma-nu nam-sipad-da nam-en-na tum₂-ma` | מטה ומקל־רועים של עץ־מָנוּ, ההולמים רוֹעוּת ואדנות, | תהלים כג:ד | [equivalent] | מקל הרועה; המלך כרועה |
| S.D16 | `an lugal dug₄-ga-a-ni dug₄-ga-a-ni nu-⸢kur₂⸣-X` | "אַן, המלך – את אמרתו, את אמרתו – אין לשנות! | במדבר כג:יט | [equivalent] | דבר אַן שאין לשנות |


## Key findings
**The ancient mind first.**
1. **A king accuses the gods.** The poem opens with the gods themselves changing their word – An "changed the pure word that
   had been made", Enlil "with a lying hand turned over the fate he had decreed" (8–9; Susa S.A7 sharpens it: "the fate of
   Ur-Namma they overturned") – and the dead king's own speech is a righteous-sufferer complaint, older than Ludlul:
   "To the gods I truly stood, platforms I set up for them … no god stood in my place, my heart he did not cool … for the
   standing by day, my service – what reached my hand?" (156–163). Inana then insults An (207) and asks who can change
   what An said (208–209). The theodicy is spoken, not answered.
2. **The netherworld is a court with etiquette, and knowing it saves the dead.** "The true shepherd knew the rites of the
   land in his heart" (84): the king pays the seven gatekeepers (76), gives a banquet for the dead (81–82) because "the
   grass of the land is bitter, the water of the land is salty" (83), and brings each god a gift fitted to the god – weapons
   to Nergal and Gilgameš, Inana's own *pala* "garment of ladyship" to Ereškigal (98: the robe stripped from Inana at the
   seventh gate is given back to her sister), a sceptre to Dumuzid, jewels to Namtar, a comb to his wife, a chariot to
   Ninĝišzida, scribal tools to the scribe (88–131). The formula `הרועה אוּר־נַמָּה – בהיכלו – מגיש.` (*ĝiš tag*, Gudea's
   `הגיש`) recurs eight times. The reward is a seat "on the great dais of the land" and the judging of the dead beside "his
   beloved brother Gilgameš" (136–144) – the promise of the Death of Bilgameš, fulfilled in another king. Susa makes the two
   judge together (*e-ne-ne* "they", S.C72) and adds that the Anuna now "touch the bread" (S.C65) – the answer to the
   refused offerings of 52.
3. **Death as "going out", "lying down", being "carried to the ground".** The refrain *sipad zid ba-ra-ab-e₃* `את הרועה
   הנאמן – הוציא` (6–7, 18), the sickness refrain `– שוכב, חולה הוא.` (35–37), Susa's `לא יקום עוד` (S.B8, the
   Death of Bilgameš's *ḫur … zi*), the burial told only as "the donkeys – to the ground with him they carried" (70; no
   grave word in the poem).
4. **The king abandoned "like a smashed jar"** (58) – the founder of a dynasty, fallen in battle "in the place of murder";
   Susa drops the "like": he *is* the smashed jar (S.B18).
5. **The unfinished life** (148–153): the wall of Urim, the new palace, the wife's joy, the son on his knees, the little
   sisters' charm – each line `אשר … לא …`, with *til* `כלה` / `כִּלָּה` running through the lament (148, 153, 163, 168, 189,
   191).
6. **The Susa version** is a provincial rewriting that changes something in every segment: it preserves line 72 whole
   ("the cedar of the homeland – overturned"), which **corrects ETCSL's reading of Nibru 72** ("crossed over"); it adds
   Ĝeštinana and a shepherd's crook for Dumuzid; it reads *alan* "statue, form" for *a-la* "exuberance" (S.B13: "from his
   statue he went out"); it seats the dead king where Nibru lays him (S.D6, S.D8).

**The Bible** (all shared motifs of the ancient Near East, never sources):
1. **Deut 20:5–7; 28:30** [equivalent]: the man who built a new house and did not dedicate it, betrothed a wife and did
   not take her, "lest he die in the war" – the same images, in the same order of house and wife, as the king killed in
   battle in 148–151 (plus the child on the knees, Gen 50:23).
2. **Jer 22:28** [equivalent]: Coniah, "a vessel no one wants", "cast into the land which they do not know" – both images
   of UN 58 and 65 in one verse.
3. **Isa 14:9–20** [equivalent / divergence]: the dead kings rising from their thrones to meet the king who comes down
   (UN 77–79, 136); Isaiah's welcome is mockery, Ur-Namma's is honour; Isaiah's king lies unburied and "his name will not
   be called" (14:19–20), Ur-Namma lies in "the empty open steppe" (192) but "your great name – they will call" (222).
4. **Josiah** (2 Kgs 23:29–30; 2 Chr 35:24–25) [divergence]: the king killed in battle, carried in his chariot to his city,
   and an institutionalized public lament; contrast Huldah's promise "to your grave in peace" (2 Kgs 22:20).
5. **Job 14:12; the Death of Bilgameš** [equivalent]: lying down without rising (55, S.B8); Job 14:7 (the tree that sprouts
   again) beside Inana's wish "if only my strong one would grow like greenery" (214).
6. **Absences** [absent]: no dead kings judging below (144; Gen 18:25), no animals buried with a king (70), no food of the
   dead in the Bible (83; Deut 26:14 forbids giving tithe to the dead), knowing "the rites of the netherworld" is an
   abomination in Deut 18:9–11 and a royal virtue here (84).
7. **Echo control**: `קֶבֶר` / `קְבוּרָה` (gated to *ki-maḫ*, absent here), `שְׁאוֹל`, `קִינָה`, `תַּמּוּז` never in a line;
   *dug* `כד` (not `כלי`, which would build Jer 22:28 / Ps 31:13); *zid* `נאמן` (not "righteous"); *si sa₂* `יֹשֶׁר` (not
   `צדק`, `משפט`); *nitalam* `בת־זוג` (not `רעיה`); *pu₂-saĝ* `פִּיר` (not `בּוֹר`).

## Open decisions
1. **Ninsumun**: §14.1 `נִינְסוּמוּן` (followed, the hymns) against `נִינְסוּן` in Ur-Namma's own law prologue and the
   Sumerian Bilgameš poems, which §14.0 also names as binding for UN. One form for the run?
2. **Nergal**: written `נֵרְגַּל` (the Bible, 2 Kgs 17:30; the Cuthaean Legend; plain `נרגל`), against §14.1 `נֶרְגַּל`.
   Proposal: correct §14.1.
3. **The road words**: *kaskal* `דרך` (§14.3; LSU `מסילה`), *ḫar-ra-an* `אורח` (the Akkadian loan *ḫarrānu*, Etana and
   Gilgameš; the Šulgi hymns have it too; the Lament for Ur `דרך`), *in-di₃* `שביל`, Susa *a-ra₂* `נוהג` (DB `דרך`).
   Four words in one text needed four Hebrews; the lament and DB splits are for the lead.
4. **Line 72**: *bal* read "overturned" (`נהפך`) from the Susa duplicate S.B11, against ETCSL's "crossed over".
5. **udug**: `רוּחַ־הַמָּגֵן הנאה` (176, Lugalbanda's *udug sag₉*) and `הרוח הרעה` (233, *udug ḫul*) – the Lugalbanda
   compound takes "protective" into *udug*; a split, noted.
6. **sis / gig**: *sis* "bitter, salty" `מריר` (69, 83, 171), so that *gig* keeps the laments' `מר`.
7. **dam** (§14.3 left open): of a wife `אשה` (50, 151, 193), of a husband `בעל` (104, Dumuzid; the netherworld's rule);
   *nitalam* "spouse" `בת־זוג`.
8. **185** *me-a*: ORACC "where?" (`"איה?"`) against ETCSL "she is silenced".
9. **201–202**: read as narrative (Inana kneels; "she did not see him", *-n-* 3rd person, as Susa S.D13), not as Enlil's
   speech with "you cannot see him" (ETCSL).
10. **Axes**: *giĝ₄* (47) and Susa *aga* (S.B12) `גרזן` (EA's *giĝ₄*), *za-ḫa-da* `מַעֲצָד` (`כֵּילַף` is Akk. *kalappu*'s
    cognate in the prophecies, `קרדום` *tun₃*, `כשיל` *dur₁₀*).
11. **The RESERVED_C Psalm gates** are applied by `ur3_tools.py` to the hymns only, while §14.4 says "in every key": UN has
    no `הלל`, `צדק`, `חסד`, `משיח` in any line (checked by hand); the tool or the row should agree.

## Proposals for the corpus renderings
**Formulas and repeated lines (strings exactly as written):**
- the gift formula (*sipad ur-{d}namma-ke₄ e₂-gal-a-na ĝiš im-ma-ab-tag-ge*, Susa *e₂-gal-(la)-a-ni ĝiš im-mi-(in)-tag-ge*):
  `הרועה אוּר־נַמָּה – בהיכלו – מגיש.` / `בהיכלה` for a goddess (101, 113, 128, S.C32, S.C45, S.C56); Susa's ḫamṭu S.C56
  `הגיש`; *ĝiš tag* = `הגיש` / `מגיש` (Gudea), *nidba kur-ra* `קרבנות הארץ`;
- the refrain *sipad zid ba-ra-ab-e₃* `את הרועה הנאמן – הוציא` (6, 7, 18, S.A8); *e₃* "go out" `יצא` (51, 202);
- the sickness refrain *i₃-nu₂ tur₅-ra-am₃* `– שוכב, חולה הוא.` (35–37);
- the wife's refrain *i-lu a-nir niĝ₂ gig-ga-a ud mi-ni-ib-zal-zal-e* `בנהי ובאנחה, בדבר המר – את היום מעבירה.` (167 =
  175; 21 `בנהי על הרועה הנאמן אשר נאחז – את היום מעבירה.`);
- the "king / Ur-Namma" pairs (33–34, 70–71, 74–75, 79–80, 85–86, 132–133, 146–147, S.C18–19, S.C74–75): one Hebrew, the
  subject changed: `המלך – את קרבנות הארץ – מגיש;` / `אוּר־נַמָּה – את קרבנות הארץ – מגיש:`; `המלך – את פולחן הארץ – בלבו ידע;`;
  `את מלכי – יללת שׁוּמֶר – אכן גם השיגה;` (Lugalbanda's *sa₂ nam-ga-mu-ni-ib-dug₄*);
- `איך – במקום הרצח – את אוּר־נַמָּה, ככד רצוץ, עזבו!` (*a-gin₇ ki-lul-la … dug gaz-gin₇ … taka₄*);
- `לשוערים הגדולים של הארץ, לשבעתם – מַתַּת נותן.`; `המלכים בעלי־השם אשר מתו,`; `שור שלם, גדי שלם, כבש מפוטם` (Gudea);
- `הוא – את דין הארץ דן, את הכרעת הארץ מכריע.` (*di kur-ra kud*, *ka-aš kur-ra bar*; Susa `הם … דנים … מכריעים`);
- the unfinished-life chain `אשר את חומת אוּר לא כִּלָּה,` … `את חִנָּן לא כִּלָּה.` (*til* = `כלה` / `כִּלָּה`);
- `לוּ` for *nu-uš-* (213–215), `בַּל` for *bara-*, narrative *ḫe₂-* `אכן`; `[לאוּר־נַמָּה] – גורל גוזר:` (SHD's formula);
- `נוּדִימּוּד אל חדר־המשכב נכנס, בצום שכב.` (= the Curse of Agade 209); `בדמעות כאחד, באנחה כאחד` (= LC 137);
  `דמעה היא, נהי הוא;` / `דמעה היא, אנחה היא.` (241–242).

**Words** (lemma → Hebrew; new unless a precedent is named): *kalam* `המולדת` (UN, as GEN / DB; *kur* `הארץ`, *kur-kur*
`הארצות`, *ki* with *an* `ארץ`, *ki … tum₂* `ארצה … נשא`), *ḫur-saĝ* `רכס`, *kaskal* `דרך`, *ḫar-ra-an* `אורח`, *in-di₃*
`שביל`, *a-ra₂* `נוהג` (Susa), *irigal* `העיר הגדולה` (DB), *a-ra-li* `אֲרַלִּי`, *i₃-du₈ gal kur-ra* `השוער הגדול של הארץ`,
*niĝ₂-ba* `מַתַּת`, *kadra* `מתנה`, *nidba* `קרבן`, *ĝarza* `פולחן`, *barag* `דוכן`, *ki-tuš* `מושב`, *ki-ur₃* (shrine)
`מכון`, *ĝišbun* `משתה`, *za-pa-aĝ₂* `המיה`, *sis* `מריר`, *mun₄* `מלוח`, *nitalam* `בת־זוג`, *nu-mu-un-su* `אלמנה`, *a-la*
`עליצות` (= SHB), *la-la* `עונג`, *ur₂* `חיק`, *dub₃* `ברך`, *peš* `עִבָּה`, *buluĝ₃* `גידל`, *ḫi-li* `חן`, *til* `כלה` /
`כִּלָּה`, *sug₄* `ריק` / `התרוקן`, *taka₄* `עזב`, *dug gaz* `כד רצוץ`, *ki-lul-la* `מקום הרצח`, *gigir* `מרכבה`, *niĝ₂-šu*
`עגלה`, *umbin* (wheel) `אופן`, *šu₂* `עטף`, *dul* `כיסה`, *suḫ₃* `שיבש`, *šu niĝin* `סבב`, *anše* `חמור` (*anše edin*
`חמור הערבה`), *erin₂* `צבא` [cognate via *ṣābu*], *mitum* `מִתּוּם` (the coordinator, after R3: as Šulgi D, E), *imittum* `אִימִיתוּם`, *e₂-mar-uru₅* /
Susa *a-ma-ru* `אשפה` (Gudea), *gag-pan* / *gag-ti* `חץ־הקשת`, *ĝiri₂* `פגיון`, *lu-ub₂* `תרמיל־עור`, *ĝiš-gid₂-da* `רומח`
(SH1), *gur₂₁* `צִנָּה` (SHD), *za-ḫa-da* `מַעֲצָד`, *giĝ₄* / *aga* (axe) `גרזן`, *tug₂* `בגד`, *pala₃ nam-nin* `הַפַּלָּה,
בגד הגבירות` (Inana's Descent), *zulumḫi* `זוּלוּמְחִי`, *ĝidru* `שרביט`, *ešgiri₂* `מטה`, *šibir* `מקל־רועים`, *nam-sipad*
`רוֹעוּת`, *nam-en* `אדנות`, *gi₁₆-sa* `אוצר`, *ḫar* `צמיד`, *gug* `אֹדֶם`, *dub-šen* `ארגז` (CA), *kirid* `מכבנה`, *ga-rig₂*
`מסרק`, *tu-di-da* `סִכָּה` (Inana's Descent), *ba-da-ra* `מחט`, *kišib* `חותם` (Gudea), *kug-me-a* `כּוּג־מֵאָה` (Gudea),
*saĝšu* `מצנפת`, *ĝiš-nu₁₁-gal* `בהט`, *gi-dub-ba* `חרט`, *eš₂-gana₂* / *gi-nindan* `חבל־המידה` / `קנה־המידה`, *ĝiš-gu₃-di*
`כלי־הקול` (Gudea), *dimgul* `עמוד־הקשירה`, *kar* (quay) `מזח`, *u₂-šim* `ירק`, *pu₂-saĝ* `פִּיר`, *udug* `רוח` (*udug
sag₉* `רוּחַ־הַמָּגֵן הנאה`), *lamma* `אֵלַת־הַמָּגֵן`, *igi-ĝal₂* `נבון`, *umuš* `תבונה`, *saĝ-kug-ĝal₂* `רם־הראש`,
*ka-mud-ĝal₂* `מליץ`, *me-te* `עֲדִי`, *mas-su* `מנהיג`, *tur₅* `חולה`, *teš₂* `גאון` (`יחד` adverbial), *niĝ₂-me-ĝar*
`שתיקה`, *in … dub₂* `חירף`, *gam* `כרע`, *ĝiš-ḫur* `צורה`, *si sa₂* `יושר`, *us₂* `ליווה` / `השעין`, *bal* `הפך` (*šu
bal* `העביר ביד`), *alan* `פֶּסֶל`. **Names:** Ur-Namma `אוּר־נַמָּה` (always vocalized), Ninsumun `נִינְסוּמוּן`, Nergal
`נֵרְגַּל`, Ninazu `נִינְאָזוּ`, Ninĝišzida `נִינְגִּישְׁזִידָה`, Ḫušbisag `חוּשְׁבִּיסַג`, Dimpikug / Dimpimekug `דִּימְפִּיכּוּג` /
`דִּימְפִּימֶכּוּג`, Ninazimua `נִין־אֲזִימוּאָה`, Ĝeštinana `גֶּשְׁתִּין־אַנָּה`, Ninmaḫ `נִינְמַח`, Nudimmud `נוּדִימּוּד`, Enkimdu
`אֶנְקִימְדּוּ`, Ašimbabbar `אַשִׁימְבַּבַּר`, Nunamnir `נוּנַמְנִיר`, Dilmun `דִּלְמוּן`, Eana `אֵאַנָּה`, Ekur `הָאֵכּוּר`,
ĝipar `גִּיפָּר`.

## Gate bugs (written around, to be fixed in the tool)
1. **`כפר־בר`** ("like a wild bull", *am-gin₇*, 170) tripped the corpus-wide `כפר` gate (the end class includes the maqaf):
   written `כמו פר־בר`. License `כ` + `פר` before a maqaf, or *am-gin₇*.
2. **`מגן` "shield"** is caught by the `גן` gate (ה/מ + גן): *gur₂₁* written `צִנָּה` (which SHD also uses, so no harm),
   but a plain `מגן` should be licensed by a shield word (*gur₂₁*, *arītu*) as Magan was.
3. The canon's Psalm gates (RESERVED_C) are not applied to UN although §14.4 names every key (Open decision 11).

## Review (R3)
Independent review (R3, Round 9 run 2, 2026-12-18), three passes over all 396 entries: (a) fidelity against
`ur3_tools.py lines UN` (ETCSL + ORACC morph); (b) consistency – `rel UN S.A1 S.D20` (every Susa line against its Nibru
line), `lexmap UN`, the gift formula and the refrains, the Death of Bilgameš (`../אפוס-גילגמש/renderings.md` §23) and the
netherworld corpus; (c) Hebrew, the reserved words in lines, notes and intros, the הקבלה tags and the parallels table.
The draft is careful: the Susa lines follow Nibru wherever the Sumerian is the same, and every difference checked was
grounded in the Sumerian (case, *ḫamṭu* / *marû*, another word).

**`>` lines changed: 21** – brackets 13, tense 2, wording / consistency 6 (omissions: 0). Apparatus: 5 (below).
- **Brackets (13; the §14.7 rule):** restored verb stems now bracketed – 52 `[הושיטו]`, 199 `[נכנסה]`, 202 `[ראתה]`
  (*igi … [du₈]*: only the verb); restored nouns – 73 `אל [הארץ]` (*[kur]-ra*), S.C67 `[בארץ]`; standing words
  unbracketed – 35 `[(…)] שוכב` (*[(X) i₃]-nu₂*: only the prefix is restored), 34 `שׁוּמֶר, [עֲדִי]` (*ki-en-[gi-ra]*,
  as S.B5 and 47 `במושב`), S.A12 `מפקח־התעלות שלו […]` (*-[bi]*, an ending); lacunae – 30 `[ …]` → `[…]`, 241
  `מלכי [… (…)]` (ETCSL `[X (X)]`), S.C29 `[(…)]` (*-[da (X)]*: the restored *-da* is not a lacuna), S.B17 `אֶנ־…`
  (an illegible sign, not a lacuna), 105B a stray `…` before `ספיר` (the determinative).
- **Tense (2):** 14 *nu-um-ed₂-e* (*marû*) `לא יצא` → `אינו יוצא`; 28 *nu-mu-un-mu₂* (*ḫamṭu*, beside *ba-an-mu₂*
  `צמח`) `אינו צומח` → `לא צמח` (פירוק adjusted).
- **Wording / consistency (6):** 196 `במשפטי` → `בדיני` – `מִשְׁפָּט` is reserved in this file's own header and *di* =
  `דין` (DB, the 2026-11-09 harmonization); the header's summary `"במשפטו"` → `"בדינו"` too. S.B8 *ḫur nu-un-da-an-zig₃*
  `עוד אינו יכול לקום` → `לא יקום עוד` – the Death of Bilgameš's refrain (*ḫur nu-mu-e-da-an-zi-zi* `ולא יקום עוד`,
  §14.0 binding) renders the same *-da-* without `יכול`; the table row and Key finding 3 follow. S.C44, S.C49 vocalized
  as their Nibru lines (112, 118; the header's "in Susa again"); S.C61 `[שור *רענן*]` as S.C20; 124 spacing.
- **Apparatus (5):** 104 הקבלה `[absent]` → `[cognate]` (Dumuzid = `תַּמּוּז`, the same name through Akk. *Duʾūzu*,
  §6.4.3's rule for names) + `[absent]` for the motif; its table row too. 196 פירוק and הערות (`דין`). The intro
  (`translation--intro-UN.rtl.md`): the king is "taken out" by "the evil" (*ḫul-ĝal₂*, 6), not by "the gods". The table
  rows of 14, 28, 35, 52, 73 follow their lines.
- **Checked, no change:** the gift formula (`בהיכלו` / `בהיכלה`, S.C56 `הגיש` for *ḫamṭu* *im-mi-tag*); the laments'
  refrains (21 / 167 / 175 / S.A10; 148–153 / S.C76–S.C81: *marû* → `אינו מכלה` justified); *di kud* / *ka-aš bar* =
  `דן דין` / `הכריע הכרעה` (DB); `שְׁאוֹל` in no line (only in quoted verses and notes); the reserved words in notes are
  discussions of the rule. `verify UN --strict`: 0 problems (the 4 "same source, different Hebrew" notes are the intended
  `בהיכלו` / `בהיכלה` split); `check_bible_quotes` on the three files: 0 problems.

**Open points for the coordinator**
1. *mitum* has three Hebrews in the folder: UN 88, S.C21, S.C25 `אַלָּה`; Šulgi D, E `מִתּוּם` (R2's string); the Lament
   for Ur `מֵפִיץ` (its project.md) – the city laments bind UN (§14.0), R2 binds the hymns. One rendering for the run?
2. 34 / 127 / 229 / S.C16: a word with half its signs restored (*ki-en-[gi-ra]*, *dub-[sar*, *a₂-[dam*, *[za-pa]-aĝ₂*)
   is bracketed in some lines and not in others; I unbracketed only 34's `שׁוּמֶר` (most of the name stands, as S.B5).
   A one-line rule for a half-restored noun would settle it.
3. *ba-ra-* (ORACC "bara.V"): read as the plain prefix chain in 6–7, 18, 182 (`הוציא`, `נסחפה`) and as the negative
   *bara-* in 180 (`אינו יוצא?`, with ETCSL) and 210 (`בל השעינו`) – left as drafted; the morph does not decide it.
4. 194 *ḫe₂-na-du₁₂-uš* (*ḫe₂-* + a *ḫamṭu* plural) is drafted as a wish (`ינגנו!`) against the header's rule (*ḫe₂-* +
   *ḫamṭu* = `אכן`); the context (the dead king's request) supports it – left, flagged.
