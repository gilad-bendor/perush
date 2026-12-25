# Review R0b: the drug table (D1–D995), 2026-12-25

**Pass 0 was blind for all 995 phrases:** `<DATA>/drugs--blind.txt` was complete before the table, the proposals or the edition were opened (one line per noun or phrase family; saved after D200, D420, D995, not after every 100). One limit: `renderings.md` §19, which the brief orders read first, names about fifteen drugs.
**The edition:** a script set each phrase beside its item in the SAE recipe (755 German and 749 English lists of 843 have the same number of items); I read about 70 recipes directly, among them those the script could not align where I had a doubt. Phrases of the other unaligned lists were compared with the TLA's glosses only.
Pass 1 was one reading of the phrases, pass 3 one reading of all 843 lists; pass 2 was done by lemma id, with `lexmap` and the list of shared Hebrew words, not as a third reading of the lists.

**Changed rows of `drugs.tsv`: 143 of 997** (one of them new: `ḏsr,t#185630`): pass 1 fidelity 59, pass 2 consistency 23, pass 3 the Hebrew 61. **`exceptions.tsv`: 8 rows added.** 166 lists changed.
`check`: all composed; `refill`: done; `verify EB1–EB12 --strict`: 0 problems. New: `tables/names.tsv`, 559 nouns (289 names, 242 transcribed, 28 compounds).

## To do for the coordinator (not my files)
| Label | Now | Better | Why |
|---|---|---|---|
| **251.1** (running), heading at **248.1** (`sections.tsv`) | `בדֶּגֶם`, `שיח הדֶּגֶם` | `בקיקיון`, `שיח הקיקיון` | *dgm*: SAE and the TLA name castor without "(?)"; `דֶּגֶם` is Hebrew for "model". The table has `זרעי קיקיון` now |
| **240.2** (running) | `מוּת של רֶכְּרֶכּ` | `מוּאֶת של …` | reads "death of"; also the goddess Mut |
| **339.5** (running) | `בנוצת עיט` | `בנוצת נשר` | *nr.t* vulture |
| **340.3** (running) | `מוח: 1` | `מוח־עצם: 1` | *jf.t* bone marrow; `מוח` reads "brain" |
| **522.6** (running) | `בקמח חֶמוּת טרי` | `בקמח זיגוג ירוק` | *qꜣw n ḥmw.t wꜣḏ.t*, the words of 524.2; SAE "Pulver aus grünem Glasfluss" |
| **734.3** (`strings.tsv`) | `וחרס צב` | `ושריון צב` | the shell |
| **548.3** (`strings.tsv`) | `חֶרוּת של שֵׁכָר` | `חֶרְוֶת של שֵׁכָר` | reads "freedom" |
| **856.6** (`strings.tsv`) | `חֶמוּ של כָּאכָּא` | `חֶמוּ של כֶּאכֶּא` | a nursery word |
| **369.3** (running), **385.5** (`strings.tsv`) | `דבש של חֶפְּרִי` | `דבש של "נהיה"` | *bj.t n.t ḫpr.j*: SAE „Honig von ‚Entstandenem‘"; 561.4 and 370.2 have `"נהיה"` |
| **221.2–223.2, 225.2** (`VESSEL` in `ebers_tables.py`) | `מידת־עָרֶק` | `מידת־עֶרֶק` | reads "arrack" |
| **all `עופות?`** (41 lists) | `שומן עופות?` | without the `?` | the mark is the TLA's doubt about one sign; `drug_list` adds it and no row can remove it. SAE has "goose fat" everywhere without "(?)" |

