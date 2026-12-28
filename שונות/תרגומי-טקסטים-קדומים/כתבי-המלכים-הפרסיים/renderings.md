# Renderings – the writings of the Persian kings (`כתבי-המלכים-הפרסיים/`)

Fixed 2026-12-28 by the coordinator of Round 16 run 3, **before the first line**. The folder's first Old Persian. Binding for every text here, on top of `../translation-guidelines.md` (§5.2 the ★ rules, §6). Sections 3.1, 7, 8 and 10 are read by `persian_tools.py`; every other lemma stands in `hebrew.tsv` (lemma, its Hebrew, the stems that the line must show), which `verify` holds against each line.
Bound by: the Avestan corpus (`../האווסטה/renderings.md`), the cousin language: a cognate pair with one sense gets one Hebrew; the imperial Aramaic corpus (`../ארמית-מיב/renderings.md`) for the kings' names.

## 0. Echo control
These kings are the Bible's own (Ezra, Esther, Daniel, Isaiah 44–45). The shared names are [cognate]; so are the Persian loanwords in Hebrew (`דָּת`, `אֲחַשְׁדַּרְפָּן`, `אַפַּדְנוֹ`). Every shared idea is an [equivalent], a [divergence] or an [absent].
- **The danger is Isaiah 45 and Ezra 1:** "who made heaven and earth" of Ahuramazda. *dā-* is `שָׂם` (as the Avestan corpus renders *dā-* in Y 37.1), never `ברא`, `יצר`, `כונן`, `יסד`. The king is never `משיח`, never "chosen", nor does God "take his hand".
- The refrain `ϑātiy Dārayavauš xšāyaϑiya` is `אומר דריוש המלך:`, never `כה אמר`.
- **The literature's words stay out of lines, headings and introductions:** "Zoroastrian", "the magus' reform", "propaganda", "empire", "satrapy list". A note may name them as the literature's.
- What only the Elamite or the Babylonian version says stands in a note under its name (King and Thompson 1907, rank 4), not in the line.

## 1. Grammar mapping (Old Persian → Hebrew)
| Old Persian | Hebrew |
|---|---|
| imperfect (the narrative tense) | past; never vav-consecutive |
| present | present |
| subjunctive | future; in conditions `אם …` + future; with *hya* "whoever shall …" |
| optative (*biyā*, *ājamiyā*), imperative of the 3rd person (*pātuv*, *dadātuv*) | a wish: jussive, vocalized where the bare form is heard as another (`יְהִי`, `יִשְׁמֹר`) |
| *mā* + injunctive / optative | `אַל`, always vocalized, + future |
| "X is done by me" (*manā kartam*) | `נעשה בידי`: the passive stays, beside the active *akunavam* `עשיתי` |
| *hya*, *tya* as relative and as article | `אשר`; `ה־` where it is only an article (*kāra hya manā* "my army", *Gaumāta hya maguš* "Gaumāta the Magus") |
| the enclitics *=maiy, =taiy, =šaiy, =šām, =šim, =diš* | the suffix or `לי`, `לך`, `לו`, `להם`, `אותו`: always shown |
| *ava-* "that" beside a noun | `ההוא`; *ima-* `הזה`; *aita-* `זה`, `הזה` |
| *nāma* / *nāmā* "by name" | `שמו` / `שמה` after the name |
| the verb at the clause's end | Hebrew order, but what stands first for weight stays first (`את המלכות הוא תפס`) |

**The unit is the clause or a short sentence**, cut by us inside the paragraph (§) of the editions: `11.3` = § 11, the third unit; the lines of the rock stand in `base.tsv`. The rock's lines break inside words and carry no sense.

## 2. Transcription and marks
ϑ `ת`; x `ח`; h `ה`; š `שׁ`; s `ס`; ç `ס`; c `צ׳`; j `ג׳`; z `ז`; f `פ`; p `פּ`; b `בּ`; v `ו`; y `י`; short *a* unmarked, *ā* `ָא` inside a word where it helps; final *-a*, *-ā* `ה`; the nominative's *-š* of i- and u-stems falls (`דָאדַרְשִׁי`), except in Achaemenes and Teispes.
**The biblical form wins** where the Bible names the thing; then the folder's form (`וִישְׁטָסְפָּה` as the Gāthic king of the same name, `מִיתְרָה`); then this table. Lands without a biblical form are transcribed, and one footnote at DB 6 gives the familiar names.
**Marks.** `[ ]` whole Hebrew words whose Old Persian is wholly lost and restored; a word lost in part has none; never a bracket inside a word. `*…*` a disputed sense. `(…)` added. A word that nobody can read or explain: `…?`.

