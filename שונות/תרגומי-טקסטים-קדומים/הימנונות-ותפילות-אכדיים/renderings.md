# Renderings – the Akkadian hymns and prayers (`הימנונות-ותפילות-אכדיים/`)

Fixed 2026-12-22 by the Round 10 run 5 coordinator, **before the first line**, after reading all the bases. Rows marked
*(draft)* are "look for", never "translate as" (guidelines §5.2 ★): the translator reads the transliteration first and may
revise a row at its first occurrence, with the reason in Proposals; after the merge (§6) the row binds every text.

## 0. What binds, in what order
1. This file. 2. **The wisdom corpus** (`../ספרות-החכמה-והצדיק-הסובל/renderings.md` §2, §3, §5, §10): the closest genre –
personal religion, the sufferer, sin, prayer, one Hebrew word per anger lemma. 3. **The legends of kings §13** (OB epic
from SEAL: the same grammar, the same gates) and the netherworld corpus §1–§5 (Ištar). 4. The love lyrics
(`../קולות-היום-יום/renderings.md`: *dādu*, *ruʾāmu*, *kuzbu*, *inbu*), Gilgameš, Enūma eliš, the flood corpus, the law
corpus. 5. Guidelines §6.7 (the harmonizations) wins over all where it names a word.
`hymn_tools.py prec '<lemma>' …` shows what each finished Akkadian corpus wrote for a lemma; every `data` file opens with
that list for its range. **Follow the precedent unless its sense does not fit; then say so.**

## 1. Names (vocalized at the first occurrence in each file; ★ = at every occurrence)
| Source | Hebrew | Note |
|---|---|---|
| Ištar (*Iš₈-tár*, INANNA) | אִשְׁתַּר (plain `אשתר`) | never `עַשְׁתֹּרֶת` |
| **Agušaya** | אָגוּשַׁיָּה | Ištar's name as "the whirling one": from *gâšu* (§2) |
| **Ṣāltum** (the creature of Ea) | **מְרִיבָה** ★ – a speaking name, no article | *ṣāltu* "quarrel, strife" is an ordinary noun of the language (ISL i19 uses it so) and the poem is built on its meaning: Ea makes Strife to strive with Ištar. By the rule of the speaking names (guidelines §5.2, Hesiod): translated; feminine, as in Akkadian. The transcription `צַלְתּוּם` in the note at the first occurrence. The common noun *ṣāltu* = `רִיב` (Ludlul). [equivalent] ↔ the place-name Meribah, Exod 17:7, Num 20:13 (in the note only) |
| Irnina; Inninna (*in-nin-na*); Anuna (*a-nu-na*, a name of Ištar); Nanaya; Kuribba | אִירְנִינָה; אִינִינָּה; אֲנוּנָה; נַנָּיָה; כּוּרִיבָּה | Anuna is not the Anunnakkū (`הָאֲנוּנָּכִּי`): a note |
| Ea; "Ea *niššīku*" | אֵאָה; `נִנְשִׁיכּוּ` | Anzû's Hebrew for the epithet; never `נָסִיךְ` (a false friend, guidelines §6.7). SEAL's "prince" is a guess |
| Anu; Antum; Enlil; Sîn; Ningal; Adad; Ninurta; Nergal; Girra; Šamaš | אָנוּ ★; אַנְתּוּ; אֶנְלִיל; סִין ★; נִינְגַּל; אֲדַד; נִינוּרְתָּה; נֵרְגַּל; גִּירָּה ★; שַׁמַשׁ ★ (the sun: שֶׁמֶשׁ ★) | |
| Marduk (AMAR.UTU); Dumuzi; Ninšubur; Bunene; Nisaba; Išḫara; Geštinanna; Usmû; Ištaran; Diĝirmaḫ; Sugallītum | מַרְדּוּךְ; דּוּמוּזִי ★; נִינְשׁוּבּוּר; בּוּנֶנֶה; נִיסַבָּה; אִישְׁחָרָה; גֶּשְׁטִינַנָּה; אוּסְמוּ; אִישְׁתַּרָן; דִּינְגִּירְמַח; סוּגַלִּיתוּ | |
| Mama / Mami; Ninkarrak; Ninisina; Keš; Emaḫ; Egal-Keš; Irisaĝrig | מָמָה / מָמִי ★; נִינְכַּרַּכּ; נִינְאִיסִינָה; כֵּשׁ ★; אֵמַח; אֵגַל־כֵּשׁ; אִירִיסַגְרִיג | |
| **Papulegara** | פַּפּוּלֶגַרָּה | |
| Hammurabi; Ammī-ditāna | חַמּוּרַפִּי; עַמִּי־דִּיתָנָה | the law corpus; the love lyrics |
| the Igigi; the Anunnakkū; Apsû; Eturkalamma; Tintir; Ezuzal | הָאִיגִיגִי; הָאֲנוּנָּכִּי; הָאַפְּסוּ; אֵתוּר־כַּלַמָּה; טִינְטִיר (= Babylon, a note); אֵזוּזַל | |
| the Tigris; the Euphrates; Gutium; Subartu | חִדֶּקֶל; פְּרָת [cognate names]; גּוּתִיּוּם; סוּבַּרְתּוּ | |

