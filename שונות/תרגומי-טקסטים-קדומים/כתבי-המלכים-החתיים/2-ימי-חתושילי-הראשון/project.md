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
| 6.5 | "[cress] I sowed" | "on its ground it was not *itārraššu*; I left(?) it" | No sowing of cress |
| 7.4 | "I soothed [my mind]" | "his heart he made wide(?)" | The image |
| 7.5, 14.9 | the Sun "stepped into" the lands | the Sun "stood" (*ittaziz*) | The verb |
| 7.5 | "the manly deed which …" | "whatever I brought" | "Manly deed" is only Hittite |
| 8.1–8.2 | "I defeated […] Appaya, […] Takšannaya" | the chariots of Abbaya he poured out(?); the strangers(?), cattle and sheep of Takšannaya he took | Supplies the lost objects |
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
| 14.2 | Tawannaga is a man; his spear is thrown away | Taunaga is a city; no spear | Who lost his head |
| 16.6–16.7 | two pairs of wagons loaded with silver | two wagons of gold, two *mayaltu* of silver | The metal is the cargo or the wagon |
| 17.1, 17.3 | a silver stag; the prow plated with gold | no stag; the prow of silver; "from Ḫaḫḫa I brought (it), to the Sun-goddess I made (it) go up" | The Akkadian has the verb that the Hittite list lacks |
| 17.5 | the slaves' hands from the work (sickle?) | likewise, "from their hands he removed" | |
| 17.8 | "to the Sun-goddess I released them" | "in her house he settled them; under heaven I established their release (AMA.AR.GI)" | The Akkadian has the legal term and "under heaven" |
| 17.11 | the wall below and above | the outer wall and the outer gate | |
| 19.1 | the river Mala | the Euphrates (Puratta) | One river, two names (10.7 has Purana) |
| 19.5–19.8 | Sargon defeated the troops of Ḫaḫḫa, did nothing to it, did not burn it | he overthrew(?) the troops, did nothing to the city, threw no fire, showed the Storm-god no smoke | Supplies the negations and the smoke |
| 20.1–20.4 | Ḫaššuwa and Ḫaḫḫa destroyed; the smoke […] of Heaven | the kings of Ḫašši and Ḫaḫḫa; "threw fire; showed the smoke to the Sun of Heaven and the Storm-god" | Supplies the two gods |
| 20.5 | the kings of Ḫaššuwa and of Ḫaḫḫa harnessed | only the king of Ḫaḫḫa | One king or two |
| 21 | colophon "tablet […] of the manliness of Ḫattušili" | none | |
