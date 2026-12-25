# Project 3: Bīt mēseri, "the house of enclosure" (Round 14 run 5, 2026-12-25; key BM)

An exorcist's night rite that surrounds a sick man's house and bed with figures (sages of wood and clay, gods at the gate, dogs, a goat) and speaks to each of them.
Candidate akkad-05 (`../../curation-surveys/program-2026-11/region--akkad.md`), run AK7. The renderings: `../renderings.md` §13.

## Base text: our composite
**eBL withdrew its edition** (`Mag/4/1`) between 2026-11-02, when it showed 727 lines in three chapters, and 2026-12-25 (`chapters: []`, every chapter address 404). The single tablets are still public in its
Fragmentarium, so `composite.tsv` (label, text, tablets with their lines, the line of the series where a tablet or an old edition gives it) is **ours**, made by hand from them. The rules stand in `../rites_base.py`:
1. a line's wording is the best preserved tablet's; a word it lost comes from another tablet of the same line;
2. a word stands in `[ ]` only when no named tablet keeps at least a third of its signs; what stands there is the restoration of eBL's transliterations; `[...]` is a loss nobody fills;
3. a bilingual line is one entry, `Sumerian ‖ Akkadian`;
4. a text is taken when at least half its lines are readable (`rites_base.py measure`).
`rites_base.py check`: every unbracketed word stands on a named tablet (0 problems). Labels `BM<text>.<line>` are ours; the literature's numbering (tablet and line of the series) stands beside the line in the translator's data.

**What is missing:** eBL's Figurines text and most of Ritual Tablet A (only Sm.2004, = BM15, is public), and the incantations of which less than half is readable. The order of the texts inside the series is
the tablets' (IM.77046 carries BM5–BM14 one after another); where BM1, BM3 and BM15 stood is not certain.

| Text | Lines | What | Main tablets |
|---|---|---|---|
| BM1 | 16 | the watches of the night, Lugalgirra | Sm.172, BM.36755 |
| BM2 | 73 | "Lugalgirra, firmly founded" | K.2407, K.11198, K.10403 |
| BM3 | 18 | the standards | K.19957, K.2447 |
| BM4 | 11 | the lifted arms | |
| BM5 | 19 | the seven sages, the four of human birth | IM.77046, 1882,0522.559, VAT.13839 |
| BM6 | 12 | the seven days | IM.77046 |
| BM7 | 12 | the seven of tamarisk | |
| BM8 | 8 | the seven standards of gypsum | |
| BM9 | 16 | clay figures | |
| BM10 | 6 | dogs | |
| BM11 | 12 | the goat | |
| BM12 | 14 | the watch of day and night | |
| BM13 | 18 | Nuska in the night | K.7664 |
| BM14 | 27 | the slaughter of the evil | |
| BM15 | 35 | a ritual tablet | Sm.2004 |

**Tablets:** Nineveh and Aššur (Neo-Assyrian), Babylon, Sippar and Uruk (Neo-Babylonian; IM.77046, the largest, from Uruk, is catalogued as Persian). Sources: `../../sources/eBL-fragmentarium/Bit-meseri/`
(git-ignored; `rites_base.py fetch`). **Modern translations on disk:** almost none (`data/BM--modern.txt` of `incant_tools.py data BM`): the reading is ours.

## Progress
- 2026-12-25: composite, tool, renderings §13, brief, skeleton (coordinator).

## Decisions

### Part 1 (BM1–BM2), 2026-12-25
- The modern file was not opened: it covers BM5, 7–9, 13, 14 only. BM1–BM2 rest on our own reading.
- *šasû*: "I called" `צעק`, stative of the one invoked `קרוא` (1.4, 1.6): a split by sense. *idû* is present: `יודע`.
- *lū ša* + place, movement, voice (2.34–45) is singular, `בין אשר …`; the attackers of 2.24–31 are plural (the suffixes *-šunūti*, *-šunu*).
- 2.25 *arki bīti* read as a noun (three parallel clauses, 25–26); 1.14 *ūtakkiš* read as Dt because *ayyābu* is nominative; 1.15 KEŠ₂-*su* read *rikissu*.

## Proposals

