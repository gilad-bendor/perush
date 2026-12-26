# Renderings – the witchcraft-and-incantations corpus (`כשפים-ולחשים/`)

Binding for every translator of the corpus (Maqlû I–VIII and the Ritual Tablet; later texts of the corpus too). Fixed by
the coordinator of Round 3, run 6 (2026-10-21) **before the first line**, from a reading of the whole of Maqlû in eBL
(Abusch's edition, Schwemer's revision) and from the earlier corpora's renderings. Translators **propose** changes in
their section of `1-מקלו/project.md` ("Proposals for the shared renderings"); only the coordinator edits this file.

Precedence where this file is silent: the wisdom corpus (`../ספרות-החכמה-והצדיק-הסובל/renderings.md`: personal religion,
demons, the exorcist), then the Gilgameš corpus (`../אפוס-גילגמש/renderings.md`), then the flood and creation corpora,
then `translation-guidelines.md` §6.7. Check every new Hebrew word against the earlier corpora:
`python3 -I -B ../קולות-היום-יום/kol_tools.py lookup '<Akkadian regex>'` (how a source word was rendered anywhere) and
`python3 -I -B maqlu_tools.py grep '<Hebrew regex>' --all` (where a Hebrew string is already used).

The tags of guidelines §6.4 apply ([cognate], [equivalent], [divergence], [absent]). ★ = checked by `maqlu_tools.py
verify` (FORMULAS, RESERVED, TRAPS, FIXED).

## 0. The text and its voice

Maqlû ("Burning") is the script of one night-and-morning ceremony against witchcraft (the Ritual Tablet gives its acts):
a patient ("I"; `annanna mār annanna`, "so-and-so son of so-and-so") and his exorcist burn figurines of the witch, then
quench the fire, wash, and send the evil away at dawn. Almost every incantation addresses either a god (Nuska, Girra,
Šamaš, the gods of the night) or the witch herself ("you", **fem. sg.**: `-ki`, `attī`), or the witches together
("you", masc. pl. `-kunu`, or fem. pl. `-kina` / `-šina`). Keep the person and gender of every address visible in the
Hebrew (`־ךְ` / `־כֶם` / `־כֶן`), and vocalize the suffix where the unvocalized form is ambiguous.

## 1. Names

Vocalize at the first occurrence in each file; **always** where marked ★ (they read as Hebrew words unvocalized).

| Akkadian | Hebrew | Note |
|---|---|---|
| Maqlû (title; *maqlû* "burning", from *qalû*) | מַקְלוּ | In the colophons `מַקְלוּ`; as a common noun (RT 94 *ašar maqlâ taqlû*) `קְלִיָּה` (with *qalû* = `קָלָה`, §5). |
| Nuska | נוּסְכּוּ | Fire and lamp god, vizier of Enlil; the night's judge. |
| Girra | גִּירָה ★ | Always vocalized (`גירה` = "cud"); wisdom corpus form. Fire itself, as a god. |
| Ea; Asalluḫi; Marduk | אֵאָה; אֲסַלּוּחִי; מַרְדּוּךְ | Asalluḫi = Marduk as exorcist; note the identity at the first occurrence. Marduk: note `מְרֹדָךְ` (ירמיהו נ:ב). |
| Šamaš (god) / *šamšu* (the sun) | שַׁמַשׁ ★ / שֶׁמֶשׁ ★ | Both occur in Maqlû: **always vocalized** (§6.7). |
| Sîn | סִין ★ | |
| Anu; Antu | אָנוּ ★; אַנְתוּ | `אנו` = "we". |
| Enlil; Ninlil | אֶנְלִיל; נִינְלִיל | |
| Bēlet-ilī; Bēlet-ṣēri | בֵּלֶת־אִילִי; בֵּלֶת־צֵרִי | Bēlet-ṣēri "Lady of the steppe", scribe of the netherworld. |
| Ištar; Dumuzi; Nanaya; Kanisurra | אִשְׁתַּר; דּוּמוּזִי; נַנָּיָה; כַּנִיסוּרָּה | Kanisurra *bēlet kaššāpāti* (V 56): note נחום ג:ד `בַּעֲלַת כְּשָׁפִים`. |
| Nergal; Ereškigal; Lugalirra; Meslamtaea | נֵרְגַּל; אֶרֶשְׁכִּיגַל; לוּגַלִירָּה; מֶסְלַמְתַּאֵאָה | |
| Ninurta; Gula | נִינוּרְתָּה; גּוּלָה ★ | `גולה` = "exile". Gula as a star (IV 55) the same. |
| Ningirima; Ningišzida; Siris; Enbilulu; Nintinugga; Ninšiku | נִינְגִּירִימָה; נִינְגִּישְׁזִידָה; סִירִיס; אֶנְבִּילוּלוּ; נִינְתִּינוּגָּה; נִינְשִׁיכּוּ | |
| Tišpak; Uraš; Lugaledinna; Latarak; Muḫra; Papsukkal; Pālil; Ningirsu; Uru | תִּשְׁפַּךְ; אוּרַשׁ; לוּגַלְאֶדִינָּה; לָטָרַק; מוּחְרָה; פַּפְּסוּכַּל; פָּלִיל; נִינְגִּירְסוּ; אוּרוּ | |
| Manzât (the rainbow goddess) | מַנְזָאת | VI 158 / VII 1 *rittī manzât* "my hand is Manzât". |
| Nikkal; Nissaba; Šakkan; Nabû; Šulpaea; Šala(š) | נִיכַּל; נִיסַבָּה; שַׁכַּן ★; נָבוּ ★; שׁוּלְפַּאֵאָה; שָׁלַשׁ | Nissaba also = "flour" (VII 66 *ina nissaba elleti* "with pure Nissaba": keep the name, note "flour"). |
| Gilgameš | גִּלְגָּמֶשׁ | I 38, IV 50: the judge of the dead. |
| the Igigi; the Anunnaki | אִיגִיגִי; אֲנוּנָּכִּי | |
| the *apsû*; Eridu; Ekur; Esagil; Duranki | אַפְּסוּ; אֶרִידוּ; אֵכּוּר; אֵסַגִּיל; דּוּרַנְקִי | |
| the Sages | הַחֲכָמִים (*apkallu* = `חָכָם`) | *sebet apkallū šūt eridu* = `שִׁבְעַת הַחֲכָמִים שֶׁל אֶרִידוּ`; *apkallū ša apsî* = `חַכְמֵי הָאַפְּסוּ`; *apkal ilī* = `חֲכַם הָאֵלִים`. |
| the River (god) *Id* / *nāru* | הַנָּהָר (as a name, with a note at the first occurrence: the River-ordeal god); *nāru* (common) `נָהָר` | `id ellu` = `נָהָר טָהוֹר`. |
| *mušītu* (Night, personified) | הַלַּיְלָה | *ilū mušīti* = `אֵלֵי הַלַּיְלָה` ★ (`אלי` vocalized). *mūšu* (common) = `לַיְלָה`, *urru* = `יוֹם` (*mūša u urra* = `לַיְלָה וְיוֹמָם`). |
| Places: Zabban; Ur; Larsa; Agade; Subartu; Elam; Sutean; Gutean; Lullubean; Ḫanigalbat; Amurru | זַבָּן; אוּר ★; לַרְסָה; אַכַּד; סוּבַּרְתּוּ; עֵילָם (adj. `עֵילָמִי`/`עֵילָמִית`); סוּתִי/סוּתִית; גּוּתִי/גּוּתִית; לוּלּוּבִּי/לוּלּוּבִּית; חָנִיגַלְבַּת; אַמּוּרוּ | Elam: the biblical form (בראשית י:כב). |
| Rivers: Tigris; Euphrates; Baliḫ | חִדֶּקֶל; פְּרָת; בָּלִיחַ | |
| Stars (IV 52–60; VII 47–50): Nimru; Urgulû; Ereqqu; Zuqaqīpu; Šitaddaru; Ḫabaṣīrānu; Šukūdu; *lēʾu*; *gamlu* | נִמְרוּ; אוּרְגוּלּוּ; הָעֲגָלָה; הָעַקְרָב; שִׁתַּדַּרוּ; חַבַּצִירָנוּ; הַחֵץ; הַשּׁוֹר(?); הַמַּקֵּל | A common noun gets Hebrew (Ereqqu "the Wagon", Zuqaqīpu "the Scorpion", Šukūdu "the Arrow" = Sirius), a name is transliterated; the modern constellation in the apparatus. Šitaddaru = Orion: note `כְּסִיל` (איוב ט:ט, עמוס ה:ח) [equivalent]. |

## 2. The witch and her craft (the heart of the corpus)

### 2.1 The practitioners

