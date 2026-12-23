# Round 12, run 5 (AK3): the Standard Babylonian hymns and prayers

2026-12-23, 13:54–19:10 UTC, one agent at a time, one stop (the 5-hour limit, 14:22–15:25). Corpus `הימנונות-ותפילות-אכדיים/`, projects 6–11, beside its five Old Babylonian ones.

## Done
**43 texts, 2,374 entries:**

| Project | Key | Texts | Entries | Drafted | Reviewed (lines changed) |
|---|---|---|---|---|---|
| `6-נשיאת-יד-לאשתר` | UI | 12 šuʾila prayers to Ištar | 501 | T1 | R1 (42) |
| `7-נשיאת-יד-לאלים` | UG | 21 šuʾilas: Anu, Enlil, Ea, Damkina, Bēlet-ilī, Gula, Adad, Šamaš, the stars | 643 | T2 | R2 (48) |
| `8-ההימנונות-לגולה` | GU | Bullussa-rabi's hymn (BG 200), the syncretistic hymn (SYG 179) | 379 | T3 | R3 (13) |
| `9-התפילות-הגדולות` | GP | the Great Prayers to Nabû (GPN 153) and to Ištar (GPI 133) | 286 | T4 | R3 (34) |
| `10-ההימנונות-התאולוגיים` | TH | Ninurta as Savior (NS 55), Ninurta's limbs (NM 68), the syncretistic Ištar hymn (SYI 36), *Eriš šummi* (ESM 88), the Queen of Nippur (QN 173) | 420 | T5 | R4 (37) |
| `11-רוממות-בבל` | EL | the Elevation of Babylon (EB) | 145 | T5 | R4 (29) |

**The plan's 2,768 lines.** The rest went out by one measured rule (`hymn_tools.py base all` prints it; `omitted()`): a line is readable when at least 60 % of its words, and at least two, stand outside brackets.
- *Texts left out* (fewer than ten lines, or under half of them readable): Ištar 6, 7, 9, 30; Adad 3; Guanna; Gud; Ninlil 1, 2, 5; Išḫara 2; Ea 1b; Enlil 2; Gula 2; Dilbat 1 (41 %); Šamaš 4 (36 %).
- *Stretches left out of taken texts* (five or more lines, almost wholly lost): 397 lines, listed in each `project.md`.
- *Near misses, kept:* SI5 (60 %), GPI (54 %).
- eBL lists 79 more šuʾila chapters **without lines**, so "the whole eBL corpus" of the plan means the chapters that have text today. EB has 192 lines now (134 at the survey).

**Files:** per project `annotated-<TEXT>.rtl.md`, `translation--intro.rtl.md`, `translation.rtl.md` (generated), `project.md`, a print stub in `הדפסה/`. Renderings §7. `parallels-index.md`: 896 new rows, 1,227 in all. `run-5--translator-brief.md`, `run-5--reviewer-brief.md`. Tools: `hymn_tools.py` (six keys, `base`, `formulas`), `ebl_fetch.py` (the genre `Šui`), `build_parallels_index.py`.
**Sources:** 44 eBL chapters (built-in rule, manifest); **Rozzi 2024** found again (CC BY 4.0), registered, with a recipe.

## Verification
- `hymn_tools.py verify all --strict`: 0 problems on the eleven keys; `selftest` 49 lines, 0 failures; `check_bible_quotes.py` over the corpus and its stubs: 0. `incant_tools.py verify all --strict` (run 6, which stands on `hymn_tools.py`): 0.
- **Every copy of every formula counted** (`formulas`): 31 strings, **241 copies, none deviant** (the opening 30, the rubric 28, the self-presentation 13, the eclipse 8, signs and omens 10, "I am afraid" 6, the vow of praise 9, the closing blessings 14, the refrain "no one can" 17, the names 11 …).
- **Four independent reviews: 203 of 2,374 lines changed (8.6 %).** Per reading (a line may count twice):

| | Lines | Blind | Changed | Fidelity | Consistency | Hebrew |
|---|---|---|---|---|---|---|
| R1 | 501 | 315 | 42 | 8 | 2 | 32 |
| R2 | 643 | 325 | 48 | 17 | 9 | 22 |
| R3 | 665 | 406 | 47 | 19 | 5 | 23 |
| R4 | 565 | 489 | 66 | 30 | 9 | 28 |

