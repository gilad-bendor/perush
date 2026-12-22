# The Akkadian hymns and prayers (`הימנונות-ותפילות-אכדיים/`)

Opened by Round 10 run 5 (AK2), 2026-12-22. The hymns and prayers of the Old Babylonian period (c. 1850–1600 BCE), the
first Semitic poetry of prayer that survives in quantity – a thousand years older than the oldest psalms. Base: **SEAL**
(Sources of Early Akkadian Literature, ed. M. P. Streck and N. Wasserman), a transliteration with a lemma for every word;
its English is rank 3. The corpus is meant to take the later Akkadian hymns and prayers too (the *šuʾila* prayers, the
Great Hymns: `translation-program.md`, akkad-03, 08, 10, 11).

| # | Project | KEY | Texts | Entries |
|---|---|---|---|---|
| 1 | `1-שירת-אגושיה/` | AG | **AGA** Agušaya A (VS 10 214), **AGB** Agušaya B (RA 15 159) – one poem in ten songs | 277 + 140 |
| 2 | `2-הימנונות-לאשתר/` | HI | **ISA** the hymn of Ammī-ditāna (RA 22 170), **ISL** the Louvre hymn (AO 6035) | 60 + 198 |
| 3 | `3-תפילות-הסובל/` | SF | **MG** a man and his god (AO 4462), **IB** a sufferer to Ištar (CM 8 pl. 27, "Ištar Baghdad"), **AN** a sufferer to Anuna-Ištar (PBS 1/1 2), **MD** the prayer to Marduk (CT 44 21 and its late copies), **MM** the weeping of Mama over her temple (BM 29624 // 109164) | 68 + 92 + 156 + 205 + 55 |
| 4 | `4-הימנונות-לאל-ולמלך/` | RH | **PG** three songs to Papulegara, **HM** the bilingual hymn of Hammurabi (CT 21 40–42; the Akkadian) | 123 + 67 |
| 5 | `5-תפילות-הבוחן/` | DV | **DA** YOS 11 22, **DB** YOS 11 23 (with AO 7031, 7032) – the diviner before Šamaš and Adad | 66 + 142 |

Total 1,649 entries. The plan's 1,928 "lines" counted every duplicate manuscript line; here a duplicate stands inside the
entry of the main manuscript (`A: … ‖ B: …`).

**Left out (guidelines §1, very short or highly damaged):** the Hammurabi fragments **UET 1 146 // VS 24 41** (SEAL 7523):
three isolated windows of 8, 12 and 10 half-lines (about 60 Akkadian words), without beginning, end or context between
them. Its one complete sentence (the peoples "whose mountains are far, whose tongue is twisted") is quoted in HM's notes.
Broken columns of the taken texts are translated as they stand (the damage measured by script: lines with at most one
readable word are 21% of AGA, 17% of AGB and PG, 14% of HM, 12% of AN, 11% of MD, 7% of ISL and MM, 5% of MG, none
elsewhere).

**Recensions.** MD: the Old Babylonian tablet (CT 44 21, witness *a*) is broken; the text is carried by the first-millennium
copies (witness *b*, edited by Oshima 2011). An entry is numbered by *b*; what only the OB tablet has is its own entry
(`aii7'`…). eBL lists the text (L/3/1, "Prayer to Marduk 1") but has published no lines yet (checked 2026-12-22).

**Status (2026-12-22):** first draft, whole; every text read by an independent reviewer (153 lines changed: the `## Review` sections of
the `project.md` files). Not reviewed by the user yet. YOS 11 23 awaits a comparison with Starr 1983.

**Order of reading:** 2 (Ammī-ditāna's hymn is the easiest door), 1, 3, 4, 5.
Tool: `hymn_tools.py` (`verify`, `build`, `data`, `prec`, `lexmap`, `notes`, `selftest`). Renderings: `renderings.md`.
