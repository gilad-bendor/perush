# 20-שווטאשווטרה-אופנישד – the Śvetāśvatara Upaniṣad, whole (SVU)

Part of the Vedic and Avestan corpus (`../corpus.md`); renderings `../renderings.md` (§5.8 for these texts, and the
Kaṭha's precedents §11.7, §11.21); briefs `../translator-brief--vedic.md` + `../translator-brief--upanishads.md`.
Round 9 run 3 (plan: `../../translation-program.md`, "Round 9", run 3; report `../../reports/round-9/run-3.md`).

## Scope
Six adhyāyas of verse: 'what is the cause?', the wheel of brahman, the one god who rules the wheel, Rudra, yoga, māyā, the 'unborn she-goat', and devotion to the god and the teacher. Base GRETIL TEI (`gretil_svetasvatara.tsv`).

Line data: `python3 -I -B ../vedic_tools.py data <KEY>`; the units and line counts: `units`.

## Decisions (Round 9 run 3, the coordinator)
- **Where:** the plan proposed a new corpus of the Upaniṣads; they became projects of this corpus beside the Kaṭha
  (project 8), because one renderings file and one tool (`vedic_tools.py`) bind them, as they bind the Kaṭha.
- **The base** (TITUS, which the plan named for the Kena, the Muṇḍaka, the Kauṣītaki and the AB, has not answered since
  2026-12-14): DCS (CC BY 4.0) or GRETIL (CC BY-NC-SA 4.0), converted by `vedic_tools.py convert` into committed TSVs
  (`../renderings.md` §1).

## Progress log

## SVU 1.1a–6.23b (Round 9 run 3, translator U, part 4)

### Scope
The whole Śvetāśvatara Upaniṣad, 226 half-verses: `annotated-SVU.rtl.md`, `translation--intro-SVU.rtl.md`, `translation--head.rtl.md`; built `translation-SVU.rtl.md` + `translation.rtl.md`. Headings by adhyāya (Hume's verse numbers = the base's).

### Sources consulted
- Base: GRETIL (`../../sources/GRETIL/gretil_svetasvatara.tsv`), no morphology – every word parsed by hand (MW).
- Rank 3 (after drafting): Hume 1921 (OCR ≈ 24290–25585).
- Precedents copied: KU2 6.17a (= 3.13a), KU2 6.9b (= 3.13b, 4.17b), KU1 2.20a (= 3.20a), KU2 6.9a (= 4.20a), KU2 5.12b, 5.13a, 5.15a–b (= 6.12b–6.14b); RV 10.90.1–2 (= 3.14–3.15); RV 10.121.3cd (= 4.13b, F1); RV 3.62.10a (4.18b, adapted).

### Decisions
- *deva* `הָאֵל` (vocalized everywhere); *īśa / īśāna / īśvara* `השליט`, √*īś* `שלט`, *maheśvara* `השליט הגדול`; *adhipa* `שר` (*viśvādhipa* `שר הכול`), *ādhipatya* `שררה` (KSU); *pati* `אדון`; *prabhu* `ריבון`; *vaśin* `המושל`; adhi-√*sthā* `הנהיג`.
- *Rudra* `רוּדְרָה` (name); **śiva translated** `המיטיב` everywhere (RV precedent; the adjective of 3.5–3.6 and the epithet of 3.11b, 4.14b, 4.16a, 4.18a, 5.14a are one word; "later the name Śiva" in the notes); *Hara* (1.10a) `הנוטל`, also translated.
- *māyā* `תחבולה`, *māyin* `בעל־התחבולה` (RV, one Hebrew for both layers; not "illusion"); *prakṛti* `הטבע`; *pradhāna* `החומר־הראשון`; *svabhāva* `הטבע־העצמי`; *guṇa* `תכונה`; *tattva* `מהות`; *akṣara / kṣara* `הבלתי־כלה / הכלה`; *avyaya* `שאינו פוחת` (a split from KSU1 `הבלתי־כלה`, to keep *akṣara*'s).
- *aja / ajā* `בלתי־נולד/ת` (KU), and in the image of 4.5 `עז` / `תיש` (the image kept; the pun in the note at 1.9a and 4.5a).
- *haṃsa* `אווז` (§11.28 – the coordinator's message said `ברבור`, which §11.28 superseded); *yoga* `רתימה`, √*yuj* `רתם` (6.3a *yoga* "joining" `חיבור`, a sense split); *yoni* `רחם` (1.5a "source of a river", same word); *bhakti* `דבקות` (`הַמְּסִירוּת` is *aramati*'s); *sāṃkhya* `מניין`.
- The refrains (copied exactly): `כשיודעים את הָאֵל – משתחררים מכל החבלים.` (×5); `המקיף היחיד של הכול` (×4); `יחבר אותנו נא בשכל בהיר.` (×3); `מי שיודעים את זה, בני־אלמוות הם נעשים` (KU); 3.8b = 6.15b.
- Aligned (lexmap): *vipra* `נלהב`, *sūri* `נדבן`, *namas* `קידה`, *kratu* `רצון`, *īḍya* `הראוי־לתפילה`, *kavi* `משורר`, *vanaspati* `אדון־היער`, *śukra* `בוהק`, *toka / tanaya* `עולל / תולדה`, *pavitra* `מסננת`, *setu* `גשר`, *śaṃtama* `המאושר ביותר`, *vyoman* `מרום`, *suparṇa* `יפה־הכנפיים`, *ghṛta / sarpis* `חמאה מזוקקת`, *araṇi* `מקל האש`, *pur / dvār* `עיר / שער`, *dehin* `בעל הגוף`, *gopā / goptṛ* `נוצר`.
- Gates met: `ראשית` → `בתחילה` / `התחלה` (×4); `נוח` → `נעים`; `החיים` (āśrama) → `שלבי־הדרך`; *anila* `משב` (`רוח` is *vāta/vāyu*'s); *pratimā* `מקביל` (`דְּמוּת` reserved); `אֶל` vocalized ×4; `[היתר שם]` at 2.6a, 3.8a, 4.2a (fire, sun) and 5.9b (*bhāga* "part").

### Base problems (GRETIL against Hume 1921)
- 1.1a: Hume's frame *brahmavādino vadanti* ("Discoursers on Brahma say") is not in GRETIL (noted, not added).
- 2.2b: a three-pāda verse; the base marks the gap with `%`.
- 6.13a: the base reads *nityo nityānām* (KU 5.13a *nityo 'nityānām*); the Kaṭha's Hebrew kept, noted.
- Only adhyāya 1 and the borrowed verses were read against Hume line by line; the rest was compared by verse count (16 / 17 / 21 / 22 / 14 / 23 – as Hume).

### Open decisions for the user
- *śiva* translated throughout, or the name `שִׁיוָה` at 3.11b / 4.14b / 4.16a / 5.14a?
- *taijasa / prājña* (MAU) and *prakṛti / pradhāna* here are translated, *vaiśvānara* transcribed (the §3.1 rule).
- SVU 4.6 = Muṇḍaka 3.1.1: the Muṇḍaka translator should copy `שתי ציפורים יפות־כנפיים, רעות צמודות, חובקות את אותו העץ;` / `אחת מהן אוכלת את הפרי המתוק; השנייה, בלי לאכול, מביטה.`; 4.7 ≈ Muṇḍaka 3.1.2.

### Progress log
- Drafted by adhyāya (6 sections), `fill`, `verify --strict` (9 gate hits fixed: `ראשית` ×4, `נוח`, `החיים`, `אֶל` ×3), cross-verify with KU1, KU2, RV10.90, RV10.121: 0 differences; built.
- `check_bible_quotes.py`: 0.

### The text on its own terms
- The questions of 1.1–1.2 list rival causes (time, nature, fate, chance, elements, womb, person) – an early catalogue of schools.
- The wheel and the river of 1.4–1.5 are Sāṃkhya's numbers turned into images; the goose wanders on the wheel until it knows itself apart from the mover.
- Yoga as a craft (2.8–2.15): posture, breath, place, the forms that precede vision, the signs of progress (lightness, clear skin, pleasant voice, little urine and excrement).
- One god, Rudra, who is also the self in the heart; māyā as the god's power to make the world and the soul's prison; the she-goat and the two he-goats; *bhakti* to god and teacher (6.23).

### Key parallels
- [shared image] 3.2a – Deut 6:4 (the one god; here a cosmic ruler, not a covenant).
- [shared image] 4.19b – Isa 40:18 (nothing to compare him with).
- [shared image] 6.20a – Isa 34:4 (the heavens rolled up like a scroll / a hide).

### Proposals for the shared renderings
| Source | Hebrew | Note |
|---|---|---|
| *deva* (the one god) | `הָאֵל` | vocalized |
| *īśa / īśāna / īśvara* | `השליט` | *maheśvara* `השליט הגדול` |
| *adhipa* | `שר` | |
| *śiva* | `המיטיב` | RV; the name only in later texts |
| *māyā / māyin* | `תחבולה / בעל־התחבולה` | RV |
| *prakṛti / pradhāna / guṇa / tattva* | `הטבע / החומר־הראשון / תכונה / מהות` | |
| *ajā* (4.5) | `עז` (and `בלתי־נולדת`, 1.9a) | pun noted |
| *bhakti* | `דבקות` | |
| *avyaya* | `שאינו פוחת` | split from *akṣara* |

### Lessons for the guidelines
- A verse text quoting the RV and the Kaṭha: `data` shows identical and similar lines; similar lines (score < 1) need the copy by hand and a `[מקבילה]` note where the wording differs.
- The `ראשית` gate fires on every "beginning" – *ādi*, *agre* need `תחילה` from the first draft.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (SVU)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3.2a | eko hi rudro na dvitīyāya tasthe ya imāṃl lokān īśata īśanībhiḥ | שהרי אחד הוא רוּדְרָה – לא עמדו לשני – הוא ששולט בעולמות הָאֵלֶּה בכוחות־השלטון (שלו); | — | — | [תמונה משותפת] `יְהוָה אֱלֹהֵינוּ יְהוָה אֶחָד` (דברים ו:ד) – האל אחד ואין שני לו. בדברים זו קריאה לעם על אלוהיו; כאן האחד הוא גם הנפש שבכל, והמשפט מכריז על שלטון קוסמי, לא על ברית. |
| 4.19b | na tasya pratimā asti yasya nāma mahad yaśaḥ | אין לו מקביל – לו ששמו כבוד גדול. | — | — | [תמונה משותפת] `וְאֶל מִי תְּדַמְּיוּן אֵל; וּמַה דְּמוּת תַּעַרְכוּ לוֹ` (ישעיהו מ:יח) – אין לאֵל העליון שום דבר שישווה לו. בישעיהו זו ההתרסה נגד הפסל; כאן – אמירה על מה שאי אפשר לתפוס בחוש (4.20). |
| 6.20a | yadā carmavad ākāśaṃ veṣṭayiṣyanti mānavāḥ | כשבני־האנוש יגללו את החלל כעור – | — | — | [תמונה משותפת] `וְנָגֹלּוּ כַסֵּפֶר הַשָּׁמָיִם` (ישעיהו לד:ד) – גלילת השמים כיריעה. בישעיהו זה קץ צבא השמים; כאן משל לדבר שאי אפשר לעשותו. |
