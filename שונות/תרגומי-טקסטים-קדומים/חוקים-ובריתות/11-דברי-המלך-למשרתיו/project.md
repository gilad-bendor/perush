# Project 11: the king's words to his servants (keys RD, KS)

Round 14 run 3 (2026-12-26). Read `../corpus.md`, `../renderings.md` §7, `../renderings--oaths-and-instructions.md`.

## Scope and base
- **RD**: a royal reprimand in Old Hittite, CTH 272 (KBo 22.1), 34 clauses. Base: HPM, section "Königserlässe" (German translation, no editor named on the page; CC BY-SA). §1′ too broken. HPM prints "the text breaks off" as a second clause 35: dropped by the tool.
- **KS**: to the servants of the palace, on the purity of the king, CTH 265, 59 lines. Our composite from TLHdig 0.3: lead IBoT 4.5+ (= KUB 13.3+), col. ii 7′ – iii 43′; KBo 50.282+ has a parallel of the story of Zuliya (its lines stand in the notes).
- No open modern translation of KS is on disk (Miller 2013 is ©: not used).

**The measured rule (every project of this run).** A text is taken when its best copy, or its copies together, keep two whole words in at least 60 % of their lines, over some 30 lines or more. Inside a taken text a paragraph is left out when fewer than half of its lines are readable (a line is readable when it keeps at least half as many whole words as an ordinary intact line of its text, or has no real gap). Script: the run's scratchpad; the omitted paragraphs stand in the head of each `composite-<KEY>.tsv` (or `OMIT` in `tools/hittite_tools.py`). The paragraph numbers count the tablet's own rulings and keep their gaps.

## Progress
- 2026-12-26: bases built and checked (`comp-check` 0 problems, `comp-score`), renderings fixed (`../renderings--oaths-and-instructions.md`).
- 2026-12-26: **complete (first draft)**: every line translated, reviewed after a blind reading (`review-<KEY>.md`), read once more as Hebrew alone (`review-last-reading.md`), built; `verify --strict` 0 problems.

## Key findings
- **RD lays down no rule.** The king asks and lists: who took what from whom, down to the cheeses and the leggings (9). One of his arguments is that before him both are servants: "you too are a tool, he too is a tool" (19).
- **"The blood of the poor man you do not seek" (RD 25)** has the verb and the object of Ps 9:13; there God seeks it, here officials owe it to the king. MÁŠ.DA writes the Akkadian word that Hebrew has as `מִסְכֵּן`.
- **RD 28–33**: from "you" (pl.) to "you" (sg.), in clauses of one or two words: the visit to the rich man's house, and the poor man's case left unexamined.
- **KS: the one who says "the king does not see us" is answered by the king's gods, who see** (1.3–1.4); the biblical speaker of the same words speaks of God (Ps 94:7).
- **The river decides (KS §§2, 8–9)**: clean or unclean, where there are no witnesses, as the water of Num 5; there the woman drinks, here the man goes to the river.
- **KS 3.7–3.13**: the act and the curse share one verb: the cup is poured out, and so the soul.

## Proposals

### Translator, RD (2026-12-26; 34 clauses; the German was opened after all 34 lines were saved)
**Fixed strings:** `נושאי הצידה שלו / שלכם` ({LÚ}*NAŠI ṢIDITI*) 9, 15, 17, 26, 36; `כך שמרתם / *קיימתם* את דבר אבי?` 5, 34; `"הנה,` (*kāšatta=wa*) 16, 23; the root `לחץ` (*tamašš-*) 3, 4, 17.
**New renderings:** LÚ {GIŠ}TUKUL `איש־הכלי` (HL1), TUKUL alone, as his standing, `כלי` (19); ŠŪT `האנשים של`; *gullakkuwa-* `*דבר מאוס*` (14; KS 8.7 too); *ḫazziya-* of a tablet `חרט`; *puššali-* `חותלות`; KABALLU `קַבַּלִּי` (HL2 176b.3); *ḫištani-* transliterated; EMṢU `קיבה` (PB 202); *piyanai-* `גמל` (HL1 253, NG 18.3); *ḫenkuwar* `שי`; *ēšḫar šanḫ-* `דרש דם`; *tarna-* `שילח`.
**Where the line follows HPM's German** (said in the bullet): 9 (Šarka is the master of the five carriers: ours had six names in a row), 15 `הלוא` (ours: "not"), 34 `*קיימתם*` (ours: "went round"). **Where it does not:** 7 (HPM "there will be no old age for you here"; we read "is there no old man here either", who can "say" it in 8), 13–14 (HPM past; the verbs are present), 25 (HPM paraphrases "his blood"), 26 (HPM "his" = the rich man's).
**Cruxes:** 4 *kattan*; 5 *paḫšanutten* (past or imperative); 14 *gullakkuwan*; 34 *arḫān*.
**Gate bugs:** the `דרש` licence knows only *šanḫ-*, and HPM writes *šanh-* at 25: `[היתר שער: דורשים]`.

