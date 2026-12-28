# Renderings – the Hittite prayers (`תפילות-חתיות/`)

Fixed 2026-12-21 by the Round 10 run 4 coordinator, **before the first line**. Binding for every text of this corpus (keys
ST, SH, KZ, KP, AA, AR, TL, PP, MP, GA, MW, MK, HP, PD, UT of `tools/hittite_tools.py`; `PRAYER_KEYS`), on top of:
- `translation-guidelines.md` (§5.2 the ★ rules; §6.7, especially "The Hittite texts", the Hurro-Hittite myths and the
  cross-language principles of the 2026-10-30 harmonization);
- the Hittite tables of `../חוקים-ובריתות/renderings.md` §7 and §H2–§H9, of `../טקסים-חתיים/renderings.md` §R1–§R5
  and §H2–§H9, **and of `../מיתוסים-חתיים-וחוריים/renderings.md` M1–M4 and §H2–§H9**: the tool reads all four files for
  the prayer keys (the myth tables bring their names, the Gen 1–11 reservations, *dankui- tekan* `הָאֲדָמָה הָאֲפֵלָה`, ZI
  `נֶפֶשׁ`, *walliya-* `שִׁבַּח`, *mugai-* `הִפְצִיר`);
- the translator briefs `../חוקים-ובריתות/translator-brief--hittite.md`, `../מיתוסים-חתיים-וחוריים/translator-brief--myths.md`
  and this corpus's `translator-brief--prayers.md`.

**The H-tables of this file (§H2–§H9 below) apply only to the prayer keys.**

## P0. Echo control in this corpus: the Psalms and Job
Hittite is not Semitic, and Ḫattuša never met Israel: every contact with the Bible is an [equivalent], a [divergence] or
an [absent] (a [cognate] only through an Akkadogram, or a name the Bible has: Egypt `מִצְרַיִם`). **The danger of this
corpus is the Psalms', Lamentations' and Job's vocabulary**: a Hebrew prayer reaches for `הַלְלוּ`, `חֶסֶד`, `צֶדֶק`,
`יְשׁוּעָה`, `סְלַח`, `תְּפִלָּה`, `תַּחֲנוּן`, `שׁוּבָה`, `עַד מָתַי`, `פֹּקֵד עֲוֹן אָבוֹת`, `נָשָׂאנוּ`, and makes Muršili
sound like David. So (as the school canon did, Round 8 run 2):
- the Psalms' and Job's own words with no Hittite counterpart are **reserved** (§H3: never in a prayer line): the root
  הלל, `מִזְמוֹר` / the root זמר, `סֶלָה`, the root צדק, `חֶסֶד`, the root ישע, `מָשִׁיחַ`, the root גאל, the root סלח,
  `תְּפִלָּה` / `הִתְפַּלֵּל`, `תְּחִנָּה` / `תַּחֲנוּן`, the root חנן, the root שפט, `עֵדָה`, `שָׂטָן`, `רָשָׁע`, `תָּמִים`, `נָקִי`,
  `פָּקַד`, `אֱנוֹשׁ`, `סָבַל`, `כָּבוֹד`, `שׁוּבָה`, `יהוה`; the Torah's words stay reserved by the law and ritual tables
  (`עָוֹן`, `פֶּשַׁע`, `כִּפֶּר`, `הִתְוַדָּה`, `נֶדֶר`, `מִזְבֵּחַ`, `זָבַח`, `מִקְדָּשׁ` …), the Gen 1–11 words by the myth table
  (`שְׁאוֹל`, `תְּהוֹם`, `בָּרָא`, `יָצַר`, `צֶלֶם`, `מָחָה`, `הִשְׁחִית` …);
- the words whose real Hittite counterpart exists are **gated** to it (§H4 here and in the law, ritual and myth tables):
  `רַחֲמִים` only *genzu-*, `יָשָׁר` only *ḫandant-* / NÍG.SI.SÁ, `שִׁבַּח` only *walliya-*, `רוֹעֶה` only SIPA, `חֵטְא` only
  *wašta-* / *waštul*, `מַגֵּפָה` only *ḫinkan* / ÚŠ, `שְׁבוּעָה` only *lingai-* / NĪŠ DINGIR, `טָהוֹר` only *parkui-*,
  `קָדוֹשׁ` only *šuppi-*, `יָרֵא` only *naḫḫ-*, `נִסֵּךְ` only *išpant-*, `צִפּוֹר` only MUŠEN, `פִּצָּה` only *šarnink-* …
