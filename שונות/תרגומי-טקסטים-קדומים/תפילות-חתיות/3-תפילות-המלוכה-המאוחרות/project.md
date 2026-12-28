# The later royal prayers (Muwatalli II, Ḫattušili III and Puduḫepa, Muršili III)

Project of `../` (the Hittite prayers), created 2026-12-21 by Round 10 run 4. Tool: `tools/hittite_tools.py` keys
MW MK HP PD UT (read `../corpus.md`, `../renderings.md`, `../translator-brief--prayers.md`).

## Scope and base
See `../corpus.md` (the table of keys, the scope rule, the labels). Base: HPM "Hymnen und Gebete" (E. Rieken et al.,
CC BY-SA 4.0), `../../sources/HPM/GEBET--CTH-<n>/`; rank 3: HPM's German (`tr KEY`, after drafting). Word glosses:
TLHdig 0.3 (`../../sources/TLHdig/CTH-<n>/`).

## Open decisions
(none yet)

## Progress
- Round 10 run 4, translator 5 (2026-12-22): **MW whole** (293 entries incl. the `b` clauses of ms B and MW 161, which the
  skeleton lacked), **MK whole** (153), **UT whole** (112) drafted, with `translation--intro-MW|MK|UT.rtl.md`; each section
  checked against HPM (`tr`) after drafting; `verify MW|MK|UT --strict` 0 problems; `check_bible_quotes.py` 0 problems on
  all six files. HP and PD not started (next translator).

## Proposals

### Round 10 run 4, translator 5, MW + MK + UT
**Fixed strings (copy byte for byte where the Hittite is the same):**
- The litany formula (MW 31–89): DINGIR LÚ{MEŠ} DINGIR MUNUS{MEŠ} ḪUR.SAG{MEŠ} ÍD{MEŠ} ŠA {URU}X = `הָאֵלִים הזכרים, הָאֵלוֹת,
  ההרים, הנהרות של X` (after PP 1:1 `הָאֵלִים הזכרים` / `הָאֵלוֹת`); without ḪUR.SAG / ÍD `הָאֵלִים הזכרים, הָאֵלוֹת של X`;
  ŠA KUR X `של ארץ X`; {d}10 X `אֵל הַסְּעָרָה של X`; ŠA {URU}X {d}Y (genitive first) `של X – Y`; KI.MIN `כנ״ל`; ḫūmanteš
  after a list `– כולם`.
- The address: DINGIR{MEŠ} EN{MEŠ} (no -YA) `אֵלִים, אדונים` (PP's rule kept); {d}10 *piḫaššašši* (also written {d}10 ḪI.ḪI,
  MW 32) `אֵל הַסְּעָרָה שֶׁל הַבָּרָק` (P1); NIR.GÁL as an epithet `האדיר` (MW 35: the king's name is the god's epithet).
- The plea: *arkuwar iya-* `טענה עשה` (`טענה אני עושה`); *arkuwar tiyawar* `העמדת הטענה` (MW 29, 207; MK 150);
  *arkuwar dai-* `שָׂם טענה` (MW 213); *arkuwai-* iter. `טוען`, pret. `טענתי` / `טען`.
- MW: the bird = PP 2:134 byte for byte (`הצפור – את הקן בחזרה היא תופסת,`), then `והיא חיה.` / `ואילו אני – את אֵל
  הַסְּעָרָה שֶׁל הַבָּרָק, אדוני, בחזרה תפסתי,` (AṢBAT = *epp-*: `תפסתי`, the image kept; ST 1:8 has IṢBAT `אחז` – a split
  for the lead) / `והַחֲיֵה אותי!` (TI-*nut* imperative, PP 2:132); the ritual refrains (MW 163–219): `ואילו אחר כך שלושה לחמים
  עבים לְבָנִים, מהם אחד אָדֹם, … פורס,` / `ואותם – את תוכם – דבש (ו)שמן טוב ממלא,` / `ואותם על השולחן של X שָׂם.` /
  `ואילו אחר כך – עוגת־שמן, גריסים – על הלחמים העבים מלמעלה מפזר,` / `קנקן יין אחד קדימה מקריב.`
