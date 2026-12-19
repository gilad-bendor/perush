# ארמית מיב – renderings, grammar mapping, names, gates

Binding for every text of the corpus (guidelines §6.6). The folder's first Aramaic corpus (Round 9 run 6, 2026-12-19).
Aramaic is a **cousin language**, like Ugaritic: the cognate is chosen whenever the meaning matches (§6.4 rule 2), one
Hebrew per Aramaic lemma, collisions settled in favour of the cognate (§5.2); the danger is understanding too much – a
Hebrew reader sees through the Aramaic, and every Bible-like phrase must be the papyrus's, not ours. The pre-set rows
are drafts (§5.2): the first translator of each text may revise a row with a reason ("Proposals" in its project.md).

## 1. The base and the notation
- **Base:** Cowley 1923 (PD), read by us from the page images (`../sources/Cowley-1923--Aramaic-Papyri/`, one TSV per
  text; `aramaic_tools.py fill` writes it into the entries). **Labels = Cowley's line numbers** (Ahiqar 1–223 run
  through the columns, as Cowley prints them; each document its own numbering, the endorsement as Cowley numbers it).
- **Square script, diplomatic:** no final forms; `[ ]` Cowley's restorations; `...` lost; a letter with `ׄ` uncertain
  (Cowley's dot or circle above); `{N}` a numeral sign, in digits. Cowley's own superscript corrections are recorded in
  a note of the TSV row's line in the annotated entry, not in the base.
- **DEAPS** (Moore's edition, 2026, the TAD readings revised; no licence – consulted, git-ignored) is shown beside each
  line by `aramaic_tools.py data`. Where Moore reads otherwise than Cowley, the **Hebrew follows Cowley** (the base)
  unless Cowley's reading is impossible; a better modern reading goes in **הערות** ("Moore/TAD: …"), and the line may
  then be translated by it with `{TAD}` at the start of the line (the recension-tag convention, §6.8) – sparingly.
  Cowley's restorations that Moore rejects stay bracketed and are flagged in a note.
- **Rank 3:** Moore's English (`aramaic_tools.py tr`, after drafting); Cowley's own translation (pp. 220ff. and the
  documents' facing pages; old: rank 5 for readings, still useful for sense); Lindenberger 1983 / Porten–Yardeni are not
  on disk (recorded, not used). **Lexicon:** CAL (cal.huc.edu, one entry at a time), DEAPS lexicon (consult).

## 2. Grammar mapping (Imperial Aramaic → Hebrew)
- **Perfect** → Hebrew past. **Imperfect** → future, or modal (wish, purpose) by context; the short (jussive) forms with
  `אל` → `אַל` + future. **Participle** → the Hebrew participle (present), also in the narrative's "he says" (`אמר`).
- **Stems:** Peal = qal; Pael = piel (factitive / intensive); Haphel / Aphel = hiphil; Shaphel (שיזב "save", שכלל) =
  hiphil / piel by function (`שֵׁיזִב` → `חִלֵּץ`; `הִצִּיל` is the cognate *nṣl*'s – ruled 2026-12-19); Hithpeel / Ithpeel = nifal (passive) or hitpael (reflexive) by
  function; the internal passive (`יהיב`, `שים`) = pual / hofal / nifal.
- **The emphatic state** (`-א`) → the article where Hebrew wants one; the absolute → no article. Don't add the article
  to every emphatic noun of the legal formulas (`ספרא זנה` = `הַסֵּפֶר הַזֶּה`, but `ביתא` "the house" as context).
- **`זי`:** relative → `אֲשֶׁר`; genitive (`X זי Y`) → the construct where Hebrew allows (`בַּיִת שֶׁל`/`בֵּית`), else
  `שֶׁל`; `זילי / זילכ` "mine / yours" → `שֶׁלִּי` / `שֶׁלְּךָ`; `כזי` "when, as" → `כַּאֲשֶׁר`; `בזי` "because" →
  `מִשּׁוּם שֶׁ־`.
- **Particles:** `כעת` / `וכעת` (the letter's turn) → `וְעַתָּה`; `הא` → `הִנֵּה`; `הנ` "if" → `אִם`; `להנ` "but, except"
  → `אֶלָּא`; `אפ` → `אַף`; `כנ` → `כֵּן`; `אחר` "then" → `אַחַר כָּךְ` (a narrative `אחר`), "after" → `אַחֲרֵי`;
  `לא` / `אל` → `לֹא` / `אַל`; `איתי` / `לא איתי` → `יֵשׁ` / `אֵין`; `באדינ` → `אָז`.
- **Numbers:** Cowley's numeral signs → digits in `{}` in the base; in the Hebrew, the number **in words** for dates and
  sums is not required: write the digits as in the base (`כֶּסֶף 5 שְׁקָלִים`), so that `verify` can check them.

## 3. Names (first occurrence per file vocalized; ★ = always vocalized)
| Aramaic | Hebrew | Note |
|---|---|---|
| אחיקר | אֲחִיקָר | Tob 1:21–22 (Greek Ἀχιάχαρος) – apparatus |
| נדנ / נדינ | נָדִן ★ | unvocalized reads "sheath" |
| נבוסמסכנ | נְבוּסוּמִסְכּוּן | the officer Ahiqar spared |
| שנחאריב / סנחאריב | סַנְחֵרִיב | biblical form (§6.7: kings named in the Bible) [cognate] |
| אסרחאדנ | אֵסַרְחַדּוֹן | biblical form [cognate] |
| אתור | אַשּׁוּר ★ | Assyria; the Aramaic spelling in the note |
| שמש | שַׁמַשׁ ★ | the god (as the Akkadian corpora); the sun `שֶׁמֶשׁ` |
| אל | אֵל ★ | a god's name or "god"; the preposition is `אֶל` |
| בעל שמינ / בעל קדשנ | בַּעַל הַשָּׁמַיִם / בַּעַל הַקְּדוֹשִׁים | the Ahiqar sayings' divine epithets |
| יהו | יָהוּ ★ | the god of the Judeans of Yeb (written YHW, never the Tetragrammaton); `יהו אלהא` = `יָהוּ הָאֵל` |
| אלה שמיא | אֱלֹהֵי הַשָּׁמַיִם | [cognate] Ezra 1:2, Neh 1:4 (Aramaic Ezra 5:11 `אֱלָהּ שְׁמַיָּא`) |
| אלהיא (+ plural verb) | הָאֵלִים | Hananiah's greeting "may the gods…" – a finding; `אֱלֹהִים` never |
| חנוב | חְנוּם ★ | Khnum, Yeb's ram-god (Egyptian Ḫnmw) |
| יב / יב בירתא | יֵב ★ / יֵב הַבִּירָה | Elephantine; `בירה` [cognate] (Neh 1:1, Esth 1:2) |
| סונ | סְוֵן ★ | Syene, Aswan [cognate] (Ezek 29:10) |
| מצרינ / מצריא | מִצְרַיִם / הַמִּצְרִים | |
| יהוד / ירושלמ / שמרינ | יְהוּד / יְרוּשָׁלֵם / שֹׁמְרוֹן | |
| ארשמ | אַרְשָׁם | the satrap |
| וידרנג | וִידְרַנְג | the commander at Syene |
| נפינ | נָפַיִן | his son |
| בגוהי | בַּגּוֹהִי | governor of Judah (Neh 7:7, 12:22 `בִּגְוַי`?) – apparatus |
| יהוחננ כהנא רבא | יְהוֹחָנָן הַכֹּהֵן הַגָּדוֹל | [cognate] Neh 12:22 |
| דליה ושלמיה בני סנאבלט | דְּלָיָה וְשֶׁלֶמְיָה בְּנֵי סַנְבַלַּט | [cognate] Neh 2:10 |
| ידניה | יְדַנְיָה | the community's leader |
| מבטחיה | מִבְטַחְיָה | |
| מחסיה | מַחְסֵיָה | her father (Jer 32:12 `מַחְסֵיָה`) |
| יזניה | יְזַנְיָה | her first husband (Jer 40:8 `יְזַנְיָהוּ`) |
| אסחור / נתנ | אֶסְחוֹר / נָתָן | her Egyptian husband (Eg. Ns-Ḥr), later "Nathan" |
| פיא בר פחי | פִּיָּא בֶּן פַּחִי | her third husband (Egyptian) |
| ידניה ומחסיה בני נתנ | יְדַנְיָה וּמַחְסֵיָה בְּנֵי נָתָן | her sons |
| ארתחשסש / דריהוש / חשיארש | אַרְתַּחְשַׁשְׂתְּא / דָּרְיָוֶשׁ / אֲחַשְׁוֵרוֹשׁ | the kings: biblical forms [cognate] |
| Egyptian months (תחות, פאפי, אתיר, כיחכ, טבי, מחיר, פמנחות, פרמותי, פחנס, פאוני, אפיפ, מסורי) | תְּחוּת, פָּאפִי, אַתִּיר, כִּיחַךְ, טוֹבִי, מְחִיר, פַּמְנְחוֹת, פַּרְמוּתִי, פַּחוֹנְס, פַּאוֹנִי, אֵפִיף, מְסוֹרִי | |
| Babylonian months (ניסנ, אייר, סיונ, תמוז, אב, אלול, תשרי, מרחשונ, כסלו, טבת, שבט, אדר) | נִיסָן … אֲדָר | the Hebrew calendar's own names [cognate] |

## 4. Formulas (fixed strings; the first translator of each kind may revise them once, with a reason)
- **The double date** `ב{N} ל{M1} הו יומ {N} ל{M2} שנת {Y} {KING} מלכא` → `בְּ־N לְ־M1, הוּא יוֹם N לְ־M2, שְׁנַת Y
  לְ־KING הַמֶּלֶךְ` (digits as the base).
- **The deed's opening** `אמר X … ל Y … לאמר` → `אָמַר X … לְ־Y … לֵאמֹר:`.
- **The deed's operative words:** `יהבת לכ` → `נָתַתִּי לְךָ`; `אנת שליט ב־` → `אַתָּה שַׁלִּיט בְּ־` [cognate];
  `מנ יומא זנה ועד עלמ` → `מִן הַיּוֹם הַזֶּה וְעַד עוֹלָם` [cognate]; `ולבניכ אחריכ` → `וּלְבָנֶיךָ אַחֲרֶיךָ`;
  `ולמנ זי רחמת תנתננה` → `וּלְמִי שֶׁתֹּאהַב תִּתְּנֶנָּה` (*rḥm* "love" = `אָהַב` by sense: Hebrew `רִחֵם`
  "pity" is a false friend; the noun `רחמ` "friend" = `רֵעַ`).
- **Withdrawal:** `רחקת מנכ` → `רָחַקְתִּי מִמְּךָ`; `לא אכהל אגרנכ דינ ודבב` → `לֹא אוּכַל לִתְבֹּעַ אוֹתְךָ דִּין
  וְרִיב` (*grh* "bring suit" = `תָּבַע`; *dyn wdbb* = `דִּין וְרִיב`); `ולא יכהל … ` likewise; `בר וברה אח ואחה` →
  `בֵּן וּבַת, אָח וְאָחוֹת`; `קריב ורחיק` → `קָרוֹב וְרָחוֹק`.
- **The penalty:** `ינתנ לכ כספ … אבגורנ` → `יִתֵּן לְךָ … קְנָס` (*ʾbgrn*, a Persian loan "penalty": `קְנָס`, with a
  note); `באבני מלכא` → `בְּאַבְנֵי הַמֶּלֶךְ` [cognate, 2 Sam 14:26 `בְּאֶבֶן הַמֶּלֶךְ`]; `כספ זוז` / `כספ צריפ` →
  `כֶּסֶף זוּז` / `כֶּסֶף צָרוּף` [cognate, Ps 12:7]; `כרש` `כַּרְשׁ` ★ (= 10 shekels), `שקל` `שֶׁקֶל`, `חלר` `חַלּוּר`,
  `ר` (quarter) `רְבִיעִית`.
- **The scribe and witnesses:** `כתב X ספרא זנה כפמ Y` → `כָּתַב X אֶת הַסֵּפֶר הַזֶּה עַל פִּי Y`; `שהדיא בגו` →
  `הָעֵדִים בּוֹ:`; `שהד X` → `עֵד: X`.
- **The marriage formula** (C15): `הי אנתתי ואנה בעלה מנ יומא זנה ועד עלמ` → `הִיא אִשְׁתִּי וַאֲנִי בַּעְלָהּ מִן
  הַיּוֹם הַזֶּה וְעַד עוֹלָם`; `מהר` → `מֹהַר` ★ [cognate, Gen 34:12]; the divorce clause `שנאת ל־X בעלי/אנתתי` →
  `שָׂנֵאתִי אֶת X, בַּעְלִי / אִשְׁתִּי` [cognate, Deut 24:3]; `כספ שנאה` → `כֶּסֶף הַשִּׂנְאָה`; `בראש` "on the
  head of" → `עַל רֹאשׁ`; `תקומ בעדה` → `תָּקוּם בָּעֵדָה` (the congregation).
- **The letter:** `אל מראנ X עבדיכ Y` → `אֶל אֲדוֹנֵנוּ X, עֲבָדֶיךָ Y`; `שלמ מראנ אלה שמיא ישאל שגיא בכל עדנ` →
  `בִּשְׁלוֹם אֲדוֹנֵנוּ יִשְׁאַל אֱלֹהֵי הַשָּׁמַיִם הַרְבֵּה בְּכָל עֵת`; `שלמ … ישאלו` (plural gods) → `… יִשְׁאֲלוּ
  הָאֵלִים`; `וכעת` → `וְעַתָּה`; `אחוכמ` → `אֲחִיכֶם`; `כנותה` → `כְּנָוָתָיו` [cognate, Ezra 4:7]; the address on the
  back `אל X … Y` the same.
- **The temple:** `אגורא זי יהו אלהא זי ביב בירתא` → `הַמִּקְדָּשׁ אֲשֶׁר לְיָהוּ הָאֵל אֲשֶׁר בְּיֵב הַבִּירָה`
  (*ʾgwr* < Akk. *ekurru*: `מִקְדָּשׁ` [equivalent], gated); `מנחה ולבונה ועלוה` → `מִנְחָה וּלְבוֹנָה וְעוֹלָה`
  [cognates]; `בית מדבחא` → `בֵּית הַמִּזְבֵּחַ`; `שקקנ לבשנ … וצימינ … ונשינא … כארמלה עבידינ` → `שַׂקִּים לְבֻשִׁים,
  … צָמִים, וְנָשֵׁינוּ כְּאַלְמָנָה עֲשׂוּיוֹת`; `צדקה יהוה לכ` → `צְדָקָה תִּהְיֶה לְּךָ` [cognate, Deut 24:13].
- **Ahiqar's sage:** `ספר חכימ ומהיר` → `סוֹפֵר חָכָם וּמָהִיר` [cognate, Ps 45:2, Ezra 7:6]; `צבית עזקה` → `נוֹשֵׂא
  הָעִזְקָה` (*ʿzqh* `עִזְקָה` ★ "signet", Mishnaic, [cognate]; `חוֹתָם` is the Egyptian loanword's); `יעט אתור כלה` →
  `יוֹעֵץ אַשּׁוּר כֻּלָּהּ`; `עטה` → `עֵצָה` [cognate].

## 5. Key terms (one Hebrew per Aramaic lemma)
| Aramaic | Hebrew | Note |
|---|---|---|
| מלה / מלינ | מִלָּה / מִלִּים | Ahiqar's "words" (`דְּבָרִים` would be *dbr*'s) |
| חכמה / חכימ | חָכְמָה / חָכָם | [cognate] |
| לבב | לֵבָב | |
| פמ | פֶּה | |
| טבתא / טב | הַטּוֹבָה / טוֹב | [cognate]; *ṭb* = `טוֹב` in every Aramaic line (Aramaic is Semitic: the Akkadian gate of `טוב` does not apply) |
| באיש / באישתא | רַע / הָרָעָה | (*bʾyš* "bad"; `בָּאַשׁ` "stink" is its Hebrew cognate: noted) |
| חטר | חֹטֶר | [cognate, Prov 14:3, Isa 11:1]; `שֵׁבֶט` never (Prov 13:24 in the apparatus) |
| עבד (n.) / עבד (v.) | עֶבֶד / עָשָׂה | *ʿbd* "do, make" = `עָשָׂה` (Hebrew `עָבַד` is "work, serve": a false friend in the verb) |
| פלח | עָבַד | "serve" (Dan 7:14) – the Hebrew `עָבַד` |
| קטל | הָרַג | (`קָטַל` is rare and poetic in Hebrew, Job 13:15; noted once) |
| רחמ (v.) / רחמ (n.) | אָהַב / רֵעַ | Aramaic *rḥm* "love"; Hebrew `רִחֵם` "pity" is a false friend |
| שנא | שָׂנֵא | [cognate] |
| אנתה / בעל | אִשָּׁה / בַּעַל | |
| בר / ברה | בֵּן / בַּת | always, also in names (`פִּיָּא בֶּן פַּחִי`) |
| ביתא | הַבַּיִת | |
| ארק | קַרְקַע | "land, ground" (*ʾrq*; Hebrew `אֶרֶץ` is *ʾrʿ*: noted) |
| תחומ / משחת | גְּבוּל / מִדָּה | "boundary" / "measurements" |
| אגר (n.) | קִיר | "wall" (Akk. *igāru*) |
| דינ / דינא / דיננ | דִּין / הַדִּין / דַּיָּן | |
| מומאה / ימא | שְׁבוּעָה / נִשְׁבַּע | |
| ספר | סֵפֶר (a deed) / סוֹפֵר (a scribe) | [cognate, Jer 32:11] |
| עדה | עֵדָה | [cognate] the congregation |
| חיל / חילא יהודיא | חַיִל / הַחַיִל הַיְּהוּדִי | "the Judean garrison" |
| דגל | דֶּגֶל | [cognate] the military unit (Num 2) |
| כהנ / כמר | כֹּהֵן / כֹּמֶר | [cognates]; the Egyptian priests `כְּמָרִים` (2 Kgs 23:5, Hos 10:5) |
| פסח / פטיר / חמיר | פֶּסַח / מַצּוֹת / חָמֵץ | gated |
| דכי | טָהוֹר | (*dky* "clean": Hebrew `זַךְ` is the cognate – `זַכִּים` [cognate]?: the first translator decides, recorded) |
| שקק | שַׂק | [cognate] |
| צומ | צוֹם | [cognate] |
| ארמלה | אַלְמָנָה | [cognate] |

**Independent review of the deeds and letters (2026-12-19) – rows aligned with Ahiqar (the documents follow Ahiqar unless the
sense differs):** `החוי` / `חוינא` (H of *ḥwy* "show") = `חִוָּה` in all three projects (letters C30 16, C31 15: `אשר חִוָּנוּ
בוידרנג`; `הֶרְאָה` would merge with *ḥzy* `ראה` of the next line); *ḥdy* = `שָׂמַח` (C30 3, C31 3, C37 12, as AH 106); *ḥmr* "wine"
= `יַיִן` (C30 21, C31 20, as AH 92–93; Deut 32:14 `חֶמֶר` stays in the apparatus); *mndʿm* = `דָּבָר` (pl. `מנדעמתא` `הַדְּבָרִים`;
was `מְאוּמָה` in five letter lines); *lnpšhwm* = `לְנַפְשָׁם` (C27 18 = C30 13). **Recorded splits (by sense):** *ʾrḥ* `דֶּרֶךְ`
(Ahiqar, "way") / `אֹרַח` in the deeds' boundary term `ארח מלכא` `אֹרַח הַמֶּלֶךְ` (C25 6; `דֶּרֶךְ הַמֶּלֶךְ` would be Num 20:17
verbatim: the apparatus's [divergence]); *lhn* `אֶלָּא` ("but, except"; also C9 6, C37 5) / `מִלְּבַד` ("besides", C15 32–33);
*šbq* `עָזַב` ("leave", AH, C27 1) / `הֵנִיחַ` ("let", C27 13, C30 23, C31 23); *klʾ* `כָּלָא` as set.

## 6. Reserved words, gates and traps (`RESERVED`, `TRAPS` in `aramaic_tools.py`)
- **Gated** (a Hebrew word only where its Aramaic source is in the line): `מִנְחָה` *mnḥh*, `לְבוֹנָה` *lbwnh*, `עוֹלָה`
  *ʿlwh*, `מִזְבֵּחַ` *mdbḥ*, `זֶבַח` *dbḥ*, `מִקְדָּשׁ` *ʾgwr*, `הֵיכָל` *hykl*, `כֹּהֵן` *khn*, `כֹּמֶר` *kmr*, `פֶּסַח`
  *psḥ*, `מַצּוֹת` *pṭyr*, `חָמֵץ` *ḥmyr*, the root צדק *ṣdq*, `עוֹלָם` *ʿlm*, `שׂנא` *śnʾ*, `מֹהַר` *mhr*, `חֹטֶר`
  *ḥṭr*, `עֵצָה` / `יָעַץ` *ʿṭh* / *yʿṭ*, `סֵפֶר` / `סוֹפֵר` *spr*, `עִזְקָה` *ʿzqh*, `שַׁלִּיט` *šlyṭ*, `אֱלֹהֵי`
  *ʾlh*.
- **Never in a `>` line:** `שֵׁבֶט`; `אֱלֹהִים`; `בְּרִית`, `תּוֹרָה`, `מִצְוָה`; `מָשִׁיחַ`, `נָבִיא`, `מַלְאָךְ`;
  `שְׁאוֹל`.
- **Traps** (always vocalized): `יֵב`, `יָהוּ`, `נָדִן`, `כַּרְשׁ`, `אֵל` (the god), `מֹהַר`, `עֲנָנִי`, `חְנוּם`,
  `סְוֵן`, `אַשּׁוּר`. Also vocalize: `בִּירָה`, `עִזְקָה`, `חֹטֶר`, `אִשְׁתִּי` / `אִשְׁתּוֹ`.
- **False friends:** *ʿbd* "do" ≠ `עָבַד`; *rḥm* "love" ≠ `רִחֵם`; *ʾrq* "ground" (≠ `אֶרֶץ` in spelling); *mlk*
  "counsel" (Ahiqar's `מלכ` can be "advice", Dan 4:24) ≠ "king": check every `מלכ`; *ṭʿm* "decree" = `טַעַם` [cognate,
  Jonah 3:7] (the Modern "taste" trap: vocalize or add a note); *yhwh* in Ahiqar = "let him be" (jussive of *hwh*),
  **never** the Name – rendered by sense (`יְהִי`), with a note on its first occurrence; *bʾyš* "bad" ~ `בָּאַשׁ`.

2026-12-19 harmonization (after Round 9) (`../reports/round-9/harmonization-batch-B.md`) – recorded, no line changed: *ḥṭr* `חֹטֶר` [cognate] 'rod' (Ahiqar 81; Prov 13:24 stays the apparatus's) beside Akk. *perʾu* `חֹטֶר` 'shoot' (Gilgameš, CL, ID, PM; the 2026-11-15 ruling, Isa 11:1): one Hebrew word in its two biblical senses, a split by sense, not a cognate lent to a non-cognate equivalent – kept; Akk. *ḫaṭṭu* (the cognate) is `שַׁרְבִיט` / `מַקֵּל` by sense elsewhere, `חֹטֶר` only in the love songs 14 o.3′, o.15′ (left for the lead). *ʿzqh* `עִזְקָה` ★ (the Mishnaic cognate) stays; `חוֹתָם` is Eg. ḫtm's (the loanword's source) and the natural word for Sum. *kišib* / Akk. *kunukku* (Hebrew has no other common word: principle (2) of 2026-10-30).
