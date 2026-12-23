# 14-קאושיתקי-אופנישד – the Kauṣītaki Upaniṣad, whole (KSU1, KSU2, KSU3, KSU4)

Part of the Vedic and Avestan corpus (`../corpus.md`); renderings `../renderings.md` (§5.8 for these texts, and the
Kaṭha's precedents §11.7, §11.21); briefs `../translator-brief--vedic.md` + `../translator-brief--upanishads.md`.
Round 9 run 3 (plan: `../../translation-program.md`, "Round 9", run 3; report `../../reports/round-9/run-3.md`).

## Scope
1: Citra Gāṅgyāyani questions Āruṇi and Śvetaketu – the path of the dead to the moon, the question at the moon, the couch of Brahmā; 2: the breath as brahman, the rites of acquiring, the father's handing over to the son; 3: Pratardana with Indra – 'I killed the three-headed son of Tvaṣṭṛ', the breath as the self of consciousness; 4: Bālāki and Ajātaśatru – the sixteen persons, the king teaches the brahmin. Base DCS's Śāṅkhāyana Āraṇyaka 3–6 (`dcs_kausitaki.tsv`; label `1.2.3a` = adhyāya 1, khaṇḍa 2, DCS line 3).

Line data: `python3 -I -B ../vedic_tools.py data <KEY>`; the units and line counts: `units`.

## Decisions (Round 9 run 3, the coordinator)
- **Where:** the plan proposed a new corpus of the Upaniṣads; they became projects of this corpus beside the Kaṭha
  (project 8), because one renderings file and one tool (`vedic_tools.py`) bind them, as they bind the Kaṭha.
- **The base** (TITUS, which the plan named for the Kena, the Muṇḍaka, the Kauṣītaki and the AB, has not answered since
  2026-12-14): DCS (CC BY 4.0) or GRETIL (CC BY-NC-SA 4.0), converted by `vedic_tools.py convert` into committed TSVs
  (`../renderings.md` §1).

## Progress log

## KSU1 1.1.1a–1.7.27a, KSU2 2.1.1a–2.15.40a, KSU3 3.1.1a–3.8.37a, KSU4 4.1.1a–4.20.16a (Round 9 run 3, translator U, part 3)

### Scope
The whole Kauṣītaki Upaniṣad (= Śāṅkhāyana Āraṇyaka 3–6), 613 DCS lines: `annotated-KSU1.rtl.md` (102), `annotated-KSU2.rtl.md` (222), `annotated-KSU3.rtl.md` (180), `annotated-KSU4.rtl.md` (109), one intro per key, `translation--head.rtl.md`; built `translation-KSU1..4.rtl.md` + `translation.rtl.md`. Headings carry Hume's adhyāya.khaṇḍa numbers (his secondary numbering in parentheses).

### Sources consulted
- Base: DCS (`../../sources/DCS/dcs_kausitaki.tsv`); 1.1–2.2 and 3.1–3.3 analysed text, the rest in sandhi form with DCS's per-word analysis. MW for the hard words.
- Rank 3 (after drafting): Hume 1921 (OCR lines ≈ 18177–20290), compared section by section; quoted from the OCR only.
- Precedents: parts 1–2 of this run (`../renderings.md` §11.36–§11.37), the Kaṭha, RV 3.36.10a and RV 2.21.6a (copied at KSU2 2.11.11a–12a), `lexmap` over the corpus.

### Decisions
- **Names** (transcribed by §2.3; proposals): Citra Gāṅgyāyani `צִ'יטְרָה גָּאנְגְיָאיַנִי`, Āruṇi `אָרוּנִי`, Śvetaketu `שְׁוֵטַקֵטוּ`, Gautama `גָּאוּטַמָה` (gen. Gotama `גּוֹטַמָה`), Kauṣītaki `קָאוּשִׁיטַקִי`, Paiṅgya `פַּיְנְגְיָה`, Śuṣkabhṛṅgāra `שׁוּשְׁקַבְּהְרִינְגָּארָה`, Pratardana Daivodāsi `פְּרַטַרְדַנָה בן דִּיווֹדָאסָה`, Gārgya Bālāki `גָּארְגְּיָה בָּאלָאקִי`, Ajātaśatru `אַגָ'אטַשַׁטְרוּ`, Janaka `גַ'נַקָה`; peoples Uśīnara, Matsya, Kuru-Pañcāla, Kāśi-Videha (`אוּשִׁינַרָה`, `מַטְסְיָה`, `קוּרוּ־פַּנְצָ'אלָה`, `קָאשִׁי־וִידֵהָה`); the Arurmukha Yatis `היַתִּים, אַרוּרְמוּכְהָה`; Prahlāda's people `בני פְּרַהְלָאדָה`, the Paulomas `בני פּוּלוֹמָה`, the Kālakhañjas `הקָאלַכַנְגִ'ים`; Vaikuṇṭha `וַיְקוּנְטְהָה`; the hitā arteries `הִיטָה`. Brahmā (masc.) `בְּרַהְמָא`; Tvaṣṭṛ `תְּוַשְׁטָר` (*tvāṣṭra* `בן תְּוַשְׁטָר`, RV); Yama `יָמָה`; Soma `סוֹמָה` (the moon, 2.9; 4.19.11); asuras `האַסוּרָה` (RV).
- **The world of brahman (KSU1)**: the lake Āra `אָרָה`, the river Vijarā `וִיגַ'רָה` ("חסר־זקנה"), the tree Ilya `אִילְיָה`, Sālajya `סָאלַגְ'יָה`, Aparājita `אַפַּרָאגִ'יטָה`, Vibhu `וִיבְּהוּ`, Vicakṣaṇā `וִיצַ'קְשַׁנָה`, the couch Amitaujas `אַמִיטָאוּגַ'ס`, Mānasī / Cākṣuṣī `מָאנַסִי` / `צָ'אקְשׁוּשִׁי`, *apsaras* `אַפְּסָרוֹת` – transcribed with the gloss in brackets; *ṛtu* `עונה`, *ārtava* `בן־העונות` (*ṛtur asmi* `עונה אני`); *devayāna* `דרך־האֵלִים`; *brahmaloka* `עולם בְּרַהְמַן`; 1.7 `"במה – את X?" / "ב־Y."`.
- **The faculties** (one Hebrew through all four chapters): *vāc* `דיבור`, *prāṇa* `נשימה` (pl. `הנשימות`), *cakṣus* `ראייה`, *śrotra* `שמיעה`, *jihvā* `לשון`, *manas* `מחשבה`, *prajñā* `בינה`, *prajñātman* `נפש־הבינה`; objects `שם`, `ריח`, `צורה`, `קול`, `טעם המזון`, `מעשה`, `הנחת והסבל`, `העונג, התאווה, ההולדה`, `הליכות` (*ityā*), `הגיגים` (*dhyāta/dhyāna*, √*dhyai* `הגה`); *bhūtamātrā* / *prajñāmātrā* `יסוד־היצורים` / `יסוד־הבינה`.
- **Fixed formulas (copied byte for byte):** the handing-over (KSU2 2.15) `"את X־י אשים נא בך," – האב.` / `"את X־ך אני שם בי," – הבן.` (12 pairs + the summary pair); the procuring oblation `אלוהות ששמה "X" – משיגה היא; תשיג נא לי את זה מפלוני; לה – סְוָאהָא!`; the love oblation `את X־ך אני נוסך בי, פלוני – סְוָאהָא!`; the dying-around `בְּרַהְמַן הזה מאיר כש־X; / וזה מת כש־לא X; / זוהרו הולך אל Y, נשימתו – אל הרוח/הנשימה.`; the fourfold 3.4–3.8 series (see the KSU3 header); Bālāki `אמר בָּאלָאקִי: "האדם הזה שב־X – לו אני סוגד."` and Ajātaśatru's refusal `אמר לו אַגָ'אטַשַׁטְרוּ: "אל תגרום לי לשוחח עליו!` (16×) + `"Y" – כך אני סוגד לו."` + `מי שסוגד לו כך – …`; 4.20.1–6 = 3.3.37–41, 3.3.24.
- *daiva parimara* `הגסיסה־סביב של האֵלִים` (TU3 *parimara*); *daiva smara* `הכיסופים של האֵלִים` (√*smṛ* `כסף`); *ekadhana avarodhana* `השגת האוצר היחיד`; *āntaram agnihotram* `נסך־האש הפנימי`; *āhuti* / √*hu* `נסך` (RV); *ājya* `חמאה מזוקקת` (RV); *bali* `מנחת־מס` (TU1); *upaniṣad* as a common noun `תורת־הסוד`; *niḥśreyasa* `הטוב־העליון` (*ahaṃśreyasa* `מי הטוב ביותר`); *saṃpradāna* `המסירה`; *pratiloma* `הפוך – נגד־השיער`; *kṣatriya* `קְשַׁטְרִיָּה`, *brāhmaṇa* `בְּרַהְמִין`; *anūcāna* `בקי־הוֵדָה`.
- Aligned by `lexmap`: *dūta* `שליח`, √*gup* `נצר` (*goptṛ* `נוצר`), *uktha* `אמירה`, *adhvaryu* `כוהן־המעשה`, *hotṛ* `כוהן־הקריאה`, *śastra* `דברי השבח`, *svarga / svar* `(עולם) האור`, *āyus* `חיים`, *asu* `חיוּת`, *saṃkalpa* `כוונה`, *dṛṣṭi* `ראות`, *āyatana* `מעון`, *nemi / ara / nābhi* `חישוק / חישור / טבור`, *ajara* `שאינו מזדקן`, *śarad* `סתיו`, *aśman* `צור`, *paraśu* `גרזן`, *mūrdhan* `קודקוד` (the body; `ראש` "chief" at 4.3), *nāḍī* `עורק`, *kṣura* `תער`, *manuṣya* `בן אנוש`, *dhāman* `תחום`, √*han* `הרג`, *svārājya* `שלטון עצמי`, *kīrti* `תהילה`, *brahmavarcasa* `זוהר־בְּרַהְמַן`, *svāhā* `סְוָאהָא`, *agnihotra* `נסך־האש`.
- Splits, noted in place: *yaśas* `כבוד` in the KSU (TU `תהילה`, which is *kīrti*'s at KSU2 2.15.36a where both stand); *mūrti* `צורה` (AIU `גוש`); *pratirūpa* `התואם` (KU2; KSU1 1.3.2a changed from `דמות` – reserved).
- Gates: `העולה` → `השמש הזורחת` (2.7.2a); `כפר` → `יישוב` (2.1.10a); `נשמת` → `חיוּת` (*asu*); `אֶל`/`הָאֵלֶּה` vocalized in *deva* lines; `לָמוּת` vocalized.

### Base problems (DCS against Hume 1921)
- KSU2 2.3: the oblation to "the divinity named Eye" (*cakṣur nāma devatā…*) is missing between Breath and Ear (both Hume recensions have it).
- KSU2 2.9.4a: *mām annādaṃ kuru* lacks *annādam* (the other four repeats have it).
- KSU3 3.4.11a: Hume's "This is the All-obtaining in the breathing spirit" (and A's "prāṇa is prajñā…") before *saha hy etau…* is missing; "the two" has no antecedent.
- KSU3 3.8.14a: *vistāram* for *vijñātāram* (Hume "discerner"), rendered with `(?)`; 3.8.31a *np* = *no*; *prajñātmānanto* analysed *anantaḥ* (Hume *ānandaḥ* "bliss").
- KSU4 4.19.15–16: "Bālāki understood not" and the king's restating of the question are missing.
- KSU4 4.1.2a: *so 'vasan matsyeṣu* (Hume, with BR/Weber, *satvan-matsyeṣu*).
- Recension variants only (DCS ≈ Hume's B): 1.6.8 *asmi*/*asi*; 2.12.13 *diśaḥ* (A *vāyum*); 2.15.25–26 (A's *dhiyo vijñātavyaṃ kāmān* item, in DCS as well as B's list); 3.1.5 *avaraḥ* (Hume *a-vara* "no boon").
- Nothing else missing in KSU1; KSU4 has 109 lines as the coordinator said.

### Open decisions for the user
- KSU3 3.1.5a: *avaraḥ vai kila me* translated with Hume ("then there is no boon for me"), against DCS's "inferior" analysis.
- KSU2 2.12.9a: the moon line copies 2.12.6a's feminine (`כשאינה נראית`) because the Sanskrit is identical – keep, or let grammar win?
- *dhī* and *manas* both `מחשבה` (as in KSU1 1.7); a separate word for *dhī* (`הגות`?) would need a §11 decision.
- KSU2 2.4: *smara* `כיסופים` (Hume "longing") – or `אהבה`?

### Progress log
- Drafted KSU1 (7 sections), KSU2 (15), KSU3 (8), KSU4 (20): `fill`, `verify --strict` and the build after each key (KSU1 and KSU2 built before KSU3 began).
- The repeated series (KSU2 2.15, KSU3 3.4–3.8, KSU4 4.3–4.18) generated from one table each, then read line by line against DCS.
- Pass (a): every negation checked – KSU3 3.1.13a four *na* (`לא בגניבה, לא בהריגת עובר, לא ברצח אם, לא ברצח אב`), 3.1.14a *na … vyeti* (`לא נס הכחול מפניו` = he does not turn pale), 3.7 and 3.8 refrains, 4.11.4a / 4.13.4a / 4.14.4a.
- Pass (b): `lexmap` alignments (above); KSU1 1.3.2a `דמות` (reserved) replaced; *asura* aligned to RV `אַסוּרָה`.
- Gate fixes: `כפר` ×2, `העולה` ×1, unvocalized `אל` ×4, `למות` ×1, `נשמת` ×2.
- `check_bible_quotes.py` on the four files: 0; `verify KSU1 KSU2 KSU3 KSU4 --strict`: 0 problems, 0 repeated-line differences.

### The text on its own terms
- The dead go to the moon, which questions them; who answers "I am the season" goes on through the worlds of the gods to Brahmā, who asks again: "Who are you?" – "What you are" (KSU1).
- The breath as a king with a court (mind the messenger, eye the guard, ear the herald, speech the maid), served unasked (KSU2 2.1–2.2).
- Love magic as an offering of the beloved's senses into oneself (KSU2 2.4); the "inner fire-offering": speaking offers breath into speech, breathing offers speech into breath, unceasingly – so the ancients gave up the Agnihotra (2.5).
- Sun-worship to "snatch away" sin; moon rites for living children; the returning father sniffs his son's head: "You are my self, named son" (2.7–2.11).
- Nothing perishes: fire, sun, moon and lightning "die" into the wind, the senses into breath, and rise again (2.12–2.13).
- The dying father lies on new grass in a new cloth, the son lies on him "senses to senses", and receives speech, breath, sight … one by one; if the father recovers he lives under his son's lordship (2.15).
- A god who boasts of killing a brahmin's son and breaking treaties and says knowledge of him makes every deed harmless (3.1); consciousness as the subject that must be known – "not speech, the speaker" (3.8); subject and object as rim and spokes (3.8).
- A kṣatriya teaches a brahmin "against the hair"; a sleeper does not answer to the names of the sun and moon – the self is elsewhere, in arteries "as fine as a hair split a thousand times" (4.19).

### Key parallels
- [shared image] KSU2 2.11.1a – Gen 27:27 (a father smells his son and blesses him); 2.11.2a – Gen 2:23 (`עֶצֶם מֵעֲצָמַי`).
- [shared image] KSU2 2.15.4a – 2 Kgs 4:34 (Elisha lies on the child, mouth to mouth, eyes to eyes); 2.15.40a – 2 Kgs 2:9 (the master hands his spirit to the disciple before departing).
- [shared image] KSU2 2.12.14a – Eccl 12:7 (the spirit returns to its source; here it rises again); 2.5.7a – Ps 141:2 (prayer as incense: a bodily act as the perpetual offering).
- [divergence] KSU2 2.7.2a – Ezek 8:16 (bowing east to the rising sun: abomination there, purification here).
- [shared image] KSU3 3.1.6a – Num 23:19; 3.1.7a – Jer 10:10 (`וַיהוָה אֱלֹהִים אֱמֶת`); 3.1.10a – Ps 74:13 (the god smashes the monster's heads); 3.2.4a – Job 27:3 (`כָּל עוֹד נִשְׁמָתִי בִי`).
- [divergence] KSU3 3.1.13a – Ex 21:15 (striking father and mother: capital there, harmless to the knower here).
- [shared image] KSU3 3.8.27a – Ezek 1:20 (the life in the wheels); 3.8.32a–33a – Prov 21:1, Ex 9:12 (the higher power turns a man's deeds, good and bad).
- [shared image] KSU4 4.19.7a – Gen 25:23 (`וְרַב יַעֲבֹד צָעִיר`: the order reversed).
- KSU1 (earlier): [divergence] 1.4.12a – Ezek 18:20 (one's good and bad deeds pass to kin, against "the son shall not bear the father's iniquity"); 1.2.7a – Eccl 3:19.

### Proposals for the shared renderings
| Source | Hebrew | Note |
|---|---|---|
| *prajñātman* | `נפש־הבינה` | KSU2–4 |
| *prajñā* | `בינה` | AIU precedent, kept |
| *bhūtamātrā* / *prajñāmātrā* | `יסוד־היצורים` / `יסוד־הבינה` | KSU3 3.5, 3.8 |
| the handing-over | `"את X־י אשים נא בך," – האב.` / `"את X־ך אני שם בי," – הבן.` | KSU2 2.15 |
| Ajātaśatru's refusal | `אל תגרום לי לשוחח עליו!` | 16× + 4.19.4a |
| *daiva parimara* / *smara* | `הגסיסה־סביב של האֵלִים` / `הכיסופים של האֵלִים` | |
| *niḥśreyasa* | `הטוב־העליון` | `טוב` licensed (*śreyas*) |
| *ṛtu* / *ārtava* | `עונה` / `בן־העונות` | KSU1 |
| *yaśas* (KSU) | `כבוד` | split from TU `תהילה` (= *kīrti*) |
| *asu* | `חיוּת` | RV, AIU |
| *pratiloma* | `נגד־השיער` | KSU4 |
| *kṣatriya* | `קְשַׁטְרִיָּה` | AB |
| names | see Decisions | §2.3 transcriptions |

### Lessons for the guidelines
- A long text of refrains is safest drafted from a small table per series (faculty × object × Hebrew gender); the copies are then byte-identical and only the table needs checking.
- The verifier does not catch `דמות` (reserved) or every misreading of gender: a reserved-word grep over the finished files is worth one pass.
- Hume's OCR is enough to find DCS gaps section by section; the gaps here are single sentences inside refrains (a sense missing from a list, a word missing from one repeat).

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (KSU1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1.2.7a | saḥ iha kīṭaḥ vā pataṃgaḥ vā matsyaḥ vā śakuniḥ vā siṃhaḥ vā varāhaḥ vā paraśvā vā śārdūlaḥ vā puruṣaḥ vā anyaḥ vā teṣu teṣu sthāneṣu pratyājāyate yathākarma yathāvidyam | הוא נולד כאן שוב – כתולעת, או כפרפר, או כדג, או כציפור, או כאריה, או כחזיר־בר, או כבעל־שיניים, או כנמר, או כאָדָם, או כאחר – במקומות אלה ואלה, לפי מעשיו, לפי ידיעתו. | — | divergence | `כִּי מִקְרֶה בְנֵי הָאָדָם וּמִקְרֶה הַבְּהֵמָה וּמִקְרֶה אֶחָד לָהֶם` (קוהלת ג:יט) – גורל משותף לאדם ולבהמה. בקהלת – המוות המשותף; כאן – הלידה מחדש, שבה האדם עשוי לשוב כתולעת או כנמר, לפי מעשיו וידיעתו. מוטיב משותף, לא מקור. |
| 1.4.12a | tasya priyāḥ jñātayaḥ sukṛtam upayanti apriyāḥ duṣkṛtam | קרוביו האהובים מקבלים את המעשים הטובים, והלא־אהובים – את המעשים הרעים. | `בֵּן לֹא יִשָּׂא בַּעֲוֹן הָאָב וְאָב לֹא יִשָּׂא בַּעֲוֹן הַבֵּן צִדְקַת הַצַּדִּיק עָלָיו תִּהְיֶה` (יחזקאל יח:כ) | divergence | ביחזקאל אין מעבר של זכות וחובה בין אדם לאדם; כאן המעשים הטובים והרעים של המת עוברים לקרוביו. מוטיב משותף (גורל המעשים של אדם), לא מקור. |

### Parallels index (KSU2)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2.5.7a | ete anante amṛte āhutī jāgracca svapaṃśca saṃtataṃ juhoti | שני אלה – נסכים אינסופיים, בני־אלמוות: ער וישן הוא נוסך (אותם) בלי הפסק. | — | equivalent | `תִּכּוֹן תְּפִלָּתִי קְטֹרֶת לְפָנֶיךָ; מַשְׂאַת כַּפַּי מִנְחַת-עָרֶב` (תהילים קמא:ב) – פעולה של הגוף (תפילה, נשימה ודיבור) נחשבת כקורבן הקבוע של המקדש. בתהילים זו המרה של קורבן; כאן החיים עצמם הם הנסך, בלי מתפלל ובלי נמען. מוטיב משותף, לא מקור. |
| 2.7.2a | sarvajiddha sma kauṣītakir udyantam ādityam upatiṣṭhate yajñopavītaṃ kṛtvodakam ānīya triḥ prasicyodakapātram | קָאוּשִׁיטַקִי כובש־הכול היה ניצב (בסגידה) מול השמש הזורחת, משעשה את חוט־הזבח, הביא מים והזה שלוש פעמים את כלי־המים: | `וּפְנֵיהֶם קֵדְמָה וְהֵמָּה מִשְׁתַּחֲוִיתֶם קֵדְמָה לַשָּׁמֶשׁ` (יחזקאל ח:טז) | divergence | אותה תנוחה, השתחוויה מזרחה לשמש העולה; ביחזקאל היא תועבה בחצר המקדש, כאן היא דרך לטהר מן החטא. מוטיב משותף, לא מקור. |
| 2.11.1a | atha proṣyāyan putrasya mūrdhānam abhijighret | ועתה: מי ששב מן הדרך יריח את קודקוד בנו: | `וַיִּגַּשׁ וַיִּשַּׁק לוֹ וַיָּרַח אֶת רֵיחַ בְּגָדָיו וַיְבָרְכֵהוּ; וַיֹּאמֶר רְאֵה רֵיחַ בְּנִי כְּרֵיחַ שָׂדֶה אֲשֶׁר בֵּרְכוֹ יְהוָה` (בראשית כז:כז) | equivalent | האב מריח את בנו ומברך אותו; הריח הוא מגע של אהבה ושל ברכה. שם הריח מזהה (ומטעה), כאן הוא טקס קבוע. מוטיב משותף, לא מקור. |
| 2.11.2a | aṅgād aṅgāt sambhavasi hṛdayād adhijāyase | "מכל איבר ואיבר אתה נוצר, מן הלב אתה נולד; | `עֶצֶם מֵעֲצָמַי וּבָשָׂר מִבְּשָׂרִי` (בראשית ב:כג) | equivalent | הנולד הוא חלק מגופו של מי שממנו בא. אצל אדם האישה נלקחה ממנו; כאן הבן נוצר "מכל איבר ואיבר" של האב. מוטיב משותף, לא מקור. |
| 2.12.14a | tā vā etāḥ sarvā devatā vāyum eva praviśya vāyau mṛtvā na mṛcchante | כל האֵלִים הָאֵלֶּה, משנכנסו אֶל הרוח ומתו ברוח – אינם כלים; | — | equivalent | `וְיָשֹׁב הֶעָפָר עַל הָאָרֶץ כְּשֶׁהָיָה; וְהָרוּחַ תָּשׁוּב אֶל הָאֱלֹהִים אֲשֶׁר נְתָנָהּ` (קוהלת יב:ז) – כל דבר שב אל המקור שממנו בא, והחיות אל מקור החיים. בקהלת זה סוף; כאן זו תחנה, ומשם "קמים שוב". מוטיב משותף, לא מקור. |
| 2.13.19a | tad yad iha vā evaṃ vidvāṃsam ubhau parvatāv abhipravarteyātāṃ dakṣiṇaścottaraś ca tustūrṣamāṇau na hainaṃ stṛṇvīyātām | ולכן, אילו שני ההרים, הדרומי והצפוני, היו מתגלגלים אל מי שיודע כך, מבקשים להפילו – לא היו מפילים אותו. | — | equivalent | `עַל-כֵּן לֹא-נִירָא בְּהָמִיר אָרֶץ; וּבְמוֹט הָרִים בְּלֵב יַמִּים` (תהילים מו:ג) – ההרים הנעים הם קצה הסכנה, ומי שבטוח אינו נפגע. בתהילים הביטחון באל; כאן בידיעה. מוטיב משותף, לא מקור. |
| 2.15.4a | etya putra upariṣṭād abhinipadyata indriyair indriyāṇi saṃspṛśya | הבן בא ונשכב עליו מלמעלה, נוגע בחושיו בחושיו. | `וַיַּעַל וַיִּשְׁכַּב עַל הַיֶּלֶד וַיָּשֶׂם פִּיו עַל פִּיו וְעֵינָיו עַל עֵינָיו וְכַפָּיו עַל כַּפָּו וַיִּגְהַר עָלָיו; וַיָּחָם בְּשַׂר הַיָּלֶד` (מלכים ב ד:לד) | equivalent | מגע איבר באיבר מעביר חיים מגוף לגוף. אצל אלישע החי מחיה את המת; כאן הגוסס מעביר את כוחותיו לחי. מוטיב משותף, לא מקור. |
| 2.15.40a | yadyu vai preyāt tathaivainaṃ samāpayeyuḥ yathā samāpayitavyo bhavati yathā samāpayitavyo bhavati | ואם ימות – כך יַשְׁלימו אותו, כפי שיש להשלימו, כפי שיש להשלימו. | `וִיהִי נָא פִּי שְׁנַיִם בְּרוּחֲךָ אֵלָי` (מלכים ב ב:ט) | equivalent | לפני הסתלקותו מוסר הרב לתלמידו את רוחו, והתלמיד הוא שמבקש. כאן האב מוסר כוח אחר כוח בנוסחה, והבן עונה "אני שם בי"; שם המסירה בידי שמים ("אִם תִּרְאֶה אֹתִי לֻקָּח"). מוטיב משותף, לא מקור. |

### Parallels index (KSU3)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3.1.6a | atha u khalu indraḥ satyāt eva na iyāya | אבל אִינְדְּרָה לא סר מן האמת, | `לֹא אִישׁ אֵל וִיכַזֵּב וּבֶן אָדָם וְיִתְנֶחָם; הַהוּא אָמַר וְלֹא יַעֲשֶׂה וְדִבֶּר וְלֹא יְקִימֶנָּה` (במדבר כג:יט) | equivalent | האל אינו חוזר בו מדברו. אִינְדְּרָה הבטיח משאלה, ולכן הוא חייב לתת – והוא נותן את עצמו. מוטיב משותף, לא מקור. |
| 3.1.7a | satyam hi indraḥ | שהרי אִינְדְּרָה – אמת. | `וַיהוָה אֱלֹהִים אֱמֶת הוּא אֱלֹהִים חַיִּים` (ירמיהו י:י) | equivalent | האל הוא האמת עצמה; ובאותו פסוק – "אֱלֹהִים חַיִּים", כשם שאִינְדְּרָה יאמר "אותי סגוד כחיים" (3.2.1). מוטיב משותף, לא מקור. |
| 3.1.10a | tri śīrṣāṇam tvāṣṭram ahanam | את בן תְּוַשְׁטָר, בעל שלושת הראשים, הרגתי; | — | equivalent | `שִׁבַּרְתָּ רָאשֵׁי תַנִּינִים עַל-הַמָּיִם` (תהילים עד:יג) – האל המנצח מונה את ריצוץ ראשי המפלצת בין מעשי גבורתו. בתהילים זה שבח לאל; כאן האל עצמו מונה את מעשיו, ואינו מתנצל. מוטיב משותף, לא מקור. |
| 3.1.13a | saḥ yaḥ mām veda na ha vai tasya kena ca karmaṇā lokaḥ mīyate na steyena na bhrūṇahatyayā na mātṛ vadhena na pitṛ vadhena | מי שיודע אותי – בשום מעשה אין עולמו נפגע: לא בגניבה, לא בהריגת עובר, לא ברצח אם, לא ברצח אב; | `וּמַכֵּה אָבִיו וְאִמּוֹ מוֹת יוּמָת` (שמות כא:טו) | divergence | אותם מעשים בדיוק; בתורה הם עוון שאין עליו כפרה, כאן הם אינם פוגעים במי שיודע את אִינְדְּרָה. מוטיב משותף, לא מקור. |
| 3.2.4a | yāvat hi asmin śarīre prāṇaḥ bhavati tāvat āyuḥ | שהרי כל עוד הנשימה בגוף הזה – כל עוד יש חיים. | `כִּי-כָל-עוֹד נִשְׁמָתִי בִי; וְרוּחַ אֱלוֹהַּ בְּאַפִּי` (איוב כז:ג) | equivalent | החיים נמדדים בנשימה שבגוף. באיוב הנשימה היא רוח האל; כאן הנשימה היא האל. מוטיב משותף, לא מקור. |
| 3.8.27a | tad yathā rathasyāreṣu nemir arpitaḥ | כמו שבמרכבה החישוק נתון על החישורים, | `וְהָאוֹפַנִּים יִנָּשְׂאוּ לְעֻמָּתָם כִּי רוּחַ הַחַיָּה בָּאוֹפַנִּים` (יחזקאל א:כ) | equivalent | הגלגל נע מכוח החיות שבו. ביחזקאל החיות אוחזת במרכבת האל; כאן הגלגל עצמו הוא משל לנפש: החישוק על החישורים, החישורים על הטבור. מוטיב משותף, לא מקור. |
| 3.8.32a | eṣa hyeva sādhu karma kārayati taṃ yam ebhyo lokebhya unninīṣate | שהרי היא שגורמת לעשות מעשה טוב את מי שהיא רוצה להעלות מן העולמות האלה; | `פַּלְגֵי-מַיִם לֶב-מֶלֶךְ בְּיַד-יְהוָה; עַל-כָּל-אֲשֶׁר יַחְפֹּץ יַטֶּנּוּ` (משלי כא:א) | equivalent | הכוח העליון מטה את לב האדם לאן שירצה. במשלי זה ריבונות האל על המלך; כאן הנפש הפנימית היא שקובעת את המעשה, הטוב והרע כאחד – ולכן מעשיה אינם מגדילים אותה ואינם מקטינים אותה. מוטיב משותף, לא מקור. |
| 3.8.33a | eṣa u evāsādhu karma kārayati taṃ yam adho ninīṣate | והיא שגורמת לעשות מעשה לא־טוב את מי שהיא רוצה להוריד מטה. | `וַיְחַזֵּק יְהוָה אֶת לֵב פַּרְעֹה וְלֹא שָׁמַע אֲלֵהֶם` (שמות ט:יב) | equivalent | הכוח העליון גורם למעשה הרע של מי שנועד לרדת. בשמות זה עונש למלך מסוים; כאן זה חוק כללי. מוטיב משותף, לא מקור. |

### Parallels index (KSU4)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4.19.7a | taṃ hovācājātaśatruḥ pratilomarūpam eva tan manye yat kṣatriyo brāhmaṇam upanayeta | אמר לו אַגָ'אטַשַׁטְרוּ: "הפוך – נגד־השיער – אני חושב את זה, שקְשַׁטְרִיָּה יקבל בְּרַהְמִין (כתלמיד). | `וּלְאֹם מִלְאֹם יֶאֱמָץ וְרַב יַעֲבֹד צָעִיר` (בראשית כה:כג) | equivalent | היפוך הסדר המקובל בין בכיר לצעיר. בבראשית זו הבטחה לעתיד; כאן המלך עצמו מכריז שהוא עושה דבר הפוך, ועושה אותו. מוטיב משותף, לא מקור. |