## Parallels index (RD)

| Line | Tag | Bible | Note |
|---|---|---|---|
| 3 | [equivalent] | שמות כב:כ | `וְגֵר לֹא תוֹנֶה וְלֹא תִלְחָצֶנּוּ` (שמות כב:כ) – ללחוץ אדם חלש ממך, באותה תמונה של כובד גוף. שם הנלחץ הוא מי שבא מחוץ; כאן הוא בעל מלאכה או חייל שמחזיק אדמה מן המלך. |
| 7 | [equivalent] | דברים לב:ז; מלכים א יב:ו | `שְׁאַל אָבִיךָ וְיַגֵּדְךָ זְקֵנֶיךָ וְיֹאמְרוּ לָךְ` (דברים לב:ז) … `וַיִּוָּעַץ הַמֶּלֶךְ רְחַבְעָם אֶת הַזְּקֵנִים אֲשֶׁר הָיוּ עֹמְדִים אֶת פְּנֵי שְׁלֹמֹה אָבִיו` (מלכים א יב:ו) – אב וזקן, ומילה שהם שומרים: הזקן הוא הזיכרון של מי שלא היה שם. הפסוק השני – מלך חדש, זקני אביו, ולחץ על עובדים. |
| 19 | [equivalent] | איוב לא:טו | `הֲלֹא-בַבֶּטֶן עֹשֵׂנִי עָשָׂהוּ; וַיְכֻנֶנּוּ בָּרֶחֶם אֶחָד` (איוב לא:טו) – "גם אתה גם הוא" כטענה נגד מי שמתנשא על עבדו. אצל איוב השוויון בא מן היצירה; כאן מן השירות: שניהם כלים ביד המלך. |
| 25 | [equivalent] | תהילים ט:יג; קוהלת ט:טו | `כִּי-דֹרֵשׁ דָּמִים אוֹתָם זָכָר; לֹא-שָׁכַח צַעֲקַת עֲנָיִים` (תהילים ט:יג) … `אִישׁ מִסְכֵּן חָכָם` (קוהלת ט:טו) – "לדרוש דם" של עני, אותו צירוף. בתהילים אלוהים הוא הדורש; כאן זה חוב של פקידים, והמלך דורש אותו מהם. בפסוק השני [cognate]: הסימנים *MÁŠ.DA* כותבים את האכדית *muškēnu*, אחותה של המילה העברית. |
| 27 | [equivalent] | ויקרא יט:טו | `לֹא תִשָּׂא פְנֵי דָל וְלֹא תֶהְדַּר פְּנֵי גָדוֹל` (ויקרא יט:טו) – האיסור על מה שהמלך מאשים בו את נכבדיו. |
| 31 | [equivalent] | ישעיהו א:כג | `כֻּלּוֹ אֹהֵב שֹׁחַד וְרֹדֵף שַׁלְמֹנִים; יָתוֹם לֹא יִשְׁפֹּטוּ` (ישעיהו א:כג) – שרים שלוקחים מתנות, ובשל כך דינו של החלש אינו נשמע (33). |
| 32 | [equivalent] | שמואל ב יב:ד | `וַיַּחְמֹל לָקַחַת מִצֹּאנוֹ וּמִבְּקָרוֹ … וַיִּקַּח אֶת כִּבְשַׂת הָאִישׁ הָרָאשׁ` (שמואל ב יב:ד) – עשיר, אורח שאוכל בביתו, ולקיחה מן העני. במשל נתן העשיר הוא הלוקח; כאן – האורח. |
| 33 | [cognate] | ירמיהו ה:כח | `דִּין לֹא דָנוּ דִּין יָתוֹם וְיַצְלִיחוּ` (ירמיהו ה:כח) – *DĪNU* האכדי הוא "דין" העברי, והתלונה אחת: הדין של מי שאין לו כוח מונח ואיש אינו נוגע בו. |