## 3. Names
### 3.1 The table (machine-read)
| Lemma | Hebrew | ★ | Note |
|---|---|---|---|
| Auramazdā | `אֲהוּרָמַזְדָּה` |  | one word in Old Persian; the Avesta's two words stay `אֲהוּרָה מַזְדָּה` |
| Dārayavauš | `דָּרְיָוֶשׁ` |  | [cognate] |
| Xšayāršā | `אֲחַשְׁוֵרוֹשׁ` |  | [cognate] |
| Artaxšaçā | `אַרְתַּחְשַׁשְׂתְּא` |  | [cognate]; the form of the Aramaic corpus |
| Kuruš | `כּוֹרֶשׁ` |  | [cognate] |
| Kambūjiya | `כַּנְבּוּזִי` |  | the form of the Elephantine papyri |
| Vištāspa | `וִישְׁטָסְפָּה` |  | Hystaspes |
| Aršāma | `אַרְשָׁם` |  | Arsames; the name of the satrap at Elephantine |
| Ariyāramna | `אֲרִיָארַמְנָה` |  |  |
| Cišpiš | `צִ׳ישְׁפִּישׁ` |  | Teispes |
| Haxāmaniš | `אֲחַמָנִישׁ` |  | Achaemenes |
| Haxāmanišiya | `אֲחַמָנִי` |  |  |
| Bardiya | `בַּרְדִיָה` |  | Smerdis |
| Gaumāta | `גַּאוּמָאתָה` |  |  |
| Āçina | `אָסִינָה` |  |  |
| Upadarma | `אוּפַּדַרְמָה` |  |  |
| Nadintabaira | `נַדִינְתַּבַּיְרָה` |  | Nidintu-Bēl |
| Ainaira | `אַיְנַיְרָה` |  |  |
| Nabukudracara | `נְבוּכַדְרֶאצַּר` |  | [cognate], the form of Jeremiah |
| Nabunaita | `נַבּוּנָאִיד` |  | Nabonidus |
| Martiya | `מַרְתִיָה` |  | the name is the word "man" |
| Cicixrāiš | `צִ׳יצִ׳יחְרִי` |  |  |
| Kuganakā | `כּוּגַנַכָּה` |  |  |
| Imaniš | `אִימַנִי` |  |  |
| Fravartiš | `פְרַוַרְתִּי` |  | Phraortes |
| Xšaϑrita | `חְשַׁתְרִיתָה` |  |  |
| Uvaxštra | `אוּוַחְשְׁתְרָה` |  | Cyaxares |
| Vidarna | `וִידַרְנָה` |  | Hydarnes |
| Māruš | `מָארוּ` |  |  |
| Kapada | `כַּמְפַּנְדָה` |  | the Elamite writes the nasals |
| Dādaršiš | `דָאדַרְשִׁי` |  | two men: an Armenian, a Persian |
| Zūzahya | `זוּזַהְיָה` |  |  |
| Tigra | `תִּיגְרָה` |  |  |
| Uyavā | `אוּיַוָה` |  |  |
| Vaumisa | `וַאוּמִיסָה` |  |  |
| Izalā | `אִיזַלָה` |  |  |
| Autiyāra | `אַאוּטִיָארָה` |  |  |
| Kunduruš | `כּוּנְדוּרוּ` |  |  |
| Ragā | `רַגָה` |  |  |
| Hagmatāna | `אַחְמְתָא` |  | Ecbatana [cognate], Ezra 6:2 |
| Ciçantaxma | `צִ׳יסַנְטַחְמָה` |  |  |
| Asagarta | `אֲסַגַרְתָּה` |  |  |
| Taxmaspāda | `תַּחְמַסְפָּאדָה` |  |  |
| Arbairā | `אַרְבֵּלָה` |  |  |
| Varkāna | `וַרְכָּאנָה` |  | Hyrcania |
| Višpauzātiš | `וִישְׁפַּאוּזָאתִי` |  |  |
| Patigrabanā | `פַּתִיגְרַבַּנָה` |  |  |
| Marguš | `מַרְגוּ` |  | Margiana |
| Frāda | `פְרָאדָה` |  |  |
| Vahyazdāta | `וַהְיַזְדָאתָה` |  |  |
| Tāravā | `תָּארַוָה` |  |  |
| Yautiyā | `יַאוּטִיָה` |  |  |
| Artavardiya | `אַרְתַוַרְדִיָה` |  |  |
| Raxā | `רַחָה` |  |  |
| Parga | `פַּרְגָה` |  |  |
| Paišiyāuvādā | `פַּיְשִׁיָאוּוָאדָה` |  |  |
| Arakadriš | `אַרַכַּדְרִי` |  |  |
| Uvādaicaya | `אוּוָאדַיְצַ׳יָה` |  |  |
| Vivāna | `וִיוָאנָה` |  |  |
| Harauvatiš | `הַרַאוּוַתִי` |  | Arachosia |
| Kāpišakāniš | `כָּאפִּישַׁכָּאנִי` |  |  |
| Gandutava | `גַנְדוּתַוָה` |  |  |
| Aršādā | `אַרְשָׁאדָה` |  |  |
| Arxa | `אַרְחָה` |  |  |
| Haldita | `חַלְדִיתָה` |  |  |
| Dubāla | `דוּבָּאלָה` |  |  |
| Vindafarnā | `וִינְדַפַרְנָה` |  | Intaphernes |
| Sikayauvatiš | `סִיכַּיַאוּוַתִי` |  |  |
| Nisāya | `נִיסָאיָה` |  |  |
| Zāzāna | `זָאזָאנָה` |  |  |
| Tigrā- | `חִדֶּקֶל` | ★ | [cognate] |
| Ufrātu- | `פְּרָת` |  | [cognate] |
| Vāyaspāra | `וָאיַסְפָּארָה` |  |  |
| Utāna | `אוּתָאנָה` |  | Otanes |
| Θuxra | `תוּחְרָה` |  |  |
| Gaubaruva | `גַּאוּבַּרוּוָה` |  | Gobryas |
| Marduniya | `מַרְדוּנִיָה` |  | Mardonius |
| Bagābigna | `בַּגָאבִּיגְנָה` |  |  |
| Bagabuxša | `בַּגַבּוּחְשָׁה` |  | Megabyzus |
| Dātuvahya | `דָאתוּוַהְיָה` |  |  |
| Ardumaniš | `אַרְדוּמַנִי` |  |  |
| Vahauka | `וַהַאוּכָּה` |  |  |
| Aϑamaita | `אֲתַמַיְתָה` |  |  |
| Skunxa | `סְכּוּנְחָה` |  |  |
| Aspacanā | `אַסְפַּצַ׳נָה` |  | Aspathines |
| Pātišuvariš | `פָּאתִישׁוּוַרִי` |  |  |
| Abirāduš | `אַבִּירָאדוּ` |  |  |
| Pirāva | `פִּירָאוָה` |  | the Nile |
| Labanāna | `לְבָנוֹן` |  | [cognate] |
| Çūšā | `שׁוּשָׁן` |  | [cognate] |
| Karmāna | `כַּרְמָאנָה` |  |  |
| Anahata | `אַנַהִיתָה` |  |  |
| Miϑra | `מִיתְרָה` | ★ |  |
| Anāmaka | `אַנָאמַכָּה` |  | 10th month (≈ Ṭebet) |
| Āçiyādiya | `אָסִיָאדִיָה` |  | 9th month |
| Viyaxna | `וִיַחְנָה` |  | 12th month |
| Garmapada | `גַרְמַפַּדָה` |  | 4th month |
| Θūravāhara | `תוּרַוָאהַרָה` |  | 2nd month |
| Θāigarciš | `תָאיְגַרְצִ׳י` |  | 3rd month |
| Adukanaiša | `אַדוּכַּנַיְשָׁה` |  | 1st month |
| Bāgayādiš | `בָּאגַיָאדִי` |  | 7th month |
| Varkazana | `וַרְכַּזַנָה` |  | 8th month |
| Pārsa | `פָּרַס` |  | [cognate]; a man of Persia `פָּרְסִי`, always vocalized |
| Ūvja | `עֵילָם` |  | the same land; the Persian name is another word |
| Bābiruš | `בָּבֶל` |  | [cognate] |
| Aϑurā | `אַשּׁוּר` |  | [cognate]; also the Aramaean lands west of the Euphrates |
| Arabāya | `עֲרָב` | ★ | [cognate] |
| Mudrāya | `מִצְרַיִם` |  | [cognate] |
| Sparda | `סְפַרְדָּה` | ★ | Sardis, Lydia; `סְפָרַד` of Obad 20 [cognate] in the note: bare, Spain |
| Yauna | `יָוָן` |  | [cognate] |
| Māda | `מָדַי` |  | [cognate]; a man `מָדִי` ★ |
| Armina | `אַרְמֶנְיָה` |  |  |
| Arminiya | `אַרְמֶנִי` |  |  |
| Katpatuka | `כַּתְפַּתוּכָּה` |  | Cappadocia |
| Parϑava | `פַּרְתַוָה` |  | Parthia |
| Zranka | `זְרַנְכָּה` |  | Drangiana |
| Haraiva | `הַרַיְוָה` |  | Areia (Herat) |
| Uvārazmiš | `חְוָארַזְמִי` |  | Chorasmia |
| Bāxtriš | `בָּאחְתְרִי` |  | Bactria |
| Suguda | `סוּגוּדָה` |  | Sogdiana |
| Gandāra | `גַנְדָארָה` |  |  |
| Saka | `סַכָּה` |  | the land; the people `סַכִּים` ★ |
| Θataguš | `תַתַגוּ` |  | Sattagydia |
| Maka | `מָאכָּה` |  | the people `מָאכִּים` |
| Hinduš | `הֹדּוּ` |  | [cognate] |
| Karkā | `קָארִים` | ★ | Carians |
| Kūša | `כּוּשׁ` |  | [cognate] |
| Putāyā | `פּוּט` |  | the people of Putāya, Libyans; `פּוּט` of Nah 3:9 |
| Dahā | `דָהִים` | ★ |  |
| Skudra | `סְכּוּדְרָה` |  | Thrace |
| Ākaufaciyā | `אָאכַּאוּפַצִ׳ים` |  | "mountain people" |

