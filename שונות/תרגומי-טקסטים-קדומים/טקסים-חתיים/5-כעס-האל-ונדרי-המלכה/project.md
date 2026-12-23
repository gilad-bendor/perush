# Project: a god's anger and a queen's vows (keys OA, QV)

Round 11 run 4 (2026-12-23). Read `../corpus.md`, `../renderings--kingship-and-dead.md`, `../translator-brief--kingship-and-dead.md`.

## Scope and base
- **OA** – the oracle inquiry into the deity of Arušna, CTH 566 (KUB 22.70): HPM, ed. B. Christiansen (English), CC BY-SA 4.0. All 486 clauses.
- **QV** – dreams and vows of the royal couple, CTH 584: `composite-QV.tsv`, six tablets one after another (A KUB 15.1+, B KUB 15.3, C KUB 31.77, D KUB 31.71+, E KBo 60.99+, F KBo 55.208), TLHdig 0.3. 402 lines.
- **Selection rule for QV:** a tablet of 30 lines or more of which at least five eighths survive, and in it each paragraph of which at least half survives (signs kept against a full line of the same tablet; measured by script). Near misses: KUB 48.119 (62 %), KUB 48.126 (61 %), KUB 48.118 (80 %, only 24 lines), KBo 46.131 (65 %, 22 lines).

