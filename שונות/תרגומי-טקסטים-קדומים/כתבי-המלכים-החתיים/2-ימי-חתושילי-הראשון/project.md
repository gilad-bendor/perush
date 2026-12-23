# Project: the days of Ḫattušili I (keys HA, HT, PC)

Round 12 run 3 (2026-12-23). Read `../corpus.md`, `../renderings.md`, `../translator-brief--kings.md`.

## Scope and base
- **HA** – the Annals (the "manly deeds") of Ḫattušili I, CTH 4, the Hittite version: `composite-HA.tsv`, KBo 10.2 throughout; the Akkadian version KBo 10.1 in the column `akk`. 153 lines, 21 §§.
- **HT** – the Testament (political will) of Ḫattušili I, CTH 6: `composite-HT.tsv`, the single bilingual tablet KUB 1.16 + KUB 40.65; the Akkadian cols. I and IV in `akk`. 158 lines, 23 §§ (§23, the
  colophon, only in Akkadian).
- **PC** – the Palace Chronicle, CTH 8: `composite-PC.tsv`, KBo 3.34 and the copies that carry it on. 121 lines, 24 §§ and the colophon; the numbering is ours. Left out as too damaged: the list in the TSV head.
- No open critical edition of any of the three; no open modern translation on disk.

## Progress
- 2026-12-23: set up; HA, HT, PC drafted (translator 1), then independently reviewed (reviewers 1 and 2; blind first pass): HA 9 of 153, HT 47 of 158, PC 48 of 121 lines changed. Built; `verify --strict` and `check_bible_quotes.py`: 0 problems.
- Where a row of the translator's Proposals and a reviewer's section differ, the reviewer's holds (`../renderings.md`, "Superseded by").

## Proposals

### Translator 1, HA
Written 2026-12-23 after drafting the whole key (153 entries). `verify HA --strict`: 0 problems; `check_bible_quotes.py`: 0. The free CHD volumes (L–N, P, Š) were consulted for single words of these lines and are named where used.

**Fixed strings.**
| Hittite | Hebrew | Lines |
|---|---|---|
| MU.IM.MA-*anni=ma* INA X *pāun* | `ובשנה שלאחריה ל־X הלכתי,` | 4.1, 5.1 (7.1 from the Akkadian; 10.1 MU.KAM-*anni* `ובשנה (שלאחריה)`) |
| EGIR-*anda=ma* | `ואחר כך` | 2.1, 4.2, 6.1 |
| *n=an ḫarninkun*; X *ḫarninkun* | `והשמדתי אותה`; `ואת X השמדתי` | 2.2, 4.2; 6.4, 9.5, 10.2, 15.5, 16.3, 20.2 |
| DINGIR.MEŠ *šarā dāḫḫun* | `ואת אֵלֶיהָ נטלתי` | 2.2, 11.2, 15.6 |
| *āššu=ma=šši … šarā dāḫḫun* | `ואת רכושה / נטלתי` | 4.5–6, 10.12, 16.3–4 |
| ANA {D}UTU {URU}PÚ-*na pēdaḫḫun* | `לאֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה נשאתי.` | 12.6, 15.7, 18.4 (7.6–7, 18.2) |
| *āššer=ma=kan kuieš* | `אשר נותרו –` | 3.2, 6.7 |
| MÈ-*ya* / *zaḫḫiya pāun* | `אל הקרב הלכתי` | 5.9, 6.1, 7.1 |
| (LUGAL GAL) *tabarnaš* with a 1sg verb | `(אני), המלך הגדול, תַּבַּרְנָה,` | 5.6, 15.1, 17.3, 20.1 |
| *nu=šmaš* SAḪAR.ḪI.A-*uš šer arnunun* | `ועליהם עפר העליתי` | 10.11, 14.7–8 |
| ŠÀ KUR.KUR.MEŠ *anda* {D}UTU-*uš tiyat* | `ואל תוך הארצות / פנימה אֵל הַשֶּׁמֶשׁ צעד` | 7.4–5, 14.8–9 |
| IŠTU KÙ.BABBAR (KÙ.SI₂₂) *ḫališšiyanun* | `בכסף (ו)זהב ציפיתי` | 11.7, 11.8, 17.12 |

**New renderings.** *ašandul(atar)* `חיל־מצב` 1.6, 1.8; *ašawar* `דיר` 1.7 (as IN, AR); MADNANU `מַדְנַנוּ`, *ḫamrita* `חַמְרִיתָה`, ḪURPALÛ `חוּרְפַּלוּ` (transliterated); GÉŠPU `אגרוף` 3.1; *šunna-* `מילא` / *šunniya-* `זרע`;
*tarna-* + -*za* (6.11) `*שילחה את עצמה*`, (17.8) `שילח`; ARAD-*natar* + *waḫnu-* `לעבדוּת פנו` 6.12; *takšanniya-* `פילס` 8.7; *šardiyatar* `עזרה` 10.5; *zai-* `עבר` (as HL1 240; = Akk. *ebēru*); *kappuwant-* `ספורים` (as KU 14);
*šakkuriya-* `רמס` 10.9; TAMLÛ `משובץ`, NĒMEDU `משענת` 12; IMITTU `חנית`, *māri-* `רומח` (as SI 5:10); *tarḫ-* `גבר על` (`גָּבַרְתִּי` vocalized: else "my lady"); *kuer-* `חתך`; *tiya-* `צעד` (the king and the Sun, 14.7 / 14.9);
*tarkuwalliya-* `נעץ מבט זועם` 15.4; TĀPAL `זוג` 16.6; *taištiya-* `טעון`; {GIŠ}MÁ `ספינה`; KIN `מלאכה` (CHD "sickle"); *arawaḫḫ-* `פטר`, *lā-* `התיר` 17.7; *turiya-* `רתם`. Name without a row: {URU}*Arruzza* `אַרּוּזָּה` 11.2.

**Pre-set rows changed.** `אל הקרב` for `לקרב` (see AT). *kururiyaḫḫ-* is `נעשו אויבות לי`. Nothing else.

**Tool points.** (1) `strip_marks` (`hittite_tools.py`, the line `re.sub(r"\{[^}]*\}", "", s)`) deletes the whole tag `{אכדית: …}` with its words, so names inside it are reported missing (11.3, 11.4: escaped `[היתר שם: …]`) **and reserved
or gated words inside a tag are never checked**: it should delete only `{אכדית:` and `}`. (2) F40 (*arkuwar*) fires on *t-arkuwa-lliškenun* 15.4: anchor it at a word start (escaped). (3) `לקרב` is reserved while *zaḫḫai-* is `קרב`. (4) Traps
proposed: `גברתי` (*tarḫ-*), `ידי` + construct (17.4–5 `יְדֵי`), `אמהותיה`.

**Cruxes.** 5.7 the verb *ḫališta(?)* (the line takes the Akkadian); 6.11 "let itself go by fire"; 7.4–5 and 14.8–9 what the Sun's step means; 8.3 *peran*; 8.7 *takšanniškit*; 11.1 (the lost Hittite verb is 1sg, so it was not the Akkadian's
sentence); 14.2 "stag of gold" stands outside any sentence; 17.5 KIN; 19.7 the present *warnuzzi* in a past narrative; 20.3 the lost verb (perhaps *tarnaḫḫun*, as 6.11).

