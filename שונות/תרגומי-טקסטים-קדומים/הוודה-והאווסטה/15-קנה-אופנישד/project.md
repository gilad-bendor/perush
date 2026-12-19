# 15-קנה-אופנישד – the Kena (Talavakāra) Upaniṣad, whole (KENA)

Part of the Vedic and Avestan corpus (`../corpus.md`); renderings `../renderings.md` (§5.8 for these texts, and the
Kaṭha's precedents §11.7, §11.21); briefs `../translator-brief--vedic.md` + `../translator-brief--upanishads.md`.
Round 9 run 3 (plan: `../../translation-program.md`, "Round 9", run 3; report `../../reports/round-9/run-3.md`).

## Scope
'By whom?': the hearing of the hearing, the mind of the mind; 'it is understood by him who does not understand it'; the yakṣa before Agni, Vāyu and Indra, and Umā Haimavatī. Base DCS's Jaiminīya Upaniṣad Brāhmaṇa 4.18–21 (= Kena khaṇḍas 1–4; `dcs_kena.tsv`).

Line data: `python3 -I -B ../vedic_tools.py data <KEY>`; the units and line counts: `units`.

## Decisions (Round 9 run 3, the coordinator)
- **Where:** the plan proposed a new corpus of the Upaniṣads; they became projects of this corpus beside the Kaṭha
  (project 8), because one renderings file and one tool (`vedic_tools.py`) bind them, as they bind the Kaṭha.
- **The base** (TITUS, which the plan named for the Kena, the Muṇḍaka, the Kauṣītaki and the AB, has not answered since
  2026-12-14): DCS (CC BY 4.0) or GRETIL (CC BY-NC-SA 4.0), converted by `vedic_tools.py convert` into committed TSVs
  (`../renderings.md` §1).

## Progress log

## KENA 1.1a–4.15a (Round 9 run 3, translator U, part 1)

### Scope
The whole Kena (Talavakāra) Upaniṣad = Jaiminīya Upaniṣad Brāhmaṇa 4.18–21, 83 DCS lines: `annotated-KENA.rtl.md`, `translation--intro-KENA.rtl.md`, `translation--head.rtl.md`; built `translation-KENA.rtl.md` + `translation.rtl.md`. Section headings carry Hume's running numbers 1–34 (and khaṇḍa.verse).

### Sources consulted
- Base: DCS (`../../sources/DCS/dcs_kena.tsv`), lemmas and morphology checked with MW where they carry a tense, a negation or a gate.
- Rank 3 (after drafting): Hume 1921 (OCR lines ≈ 20298–20670), quoted from the OCR only.
- Precedents: the Kaṭha, the Aitareya (this run, `../12-איתרייה-אופנישד/project.md`, whose decisions are followed), RV Books 2, 3, 7 (`lexmap`).

### Decisions
- upa-√*ās* `סגד (ל־X כ־Y)` (the AIU decision): the refrain *nedaṃ yad idam upāsate* = `לא זה שסוגדים לו כ"זה"` (1.8a–1.12a, identical in all five); 4.11a `כ"ערגת־ההוא" יש לסגוד לו`.
- The gods of the yakṣa story by name, since they speak: Agni `אַגְנִי`, Vāyu `וָאיוּ`, Indra `אִינְדְּרָה`; Jātavedas `יודע־הנולדים`, Mātariśvan `מָאטַרִישְׁוַן` (renderings §3.1), Maghavan `בעל־השפע` (F13).
- *yakṣa* `מראה־פלא` (RV 7.61.5b precedent; MW "a living supernatural being, apparition").
- New names: Umā Haimavatī `אוּמָא הַיְמָוַטִי` (§2.3; "daughter of Himavat" in the note).
- The paradoxes rendered with every negation where the base has it: 2.2a *a-viditam* `לא נודע` (Hume reads *viditam* "known": the opposite); 2.3a / 2.4b *no na veda iti veda ca* `ואף לא "אינני יודע" – וגם יודע` (Hume construes differently; both noted); 2.5a–b, 2.6a–b.
- *tadvana* `ערגת־ההוא` (*van* "love, long for"; *tad* `ההוא` as the Kaṭha's refrain); not `חמדה`, which the Īśā needs for √*gṛdh* (`אל תחמוד`).
- *vinaṣṭi* `כיליון` (not `אבדון`, a biblical name of the netherworld); *pratibodha* `התעוררות`; *vīrya* `גבורה`; *ādeśa* `הוראה`; ni-√*miṣ* caus. `גרם למצמץ` (RV *nimiṣ* `מצמוץ`); *adhidevatam* / *adhyātmam* `בעניין האֵלִים` / `בעניין הנפש`; *upaniṣad* transcribed `אוּפַּנִישַׁד` (the genre's name); *bhos* `אנא` (`אדון` is *páti*'s); *dama* `ריסון`; *a-jyeya* `שאין לנצחו`.
- *ya etad evaṃ veda* (4.12a, 4.15a): F15 `מי שיודע כך` with the source's pronoun (`מי שיודע זאת כך`, `מי שיודע אותה כך`); F15's regex does not fire on these lines (the pronoun intervenes).

### Base problems (DCS against Hume 1921)
- 4.1a: *sā* "she" (Hume 26 "she said") is missing at the line's start; the Hebrew `אמרה` keeps the sense.
- 4.10a: *abhīkṣṇaṃ saṃkalpaḥ* (the end of Hume 30, "repeatedly … that conception") is missing; DCS joins *tad dha tadvanaṃ nāma* (Hume 31) to the line.
- 4.15a: the closing repetition *pratitiṣṭhati* (Hume "– yea, he becomes established!") is missing; DCS reads *a-jyeye* (Müller's and Deussen's emendation, Hume's note) against Hume's *jyeye*.
- Readings that differ from Hume's text: 2.2a *a-viditam* / *viditam*; 4.4b *sa* "he" / *te* "they"; 4.5a a one-word DCS line *indraḥ* (not in Hume).
- Possibly recensional (the JUB text of the Kena): reported, not filled.

### Open decisions for the user
- 2.2a: translated by the base (*a-viditam* "not known"), which reverses Hume's "I think it is known".
- 2.3a / 2.4b: the construal of *no na veda iti veda ca*.

### Progress log
- Drafted 83/83 lines in nine sections; `fill`, `verify KENA` (two gate hits: `(אדם)` added for sense → `(איש)`, since `אָדָם` is reserved for *púruṣa*).
- Pass (a): every negation of khaṇḍas 1–2 checked against DCS (2.2a, 2.3a, 2.4b, 2.5a–b, 2.6a–b); 2.2a's syntax smoothed (`עליך לחקור`).
- Pass (b): repeated lines identical (the five refrains; 3.8/3.19/3.30, 3.9/3.20/3.31, 3.10/3.21, 3.12/3.23, 3.15/3.26, 3.17/3.28, 4.4b/4.6b); `lexmap` alignment: vi-√*vic* `הבדיל` (RV), √*śubh* `מתנאה` (RV).
- Pass (c): the generated file read through.
- `check_bible_quotes.py`: two misquotations fixed (Ex 3:2 word order; Job 11:7 `הַחֵקֶר`, `עַד-תַּכְלִית`), then 0; `verify KENA --strict`: 0 problems.

### The text on its own terms
- "By whom?": the faculties that AIU made into gods are asked who moves them (1.1a–1.2b); the answer is the "hearing of hearing" (1.3a).
- Brahman is that by which speech speaks, "not this that they venerate as 'this'" (1.8a–1.12a): a critique of every worship of an object.
- The epistemic paradox: known by those who do not know it, unknown to those who know (2.5a–2.6b).
- The victory belongs to brahman, the gods take the credit (3.1a–3.3a): an old Brāhmaṇa motif (the gods against the asuras) turned into a lesson in humility.
- The fire cannot burn a blade of grass, the wind cannot lift it (3.13a–3.27a): the gods' powers are not their own.
- A woman, Umā Haimavatī, tells the king of the gods what he does not know (3.33a–4.1a) – her earliest appearance.
- The "Ah!" of the lightning and the blink of the eye as the only way to point at brahman (4.7a); the same in the mind (4.9a–4.10a).
- The upaniṣad as a body: tapas, restraint and work its feet, the Vedas its limbs, truth its home (4.14a).

### Key parallels
- [equivalent] 1.6a – Job 11:7, the highest that is beyond knowing; here it is the knower within.
- [equivalent] 2.6b – Prov 17:28, the reversal of wise and unwise; here not appearance but the nature of knowing.
- [divergence] 3.5a – Ex 3:2, an apparition not understood; this one is silent and vanishes.

### Proposals for the shared renderings
| Source | Hebrew | Note |
|---|---|---|
| *yakṣa* | `מראה־פלא` | RV precedent |
| Vāyu (the speaking god) | `וָאיוּ` | §5.8 |
| Umā Haimavatī | `אוּמָא הַיְמָוַטִי` | new name |
| *tadvana* | `ערגת־ההוא` | |
| *upaniṣad* (the word) | `אוּפַּנִישַׁד` | transcribed |
| *ya etad / etām evaṃ veda* | `מי שיודע זאת / אותה כך` | F15 with the pronoun |
| *vinaṣṭi* / *vināśa* | `כיליון` | not `אבדון` |
| *dhīra* | `חכם` | KU |
| √*vid* "find" (*vindate*) | `מצא` | RV |
| *pretya* | `ביוצאם` (pra-√*i* `יצא`) | |

### Lessons for the guidelines
- A coordinator's "check every negation" is earned in the Kena: the DCS base reverses Hume in 2.2a by one privative *a-*; analysed texts split privatives off (`a viditam`), which makes them visible – read every lone `a`.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (KENA)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1.6a | anyat eva tat viditāt atha u a viditāt adhi | אחר הוא מן הידוע, וגם מעל הלא־ידוע. | `הַחֵקֶר אֱלוֹהַּ תִּמְצָא; אִם עַד-תַּכְלִית שַׁדַּי תִּמְצָא` (איוב יא:ז) | equivalent | מה שמעבר לידיעה. אבל באיוב האל נסתר מן האדם; כאן העיקרון נמצא *בתוך* האדם, "שמיעת השמיעה", ומעבר גם לידוע וגם ללא־ידוע. מוטיב משותף (העליון שאינו נודע), לא מקור. |
| 2.6b | vijñātam a vijānatām | מובן – לשאינם מבינים. | `גַּם אֱוִיל מַחֲרִישׁ חָכָם יֵחָשֵׁב` (משלי יז:כח) | equivalent | ההיפוך של חכם ולא־חכם. אבל המשלים מדברים על מראית עין; כאן ההיפוך הוא עצם הידיעה: מי שחושב שהבין – מחזיק בדבר אחר. מוטיב משותף (הידיעה שהיא אי־ידיעה), לא מקור. |
| 3.5a | tebhyaḥ ha prādurbabhūva | הוא נגלה להם. | `וַיֵּרָא מַלְאַךְ יְהוָה אֵלָיו בְּלַבַּת אֵשׁ מִתּוֹךְ הַסְּנֶה` (שמות ג:ב) | divergence | התגלות של כוח עליון בצורה מוזרה, שאין מבינים מה היא. אבל במקרא ההתגלות באה כדי לדבר; כאן מראה־הפלא שותק, שואל ונעלם, ומלמד את האֵלִים רק שאינם יודעים. מוטיב משותף (התגלות שאינה מובנת), לא מקור. |