## 4. The words that carry the texts
| Old Persian | Hebrew | Why, and what it is not |
|---|---|---|
| *arta* / *artāvan* | `הסדר` / `נאמן הסדר` | Av. *aṣ̌a*, *aṣ̌auuan* bind. Never `צדק`, `צדיק` |
| *ariya* | `אַרְיָאִי` ★ | "Iranian", as these peoples call themselves; transcribed, because Hebrew `ארי` is a lion |
| *drauga*, *duruj-*, *draujana* | `השקר`, `שיקר`, `איש שקר` | Av. *druj* `שקר` binds. The Lie does things: with the article |
| *daiva* | `דַּיְוָה`, pl. `דַּיְוִים` ★ | **a split from Av. *daēuua* `אֵלִים`:** in Persian *baga* is the word for god, of Ahuramazda and of "the other gods that are", so *daiva* must be heard as another word. Never "demon" |
| *baga* | `אֵל`, `אֵלִים` ★ |  |
| *yad-*, *āyadana* | `זבח ל־`, `מקומות הזבח` | Av. *yaz-* `זבח ל־` binds |
| *dāta* | `דָּת` ★ | [cognate]: the Hebrew word is this Persian one. It means law, not faith: a footnote |
| *xšaça* | `מלכות` | Av. *xšaϑra* |
| *vašnā* A. | `ברצון` A. | *vas-* "to wish"; not "grace", `חסד`. The Elephantine copy says "in the shadow of" (note) |
| *fraša* | `מפואר` | Av. *fraša* |
| *xratu* | `תבונה` | Av. *xratu* |
| *brazmaniya* | `*בַּנֹּסַח*` | a crux; after Ved. *bráhman* `נוסח` "formulation" |
| *dahyu* / *būmi* | `ארץ` / `אדמה` | *būmi* as Ved. *bhū́mi*. A land and its people are one word |
| *kāra* | `חיל` when sent, led or beaten; `עם` when told, deceived, afraid or in revolt | one Persian word for the people under arms: a footnote. In doubt `עם` |
| *maϑišta* | `הגדול` | "the greatest": of Ahuramazda, of a general, of a rebel leader, of the heir. One word, so that it shows |
| *vazraka* | `גדול` (without comparison) |  |
| *bandaka* | `עבד` | |
| *anušiya* | `מלווה` | who goes with him; not `נאמן` (*artāvan*, *āgariya*) |
| *hamiçiya* | `מורד`; `נעשה מורד ב־` ("from me") | |
| *ud-pat-* | `התקומם` | |
| *jan-* / *ava-jan-* / *patiy-jan-* | `היכה` / `הרג` / `נלחם` | |
| *kar-* | `עשה` everywhere, of a battle too; "to put on the stake" `שָׂם` | |
| *grab-* / *dī-* / *yam-* mid. | `תפס` / `נטל` / `לקח אליו` | three verbs for taking the kingdom |
| *hu-barta- bar-* / *hu-frasta- fraϑ-* | `כיבד היטב` / `ייסר היטב` | figures of one root in Persian ("well borne I bore", "well asked I asked"): a footnote |
| *arīka* / *zūra* / *miϑa* / *gasta* / *duškarta* | `בוגד` / `עוול` / `לא־ישר` / `רע` / `מעשה רע` | five words, kept apart |
| *rāsta* / *arštā* | `ישר` / `יושר` | |
| *viϑ* / *taumā* | `בית` / `משפחה` | |
| *gāϑu* | `מקום`; `כיסא` when carried | |
| *patikara* | `דמות` | |
| *paruv zana-* | `מיני האנשים הרבים` | beside *vispa-zana-* `כל מיני האנשים` (R2) |
| *frataram* / *hacā aniyanā* / *fra-mā-* passive | `נַעֲלֶה` / `מפני אַחֵר` / `פֻּקַּד` | R2 |
| *dipi* / *handugā* | `כתובת` / `הודעה` | |
| *ni-stā-* / *framānā*, *framātar* | `ציווה` / `פקודה`, `מפקד` | |
| *avaϑā* / *pasāva* | `כך` / `אחר כך` | |
| *dauštar* / *jantar* | `אוהב` / `מַכֶּה` ★ | the blessing and the curse of §§ 60–67 |