## Notable changes
1. **801.2, 802.2** *ḥmꜣ.t* (105100): `מלח טרי` ("fresh salt") → `חֶמָאִית טרייה`, the plant of 858.8.
2. **523.2, 793.2, 794.2** *šꜣ.w* (151290): `כוסברה יבשה של אדם` ("dry coriander of a human") → `צואה יבשה של אדם`.
3. **108.2** *sꜣp.t tꜣ*: `עלה־לוטוס, עפר` (two drugs) → `עלה־לוטוס של הארץ`; **186.2** `זרעים, ערער` → `גרגרי ערער`, **213.2** `צואה, חתול` → `צואת חתול`, **369.5** `השני, מרשם` → `המרשם השני`, **576.2** `… 7, של עפר` → `אִיכּוּ של עפר: 7` (exceptions).
4. **180.2** *dp ds*: `שומן ראש־צור` ("of a flint-head") → `שומן שבראש הכד` (*ds* the jug).
5. **444.2** *ꜣbw* (82): `יֵב` (Elephantine) → `אָבּוּ`, as 181.3. **409.2, 737.2** `עיט` → `נשר`. **142.2** `תאו` (buffalo) → `אנטילופה`. **453.2** `חתול` → `חתולה`. **585.2** `חלב נקבה` → `חלב פרה`.
6. **203.12** *ꜥꜣ.t*: `אבן־חן` → `עָאַת` (SAE: written with a grain).
7. **325.2** `אָאוּת־לב` → `שמחת־הלב`, **595.2** `כָּאת־שׁוּת` → `מלאכת־נוצה`, **790.2** `חֶרִי־פֶּדֶדוּ` → `אשר־תחת־הפֶּדֶדוּ`: transparent compounds.
8. **71.2, 514.2, 835.2, 837.2, 503.2**: the adjective belonged to the other noun (`שקמה יבשה` → `קָאָא יבש של שקמה` …).
9. **25.2, 437.2, 601.2, 123.2** `זרעי דֶּגֶם` → `זרעי קיקיון`; what is pressed from them `שמן`, not `שומן`.
10. *kꜣp* `סיבים` → `רצועות` (460.2, 515.2: `רצועות מורטבות בקטורת`); *ftt* `פתיל` → `סיב`; *pꜣq.yt* of a tortoise `שריון`; *ꜥmm* `מוח` → `עֶמֶם` (128.2); *ḫsꜣ.yt* 614, 666 = `חָאסִית`; *njwjw* = `נִיאָיָא` (one lemma); *jwb.t* = `פת־בִּית`.
11. *ntr* the plant `צמח־נֶתֶר`, *nṯr.yt* `נתרון־נֶצֶ׳רִית` (`נֶתֶר` alone is natron, `נֶצֶ׳רִית` was near "Christian").
12. Heard as Hebrew: `עץ־אִימָא` ("mother's tree") → `עץ־אִיאָם`; `כָּאכָּא`; `מוּת`; `חֶרוּת`; `חֶמוּת` ("mother-in-law") → `חֶמְוֶת`; `חֶנוּת` ("shop") → `חֶנְוֶת`; `קוּס` → `קוּסַי`; `פֶּנֶס` ("lantern") → `רגב`; bare `מָאד`, `וָאם`, `כֶּמוּ`, `פְּרֶשׁ`, `הֶרִי` got a class word (`אבן־`, `פרי־`, `סם־`, `צמח־`).
13. `כדוריות` ("blood cells") → `כדורוני`; `עור הסנדלר`, `שומן הכובסים` ("the cobbler's skin", "the launderers' fat") → `מן ה…`; `לבנת` → `לְבֵנַת`.
14. A transcribed noun in ־ת takes a feminine adjective, as its Egyptian does: `סֶשֶׁת טרייה, לבנה`, `גִּית חיה`, `סָאִית כתושה`.
15. `*…*` where SAE has "(?)" and the word is translated: `*קרביים*` (for the made-up `מוח־קרביים`), `*נבטים*`, `*שברי* תמרים`, `*צוואר*`, `*שרויות*`.
16. Table of §19.2 (*j* = `אִי`): `אִיאוּ`, `אִיאָגוּת`, `אִיכּוּ`, `אִיעִית`, `אִישֶׁף`, `אִיקֶרוּ`.

## Two drugs under one Hebrew word (no reason was recorded; it is now in `names.tsv` where one exists)
Synonyms, Hebrew has no second plain word: `צואה` *ḥs, kꜣy.t, šꜣ.w*; `שורש` *mny.t, wꜣb*; `שן` *jbḥ, nḥd.t*; `עלים` *ḏrḏ, ḫꜣ, gꜣb.t*; `ענף` *ḏꜥꜥ, ꜥḫm.w*; `ראש` *ḏꜣḏꜣ, dp, dp.t*; `עור` *dḥr, msq, jnm*; `חזיר` *šꜣ, rr.j*; `מוח־עצם` *tbn, jf.t*; `קמח` *qꜣw, sk.j, dḏw*; `שומן` *mrḥ.t, qn, ḏdꜣ*; `מבחר` *ḥꜣ.t, ḫnt.t*; `קשר` *ṯs, ṯs.t*; `מים` *mw, ḥbb.t*; `טיט` *dbn, ꜥmꜥ.t*; `פיח` *wbd, ḏꜥb.t*; `שברי` *wḏꜥ, spy.t*; `אגמונים` *jꜣr, jꜣr.w*.
**To decide:** `גרעיני תמרים` *jny.t* (seven lists, four running lines) / *ꜥmꜥꜥ* (83.2); `פירות־שקמה` *kꜣ.w* (65.2; 855.86, SS 49) / `פירות שקמה` *jšd.t n.t nh.t*: *kꜣ.w* are the unripe figs, `פגי שקמה` would tell them apart; `דֶּשֶׁר` *dšr* (a seed) / *dšr.w* (a product of milling: 191.6, 193.6); `שֶׁסְפֶּת` 631.2 may be the melon of 219.2.
**One drug under two words, on purpose:** *ḏꜥb.t* `פחם / פיח`; *pꜣq.yt* `חרס / שריון`; *qd.w* `בנאים / קדר`; *jšd.t* `פירות / פרי־אִישֵׁד`; *hnw* `הין / קנקן`; *pr.t* `זרעי / גרגרי`; *nḏm* `עץ־נֶגֶ׳ם / מתוק` (103.2, as SAE).

