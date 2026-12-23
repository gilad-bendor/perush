# 23-ריגוודה-ספר-ה – the Rigveda, Book 5, whole (RV 5.1–5.87)

Part of the Vedic and Avestan corpus (`../corpus.md`); renderings `../renderings.md` (binding; Book 5's pre-set terms:
§5.11, its names: the §3.1 rows marked "(RV 5)" – the "(RV 7)", "(RV 2)", "(RV 3)" and "(RV 4)" rows apply here too –, its
refrains: drafts in §5.11 until the translator of the first copy fixes them, then §8); brief `../translator-brief--vedic.md`.
**Books 7, 2, 3 and 4 (`../7-ריגוודה-ספר-ז/`, `../9-ריגוודה-ספר-ב/`, `../10-ריגוודה-ספר-ג/`, `../21-ריגוודה-ספר-ד/`) are the
models**: their Hebrew for every lemma they fixed binds this book (`freq`, `lexmap`), and so do the harmonizations of
2026-11-13, 2026-11-15, 2026-12-19 and **2026-12-22** (renderings §11.22, §11.28, §11.45, §11.55; the Rigveda's reserved root
חטא, `פשע`, `סליחה`, `וידוי`, `חרון`: §7.4).

## Scope
The whole of Book 5 (the *maṇḍala* of the Atris): **87 hymns, 727 stanzas, 2,860 pādas** (VedaWeb's Zurich text). Round 11
run 1 (2026-12-22 →), candidate `iran-india-04` of `../../translation-program.md`.
- One KEY per hymn, `RV5.1` … `RV5.87`; one annotated file per hymn, `annotated-RV5.<n>.rtl.md`, with its
  `translation--intro-RV5.<n>.rtl.md`; the builder makes `translation-RV5.<n>.rtl.md` and this project's `translation.rtl.md`
  (the whole book, in order; head: `translation--head.rtl.md`). `RV5` = all of Book 5 and `RV5.1-6` = a range, in
  `verify`, `build`, `freq` and `convert`.

## Base and tools
- Base: VedaWeb, the Zurich text with its human-made morphology (CC BY 4.0), `../../sources/VedaWeb/rv_5.<nnn>--zurich.tsv`
  (made by `vedic_tools.py convert RV5` from `rv_book_05.tei`, downloaded 2026-12-22 from raw.githubusercontent.com). Line
  unit: the pāda (`1a`). **Counted before the first line:** 2,860 converted rows = the TEI's 2,860 `_zur_` lines; 87 hymns,
  727 stanzas (= the plan).
- Dictionaries: Grassmann (`gra`), Monier-Williams (`mw`). Rank 3 (after drafting): `tr` (Griffith, Grassmann, Geldner,
  Elizarenkova, Renou), and **Jamison's commentary on Book V** (from the user's Google Drive, 2026-12-22; ©, git-ignored,
  quoted briefly and only from the file): `../../sources/Jamison--Rigveda-commentary/V.1–40-9-25-26.txt` and
  `V.41–87-9-25-26.txt`. No rank-3 wording from memory.
- Lemmas written with `~` by Zurich (*dyú* ~ *div*, *rayí* ~ *rāy*, *gáv* ~ *gó*, *gír* ~ *gīr*, *sá* ~ *tá*, *áhar* ~ *áhan*,
  *pánthā* ~ *path*) show "—" in `freq`: their Hebrew is fixed (`שמים`, `עושר`, `פרה` / `שור`, `שיר`, `יום`, `דרך` – check
  `lexmap` with the short form).

## Coordinator's notes (Round 11 run 1)
- Fixed before drafting (2026-12-22): renderings §5.11 (key terms and the drafts of the refrains), the §3.1 "(RV 5)" names,
  the tool's Book 5 keys and project (`P23`).
- **The book's own repetitions** (by script, on the folded pādas): 5.6.1–10e; 5.79.1–10e; 5.55.1–9d; 5.75.1–9e; 5.9.7e =
  10.7e = 16.5e = 17.5e; the four-pāda Aśvin closing 5.42.18 = 43.17 = 76.5 = 77.5; 5.40.1–3c; 5.51.5–7d, 8–10cd; 5.72.1–3c;
  5.78.1–3c; 5.79.1–3d; 5.42.16cd–17 = 43.15cd–16; 5.57.8 = 58.8; 5.22.2 ≈ 26.7–8; 5.87.1–9b (one word). `data` shows every
  identical and similar line of the corpus with the Hebrew already given: **the later copy copies the first**.
- **The parts** (translators strictly one after another – this run's share is one agent at a time; an independent fidelity
  reviewer reads each finished part):

| Part | Hymns | Pādas | Content |
|---|---|---|---|
| 1 | 5.1–5.6 | 272 | Agni woken at dawn 5.1; **5.2 the hidden boy, the riddle, Śunaḥśepa untied**; 5.3 ("you are Varuṇa when born"); 5.4; the Āprī 5.5; 5.6 (the refrain) |
| 2 | 5.7–5.17 | 275 | Agni: short hymns of many poets; the refrain 5.9.7e |
| 3 | 5.18–5.28 | 224 | Agni: the shortest hymns, 5.27 (the patrons Tryaruṇa and Aśvamedha), 5.28 |
| 4 | 5.29–5.34 | 296 | Indra: the serpent killed, the buffaloes cooked, Namuci's head, Śuṣṇa, the chariot wheel of the sun; the patrons |
| 5 | 5.35–5.42 | 299 | Indra 5.35–39; **5.40: the bulls; the sun struck with darkness, Atri finds it**; the All-Gods 5.41–42 |
| 6 | 5.43–5.51 | 346 | the All-Gods; **5.44 the enigma, "who is awake"**; 5.45 Saramā, the Aṅgirases; 5.51 (*svastí*) |
| 7 | 5.52–5.56 | 263 | **the Marut cycle of Śyāvāśva, first half** |
| 8 | 5.57–5.64 | 280 | the Marut cycle, second half; **5.61: Śyāvāśva, the generous woman, Night the messenger**; Mitra–Varuṇa 5.62–64 |
| 9 | 5.65–5.77 | 295 | Mitra–Varuṇa 5.65–72; the Aśvins 5.73–77 (the refrain of 5.75) |
| 10 | 5.78–5.87 | 310 | **5.78 Saptavadhri in the tree and the birth charm**; Dawn 5.79–80; Savitṛ 5.81–82; **Parjanya 5.83**; the Earth 5.84; **Varuṇa 5.85**; 5.86; 5.87 |

<!-- The translators insert their sections here, above "## Parallels index". -->

## RV5.1–5.6 (part 1: Agni; the riddle of the hidden boy 5.2; the Āprī hymn 5.5; the refrain 5.6; translator 1, Round 11 run 1)

### Scope
RV 5.1–5.6, 272 pādas (48 + 49 + 48 + 44 + 33 + 50), all drafted, reviewed in three passes, built.