## 7. Reserved words and traps (machine-read)
### 7.1 Reserved and gated (Hebrew | licence on the folded text and lemmas, or NEVER | why)
| Hebrew | Licence | Why |
|---|---|---|
| `ברא\|בורא\|נברא\|בריאה\|יצר\|יוצר\|יצירה\|כונן\|יסד` | NEVER | *dā-* = `שָׂם` |
| `אלוהים\|אלהים\|אלוהי` | NEVER | *baga* = `אֵל` |
| `משיח\|משיחו\|בחיר\|נבחר` | NEVER | Isa 45:1 |
| `בחר` | `avarnavata` | *var-* "to choose": only DSf 3.6, where the text says it |
| `צדיק\|צדיקים\|צדק\|צדקה` | NEVER | *arta* = `הסדר` |
| `ברית\|תורה\|מצווה\|מצוות\|חוק\|נביא\|קדוש\|קודש\|מקדש\|חסד\|חסדי` | NEVER | |
| `תועבה\|אליל\|אלילים\|שדים\|שד\|במות` | NEVER | the daivas: `דַּיְוִים` |
| `חטא\|חטאו\|פשע\|עוון` | NEVER | |
| `דת\|דתי\|דתות\|בדת` | `dat` | *dāta* |
| `סדר\|הסדר\|כסדר` | `arta` | |
| `שקר\|השקר\|שיקר\|שיקרו\|שקרים` | `dur[iu]j\|drau[gj]\|duruxt` | |
| `עבד\|עבדי\|עבדיי` | `bandak` | |
| `נבל\|רשע\|רשעים` | NEVER | |

