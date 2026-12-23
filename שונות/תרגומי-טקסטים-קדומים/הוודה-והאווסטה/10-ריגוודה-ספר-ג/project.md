# 10-ריגוודה-ספר-ג – the Rigveda, Book 3, whole (RV 3.1–3.62)

Part of the Vedic and Avestan corpus (`../corpus.md`); renderings `../renderings.md` (binding; Book 3's pre-set terms:
§5.7, its names: the §3.1 rows marked "(RV 3)" – the "(RV 7)" and "(RV 2)" rows apply here too –, its formulas: §8
F12–F14); brief `../translator-brief--vedic.md`. **Books 7 and 2 (`../7-ריגוודה-ספר-ז/`, `../9-ריגוודה-ספר-ב/`) are the
models**: their Hebrew for every lemma they fixed binds this book (`freq`, `lexmap`), and the harmonizations of
2026-11-13 and 2026-11-15 bind it (the Vedic–Avestan cognate pairs; the Rigveda's reserved root חטא, `פשע`, `סליחה`,
`וידוי`, `חרון`: renderings §7.4).

## Scope
The whole of Book 3 (the *maṇḍala* of Viśvāmitra and the Kuśikas): **62 hymns, 617 stanzas, 2,357 pādas** (VedaWeb's
Zurich text; `python3 -I -B ../vedic_tools.py units`). Round 9 run 1 (2026-11-15 →), candidate `iran-india-02` of
`../../translation-program.md` (approved with the program; under the 3,000-line rule of guidelines §1).
- One KEY per hymn, `RV3.1` … `RV3.62`; one annotated file per hymn, `annotated-RV3.<n>.rtl.md`, with its
  `translation--intro-RV3.<n>.rtl.md`; the builder makes `translation-RV3.<n>.rtl.md` and this project's
  `translation.rtl.md` (the whole book, in order; head: `translation--head.rtl.md`). `RV3` = all of Book 3 and
  `RV3.1-7` = a range, in `verify`, `build`, `freq` and `convert`.

## Base and tools
- Base: VedaWeb, the Zurich text with its human-made morphology (CC BY 4.0), `../../sources/VedaWeb/rv_3.<nnn>--zurich.tsv`
  (made by `vedic_tools.py convert RV3` from `rv_book_03.tei`, downloaded 2026-11-15). Line unit: the pāda (`1a`).
  **Counted before the first line:** 2,357 converted rows = the TEI's 2,357 `_zur_` lines; 62 hymns, 617 stanzas.
- Dictionaries: Grassmann (`gra`), Monier-Williams (`mw`). Rank 3 (after drafting): `tr` (Griffith, Grassmann, Geldner,
  Elizarenkova, Renou), **Jamison's commentary on Book III**, `../../sources/Jamison--Rigveda-commentary/III-9-25-26.txt`
  (downloaded and extracted this run; grep `III.33.` etc.; © – quote briefly, with attribution).
- `vedic_tools.py freq RV3.<a>-<b>`; `lexmap '<folded lemma regex>'`; `grep '<Hebrew>' --all`. Lemmas written with `~`
  by Zurich (*dyú* ~ *div*, *rayí* ~ *rāy*, *gó* ~ *gáv*, *gír*, *sá* ~ *tá*) show "—" in `freq`: their Hebrew is fixed
  (`שמים`, `עושר`, `פרה` / `שור`, `שיר`).

