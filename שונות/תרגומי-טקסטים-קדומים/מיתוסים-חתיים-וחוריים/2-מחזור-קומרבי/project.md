# The Kumarbi cycle: the Song of Emergence, Ullikummi, LAMMA, Silver

Project of `../` (the Hurro-Hittite and Old Anatolian myths; Round 5 run 2, 2026-10-30). Tool: `tools/hittite_tools.py`
(read `../corpus.md`, `../renderings.md`, `../translator-brief--myths.md`).

## Scope and base
| KEY | Text | Base | Lines |
|---|---|---|---|
| KU | The Song of Emergence / "Kingship in Heaven" (CTH 344): Alalu, Anu, Kumarbi; the swallowing; the births | HPM CTH 344 (Rieken et al.): `sources/HPM/MYTH--CTH-344/` | 296 |
| UL | The Song of Ullikummi (CTH 345.I.1, I.2, I.3.1, I.3.2 = tablets 1–3; I.4–10 fragments) | HPM CTH 345.I.x: `sources/HPM/MYTH--CTH-345.I.<n>/` | 812 |
| LA | The Kingship of LAMMA (CTH 343.1–343.6, labels `<edition>:<clause>`) – Round 8 run 5 | HPM CTH 343.x | 223 |
| SI | The Song of Silver (CTH 364.1–364.6) – Round 8 run 5 | HPM CTH 364.x | 193 |

Labels and numbering: `../corpus.md` § Labels. Rank 3 (after drafting only): the HPM editors' German translation
(`hittite_tools.py tr KEY`), for the composites none (Neu 1996 and Hoffner 1998 are © and not in hand).

## Notes
- Hesiod's Theogony (`../../הסיודוס/`) is the comparison in the apparatus for the succession myth; no Hebrew is aligned with it.
- The other Kumarbi fragments (CTH 346.1–21) are fetched to `sources/HPM/MYTH--CTH-346.<n>/` but not translated in this run.

## Open decisions
(none yet)

## Proposals
(filled by the translators: every new rendering, every pre-set row changed, gates, cruxes)

### Translator 2, part 1 (KU; UL 1)
Drafted 2026-10-30: `annotated-KU.rtl.md` (KU 1–296, all) and `annotated-UL.rtl.md` (UL 1:1–1:253, tablet 1; placeholder
`<!-- טרם תורגם: 2:1–10:10 -->`). `verify KU --strict` 0; `verify UL` 0 problems (the placeholder note; one "identical
source, different Hebrew" listed: HE 5:17 / UL 1:238, below); `verify HE --strict`, `verify IL --strict` 0 after my §H2
edits; `selftest` 0; `check_bible_quotes.py` 0 on both files. HPM's German was read after each drafted block (KU 1–146,
147–234, UL 1:1–77, 78–160, 161–253) and every adopted correction is in the **תרגומים** bullets (KU 5–6, 8, 29, 42, 46, 65, 70,
116, 123, 138, 149, 151, 156, 163, 175, 229, 279; UL 1:5, 1:16, 1:24, 1:50, 1:100, 1:108, 1:123, 1:170, 1:179, 1:243–251).
Note: `tr KU 147 296` printed HPM for KU 235–296 together with 147–234, so those last 62 (mostly broken) clauses were drafted
after HPM had been seen once.

**1. The brief's "knees" is not on the tablet (pre-set M2 row changed).** KU 35 reads *pár-ši-nu-uš-šu-uš wakkiš*:
*paršina-* "cheek; buttock, loins, sexual parts" (CHD P s.v. *parše/ina-*, consulted for this one word). "Knees" is
Forrer's and Güterbock's emendation *gi!-nu-uš-šu-uš*, rejected by Otten, Sommer and CHD; HPM "Genitalien?". Rendered
`נשך את מָתְנָיו` (dual, as *paršinuš* is plural), with a footnote; Gen 9:22 [divergence], Hesiod Th. 180–181 [equivalent],
b. Sanh. 70a as reception (in הערות, not tagged). **M2 row *genu-*: keep `בֶּרֶךְ` for the real *genu-*** (UL 1:100, 1:172,
1:176, 1:199: the child on Kumarbi's and Enlil's knees; Gen 50:23, 30:3), **but its line "Anu's, KU" and the brief §4
("Kumarbi biting off Anu's knees") should say *paršina-* `מָתְנַיִם`.**

**2. Formula strings fixed (first lines; copy byte for byte):**
| F | Hebrew (first line) | Note |
|---|---|---|
| F34 | `לקח מקל בידו,` (UL 1:13, 1:146 `[לקח] מקל בידו,`); imperative `קח מקל בידך!` (1:81, 1:132) | |
| **F35** (first in the corpus) | `ולרגליו נעל נעליים – את הרוחות המהירות;` (UL 1:14); imperative `ולרגליך נעל נעליים – את הרוחות המהירות!` (1:133); without the winds `[ולרגליך נעל] נעליים!` (1:82), `[ולרגליו נעל נעלי]ים,` (1:147) | plene `נעליים` |
| F36 | `ומן הכסא קם חיש,` (UL 1:12, *GIŠŠÚ.A-az šarā ḫūdak araiš*); `[ומן הכסא קמו],` (1:158, no *ḫūdak*) | |
| F37 | `והלך מטה אל האדמה האפלה;` (KU 18), `הלך הוא מטה אל האדמה האפלה,` (KU 19); `ואותו אל האדמה האפלה שאו!` (UL 1:164) | |
| F38 | `ישימו לו כסא לשבת,` / `ולאכול – שולחן יקשטו לו!"` (UL 1:232–233 = HE 5:10–11); `שמו לו כסא לשבת,` / `והוא לא [יש]ב.` / `ולאכול – שולחן קישטו לו,` / `ובו לא נָגַע.` / `גביע נתנו לו,` / `ושפה לא שׂם (עליו).` (1:236–241 = HE 5:15–20); with a stool: `"לקומרבי ישימו שרפרף לשבת!` / `ושולחן ישימו לפניו!` (1:65–66) | **HE 5:17 (restored) has `[ושולחן לאכול] קישטו [לו],`; UL 1:238, the same Hittite, follows the order of its own command (1:233). Proposal: HE 5:17 → `[ולאכול – שולחן] קישטו [לו],`.** |
| F30–F33 | as HE: `X החל לומר את הדברים אל Y:` (KU 67), `X החל לומר אל נפשו:` (UL 1:104, 1:118 = HE 1:33, 1:181, 1:208), `X החל להשיב את הדברים אל Y:` (UL 1:38, KU 244), `(כאשר) X שמע את הדברים` (KU 242, UL 1:43, 1:156, 1:171); `אמפלורי, שמע את דבריי אלה:` (1:47, imperative) | F32 also for *ZI-ni peran* "into the mind": `לוקח חכמה אל נפשו` (UL 1:5, 1:9, 1:11; KU 262 `לקח אל נפשו`) |
| messenger | `"מ[וקישנו], וזירי! את הדבר אשר אני אומר לך –` (1:79, *memiyan*); `"אמפלורי, את הדברים אשר אני אומר לך –` / `והטה לי אוזנך לדברים!` (1:130–131 = HE 22:3–4); `קורא לכם קומרבי, אבי הָאֵלִים, אֶל בית הָאֵלִים.` / `ואילו הדבר אשר לו הוא קורא לכם –` / `ובואו חיש!` (1:137–140, as HE 1:83–86); `ובבת אחת חצו,` (1:159 = HE 1:92) | 1:80 *GEŠTU-an parā epp-* "hold the ear forth" = `והושט לי אוזנך!` (another verb than `הטה`) |
| UL refrains | command/execution: `ביום אחד – אַמָּה יגבה!` → `וביום אחד – אַמָּה אחת הוא גובה,`; `ואילו בחודש אחד – אִיקוּ יגבה!` → `… אִיקוּ אחד הוא גובה.`; `ואילו האבן אשר אל ראשו נמחצת –` (1:169 = 1:195); `היא – על העיניים תולבש!` → `מולבשת.`; `ועל כתפו הימנית של אוּפֶּלּוּרִי – (כמו) *חנית* – שימו אותו!` → 1:190 `[שמו]`; `ואותו – כמו קנה דק – אַל תנפץ!` (1:128; 1:114 `ינפץ`) | for UL 2–3 |

