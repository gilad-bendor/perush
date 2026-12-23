# Project 2: the pre-canonical Akkadian incantations (Round 12 run 6, 2026-12-23)

The oldest Akkadian magic outside the canon: Old Akkadian (AN11), Old Assyrian (BR5, BR7, LM3, LM4, EE1, GA5, FH2, FH3) and Old Babylonian
(the rest), about 2300–1600 BCE. Candidate akkad-04 (`../../curation-surveys/program-2026-11/region--akkad.md`), run AK4.

## Scope and selection
**Source:** every node of SEAL's "Incantations" (taxonomy term 74, 470 nodes, read 2026-12-23) that SEAL files under Archaic / Old Akkadian / Ebla,
Old Assyrian or Old Babylonian: 215. The 17 love incantations are not repeated here: the well-preserved ones stand in
`../../קולות-היום-יום/1-שירי-אהבה/` (LAOS 4). *Mama* and the diviner's prayers stand in `../../הימנונות-ותפילות-אכדיים/`. Left: 198 nodes, 28 of them without a transliteration.

**The rule** (`incant_tools.py select`; a word counts as readable when more of its signs stand outside `[ ]` than inside or lost): **at least 20 readable words,
at least 70 % of the words readable, at least half of them Akkadian** (in a bilingual the Akkadian lines are measured). It keeps **92 texts, 1,630 lines**.

**Left out**
- **No transliteration on SEAL (28):** the Ebla incantations (ARET 5; Krebernik 1996; Bonechi / Durand 1992), MAD 1 186, 6N-105, NBC 11470, SANER 9 77, OECT 15 260, LB 1002, and two
  that would have qualified: CUSAS 32 56 (English only) and **TIM 9 65 // 66a, the great snake incantation** (English only; CDLI has no ATF).
- **Mostly not Akkadian (3):** YOS 11 67a // NABU 2019/43a, YOS 11 9a, CUSAS 32 25b.
- **Near misses (28; readable words, share):** CUSAS 32 7g // 8c, evil eye (60, 68 %); CT 44 32(+)33 (56, 64 %); Fs. de Meyer 87 (52, 68 %); ZA 75 198ff.g, anger (46, 60 %); Fs. Hirsch 427, Old Assyrian,
  a black dog (41, 60 %); AMD 1 247 fig. 12 (40, 63 %); Elamica 10 65ff. (39, 62 %); RA 88 161a (38, 66 %); YOS 11 13 (36, 67 %); OECT 11 4 (32, 62 %); CUSAS 32 32b (23, 66 %); and, too short:
  AMD 1 286a (19), VS 17 4 (19), BiOr 75 15f. (18), CT 42 6e (18), AMD 1 287b (18), VS 17 9 (18), BiOr 11 pl. II fig. 2 (17), TIM 9 73b (17), CUSAS 32 24a (17), NATN 917 (16), YOS 11 69c (16), CUSAS 10 19 (16), YOS 11 12d (16),
  YOS 11 17 (15), BiOr 11 pl. II fig. 1 (15), ZA 71 62c (15), CUSAS 32 30a (15).
- **Too short (35) or too damaged (12):** the rest; among the damaged CUSAS 32 21l (54 %), 27a (59 %), 49 (57 %).

## Base text and line numbers
SEAL (© HUJI; git-ignored: `../../sources/SEAL/Incantations--pre-canonical/`, `node-<N>.html` / `.md`; `base/<TEXT>/base.tsv` by `incant_tools.py base`). Labels: `<TEXT>.<SEAL's label>`; the text's code is its
theme and its place in it (`TEXTS` in `incant_tools.py` gives the SEAL node). Labels of a lost number: `xa`, `xb`. `A: … ‖ B: …` two witnesses; `Sumerian ‖ Akkadian` in a bilingual (FH1, GA4, AN6, BR8). SEAL has no
English for GA11, DS14, SC3, SC4, SN3, AN12: there the reading is ours alone.

| Key | Theme | Texts | Lines |
|---|---|---|---|
| BR | birth | 8 | 183 |
| BB | the crying baby | 5 | 90 |
| LM | Lamaštu and the spirit-maiden | 6 | 129 |
| EE | the evil eye | 4 | 90 |
| DG | the biting dog | 7 | 92 |
| SC | the scorpion | 10 | 140 |
| SN | the snake | 3 | 46 |
| WM | flies, worms, leeches | 6 | 74 |
| GA | the heart and the belly | 12 | 211 |
| DS | diseases and demons | 14 | 281 |
| FH | field, herd and house | 5 | 62 |
| AN | anger, the trial, the witch, the speaker's power | 12 | 232 |

