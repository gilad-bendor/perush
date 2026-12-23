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
is `נאמר` in 7.58.6a and 4.32.10a against `הכריז` elsewhere. (3) §11.56 still records the *prá* √*as* collision; add *ásta* `משכן`, *sám* √*i* 2 `קיבץ יחד`.

## Parallels index
(generated by `../build_parallels_index.py` at the end of the run)