| Akkadian | Hebrew | Reason |
|---|---|---|
| *kaššāpu* / *kaššāptu* ★ | מְכַשֵּׁף / מְכַשֵּׁפָה | [cognate] ↔ `מְכַשֵּׁפָה לֹא תְחַיֶּה` (שמות כב:יז), `מְכַשֵּׁף` (דברים יח:י). **The key comparison of the corpus.** "my warlock and my witch" = `מְכַשְּׁפִי וּמְכַשֵּׁפָתִי`. |
| *kišpū* ★; *kašāpu* (D *ukaššipanni*) | כְּשָׁפִים; כִּשֵּׁף (`כִּשְּׁפָה אוֹתִי`) | [cognate] ↔ `וּכְשָׁפֶיהָ` (מלכים ב ט:כב), `בְּרֹב כְּשָׁפַיִךְ` (ישעיהו מז:ט); also ישעיהו מז:יב, מיכה ה:יא, נחום ג:ד. *kaššāpūtu* (adj., "bewitched": *aklī kaššāpūti*) = `מְכֻשָּׁף`. |
| *ēpišu* / *ēpištu* ("the doer", the sorcerer) | עוֹשֶׂה / עוֹשָׂה (vocalize when both stand together) | *epēšu* used absolutely = "to do (sorcery)": `עָשָׂה` (`עָשְׂתָה לִי`). One verb for all *epēšu*. |
| *muštēpišu* / *muštēpištu* (Št participle: "the one who has it done") ★ | מְעַשֶּׂה / מְעַשָּׂה – **always vocalized** | Mishnaic `מְעַשֶּׂה` "one who causes another to do" (`גָּדוֹל הַמְעַשֶּׂה יוֹתֵר מִן הָעוֹשֶׂה`). Unvocalized `מעשה` = "deed". *ēpištī u muštēpištī* = `עוֹשָׂתִי וּמְעַשָּׂתִי` (the Akkadian chime kept). *uštēpiš* / *tušēpišī* = `עִשָּׂה` / `עִשִּׂית` (vocalized: "had (it) done"). |
| *sāḫiru* / *sāḫertu* (from *saḫāru* "to turn, go around") | מְסוֹבֵב / מְסוֹבֶבֶת | The "turner" of spells; *saḫāru* = `סוֹבֵב` throughout (II 199 `לֹא סוֹבַבְתִּי אוֹתָהּ וְהִיא סוֹבְבָה אוֹתִי`). Note at first occurrence. |
| *rāḫû* / *rāḫītu*, *raḫḫātu*; *reḫû* "inseminate" ★ | מְעַבֵּר / מְעַבֶּרֶת; עִבֵּר | `עִבֵּר` "impregnate" (איוב כא:י `שׁוֹרוֹ עִבַּר`). **Always vocalized** (`מעברי` = "my crossings"). VII 22 *arahhēka* = `מְעַבֵּר אֲנִי אוֹתְךָ`. |
| *elēnītu* | מַלְשִׁינָה | eBL "deceitful woman / denouncer"; note the uncertainty. |
| *nērtānītu*; *nērtu* | רוֹצַחַת; רֶצַח | |
| *bāʾirtu*, *bayyārtu* ("huntress") | צַיֶּדֶת | ↔ יחזקאל יג:יח `לְצוֹדֵד נְפָשׁוֹת` [equivalent]: the women who hunt souls. |
| *ḫayyāṭītu*; *dayyālītu*; *mūterribtu*; *muttalliktu* | מְרַגֶּלֶת; מְשׁוֹטֶטֶת; הַנִּכְנֶסֶת וְנִכְנֶסֶת; מִתְהַלֶּכֶת | *muttalliktu* (Gtn of *alāku*) = Hithpael `מִתְהַלֶּכֶת` (the stem's function). |
| *āšiptu* | אַשָּׁפִית | fem. of `אַשָּׁף` [cognate] (§3). |
| *eššebû* / *eššebūtu*; *naršindû* / *naršindatu*; *agugillu* / *agugiltu*; *mušlaḫḫu* / *mušlaḫḫatu* | אֶשֶּׁבּוּ / אֶשֶּׁבּוּתוּ; נַרְשִׁנְדּוּ / נַרְשִׁנְדָּתוּ; אַגּוּגִלּוּ / אַגּוּגִלְתּוּ; מוּשְׁלַחּוּ / מוּשְׁלַחָּתוּ | Transliterated: practitioner titles whose functions are only partly known; the note says what is known (*eššebû* an ecstatic, *mušlaḫḫu* a snake charmer: ↔ `קוֹל מְלַחֲשִׁים` (תהלים נח:ו), `לְבַעַל הַלָּשׁוֹן` (קהלת י:יא) [equivalent], in the apparatus). No `מִתְנַבֵּא` (would import 1 Sam 10), no `לוֹחֵשׁ` (reserved for *tû*). |
| *kurgarrû*; *qadištu*; *nadītu*; *kulmašītu*; *ištarītu*; *enu*, *entu* | כּוּרְגַּרָּה; קְדֵשָׁה; נָדִיתוּ; כּוּלְמַשִׁיתוּ; אִשְׁתַּרִית; אֶנְתוּ | the netherworld and everyday-voices corpora; *qadištu* [cognate] ↔ דברים כג:יח. |
| *qumqummatu*; *kuttimmatu*; *qurqurratu*; *kušāpātu* | קוּמְקוּמַּתוּ; כּוּתִּמַּתוּ; צוֹרֶפֶת(?); כּוּשָׁפָתוּ | Transliterate what is unclear; the note gives eBL's guesses. |
| *šābištu*; *lēqītu* (VI 54–55) | הָאוֹסֶפֶת; הַלּוֹקַחַת | *leqû* = `לָקַח` [cognate] (reserved). |

### 2.2 What the witch does (the sorcery nouns)

| Akkadian | Hebrew | Reason |
|---|---|---|
| *ipšu* | מַעֲשֶׂה (pl. `מַעֲשִׂים`) | From *epēšu* = `עָשָׂה`. |
| *epištu*, pl. *epšētu* ("deed, manipulation") | פְּעֻלָּה, `פְּעֻלּוֹת` | Kept apart from *ipšu* (VII 101 *ipšīki epšētīki epšēt ipšīki* = `מַעֲשַׂיִךְ, פְּעֻלּוֹתַיִךְ, פְּעֻלּוֹת מַעֲשַׂיִךְ`). |
| *ruḫû* | רִיר | "spittle" as a spell (UŠ₁₁, the logogram of *ruḫû*, is also "venom"); `רִיר` (שמואל א כא:יד, איוב ו:ו). A note at the first occurrence: the spell is spat; some derive it from *reḫû* "inseminate". |
| *ruʾtu*, *ruʾāti* (saliva) | רֹק | (איוב ז:יט; ישעיהו נ:ו). Kept apart from *ruḫû*. |
| *rusû* | כֶּבֶל | eBL "enchainment" (binding magic). |
| *upšāšû* | מְזִמּוֹת | (תהלים לז:ז `עֹשֶׂה מְזִמּוֹת`). *upšāšû lemnūti* = `מְזִמּוֹת רָעוֹת`. Not `תַּחְבּוּלוֹת` (the root חבל is *ḫabālu*, §2.4). |
| *upīšū* (VIII B+13, B+17: "sorcerous devices") | מַעֲשֵׂי־כְּשָׁפִים? → translator's choice, noted | |
| *bārtu* | מֶרֶד | |
| *amāt lemutti* | דְּבַר רָעָה | *amātu* = `דָּבָר`; *lemuttu* = `רָעָה`; *lemnu* = `רַע`. |
| *râmu* / *zīru* (love- / hate-magic) | אַהֲבָה / שִׂנְאָה | *râmu* = `אָהַב` (law corpus). |
| *zikurrudû* | זִיקוּרוּדָא | Transliterated ("cutting of the throat": magic that cuts off life); note. |
| *dibalû* | עִוּוּת דִּין | ↔ איוב ח:ג `הַאֵל יְעַוֵּת מִשְׁפָּט` [equivalent] (`מִשְׁפָּט` reserved for *šipṭu*). |
| *kadabbedû* | סְתִימַת פֶּה | ("seizing of the mouth", muteness). |
| *šurḫungû* | הַשְׁקָטַת לֵב (2026-10-30 harmonization, was `הַשְׁקָטַת חֵמָה`) | The literal Sumerian *šà-ḫun-ĝá* "heart-calming"; `חֵמָה` is *imtu*'s (III 14, 21); `כַּעַס` is *agāgu*'s, `נִרְגַּע` *pašāḫu*'s. |
| *šabalbalû*; *ṣūd pānī* | שַׁבַּלְבַּלּוּ; סְחַרְחֹרֶת פָּנִים | |
| *šanê ṭēmi*; *ṭēma šunnû* | שִׁנּוּי טַעַם; שִׁנָּה אֶת טַעְמוֹ | **[cognate idiom]** ↔ שמואל א כא:יד `וַיְשַׁנּוֹ אֶת טַעְמוֹ` (David feigning madness), תהלים לד:א: both words and the sense ("madness") match. A deliberate exception to the flood corpus's *ṭēmu* = `דַּעַת` (§6.7), for this idiom only; elsewhere *ṭēmu* by sense. |
| *kipdu*; *kapādu* | מַחֲשָׁבָה; חָשַׁב | *ša ana lemutti ikpudūni* = `אֲשֶׁר לְרָעָה חָשְׁבוּ עָלַי` ↔ בראשית נ:כ `אַתֶּם חֲשַׁבְתֶּם עָלַי רָעָה` [equivalent]; ירמיהו יח:יח. |
| *riksu*; *rakāsu* | קֶשֶׁר; קָשַׁר | ↔ דברים יח:יא `חֹבֵר חָבֶר` [equivalent: binding] (apparatus only). *paṭīra rakāsu* (RT: set up an offering table) = `עָרַךְ` (by sense; a recorded split). |
| *kiṣru*; *kaṣāru* | צְרוֹר; צָרַר | *kiṣrīki kuṣṣurūti* = `צְרוֹרוֹתַיִךְ הַצְּרוּרִים`; *kiṣir libbi* "anger" (lit. "knot of the heart") = `צְרוֹר הַלֵּב`, explained in the note. |
| *kasû* "bind"; *kamû* "capture"; *ebēru* D (*ubbir*) | אָסַר; לָכַד; כָּפַת | |
| *patālu*; *pitiltu* | פָּתַל; פְּתִיל | [cognate] (בראשית ל:ח `נַפְתּוּלֵי … נִפְתַּלְתִּי`). |
| *našpartu* (message) | שְׁלוּחָה | (`שְׁלִיחוּת` is *šipirtu*, wisdom). *mār šipri* = `שָׁלִיחַ`. |
| *ḫabālu*; *ḫābilu*; *ḫablu* / *ḫabiltu* | חָבַל; מְחַבֵּל; חָבוּל / חֲבוּלָה | [cognate] (איוב לד:לא). *anāku lā aḫḫabbil* = `וַאֲנִי לֹא אֵחָבֵל`. |
| Traps and nets (II 162–180, III 156–160): *ḫuḫāru*; *šētu*; *šuškallu*; *gišparru*; *kītu* (reed mat); *kāpu* (rock wall); *pitiltu*; *pitiqtu* (brick course) | מְצוֹדָה; רֶשֶׁת; שְׂבָכָה; פַּח; מַחְצֶלֶת; כֵּף; פְּתִיל; נִדְבָּךְ | The net words of the wisdom corpus and Etana (one Hebrew per lemma since 2026-10-22; gated). *kāpu* ~ `וְכֵפִים` (איוב ל:ו) [cognate?]: note. |

### 2.3 The witch's acts on the victim (I 96–109, IV 13–73, VII 55–61)

*bunnannû* = `תֹּאַר` (↔ שמואל א כח:יד `מַה תָּאֳרוֹ`, the necromancy at En-dor) · *mašālu* D (*umaššilū*) = `הִמְשִׁיל` [cognate] (ישעיהו יד:י `אֵלֵינוּ נִמְשָׁלְתָּ`) · *lānu* = `גִּזְרָה` · *bāltu* = `הָדָר` (until 2026-12-23 `גַּאֲוָה`) · *nabnītu* = `יְצִיר` (changed 2026-10-23: *binûtu* = `מִבְנֶה` as in Gilgameš and Enūma eliš) · *gattu* = `קוֹמָה` · *lamassu* (of a person: his protective spirit, his "image") = `אֵלַת־מָגֵן` (wisdom; the note explains) · *ṣillu* = `צֵל` [cognate] (VI 55 the shadow taken from the wall; ↔ במדבר יד:ט `סָר צִלָּם`) · *paqādu* (hand over) = `הִפְקִיד` [cognate] · *aḫāzu* "marry, betroth" (*ana mīti iḫīrū*: *ḫâru* "choose a bride") — *ḫâru* = `אֵרַשׂ` (by sense; `אָרַשׂ` is *erēšu*'s false friend in the law corpus, so note it) · *nīš libbi* "sexual drive" = `נְשִׂיאַת לֵב` (Tablet I).

### 2.4 Verbs of the ceremony against her

| Akkadian | Hebrew | |
|---|---|---|
| *pašāru* (release, undo), N *ippašer*; *pāširu*; *pišertu* | הִתִּיר (N `הֻתַּר`); מַתִּיר; הַתָּרָה | **By meaning**: Hebrew `פָּשַׁר` does not mean "release"; Gilgameš's *pašāru* = `פָּשַׁר` is for dreams. The cognate is noted at the first occurrence: Aram. `מְפַשַּׁר חֶלְמִין` … `וּמְשָׁרֵא קִטְרִין` (דניאל ה:יב) "interpreter of dreams … who loosens knots". *šammi pišerti* = `צֶמַח הַהַתָּרָה`. |
| *paṭāru* | פָּטַר [cognate] | wisdom. |
| *ḫepû* (break) | שָׁבַר | *rikiski aḫeppe* = `אֶת קִשְׁרֵךְ אֶשְׁבֹּר`. |
| *târu* D; *turru* | הֵשִׁיב [cognate] | *turrat amāssa ana pîša* = `דְּבָרָהּ הוּשַׁב אֶל פִּיהָ`. `שׁוּב` only for *târu* (★ in the earlier corpora; no `שוב ושוב`, write `פעם אחר פעם`). |
| *nabalkutu* (turn over, back); Š | הִתְהַפֵּךְ; הָפַךְ | *kišpūša libbalkitū* = `כְּשָׁפֶיהָ יִתְהַפְּכוּ`. *saḫāpu* N (*dīnša lissaḫip*) = `יֵהָפֵךְ`. |
| *sapāḫu* | הֵפִיץ | (the legends-of-kings corpus: `הֵפִיץ` only for *sapāḫu*). |
| *ḫalāqu* D | אִבֵּד | *muḫalliq raggī* = `מְאַבֵּד הָרְשָׁעִים`. |
| *abātu* D (*muʾabbit*) | הָרַס | Gilgameš (`הורס חומת אבן`). |
| *kašādu* | הִשִּׂיג | *kāšid lemni u ayyābi* = `מַשִּׂיג רָע וְאוֹיֵב`. |
| *dâku* | הָרַג | law corpus (*iddâk* = `יֵהָרֵג`). |
| *mâtu* / *balāṭu*; *bulluṭu* | מֵת [cognate] / חָיָה; חִיָּה | **I 19, II 94, II 197:** `הִיא תָּמוּת וַאֲנִי אֶחְיֶה` ↔ שמות כב:יז `לֹא תְחַיֶּה` (the same D/Piel of "live"; *bulliṭanni* = `חַיֵּנִי`, תהלים קיט). |
| *parāsu* (cut off) / (decide); *purussû* | גָּזַר / הִכְרִיעַ; הַכְרָעָה | By sense since 2026-12-26 (§13.6): *iptaras alaktu* `גָּזְרָה (אֶת) הַהֲלִיכָה`, *taprusī ittīya ilī* `גָּזַרְתְּ מֵעִמִּי אֶת אֵלִי`, *liprus ḫayyattakunu* `יִגְזֹר אֶת אֵימַתְכֶם`, *purussâya purus* `הַכְרַע אֶת הַכְרָעָתִי`. |
| *dīnu*; *diānu*; *dayyānu*; *bēl dīni* | דִּין; דָּן [cognate]; דַּיָּן; בַּעַל דִּין | law corpus; *bēl dīnīya* = `בַּעַל דִּינִי` (the Mishnaic idiom). *dīnī dīni* = `דּוּן אֶת דִּינִי`. |
| *ṭeḫû*; *qerēbu*; *sanāqu* | נִגַּשׁ; קָרַב [cognate]; הִגִּיעַ | (Gilgameš `ויגש`). |
| *epēšu* (sorcery) | עָשָׂה | §2.1. |
| *redû* (pursue) | רָדַף | (by sense; `רָדָה` is not its meaning here). |

## 3. The exorcist, purity and the rite

| Akkadian | Hebrew | |
|---|---|---|
| *āšipu*; *āšipūtu* | אַשָּׁף [cognate] (דניאל א:כ); אַשָּׁפוּת | *bēl āšipūti* = `אֲדוֹן הָאַשָּׁפוּת`. |
| *mašmaššu* | מְלַחֵשׁ | wisdom (↔ ישעיהו ג:ג, תהלים נח:ו [equivalent]). *mašmaš ilī* = `מְלַחֵשׁ הָאֵלִים`. |
| *šiptu* ★; *tû* ★; *tuduqqû* | קֶסֶם; לַחַשׁ; תּוּדוּקּוּ | §6.7 (settled 2026-10-21; Deut 18:10 `קֹסֵם קְסָמִים` in the apparatus at the first occurrence per file). *šipat balāṭi* = `קֶסֶם חַיִּים`; *bēlet šipti* = `בַּעֲלַת הַקֶּסֶם`. |
| *nadû šipta* "cast a spell" | הִשְׁלִיךְ קֶסֶם | (*nadû* = `הִשְׁלִיךְ`; false friend of `נִדָּה`). |
| *manû* (recite, lit. "count") | מָנָה [cognate] | RT *imannu* = `יִמְנֶה` (the note: "recite"). |
| *elēlu*, *ellu*; *ullulu*; *mullilu* | טָהַר, טָהוֹר; טִהֵר; מְטַהֵר | wisdom. |
| *ebēbu*; *ubbubu*; *ebbu* | נָקָה; נִקָּה; צַח | The verb as the wisdom corpus; the adjective *ebbu* = `צַח` as the netherworld corpus decided last (2026-10-22, Nergal and Ereškigal), so that *šamnu ellu šamnu ebbu šamnu namru* (VII 29) keeps three words: `שֶׁמֶן טָהוֹר, שֶׁמֶן צַח, שֶׁמֶן זוֹהֵר`. |
| *zakû* | זָכָה [cognate] | *ētelil ētebib azzaku* = `טָהַרְתִּי, נִקֵּיתִי, זַכּוֹתִי` ↔ ישעיהו א:טז `רַחֲצוּ הִזַּכּוּ`. |
| *qadāšu* D (*quddušu*); *qadištu* | מְקֻדָּשׁ, קִדֵּשׁ [cognate]; קְדֵשָׁה | *id ellu namru quddušu anāku* (III 61) = `נָהָר טָהוֹר, זוֹהֵר מְקֻדָּשׁ – אֲנִי` (Tablet III: *namru* is a second god, "the Bright One" = Šamaš, as III 69, 71 show). (The temple corpus's "no קדש" rule is for Sumerian *kug*.) |
| *mesû* (wash); *mīs pî*; *mīs qātī* | רָחַץ; רְחִיצַת פֶּה; רְחִיצַת יָדַיִם | ↔ `יִרְחֲצוּ אֶת יְדֵיהֶם` (דברים כא:ו), `אֶרְחַץ בְּנִקָּיוֹן כַּפָּי` (תהלים כו:ו) [equivalent]. |
| *salāḫu* (sprinkle) | הִזָּה | ↔ ויקרא יד:ז, טז:יד [equivalent]. |
| *pašāšu* (anoint) | מָשַׁח | (by sense; not cognate). *šamnu* = `שֶׁמֶן` [cognate]. |
| *nigsagilû* (the substitute); *dinānu*; *enû*, *ēnītu*; *maḫāru*, *māḫirtu* | תְּמוּרָה; בִּמְקוֹם (*dinānī* `בִּמְקוֹמִי`); הֶחֱלִיף, מַחֲלִיפָה; קִבֵּל, מְקַבֶּלֶת | ↔ ויקרא כז:י, טז:כב [equivalent]. *arnu* = `עָוֹן` [equivalent]; *zabālu* "bear" = `סָבַל` [cognate] (ישעיהו נג:יא `וַעֲוֹנֹתָם הוּא יִסְבֹּל`). *miḫru* (an ominous encounter) = `פֶּגַע` (`וָפֶגַע`, קהלת ט:יא). |
| *nignakku*; *qutrinnu*; *qutāru* | מַקְטֶרֶת; קְטֹרֶת; קְטֹרֶת (vocalize) | |
| *kidinnu* | אוֹת־הֲגָנָה | (protective emblem). |
| *zisurrû* | זִיסוּרָּא | Transliterated (a circle of flour). |
| KA.INIM.MA (the rubric) ★ | נֻסַּח | §6. |
| *maṣṣartu* (watch) | נְצִירָה | Gilgameš / law. The three watches of I 30: *barārītu*, *qablītu*, *namārītu* = `הָעַרְבִּית, הַתִּיכוֹנָה, הַשַּׁחֲרִית` ↔ שופטים ז:יט `הָאַשְׁמֹרֶת הַתִּיכוֹנָה` [equivalent]. |
| *nīš DN … lū tamâtunu* (V 171–174) | `בְּנֶפֶשׁ DN – הֻשְׁבַּעְתֶּם` | *tamû* D = `הִשְׁבִּיעַ` (everyday corpus); *nīšu* "life" = `נֶפֶשׁ`. *māmītu* = `שְׁבוּעָה` (wisdom). |
| *ilu* "my god" / *ištaru* "my goddess" | אֵלִי ★ / אֵלָתִי ★ | wisdom (always vocalized). *il āli* / *ištar āli* = `אֵל הָעִיר` / `אֵלַת הָעִיר`. |
| *annanna mār annanna ša ilšu annanna ištaršu annannītu* | פְּלוֹנִי בֶּן פְּלוֹנִי, שֶׁאֵלוֹ פְּלוֹנִי וְאֵלָתוֹ פְּלוֹנִית | [equivalent] ↔ רות ד:א `פְּלֹנִי אַלְמֹנִי`. |

## 4. Body, figurines and materials

| Akkadian | Hebrew | |
|---|---|---|
| *ṣalmu* ★ | צֶלֶם | [cognate] ↔ בראשית א:כו–כז, ה:ג; עמוס ה:כו. **One word for every figurine.** `דְּמוּת` never (★: the Gen 1:26 pair stays in the apparatus). *tamšīlu* = `תַּבְנִית` (creation corpus). |
| *lipû* (tallow) ★ | חֵלֶב – **always vocalized** (`חלב` = "milk") | [equivalent] (ויקרא ג). |
| *iškūru* (wax) | דּוֹנַג | ↔ תהלים סח:ג `כְּהִמֵּס דּוֹנַג מִפְּנֵי אֵשׁ` [equivalent], כב:טו. |
| *ṭīdu* ★ | טִיט | [cognate] (reserved). *karāṣu* (pinch off clay) = `קָרַץ` [cognate] ↔ איוב לג:ו `מֵחֹמֶר קֹרַצְתִּי`. |
| *līšu* (dough); *kupsu* (sesame pomace); *ittû* (bitumen); *gaṣṣu* (gypsum); *siparru* (bronze; ZABAR); *erēnu*; *bīnu*; *ēru* (cornel); *maštakal*; *ḫašû*; *kukru*; *nuḫurtu*; *terinnatu*; *sassatu*; *lardu*; *gišimmaru*; *burāšu* | בָּצֵק; גֶּפֶת; חֵמָר; גִּיר; אָרָד (2026-10-30 harmonization, was נְחֹשֶׁת; vocalized at II 38); אֶרֶז; אֵשֶׁל; אֵרוּ (note: cornel); מַשְׁתַּכַּל (note: soapwort); חַשּׁוּ (note: thyme?); כּוּכְּרוּ (note: an aromatic); נוּחוּרְתּוּ (note: asafoetida); אִצְטְרֻבָּל; חָצִיר; נֵרְדְּ [cognate] (שיר השירים א:יב); תָּמָר; בְּרוֹשׁ [cognate] | *ittû* = `חֵמָר` (§6.7: bitumen *iṭṭû* / ESIR = `חֵמָר`); *bīnu* = `אֵשֶׁל` (wisdom); *burāšu* = `בְּרוֹשׁ` (§6.7). Unidentified plants transliterated with eBL's guess in the note. |
| *uḫūlu* (alkali, potash) | בֹּרִית | ↔ ירמיהו ב:כב, מלאכי ג:ב [equivalent]. |
| *ṭābtu* (salt); *kirbān ṭābti* | מֶלַח; גּוּשׁ מֶלַח | |
| *kibrītu* ★ | גָּפְרִית | [cognate] ↔ בראשית יט:כד, דברים כט:כב, איוב יח:טו, תהלים יא:ו. |
| *šārtu* (hair); *sissiktu* (hem); *eper šēpī* (dust of the feet); *ḫuṣābu* (leavings, chips); *ḫimmātu* (sweepings) | שֵׂעָר; כָּנָף (↔ שמואל א כד:ה `כְּנַף הַמְּעִיל` [equivalent]); עֲפַר רַגְלַי (*eperu* = `עָפָר` ★); שְׁיָרִים; אַשְׁפָּה | *sissikta ṣabātu* "seize the hem" (II 27–30) = `אָחַז בִּכְנַף` ↔ זכריה ח:כג [equivalent]. |
| *zumru*; *pagru*; *šīru*; *šerʾānu*; *minâtu*; *mešrêtu* | גּוּף; גְּוִיָּה (of the living: Gilgameš) / `פֶּגֶר` [cognate] where it is a corpse (VIII B+4, ↔ בראשית טו:יא); בָּשָׂר; גִּיד; מִדּוֹת; אֵבָרִים | |
| *libbu*; *kabattu* ★; *kalâtu*; *rēš libbi* | לֵב; כָּבֵד (vocalized); כְּלָיוֹת [cognate]; רֹאשׁ הַלֵּב | |
| *qātu*; *rittu*; *idu*; *aḫu* (arm) | יָד; כַּף; יָד (*idāya* "my arms"); זְרוֹעַ | *rittum-ma rittu* = `כַּף, הוֹ כַּף`. |
| *muḫḫu* ("skull, top"); *ana muḫḫīša u lānīša* | קָדְקֹד; `עַל קָדְקֳדָהּ וְעַל גִּזְרָתָהּ` | ↔ תהלים ז:יז `וְעַל קָדְקֳדוֹ חֲמָסוֹ יֵרֵד` [equivalent]: the spell returns on its maker. |
| *eṭemmu* ★; *mītu*; *qabru*; *kimaḫḫu*; *gulgullu* | אִט – **always vocalized**, pl. `אִטִּים` [cognate] (ישעיהו יט:ג, beside `אֹבוֹת` and `יִדְּעֹנִים`); מֵת [cognate]; קֶבֶר [cognate]; כּוּךְ; גֻּלְגֹּלֶת [cognate] | |
| *erṣetu* (netherworld); *arallû*; *qaqqaru* | הָאָרֶץ (never `שְׁאוֹל` ★); אַרַלּוּ; קַרְקַע [cognate] | VII 142 *pite qaqqaru u muḫur arnīya* ↔ בראשית ד:יא [divergence]. |

## 5. Fire and burning (Maqlû = "Burning")

| Akkadian | Hebrew | |
|---|---|---|
| *qamû* ("burn": the commonest) | בִּעֵר (`בַּעֵר!`; *qāmû* = `מְבַעֵר`) | ↔ שמות כב:ה, דברים יג:ו `וּבִעַרְתָּ הָרָע מִקִּרְבֶּךָ` [equivalent]. |
| *qalû* ("roast, scorch"); *qālû*; *maqlû* | קָלָה [cognate] (law corpus; ירמיהו כט:כב `אֲשֶׁר קָלָם מֶלֶךְ בָּבֶל בָּאֵשׁ`); קוֹלֶה; קְלִיָּה | |
| *šarāpu*; *šurpu* ★ | שָׂרַף [cognate]; שְׂרֵפָה [cognate] | `שׂרף` **only** for *šarāpu* / *šurpu* (II 71 *aqallīšunūti ašarrapšunūti* = `קוֹלֶה אֲנִי אוֹתָם, שׂוֹרֵף אֲנִי אוֹתָם`). |
| *ḫamāṭu* | לָהַט | *zumurki liḫmuṭ* = `יִלְהַט אֶת גּוּפֵךְ`. |
| *bašālu* (*bišlī*); *qâdu* (*qidê*) | בִּשֵּׁל [cognate]; קָדַח [cognate] | III 188 = IV 1 *bišlī bišlī qidê qidê* = `בַּשְּׁלִי, בַּשְּׁלִי, קִדְחִי, קִדְחִי!` ↔ דברים לב:כב `כִּי אֵשׁ קָדְחָה בְאַפִּי`. |
| *napāḫu* (kindle; of the sun: rise) | נָפַח [cognate] / of the sun `זָרַח` (by sense) | |
| *išātu*; *nūru*; *dipāru*; *gizillû*; *tinūru*; *utūnu*; *kinūnu*; *nappaḫu*; *ḫuluppaqqu* | אֵשׁ [cognate]; אוֹר; לַפִּיד; אֲבוּקָה; תַּנּוּר [cognate]; אַתּוּן [cognate] (דניאל ג:ו `אַתּוּן נוּרָא יָקִדְתָּא`); כִּירָה; מַפּוּחַ; חוּלוּפַּקּוּ (a burning vessel; note) | |
| *qutru* | קִיטוֹר | [cognate] ↔ בראשית יט:כח `עָלָה קִיטֹר הָאָרֶץ כְּקִיטֹר הַכִּבְשָׁן`. |
| *laʾmu*; *tumru* | גַּחֶלֶת; רֶמֶץ | ↔ ישעיהו מז:יד `אֵין גַּחֶלֶת לַחְמָם` (Babylon's sorceries in the fire) [equivalent]. |
| *ikkibu* (V 74 *ikkib šamê*) | תּוֹעֵבָה | wisdom (gated). |
| *bullû* (extinguish); *nâḫu* D (quench, calm); *pašāḫu* | כִּבָּה; הֵנִיחַ [cognate נוח]; הִרְגִּיעַ | |
| *ḫâlu*; *zâbu*; *natāku* | נָמַס; זָב [cognate]; נִתַּךְ [cognate] | ★ refrain `הִמַּסּוּ, זוּבוּ וְהִנָּתְכוּ` ↔ יחזקאל כב:כ–כב (melting in the furnace), תהלים סח:ג. |
| Girra's four titles (IV 8 = 75, 105–106 = 121–122): *qāmû qālû kāsû kāšidu ša kaššāpāti* | `מְבַעֵר, קוֹלֶה, אוֹסֵר, מַשִּׂיג הַמְּכַשְּׁפוֹת` | one fixed string (Tablet IV). |
| Girra's epithets: *āriru*; *ezzu*; *qardu* / *qurādu*; *šarḫu*; *gašru*; *rašubbu*; *allallû*; *gitmālu* | הַיּוֹקֵד; הַזּוֹעֵם; הַגִּבּוֹר; הַנֶּהְדָּר; הָעַז; הַנּוֹרָא; הָאַדִּיר; הַשָּׁלֵם? → `הַמֻּשְׁלָם` | `שלם` is gated (§8): *gitmālu* = `הַמֻּשְׁלָם`. *bukru* = `בְּכוֹר` (wisdom; the note: "offspring", §6.7 false friend); *ilittu* = `יְלִיד` [cognate]; *mār* = `בֶּן`. |

## 6. Formulas and refrains (★ = checked by regex)

| Akkadian | Hebrew |
|---|---|
| ÉN at the head of an incantation ★ | `קֶסֶם.` as the first word of the line (`קֶסֶם. צָעַקְתִּי אֲלֵיכֶם, אֵלֵי הַלַּיְלָה,`: *šasû* = `צָעַק`, Tablet I). In the Ritual Tablet, ÉN + incipit = `(אֶת) הַקֶּסֶם "…"` (the incipit quoted in the Hebrew of its incantation). |
| TU₆ ÉN at the end ★ | ` – לַחַשׁ, קֶסֶם.` (the last words of the line). A bare closing ÉN ★ = ` – קֶסֶם.`; `(te) ÉN` = ` – קֶסֶם.` with the *te* in the apparatus. É.NU.RU (VII 177) in the apparatus. |
| KA.INIM.MA UŠ₁₁.BUR₂.RU.DA(.KAM) ★ + material | `נֻסַּח לְהַתָּרַת רִיר: צֶלֶם …` (UŠ₁₁ is the logogram of *ruḫû* = `רִיר`; the note: "the wording for undoing witchcraft"). `ṣalam X ša Y ballu` = `צֶלֶם X הַבָּלוּל בְּ־Y` (*balālu* = `בָּלַל` [cognate]). |
| *ina qibīt (iqbû) DN* | `בְּאִמְרַת DN` / `בָּאִמְרָה אֲשֶׁר אָמַר DN` (*qibītu* = `אִמְרָה`, wisdom). *ina amāt DN* = `בִּדְבַר DN`. |
| *ina qibīt ea šamaš u marduk u rubāti bēlet-ilī* | `בְּאִמְרַת אֵאָה, שַׁמַשׁ וּמַרְדּוּךְ, וְהַשָּׂרָה ★ בֵּלֶת־אִילִי` (*rubû* / *rubātu* = `שַׂר` / `שָׂרָה`; `שרה` always vocalized). |
| *šī limūt-ma anāku lubluṭ* | `הִיא תָּמוּת, וַאֲנִי אֶחְיֶה.` (pl. `הֵם יָמוּתוּ, וַאֲנִי אֶחְיֶה`) |
| *kaššāpīya u kaššāptīya* | `מְכַשְּׁפִי וּמְכַשֵּׁפָתִי` (also *kaššāpī u kaššāptī*); *kaššāpi u kaššāpti* = `מְכַשֵּׁף וּמְכַשֵּׁפָה` |
| *kišpī ruḫê rusê upšāšê lemnūti* | `כְּשָׁפִים, רִיר, כֶּבֶל, מְזִמּוֹת רָעוֹת` |
| *ipšu bārtu amāt lemutti (râmu zīru)* | `מַעֲשֶׂה, מֶרֶד, דְּבַר רָעָה (, אַהֲבָה, שִׂנְאָה)` |
| *lā iṭeḫḫû lā iqarribū (yâši)* | `לֹא יִגְּשׁוּ, לֹא יִקְרְבוּ (אֶל עַצְמִי)` – *yâši* / *kâši* / *kâšunu* (emphatic) = `עַצְמִי` / `עַצְמֵךְ` / `עַצְמְכֶם` with the verb's preposition (`אֵלַי … אֶל עַצְמִי`, `עָלַי עַצְמִי`, `אוֹתָךְ עַצְמֵךְ`). |
| *ḫūlā zūbā u itattukā* | `הִמַּסּוּ, זוּבוּ וְהִנָּתְכוּ!` (indicative *iḫūlū izūbū u ittattukū* = `נָמַסּוּ, זָבוּ וְנִתְּכוּ`) |
| *quturkunu lītelli šamê* | `קִיטוֹרְכֶם יַעֲלֶה הַשָּׁמַיְמָה` |
| *ana muḫḫīša u lānīša lillikū* | `יֵלְכוּ עַל קָדְקֳדָהּ וְעַל גִּזְרָתָהּ` |
| *dīnša lissaḫip-ma dēnī līšir* | `דִּינָהּ יֵהָפֵךְ, וְדִינִי יִישַׁר` (*ešēru* = `יָשַׁר` [cognate], gated) |
| *mimma mala tēpušī … utār ana šāri* | `כָּל אֲשֶׁר עָשִׂית … אָשִׁיב לָרוּחַ` (*šāru* = `רוּחַ`, *meḫû* = `סוּפָה`) |
| *attimannu kaššāptu ša …* | `מִי אַתְּ, מְכַשֵּׁפָה, אֲשֶׁר …`; *attamannu … attimannu* = `מִי אַתָּה … מִי אַתְּ` |
| *ē kaššāptīya elēnītīya* | `הוֹי מְכַשֵּׁפָתִי, מַלְשִׁינָתִי` |
| *tēpušāni tušēpišāni girra lipšur* (IV 13–67, abbreviated `tē(…)` in the edition) | `עֲשִׂיתֶם לִי, עִשִּׂיתֶם ★ לִי – גִּירָה יַתִּיר!` – where the edition writes the refrain in parentheses (abbreviated on the tablet) the Hebrew writes it in full **without** brackets and the apparatus says it is abbreviated. |
| *narbîka lušāpi dalīlīka ludlul* ★ | `אֶת גְּדֻלָּתְךָ אֲגַלֶּה, אֶת תִּפְאַרְתְּךָ אֲפָאֵר` (2026-10-23 harmonization, was `אֶת הִלּוּלֶיךָ אֲהַלֵּל`: *dalālu* = `פֵּאֵר`, *dalīlu* = `תִּפְאֶרֶת`, as Enūma eliš, Ludlul, the prophecies) |
| Colophon *DUB n.KAM maqlû* | `הַלּוּחַ הָרִאשׁוֹן / הַשֵּׁנִי … שֶׁל מַקְלוּ.` (+ the variant incipit-title in the apparatus); VIII *ZAG.TIL.LA.BI.ŠE₃* = `– שָׁלֵם.`; RT *ṭuppi nēpešī ša maqlû* = `לוּחַ הַטֶּקֶס שֶׁל מַקְלוּ` |
| catch-line (the next tablet's first line, at the end of a tablet) | the Hebrew of that first line exactly (the next translator's line: §9 fixes the shared ones). |

## 7. Grammar conventions

- Present-future of the ritual action (the speaker's acts: *aqallu*, *ašarrap*, *usappaḫ*) = participle with the pronoun:
  `קוֹלֶה אֲנִי`, `מֵפִיץ אֲנִי`. Perfect (*ētelil*, *attapaḫ*) = past (`טָהַרְתִּי`, `הִצַּתִּי`). Precative = jussive
  (`יְבַעֵר`, `יִגְזֹר`). Imperative to the witch (fem.): vocalize where needed (`בַּשְּׁלִי`).
- Ventive "to me / against me" (*-nim*, *-am*, *-ni*) with sorcery verbs = `לִי` (`עָשְׂתָה לִי`), with motion verbs `אֵלַי`.
- *-ma* by sense (guidelines §6.3).
- Bracket the Hebrew where N is bracketed (the restoration is the editor's); `[…]` for lost text; a line that is only
  `...` = `> …`.

## 8. Reserved words and traps (checked by `maqlu_tools.py verify`)

- **Never** (apparatus only): `אֱלֹהִים` / `אֱלוֹהַּ`; `שָׂטָן`, `מַלְאָךְ`, `עוֹלָם`; `שְׁאוֹל`; `אוֹב`, `יִדְּעֹנִי`,
  `מְעוֹנֵן`, `תְּרָפִים` (Deut 18:10–11 and 1 Sam 28 words with no Akkadian counterpart); `דְּמוּת`; `עֲזָאזֵל`, `שָׂעִיר`;
  Num 5's `מָרִים` / `מְאָרְרִים` / `סוֹטָה`.
- **Only for their source word:** כשף ★ (*kašāpu* family); `קֶסֶם` (*šiptu*); `לַחַשׁ` / `מְלַחֵשׁ` (*tû* / *mašmaššu*);
  `אַשָּׁף` (*āšipu*); `שְׁבוּעָה` / `הִשְׁבִּיעַ` (*māmītu*, *nīšu*, *tamû*); `שׂרף` (*šarāpu* / *šurpu*); `צֶלֶם` (*ṣalmu*);
  `גָּפְרִית` (*kibrītu*); `טִיט` (*ṭīdu*); `עָפָר` (*eperu*); `טוֹב` (*ṭābu*); `תְּמוּרָה` (*nigsagilû* / *pūḫu*); `כפר`
  (*kuppuru*); `נחש` (a snake word; never "divination"); `חבר` (*tappû*); ארר (*arāru*); `שֵׁד` never for a demon
  (`שדה` needs *ṣēru* / *eqlu*, `שדי` *tulû*).
- **Always vocalized** (TRAPS): `אֵלִי`, `אֵלָתִי`, `אֵלָה`, `אֵלֵי` (gods of); `גִּירָה`; `אָנוּ`; `סִין`; `שַׁמַשׁ` /
  `שֶׁמֶשׁ`; `אוּר`; `גּוּלָה`; `אַלּוּ`; `גַּלּוּ` (*gallû*; unvocalized "they exiled"); `אִט` / `אִטִּים`; `חֵלֶב`;
  `מְעַבֵּר` / `מְעַבֶּרֶת`; `מְעַשֶּׂה` / `מְעַשָּׂה`; `הַשָּׂרָה`; `רֵעַ`; `שַׁכַּן`; `נָבוּ`.

## 9. Fixed lines (repeated across Tablets I–VII; fixed before the parallel drafting)

The coordinator's Hebrew for every line that recurs in another tablet of I–VII (identical or near-identical
normalizations, `maqlu_tools.py pars`), **unvocalized and plene** like every draft (★), with only the always-vocalized
words and first-occurrence names vocalized; the normalization column is eBL's N of each line. **Copy it exactly** (brackets follow your own line's N; niqqud and punctuation are
not compared). A deviation needs `[סטייה מן הקבוע: <reason>]` in the entry's apparatus, and a proposal in `project.md`.
Lines shared only within one tablet are that translator's to keep identical. Tablets VIII and RT copy from the drafted
files (`pars`, `incipits`).

| Lines | Normalization | Hebrew |
|---|---|---|
| I 15 | ēpuš ṣalam kaššāpīya u kaššāptīya | `עשיתי צלם מְכַשְּׁפִי ומכשפתי,` |
| I 75 | ṣalmū kaššāpīya u kaššāptīya | `צלמי מכשפי ומכשפתי,` |
| II 39; III 70 | ša kaššāpīya u kaššāptīya | `של מכשפי ומכשפתי,` |
| VII 154 | annû ša kaššāpīya u kaššāptīya | `זה – של מכשפי ומכשפתי:` |
| I 16; II 40 | ša ēpišīya u muštēpištīya | `של עושי ומְעַשָּׂתִי,` |
| I 76 | ṣalmū ēpišīya u muštēpištīya | `צלמי עושי ומְעַשָּׂתִי,` |
| I 77 | ṣalmū sāhirīya u sāhertīya | `צלמי מְסוֹבְבִי וּמְסוֹבַבְתִּי,` |
| II 41 | ša sāhirīya u sāhertīya | `של מסובבי ומסובבתי,` |
| I 78 | ṣalmū rāhîya u rāhītīya | `צלמי מְעַבְּרִי וּמְעַבַּרְתִּי,` |
| II 42 | ša rāhîya u rāhītīya | `של מְעַבְּרִי וּמְעַבַּרְתִּי,` |
| I 79 | ṣalmū bēl ikkīya u bēlet ikkīya | `צלמי בעל זעפי ובעלת זעפי,` |
| II 43 | ša bēl ikkīya u bēlet ikkīya | `של בעל זעפי ובעלת זעפי,` |
| I 80 | ṣalmū bēl ṣerrīya u bēlet ṣerrīya | `צלמי בעל משטמתי ובעלת משטמתי,` |
| II 44 | ša bēl ṣerrīya u bēlet ṣerrīya | `של בעל משטמתי ובעלת משטמתי,` |
| I 81 | ṣalmū bēl rīdīya u bēlet rīdīya | `צלמי בעל רדיפתי ובעלת רדיפתי,` |
| II 45 | ša bēl rīdīya u bēlet rīdīya | `של בעל רדיפתי ובעלת רדיפתי,` |
| I 82 | ṣalmū bēl dīnīya u bēlet dīnīya | `צלמי בעל דיני ובעלת דיני,` |
| II 46 | ša bēl dīnīya u bēlet dīnīya | `של בעל דיני ובעלת דיני,` |
| I 83 | ṣalm[ū] bēl amātīya u bēlet amātīya | `צלמ[י] בעל דבריי ובעלת דבריי,` |
| II 47 | ša bēl amātīya u bēlet amātīya | `של בעל דבריי ובעלת דבריי,` |
| I 84 | ṣalmū bēl dabābīya u bēlet dabābīya | `צלמי בעל ריבי ובעלת ריבי,` |
| II 48 | ša bēl dabābīya u bēlet dabābīya | `של בעל ריבי ובעלת ריבי,` |
| I 85 | ṣalm[ū] bēl egerrêya u bēlet egerrêya | `צלמ[י] בעל קול־מקרי ובעלת קול־מקרי,` |
| II 49 | ša bēl egerrêya u bēlet egerrêya | `של בעל קול־מקרי ובעלת קול־מקרי,` |
| I 86 | ṣalmū bēl lemuttīya u bēlet lemuttīya | `צלמי בעל רעתי ובעלת רעתי,` |
| II 50 | ša bēl lemuttīya u bēlet lemuttīya | `של בעל רעתי ובעלת רעתי,` |
| I 19 | šī limūt-ma anāku lubluṭ | `היא תמות, ואני אחיה.` |
| II 94 | šunu limūtū-ma anāku lubluṭ | `הם ימותו, ואני אחיה,` |
| II 197; VI 150 | kaššāpta lidūkū-ma anāku lubluṭ | `את המכשפה יהרגו, ואני אחיה.` |
| I 55 | idî šipassu ša apkal ilī marduk | `השליכי את קסמו של חכם האלים, מַרְדּוּךְ.` |
| VI 77 | nadât šipassu ša apkal ilī mard[uk EN₂] | `מושלך קסמו של חכם האלים, מר[דוך – קסם.]` |
| I 88 | ša kišpī ruhê rusî upšāšê lemnūti | `אשר כשפים, ריר, כבל, מזימות רעות,` |
| VI 63 | kišpūša ruhûša rusûša upšāšûša lemnūti | `כן כשפיה, רירה, כבלה, מזימותיה הרעות` |
| VII 52a | kišpī ruhû rusû up[šāšû lemnūti] | `כשפים, ריר, כבל, מז[ימות רעות]` |
| I 89; IV 10 | ipšu bārtu amāt lemutti râmu zīru | `מעשה, מרד, דבר רעה, אהבה, שנאה,` |
| I 90; IV 11 | dibalâ zikurudâ kadabbedâ šurhungâ | `עיוות דין, זִיקוּרוּדָא, סתימת פה, השקטת לב,` |
| I 91 | šabalbalê ṣūd pānī u šanê ṭēmu | `שַׁבַּלְבַּלּוּ, סחרחורת פנים ושינוי טעם` |
| IV 12 | šabalbalâ ṣūd pānī u šanê ṭēmu | `שַׁבַּלְבַּלּוּ, סחרחורת פנים ושינוי טעם` |
| I 111; II 144 | muhalliq raggī zēr kaššāpi u kaššāpti | `מאבד הרשעים, זרע מכשף ומכשפה,` |
| I 112; II 144a | muʾabbit lemnūti attā-ma | `הורס הרעים – אתה הוא.` |
| I 113a | ina ūmu annê ina d[īn]īya izizzammu | `ביום הזה, בד[י]ני עמוד לי!` |
| II 145 | ina ūmi annî ina dīnīya izizzam-ma | `ביום הזה, בדיני עמוד לי,` |
| I 114; II 24; II 108; II 131 | dīnī dīni purussâya purus / dēnī dīni purussâya purus | `דון את דיני, הכרע את הכרעתי!` |
| I 115; II 15; II 109; II 132 | qumu kaššāpī u kaššāptī / qumi kaššāpī u kaššāptī | `בער את מכשפי ומכשפתי,` |
| II 110; IV 140 | girra qumu kaššāpī u kaššāptī / girra qumi kaššāpī u kaššāptī | `גִּירָה, בער את מכשפי ומכשפתי,` |
| II 111; IV 141 | girra quli kaššāpī u kaššāptī | `גִּירָה, קלה את מכשפי ומכשפתי,` |
| I 116; II 133 | akul ayyābīya aruh lemnūtīya | `אכול את אויביי, כלה את מרעיי!` |
| I 139a | [ēpiš kiš]p[ī lemn]ūti ruhê lā ṭābūti | `[עושי כש]פ[ים רע]ים, ריר לא טוב,` |
| II 117 | ēpiš kišpī lemnūti u ruhê lā ṭābūti | `עושי כשפים רעים וריר לא טוב,` |
| I 139b | [ša ana lemutti] ikpudūn[i] yâši | `[אשר לרעה] חשבו [עליי] עצמי:` |
| II 118 | ša ana lemutti ikpudūni yâši | `אשר לרעה חשבו עליי עצמי:` |
| I 140 | hūlā zūbā u itattukā | `המסו, זובו והנתכו!` |
| V 145 | EN₂ hūlā zūbā u ita[t]tukā | `קסם. המסו, זובו והנת[כ]ו!` |
| I 141; V 146 | quturkunu lītelli šamê | `קיטורכם יעלה השמימה,` |
| I 142 | laʾmīkunu liballi šamši | `את גחלתכם תכבה הַשֶּׁמֶשׁ,` |
| V 147 | laʾmēkunu liballi šamšu | `את גחלתכם תכבה הַשֶּׁמֶשׁ,` |
| V 148 | liprus hayyattakunu mār ea mašmaššu | `יגזור את אימתכם בן אֵאָה, המלחש.` |
| I 143 | liprus hayyattakunu mār ea mašmaššu TU₆ EN₂ | `יגזור את אימתכם בן אאה, המלחש – לחש, קסם.` |
| I 144 | EN₂ nuska šurbû mālik ilī rabûti | `קסם. נוּסְכּוּ הנשגב, יועץ האלים הגדולים.` |
| II 1 | EN₂ nuska šurbû mālik ilī rabû[ti] | `קסם. נוּסְכּוּ הנשגב, יועץ האלים הגדו[לים],` |
| II 9 | ina balīka ul iššakkan naptanu ina ekur | `בלעדיך לא תיערך סעודה באֵכּוּר,` |
| VI 120 | ina balīki ul iššakkan naptan ina ekur | `בלעדייך לא תיערך סעודה באכור,` |
| II 18 | KA.INIM.MA U[Š₁₁.BUR₂.R]U.DA ṣalam lipî | `נוסח להתרת ריר: צלם חֵלֶב.` |
| II 76 | KA.INIM.MA UŠ₁₁.BUR₂.RU.DA ṣalam siparri kibrīti | `נוסח להתרת ריר: צלם ארד, גפרית.` |
| II 104 | KA.INIM.MA UŠ₁₁.BUR₂.RU.DA ṣalam siparri | `נוסח להתרת ריר: צלם ארד.` |
| II 126 | [KA.INI]M.MA UŠ₁₁.BUR₂.RU.DA ṣalam līši | `[נוס]ח להתרת ריר: צלם בצק.` |
| II 135 | KA.INIM.MA UŠ₁₁.BUR₂.RU.DA ṣalam ṭīdi | `נוסח להתרת ריר: צלם טיט.` |
| II 149 | KA.INIM.MA UŠ₁₁.BUR₂.RU.DA ṣalam ittî | `נוסח להתרת ריר: צלם חמר.` |
| II 160 | KA.INIM.MA U[Š₁₁.BUR₂.RU.DA] ṣalam kupsi | `נוסח לה[תרת ריר]: צלם גפת.` |
| III 38a | KA.INIM.MA UŠ₁₁.BUR₂.RU.DA.KAM₂ ṣalam lipî himmāti | `נוסח להתרת ריר: צלם חֵלֶב (ו)אשפה.` |
| III 60a | [KA.INIM.M]A UŠ₁₁.BUR₂.RU.DA ṣalam iškūri | `[נוס]ח להתרת ריר: צלם דונג.` |
| II 182 | KA.IN[IM.MA] UŠ₁₁.BUR₂.RU.DA ṣalam ittî ša gaṣṣa ballu | `נוס[ח] להתרת ריר: צלם חמר הבלול בגיר.` |
| II 204 | KA.INIM.MA UŠ₁₁.BUR₂.RU.DA ṣalam ṭīdi ša lipâ ballu | `נוסח להתרת ריר: צלם טיט הבלול בחֵלֶב.` |
| III 87a | [K]A.INIM.MA UŠ₁₁.BUR₂.RU.DA ṣalam ittî ša kibrīta ballu | `[נ]וסח להתרת ריר: צלם חמר הבלול בגפרית.` |
| II 33 | iṣbat īnīya nāṭilāti | `אחזה את עיניי הרואות,` |
| III 93 | aṣbat īnīki nāṭilāti | `אחזתי את עינייך הרואות,` |
| II 34 | iṣbat šēpīya allakāti | `אחזה את רגליי ההולכות,` |
| III 94 | aṣbat šēpīki allakāti | `אחזתי את רגלייך ההולכות,` |
| II 35 | iṣbat birkīya ebberēti | `אחזה את ברכיי העוברות,` |
| III 95 | aṣbat birkīki ebberēti | `אחזתי את ברכייך העוברות,` |
| II 36 | iṣbat ahīya muttabbilāti | `אחזה את זרועותיי הנושאות.` |
| III 96 | aṣbat ahīki muttabbilāti | `אחזתי את זרועותייך הנושאות.` |
| II 105 | EN₂ girra āriru mār ani qardu | `קסם. גִּירָה היוקד, בן אָנוּ הגיבור,` |
| III 179 | u girra āriru mār ani qardu | `וְגִירָה היוקד, בן אָנוּ הגיבור.` |
| IV 79 | u girra āriru mār ani qardu TU₆ EN₂ | `וְגִירָה היוקד, בן אָנוּ הגיבור – לחש, קסם.` |
| II 170; VII 18 | anāku ina qibīt marduk bēl nubatti | `אני – באמרת מַרְדּוּךְ, אדון טקסי הערב,` |
| II 171; VII 19 | u asalluhi bēl āšipūti | `ואֲסַלּוּחִי, אדון האשפות –` |
| VI 57 | [asallu]hi bēl āšipūti | `[אסלו]חי, אדון האשפות,` |
| II 218 | girra ezzu zumurki lihmuṭ | `גִּירָה הזועם ילהט את גופך.` |
| III 30 | girra ezzu zumurki lihmuṭ TU₆ EN₂ | `גִּירָה הזועם ילהט את גופך – לחש, קסם.` |
| II 227 | EN₂ kaššāptu muttallikt[u ša sū]qāti | `קסם. המכשפה, המתהלכת [בשו]וקים.` |
| III 1 | EN₂ kaššāptu muttalliktu ša sūqāti | `קסם. המכשפה, המתהלכת בשווקים,` |
| III 62; VI 86 | ēpišūʾa apkallū ša apsî / ēpišūʾa apkallū ša aps[î] | `עושיי – חכמי האַפְּסוּ,` |
| III 63 | ēpišētūʾa mārāt ani ša šamê | `עושותיי – בנות אָנוּ שבשמים.` |
| VI 87 | ēpišūtūʾa mārāt ani ša šam[ê] | `עושותיי – בנות אָנוּ שבשמ[ים].` |
| III 146 | ēpištu u muštēpištu | `העושה והמְעַשָּׂה!` |
| VI 59 | [ēpi]štu u muštēpištu | `[העוש]ה והמְעַשָּׂה –` |
| IV 152 | [EN₂] ēpištu u muštēpištu | `[קסם.] העושה והמְעַשָּׂה.` |
| V 1 | EN₂ ēpištī u muštēpištī | `קסם. עושתי ומְעַשָּׂתִי` |
| V 26; V 36; V 43 | ēpištī u muštēpištī | `עושתי ומְעַשָּׂתִי –` |
| III 153 | ul iṭehhûni (u) ul iqarribūni yâši (te) EN₂ | `לא יגשו אליי, לא יקרבו אל עצמי – קסם.` |
| VI 64 | lā iṭehhûni lā iqarribūni yâši TU₆ EN₂ | `לא יגשו אליי, לא יקרבו אל עצמי – לחש, קסם.` |
| V 18 | ipša bārtu amāt lemutti lā iṭehhâ lā iqarrub[a y]âši TU₆ EN₂ | `כך מעשה, מרד, דבר רעה – לא יגשו אליי, לא יקרבו [אל ע]צמי – לחש, קסם.` |
| VII 54 | ipšu bārtu amāt lemutt[i] lā iṭehhûni lā iqarrubūni yâši EN₂ | `כך מעשה, מרד, דבר רע[ה] – לא יגשו אליי, לא יקרבו אל עצמי – קסם.` |
| III 171; VI 90 | etellâ kīma nūnī ina mêya / ētellâ kīma nūnī ina mêya | `עולה אני כדגים ממימיי,` |
| III 172; VI 91 | kīma šahî ina rušumtīya / kīma šahî ina rušumdīya | `כחזיר מבוצי,` |
| III 173; VI 92 | kīma maštakal ina ušalli | `כמַשְׁתַּכַּל מן האחו,` |
| III 174; VI 93 | kīma sassati ina ahi atappi | `כחציר משפת התעלה,` |
| III 175; VI 94 | kīma zēr ušî ina ahi tâmti | `כזרע הובנים משפת הים.` |
| III 186; IV 149 | kaššāpu (u) kaššāptu ēpiš(u) u ēpištu / kaššāpu u kaššāptu ēpiš(u) u ēpištu | `מכשף ומכשפה, עוֹשֶׂה וְעוֹשָׂה –` |
| III 188 | EN₂ bišlī bišlī qidê qidê | `קסם. בַּשְּׁלִי, בשלי, קִדְחִי, קדחי!` |
| IV 1 | EN₂ bišlī bišlī qidê qidê | `קסם. בַּשְּׁלִי, בשלי, קִדְחִי, קדחי!` |
| V 5 | usappah kišpīki utār amâtīki ana pîki | `מפיץ אני את כשפייך, משיב את דברייך אל פייך.` |
| VI 44 | asappah kišpīki ut[ār amâtīki ana pîk]i | `מפיץ אני את כשפייך, מש[יב את דברייך אל פי]יך.` |
| V 10; V 131; VII 169 | ina qibīt ea šamaš u marduk u rubāti bēlet-ilī TU₆ EN₂ / ina qibīt ea šamaš u marduk rubāti [bēlet]-ilī TU₆ EN₂ / [ina] qibīt ea šamaš (u) marduk u rubāti bēlet-ilī TU₆ EN₂ | `באמרת אֵאָה, שַׁמַשׁ ומרדוך, והַשָּׂרָה בֵּלֶת־אִילִי – לחש, קסם.` |
| V 111 | ina qibīt ea šamaš (u) [mar]duk u rubāti bēlet-ilī T[U₆ EN₂] | `באמרת אאה, שַׁמַשׁ [ומר]דוך, והַשָּׂרָה בלת־אילי – ל[חש, קסם].` |
| V 52 | terrā kišpūša ana mehê amâtīša ana šāri | `השיבו את כשפיה לסופה, את דבריה לרוח!` |
| VI 29 | [terrā ki]špīša ana mehê amâtīša ana šāri | `[השיבו את כש]פיה לסופה, את דבריה לרוח!` |
| V 80 | usappah urpataki uhalla[q ūmki] | `מפיץ אני את ענניך, מאבד [את סערתך],` |
| VI 50; VII 5 | usappah urpataki uhallaq ūmki | `מפיץ אני את ענניך, מאבד את סערתך,` |
| V 81 | usappah kišpīki š[a ta]kk[imī mūša u urra] | `מפיץ אני את כשפייך א[שר צב]ר[ת (עליי) לילה ויומם],` |
| VII 6 | usappah kišpīki ša takkimī mūša u urra | `מפיץ אני את כשפייך אשר צברת (עליי) לילה ויומם,` |
| V 82 | u našparāt zik[u]r[u]d[â ša taltapparī yâši] | `ואת שלוחות הזי[קו]ר[ו]ד[א אשר שלחת פעם אחר פעם אל עצמי].` |
| VII 7 | u našparāt zikurudâ ša taltapparī yâši | `ואת שלוחות הזִּיקוּרוּדָא אשר שלחת פעם אחר פעם אל עצמי.` |
| V 108 | anāku ina qibīt e[a šar apsî] | `אני – באמרת א[אה, מלך האפסו],` |
| VII 40 | ina qibīt ea šar apsî | `באמרת אאה, מלך האפסו,` |
| V 176; VI 1 | EN₂ enlil qaqqadī pānūʾa ūmu | `קסם. אֶנְלִיל – ראשי, פניי – *יום*,` |
| VI 49 | aziqqak[kim]-ma kīma iltāni amurri | `[נ]ושב אני עלייך כרוח צפון־מערב,` |
| VII 4 | [az]iqqakkim-ma kīma iltāni amurri | `נושב אני על[ייך] כרוח צפון־מערב,` |
| VI 158 | [EN₂ rittī manzât zuqaqīpi] | `[קסם. כפי – מַנְזָאת, העקרב.]` |
| VII 1 | [E]N₂ rittī manzât zuqaqīpi | `[ק]סם. כפי – מַנְזָאת, העקרב.` |

Not fixed here (they differ in the Akkadian: each translator renders them, keeping the shared words): I 145 / IV 153 / VI
159 / VII 179 (colophons: §6); V 99 / VI 144 / VI 153; VI 72–73 / VII 148–149 (*ēkīam* "where?" vs *ē* "do not").

## 9a. Alignment with the corpora finished during this run (2026-10-23)

Before the first line (guidelines §5.2, "align with a corpus finished meanwhile"): the net words (above, §2.2) follow
the wisdom corpus and Etana; *ṣerru* "snake" = `נָחָשׁ` (Etana; II 156, IV 61) – the homonym *ṣerru* "enmity" (*bēl
ṣerri*) keeps `מַשְׂטֵמָה`; *ikkibu* = `תּוֹעֵבָה`; *ebbu* = `צַח`; *aḫu* "arm" = `זְרוֹעַ` (the prophecy corpus too);
*ṣīt šamši* = `מוֹצָא הַשֶּׁמֶשׁ` (Etana); *tamû* G = `נִשְׁבַּע`, D = `הִשְׁבִּיעַ`; *dalālu* = `הִלֵּל` (wisdom: Maqlû's
*dalīlīka ludlul* is Ludlul's own phrase; Enūma eliš and the prophecies have `פֵּאֵר` – a split left for the lead's next
harmonization; settled 2026-10-23: `פֵּאֵר` / `תִּפְאֶרֶת` everywhere). Recorded splits of this corpus: *pašāru* "release" = `הִתִּיר` (Gilgameš's dream-*pašāru* = `פָּשַׁר`);
*redû* "persecute" = `רָדַף` (the Advice's "lead" = `נָהַג`); *pagru* by sense (`גְּוִיָּה` / `פֶּגֶר`).

## 10. Merged proposals (by run)

(Added by the coordinator after each translator.)

### 10.1 Tablet I (2026-10-23; the coordinator's merge of `1-מקלו/project.md` § Tablet I)
- **Accepted:** *šasû* = `צָעַק` (the performative preterite *alsīkunūši* = past `צעקתי`; `קָרָא` is reserved for *nabû* "name",
  II 19 – now checked by script); *dabābu* noun `רִיב`, verb `דִּבֵּר`; *qû* `פִּשְׁתָּן`; *upuntu* `סֹלֶת`; *elēlu*
  `הֵידָד`; *nubû* `נְהִי`; *sipdu* `מִסְפֵּד` [cognate]; *nēberu* `מַעֲבָר`, *kāru* `נָמֵל`, *kalû* "hold back" `כָּלָא`
  [cognate]; *ereb šamši* `מְבוֹא הַשֶּׁמֶשׁ`; *ḫarrānu* `אוֹרַח` (Gilgameš, Etana); *nīš libbi* `נְשִׂיאַת לֵב`; *zenû* D
  `הֶאֱנִיף`; *rimku* `טְבִילָה`, *ramāku* D `הִטְבִּיל`; *luʾʾû* `מְזֹהָם`; *mangu* `נוּקְשׁוּת`; *aklu* `לֶחֶם`;
  *napištu* "life" `חַיִּים`; *annu* `הֵן`; *kīnu* `נֶאֱמָן`; *ṣīru* `נַעֲלֶה`; *tarbītu* `תַּרְבּוּת` [cognate]; *ḫaṭṭu*
  `מַקֵּל` (a staff) / `שַׁרְבִיט` (a sceptre); *mimma lemnu* `כָּל רַע`; *labāṣu* `לַבָּצוּ`; *aḫḫāzu* `אַחָּזוּ`; *lilû* /
  *lilītu* / *ardat-lilî* `לִילוּ` / `לִילִיתוּ` / `עַלְמַת־לִילוּ` (`לִילִית` never: Isa 34:14 in the apparatus, as the
  netherworld corpus reserves it); *ḫâru* `אֵרַשׂ` always vocalized (`אירשו` reads "inherited").
- **Accepted as a sense split:** *šēdu* in a list of hostile demons = `שֵׁדוּ` (transliterated; its cognate `שֵׁד`,
  Deut 32:17, in the apparatus), against the protective *šēdu* = `רוּחַ־מָגֵן` of the wisdom corpus and §6.7.
- **Changed by the coordinator:** *binûtu* = `מִבְנֶה` (Gilgameš, Enūma eliš; I 124 was `בִּנְיַן`), and *nabnītu*
  (VII 58, 65) = `יְצִיר` instead.
- **For the lead's next harmonization:** Ludlul I 105 renders *gerrānu* `מספד`, which is the cognate of *sipdu*.

### 10.2 Tablet II (2026-10-23)
- **Accepted:** the capture words of II 162–180: *kapālu* `גָּלַל`, *saḫāpu* `חִפָּה`, *abātu* G `הָרַס`, *nasāku* `זָרַק`,
  *asurrû* `בִּיב`, *šūšurātu* `טִאטוּא`, *mê musâti* `מֵי רְחִיצָה`; *nabalkutu* "climb over" `דִּלֵּג` (Ps 18:30) beside
  "turn back" `הִתְהַפֵּךְ` (a sense split); *buʾʾû* `חִפֵּשׂ`, *šeʾû* `בִּקֵּשׁ`, *saḫāru* `סוֹבֵב` (the three seeking verbs);
  *nâru* `קָטַל`; *pašāṭu* `מָחָה` (EST); *lapātu* `נָגַע`; *temēru* `טָמַן`; *laqātu* `לִקֵּט`; *egēru* `שִׁלֵּב` /
  `שָׁלוּב`; *šutābulu* `הֵנִיעַ` (not `בִּלְבֵּל`: Gen 11); *ilūtu* `אֵלוּת`; *nindabû* `תְּרוּמַת־לֶחֶם`; *askuppatu*
  `מִפְתָּן`; *ašlāku* `כּוֹבֵס`; *tubkinnu* `עֲרֵמַת זֶבֶל`; *ḫirītu* `חֲפִירָה`; *utūnu* `אַתּוּן` **always vocalized**
  (`אתון` = she-ass; checked by script); *šubtu* `מִשְׁכָּן`; *kayyānu* `תְּמִידִי`; *apu* `אֲגַם`; *nannāru* `נַנָּרוּ`
  (§6.7); the "Hand of X" diseases translated (`יַד־אֵל`, `יַד־אֵלָה`, `יַד־אִט`, `יַד־אֱנוֹשׁוּת`), the opaque ones
  transliterated; the abracadabra of II 150–153 transliterated.
- **Changed by the coordinator:** *šunamerimmakku* (II 61) = `יַד־שְׁבוּעָה` (was `יַד־אָלָה`): *māmītu* = `שְׁבוּעָה` in every
  corpus, and `אלה` collides with `אֵלָה` "goddess"; the `שבועה` gate is now licensed by Sumerian *namerim* too.

### 10.3 Tablet III (2026-10-23)
- **Accepted:** the practitioners' "of …" epithets (III 47–53: *luʾʾû* D `זִהֵם`, *lapātu* D `נִגַּע`, *kamû* `לָכַד`,
  *kasû* `אָסַר` …); the reversal verbs kept apart (III 55–57): *enû* Št `הֶחֱלִיף`, *nabalkutu* Š `הָפַךְ`, *šupêlu*
  `הֵמִיר`; *šumḫuru* `הִפְגִּיעַ` (Isa 53:6); the ten D-stem verbs of III 102–111, each its own Hebrew verb; *makurru*
  `אֳנִיָּה` (`סְפִינָה` stays for *eleppu*); *ṭurru* `חֶבֶל`, *ašlu* `עֲבוֹת`, *markasu* `מוֹסֵרָה` (a split from the flood
  corpus's *markasu* `חֶבֶל`, because Maqlû has both words), *batāqu* `נִתֵּק` (↔ Ps 2:3); *luḫummû* `טִין`; *rābiṣu*
  `רוֹבֵץ` [cognate] (the wisdom corpus's rule, not a transliteration); the colophon's *iškār āšipūti* = `סִדְרַת
  הָאַשָּׁפוּת`. Inside the tablet: 76 = 87, 154 = 180, 155 = 181.
- **A line of II corrected:** II 161 *ēteneppušūni* is a Gtn present (`עושים ועושים לי`), as III 64; IV 115 and RT 68'
  follow it.
- **Rule for the closing formula when only some copies have it** (III 101, 115): the Hebrew follows N; the copies with
  TU₆ ÉN go to a footnote.

### 10.4 Tablet IV (2026-10-23)
- **Accepted:** the refrain IV 13–67 written in full, unbracketed, with a note where the copies abbreviate it; Girra's
  four titles as one string (§5); *pāqidu* `פּוֹקֵד` beside *paqādu* `הִפְקִיד` (the play kept, IV 18); *šikkû*
  `חֻלְדָּה`, *arrabu* `עַכְבָּר` (Lev 11:29), *perurūtu* transliterated; *lulīmu* `יַחְמוּר` (Gilgameš); *šuškunu* (IV
  68–72, "make odious") `הִבְאִישׁ` by sense (Exod 5:21; not a form of `שׂם`); IV 115 feminine `עושות לי, עושות ועושות
  לי` (*ippušā*: the RT translator follows IV 115 at RT 68'); *piṭru* `פֶּטֶר` (Ludlul); *anāku pāširāk* `אני – מתיר
  אני`; *rūʾu* `עָמִית` (Etana's *rūʾūtu* `עֲמִיתוּת`), so *itbāru* `שֻׁתָּף`; *šizbu* `חָלָב` (always vocalized, against
  `חֵלֶב` "tallow"); *burû* `מַפָּץ`; *sirqu* `זְרִיקָה`; *šūbultu* `מִשְׁלוֹחַ`; *arāḫu* `חִסֵּל`; *bâʾu* `שָׁטַף` (of the flood water, IV 151, by sense; elsewhere `צָעַד`, VII 13: 2026-10-23 harmonization, batch C);
  *napāṣu* `נִפֵּץ` [cognate].
- **Settled by the coordinator:** *ḫepû* and *šebēru* both `שָׁבַר` (as in the Gilgameš corpus): *ḫepû* is Maqlû's
  frequent "break" (and *hīp libbi* is a "broken heart"), *šebēru* (IV 94, once) the cognate; the apparatus names the
  Akkadian verb where both stand near each other.

### 10.5 Tablet V (2026-10-23)
- **Accepted:** the method for the plant puns (V 27–35): the plant transliterated (identification in the note), the verb
  in its fixed Hebrew, the sound echo explained per line, no Hebrew pun invented; *errû* `אֶרּוּ` / *ēru* `אֵרוּ` (always
  vocalized: checked by script); Kanisurra *bēlet kaššāpāti* `בַּעֲלַת הַמְּכַשְּׁפוֹת` (Nah 3:4 `בַּעֲלַת כְּשָׁפִים` [cognate],
  with the difference spelled out); KIMIN ("ditto") abbreviations written out in full, unbracketed (as Tablet IV);
  *ina nīši u māmīti* `בנפש ובשבועה`; *ḫīp libbi* `שֵׁבֶר־לֵב`; *nagbu* `מַעֲמַקִּים` (the flood corpus; *mê nagbi*
  `מֵי מַעֲמַקִּים`), so *bēl nagbi* `אֲדוֹן הַמַּעֲמַקִּים`; the six "go away" verbs *isû* `סָר`, *rêqu* `רָחַק`, *bêšu* `זָז`,
  *ḫalāqu* `אָבַד`, *duppuru* `הִסְתַּלֵּק`, *atluku* `לֵךְ`; the boundary verbs *ebēru* `עָבַר`, *etēqu* `חָלַף` (Etana),
  *nabalkutu* `דִּלֵּג`, *erēbu* `נִכְנַס`; a parallel text (KalNAPar1) counts as a copy for the brackets, its pluses go to
  the apparatus only.

### 10.6 Tablet VI (2026-10-23)
- **Accepted:** *takālu* `בָּטַח` (*attakil takālu* `ובטחתי בָּטוֹחַ`, vocalized; the prophecy corpus's *takālu* = `בָּטַח`);
  *zaqāpu* `זָקַף` [cognate]; *ūru* `גַּג`; *bābu* `פֶּתַח`; *kidinnu* `אוֹת־הֲגָנָה`; *bēru* `בֵּרוּ` (always vocalized,
  Etana); *mār šipri* `שָׁלִיחַ` (singular where the writing is); *ulinnu* `חוּט צִבְעוֹנִי`; *sarāqu* `זָרַק` [cognate];
  *naḫāru* D `צִמֵּק` (the *nuḫurtu* pun explained); *šaʾerru* `שַׁאֵרּוּ`; *riḫītu* / *riḫûtu* `וָלָד`; *kaṣāṣu* D `קִצֵּץ`
  (= I 119); *nāsiḫ libbi* `נוֹסֵחַ לֵב` (vocalized: `נוסח` is the rubric's word); *tarbaṣu* `מִרְבָּץ`; *šapāku* (heap)
  `שָׁפַךְ` (2 Sam 20:15); *ṭābtu* `מֶלַח` and *kibrītu* `גָּפְרִית` as the speakers of their own incantations; the
  repeated lines of VI 126–157 identical, punctuation included. VIII 46–49 copy VI 45–46b.

### 10.7 Tablet VII (2026-10-23)
- **Accepted:** words N puts in parentheses (optional, some copies) are `( )` in the Hebrew with a note naming the copies;
  *reḫû* `עִבֵּר` of the speaker's own spell (VII 22–28); *atānu* `אָתוֹן` [cognate], *mūru* `עַיִר`, *armû* `עוֹפְרָה`
  (plene); *ṭuḫḫudu* `דִּשֵּׁן` (Ps 23:5); *riksu* stays `קֶשֶׁר` also for Gula's bandage (VII 42: the witch's knot and the
  healer's bandage are one word); *ṭarādu* `הִבְרִיחַ`; *samāku* `גֵּרֵשׁ`; *ṣubbû* `סָקַר`, *šurruḫu* `פֵּאֵר`, *kanānu* D
  `כָּרַךְ`, *manānu* `מֵיתָר`, *wuʾʾuru* `צִוָּה`; *gimilla gamālu* `גָּמַל … גְּמוּל` [cognate]; *šaḫāṭu* N `נִתְלַשׁ` (=
  V 54); *bāʾirtu* `צַיֶּדֶת`; *šalāpu* `שָׁלַף`; *ruqbūtu* `רִקָּבוֹן`; *muppišūtu* `עוֹשׂוּת`; *idātu* / *ittātu* `סִימָנִים` / `אוֹתוֹת` (as the hymns; until 2026-12-23 both `אוֹתוֹת`); *ṭūb libbi* / *ṭūb šīri* `טוּב לֵב` / `טוּב בָּשָׂר`; *gummuru* `גָּמַר` (Gilgameš);
  *annaku* `אֲנָךְ` (open: Amos 7:7's meaning is disputed); *nīš ili* `נֶפֶשׁ אֵל`.
- **For the lead's next harmonization** [settled 2026-10-23: *nissatu* `יָגוֹן`, *ašuštu* `דַּאֲבוֹן`]: *nissatu* `דַּאֲבוֹן` here (V gave `יָגוֹן` to *ašuštu*) against *nissatu* `יגון`
  in the wisdom corpus and Gilgameš; *gamāru* `כִּלָּה` (prophecy) / `גָּמַר` (Gilgameš, here).

### 10.8 Tablet VIII (2026-10-23)
- **Accepted:** the A+ / B+ fragments explained in the header and intro (eBL numbers each sequence from its own start);
  *qiddatu* / *māḫirtu* `מוֹרַד הַזֶּרֶם` / `מַעֲלֵה הַזֶּרֶם`; *tebû* "depart" `קָם`; *rakāsu riksa* `קָשַׁר קֶשֶׁר`; *šalû*
  "dive" `צָלַל`; *nikiltu* `מְחֻכָּמוֹת` (the cognate `נֵכֶל` in the note); *puluḫtu* `פַּחַד`; *ḫurbāšu* `צְמַרְמֹרֶת`; the
  witch's participles of A+38–A+45 each its own verb (*sekēru* `סָכַר` [cognate], *ḫabālu* `חִבֵּל` [cognate]); *pagru*
  (a corpse) `פֶּגֶר` [cognate], *erû* `נֶשֶׁר`, *zību* `עַיִט` (Gilgameš), *baṣāru* `קָרַע`; *ṣillu* `צֵל` also for the
  reflection in the bowl (RT 175'–177'); *upīšū* `מַעֲבָדִים`; *kušāpu* `כּוּשָׁפּוּ`; KIMIN written out in full.

### 10.9 The Ritual Tablet (2026-10-23)
- **Accepted:** the incipit format `הקסם "…":` (no governing verb) / `את הקסם "…"` (with `ימנה`, `תמנה`, `תכלה`), the
  quotation being the Hebrew of the incantation's first line, cut where the RT cuts it and changed only where the RT's
  wording differs (17', 49', 65', 66', 68' fem., 73', 99', 104', 150', 156', 170'); incantations not in I–VIII translated
  in quotation marks (92' Sumerian, 95', 134'–135', 137', 178'); the materials copied from the rubrics of II–IV; *nēpešu*
  `טֶקֶס`, *marṣu* `חוֹלֶה`, *nappaṭu* `מַחְתָּה`, *kirru* `כַּד`, *namsû* `כִּיּוֹר` (Exod 30:18), *qēmu* `קֶמַח`, *laḫannu*
  `צְלוֹחִית`, *billatu* `בְּלִילָה`, *tābīlu* `תַּבְלִין`, *qilûtu* `הַקָּלוּי`; *qatāru* D `הִקְטִיר`, *karātu* `כָּרַת`,
  *parāku* `שִׂכֵּל`, *buḫḫušu* `בָּחַשׁ`, *barû* `בָּחַן` (wisdom), *sadāru* `סִדֵּר`; *nabāsu* `שָׁנִי`, *tabarru* `צֶמֶר
  אָדֹם`, *pallurtu* `שְׁתִי־וָעֵרֶב`, *gisallû* `מַעֲקֶה`, *qanû ṭābu* `קְנֵה הַטּוֹב` (Jer 6:20), *āsu* `הֲדַס`, *šurmēnu*
  `שׁוּרְבִּין` (§6.7); *burzigallu*, *šukbusu*, *maṣḫatu*, *šaḫarru*, *akalu*, *šubû* transliterated; *riksu* "ritual
  arrangement" `מַעֲרָכָה` (a sense split from `קֶשֶׁר`); *sippu* `מְזוּזָה`. The refrain check exempts RT (it quotes only
  the incipit).
- **Changed by the coordinator:** *paṭīru* (RT 14') = `מַעֲמָד` (was `שֻׁלְחָן`, which is *paššūru* in Gilgameš).

## 11. The 2026-10-23 harmonization (`../harmonization--2026-10-23.md`)
2026-10-23 harmonization (rows 10, 18, 19): *dalālu* → `פֵּאֵר`, *dalīlu* → `תִּפְאֶרֶת`; *nissatu* → `יָגוֹן`, *ašuštu* → `דַּאֲבוֹן`; *bâʾu* → `עָבַר`. Changed lines: II 17, 75, 225 `את הלוליך אהלל` → `את תפארתך אפאר` (the three lines stay identical; II 225 is not in the table: the same formula); V 71, 72 `יגון` (*ašuštu*) → `דאבון`; VII 38 `(ו)הדאבון` → `(ו)היגון`, VII 125 `דאבון` → `יגון` (not in the table: the same *nissatu*); VII 13 `אל יחצו אליי את הפתח` → `אל יעברו אליי את הפתח`; IV 151 `כמי גאות אשטוף אותן` → `כמי גאות אעבור עליהן`; the introductions of V and VII. (The table's "Maqlû I 13, 17, 38, 71, 72, 75" are VII 13, II 17, VII 38, V 71, V 72, II 75.) New overlap inside Maqlû: `עבר` now renders both *bâʾu* (IV 151, VII 13) and *ebēru* (II 35 `העוברות`). `maqlu_tools.py` FORMULAS: the formula *dalīlīka ludlul* = `את תפארתך אפאר` added (§6 ★).

2026-10-23 harmonization, batch C (row 19, revised): *bâʾu* "pass along, go" → `צָעַד` in every corpus; of water "sweep over" `שָׁטַף` (by sense). Changed lines: VII 13 `אל יעברו אליי את הפתח` (batch B; before it `אל יחצו אליי את הפתח`) → `אל יצעדו אליי בפתח` (*bāba* as an accusative of place, `ב־` as Etana's `בשער … – צעדו`); IV 151 `כמי גאות אעבור עליהן` (batch B) → back to `כמי גאות אשטוף אותן`. `עבר` is again *ebēru*'s alone (II 35 `העוברות`): the batch B overlap is gone. No `צעד` for another source word in Maqlû.

- **2026-10-30 harmonization** (`../harmonization--2026-10-30.md`, rows 1, 2, 5): *imtu* "venom" = `חֵמָה` [cognate] (construct `חֲמַת`; was `אֶרֶס`), *šurḫungû* = `הַשְׁקָטַת לֵב` (§2.2; was `הַשְׁקָטַת חֵמָה`). Changed lines: III 14 `בארסה גזרה את ההליכה` → `בחמתה גזרה את ההליכה`; III 21 `את ארסך יגזור` → `את חמתך יגזור`; I 90 = IV 11 `השקטת חמה` → `השקטת לב` (and §9's fixed-lines row); V 59 `את השקטת החמה` → `את השקטת הלב`; their glosses and notes (III 14, 21; I 90; V 59) and project.md's parallels rows III 14, I 90. V 134's note (Prov 15:1 `יָשִׁיב חֵמָה`, "השקטת החמה") describes the proverb, not this line's rendering: unchanged. Row 5: *siparru* (ZABAR) "bronze" = `אָרָד` (§4; vocalized at II 38; was `נְחֹשֶׁת`, which stays copper, *erû* / URUDU, as in RT 141'). Changed lines: II 38 `שני צלמי נחושת שלובים` → `שני צלמי אָרָד שלובים`; II 76 `צלם נחושת, גפרית` → `צלם ארד, גפרית` and II 104 `צלם נחושת` → `צלם ארד` (and §9's fixed-lines rows); II 92 `– של נחושת –` → `– של ארד –`; RT 33' `צלם [נחושת, גפרית]` → `צלם [ארד, גפרית]`, 34' `[צלם נחושת]` → `[צלם ארד]`; their glosses and notes (the materials lists in the notes at I 15 and II 18; II 19, 31 (*lilissu*), 38, 39, 71, 76, 77, 92, 104; RT 33', 34'), the Tablet II introduction's list of materials, project.md's RT note.
- **2026-11-15 harmonization (after Round 8)** (`../reports/round-8/harmonization-batch-B.md`): *nakāru* Dt "be changed" = `הוּמַר` (Enūma eliš II 161 `לא יוּמַר`; `שִׁנָּה` is *šanû*'s): I 120 `אשר לא תשונה` → `אשר לא תוּמַר`.

**2026-12-22 harmonization (after Round 10):** *unnīnu* `שוועה` (was `תחנונים`): VIII A+40; *tuqumtu* `תגרה` (was `מלחמה`, which is *tāḫāzu*'s): VI 41, VIII 22, 24.

## 12. The pre-canonical incantations (Round 12 run 6, 2026-12-23; `2-הקסמים-הקדומים/`)

Old Akkadian, Old Assyrian and Old Babylonian incantations, 92 texts from SEAL, seven to thirteen centuries older than our copies of
Maqlû. §1–§11 bind them; the love incantations (`../קולות-היום-יום/renderings.md` §3.1, §9) and the Old Babylonian hymns
(`../הימנונות-ותפילות-אכדיים/renderings.md` §1–§2, §6) bind where this file is silent; guidelines §6.7 wins over all. Fixed by the
coordinator **before the first line**. A row marked *(draft)* is "look for", never "translate as": the translator reads the
transliteration first, may revise it at its first occurrence with a reason, and after the merge (§12.5) it binds.
In a `>` line everything is **plene and unvocalized**, but for first-occurrence names, the ★ words and words that read as another word.

### 12.1 Names (★ = vocalized at every occurrence)
| Source | Hebrew | Note |
|---|---|---|
| Asalluḫi / Asarluḫi; Enki; Ea; Marduk; Enlil; Anu ★; Antu; Sîn ★; Šamaš ★ (the sun `שֶׁמֶשׁ` ★) | אֲסַלּוּחִי; אֶנְקִי; אֵאָה; מַרְדּוּךְ; אֶנְלִיל; אָנוּ; אַנְתּוּ; סִין; שַׁמַשׁ | one form for the two spellings |
| Ningirim(a) (Nigirim, Nin-girima, dNin-níg-erím-me) | נִינְגִּירִימָה | the lady of incantations; Maqlû's form |
| Ninkilil (OA *Ni-ki-li-il₅*), Ninkilim | נִינְכִּילִיל; נִינְכִּילִים | the same god or goddess, "lord of incantations" in Assyria: the text's own form, a note |
| Gula ★; Damu ★; Ninkarrak; Bēlet-ilī | גּוּלָה; דָּמוּ ("his blood"); נִינְכַּרַּכּ; בֵּלֶת־אִילִי | the healers and the midwife |
| Šakkan / Sumuqan ★; Adad; Nisaba; Nergal; Erra ★; Ištar; Dumuzi; Nanše; Annunītu; Ningirsu; Gilgameš; Enkidu | שַׁכַּן; אֲדַד; נִיסַבָּה; נֵרְגַּל; אֶרָּה; אִשְׁתַּר; דּוּמוּזִי; נַנְשֶׁה; אֲנוּנִיתוּ; נִינְגִּירְסוּ; גִּלְגָּמֶשׁ; אֶנְקִידוּ | |
| Laḫmu; Dūru; the River; the Mountain (*Ḫursānu*) as gods | לַחְמוּ ★; דּוּרוּ; הַנָּהָר; חוּרְסָנוּ | |
| Lamaštu; lilû, lilītu, (w)ardat-lilî; aḫḫāzu; rābiṣu; utukku; asakku; *eṭemmu* ★; the *kusarikkum* | לַמַשְׁתּוּ; לִילוּ, לִילִיתוּ, עַלְמַת־לִילוּ; אַחָּזוּ; רוֹבֵץ; אוּטוּכּוּ; אַסַּכּוּ; אִט; כּוּסָרִיכּוּ | `לילית` never (Isa 34:14 in the apparatus) |
| Eridu; the Apsû; the Tigris; the Ulāya ★; the Araḫtu; Magan ★; Tilmun; Elam | אֶרִידוּ; הָאַפְּסוּ; חִדֶּקֶל; אוּלַי; אֲרַחְתּוּ; מָגָן; דִּלְמוּן; עֵילָם | the Ulāya = `אוּבַל אוּלָי` (דניאל ח:ב) [cognate name]; unvocalized "perhaps" |

### 12.2 Words
| Akkadian | Hebrew | Reason |
|---|---|---|
| *šiptu*; TU₆, *tû*; ÉN | קסם; לחש; קסם | §3, §6 |
| *nadû šipta*; *liqû / maḫāru* of a spell | השליך קסם; לקח / קיבל | the god "throws" the spell, the speaker "takes" it |
| *(w)ašāpu* "enchant" | אִשֵּׁף ★ | [cognate] of `אַשָּׁף` (Dan 1:20): a verb Hebrew lacks, kept visible; one footnote per theme |
| *reḫû* (seed, sleep, a spell) | עִבֵּר ★ (`מְעַבֵּר אני את עצמי`) | §2.1; *nīlu* "semen" `זרע` [equivalent], beside *zēru* `זרע` [cognate]: name the lemma in the note |
| *libbu* | לב | [cognate]. **Always `לב`**, also where the English has "belly, stomach": Akkadian has one word for the heart and the inside of the body. A footnote at the head of the theme. *karšu* `כרס` [cognate]; ŠÀ.GIG *(draft)* `לב חולה` |
| *šāru*; *emēru* "bloat"; *šuburru*; *qinnatu* | רוח; תפח; עכוז; אחוריים | wind is wind, in the sky and in the gut |
| *šammu* (*ša libbi*) | עשב (של הלב) | §6.7, Gilgameš, Etana |
| *īnu*; *īnum lemuttum*; igi-ḫul | עין; עין רעה; עין רעה | feminine; [equivalent] ↔ Prov 23:6 `רַע עָיִן`. The later Hebrew `עין הרע` in the note |
| *nišku*, *našāku*; *ziqtu*, *zaqātu*; *mīrānu* | נשיכה, נשך [cognate]; עקיצה, עקץ; גור | |
| *zuqiqīpu*; *qarnu*; *zibbatu*; *imtu* | עקרב; קרן [cognate]; זנב [cognate]; חמה (`חמת־`) [cognate] | *aqrabu* is the Akkadian cognate of `עקרב`; this is another word |
| *ṣēru*, MUŠ; *bašmu*; other snake names | נחש; פתן [cognate]; transcribed, the sense in the note | |
| *ṣerru* "door pivot" ★ | צִיר | [cognate] ↔ Prov 26:14 |
| *tūltu*; *zubbu* | תולעת; זבוב | [cognate]s |
| *arḫu*, *littu*, *būrtu*; *alādu*; *erû* "be pregnant" | פרה; ילד [cognate]; הרה [cognate] | |
| *šassūru*, *rēmu* "womb"; *mû ša naʾāki*; *mû ša reḫûti* | רחם; מי הבעילה *(draft)*; מי העיבור *(draft)* | *niāku* `בא על` (law) |
| *eṣemtu*; *šīru*; *šerʾānu*; *lillidu* | עצם; בשר; גיד; צאצא | [cognate] ↔ Job 10:11 `וּבַעֲצָמוֹת וְגִידִים תְּסֹכְכֵנִי`: in the note |
| *tiāmtu*; *ayabba* | ים; האיבה? *(draft: one word apart from ים)* | [cognate] of `תהום` in the note |
| *šigaru*; *sikkūru*; *daltu*; *sippu*; *askuppu* | סוגר [cognate]; בריח; דלת [cognate]; מזוזה; מפתן | |
| *ṣeḫru*; *laʾû*; *šerru*; *ṣuḫāru*; *tārītu*; *mušēniqtu* | קטן; פעוט; עולל; נער; אומנת; מינקת [cognate] | the four small-child words stay apart |
| *eṭlu*; *(w)ardatu*; *mēlultu*, *mēlulu* | עלם; עלמה; משחק, שיחק | the pair of the "seizing" lists |
| *sūqu*; *sulû* / *šulû*; *urḫu*; *padānu*; *ḫarrānu* | שוק (pl. שווקים) [cognate]; רחוב; דרך; שביל; אורח | Maqlû for *sūqu* |
| *tarbaṣu*; *supūru*; *rubṣu*; *narbāṣu*; *rabāṣu* | מרבץ; דיר; רֵבֶץ; מקום רביצה; רבץ | [cognate]s: one root, as in Akkadian |
| *alpu*; *immeru*; *puḫādu*, *kalūmu*; *enzu*; *šaḫû*; *imēru*; *būlu*; *ṣēnu* | שור; כבש; טלה, שה? *(draft)*; עז [cognate]; חזיר; חמור [cognate]; בהמה; צאן [cognate] | |
| *rīmu*; *nēšu*, *labbu*, *labbatu*; *barbaru*, *barbartu* | ראם [cognate]; אריה; לביא, לביאה [cognate]; זאב, זאבה | |
| *ṣabātu*; *aḫāzu* | אחז; אחז, or תפס for *ṣabātu* in a text that has both | §6.7: the disease, the eye, the plant "seize" |
| *(w)uššuru*; *paṭāru*; *pašāru* | שילח; פטר [cognate]; התיר | the "release" of the belly texts is *wuššuru* |
| *balāṭu*, *libluṭ*; *mâtu*, *limūt* | חיה, יחיה; מת, ימות | ↔ Exod 22:17 as in Maqlû |
| *tamû* D; *māmītu*; *nīšu* | השביע; שבועה; נפש | §3 |
| *uzzu(m)*; *agāgu* | זעם; קצף | one Hebrew per anger lemma |
| *išātu*; *ḫamāṭu* D / Dt *(uḫtammiṭ)*; *balû* D | אש [cognate]; להט (`הלהיט`); כיבה | "fever" is `אש`: the note says so |
| *miqtu*; *šuruppû*; *simmu (matqu)*; *ekketu*; *di'u*; *sāmānu*, *ašû*, *sikkatu* and the other opaque names | נפילה; צמרמורת *(draft)*; פצע (מתוק); גרדת *(draft)*; כאב־ראש; transcribed | a transparent name is translated, an opaque one transcribed, the same in all the lists. **The first copy of the list (DS1) fixes one table** in `project.md` |
| *kikiṭṭû*, *nēpešu*; *teppeš* … | טקס; תעשה … | §10.9; instructions: the Hebrew future 2nd person |
| *marṣu*; *marāṣu*; *awīlu*, *awīlūtu* | חולה; חלה; אדם, אנושות | `אנוש` never |
| *annanna mār annanna, ša ilšu annanna, ištaršu annannītum* | פלוני בן פלוני, שֶׁאֵלוֹ פלוני וְאֵלָתוֹ פלונית | §3 |

### 12.3 Formulas (★ = checked by `FORMULAS` in `incant_tools.py`, every copy counted by `formulas`)
| Akkadian | Hebrew |
|---|---|
| *šiptum ul yattum/yâtum* ★ (OA *lā iattum*; *ula iatum*), *šipat DN* | `הקסם אינו שלי: קסם DN` (LOVE's string); on two lines the break stays: `הקסם אינו שלי:` / `קסם DN,` |
| *DN iddī(-ma) anāku elqe / amḫur* | `DN השליך(ה), ואני לקחתי / קיבלתי` |
| *šiptam addīkum / liddīkum / luddīkum* | `קסם השלכתי עליך` / `ישליך עליך … קסם` / `אשליך נא עליך קסם` |
| TU₆ ÉN É.NU.RU, *tu-en-ni-in-nu-ri* ★ (its own line) | `לחש, קסם, אֵנוּרוּ.` – ÉN É.NU.RU alone: `קסם, אנורו.`; vocalized once per file. É.NU.RU is a Sumerian name of uncertain sense: a note, no translation |
| KA.INIM.MA … ★ | `נוסח ל…`: *munus ù-tu-da-kam* `נוסח לאישה היולדת.`; *lú-tur ír-šeš₄-a-kam* `נוסח לתינוק הבוכה.`; *ur-gi₇-ra(-kam)* `נוסח לכלב.`; *ur-gi₇ ti-la(-kam)* `נוסח להחיות מן הכלב.`; *gír-tab* `נוסח לעקרב.`; *dab₅-bé-da-kam* `נוסח ללכידת עקרב.`; *igi-ḫul-a-kam* `נוסח לעין רעה.`; *šà-gig-ga* `נוסח ללב חולה.` |
| *mannam lušpur u luwaʾʾer (ana)* ★ | `את מי אשלח ואצווה (אל)` – word by word ↔ `אֶת מִי אֶשְׁלַח וּמִי יֵלֶךְ לָנוּ` (ישעיהו ו:ח) [equivalent]: in the apparatus, once per theme |
| *mārāt Anim sebe u sebe* ★; OA *mārāt / amâtim ša Šassūrātim sebettu* | `בנות אָנוּ, שבע ושבע`; their gold jars and lapis pots, "let them draw for me pure water of the sea, let them sprinkle, let them put out": one string for every copy |
| *utammīka / utammīki DN* ★ | `השבעתיך ב־DN` (fem. `השבעתיךְ`); OA *tamuʾāti DN* ★ `מושבעת את ב־DN` |
| *ina pīšu naši nīlšu, ašar iššuku mārašu īzib* | `בפיו נושא הוא את זרעו: מקום אשר נשך – את בנו עזב.` *(draft; the first copy fixes it, each variant verb shown)* |
| *lillik … libluṭ, … limūt*; *kalbum limūt-ma awīlum libluṭ* | `הכלב ימות, והאדם יחיה` |
| *šumma zikar … šumma sinnišat …* (birth) | `אם זכר הוא – … אם נקבה היא – …` |
| *kīma dādīm šūṣi ramānka* | `כילד אהוב הוצא את עצמך!` *(draft)* |
| *šammam ša libbi(m) Šamaš ušēbiram; libbi X iṣṣabat … uššer libbi X* | the seizing list and the releasing list: the same nouns in the same words |
| the "Marduk–Ea" dialogue: *mīnam lā tīdē, mīnam luṣṣibkum; ša anāku īdû atta tīde* | `מה אינך יודע? מה אוסיף לך? אשר אני יודע – אתה יודע, ואשר אתה יודע – אני יודע` |
| *ezzet, šamrat, ilat, namurrat, barbarat, mārat Anim* (Lamaštu) | `זועמת היא, …`: one Hebrew adjective per stative, the same in LM4 and LM5 |
| lines in no known language, Sumerian written by ear | transcribed in Hebrew letters inside « », `«…»`; a Sumerian line that is understood is translated with `{שומרית: …}` |

### 12.4 Reserved for the apparatus (never in a `>` line; checked)
Besides §8 and the hymns' §4: `גולם`, `רוקם`, `תחתיות` (Ps 139:15–16), `משבר` (2 Kgs 19:3); `צרעת`, `שחין`, `אבעבועות`, `קטב`, `רשף`, `שחפת`, `קדחת`, `מגפה`,
`נגף` (Exod 9, Lev 13, Deut 28, Ps 91); `נחש הנחושת`, `נחש שרף` (Num 21); `לילית`; `שעיר`, `עזאזל`; `עולם`, `שאול`, `אלוהים`. The comparisons belong
in **הקבלה**. **Traps:** `דָּמוּ`, `גּוּלָה`, `שַׁכַּן`, `אוּלַי`, `צִיר`, `אֶרָּה`, `אִט`, `אַלּוּ`, `אֵלִי`, `אָנוּ`, `סִין`, `שַׁמַשׁ` / `שֶׁמֶשׁ`, `חָלָב` / `חֵלֶב`, `מְעַבֵּר`.

### 12.5 Merged from the parts
(The coordinator adds one record per part.)
- **Part 1 (BR, BB, LM), 2026-12-23.** The "Proposals" of `2-הקסמים-הקדומים/project.md` (Part 1: fixed strings, words, names) are **accepted as written and bind**. They revise §12.2–§12.3: *ayabba* `אַיַּבָּה` ★; *kīma dādim* `כאהוב`;
  *sarāqu* of tears `זילף`; *kapāru* "wipe" `קינח`; the double stem of a Gtn shown by doubling. Decided: ***ašar* + clause = `מקום אשר`**, so the dog formula is `מקום אשר נשך – את בנו עזב`; *anzanuzû* transcribed (`תהום` only in the apparatus); names
  vocalized at their first occurrence **in each text**.
- **Part 2 (EE, DG, SC, SN), 2026-12-23.** The "Proposals" of `project.md` (Part 2) are **accepted as written and bind**. Decided: *šuppatu* "rushes" `אגמון` (`סוף`, `גומא` are Exod 2's: the apparatus); *ṣabātu* = `תפס` in a text that also has *aḫāzu* (BB1.19–20 changed).
- **Part 3 (GA, WM, FH), 2026-12-23.** The "Proposals" of `project.md` (Part 3) are **accepted as written and bind**; the seizing / releasing table of GA1–GA3 is there. The plant list, the "Marduk–Ea" dialogue and the chain of *walādu* are fixed strings.
- **Part 4 (DS, AN), 2026-12-23** (a second translator). The "Proposals" of `project.md` (Part 4), with the table of the diseases, are **accepted as written and bind**. Decided: *šuruppû* `צינה` (as Maqlû V); *inūma ilū awīlum* keeps Atra-ḫasīs's `כש` (AN9), elsewhere `כאשר`.
- **Review R1 (BR, BB, LM, EE), 2026-12-23.** It binds: *mašqû* `מקום ההשקיה` (EE1.10; was `משקה`). Decided by the coordinator, splits by sense: *kapāru* D "wipe (a newborn)" `קינח`, beside the hymns' `כיפר` for the mouth (Isa 6:7); *šagīmu* of a house `הומה`, of a lion `שואג`; the theme is `העין הרעה`, as the lines.
- **Review R2 (DG, SC, SN, WM, FH), 2026-12-23.** It binds, over Part 3's words: *kīma* + infinitive `כמו ב־`; *awātu* pl. "lawsuit" `דברים`; *mutūtu* `גבריות`; *šuppu* transcribed. The coordinator: *dalāpu* G `ער` (FH1.6–7; `נודדת שנתו` would write Gen 31:40 into the line); *qibiā(-ma)* always `אִמְרוּ`, vocalized.
- **Review R3 (GA, DS), 2026-12-23.** It binds, over Part 4's decision on DS2.28: the god of *utammīka DN* is always the accusative "by", so `השבעתיך בשַׁמַשׁ הגיבור`; *talīmu* `אח` (Gilgameš, wisdom), *māšu* `תאום`; *lêmu* `בלע`; *mār ilī* of the wind `בן אלים`.
- **Review R4 (AN; the whole), 2026-12-23.** It binds: `סִיכַּתּוּ`, `אַשּׁוּ`, `מֶרְחוּ`, `נִיטוּ`, `שַׁשַּׁטוּ`, `שַׁוִינוּ`, `שַׁגְבָּנוּ` ★ (always vocalized); *akī lā* + perfect `איך לא` (over Part 4's `שלא`); *kannu* II `רצועה` (I `כַּן`); *keppû* `חבל־קפיצה` (Gilgameš); *urṣu* `מדוכה`; *appatu* `מושכות`; *šērtu* `אשמה`;
  *dakāšu* `דחק`. Splits by sense, recorded: *redû* `רדף` / `מלווה` / `נהג`; *nagāšu* `הלך אל`, Gtn `הולך והולך`; *ṣītu* `מוצא` / `*חום־השמש*`. A page's **vocabulary by line** in SEAL (`node-<N>.md`, "Catalogue") glosses words that have no line lemma: look there before calling a word opaque.

**2026-12-23 harmonization (after Round 12):** *bāštu* / *bāltu* `הדר` (was `גאווה`): Maqlû VII 57, 64, 172, VIII B+9, AN2.8 (beside it *šurruḫu* keeps `פיאר`, VII 57, 65); *idāti ittāti* `סימנים, אותות`: VII 118; *hengallaša* `שִׁפְעָתָהּ`: VII 77e, 136; *qimmatu* of a person `תלתלים`: VI 97, 101 (of a tree `צמרת`, I 21); *šitammuru* `העריץ`: VI 125. Kept: *sūqu* `שוק` [cognate] beside *rebītu* `רחוב` (Maqlû) and *sulû* `מסילה` (Maqlû) / `רחוב` (the old incantations); *kapāru* `קינח` / `כיפר` by sense; *anzanuzû* transcribed (`reports/round-12/harmonization-batch-A.md`).

## 13. Three ritual texts (Round 14 run 5, 2026-12-25; projects 3–5)

`3-בית-מסרי/` (key BM, our composite of the tablets, 297 lines), `4-פניית-מרדוך-לשדים/` (MA, eBL, 245), `5-טקס-האכיתו/` (AK, SEAL's four tablets, 340). §1–§12 bind them; then
`../הימנונות-ותפילות-אכדיים/renderings.md` (§2, §4, §7: Marduk, the prayers), `../סיפורי-הבריאה-המסופוטמיים/renderings.md` (Enūma eliš), `../ספרות-החכמה-והצדיק-הסובל/renderings.md`; guidelines §6.7 wins over all.
Fixed by the coordinator **before the first line**. *(draft)* = "look for", never "translate as": the translator reads the transliteration first and may revise it at its first copy, with a reason.

### 13.1 Names (★ = vocalized at every occurrence; the rest at the first occurrence in a key)
| Source | Hebrew | Note |
|---|---|---|
| Asalluḫi; Marduk; Ea / {d}BE; Enki; Šamaš ★; Sîn ★; Nuska; Girra ★ ({d}GIŠ.BAR, BIL.GI); Nergal ({d}U.GUR, GIR₃.UNUG.GAL); Ereškigal; Ninurta; Gula ★; Ištar; Adad; Bēlet-ilī; Bēlet-ṣēri | אֲסַלּוּחִי; מַרְדּוּךְ; אֵאָה; אֶנְקִי; שַׁמַשׁ; סִין; נוּסְכּוּ; גִּירָה; נֵרְגַּל; אֶרֶשְׁכִּיגַל; נִינוּרְתָּה; גּוּלָה; אִשְׁתַּר; אֲדַד; בֵּלֶת־אִילִי; בֵּלֶת־צֵרִי | as §1 |
| Lugalgirra; Meslamtaea; Narudu; Išum ★; Ningirim(a); Kusu ★; Ninagal; Ningublaga; Šulšagana; Ningišzida; Bidu / Nedu ★; Lulal; Latarak; Ḫendursaga; Usmû / Ara; Madānu; Namtar; Allatu; Laḫmu ★, Laḫāmu; Enkummaḫ | לוּגַלִירָּה; מֶסְלַמְתַּאֵאָה; נָרוּדוּ; אִישׁוּם; נִינְגִּירִימָה; כּוּסוּ ("his cup"); נִינַגַל; נִינְגּוּבְּלַגָּה; שׁוּלְשַׁגַּנָּה; נִינְגִּישְׁזִידָה; בִּידוּ ("in his hand") / נֵדוּ; לוּלַל; לָטָרַק; חֶנְדּוּרְסַגָּה; אוּסְמוּ / אָרָה; מַדָּאנוּ; נַמְתָּר; אַלָּתוּ; לַחְמוּ, לַחָמוּ; אֶנְכּוּמַּח | the Hebrew form is the tablet's: Bidu and Nedu are one doorkeeper, a note |
| Bēl ★; Bēltīya; Zarpānītu; Nabû ★ | בֵּל; בֵּלְתִּיָּה; צַרְפָּנִיתוּ; נָבוּ | *Bēltīya* "my Lady" is Zarpānītu's name in this ritual: a footnote. *Bēl* as a name; *bēlu* the noun `אדון` |
| Esagil; Ezida; Euʾul; Eumuša; Eḫursagtila; Eanna; Babylon; Borsippa; Eridu; Uruk; Nippur; Kiš ★; Adab; Šuruppak; Lagaš | אֵסַגִּיל; אֵזִידָה; אֵאוּאוּל; אֵאוּמוּשָׁה; אֵחוּרְסַגְתִּילָה; אֵאַנָּה; בָּבֶל; בּוֹרְסִיפָּה; אֶרִידוּ; אוּרוּךְ; נִיפּוּר; כִּישׁ; אֲדַבּ; שׁוּרוּפַּךְ; לַגַשׁ | |
| the sages: U-anna; U-anne-dugga; Enmedugga; Enmegalamma; Enmebulugga; An-Enlilda; Utuabzu | אוּאַנָּה; אוּאַנֶּדוּגָּה; אֶנְמֶדּוּגָּה; אֶנְמֶגַלָמָּה; אֶנְמֶבּוּלוּגָּה; אַנֶנְלִילְדָּה; אוּתוּאַבְּזוּ | **The Uruk list of kings and sages binds** (`../סיפורי-המבול-המסופוטמיים/6-אזכורי-המבול/annotated.rtl.md` §9, o 1–8; there U₄-{d}60 `אוּאַן`, the tablet's other spelling of U-anna, Berossus's `אואנס`: one note) |
| Nungalpiriggaldim; Piriggalnungal; Piriggalabzu; Lu-Nanna; Enmekar (Enmerkar); Šulgi | נוּנְגַּלְפִּירִיגַּלְדִּים; פִּירִיגַּלְנוּנְגַּל; פִּירִיגַּלְאַבְּזוּ; לוּ־נַנָּה; אֶנְמֶרְכַּר; שׁוּלְגִּי | after the Uruk list's `נוּנְגַּלְפִּירִיגַּל` (o 8) |
| the days (*ūmu* as a figure's name) | יוֹם + its epithet | `היום הטוב, …`: a day that is a being; one footnote |
| the demons in the lists: *šēdu, utukku, alû* ★*, eṭemmu* ★*, gallû* ★*, ilu lemnu, rābiṣu, lamaštu, labāṣu, aḫḫāzu, lilû, lilītu, ardat lilî, namtaru, asakku* | שֵׁדוּ, אוּטוּכּוּ, אַלּוּ, אִט, גַּלּוּ, אֵל רע, רוֹבֵץ, לַמַשְׁתּוּ, לַבָּצוּ, אַחָּזוּ, לִילוּ, לִילִיתוּ, עַלְמַת־לִילוּ, נַמְתָּר, אַסַּכּוּ | §10.1, §12.1. The **good** *šēdu* / *lamassu* `רוּחַ־מָגֵן` / `אֵלַת־מָגֵן` |

### 13.2 Words
| Akkadian / Sumerian | Hebrew | Reason |
|---|---|---|
| *apkallu*, NUN.ME, abgal | חָכָם, החכמים | §1. "The seven sages" `שבעת החכמים` |
| *bīt mēseri* (the title) | בֵּית מֵסֵרִי ★ | transcribed; "the house of enclosure" in the introduction |
| *ṣalmu*, NU, alan (a figure) | צֶלֶם ★ | one word for every figure, drawn, of wood or of clay |
| *urigallu*, {gi}uri₃-gal | אוּרִיגַלּוּ, pl. האוּרִיגַלּוּ | a reed standard; transcribed, a footnote |
| *mašḫulduppû*, *nigkalagû*, *gizillû*, *nignakku*, *egubbû*, *til-le-e* | מַשְׁחוּלְדוּפּוּ; נִיגְכַּלַגּוּ; אבוקה; מקטרת; אגן מי הטהרה; … | §3–§5 where they have the word |
| *ḫurdû / mukīl rēš lemutti*, SAG.ḪUL.ḪA.ZA | המחזיק בראש לרעה *(draft)* | a demon's name whose sense is clear: translated |
| *kullu, na-du-u₂ ši-ip-tu, tummu, tamû* D | §3 | *nīš DN* `בְּנֶפֶשׁ DN` |
| *ina bīti / zumur bīti (SU E₂)* | מגוף הבית | the house has a body, as in the Akkadian: keep it |
| *kuppuru* | כִּיפֵּר ★ (`יְכַפֵּר את הבית`, `תְּכַפֵּר`) | [cognate] ↔ Lev 16:16, 20; Ezek 45:20 `וְכִפַּרְתֶּם אֶת הַבָּיִת`. The act is wiping: say so in a footnote. (§12.5: `קינח` of a newborn) |
| *pagru* of the sheep; *immeru*, UDU.NÍTA; *ṭābiḫu* | פֶּגֶר ★; כבש; הטבח | [cognate]s; the text has a sheep, not a ram and not a goat |
| *ḫâbu*, *ḫuppu* (of a temple) | מירק, מירוק | "scour, cleanse"; `חיטא` (Lev 14:49) is the apparatus's; *ullulu* `טיהר`, *ubbubu* `ניקה` |
| *ṣēru*, EDIN | השדה | never `מדבר` (Lev 16:21–22) |
| *lētu*, *maḫāṣu* | לחי, מָחַץ | [cognate]s, as in the laws |
| *dīmtu*; *salāmu*; *zenû / ezēzu* | דמעה; the hymns' word *(look it up)*; אנף / זעם | read who weeps, who is well disposed, in which tense |
| *šešgallu* | הַשֶּׁשְׁגַּלּוּ | the priest's title, transcribed ("elder brother"): `האח הגדול` is a television programme, `הכוהן הגדול` is Lev 21's. A footnote |
| *ērib bīti*; *kalû*; *nāru*; *mašmaššu*; *mārū ummâni*; *nagāru, kutimmu, qurqurru, išparu* | באי־הבתים (*ērib bītāti*); המקוננים; הזמרים; המלחש; בני האומנים; נגר, צורף, חרש־המתכת, אורג | |
| *ṣābī kidinni*; *šubarrû*; *kidinnu* | אנשי־החסות; פְּטוֹר; | §6.7 (2026-10-23) |
| *parṣu*; *kīma ša ginâ*; *naqbītu*; *ikribu*; *šuʾillakku* | פולחן; כפי הקבע; אמירה; תפילה; נשיאת־יד | |
| *gadalalû*; *agû*; *ḫaṭṭu*; *kippatu*; *miṭṭu*; *šubtu*; *paššūru* | מסך הפשתן; כתר; שרביט; חוג (the sky) / חישוק (the king's hoop); אַלָּה ★; מושב; שולחן | `פרוכת` never |
| *bēru* (of time), *bēr mūši* | בֵּרוּ ★ | a double hour: a footnote |
| *Enūma eliš* (the poem recited) | `"אֱנוּמָה אֱלִישׁ"` | the title, in quotation marks; a footnote with the creation corpus's Hebrew of its first line |
| *šasû* "call (a craftsman)" | קרא ל־ | by sense, a recorded split from Maqlû's `צעק`; the gate has the licence |
| the stars | §1 where they stand; a common noun in Hebrew, a name transcribed | the modern identification in the note only as SEAL gives it |

### 13.3 Formulas (every copy counted at the end; `incant_tools.py formulas`)
| Source | Hebrew |
|---|---|
| *anāku Asalluḫi* + a title / + *ša* … (MA 10–107) | `אני אסלוחי, …` / `אני אסלוחי, אשר …`; the line ends with a comma but at the end of a sense |
| *lū ša kīma X tattana…ā* (MA 8'–63') | `או אתם אשר כ־X …ים ו…ים,`: the Gtn shown by doubling (§12.5), the plural "you" shown; one frame for all ninety lines |
| *lū ša ana pān marṣi …* ; *lū ša marṣa annanna …* ; *lū ša ina rēš marṣi …* ; *lū ša … lā tīšâ* | one string each, with a slot |
| *lissuḫkunūši Asalluḫi*; *utammīkunūši Asalluḫi*; *liddinkunūši …* | `יִנְסַח ★ אתכם אסלוחי, …`; `הִשְׁבִּיעַ אתכם אסלוחי, …`; `השבעתי אתכם ב…` where no subject stands; `ייתן אתכם …` |
| *lū X lū Y* | `בין X, בין Y` (Maqlû) |
| GIM an-nam ŠID-u₂ ana IGI … ki-a-am ŠID-nu | `כאשר מנית את זה, לפני … כך תמנה:` |
| *ṭī-du-ma anāku lā īdû* (BM2.28–31) | `את … אתה יודע, ואני אינני יודע` |
| al-gub-ba ‖ *iz-za-zu* (BM3) | `(ה)עומד …` one string with a slot |
| umun-ĝu₁₀ umun-ĝu₁₀ ḫuĝ (AK 301–315); gašan-ĝu₁₀ mu-ne (324–332) | `אדוני, אדוני, נוּחַ!`; `"גבירתי" שמה` *(drafts)* |
| the frame of a day (AK 1–4, 157–159, 217–221, 285–288); the opening of the gates (36–40, 184–187, 276–278, 334–337) | one string per clause, the same in every copy; a difference in the Akkadian shown |

### 13.4 Reserved for the apparatus (never in a `>` line; checked)
Besides §8 and §12.4: Leviticus 16 and 14's `שעיר`, `עזאזל`, `פרוכת`, `כפורת`, `קודש`, `חטאת`, `חיטא`, `מדבר`, `ארץ גזרה`, `איש עתי`, `מחנה`; `ראש השנה`, `יום הכיפורים`, `כוהן גדול`, `משיח`; Isaiah 6's `שרפים`, and `כרובים`, `מלאך`; Genesis 6's `נפילים`, `בני האלוהים`, `חנוך`;
Exodus 12's `משקוף`, `פסח`. **Traps:** `יִנְסַח` ("will draft"), `כּוּסוּ`, `בִּידוּ`, `גַּלּוּ`, `אַלּוּ`, `בֵּל`, `נָבוּ`, `צֶלֶם` / `צלמי`, `יְכַפֵּר`, `פֶּגֶר`, `נוּחַ`, `חַכּוּ`, `הַזֶּה` / `הִזָּה`.

### 13.5 Merged from the parts
The fixed strings, words and names of the finished parts (copied from the `project.md` files; the drafts of §13.1–§13.3 give way to them where they differ).

#### BM1–BM2
**Fixed strings for the whole key (byte for byte):**
- GIM *an-nam* ŠID-*u₂*, *ana* IGI X … *ki-a-am* ŠID-*nu*: `כאשר מנית את זה, לפני X … כך תמנה:`; with the first *ana* IGI before the verb: `כאשר מנית את זה לפני X, / לפני Y כך תמנה:` (*tamnû* past, *tamannu* future).
- `פלוני בן פלוני, / שֶׁאֵלוֹ פלוני וְאֵלָתוֹ פלונית`; *ina* SAG of a person or a bed `אצל ראש`, of the wall `בראש הקיר`; *eṣru* `מצויר`.
- `את X אתה יודע, ואני אינני יודע`; `כל רע אשר בגוף הבית הזה יֶשְׁנוֹ`; `בין X, בין Y`, `בין אשר …`; `רוח־מגן של חסד, אֵלַת־מגן של חסד`; `באמירתך הנשגבת, אשר לא תוּמַר, ובהֵן הנאמן שלך, אשר לא יוחלף`.
- For the later texts: *ša ina X izzazzu* `אשר ב/לX עומד`; *ulziz* `העמדתי`; MIN "ditto" for a name: the name itself; *urigallu ša gaṣṣi* `האוּרִיגַלּוּ של גיר`.
**Lemma → Hebrew:** *ṭarādu* `הבריח`, *akāšu* D `גירש`, *sakāpu* `הדף`, *kašādu* D `הֵנִיס`, *duppuru* `הסתלק`, *nasāḫu* `נסח`; *qerû* `הזמין`; *bābu* `פתח`, *abullu* `שער`, *nērebu* `מבוא`; *puzru* `סתר`, *šaḫātu* `פינה`, *ḫurru* `חור`, *nigiṣṣu* `סדק`, *musâtu* `מקום הרחיצה`, *uršu* `חדר המשכב`, *arkatu* / *arku* `אחורי הבית`; *zumru* `גוף`; *šubtu* `מושב`; *manzāzu* `מעמד`; *ekkēmu* `חוטף`, *šagāšu* `רצח`, *ḫabbilu* `מְחַבֵּל` ★; *purussû parāsu* `הכרעה, הכריע` (the hymns; since 2026-12-26 Maqlû too); *mūdû* `יודע`, *mār ummâni* `בן האומנים`; *kamûtu* `לכודים`; *guzalû* `נושא הכס`; *idugallu* `השוער הגדול`; *telītu* `המיומנת`; *šagapūrtu* `הַגֵּאָה`.
The voices: *lebû* `יילל?`, *nabāzu* `פעה`, *nagāgu* `נהק`, *nabāḫu* `נבח`, *nazāzu* `חרחר` (so *naḫāru* keeps `נחר` for MA.43'); *i-ša₂-an-na-a* of the ox unidentified.
**Names:** `אַלְמוּ`, `אַלַּמוּ`, `אַדְחַל־אַנְכִּי`, `אַדְחַל־כּוּגָה`, `אֶנְסִימַח`, `אוּרְגוּלּוּ` (Maqlû), stars `זַפּוּ`, `העול`, `שִׁתַּדַּרוּ` (Maqlû).
**Changes to renderings §13:**
- *ṭī-du-ma anāku lā īdû*: the past of the draft → present (*idû* has a preterite form with a present sense).
- *nigkalagû* `תוף־הארד` → `נִיגְכַּלַגּוּ`, transcribed with a footnote: URUDU is copper (`נחושת`), and nothing on the tablets says "drum".
- *sarāqu*, *sirqu* of flour `זרק`, `זריקה` (Maqlû) → `זרה`, `זרייה`: `זורק לכם זריקה` reads "throws you an injection".

#### BM3–BM15
**Fixed strings:** `אשר לימין / לשמאל / לפניו / מאחוריו … עומד`; `המשיב לאחור את חזה …`; `כאשר מנית את זה, לפני …`; `לבל ישובו, לבל ייגשו`; `בנפש DN, … השבעתי אתכם`; `צורות השמים והארץ`; `אצל ראש החולה / הערש`; Sumerian *an-gin₇ he₂-en-ku₃-ga …* `כשמים יִטְהַר, / כארץ יִזַּךְ, / כְּלֵב השמים יִזְהַר,` (as the Founding of Eridu) and *eme-hul-gal₂ bar-še₃ he₂-em-ta-gub* `הלשון הרעה הצידה תעמוד` (it returns at the end of MA).
**Lemma → Hebrew:** *māḫiru* `יריב`; *tubqu* `זווית`; *miḫirtu* `מול`; *ṣulūlu* `צל`; *tanēḫtu* `מנוחה`; *tuduqqû* `תּוּדוּקּוּ` (Maqlû); *šiāmu šīmta* `גזר גורל` (hymns); *zaqāpu* `זקף`; *ṣubātu* `שמלה`; *lawû* `הקיף`; *purādu* `קרפיון`; *ušallu* `אחו`; *išippu* `כוהן־הטיהור`; *banû* N `נבנה`, D `ייפה`; *kummu* `חדר`; *eršu* "wise" `נבון` (*apkallu* `חכם`); *šagšu* `נרצח`; *uqqû* `מרוח`; *kappu* `כנף`; *urīṣu* `תיש`; *ūmakkal* `יום אחד`; *aḫennâ* `כל אחד לבדו`; *lêmu* `בלע`; *emēdu* G `נצמד`; *tarû* Gtn `יַנְחוּ ויַנְחוּ`; *šāt urri* `שעת השחר`; *ginâ* `של קבע`; *tillû* `אבזרים`; *agubbû* `אגן מי הטהרה`; *dikmennu* `אפר`; *kutimmu* `צורף`; *gugallû* `עור השור הגדול`; *timbuttu* `נֵבֶל`; *pīt pî* `פתיחת הפה`; UN.GAL *šarratu* `מלכה`; *kurnugi* `כּוּרְנוּגִי`.
**Splits by sense:** *riksu* `קשר` (of a figure, of the house) / `מערכה` (the offering set up, BM15; Maqlû's split); *damqu* `של חסד` (the good spirits) / `נאה` (a day); *lētu* of a room `צד` (the tablet: "cheek"); *šēdu* `רוח־מגן` / `שֵׁדוּ` (13.4, and 13.10, where the same word guards); *rabû* D `כיבה` (a torch) / `מחה` (figures); *bābu kamû* `הפתח החיצון` (a house) / `השער החיצון` (the netherworld, MA.112').
**Changes to §13:** `כלי מי הטוהר` (draft) → `אגן מי הטהרה` (Maqlû and Enūma eliš have `אגן`). *mašḫuldubbû*: MAŠ₂ is *urīṣu* `תיש` here, so the notes of BM2.58 say `תיש`.

**After review 1:** *sarāqu*, *naqû* stative (2.48) `זרויה לכם זרייה, סולת מנוסכת לכם`; IZI.GAR *nūru* `אור`, `לפיד` only where it is put out; *mitḫāru* `שווה`; *šunnû* stative `שׁוֹנָה`; *ṭeḫû* D `הניח לגשת`.

#### MA
**Fixed strings (byte for byte, copies counted against the Akkadian):** `אני אסלוחי, …` (98); `או אתם אשר …` (90); `או אתם אשר לפני החולה …` (31), `… אצל ראש החולה …` (3); `… אין לכם,` (6); `יִנְסַח אתכם אסלוחי, …` (5); `השבעתי אתכם ב…` (7, five of them `באסלוחי`); `ייתן אתכם …` (3); `או X רעים אתם,` (2); `הלשון הרעה הצידה תעמוד` (as BM11.12).
**Lemma → Hebrew.** The god: *āšipu* `אַשַּׁף`, *nagbu* `מעמקים`, *ūmu* `סערה`, *ušumgallu* `דרקון־הענק`, *ḫasīsu* `תבונה`, *šūturu* `יָתֵר`, *kikiṭṭû* `טקס`, *lēʾû* `רב־יכולת`, *namrīru* `נגהות`, *ḫurbāšu* `צמרמורת`, *malku* `נסיך`, *dapīnu* `עריץ`, *atmanu* `דביר`, *ḫatānu* `סוכך`, *epēru* `הזין`, *sattukku* `מנות־התמיד`, *šarūru* `קרני־אור`, *birbirrū* `שביבים`, *ašāru* `סקר`, *ḫiāṭu* `חקר`, *barû* `בחן`, *kippatu* `חוג`, *ṣerretu* `רסן`, *isqu* `חלק`, *gišḫurru*, *uṣurtu* `צורה`, *karṣu* `קְרָצִים`, *uršānu* `לוחם`, *šupêlu* `המיר`, *simmu marṣu* `פצע קשה`; *aplu rēštû* `היורש הבכור`, *aplu ašarēdu* `היורש הראשון`.
The demons: *nabalkutu* `דילג`, *šaḫāṭu* Gtn `זינק`, *ekēku* `התגרד`, *nabāṭu* `הבהיק`, *ḫiāru* `בחר`, *šalālu* "slither" `זחל`, *ganāṣu* `עיקם (אף)`, *ḫanāṣu* `חשף (שיניים)`, *gaṣāṣu* `חרק`, *naḫāru* `נחר`, *nabāḫu* `נבח`, *napalsuḫu* `השתטח`, *ṣâdu* `שוטט`, *ḫesû* `הסתתר`, *ḫalāpu* `חמק`; *asurrû* `ביב`, *tubkinnu* `ערמת הזבל`, *kibsu* `שביל`, *naʾīlu* `נחל`, *kizzu* `צפיר`, *bašmu* `פתן`, *ṣurārû* `לטאה`, *amirānu* `מי־עמידה`.
The dead: *pāqidu* `פוקד`, *nāq mê* `מנסך מים`, *dâku* `הרג`, *nêru* `קטל`, *ṭabāḫu* `טבח`, *maḫāṣu* `מחץ`, *diāšu* `דש`, *patāḫu* `דקר`, *tarkullu* `עמוד־קשירה`, *gašīšu* `כלונס`, *šagaštu* `רצח`; *kimtu, nišūtu, salātu* `משפחה, קרובים, שְׁאֵר`.
**Names:** `אֲסַלּוּחִי`, `לוּגַלְאוּרָה`, `שׁוּלְפַּאֵאָה`, `סִירְסִיר`, `לָגוּדָה`, `אֵאוּנִיר`, `אַנְדוּרוּנָה`, `לַלְגַר`, `אֶשֶּׁבּוּ`, `אַנְתַּשׁוּבּוּ`, `אוּבַּנוּאִילָה`, `חֶנְדּוּרְסַגָּה`, `שָׁרוּר`, `שַׁרְגַּז`, `מֶסְלַמְתַּאֵאָה`, `אַלָּתוּ`, `דוּרִי`, `דָרִי`, `אֶנְגַּרָה`, `נִינְגַּרָה`, `אַלַלָה`, `בֵּלִילִי`, `חוּלְתוּפּוּ`; the animals `נִירָחוּ`, `כוּזָזוּ`.
**Splits:** *ḫiāṭu* `חקר` of the god (27, 86), *ḫayyāṭu* / *ḫāʾiṭu* the demon `מְרַגֵּל` (5', 7', 23', 24'; so Maqlû's *ḫayyāṭītu* `מְרַגֶּלֶת`; `חוקר` sounded like a detective); *parāsu* `גזר` (a road, a lot; a decision `הכריע`) / D `מגוזרים` (78'); *kullu* `החזיק`, *ṣabātu*, *aḫāzu* `אחז`; *itpēšu* `בקיא` beside *eršu* `נבון` (the hymns have *itpēšu* `נבון`); *nišū rapšātu* `האנשים הפרושים לרוחב` (hymns), *erṣetu rapaštu* `הארץ הרחבה`.

**After review 3:** *utammīkunūši Asalluḫi* `הִשְׁבִּיעַ אתכם אסלוחי, …` (105'–109': the god is the subject, as in *lissuḫkunūši*), without a subject `השבעתי אתכם ב…` (118', 121'); *ekēku* `גירד`; *šamāmu* `*קפא*`; *asurrû* `ביב` (Maqlû; since 2026-12-26 DG, AN too); *ukkiš* `סוּר` said to the evil one (9) / `גָּרֵשׁ` with an object (BM1.7).

#### AK
**Fixed strings (byte for byte):**
- The opening of a day: `בניסן, ביום ה<n>, <N> בֵּרוּ של לילה,`; `הששגלו יקום, ובמי הנהר יטבול`; `לפני בֵּל ייכנס, ואת מסך הפשתן לפני בֵּל (ובלתיה) … ירים`; `אל X את התפילה הזאת יאמר:`.
- The end of a prayer and the doors: `אחרי אשר אמר את האמירה (הזאת),`; `את הדלתות יפתח; באי־הבתים (כולם)`; `ייכנסו` (38 only: `יקומו`); `ואת פולחניהם כפי הקבע יעשו;`; `המקוננים והזמרים – כנ״ל.`
- `<n> שורות, נצורות אסגיל:`; `היָרֵא את X`; `כאשר <N> בֵּרוּ גבה היום`; `ל<craftsman> יקרא`; `… עליו ישים`; `הששגלו של אאומושה`; `בני האומנים כולם`.
- The prayers: `קְנֵה רחמים`; `האוחז(ת) ביד המוטל`; `האומר את חסדיך`; `אנשי־החסות`; `אדון הארצות`; `היושב(ת) באאואול`; `המאירה שבכוכבים` (as the treaty of Esarhaddon).
- The litanies: `X, … – {שומרית: אדוני, אדוני, נוּחַ!}` (15 copies), `X, … – {שומרית: "גבירתי" שמה}` (9 copies).
**Lemma → Hebrew:** *ramāku* `טבל`; *dekû* (a curtain) `הרים`; *nekelmû* `הזעפת פנים`; *zâzu* D `חילק`; *ûrtu* `צַו`; *saḫāru* D (the face) `הסב`; *alla* `זולת`; *aššu* `בשל`; *arratu*, *arāru* `מארה`, `ארר`; *šasû* (a craftsman) `קרא ל־`; *makkūru* `רכוש`; *imittu* (a cut) `הימין`; *iḫzu* `משבצת`; *eru* (of a palm) `ענף` (`כפה` was heard as a skullcap or a dome); *tūru* `רמץ`; *ṣâtu* `ימים רחוקים?`; *qatû* `הסתיים`; *wabālu* Š `שיגר`; *erēšu* D, *mēreštu* `חרש`, `חריש`; *namru* `זוהר`; *šarû* Š, *lapānu* D `העשיר`, `רושש`; *pušqu* `מצוקה`, *dannatu* `צרה`; *papāḫu* `חדר פנימי`; *kisalmāḫu* `החצר הגדולה`; *ḫâbu*, *ḫūbu* `מירק`, `מירוק`; *batāqu* (a head) `התיז`; *arāmu* `עטף`; *ikkillu* `זעקה`; *uṣṣuru* `צִיֵּר` (past, 379); *šumû* `צלי`; *kamāsu* Š `הכריע`; *qalālu* (noun) `קלון`; *salāmu* stative `מפויס` (`משלים` was heard as "completes"; *pašāru* N is `התפייס`, 246); *alāku* of tears `זלג` (as Gilgameš; "הלכו" was heard as "are gone"); *sapāḫu* `פיזר` (as BM; `הפיץ` is Genesis 11's word, and the line is about Babylon); *ezēzu* `זועם`; *labānu appa* `ליטף אף`; Sum. bára `דוכן`, za-pa-áĝ `שאון`, alim `תאו`, a-ra-zu `תחנון`.
**Splits by sense:** *kippatu* `חוג` (sky) / `חישוק` (the king's hoop, 302, 415, 448); *būrtu* `באר` (of the rivers) / `בור` (dug in the court); *paṭāru* "clear away" `פינה`, *piṭir paššūri* `שארית השולחן` (what is cleared away; `פינוי` was heard as "evacuation"); *appu* `אף` (468) / `פנים` (447, *kabat appi* `כובד פניו`); *ginâ* `תמיד` (adverb) / `קבע`; *šarāku* `העניק` / `מנחיל` (304, the line of Enūma eliš VII 1); *zāmânû* `צורר` (accepted).
**Names:** the planets as in the treaty (`שִׁחְטוּ`, `כַּיָּמָנוּ`, `צַלְבָּטָנוּ`, `דִּלְבַּת`); `העריץ` (*dāpinu*), `החץ`, `הקשת`, `העז`, `העגלה`, `חזה העקרב`; `דִּימֶּרַנְקִיאָה`, `מוּבּוּכֶּשְׁדָּה`, `שׁוּפָּה`, `נֶנֶגַר`, `נַמַּשּׁוּ`, `חֶגַלָה`, `בַּלְטֶשָׁה`, `אֵרוּ`, `אִיקוּ`, `אֲסַרֵּה`, `גִּיבִּיל`; `מַדָּאנוּ`, `אֵחוּרְסַגְתִּילָה`, `אֵסִיסְכּוּר`, `אִידַּחֵדוּ`, `כּוּנַּת־אֲמַסּוּ`.
**Between the keys:** *namru* `זוהר` in all three; *paṭāru* `פטר` (a set-up of offerings, a knot; Maqlû) / `פינה` (a table, a censer: AK); *salāmu* stative `מפויס`; *alāku* of tears `זלג` (Gilgameš).

#### After the last reader (2026-12-25)
- An epithet stands after the name: `אשתר המיומנת`, `אשתר הַגֵּאָה`. *lānu* of a figure's height `קומה` (Maqlû's `גזרה` is a person's figure). *ḫalāqu* D `איבד`, but `הֶאֱבַדְתִּי` at AK.424 (`איבדתי` is "mislaid"). *nakāru* Dt `לא תוּמַר`.
- **Always vocalized, checked by `verify` in the whole corpus** (`MISHEARD` in `incant_tools.py`): `נוֹצֵר`, `בַּכִּירָה`, `יֶשְׁנוֹ`, `הַטַּבָּח`, `תוּמַר`, `הִשְׁבִּיעַ`, `פִּיהָ`, `שַׁעַרְכֶם`, `בַּצֵּל`, `בַּשְּׁבִיל`, `בַּמַּהֲלָךְ`, `הַכָּפוּת`, `מְחוּצִים`, `שבאֵלוֹת`, `קְרָצִים`, `כּוֹבֵס`, `גוֹרַשׁ`, `בְּשָׂמִים`, `לְבֵנָה`, `הַמְּדַבֵּר`, `הַקֶּשֶׁר`, `מוּשָׂם`, `בִּדְבַר`, `מוֹסֵרַת`, `מֵי` before a noun.
  Never of tears: `הלכו` (`זלגו`); `תשקיע`, `משונה`, `כאחד הלילות`, `אף ילטף` are heard as something else.
- Heard, and left because fixed: `מקטרת` (a pipe), `בין … בין`, `קנה רחמים`, `דוכן`, `נוּחַ!` ("at ease"): a footnote at the first place in each text.

### 13.6 After the harmonization reader (2026-12-26)
**2026-12-26 harmonization (after Round 14):** (`../reports/round-14/harmonization-batch-R.md`)
- *purussû* `הכרעה`, *parāsu* of a decision `הכריע` (were `גזרה`, `גזר`), as in the hymns and for Sumerian *ka-aš bar* / *eš-bar*: Maqlû I 114 = II 24 = II 108 = II 131, II 81, II 82, III 69, V 19, RT 73'; BM2.18, BM13.3; MA.65. `גזרה` in this corpus is now only *lānu*, a person's figure; `גזר` is *parāsu* "cut off" (a road, terror, kin; `pāris ḫalḫalli` MA.65) and *šiāmu* of a fate.
- *asurrû* `ביב` in the whole corpus (was `תחתית הקיר` in two lines): DG7.16, AN10.2, each with a footnote. Maqlû II 168 fills it with wash water, which the foot of a wall cannot bear.
- Kept: *lānu* `גזרה` in Maqlû, DG1.2, SN1.1: `קומה` is *gattu*'s, and both stand in one passage (VII 56–57, 64–65). `קומה` only of a figure's height (AK.201).