## 2. Key terms (pre-set; ★ = vocalized always)
| Akkadian | Hebrew | Tag / reason |
|---|---|---|
| *tanittu* / *tanattu* "praise"; *nâdu* "praise" | **תְּהִלָּה** (gated); **הִלֵּל**? no – `שִׁבַּח` | *hll* only for its cognate *alālu* (ISL i6 *atlalī* `הִתְהַלְּלִי`, *šūlulu* `הָרִיעַ` by sense). *nâdu* D/Gt = `שִׁבַּח` |
| *dalālu*; *dalīlu* | פֵּאֵר; תִּפְאֶרֶת | harmonized 2026-10-23 |
| *zamāru* "sing, song"; ŠÌR | זִמֵּר, זֶמֶר [cognate ↔ Ps passim] (gated) | `מִזְמוֹר`, `סֶלָה` never. *šēru* / *šīru* "song" = `שִׁיר` [cognate] |
| *pārum* (a kind of hymn) | פָּארוּ (transcribed; a note) | |
| *narbû* / *narbiʾum* "greatness" | גְּדֻלָּה | |
| *dunnu*; *danānu*; *dannu*; *gašru*; *dašnu* | עָצְמָה; עֹז; חָזָק; כַּבִּיר; אַדִּיר | one Hebrew each: AGA piles them up |
| *qurdu*; *qardu*, *qurādu*, *qarrādu* | גְּבוּרָה; גִּבּוֹר (f. `גִּבּוֹרָה`) (gated) | |
| *eṭlu*; *eṭlūtu*; *zikrūtu* | עֶלֶם; עַלְמוּת; גַּבְרוּת | Ištar's manliness: keep the two words apart |
| *qablu*; *tāḫāzu*; *tamḫāru*; *tuqumtu*; *anantu*; *ṣāltu* | קְרָב; מִלְחָמָה (until 2026-12-22 `מַעֲרָכָה`); מַעֲרָכָה (until 2026-12-22 `עִמּוּת`); תִּגְרָה; מָדוֹן; רִיב | Anzû, Gilgameš: one Hebrew per battle lemma |
| *puluḫtu*; *melemmū*; *rašubbatu*; *namurratu*; *birbirrū* | אֵימָה; זֹהַר; מוֹרָא; נוֹרָאוֹת; בָּרָק נוֹצֵץ (draft) | |
| *šūpû* (adj.); *šūturu*; *šūtuqu*; *šurbû*; *ṣīru* | מוֹפִיעַ בֶּהָדָר? by sense (draft); יָתֵר; נַעֲלָה עַל; מְרוֹמָם; נִשְׂגָּב | |
| *bukru*, *bukratu* | צֶאֱצָא, צֶאֱצָאִית | Enūma eliš, Anzû. **Not** `בְּכוֹר` (SEAL's "first-born" is not in the word) |
| *telītu* (Ištar's epithet); *itpēšu* | הַמְיֻמֶּנֶת; נָבוֹן | |
| *gâšu* "whirl, dance"; *gūštû* (the festival of whirling) | חוֹלֵל / הִתְחוֹלֵל; מָחוֹל | one root, as in Akkadian (Agušaya ~ *gūštû*); *mēlulu* = `שִׂחֵק`, *raqādu* = `רָקַד` [cognate] |
| *isinnu*; *eššēšu*; *parṣu*; *sakkû* | חַג; חַג־הַחֹדֶשׁ; פֻּלְחָן; תַּקָּנָה | |
| *alaktu*; *alkakātu* "ways, behaviour"; *epšētu*; *šipru* | הֲלִיכָה, הֲלִיכוֹת; מַעֲשִׂים; מְלָאכָה (gated) | |
| *serretu* "lead-rope" (of mankind) | אַפְסָר (draft) | |
| *libbu*; *kabattu*; *kabtatu* | לֵב; כָּבֵד ★ (organ kept) | Ludlul; ↔ Lam 2:11 |
| *nâḫu*; *pašāḫu*; *napšuru*; *salāmu* | נָח; נִרְגַּע; נִתְפַּיֵּס; הִשְׁלִים | *linūḫ libbaka* `יָנוּחַ לִבְּךָ` |
| the anger words: *uggatu*, *uggu*, *agāgu*; *uzzu*, *ezēzu*, *šēzuzu*; *libbātu*; *kamālu*; *šabāsu*; *aggu*; *šalbabu* | קֶצֶף, קָצַף; זַעַם, זָעַם, זוֹעֵם; עֶבְרָה; רָגַז; כָּעַס; קוֹצֵף; שַׁלְהֶבֶת־זַעַם (draft) | Ludlul's table: one Hebrew per lemma |
| *arnu*, *annu*; *ḫīṭu*, *ḫiṭītu*, *ḫaṭû*, *šêṭu*; *gillatu*; *šērtu*; *ennettu*; *anzillu*, *ikkibu*; *egû* | עָווֹן; חֵטְא, חָטָא; פֶּשַׁע; אַשְׁמָה; עֹנֶשׁ; תּוֹעֵבָה; שָׁגָה | all gated: the reader must see which word stands where |
| *paṭāru*; *pašāru*; *ezēbu*; *eṭēru*; *šūzubu*; *gamālu*; *bulluṭu* | פָּטַר; הִתִּיר / נִתְפַּיֵּס; עָזַב; חִלֵּץ; הִצִּיל; חָמַל; הֶחֱיָה | |
| *rēmu*, *rēmēnû*, *tayyāru*; *enēnu* "be gracious"; *dumqu*, *damiqtu* | רַחֲמִים, רַחוּם, שָׁב בְּרַחֲמִים? by sense; חָנַן [cognate]; חֶסֶד (gated) | ↔ Exod 34:6 |
| *ikribu*; *karābu*; *teslītu*; *supû*; *unnīnu*; *tēmīqu*; *takribtu*; *šutēmuqu* | תְּפִלָּה; הִתְפַּלֵּל (to a god) / בֵּרֵךְ; תַּחֲנוּן; תְּחִנָּה; שַׁוְעָה; עֲתִירָה; תְּחִנַּת־בְּרָכָה? (draft) | Ludlul, harmonized 2026-10-21; *takribtu* / *inḫu* / *šigû* (kinds of penitential song): a note on the genre |
| *aḫulap*; *adi mati* | רַב! ★; עַד מָתַי [cognate *mati* ~ `מתי`] ↔ Ps 6:4 (gated) | |
| *inḫu*, *tānēḫu*, *anāḫu*; *dullu*; *murṣu*, *marāṣu*; *diʾu*; *diliptu*; *nissatu*; *pušqu*; *šapšāqu*; *dimtu*; *lallaru*; *qubbû*, *nubû*; *gerrānu*; *bikītu* | אֲנָחָה, נֶאֱנַח; עָמָל; חֳלִי, חָלָה; כְּאֵב־רֹאשׁ; נְדוּדֵי שֵׁנָה; יָגוֹן; מְצוּקָה; מֵצַר; דִּמְעָה; מְקוֹנֵן; קִינָה; תַּאֲנִיָּה; בְּכִי(ת) | |
| *šēdu*, *lamassu*; *ilu* "my god" *ilī*; *ištaru* | רוּחַ־מָגֵן, אֵלַת־מָגֵן; אֵלִי ★; אֵלָה ★ | |
| *šarru*; *bēlu*, *bēlī*; *bēltu*, *bēltī*; *šarratu*; *ardu*; *etellu* | מֶלֶךְ; אָדוֹן, אֲדוֹנִי; גְּבִירָה, גְּבִירְתִּי; מַלְכָּה; עֶבֶד; נָגִיד | `בַּעַל` never for *bēlu* of a god |
| *kibrāt erbettim*; *dadmū*; *nišū*; *tenēšētu*; *awīlu*; *ṣalmāt qaqqadi* | אַרְבַּע הַקְּצָווֹת; הַיִּשּׁוּבִים; הָאֲנָשִׁים; בְּנֵי הָאֱנוֹשׁוּת? (`זֶרַע הָאֱנוֹשׁוּת` CL) by sense; אָדָם; שְׁחוֹרֵי הָרֹאשׁ | `אֱנוֹשׁ` alone reserved (Job, Ps 8) |
| *inbu*; *kuzbu*; *ruʾāmu*; *mēqû*; *mēleṣu*; *dādu*; *lalû*; *ṣīḫtu* | תְּנוּבָה; עֲגָבִים; אַהֲבָה [cognate-sense]; כַּחַל־עֵינַיִם? (draft); עֲלִיצוּת; דּוֹדִים; עֹנֶג; צְחוֹק | `פְּרִי` never |
| *bāštu*; *simtu*; *šarāḫu*; *zaʾānu* | הָדָר; הָרָאוּי / צִבְיוֹן by sense; הִדֵּר, הָדוּר ("boast" הִתְפָּאֵר); עִטֵּר | |
| *parakku*; *gegunnû*; *šubtu*; *ayyakku*; *bītu*; *bābu*; *šigaru*, *sikkūru*; *askuppatu*; *sippu*; *gagû*; *gipāru* | דּוּכָן; גֶּגוּנָּה; מוֹשָׁב (`מִשְׁכָּן` gated); מִקְדָּשׁ (gated); בַּיִת; שַׁעַר; בְּרִיחַ; מִפְתָּן; מְזוּזָה; גָּגוּ (note); גִּיפָּר (note) | |
| *ellu*; *ebbu*; *elēlu*; *mesû*; *kapāru* "wipe" | טָהוֹר; צַח; טָהַר; רָחַץ; כִּפֵּר ★ (DA 6: *akpur pîya* `כִּפַּרְתִּי אֶת פִּי`) | [cognate], the physical sense of `כִּפֶּר` ↔ Isa 6:7 – a finding, in the note |
| *simmiltu* | מַדְרֵגוֹת | the netherworld corpus; `סֻלָּם` never (Gen 28:12 in the note: DB 9!) |
| *ṭiṭṭu*; *binûtu*; *banû*; *patāqu*; *eperu* | טִיט (gated); יְצִיר? no – `מַעֲשֵׂה (יָדֶיךָ)`; בָּנָה; עִצֵּב; עָפָר (gated) | the roots ברא, יצר never |
| *barû*, *bārû*, *bīru*; *têrtu* | בָּחַן, הַבּוֹחֵן, בְּחִינָה; הוֹרָאָה | wisdom corpus; ↔ Ps 7:10, 17:3 |
| *dīnu*, *diānu*, *dayyānu*; *kittu*; *mīšaru*; *kīnu*; *išaru*, *ešēru* | דִּין, דָּן, דַּיָּן; אֱמֶת; מֵישָׁרִים; נֶאֱמָן; יָשָׁר, יִשֵּׁר | `מִשְׁפָּט`, `צֶדֶק` never |

**The parts of the liver and the lamb (DB; drafts, the translator fixes the table before the first line):** *naplaštu* /
*manzāzu* `הַמַּבָּט` / `הַמַּעֲמָד`; *padānu* `הַשְּׁבִיל`, *ḫarrānu* `הָאֹרַח`; *bāb ekallim* `שַׁעַר הַהֵיכָל`; *abullu*
`הַשַּׁעַר הַגָּדוֹל`; *danānu* `הָעֹז`; *šulmu* `הַשָּׁלוֹם`; *martu* `הַמָּרָה` [cognate]; *ubānu* `הָאֶצְבַּע`; *ṣibtu*
`הַתּוֹסֶפֶת`; *nīru* `הַמּוֹטָה`; *kakku* `הַנֶּשֶׁק`; *šēpu* `הָרֶגֶל`; *šīlu* `נֶקֶב`; *ḫašû* `הָרֵאָה`; *naṣraptu* `כּוּר
הַצֶּבַע`; *tākaltu* `הַכָּרִיס`; *libbu* `הַלֵּב`; *kaskasu* `חֹד־הֶחָזֶה`; *tīrānu* `הַפִּתּוּלִים`. The names are speaking names of ominous
places: translated literally, with the anatomical part in the note.

## 3. Formulas (the first copy fixes them; then checked by `FORMULAS_H`)
| Source | Hebrew (draft) | Where |
|---|---|---|
| *ki-ru-gú N-kam-ma* | `קִירוּגוּ רִאשׁוֹן.` / `שֵׁנִי.` … (the laments' Hebrew; a note: the section rubric) | AGA, AGB |
| *giš-gi₄-gál-bi* | `הַגִּישְׁגִּיגַל שֶׁלּוֹ.` (the laments; "its antiphon") | AGA, AGB, ISA, ISL |
| *kūm-ma Ištar* (the refrain) | `– שֶׁלָּךְ הוּא, אשתר.` | ISL i16–i58 |
| *X pâšu īpušam-ma … izzakkar / isaqqar* | `X פתח את פיו, …` / `אל Y דיבר:` (Anzû's strings) | AGA vi14'–16', AGB v5–6 |
| the couplets where *bēlum* returns as *Marduk* (1–2 = 3–4 …) | identical Hebrew but for the name | MD passim |
| *linūḫ libbuk / itapšaḫ kabtatuk* | `ינוח לבך,` / `תהי רגועה … כְּבֵדְךָ` (the translator fixes) | MD |
| *Šamaš bēl dīnim Adad bēl ikribī u bīrim* | `שַׁמַשׁ, אדון הדין; אֲדַד, אדון התפילות והבחינה:` | DA, DB |
| *ina ikrib akarrabu ina têrti eppušu kittam šuknam* | `בתפילה אשר אני מתפלל, בהוראה אשר אני עושה – אמת שִׂים לי!` | DA, DB |
| *našiku(m)* / *našiakkunūšim* | `נושא אני לך` / `נושא אני לכם` | DA, DB |
| *imittam liwir šumēlam litruk* and its reverse (77–) | one pair, reversed word for word | DB 22– / 77– |
| *lū + stative* | `יהי …` / `יהיו …` | DB, AGA v |
| *elēnum … šaplānum šuršūšu erṣetam lū tamḫū* | the three copies identical | PG vi25'–30' |

## 4. Reserved and gated (RESERVED_H in `hymn_tools.py`; with the Akkadian gates of `../אגדות-מלכים/` §13.4)
- **Never in a `>` line** (Psalms, Job, Lamentations, Leviticus, the Song; the apparatus discusses them): `מזמור`, `סלה`;
  the root צדק; the root ישע; the root גאל; the root סלח; `משיח`; `תורה`, `מוסר`; `תם` / `תמים`; `שטן`; `הבל`; `שאול`;
  `אנוש`; `יהוה`, `צבאות`, `אלהים`; `כבוד`; `עולם`, `טרם`; `קרבן`, `חטאת`, `אשם`, `ניחוח`, `תנופה`, `תרומה`; the root קדש
  (but `מקדש` gated); `נביא`; the root ברא; `תהום`; `רקיע`; `תבה`; `אוהל`; `שושנה`, `לבנון`, `תפוח`, `רעיתי`, `פרי`.
- **Gated** to the real counterpart: `תהילה` (*tanittu*), `הלל` (*alālu*), `זמר` (*zamāru*), `שיר` (*šēru*), `תפילה`
  (*ikribu* …), `תחינה` / `תחנון` (*supû*, *teslītu*), `ישר` (*išaru*, *ešēru*, *mīšaru*), `רחם` (*rēmu*), `חנן`
  (*enēnu*), `חסד` (*dumqu*), `חטא` / `פשע` / `עוון` / `אשמה` / `עונש`, `פקד` (*paqādu*), `פדה`, `סבל` (*zabālu*), `כפר`
  (*kapāru*), `קטורת` (*qutrinnu*), `עד מתי` (*adi mati*), `דוד` (*dādu*), `אהב` (*râmu*), `קינה` (*qubbû*, *nubû* …),
  `ריב` (*ṣāltu*), `מקדש`, `משכן`, `יונה` (*summu*), `דמות`, and all of §13.4 there (`טוב`, `שוב`, `קרא`, `ברך`, `גבור`,
  `גורל`, `מבול`, `לוח`, `נחש`, `מלאכה` …).
- A gate that blocks a right rendering is a **tool bug**: write the right Hebrew, report the line; never write around it.
- **Traps:** `אֵלִי` "my god" ("to me"), `אֵלָה` "goddess" ("these"), `אָנוּ`, `סִין`, `שַׁמַשׁ` / `שֶׁמֶשׁ`, `מָמִי`, `רֵעַ`, `אֲנוּנָה`.

## 5. Grammar of the texts (on top of guidelines §6.3 and the legends of kings §13.2)
The OB hymns are in the "hymno-epic" dialect: terminative *-iš* and locative *-um* with suffixes (*qātišša* "in her
hand", *libbuk* "your heart / in your heart"), apocopated suffixes, *šāt* "she of", statives as epithets, Š of *šuprus*
type, chiastic couplets repeating a line with the name filled in ("sing the goddess … / sing Ištar …"): keep the
repetition and the delay of the name. Stative → adjective or participle, never a past. Precative → jussive (`ינוח`,
`תשמח`); cohortative *lu-* → `אֲ…ה נא` / `אזמרה`; vetitive *ē / ayy-* → `אל` + future.

## 6. Merged from the parts
(The coordinator adds one record per part.)

### 6.1 Part A1 (ISA, AGA), 2026-12-22
The proposals of `2-הימנונות-לאשתר/project.md` and `1-שירת-אגושיה/project.md` (part A1, "Proposals": the fixed strings and
the word lists) are **accepted as written and bind**; read both before drafting. They revise §2: *ṣerretu* `רסן`,
*birbirrū* `שביבים`, *eṭlūtu* `עלומים`, *zikrūtu* `גבריות`, *šūpû* (adj.) `רב־יפעה`, *šūpîš* `ברוב יפעה`, *binītu* / *binûtu*
`בניין`, *biniannu* `מבנה`, *nukkuru* `נוכרי` (`שונה` is *šanû*'s), *zikru* / *siqru* `מאמר`, *awātu* `דבר`, *qibītu* `אמירה`,
*etellu* `נגיד`, *dārû* `נצחי`. Rubrics: `קירוגו שני.` …, `הגישגיגל שלו.` (vocalized at the first occurrence per file).
Decisions: *ḫāwiru* of a wife's husband `אִישָׁהּ` (Gilgameš's `חתן` is a proposal of marriage): a split by sense; an erased
line stays `(שורה מחוקה.)`; *nannāru* as a common noun `מְאוֹר` (ISA 31; the moon-god's name is transliterated in Enūma eliš).

### 6.2 Part A2 (AGB, ISL), 2026-12-22
The "Proposals" of `## Part A2` in both `project.md` files are **accepted as written and bind**. The refrain
`– שלך הוא, אשתר.` is checked by script. *qadištu* = `קְדֵשָׁה` [cognate], the only licence of the root קדש (as in the wisdom
and everyday-voices corpora). *šerru* `עולל`, *zikaru* `זכר`, *sinništu* `אישה`, *ṣabātu* `תפס` beside *aḫāzu* / *tamāḫu* `אחז`,
*uzna šakānu* `שׂם אוזן`, *aḫrītiš ūmī* `באחרית הימים`, *nakruṭu* `חס`, *balālu* `בלל`, *šapû* `רעש`, *našû* `נשא`, *puzru* `סתר`.

### 6.3 Part B1 (MG, IB, AN), 2026-12-22
The "Proposals" of `3-תפילות-הסובל/project.md` § Part B1 are **accepted as written and bind**. The main ones for MD, MM, PG, DA, DB:
*unnīnu* `שוועה`, *utnēnu* `שיווע`; *rēma rašû* `קנה רחמים`; *tayyāru* `שב (מכעסו)`; *leqû* of a prayer `לקח`; *inḫu*, *tānēḫu*
`אנחה`; *padānu* `שביל`, *ṭūdu* `נתיב`, *urḫu* `דרך`, *ḫarrānu* `אורח`; *abullu* `שער־העיר`; *kalû* `כלא`; *adirtu* `קדרות`; *uklu* `חושך`;
*lallaru* `מקונן`; *nūbû* / *qubbû* / *dimmatu* `קינה`; *riābu* `גמל`; *mānaḫtu* `יגיע`; *aḫāzu puzra* `אחז סתר`; suffixed "my god" always
vocalized (`אֵלוֹ`, `אֵלְךָ`). Decisions: *anzillu* beside *ikkibu* in one line (MG 14) `תועבה` / `איסור`, a split by sense; Ninšubur's gender
follows each text's grammar (IB feminine, AGB masculine), with a note; *ḫāwiru* has three senses by context (`אִישָׁהּ`, `חתנים`).

### 6.4 Part B2 (MD, MM), 2026-12-22
The "Proposals" of `3-תפילות-הסובל/project.md` § Part B2 are **accepted as written and bind**. Decisions: the witness tags stay in the
`>` line (`{הלוח הקדום}` = a line only the Old Babylonian tablet has, MD; `{לוח B}`, MM), as guidelines §6.8 has them for a recension;
*utukkatu* (the good house-spirit, MM) `רוח`, as Gilgameš's *utukku*: the context separates it from *šāru* "wind".

### 6.5 Part C1 (PG, HM, DA), 2026-12-22
The "Proposals" of `4-הימנונות-לאל-ולמלך/project.md` and `5-תפילות-הבוחן/project.md` (§ Part C1) are **accepted as written and bind**; the
diviner's refrains there are the fixed strings of DA and DB. *gagû* = `גָּגוּ` (PG vi21′); AN 80's broken form stays `*במתחם*`, marked.

### 6.6 Part C2 (DB), 2026-12-22
The "Proposals" of `5-תפילות-הבוחן/project.md` § Part C2 are **accepted as written and bind**; the table of the ominous parts in the head of
`annotated-DB.rtl.md` replaces the drafts at the end of §2 (*nīru* `עול`, as ISA 52; *abullu* `שער־העיר`; *tākaltu* `שק`). SEAL has no
English for DB and Starr 1983 is not reachable: the reading is ours.

### 6.7 Review R1 (AGA, AGB, ISA, ISL), 2026-12-22
34 of 675 lines changed (`## Review R1` in the two `project.md` files). It binds: *laʾištu* `עושקת` (as *laʾšūtu*, ISL i15; not *laʾātu* "swallow"); *kuāti* "you"
(`אין שום אל כמוך`, ISL i14); *siqrū* plural `מאמרים`; *šūpîš* `*ברוב יפעה*` rests on a corrected sign and carries an asterisk.

### 6.8 Review R2 (MG, IB, AN, MD, MM), 2026-12-22
82 of 576 lines changed (`## Review R2` in `3-תפילות-הסובל/project.md`), 34 of them only brackets or lacuna marks. It binds: *qubbû* `קונן` (AN 83; *qabû* has no D stem);
*luʾtu* `רפיון` (as the wisdom corpus and Gilgameš); *ayyišam* `לאי־שם`; *kīma* + noun `כמו`; *uppu* / *ḫuppu* (MD 54, 56) stays `…`.

### 6.9 Review R3 (PG, HM, DA, DB), 2026-12-22
37 of 398 lines changed (`## Review R3` in the two `project.md` files). It binds: the fixed string `נקב *יועלה*` (asterisk: the verb is a guess); *šiāṣu* `ימעטו` (DB 130);
DB asks for good signs in its first half (21, 70) and against the client in its second (74–76, 129): "true, not good" holds for DA and must not be said of DB.

**2026-12-22 harmonization (after Round 10):** *tāḫāzu* `מלחמה` (was `מערכה`): ISL.i33, ISL.ii26, HM.i17, DA.62; *tamḫāru* `מערכה` (was `עימות`): AGA.iii7, AGA.iii11 (and the heading and the intro's quotation), PG.v18'. *unnīnu* `שוועה` is now every Akkadian corpus's.

## 7. The Standard Babylonian prayers and hymns (Round 12 run 5, eBL; projects 6–11)
Fixed 2026-12-23 by the coordinator **before the first line**, after reading every line of the texts in Akkadian. §1–§6 bind; the
wisdom corpus's personal religion (its §2, §3) and Maqlû's rite (`../כשפים-ולחשים/renderings.md` §3) come next. eBL writes `h` for ḫ.
Rows marked *(draft)* are "look for". A fixed string is changed only at its first copy, with a reason in Proposals, and then everywhere.

### 7.1 Names (★ = vocalized at every occurrence; the others at the first occurrence in each text)
| Source | Hebrew |
|---|---|
| Nabû ★; Tašmētu; Zarpānītu; Marduk; Asalluḫi; Šazu; Enbilulu | נָבוּ; תַּשְׁמֵתוּ; צַרְפָּנִיתוּ; מַרְדּוּךְ; אֲסַלּוּחִי; שָׁזוּ; אֶנְבִּילוּלוּ |
| Gula ★; Bau / Baba ★; Ninkarrak; Nintinugga; Ninsun; Nanše; Ninigizibarra; Ninmadiriga | גּוּלָה; בָּאוּ; נִינְכַּרַּכּ; נִינְתִּינוּגָּה; נִינְסוּן; נַנְשֶׁה; נִינִיגִיזִיבַּרָּה; נִינְמַדִירִיגָּה |
| Ea; Enlilbanda; Nudimmud; Ninšīku; Damkina; Damgalnuna; Damkianna | אֵאָה; אֶנְלִילְבַּנְדָּה; נוּדִימּוּד; נִנְשִׁיכּוּ; דַּמְכִּינָה; דַּמְגַּלְנוּנָה; דַּמְכִּיאַנָּה |
| Ellil / Enlil; Ninlil; Ninmaḫ; Bēlet-ilī; Mami ★; Namma; Aya ★; Bunene; Šāla ★; Šalaš | אֶנְלִיל; נִינְלִיל; נִינְמַח; בֵּלֶת־אִילִי; מָמִי; נַמָּה; אַיָּה; בּוּנֶנֶה; שָׁלָה; שָׁלַשׁ |
| Ninurta; Ningirsu; Utaʾulu; Zababa; Pabilsag; Panigara; Ninazu; Lugalbanda; Palil; Erra ★; Girra ★; Nusku; Dagan ★; Tišpak; Ḫaniš; Ištaran; Laḫmu | נִינוּרְתָּה; נִינְגִּירְסוּ; אוּתַאוּלוּ; זַבַּבָּה; פָּבִּילְסַג; פָּנִיגַרָה; נִינַאזוּ; לוּגַלְבַּנְדָּה; פָּלִיל; אֶרָּה; גִּירָּה; נוּסְכּוּ; דָּגָן; תִּישְׁפַּךְ; חָנִישׁ; אִישְׁתַּרָן; לַחְמוּ |
| Inninna / Inninni; Irnina / Irnini; Gušea; Telītu | אִינִינָּה; אִירְנִינָה; גּוּשֵׁאָה (= Agušaya, a note); הַמְיֻמֶּנֶת (an epithet, not a name) |
| Namraṣīt (Sîn, "bright of rising"); Nannaru as a name | נַמְרַצִּית; נַנָּר |
| Babylon; Nippur; Sippar; Borsippa; Uruk; Ur ★; Eridu; Kiš ★; Akkad; Assur; Dilbat; Badtibira | בָּבֶל; נִיפּוּר; סִיפַּר; בּוֹרְסִיפָּה; אוּרוּךְ; אוּר; אֶרִידוּ; כִּישׁ; אַכַּד; אַשּׁוּר; דִּלְבַּת; בַּד־טִיבִּירָה |
| Ekur; Esagil; Ezida; Ešarra; Eanna; Ebabbar(ra); Ešumeša; Eninnu; Duku; Duranki; Ḫursagkalamma; the Apsû | אֵכּוּר; אֵסַגִּיל; אֵזִידָה; אֵשַׁרָּה; אֵאַנָּה; אֵבַּבַּר; אֵשׁוּמֶשָׁה; אֵנִינּוּ; דּוּכּוּ; דּוּרַנְקִי; חֻרְסַגְקָלַמָּה; הָאַפְּסוּ |
| Other temples and Sumerian names | `אֵ…` + the reading, by the vowels eBL gives; hyphen as a maqaf where it helps; the meaning in a note only if eBL's note or a corpus of the folder gives it |
| Assurbanipal; Šamaš-šumu-ukīn; Šarru-kīn (Sargon II: the king who fears the eclipse, SA1a) | אַשּׁוּר־בָּנִי־אַפְלִי; שַׁמַשׁ־שׁוּם־אוּכִּין; סַרְגּוֹן [cognate name, Isa 20:1] |
| Months: Šabāṭu; Abu; Araḫsamnu | שְׁבָט [cognate]; אָב; מַרְחֶשְׁוָן |

### 7.2 The fixed strings of the prayers (`FORMULAS_S` in `hymn_tools.py`; `formulas` counts every copy)
Unvocalized here as in a line, but for the ★ words. Feminine and masculine copies differ only in the ending.
| Akkadian | Hebrew |
|---|---|
| EN₂ (at the opening) | `קסם. …` (Maqlû) |
| KA.INIM.MA ŠU.IL₂.LA₂ X.KAM | `נוסח: נשיאת־יד לX.` – *šu-il₂-la₂* "hand-lifting" = *nīš qāti* `נשיאת יד` |
| DU₃.DU₃.BI / KID₃.KID₃.BI | `מעשהו: …` |
| *anāku annanna mār annanna, ša ilšu annanna ištaršu annannītu* | `אני, פלוני בן פלוני, שֶׁאֵלוֹ פלוני, שֶׁאֵלָתוֹ פלונית,` (Maqlû; a woman: `פלונית בת פלוני`); *mār ilīšu* `בן אֵלוֹ`; *arad pāliḫka* `עבדך היָרֵא אותך` |
| *ina lumun attalî Sîn ša ina araḫ X ūmu Y iššakna* | `מפני רוע ליקוי סִין אשר בחודש X, ביום הY, הושם,` |
| *(ina) lumun idāti ittāti lemnēti lā ṭābāti* | `מפני רוע סימנים ואותות רעים, לא טובים,` – *idātu* `סימנים`, *ittu* `אות` [cognate]: two words, in Maqlû VII 118 too (since 2026-12-23); *idātu* alone is `אותות` |
| *ša ina ēkallīya u mātīya ibšâ* | `אשר בהיכלי ובארצי היו` |
| *palḫākū-ma adrāku u šutādurāku* | `פוחד אני, חרד אני ואחוז־חרדה אני` |
| *lumunšu yâši u bītīya ai iṭḫâ ai isniq ai iqriba ai ikšudanni* | `הרוע שלו אליי ואל ביתי – / אל ייגש, אל יגיע, אל יקרב, אל ישיגני!` (`רועו` reads "his shepherd") |
| *alsīki bēltī izizzīm-ma šimî yâti* | `צעקתי אלייך, גבירתי; עמדי לי ושמעי אותי!` (*šasû* `צעק`; `קרא` is *nabû*'s) |
| *ešʾēki asḫurki kīma sissikti ilīya u ištarīya sissiktaki aṣbat* | `ביקשתיך, פניתי אלייך; ככנף בגד אֵלִי ואֵלָתִי בכנף בגדך אחזתי;` |
| *aššu dīna dânu purussâ parāsu* | `כי לדון דין, להכריע הכרעה,` |
| *aššu bulluṭu u šullumu bašû ittīki* | `כי להחיות ולהשלים – עִמָּךְ,` |
| *aššu eṭēra gamāla u šūzuba tīdî* | `כי לחלץ, לחמול ולהציל – אַתְּ יודעת;` |
| *ina maʾdūti kakkabī šamāmī* | `בין כוכבי השמים הרבים` |
| *bēltu kâši atkalki ibšâki uznāya* | `גבירה, בך בטחתי, לך אוזניי;` |
| *lušpurki ana ilīya zenî ištarīya zenīti* | `אשלח אותך אל אֵלִי המתאנף, אל אֵלָתִי המתאנפת,` (*zenû* `אנף`, Maqlû, the Šamaš hymn) |
| *il ālīya ša šabsū-ma kamlu ittīya* | `אל עירי אשר כועס ורוגז עמי` (*šabāsu* `כעס`, *kamālu* `רגז`) |
| *ilī šabsu litūra ištarī zenītu lissaḫra* | `אֵלִי הכועס ישוב, אֵלָתִי המתאנפת תפנה אליי;` |
| *ša īziza linūḫa ša īguga lippašra* | `אשר זעם – ינוח, אשר קצף – יתפייס;` |
| *aggu libbaka linūḫa kabattaka lippašra* | `לבך הקוצף ינוח, כְּבֵדְךָ יתפייס` (*pašāru* of a god `התפייס`) |
| *ina amāt qibītīki ṣīrti ša ina Ēkur šurbât* | `בדבר אמירתך הנשגבת, המרוממת באכור,` |
| *u annīki kīni ša lā innennû* | `ובהֵן הנאמן שלך, אשר לא יוחלף` (*annu* "yes" `הֵן` ★; *enû* N `הוחלף`) |
| *ina qibītīka ṣīrti ša lā uttakkaru* | `באמירתך הנשגבת, אשר לא תומר` (*nakāru* Dt `הומר`) |
| *ṣābitat abbūt enši; abbūtī ṣabtī qibî dameqtī* | `אוחזת באבהות החלש; אחזי באבהותי, אמרי את חסדי!` (wisdom) |
| *ṣulūlki rapšu tayyarātūki kabtātu libšânim-ma* | `צילך הרחב, שיבות־רחמייך הנכבדות – יהיו לי,` *(draft)* |
| *gimil dumqi u balāṭi elīya šuknī-ma* | `חמלת חסד וחיים שימי עליי,` |
| *leqê unnīnīya; šimê teslītī; mugur supêya* | `קחי את שוועותיי; שמעי את תחנוני; התרצי לתחינתי` |
| *kīniš naplisannī-ma* | `בנאמנות הביטי בי` |
| *dīnī dīn purussâya purus alaktī limad* | `את דיני דון, את הכרעתי הכרע, את הליכתי למד!` |
| *nīš qātīya muḫur* | `את נשיאת ידי קבל` |
| *adi mati bēltī* | `עד מתי, גבירתי,` |
| *narbîka lušāpi dalīlīka ludlul* | `את גדולתך אגלה, את תפארתך אפאר!` (Maqlû, byte for byte) |
| *šamû liḫdûki apsû lirīški* (SS1: *erṣetu lirīška*) | `השמים ישמחו בך, האפסו יגיל בך` (`הארץ תגיל בך`) – *ḫadû* `שמח`, *riāšu* / *rīštu* `גיל`, as all corpora; so Ps 96:11 stands beside it by itself: a finding, in the note |
| *ilū ša kiššati likrubūki; ilū rabûtu libbaki liṭibbū* | `אֵלֵי הכול יברכוך, האלים הגדולים – את לבך ייטיבו` |
| *kittu lizziz ina imittīya mīšaru lizziz ina šumēlīya* | `האמת תעמוד לימיני, המישרים יעמדו לשמאלי` |
| *lubluṭ lušlim-ma* | `אחיה, אֶשְׁלַם,` (unvocalized: "I shall pay") |
| *kišpū ruḫû rusû upšāšû (lemnūtu)* | `כשפים, ריר, כבל, מזימות (רעות)` (Maqlû) |
| the rite: *ana maḫar X ašar šēpu parsat ūra tašabbiṭ mê ellūti tasallaḫ* | `לפני X, במקום שהרגל גזורה ממנו, את הגג תטאטא, מים טהורים תזה,` |
| *nignak burāši tašakkan; miḫḫa tanaqqī; šipta annīta šalāšīšu tamannū-ma tuškên* | `מקטרת ברוש תשים; מִיחוּ תנסך; את הקסם הזה שלוש פעמים תמנה, ותשתחווה` (*miḫḫu*, a beer, transcribed) |
| ESM: *šumka X … zikirka Marūtuk-ma* | `שמך X … זִכרך – מרדוך.` – *šumu* `שם`, *zikru* `זכר` [cognate], side by side as in Exod 3:15 (a note only) |
| EB 82–85 *ikarrabū ana Marūtuk* | `… מברכים את מרדוך` · QN *mamman ul ileʾʾi* `איש לא יוכל` · BG *… anākū-ma* `… – אני!` *(draft)* |

### 7.3 Words these texts will meet (drafts; `prec` and the data files show more)
*qibītu* `אמירה`, *amātu* `דבר`, *zikru* "utterance" `מאמר` / "name, mention" `זכר`; *šurbû* `מרומם`, *ṣīru* `נשגב`, *šaqû* `גבוה`, *gitmālu* `מושלם` (`תמים` never), *gašru* `כביר`, *dannu* `חזק`, *šūpû* `רב־יפעה`,
*kanūtu* / *kunnû* `מטופח`, *muttallu* (fix at the first copy); *etellu* `נגיד`, *rubû* `נשיא` (wisdom; `שר` is *šarru*'s false friend), *malku* `נסיך`, *massû* `מנהיג`, *apkallu* `חכם`; *tašmû*, *magāru*, *salīmu*: `היענות`, `ריצוי`, `השלמה` (`שלום` is
*šulmu*'s); *egerrû* `קול־מקרה`; *bāštu* `הדר`, *dūtu* `און`; *šēdu* / *lamassu* `רוח־מגן` / `אֵלַת־מגן`; *šubarrû* `פטור`; *šēṭu*, *egû*, *ḫaṭû* as §2; *eʾiltu* `חוב`; *bulluṭu* `החיה`; *asû* / *asâtu* `רופא(ה)`; *šīmtu* `גורל`, *gišḫurru* / *uṣurtu*
`צורה`; *markasu* `מוסרה` (Enūma eliš); *ḫamāmu* (of the *parṣu*) `אסף`; *abūbu* `מבול`; *kippatu* `חוג`; *ikkaru* `איכר`; *ṣerretu* `רסן`; *dadmū* `יישובים`; *baʾūlātu* `נתינים`; *apâtu* `הרבים`; *šārtu* / *šillatu*, *gullulu* `פשע`; the self-praise of a goddess in feminine.
**Reserved, as §4**, and it will be tempting here: no `צדק`, `ישועה`, `מושיע`, `סלח`, `מזמור`, `תמים`, `כבוד`, `עולם`, `תורה`; *mīšaru* `מישרים`, *kittu* `אמת`; the healer Gula is `רופאה`, "her hands' work" is never `ברא`.

### 7.4 Merged from the parts
**UI-A (SI1–SI5, SI8), 2026-12-23.** The "Decisions" and "Proposals" of `6-נשיאת-יד-לאשתר/project.md` § UI-A are **accepted as written and bind** every later text: read both lists before drafting (light, epithets, the sufferer, the plea, the rite). The heads: *aḫulapki* `"רַב!" (מפיך)`,
*aḫulap* + noun `"רַב!" על …`; *ilūtu* `אֵלוּת`, vocalized (ISL i2, vi and MD aligned the same day, from `אלוהות`); *šamāru* "extol" `העריץ`.
**UI-B (SI10–SI31), 2026-12-23.** The "Decisions" and "Proposals" of § UI-B are **accepted as written and bind**. Ruled: *šarāḫu*, *šarḫu*, *šitarruḫu* in the Standard Babylonian texts `הידר` / `הדור` / `מתהדר` (`פאר` is *dalālu*'s; the noun *bāštu* `הָדָר` stays beside it, a split by word class); the Old Babylonian texts keep `התפאר`: for the lead.
**UG-A (SN1, SL1a, SL1b, SE1a, SE2, SD1, SB1, SB2), 2026-12-23.** The "Decisions" and "Proposals" of `7-נשיאת-יד-לאלים/project.md` § UG-A are **accepted as written and bind**.
**UG-B (SG1a–SK5), 2026-12-23.** The "Decisions" and "Proposals" of § UG-B are **accepted as written and bind**.
**GU (BG, SYG), 2026-12-23.** The "Decisions" and "Proposals" of `8-ההימנונות-לגולה/project.md`, with its tables of the synonyms of strength and of the names, are **accepted as written and bind**; the refrain of self-praise is `… – אני!`.
**GP (GPN, GPI), 2026-12-23.** The "Decisions" and "Proposals" of `9-התפילות-הגדולות/project.md` are **accepted as written and bind**.
**TH-A (ESM, NM, SYI, NS), 2026-12-23.** The "Decisions" and "Proposals" of `10-ההימנונות-התאולוגיים/project.md` § TH-A are **accepted as written and bind**.
**TH-B (QN) and EL (EB), 2026-12-23.** The "Decisions" and "Proposals" of `10-…/project.md` § TH-B and `11-רוממות-בבל/project.md` § EL are **accepted as written and bind**. The drafting is complete: 2,374 entries.

### 7.5 The independent reviews
**R1 (project 6), 2026-12-23.** 42 of 501 lines changed (`## Review 1` there). It binds: the pronoun `אַתְּ` "you" vocalized wherever `את` could be the object marker; `אֶשְׁלַם`; `הַמְּסַפֵּר`; *nammaššû* `הַנָּע שב־`; *uʾʾurtu* `צו`; *tūšaru* `שדה־הקרב`; *damqāti īnāki* `עיני חסדך` (SI2 53; MD 171 too, since 2026-12-23).
**R2 (project 7), 2026-12-23.** 48 of 643 lines changed (`## Review 2` there). It binds: `עִמָּךְ` / `עִמְּךָ`, `עִמִּי` vocalized; `הַיַּמִּים` "the seas"; `שִׁפְעָה` "abundance" and `תוּמַר` vocalized. The older texts of this corpus were aligned for these and for `אַתְּ`, `הַמַּרְאֶה` (AGA vi47′, ISL v27′, v39′, v40′, IB 20, AN 55, 135, MG 26, MD 108).
**R3 (projects 8, 9), 2026-12-23.** 47 of 665 lines changed (`## Review 3` in both). It binds: *lipû* `חֵלֶב`; *uzzatu* `זעם` (as *uzzu*); *kamāru* `צבר`; *karru* `מעטה האבל`; `קְנֵה`, `הָקֵם`, `לֶחְיְךָ` / `לֶחְיֵךְ`, `הֶעֱרִיץ` vocalized. Aligned elsewhere: MD 150, 154, 206, SI3 6, NM 18, SI13 x+11, ISL ii26.
**R4 (projects 10, 11), 2026-12-23.** 66 of 565 lines changed (`## Review 4` in both). It binds: *ašar* "where" is never `במקום` + a noun ("instead of"); *miṭṭu* `אַלָּה` (Enūma eliš); *šurbû* (verb) `רומם`; *surriš* `מיד`; `עִמְּךָ` "with you" vocalized. Aligned elsewhere: GPN 184, DA 22, 59, 63, MD aii7′. **All 2,374 lines are reviewed: 203 changed (42 + 48 + 47 + 66).**

**2026-12-23 harmonization (after Round 12):** *qimmatu* of hair `תלתלים` (was `בלורית`, the laws' slave-lock): NM 9, ISL i38, i47; *šarḫu* `הדור` in the Old Babylonian texts too: ISA 11 (*šarāḫu* Št "boast" `התפאר`, AGA vii40′, and *šarḫiš*, *mašraḫu* `פאר` stay); *idātu* standing alone `אותות`: BG 37, GPN 115 (beside *ittātu*, and in SS1 19, `סימנים`); *damqāti īnāki* `עיני חסדך`: MD 171; *ḫiādu* `הגיד`: MD 129; *padû* beside *nakruṭu* `פדה`: GPI 236. The independent reading of the lines aligned after the reviews changed AN 135 (`הַמַּרְאָה`, feminine). *ḫengallu* stays `שִׁפְעָה` here, beside *nuḫšu* `שפע` (`reports/round-12/harmonization-batch-A.md`).

**2026-12-25 harmonization (after Round 13):** *ḫiāṭu* `חקר` in every corpus (was `סקר`, *ašāru*'s): AN 69; so *sanāqu* "question" there `*בדוק*` (was `*חקור*`): AN 54. The idiom *arkata parāsu* stays `חקר את עניינ־`. `הָאֵם` "the mother" vocalized where the bare word was heard as "whether": AN 47 (`reports/round-13/harmonization-batch-S.md`).