**3. New renderings (first line).** KU: *karuili-* `קדמון` (2, M2); *daššu-* `עז` (3, as HE 4:11; the Laws/rituals have
`חזק`: split noted); *ištamašk-* imp. `ישמעו` (3); *waktur(i)-* `*איתן*` (7); *kappuwai-* `ספר` / part. `ספורות` (14, 61, 267);
*zaḫḫain pai-* `נתן קרב` (15); *tarḫ-* `גבר על` (16, as IL 9), with an infinitive `יכול` (231: a split); *piddai-* `נס` (17,
30); *ḫink-* `מרכין (ראש)` (12, as AS 31); **GAL "cup" `גביע`** (13, 24, UL 1:240; as HE 5:19); NAG `משקה` (13, 22);
*maz(z)-* `עמד בפני` (28, 47; IN 14.22 has `העז` "dare": a split by construction); *ḫuwiyalla-* `נשמט` (29); *iyanna-*
`יצא לדרך` (31, as HE); *šalik-* `נגע` (32, UL 1:239, as HE 5:18); *epp-* `תפס` (33, UL 1:51, 1:214); *ḫuittiya-* `משך` (34,
R1); ***paršina-* `מתניים`** (35); *wakk-* `נשך` (35, 70); *uli(š)-* `התמזג` (36); *paš-* `בלע` (37, 43, as HE 1:26); *dušk-*
`שמח` (38, 42, UL 1:101); *ḫaḫḫarš-* `צחק` (39); *nai-* mid. `פנה` (40); *aimpa-* `משא` (45, 49); *ašma* `ראשונה`, *dān*
`שנית`, 3-*anna* `שלישית` (46–48); *armaḫḫ-* `עיבר` (46–48, as HE); *nakki-* `כבד`, *nakkiyatar* `כובד` (46, 79, UL 1:225);
*ḫatuga-* `איום` (49; HE 4:38 `נוראים` for the same word – **a split to settle**: I used `נורא` for *naḫšarant-*, KU 57, from
*naḫḫ-* = `ירא`); *zinna-* `סיים` (51, as HE 9:9; `תכלה` at 50 with an infinitive); *munnai-* mid. `התחבא` (53); *allapaḫḫ-*
`יָרַק` (54, vocalized: "green"); *immiya-* `מעורב` (55); *išḫaššarwant-* `של אדנות` (59); ITU *tiya-* `החודש צעד` (62, 271;
*tiya-* `צעד`, as HE 1:12) and ITU *pai-* `החודש הלך` (258, 268–270; IL 48); *ḫaršumna-* `מקור` in *ḫattannaš ḫaršumnaš EN-aš*
`אדון מקור החכמה` (68, 204); GURUŠ-*tar* `עלומים` (72, 76, 79); UR.SAG-*liyatar* `גבורה` (73); *eḫu* `בוא` (as HE); *papraḫḫ-*
`טמא` (110, 112: licensed); *ištamana-* `אוזן` (112); *paršanu-* `ריסק` (117); *tarna-* "skull?" `גולגולת` (117, 118, 168);
*iya-* mid. `התקדם` (119, UL 1:60–61, 1:148); *maušš-* `נפל` (122); *tammeumaḫḫ-* `השתנה` (123, UL 1:216); NAM.ḪÉ `שֶׁפַע`
(name; 124, 190); *šanḫ-* `דרש` (124, UL 1:7, as HE); *arḫa ed-* `אכל לגמרי` (127, 131); *pušš-* `כתש` (132, UL 1:112);
*punušš-* `שאל` (137, vocalized `שְׁאַל`); *tarupp-* `כינס` (138); *uškišk-* `הביט` (141); *we(ya)-* / *wiwai-* `צעק` (146, 272–273);
*naḫšariya-* `ירא` (149); *ḫattešnar* `חור` (155, IL 28); *ḫappinant-* `עשיר` (157); *memmal* `גריסים` (158, 166); *kiš-*
`נעשה` (163); *ḫaššanu-* **`יִלֵּד`** (175, 178, UL 1:95, 1:98: piel, vocalized `יִלְּדוּ`; Exod 1:16 – the midwives' object is
the mother); *šakuwai-* `צפה` (182, UL 1:41, 1:178, 1:205–207); *ḫarnink-* `השמיד` (186–193, M2); *mai-* `צמח` (199);
*dala-* `הניח` (201, 203 `הנח לו!`); *ḪUL-wešš-* `נעשה רַע` (209, 243); *zaḫḫiya-* `נאבק` (220, as HL2 174); *parḫ-* `רדף`
(216); *arnu-* `הִגִּיעַ` (219, as HL1); *ḫurzakk-* `קילל`, *ḫurtai-* `קללה` (222–249, R1); *māl* `תבונה` (228); IGI.GÁL `נבון`
(234; *ḫattant-* stays `חכם`); *ḫullanzatar* `מלחמה` (236); *la-* `התיר` (239); *inira-* `גבה` (240); ÚTUL `סיר` (250, UL
1:116); *marriya-* `נמס` (251); MAR.GÍD.DA `עגלה`; ṬĒMU `שליח` (275–284: **two source words, *ḫalugatalla-* and ṬĒMU, one
Hebrew** – I think acceptable as synonyms; for the lead); *piyanai-* `העניק` (281); TÚG.GÚ.È.A `גלימה`, GAB `חזה` (283, UL
1:174); NU.TIL `לא נשלם`; GÁB.ZU.ZU `תלמיד`; *ḫarra-* `שחוק` (291). UL: *išḫamai-* `שר` (`אשיר`, 1:1, 1:4); *šallanu-*
`גִּדֵּל` (M2; the present participle `מְגַדֵּל` vocalized and escaped, below); *iškar-* `השחיל` (1:10); *luli-* `אגם`, *ikunta*
transcribed `אִיקוּנְתָה` (1:16, 1:18, as HPM); *kitta-* `מונח` (1:18, KU 154); *dalugašti-* `אורך`, *palḫašti-* `רוחב`,
*pargašti-* `גובה`; *watku-* `זינק` (1:22, 1:107; HE has `מזנק`); *šeš-* `שכב` (1:23, licensed); *dā-* (sexual) `לקח` (1:25–26);
*daššanu-* `חיזק` (1:48); *kartimmiyawant-* `זועם` (1:50); *katkattima-* `רעד` (1:51, as HE); *naḫšaratt-* `יראה` (1:52);
*karū* "already" `מלפנים` (1:54–55: F2 kept); *duwarnai-* `שבר` (1:54, 1:116); TU₇ `תבשיל`, *zanu-* `בישל`; NAR `משורר`,
GIŠ {D}INANNA `נבל` (1:56; *arkammi-* stays `כינור`); *šarā tiya-* `התרומם` (1:57, 1:59: kept apart from *arai-* `קם`);
*ḫaššalli-* `שרפרף` (1:65); KAŠ-*eššar* `שֵׁכָר`; *uda-* `הביא`; MUḪALDIM `מבשל`; GEŠTIN KU₇ `יין מתוק`; *ḫali-* `משמרת`
(1:91); DUMU sg. `ילד` (UL and KU 126, 214; DUMU.MEŠ `בנים` as translator 1; DUMU.NITA `בן`); *karp-* `הרים` (1:99, 1:173,
1:177 `הרים את עיניו`), mid. `מורם` (1:203); *ḫalai-* `*נדנד*` (1:100, 1:176; HPM "setzten"); *kunk-* `נענע` (1:102);
*šanezzi-* `נעים` (1:103, 1:110, KU 277); ŠUM `שם`; *paiddu* / *pandu* adverbial `מעתה` (UL 1:108, KU 156, with HPM);
*tamašš-* `לחץ` (1:110, 1:174; IN 14.21 `ילחץ`); *ezzan* `מוץ`; *lalakueša-* `נמלה`; *pašiḫai-* `מעך`; *ḫaḫḫari-* GI `קנה דק`;
*zaḫḫurai-* `ניפץ` (KU 108, UL 1:114, 1:128); *išḫuwai-* `פיזר` (1:115); *dannara-* `ריק` (as HE); *uppeššar* `תשורה`
(1:121, 1:163: `משלוח` avoided, root שלח); *liliwaḫḫ-* `החיש` (1:157, 1:165); *šarra-* `חצה` (as HE); ZAG ZAG.UDU `כתף ימנית`;
GIŠ *šiyatal* / GIŠ ŠU.I `*חנית*`; AMMATU `אַמָּה` (vocalized; [cognate] through the Akkadogram), IKU `אִיקוּ`; *pargawešš-* /
*parkiya-* `גבה`; *walḫ-* mid. `נמחץ`; *waššiya-* `הולבש` (1:170, 1:196, HPM "gedeckt"); NÍ.TE `גוף`; *takk-* `דומה`; *kalmara-*
`קרן` (Hab 3:4); *waḫnu-* `סובב` (IN has `המיר` for the same verb: a sense split); SAG.KI `מצח`; *ḫalluwai-* `מריבה`;
*ḫarnamniyašḫa-* `*מהומה*`; *akkatar* `מוות`; ŠÀ.TAM `משגיח`; LÚ GIŠ.BANŠUR `איש השולחן`; *išḫuzzi-* `חגורה`; *karimmi-*,
*kuntarra-*, *maldani-* transcribed.

**4. Names.** Added to `../renderings.md` M1 (one row) and §H2 (*kanzur*, *{gu4}šer*, *{d}napšar*, *{d}ammunk*, *{d}išḫar*,
*{uru}urkiš*, *{d}ka.zal*, *{d}en.ki*, *ašḫapal*); tested (`verify` HE, IL, KU, UL). **Fixed two H2 regexes that missed the
names:** Ullikummi `ul[lu]{1,2}kumm` → `ul+[iu]kumm` (*ullikummi* was not matched), Upelluri `upel+ur` → `upel+[uū]r`
(*upellūri*). Names in a bracket-split word (KU 4–5 `נָ[רָה`, `מִינְ]קִי`, `אַמֶּזַּדּ[וּ`) cannot pass the first-occurrence
check, so Nara, Minki and Ammezzadu stay out of §H2 (the tool's `_find_word` could strip brackets – for the lead).

**5. Gates I think are wrong (none bent the Hebrew):**
- §H4 `קנה` ("buy" only) blocks Sumerian/Hittite GI "reed" (KU 108, 132; UL 1:114, 1:128; escaped): **add `\bgi\b|rohr` to
  the licence** (every Sumerian corpus has *gi* `קנה`).
- §H3 `מגדל` (NEVER) catches the participle `מְגַדֵּל` of `גִּדֵּל` (*šallanu-*, M2) – UL 1:6, 1:8, 1:192 (vocalized and
  escaped). Keep the row (Ullikummi is no tower), but the brief should warn: write *šallanu-* in the present as `מְגַדֵּל`
  vocalized with the escape, or move M2 to `הִגְדִּיל`.
- Law §H4 `ירא` blocks `יראה` "he will see" (*au(š)-*, UL 1:184; escaped): license the homograph by *au(š)-* / *uška-*
  (guidelines §5.2: "license the gate by the homograph's source word").
- Law §H4 `שמר` licence `\bḫali\b` misses the long-vowel spelling *ḫāli* (UL 1:91; escaped): add `ḫāli`.
- Law §H4 `הקריב` misses *šippanz(a)k-* (KU 158, 166; escaped) – as translator 1's `šippant`.
- Law §H5 F8 fires on the imperative *pāi* (KU 126; escaped) – as translator 1.
- Myth §H3 `בעל` blocks `בעל־פה` (KU 280, rephrased `בפה`): harmless; law §H4 `לפנים` blocks "in front" (UL 1:179, rephrased).

**6. Cruxes (open).** KU 35 *paršina-* (above); KU 8 *kulkulimma-* (HPM "Ruhe", TLHdig "Glanz"; transcribed); KU 46 *ašma*
(HPM "Dabei"); KU 67 {D}A.GILIM (reading unknown; transcribed `אַ־גִּילִים`); KU 117–118, 168 *tarna-* "skull?" – the Storm-god
born from Kumarbi's head (Athena's birth, Th. 924); KU 138 (HPM: a question); KU 156 / UL 1:108 *pandu* / *paiddu* "henceforth";
KU 157–166: the basalt stone as a cult object (rich and poor offer) – a blessing on the stone (Gen 28:22; Th. 498–500);
KU 286 the ancient title SÌR GÁxÈ.A (`שירת ההתהוות?`); UL 1:10 NA₄ *kunna-*; 1:100 / 1:176 *ḫalai-*; 1:166 GIŠ ŠU.I / *šiyatal*;
1:170 / 1:196 *waššiya-* "be covered over the eyes"; 1:179; 1:203 *maldani-*; 1:209 *nutarriya-*.

