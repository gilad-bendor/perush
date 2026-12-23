# Renderings – the Avestan corpus (`האווסטה/`)

> Binding for every text of this corpus (guidelines §6.6). Fixed by the coordinator of Round 7 run 2 (2026-11-09)
> before the first line; the translators propose changes in their reports (merged into §11, numbered by part).
> **The cousin corpus binds:** the renderings of `../הוודה-והאווסטה/` (Vedic and the Vīdēvdād) hold for every word
> they already cover and for every Vedic cognate (guidelines §6.7, the cousin-language rule of 2026-11-02: one Hebrew
> for a cognate pair). Where this corpus needs a Hebrew the cousin corpus has not chosen yet, the choice is made here
> and listed in §12 for the lead (Round 7 run 1 translates the Rigveda's Book 7 at the same time).
> Checked by `avesta_tools.py verify` (names §3, gates §7, formulas §8; `gates` prints them; `selftest` runs §10).

## 1. The texts and the bases
| KEY | Text | Base | Labels |
|---|---|---|---|
| Y28 … Y34 | the Ahunavaitī Gāthā (7 hymns, 3-line stanzas, 7 + 9 syllables) | CAB, the XML's verse lines (`sources/CAB/old_avestan.tsv`) | Geldner's chapter.stanza + the line letter (`28.1a`) |
| Y43 … Y46 | the Uštavaitī (5-line stanzas, 4 + 7) | CAB | as above |
| Y47 … Y50 | the Spəṇtā.mainyu (4-line stanzas, 4 + 7) | CAB | as above |
| Y51 | the Vohu.xšaϑrā (3-line stanzas, 7 + 7) | CAB | as above |
| Y53 | the Vahištōišti (4-line stanzas, one of 5 lines; 7 + 5 // 7 + 5 + 7) | CAB | as above |
| YH | the Yasna Haptaŋhāiti, Y 35.2–41.6 (rhythmic prose; CAB's units = lines) | CAB | `35.2a` |
| PR | the four prayers: Ahuna Vairya (27.13), Ašəm Vohū (27.14), Yeŋ́hē hātąm (27.15c–e), Airiiə̄mā išiiō (54.1) | TITUS (Geldner's text, Humbach's lines) for 27.13–15; CAB for 54.1 | `27.13a`; 27.15 keeps TITUS's letters c–e (its a–b are the Young Avestan formula before the prayer) |

Dropped from the base by `convert` (and listed in `corpus.md`): the Middle Persian headings (`gāhān būn`), the rubrics
(`zōt ud rāspīg`), the liturgical repetitions (a stanza written out two to four times; YH's units written out again as
one), the Young Avestan preface Y 28.0 and the closing formulas after each hymn (`ahiiāsąm hāitīm yazamaide`).

## 2. Hebrew conventions
### 2.1 The line
- **One verse line = one Hebrew line** (YH: one CAB unit = one line). The Gāthic sentence often runs over two and three
  lines and its word order is free: keep each line's own words in it, even where the Hebrew sentence must then break
  mid-phrase; never move a word to another line.
- Keep the **caesura** where the Hebrew allows it (the Ahunavaitī line falls 4 + 3 // 4 + 5; mark nothing, just let the
  Hebrew fall in two).
- **Vocatives** stand between commas: `מַזְדָּה`, `אֲהוּרָה`. The Gāthic poet addresses Mazdā in the 2nd plural
  (`xšmā`, `vō` – "you", Mazdā with the Aməṣ̌a Spəṇtas) and in the 2nd singular (`ϑβā`, `tōi`): the Hebrew keeps the
  number (`אֶתְכֶם` / `אוֹתְךָ`), and the apparatus says who the plural is.
- **Particles:** `at̰` `וְ־` / `אָז` (narrative or emphatic: by sense; not translated where it only opens the stanza –
  the פירוק says so); `zī` `כִּי`; `nōit̰` `לֹא`; `mā` (prohibitive) `אַל`; `yaϑā … aϑā` `כְּשֵׁם שֶׁ… כָּךְ`; `hiiat̰`
  `כַּאֲשֶׁר` / `אֲשֶׁר` / `שֶׁ־` by sense; `kat̰` (question) `הַאִם` / `מָה`; `kuϑrā` `לְאָן`; `kaϑā` `אֵיךְ`;
  `-cā … -cā` `וְ־ … וְ־`; `vā … vā` `אוֹ … אוֹ`; `ā` (preverb or postposition) by sense; `ərəš` `נְכוֹנָה`.
- **Speech:** the Gāthās mark no quotation; the Hebrew opens a quoted speech with a colon where the sense requires it.

### 2.2 Avestan in the Hebrew apparatus
In the apparatus, Avestan words are written in Latin transliteration (CAB's spelling) in italics or backticks, never in
Hebrew letters (the names excepted). The פירוק gives for every word: the form, the lemma (CAB / Bartholomae), its
grammar (case, number; tense-aspect, mood, voice, person), and the Hebrew in parentheses and quotation marks:
`` `yāsā` – yāh- / yās- "ask" (pres. 1sg. subj.?) ("מְבַקֵּשׁ") ``. The lexmap reads exactly this format.

### 2.3 Transcription of names (for names not in §3)
The cousin corpus's Avestan rules (`../הוודה-והאווסטה/renderings.md` §2.3): ϑ `ת`, δ `ד`, γ `ג`, x `ח`, xᵛ `חְוּ`,
š / ṣ̌ / š́ `ש`, ž `ז`, ŋ / ŋ́ `נג`, β `ב`, f `פ`, z `ז`, c `צ׳`, j `ג׳`; final -a / -ā `־ָה`; ə / ə̄ by the nearest
vowel (usually `ֶ`). **Vocalize every name at its first occurrence in each file** (checked).

## 3. Names (binding; checked by script: where the source regex matches the folded line, the Hebrew must be in it)
The regex is matched on the **folded** source (`avesta_tools.py` `fold`: lower case, no diacritics, ϑ = th, ə = e,
ŋ = ng, š = s, x́ = x; spaces around words). Plurals and case forms: write the name as the table has it (a plural
needs `[היתר שם: …]` in the entry when the Hebrew cannot keep the singular string).

### 3.1 The table
| Source name | folded-source regex | Hebrew | ★ | note |
|---|---|---|---|---|
| Mazdā | ` mazd(?!aiiasn\|ayasn\|atha\|aangh\|angh\|azd)` | `מַזְדָּה` |  | "Wise (one)": the god's name, alone or with Ahura, in either order (the Gāthās prefer *mazdā ahura*, the YH *ahura mazdā*); the Hebrew keeps the source's order |
| Ahura | ` ahur(?!a?angh)` | `אֲהוּרָה` |  | "Lord" (= Vedic *ásura*, the cousin corpus's `אַסוּרָה` + note); the plural *ahurā̊ŋhō* "the Lords" is a common noun (`הָאֲהוּרִים`, §5) |
| Zaraϑuštra | ` zarathustr` | `זָרָתוּשְׁטְרָה` |  | (Vd 2's form) |
| Spitāma | ` spitam` | `סְפִּיתָמָה` |  | Zaraϑuštra's clan; *spitamā̊ŋhō* "the Spitāmas" (`[היתר שם]` for `הַסְּפִּיתָמִים`) |
| Vīštāspa | ` vistasp` | `וִישְׁטָסְפָּה` |  | the *kauui* who received the teaching |
| Frašaoštra | ` frasaostr` | `פְרַשָׁאוֹשְׁטְרָה` |  | of the Hvōgva clan |
| Jāmāspa | ` jamasp` | `גָ׳אמָאסְפָּה` |  | of the Hvōgva clan |
| Hvōgva | ` hvogv\| huuogv` | `הְווֹגְוָה` |  | the clan of Frašaoštra and Jāmāspa |
| Maidiiōi.māŋha | ` maidiioi ?m` | `מַיְדְיוֹי־מָאנְגְהָה` |  | Zaraϑuštra's cousin (Y 51.19) |
| Pourucistā | ` pourucist` | `פּוֹרוּצִ׳יסְטָה` |  | Zaraϑuštra's youngest daughter (Y 53.3) |
| Haēcat̰.aspa | ` haecat ?asp` | `הַאֵצַ׳ת־אַסְפָּה` |  | Zaraϑuštra's clan ancestor; *haēcat̰.aspānā* "of the H. line" |
| Yima | ` yim(?:a\|o\|ai\|ahe\|e\|asci\|ascit)\b` | `יִימָה` | ★ | (Vd 2's form; = Vedic Yama) Y 32.8 |
| Vīuuaŋhan | ` viuuangh` | `וִיוַנְגְהְוַנְט` |  | Yima's father (Vd 2: `בן וִיוַנְגְהְוַנְט`); = Vedic Vivasvant |
| Bəṇduua | ` bendu` | `בֶּנְדְוָה` |  | an opponent (Y 49.1–2) |
| Grəhma | ` grehm` | `גְּרֶהְמָה` |  | an opponent (Y 32.12–14) |
| Friiāna | ` (?<!vohu )friian(?!mah)` | `פְרִיָאנָה` |  | the Turanian clan that befriended the teaching (Y 46.12) |
| Tūra | ` tura(?:hiia)?\b` | `טוּרָה` |  | the Turanians (Y 46.12) |
| Airiiaman (the god) | ` airiiema ` | `אַאִירְיָמָן` |  | the god of the alliance in the prayer Y 54.1 (= Vedic Aryaman); the common noun *airiiaman* is `הַחֲבוּרָה` (§5.4) |
| Haoma | ` haom(?!anang\|anah)` | `הַאוֹמָה` | ★ | (13) the plant, its juice and its god (= Vedic Soma `סוֹמָה`: the same name); masculine, no article; unvocalized it reads "the nation"; *haomaiia*, *haomauuaitī* "of / with haoma" keep the name |
| Miϑra | ` mithr(?!o zii\|o druj)` | `מִיתְרָה` | ★ | (13) = Vedic Mitra (`מִיטְרָה`); the common noun *miϑra* "contract" stays `הסכם` (§11.4), as in *miϑrō.druj* |
| Sraoša (the god) | ` sraos(?:ahe\|em\|o)\b` | `סְרַאוֹשָׁה` |  | (13) "Hearkening": the *yazata* of Y 57. Where the word is the act itself (Y 56, 60.5, the Gāthic quotations, *səraoš-*) it is `הקשבה` (§11.1) with `[היתר שם: …]`; *sraošəm aṣ̌īm* is the god with his epithet *aṣ̌iia* |
| Rašnu | ` rasn` | `רַשְׁנוּ` | ★ | (13) the god of the straight judgement |
| Arštāt | ` arstat` | `אַרְשְׁתָּאת` |  | (13) "Uprightness" (fem.) |
| Vərəϑraγna | ` verethragn` | `וֶרֶתְרַגְנָה` |  | (13) the god "Victory", lit. "breaking of the resistance" (= *vr̥trahán*; the adjective *vərəϑrajan* is `הורג החוסם`, §11.3) |
| Apąm Napāt | ` (?:apam napa\|nafedro apam\|naptar)` | `נכד המים` |  | (13) = Vedic Apā́ṃ nápāt, translated there too; also *nafəδrō apąm* |
| Vaiiu | ` va(?:iiaos\|iio\|em)\b(?! asta)` | `וָיוּ` | ★ | (13) the god of the wind-space (Vedic Vāyu, there `הרוח`; here `רוח` is *mainiiu*'s and *vāta*'s, and both stand beside him) |
| Tištriia | ` tistri` | `תִּישְׁתְּרִיָה` |  | (13) Sirius, the rain star (Vedic Tiṣya) |
| Nairiiō.saŋha | ` nairiio s` | `קילוס־הגברים` |  | (13) the messenger fire (= Vedic Narāśáṃsa, `קילוס־הגברים` there) |
| Vouru.kaṣ̌a | ` vouru ?kas` | `ווֹרוּ־קַשָׁה` |  | (13) the sea "of wide bays" |
| Haraitī, Harā bərəzaitī | ` hara(?:ithi\|iti\|m berez\|iia)` | `הָרָא` |  | (13) the world mountain (write `הָרָא הגבוהה`) |
| Uši.darəna | ` usi ?daren` | `אוּשִׁי־דַרֶנָה` |  | (13) the mountain "that holds the dawns"; not *uši.darəϑra* "retention" |
| Raγa | ` raga\b` | `רַגָּה` |  | (13) Rages (Tob 1:14) |
| Āϑβiia | ` athb(?:iio\|iia)` | `אָאתְבְיָה` |  | (13) Y 9.7 (= Vedic Āptya) |
| Θraētaona | ` thraetaon` | `תְרַאֵתַאוֹנָה` |  | (13) the dragon-killer |
| Θrita | ` thrito` | `תְרִיתָה` |  | (13) (= Vedic Trita) |
| Uruuāxšaiia | ` uruuaxsaii` | `אוּרְוָאחְשַׁיָה` |  | (13) Y 9.10 |
| Kərəsāspa | ` keresasp` | `קֶרֶסָאסְפָּה` |  | (13) the hero with the club, Y 9.10–11 |
| Pourušaspa | ` pourusasp` | `פּוֹרוּשַׁסְפָּה` |  | (13) Zaraϑuštra's father |
| Dahāka | ` dahakem` | `דַהָאקָה` |  | (13) *aži dahāka* `הנחש דַהָאקָה` (`תנין` never) |
| Kərəsāni | ` keresani` | `קֶרֶסָאנִי` |  | (13) Y 9.24 (= Vedic Kr̥śānu) |
| Fraŋrasiian | ` frangrasiian` | `פְרַנְגְרַסְיַן` |  | (13) the Turanian king bound by Haoma, Y 11.7 |
| Gaiia marətan | ` gaiiehe? marath?\| marethno` | `גַּיָה מַרֶתַן` |  | (13) "Mortal Life", the first man |
| Isat̰.vāstra | ` isat ?vastr` | `אִיסַת־וָאסְתְרָה` |  | (13) Zaraϑuštra's son |
| Arəduuī | ` areduui` | `אַרֶדְוִי` |  | (13) the river goddess *arəduuī sūrā anāhitā*: `אַרֶדְוִי הכבירה, הלא־מוכתמת` (her two epithets translated; popularly "Anāhitā") |

### 3.2 Common nouns that are names elsewhere
The Aməṣ̌a Spəṇtas (Vohu Manah, Aša, Xšaϑra, Ārmaiti, Haurvatāt, Amərətāt) and Spəṇta Mainyu are **common nouns with
the article** (`הַסֵּדֶר`, `הַמַּחֲשָׁבָה הַטּוֹבָה` …), never transliterated: in the Gāthās they are at once Mazdā's
qualities and persons he speaks with, and the Hebrew keeps both by grammar (a vocative, a verb of speech, a gift) as the
source does. The apparatus calls them by their Avestan names. *kauui*, *karapan*, *usig* are titles of men (§5.4).

## 4. Grammar mapping (Old Avestan → Hebrew)
- **Present** → Hebrew present / participle; **aorist** (injunctive) → past or present by context – the Gāthic
  injunctive is timeless and the Hebrew may use the present; **perfect** → past (result); **imperfect** → past.
- **Subjunctive** → future (`אֶשְׁאַל`, `יִהְיֶה`) or purpose (`כְּדֵי שֶׁ־`); **optative** → wish (`יְהִי`, `הַלְוַאי`,
  `נָא`); **imperative** → imperative (vocalize where it could be read as a past: `עֲנֵה`); the Gāthic 1sg. subjunctive
  of resolve (*pərəsā* "let me ask") → `אֶשְׁאַל` / `אֲנִי שׁוֹאֵל` by the refrain's fixed form (F9).
- **Middle** → reflexive or "for oneself" only where it carries meaning (*vərəṇtē* "they choose for themselves"
  `בּוֹחֲרִים לָהֶם`).
- **Instrumental** of the Aməṣ̌a Spəṇtas (*aṣ̌ā*, *vohū manaŋhā*) → `בְּ־` ("with / through"): `בַּסֵּדֶר`,
  `בַּמַּחֲשָׁבָה הַטּוֹבָה` – one preposition for the whole corpus (the "comitative or instrumental" debate stays in
  the apparatus); **dative** → `לְ־`; **ablative** with *hacā* → `מִן` / `לְפִי` ("in accordance with": *aṣ̌āt̰ hacā*
  = `לְפִי הַסֵּדֶר`, F12); **genitive** → construct or `שֶׁל`; **locative** → `בְּ־`.
- **Dual** (*ubā ahū*, the two spirits *yə̄mā*) → `שְׁנֵי` / `שְׁתֵּי` + plural, or the Hebrew dual.

## 5. Key terms (one source lemma = one Hebrew word; tags in the apparatus)
### 5.0 Echo control in a corpus that met Israel late
The Gāthās (c. 1500–1000 BCE, eastern Iran) and the YH had no contact with Israel; the Persian empire's contact with
Judah (Cyrus, Isa 44–45; Ezra; Esther) came centuries later, through Young Avestan and Old Persian religion. Hence:
parallels are **shared motifs** (said so in words), and the apparatus may say where later Jewish ideas (two spirits,
judgement at death, a final renovation) have been compared with Iranian ones – as the scholars' comparison, never as a
source. The Hebrew of the lines must not manufacture them: the words of the Bible's and later Judaism's key ideas are
reserved (§7). **The one real lexical contact is the Persian loanword `דָּת`** (< Old Persian *dāta* = Avestan
*dāta* "law, what is established"), Esther and Ezra's word: it is kept for *dāta* and tagged [cognate].

### 5.1 The Aməṣ̌a Spəṇtas and the two spirits
| Source | Hebrew | Not | Why |
|---|---|---|---|
| *aša* / *aṣ̌a* | `סֵדֶר` (gated) | `צֶדֶק`, `אֱמֶת`, `יֹשֶׁר` | the cousin corpus: *r̥tá* = Av. *aša* `סֵדֶר` [cognate across Indo-Iranian]; "truth-order, the right course of things" |
| *aṣ̌a vahišta* | `הַסֵּדֶר הַטּוֹב בְּיוֹתֵר` (F2) |  |  |
| *aṣ̌auuan* | `נֶאֱמַן הַסֵּדֶר` (pl. `נֶאֶמְנֵי הַסֵּדֶר`) | `צַדִּיק` | Vd 2 binds; "one who has Aša, truthful" |
| *druj* | `שֶׁקֶר` (gated) | `כָּזָב`, `רֶשַׁע` | "the Lie, deceit" (Vedic *druh*: §12); the opposite of *aša* |
| *drəguuaṇt* | `בַּעַל הַשֶּׁקֶר` (pl. `בַּעֲלֵי הַשֶּׁקֶר`) | `רָשָׁע` | "one who has the Lie" (the mirror of *aṣ̌auuan*) |
| *vohu manah* | `הַמַּחֲשָׁבָה הַטּוֹבָה` (F1) | `הַמַּחְשָׁבָה הַטּוֹבָה` (spelling) | *manah* = Vedic *mánas* `מַחֲשָׁבָה` (the cousin corpus); *vohu* `טוֹב` |
| *manah* (alone) | `מַחֲשָׁבָה` |  | (also *manahiia* "mental": `שֶׁבַּמַּחֲשָׁבָה`) |
| *aka manah*, *acišta manah* | `הַמַּחֲשָׁבָה הָרָעָה`, `הַמַּחֲשָׁבָה הָרָעָה בְּיוֹתֵר` |  | *aka* `רַע`, *acišta* `הָרַע בְּיוֹתֵר` |
| *xšaϑra* | `מַלְכוּת` | `שִׁלְטוֹן` | Vd 2 binds; *xšaϑra vairiia* (Y 51.1) `הַמַּלְכוּת הַנִּבְחֶרֶת` |
| *ārmaiti* | `מְסִירוּת` | `תֹּם`, `עֲנָוָה`, `אֱמוּנָה` | "right-mindedness, devotion" (*arə-* "fit" + *mati*); Vedic *arámati* (§12) |
| *hauruuatāt* | `שְׁלֵמוּת` |  | "wholeness, health" (Vedic *sarvátāt*: §12) |
| *amərətatāt* / *amərətāt* | `אַלְמָוֶת` |  | "deathlessness" (Vedic *amr̥tatvá*: §12); the מות gate licenses it |
| *mainiiu* | `רוּחַ` (gated) |  | the cousin corpus (Vd 2; Vedic *manyú* keeps `כַּעַס`: a recorded split) |
| *spəṇta* / *spə̄ništa* | `נָדִיב` / `הַנָּדִיב בְּיוֹתֵר` (gated) | the root קדש | Vd 2 binds (`הָרוּחַ הַנְּדִיבָה בְּיוֹתֵר`); "beneficent, life-giving, strong" |
| *spəṇta mainiiu* | `הָרוּחַ הַנְּדִיבָה` (F3) | `רוּחַ הַקֹּדֶשׁ` | Ps 51:13 / Isa 63:10 in the apparatus only |
| *aŋra* (mainiiu) | `מַזִּיק` / `הָרוּחַ הַמַּזִּיקָה` (F4) | `שָׂטָן` | Vd 2 binds |
| *yə̄mā* (Y 30.3) | `תְּאוֹמִים` |  | the two primal spirits are twins (Gen 25:24 is not a parallel: no tag) |
| *vahišta* / *vahiiah* | `הַטּוֹב בְּיוֹתֵר` / `טוֹב יוֹתֵר` (gated, as *vohu*) |  | the superlative of *vohu* (Vedic *vásiṣṭha*: the name of Book 7's poet clan – a note) |
| *vohu*, *vaŋhu* | `טוֹב` (gated) |  | the cousin corpus |
| *hu-* (prefix) | `טוֹב־` / an adjective by sense |  | *humata hūxta huuaršta* (F5) |

### 5.2 God, worship, the word
| Source | Hebrew | Not | Why |
|---|---|---|---|
| *daēuua* | `אֵל` / `אֵלִים` ★ (always vocalized) | `שֵׁד`, `שֵׁדִים`, `אֱלִילִים` | the cousin corpus: *devá* = `אֵל` – the same word that is "god" in India is the rejected god in the Gāthās; the Hebrew keeps that scandal visible (a note at its first occurrence per file) |
| *ahurā̊ŋhō* (pl.) | `הָאֲהוּרִים` |  | "the Lords" (Mazdā with his companions) |
| *yaz-* / *yasna* | `זָבַח` / `זֶבַח` (gated) | `עָבַד`, `פֻּלְחָן`, `סָגַד` | the cousin corpus: Vedic √*yaj* / *yajñá* = Av. *yaz-* / *yasna* `זבח` (Vd 2: *māzdaiiasni* `זוֹבְחֵי מַזְדָּה`); "worship (with offerings)": `זוֹבְחִים אָנוּ לַ־X` (*yazamaidē* + acc.) |
| *yesńiia* | `רָאוּי לַזֶּבַח` |  | as Vd 2's *yazata* `רְאוּיֵי־הַזֶּבַח` |
| *nəmah* | `קִידָה` | `הִשְׁתַּחֲוָיָה`, `תְּפִלָּה` | "homage, bowing" (√*nam* "bend"; Vedic *námas*: §12) |
| *stu-*, *staōta*, *stūt* | `שִׁבֵּחַ`, `שֶׁבַח`, `מְשַׁבֵּחַ` |  | *staōtar* `מְשַׁבֵּחַ` |
| *garah* | `שִׁיר` |  | "song of praise, welcome"; *garō dəmāna* `בֵּית הַשִּׁיר` (F7); = Vedic *gír* `שִׁיר` (2026-11-13 harmonization: was `שִׁירָה`, §12) |
| *vahma* | `תְּהִלָּה` |  | "praise, adoration" |
| *mąϑra* | `מַנְתְּרָה` (transliterated, vocalized at first occurrence) | `תּוֹרָה`, `לַחַשׁ` | "the formula of thought, the sacred utterance" (= Vedic *mántra*: §12); *mąϑran* `בַּעַל הַמַּנְתְּרָה` |
| *uxδa* | `אֲמִירָה` (pl. `אֲמִירוֹת`) | `מִלָּה` | "utterance" = Vedic *ukthá* `אֲמִירָה` (RV 7, RV 10.72.1c; 2026-11-13 harmonization: was `מִלָּה`, §12); *hizuuā.uxδa* `אֲמִירוֹת הַלָּשׁוֹן`, *ərəžuxδa* `יְשַׁר הָאֲמִירָה` |
| *vacah* | `דִּבּוּר` |  | *manah – vacah – š́iiaōϑna* `מַחֲשָׁבָה – דִּבּוּר – מַעֲשֶׂה` |
| *š́iiaōϑna* | `מַעֲשֶׂה` |  |  |
| *humata*, *hūxta*, *huuaršta* | `מַחֲשָׁבָה טוֹבָה`, `דִּבּוּר טוֹב`, `מַעֲשֶׂה טוֹב` (F5) |  | the triad |
| *ustānazasta* | `בְּיָדַיִם פְּרוּשׂוֹת` |  | Y 28.1, 50.8 (Exod 9:29, 1 Kgs 8:22: [equivalent], a shared gesture) |
| *zaotar*, *zaōϑra* | `מְנַסֵּךְ`, `נֶסֶךְ` |  | √*zu-* = Vedic √*hu* `נָסַךְ` (the cousin corpus) |
| *ratu* | `מַכְרִיעַ` (a person) / `הַכְרָעָה` (a decision) | `שׁוֹפֵט`, `רַב` | "judge, authoritative model; judgement" (Ahuna Vairya) |
| *ahu* (2) "lord" | `אָדוֹן` |  | the Ahuna Vairya's *ahū*; never the name Ahura |
| *xratu* | `תְּבוּנָה` |  | "will, intellect, resolve" (Vedic *krátu*: §12) |
| *cisti* | `בִּינָה` |  |  |
| *daēnā* | `הַשְׁקָפָה` | `דָּת` (reserved for *dāta*) | "vision, inner view, conscience, the self that sees" (√*dī* "see"); Vd 2 too since the 2026-11-13 harmonization (Young Avestan "religion", said in Vd 2.1's note; §12) |
| *dāta* | `דָּת` [cognate] (gated, always vocalized) |  | "law, what is established": the source of the Hebrew loan (Esth 1:8, 13; Ezra 7:12) |
| *sə̄ṇgha* | `הוֹרָאָה` | `תּוֹרָה` | "pronouncement, teaching" |
| *sāsnā* | `לִמּוּד` |  | "instruction" |
| *dā-* (Vedic *dhā*, "set, establish, create") | `שָׂם` / `הֶעֱמִיד` | the root ברא, the root יצר | *dātar* = `מַעֲמִיד` (the cousin corpus, 2026-11-02) |
| *dā-* (Vedic *dā*, "give") | `נָתַן` |  | the two roots are homonyms in Avestan: tell them apart in the פירוק |
| *taš-*, *tašan* | `חִשֵּׁל`, `מְחַשֵּׁל` | `יָצַר` | = Vedic √*takṣ* `חִשֵּׁל` (the cousin corpus); *gə̄uš tašan* `מְחַשֵּׁל הַפָּרָה` |
| *var-* (choose), *vairiia* | `בָּחַר`, `נִבְחָר` |  | Y 30.2, 30.6; *ahū vairiiō* `אָדוֹן נִבְחָר` |
| *pərəs-* | `שָׁאַל` |  | F9 |
| *vaēd-* / *vīduuā̊* | `יָדַע` / `הַיּוֹדֵעַ` |  |  |

### 5.3 The world, the soul, the end
| Source | Hebrew | Not | Why |
|---|---|---|---|
| *ahu* (1) "existence" | `קִיּוּם` | `עוֹלָם`, `חַיִּים` | Vd 2 binds (Av. *ahu-* `הַקִּיּוּם`); *ubā ahū* `שְׁנֵי הַקִּיּוּמִים`; *ahu astuuaṇt* `הַקִּיּוּם בַּעַל הָעֲצָמוֹת` (F8); *ahu manahiia* `הַקִּיּוּם שֶׁבַּמַּחֲשָׁבָה` |
| *astuuaṇt* | `בַּעַל עֲצָמוֹת` |  | Vd 2 binds |
| *gaēϑā* | `בַּעֲלֵי הַחַיִּים` | the root יצר | Vd 2 binds |
| *gaiia*, *jiiātu* | `חַיִּים` (gated) |  |  |
| *uštāna* | `חִיּוּת` | `נִשְׁמַת חַיִּים` | "life-breath, vitality" (as Vedic *ásu* `חִיּוּת`) |
| *uruuan* | `נֶפֶשׁ` (gated) | `נְשָׁמָה` | "soul" |
| *gav-* | `פָּרָה` (gated) |  | "the cow" (Y 29); *gə̄uš uruuan* `נֶפֶשׁ הַפָּרָה`; Vd 2's collective `בָּקָר` stays for the herds |
| *pasu*, *staōra* | `צֹאן`, `בְּהֵמָה גַּסָּה` |  | Vd 2 binds |
| *vīra* | `גִּבּוֹר` |  | "men, warriors" (*pasu vīra* `צֹאן וְגִבּוֹרִים`; Vedic *vīrá* `גִּבּוֹר`: the cognate pair, settled 2026-11-13; was `אַנְשֵׁי חַיִל`) |
| *nar*, *nāirī* | `גֶּבֶר`, `אִשָּׁה` |  | the cousin corpus |
| *maš́iia* | `אָדָם` (gated) |  | Vd 2 binds |
| *zam* | `אֶרֶץ` |  | Vd 2 binds |
| *asman* | `שָׁמַיִם` |  |  |
| *āp*, *uruuarā* | `מַיִם`, `צְמָחִים` |  |  |
| *raōcah* | `אוֹר` (gated) |  | Y 44.5 (Gen 1:3–5, Isa 45:7: [equivalent] / shared motif) |
| *təmah* | `חֹשֶׁךְ` (gated) |  | the cousin corpus (*támas*) |
| *huuarə* / *xᵛarə* | `שֶׁמֶשׁ` |  |  |
| *ātar* | `אֵשׁ` (gated) |  | Mazdā's fire, the fire of the ordeal |
| *aiiah xšusta* | `מַתֶּכֶת מוּתֶּכֶת` |  | the molten metal of the ordeal (Y 51.9) |
| *mīžda* | `שָׂכָר` (gated) |  | Vedic *mīḍhá* (§12) |
| *cinuuat̰ pərətu* | `גֶּשֶׁר הַבּוֹרֵר` (F6) | `הַמַּבְדִּיל` (Gen 1) | "the bridge of the one who sorts" |
| *drūjō dəmāna* | `בֵּית הַשֶּׁקֶר` (F7b) | `שְׁאוֹל`, `גֵּיהִנֹּם` |  |
| *garō dəmāna* | `בֵּית הַשִּׁיר` (F7) | `גַּן עֵדֶן` | (2026-11-13: was `בֵּית הַשִּׁירָה`) |
| *urvaēsa* | `מִפְנֶה` | `קֵץ` | "the turning point" (of existence) |
| *fraša* (*fərašəm ahūm kar-*) | `מְפֹאָר` (`לַעֲשׂוֹת אֶת הַקִּיּוּם מְפֹאָר`) | `חָדָשׁ` | "brilliant, wonderful" (the later *frašō.kərəti*: a note) |
| *saōšiiaṇt* | `הָעָתִיד לְהוֹעִיל` (pl. `הָעֲתִידִים לְהוֹעִיל`) | `מוֹשִׁיעַ`, `מָשִׁיחַ`, `גּוֹאֵל` | "the one who will bring benefit" (*sū-* "benefit, strengthen") – a future participle; the later saviour is a note |
| *sauua* | `תּוֹעֶלֶת` |  |  |
| *uštā* | `רָצוֹן` / `כִּרְצוֹן` | `אַשְׁרֵי` (never) | "wish, at will" (Ašəm Vohū, Y 43.1): `אַשְׁרֵי` would make Ps 1:1 |
| *rafəδra* | `סַעַד` |  | "support, help" |
| *yauuā* / *vīspāi yauuē* | `עַד` / `לְכָל הָעִדָּן` | `לְעוֹלָם` | "duration; for all time" |
| *darəga* | `אָרֹךְ` |  | *darəgō.jīti* `אֹרֶךְ חַיִּים` |

### 5.4 People and the social world
| Source | Hebrew | Not | Why |
|---|---|---|---|
| *xᵛaētu* | `הַקְּרוֹבִים` |  | the family / clan |
| *vərəzəna* | `הַקְּהִלָּה` |  | the work community |
| *airiiaman* | `הַחֲבוּרָה` |  | the alliance of hospitality (Y 32.1, 33.3; the god of Y 54.1: §3.1) |
| *dax́iiu* | `מְחוֹז` |  | "land, people" |
| *nmāna*, *dəmāna* | `בַּיִת` |  |  |
| *kauui* (pl. *kauuaiiō*, *kəuuīnō*) | `קַוִי` (pl. `קַוִיִּים`), vocalized at first occurrence | `מֶלֶךְ`, `מְשׁוֹרֵר` | the title of princes (hostile, and Vīštāspa); = Vedic *kaví* "poet-seer" (§12) |
| *karapan* | `כַּרַפַּן` (pl. `כַּרַפַּנִים`) |  | "mumbler": a priest of the old cult |
| *usig* | `אוּשִׁיג׳` (pl. `אוּשִׁיגִ׳ים`) |  | a priestly class (Vedic *uśíj*) |
| *drigu* | `עָנִי` | `אֶבְיוֹן` | "the poor (who follow the truth)" (Ahuna Vairya) |
| *vāstar*, *vāstriia*, *fšuiiaṇt* | `רוֹעֶה`, `רוֹעֶה`, `מְגַדֵּל צֹאן` |  | *vāstra* `מִרְעֶה` |
| *dūta* | `שָׁלִיחַ` | `מַלְאָךְ` |  |
| *xšnu-* | `רִצָּה` / `שִׂמַּח` by sense |  |  |
| *zaoša* | `חֵפֶץ` |  | the cousin corpus |

## 6. (no LXX layer)

## 7. Reserved and gated words, and traps (checked by `avesta_tools.py verify`; `gates` prints the regexes)
### 7.1 Never in a line
`אֱלֹהִים`; the roots ברא and יצר (Gen 1–2; Isa 45:7 stays in the apparatus); `תְּהוֹם`, `תֹּהוּ`, `בֹּהוּ`,
`רָקִיעַ`, `רֵאשִׁית`; the flood and sea-monster words; `שְׁאוֹל`, `גֵּיהִנֹּם`, `עֵדֶן`, `פַּרְדֵּס`; `מָשִׁיחַ`,
`מוֹשִׁיעַ`, `גּוֹאֵל`, `גְּאֻלָּה`; `תְּחִיָּה`; `שָׂטָן`; `מַלְאָךְ`; the roots קדש, צדק, רשע, ארר, ברך (with a
`[היתר שער]` for `בֶּרֶךְ` "knee"); `כָּבוֹד`; `קֵץ`; `עֹלָה`, `קָרְבָּן`, `מִזְבֵּחַ`, `נִיחוֹחַ`; `נְשָׁמָה`; `תּוֹרָה`;
`צֶלֶם`, `דְּמוּת`; the root שבת; `נָח`; `עוֹלָם`; `אַשְׁרֵי`; `מִשְׁכָּן`; `חֶסֶד`.

### 7.2 Only for their source counterpart
`רוּחַ` (*mainiiu*, the wind), `חֹשֶׁךְ` (*təmah*), `אוֹר` (*raōcah* and its kin), `זֶרַע` (*taoxman*, *ciϑra*),
`טוֹב` (*vohu*, *vahiiah*, *vahišta*, *hu-*), `אֱמֶת` (*haiϑiia*), `שֶׁקֶר` (*druj*), `סֵדֶר` (*aša*), `נָדִיב`
(*spəṇta*), `גֶּשֶׁר` (*pərətu*), `דָּת` (*dāta*), the root זבח (*yaz-*, *yasna*, *yesńiia*), `נֶפֶשׁ` (*uruuan*),
`אֵשׁ` (*ātar*), `שָׂכָר` (*mīžda*), `פָּרָה` / `בָּקָר` (*gav* and the cattle words), `חַי` / `חַיִּים` (*jiiā-*,
*gaiia*, *uštāna*, *gaēϑā*), the root מות (*mar-*, *amərətāt*).

### 7.3 Always vocalized (traps)
`אֵל` / `אֵלִים` (*daēuua*: "to", "these"), `יִימָה` (Yima), `דָּת`, and `עַד` where it renders *yauua* and could be
read as the preposition; `רֵעַ` (*friia*: unvocalized "bad"); `אִשְּׁךָ` ("your fire": unvocalized "testicle").

## 8. Formulas (fixed; checked by script: | F | folded-source regex | Hebrew regex | lines |)
The Hebrew regex is matched on the bracket-free, unvocalized, punctuation-free line.

| F | folded-source regex | Hebrew regex | lines |
|---|---|---|---|
| F1 | `\b(?:vohu\|vangheus\|vanheus)\b (?:manangha\|manangho\|mano\|manah\|manahi\|manangham)\b` | `מחשבה הטובה` | *vohu manah* adjacent (any case): `הַמַּחֲשָׁבָה הַטּוֹבָה` with its prepositions |
| F2 | `\bas(?:a\|em\|ahe\|ahiia\|at\|ai\|aat\|ahe\|ai)\b (?:vahist(?!\w*ca\b)\w*)` | `סדר הטוב ביותר` | *aṣ̌a vahišta* adjacent |
| F3 | `\bspent\w* mainii\w*\|\bmainii\w* spent\w*` | `רוח\S* \S*נדיב` | *spəṇta mainiiu* adjacent |
| F4 | `\bangr\w* mainii\w*\|\bmainii\w* angr\w*` | `רוח\S* \S*מזיק` | *aŋra mainiiu* adjacent |
| F5 | `\bhumata\w* \S* ?huxta\w*` | `מחשב\S* \S*טוב\S* \S*דיבור\S* \S*טוב` | the triad *humata hūxta huuaršta* |
| F6 | `\bcinuuat\w* \S*pere\w*\|\bpere\w* cinuuat` | `גשר\S* הבורר` | *cinuuat̰ pərətu* |
| F7 | `\bgaro demana\w*\|\bdemana\w* garo` | `בית השיר(?![א-ת])` | *garō dəmāna* (`בית השיר` since 2026-11-13) |
| F7b | `\bdrujo demana\w*` | `בית השקר` | *drūjō dəmāna* |
| F8 | `\bahu\w* astuuat\w*\|\bastuuat\w* \S* ?ahu` | `קיומ?\S*(?: \S+){0,3} בעלי? העצמות` | *ahu astuuaṇt* |
| F9 | `\btat thba peresa eres moi vaoca ahura\b` | `זאת אני שואל אותך אמור לי נכונה אהורה` | the refrain of Y 44.1–19 (`זֹאת אֲנִי שׁוֹאֵל אוֹתְךָ – אֱמוֹר לִי נְכוֹנָה, אֲהוּרָה:`) |
| F10 | `\bahmai yahmai usta kahmaicit\b` | `לו לכל מי ש` | Y 43.1a (the Uštavaitī's name line): `כרצון לו – לכל מי ש(הוא) – כרצון לכל אחד!` |
| F12 | `\basat haca\b` | `לפי הסדר` | *aṣ̌āt̰ hacā* "in accordance with Aša" |

**The Young Avestan Yasna (13; Round 10 run 7)** – "(…)" in the Hebrew is allowed anywhere; the regex sees neither brackets nor punctuation.

| F | folded-source regex | Hebrew regex | lines |
|---|---|---|---|
| F20 | `\bfrauuarane mazdaiiasno zarathustris vidaeuuo ahura tkaeso\b` | `אבחר לי להיות זובח מזדה איש זרתושטרה שכנגד האלים בעל פסיקת אהורה` | the profession: `אבחר לי (להיות) זובח מַזְדָּה, איש זָרָתוּשְׁטְרָה, שכנגד האֵלִים, בעל פסיקת אֲהוּרָה,` |
| F21 | `\byasnaica vahmaica xsnaothraica frasastaiiaeca\b` | `לזבח ולתהילה לריצוי ולפרסום` | the dedication (≈ 80 times): `לזבח ולתהילה, לריצוי ולפרסום` |
| F22 | `\basa(?:one\|uuanem) asahe (?:rathbe\|ratum)\b` | `נאמ[ןנ]\S* הסדר \S*מכריע\S* הסדר` | *aṣ̌auuan- aṣ̌ahe ratu-*: `נאמן הסדר, מכריע הסדר` (the hours are feminine: `נאמנת הסדר, מכריעת הסדר`) |
| F23 | `\bniuuaedaiiemi hankaraiiemi\b` | `אני מגיש ומשלים` | Y 1: `אני מגיש ומשלים (את הטקס) ל־…` |
| F24 | `\baiiese yesti\b` | `אני מזמין לזבח` | Y 2 (accusative): `את X אני מזמין לזבח`; Y 3.5 ff., 22 (dative / genitive): `(אותם) אני מזמין לזבח – ל־X` |
| F25 | `\baat dis auuaedaiiamahi\b` | `ואז אותם אנו מגישים` | Y 4, 24: `ואז אותם אנו מגישים ל־…` |
| F26 | `\basaiia dadami\b` | `כסדר אני נותן` | Y 7, 66 (*aṣ̌aiia* "in due order" `כסדר`); before the list of receivers `כסדר אני נותן (אותם) ל־X` |
| F27 | `\basaunam vanguhis sura spenta frauuasaiio\b` | `פרוו?שיות הטובות הכבירות הנדיבות של נאמני הסדר` | with its preposition |
| F28 | `\bamesa spenta huxsathra hudangho\b` | `בני האלמוות הנדיבים טובי המלכות טובי הנתינה` |  |
| F29 | `\bvouru gaoiiao` | `בעלת? המרעים הרחבים` | Miϑra |
| F30 | `\bhazangr\w gaos\w* baeuuare casm` | `בעלת? אלף האוזניים ורבבת העיניים` | Miϑra |
| F31 | `\baoxto naman` | `הנקר\S* בשמו` | *aoxtō.nāman yazata* `הראוי לזבח הנקרא בשמו` |
| F32 | `\byoi henti asahe ratauuo\b` | `שהם מכריעי הסדר` |  |
| F33 | `\bmazdo frasasta zarathustro fraoxta\b` | `שהורה מזדה והכריז זרתושטרה` |  |
| F34 | `\bhamistaiiaeca nizberetaiiaeca\b` | `להפלה ולסילוק` | Y 61, 72: `להפלה ולסילוק של …` |
| F35 | `\braeuua\w* xvarenanguha` | `העשיר\S* \S*בעלת? הזוהר` | Mazdā, Tištriia |
| F36 | `\basem vohu$\|^asem vohu ` | `הסדר טוב` | the Ašəm Vohū quoted: `"הסדר טוב…" (שלוש פעמים).` (the number as the edition's) |
| F37 | `\byatha ahu vairiio\b` | `כשם ש\S*(?: \S+)? ?אדון נבחר` | the Ahuna Vairiia quoted: `"כשם ש(הוא) אדון נבחר…" (פעמיים).` |
| F38 | `\bratus asatcit haca\b` | `(?:כך )?\S*(?: \S+)? ?מכריע לפי הסדר עצמו` | `"כך (הוא) מכריע לפי הסדר עצמו…"` |
| F39 | `\bzaota fra me mrute\b` | `אומר לי \S*(?: \S+)? ?המנסך` | `"כשם ש(הוא) אדון נבחר" – אומר לי המנסך.` / with *yō*: `… – אומר לי מי שהוא המנסך.` |
| F40 | `\bfra asauua viduua mraotu\b` | `יאמר היודע נאמן הסדר` | `"כך (הוא) מכריע לפי הסדר עצמו" – יאמר היודע, נאמן הסדר.` |
| F41 | `\byenghe hatam\b(?!ca)` | `מן הקיימים` | the Yeŋ́hē hātąm quoted: `"(זה) מן הקיימים, אשר אז, בזבח…"` + `"… להם ולהן זובחים אנו."` where the edition prints it |
| F42 | `\baiiaranamca asniianamca mahiianamca yairiianamca saredanamca\b` | `של הימים ושל עיתות היום ושל החודשים ושל העונות ושל השנים` | *ratu*s of the days, the hours, the months, the seasons, the years |
| F43 | `\bhaom\w* asauua duraos` | `נאמן הסדר מרחיק הכיליון` | `הַאוֹמָה נאמן הסדר, מרחיק הכיליון` |
| F44 | `\bspentahe mainiieus damanam\b` | `ישויות הרוח הנדיבה` | *dāman* `ישות` |
| F45 | `\bdaen\w* vangu?h\w* mazdaiiasn` | `השקפה הטובה של זובחי מזדה` |  |
| F46 | `\bhauruua\w* ameret` | `שלמות \S*אלמוות` |  |

## 9. Repeated lines
The Gāthās repeat lines and half-lines across hymns (`data` lists every identical or near-identical line with its
Hebrew): the later copy copies the first copy's Hebrew byte for byte and changes exactly what the Avestan changes.
YH 35.2 = 41.7 (the latter is outside the scope).

## 10. Self-test lines (`avesta_tools.py selftest`: | KEY label | expect | Hebrew |)
| KEY label | expect | Hebrew |
|---|---|---|
| Y28 28.1a | ok | אֶת זֹאת אֲנִי מְבַקֵּשׁ בְּקִידָה, בְּיָדַיִם פְּרוּשׂוֹת, אֶת סַעֲדָהּ |
| Y28 28.1a | err | אֶת זֹאת אֲנִי מְבַקֵּשׁ בִּתְפִלָּה, וְהָרוּחַ הַקְּדוֹשָׁה |
| Y28 28.2a | ok | אֲנִי, הַבָּא אֲלֵיכֶם, מַזְדָּה אֲהוּרָה, בַּמַּחֲשָׁבָה הַטּוֹבָה |
| Y28 28.2a | err | אֲנִי, הַבָּא אֲלֵיכֶם, מַזְדָּה אֲהוּרָה, בְּטוֹב הַלֵּב |
| PR 27.14a | ok | הַסֵּדֶר טוֹב, הַטּוֹב בְּיוֹתֵר הוּא |
| PR 27.14b | err | אַשְׁרֵי, אַשְׁרֵי לוֹ |
| Y28 28.1b | err | שֶׁל הָרוּחַ, מַזְדָּה, הָרִאשׁוֹנָה – הַנְּדִיבָה, בְּצֶדֶק – כָּל הַמַּעֲשִׂים |

## 11. Merged from the translators (numbered by part; the coordinator)
### 11.1 PR, Y 28–30 (T1, part 1; merged 2026-11-09)
- **Fixed strings:** Ahuna Vairya *ahū vairiiō* `אדון נבחר`, *ratuš* `מכריע`, *aṣ̌āt̰cīt̰ hacā* `לפי הסדר עצמו`
  (Y 29.6b copies: `לא נמצא אדון אחד, וגם לא מכריע לפי הסדר עצמו`); the Ašəm Vohū `הסדר טוב, הטוב ביותר הוא; /
  כרצון הוא, כרצון – לו, / אשר לסדר הטוב ביותר – סדר.`; imperatives vocalized.
- **New rows (accepted):** *aṣ̌i* `גְּמוּל` (apart from *mīžda* `שָׂכָר`); *hant-* / *hātąm* `הַקַּיָּמִים` (the root
  of *ahu* `קיום`); *rafnah* `עֶזְרָה`, *auuah* `סִיּוּעַ` (*rafəδra* keeps `סַעַד`); *ϑβars-* / *ϑβōrəštar* `חָצַב` /
  `הַחוֹצֵב` (*taš-* keeps `חִשֵּׁל`: Y 29.1a `למי חצבתם אותי? מי חישל אותי?`); *vi-ci-* `הִבְחִין`, *vīciϑa*
  `הַבְחָנָה`, *vīcira* `מַבְחִין` (*var-* keeps `בָּחַר`); *kāma* `חֵשֶׁק` (the cousin corpus); *vid-* "find" `מָצָא`;
  *iš́iia* `נִכְסָף`; *aēšma* `זַעַם`; *xrafstra* `טורף`; *sraōša* `הַקְשָׁבָה`; *frī-* `פִּיֵּס`; *xšnu-* `רִצָּה`;
  *āiiapta* `הֶשֵּׂג`, *āpana* `הַשָּׂגָה`; *uruuāta* `תַּקָּנָה`; *xšā-* `מָלַךְ`; *mə̄ṇ … dā-* `שָׂם על לב`;
  *ā.dəbaōman* `תעתוע`; *maga* `שותפות?`; *ādāna* `פרעון`; *kaēnā* `נקמה`; *hudāh* / *duždāh* `טובי־הנתינה` /
  `רעי־הנתינה`; *pərəs-* middle `נועץ` (Vd 2).
- **Settled by the coordinator:** *tanū* `גּוּף` (the cousin corpus's Vedic *tanū́*: the cognate keeps it); *kəhrp*
  `צוּרָה` (the gate note corrected). *srauuah* split by sense (`הדברים` 28.10c "words" / `בשם הטוב` 30.10c "fame"),
  recorded. *fraša* stays `מפואר` (CAB's "lush" in the apparatus). *ahura* as a title (Y 29.2c) `אֲהוּרָה` + note.
- **Tool fixes after part 1:** the Ahura trap removed (the name check vocalizes the first occurrence); the `שקר` gate
  licensed by *drəgu-*; the `רוח` gate by *mańiuu-*; the Mazdā regex skips *mazdāϑā*; F1 reads the folded
  *vaŋhə̄uš* (`vangheus`); F8 allows the dual and words between; formulas are matched without stripping the regex.


### 11.2 Y 31–34 (T1, part 2; merged 2026-11-09)
- **New rows (accepted):** *dāmi* `מְכוֹנֵן` (apart from *dātar* `מַעֲמִיד`); *ərəši* `חוֹזֶה` (the cousin corpus's
  *ŕ̥ṣi*); *zrazdā* `בעל אמונה` (cognate of Vedic *śraddhā́* `אמונה`); *dāta* `הַדָּתוֹת` [cognate] (Esth 1:13, Ezra
  7:12), its homographs *dātā* "give!" / "given" told apart; *miϑah* / *miϑahuuacah* `כוזב` / `בעל הדיבור הכוזב`;
  *ərəzu* / *razišta* `ישר` / `הישר ביותר`; *mərəd-* `שיבש`; *dab-* `רימה`; *van-* `הביס` (*zā-* `ניצח`, *tar-* `גבר
  על`); *vaxš-* `צמח` / `הצמיח`; *frād-* `קידם` (*frādat̰.gaēϑa* `המקדם את בעלי החיים`); *fradaxš-* / *fradaxštar*
  `הורה` / `מורה`; *ϑrā-* `הגן`; *sā-* `חתך`; *pā-* `שמר`; *maraka* `כליה`; *xᵛarəϑa* `מזון`; *rāiti* `מתת`;
  *dāϑra* `מתנה`; *draōnah* `חלק`; *asti* `אורח`; *uruuaϑa* `ידיד`; *arədra* `דבק`; *tarōmaiti* `בוז`; *asrušti*
  `אי־ההקשבה`; *frasā* `שאלה`; *ham.paršti* `היוועצות`; *daxšta* `אות`; *miiazda* `סעודת הזבח`; *būmī* `אֲדָמָה`;
  *šōiϑra* `יישוב`; *vīs* `שבט`; *huxratu* / *hudānu* / *hucisti* `טוב התבונה` / `טוב השכל` / `טוב הבינה`; *maṇtu*
  `יועץ`; *dūti* `שליחות`; *maēϑā* always uncertain (`*רעועה*`).
- **Recorded splits (by sense):** *hazah* `אלימות` (29.1b) / `עוצמה` (33.12c); *ciϑra* "evident" `גלוי` / "seed"
  `זרע`; *aṣ̌i* "eye" (32.10b) is a homonym of *aṣ̌i* `גמול`; *vaēda* `מוצא` / `ממצא`; *xᵛīti* `הצלחה` / *fradaϑa*
  `לקדם`.
- **Tool fix after part 2:** the `טוב` gate licensed by *vax́ii-* (the comparative).

### 11.3 Y 43–44 (T1, part 3a; merged 2026-11-09)
- **Fixed strings:** F10 Y 43.1a `כרצון לו – לכל מי ש(הוא) – כרצון לכל אחד!` (Y 44.16e echoes it); F9 written plene
  `אֱמוֹר` (the vocalized `אֱמֹר` strips to `אמר`); the Y 43 refrain (43.5/7/9/11/13/15) `נדיב חשבתי אותך, מַזְדָּה
  אֲהוּרָה,` / `כאשר בא אליי במחשבה הטובה,`.
- **New rows (accepted):** *dāmi* "founding" `הכינון` (the agent noun keeps `מכונן`); *vərəϑrəm.jan* `הורג החוסם`
  (the cousin corpus's *vr̥tra* `החוסם`); *huuāpah* `אומן טוב`; *nabah* `שחקים`; *vāta* `רוח` (the wind);
  *xᵛafna* `שינה` (30.3a "dreams": a split by sense); *taxma* `אַמִּיץ` (2026-11-13; was `גיבור`, which went to *vīra*); *friia* `רע`; *uzəma* `מוקיר`; *ząϑa*
  `הולדה`; *irixta* `אחרית`; *spāda* `צבא`; *vananā* `ניצחון`; *zrazdāiti* `אמונה`; *tušnā.maiti* `ההרהור השקט`;
  *daxšāra* `אות`; *ādišti* `ציווי`; *āskəti* `קרבה`; *yaōš dā-* `טיהר`; *hātąm* fem. `הקיימות`.

### 11.4 Y 45–46 (T1, part 3b; merged 2026-11-09) and T1's hand-over
- **Key lines:** Y 45.2 copies Y 30's two spirits (`שתי הרוחות הראשונות`, *spaniiah* `הנדיבה יותר`); F7 first at
  45.8e; Y 46.1a `לאיזו ארץ אפנה? לאן אפנה ללכת?`; 46.2a–b `יודע אני מדוע אני חסר אונים, מַזְדָּה: / (כי) מעט צאן
  לי, וכי מעט אנשים לי.`; F6 at 46.10e, 46.11d; *daēnā* `השקפה` throughout.
- **New rows (accepted):** *parāhu* `הקיום שמעבר`; *gənā* `אשה` (as *nāirī*); *fšu* `צאן`; *uxšan* `שור?`; *miϑra*
  "contract" `הסכם` (`בְּרִית` avoided); *afšman* / *anafšman* `שורת שיר` / `שאינן שורות`; *dugədar* `בת`, *brātar*
  `אח`, *pitar* `אב`; *pāiiu* `שומר`; *sāstar* `מושל`; *spən* / *aspən* `השגשוג` / `הצרה`; *mimaγž-* `להאדיר`;
  *daṇgra* `נבון`; *ąsta* `שנאה`; *nam-* `פנה`; *guš-* `האזין` / *sru-* `שמע` (29.8a, 31.18a, 31.19a have `שמע` for
  *guš-*: to align at review); *ahūm.biš* `מרפא הקיום`; *aēnah* `עוולה`; *ąsa* `צד`; *rāna* `יריב`; *xᵛāϑra*
  `רווחה`; *marc-* `השמיד`; *fra-vac-* `הכריז`; *sąh-* `הודיע`; *fra-sāh-* `לימד`; *garz-* `התלונן`; *yuj-* `רתם`;
  *hac-* `הלך יחדיו`.
- **Tool fixes after part 3b:** the מות gate no longer reads `בהמות` as ב + המות; the Mazdā regex skips the verb
  *mazdā̊ŋhōdūm*.
- **T1's working habits (for later translators):** draft in a scratch file and merge under the untouched base lines;
  material in parentheses is gated too; the instrumental of Aša / Vohu Manah `ב־`; the *daēuua* note at the first
  occurrence per file; at every *saōšiiaṇt* and eschatological term the later Jewish comparison as the scholars'
  comparison; `אֲהוּרָה` may be vocalized everywhere; `לָעַד` vocalized.

### 11.5 Y 47–50 (T1, part 4; merged 2026-11-09)
- **Revisions of earlier lines:** *guš-* `האזין` (29.8a, 31.18a, 31.19a); CAB's run-together *yə̄gūšahuuā* /
  *yaϑāgūšahuuā* (29.7c, 39.4a, 44.2c, 49.6c, 53.5b, 53.6a): since 2026-12-23 read as Geldner's *ī*, a particle left untranslated;
  `הַאֲזֵן אתה` only at 49.7b (`../reports/round-10/run-7--avestan-control-check.md`);
  44.6c *dəbązaitī* `מבססת?` (*dəbązah* `ביסוס`).
- **Key lines:** Y 47.1 the Aməṣ̌a Spəṇtas all in the instrumental (`ב־`); 48.1b *ąsaš́utā* `…`; 48.9b copies 32.16b;
  50.8b `אבוא, מַזְדָּה, בידיים פרושות,` (28.1a, 28.2a).
- **New rows (accepted):** *t̰kaēša* `פוסק`; *aṇtarə.mrū-* `התנער מ־`; *haxman* `חברות`; *īžā* `רוויה` (Vedic
  *íḍā*); *pada* `רגל (שיר)`; *auruuaṇt* `סוס דהירה`; *ϑrātar* `מגן`; *raiϑi* `רכב?`; *gūzra* `נסתר`; *ušti* `רצון`;
  *yaōždā* `טיהור`; *mada* `משקה משכר`; *mūϑra* `לכלוך`; *fraēšta* `האהוב ביותר`; *frasasti* `פרסום`; *hunarətāt*
  `כשרון`; *ašiiah* `רע יותר`; *nanā* `נבדל`; *ākərəti* `השלמה`; *pərəϑa* `מעבר?`; *pərəϑu* `רחב`; *ugra* `חזק`;
  *aōša* `סוף`.
- **Tool fix after part 4:** F2 skips a *vahišt-* word with *-cā* (50.4b: it qualifies *manaŋhā*).

### 11.6 Y 51, Y 53 (T1, part 5; merged 2026-11-09)
- **Key lines:** 51.1 `המלכות הטובה, הנבחרת – החלק המביא את המרב,`; 51.9 the ordeal (`במתכת מותכת`; Mal 3:2 as a
  shared motif); 51.13b F6; 51.22 aligned with PR 27.15c–e (`אלה אשר היו ואשר ישנם`); Y 53 Pourucistā's marriage
  (53.3 `הִוָּעֲצִי עם תבונתך`, 53.4 `אבחר`); 53.9d closes on *driγu* `לעני` (the Ahuna Vairya's word).
- **New rows (accepted):** *bāga* `חלק`; *mərəždikā* `חמלה`; *xᵛarənah* `זוהר`; *hunu* `בן`; *vāza* `בהמת משא`;
  *zyam* `חורף` (Vd 2's *zima* `חורף`); *paiti* "husband" `בעל`; *kainī* `נערה`; *jəni* `אשה`; *pitu* `מזון`; *vad-*
  `הוביל`; *sāxᵛan* `עצה`; *pəšō.tanu* `שגופו חייב`; *jə̄nar* / *xrūnar* `הרג` / `שפך דם`; *mərəϑiiu* `מוות`;
  *vaŋhəuuī* / *hu.aŋhuuī* `הקיום הטוב`; *yezuuī* `הצעירה` (supports 31.8a *yezīm* "youngest"); *aṣ̌āunī* `נאמנת הסדר`.
- **Tool fix after part 5:** the Mazdā regex skips the verb *mązdazdūm*.

### 11.7 YH (T1, part 6; merged 2026-11-09)
- **Decisions:** *aməṣ̌a spəṇta* `בני האלמוות הנדיבים` (39.3b), *aməṣ̌a* `בן אלמוות`; *frauuaṣ̌i* `פְרַוַשִׁיּוֹת`
  (transliterated); *yazata* `הראוי לזבח`; *mąϑran* pl. `בעלי מַנְתְּרָה` (41.5a `משבחים שלך ובעלי מַנְתְּרָה`).
- **New rows (accepted):** *agəniiā* `שאין להרגן`; *parəṇdi* `שפע`; *gənā̊* `נשים`; *yaōšti* `טוהר?`; *frašti*
  `שאילה?`; *išūidiia-* `*מתחייבים*`; *jarətar* `מקלס`; *sairi* / *sarah* `חיבור`; *rap-* `תמך`; *aiδiiu* `שאינו
  מזיק`; *daitika* `חיות הבר`; *īžiia* `שופע`; *bəzuuaṇt* `איתן`; *humāiiu* `רב־התושייה`; *hudāstəma* `טוב־הנתינה
  ביותר`; *xᵛaētāt* `השתייכות`; *astəṇtāt* `גשמיות`; *aṣ̌acinah* `חושק בסדר`; *aṣ̌a.hac* `הדבק בסדר`; *xrap-*
  `מתגבש?`; *mazdąm kar-* `זְכוֹר`.
- **To align at review:** *rafnah* is `סעד` in YH but `עזרה` in the Gāthās (§11.1, where *rafəδra* has `סעד`): the
  Gāthās' `עזרה` stands.
- **Tool fixes after part 6:** the Friiāna regex skips the verb *friiąnmahī*; the `חי` gate licenses `חיות הבר`
  (*daitika*).

### 11.8 The independent review and the consistency pass (R1; merged 2026-11-09)
- **R1's fidelity pass:** 77 lines fixed (words moved back to their own lines; voice, person, tense and mood by the
  parse; brackets and doubt marks; one Hebrew for two lemmas: `זוהר` kept for *xᵛarənah* only – *sūc* `בבהירות`,
  *xᵛə̄nuuaṇt* `הקורן`, *diuuamna* `נוגה?`, *aēuru* `הבוהק?`; *hap-* `אוחז`; *humərəti* `בזיכרון הטוב`; *garah* /
  *vahma* `שירה` / `תהילה` in YH; *xšā-* `מלך`; *van-* `הביס` / *zā-* `ניצח` in YH; *rafnah* `עזרה` everywhere).
- **The coordinator's decisions, applied by R1 (about 60 lines):** *friia* `רֵעַ` always vocalized (a trap);
  *aōj-* `דיבר` (*vac-* `אמר`, *fra-vac-* `הכריז`); *ciš-* `הקצה`, *ci-* `ייעד` (by CAB's lemma; *fra-cit-* `סימן`);
  `השיג` only for *āp-* (*izd-* `השתוקק ל־`, *naš-* `הגיע אל`, *ā-dā-* `קיבל?`, *hū-* `המציא`, *kā-* `חשק`);
  *varəz-* `פעל` (*kar-* `עשה`; *rād-* `טרח`); *vaēn-* `הביט`, *spas-* `צפה`, *ā-xsā-* `התבונן` (R1's choice,
  accepted), *dars-* `ראה`, *saṇd-* "appear" `נראה` (the niphal of the same Hebrew root, kept: a recorded overlap);
  *zbā-* / *zū-* `קרא`; `מִשְׁכָּן` and `חֶסֶד` reserved (never) – `מָעוֹן`, *yāna* `חֵן`; *maēϑā* `*רעועה*`.
- **New gates:** `מִשְׁכָּן`, `חֶסֶד` (never); the *friia* trap (`רֵעַ` vocalized).

## 13. The Young Avestan Yasna (Round 10 run 7, 2026-12-22): fixed before the first line
**Scope and base.** Y 0–27, 42, 52, 55–72 and the frame lines (key FR); one key per chapter; projects 4–7. The base is
Peterson's transcription of Geldner 1886 (avesta.org, CC BY 4.0), decoded and divided by `ya_convert.py`; TITUS is the
control (`data` shows where it reads otherwise). *Table numbering: (13) marks this section's rows in §3.1 and §8.*

### 13.0 What is written out, what is pointed to
- **What Geldner prints is translated, every time**, however often it recurs: the recitation is the text. An identical
  source line gets the identical Hebrew (`prefill` copies it, with `פירוק: כמו <KEY> <label>`), and a line that differs
  in its case ending gets the same words with the other preposition.
- **What Geldner abbreviates ("…" in the base) is pointed to, not filled in**: the Hebrew has `…` at the same place, and
  the entry's `הערות` says what is recited there, with the labels (`הנוסח השלם: יסנה 1.8–9`).
- A number in the base, `(3)`, is how often the line is said: `(שלוש פעמים)`; `(rōz)`, `(māh)`: the priest puts in the
  day's and the month's name: `(ביום הזה:)`, `(בחודש הזה:)` before the noun. The speakers' rubrics (*zōt*, *rāspī*) are not in the
  base; the intro says who speaks where it matters.
- **Quotations of the Old Avestan** (Y 5 = 37; 13.4–6; 14–15; 18 = 47 + 51.7; 27; 63–64 = 50.7–11; 68; the prayers in Y 19–21)
  take the Hebrew of projects 1–3 **word for word** (`data` prints it). Their spelling differs a little (`xšaϑra` /
  `xṣ̌aϑra`), so take the lines from the list, not only the "identical" ones.

### 13.1 Grammar
- The Hebrew of `X yazamaide` (≈ 550 times) is **`ל־X אנו זובחים`** (`לאֲהוּרָה מַזְדָּה אנו זובחים`; never `את … זובחים`,
  which reads "slaughter"); only the lines quoted from Y 37 keep their `את`. *yazāi* `אזבח ל־`; *staomi* `אני משבח`,
  *zbaiiemi* `אני קורא ל־`, *ufiiemi* `אני שר ל־`; *jaiδiiemi* `אני מבקש ממך`; *āfrīnāmi* `אני מברך`; *āstuiiē* `אני
  מתחייב בשבח ל־` (translator 3 fixes it); *frā.stuiiē* `אני מכריז בשבח`.
- The gods' lists stand in one case per chapter (Y 1 dative-genitive, Y 2 / 6 / 16–17 accusative, Y 3 genitive after
  *xṣ̌nūmaine*): Hebrew `ל־` / `ל־` / `של`. **One Hebrew noun phrase per god or item, whatever the case.**
- Young Avestan syntax is loose (the "wrong" cases of the lists are normal): translate the sense, note the form.
- Imperfect and present injunctive in narrative (Y 9, 57) → past; the refrains' presents → present.

### 13.2 The lords of time (*ratu*) and the day
| Source | Hebrew | Why |
|---|---|---|
| *ratu* | `מכריע` | the Ahuna Vairiia's word (§5.2) – here the "lord, standard, right time" of a class: `מכריע הסדר` (*aṣ̌ahe ratu*), `המכריע הנישא` (*ratu bərəzaṇt*); its double sense (time ~ authority) is a note at its first occurrence |
| *hāuuani* | `עת הסחיטה` | morning, the pressing of the haoma (*hāuuana* mortar) |
| *rapiϑβina* | `עת הצהריים` | noon |
| *uzaiieirina* | `עת אחר הצהריים` | afternoon |
| *aiβisrūϑrima aibigaiia* | `עת הערב, *המלווה את החיים*` | evening; the epithet is uncertain |
| *ušahina* | `עת השחר` | midnight to dawn |
| *aiiara*, *asniia*, *māhiia*, *yāiriia*, *sarəδa* | `ימים`, `(מכריעי) עיתות היום`, `… החודש`, `… העונות`, `… השנים` | F42 |
| *sāuuaŋhi*, *vīsiia* | `המביא תועלת`, `שבשבט` | the companions of the hours: the one who serves the clan … |
| *frādat̰.fšu*, *zaṇtuma* | `המקדם את הצאן`, `שבנפה` |  |
| *frādat̰.vīra*, *dāx́iiuma* | `המקדם את הגיבורים`, `שבמחוז` |  |
| *frādat̰.vīspąm.hujiiāti*, *zaraϑuštrōtəma* | `המקדם את כל החיים הטובים`, `הדומה ביותר לזָרָתוּשְׁטְרָה` |  |
| *bərəjiia*, *nmāniia* | `*המוקיר*`, `שבבית` |  |
| *nmāna*, *vīs*, *zaṇtu*, *dax́iiu* | `בית`, `שבט`, `נפה`, `מחוז` | the four social circles; their *-paiti* `בעל הבית`, `בעל השבט`, `בעל הנפה`, `בעל המחוז` |
| *aṇtarəmā̊ŋha*, *pərənō.mā̊ŋha*, *vīšaptaϑa* | `המולד`, `הירח המלא`, `השביעי` | new moon, full moon, the quarter |
| the six seasons | *maiδiiōizarəmaiia* `אמצע האביב`, *maiδiiōišəma* `אמצע הקיץ`, *paitišhahiia* `אסיף התבואה`, *aiiāϑrima* `השיבה הביתה` (*fraouruuaēštrima* `הפנייה לאחור`, *varšniharšta* `שילוח זכרי הצאן`; as one phrase `השיבה הביתה, (עת) הפנייה לאחור ושילוח זכרי הצאן`), *maiδiiāiriia* `אמצע השנה`, *hamaspaϑmaēdaiia* `*כל המחנה*` |  |

### 13.3 Gods, powers, offerings
| Source | Hebrew | Not | Why |
|---|---|---|---|
| *aməṣ̌a spəṇta* | `בני האלמוות הנדיבים` |  | §11.7 |
| *yazata* | `הראוי לזבח`, pl. `הראויים לזבח` |  | §11.7; *mainiiauua* `הרוחניים`, *gaēϑiia* `הגשמיים` (T1) |
| *frauuaṣ̌i* | `פְרַוַשִׁי`, `פְרַוַשִׁיּוֹת` |  | §11.7 (feminine) |
| *sūra* | `כביר` |  | "strong" beside *uγra* `חזק` (§11.5), *taxma* `אמיץ`, *aiβiϑūra* `גובר`, *ama* `עוצמה` (*hazah* keeps its §11.2 words) |
| *aṣ̌i vaŋuhi* | `הגמול הטוב` |  | §11.1; a goddess as the Aməṣ̌a Spəṇtas are gods: a noun with the article; *aš́iia* / *aṣ̌iia* (Sraoša) `בעל הגמול`, *aṣ̌iuuaṇt* `רב הגמול` |
| *cistā razištā* | `הבינה הישרה ביותר` |  | with *cisti* `בינה` |
| *xᵛarənah* | `זוהר` | `כבוד`, `שכינה` | §11.6; *kāuuaiia* `זוהר הקַוִיִּים`, *axᵛarəta* `הזוהר *שאין לאוחזו*` (the sense is disputed) |
| *xšaēta* | `מאיר` | `זוהר` | "radiant" (the sun *huuarə.xšaēta* `השמש המאירה`, Yima); Vd 2.20–21 too since the harmonization of 2026-12-22 (§12) |
| *raēuuaṇt* | `עשיר` |  | as Vedic *reváṇt* / *rayí* `עושר` |
| *ātar ahurahe mazdā̊ puϑra* | `האש, בנו של אֲהוּרָה מַזְדָּה` |  | *puϑra* `בן`; the Hebrew fire is feminine: adjectives after `בן` agree with it |
| *āp vaŋuhi* | `המים הטובים` |  | addressed as goddesses: a note |
| *vāta* | `הרוח` |  | the wind |
| *zruuan akarana*, *zruuan darəγō.xᵛaδāta*, *ϑβāša xᵛaδāta* | `הזמן שאין לו גבול`, `הזמן הארוך שנעשה מעצמו`, `המרחב שנעשה מעצמו` | `נצח`, `עולם`, `רקיע` | *xᵛaδāta* as Vd 2.40 `שנעשו מעצמם` |
| *anaγra raocā̊* | `האורות שאין להם התחלה` | `ראשית` |  |
| *vahišta ahu* | `הקיום הטוב ביותר` | `גן עדן` | Paradise (New Persian *behešt*) in the text's own words |
| *dāman* | `ישות`, `ישויות` | `בריות`, `יצורים` | "what is set, creature"; *dāmi* `כינון` stays |
| *mazdaδāta*, *ahuraδāta* | `שהעמיד מַזְדָּה`, `שהעמיד אֲהוּרָה` | `ברא` | *dātar* / *daδuuah* `(ה)מעמיד` |
| *āfriti dahmā* | `הברכה הטובה, הכשירה` |  | *āfriti*, *āfrī-* = the root ברך (licensed here only); *dahma* `כשיר` "ritually able, instructed" (never `חסיד`) |
| *dāmōiš upamana* | `דָּאמוֹאִישׁ־אוּפַּמָנָה` |  | a *yazata* of the oath-curse; the name is opaque: transliterated |
| *haoma* and the rite | *hu-* `סחט`, *hāuuana* `מכתש`, *para.haoma* `מיץ הַאוֹמָה`, *haomiia āp* `מי הַאוֹמָה`, *mada* `שיכרון` (Y 9–11), *zāiri* `צהוב`, *ąsu* `גבעול`, *upara* / *aδara* `העליון` / `התחתון` |  | Vedic √*su* `סחט`, *aṃśú* `גבעול` |
| *barəsman* | `בַּרֶסְמָן` |  | the bundle of twigs; *frastarəta* `הפרוש`; *aiβiiā̊ŋhana* `חגורה` |
| *zaoϑra*, *zaotar*, *miiazda*, *draonah*, *xᵛarəϑa* | `נסך`, `מנסך`, `סעודת הזבח`, `חלק`, `מזון` | `מנחה`, `קרבן` | §5.2, §11.2 |
| *aēsma*, *baoiδi* | `עצים (לאש)`, `בושם` | `קטורת` | Vedic *idhmá* `עצים`; Exodus's incense stays in the apparatus |
| *gāuš jīuuiiā*, *gāuš hudā̊* | `הפרה החיה` (the fresh milk), `הפרה טובת הנתינה` |  | the cow in her gifts: a note |
| *haδānaēpatā* | `הַדָאנַאֵפַּטָה` |  | a plant (the pomegranate twig, by the tradition) |
| *hauruuata amərətāta* | `השלמות והאלמוות` |  | here also the water and the plants offered: a note |
| *āϑrauuan*, *raϑaēštā*, *vāstriia fšuiiaṇt*, *hūiti* | `הכוהן`, `איש המרכבה`, `הרועה מגדל הצאן`, `האומן` |  | the four classes |
| *aēϑrapaiti*, *aēϑriia* | `המורה`, `התלמיד` |  |  |
| *t̰kaēša* | `פסיקה`; *paoiriiō.t̰kaēša* `הפוסקים הראשונים` | `תורה` | §11.5 `פוסק` |
| *nabānazdišta* | `קרובי המשפחה` |  |  |
| *gāϑā*, *hāiti*, *staota yesniia* | `גָאתָה` / `הגָאתוֹת`, `פרק`, `השבחים הראויים לזבח` |  |  |
| *ahuna vairiia*, *aṣ̌a vahišta* (the prayer), *yeŋ́hē hātąm* | `אַהוּנָה וַאִירְיָה`, `הסדר הטוב ביותר`, `יֶנְגְהֵה הָאתָם` |  | as names of prayers |
| *daēuua*, *yātu*, *pairikā*, *sāstar*, *aṣ̌əmaoγa*, *jahī* | `אֵלִים`, `קוסם`, `פַּאִירִיקָה`, `מושל`, `מבלבל הסדר`, `זונה` | `שד`, `מכשף` | *daēuua* §5.2; *aēšma* `הזעם` (*xruui.dru* `בעל אלת הדם`), *nasu* `הגוויה` |
| *vīdaēuua*, *mazdaiiasna*, *daēuuaiiasna* | `שכנגד האֵלִים`, `זובח מַזְדָּה`, `זובח האֵלִים` |  |  |
| *aži* | `נחש` | `תנין` | the cousin corpus |
| *yaoždā-*, *āhita* | `טיהר`, `מוכתם` | `טמא` | Leviticus's word stays in the apparatus |
| *baēšaza* | `מרפא`; *baēšaziia* `מרפא (תואר)` |  |  |
| *paϑman*, *āxšti*, *rāman* | –, `שלום`, `שלווה` |  | *rāman xᵛāstra* `שלוות המרעה הטוב` |

### 13.4 Reserved in the Young Avestan keys (`RESERVED_YA`): where the liturgy meets the Bible's
The Yasna is a liturgy of praise, creed, confession, blessing and holy days: the Bible's and the Siddur's own words for
these stay in the apparatus. **Never:** `אמן`, `הללויה`, the root הלל; `תפילה`; `חטא`, `עוון`, `פשע`, `סליחה`, `כפרה`,
`וידוי` (Y 1.21–22, "if I have offended you": *t̰biš-* `אם הרעתי לך`); `מצווה`, `חוק`; `נביא`, `נבואה`; `ברית`; `תמיד`
(the perpetual fire, Lev 6:6 – write `בכל עת`); `טמא`; `קטורת`, `מנחה`, `תרומה`; `מועד`, `חג`; `חסיד`; `חמץ`; `נצח`;
`הלכה`; `תשובה`; `גיהנום` and the rest of §7.1. **Only for its counterpart:** the root ברך (*āfrī-*).

### 13.5 Merged from T1 (Y 0–8; 2026-12-22)
- **Epithets:** *aiϑiiajah* `הבטוח מסכנה`; *auruuat̰.aspa* `בעל הסוסים הדוהרים`; *huraoδa* `טוב הקומה`; *hutašta* `מחושל היטב`;
  *xᵛāpara* `המיטיב`; *amauuaṇt* `רב התוקף`; *vərəziiaŋuha* `שכוחה פועל`; *vaŋhuδāh* `נותני הטוב`; *tanu.mąϑra* `שגופו
  מַנְתְּרָה`; *darši.dru* `בעל האַלָּה הנועזת`; *aṣ̌auuazah* `הנושא את הסדר`; *aṣ̌a.xᵛāϑra* `שרווחת הסדר בו`; *huδāman* `שישויותיו טובות`.
- **Gods, powers:** *vīrō.vąϑβā γnā̊* `נשים שעדריהן גיבורים`; *yāiriia hušiti* `המגורים הטובים של העונות`; *vanaiṇtī uparatāt*
  `העליונות המביסה`; *ərəϑi*, *rasąstāt* `*המרץ*`, `*ההתמדה*`; *daiŋ́hupaiti* of the lands `בעל המחוז של המחוזות`.
- **World, rite:** *upaiianā* `מסורת`; *asah* `מקום`, *maēϑana* `מעון`, *auuō.xᵛarəna* `שקתות`; *sti* `הוויה`; *xšnaoϑra* `בריצוי`,
  *xšnūmaine* `כדי לרצות את`; *paiti ratūm* `בזמנו של המכריע`; *pairi-dā-* `מסר`; *aršuxδa* `ישר האמירה`; *aibigairiiā* /
  *paitiriciiā daiϑē* `אני שׂם לי לאימוץ` / `לנטישה` (Y 0.4 = 11.17); the petition 1.21 `אם הרעתי לך – אם במחשבה …`.
- **Y 8.5–8 (= 52.5–8, 11.12–15):** *vasō* `כרצונך`; *vasō.xšaϑra* `מולך כרצונו`; *gatō hamistō nižbərətō* `הלך לו, מופל, מסולק`;
  *varata* `כלוא`; *rauuah* / *xᵛāϑra* `מרחב ורווחה`; *ązah* / *dužāϑra* `מצוקה ודוחק`; *āfrīnāmi* + 2 acc. `ב־… אני מברך את …`.
- `פְרַוַשִׁיּוֹת` always vocalized (a trap); F21 takes ` – ` before it on the same line. The whole phrase list of the
  litanies (source phrase → Hebrew) is read off the annotated files by `data` / `prefill`.

### 13.6 Merged from T2 (Y 9–11, 57, 60, 62, 65; 2026-12-22)
- **Refrains (fixed):** Y 9.3 ff. `מי האדם ה…, הַאוֹמָה, אשר אותך / סחט למען בעלי החיים בעלי העצמות; / איזה גמול נפל בחלקו, / איזה
  הישג בא אליו?` – `זה הגמול שנפל בחלקו, / זה ההישג שבא אליו:`; 9.30–32 `נגד … / על הגֵּו, למען נאמן הסדר העומד לאבוד, /
  הַאוֹמָה הצהוב, הַךְ בכלי ההרג!`; Y 57 `בשל עושרו וזוהרו, / בשל עוצמתו והריגת החוסם, / בשל זבחו לראויים לזבח – / לו אזבח
  בזבח נשמע,` (abbreviated `בשל עושרו…`); Yeŋ́hē hātąm abbreviated `"(זה) מן הקיימים… להם ולהן זובחים אנו."`; Y 65.17–18 = Y 56.
- **Splits by sense (accepted):** *kəhrp* `צורה` / `גֵּו` (the body struck at: 9.29–32, 10.3); *vərəϑraγna* noun `הריגת החוסם`;
  *fraša* adv. `קדימה`, *frašō.kərəti* `עשיית־הפאר`; *baγa* `המחלק` (a god, 10.10) / `חלק` (Y 19–21); *īšti* `יכולת` (YAv).
- **Coordinator's ruling:** *aojah* = **`עוז`** in every line (the Gāthās' word; not `כוח`), so *ašaojah-* `רב העוז`; *zāuuar* `חוזק`,
  *ama* `עוצמה`, *auruua* `עז`.
- **Words:** *vadar* `כלי ההרג` (was `כלי המלחמה`, §12), *snaiϑiš* `נשק`, *vōižd-* `הניף`, *t̰baēšah* `איבה`; *mairiia* `נבל`, *gaδa* `שודד`, *tāiiu* `גנב`,
  *haxi* `חבר`, *masti* `חכמה`, *spānah* `נדיבות`, *frazaiṇti* `צאצאים`; *kamərəδa* `גולגולת`, *zafan* `לוע`, *gauua* `טפרים`, *dauu-*
  `פטפט`, *fra-kərəṇt-* `גזר והוציא`, *ni-gah-* `זלל`; *druuatāt* `חוסן`, *dasuuar* `בריאות`, *hąm.varəiti* `גבורה`, *mahrka* `כליה`,
  *aēuruš* / *auruša* `צחור`; *raod-* `גבה`, *nas-* `אבד`, *xᵛarəiti* `לגימה`; *maēγa* `עב`, *vāra* `גשם`, *aβra* `ענן`, *pauruuatā*
  `רכס`, *zraiiah* `ים`, *vairi* `אגם`, *apaγžāra* `אפיק`, *karšuuar* `אזור`, *aṣ̌ahe xā̊* `מקור הסדר`; *hubərəti* / *uštabərəti* /
  *vaṇtabərəti* `הבאה טובה` / `הבאת רצון` / `הבאת הוקרה`, *vaṇd-* `הוקיר`, *āzaiṇti* `פירוש`, *naska* `נַסְק`, *haxš-* `ליווה`; *gauua*
  "with milk" `בחלב הפרה`; *hanarə.yaož-* and the rest: `lexmap`.
- **Names:** `סָאמָה`, `אַירְיָנֶם וַאֵגָ׳ה` (Vd 2), `חְוַנִירַתָה`, `וִידָאתוּ`, `אַרְשְׁתִּי` (by-form of Arštāt), `הוּקַאִירְיָה`, `המָאזַנִיִּים`,
  `אוּפַּאִירִי־סַאֵנָה` and the peaks of Y 10.11, `קַיָדָה`, `קָאיִדְיָה`.

### 13.7 Merged from T3 (Y 12–21, 27, 42, 52, 55, 56, 58, 61, 63, 64, 68; 2026-12-22)
- **The commentaries' terms (Y 19–21):** *cinasti*, *para.cinasti*, *cīšmaide* `הקצה` (tested on all 17); *t̰kaēša* `פסיקה` ("five
  rulings"); *baγa* `חלק`; *afsman* `שורה`, *pištra* `מעמד`; *uštatāt* `מלת 'כרצון'`, *šiiaoϑnō.tāt* `במלת 'מעשי'`; *hant- / bauuant- /
  būšiiant-* `קיים, נהיה, אשר יהיה`; the grades of recitation *mar-* `זכר`, *drəṇj-* `שינן`, *srāuuaiia-* `השמיע`, *yaz-* `זבח`, and
  their nouns `השמעה, אמירה מן הזיכרון, שירה, זביחה`; *kāraiia-* `הזכיר`; *haṇdāta* `מכלול`.
- **The profession (Y 12–13):** *ā-stu-* `התחייב בשבח ל־`, *us-stu-* `… לחדול מ־`, *āstūiti*, *āstaoϑβana* `(ה)התחייבות בשבח`;
  *vī-mrū-* `התנער מ־`, *ā-mrū-* `קבע בדיבורו ל־`; *naēd-* `גינה`; *aγa* `רע`, *auuaŋhu* `לא־טוב`, *anarəta* `חסר הסדר`; *varəna* `בחירה`;
  *humatəm manō* `מחשבה הנחשבת בטוב` (and so the triad in 12.8).
- **Words:** *iš-* `שאף אל`; *frā-yaz-* `הקדים וזבח`; *fraēš-* (a prayer) `שלח`; *baoδah* `הכרה` (**ruling:** *paiti.zaṇti* 60.2 moves to
  `קבלת־פנים`); *harəϑra* `השגחה`, *pāϑra* `שמירה`, *nišaŋharəti* `נטירה`, *aiβiiāxštra* `פיקוח`; *fšūmaṇt* `בעל הצאן`, *fšūša* `מגדל
  הצאן`; *vacas.tašti* `חישול הדיבור`; *ahurānī* `אשתו של אֲהוּרָה`; *auuaiiā-* `פיוס`; *āzi* `החמדנות`; *pairi-harəz-* `סינן`; *vāta
  spəṇta* `הרוח (הנושבת) הנדיבה`; *hauruua* `שלם`; *xšaϑra naptar* `נכד המלכות`; the five fires 17.11 `שתועלתה גבוהה`, `הרֵעָה הטובה`,
  `המשמחת ביותר`, `המחזקת ביותר`, `הנדיבה ביותר`.
- **Names:** `הוַרֶנִיִּים`, `טַאֵרָה`, `וָאסִי`, `מוּשׁ`, `הקַחְוַרֶדִים`, `הקַיָדִים`, `הקָאיִדְיוֹת`, `הזַנְדִים`. Readings taken from TITUS: 12.7h *kauuā*, 19.6c *marō*.

### 13.8 Merged from T1, part 2 (Y 22–26, 59, 66, 67, 69–72, FR; 2026-12-22)
- *xšnūmaine* / *āfrīnāmi* + a list: `את …` for every member; *uzdāta* `הערוך (כסדר)`; *haomauuaṇt, gaomauuaṇt …* `שבו / שבהם …`;
  *asmana / aiiaŋhaēna hāuuana* `מכתש האבן` / `מכתש המתכת`; *ratufriti jaγmūšī* `ריצוי המכריע, שהגיע`; *marəϑra, varəzi* `הזכירה,
  הפעולה`; *vī-dāraiia-* `החזיק`; *para.irista* / *para.iristi* `שנפטר` / `אחרי הפטירה` (*irista* `המתים`); *frašō.carətar* `עושי הפאר`;
  *yōi aṣ̌āi vaonarə* `אשר היו המביסים למען הסדר`; *ādax́iiu / uzdax́iiu* `שבתוך המחוז / שמחוץ למחוז`; *acišta aŋhu* `הקיום הרע ביותר`;
  *aipi-kərəṇt-* `גזר`; *yānī-* `(מתת) חן`; *haδaoxta* `הַדַאוֹחְתָה`. **The five parts of man (26.4):** `קיום, השקפה, הכרה, נפש, פְרַוַשִׁי`.
- The hymns are named by the first words of project 1's Hebrew, the five Gāthās by their transliterated names (FR).

### 13.9 The three independent reviews and the coordinator's rulings (R1 Y 0–11, R2 Y 12–27, R3 Y 42–72 + FR; 2026-12-22)
- **164 of 3,054 `>` lines changed (5 %)**, ≈ 210 parses, ≈ 170 notes. The kinds: a compound split or a word attached to the
  wrong head; mood (optative as imperative, a promise as an unreal condition); one lemma in two Hebrew words; script-made
  pointers to a homograph; facts from outside the files.
- **New or corrected words:** *frā-vīs-* `היה מוכן ל־`; *aiβiδāiti* `מלה`; *drag-* `החזיק`; *apąm* `מעתה`; *auuaϑāt̰* `וכך`; *fra-vac-*,
  *fra-mrū-* `הכריז`; *aŋhuiiu* `*הזוכה בקיום*`; *vīspəm.mąϑra* `שכל המַנְתְּרָה בו`; *paiti* vocative `בעל ה־`; *aiβiiāxštar* `מפקח`,
  *niš-har-* `נטר`; *xšaϑriia* `בעל המלכות`; *varədaϑa* `גידול`; *paiti.zaṇta* `שמקבלים את פניו`; *bāzuš.aojah* `שעוז בזרועו`; *vanaitī*
  `הבסה`; *huuāuuaiiah* `*מפייס למען עצמו*`; *raoxšna* `מואר` (`מאיר` is *xšaēta*'s); *ātara-* `*פוגע*` (12.4g, 60.4b).
- **Rulings:** *aiβiiāma* `רב העוצמה` (*ama* `עוצמה`); adjectives after `האש, בנו של …` are masculine; *sāuuaŋhaēm vīsīmca paiti
  ratūm* `בזמנו של המכריע, המביא תועלת וזה שבשבט`. **Splits kept:** *ϑβarəs-* `חצב` / `חתך` (meat, 11.7a); *vacas.tašti* `בתים`
  (stanzas, 57.8) / `חישול הדיבור` (58.8); *ā-mrū-* `קבע בדיבורו` (13) / `קורא בדיבור` (68.21); *aojišta* `החזק ביותר` beside *aojah* `עוז`;
  Y 57.10h quotes Y 34.8b, whose `החזק` stands. In the notes Bartholomae is `ברתולומה`.

### 13.10 The consistency pass (C1; 71 lines; 2026-12-22)
- **Unified:** *səuuišta* `החזק ביותר` (projects 1–3 bind) (superseded 2026-12-22, §12); *vaŋhō* / *aṣ̌ō* + abl. `הטוב יותר מן הטוב` / `הרע יותר מן הרע`; *yaētuštəma* `הזריז
  מכול`; *jaγmūštəma* `שהגיע יותר מכול`; *sasti* `הוראה`; *ziiāni* `נזק`; *friϑa* `מפויס`; *gam-* `בא`; *nā* indef. `איש`; *pascaēta* `אחר כך`;
  *aδa* `ואז`.
- **Mood, one practice:** the optative of a wish has `נא`; the 3rd person imperative has none (*astū* `תהיה`: Y 15 / 56 / 63 / 65 `ההקשבה תהיה
  כאן` – the rule of 2026-12-19, guidelines §6.7), nor has the subjunctive; *mā* is `אל` alone.
- **Splits kept:** *pauruuatāt* `בכורה` (57.20) / `החלק הראשון`; *haxš-* `הוליך` / `ליווה`; *gav-* `בהמה` (71.9, with fish and birds) / `פרה`;
  *jan-* `הרג` / `הכה`; *srauuah* `דברים` / `שֵׁם`; one Hebrew for several lemmas: `חלק` (*baγa, bāga, draonah*), `מתת`, `אשה`, `מזון`.

## 12. Cross-corpus choices for the lead (Avestan words whose Vedic cognate the cousin corpus has not rendered yet)
Each pair below gets one Hebrew under the cousin-language rule; this corpus's choice is given, for the lead to align
with Round 7 run 1 (the Rigveda, Book 7) at the finalization:
*aša* / *r̥tá* `סֵדֶר` (already one); *daēuua* / *devá* `אֵל` (already one); *mainiiu* `רוּחַ` / *manyú* `כַּעַס`
(a recorded split, kept); *druj* / *druh* `שֶׁקֶר`; *haiϑiia* / *satyá* `אֱמֶת` (already one); *ārmaiti* / *arámati*
`מְסִירוּת`; *hauruuatāt* / *sarvátāt* `שְׁלֵמוּת`; *amərətatāt* / *amr̥tatvá* `אַלְמָוֶת`; *xratu* / *krátu*
`תְּבוּנָה`; *mąϑra* / *mántra* `מַנְתְּרָה` (settled 2026-11-13); *nəmah* / *námas* `קִידָה`; *mīžda* / *mīḍhá* `שָׂכָר`; *kauui* / *kaví*
`קַוִי`; *uxδa* / *ukthá* `אֲמִירָה` (settled 2026-11-13; was `מִלָּה` here, `שִׁירֵי־הַשֶּׁבַח` in RV 10.72.1c); *vīra* / *vīrá*
`גִּבּוֹר` (settled 2026-11-13 by the lead: the cognate keeps the Hebrew, *taxma* moved to `אַמִּיץ`); *garah* / *gír* `שִׁיר` (settled 2026-11-13; was `שִׁירָה`); *vahišta* / *vásiṣṭha*; *daēnā* `הַשְׁקָפָה`, Vd 2 too (settled 2026-11-13; the
loanword rule gives `דָּת` to *dāta*); *ahura* / *ásura*; *zaotar* / *hótar* `מְנַסֵּךְ`; *usig* / *uśíj*; Airiiaman
/ Aryaman; *ərəši* / *ŕ̥ṣi* `חוֹזֶה` and *zrazdā* / *śraddhā́* `אמונה` (both follow the cousin corpus);
*miiazda* / *miyédha* `סעודת הזבח`; *vərəϑrəm.jan* / *vr̥trahán* `הורג החוסם` (follows the cousin corpus's *vr̥tra*); *gənā* / *gnā́* `אשה`; *miϑra* "contract" `הסכם` / Vedic *mitrá*; *īžā* / *íḍā* `רוויה`; *aməṣ̌a* / *amŕ̥ta* `בן אלמוות`; *yazata* / *yajatá* `הראוי לזבח`. The translators add to this list (§11).

**2026-11-13 harmonization** (the Round 7 finalization; the lead's table A, `../harmonization--2026-11-13.md`; settled pairs):
- *mąϑra* / *mántra* `מַנְתְּרָה` – **settled**: the Vedic lines follow this corpus (RV 7.7.6b, 7.32.13a, 7.76.4d *satyámantra*,
  RV 10.14.4c); no Avestan line changed.
- *uxδa* / *ukthá* `אֲמִירָה` – **settled** (Book 7's word; RV 10.72.1c follows too). Changed here: Y 28.6b, 31.19b
  (*ərəžuxδa*), 32.9c, 33.14c, 43.5c, 43.11c, 44.8c, 44.10d, 44.19c (*ərəžuxδa*), 45.2d, 45.8c, 46.14e, 47.2b
  (*hizuuā.uxδa*), 51.3b (*hizuuā.uxδa*), 51.20b, 51.21a, 53.1d, 53.2a; YH 35.9a, 35.10b.
- *garah* / *gír* `שִׁיר` – **settled** (Book 7's word). Changed: Y 28.4a, 34.2c, 45.8e, 50.4d, 51.15b; YH 41.1a; F7
  `בית השיר` (§8) and the notes and the Y 45 intro that say "בית השירה". The verb *vaf-* keeps `שר` / `אשיר`.
- *daēnā* `הַשְׁקָפָה` – **settled**: Vd 2 (the cousin corpus) follows this corpus (Vd 2.1, 2, 3, 4, 42); `דָּת` stays
  *dāta*'s.
- *vīra* / *vīrá* `גִּבּוֹר` – settled by the lead (2026-11-13): the cognate pair keeps the Hebrew (principle 3 of
  2026-10-30), and *taxma* moves to `אַמִּיץ` (Y 43.4a `לאמיץ`). Changed: Y 31.15c `ולגיבורים`, 45.9d `ואת הגיבורים`, the
  note at 45.9d.

**2026-12-22 (Round 10 run 7), for the lead:** (a) inside this corpus: *səuuišta* `הכביר ביותר` (28.5b, 33.11a and the Young Avestan lines)
since *sūra* is `כביר`; 34.8a *iϑiiejah* `אבדון` → `סכנה`; 44.15e *vananā* `ניצחון` → `הבסה`; 32.14c *dūraoša* transliterated beside `מרחיק
הכיליון`. (b) Avestan / Vedic pairs that differ: *aojah* `עוז` / *ójas* `חוסן`; *uγra* `חזק`, *auruua* `עז` / *ugrá* `עז`; *sūra* `כביר` / *śū́ra*
`גיבור`; *ama* `עוצמה` / *áma* `אימה`; *vərəϑrajan* `הורג החוסם` / *vr̥trahán* `הורג־ורטרה`; *zaotar* `מנסך` / *hótar* `כוהן־הקריאה` (kept
2026-11-13); *xšaϑra* `מלכות` / *kṣatrá* `שלטון`; *mada* `שיכרון` / *máda* `התבסמות`; *vadar* `כלי המלחמה` / *vádhar* `כלי־ההרג`; *t̰baēšah*
`איבה` / *dvéṣas* `שנאה`; *srauuah* / *śrávas* `תהילה`; *vaiiu* `וָיוּ` / *vāyú* `הרוח`; *xšaēta* `מאיר` / Vd 2.20 `הזוהר`; Haoma / Soma, Miϑra /
Mitra: each its own name. (c) Run 6's *asu* `חיוּת`: Av. *ahu* stays `קיום` (*uštāna* has `חיות`).

**2026-12-22 harmonization (after Round 10): the list above decided** (`../reports/round-10/harmonization-batch-C.md`). **Changed:**
*səuuišta* `הכביר ביותר` (superlative of *sūra* `כביר`; `החזק ביותר` is *aojišta*'s): Y 9.10c, 15.3a, 15.3c, 16.1b, 27.8a, 28.5b, 33.11a, 55.3g, 56.1a, 56.1c;
*iϑiiejah* `סכנה`: 34.8a; *dūraoša* `מרחיק הכיליון`: 32.14c; *vadar* `כלי ההרג` as Vedic *vádhar* (one sense, 7 lines; the Vedic word is in RV 1.32.9b, tied to the
dossier): 9.30d, 9.30h, 9.31d, 9.31j, 9.32f, 9.32h, 32.10c; *xšaēta* `המאיר`: Vd 2.20, 2.21; *nasu* spelled `הגוויה`. **Kept:** 44.15e *vananā* `ניצחון` (in
Hebrew "to give someone a `הבסה`" is to defeat him, the opposite of the line). **Pairs kept, each corpus its own system:** the rest of (b), and (c).
