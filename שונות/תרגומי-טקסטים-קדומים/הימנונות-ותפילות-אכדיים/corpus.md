# The Akkadian hymns and prayers (`הימנונות-ותפילות-אכדיים/`)

Opened by Round 10 run 5 (AK2), 2026-12-22. The hymns and prayers of the Old Babylonian period (c. 1850–1600 BCE), the
first Semitic poetry of prayer that survives in quantity – a thousand years older than the oldest psalms. Base: **SEAL**
(Sources of Early Akkadian Literature, ed. M. P. Streck and N. Wasserman), a transliteration with a lemma for every word;
its English is rank 3. Since Round 12 run 5 (AK3, 2026-12-23) the corpus also holds the **Standard Babylonian** prayers and hymns of the first
millennium BCE (projects 6–11; base: **eBL**): the *šuʾila* ("hand-lifting") prayers, the Great Hymns and Prayers, the theological hymns, the Elevation of
Babylon. The Great Prayers to Nabû and Ištar live here and not beside Ludlul and the Šamaš hymn in the wisdom corpus: they are prayers in form and use, share
their formulas with the šuʾilas, and the wisdom corpus's personal-religion renderings bind them in either place.

| # | Project | KEY | Texts | Entries |
|---|---|---|---|---|
| 1 | `1-שירת-אגושיה/` | AG | **AGA** Agušaya A (VS 10 214), **AGB** Agušaya B (RA 15 159) – one poem in ten songs | 277 + 140 |
| 2 | `2-הימנונות-לאשתר/` | HI | **ISA** the hymn of Ammī-ditāna (RA 22 170), **ISL** the Louvre hymn (AO 6035) | 60 + 198 |
| 3 | `3-תפילות-הסובל/` | SF | **MG** a man and his god (AO 4462), **IB** a sufferer to Ištar (CM 8 pl. 27, "Ištar Baghdad"), **AN** a sufferer to Anuna-Ištar (PBS 1/1 2), **MD** the prayer to Marduk (CT 44 21 and its late copies), **MM** the weeping of Mama over her temple (BM 29624 // 109164) | 68 + 92 + 156 + 205 + 55 |
| 4 | `4-הימנונות-לאל-ולמלך/` | RH | **PG** three songs to Papulegara, **HM** the bilingual hymn of Hammurabi (CT 21 40–42; the Akkadian) | 123 + 67 |
| 5 | `5-תפילות-הבוחן/` | DV | **DA** YOS 11 22, **DB** YOS 11 23 (with AO 7031, 7032) – the diviner before Šamaš and Adad | 66 + 142 |
| 6 | `6-נשיאת-יד-לאשתר/` | UI | the šuʾilas to Ištar: **SI1–SI5, SI8, SI10–SI13, SI23, SI31** | 501 |
| 7 | `7-נשיאת-יד-לאלים/` | UG | the šuʾilas to Anu **SN1**, Enlil **SL1a, SL1b**, Ea **SE1a, SE2**, Damkina **SD1**, Bēlet-ilī **SB1, SB2**, Gula **SG1a, SG1b**, Adad **SA1a, SA1b, SA2, SA4**, Šamaš **SS1–SS3, SS5, SS6**, the stars **SK1, SK5** | 643 |
| 8 | `8-ההימנונות-לגולה/` | GU | **BG** Bullussa-rabi's hymn, **SYG** the syncretistic hymn | 200 + 179 |
| 9 | `9-התפילות-הגדולות/` | GP | **GPN** the Great Prayer to Nabû, **GPI** the Great Prayer to Ištar | 153 + 133 |
| 10 | `10-ההימנונות-התאולוגיים/` | TH | **NS** Ninurta as Savior, **NM** the hymn of Ninurta's limbs, **SYI** the syncretistic hymn to Ištar, **ESM** *Eriš šummi* (the names of Marduk), **QN** the Queen of Nippur | 55 + 68 + 36 + 88 + 173 |
| 11 | `11-רוממות-בבל/` | EL | **EB** the Elevation of Babylon | 145 |

Projects 6–11: 43 texts, 2,374 entries; the corpus: 4,023.

Projects 1–5: 1,649 entries. The plan's 1,928 "lines" counted every duplicate manuscript line; here a duplicate stands inside the
entry of the main manuscript (`A: … ‖ B: …`).

**Left out (guidelines §1, very short or highly damaged):** the Hammurabi fragments **UET 1 146 // VS 24 41** (SEAL 7523):
three isolated windows of 8, 12 and 10 half-lines (about 60 Akkadian words), without beginning, end or context between
them. Its one complete sentence (the peoples "whose mountains are far, whose tongue is twisted") is quoted in HM's notes.
Broken columns of the taken texts are translated as they stand (the damage measured by script: lines with at most one
readable word are 21% of AGA, 17% of AGB and PG, 14% of HM, 12% of AN, 11% of MD, 7% of ISL and MM, 5% of MG, none
elsewhere).

**Left out of projects 6–11, by one measured rule** (`hymn_tools.py base all` prints it; the wording in each `project.md`): a text of fewer than ten lines or with
under half of its lines readable (Ištar 6, 7, 9, 30; Adad 3, Guanna, Gud, Ninlil 1, 2, 5, Išḫara 2, Ea 1b, Enlil 2, Gula 2; Dilbat 1, 41 %; Šamaš 4, 36 %); out of a taken text,
stretches of five or more lines almost wholly lost (397 lines). Near misses, kept: SI5 (60 % readable), GPI (54 %). Another 79 šuʾila chapters are listed on eBL without
lines (2026-12-23): look again before calling the genre complete.

**Recensions.** MD: the Old Babylonian tablet (CT 44 21, witness *a*) is broken; the text is carried by the first-millennium
copies (witness *b*, edited by Oshima 2011). An entry is numbered by *b*; what only the OB tablet has is its own entry
(`aii7'`…). eBL lists the text (L/3/1, "Prayer to Marduk 1") but has published no lines yet (checked 2026-12-22).

**Status of projects 6–11 (2026-12-23):** first draft, whole; every line read by one of four independent reviewers (203 lines changed, 1,535 lines read blind first: `## Review 1`–`4`).
Not reviewed by the user yet.

**Status of projects 1–5 (2026-12-22):** first draft, whole; every text read by an independent reviewer (153 lines changed: the `## Review` sections of
the `project.md` files). Not reviewed by the user yet. YOS 11 23 awaits a comparison with Starr 1983.

**Order of reading:** 2 (Ammī-ditāna's hymn is the easiest door), 1, 3, 4, 5; then 6 (SI2, the great šuʾila), 7 (SS1, SA1a), 8 (BG), 10 (NS, ESM), 11, 9 (the hardest).
Tool: `hymn_tools.py` (`verify`, `build`, `base`, `data`, `prec`, `lexmap`, `formulas`, `notes`, `selftest`). Renderings: `renderings.md` (§7: projects 6–11).
