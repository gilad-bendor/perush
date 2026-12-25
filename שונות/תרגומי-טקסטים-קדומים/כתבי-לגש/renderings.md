# Shared renderings: the writings of Lagaš (the Gudea Cylinders A and B; since Round 13, §11: the statues, the Pre-Sargonic inscriptions, the hymns of justice)

Binding for every project of this folder (`corpus.md`). Echo tags follow guidelines §6.4: [cognate], [equivalent], [divergence], [absent]. Fixed by the corpus coordinator before the first run (2026-10-20), from the earlier Sumerian corpora and a survey of the whole text (ORACC lemma frequencies; a concordance of the key expressions in the transliteration). Translators add rows to the project's `renderings.md` and write proposals in `project.md`; the coordinator merges them here between runs (§9). **The translator of a formula's first occurrence may revise a pre-set rendering of §3, with the reason in `project.md`; after that it binds every copy.**

## 0. Inheritance
1. **The Sumerian renderings of the two earlier Sumerian corpora bind here as the default**, the most recent first: `../קינות-על-ערים/renderings.md` (all of it, including §9 merged from its five runs) and its project files; then `../סיפורי-הבריאה-המסופוטמיים/renderings.md` §5–§8 and the Sumerian project files there (2, 3, 4). Look a word up before fixing it: `python3 -I temple_tools.py grep all '<regex>'` searches the `>` lines of all of them; `../tools/sumerian_workbench.py conc` the ETCSL corpus.
2. **A Sumerian word takes the Hebrew of its Akkadian equivalent** (law corpus §6; lament corpus §0): *ensi* (dream-interpreter) = *šāʾiltu* = `שׁוֹאֶלֶת` (wisdom corpus *šāʾilu* `הַשּׁוֹאֵל`); *bur₂* (a dream) = *pašāru* = `פָּשַׁר`; *ĝiškim* = *ittu* = `אוֹת`; *ĝiš-ḫur* = *uṣurtu* = `צוּרָה`; *um-mi-a* = *ummânu* = `אֻמָּן`; *erin* = *erēnu* = `אֶרֶז`; *udug sag₉* / *lamma* = *šēdu* / *lamassu* = `רוּחַ־מָגֵן` / `אֵלַת־מָגֵן`; *nu-siki* / *nu-mu-su* = *ekūtu* / *almattu* = `יָתוֹם` / `אַלְמָנָה`; *ibila* = *aplu* = `יוֹרֵשׁ`.
3. **Open cross-corpus choices followed as the most recent corpus has them (flagged; settled 2026-10-21, §9.8 – Inana `אִינַנָּה`, *me* `הַ־מֶה`, *mušen* `צִפּוֹר` as here):** Inana = `אִינַנָּה` ★ (lament and creation corpora; the law corpus writes `אִינַאנָּה`); *me* = `הַ־מֶה` ★ (lament and creation; the flood corpus has `הַכֹּחוֹת הַנִּשְׂגָּבִים`); Nisaba = `נִיסַבָּה` (EWO; the Song of the Hoe `נִיסָבָּה`); *mušen* = `צִפּוֹר`.
4. **Recorded deviations from the earlier corpora:** *šudu₃* "prayer, blessing" (Akk. *ikribu*, from *karābu* "pray, bless") = `בְּרָכָה`, *šudu₃ … ša₄* = `בֵּרֵךְ` – EWO 293 has `תפילה`, but the lament corpus fixed *sizkur₂* = `תְּפִלָּה`, the cylinders have both words side by side (A ii 9 / ii 21), and creation §6.5 licenses `ברך` by *šud₃* (2026-10-21: the other corpora follow this one, §9.8); and *lugal* of a slave's owner = `אָדוֹן` (elsewhere *lugal* = `מֶלֶךְ`).

## 1. Names
Vocalized at the first occurrence in each annotated file; afterwards plain spelling, **except ★, vocalized at every occurrence** (they read as Hebrew words unvocalized; `temple_tools.py verify` checks those it can).