## Open points
- **A name without "(?)" in SAE, but transcribed or translated here,** with the reason in `names.tsv`: *pr.t-šnj* (Phoenician juniper berries; some 40 lists) `פרי־שיער`; *bꜣq* (olive oil) `שמן־בָּאק`; *ḏsr.t* (strong beer) `גֶ׳סֶרֶת`; *ksb.t, ꜥr.w* (acacias; `שיטה` is reserved); *ꜥḥꜣ* (Nile perch), *nꜥr* (catfish); *wꜣḏ.w* (malachite) `אבן־ירוקה`; *ꜣw.t-jb* (realgar); *ꜥd-ꜥš* (conifer resin). §19.2 does not say whether rule 1 or rule 2 wins for a compound; I read "only where" as a permission.
- *mrḥ.t ḥḏ.t* `שומן לבן` (nine lists): SAE and the TLA "white oil".
- `אִנְסֶת` (19 lists; PE R5.6): unvocalized a verb; it must stay vocalized. `אודם` (HC 17) is "lipstick" to a modern reader. `סַעָאמוּ` (LO1 7,7) has a ־וּ the Egyptian lacks. `יָאתוּ` (526.1, `strings.tsv`) is off the table of §19.2.
- *swj.t* 43.2 `גלולה טחונה`: SAE "beads, ground in honey".
- `נמצא חסר` (57.4, 738.2, 755.2): the corpus has `נמצא־פגום` for *gmj wš* (NU4 98.8, BR1 1,13).
- *mtw.t n.t ꜥmꜥm.t* 729.2 `זרע של *טמאה*`: SAE "discharge (urine?)".
- 858.8 `⟨דם זבוב⟩`: only the first word is omitted (`⟨דם⟩ זבוב`); the tool brackets the whole phrase.
- 212.2 (running) `תאנים, מעט,` reads as two items; 38.2 is now `אבן־ירוקה: מעט`.
- Two changes overrule a precedent, because of the sound: `עץ־אִיאָם` (NU9 151.2 `עץ־אִימָא`), `קנה־תֶּוֶר` (BA 92 `הקנים`).

## §19 rows
None is contradicted. Proposed: §19.2 add "a compound is translated even where the edition identifies it", and the table's *w* before *t* (`מוּאֶת`, `חֶמְוֶת`, `חֶרְוֶת`); §19.5, always vocalized: `אִנְסֶת`, `לְבֵנָה`, `הַלְּשַׁד`; §19.6: *kꜣp* `רצועה`, *ftt* `סיב`, *pꜣq.yt* of a tortoise `שריון`, *ꜥmm* `עֶמֶם`, *jf.t* `מוח־עצם`, *dgm* `קיקיון`, *nr.t* `נשר`.

## Every changed label (166)
16.2 19.2 25.2 38.2 42.2 45.2 47.2 53.2 58.2 59.2 60.2 70.2 71.2 73.2 74.2 76.2 82.2 91.2 95.2 100.2 101.2 108.2 111.2 115.2 116.2 119.2 123.2 124.2 142.2 146.2 154.2 156.2 157.2 180.2 184.2 186.2 191.6 194.6 200.7 203.12 209.2 213.2 224.2 241.2 242.2 243.2 246.2 248.2 259.2 260.2 270.2 271.2 272b.2 282.2 283.2 290.2 292.2 293.2 297.2 301.2 321.2 325.2 326.2 329.2 330.2 331.2 334.2 337.7 345.2 369.5 374.2 376.2 380.2 397.2 409.2 415.2 427.2 428.2 432.2 434.2 437.2 438.2 444.2 448.2 449.2 452.2 453.2 455.2 460.2 464.2 472.2 476.2 482.15 489.2 497.2 503.2 510.2 511.2 514.2 515.2 519.2 523.2 535.2 539.2 545.2 556.2 559.2 565.3 566.2 576.2 577.2 585.2 592.2 594.2 595.2 601.2 609.2 610.2 614.2 620.2 624.2 627.3 628.2 637.2 640.2 641.2 644.2 645.2 649.2 650.2 655.2 656.2 657.2 658.2 663.2 664.2 666.2 667.2 675.2 677.2 679.2 682.2 688.2 695.2 710.2 734.2 737.2 752.2 758.2 764.2 766.12 772.2 777.2 789.4 790.2 793.2 794.2 800.2 801.2 802.2 807.2 814.2 834.2 835.2 837.2 862.6