**7. Parallels for the index.**
KU: Hesiod Th. 154–156 (9: the succession of kings; [equivalent], an argued historical link); Th. 722–725 (14: nine);
Th. 729–731 (18: the defeated gods below; Sheol in the note only); Th. 180–181, Gen 9:22, b. Sanh. 70a as reception (35);
Th. 459, 467 (37, 127: swallowing); Th. 497–500 (57, 155: the stone spat out, set up); Th. 504–506 (72: gifts to the new
king); Th. 886–890, 924 (118: the god born from the head); Th. 485–487, 497 (143: the stone instead of the child); Gen 28:22
and Th. 498–500 (157: the stone that receives offerings); Lev 5:7–11 (158, in words only: offerings of the rich and the poor);
Th. 183–185 and Gen 6:4 `וְיָלְדוּ לָהֶם` [divergence] (274: the earth bears); 1 Kgs 5:9 (228: wisdom as wide as the land);
Gen 8:21 (262: F32); Exod 1:16 (175: `יִלֵּד`, the midwife's verb).
UL: Exod 15:1, Th. 1, 105 (1:4: "I sing"); Gen 8:21 (1:5); Ps 104:3 (1:14: the wind-shoes); Gen 50:23, 30:3 (1:100: the child
on the knees); Gen 29–30 (1:105: naming with a meaning, in words); Isa 14:13 (1:109: going up to heaven to the throne);
Ps 1:4 (1:112: chaff); Prov 22:17 (1:131); Th. 517–519 (1:166: Upelluri ~ Atlas); Gen 18:2 (1:177: lifting the eyes); Gen 11:4
[divergence], Dan 2:35 [equivalent], Th. 820–825 (1:204: the stone that grows to heaven; Typhoeus); Hab 3:4 (1:211: rays);
Gen 24:33 (1:241: the guest who will not eat before his message).

### Translator 2, part 2 (UL 2–10)
Drafted 2026-10-30: UL 2:1–2:169 (tablet 2), 3.1:1–3.1:301 (tablet 3, first piece; no 3.1:150 in HPM), 3.2:1–15, and
fragments 4–10 (559 clauses). The placeholder is gone and the intro covers all three tablets. `verify UL --strict` 0,
`verify HE KU IL --strict` 0, `selftest` 0, `check_bible_quotes.py` 0 on UL, KU, HE. HPM was read after each block (2:1–169,
3.1:1–99, 3.1:100–199, 3.1:200–301, 3.2–10); its corrections that I adopted are in **תרגומים** or made silently where the draft
only had a placeholder ("…"): 2:92 (Ištar puts the stones *on herself*), 3.1:35 (*arai-* "hold fast" `*עצרה*`), 3.1:70
(`*ימלא*` the years), 3.1:214 (KI.BAD "far from"), 3.1:271/281 ("his wish"), 3.1:291 (3sg), 3.1:293 ("because"), 3.2:10 (imperative).

**Part-1 rulings applied:** KU 49 *ḫatuga-* → `נוראים` (and so UL 2:105, 5:8); KU 57 *naḫšarant-* moved off `נורא` to
`המטיל יראה` (from *naḫḫ-* `ירא`); HE 5:17 → `[ולאכול – שולחן] קישטו [לו],` (its פירוק too); ṬĒMU / *ḫalugatalla-* `שליח` kept.

**1. The brief's "Ištar singing naked" is not in this text.** UL 2:82 has *waššiyat unuttat* "she clothed herself, adorned
herself"; no *nekumant-* anywhere in UL 2–10 (the nakedness is HE 4:23, 8:20). So no `ערום`; the note at 2:82 says it and
1:127's note was corrected. The deaf, blind stone is there (2:97–100: `האיש חירש … ואילו בעיניו הוא עיוור`), with Ps 115:5–6.

**2. Heaven and earth cut apart (3.1:217–235).** *nepiš tekann=a* URUDU *kuruzzit arḫa kuer-* = `ואת השמים ואת הארץ במַחְתֵּךְ של
נחושת חתכו זה מזה` (3.1:219; footnote) and `אשר בו חתכו את השמים ואת הארץ זה מזה!` (3.1:234). *kuruzzi-* (from *kuer-*)
`מַחְתֵּךְ`; URUDU *ardala-* "saw" **`מַשּׂוֹר הַנְּחֹשֶׁת`** (3.1:142, 3.1:233; Isa 10:15); *ard-* "saw off" `נסר` (3.1:235).
Gen 1:6–7 [divergence] (`הבדיל`, `רקיע` reserved, never used); Hesiod Th. 176–181 in the note. Gen 11:4 [divergence] at 3.1:30
(the stone "finds" the temples; no "head" in the Hittite, so `ראשו בשמים` never used).

**3. Repeated passages copied (byte for byte modulo brackets):** F33 `(כאשר) X שמע את הדברים` (2:131, 3.1:62, 3.1:224);
F34–F35 (3.1:45–46 imperative to Takiti, **feminine** `קחי מקל [ביד]ך!` / `[ולרג]לייך נעלי נעליים – את [הרוחות] המהירות!`;
3.1:64–65 as 1:13–14); F36 `וקם חיש,` (3.1:63 = HE 1:77/90), `[ומן הכס]א קם חיש,` (3.1:104 = 1:12); `ובבת אחת חצו,` (3.1:106 =
1:159); `מיהר, החיש,` (2:132; fem. 3.1:51); `ו[הטה] לי [אוזנך] לדברים!` (3.1:90 = HE 28:3); `את הדברים אשר אני אומר לך –` (3.1:89);
`ומפני הַזַּעַם […] השתנה.` (2:12, 2:60, 3.1:159 as 1:216); `"היה חי, אאה!` (3.1:170 = 3.1:198; KU 68); `וגם דבר איש לא הביא לך?`
(3.1:177 = 205); `אבן־השו אשר בתוך המים צמחה –` (3.1:180 = 210); Ea's plan and its execution (3.1:91–97 → 3.1:107–112:
`חמש פעמים נרכין (ראש)` → `הרכין (ראש)`); Ištar's/Kumarbi's "scatter the gods like birds" (3.2:15 = 1:115); the
Storm-god's chariot command/execution (2:115–130 → 2:131–142). **Listed by `verify` as "identical source, different
Hebrew" – justified:** the feminine forms of 1:81/1:133/2:132 at 3.1:45, 3.1:46, 3.1:51 (Takiti is a goddess).