### Part 1 (BM1–BM2)
**Fixed strings for the whole key (byte for byte):**
- GIM *an-nam* ŠID-*u₂*, *ana* IGI X … *ki-a-am* ŠID-*nu*: `כאשר מנית את זה, לפני X … כך תמנה:`; with the first *ana* IGI before the verb: `כאשר מנית את זה לפני X, / לפני Y כך תמנה:` (*tamnû* past, *tamannu* future).
- `פלוני בן פלוני, / שֶׁאֵלוֹ פלוני וְאֵלָתוֹ פלונית`; *ina* SAG of a person or a bed `אצל ראש`, of the wall `בראש הקיר`; *eṣru* `מצויר`.
- `את X אתה יודע, ואני אינני יודע`; `כל רע אשר בגוף הבית הזה ישנו`; `בין X, בין Y`, `בין אשר …`; `רוח־מגן של חסד, אֵלַת־מגן של חסד`; `באמירתך הנשגבת, אשר לא תומר, ובהֵן הנאמן שלך, אשר לא יוחלף`.
- For the later texts: *ša ina X izzazzu* `אשר ב/לX עומד`; *ulziz* `העמדתי`; MIN "ditto" for a name: the name itself; *urigallu ša gaṣṣi* `האוּרִיגַלּוּ של גיר`.

**Lemma → Hebrew:** *ṭarādu* `הבריח`, *akāšu* D `גירש`, *sakāpu* `הדף`, *kašādu* D `הֵנִיס`, *duppuru* `הסתלק`, *nasāḫu* `נסח`; *qerû* `הזמין`; *bābu* `פתח`, *abullu* `שער`, *nērebu* `מבוא`; *puzru* `סתר`, *šaḫātu* `פינה`, *ḫurru* `חור`, *nigiṣṣu* `סדק`, *musâtu* `מקום הרחיצה`, *uršu* `חדר המשכב`, *arkatu* / *arku* `אחורי הבית`; *zumru* `גוף`; *šubtu* `מושב`; *manzāzu* `מעמד`; *ekkēmu* `חוטף`, *šagāšu* `רצח`, *ḫabbilu* `מְחַבֵּל` ★; *purussû parāsu* `גזרה, גזר` (Maqlû; the hymns have `הכריע הכרעה`); *mūdû* `יודע`, *mār ummâni* `בן האומנים`; *kamûtu* `לכודים`; *guzalû* `נושא הכס`; *idugallu* `השוער הגדול`; *telītu* `המיומנת`; *šagapūrtu* `הַגֵּאָה`.
The voices: *lebû* `יילל?`, *nabāzu* `פעה`, *nagāgu* `נהק`, *nabāḫu* `נבח`, *nazāzu* `חרחר` (so *naḫāru* keeps `נחר` for MA.43'); *i-ša₂-an-na-a* of the ox unidentified.

**Names:** `אַלְמוּ`, `אַלַּמוּ`, `אַדְחַל־אַנְכִּי`, `אַדְחַל־כּוּגָה`, `אֶנְסִימַח`, `אוּרְגוּלּוּ` (Maqlû), stars `זַפּוּ`, `העול`, `שִׁתַּדַּרוּ` (Maqlû).

**Changes to renderings §13:**
- *ṭī-du-ma anāku lā īdû*: the past of the draft → present (*idû* has a preterite form with a present sense).
- *nigkalagû* `תוף־הארד` → `נִיגְכַּלַגּוּ`, transcribed with a footnote: URUDU is copper (`נחושת`), and nothing on the tablets says "drum".
- *sarāqu*, *sirqu* of flour `זרק`, `זריקה` (Maqlû) → `זרה`, `זרייה`: `זורק לכם זריקה` reads "throws you an injection".

**Gate bugs** (the plain word stands in the line): `צֶלֶם` needs the licence `NU\b|\bnu\b` (1.15, 1.16, and later NU-MEŠ); `מלאכה` needs `KIN` (2.9); `משפט` needs `šip-ṭ` (2.13; 13.3); `מגן` needs `LAMA₃|LAMMA|ALAD` (2.69). "Words vocalized" stops 2.16, a line of names only.

**Composite against the tablets:** 1.12 `[{d}lugal-gir₃-ra]` is not wholly lost (Sm.1956 4' `{d}lu[gal`); 1.16 `nu` is the logogram NU; 2.40 Sm.648 has *u* before *nigiṣṣi*; 2.9 stands on no preserved sign at all.

## Key findings

### Part 1 (BM1–BM2)
- The house is a body and a person: it has a *zumru* (2.49, 61, 63), a counsel and a mind that are altered (2.25–26), and it is the party in the lawsuit (2.18).
- The exorcist says that he does not know who the attackers are; the god does (2.28–31). The lists of names, places and voices follow from that.
- Evil has a seat in the house and is carried off with it (2.49); the gods then sit down themselves, in the bedroom, the window, the doorway, on the threshold (2.50–53).

## Parallels index
