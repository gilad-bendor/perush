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
`טַרְנָה` (MW 6, 164, 184; not the verb); DÍLIM.GAL `אגן` (AM); NINDA.Ì.E.DÉ.A `עוגת־שמן` (SG); *memal* `גריסים` (UL);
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
Aki-Teššub (MK 153). **Base:** MW 1's composite is empty (translated from ms A1); MW 161 is in the base but was missing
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