## Coordinator's notes (Round 9 run 1)
- Fixed before drafting (2026-11-15): renderings §5.7 (Book 3's key terms), the §3.1 "(RV 3)" names, the formulas F12
  (3.55's refrain), F13–F13d (the Indra refrain), F14–F14d (the Agni refrain), three selftest lines; the tool's Book 3
  keys and project (`P10`), `convert KEY…` (a fresh VM need not hold every TEI), the name rows' "(RV n)" scope by regex.
- **The book's own repetitions:** F12 (22 copies, 3.55.1–22d); the Indra closing stanza F13 (12 copies: 3.30.22,
  31.22, 32.17, 34.11, 35.11, 36.11, 38.10, 39.9, 43.8, 48.5, 49.5, 50.5); the Agni closing stanza F14 (7 copies:
  3.1.23, 5.11, 6.11, 7.11, 15.7, 22.5, 23.5); *índrasya kárma súkr̥tā purū́ṇi* (3.30.13d, 3.32.8a, 3.34.6b). `data`
  shows every identical and similar line in the whole corpus with the Hebrew already given: **the later copy copies the
  first copy's Hebrew exactly** (guidelines §5.2; `verify` lists differences).
- **The parts** (translators strictly one after another – this run's share is one agent at a time; an independent
  fidelity reviewer reads each finished part before the next translator starts):

| Part | Hymns | Pādas | Content |
|---|---|---|---|
| 1 | 3.1–3.7 | 372 | Agni: 3.1 (the birth of the fire in the waters and the plants, 23 stanzas, with the first copy of F14); Vaiśvānara 3.2–3; **the Viśvāmitra Āprī hymn 3.4**; 3.5–7 |
| 2 | 3.8–3.17 | 297 | **the sacrificial post 3.8** (*yū́pa*, *vánaspati*); Agni 3.9–11; Indra and Agni 3.12; Agni 3.13–17 |
| 3 | 3.18–3.29 | 316 | Agni 3.18–25; Vaiśvānara 3.26 (the Kuśikas); 3.27; 3.28 (the cakes of the three pressings); **3.23 and 3.29: the fire churned from the sticks** (Devaśravas and Devavāta; the track of Iḷā) |
| 4 | 3.30–3.33 | 296 | Indra 3.30–32 (the first copies of F13); **Viśvāmitra and the rivers 3.33** |
| 5 | 3.34–3.43 | 355 | Indra 3.34–43 (the Vala myth 3.31 / 3.39; the soma) |
| 6 | 3.44–3.53 | 308 | Indra 3.44–52 (3.48 the newborn Indra drinks the soma; 3.52 the cakes); **3.53: Viśvāmitra, the Bharatas and Sudās, the curses on the Kīkaṭas, Sasarparī** |
| 7 | 3.54–3.62 | 413 | **the All-Gods 3.54–55 ("the one great lordship")**, 3.56–57; the Aśvins 3.58; **Mitra 3.59**; the Ṛbhus 3.60; Dawn 3.61; **3.62 with the Gāyatrī (3.62.10)** |

<!-- The translators insert their sections here, above "## Parallels index". -->

## RV3.1–3.7 (part 1: the first Agni hymns and the Āprī hymn; translator 1, Round 9 run 1)

### Scope
RV 3.1–3.7, 372 pādas: 3.1 (92; the birth of Agni in the waters and the wood; 23d = the first copy of F14), Vaiśvānara
3.2 (60, jagatī) and 3.3 (44, jagatī), the Viśvāmitra Āprī hymn 3.4 (44), 3.5, 3.6, 3.7 (44 each, triṣṭubh; each ends
with F14). Seven annotated files, seven intros, built (`build RV3.1-7`); `verify RV3.1-7 --strict`: no problems (one
listed, justified repeated-line difference, below); `check_bible_quotes.py` on all my files: 0 problems.

### Sources consulted
The Zurich text and morphology (`data`); Grassmann (`gra`) and Monier-Williams (`mw`) for the hapaxes and hard words
(*vijā́van*, *tárus*, *kavíkratu*, *ájma*, *vápuṣa*, √*bhand*); `freq RV3.1-7`, `lexmap` and `grep --all` for every
recurring lemma; after drafting each hymn `tr` (Griffith, Grassmann, Geldner, Elizarenkova, Renou) and Jamison's
commentary on III.1–7 (quoted briefly, with attribution, in the תרגומים / הערות bullets). Adopted from Jamison: 3.1.3/11
*apási* "labour" punning on *áp*; 3.1.6 the oppositional pairs (with *a-nadant* "not speaking falsely" as an alternative,
in the note; the line keeps Zurich's "not eating" with `(?)`); 3.1.9cd instrumentals of separation; 3.1.10 Heaven and
Earth as co-wives, the kindling sticks as "the two human ones"; 3.1.12 *akrá* "foal" `סייח (?)`; 3.1.20 *jánmañ-janman*
"at every birth" (not "generation after generation"); 3.1.20c "the bull" = Indra; 3.2.1 *dhiṣáṇā* = the ritual ground,
and the singular *r̥ṇvati* agreeing with the simile's axe (Zurich has plural: the grammar is overridden in the פירוק);
3.2.2 *cánohita* "delighted"; 3.2.9c *mártye* locative; 3.2.13b *divi-kṣaya*; 3.4.2 *ā́* √*yaj* "win by sacrifice" (the
closed circle of Tanūnapāt); 3.4.5 the unnamed doors; 3.5 the omphalos structure (5–6) and *yádī* = *yád ī* (3.5.8b,
10c; 3.6.3c); 3.7.4b *vaháto vahanti* (no "rivers"); 3.7.10d "the fault that has been committed" (no confession).
From Geldner: 3.1.9b *dhénā* "Stimmen" (= Book 7's `זרמי־דיבור`); 3.4.2d the worshipper "gebettet auf Schmalz"; 3.5.6a
the name R̥bhu; 3.6.2b *práyajyu* "(?)"; 3.7.9a √*vr̥ṣāy* "in Brunst".

### Decisions
- **F14 revised (the Agni refrain; 3.1.23 = 3.5.11 = 3.6.11 = 3.7.11, identical in all four):**
  `רוויה, אַגְנִי, רבת־נפלאות, זכייה בפרות,` / `תמיד־ביותר, לקורא (לך), הבא להצלחה;` / `יהי לנו בן, תולדה, מגופנו;` /
  `אַגְנִי, יהי רצונך הטוב הזה עמנו.` Pādas a and d as pre-set. **b:** *śaśvattamá* has one Hebrew, Book 2's
  `תמיד־ביותר` (2.38.1b), not the pre-set's `תמידית־ביותר`; Geldner and Jamison construe it with *hávamānāya* ("for the
  one who invokes most constantly", cf. 3.62.2), Grassmann and Renou with *saním*: the Hebrew keeps the source's order
  (*śaśvattamáṃ hávamānāya sādha* → `תמיד־ביותר, לקורא (לך), הבא להצלחה`) and both readings. **c:** *vijā́van* is
  "bodily, own" (Grassmann "leibeigen", MW "bodily, own", Geldner "leiblich", Elizarenkova "плоть от плоти"), not
  "fertile" (Renou, Griffith): `מגופנו` for the pre-set `פורה`. Until §8 is updated, each b and c line carries
  `[סטייה מן הנוסחה: …]`. In a, *purudáṃsa* and *śaśvattamá* are masculine like *saní* (not *íḷā*): the Hebrew
  feminine `רבת־` agrees with `זכייה` as well as with `רוויה` (said in the note).
- **The Āprī hymn 3.4:** 8–11 copy RV 7.2.8–11 character for character (and their פירוק Hebrew); 7a copies RV 2.3.7a's
  `שני כוהני־הקריאה האלוהיים, הראשונים`; 3.4.7 = 3.7.8 identical. *vánaspáti* `אדון־היער` (Books 2 and 7; not the §5.7
  draft `אדון העץ`); *sámidh* `זרד`; *barhís* `מצע העשב`; *uṣásā* (the dual "two dawns" = Dawn and Night) `שני השחרים`
  (Books 2 and 7 have the compound *uṣā́sānáktā* `השחר והלילה`); *íḍ* (3.4.3b, the third Āprī element) `רוויה`, as *íḷā*;
  the goddess Iḷā `אִילָה` (3.4.8b, copied). **Tanūnapāt** (3.4.2d, new) translated like Apāṃ Napāt `נכד המים`:
  `נכד־גופו` (*tanū́* `גוף`, *nápāt* `נכד`).
- **Recurring words fixed in this part (new or confirmed):** *jātávedas* `יוֹדֵעַ־הַנּוֹלָדִים` (vocalized first in each
  file); *vaiśvānará* `וַאישְׁוָנָרָה`; *mātaríśvan* `מָאטַרִישְׁוַן`; *viśvā́mitrāḥ* `בני וִישְׁוָמִיטְרָה` (as *vásiṣṭhāḥ*);
  *bhŕ̥gavaḥ* `בני בְּרִגוּ`; *sapátnī* `צָרָה` (vocalized: "troubles"); *siṃhá* `אַרְיֵה` (vocalized against *ā́rya*);
  *vírūpa* `שונה־הצורה`; *vibhā́vasu* `שטוּבו נהרה`, *dhiyā́vasu* `שטוּבו הגות`; *cánohita* `מרוצה`; *tárus* `עליונות`;
  *sā́dhadiṣṭi* `מביא־הזבח־להצלחה`; *apás* (adj., "the workers") `העושים` / `אנשי־המפעל`; *dī́dhiti* `הגיג` (Book 7);
  *kṣáya* `דירה`; *divé-dive* `יום יום`; *dyúbhiḥ* "by days" `בימים` (by sense); *úpāka* `מקרוב`; √*bhand* `הזהיר`;
  √*śamāy* `עמל`; √*vapuṣy* `השתאה` (√*pan* keeps `התפעל`); √*kā* `חשק`; √*ruc* caus. `הנציץ`; √*r̥* `נע`, *sám* √*r̥*
  "join" `חיבר`; √*vañc* `התפתל`; √*daśasy* `חנן`; *pr̥kṣá* `מזין` (Books 7, 2); *párijman* `הסובב־סביב`; *uṣarbúdh*
  `המתעורר־בשחר`; *ghr̥tā́ñc* `עתירת־החמאה`; *yájīyaṃs* `המיטיב־לזבוח יותר` (Book 2).
- **Escapes:** `[היתר שם]` for *bhāgá* "portion" (3.1.19d), *vā́jaśravas* "famed for prizes" (3.2.5b, an epithet, not the
  Kaṭha's father), *róhita* "red" (3.6.6b); `[היתר שער]` for *surétas* (3.1.16c) and *bhū́riretas* (3.3.11d), compounds
  of *rétas* that the 1–3-letter licence rule does not see.
- **Repeated lines:** 3.1.20d = 21a; 3.1.17b ≈ 18d; 3.4.7 = 3.7.8; 3.4.8–11 = 7.2.8–11; 3.6.2a = 7.13.2b; 3.6.6d = 7.17.3b;
  3.6.9d = 2.3.11c – all copied. **One listed difference, justified:** 3.1.21d `וגם בחיבתו הטובה נהיה נא.` against
  RV 10.14.6d `וגם בחיבתם הטובה.` (there the pronoun is plural and *syāma* was rendered in 6c; here it stays in its pāda).

### Open decisions for the user
- 3.1.1ab: Zurich's √*vaś* "you wanted me" (Oldenberg, Geldner) is in the line; Brereton / Jamison take *vákṣi* as the
  -si imperative of √*vah* and the hemistich as Agni's speech (in the note).
- 3.1.6a *ánadant*: "not eating" (Zurich) `(?)`, or Jamison's "not speaking falsely".
- 3.5.5a *ripó ágram* `הקצה … של התלולית (?)` (Jamison "mount"; Geldner "Gipfel der Erde").
- 3.4.7b = 3.7.8b *pr̥kṣá* `מזינים (?)`; 3.7.6c *dhā́nam aktóḥ* `קץ (?) הלילה` (Geldner).

### Progress log
- Drafted hymn by hymn, each saved and `fill` / `verify`-ed as soon as drafted (a scratch generator built each פירוק from
  the Zurich data and my per-word Hebrew); `tr` and Jamison after each hymn, then the תרגומים bullets and fixes.
- **Pass (a) fidelity:** 3.4.2d re-read with Geldner (the worshipper is the ghee-bedded one); 3.2.1d the verb's number;
  3.1.11a `במרחב` removed (*rájas*'s word; the source has only *uraú*); 3.7.2a the gender of *áśvāḥ* noted.
- **Pass (b) consistency:** a lexmap script over my lemmas against Books 7 / 2 changed *ghr̥tā́ñc*, *pr̥kṣá*, *párijman*,
  *uṣarbúdh*, *yájīyaṃs* to the earlier Hebrew; *apārá* (`שאין לה קץ`) and *sakhitvá* (`חברות`) moved off *vícarṣaṇi*'s
  `שאין לו גבול` and *ā́pya*'s `ידידות`; vírūpa one Hebrew in 3.1 and 3.4.
- **Pass (c) Hebrew:** the generated `translation-RV3.<n>.rtl.md` read through; `אֶל` / `אֵלֶּה` vocalized where the
  verifier or the reading needed it.
- `verify RV3.1-7 --strict`: no problems; `check_bible_quotes.py`: 0.

### The text on its own terms
- **Agni born of water and wood, father of himself** (3.1.3–14): the gods find him "in the waters", the seven rivers
  ("not clothed, not naked; old, young; one womb, seven voices") carry "one embryo"; the wood gives birth to him; he
  carries "the embryo of the father", sucks many mothers, finds "his father's udder" – the paradoxes of fire, which is
  born in every kindling and is always the same fire.
- **Every kindling is a birth** (3.1.20–21 *jánmañ-janman*; 3.5.7d "again and again he makes his two mothers new"):
  the ritual repeats the first sacrifice of Manu (3.2.1c "again"; 3.2.15d "placed by Manu").
- **The fire is assembled like a chariot** (3.2.1d): from pieces of wood, by the poets' "insight" – the craft image of
  the sacrifice.
- **Three firebrands** (3.2.9): one placed among mortals "for a meal", two gone to the upper world – the three fires of
  the cosmos.
- **The bringer of fire** (3.2.13, 3.5.9–10): Mātariśvan found the fire hidden and kindled it; Agni himself is called
  Mātariśvan.
- **Agni becomes Mitra** (3.5.4): kindled he is Mitra ("ally"), as Hotar Mitra, as Jātavedas Varuṇa – one god seen
  through his functions.
- **The Āprī as a closed circle** (3.4.2–3): the gods win by sacrifice "Grandson of himself", who is Agni; Agni
  sacrifices first to the Hotar, who is Agni.
- **Euphemism and silence**: the post "sends" the victim "to the gods", the slaughterer is "the Quietener" (3.4.10);
  3.7.10d asks Agni's favour "even for the fault that has been committed" – no confession, no guilt admitted.
- **Riddle speech**: "the track of the bird", "the hide of the grain", "the seven-headed" (3.5.5–6, 3.7.7); bulls and
  mares, the lord who mounts the females (3.7).

### Key parallels
- 3.1.23c (F14) *sūnús tánayo vijā́vā* "a son, offspring, of our own body" – [equivalent] 1 Kgs 8:19 `בִּנְךָ הַיֹּצֵא
  מֵחֲלָצֶיךָ`: the son of one's body as the object of the god's favour, a shared motif of cultures that never met.
- Mātariśvan bringing the hidden fire (3.2.13, 3.5.10) – the culture-hero who brings fire from heaven (cf. the Greek
  Prometheus in the notes), no biblical counterpart: [absent], recorded in the notes only.
- 3.7.10d *kr̥táṃ cid énaḥ … daśasya* – Geldner's "Vergib … die getane Sünde" is a false echo of the Psalms' vocabulary;
  the source asks for favour (√*daśasy* `חנן`), and the Hebrew keeps the Rigveda's reservation (§7.4).

### Proposals for the shared renderings
- **F14 (§5.7, §8):** b `תמיד־ביותר, לקורא (לך), הבא להצלחה` (regex `תמיד־ביותר לקורא \(לך\) הבא להצלחה`), c `יהי לנו
  בן, תולדה, מגופנו` (regex `יהי לנו בן תולדה מגופנו`); a and d unchanged. After the update, remove the
  `[סטייה מן הנוסחה: …]` escapes in 3.1.23bc, 3.5.11bc, 3.6.11bc, 3.7.11bc (the later copies 3.15.7, 3.22.5, 3.23.5
  follow the new text).
- **§5.7 *vánaspáti*:** `אדון־היער` (Books 2, 7), not `אדון העץ`.
- **Tanūnapāt** `נכד־גופו` (translated, as Apāṃ Napāt); a §3.1 row is not needed (no verifier hit), but a §5.7 line is.
- *jániman* "birth" (3.1.4d, 20a) `לידה` beside Book 7's "generations" `דורות` – a split by sense (Jamison: the two
  stems are variants), for the round's harmonization; *dhénā* `זרמי־דיבור` confirmed (Geldner "Stimmen").
- Names in the files (no §3.1 row needed): the Bhṛgus `בני בְּרִגוּ`, `בני וִישְׁוָמִיטְרָה`; *dhiṣáṇā* transliterated
  `דְּהִישַׁנָה` (Book 7's goddess; here the ritual ground, Jamison).
- Splits recorded for the harmonization: √*vañc* `התפתל` (Book 7 `סטה`); √*yam* with *ā́* "rein in" `רוסן` (3.6.8d);
  *yogyā́* `רתמה` (Book 7 `מפעל`); *ágra* "tip" `קצה` (adverb *ágre* `בתחילה`); *sakhitvá* / *sakhyá* both `חברות`.

### Lessons for the guidelines
- **A scratch generator that builds the פירוק from the base's morphology** (form, lemma, decoded grammar, the meaning
  from the earlier files' פירוק, my Hebrew per word) let one translator do 372 pādas with full analysis; its weak points
  were the meanings of homonyms folded together by `lexmap` (√*hr̥* 1/2, √*vas* 1/2/3) – each needs an explicit meaning.
- **A pre-set formula is checked against the dictionaries before its first copy**: F14's *vijā́van* `פורה` followed one
  translation (Renou) against Grassmann, MW and Geldner.
- **Notes must not use the reserved words even as contrast** ("not forgiveness"): the 3.7.10d note was rewritten to
  describe what √*daśasy* is, not what it is not.


### Review (reviewer 1)
Independent fidelity review of all 372 pādas (2026-11-15): every `>` line against the Zurich text and morphology (`data`),
the פירוק against the line, `lexmap` over the part against Books 7 / 2, F14 (four copies identical), the Āprī lines
3.4.8–11 = 7.2.8–11 and 3.4.7a / 3.6.9d against 2.3 (identical), names vocalized at first occurrence (all), the intros
and notes against the lines. The grammar fields of the פירוק match Zurich in every word (checked by script: person,
number, mood, tense, voice); the lines render every content word. **5 lines fixed**, plus the פירוק glosses and the
intros below. After the fixes: `build RV3.1-7`; `verify RV3.1-7 --strict`: no problems (the one justified 10.14.6d
difference); `check_bible_quotes.py`: 0.

| Label | Before | After | Why |
|---|---|---|---|
| 3.1.4c | `נעו אליו הסוסות` | `נעו (אליו) הסוסות` | `אליו` is not in the source (*abhí* is `אֶל` of `כְּאֶל`) |
| 3.2.6c | `מבקשים שירות (וגם) ידידות` | `מבקשים מחווה (וגם) ידידות` | *dúvas* is `מחווה` in Book 7 (7.20.6c, 7.22.4c): a split with no difference of sense |
| 3.2.9d | `הלכו אל קרובן` | `הלכו אל בן־אחוותן` | *jāmí* `אחווה` (7.72.3b, 10.10; here 3.1.11d `בנות־האחווה`); `קרוב` is *bándhu*'s (3.1.3b, 10c) |
| 3.4.1a | `היה קשוב לנו` | `היה לנו` | *bodhi* is √*bhū* (Zurich), `היה` in Books 7 and 2 (7.32.11c, 2.2.11a …); "attentive" (√*budh*) stays in the note |
| 3.5.8d | `הרחיב לו אַגְנִי` | `הרחיב (לו) אַגְנִי` | no dative in the source |

- **The פירוק's meaning field (92 glosses):** the drafting generator had folded homonyms, so the meaning (not the Hebrew,
  not the grammar) was wrong: *sám* "אושר" → "יחד" (9), simile *ná* "לא" → "כמו (בדימוי)" (11), preverb *ví* "עוף" →
  "לרווחה" (9), *íd* "רוויה" → "אכן" (7), √*īḍ* "רוויה" → "להתפלל", √*yā* "אשר" → "ללכת" / *īmahe* "להתחנן", *íṣ*
  "לשלוט" → "רענון", √*iṣ* → "לבקש" / "לשגר", √*nī* "מטה", √*mā* "אל", √*kā* "מה", √*śās* "ישן", √*viś* / √*viṣ* "שבט",
  √*vas* "לחפוץ" (→ "ללבוש" / "לשכון" / "להפציע" by form), √*sā* "הוא", √*ās* "להיות", √*gr̥* (*járasva*) "להלל" →
  "להתעורר", √*śubh*, *áṅga* "אכן", *ápi* "ידיד", *ā́pya* "מימי", *kā́vya* "הקַוְיָה", *bhāgá* "בהגה", *dákṣa* "דקשה",
  *dhā́rā* "חוד", *dhána* "קץ", *vŕ̥dh*, *yuvatí*, *ínvant*; and the nested quotation marks of 3.6.4b.
- **Notes:** 3.7.10d "המשורר אינו מודה באשמה" and "בלשון של חנינה" removed (no confession or pardon vocabulary, even as
  contrast); 3.2.6c, 3.2.9d, 3.4.1a notes follow the new lines.
- **Intros (said what the lines do not):** 3.1 (`אורות השחר` as a gloss of "the ruddy ones", `עטין אביו`); 3.2 (the axe
  quote; Mātariśvan "brought it from heaven" → "set it down, whose dwelling is in heaven"); 3.3 (Manu did not seat the
  Hotar; "the poet pours out his song" → the line's words); 3.4 (`קשובה`; `גיבור`, not `בן`; the quote of 7c); 3.5 (Agni,
  not Ṛbhu, protects "the hide of the grain"; `התבסמות`; Mātariśvan "found" it – not in the line); 3.6 (the ladle as
  "tongue", "the pole of order", "the 33 gods with their wives" – misquotes); 3.7 ("the rays" and "as to one woman" –
  not in the lines; `בן תְּוַשְׁטָר`; "pardon … not confession" removed).

**Rulings left for the coordinator:**
- 3.2.1d *r̥ṇvati* is 3 sg. (Zurich's PL is wrong; Jamison: it agrees with the simile's axe); the Hebrew keeps the plural
  `מחברים` of the sense subject (the priests). Keep, or `מחבר` with the subject left open?
- 3.7.3d `השכין הרחק`: *prá* (3c, already `קדימה`) + caus. √*vas* "made them leave" (Jamison) – `הרחק` renders the
  compound's sense outside `( )`; `(הרחק)` or `הוציא` are the alternatives.
- √*dhā* `העמיד` (3.1.3a, 3.2.5a, 3.2.13b) beside `שם` (the other √*dhā* lines of the part): both are Book 7 / RV 10 renderings of √*dhā*;
  the corpus has not fixed when `העמיד` applies.
- √*vr̥* "cover" `עטוף` (3.3.5c) against RV 10's `כסה` (10.16.7b, 10.18.11d) – the corpus is mixed already.
- The §11.29 splits (*jániman*, √*vañc*, *yogyā́*, *ágra*) were left as merged.

## RV3.8–3.17 (part 2: the sacrificial post, Agni, Indra and Agni; translator 2, Round 9 run 1)

### Scope
RV 3.8–3.17, 297 pādas: **3.8 the sacrificial post** (44; triṣṭubh with anuṣṭubh 3 and 7), Agni 3.9 (36; the fugitive
fire), 3.10 (35; uṣṇih), 3.11 (27; gāyatrī), **Indra and Agni 3.12** (27; gāyatrī), Agni 3.13 (28), 3.14 (28), 3.15 (28;
7 = F14), 3.16 (24), 3.17 (20). Ten annotated files, ten intros, built (`build RV3.8-17`); `verify RV3.8-17 --strict`: no
problems (one listed, justified repeated-line difference, below); `check_bible_quotes.py` on all my files: 0 problems;
`selftest`: 0 failures.

### Sources consulted
The Zurich text and morphology (`data`); Grassmann (`gra`) and Monier-Williams (`mw`) for the hapaxes (*anehás*,
*nicirá*, *tr̥ṣṭá*, *vihavá*, *kṣetrasā́dhas*, *apiśarvará*, *śīrá*, *śreṇiśás*, *tośá*, *kavichád*, *nīthāvíd*,
*aptū́rya*, *bárhiṣṭha*, *sahovŕ̥dh*); `freq RV3.8-17`, `lexmap` and `grep --all` for every recurring lemma; after
drafting each hymn `tr` (Griffith, Grassmann, Geldner, Elizarenkova, Renou) and Jamison's commentary on III.8–17 (quoted
briefly, with attribution). Adopted from Jamison: 3.8.4 (Kane: the image of the Upanayana boy "led up"), 3.8.6 (the
number disharmony *vaḥ* / *vánaspate*), 3.8.10cd (the gods, not the posts, are the subject of *avantu*: left open in
the Hebrew), 3.9.2a (*vanā́* instr. of *ván*), 3.9.4b (*saścát* "parched places" – in the note; the line keeps Book 7's
`רודפים`), 3.9.5d (*mathitá* "churned" and "stolen"), 3.10.6b (*yáto jā́yate* "as soon as he is born"), 3.11.3c
(*taráṇi*: advancing to the goal), 3.11.5c (*tū́rṇi* "advancing"), 3.13.2ab (two *yásya* clauses hanging off *ŕ̥tāvā*),
3.13.3b (*áthā hí ṣáḥ* a separate clause), 3.14.4d (*kṣitī́ḥ* the goal of *abhí*, "(like) the sun to men"), 3.15.3d,
3.15.4c, 3.16.1d, 3.17.3b (*uṣásaḥ* ablative: "births from Dawn", against Zurich's NOM.PL – the פירוק says so), 3.17.5
(the earlier, better Hotar). From Geldner: 3.8.10b *caṣā́la* "Knauf"; 3.9.8b *śīrá* "scharf"; 3.12.8 *taviṣá* "Kräfte".

### Decisions
- **3.8, the post:** *yū́pa* is not in the hymn; the title and the notes say `עמוד הזבח` (renderings §5.7). *vánaspáti*
  `אדון־היער` (Books 7, 2, 3.4); *sváru* `יתד־הזבח` (Book 7, 7.35.7c) for the posts in a row, with Jamison's "chip" in
  the note; *svádhiti* `גרזן`; √*añj* `קישט` (never `משח`; the notes say "מורחים בחמאה", not "מושחים"); √*śri* active
  `השעין`, middle `נשען` / imperative `הִשָּׁעֵן` (*út śrayasva*); √*mi* `קבע`; √*vr̥śc* `כרת`; √*takṣ* `חישל`;
  *várṣman* `גובה`; *súmiti* `מדידה טובה` with Zurich's √*mā* `מדד` (the √*mi* reading in the note); *caṣā́lavant*
  `בעל־טבעת־הראש`; *haṃsá* `אווז` (renderings §11.28); *śreṇiśás* `בשורות`; √*yat* (middle, "take one's place in line")
  `מתיישר` as 7.79.2b; *śŕ̥ṅga* / *śr̥ṅgín* `קרן` / `בעל־קרניים`; *vihavá* `קריאה מתחרה`; *śatávalśa* /
  *sahásravalśa* `בעל־מאה־ענפים` / `בעלי־אלף־ענפים`; *devayā́* `המתחנן לאלים` (7.68.4a), kept apart from *devayánt*
  `שוחר־האלים` (Jamison 3.8.5–6).
- **The fugitive fire (3.9):** *ván* `עץ`; *nivártana* `חזרה`; √*mr̥ṣ* `שכח` (*pramŕ̥ṣe* `לשכחה`); *tr̥ṣṭá* `מחוספס`;
  *nicirá* `קשוב`; *saścát* `רודף` (Book 7); *siṃhá* `אַרְיֵה`; *tiróhita* `המוסתר`; √*math* `נחבט` (the §5.7 pre-set
  `חבט` for the fire-churning; "stolen" in the note); *apiśarvará* `לפנות בוקר`; *śīrá* `חד`; *sudī́diti* `טוב־ההארה` =
  *sudītí* (Grassmann: the same word); *anehás* `שאין בו פגם`; *suprátūrti* `טוב־הפריצה`.
- **Indra and Agni (3.12):** *indrāgnī́* `אִינְדְּרָה ואַגְנִי` (Book 7); *nábhas* `ערפל` (7.97.6d); *iṣitá* `משוגר`;
  *kavichád* `שמחי־המשוררים` (Grassmann's sense; the line carries `[היתר שער: שמחי …]`: the חי gate reads שׂמחי as
  ש־מ־חי); *tośá* `מטפטף` (Jamison "drip"); *sajítvan* `המנצח־יחד`; *vājasā́tama* `הזוכה בפרס ביותר`; *ukthín*
  `בעל־האמירות`; *nīthāvíd* `יודע־הלחנים` (`נעימה` is *sā́man*'s); *dāsápatnī* `נשות הדָּאסָה` (1.32.11a); *taviṣá*
  `העצומים`; *aptū́rya* `זריזות`; √*bhūṣ* `התייצב`; *tr̥mpatām* 3rd dual (Zurich: 2nd; the פירוק says so).
- **Recurring words fixed or confirmed:** *śárman* plural `מחסות` (2.25.5b; 3.13.4a, 3.15.5a); *ānuṣák* `בסדר רצוף`;
  *áṣāḷha* `שאין לגבור עליו`; *ásredhant* `בלי כשל` (7.59.6c); *devávīti* `רדיפת־האלים`; *ghr̥tánirṇij*
  `לבוש־חמאה־מזוקקת`; *kavíkratu* `בעל רצון־המשורר`; *supráṇīti* `טוב־ההנהגה` (its precedent; *sunīthá* has the same
  Hebrew since 2.8.2a – an older collision, kept in 3.8.8a `טובי־ההנהגה`); *vyùṣṭi* `בהפציע`; *yajátha* `לזבוח`;
  *dhárman* `יסוד`; *yájamāna* `הזובח`; *śáṃ yóḥ* `לאושר ולרווחה`; *bárhiṣṭha* `הרם ביותר` (superlative of *br̥hánt*);
  *várṣiṣṭha* `הגבוה ביותר`; *tuvidyumná* `עצום־ההדר` (`רב־הדר` is *dyumánt*'s); *tokávant* `רב־עוללים` (*tóka* `עולל`);
  *sahásravant* `רב־אלפים` (`בעל־אלף` is *sahasrín*'s); *puṣṭimánt* `רב־שגשוג`; *sudógha* `טוב־החליבה`; *suśárman*
  `טוב־המחסה`; *vidyúdratha* `בעל־מרכבת־הברק`; *śocíṣkeśa* `בעל־שיער־הבערה`; *náma-ukti* `אמירת־הקידה`;
  *uttānáhasta* `פשוטי־הידיים`; *vandhúra* `מושב־הרכב`; *adroghá* `שאין בו שקר`; *agótā* `חוסר־פרות`; *avī́ratā*
  `חוסר־גיבורים`; *ājā́ni* `הולדה` (not `לידה`, *jánman*'s); *sáttar* `היושב`; *śévr̥dha* `מגדיל־הנועם`; *vr̥trahátha*
  `הריגת־וְרִטְרָה`; *cákri* `עושה`; *sāsahí* `גובר`; *vánitar* `זוכה`; √*pruṣ* `זילף`; √*dru* `רץ`; √*tij* (middle)
  `מושחז`; *bodhi* = √*bhū* `היה` (3.15.2b) and √*budh* `התעורר` (3.14.7c), as Zurich has them.
- **Splits by sense (recorded):** *aktú* "ointment" `קישוט` (3.17.1b, with √*añj*) beside Book 7's "night" `לילה`;
  √*yat* `מתיישר` (3.8.9a, as 7.79.2b) / `נאבק` (3.16.4c, as 7.76.5b); *purástāt* with a genitive `לפני` (3.8.2a) beside
  the adverb `מלפנים` (3.8.9c).
- **Repeated lines:** 3.11.4c = 7.16.12b (copied); 3.8.9d ≈ 7.47.3b and 3.16.2a ≈ 7.18.25a (copied, changing only what
  the source changes); 3.15.7 = F14 (3.1.23, character for character); **one listed difference, justified:** 3.17.4d
  `עשו האֵלִים טבור האלמוות.` against 2.40.1d `(אותם) עשו …` – there the object is supplied in brackets, here it is the
  `אותך` of 4c. First copies for later parts: 3.8.3d (= 3.24.1d), 3.10.9d (= 3.29.12d), 3.9.9 (= 10.52.6); similar:
  3.12.7c ~ 3.37.9c, 3.14.4a ~ 3.18.4a.

### Open decisions for the user
- 3.8.3c *súmitī mīyámāno*: Zurich's √*mā* "measured with good measure" (Grassmann) in the line; √*mi* "well fixed"
  (Geldner, Renou) in the note.
- 3.9.5d *mathitám* `שנחבט` ("churned") – Renou and Jamison prefer "stolen"; the Hebrew cannot hold both.
- 3.11.3c *árthaṃ hy àsya taráṇi* `כי (אל) יעדו (הוא) חש` (Jamison's "it is for him to advance to his goal").
- 3.12.3a *kavichád* (hapax): "delighting in poets" (Grassmann) against "appearing as poets" (most) – `שמחי־המשוררים`.
- 3.17.3b *ājā́nīr uṣásaḥ*: Jamison's ablative (`שלוש הולדות – מן השחר`) against Zurich's NOM.PL / Geldner's "mothers".
- 3.14.4d: Jamison's reading against the causative morphology (`מפיץ (אורו)`).

### Progress log
- Drafted hymn by hymn, each saved, `fill`-ed and `verify`-ed as soon as drafted, with a scratch generator that builds
  each פירוק from the Zurich data and my per-word Hebrew. **The meaning glosses are keyed on the exact Zurich lemma**
  (with its homonym number: √*vid* 1 "find" / 2 "know", √*pā* 1 / 2, *náva* 1 / 2), from a table I wrote and checked
  lemma by lemma; *ná* has no default (each occurrence gets "לא" or "כמו (בדימוי)" by hand) – the review's 92 folded
  glosses could not recur. `tr` and Jamison after each hymn; then the תרגומים bullets and the fixes.
- **Pass (a) fidelity:** 3.9.8a `נסכו לטוב־הטקס` (Agni the recipient, not the libation); 3.10.3c `שם (לו)` and 3.17.1b
  `(הוא) מקושט` (added pronouns in brackets); 3.13.7a `(טוב)` removed; 3.8's heading without `משיחת`.
- **Pass (b) consistency:** a lexmap script over my lemmas against Books 7 / 2 / 3.1–7 changed *ānuṣák*, *áṣāḷha*,
  *ásredhant*, *devávīti*, *devayā́*, *ghr̥tánirṇij*, *kavíkratu*, *supráṇīti*, *vyùṣṭi*, *yajátha*, *várṣman*, the
  plural of *śárman* to the earlier Hebrew; then every gloss of the part listed and re-read (6 corrected: *devayā́*,
  *nítya*, *anamīvá*, *amŕ̥ta* n., *yátas*, √*prath*).
- **Pass (c) Hebrew:** the generated `translation-RV3.<n>.rtl.md` read through; `אֵל` / `אֵלִים` / `אֵלֶּה` / `אֶל` / `אַל`
  vocalized; names vocalized at their first occurrence in each file.
- `verify RV3.8-17 --strict`: no problems; `check_bible_quotes.py`: 0; reserved words of §7.4 / §7.1 grepped in notes
  and intros: none.

### The text on its own terms
- **The post is a tree that is reborn** (3.8): anointed "with divine honey", dressed and wrapped "like a young man",
  "born, he is born in the brightness of days" (5a), and at the end asked to sprout a hundred branches – the felled tree
  stays alive in the rite (11ab).
- **The posts become gods** (3.8.6c, 9d): "they, the gods, the posts standing", "the gods go to the gods' fold"; they
  stand like a flock of geese in a row and look like the horns of cattle (9a, 10a).
- **The fugitive fire** (3.9.2–6): Agni, "delighting in the wood", left for his mothers the waters; the gods found him
  "in the waters, like a lion"; Mātariśvan led him back – and the poets remind him that he came back before.
- **3,339 gods** served Agni at the first rite, sprinkled ghee and strewed the grass (3.9.9 = 10.52.6).
- **The fire moves forward**: "an advancing chariot, ever new" (3.11.5c), "speeding to his goal" (3.11.3c), mounting the
  ritual places as a chariot (3.14.1a, 3.14.3d).
- **Indra and Agni as one dual god** (3.12): one name in the dual, "victorious together", who shook the ninety forts
  "in one deed".
- **Night and its dangers** (3.15): the fire that burns on "in the black ones" drives off the rakṣas's diseases.
- **What they feared** (3.16.5): "poverty, lack of heroes, lack of cows, reproach" – the list of a herdsman's misfortunes.
- **A better sacrificer than Agni** (3.17.5): an earlier Hotar, "who sacrificed better", whose "foundation" Agni must
  follow – the rite repeats a first pattern (1a "according to the first foundations"; 2d "as at Manu's").
- **Three lives, three births** (3.17.3): the three fires kindled at dawn.

### Key parallels
- 3.8.11a – [divergence] Job 14:7 `אִם-יִכָּרֵת וְעוֹד יַחֲלִיף`: the felled tree that sprouts again; in Job a hope the
  tree has and man lacks, here a blessing that passes from the post to the sacrificer's people – a shared motif of
  cultures that never met.
- 3.14.5b – [equivalent] 1 Kgs 8:22 `וַיִּפְרֹשׂ כַּפָּיו הַשָּׁמָיִם`: hands spread out in prayer and offering.
- 3.15.1c – [equivalent] Ps 91:2, 5–6 (`מַחְסִי`, `מִפַּחַד לָיְלָה`, `מִדֶּבֶר בָּאֹפֶל`): the god as shelter from
  the diseases and demons of the night; *śárman* is `מחסה` in every book, so the Hebrew meets the Psalm's word – said in
  the note.

### Proposals for the shared renderings
- **§5.7 √*math* / √*manth*:** `חבט` confirmed in 3.9.5d (*mathitá* `שנחבט`), with "stolen" in the note.
- **New recurring words** (list above under Decisions): *sváru* `יתד־הזבח`, *caṣā́la* `טבעת־הראש`, *vihavá*
  `קריאה מתחרה`, *ájāni* `הולדה`, *taviṣá* `עצום`, *bárhiṣṭha* `הרם ביותר`, *tuvidyumná* `עצום־ההדר`, *devayā́*
  `המתחנן לאלים`, *śárman* pl. `מחסות`.
- **Tool (for the coordinator):** the `חַי` gate reads `שמחי` (*śmēḥē*, "glad") and `שבחי` ("my praise") as ־חי:
  exempt the forms of שָׂמֵחַ and שֶׁבַח (as `לשאול`, `מבקשת`); 3.12.3a carries a `[היתר שער]` meanwhile, and 3.15.2d was
  rephrased `על השבח שלי`.
- **Split for the round's harmonization:** *sunīthá* (2.8.2a, 3.8.8a) and *supráṇīti* (Book 7, 3.15.4d) share
  `טוב־ההנהגה`; *aktú* "ointment" `קישוט` / "night" `לילה`.
- **For translator 1's file (not changed):** 3.1.23a's gloss of *íḍā* reads "אילה" (the goddess's name) for the common
  noun; 3.15.7a has "רוויה, שפע".

### Lessons for the guidelines
- **Key a scratch generator's meaning glosses on the exact Zurich lemma, homonym number included, and give the
  look-alike particles no default**: a per-lemma table written and read through once (≈ 500 lemmas for 300 pādas) costs
  less than a review of folded glosses, and *ná* forced per occurrence cannot fall back to "לא".
- **Run the consistency script before the intros**: twelve of my new words had a Book 7 / Book 2 precedent that only
  `lexmap` showed (*ásredhant* `בלי כשל`, *devayā́* `המתחנן לאלים`, *vyùṣṭi* `בהפציע`).

### Review (reviewer 2)
Independent fidelity review of all 297 pādas (2026-11-16): every `>` line against the Zurich text and morphology
(`data`), word by word beside the פירוק (script: every Hebrew word of each line is covered by a פירוק rendering or
stands in `( )` – no unbracketed additions found beyond 3.8.4a's unglossed *ā́*); every meaning gloss of the part
listed by lemma (511 pairs) and read against the lemma; `lexmap` over every part-2 lemma marked "more than one Hebrew"
against Books 7 / 2 / part 1 (all inflectional variants, or splits already recorded); F14 (3.15.7 = 3.1.23) and the
copied lines identical; names vocalized at first occurrence; §7.4 / biblical idiom grepped in lines, notes and intros
(none in lines; one `משיחת` in a note); the ten intros and ten "ההקשר" paragraphs against the lines. The translator's
grammar fields match Zurich throughout. **2 lines fixed**, plus glosses, notes and intros below. After the fixes:
`build RV3.8-17`, `build RV3.7`; `verify RV3.1-17 --strict`: no problems (the two justified differences, 10.14.6d and
2.40.1d); `check_bible_quotes.py`: 0; `selftest`: 0 failures.

| Label | Before | After | Why |
|---|---|---|---|
| 3.8.11c | `אתה, אשר הגרזן הזה, המושחז,` | `אותך, אשר הגרזן הזה, המושחז,` | *yáṃ tvā́m* is accusative (the object of *praṇinā́ya*, 11d) |
| 3.12.6b | `של נשות הדָּאסָה ניערתם` | `נשות הדָּאסָה, ניערתם` | *dāsápatnīḥ* is an accusative adjective of *púraḥ* ("having the Dāsa as lord"), not a genitive: "forts of the Dāsa's wives" misread it; `נשות הדאסה` (1.32.11a) kept, in apposition; the note says so |

- **פירוק:** 3.8.4a *ā́* rendered `הנה` (was "–", though the line has `הנה`); 3.9.1d *anehás* gloss "שאין לו משווה"
  → "שאין בו פגם, ללא דופי" (the line's sense); 3.14.3c *sīm* "אותה" → "אותו, אותה"; 3.17.1b *aktú* "משחה, קישוט" →
  "קישוט, מריחה" (√*añj* never `משח`, glosses too); **3.7.5d** *íḷā* "אילה" (the goddess's name) → "רוויה" (the
  common noun; the goddess `אִילָה` stays only in 3.4.8b). 3.1.23a already reads "רוויה".
- **Headings and notes:** 3.11's first section `(1–3)` → `(1–4)` (stanza 4 had no heading); 3.8 "ההקשר" `משיחת
  העמוד` → `מריחת העמוד`; 3.12.6b note rewritten for the apposition.
- **Intros / "ההקשר" (said what the lines do not):** 3.8 "על פסגת הארץ" → "על גובה הארץ" (3b); 3.9 "מבקשים שלא ישכח
  לחזור" → the line's words (2c is a statement, open to two readings); 3.10 the imperative *bharata* and the
  imperative *vardhantu* were told as facts; `שם לו` → `שם (לו)`; 3.11 "אל האלים" (not in 3c / 5c); 3.12 "נגלית באזורי
  האור" (9c says only `נגלתה`; the realms are 9a's object) and the forts; 3.13 "מחסים" → `מחסות`, "מן השמים ומן המים"
  → "בשמים", "במים" (4d locatives), "אושר מן הבערה" → "יבער לאושר"; 3.14 "שיטעם" → "שיטעים" (*svada* causative sense);
  3.15 "להעניק מחסות" (no such verb: *vakṣi* "convey"), the imperatives *bhāhi* / *néṣi* / *párṣi* told as facts, "כשתי
  פרות" and "כמי שמעניק את שתי המחצות" (5d / 6b depend on *pīpaya* "make swell"); 3.16 "אל העושרים" (2b: the riches
  are *in* him), "עוני … וחרפה" → the line's `דלות` … `גנאי`; 3.17 "בשביל הארץ ובשביל השמים" (Jamison's
  alternative, not the line: `את כהונת־הקריאה … של הארץ`), the misquote "לבוש־החמאה־המזוקקת", and "אַגְנִי זובח כמו
  (אצל) מנו" (2d is the imperative `הַעֲבֵר`).

**Rulings left for the coordinator:**
- 3.15.2c *nítya* `משלך` against Books 7 / 2 `קבוע` (7.88.6a, 2.2.11d, 2.27.12b): kept as a split by sense ("one's
  own offspring", Grassmann *eigen*), but 7.88.6a's *āpír nítyaḥ* is arguably the same sense – harmonize one way.
- 3.12.4a `את שני המטפטפים` and 3.14.3a `שני השחרים`: `שני` renders the dual outside `( )` (as 3.4.6); keep as the
  book's dual convention, or `(שני)`?
- 3.8.10c *vāghádbhiḥ* (instrumental) `שומעים לאנשי־הטקס` – Geldner's sense; the case relation is the note's
  ("(the call) by the priests"). The gloss "כוהני הפולחן" differs in wording only from the Hebrew `אנשי־הטקס`.
- 3.12.7b *úpa* is rendered only inside `(אליכם)`.

## RV3.18–3.29 (part 3: Agni 3.18–3.28 and the fire drill 3.29; translator 3, Round 9 run 1)

### Scope
RV 3.18–3.29, 316 pādas: Agni 3.18 (20), 3.19 (20; the choice of the Hotar), 3.20 (20; Agni and the All-Gods at dawn),
3.21 (20; the fat drops of the animal sacrifice), 3.22 (20; the *purīṣya* fires; 5 = F14), **3.23 (20; the fire churned
by Devaśravas and Devavāta, the "track of Refreshment"; 5 = F14)**, 3.24 (16), 3.25 (15), Vaiśvānara 3.26 (36; "I am
Agni", 7), 3.27 (45), 3.28 (20; the cakes of the three pressings), **3.29 (64; the fire drill)**. The first translator 3
drafted 3.18–3.28 and stopped on a quota limit (3.18–3.23 built, 3.24–3.28 not); this restarted translator 3 checked
those drafts as its own (below), drafted 3.29, built and verified the part. Twelve annotated files, twelve intros;
`build RV3.18-29`; `verify RV3.18-29 --strict`: no problems (0 repeated-line differences); `check_bible_quotes.py` on all
part-3 files: 0 problems.

### Sources consulted
The Zurich text and morphology (`data`); Grassmann (`gra`) and Monier-Williams (`mw`); `freq RV3.29`, `lexmap` (the whole
map, scripted against Books 7 / 2 / 3.1–17 and RV 10) and `grep --all`; `tr` (Griffith, Grassmann, Geldner,
Elizarenkova, Renou) after drafting each stanza group. **Jamison not consulted**: the commentary is not on this VM
(`sources/Jamison--Rigveda-commentary/` holds only its README; the UCLA site refuses scripts, prompt note of 2026-12-18).
The saved drafts 3.18–3.28 cited Jamison ~95 times (English wordings such as "glossy forearms", "arenas of competition",
"teamed steed", "fertile soil", "the crackling", and his views on single words). They were written on a VM without
the file, so they could not be checked against the text and were probably quoted from memory (guidelines §5.2,
"Sanskrit and Avestan": require `tr` / the text before any quotation). **Every Jamison attribution was removed**: the
English wordings were deleted; observations that can be read off the text (ring composition, word counts, the
-thitaḥ / -dhitaḥ rhyme, a word's repetition) were kept as our own; readings that need an authority were kept only
where `tr` shows them (Geldner, Renou) or were reworded as possibilities ("אפשר", "ייתכן"). Each file's header now
says that Jamison was not available. Unverified names (Oldenberg, Sāyaṇa, Thieme, K. Hoffmann, Klein, Kümmel) were removed
with them.

### Decisions
- **√*manth* `חבט`, one Hebrew** (renderings §5.7, §11.30; 3.9.5d): the first draft of 3.23 had `חבץ` ("churn") against
  the merged row; 3.23.1a `נחבט החוצה`, 2a `חבטו`, the notes, heading and intro were aligned, and 3.29 follows
  (*manthāma* `נחבוט`, *mánthata* `חִבְטוּ`, *mánthanti* `חובטים`, *nírmathita* `נחבט החוצה`, *adhimánthana*
  `מצע־החבטה`, *sunirmátha* `חבטה טובה`). The dictionaries' sense ("twirl, churn", Grassmann *quirlen*) is in the notes;
  see Proposals.
- **The fire drill (3.29):** *aráṇi* `עצי־השפשוף` (Book 7, 7.1.1a; not the §5.7 draft `עץ ההצתה`); the lower stick
  *viśpátnī* `אדונת־השבט` (2.32.7c) and *uttānā́* `בפשוקה` (2.10.3a, the same image); *prajánana* `כלי־ההולדה`;
  *garbhíṇī* `הרות` (as KU2 4.8b); *právītā* `כשנרדפה` (√*vī* `רדף אחר`, with *prá* "impregnated": the note);
  *aruṣástūpa* `בעל־הציצה־האדמדמה`; *íḷāyāḥ putráḥ* `בן הָרְוָיָה` and *iḷā́yās padé* `בעקבות הָרְוָיָה` (as 3.23.4b);
  *nā́bhi* `טבור`; Tanūnapāt `נכד־גופו`, Narāśaṃsa `קילוס־הגברים`, Mātariśvan `מָאטַרִישְׁוַן` (3.4 / 3.2 / 3.5);
  *āsurá* `(עובר) האַסוּרָה` and *ásura* `אַסוּרָה` (14d); *sárga* `שילוח`, *sárīman* `מרוצה`; *saptáhotar*
  `בעל־שבעת־כוהני־הקריאה`; *sanakā́t* `מאז ומעולם` (as *sanā́t*); *agrū́* `רווקה` (7.96.4a); √*rabh* `אחז` (new);
  *vīḷújambha* `איתן־הלסתות`; *asremán* `שאין בו כשל`; *ádvayant* `שאין בו כפילות` (not *advayāvín*'s
  `חסר־כפל־הלב`); *prayā́* `שעטה`; *dyumnávant* `בעל־הדר`; *devāvī́* `רודף־האֵלִים` (√*vī*); *ánivr̥ta* `בלתי מעוכב`;
  *tŕ̥ṇa* `עשב`; ní √*miṣ* `מעפעף` (RV 10.190.2d). 12d copies 3.10.7b character for character.
- **Imperatives vocalized** where the past is spelled alike: `חִבְטוּ`, `הוֹלִידוּ`, `עֲשׂוּ`, `הַגְדֵּל` (3.29).
- **3.29.15a** *amitrāyúdhaḥ*: Zurich F.PL (agreeing with *prayā́ḥ*); the Hebrew follows Grassmann and Renou (the Kuśikas
  fight): `הנלחמים`, said in the note.
- **Fixes in the saved drafts (as my own, beyond the Jamison removals):** 3.26.3cd *naḥ* moved back into its own pāda
  (`הוא, אַגְנִי, לנו – …` / `ישים אוצר …`: the draft had carried `לנו` into 3d, against the one-line rule);
  3.28.4d `אינם מפרים – במועצות – החכמים` (the draft's `במועצות החכמים` read as a construct, "the councils of the
  wise"); 3.27.13b *tirás* `דרך` (Book 7's word, 7.9.2d; was `מבעד ל־`); 3.23.4b the פירוק Hebrew of *íḷāyāḥ* / *padé*
  was swapped; glosses: *dhíṣṇya* "השייך למקום הפולחן" (was "הקדוש": the קדש gate's root, even in a gloss),
  √*śak* "להיות מסוגל" (was "לוכל"); 3.22.2a note "בתים" → "שורות"; 3.28.6a the note says *ā́hutim* is an object of
  *juṣásva* (Geldner, Renou).
- **Intros and "ההקשר" paragraphs aligned with the lines:** 3.18 (a misquote, `רבות־השקר הן`); 3.21 (2d "for the men of
  the sacrifice" → `לנו`; 5b the subjunctive `נִתֵּן` was told as "they offer"); 3.22 ("like a race-horse that won" →
  the line's words); 3.23 (`חבט`); 3.25 ("kindled in the house of the waters" → `של המים` … `בבית`); 3.26 (9d is
  "carry across", not "protect"); 3.27 (four misquotes in word order; *dákṣa* as father and son, the first person of
  10a); 3.28 (`כי תתרצה`, not "if"; 4d).
- **F14** 3.22.5 = 3.23.5 = 3.1.23 character for character (checked by hash; `verify` formulas pass).

### Open decisions for the user
- √*manth* `חבט` (binding) against `חבץ` (the dictionaries' "churn"; first draft of 3.23): one Hebrew for 3.9.5d, 3.23,
  3.29 – Proposals.
- 3.29.11a *āsurá* `עובר האַסוּרָה` ("the Asura's embryo", Renou "fils de l'Asura") against an adjective ("the asuric
  embryo", Geldner); 3.29.9a `עֲשׂוּ עשן פר` – attributive (Geldner "riesigen Rauch") or predicative (Renou "Rendez la
  fumée mâle"); the Hebrew allows both.
- 3.22.1c *sápti* `רתום` against Books 7 / 2 `סוס־מרוץ` (there *átya* stands beside it in the same pāda).
- 3.29.2a *aráṇi* `עצי־השפשוף` (RV) against KU2 4.8a `מקלות האש` – the Kaṭha quotes this very pāda.

### Progress log
- **Check of the saved drafts 3.18–3.28 (252 pādas):** a script compared every פירוק segment with the Zurich base
  (form, lemma, every grammatical tag): all forms and lemmas match, every grammar field agrees (only the homonym marks
  ⁱ and the label "גורם" for CAUS differ in form). Every `>` line was then read against its source and decoded morphology
  (viewer script: source / tags / line / per-word Hebrew), every gloss listed by lemma (485 pairs) and read once, every
  intro read against its lines. No `@` was left unfilled; every pāda had its פירוק.
- **3.29 drafted** from the Zurich data with a generator (grammar decoded from the tags, meaning glosses written per
  lemma by hand, no defaults), saved, `fill`-ed, `verify`-ed; `tr` read after the draft (it decided 15a's gender; the notes cite Geldner / Renou / Grassmann where they decide).
- **Pass (a) fidelity:** 3.29.11b `כאשר הוא נולד` → `כאשר נולד` (no added pronoun); 3.29.15a gender (above); the part-3
  fixes listed under Decisions.
- **Pass (b) consistency:** the whole `lexmap` scripted for every lemma of 3.18–3.29 against the other books' Hebrew
  (46 flagged, read one by one: inflection, homonyms folded by `lexmap`, or the recorded splits); *tirás* aligned.
- **Pass (c) Hebrew:** the generated `translation-RV3.18 … 29.rtl.md` read through.
- §7.4 (the root חטא, `פשע`, `סליחה`, `וידוי`, `חרון`) and the §7.1–7.2 roots grepped in lines, notes and intros: none
  (`משח` only in "never `משח`" and in `משחק`).
- `build RV3.18-29`; `verify RV3.18-29 --strict`: no problems; `check_bible_quotes.py`: 0 (tested once with three
  deliberately corrupted quotations: all three caught). **Tool:** `build` and `selftest` end with a FileNotFoundError on
  the missing TITUS base `sources/TITUS/sb_1.8.1.tsv` (the corpus-wide verify that follows the build), after every
  generated file is written; `verify` itself only notes the missing bases.

### The text on its own terms
- **Fire-making as begetting** (3.29.1–5): the tools are laid out ("the churning-board", "the begetting-tool"), the
  lower stick is "the mistress of the clan", "the outstretched one"; "as soon as she was pursued she bore the bull";
  the same men are told "churn!" and "beget!" (5a, 5d) – the ritual act and the birth are one verb.
- **The embryo in the wood** (3.29.2ab): Jātavedas lies in the two sticks "like an embryo, well placed in
  pregnant women" – the fire exists before it is seen.
- **Ten sisters, unmarried** (3.29.13c–d; 3.23.3a "ten fingers"): the fingers that hold the newborn – a riddle.
- **The names of the stages of a life** (3.29.11): Tanūnapāt as embryo, Narāśaṃsa when born, Mātariśvan "when he
  measured himself in the mother", and at last "the rush of the wind" – the Āprī names read as a biography of the fire.
- **Mortals beget the immortal** (3.29.13a; 3.27.9c "the father of Dakṣa", 10b "(son) of Dakṣa").
- **The place of the fire is the earth's navel and the cow's footprint** (3.23.4, 3.29.4): "in the track of
  Refreshment … in the navel, on the face of the earth".
- **The family and its fire** (3.29.15; 3.26.1–3): the Kuśikas, "first-born of the formulation", raise their
  formulation, and "each one, in the house, kindled Agni"; 3.18.4c names the Viśvāmitras.
- **The fire that never sleeps** (3.29.14c): "he does not blink, day by day".
- **The fat and the cake** (3.21, 3.28): the animal sacrifice's dripping fat, given "from the middle"; the rice cake
  at the three pressings, "of yesterday".
- **"I am Agni"** (3.26.7): the fire speaks: "ghee is my eye, immortality in my mouth … an offering am I by name".

### Key parallels
- 3.29.2a – [equivalent] `כַּעֲצָמִים בְּבֶטֶן הַמְּלֵאָה` (קהלת יא:ה): the hidden embryo in the full womb; in Qohelet
  the image of what cannot be known (beside "the way of the wind"), here the fire hidden in the wood (with "the wind" in
  11d) – a shared motif of cultures that never met.
- 3.29.4b – [equivalent] `יֹשְׁבֵי עַל טַבּוּר הָאָרֶץ` (יחזקאל לח:יב), `מֵעִם טַבּוּר הָאָרֶץ` (שופטים ט:לז): "the navel
  of the earth" as the centre; here the fire's place on the altar.
- 3.29.14c – [equivalent] `הִנֵּה לֹא-יָנוּם וְלֹא יִישָׁן שׁוֹמֵר יִשְׂרָאֵל` (תהלים קכא:ד): the god who never sleeps;
  here the ever-burning household fire.

### Proposals for the shared renderings
- **√*manth*:** keep `חבט` (as merged) or move all of Book 3 at once to `חבץ` ("churn", Grassmann *quirlen*, MW "churn,
  produce fire by friction"; 3.9.5d, 3.23.1a, 2a, 3.29.1d, 5a, 6a, 12a, and *adhimánthana*, *sunirmátha*). The
  dictionaries favour `חבץ`; the change is mechanical.
- **§5.7 *araṇí*:** `עֵץ־הַשִּׁפְשׁוּף` (Book 7, 7.1.1a), not `עץ ההצתה`; KU2 4.8a `מקלות האש` (the Kaṭha quotes
  RV 3.29.2) for the round's harmonization.
- **New recurring words:** *adhimánthana* `מצע־החבטה`, *prajánana* `כלי־ההולדה`, *uttānā́* (the lower stick) `פשוקה`,
  *viśpátnī* `אדונת־השבט`, √*rabh* `אחז`, *agrū́* `רווקה`, *prayā́* `שעטה`, *sárīman* `מרוצה`, *dyumnávant*
  `בעל־הדר`, *devāvī́* `רודף־האֵלִים`, *saptáhotar* `בעל־שבעת־כוהני־הקריאה`, *āsurá* `(של) האַסוּרָה`, *ádvayant*
  `שאין בו כפילות`; from the saved drafts: *stoká* `אֵגֶל`, *médas* `חֵלֶב` (vocalized), *purīṣyà* `של הקרקע־הפורייה (?)`,
  *cāyú* `מתבונן`, *párīṇas* `שפיעה`, *vrā́ta* `חבורה` (beside *gaṇá* `להקה`; RV 10.34.8a `להקה` a split for the
  harmonization).
- **Splits for the harmonization:** *sápti* `רתום` (3.22.1c) / `סוס־מרוץ`; *prayā́* `שעטה` / *prāyá* `יציאה` (two
  lemmas that `lexmap` folds together).

### Lessons for the guidelines
- **A restarted translator must check the saved drafts' citations, not only their lines**: a draft written on a VM
  without the commentary file cited it ~95 times, with English wordings; the restart removed them. A brief that says
  "source not reachable" should also say "remove what earlier drafts quoted from it".
- **A form/lemma/tag comparison of every פירוק against the base** (a 40-line script) confirms a whole saved part in
  seconds and frees the reading for the Hebrew lines, the intros and the notes, where this part's errors were.

### Review (reviewer 3)
Independent fidelity review of all 316 pādas (2026-12-18; Jamison not consulted – not on this VM): every `>` line
read beside its Zurich forms and tags and the per-word Hebrew of its פירוק (viewer script); a coverage script (every
unbracketed Hebrew word of a line is a פירוק rendering); every meaning gloss of the part listed by lemma and read;
`lexmap` over the part's lemmas against Books 7 / 2 / parts 1–2 (scripted; the flags were inflection, folded homonyms
or the recorded splits); every Latin / Cyrillic quotation in the notes and intros checked against `tr` (the Grassmann
and MW ones are dictionary entries); §7.4 and biblical idiom grepped in lines, notes and intros (none); F14 3.22.5 =
3.23.5 = 3.1.23 (`verify` formulas); names vocalized at first occurrence; the intros and "ההקשר" paragraphs against
the lines. **First, the coordinator's ruling of §11.31 applied:** √*manth* / *mathitá* `חבץ` in every line, פירוק,
note, heading and intro of 3.9, 3.22, 3.23 and 3.29 (`נחבט` → `נחבץ`, `חבטו` → `חבצו`, `חִבְטוּ` → `חִבְצוּ`,
`חובטים` → `חובצים`, `נחבוט` → `נחבוץ`, `לחבוט` → `לחבוץ`, `חבטה` → `חביצה`: *adhimánthana* `מצע־החביצה`,
*sunirmátha* `חביצה טובה`; the heading of 3.29.5–9 `חִבְצוּ, גברים!`); the notes of 3.23.1a and 3.29.1a that argued
for `חבט` / proposed `חבץ` were rewritten to the ruling (§11.31). `build RV3.9`. **Lines fixed: 8 by the ruling
(3.9.5d, 3.23.1a, 2a, 3.29.1a, 1d, 5a, 6a, 12a) + 2 by review.** After the fixes: `build RV3.18-29`; `verify RV3.1-29
--strict`: no problems (the two justified differences, 10.14.6d and 2.40.1d); `check_bible_quotes.py`: 0.

| Label | Before | After | Why |
|---|---|---|---|
| 3.27.3b | `(ל)ריסון – של האֵל – (של) זוכי־הפרס!` | `(ל)ריסון – של האֵל – את זוכי־הפרס!` | *vājínaḥ* is ACC.PL (Zurich), the object of *yámam* ("to rein"); Geldner and Renou read it so ("deine, des Gottes, Siegesrosse zu lenken") – the note had claimed they read a genitive |
| 3.22.2d | `סוער הוא, הזיו הזה, גועש, …` | `סוער (הוא) הזיו הזה, גועש, …` | *sá* was rendered twice (`הוא` and `הזה`); the פירוק now gives `הזה` |

- **פירוק glosses:** *amŕ̥ta* N "בן אלמוות" → "אלמוות" (3.23.1d, 3.26.7b; 3.25.2b "אלמוות; בן אלמוות"); *dyū́n*
  "שמים" → "יום, שמים" (3.23.2d, Hebrew `הימים`).
- **Notes:** 3.27.3a √*śak* "לוכל" → "להיות מסוגל" (left over); 3.27.3b rewritten (above); two misquotes made exact:
  3.25.3 Geldner ("… die allen Völkern gehörenden, unsterblichen Göttinnen", not "… die unsterblichen Göttinnen"),
  3.27.3 Geldner.
- **Intros / "ההקשר":** 3.28 intro "הגדל בנסך" (6a: *ā́hutim* is the object of *juṣásva*, not "grown by the
  oblation" – the note says so) → `"הגָּדֵל" … להתענג – בנסך, בעוגת־הזבח`; 3.19 "ההקשר" `ומקבץ את קהל־האֵלִים` →
  the line's `בוחר`; 3.27 "ההקשר" `לידתו "בהגות"` → the line's `"בהגות נעשה"`.

**Rulings left for the coordinator:**
- Pronominal suffixes that only resume a word of the same pāda: 3.18.1d `נגדן` (*práti* with *pratīcī́ḥ*), 3.26.8b
  `לפיו` (*ánu* with *jyótiḥ*), 3.26.7d `בשמי` (*nā́ma* beside *asmi*) – kept; `(נגדן)` / `נגד` … if the rule is strict.
- 3.29.15a *amitrāyúdhaḥ* F.PL (Zurich, with *prayā́ḥ*) rendered as the Kuśikas `הנלחמים` (translator's note) – keep,
  or `הנלחמות` with the simile's *prayā́ḥ*?
- 3.25.2b *amŕ̥tāya* M (Zurich) `לאלמוות` (neuter sense, with Elizarenkova / Renou; Geldner "des Unsterblichen") – kept.
- 3.28.5d / 3.26.3d *jā́gr̥vi* `הער` ("the wakeful one") can be misread as the imperative "awaken!" (esp. 3.28.5d,
  before `!`) – left unvocalized, as 3.24.3a `ער`; vocalize `הֶעֵר` if the coordinator wants it.
- 3.28 intro / "ההקשר" "עוגות אורז" – *puroḍā́ś* may be of rice or barley; the lines do not say.
- The part-3 section above still records `חבט` in Decisions / Open decisions / Proposals as the translator's history;
  §11.31 supersedes it.

## RV3.30–3.33 (part 4: Indra 3.30–3.32 and the poet and the rivers 3.33; translator 4, Round 9 run 1)

### Scope
RV 3.30–3.33, 296 pādas: Indra 3.30 (88; "where are those heroic deeds of yours?"; 22 = the first copy of F13), 3.31 (88;
the birth riddle of 1–3 and the cows in the rock: Saramā, the Aṅgirases), 3.32 (68; the midday pressing), 3.33 (52; the
dialogue of the poet, "son of Kuśika", with the rivers Vipāś and Śutudrī). Four annotated files, four intros, built
(`build RV3.30-33`); `verify RV3.30-33 --strict`: no problems (0 repeated-line differences); `check_bible_quotes.py` on
all my files: 0 problems. `selftest` stops on the missing TITUS base (`sb_1.8.1.tsv`), as recorded by part 3.

### Sources consulted
The Zurich text and morphology (`data`); Grassmann (`gra`) and Monier-Williams (`mw`) for the hapaxes and hard words
(*śuná* / *śū́na*, *alātr̥ṇá*, *yāmakośá*, *kúṇāru*, *sahádānu*, *prareká*, *salalū́ka*, *kī́vant*, *naptī́*, *séka*, *tā́nva*,
*nidhā́na*, *śiśnátha*, *sphigī́*, *amarmán*, *manthín*, *sárgatakta*, *kiṃyú*, √*hās*, √*śvañc*, √*ghuṣ*, *pariṣád*,
*adhoakṣá*, *śámyā*, *yóktra*, *vyènas*); `freq RV3.30-33`, `lexmap` and `grep --all` for every recurring lemma; after
drafting each hymn `tr` (Griffith, Grassmann, Geldner, Elizarenkova, Renou; quoted only from its output). **Jamison not
consulted** (not on this VM; the files' headers say so). No other authority is cited.

### Decisions
- **F13 kept as pre-set** (3.30.22 = 3.31.22 = 3.32.17, identical; the formulas pass `verify`). *śunám* is *śuná* (accent
  on the second syllable): Grassmann "Gedeihen, Wohlergehen, Glück, Segen", with √*hū* "zum Gedeihen" at exactly this
  place ({264,22}); MW "growth, success, prosperity"; Geldner "Um Glück", Renou "Pour la chance". `למזל` stands. Book 2's
  `חוסר` belongs to *śū́na* "lack" (Grassmann's separate entry), which Book 3 has at 3.33.13d (`אל חוסר`): the two words
  are kept apart and the note at both places says why. Zurich lemmatizes Book 2's *śū́na* lines as *śuná* (2.27.17b,
  7.1.11a): a lemma slip for `lexmap`, not a Hebrew collision. F13d carries `[היתר שם: וְרִטְרָה …]` (the Vṛtra name row
  fires on the plural *vr̥trā́ṇi* in Book 3), as does 3.30.4b.
- ***índrasya kárma súkr̥tā purū́ṇi*** (3.30.13d = 3.32.8a; 3.34.6b later): `מעשי אינדרה – עשויים היטב, רבים.` – a nominal
  sentence that works both after 3.30.13c's colon and as 3.32.8a's statement (Geldner and Renou read both as "Indra's
  many deeds are well done").
- **3.33, the speakers** in the headings, by content (Geldner, Renou): narrator 1–2, the poet 3, the rivers 4, the poet
  5, the rivers 6, the poet 7, the rivers 8, the poet 9, the rivers 10, the poet 11, the crossing 12–13. The text does not
  name Viśvāmitra (5d "son of Kuśika"); the intro and note say "according to tradition". Names: Vipāś `וִיפָּאשׁ`,
  Śutudrī `שׁוּטוּדְרִי`, *kuśikásya sūnúḥ* `בן קוּשִׁיקָה`, *bharatā́ḥ* `בני בְּהַרַטָה`, Savitṛ `סַוִיטָר`; *yāmaḥ* (6d)
  `[היתר שם: יָמָה …]`. 10cd: *pīpyānā́ yóṣā* `כנערה גואה` (√*pī* `גאה`, *yóṣā* `נערה`), *kanyā̀* `עלמה`, √*śvañc* middle
  `אתרכן` (Grassmann "sich … zuneigen, sich ihm hingeben"; new).
- **The vr̥trá rule** (renderings §5.5): neuter plural `מחסומים`; masculine singular = the serpent `וְרִטְרָה` (3.30.8c,
  3.32.4c, 6a, 3.33.6b).
- **New or confirmed recurring words** (Book 7 / 2 / 3 precedents followed where `lexmap` had them): √*manth* →
  *manthín* `החבוץ` (the churned soma, 3.32.2a; §11.31); *sómapati* `אדון־הסוֹמָה`; *mā́dhyaṃdina sávana* `סחיטת
  הצהריים` (3.28); √*pruth* `נחר`; *márman* / *amarmán* `מקום פגיע` / `חסר־מקום־פגיע`; *sphigī́* `ירך`; *kṣám* `תבל`;
  √*vr̥* 1 "cover, obstruct" `חסם` (3.32.6d, 9d, 16b; 3.33.4c – the root of *vr̥trá* `מחסום`; *ápa* √*vr̥* "open" `פתח`);
  √*viṣ* 2 `הכין` / `מוכן` (Book 7); *pariṣád* `הצרים־סביב`; *paridhí* `גדר`; √*rad* `חפר`; *prasavá* `האצה` (√*sū*);
  *sárgatakta* `השועט־בזרם`; *yugá* `עידן` (Book 7); √*ghuṣ* `השמיע`; *supārá* `נוח לחצייה` (Book 7); *adhoakṣá* `מתחת לסרן`; *śámyā* `יתד־העול`; *yóktra* `רצועה`; *áduṣkr̥t* `שלא עשה רע`; *vyènas* `שאין בו עוון`
  (*énas* `עוון`); *aghnyá* m. du. `השוורים שאין להורגם`; *grā́ma* `מחנה` (Book 7); *jénya* `בת־המולד` (Book 7 `המולד`);
  *nidhā́na* `בית־גנזים` (*nidhí* keeps `מטמון`); *tā́nva* `בן־הגוף`; *naptī́* `נכדה`; *séka* `שפיכה`; *ákṣarā*
  `הבלתי־כלה (?)` (KU); *śiśnátha* `התקפה`; *skámbhana* `עמוד־תמך`; *vásudhiti* `משכן־הטוב` (Book 7); *carátha* `הנע`;
  *dhánutar* `רץ`; *sányaṃs* `ישן יותר`; *mahā́vrāta* `בעל־החבורה־הגדולה` (*vrā́ta* `חבורה`, 3.27); *tuvikūrmí*
  `עצום־המעש`; *ŕ̥ghāvant* `המתפרע` (`סוער` is *śuṣmín*'s); *yāmakośá* `ארגזי־המסע (?)`; *alātr̥ṇá* `שאינו מוסר דבר`;
  *kúṇāru* `משותק־הזרוע` (an adjective, Grassmann; Geldner / Renou a name, in the note); *prareká* `עודף` (√*ric*);
  *hántva* `ראוי־להריגה`; *kī́vant* `עד כמה`, *salalū́ka* `מהסס (?)`; *kārúdhāyas* `מזין־הפייטנים`; *séktar* `יוצק`;
  *kaláśa* `כד`; *iṣáyant* `נותן־רענון`; √*śās* `מורה` (3.31.1a; Book 7 `כוון` is also √*r̥j*'s `מכוון` – kept apart here).
- **Corrections inside the part during the passes:** 3.30.9a *iṣirá* `המרעננת` (Book 7; the draft had `נמרצת`); 3.31.6c
  and 3.33.6c √*nī* `הנהיג` (§11.15; the draft had `הוביל`, √*vah*'s); 3.32.9d *śarád* `הסתווים` (Book 7); 3.32.5b
  *śáśvant* `לאין ספור` (Book 7); 3.33.5a √*ram* `נרגענה` (Book 7 `נרגע`); 3.31.4c, 3.32.4a, 7c, 9a, 3.33.4d, 11c:
  words outside `( )` and pronouns put in brackets or tied to their source word.
- **Repeated lines:** 3.31.18cd = 3.1.19ab (copied); 3.32.8c ≈ 10.121.1c (copied, *yáḥ* for *sá*); 3.33.3d ≈ 10.17.11c
  (copied where identical); 3.31.16c ≈ 3.1.5b, 3.30.2c ≈ 3.1.20c, 3.31.14d ≈ 3.30.21d (aligned). First copies for later
  parts: 3.30.20 = 3.50.4 (all four pādas), 3.30.13d = 3.34.6b, F13 (3.34–3.50).
- **Escapes:** `[היתר שם]` for *vivásvatī* "the shining one" (3.30.13b, not Vivasvant), *bhága* "portion" (3.30.18d, 19a),
  *saraṇyú* "rushing" (3.32.5d, not Saraṇyū), *yāmaḥ* (3.33.6d), the plural *vr̥trá*; `[סטייה מן הנוסחה]` at 3.32.11a: F2
  in the second person (*áhann áhim* "you slew the serpent" `הרגת את הנחש`).

### Open decisions for the user
- 3.30.7a *dhā́yu* `סיפוק (?)` (Geldner "Genüge (?)", Elizarenkova, Renou: an object) against the Book 7 precedent
  `הרעבים ()` (Grassmann "durstig"; Zurich NOM, an adjective): a split by reading.
- 3.31.1–2 (the father and the daughter): the referents are disputed (Geldner: Agni's birth from Heaven's seed in his
  daughter; Renou: Agni going to "his granddaughter"); the lines keep the source's words (`נכדת־הבת`, `השפיכה של הבת`)
  and the notes give both.
- 3.31.6ab (Geldner: direct speech, future; Renou: Indra the subject) – the Hebrew keeps the injunctive past with Saramā
  as subject.
- 3.32.14b *pā́rya* `המעביר` (Book 7) where Geldner has "entscheidend": kept for one Hebrew per lemma.
- 3.33.13a Zurich's *hantu* PL with the singular subject *ūrmíḥ*: rendered singular (`יכה`); √*han* with yoke-pins as
  object ("strike up", Geldner "emporheben") – `יכה`, not Book 7's `הרג` / `ריסק`.

### Progress log
- Drafted hymn by hymn from the Zurich data with a scratch generator (grammar decoded from the tags; meaning glosses from a
  per-lemma table seeded from the corpus and then read and corrected lemma by lemma – 310 overrides, *ná* forced per
  occurrence; the Hebrew per word by hand); each hymn saved, `fill`-ed and `verify`-ed as soon as drafted; `tr` read
  after each draft.
- **Pass (a) fidelity:** a coverage script (every unbracketed word of each line is a פירוק rendering, and the reverse):
  six lines fixed (added copula and pronouns bracketed, 3.31.4c and 8c, 3.32.1b, 3c token alignment); the tenses and moods
  re-read (injunctives by context, subjunctives `נשמע` / `אתכופף`, the optatives with `נא`, 3.30.18b's *-si* imperative in a
  *yád* clause).
- **Pass (b) consistency:** a script compared every lemma → Hebrew of the part with `lexmap` over the rest of the corpus
  (84 flags; most inflection or folded homonyms); the fixes are listed under Decisions.
- **Pass (c) Hebrew:** the generated `translation-RV3.30 … 33.rtl.md` read; the intros and "ההקשר" paragraphs re-read
  against the lines and aligned (Kuṇāru not named, "the cow" not "the fresh one", "for him" removed, the river crossing
  stated only as 11–12 have it).
- §7.4 (the root חטא, `פשע`, `סליחה`, `וידוי`, `חרון`) and biblical idiom grepped in lines, notes and intros: none.
- `build RV3.30-33`; `verify RV3.30-33 --strict`: no problems; `check_bible_quotes.py`: 0.

### The text on its own terms
- **The questioning of the god** (3.30.3d "where are those heroic deeds of yours, bull?"; 17c "how long have you made
  yourself a waverer (?)"): the poet challenges Indra to show his strength again.
- **The cosmos in one hand and on one hip** (3.30.5d "only a fist for you"; 3.32.7cd Heaven and Earth "did not measure"
  his greatness; 3.32.11d "with one hip you clothed the earth").
- **The riddle of the cow** (3.30.14): "the raw one carries the cooked" – the warm milk in the living cow is one of
  Indra's deeds (13d).
- **Fire born of father and daughter** (3.31.1–3): a riddle of incestuous begetting, answered "Agni was born".
- **The cows in the rock** (3.31.4–12): Saramā finds the breach, the seven poets sing it open, the rock "ripens its
  embryo"; the light is "known out of the darkness"; the Aṅgirases' session is "even now" repeated.
- **Song as a path** (3.31.5c "they found the whole path of order"; 9b "a path to immortality"; 19b "new I make … the one
  born long ago").
- **The sacrifice strengthens the god** (3.32.12 "the sacrifice helped your vajra in the serpent-slaying").
- **The god who drank at birth** (3.32.9–10) and **the vital spot of the invulnerable** (3.32.4cd).
- **The ferryman's call** (3.32.14d): both sides call Indra "as one going by boat".
- **Persuading a river** (3.33): the poet does not command the waters; he flatters, explains, bows ("homage to you", say
  the rivers), and the rivers consent "as a swelling young woman, as a maiden to a young man" – and ask in return to be
  remembered in the song (8ab).
- **The oxen who did no wrong** (3.33.13cd): the last care is for the draught animals.

### Key parallels
- 3.30.5d – [equivalent] Isa 40:12 `מִי מָדַד בְּשָׁעֳלוֹ מַיִם וְשָׁמַיִם בַּזֶּרֶת תִּכֵּן`: the cosmos in the god's
  hand (here a fist that closes on it).
- 3.32.7d – [equivalent] 1 Kgs 8:27 `הִנֵּה הַשָּׁמַיִם וּשְׁמֵי הַשָּׁמַיִם לֹא יְכַלְכְּלוּךָ`: the world too small
  for the god.
- 3.32.11a – [equivalent / divergence] Ps 74:13 `אַתָּה פוֹרַרְתָּ בְעָזְּךָ יָם`, Isa 27:1 `לִוְיָתָן נָחָשׁ בָּרִחַ`:
  the god kills the serpent of the waters; here the serpent "lies around" the waters and his death frees them (with
  Baal and Yamm, Marduk and Tiamat in the fifth-day dossier).
- 3.33.12a – [divergence] Josh 3:16 `וַיַּעַמְדוּ הַמַּיִם הַיֹּרְדִים מִלְמַעְלָה … וְהָעָם עָבְרוּ נֶגֶד יְרִיחוֹ`:
  a people crosses a river whose waters give way; in the Rigveda the rivers are persuaded by speech and consent.
- 3.30.14b – [equivalent] Judg 14:14 `מֵהָאֹכֵל יָצָא מַאֲכָל וּמֵעַז יָצָא מָתוֹק`: a riddle of reversal and sweetness.
- 3.33.8b – [equivalent] Ps 102:19, 78:6: the word kept for later generations.
- Every parallel is a shared motif of cultures that never met (said in each bullet).

### Proposals for the shared renderings
- **F13 unchanged** (all four pādas as in §8): `למזל נקרא נא לבעל־השפע, אינדרה,` / `לגברי ביותר בפשיטה הזאת, בזכייה
  בפרס,` / `השומע, העז, לסיוע בהתגוששויות,` / `ההורג מחסומים, מנצח־ההון.` – a §5.7 note: *śuná* `מזל` ≠ *śū́na* `חוסר`
  (3.33.13d); the compounds of *bhága* keep `טוב־המזל` (*subhága*, Book 7; 3.33.3b) – a shared Hebrew root across two
  lemmas that the coordinator may want to record.
- **F13d and the Vṛtra row:** the §3.1 Vṛtra regex fires on every *vr̥trá* in Book 3 (the "(RV 1.32)" scope does not stop
  it here): either scope the row to RV1.32 in the tool, or keep the escape in every F13d copy (done in 3.30–3.32).
- ***índrasya kárma súkr̥tā purū́ṇi*** `מעשי אינדרה – עשויים היטב, רבים.` for 3.34.6b (translator 5).
- **3.30.20 = 3.50.4** (first copy here) for translator 6.
- **New recurring words:** √*vr̥* 1 `חסם` (with *ápa* `פתח`); √*viṣ* 2 `הכין`; *prasavá* `האצה`; *sárgatakta*
  `השועט־בזרם`; *manthín* `החבוץ`; *márman* `מקום פגיע`; √*śvañc* `התרכן`; *vyènas* `שאין בו עוון`; *pariṣád*
  `הצרים־סביב`; *kṣám* `תבל` (Book 7).
- **Names in the files only** (no §3.1 row needed, no verifier hit): Saramā `סַרַמָא` (3.31.6a); *dhiṣáṇā* `דְּהִישַׁנָה`
  (3.31.13a, 3.32.14a, as part 1).
- **Splits for the harmonization:** *dhā́yu* `סיפוק (?)` / Book 7 `הרעבים ()`; *avamá* "nearest" `הקרובים ביותר`
  (3.30.16a) / Book 7 `התחתון ביותר`; √*śās* `מורה` / Book 7 `כוון` (= √*r̥j* `מכוון`); √*jñā* `הכיר` (3.30.13c, 3.31.4b, 5d)
  beside the corpus's `ידע`; *ūrvá* `מכלאה` also for "like a sea (?)" (3.30.19c; Geldner, Renou "Meer").

### Lessons for the guidelines
- **Check the accent of a formula word against the dictionary entry, not the lemma**: Zurich files *śū́na* "lack" under
  *śuná* in Books 2 and 7, so `lexmap` showed F13's *śuná* with Book 2's `חוסר`; Grassmann's two entries (with the RV
  places) separated them in one lookup.
- **A coverage script (line words ↔ פירוק renderings) finds the added pronouns and copulas that reviewers have been
  fixing**: six in this part, all fixed before the review.

### Review (reviewer 4)
Independent fidelity review of all 296 pādas (2026-12-18; Jamison not consulted – not on this VM; `tr` and `gra` / `mw`
are the check): every `>` line read beside its Zurich forms and tags and the per-word Hebrew and meaning gloss of its
פירוק (viewer script); `lexmap` over the whole corpus, every part-4 lemma marked "more than one Hebrew" compared by
script against Books 7 / 2 / parts 1–3 / RV 10 (the flags were inflection, folded homonyms or recorded splits, except
those fixed below); every Latin / Cyrillic quotation in the notes and intros checked against `tr` (the Grassmann ones
against `gra`); §7.4 and biblical idiom grepped in lines, notes and intros (none); F13 3.30.22 = 3.31.22 = 3.32.17
(identical, `verify` formulas); 3.33's headings against the speakers of the lines; names vocalized at first occurrence;
the intros and "ההקשר" paragraphs against the lines. **11 lines fixed**, plus two headings, glosses, notes and intros.
After the fixes: `build RV3.30-33`; `verify RV3.1-33 --strict`: no problems (the two justified differences, 10.14.6d and
2.40.1d; `verify RV3 --strict` adds only the 29 undrafted hymns 3.34–3.62); `check_bible_quotes.py`: 0.

| Label | Before | After | Why |
|---|---|---|---|
| 3.30.13c | `בגדולתה` | `בגדולה` | *mahinā́* has no pronoun (Geldner's "in ihrer Herrlichkeit" adds it) |
| 3.31.7b | `את עוברו` | `את העובר` | *gárbham* has no pronoun |
| 3.31.12d | `נעצו לרווחה` | `קבעו לרווחה` | √*mi* `קבע` (3.30.4d `קבועים`, RV 10.18.13d `יקבע`); the note already pointed to 3.30.4d |
| 3.32.6d | `את החוסם סביב את האֵלוֹת` | `את המקיף את האֵלוֹת` | *vavrivā́ṃsam pári*: pári √*vr̥* "enclose" is `הקיף` (2.17.1c, 2.23.18c, 7.33.5b; Geldner "eingeschlossen", Renou "bloqué tout autour"); bare √*vr̥* "cover" `כסה` (2.14.2a, the same participle; RV 10); `חסם` stays for √*vr̥* "hold back" (3.32.9d, 16b, 3.33.4c = 7.82.6d, 2.24.5b, 2.25.3c) |
| 3.32.12b | `סעודת־הזבח של סוחט־הסוֹמָה` | `סעודת־הזבח, שהסוֹמָה נסחט (בה)` | *sutásomaḥ* is NOM, an adjective of *miyédhaḥ* (the note said so; Geldner, Renou), not a genitive |
| 3.33.3b | `הגענו` | `באנו` | √*gam* `בא` (3.31.7a, 14c *aganma* `באנו`) |
| 3.33.5a | `נרגענה` | `הירגענה` | *rámadhvam* is 2 pl. imperative; `נרגענה` is not a Hebrew imperative (Book 7 `נרגע` kept) |
| 3.33.5b | `במהלכיכן` | `במהלכים (שלכן)` | no pronoun in *évaiḥ* |
| 3.33.7d | `באו המים` | `הלכו המים` | √*i* `הלך` (3.33.2d, 3.30.6b, 3.31.14b) |
| 3.33.9d | `בזרמיכן` | `בזרמים (שלכן)` | no pronoun in *srotyā́bhiḥ* |
| 3.33.12d | `את בטניכן` | `את הבטנים (שלכן)` | no pronoun in *vakṣáṇāḥ* |

- **Headings:** 3.33 section 10 `הנהרות: נתכופף לך` → `אתכופף לך` (the line is 1 sg. *naṃsai*); section 5 follows 5a.
- **פירוק glosses:** 3.30.7a *dhā́yu* "צמא (?)" → "נדיב (?); סיפוק (?)"; 3.32.6d, 9d, 16b, 3.33.4c √*vr̥* "לכסות; עם ápa:
  לפתוח" → "לכסות; עם pári: להקיף" / "לכסות, לעצור"; 3.33.2c *samārāṇé* and 13d *aratām* (√*r̥*: "עם ví: להיפרץ" → "עם
  sám ā́: להיפגש" / "עם ā́: להגיע"); 3.33.12c *iṣáyantīḥ* "לשלח" → "לרענן"; 3.33.13a *śamyā́* "?" → "יתד העול".
- **Notes:** 3.30.7a rewritten: Grassmann has two words – *dhā́yu* "freigiebig" (only here) and *dhāyú* "durstig" (7.36.4b
  `הרעבים (?)`) – so `סיפוק (?)` / `הרעבים (?)` is **not a split** (two lemmas by accent, as *śuná* / *śū́na*); the note had
  given "durstig" for this place. 3.32.4d Geldner misquote made exact ("er des Vr̥tra …", not "der des …"); 3.30.13c,
  3.31.7b, 3.31.12d, 3.32.6d, 3.32.12b, 3.33.3b, 5a, 7d notes follow the lines.
- **Intros / "ההקשר":** 3.32 `"החוסם סביב את האֵלוֹת"` → `"המקיף את האֵלוֹת"`; 3.33 `נרגענה` → `הירגענה`, and "ההקשר"
  `"חפר" את אפיקן` → `"חפר" אותן` (6a says "dug us"). The other intros say nothing the lines do not.
- The part's Decisions above still list 3.33.5a `נרגענה` and √*vr̥* `חסם` at 3.32.6d (the translator's history).

**Rulings left for the coordinator:**
- √*vr̥* across the corpus, by sense: "cover" `כסה` (2.11.5b, 2.14.2a, RV 10.16.7b, 10.18.11d) – part 1's 3.3.5c *ā́vr̥tam*
  `עטוף` is the one outlier (`מכוסה`?); pári √*vr̥* "enclose" `הקיף`; "hold back" `חסם` – Book 7's 7.32.16d `עוצרים` is the
  outlier there (`חוסמים`?).
- 3.31.16c *kavíbhiḥ pavítraiḥ* `במסננות משוררים` (copied from 3.1.5b) renders an instrumental as a construct; Renou "les
  filtres (que sont) les poètes". Keep in both, or `בידי משוררים, במסננות` in both.
- 3.32.1d *vimúcya* `אחרי שהתרת` (vi-√*muc* "unyoke", with the noun *vimócana* `התרה`, 2.37.5b, 3.30.12d) beside √*muc*
  `שחרר` (Books 7, 2; 3.31.8d, 3.33.13b): kept by sense.
- 3.30.16b *ní … jahí* `רסק` beside *jahí* `הרוג` (6c, 16d): "strike down" – kept, with the translator's √*han* question.
- √*yā* is `בא` (3.33.3a, 9b, 10b) and `הלך` (3.33.2b, 6d, 12d) inside one hymn, as in the corpus; not changed here.

## RV3.34–3.43 (part 5: Indra – the conquests, the soma invitations, the poet as craftsman; translator 5, Round 9 run 1)

### Scope
RV 3.34–3.43, 355 pādas, all to Indra: 3.34 (44; the list of what Indra "won"), 3.35 (44; yoking the bays, "drink with Agni's
tongue"), 3.36 (44; the ancient and the new soma, rivers to the sea), 3.37 (34, gāyatrī; Śatakratu), 3.38 (40; the riddle
hymn of the poet "like a carpenter", the bull Asura, Savitṛ), 3.39 (36; the thought born of the heart, the Fathers who
fought for the cows, the Navagvas and Daśagvas), 3.40–3.42 (27 each, gāyatrī soma invitations; 3.42.9 the Kuśikas name
themselves), 3.43 (32; "will you not make me a seer?"). Ten annotated files, ten intros, built (`build RV3.34-43`);
`verify RV3.34-43 --strict`: no problems (one justified repeated-line difference, below); `check_bible_quotes.py` on all
my files: 0 problems. F13 closes 3.34, 35, 36, 38, 39, 43 (identical to 3.30.22, with the `[היתר שם: וְרִטְרָה …]` escape).

### Sources consulted
The Zurich text and morphology (`data`); Grassmann (`gra`) and Monier-Williams (`mw`) for every hapax and hard word
(*makhá*, *pūrvayā́van*, *śárdhanīti* / *várpaṇīti*, *uśádhak*, *abhiṣṭí*, *barháṇā*, *sahodā́*, *dhī́raṇa*, *abhíkratu*,
*tapuṣpā́*, √*gras*, *śóṇa*, *sadŕ̥ś*, *dhānā́*, *brahmayúj*, *vītápr̥ṣṭha*, *súśruta*, *vŕ̥ṣaparvan*, *víhāyas*, *vŕ̥ṣadhūta*,
*ámatra*, *virapśín*, *hastín*, *bharítra*, *hradá*, *kukṣí*, *somadhā́na*, *vā́rtrahatya*, *pr̥tanāṣā́hya*, *puruṣṭutá*,
*carṣaṇīdhŕ̥t*, *pr̥tsutúr*, *dyumnín*, *sudhúra*, *manodhŕ̥t*, *praṇī́*, *mánovāta*, *svárocis*, *sákmya*, *vāyúkeśa*,
*gopā́jihva*, √*sū* 2, *yamasū́*, *náma*, *vandhureṣṭhā́*, *namovŕ̥dh*, *sudhúr*, *sváṅga*, *súsammr̥ṣṭa*, *mūrá* 2); `freq
RV3.34-43`, `lexmap` and `grep --all` for every recurring lemma; after drafting each hymn `tr` (Griffith, Grassmann,
Geldner, Elizarenkova, Renou; quoted only from its output). **Jamison not consulted** (not on this VM; the files' headers
say so). The parallels of the other corpora were taken from their annotated files (`grep`).

### Decisions
- **F13** copied from 3.30.22 character for character in all six hymns. In 3.38 Indra is named for the first time in the
  refrain, so 10a vocalizes `אִינְדְּרָה` (the verifier's first-occurrence rule; the formula and repeated-line checks read
  the unvocalized line and pass).
- **Repeated lines copied:** 3.34.6b = 3.30.13d; 3.35.1b = 7.23.4c; 3.35.4d = 3.29.16d (8d copies its opening); 3.35.5b =
  2.18.3d; 3.39.6c = 2.11.5a; 3.38.8b = 7.38.1b; 3.41.7a = 7.31.4a; 3.35.6c ≈ 10.14.5d (`שישבת` for `שישב`: Yama there,
  Indra addressed here – the one justified difference). First copies for later parts: 3.36.2d (= 3.43.7a, copied),
  3.37.11a, 11d (= 3.40.8a, 9c, copied), 3.40.4a (= 3.42.5a, copied).
- **√*vr̥* 1 by sense, as reviewer 4 ruled:** "hold back" `חסם` (3.34.3a *índro vr̥trám avr̥ṇot* `אינדרה חסם את וְרִטְרָה` – the
  pun on *vr̥trá* kept, Renou "a bloqué le (démon) Bloqueur"); "cover" `כסה` (3.38.8d *ápi … vavre* `כיסה`); *ápa* √*vr̥*
  "open" `פתח` (3.43.7d); √*vr̥* 2 "choose" `בחר` (3.36.8d, 3.37.9c, 3.39.7a). √*i* `הלך` (*éhi* 3.35.6a `לֵךְ הנה`, vocalized
  so the imperative reads), √*gam* `בא`, √*yā* `בוא`, √*mā* `מדד` (3.38.3c, 7b, 7d).
- **New words (selection):** *makhá* `הקרבי` (`הלוחם` is *yudhmá*, 2.21.3b); *pūrbhíd* `מבקע־המבצרים`; *vidádvasu*
  `מוצא־הטוב`; *śárdhanīti* / *várpaṇīti* `נוהג־בגדוד` / `נוהג־בתואר` (a pair); *abhiṣṭí* m. `בעל־החסות`; *pūrvayā́van*
  `ההולך־ראשון`; *dhī́raṇa* `העולזים־בהגות`; *abhíkratu* `היהירים`; *vívāc* as agent `המתנצחים`; *tapuṣpā́* `שותי־החם`;
  √*gras* `זלל` (horses; √*ad* `אכל` is the god's eating); *śóṇa* `אדמוני`; *dhānā́* `גרעינים`, *dhānā́vant*
  `בעלת־הגרעינים`; *brahmayúj* `רתומי־הנוסח`; *bráhmavāhas* `מובל־הנוסחים`; *vītápr̥ṣṭha* `חלקי־הגב`; *súśruta*
  `נשמע־היטב`; *vŕ̥ṣaparvan* `חזק־הפרקים`; *víhāyas* `כביר`; *vŕ̥ṣadhūta* `מנוער־הפרים`; *ámatra* 1 `סוחף` (`כלי` is
  *ámatra* 2); *virapśín* `שופע־כוח`; *hradá* `אגם`; *bharítra* `זרוע`; *vā́rtrahatya* `של הריגת־וְרִטְרָה`;
  *pr̥tanāṣā́hya* `גבירה־על־הקרבות`; *abhimātiṣā́hya* `גבירה־על־המתנכלים`; *puruṣṭutá* `זה־שרבים־משבחים־אותו`
  (as *puruhūtá*); *carṣaṇīdhŕ̥t* `מחזיק־העמים`; *pr̥tsutúr* `המכריעות־בקרבות`; *dyumnín* `בעל־ההדר`; *táṣṭar* `מחשל`;
  √*dhī* `הגה`; *sudhúra* / *sudhúr* `טוב־המוט`; *manodhŕ̥t* `מחזיקי־המחשבה`; *praṇī́* `הנהגה`; *mánovāta* `שזכתה בהן
  המחשבה`; *svárocis* `בעל־האור־העצמי`; *sákmya* `תכונה` (`מהות` is the Kaṭha's *sattva*); *vāyúkeśa* `בעלי
  שיער־הרוח` (`רוּחַ` licensed by *vāyú*); *gopā́jihva* `בעל לשון־הרועה`; √*sū* 2 `ילד` (7.20.5b); *yamá* "twin" `תאום`,
  *yamasū́* `יולדת־התאומים` (`[היתר שם: יָמָה]`); *tamohán* `הורגי־החושך` (`[היתר שער: חושך]`: *támas* as *tamo-*);
  *ninditár* `מגנה`; *yodhá* `נלחמים`; *mā́hināvant* `הנשגב`; *daṃsánāvant* `בעל־הנפלאות`; *padvánt* / *śaphávant*
  `בעל־הרגליים` / `בעל־הפרסות`; *náma* `מרעה (?)`; *sómavr̥ddha* `שגדל־בסוֹמָה`; *tā́tr̥pi* `המשביע`; *tvā́dāta*
  `ניתן־ממך`; √*hary* (Zurich √*hr̥* 2) `השתוקק`; *haripriya* `אוהב־הצהבהבים`; *barhiṣṭhā́* `העומד־על־מצע־העשב` (not
  *bárhiṣṭha* `הרם ביותר`); *okyà* `מעון`; *dhanaṃjayá* = *dhanajít* `מנצח־ההון`; *dadhr̥ṣá* `נועז` (as *dhr̥ṣṇú*);
  *vandhureṣṭhā́* `העומד־על־מושב־המרכבה`; *namovŕ̥dh* `מגדיל־הקידה`; *ghr̥táprayas* `שמעדני חמאה מזוקקת`; *sváṅga*
  `יפה־האברים`; *vándana* `הוקרה`; *ā́tā* `מסגרת`; *súsammr̥ṣṭa* `מוברש היטב`; *mūrá* 2 `חפוז` (`נמהרים (?)` is 7.18.9c's).
- **Plural soma** *sómāḥ* `מנות־הסוֹמָה` (Book 7 `מנות־הסומה`; the Soma name check needs `סוֹמָה` in the line).
- **The bays' dual** `שני הצהבהבים` / `שני הסוסים` outside `( )`, as the book's dual convention (reviewer 2's open item).
- **Vocalized for reading:** `שָׂם` / `שָׂמִים` (3.34.5b, 3.38.3a, 5d, 3.39.6d: "put", not "there" / "heaven"), `הָאֵלֶּה`
  (3.34.8c, the deva trap), `לֵךְ`, `בּוֹא` (copied), `יַשְׁהוּ` (copied).

### Open decisions for the user
- 3.34.7c *vivásvataḥ sádane*: the name Vivasvant `וִיוַסְוַנְט` (Griffith) – Geldner and Renou read the common noun "of the
  sacrificer"; kept as the name (the verifier's row fires), noted.
- 3.36.8a *kukṣí* `לחיים` (as 2.11.11c, one Hebrew per lemma) though Grassmann gives "Bauch" and Geldner / Renou "Seiten"
  / "flancs": the harmonization may prefer `כרס` – but `כרס` is AB 7's *udara*.
- 3.36.2b *r̥bhú* as the name `רִבְּהוּ` (Geldner "(wie) R̥bhu") against Renou's adjective "habile".
- 3.38 (the riddle hymn): the subjects of 4a, 5a, 5c ("the two grandsons of heaven") and 9a are disputed (Grassmann:
  Mitra–Varuṇa and Agni; Renou: Indra and Varuṇa, Heaven and Earth); the lines keep the source's words, the notes give
  the readings. 8a *nákir me* is elliptic (no verb) and stays so.
- 3.38.9d *māyínaḥ* NOM.PL (Zurich, kept) against Renou's GEN.SG "of (Agni) the artificer".
- 3.40.2b √*hary* "long for" `השתוקק`: Zurich files it under √*hr̥* 2, which `lexmap` folds with √*hr̥̄* "be angry"
  `זעף` – a lemma-folding artefact, not a collision.

### Progress log
- Drafted hymn by hymn with a scratch generator (grammar from the Zurich tags; meaning glosses seeded from the corpus and
  overridden lemma by lemma – 120 overrides; the Hebrew per word by hand); each hymn saved, `fill`-ed and `verify`-ed as
  soon as drafted; `tr` read after each draft and the notes aligned (3.34: *māyínām* is a genitive – `(את תחבולות)
  בעלי־התחבולות הפר`, not an object; *vívāc* the disputants; 3.35: *svā́hā* an exclamation; *sámbhr̥ta* qualifies the
  sacrifice).
- **Pass (a) fidelity:** a coverage script (every unbracketed word of each line is a פירוק rendering): 5 fixes (3.37.3b,
  3.38.1a, 1b, 6d, 3.40.3a – a doubled `את (הזבח)` removed); moods re-read (injunctives *dhāḥ* 3.36.1a, 10c as requests,
  with notes; subjunctives `תשתה`, `יובילו`, `יבוא`, `תעשה`; optatives with `נא`).
- **Pass (b) consistency:** a script compared every lemma → Hebrew of the part with the rest of the corpus, and the new
  Hebrew words were grepped in reverse (`--all`): four collisions fixed (*makhá* `הלוחם` → `הקרבי`; *kukṣí* `כרסים` →
  `לחיים`; *sákmya* `מהות` → `תכונה`; *mūrá* `נמהרים` → `חפוזים`).
- **Pass (c) Hebrew:** the generated `translation-RV3.34 … 43.rtl.md` read; four homographs vocalized (`שָׂם`, `שָׂמִים`).
- §7.4 (the root חטא, `פשע`, `סליחה`, `וידוי`, `חרון`) and the reserved words grepped in lines, notes, footnotes and
  intros: none (two notes' "never `משח`" and a footnote's "creation" wording removed).
- `build RV3.34-43`; `verify RV3.34-43 --strict` and `verify RV3.1-43 --strict`: no problems; `check_bible_quotes.py`: 0.

### The text on its own terms
- **Indra's winnings as a list** (3.34.8–10): five times *sasā́na* / *asanot* "he won" – light, waters, earth, heaven,
  horses, sun, the cow, gold, plants, days, trees, the air: the cosmos as booty.
- **The blocker blocked** (3.34.3a): Indra "blocked Vṛtra" (*vr̥trám avr̥ṇot*), the root of the demon's name turned on him.
- **The poet harnesses the god's horses with his words** (3.35.2b, 4a "with the formulation I yoke for you the
  formulation-yoked"); the god is asked not to be held by "the other sacrificers" (3.35.5) – the rivalry of patrons.
- **Four ways to drink** (3.35.9–10): by Agni's tongue, by his own power, from the Adhvaryu's hand, from the Hotar's
  offering – the fire as the god's mouth.
- **The soma as old and new** (3.36.3cd): "as you drank the ancient somas, so drink today, newer!"; the god grows with each
  pressing and the earth "did not encompass him" (4c).
- **The poet as carpenter** (3.38.1a, 2b): the song is "forged" like a chariot, and the ancient poets "forged heaven"; they
  "measured" the two world-halves and "set apart the two great ones that had clashed" (3c–d) – the making of the world
  as craft and song.
- **Seeing in the mind** (3.38.6c): "I saw there, having come in thought" – the poet's vision of the Gandharvas.
- **The song is born** (3.39.1–3): from the heart, "fashioned with praise", awake at dawn, clothed in white; it is the
  "Fathers' thought, born of old"; "the twin-bearer bore twins" as the word "flew and stood on the tip of the tongue".
- **The Fathers who fought for the cows** (3.39.4–6): the ancestors (Navagvas, Daśagvas) with Indra free the cows and
  the sun "dwelling in darkness"; "he chose light from darkness, discerning" (7a).
- **The divine helpers as ferrymen** (3.39.8d *supārā́saḥ* `נוחים־לחצייה`).
- **The songs lick the god like cows their calf** (3.41.5); "do not expose the praiser to blame!" (6c).
- **The poet's ambition** (3.43.5): "will you not make me herdsman of the people, king, a seer who has drunk the
  soma?" – soma as the drink of vision; the falcon who brought it (7b).

### Key parallels
- 3.39.5d – [equivalent] Gen 1:2 `וְחֹשֶׁךְ עַל פְּנֵי תְהוֹם`: the light hidden in darkness before it is set free; here the sun
  already exists and Indra "finds" it.
- 3.39.7a – [equivalent] Gen 1:4 `וַיַּבְדֵּל אֱלֹהִים בֵּין הָאוֹר וּבֵין הַחֹשֶׁךְ`: choosing light out of darkness,
  "discerning"; the god chooses, he does not make.
- 3.38.3d – [divergence] Gen 1:7 `וַיַּבְדֵּל בֵּין הַמַּיִם …`, with Enūma eliš IV 137 (Marduk splits Tiamat "like a
  drying-fish, in two") and the Sumerian prologue "when heaven had been separated from earth" (Gilgameš, Enkidu and
  the Netherworld 8): the world's halves set apart – here by poets, of two "clashing" halves.
- 3.36.4c – [equivalent] 1 Kgs 8:27 `הִנֵּה הַשָּׁמַיִם וּשְׁמֵי הַשָּׁמַיִם לֹא יְכַלְכְּלוּךָ`: the world too small for the
  god (as 3.32.7d).
- Every parallel is a shared motif of cultures that never met (said in each bullet).

### Proposals for the shared renderings
- **F13 unchanged**; the vocalized first-occurrence `אִינְדְּרָה` in 3.38.10a is a legitimate variant (checks read the
  unvocalized line) – worth a sentence in §8.
- **New recurring words** (Decisions above), above all: *táṣṭar* `מחשל` / √*takṣ* `חישל` for the poet's craft; *sudhúra*
  / *sudhúr* `טוב־המוט`; *dhānā́* `גרעינים`; *gávāśir* `המעורב בחלב`, *yávāśir* `המעורב בשעורה` (confirmed); *sómāḥ*
  `מנות־הסוֹמָה`; *vŕ̥ṣadhūta* `מנוער־הפרים` (3.36.2d = 3.43.7a); √*hary* `השתוקק`; *puruṣṭutá* `זה־שרבים־משבחים־אותו`.
- **Names in the files only:** the Navagvas `הַנַּוַגְוָה`, the Daśagvas `הַדַּשַׁגְוָה` (10.14.6a, 2.34.12a), the
  Gandharvas `הַגַּנְדְהַרְוָה` (10.10.4c).
- **Splits for the harmonization:** ví √*muc* "unyoke" `התיר` (3.35.3c, 3.41.8a, 3.43.1c) beside √*muc* `שחרר` (as
  reviewer 4 kept *vimúcya*); *vástra* `בגד` (3.39.2c) / 2.14.3d `שמיכות`; *vándana* `הוקרה` / 7.21.5b `החנפנויות ()`;
  *hastín* "handed" `בעלי־הידיים` / KU `פיל`; √*vyac* `הקיף` (Book 7) beside pári √*vr̥* `הקיף` (reviewer 4) – one Hebrew
  for two lemmas; *dákṣiṇa* "right" `ימין` beside *dákṣiṇā* `שכר־הכוהנים` (the pun of 3.39.6d).
- **Tool:** the `חושך` gate's licence should take *tamo-* in compounds (*tamohán*, 3.39.3d; escaped with
  `[היתר שער]`); the `שבת` gate correctly passes `שישבת` (word-initial ש) but blocked `לשבת` "to sit" (3.41.9c, rewritten
  `לישיבה על`) – an exemption like the Egyptian corpus's would spare later translators.

### Lessons for the guidelines
- **A formula copied "character for character" meets the first-occurrence vocalization rule** where the refrain is the
  hymn's first naming of the god (3.38): vocalize there; the checks compare unvocalized text.
- **Reverse-grep every new Hebrew word across all corpora before the hand-off:** four of this part's new words were
  another lemma's Hebrew (`הלוחם`, `כרס`, `מהות`, `נמהרים`), invisible to a lemma → Hebrew check.

### Review (reviewer 5)
Independent fidelity review of all 355 pādas (2026-12-18; Jamison not consulted – not on this VM; `tr` and `gra` / `mw`
are the check): every `>` line read beside its Zurich forms and tags and the per-word Hebrew and meaning gloss of its
פירוק (viewer script); `lexmap` over the whole corpus, every part-5 lemma marked "more than one Hebrew" screened by script
against Books 7 / 2 / parts 1–4 (the flags were inflection, folded homonyms – *dhānā́* / *dhána*, √*vas* "wear" / "dwell" /
"desire", *mā́* / √*mā* – or splits already recorded); every quoted Latin / Cyrillic wording in notes and intros checked by
script against `tr`, the dictionary ones against `gra` / `mw`; every quotation in the intros and "ההקשר" paragraphs
checked by script against the lines; §7.4 and biblical idiom grepped in lines, notes and intros (none); F13 3.34.11 =
35.11 = 36.11 = 39.9 = 43.8 = 3.30.22 (identical), 3.38.10 differs only by the vocalized first-occurrence `אִינְדְּרָה`;
**echo control in 3.38–3.39:** 3.38.3d `שמו בנפרד` and 3.39.5d `השוכן בחושך` (*támas*) keep to the Sanskrit; Gen 1 only
in the הקבלה bullets. **2 lines fixed**, plus glosses, notes, intros. After the fixes: `build RV3.34-43`; `verify RV3.1-43
--strict`: no problems (the three justified differences: 3.35.6c / 10.14.5d `שישבת` – the absolutive has no person,
Indra is addressed –, 3.1.21d / 10.14.6d, 3.17.4d / 2.40.1d); `check_bible_quotes.py`: 0.

| Label | Before | After | Why |
|---|---|---|---|
| 3.34.5c | `הבחין את ההגויות האלה` | `עשה מובחנות את ההגויות האלה` | *ácetayat* is the causative stem *cetáya-* "make perceptible" (Geldner "gab … ein", Renou "a mis en lumière"); Book 7's causatives 7.86.7c `עשה … מבחינים`, 7.80.2d `עשתה מובחנים`; `הבחין` is the plain verb (*ciketa*) |
| 3.39.7a | `מכיר (ההבדל)` | `מכיר (את השוני)` | echo control: the supplement drew on the root בדל of Gen 1:4 in the very verse the הקבלה bullet sets beside it; *vi-jānán* is √*jñā* `הכיר` |

- **פירוק glosses:** *īmahe* √*yā* 2 "אשר" → "להתחנן, לבקש" (3.37.3b, 6b, 3.42.6c); *patyate* √*pat* 2 "לעוף" → "לשלוט, להיות
  אדון" (3.36.4b); *vivyāca* √*vyac* "קיפל, גלל" → "להקיף, להכיל" (3.36.4c, 8b); *śríyaḥ* *śrī́* "השעין" → "תפארת"
  (3.38.4b); √*r̥* "עם ví: להיפרץ" → "להניע" (3.34.2b) / "עם sám: להתנגש" (3.38.3d); *avr̥ṇot* "עם ápa: לפתוח" → "לכסות,
  לעצור" (3.34.3a); *yemúḥ* "הושיט" → "להושיט; לרסן" (3.38.3c); *yáśas* "נכבד" → "כבוד" (3.40.6c); 3.41.2a a broken
  parenthesis closed.
- **Notes:** 3.34.5c and 3.39.7a follow the lines; Grassmann misquoted and made exact: *bhū́ridātra* ("viele Gaben habend,
  gabenreich", not "reiche Gaben spendend"), *ráṇa* ("Ergötzen, Lust, Freude"; "Kampf (als Gegenstand der Lust)", not
  "Lust, Kampflust"), *śurúdh* ("der Starke, der Held", f. "stärkender Trank", not "Kraft, Stärkung").
- **Intros / "ההקשר" (quotations made exact or claims cut back to the lines):** 3.34 "שלושה בתים" (8–10; the context had
  "five", the intro "two") and `"מניע … את הקול"`, `"עזר קדימה לצבע האָרְיָה"`; 3.35 `(אותו)` removed from a quotation;
  3.37 "to prevail in the contests for prize, splendour and fame" → the lines' own "גובר "בפרסים"", "בהדרים … ובתהילות"
  לגבור "על המתנכלים""; 3.38 `"ראיתי שם – אחרי שבאתי במחשבה –"` (1 sg., quoted as 3 sg.), the two kings `שָׂמִים (להם)`
  the rule (not "hold"); 3.39 `"ערה, במועצה מקולסת"` (the song, f.), `"אבותינו, נלחמים על הפרות"`, `באו` (√*gam*); 3.40
  `"… אנו קוראים"`; 3.41 `"רדוף … אחר"`; 3.43 `"בוא, פונה הנה …"`, `"אשר בהתבסמות ממנו …"`.
- Checked and kept: 3.37.1c `מפנים הנה` (*tvā́* = *tvā ā́*: Zurich parses the preverb; the note's *ā́ vartayāmasi* is right);
  3.41.7b *jarāmahe* `ניעורים` (Geldner "wach", Renou "veillons"); 3.38.3c `ריסנו` (= 7.66.10c).

**Rulings left for the coordinator:**
- F13 in 3.38.10a: `אִינְדְּרָה` vocalized because the refrain is the hymn's first naming of Indra (the verifier's per-file
  rule); the letters are identical to 3.30.22a. Accept as the formula's one variant (translator's proposal), or exempt
  formula lines from the first-occurrence rule.
- 3.36.8a *kukṣí* `לחיים` (Grassmann "Bauch", Geldner "Seiten", Renou "flancs") for one Hebrew per lemma with 2.11.11c –
  both places may want `בטן` (`כרס` is AB 7's *udara*; `בטן` is *jaṭhára*, so a new word would be needed: `כרסים`?).
- 3.42.9b *pratnám* `כמו (בימים) העתיקים`: `כמו` stands outside `( )` for the adverb "as of old"; `מקדם` would avoid it.
- 3.43.4c *juṣāṇáḥ* `מתענג בסחיטה` beside `התענג על` (3.40.8c, 3.43.2d): Hebrew government only, kept.

## RV3.44–3.53 (part 6: Indra – the bays, the newborn drinker, the cakes; Viśvāmitra, the Bharatas and Sudās; translator 6, Round 9 run 1)

### Scope
RV 3.44–3.53, 308 pādas: Indra 3.44 (20, bṛhatī; the *hari-* sound-play), 3.45 (20; the peacock-haired bays, "let no one
hold you like snarers a bird"), 3.46 (20; "the well of thoughts"), 3.47 (20; with the Maruts), 3.48 (20; the newborn
Indra drinks the soma as his mother's milk; F13), 3.49 (20; "crusher of obstacles"; F13), 3.50 (20; *svā́hā*; stanza 4 =
3.30.20; F13), 3.51 (45; jagatī / triṣṭubh / gāyatrī: the songs go to Indra; Śāryāta), 3.52 (28; the cakes, grains and
gruel at the three pressings – cf. 3.28), **3.53** (95; Indra and Parvata; the poet holding the god's hem; the Aṅgirases
who give to Viśvāmitra; Viśvāmitra and Sudās, the horse released "for wealth"; "this formulation of Viśvāmitra protects
the Bharata people" 12; the Kīkaṭas and Pramaganda 14; Sasarparī 15–16; the chariot charm 17–20; the stanzas against the
enemy 21–24). Ten annotated files, ten intros, built (`build RV3.44-53`); `verify RV3.44-53 --strict`: no problems (one
justified repeated-line difference, below); `check_bible_quotes.py` on all my files: 0 problems.

### Sources consulted
The Zurich text and morphology (`data`); Grassmann (`gra`) and Monier-Williams (`mw`) for every hapax and hard word
(*haryatá*, *háridhāyas*, *hárivarpas*, *harít*, *hárita*, *mayū́raroman*, *pāśín*, *vr̥trakhādá*, *darmá*, *abhisvaré*,
*ārujá*, *kulyā́*, *aṅkín*, *sampā́raṇa*, *svayú*, *smáddiṣṭi*, *ájūryant*, *vŕ̥ṣṇya*, *dhanaspŕ̥t*, *ápratīta*, *śāsá*,
*viśvāsáh*, *gáviṣṭi*, *kanī́na*, *rásāśir*, *giriṣṭhā́*, *turāṣáh*, *vibhvataṣṭá*, *ghaná*, *hariṣṭhā́*, *pr̥thujráyas*,
*vyānaśí*, *kārá*, *vastár*, *túmra*, *mimikṣú*, *jávas*, *√iṣaṇy*, *śākín*, *vājasáni*, *dhāmasác*, *ākará*, *stúbh*,
*niṣṣídh*, *dā́tivāra*, *rādha*, *karambhín*, *pacatyà*, *vadhūyú*, *tū́rṇyartha*, *karambhá*, *apūpá*, *naicāśākhá*,
*sasarparī́*, *pakṣyà*, *palastijamadagní*, *īṣā́*, *pātalyà*, *áriṣṭanemi*, *anaḍváh*, *khadirá*, *spandaná*, *śiṃśápā*,
*lodhá*, *apapitvá*, *jyā̀vāja*, *ukhā́*, *ánr̥tupā*, *devajā́*); `freq RV3.44-53`, `lexmap` and `grep --all` for every
recurring lemma; after drafting each hymn `tr` (Griffith, Grassmann, Geldner, Elizarenkova, Renou; quoted only from its
output – every Latin / Cyrillic quotation in the notes checked by script against `tr`, the dictionary ones against
`gra` / `mw`). **Jamison not consulted** (not reachable on this VM; the files' headers say so). The Ugaritic parallel
(3.53.2c) was taken from its annotated file (`../../מיתוסים-אוגריתיים/1-מחזור-בעל/annotated-1.6.rtl.md`, II 9–11).

### Decisions
- **F13** (3.48.5, 3.49.5, 3.50.5) copied from 3.30.22 character for character, with the `[היתר שם: וְרִטְרָה …]` escape
  in 5d (the entries are identical to 3.43.8, checked by `diff`). **3.50.4 = 3.30.20** copied (all four pādas, with their
  פירוק); **3.52.7d = 3.47.2b** (first copy here); **3.53.6c = 5c**; **3.48.4b = 7.101.3b**; **3.50.2d = 7.29.1c** (and
  3.51.10c follows its wording); **3.53.16c** aligned with 7.80.2a (`שָׂמָה לה חיים חדשים`), **3.53.18d** with 7.16.6b (`כי
  אתה …`), **3.53.7b** with RV 10.10.2c.
- **The one repeated-line difference:** 3.53.7d *sahasrasāvé prá tiranta ā́yuḥ* = 7.103.10d `בסחיטת־האלף מאריכות את
  החיים` – there the frogs (Hebrew feminine), here the patrons, the Aṅgirases (masculine): `מאריכים`. Justified in the
  apparatus.
- **The *hari-* hymn 3.44:** *hári* `צהבהב` (Book 7), *hárita* `ירקרק` (7.103), *harít* `צהבהבה`, *háryaśva*
  `בעל־הסוסים־הצהבהבים`, *haryatá* `רצוי` (2.21.1d), √*hary* `השתוקק` (3.40.2b); new *háridhāyas* `מזין־הצהבהב`,
  *hárivarpas* `צהבהב־התואר` (*várpas* `תואר`). The sound-play is explained in the notes and the intro, not imitated.
  3.44.2a *arcayaḥ* (Zurich √*r̥c*, injunctive; the stem *arcáya-* "make shine": Geldner, Renou) `הבהקת` – a split by sense
  from √*r̥c* "sing" `זימר` (3.51.4b `זַמְּרוּ`), recorded.
- **3.48, the newborn drinker:** *pīyū́ṣa* `חלב־הבכורה` (2.13.1d), *ū́dhar* `עטין`, *upasthā́ya* `אחרי שעמד ליד` (√*sthā*),
  √*īḍ* `התפלל` (the infant "prayed for food"); *kanī́na* `רך־השנים` (*yúvan* keeps `צעיר`); √*muṣ* `גזל`; *camū́* `קערה`.
- **3.52, the cakes:** *puroḍā́ś* `עוגת־זבח` (§5.7), *pacatyà* `מבושלת` (3.28.2a), *dhānā́* `גרעינים`, *karambhá*
  `דייסת־שעורה` (Grassmann "Gerstenbrei"; bare `דייסה` is *odana*, KU 1.2.25a), *karambhín* `בעל־דייסת־השעורה`, *apūpá*
  `עוגה`, *apūpávant* `בעל־העוגה`; the three pressings `סחיטת־הבוקר` (3.28), `סחיטת הצהריים`, `הסחיטה השלישית`.
- **3.53, names** (§3.1 "(RV 3)" rows): Kīkaṭas `קִיקַטָה`, Pramaganda `פְּרַמַגַנְדָה`, Sasarparī `סַסַרְפַּרִי`, Jamadagni
  `גַ'מַדַגְנִי`, Sudās `סוּדָאס`, the Bharatas `בְּהַרַטָה` (*bharatásya putrā́ḥ* `בני בְּהַרַטָה`, *bhā́rata jána* `העם של
  בְּהַרַטָה`), the Kuśikas `בני קוּשִׁיקָה`, Viśvāmitra `וִישְׁוָמִיטְרָה` (pl. `בני וִישְׁוָמִיטְרָה`, 3.1.21b). *indrāparvatā*
  `אִינְדְּרָה וההר` (*párvata* keeps `הר`, §5.2; the god Parvata in the note).
- **3.53.12** `של וִישְׁוָמִיטְרָה – מגונן – / הנוסח הזה על העם של בְּהַרַטָה.` (√*rakṣ* `גונן`, *bráhman* `נוסח`).
- **3.53.21–24 (against the enemy):** the lines have no √*śap*, so the gated root ארר is not used at all; √*dviṣ* `שנא`
  (Book 7), *padīṣṭa* (precative) `ייפול נא`, *prāṇá* `נשימה`, √*hā* `עזב`; no curse or magic vocabulary in lines, notes or
  intros (the note on 21c says only "ordinary verbs, no √*śap*"). The late tradition that these stanzas are aimed at
  Vasiṣṭha is mentioned in one note as Sāyaṇa's, with "the text names no one".
- **3.53.17–20 (the chariot charm):** *ákṣa* (axle) `ציר` (7.33.4b), *vīḷú* `קשה` (Book 2 *vīḷudveṣas* `קשה־השנאה`;
  *sthirá* keeps `איתן`), *vīḷitá* `מוקשה`, *vīḷáyasva* `הִתְקַשֵּׁה`; *yugá* "yoke" `עול` (§11.25); *īṣā́* `יצול`; *pātalyà*
  transliterated `פָּטַלְיָה` ("a part of the chariot", Grassmann; *śámyā* keeps `יתד־העול`); *áriṣṭanemi*
  `בעל־החישוק־שלא־ניזוק` (*nemí* `חישוק`); *anaḍváh* `שור־המשא`; *vánaspáti* `אדון־היער` (the wooden chariot); the trees
  *khadirá* `קְהַדִירָה` (transliterated so that the Bible's acacia `שִׁטָּה` is not evoked), *spandaná* `סְפַּנְדַנָה`, *śiṃśápā*
  `שִׁימְשַׁפָּא`.
- **Other new words (selection):** *rā́sabha* `עַיִר` (vocalized; *gardabhá* `חמור`); *nidhā́na* `בית־גנזים` (3.31.2b, kept for
  one Hebrew per lemma: "where the chariot is put away"); *kalyā́ṇa* `יפה` (`נאה` is *śubhrá*'s); *suráṇa* as a noun
  `שמחה־טובה` (3.3.9a adj. `השמח־היטב`); √*priyāy* `התיידד`; *jyā̀vāja* `בעל־תנופת־המיתר`; *apapitvá* `נסיגה` / *prapitvá*
  `התקדמות` (7.41.4b); *lodhá* `לוֹדְהָה` (transliterated); *ukhā́* `סיר` (*carú* keeps `קדרה`); *phéna* `קצף`; *pakṣyà* `בת־הצד
  (?)`; *mimāya* (√*mā* 2) `געתה`; *ámati* `דלות` (Book 7); *āśír* `תערובת־החלב`; *kārá* `התמודדות` (`תחרות` is *spŕ̥dh*'s);
  *purumāyá* `בעל־התחבולות־הרבות` (`רב־התחבולות` is *māyāvín*'s); *vājasáni* `הזוכה בפרס` (as *vā́jasāti* `זכייה בפרס`;
  *vājín* keeps `זוכה־הפרס`); *dhanaspŕ̥t* `מחלץ־ההון` (√*spr̥* `הציל`); *darmá* `מבקיע` (√*dr̥*); √*ruj* compounds
  `מנפץ־וָלָה`, `מנפץ`; *vr̥trakhādá* `אוכל־וְרִטְרָה`; *smáddiṣṭi* `מקצה־יחד (?)` (√*diś* `הקצה`; Geldner "gleichmäßig
  zuteilend"); *śāsá* `המכוון` (√*śās*, Book 7); *stúbh* `פזמון`; √*panasy* `נערץ` (3.1.13d *pániṣṭha*); *niṣṣídh*
  `תשורה`; *ākará* `מוציא־הטוב`; √*iṣaṇy* `גַּיֵּס`; *jávas* `מרוצה`; *túmra* `חסון`; √*dad* `ינצור`; *dhāmasác*
  `המתלווה־לתחומים`; *pakvá* "ripe" `בשל` (3.45.4c) – a split by sense from `אפוי` (2.40.2c, 3.30.14b, milk "cooked" in the
  cow), recorded.
- **The vr̥trá rule:** 3.47.3d *áhan vr̥trám* `הרגת את וְרִטְרָה` (Indra's myth: the name); 3.53.11c *rā́jā vr̥tráṃ
  jaṅghanat* `המלך את המחסום יהרוג ויהרוג` (the king's enemy: Geldner "den Feind"; Renou "Vr̥tra"), with the escape.
- **Causatives as causatives:** 3.46.2d `הָבֵא למלחמה`, `הַשְׁכֵּן`; 3.48.3c `מסיר הלאה`; 3.53.11a *cetáyadhvam* `עשו את עצמכם
  מובחנים` (as 3.34.5c); 3.53.19d *jīhipaḥ* `אל תשאיר`; 3.53.23c *hāsayanti* `מריצים להתחרות`.
- **Escapes:** `[היתר שם: יָמָה]` at 3.45.1c (*yaman* "may they hold") and 3.53.19d (*yā́ma* "journey"); `[היתר שם: בְּהַגָה]`
  at 3.49.4d (*bhāgá*); `[היתר שם: וְרִטְרָה]` at 3.49.1d, 3.53.11c and in every F13d; **`[היתר שער: נוח]` at 3.50.3a** –
  *supārá* `נוח לחצייה` (Book 7, 3.33.9c `נוחות לחצייה`) in the singular is blocked by the נָח gate (§7.1), which passes
  the plural forms: the established Hebrew kept, the escape recorded (see Proposals).

### Open decisions for the user
- 3.44.2a *arcayaḥ* `הבהקת` ("made shine") against √*r̥c* `זימר` elsewhere: one lemma in Zurich, two senses (Grassmann:
  "shine" is the older sense).
- 3.45.2c *abhisvaré* `מאחורי (?)` (Grassmann "hinter") against Geldner / Renou "who urges with his voice".
- 3.47.5b *śāsá* `המכוון` (MW "commander, ruler, chastiser") – √*śās* is `כוון` in Book 7 but `מורה` in part 4.
- 3.50.3a *mimikṣú* `המבקש־להתערב (?)` (Geldner, from √*mikṣ*) against Grassmann's "reichlich strömend" (√*mih*).
- 3.51.12a *kukṣí* `לחיים` follows part 5's decision for one Hebrew per lemma; here too "belly / flanks" (Grassmann,
  Geldner, Renou) – the harmonization's `כרס`/`בטן` question applies to three places now.
- 3.53.5d *vājíno rā́sabhasya* read as one animal (Geldner "den siegreichen Esel") or two (Renou).
- 3.53.16c *pakṣyà* `בת־הצד (?)` (Geldner "on my side", Renou "winged", Grassmann "of half-months").
- 3.53.22ab: the subject of "heats the axe, cuts the śimbala" is unstated; kept as `(הוא)`.

### Progress log
- Drafted hymn by hymn with translator 5's scratch generator (copied to `t6/`; grammar from the Zurich tags; meaning
  glosses seeded from the corpus and overridden lemma by lemma – ≈ 300 overrides; the simile *ná* glossed automatically by
  its Hebrew; the Hebrew per word by hand); each hymn saved, `fill`-ed and `verify`-ed as soon as drafted, its intro
  written and `build` run; `tr` read after forming my reading of each hymn.
- **Pass (a) fidelity:** a coverage script (line words ↔ פירוק renderings): three token fixes (3.46.2c `של ההוויה`,
  3.52.3b, 3.53.15c); pronouns added as subjects put in `( )` (3.53.22a, b); moods re-read (precatives 3.50.1d `תגשים נא`,
  3.53.21c `ייפול נא`; subjunctives 3.53.3a–b, 4c–d, 11c–d, 13c; injunctives with *mā́* as prohibitions 3.45.1c, 3.53.2a,
  17b, 19d, 20b).
- **Pass (b) consistency:** a lemma → Hebrew comparison with the rest of the corpus and a reverse check (every Hebrew
  string of my files against other lemmas): five collisions fixed – *kārá* `תחרות` → `התמודדות`; *purumāyá* `רב־התחבולות`
  → `בעל־התחבולות־הרבות`; *karambhá* `דייסה` → `דייסת־שעורה`; *kalyā́ṇa* `נאה` → `יפה`; 3.53.23c `בתחרות` → `להתחרות`.
- **Pass (c) Hebrew:** the generated `translation-RV3.44 … 53.rtl.md` read; one punctuation fix (3.47.3c).
- **Intros and "ההקשר":** every quotation checked by script against the lines: about a dozen misquotes made exact (word order in
  3.45.4c, `הבלתי־מזדקן`, `הארץ־והשמים`, `גדולות עשה`, 3.53.12 as its two lines stand, …); one claim cut from the 3.53
  intro (the horse sacrifice stays in the note of 11b, as "probably").
- §7.4 and curse / magic vocabulary grepped in lines, notes and intros: none (the only hits were `האחרון`).
- `build RV3.44-53`; `verify RV3.44-53 --strict`: no problems; `check_bible_quotes.py`: 0.

### The text on its own terms
- **A hymn made of one sound** (3.44): *hári*, *hárita*, *harít*, *haryatá*, √*hary* in nearly every pāda – the god, his
  horses, his chariot, his weapon, heaven, earth and the soma all "golden".
- **The weapon is the drink** (3.44.5): the white, eager vajra "covered with bright ones" is "the pressed (soma)" – Indra
  uncovers both at once.
- **Rival sacrificers** (3.45.1c–d): "let no one hold you like snarers a bird; pass them by as a desert".
- **The god as a well** (3.46.4): "the well of thoughts", into whom the somas flow "as streams into the sea"; Heaven and
  Earth carry the soma for him "as a mother the embryo" (5).
- **The newborn who drank first** (3.48): on the day of his birth, standing by his mother, the infant asks for food and
  looks to the soma "as to an udder" – the soma is his colostrum; then he overpowers his father Tvaṣṭṛ and steals it.
- **The Maruts as fellow-drinkers** (3.47, 3.51.7–9): the god "gave them a share", and they "strengthened" him; they cheer
  him now.
- **Earth pays tribute** (3.51.5): the earth carries goods, and heavens, plants, waters, streams and trees "guard the wealth
  for Indra".
- **A meal in three courses** (3.52): grains, barley-gruel, cake and the *puroḍā́ś*, one set per pressing; the gruel for
  Pūṣan, the grains for the horses.
- **Holding the god's hem** (3.53.2c): the poet grasps Indra's garment "as a son his father's", then lets him go home to his
  wife (4–6): "on both sides you have a goal".
- **The poet's power over the river and the king** (3.53.9–12): the seer "held back the flowing river", brought Sudās, set
  the horse free "for wealth", and his "formulation protects the Bharata people".
- **A cow that gives no milk to the gods** (3.53.14): the Kīkaṭas' cattle are useless to the sacrifice; their wealth should
  pass to the poet's people.
- **Speech as a lowing cow** (3.53.15–16): Sasarparī, given by Jamadagni's line, "lowed loud", "pressing away poverty",
  and spread "fame among the gods".
- **The charm for the road** (3.53.17–20): oxen, axle, pole, yoke, felly, the woods of the chariot are each addressed;
  "axle, hard, hardened – harden!"; "in well-being, to the houses, to the halt, to the unyoking".
- **Wishing harm without cursing** (3.53.21): "who hates us, may he fall below; whom we hate, may breath leave him" –
  plain verbs of hating and falling, no word of cursing.

### Key parallels
- 3.53.2c – [equivalent] 1 Sam 15:27 `וַיַּחֲזֵק בִּכְנַף מְעִילוֹ וַיִּקָּרַע`, Zech 8:23 `וְהֶחֱזִיקוּ בִּכְנַף אִישׁ
  יְהוּדִי`: grasping the hem of one who is leaving; with Anat seizing Mot "by the hem of his garment" (KTU 1.6 II 10).
- 3.53.9b – [equivalent] 2 Kgs 2:8 `וַיַּכֶּה אֶת הַמַּיִם וַיֵּחָצוּ הֵנָּה וָהֵנָּה`: a man of god holds back a river.
- 3.53.12d – [divergence] Num 6:24 `יְבָרֶכְךָ יְהוָה וְיִשְׁמְרֶךָ`: words that guard a people – here the poet's own
  formulation protects, there the god.
- 3.53.21d – [equivalent] Ps 139:21–22 `הֲלוֹא-מְשַׂנְאֶיךָ יְהוָה אֶשְׂנָא`, `תַּכְלִית שִׂנְאָה שְׂנֵאתִים`: open
  hatred of the enemy spoken before the god.
- 3.53.23d – [equivalent] Deut 22:10 `לֹא תַחֲרֹשׁ בְּשׁוֹר וּבַחֲמֹר יַחְדָּו`: animals that do not belong together.
- 3.46.4d – [equivalent] Eccl 1:7 `כָּל הַנְּחָלִים הֹלְכִים אֶל הַיָּם וְהַיָּם אֵינֶנּוּ מָלֵא`: streams into the sea.
- 3.51.5b – [equivalent] Ps 24:1 `לַיהוָה הָאָרֶץ וּמְלוֹאָהּ`: the earth and its goods belong to the god.
- 3.45.4c – [equivalent] Isa 17:6 `וְנִשְׁאַר בּוֹ עוֹלֵלֹת כְּנֹקֶף זַיִת`: beating the tree for its fruit.
- Every parallel is a shared motif of cultures that never met (said in each bullet).

### Proposals for the shared renderings
- **F13 unchanged** (three more copies, identical).
- **New names** (files only; no §3.1 row needed – none fires on another text): Śāryāta `שָׁארְיָאטָה` (3.51.7b),
  Naicāśākha `נַיְצָ'אשָׁאקָה` (3.53.14d), Palasti `פַּלַסְטִי` (3.53.16d, `בני פַּלַסְטִי ובני גַ'מַדַגְנִי`), Vibhvan
  `וִיבְּהְוַן` (3.49.1c), the trees *khadirá* `קְהַדִירָה`, *spandaná* `סְפַּנְדַנָה`, *śiṃśápā* `שִׁימְשַׁפָּא`, *śimbalá*
  `שִׁימְבַּלָה`, the animal *lodhá* `לוֹדְהָה`, the chariot part *pātalyà* `פָּטַלְיָה`. *indrāparvatā* `אִינְדְּרָה וההר`.
- **New recurring words:** *karambhá* `דייסת־שעורה`, *apūpá* `עוגה`, *dhānā́* `גרעינים` (confirmed), *ákṣa* (axle) `ציר`,
  *yugá* (yoke) `עול`, *vīḷú* `קשה`, *rā́sabha* `עַיִר`, *gardabhá* `חמור`, √*dviṣ* `שנא`, *prāṇá* `נשימה` (confirmed),
  *ukhā́* `סיר`.
- **Tool:** the נָח gate (§7.1) blocks the singular `נוח` of *supārá* `נוח לחצייה` while passing `נוחים` / `נוחות`: either a
  licence for *supārá* (and *sukhá* if it comes) or a rule that `נוח־` / `נוח ל־` is the adjective; escaped here
  (3.50.3a).
- **For the harmonization:** *pakvá* `אפוי` / `בשל` (by sense); √*r̥c* `זימר` / `הבהקת` (3.44.2a); *smáddiṣṭi* `מקצה־יחד (?)`
  / 7.18.23b `מאומנים יחד ()`; *nidhā́na* `בית־גנזים` (also the chariot's "garage" here); *suráṇa* noun / adj.; *kukṣí*
  `לחיים` (now three places).

### Lessons for the guidelines
- **Check every quotation in an intro or a context paragraph by script against the lines** (the quoted strings, split at
  `…`, must occur in the unvocalized `>` lines): about a dozen misquotes of this part were found that way before the review – word
  order changed when paraphrasing, an article or a pronoun added, a maqaf compound split.
- **A reverse check (every Hebrew string of a part against every other lemma's Hebrew) finds what a lemma → Hebrew check
  cannot**: five collisions here (`תחרות` twice, `רב־התחבולות`, `דייסה`, `נאה`), all in words new to the part.

### Review (reviewer 6)
Independent fidelity review of all 308 pādas (2026-12-18; Jamison not consulted – not on this VM; `tr` and `gra` / `mw`
are the check): every `>` line read beside its Zurich forms and tags, Geldner / Renou, and the per-word Hebrew and meaning
gloss of its פירוק (viewer script); a script checked that every פירוק rendering occurs in its line; `lexmap` over the whole
corpus, every part-6 lemma marked "more than one Hebrew" screened by script against Books 7 / 2 / parts 1–5 (the flags were
inflection, folded homonyms – *sasa* / *śāsá*, *aja* –, or splits already recorded: *pakvá*, *smáddiṣṭi*, *nidhā́na*);
every Latin-script quotation in notes and intros checked by script against `tr`, the Grassmann / MW ones against `gra` /
`mw` (all found); every Hebrew quotation in the intros and "ההקשר" paragraphs checked by script against the lines; §7.4,
ארר, the כשף family and biblical idiom grepped in lines, notes and intros (none; 3.53.21–24 render √*dviṣ*, √*pad*, √*hā*,
*prāṇá* by their own Hebrew); F13 3.48.5 = 49.5 = 50.5 = 3.30.22 and 3.50.4 = 3.30.20 (verify: identical); speakers and
addressees of 3.53 checked (1–2, 4–6, 14, 18, 21, 24 to Indra; 3a–b the adhvaryu; 10–11 the Kuśikas; 12 and 16d the poet in
the 1st person; 19 the axle; 23a "people"). **No `>` line needed a fix**; 11 glosses and 11 intro / context passages fixed.
After the fixes: `build RV3.44-53`; `verify RV3.1-53 --strict`: no problems (the four justified differences: 3.35.6c,
3.1.21d, 3.17.4d, and 3.53.7d / 7.103.10d `מאריכים` – the patrons, not the frogs); `check_bible_quotes.py`: 0.

| Label | Before | After | Why |
|---|---|---|---|
| 3.46.5c, 3.52.2c (gloss) | *mr̥janti*, *sisrate* "3 יחיד" | "3 רבים" | Zurich mis-tags the plural; the lines and notes already read plural |
| 3.50.1a, 3.51.9c (gloss) | *pibatu* "ציווי … 2 יחיד" | "3 יחיד" | Zurich's "SG.2" is wrong (`ישתה`; the notes said so) |
| 3.53.19a (gloss) | *vyayasva* "ציווי הווה פעיל" | "בינוני" | *-sva* is middle (Zurich "ACT") |
| 3.51.12a (gloss) | √*aś* "להיות" | "להשיג" | the lemma is √*aś* "reach" (`ישיג`), not √*as* |
| 3.52.6b (gloss) | *ā́hutam* √*hu* "לקרוא" | "לנסוך" | √*hu* "pour, offer" (`הנסוכה`), not √*hū* |
| 3.50.1d, 3.53.21c (gloss) | *r̥dhyāḥ*, *padīṣṭa* "אאוריסט … 3 יחיד" | "פרקטיב אאוריסט …" | the mood, as the notes and the corpus's other precatives |
| 3.49.4b, 3.53.7b, 7d; 3.51.1d, 3.52.8c (gloss) | *vásubhiḥ* "טוּב"; *diváḥ* ("של השמים"); *tirante* "לעבור"; *divé-dive* "שמים" | "…; ברבים: הוַסוּ (אלים)"; ("השמים"); "…; עם prá: להאריך"; "שמים; יום" | the gloss / rendering fits the Hebrew of the line |
| 3.45 intro | "– זובחים אחרים, שהיו רוצים לעכב אותו אצלם"; "דימוי של קציר" | cut; "דימוי של ניעור פרי" | the line says only "(אנשים) כלשהם"; beating fruit off a tree is no harvest of grain |
| 3.46 intro | "הסוֹמָה הוא עובר" | "את הסוֹמָה … כמו אם את העובר – נושאות" | a simile, not an identity |
| 3.48 intro | "הסוֹמָה הוא חלב האם של האל" | cut | the lines say "חלב־הבכורה של הגבעול", "(כאל) עטין" |
| 3.49 intro / context | "המשורר אומר לעצמו"; "דוהר … "כסוס דוהר""; "נוסע "כמו מרכבה""; "עובר עליו" | "המזמור פותח"; ""במאבקים חש כסוס דוהר""; the line's own words; "עובר (עליו)" | *śáṃsa* has no stated addressee; quotations as the lines stand |
| 3.50 intro / context | "שָׂמוּ את הסוֹמָה המעורב בחלב, ואת אִינְדְּרָה "לבכורה"" | "המהללים את אִינְדְּרָה "שָׂמוּ" את הסוֹמָה – "המבקש־להתערב (?) בפרות" – "נוח־לחצייה", "לבכורה, להזנה"" | *índram* is the object of *gr̥ṇānā́ḥ* (Geldner); *mimikṣú* is uncertain |
| 3.53 intro | "כדי שהמלך יגבר "קדימה, אחורה, מעלה""; "הן אינן חולבות לזבח" | ""המלך את המחסום יהרוג ויהרוג – קדימה, אחורה, מעלה""; ""לא את תערובת־החלב חולבות"" | no purpose clause and no "prevail" in 11c; "for the sacrifice" is not in 14b |

**Rulings left for the coordinator:**
- 3rd-person imperatives with or without `נא`: part 6 has both (3.51.12a *aśnotu* `ישיג נא`, 3.51.11c *mamattu* `יבסם`,
  3.53.17c `ינצור`); the corpus too (about 50 of 300 with `נא`). Kept; a rule (`נא` only for optative / precative) would
  touch every book.
- 3.53.9b √*stambh* `תמך` ("he propped the river"; Geldner "staute", Renou "a étayé (en le freinant)") kept for one
  Hebrew per lemma; `עצר` would follow the sense here.
- 3.53 heading and notes of 17–20 call the stanzas `לחש` ("charm"); not a curse word and not in a line – kept.
- 3.52.5d `אל (אותך) בשירים מתפלל` (*úpa … ī́ṭṭe*): `אל` without its pronoun is awkward Hebrew; `אלי(ך)` or `(אליך)` would
  be cleaner – left to the harmonization's bracket rules.
- The open decisions of translator 6 (3.44.2a, 3.45.2c, 3.47.5b, 3.50.3a, 3.51.12a, 3.53.5d, 16c, 22ab) stand: each
  reading was checked against `tr` and the dictionaries and is defensible.

## RV3.54–3.62 (part 7: the All-Gods and the one lordship, the Aśvins, Mitra, the Ṛbhus, Dawn, the Gāyatrī; translator 7, Round 9 run 1)

### Scope
RV 3.54–3.62, 413 pādas: the All-Gods 3.54 (88; the poet's question 5a = RV 10.129.6a; "the One" 8c), **3.55** (88; the refrain
F12 in all 22 stanzas), 3.56 (32; the hymn of threes), 3.57 (24; the thought as a milk-cow); the Aśvins 3.58 (36); **Mitra
3.59** (32; the only hymn to Mitra alone; tristubh 1–5, gāyatrī 6–9); the Ṛbhus 3.60 (28; `בְּנֵי סוּדְהַנְוַן`); Dawn 3.61 (28);
**3.62** (57; pairs of stanzas to Indra–Varuṇa, Bṛhaspati, Pūṣan, Savitṛ, Soma, Mitra–Varuṇa; **the Gāyatrī 10**; Jamadagni
18). Nine annotated files, nine intros, built (`build RV3.54-62`); `verify RV3.54-62 --strict`: no problems (two justified
repeated-line differences, below); `verify RV3 --strict`: no problems; `check_bible_quotes.py` on all my files: 0.

### Sources consulted
The Zurich text and morphology (`data`); Grassmann (`gra`) and Monier-Williams (`mw`) for the hapaxes and hard words
(*kārín*, *r̥dūdára*, *ákava*, *hitámitra*, *ākṣít*, *anūrúdh*, *ápravīta*, *palitá*, *yamyà*, *tryávi*, *sadhrīcīná*,
*padajñā́*, *tripājasyá*, *vedyā́*, *bandhútā*, *prátijūtivarpas*, *devatvá*, *sukr̥tyā́*, *sahásraṇītha*, *hóman*,
*svásara*, *bhárgas* …); `freq RV3.54-62`, `lexmap` and `grep --all` for every recurring lemma; after drafting each hymn
`tr` (Griffith, Grassmann, Geldner, Elizarenkova, Renou; quoted only from its output). **Jamison not consulted** (not
reachable on this VM; the files' headers say so). The session operator hook was not run by this agent (it runs git, which
the coordinator's brief forbids; the coordinator's session had set the context).

### Decisions
- **F12 kept as pre-set, all 22 copies identical:** `גדולה היא שררת הָאֵלִים האחת.` (3.55.1–22d). *asuratvá* `שְׂרָרָה`
  (the abstract of *ásura*; never transliterated: `אסורות` would read "forbidden"); *ásura* keeps `אַסוּרָה` (3.56.8b
  `גיבורי האַסוּרָה`). `היא` is the copula of the nominal sentence. Deut 6:4 only in the apparatus (3.55.1d, 3.54.8c),
  [divergence], said in words: one lordship shared by many gods, not one god.
- **The Gāyatrī (3.62.10):** `את ההיא – של סַוִיטָר – הראויה־לבחירה,` / `יִפְעַת הָאֵל נשים נא (בתוכנו),` / `אשר את
  הגויותינו ידרבן.` – *dhīmahi* = √*dhā* root aorist optative middle 1 pl (Zurich): `נשים נא (בתוכנו)` (√*dhā* `שם`, one
  Hebrew per lemma; the middle "take to oneself, receive": Geldner "empfingen", Grassmann "erlangten", Griffith "attain");
  the later reading "meditate" (√*dhī*) is in the note, the intro and a footnote, with the plain statement that the line
  asks no more than to receive the radiance and to have thoughts impelled. *váreṇya* `הראוי־לבחירה` (Book 2; feminine here
  for `יִפְעָה`); *bhárgas* **`יִפְעָה`** (new: Grassmann "Glanz", MW "radiance, lustre"; `זוהר` is *tejas* / *várcas*,
  `זיו` *bhānú*, `נגה` *pā́jas*, `הדר` *dyumná*); *prá* √*cud* caus. `ידרבן` (Book 7 `דרבן`; Zurich: subjunctive); *yáḥ*
  (masc.) = Savitṛ, not the radiance (said in the note).
- **3.54.5a** copied from RV 10.129.6a character for character (`מי יודע בוודאות? מי יכריז כאן:`); 5b on its own words
  (`אֶל הָאֵלִים איזה שביל הולך יחד?`), no Gen 1 wording; the parallel given is Job 38:19 ("which is the way"), not Gen 1.
- **3.54.8c "the One":** `על הרוטט, על היציב – על הכל – אדון האחד,` (√*pat* 2 `היה אדון`, Book 7's `בהיותו אדון`; *éka*
  `אחד`); the note says the hymn does not name the One.
- **Mitra 3.59:** `מִיטְרָה` vocalized at every occurrence; 1a follows 7.36.2d (`… מִיטְרָה מיישר, כשהוא נאמר`): *yātayati*
  (caus. of √*yat*) `מיישר`, *yātayájjana* `מיישר־האנשים`; the common noun *mitrá* "ally, friend" `רֵעַ` (renderings §3.2)
  in 3.58.4d `כמו רֵעִים` and the compound *hitámitra* 3.55.21b `שקבע רֵעִים` (the Mitra regex does not fire on either).
  3.59.4cd copied from 3.1.21cd.
- **Repeated lines:** 3.54.11b = 3.56.5d in folded form, but 3.56.5d has the feminine plural *pátyamānāḥ* (the water
  women of 5c): `בהיותן אדונות` against `בהיותו אדון` – justified in the apparatus. 3.59.4d copies 3.1.21d (with `נהיה נא`;
  RV 10.14.6d's shorter Hebrew is an older difference). Also copied: 3.55.19a = RV 10.10.5b, 3.56.3d = RV 7.101.6a, 3.62.8c =
  3.52.3c, 3.62.18c = RV 7.66.19c.
- **Mood:** 3rd-person imperatives without `נא` (`ישמע`, `יובילו`), optative and precative with `נא` (`נדבר נא`, `אשיג נא`,
  `אַל יזניח נא` 3.54.21c precative); prohibitive *mā́* + injunctive `אַל` (3.55.2ab).
- **Causatives:** middle causatives of √*mad* / √*ran* as reflexive causatives (`מבסמים (את עצמם)` 3.54.2d, 12c;
  `מעליזים (את עצמם)` 3.57.2c); `הוֹשֵׁב`, `הַשְׁקֵה` (3.57.5d), `מיניקות` (3.55.12b *dhāpáyete*), `מגדיל` (3.62.15a),
  `מיישר` (3.59.1a); *patáyanti* (3.55.3a) is causative in form, intransitive in sense (`עפים`, noted).
- **New words (selection):** *kārín* `בעלי־הרינה` (3.54.14b; `זמר`, `מרנן`, `צהלה` taken); *śaśayá* `שופע`; *ápravīta*
  `שלא עוברו`; *dvimātár* / *trimātár* `בן־שתי־האמהות` / `בן־שלוש־האמהות`; *abandhaná* `שאינו קשור`; *ráṇya* `שמח`,
  *raṇyavā́c* `שמחי־הדיבור` (with *suráṇa*; `משמח` is *mandrá*'s); *palitá* `האפור`; *yamyà* `תאומים`; *tryávi*
  `בן־שנה־וחצי`; *sadhrīcīná* `מתכנס`; *vedyā́* `תכסיסים` (Grassmann "listige Anschläge"); *tripājasyá*
  `בעל־שלוש־הבטנים`, *tryudhán* `בעל־שלושה־עטינים`, *tryanīká* `בעל־שלוש־הפנים`; √*vic* `המבדיל` (KU 2.2a; `הבחין` is
  √*cit*'s); *dyotaní* `ההברקה`; *suvŕ̥t* `קלת־הגלגול`; *ávarti* `עוני`; *ádrijūta* `מורצת־באבנים`; *devatvá* `האֵלוּת`
  (vocalized; `אלוהות` is gated, renderings §10); *sukr̥tyā́* `עשיית־הטוב`; *hóman* `נסיכה` (`נסך` is *hótrā*'s);
  *bandhútā* `קרבה` (with *bándhu*); *syū́man* `תפר`; *śúcivrata* `צחי־התקנה`; *ánāmin* `שאינו מתכופף`.
- **Escapes:** `[היתר שם: יָמִי]` 3.54.3d (*yā́mi* "I beg"); `[היתר שם: בְּהָארַטִי]` 3.55.4c (*bhárati* "bears");
  `[היתר שם: בְּהַגָה]` 3.60.1d (*bhāgá* "share").

### Open decisions for the user
- 3.54.9d *vyùta* `הנפרדת` (Zurich √*u*; Geldner "abgesondert"); the stanza 9 is hard (the "kinship from the great father").
- 3.55.1b *akṣára* `הבלתי־כלה` – the later "syllable, the Word" (Geldner, Renou) only in the note.
- 3.55.2a *juhuranta*: Zurich √*hr̥̄* "be angry" (`זעף`), Grassmann / Geldner / Renou √*hvr̥* "go astray": `יתעו` (a split
  under one Zurich lemma; RV 7 has `תתעה` there too).
- 3.60.1b *védas* "knowledge" (Geldner) `בידע` against the corpus's `רכוש` for the same Zurich lemma *védas* 2.
- 3.62.5c *cake*: Zurich 1st person `אני חושק`, Geldner 3rd ("Er liebt"). 3.62.17c *drā́ghiṣṭhābhiḥ* `בארוכות־ביותר (?)`.
- 3.56.8a *dūṇáśa* `שקשה להשמידם` (Book 7) against Geldner "schwer erreichbar".

### Progress log
- Drafted hymn by hymn with the part-5/6 scratch generator (copied to `t7/`; a compact viewer of each pāda's Zurich forms
  with the corpus's Hebrew per lemma); each hymn saved, `fill`-ed and `verify`-ed as soon as drafted; `tr` read after
  forming my reading of each hymn.
- **Pass (a) fidelity:** the coverage script (line words ↔ פירוק renderings): 10 fixes – words added outside `( )` (3.58.2b
  `(אל)`, 3.62.1c `(הוא)`, 3.54.17b `ש(אתם)`), a doubled relative (3.60.2abc `ביכולות שבהן`, not `שביכולות, שבהן`), tokens
  aligned (3.56.2b, 3.58.1c, 3.60.7c, 3.61.2c, 3.62.16ab); every *ná*, mood and tense re-read.
- **Pass (b) consistency:** a fresh `lexmap` and the part-6 reverse script over my labels: *uttamá* back to `הגבוה ביותר`,
  *úpara* `תחתונות` (3.56); *kārín* moved off `הצוהלים` (= *āṅgūṣá* `צהלה`, 3.58.5b); the always-vocalized `אֵל` / `אֵלִים` /
  `אֵלֶּה` / `אֶל` / `אַל` set in ≈ 30 lines (verifier traps).
- **Pass (c) Hebrew:** the generated `translation-RV3.54 … 62.rtl.md` read.
- Intros and "ההקשר": every quotation checked by script against the lines (one misquote fixed, 3.57 `המתוקה` → `אשר
  מתוקה`; glosses put in single quotes so they are not read as quotations).
- §7.4 words, Gen 1 wording and biblical idiom grepped in lines, notes and intros: none.
- `build RV3.54-62`; `verify RV3.54-62 --strict` and `verify RV3 --strict`: no problems; `check_bible_quotes.py`: 0.

### The text on its own terms
- **A question no one answers** (3.54.5): "Who knows truly … which path goes to the gods?" – only the gods' lowest seats are
  seen; the rest are "in the far, secret ordinances".
- **The One over all** (3.54.8): Heaven and Earth carry the gods and do not sway, but "the One" is lord over what moves and
  what stands, walks and flies – unnamed.
- **Kinship with the father** (3.54.9): the poet "remembers" "our kinship from the great father, the begetter".
- **One lordship of many gods** (3.55): the refrain makes *asuratvá* – the power of an *ásura*, a lord – single and shared;
  each stanza shows it in a riddle of nature.
- **Virgin birth of fire** (3.55.4–7): the plants "pregnant, give birth – unimpregnated"; the fire is "the calf with two
  mothers", "unbound".
- **Night and Dawn as two footprints** (3.55.11, 15): "the dark and the reddish – two sisters"; "one secret, the other
  manifest"; one path, two directions.
- **The world in threes** (3.56): three earths, three seats, the bull with three bellies, udders, faces; Savitṛ "three
  times a day".
- **Thought as a cow** (3.57.1): the poet's thought is a cow "without a herdsman" that the discerning one found.
- **Mitra the contract** (3.59.1): "Mitra, when he is spoken, aligns the people" – the god is the word for "alliance".
- **Craftsmen become gods** (3.60): the Ṛbhus won divinity by their work – the cups, the cow from the hide, Indra's horses.
- **Dawn old and young** (3.61.1, 4): "ancient, goddess, young"; "like a woman undoing a seam".
- **Receiving the god's radiance** (3.62.10): the worshippers ask to "set in themselves" Savitṛ's radiance, so that he
  impels their thoughts – the line later recited at every dawn.

### Key parallels
- 3.55.1d (and 3.54.8c) – [divergence] Deut 6:4 `שְׁמַע יִשְׂרָאֵל יְהוָה אֱלֹהֵינוּ יְהוָה אֶחָד`: "one" at the centre of a
  declaration about the divine; here one lordship shared by many gods.
- 3.54.5a – [equivalent] Job 38:19 `אֵי-זֶה הַדֶּרֶךְ יִשְׁכָּן-אוֹר`: the way to a place no human sees; with RV 10.129.6 in
  this corpus (the same pāda).
- 3.62.10b – [divergence] Num 6:25 `יָאֵר יְהוָה פָּנָיו אֵלֶיךָ`: the god's light reaching the worshipper; here the
  worshippers take the radiance into themselves.
- Every parallel is a shared motif of cultures that never met (said in each bullet).

### Proposals for the shared renderings
- **F12 unchanged:** `גדולה היא שררת הָאֵלִים האחת.` (22 identical copies).
- **The Gāyatrī** (for §5.7's row): `את ההיא – של סַוִיטָר – הראויה־לבחירה,` / `יִפְעַת הָאֵל נשים נא (בתוכנו),` / `אשר את
  הגויותינו ידרבן.`; *bhárgas* `יִפְעָה` (new recurring word: elsewhere in the RV also of Agni, per Grassmann).
- **New names (files only; no §3.1 row needed):** Jahnu `גַ'הְנוּ` (3.58.6b, *jahnā́vī* "the Jahnu clan" `ב(שבט) גַ'הְנוּ`);
  Vāja `וָאגַ'ה` (note to 3.60.5a, the youngest Ṛbhu; *vā́javant* keeps `בעל־הפרס`); Āyu `אָיוּ` (*āyú* as the ancestor's
  people: 3.59.9a `בני־אָיוּ`, 3.60.7c `לאָיוּ`, as 2.2.8d).
- **New words:** *kārín* `בעלי־הרינה`, *devatvá* `האֵלוּת`, *ráṇya* `שמח`, *śaśayá* `שופע`, *vedyā́* `תכסיס`, √*vic*
  `הבדיל`, *hóman* `נסיכה`, *syū́man* `תפר`.
- **For the harmonization:** *sajātyà* `קרבת־הלידה` (3.54.16b, beside *bandhupŕ̥ch* `שואלי־הקרבה`) against 2.1.5b `הקרבה`;
  *pratīcī́na* `פונה` (3.55.8b) against RV 10.18.14a `הבא`; *padá* `עקבות` (3.55.1b, 2b, 15a, with §5.7's `בעקבות הָרְוָיָה`)
  against `מדרך` (3.54.7b); *rocaná* as an adjective `הזוהרת` (3.61.5d) against the noun `אזור־האור`; *védas* 2 (above).

### Lessons for the guidelines
- **A verifier trap list is the cheapest vocalization pass**: the `deva` trap flagged every unvocalized `אל` in a line that
  has a god in it; vocalizing all prepositions and prohibitives (`אֶל`, `אַל`) in such hymns at drafting time saves a pass.
- **Write glosses in an intro in single quotes**: the quotation checker reads every `"…"` as a quotation of the lines.

### Review (reviewer 7)
Independent fidelity review of all 413 pādas (2026-12-18; Jamison not consulted, since it cannot be reached on this VM; `tr` and `gra` / `mw` were the check).
Every `>` line was read beside its Zurich forms and tags, Geldner / Renou, and the per-word Hebrew and meaning gloss of its
פירוק (viewer script). A coverage script checked that every line word occurs in its פירוק renderings. `lexmap` was run over the
whole corpus, and every part-7 lemma marked "more than one Hebrew" was screened against Books 7 / 2 / parts 1–6. The flags were
inflection, preverb senses (*prá* √*brū* `מכריז`, *ádhi* √*i* `זכר`, *áva* √*ci* `פירק`, *pári* √*vr̥j* `עקף`), folded
homonyms (√*dhā* 1 / 2, √*su* / √*sū*, √*viś* / √*viṣ*, *védya* / *vedyā́*, Book 7's name Śayu / *śayú*), or splits already
recorded. Those include *mitrá* `רֵעַ`, *padá*, *pratīcī́na*, *rocaná*, *védas*, and √*piś* `עיצב` "fashion the cups" against Book 7's
`קישט` "adorn". Four further checks were made:
- **F12:** 22 identical copies.
- **Repeated lines:** 3.54.5a = 10.129.6a (identical); verify's two part-7 differences (3.56.5d fem. pl., 3.59.4d / 10.14.6d)
  are justified in the apparatus.
- **Mitra:** vocalized everywhere; the other names are vocalized at first occurrence.
- **Echo control:** §7.4 words, the root ברא, Gen 1 / Deut 6:4 wording and biblical idiom were grepped in lines, notes and
  intros; none occur in a line.

**The Gāyatrī (3.62.10):** *dhīmahi* = √*dhā* root aorist optative middle 1 pl (Zurich) → `נשים נא (בתוכנו)` is correct. `הגויותינו`
is the corpus's plural of *dhī́* (`הגויות`, Books 7 / 2 / 3.3.8b) with the suffix. *pracodáyāt* (subjunctive) → `ידרבן` is correct.
The tr quotations (Geldner, Grassmann, Griffith, Elizarenkova) and Grassmann's *bhárgas* "Glanz" (also of Agni) are verified. Three
places were trimmed to what the line says: the note ("the line fits the dawn tradition: it addresses the dawn god"), the הקבלה
and the context paragraph ("so that he moves their thoughts", a purpose clause the relative *yáḥ … pracodáyāt* does not have), and
the intro ("Savitṛ, the dawn god").

**Fixes:** 3 lines, 42 glosses and 13 note / intro / context passages. After the fixes: `build RV3.54-62`; `verify RV3.54-62 --strict` and
`verify RV3 --strict` report no problems (the known differences are justified); `check_bible_quotes.py` reports 0.

| Label | Before | After | Why |
|---|---|---|---|
| 3.54.7d | `אז אומרות שמות זוגות.` | `אז אומרות (לעצמן) שמות זוגות.` | *bruvāte* is middle: "call themselves, are called" (Geldner, Renou); note added |
| 3.54.5d, 3.55.20b | `(אלה)`, `אלה` | `(אֵלֶּה)`, `אֵלֶּה` | the pronoun reads as "goddess" in a hymn to the gods (§7.3 trap; the part vocalizes it elsewhere) |
| 3.54.8c, 11b, 15a; 3.56.3c, 5d (gloss) | √*pat* "לעוף" | "להיות אדון" | √*pat* 2 (`אדון`); only 3.55.3a *patayanti* is √*pat* 1 |
| 3.54.21d, 3.57.2d, 3.59.2d (gloss) | √*aś* "להיות" | "להשיג" | √*aś* "reach" (`אשיג`, `משיגה`), not √*as* |
| 3.54.3d, 3.62.11c (gloss) | √*yā* "אשר" | "להתחנן" | √*yā* 2 "beg" |
| 3.59.1d, 5d (gloss) | √*hu* "לקרוא" | "לנסוך" | √*hu* "pour" (`נסכו`), not √*hū* |
| 3.55.10a (gloss) | *pāti* √*pā* "לשתות" | "לשמור" | √*pā* 1 "protect" (`שומר`) |
| 3.55.1a, 12b; 3.57.3c; 3.62.5c; 3.61.4a (gloss) | √*vas* "לחפוץ"; √*dhā* "לשים"; √*vāś* "לחפוץ"; √*kā* "מה"; √*ci* "לתבוע" | "להאיר, להפציע"; "לינוק; גורם: להיניק"; "לגעות"; "לחשוק"; "לאסוף; עם áva: לפרק" | the lemma's real meaning, matching the line (`הפציעו`, `מיניקות`, `גועות`, `חושק`, `המפרקת`) |
| 3.56.2a, 5c; 3.55.6a; 3.58.2c; 3.60.2a, 3b (gloss) | *ṣáṣ* "ישן"; *bhārá* "פשיטה"; *ápya* "ידידות"; *śayú* "שייו"; *paṇí* "יד"; √*piś* "למעוך"; *apás* "מפעל" | "שש"; "משא"; "מימי"; "שוכב"; "פַּנִי, קמצן"; "לעצב, לקשט"; "עושה, פעלתן" | wrong dictionary sense (homonym or mis-fill); the lines were already right |
| 3.54.9d (gloss) | √*u* "–" | "לארוג (?); עם ví: נפרד (גלדנר), מיושר (MW)" | empty gloss; MW cites this verse ("levelled, as a road") |
| 3.54.11b; 3.56.5d, 6a, 6b, 7a, 8d (gloss) | *dyú* "שמים" | "שמים; יום" | the gloss fits the Hebrew `ביום`, `יום יום` |
| 3.54.9a, 21c; 3.55.2a, 13b; 3.57.2d; 3.58.4d; 3.59.1a; 3.60.1b; 3.62.1c, 3d (gloss) | *ádhi* √*i* "ללכת"; *mr̥dhyāḥ* "אאוריסט"; √*hr̥̄* "זעף"; *bhū́* "היה"; *vásavaḥ* "טוּב"; *mitrā́saḥ* "מיטרה"; *yātayati* "להיאבק"; *védas* "רכוש"; *yáśas* "נכבד"; *hótrā* "כהונת הקריאה" | "; עם ádhi: לזכור"; "פרקטיב אאוריסט"; "לזעוף (Zurich); כאן כ־√hvr̥: לתעות"; "ישות, עולם"; "; ברבים: הוַסוּ"; "רע, בעל ברית"; "; גורם: ליישר"; "ידע (כאן); רכוש"; "כבוד; נכבד"; "נסך; כהונת הקריאה" | the gloss fits the line's Hebrew and mood |
| 3.54.5a (note) | "שם השאלה היא "מאין נולדה" הבריאה" | "… "מאין נולדה, מאין – ההשלחה הזאת?" (10.129.6b)" | the corpus's own Hebrew of 10.129.6b; no ברא wording in the apparatus |
| 3.54.8c (note) | "הוא העיקרון השולט על כל הקיים" | "הוא "אדון" על כל הקיים, והמזמור אינו אומר מהו" | "principle" is more than the line says |
| 3.54 intro | "אותה שאלה, באותן מילים, שואל המזמור על הראשית" | only the first pāda is identical; there the question is 'whence was it born', here the path to the gods | 5b differs from 10.129.6b |
| 3.55 context | "פעולה אחת של האלים" | "את השררה האחת של האלים" | the refrain speaks of one lordship, not one act |
| 3.56 intro | "שלוש הגדולות עמדו למטה" | "… עמדו תחתונות" | misquote of 2c |
| 3.59 intro, context | "כשקוראים בשמו, כשכורתים ברית, האנשים מתיישבים זה עם זה" | "כשנאמר השם, כלומר ההסכם, הוא מיישר את האנשים זה עם זה" | follows the line (`מיישר`), without the idiom `כרת ברית` |
| 3.61.7d (note) | – | the subject of `חילקה` is *māyā́* (Griffith, Grassmann); Geldner / Renou / Elizarenkova read "he" (the bull) | the feminine verb needed its reason |
| 3.62.10b (note, הקבלה), context, intro | "אל השחר"; "כדי שיניע את מחשבותיהם" | `סַוִיטָר, "המאיץ"`; `אשר "ידרבן" את מחשבותיהם` | Savitṛ is not Dawn; the line has a relative clause, not a purpose clause |

**Rulings left for the coordinator:**
- *prá* √*brū* `מכריז` (3.54.10a) shares `הכריז` with *prá* √*vac* (5a, the 10.129.6a copy). Kept as a preverb sense, though √*brū* is `אמר`.
- 3.54.22a *svádasva* (middle) `הַטְעֵם` follows 3.14.7d. Geldner "laß dir schmecken" would rather be "התענג על הטעם"; left
  for the harmonization of √*svad* (`טעם` / `הטעים`).
- 3.55 context and intro name Agni as "the common king" of 4a (Geldner, Renou); the line does not name him. Kept as the
  standard reading.
- 3.61.7a *uṣásām iṣaṇyán* `את השחרים מגייס`: Geldner reads "longing for the dawns", Grassmann "urging". √*iṣaṇy* `גייס`
  (3.50.3d) is kept.
- The open decisions of translator 7 (3.54.9d, 3.55.1b, 2a, 3.60.1b, 3.62.5c, 17c, 3.56.8a) stand: each reading was checked
  against `tr` and the dictionaries and is defensible.

## Consistency pass (Book 3; Round 9 run 1)
One Hebrew per lemma across Book 3 and against Books 7 and 2 (★). Method: `lexmap` over the corpus, then a scratch
script over the פירוק bullets of every `annotated-RV3.*`, `RV2.*` and `RV7.*` file, each segment tied to its Zurich lemma
with the homonym number (so √*hā* 1 / 2, √*iṣ* 1 / 2, √*vr̥* 1 / 2, √*i* 1 / 2 stay apart), the Hebrew reduced to stems
(prefixes, number, gender, suffixes folded); every Book-3 lemma whose stems split inside the book or against Books 7 / 2
was checked against its lines (318 candidates in a loose pass, 133 in a strict one – most of them inflection, particles,
preverb senses and homographs). Before each new Hebrew word: `lexmap` / `grep --all` for another lemma using it.
**48 `>` lines changed, all in Book 3** (none in Books 7 / 2), each with its פירוק and the notes that quote it, plus the
intros of 3.9, 3.12, 3.25, 3.42, 3.44, 3.51, 3.53 and the "ההקשר" heads of 3.40, 3.42, 3.44, 3.51, 3.53 (and 3.53's
section heading); no changed line is a repeated line (F12–F14 and the `data` repeats untouched). `build RV3`;
`verify RV3 --strict`: 0 problems (the 5 known repeated-line differences, none touched); `check_bible_quotes.py`: 0.

| Lemma | Before | After | Lines | Why |
|---|---|---|---|---|
| 3rd-person imperative | `יגדל נא`, `יתפתלו נא`, `ירצו נא לשים`, `ירדפו נא`, `יעזרו נא`, `יעשו נא`, `יגדילו נא`, `יושיט נא`, `ירוצו נא`, `יעלוז נא`, `ישיג נא` | the same without `נא` | 3.1.2a, 3.6.2d, 3.8.6d, 7c, 8c, 8d, 10d, 3.10.6a, 3.13.4b, 3.14.3a, 3.42.8c, 3.51.12a | Books 7 / 2 together: about 195 3rd-person imperatives without `נא`, 43 with (Book 7 183 : 17); optatives and precatives take `נא` (Book 7 11 : 3). Book 3 had 48 : 14. Kept with `נא`: 3.4.8d, 3.4.11d (copies of 7.2.8d, 11d). Kept without: F14's *syā́t* `יהי` (the formula; `יהי` is itself a jussive) and 3.33.11a *saṃtáreyuḥ* (a `כאשר` clause) |
| √*kā* | `חשק`, `חושק` | `השתוקק`, `משתוקק` (with ל־) | 3.3.3d, 10a, 3.5.2c, 3.9.2a, 3.62.5c | Book 7 7.27.1c, 2.31.7c (Book 2's pass); `חשק` is *kā́ma*'s |
| √*hary* (Zurich √*hr̥* 2) | `השתוקק`, `משתוקק` | `הִתְאַוֵּה`, `מתאווה` | 3.40.2b, 3.44.2a, 2b, 5a | `השתוקק` is √*kā*'s (above); the verb `התאווה` is used by no other lemma (the noun `תאוות־` of the *-yā́* instrumentals is another form). 3.6.4b *háryamāṇa* keeps `רצוי` (passive, = *haryatá* `רצוי`) |
| *saṃdŕ̥ś* "appearance" | `במראות` | `להופעות` | 3.5.2c | Book 7 7.88.2a, 2.1.12b `הופעה` (Book 2's pass); "seeing" stays `ראייה` (3.38.1d `לראייה`, 2.13.5a) |
| √*iṣ* 1 (*iṣitá*, *índreṣita*) | `משוגר`, `משוגרים`, `משוגרות` | `מוזעק`, `מוזעקים`, `מוזעקות` | 3.3.2d, 3.4.3d, 3.12.1c, 3.32.4c, 16c, 3.33.2a, 11b, 3.42.3b, 3.60.5c, 3.62.12c | Book 7 (7.33.13a, 7.39.1d, 7.43.1b, 7.73.3c, 7.87.3d), 2.38.5d; `שגר` is √*hi*'s in all three books (3.31.16d, 3.46.5c, 3.53.24c) |
| √*jñā* | `יודעים`, `ביודעך`, `יודעות`, `יודעת` | `מכירים`, `בהכירך`, `מכירות`, `מכירה` | 3.7.5a, 3.29.10c, 3.31.4c, 6d | Book 3's own ten `הכיר` and Book 7 (7.44.4b, 7.54.1a); `ידע` is √*vid*'s |
| √*hā* 2 "leave" | `יעזוב`, `תעזוב` | `ינטוש`, `תנטוש` | 3.53.20b, 21d | Book 7 (7.5.3b, 7.18.15d, 7.68.7b), 2.24.7d, 2.38.6c (Book 2's pass). 3.53.19d *áva jīhipaḥ* (causative "make us be left behind") keeps `תשאיר` |
| *yā́ma* | `מסע` | `נסיעה` | 3.53.19d | Book 7 `בנסיעה`, `נסיעתכם` |
| √*inv* (Zurich √*i* 2) | `מזרזים` | `מקדמים` | 3.4.5b | Book 7 7.84.2a, 2.5.2d `קידם`; the other √*i* 2 lines (3.3.2a, 6c *īyate* "goes") are √*ī* and keep `הולך` |
| √*yat* "vie" | `משתדלים` | `נאבקים` | 3.58.8b | Book 7 7.76.5b, 7.93.5b, 3.16.4c; `השתדל` is √*śak*'s (the note's "Book 2" precedent does not exist) |
| √*vr̥* 1 "cover" | `עטוף` | `מכוסה` | 3.3.5c | Book 7 7.27.2d, Book 2 (2.11.5b, 2.14.2a), RV 10.16.7b; `עטף` is √*vyā*'s. The פירוק's gloss "לבחור" (√*vr̥* 2) corrected to "לכסות" |
| *tán* (*tánā*) | `ברצף` | `בהמשך` | 3.25.1b, 3.27.9c | 2.2.1b, 7.104.10d |
| *udvát* | `אל המעלות` | `אל הגבהים` | 3.2.10c | Book 7 7.50.4a (*nivát* `שקעים` already shared) |
| *ásta* | `(היא) הבית`, `הביתה` | `(היא) המשכן`, `אל המשכן` | 3.53.4a, 6a | Book 7 (7.1.2a, 7.37.4b, 6c). `בית` is *dáma*'s and *gr̥há*'s; `משכן` also *sadhástha*'s – Book 7's collision, followed |
| √*yā* "come" | `אתם הולכים` | `אתם באים` | 3.60.4a | to the pressed soma, i.e. toward the sacrifice: the `בא` / `הלך` rule below |
| *nítya* | `משלך` | `קבועה` | 3.15.2c | Books 7 / 2 (7.88.6a, 2.2.11d – the same collocation *nítye toké* `בעולל קבוע`, 2.27.12b) and Book 3 (3.25.5b, 3.53.24c) |

**Splits kept (by the source's sense or lemma), with the reason:**
- *jániman* "birth" `לידה` (3.1.4d, 20a) / "generations" `דורות` (3.4.10d, 3.31.8b, 3.38.2a, 8d, 3.54.8a; Books 7 / 2): two
  senses of one stem (Grassmann "Geburt; Geschlecht"); 3.1.4d "at his birth", 3.1.20a "your ancient births" (Geldner).
- √*yā* `בא` / `הלך`: one rule, by direction, as Book 7 does (7.9.5a, 7.74.6a, 7.83.1b, 7.95.1c, 7.98.1d `הלך`): toward
  the speaker or the sacrifice (often with *ā́*) `בא`, away or along a road `הלך` (3.33.2b, 6d, 12d, 3.53.5a, 6a
  *prá yāhi*, 3.61.4b); Book 3's lines fit it but 3.60.4a, changed (table). Book 2's `נוסע` (5×) is for the lead.
- ví √*muc* "unyoke" `התיר` (3.32.1d, 3.35.3c, 3.41.8a, 3.43.1c; Book 2's noun *vimócana* `התרה`) / √*muc* "release"
  `שחרר` (3.31.8d, 3.33.13b, 3.53.11b; Books 7 / 2): the preverb's sense. `התיר` is also √*sā*'s ("untie", Books 7 / 2) –
  one sense, "loosen the knot / the harness"; for the lead.
- *kukṣí* `לחיים` (3.36.8a, 3.51.12a; 2.11.11c): kept with Book 2 – Jamison reads the dual as "cheeks" (X.28.2), and
  `כרס` (AB 7's *udara*) and `בטן` (*jaṭhára*) are taken; Grassmann's "Bauch" and Geldner's "Seiten" are in the notes.
- *pakvá* `אפוי` "cooked" (3.30.14b = 2.40.2c, the cooked milk in the raw cow) / `בשל` "ripe" (3.45.4c, the fruit).
- *padá* `עקבות` "footprint, track" (3.5.5a, 6c, 3.7.7b, 3.23.4b, 3.29.4a, 3.55.1b, 15a; §5.7's `בעקבות הָרְוָיָה`) /
  `מדרך` "step, standing place" (3.54.7b; 7.41.6b, 2.35.14a).
- √*śās* `מורה` "instruct" (3.31.1a, Geldner "zurechtweisend") / `כוון` "direct" (3.1.2c; Books 7 / 2): sense, as Book 2
  kept `ייסר`; `מכוון` in 3.31.1a would also clash with √*r̥j* `מכוון` two pādas later (3.31.1c).
- *sápti* `רתום` (3.22.1c *átyaṃ ná sáptim*): the pāda names both horse words, and *átya* has `סוס־מרוץ`.
- *ádri* "pressing stone" `אבן` / "the rock" of Vala `סלע` (3.31.6a, 7b, 3.32.16b); *ágra* "tip" `קצה` / *ágre* `בתחילה`;
  *avamá* "nearest" (3.30.16a); *úttara* "later" (3.33.8b); *rocaná* adj. `הזוהרת` (3.61.5d) / noun `אזור־האור`;
  *vivásvatī* "the shining one" (3.30.13b) / the name Vivasvant; *śayú* "lying" (3.55.6a) / the name Śayu (7.68.8b);
  *yogyā́* "harness" `רתמה` (3.6.6a) / "undertaking" `מפעל` (7.70.4b); √*piś* `עיצב` "fashion" (3.60.2a); √*yu* 2
  "separate" `מופרד` (3.54.7a, 3.55.4b, 3.57.1b; = 7.104.15c) / "keep away" `הסיר`; *ríp* "earth" / "deceit"; *védas*
  1 / 2; *aktú*; √*r̥c* `הבהקת` (3.44.2a, the *arcáya-* stem); √*tij* desid. "endure"; preverb senses (*sám* √*r̥*
  `חיבר`, *prá* √*brū* `הכריז`, √*vid* 2 `הסכים`).
- √*as* 2 "throw" `השליך` (3.24.1b, 3.30.17d, 3.53.22d): one Hebrew in Book 3; Books 7 / 2 are split themselves (7.104.25c
  `הטילו`, 2.24.8c `יורה`), and `השליך` is also Book 7's √*vyadh* – for the lead.
- √*vañc* `התפתל` (3.6.1a, 2d, 3.39.1a) / 7.21.3c `סטו`: Book 3's three lines kept (Grassmann "sich krümmen, wanken");
  proposed below.
- *agrū́* `רווקה` (3.29.13c; Grassmann "unvermählt") / 7.2.5d `כצעירות`: Book 3 kept (*yuvatí* has `צעירה`); proposed
  below.
- *vástra* `בגד` (3.39.2c) / 2.14.3d `בשמיכות` (horse blankets in a simile): proposed below.
- Kept collisions left by the parts: *sunīthá* / *supráṇīti* `טוב־ההנהגה`; √*vyac* / pári √*vr̥* `הקיף`; *vrā́ta* `חבורה` /
  RV 10.34.8a `להקה`; √*svad* `הטעם` (3.14.7d, 3.54.22a) / `טעם`; *vándana*, *dhā́yu*, *sajātyà*, *pratīcī́na* (one line
  each, no Book 7 / 2 lemma to follow).

**For the lead (Book 7 / 2 lines not touched):**
- √*yā* 2 "implore": 7.25.5b `מבקשים`, 7.29.1d `כשמבקשים ממך`, 7.32.5a `מתבקש`, 7.91.2c `המבקש`, 7.94.9b `אנו מבקשים`,
  7.95.4c `מבוקשת` → `מתחננים` … (Book 7's own majority, Book 2, Book 3's eleven; `ביקש` is √*iṣ* 2's).
- √*jñā*: 2.3.10c `היודע (את הדרך)` → `המכיר (את הדרך)`; 2.10.6a `ידע נא` → `יכיר נא`.
- *padá*: 2.10.1b *iḷás padé* `במדרך הרוויה` → `בעקבות הרוויה` (§5.7 and 3.23.4b, 3.29.4a).
- √*vr̥* 1 "hold back": 7.32.16d `עוצרים` → `חוסמים`.
- *agrū́*: 7.2.5d `כצעירות` → `כרווקות`; √*vañc*: 7.21.3c `סטו` → `התפתלו`; *vástra*: 2.14.3d `בשמיכות` → `בבגדים`.
- 3rd-person imperatives: Book 2's 26 with `נא` (e.g. 2.3.9c `יתיר נא`, 2.3.10c `ינהיג נא`, 2.34.12b `ישגרו נא`) and Book
  7's 15 outside the Āprī copies, against about 195 without – a rule for the renderings (§8) would close it.
- √*yā* "go": Book 2's `נוסע` (2.1.6c, 2.27.12c, 2.38.3a, 2.39.3d, 2.41.7b) against the `בא` / `הלך` rule above.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (RV3.1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 23c | syā́n naḥ sūnús tánayo vijā́vā- | יהי לנו בן, תולדה, מגופנו; | `בִּנְךָ הַיֹּצֵא מֵחֲלָצֶיךָ` (מלכים א ח:יט) | equivalent | הבן "היוצא מן הגוף" כנושא ההבטחה: מוטיב משותף לתרבויות שלא נפגשו מעולם; בשתיהן הבקשה היא לבן מן הגוף עצמו, לא לבן מאומץ. |

### Parallels index (RV3.2)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.3)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.4)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.5)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.6)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.7)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.8)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 11a | vánaspate śatávalśo ví roha | אדון־היער, בעל־מאה־ענפים, עלה לרווחה! | `אִם-יִכָּרֵת וְעוֹד יַחֲלִיף` (איוב יד:ז) | divergence | העץ הכרות שחוזר ומצמיח: מוטיב משותף לתרבויות שלא נפגשו מעולם. באיוב זו תקווה שיש לעץ ואין לאדם; כאן המשורר מבקש שהעמוד הכרות יצמח "בעל־מאה־ענפים", ושהוא ובני ביתו יצמחו "בעלי־אלף־ענפים" – הצמיחה של העץ נעשית ברכה לזובח. |

### Parallels index (RV3.9)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.10)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.11)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.12)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.13)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.14)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5b | uttānáhastā námasopasádya | פשוטי־הידיים, בקידה, בשבתנו קרוב; | `וַיִּפְרֹשׂ כַּפָּיו הַשָּׁמָיִם` (מלכים א ח:כב) | equivalent | הידיים הפשוטות בתפילה ובהגשה: תנועה משותפת לתרבויות שלא נפגשו מעולם; כאן הכפות פשוטות אל האש, והן גם מגישות את המנחה. |

### Parallels index (RV3.15)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1c | suśármaṇo br̥hatáḥ śármaṇi syām | במחסה של טוב־המחסה, הרם, אהיה נא, | `לֹא-תִירָא מִפַּחַד לָיְלָה` (תהלים צא:ה); `מִדֶּבֶר בָּאֹפֶל יַהֲלֹךְ` (תהלים צא:ו); `מַחְסִי וּמְצוּדָתִי` (תהלים צא:ב) | equivalent | האל כמחסה מפני המחלות והשדים של הלילה: מוטיב משותף לתרבויות שלא נפגשו מעולם. *śárman* הוא `מחסה` בכל הספרים (renderings §5.5), ולכן המלה העברית פוגשת כאן את מלת המזמור; אבל המגן כאן הוא האש הבוערת בלילה עצמה, הדוחה את הרַקְשָׁס (1b) וזורחת "בשחורות" (3b). |

### Parallels index (RV3.16)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.17)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.18)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.19)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.20)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.21)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.22)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.23)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.24)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.25)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.26)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.27)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.28)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.29)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2a | aráṇyor níhito jātávedāḥ- | בשני עצי־השפשוף מושם יוֹדֵעַ־הַנּוֹלָדִים, | `כַּעֲצָמִים בְּבֶטֶן הַמְּלֵאָה` (קהלת יא:ה) | equivalent | העובר הנסתר בבטן ההרה כדימוי לדבר שאין רואים איך הוא נוצר; כאן האש החבויה בעצים, שם "דרך הרוח" ומעשה האל. מוטיב משותף לתרבויות שלא נפגשו: בהודו העובר הוא האש עצמה, וגם "הרוח" באה בבית 11 של המזמור ("שילוח הרוח"). |
| 4b | nā́bhā pr̥thivyā́ ádhi | בטבור – על פני הארץ – | `יֹשְׁבֵי עַל טַבּוּר הָאָרֶץ` (יחזקאל לח:יב); `מֵעִם טַבּוּר הָאָרֶץ` (שופטים ט:לז) | equivalent | וכן  – "טבור הארץ" כמקום מרכזי וגבוה; כאן טבור הארץ הוא מקום האש של הזבח. מוטיב משותף לתרבויות שלא נפגשו (הצירוף גם ביוונית, ὀμφαλός של דלפי). |
| 14c | ná ní miṣati suráṇo divé-dive | אינו מעפעף, השמח־היטב, יום יום, | `הִנֵּה לֹא-יָנוּם וְלֹא יִישָׁן שׁוֹמֵר יִשְׂרָאֵל` (תהלים קכא:ד) | equivalent | האל שאינו ישן ואינו עוצם עין; כאן האש הנצחית של הבית, "יום יום". מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV3.30)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5d | yát saṃgr̥bhṇā́ maghavan kāśír ít te | כאשר תתפוס (אותן) יחד, בעל־השפע – רק אגרוף (הן) לך. | `מִי מָדַד בְּשָׁעֳלוֹ מַיִם וְשָׁמַיִם בַּזֶּרֶת תִּכֵּן` (ישעיהו מ:יב) | equivalent | העולם כולו נכנס בכף ידו של האל: מוטיב משותף לתרבויות שלא נפגשו מעולם. כאן שמים וארץ הם "רק אגרוף" לאִינְדְּרָה, הסוגר עליהם את ידו; בישעיהו האל מודד את המים בשעלו ואת השמים בזרת – הדגש על המידה ועל הבריאה, לא על האחיזה. |
| 12a | díśaḥ sū́ryo ná mināti prádiṣṭāḥ- | את הכיוונים השמש לא מפר – אשר הוקצו (לו) – | `שֶׁמֶשׁ יָדַע מְבוֹאוֹ` (תהלים קד:יט) | equivalent | השמש הנע בדרך שנקבעה לו: מוטיב משותף לתרבויות שלא נפגשו. כאן הכיוונים "הוקצו" לשמש בידי אִינְדְּרָה, ו"זה – שלו" (12d); בתהלים השמש הוא חלק ממעשי הבריאה. |
| 14b | āmā́ pakváṃ carati bíbhratī gaúḥ | הלא־אפויה את האפוי נודדת נושאת – הפרה; | `מֵהָאֹכֵל יָצָא מַאֲכָל וּמֵעַז יָצָא מָתוֹק` (שופטים יד:יד) | equivalent | חידה הבנויה על היפוך (הנא מוציא את המבושל; האוכל מוציא מאכל), ושניהם על מתיקות שמקורה בבעל חיים: צורה משותפת של חידה בתרבויות שלא נפגשו. כאן החידה היא מעשה האל (13d), שם חידת גיבור. |

### Parallels index (RV3.31)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.32)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 7d | ná ródasī mahimā́nam mamā́te | לא – שתי המחצות – את הגדולה מדדו (עד תום). | `הִנֵּה הַשָּׁמַיִם וּשְׁמֵי הַשָּׁמַיִם לֹא יְכַלְכְּלוּךָ` (מלכים א ח:כז) | equivalent | העולם קטן מלהכיל את האל: מוטיב משותף לתרבויות שלא נפגשו. כאן השמים והארץ מנסים "למדוד" את גדולת אִינְדְּרָה ואינם מצליחים; שם המקדש והשמים אינם יכולים להכיל את האל. השוו 3.32.11cd: אִינְדְּרָה מכסה את הארץ בירך אחת. |
| 11a | áhann áhim pariśáyānam árṇaḥ- | הרגת את הנחש, השוכב סביב המשבר, | `אַתָּה פוֹרַרְתָּ בְעָזְּךָ יָם` (תהלים עד:יג); `לִוְיָתָן נָחָשׁ בָּרִחַ` (ישעיהו כז:א) | equivalent | האל הורג נחש או תנין הקשור במים: מוטיב משותף לתרבויות שלא נפגשו, הקרוב גם לבעל וים באוגרית ולמרדוך ותיאמת (השוו תיק היום החמישי, `../../מיתוסים-אוגריתיים/3-תיק-היום-החמישי/`). |
| 11a | áhann áhim pariśáyānam árṇaḥ- | הרגת את הנחש, השוכב סביב המשבר, | `אַתָּה פוֹרַרְתָּ בְעָזְּךָ יָם` (תהלים עד:יג); `לִוְיָתָן נָחָשׁ בָּרִחַ` (ישעיהו כז:א) | divergence | כאן הנחש "שוכב סביב" המים וכולא אותם, והריגתו משחררת אותם לזרום (6ab); בתהלים ובישעיהו המים והתנין הם האויב עצמו. |

### Parallels index (RV3.33)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 6a | índro asmā́m̐ aradad vájrabāhur | אִינְדְּרָה חפר אותנו – שהוַגְ'רָה בזרועו; | `אַתָּה בָקַעְתָּ מַעְיָן וָנָחַל` (תהלים עד:טו) | equivalent | האל פותח אפיקים למים: מוטיב משותף לתרבויות שלא נפגשו. כאן הנהרות עצמן מספרות שאִינְדְּרָה "חפר" אותן ושחרר אותן מן הנחש (6b). |
| 8b | ā́ yát te ghóṣān úttarā yugā́ni | אשר ישמיעו ממך העידנים המאוחרים; | `תִּכָּתֶב זֹאת לְדוֹר אַחֲרוֹן` (תהלים קב:יט); `לְמַעַן יֵדְעוּ דּוֹר אַחֲרוֹן` (תהלים עח:ו) | equivalent | הדבר נשמר בשביל הדורות הבאים: מוטיב משותף לתרבויות שלא נפגשו. כאן השמירה היא בשיר שבעל פה, והנהרות הן המבקשות שיזכרו אותן. |
| 12a | átāriṣur bharatā́ gavyávaḥ sám | עברו בני בְּהַרַטָה, תאבי־הפרות – יחד; | `וַיַּעַמְדוּ הַמַּיִם הַיֹּרְדִים מִלְמַעְלָה … וְהָעָם עָבְרוּ נֶגֶד יְרִיחוֹ` (יהושע ג:טז) | divergence | עם עובר נהר שמימיו נעצרים: מוטיב משותף לתרבויות שלא נפגשו. בריגוודה המים נעתרים לדברי המשורר – הוא משכנע אותם, והם "מתכופפות" מרצונן, כאם וכעלמה (10cd); ביהושע המים עומדים לפני הארון, בלי שיח, והנס הוא מעשה האל. |

### Parallels index (RV3.34)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.35)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.36)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4c | nā́ha vivyāca pr̥thivī́ canaínaṃ | אכן, לא הקיפה אותו אף הארץ, | `הִנֵּה הַשָּׁמַיִם וּשְׁמֵי הַשָּׁמַיִם לֹא יְכַלְכְּלוּךָ` (מלכים א ח:כז) | equivalent | העולם קטן מלהכיל את האל: מוטיב משותף לתרבויות שלא נפגשו (כמו 3.32.7d). כאן הארץ אינה "מקיפה" את אִינְדְּרָה כשהסוֹמָה מגדיל אותו; שם השמים אינם מכילים את האל ואת ביתו. |

### Parallels index (RV3.37)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.38)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3d | antár mahī́ sámr̥te dhā́yase dhuḥ | שָׂמוּ בנפרד את שתי הגדולות, שהתנגשו – להזנה. | `וַיַּבְדֵּל בֵּין הַמַּיִם אֲשֶׁר מִתַּחַת לָרָקִיעַ וּבֵין הַמַּיִם אֲשֶׁר מֵעַל לָרָקִיעַ` (בראשית א:ז) | divergence | הפרדת העולם לשני חלקים בתחילתו: מוטיב משותף לתרבויות שלא נפגשו. כאן המפרידים הם המשוררים הקדמונים, והנפרדים הם השמים והארץ, "שתי הגדולות, שהתנגשו"; בבראשית האל מבדיל בין מים למים. בקורפוסים של התיקייה: מרדוך בוקע את תיאמת "כדג של מִשְׁטָח, לשניים" (אנומה אליש IV 137), והפרולוג השומרי "כאשר שמים מארץ הוּפְרְדוּ" (גילגמש, אנקידו והעולם התחתון 8). |

### Parallels index (RV3.39)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5d | sū́ryaṃ viveda támasi kṣiyántam | מצא את השמש, השוכן בחושך. | `וְחֹשֶׁךְ עַל פְּנֵי תְהוֹם` (בראשית א:ב) | equivalent | החושך שלפני האור: כאן מוטיב משותף לתרבויות שלא נפגשו, ובהבדל – השמש כבר קיים, "שוכן בחושך", ואִינְדְּרָה "מוצא" אותו ומשחררו, כשם שהוא משחרר את הפרות. |
| 7a | jyótir vr̥ṇīta támaso vijānánn | את האור בחר מן החושך, מכיר (את השוני); | `וַיַּרְא אֱלֹהִים אֶת הָאוֹר כִּי טוֹב; וַיַּבְדֵּל אֱלֹהִים בֵּין הָאוֹר וּבֵין הַחֹשֶׁךְ` (בראשית א:ד) | equivalent | הבחירה באור והבדלתו מן החושך: מוטיב משותף לתרבויות שלא נפגשו. כאן האל "בוחר" ו"מכיר" – לא בורא; והאור הוא אור השחר שבסלע. |

### Parallels index (RV3.40)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.41)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.42)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.43)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.44)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.45)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4c | vr̥kṣám pakvám phálam aṅkī́va dhūnuhi- | (את) העץ – את הפרי הבשל – כבעל־אנקול, נַעֵר, | `וְנִשְׁאַר בּוֹ עוֹלֵלֹת כְּנֹקֶף זַיִת` (ישעיהו יז:ו) | equivalent | הקטיף בניעור העץ: דימוי משותף לתרבויות שלא נפגשו. כאן האל מתבקש לנער את העושר מן העץ כבעל־אנקול; בישעיהו מה שנשאר אחרי הניעור הוא דימוי לשארית. |

### Parallels index (RV3.46)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4d | samudráṃ ná sraváta ā́ viśanti | כמו הזרמים אל הים – נכנסות. | `כָּל הַנְּחָלִים הֹלְכִים אֶל הַיָּם וְהַיָּם אֵינֶנּוּ מָלֵא` (קהלת א:ז) | equivalent | הנחלים הנכנסים אל הים: מוטיב משותף לתרבויות שלא נפגשו. כאן הדימוי מתאר את מנות הסוֹמָה הנכנסות אל האל, "באר הרעיונות"; בקהלת הוא סמל לחזרה שאין בה חידוש. |

### Parallels index (RV3.47)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.48)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.49)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.50)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.51)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5b | purū́ vásūni pr̥thivī́ bibharti | טובות רבות הארץ נושאת; | `לַיהוָה הָאָרֶץ וּמְלוֹאָהּ` (תהלים כד:א) | equivalent | הארץ ומה שבה שייכים לאל: מוטיב משותף לתרבויות שלא נפגשו. כאן הארץ "נושאת" טובות, והשמים, הצמחים, המים, הנחלים והיערות "מגוננים" על העושר – לאִינְדְּרָה, כמס (5a "התשורות שלו"). |

### Parallels index (RV3.52)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.53)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2c | pitúr ná putráḥ sícam ā́ rabhe te- | כבן (בשולי בגד) האב, בשוליים אני אוחז – שלך – | `וַיַּחֲזֵק בִּכְנַף מְעִילוֹ וַיִּקָּרַע` (שמואל א טו:כז); `וְהֶחֱזִיקוּ בִּכְנַף אִישׁ יְהוּדִי לֵאמֹר נֵלְכָה עִמָּכֶם` (זכריה ח:כג) | equivalent | האחיזה בשולי הבגד של מי שעומד ללכת, כדי לעכב אותו או להצטרף אליו: מחווה משותפת לתרבויות שלא נפגשו. גם בשירת בעל האוגריתית ענת אוחזת במות "בשולי לבוש" (1.6 II 10, `../../מיתוסים-אוגריתיים/1-מחזור-בעל/`). כאן המשורר נאחז באל כבן באביו, שלא ילך מן הזבח. |
| 9b | -ástabhnāt síndhum arṇaváṃ nr̥cákṣāḥ | תמך את הנהר הגועש, צופה־הגברים. | `וַיַּכֶּה אֶת הַמַּיִם וַיֵּחָצוּ הֵנָּה וָהֵנָּה` (מלכים ב ב:ח) | equivalent | איש האל עוצר נהר, כדי שאפשר יהיה לעבור: מוטיב משותף לתרבויות שלא נפגשו. כאן החוזה "תמך" את הנהר – בכוח מילתו (השווה 3.33, שבו הנהרות נענות לשכנוע); אליהו מכה במים באדרתו. |
| 12d | bráhmedám bhā́rataṃ jánam | הנוסח הזה על העם של בְּהַרַטָה. | `יְבָרֶכְךָ יְהוָה וְיִשְׁמְרֶךָ` (במדבר ו:כד) | divergence | מילים של כוהן ששומרות על עם: מוטיב משותף לתרבויות שלא נפגשו. בבמדבר הכוהן מברך, והאל הוא השומר; כאן הנוסח של המשורר עצמו "מגונן" על עם בְּהַרַטָה. |
| 21d | yám u dviṣmás tám u prāṇó jahātu | ומי שאנו שונאים – אותו הנשימה תנטוש! | `הֲלוֹא-מְשַׂנְאֶיךָ יְהוָה אֶשְׂנָא` (תהלים קלט:כא); `תַּכְלִית שִׂנְאָה שְׂנֵאתִים` (תהלים קלט:כב) | equivalent | שנאה גלויה לאויב, הנאמרת בפני האל: מוטיב משותף לתרבויות שלא נפגשו. כאן המשורר מבקש מאִינְדְּרָה שהשונא ייפול ושהנשימה תנטוש את מי ש"אנו שונאים"; בתהלים המשורר שונא את שונאי האל. |
| 23d | ná gardabhám puró áśvān nayanti | לא את החמור לפני הסוס מנהיגים. | `לֹא תַחֲרֹשׁ בְּשׁוֹר וּבַחֲמֹר יַחְדָּו` (דברים כב:י) | equivalent | בהמות שאינן מתאימות זו לזו אינן נרתמות יחד: מוטיב משותף לתרבויות שלא נפגשו. כאן משל על בהמות במרוץ (אין מריצים את מי שאינו זוכה־הפרס עם זוכה־הפרס, ואין שמים חמור לפני סוס); בדברים – מצווה. |

### Parallels index (RV3.54)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5a | kó addhā́ veda ká ihá prá vocad | מי יודע בוודאות? מי יכריז כאן: | `אֵי-זֶה הַדֶּרֶךְ יִשְׁכָּן-אוֹר וְחֹשֶׁךְ אֵי-זֶה מְקֹמוֹ` (איוב לח:יט) | equivalent | שאלה על דרך אל מקום שאין אדם רואה; מוטיב משותף לתרבויות שלא נפגשו. באיוב השואל הוא האל והנשאל אינו יודע; כאן המשורר שואל, ואיש אינו נענה. ראו גם RV 10.129.6–7 בקורפוס הזה (`../1-מזמורי-הראשית/`), שבו אותה שאלה נשאלת על הראשית. |
| 8c | éjad dhruvám patyate víśvam ékaṃ | על הרוטט, על היציב – על הכל – אדון האחד, | `שְׁמַע יִשְׂרָאֵל יְהוָה אֱלֹהֵינוּ יְהוָה אֶחָד` (דברים ו:ד) | divergence | "אחד" כמילת מפתח בדיבור על האלוהי: מוטיב משותף לתרבויות שלא נפגשו. כאן "האחד" אינו שם של אל ואינו מבטל את האלים הרבים, שהמזמור ממשיך למנות בזה אחר זה (10–20); הוא "אדון" על כל הקיים, והמזמור אינו אומר מהו. |

### Parallels index (RV3.55)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1d | mahád devā́nām asuratvám ékam | גדולה היא שררת הָאֵלִים האחת. | `שְׁמַע יִשְׂרָאֵל יְהוָה אֱלֹהֵינוּ יְהוָה אֶחָד` (דברים ו:ד) | divergence | "אחד" בלב הכרזה על האלוהי: מוטיב משותף לתרבויות שלא נפגשו. בדברים האל אחד; כאן האלים רבים, ו"אחת" היא השררה – שלטון אחד שהאלים כולם שותפים בו. ההקבלה מראה עד כמה שונה ה"אחד" הזה. |

### Parallels index (RV3.56)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.57)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.58)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.59)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.60)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.61)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV3.62)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 10b | bhárgo devásya dhīmahi | יִפְעַת הָאֵל נשים נא (בתוכנו), | `יָאֵר יְהוָה פָּנָיו אֵלֶיךָ וִיחֻנֶּךָּ` (במדבר ו:כה) | divergence | בקשה שאורו של האל יגיע אל המתפלל: מוטיב משותף לתרבויות שלא נפגשו. בברכת הכוהנים האל מאיר את פניו אל העם; כאן המתפללים מבקשים "לשים בתוכם" את יפעת סַוִיטָר, אשר "ידרבן" את מחשבותיהם. |
