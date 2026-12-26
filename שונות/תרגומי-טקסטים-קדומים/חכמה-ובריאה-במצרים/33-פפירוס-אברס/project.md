# Project 33: Papyrus Ebers (`פפירוס אברס`)

## Scope (Round 14 run 1, 2026-12-25)
The whole papyrus: Eb 1–877 (with 272bis; label `272b`), six margin glosses *nfr* "good" (`185.g`, `198.g`, `201.g`–`204.g`), and the calendar on its back (`K.1`–`K.13`). 3,413 entries in twelve keys. Nothing was left out; five AED records hold only page numbers.

| Key | Eb | Entries | Running | Contents |
|---|---|---|---|---|
| EB1 | 1–103 | 385 | 68 | the opening incantations; the belly |
| EB2 | 104–187 | 276 | 24 | ointments, *wḫd.w*, the anus, the lower belly |
| EB3 | 188–241 | 297 | 151 | the cases of the "mouth of the heart"; the heart |
| EB4 | 242–335 | 350 | 56 | the gods' remedies, the head, castor, urine, cough |
| EB5 | 336–436 | 363 | 46 | the eyes; bites |
| EB6 | 437–555 | 405 | 37 | the hair, burns, wounds |
| EB7 | 556–626 | 234 | 20 | swellings, the knee, fingers and toes |
| EB8 | 627–704 | 239 | 2 | the vessels and sinews, the tongue |
| EB9 | 705–782 | 280 | 43 | skin, teeth, nose, ears |
| EB10 | 783–853 | 250 | 59 | women, breasts, newborns; the house |
| EB11 | 854–856 | 134 | 123 | the heart and its vessels |
| EB12 | 857–877, K | 200 | 160 | swellings and growths; the calendar |

