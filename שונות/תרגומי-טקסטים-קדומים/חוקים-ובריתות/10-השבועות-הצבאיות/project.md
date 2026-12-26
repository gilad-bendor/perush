# Project 10: the Hittite military oaths (keys OS1, OS2)

Round 14 run 3 (2026-12-26). Read `../corpus.md`, `../renderings.md` §7, `../renderings--oaths-and-instructions.md`.

## Scope and base
- **OS1**: the First Military Oath, CTH 427, 155 lines. Our composite from TLHdig 0.3: lead KBo 53.33+ (= KUB 40.16+ with KBo 6.34+), a late copy of an older text; five other fragments fill gaps. The colophon calls it "second tablet"; the first is lost, and §1 of what is left is too broken.
- **OS2**: the Second Military Oath, CTH 493 (KUB 43.38), 34 clauses. Base: HPM, BESRIT (S. Görke, German, CC BY-SA). HPM identifies it as the text that Oettinger edited as the second oath. Only the seven paragraphs that pass the rule: the text as a whole would not pass it (41 % of its clauses), and it is taken because the plan names it.
- **The plan's CTH 428 is a wrong number**: in TLHdig it is a badly broken battle ritual (KUB 9.1, KUB 34.85+; 39 % and less), left out.
- Oettinger 1976 is ©: not used. No open modern translation of OS1 is on disk.

**The measured rule (every project of this run).** A text is taken when its best copy, or its copies together, keep two whole words in at least 60 % of their lines, over some 30 lines or more. Inside a taken text a paragraph is left out when fewer than half of its lines are readable (a line is readable when it keeps at least half as many whole words as an ordinary intact line of its text, or has no real gap). Script: the run's scratchpad; the omitted paragraphs stand in the head of each `composite-<KEY>.tsv` (or `OMIT` in `tools/hittite_tools.py`). The paragraph numbers count the tablet's own rulings and keep their gaps.

## Progress
- 2026-12-26: bases built and checked (`comp-check` 0 problems, `comp-score`), renderings fixed (`../renderings--oaths-and-instructions.md`).
- 2026-12-26: **complete (first draft)**: every line translated, reviewed after a blind reading (`review-<KEY>.md`), read once more as Hebrew alone (`review-last-reading.md`), built; `verify --strict` 0 problems.

## The acts, the words, the curse and the answer (OS1)
Fixed by the translator on 2026-12-26, before the first line. "He" / "you" is as each paragraph writes it: the celebrant is never named.

| § | The act | The likeness (`כמו ש…`) | The curse (the same Hebrew verb) | The answer |
|---|---|---|---|---|
| 2 | (broken: a man was blinded "at the place of the oath") | `וכמו שאת צבאות ארץ אַרְזַוָה … אסרו, ואותם לערמות שָׂמוּ` | `יעוורו` … `יחרישו`; `כך יאסרו, ואותם לערמות יָשִׂימוּ` | – |
| 3 | `בידיהם הוא שָׂם שאור, והם מלקקים אותו` | the leaven: `והיא תופחת` | `יתבקע כליל`; `ומוות רע יישא` (no shared verb: the swelling is left to be heard) | `יהיה זה!` |
| 4 | `ובידיהם הוא שָׂם שעווה וחֵלֶב, ואל הלהבה הוא משליך` | `ניתכת` … `נמס` | `יותך` … `יימס` | `יהיה זה!` |
| 5 | `ולהם גיד (ו)מֶלַח בידיהם הוא שָׂם, ואל הלהבה הוא משליך אותם` | `*נחרך*` … `מתבקע`; `לַמֶּלַח אין זרע` | `*ייחרך*` … `יתבקע`; name, seed, house, cattle `כך יאבדו` | – |
| 6 | `ולהם לֶתֶת (ו)לחם־שֵׁכָר בידיהם הוא שָׂם, והם מלקקים אותם` | `טוחנים` … `מבשלים` … `כותשים` | `כך יטחנו` … `כך ילהיטו (באש)` (another verb in Hittite too) … `כך יכתשו`; `ומוות רע יישא` | `יהיה זה!` |
| 7 | (the malt of § 6 is still in their hands) | `אין לו הולדה`; not seed, not bread, not put in the storehouse | `כך ישמידו` his future; no son or daughter, no grass, no calf or lamb | – |
| 8 | `ובגד של אשה, כישור ופֶלֶךְ הם מביאים, וחץ הם שוברים` | `מה זה? הלוא בגדי פאר של אשה (הם)!` | `מאיש לאשה … יעשו`; bows and arrows `ישברו`; `כישור ופֶלֶךְ בידיהם יָשִׂימוּ` | – |
| 9 | `ואשה, עיוור (ו)חירש הם מוליכים לפניהם הלאה` | `הנה אשה, עיוור (ו)חירש` | `מאיש לאשה יעשו`, `כמו עיוור יעוורו`, `כמו חירש יחרישו` | – |
| 10 | `ולהם פסל שתוכו מלא מים בידיהם הוא שָׂם` | `תפסו, והוא – תוכו התמלא` | `יתפסו! והוא – תוכו יתמלא` | – |
| 11 | `ולהם (דגם של) עיר הוא מושיט … ברגל הם רומסים` | (the act itself) | `כך ברגל ירמסו` | – |
| 12 | `[…] הם נופחים, ואותו ברגל רומסים` | `התרוקן` | `כך יתרוקן` | – |
| 13 | `תנור … מחרשה, עֲגָלָה (ו)מרכבה – דגמים … הם שוברים כליל` | `מן התנור עשב למעלה אינו עולה` | `ישבור כליל`; `למעלה אַל יעלו` | – |
| 14 | `ולהם עור אדום אתה *נותן*` | `ואודם־הדם ממנו אינו יוצא` | `כך יתפסו`; `אַל ייצא` | – |
| 15 | `ועל האש הוא מזלף מים` | `האש הבוערת – כבתה` | `כך יכבו` | – |

