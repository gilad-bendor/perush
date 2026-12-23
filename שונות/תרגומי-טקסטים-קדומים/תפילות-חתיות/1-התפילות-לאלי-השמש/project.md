# The Middle Hittite prayers to the Sun-deities

Project of `../` (the Hittite prayers), created 2026-12-21 by Round 10 run 4. Tool: `tools/hittite_tools.py` keys
ST SH KZ KP AA (read `../corpus.md`, `../renderings.md`, `../translator-brief--prayers.md`).

## Scope and base
See `../corpus.md` (the table of keys, the scope rule, the labels). Base: HPM "Hymnen und Gebete" (E. Rieken et al.,
CC BY-SA 4.0), `../../sources/HPM/GEBET--CTH-<n>/`; rank 3: HPM's German (`tr KEY`, after drafting). Word glosses:
TLHdig 0.3 (`../../sources/TLHdig/CTH-<n>/`).

## Open decisions
(none yet)

## Progress
- SH 1–119 drafted by Round 10 run 4 translator 1 (stopped by the quota); SH 120–211, the SH intro file and the SH notes' prose revision by translator 2 (2026-12-22). `verify SH --strict`: 0 problems.
- ST whole (1:1–1:90, 2:1–2:11) and its intro file drafted by translator 2 (2026-12-22). `verify ST --strict`: 0 problems.
- KZ whole (1–103) and its intro file drafted by translator 2 (2026-12-22). `verify KZ --strict`: 0 problems. Not reviewed yet.
- KP whole (2–114; clause 1, which `hpm2md.py` had dropped, added 2026-12-23) and its intro file drafted by translator 2 (2026-12-22). `verify KP --strict`: 0 problems.
- AA whole (1:1–1:92 and the parallel editions 2:1–17:5, 256 entries) and its intro file drafted by translator 2 (2026-12-22). `verify AA --strict`: 0 problems. The four gate escapes of SH removed after the coordinator's gate fixes.

## Proposals

### Round 10 run 4, translator 2 (successor of translator 1), SH 120–211 + ST + KZ
Translator 1 drafted SH 1–119 and was stopped by the quota before writing Proposals; this section covers its fixed
strings too (taken from its saved lines, kept unchanged except where listed under "Changed").

**Fixed strings of SH (the model that KP, AR 1 and KZ reuse; copy byte for byte where the Hittite is the same –
`data KP` / `data AR` print the SH Hebrew beside each "identical" / "similar" line):**
- the address: `אֵל הַשֶּׁמֶשׁ, אדוני, אדון הדין הישר, מלך השמים והארץ` (SH 1); `אדון הדין – אתה.` (SH 21, = KP 11);
  `אדון הניהול הישר – אתה.` (SH 18); `אֵל הַשֶּׁמֶשׁ, המלך הרם` (*šarku LUGAL-ue*, SH 15–16, 54); `אֵל הַשֶּׁמֶשׁ, הבוגר
  במלואו, בן נִינְגַּל,` (SH 10; KZ 69 adds `[של סִין] ושל נִינְגַּל`);
- *zik=pat* `אתה עצמך`, *tuk=pat* `לך עצמך` (every hymn line); *kāša* `הנה`; the iterative present of the god's deeds →
  participle (`אתה עצמך … דן / מפצה / שָׂם`);
- `בן־האדם, עבדך` (*DUMU.(NAM.)LÚ.U₁₉.LU ARAD-KA*); *DUMU.NAM.LÚ.U₁₉.LU-UTTI* `בני האדם` (SH 74, 157);
  *dandukišnaš DUMU* `בן התמותה` (KZ 36, 38, 97: new);
- the hymn's verbs: *ḫanna-* `דן` (mid. `נדון`), *ḫanneššar* `דין`, *šarnink-* `פיצה` (`מפצה`), *kattawatar* `קובלנה`,
  *kappuwai-* `דאג` ("care", SH 42, 125, 179) / `ספר` ("count", KZ 37 `ספורים`), *genzuwai-* `ריחם`, *duddu-* `חמל`
  (imp. `חֲמוֹל!`, SH 155), *duddumar* `חמלה`, *šai-* `זָעַם` (vocalize the verb), *paškuwai-* `הזניח`, *luluwai-*
  `סעד`, *ḫuišnu-* `הֶחֱיָה` (`יְחַיֶּה`, `הַחֲיֵה!`), *lā-* `התיר` (`הַתֵּר!`), *tittanu-* `העמיד` (`הַעֲמֵד!`, ST 1:27
  `הַעֲמִידִי!`), *dā-* `לקח`, *epp-* `תפס`, *kišarta ēp* `תפוס ביד`, *aruwai-* `השתחווה`, *kaninant-* `כפוף`, *up-*
  `זרח`, *iya-* mid. `התקדם`, *turiya-* `רתם`, *karap-* `זלל`, *maršanu-* `רימה` (`את המאזניים מְרַמֶּה`, SH 142 = KZ 81),
  *elzi-* `מאזניים`, *gulš-* `חרט`, *šakk-* `ידע`, *kanešš-* `הכיר`, *tarkummai-* `הודיע`, *ḫarp-* `צירף`, *maniyaḫḫ-*
  `ניהל`, *šallanu-* `גידל`, *šamnai-* `עִצֵּב` (KZ 78, M4), *arš-* `זרם`, *weḫ-* `הסתובב`, *tarḫ-* `גבר` (`איני גובר`);
- the man's plea (SH 149–157 = KZ 88–97): `ואותו לאֵלִי, לך, אני אומר.` / `בלילה, במשכבי, שינה נעימה אינה תופסת אותי.` /
  `אם אותי, מן הָאֵם, מן הלב, אֵלִי, […] חרטת –` / `ואני – מגידה בחזרה אף פעם לא שאלתי?` / `בשער המלך` /
  `לאדם לא מטופח` / `את מנהגי לשמאל הפכת`; the revelation triad: *zašḫai-* `חלום`, {MUNUS}ENSI `מגידה` (not
  `שואלת`: a Sumerogram, by sense), {LÚ}AZU `הבוחן` (= Akk. *bārû*), {UZU}NÍG.GIG `כבד`; `ולי את חטאי [יאמר]! / ואותם
  אכיר!` (KZ 42–43; SH 109–119);
- nouns: *pedan* `מקום`, *inan* `חולי`, *pittuliya-* `מצוקה`, *mēyani-* `מהלך (השנה)`, *naḫšaratt-* `אימה`,
  *weritema-* `בהלה`, *tašnumar* `חוזק` (*tašnu-* / *daššanu-* `חיזק`), *innarawatar* `כוח`, *innarawant-* `איתן`
  (changed, below; *innaraḫḫ-* `נעשה איתן`), *ḫaluga-* `בשורה`, *ḫenkan* (a man's doom) `מוות` (SH 101, KZ 34–35: not
  `מגפה`, which stays for the plague), *ḫuišwatar* / TI-*tar* `חיים`, ZI / *ištanza-* `נפש`, *tukka-* / *tuekka-* `גוף`,
  *išḫiššar* `קשר`, *laman* `שם`, *šaklai-* `מנהג`, *išḫiul* `חובה`, *wellu-* `כר` (SH 194), *mukeššar* `הפצרה`;