## Base text
AED-TEI (the TLA's records by Lutz Popko, 2018, CC BY-SA 4.0): `../../sources/AED-TEI/Ebers--pLeipzig/`. Rank 3 and 4: the current online edition of the Saxon Academy (SAE), German translation and commentary by Popko, English by Andrea Sinclair (CC BY-SA 4.0): `../../sources/SAE--Science-in-Ancient-Egypt/`. No other translation or commentary was on disk, and none is quoted at first hand.
A script compared the TLA's ingredient lists with SAE's, recipe by recipe: no sentence or ingredient is missing from the base.

## How it is built
- **The unit is the sentence of a recipe** (`<Eb>.<k>`), not the papyrus line: 1,781 of the 4,152 sentences are copies of 186 strings, and the papyrus's line breaks cut them anywhere. `‹column,line›` in the source line keeps the papyrus's lines. (A deviation from guidelines §6.1, with its reason: `../renderings.md` §19.1.)
- **Three quarters are composed** (2,624 of the 3,413 entries, bullet `- **מן הטבלה.**`): titles and instructions from `tables/strings.tsv` (1,074 strings), drug lists from `tables/drugs.tsv` (997 phrases), single exceptions with their reason in `tables/exceptions.tsv`; `base.tsv` cuts the text, `sections.tsv` has the headings. **To change a composed line change the table**, then `python3 -I -B ../ebers_tables.py check` and `refill`; `egypt_tools.py verify EB…` recomputes every composed line.
- **`tables/names.tsv`: the glossary** of all 559 drug nouns: lemma id, Egyptian, our Hebrew, kind (`name` / `compound` / `transcribed`), the edition's proposal, the doubt.
- **The rule for names, key terms, frames, gates, rulings:** `../renderings.md` §19.

## Decisions
1. **No modern diagnosis** in a line, heading or note. *mt.w* `גידים` is one word for vessels, sinews and muscles; *rʾ-jb* `פי־הלב` is not decided as "stomach"; *wḫd.w, wḥꜣ.w, st.t, ꜥꜣꜥ* are transcribed.
2. A compound that is understood is translated even where the edition identifies the plant (*pr.t-šnj* `פרי־שיער`; SAE: Phoenician juniper berries). The identification stands in the glossary.
3. *jb* `לב` / *ḥꜣ.tj* `לבב` everywhere: the treatise uses both, side by side.
4. Measures after the edition: `rʾ-8` = 1/8 of a dja; a bare 1/16, 1/32, 1/64 a fraction of the oipe, printed `(איפה)`.
5. The definitions of 855: a noun `אשר ל"X": Y הוא.`, a clause `אשר ל"X": זהו ש…`.
6. In 499–500 the papyrus does not name the speakers; the division is the edition's.
7. The head of the book says that this is a record of ancient medicine and not advice (`translation--head.rtl.md`; the introductions of the keys do not repeat it).

## Key findings
1. **The heart speaks.** Wherever the physician lays his fingers "it is the heart that he examines", because its vessels go to every limb and it "speaks" in them (855.4–855.6); "the heart is slack" is explained as its not speaking (855.47).
2. **A book that explains books.** 855.20–855.101 quotes words, probably from other cases, and explains them; five times 855 sets `נוסח אחר` beside the first reading without choosing (855.12, .18, .23, .31, .61).
3. **Two lists of the vessels do not agree** (855.7–855.46; 856.2–856.27); the breath of life in the right ear and of death in the left stands in both (855 adds a variant: the shoulders).
4. **The verdict is a fixed sentence** in most of the cases of 857–877: "a pain that I will treat", "a pain that I will fight", "do nothing against it"; and in 205 the command is turned round in the same words (`אל תיגש אליו!` … `גש אליו!`).
5. **Magic and drug in one hand:** "strong is the magic because of the drug, and the reverse" (3.4); incantations are said over a drug (360, 385, 499, 763, 776, 811), beside one (356), or with spitting on the sore place (131), and one stands where no hand may be laid (873).
6. **An incantation with a threat** (131.8): no cult will be performed in Abydos until the working of god, goddess, *wḫd.w* and the dead is removed from the body.
7. **The dialogue about the burning child** (499–500): "there is no water there"; in 499 the mother answers that the flood is between her thighs, in 500 it is she who says "I am not there"; the first thing the words are said over is the milk of a woman who has borne a boy. Compared, as a divergence, with Gen 21:15.
8. **The cold is addressed as a person** (763): "son of a cold", its deeds, and "go out to the ground!".
9. **A chapter on one plant** (251), "as found in writings of old", for the good of mankind; and a herb described by its look: how it grows, its flower, its leaves (294).
10. **The papyrus's own judgement:** "do it, and you will see!", "a true remedy", "I have seen it", and "good" in the margin.

## Reviews
Each reviewer wrote a reading of every unit to disk from the Egyptian alone, then compared; the reports: `review-strings.md`, `review-drugs.md`, `review-EB1-EB3.md`, `review-EB4-EB10.md`, `review-EB11-EB12.md`.

| Reader | Read | Changed | pass 1 / 2 / 3 |
|---|---|---|---|
| R0a, the fixed strings | 1,074 rows | 124 | 46 / 21 / 57 |
| R0b, the drugs | 995 phrases | 143 | 59 / 23 / 61 |
| R1, EB1–EB3 running | 243 | 57 | 13 / 12 / 32 |
| R2, EB4–EB10 running | 263 | 56 | 15 / 14 / 27 |
| R3, EB11–EB12 running | 283 | 77 | 17 / 18 / 42 |
| The first independent reader of the last-changed lines (2026-12-26, batch E) | 96 lines, 36 rows | 3 | `../../reports/round-14/harmonization-batch-E.md` |

**The translators' slips in the working order:** translator 1 opened the modern text early for some of Eb 10–62; translator 2 saved key by key, not section by section; translator 3 saw the TLA's German of 856.2–856.32 and Popko on 857 before saving. The reviewers read these places blind.
**The proposals of the translators** (`proposals-*.md`) are the record of the drafting; where they differ from `../renderings.md` §19 or the reviews, those win.

## Open points
102.5 = 296.8 (*tm* "not" or "wholly"); 206.8 (daughter or pupil); 283.1; 337.6; 356.8; 463.4; 482.9; 493.2 = 831.3; 733.4; 766.6, 766.19, 766.24; 811.4; 833.3; 837.4; 855.18–19, 855.58, 855.60; 861.3; 865.3; 873.3; 873.12; 874.3–874.5; 875.4, 875.11; 877.4 (*rʾ pw*). The edition's opinion stands in the bullet.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (EB1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2.7 | m-ꜥ sꜣ =t Ḥr,w ḥr-n,tt ꜥq.n =j ‹1,17› m ḫ,t pri̯.n =j m mw | מִידֵי בְּנֵךְ חורוס; כי נכנסתי באש, יצאתי ממים. | `בָּאנוּ-בָאֵשׁ וּבַמַּיִם וַתּוֹצִיאֵנוּ לָרְוָיָה` (תהילים סו:יב) | equivalent | גם שם הניצול עבר באש ובמים; מוטיב משותף. |
| 28.2 | ‹9,17› gngn,t 6? ‹9,18› wnn =s mj jwr,yt ‹9,19› Kft,jw pr,t ‹9,20› mnwḥ ḫru̯ =tw r =s šnj-tꜣ | גֶּנְגֶּנֶת: 6?, שהיא כמו לוביית (ארץ) כַּפְתּוֹר; זרעי מֶנְוַח, שקוראים להם "שיער־הארץ". | `וּפְלִשְׁתִּיִּים מִכַּפְתּוֹר` (עמוס ט:ז) | cognate | *Kft,jw* היא כפתור, כרתים. הצמח מתואר לפי לוביה הנקראת על שם ארצה. |
| 61.7 | wḥꜥ nṯr jri̯.t.n =f ‹19,10› m ẖ,t =j tn | יתיר האל את אשר עשה בבטני זו. | `כִּי הוּא יַכְאִיב וְיֶחְבָּשׁ` (איוב ה:יח) | equivalent | מי שעשה את הכאב הוא המתבקש להסירו; מוטיב משותף. |

### Parallels index (EB2)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 131.15 | ꜣq mj ḫpr | אֱבוֹד כשם שנהיית!" | `שֶׁבִּן לַיְלָה הָיָה וּבִן לַיְלָה אָבָד` (יונה ד:י) | equivalent | גם שם ההיות והאובדן באותו אופן; לשון משותפת, לא מקור. |

### Parallels index (EB3)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 189.7 | rḏi̯.ḫr =k mk =f rʾ =f r ḏꜣf nb | תביא לכך שינצור את פיו מכל מאכל חרוך. | `נֹצֵר פִּיו שֹׁמֵר נַפְשׁוֹ` (משלי יג:ג) | divergence | אותו צירוף, "לנצור את הפה", אלא ששם מפני דיבור וכאן מפני מאכל. |
| 191.4 | m(w)t pw ḫns n =f | מוות הוא, המשוטט בו. | `כִּי עָלָה מָוֶת בְּחַלּוֹנֵינוּ` (ירמיהו ט:כ) | equivalent | גם שם המוות נכנס בפתח ומהלך בפנים; מוטיב משותף. |
| 207.1 | ‹42,8› jr ḫꜣi̯ =k s ‹42,9› ẖr šnꜥ jw jb =f ꜥꜥw =f jw ḥr =f ꜥꜣḏ jw jb =f jri̯ =f ‹42,10› dbdb | אם תבדוק איש אשר תחת חסימה, ולבו מרפרף, ופניו חיוורים, ולבו עושה הלמות; | `לִבִּי סְחַרְחַר עֲזָבַנִי כֹחִי` (תהילים לח:יא) | equivalent | גם שם הלב הפועם שלא כדרכו הוא סימן של חולי; מוטיב משותף. |

### Parallels index (EB4)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (EB5)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 360.3 | jw jwn ḫr m mw | עמוד נפל במים; | `עַמּוּדֵי שָׁמַיִם יְרוֹפָפוּ` (איוב כו:יא) | equivalent | גם שם עמודי השמים והרעם (כו:יד) זה לצד זה, וכאן קול הרעם בשורה הקודמת; פופקו שואל אם העמוד הנופל כאן הוא אחד מעמודי השמים. מוטיב משותף. |

### Parallels index (EB6)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 500.4 | nn wj jm | אין אני שם." | `וַיִּכְלוּ הַמַּיִם מִן הַחֵמֶת; וַתַּשְׁלֵךְ אֶת הַיֶּלֶד` (בראשית כא:טו) | divergence | גם שם אם ובנה בארץ בלי מים, והאם "מנגד"; שם הילד צמא, וכאן הוא נשרף. מוטיב משותף. |

### Parallels index (EB7)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (EB8)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (EB9)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (EB10)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 833.1 | ‹97,1› jr ḫꜣi̯ =k ‹97,2› s,t jṯi̯.n =s rnp,t.pl ꜥšꜣ(.wt).pl n jyj.n n =s ḥzmn =s jw =s bši̯ =s (j)ḫ,t mj ḥbb,t | אם תבדוק אישה אשר עברו עליה שנים רבות, ואין וסתה באה לה, והיא מקיאה דבר כמים, | `חָדַל לִהְיוֹת לְשָׂרָה אֹרַח כַּנָּשִׁים` (בראשית יח:יא) | divergence | גם שם אישה רבת שנים אשר וסתה אינה באה; שם זהו סימן הזקנה, וכאן – אחד מסימני המקרה. |
| 852.1 | ‹98,12› kꜣp,t jrr.t.pl r snḏm stj pr ḥbs rʾ-pw | סם־עָשָׁן, הנעשה להנעמת ריח בית או בגד: | `מֹר-וַאֲהָלוֹת קְצִיעוֹת כָּל-בִּגְדֹתֶיךָ` (תהילים מה:ט) | equivalent | גם שם בגדים מבושמים, ובשניהם המור הוא הראשון ברשימה (852.2). מוטיב משותף. |

### Parallels index (EB11)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 855.29 | ꜥq ṯꜣw n(,j) ꜥnḫ m msḏr wnm,j | נכנסת רוח החיים באוזן הימנית, | `וַיִּפַּח בְּאַפָּיו נִשְׁמַת חַיִּים` (בראשית ב:ז) | divergence | רוח של חיים הנכנסת בגוף דרך הראש; שם באף, כאן באוזן, ומולה רוח של מוות. מוטיב משותף. |
| 855.50 | ‹100,17› gmm =k sw wr(r) sẖp (j)ḫ,t m rʾ-jb =f mj s-m-jr,t | תמצא אותו גדול; *סובב* דבר בפי־לבו כ"איש־שבעין". | `יִצְּרֶנְהוּ כְּאִישׁוֹן עֵינוֹ` (דברים לב:י) | equivalent | גם במצרית נקרא מרכז העין על שם איש שבתוכה; מוטיב משותף של לשון. |
| 855.66 | tꜣ ‹101,7› ḥꜣ,tj pw | זהו שחַם הלבב; | `חַם-לִבִּי בְּקִרְבִּי` (תהילים לט:ד) | equivalent | הלב החם; שם מן השתיקה, כאן מן המחלה. מוטיב משותף. |
| 855.69 | jr wšr jb dmꜣ snf pw m ḥꜣ,tj | אשר ל"יבש הלב": דם *נקרש* בלבב הוא. | `הוּכָּה-כָעֵשֶׂב וַיִּבַשׁ לִבִּי:    כִּי-שָׁכַחְתִּי מֵאֲכֹל לַחְמִי` (תהילים קב:ה) | equivalent | הלב היבש; שם שכח האדם לאכול, וכאן, בשורה הקודמת, בפירוש אחר, "קטנה אכילתו". מוטיב משותף. |
| 855.75 | rwj.ḫr =f m s,t =f | יסור הוא ממקומו. | `יֶחֱרַד לִבִּי; וְיִתַּר מִמְּקוֹמוֹ` (איוב לז:א) | equivalent | לב הקופץ ויוצא ממקומו; שם מאימת הרעם, כאן במחלה. מוטיב משותף. |

### Parallels index (EB12)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 866.6 | wt.ḫr =k sw ḥr ꜥd | תחבוש אותו מעל חֵלֶב. | `פֶּצַע וְחַבּוּרָה וּמַכָּה טְרִיָּה; לֹא זֹרוּ וְלֹא חֻבָּשׁוּ וְלֹא רֻכְּכָה בַּשָּׁמֶן` (ישעיהו א:ו) | equivalent | חבישה ושומן הם גם שם הטיפול הנהוג בפצע; כאן החלב, שם השמן. מוטיב משותף. |
