# The prayers of Muršili II

Project of `../` (the Hittite prayers), created 2026-12-21 by Round 10 run 4. Tool: `tools/hittite_tools.py` keys
AR TL PP MP GA (read `../corpus.md`, `../renderings.md`, `../translator-brief--prayers.md`).

## Scope and base
See `../corpus.md` (the table of keys, the scope rule, the labels). Base: HPM "Hymnen und Gebete" (E. Rieken et al.,
CC BY-SA 4.0), `../../sources/HPM/GEBET--CTH-<n>/`; rank 3: HPM's German (`tr KEY`, after drafting). Word glosses:
TLHdig 0.3 (`../../sources/TLHdig/CTH-<n>/`).

## Open decisions
(none yet)

## Progress
- AR whole (1:1–1:170, 2:1–2:43, 3:1–3:7, 4:1–4:38; 258 entries) and its intro file drafted by Round 10 run 4 translator 3 (2026-12-22). `verify AR --strict`: 0 problems. Not reviewed yet.
- TL whole (1–63) and its intro file drafted by the same translator (2026-12-22). `verify TL --strict`: 0 problems. Not reviewed yet.
- PP whole (1:1–1:148, 2:1–2:184, 3:1–3:40, 4:1–4:123, 5:1–8:12; 533 entries; 3:28, which `hpm2md.py` had dropped, added 2026-12-23), MP whole (1–57) and GA whole (1:1–3:2; 65 entries), with their intro files, drafted by Round 10 run 4 translator 4 (2026-12-22). `verify PP MP GA --strict`: 0 problems; `check_bible_quotes.py` on the six files: 0 problems. Not reviewed yet.

## Proposals

### Round 10 run 4, translator 3, AR + TL
**Fixed strings (copy byte for byte; PP, MP, GA repeat many of them):**
- The address of the Sun-goddess (AR): `אֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה` (vocalized everywhere, as one name); she is addressed in the feminine: *zik=pat* `אַתְּ עצמך`, *zik* `אַתְּ`; EN-*aš* of a goddess `אדונית` (`ואדונית הדין הישר – אַתְּ עצמך.` AR 1:37; GAŠAN stays `גבירתי`); DINGIR-LIM / DINGIR-LUM of a goddess `אֵלָה` (vocalized), DINGIR-LIM-YA (fem.) `אֵלָתִי`. Telipinu (TL) in the masculine: the same lines with `אתה`, `אֵל`, `אֵלִי`.
- The hymn lines copied from SH / KP in the feminine (AR 1:41–1:54): `ורחמים – אַתְּ עצמך לוקחת.` (= SH 7), `ואותו אַתְּ עצמך, אֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה, מרוממת.`, `בהיקף השמים והארץ אַתְּ עצמך, אֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה, מקור האור.`, `של כל הארצות – אב ואם אַתְּ.`, `ובמקום הדין – עייפות אין לך.` (= SH 22 byte for byte), `ואת חלקם של הָאֵלִים הקדמונים אַתְּ עצמך שָׂמָה.`.
- The invocation (AR 1:2–1:13 = TL 4–13): `שיגר אותי מוּרְשִׁילִי,` / `"לֵךְ, …` / `בין שבַּיָּם, או שהלכת אֶל ההרים להסתובב,` / `ועתה אותך הריח הנעים, הארז, השמן יזמן!` / `ובחזרה אֶל הַקָּרִימִּי פנימה בוא!` / `ובך, הנה, אני מפציר בחלה ובכלי־נסך.` / `הַטֵּה אָזְנְךָ!` (fem. `הַטִּי אָזְנֵךְ!`) / `ושְׁמַע אותם!` (fem. `ושִׁמְעִי אותם!`).
- "Only in Ḫatti" (AR 1:15–1:30, 4:5–4:14, TL 17–33; cf. AA 1:3, 13:2): =*pat* with Ḫatti `רק בארץ חַתִּי`; *namma=ma=ta tamēdani KUR-e UL kuwapikki ēšzi / peškanzi / ēššanzi* `ואילו עוד – לך בארץ אחרת בשום מקום לא ישנו / נותנים / עושים.`; *parkwi šuppi* `טהורות, קדושות`; the feast list `חג החודש, חגי מהלך השנה – של החורף, של האביב, של הסתיו – בהמות־אַוּלִי וחגי ההפצרה`; `בית הָאֵל שלך` (É.DINGIR-LIM-KA), `בתי הָאֵלִים` (É.MEŠ DINGIR.MEŠ); *naḫšaraz tiyanz(a)* `יראה שׂוּמָה` (AR 1:29, TL 31); `אף אחד קרוב לא ניגש.`.
- The plague (AR 1:66–1:106; PP repeats it): `מה זה, אֵלִים, אשר עשיתם?` / `את המגפה שִׁלַּחְתֶּם,` (*ḫinkan tarna-*) / `וארץ חַתִּי – [כולה] מתה.` / the dead workers `החורשים … היו עובדים` (*aniya-* of fields `עבד`, the Laws), `נשות הריחיים … היו טוחנות`, `רועי השוורים, רועי הצאן`; `והם מתו.` / *karš-* `חתך` (`היו חותכים`, `ייחתכו`: the offerings "cut off"); `ואותנו תבואו, אֵלִים, ובעניין ההוא בחטא תחזיקו.`; `ולבן־האדם – חכמתנו אבדה.`; the three ways of revelation `או שאחוז־אֵלִים יבוא / ויאמר אותו, / או שהזקנות, הבוחנים, אנשי הצפורים יאמרו אותו, / או שבן־אדם בחלום יראה אותו!`; `ומעל קצה המחט התנודדנו.` (PP 2:180); `מצד זה – המגפה לחצה אותה, / ואילו מצד זה – האויב לחץ אותה.`; `ותהיה זו לָאֵלִים עוד קובלנה!` (*kattawatar* `קובלנה`, SH 33); `ואת המגפה, האיבה, הרעב, הקדחת הרעה – … שַׁלְּחוּ!`; `רגועות, מתקוטטות – הארצות; / ואילו לחַתִּי – ארץ עייפה. / ואת העייף הַתִּירוּ! / ואילו את הרגוע רִתְמוּ!`; `אַל יאבדו הטובים עם הרעים!`; `ואילו את המגפה הרעה […] לארצות תנו!`.
- The blessings (AR 1:138–1:155 = TL 37–61): `… בטובה פני!` (F18 + *nai-* mid.); `חיים, בריאות, כוח, … ושנים ארוכות`; `נכדים, נינים`; `הסכמה וציות`; `את הצמיחה של התבואה, של הגפן, …`; `את ארצות האויב תחת רגליו שימי!`; `ורוחות השגשוג יתקדמו!`; `יצמח וישגשג!` (ST); the assembly's answer `והקהל קורא: "יהיה זה!"` (*pankuš apāt ēšdu ḫalzai*).
- The plague refrain *akkiškettari* (P2: "the first translator fixes"): `מתים והולכים` (AR 1:162, half-restored) – PP should confirm at its first full occurrence.