| Sumerian (ETCSL) | Hebrew | Notes |
|---|---|---|
| Gudea (*gu₃-de₂-a*) | גּוּדֵאָה | "The called one" (*gu₃ de₂* "call"): the name is itself a statement about his election; first-occurrence note. |
| Ninĝirsu (*{d}nin-ĝir₂-su*); *en {d}nin-ĝir₂-su* | נִינְגִּירְסוּ; הָאָדוֹן נִינְגִּירְסוּ | "Lord of Ĝirsu". Warrior son of Enlil; = Ninurta in later tradition. |
| E-ninnu (*e₂-ninnu*); *e₂-ninnu anzud₂{mušen} babbar₂* | אֵנִינּוּ; אֵנִינּוּ־אַנְזוּד־הַלָּבָן | "House Fifty" (fifty = Enlil's number and Ninĝirsu's "fifty *me*", A x 2); never translated in the line. |
| Anzud (*anzud₂{mušen}*) | אַנְזוּד | The lion-headed eagle, Ninĝirsu's emblem; Akk. Anzû (`אַנְזוּ` in the Akkadian corpora): note. |
| Lagaš; Ĝirsu; Niĝin; Sirara; Gu-edina; Gu-ĝišbara; Iri-kug; Eridug; Nibru; Keš ★; Aratta | לַגַשׁ; גִּירְסוּ; נִיגִין; סִירָרָה; גּוּ־אֵדִינָה; גּוּ־גִּישְׁבַּרָה; אִירִי־כּוּג; אֶרִידוּ; נִיפּוּר; ★ כֵּשׁ; אָרַטָּה | Lagaš is the state, Ĝirsu its capital (Tello), Niĝin Nanše's city; Gu-edina "the edge of the plain" (*edin* ≠ `עֵדֶן`). |
| Sumer ★ (*ki-en-gi*); Elam; Susa (*šušin*); Magan ★; Meluḫḫa; Madga; Kimaš; Tigris; Euphrates | ★ שׁוּמֶר; עֵילָם; שׁוּשַׁן; ★ מָגָן; מֶלוּחָה; מַדְגָּה; כִּימַשׁ; חִדֶּקֶל; פְּרָת | Susa takes the biblical form (`בְּשׁוּשַׁן הַבִּירָה`, נחמיה א:א; guidelines §6.4): note. Magan (Oman) unvocalized = "shield"; Meluḫḫa = the Indus valley. |
| Temples and places in Ĝirsu: Bagara, E-bagara; Ubšu-ukkina; Šu-galam; Tiraš; E-ḫuš; E-babbar; Ĝir-nun; Kan-sura; E-uruga; E-tar-sirsir; E-mi; E-duga; E-engura; Ekur | בַּגַרָה, אֵבַּגַרָה; אוּבְּשׁוּאוּכִּינָּה; שׁוּגַלָּם; טִירַשׁ; אֵחוּשׁ; אֵבַּבַּר; גִּירְנוּן; כַּנְסוּרָה; אֵאוּרוּגָה; אֵתַרְסִירְסִיר; אֵמִי; אֵדוּגָה; אֵאֶנְגּוּרָה; אֵכּוּר | Transliterated, the meaning in a note at the first occurrence (Šu-galam "the raised hand", Ubšu-ukkina "the assembly court", E-babbar "the white house", Ĝir-nun "the princely path"). Tiraš with ט, not `תירש` (≈ `תירוש` "must"). |
| Gods: An ★; Enlil; Enki; Ninḫursaĝa; Nintur; Ninmaḫ; Utu ★; Nanna; Suen; Inana ★; Iškur; Ištaran; the Anuna | ★ אַן; אֶנְלִיל; אֶנְקִי; נִין־חֻרְסַגָּה; נִינְתּוּר; נִינְמַח; ★ אוּתוּ; נַנָּה; סוּאֵן; ★ אִינַנָּה; אִישְׁכּוּר; אִשְׁתָּרַן; הָאֲנוּנָּה | As the lament and creation corpora. Utu never `שֶׁמֶשׁ`; *ud* "daylight, sun" = `יוֹם` / `אוֹר הַיּוֹם` by context (the apparatus says when *ud* may be the god). |
| Lagaš's gods: Nanše; Ĝatumdug; Bau ★ (*{d}ba-ba₆*, ETCSL Bau); Nisaba; Nindub; Ninĝišzida; Lugal-kurdub; Ig-alim; Šul-šaga; Ninzaga; Ninsikila; Ninsumun; Gilgameš | נַנְשֶׁה; גַּתוּמְדוּג; ★ בָּאוּ; נִיסַבָּה; נִינְדוּבּ; נִינְגִּישְׁזִידָה; לוּגַל־קוּרְדוּבּ; אִיג־אַלִים; שׁוּל־שַׁגָּה; נִין־זַגָּה; נִין־סִיקִּילָה; נִינְסוּן; גִּלְגָּמֶשׁ | Ninsumun = Gilgameš's mother (`נִינְסוּן` in the Gilgameš corpus): note. The lesser gods of Cyl. B (the household staff, Bau's seven daughters) are transliterated with hyphens where the elements matter, the meaning in a note; the first translator to meet each fixes it in the project `renderings.md`. |
| Named objects: Šar-ur ★; Šar-gaz; Ušumgal-kalama; Lugal-kurdub (the standard); Piriĝ-kaše-pada | ★ שַׁר־אוּר; שַׁר־גַּז; אוּשׁוּמְגַּל־כַּלַמָּה; לוּגַל־קוּרְדוּבּ; פִּירִיג־כַּשֶׁה־פָּדָה | Šar-ur "smiter of myriads" (the weapon; `אור` = "light": always vocalized); Ušumgal-kalama "dragon of the Land" (the *balaĝ*); Piriĝ-kaše-pada "lion chosen for the race" (the donkey stallion). |
| Kings: Lugal-kisalsi | לוּגַל־כִּיסַלְסִי | |

## 2. Grammar (inherited)
Narrative marû = participle; ḫamṭu = past; *ḫe₂-* + marû = wish / jussive, *ḫe₂-* + ḫamṭu in narrative or report = `אָכֵן` (affirmative; lament §9.1); *ga-* = cohortative (`אֶבְנֶה`); *u₃-* = "when, after" (`כְּשֶׁ־`, `אַחֲרֵי שֶׁ־`); *nu-* = `לֹא`; *na-* + marû = `אַל`; non-finite *-a* = relative clause; copula *-am₃* = nominal sentence; *-gin₇* = `כְּ־`; *-da-* comitative = `עִם`; reduplication (*pad₃-pad₃*, *ĝa₂-ĝa₂*) = plurality or iteration, shown by a participle or a doubled verb (never `שוב ושוב`). Gender: Sumerian has none; a god is masculine or feminine by the god; the house (*e₂*) is masculine (`הַבַּיִת`).

## 3. Formulas and key phrases (pre-set; revisable at the first occurrence, then binding; checked where `temple_tools.py` FORMULAS has a pattern)
| Sumerian | Hebrew | Tag / notes |
|---|---|---|
| *e₂*; *e₂-a-ni* "his house"; *e₂ du₃* "build a house"; *e₂ du₃-a* | `בַּיִת`; `בֵּיתוֹ`; `בָּנָה בַּיִת`; `הַבַּיִת הַבָּנוּי` | **The temple is "the house"** throughout, as in Hebrew (`בֵּית יְהוָה`). *du₃* = `בָּנָה` always (an upright stela or a door frame set up: `הֵקִים`, noted) [equivalent ↔ `הַאַתָּה תִּבְנֶה לִּי בַיִת לְשִׁבְתִּי` (שמואל ב ז:ה); `הוּא יִבְנֶה בַּיִת לִשְׁמִי` (שמואל ב ז:יג); `וּבָנָה אֶת הֵיכַל יְהוָה` (זכריה ו:יב)]. |
| *eš₃*; *e₂-gal*; *barag*; *kisal*; *gu-za* | `מִקְדָּשׁ`; `הֵיכָל` [cognate]; `דּוּכָן`; `חָצֵר`; `כִּסֵּא` [cognate] | `מקדש` only for *eš₃* and `היכל` only for *e₂-gal* (checked) [equivalent ↔ `וְעָשׂוּ לִי מִקְדָּשׁ וְשָׁכַנְתִּי בְּתוֹכָם` (שמות כה:ח)]. *kisal* ↔ `חֲצַר הַמִּשְׁכָּן` (שמות כז:ט) [equivalent]. |
| *maš-ĝi₆* "night vision"; *ma-mu(d)* "dream"; *u₃* "sleep"; *ki-nu₂* "bed"; *nu₂* "lie down" | `חִזְיוֹן לַיְלָה` (lament §9.4); `חֲלוֹם`; `שֵׁנָה`; `מִשְׁכָּב`; `שָׁכַב` | `חזיון` only beside *maš-ĝi₆*, `חלום` only beside *ma-mu(d)* (checked) [equivalent ↔ `בַּחֲלוֹם חֶזְיוֹן לַיְלָה בִּנְפֹל תַּרְדֵּמָה עַל-אֲנָשִׁים` (איוב לג:טו); `נִרְאָה יְהוָה אֶל שְׁלֹמֹה בַּחֲלוֹם הַלָּיְלָה` (מלכים א ג:ה)]. The incubation (Gudea lies down in a sanctuary to receive a dream, A ii 24; xx 7–8) ↔ `וַיִּשְׁכַּב בַּמָּקוֹם הַהוּא` (בראשית כח:יא). |
| *bur₂* (a dream) "loosen, interpret"; *ensi* / *ensi₃* "dream-interpreter"; *šag₄-bi pad₃* "reveal its heart" | `פָּשַׁר` (`אֶפְשֹׁר לְךָ`, plene `אפשור`); `שׁוֹאֶלֶת` (*ensi diĝir-re-ne* `שׁוֹאֶלֶת הָאֵלִים`); `אֶת לִבּוֹ גִּלָּה` | `פשר` only beside *bur₂* [cognate via Akk. *pašāru* ↔ Aram. `וּפִשְׁרָא נְחַוֵּא` (דניאל ב:ד), `פֵּשֶׁר דָּבָר` (קהלת ח:א); equivalent ↔ `וּפֹתֵר אֵין אֹתוֹ` (בראשית מ:ח)]. **`פתר` is never used** (it would manufacture Gen 40–41: tag it in the apparatus). *ensi* = Akk. *šāʾiltu* "(female) inquirer": the first note says she is the one who interprets dreams. |
| *ĝiš-ḫur* "plan, design"; *dub*; *dub mul an dug₃-ga*; *dub za-gin₃* | `צוּרָה` (creation §6.2; `צוּרַת הַבַּיִת`); `לוּחַ`; `לוּחַ כּוֹכְבֵי הַשָּׁמַיִם הַטּוֹבִים`?; `לוּחַ סַפִּיר` | `צורה` only beside *ĝiš-ḫur* (checked) [equivalent ↔ `צוּרַת הַבַּיִת וּתְכוּנָתוֹ … וְכָל צוּרֹתָו … הוֹדַע אוֹתָם וּכְתֹב לְעֵינֵיהֶם` (יחזקאל מג:יא); `כְּכֹל אֲשֶׁר אֲנִי מַרְאֶה אוֹתְךָ אֵת תַּבְנִית הַמִּשְׁכָּן` (שמות כה:ט); `הַכֹּל בִּכְתָב מִיַּד יְהוָה עָלַי הִשְׂכִּיל` (דברי הימים א כח:יט)]. **`תַּבְנִית` is never used** (Akk. *tamšīlu* only). *za-gin₃* = `סַפִּיר` (creation §7) [equivalent ↔ `וְתַחַת רַגְלָיו כְּמַעֲשֵׂה לִבְנַת הַסַּפִּיר` (שמות כד:י)]. |
| *šeg₁₂* "brick"; *šeg₁₂ nam tar-ra* "the fated brick"; *u₃-šub* "brick mould"; *dusu* "carrying basket"; *im* "clay"; *temen* "foundation (peg, platform)"; *ki-ĝal₂* "foundations" | `לְבֵנָה`; `הַלְּבֵנָה שֶׁגּוֹרָלָהּ נִגְזַר`; `מַלְבֵּן` [equivalent]; `סַל`; `טִיט`; `מַסָּד` (EWO); `יְסוֹדוֹת` | `לבנה` only beside *šeg₁₂* (note: `לְבֵנָה` also "moon" in Modern Hebrew: the moon is *itud* = `יָרֵחַ`); `מלבן` only beside *u₃-šub*; `טיט` only beside *im*; `יסוד` only beside *ki-ĝal₂* / *uš* (checked) [equivalent ↔ `הַחֲזִיקִי מַלְבֵּן` (נחום ג:יד); `בְּחֹמֶר וּבִלְבֵנִים` (שמות א:יד); `כַּפָּיו מִדּוּד תַּעֲבֹרְנָה` (תהלים פא:ז); `וְתֹכֶן לְבֵנִים תִּתֵּנוּ` (שמות ה:יח)]. The brick-mould ritual (A xviii–xix) is the counterpart of Exod 1 and 5 in reverse: brickmaking as the ruler's sacred act, not as slavery – a [divergence] the parallels index should name. |
| *ĝiškim* "sign, omen"; *maš₂ šu ĝid₂* "perform extispicy" (lit. "stretch the hand to a kid"); *maš₂-a-ni i₃-sag₉* "his kid was favourable"; *eš-bar* "oracular decision"; *inim-ĝar* "(chance) oracular utterance" | `אוֹת` **(always vocalized: `אוֹתִי` "my sign" vs `אותי` "me")**; `אֶל גְּדִי פָּשַׁט יָד` (creation §5.2 *šu gid₂* = `פָּשַׁט יָד`; the note explains extispicy); `גְּדִיוֹ נָאֶה`; `הַכְרָעָה`; `קוֹל־דָּבָר`? (first translator) | *ĝiškim* = Akk. *ittu* ~ `אוֹת` [cognate via the Akkadian] ↔ `וְעָשִׂיתָ לִּי אוֹת שָׁאַתָּה מְדַבֵּר עִמִּי` (שופטים ו:יז); `מָה אוֹת כִּי יִרְפָּא יְהוָה לִי` (מלכים ב כ:ח). Extispicy has **no** biblical counterpart that Israel practised: [absent] (cf. `רָאָה בַּכָּבֵד`, יחזקאל כא:כו – the king of Babylon). |
| *gu₃-de₂-a … sizkur₂ ra₂-zu*; *šudu₃ … ša₄*; *kiri₃ šu ĝal₂* | `תְּפִלָּה וְתַחֲנוּן` (lament §9.3); `בֵּרֵךְ` (noun `בְּרָכָה`; §0.4); `הִשְׁתַּחֲוָה` | [equivalent ↔ `וַיְבָרֶךְ דָּוִיד אֶת יְהוָה לְעֵינֵי כָּל הַקָּהָל` (דברי הימים א כט:י); `אֶל תְּפִלַּת עַבְדְּךָ וְאֶל תְּחִנָּתוֹ` (מלכים א ח:כח)]. |
| *ninda ĝiš bi₂-tag a sed₆ i₃-de₂* (A ii 8, ii 26, iv 6 …) | (first translator) | An offering formula: bread offered, cold water poured. Fix once, then identical. |
| *gal mu-zu gal i₃-ga-tum₂-mu* (A vii 10, xii 20, B ii 8 …) | `גְּדוֹלוֹת הוּא יוֹדֵעַ, וּגְדוֹלוֹת גַּם מוֹבִיל.` (pre-set) | *tum₂* = `הוֹבִיל` (creation §8). The refrain of the ruler's wisdom: "he knows great things and also carries great things through". [equivalent ↔ `וָאֲמַלֵּא אֹתוֹ רוּחַ אֱלֹהִים בְּחָכְמָה וּבִתְבוּנָה וּבְדַעַת וּבְכָל מְלָאכָה` (שמות לא:ג), of Bezalel]. |
| *sipad zid* | `הָרוֹעֶה הַנֶּאֱמָן` | *zid* of a person = `נֶאֱמָן` (lament §9.1) [equivalent ↔ `הָאֹמֵר לְכוֹרֶשׁ רֹעִי … וְלֵאמֹר לִירוּשָׁלִַם תִּבָּנֶה וְהֵיכָל תִּוָּסֵד` (ישעיהו מד:כח); `אַתָּה תִרְעֶה אֶת עַמִּי אֶת יִשְׂרָאֵל` (שמואל ב ה:ב)]. |
| *ensi₂*; *lugal*; *en*; *ur-saĝ*; *nin* | `מוֹשֵׁל`; `מֶלֶךְ` (Gudea's "master" Ninĝirsu is `מַלְכּוֹ`: the god is the king, the man only the governor – note at first occurrence; of a slave's owner `אָדוֹן`, §0.4); `אָדוֹן`; `גִּבּוֹר`; `גְּבִירָה` | [divergence ↔ `לֹא אֶמְשֹׁל אֲנִי בָּכֶם … יְהוָה יִמְשֹׁל בָּכֶם` (שופטים ח:כג)]. |
| *diĝir-ĝu₁₀*, *diĝir-ra-ni*, *diĝir-zu* (personal god); *udug sag₉*; *lamma sag₉* | `אֵלִי` ★ / `אֵלוֹ` / `אֵלְךָ`; `רוּחַ־הַמָּגֵן הַנָּאָה`; `אֵלַת־הַמָּגֵן הַנָּאָה` | Wisdom corpus (*ilu* "my god", *šēdu*, *lamassu*). [equivalent ↔ `הִנֵּה אָנֹכִי שֹׁלֵחַ מַלְאָךְ לְפָנֶיךָ לִשְׁמָרְךָ בַּדָּרֶךְ` (שמות כג:כ); `הוּא יִשְׁלַח מַלְאָכוֹ לְפָנֶיךָ` (בראשית כד:ז)]; `מַלְאָךְ` reserved. |
| *ama* … *a-a* (A iii 6–7: *ama nu-tuku-me ama-ĝu₁₀ za-e-me-en / a nu-tuku-me a-ĝu₁₀ za-e-me-en*) | `לִי, שֶׁאֵין לִי אֵם – אִמִּי אַתְּ; לִי, שֶׁאֵין לִי אָב – אָבִי אַתְּ` (first translator fixes) | [equivalent ↔ `כִּי אָבִי וְאִמִּי עֲזָבוּנִי וַיהוָה יַאַסְפֵנִי` (תהלים כז:י); `כִּי אַתָּה אָבִינוּ כִּי אַבְרָהָם לֹא יְדָעָנוּ` (ישעיהו סג:טז)]. |
| *lu₂ dili-gin₇*; *dumu ama dili-a-gin₇* | `כְּאִישׁ אֶחָד`; `כִּבְנֵי אֵם אַחַת` | [equivalent ↔ `וַיֵּאָסְפוּ הָעָם כְּאִישׁ אֶחָד אֶל יְרוּשָׁלִָם` (עזרא ג:א); `וַיָּבֹאוּ כָּל אִישׁ אֲשֶׁר נְשָׂאוֹ לִבּוֹ` (שמות לה:כא) – the willing hearts, [divergence]: here the ruler commands]. |
| *kug*; *sikil*; *šu-luḫ*; *iri kug* (verb) "purify the city"; *izi … la₂* | `טָהוֹר` / `טִהֵר`; `זַךְ`; `טָהֳרָה`; `אֶת הָעִיר טִהֵר`; by sense | **Never the root קדש** (*kug* = Akk. *ellu* "pure"): the Bible's `קֹדֶשׁ` appears only in the apparatus [equivalent ↔ `וַיְטַהֲרוּ אֶת הָעָם וְאֶת הַשְּׁעָרִים וְאֶת הַחוֹמָה` (נחמיה יב:ל); `וְקִדַּשְׁתָּם הַיּוֹם וּמָחָר` (שמות יט:י)]. |
| *me*; *me gal*; *ĝarza₂* | `הַ־מֶה` ★; `הַ־מֶה הַגְּדוֹלִים`; `פֻּלְחָן` | §0.3. |
| *me-lem₄*; *ni₂*; *ni₂ gal*; *ni₂ me-lem₄*; *ḫuš* | `זֹהַר`; `אֵימָה`; `אֵימָה גְּדוֹלָה`; `אֵימָה וָזֹהַר`; `זוֹעֵף` / `נוֹרָא` | **`כָּבוֹד` (any form) and `שְׁכִינָה` are reserved** (never in a `>` line): the god's entry into his house (B iv–v) is the counterpart of `וּכְבוֹד יְהוָה מָלֵא אֶת הַמִּשְׁכָּן` (שמות מ:לד), `כִּי מָלֵא כְבוֹד יְהוָה אֶת בֵּית יְהוָה` (מלכים א ח:יא), `וְהִנֵּה כְּבוֹד אֱלֹהֵי יִשְׂרָאֵל בָּא מִדֶּרֶךְ הַקָּדִים` (יחזקאל מג:ב): name the Sumerian words (*me-lem₄*, *ni₂*, *ku₄* "enter") in the apparatus. |
| *an ki*; *an-ne₂ us₂*; *saĝ an-še₃ il₂*; *an ki-bi-da* | `שָׁמַיִם וָאָרֶץ`; `מַגִּיעַ לַשָּׁמַיִם`; `רֹאשׁ לַשָּׁמַיִם נָשָׂא`; `בֵּין שָׁמַיִם לָאָרֶץ` (by the Sumerian) | [equivalent ↔ `וּמִגְדָּל וְרֹאשׁוֹ בַשָּׁמַיִם` (בראשית יא:ד); `סֻלָּם מֻצָּב אַרְצָה וְרֹאשׁוֹ מַגִּיעַ הַשָּׁמָיְמָה` (בראשית כח:יב)]. *us₂* otherwise by sense (creation `דָּבַק` "adjoin, cling"). |
| *nam tar*; *nam dug₃ tar* | `גָּזַר גּוֹרָל`; `גָּזַר גּוֹרָל טוֹב` | Creation §6.2; **never `בֵּרַךְ`** for *nam tar* (B xxi–xxiv: the god "decrees a good fate" for the brickwork where the Bible has Solomon's blessing, `וַיְבָרֶךְ אֵת כָּל קְהַל יִשְׂרָאֵל` (מלכים א ח:יד) [divergence]). |
| *a₂ aĝ₂*; *inim*; *dug₄*; *inim … ĝiš tuku* "hear" | `צִוָּה`; `דָּבָר`; `אָמַר`; `שָׁמַע` | "He built the house as he had been told" (A xxiv) [equivalent ↔ `כְּכֹל אֲשֶׁר צִוָּה יְהוָה אֶת מֹשֶׁה כֵּן עָשׂוּ` (שמות לט:לב)]: render the Sumerian literally, tag it. |
| *ud 7*; *ezen*; *iti*; *mu* (year); *ud-sakar* "new moon" | `שִׁבְעָה יָמִים`; `חַג`; `חֹדֶשׁ` / `יֶרַח` (by sense); `שָׁנָה`; `הַמּוֹלָד`? | [equivalent ↔ `וַיַּעַשׂ שְׁלֹמֹה בָעֵת הַהִיא אֶת הֶחָג … שִׁבְעַת יָמִים וְשִׁבְעַת יָמִים` (מלכים א ח:סה); `כִּי שִׁבְעַת יָמִים יְמַלֵּא אֶת יֶדְכֶם` (ויקרא ח:לג)]. `שַׁבָּת`, `שַׁבָּתוֹן`, `יוֹבֵל`, `דְּרוֹר` reserved (the cylinders have none of these words). |
| The equality of the festival: *geme₂ nin-a-ni mu-da-sa₂*; *arad₂ lugal-e zag mu-da-gub*; *ama … dumu*; *nu-siki lu₂ niĝ₂-tuku-ra nu-mu-na-ĝar*; *nu-mu-su lu₂ a₂-tuku-ra nu-na-ĝar*; *e₂ ibila nu-tuku … dumu-munus … ibila* | `הָאָמָה – לִגְבִרְתָּהּ הִשְׁתַּוְּתָה`?; `הָעֶבֶד – לְצַד אֲדוֹנָיו עָמַד`; `אֵם … בֵּן`; **`אֶת הַיָּתוֹם לֶעָשִׁיר לֹא שָׂם`; `אֶת הָאַלְמָנָה לְבַעַל הַכֹּחַ לֹא שָׂם`** (fixed: the Ur-Namma prologue, law corpus project 6, 162–164); `יוֹרֵשׁ`, `יְרֻשָּׁה` | [equivalent ↔ `וְשָׂמַחְתָּ … אַתָּה וּבִנְךָ וּבִתֶּךָ וְעַבְדְּךָ וַאֲמָתֶךָ … וְהַיָּתוֹם וְהָאַלְמָנָה` (דברים טז:יא, יד); `לְמַעַן יָנוּחַ עַבְדְּךָ וַאֲמָתְךָ כָּמוֹךָ` (דברים ה:יג); `אִישׁ כִּי יָמוּת וּבֵן אֵין לוֹ וְהַעֲבַרְתֶּם אֶת נַחֲלָתוֹ לְבִתּוֹ` (במדבר כז:ח)]. *geme₂* = `אָמָה` (vocalized: `אמה` "cubit"), *arad₂* = `עֶבֶד` (law corpus; `עבד` licensed by *arad₂*). |
| *niĝ₂-si-sa₂*; *niĝ₂-erim₂*; *niĝ₂-gen₆-na* | `מֵישָׁרִים`; `רֶשַׁע`; `נְכוֹנָה`? | Law corpus (UN prologue); [equivalent ↔ `מֵישָׁרִים תִּשְׁפְּטוּ בְּנֵי אָדָם` (תהלים נח:ב)]. |
| *ḫe₂-ĝal₂*; *nam-til₃*; *zi*; *ud su₃* "long days" | `שֶׁפַע`; `חַיִּים`; `חַיִּים` / `נֶפֶשׁ`; `אֹרֶךְ יָמִים` | [equivalent ↔ `וְהַאֲרַכְתִּי אֶת יָמֶיךָ` (מלכים א ג:יד)]. |
| *erin*; *šu-ur₂-men*; *za-ba-lum*; *taškarin*; *ḫa-lu-ub₂*; *mes*; *esi* | `אֶרֶז` [cognate via Akk. *erēnu*]; `שׁוּרְבִּין` (§9.8; was `שׁוּרְמֵן`, §9.2; *li* = `בְּרוֹשׁ`); `עַרְעָר`; `תְּאַשּׁוּר` (Agade); others transliterated with a note | `ארז` only beside *erin* (checked) [equivalent ↔ `וְעַתָּה צַוֵּה וְיִכְרְתוּ לִי אֲרָזִים מִן הַלְּבָנוֹן` (מלכים א ה:כ); `אֲנִי אֶעֱשֶׂה אֶת כָּל חֶפְצְךָ בַּעֲצֵי אֲרָזִים וּבַעֲצֵי בְרוֹשִׁים` (מלכים א ה:כב); `וַאֲנִי אֲשִׂימֵם דֹּבְרוֹת בַּיָּם` (מלכים א ה:כג); `כְּבוֹד הַלְּבָנוֹן אֵלַיִךְ יָבוֹא בְּרוֹשׁ תִּדְהָר וּתְאַשּׁוּר יַחְדָּו לְפָאֵר מְקוֹם מִקְדָּשִׁי` (ישעיהו ס:יג)]. **The cylinders do not name Lebanon or the Amanus**: *kur {ĝiš}erin-na* is "the mountain of cedar" (`הַר הָאֶרֶז`) – the literature's "Amanus" is an identification, not the text. |
| *um-mi-a*; *gal-zu*; *tibira*; *simug*; *zadim*; *ĝeštug₂*; *ĝeštug₂ daĝal*; *nam-kug-zu* | `אֻמָּן` [cognate via Akk. *ummânu*; vocalized `אֻמָּן` since the 2026-10-30 harmonization, was `אָמָּן`: Song 7:2 keeps its own `אָמָּן` as quoted]; `בָּקִי`; `צוֹרֵף` (EWO); `נַפָּח`; `סַתָּת`?; `בִּינָה`; `רְחַב הַבִּינָה` (creation §5.2); `חָכְמָה` | `אמן` only beside *um-mi-a* (checked) [cognate ↔ `וָאֶהְיֶה אֶצְלוֹ אָמוֹן` (משלי ח:ל); `מַעֲשֵׂה יְדֵי אָמָּן` (שיר השירים ז:ב); equivalent ↔ `וַיְמַלֵּא אֹתוֹ רוּחַ אֱלֹהִים בְּחָכְמָה בִּתְבוּנָה וּבְדַעַת` (שמות לה:לא); `וַיִּתֵּן אֱלֹהִים חָכְמָה לִשְׁלֹמֹה וּתְבוּנָה הַרְבֵּה מְאֹד וְרֹחַב לֵב` (מלכים א ה:ט)]. `חֲכַם לֵב` is reserved. |
| *kiĝ₂*; *dul*/*dun*; *ĝiš-ĝar* "corvée"? | `עֲבוֹדָה` (creation §5.2; `עבד` only beside *kiĝ₂*, *arad₂*) | **`מְלָאכָה` is never used** (the Tabernacle's word, `וַיְכַל מֹשֶׁה אֶת הַמְּלָאכָה`, שמות מ:לג; the open split *šipru* `מלאכה`/`פעל` stays in the Akkadian corpora): tag it in the apparatus. |
| *til* "be complete"; *šu … du₇* "complete, perfect"; *du₇* (adj.) | `כָּלָה` / `כִּלָּה`; `הִשְׁלִים`; `שָׁלֵם` | [equivalent ↔ `וַתֵּכֶל כָּל עֲבֹדַת מִשְׁכַּן אֹהֶל מוֹעֵד` (שמות לט:לב); `וַיְהִי כְּכַלּוֹת שְׁלֹמֹה לִבְנוֹת אֶת בֵּית יְהוָה` (מלכים א ט:א)]. *du₇* of an animal "perfect" = `שָׁלֵם`; **`תָּמִים` reserved** (↔ `תָּמִים יִהְיֶה לְרָצוֹן`, ויקרא כב:כא). |
| *nidba*; *sa₂-dug₄*; *kiĝ₂-sig₁₇* (evening meal); *udu niga*; *šim erin* "cedar resin"; *ir-sim* "scent" | `קָרְבָּן`; `מִנְחָה קְבוּעָה`; `סְעוּדַת הָעֶרֶב`; `כֶּבֶשׂ מְפֻטָּם`; `שְׂרַף אֶרֶז`; `רֵיחַ` | `נִיחוֹחַ`, `קְטֹרֶת`, `עוֹלָה` (the offering), `מִזְבֵּחַ` reserved [equivalent ↔ `וַיָּרַח יְהוָה אֶת רֵיחַ הַנִּיחֹחַ` (בראשית ח:כא)]. |
| *ku₄* "enter" (the god into his house); *e₂-a ku₄-ra* | `נִכְנַס`; `בְּבוֹאוֹ אֶל הַבַּיִת`? | B iv–v [equivalent ↔ `וַיְהִי בְּצֵאת הַכֹּהֲנִים מִן הַקֹּדֶשׁ וְהֶעָנָן מָלֵא אֶת בֵּית יְהוָה` (מלכים א ח:י)]. |
| *na-du₃-a* "stela" | `מַצֵּבָה` | `מצבה` only beside it (checked) [equivalent ↔ `וְהָאֶבֶן הַזֹּאת אֲשֶׁר שַׂמְתִּי מַצֵּבָה יִהְיֶה בֵּית אֱלֹהִים` (בראשית כח:כב)]. Naming a stela: *mu-bi … sa₄* = `קָרָא שְׁמָהּ` (creation: `קָרָא` reserved for naming) [equivalent ↔ `וַיִּקְרָא אֶת שֵׁם הַמָּקוֹם הַהוּא בֵּית אֵל` (בראשית כח:יט)]. |
| *a-ma-ru*; *a-ĝi₆*; *ud* (storm) | `מַבּוּל`; `גַּל`; `סְעָרָה` | Lament corpus. |
| *kur*; *ḫur-saĝ*; *kur-kur*; *kalam*; *ki-bal* "rebel land" | `הָר` (highland); `הָר`; `הָאֲרָצוֹת`; `הָאָרֶץ`; `אֶרֶץ הַמֶּרִי` | Lament corpus; *ki* never `אֲדָמָה`. |

## 4. Echo control for this text (read before drafting)
- **Where the Bible's own building vocabulary is the natural Hebrew, it is reserved** (§5), and the Sumerian word gets its own rendering; the parallel is then visible as an [equivalent] in the apparatus instead of being manufactured by the translation. The Tabernacle words: `מִשְׁכָּן`, `אֹהֶל מוֹעֵד`, `תַּבְנִית`, `מְלָאכָה`, `נְדָבָה` / `נְדִיב לֵב`, `תְּרוּמָה`, `חֲכַם לֵב`, `קֹדֶשׁ` (the root), `כָּבוֹד`, `שְׁכִינָה`, `כְּרוּב`, `אָרוֹן`, `מִזְבֵּחַ`, `קְטֹרֶת`, `נִיחוֹחַ`, `תָּמִים`, `שַׁבָּת`, `יוֹבֵל`; the dream words `פָּתַר` / `פִּתְרוֹן`.
- **Gated** (licensed only by the Sumerian counterpart, checked): `חלום` (*ma-mu*), `חזיון` (*maš-ĝi₆*), `פשר` (*bur₂*), `מקדש` (*eš₃*), `היכל` (*e₂-gal*), `יסוד` (*ki-ĝal₂*, *uš*), `מצבה` (*na-du₃-a*), `ארז` (*erin*), `לבנה` (*šeg₁₂*), `מלבן` (*u₃-šub*), `צורה` (*ĝiš-ḫur*), `אמן` (*um-mi-a*), `טיט` (*im*), `עבד` (*kiĝ₂*, *arad₂*), `טוב` (*dug₃*), `ברך` (*šud₃*), `שוב` (*gi₄*, *gur*), `עוף` (*dal*), `דרור` (*ama-ar-gi₄*), and the lament corpus's gates.
- **ETCSL's English is the main source of false echoes** (guidelines §11): watch especially for "holy" (*kug* = `טהור`), "glory", "plan" (*ĝiš-ḫur* is "drawing, design", not *tabnît*), "willingly", "as one man", "Sabbath-like", "righteous" (*zid*), "temple" (the text says "house"), "Amanus", "Lebanon". Check each against the Sumerian and say so in the apparatus.

## 5. Reserved strings (never in a `>` line unless the transliteration has the licensing word; checked by `temple_tools.py verify`)
- **Never:** `מִשְׁכָּן`, `אֹהֶל מוֹעֵד`, `כָּבוֹד` (any form), `שְׁכִינָה`, `תַּבְנִית`, `מְלָאכָה`, `נדב` / `נְדָבָה` / `נָדִיב` / `הִתְנַדֵּב`, `תְּרוּמָה`, `חֲכַם לֵב`, the root `קדש` (`קֹדֶשׁ`, `קָדוֹשׁ`, `קִדֵּשׁ`, `הִקְדִּישׁ`), `תָּמִים`, `נִיחוֹחַ`, `קְטֹרֶת`, `כְּרוּב`, `אָרוֹן`, `שַׁבָּת` / `שַׁבָּתוֹן`, `יוֹבֵל`, `מִזְבֵּחַ`, `בְּצַלְאֵל`, `פָּתַר` / `פּוֹתֵר` / `פִּתְרוֹן`; and the inherited `עוֹלָם`, `טֶרֶם`, `אֲדָמָה`, `בָּרָא`, `יָצַר`, `תְּהוֹם`, `אֱלֹהִים`, `רָקִיעַ`, `עֵדֶן`, `גָּלוּת` / `גּוֹלָה`.
- **Gated:** see §4.

## 6. Traps of unvocalized Hebrew
`אור` (Šar-ur / Urim / "light"), `אן` (An / "whither"), `אותו` (Utu / "him"), `איננה` (Inana / "is not"), `שומר` (Sumer / "guard"), `באו` (Bau / "they came"), `מגן` (Magan / "shield"), `כש` (Keš), `המה` (*me* / "they"), `אותי` / `אוֹתִי` (*ĝiškim* "my sign" / "me"), `אמה` (*geme₂* / "cubit"), `אלי` (`אֵלִי` "my god" / "to me"), `תירש` (Tiraš – write `טִירַשׁ`), `לבנה` ("brick" / "moon"): vocalize at every occurrence. Plus the creation corpus's §5.3 (`לשבת` → `לֵישֵׁב`; `בראש`, `בראשונה` contain `ברא`).

## 9. Merged from the runs
### 9.1 Run 1 (A i–vii), 2026-10-20
Full list: `1-גליליות-גודאה/project.md` ("Proposals (A1)") and the project `renderings.md` (Run 1). Binding for runs 2–7 (copy the strings exactly where the Sumerian recurs):
- **Revised pre-set (§3):** A iii 6–7 = `אֵם אֵין לִי – אִמִּי אַתְּ;` / `אָב אֵין לִי – אָבִי אַתְּ;` (no "for me" in the Sumerian). *bur₂-bur₂* = `פָּשׁוֹר אֶפְשׁוֹר` (plene; the check now accepts `פשור`).
- **Coordinator correction:** *šu-nir* = **`דֶּגֶל`** (inherited from the lament corpus; *urin* = `נֵס`, EWO): the cylinders have both words, and the clans under their gods' standards (A xiv) ↔ `אִישׁ עַל דִּגְלוֹ` (במדבר ב:ב). Run 1's `נס` was changed in A vi 22, vii 22.
- **Formulas:** offering `לחם הגיש, מים קרים שפך;`; *šudu₃ … ša₄* `ברכה לו בירך:` / `ברכה לה בירך:`; *sizkur₂ … e* `תפילה לה אמר:`; *gu₃ de₂-a-ni ĝiš ba-tuku-am₃* `קולו – נשמע;` (not `קריאתו`: `קרא` reserved for naming); the acceptance `מלכו – את תפילתו ואת תחנונו – מאת גודאה` / `האדון נינגירסו – קיבל.`; *gal mu-zu gal i₃-ga-tum₂-mu* `גדולות הוא יודע, וגדולות גם מוביל;` (confirmed); *sipad zid gu₃-de₂-a* `הרועה הנאמן גודאה`; *ga-na ga-na-ab-dug₄* `הבה, אומרה לה!`; *inim-ba ḫa-mu-da-gub* `בדבר ההוא – תעמוד עִמִּי!`; *na ga-de₅ na de₅-ĝu₁₀ ḫe₂-dab₅* `עצה אתן – עצתי תיאחז!`; *ur-saĝ niĝ₂-ba-e ki aĝ₂* `הגיבור האוהב מתנות`; the drum `כלי־הקול בעל השם, הדבר שעמו נמלך,`.
- **Dream and interpretation:** *ensi* `השואלת` (`השואלת שלי, החכמה כיאה לה`; `שואלת האלים`); *šag₄-bi ḫa-ma-pad₃-de₃* `את לבו תגלה לי!`; *šag₄-bi nu-zu* `את לבו – איני יודע.`; *X ga-nam me-am₃* `X הוא, אכן;`; quotative *-eše* `כדבריך`; *ze₂-me* `אתה הוא`.
- ***ĝiš-ḫur***: `לבית – את צורתו שָׂם` (*ĝar*), `את הבית בצורתו שָׁת` (*sig₁₀*), `את צורת ביתו`. **Brick:** `סל טהור`, `מלבן טהור – יֻשַּׁר`, `הַלְּבֵנָה שֶׁגּוֹרָלָהּ נִגְזַר`, *šeg₁₂ zid* `לְבֵנַת־הָאֱמֶת`. ***ĝiškim***: `אוֹתִי נָאֶה יְהִי!`. Guardians: `רוּחַ־הַמָּגֵן הַנָּאָה שֶׁלָּךְ` / `אֵלַת־הַמָּגֵן הַנָּאָה שֶׁלָּךְ`; *diĝir-zu* `אֵלְךָ`; a goddess "my god" `אֵלָתִי` (vocalized).
- **Terms (confirmed):** *ĝiš tag* = `הגיש` (`הקריב` kept free); *šag₄ su₃* = `לב עמוק`; *šu mu₂* = `הושיט יד`; *nir-ĝal₂ me-te-na* = `בעל(ת) הסמכות כיאה לו/לה`; *ki-šar₂* `תבל`; *ud* (daylight) `אור היום`; *igi zid bar* `בעין נאמנה הביט`; *saĝ an-še₃ il₂* `ראש לשמים נשא`; *igi … ĝar* `לעיניו שָׂם`; *šag₄ gu₂-bi gi₄* `הלב – צווארו שב` (EWO); *ma₂ ri* `השיט`, *ma₂ us₂* `עגן`; *kur-ku₄* `שיטפון`; *dur₃* `חמור`; *ni-is-ku* `בהמה מובחרת`; *gigir* `מרכבה`; *la₂* (harness) `רתם`; *mu … sar* `את שמו עליו כתב`; *dim₂* `עיצב`; *le-um* `לוח־כתב`, *gi-dub-ba* `חרט`; *ildag₂* `צַפְצָפָה?`.

### 9.2 Run 2 (A viii–xiv), 2026-10-20
Full list: `1-גליליות-גודאה/project.md` ("Proposals (A2)") and the project `renderings.md` (Run 2). Binding for runs 3–7:
- **Woods (revises §3):** *li* "juniper" = **`בְּרוֹשׁ`** [cognate: Akk. *burāšu*] (A viii 10, xiii 26); *šu-ur₂-men* = `שׁוּרְמֵן` (transliterated; Akk. *šurmēnu* "cypress") – an open split with the Curse of Agade, which has *šu-ur₂-men₅* = `ברוש` (settled 2026-10-21: `שׁוּרְבִּין`, §9.8); *esi* = **`הָבְנִים`** (coordinator, as the creation corpus; ↔ יחזקאל כז:טו); *ḫa-lu-ub₂* `חַלּוּבּ`; *ne-ḫa-an* `נֶחַן?`.
- **The god's titles:** `האדון שהשיב את המים הנוראים`; `האדון הנאמן, המים שההר הגדול הטיל`; `העלם המשובח, ששני אין לו`; `האדון ששני אין לו`; `בן אנליל, האדון נינגירסו,`; `הגיבור הגדול של מקום אנליל`; `המלך, המבול של אנליל`; `המלך, האִישִׁיבּ של אַן`; *a ugu₄-ĝu₁₀* `אבי שהולידני`.
- **The house:** `ביתי, אנינו, שֶׁאַן שָׂם את מקומו`; `הַ־מֶה שלו – הַ־מֶה גדולים, העולים על כל הַ־מֶה`; `הבית שמלכו נושא עין למרחוק`; `זוהרו הנורא – לשמים מגיע`; `הבית הראשון של הארצות`; `זרוע הימין של לגש`; `אנזוד השואג במלוא השמים`; `בית מלוכתי`; *šeg₁₂ gi₄* "roar" = `שאג` (never `לבנה`).
- **Promise, dream, omen:** `ביום שיד נאמנה אליי תביא –`; `שפע – עִמּוֹ יבוא!`; *uš ki ĝar* `יסוד שׂוּם במקומו`; *temen sig₉* `מסד … תקע`; `את הבית – אור היום יבנה לך; / הלילה – יצמיח לך.`; `אוֹתִי – תדע!`, `אוֹתִי – אינו שלי.`, `את האוֹת לכך אתנה לך`; `גודאה קם – שינה היתה; / נבהל – חלום היה.`; `אל גדי … יד פושט`; `גְּדִיוֹ נָאֶה.`; `את הַלְּבֵנָה – בגדי – גילה`.
- **The peace:** `כאיש אחד`; `כבני אם אחת – את הלב … מייחדת`; `עצה שָׂם`; `את האזיקים התיר, את הסד הרים`; *šer₇-da* `חטא`; `השוט והדָּרְבָן`; *arad₂ / lugal-a-ni* `עבד / אדוניו`; *geme₂ / nin-a-ni* `האָמָה / גבירתה`; *saĝ dub₂* `הלם על ראש`; *uzug₃* `טמא`; *iri-ta e₃* `מן העיר יצא`.
- **Brick ritual and levy:** *pisaĝ u₃-šub-ba* `טנא המלבן`; *ka-al* `חפירה`; *ĝiš ḫur* (verb) `שרטט`; `היום – של תפילה היה לו; / את הלילה – בברכה לו מעביר.`; *zig₃-ga ĝar* `הקמה שָׂם`; *im-ru-a* `משפחה`; *šu-nir … saĝ-bi-a mu-gub* `דגל … – לראשה עמד` (not `בראשה`: ברא); *ma-da* `מדינה`; *a₂-dam* `נָוֶה`; *iri du₃-a* `עיר בנויה`; *erin₂* `צמד`.
- **One Hebrew per verb:** *ḫuš* `נורא` (`זועף` = *sumur*); *mir* `זעם`; *ri* `הטיל`; *gu₂ si-si* `התקבץ`; *dirig* `עלה על`; *ed₃* `עלה`/`ירד`; *tum₃* `הביא`; *du₈* `התיר`; *kud* `חתך` (*di kud* `דן דין`, harmonization 2026-11-09; was `חתך דין`); *di si sa₂* `יישר דין`; *tag* `נגע`; *dalla* `בהיר`; *zalag* `מאיר`; *barag₂* / *bad* `פרש`.
- **Nature:** *tum₉ duru₅* `רוח לחה`; *{tum₉}mir* `רוח הצפון`; *ḫur-saĝ* `הֲרָרִים` (*kur* `הר`); *an-zag* `קצה השמים`; *an-šar₂* `מלוא השמים`; *igi-nim* `הארץ העליונה`; *i₃-ti* `אור הירח`; *ud-sakar* `המולד`.
- **Tools fixed:** the `קדש` check no longer catches `מקדש`; the `שוב` check no longer catches `יישוב`.

### 9.3 Run 3 (A xv–xxii), 2026-10-20
Full list: `1-גליליות-גודאה/project.md` ("Proposals (A3)") and the project `renderings.md` (Run 3). Binding for runs 4–7:
- **Formulas:** `כמי ששמח – (הדבר) אותו שָׂם.`; `בבית – ריבוע N – שָׁת:`; `לו מַגִּיעַ/ה.`; `לו עגן.`; `הר הארז – שאיש אינו נכנס אליו –`; `מַלְבֵּן־הָאֱמֶת שֶׁגּוֹרָלוֹ נִגְזַר`; `כתר טהור`; `כנער הבונה בית בפעם הראשונה,` (= Agade 10); *ḫi-li* `חן` (`חן מפיץ`, `טעון חן`); `דבש, חמאה ושמן־השובע`.
- **Terms:** *gu* (flax line) `קַו` [cognate via Akk. *qû*]; *nagga* `בדיל` (↔ `אֲנָךְ`, Amos 7:7, apparatus only); *saḫar* `עפר`; *esir₂* `חֵמָר` (↔ Gen 11:3; the `כֹּפֶר` link of *kupru* only in the apparatus – open decision); *kug-dim₂* `מעצב־הכסף` (*tibira* stays `צוֹרֵף`); *gug* `אֹדֶם`; *ĝiš-nu₁₁* `שַׁיִשׁ`; *nemur* `נָמֵר`; *u₂-a* `הַזָּן`; *dirig* "float" `צף` (≠ "exceed" `עלה על`); *ud zal* "dawn" `נָגַהּ`; *saĝ du₈* "anoint" `סָךְ` (`משח` kept free); *aĝarin* `רחם?`; the rear room `החדר האחורי` (↔ `דְּבִיר`, apparatus); *{ĝiš}kan₄* door-frame `מזוזה`.
- *du₃* by meaning where "build" is impossible: `נטע` (a tree), `הקים` (a figure, a standard), `משעין` (the head) – recorded exceptions to `בנה`.

### 9.4 Run 4 (A xxiii–xxx), 2026-10-20 – Cylinder A complete
Full list: `1-גליליות-גודאה/project.md` ("Proposals (A4)") and the project `renderings.md` (Run 4). Binding for runs 5–7:
- **Stelae:** *na* `אבן`, *na-du₃-a* `מַצֵּבָה`; the naming formula `לאבן ההיא – לשם קרא.`; openings `האבן ש(ב/מול) X הקים –`; *gu-za … gin* `את כסאו – כונן` (*gin* = Akk. *kânu* ~ `כון`); *pad₃* "choose" `מצא`.
- **The house:** litany `X שלו – Y – הוא`; `אנינו – אימתו – את הארצות – כבגד כיסתה.`; `הר המטפטף יין`; `להתפעל – העמיד.`; the trophies `אוחז.`; `בשובו אל מקומו`; `נינגירסו – תהילה!`; *zid-de₃-eš₂* `באמת` (not "as he had been told": ETCSL's false echo of Exod 39:32).
- **Colophon:** `"בית נינגירסו הבנוי" –` / `תוך התהילה שלו – הוא.`; for B's *eĝer* use `אחרית` (Agade *eĝer* = `אחרית`).
- **Terms:** *tuku₄* `רעש` (*dub₂* `רעד`); *nu₁₁* "light" `אור` (vocalized `אוֹר` where Šar-ur/Urim could interfere) vs *nu₁₁* "alabaster" `שַׁיִשׁ`; *unu₆ gal* `האולם הגדול` (B&F 172, EWO 31), *unu₆* otherwise `מעון`; *šeg₉* `איל־בר` (*taraḫ* `יעל`); *šeg₁₂ gi₄* of birds `צפצוף משיבה ומשיבה` (EWO 99), of Anzud/hammers `שאג`; *na de₅* `נתן עצה`; *ne-ḫa* `נוח` [cognate via *nâḫu*].
- **Vocalize** (added to §6): `בַּשָּׂמִים`/`בַּשָּׁמַיִם`, `הַיּוֹנִים`, `שֵׁכָר`, `חָלָב`/`חֵלֶב`, `רְאֵם`, `הַחוּצָה`.
- **Tool:** `מצבה` now licensed by *na-du₃-a* (ETCSL's spelling).

### 9.5 Run 5 (B i–ix), 2026-10-20
Full list: `1-גליליות-גודאה/project.md` ("Proposals (B1)") and the project `renderings.md` (Run 5). Binding for runs 6–7:
- **The household formula** (each god of the staff): `לאדון נינגירסו – עם הַ־מֶה שלו – מעביר.`; split `… – עם הַ־מֶה שלו –` / `מעביר.`; `את X – לנינגירסו –` / `עם הַ־מֶה שלו – מעביר.`; with "son of Enlil" `לבן אנליל – עם הַ־מֶה שלו – מעביר.`; the god's line opens with `את`; each duty a `ל־` infinitive. *me* stays `הַ־מֶה` (↔ `מִשְׁמֶרֶת`, Num 3:6–7, apparatus only).
- **Recurring lines:** `לחם של יום, חָלָב של אַיָּלָה,` / `שיום ולילה מובאים –`; `לבעל הסמכות, הבן האהוב של אנליל, הגיבור נינגירסו –`; the builder's report `את אשר אמרת לי – יד נאמנה שַׂמְתִּי לך;` / `נינגירסו, את ביתך בניתי לך;` / `בשמחה – אכניסך!`; the entry `הגיבור נינגירסו – אל הבית – נכנס;`.
- **Terms:** *dib* transitive "make pass, present" `העביר` (= 1 Sam 16:10; *zal* of time also `העביר` – the object distinguishes; recorded); *zal* of a day "dawn" `נָגַהּ`; *a₂-mi* / *e₂-mi₂* `בית־הנשים`; *e₂-nu₂* `בית־המשכב`; *gal₅-la₂* (office) `גַּלָּה` (no article; `הגלה` reserved in the lament corpus); *mar-uru₅* `סופה`; *erim₂-du* `רָשָׁע`; *dub₃* "knee" `ברך` [cognate via Akk. *birku*]; *kaš* `שֵׁכָר` [cognate].
- **Tool:** `לבנה` ("white", fem.) now licensed by *babbar* / *dadag*.

### 9.6 Run 6 (B x–xvi), 2026-10-20
Full list: `1-גליליות-גודאה/project.md` ("Proposals (B2)") and the project `renderings.md` (Run 6). Binding for run 7:
- **Formulas:** `לאדון נינגירסו – עִמָּהּ עמדו.` (Bau's daughters, no household formula); `במתנה מעניק:`; `לאגור ולאגור,`; `לצדו לעמוד,`; `אַן הטהור – באמת – שָׂם;`; `אימה וזוהר – ביד השלים;`; `הגיבור נינגירסו – כאור היום – יצא.`; `מלכו, הגיבור נינגירסו – אוּתוּ הוא – עמד.`; the chariot `כּוּר־מוּ־גַּם`.
- **Terms:** *ra-gaba* `רַכָּב` [cognate loan via Akk. *rākibu*] (a deviation from Agade's `רץ`; settled 2026-10-21: `צִיר`, §9.8); *ḫuĝ* transitive `הֵנִיחַ` (intransitive `נח`); *eš₂-da* `אֶשְׁדָּה` (`גביע` avoided: Gen 44); *engar* `אִכָּר`, *guru₇* `כְּרִי`; *maš* "interest" `תַּרְבִּית`; *{d}lamma* `אֵלַת־הַמָּגֵן`, *{d}aga-us₂* `השוטר` (translated, open).
- **Vocalize** (added to §6): `לְבָנוֹת` ("white", not `לִבְנוֹת` "to build"), `אַמּוֹת`, `גֹּבַהּ`, `דּוּד`, `אוֹרִי`, `הַזֶּמֶר`, `אִמָּהוֹת`, `לְהָנִיחַ`, `בְּשִׁבְתָּהּ`.

### 9.7 Run 7 (B xvii–xxiv), 2026-10-20 – the text complete
Full list: `1-גליליות-גודאה/project.md` ("Proposals (B3)") and the project `renderings.md` (Run 7). Fixed: the Ur-Namma formula used exactly (`את היתום לעשיר לא שָׂם` / `את האלמנה לבעל הכוח לא שָׂם`); *en₃ tar* `דרש` (creation corpus); *ibila* `יורש` / `ירושה` (`נחלה` only in the apparatus); *niĝ₂-gen₆-na* `הנכונה`; *i₃-{d}utu* "complaint" `התלונה` (`צעקה`/`זעקה` kept for the Bible); B's colophon `אחרית התהילה שלו.`

### 9.8 2026-10-21 harmonization (the lead's cross-corpus decisions, STATUS §6)
- 2026-10-21 harmonization: *šu-ur₂-men* = *šurmēnu* = **`שׁוּרְבִּין`** (vocalized at the first occurrence per file; the Gilgameš form, cognate of Mishnaic `שׁוּרְבִּינָא`; *li* stays `בְּרוֹשׁ`) – A.xii.5, A.xv.28–29; *ra-gaba* = **`צִיר`**, always vocalized [equivalent ↔ `וְצִיר אֱמוּנִים מַרְפֵּא` (משלי יג:יז)] – B.xii.3 (the *rākibu* ~ `רַכָּב` cognate stays in the apparatus); *nam-šub* / *tu₆* = Akk. *šiptu* = **`קֶסֶם`**, Akk. *tû* = `לַחַשׁ` – A.xxvii.12 `לחש` → `קסם`; lapis *za-gin₃* = *uqnû* = `סַפִּיר` (as here; the [equivalent] note at A.v.3, vocalized at the first occurrence per file); *šembi₂-zid* = `פּוּךְ`, *šudu₃* = `בְּרָכָה`, *sizkur₂* = `תְּפִלָּה`, *a-ra-zu* = `תַּחֲנוּן`, *mušen* = `צִפּוֹר`, *me* = `הַ־מֶה`, Inana = `אִינַנָּה` (always vocalized), *guru₇* = `כְּרִי`, *sukkal* = `וְזִיר` – as here (four notes' `אינאנה` vocalized); *esir₂* = `חֵמָר`, *niĝ₂-gen₆-na* = `נְכוֹנָה` stay.
- **2026-10-30 harmonization** (`../harmonization--2026-10-30.md`, row 3): *um-mi-a* = *ummânu* = `אֻמָּן` (vocalization; was `אָמָּן`) in §0 rule 2 and the craftsmen row (and the parallels-index key findings). No Gudea line contains *um-mi-a*: no `>` line changed. Song 7:2 `אָמָּן` stays as quoted.

### Changelog of §9
- 2026-10-21: §9.8 the cross-corpus harmonization (*šu-ur₂-men* `שׁוּרְבִּין`, *ra-gaba* `צִיר`, *nam-šub* `קֶסֶם`); the old rows of §3 and §9.2 / §9.6 marked.
- 2026-10-20: §9.7 merged after run 7 (the text complete); the `אן` trap widened; headings vocalized by hand (the tool does not check headings).
- 2026-10-20: §9.6 merged after run 6.
- 2026-10-20: §9.5 merged after run 5.
- 2026-10-20: §9.4 merged after run 4 (Cylinder A complete).
- 2026-10-20: §9.3 merged after run 3.
- 2026-10-20: §9.2 merged after run 2 (*li* = `ברוש`, *esi* = `הבנים`); tool checks fixed.
- 2026-10-20: §9.1 merged after run 1; *šu-nir* = `דגל` restored; FORMULAS accept final mem and plene `פשור`.

## Changelog
- 2026-10-20: written before the first run, from the lament and creation corpora's Sumerian renderings, the law corpus's Ur-Namma prologue (the orphan and widow formula), the wisdom corpus's personal-religion terms, and a survey of the cylinders (ORACC lemma frequencies, a grep of the key expressions).
- 2026-11-09 harmonization (Round 6 finalization, batch A): Sum. *di kud* = `דן דין` (the creation and netherworld corpora's binding `דָּן דִּין`; *kud* alone stays `חתך`): A.viii.6 and A.xxii.22 `המקום שדין נחתך בו` → `המקום שדנים בו דין`, A.xxvii.15 `חותכים דין` → `דנים דין` (with the notes, the project renderings, `project.md` and `parallels-index.md`); Sum. *u₅{mušen}* = `שקנאי` (Enki and the World Order 297, 418, the earliest): A.xiv.23 `*הקָּאָת הטהורה*` → `*השקנאי הטהור*` (the Lev 11:18 parallel kept); A3 note at 144: `גילגמש וחוּוָוָה` (one spelling of Ḫuwawa).
- 2026-11-15 harmonization (after Round 8) (`../reports/round-8/harmonization-batch-B.md`): *maškim* = `נְצִיב` (the school canon; `ממונה` is *nu-banda₃*'s): Gudea B ix 23 `הנציב המשוטט של נינגירסו` (+ the section heading and notes).
- 2026-12-19 harmonization (after Round 9) (`../reports/round-9/harmonization-batch-B.md`): *nam-lugal* = `מַלְכוּת` (A.xi.4 `בית מלכותי`, B.xiv.8 `הַ־מֶה של המלכות`); *mitum* = `מִתּוּם` (*t* → `ת`, as the Šulgi hymns and UN; was `מִיטוּם`): B.vii.14, B.vii.24, B.xiii.23; Ninsumun = `נִינְסוּן` (one name in both languages, as Gilgameš): B.xxiii.19 – 6 lines (+ notes, the project's rows).

## 10. 2026-12-23 harmonization (after Round 11)
By batch agent B (`../reports/round-11/harmonization-batch-B.md`); one Hebrew per source word across the corpora. Changed lines:
- *ne-saĝ* `*ביכורים*` (was `*ראשית*`; the laments, the Inana corpus): A.xxviii.10, B.xvii.5. Confirmed for every corpus: *ud ten* `צינת היום`, *maš₂-anše* `בהמות`.

## 11. Round 13 run 1 (2026-12-23): the statues, the Pre-Sargonic inscriptions, the hymns of justice (GS, EN, U1, U3, U5, NSA, HSA)
The Cylinders bind everything here (§1–§10). Beside them: the law corpus's Ur-Namma and Lipit-Ištar (`../חוקים-ובריתות/5-…`, `6-…`: the same royal phrases), the school canon, the laments, guidelines §6.7. **Rows are drafts until the first copy is drafted**; a translator who revises one says why in the `project.md`.

### 11.1 How the case lines are cut
One entry is one sense unit (`units.tsv`), its label the range of its case lines (`B.28–33`); in the source line and in the Hebrew the cases are parted by ` / `. **One segment per case, in the order of the cases**, so that the line reads as a sentence and each case can still be counted. A segment is never empty. Punctuation belongs to the sentence, not to the case:
no comma where Hebrew has none. Where Hebrew cannot keep a word in its case, the smallest word moves and the **הערות** say so.

### 11.2 Names (vocalized at the first occurrence in each text; ★ always)
| Sumerian | Hebrew | Note |
|---|---|---|
| Uru-inimgina (*iri-inim-gi-na*, URU-KA-gi-na) | אוּרוּ־אִינִימְגִינָה | the reading of KA is debated; familiar in Hebrew as אורוכגינה: a note at the first occurrence of each text |
| Enmetena; Enanatum; Eanatum; Ur-Nanše; Lugal-zagesi | אֶנְמֶטֶנָה; אֶנַנַתּוּם; אֵאַנַתּוּם; אוּר־נַנְשֶׁה; לוּגַל־זַגֵּסִי | the Rulers of Lagaš (`../אגדות-מלכים/14-…`) writes the later scribes' *an-ne₂-tum₂* אַנֶּתוּם |
| Mesilim; Uš; Enakale; Ur-lumma; Il | מֶסִילִים; אוּשׁ ★; אֶנַכַּלֶה; אוּר־לוּמָּה; אִיל ★ | Il unvocalized reads "ram" |
| Umma ★; Kiš ★; Zabalam; Ambar; Gu-edina; the Tigris | אוּמָּה; כִּישׁ; זַבַּלַם; אַמְבַּר; גּוּ־אֵדִינָה; הַחִדֶּקֶל | |
| the Id-nun; the Lumma-ĝirnunta canal; Namnunda-kiĝara; Antasura; the U-giga field | אִידְנוּן; לוּמָּה־גִּירְנוּנְתַּה; נַמְנוּנְדַה־קִיגַרָה; אַנְתַּסוּרָה; אוּגִיגָה | the meaning in a note |
| Šara ★; Ištaran; Šul-MUŠ×PA; Dimgal-abzu | שַׁרָא; אִשְׁתָּרַן; שׁוּל־לַחְשׁוּ? ; דִּימְגַּל־אַבְּזוּ | Enmetena's own god: the reading of the name is uncertain |
| Ĝatumdug; Bau ★; Nindara; Nin-MARki; Ig-alim; Šul-šaga(na); Ḫendursaĝa; Dumuzid-abzu; Ĝeštin-ana; Nintur; Ninazu | גַּתוּמְדוּג; בָּאוּ; נִינְדַרָה; נִינְמַרְכִּי; אִיג־אַלִים; שׁוּל־שַׁגָּה (שׁוּל־שַׁגָּנָה where *-na* is written); חֶנְדּוּרְסַגָּה; דּוּמוּזִי־אַבְּזוּ; גֶּשְׁתִּין־אַנָּה; נִינְתּוּר; נִינַאזוּ | |
| Lugal-Urub; Ama-ĝeštin; Ḫaya; Nisaba | לוּגַל־אוּרוּבּ; אַמַא־גֶּשְׁתִּין; חַיָה ★; נִיסַבָּה | |
| Ĝirsu; Niĝin; Sirara; Iri-kug; Kinunir; Ki-eš; Sagub; Ḫenda | גִּירְסוּ; נִיגִין; סִירָרָה; אִירִי־כּוּג; כִּינוּנִיר; קִי־אֵשׁ; סַגוּבּ; חֶנְדָּה | Iri-kug "the pure city": never translated in the line |
| E-ninnu; E-tar-sirsir; E-PA; E-ana; Eš-ninnu …; Tiraš; Bagara; E-babbar; the Abzu | אֵנִינּוּ; אֵתַרְסִירְסִיר; אֵפָּא; אֵאַנָּה; …; טִירַשׁ; בַּגַרָה; אֵבַּבַּר; הָאַפְסוּ (temple names *abzu-…*: אַבְּזוּ־) | §1 |
| the shrines of U5: A-ḫuš; Abzu-banda; Abzu-ega; Dugru; Šag-pada; E-engura | אַחוּשׁ; אַבְּזוּ־בַּנְדָּה; אַבְּזוּ־אֶגָה; דּוּגְרוּ; שַׁגְפַּדָּה; אֵאֶנְגּוּרָה | the Cylinders have E-ḫuš אֵחוּשׁ |
| Magan ★; Meluḫḫa; Gubin; Dilmun; Amanus; Ebla ★; Uršu; Anšan; Elam; Kimaš; Madga; the Martu | מָגָן; מֶלוּחָה; גּוּבִּין; דִּלְמוּן; אֲמָנוּם (*ama-a-num₂* as written; not אמנון, which reads Amnon); אֶבְּלָה; אוּרְשׁוּ; אַנְשָׁן; עֵילָם; כִּימַשׁ; מַדְגָּה; מַרְטוּ | **here the text itself names the Amanus** (Statue B v 28), as the Cylinders do not (§3); ↔ `אֲמָנָה` (שיר השירים ד:ח) is the apparatus's |

### 11.3 Royal formulas (run 4 of this round takes them from here)
| Sumerian | Hebrew | Note |
|---|---|---|
| *{d}X(-ra)* opening a dedication | `לX,` | the dative is often unwritten |
| *ur-saĝ kalag-ga / {d}en-lil₂-la₂* | `הגיבור החזק / של אנליל,` | LI 497′ |
| *lugal-a-ni*; *nin-a-ni*; *diĝir-ra-ni* | `מַלְכּוֹ` ★; `גבירתו`; `אֵלוֹ` ★ | the god is the king (§3); bare `מלכו` reads "they ruled" |
| *ensi₂ / lagaš{ki}*; *lugal / lagaš{ki}* | `מושל / לגש`; `מלך / לגש` | |
| *mu gil-sa* | `אשר שמו אוצר,` | "whose name is a treasure" (`שם־האוצר` would be the name of the treasury) |
| *sipad šag₄-ge pad₃-da / DN-ke₄* | `הרועה אשר בלבו מצא / DN,` | *pad₃* `מצא` (Cyl. A xxiii); the passive with its agent becomes an active clause, so that the god's name can keep its case line. So all the epithets of B 28–44 |
| *igi zid bar-ra / DN-ke₄* | `אשר בעין נאמנה הביטה בו / DN,` | A.xvii.10; masculine `הביט` |
| *a₂ šum₂-ma / DN* | `אשר כוח נתן לו / DN,` | EWO 244 |
| *lu₂ inim-ma sig₁₀-ga / {d}ba-u₂-ke₄* | `האיש אשר לִדְבָרָהּ הציבה אותו / בָּאוּ,` | the goddess is the agent, as in the whole list |
| *dumu tud-da / DN* | `הבן אשר ילדה / DN,` | |
| *nam-nir-ĝal₂ ĝidru maḫ šum₂-ma / DN* | `אשר סמכות ושרביט נשגב נתן לו / DN,` | *ĝidru* `שרביט` |
| *zi-šag₄-ĝal₂-la šu daĝal dug₄-ga / DN* | `אשר חיים־בלב ביד רחבה נתן לו / DN,` | A.xxiv.6; SHB 19 |
| *mu pad₃-da / DN* | `אשר DN / נקב בשמו` in the order of the cases: `אשר בשמו נקב / DN,` | A.xiii.19 |
| *lu₂ E₂ / DN-ka / in-du₃-a* | `האיש אשר את E / של DN / בנה` | *lu₂ e₂ du₃-a* `האיש הבונה את הבית` |
| *mu-na-du₃*; *mu-na-dim₂*; *mu-na-us₂* | `בנה לו / לה`; `עיצב לו / לה` | the dative always shown, **after the verb** (`לה בנה` reads "her son") |
| *kur ma₂-gan{ki}-ta / {na₄}esi im-ta-ed₃* | `מהר מָגָן / אבן־הָבְנִים הוריד,` | §1; guidelines 2026-12-22 (*esi* `אבן־הָבְנִים`) |
| *alan-na(-ni)-še₃ / mu-tud* | `לפסל האבן (שלו) / הוליד אותה.` | statues are born (*tud*), not made: a note once |
| *X / mu-še₃ mu-na-še₂₁ (sa₄)* | `"X" – / לשם קרא לו,`; for a goddess `לשם קרא לו למענהּ,` | A.xxiii.18; the name is the statue's, the dative the goddess's (`קרא לה` would name her) |
| *e₂-a / mu-na-ni-kur₉* | `ואל הבית הכניס לו (לה) אותו.` | the statue |
| *niĝ₂-ul-e (niĝ₂-du₇-e) pa mu-na-ed₂* | `את הדבר הראוי לו הופיע,` | GEN 4, LUG 664. ORACC reads *niĝ₂-ul* "the thing of old", CDLI *niĝ₂-du₇* "the fitting thing" (noted at B.87); without the dative `את הדבר הראוי הופיע` |
| *ki-bi (mu-na-)gi₄* | `למקומו (לו) השיב` | §6.7 "after Round 12" |
| *iri mu-kug / izi im-ma-ta-la₂* | `את העיר טיהר, / אש עליה מתח,`; *uš-bi mu-kug* `את יסודו טיהר, / אש עליו מתח,` | A.xiii.12–13 |
| *nu-siki lu₂ niĝ₂-tuku nu-na-ĝar; nu-mu-su lu₂ a₂-tuku …* | `את היתום לעשיר לא שָׂם / שַׂמְתִּי; את האלמנה לבעל הכוח לא …` | the Ur-Namma formula (§3), the person by the text |
| *lu₂ …-a* opening a curse | `איש אשר …` | LI, UN |
| *mu-sar-ra-bi šu … ur₃*; *mu-ni … ĝar / sar* | `את כתובתו … ימחה`; `את שמו … ישים / יכתוב` | |
| *šu … bala* (a judgement); *inim … kur₂*; *inim … gi₄* | `יַהֲפֹךְ`; `ישנה דבר`; `ישיב דבר` (revoke) | |
| *suḫuš-(a-)ni … gi-na* / *bur₁₂* | `את יסודו … יכונן` / `יעקור` | LI 494′ |
| *numun-a-ni ḫe₂-til*; *bala-a-ni ḫe₂-kud* | `את זרעו יְכַלֶּה!`; `את תקופתו יגדע!` | *bala* `תקופה` |
| *nam … kud*; *nam-tar-ra-ni … kur₂* | `אָרַר`; `את גורלו הנגזר ישנו` | |
| *lugal {ĝeš}tukul-ke₄* | `מלך הנשק` | |
| *nam-til₃-la-ni mu-sud / ḫe₂-sud* | `את חייו האריכה` / `חייו ייארכו!` | B.xxiv.8 |
| the curses of statues B, C and K | `את יסודו אַל תכונן`, `זרעו יִכְלֶה`, `תקופתו תיגדע`, `את ראשו באספה תָּאֹר`; `שמו מבית אֵלוֹ, מן הלוח יוסר!`; `כשור ביום הזה ייהרג` | the subject is the god named; the whole list: `2-פסלי-גודאה/project.md`, the table under Decisions |

Machine-read (`lagash_tools.py`; a regex on the source line, a regex on the bare Hebrew):

| No. | Keys | Source | Hebrew | What |
|---|---|---|---|---|
| F1 | GS EN U1 U3 U5 | `(^\|/ )ensi₂ / lagaš\{ki\}` | `(?<![א-ת])[וה]?ל?מושל,? / ?(של )?ל?לגש` | *ensi₂ lagaš{ki}* |
| F2 | GS | `mu-še₃ mu-na-še₂₁` | `לשם קרא ל[וה]` | the naming of the statue |
| F3 | GS | `\{na₄\}esi im-ta-ed₃` | `אבן־הבנים הוריד` | the diorite of Magan |
| F4 | GS EN U1 U3 | `mu-na-du₃( \|$)` | `ל([וה]\|הם) .{0,25}בנ\|בנ.{0,20} ל[וה]\|הקים\|כרה\|חפר` | the dative of *mu-na-du₃* |
| F5 | U5 | `ba-ta-keš₂-keš₂` | `צרר` | the plunder refrain |
| F6 | HSA | `me-zu maḫ-am₃ lu₂ al nu-um-me` | `ה־מה שלך` | the refrain of Ḫendursaĝa |

### 11.4 Words of these texts
| Sumerian | Hebrew | Note |
|---|---|---|
| *ki-sur-ra*; *e / eg₂ ki-sur-ra*; *na-ru₂-a*; *im-dub-ba* = *in-dub-ba*; *ki … sur* | `גבול`; `סוללת הגבול` (*e* alone `סוללה`); `מצבה`; `תל־הגבול`; `את הארץ תחם` | the border war; *na-ru₂-a* gated; *dub* "heap" is a verb there (`צבר`), so a mound: Nanše is `גבירת תל־הגבול` (B.320). LI 14 has `התחום`: a split for the lead |
| *pad*; *ḫa-lam*; *a₂-zi*; *kar*, *kar-kar*; *dib*; *bala*; *ḫuĝ*; *dam-ḫa-ra … ak* | `עקר`; `איבד`; `אלימות`; `נמלט`, `גזל`; `עבר`; `חצה`; `שָׂכַר`; `מערכה עשה` | EN; the folder's words |
| *guru₇*; *su(g₆)* "repay"; *barag*; *nam-ensi₂*; *šu … ti*; *aga₃-kar₂ sig₁₀*; *gar₃ dar-ra-a* | `כרי`; `שילם`; `דוכן`; `משרת המושל`; `בידו לקח`; `תבוסה השית`; `*הדוף*` | U3 113′ repeats EN |
| *sa-šuš-gal* | `השבכה הגדולה`; *… šuš* `בשבכה הגדולה כיסה` | the loanword's Hebrew: Akk. *šuškallu* `שְׂבָכָה` (2026-10-22) |
| SAḪAR.DU₆.TAG₄ | `תל־עפר` | the mounds over the dead |
| *izi … sum*; *šu … til / bad*; *kug za-gin₃-bi ba-ta-keš₂-keš₂*; *gul*; *pad* | `אש נתן ב־`; `*יד שלח* ב־` (read *bad*, with CDLI: the shrine is in the locative in all twelve copies; ORACC *til* in the note); `את כספו וסַפִּירוֹ / צרר והוציא`; `הרס`; `עקר` | U5: one string for each act (7, 12 and 13 copies); *šub* of a thing `השליך` (`סילק` of an office) |
| *nam-tag / nam-dag*; *nam-dag … -da ak*; *gu₂-na … il₂* | `עוון`; `עוון כלפי … עשה`; `על צווארהּ תישא` | gated |
| *maškim*; *nu-banda₃*; *ugula*; *šagina*; *saĝĝa*; *aĝrig*; *sukkal-maḫ*; *niĝir*; *ensi*; *gudu₄*; *enkud*; *ka-guru₇* | `נציב`; `ממונה`; `מפקח`; `מצביא`; `מנהל־המקדש` (pl. `מנהלי־המקדשים`, CA 51); `סוכן`; `הווזיר הנשגב`; `כרוז`; `השואל`; `כוהן־הַגּוּדוּג`; `הַגּוֹבֶה`; `פקיד הכרי` | |
| *gala*; *ama-er₂-(ke₄)*; *um-ma* | `המקונן`; `אם־הדמעות`; `הזקנה` | the proverbs' `מקונן` (an office on a pay-list), not the laments' transliteration `גָּלָה`: a split by sense, recorded |
| *ama-ar-gi₄*; *ur₅*; *e₂-eš₂*; *šub-lugal (RU-lugal)*; *lu₂ gu-la*; *igi-nu-du₈* | `דרור` [cognate through Akk. *andurāru*: gated]; `חוב`; `בית־האסורים`; `כפוף־המלך`; `האיש הגדול`; `העיוור` (a class of workers) | |
| *inim-bi ka … keš₂* | `את הדבר ההוא בפה קשר עם` | the famous "covenant": `ברית` never (gated); the apparatus names it |
| *niĝ₂-mussa*; *sa₂-dug₄*; *saĝ-e-eš rig₇* | `שי־הכלולות`; `המנחה הקבועה`; `העניק במתנה` | |
| *kas / kaš*; *ninda*; *sila₃*; *ban₂*; *barig*; *gur*; *gu₂*; *giĝ₄*; *dug* | `שכר`; `לחם`; `קב`; `סאה`; `פַּרְסִיכְתּוּ`; `כור`; `כיכר`; `שקל`; `כד` | the law corpus. A numeral is written as a word up to ten, else as Hebrew writes it best |
| *niĝ₂-erim₂*; *si sa₂*; *zid*; *lul* | `רֶשַׁע`; `ישר` (a person), `ערך` (gifts, oxen); `נאמן` / `אמת`; `שקר` | *niĝ₂-erim₂* `רֶשַׁע` as the Cylinders (B xviii 3–5), UN and LI: decided at the first copy (B.243), one word in all seven texts |
| *dab₅*; *šub* (with *-ta-*, or of an offence); *de₆ / tum₃* of a fee; *kar* | `אחז ב־`; `סילק`; `נטל`; `גזל` | the abuse and its undoing in U1: tables in `3-לגש-הקדומה/project.md` |
| *gub-ba* "set"; *uruḫ*; *lu₂-umum-ma*; *nin-dingir*; *mud₃*; *e₂-mi₂*; *addir*; *lu₂ kin-ti*; *zu₂ gub* | `קצוב`; `כוהן־הָאוּרוּח`; `איש־*הָאוּמוּם*`; `כוהנת־הנִינְדִּינְגִּר`; `חבית`; `בית־הנשים`; `משכורת`; `בעלי־המלאכה`; `נשיכה` | *gala-maḫ* `המקונן הנשגב` (Curse of Agade `גָּלָה־מַח`) and *addir* (elsewhere the ferry): splits for the lead |
| *zi-re*; *tak₄*; *kur₂*; *šu bala*; *la₂ / lal*; *laḫ₄*; *us₂* (of herdsmen) | `שבר`; `עזב`; `שינה`; `הפך`; `המעיט`; `הוביל`; `אחריהם הוליך` | statue B's curses; *gul* stays `הרס`; *bur₁₂* `עקר` |
| *lu₂ ur₅-ra*; *ur₅ … duḫ*; *ki nam-erim₂*; *lu₂ zig₃-ga*; *biluda*; *ki-a-naĝ* | `איש־החוב`; `חוב … התיר`; `מקום השבועה`; `מגויס`; `סדרי־הפולחן`; `מקום־השתייה` | |
| *zid₂-dub-dub*; *niĝ₂-ar₃-ra*; *na lu-a* | `קמח־ערימות`; `גריסים`; `אבנים רבות` | *{na₄}na lu-a* (B.191) explains the Cylinders' *ma₂ na-lu-a* (A.xvi.7) |
| *za₃-mi₂-zu dug₃-ga-am₃* | `תהילתך מתוקה!` | every corpus |
| *zag-mu*; *an-bar₇*; *ĝi₆* | `ראשית השנה`-type wording without `ראש השנה` (reserved): `תחילת השנה`; `צהריים`; `לילה` | |

### 11.5 Reserved and gated beside §4–§5 (`lagash_tools.py`)
Never: `ברית`, `נביא`, `מלאך`, `איפה`, `נשך` / `תרבית`, `שמיטה`, `יובל`, `חמס`, `צדק` / `צדיק`, `חסד`, `תורה`, `גאל`, the root קדש. Gated: `יתום` *nu-siki*; `אלמנה` *nu-mu-su* / *nu-ma-kuš*; `דרור` *ama-(ar-)gi₄*; `עוון` *nam-tag* / *nam-dag*; `מצבה` *na-ru₂-a*; `ישר` *si sa₂*; `היכל` *e₂-gal*; and every inherited gate (the canon's Psalm words, the myths', the Cylinders').
