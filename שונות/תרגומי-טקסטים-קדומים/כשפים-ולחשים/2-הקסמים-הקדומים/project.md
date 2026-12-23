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
- 2026-12-23: Part 3 (GA, WM, FH) drafted: 23 texts, 347 lines.
- 2026-12-23: Part 4 (DS, AN; the second translator) drafted: 26 texts, 513 lines.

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

### Part 3 (GA, WM, FH), 2026-12-23
- **Order:** the Hebrew of GA1–3, GA4–7, GA8–12, WM and FH was saved, block by block, before the English of that block was opened. Exception: opening GA1–3's English also printed that of GA10 and GA12 (GA11 has none), so those two were drafted after their
  English had been seen. GA8–9 were drafted before theirs.
- **GA1–GA3 are one tale; one table for the seizing and the releasing lists** (below). GA1 follows witness B; Avi24 + iii17 and Avi27 + iii19 follow A, which cuts those sentences in two. In iii1–iii9 A stands one line ahead of B. What one witness keeps is not bracketed.
- **Differences shown:** the opening verb (*issuḫ* GA1, GA3; *ušēbiram* GA2) and the participle that follows it (`עוקרו` / `מעבירו`); GA1.iii26 B "in his land" against A `*במכלאתו*`; GA3 "(heart of) the shepherd Sîn"; GA3's releasing list in the 2nd person, to the plant.
- *lū* + present in an oath or a command (GA3.9–14, WM1.11) = `אכן` + future, like *lū* + preterite.
- **The vat is the belly** (GA8): the speaker addresses the brewing vat as a woman; `אותךְ`, `בלבךְ` with the shva.
- *libbu* is `לב` also for the inside of a house (WM2.6), a vat (GA8.10), the Apsû (FH4.18).
- WM6.19–21: the feminine "you" is the worm (SEAL's reading of *ši-na* as "tooth", against its lemma "two"); WM5.1–9 likewise the worm; WM5.15–18 is the speaker.
- WM5.3, 9 *te-li*: one Hebrew, `תעלי`.
- FH2.29–31 *a-dí-ší-im* = *nadû* "threw to her" (SEAL's lemma *diāšu* "thresh" is wrong; *nadānu* "gave" is possible).
- FH1: *dalāpu* G `ער` (Gilgameš; `נודדת שנת־` would write Gen 31:40), D `הדיר שינה`; *rubṣu* = `גלליה` (Sumerian *šurim* "dung"), elsewhere `רֵבֶץ`; *šasû* + object `קרא ל־`, elsewhere `צעק`: splits by sense.

### Part 4 (DS, AN), 2026-12-23
- **Order:** the Hebrew of every text was on disk before its English was opened; the English was then printed in groups of saved texts (DS1–5, 6, 7–9, 10–13; AN1–5, 6–11). One leak: a folder-wide search for *šaššaṭu* printed two
  half-lines of SEAL's English of DS1 before DS1 was drafted (the word itself was transcribed in any case). Lines changed after SEAL say so in **תרגומים**.
- **DS1–DS5 and DS14 are one tale; one disease table** (below): a name whose sense is plain is translated, an opaque one transcribed. DS3.14–17: the scribe slips from the accusative to the nominative in mid-line; the Hebrew drops `את` where he does.
- **Where the diseases come down from** differs and is shown: *ziqqurrat* `מזיקורת` (DS1), *ṣerret* `מ*רסן*` (DS2; or "udder", in the footnote), *kakkab* `מכוכב` (DS3), *zuqqurān* `מ*גובה*` (DS4), plain "heaven" (DS5, DS14).
- *šuruppû* = `צינה` (Maqlû V, Ludlul), not the draft's `צמרמורת`, which is *ḫurbāšu*'s. *ṣēnu* `זדוני` (Maqlû's `זד`). *ṣītu / ṣētu* (DS2.6, 24): `*חום־השמש*` after SEAL's English, against its lemma "exit".
- *sikkatu*: transcribed, though DS5.17 writes it with the Sumerian "peg" (*gag*): in the notes and the footnote.
- DS2.28–33: the "you" of the oath is Šamaš himself (after SEAL). DS6.30–32: "goddess of his father, goddess of his mother, god of his mother's brother" are one list of family gods (after SEAL).
- *lā libbi ili* (DS6.28, DS7.17) = `ומי שאינו (מ)לב האל עליך …`, one string; DS7.17's precative is a concession ("should he be angry").
- DS10–DS11: `לא משכדו – שׁוּאוּ / שׁוּחוּ!`: the two spellings of *šuḫû* stay apart; DS10.15 *šu-ḫu-ur* is read as the name (SEAL: "become still").
- AN1.8–11 = BB4.20–21 (*kīma askuppatim … lūtetiqka*): `כמו מפתן … אחלוף עליך`, the same words to the angry man and to the crying baby.
- AN3.9 *bu-lu* `הבהמה` as written and as SEAL's lemma; its English reads *bēlū* "masters". *ḫabāru* = `רועש` for speech and rain (WM4 `סמיך` of blood): a split by sense.
- AN6: the Akkadian, with `{שומרית: …}` where it is lost or where the scribe left a blank; the scribe left the Marduk–Ea dialogue untranslated. *ḫé-a* (38–44) `אם … הוא` "be it", after SEAL.
- AN7 follows witness B in 1–6 and A from 7 on; AN10 follows A (B's last line in a footnote).
- AN9.12, 15, 16 use Atra-ḫasīs's Hebrew: *andurāra šakānu* `כונן דרור`, *inūma ilū* `כשהאלים היו`, *tupšikku* `סל`. So *inūma* is `כש` here and `כאשר` elsewhere.
- *malû libbāti* `מלא חרון`; *ernittu* `ניצחון` in a trial (Gilgameš's `משאלה`: by sense); *qimmatu* `תלתלים`; *karpatu* `כד` (jars of lapis).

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

### Part 3 (GA, WM, FH)
**The seizing and the releasing list (GA1–GA3; `את לב X ב־Y`, seizing verb `אחז`, releasing verb `יְשַׁלַּח` / `אכן תְּשַׁלַּח`):**
| Akkadian | Hebrew | In |
|---|---|---|
| *libbi Sîn (ina šamê)* | `את לב סִין (בשמים)` | GA1, GA2; GA3 *rē'i Sîn* `את (לב) הרועה סִין` |
| *libbi Šamaš nāsiḫīšu / nāsiḫīka / mušēbirīšu* | `את לב שַׁמַשׁ, עוֹקְרוֹ / עוקרך / מעבירו` | GA1 / GA3 / GA2 |
| *libbi erṣetim qēbirtīšu* | `את לב הארץ, קוֹבַרְתּוֹ` | GA1 |
| *alpim ina supūrim*; *immerim ina tarbaṣim* | `השור בדיר`; `הכבש במרבץ` | all three |
| *kalbim ina rubṣīšu*; *šaḫîm ina irrītīšu* | `הכלב בְּרִבְצוֹ`; `החזיר *במכלאתו*` | GA1 |
| *eṭlim ina šulêm*; *wardatim ina mēlulim / mēlultim* | `העלם ברחוב`; `העלמה במשחק` | GA1, GA2 |
| *nūnim ina apsîm*; *iṣṣūrim ina appārim* | `הדג באפסו`; `הציפור בַּבִּצָּה` | GA1 |
| *raqqim ina rušumtim*; *šeleppîm ina saḫsaḫḫatim* | `צב־המים בבוץ`; `הצב בְּסַחְסַחַּתוּ` | GA1 |
| *annanna mār annanna ša ilšu annanna ištaršu annannītum* | `פלוני בן פלוני, שֶׁאֵלוֹ פלוני וְאֵלָתוֹ פלונית` | GA1, GA3, GA12 |

**Fixed strings (byte for byte):**
| Source | Hebrew |
|---|---|
| *Šamaš šammam ištu šadîm / ušēbiram* (GA2; compare DG6.1) | `שַׁמַשׁ את העשב מן ההר / העביר אליי` |
| *anumma ana Asalluḫi mār Enki / qibiā-ma* | `עתה אל אֲסַלּוּחִי, בן אֶנְקִי, / אמרו:` |
| *mannam lušpur ana …* (no *luwaʾʾer*) | `את מי אשלח / אל …` |
| *libbu marṣu ša kīma pišanni katmu* | `הלב החולה, אשר כמו תיבה מכוסה הוא` |
| *kīma mê nārim ēma illaku ul īdi*; *kīma mê būrti agâ ul īšu* | `כמו מי נהר, לאן ילך – אינו יודע`; `כמו מי באר, גל – אין לו` |
| *kīma kakkulli pīšu katim; akalu u mû ul irrubūšum* | `כמו חבית פיו מכוסה; לחם ומים אינם נכנסים בו` |
| *Marduk ippalissu-ma / ana abīšu Ea išassi*; *Ea Marduk ippal* | `מַרְדּוּךְ הסתכל בו / ואל אביו, אֵאָה, צועק הוא:`; `אֵאָה את מַרְדּוּךְ עונה:` |
| *mārī, mīna lā tīdi-ma mīnam luṣṣib-šu* (GA4 "him"; elsewhere *-kum* "you") | `"בני, מה אינך יודע? ומה אוסיף לו?` (`לך`) |
| *ša anāku īdû atta tīdi / ša atta tīdû anāku īdi* | `אשר אני יודע – אתה יודע, / ואשר אתה יודע – אני יודע.` |
| *kīma šittim / gišûtim / šārim* (+ *liddi / ligšu / lišēṣi*) | `כמו צואה / גיהוק / רוח` (`ישליך / יגהק / יוציא`) |
| *ṣī šārum*; *ina X ṣī šārum* | `צאי, רוח!`; `מן X צאי, רוח!` |
| *Ningirim iqbi-ma / anāku addi* | `נִינְגִּירִימָה אמרה, / ואני השלכתי.` |
| *X bēlet šipātim* | `X, גבירת הקסמים` |
| *kikiṭṭum* (alone); *šinīšu šiptam tanaddīšum-ma* | `הטקס:`; `פעמיים קסם תשליך עליו` |
| *kīma Anu šar šamê irḫû*; *šamû erṣetam irḫû* | `כמו שאָנוּ, מלך השמים, עיבר`; `השמים את הארץ עיברו` |
| *būl Šakkan*; *Šakkan bēl būlim* | `בהמת שַׁכַּן`; `שַׁכַּן, אדון הבהמה` |
| *X ulid Y*: Hebrew follows X's gender (WM4 → DS12) | `הארץ ילדה …`, `הטין ילד …`; *luḫummû*, *luḫāmu* `טין` |
| *mītum ištu erṣetim iballuṭam-ma lā tellî* | `(עד אשר) המת מן הארץ / יחיה – / לא תעלי!` |
| *anāku rīmu kadru ša šadî*; *addi šiptam ana ramānīya* | `אני ראם / מתנשא של ההר`; `השלכתי קסם / על עצמי` |
| *tammuʾāti Anam u Antam, Laḫmam u Dūram, erṣatam u naʾilēša* | `מושבעת את באָנוּ ובאַנְתּוּ, / בלַחְמוּ ובדּוּרוּ, / בארץ ובנחליה:` |
| KA.INIM.MA: *šà-gig-ga*; *nim-ma-kam ka-kíši-re-da-kam*; number + | `נוסח ללב חולה.`; `נוסח לזבוב, / לקשירתו.`; `4 נוסחים.` |
| *ṣābu u mātum dalīlīka idallalū* | `הצבא והארץ את תפארתך מפארים` |

**Words (GA):** *šūsumu* הולם מאוד, *damāqu* נוי; *šammu ša libbi* עשב הלב; *nasāḫu* עקר; *qebēru* קבר; *appāru* `בִּצָּה` ★ (*apu* אגם, *šuppatu* אגמון, *ṣuṣû* סבך); *rušumtu* בוץ; *ḫammu* בריכה; *anumma* עתה; *pišannu* תיבה; *agû* "wave" גל; *kakkullu* חבית; *namzītu* גיגית; *katāmu* מכוסה;
*apālu* ענה; *waṣābu* הוסיף; *ḫašû* קורנית; *kirbānu* רגב, of salt `גוש מלח`; *šittu* II צואה; *gišûtu* גיהוק, *gešû* גהק; *dišpu* דבש; *qablu* pl. מותניים; *lêmu* אכל; *nâḫu* נח; *pašāḫu* נרגע; *qarrādu* גיבור; *êš* לאן; *nêru* קטל; *pursītu* ספל; *erû* III עירום; *ašru* מקום; *nuḫšu* שפע; *nišū* אנשים;
*nakāpu* Gt התנגח; *almattu* אלמנה; *qatāru* D קודר; *ḫasāru* D פורר; *napāḫu* ניפח (of a torch הצית); *kukudru* קיבה; *eqlu* שדה (also *ṣēru*); *zappu* זיפים; *mūṣû* מוצא; *kušīru* הצלחה; *rakābu* רכב; *kuruppu* סל; *mašāḫu* מדוד; *kannu* `כַּן`; *burussu* מגופה; *qerītu* משתה; *tebû* קם, Š הרים מ־;
*šalû* II זרק; *tuḫḫu* פסולת (*kupsu* גפת); *minûtu* דקלום; *rasānu* שרוי; *qibītu* אמרת־; *šūtu, ištānu, šadû, amurru* רוח הדרום, הצפון, המזרח, המערב; *lemnu* רע; *emru* אשר תפח; *qû* קב; *dabābu* D מדובב; *ubānu* אצבע; *tākaltu* `*קרביים*`; *kappu* "hand" כף; *suqtu* סנטר; *erû* Š `הָרָה עשה`;
*nagāšu* הלך אל; *pānū šaknū* פניי שׂומים; *šipirtu* שליחות; *kupatinnu* כדור; *ašāgu* קוץ; *ḫepû* שבר; *qūlu* דממה; *kussû* כיסא; *erēšu* "ask" ביקש; *magāru* הסכים; *šatû* שתה. Transcribed: `סַחְסַחַּתוּ`, `כִּתּוּ`, `אַפָּרִיכּוּ`.
**Words (WM):** *muḫḫu* גולגולת (*ina muḫḫi* על פני); *ḫarḫasannu* אפרכסת; *uznu*, *ḫasīsu* אוזן; *naḫīru* נחיר; *tibûtu* קימה; *erbû* ארבה; *askuppu / askuppatu* מפתן; *ramāku* טבילה; *lulīmu* יחמור; *šūru* פר; *nammaštu* רומשת; *arku* ארוך, *kurû* קצר; *ḫurru* חור; *mutūtu* `*גבורה*`; *idu* "side" צד; *supû* תחינה, *ṣūḫu* צחוק;
*mūnu* זחל; *tānēḫu* אנחה; *tazzīqu* צער; *kanāku* חתם; *šibītu* תפר; *ramû* D הרפה; *birītu* בין; *tulû* שד; *walādu* ילד; *buʾšu* באושה; *zubbu* זבוב; *tūltu* תולעת; *lullumtu* `*בגד־דרך*`; *ḫabāru* `*סמיך*`; *pelû* D האדים; *ebû* עבה; *ṭabāḫu* טבח; *enēqu* ינק; *niggallu* מגל; *ṣurru* צור; *ṣalāmu* D השחיר;
*nâlu* שכב; *rīštu* שמחה; *rīmu* ראם; *kadru* מתנשא; *ṭênu* טחן; *rakāsu* קשר; *bīšu* רכוש; *murru* מור.
**Words (FH):** *mimma* שום דבר; *kaparru* נער־הרועה; *emqu* חכם; *rabîš* מאוד; *wâru* D ציווה; *ūmišam* יום יום; *šumēlu* שמאל; *kīma* + infinitive כמו ב־; *awātu* pl. "lawsuit" דברים; *ṣābu* צבא; *lēʾûtu* יכולת; *arqu* ירוק; *ṣillu* צל; *miṭirtu* תעלה; *burrumu* מנומר; *kakku* מקל (of the newborn boy נשק); *šibirru* מקל־רועים;
*bâru* לכד; *bappiru* לחם־שכר; *šuršu* שורש; *nabalkutu* Š הפך; *diqāru* סיר (feminine); *kubtu* כובד; *ganūnu* מחסן; *pappāsu* דייסה; *kāsu* כוס; *kakkūsu* `כַּכּוּסוּ`; *pitiltu* פתיל; *pašāru* התיר; *qanû* קנה; *zibnu* מחצלת; *bāʾeru* דייג; *ammīni* למה; *lasāmu* רץ; *kašādu* השיג; *abarakkatu* סוכנת; *amšāli* אתמול; *pû* II מוץ;
*itû* גבול; *ṭeḫû* התקרב; *nakru* אויב, *ḫabbātu* שודד; *šeʾu* שׂעורה.
**Names:** `אַנְתּוּ` (FH3 *AN-tám*; EE1 *A-na-tám* `אֲנָתוּ`), `אַלַּתוּ`, `נוּסְכּוּ`, `אֶסִיכִּילָה`, `נִיפּוּר`, `נִינְגַּל`, `בּוּרוּ` (a field measure).
**One Hebrew for two lemmas, kept:** עבה (*ebû*, DG *paglu*); שדה (*ṣēru*, *eqlu*); שבר (*ḫepû*, *šebēru*); לכד (*bâru*, *kamû*); אוזן (*uznu*, *ḫasīsu*); מפתן (*askuppu*, *askuppatu*).
**Gate bugs (10 lines; `verify` still reports them):**
- the `קסם` gate needs the spellings `en-ne-nu-ri` (GA3.15) and `en ni-nu-ri` (GA11.16');
- the `השליך` gate needs `liddi` (GA4.19) and Old Assyrian `a-dí-ší`, `a-[d]í-ší` (FH2.29–31);
- the `דודים` gate reads `מדודים` "measured" as `מ` + `דודים`: exempt the word (GA8.7);
- the `ברא` gate finds `בראו` inside `בראותו` (FH1.9): it needs a word boundary;
- the `קרא` gate needs `i-si-ma` (FH1.10);
- the `תפח` words are free, but `תפוח` "swollen" is the reserved apple: we write `אשר תפח` (no change needed);
- the formula check *utammī-* `השבעתיך` fires on GA11.15' `ú-ta-am-mi` without a suffix ("I put the threshold under oath"): it should ask for *-ka / -ki*.
**SEAL's slips:** lemmas: GA2.1, 13 *šamšu* for *šammu*; GA3.1 *šammû* for *šammu*; GA4.2 *edû* "flood" for "know" (GA4.9 right); GA4.24 *leʾû* (its English: "consume"); GA5.25 *idu* for *nadû* (its English: "pour"); GA10.12 *kappu* "wing" (its English: "hand"); WM5.6 *ewû* (its English: "until there will be joy");
WM6.19 *šina* "two" (its English: "tooth"); FH1.12 *āliku* for the imperative; FH2.29–31 *diāšu*. English: WM5.14 left out; WM6.23 "myth" for "myrrh".
**Open:** GA1 `סַחְסַחַּתוּ`, `*במכלאתו*`; GA4.22–24; GA5.19, 23–25; GA8.1, 6, 11; GA10.3; GA11.10'; WM1.12; WM2.7, 12; WM3.9–10, 12, 14; WM5.2, 4; WM6.19–21; FH3.3, 7, 12; FH4.20, 27; FH5.16'–18'.

### Part 4 (DS, AN)
**The disease table (nominative; with `את` and the article for a translated name in the accusative list):**
| Akkadian | Hebrew | In |
|---|---|---|
| *sikkatu* | `סִיכַּתּוּ` | DS1–6, DS14 |
| *išātu* | `אש` | DS1–6, DS14 |
| *ašû* | `אַשּׁוּ` ★ (unvocalized "his fire") | DS1–4, DS6, DS14 |
| *ziqtu* | `עקיצה` | DS1, DS2 |
| *miqtu* (*ṣēnu*) | `נפילה (זדונית)` | DS1–4, 6, 8, 9, 14 |
| *šamagu*; *šanadu*; *šanūdu*; *našadu* | `שַׁמַגוּ`; `שַׁנַדוּ`; `שַׁנוּדוּ`; `נַשַׁדוּ` | DS1; DS2, 4, 6; DS3; DS14 |
| *samānu* | `סָמָנוּ` ★ | DS1–4, DS14 |
| *girgiššu* | `גִּירְגִּישּׁוּ` | DS1–3, DS14 |
| *ṣernettu* | `צֶרְנֶתּוּ` | DS1 |
| *simmu matqu* | `פצע מתוק` | DS1, DS2 |
| *ekketu*; *rišītu / rišûtu* | `גרדת`; `סומק` | DS1, DS2 |
| *nīṭu* (*ṣēnu*) | `נִיטוּ (זדוני)` | DS1, DS2 |
| *šuruppû* (*lemnu*) | `צינה (רעה)` | DS1, 2, 6, 9 |
| *šagbānu*; *šaššaṭu*; *šawinu* | `שַׁגְבָּנוּ`; `שַׁשַּׁטוּ`; `שַׁוִינוּ` | DS1, 2; DS1, AN6; DS2 |
| *ṣītu / ṣētu*; *būšānu* | `*חום־השמש*`; `סירחון` | DS2 |
| *epqēnu*; *šalattinu* | `אֶפְּקֵנוּ`; `שַׁלַתִּינוּ` | DS2, 3; DS3 |
| *šamû* (disease) | `שַׁמוּ` | DS14 |
| *diʾu*; *asakku*; *šibbu*; *ebbiṭu* | `כאב־ראש`; `אַסַּכּוּ`; `שִׁיבּוּ`; `אֶבִּיטוּ` | DS6 |

**Fixed strings (byte for byte):**
| Source | Hebrew |
|---|---|
| *uḫtammiṭ / uḫtammiṭū immerī kalūmī* | `הלהיט / הלהיטו … כבשים, טלאים` |
| *ina būd tārītim* | `על כתף האומנת` |
| *ša kannūšina (ša) ḫurāṣum, karpātūšina uqnû ellu* | `אשר כַּנֵּיהֶן (של) זהב, כַּדֵּיהֶן ספיר טהור` |
| *lisābāni mê tiāmtim (ellūti); lislaḫā, liballiā* | `ישאבו לי מי ים (טהורים); יַזּוּ, יְכַבּוּ` |
| *innapiḫ išātum; sikkatum imtaqut* | `ניצתה האש; סִיכַּתּוּ נפלה` |
| *liddīkum Ea šipat balāṭim* | `ישליך עליך אֵאָה קסם חיים` |
| *ina rabbātim qātīša* | `בידיה הרכות` |
| *ilū qašdūtum; lillilūka* | `האלים הקדושים; יטהרו אותך` |
| *Māšum u Māštum mārū Sîn* | `התאום והתאומה, בני סִין` |
| *martam pāšittam; ekkēmtam* | `את המרה המוחקת; את החוטפת` |
| *šiptam ṭāridat kala murṣī* | `קסם המבריח את כל החוליים` |
| *kalûm panūšu* | `משחה צהובה – פניו` |
| *māḫiṣ muḫḫim … ē tamḫaṣ muḫḫam* | `מוחץ גולגולת … אל תמחץ גולגולת` |
| *ereb būlim irrub, waṣê būlim uṣṣi* | `בהיכנס הבהמה ייכנס, בצאת הבהמה ייצא.` |
| *uzzum illaka(m) rīmāni(š)*; *ezzi alāka(m)* | `הזעם הולך כראם`; `זועם הוא בהליכתו` |
| *qibītī el qibītīka lū X* | `אִמְרָתִי על אמרתך תהי X` |
| *Sumuqan ramānšu uššap*; *lūšip ramānī, lūšip šiptam* | `שַׁכַּן את עצמו מְאַשֵּׁף`; `אֲאַשֵּׁף נא את עצמי, אֲאַשֵּׁף נא קסם` |

**Words (DS):** *ziqqurratu* זיקורת; *kakkabu* כוכב; *annânu* כאן; *maḫāru* קיבל; *qutru* קיטור; *imbaru* ערפל; *adāru* D, Š הפחיד; *lêmu* תבלע (beside *akālu* אכל); *laliu* גדי; *ḫadû* שמח, *riāšu* גיל; *šamšatu* עיגול שמש; *teknû* טיפוח; *gamālu* חמל; *sullû* התחנן; *ṣibtu* אחיזה;
*anāḫu* יגע, *mānaḫtu* יגיעה; *ṭeḫû* D קירב; *šagaštu* רצח; *muštabbabbu* `*הלוהט*`; *meḫû* סופה; *murṣu* חולי; *kīsu* כבילה; *bunnannû* תואר; *ḫālu* אחי אמו; *pušqu* מצר; *erru* מעי; *ellēt* ברשות; *mušīmu* גוזר; *diāšu* דש; *etēqu* Š, *ebēru* Š העביר; *šabbasû* כועס, *šabāsu* כעס; *dalpu* נדוד השינה;
*gunnuṣu* מעקם האף; *mašmaššu* מלחש; *agāmu* `*קוצף*`; *qitmu* משחה שחורה; *pitnu* ארגז; *līqu* חיך; *abālu* D ייבש; *birti* בין; *attalû* ליקוי; *bubuʾtu* בועה; *šitpu* בור; *mayyālu* משכב; *naglabu* תער; *išīnu* גבעול; *šubultu* שיבולת; *mitḫāru* מרובע; *eṣēdu* קצר; *paḫāru* Š כינס; *agubbû* אגן;
*rīmānu* `*ראם שבראמים*`; *šēlebu* שועל; *inḫu* אנקה; *lêku* ליקק; *nābalu* יבשה; *tabālu* `*סולק*`.
**Words (AN):** *libbātu* חרון; *bâʾu* צעד; *arkabinnu* חצי־דלת; *šuqallulu* תלוי; *šummannu* אפסר; *nêʾu* הפנה לאחור; *lakādu* דהר; *bāštu* גאווה; *quliu* `*פכית*`; *titūru* גשר; *sanāqu* הגיע; *karābu* בירך; *šapû* אטם; *rupuštu* כיח; *awû* / *tiwītu* שח / שיחה; *sanāpu* הידק; *akī lā* שלא;
*wašāṭu* קשה; *patālu* פתל; *kutummu* כסות; *ṣênu* עמוס; *paššūru* שולחן; *mamman* איש; *pāru* עור; *šikkû* חולדה, *arrabu* עכבר; *awurriqānu* ירקון; *karašu* כרישה; *mušāṭu* שיער סרוק; *šikaru* שכר; *muttalliku* מתהלך; *manānu* מיתר; *kiṣru* צרור; *watmu* אפרוח; *šalamtu* נבלה; *gašīšu* כלונס; *ḫerû* חפר; *nadāru* N השתולל;
*ṣertu* "teat" דד; *baṣāru* קרע; *šêtu* החמיץ; *perʾu* פרח; *zarû* זרה; *šanû* D שנה; *aplu* יורש; *dalāḫu* נדלח; *dubbubtu* תלונה; *libittu* לבנה; *temēru* טמן; *epinnu* מחרשה; *biṣṣūru* ערווה; *emūqu* כוח; *gitmālu* מושלם; *muštālu* שקול; *igitallû* `*חד־העין*`; *andurāru* דרור; *napīšu* ריח; *duppuru* הסתלק; *pūtu* מצח; *dāriš* לעד.
**Names:** `נוּנַמְנִיר`, `נוּדִימּוּד`, `אֶנְלִיל־בַּנְדָּה`, `נַמּוּ`, `אֲנוּנִיתוּ`, `נִיסַבָּה`, `אִיגִיגִי`, `חוּרְסָנוּ`; the diseases `מַשְׁכַּדוּ`, `שׁוּחוּ`, `מֶרְחוּ` (a stye and a blight of the ear of corn); `חוּלָלוּ` (a stone), `חַשּׁוּתוּ`, `סִיכִּילּוּ` (plants); `נִירָחוּ` (a snake); `אוּתוּ`, `גִּיבִּיל`, `נִינְגִּישְׁזִידָה`, `נהר־המבחן`; `נִינְגִּירְגִּילוּ`, `נִינְמַשׁ`.
**One Hebrew for two lemmas, kept:** העביר (*etēqu* Š, *ebēru* Š); השדה (*ṣēru*, *eqlu*, `*ikû*`); מיתר (*matnu*, *manānu*); רעה (*lemnu*, *lumnu*); מחק (*pašāṭu* in *pāšittu*, DG *pasāsu*); חולי (*murṣu*) beside חולה (*marṣu*).
**Gate bugs (9 lines; `verify` still reports them):**
- `קסם` gate: licence `in-ne-nu-ri` (DS6.38) and Sumerian `nam-šub` (AN6.27);
- `השליך` gate: licence `i-di` = *iddi* (DS7.6; SEAL's lemma is *idu*);
- `בור` gate: licence *šitpu*, `ši-it-pi` (DS10.10);
- `ראם` gate: licence `rīmāni`, `ri-mi-ni` (AN2.2);
- `טוב` gate: licence Sumerian `sa₆` (AN6.50);
- `אשף` gate: licence `uš-ša-ap`, `uš-ša-pu` (AN8.2, 6, 8).
**SEAL's slips (lemma against form or its own English):** DS1.7, 27 *rīštu* "joy" for *rišītu*; DS1.25 *ṣertu* for *ṣernettu*; DS2.14 *annaku* "tin" for Anu; DS3.1 *sikkatu* "peg", *šanūdu* "heroic"; DS6.3 *nâḫu* for *anāḫu*; DS7.6 *idu* for *nadû*; DS7.8 *rabû* for *rabbu*; DS8.ii15', 19' *wabālu* for *abālu*;
DS10.14 *wašāru* "sink"; DS14.9 *ḫamāṭu* II for III; AN5.8 *pāru* "hymn" for "hide"; AN6.22 Akkadian lemmas on a Sumerian line; AN6.23a *karru*, *elû* for *kāru*, *malû*; AN6.33 *šīru* for *šerʾānu*; AN7.23 *kīnu* for *kinūnu*; AN9.8 *akāmu* for *kamû*. English: DS6.2–3 and DS7.4 left out.
**Open:** DS2.14, 29–30; DS4.13'–14'; DS6.16, 18, 27–29, 34; DS7.16; DS8.ii10'–13'; DS9.8'–12'; DS13.8; DS14.1, 8, 16, 20; AN2.18–24; AN3.1, 9; AN4.21–23; AN5.10–12; AN6.31; AN7.5–8; AN8.4–5; AN9.5–6, 12; AN10.1; AN11.ii3'–iii8'; AN12 throughout.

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

### Part 3 (GA, WM, FH)
1. **The cure is an exact repetition:** a beautiful plant, brought by the sun himself, seizes every heart, the sun's first of all; the healing is the same list said again with "release" (GA1–GA3). The sick man is the last name in a list of sun, moon, earth, ox, fish and tortoise.
2. **Belly and brewing vat share their images:** the shut belly is covered like a mash-tub (GA4.4); beside it stand incantations whose object is a vat – "in your heart" a bung is set, it is thrown away and there is wind (GA8), or Ea's messenger breaks it and the alewife weeps (GA11). That the vat stands for the belly is our reading: neither text says it.
3. **A heart that walks off:** "Heart, where are you going?" – "to kill the girl"; it must return to its place (GA5).
4. **A pedigree for a worm:** Anu – sky – earth – stench – mud – fly – worm (WM4), and she is "daughter of Gula", the goddess who kills her. DS12 has the same chain with plants.
5. **"Until the dead comes to life from the earth"** is a measure of never (WM5.6–9) ↔ Isa 26:19 [divergence].
6. **Even a goat has a lord:** Enki condemns the goat that keeps him awake, and Šakkan is begged at once not to go to law over her (FH1.15–18).
7. **The Bible:** wind in the belly and a sealed vessel (GA4 ↔ Job 32:18–19); the shepherd's sleepless nights (FH1.6 ↔ Gen 31:40); "words" for a lawsuit (FH1.18 ↔ Exod 24:14); "whom shall I send" (GA2.10 ↔ Isa 6:8).
8. Worms and stench together (WM4.2–3 ↔ Exod 16:20); the sky's seed in the earth (GA12.v39 ↔ Isa 55:10); `רוח … רעה` (GA9.2' ↔ 1 Sam 16:15); a pot addressed, feminine (FH3 ↔ Ezek 24:6).

### Part 4 (DS, AN)
1. **Diseases are fire that falls:** they come down from a heaven that has a ziggurat, a lead-rope and stars, and what puts them out is sea water in lapis jars. The list is said twice, once as attackers and once as what is extinguished: to be put out, each must be named.
2. **One name denied, the true one spoken:** "not *maškadum*: *šuḫûm*!" (DS10, DS11).
3. **The eye's stye has a farm pedigree:** earth – mud – stalk – ear – *merḫu*, and it entered a young man's eye while the moon reaped and the sun gathered (DS12); WM4 ends the same chain in a worm.
4. **Dangerous people stand in a list of demons:** the angry woman, the sleepless man, the one who wrinkles his nose, the one whom the god does not favour (DS7.16–17), beside "the tooth of mankind".
5. **Anger is tamed with the parts of a house:** the raging bull becomes a threshold to step over (AN1); in AN2 a bridge, with the Tigris under it. At law the fight is voice against voice: "my word over your word", as rain is over the ground (AN3).
6. **The witch's work, step by step,** and its exact reversal on her own body (AN6). A house's trouble is a brick: pull it out of the threshold, and the complaint is pulled out with it, the same verb (AN7.23–24).
7. **AN9.12–16 stands beside Atra-ḫasīs:** *inūma ilū kīma awīlī* "when the gods were like man" (with *kīma*, as the later incipit), "I established the gods' freedom" (I 243) and the earth basket thrown down: the speaker claims the rescue of the toiling gods.
8. **The oldest text already has the closing formula** (AN11, Old Akkadian), in the dual: "the two spells are not mine".
9. **The Bible (shared motifs):** fire from heaven on "the sheep and the boys" (DS1.11–12, DS14.9–11 ↔ Job 1:16, the same pair); sowing and reaping evil (AN7.3 ↔ Job 4:8; Prov 22:8); `דרור` = *andurāru* (AN9.12 ↔ Lev 25:10) [cognate].
10. Living water in a vessel, then sprinkling (DS1.19–20 ↔ Num 19:17–18); going in and coming out (DS10.12 ↔ Deut 28:6) [divergence]; the witch (AN6.30 ↔ Exod 22:17) [cognate]; the River that judges (AN6.43 ↔ Num 5:22).

## Review

### R1 (BR, BB, LM, EE)
- **Pass 0 was blind for all 492 lines** (`<DATA>/KEY--blind.txt`, all four keys written before any annotated file, `project.md`, renderings §12.5, `KEY--source.txt` or the English was opened). Two limits: the brief's own hints name some weak lines, and renderings
  §12.3 already gives the Hebrew of the formulas. In pass 1 SEAL's English was opened together with our Hebrew, not last.
- **`>` lines changed: 17 of 492.** Pass 1 (fidelity) 7: BR3.3, BR8.7, LM1.5, EE1.2, EE1.3, EE1.24, EE2.3. Pass 2 (consistency) 1: LM6.11. Pass 3 (the Hebrew) 9: BR2.13, BR6.20, BB5.2, LM3.16, EE1.10, EE3.14', EE3.15', EE3.16', EE4.15.
- **Notable changes**
  1. EE1.2–3: `כמו בחינה / רעה, כמו שינה / הפוכה` → `*אכן* בחינה / רעה, *אכן* שינה / הפוכה`: both nouns are nominative, so *ki-ša* is not *kī ša* + genitive; SEAL has "Indeed".
  2. LM1.5: `ארוכות אמותיה, *בלולות*` → `ארוכה מאוד היא, אמותיה *בלולות*`: *arrakat* is singular (she), *bullulā* plural (the forearms).
  3. BR3.3: `הים הרחב` → `הַיַּמִּים הרחבים`: *rapšātim* is plural.
  4. BR8.7: `ביסוד השמים והארץ` → `יסוד השמים והארץ,`: there is no *ina*; the loose syntax is shown, SEAL's reading quoted.
  5. EE2.3: `השליכה` → `גרמה לו להשליך`: *uštaddi* is a Š.
  6. EE1.24: the asterisk on `אותה` removed: the suffix is certain, only the person is unnamed; *-ni* marks the clause that depends on the oath.
  7. LM6.11: `מזנקות הן` → `מזנקות ומזנקות`: a Gtn is doubled, as in LM2.5, 7 and the other keys.
  8. EE3.14'–16', EE4.15: imperatives that read as pasts vocalized (`מַחֲצוּ`, `מַלְּאוּ`, `הַשִּׂיגוּ`, `הַבְרִיחוּ`).
  9. EE1.10: `במשקה` ("in a drink") → `במקום ההשקיה`. **This overrides the merged word** *mašqû* `משקה` (its only occurrence).
  10. LM3.16 `שְׂעָרָהּ` ("a hair"), BR6.20 `תַּעֲלֶה` ("canal", in a theme with a canal) vocalized; BR2.13 gets the quotation marks of BR1 and BR3.
  11. Parsing only: LM1.15 *attallakī* Gtn (was Gt); LM6.21 *ṣabātu* Gt.
  12. Notes and intros cut to what the lines carry: BR1.1 (the "impolite" register of *niāku*), BR1.18 ("to you" is the child, not the mother), BR5.19, BB1.8, BB1 (father and mother are not among the sleepless), EE1.22, EE4 ("whoever sent her": the line says "owner"),
      LM header, LM6 (a girl who "died": the text says "plucked"), the clean intros of LM ("and since then she is a she-wolf": three texts run together) and BB (the wine-drinkers lend no sleep).
  13. Alternatives added: BR5.1 (*araḫ* as construct: "the cow of Araḫtu"), BB1.25 (SEAL's constellation).
- **Kept after the blind reading** (my reading differed, ours is as good or better): BR5.4 `תלד` (I had a past), BB4.8–9 (`הדיר שינה / מאביו`; possible too: "was sleepless; his father … and his mother he sent on the road"), LM1.14 `רחב לך הצִיר` (or "the steppe"),
  EE3.1' `*מתפשטת ומתפשטת*` (SEAL "roaming about"), BR1.22 `משולח אתה` (the ending is restored).
- **Open points:** BR4.17, BR5.16 and the ending *-āni*; BR5.19 *ṣa-ru-ú*; BR8.4–13 *iteʾʾil* `נקשרה`, starred only in the Sumerian lines; BR8.12 (who does not know); BB5.2–9: guesses, marked; LM3.2, 3, 10, 24, LM6.3 rest on SEAL alone, and say so; LM6.17 on an emended sign;
  EE1.2 *a-lu-ší-tum*, EE1.4 *tí-ru-um*, EE4.1–4.
- **For the lead (not changed):** *ṣerretu* `רסן` here and in DS2, `אפסר` (draft) in the hymns; *kapāru* "wipe" `קינח` (LM2.4) against the hymns' `כיפר`; `הומה` stands for *ḫalālu* (LM6.12) and *šagīmu* (EE1.7, EE3.11'), and *šagīmu* of a lion is `שואג` (SC3.2, AN7.6);
  the theme's title `עין הרע` (in the tool's KEYS) is the later Hebrew phrase, the lines and the rubric have `עין רעה`.
- `verify` 0 on the four keys and on all twelve; `check_bible_quotes.py` 0.

### R2 (DG, SC, SN, WM, FH)
- **Pass 0 was blind for all 414 lines** (`<DATA>/KEY--blind.txt`, all five keys on disk before any annotated file, `project.md`, renderings §12.5, `KEY--source.txt` or a tool command that prints our Hebrew was opened). Limits: the task named the weak lines, the brief's §6 names some
  slips, renderings §12.3 gives the formulas in Hebrew, and the lost lines WM1.13–21 were read as one block. **SEAL's English was opened last:** the pass-1 changes that rest on the Akkadian were applied before it; DG4.8, WM3.9, 10, 14 were changed after it.
- **`>` lines changed: 26 of 414.** Pass 1 (fidelity) 13: DG4.8, DG6.2, SC4.7, SC6.ii7, SC9.12, SN3.19, WM2.7, WM3.9, WM3.10, WM3.14, FH1.15, FH1.18, FH4.20. Pass 2 (consistency) 3: DG4.1, SN3.6, SN3.7. Pass 3 (the Hebrew) 10: DG5.5, DG5.8, SC3.7, SC4.2, SC4.12, WM5.4,
  WM6.20, FH1.8, FH2.28, FH5.16'.
- **Notable changes**
  1. DG6.2: `שילשת, ונשיכה אתה נושך!` → `*שילשת*, ואת הנושך אתה נושך!`: *nāšikam* is the participle "biter" (*nišku* would be *niškam*); against SEAL's lemma and English ("bitten a bite"), quoted. "You" may then be the plant of DG6.1.
  2. FH1.15: `העז, במקום לישון, תמות!` → `העז, כמו בשנתה, תמות!`: *kīma* and Sumerian *-gin₇* are "like"; "instead of" is SEAL's marked guess.
  3. FH1.18: `כבעל דברים` → `לדברים`: no *bēlu* stands on the tablet, and the word made half of the parallel with Exod 24:14 (the parallel of "words" = a lawsuit stays).
  4. SC6.ii7: `אין לכלוא` → `אינו כלוא`: *lā kali* is a stative, not an infinitive.
  5. SC9.12: `(אל)` dropped: it came from SEAL's "(to)"; now quoted. SC4.7: `זאת` dropped, not on the tablet.
  6. WM3.9: `*בגבורה*` → `*בגבריות*`: *mutūtu* is from *mutu* "man, husband"; "bravery" is SEAL's.
  7. SN3.6–7: `*הסבך*` → `השׁוּפּוּ`, transcribed: *šuppu* is only "a topographical term", and `סבך` is *ṣuṣû*'s (FH4.20).
  8. DG4.1: `מהיר` → `מהיר מאוד`: *urruḫ* has the same intensive form as *urruk* (DG1.1 `ארוך מאוד`).
  9. Guesses now starred: DG4.8, SN3.19, WM2.7, WM3.10, WM3.14.
  10. Imperatives that read as pasts vocalized (`אִמְרוּ`, `הַכְנִיסוּ`), and words that read as others: `לְבֵנָה` (beside the moon god), `האוֹרַח` ("the guest"), `הִשְׁחַרְתְּ` and `אַתְּ` (feminine: the worm), `רָעֲתָה` ("her evil"), `הוא רעה` ("evil nights"), `עַיִר` ("city").
  11. SEAL credited in **תרגומים** where the line follows it: WM2.7, 12; WM3.10, 12, 14; WM5.1–4, 6; WM6.19–21; FH2.29; FH3.7; FH5.17'–18'.
  12. Parsing only: DG6.15 *ṣamādu* G (was D); WM1.9 preterite (was perfect); WM2.2 Št; SC2.21' the stem is open (a D precative would begin with *lu-*); FH3.3, 6 *mala* + genitive "as much as" beside SEAL's *malû* (`מלוא` holds both).
  13. Notes and intros cut to what the lines carry: DG1 ("the wound is pregnant"), DG5 ("the fastest thing", "far lands"), SC4 (the god as a model for man), SC5.2 and SC10.9 (scorpions hiding under brick moulds), SC8 (the scorpion's mistake; the recipe of *mersu*),
      SN3 (a primeval snake, gods who built it), FH4 ("goddess of fish"), the clean intros of DG, SC, SN, WM, FH. The reserved `אלוהיו` replaced by `אֵלוֹ` in SC.
  14. DG4.11 `לך לך` has its tagged parallel (Gen 12:1), so that the echo is declared.
- **Kept after the blind reading** (my reading differed, ours is as good or better): SC6.ii26 `חיה אַתְּ` (*-āti* is feminine; I had missed it); WM3.9 the dogs, plural; SC1.7–10 (the water: SEAL's division); WM5.6 `*יום*`; SN3.2 `*טהור הַ־מֶה*` (or "in front"); SN3.5 `*מחיה*` (or "rain").
- **The addressees:** feminine "you" is the worm in WM5.1–9 and WM6.20–21, the crawling thing in WM2.8, 11, the pot in FH3; WM2.2 addresses a masculine *askuppum* in the feminine, as written; WM2.9–10 are masculine; the fly (WM1) is masculine.
- **This overrides merged words** (Part 3's "Proposals"): *kīma* + infinitive `במקום` → `כמו`; *awātu* pl. "lawsuit" `בעל דברים` → `דברים` (also Part 3's key finding 7); *mutūtu* `*גבורה*` → `*גבריות*`.
- **Open points:** DG6.2–4 (plant or dog); SC3.8–10, 26, 28; SC4.1–3, 10; SC9.14–15; SN3.1–4, 10–13, 19–20; WM2.12; WM3.10, 14 (*i-di-a-am* may be an imperative, "throw to me"); WM5.2, 4; FH2.28 (Gtn?); FH2.29–31 *a-dí-ší-im* "threw to her" or "gave her", equally possible; FH3.7, 12; FH4.27; FH5.16'–18'.
- **For the lead (not changed):** `אמרו:` (*qibiā-ma*) in GA1.iii19 and DS5.9 reads as a past and could be vocalized as here; `נודדת שנת־` for *dalāpu* G (FH1.6–7) is the idiom of Gen 31:40: tagged, but the line itself makes the echo; *damqu* has three words by sense (`נאה`, DG6.16 `יפה ל־`, WM6.21 `לטובה`).
- `verify` 0 on the five keys; `check_bible_quotes.py` 0.

### R3 (GA, DS)
- **Pass 0 was blind for all 492 lines** (`<DATA>/GA--blind.txt`, `DS--blind.txt`, both on disk before any annotated file, `project.md`, renderings §12.5, `KEY--source.txt`, the English or a tool command that prints our Hebrew was opened). Limits: the task named the weak lines,
  renderings §12.2–§12.3 give words and formulas in Hebrew, and the repeated lists (GA1.iii23–32, DS1.21–29, DS2.1–9, 19–27) were read as blocks. The comparison with the Akkadian was done key by key before that key's English was opened; the edits themselves were typed in afterwards. **GA11 and DS14**
  were read word by word against the blind reading: three lines of GA11 changed, none of DS14.
- **`>` lines changed: 25 of 492** (GA 13, DS 12). Pass 1 (fidelity) 17: GA2.2', GA4.22, GA4.23, GA5.25, GA6.2, GA10.5, GA11.10', GA11.11', GA11.15', DS2.28, DS3.8, DS6.16, DS6.34, DS6.36, DS7.16, DS8.ii10', DS13.8. Pass 2 (consistency) 4: GA1.iii12, GA4.24, GA8.6, DS7.18.
  Pass 3 (the Hebrew) 4: GA12.v46, DS6.30, DS8.ii22', DS13.9.
- **Notable changes**
  1. DS2.28: `השבעתיך, שַׁמַשׁ הגיבור,` → `השבעתיך בשַׁמַשׁ הגיבור,`: *qurāda* is accusative, as the god's name in every *utammīka DN* of the project (GA3.8, DS10.13); a vocative would be *qurādum*. The first draft had it so; SEAL's vocative is now quoted. **This overrides Part 4's decision on
     DS2.28–33** ("the 'you' of the oath is Šamaš himself"): who "you" is stays open (the disease, or Šamaš with SEAL).
  2. DS13.8: `*חַדֵּשׁ* את גיד עצמו, / … לא את גווייתו` → `*מחודש* גידו שלו עצמו, / … לא גווייתו`: *udduš* (u–u) is a D stative; the imperative is *uddiš*. Still starred.
  3. DS7.16: `העוֹשָׂה` → `העוֹשׂוֹת`: *ep-ša-tum* is a feminine plural (so SEAL's "sorceresses").
  4. GA11.11': `ראו … כדורי` → `רְאוּ … כדור`: *kuptatin* is a singular construct; the imperative read as a past.
  5. GA11.10', 15': the prepositions `(אל)`, `(מפני)` are not on the tablet; two other readings of 10' in the note ("and of the steppe"; "I strive for Ištar").
  6. GA6.2: `*בני* אלים` → `*בן* אלים`: one wind is addressed and a plural vocative would be *mārū*; `בני אלים` was also the phrase of Ps 29:1.
  7. GA8.6: `ה*תאום*` → `ה*אח*`: *talīmu* is `אח` in the Gilgameš and wisdom corpora, and `התאום` is *māšu* (DS6.11, DS7.15).
  8. GA4.24: `*יאכל*` → `*יבלע*`: one Hebrew for *lêmu* (DS4.13' `*תבלע*`).
  9. Guesses now starred: GA4.22, GA5.25, GA10.5, DS3.8, DS6.16, DS6.34, DS6.36, DS8.ii10'. GA4.22 has the other division in the note ("the heart, the heart of heaven and earth").
  10. GA4.23 `מותניו` → `המותניים` (no suffix on the tablet); GA2.2' `[העשב?]` bracketed (only the ending survives).
  11. Words that read as others vocalized: `שְׁתֵה` ("he drank"), `לֵךְ` ("to you"), `יָלַדְתְּ` (the goddess is addressed); DS13.9 `פצע עצמם` ("of their bones") → `הפצע / של עצמם`.
  12. DS2.32: *gamlāti* has a feminine ending beside a masculine imperative; the parsing had "2 masc." without a word on it.
  13. Notes, headings and intros cut to what the lines carry: GA header ("the cure is always an opening"), GA6 ("a heart swollen with wind"; "there it goes out"), GA7 ("six images": there are four), GA8 (**the belly is never mentioned**: the vat as belly is our reading; new title), GA11 ("a talk at the
      gate"), GA11.14' (silent drinkers), DS1 ("neither patient nor physician"), DS4, DS5 (the vow), DS6.2, DS7, DS10 ("whoever knows the name can command"), DS14.5, 23, and the clean intro of DS ("to put out a disease one must know its name").
  14. Alternatives added: GA3.3 ("the shepherd of Sîn"), GA10.8 (*iddi* "cast", the gods of 9–11 as subject), GA11.14' (*kusītu* "robe"), DS7.15 (the twins and Šamaš and Ištar, or the twins = Šamaš and Ištar), DS13.5 ("my liver, my heart").
  15. GA11.6' `מאין תבוא` has its tagged parallel (Judg 19:17), so that the echo is declared.
- **The lists.** GA1–GA3: seizing and releasing agree noun for noun, and the real differences are shown (GA1.iii26 B, GA2 *iṣbat* against *iṣṣabat*, GA3 *rēʾi*). DS1–DS5, DS14: every name as in the table; the verb's number (singular DS1, DS14, plural DS2) and the slip into the nominative (DS3.14–17) are kept.
- **Who speaks:** GA4.14 "to him" as written; GA8 "you" is feminine throughout but in 14 (*rasnat* "she"); GA11: 6', 8' the questioner, 7', 9'–12' the messenger, 13'–15' "I" (or "he": *eḫtepe*, *utammi* are ambiguous). In DS6 and DS7 "you" is the patient, but DS6.30 (the goddess) and DS7.19 *taparrasu* (you, or she).
- **Kept after the blind reading** (my reading differed, ours is as good or better): GA8.8 `שׂוּמה את` (the plene ending; I had "she"); GA5.24 "with"; GA5.25 the imperative (or *iddī-ma* "he threw"); DS4.13' *lêmu* against SEAL's *lawû*; DS6.30–32 the family gods; DS14.20 `*תסולק*` (or "has carried off").
- **Open points:** GA4.22–24; GA5.19, 23–25; GA8.1, 6, 11, 13 (*minûtu*); GA10.3, 5; GA11.10'; DS2.14, 28–32; DS4.13'–14'; DS6.16, 18, 27–29, 34, 36; DS7.16; DS8.ii10'–13'; DS9.8'–12'; DS13.8; DS14.1, 8, 16, 20.
- **For the lead (not changed):** a gate bug: `verify` counts a line of names as "vocalized", so DS4.10' `שנדו`, DS6.8 and DS7.12 `אדד`, `ניסבה`, `חורסנו` stay plain at their first occurrence in the text (names should not count). A final `?` is both the mark of a doubtful word and a question mark
  (`הגדול?` GA2.12, `טהור?` DS1.16, DS2.16 are questions). *saḫsaḫḫatu* (GA1.iii15, 32): the signs give *saḫsaḫtim*; the normalization is ours. *raqqu* `צב־המים` / *šeleppû* `צב` follow Gilgameš, against SEAL (the first a land turtle): now in the note. Key finding 2 of Part 3 ("the body as a brewery") states as a fact what GA8 and GA11 do not say. Several **תרגומים** bullets of DS still tell the history of the
  draft (`בטיוטה כתבנו`).
- `verify` 0 on both keys; `check_bible_quotes.py` 0.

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