## Progress
- 2026-12-23: sources, selection, tool, renderings §12, brief, skeletons.
- 2026-12-23: Part 1 (BR, BB, LM) drafted: 19 texts, 402 lines.
- 2026-12-23: Part 2 (EE, DG, SC, SN) drafted: 24 texts, 368 lines.

## Decisions

### Part 1 (BR, BB, LM), 2026-12-23
- **Order:** every text was drafted and saved before SEAL's English was opened; then compared line by line.
- *ayabba* = `אַיַּבָּה` ★, a transcribed name (the draft `האיבה?` reads "the enmity"); *anzanuzû* = `אַנְזָנוּזוּ` with a footnote (Ludlul has `התהום` for *anzanunzû*: here three
  names of the deep stand in one slot, beside *tiāmtu* `ים`, the cognate of `תהום`, so the word stays in the apparatus); *apsû* `האפסו`.
- *ašar* + clause = `מקום אשר`; for the biting-dog formula (§12.3 `מקום שם נשך`) please choose one of the two.
- *kasû* = `אסר`, and *maksû* `מוסרות` keeps the Akkadian root-play (BR1.8 / 12). *eʾēlu* (BR8) = `נקשר` (also *rakāsu*'s verb; SEAL's "wobbles" is a guess).
- *sarāqu* by sense: "sprinkle (tears)" = `זילף` (Maqlû's `זרק` = "strew" reads "threw"). *kapāru* "wipe" (a newborn) = `קינח`, not `כיפר`. *wuššuru* of a bolt `משולח`, of hair `משולח`.
- *dalāpu* = `הדיר שינה מ־`; *dekû* `העיר`, *nagaltû* `הקיץ`, *galātu* D `הבהיל`, *adāru* Š `הפחיד`. *ḫalāpu* = `חמק` (through the door pivot), stative `עטוף` (in the womb): a split by sense.
- *redû* = `רדף` (LM2.7, Gtn) / `מלוות` (LM6.2): a split by sense. A Gtn is shown by doubling (`מונה ומונה`, `רודפת ורודפת`).
- Names are vocalized at their first occurrence **in each text**, not only in the file: the texts are short and read one by one.
- `{שומרית: …}` marks what stands only in Sumerian (BR8). Wholly restored Sumerian lines are translated inside `[ ]`; a line lost in both languages is `[…]`.

### Part 2 (EE, DG, SC, SN), 2026-12-23
- **Order:** the Hebrew of each key was saved before its English was opened. SC3, SC4 and SN3 have no English: guesses carry an asterisk, and the notes say "ours".
- **EE1's list is verb-final:** five members, each closed by *tāḫuz* `אחזה`; the first *tāḫuz* (EE1.8) stands before the list (SEAL: superfluous). EE1 has both verbs, so *ṣabātu* is `תפס` there (EE1.24).
- **BB1.19–20 corrected (Part 1):** BB1 also has *aḫāzu* (14), so *ṣabātu* is `תפס`: `"יתפוס אותו / אשר תפס צבייה,` (was `יאחז`, `אחז`).
- **The dog formula** (renderings §12.3, fixed at DG1.4–5): `בפיו נושא הוא את זרעו; / מקום אשר נשך – את בנו עזב.` Variants shown: `גור בנה` (DG1.5), `בשיניו` (DG4.4), `בכל מקום אשר נשך – את בנו / הוא עוזב` (DG4.5–6, *ēma*, present).
- *nīlu* `זרע`: SEAL's glossary and English have "semen"; its line lemma has "wetness".
- *kikiṭṭaša* = `הטקס שלו`: "its" is the spell's (feminine in Akkadian, masculine in Hebrew).
- *sūqu* `שוק` (EE2.18: the maid sweeps the eye out `אל השוק`), *sulû* `רחוב`, *kīdu* `החוץ`.
- *šuppatu* "rushes" = `אגמון` (`סוף`, `גומא` kept out of the line: Exod 2). *esittu* `עֱלִי` and `פִּיּוֹתָיו` are vocalized (unvocalized "upon me"; "fairies").
- SC1.7–10: the scorpion is constant while the (unnamed, plural) waters come: SEAL's division, supported by the plural verbs; `(המים)` is marked as an addition.
- *târu* D *ana* "turn into" = `הפך ל־` (SC2.20), elsewhere `השיב`: a split by sense.

## Proposals

### Part 1 (BR, BB, LM)
**Fixed strings (byte for byte):**
| Source | Hebrew |
|---|---|
| *ina mê nâkim* / *ibbani eṣemtum* / *ibbani lillidum* (BR1–3) | `במי הבעילה` / `נבנתה עצם` / `נבנה צאצא` (*ibnû lillidam* `בנו צאצא`) |
| *ašar ṣeḫrum kussâ idāšu*; *katmā īnāšu* | `מקום אשר הקטן – אסורות ידיו`; `מכוסות עיניו` |
| *īmuršu-ma Asalluḫi*; *īmurši(-ma) DN* | `ראה אותו אֲסַלּוּחִי`; `ראה אותה DN` |
| *ṭūdam iškunšum, padānam iptēšum* | `נתיב שׂם לו, שביל פתח לו` |
| *wašbatkum Bēlet-ilī*; *bāniat X* | `יושבת לך בֵּלֶת־אִילִי`; `בונת X` |
| *kīma dādim šūṣi / šulup ramānka* | `כאהוב / הוצא את עצמך!`, `שלוף את עצמך!` (the draft's `ילד` is not in the text) |
| *ammīnim DN ibakki*; *illakā dīmāšu* | `למה זה DN בוכה`; `הולכות דמעותיו` |
| *arḫīya / lītīya lā petītim, unīqīya lā wālittim* | `פרתי שלא נפתחה, גדייתי שאינה יולדת` |
| *mārāt Anim*; *merʾuāt šassūrātim* / *šassūr* | `בנות אָנוּ`; `בנות אלות־הרחם` / `אֵלַת־הרחם` |
| *marrīkina u tapšukātīkina leqeānim-ma* | `את מָרֵיכֶן ואת סלי־העפר שלכן קחו, ו…` |
| *šumma zikar … šumma sinnišat …* | `אם זכר הוא – … אם נקבה היא – …`; *mār / mārat* `בן הוא / בת היא` |
| *limqut(am) qaqqaršu(m)* | `ייפול אל הקרקע` |
| *ammīni ina libbi ummika kīam lā …* | `למה בלב אמך כך לא היית עושה? / כך לא עשית?` |
| *ilī bītim ul iṣallal, ištar bītim ul iḫḫaz(ši) šittum* | `אֵל הבית אינו ישן, אֵלַת הבית – לא תאחז (אותה) שינה` |
| *lū tattaṣâm, (lū) tātamar …* | `אכן יצאת, (אכן) ראית …` |
| *ezzat; pulḫat / palḫat; ilat; nam(m)urrat; barbaratum; mārat Anim* | `זועמת היא`; `אימה היא` / `נוראה היא`; `אֵלָה היא`; `זוהרת היא`; `זאבה`; `בת אָנוּ` |
| *kalû*, *mê bišrim / pišrī šaqû* (LM4, LM5) | `כולאת`; `משקה מי *השפיר*` |
| *DN taddī-ši-ma anāku alqē-ši* | `DN השליכה אותו, ואני לקחתי אותו` |
| *bēl šipātim u bēl tîm* | `אדון הקסמים ואדון הלחש` |
| *utammīki* (f.); *lā terrubī* | `השבעתיךְ` (the shva vocalized); `לא תיכנסי` |

**Words:** *lillidu* צאצא; *dagālu* צפה ב־; *nasāqu* Št הכשיר; *mitḫuṣu* (Gt) היאבק; *šalāpu* שלף; *wildu* ולד; *atūdu* עתוד; *šappāru* `*איל־בר*`; *napṭartu* `*נַפְּטַרְתּוּ*`; *ḫabātu* בזז; *sakpu ilišu* `דחוי אֵלוֹ`;
*esēqu* חרט; *šabāṭu* טאטא; *qadādu* קדד; *rīqu* בשמים; *sāmtu* אודם; *tašīltu* חגיגה; *kāru* נמל; *lišdu* שמנת; *abunnatu* טבור; *šarūru* זוהר; *ṣalālu* ישן; *šittu* שינה; *ṣabītu* צבייה, *arwiu* צבי; *kalūmtu* `טְלָיוֹת`; *rēmu* "womb" רחם;
*šalītu* `שִׁלְיָה`; *ammatu* אמה, *ūṭu* `זֶרֶת`; *ṣupru* ציפורן; *emšu* שיפולי הבטן; *saḫlû* `שַׁחֲלַיִים`; *tarbuʾu* אבק; *šabsūtu* מיילדת, *asâtu* רופאה; *kibsu* עקבות; *ḫiāru* בחר; *paʾāṣu* ריסק; *ṭēmu* דעת, *malku* עצה; *lābu* לביא; *enēšu* `*החלישה*`;
*elpetu* חילף, *sassatu* חציר; *parû* פרד; *napāṣu* D ניפץ; *ḫanāqu* חנק; *qatāpu* קטף; *lalû* עונג; *šaḫāṭu* זינק (II: תלש); *ḫalālu* המה; *ḫāwiru* חתן, *mutu* אישהּ; *nuḫḫullu* `*הרוח הרעה*`, *zīqīqu* `המַשַּׁב`; *rapādu* שוטט; *ruʾtu* רוק.
**Names:** `אֲרַחְתּוּ`, `נִינְכִּילִיל`, `אֶנְשֶׁדָה` (Enšēda), `חֲדַנִישׁ` (Ḫadaniš), `סוּג־בַּנְדָּה` (Sugbanda), `דַּדָּרוּ` (*daddaru*, a thorn); `טהור הַ־מֶה` (*ella-mê*).
**Gate bugs (3 lines, `verify` still reports them):** BR2.12 `הכשיר`: the `שיר` gate allows the prefix `הכ`: exempt the word. BR8.21 `משיב`: the `שוב` gate needs Sumerian `gi₄` as a licence. LM5.13b `קסם` for `en.nu.ru`: the `קסם` gate needs `en\.?nu`.
**SEAL's slips:** lemmas: BR5.6 *apu* for *appu*; BR5.13 *arḫu* for *Araḫtu*; BR5.16 *šapāru* for *šappāru*; BR2.15 *arītu* (its own glossary: *aruḫtu* "quick"); BB1.24 *šinnatu* for *šittu*; LM1.7–8, 14 *ṣēru* for *ṣerru*; LM1.14 *pūtu* for *petû*; LM1.18
*damqu* for *daqqu*; LM4.5 *sassu* for *sassatu*; LM5.12 *šaqû* "be high" for "give to drink"; glossaries: *šerru* "child" as *ṣerrum* "snake" (BR2, BR4, LM6). English: BB3.9 "beer" for *karānu* "wine"; LM6.15–16 left out; BR1–3 "substance" for *eṣemtu* "bone", "homunculus" for *lillidu*.

### Part 2 (EE, DG, SC, SN)
**Fixed strings (byte for byte):**
| Source | Hebrew |
|---|---|
| *kinūnam puḫḫuram usappiḫ* (EE1–3) | `את הכירה הכנוסה הפיצה` (EE3.10' *puzzuram* `*הנסתרת*`) |
| *bītam šagīmam tīlišam iškun* | `את הבית ההומה לתל שׂמה` |
| *alpam … ištebir nīršu* | `שברה את עולו` |
| *išaqqiam mê pišrim* | `היא משקה מי *השפיר*` (= LM4, LM5) |
| *il(i) bītim* | `אֵל הבית` |
| *X ina pīšu naši nīlšu; ašar iššuku mārašu īzib* | `בפיו נושא הוא את זרעו; מקום אשר נשך – את בנו עזב.` |
| *kalbum limūt-ma awīlum libluṭ-ma*; *awīlum libluṭ* (no *-ma*) | `הכלב ימות, והאדם יחיה!`; `האדם יחיה!` |
| *ana muḫḫi / muḫḫi / ina muḫḫi X* | `על פני X` |
| *teleqqē-ma … tapaššaš-ma, inêš*; *baliṭ* | `תיקח … תמשח, והוא יחלים.`; `חי הוא` |
| *šiptam tanaddī-ma* | `קסם תשליך` |
| *tari zibbassu*; *uqaʾʾa eṭlam ša ilšu lā ittīšu* | `מורם זנבו`; `מקווה הוא לעלם אשר אֵלוֹ אינו איתו` |
| *zuqiqīpum izqut* | `עקרב עקץ` |
| *šipat īnim / kalbim / zuqiqīpim* | `קסם של העין / הכלב / העקרב` |
| *ina šubtim irabbiṣ ṣerrum, ina šuppātim irabbiṣ bašmum* | `במשכן רובץ הנחש, באגמון רובץ הפתן` |

**Words:** *bīru* בחינה; *abku* הפוך; *urû* אורווה; *mašqû* משקה; *supû* תחינה; *ṣuḫru* טף; *naʾīlu* נחל; *ṣerretu* רסן; *buginnu* שוקת; *marāru* D המריר; *lāsimu* רץ; *pasāsu* מחק; *ešertu* מקדש; *amtu* אָמָה; *šuškallu* שבכה; *saḫāpu* חיפה;
*ḫuḫāru* מצודה, *saḫāšu* צד; *ṣāltu* ריב; *qû* קב; *šipassu* חותמת; *lētu* לחי; *ṭikmēnu* אפר; *ṭabtu* מלח; *ḫullu* `*קולר*`; *tarāṣu* מתח; *šuparruru* פרשׂ; *atḫû* אחים; *magāru* Gt הסכים; *kusītu* גלימה; *ṭarādu* הבריח; *bēlu* "owner" בעל.
*lānu* גזרה; *paglu* עבה; *kabbartu* `*קרסול*`; *irtu* חזה; *lasāmu* ריצה; *ḫamāṭu* II זריז; *gašru* עז; *šeḫṭu* זינוק; *šinnu* שן; *zâbu* זב; *nagbu* מעמקים; *bubūtu* רעב; *mīrānu* גור; *ṣibittu* מאסר; *nêšu* החלים; *ḫimētu* חמאה; *pūru* קערה;
*qadūtu* משקע; *sīḫu* לענה; *kupsu* גפת; *ḫašālu* כתש; *napû* ניפה; *rabāku* הרתיח; *ruqqu* קלחת; *ṣamādu* חבש; *asurrû* תחתית הקיר (Maqlû `ביב`: by sense); *aštammu* בית מרזח; *sêru* מרח; *naṭû* היכה.
*reḫû* `עיבר`; *kirbānu* "clod" רגב; *kibru* גדה; *kirû* גן; *kayyānu* קבוע; *namāšu* זז; *ṭīdu* טיט; *edēdu* חד; *urīṣu* תיש; *šagāmu* שאג; *tarû* הרים; *ḫallu* ירך; *awû* שח, *dabābu* דיבר; *kasû* `*חרדל*`; *quʾʾû* קיווה; *nalbanu* `מַלְבֵּן`; *kiškirru* קרש;
*šapru* `השלוח`, *mār šipri* and *našparu* שליח; *maḫṣu* מחוץ; *līšu* בצק; *šaḫātu* בית־שחי; *annanna* פלוני; *malāku* Gt נמלך; *mākaltu* קערה; *simmu* פצע; *baltu* שיח דוקרני; *bāṣu* חול; *šatāḫu* מוארך; *sumkīnu* רקב; *qištu* יער; *bukānu* בוכנה; *pašālu* זחל;
*ebīḫu* חבל; *ekēpu* נצמד; *letû* בקע; *matnu* מיתר; *allānu* אלון; *buṭumtu* `בָּטְנָה`; *darāsu* דרס; *kamû* לכד.
**Names:** `אֲנָתוּ` (*A-na-tám*; SEAL "Anat"), `לַחְמוּ`, `דּוּרוּ`, `שָׁלָה` (*Ša-la*), `כּוּדִימְשׁוּ`, `פָּרַחְשׁוּ`, `סִיפִּירוּ`, `הדִלְמוּנִי`, `בּוּלּוּחוּ`, `אֶנְסִיגַלְאַבְּזוּ`, `לוּגַל־מָרַד`, `כּוּסוּ`, `אִינְדַּגְרָה`, `מֶרְסוּ`, `צוּפָּן`; the snakes `פַּרְכּוּלָּה`, `פַּרַכּוּלָּה`, `שַׁמַּנוּ`, `שׁוּבָּדוּ`.
**Gate bugs (3 lines):** DG3.13 `tu.en.ni.nu.ri` and SC3.29 `te-ni-in-nu-ri`: the `קסם` gate needs both spellings as licences. SC6.ii3 `השלוח`: the `לוח` gate reads `הש` as prefixes: exempt the word.
**SEAL's slips (lemma against form or its own English):** EE1.17 *yâti* for *attī*; EE2.3 *ṣertu* for *ṣerretu*; EE4.7 *kappu* "palm" in the glossary, "wing" at the line; DG3.6 *ezēbu* for *zâbu*; SC3.3 *tārītu* for *tarû*; SN3.7, 18 *ṣerru* "socket" for "snake"; SC2.18 "pinched" for *epēšu*.
**Open:** EE1.2–4; EE1.24 (whom?); EE4.1–4; DG6.2–4 (plant or dog addressed); SC3.8–10, 22–28; SC4.1–3, 10; SC9.14–15; SN3.1–6, 10–13, 19–20.

## Key findings

### Part 1 (BR, BB, LM)
1. **The unborn child is a bound prisoner in a dark sea, and the actor of his own birth.** The god only sees him, unties him and opens a path; then the child is told "bring yourself out", "wrestle with the bone and the sinews" (BR1.27, BR3.15–18). A bone comes first; in
   BR1 the offspring *is built in* the flesh of sinews, in BR2 flesh and sinews *build* it.
2. **Birth, earth-work and trade:** Assyrian midwives come with spades and earth baskets to open "the mouth of the Araḫtu" (BR5, BR7); the woman is a loaded ship tied to "the quay of celebrations", who does not know if she carries carnelian or lapis (BR8).
3. **A third case beside male and female:** "one rejected of his god" is also lifted out and falls to the ground (BR5.17–20).
4. **The crying baby is argued with, not exorcised:** he keeps the god of the house awake, and sleep is fetched from those who have it (BB1–BB3).
5. **Lamaštu is a midwife turned round:** "not a physician, and she binds; not a midwife, and she wipes the child" (LM2.3–4); she enters by the door pivot and is put out by it (LM1.7–8, LM2.14); the one who binds is bound.
6. **LM6 pities its demon:** no bridegroom opened her shoulders, she kissed no child's lip (two lines missing in SEAL's English), she bore none.
7. **The Bible (shared motifs):** bone, flesh, sinews (Job 10:11; Eccl 11:5) and the bone seen in secret (Ps 139:15); a path in the sea (Isa 43:16); infants who saw no light (Job 3:16); sea, womb, doors and bolt together (Job 38:8, 10).
8. "Look … if a son … if a daughter" at the birth (BR8.36–37 ↔ Exod 1:16); "whom shall I send" (Isa 6:8); months of pregnancy counted (LM2.5 ↔ Job 39:2); `נפץ` of small children, the same verb (LM4.14 ↔ Ps 137:9).
9. The daughter of Anu smashed from heaven to the ground for her thought and counsel (LM3.8–15 ↔ Isa 14:12); `שליה` = *šalītu* (BB4.15 ↔ Deut 28:57).

### Part 2 (EE, DG, SC, SN)
1. **The evil eye has no human owner in three of four spells:** she walks, sees and breaks by herself; only EE4.20 sends her "back to her owner". She is dressed like Lamaštu: the same victims at the same places, the same *mê pišrim*.
2. **The house is its hearth and its noise:** the eye scatters the gathered brazier and makes "the noisy house" a mound; when the chapel is struck, "the god of the house went out" (EE3.13'). The maid sweeps her out with the dust (EE2.16–18).
3. **The dog's bite is a begetting:** his spittle is semen, the wound bears a puppy; so the cure is a ban on birth ("let the bite not build puppies", DG5.7) with *banû*, the verb of the bone in the womb (BR1.2).
4. **The maker confronts what he made:** "in my heart I built you, of the clay of my hands I made you: who turned you into a plant of death?" (SC2.16–20): no answer is given.
5. **Gods are stung too** (Sîn's little finger, SC4; a god's hand, SC5), and a cure can travel: the messenger drinks for the absent patient (SC6.20–26).
6. **"His god is not with him"** is what the lurking scorpion waits for (SC4.13–14; SC9.15–16), as Lamaštu does (LM3.18).
7. **The Bible:** `נחש אשר אין לו קסם` (SN1.13) ↔ Jer 8:17 `אֲשֶׁר אֵין לָהֶם לָחַשׁ`, the same phrase; `שׂם לתל` (EE1.7–8 ↔ Josh 8:28) [cognate]; `קיווה` of a lurker (SC4.13 ↔ Ps 119:95) [cognate]; the lifted eyes (EE4.9 ↔ Gen 13:14) [cognate].
8. Playing with the dangerous creature (SC3.7 ↔ Job 40:29; Isa 11:8); the snake's crawling as a god's gift, not a curse (SN2.7 ↔ Gen 3:14) [divergence]; the Ulāya (SN2.2 ↔ Dan 8:2).

## Review

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (BR)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (BB)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (LM)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (EE)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DG)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (SC)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (SN)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (WM)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (GA)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (DS)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (FH)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (AN)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