- MK's invocation-and-loosening lines (identical everywhere): `קראנו` (*ḫalziyawen*); `ולפניו את העברה וגם את החטא
  [נְשַׁלֵּחַ]` (*ḫaratar waštull=a peran tarna-*, P2/PP `שִׁלַּח לפני`); `ואת הזַּעַם של אֵל הַסְּעָרָה לפני (הנקראים) נַתִּיר`
  (*TUKU.TUKU-an peran lā-*; HPM "vor (ihm/ihr/ihnen)"); `ואֵל הַסְּעָרָה(, אדוני) – את הארץ פנימה בעיני שלום עוד רְאֵה!`
  (*takšulit IGI-it anda namma au*); *āššawit IGI-it* `בעיניים טובות`; *takšulai-* + *menaḫḫanda* `השלים … כלפי`; the
  blessing list *āššu takšul aššul miyatar iyatar tarawiya-* `רכוש, שלום, טובה, צמיחה, שפע, טַרַוִיָּה`.
- UT: *ariya-* `שאל באות`, *ariyašešnaz* `באות`, SIxSÁ `התברר` (PP), NU.SIG5 `לא טוב`; *ḪUL-wešš-* `ירע` (EL); *ḪUL-aḫḫ-*
  (= *idalawaḫḫ-*) `הורע` (MW 17, MK 35, 73), active `מֵרַע`.

**New renderings (lemma → Hebrew, lines):** UMMA `כֹּה (אמר)` (MW 1, UT 32); *tabarna* `טַבַּרְנָה`; LUGAL.GAL `המלך הגדול`;
*nakkiyaḫḫ-* (a matter) `מכביד` (MW 2); AD.KID `נצרים`; *kariyant-* `עטוי`; ZÌ.DA DUR5 `קמח לח`; *tarna-* (the dry measure)
`תַּרְנָה` (MW 6, 164, 184; not the verb); DÍLIM.GAL `אגן` (AM); NINDA.Ì.E.DÉ.A `עוגת־שמן` (SG); *memal* `גריסים` (UL);
{DUG}KUKUB `קנקן` (AS); Ì.DÙG.GA `שמן טוב`; *paršiya-* `פרס`; *šunna(i)-* / *šunniya-* `מילא` (AS; also "fill the words
before the gods", MW 117, 125, and "fill their inside with honey", MW 165 …); *šuḫḫai-* `פיזר` (AM); *išḫuwai-* `זרה`;
*laḫuwai-* `שפך` (HE); BAL = *šipant-* `הקריב`; *peran* alone `קדימה` (MW 92, 173: `לפנים` is F2's) / `בראש` (MW 28,
*peran tiyant-*) / `לפני (הנקראים)` (MK, before a named deity) – a split by construction; *peran EGIR-pa iya-* `קדימה ובחזרה
מתקדמים`; *ḫalzai-* `קרא`; *arai-* "stop" `עצר` (MW 101, M3) / "raise (anger)" `הקים` (UT 77, 104); *tiya-* `התייצב`;
*kutruwa-* `עד` (MW 217), *kutruwatar* `עדות` (MK 15); *karp-* mid. `מורם` (MW 207, HL1); GUNNI pl. `מוקדי־אש` (MW 220:
`אחים` reads "brothers"); *warnu-* (BIL-*nu*) `שרף` (HL1); *kanešš-* `הכיר`; *aššanu-* `טיפח`; *šarlai-* `רומם`; *dušk-* `שמח`,
*dušgarawant-* `שמח`; *pittuliyawant-* `במצוקה`; *armuwalai-* `הָאֵר כירח`; *wantai-* `חימם`; *uwayanu-*
`*עשה אותי מעורר צער*` (HPM "bemitleidenswert"); *mimmamešš-* `*מוערך*`; ZAG-*ni* GEŠPÚ `ביד ימין`; *iyanna-* `הלך`
(imp. `לֵךְ`); *ḫuittiya-* `משך` (KP); *ḫarp-* mid. `הצטרף` (IL); *tarkummai-* `הודיע` (SH); *naḫšariya-* `ירא`;
*mēḫur* `זמן`; *dā-* `לקח`, imp. `קַח`, `קְחוּ`; *šāwar* `רוגז` (MK 15; TUKU.TUKU keeps `זַעַם`); *lā-* noun *lānni* `התרה`;
A.NUN.NA.KE4 `הָאֲנוּנָּכִּי` (guidelines §6.5); *altanni-* `מעיין`, PÚ `באר`; *šanḫ-* "avenge, seek out" `דרש` (MK 90, 92,
120, 129, 138; PP); SIG5-*aḫḫ-* `תיקן` (AA); *šuppiyaḫḫ-* `קידש`; *maršanu-* `רימה` (SH); *weḫ-* `סובב`, mid. `הסתובב`
(IN); {NA4}ZI.KIN (*ḫuwaši-*) `מַצֵּבָה` [equivalent, Gen 28:18]; *šaḫ-* `סתם`; *gulzattar* `רשומות`; GIŠ.ḪUR `לוח עץ`;
*šalli-* {LÚ}ŠU.GI `הזקן הגדול`; *punušš-* `שאל` (HLPT; *ariya-* keeps `שאל באות`); *ašešanu-* `יישב`; *ēššaḫḫi* `אעשה`;
*kurimma-* `יתום` (SH); MÁŠDA `עני` (= *ašiwant-*); GIDIM `המת` (MK 122, 125; GI's `אִטִּים` is the Akkadian epic's);
*ḫurdai-* `קללה`; *išḫaḫru-* `דמעות`; *išpiyant-* `שבע`, *išpiyanumar* `השׂבעה`; *pankwešš-* `יגדש`; ŠU (colophon)
`יד`; {LÚ}AZU TUR `הבוחן הצעיר`; *ḫannetalwana-* `מתדיינים` (UT 62; `יריבים` is AM's *ḫarpanalli-*); *šarāzzi-* `עליון`;
*katterraḫḫ-* `עשה תחתון`; *markiya-* `גינה`; GÉŠPU-*aḫḫ-* `כפה בכוח`; *taparriya-* `נקבע`; EME (slander) `לשון`;
*tāliya-* `הותיר`; KASKAL-*šiaḫḫ-* `הוציא לדרך`; NAM.RA `שבויים` (HL1); *kwīzzaqa* `מכל מקום`; *mān* temporal `כאשר`
(UT 34).

**Names (vocalized at the first occurrence in each file).** MW's towns and gods, transliterated once each by P1:
אֲרִינָּה, שָׁמוּחָה, חַלַבּ, שַׁחְפִּינָה, קַדַפָּה, חַתִּי, חַתַּרִינָה, זִיפַּלַנְדָּה, זִיתְחָרָה, אוּרַאוּנָה, קוּמַנִּי, שַׁנַחְוִיתָּה, נֵרִיק, קַשְׁתַּמָּה (Gaštama =
the myth's Kaštama), חַתֶּנְזוּוָה, תַּקּוּפְּשָׁה, שַׁרִישָּׁה, חוּרְמָה, לַאוּוַזַנְטִיָּה, אוּדָה, פַּרְשָׁה, חִישַּׁשְׁחַפָּה, קוּלִיוִישְׁנָה, קַרַחְנָה, שׁוּגַזִּיָּה, לִיחְשִׁינָה,
דּוּרְמִיתָּה, נֶנַשָּׁה, חוּפִּישְׁנָה, תּוּוַנוּוָה, אִלַּיָּה, שׁוּוַנְזַנָה, אַרְזִיָּה, חוּרְנִיָּה, זַרְוִישָׁה, שַׁחַנִיָּה, פַּחְתִּימָה, שַׁחוּוִיָּה, מָלִיתַּשְׁקוּרִיָּה, חַרְזִיוּנָה,
שַׁלַּפָּה, אוּשָּׁה, פַּרַשְׁחוּנְתָּה, וַשׁוּדּוּוַנְדָּה, אִנּוּוִיתָּה, אַלַזְחַנָה, חַנְחַנָה / חַחַנָה (each spelling as written), תַּוִינִיָּה, וַשְׁחַנִיָּה, לַנְתָּה, חַתִּינָה,
חַרְפִּישָׁה, קַלִימוּנָה, חַקְפִּישָּׁה, קַזִּימָרָה, אַנְקוּוָה, נֶנִישַׁנְקוּוָה, דּוּרוּוַדּוּרוּוָה, אִיקְשׁוּנָה, שׁוּלַּמָה, חַתְרָה, אִישׁוּוָה, תֹּגַרְמָה (Tegarama in its biblical
form, Gen 10:3 / Ezek 27:14: [cognate]), פַּלִיָּה, תּוּפַּזִּיָּה, קַרִיוּנָה, אַפְּזִישְׁנָה, קַלַשְׁמִיתָּה, תַּפִּיקָּה, נִינְוֵה; MK אַרוּשְׁנָה; UT חִילַמָּה.
Mountains `הַר X` (פִּישְׁקוּרוּנוּוָה, תַּתָּה, שׁוּמִּיַּרָה, דָּחָה, מָנוּזִיָּה, גַּלִּישְׁתַּפָּה, זַלִיַנוּ, חָחַרְוָה, שַׁרְלַיְמִי, חוּוַלַנוּוַנְדָּה, תַּקּוּרְגָּה); rivers
`נהר X` (מַרַשַּׁנְתִּיָּה, חוּלַיָּה); KUR ŠAPLITI `הארץ התחתונה`. Gods: מֶזּוּלָּה, חוּלָּה, זִינְטוּחִי, אַפָּרָה, גבירת האַיַכּוּ, דַּמְקִינָה, חַלְמַשׁוּאִיט ({d}DAG,
the Throne), אַלָּתוּם, קוּבַּבָּה, הָאֵלִים הַלּוּלַחִיִּים, אַשְׁגַּשִׁיפָּה, קַרְזִי, חַפַּנְטַלִיָּה, זִיתְחַרִיָּה, פִּישַׁנוּחִי, חֶבַּת־שַׁרּוּמָּה, זַחַפּוּנָה (= IL's זַשְׁחַפּוּנָה),
אַנְזִילִי ({d}IŠTAR-*li*), חַנְטִידַשּׁוּ, חַשִׁיגַשְׁנַוַנְזָה, מוּלִּיַּרָה, אָלָא (not `אָלָה`), זוּלִימָה, תַּשִׁימִי, לוּשִׁיתִי, שַׁחַשַּׁרָה, שׁוּוַנְזִיפָּה, נַוַתִּיַּלָה,
וַשְׁחַלִיָּה, זַנְדּוּזָה, אַמַּמָה, קַתַחָּה, קַרְמַחִי, חַתַחָּה, תַּמִישִׁיָּה, קַרוּנָה, GAZ.BA.YA (kept in the logogram); the Storm-god's epithets `של ההצלה`,
`של החיים` (Hurrian *eḫelli*, *šuḫurri*), `של העזרה`, `של הרעם`, `של המחנה` (KARAŠ), `של התל` (DU6), `של עור־השה` (LAMMA *kurša*,
TE), `של הגשם` (ZUNNI), `של הצמיחה`, `פִּיחַמִי`, `חוּלַשַּׁשִּׁי`; MK חוּזִּי, חוּטַנִּי; persons שַׁפִּילִי (UT 12), דָּנוּחֶפָּה, לוּרְמָה,
אַקִי־תֶּשּׁוּבּ, the speaking name `גַּנָּן` ({m}NU.GIŠKIRI6, UT 83).

**P2 rows checked against MW / MK / UT:** confirmed – *arkuwar* / *arkuwai-* `טענה` / `טען` (also *arkuweššar* `טענה`);
*peran tarna-* `שִׁלַּח לפני` (MK 2); *lā-* `התיר`; *ḫaratar* `עברה`; *waštul* `חטא`; TUKU.TUKU `זַעַם`; *takšulai-*
`השלים`; ZI `נפש`; *ištamašš-* `שמע`; *walliya-*, *walliyatar* `שבח`; {LÚ}SIPA `רועה`; *ḫanna-* / DI / DINAM `דן` / `דין`;
*šarnink-* `פיצה` (UT 107); *ēšḫar* `דם` (MK 106); *tuliya-* `אסיפה`; *aššul(i)* `טובה` / `בטובה`; *idālu-* `רע`;
*ḫandan* `באמת`; *parā ḫandant-* `הישר ביותר`; *naḫḫ-* `ירא`; *parkunu-* `טיהר`; *šuppi-* `קדוש`; ALAM `פסל` (P3); *arnu-*
`הגיע` (P3: MW 138, MK 49); DUMU.LÚ.U19.LU `בן־אדם` / `בני האדם`; *ariya-* `שאל באות`; *kāša* `הנה`; *kinuna* `ועתה`.
Not in these texts: *genzu-*, *mugai-*, *duwaddu*, *ḫinkan*, *lingai-* (only NĪŠ, MK 38), *galank-*, *tamašš-*, *upp(a)-*.

**Gate, name and formula bugs (escaped with a reason, never written around):** (1) **the `b` clauses** (HPM's ms-B parallel
editions of MW §X59–X68, 89b–159b) have an empty composite, so no gate licence can be read from them: MW 131b, 132b
(`שבח`), 133b (`יראה`, *auš-*), 142b (`שבח`), 148b (`נסך`) escaped – the licence text should include the manuscript lines;
(2) the `שבח` licence misses *waliya-* with one l (MW 142, *waliyanzi*); (3) the `רועה` licence misses *wēštara-*, the
Hittite reading of SIPA (MW 96b); (4) the `שבועה` licence misses NĪŠ without DINGIR (MK 38); (5) the name row {d}IŠTAR →
`אִשְׁתַּר` fires on {d}IŠTAR-*li* = Anzili (MW 46); (6) the Storm-god name row fires on {d}10 inside the personal name
Aki-Teššub (MK 153). **Base:** MW 1 was translated from ms A1 (its composite was empty in our base; mended 2026-12-26); MW 161 is in the base but was missing
from the skeleton (added, from ms B).

**Splits and collisions for the lead:** AṢBAT `תפסתי` (MW 122, the bird's *epp-*) against ST 1:8 IṢBAT `אחז`; *peran*
`קדימה` / `בראש` / `לפני (…)` by construction; GUNNI `אח` / `מוקדי־אש` (number); *aniya-* `נעשה` (MK 151, a colophon).

**Cruxes:** MW 6 *tarnaš* (the measure); MW 16 *iyanteš* (HPM "gefeiert"); MW 27 *parā tarna-* + infinitive (HPM "lasst
es, sie zu hören"); MW 115 *uwayanu-*; MW 136 *kulānitta*; MW 157 *mimmamešš-*; MK 6 *altanni-*; MK 30, 68, 105
*tarawiya-*; MK 38 NIŠ; MK 56 *ḫašatti*; MK 57 *neyari*; MK 62 *kuršāi*; MK 65 *nāeškettari*; MK 130 *arawanna-* SISKUR;
MK 142 *šunnaziant-*; UT 35 *išparzazi*; UT 83 *mawalli-*.

**Parallels for the index:** MW 95 – Ps 82:1 (the assembly of the gods); MW 96 – Ps 23:1; MW 97 – Ps 19:6 [divergence:
the sun rises from the sea]; MW 99 – Ps 36:7; MW 108 – Ps 22:10; MW 120 – Ps 84:4 (bird and nest; = PP 2:134); MW 142 –
Ps 148:7–9; MW 151 – Num 6:25; MW 83 – Gen 10:3, Ezek 27:14 (Togarmah, [cognate]); MK 2 – Lev 16:21 (confession as release);
MK 92 – Num 16:22 (one sins, all are punished); MK 94 – Gen 28:18 (the stele); MK 143 – Prov 25:25; UT 10 – 1 Sam 14:37,
28:6 (the king asks by oracle); UT 107 – 2 Sam 21:3 (restitution for the former king's wrong).

### Round 10 run 4, independent review, MW + MK + UT
Every entry read against the composite (and, for MW's `b` clauses and MW 1/161, against ms B / A1), with HPM's German as
a check. After the review `verify MW|MK|UT --strict` 0 problems; `check_bible_quotes.py` 0 problems on all six files.

**Tool-fix escapes.** Removed the 7 escapes the tool fixes made unnecessary: MW 46 (`[היתר שם: אִשְׁתַּר]`, {d}IŠTAR-*li*),
MW 142 (*waliyanzi*), MW 131b, 132b, 142b, 148b (empty composites, now licensed from ms B), MK 153 (`[היתר שם: אֵל
הַסְּעָרָה]`, Aki-Teššub). **Three escapes are still needed** (verify fails without them; left in place for the tool):
MW 96b `רועה` – ms B writes *wēštara-* syllabically, `ú-e-eš-ta-ra-aš`, which the licence `w[eē]št` does not read;
MW 133b `יראה` – ms B `a-⸢uš⸣-zi`: the half-brackets inside the word break the *auš-* licence; MK 38 `השבועה` – the
composite has `NIŠ` (no macron; ms `NI-EŠ`), and the licence reads `nīš|ni-iš|ni-eš` in the composite only (manuscripts
are read only for an empty composite).

**Lines changed (`>` lines):** MW 20 (brackets 13, fidelity 5, tense/mood 2), MK 10 (brackets 7, consistency 1, Hebrew 2),
UT 5 (brackets 5); notes and intros: MW 12 lines, MK 4, UT 2 (reserved words), plus the 8 escape lines.

**Notable fixes.**
- Brackets: a restored stem bracketed on the wrong word – MW 9 (`[של השמים] משתחווה` → `של השמים [משתחווה]`: ŠAMĒ
  keeps all but one sign, UŠKEN is restored), UT 48 (`את [הדבר] הזה` → `את הדבר [הזה]`), UT 49, UT 76; a restored god
  left unbracketed – MW 35, 36 (`{d}[10]` → `[אֵל הַסְּעָרָה]`), MW 50 (`taknaš {d}[UTU-uš DINGIR LÚ]{MEŠ}`); a preserved
  stem bracketed – MK 40, 68, 84, 99, UT 61, 71, MW 157 (*kanišša[nza]*), MW 154b; the `b` clauses brought in line with
  ms B: MW 94b (`[ולהם]` restored what B does not restore → `[…]`), 112b, 148b (B has the plural `NINDA.GUR4].RA{ḪI.A}`),
  149b, 151b (*iwar* is in the break, *armuwalašḫaš* preserved), 152b (`{d}UTU-aš iwar šer` all in the break), MW 160
  (a `[…]` after the end of the clause removed).
- Fidelity: MW 95 – `[A]N-aš GE6-iš KI-aš` are genitives ("the gods … of heaven, of the dark earth"; ms B writes them
  out, *nepiaš dankuyaš daganzipaš*), as 95b already had; MW 95b dropped *tūliya* ("אֶל האספה") – restored, and the B
  quotation in its apparatus completed; MW 168 has no *peran* (`קדימה` removed; = 193); MW 92b `שלהם` (*kuitaš*) as 92;
  MW 161 PAB `שבור` is the scribe's word, not an addition (no parentheses; PP 4:42).
- Tense/mood: MW 150, 150b *lē peškemi* `אַל אתן לך תמיד` → `אַל אתן לך` (a prohibitive with an iterative is a plain
  prohibition, guidelines §5.2).
- Consistency: MK 22 `[טענה עושה]` → `[טענה אני עושה]` (the fixed string).
- Hebrew: MK 140 `יותר` → `יוּתַּר` ("more"), MK 143 `שבעים` → `שְׂבֵעִים` ("seventy").
- Reserved words in notes / intros: `השאול` (MW 37 note, MK 138 note) → `העולם התחתון`; `כשופט` (MW 99) → `כדיין`;
  `פוקדים` (MW 92) → `מבקרים`; `האלוהי` (MW 11) → `קהל האלים`; `בעל` (MW 28, 89, MK 2) reworded; `הזרים` / `המלה
  הזרה` (MW 37, 136b, MK 30) → `הנכרים` / `סימן הגלוסה`; `הבכור` (MW 105); `מדבר` (MW 51); `ובמשפט` (MW 151);
  `שהכעיס` (MK 28, the reserved `כַּעַס`) → `שהִזְעִים`; `האשם` (UT 26); UT intro `השואל באלוהים` → `השואל`; the
  note's *tuliya-* `אסיפה` (MW 95) → `אספה` (P2).

**Left open for the coordinator.** The three escapes above (tool). MW 89b `המלכוּת` for MUNUS.LUGAL-*UTTI* ("queenship";
89 has `המלכה`): kept, a reading the lead may align. Borderline partial restorations left as drafted (MW 2 `[mem]iaš`,
MW 64 `šaḫ[ḫaniya]` `[שַׁחַנִיָּה]`, MK 4 `[l]ā[weni]` `[נַתִּיר …]`, MW 95b `[ne-p]í-aš` `[השמים]`, UT 65 `ē[šta]`).
The translator's splits (AṢBAT `תפסתי` / ST IṢBAT `אחז`; *peran* by construction; GUNNI) and cruxes stand.

# Proposals and progress – HP and PD (Round 10 run 4, translator of HP + PD)

For the coordinator to merge into `project.md` (Progress, Proposals). Written beside the MW/MK/UT translator, who works in
the same folder: I edited none of their files nor `project.md`.

## Progress
- **HP** (CTH 383.1–2, Ḫattušili III and Puduḫepa): 200/200 entries, `annotated-HP.rtl.md`; intro
  `translation--intro-HP.rtl.md`. `verify HP --strict`: 0 problems.
- **PD** (CTH 384.1–3, Puduḫepa): 190/190 entries, `annotated-PD.rtl.md`; intro `translation--intro-PD.rtl.md`.
  `verify PD --strict`: 0 problems (one listed repeated-line difference, justified in the entry: PD 1:86 `ša` is a
  broken word, GI 3:59 reads `של?`).
- `check_bible_quotes.py` on the four files: 0 problems.
- The three review passes done on both keys (fidelity: brackets, rank-3 disagreements; consistency: lexmap by lemma,
  HP ↔ PD ↔ MK; Hebrew, and a script scan of notes and intros for the reserved words).

## Proposals

### Round 10 run 4, translator of HP + PD
**The vow.** PD has **no** *malt-* / *maltešnar*: Puduḫepa's promises (PD 1:119–1:120 to Lelwani, 1:131 Zintuḫi, 1:142
Mezzulla, 1:161–1:163 the Storm-god of Zippalanda) are plain conditionals, *mān* … *-ši* / *-ti* (2sg present) … *iyami*
/ *peḫḫi* (1sg present) = `ואם … – אעשה / אתן`. So `נדר` stays out and no licence is needed now; the [absent] is recorded
at PD 1:119 (with 1 Sam 1:11, 1 Sam 6:5). **Proposed licence for later texts** (Puduḫepa's vow tablets, CTH 584–585, if
ever taken): `נֶדֶר` / `נָדַר` licensed only by *maltešnar* / *malt-* (licence regex `malt`), since that is the Hittite vow
term proper; until then `הבטחה` / `הבטיח` for any other promise word.

**Fixed strings (copy byte for byte):**
- The Sun-goddess's address (HP 1:1 = PD 1:1, 1:58): `לאֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה, גבירתי, גבירת ארצות חַתִּי, מלכת
  השמים והארץ`; the goddess in the feminine (`אַתְּ`, `אֲמָתֵךְ`), the Storm-god of Zippalanda in the masculine
  (`אֲמָתְךָ`, `הוֹדַע`, `הַגַּע`, `הֵעָנֵה`). DINGIR-LIM / DINGIR-LUM of a goddess `אֵלָה` / `הָאֵלָה`, of a god `אֵל`.
- `חַתּוּשִׁילִי, עבדך, (ו)פּוּדוּחֶפָּה, אֲמָתֵךְ, טענה כך עשו:` (HP 1:8); `… אני, פּוּדוּחֶפָּה, אֲמָתֵךְ, טענה עשיתי:` (PD
  1:58, 1:136); *arkuwar ēššaḫḫi* `טענה אני עושה` (PD 1:157).
- The refrain `את זה, אֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה, גבירתי, אַתְּ יודעת.` (*n=at … šakti*, PD 1:15 = 1:38 = 1:78; HP 1:89
  as a question `לא [יודעת]?`).
- *kāri tiya-* "give in, comply" = `הֵעָנִי לי!` (PD 1:59 = 1:64), `הֵעָנֵה!` (1:150), `נַעֲנֶה` (1:62); the proverb `"לאשה
  שעל הַמַּשְׁבֵּר הָאֵל נַעֲנֶה."` (PD 1:62; *ḫarnau-* "birth-stool" = `מַשְׁבֵּר`, [equivalent] Isa 37:3, Hos 13:13).