- **Blind:** 1,535 lines (65 %) were read from the Akkadian and written to disk before our Hebrew was opened. Limits, by the reviewers' own word: `renderings.md`, read first, holds some refrains (EB 82–85, the prayers' strings); R4 counted its changes by the kind of fault, because it saw many consistency and Hebrew faults already in its first reading. Not read blind: SI3–SI5, SI8, SI12, SI23, SI31; thirteen texts of project 7; BG 121–200, SYG, SYI, QN 1–B+26.
- **Lapses of the translators:** the English was opened in stretches longer than the brief's 40 lines for several texts, though always after the Hebrew of the stretch; three small leaks for ESM–NS and EB are named in `project.md`.
- **Not reviewed by anyone:** the lines I aligned after the reviews (21 in the Round 10 texts; SI3 6, SI8 4, SI13 x+11, NM 18, ESM 31, EB 28, GPN 184), the key findings of the index and the corpus file. Citations of manuscripts and of other corpora in the notes were only spot-checked.
- Not run: `tools/verify_all.sh` over the other corpora (the lead's finalization does); this run changed none of them.
- `sources_sync.py fetch` reports some older eBL chapters as CHANGED since our copies; none is a base of this run, and nothing was re-based.

## Key findings
**The ancient mind**
1. **A prayer is a form with a blank for the name.** The same šuʾila serves Šamaš-šumu-ukīn, Assurbanipal and Sargon II, afraid of an eclipse, a private man, Banītu-tēreš, and Aplūtu, who found red ants in his house. Fear has fixed words; only the sign changes.
2. **One verb for dream, sin and anger** (SN1): *pašāru* interprets, looses, softens. What troubles a man is a knot.
3. **The great goddess is sent to one's own god** (SB1, SG1a). The personal god is near, small and offended; she carries the message.
4. **The look straightens** (SI2 40–41): whoever sees Ištar's face, not being straight, becomes straight.
5. **One word stops suffering, and only she may say it:** *aḫulap*, `רַב!`.
6. **Neglect is a sin in a man and a mercy in a god** (GPN, GPI): the same verbs are confessed and begged for.
7. **Discipline ripens** (GPN 174–187): bitter dates that become sweet, blighted barley that yields; the punished son and the punished servant.
8. **Three ways of setting many gods beside one:** as names (ESM), as limbs (NM), as a name after a gap (SYI). No line says that all are one, and the others do not vanish.
9. **A god who helps the runner, the warrior and the scholar without bread, and not one of them prays** (NS).
10. **A goddess in the first person** (BG): a physician with a stylus, a measuring reed and a multiplication table.
11. **A city praised for its citizens** (EB): they do not shame the stranger, help the orphan, free the prisoner; they do what their god does. Its women have a stanza of their own.
12. **Neglect of the goddess told as a social life coming apart** (QN B): god, family, city, mind; and seventeen times "no one can".

**The Bible parallels** (896 rows: 440 cognate, 410 equivalent, 45 divergence, 1 absent; some rows carry two; 268 of the verses are Psalms)
- *The same words:* SS1 33 ↔ Ps 96:11, whole; SA1a 18 ↔ Ps 29:8; SI10 25–26 ↔ Exod 34:6; SI13 y+5 and BG 61 ↔ Ps 89:35; SI13 21 ↔ Prov 16:7; GPI 81 ↔ Mic 7:19; BG 108 ↔ Prov 3:6; *andurāru* in EB ↔ Lev 25:10.
- *The same thought or scene:* "I am a physician" ↔ Exod 15:26; heaven as crown, earth as sandal ↔ Isa 66:1; gifts at right and left (SI1) ↔ Prov 3:16; hands washed over a figure (SS6) ↔ Deut 21:6; `רַב` ↔ 2 Sam 24:16; the queen of heaven ↔ Jer 7:18.
- *Reversed:* his names in every cult city (ESM 63) ↔ Deut 12:5; Babylon, "entrance of the gods" ↔ Gen 11:9; NS ↔ Eccl 9:11, chance there, the god here; Ea great because all need his counsel ↔ Isa 40:14; the slaughtered beast that roars (GPN 57) ↔ Isa 53:7; *qadištu* honoured ↔ Deut 23:18.

## Decisions taken
- **The Great Prayers to Nabû and Ištar live here**, not in the wisdom corpus: they are prayers in form and use and share the šuʾilas' strings; the wisdom corpus's personal-religion renderings bind them all the same.
- Six new projects by genre and god, not one per text; codes `S<god><eBL number>` for the šuʾilas.
- *ilūtu* is `אֵלוּת`, vocalized, in the whole corpus (the Louvre hymn and the prayer to Marduk had `אלוהות`).
- The plea's strings, the epithets and the tables of names are fixed in renderings §7; the Psalms' own words (`צדק`, `ישועה`, `סלח`, `מזמור`, `תמים`) stay out of the lines.
- SI31 47–48: eBL's normalization exchanges right and left against the tablet; the tablet is translated, with a note.
- eBL is the base of GPN and GPI, Rozzi's book the arbiter of rare words: a script found no preserved line in the book that eBL lacks.
- The older texts of the corpus were aligned with the reviews (21 lines: `אַתְּ`, `עִמְּךָ`, `קְנֵה`, `הָקֵם`, `אֵלוּת` …).

## Questions for the user
None.

## Problems and skipped items
- The publisher of Rozzi 2024 refuses `curl` and `sources_sync.py` from the cloud; WebFetch works (in the recipe and the registry). On a fresh machine that one item will show as FAILED.
- eBL has no lines for "Prayer to Marduk 1" (L/3/1) or for the 79 šuʾila chapters: look again.
- About forty right words stopped at a gate without a licence; all were licensed in the tool, none written around.
- **Open lines** (each marked in its text; lists in the `project.md` files): BG 5, 131, 151, 184; GPN 92, 115, 123, 128, 164, 205, 207; GPI 80, 121, 156, 180; NS 33, 38; NM 33; QN B+25 (`*בושה*`, on which the parallel of Zeph 3:5 rests), C+22 (punish or favour); EB 51, 75, 81, 111, 124, 128, 151.
- The layout modules of the older texts whose words changed are out of date (`npm run layout-status` lists them); the new texts print by the default rule.

## Cross-corpus splits left for the lead
| Akkadian | Here | Elsewhere |
|---|---|---|
| *idātu* / *ittu* | `סימנים` / `אות` | Maqlû VII 118 `אותות, אותות` |
| *šarāḫu*, *šarḫu* | `הידר`, `הדור` (as Enūma eliš) | the Old Babylonian hymns `התפאר` |
| *šamāru* "extol" | `העריץ` | the older corpora `סלסל`, `שורר`, `שיבח` |
| *ḫegallaša* "its abundance" | `שִׁפְעָתָהּ` | Maqlû VII 77e, 136 `את שפעה`: the suffix is lost |
| *damqāti īnāki* | `עיני חסדך` (SI2 53) | MD 171 `עיניך הנאות` |
| *ḫiādu* "utter" | `הגיד` (GPN 151) | MD 129 `סקר` (read there from *ḫiāṭu*) |
| *edēdu* | `הסתער` (GPN 29, 31) | Ludlul I 19 `התחדד` |
| *šukāmu* | `אומנות הכתיבה` | Theodicy 205 `*חֶרֶט*` |
| *šerʾu* | `תלם` (BG) | Enūma eliš VII `מענה` |
| *uzzatu* | `זעם` (as *uzzu*) | the epilogue of Hammurabi `עברה` |
| *šalbābu* | `*מחוכם*` (ESM 1; as the Theodicy) | the hymns' `*הרוגש*`: by sense |
| *mêsu* | `מעך` (ESM, NM, SYI) | Nergal and Ereškigal `דרס` |

**One Hebrew for two Akkadian words, left as they are:** *apkallu* / *eršu* `חכם`; *kibsu* / *padānu* `שביל`; *lītu* / *ernittu* `ניצחון`; *alīlu* / *allallu* `אדיר`; *qiāšu* / *šarāku* `העניק`; *iššiakku* / *šakkanakku* `מושל`; *manzāzu* / *paṭīru* `מעמד`; *andullu* / *tabīnu* `סוכה`; *gērû* / *zāmânû* `יריב`; *riksu* / *kiṣru* `קשר`; *parāru* / *šaḫāḫu* `התפורר`; *padû* / *nakruṭu* `חס` (side by side at GPI 236–237); *ašarēdu* / *rēštû* `ראשון`.

## Corrected after the report (the finalization, batch A, 2026-12-23)
*andurāru* stands in EB 132 only (158 has *šubarrû*); *aḫulap* is asked of Nabû too (GPN 156), so not only of the goddess; *mêsu* `דרס` was in Erra I 177, not in Nergal and Ereškigal. The indexes have the corrected claims.
