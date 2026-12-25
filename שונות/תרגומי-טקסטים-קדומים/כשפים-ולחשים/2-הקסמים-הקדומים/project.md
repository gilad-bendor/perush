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
- 2026-12-23: sources, selection, tool, renderings §12, brief, skeletons (coordinator).
- Drafted in four parts: BR BB LM (402), EE DG SC SN (368), GA WM FH (347) by one translator, DS AN (513) by a second.
- Reviewed by four fresh reviewers, each with a blind reading of every line on disk first: R1 BR BB LM EE (17 of 492 lines changed), R2 DG SC SN WM FH (26 of 414), R3 GA DS (25 of 492), R4 AN (34 of 232); then R4's consistency reading of the whole (18 more). After the reviews the coordinator changed FH1.6–7, SC9.11 and vocalized `אִמְרוּ` twice.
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
**Gate bugs (3 lines; all fixed in the tool at the merge):** BR2.12 `הכשיר`: the `שיר` gate allows the prefix `הכ`: exempt the word. BR8.21 `משיב`: the `שוב` gate needs Sumerian `gi₄` as a licence. LM5.13b `קסם` for `en.nu.ru`: the `קסם` gate needs `en\.?nu`.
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
**Gate bugs (3 lines; all fixed in the tool at the merge):** DG3.13 `tu.en.ni.nu.ri` and SC3.29 `te-ni-in-nu-ri`: the `קסם` gate needs both spellings as licences. SC6.ii3 `השלוח`: the `לוח` gate reads `הש` as prefixes: exempt the word.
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
**Gate bugs (10 lines; all fixed in the tool at the merge):**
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
**Gate bugs (9 lines; all fixed in the tool at the merge):**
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
1. **The cure is an exact repetition:** a beautiful plant, brought by the sun himself, seizes every heart, the sun's first of all; the healing is the same list said again with "release" (GA1, GA3; the end of GA2 is lost). The sick man is the last name in a list of sun, moon, earth, ox, fish and tortoise.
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
7. **"When the gods were like man" is told in the first person** (AN9.12–16): the speaker set up the gods' freedom and made them throw down the basket. Three phrases stand side by side with Atra-ḫasīs I 1, 2 and 239 (*inūma ilū kīma awīli, andurāru, tupšikku*); who the speaker is the tablet does not say.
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

### R4 (AN)
- **Pass 0 was blind for all 232 lines** (`<DATA>/AN--blind.txt`, on disk before any annotated file, `project.md`, renderings §12.5, the English or a tool command that prints our Hebrew was opened). Limits: it was written in one go after all twelve texts had been read,
  not saved text by text; the Sumerian-only lines AN6.13–22 and 39–43 were read as blocks; the task named the weak lines, renderings §12.2–§12.3 give words in Hebrew. **SEAL's English was not opened last:** it was printed together with the end of our Hebrew, after pass 0 and before the edits of pass 1.