- ST's court formulas (fixed; the identical lines are identical): `אָנָּא, X!` / `ואילו הדין – שלך יהיה!` (DI-*ma tuel
  ēštu*; pl. `שלכם`) / `ואתה – אכול ושתה!` / `ולפני אֵלַת־הַשֶּׁמֶשׁ שֶׁל הָאֲדָמָה על המלך טוב אמור!` / `ועל שם המלך לפני
  … טוב דַּבֵּר!` (*tar-* `דיבר`, *memai-* `אמר`) / `ואילו הלאה – כך אומר.` (*parā=ma QATAMMA memai*) / `כנ״ל.`
  (KI.MIN); `אם [X] השמיץ אותו, / אַתְּ – אל תשמעי לו!` (*kušduwai-* `השמיץ`, *kušduwatar* `השמצה`); `ויצמח וישגשג!`
  (*māu šišdu*, = IL 4 `תצמח ותשגשג`); *lak-* `הִטָּה` (eyes, ears), *šakuwai-* `צפה`, *irḫai-* `הקיף` (ST 1:73–76; SG);
  the Sun-goddess is addressed in the feminine.

**New renderings (lemma → Hebrew, lines):** *aššanuwant-* `מטופח` (SH 16, 27, 156; KZ 96); *mani-* `מוגלה` (SH 189);
*wenal* `משען` (SH 189); *arnu-* `הביא` (SH 190, 192; AA 1:30 *DINAM arnu-* `דין … הביא`); *dalliššant-* `חביב` (SH 195); *peyant-* `משוגר` (SH 200);
*waštuli-* `חוטא` (SH 202); *ḫazzik-* "strike" `חבט` (SH 183; `הכה` reserved); *ḫaliḫla-* `כרע` (ST 1:9, see below);
*gaena-* `מחותן` (ST 1:18); *kušduwai-* `השמיץ`; *šašnu-* `השכיב` (ST 1:43; licensed by the `שכב` gate); *nanna-*
`הרחיק` (ST 1:25, after AM); *laplipa-* `ריס` (ST 1:21); *appašiwatt-* `הימים הבאים` (ST 1:76); GAL LÚ.MEŠ ŠU.I `ראש
הגַּלָּבִים` (ST 1:64); names `דָּרָוָה`, `פָּרָיָה`, `חִילַשִּׁי` (ST); *zappiya-* `נטף` (KZ 84); *armala-* `חולה`
(KZ 85); *lazziya-* / SIG₅-*aḫḫ-* `החלים` (KZ 30–31); *tariya-* `עייף`, *malikk-* `נחלש` (KZ 62); *ḫamank-* `כרוך`
(KZ 34–35); *AḪITI=YA* `לבדי` (KZ 27, 29); *wemiya-* `מצא`; *papr-* `טימא` (KZ 23); *natta ara* `אינו מותר` (KZ 21);
*šarra-* (an oath) `חצה` (KZ 20, keeping SH 27's `חצה`); *naššu … našma* `או … או`; *ukturi-* `תמיד`; IṢBAT `אחז`
(ST 1:8: the Akkadogram's Hebrew).

**P2 pre-set rows, checked against the transliteration of SH, ST, KZ:** confirmed as used – *duwaddu* `אָנָּא!` (ST
×9, KZ 94 *tuwaddu*); *genzu-* `רחמים` / *genzuwala-* `רחום` / *genzuwai-* `ריחם`; *ḫandant-* `ישר`; *waštul* `חטא`,
*wašta-* `חטא` (KZ 76); *walliya-* `שבח` (SH 180 *wallaḫḫi*); *lingai-* `שבועה` (KZ 20; *link-* `נשבע`); *ḫanna-* /
*ḫanneššar* / EN *ḫannešnaš* `דן` / `דין` / `אדון הדין` (DI `דין`, ST); *šarnink-* `פיצה`; *aššul* `טובה` (F18
`בטובה`); *idālu-* `רע`; *šāi-* `זעם`, *karpi-* `חרון`; ZI `נפש`; *ištamašš-* `שמע`; *šipant-* `הקריב` (SH 45, ST
1:1), *išpanduzzi* `נסך` (ST 1:30), NINDA.GUR₄.RA `לחם עבה`; ARAD-KA `עבדך`; DINGIR-YA `אֵלִי`; DUMU.LÚ.U₁₉.LU
`בן־אדם`; {LÚ}SIPA `רועה` (SH 121, KZ 54); *mugai-* / *mugawar* `הפציר` / `הפצרה` (+ *mukeššar* `הפצרה`, SH 207);
*lā-* `התיר`; *ḫaratar* `עברה` (SH 196); *kāša* `הנה`, *karū* `לפנים` (SH 208), *kinuna* `ועתה`; *šuppi-* `קדוש` (KZ
21); *waršanu-* `הרגיע` (SH 207). Not in these three texts (rows stay drafts for the later keys): *arkuwar* /
*arkuwai-* (the genre word is not in SH, ST or KZ: the intros say so), *ḫinkan* "plague", *ariya-*, *ēšḫar*,
*tuliya-*, *galank-*, *takšulai-*, *tamašš-*, *ašiwant-*, *nakki-*, *peran tarna-*, *parkui-*. **Revised by sense:**
*ḫenkan* of a man's fate = `מוות` (SH 101, KZ 34–35); the plague sense keeps `מגפה`. *duddu* (imperative of *duddu-*,
SH 155) is not F41's *duwaddu*: `חֲמוֹל!`, not `אָנָּא!`.

**Changed (translator 1's lines and titles):** SH 79 *innarawant-* `חזק` → `איתן` (`חזק` / `חוזק` are *tašnu-*'s; KZ
13); SH 130 the half-preserved *arirr-* now `[גירד]` (KZ 64); SH 123 `זָעַם` vocalized. The titles and the prose of
notes and intros avoided `מזמור`, `תפילה`, `התפלל`, `צדק`, `כבוד`, `גורל`, `מקדש` (P0): SH is now `השיר והטענה לאֵל
הַשֶּׁמֶשׁ`, ST `הפצרה לאֵלַת־הַשֶּׁמֶשׁ שֶׁל הָאֲדָמָה` (its own verb, *mukiškezzi*), KZ `טענת קַנְטוּזִילִי` – the
coordinator may prefer other titles (the corpus and folder names keep "prayers"). The SH intro's claim that the sun
"rises from the sea" is not in the text (SH 34: "from heaven") and was removed. Translator 1's SH 61 quotation of
Ps 99:4 was in the unchecked form ("`…`, Book") and is now `` `…` (תהלים צט:ד) ``.

**Gate and formula bugs (escaped, never written around):** (1) the `ישר` licence misses *ḫandānz(a)* (long ā; SH 18,
translator 1); (2) the `עברה` licence (law §H4) misses *ḫarā[tar]* (long ā; SH 196); (3) the `שבח` licence (`walli`)
misses *walla-* / *wallaḫḫi* (SH 180; TLHdig lemma `wall=a-`) – add `walla|wa-al-la`; (4) F42 has no `רחם` at a word
end, so `מרחם` fails (SH 43, translator 1). **Base:** HPM's composite of SH 151 is empty while ms A1 has the clause
(`lam-ma-an-ma-m[u-uš-ša-an] še-er aš-šu-ul-li Ú-UL iš-du-wa-ri`): translated from A1, noted in the entry; ST 1:90
is empty too (`> […]`) – worth checking the converter.

**Collision for the lead:** *ḫaliḫla-* "kneel, prostrate oneself" is `משתחווה` in Ḫedammu (HE, two lines), but
*aruwai-* already has `השתחווה` (SH 12, 31; HL1 305; MU 32): ST 1:9 has `כורע`; propose HE's two lines move to `כרע`.

**Cruxes:** SH 16 / 27 *aššanuwant-* "provided for" (`*המטופח*` of the god, `מטופח` of the man); SH 151 (the name
that does not appear "in good" – HPM: in a dream); SH 194 (the verb missing after *lē*: HPM 2nd person, we 1st in
parentheses); ST 1:6 *dārāi* (HPM "strenge dich an"); ST 1:73–76 *irḫai-* (the round of offerings, `הקיף`); KZ 67
*madu* (`*ידעך*`, after HPM).

**Parallels for the index:** SH 121 / KZ 54 – Ps 23:1 (shepherd); SH 142 / KZ 81 – Prov 11:1 (false scales);
SH 153 / KZ 92 – Ps 22:11, 139:16 (inscribed from the womb); SH 163 – Ps 27:10, 71:6; SH 174 – Ps 103:16; SH 175 –
Job 9:26; SH 195 – Eccl 12:1; SH 207 – Prov 25:25; SH 209 – 1 Kgs 17:21; ST 1:10 – Mic 7:6, Ps 50:20 (slander by
kin); ST 1:20, 23 – 2 Kgs 19:16, Dan 9:18; ST 1:32 – Job 33:23 (the intercessor); ST 1:33 – Ps 50:13 [divergence];
KZ 9 – Ps 22:10; KZ 22–23 – Ezek 4:14; KZ 27 – Job 31:17 (bread not eaten alone); KZ 31 – Ps 107:20; KZ 34–37 –
Ps 90:10, Job 7:16, 14:5; KZ 41 – Job 11:5; KZ 44 – Job 33:15–16; KZ 75 – Mic 6:3; KZ 78 – Job 10:8 (`עִצְּבוּנִי
וַיַּעֲשׂוּנִי`: the same two verbs, *iya-* and *šamnai-*); KZ 84 – Ps 119:28.

### Round 10 run 4, translator 2, part 2: KP + AA
**KP** copies SH (and KZ where KZ is closer) byte for byte wherever the Hittite is the same; each difference is noted
under **נוסחים** (e.g. KP 17 `שערי` for the plural KÁ-*uš*, KP 25 `אתה דן` for the active, KP 32 `אתה סועד` for the
present). "בן־האדם" of SH is "המלך" in KP. New in KP: *wannumiya-* `גלמוד` (KP 21); *išḫiya-* `קשור` (KP 83: "a man
bound in sin"; KZ's *ḫamank-* moved from `קשור` to `כרוך` to free it – KZ 34–35 and its intro changed); *kattan arḫa*
`כליל` (KP 83, 107, 110); *laknu-* `מיטלטל` (KP 81); *ḫuittiya-* `משך` (KP 85); *dudduwarant-* `*שבור*`, *pitteyawar*
`ריצה` (KP 86); *karuwiliyatta* `כבימי קדם` (KP 69, 87); {d}*Annari* "Vigour" `הכוח` (KP 69); *ḫatant-* "dry land"
`חוף` (KP 90; `יבשה` avoided); *tepnu-* `השפיל` (KP 97, AA 1:75); GIŠ.ÉRIN = {GIŠ}*elzi* `מאזניים`; Arzawa `אַרְזַוָה`.
**Changed:** *arnu-* is now `הביא` everywhere (SH 190, 192 moved from `הוביל`; AA 1:30 *DINAM arnu-* `כדין … מביאים`,
AA 1:80, 5:14); *peḫute-* `הוביל` (AA 16:7).

**AA fixed strings** (the parallel editions copy them): `לכם, הָאֵלִים, רק חַתּוּשָׁה – ארץ טהורה באמת.` (1:3 = 13:4);
the offering triad `טהורות, גדולות ונעימות`; `כמונו … אף אחד לא דאג` (1:7, 1:9); the day–month–year formula `של יום,
של חודש, של מהלך השנה` (1:15, 1:48); the priest list `הכהנים, אמות האל, הכהנים הקדושים, המשוחים, המשוררים
והַשָּׁרִים` (1:32, 42, 51); `גלגלי־שמש וסהרונים של כסף, זהב, אָרָד ונחושת, בגדים דקים, (בגדי) אַדוּפְּלִי, מעיל של
(גלימת) קוּשִׁישִׁי` (1:34, 52); `חָצוּ לעצמם` (*arḫa šarra-*); the Nerik offering `לחמים עבים, כלי־נסך, שוורים וצאן`
with *uppa-* `הוליך` (`שלח` is *tarna-*'s); the city list `X – העיר כולה, וגם המפקדים A ו־B` (*URU-aš ḫūmanza
{LÚ.MEŠ}tapariyallieš=a*), *QADU {LÚ.MEŠ}tapariyalit* `עם המפקדים`; the colophons `לוח ראשון: / כיצד אֶל הָאֵלִים […] /
של אֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה – לא [נשלם].` (375.2) and `… – נשלם.` (375.3).
**New renderings in AA:** É.DINGIR{MEŠ} `בתי האלים`; ALAM `פסל` (with HE 25:11; M4's `תֹּאַר` was for the "form" of
Gilgameš – a split by sense for the lead); BIBRU `ביברו` (IN); SAG.GÉME.ARAD `אֲמָהוֹת ועבדים` (IN); *šaḫḫan* / *luzzi*
`שַׁחַן` / `לוּצִּי` (transliterated as in HL1); *dammešḫa-* `עשק`; *newaḫḫ-* `חידש`; *wezzapant-* `ישן`; *argaman-*
`מס`; *ḫazziwi-* `עבודת־פולחן`; *šittari-* `גלגל־שמש`, *armanni-* `סהרון`; *auli-* `בהמת־אַוּלִי`; GU₄.MAḪ ŠE `פר פטום`;
*pippa-* `הרס` (TE); *ḫulla-* (statues, a seal) `ריסק`; *šaruwai-* `בזז`; *išḫamatalla-* `שָׁר` (vocalized; `זמר`
reserved, NAR is `משורר`); APIN.LÁ `חורש`; *tapariyalli-* `מפקד`; *niwalla-* `זכאי` (5:11; `נקי` reserved); *zaḫḫ-*
`נאבק` (AM); *ḫanzan ḫar-* `השגיח`; *weriya-* (by name) `הזעיק` (EL); *kung-* `בדק`; SIG₅-*aḫḫ-* `תיקן`; *ḫandai-* (by
oracle) `ברר` (4:20: `ערך` does not carry it – a split by sense); *wakkariya-* `חסר`; {NA4}KIŠIB `חותמת`; *naḫšaratt-*
`יראה` (IN; the god's terrors of SH 55 stay `אימות`, and SH 120's "Ehrerbietung" is still `האימה` – the lead may
move SH 120 / KZ 53 to `יראה`). Names: the eighteen northern lands of 1:36 and the Kaška towns and men of 375.3–4
transliterated once each (Zalpuwa written `זַלְפָּה`, as the myth name row requires).
**P2 rows checked in KP/AA:** *naḫḫant-* `יראים` (F12, AA 1:61); *linganu-* `השביע`, *link-* `נשבע`, *lingai-*
`שבועה` (AA 1:67–76); *šarra-* of oaths `חצה` (AA 1:74, as KZ 20); *DINAM* = DI `דין`; *parkui-* `טהור`; *ḫandān*
`באמת`; GÉME `אָמָה`.
**Gate / formula / name bugs (escaped):** (1) F40 (*arkuwar*) fires on *parkwi* (the string *arkw*: AA 1:3, 1:4, 11:1,
11:4, 13:2) – anchor it at a word start; (2) the `שבועה` licence misses *lingāuš* (long ā, AA 1:74); (3) the `בן חורין`
licence misses *arauwa-* (AA 4:13); (4) the name row `\{m\}pazz` (פַּזַּנִיקַרִּי) fires on *Pazzizi* (AA 3:5); (5) the
`מחה` reservation reads a broken town name *…-maḫa* (AA 4:35); (6) the `הקריב` licence misses *šippaz(a)keuwan* (KP 33,
as SH 45). **Note:** the `פקד` reservation lets `מפקדים` pass (correct: *tapariyalli-* "commander"), but the root is
the Psalms' – the lead may prefer `ראשים`.
**Cruxes:** KP 85 *arušaz* (`*השוליים*`); KP 86 *dudduwarant-*; AA 1:62 / 5:13 *arwašta(t)* (`*טורחים*`, after HPM);
AA 1:80 *tarauwa-*; AA 4:13.
**Parallels for the index:** KP 21 – Ps 68:6; KP 54 – Job 10:8; KP 58 – Prov 11:1; KP 62 – Ps 119:28; KP 80 – Ps 27:10;
KP 85 – Ps 18:17; KP 88 – 2 Sam 14:14; KP 90 – Job 9:26; AA 1:3 – Deut 4:7 (the chosen land and its gods, reversed);
AA 1:30 – Ps 35:1 (the case brought before the god); AA 1:38 – Ps 74:7, Lam 1:10 (the sanctuary destroyed by the enemy).

### Round 10 run 4, independent review, SH ST KZ KP AA
Every entry read against the composite and HPM's German (784 entries). `verify --strict` 0 problems and
`check_bible_quotes.py` 0 problems on every key's files after the review; `selftest` 0 failures.

**Lines changed (`>` lines) per key and by kind:**
- **SH – 8:** brackets 5 (79 `ניהלת` only the ending restored; 85 the restored DINGIR-YA now `[אֵלִי]`; 99 `ו[בדבר]`;
  135 `[הַעֲמֵד]`; 140 `[לאֵלִי]`); tense 1 (172 `[מסתובב]`, the present of the sick man's state as 173–174);
  consistency 2 (190, 192 *arnut* `הָבֵא` → `הַגַּע`, P3). Notes: `כל הבריאה` → `כל החי` (37), `דמותו` → `הופעתו`
  (120), `בתמורה` → `כגמול` (180); intro `בעל דין` → `צד בדין`.
- **ST – 3:** gender 1 (1:7 DINGIR-LAM of the goddess `לאֵל` → `לאֵלָה`, with `אותָךְ`); brackets 2 (1:49 `[אכול]`,
  1:56 `[אכול ושתה]`: the stems restored). Notes: 1:68 `בעל הדין` → `סנגורו`; intro `ובתמורה` → `ובעד זה`.
- **KZ – 0.**
- **KP – 3:** fidelity 1 (12: SH 22's *pēdi* is in the lacuna – `ובמקום הדין` → `ושל הדין`); brackets 2 (67 `[שינה]`,
  76 `[טוב]`: only the first sign preserved). Note: `ברא` → `עשה` (55).
- **AA – 20:** consistency 9 – P3 *arnu-* `הִגִּיעַ` (1:30, 1:80, 5:14 `מַגִּיעִים`), P3 *upp(a)-* `הֶעֱבִיר` (1:64, 1:68,
  1:78, 5:23 `מעבירים`), *nanna-* 1:35 `העבירו` → `הרחיקו` (ST 1:25, AM; frees `העביר` for *upp(a)-*), *peḫute-* 16:7
  `מוביל` → `מוליך` (HL1, IN, EL, GI); fidelity 3 (1:30 the added `אותו` and the misleading `כדין` → `(את הדבר) לדין`;
  5:21 `[חגי]` restored what the composite lacks → `(של) הָאֵלִים`; 5:26 `אותם` not preserved → `[משביעים]`); mood 1
  (1:25 *ardumat* imp. `עומדים!` → `עִמְדוּ!`); brackets 7 (1:8 `ו[לבתי הָאֵלִים]`, 1:46 `[לקחו]`, 2:2 `[…]נו` →
  `[…] (אנחנו)`, 4:28 `של[ו …]` → `שלו […]`, 4:33 `[וגם המפקדים]`, 4:34 `[כולה]`, 5:11 `[ו]לכם` → `ולכם`, 13:4
  `[רק חַתּוּשָׁה] – […] ארץ`). Notes: 1:30 `בעל הדין` → `הנתבע`; 5:11 `חף מאשמה` → "unschuldig"; § 3′ heading
  `מביא` → `מגיש`; intro `"מביאים את הדין"` → `מגישים את עניינם "לדין"`, `ראשית,` → `תחילה`.

Total: 34 lines (brackets 16, tense / mood / gender 3, fidelity 4, consistency 11), plus 12 note, heading and intro fixes.
The `>` lines of the five keys and the notes' prose no longer use a P0 / §H3 word; the grammatical `משפט` ("clause")
of the intros' standard sentence was left, as in all 27 Hittite intros.

**Left open for the coordinator:**
- *naḫšaratt-*: `אימה` in SH 55, 120 / KZ 53 / KP 42, `יראה` in AA (1:5, 1:8, 1:14, 4:9, 5:1) – one word wanted.
- *kunnan-* "copper (ore)" and URUDU are both `נחושת` in AA (1:34, 1:40, 1:52): a collision, HPM has Kupfer for both.
- KU 277 (another project) has *nanna-* `העביר?`, now P3's *upp(a)-* word: its lead may move it to `הרחיק`.
- Gray partial restorations left as drafted (a stem half preserved): SH 76 `šal]lanu-`, SH 79 `išt[arna]` `[בתוך …]`,
  AA 6:7 `tapar[iyalit]` `[המפקדים]` against 6:8 `tapariy[alit]` `המפקדים`; AA 5:19 *Taḫant[ariya]* keeps 1:58's
  `תַּחַתַרִיָּה` (a spelling variant of the same town). SH 68 `DINGIR<{MEŠ}>` has no `⟨ ⟩` in the Hebrew (only the
  plural marker is the editors').
- `מפקדים` (*tapariyalli-*) shares the root פקד reserved in P0 (the gate passes it): translator 2's question stands.

## Part ST: parallels index (to the Sun-goddess of the Earth, CTH 371)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-ST.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1:3 | `duwa[ddu taknāš] {d}UTU-i` | אָנָּא, אֵלַת־הַשֶּׁמֶשׁ [של האדמה]! | תהלים קיח:כה | [equivalent] | `אָנָּא` (תהלים קיח:כה) – אותה קריאה שפותחת בקשה. |
| 1:10 | `takku=a[n attaš]=šiš kušduwāet` | אם [אביו] השמיץ אותו, | מיכה ז:ו; תהלים נ:כ | [equivalent] | `כִּי בֵן מְנַבֵּל אָב בַּת קָמָה בְאִמָּהּ … אֹיְבֵי אִישׁ אַנְשֵׁי בֵיתוֹ` (מיכה ז:ו); `תֵּשֵׁב בְּאָחִיךָ תְדַבֵּר בְּבֶן אִמְּךָ תִּתֶּן דֹּפִי` (תהלים נ:כ). |
| 1:20 | `āššū IGI{ḪI.A}-KA lāk` | את עינייך הטובות הַטִּי! | מלכים ב יט:טז | [equivalent] | `הַטֵּה … אָזְנְךָ וּשְׁמָע פְּקַח … עֵינֶיךָ וּרְאֵה` (מלכים ב יט:טז) – גם שם העיניים והאוזניים, אך שם "פְּקַח", כאן "הַטִּי". |
| 1:23 | `GEŠTU{ḪI.A}-KA lāk` | את אוזנייך הַטִּי! | דניאל ט:יח | [equivalent] | `הַטֵּה אֱלֹהַי אָזְנְךָ וּשְׁמָע` (דניאל ט:יח). |
| 1:32 | `DI-ma tuel ēštu` | ואילו הדין – שלך יהיה! | איוב לג:כג | [equivalent] | `אִם יֵשׁ עָלָיו מַלְאָךְ מֵלִיץ אֶחָד מִנִּי אָלֶף לְהַגִּיד לְאָדָם יָשְׁרוֹ` (איוב לג:כג) – המליץ בחצר האל. |
| 1:33 | `nu zi[k] azzikkī akkuškī` | ואתה – אכול ושתה! | תהלים נ:יג | [divergence] | `הַאוֹכַל בְּשַׂר אַבִּירִים וְדַם עַתּוּדִים אֶשְׁתֶּה` (תהלים נ:יג) – בתהלים השאלה הרטורית שוללת שהאל אוכל; כאן הלחם והיין הם מה שהמלך נותן למשרתי האלה, כדי שידברו בשבחו. |


## Part SH: parallels index (hymn and prayer to the Sun-god, CTH 372)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-SH.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | `{d}UTU-e išḫa=mi ḫandanz(a) ḫannešnaš [i]šḫaš nepišaš dāgazipašš=a LUGAL-ue KUR-e zik dudduškeši` | אֵל הַשֶּׁמֶשׁ, אדוני, אדון הדין הישר, מלך השמים והארץ – על הארץ אתה חומל! | בראשית יח:כה | [equivalent] | `אֲדוֹן הַדִּין` – ↔ `הֲשֹׁפֵט כָּל הָאָרֶץ לֹא יַעֲשֶׂה מִשְׁפָּט` (בראשית יח:כה); כאן הדין הוא תואר של אדון, וה"ישר" נאמר על האדון. |
| 3 | `zik=pat ḫandanz(a) DINGIR -uš` | אתה עצמך אֵל ישר. | דברים לב:ד | [equivalent] | `אֵל אֱמוּנָה וְאֵין עָוֶל צַדִּיק וְיָשָׁר הוּא` (דברים לב:ד) – העברית שומרת את `ישר` ל־*ḫandant-*, ואת `צדיק` מחוץ לשורות. |
| 4 | `genzū daškeši zik=pat` | רחמים – לוקח אתה עצמך. | שמות לד:ו | [equivalent] | `אֵל רַחוּם וְחַנּוּן` (שמות לד:ו). |
| 6 | `zik=pat genzuwalaš {d}UTU-uš` | אתה עצמך אֵל הַשֶּׁמֶשׁ הרחום. | שמות לד:ו | [equivalent] | `אֵל רַחוּם וְחַנּוּן` (שמות לד:ו). |
| 11 | `zamakur=tet ŠA {NA4}ZA.GÌN-aš` | זקנך – של סַפִּיר. | יחזקאל א:כו | [equivalent] | `כְּמַרְאֵה אֶבֶן סַפִּיר` (יחזקאל א:כו) – הספיר המקראי הוא אבן הלזורד, לא הספיר של היום. |
| 12 | `kāša=tta DUMU.LÚ.U19.LU-aš ARAD-KA aruwā[e]t` | הנה, לך השתחווה בן־האדם, עבדך, | תהלים ח:ה | [equivalent] | `מָה אֱנוֹשׁ כִּי תִזְכְּרֶנּוּ וּבֶן אָדָם כִּי תִפְקְדֶנּוּ` (תהלים ח:ה). |
| 14 | `nepiš[aš t]aknašš=a ḫūlale[š]ni zik=pat {d}UTU-uš [lā]lukimaš` | בהיקף השמים והארץ אתה עצמך, אֵל הַשֶּׁמֶשׁ, מקור האור. | תהלים יט:ז | [equivalent] | `מִקְצֵה הַשָּׁמַיִם מוֹצָאוֹ וּתְקוּפָתוֹ עַל קְצוֹתָם` (תהלים יט:ז). |
| 20 | `{d}UTU-i GAL-li LUGAL-ue {d}EN.LÍL-aš attaš=t[e]š KUR-e 4 ḫalḫaldumari tu[k=pa]t kišri=tti t[i]yan ḫarzi` | אֵל הַשֶּׁמֶשׁ הגדול, המלך – אֶנְלִיל, אביך, את ארבע פינות הארץ לך עצמך, בידך, שָׂם. | ישעיהו יא:יב | [equivalent] | `מֵאַרְבַּע כַּנְפוֹת הָאָרֶץ` (ישעיהו יא:יב). |
| 22 | `nu ḫan[n]ešnaš [p]ēdi dariyašḫaš=tiš [N]U.GÁL` | ובמקום הדין – עייפות אין לך. | ישעיהו מ:כח; תהלים קכא:ד | [equivalent] | `לֹא יִיעַף וְלֹא יִיגָע` (ישעיהו מ:כח); `הִנֵּה לֹא יָנוּם וְלֹא יִישָׁן` (תהלים קכא:ד). |
| 26 | `nepišaš {GIŠ}IG ā[pp]a tuk=pat {d}UTU-i ḫaškanzi` | את דלת השמים בחזרה לך עצמך, אֵל הַשֶּׁמֶשׁ, פותחים, | תהלים עח:כג | [equivalent] | `וְדַלְתֵי שָׁמַיִם פָּתָח` (תהלים עח:כג). |
| 32 | `{d}UTU-uš dammeišḫandaš kurimmašš[=a a]ntuḫḫaš attaš annaš zik` | אֵל הַשֶּׁמֶשׁ, של האדם העשוק והיתום – אב ואם אתה. | תהלים סח:ו; תהלים כז:י | [equivalent] | `אֲבִי יְתוֹמִים וְדַיַּן אַלְמָנוֹת` (תהלים סח:ו); `כִּי אָבִי וְאִמִּי עֲזָבוּנִי` (תהלים כז:י). |
| 33 | `kurim[m]aš da[m]m[i]šḫandaš antuḫšaš kattawātar zik[=pa]t {d}UTU-uš šarninkiškeši` | את קובלנת האדם היתום והעשוק אתה עצמך, אֵל הַשֶּׁמֶשׁ, מפצה. | תהלים קמו:ז | [equivalent] | `עֹשֶׂה מִשְׁפָּט לָעֲשׁוּקִים` (תהלים קמו:ז). |
| 34 | `mān=ašta karūwarwar {d}UTU-uš nepišaz šarā ūpzi` | כאשר עם שחר אֵל הַשֶּׁמֶשׁ מן השמים זורח מעלה, | תהלים יט:ו; תהלים קד:כב | [equivalent] | `וְהוּא כְּחָתָן יֹצֵא מֵחֻפָּתוֹ` (תהלים יט:ו); `תִּזְרַח הַשֶּׁמֶשׁ יֵאָסֵפוּן` (תהלים קד:כב). |
| 37 | `šuppalann=a ḫanneššar išš[i]t kwiēš UL memiškanzi` | וגם דין הבהמות, אשר בפה אינן אומרות (דבר) – | תהלים לו:ז | [equivalent] | `אָדָם וּבְהֵמָה תוֹשִׁיעַ` (תהלים לו:ז). |
| 42 | `n=an āppa zik kappūwaši` | אתה בחזרה דואג לו | תהלים קמד:ג | [equivalent] | `מָה אָדָם וַתֵּדָעֵהוּ` (תהלים קמד:ג). |
| 45 | `nu {d}UTU-i NINDA-an KAŠ šippaz(a)keuwan tiyazzi` | ולאֵל הַשֶּׁמֶשׁ לחם ושיכר יחל להקריב. | תהלים ל:י | [divergence] | `הֲיוֹדְךָ עָפָר הֲיַגִּיד אֲמִתֶּךָ` (תהלים ל:י) – כאן אין טיעון מן המוות: רק ההבטחה, שהאדם שיקום יחזור להאכיל את האל. |
| 46 | `n=an ḫantantan ARAD-KA {d}UTU-uš kišar[t]a ēp` | ואותו, את עבדך הישר, אֵל הַשֶּׁמֶשׁ, תפוס ביד! | תהלים עג:כג | [equivalent] | `אָחַזְתָּ בְּיַד יְמִינִי` (תהלים עג:כג). |
| 56 | `GÙB-laz=ma[=tt]a we<ri>temaš ḫuiyanteš` | ומשמאלך – בהלות רצות. | חבקוק ג:ה | [equivalent] | `לְפָנָיו יֵלֶךְ דָּבֶר וְיֵצֵא רֶשֶׁף לְרַגְלָיו` (חבקוק ג:ה) – האל ההולך ולצדו שליחי אימה. |
| 61 | `{d}[mišar]ušš=a=tt[a] {LÚ}SUKKAL-KA GÙB-laz=tet [ … ] iyatt[a]` | ו[מִישָׁרוּ], וזירך, משמאלך […] מתקדם. | תהלים צט:ד | [cognate] | השם *Mīšaru* הוא האכדית *mīšaru* "יושר" – קרוב ל־`מֵישָׁרִים`: `אַתָּה כּוֹנַנְתָּ מֵישָׁרִים` (תהלים צט:ד). בתרגום הוא נשאר שם. |
| 69 | `nu=z(a)=kan DINGIR-LUM apāš šakuwa=ššit tapu[šz(a)] tamēda nāyeš` | והָאֵל ההוא את עיניו הצידה, אֶל מקום אחר, הפנה, | תהלים יג:ב | [equivalent] | `עַד אָנָה תַּסְתִּיר אֶת פָּנֶיךָ מִמֶּנִּי` (תהלים יג:ב). |
| 75 | `[a]mmel DINGIR-LIM kwit=mu=z(a) AMA-YA ḫašta` | אֵלִי, מאז שאמי ילדה אותי – | תהלים כב:יא; תהלים עא:ו | [equivalent] | `עָלֶיךָ הָשְׁלַכְתִּי מֵרָחֶם מִבֶּטֶן אִמִּי אֵלִי אָתָּה` (תהלים כב:יא); `מִמְּעֵי אִמִּי אַתָּה גוֹזִי` (תהלים עא:ו). |
| 76 | `nu=mu ammel [DINGIR-LIM šal]lanuškeši` | ואותי, [אֵלִי], אתה מְגַדֵּל. | איוב לא:יח | [equivalent] | `כִּי מִנְּעוּרַי גְּדֵלַנִי כְאָב` (איוב לא:יח). |
| 101 | `ḫing[an=a=m(u)=apa … ]` | והמוות […] | איוב יד:ה | [equivalent] | `אִם חֲרוּצִים יָמָיו מִסְפַּר חֳדָשָׁיו אִתָּךְ` (איוב יד:ה). |
| 104 | `TI-annaš UD{ḪI.A}-ŠU [ … ]` | ימי חייו […] | תהלים צ:י | [equivalent] | `יְמֵי שְׁנוֹתֵינוּ בָהֶם שִׁבְעִים שָׁנָה` (תהלים צ:י). |
| 109 | `nu=mu wa[š]dul=me[t … ]` | ולי את חטאי […] | תהלים לב:ה; איוב יג:כג | [equivalent] | `חַטָּאתִי אוֹדִיעֲךָ וַעֲוֹנִי לֹא כִסִּיתִי` (תהלים לב:ה); `כַּמָּה לִי עֲוֹנוֹת וְחַטָּאוֹת פִּשְׁעִי וְחַטָּאתִי הֹדִיעֵנִי` (איוב יג:כג). |
| 111 | `nu=mu DINGIR-YA zašḫ[iya … ]` | ולי, אֵלִי, בחלום […]! | איוב לג:טו | [equivalent] | `בַּחֲלוֹם חֶזְיוֹן לַיְלָה … אָז יִגְלֶה אֹזֶן אֲנָשִׁים` (איוב לג:טו–טז). |
| 119 | `n=ē=z=(š)a[n g]a[nešmi]` | ואותם [אכיר]! | תהלים נא:ה | [equivalent] | `כִּי פְשָׁעַי אֲנִי אֵדָע וְחַטָּאתִי נֶגְדִּי תָמִיד` (תהלים נא:ה). |
| 121 | `{d}UTU-uš ḫūma[ntan] {LÚ}SIPA-ŠUNU zik` | אֵל הַשֶּׁמֶשׁ, הרועה של כולם – אתה. | תהלים כג:א | [equivalent] | `רֹעִי לֹא אֶחְסָר` (תהלים כג:א) – אצל החתים הרועה הוא אֵל הַשֶּׁמֶשׁ של כל הבריות, לא אל של עם אחד. |
| 140 | `[DUMU.NAM.LÚ.U19].LU-UTTI AN[A DINGIR-YA ... ] kwit iya[nun]` | [בן־האדם] – [לאֵלִי] […] מה עשיתי? | מיכה ו:ג | [equivalent] | `מֶה עָשִׂיתִי לְךָ` (מיכה ו:ג) – שם האל שואל את עמו; כאן האדם שואל מה עשה לאֵלוֹ. |
| 142 | `[ … {GIŠ}ē]lzi marša[nuzzi]` | […] את המאזניים מְרַמֶּה. | משלי יא:א | [equivalent] | `מֹאזְנֵי מִרְמָה תּוֹעֲבַת` (משלי יא:א) – אותה תמונה: המאזניים המזויפים הם עוול שאֵל הַשֶּׁמֶשׁ, אדון הדין, רואה. |
| 150 | `išpante=mu=ššan šašte=mi šan[ezziš] tešḫaš UL ēpzi` | בלילה, במשכבי, שינה נעימה אינה תופסת אותי. | איוב ז:יג | [equivalent] | `כִּי אָמַרְתִּי תְּנַחֲמֵנִי עַרְשִׂי … וְחִתַּתַּנִי בַחֲלֹמוֹת` (איוב ז:יג–יד). |
| 153 | `mān=mu=kan annaz kartaz DINGIR-YA [ … ] gul(a)šta` | אם אותי, מן הָאֵם, מן הלב, אֵלִי, […] חרטת – | תהלים כב:יא; תהלים קלט:טז | [equivalent] | `מִבֶּטֶן אִמִּי אֵלִי אָתָּה` (תהלים כב:יא); `וְעַל סִפְרְךָ כֻּלָּם יִכָּתֵבוּ` (תהלים קלט:טז) – הנגזר הכתוב מלפני הלידה. |
| 156 | `nu=mu DINGIR-YA LUGAL-waš āški UL aššanuwandan antuḫšan iyaš` | ואותי, אֵלִי, בשער המלך לאדם לא מטופח עשית. | איוב יט:יג | [equivalent] | `אַחַי מֵעָלַי הִרְחִיק וְיֹדְעַי אַךְ זָרוּ מִמֶּנִּי` (איוב יט:יג). |
| 159 | `apāš āššu ŠUM-an UL dāi` | ההוא שם טוב אינו לוקח. | משלי כב:א; תהלים לח:יב | [equivalent] | `נִבְחָר שֵׁם מֵעֹשֶׁר רָב` (משלי כב:א); `אֹהֲבַי וְרֵעַי מִנֶּגֶד נִגְעִי יַעֲמֹדוּ` (תהלים לח:יב). |
| 163 | `[zi]k=pat=mu=z(a) DINGIR-Y[A … ] iwar ḫašt[a]` | אתה עצמך, אֵלִי, אותי כמו […] ילדת. | תהלים כז:י; תהלים עא:ו | [equivalent] | `כִּי אָבִי וְאִמִּי עֲזָבוּנִי` (תהלים כז:י); `עָלֶיךָ נִסְמַכְתִּי מִבֶּטֶן מִמְּעֵי אִמִּי אַתָּה גוֹזִי` (תהלים עא:ו). |
| 168 | `nu=mu=kan [in]an arḫa tarn[a]` | ואת [החולי] ממני הלאה שַׁלַּח! | ויקרא יד:ז | [equivalent] | `וְשִׁלַּח אֶת הַצִּפֹּר הַחַיָּה עַל פְּנֵי הַשָּׂדֶה` (ויקרא יד:ז) – החולי נשלח הלאה כמו הרע בטקסי השילוח החתיים. |
| 174 | `nu pēte=m[it] UL šaqqaḫḫi` | את מקומי איני יודע. | תהלים קג:טז | [equivalent] | `וְלֹא יַכִּירֶנּוּ עוֹד מְקוֹמוֹ` (תהלים קג:טז). |
| 175 | `nu MÁ GIM[ … ] ÍD-az arḫa ḫa-[ … ]` | וכמו ספינה […] מן הנהר הלאה […] | איוב ט:כו | [equivalent] | `חָלְפוּ עִם אֳנִיּוֹת אֵבֶה` (איוב ט:כו). |
| 180 | `nu tuk DINGIR-YA wallaḫḫi` | ואותך, אֵלִי, אשבח. | תהלים קיז:א | [equivalent] | `שַׁבְּחוּהוּ כָּל הָאֻמִּים` (תהלים קיז:א). |
| 183 | `nu=mu=z(a) ḫazikeuwan dayēr` | ואותי החלו לחבוט. | תהלים לח:יב | [equivalent] | `אֹהֲבַי וְרֵעַי מִנֶּגֶד נִגְעִי יַעֲמֹדוּ` (תהלים לח:יב). |
| 188 | `nu=mu āššawe pedi tit[tanut]` | ואותי במקום טוב הַעֲמֵד! | תהלים יח:כ | [equivalent] | `וַיּוֹצִיאֵנִי לַמֶּרְחָב` (תהלים יח:כ). |
| 189 | `inani=mu=z(a) māni [ … ] arānt[i … ] wenal kišḫū[t]` | לי – בחולי, במוגלה […] העומד […] – משען הֱיֵה! | שמואל ב כב:יט | [equivalent] | `מִשְׁעָן לִי` (שמואל ב כב:יט). |
| 195 | `nu=mu DINGIR-YA dallišš[a]nti UN-ši UD{KAM.ḪI.A} idala<w>ēš GE6-uš ḪUL-ēš maninkuwan lē tarnatti` | ולי, אֵלִי, לאדם החביב, ימים רעים ולילות רעים – קרוב אַל תְּשַׁלַּח! | קהלת יב:א | [equivalent] | `עַד אֲשֶׁר לֹא יָבֹאוּ יְמֵי הָרָעָה` (קהלת יב:א). |
| 197 | `nu=mu=kan DINGIR-YA DUMU.NAM.LÚ.U19.LU IGI[{ḪI.A}-it a]nda au` | ואותי, אֵלִי, את בן־האדם, בעיניים הַבֵּט! | תהלים יג:ד | [equivalent] | `הַבִּיטָה עֲנֵנִי` (תהלים יג:ד). |
| 199 | `nu=mu aggatan [ … ]-anz[i]` | ואותי כמת […] | תהלים פח:ה | [equivalent] | `נֶחְשַׁבְתִּי עִם יוֹרְדֵי בוֹר` (תהלים פח:ה). |
| 203 | `[n]=at=mu 2-ŠU 3-ŠU` | ואותו לי פעמיים, שלוש פעמים […] | איוב לג:כט | [equivalent] | `הֶן כָּל אֵלֶּה יִפְעַל אֵל פַּעֲמַיִם שָׁלוֹשׁ עִם גָּבֶר` (איוב לג:כט). |
| 207 | `nu=tta kī mu[ki]šnaš udd[ār DIN]GIR-YA ekunaz! wetenaz ma[ḫḫ]an ŠÀ-<t>it waršanuddu` | ולך – דברי ההפצרה האלה, אֵלִי, כמו במים קרים את לבך ירגיעו! | משלי כה:כה | [equivalent] | `מַיִם קָרִים עַל נֶפֶשׁ עֲיֵפָה` (משלי כה:כה) – אותה תמונה, אך כאן הלב המורגע הוא לב האל, לא לב האדם. |
| 209 | `nu[=m]u=kan DINGIR-YA āppa apūn ZI-an anda tāi` | ולי, אֵלִי, בחזרה את הנפש ההיא פנימה שִׂים! | מלכים א יז:כא | [equivalent] | `תָּשָׁב נָא נֶפֶשׁ הַיֶּלֶד הַזֶּה עַל קִרְבּוֹ` (מלכים א יז:כא). |


## Part KZ: parallels index (Kantuzili, CTH 373)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-KZ.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 9 | `ammel3 DINGIR-YA kwit=mu=z(a) AMA-YA ḫāšta` | אֵלִי, מאז שאמי ילדה אותי – | תהלים כב:י | [equivalent] | `כִּי אַתָּה גֹחִי מִבָּטֶן` (תהלים כב:י). |
| 22 | `n=at UL kuššanka edun` | ואותו אף פעם לא אכלתי. | יחזקאל ד:יד | [equivalent] | `וּנְבֵלָה וּטְרֵפָה לֹא אָכַלְתִּי מִנְּעוּרַי וְעַד עַתָּה` (יחזקאל ד:יד). |
| 23 | `nu=z(a) tuekka(n)=man natta papraḫḫun` | ואת גופי לא טימאתי. | יחזקאל ד:יד | [equivalent] | `הִנֵּה נַפְשִׁי לֹא מְטֻמָּאָה` (יחזקאל ד:יד). |
| 27 | `n=an=z(a) AḪITI=YA natta kuwapikki edun` | ואותו לבדי אף פעם לא אכלתי. | איוב לא:יז | [equivalent] | `וְאֹכַל פִּתִּי לְבַדִּי וְלֹא אָכַל יָתוֹם מִמֶּנָּה` (איוב לא:יז) – אותה שבועה: איוב מונה את הלחם שלא אכל לבדו בין העבירות שלא עשה. |
| 31 | `nu tuel šiunaš uddanta natta SIG5-aḫḫat` | הלא בדבר שלך, של הָאֵל, הייתי מחלים? | תהלים קז:כ | [equivalent] | `יִשְׁלַח דְּבָרוֹ וְיִרְפָּאֵם` (תהלים קז:כ). |
| 34 | `ḫwišwatar=m(u)=apa10 anda ḫingani ḫaminkan` | חיי כרוכים במוות, | תהלים צ:י; איוב ז:טז | [equivalent] | `יְמֵי שְׁנוֹתֵינוּ בָהֶם שִׁבְעִים שָׁנָה` (תהלים צ:י); `לֹא לְעֹלָם אֶחְיֶה` (איוב ז:טז). |
| 37 | `ḫwišwannaš UD{ḪI.A}-ŠU kappuwanteš` | ימי חייו ספורים. | איוב יד:ה | [equivalent] | `אִם חֲרוּצִים יָמָיו מִסְפַּר חֳדָשָׁיו אִתָּךְ` (איוב יד:ה). |
| 41 | `[kinun]=a=mu=z(a) ammel11 DINGIR-YA ŠÀ-ŠU ZI-ŠU ḫūmantet kardit kīnuddu` | [ועתה] – לי, אֵלִי, את לבו, את נפשו, בכל הלב יפתח! | איוב יא:ה | [equivalent] | `וְאוּלָם מִי יִתֵּן אֱלוֹהַּ דַּבֵּר וְיִפְתַּח שְׂפָתָיו עִמָּךְ` (איוב יא:ה). |
| 44 | `naššu=mu DINGIR-YA zašḫeya mēmau` | או – לי, אֵלִי, בחלום יאמר! | איוב לג:טו | [equivalent] | `בַּחֲלוֹם חֶזְיוֹן לַיְלָה … אָז יִגְלֶה אֹזֶן אֲנָשִׁים` (איוב לג:טו–טז). |
| 75 | `uk=z(a) niku {m}kan(tuzil)iš ANA DINGIR-YA kwit iyanun` | האם אני, קַנְטוּזִילִי, לאֵלִי משהו עשיתי? | מיכה ו:ג | [equivalent] | `עַמִּי מֶה עָשִׂיתִי לְךָ` (מיכה ו:ג). |
| 78 | `zik=mu šamnāeš` | אתה אותי עִצַּבְתָּ. | איוב י:ח | [equivalent] | `יָדֶיךָ עִצְּבוּנִי וַיַּעֲשׂוּנִי` (איוב י:ח) – אותם שני פעלים, "עשית" ו"עִצַּבְתָּ", באותו טיעון: מי שעשה אותי – למה יכלה אותי? |
| 81 | `{nu} {GIŠ}ēlzi maršanuzz[i]` | ואת המאזניים מְרַמֶּה. | משלי יא:א | [equivalent] | `מֹאזְנֵי מִרְמָה תּוֹעֲבַת` (משלי יא:א). |
| 84 | `nu=mu pittuliyai peran ištanzaš=miš tamatta pēdi zappiškezzi` | ובפני המצוקה נפשי אֶל מקום אחר נוטפת. | תהלים קיט:כח | [equivalent] | `דָּלְפָה נַפְשִׁי מִתּוּגָה` (תהלים קיט:כח). |
| 89 | `išpanti=mu=ššan22 šašti=mi šānezziš tešḫaš natta ēpzi` | בלילה, במשכבי, שינה נעימה אינה תופסת אותי. | איוב ז:יג | [equivalent] | `כִּי אָמַרְתִּי תְּנַחֲמֵנִי עַרְשִׂי` (איוב ז:יג). |
| 92 | `mān=mu=kan annaz=ma karta[z k]ī inan gul(a)šta` | אם לי – מן הָאֵם, מן הלב – את החולי הזה חרטת, | תהלים קלט:טז | [equivalent] | `וְעַל סִפְרְךָ כֻּלָּם יִכָּתֵבוּ` (תהלים קלט:טז). |
| 99 | `[nu] ḫwišnuzzi UL kwišk[i]` | אף אחד אינו מְחַיֶּה (אותי). | תהלים לח:יב | [equivalent] | `אֹהֲבַי וְרֵעַי מִנֶּגֶד נִגְעִי יַעֲמֹדוּ` (תהלים לח:יב). |


## Part KP: parallels index (a king's prayer, CTH 374)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-KP.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 21 | `{d}UTU-uš13 kurimmaš wannumiyašš=a attaš annaš zik` | אֵל הַשֶּׁמֶשׁ, של היתום והגלמוד – אב ואם אתה. | תהלים סח:ו | [equivalent] | `אֲבִי יְתוֹמִים וְדַיַּן אַלְמָנוֹת` (תהלים סח:ו). |
| 54 | `DINGIR-YA šamnāeš=mu zik` | אֵלִי, עִצַּבְתָּ אותי – אתה. | איוב י:ח | [equivalent] | `יָדֶיךָ עִצְּבוּנִי וַיַּעֲשׂוּנִי` (איוב י:ח). |
| 58 | `nu GIŠ.ÉRIN maršanuzi` | ואת המאזניים מְרַמֶּה. | משלי יא:א | [equivalent] | `מֹאזְנֵי מִרְמָה תּוֹעֲבַת` (משלי יא:א). |
| 62 | `ZI-YA=ma tamatta pēdi z[a]ppiške[z]zi` | ואילו נפשי אֶל מקום אחר נוטפת. | תהלים קיט:כח | [equivalent] | `דָּלְפָה נַפְשִׁי מִתּוּגָה` (תהלים קיט:כח). |
| 80 | `zik=pat=mu=[z(a)] DINGIR-YA a[nnaš] iwar zik` | אתה עצמך, אֵלִי, כמו [אם] לי – אתה. | תהלים כז:י | [equivalent] | `כִּי אָבִי וְאִמִּי עֲזָבוּנִי` (תהלים כז:י). |
| 85 | `nu=m(u)=ašta arušaz šarā ḫwitti` | ואותי מן *השוליים* מעלה מְשׁוֹךְ! | תהלים יח:יז | [equivalent] | `יִשְׁלַח מִמָּרוֹם יִקָּחֵנִי יַמְשֵׁנִי מִמַּיִם רַבִּים` (תהלים יח:יז). |
| 88 | `nu wātar māḫḫan kuwāpi ar(a)šmi` | וכמו מים, לאן שאני זורם – | שמואל ב יד:יד | [equivalent] | `וְכַמַּיִם הַנִּגָּרִים אַרְצָה` (שמואל ב יד:יד). |
| 90 | `nu {GIŠ}MÁ māḫḫan kwitman ḫatantiya ārḫi` | וכמו ספינה – מתי אל החוף אגיע – | איוב ט:כו | [equivalent] | `חָלְפוּ עִם אֳנִיּוֹת אֵבֶה` (איוב ט:כו). |


## Part AA: parallels index (Arnuwanda and Ašmunikal, CTH 375)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-AA.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1:3 | `nu šumāš DINGIR{MEŠ}-aš {URU}ḫattušaš=pat ḫandān parkwi KUR-e` | ולכם, הָאֵלִים, רק חַתּוּשָׁה – ארץ טהורה באמת. | דברים ד:ז | [equivalent] | `כִּי מִי גוֹי גָּדוֹל אֲשֶׁר לוֹ אֱלֹהִים קְרֹבִים אֵלָיו` (דברים ד:ז) – רק בדמיון הבחירה ההדדית: כאן העם בוחר באלים בכך שהוא מאכיל אותם היטב. |
| 1:30 | `nu=šmaš=š[a]n DINAM arnuškewani` | ולכם – (את הדבר) לדין אנו מַגִּיעִים. | תהלים לה:א | [equivalent] | `אֶת יְרִיבַי לְחַם אֶת לֹחֲמָי` (תהלים לה:א) – המלך מגיש את עניינו לאלים כתביעה בבית דין; האויב הוא הנתבע. |
| 1:38 | `n=at LÚ{MEŠ} {URU}gašga arḫa pipper` | אותם הרסו אנשי קַשְׁקָה, | תהלים עד:ז; איכה א:י | [equivalent] | `שִׁלְחוּ בָאֵשׁ מִקְדָּשֶׁךָ לָאָרֶץ חִלְּלוּ מִשְׁכַּן שְׁמֶךָ` (תהלים עד:ז); `כִּי רָאֲתָה גוֹיִם בָּאוּ מִקְדָּשָׁהּ` (איכה א:י) – גם שם הטענה היא שהאויב פגע ברכוש האל, והאל מתבקש להגן על עצמו. |
