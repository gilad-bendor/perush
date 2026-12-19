# 11-איתרייה-ברהמנה-טקס-המלכות – the Aitareya Brāhmaṇa, pañcikās 7–8, whole (the royal consecration) (AB7.1-12, AB7, AB7.19-34, AB8)

Part of the Vedic and Avestan corpus (`../corpus.md`); renderings `../renderings.md` (§5.8 for these texts, and the
Kaṭha's precedents §11.7, §11.21); briefs `../translator-brief--vedic.md` + `../translator-brief--upanishads.md`.
Round 9 run 3 (plan: `../../translation-program.md`, "Round 9", run 3; report `../../reports/round-9/run-3.md`).

## Scope
The Ṛgvedic Brāhmaṇa's two books on the king: 7.1–12 the division of the victim and the sacrificer's duties (the agnihotra of the absent sacrificer, the expiations); 7.13–18 Śunaḥśepa (translated in Round 5 run 1 from TITUS, moved here from `../4-העקדה/`, which embeds it); 7.19–34 the king's sacrifice: the brahman and the kṣatra, the king's drink instead of soma (the nyagrodha), the oath; 8 the stotras and śastras of the king's soma day, the punarabhiṣeka, Indra's great anointing (aindra mahābhiṣeka) and the kings anointed with it, the purohita. Base DCS (`../../sources/DCS/dcs_ab_7.tsv`, `dcs_ab_8.tsv`); rank 3 Keith 1920 (HOS 25).

Line data: `python3 -I -B ../vedic_tools.py data <KEY>`; the units and line counts: `units`.

## Decisions (Round 9 run 3, the coordinator)
- **Where:** the plan proposed a new corpus of the Upaniṣads; they became projects of this corpus beside the Kaṭha
  (project 8), because one renderings file and one tool (`vedic_tools.py`) bind them, as they bind the Kaṭha.
- **The base** (TITUS, which the plan named for the Kena, the Muṇḍaka, the Kauṣītaki and the AB, has not answered since
  2026-12-14): DCS (CC BY 4.0) or GRETIL (CC BY-NC-SA 4.0), converted by `vedic_tools.py convert` into committed TSVs
  (`../renderings.md` §1).

## Progress log

## AB7.1-12, AB7.19-34, AB8 (Round 9 run 3, translator B)

### Scope
AB 7.1–12 (263 DCS lines: the division of the victim; the agnihotra mishaps and their *prāyaścitti*; the wifeless
sacrificer; the two full moons; the fires and the traveller), AB 7.19–34 (218: *brahman* and *kṣatra*; the king becomes
a "brahmin" for the sacrifice; the purohita's lineage; the king's draught of nyagrodha juice), AB 8 (227: the stotras
and śastras of the king's soma day; the punarabhiṣeka; Indra's great anointing, the oath, the kings; the purohita; the
dying-around of brahman). All lines drafted, built and `verify --strict` clean.

### Sources consulted
DCS (base, via `vedic_tools.py data`); MW (`mw`) for every doubtful word; Keith 1920 (HOS 25, xxxi–xl) read khaṇḍa by
khaṇḍa after drafting each section (for AB 8's technical liturgy and its garbled DCS lines also as an aid to
understanding – noted in the entries); the corpus's Hebrew (`lexmap`, `grep`): AB 7.13–18, the Kaṭha, AIU, TU, KSU2
(the *parimara* formula), RV 3.1, 7.10, 7.32 (verses quoted by *pratīka* copy their Hebrew).

### Decisions
- **abhi-√sic / abhiṣeka = `יצק על` / `יציקה`** (renderings §11.4 precedent, kept): the AB pours a liquid mixture
  (water, curds, honey, ghee, rain-water, surā) over the king's head through a fig branch; `משח` / `מָשִׁיחַ` would import
  the biblical messianic term. The natural Hebrew is itself biblical – 1 Sam 10:1 `וַיִּצֹק עַל רֹאשׁוֹ` – so the real
  shared motif shows in the apparatus ([equivalent], AB8 5.1a). *punarabhiṣeka* `היציקה־השנייה`, *mahābhiṣeka*
  `היציקה־הגדולה`, *aindra mahābhiṣeka* `היציקה־הגדולה של אִינְדְּרָה`. **Note:** the tool's title for AB8
  (`vedic_tools.py` UNITS: "המשיחה הגדולה") contradicts this; I did not edit the tool – proposed change: "היציקה הגדולה".
- *bráhman* `נֹסַח` throughout (renderings §5.8), here the priestly power and class; with *kṣatra* `שלטון`: the pair
  `הנֹּסַח והשלטון` (KU1 2.25a precedent). *brahmán* (priest) `כוהן־הנוסח`; *brāhmaṇa* `ברהמין`; *kṣatriya*
  `קְשַׁטְרִיָּה`, *rājanya* `רָאגַ'נְיָה`, *vaiśya* `וַאישְׁיָה`, *śūdra* `שׁוּדְרָה` (RV 10.90 / AB7 precedents);
  *varṇa* `מעמד`; *rājan* `מלך`, *rājya* `מלכות`.
- *purohita* `המועמד־בראש` (one lemma, one Hebrew: the RV precedent for Agni; here the court priest – noted at the
  first occurrence); *purodhā* `ההעמדה־בראש`, *purodhātṛ* `המעמיד`, *tirohita* `הנדחה`. Rejected: `כוהן־הבית`
  (would split the lemma from the RV).
- *āsandī* `כס`; *udumbara* `אוּדוּמְבַּרָה`, *nyagrodha* `נְיַגְרוֹדְהָה`, *aśvattha* `אַשְׁוַתְּהָה`, *plakṣa*
  `פְּלַקְשָׁה` (transcribed: the text puns on *nyagrodha* / *nyag-roha*; glossed in the notes as banyan, cluster fig,
  pipal, fig), *avarodha* `השלוחות־היורדות`; *surā* `סוּרָה`; *dūrvā* `עשב־דּוּרְוָה`.
- The kinds of rule (one Hebrew each, all built on `מלכות` = *rājya*): *sāmrājya* `מלכות־העל`, *bhaujya*
  `מלכות־השפע`, *svārājya* `מלכות־עצמית`, *vairājya* `מלכות־המרחב`, *māhārājya* `המלכות־הגדולה`, *pārameṣṭhya*
  `העמידה־בפסגה`, *ādhipatya* `שרות` (*adhipati* `שר`), *svāvaśya* `עצמאות`, *ātiṣṭha* `עליונות`; *aiśvarya*
  `ריבונות`; titles *samrāj* `מלך עליון` (RV precedent), *bhoja* `שופע`, *svarāj* `מולך־בעצמו`, *virāj*
  `מולך־במרחב` (name escape: not the Virāj of RV 10.90), *parameṣṭhin* `עומד־בפסגה`, *adhirāja* `מלך־על`, *ekarāj*
  `יחיד־המלך`, *rājakartṛ* `עושי־המלך`.
- *prāyaścitti* `תיקון` (not כפר, not `חַטָּאת`): formulas `על כך אומרים:` / `מה התיקון לכך?` / `זה התיקון לכך.`;
  the cake formula `הוא יפריש לאַגְנִי X עוגת־זבח על שמונה חרסים.`, `פסוק־הנסך ופסוק־ההזמנה שלה:`,
  `או שינסוך נסך באש־הנסכים: "לאַגְנִי X, סְוָאהָא!"` (*yājyā* / *anuvākyā*).
- Ritual terms: *agnihotra* `נסך־האש` (TU/KSU), *āhitāgni* `מציב־האשות`, *āhavanīya* `אש־הנסכים`, *gārhapatya*
  `אש־בעל־הבית`, *anvāhāryapacana* `אש־בישול־התוספת`, *upavasatha* `יום־הצום`, *sāṃnāyya* `תערובת־החלב`,
  *puroḍāśa* `עוגת־זבח` (RV 3.28), *sruc* `כף`, *samidh* `זרד`, *dīkṣā* `חניכה` (not קדש), *iṣṭāpūrta*
  `הזבוח־והנתון`, *yajamāna* `בעל־הזבח`, *savana* `סחיטה`, *stuta* / *śastra* `זמר` / `דקלום`, *stoma* `שבח`,
  *sāman* `נעימה` (melody names transcribed: רַתְהַנְטַרָה, בְּרִהַת …), *chandas* `משקל` (meters transcribed),
  *bhakṣa* `לגימה` / *bhakṣay* `לגם` (RV 10.34), *somapītha* `שתיית־הסוֹמָה`, *camasa* `כוס`, *vyāhṛti* `ביטוי`
  (בְּהוּר, בְּהוּוַס, סוּוַר: TU), *prapada* `ההיכנסות`, *pratyavaroha* `ירידה`, *parimara* `הגסיסה־סביב` (KSU2).
- The priests of 7.1 (one Hebrew each): *prastotṛ* `כוהן־הפתיחה`, *pratihartṛ* `כוהן־המענה`, *maitrāvaruṇa*
  `כוהן־מִיטְרָה־וַרוּנָה`, *brāhmaṇācchaṃsin* `מדקלם־כוהן־הנוסח`, *upagātṛ* `המזמרים־הנלווים`, *pratiprasthātṛ*
  `העומד־כנגד`, *neṣṭṛ* `המוליך`, *potṛ* `המטהר`, *acchāvāka* `המזמין`, *āgnīdhra* `מדליק־האש`, *sadasya*
  `איש־המושב`, *grāvastut* `משבח־האבנים`, *unnetṛ* `השואב`, *gṛhapati* `בעל־הבית`, *subrahmaṇyā*
  `קריאת־הנוסח־הטוב`; *kīkasā* `חוליות` (`צֵלָע` reserved).
- **The oath** (8.15): `בין הלילה שבו נולדת ובין (הלילה) שבו תמות – … אחטוף ממך, אם תשקר לי!` and the king's
  first-person copy; *√druh* `שיקר` (RV noun *druh* `שקר`), *√vṛj* `חטף` (KU), *śāpay* `השביע`. The coordinator
  placed the oath in 7.19–34; it is in 8.15.
- Splits recorded: *payas* `חלב` (RV `לשד`); *varcas* `הדר` (RV `זוהר`, which is *tejas*'s in the same formula);
  *indriya* `עוצמה` (KU `חושים`); *puṣkara* `קערה` (of the spoon; RV `לוטוס`); *daṇḍa* `קת`; *īśvara* + infinitive
  "liable" `עלול`; *śraiṣṭhya* and *ātiṣṭha* both `עליונות` (to separate if wanted); *devatā* in a count
  `אלוהויות` (8.28).
- Vocalized names and the name table: Rudras `הרוּדְרָה`, Sādhyas `הַסָּאדְהְיָה`, a Vāsiṣṭha `בן־וַסִישְׁטְהָה`;
  name escapes recorded for Somaka, Somāpa, Somaśuṣman, Marutta, *vṛtrāṇi*, *virāj*, *yama* "twin".

### Open decisions for the user
- `יצק` vs `משח` for *abhiṣeka* (kept `יצק`, reason above); the tool title "המשיחה הגדולה" should follow.
- *purohita* `המועמד־בראש` (literal, RV-bound) vs a functional `כוהן־החצר`.
- *gāyatrī* `גָּאיַטְרִי` (§2.3: t = ט) vs RV 10.14's `גאיתרי` – one should be aligned.
- *yaśas*: AB7 18.12b `תהילה` vs §11.38 `כבוד` (I used `כבוד`, with *kīrti* `תהילה`); AB7 18.12b should be aligned.
- 8.27.4a (the marriage formula said to the king): rendered with feminine "you" as in the wedding formula; Keith
  leaves the gender open.

### Progress log
- Drafted in a compact source format (scratchpad DSL → `annotated-*.rtl.md`; the word lists, lemmas and morphology come
  from the DCS TSVs, so the פירוק gives every word's lemma and DCS morphology; for AB8's paragraph-long lines the Hebrew in
  the פירוק is given per content lemma). `fill` + `verify` after every section.
- AB7.1-12: 263/263; AB7.19-34: 218/218; AB8: 227/227. `build` and `verify <KEY> --strict`: no problems for all three.
- Passes: (a) fidelity – every line against DCS and then Keith (corrections: 8.1–8.4 hymn numbers; the Earth's song;
  the oath placement); (b) consistency – `lexmap` on *abhisic*, *purohita*, *kṣatra*, *bhakṣay* (fixed `שותה` →
  `לוגם` in 7.31), repeated lines identical (`verify`: 0 differences), copied RV verse Hebrew (7.10.2a, 3.1.3a, 7.32.22a,
  7.5.2a), AIU 1.3.43a `כי האֵלִים הם כמו אוהבי־העקיף.` copied; (c) Hebrew – read the built files; fixed `מאמר` →
  `נותן לו לומר`, `בשבתו` (שבת gate) → `כשהוא יושב`, `העולה` (עֹלָה) → `הזורחת`, `הכפר` (כפר gate) → `היישוב`,
  `ברקיע` → `במרום` (RV 10.129 precedent), `כשאדם` → `כשמישהו`.
- `check_bible_quotes.py` on all six files: 0 problems (fixed 1 Sam 10:24 `וַיָּרִעוּ`, Ps 23:4 hyphens).
- Tool fix (minimal, blocking): `vedic_tools.py` `cmd_fill` regex did not accept a hyphen in the KEY
  (`AB7.1-12`, `AB7.19-34`): `[A-Z0-9.]+` → `[A-Z0-9.-]+` (line 1206).

### Base problems (DCS against Keith)
- AB7 11.1a: after *tat āhuḥ* DCS omits a sentence (Keith xxxii.10: "In that he fasts at the new and full moon … 'May
  the gods eat my oblation'"). Not filled.
- AB7 10.3c repeats half of 10.3b (a doubling in the base); 23.3a *ye* for *yaḥ*; 7.3 (= AB 5.27) is not translated by
  Keith.
- AB8 11.1a–11.3a: the *prapada* insertions break the RV verses and DCS garbles the joins (*paśubhir ṇi sakṣaṇir*;
  11.2a breaks off at *paśubhi ryarājye* – the rest of the formula and the verse half are missing; 11.3a *vidhāre śa*).
- AB8 19.2a omits *vairājyam* (present in 14.4a); 19.1a *adhiṣṭhāya* for *ātiṣṭhāya*; 9.9a leaves *iṅkṣva*
  /*indriyeṇa* unanalysed; 28.12a–28.16a word lists lack *prajighyatu / prajighyati* (in the text, not in the analysis).
- AB8 28.16a (rain → lightning) is in DCS but not in Keith's text: DCS has one sentence more.

### The text on its own terms
- The sacrifice as a self-repairing machine: "the sacrifice is the expiation of the sacrifice" (7 4.4d); every mishap
  has its Agni (Agni "with fire", "the discriminator", "the snatcher", "in the waters", "the pure") (7 6–9).
- Spilled milk is not lost: it "went" a third each to the gods, the fathers and men, and returns as wealth (7 5.2d).
- A man without a wife takes Faith as his wife and Truth as himself – "the highest pair" (7 10.3b).
- The fires live in the man: whatever crosses between them, "they are placed in his self" (7 12.3b); he greets them
  "Fearlessness to you, fearlessness to me!" when he travels (7 12.8e).
- Social order as myth: the sacrifice fled; brahman caught it with its weapons; kṣatra had to lay down its own and
  "become brahman" to approach it (7 19). The king becomes a brahmin for the rite and says at the end "Who I am, that I
  am" (7 24.2a).
- Every class its drink: soma for brahmins, curds for vaiśyas, water for śūdras – a king who drinks them lowers his
  descendants; his own "soma" is banyan juice, "indirectly", "for the gods love the indirect" (7 29–31).
- The throne of Indra is made of the Veda: melodies for legs, verses for warp, sāmans for weft (8 12.3a).
- A king is a king only when acclaimed: "the kṣatra is born … the eater of the people … the guardian of dharma"
  (8 12.5a, 17.5a).
- The oath binds the king to his priest for life and afterlife; the story of Atyarāti, who broke it and was killed,
  enforces it (8 15, 23.15a).
- The purohita is a fire with five missiles, appeased by hospitality (8 24.6a); priest and king speak the wedding
  formula (8 27.4a).
- The Earth refuses to be given away (8 21.10a); the overworked priest sighs "a hundred for you, a hundred for you"
  (8 22.8a).
- Magic of the cosmic cycle: as lightning, rain, moon, sun and fire "die" into one another, the enemy dies; as they are
  reborn, he is not (8 28).

### Key parallels
- Anointing by pouring on the king's head: 1 Sam 10:1 `וַיִּצֹק עַל רֹאשׁוֹ` [equivalent] – the strongest; Hebrew `יצק` in
  both, the messianic noun kept out.
- Acclamation after the anointing: 1 Sam 10:24 `וַיֹּאמְרוּ יְחִי הַמֶּלֶךְ` [equivalent] (8 12.5a).
- The priest binds the king by oath at the coronation: 2 Kgs 11:17 (Jehoiada) [equivalent] (8 15.2a).
- Trees choose a king; the fig: Judg 9:10–11 [equivalent] (7 30.2b, 8 12.2a).
- "King of kings": Dan 2:37 [equivalent] (8 7.3a).
- Hospitality to the holy guest, water for the feet: Gen 18:4 [equivalent] (8 24.6a).
- "Who I am, that I am": Exod 3:14 [divergence] – a pattern of speech only (7 24.2a).
- The land cannot be given away: Lev 25:23 [divergence] (8 21.10a).
- Shadow and death: Ps 23:4 `צַלְמָוֶת` [equivalent] (7 12.2i).

### Proposals for the shared renderings
- §11 (this part): the Decisions above (anointing, kinds of rule, priests, ritual terms, the oath, the cake and
  expiation formulas, the plant names).
- New formulas for §8: `על כך אומרים:` (*tat āhuḥ*); `מה התיקון לכך?` / `זה התיקון לכך.`; the anointing yajus
  `בהנעת הָאֵל סַוִיטָר, בזרועות האַשְׁוִינִים, בידי פּוּשָׁן – בזוהר אַגְנִי, בהדר השמש, בעוצמת אִינְדְּרָה אני יוצק עליך: לכוח, להצלחה, לכבוד, למזון הראוי לאכילה`;
  the refrain `עזה נעשית ממלכתו, בלתי־מתנודדת – הקְשַׁטְרִיָּה בעל־הזבח, מי שלוגם כך את הלגימה הזאת`; the purohita
  refrain `מי שיש לו מועמד־בראש ברהמין שיודע כך, שומר־הממלכה`; the kings' formula (8 21–23).
- Names (vocalized at first occurrence in the files): Śrautarṣi Devabhāga, Girija Bābhravya, Paiṅgya, Viśvaṃtara
  Sauṣadmana, the Śyāparṇas, Rāma Mārgaveya, the Asitamṛgas, Kaśyapa(s), Janamejaya Pārikṣita, Viśvarūpa, the Yatis
  (`יַתִּים`), the Arurmaghas, Priyavrata Somāpa, Tura Kāvaṣeya, Somaka Sāhadevya, Sahadeva Sārñjaya, Babhru
  Daivāvṛdha, Bhīma Vaidarbha, Nagnajit Gāndhāra, Sanaśruta Ariṃdama, Kratuvid Jānaki, Satyakāma Jābāla, Uddālaka
  Āruṇi, Cyavana Bhārgava, Śāryāta Mānava, Somaśuṣman Vājaratnāyana, Śatānīka Sātrājita, Āmbāṣṭhya, Yudhāṃśrauṣṭi
  Augrasainya, Viśvakarman Bhauvana, Saṃvarta Āṅgirasa, Marutta Āvikṣita, Udamaya Ātreya, Aṅga, Dīrghatamas Māmateya,
  Bharata Dauḥṣanti (`בְּהַרַטָה`), Bṛhaduktha, Durmukha Pāñcāla, Atyarāti Jānaṃtapi, Amitratapana Śuṣmiṇa Śaibya,
  Maitreya Kauṣārava, Sutvan Kairiśi Bhārgāyaṇa; places Kurukṣetra, Āsandīvant, the Gaṅgā, the Yamunā, the Uttarakurus.
- Tool: the AB8 UNITS title; a name row for the Vasus (`הוַסוּ`) and the Āptyas if wanted.

### Lessons for the guidelines
- For long prose keys with a lemmatized base (DCS), a compact source format generated into the annotated file (the
  word list, lemma and morphology taken from the base TSV; the translator writes the Hebrew line, a Hebrew per word or
  per content lemma, and the notes) made 700 lines feasible in one session and kept the פירוק complete and exact. The
  generator must fail on any mismatch between the Hebrew items and the base's word list.
- The verifier's "UNVOCALIZED אל/האלה" trap fires on almost every line that mentions gods: vocalize the preposition
  `אֶל`, the negation `אַל` and the demonstrative `הָאֵלֶּה` from the first draft in god-rich texts.
- An escape tag written into a note (`[היתר שער: …]`) silences the gate for the whole entry, even when the note argues
  against the word: never write the tag string in a discussion.

## Parallels index