- **`>` lines changed: 34 of 232.** Pass 1 (fidelity) 32: AN1.8; AN2.12, 19; AN3.1, 4, 14; AN4.13, 15, 21; AN5.10; AN6.2, 8, 10, 11, 12, 16, 25, 29, 43, 44, 53; AN7.17; AN9.6, 7, 15; AN11.ii1', iii8'; AN12.3, 4, 5, 14, 17. Pass 2 (consistency) 0. Pass 3 (the Hebrew) 2: AN4.23, AN9.11.
- **A source nobody had used:** SEAL's page of each text has a **vocabulary by line** (`node-<N>.md`, "Catalogue"), and it sometimes glosses words that have no line lemma. It decided AN1.8, AN3.1, six words of AN12 and SN3.20.
- **Notable changes**
  1. AN1.8: `ישבת לי כמו מפתן` → `*שֵׁב!* כמו מפתן`: the preterite of *wašābu* would be *tušbam*; the vocabulary has *tašābu*, SEAL "Sit down!". The text's introduction, built on "you sat", rewritten.
  2. AN3.1: `קמתי עליך` (*tebû*, with an accusative suffix it does not take) → `*אחזתי* אותך`: the vocabulary files the line under *ṣabātu*, as if *aṣ-ba-at-ka*.
  3. AN3.14: `שלא אמחץ את לחייך` → `איך לא מחצתי את לחייך!`: a perfect without the subjunctive *-u* is a main clause, not SEAL's purpose clause; the first draft had it so. **This overrides** Part 4's *akī lā* `שלא`.
  4. AN4.13: `קשה אתה` → `קשה אַתְּ`: *-āti* is feminine, as decided in SC6.ii26 and GA8.8; every "your" of AN4.14, 18 is restored, but line 23 addresses a man (as on the tablet).
  5. AN6.8: `*השליכה*` → `*מושלכים הם*`: *šu-ud-du* is a Š stative (so SEAL).
  6. AN6.11, 12, 29: the scribe's blanks filled from the Sumerian inside `{שומרית: …}`, as 5, 28 and 30–32 already did. AN6.10, 25, 53: only the lost words stay in brackets.
  7. AN6.16: `מה אשיב על זה?` → `*מה ירגיע אותו*?` (after SEAL; the verb is not a first person).
  8. AN9.6: `*ישאל, ואשאל*` → `«איסאל אוּ אסאל»`: before a vowel this scribe writes *š* (*mu-uš-ta-la-at*, from the same *šâlu*; *ša-di-i*), so *i-sà-al* belongs with the sounds of 1–2.
  9. AN9.7, 15: a line break that is not in the transliteration removed. AN9.11: `ונוֹצֵר` vocalized ("and was created").
  10. AN12.3, 4, 5, 14, 17: `*של רצועות*`, `*מדוכתי שמחה*`, `*מושכותיכם*` (was `*אפיכם*`), `*שן* טהורה`, `*אשמות*`, from the vocabulary.
  11. AN11.ii1': `שלחה אותי` → `שלחה אליי`: a ventive, not an accusative suffix.
  12. Guesses now starred: AN2.12, 19; AN3.4; AN4.21; AN6.43, 44; AN11.iii8'.
  13. **AN9.12–16 and Atra-ḫasīs, side by side:** *i-nu-ma i-lu ki-ma a-wi-li* ↔ I 1 *inūma ilū awīlum* (and the Assyrian *enūma ilū kī amēli*); *an-du-ra-ar i-li as-ku-un* ↔ I 239 (Lambert and Millard 243) *andurā[ra ašku]n*; *tu-up-ši-ka-am ú-ša-ad-di* ↔ I 2 *izbilū šupšikka*. **The claim holds for these three contacts.**
      Removed: "the speaker claims to be the liberator of I 243", "he was there" (so also Part 4's key finding 7). AN9.16 *-u* may also be a subjunctive ("when I heap up").
  14. Notes, headings and intros cut to what the lines carry: AN3 (mockery), AN4.16, AN6.4, AN7 ("where evil enters"), AN8 ("fills himself with power"), AN10.2 (the stench is SEAL's), the clean intro. The nine `בטיוטה` are gone.
- **AN6, the border and the witch's words:** every `{שומרית: …}` checked; `כשפים`, `ריר`, `רוק`, `מכשפה`, `שבכה` as renderings §2.
- **Open points:** AN2.7, 10, 18–24; AN3.1, 4, 9 (*bu-lu* as written; the feminine *ḫabrat* stands with masculine nouns in 9 and 11); AN4.15, 21–23, 25; AN5.8–9 (insults or materials: GA8.2 has the same pair), 10–12; AN6.31 (the Sumerian end), 36–37; AN7.5–8; AN8.4–5; AN9.3 (`זרוע`), 5–6; AN10.1 (*ṣītu* or *ṣētu*, as in DS2.6);
  AN11.ii3'–iii8'; AN12 whole.

### R4 (the consistency reading of the whole)
- **What was read:** `lexmap` over all the keys, `formulas`, my own comparison of identical transliterations (`verify` reports none), the Hebrew of all 1,630 lines alone, the twelve clean intros, all the headings and sub-headings, every note of GA and DS. This part was not blind. The notes of the other ten files were searched, not read again.
- **`>` lines changed outside AN: 18** (DS 15, BR 1, SC 1, SN 1). Pass 1: SN3.20. Pass 2: SC6.ii4. Pass 3: BR2.4; DS1.21, 28, 29; DS2.19, 24, 25; DS3.14; DS4.10', 12'; DS5.17; DS6.8; DS7.12; DS12.16, 25; DS14.20.
- **Notable changes**
  1. **`סִיכַּתּוּ` is always vocalized now** (`נפלה סיכתו` reads "his pin fell"), also in the heading, sub-heading and footnotes; so are `נִיטוּ`, `שַׁשַּׁטוּ`, `שַׁוִינוּ`, `שַׁגְבָּנוּ`, `מֶרְחוּ` ("they smeared"). They should join the ★ names.
  2. The gods of DS6.8, DS7.12 and AN4.23 vocalized at their first occurrence: the corrected gate allows it.
  3. SC6.ii4 `עקרב עקץ` → `עקרב עקץ אותו`, as SC7.9' (the same signs, *iz-qú-[sú]*).
  4. SN3.20 `*כֵּפַי*` ("my rocks") → `*חבל־הקפיצה שלי*`: *ke-pi-ia* is *keppû* in SEAL's vocabulary, and Gilgameš has the same Hebrew; line 18 has "like a rope".
  5. BR2.4 `בָּנוּ` vocalized ("his son", before "offspring").
  6. LM1.16 (dust and the mouth) has its tagged parallel (Lam 3:29).
  7. **Working history removed:** no `בטיוטה` is left in any file; the other reading stays as "also possible".
  8. GA11's introduction said "from GA8 we know that the vat can be the belly", against GA8's own note: corrected. The clean intro of GA ran GA8 and GA11 into one story: separated.
  9. Words in notes that read as others: `הַמְעַבֵּר`, `לְעַבֵּר`, `אִמְרוּ`, `חַיֵּה`; `עושה רוח` ("shows off", GA8).
  10. The reserved `אלוהיו` / `אלוהיה` replaced by `אֵלוֹ` / "her lord Šakkan" (BR5.18, LM3.18, DS5, the clean intro of BR).
  11. **One style:** `מילה` in every file (was `מלה` in most), `שומרית` (was `סומרית` in GA and WM); the six texts without English say so in the same words in the sub-headings and the clean intros; DS14 has its period.
  12. Clean intros cut to the lines: BR ("when a woman sat down to give birth"), EE ("ancient gods"; EE3.17' is a wish, `אֵל הבית ישוב`), DS (only three copies say the list twice; DS5 has no list), GA, SN.
- **The formulas** agree in every copy; each difference has its difference in the source (`ואצווה` only with *luwaʾʾer*; the vessels "of gold" with or without *ša*; `נוסח [ליולדת]` for *ālittum*; `אימה היא` *pulḫat* / `נוראה היא` *palḫat*; "I threw" / "I took").
- **One lemma with several Hebrews, by sense, not yet recorded:** *redû* `רדף` / `מלוות` / `נהג` (AN9.8); *kannu* I `כַּן`, II `רצועה`; *nagāšu* `הלך אל`, Gtn `הולכים והולכים`; *ṣītu* `מוצא` (AN10) / `*חום־השמש*` (DS2). **One Hebrew for two lemmas:** `נאה` (*damqu*, *banû*); `הראש` (*qaqqadu*, *rēšu*); `מוצא` (*mūṣû*, *ṣītu*); `ללכת אל` (*nagāšu*, *âru*); `מורם` (*tarû*, *dīku*).
- **Left for the lead (they reach other corpora):** *ernittu* `ניצחון` here, `משאלה` in Gilgameš; *qimmatu* `תלתלים` / `צמרת`; *šērtu* `אשמה` (also `עונש`); *bāštu* `גאווה`; *ṣerretu* `רסן` / the hymns' `אפסר`.
- **For the coordinator:** merge into §12.5 the ★ names of point 1, and the words changed in AN (*akī lā* `איך לא`; *ṣabātu* at AN3.1; *kannu* II, *appatu*, *urṣu*, *keppû*, *šērtu*). `verify` prints no "same transliteration, different Hebrew" line for this project; my own comparison found SC6.ii4, so the report seems not to be passed on. No other tool bug.
- `verify all` 0; `check_bible_quotes.py` 0 on all the project's files.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (BR)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| BR1.2 | _ib-ba-ni_ _e-ṣé-em-tum_ | נבנתה עצם, | `כַּעֲצָמִים בְּבֶטֶן הַמְּלֵאָה` (קהלת יא:ה) | cognate | גם שם העצם היא מה שנוצר בנסתר. |
| BR1.2 | _ib-ba-ni_ _e-ṣé-em-tum_ | נבנתה עצם, | `וַיִּבֶן יְהוָה אֱלֹהִים אֶת הַצֵּלָע` (בראשית ב:כב) | cognate | *banû* ↔ : אותו שורש, על עצם ועל גוף. |
| BR1.3 | _i-na_ _ši-i-ir_ [_še_₂₀]_-er-ḫa-nìm_ | בבשר הגידים | `עוֹר וּבָשָׂר תַּלְבִּישֵׁנִי; וּבַעֲצָמוֹת וְגִידִים תְּשֹׂכְכֵנִי` (איוב י:יא) | cognate | עצם, בשר וגיד בשני הטקסטים, על היווצרות הילד בבטן; מוטיב משותף. |
| BR1.5 | _i-na_ _me-e_ _ayabba_(A.AB.BA) _ša-am-ru-tim_ | במי אַיַּבָּה הסוערים, | `וַיָּסֶךְ בִּדְלָתַיִם יָם; בְּגִיחוֹ מֵרֶחֶם יֵצֵא` (איוב לח:ח) | equivalent | שם הים עצמו יוצא מרחם; כאן הרחם הוא ים. בשני הטקסטים גם דלתות ובריח (`וָאָשִׂים בְּרִיחַ וּדְלָתָיִם`, איוב לח:י; כאן 23–24). |
| BR1.8 | _a-šar_ _ṣe-eḫ-ru-um_ _ku-us-sà-a_ _i-da-a-šu_ | מקום אשר הקטן – אסורות ידיו, | `יָדֶךָ לֹא אֲסֻרוֹת` (שמואל ב ג:לד) | equivalent | אותו ביטוי, בשלילה, על גיבור מת. |
| BR1.10 | _i-in_ _ša-am-ši-im_ | עין השֶׁמֶשׁ, | `כְּעֹלְלִים לֹא רָאוּ אוֹר` (איוב ג:טז) | equivalent |  |
| BR1.10 | _i-in_ _ša-am-ši-im_ | עין השֶׁמֶשׁ, | `גַּם חֹשֶׁךְ לֹא יַחְשִׁיךְ מִמֶּךָּ` (תהלים קלט:יב) | divergence | שם אין מקום שהאל אינו רואה בו; כאן השמש אינה מגיעה, ואל אחר רואה (שורה 11). |
| BR1.11 | _i-mu-ur-šu-ú-ma_ {d}_Asar-lú-ḫi_ _ma-ri_ {d}_En-ki_ | ראה אותו אֲסַלּוּחִי, בן אֶנְקִי, | `לֹא נִכְחַד עָצְמִי מִמֶּךָּ: אֲשֶׁר עֻשֵּׂיתִי בַסֵּתֶר` (תהלים קלט:טו) | equivalent | העצם הנוצרת בסתר והאל הרואה אותה. מוטיב משותף; אין כאן תלות. |
| BR1.12 | _ip-ṭù-ur_ _ma-ak-sí-i-šu_ | פטר את מוסרותיו | `וּמוֹסְרוֹתֵיהֶם יְנַתֵּק` (תהלים קז:יד) | equivalent | שם באסירים היוצאים מחושך. |
| BR1.14 | _ṭù-ú-da-am_ _iš-ku-un-šum_ | נתיב שׂם לו, | `הַנּוֹתֵן בַּיָּם דָּרֶךְ וּבְמַיִם עַזִּים נְתִיבָה` (ישעיהו מג:טז) | equivalent | דרך ונתיב בתוך מים סוערים, במעשה של אל. שם לעם, כאן לתינוק. |
| BR1.24 | _[ru-um]-ma-a_ _da-la-t[u-(x)]_ | רפויות הדלתות. | `כִּי לֹא סָגַר דַּלְתֵי בִטְנִי` (איוב ג:י) | equivalent | דלתות על הרחם גם בפי איוב. |
| BR1.27 | _šu-ṣí_ _ra-ma-an-ka_ | הוצא את עצמך!" | `כִּי אַתָּה גֹחִי מִבָּטֶן` (תהלים כב:י) | divergence | שם האל מוציא; כאן האל רק פתח, והילד מוציא את עצמו. |
| BR2.8 | _a-ša-ar_ ⌈_še_₂₀-_er_-_ru_⌉-_um_ | מקום אשר העולל – | `כְּעֹלְלִים לֹא רָאוּ אוֹר` (איוב ג:טז) | equivalent | עם שורה 10: עוללים שלא ראו אור, שם מתים, כאן בדרך החוצה. |
| BR3.4 | _a-ša-ar_ _ma-am-ma-an_ _la_ <_i_>_-du-_[_ú_] | מקום אשר איש אינו יודע, | `נָתִיב לֹא יְדָעוֹ עָיִט` (איוב כח:ז) | equivalent | מקום נסתר ונתיב; שם אל מה שחבוי בעומק ההר. |
| BR4.9 | _[a-n]a_ _ar-ḫi-ia-mi_ _la-a_ _pe-ti-i-tim_ | "על פרתי שלא נפתחה, | `כָל פֶּטֶר רֶחֶם` (שמות יג:יב) | equivalent | הלידה הראשונה היא "פתיחה" גם בעברית, מן השורש `פטר`; כאן *petû* |
| BR4.9 | _[a-n]a_ _ar-ḫi-ia-mi_ _la-a_ _pe-ti-i-tim_ | "על פרתי שלא נפתחה, | `כָל פֶּטֶר רֶחֶם` (שמות יג:יב) | cognate `פתח` |  |
| BR4.11 | _[ma-na]-am-mi_ _lu-u[š-pu-ur]_ | את מי [אשלח] | `אֶת מִי אֶשְׁלַח וּמִי יֵלֶךְ לָנוּ` (ישעיהו ו:ח) | equivalent | שאלת אל המחפש שליח, מילה במילה. שם עונה אדם; כאן השליחות היא למיילדות השמימיות. |
| BR4.18 | _li-im-qú-ta-am_ _qá-aq-qá-ar-[šu]m_ | ייפול אל הקרקע!" | `יְשׁוּעֹת בַּל נַעֲשֶׂה אֶרֶץ וּבַל יִפְּלוּ יֹשְׁבֵי תֵבֵל` (ישעיהו כו:יח) | equivalent | "ליפול" במובן להיוולד, אחרי הרה שיולדת רוח. |
| BR6.5 | [_l_]_i-ti_ _i-qá-da_{?}_-da_{?} | פרתי קָדָה, | `תִּכְרַעְנָה יַלְדֵיהֶן תְּפַלַּחְנָה` (איוב לט:ג) | equivalent | חיות כורעות ללדת. |
| BR8.8 | ⌈ma-še⌉-ma-ta še-em im-mi-in-si ‖ _ki-ma_ _e-le-ep_ _ri-qí_ _ri-qí_ _ma-li-a-at_ | כמו ספינת בשמים, בשמים מלאה היא; | `הָיְתָה כָּאֳנִיּוֹת סוֹחֵר; מִמֶּרְחָק תָּבִיא לַחְמָהּ` (משלי לא:יד) | equivalent | אישה כאוניית סוחר עמוסה. מוטיב משותף; שם המשא הוא לחם הבית, כאן הילד. |
| BR8.11 | ma-gu-ug-za-gi-na gu-ug-za-gi-na im-mi-i[n-si] ‖ _ki-ma_ _e-le-ep_ _sa-am-tim_ _ù_ _uq-ni-im_ _sa-am-t_[_a-am_ _ù_ _uq-na-am_ _ma-li-a-at_] | כמו ספינת אודם וספיר, אודם [וספיר מלאה היא]; | `אֹדֶם פִּטְדָה וּבָרֶקֶת` (שמות כח:יז) | equivalent | אותן אבנים; *uqnû* היא לפיס לזולי, הספיר של המקרא. |
| BR8.13 | ma kar za-la-na kar-ta ba-an-ta-ge₄ ‖ _a-na_ _ka-ar_ _ta-ši-la-tim_ _i-te-i-_i[_l_] | אל נמל החגיגות נקשרה. | `וַיַּנְחֵם אֶל מְחוֹז חֶפְצָם` (תהלים קז:ל) | equivalent | סוף טוב של סערה בים, אל החוף הרצוי. |
| BR8.36 | [tukum-bi ni]n?-ta x tukul-a-ni igi [mu-u]n-ši-in-bar ‖ [_šum-ma_] ⌈_ma_⌉_-ar_ _a-na_ _ka-ki_ _šu-a-ši_ [_ip-pa_]_-_⌈_li-su_⌉ | [אם] בן הוא – אל הנשק שלו הסתכלו; | `וּרְאִיתֶן עַל הָאָבְנָיִם: אִם בֵּן הוּא וַהֲמִתֶּן אֹתוֹ וְאִם בַּת הִוא וָחָיָה` (שמות א:טז) | equivalent | אותו מעמד ואותו משפט כפול: מסתכלים ברגע הלידה, "אם בן … אם בת". שם ההבחנה גוזרת מוות או חיים; כאן היא רק הבחנה. |

### Parallels index (BB)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| BB1.4 | _lu-ú_ _ta-ta-mar_ {d}UTU _nu-r_[_a-am_?] | אכן ראית את השֶׁמֶשׁ, האור. | `לָמָּה יִתֵּן לְעָמֵל אוֹר` (איוב ג:כ) | equivalent | שם מי שיצא מן הבטן אל האור שואל "למה"; כאן שואלים אותו "למה", והאור הוא טובה. |
| BB1.10 | _ta-ad-da-li-ip_ _mu-še-ni-iq-ta-am_ | הדרת שינה מן המינקת. | `וַתִּדַּד שְׁנָתִי מֵעֵינָי` (בראשית לא:מ) | equivalent |  |
| BB1.12 | _ú-ul_ _i-ṣa-al-la-al_ | אינו ישן, | `הִנֵּה לֹא יָנוּם וְלֹא יִישָׁן שׁוֹמֵר יִשְׂרָאֵל` (תהלים קכא:ד) | divergence | שם אי־השינה של האל היא שמירה; כאן היא תקלה, והאל זקוק לשנתו. |
| BB1.15 | [_m_]_a-an-na-am_ _lu-uš-pu-ur_ | את מי אשלח | `אֶת מִי אֶשְׁלַח וּמִי יֵלֶךְ לָנוּ` (ישעיהו ו:ח) | equivalent | שאלת המשלח, מילה במילה. |
| BB1.18 | _a-na_ _ma-aṣ-ṣa-ra-tim_ | לנצירות: | `רֹאשׁ הָאַשְׁמֹרֶת הַתִּיכוֹנָה` (שופטים ז:יט) | equivalent | לילה של שלוש משמרות. |
| BB1.25 | _a-li-ik_ _warki_(EGIR) _alpī_(GUD.ḪÁ) _ši-it-ta-šu_ | ההולך אחרי השוורים את שנתו | `מְתוּקָה שְׁנַת הָעֹבֵד` (קהלת ה:יא) | equivalent | שנתו הטובה של מי שעמל כל היום. |
| BB3.5 | _ì-lí_ _bi-tim_ _te-ed-ki_ _ku-sa-ri-_[_k_]_u-u_[_m_] _i-gi-il-_TIM | את אֵל הבית הערת, הכּוּסָרִיכּוּ הקיץ: | `אוּלַי יָשֵׁן הוּא וְיִקָץ` (מלכים א יח:כז) | equivalent | אל ישן שקול גדול מקיץ אותו; שם לעג, כאן תלונה של ממש. |
| BB3.11 | _li-im-qù-ta-šum_ _ši-tum_ | תיפול עליו שינה! | `וְתַרְדֵּמָה נָפְלָה עַל אַבְרָם` (בראשית טו:יב); `וַיַּפֵּל יְהוָה אֱלֹהִים תַּרְדֵּמָה עַל הָאָדָם` (בראשית ב:כא) | equivalent | השינה "נופלת" על הישן באותו ציור. |
| BB3.11 | _li-im-qù-ta-šum_ _ši-tum_ | תיפול עליו שינה! | `כְּגִבּוֹר מִתְרוֹנֵן מִיָּיִן` (תהלים עח:סה) | equivalent | שנת היין. |
| BB4.15 | [_l_]_u-ub-bu-ša-at_ _ša-li-ta-am_ | לבוש שִׁלְיָה – | `וּבְשִׁלְיָתָהּ הַיּוֹצֵת מִבֵּין רַגְלֶיהָ` (דברים כח:נז) | cognate | אותה מילה. |
| BB4.15 | [_l_]_u-ub-bu-ša-at_ _ša-li-ta-am_ | לבוש שִׁלְיָה – | `בְּשׂוּמִי עָנָן לְבֻשׁוֹ; וַעֲרָפֶל חֲתֻלָּתוֹ` (איוב לח:ט) | equivalent | לבוש ליוצא מרחם, שם לים. |

### Parallels index (LM)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| LM1.7 | _i-ḫa-lu-up_ _ṣé-ra-am_ | חומקת דרך הצִיר; | `כִּי עָלָה מָוֶת בְּחַלּוֹנֵינוּ … לְהַכְרִית עוֹלָל מִחוּץ` (ירמיהו ט:כ) | equivalent | המוות נכנס אל הבית שלא דרך הדלת, ולוקח עוללים. |
| LM1.16 | _ep-ra-am_ _pí-ki_ | בעפר – את פיך, | `יִתֵּן בֶּעָפָר פִּיהוּ` (איכה ג:כט) | equivalent | פה בעפר; שם האדם עושה זאת בעצמו, כאן ממלאים בעפר את פיה של למשתו (19). |
| LM2.4 | _ú-ul_ _ša-ab-sà-at_ _ú-ka-ap-pa-ar_ _š[e]-er-ra-am_ | לא מיילדת היא – ומקנחת את העולל, | `וּבְמַיִם לֹא רֻחַצְתְּ לְמִשְׁעִי` (יחזקאל טז:ד) | equivalent | מעשי המיילדת בתינוק שזה עתה נולד: חיתוך הטבור, הרחצה. |
| LM2.5 | _wa-ra-aḫ_ _e-ri-a-tim_ _im-ta-na-an-nu_ | את ירח ההרות היא מונה ומונה, | `תִּסְפֹּר יְרָחִים תְּמַלֶּאנָה; וְיָדַעְתָּ עֵת לִדְתָּנָה` (איוב לט:ב) | equivalent | ספירת ירחי ההריון; שם האל יודע ואיש אחר אינו יודע, כאן האויבת סופרת ומחכה. *warḫu* ו*manû* |
| LM2.5 | _wa-ra-aḫ_ _e-ri-a-tim_ _im-ta-na-an-nu_ | את ירח ההרות היא מונה ומונה, | `תִּסְפֹּר יְרָחִים תְּמַלֶּאנָה; וְיָדַעְתָּ עֵת לִדְתָּנָה` (איוב לט:ב) | cognate | `ירח`, `מנה`. |
| LM3.12 | _ša-ma-e_ : _i-pu-ṣa-ší_ | השמים ריסק אותה | `אֵיךְ נָפַלְתָּ מִשָּׁמַיִם הֵילֵל בֶּן שָׁחַר; נִגְדַּעְתָּ לָאָרֶץ` (ישעיהו יד:יב) | equivalent | יצור שמימי מושלך מן השמים אל הארץ בשל מה שחשב. מוטיב משותף. |
| LM4.14 | _na-pu-ṣú-um_ _tù-na-pí-_/_iṣ_ | נַפֵּץ ניפצה, | `שֶׁיֹּאחֵז וְנִפֵּץ אֶת עֹלָלַיִךְ אֶל הַסָּלַע` (תהלים קלז:ט) | cognate | אותו פועל, על קטנים. שם כובשים, כאן למשתו. |
| LM5.7 | _[...as-ku]-pa-ti_ _ma-za-[zu-ša_ _]_ | […] מפתנים מעמדה; | `לַפֶּתַח חַטָּאת רֹבֵץ` (בראשית ד:ז) | equivalent | רובץ בפתח; כאן שתי השורות יחד, מקום רביצה (5) ומפתן. |
| LM6.13 | _ú-ul_ _i-ip-te_ _[ḫ]a-wi-[i_?_-ru-u]m_ | לא פתח חתן | `וַתֵּבְךְּ עַל בְּתוּלֶיהָ עַל הֶהָרִים` (שופטים יא:לח) | equivalent | נערה שמתה לפני נישואיה, ובנות גילה הזוכרות אותה בכל שנה. מוטיב משותף. |
| LM6.20 | _še_₂₀_-e-er-ra-a[m]_ | עולל. | `הָבָה לִּי בָנִים וְאִם אַיִן מֵתָה אָנֹכִי` (בראשית ל:א) | equivalent |  |

### Parallels index (EE)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| EE1.7 | _bé-tám_ : _ša-gi_₄_-ma-am_ : _tí-li-šu_ | את הבית ההומה לתל | `וַיְשִׂימֶהָ תֵּל עוֹלָם שְׁמָמָה` (יהושע ח:כח) | cognate | "לשׂום לתל", אותו שם ואותו ציור; שם עיר, כאן בית אחד. |
| EE1.17 | _la-mu-tum_ : _a-tí_ : _ší-ip-tum_ | רעה את! הקסם | `אַל תִּלְחַם אֶת לֶחֶם רַע עָיִן` (משלי כג:ו) | equivalent | שם אדם צר עין; כאן העין עצמה היא הרעה. "עין הרע" של העברית המאוחרת קרובה יותר. |
| EE3.13' | _i-ta-ṣi_ _ì-lí_ _bi-tim_ | יצא אֵל הבית. | `וַיֵּצֵא כְּבוֹד יְהוָה מֵעַל מִפְתַּן הַבָּיִת` (יחזקאל י:יח) | equivalent | אל היוצא מביתו כשהוא נפגע; שם מקדש של עם, כאן פינה בבית. |
| EE4.9 | _i-ši-i-ma_ _i-ni-ka_ | שא את עיניך: | `שָׂא נָא עֵינֶיךָ וּרְאֵה` (בראשית יג:יד) | cognate | אותו צירוף, אותו פועל, אותה מילה לעין. |
| EE4.12 | ⌈_ú_?⌉-[_u_]_l_? _im-ta-ag-ga-ra_ | אינם מסכימים זה עם זה: | `הִנֵּה מַה טּוֹב וּמַה נָּעִים שֶׁבֶת אַחִים גַּם יָחַד` (תהלים קלג:א) | divergence | אותו מראה, אחים יושבים יחד; כאן העין כבר עברה ביניהם. |
| EE4.20 | IGI _li-tu-ur_ _a-na_ _be-lí-_[_ša_] | העין תשוב אל בעליה! | `יָשׁוּב עֲמָלוֹ בְרֹאשׁוֹ` (תהלים ז:יז) | equivalent | הרע שב אל בעליו. |

### Parallels index (DG)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| DG2.4 | _as-ku-pa-tum_ _na-ar-ba-ṣu-šu_ | המפתן – מקום רביצתו. | `לַפֶּתַח חַטָּאת רֹבֵץ` (בראשית ד:ז) | equivalent | הרובץ בפתח, מוכן; השורש `רבץ` |
| DG2.4 | _as-ku-pa-tum_ _na-ar-ba-ṣu-šu_ | המפתן – מקום רביצתו. | `לַפֶּתַח חַטָּאת רֹבֵץ` (בראשית ד:ז) | cognate | בשני הטקסטים, כאן על כלב. |
| DG4.11 | _at-la-ak_ ⌈ḪUL?⌉ x [...] x x-ú | לך לך, *רע* … […] … | `לֶךְ לְךָ מֵאַרְצְךָ` (בראשית יב:א) | equivalent | גם ה־Gt של *alāku* וגם "לך לך" מציינים הליכה מכאן והלאה; כאן בגירוש. |
| DG6.14 | [x ]x _i-na_ _ru-qí_ _ta-ra-ba-ak-ma_ | […] … בקלחת תרתיח, | `מֻרְבֶּכֶת תְּבִיאֶנָּה` (ויקרא ו:יד) | cognate | אותו שורש, `רבך`, על תערובת בשמן. |

### Parallels index (SC)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| SC2.17' | [_i-na_ _ṭī_]_dim_([I]M) _ša_ _qá-ti-ia_ | בטיט של ידיי | `זְכָר נָא כִּי כַחֹמֶר עֲשִׂיתָנִי` (איוב י:ט) | equivalent | יצור מטיט, מעשה ידיים; שם היצור מדבר אל יוצרו, כאן היוצר אל יצירו. |
| SC3.7 | _ni-im-mé-li-la-aš-šu_ _i-na_ _qá-ti-ni_ | נשׂחק בו בידינו! | `הַתְשַׂחֶק בּוֹ כַּצִּפּוֹר` (איוב מ:כט) | equivalent | משחק ביד ביצור שאי אפשר ללכדו. |
| SC3.7 | _ni-im-mé-li-la-aš-šu_ _i-na_ _qá-ti-ni_ | נשׂחק בו בידינו! | `וְשִׁעֲשַׁע יוֹנֵק עַל חֻר פָּתֶן` (ישעיהו יא:ח) | equivalent | ארסי שנעשה צעצוע. |
| SC4.13 | _ú-qá-a_ _e-eṭ-lam_ _ša_ _il-šu_ | מקווה הוא לעלם אשר אֵלוֹ | `לִי קִוּוּ רְשָׁעִים לְאַבְּדֵנִי` (תהלים קיט:צה) | cognate | אותו פועל, של אורב הממתין לקורבנו. |
| SC10.9 | _im-ta_ _i-šu_ _i-na_ _na-al-ba-ni_ | חֵמָה יש לו במַלְבֵּן. | `חֲמַת תַּנִּינִם יֵינָם` (דברים לב:לג) | cognate | *imtu* ו`חמה`, ארס. |

### Parallels index (SN)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| SN1.13 | _šu-ba-dam_ _ṣerri_(MUŠ) _la_ _ši-ip-tim_ | את שׁוּבָּדוּ, נחש אשר אין לו קסם, | `נְחָשִׁים צִפְעֹנִים אֲשֶׁר אֵין לָהֶם לָחַשׁ` (ירמיהו ח:יז); `אֲשֶׁר לֹא יִשְׁמַע לְקוֹל מְלַחֲשִׁים` (תהלים נח:ו) | equivalent | אותו צירוף ממש: נחש שאין נגדו לחש. גם . |
| SN2.1 | _[í]d-⌈ug⌉-lá-at_! _ú-li-is-sú_ | חִדֶּקֶל ילדה אותו, | `וְשֵׁם הַנָּהָר הַשְּׁלִישִׁי חִדֶּקֶל` (בראשית ב:יד) | cognate | אותו שם. |
| SN2.2 | {íd}_Ù-la-a_ _ú-ra-ab-bi-i-šu_ | אוּלַי גידלה אותו; | `וַאֲנִי הָיִיתִי עַל אוּבַל אוּלָי` (דניאל ח:ב) | cognate | אותו נהר, בעילם. |
| SN2.7 | _[_(x)] _⌈_x_⌉_ BÍL _ša_ AN _pí-ta-aš-šu-lam_ _id-di-iš-š[um]_ | … … של השמים, את הזחילה נתן לו. | `עַל גְּחֹנְךָ תֵלֵךְ` (בראשית ג:יד) | divergence | גם שם אל נותן לנחש את הזחילה; שם כקללה, כאן כמתנה. |

### Parallels index (WM)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| WM1.1 | _am-ḫa-aṣ-ka_ | מחצתיך | — | cognate | *maḫāṣu* `מחץ`. |
| WM1.8 | _a-na_ _na-ḫi-ri-im_ _ša_ _ap-pí-im_ | אל נחיר האף. | — | cognate | *naḫīru* `נחיר`, *appu* `אף`. |
| WM1.10 | _ti-bu-ti_ _er-bi-im_ | קימת הארבה | `וְרוּחַ הַקָּדִים נָשָׂא אֶת הָאַרְבֶּה` (שמות י:יג) | cognate | *erbû* `ארבה`; השווה , שם רוח הקדים נושאת אותו; כאן הזבוב הוא שיקום כמוהו. |
| WM2.5 | _bīt(É)_ _E-sikil-la_ _as-ku-pa-as-sú_ _bu-ra-šu_ | בית אֶסִיכִּילָה – מפתנו ברוש, | — | cognate | *burāšu* `ברוש`. |
| WM2.7 | _ši-ir_ _bītum(É)_ _šu-ú-ur_ _as-ku-pu_ | *בשר* הוא הבית, *פר* הוא המפתן. | — | cognate | *šūru* ↔ `שור`; כאן `פר`, כי `שור` הוא *alpu*. |
| WM2.8 | _nam-ma-áš-ti_ _šu_!_-ṣi-i_ _ra-ma-_⌈_an_⌉_-ki_ | רומשת, הוציאי את עצמך! | `נֶפֶשׁ הַחַיָּה הָרֹמֶשֶׂת` (בראשית א:כא) | equivalent | שתי הלשונות קוראות לכל מה שזוחל ונע בשם אחד, בנקבה. |
| WM2.11 | _i-na_ _pî_(KA) _ḫu-ur-ri-i-⌈ki⌉_ | בפי חורךְ | — | cognate | *ḫurru* `חור`. |
| WM3.9 | _i-nu-ma_ {d}_Gu-la_ _il-li-ku_ _mu-tu-tam_ _kal-bu_ _il-li-ku_ _wa-ar-ki-i-ša_ | כאשר הלכה גּוּלָה *בגבריות*, הכלבים הלכו אחריה, | — | cognate | *mutu* ↔ `מתים` (אנשים). |
| WM4.1 | {d}_A-nu_ _ir-ḫi-a-am_ _ša-me-e_ _ša-mu-ú_ _er-ṣe-tam_ _ul-d_[_u-n_]_im_ | אָנוּ עיבר את השמים, השמים את הארץ ילדו; | — | cognate | *walādu* `ילד`. |
| WM4.2 | _er-ṣe-tum_ _ú-li-id_ _bu-ša-am_ _bu-šum_ _ú-li-id_ _lu-ḫu-ma-a-am_ | הארץ ילדה באושה, הבאושה ילדה טין, | `בָאְשׁוֹ` (יואל ב:כ) | cognate | *buʾšu* ↔ . |
| WM4.3 | _lu-ḫu-mu-um_ _ú-li-id_ _zu_!_-ba_! _zu_!_-u_[_b_]_-bu_ _ú-li-id_ _tu-ul-tam_ | הטין ילד זבוב, הזבוב ילד תולעת, | `וַיָּרֻם תּוֹלָעִים וַיִּבְאַשׁ` (שמות טז:כ) | cognate | *zubbu* `זבוב`, *tūltu* `תולעת`. הרקב, הבאושה והתולעת באים יחד גם ב |
| WM4.3 | _lu-ḫu-mu-um_ _ú-li-id_ _zu_!_-ba_! _zu_!_-u_[_b_]_-bu_ _ú-li-id_ _tu-ul-tam_ | הטין ילד זבוב, הזבוב ילד תולעת, | `וַיָּרֻם תּוֹלָעִים וַיִּבְאַשׁ` (שמות טז:כ) | equivalent | שם במן שהותירו עד הבוקר. |
| WM4.4 | _tu-ul-tum_ _mārat_(DUMU!.SAL!) {d}_Gu-la_ _lu-ul-lu-um-tam_ _lu-ub-bu-ša-at_ _da-mi_ _ḫa-ab-ra-at_ | התולעת, בת גּוּלָה, *בגד־דרך* לבושה, *סמיכת דם*, | `לָבַשׁ בְּשָׂרִי רִמָּה` (איוב ז:ה) | equivalent | שם הבשר לובש תולעים, כאן התולעת היא הלבושה. |
| WM4.6 | _id-⌈di_ _ši-ip-tam_ {d}_Da-mu_ _ù_ {d}_Gu-la⌉_ _ú-ni-ra_ ⌈_tu-ul-tam_⌉ [_e_?-_bi_?]_-_⌈_tam_?⌉/ _iṭ-bu-uḫ-šu-⌈nu-ti⌉_ _a-na_ _ṣ_[_e_?]_-eḫ_?!_-r_[_i_?-_im_?] | השליך קסם דָּמוּ וגּוּלָה, קטלו את התולעת [העבה]; טבח אותם עבור הקטן. | — | cognate | *ṭabāḫu* `טבח`. |
| WM4.7 | _ip-te_ _pí-i-šu_ _iṣ-ṣa-bat_ _tu-la-a-am_ _iš-ši-i-ma_ _i-ni-šu_ _i-_[_ni_?_-iq_?] | פתח את פיו, אחז בשד, נשא את עיניו, [ינק]. | — | cognate | *enēqu* `ינק`. |
| WM5.1 | _tu-ul-tum_ _la_ _t_[_a-ka-li_] | תולעת, לא [תאכלי] | — | cognate | *akālu* `אכל`. |
| WM5.2 | _níg-gal-la_ ⌈_ša_ _ṣur_⌉-[_ri-im_] | את מגל הצור! | — | cognate | אולי *ṣurru* ↔ `צור`, אבן שמחתכים בה. |
| WM5.3 | _t_[_e_]-_l_[_i_] ⌈_a-na_ _ša-di_⌉_-i_ | תעלי אל ההר! | — | cognate | *elû* `עלה`. |
| WM5.5 | _i-ti-li_ _li-ṣa-li-lu_-⌈_ni-ik_⌉_-ki_ | שכבי, יְיַשְּׁנוּךְ | `וַתְּיַשְּׁנֵהוּ` (שופטים טז:יט) | equivalent |  |
| WM5.8 | _i-ba-lu-ṭa-am-ma_ | יחיה – | `יִחְיוּ מֵתֶיךָ נְבֵלָתִי יְקוּמוּן` (ישעיהו כו:יט) | divergence | שם הבטחה, כאן דבר שלא יקרה, ולכן הוא מידה לזמן שאין לו סוף. |
| WM5.15 | _a-na-ku_ _ri-mu_ | אני ראם | — | cognate | *rīmu* `ראם`. |
| WM6.19 | ÉN!(MIN+AN) KAL KÙ.GI _ši-na_ _i-ṭe-en-ni-a-am_ _mu-ši_ _ù_ _ur-ri-im_ | קסם. *יקר* זהב. את השן טוחנת היא לילה ויום. | — | cognate | *ṭênu* `טחן` |
| WM6.19 | ÉN!(MIN+AN) KAL KÙ.GI _ši-na_ _i-ṭe-en-ni-a-am_ _mu-ši_ _ù_ _ur-ri-im_ | קסם. *יקר* זהב. את השן טוחנת היא לילה ויום. | `וּבָטְלוּ הַטֹּחֲנוֹת כִּי מִעֵטוּ` (קהלת יב:ג) | equivalent | שם הטוחנות, לפי הפירוש המקובל, הן השיניים. |
| WM6.22 | _murram_(ŠIM.ŠEŠ) _i-na_ _mu-úḫ-ḫi_ _ši-in-ni_ _ša_ _t_[_u_]-⌈_ul-tum_⌉ [x x x x x] | מור על פני השן של התולעת […] | — | cognate | *murru* `מור`, *šinnu* `שן`. |

### Parallels index (GA)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| GA1.iii3 | B: _li-ib-bi_ {d}_Sîn_(EN.ZU) _iṣ_-[_ṣa-ba-at_] ‖ A: _li-ib-bi_ ⌈{d}_Šamaš_(UTU) _na-si_⌉-_ḫi_-⌈_šu_⌉ _iṣ-ṣa-ba-a_[_t_] | את לב סִין אחז, | — | cognate | *libbu* `לב`. המילה האכדית היא גם הלב וגם פנים הגוף, ולכן "לב" כאן הוא גם הבטן. |
| GA1.iii5 | B: _li-ib-bi_ _er-ṣe-tim_ _qé_-⌈_bi_⌉-_i_[_r-ti-šu_] ‖ A: ⌈_li_⌉-_ib-bi_ _al-pi-im_ _i-na_ _sú-pu-ri-im_ | את לב הארץ, קוֹבַרְתּוֹ, אחז, | — | cognate | *qebēru* `קבר`. |
| GA2.2 | _ù-še_₂₀_-bi-ra-am_ | העביר אליי. | — | cognate | *ebēru* `עבר`. |
| GA2.10 | _ma-an-na-am_ _lu-uš-pu-ur_ | את מי אשלח | `אֶת מִי אֶשְׁלַח וּמִי יֵלֶךְ לָנוּ` (ישעיהו ו:ח) | equivalent | אותה שאלה, "את מי אשלח". שם האל שואל והשליח יוצא אל העם; כאן אדם שואל, והשליח יוצא אל האל. |
| GA4.4 | gakkùl-gin₇! ⌈ka-bi⌉ ba-dul ‖ _ki-ma_ _ka-ak-ku-li_ [_pí_?-_šu_?] _ka-ti-im_ | כמו חבית [פיו] מכוסה; | `כִּי מָלֵתִי מִלִּים; הֱצִיקַתְנִי רוּחַ בִּטְנִי. הִנֵּה בִטְנִי כְּיַיִן לֹא יִפָּתֵחַ` (איוב לב:יח–יט) | equivalent | גם אליהוא מתאר בטן מלאה רוח ככלי משקה סתום; אצלו אלה מילים המבקשות לצאת, כאן מחלה. |
| GA4.19 | še₁₀-<gin₇> ki-šè ḫé-si-il-le _ki-ma_ _ši-it-[ti-im_ _liddi_?] | כמו צואה [ישליך], | `צֵאָתֶךָ` (דברים כג:יד) | cognate | אולי , מן *aṣû* `יצא`: שתי הלשונות קוראות לצואה על שם היציאה. |
| GA4.25 | _li-ib-bu_ _i-na-aḫ_ _l_[_i-_x x x x x] | הלב ינוח, […] | — | cognate | *nâḫu* `נוח`. |
| GA5.27 | _ša_ _a-ḫe-kà_ _e-ru-tem_ | של זרועותיך העירומות. | — | cognate | *erû* ↔ `ערום`, `ערה`. |
| GA6.1 | _ṣi-i_ _ša-a-ru-um_ _ṣi-i_ _ša-a-ru-um_ | צאי, רוח! צאי, רוח! | — | cognate | *aṣû* `יצא`. |
| GA7.34 | _ki-ma_ _al-ma-at-ti-im_ | כמו אלמנה | — | cognate | *almattu* `אלמנה`. |
| GA7.37 | _i-pu-uḫ-an-ni_ _ku-ku-id_?_-ri_ | ניפח לי את קיבתי. | — | cognate | *napāḫu* `נפח`. |
| GA8.3 | [_mu-ṣa_]_-a-am_ _ú-ul_ ⌈_i-šu_⌉ | [מוצא] אין לו. | — | cognate | *mūṣû* `מוצא`. |
| GA8.6 | [_a_]-⌈_na_ _mu-uḫ_⌉_-ḫi_ {ḪI} _ta-li_[_m_] _ša_ _É-a_ _É-a_ _ir-ka_!_-ab_ | על פני ה*אח* של אֵאָה רכב אֵאָה. | — | cognate | *rakābu* `רכב`. |
| GA9.2' | _ša-ra-am_ _le-_<_em_>_-na-am_ | רוח רעה, | `רוּחַ אֱלֹהִים רָעָה` (שמואל א טז:טו) | equivalent | אותן שתי מילים; שם רוח שנשלחה מאת האל והיא מבעתת את הנפש, כאן רוח בבטנה של בהמה. |
| GA9.10' | _ki-ik-ki-it-tum_ _a-na_ 1 _qa_ _me-e_ | הטקס: אל 1 קב מים | מלכים ב ו:כה | cognate | אולי *qû* `קב` (מלכים ב ו:כה): מידת נפח קטנה. |
| GA9.12' | _ta-ša-aq-qí-šu-ma_ | ותשקה אותו, | — | cognate | *šaqû* `השקה`. |
| GA9.13' | _mu-da-ab-bi-ba-am_ _i-na_ _pi-šu_ _ta-ša-ak-ka-an_ | *מדובב* בפיו תשׂים, | `דּוֹבֵב שִׂפְתֵי יְשֵׁנִים` (שיר השירים ז:י) | cognate | אותו שורש, מה שמניע שפתיים. |
| GA10.5 | _bu-ul_ {d}_Šákkan_ _rēšam_(SAG) [_l_]_u-šu-ri-ma_ | את בהמת שַׁכַּן – את הראש *הָרָה אעשה נא*! | — | cognate | *erû* `הרה`. |
| GA10.10 | _bēlet-ilī_({d}Maḫ) _be-le-et_ _re-mi-im_ | בֵּלֶת־אִילִי, גבירת הרחם! | — | cognate | *rēmu* `רחם`. |
| GA10.12 | ⌈_kap_⌉_-pa-šu_ _lu-pu-ut_ | גע בכפו, | — | cognate | *kappu* `כף`; SEAL רושם את הלמה "כנף" ומתרגם "יד". |
| GA10.13 | _zu-qá-as-sú_ _i-ši_ _ti-bé-e_!_-mi_ _/_ _qí-bi-šum_ | שׂא סנטרו, "קום!" אמור לו. | — | cognate | *našû* `נשא`. |
| GA11.6' | _eṭ-lu-um_ _a-a-nu-um_ _ta-al-la-ka-am_ | "עלם, מאין תבוא?" | `אָנָה תֵלֵךְ וּמֵאַיִן תָּבוֹא` (שופטים יט:יז) | equivalent | שאלתו של אדם אל עובר דרך; מוטיב משותף. |
| GA11.7' | _iš-tu_ _ṣe-ri-im_ _a-na_ _na-ga-aš_ _sà-bi-tim_ / _pa-nu-ú-a_ _ša-ak-nu_ | "מן השדה, ללכת אל מוכרת השכר פניי שׂומים." | `וַיָּשֶׂם אֶת פָּנָיו הַר הַגִּלְעָד` (בראשית לא:כא) | equivalent | אותו ניב: לשים פנים אל מקום היעד. |
| GA11.13' | _i-ba-ak-ki_ _sà-bi-tum_ _eḫ-te-pe-e_ _na-am-zi-tam_ | בוכה מוכרת השכר, שברתי את הגיגית; | — | cognate | *bakû* `בכה`. |
| GA11.14' | _qú-ú-lam_ _at-ta-di_ _e-li_ _ku-sí-a-tim_ | דממה השלכתי על הכיסאות, | — | cognate | *kussû* `כיסא`. |
| GA12.v39 | A: _ša-mu-ú_ _er-ṣe-ta-am_ _ir-ḫu-ú_ ‖ B: _ša-mu-ú_ _er-ṣe-ta-am_ _ir-ḫu-ú_ | השמים את הארץ עיברו, | `כִּי אִם הִרְוָה אֶת הָאָרֶץ וְהוֹלִידָהּ וְהִצְמִיחָהּ` (ישעיהו נה:י) | equivalent | הגשם מן השמים "מוליד" את הארץ; שם זה דימוי לדבר האל, כאן השמים עצמם הם הַמְעַבֵּר. |
| GA12.v40 | A: _b_[_u_]_-ul_ {d}_Šákkan_ _ir-ta-ak_-⌈_bu_⌉ ‖ B: _bu-ul_ {d}_Šákkan_ _i-na_ _ṣe-ri-im_ _ir-ta-ak-bu_ | בהמת שַׁכַּן בשדה רכבו זה על זה. | — | cognate | *rakābu* `רכב`. |
| GA12.v46 | [x x x] ⌈x x x-_tim_?⌉ _ši-ti-a_-[_am_] | […] … שְׁתֵה לי! | — | cognate | *šatû* `שתה`. |

### Parallels index (DS)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| DS1.11 | _úḫ-ta-mi-iṭ_ _i-me-ri_ _ka-lu-mi_ | הלהיט כבשים, טלאים, | `אֵשׁ אֱלֹהִים נָפְלָה מִן הַשָּׁמַיִם וַתִּבְעַר בַּצֹּאן וּבַנְּעָרִים וַתֹּאכְלֵם` (איוב א:טז) | equivalent | אש היורדת מן השמים ופוגעת בצאן ובנערים יחד, אותו זוג נפגעים. שם אסון אחד, כאן מחלה. מוטיב משותף. |
| DS1.12 | _uḫ-ta-di-_<_ir_?/_ru_?> _ṣú-ḫa-re-e_ _i-na_ _bu-ud_ _ta-ri-tim_ | הפחיד נערים על כתף האומנת. | `כַּאֲשֶׁר יִשָּׂא הָאֹמֵן אֶת הַיֹּנֵק` (במדבר יא:יב) | equivalent | הקטן הנישא בידי אומן. |
| DS1.13 | _ma-an-na_ _lu--pu-ur_ _ù_ _lu-wa-ir_ | את מי אשלח ואצווה | `אֶת מִי אֶשְׁלַח וּמִי יֵלֶךְ לָנוּ` (ישעיהו ו:ח) | equivalent | אותה שאלה, מילה במילה בראשה; שם האל מחפש שליח אל אנשים, כאן אדם מחפש שליח אל אלות. |
| DS1.19 | _li-sà-ba-ni_ _me-e_ _ta_-⌈_me_⌉-[_tim_] _e-lu-ti_ | ישאבו לי מי ים טהורים, | `וְנָתַן עָלָיו מַיִם חַיִּים אֶל כֶּלִי` (במדבר יט:יז) | equivalent | מים מן המקור בתוך כלי, ואחריהם הזאה (פסוק יח, `וְהִזָּה`). שם לטהר מטומאת מת, כאן לכבות מחלה. |
| DS3.6 | _an-na-nu-um_ _er-ṣe-tum_ _šu-nu-ti_ _im-ḫu-ur_ | כאן הארץ אותם קיבלה. | `אֲשֶׁר פָּצְתָה אֶת פִּיהָ לָקַחַת אֶת דְּמֵי אָחִיךָ` (בראשית ד:יא) | divergence | הארץ המקבלת אליה את הרע; שם היא מקבלת דם, כאן את המחלות. |
| DS3.8 | _ki-ma_ _qù-ut-ri-i[m_ _]_ _e-l[i]_ _š[a]-ma-n[i_?_]_ | כמו קיטור עֲלֵה *אל השמים*, | `וְהִנֵּה עָלָה קִיטֹר הָאָרֶץ כְּקִיטֹר הַכִּבְשָׁן` (בראשית יט:כח) | cognate | *qutru* `קיטור`, העולה. |
| DS4.13' | <_i_?>-_ta-_KU_-ul_ _i-ma-ra_ _ka-lu_!_-ma-am_ _/_ _ù_ _ṣú-ḫa-ra-am_ _i-li-im_?_-mi_? | *אכלה* כבש, טלה, / ואת הנער *תבלע*; | `וַתִּבְעַר בַּצֹּאן וּבַנְּעָרִים וַתֹּאכְלֵם` (איוב א:טז) | equivalent | גם שם האש "אוכלת" (ראו DS1.11). |
| DS5.10 | _bu-lu-um_ _li-wi-ru_ _pa-nu-š[u!]_ | "הבהמה – יאירו פניה, | `יָאֵר יְהוָה פָּנָיו אֵלֶיךָ` (במדבר ו:כה) | equivalent | פנים מאירות כסימן לטובה; שם פני האל, כאן פני הבהמה. |
| DS6.9 | _i-lu_ _qá-aš-du-tum_ _ka-lu-šu-nu_ _ša_ _ša-di-im_ _li-iš-ši-pu-ka_ | האלים הקדושים, כולם, של ההר, יְאַשְּׁפוּ אותך, | `הַחַרְטֻמִּים הָאַשָּׁפִים` (דניאל א:כ) | cognate | *āšipu* "אשף"; כאן הפועל, שהעברית אינה מכירה, והאלים הם שעושים אותו. |
| DS7.11 | _li-di-iš_ _An-nu-ni-tum_ _i-na_ _tu-i-ša_ | תדוש (אותם) אֲנוּנִיתוּ בלחשה! | — | cognate | *diāšu* `דוש`: דריסת התבואה על הגורן. |
| DS8.ii15' | _mu-bi-il_ _li-_[_iq_ _pi-i_]_m_ | מייבש חיך פה, | `דָּבַק לְשׁוֹן יוֹנֵק אֶל חִכּוֹ בַּצָּמָא` (איכה ד:ד) | equivalent | החיך היבש כסימן של סבל. |
| DS9.8' | [_u_]_l_!?-_da-šu-ú_-_ma_ _bubuʾtum_(BU.UL)_-ma_ | *ילדה אותו* הבועה, | `לִשְׁחִין פֹּרֵחַ אֲבַעְבֻּעֹת` (שמות ט:ט) | equivalent | בועות על העור כמחלה. |
| DS10.12 | _e-re-eb_ _bu-li-im_ _i-ru-ab_ _wa-ṣú_ _bu-li-im_ _iṣ-ṣí_ | בהיכנס הבהמה ייכנס, בצאת הבהמה ייצא. | `בָּרוּךְ אַתָּה בְּבֹאֶךָ; וּבָרוּךְ אַתָּה בְּצֵאתֶךָ` (דברים כח:ו) | divergence | הכניסה והיציאה כמכלול חיי היום; שם הן מתברכות, כאן המחלה מתלווה אליהן. |
| DS11.3 | _na-ša-ak_ _ba-ar-ba-ri-um_ _i-na-aš-ša-ak_ _ša-ḫa-aṭ_ _kal-bi-im_ _e-la-m_[_i_] ⌈_i-ša_⌉_-ḫi-iṭ_ | נשיכת זאב הוא נושך, זינוק כלב עֵילָמִי הוא מזנק; | `עֵילָם` (בראשית י:כב) | cognate | *našāku* `נשך`; עילם – |
| DS11.3 | _na-ša-ak_ _ba-ar-ba-ri-um_ _i-na-aš-ša-ak_ _ša-ḫa-aṭ_ _kal-bi-im_ _e-la-m_[_i_] ⌈_i-ša_⌉_-ḫi-iṭ_ | נשיכת זאב הוא נושך, זינוק כלב עֵילָמִי הוא מזנק; | `עֵילָם` (בראשית י:כב) | cognate |  |
| DS11.5 | [_ṣ_]_i-i_ _ma-aš-_⌈_ka_⌉-⌈_du_⌉-⌈_um_⌉ ⌈_la_⌉_-a-ma_ _ik-šu-du-ka_ _ṣú-ur-ru_ _na-ag-la-b_[_u_ (_ša_) {d}]_Gu-la_ | צא, משכדו, לפני שישיגו אותך תערי הצור של גּוּלָה! | `וַתִּקַּח צִפֹּרָה צֹר` (שמות ד:כה) | cognate | *ṣurru* ו`צר`, להב האבן. |
| DS12.2 | _ú-li-id_ _lu-ḫa-ma_ | ילדה טין, | — | cognate | *walādu* `ילד`. |
| DS12.6 | _šu-bu-ul-tam_ {TUM} | שיבולת, | `וְהִנֵּה שֶׁבַע שִׁבֳּלִים עֹלוֹת בְּקָנֶה אֶחָד` (בראשית מא:ה) | cognate | *šubultu* ו`שיבולת`. |
| DS13.4 | _ri-mu_ _ri-ma-ni_ / _še_₂₀_-le-bu_ _la-ba-tu_ | ראם, *ראם שבראמים*, / שועל, לביאה, | — | cognate | *rīmu* `ראם`, *šēlebu* `שועל`, *lābatu* `לביאה`. |
| DS13.10 | _li-li-i-ku_ | ילקקו. | — | equivalent | `לָקְקוּ הַכְּלָבִים אֶת דַּם נָבוֹת` (מלכים־א כא:יט) – כלבים ופצע; שם דמו של אחר, כאן פצעם שלהם, והליקוק הוא כנראה ריפוי. |
| DS14.11 | _ṣú-ḫa-ri-i_ | נערים. | `וַתִּבְעַר בַּצֹּאן וּבַנְּעָרִים וַתֹּאכְלֵם` (איוב א:טז) | equivalent | אותו זוג, צאן ונערים, באש מן השמים (ראו DS1.11). |

### Parallels index (FH)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| FH1.4 | ùz-e x-nu [ ] ‖ _e-za_ _i-mu-ur-m[a_ ] | את העז ראה, ו[…] | — | cognate | *enzu* `עז`. |
| FH1.6 | igi-lib sipa nu-dúr-dúru-na ‖ _i-da-al-li-ip_ _re-e-ú_ _ù-li_ _i-ṣa-al-la-al_ | ער הרועה, אינו ישן; | — | cognate | *rēʾû* `רועה`. |
| FH1.6 | igi-lib sipa nu-dúr-dúru-na ‖ _i-da-al-li-ip_ _re-e-ú_ _ù-li_ _i-ṣa-al-la-al_ | ער הרועה, אינו ישן; | `וַתִּדַּד שְׁנָתִי מֵעֵינָי` (בראשית לא:מ) | equivalent | גם יעקב, רועה הצאן, מתאר כך את לילותיו; הדימוי של שינה נודדת הוא של הפסוק, לא של הלוח. |
| FH1.8 | šú-šú-ba níg-ud [gi₆?] mu-un-lu-lu ‖ _ša_ _i-[t]a-na-la-ku_ _ú-mi_ _ú_ _mu-ši_ _ir-te-e-ú_ | אשר הולך והולך, ימים ולילות הוא רעה. | — | cognate | *reʾû* `רעה`. |
| FH1.14 | géštu-bi ù-mu-ni-in-gar ‖ _a-na_ _uz-ni-ša_ _ša_ _šu_!(text: _iš_)_-me-li_ _<li>-iš-ku-[u]n-ma_ | אל אוזנה של שמאל ישׂים, | — | cognate | *uznu* `אוזן`, *šumēlu* `שמאל`. |
| FH1.15 | ùz-e ù-sá-ni-gin₇ ḫé-ug₅-ga ‖ _e-zu_ _ki-ma_ _ṣa-la-li-ša_ _li-mu-ut_ | העז, כמו בשנתה, תמות! | — | cognate | *mâtu* `מת`. |
| FH1.18 | [ini]m?-šè mu-ri-gi₄ ‖ _a-na_ _a-wa-a-tim_ _la_ _i-ṣa-ba-ta-an-ni_ | לדברים לא יאחז אותי! | `מִי בַעַל דְּבָרִים יִגַּשׁ אֲלֵהֶם` (שמות כד:יד) | equivalent | בשתי הלשונות "דברים" הם גם משפט. |
| FH1.19 | erín kalam-e ḫé-si-li-dè ‖ _ṣa-bu_ _ù_ _ma-tum_ _da-li-li-ka_ _i-da-la-lu_ | הצבא והארץ את תפארתך מפארים, | — | cognate | *ṣābu* `צבא`. |
| FH2.25 | _e-ri-iq-tum_ _e-er-qá-at_ | הירוקה ירוקה. | — | cognate | *arqu* `ירוק`. |
| FH2.26 | _i-ṣí-li_ _:_ _mì-iṭ-ra-tim_ | בְּצֵל תעלות | — | cognate | *ṣillu* `צל`. |
| FH2.28 | _ba-ru-ma-tum_ _ta-ar-té-/e_ | מנומרת רָעֲתָה. | `עֲקֻדִּים נְקֻדִּים וּבְרֻדִּים` (בראשית לא:י) | equivalent | גם בצאן לבן הבהמה נקראת על שם כתמיה. |
| FH2.33 | _[š]u-ur-ší-ša_ _šu-ba-al-ku-tu[m]_ _uš-ba-al-k[i-s]í_ | שורשה הפוך הפכתי אותה. | — | cognate | *šuršu* `שורש`; המקור לפני הפועל לחיזוק, כמו `הפוך הפכתי`, הוא דרך משותפת לשתי הלשונות. |
| FH3.1 | _dí-qá-ru-mì_ _dí-qá-ru-um_ | סיר! סיר! | `סִיר אֲשֶׁר חֶלְאָתָה בָהּ` (יחזקאל כד:ו) | equivalent | גם שם פונים אל סיר, והוא בנקבה. |
| FH3.2 | _ku-ub-ta-ki_!(Text: DI) _tí-lu-ma_ | כובדךְ תל, | — | cognate | *kubtu* ↔ `כבד`, *tīlu* `תל`. |
| FH3.3 | _e-pá-ki_ _ma-lá_ _ga-ni-nem_ | *עוביךְ* מלוא המחסן, | — | cognate | *malû* `מלא`. |
| FH3.4 | _ma-ú-ki_ _tí-am-tum_ | מימייךְ הים, | — | cognate | *tiāmtu* ↔ `תהום`. |
| FH3.6 | _ma-lá_ _kà-sé-em_ | מלוא הכוס, | — | cognate | *kāsu* `כוס`. |
| FH3.13 | _ù_ _pì-tí-il_₅-_tám_ | ופתיל | — | cognate | *pitiltu* `פתיל`. |
| FH4.16 | _apum_(GIŠ.GI) _ša_ {d}_Sîn_ _qanûm_(GI) _ša_ _má-gan-na_ | אגם של סִין, קנה של מָגָן! | — | cognate | *qanû* `קנה`. |
| FH4.18 | _da-an-nu-um_ _li-ri-id_ _a-na_ _libbi_(ŠÀ) ABZUₓ(DÉ)_-e_ | החזק יירד אל לב האַפְּסוּ, | — | cognate | *warādu* `ירד`. |
| FH4.23 | _Na-zi_ _a-ba-ra-k[a-a]t_ {d}_Nin-gal_ | נַנְשֶׁה, סוכנת נִינְגַּל – | `וּתְהִי לוֹ סֹכֶנֶת` (מלכים א א:ב) | equivalent | אם הבית שבבית הגדול. |
| FH5.17' | _am-ša_!(Text: TA)_-lí_ _pa-a_ _mu-ša-nu-um_ | אתמול את המוץ *הזורה*, | — | cognate | אולי *amšāli* ↔ `אמש`. |

### Parallels index (AN)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| AN1.1 | ⌈_ú⌉-zu-um_ _i-la-ka_ _ri-ma-ni_ | הזעם הולך כראם, | `כְּתוֹעֲפֹת רְאֵם לוֹ` (במדבר כג:כב) | cognate | *rīmu* `ראם`: , כוח שאין עומד בפניו. |
| AN1.18 | _ša_ _li-ib-bi-ka_ | אשר בלבך! | `חַם לִבִּי בְּקִרְבִּי בַּהֲגִיגִי תִבְעַר אֵשׁ` (תהלים לט:ד) | equivalent | אש שבתוך הלב; שם של מי ששותק, כאן של כועס. |
| AN2.11 | _ša_ _li-bi-šu-ú_ | אשר בלבו. | `נִשְׁכַּחְתִּי כְּמֵת מִלֵּב; הָיִיתִי כִּכְלִי אֹבֵד` (תהלים לא:יג) | equivalent | לב וכלי שאבד; כאן הכלי בתוך הלב, והזעם שובר אותו. |
| AN2.16 | [_I_]-di-ig-la-at | חִדֶּקֶל, | `וְשֵׁם הַנָּהָר הַשְּׁלִישִׁי חִדֶּקֶל` (בראשית ב:יד) | cognate |  |
| AN3.4 | _el-qé_ _ma-at-na-am_ _uš-ta-pu_ _ša-ap-ti-[ka]_ | לקחתי מיתר, *אטמתי* את שפתיך, | `תֵּאָלַמְנָה שִׂפְתֵי שָׁקֶר הַדֹּבְרוֹת עַל צַדִּיק עָתָק` (תהלים לא:יט) | equivalent | בקשה ששפתי היריב ייסתמו; שם תפילה, כאן מעשה בחוט. |
| AN3.11 | _ki-ma_ _ša-mu-um_ _el_ _qa-aq-qa-ri-im_ _ḫa-ab-ra-at_ | כמו שהגשם על הקרקע *רועש*, | `יַעֲרֹף כַּמָּטָר לִקְחִי תִּזַּל כַּטַּל אִמְרָתִי` (דברים לב:ב) | equivalent | אמרה שהיא גשם על הארץ; שם גשם רך המפרה, כאן גשם רועש המשתיק. |
| AN3.14 | _a-ki_ _la_ _am-ta-ḫa-aṣ_ _le-et-k[a]_ | איך לא מחצתי את לחייך! | `כִּי הִכִּיתָ אֶת כָּל אֹיְבַי לֶחִי` (תהלים ג:ח) | equivalent | הכאת היריב על הלחי כהשפלה. |
| AN4.19 | _ap-ta-ṭa-ar_ _ri-i[k]-sà-a[m]_ x [...] | פטרתי את הַקֶּשֶׁר … […], | — | cognate | *paṭāru* `פטר`. |
| AN4.23 | _qāt_(ŠU?) {d}UTU _ku-tu-um-mi_ {d}INAN[NA]_-ma_? {d}_Ni[n-gi]r-gi_₄_-[lum]_ / _ù_ {d}Nin-MAŠ _wa-e-ru_ _la_ _te-ṭe-eḫ-ḫe-e_ _e-li-[...]_ | יד שַׁמַשׁ כסותי; אִשְׁתַּר, נִינְגִּירְגִּילוּ / ונִינְמַשׁ … לא תתקרב אל […] | `וּבְצֵל יָדִי כִּסִּיתִיךָ` (ישעיהו נא:טז) | equivalent | יד האל ככיסוי מגן. |
| AN5.11 | [x x (x)] _ša_ _a-mu-ri-qá-nim_ | […] של ירקון. | `וּבַשִּׁדָּפוֹן וּבַיֵּרָקוֹן` (דברים כח:כב) | cognate | *awurriqānu* ו`ירקון`, מחלת הצבע הצהוב־ירוק. |
| AN6.1 | [ḫul-gá]l ⌈igi⌉ [ḫul dumu ḫa-lam-ma-ke₄] ‖ _li-li-tum_ _ša_ ⌈_i_⌉-[_in-ša_ _lem-ne-et_ ...] | לִילִיתוּ, אשר עינה [רעה …], | `אַךְ שָׁם הִרְגִּיעָה לִּילִית` (ישעיהו לד:יד) | cognate | *lilītu* ו`לילית`. |
| AN6.2 | uš₇!-zu uš₇!-ri š[u dag-dag-ge nita-líl-lá-àm ì-bu-bu] ‖ _ki-iš-pu_ _ru-ḫu-ú_ _it-t_[_a_?_-na_?_-ag_?_-ga_?_-šu_?...] | כשפים, ריר [*הולכים והולכים* …], | — | cognate | `וּכְשָׁפֶיהָ הָרַבִּים` (מלכים־ב ט:כב) – *kišpu* ו`כשפים`. |
| AN6.4 | ì-gen im! abzu ḫabrud-da ḫumuze[r(SÍG.ŠAB)-re šu im-ma-ab-ti] ‖ _il-li-ik-ma_ _ṭi-ṭa-am_ _i-na_ ABZU _i-na_ _ḫu-u_[_r-ri-im_ ...] | הלכה, וטיט באפסו, בַּחוֹר […], | — | cognate | *ṭīdu* `טיט`. |
| AN6.9 | [u]š₇ kaš-e dé-a eme-gar ḫul g[i!?-ga] ‖ _ru-uḫ-tim_ _ši-ka-rum_ _id-di-ma_ _lem-ni-iš_ [...] | רוק (אל) השכר השליכה, ברוע […]; | — | cognate | *šikaru* `שכר`. |
| AN6.30 | LÚ+ LÚ uš₇!-ri-a-ni {giš}sa-šú-uš-gal ḫu-mu-šú ‖ _ša-lam-ti_ _ka-aš-ša-ap-ti_ _šu-a-ti_ (_vacat_) [_l_]_i-is-ḫu-up_ | את נבלת המכשפה ההיא {שומרית: בשבכה הגדולה} יחפה! | `מְכַשֵּׁפָה לֹא תְחַיֶּה` (שמות כב:יז) | cognate | *kaššaptu* ו`מכשפה`; שם דין, כאן בקשה, והיא כבר נקראת "נבלה". |
| AN6.32 | dumu gír-tab-ba-gin₇ uš₇-ri-a-ni uš₇!-zu!-e-ne ḫé-š[ub-b]u-uš ‖ _ki-ma_ (_vacat_) _ša_! (_vacat_) _ka-ša-ap-tam_ _šu-a-ti_ _ki-iš-pu-ša_ _li-ša-am-qí-tu-ši_! | כמו {שומרית: בני העקרב}, את המכשפה ההיא כשפיה יַפִּילוּ! | `יָשׁוּב עֲמָלוֹ בְרֹאשׁוֹ` (תהלים ז:יז) | equivalent | המעשה הרע חוזר אל עושיו. |
| AN6.43 | ⌈ur?-sag?⌉ {d}Íd-lú-r[u-gú ...] ḫé-a | {שומרית: אם *הגיבור*, נהר־המבחן, […] הוא,} | `וּבָאוּ הַמַּיִם הַמְאָרְרִים הָאֵלֶּה בְּמֵעַיִךְ` (במדבר ה:כב) | equivalent | מים המבררים אשמה נסתרת; שם מים שנשתים, כאן נהר שהנאשם נכנס אליו. |
| AN7.2 | A: _lu-mu-un-šu_ _pi-ri-iḫ-šu_ _ú-ul_ _ú-wa-aš-šar_ ‖ B: _lu-mu-un-šu_ _pi-ri-iḫ-šu_ _ú-ul_ _ú_!_-wa-šar_ | רעתו את פרחו לא תְּשַׁלַּח. | `פֹּקֵד עֲוֹן אָבוֹת עַל בָּנִים` (שמות לד:ז) | equivalent | הרעה עוברת אל הצאצאים. |
| AN7.3 | A: _za-a-ri_ _lum-nim_ _i-iṣ-ṣi-da_ _qá-ta-_[_šu_] ‖ B: _za-ri_ _lu-um-nim_ _i-ṣi-da_ _qá-ta-šu_ | זורה רעה – יקצרו ידיו! | `חֹרְשֵׁי אָוֶן וְזֹרְעֵי עָמָל יִקְצְרֻהוּ` (איוב ד:ח); `זוֹרֵעַ עַוְלָה` (משלי כב:ח) | equivalent | אותו פתגם, זריעת רע וקצירתו; גם . מוטיב משותף. *zarû* |
| AN7.3 | A: _za-a-ri_ _lum-nim_ _i-iṣ-ṣi-da_ _qá-ta-_[_šu_] ‖ B: _za-ri_ _lu-um-nim_ _i-ṣi-da_ _qá-ta-šu_ | זורה רעה – יקצרו ידיו! | `חֹרְשֵׁי אָוֶן וְזֹרְעֵי עָמָל יִקְצְרֻהוּ` (איוב ד:ח); `זוֹרֵעַ עַוְלָה` (משלי כב:ח) | cognate | `זרה`. |
| AN7.18 | 7 ŠE _sikillu_(Ú.SIKIL) _billatu_?(KAŠ.Ú!.SA!)(Text: SA.Ú) _ù_ _ṭabā_[_tu]_(A.GEŠTI[N.NA]) | 7 גרגרי סִיכִּילּוּ, בלילה וחומץ | — | cognate | *billatu* `בליל`. |
| AN7.19 | _i-na_ _ṣi-ir-ri_ _daltim_({giš}IG) _te-te-me-e[r_] | בצִיר הדלת תטמון. | `הַדֶּלֶת תִּסּוֹב עַל צִירָהּ` (משלי כו:יד) | cognate | *ṣerru* ו`ציר`, *daltu* ו`דלת`. |
| AN7.22 | _ša-ak-na-sú_ _li-bi-it-tam_ _ša_ _askuppi_(I.LU)_-šu_ | שׂוּמה לו – את לבנת מפתנו | — | cognate | *libittu* `לבנה`. |
| AN8.1 | APINₓ(AK) _er-ṣé-tam_ _i-ra-ḫi_ | המחרשה את הארץ מְעַבֶּרֶת, | `וְהוֹלִידָהּ וְהִצְמִיחָהּ` (ישעיהו נה:י) | equivalent | הארץ כמי שנעשית הרה; שם הגשם, כאן המחרשה. |
| AN8.2 | {d}_Sumuqan_ _ra-ma-na-šu_ _uš-_⌈_ša-ap_⌉ | שַׁכַּן את עצמו מְאַשֵּׁף; | `הָאַשָּׁפִים` (דניאל א:כ) | cognate | *āšipu* "אשף"; כאן הפועל, שהעברית אינה מכירה. |
| AN9.12 | [_i-n_]_a_ _da-an-nu-ti-ia_ _i-gi-ti-li-a-am_ / _a-du-uk_ _an-du-ra-ar_ _i-li_ _as-ku-un_ | בחוזקי את *חד־העין* / הרגתי, דרור האלים כוננתי. | `וּקְרָאתֶם דְּרוֹר בָּאָרֶץ` (ויקרא כה:י) | cognate | *andurāru* ו`דרור`: שחרור מעול. |
| AN11.i6' | _ta-sa-bi-ir_ | תשבור, | `כְּשֵׁבֶר נֵבֶל יוֹצְרִים` (ישעיהו ל:יד) | equivalent | שבירה ככלי חרס; *šebēru* |
| AN11.i6' | _ta-sa-bi-ir_ | תשבור, | `כְּשֵׁבֶר נֵבֶל יוֹצְרִים` (ישעיהו ל:יד) | cognate | `שבר`. |