**The guilty man**, the strings: `ומי שיעבור על שבועות הָאֵל האלה` (split: `מי שעל שבועות … האלה / יעבור`; `מי / שיעבור על …`) – `ולמלך ארץ חַתִּי מלכודת יָשִׂים` – `ואל ארץ חַתִּי כאויב את עיניו / יָשִׂים` – `אותו יתפסו שבועות הָאֵל האלה!`; §§ 6–9 `ולמלך, למלכה, לבני המלך(, לארץ חַתִּי) רע יעשה`. The answer: `והם אומרים: "יהיה זה!"`, written in §§ 3, 4 and 6 only.

## Key findings
- **The curse takes its verb from the thing that is shown.** Wax melts, salt bursts, malt has no offspring, the fire goes out: the same verb stands in the comparison and in the curse, and the Hebrew keeps it. Where the tablet itself changes the verb (3.10, 6.9) the note says so.
- **The men's answer, `יהיה זה!`, is written in three paragraphs only** (OS1 §§3, 4, 6). It is a wish, not an affirmation, and stands where Deut 27:15–26 and Num 5:22 have `אָמֵן`; on Ebal the people answer after every curse.
- **The oaths themselves act**: they seize the man (OS1 2.8 and on), turn the army into women (8.8), and in the second text "the oath of the god and the illness" mingle in the body (OS2 52) and grow heavy (61).
- **The figure full of water (OS1 §10)** meets Num 5:27: an oath, water inside the body, a belly that rises. There the woman drinks; here the figure only shows what will happen.
- **Distaff and spindle in the soldiers' hands (OS1 §8)**: the spindle is in David's curse on Joab's house (2 Sam 3:29), the pair in the praise of Prov 31:19.
- **Salt has no seed (OS1 5.12–5.14)**: the reverse of the "covenant of salt" for Aaron's seed (Num 18:19), near the salted land of Deut 29:22.
- **OS2 46 says "is", not "like"**: "this is not wine, it is your blood"; elsewhere the likenesses of both texts say "as" (`כמו`).

## Proposals