Then what is the same, and what differs (a plea argued as a lawsuit; a god bargained with for his bread and libations; a
father's sin that "comes upon" the son; a vow of silver figures; a sun who is judge and shepherd of all), appears in the
apparatus as the finding. **The reviewer scans notes and intros for the reserved words too** (the tool checks `>` lines
only; Round 8 run 5): a note may *quote* a verse, but its own prose does not borrow the Psalms' words for the Hittite.

## P1. Names (the human table; the machine table is §H2)
Transcription as the Hittite texts (law renderings §H2): *š* `שׁ`, *ḫ* `ח`, *z* `ז`, *k* `ק`, *t* `ת`, *p* `פּ`, *w* `ו`
(`וו` inside a word), *y* `י`; the HPM editors' normalization. Vocalized at the first occurrence in each file; ★ = always.

| Source | Hebrew | Note |
|---|---|---|
| {D}UTU | `אֵל הַשֶּׁמֶשׁ` / in a prayer to a Sun-goddess `אֵלַת־הַשֶּׁמֶשׁ` | The law row now takes both (`אֵלַת־הַשֶּׁמֶשׁ` for the Sun-goddess of Arinna, ST's Sun-goddess of the Earth, AR, PD …); the note at the first occurrence says which deity. |
| {D}UTU {URU}*Arinna* / {URU}PÚ-*na* | `אֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה` | Arinna written with the sign PÚ "well" (a rebus): `אֲרִינָּה` all the same. |
| *taknaš* {D}UTU | `אֵלַת־הַשֶּׁמֶשׁ שֶׁל הָאֲדָמָה` | The myth row (M1). |
| {D}10, {D}IM, {D}U | `אֵל הַסְּעָרָה`; {D}10 *piḫaššašši* `אֵל הַסְּעָרָה שֶׁל הַבָּרָק` (Muwatalli's god; Luwian *piḫaš-* "lightning": a note) | |
| {D}LUGAL-*ma* / Šarruma | `שַׁרּוּמָּה` | |
| Mezzulla, Zintuḫi, Lelwani (Liliwani), Pirwa, Iyarri, Šeri, Ningal, Sîn, Bunene, Mišaru | `מֶזּוּלָּה`, `זִינְטוּחִי`, `לֶלְוַנִי`, `פִּירְוָה`, `אִיַּרִּי`, `שֵׁרִי`, `נִינְגַּל`, `סִין` ★, `בּוּנֶנֶה`, `מִישָׁרוּ` | Mišaru = Akk. *mīšaru* "justice" (a name: the cognate `מֵישָׁרִים` in the note). |
| Muršili (II), {m}Murši-DINGIR-LIM | `מוּרְשִׁילִי` | |
| Šuppiluliuma | `שׁוּפִּילוּלִיוּמָה` | |
| Tudḫaliya | `תּוּדְחַלִיָּה` | |
| Arnuwanda, Ašmunikal | `אַרְנוּוַנְדָּה`, `אַשְׁמוּנִיקַל` | |
| Kantuzili | `קַנְטוּזִילִי` | |
| Muwatalli ({m}NIR.GÁL) | `מוּוַתַּלִּי` | |
| Ḫattušili | `חַתּוּשִׁילִי` | (the law row `ḫattuš` = the city no longer reads the king's name) |
| Puduḫepa, Danuḫepa, Gaššuliyawiya | `פּוּדוּחֶפָּה`, `דָּנוּחֶפָּה`, `גַּשּׁוּלִיַּוִיָּה` | |
| Urḫi-Teššub | `אוּרְחִי־תֶּשּׁוּבּ` | |
| {f}Tawananna (the queen's title) | `תַּוַנַּנָּה` | |
| Egypt ({URU} / {KUR} *Mizri*) | `מִצְרַיִם` | The Bible's name: [cognate] (a name; §6.4.3). |
| Kuruštamma, Kaška, Mittanni, Kummanni, Aleppo ({URU}*Ḫalab*) | `קוּרוּשְׁתַּמָּה`, `קַשְׁקָה`, `מִיתַּנִּי`, `קוּמַנִּי`, `חַלַבּ` | Kummanni is not Kumme (`קוּמֶּה`, the myth row now skips it). |
| Šamuḫa, Šarišša, Ḫurma, Ḫupišna, Zippalanda, Nerik | `שָׁמוּחָה`, `שַׁרִישָּׁה`, `חוּרְמָה`, `חוּפִּישְׁנָה`, `זִיפַּלַנְדָּה`, `נֵרִיק` | |
| The towns of Muwatalli's litany (MW 30–90) | transliterated by the rules above, once each | the translator fixes them in Proposals. |

## P2. Key terms (pre-set drafts: read the transliteration first; the first translator confirms or revises in Proposals)
| Hittite | Hebrew | Rejected | Echo | Reason |
|---|---|---|---|---|
| ***arkuwar*** "plea, the laying out of a case"; ***arkuwai-*** (*arkuwešk-*) "plead, lay out (one's) case" | **טַעֲנָה**; **טָעַן** (`אֲנִי טוֹעֵן`) (F40) | `תְּפִלָּה`, `הִתְפַּלֵּל` (reserved: they make Muršili a psalmist) | [equivalent] ↔ `שִׁמְעוּ נָא תוֹכַחְתִּי` (איוב יג:ו); `לְכוּ נָא וְנִוָּכְחָה` (ישעיהו א:יח) | The Hittite word of prayer is a court plea (HPM "Falldarlegung"); GI 1:198 has `טענה`: one word for the genre. |
| *mugai-* "entreat (to come back)"; *mugawar* | **הִפְצִיר**; **הַפְצָרָה** | | | M4. |
| *walliya-* "praise, glorify"; *walliyatar* | **שִׁבַּח**; **שֶׁבַח** (gated) | the root הלל (reserved) | [equivalent] ↔ `שַׁבְּחוּהוּ כָּל הָאֻמִּים` (תהלים קיז:א) | M4. |
| ***duwaddu*** (the plea's opening interjection: "be gracious!", HPM "Gnade!") | **אָנָּא!** (F41; vocalized) | `חָנֵּנִי` (reserved), `רַחֵם` | [equivalent] ↔ `אָנָּא יְהוָה הוֹשִׁיעָה נָּא` (תהלים קיח:כה) | |
| *genzu-* "lap; kindness, mercy"; *genzuwala-* "merciful"; *genzuwai-* "be merciful" | **רַחֲמִים**; **רַחוּם**; **רִחֵם** (gated; F42) | `חֶסֶד` (reserved), `חֵן` | [equivalent] ↔ `אֵל רַחוּם וְחַנּוּן` (שמות לד:ו) | Hittite *genzu* is "lap, womb" and "compassion", as Hebrew `רֶחֶם` / `רַחֲמִים`: the matching image is the finding. |
| ***ḫandant-*** "just, right, true" (of a god); *ḫandatar* "(divine) justice, providence"; *ḫandān* (adv.) "truly"; NÍG.SI.SÁ | **יָשָׁר**; **יֹשֶׁר**; **בֶּאֱמֶת** (adv.) (`ישר` gated) | the root צדק (reserved), `נָכוֹן` | [equivalent] ↔ `צַדִּיק וְיָשָׁר הוּא` (דברים לב:ד) | Appu's son NÍG.SI.SÁ `יָשָׁר` (myth M1): one Hebrew. *ḫandai-* "arrange, fix" stays `עָרַךְ` (M2). |
| ***waštul*** "sin"; *wašta-* "sin" | **חֵטְא**; **חָטָא** (gated; F44) | `עָוֹן`, `פֶּשַׁע`, `אָשָׁם` (reserved) | [equivalent] ↔ `אֲבֹתֵינוּ חָטְאוּ` (איכה ה:ז) | |
| ***ḫinkan*** / ÚŠ "plague, death (by plague)"; *akkiškettari* "(people) keep dying" | **מַגֵּפָה** (gated); **מֵתִים וְהוֹלְכִים** (the first translator fixes the refrain) | `דֶּבֶר` (a trap), `מָוֶת` alone | [equivalent] ↔ `וַיִּתֵּן יְהוָה דֶּבֶר בְּיִשְׂרָאֵל` (שמואל ב כד:טו) | |
| *lingai-* / NĪŠ DINGIR-LIM "oath (of the gods)"; *linganu-* "put under oath" | **שְׁבוּעָה** (gated); **הִשְׁבִּיעַ** | `אָלָה` | [equivalent] ↔ `וּבְנֵי יִשְׂרָאֵל נִשְׁבְּעוּ לָהֶם` (שמואל ב כא:ב) | The broken Egyptian oath of the Plague Prayers. |
| *ariya-* "determine by oracle" | **שָׁאַל (בְּאוֹת)** – the translator fixes the phrase | `דָּרַשׁ` (that is *šanḫ-*) | [equivalent] ↔ `וַיְבַקֵּשׁ דָּוִד אֶת פְּנֵי יְהוָה` (שמואל ב כא:א) | |
| *šanḫ-* "seek" | **דָּרַשׁ** | | | M4 (SG, TE, IN). |
| *ḫanna-* "judge, decide a case"; *ḫanneššar* / DI(-NU) "case, lawsuit"; EN *ḫannešnaš* "lord of judgement" | **דָּן**; **דִּין**; **אֲדוֹן הַדִּין** | the root שפט (reserved) | [equivalent] ↔ `שֹׁפֵט כָּל הָאָרֶץ` (בראשית יח:כה) | Law §7.1 *DĪNU* `דִּין`. |
| *šarnink-* "make restitution"; *šarnikzel* | **פִּצָּה**; **פִּצּוּי** (gated) | the root כפר (reserved) | [equivalent] ↔ `וּבַמָּה אֲכַפֵּר` (שמואל ב כא:ג) | Law §7.1. |
| *ēšḫar* "blood(shed)" | **דָּם** | | [equivalent] ↔ `בֵּית הַדָּמִים` (שמואל ב כא:א) | |
| *tuliya-* "assembly" (of the gods) | **אֲסֵפָה** | `עֵדָה` (reserved) | [equivalent] ↔ `בַּעֲדַת אֵל` (תהלים פב:א) | As Sum. *unken* (2026-12-19 harmonization). |
| *aššul* "favour, well-being"; *aššuli* | **טוֹבָה**; **בְּטוֹבָה** (F18) | `חֶסֶד`, `רָצוֹן` | | The ritual table. |
| *idālu-* "evil" | **רַע** / **הָרָעָה** | `רָשָׁע` (reserved) | | R1. |
| TUKU.TUKU-*att-* / *kartimmiyatt-* "anger"; *karpi-* "wrath"; *šāi-* "be angry" | **זַעַם**; **חָרוֹן**; **זָעַם** | `כַּעַס` (reserved) | | M2. |
| *waršiya-* "be soothed"; *galank-* "appease"; *takšulai-* "make peace, reconcile" | **נִרְגַּע**; **פִּיֵּס**; **הִשְׁלִים** | `נִחַם`, `רָצָה` (reserved) | | |
| ZI(-*anza*) "soul, mind" (of the god) | **נֶפֶשׁ** (`נֶפֶשׁ הָאֵל`) | `לֵב` (ŠÀ) | | Law §7.2, myth F32. |
| *ištamaš-* "hear" | **שָׁמַע** | | | |
| NINDA.GUR₄.RA "thick bread"; *išpant-* / *šipant-* "libate, offer"; *išpanduzzi* "libation (vessel)" | **לֶחֶם עָבֶה**; **נִסֵּךְ** / **הִקְרִיב** (gated); **נֶסֶךְ** / **כְּלִי־נֶסֶךְ** | `מִנְחָה`, `זֶבַח` | [divergence] ↔ `הֲיוֹדְךָ עָפָר` (תהלים ל:י) | Muršili's argument: who will give you bread and libation if we die? |
| ARAD-KA "your servant"; GÉME-KA "your maidservant" | **עַבְדְּךָ**; **אֲמָתְךָ** ★ (vocalized: `אמתך` reads "your truth") | `שִׁפְחָתְךָ` | [equivalent] ↔ `אִם רָאֹה תִרְאֶה בָּעֳנִי אֲמָתֶךָ` (שמואל א א:יא) | |
| EN-YA; GAŠAN-YA; DINGIR-YA / DINGIR-LIM-YA | **אֲדוֹנִי**; **גְּבִרְתִּי**; **אֵלִי** ★ (vocalized: unvocalized "to me") | | | Wisdom corpus *ilī* `אֵלִי`. |
| DUMU.LÚ.U₁₉.LU / DUMU.NAM.LÚ.U₁₉.LU "a human being, mankind"; *antuḫša-* "person" | **בֶּן־אָדָם** / **בְּנֵי הָאָדָם**; **אָדָם** | `אֱנוֹשׁ` (reserved) | [equivalent] ↔ `מָה אֱנוֹשׁ כִּי תִזְכְּרֶנּוּ וּבֶן אָדָם` (תהלים ח:ה) | Myth M2, law §7.2. |
| {LÚ}SIPA "shepherd" | **רוֹעֶה** (gated) | | [equivalent] ↔ `יְהוָה רֹעִי` (תהלים כג:א) | SH 121, KZ 54: the Sun-god shepherd of all. |
| *ašiwant-* "poor" | **עָנִי** | | | |
| *tamašš-* "oppress, press hard" | **לָחַץ** | | | |
| *peran tarna-* "let go before (someone)" = confess (*ḫaratar waštull=a peran tarna-*, MK 2) | **שִׁלַּח לְפָנָיו** (literal; `שִׁלַּח` gated to *tarna-*) | `הִתְוַדָּה`, `וִדּוּי` (reserved, law §H3) | [equivalent] ↔ `וְהִתְוַדָּה עָלָיו אֶת כָּל עֲוֹנֹת` (ויקרא טז:כא) | The Hittite confession is a release of the offence before the god: keep the image; the note says it is the act of confessing. |
| *lā-* "loosen, release" (the god's anger, TUKU.TUKU-*att-*) | **הִתִּיר** (`נַתִּיר אֶת זַעַם …`) | `הֵסִיר` | | As Maqlû's *pašāru* "release" `הִתִּיר`. |
| *ḫaratar* "offence" | **עֲבֵרָה** (gated, law §H4) | `עָוֹן` | | Law §7.1. |
| *kāša* "here, behold"; *karū* … *kinuna* | **הִנֵּה** (F21); **לְפָנִים** … **וְעַתָּה** (F2, F3) | | | The ritual and law formulas apply. |
| *nakki-* "heavy, grave, important" | **כָּבֵד** | `כָּבוֹד` (reserved) | | |
| *parkui-* "pure" (also spelled *parkwi*); *šuppi-* "holy" | **טָהוֹר**; **קָדוֹשׁ** (gated; the law licence now reads *parkw-*) | | | |

**Partial restorations (the Hittite corpora's rule, myth M2; binding here).** A word restored only in a sign or an ending,
whose meaning-bearing stem is preserved, is **not** bracketed: `memišk[anzi]` = `אומרים`; `U]R.SAG-in` = `הגבור`;
`wa[š]dul=me[t]` = `חטאי` (SH 109); `duwa[ddu]` = `אָנָּא` (ST 1:3). A word whose stem is restored is bracketed **whole**:
`[mekki ḫand]āet` = `[הרבה ערך]`; `[taknāš] {d}UTU-i` = `אֵלַת־הַשֶּׁמֶשׁ [של האדמה]` (ST 1:3: "[of the Earth]" restored,
the Sun-goddess preserved); never split inside a Hebrew word (`[לדב]ר` → `[לומר]`). A bracket must never split a
reserved, gated or ★ word past the gate or the vocalization check: a half-bracketed ★ name is vocalized all the same
(`[קַנְטוּ]זִילִי`). An empty lacuna is `[…]`, never `[ ]`.

## H2. Names (machine-read; the prayer texts only)
| Source (regex) | Hebrew | ★ | Note |
|---|---|---|---|
| `\{uru(?:\.giš)?\}pú-na` | `אֲרִינָּה` | | Arinna written PÚ-*na* |
| `\{uru(?:\.giš)?\}(?:gidru\|pa)-t` | `חַתִּי` | ★ | Ḫatti written GIDRU-*ti* / PA-*ti* (HPM "Ḫatti") |
| `\{uru\}kù\.babbar-ši` | `חַתּוּשָׁה` | | Ḫattuša written KÙ.BABBAR-*ši* (AR 1:157) |
| `\{kur\}ḫatti` | `חַתִּי` | ★ | |
| `murši` | `מוּרְשִׁילִי` | | Muršili ({m}Murši-DINGIR-LIM too) |
| `šuppiluliu\|šu-up-pí-lu-li-u` | `שׁוּפִּילוּלִיוּמָה` | | |
| `[dt]utḫaliy\|[dt]u-ut-ḫa-li` | `תּוּדְחַלִיָּה` | | |
| `(?<!m)arnu(?:w)?an[dt]` | `אַרְנוּוַנְדָּה` | | |
| `ašmunikal` | `אַשְׁמוּנִיקַל` | | |
| `kan\(?tuzi\)?l\|kantuzil` | `קַנְטוּזִילִי` | | (KZ 4 writes `kan(tuzi)li`) |
| `muwatall\|\{m\}nir\.gál` | `מוּוַתַּלִּי` | | |
| `ḫattušil\|ḫa-at-tu-ši-l` | `חַתּוּשִׁילִי` | | |
| `puduḫep` | `פּוּדוּחֶפָּה` | | |
| `danuḫep` | `דָּנוּחֶפָּה` | | |
| `[gk]aššul` | `גַּשּׁוּלִיַּוִיָּה` | | |
| `tawannann` | `תַּוַנַּנָּה` | | the queen's title |
| `\{(?:uru\|kur)\}mizr\|\{kur uru\}mizr` | `מִצְרַיִם` | | Egypt |
| `kurušt` | `קוּרוּשְׁתַּמָּה` | | |
| `\{uru\}[gk]a[šs][gk]\|\{lú\}kašk\|\{lú\.meš\}kašk` | `קַשְׁקָה` | | Kaška |
| `mi-?t+an+i\b\|mittann` | `מִיתַּנִּי` | | |
| `kummann` | `קוּמַנִּי` | | |
| `\{uru\}ḫal(?:ab\|pa\|-pa)` | `חַלַבּ` | | Aleppo |
| `šam[uū]ḫ` | `שָׁמוּחָה` | | |
| `(?<!š)šarišš` | `שַׁרִישָּׁה` | | |
| `\{uru\}ḫurm` | `חוּרְמָה` | | |
| `ḫ[uū]pišn` | `חוּפִּישְׁנָה` | | |
| `zip+(?:a)?l+a?nd\|ziplant` | `זִיפַּלַנְדָּה` | | (the law row reads only *Zippalanta*) |
| `n[eē]ri(?:qq\|gg\|q\|k)` | `נֵרִיק` | | Nerik in every spelling |
| `mezzull` | `מֶזּוּלָּה` | | |
| `zintuḫ` | `זִינְטוּחִי` | | |
| `lelwan\|liliwan` | `לֶלְוַנִי` | | |
| `\{d\}lugal-ma\|šarrum` | `שַׁרּוּמָּה` | | Šarruma |
| `\{d\}pirw` | `פִּירְוָה` | | |
| `iyarr` | `אִיַּרִּי` | | |
| `\{d\}šer[iī]` | `שֵׁרִי` | | the bull Šeri |
| `\{d\}nin\.gal` | `נִינְגַּל` | | |
| `\{d\}sîn\|\{d\}sin\b` | `סִין` | ★ | (unvocalized "China") |
| `bunen` | `בּוּנֶנֶה` | | |
| `mišar` | `מִישָׁרוּ` | | |
| `urḫi-` | `אוּרְחִי־תֶּשּׁוּבּ` | | |

## H3. Reserved: never in a prayer line (machine-read; the prayer texts only)
| Hebrew (regex on the unvocalized, bracket-free line) | Licence | Why |
|---|---|---|
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:הלל\|הללו\|הללויה\|יהלל\|יהללו\|מהלל\|מהולל\|אהלל\|תהלה\|תהילה\|תהלות\|תהילות\|תהלת\|תהילת\|תהלתך\|תהילתך)(?![א-ת])` | NEVER | the Psalms' praise (*walliya-* = `שבח`) |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:מזמור\|זמר\|זמרו\|אזמרה\|זמרה\|נזמר\|יזמר)(?![א-ת])` | NEVER | the Psalms' song |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:סלה)(?![א-ת])` | NEVER | |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:צדק\|צדקה\|צדקת\|צדקתך\|צדקתו\|צדיק\|צדיקים\|הצדיק\|יצדק\|נצדק\|צדקו)(?![א-ת])` | NEVER | *ḫandant-* = `ישר` |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:חסד\|חסדו\|חסדך\|חסדים\|חסדי\|חסיד\|חסידים\|חסידיו)(?![א-ת])` | NEVER | *genzu-* = `רחמים`, *aššul* = `טובה` |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:ישועה\|ישועת\|ישועתי\|ישועתך\|הושיע\|הושיעה\|הושיעני\|הושיענו\|יושיע\|מושיע\|תשועה\|תשועת\|ישעי\|ישע\|נושע\|ניושע)(?![א-ת])` | NEVER | the Psalms' salvation |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:משיח\|משיחו\|משיחך)(?![א-ת])` | NEVER | |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:גואל\|גאל\|גאלני\|גאלנו\|גאולה\|יגאל\|גואלי)(?![א-ת])` | NEVER | |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:סלח\|סליחה\|יסלח\|סלחת\|סלחה\|סלחו\|הסליחה\|תסלח)(?![א-ת])` | NEVER | no Hittite word of forgiveness: what the god is asked (to be soothed, to let go) is the finding |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:תפילה\|תפילתי\|תפלה\|תפלתי\|תפילת\|התפלל\|מתפלל\|מתפללת\|יתפלל\|אתפלל\|התפללתי\|התפללו)(?![א-ת])` | NEVER | *arkuwar* = `טענה` (the court plea) |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:תחנה\|תחינה\|תחנון\|תחנונים\|תחנוני\|תחנתי\|חנני\|חננו\|חנון\|יחנן\|יחננו\|חנינה)(?![א-ת])` | NEVER | the Psalms' supplication (*duwaddu* = `אנא`) |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:שפט\|שופט\|שופטים\|ישפוט\|משפט\|משפטים\|משפטו\|משפטך\|שפוט\|שפטה\|שפטני)(?![א-ת])` | NEVER | *ḫanna-* = `דן`, DI = `דין` |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:עדה\|עדת)(?![א-ת])` | NEVER | Ps 82:1 (*tuliya-* = `אספה`) |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:שטן\|השטן)(?![א-ת])` | NEVER | Job 1–2 |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:רשע\|רשעים\|הרשיע\|רשעה\|ירשיע)(?![א-ת])` | NEVER | *idālu-* = `רע` |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:תמים\|תמימים\|בתום)(?![א-ת])` | NEVER | Job 1:1 |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:נקי\|נקיים\|נקיון\|נקיות)(?![א-ת])` | NEVER | Job 4:7, Ps 24:4 (*parkui-* = `טהור`) |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:פוקד\|פקד\|יפקוד\|פוקדים\|פקדתי)(?![א-ת])` | NEVER | Exod 20:5 `פֹּקֵד עֲוֹן אָבֹת עַל בָּנִים` (the Hittite sin "comes upon" the son) |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:אנוש\|אנושים)(?![א-ת])` | NEVER | Ps 8:5, Job 7:17 (DUMU.LÚ.U₁₉.LU = `בן אדם`) |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:סבל\|סבלנו\|סבלו\|סבלתי)(?![א-ת])` | NEVER | Lam 5:7 `וַאֲנַחְנוּ עֲוֹנֹתֵיהֶם סָבָלְנוּ` |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:כבוד\|כבודו\|כבודך\|כבודה)(?![א-ת])` | NEVER | Ps 19:2 (*nakki-* = `כבד`); propose a licence if the Hittite has a word for "glory" |
| `(?<![א-ת])ו?(?:שובה)(?![א-ת])` | NEVER | Ps 6:5, 90:13 (*EGIR-pa* `בחזרה`, *nai-* `פנה`) |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:יהוה)(?![א-ת])` | NEVER | |

