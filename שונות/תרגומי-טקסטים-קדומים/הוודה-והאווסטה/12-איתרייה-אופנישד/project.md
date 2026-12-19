# 12-איתרייה-אופנישד – the Aitareya Upaniṣad, whole (AIU)

Part of the Vedic and Avestan corpus (`../corpus.md`); renderings `../renderings.md` (§5.8 for these texts, and the
Kaṭha's precedents §11.7, §11.21); briefs `../translator-brief--vedic.md` + `../translator-brief--upanishads.md`.
Round 9 run 3 (plan: `../../translation-program.md`, "Round 9", run 3; report `../../reports/round-9/run-3.md`).

## Scope
The self alone in the beginning creates the worlds and the cosmic man, from whose limbs the gods come out; they enter man as his faculties; food flees and is caught by the breath; the self enters by the suture of the skull; the three births; 'consciousness is brahman'. Base DCS (`dcs_aitareya_up.tsv`; DCS divides 1.1–3, 2.1–6, 3.1–4).

Line data: `python3 -I -B ../vedic_tools.py data <KEY>`; the units and line counts: `units`.

## Decisions (Round 9 run 3, the coordinator)
- **Where:** the plan proposed a new corpus of the Upaniṣads; they became projects of this corpus beside the Kaṭha
  (project 8), because one renderings file and one tool (`vedic_tools.py`) bind them, as they bind the Kaṭha.
- **The base** (TITUS, which the plan named for the Kena, the Muṇḍaka, the Kauṣītaki and the AB, has not answered since
  2026-12-14): DCS (CC BY 4.0) or GRETIL (CC BY-NC-SA 4.0), converted by `vedic_tools.py convert` into committed TSVs
  (`../renderings.md` §1).

## Progress log

## AIU 1.1.1a–3.4.1a (Round 9 run 3, translator U, part 1; the run's first translator)

### Scope
The whole Aitareya Upaniṣad (= Aitareya Āraṇyaka 2.4–2.6), 141 DCS lines: `annotated-AIU.rtl.md`, `translation--intro-AIU.rtl.md`, `translation--head.rtl.md`; built `translation-AIU.rtl.md` + `translation.rtl.md`. Section headings carry Hume's numbering in brackets (Hume 1.1–1.3 = DCS 1.1–1.3; Hume's "Fourth Khaṇḍa" = DCS 2.1–2.6; "Fifth" = DCS 3.1–3.4).

### Sources consulted
- Base: DCS (`../../sources/DCS/dcs_aitareya_up.tsv`, via `vedic_tools.py data AIU`), its lemma and morphology checked against MW (`mw`) where a form carries a tense, a parallel or a gate.
- Dictionaries: Monier-Williams (`mw`): *vidṛti*, *nāndana*, *tatama*, *āvasatha*, *jāruja*, *upa-√ās*, *√mūrch*, *ava-√sṛj*.
- Rank 3 (after drafting): Hume 1921 (`../../sources/Archive-org--PD-translations/Hume-1921--Upanishads_djvu.txt`, lines ≈ 17711–18176), quoted from the OCR only. Olivelle 1998 not in the folder and not quoted.
- Precedents: the Kaṭha (KU1, KU2), AB 7.13–18, RV 10.90 and RV 10.129 (project 1), ŚB 1.2.3 (project 4), `lexmap` over the corpus.

