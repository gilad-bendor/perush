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
the tablets' (IM.77046 carries BM5, 7–9, 13 and 14 in this order; BM6 and 10–12 stand between them by K.19957, K.7664 and the line numbers of the series); BM1–BM4 follow one another by the instruction at the end of each (1.16, 2.72, 3.18) and on Sm.1956 (BM1, BM2); what stood between BM4 and BM5, and where BM15 stood, is not certain.

| Text | Lines | What | Main tablets |
|---|---|---|---|
| BM1 | 16 | the watches of the night, Lugalgirra | Sm.172, BM.36755 |
| BM2 | 73 | "Lugalgirra, firmly founded" | K.2407, K.11198, K.10403 |
| BM3 | 18 | the standards | K.19957, K.2447 |
| BM4 | 11 | the lifted arms | |
| BM5 | 19 | the seven sages, the four of human birth | IM.77046, 1882,0522.559, VAT.13839 |
| BM6 | 12 | the seven days | BM.38847, K.19957 |
| BM7 | 12 | the seven of tamarisk | |
| BM8 | 8 | the seven standards of gypsum | |
| BM9 | 16 | clay figures | |
| BM10 | 6 | dogs | |
| BM11 | 12 | the goat | |
| BM12 | 14 | the watch of day and night | |
| BM13 | 18 | Nuska in the night | K.7664 |
| BM14 | 27 | the evil one is sent down to the land of the dead | |
| BM15 | 35 | a ritual tablet | Sm.2004 |

**Tablets:** Nineveh and Aššur (Neo-Assyrian), Babylon, Sippar and Uruk (Neo-Babylonian; IM.77046, the largest, from Uruk, is catalogued as Persian). Sources: `../../sources/eBL-fragmentarium/Bit-meseri/`
(git-ignored; `rites_base.py fetch`). **Modern translations on disk:** almost none (`data/BM--modern.txt` of `incant_tools.py data BM`): the reading is ours.

## Progress
- 2026-12-25: the last reading, of the Hebrew alone (`review-last-reading.md`).
- 2026-12-25: independent review 1 (blind for all 297 lines): 34 lines changed, `review-BM.md`.
- 2026-12-25: BM1–BM15 drafted (297), three readings, head and intro (translator 1).
- 2026-12-25: composite, tool, renderings §13, brief, skeleton (coordinator); drafted (translator 1, two parts); reviewer 1, blind first: 34 of 297 lines (27 / 0 / 7, `review-BM.md`); the last reader of the Hebrew: 22 lines, 17 footnotes (`review-last-reading.md`).

## Decisions

### Part 1 (BM1–BM2), 2026-12-25
- The modern file was not opened: it covers BM5, 7–9, 13, 14 only. BM1–BM2 rest on our own reading.
- *šasû*: "I called" `צעק`, stative of the one invoked `קרוא` (1.4, 1.6): a split by sense. *idû* is present: `יודע`.
- *lū ša* + place, movement, voice (2.34–45) is singular, `בין אשר …`; the attackers of 2.24–31 are plural (the suffixes *-šunūti*, *-šunu*).
- 2.54–2.60: the subject follows its verb, as K.9424 divides the lines (Ningirima draws the flour, Šulšagana holds the back of the house, Ninagal walks before the exorcist; reviewer 1).
- 2.25 *arki bīti* read as a noun (three parallel clauses, 25–26); 1.14 *ūtakkiš* read as Dt because *ayyābu* is nominative; 1.15 KEŠ₂-*su* read *rikissu*.

