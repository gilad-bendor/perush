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
