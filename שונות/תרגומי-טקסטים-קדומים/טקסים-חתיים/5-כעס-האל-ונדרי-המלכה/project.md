# Project: a god's anger and a queen's vows (keys OA, QV)

Round 11 run 4 (2026-12-23). Read `../corpus.md`, `../renderings--kingship-and-dead.md`, `../translator-brief--kingship-and-dead.md`.

## Scope and base
- **OA** – the oracle inquiry into the deity of Arušna, CTH 566 (KUB 22.70): HPM, ed. B. Christiansen (English), CC BY-SA 4.0. All 486 clauses.
- **QV** – dreams and vows of the royal couple, CTH 584: `composite-QV.tsv`, six tablets one after another (A KUB 15.1+, B KUB 15.3, C KUB 31.77, D KUB 31.71+, E KBo 60.99+, F KBo 55.208), TLHdig 0.3. 402 lines.
- **Selection rule for QV:** a tablet of 30 lines or more of which at least five eighths survive, and in it each paragraph of which at least half survives (signs kept against a full line of the same tablet; measured by script). Near misses: KUB 48.119 (62 %), KUB 48.126 (61 %), KUB 48.118 (80 %, only 24 lines), KBo 46.131 (65 %, 22 lines).

**Left out as too damaged** (fewer than a quarter of the section's clauses keep two whole words): QV: the paragraphs listed at the head of `composite-QV.tsv`.

## Progress
Set up 2026-12-23. (The coordinator records each part and review here.)
- 2026-12-23: OA and QV drafted whole by one translator (888 entries), merged as §K5 of `../renderings--kingship-and-dead.md` (the gate and name gaps of the Proposals fixed in the tables, the escapes removed), built; `verify --strict` 0 problems. **Next: the independent review.**

## Proposals

### Translator 4, OA, QV
Written 2026-12-23 after drafting both keys whole (OA 486, QV 402 entries). `verify OA --strict`, `verify QV --strict`: 0 problems (one repeated-line difference, explained below);
`check_bible_quotes.py` on the four files: 0 problems. Rank 3 for OA (`tr`, and the HPM introduction on disk) was read after a reading of all 486 clauses had been formed from the
transliteration; QV has none ("קריאתנו"). The CHD was not consulted.

**Fixed strings, OA** (byte for byte; brackets apart).
| Hittite | Hebrew | Lines |
|---|---|---|
| *kī kuit* …; *eni kuit* … | `הדבר הזה, ש…`; `הדבר ההוא, ש…` (*kuit* alone `מה ש…`; causal `כי`) | 1, 13, 23 …; 24, 37, 61 … |
| *kī kuit namma* NU.SIG₅-*ta* | `הדבר הזה, שעוד היה לא טוב –` | 36, 77, 98, 134, 153, 218 |
| *nu=z(a) mān* DINGIR-LIM *apadda šer* TUKU.TUKU-*wanza* | `ואם אתה, הָאֵל, גם על זה זועם –` | 29, 68, 79 |
| *mān=z(a)* DINGIR-LIM *apadda=pat šer* TUKU.TUKU-*wanza* | `אם אתה, הָאֵל, על זה בלבד זועם –` | 33, 72 |
| *namma=ma tamāi* NU.GÁL *kuitki* | `ואין עוד מאומה אחר –` | 73, 93, 274 |
| *nu* SU{MEŠ} / TE{MEŠ} SIG₅-*ru*; NU.SIG₅-*du* | `יהיו הקרביים טובים!`; `יהיו הקרביים לא טובים!` | throughout |
| *nu* MUŠEN ḪURRI SIG₅-*ru*; NU.SIG₅-*du* | `תהיה ציפור־החורים טובה!`; `תהיה ציפור־החורים לא טובה!` | §§4, 14, 18, 25, 29 |
| *nu* IGI-*zi* SU{MEŠ} SIG₅-*ru* – EGIR-*zi=ma* NU.SIG₅-*du* | `יהיו הקרביים הראשונים טובים,` – `והאחרונים יהיו לא טובים!` | 4–5, 115–116, 275–276 |
| IGI-*zi* / EGIR-*zi* SU{MEŠ}; SIG₅; NU.SIG₅ | `הקרביים הראשונים:` / `הקרביים האחרונים:`; `טוב.`; `לא טוב.` | |
| *zi=ma šuriš* | `ואילו זִי – שׁוּרִי:` | 8, 132, 161, 373, 485 |
| *nu mān zilaš apēz kišat* | `ואם תוצאת האות מזה נעשתה –` | 88, 129, 228 |
| DINGIR-LIM(=*z*) QĀTAMMA *malān ḫarti* | `(ו)אם אתה, הָאֵל, כך אישרת –`; without *mān* `אתה, הָאֵל, כך אישרת –` | 158, 427; 288, 419, 437 |
| KI.MIN | `וכו';` (as TE) | 148, 165 … |
| *lē=wa=mu kuitki mematteni* | `"אַל תאמרו לי מאומה!"` | 203, 244, 410 |
| SI×SÁ-*at*; *ariya-* (+ *katta*) | `נקבע באות`; `שאל באות (עד תום)` | |

**The exta terms** (table in the head of `annotated-OA.rtl.md`; always vocalized): `נִי`, `שִׁי`, `קֶה`, `תָּה`, `זִי`, `שׁוּרִי`, `סַג־מֶה`, `שׁוּתִי` (ŠU-TI; HPM "troops"), `אִירְלִי`, `חִירִינְדוּגַרִּי`, `חִירִיחִי`, `תַלִים`, `תוּתַמִּיתָּה`; by sense
`הכיסא`, `הנשק`, `הדרך`, `הלב תפוס`, `במרה`, `*נצחי*` (*uktūri-*), `פיתולי מעיים`; RA-IṢ `מָחוּץ` (always vocalized: "outside").

**Fixed strings, QV.**
| Hittite | Hebrew | Lines |
|---|---|---|
| (ANA) DN *kišan* IKRUB | `לX כך נדרה:` (the queen) / `כך נדר:` (the king) | A1.4, 18.1, 19.1, F8.2 … |
| *mān* {D}UTU-ŠI TI-*nuan ḫarti* | `אם … את שִׁמְשִׁי חי תחזיקי / תחזיק` | A1.5, 4.3 |
| KI.LÁ.BI NU.GÁL | `משקלו אינו נקוב` (also of a feminine object: one string) | A7.2 … F3.2 |
| KI.LÁ.BI ZI-*za daḫḫi* | `את משקלו / משקלם מן הנפש אקח` ("at my own wish") | B1.12, F5.6; the jars E2.6 |
| ANA TI {D}UTU-ŠI *šer* | `בעבור חיי שִׁמְשִׁי` | E3.2, 3.12, 5.1, F9.1 |
| *iyami* / DÙ-*mi*; *peḫḫi* / *piḫḫi* / SUM-*ḫi*; *teḫḫi*; *uppaḫḫi* | `אעשה`; `אתן`; `אשים`; `אעביר` | |
| 1 ZI KÙ.SI₂₂; 1 URU-LUM KÙ.BABBAR; 1 GEŠTU KÙ.SI₂₂; 1 UD KÙ.BABBAR | `"נפש" אחת של זהב`; `עיר אחת של כסף`; `אוזן אחת של זהב`; `"יום" אחד של כסף` | |
| *mān=kan* {URU}*Ankuwaš* URU-*aš išparzazi* – UL-*aš* DA.BI-*anza arḫa* BIL-*ni* | `"אם העיר אַנְקוּוָה תימלט,` – `והיא לא תישרף כולה כליל –` | A18, 19, 20 |
| Ù-TUM MUNUS.LUGAL; *ariyanzi* | `חלום המלכה:`; `ישאלו באות.` | |
| *mān* in a dream report | `כאילו` ("as if"); *mān … mān* "whether … or" `אם … אם` (C1.19–20) | C, D |

**New renderings.** OA: *malai-* `אישר`; *zankilatar* `קנס` / *šarnikzel* `פיצוי`; *dāliya-* `הותיר` (UT; IN has `הניח`); *punušš-* `שאל (על)`; *waḫnu-* + EGIR-*pa* `המיר … בחזרה` (IN); *šalik-* `נגע`; *ištantai-* `השתהה`; *šakiyaḫḫ-* `נתן אות`; *watarnaḫḫ-* `ציווה`;
*katta walḫ-* / GUL `מחץ מטה` (literal, "oppress"); EME *iya-* `עשה לשון`; *peran* EGIR-*pa iya-* `הלך הלוך וחזור לפני`; GILIM / KILĪLU `עטרה`; ISḪUNNATU `אשכול`, KARĀNU `ענבים`; ŠŪR ĪNI `גבה`, KAPPI ĪNI `עפעף`; SUR₁₄.DÙ.A `בז`; AYARU `פרח`; ZA.ḪUM `קנקן`; UNŪTU `חפצים`;
{LÚ}ŠÀ.TAM `פקיד המשק`; DUMU.MUNUS.GAL `הנסיכה הגדולה`; TAPPÛ `חבר`; *addu* `*יהי כן*`; *kinai-* `*ממוין*`; *kariulli-* `*ברדס*` (NG); *maššiya-* `*אבנט*`; GADA.DAM `*חותלות*`; *marušamma* `*מושחר*`; *walantalamma-* `*נשחק*`; *kallaratar* `*רעה*`; KAR-*nu-* `*גילה*`; UD.ZAL.LE `שחר`;
SISKUR `מנחה` (offerings: the prayers' split by sense); *šaknuwant-* `מלוכלך`; *duddu ḫalzai-* `קרא "אָנָּא!"`; transliterated `תַּקִּישְׁרָה`, `כלי־הָאַתוּפַּלַשָּׁה`, `פִּינְקִיתָה`, `בגד־תֶּרְמָה`, `־גַּפַּרִי`, `־בַּרְתֶּה`, `־קַרְמָה`.
QV: *ḫatkiššanu-* `*דחק*`; *arḫa aniya-* `עשה *עד תום*`; *išparza-* `נמלט`; MAŠLU `*מעוטר*`, GAR.RA `מצופה`; *mald-* `נדר`; *unḫ-* `*שאב*`; *ḫuittiya-* `משך`; *zaḫḫ-* `נאבק`; *wete-* `נבנה` (C2.11); *šalašḫa-* `*סייס*`; KARTAPPU `נוהג הסוסים`, KUŠ₇ `רַכָּב`; *ḫaḫre-* `*צחק*`; *šēḫuriya-* `השתין`; *taškupai-* `זעק`;
*parš-* `נמלט`; ÉSAG `אסם`; *šannapilaḫḫ-* `רוקן`; {DUG}*aganni-* `אַגָּן` [cognate through Akk. *agannu*, Exod 24:6]; {NA₄}ZÁLAG `אבן־אור`; {DUG}*ḫaršiyalli-* `כד־אגירה`; *maškan* `תשורה` (PP); *laḫḫa-* `מערכה`; *šešḫa-* `בחר`; GAL DUB.SAR.MEŠ GIŠ `שַׂר סופרי העץ`; *kuttanalli-* `*רביד*`; *arāi-* `*עצר*`;
transliterated `תַּרְנוּ`, `תַּרְנוּזָה`, `תַּרְנוּאַנְשָׁה`, `זִיזַּחִי`, `חַרְנַי`, `מַתַּשּׁוּ`, `תַּלַּאי`, `אוּשַׁרוּנְתִּי`, `שַׁנְדוּרִישָׁה`, `אוּשַׁנְתַּרִי`, `קִירִינִּי`, `פּוּלְפּוּלִי`, `אַלִּינַרַלִי`, `חוּגַנִּי`, `חוּתַנִּי`, `איש־הָאַבּוּבִּיתוּ`, `האַנְתּוּוַשַׁלִּי`.

**Pre-set rows (K1) changed or confirmed.**
- NU.SIG₅-*du*: `לא יהיו טובים` → **`יהיו לא טובים`**: the wish is *for* the sign NU.SIG₅, not against SIG₅; `לא יהיו טובים` reads as a forecast.
- *ta* `טָה` → **`תָּה`** (*t* is `ת` in every Hittite text). ER / *ariya-*: `שאל באות` is *ariya-*'s; the Sumerogram ER(-*ta*, -*war*, -TUM) writes *wek-* / ERIŠTU: `ביקש`, `בקשה`, `שאלת האות`.
- *ēpta* IGI-*wa*: the subject is **Ammattalla** (nominative), not the god (OA 25, 251, 360): `ושאַמַּתַּלָּה את עיני הָאֵל תפסה`; note and footnote give HPM's two explanations.
- {D}KAL `אֵל הַמָּגֵן`, {NA₄}*ḫekur* `בית־הצוק`, TUDITTUM `כבנה`, AYARU `פרח`, AŠ.ME `שמשה`, IKRUB `נדר`: confirmed. (AZ and PD have `סיכה` for TUDITTUM: a split for the lead.)

**Gate, name and formula gaps (escaped in the entries; the escapes can go once the rows are fixed).**
1. **`{d}utu(?!-š[iī])`** (law H2): the fold writes `{d}utuši`, so every QV line with {D}UTU-ŠI asks for `אֵל הַשֶּׁמֶשׁ`. Proposed `\{d\}utu(?!-?š[iī])`. The escape is one uniform string at the end of the פירוק bullet, ` [היתר שם: {D}UTU-ŠI הוא "שִׁמְשִׁי"]`: remove it by script.
2. `אֶנְקִידוּ` (`enkit`) fires on *penkita* (OA 65): anchor it. 3. `מחץ`: license GUL (= *walḫ-*) bare: OA 318, 445, 477. 4. `שבועה`: license NAM.ÉRIN (QV A10.7), and exempt `ישבע` "be sated", *ḫaššik-* (C2.40).
5. F2 *karū* → `לפנים` needs *kinuna*: *karū* alone is "already", `כבר` (QV A21.2, D2.70, 2.77–78, E4.11, 5.2, 7.6, 8.7, F4.1). 6. F33 (`שמע … דברי`) fires on the singular INIM-*an* (A10.3).

**Names and traps to add.** H2 (OA): {URU}*Wuruliya* `ווּרוּלִיָּה` (HPM Utruli), {m}*Uba*-LÚ `אוּפָּה־זִיטִי`, {m}*Ziwini* `זִיווִינִי`, {f}*Annanza* `אַנַּנְזָה`, {m}*Pirwa* `פִּירְוָה`. H2 (QV): *Uda* `אוּדָה`, *Mukiš* `מוּקִישׁ`, *Iyamma* `אִיַּמָּה`, {URU.D}10-*ašša* `תַּרְחוּנְתַּשָּׁה`, {D}*Gurwašu* `גוּרְוַשׁוּ`, *Šaḫpina* `שַׁחְפִּינָה`,
{D}NIN.GAL `נִינְגַּל`, *Zitḫara* `זִיתְּחַרָה`, {D}*Karzi* `קַרְזִי`, *Marašanta* `מַרַשַׁנְתָּה`, *Karanduniyaš* `קַרַנְדּוּנִיָּשׁ`, *Zamuwatti* `זַמוּוַתִּי`, *Uwā* `אוּוָה`, {D}*Allani* `אַלָּנִי`, *Manuziya* `מַנוּזִיָּה`, *Šuḫuriya* `שׁוּחוּרִיָּה`, {D}*Allaziyaši* `אַלַּזִיַּשִׁי`, *Katapa*-DINGIR-LIM `קַתַפָּה־אִילִי`, {D}DÌM.NUN.ME `לַמַשְׁתּוּ`.
★ needed: `אַמַּתַּלָּה` ("a pretext"), `פַּתִּיָּה` ("a fool"), `פַּלָּא` ("a wonder"), `נָרוּ` ("his lamp"): vocalized here at every occurrence; H2 marks only `מָלָה`.

**Repeated line left.** *nu kiššan* IQBI: OA 202 `וכך אמר:` (the king) / 223 `וכך אמרה:` (the queen).

**Base.** OA 42 has "silver" where 57 has "gold" (HPM: a slip?); OA 89 NU.SIG₅-*ta* for -*du*; 133–152 are an insertion continued on the reverse; OA 189 is "(unpubl.)" in the edition, read as KI.MIN. QV A12.2: {ḪUR.SAG}*ma-wa-mu-kán* is not a mountain's name but -*ma*-*wa*-*mu*-*kan*.
QV D2.1 Ù is "dream", not "and"; C2.11 *ú-e-ta-an-ta-at* is *wete-* "build", not "water"; D2.60 *ḫarkiš* "white"; D2.29 *išḫaḫat* is *eš-* "sit": TLHdig's glosses are wrong there.

**Cruxes for the reviewer.**
- OA 3 *arānza(?)*; 25 the eyes; 27 "clothes of the hand of his mother"; 140–141, 145, 149 (*kattan arḫa* GAR); **200, 366, 409 GUL-*anteš* / -*aḫḫandaš*: active "who strike (her) down" (with HPM, by 240 and 227) against the older passive "the oppressed"**; 213 *addu*; 220 the lost verb; 230 *lānza*; 264 *menaḫḫanda*; 271; 309 EGIR-*pa tiyer* ("referred back", HPM "postponed");
  314, 318; 408 the "dawn" implement; 429 =*maš*; 434 between a goat and fire (HPM: the two halves, two fires); 455 GIM-*an* … QĀTAMMA (ours: "as … so"); 461; 469 *kallaranni*; **475 who says "a maid for you"** (HPM: "I am your servant"; no "I" on the tablet); 477–478 KAR-*nuzzi*.
- QV A1.2–3 GÚ.ḪAL and *maniyaḫta*; 2.1; 3.1 Ù˽NUN; 3.3; 4.6 SIG₅-*ri*; 8.3–5; 13.3–4 *ammedaz* … GÙB-*lišzi*; 21.2–4; 23.5 GÍR BAL.TUR; B1.5 "to take hold again"; 1.8; 2.4 *tallai-*; 2.5; C1.9–21 (the whole dream); 2.35–41; D2.9; 2.28–2.36 the gloss-word *taršiya-*, left `…?`; 2.40 *targaššana-* "ass"; 2.46–49; 2.65–66; 2.74 ÉRIN cheese; 3.14 *kappi-*;
  E2.2 *arān*; 2.6–7; 3.6–9; 6.3–4; 7.6 / 8.6 *peran*; 8.4–5; F7.3; 8.1 SAG; 9.2 *ḫarpi-*. The gender of DINGIR-LIM follows the addressee where she is named, else the masculine default.

**Corrections of the brief.** "The hidden jewels": the lines say that the queen *deposited* the diadem in the steward's house (41) and offered to send it (51); nobody is said to have hidden anything. "The slighted woman": no line says it. In QV the "dead father" (C1.8–9) is said only to "become alive"; that he was dead follows from the verb.

**Parallels (for the index).** OA 1, 4, 27, 42, 51, 64, 164, 285, 434, 444, 469, 486; QV A1.4, 1.5, 7.2, 9.3, 10.2, 17.5, 18.2, B1.6, 2.3, C2.34, D2.1, 2.69, 3.8, E2.3, 3.4. The strongest: OA 285 ↔ 1 Sam 14:38 (the suspects narrowed by yes and no); OA 1 ↔ 2 Kgs 1:2 (a sick king inquires; [divergence]: he asks whether, they ask why);
OA 4, 469 ↔ Judg 6:39 (the sign reversed); OA 434 ↔ Num 31:23 (vessels through fire); QV A1.4–5 ↔ Gen 28:20, 1 Sam 1:11; QV E3.4 ↔ Qoh 5:3, Deut 23:22 (a vow paid late); QV A9.3 ↔ 1 Sam 6:4 (gold in the shape of the ill).