### Sources consulted
Zurich text and morphology (VedaWeb); Grassmann and MW per word; after drafting: `tr` (Griffith, Geldner, Renou;
Grassmann's verse and Elizarenkova only for 5.1) and Jamison's commentary V.1–V.6. Every quoted rank-3 wording was checked by script against `tr` / the file.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| 5.6.1–10e (refrain) | `רענון למשבחים הבא!` | the §5.11 draft confirmed: word order of the source, one line, no added word; **fixed string** |
| 5.6.7a = 5.10.5a; 5.2.11b = 5.29.15d | `השלהבות ההן שלך, אַגְנִי,` ; `כמו מרכבה, חכם, טוב־מלאכה, חישלתי.` | first copies for translators 2 and 4 |
| 5.2, the riddle | no name before 5.2.7 in the lines; who the mothers and the boy are only in the notes | fire in the kindling wood / the sun carried by Night (Thieme) |
| 5.2.1c *ná minát* | `את פניו, שאינם מפרים (תקנות), האנשים / לפניהם רואים` | the negation goes with the participle (Thieme, Jamison; position), so the people *do* see him; against Geldner and Renou |
| 5.2.2b *péṣī*, *máhiṣī* | `אומנת (?)`, `המלכה־הָרָאשִׁית` | Grassmann, Jamison (wet nurse < *páyas*); the reserved-word gate reads `ראשית`: licensed in the entry, always vocalized |
| 5.2.4b *ná* | "not" (`(ואת) העדר, יחד, לא מתנאה הרבה`) | Geldner, Renou, Jamison; "like a herd" (Griffith) in the note |
| 5.2.4d *páliknīr íd yuvatáyo bhavanti* | `אפורות, אכן, צעירות נעשות` | ambiguous in the source (gray → young or young → gray); the Hebrew keeps both |
| 5.2.5a *yavanta* | past `הסירו` | Zurich injunctive, Geldner, Renou; Jamison: subjunctive |
| 5.2.7a *śúnaś cic chépam* | `אף את שׁוּנַהְשֵׁפָּה הכפות מן האלף` | the Hebrew of AB 7.17.1k; *yū́pa* `עמוד הזבח`, √*śam* `טרח` |
| 5.3.1–3 | `אתה וַרוּנָה` … `אתה מִיטְרָה נהיה` | as 2.1.3–4; no "like" |
| 5.3.2c *mitrá* | `רֵעַ` (name licence), the pun with Mitra in the note | |
| 5.3.3a *marjayanta* | transitive `ממרקים (אותך)` | Jamison's new reading; 7.39.3b stays reflexive |
| 5.3.5d, 6 √*van* + a person | `יזכה נגד` | Book 2 (2.25.1a) |
| 5.3.7, 5.3.12 *ā́gas*, *énas* | `אשמה`, `עוון`; *avāci* `נאמרה` | what others bring on the poet (Jamison), not an act he owns |
| 5.4.1c, 5.2.11d √*ji* + booty | `זכה ב־` (a battle or an enemy: `ניצח`) | "win the prize"; `ננצח פרס` is not Hebrew |
| 5.4.6a *hí* + imperative | `הרי` | the ground for the next imperative (Brereton, in Jamison) |
| 5.4.10 *prajā́bhir … amr̥tatvám* | `בצאצאים, אַגְנִי, אלמוות אשיג נא!` | AB 7.13.4 says the same in prose |
| 5.5 | the Hebrew of 7.2 / 2.3 / 3.4 for every shared word; *mahī́* `הגדולה` | the third goddess: Bhāratī in the other three; Geldner and Renou print a name, Mahī |
| 5.6.10a *ajuryamur* | `הבלתי־מזדקן (?), ריסנו (?)` | haplology *ajuryáṃ yamuḥ* (Bloomfield, Geldner, Renou, Jamison) |

### Open decisions for the user
- 5.4.10a *kīrín* `מזמר` follows Grassmann and Book 7 (*kīrí*, 7.97.10); recent scholars read "poor, humble". A change would touch every *kīrí* line.
- *aratí* `סוכן` (Books 7, 2) reads oddly at 5.2.1d, where Thieme and Jamison have "spoked wheel".

### Progress log
- Drafted 5.1 → 5.6. Pass (a): 5.1.7ab (`אֶל … מתפללים`), 5.6.5d (an added pronoun removed), 5.1.8a.
  Pass (b), by script both ways: √*ji* + booty; new words checked against all Rigveda files. Pass (c): the intros of 5.1, 5.2,
  5.4, 5.6 cut back to what the lines say.
- `verify RV5.1-6 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### The text on its own terms
- The fire wakes *before* Dawn, to meet her (5.1.1); the hymn then climbs by catchwords from stanza to stanza and ends with the sun as an ornament in the sky (5.1.12).
- A god can be sucked, groomed, taxed and housed: Agni is a foal of two mothers, a race-horse rubbed with ghee, a king who gets tribute, a guest (5.1.3–10).
- A riddle may stay a riddle: 5.2 withholds the god's name for six stanzas, and one line can be read both ways (5.2.4d).
- The man bound for sacrifice is a precedent one can plead: "you freed even Śunaḥśepa; so free us" (5.2.7).
- One god bears the other gods' names, and that is his praise (5.3.1–3). The priest is the fire's father and its son (5.3.9).
- Evil speech is a thing: it can be brought, killed, and set back on its speaker (5.3.7; 5.2.6d).
- Immortality for a mortal is children (5.4.10). Rescue is a crossing by boat (5.4.9).
- The Āprī hymn calls the post "lord of the wood" and never mentions the death (5.5.10).

### Key parallels
Shared motifs of cultures that never met, never sources: the hidden child, Exod 2:2 (and the Sargon legend I.5); the bound man, Gen 22:9;
the loosened bonds, Ps 116:16; the horns, Deut 33:17; evil returned to its doer, Ps 7:17; the crossing of the waters, Isa 43:2;
offspring as survival, 2 Sam 18:18, against Gen 3:22; the gates addressed, Ps 24:7; the secret divine name, Judg 13:18; the god who eats, Ps 50:13.

### Proposals for the shared renderings
- **Refrain (F18 is free):** `isam stotrbhya a bhara` → `רענון למשבחים הבא` (5.6.1–10e).
- **Names (by hand, no row needed):** Gaviṣṭhira `גַוִישְׁתִירָה` (5.1.12c); Atri confirmed, *atrivát* `כמו אַטְרִי` (5.4.9c).
- **New words:** *puruniṣṭhá* `בולט־בין־רבים`; *mārjālyà* `הראוי־למירוק`; *bhándiṣṭha* `המזהיר ביותר`; *bhānumánt* `בעל־הזיו`; *péṣī* `אומנת (?)`;
  *máhiṣī* `המלכה־הָרָאשִׁית`; *maryaká* `הבחור הקטן`; *vás* / *vasatí* `מקום־הלינה`; *níndya* `ראוי־לגינוי`; √*nikṣ* `חורר`; *svāná* `רעש`;
  *paribā́dh* `הלוחצת־מסביב`; *svàrvant* `בעל־האור`; *tuvigrī́va* `עצום־הצוואר`; *aśatrú* `בלי אויב`; *barhíṣmant* `בעל־מצע־העשב`; *vipŕ̥kvat* `בלתי־מעורב (?)`;
  *anukthá* `חסר־האמירה`; *dvayá* `כפילות`; *saṃsthá* `מקום־היקוות`; *ájñātaketa* `שכוונתו לא ניכרת`; *tvadrík* `פונה אליך`; *pr̥tsutí* `התגרות־המאבק`;
  *sugārhapatyá* `של אדנות־בית טובה`; *mádhuhastya* `שדבש בידו`; *vayovŕ̥dh* `מגדיל־המרץ`; *raghudrú* `קל־הריצה`; *pánīyas* `מעורר־ההתפעלות יותר`;
  *āśváśvya* `שפע־הסוסים־המהירים`; √*yam* "guide a horse" `ריסן` (as Book 4).
- **Recorded splits:** √*aj* `נהג` of driving a herd (5.2.5d, 12b) / `גירש` "drive out"; √*ji* `ניצח` / `זכה ב־`; √*śās* with *ánu* `הדריך` (4.2.12a) /
  `כוון`; *marjayanta* transitive / reflexive (7.39.3b). **Recorded collisions:** √*śrī* and √*pr̥c* `ערבב`; *prá* √*as* and √*ric* `עודף`;
  *pátvan* `מעופפות` beside *pátman* `מעוף` (one root).
- **§5.11, revised row:** `המלכה־הראשית` must be written `המלכה־הָרָאשִׁית`; the `ראשית` gate could exempt it.

### Lessons for the guidelines
- Where the source line is truly ambiguous, look first for a Hebrew word order that is ambiguous too (5.2.4d), before choosing and footnoting.
- A script that vocalizes names must not take the preposition for a prefix (`ממנו` became `ממָנוּ`): exclude it.

### Review (reviewer 1)
All 272 pādas compared with the Sanskrit and the Zurich morphology; every word note checked by script against its Zurich tag (1,148 words), every rank-3
quotation against `tr` / Jamison's file (Grassmann's glosses against `gra`), and every lemma both ways against Books 7, 2, 3, 4. **17 `>` lines changed**
(11 in wording, 6 only vocalized). Where this table differs from the sections above, it replaces them.

| Line | Before → after | Why |
|---|---|---|
| 5.1.8d | `אתה עודף` → `אתה בראש` | *prá* √*as* is `היה בראש` (3.59.2a); `עודף` is √*ric*'s. The note's precedent (3.46.3b) was √*ric*; the recorded collision *prá* √*as* / √*ric* is gone |
| 5.2.2a | `איזה נער הוא זה, צעירה, אשר את –` → `איזה נער זה, צעירה, את –` | two words added without `( )` |
| 5.2.2d | `ראיתי אותו` → `ראיתי (אותו)` | added object, as 4a |
| 5.2.8b | `קדימה אמר לי` → `הכריז לי` | *prá* √*vac* `הכריז` (7.86.4c, 2.30.2b and 7 more) |
| 5.2.11d | `נזכה נא בו במים בעלי־אור` → `על ידו נזכה נא במים בעלי־האור` | the instrumental read as a second object (`על ידו`: 7.41.5b); *svàrvant* `בעל־האור` |
| 5.3.8b | `לך זבחו` → `(לך) זבחו` | the pronoun stands only in 8a |
| 5.4.7c | `קדם יחד` → `קבץ יחד` | *sám* √*i* 2 with *rayí*, as 4.53.7d (without *sám* `קידם`) |
| 5.6.1b–d | `הביתה` → `אל המשכן` | *ásta* `משכן` in Books 7, 3, 4 (7 lines; 3.53.6a, 4.16.10a the same adverbial use); heading, note and intro too |
| 5.6.7c | `במעופפות` → `בהתעופפויות` | an action noun; `מעופף` is *patatrín*'s |
| 5.1.11d, 5.4.4d, 5.5.3a; 5.5.4b; 5.5.4c; 5.6.10a | vocalized: `הוֹבֵל`; `הַזְּמָרִים`; `הֱיֵה`, `הַנָּאֶה`; `רִיסְּנוּ` | "songs", not singers; "be", not "was"; "they reined", not "we" |

- **Notes:** √*pā* 1 glossed "drink" → "protect" (5.3.3d, 5.4.6d, 8d); the Zurich tags of 5.1.7d *mr̥janti* (singular) and 5.3.8b *ayajanta* (present) are slips:
  plural, imperfect; 5.1.10d read as a nominal clause, as the Hebrew has it; 5.1.12a *médhya*: Grassmann's "weise" added; 5.2.12e; glosses of *ahám*, *ná* "like".
- **Intros:** 5.4, 5.5, 5.6 – requests were told as facts (9ab; 10c; 4d); quotations follow the new lines. 5.2: nothing in the lines or the intro solves the riddle
  (the proposed solutions are in the notes and in the footnote of 1b). 5.3: no confession, forgiveness or sin.
- **Checked and kept:** the negations of 5.2.1c, 4b; 5.2.4d; 5.3.7, 12; 5.4.1, 6, 10; every phrase 5.5 shares with 7.2, 2.3, 3.4; F18.

**For the coordinator:** (1) *kīrí* is `הדל (?)` in 7.21.8a but `מזמר` in 7.97.10c, 7.98.7c, 7.100.4c, 2.12.6b: settle it together with *kīrín* 5.4.10a. (2) *prá* √*vac*
is `נאמר` in 7.58.6a and 4.32.10a against `הכריז` elsewhere. (3) §11.57 still records the *prá* √*as* collision; add *ásta* `משכן`, *sám* √*i* 2 `קיבץ יחד`.

## RV5.7–5.17 (part 2: Agni; the reaper 5.7, the smelter 5.9, the order 5.12, the support 5.15; the refrain F19; translator 1, Round 11 run 1)

### Scope
RV 5.7–5.17, 275 pādas (41 + 28 + 30 + 30 + 24 + 24 + 18 + 18 + 20 + 21 + 21), all drafted, reviewed in three passes, built.

### Sources consulted
Zurich text and morphology; Grassmann for the rare words; after drafting: `tr` (Griffith, Geldner, Renou) and Jamison's commentary V.7–V.17.
Every quoted rank-3 wording was checked by script against `tr` / the file.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| 5.9.7e = 10.7e = 16.5e = 17.5e (refrain) | `וֶהֱיֵה לנו במאבקים לגדילה!` | the §5.11 draft, *edhi* vocalized ("be", not "was"); **fixed string** |
| 5.9.7b (= 5.23.2b) | `את העושר, (אתה) בעל־העוז, הבא!` | first copy for the next translator |
| 5.7.5b | `זיעה בדרכים הם נוסכים` | the *servants* pour out sweat as an oblation (√*hu*; Jamison); the fire does not sweat |
| 5.7.7ab | `כי הוא אכן את המדבר, את המיושב, / כמו קוצר קוצר – הבהמה,` | √*dā* "mow": a reaper and a grazing beast. **No barber and no shaving in the source**; *ā́kṣita* / *ákṣita* sandhi in the note |
| 5.7.10ab | `כך אף את הכעס, (הוא) שאין לעצור (?), / את הבהמה הניתנת־ממך, לקח לו.` | Zurich: *adhríjas* nominative, *dade* 3rd person. Not "the poet's anger": for Jamison it is the enemy's, taken from him |
| 5.7.10e *iṣáḥ* | `על הרענונים` | accusative plural (Zurich, Renou, Jamison); Geldner's name Iṣa rejected |
| 5.8.2d *jaradvíṣ* | `מביא־הזקנה (?)` | "effecting old age" (Scarlatta, Jamison); "busy in the old wood" (Oldenberg, Geldner, Renou) in the note |
| 5.8.3b *vívici* | `המבדיל` | as AB 7.6.3b, d, which quotes 5.8.3a for Agni Vivici |
| 5.9.4b *hvāryā́ṇām* | `כמו בנם של המתעקלים` | snakes (Griffith), birds (Geldner), skittish horses (Jamison, from 6.2.8): not decided; *áhi* is absent, so no `נחש` |
| 5.9.5de *dhmā́tar* | `נופח כמו נַפָּח, / הוא משחיז (את עצמו) כמו בנפיחה` | √*dham* `נפח`: the Hebrew keeps the figure |
| 5.9.7a *abhī́ náraḥ* | `אל הגברים` | Zurich accusative, Griffith; Hoffmann, Renou, Jamison: nominative with a supplied verb |
| 5.12 *r̥tá* | `סדר` in all seven places, *ánr̥ta* `אי־הסדר` | 5.12.2: four times in one stanza |
| 5.12.3c *r̥tupā́* | `שומר־העונה` | √*pā* "protect" here (all translators, Jamison), against `שותה־בעונה` in 3.20.4b, 4.34.7c |
| 5.12.6b | `ישרת את הסדר` | Zurich *sápāti*; the transmitted *sá pāti* ("he guards") in the note |
| 5.15 √*dhr̥* | `מחזיק`, `החזיקו`, *dharúṇa* `בסיס`, *dhárman* `יסוד` | the root is one, the Hebrew two; said in the note |
| 5.15.2d *ájāta* | `הלא־נולדים` | who they are is left open (gods / Jamison: fires or children to come) |
| 5.15.3a *tanvàḥ* | `הגופים` | never `הגופות` (corpses) |
| 5.16.4d *pári* √*bhū* | `סבבו, את התהילה` | Renou, as *paribhū́* 13.6b; "surpass" (Geldner, Griffith) needs a negation the line lacks |

### Open decisions for the user
- 5.17.2: whom the poet addresses as *vidharman* is unknown; `המשתרע (?)` follows 3.2.3a.
- 5.7.5cd and 5.7.8 are cruxes in every translation; the lines are marked and the notes give the alternatives.

### Progress log
- Drafted 5.7 → 5.17. Pass (a): 5.12.2c (`(לא) בעוז ולא בכפילות`: without it the line said "by force, yes"), 5.8.3c, 4c, 7c (vocatives and *sá* with the
  2nd person `אתה`), 5.12.1d. Pass (b), by script both ways: *ghr̥tápr̥ṣṭha* `בעל גב־החמאה`, *abhíṣṭi* `חסות`, *vājasā́tama* `הזוכה בפרס ביותר`
  brought to Books 7, 2, 3, 4. Pass (c): the intros of 5.7, 5.8, 5.15 and the refrain's quotations.
- `verify RV5.7-17 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### The text on its own terms
- Work is an offering: the priests' sweat is poured like ghee (5.7.5).
- Fire makes a home by destroying: it mows the waste, and is "a homestead even for Āyu" (5.7.6–7).
- Order is water behind rock: "split open the many streams of order" (5.12.2). Order holds order up (5.15.2), and one keeps order by order (5.12.3).
- Untruth has guardians and a nourishing source of its own, and they turn out to be yesterday's friends (5.12.4–5). Their words harm the speakers, with no judge.
- Agni does Indra's deeds: born, he kills the Dasyus and the dark in one verb and finds cows, waters, sun (5.14.4).
- The fire is a newborn, the ancient one, a lion ringed by priests, a mother, a thief who hides his track (5.15.3–5).
- A name is explained by an act: he is churned out as "a great might", *so* they call him "son of might" (5.11.6).
- The patrons are prayed for with the poets; the poets say plainly that they are "after goods" (5.10.3–6, 5.13.2, 5.16.5).

### Key parallels
Shared motifs of cultures that never met: the smith who blows the fire, Isa 54:16 (5.9.5d); the friend turned hostile, Ps 41:10 (5.12.5a); evil returned to its
doer, Ps 7:17 (5.12.5c); fire as a servant and messenger, Ps 104:4 (5.8.6b); light and darkness, Gen 1:4, a divergence: divided there, killed here (5.14.4b).

### Proposals for the shared renderings
- **Refrain (F19 is free):** `utaidhi prtsu no vrdhe` → `וֶהֱיֵה לנו במאבקים לגדילה!` (5.9.7e, 10.7e, 16.5e, 17.5e).
- **For the coordinator, outside my files:** AB 7.6.3c quotes RV 5.8.3a as `אותך, אַגְנִי, מפארים השבטים האנושיים`, with "ה 8.3 (?)" in its note. The reference is right; the
  Rigveda's Hebrew is now `אליך, אַגְנִי, מתפללים השבטים האנושיים,` (√*īḍ* `התפלל אל`).
- **New words:** *svéda* `זיעה`; *svájenya* `המולד־משלו (?)`; *svā́dana* `המטעים`; *ástatāti* `מקום־משכן`; √*dā* 2 `קצר`; *híriśmaśru* `זהוב־הזקן`; *suṣū́* `קלת־הלידה`;
  *ápr̥ṇant* `שאינו ממלא`; *br̥hátketu* `רם־המשואה`; *ratnadhā́tama* `מעמיד־האוצרות ביותר`; *suyáj* `טוב־הזובח`; *ghr̥taśrī́* `שתפארתו חמאה מזוקקת`; *dharṇasí* `המחזיק־מעמד`;
  *tvíṣi* `התלקחות`; *urujráyas* `רחב־השטח`; *codayánmati* `מדרבן־רעיון`; √*durgr̥bhīy* `קשה לתפיסה`; *dágdhar* `שורף`; *dhūmín* `עשן` (adj.); √*tur* `עבר על`;
  *áśvarādhas* `שמתתו סוסים`; *vibhvāsáha* `הגובר על הגדולים (?)`; *ásammr̥ṣṭa* `לא־ממורק`; *sādhuyā́* `כראוי`; √*dhūrv* `הרע`; √*r̥jūy* `נהג ביושר`; *ghr̥táprasatta* `היושב בחמאה מזוקקת`;
  *aṃhoyú* `מרחיק־המצוקה`; *saṃvát* `חבל־ארץ`; *dógha* `חליבה`; *vr̥ddháśocis* `שבערתו גדלה`; *tuviṣván* `רב־השאון`; *citráśocis* `מבהיק־הבערה`.
- **Recorded splits:** *r̥tupā́* (above); √*mī* `השמיד` (5.7.4d) / `הפר`; √*śubh* transitive `ייפה` (5.10.4b) / `התנאה`; √*rī* middle `זרם` / `הזרים`; *śāká* `תמיכה` / `תומך`.
  **Recorded collisions:** *tuviṣván* and *tuviṣvaṇás* `רב־השאון`; √*tur* and √*tr̥̄* `עבר`; √*rī* and √*sr̥* `זרם`.

### Lessons for the guidelines
- A preset "look for" can hold an image from another hymn (the barber): check the lemma before looking for the image.
- One negation over a pair ("not by X nor by Y") needs both negations in Hebrew, or the first half turns into a claim.

### Review (reviewer 2)
All 275 pādas compared with the Sanskrit and the Zurich morphology; by script: every word note against its Zurich tag (1,060 words), every rank-3 quotation
against `tr` / Jamison's file, every cross-reference against its line, and the lemmas both ways against Books 7, 2, 3, 4 and RV 5.1–5.6. **5 `>` lines changed.**
Where this table differs from the sections above, it replaces them.

| Line | Before → after | Why |
|---|---|---|
| 5.7.9d | `(ו)מחשבה` → `(ו)הבנה` | *cittá* belongs with *cítti* `הבנה` (3.2.3b, 4.2.11a); `מחשבה` is *mánas*'s |
| 5.10.4e | `ניעורה מעצמה` → `מתעוררת מעצמה` | *bódhati tmánā* as 2.25.2b, 2.32.4b; `ניעור` is √*gr̥*'s |
| 5.16.3c | `רב־השאון` → `ברב־השאון` | a locative with *yásmin*, as `באָרְיָה` in 3d; without `ב` it read as an address |
| 5.16.4d | `סבבו` → `הקיפו` | finite *pári* √*bhū* is `הקיף` (7.104.6a, 2.2.5a, 1.32.15d); `סובב` stays *paribhū́*'s |
| 5.17.5a | `עתה לנו, כי אכן,` → `כי עתה לנו, אכן,` | *hí* opens the clause; the old order was not Hebrew |

- **Notes:** √*pā* 1 glossed "drink" → "protect" (12.4c, 15.5a, 17.5d); the Zurich tag of 5.14.6a *vāvr̥dhuḥ* (dual) is a slip for the plural; 5.16.2b *bāhvóḥ* read as a
  locative; 5.17.2b: Jamison's "o (cosmic) Expanse" added; glosses of *ahám*, *ná* "like".
- **Intros:** 5.7 (the supplied "bring" is a request, not a report), 5.9, 5.13 (a remark the lines do not make removed), 5.16.
- **Checked and kept:** 5.7.5 (the servants' sweat), 7–8, 10; 5.9.4, 5, 7; 5.12.2–6; 5.14.4; 5.15.2–5; 5.17.2; F19; the vocatives with a 2nd-person verb.

**For the coordinator:** *cittá* pl. is `כוונות` in 7.59.8b ("intentions"), `הבנה` here ("insight"): a split by sense; please record it, with *pári* √*bhū* `הקיף`.

## RV5.18–5.28 (part 3: Agni, the last hymns; the riddle 5.19, the gift of a son 5.25, the donors 5.18 and 5.27, the household 5.28; translator 1, Round 11 run 1)

### Scope
RV 5.18–5.28, 224 pādas (21 + 18 + 17 + 17 + 17 + 17 + 8 + 36 + 27 + 24 + 22), all drafted, reviewed in three passes, built.

### Sources consulted
Zurich text and morphology; Grassmann for the rare words; `tr` (Griffith, Geldner, Renou) and Jamison's commentary V.18–V.28. In this part the
translations were read before the lines were written down, not after. Every quoted rank-3 wording was checked by script against `tr` / the file.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| 5.18.2a *dvitá*, *mr̥ktávāhas* | `לדְוִיטָה, שרִכְבּוֹ נפגע,` | *dvitá* a name (every translator; "the second", as Trita), the second word translated: a transparent compound set against the undamaged chariot of 3c (Jamison) |
| 5.19.1b *vavrí* | `קדימה, מן הכיסוי, כיסוי נגלה;` | a common word (4.42.1d); the poet's name Vavri is only the tradition's |
| 5.19.1a *avasthā́ḥ* | `המצבים (?)` | hapax; "states" by √*sthā*; Grassmann, Renou and Jamison each differ (note) |
| 5.19.3a *śvaitreyá* | `שְׁוַיטְרֵיָה` | a metronymic (Griffith, Geldner, Renou); Jamison: "descendant of the white one", Agni. Both in the note |
| 5.19.3c *br̥háduktha* | `בְּרִהַדוּקְתְּהָה` | a poet's name; the spelling of AB 8.23.13a |
| 5.19.4ab | `לא־אחווה, יחד עם שתי בנות־האחווה` | the line has no coupling: the "incest" of Geldner and Renou is only in the note |
| 5.19.5 | `עם אפר (?)`, `נועזים (?)`, `השלהבות (?)` | hapaxes and a triple homonym; left dark |
| 5.20.2 | `הלאה את השנאה, הלאה את המלכודת,` | with *īráyanti* (Jamison); Geldner and Renou take the stanza in opposite ways |
| 5.20.2d *anyávrata* | `בעל־תקנה־אחרת` | *vratá* `תקנה`; not "of another faith" (Griffith, Geldner) |
| 5.22.1a *viśvasāman* | `וִישְׁוַסָאמַן` | a name: a man told to sing "like Atri"; its meaning in the note |
| 5.23.1c | `אשר על כל העמים` | = 4.7.4b without its `(מושל)`: here the verb stands in the next line (`יגבר`). `verify` lists the difference |
| 5.23.4b *abhímāti sáhaḥ* | `עוז נגד התנכלות` | a loose compound (Jamison) |
| 5.25.5–6 | `אַגְנִי – (בן) רב־התהילה ביותר` … `בן נותן למגיש.` | "son" is held back to the last line, as in the source |
| 5.25.7c *máhiṣī* | `המלכה־הָרָאשִׁית` | as 5.2.2b; Geldner "buffalo cow" in the note |
| 5.27.1 | `שניים ועגלה עמם` … `שוורים` | the dual word order of the source |
| 5.27.3b *navamám* | `בתשיעית (?)` | the pun *náviṣṭha* / *navamá* is certain, the sense is not |
| 5.27.4cd | `"ייתן, להולך בפסוק אֶל זכייה, / ייתן דעת לנוהג בסדר."` | what the poet asks: to be paid for a verse, and insight |
| 5.27.4–6 *áśvamedha* | `אַשְׁוַמֵדְהָה` | a donor (*sūrí*), never the sacrifice |
| 5.28.1c *viśvávārā* | `בעלת כל המבחר` | an epithet of the ghee-ladle; **no woman is named in the lines**. The poetess Viśvavārā is the Anukramaṇī's (note and header only) |
| 5.28.3c *jāspatyá* | `אדנות־המשפחה` | from *jā́spati* `אדון־המשפחה` (7.38.6a); `אדנות־בית` is *gārhapatya*'s |

### Open decisions for the user
- 5.19: whether *śvaitreyá* is a man or the fire. The Hebrew name keeps both open only through the note.
- 5.27.3: who Trasadasyu is here (an ancestor, or a title of Tryaruṇa), and what is "ninth".

### Progress log
- Drafted 5.18 → 5.28. Pass (a): 5.20.1cd (the object *yújam* had read as an address), 5.28.2c, 5.19.1a. Pass (b), by script both ways: no lemma split left unrecorded.
  Pass (c): the intros of 5.18, 5.26, 5.27 (requests told as requests; who speaks in 5.27.4).
- `verify RV5.18-28 --strict`: no problems, one listed difference (5.23.1c, above); `build` done; `check_bible_quotes.py`: 0.

### The text on its own terms
- Poetry is paid work, said without shame: fifty horses for a joint praise (5.18.5), an ornament on the poet's neck (5.19.3), a hundred oxen that elate like soma (5.27.5).
- Not every possession is wealth: the poet wants "the wealth that even you think wealth" (5.20.1).
- The hope is to be feast-companions *of the cows* and of the heroes (5.20.4). The gods too have a tribe, and come with all of it (5.26.9).
- Every kindling repeats Manu's (5.21.1); the same fire was kindled by the ancients and by the gods (5.25.2).
- A son is given to be the one who makes his father's name heard (5.25.5).
- Rescue is width: "make it wide for us" (5.24.3); it is also a crossing by boat (5.25.9).
- The household is a well-reined team (5.28.3). Recitations are guarded in the mouth (5.18.4).
- The hidden birth is told without the god's name; the hymn ends without giving it (5.19).

### Key parallels
Shared motifs of cultures that never met: rescue as width, Ps 4:2 (5.24.3b); the son as the father's honour, Mal 1:6 (5.25.5c); rule like the sun, Ps 89:37 (5.27.6d).

### Proposals for the shared renderings
- **Names (new rows):** Dvita `דְוִיטָה` (5.18.2a), Śvaitreya `שְׁוַיטְרֵיָה` (5.19.3a), Viśvasāman `וִישְׁוַסָאמַן` (5.22.1a), Br̥haduktha `בְּרִהַדוּקְתְּהָה` (5.19.3c, as AB). The pre-set Tryaruṇa,
  Traivr̥ṣṇa and Aśvamedha are used as given.
- **New words:** *mr̥ktávāhas* `שרכבו נפגע`; *dīrghā́yuśocis* `שבערתו ארוכת־חיים`; *aśvadāvan* `נותן־הסוסים`; *niṣkágrīva* `שענק בצווארו`; *vā́jajaṭhara* `שהפרס בבטנו`; *dábha* `המרמה`;
  *súsaṃśita* `מושחז־היטב`; *śravā́yya* `הראוי־להישמע`; √*pan* caus. `עורר התפעלות`; *mandrátama* `המשמח ביותר`; *devávyacastama* `המרווח לאלים ביותר`; *cikitvínmanas* `שמחשבתו מבחינה`;
  *dámpati* sg. `בעל־הבית`; *prāsáh* `התגברות`; *varūthyà* `בעל־מגן`; *vásuśravas* `שתהילתו טובה`; *śociṣṭha* `הבוער ביותר`; *r̥ṣú* `להבה (?)`; *tuvíbrahman* `רב־נוסח`; *atū́rta* `שלא עברו עליו`;
  *śrāvayátpati* `המשמיע את (שם) אדונו`; *rocís* `זוהר`; *sahasrajít* `הזוכה באלף`; *hotravā́h* `מוביל־הנסכים`; *ánasvant* `שעגלה עמו`; *paruṣá* `מנומר`; *tryā̀śir* `משולש־העירוב`; *śatadā́van* `נותן־המאה`; *jāspatyá* `אדנות־המשפחה`.
- **First copies:** 5.20.3a = 5.26.4c `בך ככוהן־הקריאה אנו בוחרים`; 5.22.2a–d = 5.26.7a, 7c, 8a, 8b.
- **Recorded splits:** √*naś* 1 imperative without object `הַגַּע` (5.24.2b) beside `השיג`; *paruṣá* `מנומר` (oxen) beside the river Paruṣṇī.

### Lessons for the guidelines
- The Anukramaṇī makes poets' names out of words in the hymn (Vavri, Sasa, Viśvavārā, Vasūyu): in the line they stay words.

### Review (reviewer 3)
All 224 pādas compared with the Sanskrit and the Zurich morphology; by script: every word note against its Zurich tag (759 words), every rank-3 quotation
against `tr` / Jamison's file, every cross-reference against its line, and the lemmas both ways against Books 7, 2, 3, 4 and RV 5.1–5.17. **14 `>` lines changed**,
three of them (25.9b, 26.9b, 27.1a) in vocalization only. Where this table differs from the sections above, it replaces them.

| Line | Before → after | Why |
|---|---|---|
| 5.19.4d | `המרמה לאין ספור` → `המרמה של (רבים) לאין ספור` | *śáśvataḥ* is a genitive (as 4.32.13a) |
| 5.19.5c | `נועזים (?)` → `נועזות (?)` | feminine plural |
| 5.25.1c | `יעניק בן הלהבות (?)` → `בן הלהבות (?) יעניק` | "son" is the subject; the line read "grants a son" |
| 5.25.2c, 2d | `כוהן־הקריאה` → `את כוהן־הקריאה`; `(הוא) שטובו נהרה` → `את שטובו נהרה` | accusatives |
| 5.25.9b | `הוקרנו` → `הוֹקַרְנוּ` | ambiguous unvocalized |
| 5.26.2b | `רואה־האור` → `אֶל רואה־האור` | accusative with *tvā* of 2a; it read as an address |
| 5.26.9b | `ישבו` → `יֵשְׁבוּ` | an imperative, not a past |
| 5.27.1a | `הנדיב` → `הִנְדִּיב` | the verb, not the adjective |
| 5.27.2a | `מאה ועשרים` → `מאות ועשרים` | *śatā́* is plural, `מאות` in the other books; the line followed Griffith, Geldner and Renou against the form |
| 5.27.3a | `חָפֵץ ברצונך הטוב` → `משתוקק לרצונך הטוב` | √*kā* is `השתוקק` (4.16.15b, 5.3.10c) |
| 5.27.3c | `שלי, רב־הלידה,` → `שלי, של רב־הלידה,` | a genitive with *me*; it read as an address |
| 5.27.4a, 4b | `אשר לי "כך" יכריז,` → `אשר "כך" יכריז`; `לאַשְׁוַמֵדְהָה הנדבן:` → `לאַשְׁוַמֵדְהָה, הנדבן שלי:` | *me* taken as a genitive with *sūráye* |

- **Notes:** the unsourced sentence on the daily rite deleted at 5.24.1a (the intro never had it); 5.27.1b: *maghónaḥ* as the ablative of comparison; 5.27.4b: Jamison's subject
  is the human patron, not Agni; glosses of √*pā* 1 "protect", *ahám*, *ná* "like". Heading of 5.19.4: `החלב הנחשק והחלב החם`.
- **Intros:** 5.18 (whose mouth is not said), 5.19, 5.21, 5.26 (the strewing and the sitting are requests), 5.27.
- **Checked and kept:** 5.18.2–5; 5.19 (no line or intro solves it; the uncertain words are marked); 5.20.2, 20.4; 5.22.2 = 5.26.7–8; 5.24.1; 5.25.5–8; 5.27.5–6; 5.28.1–3; the new names.
- **5.23.1c against 4.7.4b: justified.** There the pāda has no verb and `(מושל)` is supplied; here the verb stands in the next line. `verify` goes on listing it, not as a problem.

**For the coordinator:** in the shared renderings, *śatā́* pl. `מאות` and √*kā* `השתוקק` also hold for Book 5; the decision rows above for 5.19.5 are out of date.

## RV5.29–5.34 (part 4: Indra; the three hundred buffaloes 5.29, the footprint and the four thousand cows 5.30, the race 5.31, the unnamed one in the dark 5.32, the donors 5.33, the god who does not flee 5.34; translator 1, Round 11 run 1)

### Scope
RV 5.29–5.34, 296 pādas (60 + 60 + 52 + 48 + 40 + 36), all drafted, reviewed in three passes, built.

### Sources consulted
Zurich text and morphology, Grassmann's dictionary. **All 296 lines were formed from the Sanskrit and saved before `tr` (Griffith, Geldner, Grassmann, Elizarenkova; no Renou here) and
Jamison's commentary V.29–V.34 were opened.** About 110 lines were then revised, most for word order, consistency with Books 7, 2, 3, 4, or plain Hebrew.
The comparison changed the sense of about eight places: 5.29.9a, 5.31.8b, 5.31.10c, 5.32.2c, 5.32.10c, 5.33.1cd, 5.33.2c, 5.34.6a. Quoted rank-3 wordings were checked by script.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| 5.29.1a *trī́ aryamā́* | `שלושה – אַרְיַמַן –` | the noun is missing in the source; left open (Geldner: Aryaman has three; Jamison: neuter plural) |
| 5.29.3c | the oblation "found the cows" | *havyám* is the subject (Griffith, Geldner); Jamison splits the line |
| 5.29.7–8 | `תאואים שלוש מאות`, `שלושה אגמים` | cooked by Agni, drunk by Indra; both are in the lines. 8a in the 2nd person (*ághas*) |
| 5.29.9a *uśánā* | `(אל) אוּשַׁנָא … נסעתם (שניכם)` | the dual is Indra and Kutsa (10.22.6; Geldner, Jamison). My first line, "you and Uśanā" (Griffith), is in the note |
| 5.29.10c *anā́s* | `חסרי־הפה` | *an-ā́s* "mouthless", with 10d "of scornful speech"; *a-nā́s* "noseless" (Griffith) in the same note; nothing added |
| 5.29.10d = 5.32.8d *duryoṇé* | `בבית (?)` | from *duroṇá*; Geldner "grave" |
| 5.30.5d *dāsápatnīs* | `את כל המים כבש, את נשות הדָּאסָה.` | as 1.32.11a |
| 5.30.8a "me" | no speaker named | Geldner: Namuci; Jamison: the present poet. Note only |
| 5.30.9a | `כי את הנשים עשה לו הדָּאסָה לכלי־נשק;` | plainly; two accusatives |
| 5.30.9c *dhéne* | `שני זרמיו (?)` | crux: voices, breasts, wives, rivers |
| 5.30.12c, 14b *r̥ṇaṃcayá* | `רִנַנְצַ'יָה` | a king's name; "collector of debts" in the note |
| 5.30.15c *gharmá* | `(כלי) החלב החם` | "of metal" shows that the vessel is meant |
| 5.31.8b *pārá* | `(אתה) המעביר (?)` | a nominative beside "you" (Geldner, Jamison); my first word was `חוף (?)` |
| 5.31.9 | no speaker named | Uśanā's speech according to Jamison: note only |
| 5.32.2c *práyuta* | `המפוזר (?)` | Jamison "spread out"; Geldner "careless" |
| 5.32.4d *śúṣṇa* | `שׁוּשְׁנָה` | the name; Jamison "the snorter" in the note |
| 5.32.10a *devī́ svádhitiḥ* | `הָאֵלָה, הגרזן` | the attested sense (2.39.7, 3.8.6); "Autonomous Power" (Geldner) in the note |
| 5.32.10c *ābhís* | `עם אלה` | instrumental plural feminine, the settlements of 10d |
| 5.33.2c *yā́ḥ* | `תיסע (?)` | a verb (Geldner, Jamison); **against Zurich's relative pronoun**, which has no antecedent. The `פירוק` keeps Zurich's analysis |
| 5.33.8–10 | `בן פּוּרוּקוּטְסָה`, `בן גִּירִיקְשִׁיט`, `בן מַרוּטָאשְׁוָה`, `בן לַקְשְׁמַנָה` | patronymics as `בן …` (as 7.19.3c); Dhvanya `דְהְוַנְיָה`, Cyavatāna `צְ'יַוַטָאנָה`, Saṃvaraṇa `סַמְוַרַנָה` |
| 5.33.9b *vidátha* | `המועצה` | a common noun (Jamison); Geldner a name |
| 5.34.4 | `(האיש) שאת אביו קטל (אִינְדְּרָה), שאת אמו, / שאת אחיו (קטל) היכול – אין הוא נמלט ממנו;` | *yásya* = the man; *śakrás* = the killer. **Indra killed the man's father, mother and brother**, does not shrink from him, and goes after his gifts. All translators agree |
| 5.34.4d *kílbiṣa* | `העוולה` | new lemma; not `עוון` (*énas*) nor `אשמה` (*ā́gas*) |
| 5.34.6a *cakramāsajá* | `מחבר־הגלגל (?)` | *ā́* √*sañj* "attach" (Jamison); "wheel-stopper" (all others) in the note |
| 5.34.8b *ávet* | `מצא (?)` | √*vid*; Zurich √*av*, Jamison √*vī* |
| 5.34.9 *ā́gniveśi*, *śátri* | `בן אַגְנִיוֵשָׁה`, `שַׁטְרִי` | a donor |

### Open decisions for the user
- 5.29.10c: "mouthless" or "noseless". The line chooses the first; the note gives both.
- 5.33.4cd: whether Indra "made" or "cut away" the Dāsa's name. The line keeps `חישל … את שמו`.

### Progress log
- Drafted 5.29 → 5.34. Pass (a): accusatives that read as addresses (5.29.4, 5.32.8), 5.34.4. Pass (b), by script: √*ji* `כבש`, √*grabh* `תפס`, √*kā* `השתוקק`, √*dr̥* `הבקיע`, *apád* `בלי רגליים` aligned.
  Pass (c): lines with the nominative `אִינְדְּרָה` between commas (it read as an address).
- `verify RV5.29-34 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### The text on its own terms
- The god has to be looked for, and is found by early risers with a pressing stone (5.30.1–3).
- The feast comes before the fight, and in its size: three hundred buffaloes, three lakes (5.29.7–8). The song too is a tool: Indra presses heaven with the meter of this very hymn (5.29.6d).
- The new-born god frightens the gods (5.30.5).
- A payment is recorded in verse, with its sum said four times and the metal pot not forgotten (5.30.12–15).
- The enemy is not named but pointed at: "even that one" (5.32.3–8). His mistake was to think himself the only one.
- Without words the god's horses stay unharnessed (5.33.3).
- A polite reproach: "I hear that you give; what then do your friends complain of?" (5.32.12).
- 5.34 says of its god a deed that it calls *kílbiṣa*, "wrong", and gives no reason for it. The lines go no further, and neither do the notes.

### Key parallels
Job 23:3 [equivalent] and Psalm 77:20 [divergence] (5.30.1–2: seeking the god; his footprints), Joshua 10:13 [divergence] (5.31.11: the sun held back), Job 13:15 [divergence] (5.34.4: a god who kills).

### Proposals for `renderings.md`
- Names: Gaurivīti `גָּאוּרִיוִיטִי`, Babhru `בַּבְּהְרוּ`, Dhvanya, Cyavatāna, Saṃvaraṇa, Śatri, Āgniveśi, the Anus `בני אַנוּ` (table).
- New: *áparīta* `שאין להקיפו`; *sukháratha* `שמרכבתו נוחה`; *sárvasena* `שכל הצבא שלו`; *amená* `חסר־אישה`; *jánivant* `בעל־בת־זוג`; *śáktīvant* `בעל־הכושר`; *dā́nucitra* `מבהיק־נטף`; *vŕ̥ṣaprabharman* `שהבאתו פר`; *katpayá* `מתנפח (?)`; *asūryá* `חסר־שמש`; *asinvá* `שאינו שבע`; *abrahmátā* `חוסר־נוסח`; *ahiśuṣma* `שסערו נחש`; *tuvimaghá* `עצום־השפע`; *ájātaśatru* `שלא נולד לו אויב` (the king's name in the Upaniṣads is another case); *mahā́vadha* `גדול־נשק־הקטל`; *sudhána* `טוב־ההון`; *viśváśardhas* `שכל הגדוד לו`; *vibhī́ṣaṇa* `מבעית`; *bhogá* of the serpent `פיתול`; √*vaś* `חפץ`.

### Lessons
- Saving one's own line first showed where a translation really adds something: in about eight places of 296 lines.
- In a Hebrew line, `אִינְדְּרָה` between two commas is heard as a vocative; a nominative goes next to its verb.

### Review (reviewer 4)
All 296 pādas compared with the Sanskrit and the Zurich morphology; by script: every word note against its Zurich tag (1,407 words), every rank-3 quotation
against `tr` / Jamison's file, every cross-reference against its line, and the lemmas both ways against Books 7, 2, 3, 4 and RV 5.1–5.28. **15 `>` lines changed.**
Where this table differs from the sections above, it replaces them.

| Line | Before → after | Why |
|---|---|---|
| 5.29.3d | `ששתה ממנה` → `ששתה ממנו` | the soma of 3b, masculine in Hebrew here; = 5.30.11c |
| 5.30.1d | `שרבים קוראים לו` → `(הוא) שרבים קוראים לו` | nominative; it read as said of the house |
| 5.30.3c | `ידע … וישמע` → `יֵדַע … וְיִשְׁמַע` | subjunctives; unvocalized they read as past |
| 5.30.8b | `את ראש הדָּאסָה נַמוּצִ'י חובץ (?)` → `חובץ (?) את ראש הדָּאסָה נַמוּצִ'י` | Indra is the churner; the old order made Namuci the subject |
| 5.30.13a | `אל הבית` → `אל המשכן` | *ásta* is `המשכן` (3.53.6a, 4.16.10a, 5.6.1) |
| 5.30.15c | `המולהט להנחה (?), אשר היה` → `אשר היה מולהט להנחה (?)` | *taptáḥ … yá ā́sīt*: "which was heated" |
| 5.31.7a | `המופלא, הנלהב` → `מופלא, נלהב` | vocatives, as in the other books |
| 5.32.5c | `טוב־השלטון` → `(אתה) טוב־השלטון` | vocative; it read as said of the enemy |
| 5.32.9b | `שאין־לעמוד־בפניו` → `(הוא) שאין־לעמוד־בפניו` | Indra, not the wealth |
| 5.33.2b, 3a | `הפר` → `פר`; `אִינְדְּרָה הנישא` → `אִינְדְּרָה, נישא` | vocatives, as in the other books |
| 5.33.3c | `עלה על המרכבה` → `עמוד על המרכבה` | √*sthā*, as 5.31.1b, 3.35.4c, 3.44.1d; also the heading and the intro |
| 5.33.10c | `(אצלו,) של` → `(אל מקומו) של` | the place they come to, with 10d |
| 5.34.5b | `אף לא (עם) המשגשג` → `אף לא (כשהוא) משגשג` | *púṣyatā* belongs to *ásunvatā*: one man, not two |
| 5.34.8c | `את האחר` → `את האחד` | *anyá*, one of the two of 8a (as 2.22.2e) |

- **Notes:** 5.34.4d no longer states whose *kílbiṣa* it is as a fact of the text (Jamison: the god's deed); 5.32.8d: an inference about the mouth removed; 5.32.4a, 5.33.4c, 8d,
  5.33.10a completed. Zurich slips corrected in the word notes: 5.30.4c *didyutas* (2nd person), 5.31.8c *ayātam* (dual), and the imperfects of 5.29.10d, 5.29.11a, 5.31.10d (tagged present).
- **Headers and intros:** 5.29 (Gaurivīti is named, not said to be the poet; what 13–14 promise), 5.32, 5.34 (the header left it unclear who killed the father).
- **Checked and kept:** 5.29.4–6, 9, 10 (both analyses of *anā́s*, plainly), 13–15; 5.30.1–5, 7, 9, 12, 14; 5.31.1–3, 5, 8, 9, 11, 13; 5.32.1–4, 6–8, 10–12; 5.33.1, 2c (a verb), 4–9;
  5.34.3, 5.34.4 (Indra kills the man's father, mother and brother; the ablatives: he does not flee from the man, nor from the wrong), 5.34.6–7, 8b; the names.

**For the coordinator:** 3 judgment calls: 5.33.2c *yā́ḥ* as a verb, against Zurich; 5.34.6a *cakramāsajá* with Jamison, against all the translators; 5.34.2d *yámat* as a future.
√*sthā* with a chariot is `עלה על` in 2.12.8c and 2.23.3b, `עמד על` elsewhere: for the final consistency pass.

## RV5.35–5.42 (part 5: Indra; the bull litanies 5.36, 5.40.1–4, the bride 5.37, the twin hymns 5.38–39, the sun pierced with darkness 5.40.5–9, the All-Gods 5.41–42; translator 2, Round 11 run 1)

### Scope
RV 5.35–5.42, 299 pādas (33 + 24 + 20 + 20 + 21 + 33 + 79 + 69), all drafted, reviewed in three passes, built.

### Sources consulted
Zurich text and morphology, Grassmann's dictionary. **All 299 lines were formed from the Sanskrit and saved before `tr` (Griffith, Geldner, Grassmann, Elizarenkova; Renou for 5.41–42 only) and
Jamison's commentary V.35–V.42 were opened.** About 60 lines were then revised, a quarter of them in vocalization only. The comparison changed the sense in 13 places: 5.35.4a, 5.39.2cd, 5.39.3d, 5.39.4d,
5.41.6c–d, 5.41.7a, 5.41.7c, 5.41.10c, 5.41.12b, 5.41.14a–b, 5.41.15b, 5.42.3c, 5.42.14c. All 152 rank-3 quotations were checked by script against `tr` / Jamison's file / `gra`.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| 5.40.1–3c (refrain) | `פר, אִינְדְּרָה, עם הפרים, הורג־וְרִטְרָה ביותר!` | the §5.11 draft without the article: *vr̥ṣan* is a vocative, `פר` as in 7.31.4b, 2.17.8d, 5.33.2b; **fixed string** |
| 5.42.18 (= 43.17, 76.5, 77.5) | `עם עזרתם החדשה של האַשְׁוִינִים,` / `עם ההנהגה הטובה, מביאת־ההנאה, נתאחד נא!` / `הנה, עושר הובילו אלינו, וגם גיבורים,` / `וגם, בני־אלמוות, את כל המזלות הטובים!` | the draft **revised**: *mayobhúvā supráṇītī* are both instr. sg. fem., a second companion beside *ávasā*; *amr̥tā* is an unaccented **vocative dual** ("you two immortals"), not an adjective of *saúbhagāni*; *sám* √*gam* `התאחד עם` (10.14.8a, 7.81.2d) |
| 5.42.16cd–17 (= 43.15cd–16a) | `כל אֵל ואֵל קל־קריאה יהיה לי;` / `אל תשים אותנו האם הארץ ברצון רע!` / `ב(מקום) רחב, אֵלִים, בבלי־מעצור, נהיה נא!` | first copies; 17a in the words of 3.1.11a |
| 5.35.2 | `ארבעה … שלושה … חמישה` | the noun is missing in the source ("aids", Griffith; "peoples", Geldner); nothing added |
| 5.36.5 | `פר` eight times | *vŕ̥ṣan* alone and in compounds; *váṃsaga* (1c) is another word: `שור־בר (?)` |
| 5.36.3d *purūvásuḥ* | `(הוא) רב־הטובות` | a nominative: the singer, not the god; a name in Geldner and Griffith |
| 5.37.3 | nobody is named | the bride: Speech (the common view) or Dawn (Jamison): in the note |
| 5.37.4c *vr̥trám* | `המחסום` | said of a king's deed (name licence) |
| 5.38.3c | `שני האֵלִים` | the second god is not named (Geldner, Jamison: Varuṇa) |
| 5.39.2cd | `כזה נדע נא אותך … שאין לו גבול (?), לתת` | *tásya te … ákūpārasya*: Indra himself, not his gift |
| 5.39.3ab | `חפצת־נתינה, ראויה־להשגה … מחשבה` | *ditsú*: the mind that wants to give is what is addressed |
| 5.40.5ab ≈ 9ab | `כאשר אותך, שמש, סְוַרְבְּהָאנוּ / בחושך נקב, בן האַסוּרָה –` / `את השמש אשר, באמת, סְוַרְבְּהָאנוּ / …` | √*vyadh* `נקב`; *āsurá* `בן האַסוּרָה`. **"Eclipse" only in the notes and one footnote, as the commentators' word** |
| 5.40.5d | `ההוויות הגו (מבט)` | √*dhī*, as 7.33.5b; the translators "looked like" |
| 5.40.6 | Indra `ריסקת מטה` the wiles; Atri `מצא` the sun | two verbs, two agents. *ápavratena* goes with *támasā* (grammar, Geldner); Jamison refers it to the sun's own deed: note |
| 5.40.7 | quotation marks; `השקרן … יבלע`; `אתם השניים … (אתה) ווַרוּנָה` | the sun speaks; *drugdháḥ* is the subject; c–d: the "you" is Atri (most), Indra (Jamison): note |
| 5.40.8cd | `אַטְרִי את עין השמש בשמים שם; / … החביא הלאה` | √*guh* as in 6c: the hider's wiles are hidden |
| 5.41.1b *dé* | `למתן (?)` | the sentence is broken in the source too |
| 5.41.5b | `בבקשת העושר, לעזרה, תושם נא ההגות.` | *dhī́ḥ* is the nominative, the middle *dadhīta* has a passive sense |
| 5.41.6c–d | `(אתם) השואפים (?), משרתי־הסדר – את הפּוּרַמְדְהִיּוֹת.` | masculine nominatives = the priests; *púraṃdhīḥ* accusative (Zurich, Jamison); Griffith joins all to the wives |
| 5.41.7a *éṣe* | `אני ממהר` | a verb (Griffith, Grassmann, Geldner, Renou, Elizarenkova, Jamison; 1.186.4), **against Zurich's locative**, which holds in 5b, 8d |
| 5.41.12cd, 13cd | literal, with `(?)` | Geldner leaves dots in 12d; in 13c Jamison reads *ca ná* "and like (birds)" |
| 5.41.15a, 17de | `מונחת הזקנה`; `אף את הזקנה שלי תזלול נא האֲבַדּוֹן` | old age is a gift in 15, given up in 17; Jamison reads 17e as a fear ("otherwise"): note; not smoothed |
| 5.41.16b | `להולכי־המסלול, המַרוּטִים, באמירה־אליהם,` | see Proposals |
| 5.42.3c *hitā́ni* | `מונחות` | √*dhā* (Geldner, Renou), **against Zurich's √*hi*** |
| 5.42.5b | `מנצחי וְרִטְרָה, (מנצחי) ההון` | plural *saṃjítaḥ* kept; the others supply "slayer of" |
| 5.42.9–10 | `הסר מן השמש!`; `ריקים יעשה את חשקיו, אחרי שהזיע` | no √*śap*, so no ארר and no curse word, in the note either |
| 5.42.13cd | `תאוותן, בבטני הבת / צורות מפר` | plain; Tvaṣṭar named only in the note |
| 5.42.14c *íyarti* | `מניע … את שתי המחצות` | transitive as elsewhere (Jamison); Geldner, Renou: "moves forward" |

### Open decisions for the user
- 5.41.17e: whether the poet asks Nirr̥ti to take his old age, or fears it. The Hebrew keeps the wish of the optative.
- *kīrín* (5.40.8b) stays `מזמר`, as 5.4.10a; "humble, bare" (Geldner) in the note. It belongs to the open *kīrí* question of part 1.

### Progress log
- Drafted 5.35 → 5.42, own lines first. Pass (a): 5.35.6c, 5.39.4ab (accusatives that read as addresses), 5.38.2a, 5.42.18d. Pass (b), by script both ways: no split left unrecorded.
  Pass (c): imperatives that read as a past vocalized (`הָבִיאוּ`, `עֲשׂוּ`, `שַׁבֵּחַ`, `זְבַח`, `עִזְרוּ`), `שָׂמִים` "they set" against `שמים` "sky"; the intros of 5.36, 5.40, 5.42.
- `verify RV5.35-42 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### The text on its own terms
- A riddle can be as short as a stanza: four epithets, and only the last word says "chariot" (5.35.7).
- The poet's fear has a name, and it is poverty; the same word can be heard as "lack of thought" (5.36.3).
- The god is asked to give with both hands (5.36.4, 5.39.1), and to choose the gift by his own judgment (5.39.2).
- Saying "let us press for Indra" is itself the merit: the dawns come for the man who says it (5.37.1).
- Darkness is a weapon that pierces. The sun is lost, not dead: it is *found*, with words, by a priest, and then set in place (5.40.5–9). The sun can be afraid, and says so.
- The story is a family's title: "for others could not" (5.40.9).
- Gods and men exchange with one verb: men "bring" a thought, gods "bring" wealth (5.41.3, 5).
- How to speak to gods is asked in the middle of speaking to them (5.41.11, 16).
- Trees are the mountains' hair (5.41.11). Old age is a deposit laid down at each step (5.41.15).
- Wealth is found with those who give it away; who enjoys the song and does not pay loses his goods and the sun (5.42.8–9).

### Key parallels
Shared motifs of cultures that never met: the sun darkened, Amos 8:9, and set in the sky, Gen 1:17, both divergences (5.40.5b, 8c; the darkness in the legend of Sargon, CH.60–64); wages withheld, Jer 22:13 (5.42.9a);
deprived of the sun, Ps 58:9 (5.42.9d); none before and none after, 1 Kgs 3:12 (5.42.6d); old age secured by a deity, Isa 46:4 (5.41.15a); the thirst, Ps 42:2, a divergence: here the god thirsts (5.36.1c);
the shepherd, Ps 23:1 (5.38.5c); the wounder who heals, Job 5:18 (5.42.11a). Inside the corpus: 7.76.4c, the fathers "found the hidden light", with the verbs of 5.40.6 and 9.

### Proposals for the shared renderings
- **5.87's cry *evayā́marut*:** 5.41.16b is `הולכי־המסלול, המַרוּטִים`, because *evayā́van* is already `הולך־המסלול` (7.100.2b, 2.34.11a). For 5.87.1–9b I propose `המַרוּטִים הולכי־המסלול!` in place of the draft `נחפזים־בדרכם`.
- **Formulas:** 5.40.1–3c; 5.42.16cd, 17a, 18a–d (above) for §8; the two rows of §5.11 to be revised accordingly.
- **Names (by hand):** Śrutaratha `שְׁרוּטַרַתְהָה` (5.36.6d), Kaṇva `קַנְוָה` (5.41.4a), Āptya `אָאפְּטְיָה` (5.41.9c). Svarbhānu as pre-set.
- **New words:** *vŕ̥ṣantama* `הפר ביותר`; *vŕ̥ṣajūti* `בהמרצת־פר`; *ābhū́* `העומד־ליד`; *svákṣatra* `בעל שלטון משלו`; √*amitray* `נהג כמי שאינו בן־רעות`; *puroyā́van* `הנוסע־בראש`; *dhanvacará* `הנודד־במדבר`; *dakṣiṇít* `בימין`;
  *vŕ̥ṣaratha* `שמרכבתו פר`; *vŕ̥ṣakratu* `שרצונו פר`; *duvoyā́* `בפאר`; *góṣakhi* `שחברותיו פרות`; *satvaná* `אביר`; *mehánā* `בזרם`; *ketasáp* `המשרת את הכוונה`; *sugopā́* (of men) `בעל רועה טוב`; *ubhayāhastí* `בשתי הידיים`; *ditsú* `חפץ־נתינה`;
  *ákūpāra* `שאין לו גבול (?)`; *ákṣetravid* `שאינו יודע את השדה`; √*muh* `התבלבל`; *ápavrata* `נוגד־התקנה`; *irasyā́* `קנאה`; *éṣa* `בקשה`; *rathayúj* `רותם־המרכבה`; *poṣyā́vant* `בעל־השגשוג`; *svaítu* `ההולך מעצמו`;
  *vr̥kṣákeśa* `שעצים שערו`; *candrā́gra* `שהבהיר בראשו`; *áchokti* `אמירה־אליהם`; *práśravas* `שתהילתו בראש`; *upamātiváni* `הזוכה־בפנייה (?)`; *átūrtapanthā* `שלא עברו על דרכו`; *visarmán* `זרימה־לכל־עבר`; *sviṣú*, *sudhánvan* `טוב־חץ`, `טוב־קשת`; *udanimánt*, *abdimánt* `בעל־מים`, `בעל־עננים`.
- **Recorded splits:** *sayā́van* `הנוסע־יחד` (5.35.7c, paired with *puroyā́van*) / `המתלווה` (7.31.8b); *túj* `ולד (?)` (5.41.9a) / `נדחק קדימה` (4.1.3f); √*vip* `רעד` of a wheel (5.36.3a) / `הלהיב`; *páti* `בעל` of a husband (5.37.3a).
  **Recorded collisions:** *jarā́*, *jarás*, *jarimán* `זקנה`; *satvaná* and *sátvan* `אביר`; √*vip* and √*rej* `רעד`.

### Lessons for the guidelines
- An accent can decide a "look for": *amr̥tā* without accent is a vocative, so the pre-set adjective was wrong.

### Review (reviewer 5)
All 299 pādas compared with the Sanskrit and the Zurich morphology; by script: every word note against its Zurich tag (1,256 words), every rank-3 quotation
against its own author's stanza in `tr`, Jamison's file or `gra`, every cross-reference against its line, and the lemmas both ways against Books 7, 2, 3, 4 and RV 5.1–5.34.
**14 `>` lines changed**, three of them (38.3c, 39.3b, 42.12d) in vocalization only. Where this table differs from the sections above, it replaces them.

| Line | Before → after | Why |
|---|---|---|
| 5.35.5c | `בכל המרכבות כולן` → `עם המרכבה כולה` | *sarvarathá* is one chariot (or train) whole, as the note already said |
| 5.36.5a | `פר, אותך, הפר, יגדילו השמים!` → `השמים, פר, יגדילו אותך, הפר!` | the first bull is Heaven (nominative); it read as an address |
| 5.38.3c | `לחסות` → `לַחָסוּת` | a noun; unvocalized it read "to take refuge" |
| 5.39.2a | `תחשוב` → `אתה חושב` | *mányase* is an indicative (5.20.1b, 5.17.2b); intro too |
| 5.39.3b | `ישנה` → `יֶשְׁנָהּ` | "there is", not "old" |
| 5.40.3a | `פר, אותך, הפר, אני קורא` → `אני, פר, קורא אותך, הפר` | the first bull is the speaker |
| 5.41.1b | `או (מן) השמים הגדולים` → `או של השמים הגדולים` | the genitive, as `של הארצי`; no added word is needed |
| 5.41.9a | `לוולדנו (?)` → `לנדחק קדימה (?)` | one *naḥ* was rendered twice; *tujé* is the *tujé* of 4.1.3f (same stem, case and sense: Grassmann, MW), and `ולד` is *ápatya*'s |
| 5.41.9b | `ההולכים מעצמם` → `ההולכים מעצמם (?)` | a hapax with three readings |
| 5.41.9d | `יגדיל את קילוסנו, הגברי` → `יגדיל הגברי את קילוסנו` | *náryaḥ* is the subject; it read as said of the praise |
| 5.41.15a | `ועקבה שלי מונחת הזקנה` → `ועקבה מונחת לי הזקנה` | *me* is a dative with *ní dhāyi*, not "my step" |
| 5.42.1a | `קדימה, המאושר ביותר, את וַרוּנָה, בהגיג, השיר` → `קדימה, השיר המאושר ביותר, בהגיג, את וַרוּנָה` | *śáṃtamā* belongs to *gī́ḥ*; it read as an address |
| 5.42.12d | `הנאות` → `הַנָּאוֹת` | "the lovely ones", not "pleasures" |
| **5.42.18c** | `הנה, עושר הובילו אלינו, וגם גיבורים` → `הנה, הובילו אלינו עושר, וגם גיבורים` | *vahatam* is an imperative; the old order read "wealth they brought us", and vowels cannot tell the two apart. **The copies (43.17c, 76.5c, 77.5c) follow this string** |

- **5.42.16cd–18, the rest confirmed:** *mayobhúvā supráṇītī* instr. sg. fem., with *sám … gamema* as *ávasā*; *amr̥tā* unaccented = vocative dual; *gamema* optative (`נא`); *bhūtu* imperative, no `נא`.
- **Notes:** *ná* "like" was glossed "no" (10 places); wrong or empty glosses of *jarā́* ("None"), √*bhuj* 2 ("paid"), *supráṇīti*, *apás*, *túj*; 5.35.1d *duṣṭáram* and 5.35.2d *ávas* are accusatives
  (Zurich's nominative tags are slips); 5.41.7a *éṣe* now under √*iṣ*; 5.40.5c, 8c and both footnotes of 5.40 brought back to the lines; 5.42.9d: the word for "curse" removed; 5.42.4a: "blessings" removed.
- **Intros:** 5.39 (a quotation with its words turned round), 5.40 (the look of the beings), 5.41 and 5.42 (requests told as facts: the bringing of thought and wealth, Nirr̥ti, the haters); title of 5.42.
- **Checked and kept:** `פר` in 5.36 and 5.40.1–4 and the refrain; 5.40.5–9 (Indra strikes down the wiles, Atri finds and sets the sun, Atri hides the wiles; *ápavratena* with *támasā*; "eclipse" in no
  line, heading or intro); 5.41.7a, 16–17 (Nirr̥ti takes the speaker's own old age, an optative), 18–20; 5.42.3c, 9–10, 14–15.

**For the coordinator:** (1) *sayā́van*: the split is **not** justified by sense ("going along with" in both); `הנוסע־יחד` is the better word, since `התלווה` is √*sac*'s: change 7.31.8b `המתלווה` → `הנוסעת־יחד`.
(2) *túj*: the split was not justified and is gone; drop it and `ולד (?)` from the Proposals. (3) *vŕ̥t* is `פלוגה` in 4.17.9a, 4.31.1c, 5.37.5b but `הגדודים (החוסמים)` in 7.98.4c (`גדוד` is *śárdha*'s): align 7.98.4c.
(4) Collision to record: *mehánā* and *dhā́rā* (3.36.7d) `בזרם`. (5) `לחסות` in 2.34.14c and 5.17.5c has the same ambiguity as 5.38.3c: vocalize.

## RV5.43–5.51 (part 6: the All-Gods; the hot pot 5.43, the enigma 5.44, the rock opened by speech 5.45, the wives of the gods 5.46, the riddles 5.47–48, the refrains and the *svastí* litany 5.51; translator 2, Round 11 run 1)

### Scope
RV 5.43–5.51, 346 pādas (65 + 60 + 44 + 32 + 28 + 20 + 20 + 21 + 56), all drafted, three passes, built.

### Sources consulted
Zurich text and morphology, Grassmann's dictionary. **All 346 lines were formed from the Sanskrit and saved before `tr` (Griffith, Geldner, Grassmann, Elizarenkova, Renou) and Jamison's commentary V.43–V.51 were opened.**
50 lines were then revised. The comparison changed the sense in: 5.44.3d, 8b, 9c, 10a–b, 11b, 12a–b, 13a; 5.45.3d; 5.46.1c; 5.47.1b, 6c; 5.48.1c, 2a; 5.49.3a, 4b; 5.50.2b, 4a–b, 4d, 5de.
Every quotation with an author's name was checked by script against that author in `tr`, Jamison's file or `gra`.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| copies | 5.43.15cd–16a, 17 = F21–F21d; 5.45.10a = 7.60.4b; 5.46.8c = 7.34.22b; 5.51.6a = 4.47.2a; 5.51.7b = 7.32.4b; 5.44.15d = 14d | character for character |
| 5.43.11a (= 5.76.4c) | `אלינו, מן השמים, מן ההר הרם,` | first copy |
| 5.43.4c | `הגבעול טוב־היד` | one clause (Renou); Geldner and Jamison's correction supply a priest: note |
| 5.43.7 | the riddle kept: "whom" is named only in 7d | the pot is the son, the fire the lap |
| 5.43.14d *vāsé* | `בבגד (?)` | clothing, dwelling or night-time: three commentators, three answers |
| **5.44, the whole** | literal; italics and `(?)`; nothing solved in lines, headings, title or intro | Agni + Soma (Jamison), Indra (Geldner) only in the notes |
| **5.44.10–13, names or words** | a word with a clear sense is **translated**, an opaque one is **transliterated** with `(?)` | see the next table |
| 5.44.2a, 7c | the syntax left broken | the translators' smooth versions are in the notes |
| 5.44.14–15 | `מי שער – … / אַגְנִי ער – …` | √*gr̥* perfect `ער` (7.5.1d); 14abc and 15abc differ in the subject only |
| 5.45.1a *vidā́* | `תמצא` | the Pada text, Geldner; Jamison "with knowledge": note |
| 5.45.3d | `המבקשים לזכות באדמה *מתכלים (?)*` | *bhū́ma* as object (Jamison), against Zurich's nominative |
| 5.45.5b | `נניע הלאה את הפורענות` | *duchúnām inavāma* |
| 5.45.7c, 8d | `בלכתה אל הסדר` / `בדרך הסדר` | *r̥táṃ yatī́* / *r̥tásya pathā́*: kept apart |
| 5.45.11a | `במים, שמת, זוכת־האור` | "in the waters" can go with either word, as in the source |
| 5.46.1c *āvŕ̥t* | `לא בפנייה שוב` | elsewhere `תור` (2.36.6c, 3.42.3c); here a turning back: recorded split |
| 5.46.7b *tují* | `לדחיפה־קדימה (?)` | √*tuj* as settled; most: "offspring"; Renou: inspiration |
| 5.46.8b | `אשת אִינְדְּרָה, אשת אַגְנִי, אשת האַשְׁוִינִים, המלכה` | as 2.32.8 |
| 5.47.1–5 | feminines and epithets without a name | the solutions (Dawn, thought, paths, sun, fire) only in the notes |
| 5.47.6c | `*למגע הפר (?)*` | genitive (Zurich, most); Jamison "the bulls", nominative plural |
| 5.48.3b *ā́ jigharti* | `מזלף` the *vájra* | the verb as it is (Jamison); Geldner, Renou: "hurls, brandishes" |
| 5.48.5b | `וַרוּנָה` | Geldner's emendation *áruṇo* rejected |
| 5.49.1a *éṣe* | `אני ממהר` | as 5.41.7a (√*iṣ*), not Zurich's √*īṣ* |
| 5.49.3a *adatrayā́* | `בלי מתנה (?)` | a hapax; "without a gift in return" (Geldner) is a gloss |
| 5.50.1ab | `של האֵל המנהיג, כל / בן תמותה` | the delay of "mortal" is in the source |
| **5.51.5d, 6d, 7d** | `אל המעדן.` | *abhí práyaḥ*; refrain, **proposed as a fixed string** |
| **5.51.8cd, 9cd, 10cd** | `בוא, אַגְנִי, כמו אַטְרִי;` / `עלוז בסחוט!` | the §5.11 draft revised: *atrivát* is "like Atri", *suté* a locative; **proposed as fixed strings** |
| 5.51.11–15 *svastí* | `שלום` seventeen times: subject/object `שלום`, dative `לשלום`, adverb `בשלום` (13d, 15a) | in its case |
| 5.51.11b *anarváṇaḥ* | `שאין לה מתקיף` | said of Aditi, as 2.40.6c, 7.40.4c; Geldner and Renou: a plural |

| 5.44 | Hebrew | Who reads otherwise |
|---|---|---|
| *kṣatrá manasá* (10a) | `השלטון *המחשבתי (?)*` | Griffith, Geldner, Renou: names |
| *evāvadá*, *yajatá* (10b, 11b, 12a) | `האומר־כך`, `הראוי לזבח` | Griffith, Renou: names (Geldner: Yajata only) |
| *viśvávāra*, *māyín* (11b) | `בעל כל המבחר`, `בעל־התחבולות` | Griffith, Geldner, Renou: names; both are settled epithets |
| *sadāpr̥ṇá*, *śrutavíd*, *sutambhará* | `הנותן־תמיד`, `מוצא־הנשמע`, `נושא־הסחוט` | names in Griffith; Geldner and Renou: the last two |
| *sádhri*, *avatsārá*, *bāhuvr̥ktá*, *tárya*, *kravaṇá* (9c) | `סַדְהְרִי`, `אַוַטְסָארָה`, `בָּאהוּוְרִקְטָה`, `טַרְיָה`, `קְרַוַנָה`, all `(?)` | Jamison translates all five |

### Open decisions for the user
- 5.44.10–13: if names are preferred throughout (Griffith, Geldner, Renou), nine more words (first four rows of the 5.44 table) are to be transliterated.
- 5.48.1a: whose "own dear foundation" it is stays open.

### The text on its own terms
- A pot of hot milk on the fire is a son on his father's lap (5.43.7).
- The most obscure hymn says of its subject: "as he is seen, so he is spoken of" (5.44.6a), and ends with a plain rule: the verses desire the one who is awake (5.44.14).
- Rock opens to speech; the thought we make today is the one that opened the pen (5.45.1, 6).
- The poet yokes himself, knowing, and does not ask to be unyoked (5.46.1).
- Not knowing is said aloud, and the gift is still expected (5.48.5cd).
- Peace is measured out, set down, walked in (5.51.11–15).

### Key parallels
Shared motifs of cultures that never met: the rock and speech, Num 20:8 (5.45.1a); the sun's horses, 2 Kgs 23:11 (5.45.9a); the waters that stand, Josh 3:16 (5.45.10d); wisdom loves those who rise early, Prov 8:17 (5.44.14a);
the one who does not sleep, Ps 121:4 (5.44.15a); a child in the lap, Num 11:12 (5.43.7c); the rivers that run and the water that stays, Eccl 1:7 (5.47.5b); a garment from a mother, 1 Sam 2:19 (5.47.6b);
God is great and we do not know, Job 36:26 (5.48.5c); "set peace", Num 6:26 (5.51.11c); peace for the road, Judg 18:6 (5.51.15a). Divergences: the horse without understanding, Ps 32:9 (5.46.1a);
the queen of heaven, Jer 44:17 (5.46.7a); the pillars of heaven, Job 26:11 (5.45.2d).

### Proposals for the shared renderings
- **Formulas for §8:** 5.51.5d and 5.51.8cd (above); 5.43.11a for 5.76.4c.
- **New words:** *tridhā́tuśr̥ṅga* `משולש־הקרניים`; *sādádyoni* `היושב־ברחם`; *āṇí* `פין`; *óman* `סעד`; *vapā́vant* `בעל־חֵלֶב`; √*(ś)cand* `זהר`; *jyeṣṭhátāti* `בכירות`; *áriṣṭagātu* `שנתיבו לא ניזוק`; *abhī́śu* `מושכה`;
  *pravaṇá* `מדרון`; *yādŕ̥ś … tādŕ̥ś* `כפי ש … כזה`; *udáñcana* `דלי`; *nyòkas* `שוכן־מעון`; *hástayata* `מרוסנת־היד`; *saptā́śva* `בעל שבעת הסוסים`; *trā́man* `חילוץ`; *divikṣayá* `השוכן־בשמים`; *devápatnī* `שבעליהן אֵלִים`;
  *pratiṣṭhā́* `בסיס`; *cáturanīka* `בעל ארבעת הפנים`; *puruṣatvátā* `אנושיות`; *purubhuj* `רב־הסעודה`; *sacathyà* `ליווי`; *patheṣṭhā́* `העומד־בדרך`; *ráthaspáti* `אדון־המרכבה`; *sárvagaṇa* `שכל להקתו עמו`; *sajū́s* `יחד עם`.
- **Recorded splits:** *yamī́* `תאומה` / the name; *ádhi* √*i* `למד`; √*iṣ* `מתרענן` of rivers (5.49.4b) / `הזעיק`; √*pr̥kṣ* `מגע` / `הזין`; *āvŕ̥t* (above). **Collisions:** √*arthay* and √*r̥j* `כיוון`; *suśévya* and *suśéva* `חביב`; *táru* and *vanín* `עץ`.

### Progress log
- Drafted 5.43 → 5.51, own lines first. Pass (a): addresses and stray adjectives (5.43.2d, 5d; 5.51.14c). Pass (b), by script both ways. Pass (c): imperatives that read as a past vocalized (`הוֹבֵל`, `שְׁתֵה`, `הִתְעַנְּגוּ`), `נָשִׂים` "let us put" against "women".
- Zurich slips corrected in the word notes: *gantu* (5.43.8b, 11b, 13b) and *mr̥janti* (14d) in number, *khā́doarṇāḥ* (5.45.2c), *sárasvatī* (5.46.2d), *iṣastútaḥ* (5.50.5d).
- `verify RV5.43-51 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### Review (reviewer 6)
All 346 pādas compared with the Sanskrit and the Zurich morphology; by script: every word note against its Zurich tag (1,496 words), every quotation with an author's
name against that author's stanza in `tr`, Jamison's file or `gra`, every cross-reference against its line, and the lemmas both ways against Books 7, 2, 3, 4 and RV 5.1–5.42.
**12 `>` lines changed**, one of them (43.4d) in vocalization only. Where this table differs from the sections above, it replaces them.

| Line | Before → after | Why |
|---|---|---|
| 5.43.4d | `חלב` → `חָלַב` | the verb (*duduhe*), not "milk" |
| 5.43.5a | `לך, המתענג, הסוֹמָה` → `לך, למתענג, הסוֹמָה` | *jujuṣāṇā́ya* is a dative with *te*; it read as said of the soma |
| 5.43.6c | `להתבסמות הדבש, הרמה, יודעת הסדר` → `להתבסמות הדבש, את הרמה, יודעת הסדר` | accusatives with the goddess of 6ab, not with *máda* |
| 5.43.7b | `כמו בעל־חֵלֶב` → `כמו את בעל־החֵלֶב` | accusative: what is heated; it read as said of the heaters |
| 5.43.15a | `לך, הרם` → `לך, לרם` | *br̥haté túbhyam*, dative |
| 5.44.1a | `כמו הכול` → `בכל דרך` | *viśváthā* as 2.24.11a |
| 5.44.1c | `אתה חולב` → `תחלוב` | *dohase* is a subjunctive (*várdhase* in 1d is not) |
| 5.44.9b | `לא תינזק` → `לא ניזוקת` | *riṣyati* is a present |
| 5.46.6c | `בעצמה` → `בעוצמה` | plene: it read "by herself" |
| 5.47.7d | `לשמים, הרמים, למושב` → `לשמים, למושב הרם` | *br̥haté sā́danāya* (Zurich, Griffith, Geldner) |
| 5.48.1b | `בעל שלטון משלו, בעל־הכבוד־העצמי, הגדול, אנו` → `לבעל …, לבעל־…, לגדול, אנו` | datives with *dhā́mne*; they read as said of "we" |
| 5.51.5c | `מן הסחוט, העסיס` → `מן העסיס הסחוט` | the words of 7.90.1d |

- **Notes:** *pŕ̥śni* in 5.47.3c glossed as the name; 5.44.15a: "riddle and answer" is Jamison's reading, now said so.
- **Intros:** 5.44 (it answered the hymn's question itself), 5.45, 5.46 (a remark the lines do not make removed), 5.47 (a supplied bird), 5.48 ("confession"), 5.43, 5.49, 5.50.
- **Checked and kept:** 5.43.7, 12–14; 5.43.15cd–17d = 5.42.16cd–18 and F21–F21d, character for character; 5.44 (nothing solved in lines, headings or title); 5.45.1–3, 6–11; 5.46.1, 7–8;
  5.47 and 5.48, genders and numbers; 5.51.11–15 (*svastí* 17 times: subject or object `שלום`, dative `לשלום`, adverb `בשלום`; no instrumental form occurs).
- **5.44.10–13, words or names: consistent.** A transparent word is translated, an opaque one transliterated, each of the five opaque ones with `(?)`; the notes of 10a, 10b, 11b, 12b and 13a say who reads names.
- **5.45.3d justified:** the masculine plural *āvívāsantaḥ* cannot agree with the neuter *bhū́ma*, which is then its object (Jamison). **5.49.1a justified:** the same string as 5.41.7a, and √*īṣ* and √*iṣ* differ only in the analysis.
- **The refrains of 5.51 confirmed as fixed strings:** `אל המעדן.`; `בוא, אַגְנִי, כמו אַטְרִי;` (*atrivát* "in Atri's way", Grassmann; as 5.4.9c) / `עלוז בסחוט!` (√*ran* with a locative, as 3.41.4a).

**For the coordinator:** (1) √*kṣemay* has three Hebrews: `השוכן לבטח` 3.7.2c, `מבקשים שלום` 4.33.10d, `מבקשי־מנוחה` 5.47.4a; since *kṣéma* is `מנוחה` and `שלום` is *svastí*'s, align 4.33.10d → `כמבקשי־מנוחה`.
(2) `בעצמה` for *śávasā* in Books 7, 2, 3 and 4 (about 20 lines) has the same trap as 5.46.6c: `בעוצמה` everywhere.

## RV5.52–5.56 (part 7: the Marut cycle of Śyāvāśva, first half; the laughing lightnings 5.52, who knows their birth 5.53, the slopes and the armour 5.54, the refrain 5.55, the struck Earth 5.56; translator 3, Round 11 run 1)

### Scope
RV 5.52–5.56, 263 pādas (71 + 56 + 60 + 40 + 36), all drafted, three passes, built. 5.52–5.61 were read in Sanskrit before the first line.

### Sources consulted
Zurich text and morphology, Grassmann's dictionary. **All 263 lines were formed from the Sanskrit and saved before `tr` (Griffith, Geldner, Grassmann, Renou; Elizarenkova for 5.52 only) and Jamison's commentary V.52–V.56 were opened;**
about 45 were then revised. The comparison changed the sense in: 5.52.10d, 12a, 15b; 5.53.8b–c, 10b, 14c, 16a; 5.54.1c, 2b, 5b, 12a; 5.56.3a, 4c, 6a. All quotations with an author's name were checked by script
against that author's stanza in `tr`, Jamison's file or `gra`.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| **5.55.1–9d** (refrain) | `אחרי הנוסעים אל הנוי התגלגלו המרכבות.` | the §5.11 draft confirmed: *yātā́m* gen. pl. with *ánu*; the string is fixed |
| copies | 5.54.13b = 2.24.15b; 5.53.11b = 3.26.6a; 5.55.10d = 4.50.6d; 5.52.4c `לאורך עידני האנוש` as 2.2.2c; 5.52.6e ends as 5.25.8d | character for character |
| 5.52.1cd | `אשר – שאין בה שקר … – / בתהילה מתבסמים` | *adroghám* belongs to *śrávas* (Jamison); an adverb in Geldner, Renou |
| 5.52.5c–d | `קדימה את הזבח … זַמֵּר` | the "sacrifice" is the object of "sing" in the source |
| 5.52.6d | `כמו צוחקות (?)` | √*has* (Jamison, Geldner, Renou, Griffith); Grassmann: plashing water |
| 5.52.10ab | `שדרכם הנה, שדרכם לכל עבר, / שדרכם בפנים, שדרכם לאורך –` | four compounds of *páthi* with *ā́, ví, antár, ánu*: "way" stays in all four |
| 5.52.10d | `על הזבח הם מצהירים, *בהשתרעות (?)*` | *ohate* is a plural (Jamison after Narten), so *viṣṭāré* loc., **against Zurich's** nom. sg. + 3rd sg. |
| 5.52.11 | the men, the teams "declare" | whether these are names they give themselves (Jamison) or subjects who honour the sacrifice (Geldner, Renou) is left open |
| 5.52.12a *kubhanyú* | `*מבקשי מים (?)*` | a hapax; Griffith, Jamison; Geldner leaves dots |
| 5.52.15b *vakṣáṇā* | `כמו אֶל *הבטן (?)*` | read as acc. pl. (Geldner, Renou, Jamison) against Zurich's nom. sg. |
| 5.52.17a | `שבעה לי, שבעה` | the text has "seven, seven"; "seven times seven" is the translators' |
| 5.53.2c *sudā́se* | `טוב־נתינה` | an adjective, not King Sudās (name licence) |
| 5.53.4c *dhánvasu* | `על הקשתות` | bows (Zurich, Geldner, Renou), not deserts as 6d |
| 5.53.6b | `את חבית השמים` | *kóśa* `חבית` (Books 7–4) |
| 5.53.8c | `אַל תעמדו רחוק! – (בואו) מן המרחק.` | the ablative kept, by Jamison's second analysis |
| 5.53.9 | `רַסָה, אַנִיטַבְּהָא, קוּבְּהָא, קְרוּמוּ, סִינְדְהוּ, סַרַיוּ` | *síndhu* is a name only here; √*ram* `השהה`, as 7.32.1b |
| 5.53.10b *návyasīnām* | `של החדשות יותר (?)` | feminine; nothing supplied ("Maruts" Geldner, "hymns" Jamison: note). **5.58.1b repeats it** |
| 5.54.4 | `לכל עבר` six times | *ví* with an accusative of extent (`בלילות`, `במישורים`) |
| 5.54.5b | `על יוֹגַ'נָה ארוכה פרשה (עצמה)` | greatness is the subject (Jamison); Geldner: the road |
| 5.54.5d | `ההר שאינו נותן סוסים` | an unknown story: not explained in the line or the intro |
| **5.54.9** | `מורדות לה / נהיים להם / להם / להם` | the first word is one word in all four pādas; *pravát* is `מורד` in Books 7, 2, 3, 4 |
| **5.54.11d** *śíprāḥ* | `שָׂפוֹת על ראשיכם` | plural, on the heads: a visor or helmet (Grassmann, Griffith, Renou). `שפה` keeps the lemma (Indra's `שפתיים`) and is also a rim; always vocalized |
| 5.54.12a | `שבערתה לא נתפסת בידי הָאָרִי` | the genitive as agent (Thieme, Geldner, Renou, Jamison) |
| 5.54.13d | `עִלְזוּ … (בעושר) בעל־האלף` | √*ran*, the Maruts are the subject |
| 5.55.2b | `אתם מולכים` | ví √*rāj*; "shine" in Griffith, Grassmann |
| **5.56.3ab** | `כמו (אישה) בעלת־גומל, הארץ, מוכה הלאה, / מתבסמת, הולכת היא מאיתנו` | *mīḷhúṣmatī* "who has a generous man": the ring with *mīḷhuṣī́* `הגומלת` 9d stays visible; not "full" |
| 5.56.4c | `את ההר הסלעי` | *párvatam girím*: *párvata* as an adjective (Geldner), else "the mountain, the mountain" |
| 5.56.5b *sámukṣita* | `שפרחו־יחד` | √*vakṣ* with 5.55.3a (Geldner, Jamison), **against Zurich's √*ukṣ*** |
| 5.56.6a *áruṣī* | `את האדמדמות` | plural (sandhi before *r*), **against Zurich's dual** |

### Open decisions for the user
- 5.54.11d: `שָׂפוֹת` with a footnote, or plainly `קסדות`.

### The text on its own terms
- The Maruts are at once the audience and the choir: the poet sings *with* them before he sings *to* them (5.52.1, 5).
- Their storm is a parade. They drive "to beauty", and jewellery, weapons and lightning are one list (5.53.4, 5.54.11, 5.55).
- Lightning runs after them laughing (5.52.6). Rain is a cask in the sky that has to be moved (5.53.6, 5.54.8).
- Nobody knows their birth; asked about their kin, they name their mother, the dappled cow, and their father (5.52.16, 5.53.1).
- A god can be held up on the way: the rivers are asked not to keep them (5.53.9).
- The same force that moves mountains strips a tree as a caterpillar does (5.54.5–6).
- The whole world slopes toward them (5.54.9).
- The poet asks them for mercy and in the same breath not to kill (5.55.9).

### Key parallels
Shared motifs of cultures that never met: the skins of heaven, Job 38:37 (5.53.6b); rain on the desert, Job 38:26 (5.53.6d); a wind that breaks rocks, 1 Kgs 19:11 (5.52.9d); the mover of mountains, Job 9:5 (5.54.1b, 5.56.4c);
the storm that strips the woods, Ps 29:9 (5.54.6b); a hundred years, Isa 65:20 (5.54.15d); water called up from the sea, Amos 5:8 (5.55.5a); the bear, Lam 3:10 (5.56.3c).
Divergences: the drunken earth, Isa 24:20 (5.56.3b); lightnings, Ps 77:19 (5.52.6d); hailstones, Josh 10:11 (5.54.3c); the levelled road, Isa 40:4 (5.54.9a); the armour, 1 Sam 17:5 (5.54.11a);
the star that falls, Isa 14:12 (5.54.13c); sea and river that flee, Ps 114:3 (5.55.7a); "do you know the time of birth", Job 39:1 (5.53.1a).

### Proposals for the shared renderings
- **Formula for §8:** `subham yatam anu ratha avrtsata` = `אחרי הנוסעים אל הנוי התגלגלו המרכבות` (5.55.1–9d).
- **The cycle's words, for 5.57–5.61 and 5.87:** *śíprā* pl. on the head `שָׂפוֹת`; *vā́śī* `גרזן` (as 7.97.7b); *pŕ̥ṣatī* `המנומרות`; *kilāsī́* `בעלות־הכתמים`; *éta* / *énī* `ססגוני`; *párijri* `הרץ־סביב`; *syandrá* `שועט`; *parvatacyút* `מסיע־ההרים`;
  *vrā́ta* `חבורה`; *yā́man* `מסע`, *yā́ma* `נסיעה`; *svábhānu* `בעל זיו משלו`; *tveṣá* `סוער`, *tvíṣ* `התלקחות`, *vā́tatviṣ* `שהתלקחותו רוח`; *áma* `הסתערות`, *stanáyadama* `שהסתערותו רועמת`; *śíkvas* `מסוגל`; *purīṣín* `בעל־הלחות`; *udanyú* `שוחר־המים`;
  √*svar* `הדהד`; *kabandhín* `בעל־החביות`; *mahitvaná* `גודל`; *rodasī́* `רוֹדַסִי` (the goddess, final accent; *ródasī* stays `שתי המחצות`).
- **Names (by hand):** Kubhā, Krumu, Anitabhā, Sindhu as above; Tiṣya `טִישְׁיָה`; Sarayu as §11.50.
- **New words:** *dhr̥ṣadvín* `מעיז`; *ásāmiśavas* `שעוצמתו אינה חצויה`; *satyáśavas* `שעוצמתו אמת`; *r̥ṣṭívidyut* `שברקיו כידונים`; *chandastúbh* `מפזם במשקל`; *gharmastúbh* `מפזם כמו החלב החם`; *yā́maśruta* `מפורסם־במסעו`; *bandhveṣá* `בקשת הקרבה`;
  *sudevá* `טוב־הָאֵלִים`; *pr̥ṣṭhayájvan* `זובח־על־הגב`; *dyumnáśravas* `שתהילתו הדר`; *vidyúnmahas* `שרוממותו ברק`; *áśmadidyu* `שרומחו צור`; *hrādunīvŕ̥t* `מגלגל־הברד`; *údojas* `מתרומם־החוסן`; *ágr̥bhītaśocis* `שבערתו לא נתפסת`; *arṇasá* `גועש`;
  *kapanā́* `זחל`; *grāmajít* `מנצח־מחנות`; *sábharas* `נושא־משא־יחד`; *svàrṇar* `גבר־האור`; *agníbhrājas* `שהבזקו אַגְנִי`; *píppala* `פרי`; *sā́mavipra* `נלהב־בנעימה`; *śruṣṭimánt* `בעל־משמעת`; *sadyáūti* `שסיועו מיידי`; *ābhūṣéṇya* `ראוי להתייצב לפניו`;
  *didr̥kṣéṇya* `שחפצים לראותו`; *bhīmásaṃdr̥ś* `נורא־המראה`; *bhīmayú* `מטיל־מורא`; *ŕ̥kṣa* `דוב`; *durdhúr* `שרע לו המוט`; *ratheśúbh* `שנויו במרכבה`; *panasyú* `שוחר־הערצה`.
- **Recorded splits (by sense):** √*ram* `הרגיע` (5.52.13d) / `השהה` (5.53.9b); √*śrath* middle `התרופף` (5.54.10c) / `התיר`; *síndhu* the name / `נהר`; *párvata* `הסלעי` (5.56.4c) / `הר`; *níd* pl. `גינויים` / `גנאי`; *áma* `הסתערות` / `אימה`.
  **Collisions:** *áṃhas* and *aṃhatí* `מצוקה`; *gáv* m. and *ukṣán* `שור`; *vr̥jána* and *vrā́ta* `חבורה`; *aktú* and *śárvarī* `לילה`; *vā́śī*, *paraśú*, *svádhiti* `גרזן`.

### Progress log
- Drafted 5.52 → 5.56, own lines first; the word notes were generated by script from the Zurich tags, with every departure from a tag stated at the word. Pass (a): cases that read as addresses (5.52.8b, 5.54.1a, d).
  Pass (b), by script both ways: the splits and collisions above. Pass (c): `כָּלוֹת` against "brides", `אֵם` against "if", `נָשִׂים` "let us set" against "women".
- `verify RV5.52-56 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### Review (reviewer 7)
All 263 pādas compared with the Sanskrit and the Zurich morphology; by script: every word note against its Zurich tag (1,081 words) and against its line, every quotation with an author's
name against its source, every cross-reference to a translated line, and the lemmas both ways against Books 7, 2, 3, 4 and RV 5.1–5.51.
**5 `>` lines changed**, one of them (52.12b) in vocalization only. Where this table differs from the sections above, it replaces them.

| Line | Before → after | Why |
|---|---|---|
| 5.52.12b | `רקדו` → `רָקְדוּ` | a perfect (*nr̥tuḥ*); it could be read as a command |
| 5.54.4a | `רוּדְרָה` → `הרוּדְרָה` | a vocative plural, the Maruts; it read as an address to the god Rudra (the plural is `הרוּדְרָה` in Books 7, 2, 3) |
| 5.55.4b | `חפצים לראותו, כמו (את) מראה השמש` → `שחפצים לראותו, כמו מראה השמש` | a gerundive said of the greatness of 4a; it read "we wish to see him". *cákṣaṇam* is not an object |
| 5.56.7c | `אַל ירבה (זמן)` → `אַל יעשה זמן רב` | *cirám* is itself "a long time", so no bracket; √*kr̥* `עשה` |
| 5.56.8b | `שואפת־התהילה` → `את שואפת־התהילה` | accusative with *rátham*; it read as said of "we" |

- **The refrain 5.55.1–9d stands and can be fixed as a formula.** *avr̥tsata* is an s-aorist, hence the past; *yātā́m* is a genitive plural. *ánu* √*vr̥t* with a genitive, "roll after someone", is Grassmann's entry for this very line.
  Geldner, Renou and Griffith take the genitive as the owner ("their chariots"); the note of 1d now says so.
- **Word notes:** the generated forms agree with Zurich or state the departure. Corrected or completed: 5.52.11a (*ohate* indicative, as 11b), 5.53.9b (injunctive), 5.54.13d (imperative sense), 5.56.5b (it still gave √*ukṣ*, against its own line).
- **Against Zurich, confirmed:** 5.52.10d, 5.52.15b, 5.54.5b, 5.56.5b (all with Jamison), 5.56.6a (Geldner; Jamison too writes the plural); each is said at the word.
- **Intros:** 5.52 (the laughing is marked `(?)`, as in the line), 5.53 (`טוב־נתינה`, as the line), 5.56 (the Earth is `מוכה הלאה`; that a generous lord is meant is "probably").
- **Checked and kept:** 5.52.1cd, 5, 6, 16–17; 5.53.1–4, 8–11, 14–16 (the questions stay questions); 5.54.1–3, 5, 9, 11–15; 5.55.3, 9–10; 5.56.3, 5, 9; the copies 5.53.11b, 5.54.13b, 5.55.10d. No §7.4 words in notes or intros.
- **Collisions, ruled:** *áma* `הסתערות` stays beside *sámr̥ti* (both already fixed: 7.34.19b; 1.32.6c, 7.60.10a); *tvíṣ* and *tvíṣi* `התלקחות` are one root; *kabandhín* `בעל־החביות` shares `חבית` with *kóśa* (5.53.6b): Grassmann "Tonne" and "Fass", a cask in both.

**For the coordinator:** (1) formula for §8 as proposed: `אחרי הנוסעים אל הנוי התגלגלו המרכבות.` (2) *rudrá* in the plural is `הרוּדְרָה`, in an address too (for 5.57–5.61, 5.87).
(3) *kávandha* returns in 5.85.3: `חבית`, as here, unless a separate word is wanted for both places.

## RV5.57–5.64 (part 8: the end of the Marut cycle – the double refrain 57.8 = 58.8, "none eldest" 5.59–60, the generous woman and Night the messenger 5.61; Mitra and Varuṇa – the throne 5.62, the rain 5.63, Mitra's road 5.64; translator 3, Round 11 run 1)

### Scope
RV 5.57–5.64, 280 pādas (32 + 32 + 32 + 32 + 59 + 36 + 28 + 29), all drafted, three passes, built.

### Sources consulted
Zurich text and morphology, Grassmann's dictionary. **All 280 lines were formed from the Sanskrit and saved before `tr` (Griffith, Geldner, Grassmann, Renou) and Jamison's commentary V.57–V.64 were opened;** about 45 were then revised.
The comparison changed the sense in 5.58.4d, 5a; 5.59.3b; 5.60.1b, 6cd; 5.61.2c–3a, 6a, 8b; 5.62.5a; 5.64.2cd, 4d, 5d, 6a, 7b–c. Elizarenkova was not read (so the file headers do not name her).
Quotations with an author's name were checked by script against that author's stanza in `tr`, or Jamison's file.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| **5.57.8 = 5.58.8** | `הוי, גברים, מַרוּטִים, רַחֲמוּ עלינו, / עצומי־השפע, בני־אלמוות, יודעי הסדר, / שומעי־האמת, משוררים, צעירים, / שהריהם רמים, פורחים ברום!` | *ukṣámāṇāḥ* is √*vakṣ* "grow" (Zurich, Geldner, Renou, Jamison), `פרח` as in part 7; `יודעי הסדר` without a maqaf as 10.15.1c, 4.19.7b |
| 5.57.4b *yamā́ḥ* | `תאומים` | the noun, not Yama (name licence); so *yā́man* 5.58.7a, *yáma* "bit" 5.61.2c |
| 5.57.5d *arkā́ḥ* | `זִמְרֵי השמים` | "songs", with Renou; "choirs / singers" Geldner, Griffith (note) |
| 5.57.7c | `קילוס עֲשׂוּ לנו` | literal; that gods are asked for praise puzzles Jamison (note) |
| 5.58.1b | `את להקת המַרוּטִים, של החדשות יותר (?)` | as 5.53.10b: feminine, nothing supplied |
| 5.58.4b *vibhvataṣṭá* | `שחושל בידי וִיבְּהְוַן` | as 3.49, 4.36, 5.42 |
| 5.58.4d *sádaśva* | `שסוסיו אמיתיים` | "having true horses" (Jamison); "good horses" is *sváśva* |
| 5.58.5a | `אין בהם אחרון; כמו ימים / עוד ועוד הם נולדים` | the break inside the pāda (Jamison) |
| 5.58.5d *mimikṣuḥ* | `*נדבקו יחד (?)*` | √*myakṣ*; "joined together" Geldner, "equipped themselves" Jamison |
| 5.59.1a *akran* | `שאג המרגל` | √*krand* (Zurich, Geldner, Renou); √*kram* Jamison. Who the spy is stays open |
| 5.59.3b | `כמו השמש – העין` | *sū́ryaḥ* is a nominative: not "the sun's eye", which is 5d |
| 5.59.6a–b, **5.60.5a** | `אין בהם בכיר, אין בהם קטן ביותר … אין בהם אמצעי` | the same two words in both hymns |
| 5.60.1b *ví cayat kr̥tám* | `ימיין לנו את (ההטלה) הזוכה` | dice language (Geldner, Renou, Jamison); *kr̥tá* as 10.34.6d |
| 5.60.5d | `טובת־חליבה פְּרִשְׁנִי – ימים בהירים למַרוּטִים` | no verb, none supplied |
| 5.60.6c | `משם, … או עתה, על זו שלנו` | *asya* taken with *havíṣaḥ* |
| 5.61.2c–3a | `על הגב – המושב? …` | the questions go on; "where" is not written, so not added |
| **5.61.3c** *putrakr̥thé* | `כמו בנות־זוג בעשיית בן` | literal; childbirth (Griffith, Grassmann) or the bed (Geldner, Renou) in the note |
| 5.61.5a *sánat* | `תזכה היא` | "gain" (Griffith, Grassmann, Jamison), not "gave" (Geldner, Renou) |
| **5.61.6a** *śáśīyasī* | `מתמידה יותר` | a word: the queen Śaśīyasī belongs to the later legend (note). 4.32.3a has `הרב יותר`: a split by sense |
| 5.61.8b *bruve* | `כך הוא נקרא` | passive 3 sg. (Geldner, Renou), **against Zurich's** 1 sg.: the subject is in the nominative |
| 5.61.8c *vaíradeya* | `תשלום־הדמים` | blood money; Hebrew idiom, footnote |
| 5.61.9c, 10bc | `פּוּרוּמִילְהָה`, `בן וִידַדַשְׁוָה`, `טַרַנְטָה` | names (Geldner, Renou); Jamison takes the first and third as words (note), and hears an erotic pun in the stanza (note) |
| 5.61.18c | `"החשק שלי אינו סר."` | only the words; the marriage legend in the note |
| 5.61.19b *gómatīḥ* | `לאורך בעלות־הפרות` | not a river's name; note |
| **5.62.1a** *ápihita* | `בסדר סגור הסדר היציב שלכם` | *ápihita* `סגור` as 1.32.11c; "hidden / covered" in the note |
| 5.62.5a | `על המראה המפורסם, *הגדל (?)*, הרחב` | object of "guard" (Jamison); *várdhat* does not agree; *ánu* left untranslated |
| 5.62.8d | `את אַדִיטִי ואת דִּיטִי` | the names, as 4.2.11d |
| 5.63.3a–b | `… אדוני השמים, / (ואדוני) הארץ, (הם) מִיטְרָה וְוַרוּנָה` | nominatives, not an address |
| 5.63.5d, 6d | `הַזּוּ`, `הַמְטִירוּ` | imperatives (Zurich, the translators); Jamison: perhaps indicative |
| 5.64.2d *jóguve* | `הוא משמיע שוב ושוב` | 3 sg. (Zurich, Geldner); 1 sg. Grassmann, Jamison; passive Griffith, Renou |
| 5.64.3b | `בדרך מִיטְרָה` | the name; the "friend" is in the note and the intro |
| 5.64.6a | `לנו, אשר בתוכנו` | *yéṣu* refers to *naḥ* (Renou, Jamison) |
| 5.64.7b | `שפרותיו זוהרות, בשלטון־הָאֵלִים` | words (Jamison), not the patron "Devakṣatra Ruśadgu" (Geldner, Renou) |
| 5.64.7cd | `כמו (ששוטפים) … ברגליים רוּצוּ הנה` | √*dhāv* "rinse" and "run"; the bracket makes the pun readable |
| 5.64.7e | `אַרְצַ'נָאנַס` | a name |

### Open decisions for the user
- 5.61.3c, 5.61.9: how plainly the notes should say what the similes mean (now: both readings, one sentence each).
- 5.64.7b: words, as here, or a name.

### The text on its own terms
- The gods come to the thirsty as springs (5.57.1), and make rain of their own sweat (5.58.7).
- Equality is a praise: spokes without a last one, twins, brothers without an eldest (5.57.4, 5.58.5, 5.59.6, 5.60.5).
- From them come the king, the boxer and the owner of true horses (5.58.4).
- The poet does not know in which heaven they are, and says so (5.60.6).
- Generosity decides who is "a man": a generous woman is better than a male who gives nothing (5.61.6–8).
- Order lies behind order, and the throne is named only at the end of its riddle (5.62.1, 5–8).
- The sun that rain hides (5.63.4) is the chariot that the hymn ends with (5.63.7).

### Key parallels
Shared motifs of cultures that never met: "who are you and where do you come from", Josh 9:8 (5.61.1a); Abigail and Nabal, 1 Sam 25:3 (5.61.6b); a hand to the poor, Prov 31:20 (5.61.7a); the arm under the head, Song 2:6 (5.61.5d);
rain that makes the earth give birth, Isa 55:10 (5.58.7b); the wings of the wind, Ps 18:11 (5.58.7c); heavens that dripped, Judg 5:4 (5.58.7d); who are these that fly, Isa 60:8 (5.59.7a); the bridegroom, Isa 61:10 (5.60.4a); brothers, Ps 133:1 (5.60.5b);
mountains that quake, Isa 63:19, Hab 3:10 (5.57.3b, 5.60.3a); the myriads that stand, Dan 7:10 (5.62.1c); the throne's foundation, Ps 89:15 (5.62.5c); he looks down, Ps 113:6 (5.62.8d); the thundering voice, Ps 77:18, 29:3 (5.63.3c, 6a);
arms that gather, Isa 40:11 (5.64.1c); the wide place, Ps 18:20 (5.64.6c).
Divergences: the thirsty hart, Ps 42:2 (5.57.1d); the army with no straggler, Isa 5:27, Joel 2:8 (5.58.5a, 5.59.6a); reeling at sea, Ps 107:27 (5.59.2b); night to night, Ps 19:3 (5.61.17a); seven pillars, Prov 9:1 (5.62.6d);
the sun covered with a cloud, Ezek 32:7 (5.63.4c); the chariots of the sun, 2 Kgs 23:11 (5.63.7d).

### Proposals for the shared renderings
- **Formula for §8:** 5.57.8 = 5.58.8, the four lines above.
- **Names (by hand):** Śyāva `שְׁיָאוָה` (short for the poet's name), Vaidadaśvi `בן וִידַדַשְׁוָה`, Taranta `טַרַנְטָה`, Dārbhya `בן דַּרְבְּהָה`, Rathavīti `רַתְהַוִיטִי`, Arcanānas `אַרְצַ'נָאנַס`; Purumīḷha as §3.1.
- **New words, Maruts:** *vā́śīmant* `בעל־גרזן`; *pŕ̥śnimātar* `שאימו פְּרִשְׁנִי`; *súsadr̥ś* `דומה מאוד`; *piśáṅgāśva* `שסוסיו אדמונים`; *aruṇā́śva* `שסוסיו אדומים`; *prátvakṣas* `רב־החיל`; *purudrapsá* `רב־הטיפות`; *añjimánt* `בעל־הקישוטים`;
  *tveṣásaṃdr̥ś* `סוער־המראה`; *satyaśrút* `שומע־האמת`; *br̥hádgiri* `שהריו רמים`; *āśvàśva* `מהיר־סוסים`; *khā́dihasta* `שצמידים בידיו`; *dhúnivrata* `שתקנתו שאגה`; *udavāhá* `מוביל־המים`; *muṣṭihán* `המכה באגרוף`; *bāhújūta* `מומרץ־הזרועות`;
  *rábhiṣṭha* `הפראי ביותר`; *vīḷupaví* `קשה־החישוק`; *ajyeṣṭhá*, *ákaniṣṭha*, *ámadhyama* `שאין בו בכיר / קטן ביותר / אמצעי`; *ácarama* `שאין בו אחרון`; *nabhanú* `מבוע`; √*mā* 2 `המה`; *vará* `חתן`; *raivatá* `בן־עשירים`.
- **New words, 5.61:** *códa* `דורבן`; *kathám* `כיצד` (*kathā́* `איך`); *putrakr̥thá* `עשיית בן`; *ádevatra* `שאין פניו אל הָאֵלִים`; *arādhás* `חסר־המתת`; *vaíradeya* `תשלום־הדמים`; √*rap* `מלמל`; *yā́mahūti* `קריאת־המסע`.
- **New words, Mitra and Varuṇa:** *yatáraśmi* `מרוסן־המיתרים`; *dhr̥tádakṣa* `מחזיק־הכישרון`; *ákravihasta* `שידו בלי דם`; *híraṇyanirṇij* `לבוש־זהב`; *áyasthūṇa* `שעמודו מתכת`; *sahásrasthūṇa* `בעל אלף העמודים`; *aśvā́janī* `שוט־סוסים`;
  *tílvila* `פורה`; *báṃhiṣṭha* `הצפוף ביותר`; *ádhigartya* `אשר על הכס`; *tanyú* `רועם`; *jāryà* `חיבה (?)`; *áhiṃsāna* `שאינו פוגע`; *devákṣatra* `שלטון־הָאֵלִים`; *rúśadgav* `שפרותיו זוהרות`.
- **Collisions:** *syandrá* (part 7) and *tū́rṇi* (3.3.5c) `שועט`; *vr̥ṣṭí* and *varṣá* `גשם`; *aruṇá* and *róhita* `אדום`; √*śrī* `להתפאר` beside *śrī́* `תפארת`; `שמש` is masculine in 5.63 (`נודד`, `אותו`), as *sū́rya*.

### Progress log
- Drafted 5.57 → 5.64, own lines first. The word notes were generated from the Zurich tags and **re-read one by one**: seven glosses corrected; every departure from a tag is stated at the word (5.59.6d, 5.61.8b), and case names were supplied where Zurich gives none (5.57.6b, 5.57.8, 5.58.8).
- Pass (a): nominatives that read as addresses (5.59.6d, 8a; 5.63.3b; 5.64.7a). Pass (b), by script both ways: the splits and collisions above. Pass (c): `לזה ששיבחוֹ` 5.61.5c (whom the poet praised, not who praised him); imperatives vocalized.
- `verify RV5.57-64 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### Review (reviewer 8)
All 280 pādas compared with the Sanskrit and the Zurich morphology; by script: every word note against its Zurich tag (1,141 words) and against its line, every quotation with a
translator's name against that translator's stanza, every cross-reference to a translated line, and the lemmas both ways against Books 7, 2, 3, 4 and RV 5.1–5.56. Jamison's commentary V.57–V.64 read whole.
**6 `>` lines changed**, one of them (62.5a) in vocalization only. Where this table differs from the sections above, it replaces them.

| Line | Before → after | Why |
|---|---|---|
| 5.57.3d | `לנוי, עזים, רתמתם` → `לנוי, (אתם) העזים, רתמתם` | *ugrāḥ* is a vocative; the bare word also reads "goats" |
| 5.60.2c | `אף היערות, עזים, נסוגים` → `אף היערות, (אתם) העזים, נסוגים` | the same vocative; it read as said of the forests |
| 5.61.15a | `אתם, את בן התמותה, מתפעלים` → `אתם, המתפעלים, את בן התמותה` | *vipanyavaḥ* is a vocative; it read "you admire the mortal". The mortal is the object of 15b |
| 5.62.5a | `הגדל (?)` → `הַגָּדֵל (?)` | a participle, not the command of 5.56.2d |
| 5.63.6b | `מבהיק, מדבר פַּרְגַ'נְיָה, רב־זוהר` → `מבהיק, רב־זוהר, מדבר פַּרְגַ'נְיָה` | *tvíṣīmatīm* belongs to the speech (*vā́cam*), not to Parjanya |
| 5.63.6d | `את השמים, האדומים` → `את השמים האדומים` | accusatives with *dyā́m*; the comma made an address of them |

- **5.57.8 = 5.58.8 stands and can be fixed as a formula** (identical, character for character). *mr̥ḷátā* 2 pl. imperative; everything up to *br̥hadgirayaḥ* is an accented vocative plural; *ukṣámāṇāḥ* is a nominative plural
  of √*vakṣ* "grow" (Zurich, Geldner, Renou), not √*ukṣ* "sprinkle"; *br̥hát* is an adverb.
- **5.61.8b justified:** *púmān* and *paṇíḥ* are nominatives, so 1 sg. "I call" has no object; 3 sg. passive with Geldner, Renou, Griffith. It is said at the word and in the note.
- **5.61, women and simile:** 3c is the bare words, and the note gives both readings. 6a is a word, not a name; the note now says that "a woman" is general (Geldner, Griffith), not the woman of verse 5.
  5a: the note no longer guesses "the patron's wife or beloved" in its own name: it is Jamison's guess. 9a: *mamandúṣī* may be transitive (Renou, Jamison), now said. 18c has no more than the words.
- **Intros:** 5.61 (title and text: "the generous woman" is not in the lines, which say "steadier" and "better than the male"; the women of 5 and 6–7 were run together, and the paṇi of 8 with the male of 6), 5.57 (the gift is given; praise is asked for).
- **Notes:** 5.58.4a, the king is the object of "you beget".
- **Checked and kept:** 5.57–5.60, persons and addresses; 5.59.6 = 5.60.5a and 5.59.6d; 5.60.1, 5, 7–8; 5.61.1–4, 10–13, 17–19; 5.62.1–2, 6–9, the duals (what has a thousand pillars is the dominion, *kṣatrám*, as the line says; that it stands for the throne is in the note);
  5.63.2–7 (`שמש` masculine as in Book 7, the chariot feminine; the present tense throughout); 5.64.3, 7. No §7.4 words.
- **Collisions kept:** *jāryà* and *saumanasá* (7.93.6b) `חיבה`.

**For the coordinator:** (1) formula for §8: the four lines of 5.57.8. (2) *nabhanú* is `מבוע` in 5.59.7d but `מעיינות` in 4.19.7a, which is *útsa*'s word: align 4.19.7a → `מבועים`.
(3) Vocative *ugra* as a bare `עזים` also in 4.41.4b.

## RV5.65–5.77 (part 9: Mitra and Varuṇa – room out of distress 5.65, the opaque 5.66, the golden womb 5.67, order by order 5.68, three and three 5.69, another's *yakṣá* 5.70, the soma refrain 5.72; the Aśvins – the held wheel and Sūryā 5.73, Paura and Cyavāna 5.74, the refrain 5.75, all the hours 5.76, morning not evening 5.77; translator 3, Round 11 run 1)

### Scope
RV 5.65–5.77, 295 pādas (25 + 24 + 20 + 15 + 16 + 12 + 9 + 9 + 40 + 40 + 45 + 20 + 20), all drafted, three passes, built.

### Sources consulted
Zurich text and morphology, Grassmann's dictionary. **All 295 lines were formed from the Sanskrit and saved before `tr` (Griffith, Geldner, Grassmann, Renou) and Jamison's commentary V.65–V.77 were opened;** about 25 were then revised.
The comparison changed the sense in 5.65.6d; 5.66.2c, 3b, 5a; 5.70.4b; 5.74.1b, 5c, 6b; 5.75.2b, 7c; 5.77.1d, 2c. Renou has no Aśvin hymns in `tr` (the headers of 5.73–77 say so); Elizarenkova was not read.
Quotations with an author's name were checked by script against that author's stanza in `tr`, Jamison's file or `gra`.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| copies | 5.76.5 = 5.77.5 = 5.42.18 (F21–F21d); 5.76.4c = 5.43.11a; 5.67.3b = 4.55.10b; 5.67.3d = 5.52.4d; 5.71.2c = 7.94.2c; 5.71.3c = 4.49.5c; 5.76.3b = 5.69.3b | character for character |
| **5.72.1–3c** | `שְׁבוּ על מצע העשב, לשתיית הסוֹמָה!` (1, 2) / `יֵשְׁבוּ …` (3) | **not one string:** *sadatam* is 2 du., *sadatām* 3 du. The tool folds them together and reports one repeated-line difference (not a problem) |
| **5.75.1–9e** | `בעלי־הדבש, שִׁמְעוּ את קריאתי!` | the §5.11 draft, with the imperative vocalized (bare it reads "they heard"); Zurich tags *śrutam* as indicative, said at the word |
| **5.66.3a** (= 5.86.4a) | `אתכם, בבקשת המרכבות,` | nothing supplied in this line, so it can be copied; `(אנו קוראים)` stands in 3b |
| **5.75.7ab** (= 5.78.1ab) | `אַשְׁוִינִים, לכאן בּוֹאוּ; / נָאסַטְיָה, אַל תחדלו לערוג!` | *ví* √*ven*: `ערג` (Books 2, 4) with *ví* "cease" |
| **5.65.4** | `מִיטְרָה, אף מן המצר, אז, ב(מקום) רחב, / בנתיב לדירה, יזכה` | *urú* and *gātúm* are two objects (*gātú* is masculine): Jamison |
| 5.65.5d *váruṇaśeṣas* | `*שנצרנו של וַרוּנָה (?)*` | a hapax; *śéṣas* `נצר` kept |
| 5.65.6c–d | `אַל תביטו מעבר לבעל־השפע, / ואַל (מעבר) לנו, החוזים` | *pári* √*khyā* "overlook" with genitives, as Zurich |
| 5.66.5 | `זה הסדר הרם, (הוי) הארץ! …` | stanza 5b–d in italics: "opaque" (Jamison); the seers are the subject of "stream" |
| 5.67.1a *báṭ* | `נכון` | `אכן` is *íd*, `באמת` is *vaí* |
| 5.68.1c | `(אתם) ששלטונכם גדול – הסדר הרם!` | nominal, no verb supplied (Geldner "hear", Renou "sing") |
| 5.68.5a | `ששמיהם גשם, שמימיהם זורמים` | possessive compounds (Jamison), not "making heaven rain" |
| 5.69.1cd | `גדלים; על מראה השלטון, / לפי התקנה …, אתם מגוננים` | *amátim* is the object of "guard", as 5.62.5 (Renou, Jamison) |
| 5.69.2cd | `שלושה פרים … של שלוש / הדְּהִישַׁנוֹת` | the word stays; "the three parts of the world" in the note |
| **5.70.4** | `אַל – של איש … / על מראה־הפלא נשלם בגופינו` | √*bhuj* as 7.52.2c, 7.88.6c (pay, suffer); Griffith's "enjoy another's feast" and Jamison's *ákasya* in the note |
| 5.73.3 | `חיש, את האחד … ריסנתם; … ב(גלגל) האחר` | *anyā́* instr. sg. (Zurich, Jamison), the other wheel |
| 5.73.2a–b | `אל ההם, המרובים ביותר` | object of *yāmi*, *huvé*, against Zurich's nominative (the forms are identical) |
| 5.73.5d | `את השרב חוסמים, מן הלהט` | *ghr̥ṇā́ḥ* acc. pl. |
| **5.74.4** *paurá* | `פַּאוּרָה … (אתם) הפַּאוּרָה, לפַּאוּרָה` | the name three times; the pun on *purú* only in the note; 4c–d is a truncated clause and left so |
| 5.74.5d *r̥ṇvé* | `הוא נע` | 3 sg. (Geldner, Griffith), **against Zurich's** 1 sg. |
| 5.74.1b | `(בני) השמים` | Geldner, Jamison |
| 5.75.4b *vā́ṇīcī* | `*המקהלה (?)*` | a hapax, from *vā́ṇī* `מקהלה` |
| 5.75.7c *aryayā́* | `*מעבר אף (לסחיטות) של הָאָרִי (?)*` | read *aryá ā́* (Renou, Jamison) with 4.29.1c |
| 5.76.1a | `זורח אַגְנִי, פני השחרים` | nominative apposition (Griffith), **against Zurich's** accusative (Geldner, Grassmann) |
| 5.77.1b *gŕ̥dhra* | `הקמצן החמדן` | the adjective; "vulture" (Geldner) in the note |
| 5.77.1d *pūrvabhā́jaḥ* | `את נוטלי־החלק־הראשון` | the gods who receive the first share (Geldner, Jamison), **against Zurich's** nominative |
| 5.77.2c *ca* | `כשהפציעה (השחר)` | subordinating *ca* (accented verb): Geldner, Jamison |

### Open decisions for the user
- 5.72.3c: two Hebrew forms in the refrain, as in the Sanskrit, or one.
- 5.70.4b: `נשלם על` or `נהנה מ־`.

### The text on its own terms
- The narrow and the wide: Mitra's gift is room, "even out of the narrow" (5.65.4, 5.67.4).
- Putting people in line is a god's work, and the poet asks to be lined up under it (5.65.6, 5.66.6, 5.72.2).
- The gods keep their own ordinances, following them like footprints (5.67.3), and the other gods do not break them (5.69.4).
- The poet fears to pay with his body and his children for a thing another has done (5.70.4).
- The Aśvins are asked for by questions: where, with whom, to whom (5.74.1–3, 7).
- A hymn is a chariot: the poets fashion it (5.73.10) and it brings the gods (5.74.7–8).
- Two neighbouring hymns disagree: every hour is right (5.76.2–3), only the morning is (5.77.1–2).

### Key parallels
Shared motifs of cultures that never met: from the strait to the wide place, Ps 118:5 (5.65.4a); the eyes that range over the earth, Zech 4:10 (5.66.6a); kept from all harm, Ps 121:7 (5.67.3d); "sing to", Ps 96:1 (5.68.1a); hills that run with milk, Joel 4:18 (5.69.2b);
evening, morning and noon, Ps 55:18 (5.69.3a); the fathers' sour grapes, Ezek 18:2 (5.70.4b); rule over all, Ps 103:19 (5.71.2b); a god near or far, Jer 23:23 (5.73.1a); "where is he", 2 Kgs 2:14 (5.74.1a); back to the days of youth, Job 33:25 (5.74.5c);
on eagles' wings, Exod 19:4 (5.74.9d); "hear when I call", Ps 27:7 (5.75.1e); "do not hide your face", Ps 27:9 (5.75.7b); morning and night, Ps 92:3 (5.76.3c); he comes from the mountain, Hab 3:3 (5.76.4c); those who seek early, Prov 8:17 (5.77.1a); the lamp that goes out, Prov 13:9 (5.77.4d).
Divergences: hear, O earth, Deut 32:1 (5.66.5a); who is like you among the gods, Exod 15:11 (5.68.2c); the heaven of heavens, 1 Kgs 8:27 (5.69.1a); the guests under the tree, Gen 18:4 (5.72.1c); the wheels taken off, Exod 14:25 (5.73.3b); the sun as bridegroom, Ps 19:6 (5.73.5a);
Sarah's laughter, Gen 18:12 (5.74.5d); waking the dawn, Ps 57:9 (5.76.1b); the evening lamb, Num 28:4 (5.77.2b).

### Proposals for the shared renderings
- **Formulas for §8:** 5.75.1–9e; 5.75.7ab (for 5.78.1ab); 5.66.3a (for 5.86.4a); 5.72.1–2c, with 3c apart.
- **Names (by hand):** Paura `פַּאוּרָה`; Dhiṣaṇā pl. `הדְּהִישַׁנוֹת`; Cyavāna, Sūryā, Atri as §11.16; *rudrā* du. `הרוּדְרָה`.
- **New words, Mitra and Varuṇa:** *śréṣṭhavarcas* `שזוהרו מעולה`; *cetúna* `קשב`; *prá* √*tūrv* `גבר קדימה`; *sapráthastama* `הנרחב ביותר`; *tvóti* `נעזר בך`; *gopīthá* `משמר`; *r̥tápeśas* `שעיטורו סדר`; *ávihruta* `בלתי מעוקם`; *pūtádakṣas* `שכשרונו טהור`; *śravaeṣá* `בקשת התהילה`;
  *jrayasāná* `מתפשט`; *īyacakṣas* `שעינו נוסעת`; *bahupā́yya* `השומר על רבים`; *báṭ* `נכון`; *máhikṣatra* `ששלטונו גדול`; *vr̥ṣṭídyav* `ששמיו גשם`; *rītyàp* `שמימיו זורמים`; *dā́numant* `בעל־הנטף`; *purūrú* `לרוחב רב`; *adruhvan* `שאינו משקר`; *sutrātrá* `מחלץ טוב`; *ádbhutakratu* `שרצונו נפלא`; *tánas* `צאצא`.
- **New words, the Aśvins:** *purubhū́tama* `המרובה ביותר`; *dáṃsas* `מעשה־פלא` (*dasrá* `עושה־הפלאות`); *varasyā́* `בקשת המבחר`; *tuvíṣṭama* `העצום ביותר`; *ātáp* `להט`; *cétas* `קשב`; *yayí* `נוסע`; *saṃtaní* `המולה`; *madhūyú* `שוחר־הדבש`; *yāmahū́tama* `הנקרא־למסע ביותר`; *mr̥ḷayáttama* `הרחמן ביותר`;
  *kú* `איפה` (*kúha*, *kvà* `היכן`); *manāvasu* `שטובו שקידה`; *gr̥bhītátāti* `אחיזה`; *vipravāhas*, *síndhuvāhas* `נישא־הנלהבים`, `נישא־הנהרות`; *carkr̥tí* `הזכרה`; *kárhi cid* `מתי שלא יהיה`; *pŕ̥c* `מזיגה`; *vasuvā́hana* `מוביל־הטוב`; *híraṇyavartani* `שמסלולו זהב`; *suṣumná* `טוב־החסד`; *vāpuṣá* `בעל־המחזה`;
  *bodhínmanas* `שמחשבתו ערה`; *rúśatpaśu* `שבהמותיו זוהרות`; *saṃgavá* `שעת איסוף־הפרות`; *sāyám* `בערב`; *vánīyas* `הזוכה יותר`; *híraṇyatvac* `שעורו זהב`; *mádhuvarṇa* `שצבעו דבש`; *vā́taraṃhas* `שמרוצתו רוח`; *ánūrdhvabhās* `שזיוו אינו זקוף`.
- **Splits by sense:** √*bhuj* 2 `נשלם` (5.70.4b) / `ניזון`; *samyáñc* adverb `במשותף` / `פונה זה אל זה`; *paurá* the name / `הממלא` (2.11); *gŕ̥dhra* `חמדן` / `עיט`; √*yam* `ריסן` / `הושיט`. **Collisions:** *ātáp*, *tápas* `להט`; *gr̥há*, *duroṇá* `בית` (5.76.4b); *cetúna*, *cétas* `קשב`.
- *dákṣa* is spelled `כשרון` here, as in Books 7, 3, 4 and RV 5.29; part 8 has `כישרון` (5.62.5c): one spelling for the consistency pass.

### Progress log
- Drafted 5.65 → 5.77, own lines first, each hymn saved. The word notes were generated from the Zurich tags and re-read one by one; every departure from a tag is stated at the word.
- Pass (a): accusatives and nominatives that read as addresses (5.67.1b, 5.73.6c, 5.75.1b, 8c); bare vocatives given `(אתם)`. Pass (b), by script both ways: the splits and collisions above. Pass (c): imperatives vocalized (`שִׁמְעוּ`, `שְׁבוּ`, `דְּאוּ`).
- `verify RV5.65-77 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### Review (reviewer 9)
All 295 pādas compared with the Sanskrit and the Zurich morphology; by script: every word note against its Zurich tag (1,063 words) and against its line, every quotation with a
translator's name against that translator's stanza, every cross-reference to a translated line, and the lemmas both ways against Books 7, 2, 3, 4 and RV 5.1–5.64. Jamison's commentary V.65–V.77 read whole.
**4 `>` lines changed: 3 in this part and 5.62.5c.** Where this table differs from the sections above, it replaces them.

| Line | Before → after | Why |
|---|---|---|
| **5.75.7b** (= 5.78.1b) | `אַל תחדלו לערוג!` → `אַל תערגו הרחק (מאיתנו)!` | *mā́ ví √ven* is the same phrase as 5.31.2a and 5.36.4d, `אל תערוג הרחק (מאיתנו)`; "cease" is not in the text |
| 5.75.9a | `הייתה שַׁחַר` → `נִהְיתה שַׁחַר` | *ábhūd uṣā́* as 7.79.3a (and 7.76.2c) |
| 5.77.4b | `יעניק` → `(ו)יעניק` | *rárate* is accented, so it is still in the relative clause of 4a; the main clause begins at 4c |
| 5.62.5c | `מחזיקי־הכישרון` → `מחזיקי־הכשרון` | the corpus spelling of *dákṣa* (as the coordinator asked) |

- **Fixed strings, confirmed:** 5.75.1–9e `בעלי־הדבש, שִׁמְעוּ את קריאתי!` (*śrutam* is an imperative; the indicative tag is corrected at the word); 5.66.3a `אתכם, בבקשת המרכבות,`; **5.75.7ab is now**
  `אַשְׁוִינִים, לכאן בּוֹאוּ; / נָאסַטְיָה, אַל תערגו הרחק (מאיתנו)!`; 5.72.1c = 2c.
- **5.72.3c *sadatām* is really 3rd person dual** (Zurich, Geldner, Grassmann, Renou, Jamison after Oldenberg; 3a–b has the nominatives and *juṣétām*; the same form is `יֵשְׁבוּ` in 7.42.5c). Only Griffith has "Sit". Two Hebrew forms stay.
- **5.70.4b `נשלם` is right:** Grassmann puts *bhujema* here, in 7.52.2c, 7.88.6c and 4.3.13d under one sense, "büssen"; so also Jamison, Geldner, Renou. Griffith's "enjoy" stays in the note, with Grassmann added.
- **Copies checked character for character:** 5.76.5 = 5.77.5 = F21–F21d; 5.76.4c = 5.43.11a; 5.67.3b = 4.55.10b; 5.67.3d = 5.52.4d; 5.71.2c = 7.94.2c; 5.71.3c = 4.49.5c; 5.76.3b = 5.69.3b.
- **Against Zurich, confirmed:** 5.73.2ab (accusatives with *yāmi*, *huvé*), 5.74.5d (3 sg.), 5.76.1a (nominative apposition; Geldner takes an object, said in the note), 5.77.1d (accusative: Geldner, Jamison); each is said at the word.
- **Intros:** 5.65 (title and text: Mitra "will win", a subjunctive, not "wins"), 5.73 (Atri "will perceive" and "will roll", subjunctives), 5.75.
- **Checked and kept:** 5.65.4–6; 5.66.1–6; 5.67; 5.68.4–5; 5.69.1–2; 5.70.2–3; 5.73.1–10; 5.74.1–10 (the *paurá* pun is only in the note; 4c–d is left truncated); 5.75.2, 4, 7c; 5.76.1–3; 5.77.1–3 (the negations of 2b are two: "not in the evening", "unwelcome"). No §7.4 words.

**For the coordinator:** (1) formulas for §8: 5.75.1–9e, 5.75.7ab (new wording), 5.66.3a, 5.72.1c = 2c. (2) `כישרון` stands also in 5.38.4a, 4b and 5.43.5b → `כשרון`; and in renderings §11.64 (*dhr̥tádakṣa*).
(3) 4.3.13d `אל נא ניזון מכשרון של חבר` has the same *mā́ … bhujema*: align → "pay for".

## RV5.78–5.87 (part 10: the last Aśvin hymn, the man in the tree and the birth charm 5.78; Dawn 5.79–80; Savitṛ 5.81–82; Parjanya 5.83; the Earth 5.84; Varuṇa 5.85; Indra–Agni 5.86; Viṣṇu and the Maruts, the cry 5.87; translator 3, Round 11 run 1)

### Scope
RV 5.78–5.87, 310 pādas (33 + 50 + 24 + 20 + 28 + 40 + 12 + 32 + 26 + 45), all drafted, three passes, built. The end of Book 5.

### Sources consulted
Zurich text and morphology, Grassmann's dictionary. **All 310 lines were formed from the Sanskrit and saved before `tr` (Griffith, Geldner, Grassmann, Renou) and Jamison's commentary V.78–V.87 were opened;** about 30 were then revised.
The comparison changed the sense in 5.79.5; 5.82.2b; 5.84.3cd; 5.85.4bd, 8a; 5.86.3cd; 5.87.1b, 3e, 7e, 8c. Renou has no 5.78 in `tr` (its header says so). Macdonell (5.83–84 in `tr`) and Elizarenkova are not cited.
Quotations with an author's name were checked by script against that author's stanza in `tr`, Jamison's file or `gra`.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| copies | 5.78.1ab = 5.75.7ab (F26, F26b); 5.86.4a = 5.66.3a (F27); 5.79.7b = 4.55.9a; 5.82.3b = 7.66.4c; 5.86.2c = 7.15.2a; 5.81.1 = SVU 2.4 | character for character, but for the punctuation at the line end |
| 5.79.6a | `שימי בהם כבוד בעל־גיבורים,` | 4.32.12c in the feminine (Dawn): the one repeated-line difference |
| **5.78.1–3c** | `כשני אווזים עוּפוּ הנה, אל הסחוטים!` | the §5.11 draft, imperative vocalized |
| 5.78.4d *śáṃtamena* | `המאושרת ביותר` | of the falcon's speed (Geldner, Grassmann); Jamison's "(help)" in the note |
| 5.78.5a, 6d | `הִפָּעֵר, אדון־היער` / `את העץ מכופפים יחד, וגם לרווחה` | *ví* √*hā*; *sáṃ ca ví ca* is both ways (Geldner), not "shattered" (Griffith) |
| **5.78.7–8** | `כך ירטוט עוברך` / `רֵד יחד עם השִּׁלְיָה!` | BAU 6.4.23 where the words agree; there *vāyu* and one long line, 7d is missing, and "come down" is 3 sg. (notes) |
| **5.79.1–10e**, **1–3d** | `טובת־הלידה, נדיבת־הסוסים!` / `אצל סַטְיַשְׁרַוַס בן וַיְיָה,` | the §5.11 drafts, unchanged |
| 5.79.5 | `נראות (לך) לנתינת־שפע, / אף הקיפו, חפצות, / נותנות …` | *dádataḥ* nominative (Geldner, Renou); Jamison's accusative in the note |
| 5.80.6b *ápsas* | `*מזרימה מטה את החזה (?)*` | Geldner's breast; Grassmann's veil, Griffith's forehead in the note |
| 5.81.1b *vipaścítaḥ* | `מבין־ההשראה` | genitive, as SVU 2.4 (Zurich, Renou), against Geldner and Jamison (the poets) |
| 5.81.3c–d | `– הוא אֵטַשָׁה –` | a parenthesis; Jamison's split of the two objects in the note |
| 5.82.1d *túra* | `*הגובר (?)*` | not settled |
| 5.82.4b *sāvīḥ* | `תאיץ` | a wish (Geldner); Jamison: recent past |
| 5.82.4c, 5b | `הָאֵץ הלאה` | the use of these verses in later rite is **not** said: no source on disk says it |
| 5.83.7–8 | `הנאד המותר, הפונה מטה` / `החבית … שְׁאַב מעלה, צוֹק מטה` | *dŕ̥ti*, *kóśa* as in 7.101–103 |
| 5.83.10b *ákar* | `עשית` | 2 sg. with the stanza, **against Zurich's** 3 sg. |
| 5.84.2 | `(את) הנודדת לרווחה` / `*המעביר (?)*` | Jamison reads a "wobbler" and a riddle: note only |
| 5.84.3cd | `כאשר ברקי עננך, / גשמי השמים, ממטירים` | one verb for both (Jamison); Geldner supplies "flash" |
| **5.85.2** | seven pairs, `שם` only in 2d | 2a has its own verb (`פרש`), six pairs hang on 2d (Geldner, Renou, Jamison) |
| **5.85.4b** | `כאשר וַרוּנָה חפץ בנחלב – אז, אכן!` | *ā́d ít* as a whole, cut-off clause (Jamison) |
| **5.85.4d, 7d, 8c** √*śrath* | `מַתִּירִים (עצמם)` / `הַתֵּר` / `מוּתָּרִים` | one root three times; 4d is middle |
| 5.85.5c–d | `במידה … מדד` | *mā́na*, √*mā* |
| 5.85.8a | `מה ש(רימינו), כמו שהמהמרים רימו במשחק` | the Sanskrit's frame ("we") is not said: added in brackets |
| 5.85.8b | `או מה שאכן אמת, וגם מה שאין אנו יודעים` | two clauses (Renou's syntax); "whether we know it or not" (Geldner, Jamison) in the note |
| 5.86.3cd | italics, `(?)` | opaque also to Jamison; `(בבקשת)` from 4a |
| **5.87.1–9b** *evayā́marut* | `המַרוּטִים הולכי־המסלול!` | **confirmed by Jamison's V.87**: an exclamation with no syntax, about the Maruts, built on 5.41.16; one string in all nine, after a dash. Geldner's nominal sentence about Viṣṇu in the note |
| 5.87.1b *girijā́* | `יליד ההר` | Viṣṇu (Geldner, Jamison), not the thoughts (Grassmann, Renou) |
| 5.87.1d, 3c, 7e | `*שחיפושו מזהיר (?)*`, `הזריז`, `*שעוונם … נפלא (?)*` | rare words, literal; the proposals in the notes |
| 5.87.8c | `של וִישְׁנוּ הגדול, (אתם) שווי־הכעס` | Viṣṇu's men (Geldner); Oldenberg's "with Viṣṇu" in the note |

### Open decisions for the user
- 5.85.8b: "what is true and what we do not know", or "whether we know it or not".
- 5.85.4d: the heroes loosen themselves, or the clouds.

### The text on its own terms
- Birth runs through 5.78: a woman's cry, a tree told to open like a womb, and then the charm itself; the child moves like wind, wood and sea.
- Dawn may outstay her hour, and the sun would then scorch her like a thief (5.79.9).
- She is a woman who knows her own body and stands up to be seen (5.80.5).
- A god is his root: Savitṛ, the Impeller, is asked to impel things toward us and away from us (5.82.4–5).
- The storm is also a judge: it strikes trees, demons and evil-doers with one verb, and the guiltless runs too (5.83.2). The hymn thanks it and asks it to stop (5.83.10).
- Varuṇa's wonders are a surveyor's (the sun as his measure) and a riddle (the sea that does not fill). **The end asks for loosening, not more:** the hymn has no word for confessing or forgiving, and neither has our apparatus.

### Key parallels
Shared motifs of cultures that never met: called from the lowest pit, Lam 3:55 (5.78.4a); drawn from the belly, Ps 22:10 (5.78.9c); the laws of heaven, Job 38:33 (5.80.4c); the wicked shaken out at dawn, Job 38:13 (5.80.5c); new every morning, Lam 3:23 (5.80.6d); waters by measure, Job 28:25 (5.81.3d);
rule over all, Ps 103:19 (5.81.5c); a law not passed, Ps 148:6 (5.82.2c); the keeper who does not sleep, Ps 121:4 (5.82.8b); rain that makes the earth bear, Isa 55:10 (5.83.1d); winds as messengers, Ps 104:4 (5.83.3b); thunder as a roar, Job 37:4 (5.83.3c); the waterskins of heaven, Job 38:37 (5.83.7c); the rain held back, Gen 8:2 (5.83.10a);
the earth not to be moved, Ps 104:5 (5.84.3a); lightnings for the rain, Ps 135:7 (5.84.3d); the earth beaten out, Isa 42:5 (5.85.1d); water bound in clouds, Job 26:8 (5.85.3b); heaven covered with clouds, Ps 147:8 (5.85.4c); **who measured, Isa 40:12 and Job 38:5 (5.85.5d); the sea is not full, Qoh 1:7 (5.85.6d)**;
near to those who call, Ps 145:18 (5.86.4d); lightning out of the fire, Ezek 1:13 (5.87.3d); he comes out of his place, Mic 1:3 (5.87.4a); greatness without end, Ps 145:3 (5.87.6a).
Divergences: the sea out of the womb, Job 38:8 (5.78.8b); counting the months, Job 39:2 (5.78.9a); commanding the morning, Job 38:12 (5.79.9b); the sun risen on the thief, Exod 22:2 (5.79.9c); a lamp to my feet, Ps 119:105 (5.80.2b); like the dawn, Song 6:10 (5.80.6b); wrapped in light, Ps 104:2 (5.81.2a);
frightened with dreams, Job 7:14 (5.82.4c); breaking cedars, Ps 29:5 (5.83.2a); has the rain a father, Job 38:28 (5.83.6d); valleys and hills, Isa 40:4 (5.83.7d); rain on the desert, Job 38:26 (5.83.10b); the earth hung on nothing, Job 26:7 (5.84.1b); undo the bands, Isa 58:6 (5.85.7d); hidden errors, Ps 19:13 (5.85.8b);
years without end, Ps 102:28 (5.86.5a); the earth quaked, Ps 68:9 (5.87.7c). Jonah and Ps 51, 130 were weighed and left out.

### Proposals for the shared renderings
- **Formulas for §8:** 5.78.1–3c; 5.79.1–10e; 5.79.1–3d; 5.87.1–9b (the end of the line). F26, F26b, F27 are now copied.
- **Names (by hand):** Sunītha `סוּנִיטְהָה`, Śaucadratha `בן שׁוּצַ'דְרַתְהָה`, Vāyya `בן וַיְיָה`; Aryaman's and Mitra's man `איש־אַרְיַמַן`, `איש־מִיטְרָה`.
- **New words, 5.78–82:** *hariṇá* `צבי`; *r̥bī́sa* `נקיק`; *ákṣata* `בלי פגע`; *dáśamāsya* `בן עשרת החודשים`; *ābharádvasu* `מביא־הטוב`; *dā́manvant* `בעל־מתנות`; *surātí* `טוב־ההענקה`; *maghátti* `נתינת־שפע`; *gavyá* `של פרות`; *dyutádyāman* `זוהר־המסע`; *aruṇápsu* `אדום־המראה`; *br̥hadrathá* `שמרכבתו רמה`;
  *áprāyu* `שאינו סר`; *vyènī* `מגוונת`; *ubhayátas* `משני הצדדים`; *sarvadhā́tama* `המעמיד הכל ביותר`; *duṣvápnya* `חלום רע`; *satyásava* `שהאצתו אמת`.
- **New words, 5.83–87:** *vŕ̥ṣṇyāvant* `בעל כוח־הפר`; *káśā* `שוט`; *stanátha*, *stanayitnú* `רעם`; *írā* `מזון`; *nipādá* `עמק`; *suprapāṇá* `שתייה טובה`; *khidrá* `משא`; √*heṣ* `צהל`; *nīcī́nabāra* `שפתחו מטה`; √*rip* `רימה`; *dī́v* `משחק`; *dā́ru* `עץ`; *adábha* `שאין להונותו`; *sukhādí* `טוב־הצמידים`; *suśúkvan* `בוער`;
  *svávidyut* `שברקו משלו`; *víṣpardhas* `מתחרה`; *vímahas* `רב־הרוממות`; *sthā́raśman* `שמיתריו איתנים`; *vr̥ddháśavas* `שעוצמתו גדלה`; *adveṣás* `בלי שנאה`; *durdhártu* `שקשה לעצור אותו`.
- **Splits by sense:** *ví* √*hā* `נפער` / *úd* √*hā* `קם`; √*añc* `כופף` / `שאב`; √*kr̥ṣ* `משך` / `חרש`; √*gr̥bhāy* `אחז` (5.83.10a) / `קיבל` (2.28, 3.36, 4.4) / `תפס` (7.104.18b); *smát* `יחד` (5.87.8d) / `וגם`; *ví* √*han* `הכה לגזרים` (5.83.2a) / `הכה לרווחה` (5.85.1c). **Collisions:** *dā́ru*, *vr̥kṣá* `עץ`; *írā* `מזון`.

### Progress log
- Drafted 5.78 → 5.87, own lines first. This time the ten line files were written in one go (the drafts were ready), then filled hymn by hymn. The word notes were generated from the Zurich tags and re-read one by one; departures from a tag are stated at the word.
- Pass (a): vocatives and nominatives (5.83.6d, 5.84.1–2, 5.87.6a, 8c). Pass (b), by script both ways: the splits above. Pass (c): imperatives vocalized (`עוּפוּ`, `הִפָּעֵר`, `הָאֵץ`, `מְשׁוֹךְ`).
- `verify RV5.78-87 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### Review (reviewer 10)
All 310 pādas compared with the Sanskrit and the Zurich morphology; by script: every word note against its Zurich tag (1,220 words) and against its line, every quotation with a translator's name against that translator's stanza (32; two that the script did not match were compared by eye), every cross-reference to a translated line, the refrains, and the lemmas both ways against Books 7, 2, 3, 4 and RV 5.1–5.77. Jamison's commentary V.78–V.87 read whole.
**6 `>` lines changed.** Where this table differs from the sections above, it replaces them.

| Line | Before → after | Why |
|---|---|---|
| 5.84.1c, 1d, 2a, 2d | `(את) בעלת־המורדות`, `(את) הכבירה`, `(את) הנודדת לרווחה`, `(את) הלבנה` → `(אַתְּ) …` | vocatives; the unvocalized word read as the object marker, worst after `את האדמה,` |
| 5.87.6c *saṃdŕ̥śi* | `לעין` → `לראייה` | the word of the lemma (`לראייה` 2.13.5a, `בראייתכם` 5.74.6b) |
| 5.87.8d *daṃsánā* | `במעשה־הפלא` → `בנפלאות־המעשה` | the word of the lemma (4.33.2b, 7.69.7d, 3.3.11a, 3.9.7a); `מעשה־פלא` is *dáṃsas* (5.73) |

- **Fixed strings, confirmed identical:** 5.78.1–3c; 5.79.1–10e; 5.79.1–3d; 5.87.1–9b (nine copies of the cry, always after a dash); and the copies in the first row of Decisions.
- **BAU 6.4.23 and SVU 2.4 compared:** 5.78.7c is identical, 7ab have the same words in another order (there they are one line; the note now says so); 8d is 2nd person where BAU has the 3rd. 5.81.1 is identical to SVU 2.4a–b.
- **Against Zurich, confirmed:** 5.83.10b *ákar* is 2 sg. (all the other verbs of the stanza are, and so Griffith, Geldner, Grassmann, Renou); said at the word.
- **Intros:** 5.78 (the child is asked to stir and to come out, not said to do it), 5.83 (the levelling of heights and valleys is a second request, not a result), 5.87 (*paprathe* is past).
- **Notes:** 5.78.1b (the gloss of √*ven* as in 5.75.7b), 78.4c (Jamison's later wording added), 78.9d (the footnote said that the mother survives; the line only calls her living), 85.7d (the loosening is asked, not told). `תהלים` → `תהילים` in 16 references, as in the rest of the book.
- **5.85, checked for what it does not say:** lines, notes, headings and intro have no word of confession, forgiveness or sin; *ā́gas* is `אשמה`, and the verbs are only "loosen" (7d) and "unharness" (8c). "Sin" stands only inside the quotations at 5.87.7e.
- **Checked and kept:** 5.78.4 (the instrumentals), 5–6, 7–9; 5.79.5 (*dádataḥ* with "the throngs"), 9–10; 5.80; 5.81.2–5; 5.82.4–9; 5.83.1b, 3–4, 6–8, 10; 5.85.1c–d, 2, 3–4 (the cut-off 4b, the middle 4d), 5–6 (Varuṇa is the measurer; both negations), 7 (the accusatives as `כלפי`), 8 (`(רימינו)`; 8b as two clauses, the alternative in the note); 5.86.3, 5; 5.87 (Viṣṇu: 1a–b, 4, 5a–b, 7d, 8c; the rest the Maruts).
- **Splits, recorded:** *mitryá* `איש־מִיטְרָה` (5.85.7a, beside `איש־אַרְיַמַן`) / `איש־הרעות` (2.6.7c); *śithirá* `מותר` (5.85.8c, for the √*śrath* play) / `רפוי` (7.45.2a, 7.71.5d); *ámavant* `בעל־אימה` / `בהסתערות` (5.58.1c). **Collision:** *kóśa*, *kávandha* `חבית` (5.83.8a, 5.85.3a).

**For the coordinator:** (1) formulas for §8: the four strings above. (2) 5.81.1 is a copy of SVU 2.4, and so it has two words that are not the Rigveda's: *br̥hatáḥ* `הגדול` (the lemma is `רם`) and *vayunāvíd* `יודע הדרכים` (*vayúna* is `מנהג`). If they are aligned, both files must change together.

## Consistency pass (Round 11 run 1)
One Hebrew per lemma across Books 7, 2, 3, 4 and 5 (★), on the model of Book 4's pass. **Compared, by scratch scripts that import `vedic_tools` once:** every word of
the five books (12,348 pādas; the Zurich lemma with its homonym number tied to its word note – all of Book 5's words, all but 29 of the older books'), its Hebrew reduced to stems:
(1) lemma → Hebrew by part and by book (357 lemmas in a loose pass, then every Book-5 rendering shared by less than a third of the older occurrences), (2) Hebrew → lemmas (the words new
in Book 5 against all, and against each other across the three translators), (3) spelling, hyphens and vocalized names, (4) every pāda of Book 5 against every pāda of the five books that shares
its words. The candidates were read by eye with the Sanskrit; most were inflection, preverbs or recorded splits. Then the built `translation.rtl.md` was read once from beginning to end.
The three translators agree closely: the drift was in vocalization, a few particles and verbs, and the gender of the sun. **81 `>` lines changed in Book 5** (9 in wording, 21 in spelling, 51 only
vocalized), **56 in the older books** (Book 7: 23, Book 2: 9, Book 3: 5, Book 4: 19), each with its פירוק and the notes that quote it. `verify RV5 --strict` and `verify RV7 RV2 RV3 RV4`: 0 problems
(the listed repeated-line differences are the known ones); `check_bible_quotes.py` on every changed file: 0. Where this section differs from the sections above, it replaces them.

**The ruling on *kīrí* / *kīrín*: `דל`; only 5.52.12b `מזמר`.** Geldner ("der Arme", "mit dem bloßen Herzen"), Monier-Williams' supplement ("humble, poor", with 5.52.12 as the one exception) and
Jamison ("the contexts, esp. the fact that it is regularly followed by cid ‘even’ and often refers to a person receiving divine aid despite his condition, favor the latter", on 5.52.12) against Grassmann's
"Sänger" (and EWA). At 5.52.12b she grants that "weak, poor" "fits our context less well": the Maruts are rich and chant in the pāda before. The alternative stands in one note at each line; the full note is at 7.21.8a.

| Line | Before | After | Why |
|---|---|---|---|
| 7.21.8a | `אף הדל (?)` | `אף הדל` | *kīrí* |
| 7.97.10c = 7.98.7c | `אף למזמר` | `אף לדל` | *kīrí*; 7.97's intro too |
| 7.100.4c | `יציבים הם מזמריו, האנשים` | `יציבים הם אנשיו הדלים` | *kīráyo jánāsaḥ* |
| 2.12.6b | `הנזקק, המזמר` | `הנזקק, הדל` | *kīrí* |
| 5.4.10a; 5.40.8b | `בלב מזמר`; `בקידה מזמרת` | `בלב דל`; `בקידה דלה` | *kīríṇā*: Geldner "bloß" in both |
| 5.77.4d | `יגבר נא … על` | `יעבור נא … על` | *tuturyāt* is `יעבור נא` in 5.15.3c; `גבר` is √*sah*'s |
| 5.79.5a | `כי גם כאשר` | `כי אף כאשר` | *cid* `אף` (4.12.4a the same *yác cid dhí te*); `גם` is *utá*'s and *ca*'s |
| 5.87.2b | `קדימה, בידיעה, מדברים` | `בידיעה מכריזים` | *prá* √*brū* `הכריז` (5.29.13d, 5.42.6b, 2.42.1a, 3.54.10a, 4.42.7b); `דיבר` is √*vad*'s |
| 5.40.6c, 7a, 9c; 5.27.6d | `החבויה`, `הזאת`, `אותה`; `שאינה מזדקנת` | `החבוי`, `הזה`, `אותו`; `שאינו מזדקן` | the sun is masculine (*sū́rya*) as in 5.45, 5.63 (§11.64); title, headings, notes and intro of 5.40, the head too |
| 7.31.8b | `המתלווה` | `הנוסעת־יחד` | *sayā́van* (5.35.7c) |
| 7.98.4c | `נגד הגדודים (החוסמים)` | `נגד הפלוגות` | *vŕ̥taḥ*, plural |
| 7.58.6a; 4.32.10a | `נאמר`; `נאמר לך – קדימה – את הגבורות` | `הוכרז`; `נכריז את הגבורות שלך` | *prá* √*vac* |
| 2.12.8c; 2.23.3b | `שעלו על מרכבה`; `אתה עולה על` | `העומדים על מרכבה`; `אתה עומד על` | *ā́* √*sthā* + *rátham*, the construction of 3.44.1d; 2.23's intro too. 3.61.6b (*ródasī … asthāt*) is another construction: kept |
| 4.3.13d | `אל נא ניזון מכשרון` | `אַל נשלם על כשרון` | *mā́ … bhujema*, as 5.70.4b, 7.52.2c, 7.88.6c (Grassmann, "büssen", all four) |
| 4.33.10d; 4.19.7a; 4.41.4b | `כמבקשים שלום`; `מעיינות`; `עזים` | `כמבקשי־מנוחה`; `מבועים`; `(אתם) העזים` | √*kṣemay*; *nabhanū́*; the vocative |
| 40 lines of Books 7, 2, 3, 4 | `עצמה` in every form | `עוצמה`, plene | *śávas*, *śavasín*, *śavasāná*, *abhíṣṭiśavas*; never the pronoun |

**Mechanical, Book 5.** *Imperatives that read as a past or as another word, vocalized:* `הָבֵא` (18 lines: "the next one"; the refrain F18 in all ten copies), `הַעֲבֵר`, `הָאֵר`, `הַבְרַח`, `נִסְכוּ`, `מַלְּאוּ`,
`הַעֲנֵק`, `עֲשֵׂה` (5.18.5d, 28.3c), `זְבַח`, `הַעֲמִידוּ` (5.22.2b = 26.7c), `הוֹשֵׁט`, `הַחֲזִיקוּ`, `פָּאֲרוּ`, `בַּחֲרוּ`, `זְכֵה`, `סַחֲטוּ, בַּשְּׁלוּ`, `הָסֵר`. *Traps:* the prohibitive `אַל` (7 lines of parts 4–6; parts 7–10 had it), `לַחָסוּת`
(5.17.5c; 2.34.14c), `שַׁחַר` (5.1.1b, 3.8a, 45.1b). *Names:* `וְוַרוּנָה` (3 lines; `וַורוּנָה` was wrong), `הַוַּסוּ`. *Spelling:* `הכל` (the usual form of the older books), `בן התמותה` without a maqaf, `מאיתנו`,
`יום יום`, `נאמן הסדר`, `נשק־הקטל`, `שאינן־נכשלות` (*asrídh*; `שאינו נכשל` is *ámr̥dhra*'s).

**Names, intros, head.** The names written by hand agree inside Book 5 and with Books 7, 2, 3, 4, vowels included; no other name changed. Titles are in one style. Intros: gods' words and names vocalized
throughout (`הָאֵל`, `הָאֵלִים`, `האַנְגִּירַס`, `הרַקְשָׁסִים`); 5.4 (a promise told as a fact), 5.30 (`אל המשכן`), 5.51 ("in every line": it is 17 times), 5.56 (the lines say "with the Maruts", not that she travels), the head
(the sun is "pierced", not "struck").

**Splits kept:** √*tur* `עבר על` / *prá* √*tūrv* `גבר קדימה` (5.65.4c); *smát* `וגם` with a person beside it / `יחד` with *daṃsánā* (5.87.8d); √*mā* 2 `געה` of cows / `המה` of heaven (5.59.8a); √*aj* `נהג` / `גירש`; √*ji* `ניצח` / `זכה ב־`;
*pū́rva*, *padá*, √*sthā*, √*i*, √*dhā* and √*muc* by preverb; and those of §11.57–§11.66.
**Collisions kept:** *ákūpāra* `שאין לו גבול (?)` / *vícarṣaṇi* `שאין לו גבול` (both "boundless"; a hapax with its mark); `דל` *kīrí* / *phalgvà* (4.5.14a, of speech), beside `דלות` *ámati*; √*ūh* / √*tuj* `דחק`; *cákṣaṇa* / *amáti* `מראה`; one-root
pairs (*śubhrí* / *śubhrá*, *devátāt* / *devátāti*); the older ones (√*van* / √*san* `זכה`).
**Near-repeated pādas:** the pairs with less shared Hebrew than shared Sanskrit (176) read: the difference is in the source, but for the first two proposals below.

**Proposals for the older books (not in this pass's list, so not changed):**
- 3.14.5a, 3.32.2b, 3.35.1d *rarimā́* `העננו` → `הענקנו` (5.43.3d): a slip, not a Hebrew word in this sense.
- 4.53.2b *práti muñcate kavíḥ* `לובש` → `עוטה` (5.81.2a the same words; 2.17.2d, 7.59.8c, 5.55.6b); `לבש` is √*vas* 2's.
- *bráhmaṇas páti* `אדון הנוסח` in 7.41.1c, 7.44.1c, 7.97.3b, 9a → `בְּרַהְמַנַסְפַּתִי` (§3.1, §5.6; 5.46.3c).
- 2.28.9b *mā́ … bhojam* `אֶזּוֹן`: Grassmann has it under "büssen" too ("pay for"), with the four lines above.
- The prohibitive *mā́* is a bare `אל` in 53 lines of Books 7, 2, 3, 4 → `אַל`. The sun is feminine in 2.24.9d, 4.25.4b, 7.104.24d.
- For `renderings.md`: *kīrí* (§11.57), *śávas* `עוצמה` (§5.5 has `עָצְמָה`), F18 written `הָבֵא`, *prá* √*brū* / √*vac* `הכריז`.

**Not checked:** fidelity line by line (the ten reviews did it); the rank-3 translations and Jamison beyond *kīrí* and the lines changed; the notes of the annotated files, except where they quote a changed line;
Books 7, 2, 3, 4 beyond the listed items; the parallels index (generated later).

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (RV5.1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4b | cákṣūṃṣīva sū́rye sáṃ caranti | כמו עיניים אל השמש, נודדות יחד; | `כֵּן עֵינֵינוּ אֶל-יְהוָה אֱלֹהֵינוּ` (תהילים קכג:ב) | equivalent | גם שם העיניים הנשואות הן תמונת ההמתנה לאל. מוטיב משותף לתרבויות שלא נפגשו; כאן העיניים הן הדימוי, והמחשבות הן שהולכות. |
| 11d | éhá devā́n havirádyāya vakṣi | הוֹבֵל הנה, לכאן, את הָאֵלִים לאכילת המנחה! | `הַאוֹכַל בְּשַׂר אַבִּירִים` (תהילים נ:יג) | divergence | כאן האלים באים לאכול, והאש היא שמביאה אותם אל הסעודה ואת הסעודה אליהם; במזמור התהילים האל שואל את השאלה כדי לשלול אותה. מוטיב משותף (הסעודה של האל), לא מקור. |

### Parallels index (RV5.2)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1b | gúhā bibharti ná dadāti pitré | בסתר נושאת, אינה נותנת לאב. | `וַתִּצְפְּנֵהוּ שְׁלֹשָׁה יְרָחִים` (שמות ב:ב) | divergence | גם שם אם מסתירה את בנה, אבל כדי להצילו; כאן אין סכנה בשורה, והמוסתר מפניו הוא האב. השוו גם את אגדת סרגון, "בסתר ילדתני" (אגדות המלכים, סרגון I.5). מוטיב משותף לתרבויות שלא נפגשו, לא מקור. |
| 4d | páliknīr íd yuvatáyo bhavanti | אפורות, אכן, צעירות נעשות. | `יָשׁוּב לִימֵי עֲלוּמָיו` (איוב לג:כה) | equivalent | שם הזקן שב לנעוריו; כאן אי אפשר לדעת אם האפורות נעשות צעירות או הצעירות אפורות. מוטיב משותף, לא מקור. |
| 6d | ninditā́ro níndyāso bhavantu | המגנים יהיו ראויים־לגינוי! | `וּמְקַלֶּלְךָ אָאֹר` (בראשית יב:ג) | equivalent | אותה מידה: הדיבור הרע חוזר אל אומרו. שם מבטיח זאת האל; כאן זו משאלה שנאמרת בכוח הנוסח. מוטיב משותף. |
| 7a | śúnaś cic chépaṃ níditaṃ sahásrād | אף את שׁוּנַהְשֵׁפָּה הכפות מן האלף | `וַיַּעֲקֹד אֶת יִצְחָק בְּנוֹ` (בראשית כב:ט) | divergence | שני בנים כפותים לזבח, ושניהם ניצלים; שם בדבר האל אל האב, כאן בידי האל שהכפות פנה אליו. התרבויות לא נפגשו: מוטיב משותף, לא מקור. |
| 7c | evā́smád agne ví mumugdhi pā́śān | כך שַׁחְרֵר מאיתנו, אַגְנִי, את החבלים, | `פִּתַּחְתָּ לְמוֹסֵרָי` (תהילים קטז:טז) | equivalent | המתפלל כאסור שקשריו הותרו. מוטיב משותף. |
| 9d | śíśīte śŕ̥ṅge rákṣase viníkṣe | הוא משחיז את שתי הקרניים, לחורר את הרקשס. | `וְקַרְנֵי רְאֵם קַרְנָיו בָּהֶם עַמִּים יְנַגַּח` (דברים לג:יז) | equivalent | הקרן כנשק; שם של שבט, כאן של האש. מוטיב משותף. |

### Parallels index (RV5.3)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1a | tvám agne váruṇo jā́yase yát | אתה, אַגְנִי, וַרוּנָה, כאשר אתה נולד; | `וּכְבוֹדִי לְאַחֵר לֹא אֶתֵּן` (ישעיהו מב:ח) | divergence | כאן אל אחד נושא בזה אחר זה את שמותיהם של אלים אחרים, והדבר הוא שבחו; שם השם והכבוד אינם עוברים לאחר. שתי תפיסות של תרבויות שלא נפגשו. |
| 7b | ádhī́d aghám agháśaṃse dadhāta | על מקלס־הרע שימו, אכן, את הרעה! | `יָשׁוּב עֲמָלוֹ בְרֹאשׁוֹ` (תהילים ז:יז) | equivalent | הרעה שבה אל עושה. כאן האלים מתבקשים לשים אותה עליו. מוטיב משותף. |

### Parallels index (RV5.4)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 9b | síndhuṃ ná nāvā́ duritā́ti parṣi | כמו נהר, בספינה – מעבר למכשולים הַעֲבֵר! | `כִּי תַעֲבֹר בַּמַּיִם אִתְּךָ אָנִי` (ישעיהו מג:ב) | equivalent | מעבר המים כתמונה של עזרת האל בצרה. כאן האל הוא הספינה והמעביר; שם הוא הולך עם העובר. מוטיב משותף לתרבויות שלא נפגשו. |
| 10d | prajā́bhir agne amr̥tatvám aśyām | בצאצאים, אַגְנִי, אלמוות אשיג נא! | `אֵין לִי בֵן בַּעֲבוּר הַזְכִּיר שְׁמִי` (שמואל ב יח:יח) | equivalent | הבן כהמשך של האב אחרי מותו. ו־ |
| 10d | prajā́bhir agne amr̥tatvám aśyām | בצאצאים, אַגְנִי, אלמוות אשיג נא! | `וְאָכַל וָחַי לְעֹלָם` (בראשית ג:כב) | divergence | שם האלמוות נמנע מן האדם; כאן הוא מתבקש, וניתן בדרך היחידה הפתוחה לבן תמותה, בילדים. מוטיב משותף, לא מקור. |

### Parallels index (RV5.5)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5a | dévīr dvāro ví śrayadhvaṃ | אֵלוֹת, דלתות, הִפָּתַחְנָה לרווחה, | `שְׂאוּ שְׁעָרִים רָאשֵׁיכֶם` (תהילים כד:ז) | equivalent | גם שם פונים אל השערים עצמם, כדי שהאל ייכנס. מוטיב משותף לתרבויות שלא נפגשו. |
| 10b | devā́nāṃ gúhyā nā́māni | את השמות הסודיים של הָאֵלִים – | `לָמָּה זֶּה תִּשְׁאַל לִשְׁמִי וְהוּא פֶלִאי` (שופטים יג:יח) | equivalent | השם האלוהי שנסתר מן האדם, גם שם ליד קורבן שעולה. כאן העמוד יודע אותו. מוטיב משותף, לא מקור. |

### Parallels index (RV5.6)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.7)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.8)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 6b | devā́ dūtáṃ cakrire havyavā́hanam | הָאֵלִים עשו לשליח, למוביל־התקרובות; | `מְשָׁרְתָיו אֵשׁ לֹהֵט` (תהילים קד:ד) | equivalent | גם שם האש בשירות האל, לצד השליחים; כאן היא השליח של כל האלים, והיא עצמה אל. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.9)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5d | úpa dhmā́teva dhámati | נופח כמו נַפָּח, | `חָרָשׁ נֹפֵחַ בְּאֵשׁ פֶּחָם` (ישעיהו נד:טז) | equivalent | אותה תמונה, החרש הנופח באש, ובשני המקומות האל קשור בה: שם הוא בורא את החרש, כאן האש הננפחת היא האל. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.10)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.11)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.12)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5a | sákhāyas te víṣuṇā agna eté | החברים האלה שלך, אַגְנִי, שונים; | `גַּם אִישׁ שְׁלוֹמִי אֲשֶׁר בָּטַחְתִּי בוֹ אוֹכֵל לַחְמִי הִגְדִּיל עָלַי עָקֵב` (תהילים מא:י) | equivalent | הקרוב שנעשה עוין. שם הוא חברו של המתפלל, וכאן חברו של האל. מוטיב משותף לתרבויות שלא נפגשו, לא מקור. |
| 5c | ádhūrṣata svayám eté vácobhir | הרעו לעצמם, אלה, בדיבוריהם, | `יָשׁוּב עֲמָלוֹ בְרֹאשׁוֹ` (תהילים ז:יז) | equivalent | הרע חוזר אל עושהו. כאן אין אל שגומל: הדיבור עצמו פוגע בדובר. מוטיב משותף. |

### Parallels index (RV5.13)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.14)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4b | ghnán dásyūñ jyótiṣā támaḥ | הורג את הדַּסְיוּ, באור – את החושך; | `וַיַּבְדֵּל אֱלֹהִים בֵּין הָאוֹר וּבֵין הַחֹשֶׁךְ` (בראשית א:ד) | divergence | שם האל מבדיל בין השניים ונותן לשניהם מקום; כאן האור הורג את החושך, כמו שהורגים אויב. מוטיב משותף (האור הראשון), בין תרבויות שלא נפגשו. |

### Parallels index (RV5.15)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.16)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.17)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.18)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.19)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.20)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.21)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.22)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.23)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.24)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3b | uruṣyā́ ṇo aghāyatáḥ samasmāt | הַרְחֵב לנו, (הרחק) מכל זומם־רעה! | `בַּצָּר הִרְחַבְתָּ לִּי` (תהילים ד:ב) | equivalent | גם שם ההצלה היא מרחב. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.25)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5c | atū́rtaṃ śrāvayátpatim | שלא עברו עליו, המשמיע את (שם) אדונו – | `בֵּן יְכַבֵּד אָב וְעֶבֶד אֲדֹנָיו` (מלאכי א:ו) | equivalent | הבן ככבודו של האב, ולצדו האדון. מוטיב משותף, לא מקור. |

### Parallels index (RV5.26)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.27)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 6d | diví sū́ryam ivājáram | כמו בשמים את השמש, שאינו מזדקן! | `וְכִסְאוֹ כַשֶּׁמֶשׁ נֶגְדִּי` (תהילים פט:לז) | equivalent | שלטון שעומד כמו השמש. שם הבטחת האל לבית דוד, כאן בקשת משורר לנדיבו. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.28)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.29)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.30)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1a | kvà syá vīráḥ kó apaśyad índraṃ | היכן הגיבור ההוא? מי ראה את אִינְדְּרָה, | `מִי-יִתֵּן יָדַעְתִּי וְאֶמְצָאֵהוּ;    אָבוֹא עַד-תְּכוּנָתוֹ` (איוב כג:ג) | equivalent | הרצון למצוא את האל במקומו. איוב מבקש לערוך לפניו משפט; כאן האל עצמו הולך אל מעונו של סוחט הסוֹמָה. מוטיב משותף לתרבויות שלא נפגשו. |
| 2a | ávācacakṣam padám asya sasvár | סקרתי מטה את עקבתו, בחשאי, | `וְעִקְּבוֹתֶיךָ לֹא נֹדָעוּ` (תהילים עז:כ) | divergence | שם דרכו של האל במים ואין עקבה; כאן המשורר מצא את העקבה והלך אחריה. מוטיב משותף. |

### Parallels index (RV5.31)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 11a | sū́raś cid rátham páritakmyāyām | אף את מרכבת השמש, בשעת המפנה, | `וַיַּעֲמֹד הַשֶּׁמֶשׁ בַּחֲצִי הַשָּׁמַיִם` (יהושוע י:יג) | divergence | השמש נעצרת למען לוחם. שם היא עומדת עד תום הקרב; כאן מרכבתה מפסידה במרוץ. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.32)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.33)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.34)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4b | yásya śakró bhrā́taraṃ nā́ta īṣate | שאת אחיו (קטל) היכול – אין הוא נמלט ממנו; | `הֵן יִקְטְלֵנִי לֹא (לוֹ) אֲיַחֵל` (איוב יג:טו) | divergence | אדם מול אל שהורג. באיוב האדם מדבר, ומבקש להוכיח את דרכיו; כאן המשורר מספר על האל, והאיש אינו אומר דבר. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.35)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.36)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1c | dhanvacaró ná váṃsagas tr̥ṣāṇáś | כשור־בר (?) הנודד־במדבר, צמא, | `כְּאַיָּל תַּעֲרֹג עַל אֲפִיקֵי מָיִם כֵּן נַפְשִׁי תַעֲרֹג אֵלֶיךָ אֱלֹהִים` (תהילים מב:ב) | divergence | שם האדם צמא אל האל; כאן האל הוא החיה הצמאה, והאדם נותן לו לשתות. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.37)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3a | vadhū́r iyám pátim ichánty eti | הכלה הזאת הולכת, מבקשת בעל | `וְהוּא כְּחָתָן יֹצֵא מֵחֻפָּתוֹ` (תהילים יט:ו) | equivalent | אם הבעל כאן הוא השמש, כפי שמציעה ג'מיסון, שתי השירות מתארות אותו כחתן במסע. מוטיב משותף, לא מקור; השורה עצמה אינה אומרת מיהו. |

### Parallels index (RV5.38)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5c | índra syā́ma sugopā́ḥ | אִינְדְּרָה, נהיה נא בעלי רועה טוב, | `יְהוָה רֹעִי לֹא אֶחְסָר` (תהילים כג:א) | equivalent | האל כרועה. כאן המילה *sugopā́* "שיש לו רועה טוב" (*gopā́*, שומר הפרות). מוטיב משותף לשתי תרבויות של בעלי עדרים, שלא נפגשו. |

### Parallels index (RV5.39)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1d | ubhayāhasty ā́ bhara | בשתי הידיים הָבֵא! | `פּוֹתֵחַ אֶת יָדֶךָ וּמַשְׂבִּיעַ לְכָל חַי רָצוֹן` (תהילים קמה:טז) | equivalent | היד הפתוחה של האל הנותן. מוטיב משותף; כאן המבקש דורש את שתי הידיים. |

### Parallels index (RV5.40)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5b | támasā́vidhyad āsuráḥ | בחושך נקב, בן האַסוּרָה – | `וְהֵבֵאתִי הַשֶּׁמֶשׁ בַּצָּהֳרָיִם וְהַחֲשַׁכְתִּי לָאָרֶץ בְּיוֹם אוֹר` (עמוס ח:ט) | divergence | חושך על השמש באמצע היום: שם האל מביא אותו, כאן יריב פוגע בשמש. מוטיב משותף לתרבויות שלא נפגשו. |
| 8c | átriḥ sū́ryasya diví cákṣur ā́dhāt | אַטְרִי את עין השמש בשמים שם; | `וַיִּתֵּן אֹתָם אֱלֹהִים בִּרְקִיעַ הַשָּׁמָיִם לְהָאִיר עַל הָאָרֶץ` (בראשית א:יז) | divergence | המאורות מושמים בשמים: שם האל, ובפעם הראשונה; כאן אדם, כוהן, שם בשמים את עין השמש אחרי שנמצא. מוטיב משותף, בלי קשר בין הטקסטים. |

### Parallels index (RV5.41)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 15a | padé-pade me jarimā́ ní dhāyi | בכל עקבה ועקבה מונחת לי הזקנה, | `וְעַד זִקְנָה אֲנִי הוּא וְעַד שֵׂיבָה אֲנִי אֶסְבֹּל` (ישעיהו מו:ד) | equivalent | אֵל שמבטיח זקנה. כאן היא מונחת לפני האדם, צעד אחר צעד, בידי אלה שומרת. מוטיב משותף לתרבויות שלא נפגשו. |
| 17e | jarā́ṃ cin me nírr̥tir jagrasīta | אף את הזקנה שלי תזלול נא האֲבַדּוֹן. | `נִבְלָעֵם כִּשְׁאוֹל חַיִּים` (משלי א:יב) | equivalent | הכיליון בולע ואוכל אדם. כאן האֲבַדּוֹן מתבקשת לזלול את הזקנה. מוטיב משותף, לא מקור. |

### Parallels index (RV5.42)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2b | sūnúṃ ná mātā́ hŕ̥dyaṃ suśévam | כמו אם – את הבן שבלב, החביב; | `כְּאִישׁ אֲשֶׁר אִמּוֹ תְּנַחֲמֶנּוּ כֵּן אָנֹכִי אֲנַחֶמְכֶם` (ישעיהו סו:יג) | equivalent | אהבת אם כדימוי ליחס של אל. כאן האם היא אלה, אַדִיטִי, והבן הוא השיר. מוטיב משותף לתרבויות שלא נפגשו. |
| 6d | ná vīryàṃ nū́tanaḥ káś canā́pa | לא איש חדש, השיגו את גבורתך. | `אֲשֶׁר כָּמוֹךָ לֹא הָיָה לְפָנֶיךָ וְאַחֲרֶיךָ לֹא יָקוּם כָּמוֹךָ` (מלכים א ג:יב) | equivalent | "לא לפנים ולא לאחר מכן" כתבנית של שבח. שם על מלך, כאן על אל. מוטיב משותף. |
| 9a | visarmā́ṇaṃ kr̥ṇuhi vittám eṣāṃ | לזרימה־לכל־עבר עֲשֵׂה את קניינם של אלה | `בְּרֵעֵהוּ יַעֲבֹד חִנָּם וּפֹעֲלוֹ לֹא יִתֶּן לוֹ` (ירמיהו כב:יג) | equivalent | מי שנהנה מעבודת אחר ואינו משלם. שם הנביא מאשים מלך, כאן המשורר מבקש על שכרו שלו. מוטיב משותף. |
| 9d | brahmadvíṣaḥ sū́ryād yāvayasva | את שונאי־הנוסח, הָסֵר מן השמש! | `נֵפֶל אֵשֶׁת בַּל חָזוּ שָׁמֶשׁ` (תהילים נח:ט) | equivalent | שלא יראו את השמש: להרחיק מן השמש הוא להרחיק מן החיים. גם שם זו בקשה נגד רשעים. מוטיב משותף לתרבויות שלא נפגשו. |
| 11a | tám u ṣṭuhi yáḥ sviṣúḥ sudhánvā | שַׁבֵּחַ אותו, אשר טוב־חץ, טוב־קשת, | `יִמְחַץ וְיָדָו תִּרְפֶּינָה` (איוב ה:יח) | equivalent | מי שפוצע הוא גם מי שמרפא. רוּדְרָה בעל הקשת הוא גם אדון התרופות. מוטיב משותף, לא מקור. |
| 17a | uraú devā anibādhé syāma | ב(מקום) רחב, אֵלִים, בבלי־מעצור, נהיה נא! | `עָנָנִי בַמֶּרְחָב יָהּ` (תהילים קיח:ה) | equivalent | הצלה כמקום רחב, מצוקה כמקום צר. מוטיב משותף (גם 5.24.3b); אין כאן השפעה. |

### Parallels index (RV5.43)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 7c | pitúr ná putrá upási préṣṭhaḥ- | כמו בן בחיק האב, האהוב ביותר, | `שָׂאֵהוּ בְחֵיקֶךָ כַּאֲשֶׁר יִשָּׂא הָאֹמֵן אֶת הַיֹּנֵק` (במדבר יא:יב) | equivalent | ילד בחיק מבוגר כדימוי לנשיאה בעדינות. שם נישא עם, כאן כלי לוהט מונח על האש. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.44)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 14a | yó jāgā́ra tám ŕ̥caḥ kāmayante | מי שער – בו הפסוקים חושקים; | `וּמְשַׁחֲרַי יִמְצָאֻנְנִי` (משלי ח:יז) | equivalent | שם החוכמה אוהבת את אוהביה, ונמצאת למקדימים לקום אליה; כאן הפסוקים חושקים במי שער. בשני הטקסטים מה שמחפשים הוא האוהב, והערנות היא התנאי. מוטיב משותף לתרבויות שלא נפגשו. |
| 15a | agnír jāgāra tám ŕ̥caḥ kāmayante | אַגְנִי ער – בו הפסוקים חושקים; | `הִנֵּה לֹא יָנוּם וְלֹא יִישָׁן שׁוֹמֵר יִשְׂרָאֵל` (תהילים קכא:ד) | equivalent | האל שאינו ישן. שם הערנות היא שמירה על אחרים; כאן, על האש, היא הסיבה שבאים אליה. |

### Parallels index (RV5.45)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1a | vidā́ divó viṣyánn ádrim ukthaír | תמצא, בהתירך את סלע השמים, באמירות; | `וְדִבַּרְתֶּם אֶל הַסֶּלַע לְעֵינֵיהֶם וְנָתַן מֵימָיו` (במדבר כ:ח) | equivalent | סלע שנפתח בדיבור. שם יוצאים מים, כאן אור ופרות. מוטיב משותף לתרבויות שלא נפגשו. |
| 2d | sthū́ṇeva súmitā dr̥ṃhata dyaúḥ | כמו עמוד קבוע היטב התמצקו השמים. | `עַמּוּדֵי שָׁמַיִם יְרוֹפָפוּ` (איוב כו:יא) | divergence | שם עמודי השמים רועדים מגערה, וכאן השמים מתמצקים כעמוד קבוע. |
| 9a | ā́ sū́ryo yātu saptā́śvaḥ | הנה, יבוא השמש, בעל שבעת הסוסים, | `וַיַּשְׁבֵּת אֶת הַסּוּסִים אֲשֶׁר נָתְנוּ מַלְכֵי יְהוּדָה לַשֶּׁמֶשׁ` (מלכים ב כג:יא) | equivalent | סוסים לשמש. שם המלך מסלק אותם מן המקדש, וכאן השמש מתבקש לבוא בהם. מוטיב משותף. |
| 10d | āśr̥ṇvatī́r ā́po arvā́g atiṣṭhan | המים, שומעים, עמדו פונים הנה. | `וַיַּעַמְדוּ הַמַּיִם הַיֹּרְדִים מִלְמַעְלָה קָמוּ נֵד אֶחָד` (יהושע ג:טז) | equivalent | מים העוצרים כדי לתת מעבר. שם עובר עם, כאן השמש כספינה. מוטיב משותף. |

### Parallels index (RV5.46)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1a | háyo ná vidvā́m̐ ayuji svayáṃ dhurí | כמו רֶכֶשׁ יודע נרתמתי, מעצמי, במוט; | `אַל תִּהְיוּ כְּסוּס כְּפֶרֶד אֵין הָבִין` (תהילים לב:ט) | divergence | שם הסוס הוא מי שאינו מבין וצריך רסן; כאן הוא "יודע", ונרתם מעצמו. |
| 7a | devā́nām pátnīr uśatī́r avantu naḥ | רעיות הָאֵלִים, החפצות, יעזרו לנו, | `לְקַטֵּר לִמְלֶכֶת הַשָּׁמַיִם וְהַסֵּיךְ לָהּ נְסָכִים` (ירמיהו מד:יז) | divergence | גם שם פולחן לדמות נשית בשמים, בפי נשים וגברים; הנביא מתנגד לו, וכאן הוא חלק מן הטקס. |

### Parallels index (RV5.47)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5b | cáranti yán nadyàs tasthúr ā́paḥ | כאשר נודדים הנהרות, עומדים המים; | `כָּל הַנְּחָלִים הֹלְכִים אֶל הַיָּם וְהַיָּם אֵינֶנּוּ מָלֵא` (קהלת א:ז) | equivalent | פליאה על מים הזורמים תמיד ואינם משתנים. מוטיב משותף לתרבויות שלא נפגשו. |
| 6b | vástrā putrā́ya mātáro vayanti | בגדים לבן אורגות האמהות; | `וּמְעִיל קָטֹן תַּעֲשֶׂה לּוֹ אִמּוֹ` (שמואל א ב:יט) | equivalent | אם העושה בגד לבנה המשרת בקודש. שם אם אחת ומעיל אחד; כאן האמהות והבגדים הם כנראה ההגויות. מוטיב משותף. |

### Parallels index (RV5.48)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5c | ná tásya vidma puruṣatvátā vayáṃ | לא יודעים אנו עליו, באנושיותנו, | `הֶן אֵל שַׂגִּיא וְלֹא נֵדָע` (איוב לו:כו) | equivalent | גבול הידיעה של האדם מול האל. כאן הוא נאמר על מקור המתנה. מוטיב משותף. |

### Parallels index (RV5.49)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.50)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV5.51)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 11c | svastí pūṣā́ ásuro dadhātu naḥ | שלום ישים לנו פּוּשָׁן, האַסוּרָה; | `יִשָּׂא יְהוָה פָּנָיו אֵלֶיךָ וְיָשֵׂם לְךָ שָׁלוֹם` (במדבר ו:כו) | equivalent | אותו צירוף, "לשים שלום", בלשון של טקס. שם אל אחד ושורה אחת, וכאן אֵלִים רבים ושבע־עשרה פעמים. מוטיב משותף לתרבויות שלא נפגשו. |
| 15a | svastí pánthām ánu carema | בשלום לאורך הדרך ננדוד נא, | `לְכוּ לְשָׁלוֹם נֹכַח יְהוָה דַּרְכְּכֶם אֲשֶׁר תֵּלְכוּ בָהּ` (שופטים יח:ו) | equivalent | שלום כאיחול לדרך, בפי כוהן. מוטיב משותף. |

### Parallels index (RV5.52)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 6d | marúto jájjhatīr iva | אחרי המַרוּטִים, כמו צוחקות (?); | `הֵאִירוּ בְרָקִים תֵּבֵל; רָגְזָה וַתִּרְעַשׁ הָאָרֶץ` (תהילים עז:יט) | divergence | הברק מלווה את בוא האל בסופה. שם העולם רועד מפניו; כאן הברקים רצים אחרי האֵלִים וצוחקים. מוטיב משותף לתרבויות שלא נפגשו. |
| 9d | ádrim bhindanty ójasā | את האבן בוקעים בחוסן. | `וְרוּחַ גְּדוֹלָה וְחָזָק מְפָרֵק הָרִים וּמְשַׁבֵּר סְלָעִים` (מלכים א יט:יא) | equivalent | סופה השוברת סלעים לפני האל. כאן האֵלִים הם הסופה, והסלע נבקע בחישוק של גלגל. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.53)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1a | kó veda jā́nam eṣāṃ | מי יודע את לידתם? | `הֲיָדַעְתָּ עֵת לֶדֶת יַעֲלֵי-סָלַע` (איוב לט:א) | divergence | "מי יודע את לידתם" כשאלה שאין עליה תשובה. שם האל שואל את האדם; כאן המשורר שואל על האֵלִים. מוטיב משותף לתרבויות שלא נפגשו. |
| 6b | diváḥ kóśam ácucyavuḥ | את חבית השמים, הסיעו הנה – | `וְנִבְלֵי שָׁמַיִם מִי יַשְׁכִּיב` (איוב לח:לז) | equivalent | הגשם שמור בשמים בכלי, ומי שמטה אותו מוריד גשם. שם נבלים, כאן חבית (*kóśa*). מוטיב משותף לתרבויות שלא נפגשו. |
| 6d | dhánvanā yanti vr̥ṣṭáyaḥ | דרך המדבר הולכים הגשמים. | `לְהַמְטִיר עַל-אֶרֶץ לֹא-אִישׁ מִדְבָּר לֹא-אָדָם בּוֹ` (איוב לח:כו) | equivalent | הגשם יורד גם על המדבר. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.54)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1b | imā́ṃ vā́cam anajā parvatacyúte | את הדיבור הזה אֲקַשֵּׁט, למסיע־ההרים; | `הַמַּעְתִּיק הָרִים וְלֹא יָדָעוּ` (איוב ט:ה) | equivalent | אֵל שמזיז הרים ממקומם. כאן זה תואר קבוע של להקת הסופה (גם 3b). מוטיב משותף לתרבויות שלא נפגשו. |
| 3c | abdayā́ cin múhur ā́ hrādunīvŕ̥taḥ- | אף בתשוקת־נתינת־המים (?), לרגע, מגלגלי־הברד, | `וַיהוָה הִשְׁלִיךְ עֲלֵיהֶם אֲבָנִים גְּדֹלוֹת מִן הַשָּׁמַיִם` (יהושע י:יא) | divergence | אבני ברד כנשק של אֵל. כאן הברד בא יחד עם הרצון לתת מים, ואין אויב. מוטיב משותף לתרבויות שלא נפגשו. |
| 6b | móṣathā vr̥kṣáṃ kapanéva vedhasaḥ | את העץ תגזלו, כמו זחל, נבונים. | `קוֹל יְהוָה יְחוֹלֵל אַיָּלוֹת וַיֶּחֱשֹׂף יְעָרוֹת` (תהילים כט:ט) | equivalent | הסופה מפשיטה את העצים מעליהם. כאן הדימוי הוא זחל האוכל את העלים. מוטיב משותף לתרבויות שלא נפגשו. |
| 9a | pravátvatīyám pr̥thivī́ marúdbhyaḥ | מורדות לה, לארץ הזאת, למען המַרוּטִים; | `כָּל גֶּיא יִנָּשֵׂא וְכָל הַר וְגִבְעָה יִשְׁפָּלוּ` (ישעיהו מ:ד) | divergence | פני הארץ נערכים לקראת בואו של אֵל. שם הם מתיישרים בציווי; כאן הם כבר עשויים מורדות. מוטיב משותף לתרבויות שלא נפגשו. |
| 11a | áṃseṣu va r̥ṣṭáyaḥ patsú khādáyo | על כתפיכם כידונים, ברגליכם צמידים, | `וְכוֹבַע נְחֹשֶׁת עַל רֹאשׁוֹ` (שמואל א יז:ה) | divergence | תיאור של לוחם אבר אחר אבר (גם שם רגליים וכתפיים, בפסוק ו). שם נחושת כבדה של אדם; כאן זהב וברק של אֵלִים. מוטיב משותף לתרבויות שלא נפגשו. |
| 13c | ná yó yúchati tiṣyò yáthā diváḥ- | אשר אינו סר, כמו טִישְׁיָה, מן השמים – | `אֵיךְ נָפַלְתָּ מִשָּׁמַיִם הֵילֵל בֶּן שָׁחַר` (ישעיהו יד:יב) | divergence | כוכב ומקומו בשמים. שם הכוכב נופל; כאן הוא הדוגמה למה שאינו סר ממקומו. מוטיב משותף לתרבויות שלא נפגשו. |
| 15d | yásya tárema tárasā śatáṃ hímāḥ | אשר בתנופתו נעבור נא מאה חורפים! | `כִּי הַנַּעַר בֶּן מֵאָה שָׁנָה יָמוּת` (ישעיהו סה:כ) | equivalent | מאה שנה כמידת החיים השלמים. כאן סופרים אותן בחורפים (*hímā*). מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.55)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5a | úd īrayathā marutaḥ samudrató | מעלה אתם מניעים, מַרוּטִים, מן הים, | `הַקּוֹרֵא לְמֵי הַיָּם וַיִּשְׁפְּכֵם עַל פְּנֵי הָאָרֶץ` (עמוס ה:ח) | equivalent | האל מעלה מים מן הים ומוריד אותם כגשם. מוטיב משותף לתרבויות שלא נפגשו. |
| 7a | ná párvatā ná nadyò varanta vo | לא ההרים, לא הנהרות יחסמו אתכם; | `הַיָּם רָאָה וַיָּנֹס; הַיַּרְדֵּן יִסֹּב לְאָחוֹר` (תהילים קיד:ג) | divergence | הרים ונהרות אינם עוצרים את האל. שם הם נסים; כאן נאמר רק שאינם חוסמים. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.56)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3b | mádanty ety asmád ā́ | מתבסמת, הולכת היא מאיתנו; | `נוֹעַ תָּנוּעַ אֶרֶץ כַּשִּׁכּוֹר` (ישעיהו כד:כ) | divergence | הארץ מתנודדת כשיכורה. שם זה סופה; כאן היא מתבסמת מן הסופה שמביאה גשם. מוטיב משותף לתרבויות שלא נפגשו. |
| 3c | ŕ̥kṣo ná vo marutaḥ śímīvām̐ ámo | כמו דוב, מַרוּטִים, הסתערותכם, בעלת־העמל, | `דֹּב אֹרֵב הוּא לִי` (איכה ג:י) | equivalent | תקיפה של אֵל כדוב. מוטיב משותף לתרבויות שלא נפגשו. |
| 4c | áśmānaṃ cit svaryàm párvataṃ girím | אף את הצור המהדהד, את ההר הסלעי, | `הַמַּעְתִּיק הָרִים וְלֹא יָדָעוּ` (איוב ט:ה) | equivalent | אֵל שמזיז הרים, כמו "מסיע־ההרים" ב־5.54.1b. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.57)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1d | tr̥ṣṇáje ná divá útsā udanyáve | כמו מעיינות השמים – לצמא, לשוחר־המים. | `כְּאַיָּל תַּעֲרֹג עַל-אֲפִיקֵי-מָיִם` (תהילים מב:ב) | divergence | הצמא למים כדימוי לכמיהה אל האל. שם האדם הוא הצמא; כאן השיר מתאווה אל האֵלִים, והדימוי הוא מעיינות שמימיים שבאים אל הצמא. מוטיב משותף לתרבויות שלא נפגשו. |
| 3b | ní vo vánā jihate yā́mano bhiyā́ | היערות נסוגים מטה בפחד ממסעכם. | `מִפָּנֶיךָ הָרִים נָזֹלּוּ` (ישעיהו סג:יט) | equivalent | הטבע נסוג מפני אֵל היורד בסופה. מוטיב משותף לתרבויות שלא נפגשו. |
| 4b | yamā́ iva súsadr̥śaḥ supéśasaḥ | כמו תאומים, דומים מאוד, יפי־עיטור, | `שֶׁכֻּלָּם מַתְאִימוֹת` (שיר השירים ד:ב) | divergence | תאומים כדימוי של יופי ושוויון. שם כבשים, דימוי לשיני האהובה; כאן האֵלִים עצמם. מוטיב משותף לתרבויות שלא נפגשו. |
| 6b | sáha ójo bāhvór vo bálaṃ hitám | עוז, חוסן, כוח מושמים בשתי זרועותיכם, | `לְךָ זְרוֹעַ עִם-גְּבוּרָה` (תהילים פט:יד) | equivalent | כוחו של אֵל שוכן בזרועו. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.58)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4c | yuṣmád eti muṣṭihā́ bāhújūto | מכם בא המכה באגרוף, מומרץ־הזרועות, | `הַמְלַמֵּד יָדַי לַקְרָב` (תהילים קמד:א) | equivalent | כוחו של הלוחם בידיו בא לו מן האל. מוטיב משותף לתרבויות שלא נפגשו. |
| 5a | arā́ ivéd ácaramā áheva | כמו חישורים, אכן, אין בהם אחרון; כמו ימים | `אֵין עָיֵף וְאֵין כּוֹשֵׁל בּוֹ` (ישעיהו ה:כז) | divergence | צבא שאין בו חלש. שם הוא צבא של אויב, שהאל קורא לו; כאן להקה של אֵלִים, שווים כחישורי הגלגל. מוטיב משותף לתרבויות שלא נפגשו. |
| 7b | bhárteva gárbhaṃ svám íc chávo dhuḥ | כמו בעל – עובר, את עוצמתם שלהם שָׂמוּ; | `כִּי אִם הִרְוָה אֶת הָאָרֶץ וְהוֹלִידָהּ` (ישעיהו נה:י) | equivalent | הגשם מוליד את הארץ. מוטיב משותף לתרבויות שלא נפגשו. |
| 7c | vā́tān hy áśvān dhury ā̀yuyujré | כי את הרוחות, (כ)סוסים, אל המוט רתמו; | `וַיֵּדֶא עַל-כַּנְפֵי-רוּחַ` (תהילים יח:יא) | equivalent | הרוח נושאת את אֵל הסופה. כאן הרוחות הן הסוסים הרתומים. מוטיב משותף לתרבויות שלא נפגשו. |
| 7d | varṣáṃ svédaṃ cakrire rudríyāsaḥ | את הזיעה עשו גשם, בני רוּדְרָה. | `גַּם שָׁמַיִם נָטָפוּ;    גַּם עָבִים נָטְפוּ מָיִם` (שופטים ה:ד) | equivalent | גשם שיורד בעקבות מסעו של אֵל. כאן הגשם הוא זיעתם של הנוסעים. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.59)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2b | naúr ná pūrṇā́ kṣarati vyáthir yatī́ | כמו ספינה מלאה היא ניגרת, הולכת מתנודדת. | `יָחוֹגּוּ וְיָנוּעוּ כַּשִּׁכּוֹר` (תהילים קז:כז) | divergence | הטלטול שבסערה. שם יורדי הים מתנודדים באונייה; כאן האדמה עצמה היא הספינה. מוטיב משותף לתרבויות שלא נפגשו. |
| 4a | kó vo mahā́nti mahatā́m úd aśnavat | מי את הגדולות שלכם, הגדולים, ישיג? | `מִי יְמַלֵּל גְּבוּרוֹת יְהוָה` (תהילים קו:ב) | equivalent | שאלה על גדולתו של אֵל שאין לה תשובה. מוטיב משותף לתרבויות שלא נפגשו. |
| 6a | té ajyeṣṭhā́ ákaniṣṭhāsa udbhídaḥ- | הם – אין בהם בכיר, אין בהם קטן ביותר, בוקעים מעלה, | `וְאִישׁ אָחִיו לֹא יִדְחָקוּן` (יואל ב:ח) | divergence | גדוד שאין בו מי שקודם לחברו. שם צבא של ארבה, אימה לרואיו; כאן אחים אלוהיים, שבח לשוויונם. מוטיב משותף לתרבויות שלא נפגשו. |
| 7a | váyo ná yé śréṇīḥ paptúr ójasā- | אשר כמו עופות, בשורות, עפו בחוסן | `מִי אֵלֶּה כָּעָב תְּעוּפֶינָה` (ישעיהו ס:ח) | equivalent | באים מרחוק הנמשלים לעופות. כאן הם עפים בשורות מקצה השמים. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.60)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3a | párvataś cin máhi vr̥ddhó bibhāya | אף ההר, שגדל מאוד, מפחד; | `רָאוּךָ יָחִילוּ הָרִים` (חבקוק ג:י) | equivalent | ההרים מפחדים מפני בואו של אֵל. מוטיב משותף לתרבויות שלא נפגשו. |
| 4a | varā́ ivéd raivatā́so híraṇyair | כמו חתנים, אכן, בני־עשירים, בזהב | `כֶּחָתָן יְכַהֵן פְּאֵר` (ישעיהו סא:י) | equivalent | חתן מקושט כדימוי של תפארת. כאן החתנים הם מחזרים מבית עשיר. מוטיב משותף לתרבויות שלא נפגשו. |
| 5b | sám bhrā́taro vāvr̥dhuḥ saúbhagāya | אחים, גדלו יחד למזל טוב; | `שֶׁבֶת אַחִים גַּם-יָחַד` (תהילים קלג:א) | equivalent | אחווה כמקור של טוב. מוטיב משותף לתרבויות שלא נפגשו. |
| 6a | yád uttamé maruto madhyamé vā | אם בגבוהים ביותר, מַרוּטִים, או באמצעיים, | `הַשָּׁמַיִם וּשְׁמֵי הַשָּׁמָיִם` (דברים י:יד) | divergence | יותר משמים אחדים. שם הם רכושו של האל; כאן שלוש קומות, והמשורר אינו יודע באיזו מהן האֵלִים. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.61)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1a | ké ṣṭhā naraḥ śréṣṭhatamāḥ- | מי אתם, גברים, המעולים שבמעולים, | `מִי אַתֶּם וּמֵאַיִן תָּבֹאוּ` (יהושע ט:ח) | equivalent | שאלה לזרים שבאו מרחוק. כאן הבאים הם המַרוּטִים, והתשובה אינה נאמרת. מוטיב משותף לתרבויות שלא נפגשו. |
| 5d | dór vīrā́yopabárbr̥hat | לגיבור תציע למצע את הזרוע. | `שְׂמֹאלוֹ תַּחַת לְרֹאשִׁי` (שיר השירים ב:ו) | equivalent | הזרוע כמצע לראש האהוב. כאן זו זרועה של האישה. מוטיב משותף לתרבויות שלא נפגשו. |
| 6b | puṃsó bhavati vásyasī | טובה יותר היא מן הזכר | `וְהָאִשָּׁה טוֹבַת שֶׂכֶל וִיפַת תֹּאַר וְהָאִישׁ קָשֶׁה וְרַע מַעֲלָלִים` (שמואל א כה:ג) | equivalent | אישה נדיבה מול גבר קמצן. מוטיב משותף לתרבויות שלא נפגשו. |
| 7a | ví yā́ jānā́ti jásuriṃ | אשר מבחינה ומכירה את הרעב, | `כַּפָּהּ פָּרְשָׂה לֶעָנִי` (משלי לא:כ) | equivalent | שבח לאישה שמבחינה בנזקק. מוטיב משותף לתרבויות שלא נפגשו. |
| 17a | etám me stómam ūrmye | את השבח הזה שלי, לילה, | `וְלַיְלָה לְּלַיְלָה יְחַוֶּה-דָּעַת` (תהילים יט:ג) | divergence | הלילה נושא דברים. שם לילה מוסר ללילה; כאן הלילה, אֵלָה, מוליכה שיר של אדם אל אדם. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.62)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1c | dáśa śatā́ sahá tasthus tád ékaṃ | עשר מאות עמדו יחד; את האחד ההוא, | `וְרִבּוֹ רִבְוָן (רִבְבָן) קָדָמוֹהִי יְקוּמוּן` (דניאל ז:י) | equivalent | המון עומד בשמים סביב אחד. מוטיב משותף לתרבויות שלא נפגשו. |
| 5c | námasvantā dhr̥tadakṣā́dhi gárte | בעלי־קידה, מחזיקי־הכשרון, על הכס | `צֶדֶק וּמִשְׁפָּט מְכוֹן כִּסְאֶךָ` (תהילים פט:טו) | equivalent | כס אלוהי שיסודו הסדר. מוטיב משותף לתרבויות שלא נפגשו. |
| 6d | sahásrasthūṇam bibhr̥thaḥ sahá dvaú | בעל אלף העמודים אתם נושאים יחד, שניים. | `חָצְבָה עַמּוּדֶיהָ שִׁבְעָה` (משלי ט:א) | divergence | בניין על עמודים כדימוי לסדר. שם שבעה, של בית החוכמה; כאן אלף, של שלטון האֵלִים. מוטיב משותף לתרבויות שלא נפגשו. |
| 8d | átaś cakṣāthe áditiṃ dítiṃ ca | משם אתם סוקרים את אַדִיטִי ואת דִּיטִי. | `הַמַּשְׁפִּילִי לִרְאוֹת    בַּשָּׁמַיִם וּבָאָרֶץ` (תהילים קיג:ו) | equivalent | אֵל יושב במרום ומביט על הכל. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.63)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3c | citrébhir abhraír úpa tiṣṭhatho rávaṃ | בעננים מבהיקים אתם עומדים ליד התרועה, | `זֹרְמוּ מַיִם עָבוֹת קוֹל נָתְנוּ שְׁחָקִים` (תהילים עז:יח) | equivalent | ענן, גשם וקול במעמד של אֵל. מוטיב משותף לתרבויות שלא נפגשו. |
| 4c | tám abhréṇa vr̥ṣṭyā́ gūhatho diví | אותו בענן, בגשם, אתם מחביאים בשמים; | `שֶׁמֶשׁ בֶּעָנָן אֲכַסֶּנּוּ` (יחזקאל לב:ז) | divergence | אֵל מסתיר את השמש בענן. שם זה אבל ועונש למלך; כאן זה הגשם המבורך. מוטיב משותף לתרבויות שלא נפגשו. |
| 6a | vā́caṃ sú mitrāvaruṇāv írāvatīm | דיבור, היטב, מִיטְרָה וְוַרוּנָה, עמוס־מזון, | `קוֹל יְהוָה    עַל-הַמָּיִם:    אֵל-הַכָּבוֹד הִרְעִים` (תהילים כט:ג) | equivalent | הרעם הוא דיבורו של אֵל. מוטיב משותף לתרבויות שלא נפגשו. |
| 7c | r̥téna víśvam bhúvanaṃ ví rājathaḥ | בסדר אתם מולכים על כל ההוויה; | `חֻקּוֹת שָׁמַיִם וָאָרֶץ` (ירמיהו לג:כה) | equivalent | העולם מתקיים בסדר קבוע שהאל קבע. מוטיב משותף לתרבויות שלא נפגשו. |
| 7d | sū́ryam ā́ dhattho diví cítryaṃ rátham | את השמש אתם שָׂמִים בשמים, מרכבה מבהיקה. | `וְאֶת מַרְכְּבוֹת הַשֶּׁמֶשׁ שָׂרַף בָּאֵשׁ` (מלכים ב כג:יא) | divergence | השמש והמרכבה. שם מרכבות השמש הן פולחן זר שנשרף; כאן השמש היא מרכבה שהאֵלִים שמים בשמים. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.64)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1c | pári vrajéva bāhvór | כמו שתי מכלאות, בשתי הזרועות, | `בִּזְרֹעוֹ יְקַבֵּץ טְלָאִים` (ישעיהו מ:יא) | equivalent | זרועות של אֵל שמקיפות ומגינות כמו מכלאה. מוטיב משותף לתרבויות שלא נפגשו. |
| 3b | mitrásya yāyām pathā́ | אסע נא בדרך מִיטְרָה; | `יַנְחֵנִי בְמַעְגְּלֵי-צֶדֶק` (תהילים כג:ג) | equivalent | הליכה בטוחה בדרכו של אֵל. מוטיב משותף לתרבויות שלא נפגשו. |
| 6c | urú ṇo vā́jasātaye | (מקום) רחב לנו, לזכייה בפרס, | `וַיּוֹצִיאֵנִי לַמֶּרְחָב` (תהילים יח:כ) | equivalent | המקום הרחב כהצלה. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.65)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4a | mitró aṃhóś cid ā́d urú | מִיטְרָה, אף מן המצר, אז, ב(מקום) רחב, | `מִן-הַמֵּצַר קָרָאתִי יָּהּ; עָנָנִי בַמֶּרְחָב יָהּ` (תהילים קיח:ה) | equivalent | מן המצר אל המרחב, אותו זוג של ניגודים: *aṃhú* "מצר", *urú* "רחב". מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.66)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5a | tád r̥tám pr̥thivi br̥hác | זה הסדר הרם, (הוי) הארץ! | `וְתִשְׁמַע הָאָרֶץ אִמְרֵי פִי` (דברים לב:א) | divergence | פנייה אל הארץ באמצע השיר. שם היא עדה לדברים; כאן נאמר לה מהו הסדר הרם, והיא אינה נזכרת עוד. מוטיב משותף לתרבויות שלא נפגשו. |
| 6a | ā́ yád vām īyacakṣasā | כאשר אליכם, (אתם) שעיניכם נוסעות, | `עֵינֵי יְהוָה הֵמָּה מְשׁוֹטְטִים בְּכָל הָאָרֶץ` (זכריה ד:י) | equivalent | עיניו של אֵל נעות ורואות הכל. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.67)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3d | pā́nti mártyaṃ riṣáḥ | שומרים על בן התמותה מנזק. | `יְהוָה יִשְׁמָרְךָ מִכָּל-רָע` (תהילים קכא:ז) | equivalent | אֵל שומר על האדם מנזק. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.68)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1a | prá vo mitrā́ya gāyata | קדימה, שִׁירוּ לכם למִיטְרָה, | `שִׁירוּ לַיהוָה שִׁיר חָדָשׁ` (תהילים צו:א) | equivalent | המזמור נפתח בקריאה לרבים לשיר לאֵל. מוטיב משותף לתרבויות שלא נפגשו. |
| 2c | devā́ devéṣu praśastā́ | אֵלִים מקולסים בין הָאֵלִים. | `מִי כָמֹכָה בָּאֵלִם יְהוָה` (שמות טו:יא) | divergence | אֵל בין אֵלִים. שם אין לו שווה; כאן השניים מקולסים בתוך חבורת הָאֵלִים. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.69)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1a | trī́ rocanā́ varuṇa trī́m̐r utá dyū́n | שלושה אזורי־אור, וַרוּנָה, וגם שלושה שמים, | `הַשָּׁמַיִם וּשְׁמֵי הַשָּׁמַיִם` (מלכים א ח:כז) | divergence | יותר משמים אחדים. שם הם אינם מכילים את האל; כאן שני האֵלִים מחזיקים אותם, שלושה ושלושה. מוטיב משותף לתרבויות שלא נפגשו. |
| 2b | mádhumad vāṃ síndhavo mitra duhre | חלב מתוק נותנים, מִיטְרָה, נהרותיכם; | `וְהַגְּבָעוֹת תֵּלַכְנָה חָלָב` (יואל ד:יח) | equivalent | שפע של מים כחלב. מוטיב משותף לתרבויות שלא נפגשו. |
| 3a | prātár devī́m áditiṃ johavīmi | בבוקר אֶל הָאֵלָה אַדִיטִי אני קורא וקורא, | `עֶרֶב וָבֹקֶר וְצָהֳרַיִם אָשִׂיחָה וְאֶהֱמֶה` (תהילים נה:יח) | equivalent | תפילה בשעות קבועות של היום. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.70)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4b | yakṣám bhujemā tanū́bhiḥ | על מראה־הפלא נשלם בגופינו, | `אָבוֹת יֹאכְלוּ בֹסֶר וְשִׁנֵּי הַבָּנִים תִקְהֶינָה` (יחזקאל יח:ב) | equivalent | הפחד לשלם על מעשה של אחר, והפחד שהצאצאים ישלמו. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.71)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2b | váruṇa mítra rā́jathaḥ | וַרוּנָה, מִיטְרָה, אתם מולכים; | `וּמַלְכוּתוֹ בַּכֹּל מָשָׁלָה` (תהילים קג:יט) | equivalent | שלטון על הכל. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.72)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1c | ní barhíṣi sadataṃ sómapītaye | שְׁבוּ על מצע העשב, לשתיית הסוֹמָה! | `וְהִשָּׁעֲנוּ תַּחַת הָעֵץ` (בראשית יח:ד) | divergence | אורחים אלוהיים מוזמנים לשבת ולסעוד. שם המארח אינו יודע מי הם; כאן הָאֵלִים מוזמנים בשמם, וזה סדר הטקס. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.73)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1a | yád adyá stháḥ parāváti | אם היום אתם במרחק, | `הַאֱלֹהֵי מִקָּרֹב אָנִי נְאֻם יְהוָה: וְלֹא אֱלֹהֵי מֵרָחֹק` (ירמיהו כג:כג) | equivalent | הקרוב והרחוק כשאלה על מקומו של אֵל. מוטיב משותף לתרבויות שלא נפגשו. |
| 3b | cakráṃ ráthasya yemathuḥ | את גלגל המרכבה, ריסנתם; | `וַיָּסַר אֵת אֹפַן מַרְכְּבֹתָיו` (שמות יד:כה) | divergence | אֵל וגלגל של מרכבה. שם הוא מסיר גלגלים של אויב; כאן האֵלִים עוצרים גלגל של מרכבתם שלהם. מוטיב משותף לתרבויות שלא נפגשו. |
| 5a | ā́ yád vāṃ sūryā́ ráthaṃ | כאשר סוּרְיָא על מרכבתכם, | `וְהוּא כְּחָתָן יֹצֵא מֵחֻפָּתוֹ` (תהילים יט:ו) | divergence | השמש ותמונת חתונה. שם השמש הוא החתן; כאן בתו עולה על מרכבת האַשְׁוִינִים. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.74)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1a | kū́ ṣṭho devāv aśvinā- | איפה אתם, הָאֵלִים אַשְׁוִינִים, | `אַיֵּה יְהוָה אֱלֹהֵי אֵלִיָּהוּ` (מלכים ב ב:יד) | equivalent | קריאה לאֵל בלשון שאלה: היכן הוא? מוטיב משותף לתרבויות שלא נפגשו. |
| 5c | yúvā yádī kr̥tháḥ púnar | צעיר – כאשר אתם עושים (אותו) שוב – | `יָשׁוּב לִימֵי עֲלוּמָיו` (איוב לג:כה) | equivalent | זקן או חולה ששב להיות צעיר. מוטיב משותף לתרבויות שלא נפגשו. |
| 5d | ā́ kā́mam r̥ṇve vadhvàḥ | אל חשק הכַּלָּה הוא נע. | `אַחֲרֵי בְלֹתִי הָיְתָה לִּי עֶדְנָה וַאדֹנִי זָקֵן` (בראשית יח:יב) | divergence | הזקנה, הנעורים והחשק. שם האישה זקנה וצוחקת; כאן הגבר נעשה צעיר ונענה לכלתו. מוטיב משותף לתרבויות שלא נפגשו. |
| 9d | víbhiḥ śyenéva dīyatam | בעופות, כמו שני נצים, דְּאוּ! | `וָאֶשָּׂא אֶתְכֶם עַל כַּנְפֵי נְשָׁרִים` (שמות יט:ד) | equivalent | הצלה במעוף של עוף דורס. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.75)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1e | mā́dhvī máma śrutaṃ hávam | בעלי־הדבש, שִׁמְעוּ את קריאתי! | `שְׁמַע-יְהוָה קוֹלִי אֶקְרָא` (תהילים כז:ז) | equivalent | "שמע את קריאתי" כחתימה או פתיחה של בקשה. מוטיב משותף לתרבויות שלא נפגשו. |
| 7b | nā́satyā mā́ ví venatam | נָאסַטְיָה, אַל תערגו הרחק (מאיתנו)! | `אַל-תַּסְתֵּר פָּנֶיךָ מִמֶּנִּי` (תהילים כז:ט) | equivalent | בקשה מאֵל שלא יפנה ממי שקורא לו. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.76)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1b | úd víprāṇāṃ devayā́ vā́co asthuḥ | מעלה עמדו קולות הנלהבים, המתחננים לָאֵלִים; | `אָעִירָה שָּׁחַר` (תהילים נז:ט) | divergence | שירה לפני הבוקר. שם המשורר מעיר את השחר; כאן האש היא פניהם של השחרים, והשירים עולים איתה. מוטיב משותף לתרבויות שלא נפגשו. |
| 3c | dívā náktam ávasā śáṃtamena | ביום, בלילה, בעזרה המאושרת ביותר; | `לְהַגִּיד בַּבֹּקֶר חַסְדֶּךָ; וֶאֱמוּנָתְךָ בַּלֵּילוֹת` (תהילים צב:ג) | equivalent | פנייה אל האֵל ביום ובלילה. מוטיב משותף לתרבויות שלא נפגשו. |
| 4c | ā́ no divó br̥hatáḥ párvatād ā́ | אלינו, מן השמים, מן ההר הרם, | `אֱלוֹהַּ מִתֵּימָן יָבוֹא` (חבקוק ג:ג) | equivalent | אֵל בא ממקום רם ורחוק. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.77)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1a | prātaryā́vāṇā prathamā́ yajadhvam | לבאים־בבוקר, ראשונים, זִבְחוּ! | `וּמְשַׁחֲרַי יִמְצָאֻנְנִי` (משלי ח:יז) | equivalent | מי שמקדים בבוקר זוכה. מוטיב משותף לתרבויות שלא נפגשו. |
| 2b | ná sāyám asti devayā́ ájuṣṭam | לא בערב הוא (הזבח) המתחנן לָאֵלִים; אין מתענגים בו. | `וְאֵת הַכֶּבֶשׂ הַשֵּׁנִי תַּעֲשֶׂה בֵּין הָעַרְבָּיִם` (במדבר כח:ד) | divergence | זבח קבוע בשעות היום. שם הוא בבוקר וגם בערב; כאן זבח של ערב אינו רצוי. מוטיב משותף לתרבויות שלא נפגשו. |
| 4d | ánūrdhvabhāsaḥ sádam ít tuturyāt | יעבור נא בכל עת על אלה שזיוום אינו זקוף. | `וְנֵר רְשָׁעִים יִדְעָךְ` (משלי יג:ט) | equivalent | אש שאינה עולה כסימן למי שדרכו אינה טובה. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.78)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4a | átrir yád vām avaróhann r̥bī́sam | כאשר לכם אַטְרִי, יורד אל הנקיק, | `קָרָאתִי שִׁמְךָ יְהוָה מִבּוֹר תַּחְתִּיּוֹת` (איכה ג:נה) | equivalent | קריאה לעזרה ממעמקים. מוטיב משותף לתרבויות שלא נפגשו. |
| 8b | yáthā samudrá éjati | כמו שהים רוטט, | `וַיָּסֶךְ בִּדְלָתַיִם יָם בְּגִיחוֹ מֵרֶחֶם יֵצֵא` (איוב לח:ח) | divergence | שם הים מתואר כמי שיוצא מן הרחם; כאן העובר נקרא לרטוט כמו הים. מוטיב משותף לתרבויות שלא נפגשו. |
| 9a | dáśa mā́sāñ chaśayānáḥ | עשרה חודשים שוכב, | `תִּסְפֹּר יְרָחִים תְּמַלֶּאנָה וְיָדַעְתָּ עֵת לִדְתָּנָה` (איוב לט:ב) | divergence | ספירת חודשי ההיריון. שם היא שאלה על ידיעתו של האיש, ובעלי חיים הם היולדים. מוטיב משותף לתרבויות שלא נפגשו. |
| 9c | niraítu jīvó ákṣato | יֵצֵא חי, בלי פגע, | `כִּי אַתָּה גֹחִי מִבָּטֶן` (תהילים כב:י) | equivalent | היציאה מן הבטן בידי אֵל. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.79)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 9b | mā́ ciráṃ tanuthā ápaḥ | אַל תפרשי זמן רב את המפעל, | `הֲמִיָּמֶיךָ צִוִּיתָ בֹּקֶר` (איוב לח:יב) | divergence | שם אדם אינו יכול לצוות על השחר; כאן המשורר אומר לה לא להתמהמה. מוטיב משותף לתרבויות שלא נפגשו. |
| 9c | nét tvā stenáṃ yáthā ripúṃ | פן אותך, כמו גנב, נוכל, | `אִם זָרְחָה הַשֶּׁמֶשׁ עָלָיו דָּמִים לוֹ` (שמות כב:ב) | divergence | גנב שהשמש זורחת עליו. שם הזריחה מגינה על חייו; כאן השמש עלולה ללהוט עליו. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.80)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2b | sugā́n patháḥ kr̥ṇvatī́ yāty ágre | עושה את הדרכים קלות לדריכה, נוסעת בתחילה; | `נֵר לְרַגְלִי דְבָרֶךָ וְאוֹר לִנְתִיבָתִי` (תהילים קיט:קה) | divergence | אור שעושה את הדרך נוחה להליכה. שם האור הוא דבר האֵל; כאן הוא הבוקר עצמו. מוטיב משותף לתרבויות שלא נפגשו. |
| 4c | r̥tásya pánthām ánv eti sādhú | לאורך דרך הסדר היא הולכת, כראוי; | `הֲיָדַעְתָּ חֻקּוֹת שָׁמָיִם` (איוב לח:לג) | equivalent | לשמים סדר קבוע שהם הולכים בו. מוטיב משותף לתרבויות שלא נפגשו. |
| 5c | ápa dvéṣo bā́dhamānā támāṃsi- | לוחצת הלאה את השנאה, את החשכות, | `לֶאֱחֹז בְּכַנְפוֹת הָאָרֶץ וְיִנָּעֲרוּ רְשָׁעִים מִמֶּנָּה` (איוב לח:יג) | equivalent | השחר דוחה את הרע יחד עם החושך. מוטיב משותף לתרבויות שלא נפגשו. |
| 6b | yóṣeva bhadrā́ ní riṇīte ápsaḥ | כמו נערה טובה, *מזרימה מטה את החזה (?)*; | `מִי זֹאת הַנִּשְׁקָפָה כְּמוֹ שָׁחַר` (שיר השירים ו:י) | divergence | שם אישה נמשלת לשחר; כאן שַׁחַר נמשלת לאישה. מוטיב משותף לתרבויות שלא נפגשו. |
| 6d | púnar jyótir yuvatíḥ pūrváthākaḥ | שוב אור, הצעירה, כמו לפנים, עשתה. | `חֲדָשִׁים לַבְּקָרִים` (איכה ג:כג) | equivalent | הבוקר חוזר ומתחדש. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.81)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2a | víśvā rūpā́ṇi práti muñcate kavíḥ | את כל הצורות עוטה המשורר; | `עֹטֶה אוֹר כַּשַּׂלְמָה` (תהילים קד:ב) | divergence | האֵל לובש את הנראה. שם לבושו אור; כאן הוא לובש את כל הצורות. מוטיב משותף לתרבויות שלא נפגשו. |
| 3d | rájāṃsi deváḥ savitā́ mahitvanā́ | את המרחבים, הָאֵל סַוִיטָר, בגודלו. | `וּמַיִם תִּכֵּן בְּמִדָּה` (איוב כח:כה) | equivalent | האֵל מודד את העולם. מוטיב משותף לתרבויות שלא נפגשו. |
| 5c | utédáṃ víśvam bhúvanaṃ ví rājasi | וגם על כל ההוויה הזאת אתה מולך; | `וּמַלְכוּתוֹ בַּכֹּל מָשָׁלָה` (תהילים קג:יט) | equivalent | האֵל מולך על הכל. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.82)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2c | ná minánti svarā́jyam | אין מפרים, את השלטון־העצמי. | `חָק נָתַן וְלֹא יַעֲבוֹר` (תהילים קמח:ו) | equivalent | שלטון שאין מפרים. מוטיב משותף לתרבויות שלא נפגשו. |
| 4c | párā duṣvápnyaṃ suva | הָאֵץ הלאה את החלום הרע! | `וְחִתַּתַּנִי בַחֲלֹמוֹת וּמֵחֶזְיֹנוֹת תְּבַעֲתַנִּי` (איוב ז:יד) | divergence | שם האֵל שולח את חלומות הבלהה; כאן מבקשים ממנו להרחיק אותם. מוטיב משותף לתרבויות שלא נפגשו. |
| 8b | purá éty áprayuchan | הולך, ואינו מתרשל, | `הִנֵּה לֹא יָנוּם וְלֹא יִישָׁן שׁוֹמֵר יִשְׂרָאֵל` (תהילים קכא:ד) | equivalent | האֵל שאינו מתרשל. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.83)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1d | réto dadhāty óṣadhīṣu gárbham | זרע הוא שם בצמחים, עובר. | `וְהוֹלִידָהּ וְהִצְמִיחָהּ` (ישעיהו נה:י) | equivalent | הגשם מוליד מן הארץ. מוטיב משותף לתרבויות שלא נפגשו. |
| 2a | ví vr̥kṣā́n hanty utá hanti rakṣáso | לגזרים הוא מכה את העצים, וגם מכה את הרקשסים; | `קוֹל יְהוָה שֹׁבֵר אֲרָזִים` (תהילים כט:ה) | divergence | הסערה והעצים. שם הקול הוא השובר; כאן האֵל מכה, ואחרי העצים באים הרקשסים. מוטיב משותף לתרבויות שלא נפגשו. |
| 3b | āvír dūtā́n kr̥ṇute varṣyā̀m̐ áha | גלויים הוא עושה את שליחי הגשם; | `עֹשֶׂה מַלְאָכָיו רוּחוֹת` (תהילים קד:ד) | equivalent | כוחות הסערה כשליחים. מוטיב משותף לתרבויות שלא נפגשו. |
| 3c | dūrā́t siṃhásya stanáthā úd īrate | מרחוק קמים רעמי האריה, | `אַחֲרָיו יִשְׁאַג קוֹל יַרְעֵם בְּקוֹל גְּאוֹנוֹ` (איוב לז:ד) | equivalent | הרעם כשאגה. מוטיב משותף לתרבויות שלא נפגשו. |
| 6d | apó niṣiñcánn ásuraḥ pitā́ naḥ | יוצק מטה את המים, (אתה) האַסוּרָה אבינו! | `הֲיֵשׁ לַמָּטָר אָב` (איוב לח:כח) | divergence | שם השאלה מניחה שאין; כאן שופך הגשם נקרא "אבינו". מוטיב משותף לתרבויות שלא נפגשו. |
| 7c | dŕ̥tiṃ sú karṣa víṣitaṃ nyàñcaṃ | מְשׁוֹךְ היטב את הנאד המותר, הפונה מטה; | `וְנִבְלֵי שָׁמַיִם מִי יַשְׁכִּיב` (איוב לח:לז) | equivalent | העננים ככלי מים שמטים אותם. מוטיב משותף לתרבויות שלא נפגשו. |
| 7d | samā́ bhavantūdváto nipādā́ḥ | שווים יִהְיוּ הגבהים, העמקים! | `כָּל גֶּיא יִנָּשֵׂא וְכָל הַר וְגִבְעָה יִשְׁפָּלוּ` (ישעיהו מ:ד) | divergence | גבהים ועמקים משתווים. שם כדי לפלס דרך; כאן מן המים. מוטיב משותף לתרבויות שלא נפגשו. |
| 10a | ávarṣīr varṣám úd u ṣū́ gr̥bhāya- | המטרת גשם; עתה מעלה, היטב, אֱחוֹז (אותו)! | `וַיִּכָּלֵא הַגֶּשֶׁם מִן הַשָּׁמָיִם` (בראשית ח:ב) | equivalent | הגשם נעצר. מוטיב משותף לתרבויות שלא נפגשו. |
| 10b | -ákar dhánvāny átyetavā́ u | עשית את המדברות שיהיה אפשר לעבור (בהם); | `לְהַמְטִיר עַל אֶרֶץ לֹא אִישׁ` (איוב לח:כו) | divergence | הגשם במדבר. שם אין בו איש; כאן הוא נעשה מקום שאפשר לעבור בו. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.84)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1b | khidrám bibharṣi pr̥thivi | את המשא את נושאת, (הוי) הארץ, | `תֹּלֶה אֶרֶץ עַל בְּלִימָה` (איוב כו:ז) | divergence | מה נושא את מה. שם הארץ עצמה תלויה; כאן היא הנושאת. מוטיב משותף לתרבויות שלא נפגשו. |
| 3a | dr̥ḷhā́ cid yā́ vánaspátīn | אשר, אף מוצקה, את אדוני־היער | `יָסַד אֶרֶץ עַל מְכוֹנֶיהָ בַּל תִּמּוֹט עוֹלָם וָעֶד` (תהילים קד:ה) | equivalent | הארץ מוצקה. מוטיב משותף לתרבויות שלא נפגשו. |
| 3d | divó várṣanti vr̥ṣṭáyaḥ | גשמי השמים, ממטירים. | `בְּרָקִים לַמָּטָר עָשָׂה` (תהילים קלה:ז) | equivalent | הברק והגשם יחד. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.85)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1d | -upastíre pr̥thivī́ṃ sū́ryāya | את הארץ, לפרוש כמצע לשמש. | `רֹקַע הָאָרֶץ וְצֶאֱצָאֶיהָ` (ישעיהו מב:ה) | equivalent | האֵל מכה את הארץ ופורש אותה. מוטיב משותף לתרבויות שלא נפגשו. |
| 3b | prá sasarja ródasī antárikṣam | שילח קדימה על שתי המחצות, על חלל האוויר; | `צֹרֵר מַיִם בְּעָבָיו` (איוב כו:ח) | equivalent | מי הגשם בתוך כלי. מוטיב משותף לתרבויות שלא נפגשו. |
| 4c | sám abhréṇa vasata párvatāsas | בענן מתלבשים ההרים, | `הַמְכַסֶּה שָׁמַיִם בְּעָבִים` (תהילים קמז:ח) | equivalent | הענן כלבוש. מוטיב משותף לתרבויות שלא נפגשו. |
| 5d | ví yó mamé pr̥thivī́ṃ sū́ryeṇa | אשר מדד לרווחה את הארץ בשמש. | `מִי מָדַד בְּשָׁעֳלוֹ מַיִם וְשָׁמַיִם בַּזֶּרֶת תִּכֵּן` (ישעיהו מ:יב) | equivalent | האֵל כמודד. שם כלי המידה הוא ידו; כאן הוא השמש. מוטיב משותף לתרבויות שלא נפגשו. |
| 5d | ví yó mamé pr̥thivī́ṃ sū́ryeṇa | אשר מדד לרווחה את הארץ בשמש. | `מִי שָׂם מְמַדֶּיהָ כִּי תֵדָע` (איוב לח:ה) | equivalent | מדידת הארץ. מוטיב משותף לתרבויות שלא נפגשו. |
| 6d | āsiñcántīr avánayaḥ samudrám | האפיקים היוצקים (לתוכו), את הים. | `כָּל הַנְּחָלִים הֹלְכִים אֶל הַיָּם וְהַיָּם אֵינֶנּוּ מָלֵא` (קהלת א:ז) | equivalent | אותה תמיהה על הים שאינו מתמלא. בקהלת היא סימן למחזור שאין לו סוף; כאן היא תחבולתו של וַרוּנָה. מוטיב משותף לתרבויות שלא נפגשו. |
| 7d | yát sīm ā́gaś cakr̥mā́ śiśráthas tát | כל אשמה שעשינו – הַתֵּר את זה! | `פַּתֵּחַ חַרְצֻבּוֹת רֶשַׁע הַתֵּר אֲגֻדּוֹת מוֹטָה` (ישעיהו נח:ו) | divergence | הרע כקשר שמתירים. שם בני האדם מתירים את הקשורים; כאן מבקשים מן האֵל להתיר את האשמה. מוטיב משותף לתרבויות שלא נפגשו. |
| 8b | yád vā ghā satyám utá yán ná vidmá | או מה שאכן אמת, וגם מה שאין אנו יודעים, – | `שְׁגִיאוֹת מִי יָבִין מִנִּסְתָּרוֹת נַקֵּנִי` (תהילים יט:יג) | divergence | מה שנעשה בלי ידיעה. שם מבקשים ניקיון; כאן מבקשים לפרק ולהתיר. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.86)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4d | vidvā́ṃsā gírvaṇastamā | אל היודעים, אוהבי־השירים ביותר. | `קָרוֹב יְהוָה לְכָל קֹרְאָיו` (תהילים קמה:יח) | equivalent | האֵל שקוראים אליו ונענה. מוטיב משותף לתרבויות שלא נפגשו. |
| 5a | tā́ vr̥dhántāv ánu dyū́n | הם, הגדלים לאורך הימים | `וּשְׁנוֹתֶיךָ לֹא יִתָּמּוּ` (תהילים קב:כח) | divergence | האֵל לאורך הימים. שם אינו משתנה; כאן הָאֵלִים גדלים. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV5.87)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3d | agnáyo ná svávidyutaḥ | כמו אַגְנִים שברקם משלהם, | `וּמִן הָאֵשׁ יוֹצֵא בָרָק` (יחזקאל א:יג) | equivalent | הברק והאש בלהקה שמימית. מוטיב משותף לתרבויות שלא נפגשו. |
| 4a | sá cakrame maható nír urukramáḥ | הוא פסע החוצה מן הגדול, רחב־הפסיעה, | `כִּי הִנֵּה יְהוָה יֹצֵא מִמְּקוֹמוֹ` (מיכה א:ג) | equivalent | האֵל יוצא ממקומו. מוטיב משותף לתרבויות שלא נפגשו. |
| 6a | apāró vo mahimā́ vr̥ddhaśavasas | אין קץ לגדולתכם, (אתם) שעוצמתכם גדלה; | `וְלִגְדֻלָּתוֹ אֵין חֵקֶר` (תהילים קמה:ג) | equivalent | גדולה בלי קץ. מוטיב משותף לתרבויות שלא נפגשו. |
| 7c | dīrghám pr̥thú paprathe sádma pā́rthivaṃ | ארוך, נרחב, התפשט המושב הארצי, | `אֶרֶץ רָעָשָׁה אַף שָׁמַיִם נָטְפוּ` (תהילים סח:ט) | divergence | הארץ כשהאֵל עובר. שם היא רועשת; כאן היא מתרחבת. מוטיב משותף לתרבויות שלא נפגשו. |
