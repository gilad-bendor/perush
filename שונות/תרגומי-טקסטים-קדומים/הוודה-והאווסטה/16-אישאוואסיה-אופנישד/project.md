# 16-אישאוואסיה-אופנישד – the Īśā (Īśāvāsya) Upaniṣad, whole (Kāṇva recension) (ISA)

Part of the Vedic and Avestan corpus (`../corpus.md`); renderings `../renderings.md` (§5.8 for these texts, and the
Kaṭha's precedents §11.7, §11.21); briefs `../translator-brief--vedic.md` + `../translator-brief--upanishads.md`.
Round 9 run 3 (plan: `../../translation-program.md`, "Round 9", run 3; report `../../reports/round-9/run-3.md`).

## Scope
Eighteen verses: 'all this is to be dwelt in by the Lord', the one that runs while standing still, knowledge and ignorance, becoming and non-becoming, the golden lid on the face of truth, the closing prayer of the dying to the fire. Base GRETIL (the bold root verses in Śaṅkara's commentary; `gretil_isa.tsv`).

Line data: `python3 -I -B ../vedic_tools.py data <KEY>`; the units and line counts: `units`.

## Decisions (Round 9 run 3, the coordinator)
- **Where:** the plan proposed a new corpus of the Upaniṣads; they became projects of this corpus beside the Kaṭha
  (project 8), because one renderings file and one tool (`vedic_tools.py`) bind them, as they bind the Kaṭha.
- **The base** (TITUS, which the plan named for the Kena, the Muṇḍaka, the Kauṣītaki and the AB, has not answered since
  2026-12-14): DCS (CC BY 4.0) or GRETIL (CC BY-NC-SA 4.0), converted by `vedic_tools.py convert` into committed TSVs
  (`../renderings.md` §1).

## Progress log

## ISA 1a–18b (Round 9 run 3, translator U, part 1)

### Scope
The whole Īśā Upaniṣad (Kāṇva; = Vājasaneyi Saṃhitā 40), 18 verses = 36 half-verse lines: `annotated-ISA.rtl.md`, `translation--intro-ISA.rtl.md`, `translation--head.rtl.md`; built `translation-ISA.rtl.md` + `translation.rtl.md`. Labels = Hume's verse numbers.

### Sources consulted
- Base: GRETIL (`../../sources/GRETIL/gretil_isa.tsv`), no morphology: every word parsed with MW (`mw`: *vāsya*, *īś*, *anej-*, *upa-√ās* …).
- Rank 3 (after drafting): Hume 1921 (OCR lines ≈ 22225–22460), from the OCR only.
- Precedents: the Kaṭha (KU1 1.3b, KU2 4.1a), the Kena and the Aitareya (this run), RV Books 2, 3, 7 (`lexmap`).

### Decisions
- *īś* (the Lord) `השליט` (the root of √*īś* `שולט`, RV); not `ה'`, `אֱלֹהִים` or `אדון` (*páti*'s; KU2's *īśāna* `אדון` is another word). *vāsya* `יש לעטוף` (MW "to be covered or enveloped, ĪśUp."); the alternative "to be dwelt in" in the note.
- √*gṛdh* `חמד` – the natural Hebrew, a real hidden echo, tagged [equivalent] Ex 20:13 `לֹא תַחְמֹד`.
- *vidyā* / *avidyā* `ידיעה` / `אי־הידיעה` (KU); *sambhūti* / *sambhava* `היווצרות`, *asambhūti* / *asambhava* `אי־היווצרות` (`התהווה` is *sám √vṛt*'s, `הוויה` RV *bhuvana*'s – changed from `הוויה` at part 2; `הִוָּוּת` was rejected because its plene form reads `הַוּוֹת` "ruin"); *vināśa* `כיליון`.
- *kavi* `משורר` (renderings §5.1), *manīṣin* `בעל־התבונה` (RV), *paribhū* `הסובב`, *svayambhū* `הקיים־מעצמו` (KU2 4.1a), vi-√*dhā* `חילק`.
- *asurya* `של האַסוּרָה` (*ásura* §5.1; Hume's variant *a-sūrya* "sunless" in the note); 3a copies KU1 1.3b's structure (`…, באמת, העולמות ההם`).
- √*ej* `רוטט` (RV), *pūṣan* `פּוּשָׁן`, *yama* (16a) `יָמָה` – the name, as §3.1 requires (Hume "Controller", noted), *prājāpatya* `בן פְּרַגָ'אפַּתִי`, *raśmi* `מיתר` (RV: the sun's cords).
- *hiraṇmaya pātra* `כלי של זהב`; *mukha* "face" `פנים` (AIU's "mouth" `פה`: split by sense); *apihita* `נסתר`; *satyadharma* `מי שמשפטו אמת` (*dharma* `משפט`, KU).
- *anila* `הנושב` (`רוח` is reserved for *vāta / vāyu*); *bhasmānta* `שסופה אפר`; *kratu* `רצון`, √*smṛ* `זכר`, *om* `אוֹם`.
- 18a–b (= RV 1.189.1): *vayuna* `מנהג`, *supatha* `שביל טוב`, *enas* `עוון`, *namas* `קידה`, √*vidh* `נכבד`, √*yu* `הסיר` (RV precedents).

### Base problems (GRETIL against Hume 1921)
- No gap and no commentary in the base (all 18 verses, as Hume).
- Typing slips in the GRETIL root text (translated by the intended reading, noted): 8b *yāthātathyator 'thān* (= *yāthātathyato 'rthān*), 9b *ya uvidyāyāṃ* (= *ya u vidyāyāṃ*), 10a *vidyayān yad* (= *vidyayā 'nyad*).

### Open decisions for the user
- 4b *apaḥ*: "the waters" or "actions" (Hume) – the unaccented text allows both; `המים (?)`.
- 16a *yama*: the name Yama (the tool's rule) or "controller" (Hume).
- 10a: the instrumental (`בידיעה … באי־הידיעה`) translated as such, against Hume's "other than".

### Progress log
- Drafted 36/36 in five sections; `fill`, `verify ISA` (gate: `(אדם)` → `(איש)`; trap: `אֶל`); a placeholder parallel and a guessed Kaṭha wording found in pass (a) and removed.
- Pass (b): `lexmap` alignment: √*ej* `זע` → `רוטט`, *manīṣin* → `בעל־התבונה`, *śāśvata* → `התמידיות`, √*yu* → `הסר`; 13b = 10b identical; 12a–b, 14b follow 9a–b, 11b.
- Pass (c): `הִוָּוּת` → `היווצרות` (plene reading).
- `check_bible_quotes.py`: 0; `verify ISA --strict`: 0 problems.

### The text on its own terms
- Enjoyment through renunciation, and no coveting (1a–b): the ethics follows from the world being "wrapped in the Ruler".
- Action allowed, a hundred years of it, if the deed does not "stick" (2a–b).
- The paradoxical One: unmoving and faster than mind, far and near, inside and outside (4a–5b).
- Seeing all beings in the self and the self in all beings: no delusion, no grief (6a–7b).
- Two symmetrical darknesses, of ignorance and of (partial) knowledge, and their union that crosses death (9a–14b).
- A dying man's prayer to the sun: the golden lid on truth's face; "that person yonder – I am he"; breath to the wind, body to ashes; "Purpose, remember the deed" (15a–17b).
- The text ends with a Rigveda verse to Agni (18a–b = RV 1.189.1), the cremation fire.

### Key parallels
- [equivalent] 1a – Jer 23:24 `הֲלוֹא אֶת הַשָּׁמַיִם וְאֶת הָאָרֶץ אֲנִי מָלֵא`.
- [equivalent] 1b – Ex 20:13 `לֹא תַחְמֹד` (√*gṛdh*: a real hidden echo, kept and tagged).
- [equivalent] 5a – Jer 23:23 `הַאֱלֹהֵי מִקָּרֹב אָנִי … וְלֹא אֱלֹהֵי מֵרָחֹק`; [equivalent] 5b – Ps 139:7.
- [divergence] 15a – Ex 33:20, the hidden face: here the dying man asks that it be uncovered.
- [equivalent] 17a – Gen 3:19 and Eccl 12:7: the body to dust / ashes, the breath to the wind / God.

### Proposals for the shared renderings
| Source | Hebrew | Note |
|---|---|---|
| *īś*, *īśa* (the Lord) | `השליט` | never `ה'` / `אֱלֹהִים`; √*īś* `שולט` |
| √*gṛdh* | `חמד` | [equivalent] Ex 20:13 |
| *sambhūti*, *sambhava* / *a-* | `היווצרות` / `אי־היווצרות` | |
| *vināśa* | `כיליון` | |
| *svayambhū* | `הקיים־מעצמו` | KU2 |
| *kavi* | `משורר` | §5.1 |
| *anila* | `הנושב` | `רוח` reserved |
| √*ej* / *anejat* | `רוטט` / `אינו רוטט` | RV |
| *ātmahan* | `ההורגים את נפשם` | |

### Lessons for the guidelines
- A GRETIL root text extracted from bold type keeps typing slips of sandhi (*uvidyāyāṃ*): parse each word against MW, and note every slip in the entry rather than "correcting" the base.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (ISA)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1a | īśā vāsyam idaṃ sarvaṃ yat kiñca jagatyāṃ jagat | בשליט יש לעטוף את כל זה – כל מה שנע בעולם הנע; | `הֲלוֹא אֶת הַשָּׁמַיִם וְאֶת הָאָרֶץ אֲנִי מָלֵא` (ירמיהו כג:כד) | equivalent | האל ממלא את הכל. כאן "השליט" עוטף את הכל, והעיקר הוא בחצי השני של הבית: ההנאה מן העולם דרך הוויתור עליו. *īś* מתורגם `השליט` (שורש הפועל √*īś* `שולט` בריגוודה), לא `ה'` ולא `אֱלֹהִים` (`../translator-brief--upanishads.md` §4). הודו הקדומה לא באה במגע עם ישראל: מוטיב משותף (העליון הממלא / העוטף את הכל), לא מקור. |
| 1b | tena tyaktena bhuñjīthā mā gṛdhaḥ kasya sviddhanam | בזה שוויתרת עליו – תיהנה; אל תחמוד את הונו של איש. | `לֹא תַחְמֹד בֵּית רֵעֶךָ` (שמות כ:יג) | equivalent | √*gr̥dh* "לחמוד, להתאוות" היא המלה הטבעית שהעברית אומרת בה את זה, ולכן `תחמוד` (הד אמיתי, לא מומצא). ההבדל: בעשרת הדברות האיסור הוא חלק מחוק חברתי; כאן הוא תוצאה של ידיעה – אם הכל עטוף בשליט, אין "שלי" ו"שלו". מוטיב משותף (איסור החמדה), לא מקור. |
| 5a | tad ejati tan naijati tad dūre tad v antike | הוא רוטט, הוא אינו רוטט; הוא רחוק, והוא קרוב; | `הַאֱלֹהֵי מִקָּרֹב אָנִי נְאֻם יְהוָה: וְלֹא אֱלֹהֵי מֵרָחֹק` (ירמיהו כג:כג) | equivalent | הקרוב והרחוק גם יחד. בירמיהו זו שאלה רטורית של אל המדבר; כאן הוא "זה", שאינו מדבר. מוטיב משותף, לא מקור. |
| 5b | tad antar asya sarvasya tad u sarvasyāsya bāhyataḥ | הוא בתוך כל זה, והוא מחוץ לכל זה. | — | equivalent | `אָנָה אֵלֵךְ מֵרוּחֶךָ; וְאָנָה מִפָּנֶיךָ אֶבְרָח` (תהילים קלט:ז) – הנוכחות שאין ממנה מנוס. מוטיב משותף, לא מקור. |
| 8b | kavir manīṣī paribhūḥ svayambhūr yāthātathyator 'thān vyadadhāc chāśvatībhyaḥ samābhyaḥ | משורר, בעל־התבונה, הסובב, הקיים־מעצמו – כראוי חילק את הדברים לשנים התמידיות. | — | divergence | `עָשָׂה יָרֵחַ לְמוֹעֲדִים` (תהילים קד:יט) – מי שמסדר את הזמנים. אבל ה"קיים־מעצמו" אינו עומד מחוץ לעולם ועושה אותו: הוא "מקיף" אותו. מוטיב משותף (מסדר השנים), לא מקור. |
| 15a | hiraṇmayena pātreṇa satyasyāpihitaṃ mukham | בכלי של זהב נסתרות פני האמת. | `וַיֹּאמֶר לֹא תוּכַל לִרְאֹת אֶת פָּנָי: כִּי לֹא יִרְאַנִי הָאָדָם וָחָי` (שמות לג:כ) | divergence | פנים שמוסתרות מן הרואה. בשמות האל מסתיר את פניו כדי שהאדם יחיה; כאן הגוסס מבקש שהמכסה יוסר, כדי שיראה – ויתאחד (16b). מוטיב משותף (הפנים המוסתרות), לא מקור. |
| 17a | vāyur anilam amṛtam athedaṃ bhasmāntaṃ śarīram | הרוח – אל הנושב בן־האלמוות; וזו – הגוויה שסופה אפר. | `כִּי עָפָר אַתָּה וְאֶל עָפָר תָּשׁוּב` (בראשית ג:יט) | equivalent | הגוף שב אל חומרו: במקרא (קבורה) – לעפר; כאן (שריפה) – לאפר. וההבדל העיקרי: כאן הנשימה ממשיכה, "אל הנושב בן־האלמוות"; השווה `וְהָרוּחַ תָּשׁוּב אֶל הָאֱלֹהִים אֲשֶׁר נְתָנָהּ` (קוהלת יב:ז). מוטיב משותף, לא מקור; השווה ריגוודה 10.16 (`../5-יאמה-והמתים/`). |