### The Hittite and the Akkadian versions: differences (HA)
| Line | Hittite | Akkadian | What it changes |
|---|---|---|---|
| 1.1–1.2 | Ḫattušili named; "man of Kuššar" | only *tabarna*, king in Ḫattuša | The Akkadian has neither the personal name nor the origin |
| 1.4–1.6 | "he went … he destroyed", then "I left" | "I went (*allik*) … (he or I) destroyed (*uḫalliq*, ambiguous) … he left (*ītezib*)" | The two versions change person at different points; the Akkadian does so all along |
| 1.7 | sheepfolds, given to the garrison | "whatever good (there was) I gave them" | No sheepfolds |
| 2.1, 4.2, 6.6, 10.1, 18.1 | Zalpa, Waršuwa, Katiti, Zaruna, Tikuna | Zalpar, Uršu, Nikatiti, Zarunti, Tekunaya | Forms of the names |
| 2.3, 12.3, 17.1 | MADNANU | *mayaltu* | Another word for the vehicle |
| 2.3, 3, 6, 12 … | "gave", "carried" | "made go up" (*ušēli*) | A gift to a god goes up |
| 3.1–3.2 | a silver bull and a silver fist; "those which remained" | a silver bull, no fist; "nine gods" | A plus on each side |
| 4.1, 7.1, 9.3, 10.1 | "in the following year" | *ana balāṭ* "to life" | The idiom (↔ Gen 18:10) |
| 4.5 | "these lands I destroyed" | "on my return I destroyed the land of Uršu" | One land, on the way back |
| 5.3 | the enemy of Ḫurri | the enemy of Ḫanigalbat | The name of the same enemy |
| 5.7–5.9 | (broken) … "ran before me" | "put him in his lap, took his hand, began to go before him" | Supplies the lap and the hand; goes, does not run |
| 6.5 | "[cress] I sowed" | "on its ground *ul itārraššu*" (CHD *šuniya-*: "one never sowed it again"); *at-ta-šar-šu* "I left(?) it" | No sowing of cress |
| 6.6–6.8 | 7 gods (the ox, Katiti, the mountain) to the Sun-goddess, the rest to Mezzulla | Nikatiti, the mountain and all its gods to Mezzulla | Which house received them |
| 7.4 | "I soothed [my mind]" | ŠÀ-*ba-šu utappiš* "he let his heart breathe" (*napāšu* D; the idiom *libbašu linappiš* of LH's epilogue) | The image |
| 7.5, 14.9 | the Sun "stepped into" the lands | the Sun "stood" (*ittaziz*) | The verb |
| 7.5 | "the manly deed which …" | "whatever I brought" | "Manly deed" is only Hittite |
| 8.1–8.2 | "I defeated […] Appaya, […] Takšannaya" | the chariots of Abbaya he *i-tá-ba-ak* (uncertain: *abāku* "led away", or "overturned, poured out"); the strangers(?) (*ubra-šu*, uncertain), cattle and sheep of Takšannaya he took | Supplies the lost objects |
| 8.5–8.7 | Parmanna was head of those kings and levelled the roads before them | "Parmanna, head of their men, kept …" | The roads are only Hittite |
| 9.3 | "in the matter, the Sun-god of Heaven […]" | "for the next year the Sun took his hand" | Supplies the verb |
| 10.6 | "I defeated him" | "on Mount Adalur I defeated them" | The place of the battle |
| 10.8–10.9 | like a lion, with the feet, Ḫaššuwa | crossed the Euphrates like a lion; like a lion, with its paw, poured it out | The lion twice |
| 10.11 | "[dust over them] I brought" | "dust upon it he poured" | |
| 11.1 | silver, gold […] I […] | "its silver and gold had neither face nor gate" | An idiom of the Akkadian only |
| 11.2 | lord of Arruzza (KUB 57.48+) | lord of Armaruk (so perhaps KBo 10.2) | The god's city |
| 11.6–11.8 | the rear wall and the door, silver and gold | the walls behind the *māḫāzu*, gold; the door, gold | |
| 12.1–12.2 | one inlaid table of gold, three of silver (listed twice) | one inlaid and two of gold, three of silver; the throne of gold | Numbers |
| 13.2 | three *ḫurpalû* of lapis lazuli | two | Number |
| 14.1 | "in one year I overcame" | "in one year" *it-ta-ki-šu* (uncertain, perhaps "cut it down") | The verb |
| 14.2 | Tawannaga is a man; his spear is thrown away | Taunaga is a city; no spear | Who lost his head |
| 16.6–16.7 | two pairs of wagons loaded with silver | two wagons of gold, two *mayaltu* of silver | The metal is the cargo or the wagon |
| 17.1, 17.3 | a silver stag; the prow plated with gold | no stag; the prow of silver; "from Ḫaḫḫa I brought (it), to the Sun-goddess I made (it) go up" | The Akkadian has the verb that the Hittite list lacks |
| 17.5 | the slaves' hands from the work (sickle?) | likewise, "from their hands he removed" | |
| 17.8 | "to the Sun-goddess I released them" | "in her house he settled them; under heaven I established their release (AMA.AR.GI)" | The Akkadian has the legal term and "under heaven" |
| 17.11 | the wall below and above | the outer wall and the outer gate | |
| 19.1 | the river Mala | the Euphrates (Puratta) | One river, two names (10.7 has Purana) |
| 19.5–19.8 | Sargon defeated the troops of Ḫaḫḫa, did nothing to it, did not burn it | he led away or overthrew (*[i-tá]-ba-ak*, uncertain, as 8.1) the troops, did nothing to the city, threw no fire, showed the Storm-god no smoke | Supplies the negations and the smoke |
| 20.1–20.4 | Ḫaššuwa and Ḫaḫḫa destroyed; the smoke […] of Heaven | the kings of Ḫašši and Ḫaḫḫa; "threw fire; showed the smoke to the Sun of Heaven and the Storm-god" | Supplies the two gods |
| 20.5 | the kings of Ḫaššuwa and of Ḫaḫḫa harnessed | only the king of Ḫaḫḫa | One king or two |
| 21 | colophon "tablet […] of the manliness of Ḫattušili" | none | |

### Reviewer 1, HA
Written 2026-12-23. The blind reading was kept (all 21 §§ read from `data` and written down before the annotated file was opened). Changed `>` lines: fidelity 3 (9.2 `ואותם?`; 13.1 `זהב?`, `[אחד]`; 17.1 `מרכבת` without `( )`: {GIŠ}GIGIR is written); consistency 1 (20.3 `אש הטלתי`, as 6.11 and
19.7); Hebrew 5 (5.3, 10.6, 16.2, 17.9 verb moved up; 10.11 no `ו־` in the apodosis). Notes: judgements and unsupported background cut (1.3, 1.5, 5.7, 10.9, 10.11, 13.4, 14.9, 17.7, 17.8, 18.1); 7.5 and 14.9 no longer say that the Sun comes when the war is over (Zippašna falls only in 15.5).
The Akkadian glosses are checked against the forms: sure *utappiš*, *attanaklamūšu*; uncertain *i-tá-ba-ak*, *ubra-šu*, *itabbula*, *at-ta-šar-šu*, *it-ta-ki-šu*. **Left open:** 5.7 *ḫališta*; 6.6 whether the ox, Katiti and the mountain are the "seven gods"; 8.3; 9.2–3 *na-aš-z[a*; 17.5 KIN.

### Reviewer 2, HT and PC
Written 2026-12-23. The blind reading was kept for both texts: all 158 + 121 lines were read from `data` and written down before the annotated files were opened. Changed `>` lines: **HT 47** (fidelity 41, consistency 0, Hebrew 14), **PC 48** (fidelity 23, consistency 1, Hebrew 27); a line can count in two passes.
**HT, what changed in the sense:** 15.2 *išḫaḫru=šm[it* "their (your) tears", not "my"; 15.4 irrealis (`הייתם תופסים`), "she let blood out, but the king …"; 14.12, 22.6 present (`איני יודע`); 11.3 *zik* + *ḫalzaitta* 2sg (`[אתה לנו] קראת`); 11.1–2 *šazke-* "from behind … from the front" (CHD); 20.1 *labarnaš* gen., as 19.1; 21.5 *duddu-* `*חמל*` (`רחם` is
*genzu-*'s; in the prayers *duwaddu* is `אָנָּא`, not "mercy!"); 21.8–9 *kardi* is preserved; 2.6 the king's own words; 8.6 *n]uwan* `*…*`. **The tag `{אכדית: …}`** taken off words that the Hittite preserves (1.6 "not", 22.9 "your breast") or that only double it (22.7), or that the Akkadian does not have (1.5 `תמיד`). Fills that the composite does not have are now `( )` or `…` (17.1–3, 18.1, 18.3).
**PC:** 3.8 *šakuwa-* "eyes" is in the text; 2.4 *š=an=ašta* "it"; 2.3 *šart-* `*מרח*` (CHD), not "marked"; *nāwi* + present = "had not yet" (3.4–5, 4.5, 18.3–4): Šarmaššu does not stammer; *arta* is present (8.3, 17.1); 15.2 acc. "their young ones"; 24.2 *ēšzi* "is"; 16.3 a second reading (CHD, *piddai-* A 3) in the note; 19.5 *uppa-* `העביר` (2026-12-23, was `שיגר`), as AH; variants added at 14.4, 20.1, 20.2.
**For the coordinator:** H2 has `tamalki` `תַּמַלְקִי`, while the פירוק writes Tamalkiya (or Tamalki + *-ya* "and"?); *iškunaḫḫ-* `*ייעד*` (HT 19.10) meets AH's *lamniya-* `ייעד`; the headings of PC §§ 20 and 23 stand over §§ 21–22 and 24 too; Proposals rows now out of date: *duddu-*, *šart-*, *ešša-* `"עשו" בו`, fixed string HT 18.4 (`[לחם תאכל]`).
**Left open:** HT 3.3 *ku-e-ti*; 5.3 *mālatti*; 7.2, 7.4; 8.6; 13.1 "not"; 15.1 UŠ-*k[e-* or UŠ-M[IT] (CHD); 15.4 whose blood; 19.7–8. PC 1.4, 2.2 the lost verb, 6.3, 7.1, 14.5–6, 15.1, 16.2–3, 20.5.

### Translator 1, HT and PC
Written 2026-12-23 after drafting both keys (158 + 121 entries). `verify HT --strict`, `verify PC --strict`: 0 problems; `check_bible_quotes.py`: 0. CHD (the free volumes) was consulted one headword at a time, and is named where used.

**Fixed strings.**
| Hittite | Hebrew | Lines |
|---|---|---|
| NINDA-*an ēd-* … *wātar eku-* | `לחם תאכלו, ומים תשתו!` (sg. `[לחם] תאכל, ומים תשתה!`) | HT 19.2, 20.3 (18.4) |
| {URU}*Ḫattušaš šarā artari*, KUR-*e(š)met* … | `חַתּוּשָׁה למעלה תעמוד, וארצכם` + `רגועה` / `תרגיעו` | HT 19.3–4, 20.2–3 |
| *kušduwāta lē (lē) ḫandān-pat ēšdu* | `השמצה אַל – באמת ממש – תהיה!` | HT 9.4, 10.3 |
| *lē* | `אַל`, always vocalized, never softened to `לא` | HT, throughout |
| *uddār-met* | `דְּבָרַי` (vocalized: else "my speaker(s)") | HT 10.4, 19.1, 20.1, 21.2, 21.4, 22.8 |
| *azzikkiddu … akkuškiddu* | `ויהיה אוכל, ויהיה שותה!` (f. `ותהיה אוכלת, ותהיה שותה`) | HT 6.4 (16.9–10) |
| *karda-* + *šišša-* | `בלבך` + `הטבע` / `תטביע` | HT 21.4, PC 4.5 |
| {GIŠ}ŠÚ.A / {GIŠ}BANŠUR / {GIŠ}*zaluwaniš* … *kitta* | `מושב … מונח, שולחן … מונח, צלחת … מונחת` | PC 20–22 |
| *š=aš* BA.ÚŠ | `ומת` (a bare word, no "and so") | PC 8.5, 11.7, 18.4 |

**New renderings (HT).** *kušduwatar* `השמצה`, *kušduwai-* `השמיץ`; *kattawatar* `קובלנה` (also PC 10.6); *ḫarnamma-* `*תסיסה*`; *edi nai-* `הצידה הטה`; *paškuwai-* `הזניח`; *puggant-* `*שנוא*`; *zinna-* `סיים`; *panku-* (noun) `הקהל`; *pankur* `*להקה*`; *wetna-* `זאב`;
*šarkaliya-* `התנשא`; *šarra-* (a word) `חצה`; *parkunu-* `טיהר`, *parkuyatar* `טהרה`; *duddumili* `בשקט`; *šallanu-* `גידל`; *ištanzan-* `נפש`; *mayandatar* `עלומים`; ŠU.GI-*tar* `זקנה`; *nink-* `רווה`; *aršiya-* `דאג לעצמו`; *waršiya-* / *waršanu-* `רגוע` / `הרגיע`;
*ḫurtaliya-* `*בלבל*` (19.6, 19.11); *iškunaḫḫ-* `*ייעד*`; *šazk-* `*דחף*`; *duddu-* `*רחמן*`; *punušk-* `שאל תמיד`; *taggani-* `חזה`; *tameuman-* `של אחרים`; *utniyant-* `תושבי הארץ`; Akk. *wuʾʾuru* `מינה`, *ṭeḫû* `ניגש` (`יקרב` is reserved).

**New renderings (PC).** *kukkureške-* `קיצץ` (HL1 530); *šamenu-* `*העלים*`; *ḫupp-* `*התעלל*`; *paknu-* `*הלשין*`; *laḫḫema-* `שליחות`; *annanu-* `אילף` (HL1 372); *walkeššaraḫḫ-* `בקיאים עשו` (HL2 200b); *ḫaliḫla-* `כרע`; *maršant-* `רמאי`; *tepšawatar* `דלות`; *šarku-* `רם`; *ešša-* of a punishment `"עשו" בו`;
*piddai-* + object `*מריץ*`; *paršur* `תבשיל`; {LÚ}ŠU.I `גַּלָּב`; {LÚ}*maniyaḫḫatalla-* `מופקד`. Transliterated: NINDA *tunink-*, *šarruwa-*, {DUG}*diššummi-*, *šakka-*, *ḫarḫara-*, *walḫi-*, *kapazila-*, *kakkapa-* (as HL2 119), *ubati-* (as IN 4.6), *iyal*, *ḫapaš-*, *zaḫurti-*, *ariyalli-*.
Name without a row: the mountain *Taḫaya* `תַּחָיָה` 3.6.

**Splits, on purpose.** *ḫazziya-* `חבט` (HA) but of a target `פגע` (PC 10.4, 16.1); *appezziyan* `לאחר מכן`, but opening a story's end `ולבסוף` (PC 9.1); *maniyaḫḫ-* `הפקיד`, iterative with persons `מנהל` (PC 15.2); *arḫa* `משם` / `הלאה`; GAL "cup" `כוס` / "chief" `ראש`.

**Pre-set rows changed.** None. Escapes: HT 1.6 `[היתר שער: רחמים]`, HT 13.1 `[היתר שם: חוּזִּיָּה]`.

**Tool points.** (1) The gate of `רחמים` is not licensed by Akkadian *rēm-* in the `akk` column (HT 1.6). (2) Traps proposed: `דברי` (*uddār-met*), `ערום` ("naked" is `עירום`; `ערום` reads "cunning", PC 16.3), `אם` "mother" at a clause head.

**Cruxes.** HT 1.5 the Akkadian verb of "not to be seen"; 2.1 *nēmedu*; 5.2–5.3; 7.4 "the word of the camp goes" (*paizzi*); 8.5–8.6 *pankur* and "wolf"; 11.1 *šazk-*; 13.5–13.7 who speaks; 15.2–15.5 the tears, the tongue and the blood; 19.7 MAŠKIM (partly read) and "the first servant"; 19.10 *iškunaḫḫ-*; 22.2–22.7 who asks the old women, and what
*teperrekki* means. PC 1.4 *šamenu-* "make vanish" or "burn"; 2.3 *šarā šarter*; 6.3 *kapazila-*; 7.1 who lifted whom; 14.3–14.6 the "high barber's seat" and *ubati-*; 15.1 what is called out at night; 16.2 *e-az* and *iyal*; 20.5, 24.3 *ḫapaš-*.

### The Hittite and the Akkadian versions: differences (HT)
The Akkadian column stands beside §§1–6, in scraps beside §§7, 12–14, and beside §§21–22; §23 is only Akkadian.
| Line | Hittite | Akkadian | What it changes |
|---|---|---|---|
| 1.1 | "to the assembly" (*panku-*) | "to all the troops and to the nobles" | Who is addressed |
| 1.2–1.4 | [ill]; "the Labarna I named"; "I called him my son" | "I am ill, and behold, the little Labarna: I told you, 'he shall sit!' (I), the king, called him son" | Supplies the illness and the enthronement |
| 1.5 | "after him I used to run" | "and he – a child not fit to be seen(?)" | The verdict is only Akkadian |
| 1.6–1.7 | "did not shed tears"; "cold, and not merciful" | "tears he did not pour, mercy he did not do; cold, not merciful" | Mercy is said twice |
| 2.1 | "I seized him, and him […]" | "to my *nēmedu* I had him brought: 'What?!'" | The scene at the couch, and the cry |
| 2.2–2.3 | "and what? again his sister's son […]"; "the snake" | "no one will ever raise (one)! The king's word (he did not take), the word of his mother, that snake, he kept taking" | The vow, and "that" |
| 2.4–2.5 | "words […]"; "their words he heard" | "cold words they kept bringing"; "and (I), the king, heard" | The words are "cold", like the child |
| 2.6 | – | "to quarrel I will quarrel!" | A sentence only in Akkadian |
| 3.1–3.2 | "his mother like an ox […]: 'from me, while I live, the calf […]'" | "his mother bellows like an ox: '(the calf) of the strong ox they tore out and removed'" | The verb of the simile |
| 3.3 | "I, the king, some evil […]" | "did I do him anything? Was it not to priesthood […]?" | The office is only Akkadian |
| 3.5–3.6 | "on the king's word he had [no] mercy; how will he [hold] mercy for Ḫattuša?" | "the king's word he did not take in goodness; how will he take Ḫatti?" | Mercy ↔ taking |
| 4.1–4.6 | "he will come … will begin to demand *kattawatar* … blood he will begin to do" | "the word of his mother, his brothers …; he will approach to repay …; because of the king they will die; blood to do" | "Repay" for the blood claim; who will die |
| 5.2–5.3 | "each one's ox, each one's sheep"; "my enemies … I held" | "… will approach; those outside … I held as in a meadow (*aburriš*)" | The image of safety |
| 6.4 | "let him eat (again and again)" | *līkul* "let him eat" | Aspect |
| 6.7 | "let him not come up" | (broken) "stands" | |
| 13.2 | [they killed(?)] | *ušmīt* "he killed" | Singular; the only clue to the lost verb |
| 21.7–21.8 | "ask the *panku-*" | "to the whole (*nagbātu*)" | The same pair as 1.1 |
| 21.9 | "this do!" | "your heart, my son, it (do!)" | "My son" |
| 22.1 | *labarna* … says | *tabarna* … said | Title and tense |
| 22.2, 22.7 | "do not forsake me!"; "ask me again and again!" | "do not *teperrekki* me" (twice); "ask me, ask me!" (*šitaʾʾilinni šitaʾʾilinni*) | The Akkadian doubles the cry |
| 22.6 | "I did not know" | *ul īde* "I / he did not know" | |
| 22.8–22.9 | "and my words [I will make known to you]; well [wash me]; hold me [at your breast]" (the brackets rest on the Akkadian) | "my words I will show you again and again; wash me well; at your breast hold me, at your breast" | The Akkadian is whole, and says "breast" twice |
| 22.10 | "from the earth protect me" | "in the earth guard me" | From the grave, or in it |

## Part HA: parallels index (the Annals of Ḫattušili I, CTH 4)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-HA.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2.2 | `[na-a]n ⸢ḫar⸣-ni-in-ku-⸢un⸣ nu-uš-ši DINGIR{MEŠ}-ŠU ša-ra-a da-aḫ-ḫu-un` | והשמדתי אותה, ואת אֵלֶיהָ נטלתי, | שמואל א ה:ב | [equivalent] | ↔ `וַיִּקְחוּ פְלִשְׁתִּים אֶת אֲרוֹן הָאֱלֹהִים וַיָּבִאוּ אֹתוֹ בֵּית דָּגוֹן` (שמואל א ה:ב) – גם שם אלוהי המנוצח מובא אל בית אלוהי המנצח. שם האל השבוי מפיל את מארחו; כאן הוא מצטרף בשקט אל הבית החדש. |
| 4.1 | `MU.IM.MA-an-ni-ma I-NA {URU}a-l[a]-al-ḫa pa-a-⸢un⸣` | ובשנה שלאחריה לאֲלַלַח הלכתי, | בראשית יח:י | [equivalent] | בנוסח האכדי ↔ `שׁוֹב אָשׁוּב אֵלֶיךָ כָּעֵת חַיָּה` (בראשית יח:י) – בשתי הלשונות השנה הבאה נאמרת במלה של חיים: "לחיים", "כעת חיה". |
| 4.7 | `ša-ra-a šu-un-na-aḫ-ḫu-un` | מילאתי עד למעלה. | משלי א:יג | [equivalent] | ↔ `נְמַלֵּא בָתֵּינוּ שָׁלָל` (משלי א:יג) – אותה תמונה, בית מלא מרכוש אחרים; אצל המלך היא גאווה, במשלי היא דברי הפיתוי של חוטאים. |
| 5.7 | `nu-mu-za-kán ⸢an⸣-[da ge-nu-wa-aš-š]a-[aš(?) ḫ]a-l[i]-⸢iš⸣-t[a](?)` | אותי {אכדית: אל חיקה שָׂמָה}, | מלכים א ג:כ | [equivalent] | ↔ `וַתַּשְׁכִּיבֵהוּ בְּחֵיקָהּ` (מלכים א ג:כ) – גם שם מושם מישהו בחיק, ושם הוא תינוק. |
| 5.8 | `⸢nu-mu⸣ [ke-eš-šar-ta IṢ-BAT n]a-⸢aš⸣-mu MÈ-⸢ia pé⸣-ra-an` | ובידי {אכדית: תפסה}; ואל הקרב לפניי | ישעיהו מה:א | [equivalent] | ↔ `אֲשֶׁר הֶחֱזַקְתִּי בִימִינוֹ` (ישעיהו מה:א) – אל תופס בידו של מלך ומוביל אותו למלחמה. הלשונות אינן קרובות, והדימוי אחד. |
| 5.9 | `ḫu-u-wa-a-iš nu I-NA {URU}né-na-aš-ša MÈ-⸢ia⸣ pa-a-un` | רצה. ולנֶנַשָּׁה אל הקרב הלכתי, | שמואל ב ה:כד | [equivalent] | ↔ `כִּי אָז יָצָא יְהוָה לְפָנֶיךָ` (שמואל ב ה:כד) – גם שם האל בקרב נמצא לפני הצבא. |
| 5.11 | `⸢a⸣-ú-er nu EGIR-pa ḫé-eš-šer` | ראו, בחזרה פתחו. | דברים כ:יא | [equivalent] | ↔ `וְהָיָה אִם שָׁלוֹם תַּעַנְךָ וּפָתְחָה לָךְ` (דברים כ:יא) – גם שם "פתחה", בלי מושא, הוא כניעה של עיר. |
| 6.5 | `[ZÀ.AḪ.L]I{SAR} šu-un-ni-ia-nu-un nu 7 DINGIR{MEŠ} I-NA É {D}UTU {URU}PÚ-na` | [שחליים] זרעתי. ושבעה אֵלִים אֶל בית אֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה | שופטים ט:מה | [divergence] | ↔ `וַיִּתֹּץ אֶת הָעִיר וַיִּזְרָעֶהָ מֶלַח` (שופטים ט:מה) – אותו מעשה, ושם מלח. השווה גם AT 11.11: אותו מעשה אצל אניתה, ובפועל אחר (*aniya-*). |
| 6.11 | `IZI-it a-pa-ši-la kat-⸢ta⸣-an tar-na-aš a-pu-u-uš-ma-mu` | באש היא עצמה *שילחה את עצמה*; והם – לי | שופטים א:ח | [divergence] | ↔ `וְאֶת הָעִיר שִׁלְּחוּ בָאֵשׁ` (שופטים א:ח) – אותן שתי מלים, "שילח" ו"אש"; שם המנצחים מעלים את העיר באש, וכאן העיר עושה זאת בעצמה. |
| 6.12 | `⸢ARAD⸣{MEŠ}-ni wa-aḫ-nu-er nu {URU}ḫa-at-tu-ši` | לעבדוּת פנו. ולחַתּוּשָׁה, | שמואל ב ח:ב | [equivalent] | ↔ `וַתְּהִי מוֹאָב לְדָוִד לַעֲבָדִים` (שמואל ב ח:ב) – גם שם ארץ שלמה נעשית לעבדים של מלך אחד. |
| 7.4 | `[ZI-an wa-ar-ši-i]a-nu-nu-un ⸢nu⸣-kán ŠÀ KUR.KUR{MEŠ}` | {אכדית: את לבי} [הרגעתי]. ואל תוך הארצות | יחזקאל ה:יג | [equivalent] | ↔ `וַהֲנִחוֹתִי חֲמָתִי בָּם` (יחזקאל ה:יג) – גם שם ההשמדה מניחה את נפשו של המשמיד. |
| 8.6 | `SAG.DU-aš e-eš-ta KASKAL{ḪI.A}-aš-ša-ma-aš a-pa-a-aš` | ראש הייתה; ואת הדרכים היא | יהושע יא:י | [equivalent] | ↔ `כִּי חָצוֹר לְפָנִים הִיא רֹאשׁ כָּל הַמַּמְלָכוֹת הָאֵלֶּה` (יהושע יא:י) – אותו דימוי ואותו הקשר: עיר אחת היא "ראש" למלכים אחרים, ולכן פונים אליה. |
| 8.7 | `pé-ra-an ták-ša-⸢an-ni⸣-iš-ke-et` | לפניהם הייתה *מפלסת*. | ישעיהו כו:ז | [equivalent] | ↔ `יָשָׁר מַעְגַּל צַדִּיק תְּפַלֵּס` (ישעיהו כו:ז) – גם שם מישהו הולך לפנים ומכין את הדרך לאחרים. |
| 10.5 | `ŠA KUR {URU}ḫ[a-la-ap šar-di]-an-ni kat-ta-an e-eš-ta` | של ארץ חַלַבּ [לעזרה] היו עמם. | שמואל ב ח:ה | [equivalent] | ↔ `וַתָּבֹא אֲרַם דַּמֶּשֶׂק לַעְזֹר לַהֲדַדְעֶזֶר` (שמואל ב ח:ה) – אותו מהלך: מלך תוקף עיר, צבא מעיר גדולה בא לעזרתה, ושניהם מובסים. |
| 10.7 | `nu kap-p[u-u]-wa-an-da-〈aš〉 UD{KAM.ḪI.A}-aš {ÍD}pu-u-ra-n[a-an]` | ובימים ספורים את (הנהר) פְּרָת | בראשית טו:יח | [cognate] | השם: Purana (באכדית *Purattu*) הוא `פְּרָת` ↔ `עַד הַנָּהָר הַגָּדֹל נְהַר פְּרָת` (בראשית טו:יח). |
| 10.7 | `nu kap-p[u-u]-wa-an-da-〈aš〉 UD{KAM.ḪI.A}-aš {ÍD}pu-u-ra-n[a-an]` | ובימים ספורים את (הנהר) פְּרָת | במדבר ט:כ | [equivalent] | הניב "ימים ספורים" ↔ `יָמִים מִסְפָּר` (במדבר ט:כ). |
| 10.11 | `[nu-uš-ma-aš SAḪAR{ḪI.A}-u]š še-er ar-nu-nu-un` | [עליהם עפר] העליתי. | יחזקאל כז:ל | [divergence] | ↔ `וְיַעֲלוּ עָפָר עַל רָאשֵׁיהֶם` (יחזקאל כז:ל) – שם האבלים מעלים עפר על ראשי עצמם; כאן המנצח מעלה אותו על אחרים. |
| 11.1 | `nu-kán KÙ.BABBAR KÙ.S[I₂₂ ]-un` | וכסף (ו)זהב […] | ישעיהו ב:ז | [equivalent] | בנוסח האכדי ↔ `וַתִּמָּלֵא אַרְצוֹ כֶּסֶף וְזָהָב וְאֵין קֵצֶה לְאֹצְרֹתָיו` (ישעיהו ב:ז) – אותו ריבוי, באותם שני חומרים, ובאותה דרך שלילה: "אין קצה", "אין פנים ושער". |
| 11.8 | `[{GI]Š}IG-ia IŠ-TU KÙ.BABBAR KÙ.SI₂₂ ḫa-[li-iš-ši-ia-nu-un]` | ואת הדלת בכסף (ו)זהב ציפיתי. | מלכים א ו:כב | [equivalent] | ↔ `וְאֶת כָּל הַבַּיִת צִפָּה זָהָב` (מלכים א ו:כב) – גם שם הקירות והדלתות של בית האל מצופים. כאן לא נאמר של איזה בית הקיר והדלת, והשורה עומדת בין רשימות הרכוש של חשווה. |
| 12.1 | `[1 {GIŠ}BANŠ]UR KÙ.SI₂₂ TÁM-LU-Ú 3 {G[IŠ}BANŠU]R KÙ.BABBAR` | שולחן {אכדית: אחד} של זהב, משובץ, שלושה שולחנות של כסף, | שמות כח:יז | [cognate] | *tamlû*, מלה אכדית מן השורש "מלא", "מילוי של אבנים" ↔ `וּמִלֵּאתָ בוֹ מִלֻּאַת אֶבֶן` (שמות כח:יז). |
| 12.2 | `[3 {GIŠ}BANŠUR] KÙ.BABBAR 1 {GIŠ}GU.ZA NÉ-ME-D[I] TÁM-LU-Ú` | {אכדית: שלושה שולחנות} של כסף, כיסא אחד עם משענת, משובץ, | מלכים א י:יח | [equivalent] | ↔ `וַיַּעַשׂ הַמֶּלֶךְ כִּסֵּא שֵׁן גָּדוֹל וַיְצַפֵּהוּ זָהָב מוּפָז` (מלכים א י:יח) – כיסא מלכותי של חומר יקר; שלמה עושה אותו, וחתושילי נוטל אותו. |
| 12.6 | `A-NA {D}UT[U {URU}PÚ-na p]é-da-aḫ-ḫu-un` | לאֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה נשאתי. | שמואל ב ח:יא | [equivalent] | ↔ `גַּם אֹתָם הִקְדִּישׁ הַמֶּלֶךְ דָּוִד לַיהוָה` (שמואל ב ח:יא) – גם שם הכסף והזהב של עמים מנוצחים ניתנים לאלוהי המלך. שם ניתנים כלים בלבד; כאן גם אלים. |
| 14.2 | `〈A-IA-LU KÙ.SI₂₂〉 nu {M}ta-wa-an-na-ga-*aš* ma-a-ri-i[n]` | ⟨אַיָּל של זהב.⟩ ואת הרומח של תַּוַנַּגָּה | מלכים א ה:ג | [cognate] | *AYYALU*, המלה האכדית הכתובה כאן, היא "אַיָּל" ↔ `לְבַד מֵאַיָּל וּצְבִי וְיַחְמוּר` (מלכים א ה:ג). |
| 14.4 | `ku-e-er-šu-un nu I-NA {URU}zi-ip-pa-aš-na pa-a-un` | חתכתי. ולזִיפַּשְׁנָה הלכתי, | שמואל א יז:נא | [equivalent] | ↔ `וַיִּכְרָת בָּהּ אֶת רֹאשׁוֹ` (שמואל א יז:נא) – ראש המנוצח נחתך בידי המנצח עצמו. |
| 14.9 | `an-da {D}UTU-uš ti-ia-at` | פנימה אֵל הַשֶּׁמֶשׁ צעד. | יהושע י:יג | [divergence] | ↔ `וַיַּעֲמֹד הַשֶּׁמֶשׁ בַּחֲצִי הַשָּׁמַיִם` (יהושע י:יג) – גם שם השמש נזכר בתוך סיפור מלחמה, אבל הוא עומד במקומו; כאן הוא צועד פנימה. |
| 15.4 | `ar-ḫa tar-ku-wa-al-li-iš-ke-nu-un` | הייתי נועץ מבט *זועם*. | איוב טז:ט | [equivalent] | ↔ `צָרִי יִלְטֹשׁ עֵינָיו לִי` (איוב טז:ט) – גם שם המבט של האויב הוא מבט של חיה לפני הטרף. |
| 17.4 | `ŠA GÉME{MEŠ}-ŠU ŠU{MEŠ}-uš IŠ-TU {NA₄}ARA₅ da-aḫ-ḫu-un` | את יְדֵי אֲמָהוֹתֶיהָ מן הריחיים לקחתי, | שמות יא:ה; איכה ה:יג | [equivalent] | ↔ `עַד בְּכוֹר הַשִּׁפְחָה אֲשֶׁר אַחַר הָרֵחָיִם` (שמות יא:ה) – גם שם השפחה שליד הריחיים היא האדם הנמוך ביותר בארץ. השווה גם `בַּחוּרִים טְחוֹן נָשָׂאוּ` (איכה ה:יג), הטחינה כעבודת שבויים. |
| 17.5 | `ŠA ARAD{MEŠ}-ia ŠU{MEŠ}-ŠU-NU IŠ-TU KIN da-aḫ-ḫu-un` | ואת יְדֵי עבדיה מן *המלאכה* לקחתי, | תהלים פא:ז | [equivalent] | ↔ `הֲסִירוֹתִי מִסֵּבֶל שִׁכְמוֹ כַּפָּיו מִדּוּד תַּעֲבֹרְנָה` (תהלים פא:ז) – אותו ניב ממש: שחרור מעבדות נאמר כידיים שנלקחות מכלי העבודה. |
| 17.7 | `a-ra-wa-aḫ-ḫu-un na-aš QÁB-LI-ŠU-NU ar-ḫa la-a-nu-un` | פטרתי אותם, ואת מותניהם התרתי, | ישעיהו מה:א | [divergence] | ↔ `וּמָתְנֵי מְלָכִים אֲפַתֵּחַ` (ישעיהו מה:א) – אותו מעשה, התרת מותניים, במובן הפוך: שם המלכים מאבדים את כוחם, וכאן העבדים נפטרים מעבודתם. הפסוק שבו נמצא גם המקבילה ל"בידי תפסה" (5.8). |
| 17.8 | `na-aš A-NA {D}UTU {URU}PÚ-na GAŠAN-IA EGIR-an tar-na-⸢aḫ-ḫu-un⸣` | ולאֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה, גבירתי, שילחתי אותם. | ויקרא כה:י | [cognate] | בנוסח האכדי, אם הסימנים AMA.AR.GI נקראים *andurāru* ↔ `וּקְרָאתֶם דְּרוֹר בָּאָרֶץ` (ויקרא כה:י) – הכרזת שחרור על עבדים. בתורה הם שבים אל משפחתם; כאן הם עוברים מאדון אל אֵלָה. |
| 19.1 | `{ÍD}ma-a-⸢la⸣-an-na Ú-UL ku-[iš-ki ]` | ואת (הנהר) מָלָה אף אחד לא {אכדית: עבר}, | יהושע כד:ב | [cognate] | בנוסח האכדי: *ebēru*, "לעבור נהר", הוא הפועל העברי "עבר", והנהר הוא פרת ↔ `בְּעֵבֶר הַנָּהָר יָשְׁבוּ אֲבוֹתֵיכֶם` (יהושע כד:ב) – גם שם הנהר הוא קו, ומעבר לו מקום אחר. |
| 20.4 | `túḫ-ḫu-wa-in-ma ne-pí-[ša-aš` | ואת העשן {אכדית: לאֵל הַשֶּׁמֶשׁ} של השמים {אכדית: ולאֵל הַסְּעָרָה הראיתי}. | יהושע ח:כ | [equivalent] | ↔ `וְהִנֵּה עָלָה עֲשַׁן הָעִיר הַשָּׁמַיְמָה` (יהושע ח:כ) – גם שם עשן העיר השרופה עולה אל השמים; אבל שם רואים אותו האויבים, וכאן האלים. |
| 20.6 | `A-NA {GIŠ}MAR.GÍD.DA tu-u-ri-[ia-nu]-un` | אל העגלה רתמתי. | שמואל א ו:ז; מלכים ב יט:כח | [divergence] | ↔ `וַאֲסַרְתֶּם אֶת הַפָּרוֹת בָּעֲגָלָה` (שמואל א ו:ז) – שם בהמות נרתמות לעגלה שנושאת קודש; כאן במקום הבהמות – מלכים. השווה גם `וְשַׂמְתִּי חַחִי בְּאַפֶּךָ` (מלכים ב יט:כח), מלך שמובל כבהמה. |


## Part HT: parallels index (the Testament of Ḫattušili I, CTH 6)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-HT.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1.2 | `me-⸢mi⸣-i[š-t]a ka-a-ša ar-[ma-ni-ia-aḫ-ḫa-at` | אמר: הנה, {אכדית: חולה אני, והנה הילד}, | בראשית מז:כט | [equivalent] | ↔ `וַיִּקְרְבוּ יְמֵי יִשְׂרָאֵל לָמוּת וַיִּקְרָא לִבְנוֹ` (בראשית מז:כט) – גם שם אדם זקן פותח את דבריו האחרונים במצבו, ומיד אחר כך בבן. |
| 1.4 | `DUMU-la-ma-an ḫal-zi-iḫ-ḫu-un [` | בני קראתי לו […], | תהלים ב:ז | [equivalent] | ↔ `יְהוָה אָמַר אֵלַי בְּנִי אַתָּה` (תהלים ב:ז) – בן נעשה בקריאה. שם אלוהים קורא למלך; כאן מלך קורא לבן אחותו, ועוד בצוואה הזאת הוא מבטל את הקריאה (3.1). |
| 1.6 | `Ú-UL iš-ḫa-aḫ-ru-wa-at-ta-at ⸢Ú⸣-[UL-aš` | לא דמע, לא {אכדית: עשה רחמים}; | שמואל ב יב:כא | [divergence] | ↔ `בַּעֲבוּר הַיֶּלֶד חַי צַמְתָּ וַתֵּבְךְּ` (שמואל ב יב:כא) – גם שם דמעות ליד מיטת חולה, אבל שם בוכה המלך על הילד; כאן הילד אינו בוכה על המלך. |
| 1.7 | `e-⸢ku⸣-na-ša-aš na-aš Ú-UL g[e-en-zu-wa-la-aš]` | קר הוא, ולא [רחום] הוא. | יואל ב:יג | [cognate] | בנוסח האכדי: *rēmēnû* ו"רחום" משורש אחד ↔ `כִּי חַנּוּן וְרַחוּם הוּא` (יואל ב:יג). בחתית *genzu-* הוא "חיק, קרביים", ומשם רחמים. |
| 2.3 | `Ú-UL da-a-aš nu an-na-aš-ša-aš ⸢MUŠ⸣-[aš` | לא לקח; {אכדית: ואת דבר} אימו, הנחש {אכדית: ההוא, היה לוקח}! | בראשית ג:יג | [equivalent] | ↔ `הַנָּחָשׁ הִשִּׁיאַנִי` (בראשית ג:יג) – גם שם הנחש פועל בדיבור, ומי ששומע לו מאבד את מקומו. ההקבלה טיפולוגית. |
| 3.1 | `da-a-la Ú-UL DUMU-IA a-p[a-a-aš` | הַנַּח! לא בני הוא! {אכדית: ואימו כשור גועה}: | הושע א:ט | [equivalent] | ↔ `כִּי אַתֶּם לֹא עַמִּי` (הושע א:ט) – ביטול קרבה במשפט אחד, במלות הקרבה עצמן בתוספת "לא". |
| 3.2 | `ḫu-iš-wa-an-ti-wa-mu-kán {G[U₄}AMAR-un` | "ממני, בעודי בחיים, את העגל {אכדית: של השור החזק עקרו, והרחיקו אותו!} | שמואל א ו:יב | [equivalent] | ↔ `הָלְכוּ הָלֹךְ וְגָעוֹ` (שמואל א ו:יב) – גם שם פרות גועות כשעגליהן נלקחו מהן. |
| 3.4 | `na-an ⸢pa⸣-ra-a aš-šu-ú-i ḫu-[it-ti-ia-an-ni-eš-ke-nu-un` | ואותו קדימה, לטובה [הייתי מושך]! | הושע יא:ד | [equivalent] | ↔ `בְּחַבְלֵי אָדָם אֶמְשְׁכֵם` (הושע יא:ד) – אב מאוכזב נזכר איך משך את הבן בטוב. אותו פועל, "משך", ואותו כאב. |
| 6.2 | `DUMU-mi la-ba-ar-ni [É-e]r pé-eḫ-ḫu-[un A.ŠÀ{ḪI.A}-še me-e]k-ki` | לבני, לַבַּרְנָה, [בית] נתתי; [שדות לו] הרבה | שמואל ב יד:כד | [divergence] | ↔ `יִסֹּב אֶל בֵּיתוֹ וּפָנַי לֹא יִרְאֶה` (שמואל ב יד:כד) – גם שם בן שהמלך כועס עליו נשלח אל ביתו ואינו רואה את פני המלך. אבשלום מקבל בית בלבד; כאן המלך מונה שדות, שוורים וצאן. |
| 6.4 | `nu az-zi-ik-ke-ed-du [a]k-ku-u[š-ke-e]d-d[u` | ויהיה אוכל, ויהיה שותה! | שמואל ב ט:יא | [cognate] | בנוסח האכדי, "אכל" ↔ `וּמְפִיבֹשֶׁת אֹכֵל עַל שֻׁלְחָנִי` (שמואל ב ט:יא) – גם שם מי שאיבד את זכותו למלוכה מקבל מזון לכל ימיו. |
| 6.7 | `na-aš-kán ša-ra-a le-e ú-i[š-k]e-et-ta n[a-aš É-ri-iš-ši e-eš]-du` | אַל יהיה בא למעלה; הוא [בביתו יהיה]! | מלכים א א:נב; מלכים א א:נג | [equivalent] | ↔ `וְאִם רָעָה תִמָּצֵא בוֹ` (מלכים א א:נב); `לֵךְ לְבֵיתֶךָ` (מלכים א א:נג) – אותו הסדר: מי שהפסיד במלוכה חי, בתנאי, בביתו. |
| 7.3 | `[DINGIR-LI]M-iš UR.MAḪ-aš pé-di UR.[MAḪ-an-pát` | האֵל במקום אריה אריה ממש […]. | בראשית מט:ט | [equivalent] | ↔ `כָּרַע רָבַץ כְּאַרְיֵה` (בראשית מט:ט) – גם בברכתו האחרונה של יעקב הבן שנועד לשלטון הוא אריה. |
| 8.4 | `[DUMU-an ták-k]u la-aḫ-ḫa-ma pé-e-ḫu-te-et-⸢te⸣-n[i na-an SIG₅-in] EGIR-pa ú-wa-te-tén` | [את הבן – אם] למערכה תוליכו (אותו), [בטוב] בחזרה הביאו (אותו)! | שמואל ב יח:ה | [equivalent] | ↔ `לְאַט לִי לַנַּעַר לְאַבְשָׁלוֹם` (שמואל ב יח:ה) – גם שם מלך מבקש מאנשי הצבא לשמור בקרב על בנו. |
| 9.3 | `[le-e k]u-iš-⸢ki⸣ šar-ra-at-ta ki-i {URU}ši-na-[ḫu]-wa-〈aš〉 {URU}ú-ba-ri-ia-aš-ša` | [אַל] אף אחד יחצה! (כמעשה) הזה של שִׁינַחוּוָה ואוּבַּרִיָּה, | שמואל א טו:כד | [equivalent] | ↔ `כִּי עָבַרְתִּי אֶת פִּי יְהוָה וְאֶת דְּבָרֶיךָ` (שמואל א טו:כד) – גם בעברית דבר של מלך או אל הוא קו שאפשר לעבור. |
| 10.5 | `[ku-i-e-eš ša]-ak-te-ni nu DUMU-la-ma-an ḫa-at-⸢ta⸣-aḫ-ḫi-iš-ke-te-en` | יודעים – את בני החכימו תמיד! | תהלים קה:כב | [equivalent] | ↔ `וּזְקֵנָיו יְחַכֵּם` (תהלים קה:כב) – גם שם אנשי המלך מקבלים חכמה ממי שמעליהם. כאן הכיוון הפוך: הגדולים מחכימים את הילד בחכמתו של הזקן. |
| 11.3 | `[zi-ik-wa-an-na-a]š? ḫal-za-it-ta nu-ut-ta {LÚ.MEŠ}ŠU.GI {URU}KÙ.BABBAR-TI le-e me-mi-eš-kán-du` | "[אתה לנו] קראת!" ואליך זקני חַתִּי אַל ידברו! | מלכים א יב:ח | [divergence] | ↔ `וַיַּעֲזֹב אֶת עֲצַת הַזְּקֵנִים` (מלכים א יב:ח) – שם מלך צעיר נכשל כי לא שמע לזקנים; כאן המלך הזקן מצווה שלא ידברו אליו. |
| 13.5 | `[LUGAL-u-e-ez-zi a-pa-a-ša na]m-ma {URU}ḫa-at-tu-ša-an ša-⸢al-la-ia⸣` | [ימלוך]!" [והיא ועוד]: את חַתּוּשָׁה, (ואת) [הבתים] הגדולים | משלי ל:כב | [equivalent] | ↔ `תַּחַת עֶבֶד כִּי יִמְלוֹךְ` (משלי ל:כב) – עבד המולך הוא הדוגמה לסדר הפוך, במשלי ובפי המסיתים בחתושה. |
| 14.3 | `ku-e-el-kán [GU₄-uš da-a-an-za k]u-e-el-kán UDU-uš-⸢ma?⸣` | של מי [השור נלקח], ושל מי הצאן | שמואל א יב:ג | [equivalent] | ↔ `אֶת שׁוֹר מִי לָקַחְתִּי וַחֲמוֹר מִי לָקַחְתִּי` (שמואל א יב:ג) – בשני נאומי פרידה של מנהיג זקן לפני הקהל, אותה שאלה, "שור מי". שמואל מנקה בה את עצמו; המלך מאשים בה את בתו. |
| 14.12 | `LUGAL-ša Ú-UL ku-⸢it⸣-[ki ša-a]g-ga-aḫ-ḫi` | ו(אני), המלך, איני יודע שום דבר! | מלכים א א:יח | [equivalent] | ↔ `אֲדֹנִי הַמֶּלֶךְ לֹא יָדָעְתָּ` (מלכים א א:יח) – גם שם מלך זקן, בתוך ביתו, אינו יודע מה נעשה בשמו. |
| 16.4 | `[ te-eḫ-ḫu-u]n at-ta-aš ut-tar pé-e-eš-ši-i-e-et` | […] [שַׂמְתִּי]. את דבר האב היא השליכה. | משלי א:ח | [equivalent] | ↔ `שְׁמַע בְּנִי מוּסַר אָבִיךָ` (משלי א:ח) – בשני המקומות "דבר האב" הוא דבר שאפשר להחזיק או לעזוב. |
| 17.3 | `[ ] ú-ga-an-za DUMU.MUNUS-TI Ú-UL ḫal-zi-iḫ-ḫi` | […] (לא קראה), ואני לא אקרא לה בת! | ירמיהו ג:יט | [equivalent] | ↔ `אָבִי תִּקְרְאִו (תִּקְרְאִי) לִי` (ירמיהו ג:יט) – גם שם אב מאוכזב מבת, והקריאה "אבי" היא הסימן לקשר שנשבר. |
| 19.2 | `[pa-aḫ-ḫa-aš-d]u-ma-at nu NINDA-an az-za-aš-te-ni wa-a-tar-ra e-ku-ut!-te-ni` | שִׁמרו! לחם תאכלו, ומים תשתו! | ישעיהו א:יט | [equivalent] | ↔ `אִם תֹּאבוּ וּשְׁמַעְתֶּם טוּב הָאָרֶץ תֹּאכֵלוּ` (ישעיהו א:יט) – שמיעה תמורת אכילה, ומיד אחריה התנאי ההפוך. |
| 19.5 | `[{URU}ḫa-tu-tu-š]i!-ša-an Ú-UL ḫu-i-iš-te-ni nu ḫar-ak-te-ni` | [בחַתּוּשָׁה] לא תחיו, ותאבדו! | דברים ל:יח | [equivalent] | ↔ `כִּי אָבֹד תֹּאבֵדוּן` (דברים ל:יח) – אותו מבנה: אם תשמרו – חיים, אם לא – אובדן. שם התנאי הוא של אל, כאן של מלך. |
| 19.13 | `[ma-ši-eš-ša]-kán ḫu-wa-a-er ŠA {LÚ}GAL.GAL-TIM É-SÚ-NU ku-wa-pí Ú-UL-at ḫar-ke-e-er` | [וכמה] ברחו? בתיהם של הגדולים – היכן? הלא אבדו? | זכריה א:ה | [equivalent] | ↔ `אֲבוֹתֵיכֶם אַיֵּה הֵם` (זכריה א:ה) – אותו נימוק: מי שלא שמע פעם, היכן הוא היום? השאלה היא ההוכחה. |
| 20.4 | `[Ú-UL-m]a pa-aḫ-ḫa-aš-⸢du-ma⸣ KUR-e-še-me-et ta-me-u-ma-an ki-i-ša-ri šu-me-ša` | [לא] תשמרו, ארצכם תיעשה של אחרים. ואתם, | איכה ה:ב | [equivalent] | ↔ `נַחֲלָתֵנוּ נֶהֶפְכָה לְזָרִים` (איכה ה:ב) – מה שכאן הוא איום, שם כבר קרה. |
| 20.7 | `[le-e] na-it-ti EGIR-pa-ia-kán le-e ma-uš-ta ma-a-an-ga-an` | [אַל] תטה, ואחורה אַל תיפול! אילו | דברים יז:כ | [equivalent] | ↔ `וּלְבִלְתִּי סוּר מִן הַמִּצְוָה יָמִין וּשְׂמֹאול` (דברים יז:כ) – אמירה דומה על מלך: הדבר הוא קו, ואין לסטות ממנו לשום צד. שם ימין ושמאל, כאן קדימה ואחורה. |
| 21.3 | `[tup-p]í ITU-mi ITU-mi pé-ra-an-ti-it ḫal-ze-eš-ša-an-du nu-za-an` | את הלוח, חודש אחר חודש לפניך יקראו! ו(את) | דברים יז:יט | [equivalent] | ↔ `וְקָרָא בוֹ כָּל יְמֵי חַיָּיו` (דברים יז:יט) – גם שם דברים כתובים נקראים לפני המלך תמיד, כדי שיזכור את מקומו. שם הוא קורא בעצמו, כאן קוראים לפניו; ושם אלה דברי אל, וכאן דברי אב. |
| 21.4 | `[ud-da]-⸢a⸣-ar-me-et ḫa-at-ta-〈ta〉-me-et-ta kar-ta ši-iš-at-ti` | דְּבָרַי ואת חכמתי בלבך תטביע; | שיר השירים ח:ו; משלי ג:ג | [equivalent] | ↔ `שִׂימֵנִי כַחוֹתָם עַל לִבֶּךָ` (שיר השירים ח:ו); `כָּתְבֵם עַל לוּחַ לִבֶּךָ` (משלי ג:ג) – הלב הוא חומר שאפשר לחתום או לכתוב בו. |
| 21.9 | `ku-it kar-di nu-za a-pa-a-at e-eš-ši` | מה שבלבך – את זה עשה! | שמואל ב ז:ג | [equivalent] | ↔ `כֹּל אֲשֶׁר בִּלְבָבְךָ לֵךְ עֲשֵׂה` (שמואל ב ז:ג) – אותו משפט, כמעט מלה במלה. שם נביא אומר אותו למלך, וכאן אב לבנו, אחרי שהטביע את דבריו שלו באותו לב. |
| 22.9 | `[tág-ga-n]i-ia-ta-mu-za-pa an-d[a ḫar-ak] nu-mu tág-ga-[ni-ia-ta]` | ואל חזך {אכדית: החזיקי} אותי, ואותי בחזך | מלכים א א:ב | [divergence] | ↔ `וְשָׁכְבָה בְחֵיקֶךָ וְחַם לַאדֹנִי הַמֶּלֶךְ` (מלכים א א:ב) – גם שם גופה של אשה מחמם מלך זקן; אבל שם עבדיו מוצאים לו נערה, וכאן הוא עצמו מבקש ממישהי ששמה ידוע לו. |
| 22.10 | `𒀹 ták-na-az pa-aḫ-⸢ši⸣` | מן האדמה שמרי! | – | [cognate] | בנוסח האכדי: *erṣetu* "ארץ" ו־*naṣāru* "נצר". |
| 22.10 | `𒀹 ták-na-az pa-aḫ-⸢ši⸣` | מן האדמה שמרי! | בראשית מז:כט | [equivalent] | ↔ `אַל נָא תִקְבְּרֵנִי בְּמִצְרָיִם` (בראשית מז:כט) – גם יעקב מסיים בבקשה שעניינה גופו והאדמה. |


## Part PC: parallels index (the Palace Chronicle, CTH 8)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-PC.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1.2 | `pa-aš-ši-la-an IṢ-BAT še pa-a-er ḪUR.SAG-i š[a-an-na-pí-l]i pa-aḫ-ḫu-ur` | חלוק־אבן תפס. והם הלכו, בהר [ריק(?)] אש | משלי כ:יז | [equivalent] | ↔ `וְאַחַר יִמָּלֵא פִיהוּ חָצָץ` (משלי כ:יז) – אבן בלחם, כמשל לאכזבה. כאן היא מקרה, ומישהו משלם עליו. |
| 1.3 | `pa-ri-er še {LÚ}NINDA.DÙ.DÙ ḫu-u-up-pí-er ku-i-⸢da⸣ [IṢ-BAT pa-aš-ši-l]a-an šal-li-in` | לִיבּוּ, והם באופה *התעללו*, משום [שתפס חלוק־אבן] גדול, | בראשית מ:א | [equivalent] | ↔ `חָטְאוּ מַשְׁקֵה מֶלֶךְ מִצְרַיִם וְהָאֹפֶה` (בראשית מ:א) – גם שם אופה של מלך נענש, וחטאו אינו נאמר. כאן הוא נאמר בדיוק: אבן אחת. |
| 3.6 | `ḪUR.SAG ta-ḫa-ia-i pé-ḫu-te-er nu-uš GU₄-li tu-ri-er {m}nu-un-nu-uš-ša` | אל הר תַּחָיָה הוליכו, וכשור רתמו אותם. ושל נוּנּוּ | שמואל א ו:ז | [equivalent] | ↔ `וַאֲסַרְתֶּם אֶת הַפָּרוֹת בָּעֲגָלָה` (שמואל א ו:ז) – הפועל של רתימת בהמה. השווה גם HA 20.5–6, ושם נרתמים מלכים לעגלה. |
| 3.8 | `{m}nu-un-nu-ú-i-ia ša-ku-wa-aš-ma-〈aš〉 ḫu-e-ek-ta` | ולפני נוּנּוּ, לעיניהם, שחט. | מלכים ב כה:ז | [equivalent] | ↔ `וְאֶת בְּנֵי צִדְקִיָּהוּ שָׁחֲטוּ לְעֵינָיו` (מלכים ב כה:ז) – אותו פועל ואותו עונש: לא האשם נהרג, אלא קרובו, והאשם רואה. |
| 6.2 | `[nu A-NA L]Ú? {URU}⸢uš-ša⸣ {[DUG}M]UD₄ GEŠTIN! pa-iš ma-a-an A-⸢BI⸣ LUGAL IŠ-ME UM-MA LUGAL-MA` | [ולאיש](?) אוּשָּׁה כלי של יין נתן. כאשר אבי המלך שמע, כה המלך: | שמואל א כב:ו | [cognate] | *IŠME*, האכדוגרמה של "שמע", היא מן השורש "שמע" ↔ `וַיִּשְׁמַע שָׁאוּל` (שמואל א כב:ו). |
| 11.7 | `ar-ḫa pé-e-ḫu-te-er ša-an e-eš-ši-ker ša-aš BA.ÚŠ` | משם הוליכו, ועשו בו, ומת. | בראשית מ:ב | [equivalent] | ↔ `וַיִּקְצֹף פַּרְעֹה עַל שְׁנֵי סָרִיסָיו` (בראשית מ:ב) – גם שם אנשי היין והלחם של מלך נענשים. שם יש כעס, אסיר וחלום; כאן שלוש מלים. |
| 14.1 | `⸢LUGAL⸣-un-wa-az me-ek-ki ḫa-li-iḫ-la-at-ti {D}!iš-pu-da-aš-i-na-ar-an LUGAL-uš da-a-aš` | הרבה אתה כורע לפני המלך!" את אִישְׁפּוּדַשִׁינַרָה המלך לקח. | בראשית מא:יד | [equivalent] | ↔ `וַיְרִיצֻהוּ מִן הַבּוֹר` (בראשית מא:יד) – גם שם אסיר יוצא מן הכלא ונלקח ישר אל המלך, ומתמנה. |
| 16.1 | `ma-a-an ⸢LUGAL⸣-wa-aš pé-ra-an ši-eš-kán-zi ku-iš ḫa-az-zi-iz-zi nu-uš-še GEŠTIN-an a-ku-wa-an-na pí-an-⸢zi⸣` | כאשר לפני המלך יורים, מי שפוגע – לו יין לשתות נותנים, | שמואל א כ:כ | [equivalent] | ↔ `שְׁלֹשֶׁת הַחִצִּים צִדָּה אוֹרֶה` (שמואל א כ:כ) – יריית חצים אל מטרה כמעשה של אנשי חצר; שם היא אות סתר בין ידידים, וכאן משחק ששכרו כוס. |
| 20.1 | `A-ḪI LUGAL A-NA˽P[A-NI L]UGAL ku-i-⸢e⸣-eš e-eš-kán-ta {m}[am]-mu-na` | אחי המלך אשר לפני המלך יושבים: אַמּוּנָה, | מלכים א י:ה | [equivalent] | ↔ `וּמַאֲכַל שֻׁלְחָנוֹ וּמוֹשַׁב עֲבָדָיו` (מלכים א י:ה) – גם שם שולחן המלך וסדר היושבים בו הם מראה הראוי לתיאור. |