### Translator, OS1 (2026-12-26; 155 lines)
**Fixed strings and their copies** (the split forms follow the tablet's line ends):
- the guilty man: `ומי שיעבור על שבועות הָאֵל האלה` 2.5, 8.5; with `הָאֵלִים` 3.6, 15.4; split `ומי שעל שבועות … האלה / יעבור` 5.6, 6.5, 10.8, 12.4; `מי / שיעבור על …` 7.5, 11.4, 13.5; without "these" `כל מי שיעבור על שבועת הָאֵל` 4.5; **after an open `כמו ש…` it is `מי`, without `ו`** (last reading: 3.6, 4.5, 5.6, 6.5, 7.4, 12.4, 15.4);
- `ולמלך ארץ חַתִּי מלכודת יָשִׂים` 2.6, 3.7 (4.6, 5.7–5.8 with brackets or split); `ואל ארץ חַתִּי כאויב את עיניו / יָשִׂים` 2.7, 3.8, 5.8–5.9; `אותו יתפסו שבועות הָאֵל האלה!` 2.8, 3.9, 6.8 (split 5.9–5.10, 10.9–10.10; without "these" 9.5; `הָאֵלִים` 15.5);
- `ולמלך, למלכה, לבני המלך(, לארץ חַתִּי) רע יעשה` 6.6–6.7, 7.5–7.6, 8.6–8.7, 9.4–9.5;
- the act `בידיהם הוא שָׂם` 3.1, 4.1, 6.1, 10.2 (5.1–5.2 split); the question `"מה זה? הלוא` 3.2, 8.3; `ומוות רע יישא` 3.11, 6.10–6.11; the answer `והם אומרים: "יהיה זה!"` 3.11–3.12, 4.9, 6.11–6.12.

**Pre-set rows changed, and why:** `עיני אויב שָׂם` → `כאויב את עיניו שָׂם` ({LÚ}KÚR-*li* is an adverb, and the two words stand on two tablet lines at 5.8–5.9); *takkišš-* takes `ל…`, not `על` (D1 and D2 differed); {TÚG}*kureššar* `צעיף` → `מטפחת` (JS, NG, DG have it); {TÚG}NÍG.LÁM `בגד הדר` → `בגדי פאר` (GI 1:68); *zaḫḫeli-* `זַחֶּלִי` → `שחליים` (TLHdig "Kresse"; it is ZÀ.AḪ.LI of AT 11.11, HA 6.5, NG); *ḫenkan* is `מוות` here (`מגפה` in the prayers), since the man "carries" it; ŠÀ of the figure `תוך` (the gate bars `קרבו`, "they approached").

**New renderings:** *šalliya-* `ניתך`; *marriya-* `נמס` (KU, LI); *putkiya-* `תפח`; *parš(iya)-* mid. of salt and of a man `התבקע`; *ḫuršakniya-* `*נחרך*`; *patalla-*, *patalliya-* `כבל`; *ḫarpa-* `ערמה` (GI); *ḫarranu-* `כתש`; *inu-* `הלהיט`; *ḫaššatar* of malt `הולדה`; *ḫuwai-* of grass `רץ`; *šai-* of a head cloth `חבש`; *pankur* of a man `*שבט*` (HT 8.5 `להקה`, of wolves: a split); *ištarna arḫa* `מתוך (בני האדם) … כליל`; *linkiyant-* `השבועות`, with a note; *šu-* `התמלא`; *išpar-* with the foot `רמס`; *ḫuppai-* `הטיל`; *para-* "air" `אוויר`; *šannapileš-* `התרוקן`; *ḫimma-* `דגם` (AR, D8); *išḫarnu-* `האדים כדם`; *kišt-* `כבה`; *lulu-*, *luluwai-* `סעד` (AH, SH); KI.MIN `וכמו כן` (PB).

**Cruxes:** 2.2 (the first word is damaged); 2.17 *ḫarpuš*; 5.4 *ḫuršakniya-*; 6.9–6.10 singular verbs without a subject; 7.9 the last sign; 9.9 *pankur* (TLHdig "Gänze"); 10.1 *ú-i-da-an-〈da〉*; 12.1 the blown thing is lost; 14.1 *pa-it-ti* "you give" written as "you go"; 15.10–15.12 the meadow, and the three datives.

**Gate and name bugs:** the name row `az-zi\b` (Azzi) fires on every verb in *-az-zi* (4.2; it needs `\{uru\}`): `[היתר שם: אַזִּי]`; F74 knows only the future (10.5 is a preterite): `[סטייה מן הנוסחה]`; `שבועה` at 15.9 is licensed by the last word of 15.8: `[היתר שער: השבועה]`.

## Parallels index (OS1)

| Line | Tag | Bible | Note |
|---|---|---|---|
| 2.5 | [equivalent] | דברים כט:יא | `לְעָבְרְךָ בִּבְרִית יְהוָה אֱלֹהֶיךָ וּבְאָלָתוֹ` (דברים כט:יא) – גם שם "לעבור" ושבועה, אבל בכיוון ההפוך, להיכנס אל תוכה. *šarra-* הוא לחצות: השבועה היא קו, והעובר עליה חוצה אותו. |
| 2.8 | [equivalent] | עמוס ט:ד | `וְשַׂמְתִּי עֵינִי עֲלֵיהֶם לְרָעָה וְלֹא לְטוֹבָה` (עמוס ט:ד) – "לשׂים עין" על אדם או על ארץ בכוונה רעה, אותו צירוף בשתי הלשונות. |
| 2.9 | [divergence] | דברים כח:כח | `יַכְּכָה יְהוָה בְּשִׁגָּעוֹן וּבְעִוָּרוֹן` (דברים כח:כח) – העיוורון כעונשו של מי שלא עמד בהתחייבותו. בדברים אלוהים מביא אותו; כאן השבועות, והן עושות לצבא מה שנעשה כבר לאיש של 2.4. |
| 3.1 | [divergence] | שמות יב:טו | `אַךְ בַּיּוֹם הָרִאשׁוֹן תַּשְׁבִּיתוּ שְּׂאֹר מִבָּתֵּיכֶם` (שמות יב:טו) – בשני המקומות עושים בשאור מעשה טקסי, בכיוונים הפוכים: שם מוציאים אותו מן הבתים; כאן מלקקים אותו. |
| 3.10 | [equivalent] | דברים כח:נט | `וָחֳלָיִם רָעִים וְנֶאֱמָנִים` (דברים כח:נט) – החוליים כעונשו של מי שלא שמר את מה שהתחייב לו. |
| 3.12 | [equivalent] | דברים כז:טו; במדבר ה:כב | `וְעָנוּ כָל הָעָם וְאָמְרוּ אָמֵן` (דברים כז:טו) … `וְאָמְרָה הָאִשָּׁה אָמֵן אָמֵן` (במדבר ה:כב) – המבנה אחד: מי שעומד מולם אומר את הקללה, והעומדים לפניו לוקחים אותה על עצמם בתשובה קצרה. המילים שונות: בעברית "נאמן, קיים"; בחתית משאלה, "זה – שיהיה". |
| 4.4 | [equivalent] | תהילים סח:ג | `כְּהִמֵּס דּוֹנַג מִפְּנֵי-אֵשׁ יֹאבְדוּ רְשָׁעִים מִפְּנֵי אֱלֹהִים` (תהילים סח:ג) – אותו משל לאבדן האויב, שם כדימוי בשיר, כאן כמעשה שהאש עושה לעיני הנשבעים. |
| 5.12 | [divergence] | במדבר יח:יט; דברים כט:כב | `בְּרִית מֶלַח עוֹלָם הִוא לִפְנֵי יְהוָה לְךָ וּלְזַרְעֲךָ אִתָּךְ` (במדבר יח:יט) … `גָּפְרִית וָמֶלַח שְׂרֵפָה כָל אַרְצָהּ לֹא תִזָּרַע` (דברים כט:כב) – מלח, התחייבות וזרע יחד, במובן הפוך. שם המלח הוא מה שאינו מתקלקל, והוא קיום לזרע; כאן הוא גרגיר שאינו נובט, והוא קץ הזרע. קרוב יותר הפסוק השני. |
| 5.13 | [equivalent] | שמואל א כד:כא | `אִם תַּכְרִית אֶת זַרְעִי אַחֲרָי; וְאִם תַּשְׁמִיד אֶת שְׁמִי מִבֵּית אָבִי` (שמואל א כד:כא) – זרע, שם ובית יחד, וגם שם בתוך שבועה. *ŠUMU* ו"שם" הם אותה מילה שמית, אבל כאן היא רק הכתיב האכדי של המילה החתית. |
| 7.8 | [equivalent] | דברים כח:יח | `אָרוּר פְּרִי בִטְנְךָ וּפְרִי אַדְמָתֶךָ שְׁגַר אֲלָפֶיךָ וְעַשְׁתְּרֹת צֹאנֶךָ` (דברים כח:יח) – אותם שלושה, ובאותו סדר – ילדי האיש, האדמה, ולדות הבקר והצאן – כקללה למי שלא עמד בהתחייבותו. |
| 7.11 | [equivalent] | דברים כט:כב | `לֹא תִזָּרַע וְלֹא תַצְמִחַ וְלֹא יַעֲלֶה בָהּ כָּל עֵשֶׂב` (דברים כט:כב) – אדמתו של מי שעזב את התחייבותו אינה מצמיחה עוד אפילו עשב. |
| 8.8 | [equivalent] | ירמיהו נא:ל; נחום ג:יג | `חָדְלוּ גִבּוֹרֵי בָבֶל לְהִלָּחֵם יָשְׁבוּ בַּמְּצָדוֹת נָשְׁתָה גְבוּרָתָם הָיוּ לְנָשִׁים` (ירמיהו נא:ל) … `הִנֵּה עַמֵּךְ נָשִׁים בְּקִרְבֵּךְ` (נחום ג:יג) – צבא שהיה לנשים. שם זה דימוי לחולשת הלוחמים, כאן מעשה של השבועות, עם בגד וכלים. |
| 8.9 | [divergence] | דברים כב:ה | `וְלֹא יִלְבַּשׁ גֶּבֶר שִׂמְלַת אִשָּׁה` (דברים כב:ה) – בגד אשה על גבר. שם זה איסור; כאן זה עונש. |
| 8.11 | [equivalent] | ירמיהו מט:לה | `הִנְנִי שֹׁבֵר אֶת קֶשֶׁת עֵילָם רֵאשִׁית גְּבוּרָתָם` (ירמיהו מט:לה) – שבירת הקשת היא קץ הכוח להילחם. |
| 8.12 | [equivalent] | שמואל ב ג:כט; משלי לא:יט | `וּמַחֲזִיק בַּפֶּלֶךְ וְנֹפֵל בַּחֶרֶב` (שמואל ב ג:כט) … `יָדֶיהָ שִׁלְּחָה בַכִּישׁוֹר; וְכַפֶּיהָ תָּמְכוּ פָלֶךְ` (משלי לא:יט) – הפלך ביד הגבר בתוך קללה, בקללת דוד לבית יואב. שני הכלים יחד הם ידי האשה במשלי לא:יט – שם שבח. |
| 9.8 | [divergence] | דברים כח:כח | `יַכְּכָה יְהוָה בְּשִׁגָּעוֹן וּבְעִוָּרוֹן; וּבְתִמְהוֹן לֵבָב` (דברים כח:כח) – גם שם שלוש מכות שנוטלות מן האדם את יכולתו לפעול. העיוורון משותף; כאן החוש השני הוא השמיעה, שם השלישית היא הלב. |
| 10.6 | [equivalent] | במדבר ה:כז | `וּבָאוּ בָהּ הַמַּיִם הַמְאָרְרִים לְמָרִים וְצָבְתָה בִטְנָהּ` (במדבר ה:כז) – שבועה, מים בתוך הגוף, ובטן שמתמלאת או תופחת כסימן שהשבועה תפסה. ההבדל: שם האשה שותה את המים עצמם, והם בוחנים אותה; כאן המים בתוך פסל, והם רק מראים מה יקרה. |
| 11.5 | [divergence] | יחזקאל ד:א | `קַח לְךָ לְבֵנָה וְנָתַתָּה אוֹתָהּ לְפָנֶיךָ; וְחַקּוֹתָ עָלֶיהָ עִיר` (יחזקאל ד:א) – עיר קטנה ביד אדם, ומה שעושים בה מראה מה יעלה בגורל העיר. שם המצור נעשה בדגם כאות לשומעים; כאן האנשים הנשבעים רומסים אותו בעצמם. |
| 12.5 | [equivalent] | ישעיהו ו:יא | `עַד אֲשֶׁר אִם שָׁאוּ עָרִים מֵאֵין יוֹשֵׁב וּבָתִּים מֵאֵין אָדָם` (ישעיהו ו:יא) – הבית עומד, והאדם איננו. |
| 13.6 | [equivalent] | ירמיהו יט:יא | `כָּכָה אֶשְׁבֹּר אֶת הָעָם הַזֶּה וְאֶת הָעִיר הַזֹּאת כַּאֲשֶׁר יִשְׁבֹּר אֶת כְּלִי הַיּוֹצֵר` (ירמיהו יט:יא) – חפץ נשבר לעיני אנשים, ומי שמביא את הרעה "ישבור" באותו פועל. |
| 13.10 | [equivalent] | איוב לא:מ | `תַּחַת חִטָּה יֵצֵא חוֹחַ וְתַחַת-שְׂעֹרָה בָאְשָׁה` (איוב לא:מ) – גם שם קללה שהאדם מקבל על עצמו בשבועה, ובה שני מיני דגן ותחתיהם עשב רע, והשעורה בשניהם. |
| 14.6 | [divergence] | ישעיהו א:יח | `אִם יִהְיוּ חֲטָאֵיכֶם כַּשָּׁנִים כַּשֶּׁלֶג יַלְבִּינוּ` (ישעיהו א:יח) – האדום שאי אפשר להסיר, כמשל למה שדבק באדם. שם מובטח שגם הוא יתלבן; כאן מבקשים שלא ימוש. |
| 15.8 | [equivalent] | שמואל ב יד:ז | `וְכִבּוּ אֶת גַּחַלְתִּי אֲשֶׁר נִשְׁאָרָה` (שמואל ב יד:ז) – חיי המשפחה כאש, ומותו של הבן האחרון ככיבוי. |

### Translator, OS2 (2026-12-26; 34 clauses; the German was opened after all 34 lines were saved)
**Fixed strings:** `[ואחר כך]` for [EGIR-*a*]*nda=ma* 38, 44, 49 (58, 61 with EGIR-*an* or *=wa*); `כך תבלע האדמה מטה` 42, 48 (47 `בלעה האדמה מטה`); `שבועת הָאֵל … והחולי` 52, 61; `כמו ש… האלה / הזאת` as in OS1.
**New renderings:** *zuppari-* `לפיד` (SI, QV); *taganzipa-* `האדמה`; *pāš-* `בלע` (DG 38.7); *urki-* `עקבות`; *tekkušš-* `נראה`; ANA … *menaḫḫanda* (of pouring) `אל` (KS 3.8, alone: `מול`); *immiya-* mid. `התערב`; RAMĀNU `גוף` (the self that falls ill); *walḫanna-* `מחץ`; *anduriya-* `פנימי`; *daššeš-* `כבד` (of a stone; *daššu-* is `חזק` / `עז` elsewhere: a split by sense); *dapian* `כליל`.
**Where the line follows HPM's German** (said in the bullet): 15 `כליל`, 45 `ובתוך כך`, 54 `מבפנים`. **Where it does not:** 11 (HPM restores "destroy you"), 53 (HPM reads one clause; *nu=wa=šmaš* opens a new one), 56 (HPM *kinun* "now"), 58 (HPM "take the stone down"; we "hold down").
**Cruxes:** 53–57 as a whole; 55 *ūrtuš* (`…?`, HPM leaves it too); 56 *ki*[*n*]*u-*.
**Gate and name bugs:** the name row Dankuwa fires on *dankuwayaz* "from the dark" (15; it needs `\{uru\}`): `[היתר שם: דַּנְקוּוָה]`. The `ירא` gate bars `ייראו` "will be seen" (43): written `תהיינה נראות`, which also repeats 41. `verify` lists "nu kiššan memai" as a repeated line though OS2 50 is broken: no change.

## Parallels index (OS2)

| Line | Tag | Bible | Note |
|---|---|---|---|
| 41 | [equivalent] | שמואל ב יד:יד | `וְכַמַּיִם הַנִּגָּרִים אַרְצָה אֲשֶׁר לֹא יֵאָסֵפוּ` (שמואל ב יד:יד) – אותו משל – מים שנשפכו אל האדמה, ומה שאי אפשר להשיב – לסופו של אדם. |
| 46 | [equivalent] | דברים לב:יד | `וְדַם עֵנָב תִּשְׁתֶּה חָמֶר` (דברים לב:יד) – יין ודם, אותו דמיון, ובכיוון ההפוך: שם היין נקרא "דם" כשבח, כאן נאמר לאנשים שמה שנשפך לפניהם אינו יין אלא דמם. |
| 48 | [equivalent] | בראשית ד:יא; במדבר טז:לב | `אֲשֶׁר פָּצְתָה אֶת פִּיהָ לָקַחַת אֶת דְּמֵי אָחִיךָ מִיָּדֶךָ` (בראשית ד:יא) … `וַתִּפְתַּח הָאָרֶץ אֶת פִּיהָ וַתִּבְלַע אֹתָם` (במדבר טז:לב) – לאדמה פה, והיא שותה דם ובולעת אנשים. |
| 52 | [equivalent] | תהילים קט:יח | `וַתָּבֹא כַמַּיִם בְּקִרְבּוֹ; וְכַשֶּׁמֶן בְּעַצְמוֹתָיו` (תהילים קט:יח) – הקללה כנוזל שנכנס לגוף ואי אפשר עוד להפריד ביניהם. |
| 53 | [equivalent] | תהילים קכא:ו | `יוֹמָם הַשֶּׁמֶשׁ לֹא-יַכֶּכָּה; וְיָרֵחַ בַּלָּיְלָה` (תהילים קכא:ו) – הירח כמי שיכול להכות אדם. שם הבטחה שלא יכה; כאן משאלה שיכה. |
| 61 | [equivalent] | תהילים לח:ה | `כְּמַשָּׂא כָבֵד יִכְבְּדוּ מִמֶּנִּי` (תהילים לח:ה) – מה שהאדם עשה מורגש בגופו החולה כמשקל. |
