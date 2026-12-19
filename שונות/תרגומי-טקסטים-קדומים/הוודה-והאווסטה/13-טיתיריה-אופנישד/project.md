# 13-טיתיריה-אופנישד – the Taittirīya Upaniṣad, whole (TU1, TU2, TU3)

Part of the Vedic and Avestan corpus (`../corpus.md`); renderings `../renderings.md` (§5.8 for these texts, and the
Kaṭha's precedents §11.7, §11.21); briefs `../translator-brief--vedic.md` + `../translator-brief--upanishads.md`.
Round 9 run 3 (plan: `../../translation-program.md`, "Round 9", run 3; report `../../reports/round-9/run-3.md`).

## Scope
Vallī 1 (śikṣā): phonetics, the combinations, the teacher's prayers, the vyāhṛtis, the parting instruction to the student ('speak the truth … let your mother be a god to you'); vallī 2 (brahmānanda): the sheaths of the self (food, breath, mind, understanding, bliss), 'he desired: may I be many', the measure of bliss; vallī 3 (Bhṛgu): Bhṛgu learns brahman from his father Varuṇa by heat, food as brahman, 'I am food'. Base DCS (`dcs_taittiriya.tsv`; the modern invocation 'śrī gurubhyo namaḥ, hariḥ oṃ' left out by the converter).

Line data: `python3 -I -B ../vedic_tools.py data <KEY>`; the units and line counts: `units`.

## Decisions (Round 9 run 3, the coordinator)
- **Where:** the plan proposed a new corpus of the Upaniṣads; they became projects of this corpus beside the Kaṭha
  (project 8), because one renderings file and one tool (`vedic_tools.py`) bind them, as they bind the Kaṭha.
- **The base** (TITUS, which the plan named for the Kena, the Muṇḍaka, the Kauṣītaki and the AB, has not answered since
  2026-12-14): DCS (CC BY 4.0) or GRETIL (CC BY-NC-SA 4.0), converted by `vedic_tools.py convert` into committed TSVs
  (`../renderings.md` §1).

## Progress log

## TU1 1.1.3a–1.12.15a, TU2 2.1.1a–2.9.8a, TU3 3.1.1a–3.10.57a (Round 9 run 3, translator U, part 2)

### Scope
The whole Taittirīya Upaniṣad (= Taittirīya Āraṇyaka 7–9), 508 DCS lines: `annotated-TU1.rtl.md` (196), `annotated-TU2.rtl.md` (154), `annotated-TU3.rtl.md` (158), one intro per key, `translation--head.rtl.md`; built `translation-TU1/2/3.rtl.md` + `translation.rtl.md`. Headings carry Hume's vallī.anuvāka numbers.

### Sources consulted
- Base: DCS (`../../sources/DCS/dcs_taittiriya.tsv`); TU1 1.1–1.11 analysed text, 1.12 and vallīs 2–3 in sandhi form with DCS's per-word analysis. MW for the hard words.
- Rank 3 (after drafting): Hume 1921 (OCR lines ≈ 16417–17690), quoted from the OCR only.
- Precedents: part 1 of this run (`../renderings.md` §11.36), the Kaṭha (KU2 6.3 = TU 2.8.1–2), RV 10.72.2d, RV 10.129, RV 7.35 (`śáṃ naḥ` `לאושר לנו`), `lexmap` over the whole corpus after drafting.

### Decisions
- **-maya = `העשוי/ה מ־`** (KU2 4.7a precedent), fixed at TU1 1.6.1a and copied: *annarasamaya* `העשוי מטעם המזון`, *annamaya* `העשויה ממזון`, *prāṇamaya* `מנשימה`, *manomaya* `ממחשבה`, *vijñānamaya* `מהבנה`, *ānandamaya* `מעונג`; *rasa* `טעם` (KU2 4.3a).
- **The sheath refrain** (TU2, identical at every copy): *tasmād vā etasmād X-mayād anyo 'ntara ātmā Y-mayaḥ* `מזה, מן העשויה מ־X, אחרת היא הנפש הפנימית, העשויה מ־Y`; *tenaiṣa pūrṇaḥ* `בה מלא זה.`; *sa vā eṣa puruṣavidha eva* `גם זה – כמין־אָדָם הוא;` (`דְּמוּת` reserved); *tasya puruṣavidhatām anvayaṃ puruṣavidhaḥ* `לפי היות (הקודם) כמין־אָדָם – כמין־אָדָם (גם) זה.`; *śiras / dakṣiṇa pakṣa / uttara pakṣa / ātman / puccha pratiṣṭhā* `ראשו / הכנף הימנית / הכנף השמאלית / הנפש (הגו) / הזנב, הבסיס` (the bird-shaped fire altar: `כנף`, not Hume's "side"); *tasyaiṣa eva śārīra ātmā yaḥ pūrvasya* `זו היא נפשו הגופנית – (כמו) של הקודם.`
- **The verse formula** *tad apy eṣa śloko bhavati* = `על כך יש גם בית זה:` (×7); *śloka* `בית` in the whole TU (also *ślokakṛt* `עושה־הבית`), against RV *śloka* `שמע` (a recorded split by sense); `פסוק` stays *ṛc*'s (RV). *tad eṣābhyuktā* `על כך נאמר (הפסוק) הזה:`.
- **The measure of bliss** (TU2 2.8.7–2.8.19): `מאה עונגים של X – הם עונג אחד של Y, וגם של בקי־הוֵדָה שלא הוכה בחשק.`, identical at every rung; DCS splits it over two lines at 2.8.11–12 and 2.8.15–16 (the second half copied byte for byte). *śrotriya* `בקי־הוֵדָה`, *akāmahata* `שלא הוכה בחשק`, *gandharva* `גַּנְדְהַרְוָה`, *ājānaja* `הנולדים מלידה`, *karmadeva* `אֵלֵי־המעשה`.
- **Bhṛgu's refrain** (TU3, identical ×4): `"בלהט בקש להבין את הנֹּסַח; / הלהט – הנֹּסַח."`; `"למד אותי, נכבד, את הנֹּסַח!"` (×5); `הוא התלהט בלהט. / משהתלהט בלהט –` (= the creator's formula at TU2 2.6.9a); `הבין: "X – הנֹּסַח."`; the threefold test `כי מן X, באמת, נולדים היצורים האלה; / ב־X – משנולדו – הם חיים; / אל X הם הולכים ונכנסים.`; *vrata* `תקנה` (RV); the food chant `בעל־מזון, אוכל־מזון הוא נהיה; / גדול הוא נהיה בצאצאים, בבהמות, בזוהר־הנֹּסַח; / גדול בתהילה.`
- **2.6 "he desired: may I be many"**: √*kam* `חשק`, *bahu syām prajāyeya* `"אהיה נא רבים; אוולד נא!"` (not `פרו ורבו`); √*sṛj* `שילח`; the subject `הוא` (brahman, masculine `נֹסַח` in Hebrew – the self would force feminine, AIU). *sat* / *asat* `יֵשׁ` / `אַיִן`; 2.7.1a copies RV 10.72.2d `מן האַיִן נולד היֵשׁ` (`ממנו נולד היֵשׁ`); *anṛta* `אי־הסדר` (RV).
- **1.11 (the commandments)**: imperatives in the 2nd person (`דבר אמת! לֵךְ במשפט!`), the gerundive rule-form `אין להתרשל מן …` / `יש לתת`; *mātṛdevo bhava* `היה (איש) שאמו אֵל לו!` (a bahuvrīhi); √*car* `הלך` (ŚB precedent), pra-√*mad* `התרשל` (KU1's adjective `הפזיז` split by form), *kuśala* `הראוי` (`טוב` gated).
- **The vyāhṛtis** transcribed `בְּהוּר`, `בְּהוּוַס`, `סוּוַר`, `מַהַס` (said as sounds; meanings in the notes); *vyāhṛti* `ביטוי` (AIU *abhivyāhṛtya* `לבטא`); elsewhere *mahas* `רוממות` (RV), *svar* `האור` (RV).
- **Aligned to the corpus by `lexmap`** (pass b): *sāman* `נעימה` (not `מזמור`), *ṛc* `פסוק`, *yajus* `אמרת־הזבח`, *chandas* `משקל`, *kośa* `חבית`, *svara* `קול`, *draviṇa* `נכס`, *sumedhas* `טוב־הדעת`, *yuvan* `צעיר`, √*gup* `נצר`, *stana* `שד`, vi-√*tan* `פרש`, *śam* `לאושר` (RV 7.35), *urukrama* `רחב־הפסיעה`, *prathamaja* `בכור` (RV 1.32), *bhuvana* `הוויה` (RV), *vipaścit* `החכם`, *jyeṣṭha* `הגדול`, *manuṣya* `בני האנוש`, *bhagavant* `נכבד`, √*spṛ* `הציל`, *svāhā* `סְוָאהָא`, *yogakṣema* `רכישה ושמירה` (KU1).
- New: *prāṇa / apāna / vyāna / udāna / samāna* `הנשימה / הנשימה־הנכנסת / הנשימה־המתפשטת / הנשימה־העליונה / הנשימה־המאזנת` (`העולה` is gated); *brahmacārin* `תלמיד־הנֹּסַח`; *brahmavarcasa* `זוהר־הנֹּסַח`; *saṃhitā* `חיבור`, *pūrvarūpa / uttararūpa / sandhi / sandhāna* `הצורה הקודמת / המאוחרת / המפגש / המחבר`; *adhi-* `בעניין`; *anuśāsana* `לימוד`; *pāṅkta* `בן חמישה`; *bhrātṛvya* `בן־דוד`; *parimara* `גסיסה סביב`.
- Names: Bhṛgu `בְּרִיגוּ`, Mahācamasya `מָהָאצַ'מַסְיָה`, Prācīnayogya `פְּרָאצִ'ינַיוֹגְיָה`, Satyavacas Rāthītara `סַטְיַוַצַ'ס רָאתִיטַרָה`, Taponitya Pauruśiṣṭi `טַפּוֹנִיטְיָה פָּאוּרוּשִׁישְׁטִי`, Nāka Maudgalya `נָאקָה מָאוּדְגַּלְיָה`, Triśaṅku `טְרִישַׁנְקוּ`, Atharvan `אַתְהַרְוַן`; Varuṇa `וַרוּנָה` (a father here, noted); Bhaga `בְּהַגָה` (vocative, 1.4.19–21).
- `[היתר שם]` at TU1 1.8.5a: *oṃ śom* is a chant syllable, not Soma.

### Base problems (DCS against Hume 1921)
- TU1 1.4.10a: *annapāne ca sarvadā* ("and food and drink alway") is missing after *vāsāṃsi mama gāvaśca*.
- TU2 2.1.19a: *annād retaḥ, retasaḥ* ("from food, semen; from semen") is missing: DCS has *annāt puruṣaḥ*.
- The peace chant *saha nāv avatu* (TU2 2.1.1–5 = TU3 3.1.1–5) is in DCS at the head of both vallīs; Hume omits it (a liturgical frame). The opening invocation *śrī gurubhyo namaḥ, hariḥ oṃ* was dropped by the converter (coordinator's note); DCS's TU1 numbering starts at 1.1.3.
- DCS slips: TU1 1.1.9a *brahmā asi* (masc.) for *brahma asi*; 1.4.5a *viśruvam* unanalysed; 1.4.9a *cīram* for Hume's *ciram*.
- Nothing else is missing: every sentence of Hume 1.1–3.10 has its DCS line.

### Open decisions for the user
- TU2 2.6.7a: the subject of "he desired" rendered `הוא` (brahman), not the feminine self.
- *śloka* `בית` (TU) against RV `שמע`; *ṛc* `פסוק` (RV) – confirm the split.
- TU1 1.10.1a (Triśaṅku): translated with the commentators' word division, marked `?`.

### Progress log
- Drafted TU1 (196), TU2 (154), TU3 (158) in 12 + 9 + 13 sections, `fill` and `verify` after each file (fixes: `העולה` gate → `הנשימה־העליונה`; `אדם` gate ×1; `אֶל` trap ×1; the Soma name rule → `[היתר שם]`).
- TU3 3.1–3.9 drafted from one template (the repeated Bhṛgu and food sequences), then checked line by line against DCS.
- Pass (a): every negation, the gerundives of rule and the optatives of 1.11 and 3.7–3.10 checked; two placeholder parallels (no verse) removed before saving.
- Pass (b): `lexmap` TU against the corpus – 20 alignments (listed above); repeated lines identical (verify lists one justified difference, TU3 3.10.11a / 3.10.56a `למי שיודע כך` / `– מי שיודע כך`, the dative of the context).
- Pass (c): the built files read through.
- `check_bible_quotes.py`: two misquotations fixed (Deut 10:19 `וַאֲהַבְתֶּם`, Ps 38:5 `עֲוֹנֹתַי`), then 0; `verify TU1 TU2 TU3 --strict`: 0 problems.

### The text on its own terms
- The Vedic school: the teacher's blessing, phonetics as a sacred discipline, a teacher's prayer for students "as waters run downhill" (TU1 1.1–1.4).
- The "great combinations": world, lights, knowledge, offspring and the mouth are all built like a sandhi of two words (TU1 1.3).
- The four utterances *bhūr bhuvaḥ suvar mahaḥ* mapped onto worlds, lights, Vedas and breaths (TU1 1.5).
- The parting instruction: "speak the truth, walk in dharma", "let your mother be a god to you", and how to give (with faith, plenty, modesty, fear, agreement) (TU1 1.11).
- From the self, the five elements, plants, food and man; and the five selves one inside the other, each a bird-shaped altar (TU2 2.1–2.5).
- "He desired: may I be many", heat, emission, entry into what he emitted; being from non-being; the world as *sat* + *tyat* = *satya* (TU2 2.6–2.7).
- Fear of the "second"; the scale of bliss from a rich youth to brahman, and the desireless Vedic scholar already at every rung (TU2 2.7–2.8).
- Freedom from remorse: "why did I not do the good, why did I do the evil?" (TU2 2.9).
- A son taught by his father not with words but with heat, five times (TU3 3.1–3.6); food rules as the ethics of a world of eaters and eaten, hospitality first (TU3 3.7–3.10).
- The closing ecstatic chant: "I am food! I am food-eater! … I, the food, eat the eater of food!" (TU3 3.10.46–54).

### Key parallels
- [equivalent] TU1 1.11.2a – Zech 8:16 `דַּבְּרוּ אֱמֶת`; [equivalent] 1.11.3a – Mic 6:8.
- [divergence] TU1 1.11.12a – Ex 20:11 `כַּבֵּד אֶת אָבִיךָ וְאֶת אִמֶּךָ`, with Lev 19:3 [equivalent] (mother first, as in the Upaniṣad); here the parents are "a god".
- [equivalent] TU1 1.11.15a – Deut 10:19 (the stranger); TU3 3.10.1a – Job 31:32 (the guest).
- [divergence] TU2 2.6.8a – Gen 1:28 `פְּרוּ וּרְבוּ`: the One wishes to be many himself.
- [divergence] TU2 2.7.1a – Gen 1:2; with RV 10.72.2d (the same formula) and RV 10.129.1a (its denial).
- [divergence] TU2 2.1.19a – Gen 2:7: man from food, not from dust.
- [equivalent] TU2 2.2.4a – Gen 3:19; TU3 3.1.11a – Eccl 3:20 ("all goes to one place").
- [divergence] TU3 3.1.6a – Prov 1:8, the father as teacher (who here does not teach in words).

### Proposals for the shared renderings
| Source | Hebrew | Note |
|---|---|---|
| *-maya* | `העשוי/ה מ־` | KU2 precedent; the five selves |
| *tad apy eṣa śloko bhavati* | `על כך יש גם בית זה:` | new formula (TU, also KSU?) |
| *śloka* (verse) | `בית` | split from RV `שמע` |
| *ṛc* / *sāman* / *yajus* | `פסוק` / `נעימה` / `אמרת־הזבח` | RV precedents |
| *rasa* | `טעם` | KU2 |
| *puruṣavidha* | `כמין־אָדָם` | `דְּמוּת` reserved |
| *tapasā brahma vijijñāsasva / tapo brahmeti* | `בלהט בקש להבין את הנֹּסַח; / הלהט – הנֹּסַח.` | TU3 refrain |
| *sa tapo 'tapyata* | `הוא התלהט בלהט.` | creator / Bhṛgu |
| *vyāhṛti*; *bhūḥ bhuvaḥ suvar mahaḥ* | `ביטוי`; `בְּהוּר בְּהוּוַס סוּוַר מַהַס` | transcribed as sounds |
| *vyāna / udāna / samāna* | `הנשימה־המתפשטת / ־העליונה / ־המאזנת` | with *apāna* `הנשימה־הנכנסת` |
| *brahmacārin* / *brahmavarcasa* | `תלמיד־הנֹּסַח` / `זוהר־הנֹּסַח` | |
| *ānanda* (and the measure formula) | `עונג`; `מאה עונגים של X – הם עונג אחד של Y` | §5.8 |
| *anṛta* | `אי־הסדר` | RV |
| *vrata* | `תקנה` | RV |
| *śrī* | `הצלחה` (`שפע` by sense, 1.11.21a) | AB |
| ISA revision | *sambhūti* / *sambhava* `היווצרות` (was `הוויה`, which is RV *bhuvana*'s) | applied in project 16 |

### Lessons for the guidelines
- In a text of long refrains, a templated draft (one generator for TU3's five Bhṛgu rounds and three food rules) keeps the repeats byte-identical; then read each generated line against the base once.
- `lexmap` after drafting found 20 words whose Rigveda Hebrew differed (the three Vedas' names among them): the first new Upaniṣad to name the Vedas needs the RV's ritual vocabulary in its brief.

## Parallels index
