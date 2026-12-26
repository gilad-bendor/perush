# Shared renderings: the legends-of-kings corpus (Enmerkar and the Lord of Aratta; the Sargon Birth Legend)

Binding for both projects of this folder (`corpus.md`). Echo tags follow guidelines §6.4: [cognate], [equivalent],
[divergence], [absent]. Fixed by the corpus coordinator before the first part was drafted (2026-10-21), from the
earlier corpora and a reading of the whole transliteration of both texts. Translators propose additions in
`project.md`; the coordinator merges them here (§9). **The translator of a formula's first occurrence may revise a
pre-set rendering of §3 with the reason in `project.md`; after that it binds every copy** (and the regex in
`kings_tools.py` FORMULAS is updated).

## 0. Inheritance
1. **Sumerian (EA):** the temple, lament and creation corpora bind, most recent first:
   `../כתבי-לגש/renderings.md` (all of it, with §9), `../קינות-על-ערים/renderings.md`,
   `../סיפורי-הבריאה-המסופוטמיים/renderings.md` §5–§8 and their project files. Look a word up before fixing it:
   `python3 -I kings_tools.py grep all '<regex>'` searches the `>` lines of all of them.
2. **Akkadian (SB):** the flood corpus's shared renderings (`../סיפורי-המבול-המסופוטמיים/renderings.md`), the
   Gilgameš corpus (`../אפוס-גילגמש/renderings.md`), the law corpus (`../חוקים-ובריתות/renderings.md`) and the
   wisdom corpus; guidelines §6.7.
