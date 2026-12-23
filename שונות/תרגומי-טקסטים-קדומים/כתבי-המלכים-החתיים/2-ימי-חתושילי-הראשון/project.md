# Project: the days of Ḫattušili I (keys HA, HT, PC)

Round 12 run 3 (2026-12-23). Read `../corpus.md`, `../renderings.md`, `../translator-brief--kings.md`.

## Scope and base
- **HA** – the Annals (the "manly deeds") of Ḫattušili I, CTH 4, the Hittite version: `composite-HA.tsv`, KBo 10.2 throughout; the Akkadian version KBo 10.1 in the column `akk`. 153 lines, 21 §§.
- **HT** – the Testament (political will) of Ḫattušili I, CTH 6: `composite-HT.tsv`, the single bilingual tablet KUB 1.16 + KUB 40.65; the Akkadian cols. I and IV in `akk`. 158 lines, 23 §§ (§23, the
  colophon, only in Akkadian).
- **PC** – the Palace Chronicle, CTH 8: `composite-PC.tsv`, KBo 3.34 and the copies that carry it on. 121 lines, 24 §§ and the colophon; the numbering is ours. Left out as too damaged: the list in the TSV head.
- No open critical edition of any of the three; no open modern translation on disk.

## Progress
Set up 2026-12-23. (The coordinator records each part and review here.)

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
**PC:** 3.8 *šakuwa-* "eyes" is in the text; 2.4 *š=an=ašta* "it"; 2.3 *šart-* `*מרח*` (CHD), not "marked"; *nāwi* + present = "had not yet" (3.4–5, 4.5, 18.3–4): Šarmaššu does not stammer; *arta* is present (8.3, 17.1); 15.2 acc. "their young ones"; 24.2 *ēšzi* "is"; 16.3 a second reading (CHD, *piddai-* A 3) in the note; 19.5 *uppa-* `שיגר`, as AH; variants added at 14.4, 20.1, 20.2.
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