### 7.2 Traps (bare Hebrew | when the licence text has | why)
| Bare | When | Why |
|---|---|---|
| `אל\|אלים` | `\bbag[aa]` | *baga*: `אֵל`, `אֵלִים` |
| `דת\|דתי\|הדת` | `dat` | `דָּת` |
| `פרסי\|הפרסי` | `pars` | `פָּרְסִי` ("my horseshoes") |
| `מדי\|המדי` | `mad` | `מָדַי` / `מָדִי` ("from … each", "uniforms") |
| `שם` | `\bad[aā]\b\|\badad` | `שָׂם` "set" beside `שָׁם` "there", `שֵׁם` "name" |
| `ערב` | `arabay` | |

### 7.3 Misheard bare words (every text; the readers add to it)
| Bare | Heard as |
|---|---|
| `אל` | "to" / `אֵל` / `אַל`: "to" may stay bare; the prohibition and the god never |
| `הכו` | "they struck": the command is `הַכּוּ` |
| `צאו` | |
| `מכה` | "a blow": `מַכֶּה` |
| `יראו` | "they will see" / "they feared": `יָרְאוּ` |
| `נעלה` | "we shall raise": `נַעֲלֶה` |
| `הודע` | "was made known" |
| `העמל` | "the toil" |
| `בשער` | "by my hair": `בַּשַּׁעַר` |
| `הסכים` | "agreed": `הסַכִּים` |
| `סכה` | "a pin": `סַכָּה` |
| `השבתי` | "I stopped": `הֵשַׁבְתִּי` |
| `הושבתי` | "I was seated": `הוֹשַׁבְתִּי` |
| `מתת` | from "die": `מַתָּת` |
| `ארצי` | "earthly": `אַרְצִי` |
| `הבא` | "bring!": `הַבָּא` |
| `בקרב` | "in the midst of": `בַּקְּרָב` |
| `טובת סוסים` | "for the good of horses": `טובת־סוסים` |
| `הדיווים` | "reports": `הדַּיְוִים` |
| `האפדנה` | unreadable bare |
| `שמי` | "my name" / "whoever": write otherwise |