**Left out as too damaged** (fewer than a quarter of the section's clauses keep two whole words): QV: the paragraphs listed at the head of `composite-QV.tsv`.

## Progress
Set up 2026-12-23. (The coordinator records each part and review here.)
- 2026-12-23: OA and QV drafted whole by one translator (888 entries), merged as §K5 of `../renderings--kingship-and-dead.md` (the gate and name gaps of the Proposals fixed in the tables, the escapes removed), built; `verify --strict` 0 problems.
- 2026-12-23: **independently reviewed** (Reviewer 4; separate passes): OA 33, QV 42 of 888 lines changed. `verify --strict`, `check_bible_quotes.py`: 0 problems.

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
- {D}KAL `אֵל הַמָּגֵן`, {NA₄}*ḫekur* `בית־הצוק`, TUDITTUM `כבנה` [2026-12-23: now `סיכה`, `../renderings--kingship-and-dead.md` K6], AYARU `פרח`, AŠ.ME `שמשה`, IKRUB `נדר`: confirmed. (AZ and PD have `סיכה` for TUDITTUM: a split for the lead.)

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

### Reviewer 4, OA, QV
Written 2026-12-23. All 888 entries read three times, separately: against the transliteration, parsed line by line (then rank 3 for OA, Christiansen, with the HPM introduction on disk; QV has none: a changed reading there is ours); from a lemma ↔ Hebrew map both ways
and a script that sets every near-identical pair of lines side by side; and the `>` lines alone. **73 `>` lines changed** (QV 42, OA 31; QV C2.36 and OA 264 in two passes), glosses with them. The clean files are not rebuilt.

**(a) Fidelity: QV 36, OA 23 lines.**
*QV, grammar and sense.*
- **A4.6** SIG₅-*ri* is a verb (3sg mp., as B2.3, E2.3; the plague itself "gets well" also in PP 2:112), not "for good": `המגפה *תיטב*, ואת המגפה הרעה`; 4.7 the vow's `[לשַׁרּוּמָּה]`.
- **A6.2, A11.2** one finite verb ("were pressing") closes the clause: the queen is its object, `כאשר את המלכה ב…`. **A8.5** *kuitman* "until" (as A10.6), `ועד אשר`. **A21.5–6** [*maši*]*wan*: the new statue is the size of the statue of Ištar of Šaḫpina, `[כמידתו]`.
- **B1.14** "whose soul" had an added "his": `אשר הנפש (תרצה)`. B1.9 `(אחת)` … `(אחרת)`. **C1.7** GE₆ SISKUR *išḫaḫruwaš* `בליל טקס הדמעות`. C1.18 an added "too" removed; C1.11 the lost sign shown. **C2.35** *kuit* "because". **C2.36** the "I", "him" and "for you" ask for a verb: `*איטיב*`.
- D2.1, 2.61 the queen is the subject of IMUR: `חלום ראתה המלכה באַנְקוּוָה:`. D2.48 the queen speaks: `אומרת`. **D3.14** *kappi-* "small" (as HL1 476), `*הקטן*`. D3.20 the dropped -*ya*.
- **E2.2** *arān* is a participle without *ḫark-* and stands beside *išḫianteš*: "the earth is held", `האדמה [האפלה] *עצורה*`, not "you have held". E3.3 *apēz* `מזה`; E3.9 =*ši* was dropped. F3.3 *kēdani* belongs to the god: `לָאֵל הזה`. F5.5 "of the king".
- *Brackets, signs:* A1.2, 3.1 (`…?` for NUN), 4.2, 8.9, B2.4, D2.72, 2.74, F5.6, F9.2. *Vocalized:* A13.9 `אֲחִי`, C1.27 `רָעָב`, C2.40 `יִשְׂבַּע`, E3.14 `אוֹת`.
*OA, grammar and sense.*
- **429** the tablet has GÙB-*la-za-ma-aš ar-ḫa-ia-an*, sign for sign as 422 (TLHdig's line in `data`): -*ma*-*aš* "but it", not =*šmaš* "to them": `נִי; ואילו משמאל הוא לבדו,`.
- **472** the Hebrew made Pattiya the wife of Pirwa: `תלך אשת פִּירְוָה ותוליך את פַּתִּיָּה החוצה אל הדרך,`.
- **263–264** "a few objects" are the object of "made": `'חפצים מעטים אחדים / עשתה הנסיכה הגדולה כנגד החפצים,`; the added `(אחרים)` goes. Against HPM, said in the note.
- **309** EGIR-*pa tiyer* is the active of EGIR-*pa kittat* (99, 112): `לחֶפַּמוּוָה מאחור שָׂמוּ` (so HPM: postponed).
- **8, 132, 161, 373, 485** two signs side by side, not a predicate (HPM's introduction): `ואילו זִי, שׁוּרִי:`. **This replaces the fixed string with the dash.**
- 44 the dative and -*ma*; 127 *kuit* "since"; 253 `וגם מה שהָאֵל …`; 333 `החפצים ההם אשר` (as 325, 340); 348 *kuit* was rendered `עוד`; 356 *namma=ma* `ועוד:`; 463 the second *mān* `או אם` (as 86, 417); 360 a comma (and a wrong gloss: *eni* had been glossed "eye").
- `נשאל` / `טרם נשאל` read as a passive: 84 `אנו טרם שאלנו`, 113, 155, 266, 272 `אנו נשאל`.

**(b) Consistency: QV 1, OA 5 lines.** QV E3.4 *parā* `החוצה` (`הלאה` is *arḫa*'s). OA 233 the order of 78; 264 *menaḫḫanda* `כנגד` (as 469); 295 the order of 362, 370; 384, 389 *mān* without *nu* `[אם …]` (as 33, 396). All other fixed strings agree copy against copy, brackets apart.

**(c) Hebrew: QV 6, OA 4 lines.** QV A1.10, 1.11 `כְּבֵנַת` (and the heading); C2.36, D2.64, 2.65 `לָךְ` ("go"); D2.65 `*אַרְאֶה*` ("I shall see"); D2.17 `גָּבַר` ("a man"). OA 201 `*מנגד הכיר*` starred (HPM "had already anticipated"); 378 `(בגדים)`; 423, 469 the star outside the word.

**Cruxes, OA.** *Confirmed:* 3 (starred), 25 (Ammattalla is the subject; literal, both explanations in the note), 27, 42 / 57 (silver / gold), 88 / 129 / 228, 140–141 (`?`, starred), 145, 149 (*kattan arḫa* GAR `הצדה`), **200, 366, 409 active** (240, 227, 258; the passive in the footnote), 213 (starred), 230, 271 (open), 314, 318,
408 (literal; HPM "shaped like a morning star"), 434 (literal; the halves and two fires are HPM's), **455 "as … so"** (GIM-*an* … QĀTAMMA), 461, 469, **475** (no "I" on the tablet; who speaks stays open), 477–478 (starred). *Changed:* 264, 309, 429. *220:* `(היה)` kept, taken from 221 as HPM does; the note adds that 256 has *arkutta* in the same sentence.
**Cruxes, QV.** *Confirmed:* A1.2–3 (starred), 2.1, 3.3 (transliterated), 8.3–4, 13.3–4 (starred), 23.5, B1.5, 1.8, 2.5, C1.9–21 (the father rises, draws up and speaks; the wolf is pulled up; *mān* "as if", only in 1.19–21 "whether"), 2.19–20, 2.37–41 (open), D2.9, 2.28, 2.35 (`…?`), 2.40 (starred), 2.46–49, 2.65–66, 2.74, E2.6–7, 3.6–8, 6.3–4,
7.6 / 8.6 (*peran*, place or time: said in the note), 8.4–5, F7.3, 8.1, 9.2. *Changed:* A3.1, 4.6, 8.5, 21.6, C2.35–36, D3.14, E2.2, 3.9. The gender of the deity follows the name; confirmed.

**Notes, headings, introductions.**
- *Claims no line carries, removed or softened:* QV A1.1, 1.4, 6.3, 7.2, 10.2, 18.1, B2.3, C1.7, 1.9, 1.19, D2.4, 2.30, 2.37 (she says that it was *not* done), 2.66, E2.1, 3.9, 6.3, 7.6, 8.5; OA 45 (exile), 51 (nothing was hidden; Josh 7:21 now also a [divergence]), 53, 54, 78, 107, 128, 209, 227, 338, 367, 388, 461, 475.
- *Corrected:* OA 148 (what KI.MIN stands for differs: HPM at 148, 304, 326, 397, 404). *Added:* QV A4.6, B1.14, D3.14, E2.2; OA 220, 264, 309, 429.
- *Without a source on disk, removed:* the equation of *nipašuri-* with *manzāzu* (the table at the head of OA); wax tablets (QV D2.4).
- Introductions: QV ("most", not "always / almost all"; the father draws up an old thing, water and a wolf), OA (Tawananna "was sent from the palace"; "ditto").
- *Index:* OA 51 (Josh 7:21) now has both tags.

**Tables and other texts.** Trap rows that would have caught errors here: `נשאל` with *punušš-* / *ariya-* 1pl., `לך` with =*tta*, `אראה` with *maniyaḫḫ-*, `ישבע` with *ḫaššik-*, `כבנת` with TUDITTUM. K5 stands. `renderings--kingship-and-dead.md` needs no change. For other texts: nothing.
**Open.** The clean files must be rebuilt: until then `verify --strict` reports "translation != annotated" for the 73 changed lines and nothing else (one justified repeated line, OA 202 / 223). `check_bible_quotes.py` on the four files: 0 problems.

## Part OA: parallels index (the deity of Arušna, CTH 566)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-OA.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | `kī kuit {D}UTU-ŠI ištarakt[a]` | הדבר הזה, ששִׁמְשִׁי חלה – | מלכים ב א:ב | [equivalent] | ↔ `וַיִּשְׁלַח מַלְאָכִים וַיֹּאמֶר אֲלֵהֶם לְכוּ דִרְשׁוּ בְּבַעַל זְבוּב אֱלֹהֵי עֶקְרוֹן אִם אֶחְיֶה מֵחֳלִי זֶה` (מלכים ב א:ב) – גם שם מלך חולה שולח לשאול. |
| 1 | `kī kuit {D}UTU-ŠI ištarakt[a]` | הדבר הזה, ששִׁמְשִׁי חלה – | – | [divergence] | אחזיה שואל אם יחיה; כאן אין שואלים על העתיד אלא על הסיבה: מי כועס, ועל מה. |
| 4 | `nu IGI-zi SU{MEŠ} SIG₅-ru` | יהיו הקרביים הראשונים טובים, | שופטים ו:לט | [equivalent] | ↔ `אֲנַסֶּה נָּא רַק הַפַּעַם בַּגִּזָּה יְהִי נָא חֹרֶב אֶל הַגִּזָּה לְבַדָּהּ` (שופטים ו:לט): גדעון שואל את אותה שאלה שנית, והופך את הסימן. |
| 27 | `DUMU {f}[am]matallaš=a=z(a) kuit TÚG{MEŠ} ŠA ŠU AMA-ŠU waššan ḫarzi` | ושבן אַמַּתַּלָּה לבוש בגדים שביד אִמּוֹ, | דברים כב:ה | [divergence] | ↔ `וְלֹא יִלְבַּשׁ גֶּבֶר שִׂמְלַת אִשָּׁה` (דברים כב:ה): אם אלה בגדי האם, זה המעשה שהתורה אוסרת; השורה אינה אומרת מה הפגם – הלבוש, או הכניסה בו להיכל. |
| 42 | `MUNUS.LUGAL=ma=wa A-NA DINGIR-LIM {URU}arušna 2 GILIM KÙ.BABBAR tamāi pedi=šši ēššiešta` | ואילו המלכה שתי עטרות כסף אחרות, במקומה, היתה עושה לָאֵל של אַרוּשְׁנָה. | ויקרא כז:י | [divergence] | ↔ `לֹא יַחֲלִיפֶנּוּ וְלֹא יָמִיר אֹתוֹ טוֹב בְּרָע אוֹ רַע בְּטוֹב` (ויקרא כז:י): המלכה נותנת שתיים במקום האחת, והָאֵל אינו מקבל את החילוף. |
| 51 | `nu=war=at A-NA DINGIR-LIM arḫa uppi` | ואותן אֶל הָאֵל הַעֲבֵר הלאה!' | יהושע ז:כא | [equivalent] | ↔ `וְהִנָּם טְמוּנִים בָּאָרֶץ בְּתוֹךְ הָאָהֳלִי` (יהושע ז:כא): רכוש השייך לאלוה מתגלה אצל אדם, והפגע הוא שמביא לגילויו. |
| 51 | `nu=war=at A-NA DINGIR-LIM arḫa uppi` | ואותן אֶל הָאֵל הַעֲבֵר הלאה!' | – | [divergence] | עכן טמן; המלכה הניחה בבית פקיד המשק, והיא עצמה אומרת היכן. |
| 64 | `Ú-UL=war=at EGIR-pa waḫnuwanzi` | לא ימירו אותו בחזרה." | ויקרא כז:י | [equivalent] | ↔ `לֹא יַחֲלִיפֶנּוּ וְלֹא יָמִיר אֹתוֹ` (ויקרא כז:י): מה שהונח אצל הָאֵל שלו הוא, ואין מחליפים אותו. |
| 164 | `n=at pānzi A-NA DINGIR-LIM IŠ-TU NA₄ pianzi` | ואותו ילכו ויתנו לָאֵל באבן – | שמואל א ו:ב | [equivalent] | ↔ `מַה נַּעֲשֶׂה לַאֲרוֹן יְהוָה הוֹדִעֻנוּ בַּמֶּה נְשַׁלְּחֶנּוּ לִמְקוֹמוֹ` (שמואל א ו:ב): גם הפלשתים שואלים קודם אם יש לתת דבר, ואחר כך מה ראוי לתת. |
| 285 | `NU.SIG₅` | לא טוב. | שמואל א יד:לח | [equivalent] | ↔ `גֹּשׁוּ הֲלֹם כֹּל פִּנּוֹת הָעָם וּדְעוּ וּרְאוּ בַּמָּה הָיְתָה הַחַטָּאת הַזֹּאת הַיּוֹם` (שמואל א יד:לח): גם שאול מצמצם את החשודים מן הכלל אל האחד בשאלות של כן ולא. |
| 434 | `kinun=a=at=kan MÁŠ.GAL IZI=ya ištarna arḫa pēdanzi` | ועתה אותם בין תיש וגם אש הלאה יישאו, | במדבר לא:כג | [equivalent] | ↔ `כָּל דָּבָר אֲשֶׁר יָבֹא בָאֵשׁ תַּעֲבִירוּ בָאֵשׁ וְטָהֵר` (במדבר לא:כג): גם שם כלי המתכת שנלקחו בשלל עוברים באש כדי להיטהר. |
| 434 | `kinun=a=at=kan MÁŠ.GAL IZI=ya ištarna arḫa pēdanzi` | ועתה אותם בין תיש וגם אש הלאה יישאו, | ירמיהו לד:יח | [equivalent] | ↔ `הָעֵגֶל אֲשֶׁר כָּרְתוּ לִשְׁנַיִם וַיַּעַבְרוּ בֵּין בְּתָרָיו` (ירמיהו לד:יח) – אם, כפירוש HPM, הכוונה למעבר בין שני חצאי התיש ובין שתי מדורות; השורה אומרת רק "בין תיש וגם אש". |
| 444 | `nu=kan eni Ú-NU-TE{MEŠ} ŠÀ IZI peššiyanzi` | ואת החפצים ההם אל תוך האש ישליכו, | שמות לב:כ | [equivalent] | ↔ `וַיִּשְׂרֹף בָּאֵשׁ וַיִּטְחַן עַד אֲשֶׁר דָּק` (שמות לב:כ). |
| 444 | `nu=kan eni Ú-NU-TE{MEŠ} ŠÀ IZI peššiyanzi` | ואת החפצים ההם אל תוך האש ישליכו, | – | [divergence] | שם משמידים את הדבר הזר; כאן מנסים להציל את רכוש הָאֵל בעבורו. |
| 469 | `nu menaḫḫanda MUŠEN˽ḪUR-RI kallaranni ER-ker` | ושאלו כנגד, על ציפור־החורים, *לרעה*: | שופטים ו:לט | [equivalent] | ↔ `אֲנַסֶּה נָּא רַק הַפַּעַם בַּגִּזָּה` (שופטים ו:לט). |
| 486 | `SIG₅ end of rev.` | טוב. | תהלים יט:יג | [divergence] | ↔ `שְׁגִיאוֹת מִי יָבִין מִנִּסְתָּרוֹת נַקֵּנִי` (תהלים יט:יג): המשורר מבקש להיפטר ממה שאינו יודע; החתים מחפשים אותו אחד אחד עד שיש לו שם ומחיר. |


## Part QV: parallels index (dreams and vows, CTH 584)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-QV.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| A1.4 | `A-NA {D}ḫe-pát {URU}u-da ki-iš-ša-an IK-RU-UB` | לחֶבַּת של אוּדָה כך נדרה: | שמואל א א:יא | [equivalent] | ↔ `וַתִּדֹּר נֶדֶר וַתֹּאמַר יְהוָה צְבָאוֹת אִם רָאֹה תִרְאֶה` (שמואל א א:יא): אשה נודרת בלשון "אם … ונתתי". |
| A1.4 | `A-NA {D}ḫe-pát {URU}u-da ki-iš-ša-an IK-RU-UB` | לחֶבַּת של אוּדָה כך נדרה: | – | [divergence] | חנה מבקשת בן ונותנת את הבן עצמו; המלכה מבקשת את חיי בעלה ונותנת זהב. |
| A1.5 | `⸢ma⸣-a-an-wa DINGIR-LUM GAŠAN-IA {D}UTU-ŠI TI-nu-an ḫar-ti` | "אם הָאֵלָה, גבירתי, את שִׁמְשִׁי חי תחזיקי, | בראשית כח:כ | [equivalent] | ↔ `וַיִּדַּר יַעֲקֹב נֶדֶר לֵאמֹר אִם יִהְיֶה אֱלֹהִים עִמָּדִי` (בראשית כח:כ): אותו מבנה – "אם" תעשה, אני אתן. |
| A7.2 | `1 ZI KÙ.SI₂₂ ⸢KI⸣.LÁ.BI NU.GÁL 1 ZI KÙ.BABBAR 10 GÍN IK-RU-UB` | "נפש" אחת של זהב, משקלו אינו נקוב, "נפש" אחת של כסף, עשרה שקלים, נדרה. | ויקרא כז:ב | [equivalent] | ↔ `אִישׁ כִּי יַפְלִא נֶדֶר בְּעֶרְכְּךָ נְפָשֹׁת לַיהוָה` (ויקרא כז:ב): גם שם נודרים נפשות ומשלמים כסף, אבל לפי ערך קבוע; כאן המשקל פתוח. |
| A9.3 | `[1] GEŠTU 10 GÍN KÙ.SI₂₂ 1 GEŠTU 1 MA.NA KÙ.BABBAR A-NA {D}LUGAL-ma [SU]M-ḫi` | אוזן [אחת] של עשרה שקלים זהב, אוזן אחת של מנה אחת כסף, לשַׁרּוּמָּה אתן. | שמואל א ו:ד | [equivalent] | ↔ `חֲמִשָּׁה עְפֹלֵי טְחֹרֵי זָהָב וַחֲמִשָּׁה עַכְבְּרֵי זָהָב` (שמואל א ו:ד): גם הפלשתים נותנים איברים וחיות של זהב, בצורת הדבר שממנו הם סובלים. |
| A10.2 | `A-NA DINGIR-LIM-kán ku-i-e-eš gi-nu-wa-az ar-ḫa ú-wa-at-tén` | אשר מן הברכיים של הָאֵלָה באתם הלאה, | בראשית ל:ג | [equivalent] | ↔ `וְתֵלֵד עַל בִּרְכַּי וְאִבָּנֶה גַם אָנֹכִי מִמֶּנָּה` (בראשית ל:ג). |
| A17.5 | `nu-wa-ra-aš TI-an-za 1 ME MU{KAM.ḪI.A}-ia-wa-aš-ši [` | הוא חי; וגם מאה שנים לו […] | תהלים כא:ה; מלכים ב כ:ו | [equivalent] | ↔ `חַיִּים שָׁאַל מִמְּךָ נָתַתָּה לּוֹ` (תהלים כא:ה); `וְהֹסַפְתִּי עַל יָמֶיךָ חֲמֵשׁ עֶשְׂרֵה שָׁנָה` (מלכים ב כ:ו): חיי המלך נמדדים בשנים שהאלוה מוסיף. |
| A18.2 | `ma-a-an-kán {URU}an-ku-wa-aš URU-aš iš-pár-za-zi` | "אם העיר אַנְקוּוָה תימלט, | במדבר כא:ב | [divergence] | ↔ `אִם נָתֹן תִּתֵּן אֶת הָעָם הַזֶּה בְּיָדִי וְהַחֲרַמְתִּי אֶת עָרֵיהֶם` (במדבר כא:ב): שם נודרים להשמיד ערים, כאן נודרים כדי שעיר לא תישרף. |
| B1.6 | `[ma-a-an-wa] {D}30 EN-IA A-NA {D}UTU-ŠI ⸢da⸣-lu-ga-uš MU{KAM.ḪI.A}-uš` | ["אם] אֵל הַיָּרֵחַ, אדוני, לשִׁמְשִׁי שנים ארוכות | תהלים סא:ז | [equivalent] | ↔ `יָמִים עַל יְמֵי מֶלֶךְ תּוֹסִיף שְׁנוֹתָיו כְּמוֹ דֹר וָדֹר` (תהלים סא:ז). |
| B2.3 | `⸢e⸣-ni IZI ŠA GÌR{MEŠ}-ŠÚ nu-un-tar-aš SIG₅-ri nu-wa A-NA {D}NI[N.GAL]` | האש ההיא של רגליו חיש תיטב – לנִינְגַּל | מלכים ב כ:ז | [equivalent] | ↔ `וַיֹּאמֶר יְשַׁעְיָהוּ קְחוּ דְּבֶלֶת תְּאֵנִים וַיִּקְחוּ וַיָּשִׂימוּ עַל הַשְּׁחִין וַיֶּחִי` (מלכים ב כ:ז): גם שם מחלה של מלך, הנרפאת בזכות פנייה לאלוה. |
| C2.34 | `{f}pu-du-ḫé-pa *le*-e-wa n[a-aḫ?-` | 'פּוּדוּחֶפָּה, אַל *תיראי*! […] | בראשית טו:א | [equivalent] | ↔ `אַל תִּירָא אַבְרָם` (בראשית טו:א): פנייה בשם והרגעה, במחזה של לילה. |
| D2.1 | `Ù MUNUS.LUGAL I-NA {URU}an-ku-wa ⸢I⸣-MUR` | חלום ראתה המלכה באַנְקוּוָה: | בראשית מא:ד | [equivalent] | ↔ `וַיִּיקַץ פַּרְעֹה` (בראשית מא:ד): גם פרעה חולם שני חלומות, ובשניהם מזון ורעב; השווה את האסמים ב־D2.69. |
| D2.1 | `Ù MUNUS.LUGAL I-NA {URU}an-ku-wa ⸢I⸣-MUR` | חלום ראתה המלכה באַנְקוּוָה: | – | [divergence] | כאן אין פותר, והחלום נרשם כמות שהוא. |
| D2.69 | `ÉSAG{ḪI.A} ku-i-e-eš-⸢ka₄⸣ ḫal-lu-uš` | אסמים כלשהם עמוקים, | בראשית מא:מט | [equivalent] | ↔ `וַיִּצְבֹּר יוֹסֵף בָּר כְּחוֹל הַיָּם` (בראשית מא:מט): חלום של מחסנים בבית מלוכה. |
| D2.69 | `ÉSAG{ḪI.A} ku-i-e-eš-⸢ka₄⸣ ḫal-lu-uš` | אסמים כלשהם עמוקים, | – | [divergence] | כאן האסמים כבר רוקנו, והדאגה היא לניקיון ולקלקול, לא לרעב. |
| D3.8 | `nu-wa-⸢kán A⸣-NA 1 ÉSAG {DUG}a-ga-an-ni-iš` | ובאסם אחד אַגָּן | שמות כד:ו | [cognate] | ↔ `וַיָּשֶׂם בָּאַגָּנֹת` (שמות כד:ו): אותה מלה, שעברה מן האכדית לחתית. |
| E2.3 | `[ma-a-a]n GAŠAN-IA GE₆-in KI-an la-a-ši 〈nu〉 ḫal-ki-iš SIG₅-ri` | [אם], גבירתי, את האדמה האפלה תתירי, והתבואה תיטב – | דברים כח:יב | [equivalent] | ↔ `יִפְתַּח יְהוָה לְךָ אֶת אוֹצָרוֹ הַטּוֹב אֶת הַשָּׁמַיִם` (דברים כח:יב). |
| E2.3 | `[ma-a-a]n GAŠAN-IA GE₆-in KI-an la-a-ši 〈nu〉 ḫal-ki-iš SIG₅-ri` | [אם], גבירתי, את האדמה האפלה תתירי, והתבואה תיטב – | – | [divergence] | שם היבול תלוי בשמים; כאן מה שנעצר ונפתח הוא האדמה. |
| E3.4 | `[ ]x-an pa-ra-a Ú-UL ku-wa-pí AD-DIN ki-nu-un-ma [` | […] … החוצה אף פעם לא נתתי; ואילו עתה […] | קהלת ה:ג; דברים כג:כב | [equivalent] | ↔ `כַּאֲשֶׁר תִּדֹּר נֶדֶר לֵאלֹהִים אַל תְּאַחֵר לְשַׁלְּמוֹ` (קהלת ה:ג); `כִּי דָּרֹשׁ יִדְרְשֶׁנּוּ יְהוָה אֱלֹהֶיךָ מֵעִמָּךְ` (דברים כג:כב): אותה דאגה – נדר שאיחרו לשלמו. |