### Part 2 (BM3–BM15), 2026-12-25
- The modern file (eBL's English of IM.77046) was compared with BM5, 9, 13, 14 after our Hebrew was on disk. **BM7 and BM8: a too wide search printed its English (to line 114 of the file) before our lines were saved**; the lines were already worked out, but they are not blind. The opening of BM13 (its first lines) was seen in the same way.
- 5.17: *bēl uzni rapašti* `אדון האוזן הרחבה`, with the Sumerian, against eBL (reviewer 1: the case endings of IM.77046 decide nothing, cf. 5.2). Agreed independently: 14.21 "bring him down". Against eBL: 9.1–4 first person (*ēpuš*, not *īpuš*); 14.7 "mounted", not "grabbed"; 14.9 "rest", not "sighs"; UN.GAL `מלכה`.
- MIN / {d}MIN in the Akkadian is a ditto for the Sumerian name: the name is written out, unbracketed when the ditto stands.
- 14.1 *aṭbuḫ-kunūši* `טבחתי לכם`: "you" is the helpers who are armed in 14.7–10, not the evil ones (reviewer 1).
- 5.12 leaves the subject open, as the Akkadian does. 8.5 too.

## Proposals

### Part 1 (BM1–BM2)
**Fixed strings for the whole key (byte for byte):**
- GIM *an-nam* ŠID-*u₂*, *ana* IGI X … *ki-a-am* ŠID-*nu*: `כאשר מנית את זה, לפני X … כך תמנה:`; with the first *ana* IGI before the verb: `כאשר מנית את זה לפני X, / לפני Y כך תמנה:` (*tamnû* past, *tamannu* future).
- `פלוני בן פלוני, / שֶׁאֵלוֹ פלוני וְאֵלָתוֹ פלונית`; *ina* SAG of a person or a bed `אצל ראש`, of the wall `בראש הקיר`; *eṣru* `מצויר`.
- `את X אתה יודע, ואני אינני יודע`; `כל רע אשר בגוף הבית הזה יֶשְׁנוֹ`; `בין X, בין Y`, `בין אשר …`; `רוח־מגן של חסד, אֵלַת־מגן של חסד`; `באמירתך הנשגבת, אשר לא תוּמַר, ובהֵן הנאמן שלך, אשר לא יוחלף`.
- For the later texts: *ša ina X izzazzu* `אשר ב/לX עומד`; *ulziz* `העמדתי`; MIN "ditto" for a name: the name itself; *urigallu ša gaṣṣi* `האוּרִיגַלּוּ של גיר`.

**Lemma → Hebrew:** *ṭarādu* `הבריח`, *akāšu* D `גירש`, *sakāpu* `הדף`, *kašādu* D `הֵנִיס`, *duppuru* `הסתלק`, *nasāḫu* `נסח`; *qerû* `הזמין`; *bābu* `פתח`, *abullu* `שער`, *nērebu* `מבוא`; *puzru* `סתר`, *šaḫātu* `פינה`, *ḫurru* `חור`, *nigiṣṣu* `סדק`, *musâtu* `מקום הרחיצה`, *uršu* `חדר המשכב`, *arkatu* / *arku* `אחורי הבית`; *zumru* `גוף`; *šubtu* `מושב`; *manzāzu* `מעמד`; *ekkēmu* `חוטף`, *šagāšu* `רצח`, *ḫabbilu* `מְחַבֵּל` ★; *purussû parāsu* `הכרעה, הכריע` (the hymns; since 2026-12-26 Maqlû too); *mūdû* `יודע`, *mār ummâni* `בן האומנים`; *kamûtu* `לכודים`; *guzalû* `נושא הכס`; *idugallu* `השוער הגדול`; *telītu* `המיומנת`; *šagapūrtu* `הַגֵּאָה`.
The voices: *lebû* `יילל?`, *nabāzu* `פעה`, *nagāgu* `נהק`, *nabāḫu* `נבח`, *nazāzu* `חרחר` (so *naḫāru* keeps `נחר` for MA.43'); *i-ša₂-an-na-a* of the ox unidentified.

**Names:** `אַלְמוּ`, `אַלַּמוּ`, `אַדְחַל־אַנְכִּי`, `אַדְחַל־כּוּגָה`, `אֶנְסִימַח`, `אוּרְגוּלּוּ` (Maqlû), stars `זַפּוּ`, `העול`, `שִׁתַּדַּרוּ` (Maqlû).

**Changes to renderings §13:**
- *ṭī-du-ma anāku lā īdû*: the past of the draft → present (*idû* has a preterite form with a present sense).
- *nigkalagû* `תוף־הארד` → `נִיגְכַּלַגּוּ`, transcribed with a footnote: URUDU is copper (`נחושת`), and nothing on the tablets says "drum".
- *sarāqu*, *sirqu* of flour `זרק`, `זריקה` (Maqlû) → `זרה`, `זרייה`: `זורק לכם זריקה` reads "throws you an injection". Both verbs of 2.48 are statives: `זרויה לכם זרייה, סולת מנוסכת לכם` (reviewer 1).

**Gate bugs** (the plain word stands in the line): `צֶלֶם` needs the licence `NU\b|\bnu\b` (1.15, 1.16, and later NU-MEŠ); `מלאכה` needs `KIN` (2.9); `משפט` needs `šip-ṭ` (2.13; 13.3); `מגן` needs `LAMA₃|LAMMA|ALAD` (2.69). "Words vocalized" stops 2.16, a line of names only.

**Composite against the tablets:** 1.12 `[{d}lugal-gir₃-ra]` is not wholly lost (Sm.1956 4' `{d}lu[gal`); 1.16 `nu` is the logogram NU; 2.40 Sm.648 has *u* before *nigiṣṣi*; 2.9 stands on no preserved sign at all.

### Part 2 (BM3–BM15)
**Fixed strings:** `אשר לימין / לשמאל / לפניו / מאחוריו … עומד`; `המשיב לאחור את חזה …`; `כאשר מנית את זה, לפני …`; `לבל ישובו, לבל ייגשו`; `בנפש DN, … השבעתי אתכם`; `צורות השמים והארץ`; `אצל ראש החולה / הערש`; Sumerian *an-gin₇ he₂-en-ku₃-ga …* `כשמים יִטְהַר, / כארץ יִזַּךְ, / כְּלֵב השמים יִזְהַר,` (as the Founding of Eridu) and *eme-hul-gal₂ bar-še₃ he₂-em-ta-gub* `הלשון הרעה הצידה תעמוד` (it returns at the end of MA).

**Lemma → Hebrew:** *māḫiru* `יריב`; *tubqu* `זווית`; *miḫirtu* `מול`; *ṣulūlu* `צל`; *tanēḫtu* `מנוחה`; *tuduqqû* `תּוּדוּקּוּ` (Maqlû); *šiāmu šīmta* `גזר גורל` (hymns); *zaqāpu* `זקף`; *ṣubātu* `שמלה`; *lawû* `הקיף`; *purādu* `קרפיון`; *ušallu* `אחו`; *išippu* `כוהן־הטיהור`; *banû* N `נבנה`, D `ייפה`; *kummu* `חדר`; *eršu* "wise" `נבון` (*apkallu* `חכם`); *šagšu* `נרצח`; *uqqû* `מרוח`; *kappu* `כנף`; *urīṣu* `תיש`; *ūmakkal* `יום אחד`; *aḫennâ* `כל אחד לבדו`; *lêmu* `בלע`; *emēdu* G `נצמד`; *tarû* Gtn `יַנְחוּ ויַנְחוּ`; *šāt urri* `שעת השחר`; *ginâ* `של קבע`; *tillû* `אבזרים`; *agubbû* `אגן מי הטהרה`; *dikmennu* `אפר`; *kutimmu* `צורף`; *gugallû* `עור השור הגדול`; *timbuttu* `נֵבֶל`; *pīt pî* `פתיחת הפה`; UN.GAL *šarratu* `מלכה`; *kurnugi* `כּוּרְנוּגִי`.

**Splits by sense:** *riksu* `קשר` (of a figure, of the house) / `מערכה` (the offering set up, BM15; Maqlû's split); *damqu* `של חסד` (the good spirits) / `נאה` (a day); *lētu* of a room `צד` (the tablet: "cheek"); *šēdu* `רוח־מגן` / `שֵׁדוּ` (13.4, and 13.10, where the same word guards); *rabû* "to sink" D `כיבה` (a torch) / `מחה` (figures wiped off); `השקיע` reads "invested" (reviewer 1).

**Changes to §13:** `כלי מי הטוהר` (draft) → `אגן מי הטהרה` (Maqlû and Enūma eliš have `אגן`). *mašḫuldubbû*: MAŠ₂ is *urīṣu* `תיש` here, so the notes of BM2.58 say `תיש`.

**Gate bugs** (the plain word stands): `טיט` needs `\bIM\b|IM\.GI₆` (5.18); `קודש` catches `מקודש` (5.19, *quddušu*); `תחנון` needs `tes₂-li` (6.9); `טוב` needs `DUG₃` and Sumerian `sag₉` (7.1, 12.7); `מגן`, `חסד` need Sumerian `udug sig₅` (12.4).

**Composite against the tablets:** 10.5 `HI ID lu-u₂` is one word, *hi-iṭ-lu-u₂* (K.19957 `[hi-it-lu`); 15.8 `TUL₂.LA₂` is syllabic *tul-la₂* = *tullal* (15.18 `tul₂-lal`); 15.27 `x-ME-MEŠ … BU-SU-tu` is, by 6.12, ABGAL-MEŠ … *kamsūtu*; 14.24 joins BM.45623's *-ku-nu lud-lul* to IM.77046, which has *-ka lid-lul*. The lemmas of our base are machine proposals: 14.17 *šeʾû* (not *ṭêmu*), 15.13 *šīpātu* (not *sissiktu*), 7.10 and 13.17 *rabû* "sink" (not *rabāṣu*), 7.9 *nâḫu* (not *nehû*), {d}MIN is not Nammu.

## Key findings

### Part 1 (BM1–BM2)
- The house is a body and a person: it has a *zumru* (2.49, 61, 63), a counsel and a mind that are altered (2.25–26), and it is the party in the lawsuit (2.18).
- The exorcist says that he does not know who the attackers are; the god does (2.28–31). The lists of names, places and voices follow from that.
- Evil has a seat in the house and is carried off with it (2.49); the gods then sit down themselves, in the bedroom, the window, the doorway, on the threshold (2.50–53).

### Part 2 (BM3–BM15)
- What is made must also be released: "Ea built you, Ea released you" (7.11); at the end the figures go into the river and the drawings are wiped off with a rag and oil (14.26).
- The figures are guests: they are made beautiful, called like gods, fed bread and water, and then sent to their watch (BM9).
- The four sages of human birth: one angered Adad, one angered Ea and was struck by a fuller with his own seal, and still "Ea perfected them" (5.10–17).
- Of the seventh sage the line says only that he went up to heaven (5.7); nothing about how, why or a return.
- One word, *šēdu*, opens the list of evil ones and guards the bed (13.4, 13.10); evil has many names, and one of them is "god" (2.21, 9.5).
- The evil one is sent where the things of the living are missing: the light above, water, the street, the pasture with the herds (14.17–20).
- *kuppuru* is done on a sick man's body (13.18, with bread; 15.17): the verb of Lev 16:33, there of the sanctuary.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (BM)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| BM1.2 | [as-si at-hu-hu EN.NU.UN ša₂] qab-li-ti eq-ri KI-ša₂ DINGIR-MEŠ [ša₂ ŠA₃-ša₂] | [צעקתי, … אל נצירת] התיכונה, הזמנתי עִמָּהּ את האלים [אשר בתוכה;] | `רֹאשׁ הָאַשְׁמֹרֶת הַתִּיכוֹנָה` (שופטים ז:יט) | equivalent | אותה חלוקה של הלילה, ואותו שם לחלק האמצעי. |
| BM2.21 | lu-u₂ GAL₅.LA₂ lem-nu lu-u₂ DINGIR lem-nu lu-u₂ MAŠKIM lem-nu | בין גַּלּוּ רע, בין אֵל רע, בין רובץ רע, | `לַפֶּתַח חַטָּאת רֹבֵץ` (בראשית ד:ז) | cognate | *rābiṣu* הוא שם של שד ברשימה הזאת, ובשורה 40 בא גם הפועל שלו. |
| BM2.26 | ṭe₃-em E₂ nu-uk-ku-ru ŠA₃ ina-as-sa-hu ELLAG₂-MEŠ uš-te-me-du | דעת הבית מומרת, לב הם נוֹסְחִים, כליות הם *מצמידים*, | `בֹּחֵן כְּלָיוֹת וָלֵב` (ירמיהו יא:כ) | cognate | אותם שני איברים יחד; שם הם נבחנים; כאן הלב נעקר, ומה שנעשה לכליות אינו ברור. |
| BM2.32 | ina u₄-mi an-ni-i {tug₂}SIG₂-ka aṣ-bat | ביום הזה בכנף בגדך אחזתי, | `וְהֶחֱזִיקוּ בִּכְנַף אִישׁ יְהוּדִי` (זכריה ח:כג) | equivalent | אותה מחווה של מי שמבקש להצטרף אל בעל הבגד. מוטיב משותף. |
| BM2.43 | lu-u ša₂ GIM UR.GI₇ i-nab-bu-hu | בין אשר ככלב נובח, | `כְּלָבִים אִלְּמִים לֹא יוּכְלוּ לִנְבֹּחַ` (ישעיהו נו:י) | cognate | אותו פועל עם אותו בעל חיים. |
| BM5.7 | u₃-tu-abzu lu₂ an-še₃ ba-an-e₁₁-de₃ ‖ MIN ša₂ ana AN-e i-lu-u₂ | אוּתוּאַבְּזוּ, אשר אל השמים עלה, | `וַיַּעַל אֵלִיָּהוּ בַּסְעָרָה הַשָּׁמָיִם` (מלכים ב ב:יא) | equivalent | אדם העולה אל השמים. מוטיב משותף; כאן נאמר רק שעלה, לא איך ולא אם נשאר שם. |
| BM5.12 | mu 3 kam im-šeg₃ u₂-šim kur-ta nu-un-ĝal₂-la ‖ 3 MU-MEŠ zu-un-nu u ur-qi₂-tu₄ ina ma-a-tu₄ la u₂-šab-šu-u₂ | ושלוש שנים גשם וירק בארץ לא הביא לכלל הוויה; | `אִם יִהְיֶה הַשָּׁנִים הָאֵלֶּה טַל וּמָטָר כִּי אִם לְפִי דְבָרִי` (מלכים א יז:א) | equivalent | גם שם אדם אחד, ושנים בלי גשם. שם הבצורת באה בדברו, כאן מזעמו של האל. מוטיב משותף. |
| BM13.18 | DU₁₁.GA-ma {lu₂}GIG ina NINDA ZI₃ ŠE.MUŠ₅ DU₃.A.BI tu-kap-par [...] | תאמר, ואת החולה בלחם של קמח שִׁיגוּשׁוּ, את כולו, תְּכַפֵּר […] | `וְכִפֶּר אֶת מִקְדַּשׁ הַקֹּדֶשׁ` (ויקרא טז:לג) | cognate | אותו שורש; שם נושא הפעולה הוא מקום, כאן גופו של אדם, והאמצעי הוא לחם. |