**4. New renderings (first line).** *šanezziš-* `נעם` (2:14, 2:25); *išpai-* `שבע`, *ḫaššik-* `התרווה` (2:18–20); ATḪŪTU `אחים`
(2:39); *piddai-* "run" `רץ` (2:41, 2:46, 3.1:130; KU's "fled" `נס` with *peran arḫa*: a split by preverb); *te-* `אמר` (2:48);
Mount Ḫazzi `הר חַזִּי` (2:56; Isa 14:13 `צָפוֹן` in the note); *šapidduwa-* `*מבעית*`; NA₄ ŠU.U `אֶבֶן־הַשּׁוּ` (as IL 112);
*išḫaḫru* `דמעות`, *arš-* `זרם`, PA₅ `פלג` (2:62; Lam 3:48); *dagan* "on the ground" `על הארץ`; *daganzipa-* **`אדמה`** (2:90,
3.1:28, 3.1:217; *tekan* stays `ארץ`); *naḫšaratt-* pl. `אימות` (2:66); *mal* `תבונה` (as KU 228); *waššiya-* mid. `התלבש`;
BALAG.DI `תוף`; *galgalturi-* `מצלתיים` (HE); *šamešiya-* `הקטיר`; *išḫamai-* n. `שיר`; *arkuwai-* `*ענה*`; *aku-* `אבן הים`,
*paššila-* `חלוק־אבן`; *ḫunḫueššar* `נחשול` (`מבול` reserved; HE's *ḫunḫuwana-* `גאות`); *šunna-* `מילא`; *duddumiyant-* `חירש`;
*dašuwant-* `עיוור` (as the Laws' *dašuwaḫḫ-* `עיוור`); *kariyašḫa-* `*חנינה*`; *wemiya-* **`מצא`** (2:103, 3.1:30; UL 1:204
changed from `משיג` to `מוצא` for one verb); *ḫaštališ-* `נעשה גבור` (licensed); GULGULLATU `גולגולת` [cognate, Exod 16:16]
(2:105; KU's *tarna-* `גולגולת?` should move – **for the lead: KU 117, 118, 168 → `קודקוד?`**); *ḫatukešš-* `נעשה נורא`;
*kištanu-* `כיבה`; ŠÀ.GAL `מספוא` (UH); *iškiya-* `מרח` (UH); *ḫališšiya-* `ציפה`; BUBŪTU `*סרן*`; *ḫaršiḫarši-* `סערות־הרעם`;
*ḫeu-* `גשם`; *want-* `לוהט`; É.ŠÀ *šešuwaš* `חדר המשכב` (licensed *šeš-*); *ḫandai-* `ערך`, *tiššai-* `התקין`; Šeri/Šerišu
one Hebrew `שֵׁרִי`, Tella `תֶּלָּה`, Mount Imgarra `אִימְגַּרָּה`; *ḫilammar* `בית־השער`; *gipeššar* `אַמָּה` (= AMMATU);
UNŪT MÈ `כלי המלחמה`; *maniyaḫḫ-* `הפקיד` (vocalization trap `מנו` avoided); *tetḫai-* `רעם`, *tetḫeššar* `רעם`; *ḫan-* `שאב`;
*katkattinu-* `הרעיד`; *weḫ-* `הסתובב` (as HE); *pargatar* `גובה`; *ištapp-* `כיסה` (as HE); GAŠAN `גבירה`; SUḪUR.LA₅
`משרתות`; *šuḫḫa-* `גג`; *wakkariya-* `חסר`; *ešuwaštati* `נשב`; *genzu dai-* `שם רחמים` (3.1:100; **HE has *genzuwai-* `חס`**);
*annalla-* `ישן`, *dadalla-* / *ḫuḫadalla-* `של האבות` / `של אבות־האבות`, É NA₄KIŠIB `בית החותם`, *šai-* `חתם`; *kuwašš-*
`נשק` (3.1:131–132, Ps 2:12); *patalḫa-* `כף רגל` (KU 207 `סוליה`); *ḫila-* `חצר`; *weda-* `בנה`; GIG `כאב`; *akkant-* `מת`,
*akkatar* `מוות`; SAḪAR `אבק` (`עפר` avoided as the Laws reserve it; Gen 3:19 in the note); *palwai-* `הריע`; *uwai-* `געה`;
*tuliya-* `אספה` (as HE); *ḫaliya-* `כרע`; *tetana-* `שיער`; *ešša-* `עשה`; NA₄ NUNUZ `חרוז`; KI.MIN `וכו'`; LÚ-*nili* `כגבר`;
NÍG.GIG `כָּבֵד` (vocalized), *ḫaḫri-* `ריאות`, ÉLLAG `כליות`; AN.BAR `ברזל`; *ḫurki-* `גלגל`; *tiyarit-* `*גלגלים*` (HPM
"Spindel").

**5. Gates and names.** §H2 Ḫebat `ḫe[bp]at|ḫe[bp]add` missed *ḫepadun* (3.1:35): **changed to `ḫe[bp]a[td]`** (tested).
Escapes with reasons: `יראה` "he will see" (2:64, 2:66; the *au(š)-* homograph, as part 1); `הארז` (2:107: GIŠ.ERIN broken,
the licence misses it). Gate proposals of part 1 stand (GI `קנה`, `ḫāli`, `šippanz`, `ירא` homograph, F8 imperative).

**6. Cruxes.** 2:43 *walliwalli-* (HPM "die Ungestüme?"); 2:90 *arkuwai-*; 2:101 *kariyašḫa-*; 2:119–121 the chariot parts;
3.1:24 *šargann-*; 3.1:35 *arai-*; 3.1:98 *wašdumati*; 3.1:133 *ḫulḫuliya-*; 3.1:208 *arušuwaru*; 3.1:225 *weḫ-* with an object
(HPM "drehte … die Schulter"); 3.1:252 *gullušši-*; 3.1:254 *āšma* (HPM "einst"; KU 46 `ראשונה`); 3.1:264 *uwai-*; 3.1:265
*gagaštiya-*; the order of fragments 4–10 (HPM's).

**7. Parallels for the index.** Job 2:13 (2:61: sitting on the ground); Lam 3:48 (2:62: tears like canals); Isa 14:13 (2:56
Ḫazzi = Zaphon; 3.1:276 "I will go up to heaven, to kingship"); Ps 115:5–6 (2:99: eyes that do not see, ears that do not
hear); Exod 16:16 (2:105: GULGULLATU [cognate]); Gen 11:4 [divergence] (3.1:30); Judg 17:6 (3.1:85: "no king in heaven"); Isa
10:15 (3.1:142: the saw); Ps 2:12 (3.1:132: kissing the feet); Gen 1:6–7 [divergence] and Th. 176–181 (3.1:219, 3.1:234:
heaven and earth cut apart); Gen 3:19 (3.1:252: the dead as dust).

### Round 8 run 5, translator 2, LA SI
Drafted 2026-11-14: `annotated-LA.rtl.md` (LA 1:1–6:8, all 223 clauses) and `annotated-SI.rtl.md` (SI 1:1–6:15, all 193),
with `translation--intro-LA.rtl.md` and `translation--intro-SI.rtl.md`. `verify LA --strict` 0, `verify SI --strict` 0;
`check_bible_quotes.py` 0 on all four files. HPM's German was read after each text was drafted (LA in two blocks, SI in one);
every adopted correction is in a **תרגומים** bullet (LA 1:16, 1:24, 1:42, 1:47, 1:84–85, 1:94, 1:100, 1:127, 1:144, 1:147,
1:153, 1:155, 3.2:8; SI 1:1, 1:9, 2:4, 2:5, 2:37, 2:38, 2:55, 2:56, 2:58, 2:60, 2:66, 4:8, 4:11, 4:12, 5:4, 5:22, 6:4, 6:11).
No review passes by a second reader yet; `translation-LA/SI.rtl.md` not built (the build of the shared `translation.rtl.md`
is the coordinator's).

**1. Pre-set rows (M4) kept.** {D}LAMMA `אֵל הַמָּגֵן` (vocalized at its first line, LA 1:13; `אֵל` vocalized everywhere as a
trap; the note there names Kurunta, the god of the countryside and the hunt; also KU 244's `אֵל הַמָּגֵן שֶׁל הַבָּר`).
KÙ.BABBAR as the hero `כֶּסֶף` (no article; vocalized at the first occurrence in each fragment: SI 1:7, 2:21/2:23, 4:2,
5:9/5:10, 6:6). **Title:** the skeleton's `שירת הכסף` is `שירת כֶּסֶף` (the name has no article); LA's title is `מלכות אֵל
הַמָּגֵן (CTH 343)` (M4 rejects `LAMMA` in Latin letters: **the tool's own title for LA, `שירת אֵל הַמָּגֵן: מלכותו של
LAMMA`, should change**, and "שירה" is not attested for LA – no colophon survives).

**2. Fixed strings (copy byte for byte).**
| Hittite | Hebrew | Lines |
|---|---|---|
| *INA* MU 9.KAM X *nepiši* LUGAL-*uš ēšta* | `תשע שנים היה אֵל המגן מלך בשמים.` (KU 14 `תשע שנים ספורות היה אללו מלך בשמים.` with *kappuwant-*) | LA 1:45 |
| *aši kwin* {D}LAMMA-*an nepiš(i)* LUGAL-*un iyawen* | `את אֵל המגן ההוא, אשר עשינו אותו למלך בשמים –`; with *=ma*: `ואילו את אֵל המגן, אשר עשינו אותו למלך בשמים –` | LA 1:83, 1:111 |
| *apāš* GIM-*an :niwaralliš* / KUR.KUR.MEŠ-*ya QĀTAMMA :niwaralatta* (M2 analogy) | `כמו שהוא *עוין* –` / `כך גם הארצות נעשו *עוינות*,` | LA 1:84–85 = 1:112–113 |
| *namma* DINGIR.MEŠ-*aš* NINDA.GUR₄.RA *išpanduzzi UL kuiški pāi* | `ועוד לָאֵלִים לחם עבה (ו)נסך אף אחד לא נותן!` | LA 1:86 = 1:114 |
| *īt=kan kattan dankuwai taknī* | `"לך מטה אל [האדמה] האפלה!` (SI 5:3 `"לך מטה [אל האדמה האפלה]!"`) | LA 1:104, SI 5:3 |
| *nu=tta uddār kwe temi* | `ואת הדברים אשר אני אומר לך –` (UL 1:130) | LA 1:105 |
| *nu=wa=mu uddār ištamaš* | `ושמע את דבריי:` (F33) | LA 1:108, 1:137 |
| *wannummiyaš* DUMU-*aš* | `הילד היתום`; *zik=a … anzel iwar wannummiyaš* DUMU-*aš* `גם אתה – כמונו – ילד יתום!` | SI 4:2–4:19 |
| *kuwat=wa=naš walḫiškeši / kuwaškeši* | `מדוע [אתה מוחץ אותנו]?` / `ומדוע אתה תוקף אותנו?` (4:17–18 the same words, quoted) | SI 4:4–5, 4:17–18 |
| the months (*ITU n pāer … ITU 10 tiyazzi*) | `החודש הרביעי הלכו, … [והחודש העשירי צועד].` (KU 268–271 in the singular `הלך` / past `צעד`) | SI 2:8–2:10 |
| *išḫaḫru parā PA₅.ḪI.A-uš mān arš-* | `ודמעותיו זורמות החוצה כמו פלגים.` (UL 2:62, copied) | SI 2:12 |
| *1-anki=at šarrer* | `ובבת אחת [חצו],` (HE 1:92, UL 1:159) | SI 2:63 |
| EGIR-*pa* X *memiškiwan dāiš* with a word between | `החל לומר את הד[ברים] בחזרה אל אמו:` (F30 fires, not F31: see 5) | SI 4:10 |

**3. New renderings (first line).** LA: GAG.Ú.TAG.GA `חץ` (1:13); UBUR `דד` (1:14, = Sum. *ubur*); GABA `חזה`; *šalwai-*
`*חדר*` (1:14, 1:16); *tiyarit-* `*גלגלים*` (as UL); ZAḪḪIRU `*זַחְחִיר*` (HPM "Opferschale?"); *ḫaliya-* mid. of a wheel `נע`
(1:17, as HL2 198.5); KIR₄.TAB.ANŠE `רסן` (1:27–1:35); *šešḫa-* `קבע` (as KU); *šarganiya-* `*נקרע*` (as UL 3.1:24; HPM "erhob
sich"); UDU sg. `שה` (as HL1 458); *šar(a)war* `*סערה*`; UR.BAR.RA `זאב`, NÍ.ZU `גנב` (as the Laws); ZÌ.DA `קמח`, BA.BA.ZA
`דייסה`; ***kuwašk-* "kiss" `נשק` (LA 1:47, HPM) but "beat" `תקף` (SI 4:5, 4:18, as LI 1:61): a split by sense – the lead
should settle *kuwašk-* across LI, LA, SI**; *tawal*, *walḫi* transcribed `תַּוַל`, `וַלְחִי`; Ì.NUN `חמאה` (as TE 144);
*ašk-* `שער`; *ḫari-* `עמק`; *lalḫuwai-* `שפך`; *šuwaru* `במלואו`; *āšma* `הֵן` (M3 split); *ḫuḫḫa-* `אבות־אבות`; *ḫink-*
`הרכין (ראש)` (imperative `הרכן`, 1sg `אַרְכִּין`); NINDA.GUR₄.RA `לחם עבה` (AS); *išpanduzzi-* `נסך`; *walliwalli-*
`*עצום*` (UL 2:43 `*בעוצמה*`); *niwaralli-* / *niwarala-* `*עוין*` / `נעשה *עוין*` (HPM "feindselig"); *ḫatrai-* `הודיע`
(1:91, 3.2:3; SR *ḫatreššar* `הודעה`); *tittanu-* `העמיד`, *arḫa tittanu-* `הדיח` (1:110); *kartimmiyanu-* `הִזְעִים` (from
*kartimmiya-* `זעם`); *ninink-* `עורר` (1:116, 3.1:6; HPM "aufscheuchen"); *taknaš ḫuitar* `חיות האדמה` (M3: *taknaš*
`האדמה`; Gen 1:25 `חַיַּת הָאָרֶץ` in the apparatus only); *iškiš-* / *išḫiš-* `גב` (as AZ); *ikdu-* `*שוק*` (vocalized
`הַשּׁוֹק`, HPM "Unterschenkel"); *mark-* `פירק` (as IN 7.3); *išpar-* `פרש` (as AS; HPM here "traten nieder"); *zuwa-*
`מזון`. SI: *mal* `תבונה` (KU 228); *mišriwatar* `הדר`; *ḫandatar* `השגחה`; *ḫattant-* `חכם`; *wannummiya-* `יתום`
(no Hittite gate; Egyptian tfn, Ugaritic *ytm* have their own); *paḫḫur* `אש`; *ḫanneššar* `דין` (`משפט` avoided);
*attaišši* (Hurrian) `אב`; *ḫuinu-* `הריץ` (as TE 16, PU 48); *ḫarnamniya-* `הסעיר`; *waḫanna* `להסתובב` (the root of *weḫ-*);
BÚN `רעם`; LAM.GAL `*בטנה*` (HPM "Pistazie"); ***patalḫa-* `כבל־רגליים`** (HPM "Fußfessel"; KU 207 has `סוליה?`, UL `כף רגל`
of the body part – **for the lead: KU 207 → `כבל־רגליים?`**); *nanna-* `דחק` (KU 277 `העביר?` – one verb wanted); *karš-*
`כרת`; MÚ.SAR `גן`; Ú.SAL `אחו` [2026-12-23: `כַּר`, `../renderings.md` H10]; *teriya-* `*התריס*` (HPM "trotzen"); *ḫazzikk-* `חבט` (HPM "einprügeln"; `מכה` reserved);
*weya-* "weep" `בכה` (SI 4:8–9; KU 146 `צעק` of Kumarbi in pain: a split by sense); *nakkiyatar* `כובד` (KU 79); *mari-*
`רומח`; *kaniniya-* `התכופף`; *lalukkima-* **`מקורות האור`** (not `מאורות`: Gen 1:16 stays in the apparatus);
*maniyaḫḫ-* "govern" `ניהל` (UL `הפקיד` "entrust": a split by sense); *zuppari-* `לפיד`; *aššiyatar* `אהבה`; *kuwaya-*
`פחד` (`ירא` is *naḫḫ-*'s); *peḫute-* `הביא`.

**4. Names.** All from §H2 / M1 (Kubaba, Izzummi, Našalma, Ninurta, Nara, Napšara, Ḫupešna, Duddulla, Urkiš, Abzuwa); no new
rows. Duddulla (LA 1:89) has no §H2 row (M1 only) – harmless.

**5. Tool bugs (escaped or worked around, never written around in the Hebrew).**
- **LA 1:82: the base has an empty composite.** HPM's composite `eḫu EGIR-pa pāweni` was read by the converter as a
  manuscript named "--" (`data LA 1:82` shows `ms -- : eḫu EGIR-pa pāweni`). The entry keeps the empty backticks (so `verify`
  passes) and the הערות give the composite; please fix the converter and the skeleton.
- **The law table's Ḫatra name row (`ḫatr…`) reads the verb *ḫatrai-* "send word"** as the town `חַתְרָה` (LA 3.2:3
  *ḫatrāši*; escaped `[היתר שם: …]`). Anchor it to `{uru}ḫatr`.
- **A gate does not see a word inside a restoration** (known): `ירא` at SI 2:37, 2:42 (*nāḫi* restored), escaped
  `[היתר שער: …]`.
- **F30 fires when a word stands between EGIR-*pa* and *memiškiwan dāiš*** (SI 4:10 *EGIR-pa anni=šši memiškiwan dāiš*):
  rendered `החל לומר … בחזרה`, which is also the most literal; F31's regex could allow one word between.
- **§H3 `קרבו` (Lev 18) blocks "his battle"** (*zaḫḫai-* + poss., SI 1:5): written `הקרב שלו`; harmless, but the gate could
  exempt the noun.

**6. Cruxes.** LA 1:16 ZAḪḪIRU and *tiyarit-* (chariot parts? HPM "Opferschale?"); 1:24 *šarganiya-* (torn / rose);
1:46–1:47 *šar(a)war* "storm?"; 1:47 *kuwašk-* "kiss" or "strike"; 1:49–1:50 the two *dāi* (put / take); 1:79 statement
(HPM, ironic?) or rhetorical question (ours); 1:84–85 *niwaralli-* (Luwian; "hostile"?); 1:93–95 2nd or 3rd person (HPM 3rd);
1:100 *kappuwai-* "count" or "care" (HPM); 1:106 Nara Napšara as one god ("my brother"); 1:110 Ea's preterite "I deposed
him" before the deposition; 1:141, 1:147 *ikdu-*; 1:153 *pandu* "henceforth" (ours, as KU 156) or a verb (HPM). SI 1:3–1:6
(comparatives of praise); 2:4 "stone of Ḫupešna" = alabaster (HPM); 2:5 IM wind or Storm-god (HPM); 2:23 *kuen-* "kill"
(the mother to her son); 2:26 Hurrian *attaišši*; 2:37–2:42 which god Silver must fear (Kumarbi, 2:42); 2:47 *waḫanna*;
2:55, 2:66 *nakki-* "in honour?"; 4:12 *teriya-*; 5:21 NÍ.TE-*it* "with your body" = "yourself" (HPM).

**7. Parallels for the index.** LA: 2 Kgs 17:1 [equivalent] (1:45: nine years of reign; KU 14); Lev 26:6 (1:46: no wild
beasts in the blessed years); Joel 4:18 (1:55: the land flowing with drink); Isa 14:13, Ezek 28:2 (1:79: the king who exalts
himself over the gods); Qoh 10:20 (1:80: the words carried to the ruler by the air); Deut 32:15 (1:86: plenty that makes one
forget the god; Ea's argument, cf. HE); Gen 1:25 (1:116: the animals of the earth, `חיות האדמה`). SI: Exod 15:1 and UL 1:4
(1:7: "I sing"); 1 Sam 1:20 (2:8: the months of pregnancy, KU 268–271); Lam 3:48 (2:12 = UL 2:62); 1 Sam 2:7 (2:40: the god
who brings down the high and raises the low); Judg 11:1–2 (4:6: the son mocked for his birth – Jephthah, in words only);
Isa 14:12 and KU 34 (5:11: the heavenly bodies pulled down); Gen 1:16 (5:17: the two great lights; `מאורות` not in the line).

## Progress
- 2026-11-14: independent review (Round 8 run 5, reviewer B) – LA: 18 lines changed (1:30, 1:35, 1:40, 1:46, 1:51, 1:76, 1:86, 1:91, 1:106, 1:121, 1:134, 1:137, 2:6, 2:10, 2:16, 4:8, 5:7, 6:4): brackets by the partial-restoration rule (no bracket splitting a stem: `הר[סן`, `ל[א`, `[אות]ם`, `[בשמ]ים`; restored stems bracketed: `[מקריבים]`, `[לפני]`, `ו[עוד] … [אף אחד]`, `[דברי] אֵאָה`), 1:91 "בידו" → `ו(בידו)` (added word), 1:137 F33 `:`, 1:46 *šārāuwar* sg., 1:51 `שָׂם` vocalized, 2:10 a translator restoration moved to `( )`, 6:4 LÚ `איש?` (omitted); 1:47 פירוק (*kuwaš(š)-* "kiss" as UL 3.1:131, a homonym, not a split). Notes, headings and intro: `שולח` (*uiya-*) → `משגר`, `חטא`, `תהום`, `בעל`, `מדבר`, `להכות` out; 1:35 note `כבש` → `שה` (UDU).
- 2026-11-14: independent review (Round 8 run 5, reviewer B) – SI: 24 lines changed (1:4, 1:5, 1:6, 1:7, 1:11, 1:12, 1:15, 2:26, 2:31, 2:37, 2:53, 2:56, 2:78, 2:88, 4:2, 4:8, 4:10, 4:16, 5:9, 5:11, 5:12, 6:10, 6:12, 6:13): brackets by the partial-restoration rule (endings or signs restored → no bracket: `הנעים?`, `רצו?`, `יודעים?`, `החכם`, `מטה`, `השמים`, `במקל`, `אותו`, `מול?`; restored stems bracketed whole: `[חכמתו]`, `[בחזרה]` (4:10 EGIR]-pa), `[תפס בידיים]`, `[… את הדברים]`), omitted words (2:37 *zik* `[אתה יְרָא]`, 4:8 *n=aš* `והוא`), added copula to `( )` / out of `[ ]` (2:26, 2:31); notes and intro: `מכה`/`היכה`/`להכות` (*walḫ-* is `מחץ`) out, `שם מדבר`, `נושא השיר`, `ובעליו`, `בעלת` out.
- 2026-11-14: Round 8 run 5, translator 2: LA 1:1–6:8 (223) and SI 1:1–6:15 (193) drafted, with their intros; `verify LA SI --strict` 0; no review passes yet.
- 2026-10-30: translator 2, part 2: UL 2:1–10:10 drafted (no review passes yet); UL complete.
- 2026-10-30: translator 2, part 1: KU 1–296 and UL 1:1–1:253 drafted (no review passes yet).
- 2026-10-30: base secured, renderings fixed, brief written (the coordinator).
- 2026-10-31: review pass (a) fidelity – 36 lines changed (IL 115, 120, 128; HE 1:12, 1:33, 1:61, 2:5, 3:7, 4:17, 4:18, 4:20, 5:21, 6:8, 6:23, 7:10, 8:3, 8:20, 8:21, 8:30, 8:32, 8:39, 11:3, 16:8, 20:4, 20:10, 20:19, 21:9, 27:18, 27:23; KU 64, 117, 118, 125, 141, 168, 272).
- 2026-10-31: review pass (a) fidelity – 51 lines changed (UL 1:7, 1:14, 1:18, 1:20, 1:50, 1:79, 1:82, 1:103, 1:104, 1:107, 1:112, 1:113, 1:116, 1:118, 1:123, 1:133, 1:134, 1:141, 1:147, 1:150, 1:174, 1:188, 1:190, 1:192, 1:199, 1:208, 1:209, 1:243, 2:12, 2:42, 2:62, 2:64, 2:66, 2:153, 2:156, 3.1:45, 3.1:46, 3.1:92, 3.1:113, 3.1:137, 3.1:147, 3.1:166, 3.1:168, 3.1:175, 3.1:179, 3.1:214, 3.1:225, 3.1:226, 3.1:232, 3.1:279, 3.1:284). Mostly brackets: restored words (dāiš, EGIR-pa, GIM-an, the restored verb or enclitic pronoun) left unbracketed, or the bracket on a preserved word; also 1:103 ("לו" not in the line → ( )), 1:123 ("מי" carried over from 120 → ( )), 3.1:92 ("על" added → ( )), 3.1:214 ("אתה" → ( )), 3.1:232 (*apiz* rendered twice), 3.1:113 (pl. for 3sg *tiyat*), 3.1:147 (name typo).
- 2026-10-31: review pass (b) consistency – 12 lines changed (KU 50, 51, 276; UL 1:115, 1:125, 2:160, 3.1:41, 3.1:87, 3.1:254, 3.1:262, 3.1:278, 3.2:15). Unified: *zinna-* `סיים` (KU 50), *memai-* `לומר` (KU 51), *malai-* `אישר` (KU 276 = HE 4:10), *išḫuwai-* `זרה` (UL 1:115, 3.1:278, 3.2:15: as the rituals and TE 168; `פיזר` is the rituals' *šuḫḫai-*), *ḫulla-* `הביס` (UL 3.1:254), the epithet in the Hittite order `אֵל הסערה של קוּמֶּה, המלך הגבור` (UL 1:125, 3.1:262, as HE 1:60, 20:14); UL 3.1:41 `מדב[רים` → `אומרים (עליו)` (the reserved word escaped the gate through the bracket); Tašmišu ★ vocalized in half-brackets (UL 2:160, 3.1:87). Splits kept: renderings M3.
- 2026-10-31: review pass (c) Hebrew – 6 lines changed (IL 23: the apodosis without `ו`, "אם אשכב עמך, / אבוא ואעשה"; HE 2:5 `מְגַדְּלִים` vocalized (not "towers"); HE 9:23 `איכשהו` → `בדרך כלשהי` (register); KU 68 `הֱיֵה חַי`, KU 124 `וְאַחַר`, KU 231 `לְהָרִים` vocalized), and 33 `## ` headings (IL 9, HE 8, KU 16): reserved/gated words out of the headings (`גורל` IL §30″, HE 12; `מדבר` KU §10′, §21″; `כועס` KU §25‴; `לקרב` IL §23′, KU §20″; `נושא` for *dā-* IL §20′; `שולח` for *uiya-* HE §8‴; `החידקל` for Aranzaḫ KU §17′), headings that misread the line (IL §4 `שלושת הדודים` after §H8; HE 5 – the guest, not Ištar, does not eat), and `אֵל` / `הָאֵלִים` / `אָנוּ` / `הָרָה` vocalized in headings; IL 8–17 untouched (dossier identical); intros written (`translation--intro-IL/HE.rtl.md`, `translation--intro.rtl.md` here; `translation--intro-KU.rtl.md`, `translation--intro.rtl.md` in `2-מחזור-קומרבי/`), checked against the H3/H4 gates (no hit) and `check_bible_quotes.py` (0).
- 2026-10-31: review pass (c) Hebrew (UL) – 12 lines changed (UL 1:48 `חַזֵּק` vocalized, "make them strong"; 1:50/1:58 the sea's inner message in `'…'`; 1:116, 2:12, 3.1:42, 3.1:272, 3.1:289 closing quotes; 2:120 `הָעַזִּים` (not "goats"); 3.1:170, 3.1:198 `הֱיֵה חַי` as KU 68; 3.1:200 `אל אופלורי (ברכת) חיים`), and 29 `## ` headings: reserved words out (`שולח` for *uiya-* §10″ and 3.1 §3′ → `משגר(ת)`; `מדבר` 2 §14⁵ → `פונה`; `לקרב` 2 §13⁵ → `אל הקרב`), headings that contradicted their lines (3.1 §28⁶ `הבסתי אותו – … היאבקו בו`; §31⁶; §33⁶ `אני שם לו שם`; 3.2 §4‴ `ילך`; the second "§8″" at 3.1:80 is mid-§7″ → `§7″ (המשך)`), `קוּמֶּה`, `תַּשְׁמִישׁוּ`, `אֵל` / `הָאֵלִים` vocalized in headings; intro written (`translation--intro-UL.rtl.md`), checked against the H3/H4 gates (no hit) and `check_bible_quotes.py` (0).

## Part KU: parallels index (the Song of Emergence, CTH 344)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-KU.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 9 | `karū=ššan karūil[iy]aš MU{ḪI.A}-aš {d}alaluš AN-ši LUGAL-uš ēšta` | לפנים, בשנים הקדמוניות, אֲלַלוּ היה מלך בשמים. | – | [equivalent] | הסיודוס, תולדות האלים 154–156 – בדורות האלים היווניים "שמים" (אורנוס) הוא המלך הראשון, ואילו כאן קודם לו אללו. רצף המלכים – אללו, אנו (= "שמים" בשומרית ובאכדית), קומרבי, אל הסערה – מקביל לרצף היווני שמים, קרונוס, זאוס, והוא הסיבה שרוב החוקרים רואים בשיר החורי … |
| 13 | `NAG-naš=a=šši=kan GAL{ḪI.A}-uš ŠU-i=šši zikkezzi` | ואת גביעי המשקה – בידו שם. | – | [absent] | בהסיודוס אין שירות: אורנוס, קרונוס וזאוס אינם משרתים זה את זה לפני ההדחה. |
| 18 | `n=an5=kan GAM-tanda dankuwai taknī ⸢pait⸣` | והלך מטה אל האדמה האפלה; | – | [divergence] | הסיודוס, תולדות האלים 729–731 – הטיטאנים המובסים כלואים "מתחת לאופל הערפילי" בטרטרוס; כאן המלך המודח יורד בעצמו אל העולם התחתון, ושם יושבים "האלים הקדמונים" (2–3). |
| 18 | `n=an5=kan GAM-tanda dankuwai taknī ⸢pait⸣` | והלך מטה אל האדמה האפלה; | – | [equivalent] | השאול המקראית – המלה אינה באה בשורה (שמורה). |
| 35 | `paršinuš=šuš wakkiš` | נשך את מָתְנָיו, | בראשית ט:כב | [divergence] | בראשית ט:כב `וַיַּרְא חָם אֲבִי כְנַעַן אֵת עֶרְוַת אָבִיו` (בראשית ט:כב) – הבן הפוגע באבר אביו; בבראשית רק ראייה (והקללה נופלת על כנען), כאן נשיכה ובליעה. |
| 35 | `paršinuš=šuš wakkiš` | נשך את מָתְנָיו, | – | [equivalent] | הסיודוס, תולדות האלים 180–181 – קרונוס קוצר במגל את מבושי אביו שמים; כאן בשיניים, ובמקום להשליך – בולע (37). |
| 37 | `mān {d}kumarbiš ŠA {d}anu LÚ-natar katta pašta` | כאשר קומרבי בלע מטה את גבריותו של אָנוּ, | – | [divergence] | הסיודוס, תולדות האלים 459, 467 – קרונוס בולע את ילדיו, כדי שלא יקום מהם יורש; קומרבי בולע את זרע אביו המודח, ודווקא בבליעה הוא מתעבר ביורש. |
| 72 | `KI-aš=mu GURUŠ-tar=šet pāi` | הארץ תיתן לי את עלומיה, | – | [divergence] | הסיודוס, תולדות האלים 504–506 – בני שמים נותנים לזאוס את הרעם, החזיז והברק, וכך הוא מולך; כאן כל דור נותן ליורש את תכונתו. |
| 118 | `nu=war=aš=ši=šta šarā tarnaz=šit wet {d}KA.ZAL-aš UR.SAG-iš ⸢LUGAL-uš⸣` | ומקודקודו? יצא מעלה קַזַל, המלך הגבור." | – | [equivalent] | הסיודוס, תולדות האלים 886–890, 924 – זאוס בולע את מֵטִיס ההרה, ואַתֵנָה נולדת מראשו: אל שבלע ונעשה הרה, ובנו (בתו) יוצא מן הראש. |
| 118 | `nu=war=aš=ši=šta šarā tarnaz=šit wet {d}KA.ZAL-aš UR.SAG-iš ⸢LUGAL-uš⸣` | ומקודקודו? יצא מעלה קַזַל, המלך הגבור." | בראשית ו:ד | [equivalent] | "המלך הגבור" – UR.SAG (`גבור`) הוא כינויו הקבוע של אל הסערה (M2); השוו `הֵמָּה הַגִּבֹּרִים` (בראשית ו:ד) – רק בצליל המלה, לא במוטיב. |
| 127 | `[nu=war=a]n arḫa ⸢ētmi⸣` | [ואות]ו אוכל לגמרי! | – | [equivalent] | הסיודוס, תולדות האלים 459, 467 – קרונוס בולע את ילדיו בזה אחר זה, מחשש שאחד מהם יירש את מלכותו. אצל הסיודוס האם מסתירה את התינוק; כאן אאה הוא שמתמרן את קומרבי. |
| 143 | `[{NA4}kunkunuzz]iš=ma {d}kumarbi KAxU-i=⸢šši anda?⸣ ZU9{ḪI.A}-uš [ ... ]` | ואילו [הבזל]ת – בתוך פיו של קומרבי – את השיניים […] | – | [equivalent] | הסיודוס, תולדות האלים 485–487, 497 – במקום זאוס התינוק נותנים לקרונוס אבן עטופה, והוא בולע אותה, ואחר כך מקיא אותה ראשונה. כאן קומרבי מבקש לאכול את הילד, ואבן הבזלת שוברת את שיניו; האבן (*kunkunuzzi-*) היא גם החומר שממנו ייוולד אוליקומי (UL). |
| 157 | `nu=wa=tta [{LÚ.MEŠ}ḫappin]ānteš UR.SAG{ḪI.A}-uš EN{MEŠ}-uš GU4{ḪI.A}-uš [UDU{ḪI.A}-uš ḫukk]iškandu` | ולך – [העשיר]ים, הגבורים, האדונים – שוורים [וצאן ישח]טו! | בראשית כח:כב | [equivalent] | בראשית כח:כב `וְהָאֶבֶן הַזֹּאת אֲשֶׁר שַׂמְתִּי מַצֵּבָה יִהְיֶה בֵּית אֱלֹהִים` (בראשית כח:כב) – אבן שנעשית מקום פולחן ומנחות. |
| 157 | `nu=wa=tta [{LÚ.MEŠ}ḫappin]ānteš UR.SAG{ḪI.A}-uš EN{MEŠ}-uš GU4{ḪI.A}-uš [UDU{ḪI.A}-uš ḫukk]iškandu` | ולך – [העשיר]ים, הגבורים, האדונים – שוורים [וצאן ישח]טו! | – | [equivalent] | הסיודוס, תולדות האלים 498–500 – זאוס קובע את האבן שהקיא קרונוס בפִּיתוֹ, "להיות אות לימים יבואו, פלא לבני אנוש"; האבן בדלפי (ה*אוֹמְפָלוֹס*) הייתה מושחת בשמן. |
| 228 | `[ ...? kwi]tki šalli māl KUR-e mašiwan` | [… מש]הו: תבונה גדולה, כמידת הארץ. | מלכים א ה:ט | [equivalent] | `וְרֹחַב לֵב כַּחוֹל אֲשֶׁר עַל שְׂפַת הַיָּם` (מלכים א ה:ט) – חכמה שמידתה כמידת הארץ. |
| 262 | `[nu ḫatt]ātar ANA ZI-ŠU dāš` | [וחכ]מה לקח אל נפשו. | בראשית ח:כא | [equivalent] | `וַיֹּאמֶר יְהוָה אֶל לִבּוֹ` (בראשית ח:כא) – האל המתכנן בתוכו; `נפש` לפי F32. |
| 274 | `n[u(-)? ... ] DUMU{MEŠ}-uš ḫašta` | ו[…] בנים ילדה. | – | [equivalent] | הסיודוס, תולדות האלים 183–185 – הארץ מקבלת את טיפות הדם של המבושים הקצוצים של שמים, ויולדת את האריניות ואת הגיגנטים. כאן הארץ הרתה (כנראה מזרעו של קומרבי או מן האבן) ויולדת בנים. |
| 274 | `n[u(-)? ... ] DUMU{MEŠ}-uš ḫašta` | ו[…] בנים ילדה. | בראשית ו:ד | [divergence] | בראשית ו:ד `וְיָלְדוּ לָהֶם` (בראשית ו:ד) – לידות של עולם האלים; בבראשית בני האלוהים ובנות האדם, כאן אלים וארץ. |


## Part UL: parallels index (Ullikummi, CTH 345.I)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-UL.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1:4 | `ḫūmantaš DINGIR{MEŠ} addan {d}kumarbin išḫamiḫḫi` | את אבי כל הָאֵלִים, את קוּמַרְבִּי, אשיר. | שמות טו:א | [equivalent] | הסיודוס, תולדות האלים 1 ו־105 – פתיחת שיר שמכריזה על נושאו (המוזות, "הללו את גזע בני־האלמוות"); כאן הזמר שר על אל אחד, "אבי כל האלים". השוו `אָשִׁירָה לַיהוָה` (שמות טו:א) – אותה פתיחה בגוף ראשון. |
| 1:5 | `{d}kumarbiš=za ḫat<ta>tar ZI-ni peran daškezzi` | קומרבי לוקח חכמה אל נפשו, | בראשית ח:כא | [equivalent] | `וַיֹּאמֶר יְהוָה אֶל לִבּוֹ` (בראשית ח:כא) – האל מתכנן בתוכו; כאן "לקח חכמה אל נפשו": החכמה היא תחבולה. |
| 1:14 | `IN[A GÌR{MEŠ}-ŠU=ma=za] {KUŠ}E.SIR{ḪI.A}-uš liliwanduš IM[{MEŠ}-uš] šarkuet12` | [ולרגליו] נעל נעליים – את הרוחות המהירות; | תהלים קד:ג | [equivalent] | `הַמְהַלֵּךְ עַל כַּנְפֵי רוּחַ` (תהלים קד:ג) – אל המהלך על הרוח. הסנדלים המעופפים של הרמס ביוונית – מוטיב משותף, בלי זיקה. |
| 1:100 | `[n=an=kan ANA {d}k]um[arbi g]inuwaš ḫalāe[r]` | [ואותו על] ב[רכי] קו[מרבי] *נדנדו*. | בראשית נ:כג; בראשית ל:ג | [equivalent] | `גַּם בְּנֵי מָכִיר בֶּן מְנַשֶּׁה יֻלְּדוּ עַל בִּרְכֵּי יוֹסֵף` (בראשית נ:כג); `וְתֵלֵד עַל בִּרְכַּי` (בראשית ל:ג) – הנחת הילד על הברכיים כהכרה בו כבן. כאן *genu-* – "ברך" ממש (השוו את "מתניו" בשירת ההתהוות, KU 35). |
| 1:105 | `kwit=wa=šši=kan ŠUM-an [teḫḫi?]` | "איזה שם [אשים] לו? | – | [equivalent] | נתינת שם לילד בפי האב, עם פירוש השם – כמו בשמות בני יעקב (בראשית כט–ל): השם הוא ייעוד. |
| 1:109 | `nu=war=aš=kan nepiši [LUGAL-izna]nni UGU paiddu` | וילך מעלה אל השמים, [אל המלכו]ת! | ישעיהו יד:יג | [equivalent] | `הַשָּׁמַיִם אֶעֱלֶה מִמַּעַל לְכוֹכְבֵי אֵל אָרִים כִּסְאִי` (ישעיהו יד:יג) – העלייה אל השמים כדי לתפוס את כסא המלכות. |
| 1:112 | `nu=war[=an e]zzan GIM-an arḫa puššaeddu` | ו[אותו] כמו מוץ יכתוש! | תהלים א:ד | [equivalent] | `כִּי אִם כַּמֹּץ אֲשֶׁר תִּדְּפֶנּוּ רוּחַ` (תהלים א:ד) – המוץ כתמונה של מה שנעלם בלי זכר. |
| 1:131 | `nu=mu uddanaš GEŠTU-an p[arā] lagān ḫar(a)k` | והטה לי אוזנך לדברים! | משלי כב:יז | [equivalent] | `הַט אָזְנְךָ וּשְׁמַע דִּבְרֵי חֲכָמִים` (משלי כב:יז). |
| 1:166 | `nu=war=an=kan ANA {d}upellūri ZAG-ni {UZU}ZAG.UDU-ni {GIŠ}ŠU.I tiyatten` | ועל כתפו הימנית של אוּפֶּלּוּרִי – (כמו) *חנית* – שימו אותו! | – | [equivalent] | הסיודוס, תולדות האלים 517–519 – אַטְלָס "אוחז בשמים הרחבים … עומד, בראשו ובידיו בלי לאות"; אופלורי הוא הענק החורי הנושא את השמים ואת הארץ (UL 3.1). מוטיב משותף, וזיקה היסטורית אפשרית. |
| 1:177 | `nu {d}[e]lalluš IGI{ḪI.A}-wa kar(a)pta` | ואנליל הרים את עיניו, | בראשית יח:ב | [equivalent] | `וַיִּשָּׂא עֵינָיו וַיַּרְא` (בראשית יח:ב) – אותה תנועה לפני ראייה; כאן *karp-* `הרים` (`נשא` שמור ל־*peda-*). |
| 1:204 | `nu=kan nepiši UGU É{MEŠ} karimnuš ku[n]tarrann=a anda wemiškezzi` | ובשמים, מעלה, את הבתים – את הקָרִימִּי ואת הקוּנְתַּרָּה – הוא מוצא. | בראשית יא:ד | [divergence] | `וּמִגְדָּל וְרֹאשׁוֹ בַשָּׁמַיִם` (בראשית יא:ד) – דבר הגדל מן הארץ עד השמים ומאיים על האלים; אבל אוליקומי אינו מבנה של אדם אלא בן־אל של אבן, והוא מאיים על מקדשי השמים עצמם. |
| 1:204 | `nu=kan nepiši UGU É{MEŠ} karimnuš ku[n]tarrann=a anda wemiškezzi` | ובשמים, מעלה, את הבתים – את הקָרִימִּי ואת הקוּנְתַּרָּה – הוא מוצא. | דניאל ב:לה | [equivalent] | `וְאַבְנָא דִּי מְחָת לְצַלְמָא הֲוָת לְטוּר רַב וּמְלָאת כָּל אַרְעָא` (דניאל ב:לה) – אבן שגדלה עד שמילאה את הארץ. |
| 1:204 | `nu=kan nepiši UGU É{MEŠ} karimnuš ku[n]tarrann=a anda wemiškezzi` | ובשמים, מעלה, את הבתים – את הקָרִימִּי ואת הקוּנְתַּרָּה – הוא מוצא. | – | [equivalent] | הסיודוס, תולדות האלים 820–825 – טִיפוֹאֶוּס, בן הארץ, המפלצת שקמה אחרי שזאוס גירש את הטיטנים, כדי לקרוא תיגר על מלכותו – המקבילה היוונית לאוליקומי. |
| 1:211 | `nepišaš {d}UTU-uš kalmaru[š] waḫnut` | אל השמש של השמים סובב את קרניו, | חבקוק ג:ד | [equivalent] | `קַרְנַיִם מִיָּדוֹ לוֹ` (חבקוק ג:ד) – קרני האור של האל. |
| 2:56 | `n=at=kan INA {ḪUR.SAG}ḫazziya šarā pāer` | והלכו מעלה אל הר חַזִּי. | ישעיהו יד:יג | [equivalent] | הר חזי – ג'בל אל־אקרע, הר כַּסִּיוֹס, ה*צפון* האוגריתי, משכן בעל; השוו `בְּהַר מוֹעֵד בְּיַרְכְּתֵי צָפוֹן` (ישעיהו יד:יג). זיקה גאוגרפית ממשית: אותו הר. |
| 2:61 | `[nu=za?] {d}10-aš dagan ešat` | [ו]אל הסערה ישב על הארץ, | איוב ב:יג | [equivalent] | `וַיֵּשְׁבוּ אִתּוֹ לָאָרֶץ` (איוב ב:יג) – הישיבה על הארץ באבל ובייאוש. |
| 2:62 | `nu=šši=kan išḫaḫru [par]ā PA5{ḪI.A}-uš mān aršanzi` | ודמעותיו זורמות [החוצה] כמו פלגים. | איכה ג:מח | [equivalent] | `פַּלְגֵי מַיִם תֵּרַד עֵינִי` (איכה ג:מח). |
| 2:99 | `[IG]I{ḪI.A}-wa=ma=war=aš dašuwanza` | ואילו בעיניו הוא עיוור, | תהלים קטו:ה; תהלים קטו:ו | [equivalent] | `עֵינַיִם לָהֶם וְלֹא יִרְאוּ` (תהלים קטו:ה); `אָזְנַיִם לָהֶם וְלֹא יִשְׁמָעוּ` (תהלים קטו:ו) – הפסל, האבן החירשת והעיוורת שאין בה חיים; כאן זו דווקא כוחה: אי אפשר לפתות אותה. |
| 2:105 | `kwitman=wa=šši ŠA SAG.DU GULGULLATU nāwi ḫatukišzi` | כל עוד גולגולת ראשו עוד לא נעשתה נוראה!" | שמות טז:טז | [cognate] | GULGULLATU – האכדית *gulgullatu*, קרובת `גֻּלְגֹּלֶת` (`עֹמֶר לַגֻּלְגֹּלֶת` (שמות טז:טז)) – דרך האכדוגרמה. |
| 3.1:30 | `nu {É}kuntarran ⸢É{MEŠ}⸣ DINGIR{MEŠ}=⸢ya⸣ [a]nda wemiškezzi` | ואת הקוּנְתַּרָּה וגם את בתי הָאֵלִים הוא מוצא. | בראשית יא:ד | [divergence] | `וּמִגְדָּל וְרֹאשׁוֹ בַשָּׁמַיִם` (בראשית יא:ד) – הדבר הגדל עד בתי האלים; כאן אין "ראש" ואין בנייה, אבן חיה ש"מוצאת" את המקדשים. |
| 3.1:85 | `nu=wa=kan nepiši šer LUGAL-uš NU.GÁL` | ובשמים, למעלה, אין מלך! | שופטים יז:ו | [equivalent] | `בַּיָּמִים הָהֵם אֵין מֶלֶךְ בְּיִשְׂרָאֵל` (שופטים יז:ו) – נוסחת התוהו של זמן בלי מלך; כאן בשמים. |
| 3.1:132 | `n=an patalḫuš 4-ŠU kuwašta` | ואותו – על כפות הרגליים – ארבע פעמים נשק. | תהלים ב:יב | [equivalent] | `נַשְּׁקוּ בַר` (תהלים ב:יב) – נשיקת הכפיפות; ובעיקר נשיקת הברכיים והרגליים כמחוות הכנעה בחצרות המזרח. |
| 3.1:142 | `[n]u=kan {URUDU}ardāla par[ā tiyandu]` | ואת מַשּׂוֹר הַנְּחֹשֶׁת – קד[ימה ישימו]! | ישעיהו י:טו | [equivalent] | `אִם יִתְגַּדֵּל הַמַּשּׂוֹר עַל מְנִיפוֹ` (ישעיהו י:טו) – המשור, כלי החיתוך. ראו 3.1:210–212: בו חתכו פעם את השמים מן הארץ. |
| 3.1:219 | `wēr=ma AN-iš! kuwapi teka[nn]=a {URUDU}kuruzzit arḫa kwerer` | ואילו כאשר באו, ואת השמים ואת הארץ במַחְתֵּךְ של נחושת חתכו זה מזה – | בראשית א:ז | [divergence] | `וַיַּבְדֵּל בֵּין הַמַּיִם אֲשֶׁר מִתַּחַת לָרָקִיעַ וּבֵין הַמַּיִם אֲשֶׁר מֵעַל לָרָקִיעַ` (בראשית א:ז) – הפרדת העליון מן התחתון בראשית העולם; כאן לא בדיבור ולא ברקיע, אלא בכלי חיתוך של נחושת, בידי אלים קדמונים, ועל גבו של ענק שלא הרגיש. `הבדיל` ו־`רקיע` שמ … |
| 3.1:234 | `nepiš tekann=a kwēz arḫa kwerer` | אשר בו חתכו את השמים ואת הארץ זה מזה! | בראשית א:ו | [divergence] | כמו 219: בראשית א:ו–ז. |
| 3.1:252 | `⸢n=at⸣ SAḪAR{ḪI.A}-uš :gullušišš=a maḫḫan arantari` | והם עומדים כמו אבק וכמו *גוללושי*." | בראשית ג:יט | [equivalent] | `כִּי עָפָר אַתָּה וְאֶל עָפָר תָּשׁוּב` (בראשית ג:יט) – המתים כעפר; אצל אאה זו ראייה של העולם התחתון, ושם המתים "עומדים" כאבק. |
| 3.1:276 | `nepiši=wa=kan [š]arā LUGAL-eznanni pāimi` | 'אלך מעלה אל השמים, אל המלכות; | ישעיהו יד:יג | [equivalent] | `הַשָּׁמַיִם אֶעֱלֶה מִמַּעַל לְכוֹכְבֵי אֵל אָרִים כִּסְאִי` (ישעיהו יד:יג). |


## Part LA: parallels index (LAMMA, CTH 343)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-LA.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1:45 | `INA MU 9{KAM} {d}LAMMA-aš nepiši LUGAL-uš ēšta` | תשע שנים היה אֵל המגן מלך בשמים. | מלכים ב יז:א | [equivalent] | `מָלַךְ הוֹשֵׁעַ בֶּן אֵלָה בְשֹׁמְרוֹן עַל יִשְׂרָאֵל תֵּשַׁע שָׁנִים` (מלכים ב יז:א) – מלכי המקרא נמנים במספר שנות מלכותם; אך כאן תשע הוא המספר הקבוע של מלכי השמים בשירי קומרבי (KU 14, 25: אללו ואנו מולכים "תשע שנים ספורות"). |
| 1:46 | `nu apēdaš MU{ḪI.A}-aš šārāuwar UR.BAR.RA{MEŠ} {LÚ.MEŠ}NÍ.ZU UL ešer` | ובשנים ההן *סערה*, זאבים, גנבים – לא היו. | ויקרא כו:ו | [equivalent] | `וְהִשְׁבַּתִּי חַיָּה רָעָה מִן הָאָרֶץ` (ויקרא כו:ו) – הארץ השלֵווה, שאין בה חיה רעה; אצל החתים אל חיות הבר הוא שמרחיק את הזאבים בשנות מלכותו. מוטיב משותף של "תור הזהב", בלי זיקה. |
| 1:55 | `[ ... KA]Š GEŠTIN aršer` | […] שֵׁכָר (ו)יין זרמו. | יואל ד:יח | [equivalent] | `וְהָיָה בַיּוֹם הַהוּא יִטְּפוּ הֶהָרִים עָסִיס` (יואל ד:יח) – הארץ שזורמים בה משקאות; מוטיב של שפע. |
| 1:79 | `⸢nu⸣ ammuk {d}LAMMA-aš nepišaš LUGAL-u[š] DINGIR{MEŠ}-aš ḫin(i)kmi` | ואני, אֵל המגן, מלך השמים – לָאֵלִים אַרְכִּין (ראש)?" | ישעיהו יד:יג | [equivalent] | `וְאַתָּה אָמַרְתָּ בִלְבָבְךָ הַשָּׁמַיִם אֶעֱלֶה מִמַּעַל לְכוֹכְבֵי אֵל אָרִים כִּסְאִי` (ישעיהו יד:יג) – המלך שמתנשא מעל האלים; |
| 1:79 | `⸢nu⸣ ammuk {d}LAMMA-aš nepišaš LUGAL-u[š] DINGIR{MEŠ}-aš ḫin(i)kmi` | ואני, אֵל המגן, מלך השמים – לָאֵלִים אַרְכִּין (ראש)?" | יחזקאל כח:ב | [equivalent] | `יַעַן גָּבַהּ לִבְּךָ וַתֹּאמֶר אֵל אָנִי מוֹשַׁב אֱלֹהִים יָשַׁבְתִּי` (יחזקאל כח:ב). מוטיב משותף של יוהרת המלך, בלי זיקה ישירה. |
| 1:80 | `IM{ḪI.A}-uš walliwalliuš {d}LAMMA-aš idalawa uddār ANA {d}EA KASKAL-ši menaḫḫanda pēter` | הרוחות ה*עצומות* – את דבריו הרעים של אֵל המגן – אל אֵאָה, בדרך, לקראתו נשאו. | קהלת י:כ | [equivalent] | `כִּי עוֹף הַשָּׁמַיִם יוֹלִיךְ אֶת הַקּוֹל` (קהלת י:כ) – הדבר הנאמר בסתר מגיע אל השליט; כאן הרוחות הן שמביאות את דברי היוהרה אל אאה. |
| 1:86 | `⸢nu⸣ [namm]a DINGIR{MEŠ}-a[š] NINDA.GUR4.RA išpanduzzi U[L kwišk]i ⸢pāi⸣` | ו[עוד] לָאֵלִים לחם עבה (ו)נסך [אף אחד] לא נותן!" | דברים לב:טו | [equivalent] | `וַיִּשְׁמַן יְשֻׁרוּן וַיִּבְעָט` … `וַיִּטֹּשׁ אֱלוֹהַּ עָשָׂהוּ` (דברים לב:טו) – השפע מביא לשכחת האל שנתן אותו. |
| 1:86 | `⸢nu⸣ [namm]a DINGIR{MEŠ}-a[š] NINDA.GUR4.RA išpanduzzi U[L kwišk]i ⸢pāi⸣` | ו[עוד] לָאֵלִים לחם עבה (ו)נסך [אף אחד] לא נותן!" | – | [equivalent] | Ea בשירת חדמו (HE): השמדת בני האדם תפסיק את המנחות לאלים – כאן הפסקת המנחות היא עצמה האסון. |
| 1:116 | `nu taknaš ḫuwitar [ḫ]ūman nin[ik]20` | ואת חיות האדמה כולן – עורר!'" | בראשית א:כה | [equivalent] | `וַיַּעַשׂ אֱלֹהִים אֶת חַיַּת הָאָרֶץ לְמִינָהּ … וְאֵת כָּל רֶמֶשׂ הָאֲדָמָה` (בראשית א:כה) – "חיות הארץ" כקבוצה אחת של היצורים; כאן הן צבא של נרה, אל העולם התחתון. |


## Part SI: parallels index (the Song of Silver, CTH 364)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-SI.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1:7 | `[i]šḫamiḫḫi=an KÙ.BABBAR-an šanezz[in? ... ]` | אשיר אותו, את כֶּסֶף הנעים? […], | שמות טו:א | [equivalent] | `אָשִׁירָה לַיהוָה כִּי גָאֹה גָּאָה` (שמות טו:א) – פתיחה בגוף ראשון שמכריזה על מושא השיר; השוו UL 1:4 `את אבי כל הָאֵלִים, את קוּמַרְבִּי, אשיר.` |
| 2:8 | `[ ...? ITU 1{KAM} ITU 2{KAM} ITU 3{KAM} IT]U 4{KAM} pāer` | [החודש הראשון, החודש השני, החודש השלישי], החודש הרביעי הלכו, | שמואל א א:כ | [equivalent] | `וַיְהִי לִתְקֻפוֹת הַיָּמִים וַתַּהַר חַנָּה וַתֵּלֶד בֵּן` (שמואל א א:כ) – הזמן שעובר בין ההריון ללידה; כאן החודשים נספרים אחד אחד, כנוסחה (KU 268–271). |
| 2:12 | `[nu=šši=kan išḫaḫru parā PA5{ḪI.A}-uš mān? a]ršanzi` | [ודמעותיו] זורמות [החוצה כמו פלגים]. | איכה ג:מח | [equivalent] | `פַּלְגֵי מַיִם תֵּרַד עֵינִי` (איכה ג:מח) – כמו UL 2:62. |
| 2:40 | `katterra=ma šarā ḫuinuškezz[i]` | ואילו את התחתון – מעלה הוא מריץ. | שמואל א ב:ז | [equivalent] | `מַשְׁפִּיל אַף מְרוֹמֵם` (שמואל א ב:ז) – האל שמשפיל את הרם ומרים את השפל; כאן כוחו של האל (קומרבי) מתואר כמי שמהפך את העליון והתחתון. מוטיב משותף, בלי זיקה. |
| 4:6 | `zikk[=a=wa=za] anzel iwar wannummiyaš DUMU-aš` | גם אתה – כמונו – ילד יתום!" | שופטים יא:א; שופטים יא:ב | [equivalent] | `וְהוּא בֶּן אִשָּׁה זוֹנָה` (שופטים יא:א); `וַיְגָרְשׁוּ אֶת יִפְתָּח וַיֹּאמְרוּ לוֹ לֹא תִנְחַל בְּבֵית אָבִינוּ כִּי בֶּן אִשָּׁה אַחֶרֶת אָתָּה` (שופטים יא:ב) – הבן שנעלב על מוצאו בידי בני גילו, ויוצא מן הבית, ואחר כך נעשה גיבור; יפתח מגורש כבן של אשה אחר … |
| 5:11 | `[n]=ašta nepiš[az! {d}UTU-u]n {d}30-ann=a GAM ḫuittiyat` | ומן השמים [את אֵל השמש] וגם את אֵל הַיָּרֵחַ מטה משך. | ישעיהו יד:יב | [equivalent] | `אֵיךְ נָפַלְתָּ מִשָּׁמַיִם הֵילֵל בֶּן שָׁחַר` (ישעיהו יד:יב) – גרמי השמים המורדים ארצה; כאן לא בעונש על יוהרה, אלא בכוחו של גיבור צעיר. השוו KU 34: קומרבי מושך את אנו מן השמים – אותו פועל. |
| 5:17 | `weš=a=wa [nepišaš taknašš]=a lalukkimiš` | ואנחנו – מקורות האור של [השמים ושל הארץ]! | בראשית א:טז | [equivalent] | `וַיַּעַשׂ אֱלֹהִים אֶת שְׁנֵי הַמְּאֹרֹת הַגְּדֹלִים אֶת הַמָּאוֹר הַגָּדֹל לְמֶמְשֶׁלֶת הַיּוֹם וְאֶת הַמָּאוֹר הַקָּטֹן לְמֶמְשֶׁלֶת הַלַּיְלָה` (בראשית א:טז) – השמש והירח כ"מאורות", שתפקידם להאיר לארץ; כאן הם אלים, ומגינים על חייהם בטענה שבלעדיהם העולם חשו … |