3. **A Sumerian word takes the Hebrew of its Akkadian equivalent** (law corpus §6, lament §0, temple §0.2). In this
   corpus that rule makes the two texts meet: Sum. *bal* "cross (a mountain)" = Akk. *nabalkutu* = `חָצָה`; Sum.
   *kur₂* "be different, change" = `שִׁנָּה` (adj. `שׁוֹנֶה`; since the 2026-11-15 harmonization Akk. *nakāru* D is
   `הֵמִיר` / `הֵסִיר` by sense, `שִׁנָּה` belonging to the cognate *šanû*; *kur₂* keeps `שִׁנָּה` – for the lead to
   confirm; `נָכְרִי` only for *kur₂* "foreign,
   hostile", lament §9); Sum. *eme* = Akk. *lišānu* = `לָשׁוֹן`; Sum. *esir₂* = Akk. *iṭṭû* = `חֵמָר`; Sum. *šeg₁₂* =
   Akk. *libittu* = `לְבֵנָה`; Sum. *dugud* = Akk. *kabtu* = `כָּבֵד`.
4. **Cross-corpus choices, followed as the most recent corpus has them** (settled by the lead's harmonization of
   2026-10-21, §9.6, where marked): Inana = `אִינַנָּה` ★ (settled); *me* = `הַ־מֶה` ★ (settled); *uĝ₃* = `עָם` (a
   city's or land's people; `הָאֲנָשִׁים` for humankind: settled, by sense); *nam-šub* (= Akk. *šiptu*) = `קֶסֶם`
   (settled: *nam-šub* = *tu₆* = *šiptu* = `קֶסֶם`, Akk. *tû* = `לַחַשׁ`; not `חֶבֶר`); *ĝidru* = `שַׁרְבִיט`
   (laments, Gudea; creation 2 has `מַטֶּה`); bitumen: *iṭṭû* (ESIR) = `חֵמָר` (flood corpus, Gudea *esir₂*), *kupru*
   = `כֹּפֶר` (not in these texts) (settled, as now).

## 1. Names
Vocalized at the first occurrence in each annotated file; afterwards plain spelling, **except ★, vocalized at every
occurrence** (`kings_tools.py verify` checks those it can).

| Source | Hebrew | Notes |
|---|---|---|
| Enmerkar (*en-me-er-kar₂*); *dumu {d}utu* | אֶנְמֶרְכַּר; בֶּן אוּתוּ ★ | King of Uruk (Sumerian King List: son of Meskiaĝgašer, 420 years; before Lugalbanda and Gilgameš). Mittermayer: Enmerkara. "Son of Utu" = descended from the sun-god (the dynasty's claim). |
| Aratta; *en aratta{ki}* | אָרַטָּה (temple corpus); אֲדוֹן אָרַטָּה | A city "beyond seven mountain ranges", in Iran (location unknown; Jiroft? Kerman?); a source of metals and lapis lazuli. The lord of Aratta is never named in this text (in Enmerkar and Ensuḫkešdana: Ensuḫkešdana). |
| Uruk (*unug{ki}*); Kulaba (*kul-aba₄{ki}*); *unug kul-aba₄* | אוּרוּךְ (note at the first occurrence: = `אֶרֶךְ`, בראשית י:י); כּוּלַבָּה; אוּרוּךְ־כּוּלַבָּה | Guidelines §6.4 (the Uruk rule): `אוּרוּךְ`, never `ארך`/`אֶרֶךְ` in a `>` line. Kulaba = a district of Uruk (An's temple quarter). *šeg₁₂ kul-aba₄* "brick(-built) Kulaba" = `לְבֵנַת כּוּלַבָּה` (§3). |
| E-ana (*e₂-an-na*); *ĝi₆-par₄*; E-zagin (*e₂-za-gin₃*); Abzu; E-nun; Eridug | אֵאַנָּה; גִּיפָּר; אֵזַגִּין; הָאַפְּסוּ; אֵנוּן; אֶרִידוּ | E-ana "house of heaven" (Inana's temple in Uruk); *ĝipar* the residence of the *en*; E-zagin "lapis-lazuli house" (Inana's temple in Aratta); Abzu the subterranean fresh water and Enki's temple in Eridu. Meanings in a note at the first occurrence. |
| Gods: Inana ★; Utu ★; An ★; Enlil; *{d}en-lil₂ ban₃-da ki-en-gi-ra*; Enki; Nudimmud; Nanna; Iškur; Nisaba; Nanibgal; Dumuzid; Ama-ušumgal-ana; Ĝeštin-ana; *{d}lamma* | ★ אִינַנָּה; ★ אוּתוּ; ★ אַן; אֶנְלִיל; אֶנְלִיל הַצָּעִיר שֶׁל שׁוּמֶר ★; אֶנְקִי; נוּדִימּוּד; נַנָּה; אִישְׁכּוּר; נִיסַבָּה; נַנִּיבְּגַל; דּוּמוּזִי; אַמָא־אוּשׁוּמְגַּל־אַנָּה; גֶּשְׁתִּין־אַנָּה; אֵלַת־הַמָּגֵן | As the temple and lament corpora. Nudimmud = Enki ("creator of the likeness"?); Dumuzi = `תַּמּוּז` in a note only (יחזקאל ח:יד). The "junior Enlil of Sumer" is Enmerkar's epithet for himself (128, 200) or Enki? (open: read the line). |
| Lands: Sumer ★ (*ki-en-gi*); Akkad (*ki-uri*); Šubur; Ḫamazi; Martu; Susa (*šušin*); Anšan; Dilmun; the Zubi mountains (*ḫur-saĝ zubi*); Tigris; Euphrates | ★ שׁוּמֶר; אֶרֶץ אַכַּד (note: `וְאַכַּד`, בראשית י:י; the Sumerian is *ki-uri*); שׁוּבּוּר; חַמָזִי; מַרְטוּ (note: the Amorites, Akk. Amurru; `הָאֱמֹרִי`, בראשית י:טז, in the note only); שׁוּשַׁן (biblical; נחמיה א:א); ★ אַנְשָׁן; דִּלְמוּן; הַרְרֵי זוּבִּי ★; חִדֶּקֶל; פְּרָת | Šubur (Subartu, the north), Ḫamazi (east of the Tigris), Sumer, Akkad, Martu (the west): the four quarters in 141–144. |
| Sargon (*Šarru-ukîn* = Šarru-kīn) | סַרְגּוֹן | The biblical spelling of the same name (`סַרְגוֹן מֶלֶךְ אַשּׁוּר`, ישעיהו כ:א – Sargon II, under whom the legend was probably composed); first-occurrence note: "the true / legitimate king". |
| Akkade (*A-ga-de*) | אַכַּד | Biblical (`וְאַכַּד`, בראשית י:י). |
| Azupirānu | אֲזוּפִּירָנוּ | "Saffron(-town)" (*azupīru* "saffron", eBL): note. |
| Aqqi / Akki (*Ak-ki*) | אַקִּי ★ | Always vocalized (`אכי`, `אקי`). The name may mean "I poured (water)" (*naqû*): note, with ?. |
| Ištar | אִשְׁתַּר ★ | Guidelines §6.4 (never `עַשְׁתֹּרֶת`). |
| Purattu; Tiāmat (*māt tiāmat*); Dūr-ilu (King's reading; Dēr?) | פְּרָת; אֶרֶץ הַיָּם; דּוּר־אִילוּ | *tâmtu* = `יָם` (guidelines §6.7); the Sealand. Dūr-ilu = BÀD.DINGIR, read Dēr by later scholars: note. |

## 2. Grammar (inherited; temple §2, lament §2)
Narrative marû = participle; ḫamṭu = past; *ḫe₂-* + marû = wish / jussive; ***ḫe₂-* + ḫamṭu in narrative or report =
`אָכֵן`** (affirmative); *ga-* = cohortative (`אֲסַפֵּר`); *u₃-* = "when, after" (`כְּשֶׁ־`; in the command formula of
§3 `כְּשֶׁתְּדַבֵּר`); *na-* + marû = `אַל` / "lest" (`פֶּן` — **not** reserved here: Gen 11:4's `פֶּן נָפוּץ` is a real
counterpart of *na-* "lest" only where the source has it); *nu-* = `לֹא`; *nam-* (negative modal) = `לֹא` (`בַּל`);
non-finite *-a* = relative; copula *-am₃* = nominal sentence; *-gin₇* = `כְּ־`; reduplication = plurality or iteration
(never `שוב ושוב`). **The tense of the spell of Nudimmud (134–155) is decided only by the morphology** (ORACC morph,
line by line; ḫamṭu or marû; *ḫe₂-* + which base); the Hebrew must keep its ambiguity where the Sumerian has none
(§4), and the two scholarly readings (a past golden age – Mittermayer, Alster, Klein; a future / wished state – Kramer
1968, ETCSL, Vanstiphout) go into the apparatus.

Akkadian (SB): guidelines §6.3. Preterite = past; *lū* + preterite (the *narû* style: *lū ēpuš*, *lū irāmanni*) =
**affirmative past `אָכֵן`** (not a wish); precative *li-* = jussive (`יִמְשֹׁל`, `יַעֲלֶה`); ventive -*am*/-*nim*
shown where it matters (`אֵלַי`); D = factitive (*urabbânni* `גִּדְּלַנִי`); Š = causative (*ušēlânni* `הֶעֱלַנִי`);
Gtn = iterative (`פַּעַם אַחַר פַּעַם`, never `שוב`).

## 3. Formulas and key phrases (pre-set; revisable at the first occurrence, then binding; checked by FORMULAS)
| Source | Hebrew | Lines / tag |
|---|---|---|
| *kiĝ₂-gi₄-a*; *lu₂-kiĝ₂-gi₄-a* | `שָׁלִיחַ`; `הַשָּׁלִיחַ` | (Agade 162). **`מַלְאָךְ` is reserved** (wisdom corpus; ↔ `וַיִּשְׁלַח יַעֲקֹב מַלְאָכִים לְפָנָיו`, בראשית לב:ד) [equivalent]. |
| *kiĝ₂-gi₄-a X-ra u₃-na-dug₄ u₃-na-de₃-taḫ* (the commission) | `שָׁלִיחַ, אֶל X – כְּשֶׁתְּדַבֵּר אֵלָיו, כְּשֶׁתּוֹסִיף לוֹ –` (X = `אֲדוֹן אָרַטָּה`; `מַלְכְּךָ, אֲדוֹן כּוּלַבָּה`) | 114, 219, 242, 339, 397, 456, 470; *2-kam-ma-še₃ / 3-kam-ma-še₃ u₃-na-dug₄ u₃-na-de₃-taḫ* `שֵׁנִית – כְּשֶׁתְּדַבֵּר אֵלָיו, כְּשֶׁתּוֹסִיף לוֹ –` / `שְׁלִישִׁית – …` (477, 486). *dug₄* = `דִּבֵּר`/`אָמַר`, *taḫ* = `הוֹסִיף`. |
| *e-ne-ra dug₄-mu-na-ab* (end of the commission) | `– אֱמֹר לוֹ!` (plene `אמור לו!`) | 135, 207, 226, 293, 346, 411, 461, 476, 496. |
| *ur₅-gin₇ ḫu-mu-na-ab-be₂-a-ka* | `כַּאֲשֶׁר כָּךְ אָמַר לוֹ –` | 218, 227, 294, 347, 389, 412, 462, 536; *ur₅-gin₇ ḫu-mu-na-ab-be₂* (235, marû: a question/wish) `כך אומַר לו?` (corrected in EA2, §9.2). |
| *X Y-ra gu₃ mu-na-de₂-e*; *X mu-na-ni-ib-gi₄-gi₄* | `X אֶל Y פּוֹנֶה:`; `X מֵשִׁיב לוֹ:` (creation corpus) | 68, 443, 556; 228. *gu₃ de₂* never `קָרָא`. |
| The messenger's journey: *ḫur-saĝ 5 ḫur-saĝ 6 ḫur-saĝ 7-e im-me-re-bal-bal* | `הֲרָרִים חֲמִשָּׁה, הֲרָרִים שִׁשָּׁה, הֲרָרִים שִׁבְעָה – חָצָה.` | 170, 509. *ḫur-saĝ* = `הֲרָרִים` (temple corpus); *bal* = `חָצָה` (= *nabalkutu*, SB I 17). |
| *igi mu-un-il₂ aratta{ki}-aš ba-te* | `עֵינַיִם נָשָׂא – אֶל אָרַטָּה קָרַב.` | 171, 510 [equivalent ↔ `וַיִּשָּׂא אַבְרָהָם אֶת עֵינָיו וַיַּרְא אֶת הַמָּקוֹם מֵרָחֹק` (בראשית כב:ד)]. |
| *kisal aratta{ki}-ka ĝiri₃ ḫul₂-la mi-ni-in-gub*; *šeg₁₂ kul-aba₄{ki}-a-ka ĝiri₃ ḫul₂-la mu-ni-in-gub* | `בַּחֲצַר אָרַטָּה – רֶגֶל שְׂמֵחָה הִצִּיב.`; `בִּלְבֵנַת כּוּלַבָּה – רֶגֶל שְׂמֵחָה הִצִּיב.` | 172, 438, 511; 299, 417. |
| *nam-nir-ĝal₂ lugal-a-na mu-un-zu* | `אֶת סַמְכוּת מַלְכּוֹ – הוֹדִיעַ.` | 173, 512 (Gudea: *nam-nir-ĝal₂* `הסמכות`). |
| *bur₂-ra-bi inim šag₄-ga-na bi₂-ib₂-be₂* | `בְּגָלוּי – אֶת דִּבְרֵי לִבּוֹ אוֹמֵר.` | 174, 377, 513. *bur₂* "loosen, reveal" is gated `פשר` only for a dream (temple corpus): here `בגלוי`. |
| *kiĝ₂-gi₄-a en aratta{ki}-ra mu-na-ab-bal-e* | `הַשָּׁלִיחַ – אֶל אֲדוֹן אָרַטָּה – (אֶת הַדָּבָר) מוֹסֵר:` | 175, 514. *bal* "transmit" (here) ≠ "cross" (170): recorded. |
| *a-a-zu lugal-ĝu₁₀ mu-e-ši-in-gi₄-in-nam*; *en unug{ki}-ga en kul-aba₄{ki}-a-ke₄ mu-e-ši-in-gi₄-nam*; *en-me-er-kar₂ dumu {d}utu-ke₄ mu-e-ši-in-gi₄-nam* | `אָבִיךָ, מַלְכִּי – אֵלֶיךָ שְׁלָחַנִי;`; `אֲדוֹן אוּרוּךְ, אֲדוֹן כּוּלַבָּה – אֵלֶיךָ שְׁלָחַנִי.`; `אֶנְמֶרְכַּר בֶּן אוּתוּ – אֵלֶיךָ שְׁלָחַנִי.` | 176–177, 185, 378–379, 515–516. *gi₄* "send (back)" = `שָׁלַח` here (the `שוב` gate is not triggered). "Your father": the diplomatic language of seniority [equivalent ↔ `בִּנְךָ בֶן הֲדַד מֶלֶךְ אֲרָם שְׁלָחַנִי אֵלֶיךָ` (מלכים ב ח:ט)]. |
| *lugal-za dug₄-ga-ni nam-ĝu₁₀ taḫ-a-ni nam-ĝu₁₀*; *lugal-ĝu₁₀ a-na bi₂-in-dug₄ a-na bi₂-in-taḫ-am₃* | `מַלְכְּךָ – אֲמִירָתוֹ, מַה לִּי? תּוֹסַפְתּוֹ, מַה לִּי?`; `מַלְכִּי – מָה אָמַר, מָה הוֹסִיף – (הִנֵּה):` | 178–179, 185A–B, 380–381, 517–518. [equivalent ↔ `מַה לִּי וָלָךְ מֶלֶךְ יְהוּדָה` (דברי הימים ב לה:כא); `מַה לִּי וָלָךְ כִּי בָאתָ אֵלַי לְהִלָּחֵם בְּאַרְצִי` (שופטים יא:יב)]. |
| *en-e kiĝ₂-gi₄-a kur-še₃ du-ur₂* / *aratta{ki}-aš inim mu-na-ab-taḫ-e* | `הָאָדוֹן – לַשָּׁלִיחַ הַהוֹלֵךְ אֶל הָהָר –` / `אֶל אָרַטָּה – דָּבָר מוֹסִיף לוֹ:` | 156–157, 337–338, 433. |
| *inim gal {d}inana gal-zu inim-ma-ke₄ me-a mu-na-ab-tum₃* | `אֶת הַדָּבָר הַגָּדוֹל שֶׁל אִינַנָּה, יוֹדַעַת הַדָּבָר – אָנָה יָבִיא?` | 72 (ḫu-), 107, 163 (with *gi-zu₂-lum-ma*). *tum₃* = `הֵבִיא` (temple corpus). |
| The Zubi passage (73–78, 108–113, 164–169): *ḫur-saĝ zubi-še₃ … ed₃-de₃* / *ḫur-saĝ zubi-ta … ed₃-de₃* / *šušin{ki}-e kur an-ša₄-an{ki}-a-še₃* / *peš₂ tur-gin₇ giri₁₇ šu … ĝal₂* / *ḫur-saĝ gal-gal ni₂-ba lu-a* / *saḫar-ra … gur₄-gur₄* | the first translator fixes (EA1), the later copies follow with only the verbal forms changed (wish in 73–78, imperative/second person in 108–113, past in 164–169) | *giri₁₇ šu ĝal₂* = `הִשְׁתַּחֲוָה` (temple corpus *kiri₃ šu ĝal₂*); *peš₂ tur* "little mice" `כְּעַכְבָּרִים קְטַנִּים`. |
| The plea and the promise: 38–64 (Enmerkar) ↔ 79–95 (Inana's answer: the same building list in 2nd person) | EA1 fixes 38–64; 79–95 copies its strings with person and mood changed | "Reversal / promise-fulfilment" rule (guidelines §5.2): read 79–95 before fixing 38–64. |
| The threat (115–123 ↔ 187–195 ↔ 487–490) and the demand (124–135 ↔ 196–207 ↔ 491–496) | EA1 fixes; EA2 and EA4 copy, varying only where the Sumerian varies | |
| The answer formula 208–217 ↔ 526–535 | EA2 fixes; EA4 copies | |
| *ĝi₆-par₄ {ĝiš}meš₃ gibil-gin₇ gurun il₂-la-na* | (EA2 fixes) | 216, 266, 534. |
| *ĝidru um-ta-an-kid₇ ḫu-mu-un-da-ĝal₂* / *na₄-gug-ĝiš-dili na₄-za-gin₃-ĝiš-dili-gin₇ šu-ni-a ḫu-mu-un-ĝal₂* / *… igi-ĝu₁₀-še₃ ḫu-mu-un-tum₂* | (EA3 fixes) | 344–346, 386–388, 409–411. |
| The grain: *anše barag la₂-e um-mi-in-la₂* / *anše-bal-e da-bi-a … sig₁₀*; *še guru₇ ka … si zu₂ buru₅{mušen}-e bi₂-in-taḫ* | (EA2 fixes in 282–283; EA3 copies 330–331, 329 = 356) | *guru₇* = `כְּרִי` [cognate loan]; *buru₅* "locust/sparrow" (EA2 decides; `אַרְבֶּה` ↔ Exod 10) . |
| *ur₅ ḫe₂-en-na-nam-ma-am₃* (396, 505, 506); *i₃-ne-eš₂ {d}utu ud ne-a ur₅ ḫe₂-en-na-nam-ma-am₃* (505) | `כָּךְ אָכֵן הָיָה`; `וְעַתָּה – לִפְנֵי אוּתוּ, בַּיּוֹם הַזֶּה – כָּךְ אָכֵן הָיָה!` | Creation corpus; **Curse of Agade 272 verbatim** (`ועתה – לפני אוּתוּ, ביום הזה – כך אכן היה!`) [equivalent ↔ `וַיְהִי כֵן` (בראשית א:ז)]. |
| *en₃-du*; *šir₃*; *nam-šub*; *za₃-mi₂* | `זִמְרָה` (was `זֶמֶר`; EA4 used `זמרה`, harmonized 2026-10-21, §9.6); `שִׁיר`; `קֶסֶם` (§0.4); `תְּהִלָּה` | *X za₃-mi₂* `X – תְּהִלָּה!` (104). |

## 4. Echo control for these texts (read before drafting)
- **Gen 11:1–9.** The Hebrew of the Babel story is reserved (§5) so that its counterparts show as findings:
  `שָׂפָה` (Sumerian has *eme* "tongue" = `לָשׁוֹן`, which is the word of Gen 10:5, 20, 31 – `לִלְשֹׁנֹתָם` – not of
  Gen 11); `דְּבָרִים אֲחָדִים`; `בָּלַל` (*kur₂* is "be different, change": `שׁוֹנֶה`, `שִׁנָּה`); `פּוּץ` / `הֵפִיץ`
  (115–116 "make the people fly off like a dove" is *dal* `עָף` [divergence]); `מִגְדָּל`; `שִׁנְעָר`; `בָּבֶל`;
  `נַעֲשֶׂה לָּנוּ שֵׁם`. `לְבֵנָה` only for *šeg₁₂*, `חֵמָר` only for *esir₂* / ESIR, `טִיט` only for *im*. The building
  that is "brought down from heaven" (43) and the mountain-temple are [divergence]s of `וּמִגְדָּל וְרֹאשׁוֹ בַשָּׁמַיִם`.
- **The tense of 134–155** (§2): Hebrew has a word that keeps the Sumerian ambiguity: *ud-ba* = `אָז` (which in Hebrew
  can open a past or a future: `אָז יָשִׁיר`, `כִּי אָז אֶהְפֹּךְ`, צפניה ג:ט). The verbs follow the morphology; the
  apparatus gives both readings; ETCSL's "may they … address Enlil" and "shall change" are checked against the forms.
- **Exod 4:10.** *ka-ni dugud* = `פִּיו כָּבֵד` [equivalent; *dugud* = Akk. *kabtu*, the cognate of `כָּבֵד`]: so
  `כבד` is gated by *dugud* (§5) and must not appear elsewhere.
- **Writing (500–506).** *im* = `טִיט` (gated; Gudea); *dub* = `לוּחַ`; *gub* "set, stand" = `הִצִּיב` / `הֶעֱמִיד`
  (the words "set" on the clay – not `כָּתַב`, which is *sar*); `לוּחֹת`, `מִכְתָּב`, `חָרוּת` are the Bible's and stay
  in the apparatus (↔ שמות לב:טז).
- **Exod 2:1–10 (SB).** **`תֵּבָה` is reserved** (an Egyptian loan; Noah's and Moses' box): *quppu* "wicker basket,
  box" = `קֻפָּה` (always vocalized; Mishnaic Hebrew `קֻפָּה` is a loan from *quppu* [cognate loan]; Modern "cash box" –
  the vocalization and the note prevent the misreading). `גֹּמֶא`, `סוּף`, `יְאֹר`, `זֶפֶת`, `חָמַר` (the verb), `מָשָׁה`
  / `מְשִׁיתִהוּ` are reserved. *šūru* "reed bundle" = `קָנִים` (`קֻפַּת קָנִים`; **not** `אַגְמוֹן`, which would make
  a sound-echo of `גֹּמֶא` that the Akkadian does not have). **The bitumen is ESIR = *iṭṭû* = `חֵמָר`**, not *kupru*:
  the base text (King 1907: "*iddî*", the logogram ESIR) has no *kupru* (= ESIR.UD.A); the finding is that the Akkadian
  word's Hebrew rendering by the flood corpus's rule is the same word as Exod 2:3's `וַתַּחְמְרָה בַחֵמָר` [equivalent],
  while Gen 6:14's `כֹּפֶר` (*kupru*) is absent. *nadû* "throw" = `הִשְׁלִיךְ` (↔ שמות א:כב `הַיְאֹרָה תַּשְׁלִיכֻהוּ`
  [equivalent]; K 4470's *iddinanni* "gave me" = `נְתָנַתְנִי`); *nāru* = `נָהָר` [cognate]; *elû* Š = `הֶעֱלָה`
  [divergence ↔ `מְשִׁיתִהוּ`]; *dālû* (LÚ.A.BAL) "water-drawer" = `דּוֹלֵה־הַמַּיִם` [cognate: *dalû* ~ `דָּלָה`,
  `דְּלִי`; ↔ `וַתָּבֹאנָה וַתִּדְלֶנָה` (שמות ב:טז), `וְגַם דָּלֹה דָלָה לָנוּ` (שמות ב:יט)] – King reads the logogram
  *nâḳ mê* "irrigator, libation-pourer": both readings in the note; *ana mārūti* = `לְבֵן` / `לְבָנוּת` (↔ `וַיְהִי
  לָהּ לְבֵן`, שמות ב:י [equivalent]); *rabû* D = `גִּדֵּל` (↔ `וַיִּגְדַּל הַיֶּלֶד`); *erû* "conceive" = `הָרָה`, *walādu*
  = `יָלַד` (↔ `וַתַּהַר הָאִשָּׁה וַתֵּלֶד בֵּן`, שמות ב:ב); *puzru* = `סֵתֶר` (↔ `וַתִּצְפְּנֵהוּ`); *šakānu* = `שָׂם`
  (the creation corpus's fixed verb; ↔ `וַתָּשֶׂם בָּהּ אֶת הַיֶּלֶד`, שמות ב:ג – the same verb!).
- **ETCSL's English is the main source of false echoes** (guidelines §5.2): "in a single language", "shall change the
  speech", "the speech of mankind is truly one", "the junior Enlil", "holy" (*kug* = `טָהוֹר`), "temple" (*e₂* =
  `בַּיִת`), "shrine" (*eš₃* = `מִקְדָּשׁ`), "tablet" (*dub*), "wrote" (*gub*), "as on a tablet". Check each.

## 5. Reserved and gated strings (checked by `kings_tools.py verify`; RESERVED_COMMON)
- **Never:** the inherited `עוֹלָם`, `טֶרֶם`, `אֲדָמָה`, `בָּרָא`, `תְּהוֹם`, `מְלָאכָה`, `אֱלֹהִים`, `כָּבוֹד`,
  `שְׁכִינָה`, the root `קדש`, `מַלְאָךְ`, `אֵיכָה`, `קִינָה`; Gen 11's `שָׂפָה` (unless Akk. *šaptu*), `דְּבָרִים
  אֲחָדִים`, `בָּלַל` / `בִּלְבֵּל`, `פּוּץ` / `הֵפִיץ`, `שִׁנְעָר`, `בָּבֶל`, `מִגְדָּל`, `נַעֲשֶׂה לָּנוּ (שֵׁם)`; Exod 2's
  `תֵּבָה`, `גֹּמֶא`, `סוּף`, `יְאֹר`, `זֶפֶת`, `חָמַר` (verb), `מָשָׁה` / `מְשִׁיתִהוּ`.
- **Gated (only with the source word):** `חֵמָר` (*esir₂*, ESIR / King's *iddî*); `כֹּפֶר` (*kupru*); `לְבֵנָה`
  (*šeg₁₂*; also "white" licensed by *babbar*); `טִיט` (*im*); `כָּבֵד` (*dugud*, *kabtu*); `טוֹב` (*dug₃*);
  `ברך` (*šud₃*); `שׁוּב` (*gi₄*, *gur*, *târu*); `עוֹף` / `עָף` (*dal*, Akk. *šâʾu*); `עבד` (*kiĝ₂*, *arad₂*);
  `מִקְדָּשׁ` (*eš₃*); `הֵיכָל` (*e₂-gal*); `אָרַר` (*nam … kud/ku₅*); `נָכְרִי` (*kur₂*); `הִשְׁלִיךְ` (*nadû*, *šub*,
  *ri*); `נָהָר` (*nāru*, *id₂*); `קָרָא` (naming only: *sa₄*, *nabû*, *šuma zakāru*).

## 6. Traps of unvocalized Hebrew
`אותו` (Utu), `איננה` (Inana), `אן` (An), `שומר` (Sumer), `אור` (Urim), `אנשן`, `זובי`, `אכי`/`אקי` (Aqqi), `אשתר`
(Ištar), `המה` (*me*): vocalize at every occurrence (checked). Also: `אֵלִי` / `אֵלַי`; `לְבֵנָה` "brick" (Modern "moon");
`קֻפָּה` (Modern "cash box"); `כָּבֵד` (adj.) / `כָּבֵד` (liver; Gudea) / `כָּבוֹד` (reserved); `שָׂם` / `שָׁם`;
`עָרֵי` / `עָרִי`; `לִבְנוֹת` (build) / `לְבָנוֹת` (white); `הָרִים` (mountains) / `הֵרִים` (raised).

## 7. Shared with the other Round 2 runs (runs 5 and 7: `../העולם-התחתון/`, `../קולות-היום-יום/`)
Fixed here first (2026-10-21) where no earlier corpus had them; the others follow the earlier corpora too: Inana
`אִינַנָּה` ★, Utu `אוּתוּ` ★, An `אַן` ★, Enki `אֶנְקִי`, Nudimmud `נוּדִימּוּד`, Enlil `אֶנְלִיל`, Dumuzid `דּוּמוּזִי`,
Ĝeštin-ana `גֶּשְׁתִּין־אַנָּה`, Nisaba `נִיסַבָּה`, Iškur `אִישְׁכּוּר`, Ištar `אִשְׁתַּר` ★, Uruk `אוּרוּךְ`, Kulaba
`כּוּלַבָּה`, E-ana `אֵאַנָּה`, *ĝipar* `גִּיפָּר`, Eridu `אֶרִידוּ`, Abzu `הָאַפְּסוּ`, Aratta `אָרַטָּה`, Sumer `שׁוּמֶר` ★,
Akkad `אַכַּד`, *me* `הַ־מֶה` ★, *kiĝ₂-gi₄-a* `שָׁלִיחַ`, *ra-gaba* `צִיר` (§9.6), *eme* `לָשׁוֹן`, *nam-šub* `קֶסֶם` (settled 2026-10-21), *nukaribbu* `גַּנָּן`,
*quppu* `קֻפָּה`, *iṭṭû* `חֵמָר`. New here: Ama-ušumgal-ana `אַמָא־אוּשׁוּמְגַּל־אַנָּה`, Nanibgal `נַנִּיבְּגַל`,
Šubur `שׁוּבּוּר`, Ḫamazi `חַמָזִי`, Zubi `זוּבִּי`, Azupirānu `אֲזוּפִּירָנוּ`, Aqqi `אַקִּי`.

## 9. Merged from the parts
### 9.1 Part EA1 (1–155), 2026-10-21
Full list: `1-אנמרכר-ואדון-ארטה/project.md` ("Proposals (EA1)"). Binding for EA2–EA4 (copy the strings exactly where
the Sumerian recurs):
- **Time words:** *ud-ba* / *ud-bi-a* = `אז` (always); *ud re-a* = `בימים ההם`.
- ***kur***: before a country name `ארץ` (`ארץ אַנְשָׁן`, `ארץ דִּלְמוּן`, `ארץ מַרְטוּ`, `אֶרֶץ אַכַּד` for *ki-uri*);
  otherwise `הר`; *kur-kur* `הארצות`; *ḫur-saĝ* `הררים`, *ḫur-saĝ zubi* `הַרְרֵי זוּבִּי` (★ Zubi).
- **People:** *nam-lu₂-ulu₃* `האנושות`, + a city `אנשי X`; *lu₂-u₁₈-lu* `האדם`; *uĝ₃* `העם`; *erin₂* `החיל`.
- **Verbs:** *pa e₃ ak* `הזהיר`; *galam* `בתחכום … עיבד` (2026-10-23 harmonization, was `בכשרון`); *si sa₂* `יישר`; *sikil* `זיכה`; *mu₂* `הצמיח`; *de₆*
  `נשא`; *tum₂* `הוביל`; *tum₃* `הביא`; *ed₃* `עלה`/`ירד`; *pad₃* `מצא`; *zig₃* `קם`; *gul* `הרס`; *dal* (caus.)
  `העיף`; *saĝ keše₂* `ראש קשר`; *u₆ e* `התפעל`; *igi bar* `הביט`; *ĝizzal ak* `קשב עשה`; *na de₅* `עצה נתן`;
  *dub₃ ĝar* `ברך שׂם`; *gu₂ ĝiš ĝar* `צוואר לעץ שׂם`.
- **Fixed strings:** the messenger `שליח – יודע דבר, בעל כוח־עמידה –`; the question `את הדבר הגדול של אִינַנָּה,
  יודעת הדבר – אנה יביא?`; the Zubi passage 108–113 (`אל הַרְרֵי זוּבִּי – תעלה בו!` / `מהַרְרֵי זוּבִּי – תרד עמו!` /
  `שׁוּשַׁן – עד ארץ אַנְשָׁן –` / `כעכברים קטנים – לה ישתחוו!` / `ההררים הגדולים – ההומים מעצמם –` / `בעפר – לפניה
  יתרפסו!`); the threat 115–123 and the demand 124–135 (template for 187–207, 487–496); the counsel 69–70 (for
  626–627); `לְבֵנַת כולבה`; `ככסף בסדק־הסלע`; `כתר־הראש … חבש`; `הר הַ־מֶה הזכים`.
- **Words:** *muš* `נחש`, *ĝiri₂* `עקרב`, *kir₄* `צבוע`, *ur-maḫ* `אריה`, *ur-gir₁₅* `כלב`, *ur-bar-ra* `זאב`,
  *gaba-šu-ĝar* `יריב`, *a-da* `תחרות`, *eme* `לשון`, *ka* `פה`, *anše* `חמור`, *barag* `שק`, *ḫi-li* `חן`,
  *taškarin* `תאשור`, *zag-du₈* `מזוזה`, *si-muš₂* `קרני־זוהר`, *agrun* `חדר`, *kug-me-a* `כּוּג־מֵאָה`, *a-eštub*
  `מֵי־הַשִּׁבּוּט` (always vocalized), *u₈* `רחל`.
- **Tool (EA1):** Zubi and *a-eštub* added to the name traps; the `שוב` gate refined (catches `שב`, `השיב…`, `משיב`, not
  `שבו`/`השיבוט`); `מקינה` is caught by the `קינה` reservation (write `מן הקן`).

### 9.2 Part EA2 (156–307), 2026-10-21
Full list: `1-אנמרכר-ואדון-ארטה/project.md` ("Proposals (EA2)"). Binding for EA3–EA4:
- **Verbs:** *dag* `ברח` (`אבריח`; *šu … dag* `ברחה מ־`); *ḫu-luḫ* `הבהיל`; *sig₁₀* "put" `נתן`; *šu-a gi₄* `לידו
  השיב`; *gu₃ nun e/di* `קול גדול השמיע`; *gu₃ … sig₁₀* `קול השמיע`; *ĝeštug₂ ĝar* `אוזן שׂם`; *taka₄* `עזב`;
  *saĝ šum₂* `ראש נתן`; *saĝ ĝar* `ראש שׂם`; *ud zal* `נגה`; *si* `מילא`; *dub* (grain) `ערם`; *gam* `כרע`.
- **Nouns:** *a-da-min₃* `תחרות`; *gaba-ri* `תשובה`; *piriĝ* `לביא`; *ḫu-ri₂-in* `נשר`; *buru₅* `דרור?`; *sa-par₄*
  `מכמורת`, *ĝiš-bur₂* `פח`; *šubur* `משרת`; *naĝa* `בורית`; *taraḫ-maš* `תיש־היעל`; *muš-saĝ-kal* `הנחש
  המובחר`; *{d}lamma* `אֵלַת־הַמָּגֵן`; *ad₆* `פגר`; *guru₇* `כרי`; *{sa}al-kad₅* `רשתות־המשא`; *anše barag la₂-e*
  `חמורי־המשא`; *anše-bal* `חמורי־חילוף`; *še* `שעורה`; *kisal gu₂-en-na* `חצר אולם־האספה`.
- **Particles:** *tukum-bi* `אם` (law corpus); *i₃-ge-en* `אם אכן` / `אכן`; *a-gin₇* `איך`.
- **Fixed strings:** the answer formula 208–217 (for 526–535, copied exactly), the grain lines 281–284 (for
  329–331, 355–356), *ĝi₆-par₄ {ĝiš}meš₃ gibil-gin₇ gurun il₂-la-na* `בגיפר שלו, הנושא תנובה כעץ־מס צעיר,`.
- **Tool:** the formula check ignores quotation marks; the `שוב` gate anchored (`תשובה` is not a hit).

### 9.3 Part EA3 (308–469), 2026-10-21
Full list: `1-אנמרכר-ואדון-ארטה/project.md` ("Proposals (EA3)"). Binding for EA4:
- ***ur*** in the riddle 457–476 = `כלב` (Mittermayer; ETCSL "champion" recorded); *ur-gir₁₅* is also `כלב`.
- **Fixed strings:** the sceptre 340–346 (for 382–388, 409–411): `'בשרביטי – שורשו: הַ־מֶה של הנסיכות;` / `ענפיו –
  על כולבה – לצל עושה;` / `בענפיו המנצנצים – במקדש אאנה –` / `אִינַנָּה הטהורה – מצננת בהם את עצמה;` / `את השרביט –
  כשיקטום (ממנו) – בידו יהיה!` / `כמחרוזת אודם, כמחרוזת סַפִּיר – בידו יהיה!` / `אדון ארטה – לפניי – יוביל!' – אמור
  לו!"`; the grain 282 = 330 `על חמורי־המשא – בתלותו,`; the dog riddle 457–461 (for 471–476): `'כלב – לא יהיה
  שחור, כלב – לא יהיה לבן,` … `כלבי – עם כלבו – תחרות יעשה,` / `החזק – ייוודע!' – אמור לו!"`; the question 394–396
  `ועתה – איש לאיש מה אמר?` … `מה שאיש לאיש אומר – כך אכן היה!`.
- **Nouns:** *ĝidru* `שרביט`; *gi* `קנה`; *gi su-lim* `קנה־הזוהר`; *im* `טיט` (never `חמר`: that is *esir₂*); *dub*
  `לוח`; *gi-gag* `קולמוס־הקנה`; *munu₄* `מַלְת`; *šag₄-ĝar* `רעב`; *aĝrig* `נאמן־הבית`; *itima* `החדר הפנימי`
  (`היכל` is reserved for *e₂-gal*); *ab-ba-ab-ba* `הזקנים`; *ušumgal* `דרקון`; *edin* `ערבה`; *kaskal* and
  *ḫar-ra-an* `דרך`; *gug* `אודם`; *na₄-gug-ĝiš-dili* `מחרוזת אודם`; the colours *gig₂* `שחור`, *babbar* `לבן`, *su₄*
  `אדום`, *dara₄* `חום`, *sig₇-sig₇* `ירוק־צהוב`, *gun₃-gun₃* `מנומר`; *nam-me* `לא יהיה`.
- **Particles:** *i₃-ne-eš₂* `ועתה`; *lu₂ lu₂-ra* `איש לאיש`; *ur₅ ḫe₂-en-na-nam-ma-am₃* `כך אכן היה` (confirmed).
- **Tool:** the gated strings are tested on the bracket-free transliteration as well (`e₂-⸢gal⸣`); the "openly"
  formula accepts a final `:`.

### 9.4 Part EA4 (470–636), 2026-10-21
Full list: `1-אנמרכר-ואדון-ארטה/project.md` ("Proposals (EA4)"). For a later Enmerkar text (Enmerkar and
Ensuḫkešdana) and for the other corpora:
- **The writing passage:** *ka-ni dugud* `פיו כבד` (501–502; Mittermayer's *inim i₃-dugud* "the matter was heavy"
  in the apparatus); *im* `טיט`, *im šu-rin-na* `טיט־התנור`; *im-e šu ra* `בטיט יד היכה`; *gub* (words on clay)
  `הציב`; *dub-gin₇* `כלוח`; *ud-bi-ta … / i₃-ne-eš₂ …* `לפנים … / ועתה …`; *gag* `יתד`. `כתב` stays out of the
  Hebrew (*sar* only).
- **Nouns:** *tug₂* `בגד`; *saĝ-ki* `מצח`; *eš₂-gar₃* `מכסה`; *ĝiškim* `אוֹת` (vocalized); *a-ma-ru* `מבול`; *a
  nam-til₃* `מֵי החיים`; *lil₂* `מַשַּׁב`; *ug* `לַיִשׁ`; *me-lem₄* `זוהר`; *um-ma* `הזקנה`; *ki-sikil* `עלמה`; *barag*
  (dais) `דוכן` (2026-10-23 harmonization, was `כס`); *aga*, *men* `כתר`; *en₃-du* `זמרה`; *gig* `חיטה`; *gu₂* (pulse) `קטנית`; *eme₅* `אתון`; *dur₃* `עַיִר`
  (vocalized); *ud₅* `עז`; *peš₃* `תאנה`; *ĝeštin* `גפן`; *ur igi-ĝal₂-la* `אוּר־אִיגִיגַלָּה` (name, open).
- **Verbs:** *šu … dag* + object `שמטה מידה`; *šu taka₄* `שלח`; *šu ti* `קיבל`; *igi du₈* `ראה` (≠ *igi bar*
  `הביט`); *dub₂* `נפץ`; *tar* `כרת`; *ur₃* `גרף`; *sud* (water) `הזה`; *gu₂ ĝar* "gather" `יחד שָׂם`; *ĝiš ĝal₂*
  `(צוואר) בעץ נתן`; *šir₃ dug₄* `שיר דיבר`; *bal ak* `לעשות חליפין`.
- **Fixed strings:** `השליח – פיו כבד; אינו יכול להשיבו.`; `לפנים – הצבת דבר על טיט – לא היתה;`; `אחרי שהמבול
  גרף,`; the commission with `שנית` / `שלישית` (477, 486).

### 9.5 The Sargon Birth Legend (SB), 2026-10-21
Full list: `2-אגדת-הולדת-סרגון/project.md` ("Proposals (SB)"). The §4 decisions held against the tablet: *quppu ša
šūri* `קֻפָּה של קנים`; ESIR (*iddî*) = *iṭṭû* `חֵמָר`; *nadû* `השליך`; *elû* Š `העלה`; *dālû* `דולה־המים` (fixed
string `אַקִּי דולה־המים`); *ana mārūti* `לְבֵן` (vocalized); *rabû* D `גידל`; *šakānu* `שָׂם`. New: *entu* / *ēnetu*
`אֵנְתּוּ` (law corpus); *puzru* `סתר`; *peḫû* `אטם`; *bābu* (of a box) `פתח`; *aḫu* (river) `גדה` (`שפה` is
reserved); *nukaribbūtu* `גַּנָּנוּת`; *šarrūta epēšu* `מלכות עשה` (↔ 1 Kgs 21:7); *dannu* `חזק`; *ṣalmāt qaqqadi*
`שחורי הראש`; *akkullu* `קרדום`; *erû* (metal) `נחושת`; *lamû* `סבב`; *nabalkutu* Gtn `חצה, פעם אחר פעם`; *nakāru* D
`שינה`; *rapādu* `שוטט`; *purīmu* `פרא`; *parû* `פרד`; *ṣabītu* `צבייה`; *nēšu* `אריה`.

### 9.6 Cross-corpus harmonization (the lead's decisions), 2026-10-21
2026-10-21 harmonization: one Hebrew per source word across all corpora (STATUS §6). Applied here:
- *za-gin₃* (= Akk. *uqnû*) "lapis lazuli" = `סַפִּיר` [equivalent] (as before in every `>` line; first occurrence in
  each file vocalized: EA 18, 209 = 527, 345 = 387 = 410, 481). The [equivalent] note at EA 18 (Exod 24:10, Ezek 1:26,
  Job 28:6: the biblical stone is lapis lazuli, not the modern sapphire), with the god's beard (209) and Inana's house
  E-zagin (559). `לזורית` is never the rendering; it stays only as the mineral's name in explanations. SB has no
  *uqnû*.
- *šembi(zid)* = `פּוּךְ` (as before: 66, 590; ↔ 2 Kgs 9:30, Jer 4:30 added). Akk. *guḫlu* would be `כָּחָל` (not here).
- *šu-ur₂-men* (= Akk. *šurmēnu*) = `שׁוּרְבִּין` (Gilgameš corpus's form; Mishnaic `שׁוּרְבִּינָא`), was `שׁוּרְמֵן`:
  EA 401 and D (the same half-line, identical Hebrew). *li* = `בְּרוֹשׁ` (*burāšu*); *ḫa-šu-ur₂* `חַשׁוּר` unchanged.
- *ra-gaba* = `צִיר` "envoy", always vocalized (unvocalized `צירי` reads "my birth pangs"), [equivalent] Prov 13:17;
  was `רַכָּב`: EA 363 (the only occurrence; `ra₂-gaba`). *kiĝ₂-gi₄-a* = `שָׁלִיחַ` unchanged. Checked by
  `kings_tools.py` TRAPS (`ציר` must be vocalized when the transliteration has *ra(₂)-gaba*).
- *nam-šub*, *tu₆*, *šiptu* = `קֶסֶם`; Akk. *tû* = `לַחַשׁ` (as before: EA 134, 135, 206, 207; no *tu₆*, *šiptu*, *tû*).
- *en₃-du* = `זִמְרָה` (EA 585 `זמרתה`, as before; §3 row corrected from `זֶמֶר`).
- *guru₇* = *karû* = `כְּרִי` (as before: 284, 285, 329, 356, 485, 551, 601, 621, 625).
- *sizkur₂* = `תְּפִלָּה`, *a-ra-zu* = `תַּחֲנוּן` (as before: 250); *šudu₃* not in these texts.
- *mušen* = `צִפּוֹר` (as before: 116, 188, 507; SB II.5 *iṣṣūru*); *me* = `הַ־מֶה` and Inana = `אִינַנָּה` (as before).
- Not in these texts: *ur₄* "gather" (570 *ur₄-[X]* is a broken name), *kabattu*, *sukkallu* / *sukkal*.

2026-10-23 harmonization (`harmonization--2026-10-23.md`; Enmerkar only – Etana's rows are applied later): *barag* "dais" → `דוכן` (row 5), the formula *na ga-e-de₅ na de₅-ĝu₁₀ ḫe₂-e-dab₅* → `עצה אתן לך – עצתי תיאחז!` (row 13), *galam* → `בתחכום` (row 15); changed lines: EA 498 `על הכס` → `על הדוכן`, 594 `את הכס` → `את הדוכן` (not in the table: the same *barag*); 69, 626 `את עצתי תקבל` → `עצתי תיאחז`; 39, 46 `בכשרון לי תעבד` → `בתחכום לי תעבד`, 263 `בכשרון לך אעבד` → `בתחכום לך אעבד`.

## 10. Etana (project 3, `3-אגדת-אתנה/`; Round 3, run 2, 2026-10-21) – fixed before the first part
Fixed by the coordinator from a reading of all six eBL chapters (585 lines: OB Morgan, OB Susa, MA Aššur, SB I–III)
and the earlier Akkadian corpora (Gilgameš, flood, creation, wisdom, law). **§0.2 (the Akkadian inheritance) binds**;
this section adds what Etana needs and settles its collisions. A translator may revise a §10.3 row at its first
occurrence, with the reason in `project.md`; after that it binds (and FORMULAS in `kings_tools.py` is updated).

### 10.1 Names (★ = vocalized at every occurrence; checked by TRAPS)
| Source | Hebrew | Notes |
|---|---|---|
| Etana | אֵתָנָה ★ | Gilgameš corpus form. Unvocalized `אתנה` reads "I will give" (Gudea `אתנה לך`): always vocalized, also in headings. King of Kiš, "the shepherd who went up to heaven" (Sumerian King List). |
| Kiš | כִּישׁ | First occurrence per file vocalized; note: the first city of kingship after the flood (Sumerian King List). The identification of `כּוּשׁ`, Nimrod's father (בראשית י:ח), with Kiš is a scholarly proposal: the apparatus only, marked so. |
| Šamaš (also OB *šamšum*); the sun *šamšu* | שַׁמַשׁ ★; שֶׁמֶשׁ ★ | Guidelines §6.7: both always vocalized where both occur (Etana has both: MA f+2). Never `שֶׁמֶשׁ` for the god. *qurādu* (his epithet) = `הַגִּבּוֹר`. |
| Anu (OB *ānum*) | אָנוּ ★ | Unvocalized `אנו` reads "we". |
| Enlil / Ellil; Ea; Sîn; Adad; Ištar; Innina | אֶנְלִיל; אֵאָה; סִין ★; אֲדַד; אִשְׁתַּר ★; אִנִּינָה | Sîn: unvocalized reads `סין` (the desert of Sin, Exod 16:1; China). Innina (SB I 21) = Inana by another name: note. |
| Igigū; Anunnakkū; the Sebetti; Šakkan; Anzû | אִיגִיגִי; אֲנוּנָּכִּי; הַשִּׁבְעָה; שַׁכַּן ★; אַנְזוּ | Flood and Gilgameš forms. Šakkan (Gilgameš ★). Anzû (II 72: the eagle cursed as "malignant Anzû"): the lion-headed thunderbird (EA `אַנְזוּד` is the Sumerian form): note. |
| *erû* (the eagle) | נֶשֶׁר | = Gilgameš *arû* (VII 170) and Sum. *ḫurin* (EA 245–247, Gudea): one word for the eagle in every corpus. [equivalent]; note that Akk. *našru* is the cognate of `נֶשֶׁר` and is not used here. Gated (verify). Homonym: *erû* "conceive" (OBS 5 *īrû*) = `הָרָה` (Sargon). |
| *ṣerru* | נָחָשׁ | Gilgameš: `נחש` only for the snake word (gated). |

### 10.2 Grammar (Akkadian; §2 of this file)
Preterite = past; perfect = past (often "then …"); present in narrative = participle or present (`אוכל`, `צד`), in
speech = future; stative = adjective / nominal clause; precative *li-* / *lū* = jussive (`יְהִי`, `תֵּלֵךְ`); *ai* +
preterite = `אַל` + future (`אל יֵצא`); Gtn (*išteneʾʾi*, *ittanallak*, *imtanaḫḫara*) = iterative: a participle or
`פעם אחר פעם` / `יום יום` (never `שוב`); *-ma* not "and then" each time; ventive shown where it means "to me / here".
**OB *ina šiātim lā kaṣrat* (OBM 7) is a stative "was not bound", not "not yet"**: `טֶרֶם` stays reserved (§5) and Gen
2:5's `טֶרֶם יִהְיֶה` goes to the apparatus as [divergence] (Foster's "had not yet been" is rank 3: the classic false
echo of "not yet", guidelines §5.2).

### 10.3 Formulas and repeated passages (checked by FORMULAS where marked ✓)
| Source | Hebrew (plene, unvocalized except names) | Lines |
|---|---|---|
| ✓ X *pâšu īpušam-ma ana* Y *izakkaršu* (OB *izzakaršu*; OB Šamaš *piʾāšu*) | `X פתח את פיו, אל Y דיבר:` | OBM b+3, b+14, c+5, c+8; II 7, 10, 74, 113, 115, 128, 143; III 9, 11. **Etana's formula has no *iqabbi***: so no `ואמר` (the flood / Gilgameš formula `פתח את פיו ואמר, אל Y דיבר:` has it). Order variant *īpuš(am)-ma izakkar(a) ana* Y (II 40, 96) = `X פתח את פיו, דיבר אל Y:`; with *amāta* (III 1) `X פתח את פיו, אל Y … דבר דיבר:`. MA / SB *ana šâšu ana* Y *iqabbi* ("said to him, to Y") – the first translator fixes (e.g. `X אומר לו, לY:`). |
| ✓ *atmu ṣeḫru atar ḫasīsa* / *ana erî abīšu amāta izakkar* | `האפרוח הקטן, יתיר־התבונה,` / `אל הנשר, אביו – דבר דיבר:` | OBS 22–23; MA c+3–4; II 45–46, 98–99. *watmu* / *atmu* = `אֶפְרוֹחַ` (Gilgameš precedent; [equivalent] ↔ `אֶפְרֹחִים` דברים כב:ו; `גּוֹזָל` is reserved: דברים לב:יא, §10.4); *atru* = `יָתִיר` (Enūma eliš *šūtur* `יתיר`); *ḫasīsu* = `תְּבוּנָה` (creation, flood); the epithet is Atra-ḫasīs's name (note). |
| ✓ X *ikkal ineʾʾi ikkalū mārūšu* (SB, MA); OB *erûm īkul īkulū mārūšu* | `X אוכל, סר – אוכלים בניו.`; `הנשר אכל – אכלו בניו.` | II 27–33, MA b+16–20; OBS 9, 11. *neʾû* "turn back, away" = `סָר` (no `שוב`). *bâru* "catch, hunt down" = `לָכַד` (Gilgameš; revised by ET2 from `צָד`, which belongs to *ṣâdu* / *ṣayyādu*): `… – הנחש לוכד,` (OB `לכד`); `רשת שַׁמַשׁ תלכדך` (↔ תהלים לה:ח). |
| ✓ *ša itâ ša šamaš ittiqu* | `אשר יחלוף את גבול שַׁמַשׁ –` | II 17, 19, 49. *etēqu* = `חָלַף` (Gilgameš; ↔ `חָלְפוּ חֹק`, ישעיהו כד:ה); *itû* = `גְּבוּל` (gated; [equivalent] ↔ דברים יט:יד, and Laban's heap `אִם אָנִי לֹא אֶעֱבֹר אֵלֶיךָ אֶת הַגַּל הַזֶּה` בראשית לא:נב). |
| ✓ *šamaš lemniš ina qāt māḫiṣi limalli* (II 18) / *umalli* (II 50) | `שַׁמַשׁ – ברעה – ביד המוחץ ימסרהו!` / `… ימסרהו.` (present: the fledgling's prediction) | *mullû ina qāti* "deliver into the hand": **never `מילא יד`** (Hebrew: ordination – a false echo); *māḫiṣu* = `מוֹחֵץ` (*maḫāṣu* = `מחץ`, law corpus). |
| The curse of the oath: *kakku murtappidu elīšu līšir* | `הנשק המשוטט – עליו יישר!` | OBS 3; MA b+4; II 21. *rapādu* = `שוטט` (Gilgameš), *ešēru* = `ישר` [cognate]. *nērebu* (mountain pass) = `מָבוֹא`, *nērebtu* = `מְבוֹאָה` (ET2: `מַעֲבָר` is Gilgameš's *nēberu*): `יתרחקו ממנו מבואות ההר,`; *ṭūdu* = `נָתִיב`, **_urḫu_ = `דֶּרֶךְ`, _ḫarrānu_ = `אוֹרַח` (vocalized), as in Gilgameš and the wisdom corpus** (harmonized 2026-10-22). |
| ✓ *alik urḫa etiq šadâ* (Šamaš's command; MA d+7 *šadâ ebir*) / execution X *illik ītiq šadâ* | `לך בדרך, חלוף את ההר,` / `X הלך, חלף את ההר.` | II 75, 89, 144, 149; MA d+7 (the tablet has *etiq*, as SB: corrected by ET3). *urḫu* = `דֶּרֶךְ` (Gilgameš; was `אֹרַח` before ET2, 2026-10-22). |
| ✓ *ana zikir šamaš qurādi* | `למאמר שַׁמַשׁ הגיבור –` | II 88, 148. *zikru* = `מַאֲמָר` (Gilgameš); but *zikru* "name, fame" (II 127 *zikirka luštešmi*) = `זִכְרְךָ` [cognate] (↔ `וְזֶה זִכְרִי לְדֹר דֹּר` שמות ג:טו): one lemma, two senses (creation corpus precedent). |
| ✓ The plea: *idnam-ma šamma ša alādi* / *kullimannī-ma šamma ša alādi* / *piltī usuḫ-ma šuma šuknanni* | `תנה לי את עשב הלידה!` / `הראני את עשב הלידה!` / `נסח את חרפתי, שִׂים לי שֵׁם!` | II 140–142 = III 12–14; MA d+4 (OB Morgan c+9 is another wish). *šammu* = `עֵשֶׂב` (Gilgameš, flood: "every `עשב` stands for *šammu*"); *alādu* = `יָלַד` (`לֵדָה`); *kullumu* = `הֶרְאָה` (law corpus); *nasāḫu* = `נָסַח` [cognate]; *pištu* = `חֶרְפָּה` (Gilgameš; [equivalent] ↔ `אָסַף אֱלֹהִים אֶת חֶרְפָּתִי` בראשית ל:כג, gated); *šuma šakānu* = `שָׂם שֵׁם` (Gilgameš; [equivalent] ↔ `וְנַעֲשֶׂה לָּנוּ שֵׁם` בראשית יא:ד): **`שֵׁם` here means "offspring, heir"** – the note says so, and that the Akkadian keeps the one word for both. The plant: [divergence] ↔ `תְּנִי נָא לִי מִדּוּדָאֵי בְּנֵךְ` (בראשית ל:יד); `דּוּדָאִים` reserved. |
| ✓ *ul išmēšunūtī-ma ul išmâ zikir mārīšu* | `לא שמע להם, לא שמע למאמר בניו.` | II 51, 104. |
| ✓ *atkalkum-ma šamaš qurādu* (OB *atkalakkum-ma … qurādum*) | `בך בטחתי, שַׁמַשׁ הגיבור!` | OBS a+11; II 62. *takālu* = `בָּטַח`. |
| ✓ *ūmišam-ma imtanaḫḫara šamaš* (II 123, 133; Gtn) | `יום יום – אל שַׁמַשׁ מתחנן:` | *maḫāru* Gtn "keep appealing to" = `התחנן` (iterative participle). *ūmišam* = `יום יום` (also II 6, OBM b+11). |
| The serpent's lament / the net: *šētka erṣetu rapaštu* / *gišparraka šamû rūqūtu* / *ina šētīka ai ūṣi erû* / *ēpiš lemutti u anzilli* / *mukīl lemutti ana ibrīšu* | ET2 fixes (OBS a+20–24 and II 69–72 in one part) | *šētu* = `רֶשֶׁת` (gated; [equivalent] ↔ `וּפָרַשְׂתִּי אֶת רִשְׁתִּי עָלָיו` (יחזקאל יב:יג)); *gišparru* = `פַּח` (= Sum. *ĝiš-bur₂*, EA `פח`; gated); *erṣetu* = `אֶרֶץ` (also the netherworld: Gilgameš; never `שאול`); *rapšu* = `רָחָב`; *rūqu* = `רָחוֹק`; *lemuttu* / *lumnu* / *lemnu* = `רָעָה` / `רֹעַ` / `רַע` (by form); *anzillu* = `תּוֹעֵבָה` (laments *an-zil*; gated); *mukīl lemutti* "harbourer of evil" = `מחזיק רעה` (*mukillu* = `מַחֲזִיק`, flood). |
| The oath of friendship (II 8–24; OBS 1–4; MA b+1–7) | ET2 fixes | *rūʾūtu* = `עֲמִיתוּת`, *rūʾu* = `עָמִית` (Gilgameš *rūʾu*); *itbāru* = `יְדִיד`; *ibru* = `רֵעַ` (vocalized; Gilgameš); *māmītu* = `שְׁבוּעָה` (wisdom and creation corpora; gated), *tamû* = `נִשְׁבַּע` (gated); *erṣetu* (II 15, "swear by the earth") = `הארץ`; *asakku* = `דבר אסור` (*asakka akālu* `אכל דבר אסור`; Ludlul *asakkiš* = `כדבר אסור`; `חֵרֶם` only in the apparatus, ↔ יהושע ז:א), *anzillu* = `תועבה`, so II 13 = 130 is `תועבת האלים … דבר אסור`; *lemnēti* = `רעות`; *kabtatī tušamriṣ* "you sickened my liver" = `את כבדי החלית` (*kabattu* = `כָּבֵד`, harmonization; gated; *marāṣu* Š = `החלה`). |
| Command / execution: Šamaš's plan II 75–87 ↔ the serpent II 89–92; the eagle's capture II 84–86 ↔ 111, 119–121; the fledgling's warning 47–50 ↔ 100; "searching in front and behind" 107 = 109 (MA c+14–19) | ET3 copies ET2's strings and its own; **the execution in the command's words and order** (guidelines §5.2) | *karšu* = `מֵעַיִם` (Gilgameš; the cognate `כָּרֵשׂ` in a note), *libbu* = `לֵב` / `קֶרֶב` by sense; *kutum libbi* `מכסה הקרביים`; *nakāsu* = `כָּרַת`; *kappu* = `כָּנָף`, *abru* = `אֵבֶר` [cognate; gated; ↔ `עַל אֶבְרָתוֹ` דברים לב:יא, `יַעֲלוּ אֵבֶר כַּנְּשָׁרִים` ישעיהו מ:לא]; *nuballu* (wing, tail?) = ET3 decides (not `כנף`, `אבר`, `נוצה`); *baqāmu* = `מָרַט`; *nadû* = `הִשְׁלִיךְ` (gated) – *ana šuttati nadû* = `השליך אל השוחה` [equivalent ↔ `וַיַּשְׁלִכוּ אֹתוֹ הַבֹּרָה` בראשית לז:כד]; *šuttatu* = `שׁוּחָה` (Gilgameš precedent; gated; ↔ `שׁוּחָה עֲמֻקָּה` משלי כב:יד; `כִּי כָרוּ שׁוּחָה לְנַפְשִׁי` ירמיהו יח:כ); *būrtu* = `בּוֹר` [cognate] (gated); *bubūtu* (hunger) = `רעבון`, *ṣūmu* = `צמא`; *rēmu* D (*rēmannī*) = `רחם` [cognate]; *ērišu* "bridegroom" = `חתן`? – ET3 decides with *nudunnû* (`מַתָּן`, law corpus). |
| Etana's prayer II 134–138 | ET3 fixes | *kubru* "the fattest" = `מִשְׁמַנֵּי` (Gen 27:28's `מִשְׁמַנֵּי` is "from the fat of": ET3 checks the echo, else `חֵלֶב`); *dāmu* = `דָּם`; *kabātu* D = `כִּבֵּד` [cognate] (gated); *eṭemmu* = `אִט`, pl. `אִטִּים` (flood; always vocalized: `אט` reads "slowly"); *palāḫu* = `יָרֵא` (wisdom corpus, of gods); *šāʾiltu* = `שׁוֹאֶלֶת` (Gudea, wisdom; pl. `השואלות`); *maššakku* = `מֻגְמָר` (Ludlul); *ṭubbuḫu* = `טבח` [cognate]. |
| The flights (SB III 30–51, b+25–45; MA i+1–14) | ET4 fixed (§10.6.4): the first flight *ullû* `בֵּרוּ אחד – העלה אותו,` + `"רֵעִי, הִסְתַּכֵּל – הארץ, כְּמוֹ מָה הִיא!` (*naplis … kī mīni*); the second *šušqû* `… – הגביה אותו,` + `"צְפֵה, רֵעִי – הארץ, איך היא!` (*dugul … kī*); the tablet has no *ibrī amur māta mīnâ ibašši* (corrected) | *bēru* = `בֵּרוּ` (Gilgameš; note "double hour, c. 10 km"); *šaqû* D = `הִגְבִּיהַּ` (↔ `אִם תַּגְבִּיהַּ כַּנֶּשֶׁר` עובדיה א:ד [equivalent]); *elû* = `עָלָה`, Š = `העלה`; *šamû* = `שָׁמַיִם` (*šamāmū* poetic: same, noted); *tâmtu* / *tiāmtu* = `יָם` (*tâmtu rapaštu* `הים הרחב`); *mūšaru* "(garden) bed" = `עֲרוּגָה`; *kirû* = `גַּן` (gated: "no garden word without *kirû*"), *nukaribbu* = `גַּנָּן` (gated); *palgu* = `פֶּלֶג` [cognate] (2026-10-23 harmonization, was `תְּעָלָה`); *agappu* / *gappu* "wing, wing feathers" = `אֲגַף` (vocalized; note), *nāṣu* "plumage" = `נוֹצָה` [cognate; ↔ `מָלֵא הַנּוֹצָה` (יחזקאל יז:ג)] (gated); *irtu* "chest" = `חָזֶה`; *idu* "arm, side" = `צַד` / `זְרוֹעַ` by sense; *biltu* = `מַשָּׂא`; *maqātu* "plunge, fall" = `נָפַל`; *šukênu* = `הִשְׁתַּחֲוָה` (Gilgameš); *bābu* = `שַׁעַר` (of the gods) / `פֶּתַח` (of a house); *kunukku* = `חוֹתָם`; *kussû* = `כִּסֵּא`; *nēšu* = `אַרְיֵה` (Sargon), *lābu* = `לָבִיא` [cognate]; *ardatu* = `עלמה` (EA *ki-sikil*). |
| Dreams (MA d+5–6, h+; SB III b+1–16): *šutta amāru* / *naṭālu*; *pašāru* | ET3 / ET4 | *šuttu* = `חֲלוֹם` (flood); *pašāru* = `פָּשַׁר` (never `פָּתַר`; ↔ בראשית מ–מא in the apparatus); *barû* Š (*ušabrânni*) = `הֶרְאָה`; *damqu* (of a dream) = `טוֹב` (gated; *damqu* licenses it). |

### 10.4 Reserved and gated (checked by `kings_tools.py verify ET`; RESERVED_ET, licensed by the eBL lemma)
- **Never** (apparatus only): everything in §5's "never" list (incl. `מִגְדָּל`, `נַעֲשֶׂה לָּנוּ`, `בָּבֶל`, `שִׁנְעָר`,
  `עוֹלָם`, `טֶרֶם`, `אֱלֹהִים`, `מַלְאָךְ`, the root קדש); and for Etana `דּוּדָאִים` (↔ `וַיִּמְצָא דוּדָאִים בַּשָּׂדֶה` (בראשית ל:יד)), `עֲקָרָה`
  (no Akkadian "barren" in these texts; ↔ בראשית יא:ל, כט:לא), `מַמְלָכָה` (↔ `וַתְּהִי רֵאשִׁית מַמְלַכְתּוֹ` (בראשית י:י)), `פָּקַח` (*petû* = `פָּתַח`
  [cognate]; ↔ בראשית ג:ה, כא:יט), `סֻלָּם` (בראשית כח:יב), `גּוֹזָל` (דברים לב:יא), `חֵרֶם` (יהושע ז).
- **Gated** (only with the lemma): `נָחָשׁ` (*ṣerru*), `נֶשֶׁר` (*erû* I), `אֵבֶר` (*abru*), `נוֹצָה` (*nāṣu*), `בּוֹר`
  (*būrtu*), `שׁוּחָה` (*šuttatu*), `רֶשֶׁת` (*šētu*), `פַּח` (*gišparru*), `גְּבוּל` (*itû*), `תּוֹעֵבָה` (*anzillu*),
  `חֶרְפָּה` (*pištu*), `צְרִיחַ` (*dimtu*), `שְׁבוּעָה` (*māmītu*), `נִשְׁבַּע` (*tamû*), `גַּן` (*kirû*), `גַּנָּן`
  (*nukaribbu*), `רְאֵם` (*rīmu*), `כָּבֵד` / `כִּבֵּד` (*kabattu*, *kabātu*), `שׁוּב` (*târu*), `עָף` (*naprušu*, *šâʾu*),
  `הִשְׁלִיךְ` (*nadû*), `נָהָר` (*nāru*), `קָרָא` (*nabû*, *šasû*), `לְבֵנָה` (*libittu*), `טוֹב` (*ṭābu*, *damqu*),
  `ברך` (*karābu*, *ikribu*); `חֵמָר` / `כֹּפֶר` / `טִיט` as §5.
- **SB II 2 *dimta ītepuš*** "he had built a tower": *dimtu* = `צְרִיחַ` (Judg 9:46, 49; a tower-stronghold) –
  [equivalent] ↔ `וּמִגְדָּל וְרֹאשׁוֹ בַשָּׁמַיִם` (בראשית יא:ד); `מִגְדָּל` reserved. Foster italicizes "tower": the
  line is broken and its subject unknown; the note says so. *dimtu* "tear" (II 61 *dimāšu*) = `דִּמְעָה` (a homonym).
- *ṣarbatu* "(Euphrates) poplar" = `צַפְצָפָה` (Modern botany: `צַפְצֶפֶת הַפְּרָת`, *Populus euphratica*), not `עֲרָבָה`
  (Enūma eliš and the Sumerian corpora give `עֲרָבָה` to *ṣēru* / *edin*: a collision); ↔ `צַפְצָפָה שָׂמוֹ` (יחזקאל
  יז:ה – the eagle parable) [equivalent], `עַל עֲרָבִים בְּתוֹכָהּ` (תהלים קלז:ב) in the note. *iṣu* = `עֵץ`.
- Animals (settled by ET2, one Hebrew each, grep-checked): *rīmu* = `רְאֵם` [cognate]; *serrēmu* = `חמור בר`; *armu* = `אַקּוֹ` (pl. `אַקּוֹאִים`); *turāḫu* = `יָעֵל` (= Sum. *taraḫ*, EA, Agade); *ditānu* = `*תְּאוֹ*` (pl. `*תְּאוֹאִים*`; = Sum. *alim*; the `דִּישֹׁן` proposal in a note only); *sappāru* = `*זֶמֶר*`; *ṣabītu* = `צְבִיָּה`; *nimru* = `נָמֵר` [cognate]; *mindinu* = `*בַּרְדְּלָס*`; *būlu* = `בְּהֵמָה` (*būl ṣēri* `בֶּהֱמַת הַשָּׂדֶה`); *nammaštû* = `הַנָּע` (`נָעֵי הקרקע`; never `רֶמֶשׂ`).
- *ṣabātu* = `תָּפַס` (the harmonization: `תָּפַס` in a text that also has *aḫāzu*, OBM a+6); *aḫāzu* (a wife) = `בָּעַל`
  (Gilgameš). *šarrūtu* = `מַלְכוּת`, *šarru* = `מֶלֶךְ`; the insignia: *agû* `כֶּתֶר` (Gilgameš), *kubšu* = `מִצְנֶפֶת`
  (↔ `הָסִיר הַמִּצְנֶפֶת וְהָרִים הָעֲטָרָה` יחזקאל כא:לא [equivalent]), *meānu* (*mīnu*) "crown?" = `עֲטָרָה`,
  *ḫaṭṭu* = `שַׁרְבִיט`, *šibirru* "staff" = `מַקֵּל`? (ET1 decides; not `מַטֶּה`, creation 2's *ĝidru*), *parakku* = `דּוּכָן`
  (2026-10-23 harmonization, was `כֵּס`; EA *barag*; "dais", also a god's sanctuary: II 3 *parakka ša adad* `[דו]כן אֲדַד`). *rēʾû* = `רוֹעֶה` (Gilgameš) [↔
  `אַתָּה תִרְעֶה אֶת עַמִּי` שמואל ב ה:ב]. *urdam šarrūtum ina šamāʾī* = `המלכות – מן השמים ירדה` [equivalent ↔
  Sumerian King List; Gen 10:8–10 in the note]. *libittu* = `לְבֵנָה` [cognate; ↔ בראשית יא:ג] (SB I 5).

### 10.5 The plan of the parts (translator chain; the coordinator merges proposals into §10.6 after each part)
| Part | Lines (eBL labels) | Content |
|---|---|---|
| ET1 | OBM 1–a+13; SB I 1–a+11 (69) | The gods plan the city; no king; kingship comes down from heaven; Ištar seeks a shepherd; Etana and his wife (dream) |
| ET2 | OBS 1–a+24; MA a+1–c+31; SB II 1–72 (179) | The poplar, the oath of friendship, the shared hunt, the eagle's plot, the fledgling's warning, the serpent's lament |
| ET3 | SB II 73–152; OBM b+1–c+9; MA d+1–f+18 (153) | Šamaš's ambush, the eagle in the pit, Etana's prayer for a son, the rescue, the bargain |
| ET4 | SB III 1–c+7; MA g+1–i+18 (184) | The speech of birds, the dreams, the flights to heaven (two ascents), the return, the gates of the gods |

The parts run strictly one at a time (quotas: the user, 2026-10-22; guidelines §5.1): ET2 → ET1 → ET3 → ET4. ET3
follows ET2 (command/execution, the fledgling's warning, the oath's curse); ET4 follows ET3 (the plea, the dreams).

### 10.6 Merged from the parts
#### 10.6.1 Part ET2 (OBS 1–a+24; MA a+1–c+31; SB II 1–72), 2026-10-22
Full list: `3-אגדת-אתנה/project.md` ("Part ET2": proposals). Binding for ET1, ET3, ET4 (copy the strings exactly where the
Akkadian recurs):
- **Revised in §10.3/§10.4:** *bâru* = `לָכַד`; *nērebu* / *nērebtu* = `מָבוֹא` / `מְבוֹאָה`; the animals; **the road words
  harmonized to Gilgameš** (*urḫu* `דֶּרֶךְ`, *ḫarrānu* `אוֹרַח`: OBS.1 changed; the formula `לך בדרך, חלוף את ההר,`).
- **Fixed strings:** the oath `לפני שַׁמַשׁ הגיבור – שבועה נשבעו שניהם.` / `אחרי ששבועה נשבעו שניהם,`; the friendship
  `"לְכָה, נעשה עֲמִיתוּת …` / `נהיה ידידים – אני ואתה!"`; II.12–13 `(אם) רַע אַתָּה – את כְּבֵדוֹ תַּחֲלֶה,` / `תועבת
  האלים – דבר אסור תאכל.` (for II.129–130: `רַע אַתָּה – ואת כְּבֵדִי הֶחֱלֵיתָ!` / `תועבת האלים – דבר אסור אכלת!`); the
  curses (`הנשק המשוטט – עליו יִישַׁר!`; `הפח, שבועת שַׁמַשׁ – יתהפכו עליו, וילכדוהו!` / `… עליך, וילכדוך!`); the hunt
  (`X אוכל, סר – אוכלים בניו.`; `… – הנשר לוכד,`); growth `בני הנשר גדלו, צמחו.`; the plot `הנשר – לבו רעה חשב,` / `חשב
  לבו רעה.` / `לאכול את אפרוחי עמיתו – את פניו שָׂם.`; the eagle's boast `אֶעֱלֶה – ובשמים אֵשֵׁב,` (↔ ישעיהו יד:יג);
  the fledgling `האפרוח הקטן, יתיר־התבונה,` / `אל הנשר, אביו – דבר דיבר:` / `"אל תאכל, אבי! רשת שַׁמַשׁ תלכדך,`;
  `לא שמע להם, לא שמע למאמר בניו.`; `ירד ואכל את בני הנחש.`; the lament (`"בך בטחתי, שַׁמַשׁ הגיבור!` … `עושה רעה, אַנְזוּ –
  מחזיק רעה לרֵעֵהוּ!"`). For ET3 (from MA c+5–c+25 ≈ II 98–117): the second warning and the ambush, in the ET2 table
  "for ET3".
- **Words:** *rūʾūtu* `עֲמִיתוּת`, *rūʾu* `עָמִית`, *itbāru* `יְדִיד`, *râʾu* Gt `הִתְרוֹעֵעַ`; *nīšu* (oath) `חַיִּים`;
  *nabalkutu* of a trap `הִתְהַפֵּךְ עַל` (crossing: `חָצָה`); *ṣillu* `צֵל`, *appu* (of a tree) `צַמֶּרֶת`, *išdu* `יְסוֹד`;
  *watmu* `אֶפְרוֹחַ`, *līdānu* `יֶלֶד`; *kapādu* `חָשַׁב`; *lemuttu* / *lumnu* / *lemnu* `רָעָה` / `רֹעַ` / `רַע`;
  *takālu* `בָּטַח`, *adāru* `חָרַד`; *lū* + *tīde* `אָכֵן יָדַעְתָּ`; *qerbetu* `נָוֶה`; *ukultu* `אָכְלָה`; *šiāḫu* `צָמַח`;
  *ṣupru* `צִפֹּרֶן`; *tarbuʾu* `אָבָק`; *līliātu* `עֶרֶב`; *magāru* `אָבָה`; *gallû* `שֵׁד־גַּלָּה` (netherworld corpus).
- **Left for the end-of-run harmonization** (other corpora): *šarāku* = `הֶעֱנִיק` (= Sum. *rig₇*, EA 614) collides
  with Gilgameš's *qiāšu* = `הֶעֱנִיק`; Enki and the World Order's boat name `אקו־האפסו` (*taraḫ*) against *taraḫ* =
  *turāḫu* = `יָעֵל` (EA, Agade, Etana) and *armu* = `אַקּוֹ`.
- **Tool:** `tools/ebl_fetch.py` fixed (a reconstruction line opening with a logogram, `%sb`, was glued to the previous
  line: SB II 25); `Etana-SB-II` regenerated.

#### 10.6.2 Part ET1 (OBM 1–a+13; SB I 1–a+11), 2026-10-22
Full list: `3-אגדת-אתנה/project.md` ("Part ET1"). Binding for ET3–ET4:
- **Formula:** *X ana šâšū-ma ana Y izzakaršu* (MA *ana šuāšu … izakkaršu*) = `X אליו, אל Y, דיבר:` (fem. `דיברה`;
  I.a+2; for SB III b+15, b+26, b+32, b+36 `הנשר אליו, אל אֵתָנָה, דיבר:`; MA e+14, i+1, i+5, i+12); checked by FORMULAS.
  MA h+13 *… iqabbi* = `X אליו, אל Y, אומר:`.
- **Fixed strings:** the prologue OBM 1–10 = SB I 8–17 (identical Hebrew where the Akkadian is identical);
  `[המל]כות – מן השמים ירדה.` (OBM 14); `לפני אָנוּ, בשמים – שׂוּמִים.`; `שרביט, עטרה, מצנפת ומקל־רועים`.
- **Words:** *eṣēru* = `יָצַר` (not `צָר`, guidelines §6.7: unvocalized `את העיר צרו` reads "besieged"; `יצר` in the
  planning sense, ישעיהו לז:כו); *uššu* = `אֻשִּׁים` [cognate, Aram. `אֻשַּׁיָּא`, עזרא ה:טז]; *libittu* `לְבֵנָה`;
  *šibirru* = `מקל־רועים` (= Sum. *šibir*, EWO 436); *ḫaṭṭu* `שרביט`; *kubšu* `מצנפת`, *meānu* `עטרה`; *parakku* `דוכן`
  (pl. `הדוכנים`; 2026-10-23 harmonization, was `כֵּס`, `הַכֵּסִים`); *ṣapāru* `*משובץ*`; *malāku* G `יעץ`, Gt `נמלך`; *mitluku* `נִמְלָךְ`; *isinnu* `חג`; *šiāmu*
  `גזר`; *rēʾû* `רוֹעֶה`; *itinnu* `בַּנַּאי`; *ḫiāṭu* `חקר` (2026-12-25; was `בחן`); *ina ūmīšū-ma* `ביום ההוא` (Gilgameš); *ina šiātim*
  `בָּהּ`; *eṭemmu* `אִט` (`אִטּוֹ`); *šutta šubrû* `חלום הֶרְאָה`; *marḫītu* `רַעְיָה`; *dadmū* `יישובים`; *ummānu*
  `הָמוֹן`; *dapnu* `עריץ`.
- **Left for the end-of-run harmonization:** *ḫaṭṭu* `שרביט` here and in EA vs `שבט` in Enūma eliš IV 29 and LH
  (proposal: `שרביט` for *ḫaṭṭu* everywhere, `שבט` only for *šabbiṭu*); *parakku* `כֵּס` vs `דוכן` (Enūma eliš) [both settled 2026-10-23: `שרביט`, `דוכן`]; Sum.
  *aga* `עטרת` (EWO 264) vs *agû* `כתר` (Gilgameš); *ṣapāru* `*משובץ*` vs Gilgameš VIII *raʾzu*; *ḫiāṭu* `בחן` vs
  *barû* `בוחן` (Enūma eliš) [settled 2026-12-25: *ḫiāṭu* `חקר`]; *ina ūmīšu* `ביום ההוא` vs `בעת ההיא` (Enūma eliš, Adapa); *barû* Š and *kullumu* both
  `הראה` (one Hebrew for two verbs, as set in §10.3).

#### 10.6.3 Part ET3 (SB II 73–152; OBM b+1–c+9; MA d+1–f+18), 2026-10-22
Full list: `3-אגדת-אתנה/project.md` ("Part ET3"). Binding for ET4:
- **Revised:** *kutum libbi* = `מִכְסֵה הַלֵּב` (not `מכסה הקרביים`: `קֶרֶב` is *qerbu*'s cognate; ↔ the caul fat of
  ויקרא ג:ג); *kubru* = `עֹבִי` (Gilgameš); *šubtu* = `מִשְׁכָּן` (`מַאֲרָב` is Gilgameš's *ušbu*); *maṣû* Št = `חָדַר`
  (II 83, 110; MA c+22 changed from `הגיע?` by the coordinator: `הגיע` is *kašādu*'s). II.133 keeps the Akkadian word
  order (`אֵתָנָה – יום יום – אל שַׁמַשׁ מתחנן:`; the formula check now finds the formula anywhere in the line).
- **Fixed strings and words:** see the ET3 proposals (the plea unchanged; the dream formulas; Etana's epithet `מלך
  הבהמה`; the bargain; the counting pattern of the eagle's attempts). *nuballu* = `*מְנִיפוֹת*`; *šērtu* = `עֹנֶשׁ`
  (Atra-ḫasīs); *ērišu* = `חָתָן`, *nudunnû* = `מַתָּן` (↔ בראשית לד:יב); *sanāqu* = `בִּקֵּר`; *šuʾu* = `שֶׂה`;
  *etēqu* Š = `הֶעֱבִיר`; *mā* = `הֵן`; *šaṭāṭu* = `שִׁסַּע`; *sādu* = `מִגְרָשׁ`; *nāʾeru* = `שׁוֹאֵג` (Gilgameš);
  *unnīnu* `תחנונים` (2026-12-22: `שוועה`); *zikru* "fame" `זֵכֶר`; *petû* (eyes) `פָּתַח` (`פָּקַח` reserved); `אֶתְּנָה` "I will give"
  vocalized (the pun on `אֵתָנָה` noted).
- **Tool:** the eagle gate (`נשר`) is licensed by the transliteration too (OBM b+9 *er[îm* has no eBL lemma).
- **Left for the end-of-run harmonization:** *šērtu* `עֹנֶשׁ` (Atra-ḫasīs) vs `אַשְׁמָה` (Gilgameš, Ludlul); *ērišu*
  `חתן` vs Gilgameš *ḫāmiru* `חתן`; *nāʾeru* `שואג` (Gilgameš) vs `צורח` (Atra-ḫasīs); `אחו` used for two source words
  elsewhere.

#### 10.6.4 Part ET4 (SB III 1–c+7; MA g+1–i+18), 2026-10-22
Full list: `3-אגדת-אתנה/project.md` ("Part ET4"). For a later Akkadian text of this corpus:
- **Fixed strings:** the flights (above, §10.3); the drops *nasāku* `… – זרק אותו,` / `הנשר נפל – וקיבל אותו בכנפיו.`;
  command → execution `על צדיי – שִׂים את זרועותיך!` / `על צדדיו – שָׂם את זרועותיו.` (and the chest, the wings); the
  plea `"רֵעִי, תנה לי את עשב הלידה!` (III 12); the dream ↔ its fulfilment in the same words (`בְּקֶרֶב? שער אָנוּ,
  אֶנְלִיל וְאֵאָה – צעדנו;` ↔ `… – צעדו;`; `השתחווינו זה עם זה – אני ואתה.` ↔ `הנשר ואֵתָנָה – זה עם זה – השתחוו.`).
  Repeated lines: commands end with `!`, executions with `.`.
- **Words:** *târu ana* `נֶהְפַּךְ לְ־` (Gilgameš); *kappu* of a man `כנפיים` (`כַּף` is *rittu*'s; footnote);
  *ina lēt* `אֵצֶל` (`צַד` is *idu*'s); *tēqītu* `סִיכָה` (`משחה` is *piššatu*'s); *maḫāru* Š `*הִקְבִּיל*`; *kiššatu*
  `כֹּל`; *buginnu* `שֹׁקֶת`; *galātu* `הִתְפַּלֵּץ`; *qarānu* `עָרַם`; *palgu* `פֶּלֶג` (2026-10-23 harmonization, was `תְּעָלָה`); *šamû ša anim* `שְׁמֵי אָנוּ`;
  *naš(š)û* "carry" `נָשָׂא` [cognate] (↔ שמות יט:ד).
- **Left for the end-of-run harmonization:** *palgu* `תעלה` vs Enūma eliš's cognate `פֶּלֶג` (proposal: `פֶּלֶג`
  everywhere) [settled 2026-10-23: `פֶּלֶג`]; *buginnu* `שוקת` vs Gilgameš *mašqû* `שוקת` (proposal: *mašqû* `מַשְׁקֶה`) [settled 2026-10-23: *mašqû* `מַשְׁקֶה`]; *galātu* `התפלץ` vs Gudea's
  Sum. *ḫuluḫ* `נבהל`; *qarānu* `ערם` beside EA's Sum. *dub* `ערם`.
- **Tool:** `בֵּרוּ` added to the name traps (unvocalized `ברו` reads "they chose / purify").


2026-10-23 harmonization, Etana (`harmonization--2026-10-23.md` rows 5, 7): *parakku* → `דּוּכָן` (as Enūma eliš, Gilgameš, Maqlû, Ludlul, the Šamaš Hymn, Gudea and Enmerkar; `כִּסֵּא` stays *kussû*'s), *palgu* → `פֶּלֶג` [cognate]; changed lines: I.15 `[הַכֵּסִים?]` → `[הדוכנים?]`, OBM.9 `הַכֵּסִים` → `הדוכנים` (the two lines stay identical), I.23 `את כֵּס השמים` → `את דוכן השמים`, II.3 `[כֵּ]ס אֲדַד` → `[דו]כן אֲדַד`, II.4 `[ב]צל הכס ההוא` → `[ב]צל הדוכן ההוא` (and the II 1–6 heading `הַדּוּכָן שֶׁל אֲדַד`); MA.i+10 `[כ]מי תעלה!` → `[כ]מי פלג!`. No other *parakku* in Etana. Four Bible quotations of §10.3–§10.4 corrected to the repo's text (Ezek 12:13, 17:3; Gen 30:14, 10:10).

2026-10-23 harmonization, Etana, batch C (`harmonization--2026-10-23.md` row 19, revised): *bâʾu* "pass along, go" → `צָעַד` (`עָבַר` is reserved for its cognate *ebēru*; `חָלַף` is *etēqu*'s, II `חלף את ההר`); changed lines: III.b+3 and b+5 `– עברנו;` → `– צעדנו;`, b+40 `– עברו;` → `– צעדו;`, b+42 `– עברו];` → `– צעדו];` (b+5 and b+42 are not in the table: the same verb; the dream and its fulfilment stay in the same words), with the b+3 footnote, the Tablet III introduction, the ET4 fixed strings (§10.6.4) and the project tables. Collision: *akāšu* is also `צעד` (OBS a+3 `הנחש צעד הֵנָּה`), recorded, not changed.

## 11. The Cuthaean Legend of Narām-Sîn (project 4, `4-אגדת-כותה/`; Round 5, run 5, 2026-10-31) – fixed before the first part
Fixed by the coordinator from a reading of eBL's five chapters (345 labels: OB I, OB II, MB A, MB B, SB) and the earlier
Akkadian corpora. **§0.2 and §10 (Etana: the eBL machinery, the Akkadian grammar §10.2, the gated words §10.4) bind**;
this section adds what the Cuthaean Legend needs. The rows are drafts for "look for", never "translate as" (guidelines
§5.2 ★): the translator reads the transliteration first, may revise a row at its first occurrence with the reason in
`project--CL<n>.md`, and after the merge the row binds (FORMULAS in `kings_tools.py`, key CL, is filled then).

### 11.1 Names (★ = vocalized at every occurrence; checked by TRAPS)
| Source | Hebrew | Notes |
|---|---|---|
| Narām-Sîn | נָרָם־סִין ★ | King of Akkade (c. 2254–2218), Sargon's grandson; the legend makes him Sargon's son (SB 2: note). `סין` reads "Sin / China". |
| Sargon (*šarru-kīn*) | סַרְגּוֹן | As project 2 (and ↔ `סַרְגוֹן` ישעיהו כ:א, the Assyrian namesake: note once). |
| Enmerkar | אֶנְמֶרְכַּר | As project 1 (the same king: Narām-Sîn blames his failure to leave a stela). |
| Šamaš (*qurādu*) | שַׁמַשׁ ★ (הַגִּבּוֹר) | §10.1. |
| The gods of the omen list: Ištar, Ilaba, Zababa, Annunītu, Šullat, Ḫaniš | אִשְׁתַּר, אִילַבָּה, זַבַּבָּה, אַנּוּנִיתוּ, שׁוּלַּת, חָנִישׁ | Ilaba: the god of Akkade's dynasty; Zababa: of Kiš (`זַבַּבָּה`, the Hittite myths' form); Annunītu: Ištar as warrior of Akkade; Šullat and Ḫaniš: the flood corpus's pair (guidelines §6.5). |
| Ea; Enlil; Anu; Tiāmat; Bēlet-ilī; the Anunnakkū; Nergal | אֵאָה; אֶנְלִיל; אָנוּ ★; תִּיאָמַת; בֵּלֶת־אִילִי ★; הָאֲנוּנָּכִּי; נֵרְגַּל | Earlier corpora. Bēlet-ilī: unvocalized `בלת` reads "without": vocalized (TRAPS). Nergal: ↔ `וְאַנְשֵׁי כוּת עָשׂוּ אֶת נֵרְגַל` (2 Kgs 17:30): a note at the first occurrence (print the verse). |
| Kutha; Emeslam | כּוּתָה ★; אֵמֶסְלָם | Kutha = the Bible's `כּוּת` (2 Kgs 17:24, 30): the note says so (guidelines §6.4 rule 6: the biblical place name where the Bible names it: the first translator decides between `כּוּת` and `כּוּתָה`, with the reason; the TRAPS row covers `כותה`). Emeslam = Nergal's temple at Kutha. |
| Elam; Dilmun; Magan; Meluḫḫa; Gutium; Subartu; Ummān-manda; Burušḫanda; Puḫlu; Puranšu; Lullubu | עֵילָם; דִּלְמוּן; מָגָן ★; מֵלוּחָה ★; גּוּטִיּוּם; שׁוּבַּרְתּוּ?; אֻמַּן־מַנְדָּה; בּוּרוּשְׁחַנְדָּה; … | Earlier forms first (`עילם`, `דלמון`, `מלוחה`, `גוטיום` exist: grep). Magan: `מגן` "shield"; Meluḫḫa: `מלוחה` "salted": always vocalized (TRAPS). The rest: the translator transcribes from the normalization and records them. |
| The host's family: Anu-banini, Melili, the seven brothers (Memanduḫ, Medudu, …, Ḫurrukidu) | transcribed from N (e.g. `אָנוּבָּנִינִי`, `מֵלִילִי`) | Anu-banini is also a historical Lullubean king (note). |

### 11.2 Grammar
As §10.2. The SB is a first-person royal narrative (*narû*): preterites = past; *lū anāku-ma* "I myself"; the
wisdom of the end (149–180) is mostly **imperatives and prohibitives** (*lā* + present = `לא` + future: "you shall not";
*ai* + preterite = `אַל`): keep the difference visible. *-ma* not "and then" each time.

### 11.3 Formulas and repeated passages (the first copy fixes them; checked by FORMULAS after the merge)
| Source | Hebrew (draft) | Lines (SB; the other versions in `pars CL`) |
|---|---|---|
| *ištar ilaba zababa anunītu* / *šullat ḫaniš šamaš qurāda* | `אִשְׁתַּר, אִילַבָּה, זַבַּבָּה, אַנּוּנִיתוּ,` / `שׁוּלַּת, חָנִישׁ, שַׁמַשׁ הַגִּבּוֹר.` | 12–13, 76–77, 112–113 (vocalized in each copy: ★ names) |
| *ašāl-ma ilī rabûti* | `שאלתי את האלים הגדולים:` | 11, 75, 111. *šâlu* = `שָׁאַל` [cognate]; gated (§11.4). |
| *alsi mārī bārî umaʾʾir* | `הצעקתי את בני הבוחן, ציוויתי (עליהם),` (draft) | 14, 72, 108 (cf. 63 *alsi rēdâ umaʾʾir*). *šasû* "summon" = `הִצְעִיק` (Erra); *wuʾʾuru* "instruct, commission" = the translator fixes (`צִוָּה`? `הִפְקִיד`? grep); *mārū bārî* "sons of the diviner" = the guild of diviners: keep literal `בני הבוחן` (*bārû* = `הַבּוֹחֵן`, the wisdom corpus) and note `בְּנֵי הַנְּבִיאִים` (2 Kgs 2:3) [equivalent]. |
| *sebet ana pān sebet puḫādī alput* | the translator fixes (*lapātu* "touch" = the extispicy act; *puḫādu* = `טָלֶה`) | 15, 73, 109 |
| *ukīn guḫšî ellūti* | `הכינותי מזבחות־קנה טהורים` is **not** allowed (`מִזְבֵּחַ` reserved: the Akkadian has no *zbḥ*): the translator fixes (e.g. `דוכני־קנה`? `מתקני־קנה`?) | 16, 74, 110. *kânu* D = `כּוֹנֵן`; *ellu* = `טָהוֹר` (the root קדש never). |
| *kīam aqbi ana libbīya umma lū anākū-ma* | `כך אמרתי אל לבי: "אני בעצמי …"` (draft) | 79, 89, 124 (↔ `וַיֹּאמֶר … אֶל לִבּוֹ` בראשית ח:כא [equivalent]: the Hebrew idiom is the same; print the verse) |
| *X šattu ina kašādi … ummāna ušēṣī-ma ina libbīšunu ištēn balṭu ul ittūra* | the translator fixes in 85 and copies it in 86–87 | 85–87; *târu* = `שׁוּב` (gated). |
| *ina luṭê luput ina ṣillê šuḫul* ↔ *ina luṭê alput, ina ṣillê ašḫul* | command ↔ execution in the same words and order | 65 ↔ 70–71 |
| *(šumma) dāmū uṣûni* … *amēlūtu šunu* / *šēdu namtaru utukku rābiṣu lemnūtu šipir enlil šunu* | the translator fixes | 66–68 (the demons in a hostile list transliterated, as the wisdom and witchcraft corpora: `שֵׁדוּ`, `נַמְתָּרוּ`?, `אוּטוּכּוּ`, `רוֹבֵץ` [cognate, Gen 4:7]; *šipir enlil* = `מְלֶאכֶת אֶנְלִיל` (*šipru* = `מְלָאכָה`, the user's rule; gated)) |

### 11.4 Reserved and gated (RESERVED_CL; licensed by the eBL lemma)
- **Inherited:** §10.4 (Etana's gates), except its "never" rows for Gen 30 and Gen 10:10 (`דּוּדָאִים`, `עֲקָרָה`,
  `מַמְלָכָה`, `סֻלָּם`), which do not concern this text.
- **New gates:** `מַבּוּל` only *abūbu* (97–98; [equivalent], guidelines §6.7; *abūba šakānu* = `חולל מבול` is Erra's
  formula: SB 97 *šakin abūbu* is a stative – the translator decides and notes it); `מַצֵּבָה` only *narû* (LH, Advice to
  a Prince); `מְלָאכָה` only *šipru*; `שׁוֹאֵל` / `שׁוֹאֶלֶת` only *šâlu* / *šāʾilu* / *šāʾiltu* (Gudea's `שׁוֹאֶלֶת` =
  *šāʾiltu*); `גִּבּוֹר` only *qurādu* / *qarrādu* / *eṭlu*; `מָחָה` only *pašāṭu* (Gen 6:7's `אֶמְחֶה` in the apparatus);
  `זֶרַע` only *zēru* / *perʾu* / *lipliptu*; `צֶלֶם` / `דְּמוּת` only *ṣalmu* / *tamšīlu*.
- **Never** (apparatus only): `נְפִילִים` (Gen 6:4: the created host is the comparison, not the translation);
  `מִזְבֵּחַ` (*guḫšû* is a reed stand); the words of Deut 18:10–11 and 1 Sam 28 (`אוֹב`, `יִדְּעֹנִי`, `קֹסֵם`,
  `מְעוֹנֵן`, `מְכַשֵּׁף`, `חֹבֵר`); plus §5's never list (`בָּרָא`, `עוֹלָם`, `טֶרֶם`, `אֱלֹהִים`, `מַלְאָךְ` …).
- **Precedents to follow** (grep before any other word, ★): *narû* `מַצֵּבָה`; *tupšennu* `תיבת־הלוחות` and *šitassi*
  `וקרא בקול` (SB 1 = Gilgameš I 24–27: copy the Gilgameš Hebrew where the words are the same); *bārû* `הַבּוֹחֵן`;
  *eṭemmu* `אִט` ★; *ummānu* (army) – the translator fixes (Gilgameš `הָמוֹן`, Advice `חַיִל`; *ṣābu* `צָבָא` [cognate],
  law corpus); *amēlūtu* (humankind) – the flood corpus's word; *šubšû* = `הֵבִיא לִכְלַל הֲוָיָה` (guidelines §6.7,
  SB 103); *banû* `בָּנָה`; *apsû* `הָאַפְּסוּ`; *annû* "yes" = `הֵן` (wisdom §11; SB 171 *annû bēlī*); *riābu*
  "requite" = `גָּמַל` and *lemuttu* / *dumqu* (SB 172: ↔ 1 Sam 24:18, Gen 44:4, 50:15–21, Prov 25:21–22: print them);
  *šullumu* `שִׁלֵּם` (reserved, law corpus); *qāta wabālu* "lay a hand on" (SB 125, 148): the translator decides (the
  Bible's `שָׁלַח יָד`, Gen 22:12, 37:22, in the apparatus whatever the choice).

### 11.5 What to look for (both purposes; "look for", never "translate as")
- **Bible:** Deut 17:18–20 and Josh 8:32 (the king's written instruction; the stela for future kings); Deut 18:10–14,
  1 Sam 28:6 (no answer "by dreams, by Urim, by prophets"), 1 Sam 14:36–37, 1 Kgs 22 (asking the god before battle),
  1 Sam 15 (to destroy or spare the enemy); Gen 6:1–4 (beings of mixed nature), Num 13:33; Gen 6:7, 9:11 (Ea: the
  decision to destroy "the seed of mankind"); Lev 26, Deut 28 (plagues, famine), 2 Kgs 6:25, 7:1 (prices in famine);
  Isa 19:2, Mic 7:6 (civil strife); Deut 20 (war); Deut 24:5, Qoh 9:9; Prov 25:21–22,
  1 Sam 24:18, Gen 44:4; Isa 14:12 (the Morning Star: *dilbat* ↔ `הֵילֵל בֶּן שָׁחַר`?); 2 Kgs 17:24–30 (Kutha, Nergal).
- **The soul of the ancients:** the *narû* literature (a fictive stela, a king's lesson to his successors); kingship
  under the omens; the hubris of a king who wants to go "like a brigand"; the despair (*essehi enneši*); the test of
  the strangers' humanity; Ea as the gods' conscience; the New Year rites; the Morning Star (Ištar) as an oracle;
  the ethics of non-resistance; the curse on the enemy land in the voice of a god.

### 11.6 Merged from the parts
(The coordinator adds one record per part: CL1–CL4.)
#### 11.6.1 Part CL1 (SB 1–93), 2026-10-31
The formulas of §11.3 as fixed (now checked by FORMULAS, key CL): `שאלתי את האלים הגדולים,` (75, 111; 11 `[שאל?] …`);
`אִשְׁתַּר, אִילַבָּה, זַבַּבָּה, אֲנוּנִיתוּ,` / `שׁוּלַּת, חָנִישׁ, שַׁמַשׁ הַגִּבּוֹר.`; `הצעקתי את בני הבוחן, ציוויתי (עליהם),`
(14 3rd person `הצעיק … ציווה`; 63 `הצעקתי רַגְלִי, ציוויתי (עליו),`); `שבעה אל פני שבעה טלאים נגעתי,`; `כוננתי
מתקני־קנה טהורים.` (16 `[כונן] …`); `כך אמרתי אל לבי, לאמור – אני עצמי:` (79 = 89 = 124); `בהגיע השנה הראשונה,` and
`… חיל הוצאתי – ומתוכם אחד חי לא שב.` (85; 86–87 the scribe's KIMIN in `( )`); the pin test 65 ↔ 70–71 (`נָגַע` /
`דָּקַר`, `פִּגְיוֹן`, `מַחַט`); 88 `נסערתי, נבוכותי, *נעצרתי*, דאגתי, התייגעתי.` (*sehû* N `נִסְעַר`, *ešû* N `נָבוֹךְ`).
Revised draft rows (reasons in `4-אגדת-כותה/project--CL1.md`): *wuʾʾuru* = `צִוָּה` (*mumaʾʾiru* `מְצַוֶּה`, SB 6);
*guḫšû* = `מִתְקַן־קָנֶה`; *umma* = `לאמור`; Anunītu = `אֲנוּנִיתוּ` (eBL: one n); Subartu = `סוּבַּרְתּוּ`.
Terms: *ummānu* `חַיִל`, *ṣābu* `צָבָא`, *rēdû* `רַגְלִי` ★; *bārû* / *bīru* / *barû* `הַבּוֹחֵן` / `בְּחִינָה` / `בָּחַן`;
*šâlu* `שָׁאַל`, *šāʾiltu* `שׁוֹאֶלֶת`, *šasû* "summon" `הִצְעִיק`; *lapātu* `נָגַע`, *puḫādu* `טָלֶה`; *sapāḫu* `פִּזֵּר` /
`נִתְפַּזֵּר` (`הֵפִיץ` reserved; [equivalent] Gen 11:9); *pagru* `גְּוִיָּה`, *pūtu* `מֵצַח`, *šalamtu* `גּוּפָה` (`נבלה`
trips the `בלל` gate); *perʾu* `צֶאֱצָא` (`זֶרַע` kept for *zēru*); *igigallu* `שֵׂכֶל`; *šuma šūṣû* `הוֹצִיא שֵׁם`; *šullumu*
`מְשַׁלֵּם` (vocalized). Names: the host `אָנוּ־בָּנִינִי`, `מֵלִילִי`, `מֵמַנְדּוּח`, `מֵדוּדוּ`, `תַּרְתַּדָּדָה`, `בַּלְדַּחְדַּח`,
`אַחוּדַנָדִיח`, `חוּרּוּכִּידוּ`; places `פּוּרוּשְׁחַנְדַּר`, `פּוּחְלוּ`, `פּוּרַנְשׁוּ`, `אֻמַּן־מַנְדָּה`, `שׁוּבַּת־אֶנְלִיל` ★, `סוּבַּרְתּוּ`,
`גּוּטִיּוּם`, `עֵילָם`, `דִּלְמוּן`, `מָגָן` ★, `מֵלוּחָה` ★; demons `שֵׁדוּ` ★, `נַמְתָּר`, `אוּטוּכּוּ`, `רוֹבֵץ`. Tool: Magan
licenses the `גן` gate.
#### 11.6.2 Part CL2 (SB 94–180), 2026-10-31
Repeats copied (108–113 = 72–77; 114 = 17 in the 1st person; 124 = 79; 156 negates 88 `לא תיסער, לא תיבוך,`). Fixed:
97 *šakin abūbu* `מבול מְחוֹלָל` (Erra's verb, as a stative participle); 102–103 *ḫalāqu* D `אִבֵּד` (`לאבד את זרע?
האנושות,`; `מָחָה` stays reserved), *šubšû* `להביא לִכְלַל הֲוָיָה`, *malāku* `נמלך`; **_qāta wabālu_ = `הֵבִיא יָד`**
(literal, keeps *wabālu* `הֵבִיא` and the play with 147; the coordinator accepts it; `שָׁלַח יָד` Gen 22:12, 37:22 in the
apparatus); the Morning Star *dilbat* `דִּלְבַּת` (Isa 14:12 [divergence]); 145 *sūtu* `סְאָה`, *šiqlu* `שֶׁקֶל` [cognates,
2 Kgs 7:1]; Ea `אֵאָה, האדון, פתח את פיו ואמר,` / `דיבר אל האלים, שותפיו:`; 104 `בהגיע ראש השנה של השנה הרביעית,`;
130 `עֲזֹב! זרע האובדים – לא תְאַבֵּד.`; *rēša našû* `נָשָׂא רֹאשׁ`; *quʾʾû* `קִוָּה`; *nakāru* `הִתְנַכֵּר`, *nakru* `אוֹיֵב`;
*ḫušaḫḫu* `כָּפָן`, *arurtu* `חֶסֶר`, *nebrītu* `רָזוֹן`; *dannūtu* `מִבְצָר`; *iššiakku* / *rubû* `מוֹשֵׁל` / `נָשִׂיא`;
*gullultu* `עֲבֵרָה` (`רָעָה` is *lemuttu*); *dumqu* `חֶסֶד` here (`טוֹב` gated), 172 `לעבירתם – גְּמֹל חסד;` (*riābu*
`גָּמַל`); 171 `"הֵן, אדוני!"`; 159 `אתה – בחיק אשתך מלאכה תעשה!`; *šullumu* `שַׁלֵּם`; *papāḫu* `פַּפָּח`; Kutha
`כּוּתָה` ★ (2 Kgs 17:24 `וּמִכּוּתָה`), Emeslam `אֵמֶסְלָם`, Nergal `נֵרְגַּל`. **Split left for the lead:** *gimillu*
`חֶמְלָה` here (the sense "mercy"; Enūma eliš and Gilgameš *gimilla turru* `הֵשִׁיב גְּמוּל`, kept so `גָּמַל` stays
*riābu*'s).
#### 11.6.3 Part CL3 (MB A, MB B), 2026-10-31
SB's Hebrew copied where the Akkadian is the same (b+13–14 = SB 99–100; b+11 `רָזוֹן`, `כָּפָן`; b+16 negates SB 102;
the MB refrain `שישה מלכים הם, שותפים, מו[פיעים], ושש מאות – חילם.` reuses SB 37). New: *ḫurru* `חוֹר`, *rittu* `כַּף`,
*gihlû* `אֵבֶל`, *šibṭu* `מַכָּה`, *maḫīru* `מְחִיר` [cognate], *šapāru* `שָׁלַח` (Qal) / *ṭarādu* `שִׁלַּח` (Piel),
*šīmta šiāmu* `גָּזַר גּוֹרָל`, *palāḫu* (of a god) `יָרֵא`, *šukênu* `הִשְׁתַּחֲוָה`, *šalālu šallata* `שָׁלַל שָׁלָל`
[cognate], *aklu* `לֶחֶם`, *bulluṭ libbi* `מְחַיֵּה לֵב`, *šīrāš* `סֹבֶא` (Ludlul), *nâlu* `שָׁכַב`, *šittu* `שֵׁנָה`, *šeʾû*
`בִּקֵּשׁ`, *kibru* `קָצֶה`, *kāru* `נָמָל`, *abullu* `שַׁעַר`, *ṣâlu* `רָב`; Akkad `אַכַּד`. Open: *zummû* `*שְׁכוֹל*`,
*šumšu lū zikir* `שמו יהי לְזֵכֶר`.

### 11.7 2026-11-02 harmonization (the Round 5 finalization)
**2026-11-02 harmonization** (the Round 5 finalization): *aggu* "furious" = `קוֹצֵף` / `קֶצֶף` (the root קצף: the
adjective of *agāgu* `קצף`, as in Gilgameš VII 149, X 307, SAA 9 1 iv 7, the Theodicy 50, the Poplar d+14), not `זעם`,
which is *ezēzu*'s (OB I c+14 `בזעם האלים` stays). Changed: SB.132 `לזעם לב אֶנְלִיל` → `לקצף לב אֶנְלִיל` (no other
version has the line).

## 12. The Uruk cycle (projects 5–7; Round 6 run 3, 2026-11-07) – fixed before the first part
Lugalbanda in the Mountain Cave (**LC**, ETCSL 1.8.2.1, 509 entries; `5-לוגלבנדה-במערת-ההר/`), Lugalbanda and the
Anzud Bird (**LZ**, 1.8.2.2, 422; `6-לוגלבנדה-וציפור-האנזוד/`), Enmerkar and En-suḫgir-ana (**ES**, 1.8.2.4, 295;
`7-אנמרכר-ואנסוחגירנה/`) – with Enmerkar and the Lord of Aratta (EA, project 1) the four poems of the cycle. Fixed by the
coordinator from a reading of the three texts (ETCSL's English and the transliterations) and the earlier corpora. **A
translator may revise a pre-set row at its first occurrence, with the reason in `project.md`; after that it binds.**
Base: the ETCSL web pages (the OTA bulk zip was unreachable: `tools/etcslhtml2md.py`); ETCSL's own lemmas per word;
ORACC Q000367 (LC) and Q000368 (LZ) lemma + morph; ES has no ORACC text (the form index gives each verb's parses
elsewhere: mark the analysis "ניתוח שלנו" after checking it).

### 12.0 What binds, in this order
1. **This file §0–§9: Enmerkar and the Lord of Aratta's Hebrew binds the cycle** – the names (§1), grammar (§2), the
   formulas (§3: the commission, "say to him!", the journey, the glad foot, "has sent me to you", "what is it to me",
   *gu₃ de₂* `פונה`), §9.1–§9.4 (EA's words: *ud-ba* `אז`, *kur* `הר` / `ארץ X`, *ḫur-saĝ* `הררים`, *erin₂* `החיל`,
   *uĝ₃* `העם`, *muš* `נחש`, *ĝiri₂* `עקרב`, *ur-bar-ra* `זאב`, *piriĝ* `לביא`, *ur-maḫ* `אריה`, *ḫu-ri₂-in* `נשר`,
   *buru₅* `דרור?`, *sa-par₄* `מכמורת`, *ĝiš-bur₂* `פח`, *a-ma-ru* `מבול`, *a nam-til₃* `מֵי החיים`, *me-lem₄* `זוהר`,
   *um-ma* `הזקנה`, *ĝiškim* `אוֹת`, *im* `טיט`, *ka-ni dugud* `פיו כבד` …). `kings_tools.py data KEY …` prints for every
   line the near-identical lines of all four poems with their Hebrew: **copy where the Sumerian is the same**.
2. **The Sumerian Bilgameš poems (`../אפוס-גילגמש/renderings.md` §23, Round 6 run 1) and GEN (`../העולם-התחתון/`
   §11)** for the Uruk names and their shared words: Lugalbanda `לוּגַלְבַּנְדָּה`, Ninsumun `נִינְסוּן`, *dab₅* `אחז`,
   *ad gi₄* `נמלך`, *ma-mu₂* `חלום`, *nu₂* `שכב`, *zi* (rise) `קם`, *nam-tar* `גורל`, *ab-ba* `זקנים` (gated),
   *ḫazin* `גרזן`, *ur-saĝ* `גיבור` (plural `לוחמים`), **GEN's prologue *an ki-ta bad* = `הפריד שמים מארץ`** (`הִבְדִּיל`
   is reserved). Search: `python3 -I ../העולם-התחתון/netherworld_tools.py grep all '<regex>'`,
   `python3 -I ../אפוס-גילגמש/bilgames_tools.py grep all '<regex>'`, and `python3 -I kings_tools.py grep all '<regex>'`.
3. The temple, lament and creation corpora and guidelines §6.7 (the cross-corpus harmonizations): *za-gin₃* `סַפִּיר`,
   *šembi* `פּוּךְ`, *šu-ur₂-men* `שׁוּרְבִּין`, *li* `בְּרוֹשׁ`, *ra-gaba* `צִיר` ★, *sizkur₂* `תְּפִלָּה`, *šudu₃* `בְּרָכָה`,
   *a-ra-zu* `תַּחֲנוּן`, *mušen* `צִפּוֹר`, *amar* (Sum.) `גוזל`, *nam-šub* / *tu₆* `קֶסֶם`, *mu₇* `לַחַשׁ`, *barag* `דוכן`,
   *aga* / *men* `כתר`, *ki-sig₁₀* `סְעוּדַת הַמֵּתִים`, *nam-tag* `עָוֹן`, *taraḫ* `יָעֵל`, *šeg₉* `אַיִל־בָּר`,
   *udug sag₉* `רוּחַ־הַמָּגֵן הַנָּאָה`, *lamma* `אֵלַת־הַמָּגֵן`, *diĝir-ĝu₁₀* `אֵלִי` ★, *saĝ gig₂* `שחורי הראש`.
4. **A Sumerian word takes the Hebrew of its Akkadian equivalent** (§0.3): *maš-maš* (= *mašmaššu*) `מְלַחֵשׁ` (wisdom,
   Maqlû); *alan* `פֶּסֶל` (**revised 2026-11-07, §12.6.3**: the Sumerian precedent – EA 318, Gudea, the laments – wins over the Akkadian-equivalent rule; *ṣalmu* ~ `צֶלֶם` and Gen 1:26 stay in the apparatus); *nam-tar* (=
   *šīmtu*) `גורל`; *um-ma* `הזקנה`.

### 12.1 Names (★ = vocalized at every occurrence; `verify` checks the traps it knows)
| Source | Hebrew | Notes |
|---|---|---|
| Lugalbanda (*{d}lugal-ban₃-da*) | לוּגַלְבַּנְדָּה (plain `לוגלבנדה`) | Run 1. "The junior king"? (note). Father of Bilgameš (run 1's poems). |
| Enmerkar; En-suḫgir-ana (*en-suḫ-gir₁₁-an-na*) | אֶנְמֶרְכַּר; אֶנְסוּחְגִּירְאַנָּה | Older reading Ensuḫkešdana (note at the first occurrence). |
| Ansiga-ria; Namena-tuma | אַנְסִיגַּרִיָּה; נַמְאֶנַּתוּמָה | The two viziers (*sukkal* `וְזִיר`). |
| Ur-ĝirinuna; Ḫamazu (*ḫa-ma-zu*); Saĝburu (*{d}saĝ-bur-ru*); Ereš (*ereš₂{ki}*); Maš-gula; Ur-edina | אוּר־גִּירִינוּנָּה; חַמָזוּ; סַגְבּוּרוּ; ★ אֵרֵשׁ; מַשׁ־גּוּלָּה; אוּר־אֶדִינָּה | Ḫamazu = EA's Ḫamazi `חַמָזִי` (the same city; ES spells -zu: keep the spelling, a note). `ארש` unvocalized reads "betroth". |
| Uruk; Kulaba; Aratta; E-ana; *ĝipar*; E-zagin; Eridu; Abzu | אוּרוּךְ; כּוּלַבָּה (plain `כולבה`; one vocalization in every corpus since the harmonization of 2026-11-09, which moved the netherworld corpus and the Bilgameš poems from `כֻּלַּבָּה`); אָרַטָּה; אֵאַנָּה; גִּיפָּר; אֵזַגִּין; אֶרִידוּ; הָאַפְּסוּ | §1. *unug kul-aba₄* `אוּרוּךְ־כּוּלַבָּה`; *šeg₁₂ kul-aba₄* `לְבֵנַת כּוּלַבָּה` (§3). |
| Utu ★; Inana ★; An ★; Enlil; Enki; Ninḫursaĝa; Nanna; Suen ★; Ningal; Ninlil; Iškur; Nintur; the Anuna | ★ אוּתוּ; ★ אִינַנָּה; ★ אַן; אֶנְלִיל; אֶנְקִי; נִין־חוּרְסַגָּה; נַנָּה; ★ סוּאֵן; נִינְגַּל; נִינְלִיל; אִישְׁכּוּר; נִינְתּוּר; הָאֲנוּנָּה | Creation and temple corpora. `סואן` unvocalized reads "noisy". |
| Šara ★; Uraš; Zangara; Ninkasi; Ninguena; Ninurta; Niraḫ; Laḫama; Nisaba; Aruru ★; Šakkan ★; Dumuzid; Ama-ušumgal-ana | ★ שַׁרָא; אוּרַשׁ; זַנְגָּרָה; נִינְכַּסִי; נִינְגּוּאֵנָה; נִינוּרְתָּה; נִירָח; לַחָמָה; נִיסַבָּה; ★ אֲרוּרוּ; ★ שַׁכַּן; דּוּמוּזִי; אַמָא־אוּשׁוּמְגַּל־אַנָּה | Šara as the laments (`שרה` = Sarah!). Niraḫ the snake god, vocalized. *laḫama* (plural, the Abzu's creatures) `יצורי הלחמה`? – the translator. |
| Anzud (*{d}anzud₂{mušen}*) | אַנְזוּד (Akk. Anzû `אַנְזוּ`) | The lion-headed eagle. *amar anzud₂* `גוזל האנזוד`; *anzud₂ dam-a-ni* `האנזוד – אשתו`. |
| Sumer ★; Akkad (*ki-uri*); Martu; Anšan ★; Zabu ★ (*za-bu*); Lulubi; Zubi ★; the Euphrates (*buranun*) | ★ שׁוּמֶר; אֶרֶץ אַכַּד; מַרְטוּ; ★ אַנְשָׁן; ★ זַבּוּ; לוּלוּבִּי; ★ זוּבִּי; פְּרָת | `זבו` reads "(they) flowed". |

### 12.2 Grammar
§2 binds (narrative marû = participle; ḫamṭu = past; *ḫe₂-* + ḫamṭu in report = `אָכֵן`; *ga-* = cohortative; *u₃-* =
`כְּשֶׁ־`; *na-* = `אַל` / "lest"; *nu-* = `לֹא`). LZ narrates long stretches in the marû ("Lugalbanda lies idle …"):
keep the participle. Prayers and wishes (*ḫe₂-* + marû) are jussive; the refrains of LC's prayers decide their form
at the first copy.

### 12.3 Formulas and repeated passages (the first copy fixes the Hebrew; later copies follow it; FORMULAS_CY in the tool after the merge)
| Where | What | Rule |
|---|---|---|
| EA ↔ LZ 343–345 | *ḫur-saĝ 5 ḫur-saĝ 6 ḫur-saĝ 7 …*; *šeg₁₂ kul-aba₄ … ĝiri₃ ḫul₂(-la) … gub* | **EA's Hebrew** (§3): `הררים חמישה, הררים שישה, הררים שבעה – חצה.`; `בלבנת כולבה – רגל שמחה הציב.` (vary only the person). |
| EA ↔ ES 52–58 | *lugal-ĝu₁₀ … mu-e-ši-in-gi₄*; *lugal-za a-na bi₂-in-dug₄ …*; *lugal-ĝu₁₀ a-na bi₂-in-dug₄ …* | EA's Hebrew (§3). |
| LC 148–150 ↔ 180–182 ↔ 211–214 ↔ 237–239 | the prayer: eyes lifted to the god, "wept as to his own father", "raised his fair hands in the mountain cave" | LC1 fixes at 148–150; copies identical except the god's name. |
| LC 171 ↔ 197 ↔ 226 | "X accepted his tears" (*er₂-ra-ni šu ba-an-ši-in-ti*) | LC1 fixes. |
| LC 151–170 | "let me be ill no longer" refrain | LC1 fixes once. |
| LC 87–122 ↔ 279–282; 107 ↔ 376 | the provisions; the drinks list | LC1 fixes; LC2 copies. |
| LC 300–313 ↔ 314–325 | the wild bull and the goats grazing (*šim-gig … še-gin₇ …*) | LC2 fixes 300–313, copies in 314–325. |
| LC 351–360 ↔ 361–370 | the dream's command and its execution | LC2: command and execution in the same words (guidelines §5.2: word order too). |
| LC 270–275 ↔ ES 44–48 | the running animals (Šakkan's wild ass, the large donkey, the slim donkey) | LC2 fixes; ES copies. |
| LZ 141 ↔ 148 ↔ 154 ↔ 158 | "Lugalbanda, who loves the seed, will not accept it" | LZ1 fixes. |
| LZ 167–183 ↔ 184–202 | the request and the grant | LZ1: the grant = the request in the second person. |
| LZ 203 ↔ 341; 230 ↔ 338 | provisions and weapons; "where no one goes alone, whence no one returns" | LZ1 fixes; LZ2 copies. |
| LZ 272–283 | "no one said to him: I will go to the city / to Kulaba" | LZ2 fixes. |
| LZ 291–321 ↔ 357–387 | Enmerkar's message and its delivery | LZ2: the delivery copies the message exactly. |
| ES 25–39 ↔ 56–69 ↔ 77–113 | En-suḫgir-ana's message; its delivery; Enmerkar's answer (the same images reversed) | ES fixes 25–39; 56–69 copies; 77–113 echoes. |
| ES 138–150 ↔ 151–162; 170–184 ↔ 185–197; 198 ↔ 206; 228–248 | the sorcerer's speech; the cow and the goat; "house of silence"; the five contests | ES fixes the first copy of each. |

### 12.4 Echo control (look for – never "translate as"); reserved and gated (RESERVED_CY, checked by `verify`)
- **Never in a `>` line** (the apparatus only): `מִזְבֵּחַ`, `נִיחוֹחַ` (Gen 8:20–21: the gods smelling the offering,
  LC 360, 369, 380); `חַרְטֻמִּים`, `לְהָטִים` (Exod 7:11, 22: the contest of the sorcerer and the wise woman, ES
  228–248); `כשף` and its family (Akk. *kašāpu* only); `סֻלָּם`; `הִבְדִּיל` / `בדל` verbs (Gen 1:4–7; *an ki-ta bad*
  = `הפריד שמים מארץ`, GEN; tin *nagga* is `בְּדִיל` and allowed); and RESERVED_COMMON (§5: the Babel and Exod 2 words,
  `עולם`, `טרם`, `בָּרָא`, `קדש`, `מלאך` …).
- **Gated (only with the source word):** `נֶשֶׁר` (*ḫu-ri₂-in*); `מְלַחֵשׁ` (*maš-maš*); `זָקֵן` / `זְקֵנִים` / `הזקנה`
  (*ab-ba*, *šu-gi*, *um-ma*, *bur-šu-um*); `גּוֹרָל` (*nam-tar*); `רֵיחַ` (*ir*); with §5's `טוֹב` (*dug₃*), `ברך`
  (*šud₃*), `שׁוּב` (*gi₄*, *gur*), `עָף` (*dal*), `עבד` (*kiĝ₂*, *arad₂*), `מִקְדָּשׁ` (*eš₃*), `הֵיכָל` (*e₂-gal*),
  `אָרַר` (*nam … kud*), `נָכְרִי` (*kur₂*), `הִשְׁלִיךְ` (*šub*, *ri*), `נָהָר` (*id₂*), `קָרָא` (naming: *sa₄*), `כָּבֵד`
  (*dugud*), `לְבֵנָה` (*šeg₁₂*), `טִיט` (*im*).
- **Look for:** the abandoned sick hero in a cave and the god's help (1 Kgs 19:4–9: Elijah, the cave, the cake baked on
  coals `עֻגַת רְצָפִים`, the strength to go on); "he awoke – it was a dream" (Gen 41:7 `וַיִּיקַץ … וְהִנֵּה חֲלוֹם`; Gen
  28:16) – only as far as the Sumerian has it; the dream that commands a sacrifice; the blood poured into a pit (Lev
  17:13; 1 Sam 14:32–34); the gods consuming the best of the offering (Gen 8:21; Lev 3:16); the eagle and its nest
  (Deut 32:11; Exod 19:4); the blessing / fate the eagle decrees and its refusals (Gen 27; Gen 49); swiftness (2 Sam
  2:18; 1 Kgs 18:46); the oath by heaven and earth (Deut 4:26); *alan* `צֶלֶם` (Gen 1:26) and "your name will be
  famous" (Gen 12:2); Enmerkar's taunt to the goddess, the city that hates and loves; the sorcerers' contest at the
  river (Exod 7–8), the wise woman (2 Sam 14, 20), the sin that "cannot be forgiven" (*nam-tag*); the older brother
  (Gen 25:23, 27:29). Tag each [cognate] / [equivalent] / [divergence] / [absent]; most are shared motifs, say so.
- **ETCSL's English manufactures echoes:** "holy" (*kug* `טָהוֹר` / `זך`), "righteous" (*zid* `נאמן` / `אמת`),
  "temple" (*e₂* `בית`), "altar", "sacrifice", "sin", "blessed", "created", "the heavens were separated", "made
  famous", "statues"; check each word against the Sumerian (§4 of this file).

### 12.5 The plan of the parts (one translator per text, resumed part by part; the coordinator merges proposals here in §12.6 after each part)
| Part | Lines | File | Translator |
|---|---|---|---|
| LC1 | LC 1–263 | `5-…/annotated-1.rtl.md` | T-LC |
| LC2 | LC 264–499, B1–B7 | `5-…/annotated-2.rtl.md` | T-LC (resumed) |
| LZ1 | LZ 1–202 | `6-…/annotated-1.rtl.md` | T-LZ |
| LZ2 | LZ 203–417, A–F | `6-…/annotated-2.rtl.md` | T-LZ (resumed) |
| ES | ES 1–283, 52A–54D, B1–B7 | `7-…/annotated.rtl.md` | T-ES |

### 12.6 Merged from the parts
#### 12.6.1 Part LC1 (LC 1–263), 2026-11-07
Full list: `5-לוגלבנדה-במערת-ההר/project.md` ("Part LC1", "Proposals"). Binding for LC2, LZ, ES (copy the strings):
- **The prayer** (148–150 = 180–182 = 212–214 = 237–239; only the god changes): `כאשר אל X – השמימה – עיניים אכן נשא,` / `כמו אל אביו מולידו – דמעות אליו מצא;` / `את ידיו הנאות – במערת ההר – אליו מרים:` (`אביו`, `אליו` kept for Inana too: the formula). **The tears:** *er₂ šu ti* `X – את דמעותיו לקח;` (= HA 34, run 1; a recorded split from EA's *šu ti* `קיבל`, which stays for other objects). **The refrain** *nam-ba-tur₅-tur₅-de₃(-en)* `– אַל אחלה!`; the greeting *silim … dug₄* `שלום אוֹמְרָה לך`; `גיבור, בן נִינְגַּל`.
- **The provisions** (98–100 → 279–281): `בדליי־העור – (הכול) במישרים,` / `בשקי־העור – *(כל) דבר כמידתו* –` / `אחיו, רעיו –`. **The drinks** (104–105 → 377–378): `שֵׁכָר שחור, סובא מובחר, (שֵׁכָר) כוסמת לבן,` / `יין לשתייה, *גּוּמֶזֶה* – טוב הוא –`. **The weapons** (110–113 → 353–354, 363–364): `גרזנו – מתכתו בדיל –` / `מהַרְרֵי זוּבִּי – לידיים נמסר –` / `פגיון־חיקו – ברזל־*סוּג* הוא –`; *dur₁₀-gag* `כַּשִּׁיל`.
- **Repeated lines:** 126 = 227 `לרגלו – רגל הדובקת בארץ – הוסיף.`; 124 ≈ 236 `האל אשר מחצו – הצידה עמד`; 179 / 211 / 232B `… – במערת ההר – אור לו שָׂם.`; `במערת ההר`, `לוגלבנדה הטהור`, `ליד ראשו`; the levy 24–29 = DB MT.H10–H15 (`קימת אוּרוּךְ – מבול היא;`).
- **Words:** *ḫur-ru-um* `מערה`; *niĝ₂-si-sa₂* `מישרים` (= *mīšaru*), *niĝ₂-erim₂* `עוולה`; *us₂* `דבק`; *la₂* `תלה`; *šurum* `פֶּרֶשׁ`; *an-bar* `ברזל` [cognate through *parzillu*]; *nagga* `בדיל`; *ki kug ki kal-kal* `המקום הטהור, המקום היקר`; *nam-sumun* `שֵׂיבָה` ★; *i-lu* `שיר־האִילוּ` (transliterated here); *ḫal* (oil) `נמרח` (not `נמשח`); *gig* / *tur₅* `חלה`; names Uraš `אוּרַשׁ`, Ningal `נִינְגַּל`, the Gig mountains `הררי גִּיג`.
- **Rulings (the coordinator):** (1) *na-* in narrative = affirmative (ETCSL "na-ĝa₂-ĝa₂", "na-an-ĝen"): a plain verb, no `אל` – a rule for the cycle (§12.2); (2) plural *ur-saĝ* = `לוחמים` (run 1's rule: `גיבורים … הם` would make Gen 6:4) – LC 62 changed by the translator in part 2's resume; (3) *er₂ šu ti* `לקח` kept (the formula as in HA); (4) *amar* `עגל` (a calf) / `גוזל` (a bird) – a split by animal, recorded; (5)–(8) as drafted (*ed₃* by direction; *muš₃ tum₂* `כלה` with `*…*`; *i-lu* transliterated; 98 `במישרים`).
- **Tool:** FORMULAS_CY (the prayer, the tears, the refrain, the provisions). The translator's finding about `check_bible_quotes.py` (only the backtick group just before a reference is checked: write one group per quotation) goes into the report.

#### 12.6.2 Part LC2 (LC 264–499, B1–B7), 2026-11-07
Full list: `5-לוגלבנדה-במערת-ההר/project.md` ("Part LC2", "Proposals"); LC complete (509 entries, `verify LC --strict` OK, `translation.rtl.md` built). Binding for LZ and ES:
- **The running animals** (273–275 → ES 45–47): `עַיִר הולך־לבדו של שַׁכַּן – את ההררים *מפלח*;` / `עַיִר נישא, כגדול – *דוהר*;` / `עַיִר דק, המבקש לרוץ הוא – ריצה בוקע.` (*dur₃* `עַיִר` vocalized; FORMULAS_CY). The bread, the hunt, the dream's command and execution, the banquet, the night beings' refrain: the strings in project.md.
- **Words:** *barag* (ETCSL "altar") `דוכן`; *ka-inim-ma* `דבר־הפה` (not `לחש` / `כשף`); *ensi* `שואל` (temple corpus `שואלת`); *zig₃* (361, "rose", not "awoke") `קם`; *ur₅* "liver" `כָּבֵד` and *sun₄* "beard" `זָקָן` (homograph licences added); by context: *du₈* `אפה` (bread) / `פרש`, *ra* `הקיש` (flints) / `מחץ`, *la₂* `כפת` (binding) / `תלה`; *galam* `נישא` here (EA `בתחכום`: a recorded split by sense – "lofty", of an animal), *uru₁₆* also `נישא` (two words, one Hebrew: recorded).
- **Rulings:** 353 kept `לקח` as 363 (the same form; ETCSL's future is an interpretation); the rest as drafted.

#### 12.6.3 Part LZ1 (LZ 1–202), 2026-11-07
Full list: `6-לוגלבנדה-וציפור-האנזוד/project.md` ("Part LZ1", "Proposals"). Binding for LZ2 and ES:
- **Fixed:** the speech opener `אנזוד – אל לוגלבנדה הטהור – פונה:` (134 = 161 = 184); `"לכה נא, לוגלבנדה שלי!` (135 = 162); the call to the nest (70–77) `כשהציפור – אל קנו – שאגה השיב,` / `גוזלו – מקנו – דבר לא השיב.` (75 `דבר היה משיב;`); the nest decorated 58–60 = 94–96; the refrain (141 = 148 = 154 = 158) `לוגלבנדה – איש אוהב הזרע הוא – יד אינו פושט.` (*šu gid₂* `יד פשט`, Gudea); the request 168–183 ↔ the grant 185–200, line for line, varying only person and mood.
- **Words:** *nam tar* `גזר גורל` (LZ2 213 `הגורל אשר גזרתי לך`); *šu bal* `הפך`; *ki-gub ak* `מקום עמידה עשה`; *mi₂ dug₄* `חיבה אמר`; *zag-še* `כתף`; *tab* `הידק`; *gu₂ gur* `אוגר` (Gudea); *aš₂ dug₄* `קללה אמר` (Šuruppag); *gur* (measure) `כֹּר` [cognate, *kurru*]; *a-ru* (31) `אָרוּ` transliterated; *šag₄-ge guru₇* `כמלוא כרי לבך` (proverbs). Names: Anzud `אַנְזוּד` **without the article** (as Gudea; §12.1's `גוזל האנזוד` → `גוזל אנזוד`), Ninguena `נִינְגּוּאֵנָה`, Ninkasi `נִינְכַּסִי`, Lulubi `לוּלוּבִּי`, Niraḫ `נִירָח`, Ninurta `נִינוּרְתָּה`.
- **Rulings:** (1) *na-* in speech read as affirmative where the context requires it (107, 128, 177, 194); the prohibitive stays `אַל`; (2) 8–10 first-person inner speech: kept; (3) **Sum. *alan* = `פֶּסֶל`, not `צֶלֶם`** (the coordinator's pre-set reversed: five Sumerian precedents, EA 318 among them; the cognate *ṣalmu* / `צֶלֶם` and Gen 1:26 stay in the הקבלה) – LZ 181, 198 changed by the translator at LZ2's start; the `צלם` gate no longer licensed by *alan*; (4)–(8) as drafted (Anzud without the article; *zag-še* `כתף` with ORACC; *a-ru* transliterated; the italicized uncertain words; 62 narrative).
- **Tool:** FORMULAS_CY + the refrain and the unanswered call.

#### 12.6.4 Part LZ2 (LZ 203–417, A–F), 2026-11-07
Full list: `6-לוגלבנדה-וציפור-האנזוד/project.md` ("Part LZ2"); LZ complete (422 entries, `verify LZ --strict` OK, `translation.rtl.md` built). Binding for ES:
- **EA's formulas held:** 211–212 = EA 69–70; 344 the journey; 346 the glad foot; 358 `"אחיך – מה אמר, מה הוסיף –`; 417 `לוגלבנדה הטהור – תהילה!`. The delivery 360–387 = the message 294–321 (only the quotation level changes). GEN's `בשאלה ושאלה יגעו:` (226, 234).
- **Fixed:** provisions 203 = 340 `את לחם הדרך שלו – אשר לא אכל –`, weapons 341 `את כלי נשקו – אחד אחד – ביד לקח.`; the land of no return 231 = 335 `ההררים הגדולים, אשר איש לבדו אינו הולך בם,` / 232 = 336 `אשר איש מהם אל האנשים אינו שב – …`; the refrain 272–283 `איש – "אני אל העיר אלכה!" – אינו אומר לו;`; 286 = 328 `אל כולבה – לבדי – אלכה; איש עמי אַל ילך!`.
- **Words:** *nu-gig* `הנּוּגִיג` transliterated (the law corpora's `קְדֵשָׁה` is blocked by the `קדש` reservation: a split for the lead); *eme sig gu₇* `לשון שפלה אכל` (Šuruppag); *zi … pad₃* `בחֵי … נשבע` (the Bilgameš poems); *gi₄* `שלח` (send) / `שב` (return); *dim-dim* `עמודים` (not `מגדל`); *banšur* `שולחן`; Martu `מַרְטוּ` [cognate `הָאֱמֹרִי`].
- **Rulings:** all seven open decisions kept as drafted. **Tool:** `data` / `skel` take the base order (A–F follow 353): call `203 F`, then `354 417`.

#### 12.6.5 Part ES (ES 1–283, 52A, 54A–D, B1–B7), 2026-11-07
Full list: `7-אנמרכר-ואנסוחגירנה/project.md` ("Part ES"); ES complete (295 entries, `verify ES --strict` OK, `translation.rtl.md` built); the cycle complete.
- **EA's messenger formulas held** (53–55, 54A–D = EA 178–179, 186); the running messenger 45–47 = LC 273–275 (varying with the Sumerian). Fixed in ES: the message 25–38 → 56–69 → reversed in 78–113; the sorcerer 140–149 → 153–162; cow 172–184 → goat 185–197; one frame for the five river contests; the herdsmen's complaint 220 → Saĝburu's sentence 265.
- **Words:** *nam-maš-maš* `מְלַחֲשׁוּת` (coined; `מלאכת` reserved); *kur-gi₄* "goose" `אווז` (EA 436 and LZ 220 had `אווז(?)` for the uncertain *u₅*; harmonization 2026-11-09: *u₅{mušen}* = `שקנאי?` in every corpus, as Enki and the World Order 297, 418); *suḫ₁₀* `נזר` (harmonization 2026-11-09; was `עטרה`; EA 274 *saĝ muš₃* `עטרת ארטה`, its overlap with Etana's Akk. *meānu* cross-language, no reservation); *i₃* (dairy) `שמן` (LC; note "clarified butter"); *dim₂-ma* `תבונה` (Ur lament); *ma-na* `מָנֶה` [cognate]; *zi nam-til₃* `נשימת החיים` (not Gen 2:7's `נשמה`); by sense: *dag* `שוטט`, *la₂* `הושיט` / `המעיט` / `תלה`, *ĝiri₃* "path" `משעול`, *kud* `קטע`, *amar* `עגל` / `גוזל` / `עֹפֶר`; *ur* (126–127) `כלב` (EA's dog contest).
- **Rulings:** the 13 open decisions kept as drafted (80 without a subject: both readings open). **Tool:** licences for Aruru (the `ארור` gate) and *šudu₃* (the `ברך` gate).

## 13. Anzû, the Akkade legends, the OB royal epics, Idrimi (projects 8–11; Round 8 run 4, 2026-11-14) – fixed before the first part
Fixed by the coordinator from the bases (eBL L/1/10; SEAL nodes 1548, 1547, 7525, 1540, 1542, 7255, 1539, 1552, 1551,
1597; CDLI P270858 = EA 359, P500443 = Idrimi) and the earlier corpora. **§0.2, §10.2–§10.4 and §11 bind** (the eBL
machinery, the Akkadian grammar, the gated words, the Cuthaean Legend's Akkade vocabulary). The rows are drafts for
"look for", never "translate as" (guidelines §5.2 ★): the translator reads the transliteration first, may revise a row
at its first occurrence with the reason in `project--<part>.md`; after the merge the row binds.

**Why Anzû is in this corpus** (the coordinator's decision, the plan left it open): its bird is the Anzud of project 6
(Lugalbanda) and the eagle-world of Etana, its versions are an eBL multi-version text like Etana and the Cuthaean Legend
(the same `kings_tools.py` machinery, key AN), and its theme – who holds the Tablet of Destinies, who is king among the
gods – is the theme of this corpus's kings. Its tie to Enūma eliš (`../סיפורי-הבריאה-המסופוטמיים/1-אנומה-אליש/`) is
kept by the shared Hebrew (*ṭuppi šīmāti* `לוח הגורלות`) and recorded in the apparatus.

### 13.1 Names (★ = vocalized at every occurrence; checked by TRAPS)
| Source | Hebrew | Notes |
|---|---|---|
| Anzû (IM.DUGUD{mušen}) | אַנְזוּ | The lion-headed eagle; = Sumerian Anzud `אַנְזוּד` (project 6, Gudea): note at the first occurrence. |
| Ninurta; Ningirsu; Ninšiku (= Ea); Mami ★; Bēlet-ilī ★ | נִינוּרְתָּה; נִינְגִּירְסוּ; נִנְשִׁיכּוּ; מָמִי; בֵּלֶת־אִילִי | earlier corpora; Mami: unvocalized `ממי` = "from me" |
| Enlil (eBL *ellil*); Anu ★; Ea; Adad; Šara ★; Girra ★; Nusku; Dagan ★ | אֶנְלִיל; אָנוּ; אֵאָה; אֲדַד; שַׁרָא; גִּירָּה; נוּסְכּוּ; דָּגָן | Dagan the god: grep the corpora for the precedent before the first line (Ugarit `דָּגָן`; one law row `דָּגַן`): the first translator decides, with the reason |
| Šarur (Ninurta's weapon) | שָׁרוּר ★ | |
| Ekur; Duranki; Igigū; Anunnakkū; *ellilūtu* | אֵכּוּר; דּוּרַנְקִי; הָאִיגִיגִי; הָאֲנוּנָּכִּי; אֶנְלִילוּת | earlier corpora |
| Sargon (*šarru-kīn*); Narām-Sîn ★; Akkade; Kiš; Uruk; Ištar ★; Ilaba; Annunītu; Šamaš ★; Erra; Enki; Šakkan ★; Subartu; Meslam | סַרְגּוֹן; נָרָם־סִין; אַכַּד; כִּישׁ; אוּרוּךְ; אִשְׁתַּר; אִילַבָּה; אֲנוּנִיתוּ; שַׁמַשׁ; אֶרָּה; אֶנְקִי; שַׁכַּן; סוּבַּרְתּוּ; מֶסְלָם | projects 2, 4 (§11) |
| Zimrī-Lîm; Yaḫdun-Lîm; Mari ★; Ḫana ★; Terqa; Ḫabur | זִמְרִי־לִים; יַחְדּוּן־לִים; מָארִי; חָנָה; תֶּרְקָה; חָבוֹר | `זִמְרִי` is a biblical name (Num 25:14; 1 Kgs 16:9) and Ḫabur the Bible's `חָבוֹר` (2 Kgs 17:6): [cognate] notes; unvocalized `מרי` = "rebellion", `חנה` = "Hannah / camped" |
| Idrimi; Ilim-ilimma; Ḫalab (Aleppo); Emar ★; Canaan; Ammiya; Mukiš; Niḫi ★; Amae; Alalaḫ; Barattarna; Pilliya; Kizzuwatna; Ḫatti; Šarruwa | אִדְרִימִי; אִלִּים־אִלִּימָּה; חַלַבּ; אֵמַר; כְּנַעַן; אַמִּיָּה; מוּקִישׁ; נִיחִי; אַמָאֶה; אֲלָלַח; בָּרַטַּרְנָה; פִּלִּיָּה; כִּזּוּוַתְנָה; חַתִּי; שַׁרּוּוָה | Canaan: the biblical form (guidelines §6.4 rule 6), [cognate]; Ḫatti ↔ `חֵת` [cognate] in a note; `אמר` unvocalized = "said" |
| *ḫapiru* (SA.GAZ) | חַבִּירוּ ★ | **never** `עברים` in a line (gated): the Ḫapiru–`עִבְרִי` question is the apparatus's |
| {d}IŠKUR / {d}IM (Idrimi; Alalaḫ's storm-god) | אֲדַד | the logogram's Akkadian reading (guidelines §6.3); the note says that at Alalaḫ he is the Hurrian Teššub |
| Ḫebat; Ištar ({d}IŠ8.TAR2; Šauška) | חֶבַּת; אִשְׁתַּר | |
The rest: transcribed from the base and recorded in the part's proposals.

### 13.2 Grammar
As §10.2 (Akkadian). The SEAL texts have no normalization: the translator reads the transliteration, SEAL's lemmas
are a draft (check every form). The OB epics are poetry with archaic forms (the "hymno-epic" dialect: locative *-um*,
terminative *-iš*, apocopated suffixes): render the form's sense, note the dialect where it carries a nuance.
Idrimi's Akkadian is peripheral (Alalaḫ, 15th century), with Hurrian and West Semitic features (*akkana* "thus",
*urtabbi* …): note each peculiar form; the Idrimi inscription is first-person narrative + curse (the curse formulas:
precative `יְ…` / `לְמַעַן` never; `יכרית`, `ישמיד` by the verb).

### 13.3 Formulas (the first copy fixes them; checked by FORMULAS after the merge)
| Source | Hebrew (draft) | Where |
|---|---|---|
| *pâšu īpuš-ma iqabbi / izakkar(a) ana* … | `פתח את פיו ואמר, / אל … דיבר:` (guidelines §6.2; grep the eBL corpora for the exact precedent) | Anzû passim; the Sargon speeches |
| the gods' council: *ilū … ummānu … mannu* … (who will go?) | the translator fixes the first copy (SB I) and copies it to each refusal; `מי ילך` / `את מי אשלח` are gated (Isa 6:8 in the apparatus) | SB I, OB II (Adad, Girra, Šara in turn) |
| each god's refusal (*ana šadî lā alakki* …) | the first copy fixes it, the later ones copy it | SB I ≈ b+80–b+160 (Adad, Girra, Šara) |
| Ea's / Mami's battle orders to Ninurta, and the messenger's repetitions (SB II) | command ↔ delivery ↔ execution in the same words and order (§5.2) | SB II, III |
| *ṭuppi šīmāti* | `לוח הגורלות` (Enūma eliš; the creation corpus) | passim |
| the Akkade speeches: *qurādu*, *ummānu*, *šarru* | `גִּבּוֹר` (gated, §11.4), `חַיִל` (CL1), `מֶלֶךְ` | AK |

### 13.4 Reserved and gated (RESERVED_R8 in `kings_tools.py`; licensed by the eBL lemma, SEAL's lemmas, or the folded ATF)
- **Inherited:** §11.4 (the Cuthaean gates, among them `מבול` *abūbu*, `גבור` *qurādu*/*qarrādu*/*eṭlu*, `צלם`
  *ṣalmu*, `שבועה` *māmītu*, `נשבע` *tamû*, `מצבה` *narû*, `מלאכה` *šipru*, `שוב` *târu*, `קרא` *nabû*/*šasû*/*zakāru*).
- **New gates:** `לוח` only *ṭuppu* / *ṭupšīmātu*; `גורל` only *šīmtu* / *šīmātu*; `כנען` only *Kinaḫ(ḫ)i*; `ברית` only
  *riksu* / *rikiltu*; `משח` / `משיח` only *pašāšu*.
- **Never** (apparatus only): `חושן`, `אורים`, `תומים` (Exod 28:15–30: the tablet on the breast); `כרוב`, `שרף` (Ezek
  28:14–16; Isa 6:2); `מי ילך`, `את מי אשלח`, `ילך לנו` (Isa 6:8); `עליון`, `הילל`, `כוכבי אל` (Isa 14:12–14);
  `לויתן`, `רהב`, `תנין` (Isa 27:1; 51:9; Ps 74:13–14); `רך הלבב`, `ירך לבבכם` (Deut 20:3, 8); `עברי` / `עברים`.

### 13.5 What to look for ("look for", never "translate as")
- **Anzû:** the theft of the Tablet of Destinies and of *ellilūtu* (Isa 14:12–15; Ezek 28:12–17); the council in which
  god after god refuses (Isa 6:8; 1 Kgs 22:19–22; Job 1–2); the mother goddess sending her son (Mami, Ninurta); the
  warrior god with storm and flood weapons, the seven winds (Ps 18:8–16; 29; Hab 3; Nah 1:3); the arrow that turns
  back (2 Kgs 13:15–19?); the bird's wings cut, the wind carrying its feathers as a sign (Ezek 17); the victor's names
  (Isa 9:5); Enūma eliš's debt to Anzû (the tablet on the breast; the champion);
  Exod 28:30 (Urim and Thummim on the breast) [divergence].
- **The Akkade legends:** the king's speech before battle and the warriors' answer (Deut 20:1–9; Josh 1:10–18;
  2 Sam 10:12); the dark forest, the march beyond the known world (Gen 14 for the four kings' march; Isa 10:13–14 and
  37:24–25 for a king's boasts); the merchants' plea (EA 359); the revolt of all the lands (Ps 2:1–3; Josh 10–11; Gen
  14); Narām-Sîn's fall and Erra (the Curse of Agade, `../קינות-על-ערים/2-קללת-אכד/`).
- **The royal epics:** the king's war in the language of the gods' war; Zimrī-Lîm's praise (Ps 18; 2 Sam 22); Bazi
  and the water of the mountain; Gulkišar's war against Babylon.
- **Idrimi:** the exiled younger son, the years among the Ḫapiru (Judg 11:3; 1 Sam 22:2), the omens by birds and
  lambs, the return by sea, the treaty, the building of the palace, the curse on whoever removes the statue (Deut
  27–28), the scribe's own blessing; the "seven years" (Gen 29:18–20; 41).

### 13.6 The plan of the parts (one agent at a time; the coordinator merges proposals into §13.7 after each part)
| Part | Lines | Translator |
|---|---|---|
| AN1 | Anzû SB I (201) | translator A |
| AN2 | Anzû SB II–III (309) | A, resumed |
| AN3 | Anzû OB II, OB III, NA (184), copying the SB Hebrew | A, resumed |
| AK1 | CH, FL, LI, ST (310) | translator B |
| AK2 | RA, RB, AP, EN (222) | B, resumed |
| RE1 | ZL, BZ, GU (321) | translator C |
| ID1 | Idrimi (104) | C, resumed |
Then independent fidelity reviewers (Anzû; the rest), and the coordinator's consistency pass.

### 13.7 Merged from the parts
(The coordinator adds one record per part.)
#### 13.7.1 Part AN1 (SB I), 2026-11-14
The proposals of `8-אפוס-אנזו/project--AN1.md` ("Proposals for the corpus renderings") are **accepted as written and
bind**: the speech formulas (`X פתח את פיו ואמר,` / `דיבר אל Y:`; `אל X דבר דיבר:`), the council (`"איזה אל – את אנזו
יקטול,` / `ובכלל היישובים יגדיל את שמו?"`), the summons (`את X הצעיקו, בן אָנוּ;` / `שָׂם טַעַם, ואליו דיבר:`), Anu's
eight-line speech, the answer (`X ענה לָאִמְרָה,` / `אל אָנוּ, אביו, דבר דיבר:`), the nine-line refusal, and the terms
table (*gašru* `כַּבִּיר`, *ṭēmu* `טַעַם`, *ṣīt pî* `מוֹצָא פִי`, *kamû* `אָסַר`, *nêru* `קָטַל`, *parṣu* `פּוּלְחָן`, *māhāzu*
`מָחוֹז` …). Decisions on its open items: *kiṣṣu* `מָעוֹן` (the root קדש stays reserved); *nagāšu* `נָדַד`; *šahāhu*
`נִרְפָּה`; Dagan `דָּגָן` ★ (Ugarit and the school canon; Lipit-Ištar's `דָּגַן` is the outlier – left for the lead).
**Split left for the lead:** *bukru* `צֶאֱצָא` (Enūma eliš's precedent) against the Cuthaean Legend's *perʾu* `צֶאֱצָא`.
Tool: the `טוב` gate anchored at word ends (it read `טובל`); `ארר` licensed by *arāru* (RESERVED_R8).
#### 13.7.2 Part AN2 (SB II–III), 2026-11-14
`8-אפוס-אנזו/project--AN2.md`'s proposals accepted as written: Anu's promise copied to Ninurta (II 24–27, 122–125,
144–147); the battle chains (Mami's orders II.17–27 = Ea's counsel 115–125 = Šarur's delivery 137–147; the failed shot
59–69 = 75–85 = 92–102; Ea's second counsel 107–114 = 129–136, done in III.9–12) bind in their strings. Decisions:
*tāhāzu* `מַעֲרָכָה` (`מלחמה` stays *anuntu*'s) (2026-12-22: *tāhāzu* `מלחמה`, *anuntu* `מדון`, *tamhāru* `מערכה`); III.b+133 follows eBL's *nebû*; the lemma slips followed by form
(II.1, 36, 61, III.25) recorded in the project. **Split left for the lead:** *šanû* "repeat, change" = `שִׁנָּה`
(the cognate, here) against §0.3's *nakāru* = `שִׁנָּה` (the Sumerian *kur₂* rule). Tool: the `ברך` gate anchored
(`בברכיך` "your knees").
#### 13.7.3 Part AN3 (OB II, OB III, NA), 2026-11-14
`project--AN3.md` accepted: SB's Hebrew copied where the Akkadian is the same ("= SB …"), a different word where it
differs ("~ SB …"); OB II.81–82 = OB III.1–2 (the Susa tablets) identical. Decisions: OB II.22 *iwwi* "became" (as SB);
*rihiṣ* `שְׁטֹף` (eBL's "trust" a lemma slip); *elēnû* `עִלִּי` (`עליון` reserved). `verify AN --strict` OK (694).
#### 13.7.4 Part AK1 (CH, FL, LI, ST), 2026-11-14
`9-אגדות-מלכי-אכד/project--AK1.md` accepted: Anzû's speech formulas reused; the conquest list `את X קטלתי,`; the
challenge `"לְכָה – המלך אשר ישתווה אליי,` / `באשר אנוכי התהלכתי –` / `הוא – יתהלך!"`; `ביום ההוא`; FL copies CH where
the Akkadian is the same. Decisions: *tamḫāru* `עִמּוּת` (Anzû; 2026-12-22: `מערכה`, `מלך המערכה`) – the ST title follows (`מלך העִמּוּת`); *etēqu* Š
`נתן לחלוף` (`העביר` is *ebēru* Š); *ēnu* `אֵן` (`אדון` is *bēlu*); **_raqādu_ keeps `רָקַד`** (the cognate rule):
Anzû's *mēlulu* moves to `שִׂחֵק` (2 Sam 6:21 [equivalent]) – applied by the Anzû reviewer. Tool: gates G1–G4 fixed
(`ברך` licensed by *birku*; `השדמות`; ATF logograms and spellings for ST / ID; `גיבוריו`).
#### 13.7.5 Part AK2 (RA, RB, AP, EN), 2026-11-14
`project--AK2.md` accepted: RA copies RB; `X פתח את פיו,` / `ודיבר אל Y:` (no *iqabbi*); `מלך ארבע הקצוות`; *andurāru*
`דְּרוֹר` [cognate]; *aḫḫūtu* `אַחֲוָה`; *pašīšu* `מָשׁוּחַ`. Decisions: *nabalkutu* "rebel" `מָרַד` (split by sense from
"cross" `חָצָה`); *dunnu* `עוצמה` (RB.8; 2026-12-25, was *dannūtu* `חוֹזֶק`), *malku* `נָסִיךְ` by sense; **_qerēbu_ keeps `קָרַב`** (the cognate rule): Anzû's
*ṭeḫû* moves to `נִגַּשׁ` – applied by the Anzû reviewer; FL i7′ `[נצחונו]?` (*ernittu* `נִצָּחוֹן`) – applied by the
reviewer. Tool: G5–G8 (Ibrat licenses `אבר`; `Má-gan`; *ṭūbu*; `אשבע`).
#### 13.7.6 Part RE1 (ZL, BZ, GU), 2026-11-14
`10-…/project--RE1.md` accepted (ZL ii37 `שמע את אמירתו זו –`; *āpilum* `עוֹנֶה` – Mari's prophet, not SEAL's
"diviner"; *imtu* `חֵמָה`; *enēnu* `חָנַן`; *lēʾu* `נֶסֶר`). Decisions: *balālu* `בָּלוּל` licensed (the cognate keeps
it; Gen 11:7–9 stays the apparatus's); **_ayyābu_ = `צַר`** (renderings §0, Gilgameš; *nakru* keeps `אוֹיֵב`) and
*zību* `זְאֵב` [cognate] – applied by the reviewer; *saḫāru* / *maḫāru* by sense. Tool: `בלול`, `תועבתו` + *ikkibu*,
TRAPS for Bašar, Id, Laḫmu, Mer, Ḫabur.
#### 13.7.7 Part ID1 (Idrimi), 2026-11-14
`11-פסל-אידרימי/project--ID1.md` accepted (the Alalaḫ forms noted line by line; SA.GAZ `חַבִּירוּ`; the numeral gods of
line 98 kept as numbers with a note; the scribe's dittography in 93 `<<…>>`). Its uncertain readings (*urtabbiaku
urāk*, *innaḫū*, *…anwanda*, *uzakki*, *ušaqqûšunu*) wait for ORACC's edition. Tool: ATF logogram licences (ARAD,
SAGA/DU10, NUMUN, ALAM) and `צלמי`. **All four projects drafted: `verify AN AK RE ID --strict` OK (1,651 entries).**


## 14. Ur III kingship: the long Šulgi hymns, the Death of Ur-Namma, the Sumerian King List whole (projects 12–14; Round 9 run 2, 2026-11-15) – fixed before the first part
Fixed by the coordinator from the bases (ETCSL 2.4.2.02–05, 2.4.2.24, 2.4.1.1, 2.1.1, 2.1.2; ORACC Q000396–399, Q000416,
Q000386, Q000371–372, lemma + morph) and the earlier corpora. The rows are drafts for "look for", never "translate as"
(guidelines §5.2 ★): the translator reads the transliteration first, may revise a row at its first occurrence with the
reason in `project--<part>.md`; after the merge the row binds. Tool: `ur3_tools.py` (keys SHB SHC SHD SHE SHX, UN, KL RL).

### 14.0 What binds, in this order
1. **The Šulgi hymns (project 12)** are royal hymns of the same school as Šulgi A, which is translated in the school
   canon (`../קנון-בית-הטבלה/1-העשירייה/annotated-SA.rtl.md`): **`../קנון-בית-הטבלה/renderings.md` binds them whole**
   (names §1, key terms §2, the formulas §3 and the merged proposals §5: self-praise *X-me-en* = `X אני`, the doxology
   `X – תְּהִלָּה!`, the fitness, wisdom, justice and school words), and its Psalm gates apply (`ur3_tools.py` gives the
   hymns the canon's RESERVED_C). Then this corpus's §12 (the Uruk cycle: Lugalbanda, Ninsumun, Kulaba, the journey and
   messenger formulas) and the temple corpus (royal and building words).
2. **The Death of Ur-Namma (project 13):** the netherworld corpus (`../העולם-התחתון/renderings.md`: *kur* = `הָאָרֶץ`,
   never `שְׁאוֹל`; Ereškigal, Nergal, Namtar, the cult of the dead), the Death of Bilgameš (`../אפוס-גילגמש/renderings.md`
   §23: a king's death, his gifts to the netherworld's gods – the closest text; the refrain `X – שכב, ולא יקום עוד.`),
   the city laments (`../קינות-על-ערים/renderings.md`: the lament words, *ud* `סְעָרָה`, *er₂* `דִּמְעָה`, *i-lu* …), and
   Ur-Namma's own law prologue (`../חוקים-ובריתות/6-…`: his name and epithets, the orphan/widow formula).
3. **The King List and the Rulers of Lagaš (project 14):** the flood references (`../סיפורי-המבול-המסופוטמיים/6-אזכורי-המבול/`
   §1 = KL 1–47, §4 = RL 1–31, 99–108, 117–124) bind their formulas, and **their lines are already in the skeletons**
   (copied with their apparatus): revise a copied line only by the later rules, and then the coordinator revises the
   flood references identically (`ur3_tools.py verify KL|RL` checks the identity).

### 14.1 Names (★ = vocalized at every occurrence; checked by TRAPS)
| Source | Hebrew | Notes |
|---|---|---|
| Šulgi; Ur-Namma; Amar-Suen; Šu-Suen; Ibbi-Suen | שׁוּלְגִּי; אוּר־נַמָּה (plain `אור־נמה`, 55× in the law corpus; `אורנמה` is a trap); אֲמַר־סוּאֵן; שׁוּ־סוּאֵן; אִבִּי־סוּאֵן | |
| Ninsumun; Lugalbanda; Bilgameš (Šulgi's "brother") | נִינְסוּן; לוּגַלְבַּנְדָּה; גִּלְגָּמֶשׁ (the Sumerian poems' form, `3-השירים-השומריים/`, 474×; corrected at the KL1 merge – `בילגמש` is a minority form) | §12; `../אפוס-גילגמש/renderings.md` §23 |
| Urim ★; Nibru; Unug; Kulaba; Kiš ★; Lagaš; Girsu; Eridug; Isin; Larsa; Akšak; Agade ★; Mari ★; Ḫamazi | אוּר; נִיפּוּר; אוּרוּךְ; כּוּלַבָּה; כִּישׁ; לַגַשׁ; גִּירְסוּ; אֶרִידוּ; אִיסִין; לַרְסָה; אַכְשַׁךְ; אַגָּדֶה; מָארִי; חַמָזִי | the canon §1, the flood references; `לגש` unvocalized reads "to approach" – vocalize at the first occurrence per entry block |
| Elam; Anšan; Marḫaši; Simaški; Gutium; Martu (Amorites); Subir | עֵילָם [cognate, Gen 10:22]; אַנְשָׁן; מַרְחַשִׁי; שִׁימַשְׁכִּי; גּוּטִיּוּם; מַרְתּוּ; שׁוּבִּיר (the canon's form) | `מרתו` (Martu) reads "his bitterness": vocalize |
| Nanna ★; Suen; Ningal; Utu ★; Inana ★; An ★; Enlil; Ninlil; Enki; Ninḫursaĝa; Nisaba; Ninurta; Nuska | as the canon §1 | |
| Ereškigal ★; Nergal; Namtar; Ninazu; Ningišzida; Dumuzid; Gilgameš in the netherworld (*bil₃-ga-mes*); Ḫuškia; Nungal; Ninĝišzida's throne-bearer | אֶרֶשְׁכִּיגַל; נֵרְגַּל (corrected at the UN1 merge); נַמְתָּר; נִינְאָזוּ; נִינְגִּישְׁזִידָה; דּוּמוּזִי; גִּלְגָּמֶשׁ; חוּשְׁכִּיָּה; נוּנְגַּל | the netherworld corpus |
| the King List's kings | transcribed from ETCSL as the flood references do (`אֲלוּלִים`, `אֶנְמֶנְלוּאַנָּה`), vocalized at the first occurrence; a biblical-looking name is a trap to note, never assimilated (Etana `אֵתָנָה`, Enmerkar `אֶנְמֶרְכַּר`, Lugalbanda, Dumuzid, Gilgameš `גִּלְגָּמֶשׁ`, Sargon `סַרְגּוֹן`, Ku-Baba `כּוּ־בָּבָא`) | names already fixed in other projects keep their form |
The rest: transcribed from the base and recorded in the part's proposals.

### 14.2 Formulas (the first copy fixes them; checked after the merge)
| Source | Hebrew | Where |
|---|---|---|
| KL *mu N i₃-ak*; *N lugal / mu-bi N ib₂-ak*; *X{ki} ba-šub*; *nam-lugal-bi Y-še₃ ba-de₆*; *nam-lugal an-ta ed₃-de₃-a-ba* | `עשה N שנה.`; `N מלכים – / עשו שנותיהם: N.`; `X נפלה,`; `מלכותה – לY / הובלה.`; `כאשר המלכות ירדה מן השמים,` (the flood references, binding) | KL passim |
| KL *X{ki} {ĝiš}tukul ba-an-sag₃* (a city "struck with weapons") | the first copy (KL 93) fixes it | KL passim |
| KL *X dumu Y-ke₄* "X, son of Y"; *lu₂ …* epithets ("a shepherd", "a fisherman") | the first copy fixes them | KL |
| the hymns' self-praise *X-me-en*; *ĝe₂₆-e* | `X אני`; `אני` (canon §5.1) | SHB–SHX |
| the doxology *X za₃-mi₂* | `X – תְּהִלָּה!` | the hymns' ends |
| *gu₃ … de₂*; *inim … gi₄* | `פונה אל`; `משיב … דבר` | passim |
| UN's lament refrains (Ur-Namma's laments 166–196) and the gift list (each god's gift) | the first copy fixes them; command ↔ execution in the same words and order (§5.2) | UN |

### 14.3 Key terms (pre-set; grep before changing)
*nam-lugal* `מלוכה` in KL (the flood references), `מלכות` in the hymns (canon §2) – kept by text, noted; *bala*
`תְּקוּפָה` (harmonization 2026-11-09); *lugal* `מלך`; *ensi₂* `מושל`; *sipad* `רועה`; *a-ma-ru* `מבול` [equivalent]
(gated: only *a-ma-ru*); *ki-mu-ra* / *ki-maḫ* `קבר` (gated: the burial); *kur* `הָאָרֶץ` (the netherworld; never
`שְׁאוֹל`); *gidim* `אִט` ★; *ki-sikil* `עַלְמָה`; *dam* `בן־זוג` / `רעיה`?: the translator of SHX decides
(gated: `רעיה`, `חתן`, `דודי` only with *dam*, *nitalam*, *e₂-gi₄-a*, *mu-ud-na*); *e₂-dub-ba-a* `בית הטבלה`;
*dub-sar* `סופר`; *maš₂-šu-gid₂-gid₂* `הַבּוֹחֵן` (= *bārû*, the wisdom corpus); *eme* `לָשׁוֹן` (§0.3); *kaskal* `דרך`;
*danna* `בֵּרוּ` ★ (Gilgameš; the double hour of Šulgi's run).

### 14.4 Reserved and gated (RESERVED_U in `ur3_tools.py`, every key; the hymns also RESERVED_C of the canon)
- **Never in a `>` line** (apparatus only): `תולדות` (Gen 5:1), the begetting verbs `ויחי` / `ויולד` / `הוליד`
  (Gen 5; 11 – the King List has "son of", never "begot"), `ממלכה` (`וַתְּהִי רֵאשִׁית מַמְלַכְתּוֹ בָּבֶל` (בראשית י:י)), `מלאך`, `נביא` /
  `נבואה`; and the canon's Psalm words (`הלל`, `משיח`, `צדק`, `חסד` …) in every key.
- **Gated:** `מבול`, `אחר(י) המבול` only *a-ma-ru*; `ציד` / `צייד` only a hunting word (Gen 10:9 `גִּבֹּר צַיִד`: KL
  has no hunter, Šulgi B hunts); `קבר` / `קבורה` only *ki-mu-ra*, *ki-maḫ*; the Song of Songs' `דודי`, `רעיתי`, `חתן`
  only the marriage words (SHX; `כלה` is free: it is also "finished"); `גיבור` (the canon's gate: *ur-saĝ*, *kalag* …).
- **Traps:** Ur-Namma `אוּר־נַמָּה` (written as one word `אורנמה`, "Ur-Namma" reads as "light"), the canon's (Keš,
  Nanna, Agade, Dagan) and the corpus-wide ones (Inana, Utu, Urim, An, Sumer, *me*).

### 14.5 What to look for ("look for", never "translate as")
- **The King List:** kingship "descending from heaven" and passing from city to city (Gen 10:8–12, Nimrod's kingdom);
  the reign lengths shrinking after the flood (Gen 5; 11:10–32; Ps 90:10); the epithets of humble origins (a shepherd,
  a fisherman, a cupbearer, the tavern-keeper Ku-Baba – 1 Sam 9; 2 Sam 7:8; Amos 7:14); Etana "who went up to heaven"
  (§10); Gilgameš "whose father was a phantom"; a city "struck with weapons" and kingship carried away (Dan 2:21;
  4:14, the Most High rules the kingdom of men); the single line of kingship that ignores parallel dynasties – the list as
  ideology (the books of Kings' synchronisms; 1 Kgs 14:19–20 summary formulas `וַיִּמְלֹךְ … שָׁנָה`, ↔ *mu N i₃-ak*).
- **The Rulers of Lagaš:** mankind without tools after the flood (Gen 9:20; 4:20–22); the rulers who dig canals.
- **The Šulgi hymns:** the king's run Nibru–Urim in one day (1 Kgs 18:46; 2 Sam 18:19–27); the king at school, who knows
  the scribal art, music, languages, omen-reading (1 Kgs 5:9–14 Solomon; Dan 1:4, 17); the king as judge (1 Kgs 3:16–28;
  Ps 72); the lion hunt (1 Sam 17:34–37); the king's divine birth and his "brother" Bilgameš (Ps 2:7; 2 Sam 7:14); the
  sacred marriage with Inana in Uruk (SHX; the Song of Songs [divergence]; Ps 45); the hymn that asks to be recited for
  ever (Ps 72:15–17; Ps 89).
- **The Death of Ur-Namma:** the king who dies in battle and is "abandoned like a broken jar" (Jer 22:28; 2 Kgs 23:29–30
  Josiah); the burial with his donkeys and chariot, the gifts to each netherworld god (1 Sam 28; Isa 14:9–20, the kings
  of Sheol who greet the dead king); the king's own lament from below – his house unfinished, his wife unembraced (Deut
  20:5–7; 28:30); the justice of the gods questioned (Job; Eccl 9:2); Ur-Namma made a judge in the netherworld beside
  Gilgameš.

### 14.6 The plan of the parts (one agent at a time; the coordinator merges proposals into §14.7 after each part)
| Part | Lines | Translator |
|---|---|---|
| KL1 | the King List 48–431 with A–D (388 new; 1–47 copied) | translator A |
| RL1 | the Rulers of Lagaš (106 new; 49 copied) | A, resumed |
| SH1 | Šulgi B (385) | translator B |
| SH2 | Šulgi C (253) + D (262) | B, resumed |
| SH3 | Šulgi E (221) + X (155) | B, resumed |
| UN1 | the Death of Ur-Namma, both versions (396) | translator C |
Then independent fidelity reviewers (as time allows: the hymns; UN; KL + RL), and the coordinator's consistency pass.

### 14.7 Merged from the parts
**KL1 (the King List 48–431, A–D; translator A; merged 2026-11-15).** 388 entries, three passes; `verify KL` OK,
excerpt OK. Its formulas, words, occupations and the names' first-occurrence forms are binding as written in
`14-רשימת-המלכים-השומרית/project--KL1.md` ("Proposals"): above all *X {ĝiš}tukul ba-an-sag₃* = `X בנשק הוכתה,`;
*PN dumu X-ke₄* = `PN, בן X`; *lugal-am₃* = `היה מלך,`; *ab-ba-ni X* = `אביו – X,`; *šu-niĝin₂* = `סך הכול`; *bala*
`תקופה`; *tukul* `נשק`; *sag₃* `הכה`. Coordinator's decisions: (1) Gilgameš = `גִּלְגָּמֶשׁ` (the Sumerian poems; §14.1
corrected); (2) Etana = `אֵתָנָה` (the corpus form), applied to the flood references' notes (§1 47, §5 9) too; (3) the
mark `{N}` for a number taken from another manuscript than the composite's lead (ETCSL's notes) is accepted – it is
the guidelines' recension-tag brace (§6.8) used around words, and the intro explains it; (4) KL 1 `[המלו]כה` →
`המלוכה` (only the prefix *nam-* is restored: the partial-restoration rule), applied to both copies; KL 43 `בְּכִישׁ`
applied to the flood references §1 (`annotated.rtl.md`, `translation.rtl.md`); (5) gate bugs fixed in `ur3_tools.py`:
the corpus-wide `פדה` gate licensed by *pad₃* (Meš-Ane-pada), `בור` by Būr-Suen; a line made only of vocalized names
(≤ 4 words) is exempt from the "fully vocalized" check (a hook `VOC_EXEMPT` in `canon_tools.py`). The translator's
written-around spellings `מֶשְׁאַנֶּפַּדָּא`, `בּוּרְסוּאֵן` stay (both are fair transcriptions).

**RL1 (the Rulers of Lagaš, 106 new entries; translator A, resumed; merged 2026-11-15).** Three passes; `verify RL`
OK. Its proposals (`14-רשימת-המלכים-השומרית/project--RL1.md`) bind. Coordinator's decisions: its 10 revisions of the
copied lines applied to the flood references §4 (`annotated.rtl.md`, `translation.rtl.md`): *{gi}dusu* `סל` alone
(12 `הסל`, 108 `סלים`: the Sumerian has no *saḫar*, the `עפר` gate was right), 100 *igi ḫuš* read, 103 / 118 plene,
20 `לַגַשׁ`, `…` for `...`; *kabar* `רועה־בקר` kept apart from *sipad* `רועה`; `אלוהו (האישי): X,` keeps the
parenthesis in every copy (a formula); the `גן` gate licensed by *gana₂* (`ur3_tools.py`).

**SH1 (Šulgi B, 385 entries; translator B; merged 2026-11-15).** Three passes; `verify SHB` OK. Its proposals
(`12-מזמורי-שולגי/project--SH1.md`: the refrain *niĝ₂ ak-a-ĝa₂ … ga-buluĝ₅*, `מיום מתי – עד ימים רחוקים –`, `מאחר ש…
בידי מצוי`, `לאם אשר ילדה אותי, נִינְסוּמוּן –`, `של זרועי – אֵלַת־הַמָּגֵן היא; של חוזקי – שירו הוא.` and ≈ 90 words)
bind SH2–SH3. Coordinator's decisions: (1) Subir = `שׁוּבִּיר` (the canon's form, which binds the hymns; §14.1's
`סוּבִּיר` corrected; SHB to be aligned by its translator in SH2); (2) the weapons as drafted: *šukur* `חנית`,
*ĝiš-gid₂-da* `רומח` (the proverbs' *šukur* `רומח` is a split for the lead), *im-dug* `כדורי־הטיט`, *dur₁₀* `קרדום`;
(3) *unken* `כינוס` (Akk. *puḫrum* keeps `אספה`); (4) kept: *tillug* / *am-si* both `פיל` (a split by sense, noted);
(5) gate fix in `ur3_tools.py`: the verb `שבר` (`שבור`, `לשבור`) no longer trips the `בור` gate.

**SH2 (Šulgi C 253, Šulgi D 262; translator B, resumed; merged 2026-11-16).** Three passes; `verify SHC`, `SHD`, `SHB`
OK; SHB aligned to `שׁוּבִּיר`. Šulgi C: ETCSL's English covers only A1–A17, B1–B16 – 182 entries are our own reading
from the morphology (marked `?`, `*…*`). Its proposals (`12-מזמורי-שולגי/project--SH2.md`) bind SH3. The vow (SHD
211–234) and its fulfilment (331–348) in the same Hebrew, person and tense changed (the vow's restored `[פיזרתי]` /
`פיזר` is the one intended "same source, different Hebrew"). Coordinator's decisions: (1) *tun₃* keeps `קרדום` (the
canon); *dur₁₀* (alone and in *dur₁₀-gag*) = `כשיל` (Lugalbanda's precedent; SHB 341 to be aligned in SH3);
(2) kept by sense, noted: *uš₂* / *u₃-mun* both `דם`, *ki-ur₃* / *šubtum* both `מאורה`; (3) gate fixes in
`ur3_tools.py`: `הַבְּדִיל` "the tin" licensed by *nagga*, `קטורת` by *šim*; `שבו` "in it" is written vocalized `שֶׁבּוֹ`
(the canon's gate_view lets it pass).

**SH3 (Šulgi E 221, Šulgi X 155; translator B′, a new agent after the quota stop – the first could not be resumed;
merged 2026-12-18).** Three passes; `verify SHE`, `SHX` OK. It followed SH1–SH2's strings (`project--SH1.md`,
`project--SH2.md`, `lexmap`). Its proposals (`12-מזמורי-שולגי/project--SH3.md`: the refrain `– עליהם שמו ושמו.`, `שלא
יעבור מן הבינה, שמן הפה לא ייפול`, `מקום־הטקס`, `מקדש־הסהר`, the fate formulas `לשולגי, הרועה הנאמן של שׁוּמֶר – גורל
גוזר:` / `גורל טוב – אגזור לו!`, ≈ 90 words) bind. Coordinator's decisions: (1) **§14.5 corrected:** Šulgi X has no
Gilgameš and no marriage words – it is a voyage of four fates (Inana in Emesal, Utu, Ninazu, Nanna); the `dam` row of
§14.3 stays open (no occurrence in these texts); (2) SHE 249 follows the grammar (the singer comes to the scribe),
against ETCSL – a finding, noted; (3) ≈ 15 obscure lines left word for word and marked uncertain – accepted; (4) gate
fix: `מרטיט` / `הרטיט` "make tremble" no longer trips the `טיט` gate (`ur3_tools.py`); SHX 113's `מרטט` may stay.

**UN1 (the Death of Ur-Namma, 396 entries – the Nibru version and the Susa version, copied where the Sumerian is the
same; translator C; merged 2026-12-18).** Three passes; `verify UN --strict` OK. Its proposals (`13-מות-אור-נמה/project--UN1.md`:
the gift formula `הרועה אוּר־נַמָּה – בהיכלו – מגיש.` / `בהיכלה` for a goddess – the intended "same source, different
Hebrew"; the laments' refrains) bind. Its פירוק segments end with `("…")` so that `lexmap` reads them. Coordinator's
decisions: (1) Ninsumun = `נִינְסוּמוּן` in these Sumerian texts (the canon, Šulgi A–X; the Akkadian epic's and the
Bilgameš poems' `נִינְסוּן` noted, a split by language for the lead); (2) Nergal = `נֵרְגַּל` (the Cuthaean Legend §11.1,
the majority; §14.1 corrected); (3) the road words by source word: *ḫar-ra-an* `אורח`, *kaskal* `דרך`, Susa *a-ra₂*
`נוהג`; *za-ḫa-da* `מַעֲצָד` (`כֵּילַף` is Akk. *kalappu*'s); (4) tool fixes (`ur3_tools.py`): the canon's Psalm gates now
apply to every key, as §14.4 says (they had been given to the hymns only; KL, RL, UN pass them – the King List's Meš-ḫe
`מֶשְׁחֶה` licensed past the `משחה` gate); `כפר־בר` "like a wild bull" no longer trips the `כפר` gate (UN's `כמו פר־בר`
may stay); `מָגֵן` "shield" no longer trips the `גן` gate (Magan `מָגָן` keeps it).

**Review R1 (SHB, SHC; 2026-12-18).** SHB 6 lines (brackets on a restored *-me-en*, *marû* tense, an added word),
SHC 32 (25 empty `[ ]` → `[…]`, person / mood, omissions, the sunrise formula `נגה` as §12); details in
`project--SH1.md`, `project--SH2.md`. Coordinator's decisions: (1) SHC A106 takes SHB 123's formula `כאחי ורֵעִי, X –`
(`גִּלְגָּמֶשׁ`); the vocalized-line exemption of `ur3_tools.py` now covers any line of ≤ 4 words; (2) a compound verb
(*N + V*) whose nominal half alone is restored: bracket only the Hebrew word(s) that render the restored half (the
partial-restoration rule applied word by word); (3) the SHC lines that ETCSL leaves untranslated stay cautious readings,
to be re-read against a newer edition (the report).

**Review R2 (SHD, SHE, SHX; 2026-12-18).** SHD 46 lines (43 brackets: 22 empty `[ ]` → `[…]`, 11 standing words
unbracketed, 5 restored verb stems bracketed; *kur-re* restored to 151; *gaba-ĝal₂* `התקיף`), SHE 17, SHX 8 (mostly
consistency: SH3 had drifted from SHB–SHD and the canon). **These strings replace SH3's Proposals where they differ:**
*maškim* `נְצִיב` (the 2026-11-15 harmonization), *nu-banda₃* `ממונה`, *an-ur₂* `שורש השמים`, *ilar* `מקל־הקלע`,
*ušum* `צפע`, *dub₂* `הרעיש`, *ki-in-dar* `סדק־הסלע`, *sumun₂* `פרת־בר`, *a* `מים` (`זרע` is *numun*'s), *mitum*
`מִתּוּם`; *ḫul-du*, *rib*, *šita₂* as the canon. Coordinator's decisions: (1) the bracket rule (R1 + R2): a restored
ending, or *-me-en* alone → no bracket; a restored verb stem → the Hebrew verb bracketed; a compound verb with only its
nominal half restored → only that word bracketed; an empty lacuna `[…]`; (2) the drums take the canon's names (SA 53):
*šem₅* / *si-im* `תוף־השֶׁם`, *a₂-la₂* `תוף־האָלָה` (SHD 366, SHE; applied by the coordinator); (3) SHC A109 *lu₂
ḫul-ĝal₂* `איש הרע` stays – another word than *ḫul-du* `עושה־הרע`; (4) the intros' legends now list `[…]`; (5) SHX's
notes may speak of "sacred marriage" as the scholars' term, the text itself has none (§14.5).

**Review R3 (UN; 2026-12-18).** 21 lines (13 brackets by the rule above, 2 tense – 14 *marû* `אינו יוצא`, 28 *ḫamṭu*
`לא צמח` –, 6 wording: 196 `בדיני` (`משפט` is gated; *di* `דין`), S.B8 `לא יקום עוד` as the Death of Bilgameš's refrain);
104 Dumuzid / `תַּמּוּז` tagged [cognate] (the name), [absent] (the motif); the Susa = Nibru identity checked line by
line. Coordinator's decisions: (1) *mitum* = `מִתּוּם` (transcribed) in every text of this run – UN 88, S.C21, S.C25 moved
from `אַלָּה` (which is the prophecies' *narʾantu*); the Lament for Ur's `מֵפִיץ` is a split for the lead; (2) a
half-restored noun (*ki-en-[gi]*, *dub-[sar]*): the partial-restoration rule – if a root syllable of the word is
preserved, no bracket; if only a determinative or a prefix survives, the whole word in brackets; (3) *ba-ra-* (negative
in 180, 210; the plain prefix chain *ba-* + *ra-* in 6–7, 18, 182) and 194's *ḫe₂-* + *ḫamṭu* read as a wish are left
as drafted, recorded as open readings in the report.

**Review R4 (KL, RL; 2026-12-18).** KL 8 lines (restored `[עשה]` / `[מלך]`, Kiš ★, `3 ימים ו־1/2`), RL 9 (brackets,
`נתן (להם)`, `לָעוֹלֶה` vocalized beside the offering); every KL number checked against ETCSL by script: equal. RL 99 and
102 revised in the excerpt too – applied to the flood references. Kept: `PN, בן Y` (KL) / `PN, בן Y,` (RL), punctuation
only; KL 353A Šumer unbracketed (*⸢ki⸣* survives). **Projects 12–14 complete (first draft)**: report `../reports/round-9/run-2.md`.

## Changelog
- 2026-11-15 / 12-18: §14 Ur III kingship (projects 12–14: SHB SHC SHD SHE SHX, UN, KL, RL) – what binds, names, formulas, key terms, gates, what to look for, the plan; §14.7 the merges of six parts and four reviews.
- 2026-11-07: §12.6.1–§12.6.5 merged after each part (LC1, LC2, LZ1, LZ2, ES); *alan* reversed to `פֶּסֶל` (§12.6.3).
- 2026-11-07: §12 the Uruk cycle (projects 5–7: LC, LZ, ES) – names, grammar, formulas, reserved and gated words, the plan of the parts; fixed by the Round 6 run 3 coordinator before the first part.
- 2026-11-02: §11.7 the 2026-11-02 harmonization (*aggu* `קֶצֶף`).
- 2026-10-31: §11 the Cuthaean Legend (project 4) – names, grammar, formulas, reserved and gated words; fixed by the Round 5 run 5 coordinator before the first part.
- 2026-10-23: the 2026-10-23 harmonization applied to Etana (end of §10); §10.3–§10.4 quotations corrected.
- 2026-10-23: the 2026-10-23 harmonization applied to Enmerkar (end of §9.6).
- 2026-10-21: written before the first part, from the temple, lament, creation, flood, Gilgameš, law and wisdom
  corpora and a reading of both transliterations (the formula survey of §3; the echo-control list of §4).
- 2026-10-21: §9.1–§9.5 merged after each part (EA1–EA4, SB); one quotation corrected (Judg 11:12 `מַה`).
- 2026-10-21: §9.6 the lead's cross-corpus harmonization applied (*ra-gaba* `צִיר`, *šu-ur₂-men* `שׁוּרְבִּין`, *en₃-du*
  `זִמְרָה` in §3; the rest confirmed); §0.4 and §7 marked settled.
- 2026-10-21: §10 Etana (project 3) – names, grammar, formulas, reserved and gated words, the plan of the parts; fixed
  by the Round 3 run 2 coordinator before the first part.
- 2026-11-09 harmonization (Round 6 finalization, batch A): *u₅{mušen}* = `שקנאי?` (Enki and the World Order 297, 418; `אווז` stays *kur-gi₄*'s): EA 436 `כאווז?` → `כשקנאי?`, LZ 220 `כאווז` → `כשקנאי?`; *suḫ₁₀* = `נזר` (the creation corpus, LC 2, 410, HB 29): ES 89 `את עטרתי הטהורה – אינו [מביט בה]` → `את נזרי הטהור – אינו [מביט בו]`, ES 178, 191 `עטרה טהורה, בתחכום עשויה` → `נזר טהור, בתחכום עשוי`; EA 274 *saĝ muš₃* `נזר ארטה` → `עטרת ארטה` (frees `נזר` for *suḫ₁₀*; the overlap with Etana's Akk. *meānu* is cross-language, no reservation); Kulaba `כּוּלַבָּה` in every corpus (LC annotated-1's one `כֻּלַּבָּה`). Kept: *galam* `נישא` (LC 329, 330, LZ 325: the sense "lofty", ETCSL "towering / raised high / proudly") beside EA's `בתחכום` (the sense "artful") – a split by sense; `נישא` also renders *il₂* and *uru₁₆* in the Sumerian corpora (a general adjective, not a reservation).
- 2026-11-15 harmonization (after Round 8) (`../reports/round-8/harmonization-batch-B.md`): *perʾu* = `חֹטֶר` (Gilgameš I 133, V 94, 170; `צֶאֱצָא` stays *bukru*'s): CL SB.25 `אִט חוטריו, אִט חוטרי חוטריו`, ID.94 `את חוטרו תלקט` (§11.6.1's *perʾu* `צֶאֱצָא` superseded); *nakāru* D "remove" = `הֵסִיר` (LH, EST): ID.96 `מי אשר יסיר אותו`; *zību* = `עַיִט` (Gilgameš, EST, Maqlû): GU.17 `כ[ע]יט – (אכול)!` (§13.7.6's `זְאֵב` superseded; `זְאֵב` is *barbaru*'s); *dalālu* = `פֵּאֵר` (Ludlul, Theodicy, Šamaš Hymn, Maqlû): AN III.b+134 `פֵּאַרְתִּיךָ` (`הלל` is *alālu*'s). Kept: *lītu* `תְּשׁוּעָה` (Gilgameš OB; AN II.107, 129, GU.39); *ernittu* `נִצָּחוֹן` (Enūma eliš I 74; LH moved to it); Dagan `דָּגָן` (LH moved to it); AN's `הר אין־גישה` (*âru*) beside `ניגש` (*ṭeḫû*), for the lead. Sum. *kur₂* keeps `שִׁנָּה` (§0.3 revised). In EA (project 1) and the Lugalbanda poems nothing changed.
- 2026-12-19 harmonization (after Round 9) (`../reports/round-9/harmonization-batch-B.md`): (1) *nam-lugal* = `מַלְכוּת` in every corpus (the majority: the canon, the Šulgi hymns, the laws, the creation and flood corpora, KL's own `מלכותה לY הובלה`; Akk. *šarrūtu* `מלכות` everywhere, Etana's `מלכות … מן השמים ירדה`): KL 1, 41 `כאשר המלכות ירדה מן השמים,`, 2 `המלכות הייתה בְּאֶרִידוּ.`, 42 `המלכות הייתה בְּכִישׁ.`, 427 `[ערים] שבהן עשו מלכות.`; RL 9 `המלכות, כתר העיר,` (+ the intros and notes; §14's KL formula row); Akk. *ana šarrūtim* AK RA.o16 `למלכות נשאוהו`, RB.28 `נשאו למלכות, ו־`. (2) *unken* = `אֲסֵפָה` (Lugalbanda, Enmerkar, the Bilgameš poems, the canon; = Akk. *puḫrum*, also the loan *puḫrum* in SHB 226 / SHC A57): SHB 223 `האספה אשר שַׂמְתִּי`, SHC A60 `מן האספה`, SHD 394 `של אספתך`, SHX 51 `באספה`, UN 33 `[עֲדִי האספה]`, 34 `[עֲדִי] האספה` (`כינוס` retired). (3) *šukur* = `חֲנִית` (Šulgi B; the Akkadian loan *šukurru* too), *ĝiš-gid₂-da* = `רֹמַח` (the canon, Šulgi, UN): ZL i8 `[הבחור, פותח] החנית`, i10 `פותח החנית`, i28 `שבר את חנית האויב.`, i30 `שובר חנית האויב,`, iii21 `חרבות, חניתות;`; LZ 319, 385 `את רומחי – ביום הזה – תישא;`. (4) *mitum* = `מִתּוּם` (transcribed; *t* → `ת`): LC 20 `את המִתּוּם שָׂם;`, 456 `המִתּוּם […]`. (5) Ninsumun = `נִינְסוּן` in the Sumerian texts too (one name in both languages, as Gilgameš: the Bilgameš poems, GEN, the LU prologue, the Akkadian epic): SHB 7, 112, 184, SHC B94, SHD 41, SHX 47, UN 16, 63, 178, S.A6 (+ notes, intros, §14.1's row). Recorded, unchanged: *perʾu* `חֹטֶר` ('shoot', Isa 11:1) beside Aramaic *ḥṭr* `חֹטֶר` ('rod'): a split by sense, not a loan of the cognate (the batch report, B).

**2026-12-22 harmonization (after Round 10):** one Hebrew per source word across the corpora – *tāḫāzu* `מלחמה` (was `מערכה`): GU.30', GU.47, ZL.ii24, ZL.ii28, AN II.42, II.47, II.87, II.127, OBII.74, OBIII.6, OBIII.a+31, EN.45, EN.50, FL.iv8', RA.r6', RA.r8', RA.r10'; *tamḫāru* `מערכה` (was `עִמּוּת`; Enūma eliš, the Laws of Hammurabi): AN II.34, II.154, III.8, OBII.79, EN.32, FL.ii5, FL.iii13', ST.2, ST.24, ST.29' (`מלך המערכה`, also the text's title); *anuntu* (= *anantu*) `מדון` (was `מלחמה`): AN I.14, I.b+180, I.b+182; *unnīnu* `שוועה` (was `תחנונים`): ET II.73; *asakku* `אַסַּכּוּ`: AN NA.a+15; Sum. *bur₁₂* `עקר` (was `תלש`): LC 295, 310, 322, LZ 403, and *zir* `*תלש*` (was `*עקר*`; = *ze₂-er*): LC 11; *ni₂ te-en* `הצטנן` (was `התקרר`; [2026-12-23: now `צינן את עצמו`, §15]): EA 343, 385.

## 15. 2026-12-23 harmonization (after Round 11)
By batch agent B (`../reports/round-11/harmonization-batch-B.md`); one Hebrew per source word across the corpora. Changed lines:
- *ni₂ te-en* `צינן את עצמו` (was `הצטנן`, which also reads "caught a cold"; the laments and Gudea had it): EA 343, 385, SHD 167, SHX 25 (the sign IM = *ni₂*); *te-en-te-en-bi* `לצננו` (was `צינונו`, "his cold"): SHB 236; *ud te-en* `צינת היום` (was `צינון היום`; LC, ES, Gudea): EA 98.
- *nesaĝ* `ביכורים` (was `ראשית`, which alone reads "first of all" and is kept for Ug. *rišyt*): LC 376, LZ 23; *silim* as a greeting or farewell `שלום` (was `בריא`; praise, *silim-eš₂ dug₄*, keeps `"בריא!" אמר`): SHC A123, A126, SHX 90; *šen* "cauldron" `דּוּד` (was `קדרות`, *utul₂*'s): SHE 92.

## 16. 2026-12-23 harmonization (after Round 12)
2026-12-23 harmonization (after Round 12): by batch agent S (`../reports/round-12/harmonization-batch-S.md`); one Hebrew per source word across the corpora. Changed lines:
- *suḫ* of branches `נסח` (was `קטף`, *ur₄*'s and Akk. *qatāpu*'s; the same clause in Bilgameš, Enkidu and the Netherworld): LC 295, 310, 322.
- Ĝeštin-ana `גֶּשְׁתִּין־אַנָּה` (was `גֶּשְׁתִּינַנָּה`): UN S.C55.
- Confirmed: *silim-eš₂ dug₄ / e / di* (and *silim* without *-eš₂* where no one is addressed) `"בריא!" אמר`: praise, a fixed cry, not inflected for gender; bare *silim(-ma)* said to someone is a greeting, `שלום`; `שיבח` is only *iri … me*'s (Anzud 97–98, NG 62). SHB 9, 350, SHD 170, SHE 15, 46, 242, SHX 151 stand; LZ 97–98 keep `כשלם … משבח`.

**2026-12-23 harmonization (after Round 12):** Akkadian only: *šarāḫu* D `הידר`, *šurruḫu* `הדור` (was `פיאר`, `מפואר`): CH.8, AN I.b+184 (Št "boast" `התפאר` stays, CH.29, 30); *šitammuru* `העריץ` (was `שש`): GU.27′; *ḫegallu* `שִׁפְעָה` (was `שגשוג`), beside *nuḫšu* `שפע`: ZL.iv10; *šalbābu* `*מחוכם*`: AP.v10 (`reports/round-12/harmonization-batch-A.md`).

## 17. The royal inscriptions of the kings of Akkade (projects 15–16; Round 13 run 4, 2026-12-25) – fixed before the first part
Tool: `akkade_tools.py` (keys SR, NS). Bases: CDLI's composites of RIME 2.1.1–5 (`../sources/CDLI/RIME--Akkade-inscriptions/`). **Bind, in this order:** §13 here (the OB legends of the same kings), §11 (the Cuthaean Legend), the Lagaš corpus's royal formulas and offices (`../כתבי-לגש/renderings.md` §11.3–§11.4) where the Akkadian has the same phrase, the law corpus's Hammurabi (prologue and curses), guidelines §6.7.
The rows are drafts for "look for", never "translate as": the translator reads the line first, may change a row at its first copy with the reason in `project.md`, and then changes every copy.

### 17.1 How the case lines are cut
As Lagaš §11.1: an entry is a sense unit (`units--akkade.tsv`), its cases joined by ` / `, one Hebrew segment per case, in their order, none empty. **A case that holds only *u₃* "and"** is `ואת` before a definite object, `ו־` before anything else (a subject, a preposition, a verb). A case with a preposition alone (*a-na*) is `אל` / `ל־` as the next case needs.

### 17.2 Names (vocalized at the first occurrence in each text; ★ always)
| Source | Hebrew | Note |
|---|---|---|
| Sargon (*sar-ru-GI*, *šar-ru-gi*); Rimuš; Maništušu; Narām-Sîn ★; Šar-kali-šarrī | סַרְגּוֹן; רִימוּשׁ; מַנִישְׁתּוּשׁוּ; נָרָם־סִין; שַׁר־כַּלִּי־שַׁרִּי | |
| Akkade (*a-ka₃-de₃*, *a-ga-de₃{ki}*) | אַכַּד | [cognate], Gen 10:10 |
| Lugal-zagesi; Enḫeduana; Amar-girid; Ipḫur-Kiš; Sidgaʾu; Abalgamaš | לוּגַל־זַגֵּסִי; אֶנְחֶדוּאַנָּה; אֲמַר־גִּירִיד; אִפְחוּר־כִּישׁ; סִידְגָאוּ; אַבַּלְגַּמַשׁ | the legends have `אֲמַר־גִּין` for the king of Uruk (RA.o5′): another spelling, *a-mar-gi-in* |
| the gods in logograms, by their Akkadian reading: {d}INANNA ★; {d}UTU ★; {d}SUEN ★; {d}EN.KI; {d}IŠKUR; AN ★ | אִשְׁתַּר; שַׁמַשׁ; סִין; אֵאָה; אֲדַד; אָנוּ | in a Sumerian version `אִינַנָּה`, `אוּתוּ`, `אַן`, `אֶנְקִי` |
| Enlil; Ilaba; Annunītum; Dagan; Nergal; Ninḫursaĝa; Nintu; Nisaba; Ūmum; Nin-karrak; Lugal-Marada; Ninĝublaga | אֶנְלִיל; אִילַבָּה; אֲנוּנִיתוּ; דָּגָן; נֵרְגַּל; נִין־חֻרְסַגָּה; נִינְתּוּ; נִיסַבָּה; אוּמוּם; נִינְכַּרַּכּ; לוּגַל־מַרַדָּה; נִינְגּוּבְּלַגָּה | |
| Uruk; Ur ★; Umma ★; Lagaš; Adab; Zabalam; KI.AN; Kiš ★; Kazallu; Nippur; Sippar; Kutha ★; Eridu; Keš ★; Isin; Šuruppak; Dilbat | אוּרוּךְ; אוּר; אוּמָּה; לַגַשׁ; אֲדַבּ; זַבַּלַם; קִי־אַן; כִּישׁ; כַּזַלּוּ; נִיפּוּר; סִיפַּר; כּוּתָה; אֶרִידוּ; כֵּשׁ; אִיסִין; שׁוּרוּפַּךְ; דִּלְבַּת | |
| A.ḪA{ki}; URUM{ki}; GIR₁₃.TAB{ki}; Apiak; Bar; Ereš; Ugār-Sîn | תִּיוָה; אוּרוּמוּ; גִּירִיתַבּ; אֲפִּיאַק; בַּר; אֵרֵשׁ ★; אוּגָר־סִין | the readings of the legend RB.12–13, 24–25 (*Ti-wa*, *Ú-ru-mu*, *Gíri-tab*): the same list |
| Elam; Paraḫšum (= Marḫaši); Zaḫara; Awan; Susa; Anšan; Šeriḫum | עֵילָם; פָּרַחְשׁוּם; זַחַרָה; אַוַן; שׁוּשָׁן; אַנְשָׁן; שֶׁרִיחוּם | Elam, Susa [cognate]; Paraḫšum: the legends' and the canon's `מַרְחַשִׁי` in a note |
| Magan ★; Meluḫḫa ★; Dilmun; Mari ★; Tuttul; Iarmuti; Ebla ★; Armānum; Subartu; Talḫadum; Bašar ★; Mount Amanum; the Amorites (*mar-tu{ki}*) | מָגָן; מֵלוּחָה; דִּלְמוּן; מָארִי; תּוּתּוּל; יַרְמוּתִי; אֶבְּלָה; אַרְמָנוּם; סוּבַּרְתּוּ; תַּלְחַדוּם; בַּשַׁר; אֲמָנוּם; מַרְטוּ | *a-ma-nam*: ↔ `אֲמָנָה` (Song 4:8), as Gudea's Statue B |
| the Tigris; the Euphrates; Irnina; the Cedar Forest (TIR ERIN); the Silver Mountains (KUR KUR KU₃) | הַחִדֶּקֶל; הַפְּרָת; אִירְנִינָה; יער / הארזים; הרי / הכסף | |
Other names: transcribed from the base, and recorded in `project.md`.

### 17.3 Fixed strings (`akkade_tools.py count` counts them; a regex on the source line, a regex on the bare Hebrew)
| No. | Source | Hebrew | What |
|---|---|---|---|
| FA1 | `ša DUB / su₄-a / u-sa₂?-sa₃-ku-ni` | `מי אשר את הלוח / הזה / יסלק` | *ša ṭuppam šuʾa ušassakūni*: the curse opens |
| FA2 | `SUḪUŠ-su / li-su[₂₃]-ḫ[au]` | `את יסודו / ינסחו` | *išdīšu lissuḫā* [cognate, Deut 28:63]: two gods or more |
| FA3 | `ŠE-NUMUN-su / li-il-qu₃-t` | `זרעו / ילקטו` | *zēršu lilqutā*; after a case *u₃*: `ואת / זרעו / ילקטו` |
| FA4 | `LUGAL / KIŠ( \|$)` | `מלך / הכול` | *šar kiššatim*: KIŠ without {ki} is the title, *kiš{ki}* the city |
| FA5 | `LUGAL / a-(ka₃\|ga)-de₃` | `מלך / אכד` | |
| FA6 | `LUGAL / KALAM-MA` | `מלך / הארץ` | |
| FA7 | `ki-ib-ra-t(im\|um\|um₈) / ar-ba-(im\|um)` | `הקצוות / הארבע` | as RB.3 |
| FA8 | `iš₁₁-ar( \|$)` | `ניצח` | *išʾar*, with `במלחמה` for *in* REC169 / KASKAL (*tāḫāzum*); the one beaten is its object: `במלחמה / את אוּרוּךְ / ניצח`; RA.o11 |
| FA9 | `SAG-GEŠ-RA( \|$\|-ni\|-su)` | `קטל\|קוטל\|לקטול` | *nêrum*, written out in N26 (*en-ar*); said of a city as of a man: RB.17 `את אוּרוּךְ קטל`; the city is slain |
| FA10 | `I₃-GUL-GUL` | `הרס` | the walls |
| FA11 | `ŠU-DU₈-A( \|$)` | `אסר` | *kamûm*, written out in N6, N9 (*i-ik-mi*): `אסר`, the word of the bound man |
| FA12 | `u-sa-am-qi.?-it` | `הפיל` | *ušamqit*; its noun *mi-qi₄-tim* `הנופלים` |
| FA13 | `ka₃?-ra-si₂?-im / is₂-kun₃` | `לכיליון / שׂ?ם` | *ana karāšim iškun*: MAD 3 "camp" or "destruction"; Hammurabi's *in karāšim* `בכיליון`; the other reading in a footnote |
| FA14 | `A[ -]MU-RU` | `העניק` | *išruk*, written out in N26 (*as₂-ru-uk*) |
| FA15 | `u-kal₂-lim` | `הראה` | Enlil "showed" |
| FA16 | `la su₂?-ra-t(im\|um\|um₈) / lu ki₂-ni-iš` | `לא שקרים (הם)\|לא שקרים הם` | the oath over the numbers; before it `אני נשבע` (*u₂-ma*), after it `אך אמת (הם)` |
| FA17 | `is?š?-ti-ni-iš / i-k(ir\|ar)-ni-su₄` | `יחדיו / התנכרו לו` | *ištēniš ikkirūšu* [cognate נכר]; RA.o10 |
| FA18 | `1\(u\) la₂ 1\(aš\) REC169 / in MU 1` | `בתשע מלחמות / בשנה אחת` | *šāʾir* `המנצח` before it |
| FA19 | `ma-ḫi-ra / la i-di₃?-nu` | `יריב / לא נתן לו` | Enlil gave him no rival |
| FA20 | `DUL₃-su₄? / ib-ni` | `צלמו / בנה` | *ṣalamšu ibnī-ma* [cognate צלם, Gen 1:26–27; *banûm* is `בנה`, never `ברא`] |
| FA21 | `DUL₃-mi-me / i-qa₂-bi` | `צלמי,? / יאמר` | the usurper's words; *-mi* marks quotation |

Strings without a regex: {d}EN.LIL₂ / DI.KU₅-*su* / *i-di₃-nu-ma* `כאשר אנליל / את דינו / דן`; *in* DI.KU₅ / DN `בדין / אנוניתו`; {geš}TUKUL-*ki₂-su* / *in ti-a-am-tim* / I₃.LUḪ `את נשקיו / בים / רחץ`; the Upper Sea and the Lower `הים / העליון / … / התחתון`; *in* SI.GAR-*rim₃* / *a-na* KA₂ / {d}EN.LIL₂ / *u-ru-us₂* `בסוגר / אל שער / אנליל / הוביל אותו` (Ezek 19:9 `בַסּוּגַר` [cognate]); *maḫ-ri₂-iš* {d}EN.LIL₂ `לפני / אנליל`; *maḫ-ri₂-iš* / *i₃-li₂-su* / *e / a* DU `לפני / אֵלוֹ / אַל יעמוד` (DU read GUB, *izuzzum*, with MAD 3; the captions' `ההולך / לפניו` is written *a₂-li₂-ik*); NITA / *u₃* / MU / *a i-di₃-na-sum₆* `בן זכר / ו־ / שֵׁם / אַל יתנו לו`; *u-su-ṣi₂-am-ma* `הוציא`; *a-di₃-ma pu-ti / ti-a-am-tim* `עד / שולי / הים` (*pūtum* "front, edge"; `שפה` is reserved); *ša iš-tum da-ar / si-ki-ti ni-si₁₁* `אשר מאז ומעולם`-type wording without `עולם` (gated): `אשר מאז / דורות, / מאז הוּשְׂמוּ / האנשים`; *sar in sar-ri₂ / ma-na-ma* `מלך במלכים, / איש`.

### 17.4 Titles, offices, words
| Source | Hebrew | Note |
|---|---|---|
| MAŠKIM.GI₄ (*rābiṣ*) {d}INANNA; PA₄.ŠEŠ (*pašīš*) AN; ENSI₂ {d}EN.LIL₂ (*iššiak*); ŠAGINA {d}*il₃-a-ba₄* | `נציבהּ של / אִשְׁתַּר`; `משוחו של אָנוּ`; `מושלו של / אנליל`; `מצביאו של / אילבה` | Sum. *maškim* `נציב`; RB.5–7 `מְשׁוּחַ אָנוּ, מצביא אֶנְלִיל`, `נציב בּוֹרוֹת אִירְנִינָה` (2026-12-25): the legend quotes the titles of N3 with Enlil's and Ilaba's offices exchanged: a finding |
| *da-num₂*; KAL-GA *i₃-li₂*; *il₃-su*; *il-la-at-su₂* | `החזק`; `חזק האלים`; `אֵלוֹ` ★; `*סיעתו*` (*illatum* "clan, troop"; `חבורתו` reads "his wound") | |
| ENSI₂; NU.BANDA₃; ŠAGINA; SUKKAL, GAL.SUKKAL; DUB.SAR; ŠABRA E₂; ABBA₂ IRI; UGULA MAR.TU; DI.KU₅ (a man) | `מושל`; `ממונה`; `מצביא`; `וזיר`, `ראש הווזירים`; `סופר`; `שַׁבְּרַת הבית`; `זקן העיר`; `מפקח המרטו`; `דיין` | |
| *ra-bi₂-a-ni*; EN EN; GURUŠ GURUŠ; ŠAGA / LU₂×EŠ₂; DUMU DUMU | `נכבדים`; `האדונים`; `גברים`; `שבויים`; `בני` | GURUŠ as counted troops, not the poems' `עלם` |
| DUL₃, ALAM *ṣalmum*; *tam₂-si-il-su*; DUB *ṭuppum*; MU *šumum*; {geš}GIDRI; GEŠTU₂; I₇; *šerʾum* | `צלם`; `תבנית`; `לוח`; `שם`; `שרביט`; `אוזן`; `נהר`; `תלם` | the inscription calls itself a tablet |
| ŠITA₂ of Ilaba; {geš}TUKUL; ŠU.NIR; NAM.RA.AK; NA₄ GE₆; *esi*; {geš}DUPSIK | `אַלָּה` ★; `נשק`; `דגל`; `שלל`; `אבן שחורה`; `אבן־הָבְנִים`; `סל` | |
| *kullumum*; *nakārum*; *šâlum* / *erēšum*; *râmum*; *pašāṭum*; *šakānum*; *madādum*; *qabûm*; *dekûm*; *ebērum* | `הראה`; `התנכר`; `שאל`; `אהב`; `מחה`; `שׂם`; `מדד`; `אמר`; `העיר`; `עבר` | cognates first (§0.3, §13) |
| *in si-ip-ri₂ {d}INANNA* | `במלאכת / אשתר` | *šipru* `מלאכה` (the user's rule) |
| *andurārum … iškun*; *u-sa₂-ze₂*, *bi₂-bi₂-in-na-at-su-nu u-gal-li-ib*; *mu-ša-li₂-il-su-nu* | `דרור … שׂם`; the shaving: RB.19 `את בלוריתם גילח`; `שוללם` (RA.o8) | read N3 65–77 and N6 56′–62′ beside RB.16–23 |

### 17.5 Reserved and gated (`akkade_tools.py`, RESERVED_A, beside §13.4)
Never: `כבש` "conquer" (it would hide the slaying), `נחלה`, `גלות` / `הגלה`, `צדק`, `חסד`, `נגיד`, `שופט`, `נביא`, `בחר`, `תפילה`. Gated: `סוגר` SI.GAR; `צלם` DUL₃ / ALAM; `תבנית` *tamšīlu*; `שלל` NAM.RA; `זרע` NUMUN; `לוח` DUB; `מלאכה` *šipru*; `מרד` *nabalkutu*, *nakāru* (prefer `התנכר`).

### 17.6 Merged from the parts
**Part 1 (SR, 2026-12-25).** The table of strings and the names in `15-כתובות-סרגון-ובניו/project.md` ("Decisions", "Proposals") are accepted and bind parts 2 and 3. Above all: *mamman* / *manāma* … `איש אשר …`; *uḫḫurum* `יְאַחֵר` ★ (crime and punishment alike); *bêlum* `מָשַׁל` ★ / *bēlum* `בעל`; *kullum* `החזיק`; *paḫārum* `נאסף`; *šapākum* `שפך`, *birūtum* `גַּל`; *mitḫuṣum* `נאבק`; *abartum* `עֵבֶר` ★; *dekûm* `הֵעִיר` ★; *rakāsum* `קשר`, *kārum* `רציף`; *napālum* `חצב`; *inu* + noun `בעת`, + clause `כאשר`; *in* of a place left `מ־`; *a-na* alone after a verb in *-ma* `ו־` / `ול־`; the usurper: `איש אשר / את שם / … / יסלק, / ועל צלם / … / את שמו / ישׂים, / "צלמי," / יאמר –`; `אנליל, / בעל / הצלם הזה`; the oath `אני נשבע: / לא שקרים הם, / אך אמת`.
Coordinator's decisions: DU in the last curse is GUB `יעמוד`; SAG-GEŠ-RA before its object is a participle, `קוטל`.

**Part 2 (N6 N2 N3 N5, 2026-12-25).** The tables and proposals of `16-כתובות-נרם-סין-ובנו/project.md` are accepted and bind part 3. Above all: `יצא לצבא`; `בין / X / ו־ / Y … למלחמה / חיכה`; `מלחמה / שָׂמוּ (שניהם) / ונאחזו (זה בזה)`; `בדין / אִשְׁתַּר / אנוניתו`; `במלחמה / בGN / את הכישי / ניצח`; the lists `X, / מושל, ממונה / Y;`; `סך הכול n גברים / נכבדים / ו־ / n שבויים / במלחמה / אסר`, ŠUNIGIN ŠUNIGIN `סך כל הסכומים`; `שמע עליו`; `את כולם`; `במלאכת / אִשְׁתַּר`; the curse `כולם יחד / בִּמְאֵרָה / רעה / יָאוֹרוּ אותו!`, `אַל יחזיק! / יאחז! / יתנו לו! / יישרו!`, `בטין ימדוד!`; *redûm* `רדף אחריו`; *gullubum* `גילח`; *kašādum* `השיג`; *tamāʾum* `נשבע`; *lū* (assertive) `אכן`; *ṣerretum* `רסן`; *arratum* `מְאֵרָה`; *perʾum* `חוטר` / *šerʾum* `תלם`; *sakīkum* `טין`; *nakrum* (a man) `נוכרי`; *šanûm* `אחר`; *dunnum* `עוצמה` (2026-12-25).
Coordinator's decision: ŠU-DU₈-A of the king's own city or officers is `*החזיק*` (*kullum*), of enemies `אסר`.

**Part 3 (N9 N10 N13 N23 N25 N26, K2 K4 K5 K6, 2026-12-25).** *qiāšum* `נתן במתנה` beside *šarākum* `העניק` (both in N26); *šulputum* `החריב`; *râšum* `ריסק`; *nagbum* of a river `מקור`; *rīmum* `רְאֵם` [cognate]; *pušqum* `מֵצַר`; `אֵל` vocalized before a noun; *u₃* before *baʾūlāti* `ו(מלך) / נתיני`, after K4's Sumerian; *šū-ma* `הוא עצמו`. The names Manium (N13) / Manum (RB.35), and Rīd-Adad (N26, as written; MAD 3 p. 233 corrects the sign to *Rí-iš!-{d}IM*) / Rīš-Adad (RB.31).

**After the reviews (SR, N1; 2026-12-25).** *ištum-ma … -ni* "after" `*אחרי אשר*`; *garāšum* `התקדם` / *guāšum* `*מיהר*`; `מֵסֵב / חזה (לאחור)`; `אֲדוֹנֵי` "lords of", vocalized; *iš₁₁-ni-a-ma* `שָׁנוּ שניהם` also in N2.73. **In N3 `[אָבִי]`, `[שוללם]`, `[דרורם?]` are restorations in the legend's own words**: nothing may be built on them as "kept by the legend"; N2.19 `[אינם]` is a restored negation; the Euphrates (N6.168′) is filled "with them", the chiefs and captives just counted: no line says "the dead". After N2K: `בן זכר משלו / ו־ / שֵׁם משלו / אַל יתנו לו!` (N25, with *-su*; N3 and N5 have no suffix); after `אחרי אשר … ניצח,` the main clause opens `גם את`; K5's *in* NAM-NIR and "god" in N13.45′ are restored: no finding may stand on them.

**After the last reader (2026-12-25; the bare forms are traps in `akkade_tools.py`, MISHEARD).** Always vocalized: `יִנְסְחוּ`, `נָסַח` ("will draft"), `צַלְמִי` ("photograph!"), `צֶלֶם`, `גברים / הִפִּיל` ("the elephant"), `קָשַׁר`, `בְּנִשְׁקֵי`, `בְּסוּגַר`, `מְמוּנֵּי` ("financial"), `בּוֹרוֹת` ("ignorance"), `בְּתִגְרַת`, `עִירָם` ("naked"), `כּוֹנֵן`, `בְּטִין`; at its first place `המַרְטוּ`. Words: `אסיר` (never `אסורים`: "forbidden"), `תפוס` (never `אחוז`: "percent"), `הווזיר שלו`, `גַּל (עפר)`, `הערת הסופר` for a colophon (never `כתובת הסופר`: "the author's address").

## 18. 2026-12-25 harmonization (after Round 13)
2026-12-25 harmonization (after Round 13): by batch agent K (`../reports/round-13/harmonization-batch-K.md`), with the lead's rulings; one Hebrew per source word across the corpora. Changed lines:
- *rābiṣum* as an office `נציב` (was `רובץ`): RB.7, ST.13′; the demon, and the god or guardian so called, stays `רוֹבֵץ` [cognate]: CL SB.68, AN III (*rābiṣ kussî*), EN.15, 21.
- *šakkanakkum* `מצביא` (was `שַׂר`): RB.5. *dunnum* `עוצמה` (was `חוזק`, `עוז`): N3.27–31, RB.8 (one word: the legend quotes the title), ZL.i39, BZ.43.
- *ḫiāṭu* `חקר` (was `בחן`, which is *barû*'s): ET I.23.
- *u₃-luḫ-ḫa sud-sud* `המושיט את הַנֵּצֶר` (was `מושיט ומושיט`; a doubled *marû* stem is one Hebrew verb; as Nanše A 181): SHC A7.
- `הָאֵם` "the mother" vocalized where it opens a line (heard as "whether"): ZL.ii23, SHC B94, SHD 41, 43, SHX 146, UN 15, S.A5.

**2026-12-26 harmonization (after Round 14):** *ĝešnimbar* `דקל` (was `תמר`): EA 402 and its variant B, SHD 34, 56. *mi₂ zid … dug₄* of speech `בחיבה נאמנה` (was `טיפוח של אמת`; as SHD 358): UN 239. *purussû* `הכרעה` (was `גזרה`): the Cuthaean Legend SB.24. Kept: *men* `כתר` where *aga* does not stand beside it (EA 59, 90, 542; LC 207, 472); Lugalbanda and the Anzud Bird 393 already has `קִיגְטוּר` (`reports/round-14/harmonization-batch-S.md`).