### Translator, KS (2026-12-26; 59 lines)
**Fixed strings:** `מוות רע ייתנו` 2.6, 4.6, 7.3 (OS1 `ומוות רע יישא`); `ונוסף על כך: אתם, אשר X (אתם)` 4.1, 5.1, 8.1 (3.1 without "who"; IN's string, with a comma where the clause runs on); `של בית המבשל קְחוּ,` 4.3, 5.4; `ואילו אחר אַל תיקחו!` 4.4, 5.5; `ולאחר מכן / ייוודע (הדבר) –` 4.5–4.6, 7.1–7.2; `אני, המלך` (LUGAL-*uš* + 1st person) 2.5, 6.3, 8.4; `כה (אומר) X:` 8.7, 8.9; `בדבר המים הֱיוּ יראים!` 8.2 (IN F12); the pair `יטהר` / `ייטמא` 2.3–2.4, 8.10–8.11, 9.1; `שִׁפְכוּ` for the cup and for the soul 3.9, 3.13.
**New renderings:** *išḫizziya-* of the king's soul `*השתלט*` (HLPT 94 `ישתלט`; TLHdig "mächtig sein"); *parḫ-* `רדף`; *ḫapa-*, ÍD `נהר`; *maniyaḫḫ-* (to the river) `הפקיד`; *šešariya-*, *šešarul-* `סינן`, `מסננת`; *tetana-* (one) `שַׂעֲרָה`; ÁB×A `אגן`; *ḫarran wātar* `מים מקולקלים` (AS 102, QV D2.75); *tiyauwaš* GIGIR `מרכבות־העמידה`; *parā uwanza* `*המשגיח*`; the kitchen's offices in *-(a)la-* `איש־ה…(?)`, the base transliterated (*tawal* `תַּוַל`, *walḫi* `וַלְחִי` as in the rites); *taršipāla-* `איש־הַתַּרְשִׁיפָּה`; *aniya-* of craft `עשה`.
**Readings that differ from TLHdig:** 2.6 `ḫ[u]l-lu` is ḪUL-*lu* "evil" (TLHdig: a vegetable), as in the two other copies of the sentence.
**Cruxes:** 1.6 *kakkapa-* (transliterated as in HL2, PC; "rock partridge" in the note); 2.1, 8.6 *išḫizziya-*; 5.2 {LÚ}*tuppāš* (chest or tablet); 8.8 *parā uwanza* ("looking forth" or "having come out").
**Gates, names:** no bugs met.

## Parallels index (KS)

| Line | Tag | Bible | Note |
|---|---|---|---|
| 1.3 | [equivalent] | תהילים צד:ז; ישעיהו כט:טו | `וַיֹּאמְרוּ לֹא יִרְאֶה-יָּהּ; וְלֹא-יָבִין אֱלֹהֵי יַעֲקֹב` (תהילים צד:ז) … `וַיֹּאמְרוּ מִי רֹאֵנוּ וּמִי יֹדְעֵנוּ` (ישעיהו כט:טו) – אותו משפט בפי מי שעושה רע בסתר. בתהילים הוא נאמר על אלוהים; כאן על המלך, והאלים הם התשובה (1.4). |
| 1.7 | [equivalent] | שמואל א כו:כ | `כַּאֲשֶׁר יִרְדֹּף הַקֹּרֵא בֶּהָרִים` (שמואל א כו:כ) – אדם נרדף כעוף־סלע בהרים, שם המלך הוא הרודף; כאן – אלי המלך. |
| 2.3 | [divergence] | במדבר ה:כח | `וְאִם לֹא נִטְמְאָה הָאִשָּׁה וּטְהֹרָה הִוא` (במדבר ה:כח) – מים שמבחינים בין טהור לטמא במקום שאין עדים. שם האשה שותה את המים; כאן האיש יורד אל הנהר, והנהר מחליט. |
| 3.2 | [cognate] | בראשית מ:א | `מַשְׁקֵה מֶלֶךְ מִצְרַיִם וְהָאֹפֶה` (בראשית מ:א) – אותם שני משרתים של מלך, וגם שם הם נשפטים על חטא כלפיו; "משקה" ו"אופה" הם המילים האכדיות *šāqû* ו־*ēpû* שהסימנים כותבים. |
| 3.9 | [equivalent] | שמואל א ז:ו | `וַיִּשְׁאֲבוּ מַיִם וַיִּשְׁפְּכוּ לִפְנֵי יְהוָה` (שמואל א ז:ו) – מים שנשפכים לפני אל בשעה שמדברים על חטא. שם הפירוש לא נאמר; כאן הוא נאמר בפירוש: כך תישפך הנפש. |
| 3.12 | [equivalent] | תהילים כב:טו; שמואל א א:טו | `כַּמַּיִם נִשְׁפַּכְתִּי` (תהילים כב:טו) … `וָאֶשְׁפֹּךְ אֶת נַפְשִׁי לִפְנֵי יְהוָה` (שמואל א א:טו) – חיי האדם כמים שנשפכים ואין אוספים אותם. הפסוק השני [divergence]: אותן מילים, "לשפוך נפש" לפני אל, אבל שם זו תפילה, וכאן קללה. |
| 6.4 | [equivalent] | דברים יד:כא | `לַגֵּר אֲשֶׁר בִּשְׁעָרֶיךָ תִּתְּנֶנָּה וַאֲכָלָהּ אוֹ מָכֹר לְנָכְרִי` (דברים יד:כא) – אותו פתרון, ובאותו מבנה ("או"): מה שאינו טהור די למי שחייב בטוהרה אינו מושלך, אלא עובר למי שאינו חייב בה. |