- The intercessor chain (PD 1:127–1:159): *parā arnu-* `הלאה הַגִּיעִי` / `הלאה הַגַּע` / `הלאה מַגִּיעָה` (P3 *arnu-* `הִגִּיעַ`);
  *tarkummai-* `הודיע` (KZ); *parranda memai-* `מעבר אומרת` (IN *parranda* `מעבר`); *uwainu-* "make pitiable" `עשה
  עלובה` (PD 1:139, 1:141, 1:152, 3:5; `רחמים` is *genzu-*'s); *ištamašš-* … *UL waḫnu-* `שומעים … לא מסובבים`.
- The Nerik argument, identical in both keys: *SAG.DU … ZI … uššaniške-* `את ראשי (ו)את נפשי הייתי מציע למכירה` (HP
  1:101; PD 1:32, 1:154 3rd person); *wete-* `בנה` (`בחזרה בנה`); *dariya-* "toil" `עמל` (HP 1:118, 1:137; PD 1:153);
  *tarḫ-* `גבר` (HP 1:104, PD 1:18, 1:25: SH's `גבר`; HP 1:104 moved from my draft's `ניצח`); *šarā dā-* `לקח למעלה`
  (HP 1:5, PD 1:9); *ZI-anza ēšta* "was (the deity's) wish" `בנפש היה` (HP 1:17–1:47, 1:67; Gen 23:8 `אִם יֵשׁ אֶת
  נַפְשְׁכֶם`); *karū* "already" `לפנים` (F2), *DINGIR-LIM-iš kišat* "died" `נעשה אֵל`; *IŠTU SAG.DU-ŠU* `בראשו`.

**New renderings (lemma → Hebrew, lines):** *tapar-* (Luw.) `משל` (HP 1:2; Luwian 3sg *-ti*), *tapariya-* "decision"
`החלטה` (HP 1:26, 1:35, 1:42, 1:52); *zuppari-* `לפיד` (HP 1:1, SI); *šallakartai-* `העליב` (1:10); *tepnumar* `השפלה`
(1:17, 1:19); *kuwatqa* `באופן כלשהו`; *arnummar* `ההגעה` (1:35, 1:38: the transfer of the gods); GEŠPU-*aḫḫ-* `כפייה`
(1:36); *weritešš-* `נבהל` (1:39, HE); *ḫarga-* / *ḫarganna-* `אובדן` (HP 1:46, 1:49; PD 1:43; not `אבדון`, the Bible's
netherworld); *antuḫšatar* of a household `הפמליה` (HP 1:45; PP's `האוכלוסייה` is a land's: a split by sense);
*appezzi-* `האחרונים`; *kariyašḫa-* "consideration, compliance" `התחשבות` (HP 1:69, 1:129–1:130; UL 2:101 has
`חנינה`, reserved here by P0 – the lead may align UL); *pašiḫai-* `מעך` (UL); *kurkurimma-* `חשש` (1:111);
*warḫueššar* `סבך`; *ašešanu-* `הושיב` (GI); *uda-* `הביא`; *NÍG.TUKU* `עושר`; *daḫanga-* `הַדַּחַנְגָּה` (transcribed);
*šai-* "seal in" `סגר` (1:130; not *šāi-* `זָעַם`); *waškuwan-* `משגה` (1:157); *weriya-* part. `מוזעק` (EL `הזעיק`);
*išḫanattalla-* `קרוב־הדם` (HP 2:33; `גואל הדם` kept out, root גאל reserved); *ḫuwappa-* `המזיק` (2:6; `רע` is
*idālu-*'s); *takšan* `יחד`; *dammešḫa-* `עושק`; ÙMMEDA `הָאֹמֶנֶת`; *duškiya-* `שימח`; *imma* `אכן` (IN, SH).
PD: {d}*ḫepat* `חֶבַּת` (the name row); *arallai-* `צירף` (PD 1:10; `צירף` is SH's *ḫarp-* "join" too – same sense, two
verbs: for the lead); *pul-* "lot" `בהגרלה` (PD 1:11: `גורל` reserved); *ḫap(p)-* mid. `הוקצה`; *pittalai-* `הפקיר`
(AS); *ḫantezzi-* `הראשונים`; *annalli-* `הקודם` (PD 1:6, 1:55, with MK 58); *ištapp-* `סגור`; *ḫazziwi-*
`עבודת־פולחן` (AA); *parḫ-* `רדף`; *aggatar* "death" `מיתה` (PD 1:44; a man's *ḫinkan* `מוות`, SH); *tuḫš-* `נקטע`;
*daḫušiyai-* `שתק`; *wek-* `ביקש`, *wekuwar* `בקשה`; *ḫarp-* mid. `הצטרף` (IL; PD 1:98, 1:156, with F18 `בטובה`);
*aršanattalla-* `המקנא`; *išpar-* with GÌR "trample" `רמס` (AS *išpar-* "spread" `פרש`: split by sense); *kanganu-*
"weigh" `שקל`; *mašiwant-* `כגודל`; ALAM `פסל` (P3); *ḫašša-* `נכדה`, *ḫuḫḫa-* `סב`, *ḫanna-* (grandmother) `סבתא`;
TUDITTUM `סיכה`; *unuwašḫa-* `תכשיט` (IN); {KUŠ}ARITUM `מָגֵן`; MA.NA `מָנֶה`; NAM.RA `שבויים` (HL1);
*maninkuwant-* `קצר`; {MUNUS}É.GI4.A `כלה`; DUMU.LUGAL `נסיך`; *kanešš-* `הכיר`.
Names: `קָטַפָּה` (Katapa, HP 1:91, PD 1:28), `פּוּפּוּתַנָה` (Puputana, PD 1:163), Ḫakpiš `חַקְפִּישָּׁה` (as MW 75).

**P2 / P3 rows checked against HP and PD:** confirmed – *arkuwar* `טענה` (HP 1:8, 2:4 `טוען`; PD ×5), *genzu-* `רחמים`
(HP 1:51), *genzuwai-* `רַחֲמִי!` (HP 1:138), *waštul* / *wašta-* `חטא` (HP 1:124–1:131), *ḫanna-* `דן` (HP 1:50, 2:2),
DI / *DINU* `דין`, *šarnink-* `פיצה` (HP 1:58, 1:62; PD 1:151), *ḫandandatar* `יושר` (PD 1:126), *tuliya-* `אספה` (HP
1:154–1:164, PD 1:70), *lingai-* `שבועה` (HP 2:23), *šanḫ-* `דרש` (HP 1:119, 1:126; PD 1:19, 1:21), *idālu-*
`רע` / `הָרָעָה`, *kartimmiya(tt)-* `זָעַם` / `זַעַם`, *tamašš-* `לחץ` (HP 1:112–1:113), *aššul(i)* `בטובה`, *parkunu-*
`טיהר` (PD 1:51), *naḫḫ-* `ירא` (PD 1:76, 1:83), *nakki-* `נכבד` (P3; HP 1:156), *nakkiyatar* `כובד` (HP 1:7, 1:64; KU),
GÉME-KA `אֲמָתֵךְ` / `אֲמָתְךָ`, GÉME-KUNU `אֲמַתְכֶם`, DUMU.NAM.LÚ.U19.LU / DUMU AMILUTTI `בני האדם` / `בן־אדם`,
*arnu-* `הִגִּיעַ` (P3), *uda-* `הביא` (P3), ALAM `פסל` (P3). Not in HP / PD: *ḫinkan* "plague", *ariya-*, *takšulai-*,
*peran tarna-*, {LÚ}SIPA, *walliya-*, *mugai-*, *duwaddu*.

**Gate and name bugs (escaped, never written around):** (1) the Storm-god name row `\{d\}(?:im|10|…)` fires on the
name Urḫi-Teššub ({m}urḫi-{d}10-up / {d}IM-up: HP 1:65, 1:107; PD 1:35, 1:102) – exclude `urḫi-\{d\}`; (2) the `מגדל`
gate (SR's tower) reads the participle of *šallanu-* "raise" (`מגדל`, HP 1:134; UL 1:6 has the same word) – license
it by *šallanu-* or limit it to AN.ZA.GÀR lines; (3) PD's {d}*ḫepat* matches only the old row `חֶבַּת` (I followed it;
the corpus might prefer `חֶפַּת`, since HPM and P1 transcribe *p*); (4) the `ירא` gate passes `יֵרָאוּ` "they will be
seen" (HP 1:164) only because `יראו` is missing from its word list – fine here (*auš-*), but the list may want it.

**Rank-3 disagreements worth the lead's eye:** HP 1:2 (*taparti* is Luwian 3sg: my draft's 2sg corrected to HPM's);
HP 1:16 / 1:34 (*šakta* 2sg: "you who knew", not a question); HP 1:50 (`עליו` "about him", the son); HP 1:59 (2sg
mid. `אַל תמשכי`); HP 1:126 (HPM supplies a negation that the composite lacks: we read a question); HP 1:98 (*šer
daḫḫun* `עליי לקחתי`, HPM "took [the city]"); HP 1:43 *wet* (`*לימים*`, as HPM "später"; PP keeps "came").

**Cruxes:** HP 1:4 *IŠTU ŠA* (`מאשר ל…`); HP 1:73 *GAB-i pašiḫai-* ("rubbed it on your breast"); HP 1:88 *IKTAŠAD
… šakuwašš[a-]*; HP 1:92 *-za memai-* "accept" (`לא אמרתי (כן)`); HP 1:130 *:yašḫanduwanti* (`הנאמן`?); HP 1:159
*EGIR-an ar-* (`מאחוריו עומד` = takes care of it); HP 2:15 / 2:34 *tāišten* pret. or imp.; PD 1:4 the "cedar land";
PD 1:11 *pulaz … ḫaptat*; PD 1:69, 1:75–1:77 (broken); PD 1:103 *maninkuwantaš* ("of short [life]").

**Parallels for the index:** HP 1:5–1:6 – 1 Sam 2:7, Ps 113:7 (the deity who raises and casts down); HP 1:7 – Deut
32:8–9 (the land taken as the god's portion); HP 1:8 – Job 13:6 (the plea as a case); HP 1:14 – 1 Kgs 15:13 (the
queen mother deposed); HP 1:17 – Gen 23:8 (`אִם יֵשׁ אֶת נַפְשְׁכֶם`); HP 1:58 – 1 Kgs 2:33 (paid on his head); HP
1:59 – 1 Kgs 21:29, 2 Kgs 20:19 (not in my days) [divergence]; HP 1:97 – Ps 40:3 (brought up from the depths); HP
1:100 – Amos 9:14; HP 1:101 – Judg 12:3 (life in one's hand); HP 1:116 – Num 23:10; HP 1:117 – Ps 8:5; HP 1:119 – 1 Kgs
3:11 (wealth not sought); HP 1:124 – Lam 5:7 [divergence]; HP 1:127 – Mic 7:19, Isa 38:17 (sin cast away); HP 1:135 –
Exod 2:9 (the nurse's wage); HP 1:138 – 2 Kgs 20:6 (for the city's sake); HP 1:160 – Ps 82:1 (the assembly); HP 2:33 –
Num 35:19 (the blood-avenger). PD 1:8 – Deut 32:9; PD 1:11 – 1 Chr 24:5 (priestly lots); PD 1:62 – Isa 37:3, Hos 13:13
(the birth-stool); PD 1:67, 1:115 – Ps 21:5 (life and length of days for the king); PD 1:73 – 1 Chr 29:9 (`בְּלֵב
שָׁלֵם`); PD 1:103 – Job 14:1 (`קְצַר יָמִים`); PD 1:106 – 2 Chr 19:7 [divergence: gods that can be bribed]; PD 1:114 –
Deut 8:3 (life from the god's mouth); PD 1:119 – 1 Sam 6:5 (golden images to the god who strikes), 1 Sam 1:11 (a woman's
conditional promise, "your maidservant") [absent: no vow word]; PD 1:122 – Song 8:6 (the seal on the heart); PD 2:10 –
2 Sam 7:13 (the throne of kingship).

### Round 10 run 4, independent review, HP
Written into this file, not `project.md`, at the coordinator's request; `proposals-HP-PD.md` and `annotated-PD*` untouched.
I read all 200 entries against the composite (the manuscripts from `data HP` wherever a bracket was in doubt), with HPM's
German as a check. Afterwards `verify HP --strict` gives 0 problems, and `check_bible_quotes.py` on `annotated-HP.rtl.md`
and `translation--intro-HP.rtl.md` gives 0 problems.

**The translator kept editing during the review.** The HP translator was still revising `annotated-HP.rtl.md` while I
worked (around 07:07). They changed 1:86, 1:100, 1:104 (`גוברים`), 1:120, 1:135, 2:19 and 2:24. Their fixes to 1:120,
2:19 and 2:24, which removed brackets inside Hebrew words (`[…]תי`, `ו[…]י`, `[…]נו`), match what I had planned. I edited
on top of their version with exact-string replacements.

**Tool-fix escapes in MW and MK (as instructed).** I removed the three escapes that the tool fixes made unnecessary: MW
96b (`רועה`, *ú-e-eš-ta-*), MW 133b (`יראה`, *a-uš-*) and MK 38 (`השבועה`, *NIŠ*). No `[היתר …]` is left in MW or MK.
`verify MW MK --strict` gives 0 problems.

**Lines changed in HP (`>` lines, 11):**
- Brackets (6): 1:17, 1:27, 1:30, 1:64, 1:100, 1:154.
- Tense or mood (1): 1:10.
- Fidelity (3): 1:41, 1:123, 2:20.
- Hebrew (1): 1:28.

I also changed the פירוק bullets of these entries to match. Separately, 8 lines of notes and intro were changed for
reserved words and the Hebrew.

**Notable fixes.**
- Brackets:
  - 1:17 `[… ההשפלה, אם בנפש] הייתה` → `[… ההשפלה, אם] בנפש הייתה`. The ZI sign is partly preserved (`Z]I-an-za`), so the
    line now matches 1:16 and 1:33.
  - 1:27 `[אֵלַת־הַשֶּׁמֶשׁ שֶׁל] אֲרִינָּה` → `[… של] אֲרִינָּה`. The Sun-goddess is restored only in HPM's German, and
    the composite has an empty break there. In the same line, `[EGIR-p]a` keeps only its last sign, so it becomes
    `[בחזרה]`.
  - 1:30: removed a `[…]` after *nini[kta]*, which the composite does not have.
  - 1:64 *ḫa-[an-da-aš]* (only one sign preserved) → `[למען]`.
  - 1:100 `{URU}n[e-ri-iq-qa-an URU-an]` → `[את העיר נֵרִיק]`. Only the first sign survives, and the translator's
    `את [העיר] נֵרִיק` left the restored name unbracketed.
  - 1:154 `[{URU}ḫa-at-tu]-ša-aš` (only the ending is preserved) → `[של חַתּוּשָׁה]`.
- Tense or mood: 1:10 *mān* "if" (HPM "falls"): `וכאשר` → `ואם`. The king does not concede that his father offended the
  gods.
- Fidelity:
  - 1:41 is a relative clause that depends on 1:42 (HPM "welcher Gottheit er … gab, [auch] in jenen Befehl …"). The
    draft made it a main clause. It now reads `… לאיזה אֵל שהיה נותן (אותם) –`.
  - 1:123 addresses two deities with a 2pl verb (*iyatten*). The draft's singular feminine `ואילו אַתְּ,` was dropped.
  - 2:20 *ANA NINDA.KAŠ* is a dative: `ולחם־השכר` → `וללחם־השכר`.
- Hebrew: 1:28 `לִמְשֹׁךְ` is now unvocalized `למשוך`, as in 1:60.
- Reserved words in the notes' own prose:
  - 1:6 note: `שורת שבח` (`שבח` is gated to *walliya-*) → `מליצה`.
  - 1:46 note: `שם השאול` → `שם העולם התחתון`, as in the MW review.
  - 1:97 note: `בתהום` → `במצולות`.
  - 1:106 note: `מה שהאל רצה` → `ביקש`.
  - 1:116 note: `שבועה של נאמנות` (*aggallu* is not *lingai-*) → `הצהרה`.
  - 1:58 note: `האשמה` → `האחריות`.
  - 1:13 note: `באשמת כשפים` → `כמכשפה`.
  - Intro: `אינו מודה באשמה` → `אינו מודה בדבר`.
- Names: in the 1:13 note, `שֻׁפִּילוּלִיוּמָה` → `שׁוּפִּילוּלִיוּמָה`, the P1 form.

**Left open for the coordinator.**
- *uttar* is rendered `עניין` throughout HP (1:53–1:61, 1:155–1:163; PD 1:83), against `דבר` in the rest of the Hittite
  corpora. Inside HP it separates *uttar* from *memiya-* `דבר`, but HP 1:112 has *uddār* `הדברים`. I left this to the
  lead.
- Some partial restorations are borderline and I left them as drafted. Each keeps the first sign or most of the stem:
  1:16 `and[a k]wiš`, 1:25 `[n=a]t` `[ואותו]`, 1:40 `d[ašket]` `[היה לוקח]`, 1:43 `{f}da-n[u-ḫé-pa]`, 1:89 `š[akti]`,
  1:91 `{URU}ḫa-at-[tu-ša-an]`, 1:128 `da[liyaši]`.
- `ואַתְּ,` before a vocative and an imperative (1:59, 1:127, 1:130, 1:138) adds a pronoun the Hittite lacks. AR, GA and
  PD do the same, so I kept it as house style.
- 1:61 *parā iya-* `קידם` (HPM "begangen") stands; 1:53 and 1:55 have plain *iya-* `עשה`.
- The translator's gate and name bugs and cruxes are in `proposals-HP-PD.md`, not repeated here.

### Round 10 run 4, independent review, PD

All 190 entries were read against the composite (`data PD`), with HPM's German (`tr PD`) used as a check. After the review,
`verify PD --strict` reports 0 problems. It still lists one repeated-line difference, PD 1:86 against GI 3:59, which the
translator justified. `check_bible_quotes.py` on `annotated-PD.rtl.md` and `translation--intro-PD.rtl.md` reports 0
problems.

**Tool-fix escapes.** Both PD escapes were removed: PD 1:35 and 1:102 (`[היתר שם: אֵל הַסְּעָרָה]`, Urḫi-Teššub). The
`(?<!-)` fix covers them, and verify passes without them. PD had no `מגדל` escape, so nothing was left to remove for the
*šallanu-* fix. PD has no escapes left.

**Coordinator's decision applied.** *uttar* = `דבר`: PD 1:83 `בעניין` → `בדבר`, with its פירוק bullet changed to match.

**Lines changed (`>` lines): 13.** Brackets 8, fidelity 3, consistency 2, tense/mood 0. Notes and headings: 2 escape
removals, 2 section headings, the uttar פירוק, 3 פירוק bullets that only follow a line change (1:5, 1:102, 1:109), and
reserved words on 4 lines of `annotated-PD` (line 3 and the notes of 1:103 and 1:119). The intro had 9 replacements.

**Notable fixes.**
- Brackets (a restored stem means the whole word is bracketed):
  - PD 1:18 `[הארצות החיצוניות]` → `הארצות [החיצוניות]`: only *araḫzena-* is restored, and KUR.KUR is preserved.
  - Stems restored but the word was left unbracketed:
    - 1:96 `[{d}lili]waniš` → `[לֶלְוַנִי]`.
    - 1:114 `[ŠA {f}puduḫ]e[pa]` → `[ושל פּוּדוּחֶפָּה]`.
    - 1:115 `[ARAD-K]A` → `[עבדך]`.
    - 1:136 `[ammu]qq=a` `וגם [אני]` and `[ark]uwar` `[טענה] עשיתי`.
    - 1:139 `[nu=mu=k]an` → `[ואותי]`.
    - 1:140 `[GAŠA]N-YA` → `[גבירתי]`, which matches 1:107.
    - 1:156 `[EN-Y]A` → `[אדוני]`.
- Fidelity:
  - 1:5 `שם` "there" is not in the text → `(שם)`. HPM also has "(dort)".
  - 1:109 `… המקנאים, הָרָעִים […], לפני אַל תפנו` read as if the envious were an apposition to the gods. The postposition
    *peran* governs them, so it now reads `לפני המקנאים, הָרָעִים […], אַל תפנו`. EN.MEŠ is vocalized `אֲדוֹנֵי` "lords of"
    so that it does not read as "my lord".
  - 1:151 removed an added `ו` before `למען`.
- Consistency:
  - 1:83 *uttar* `בדבר` (the coordinator's decision).
  - 1:102 UN-*naš* `בני האדם` → `האדם`: P2 *antuḫša-* `אדם`, as UN-*ni* `באדם` in 1:99. `בני האדם` belongs to
    DUMU.NAM.LÚ.U19.LU (1:61).
- Headings:
  - § 2 `וחֶפַּת` → `וחֶבַּת`, the line's form (the name row).
  - § 16 `"אם תגיע את הדברים"` → `"ואם … הלאה מַגִּיעַ"`. The heading was a quotation that did not match the line.
- Reserved words in notes and the intro:
  - `משפט` (sentence, clause; the root שפט) → `פסוקית` (annotated header, intro). `משפט(י) תנאי` → `תנאי` / `תנאים`
    (1:119 note, intro).
  - `בעלה` (`בעל`) → `בן זוגה` / `חַתּוּשִׁילִי` (1:103 and 1:119 notes, 5 places in the intro).
  - `דמות` / `דמויות` (Gen 1:26) → `צורה` / `צורות` / `אישיות` (1:119, intro).
  - `המכה` (`הכה`) → `הנגע` / `שהביא את הנגע` (1:119, intro).

**Left open for the coordinator.**
- Borderline partial restorations left as drafted:
  - 1:33 `mena]ḫḫanda` `לקראתו`.
  - 1:42 `ša]kti`.
  - 1:57 `k[witm]an` `כל עוד`.
  - 1:107 and 1:129 `[išt]ama-` (`תשמעי` / `שומעת`).
  - 1:132 `[ANA]` rendered with an unbracketed genitive `של`. The translator gives the reason in the entry.
  - 1:83 `[udd]anī` `בדבר`.
- 1:52 and 1:57 *peran EGIR-pa uwa-* `בחזרה לפניכם באים` (HPM "sich kümmern um"). This is the same construction as MW's
  *peran EGIR-pa iya-* `קדימה ובחזרה מתקדמים` and PP's `לפני … בחזרה התקדמתי`, but with another verb. For the lead.
- The translator's proposals stand: {d}*ḫepat* `חֶבַּת` versus a possible `חֶפַּת`, *arallai-* / *ḫarp-* `צירף` /
  `הצטרף`, and the cruxes.

## Part MW: parallels index (Muwatalli II to the assembly of the gods, CTH 381)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-MW.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 83 | `{d}10 {URU}tegarama DINGIR LÚ{MEŠ} DINGIR MUNUS{MEŠ} ḪUR.SAG{MEŠ} ÍD{MEŠ} ŠA KUR {URU}tegarama` | אֵל הַסְּעָרָה של תֹּגַרְמָה, הָאֵלִים הזכרים, הָאֵלוֹת, ההרים, הנהרות של ארץ תֹּגַרְמָה; | בראשית י:ג; יחזקאל כז:יד | [cognate] | `וּבְנֵי גֹּמֶר אַשְׁכְּנַז וְרִיפַת וְתֹגַרְמָה` (בראשית י:ג) – תֶּגַרַמָה החתית מזוהה בדרך כלל עם "בית תוגרמה" של המקרא (יחזקאל כז:יד), באזור גוּרוּן של היום; לכן נכתבה בצורת המקרא (הנחיות §6.4). |
| 95 | `DINGIR LÚ{MEŠ} DINGIR MUNUS{MEŠ} [A]N-aš GE6-iš KI-aš nepiš tekan alpuš IM{ḪI.A}-uš tetḫimaš wantewantemaš tuliyaš pēdaš …` | הָאֵלִים הזכרים, הָאֵלוֹת של השמים, של הָאֲדָמָה הָאֲפֵלָה, שמים, ארץ, העננים, הרוחות, הרעם, הברק, מקום האספה – המקום אש … | תהלים פב:א | [equivalent] | `אֱלֹהִים נִצָּב בַּעֲדַת אֵל בְּקֶרֶב אֱלֹהִים יִשְׁפֹּט` (תהלים פב:א) – אספת האלים, ומקום שבו "מתייצבים" לדין; אצל החתים המקום עצמו הוא אל שנקרא. מוטיב משותף, לא מקור. |
| 96 | `{d}UTU ŠAME EN-YA ŠA DUMU.LÚ.U19.LU {LÚ}SIPA-aš` | אֵל הַשֶּׁמֶשׁ של השמים, אדוני, רועה בני האדם! | תהלים כג:א | [equivalent] | `יְהוָה רֹעִי לֹא אֶחְסָר` (תהלים כג:א) – האל כרועה; כאן השמש, רועה כל בני האדם. |
| 97 | `šarā=kan uwaši nepišaš {d}UTU-uš arunaz` | למעלה אתה בא, אֵל הַשֶּׁמֶשׁ של השמים, מן הים, | תהלים יט:ו | [equivalent] | `וְהוּא כְּחָתָן יֹצֵא מֵחֻפָּתוֹ` (תהלים יט:ו) – עליית השמש; |
| 97 | `šarā=kan uwaši nepišaš {d}UTU-uš arunaz` | למעלה אתה בא, אֵל הַשֶּׁמֶשׁ של השמים, מן הים, | – | [divergence] | : כאן השמש עולה מן הים. |
| 99 | `{d}UTU ŠAME EN-YA ŠA DUMU.LÚ.U19.LU-TI UR.GI7-maš ŠAḪ-aš gimrašš=a ḫwitnaš DINAM UD-tili zik {d}UTU-uš ḫanneškeši` | אֵל הַשֶּׁמֶשׁ של השמים, אדוני – של בני האדם, של הכלב, של החזיר ושל חיות הַבָּר את הדין יום־יום אתה, אֵל הַשֶּׁמֶשׁ, דן. | תהלים לו:ז | [equivalent] | `אָדָם וּבְהֵמָה תוֹשִׁיעַ יְהוָה` (תהלים לו:ז) – אדם וחיה תחת השגחת האל; אצל החתים – דין, יום־יום. |
| 108 | `{d}10 piḫaššaššiš=ma=mu annaz dāš` | ואילו אֵל הַסְּעָרָה שֶׁל הַבָּרָק לקח אותי מִן הָאֵם, | תהלים כב:י | [equivalent] | `כִּי אַתָּה גֹחִי מִבָּטֶן מַבְטִיחִי עַל שְׁדֵי אִמִּי` (תהלים כב:י) – האל הלוקח את התינוק מאמו ומגדלו; מוטיב משותף (גם KZ). |
| 120 | `MUŠEN-iš {GIŠ}taptappan EGIR-pa ēpzi` | הצפור – את הקן בחזרה היא תופסת, | תהלים פד:ד | [equivalent] | `גַּם צִפּוֹר מָצְאָה בַיִת וּדְרוֹר קֵן לָהּ` (תהלים פד:ד) – הצפור והקן כמשל למחסה; מוטיב משותף. |
| 142 | `nu=tta DINGIR{MEŠ} ŠAME ḪUR.SAG{MEŠ} ÍD{MEŠ} waliyanzi` | ואותך הָאֵלִים של השמים, ההרים, הנהרות ישבחו! | תהלים קמח:ז | [equivalent] | `הַלְלוּ אֶת יְהוָה מִן הָאָרֶץ … הֶהָרִים וְכָל גְּבָעוֹת` (תהלים קמח:ז–ט) – ההרים שותפים לשבח האל; מוטיב משותף. |
| 151 | `nu=mu {d}10 piḫaššaššiš EN-YA armuwalašḫaš iwar šer armūwalai` | ולי, אֵל הַסְּעָרָה שֶׁל הַבָּרָק, אדוני, כמו אור הירח מלמעלה הָאֵר כירח! | במדבר ו:כה | [equivalent] | `יָאֵר יְהוָה פָּנָיו אֵלֶיךָ` (במדבר ו:כה) – אור האל המאיר על האדם כסימן של רצון; כאן אור הירח הרך, ובשורה הבאה חום השמש; מוטיב משותף. |


## Part MK: parallels index (Muwatalli II to the Storm-god of Kummanni, CTH 382)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-MK.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2 | `nu=šši ḫarātar waštull=a p[e]ran t[arnumeni]` | ולפניו את העברה וגם את החטא [נְשַׁלֵּחַ], | ויקרא טז:כא | [equivalent] | `וְהִתְוַדָּה עָלָיו אֶת כָּל עֲוֹנֹת בְּנֵי יִשְׂרָאֵל` (ויקרא טז:כא) – ההודאה בטקס השילוח של ויקרא טז; אצל החתים ההודאה עצמה היא "שילוח" העברה לפני האל. |
| 92 | `ANA KUR-TI=ma=at=kan lē anda šan(a)ḫti` | ואילו בארץ אותו אַל תדרוש! | במדבר טז:כב | [equivalent] | `הָאִישׁ אֶחָד יֶחֱטָא וְעַל כָּל הָעֵדָה תִּקְצֹף` (במדבר טז:כב) – הטענה שאין להעניש את הכלל על חטא היחיד (גם AR 1:122–1:125); מוטיב משותף. |
| 94 | `mān {GIŠ}GU.ZA {d}10 {NA4}ZI.KIN kwiški katta laknut` | אם את כסא אֵל הַסְּעָרָה, את המַצֵּבָה, מישהו מטה הִטָּה, | בראשית כח:יח | [equivalent] | `וַיִּקַּח אֶת הָאֶבֶן אֲשֶׁר שָׂם מְרַאֲשֹׁתָיו וַיָּשֶׂם אֹתָהּ מַצֵּבָה` (בראשית כח:יח) – האבן הזקופה כמושב האל; בחַתִּי ה־*ḫuwaši* היא אבן הפולחן שבה האל נוכח. |
| 143 | `išpiyanteš=ma=nnaš ANA ME KAṢI maḫḫan` | וכמו שאנחנו שְׂבֵעִים במים קרים, | משלי כה:כה | [equivalent] | `מַיִם קָרִים עַל נֶפֶשׁ עֲיֵפָה` (משלי כה:כה) – מים קרים כדימוי של רוויה ורווחה (גם SH 207); מוטיב משותף. |


## Part HP: parallels index (Ḫattušili III and Puduḫepa, CTH 383)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-HP.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1:5 | `šarā kwiš daškeši` | אַתְּ, אשר לוקחת למעלה, | תהלים קיג:ז; שמואל א ב:ז | [equivalent] | `מְקִימִי מֵעָפָר דָּל … מֵאַשְׁפֹּת יָרִים אֶבְיוֹן` (תהלים קיג:ז) – האל המרים והמשפיל; וכן `יְהוָה מוֹרִישׁ וּמַעֲשִׁיר מַשְׁפִּיל אַף מְרוֹמֵם` (שמואל א ב:ז). כאן הניגוד הוא בין "לקחת למעלה" ל"השליך הלאה", והנושא הוא המלכים. |
| 1:7 | `ANA DINGIR{MEŠ}=z(a) menaḫḫanda KUR.KUR{ḪI.A} {URU}ḫatti šarraz ŠA {d}10 {URU}nerik {d}10 {URU}zippalanda DUMU-KA nakkiy …` | מול הָאֵלִים – את ארצות חַתִּי (כ)חלק לקחת לעצמך, למען כובדם של אֵל הַסְּעָרָה של נֵרִיק (ו)אֵל הַסְּעָרָה של זִיפַּלַנְ … | דברים לב:ח | [equivalent] | `בְּהַנְחֵל עֶלְיוֹן גּוֹיִם … כִּי חֵלֶק יְהוָה עַמּוֹ` (דברים לב:ח–ט) – האל הגבוה שלוקח לעצמו ארץ כחלקו מבין האלים; כאן האלה לוקחת את חַתִּי למען בנה. |
| 1:8 | `{m}ḫattušiliš ARAD-KA {f}pud[uḫ]epaš GÉME-KA arkuwar kiššan iyat` | חַתּוּשִׁילִי, עבדך, (ו)פּוּדוּחֶפָּה, אֲמָתֵךְ, טענה כך עשו: | איוב יג:ו | [equivalent] | `שִׁמְעוּ נָא תוֹכַחְתִּי וְרִבוֹת שְׂפָתַי הַקְשִׁיבוּ` (איוב יג:ו) – הטענה כפריסת תיק לפני בית הדין. |
| 1:14 | `ABU-YA GIM-an {f}tawannan[n]an MUNUS.LUGAL tepnut` | כיצד אבי את תַּוַנַּנָּה, המלכה, השפיל, | מלכים א טו:יג | [equivalent] | `וְגַם אֶת מַעֲכָה אִמּוֹ וַיְסִרֶהָ מִגְּבִירָה` (מלכים א טו:יג) – מלך מוריד את הגבירה, אשת המלך הקודם, ממעמדה; שם בשל פולחן, כאן בדין בבית המלך. |
| 1:51 | `genzu=ya=mu ēšta` | וגם רחמים היו לי. | – | [equivalent] | `רַחֲמִים` – *genzu-* הוא "חיק" ו"רחמים" כאחד, כמו העברית `רֶחֶם` / `רַחֲמִים` (P2). |
| 1:58 | `n=at IŠTU SAG.D[U-Š]U karū parā šarnikta` | ואת זה – בראשו – לפנים פיצה במלואו. | מלכים א ב:לג | [equivalent] | `וְשָׁבוּ דְמֵיהֶם בְּרֹאשׁ יוֹאָב` (מלכים א ב:לג) – הראש כנושא האחריות והתשלום. |
| 1:59 | `nu {d}UTU {URU}arin[n]a GAŠAN-YA ŠA {f}danuḫepa uttar ammel UD{ḪI.A}-aš ammuk ANA KUR {URU}ḫatti=ya menaḫḫanda EGIR-pa l …` | ואַתְּ, אֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה, גבירתי, את העניין של דָּנוּחֶפָּה – בימיי, כנגדי וכנגד ארץ חַתִּי – אַל תמשכי ב … | מלכים א כא:כט; מלכים ב כ:יט | [divergence] | `לֹא אָבִי הָרָעָה בְּיָמָיו בִּימֵי בְנוֹ אָבִיא הָרָעָה` (מלכים א כא:כט) – שם האל עצמו דוחה את העונש לימי הבן; כאן הבן מבקש שהאלה לא "תמשוך" את חטא האב והאח אל ימיו. השוו `הֲלוֹא אִם שָׁלוֹם וֶאֱמֶת יִהְיֶה בְיָמָי` (מלכים ב כ:יט). |
| 1:97 | `nu=kan {URU}neriqqan URU-an {NA4}akun GIM-a[n] ḫalluwaz witaz šarā udaḫḫu[n]` | ואת העיר נֵרִיק – כמו אבן – מן המים העמוקים למעלה הבאתי. | תהלים מ:ג | [equivalent] | `וַיַּעֲלֵנִי מִבּוֹר שָׁאוֹן מִטִּיט הַיָּוֵן` (תהלים מ:ג) – ההעלאה מן המעמקים; שם האל מעלה את הדובר, כאן המלך מעלה את עיר האל. |
| 1:100 | `{URU}n[eriqqan URU-an] EGIR-pa wedaḫḫun` | [את העיר נֵרִיק] בחזרה בניתי. | עמוס ט:יד | [equivalent] | `וּבָנוּ עָרִים נְשַׁמּוֹת וְיָשָׁבוּ` (עמוס ט:יד) – הצמד יישוב ובנייה מחדש. |
| 1:101 | `nu=z(a) ANA KUR {URU}ner[ik … ] SAG.DU-YA ZI-YA uššaniškenun` | ולארץ נֵרִיק […] את ראשי (ו)את נפשי הייתי מציע למכירה. | שופטים יב:ג | [equivalent] | `וָאָשִׂימָה נַפְשִׁי בְכַפִּי` (שופטים יב:ג) – סיכון הנפש במלחמה. |
| 1:116 | `nu=wa ANA {URU}nerik šer aggallu=pat` | ובגלל נֵרִיק – אָמוּתָה דווקא!" | במדבר כג:י | [equivalent] | `תָּמֹת נַפְשִׁי מוֹת יְשָׁרִים` (במדבר כג:י) – הצורה הזו של משאלת מוות בגוף ראשון; כאן היא הצהרה של נאמנות לעיר. |
| 1:117 | `nu=z(a) ammuk DUMU AMILUTTI ešun` | ואני בן־אדם הייתי, | תהלים ח:ה | [equivalent] | `מָה אֱנוֹשׁ כִּי תִזְכְּרֶנּוּ וּבֶן אָדָם כִּי תִפְקְדֶנּוּ` (תהלים ח:ה) – "בן־אדם" כהדגשה של קטנות האדם מול האל. |
| 1:119 | `nu NÍG.TUKU-an UL šanḫ[u]n` | ואת העושר לא דרשתי. | מלכים א ג:יא | [equivalent] | `וְלֹא שָׁאַלְתָּ לְּךָ עֹשֶׁר` (מלכים א ג:יא) – המלך שלא ביקש עושר לעצמו. |
| 1:124 | `mān DINGIR{MEŠ}-aš peran kwiški attaš=maš annaš=maš waštaiš ēšzi` | אם לפני הָאֵלִים חטא כלשהו של אבי, של אמי, ישנו, | איכה ה:ז | [divergence] | `אֲבֹתֵינוּ חָטְאוּ … עֲוֹנֹתֵיהֶם סָבָלְנוּ` (איכה ה:ז) – כאן הבן אינו מקבל את חטא ההורים אלא מבקש מן האלה להשליך אותו. |
| 1:127 | `nu DINGIR-LIM GAŠAN-YA apāt waštul ANA {d}10 {URU}ner[ik DUMU-KA] āššianti šer arḫa peššiya` | ואַתְּ, הָאֵלָה, גבירתי, את החטא ההוא, למען אֵל הַסְּעָרָה של נֵרִיק, [בנך] האהוב, השליכי הלאה! | מיכה ז:יט; ישעיהו לח:יז | [equivalent] | `וְתַשְׁלִיךְ בִּמְצֻלוֹת יָם כָּל חַטֹּאותָם` (מיכה ז:יט) – החטא שהאל משליך; וכן `כִּי הִשְׁלַכְתָּ אַחֲרֵי גֵוְךָ כָּל חֲטָאָי` (ישעיהו לח:יז). |
| 1:135 | `nu=šši attaš annaš ŠA {MUNUS}ÙMMEDA UL imma pāi` | ולו – האב וְהָאֵם – אכן לא נותנים (את השכר) של הָאֹמֶנֶת? | שמות ב:ט | [equivalent] | `הֵילִיכִי אֶת הַיֶּלֶד הַזֶּה וְהֵינִקִהוּ לִי וַאֲנִי אֶתֵּן אֶת שְׂכָרֵךְ` (שמות ב:ט) – שכר המינקת המגדלת ילד בשביל אחר. |
| 1:138 | `nu=mu=kan {d}UTU {URU}PÚ-na [GAŠAN-YA] ŠA {d}10 {URU}nerik DUMU-KA āšši[yantaš URU-ri šer] ZI-YA ZI DAM-YA=ya DUMU{MEŠ}- …` | ואַתְּ, אֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה, [גבירתי], [למען העיר] של אֵל הַסְּעָרָה של נֵרִיק, בנך האהוב – על נפשי, על נפש … | מלכים ב כ:ו | [equivalent] | `וְהֹסַפְתִּי עַל יָמֶיךָ … וְגַנּוֹתִי עַל הָעִיר הַזֹּאת לְמַעֲנִי וּלְמַעַן דָּוִד עַבְדִּי` (מלכים ב כ:ו) – החסות "למען" עיר ולמען אחר. |
| 1:160 | `nu {d}10 kuwapi DINGIR{MEŠ}=ya tuliya tianzi` | וכאשר אֵל הַסְּעָרָה וגם הָאֵלִים באספה מתייצבים, | תהלים פב:א | [equivalent] | `אֱלֹהִים נִצָּב בַּעֲדַת אֵל בְּקֶרֶב אֱלֹהִים יִשְׁפֹּט` (תהלים פב:א) – אספת האלים כבית דין; `עֵדָה` שמורה (P2: *tuliya-* `אספה`). |
| 2:33 | `[ … ]=mu išḫanattallaš [ … ]` | […] לי קרוב־הדם […] | במדבר לה:יט | [equivalent] | `גֹּאֵל הַדָּם` (במדבר לה:יט) – קרוב הנרצח התובע את דמו. |


## Part PD: parallels index (Puduḫepa, CTH 384)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-PD.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1:8 | `šamanaš=ma=ddu=z(a) [N]A4-aš` | ואבן של יסודך. | דברים לב:ט | [equivalent] | `כִּי חֵלֶק יְהוָה עַמּוֹ` (דברים לב:ט) – השייכות לבית האל מלידה. |
| 1:11 | `nu=kan apāšš=a pula[z] ANA {d}10 {URU}nerik DUMU-KA āššiyanti ḫaptat` | גם הוא – בהגרלה – לאֵל הַסְּעָרָה של נֵרִיק, בנך האהוב, הוקצה. | דברי הימים א כד:ה | [equivalent] | `וַיַּחְלְקוּם בְּגוֹרָלוֹת אֵלֶּה עִם אֵלֶּה כִּי הָיוּ שָׂרֵי קֹדֶשׁ` (דברי הימים א כד:ה) – חלוקת משמרות הכהונה בהגרלה; `גורל` עצמו שמור בכל שורה חתית, ולכן `בהגרלה`. |
| 1:62 | `ḫarnāuwaš=wa MUNUS-nī DINGIR-LUM kāri tiy[az]i` | "לאשה שעל הַמַּשְׁבֵּר הָאֵל נַעֲנֶה." | ישעיהו לז:ג; הושע יג:יג | [equivalent] | `כִּי בָאוּ בָנִים עַד מַשְׁבֵּר וְכֹחַ אַיִן לְלֵדָה` (ישעיהו לז:ג) – גם שם המשל של היולדת על המשבר נאמר מפי מלך במצוקה, בשליחות אל הנביא; השוו `כִּי עֵת לֹא יַעֲמֹד בְּמִשְׁבַּר בָּנִים` (הושע יג:יג). |
| 1:67 | `ANA {m}[ḫattušili AR]AD-KA TI-tar pāi` | [לחַתּוּשִׁילִי], עבדך, חיים תני! | תהלים כא:ה | [equivalent] | `חַיִּים שָׁאַל מִמְּךָ נָתַתָּה לּוֹ אֹרֶךְ יָמִים עוֹלָם וָעֶד` (תהלים כא:ה) – חיים ואורך ימים למלך (השוו 1:115). |
| 1:73 | `wekuwar[=ta šakuwa]ššaraš ZI-aš ēšdu` | והבקשה [שלך] – של נפש [שלמה] תהיה! | דברי הימים א כט:ט | [equivalent] | `בְּלֵב שָׁלֵם` (דברי הימים א כט:ט) – השלמות של הלב כתנאי של בקשה ושל נתינה. |
| 1:103 | `maninkuwantaš=wa [ ... ]` | "של קצר […]" | איוב יד:א | [equivalent] | `אָדָם יְלוּד אִשָּׁה קְצַר יָמִים` (איוב יד:א) – "קצר (ימים)" כתואר של אדם שמותו קרוב. |
| 1:106 | `našma piyan kwiški ŠA {m}ḫattušili ḪUL-wanni še[r] ANA DINGIR{MEŠ} piyan ḫarzi` | או (אם) נתינה מישהו לרעתו של חַתּוּשִׁילִי לָאֵלִים נתן – | דברי הימים ב יט:ז | [divergence] | `כִּי אֵין עִם יְהוָה אֱלֹהֵינוּ עַוְלָה וּמַשֹּׂא פָנִים וּמִקַּח שֹׁחַד` (דברי הימים ב יט:ז) – כאן החשש הוא דווקא שאפשר לשחד את הָאֵלִים נגד המלך. |
| 1:115 | `nu ANA {m}ḫattušil[i ARAD-K]A Ù ANA {f}puduḫepa GÉME-KA MU{ḪI.A} ITU{ḪI.A} UD{ḪI.A}=ya [dalug]aēš pāi` | ולחַתּוּשִׁילִי, [עבדך], ולפּוּדוּחֶפָּה, אֲמָתֵךְ, שנים, חודשים וימים [ארוכים] תני! | תהלים כא:ה | [equivalent] | `אֹרֶךְ יָמִים עוֹלָם וָעֶד` (תהלים כא:ה). |
| 1:119 | `nu uwami ANA {d}liliwani GAŠAN-YA ALAM KÙ.BABBAR ŠA {m}ḫattušili {m}ḫattušiliš mašiwanz(a) SAG.DU-ZU ŠU{M[}EŠ-Š]Ú GÌR{ME …` | אבוא, ולֶלְוַנִי, גבירתי, פסל כסף של חַתּוּשִׁילִי – כגודל חַתּוּשִׁילִי, ראשו, ידיו (ו)רגליו של זהב – אעשה, | שמואל א ו:ה | [equivalent] | `וַעֲשִׂיתֶם צַלְמֵי עְפֹלֵיכֶם … וְצַלְמֵי עַכְבְּרֵיכֶם … וּנְתַתֶּם לֵאלֹהֵי יִשְׂרָאֵל` (שמואל א ו:ה) – צורות מזהב כתשורה לאל שבידו הנגע; |
| 1:119 | `nu uwami ANA {d}liliwani GAŠAN-YA ALAM KÙ.BABBAR ŠA {m}ḫattušili {m}ḫattušiliš mašiwanz(a) SAG.DU-ZU ŠU{M[}EŠ-Š]Ú GÌR{ME …` | אבוא, ולֶלְוַנִי, גבירתי, פסל כסף של חַתּוּשִׁילִי – כגודל חַתּוּשִׁילִי, ראשו, ידיו (ו)רגליו של זהב – אעשה, | שמואל א א:יא | [equivalent] | `וַתִּדֹּר נֶדֶר וַתֹּאמַר … אִם רָאֹה תִרְאֶה בָּעֳנִי אֲמָתֶךָ` (שמואל א א:יא) – אשה המבטיחה לאל מתנה אם יענה לה, והפונה אליו כ"אמתך". |
| 1:119 | `nu uwami ANA {d}liliwani GAŠAN-YA ALAM KÙ.BABBAR ŠA {m}ḫattušili {m}ḫattušiliš mašiwanz(a) SAG.DU-ZU ŠU{M[}EŠ-Š]Ú GÌR{ME …` | אבוא, ולֶלְוַנִי, גבירתי, פסל כסף של חַתּוּשִׁילִי – כגודל חַתּוּשִׁילִי, ראשו, ידיו (ו)רגליו של זהב – אעשה, | – | [absent] | אין כאן *malt-* / *maltešnar*; ההבטחה היא תנאי פשוט ("אם … תחיי – אבוא … ואעשה"), ולכן גם אין `נדר` בשורה. |
| 1:122 | `ANA {d}IM=za Ù ANA {d}UTU {URU}PÚ-na {UZU}GABA-aš TUDITTUM` | לאֵל הַסְּעָרָה ולאֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה – סיכת החזה (אַתְּ); | שיר השירים ח:ו | [equivalent] | `שִׂימֵנִי כַחוֹתָם עַל לִבֶּךָ` (שיר השירים ח:ו) – החפץ האהוב שעל החזה כדימוי של קרבה. |
| 2:10 | `[{GI]}ŠGU.ZA LUGAL-UTTI=ši [ ... ]` | כסא המלוכה לו […] | שמואל ב ז:יג | [equivalent] | `וְכֹנַנְתִּי אֶת כִּסֵּא מַמְלַכְתּוֹ עַד עוֹלָם` (שמואל ב ז:יג) – הבקשה על כסא המלוכה של המלך. |


## Part UT: parallels index (Muršili III, CTH 387.1)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-UT.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 10 | `n=aš NU.SIG5-ta` | והוא – לא טוב. | שמואל א יד:לז; שמואל א כח:ו | [equivalent] | `וַיִּשְׁאַל שָׁאוּל בֵּאלֹהִים הַאֵרֵד אַחֲרֵי פְלִשְׁתִּים` (שמואל א יד:לז); `וַיִּשְׁאַל שָׁאוּל בַּיהוָה וְלֹא עָנָהוּ יְהוָה` (שמואל א כח:ו) – המלך השואל את האל ומקבל תשובה (או אינו מקבל); אצל החתים התשובה נרשמת כ"טוב" או "לא טוב". מוטיב משותף. |
| 107 | `[n]=at=ši šarnikmi` | ואותו לו אפצה. | שמואל ב כא:ג | [equivalent] | `וּבַמָּה אֲכַפֵּר` (שמואל ב כא:ג) – הפיצוי על עוול שעשה המלך הקודם; מוטיב משותף. |