## 8. Formulas (regex on the folded text → regex on the unvocalized Hebrew, no punctuation)
| F | Old Persian (folded) | Hebrew | Note |
|---|---|---|---|
| F1 | `thatiy darayavaus xsayathiya$` | `אומר דריוש המלך` | |
| F2 | `thatiy xsayarsa xsayathiya` | `אומר אחשורוש המלך` | |
| F3 | `vasna auramazda?ha` | `ברצון אהורמזדה` | |
| F4 | `auramazdamaiy upastam abara` | `אהורמזדה הביא לי עזרה` | |
| F5 | `avathasam hamaranam kartam` | `כך נעשה בידיהם הקרב` | the passive "done by them", as *manā kartam* `נעשה בידי` (R1) |
| F6 | `avatha hamaranam akuma` | `כך עשינו את הקרב` | |
| F7 | `raucabis thakata aha` | `[0-9]+ ימים תמו` | |
| F8 | `hamaranam cartanaiy` | `לעשות קרב` | |
| F9 | `manā? bandaka ` | `עבדי` | |
| F10 | `avamsam mathistam akunavam` | `אותו עשיתי לגדול שבהם` | |
| F11 | `hya mana naiy gaub` | `(אינו קורא\|לא יקרא) לעצמו שלי` | `לא יקרא` for the subjunctive *gaubātaiy* (R1) |
| F12 | `ajan vasiy` | `היכה [\s\S]*עד מאוד` | |
| F13 | `ajanam vasiy` | `היכיתי [\s\S]*עד מאוד` | |
| F14 | `uzmayapatiy` | `על עמודי? ההוקעה` | |
| F15 | `fratama (?:martiya )?anusiya ahanta` | `ראשי מלוויו` | |
| F16 | `hauv udapatata` | `הוא התקומם` | |
| F17 | `avatha adurujiya` | `כך שיקר` | |
| F18 | `avatha athanha` | `כך אמר` | |
| F19 | `baga vazraka auramazda` | `אל גדול אהורמזדה` | |
| F20 | `yatha mam kama` | `כרצוני` | |
| F21 | `mam auramazda patuv` | `אותי ישמו?ר אהורמזדה` | |

## 10. Self-test
| Label | Expect | Hebrew |
|---|---|---|
| DB 5.2 | ok | `ברצון אֲהוּרָמַזְדָּה אני מלך.` |
| DB 5.2 | err | `בחסד אֲהוּרָמַזְדָּה אני מלך.` |
| DB 5.2 | err | `ברצון אֲהוּרָמַזְדָּה אני צדיק ומלך.` |
| DB 34.2 | ok | `זה אשר נעשה בידי במָדַי.` |
| DB 34.2 | err | `זה אשר נעשה בידי במדי.` |
| DB 25.11 | err | `ברצון אֲהוּרָמַזְדָּה היכה החיל שלי את החיל המורד ההוא.` |
| DB 37.2 | err | `אחר כך [הארץ] נעשתה שלי.` |
| DB 54.3 | err | `היא עשתה אותן מורדות, אשר אלה שיקרו לעם.` |