**New renderings (lemma → Hebrew, lines):** *nakki-* `נכבד` (AR 1:6, 1:31–1:36, TL 3, 17; as TE 12 – P2's `כָּבֵד` kept for "heavy", the god is "weighty, honoured": the lead may unify); *nakkiyaḫḫ-* `נעשה נכבד`; DINGIR-LIM-*yatar* / *šiuniyatar* `אֵלוּת` (`אֵלוּתֵךְ`, `אֵלוּתְךָ`; as Akk. *ilūtu*); *ḫimma-* `*דגם*` (AR 1:27, TL 29; HPM "Götterbilder"); *ašiyant-* `אהוב`; *parā ḫandant-* `הישר ביותר` (HPM "gerecht waltend"; *parā* + adjective `ביותר`, also TL 13); *šarḫ-* `הסתער`; *kuriwana-* `עצמאי`; *araḫzanda* `מסביב`, *araḫzena-* `חיצוני` (Laws); *šulle-* "quarrel" `התקוטט`, *šullant-* `מתקוטט` (SR's *šulle-* `התגאה`: split by sense); *ḫuršallant-* `מורד`; *waršant-* `רגוע`; *tapašša-* `קדחת`; *kurur* (noun) `איבה` (*kururant-* / LÚ.KÚR `אויב`); *argaman-* / *arkamman-* `מס`; *arkamman piddai-* `הביא מס` (*piddai-* `רץ` elsewhere: split by sense); *arawešš-* `השתחרר`; *pešš(iya)- arḫa* `השליך מעליו`; UR.MAḪ `אריה`; *āššu* (goods) `רכוש`; *wezzi* (HPM "später") `בעתיד` (AR 1:80, uncertain); *ḫattatar* `חכמה` (M2); ZAG-*an* `נכון`; DINGIR.MEŠ-*niyant-* `אחוז־אֵלִים`; {MUNUS.MEŠ}ŠU.GI `הזקנות`; {LÚ.MEŠ}MUŠEN.DÙ `אנשי הצפורים`; *kunk-* `התנודד`; {URUDU}ZI.KIN.BAR `מחט`; *lauwarruna* `לשדוד`; *ilaliya-* `השתוקק`; *tannattai-* / *dannattaḫḫ-* `השמים`; NU.{GIŠ}KIRI6 `גנן`, NU.{GIŠ}KIRI6.GEŠTIN `כורם`, NU.{GIŠ}MÚ.SAR `גנן הירק`, {GIŠ}MÚ.SAR `גן הירק`; {GIŠ}TIR `יער`; *ḫattulatar* `בריאות`; *dušgaratt-* `שמחה`; DUMU-*latar* `צאצאים`; *ḫašša-* / *ḫanzašša-* `נכדים` / `נינים`; *nūn tumantiya-* `הסכמה וציות`; *miyatar* `צמיחה` (ST); *tarḫuwili-* `אדיר`; {d.GIŠ}TUKUL `נשק`; *parā neyant-* `מוטה קדימה`; *šešdu-* / *šēššawa-* `שגשוג`; *panku-* (the assembly) `הקהל` (AP 1:12's `הכל` is the pronoun sense); ADAMMA `דם אדום`; *māšan-* / BURU5 `ארבה`; *ḫeu-* `גשם`; *šēšann-* `עצי הפרי`; UZ6 `עז`; *gimraš ḫuitar* `חיות הַבָּר`; *kalleš-* `זימן` (IL); *unuwant-* `מקושט`; *parku-* "high" `גבוה` (≠ *parkui-* `טהור`); *wešuriyant-* `החנוק` (TE 121); *tepšanu-* / *tepnu-* `השפיל` (KP); *waršula-* `ריח` (HE, SG); ZAG.GAR.RA `שולחן־המנחה`; Newašail `נֶוַשַׁאִיל?`; names `אַרַוַנָּה`, `קַלַשְׁמָה`, `לוּקָּה`, `פֶּתַשָּׁה`, `בָּבֶל`.

**P2 rows checked against AR / TL:** confirmed as used – *arkuwar* `טענה` (AR 1:161, 2:37, 2:40; TL 63: the genre word is in the colophons only, and AR 2:37 / TL 63 *arkuwar iya-* = `טענה עשה`); *mugai-* `הפציר`, *mukeššar* / *mugawar* `הפצרה`; *walliya-* `שבח` (TL 2); *genzu-* `רחמים`, *genzuwala-* `רחום`; *ḫandant-* `ישר`; *waštul* `חטא` (AR 1:81, 1:85); *ḫinkan* `מגפה` (AR 1:67–1:134); *lingai-* / NĪŠ DINGIR.MEŠ `שבועה` (AR 1:98, `חוצים` as KZ 20); *šanḫ-* `דרש` (AR 1:99–1:133, also "seek to"); *idālu-* `רע`, *idalawatar* `רעה`; *karpi-* / *kartimmiyatt-* `חרון` / `זַעַם`; *galank-* `פייס`; *tamašš-* `לחץ`; *lā-* `התיר`; *naḫḫ-* `ירא` (F12 `יראים`, TL 49); *ištamašš-* `שמע`; *karū … kinuna* `לפנים … ועתה` (AR 1:113, 1:117); GÉME-KA `אֲמָתְךָ`; DINGIR-YA `אֵלִי` (TL 18); DUMU.LÚ.U19.LU `בן־אדם`; {LÚ}SIPA `רועה`; NINDA.GUR4.RA `לחם עבה`, {DUG}*išpantuzzi* `כלי־נסך`; *parkui-* `טהור`, *šuppi-* `קדוש`; *aššul(i)* `בטובה`. Not in AR / TL: *ariya-*, *ēšḫar*, *tuliya-*, *takšulai-*, *ašiwant-*, *peran tarna-*, *ḫanna-* (only *ḫanneššar* `דין`).

**Gate, name and formula bugs (escaped, never written around):** (1) the `ישר` licence misses *ḫantand-* (‑nt‑, AR 1:37; as SH 46); (2) the `רחמים` licence (and F42) misses *ginzu-* / *ginzuwala-* (gi‑, AR 1:41, 1:42) – add `ginz`; (3) the `ירא` gate needs a licence for *auš-* "see" (`יראה` "he will see", AR 1:89; cf. the prophecy corpus's `יראו`); (4) the Ḫatti name row reads `{URU}KÙ.BABBAR-ši` (Ḫattuša, d.-l., AR 1:157) as Ḫatti – exclude `-ši` (escaped `[היתר שם: …]`); (5) F18 (*aššuli*) fires inside the name *gaššuliyawi* (AR 4:28, 4:31; escaped `[סטייה מן הנוסחה: …]`) – anchor it at a word start; (6) the Ḫatti name row and trap do not read `{URU}PA-ti` (TL 60, Ḫatti written PA = GIDRU): add it (the line is vocalized anyway).

**Cruxes:** AR 1:27 / TL 29 *ḫimma-* (`*דגם*`; HPM cult images); AR 1:29 *naḫšaraz tiyanz(a)* (read as *dai-* "put", with AA 1:14); AR 1:43, 1:48 *parā ḫandant-*; AR 1:80 *wezzi* (HPM "später"); AR 1:90 the needle (`{GIŠ}šarpa-`); AR 1:96 *šullēt*; AR 1:137 *wešuriyanz(a) … ḫandaḫut* (the goddess "choked"? HPM "Als Bedrückte"); AR 2:22 *ŠA!? {d}newašail*; AR 2:39–2:43 the plea "given" to the Good Day and the crowd; AR 2:42 ADAMMA; TL 13 *parā kalankanza*.

**Parallels for the index:** AR 1:7 – Ps 139:8; AR 1:24 – 2 Sam 7:23 [divergence]; AR 1:32 – Ps 8:2; AR 1:36 – Exod 15:11; AR 1:47 – Ps 27:10; AR 1:54 – Ps 78:23; AR 1:62 – Isa 42:6; AR 1:64 – Dan 9:18; AR 1:69 – Ps 115:17; AR 1:82 – Isa 29:14; AR 1:86–1:89 – 1 Sam 28:6 (dream, Urim, prophets); AR 1:93 – Deut 32:25; AR 1:99 – Ps 38:13; AR 1:102 – Ps 79:6; AR 1:113 – Num 23:24 (the lion); AR 1:119 – Ps 115:2, Num 14:15–16 (the god's name); AR 1:122–1:125 – Gen 18:23 (the good with the bad), Num 16:22 (one man sins); AR 1:129 – Lam 5:21; AR 1:134 – Jer 10:25; AR 1:139 – Ps 21:5; AR 1:141 – Gen 50:23; AR 1:143 / TL 56 – Deut 28:4; AR 1:145 – Ps 8:7; AR 1:155 / TL 61 – Deut 27:15 (the people's amen); AR 2:21 / TL 50 – Ps 74:7; AR 2:42 – Lev 17:11 [divergence]; TL 10 – Ps 141:2; TL 47 – 1 Kgs 8:37 (famine, plague, locust); TL 58 – Lev 26:4.

### Round 10 run 4, translator 4, PP + MP + GA
**Fixed strings (copy byte for byte):**
- The refrain *akkiškettari* (P2; AR 1:162) **confirmed**: impersonal `מתים והולכים` (first full occurrence PP 1:124; 2:9, 2:11, 2:70, 2:164, 2:168, 2:178, 4:98 …); with the land as subject `מתה והולכת` (PP 1:9, 1:86, 4:37); past iterative (*akkišketat*, *akkiškantat*) `היו מתים והולכים` (2:7, 2:31, 2:37, 3:5); after "began" (*akkiškewan tiya- / dai-*) only `החלה למות` / `החלו למות` (1:50, 2:67) – the iterative in the note.
- The address: `אֵלִים, אֲדוֹנַי` (DINGIR.MEŠ EN.MEŠ-YA and BELU.MEŠ-YA alike); without -YA `אֵלִים, אדונים`; `אֵל הַסְּעָרָה של חַתִּי, אדוני` (PP 2); the goddess Lelwani in GA is feminine (HPM "meine Herrin!"): DINGIR-LIM EN-YA `אֵלָה, אדוניתי`, *zik* `אַתְּ`, GÉME-KA `אֲמָתֵךְ`, imperatives `אִכְלִי`, `רְוִי`, `פְּנִי`, `הַחֲיִי` (as AR's Sun-goddess).
- The king's plea: `הנה אני, מוּרְשִׁילִי, כהנכם, עבדכם, טענתי לכם:` (1:2); `ועל איזה דבר אני עושה לכם טענה –` (1:3); *arkuwar ešša-/iya-* `טענה עשה` (2:18, 2:130, 2:137, MP 48); *arkuwai-* `טען` (2:162; see bugs).
- The plague: `ובתוך ארץ חַתִּי את המגפה שִׁלַּחְתֶּם,` (2:5 = 3:3, = AR 1:67 + "in Ḫatti"); `וארץ חַתִּי מן המגפה נלחצה` (1:6, 2:6, 3:4, 3:11); `וזו – השנה העשרים.` (1:8 = 3:8); `מה זה אשר עשיתם?` (2:4, = AR 1:66 without the vocative).
- The bargain: `ולכם עוד לחם עבה וגם כלי־נסך אף אחד דבר לא ייתן.` (1:127); `ולכם – אלה אשר (הם) אנשי הלחם העבה, [אנשי כלי־הנסך] – מועטים [נותרים],` (1:133 = 2:128); `והם – אַל [ימותו]!` (1:135, 2:129, 2:167).
- The pleas: `ולי, אֵלִים, אֲדוֹנַי, עוד רחמים קחו!` (*genzu namma dā-*, 1:102, as AR 1:91); `ולָאֵלִים, אֲדוֹנַי, הנפש תירגע עוד!` (*ZI-anza namma warš(iya)du*, 1:101, 2:125); `ואֵרָאֶה לפניכם!` (*uwaḫḫaru*, mid. of *auš-*, 1:103, 1:131, 1:143); `שַׁגְּרוּ הלאה (עוד)` (*arḫa (namma) uiya-*, 1:137, 2:127, 3:37, 4:97); `ושְׁמַע אותי, אֵל הַסְּעָרָה של חַתִּי, אדוני!` (2:94 = 2:131); `והַחֲיֵה אותי` (*ḫuišnu-* / TI-*nu-*, 2:132, 2:163, 2:174, 2:181).
- Restitution: *šarnikzel* `פיצוי`, *maškan* `תשורה` (new: "gift of appeasement"), *šarnink-* iter. `אני מפצה` (1:93, 1:100, 1:114, 2:99).
- The confession: *(peran) tarna-* `שִׁלַּח (לפני)` (P2) – `והנה […] את [החטא] שִׁלַּחְתִּי:` (2:81), `לפניהם שִׁלַּחְתִּי` (2:121), `ואילו את החטא לפני אדוניו הוא מְשַׁלֵּחַ,` (2:143); the admission `הוא ישנו!` (*ēšzi=at*, 2:82 = 2:122), `אמת הוא!` (*ašān=at*, 2:150), `עשינו אותו.` (2:83, 2:123).
- `וכך קורה: / חטא אביו אֶל בנו מגיע.` (2:118–2:119); *ar-* "arrive" `הגיע` (1:49, 1:99, 2:120).
- The bird: `הצפור – את הקן בחזרה היא תופסת, / ואותה הקן [מחיה].` (2:134–2:135); the servant: `ואֶל אדוניו טענה הוא עושה, / ואותו אדוניו שומע,` (2:137–2:138).
- The ways of revelation (AR 1:86–1:89) in PP: `ואילו [אחוז־אֵלִים] יאמר!` (2:26), `או שאותו אחוז־אֵלִים יאמר!` (2:171); `או שאני אֶרְאֶה בשינה,` (*tešḫit uwallu*, 2:169), `באות` (*ariyašešnaz*), incubation `בקדושה שוכבים` (2:173).
- The needle: PP 2:180 has the **present** *kunkuweni* (AR 1:90: preterite *kunkuwēn*), so `ומעל קצה המחט אנו מתנודדים.` – not AR's `התנודדנו` (noted in the line's נוסחים).
- GA's formulas: `ואַתְּ, אֵלָה, את השומן של … אִכְלִי! / ושְׂבְעִי! / … הדם … רְוִי!`; `פְּנִי פנימה בטובה עוד!` (F18 + *nai-*, as PU 24); `ובעתיד, לאחר זמן, … אותך, הָאֵלָה, תשבח, / וגם את השם – שלך עצמך, של הָאֵלָה – תאמר.`

**New renderings (lemma → Hebrew, lines):** *ariya-* `שאל באות` (P2's open phrase fixed: PP 1:11, 1:89, 2:72, 2:79, 2:96; iter. `היה שואל באות` 4:38; *ariyašešnaz* `באות` 2:170, 4:39); *ḫandai-* mid. (by oracle) `התברר` (1:12, 1:88, 2:78; GA 1:35 part. `התבררו`; SIxSÁ 2:24); *kutruwatar* `עדות`; {d}KASKAL.KUR `*המעברים התת־קרקעיים*` (1:1); *linkiyaš* ARAD.MEŠ `עבדי השבועה`, *linkiyan* EN `אדונם של השבועה`; *wakkariya-* `מרד` (1:18); UGULA LÚ.MEŠ LIM `ממוני האלף`; {LÚ.MEŠ}DUGUD `הנכבדים` (HL2 – but see collisions); ÉRIN.MEŠ ANŠE.KUR.RA `אנשי הצבא והסוסים` (PU); *upp(a)-* `העביר` (PP 1:22, GA; see collisions); *dammešḫai-* mid. `נעשק`; *tepawešš-* `התמעט`; *daššešš-* `התחזק`; *laḫlaḫḫima-* `חרדה`; NÍ.TE `גוף`; *anda šanḫ-* `דרש (ב…)` (1:45), *EGIR-an šanḫ-* `דרש אחרי` (1:63, 1:94); *anda kiš-* `הצטרף`; ZAG(.ḪI.A) `גבול(ות)`; *luluwai-* mid. `נסעד`; *makkešš-* `רבו`; *iyanna-* `הלך`; *zinna- arḫa* "finish off" `כילה` (1:97; the myths' *zinna-* "finish (doing)" `סיים`: split by sense); *karū* "already" `לפנים` (F2); SÍSKUR / SISKUR `טקס` (*išḫanaš* SÍSKUR `טקס הדם`, ŠA MAMITI SÍSKUR `טקס השבועה`); MAMITI `השבועה`; *peran arḫa iya- / šipant-* `לפני… עד תום`; *arḫa* (with *akk-*, *ḫark-*) `כליל`; *ḫaršiyalla-* `אנשי החלות`, *išpantuzziyala-* `אנשי כלי־הנסך`; *warš(iya)-* (ZI) `נרגע`; *uwaḫḫaru* `אֵרָאֶה` (*auš-* mid.; *aušḫaḫat* `נִרְאֵיתִי` MP 53); *tarupp-* mid. `נגמר`; *duddu* `חֲמוֹל!` (2:93, as SH 155); *ḫaliḫla-* `כרע` (2:92, ST); *išḫiul* `חובה` (2:41, IN); *linganu-* part. `הושבעו`; *peda-* `נשא` (2:40); *waḫnu-* `סובב` (4:12, 4:96; *peran waḫnu-* `*הטו את הכף*` 2:44, crux); *naḫšariya-* `ירא` (2:50, vocalized `יָרְאוּ`); *wek-* `ביקש`; *anku* `לגמרי`; *peḫute-* `הוליך` (HL1); *kappilai-* `נעשה עוין`; *šarlai-* `רומם` (2:61, with *ḫannešnit* `בדין`); *appant-* `התפוסים`; {LÚ.MEŠ}ŠU.DAB(.BI) / ṢABTUTU `אסירים` (PU), NAM.RA `שבויים` (HL1); *uwate-* / *uda-* `הביא`; *arnu-* `הִגִּיעַ` (HL1; see collisions); *SIG5-att-* `הוטב`; SIG5-*aḫḫ-* `תיקן`; *wemiya-* `מצא` (mid. `יימצא`); karuili- pl. `קדמונים`; *ḫink-* "offer" `הגיש` (2:36: not *ḫinkan* "plague"); *kuwapikki* temporal `אף פעם` (SH; AR's spatial `בשום מקום`); *uttar* / *uddanī* `עניין` (AR), *memiya(n)-* / AWAT / INIM `דבר`; *lā-* iter. `מתיר` (2:98); *EGIR-an tarna-* "permit" `הניח` (2:107: *tarna-* by sense); *ašnu-* `הכין` (2:109); *lazziya-* mid. `החלים` (2:112, KZ); *kikkiš-* `קרה`; *zai-* `עבר` (2:116); *kappuwai-* `דאג` (2:148, GA 1:48: SH's "care"); *išḫiya-* `חייב` (2:159, HL); *tešḫa-* / Ù `שינה` (2:160, 2:169, GA 1:27; SH); *watarnaḫḫ-* `ציווה`; *šuppaya* `בקדושה`; *šeš-* `שכב` (law); *parā ḫandandatar* `ההנהגה הישרה` (2:176; 2026-12-23, was `היושר החוצה`); *tikkušnu-* `גילה`; *taptappa-* `קן`; *nakkiyaḫḫ-* `נעשה כבד` (2:136, GA 1:31; *nakkešš-* `הכביד`); *ar-* mid. `עמד` (1:28, GA 1:49) vs *tiya-* `התייצב` (2:80, MP 6, MP 34); *taninu-* `סידר` (4:88–4:94); *antuḫšatar* `האוכלוסייה` (`אנושות` would carry the reserved root אנוש); *tarš-* `ייבש`; *iškiš-* `גב`; *ašaš-* `יישב`; *dannatta-* `שומם`; ALAM `פסל` (AA); *wete-* `בנה`; EGIR-an *iya-* `טיפל (אחרי)`; *ukturiešš-* `נעשה תמידי`; *pandala-* `עת`; PAB … *ḫarran* (the copyist's notes) `שבור … פגום` (4:42, 4:68, 4:91–4:95); *AKŠUD* `השגתי`; *IŠPUR* `כתב`; *wannummiya-* `גלמוד` (KP); MULTARRIḪU `הגאה`; {d}gulšeš `גּוּלְשֶׁשׁ` (the name row); MAḪ.ḪI.A `אֵלוֹת־הָאֵם`; GA: ÁB.NIGA `פרה פטומה`, UDU.SÍG+MUNUS `כבשה`, {UZU}Ì `שומן`, *išpai-* `שבע`, *nink-* `רוה`, *eku-* `שתה`, *tarpašša-* / *tarpalli-* `תחליף`, *mišriwant-* `זוהר`, *ḫarki-* `לבן`, *aššanuwant-* `מטופח` (SH), *weḫ-* mid. `הסתובב` (SH), GIG / *irman* `חולי` (SH), *ḫattulešš-* `הבריא`, *ištarkiya-* `חלה`, {TÚG}NÍG.LÁM `בגדי־פאר`, *wašš(iya)-* `כיסה` / `הלביש`, *arḫayan* `בנפרד` (AR's *ḫanti* `לחוד`), *wezzi* `בעתיד` (with AR 1:80; HPM "später"), *zilatiya* `לאחר זמן`, *ambašši-* `שְׂרֵפָה?` (M4). Names: `אַלַשִׁיָּה` (Alašiya), `פִּירְוַשָּׁה` ({m}Pirwašša, not the god), `אַמְקָה`, `מָלָה` (the Euphrates), `הַדַּמְנַשָּׁרוּ`, `אַזִּי`, `לוּפַּקִּי`, `תַּרְחוּנְתַּזַּלְמָה`, `חוּרִּי`, `חַשַּׁמֶּלִי`, and the towns of PP 4:1 (`לַנְטָה`, `תּוּוַנּוּוָה`, `דּוּרְמִיתָּה`, `אַנְקוּוָה`, `חַנְחַנָה`, `קַרַחְנָה`, `אֶלַּיָּה`, `תַּנִיוַנְדָּה`, `זַרּוּוִישָׁה`, `מַרַשַּׁנְטִיָּה`, `אוּלִילִיַּשִּׁי`, `פַּרְמַנָּה`, `קַתִּילָה`, `חַשׁוּנָה`, `מוּוָנוּ`, `זַזִּישָׁה`, `שַׁלְפָּה`).

**Collisions for the lead (not settled by me):** (1) *upp(a)-* "send": AA has `הוליך`, but `הוליך` is HL1's (and KP's) *peḫute-*, which PP 2:55 needs – PP and GA use `העביר` for *upp(a)-*; AA's lines may move. (2) *arnu-*: KP moved it to `הביא` "everywhere", but HL1 has *arnu-* `יַגִּיעַ` and *uwate-* `הביא`; PP 2:68 follows HL1 (`הִגִּיעוּ`, *uwate-* / *uda-* `הביא` 2:65, 2:69) – KP / AA / SH's `הביא` for *arnu-* collides with *uwate-*. (3) *nakki-* `נכבד` (AR, TL, TE) vs {LÚ.MEŠ}DUGUD `נכבד` (HL2 173a; PP 1:14, 1:17, 1:47): one Hebrew for two words – I kept both precedents; the lead may move DUGUD (e.g. `הבכירים`). (4) *wezzi* (AR 1:80, GA 1:25, 1:57) `בעתיד` and *zilatiya* `לאחר זמן`: HPM reads *wezzi* "later" – consistent, but AR's own note calls it uncertain.

**P2 rows checked against PP / MP / GA:** confirmed – *arkuwar* / *arkuwai-* `טענה` / `טען`; *genzu-* `רחמים` (*ginzu* too: the licence now reads it); *ḫinkan* / ÚŠ `מגפה` (but *ḫink-* "offer" in 2:36 is not the plague); *lingai-* / NĪŠ DINGIR-LIM `שבועה`, *linganu-* `השביע`; *ariya-* `שאל באות` (fixed here); *šanḫ-* `דרש`; *ḫanneššar* `דין`; *šarnink-* / *šarnikzel* `פיצה` / `פיצוי`; *ēšḫar* `דם`; *tuliya-* `אספה`; *aššul(i)* `בטובה`; *idālu-* `רע`; *kartimmiyatt-* `זַעַם`; *waršiya-* `נרגע`; ZI `נפש`; *ištamašš-* `שמע`; *walliya-* `שבח` (GA); NINDA.GUR4.RA `לחם עבה`, *išpant-* / *šipant-* `הקריב`, *išpanduzzi* `כלי־נסך`; ARAD / GÉME-KA `עבדך` / `אֲמָתְךָ` (`אֲמָתֵךְ` fem.); DUMU.LÚ.U19.LU –; *tamašš-* `לחץ`; *peran tarna-* `שִׁלַּח לפני`; *lā-* `התיר`; *kāša* `הנה`; *karū … kinuna* `לפנים … ועתה`; *nakki-* (*nakkešš-*, *nakkiyaḫḫ-*) `כבד`; *parkui-* `טהור` (GA 1:15); *šuppi-* `קדוש` (`בקדושה`, 2:173); *waštul* / *wašta-* `חטא`; ḫandandatar `יושר`. Not in these texts: *takšulai-*, *ašiwant-*, *galank-*, {LÚ}SIPA.

**Gate, name and formula bugs (escaped, never written around):** (1) F40 cannot read a final nun: `טוען` fails `טו?ענ` (PP 2:162; `[סטייה מן הנוסחה]`) – add `טוען`; (2) the `מגפה` licence misses *ḫin<ga>naz* (the editors' ⟨ga⟩ breaks `ḫingan`, PP 1:6); (3) the `אויב` licence misses {LÚ}K[UR (KUR for KÚR, PP 1:41); (4) the `שבועה` licence misses *MAMITI* (no macron, PP 1:90–1:91); (5) a name row reads the verb *šanḫat-* (*anda šanḫatten*) as `שַׁמְחַת` (PP 1:45, 1:94) – anchor it; (6) the `ירא` gate needs a licence for *auš-* (`יִרְאֶה`, PP 2:177; AR's bug 3, still open); (7) F18 fires inside *kaššuliyawi-* (GA 1:27, 1:29, 1:50, 1:57; AR's bug 5, still open); (8) the `עתי` reservation (Lev 16:21) reads `שמעתי` as ש+מ+עתי (MP 32); (9) the `תבה` reservation reads `כתבה` "she wrote" as כ+תבה (MP 51); (10) the `עברה` gate reads `העבירה` "she sent" (*upp(a)-*) as ה+עברה (GA 1:36, 1:47, 1:51). **Base:** PP 4:61's composite is empty while ms B has `ki-nu-na-y[a ... ]` ("and now"): translated as `[…]`, ms B in the note.

**Cruxes:** PP 1:1 {d}KASKAL.KUR; PP 1:16, 1:82, 2:44, 4:13, 4:35 *wet / wēr* (HPM "später"; we keep *uwa-* "came" where the grammar allows, and say so); PP 1:57 *ištarāezzi*; PP 1:65 *waškwiškanzi*; PP 1:92 *parkuwanzi* (HPM "erfüllen"; we `*יטהרו*`); PP 1:138 *kišan*; PP 2:17 (`*שַׂמְתִּי (לבדו)*`); PP 2:44 *peran waḫnu-*; PP 2:75 the Damnaššara; PP 3:14–3:20 (the plague's victims at every age); MP 23 *unuwa-*; GA 1:55 *karšatti … dāi*.

**Parallels for the index:** PP 1:8 – 2 Sam 21:1 (years of famine/plague); 1:11 – 2 Sam 21:1 (the king asks); 1:14, 2:41 – 2 Sam 21:2, Josh 9:19 (the oath to a foreign people); 1:22 – Gen 10:4 (Alašiya / `אֱלִישָׁה`?, [cognate?]); 1:45 – Gen 9:5, 2 Sam 4:11 (blood required); 1:46, 1:63 – 2 Sam 21:1 (the house of blood; required of the heir); 1:56 – Ps 25:17; 1:93 – 2 Sam 21:3 (the restitution asked of the wronged); 1:100 – Lam 5:7 [divergence]; 1:103 – Exod 23:17 (appearing before the god); 1:110 – Jer 31:28; 1:127, 4:90 – Ps 30:10, Isa 38:18 (the dead give the god nothing) [divergence: bread and libation, not praise]; 2:4 – Gen 3:13 (reversed: man asks the gods); 2:35 – Gen 15:18 (Euphrates); 2:40 – Egypt [cognate]; 2:45 – Ezek 17:19 (the broken oath); 2:47 – Amka = `עֵמֶק` [cognate]; 2:81, 2:121 – Lev 16:21 (confession); 2:119 – Exod 20:4 (`פֹּקֵד עֲוֹן אָבֹת עַל בָּנִים`, numbered 20:4 in our text), Ezek 18:2, Lam 5:7 [divergence]; 2:134 – Ps 84:4 (bird and nest) [divergence]; 2:173 – 1 Sam 28:6 (dream, oracle, prophet); 4:12 – Jer 2:27 (the turned back, reversed); 4:41 – 1 Sam 28:6 (no answer); MP 6 – Marduk `מְרֹדָךְ` [cognate], Ps 82:1 (the assembly as a court); MP 24 – Deut 4:2 (not adding, not taking away); MP 33 – Deut 32:8 (the god sets the borders); GA 1:8 – Lev 3:16, Ps 50:13 [divergence]; GA 1:11 – Lev 17:11–12 [divergence: the goddess drinks the blood]; GA 1:25 – 2 Kgs 20:5 (healed, then to the god's house).


### Round 10 run 4, independent review, AR TL PP MP GA
Every entry read against the composite and HPM's German (976 entries), in the order AR, TL, PP, MP, GA. `verify --strict`
0 problems and `check_bible_quotes.py` 0 problems on every key's files after the review; `selftest` 0 failures.

**Lines changed (`>` lines) per key and by kind:**
- **AR – 11:** brackets 8 (1:2 `מוּרְשִׁילִי`, only *mu* restored; 1:4 `אֶל [גבירתי]`, ANA preserved; 1:66 `[מה] זה, אֵלִים,
  [אשר] עשיתם?`, *kwit* restored whole; 1:139 `ול[מוּרְשִׁילִי]` and `כוח` – the name's stem restored, *innarawatar*'s
  preserved; 2:11 `[מתו]`; 3:3 `[מה]`; 3:5 `[עושה]`; 4:18 `עתה […]`); fidelity 2 (1:82 `ולבני האדם – חכמתנו אבדה`: "our"
  makes the logogram plural, HPM "Menschenkindern"; 1:113 `[ארץ] חַתִּי`, KUR restored); mood 1 (2:30 `יאבדו.` without
  `!`: the prohibitive *lē* of 1:122 is lost, and the bare line read as a wish that the good perish).
- **TL – 1:** brackets (1 `ואילו את הלוח [הזה]`: only the pronoun restored).
- **PP – 17:** brackets 13 (1:31 `[היה מוחץ]`: the stem GUL-*aḫḫ* restored, which the draft had left bare on purpose;
  1:79 `את`; 1:82 `[וטקס הדם]`; 1:88 `וגם מאת [הָאֵל]`; 1:135 `אַל ימותו!` – *ak[kanzi]* keeps its stem, so the fixed
  string loses its bracket here; 2:1 `אֵל הַסְּעָרָה`; 2:31 `היו מתים והולכים` (*akki[škantat]*); 2:39 `[הלוח השני]`
  (ŠANU restored whole); 2:64 `התפוסים`; 2:148 `[ואדוניו]` (EN restored); 2:158 `ולָאֵלִים` (only Ù ANA restored, as
  AA 5:11); 6:5 `חַתִּי`; 7:3 `רע`); fidelity 2 (2:107 *=mu* rendered once, not `לי … לי`; 2:110 `אני עושה אותו באיזה
  עניין – בשל המגפה –`: a relative clause leading into 2:111, as 1:3, not a question and answer); person 2 (2:175–2:176
  `והָאֵלִים, אֲדוֹנַי, … יגלו!`: DINGIR.MEŠ is the subject of an imp. 3pl, not `ואתם`).
- **MP – 4:** brackets 3 (5 `[כל] אֵלוֹת אִשְׁתַּר`; 45 `[בימים] ההם`; 48 `[לאבי]`, `[טענה]`); fidelity 1 (6 `מקום האספה, מקום
  הדין, המקום אשר בו`: *AŠRU AŠAR DINI* is two places, not three).
- **GA – 7:** brackets 5 (1:34 `כבשה פטומה`, NIGA preserved; 1:36 `לשרוף`; 1:40 `את [ההוא]`, `[הפרה הפטומה] הזאת`;
  1:47 `[התחליף]`; 2:4 `ללֶלְוַנִי`); fidelity 2 (1:19, 1:52 `(ואַתְּ)`: no *zik* in either line, unlike 1:8).

Total: 40 lines (brackets 30, fidelity 7, tense / mood / person 3). The פירוק bullets of every changed line follow.

**Notes and intros (reserved words, P0 / §H3 and the law, ritual and myth tables):** AR `אשמה`/`יאשימו`/`האשם` (1:81,
1:122), `להבדיל` (1:37), `המקדש` (1:30), `גורלות` (1:86), `בעלת מקצוע` (1:88); PP `בעל דין` ×5 → `צד בדין`, `האשמה` ×6
→ `החטא` / `לתביעה`, `לבעל ולמלך` → `לאיש ולמלך`, `לבעל החוב` → `לנושה`, `השופט` → `הדיין`, `המשפט המפורסם` →
`השורה המפורסמת`, `בהמת קורבן` (1:11); MP `בן לבעל` (51); GA `בעדה` (2:2); intros: PP `בעל דין`, `לבעל`; MP a claim
the lines do not make (`וכל אלה בכל עיר`, removed); GA `נתון למזבח` → `שמור לאל`. Kept: GA 1:8 and 1:11 `מזבח` in notes
that describe the Torah's altar against the goddess eating the fat and drinking the blood; PP 2:19 `נדר` in a note that
explains the reservation; the grammatical `משפט` ("clause") of the intros' standard sentence, as in all Hittite intros.

**The coordinator's decisions:**
- *naḫšaratt-* `יראה` (sg.) / `אימות` (pl.): AR 1:29, TL 31 already `יראה`; PP 2:50 *naḫšariya-* `יָרְאוּ`. **Project 1
  lines changed:** SH 120 `ולי את האימה ואת החוזק…` → `ולי את היראה ואת החוזק בחזרה, אֵלִי, תן!` (its פירוק and
  תרגומים too), and KZ 53's נוסחים quotation of SH 120. SH 55 and KP 42 (`אימות`, plural) stand. `verify SH KZ --strict`
  0 problems.
- *nanna-* `הרחיק`: no line of AR, TL, PP, MP or GA has *nanna-*; nothing to change. (KU 277, another project, still has
  `העביר` for it.)
- P3 checked: *upp(a)-* `העביר` (PP 1:22, GA 1:13, 1:36, 1:47, 1:51), *uwate-* `הביא` (PP 2:65, 2:69, 2:154), *arnu-*
  `הִגִּיעַ` (PP 2:68).

**Left open for the coordinator:**
- SÍSKUR is `מנחה` in AR, TL (and AA, SH, KP) but `טקס` in PP and GA (as the ritual corpus); GA 1:28 "gave no offering"
  and 1:52 "take these offerings" read better with `מנחה`. One word wanted, or a split by sense recorded.
- AR 2:25 *arkamman piddai-* `[מס] הביאו` puts *uwate-*'s `הביא` (P3) on *piddai-*: `העלו מס` or `שילמו מס`?
- The Proposals' fixed strings now differ in brackets only where the copy differs: AR 1:66 `[מה] זה, אֵלִים, [אשר]
  עשיתם?` (PP 2:4, 3:2 unbracketed); PP 1:135 `והם – אַל ימותו!`.
- Gray partial restorations left as drafted (about half the stem preserved): AR 1:14, 4:4 *išt]amaški*; AR 1:54
  *[n]epi[šaš]*; AR 2:20 *kal]ašma*; AR 2:23 *ḫūm]anda*; PP 1:52 *d[ašše]š[t]a*; PP 2:135 *ḫuw[išnuzi]*; PP 4:14
  *ḫa[r(a)kta]*; PP 5:4 *LU]GAL*; MP 42 *[ANŠE].KUR.RA*.
- AR 1:141 *D[UMU-l]atar* `[צאצאים]` (HPM "J[uge]nd"); PP 1:123 *EGIR-an arḫa UL dāi* rendered passive `אינה נלקחת`
  (HPM "nimmt kein Ende"); MP 45 *akta=pat* (the =*pat* unrendered).

## Part AR: parallels index (Muršili II to the Sun-goddess of Arinna, CTH 376)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-AR.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1:7 | `mān=z(a) aruni` | בין שבַּיָּם (אַתְּ), | תהלים קלט:ח | [equivalent] | `אִם אֶסַּק שָׁמַיִם שָׁם אָתָּה וְאַצִּיעָה שְּׁאוֹל הִנֶּךָּ` (תהלים קלט:ח) – כאן האלה היא הנעדרת, ואין היא בכל מקום: צריך לקרוא לה לבוא. |
| 1:24 | `namm[a]=ma[=at=ta] tamēdani KUR-e UL kuwapikki ēšš[a]nzi` | ואילו עוד – [לך] בארץ אחרת בשום מקום לא עושים [אותם]. | שמואל ב ז:כג | [divergence] | `וּמִי כְעַמְּךָ כְּיִשְׂרָאֵל גּוֹי אֶחָד בָּאָרֶץ` (שמואל ב ז:כג) – גם כאן עם אחד לבדו עובד את האל כראוי, אבל הטיעון הפוך: לא האל בחר בעם, אלא העם הוא היחיד שמאכיל את האל, ולכן כדאי לאל לשמור עליו. |
| 1:32 | `nu=tta=kkan ŠUM-an lamnaš ištarna nakkī` | ושמך בין השמות נכבד, | תהלים ח:ב | [equivalent] | `מָה אַדִּיר שִׁמְךָ בְּכָל הָאָרֶץ` (תהלים ח:ב). |
| 1:36 | `namma=ta=kkan damāiš DINGIR-LUM nakkiš šallišš=a UL ēšzi` | ועוד – אֵל אחר, נכבד וגם גדול ממך, אינו. | שמות טו:יא | [equivalent] | `מִי כָמֹכָה בָּאֵלִם` (שמות טו:יא) – השאלה הרטורית של המקרא היא כאן חיווי. |
| 1:47 | `nu=z(a) KUR-eaš ḫūmandaš attaš annaš zik` | של כל הארצות – אב ואם אַתְּ. | תהלים כז:י | [equivalent] | `כִּי אָבִי וְאִמִּי עֲזָבוּנִי` (תהלים כז:י) – אבל כאן האלה עצמה היא האב והאם. |
| 1:54 | `[nu=ka]n [n]epi[šaš] KÁ-uš zik=pat aššanuwanz(a) [ ... ša]rrišketta` | ואת שערי [השמים] אַתְּ עצמך, *המטופחת*, […] חוצה. | תהלים עח:כג | [equivalent] | `וְדַלְתֵי שָׁמַיִם פָּתָח` (תהלים עח:כג) – שם הדלתות נפתחות למן; כאן השמש עוברת בשערים. |
| 1:62 | `nu {m}murši-DINGIR-LIM-in LUGAL-[u]n ḫanda[ntan] ARAD-KA {d}UTU {URU}arinna kiššart(a) ḫar(a)[k]` | ואת מוּרְשִׁילִי, המלך, את עבדך הישר, אֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה, החזיקי ביד! | ישעיהו מב:ו | [equivalent] | `קְרָאתִיךָ בְצֶדֶק וְאַחְזֵק בְּיָדֶךָ` (ישעיהו מב:ו) – אבל כאן המלך מבקש מן האלה להחזיק בידו, לא האל מבטיח זאת. |
| 1:64 | `nu {d}UTU {URU}arinna GEŠTU-[an] parā l[ag]ān ḫar(a)k` | אֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה, הַטִּי אָזְנֵךְ! | דניאל ט:יח | [equivalent] | `הַטֵּה אֱלֹהַי אָזְנְךָ וּשְׁמָע` (דניאל ט:יח) – אותו צירוף; ST 1:20 משווה אליו. |
| 1:69 | `namma ANA D[INGIR{MEŠ}] {NINDA}ḫaršin [{DUG}išp]anduzi=ya UL kwiški iyazi` | ועוד – לָאֵלִים חלה וגם כלי־נסך אף אחד אינו עושה. | תהלים קטו:יז | [equivalent] | `לֹא הַמֵּתִים יְהַלְלוּ יָהּ` (תהלים קטו:יז) – אותו טיעון: המתים אינם עובדים את האל. אבל הטיעון החתי מעשי: אין מי שיאפה ויביא. |
| 1:82 | `n=ašta ANA DUMU.LÚ.U19.LU ḫattatar=šummit ḫar(a)[kt]a` | ולבני האדם – חכמתנו אבדה. | ישעיהו כט:יד | [equivalent] | `וְאָבְדָה חָכְמַת חֲכָמָיו` (ישעיהו כט:יד) – שם האל מאבד את החכמה כעונש; כאן בני האדם מודים שאינם יודעים מה חטאו. |
| 1:86 | `nu naššu DINGIR{MEŠ}-niyanz(a) weddu` | או שאחוז־אֵלִים יבוא | שמואל א כח:ו | [equivalent] | `וַיִּשְׁאַל שָׁאוּל בַּיהוָה וְלֹא עָנָהוּ יְהוָה גַּם בַּחֲלֹמוֹת גַּם בָּאוּרִים גַּם בַּנְּבִיאִם` (שמואל א כח:ו) – גם שם שלוש דרכי גילוי, ובהן החלום והנביא. |
| 1:93 | `kēzz(a)=ma=at kururanz(a) tamašta` | ואילו מצד זה – האויב לחץ אותה. | דברים לב:כה | [equivalent] | `מִחוּץ תְּשַׁכֶּל חֶרֶב וּמֵחֲדָרִים אֵימָה` (דברים לב:כה) – מכה כפולה, מבחוץ ומבפנים. |
| 1:99 | `[n]u KUR {URU}ḫatti idālauwanni šanḫiš[k]anzi` | ואת ארץ חַתִּי לרעה דורשים, | תהלים לח:יג | [equivalent] | `וְדֹרְשֵׁי רָעָתִי דִּבְּרוּ הַוּוֹת` (תהלים לח:יג). |
| 1:102 | `nu=ššan ḫinkan kurur gaštan idālun tapaššan ANA KUR {URU}mittanni Ù ANA KUR {URU}arzauwa tarnatten` | ואת המגפה, האיבה, הרעב, הקדחת הרעה – אֶל ארץ מִיתַּנִּי ואֶל ארץ אַרְזַוָה שַׁלְּחוּ! | תהלים עט:ו | [equivalent] | `שְׁפֹךְ חֲמָתְךָ אֶל הַגּוֹיִם אֲשֶׁר לֹא יְדָעוּךָ` (תהלים עט:ו) – גם שם הבקשה להפנות את הזעם אל הגויים, וגם שם הטיעון הוא שהם אינם עובדים את האל. |
| 1:113 | `karū=ya [KUR {U]}RUKÙ.BABBAR-ti IŠTU {d}UTU {URU}arinna araḫzenaš A[N]A KUR.KUR{ḪI.A}-TIM UR.MAḪ mān šarḫišket` | וגם לפנים [ארץ] חַתִּי, מאת אֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה, על הארצות החיצוניות כמו אריה הייתה מסתערת, | במדבר כג:כד | [equivalent] | `הֶן עָם כְּלָבִיא יָקוּם וְכַאֲרִי יִתְנַשָּׂא` (במדבר כג:כד). |
| 1:119 | `nu=z(a) DINGIR-LUM tuel ŠUM-KA <lē> tepšanuši` | ואַתְּ, אֵלָה, את שמך שלך ⟨אַל⟩ תשפילי! | תהלים קטו:ב | [equivalent] | `לָמָּה יֹאמְרוּ הַגּוֹיִם אַיֵּה נָא אֱלֹהֵיהֶם` (תהלים קטו:ב) – הטיעון של שם האל: אם חַתִּי תיפול, שמה של האלה ירד. בדומה: במדבר יד:טו–טז. |
| 1:122 | `n=ašta lē āššawēš idālauwaš anda ḫarkanzi` | אַל יאבדו הטובים עם הרעים! | בראשית יח:כג | [equivalent] | `הַאַף תִּסְפֶּה צַדִּיק עִם רָשָׁע` (בראשית יח:כג) – אותו טיעון בדיוק, וגם ההמשך: אם החוטא הוא עיר אחת או איש אחד (1:123–1:125). אבל אַבְרָהָם מבקש להציל את העיר כולה בזכות הטובים שבה; מוּרְשִׁילִי מבקש שהאל ימצא את החוטא וישמיד אותו לבדו. |
| 1:125 | `nu DINGIR{MEŠ} apūn=pat 1-an ḫarn[ikten]` | אֵלִים, את האחד ההוא בלבד השמידו! | במדבר טז:כב | [equivalent] | `הָאִישׁ אֶחָד יֶחֱטָא וְעַל כָּל הָעֵדָה תִּקְצֹף` (במדבר טז:כב). |
| 1:129 | `nu KUR {URU}ḫatti EGIR-pa k[aruwiliatta … ]` | וארץ חַתִּי בחזרה [כבימי קדם …] | איכה ה:כא | [equivalent] | `חַדֵּשׁ יָמֵינוּ כְּקֶדֶם` (איכה ה:כא). |
| 1:134 | `nu idālun tapaššan ḫinkan gaštan {d}UTU {URU}arinna GAŠAN-YA apēdaš ANA KUR.KUR{ḪI.A} {LÚ}KÚR pāi` | ואת הקדחת הרעה, המגפה, הרעב – אֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה, גבירתי – לארצות האויב ההן תני! | ירמיהו י:כה | [equivalent] | `שְׁפֹךְ חֲמָתְךָ עַל הַגּוֹיִם אֲשֶׁר לֹא יְדָעוּךָ` (ירמיהו י:כה). |
| 1:139 | `nu ANA {m}m[uršil]i ARAD-KA TI-tar ḫattulatar i[nna]rauwātar ŠA EGIR.UD-MI ZI-a[š lal]ukkiman [M]U{KAM} GÍD.DA=ya peški` | ול[מוּרְשִׁילִי], עבדך, חיים, בריאות, כוח, את מקור האור של הנפש של הימים הבאים ושנים ארוכות תני! | תהלים כא:ה | [equivalent] | `חַיִּים שָׁאַל מִמְּךָ נָתַתָּה לּוֹ אֹרֶךְ יָמִים עוֹלָם וָעֶד` (תהלים כא:ה) – ברכת המלך. |
| 1:141 | `nu=šši D[UMU-l]atar [ … ] DUMU.MUNUS{MEŠ} ḫaššuš ḫanzaššu[š] peški` | ולו [צאצאים] […] בנות, נכדים, נינים תני! | בראשית נ:כג | [equivalent] | `וַיַּרְא יוֹסֵף לְאֶפְרַיִם בְּנֵי שִׁלֵּשִׁים` (בראשית נ:כג). |
| 1:143 | `nu=šši ḫalkiyaš {GIŠ}[GE]ŠTIN-aš [ … ]-aš GU4-aš UDU-aš ANŠE.KUR.RA-aš [DUMU.LÚ.U19.L]U-aš [m]i[y]atar peš[k]i` | ולו את הצמיחה של התבואה, של הגפן, של […], של השוורים, של הצאן, של הסוסים, של [בני האדם] תני! | דברים כח:ד | [equivalent] | `בָּרוּךְ פְּרִי בִטְנְךָ וּפְרִי אַדְמָתְךָ וּפְרִי בְהֶמְתֶּךָ` (דברים כח:ד). |
| 1:145 | `[nu]=šši KUR.[K]UR{ḪI.A} {LÚ}KÚR [ŠAPAL GÌR{MEŠ}-Š]U zikki` | ולו את ארצות האויב [תחת רגליו] שימי! | תהלים ח:ז | [equivalent] | `כֹּל שַׁתָּה תַחַת רַגְלָיו` (תהלים ח:ז). |
| 1:155 | `nu panku[š] apāt ē[šd]u ḫalzai` | והקהל קורא: "יהיה זה!" | דברים כז:טו | [equivalent] | `וְעָנוּ כָל הָעָם וְאָמְרוּ אָמֵן` (דברים כז:טו). |
| 2:21 | `É.DINGIR{MEŠ}=ya šarwaer` | וגם את בתי הָאֵלִים בזזו, | תהלים עד:ז | [equivalent] | `שִׁלְחוּ בָאֵשׁ מִקְדָּשֶׁךָ` (תהלים עד:ז) – גם שם האויב פוגע בבית האל, וגם שם הטענה היא שהפגיעה באל עצמו. |


## Part TL: parallels index (Muršili II to Telipinu, CTH 377)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-TL.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 10 | `kinuna=tta šanezziš waršulaš {GIŠ}ERIN-anz(a) Ì-anz(a) kallišdu` | ועתה אותך הריח הנעים, הארז, השמן יזמן! | תהלים קמא:ב | [equivalent] | `תִּכּוֹן תְּפִלָּתִי קְטֹרֶת לְפָנֶיךָ` (תהלים קמא:ב) – הריח עולה אל האל; אבל כאן הריח אינו מלווה את הדברים, אלא מושך את האל לבוא. |
| 47 | `IŠTU KUR {URU}ḫatti=ma=kan idalun ta[pašan] ḫinkan kaštan māšann=a a[rḫa … ]` | ואילו מארץ חַתִּי את [הקדחת] הרעה, המגפה, הרעב וגם הארבה הלאה […] | מלכים א ח:לז | [equivalent] | `רָעָב כִּי יִהְיֶה בָאָרֶץ דֶּבֶר כִּי יִהְיֶה שִׁדָּפוֹן יֵרָקוֹן אַרְבֶּה חָסִיל` (מלכים א ח:לז) – אותה רשימה של רעות, בבקשת מלך. |
| 50 | `kwedaš12=ma=z šumenzan É{ḪI.A} DINGIR{MEŠ}-KUNU arḫa warnummanzi ilališkanzi` | ואילו אלה שאת בתי הָאֵלִים שלכם לשרוף משתוקקים, | תהלים עד:ז | [equivalent] | `שִׁלְחוּ בָאֵשׁ מִקְדָּשֶׁךָ` (תהלים עד:ז). |
| 56 | `[nu ḫa]lkiyaš {GIŠ}GEŠTIN-aš {GIŠ}šēšannaš GU4{ḪI.A}-aš UDU{ḪI.A}-aš UZ6{ḪI.A}-[aš] ŠAḪ-aš ANŠE.GÌR.NUN.NA{ḪI.A}-aš ANŠE …` | ואת הצמיחה של הימים הבאים – של התבואה, של הגפן, של עצי הפרי, של השוורים, של הצאן, של העזים, של החזירים, של הפרדות, של הס … | דברים כח:ד | [equivalent] | `בָּרוּךְ פְּרִי בִטְנְךָ וּפְרִי אַדְמָתְךָ וּפְרִי בְהֶמְתֶּךָ` (דברים כח:ד). |
| 58 | `ḫēmušš=a u[wandu]` | וגם הגשמים [יבואו]! | ויקרא כו:ד | [equivalent] | `וְנָתַתִּי גִשְׁמֵיכֶם בְּעִתָּם` (ויקרא כו:ד) – שם האל מבטיח; כאן מבקשים מאל הצמיחה. |


## Part PP: parallels index (the Plague Prayers, CTH 378)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-PP.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1:8 | `nu kāš MU-20{KAM}` | וזו – השנה העשרים. | שמואל ב כא:א | [equivalent] | `וַיְהִי רָעָב בִּימֵי דָוִד שָׁלֹשׁ שָׁנִים שָׁנָה אַחֲרֵי שָׁנָה` (שמואל ב כא:א) – פורענות של שנים רבות, שסיבתה תתגלה בשבועה שהופרה. |
| 1:11 | `IŠTU DINGIR-LIM=ya ariyanu[n]` | וגם מאת הָאֵל שאלתי באות, | שמואל ב כא:א | [equivalent] | `וַיְבַקֵּשׁ דָּוִד אֶת פְּנֵי יְהוָה` (שמואל ב כא:א) – גם שם הרעב מביא את המלך לשאול, והתשובה מצביעה על דם ושבועה. |
| 1:14 | `nu=šši=k[an {URU}ḫat]tušaš DUMU{MEŠ} LUGAL BELU{ḪI.A} UGULA LÚ{M[}EŠ] LIM-TUM {LÚ.MEŠ}DUGUD ÉRIN{MEŠ}=ya ANŠE.KUR.RA{ḪI. …` | לו נשבעו בני המלך של חַתּוּשָׁה, האדונים, ממוני האלף, הנכבדים וגם אנשי הצבא והסוסים – כולם. | שמואל ב כא:ב | [equivalent] | `וּבְנֵי יִשְׂרָאֵל נִשְׁבְּעוּ לָהֶם` (שמואל ב כא:ב) – שבועת העם, שהפרתה בידי המלך הקודם מביאה פורענות על הדור הבא. |
| 1:22 | `n=aš I[N]A KUR {URU}alašiya uper` | ואותם אֶל ארץ אַלַשִׁיָּה העבירו. | בראשית י:ד | [cognate?] | `וּבְנֵי יָוָן אֱלִישָׁה וְתַרְשִׁישׁ` (בראשית י:ד) – רבים מזהים את `אֱלִישָׁה` עם אַלַשִׁיָּה; זיהוי שנוי במחלוקת. |
| 1:45 | `[ ... ]=ya=z(a) apun AWAT {m}dutḫaliya TUR-RI ANA ABI-YA kinun appezz[iyaz] anda šanḫ(a)tten` | […] וגם את דבר תּוּדְחַלִיָּה הצעיר ההוא – באבי עתה, באחרונה, דרשתם. | בראשית ט:ה; שמואל ב ד:יא | [equivalent] | `וְאַךְ אֶת דִּמְכֶם לְנַפְשֹׁתֵיכֶם אֶדְרֹשׁ` (בראשית ט:ה); `וְעַתָּה הֲלוֹא אֲבַקֵּשׁ אֶת דָּמוֹ מִיֶּדְכֶם` (שמואל ב ד:יא) – האל דורש דם; כאן הדרישה היא של כל אֵלֵי השבועה, והיא באה בעיכוב. |
| 1:46 | `nu=kan ABU-YA I[ŠT]U ŠA {m}dutḫaliya išḫana[z ... ]` | ואבי – מן הדם של תּוּדְחַלִיָּה […] | שמואל ב כא:א | [equivalent] | `אֶל שָׁאוּל וְאֶל בֵּית הַדָּמִים` (שמואל ב כא:א). |
| 1:56 | `N[Í.T]E-az=ma=z(a) pittuliyan UL [ … ]` | ואילו מן הגוף – את המצוקה לא […] | תהלים כה:יז | [equivalent] | `מִמְּצוּקוֹתַי הוֹצִיאֵנִי` (תהלים כה:יז) – המצוקה של הדובר; כאן היא מצוקת "הגוף". |
| 1:63 | `[ ... d]ān apa[t] ēšḫar UL manqa EGIR-an š[an(a)ḫ- … ]` | […] [פעם שנייה] את הדם ההוא בשום אופן לא [דרשתם] אחריו. | שמואל ב כא:א | [equivalent] | `עַל אֲשֶׁר הֵמִית אֶת הַגִּבְעֹנִים` (שמואל ב כא:א) – גם שם הדם נדרש בימי היורש, לא בימי שאול. |
| 1:93 | `ammu[qq]=a šumāš ANA DINGIR{MEŠ} EN{MEŠ}-Y[A] šarnikziel maškann=a KUR-e [ÚŠ-n]i šer šarninkiškemi` | וגם אני – לכם, אֵלִים, אֲדוֹנַי, פיצוי וגם תשורה בעבור הארץ, בשל [המגפה], אני מפצה. | שמואל ב כא:ג | [equivalent] | `מָה אֶעֱשֶׂה לָכֶם; וּבַמָּה אֲכַפֵּר` (שמואל ב כא:ג) – המלך שואל את הנפגעים איזה פיצוי יסיר את החטא. |
| 1:100 | `n=at ammuqq=a IŠTU É-TI-YA šarnikzilaz maškanna[z] šarnenkiškemi` | גם אני – אותו, מביתי, בפיצוי ובתשורה, אני מפצה. | איכה ה:ז | [divergence] | `אֲבֹתֵינוּ חָטְאוּ ְאֵינָם (וְאֵינָם) אֲנַחְנוּ (וַאֲנַחְנוּ) עֲוֹנֹתֵיהֶם סָבָלְנוּ` (איכה ה:ז) – הבנים נושאים את חטא האבות; כאן הבן לא רק נושא אלא משלם פיצוי, כצד בדין. |
| 1:103 | `nu=š[maš=k]an uwaḫḫaru` | ואֵרָאֶה לפניכם! | שמות כג:יז | [equivalent] | `שָׁלֹשׁ פְּעָמִים בַּשָּׁנָה יֵרָאֶה כָּל זְכוּרְךָ` (שמות כג:יז) – "להיראות" לפני האל באותו מבנה של בינוני־סביל מן "ראה". |
| 1:110 | `karū=at arḫa eker` | לפנים הם מתו כליל. | ירמיהו לא:כח | [equivalent] | `אָבוֹת אָכְלוּ בֹסֶר; וְשִׁנֵּי בָנִים תִּקְהֶינָה` (ירמיהו לא:כח) – הדור החוטא מת, והבנים סובלים; מוּרְשִׁילִי טוען כנגד זה כמו בית דין: האשמים מתו, והחוב כבר שולם. |
| 1:127 | `nu=šmaš namma NINDA.GUR4.RA išpantu[zzi=ya] U[L] kwiški kwitki pāi` | לכם עוד לחם עבה וגם כלי־נסך אף אחד דבר לא ייתן. | תהלים ל:י; ישעיהו לח:יח | [equivalent] | `מַה בֶּצַע בְּדָמִי בְּרִדְתִּי אֶל שָׁחַת: הֲיוֹדְךָ עָפָר` (תהלים ל:י); `כִּי לֹא שְׁאוֹל תּוֹדֶךָּ מָוֶת יְהַלְלֶךָּ` (ישעיהו לח:יח) – גם שם המת אינו מועיל לאלוהיו. |
| 1:127 | `nu=šmaš namma NINDA.GUR4.RA išpantu[zzi=ya] U[L] kwiški kwitki pāi` | לכם עוד לחם עבה וגם כלי־נסך אף אחד דבר לא ייתן. | – | [divergence] | שם חסר המת את ההודיה והשבח; כאן חסרים לָאֵלִים הלחם והנסך – המזון עצמו. |
| 2:4 | `kī=wa kwit iyatten` | מה זה אשר עשיתם? | בראשית ג:יג | [equivalent] | `מַה זֹּאת עָשִׂית` (בראשית ג:יג) – בשאלה הזאת שואל האל את האשה; כאן האדם שואל את הָאֵלִים, כצד בדין. |
| 2:35 | `1 ṬUPPU Š[A SISKUR ŠA {ÍD}māla]` | לוח אחד – [של טקס נהר מָלָה]: | בראשית טו:יח | [equivalent] | `עַד הַנָּהָר הַגָּדֹל נְהַר פְּרָת` (בראשית טו:יח) – אותו נהר בשם אחר; גם שם הנהר הוא גבול של הבטחה ושבועה. |
| 2:40 | `LÚ{MEŠ} {URU}kuruštamma maḫḫan {d}10 {URU}ḫatti INA KUR {URU}mizri pē[d]aš` | את אנשי קוּרוּשְׁתַּמָּה – כיצד אֵל הַסְּעָרָה של חַתִּי נשא אותם אֶל ארץ מִצְרַיִם, | – | [cognate] | `מִצְרַיִם` – שם המקרא (Mizri, האכדית *Miṣri*). |
| 2:41 | `nu=šmaš {d}IM {URU}ḫatti maḫḫan išḫiūl ANA LÚ{MEŠ} {URU}ḫatti menaḫḫanda iyat` | וכיצד אֵל הַסְּעָרָה של חַתִּי עשה להם חובה מול אנשי חַתִּי, | שמואל ב כא:ב; יהושע ט:יט | [equivalent] | `וּבְנֵי יִשְׂרָאֵל נִשְׁבְּעוּ לָהֶם` (שמואל ב כא:ב); `אֲנַחְנוּ נִשְׁבַּעְנוּ לָהֶם בַּיהוָה אֱלֹהֵי יִשְׂרָאֵל; וְעַתָּה לֹא נוּכַל לִנְגֹּעַ בָּהֶם` (יהושע ט:יט) – שבועה בשם האל לעם זר, שחייבת גם את הדורות הבאים. |
| 2:45 | `nu=kan NIŠ DINGIR-LIM LÚ{MEŠ} {URU}ḫatti ḫūdāk šarriyēr` | ואת שבועת הָאֵל אנשי חַתִּי חצו חִישׁ. | יחזקאל יז:יט | [equivalent] | `וּבְרִיתִי אֲשֶׁר הֵפִיר` (יחזקאל יז:יט) – הפרת שבועה שנשבעה בשם האל, והעונש בא מן האל. |
| 2:47 | `nu ZAG {KUR}mizri {KUR}amga wal(a)ḫḫer` | ומחצו את גבול מִצְרַיִם, את ארץ אַמְקָה. | – | [cognate] | אַמְקָה = `עֵמֶק` (שם מקום שמי, "העמק"). |
| 2:81 | `nu=z(a)=kan kāša [ … waš]tul tarnaḫḫun` | והנה […] את [החטא] שִׁלַּחְתִּי: | ויקרא טז:כא | [equivalent] | `וְהִתְוַדָּה עָלָיו אֶת כָּל עֲוֹנֹת בְּנֵי יִשְׂרָאֵל` (ויקרא טז:כא) – הודאה בחטאי אחרים; כאן הבן מודה בחטא אביו. |
| 2:119 | `ŠA ABU-ŠU=kan waštul ANA DUMU-ŠU ari` | חטא אביו אֶל בנו מגיע. | שמות כ:ד; יחזקאל יח:ב; איכה ה:ז | [equivalent] | `פֹּקֵד עֲוֹן אָבֹת עַל בָּנִים` (שמות כ:ד); `אָבוֹת יֹאכְלוּ בֹסֶר וְשִׁנֵּי הַבָּנִים תִקְהֶינָה` (יחזקאל יח:ב); `אֲבֹתֵינוּ חָטְאוּ ְאֵינָם (וְאֵינָם) אֲנַחְנוּ (וַאֲנַחְנוּ) עֲוֹנֹתֵיהֶם סָבָלְנוּ` (איכה ה:ז). |
| 2:119 | `ŠA ABU-ŠU=kan waštul ANA DUMU-ŠU ari` | חטא אביו אֶל בנו מגיע. | – | [divergence] | בתורה האל הוא ה"פוקד"; כאן החטא עצמו "מגיע", כמו דבר שנע מעצמו (1:49). יחזקאל דוחה את הכלל; מוּרְשִׁילִי מקבל אותו ומבקש לשלם. |
| 2:121 | `n=at=z(a)=kan kāša ANA {d}10 {URU}ḫa[t]ti EN-YA Ù ANA DINGIR{MEŠ} BELU{MEŠ}-YA peran tarnan ḫarmi` | והנה אותו – לאֵל הַסְּעָרָה של חַתִּי, אדוני, ולָאֵלִים, אֲדוֹנַי – לפניהם שִׁלַּחְתִּי: | ויקרא טז:כא | [equivalent] | `וְהִתְוַדָּה עָלָיו אֶת כָּל עֲוֹנֹת בְּנֵי יִשְׂרָאֵל` (ויקרא טז:כא) – ההודאה (2:81). |
| 2:134 | `MUŠEN-iš=z(a)=kan {GIŠ}taptappan EGIR-pa ēpzi` | הצפור – את הקן בחזרה היא תופסת, | תהלים פד:ד | [equivalent] | `גַּם צִפּוֹר מָצְאָה בַיִת וּדְרוֹר קֵן לָהּ … אֶת מִזְבְּחוֹתֶיךָ` (תהלים פד:ד) – גם שם הצפור והקן הם בית האל, מקלט המשורר. |
| 2:134 | `MUŠEN-iš=z(a)=kan {GIŠ}taptappan EGIR-pa ēpzi` | הצפור – את הקן בחזרה היא תופסת, | – | [divergence] | בתהלים זו שמחה של מי ששוכן בבית; כאן זו בריחה של מי שנרדף. |
| 2:173 | `n=at=š(a)maš šuppaya šeškiškanzi` | והם לכם בקדושה שוכבים. | שמואל א כח:ו | [equivalent] | `וַיִּשְׁאַל שָׁאוּל בַּיהוָה וְלֹא עָנָהוּ יְהוָה גַּם בַּחֲלֹמוֹת גַּם בָּאוּרִים גַּם בַּנְּבִיאִם` (שמואל א כח:ו) – אותן שלוש דרכים: חלום, אות (אורים), נביא. |
| 4:12 | `nu=z(a)=kan DINGIR{MEŠ} EN{MEŠ} antuḫšanni i[škiš]a waḫnut[ten]` | ואתם, אֵלִים, אדונים, לאוכלוסייה את [הגב] סובבתם. | ירמיהו ב:כז | [equivalent] | `כִּי פָנוּ אֵלַי עֹרֶף וְלֹא פָנִים` (ירמיהו ב:כז) – הפניית העורף; כאן הָאֵלִים הם שמפנים את גבם אֶל בני האדם. |
| 4:41 | `nu šumeš DINGIR{MEŠ} EN{MEŠ}-YA ariyašešnaz ammuqq=a UL wemiyanun` | ואתכם, אֵלִים, אֲדוֹנַי, באות גם אני לא מצאתי. | שמואל א כח:ו | [equivalent] | `וְלֹא עָנָהוּ יְהוָה גַּם בַּחֲלֹמוֹת גַּם בָּאוּרִים גַּם בַּנְּבִיאִם` (שמואל א כח:ו) – האל שאינו עונה לשואל. |
| 4:90 | `nu šumeš DINGIR{MEŠ} kwēz EGIR-pa taninumi` | אתכם, אֵלִים, במה בחזרה אסדר? | תהלים ל:י | [equivalent] | `מַה בֶּצַע בְּדָמִי בְּרִדְתִּי אֶל שָׁחַת` (תהלים ל:י) – (1:127). |


## Part MP: parallels index (a prayer of Muršili II, CTH 379)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-MP.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 6 | `taknaš {d}UTU-uš {d}lelwaniš {d}pirwaš {d}AMAR.UT[U] {d}iyarriš {d}ḫašammeli[š] {d}gulšuš {d}MAḪ{ḪI.A} DINGIR{MEŠ} LÚ{ME …` | אֵלַת־הַשֶּׁמֶשׁ שֶׁל הָאֲדָמָה, לֶלְוַנִי, פִּירְוָה, מַרְדּוּךְ, אִיַּרִּי, חַשַּׁמֶּלִי, גּוּלְשֶׁשׁ, אֵלוֹת־הָאֵם, כ … | – | [cognate] | `מְרֹדָךְ` – שם האל של בָּבֶל במקרא. |
| 6 | `taknaš {d}UTU-uš {d}lelwaniš {d}pirwaš {d}AMAR.UT[U] {d}iyarriš {d}ḫašammeli[š] {d}gulšuš {d}MAḪ{ḪI.A} DINGIR{MEŠ} LÚ{ME …` | אֵלַת־הַשֶּׁמֶשׁ שֶׁל הָאֲדָמָה, לֶלְוַנִי, פִּירְוָה, מַרְדּוּךְ, אִיַּרִּי, חַשַּׁמֶּלִי, גּוּלְשֶׁשׁ, אֵלוֹת־הָאֵם, כ … | תהלים פב:א | [equivalent] | אספת האלים כבית דין ↔ `אֱלֹהִים נִצָּב בַּעֲדַת אֵל בְּקֶרֶב אֱלֹהִים יִשְׁפֹּט` (תהלים פב:א). |
| 24 | `ed[ani=ma=k]an ANA ṬUPPI me[miyan] amm[uk a]nda UL kwink[i] teḫḫ[u]n` | ואילו אֶל הלוח ההוא [דבר] כלשהו אני לא שַׂמְתִּי פנימה, | דברים ד:ב | [equivalent] | `לֹא תֹסִפוּ עַל הַדָּבָר … וְלֹא תִגְרְעוּ מִמֶּנּוּ` (דברים ד:ב) – הנוסחה של שמירת נוסח כתוב; כאן היא שבועת חפות של מי שמחזיק בלוח החוזה. |
| 33 | `nu=nnaš IŠTU {d}IM-ya kwiē[š] ZAG{ḪI.A} tiyanteš` | והגבולות אשר מאת אֵל הַסְּעָרָה גם לנו הוצבו – | דברים לב:ח | [equivalent] | `בְּהַנְחֵל עֶלְיוֹן גּוֹיִם … יַצֵּב גְּבֻלֹת עַמִּים` (דברים לב:ח) – האל המציב את גבולות העמים. |


## Part GA: parallels index (for Gaššuliyawiya, CTH 380)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-GA.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1:8 | `nu=z(a) zik DINGIR-LUM apel ŠA [{GU4}ÁB.NIGA ... ] {UZU}Ì ēt` | ואַתְּ, אֵלָה, את השומן של [הפרה הפטומה] ההיא אִכְלִי! | ויקרא ג:טז | [divergence] | `כָּל חֵלֶב לַיהוָה` (ויקרא ג:טז) – החלב נשרף לאל על המזבח; כאן האלה אוכלת אותו. |
| 1:8 | `nu=z(a) zik DINGIR-LUM apel ŠA [{GU4}ÁB.NIGA ... ] {UZU}Ì ēt` | ואַתְּ, אֵלָה, את השומן של [הפרה הפטומה] ההיא אִכְלִי! | תהלים נ:יג | [equivalent] | `הַאוֹכַל בְּשַׂר אַבִּירִים; וְדַם עַתּוּדִים אֶשְׁתֶּה` (תהלים נ:יג) – שם האל שואל בתמיהה אם הוא אוכל ושותה; כאן האלה מוזמנת לאכול ולשתות ממש. |
| 1:11 | `[ ... ni]k` | […] [רְוִי]! | ויקרא יז:יא; ויקרא יז:יב | [divergence] | `כִּי נֶפֶשׁ הַבָּשָׂר בַּדָּם הִוא … לְכַפֵּר עַל נַפְשֹׁתֵיכֶם` (ויקרא יז:יא); `כָּל נֶפֶשׁ מִכֶּם לֹא תֹאכַל דָּם` (ויקרא יז:יב) – בתורה הדם אסור למאכל ונתון למזבח; כאן האלה שותה אותו. |
| 1:25 | `nu wezzi DUMU.MUNUS.GAL zilatiya tuk DINGIR-LAM walliškezzi` | ובעתיד, לאחר זמן, הבת הגדולה אותך, הָאֵלָה, תשבח, | מלכים ב כ:ה | [equivalent] | `הִנְנִי רֹפֶא לָךְ בַּיּוֹם הַשְּׁלִישִׁי תַּעֲלֶה בֵּית יְהוָה` (מלכים ב כ:ה) – רפואה שאחריה עלייה לבית האל. |