## H4. Gated: allowed only where the source word is in the line (machine-read; the prayer texts only)
| Hebrew (regex) | Licence (regex on the licence text: composite + lemmas + glosses, lower case) | Why |
|---|---|---|
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:רחמים\|רחמיך\|רחמיו\|רחמי\|ריחם\|רחם\|ירחם\|תרחם\|רחום\|רחומה\|רחמנות)(?![א-ת])` | `genz\|ge-en-z\|kenz\|ginz\|\bre-(?:e-)?m` | `רחמים` only for *genzu-* |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:ישר\|יושר\|ישרים\|ישרה\|מישרים)(?![א-ת])` | `ḫand[aā]n\|ḫantand\|ḫa-an-da-an\|ḫand[aā]t\|ḫandandat\|níg\.si\.sá` | `ישר` only for *ḫandant-* / NÍG.SI.SÁ |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:שבח\|שיבח\|ישבח\|ישבחו\|משבח\|משבחים\|שבחו\|שבחי\|אשבח\|שבחך)(?![א-ת])` | `walli\|wa-al-li\|walla\|wa-al-la\|waliy\|wa-li-` | `שבח` only for *walliya-* |
| `(?<![א-ת])ו?(?:ש\|כש)?[בלהמכ]?(?:רועה\|רועים\|רועי\|רועהו\|רועם)(?![א-ת])` | `sipa\|w[eē]št\|ú-e-eš-ta\|tetḫ\|te-et-ḫ` | `רועה` only for SIPA (Ps 23:1) |

## H5. Formulas (machine-read; the prayer texts only)
| F | Composite (regex, flat) | Hebrew (regex on the unvocalized line without punctuation) | Note |
|---|---|---|---|
| F40 | `(?<![pt])arkuw\|(?<![pt])arkw\|(?<!pa)(?<!t)ar-ku-w` | `(?<![א-ת])[ובלהמש]?(?:טו?ע[נן])` | *arkuwar* / *arkuwai-* = `טענה` / `טען` |
| F41 | `duwadd\|duwad\b` | `(?<![א-ת])ו?אנא(?![א-ת])` | *duwaddu* = `אָנָּא!` |
| F42 | `genz\|ge-en-z\|ginz` | `(?<![א-ת])[ובלהמש]?(?:רחו?[מם]\|ריח[מם]\|ירח[מם]\|תרח[מם]\|מרח[מם])` | *genzu-* = `רחמים` / `רחום` / `ריחם` |
| F44 | `wašt[uú]l\|wašdul\|wa-aš-túl\|wa-aš-du-ul` | `(?<![א-ת])[ובלהמש]?(?:חטא\|חוטא)` | *waštul* = `חטא` |
| F71 | `par[aā] ḫand[aā]nd[aā]t` | `ה?הנהג(?:ה\|ת(?:ה\|ך\|י)?) ה?ישרה` | *parā ḫandandatar* = `ההנהגה הישרה` (= F66 of the kings' texts; 2026-12-23) [keys: PP PD] |

## H6. Traps (machine-read; the prayer texts only)
| Unvocalized (regex on the raw line) | Condition (regex on the licence text) | Why |
|---|---|---|
| `(?<![֑-ׇא-ת])[ובלמהכש]?(?:אלי)(?![֑-ׇא-ת])` | `dingir(?:-lim)?-(?:ya\|ia)\b\|dingir(?:-lim)?-y[ae]` | DINGIR-YA "my god" `אֵלִי` ("to me": vocalize `אֵלַי` too in such a line) |
| `(?<![֑-ׇא-ת])[ובלמהכש]?(?:אמתך\|אמתכם\|אמתי)(?![֑-ׇא-ת])` | `géme` | GÉME-KA `אֲמָתְךָ` ("your truth") |
| `(?<![֑-ׇא-ת])[ובלמהכש]?(?:אנא)(?![֑-ׇא-ת])` | `duwadd` | *duwaddu* `אָנָּא` (always vocalized) |
| `(?<![֑-ׇא-ת])[ובלמהכש]?(?:סין)(?![֑-ׇא-ת])` | `sîn\|\{d\}sin\b` | Sîn `סִין` (China) |

## H9. Selftest (prayer lines; `hittite_tools.py selftest`)
| Line | Expect | Hebrew |
|---|---|---|
| SH 6 | ok | `אתה עצמך אֵל הַשֶּׁמֶשׁ הרחום.` |
| SH 6 | err | `אתה עצמך אֵל הַשֶּׁמֶשׁ בעל החסד.` |
| SH 3 | ok | `אתה עצמך אֵל ישר.` |
| SH 3 | err | `אתה עצמך אֵל צדיק.` |
| ST 1:3 | ok | `אָנָּא, אֵלַת־הַשֶּׁמֶשׁ [של האדמה]!` |
| ST 1:3 | err | `חנני, אֵלַת־הַשֶּׁמֶשׁ [של האדמה]!` |
| AR 2:37 | ok | `[…] והמלך בארינה טענה ע[שה],` |
| AR 2:37 | err | `[…] והמלך בארינה תפילה ע[שה],` |
| TL 2 | ok | `[ואת הָאֵ]ל משבח.` |
| TL 2 | err | `[ואת הָאֵ]ל מהלל.` |
| SH 113 | ok | `ולי את חטאי [ … ]` |
| SH 113 | err | `ולי את עווני [ … ]` |
| PP 2:43 | ok | `ואנשי חַתִּי ואנשי מִצְרַיִם הושבעו בידי אֵל הַסְּעָרָה של חַתִּי:` |
| PP 2:43 | err | `ואנשי חַתִּי ואנשי מִצְרַיִם נשבעו לפני יהוה:` |

## P3. Decisions after the drafts of projects 1–2 (the coordinator, 2026-12-22)
- *arnu-* "bring (to), make arrive" = **הִגִּיעַ** (HL1 and GI precedents; PP); *uwate-* "bring (here)" = **הֵבִיא**: KP's
  "`הביא` everywhere" for *arnu-* (SH 190, 192, KP) is aligned by the reviewer.
- *upp(a)-* "send (over)" = **הֶעֱבִיר** (PP, GA); AA's `הוליך` is aligned by the reviewer (`הוליך` is HL1's *peḫute-*).
- *nakki-* and {LÚ.MEŠ}DUGUD (= *nakki-*, the Sumerogram) = **נִכְבָּד** (one word: not a collision).
- ALAM = **פֶּסֶל** for a god's statue (AA, after HE); the myths' `תֹּאַר` (M4) for a figure, form: a split by sense.
- *ḫaliḫla-* "bow down" (HE) / *aruwai-* `השתחווה`: ST 1:9's `כורע` stands; HE's two lines are left to the lead (2026-12-22: aligned to `כרע`).
- Tool fixes from the drafts: licences (*ḫandān*, *ḫarātar*, *walla-*, *ginzu-*, *ḫantand-*, *lingāuš*, *MAMITI*,
  *arauwa-*, *šippaz-*, *ḫin(ga)n-*, {LÚ}KUR, *auš-* for `יראה` "he will see"), F40 / F42 / F18 anchored, names
  (KÙ.BABBAR-*ši* Ḫattuša, PA-*ti* Ḫatti, Šanḫatu only with {f}, Pazzanikarri not Pazzizi), exemptions (`שמעתי`,
  `כתבה`, `העבירה`).
- SISKUR / SÍSKUR: **a split by sense, as the myths' M3**: `מִנְחָה` for the offering given to the gods (AR, TL, project
  1), `טֶקֶס` for the ritual performed (PP, GA; the ritual corpus). *arkamman piddai-* "pay tribute" = `העלה מס` (AR 2:25;
  `הביא` is *uwate-*'s).

**2026-12-22 harmonization (after Round 10):** *IṢBAT* `תפס` (was `אחז`; as every Hittite text's IṢBAT / AṢBAT): ST 1:8. *ḫaliḫla-* `כרע`, *aruwai-* `השתחווה`, *kariyašḫa-* `התחשבות` are now the Hurro-Hittite myths' too.

## P4. 2026-12-23 harmonization (after Round 11)
By batch agent B (`../reports/round-11/harmonization-batch-B.md`); one Hebrew per source word across the corpora. Changed lines:
- *wellu-* vocalized, `הַכַּר` (plain `הכר` reads "recognize!"): SH 194. Confirmed: {MUNUS}ENSI `מגידה` and TUDITTUM `סיכה`, now the rites' too; *šarā dā-* of a goddess who raises a queen keeps `לקחה למעלה` (HP 1:5, PD 1:9).

## P5. 2026-12-23 harmonization (after Round 12)
2026-12-23 harmonization (after Round 12): by batch agent S (`../reports/round-12/harmonization-batch-S.md`); one Hebrew per source word across the corpora. Changed lines:
- *parā ḫandandatar* `ההנהגה הישרה` (was `היושר החוצה`, `הלאה – יושר`; the Apology of Ḫattušili): PP 2:176, PD 1:126; formula F71. *ḫandandatar* alone stays `יושר`.
- *kanešš-* of favour to a person `הכיר ב־` (the Apology): MW 135; its passive `מוכר` MW 157 stands. Of a fact or a sin `הכיר את` (SH, KZ).
- Confirmed: *uppa-* `העביר`, now the kings' texts' too; *šarā dā-* of a goddess who raises a queen `לקחה למעלה` (HP 1:5, PD 1:9).

## P6. 2026-12-26 harmonization (after Round 15)
2026-12-26 harmonization (after Round 15): by batch agent H (`../reports/round-15/harmonization-batch-H.md`). Changed lines: *ambašši-* `אַמְבַּשִּׁי` (was `שְׂרֵפָה?`): GA 1:38. PP 4:61 `ועתה […]` (was `[…]`: its composite was missing from our base).

## P7. 2026-12-28 harmonization (after Round 16)
2026-12-28 harmonization (after Round 16): by batch agent H (`../reports/round-16/harmonization-batch-H.md`). Changed line: HP 2:33 *išḫanattalla-* `*קרוב־הדם*`, now starred (HPM: "der Blutsverwandte"). TW 11.12 (Muršili II against the Tawananna) has `*אשת־דם*` for the same word: a split kept by the lead, because the clause here is broken on both sides; the note names the other reading. The parallel to Num 35:19 is withdrawn: it rested on one uncertain word.