### Decisions
(The renderings fixed for the run – binding for the later parts; they are repeated in "Proposals" below.)
- **upa-√ās = `סגד (ל־X כ־Y)`** – "venerate X as Y": the Kaṭha's precedent (KU2 5.3b `סוגדים`); the object with `ל־`, the name under which one venerates (*iti*) with `כ־` (`כ"נפש" אנו סוגדים (לו)`, AIU 3.1.2a; KENA 1.8a–1.12a `לא זה שסוגדים לו כ"זה"`; KENA 4.11a `כ"ערגת־ההוא" יש לסגוד לו`; ISA 9a/12a `הסוגדים לאי־הידיעה`). Rejected: `הִתְבּוֹנֵן` / "contemplate" (loses MW's first senses "sit near, wait upon, honour, worship"; the meditative sense is carried by "as"), `עָבַד` and `הִשְׁתַּחֲוָה` (the Bible's worship verbs).
- *ātmán* `נֶפֶשׁ` confirmed (MW "breath; soul, self"; the Kaṭha); the Hebrew is feminine, so the self as the creator of AIU 1 takes feminine verbs ("היא הרהרה", "היא שילחה"), said in the file's header and intro. Rejected: switching to `עצמי` (renderings §5.8 "not").
- √*sṛj* `שִׁלַּח` confirmed for the creation of AIU 1 (`אשלחה עתה עולמות`, `היא שילחה`, `משולחים`, and vi-√*sṛj* of semen `מלשלח`, 1.3.26a): MW "let go, emit, send forth"; the root ברא stays reserved. *agre* `בַּתְּחִלָּה`.
- √*īkṣ* in the formula *sa aikṣata* = `הרהר` (AB 7.16.2e precedent); the Kaṭha's `הביט` (KU2 4.1b) is the visual sense – a split by sense.
- The cosmic powers of AIU 1.1–1.2 (*agni*, *vāyu*, *āditya*, *candramas*) are rendered as things (`אש`, `רוח`, `שמש`, `ירח`), although the text calls them *devatāḥ*: they stand in one list with the quarters, the plants and the waters (renderings §3.2, §5.8). In the Kena, where they speak, the names (`אַגְנִי`, `וָאיוּ`).
- *āditya* (the sun) `שמש`, shared with *sū́rya* (a recorded split); *ambhas* and *ap* both `מים` (§5.1's shared word, kept even in 1.1.3a's list of four worlds, as the Sanskrit near-synonymy); *mara* (the world of the dying) `מיתה`, against *mṛtyú* `מָוֶת`.
- abhi-√*tap* `ליהט` (the root of *tápas* `לַהַט`), not "brooded" (Hume) and never a verb of רחף (Gen 1:2's `מְרַחֶפֶת` in the apparatus, [divergence]). √*mūrch* caus. `גיבש`, *mūrti* `גוש`; nir-√*bhid* `נבקע`; *śarīra-bheda* `בקיעת הגוויה` (the same root).
- *apāna* `הנשימה־הנכנסת` (KU2 5.3a) – Hume "out-breath"; here it is the breath that swallows the food (1.3.27–28).
- *devatā* `אֵלִים` (AB 7.16 precedent); *āyatana* `מעון` (not `מִשְׁכָּן`); pra-√*jñā* "find out" `אִתֵּר`; *pratiṣṭhā* `בסיס`, *pratiṣṭhita* `מבוסס`, prati-√*sthā* `התבסס`; *gó* (fem. in DCS) `פרה`; *su-kṛta* `עשוי היטב`; √*grah* `אחז` (the food sequence), ritual *gṛhyate* `נלקחת` (split by sense); *vidṛti* `הקרע` (vi-√*dṝ* `קרע`); *nāndana* `מקום העונג` (*ānanda* `עונג`); *āvasatha* `מקום לינה`; *svapna* `שינה`.
- *prajñāna* / *prajñā* `בינה` (KU precedent `בבינה`), *prajña* `נבון`; *manīṣā* `תבונה` (RV), *mati* `רעיון`, *dhṛti* `עמידה`, *jūti* `המרצה` (RV), *medhā* `דעת`, *saṃjñāna* `הכרה`, *ājñāna* `קליטה`, *saṃkalpa* `כוונה`, *smṛti* `זיכרון`, *vaśa* `שליטה`; *mahābhūta* `היסודות הגדולים` (split from *bhūtá* `יצורים`).
- *Brahmā* (3.3.1a, masc.) `בְּרַהְמָא`; *Idandra* `אִידַנְדְּרָה`; Vāmadeva `וָאמַדֵּוָה`.
- *vayo-gata* `באה בימים` – the natural Hebrew idiom, tagged [equivalent] Gen 24:1 (split from RV *váyas* `מרץ`).

### Base problems (DCS against Hume 1921)
- 3.4.1a: the closing repetition *samabhavat* and *ity om* (Hume 5.4 "– yea, became [immortal]! Thus! Om!") are not in DCS (2.6.1a keeps its repetition). Noted in the entry; not filled.
- 2.1.3a: DCS *strīṇām* (gen. pl.) where Hume's text has *striyām* (loc. sg.); translated as the base, noted.
- 1.2.20a: *ava ābhyām abhiprajānīhi* – Hume follows Böhtlingk's *api prajānīhi*; the Hebrew `גם` follows the emendation (noted).
- 2.5.1a: DCS tags *mā* "me" as the prohibitive particle – a lemma slip (noted).
- 2.5.2a: a DCS line holding only *iti* (the end of the quotation).
- No other gap: every sentence of Hume 1.1–5.4 has its DCS line.

### Open decisions for the user
- The feminine Hebrew of the creating self (`היא הרהרה`) – forced by `נֶפֶשׁ`; the alternative is a masculine construction (`הנפש – הוא הרהר`), ungrammatical in Hebrew.
- 1.3.39a *brahma tatamam*: `הנֹּסַח המתפשט ביותר (?)` follows the commentator (*vyāpta-tama*); Hume "veriest", MW "just that".
- 1.3.6a–1.3.27a: the one who tries to seize the food is not named; the Hebrew uses masculine verbs (the man, as Śaṅkara), against the feminine self.

### Progress log
- Drafted 141/141 lines in nine sections, saved and `fill`ed per section, `verify AIU` after each (trap fixes: `הָאֵלֶּה`, `אֶל`, `לְאֵיזֶה אֵל`, `שְׁמוֹת`).
- Pass (a) fidelity: every negation, the conditionals of 1.3.8a ff., the absolutives and the passives checked; 1.1.14a's draft carried a non-existent Bible quotation – removed.
- Pass (b) consistency (`lexmap` over AIU/KENA/ISA against the corpus): √*miṣ* `ממצמץ` → `מעפעף` (RV), *prajñāna* `תבונה` → `בינה` (since `תבונה` is RV *manīṣā*), *mati* / *dhṛti* / *jūti* aligned to RV, √*dī* `עפתי` → `דאיתי` (RV), vy-ā-√*kṛ* `מבארים` → `מפרקים` (`ביאר` is vy-ā-√*cakṣ*'s).
- Pass (c) Hebrew: the generated file read through.
- `check_bible_quotes.py` on the annotated, intro and built files: 0 problems; `verify AIU --strict`: 0 problems.

### The text on its own terms
- The self alone "in the beginning", with "no other thing blinking": creation is emission from a self, not making by an outside maker (1.1.1a–1.1.3a).
- A four-storey cosmos: water above the sky, the rays (the air), the earth of the dying, the waters below (1.1.3a–1.1.8a).
- The cosmic man drawn from the waters and heated till he splits "like an egg": organ → faculty → god, eight times (1.1.10a–1.1.35a); the inverse of RV 10.90.13–14, which it reworks.
- The gods fall into the surging sea, hungry and thirsty, reject a cow and a horse and accept man: "well made!" (1.2.1a–1.2.11a); then each enters its organ (1.2.12a–1.2.19a) – the world in man.
- Hunger and thirst get a share in every god's oblation: a ritual aetiology (1.2.20a–1.2.22a).
- Food that flees, and cannot be caught by speech, sight or thought – only the in-going breath swallows it: humour with a theory of eating (1.3.5a–1.3.30a).
- "If all this is done without me – who am I?": the self enters by the skull's suture (1.3.31a–1.3.37b), with three deictic "this is a lodging" lines that need the teacher's pointing finger.
- Idandra "It-seer" = Indra, "for the gods love the indirect" (1.3.40a–1.3.43b): the great god becomes a nickname of the self.
- The three births: as semen, as a child, and after death (2.1.1a–2.4.4a), with the mother "to be nourished"; a Rigveda verse (4.27.1) re-read as the embryo's memory (2.5.1a).
- Sixteen operations of the mind as "names of *prajñāna*", and "*prajñāna* is *brahman*" (3.2.2a–3.3.10a).

### Key parallels
- [equivalent] 1.1.1a – Gen 1:1, "in the beginning" before the world (`בַּתְּחִלָּה`, not `בְּרֵאשִׁית`); the self is the world, not its maker.
- [divergence] 1.1.10a – Gen 2:7, man formed from matter: from water, a cosmic man whose limbs give the gods.
- [divergence] 1.1.11a – Gen 1:2 `מְרַחֶפֶת`: heat (*tapas*), not hovering; Hume's "brooded" reproduces the traditional reading of the Hebrew.
- [divergence] 1.1.16a – Gen 2:7 `וַיִּפַּח בְּאַפָּיו`: the breath comes out of the nostrils into the world, not into them from God.
- [divergence] 1.2.4a – Gen 2:19–20: animals brought one by one and rejected until man / a fit partner is found.
- [equivalent] 1.2.9a – Gen 1:31, the made thing judged "well made".
- [divergence] 2.4.3a – Gen 3:19: the departing self "is born again", not returned to dust.

### Proposals for the shared renderings
(For renderings §5.8 / §11; the later parts of the run follow them.)
| Source | Hebrew | Note |
|---|---|---|
| upa-√*ās* | `סגד (ל־X כ־Y)`; gerundive `יש לסגוד לו` | the open row of §5.8; KU2 precedent |
| *ātmán* | `נֶפֶשׁ` (feminine agreement; the reflexive `עצמו` by sense) | confirmed |
| *bráhman* (n.) / *Brahmā* | `נֹסַח` / `בְּרַהְמָא` | confirmed |
| the faculties | *mánas* `מחשבה`, *vā́c* `דיבור`, *cákṣus* `ראייה` (pl. "eyes" `העיניים`), *śrótra* `שמיעה`, *prāṇá* `נשימה`, *apāna* `הנשימה־הנכנסת`; organs `פה`, `נחיריים`, `עיניים`, `אוזניים`, `עור`, `לב`, `טבור`, `אבר־הזכר` | confirmed / new |
| √*sṛj*, vi-√*sṛj* | `שִׁלַּח` (`אשלחה`, `משולח`) | confirmed for the creation of the worlds |
| √*īkṣ* (*sa aikṣata*) | `הרהר` | AB precedent; `הביט` only for looking |
| √*tap*, abhi-√*tap* | `ליהט` | the root of *tápas* `להט` |
| *devatā* | `אֵלִים` | AB precedent |
| *agni / vāyu / āditya / candramas* as cosmic powers | `אש` / `רוח` / `שמש` / `ירח`; as speaking gods `אַגְנִי` / `וָאיוּ` | §5.8 applied |
| *prajñāna*, *prajñā* / *prajña* | `בינה` / `נבון` | AIU 3; *manīṣā* keeps `תבונה` |
| *pratiṣṭhā* / *pratiṣṭhita* / prati-√*sthā* | `בסיס` / `מבוסס` / `התבסס` | |
| *āyatana* | `מעון` | not `מִשְׁכָּן` |
| *svarga loka* | `עולם האור` | KU precedent |
| *kāma* | `חשק` (pl. `החשקים`) | §5.1 |
| *amṛta* adj. / *amṛtatva* | `בן־אלמוות` / `אלמוות` | KU |
| *janman* | `לידה` | |
| *pāpman* | `חטא` | prose (AB precedent) |
| *vidyut* | `ברק` | |
| names | Idandra `אִידַנְדְּרָה`, Vāmadeva `וָאמַדֵּוָה`, Brahmā `בְּרַהְמָא` | |

### Lessons for the guidelines
- A Hebrew noun of the other gender than the source (*ātmán* m. → `נפש` f.) changes every verb of a creation story: decide the agreement once, say it in the header and the intro.
- `lexmap` over a new text against the whole corpus caught five lemmas whose Rigveda Hebrew differed from the draft (√*miṣ*, *manīṣā*, *mati*, *dhṛti*, √*dī*): run it after the first section, not only at the end.

## Parallels index
