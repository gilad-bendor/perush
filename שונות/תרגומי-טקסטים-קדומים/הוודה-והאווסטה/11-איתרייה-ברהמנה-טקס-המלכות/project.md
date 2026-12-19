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
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (AB7)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 13.1a | Hariścandro ha Vaidhasa Aikṣvāko rājāputra āsa. | הַרִישְׁצַנְדְּרָה בֶּן וֵידְהַס, בן אִיקְשְׁוָאקוּ, היה מלך חסר בן. | `וַיֹּאמֶר אַבְרָם אֲדֹנָי יְהוִה מַה תִּתֶּן לִי וְאָנֹכִי הוֹלֵךְ עֲרִירִי` (בראשית טו:ב) | equivalent | הסיפור נפתח, כמו סיפורי האבות, באיש גדול שאין לו בן. הודו הקדומה לא באה במגע עם ישראל: מוטיב משותף (העקרות כפתיחה לסיפור על בן מובטח), לא מקור. |
| 13.1b | tasya ha śataṃ jāyā babhūvus, tāsu putraṃ na lebhe. | היו לו מאה נשים, ובהן לא השיג בן. | `וְלוֹ שְׁתֵּי נָשִׁים שֵׁם אַחַת חַנָּה וְשֵׁם הַשֵּׁנִית פְּנִנָּה` (שמואל-א א:ב) | equivalent | גם שם ריבוי הנשים אינו פותר את העקרות. כאן מאה נשים ואף בן: ההגזמה עושה את החסר לחסר של מלכות. מוטיב משותף, לא מקור. |
| 13.2b | kiṃ svit putreṇa vindate tan ma ācakṣva Nāradeti | מה משיגים בבן? אמור לי זאת, נָארַדָה!" | `הָבָה לִּי בָנִים וְאִם אַיִן מֵתָה אָנֹכִי` (בראשית ל:א) | divergence | במקרא הצעקה לבן היא צעקה של אשה (רחל, חנה); כאן השאלה היא של מלך, והיא שאלה של חשבון: "מה משיגים בבן?". מוטיב משותף, לא מקור. |
| 13.4a | r̥nam asmin saṃnayaty amr̥tatvaṃ ca gachati \ | "חוב הוא פורע בו, וְאֶל האלמוות הוא הולך – | `וְהָיָה הַבְּכוֹר אֲשֶׁר תֵּלֵד יָקוּם עַל שֵׁם אָחִיו הַמֵּת; וְלֹא יִמָּחֶה שְׁמוֹ מִיִּשְׂרָאֵל` (דברים כה:ו) | absent | אין במקרא רעיון של "חוב" שהאדם נולד בו ושבן פורע אותו. הקרוב ביותר הוא הייבום:  – הבן מקיים את *שם* המת. כאן הבן מקיים את המת עצמו. מוטיב משותף (הבן כהמשך של האב אחרי מותו), לא מקור. |
| 13.5b | yāvanto apsu prāṇinām bhūyān putre pitus tataḥ \\ | כמה שיש במים לבעלי הנשימה – עדיפה מזה (הנאת) האב בבן. | — | equivalent | `הִנֵּה נַחֲלַת יְהוָה בָּנִים; שָׂכָר פְּרִי הַבָּטֶן` (תהילים קכז:ג) – הבנים כשכר הגדול מכל. מוטיב משותף, לא מקור. |
| 13.6b | ātmā hi jajña ātmanaḥ sa irāvaty atitāriṇī \\ | כי הנפש נולדה מן הנפש; הוא (ספינה) עמוסת מזון, מעבירה מעבר. | `וְהִנֵּה דְבַר יְהוָה אֵלָיו לֵאמֹר לֹא יִירָשְׁךָ זֶה:  כִּי אִם אֲשֶׁר יֵצֵא מִמֵּעֶיךָ הוּא יִירָשֶׁךָ` (בראשית טו:ד) | divergence | במקרא הבן "יוצא מן המעיים" ויורש; כאן הבן *הוא* האב, "הנפש נולדה מן הנפש". מוטיב משותף, לא מקור. |
| 13.8c | sakhā ha jāyā kr̥paṇaṃ ha duhitā | האשה – חברה; הבת – מצוקה; | `הָבָה לִּי בָנִים וְאִם אַיִן מֵתָה אָנֹכִי` (בראשית ל:א) | absent | גם במקרא הבנים הם המבוקש, אבל אין במקרא אמירה שהבת היא "מצוקה". מוטיב משותף (העדפת הבן), לא מקור. |
| 13.8d | jyotir ha putraḥ parame vyoman \\ | הבן – אור במרום העליון. | `וְלֹא תְכַבֶּה אֶת נֵר יִשְׂרָאֵל` (שמואל-ב כא:יז); `לְמַעַן הֱיוֹת נִיר לְדָוִיד עַבְדִּי כָּל הַיָּמִים לְפָנַי` (מלכים-א יא:לו); `וְכִבּוּ אֶת גַּחַלְתִּי אֲשֶׁר נִשְׁאָרָה` (שמואל-ב יד:ז) | equivalent | ו־ – גם במקרא הצאצא הוא "נר" שאסור שיכבה, ואשת תקוע אומרת על בנה האחרון . אבל במקרא האור הוא המשך השם על הארץ; כאן האור הוא "במרום העליון", בשמים – הבן מאיר את דרכו של האב בעולם המתים. מוטיב משותף, לא מקור. |
| 13.12a | nāputrasya loko 'stīti tat sarve paśavo viduḥ \ | "אין עולם לחסר הבן" – זאת יודעות כל הבהמות; | `כִּי אָמַר אֵין לִי בֵן בַּעֲבוּר הַזְכִּיר שְׁמִי` (שמואל-ב יח:יח) | equivalent | גם במקרא חוסר הבן הוא אובדן של המשך (אבשלום מציב מצבה במקום בן). כאן חוסר הבן הוא אובדן של "עולם" אחרי המוות. מוטיב משותף, לא מקור. |
| 13.12b | tasmāt tu putro mātaraṃ svasāraṃ cādhirohati \\ | לכן הבן (בבהמות) עולה על אמו ועל אחותו. | `עֶרְוַת אָבִיךָ וְעֶרְוַת אִמְּךָ לֹא תְגַלֵּה` (ויקרא יח:ז); `עֶרְוַת אֲחוֹתְךָ בַת אָבִיךָ אוֹ בַת אִמֶּךָ` (ויקרא יח:ט); `לְכָה נַשְׁקֶה אֶת אָבִינוּ יַיִן וְנִשְׁכְּבָה עִמּוֹ; וּנְחַיֶּה מֵאָבִינוּ זָרַע` (בראשית יט:לב) | divergence | ו־ – התורה אוסרת על האדם בדיוק את מה שהגאתה מתארת אצל הבהמות; הגאתה אינה מתירה זאת לאדם, אבל רואה בזה ראיה לכוחו של הרצון בבן – כל כך חזק, שהבהמות אינן נמנעות מכלום כדי להשיגו. השוו  – בנות לוט עושות מעשה אסור "לחיות זרע". מוטיב משותף (גילוי עריות למען המשכיות), לא מקור. |
| 14.1c | putro me jāyatāṃ, tena tvā yajā iti | 'ייוולד לי בן, ובו אזבח לך'." | `וְהָיָה הַיּוֹצֵא אֲשֶׁר יֵצֵא מִדַּלְתֵי בֵיתִי לִקְרָאתִי בְּשׁוּבִי בְשָׁלוֹם מִבְּנֵי עַמּוֹן וְהָיָה לַיהוָה וְהַעֲלִיתִיהוּ עֹלָה` (שופטים יא:לא) | divergence | נדר שקורבנו אדם. אבל יפתח נודר מעצמו ואינו יודע מי ייצא; כאן הנדר מוצע לאב בעצת החכם, ומושאו ידוע מראש – הבן שעוד לא נולד. |
| 14.1c | putro me jāyatāṃ, tena tvā yajā iti | 'ייוולד לי בן, ובו אזבח לך'." | `וּנְתַתִּיו לַיהוָה כָּל יְמֵי חַיָּיו` (שמואל-א א:יא) | divergence | חנה מבקשת בן ונודרת לתת אותו לאל – לשירות, לא לזבח. |
| 14.1c | putro me jāyatāṃ, tena tvā yajā iti | 'ייוולד לי בן, ובו אזבח לך'." | `בְּכוֹר בָּנֶיךָ תִּתֶּן לִי` (שמות כב:כח); `וְכֹל בְּכוֹר אָדָם בְּבָנֶיךָ תִּפְדֶּה` (שמות יג:יג) | equivalent | התורה דורשת את הבכור לאל (ומיד מוסיפה ). הודו לא באה במגע עם ישראל: מוטיב משותף (הבן המבוקש מן האל שייך לאל), לא מקור. ההבדל: כאן האל אינו דורש מעצמו – הנדר הוא עסקה שהאדם מציע, והאל מקבל. |
| 14.2c | tasya ha putro jajñe Rohito nāma | נולד לו בן, רוֹהִיטָה שמו. | `וַתַּהַר חַנָּה וַתֵּלֶד בֵּן; וַתִּקְרָא אֶת שְׁמוֹ שְׁמוּאֵל כִּי מֵיְהוָה שְׁאִלְתִּיו` (שמואל-א א:כ) | equivalent | הבן המבוקש נולד מיד אחרי הנדר. מוטיב משותף, לא מקור. |
| 14.3c | yadā vai paśur nirdaśo bhavaty, atha sa medhyo bhavati. | "כשבהמה נהיית בת יותר מעשרה (ימים), אז היא נהיית ראויה לזבח. | `שִׁבְעַת יָמִים יִהְיֶה עִם אִמּוֹ בַּיּוֹם הַשְּׁמִינִי תִּתְּנוֹ לִי` (שמות כב:כט); `בְּכוֹר בָּנֶיךָ תִּתֶּן לִי` (שמות כב:כח); `וּמִיּוֹם הַשְּׁמִינִי וָהָלְאָה יֵרָצֶה לְקָרְבַּן אִשֶּׁה לַיהוָה` (ויקרא כב:כז) | equivalent | באותו מקום בתורה, מיד אחרי , נקבע שהבכור של הבהמה ניתן ביום השמיני (). שתי התרבויות יודעות שולד צעיר מדי אינו ראוי לזבח, וקובעות לו מניין ימים (שמונה; עשרה). המלך ההודי מנצל את הכלל הזה כדי לדחות. מוטיב משותף (גיל מינימום של קורבן), לא מקור. |
| 14.7d | yadā vai kṣatriyaḥ ՚1 saṃnāhuko bhavaty, atha sa medhyo bhavati. | "כשקְשַׁטְרִיָּה נהיה ראוי לשריון, אז הוא נהיה ראוי לזבח. | `וַיְהִי אֱלֹהִים אֶת הַנַּעַר וַיִּגְדָּל; וַיֵּשֶׁב בַּמִּדְבָּר וַיְהִי רֹבֶה קַשָּׁת` (בראשית כא:כ) | divergence | הנער שגדל ונעשה לוחם; השוו 14.9a. מוטיב משותף, לא מקור. |
| 14.8d | tatāyaṃ vai mahyaṃ tvām adadād, dhanta tvayāham imaṃ yajā iti | "יקירי, הזה נתן אותך לי; הבה, בך אזבח לזה." | `וַיֹּאמֶר אַבְרָהָם אֱלֹהִים יִרְאֶה לּוֹ הַשֶּׂה לְעֹלָה בְּנִי` (בראשית כב:ח) | divergence | אברהם אינו אומר לבנו שהוא הקורבן; הַרִישְׁצַנְדְּרָה אומר זאת בפירוש, ובנימוק משפטי: "הוא נתן אותך לי" – הבן הוא מתנה שהוחזרה. והבן, בניגוד ליצחק, מסרב (14.9a). מוטיב משותף (אב שאומר לבנו מה ייעשה בו), לא מקור. |
| 14.9a | sa ha nety uktvā dhanur ādāyāraṇyam apātasthau, | לאחר שאמר "לא", לקח את הקשת ויצא אֶל היער; | `וַיֵּלְכוּ שְׁנֵיהֶם יַחְדָּו` (בראשית כב:ו) | divergence | יצחק הולך עם אביו ואינו מסרב; רוֹהִיטָה אומר "לא" ובורח עם קשת. |
| 14.9a | sa ha nety uktvā dhanur ādāyāraṇyam apātasthau, | לאחר שאמר "לא", לקח את הקשת ויצא אֶל היער; | `וַיֵּשֶׁב בַּמִּדְבָּר וַיְהִי רֹבֶה קַשָּׁת` (בראשית כא:כ) | equivalent | הנער שנשלח (או בורח) מבית אביו חי עם קשתו בארץ הבר. מוטיב משותף, לא מקור. |
| 15.1a | atha haikṣvākaṃ Varuṇo jagrāha, tasya hodaraṃ jajñe. | אז אחז וַרוּנָה בבן אִיקְשְׁוָאקוּ, ונולדה לו כרס. | `וְאָנֹכִי פָּצִיתִי פִי אֶל יְהוָה וְלֹא אוּכַל לָשׁוּב` (שופטים יא:לה) | divergence | יפתח מקיים את נדרו כי אינו יכול לחזור בו; כאן המלך מתחמק, והאל "אוחז" בו במחלה. מוטיב משותף (עונש על נדר שלא קוים), לא מקור. |
| 15.1c | tam Indraḥ puruṣarūpeṇa paryetyovāca: | אִינְדְּרָה, בצורת אדם, פגש אותו ואמר: | `וַיִּקְרָא אֵלָיו מַלְאַךְ יְהוָה מִן הַשָּׁמַיִם` (בראשית כב:יא) | equivalent | בבראשית האל קורא מן השמים ועוצר את היד; כאן האל בא "בצורת אדם" ומעכב את הבן ביער – כלומר דוחה את הזבח, אבל אינו מבטל אותו. מוטיב משותף (התערבות אלוהית שמעכבת), לא מקור. |
| 15.5d | caran vai madhu vindati caran svādum udumbaram \ | "הנודד מוצא דבש; הנודד – את (תאנת) האוּדוּמְבַּרָה המתוקה; | `אֶל אֶרֶץ זָבַת חָלָב וּדְבָשׁ` (שמות ג:ח) | divergence | שם הדבש הוא בארץ שמגיעים אליה בסוף הנדודים; כאן אין ארץ מובטחת – הדבש נמצא בדרך עצמה. מוטיב משותף לתרבויות שלא נפגשו, לא מקור. |
| 15.7e | r̥ṣe 'haṃ te śataṃ dadāmy, aham eṣām ekenātmānaṃ niṣkrīṇā iti. | "חוזה, אני נותן לך מאה; באחד מֵאֵלֶּה אפדה את עצמי." | `וְכֹל בְּכוֹר אָדָם בְּבָנֶיךָ תִּפְדֶּה` (שמות יג:יג); `וּפֶטֶר חֲמוֹר תִּפְדֶּה בְשֶׂה` (שמות לד:כ) | equivalent | *níṣ-√krī*, "לקנות (את עצמו) החוצה", הוא בדיוק "פדה": לשחרר אדם המיועד לאל בתשלום או בתחליף. אבל בתורה הבכור נפדה בכסף או בבהמה (); כאן הבן פודה את עצמו – באדם אחר, שנקנה בכסף. מוטיב משותף (פדיון של בן המיועד לאל), לא מקור. |
| 15.7g | na nv imam iti, no evemam iti kaniṣṭham mātā. | "לא את זה." "וגם לא את זה," (אמרה) האם על הקטן. | `קַח נָא אֶת בִּנְךָ אֶת יְחִידְךָ אֲשֶׁר אָהַבְתָּ` (בראשית כב:ב); `וְיֶלֶד זְקֻנִים קָטָן; וְאָחִיו מֵת וַיִּוָּתֵר הוּא לְבַדּוֹ לְאִמּוֹ וְאָבִיו אֲהֵבוֹ` (בראשית מד:כ) | divergence | בבראשית הבן הנבחר הוא האהוב; כאן כל הורה מחזיק באהוב שלו – האב בגדול, האם בקטן – והאמצעי, שאיש אינו אוהב במיוחד, נמכר. השוו את הבן הקטן שהאב שומר עליו: . מוטיב משותף (העדפת הבכור והצעיר), לא מקור. |
| 15.7i | tasya ha śataṃ dattvā sa tam ādāya so 'raṇyād grāmam eyāya | לאחר שנתן בעדו מאה, לקח אותו, ובא מן היער אֶל היישוב. | `וַיִּמְכְּרוּ אֶת יוֹסֵף לַיִּשְׁמְעֵאלִים בְּעֶשְׂרִים כָּסֶף` (בראשית לז:כח) | equivalent | בן (אח) שנמכר בכסף; שם בידי האחים, כאן בידי האב והאם. מוטיב משותף, לא מקור. |
| 15.8d | tatheti, bhūyan vai brāhmaṇaḥ kṣatriyād iti Varuṇa uvāca. | "כן," אמר וַרוּנָה, "כי ברהמין עדיף על קְשַׁטְרִיָּה." | `וַיִּקַּח אֶת הָאַיִל וַיַּעֲלֵהוּ לְעֹלָה תַּחַת בְּנוֹ` (בראשית כב:יג) | divergence | בבראשית התחליף הוא בהמה, נחות מן האדם; כאן התחליף הוא אדם, והאל מקבל אותו כי הוא *עדיף* – בן כוהנים במקום בן מלכים. התחליף אינו פחות, אלא יותר. מוטיב משותף (קורבן חלופי), לא מקור. |
| 15.8f | tam etam abhiṣecanīye puruṣam paśum ālebhe | וביום היציקה תפס (המלך) את האדם הזה כבהמה. | `וַיִּקַּח אֶת הָאַיִל וַיַּעֲלֵהוּ לְעֹלָה תַּחַת בְּנוֹ` (בראשית כב:יג) | divergence | בבראשית הבהמה באה במקום האדם; כאן "האדם" (*púruṣa*) נתפס "כבהמה" (*paśú*): אותו צירוף מלים של שתפתה ברהמנה 1.2.3.6 (`annotated-SB1.2.3.rtl.md`), "את האדם תפסו האלים בתחילה כבהמה". הסיפור חוזר אל הזבח הראשון, שלפני כל תחליף. מוטיב משותף, לא מקור. |
| 16.1c | tasmā upākr̥tāya niyoktāraṃ na vividuḥ. | כשהובא (אֶל העמוד), לא מצאו מי שיכפות אותו. | `וַיַּעֲקֹד אֶת יִצְחָק בְּנוֹ וַיָּשֶׂם אֹתוֹ עַל הַמִּזְבֵּחַ מִמַּעַל לָעֵצִים` (בראשית כב:ט) | divergence | בבראשית האב כופת את הבן בעצמו, בשתיקה; כאן ארבעה מגדולי הכוהנים עומדים סביב הזבח, ואיש מהם אינו מוכן לכפות. הכפיתה נעשית ענין של שכר (16.1e). הודו לא באה במגע עם ישראל: מוטיב משותף (כפיתת הבן לקורבן), לא מקור. העברית אינה משתמשת בשורש עקד (`../renderings.md` §7.1), כדי שההקבלה תהיה בהערה ולא בתרגום. |
| 16.1e | mahyam aparaṃ śataṃ dattāham enaṃ niyokṣyāmīti. | "תנו לי מאה נוספת, ואני אכפות אותו." | `וַיַּעֲקֹד אֶת יִצְחָק בְּנוֹ` (בראשית כב:ט) | divergence | אברהם כופת את בנו מתוך ציות לאל; אגיגרטה כופת את בנו תמורת מאה פרות. מוטיב משותף (האב הכופת), והסטייה היא התגלית: כאן אין ניסיון של אמונה, אלא מקח. |
| 16.2a | tasmā upākr̥tāya niyuktāyāprītāyā paryagnikr̥tāya viśasitāraṃ na vividuḥ. | כשהובא, נכפת, נאמרו עליו פסוקי האָפְּרִי והוקף באש – לא מצאו מי שינתח אותו. | `וַיִּשְׁלַח אַבְרָהָם אֶת יָדוֹ וַיִּקַּח אֶת הַמַּאֲכֶלֶת לִשְׁחֹט אֶת בְּנוֹ` (בראשית כב:י) | divergence | הרגע של החרב. בבראשית האב לוקח את המאכלת בעצמו; כאן אין מי שיחתוך – עד שהאב מציע את עצמו בשכר. מוטיב משותף, לא מקור. |
| 16.2e | so 'siṃ ՚1 niḥśyāna eyāyā+tha ha Śunaḥśepa īkṣāṃ cakre: | והוא בא, משחיז את החרב. אז הרהר שׁוּנַהְשֵׁפָּה: | `וַיִּקַּח בְּיָדוֹ אֶת הָאֵשׁ וְאֶת הַמַּאֲכֶלֶת; וַיֵּלְכוּ שְׁנֵיהֶם יַחְדָּו` (בראשית כב:ו) | divergence | אברהם נושא את המאכלת בשתיקה ליד בנו; אגיגרטה "בא משחיז את החרב" – הוא מכין את הכלי לעיני הבן הכפות. מוטיב משותף (האב והסכין), לא מקור. |
| 16.2f | 'mānuṣam iva vai mā viśasiṣyanti, hantāhaṃ devatā ՚1 upadhāvānīti. | "כְּמוֹ לֹא־אֱנוֹשִׁי ינתחו אותי! הבה, ארוץ אֶל האֵלִים." | — | equivalent | `וְאָנֹכִי תוֹלַעַת וְלֹא-אִישׁ; חֶרְפַּת אָדָם וּבְזוּי עָם` (תהילים כב:ז) – הנרדף שנעשה "לא איש" בעיני רודפיו פונה מעצמו אל האל; גם המזמור עובר מן הבזיון אל התפילה. |
| 16.2f | 'mānuṣam iva vai mā viśasiṣyanti, hantāhaṃ devatā ՚1 upadhāvānīti. | "כְּמוֹ לֹא־אֱנוֹשִׁי ינתחו אותי! הבה, ארוץ אֶל האֵלִים." | `כַּשֶּׂה לַטֶּבַח יוּבָל ... וְלֹא יִפְתַּח פִּיו` (ישעיהו נג:ז); `וְאַיֵּה הַשֶּׂה לְעֹלָה` (בראשית כב:ז) | divergence | העבד הסובל שותק כבהמה; שונהשפה, שמטפלים בו "כמו בבהמה", פותח את פיו – ותפילתו מצילה אותו. ויצחק שותק לגמרי מרגע השאלה . מוטיב משותף, לא מקור. |
| 16.6c | sa Varuṇaṃ rājānam upasasārāta uttarābhir ekatriṃśatā | הוא ניגש אֶל וַרוּנָה המלך בשלושים ואחד הפסוקים שמכאן והלאה. | `קָרָאתִי מִצָּרָה לִי אֶל יְהוָה וַיַּעֲנֵנִי` (יונה ב:ג) | equivalent | תפילת הכלוא הנענית. מוטיב משותף, לא מקור. |
| 16.7b | taṃ nu stuhy atha tvotsrakṣyāma iti. | הלל אותו עתה, ואז נשלח אותך." | — | equivalent | `פִּתַּחְתָּ לְמוֹסֵרָי` (תהילים קטז:טז) – שחרור הכפות כתשובה לתפילה. מוטיב משותף, לא מקור. |
| 16.13a | tasya ha smarcy-r̥cy uktāyāṃ vi pāśo mumuce, | וכל פעם שנאמר פסוק, פסוק, הותר חבל, | `וַתִּהְיֶינָה הָעֲבֹתִים אֲשֶׁר עַל זְרוֹעוֹתָיו כַּפִּשְׁתִּים אֲשֶׁר בָּעֲרוּ בָאֵשׁ וַיִּמַּסּוּ אֱסוּרָיו מֵעַל יָדָיו` (שופטים טו:יד) | divergence | גם שם החבלים נמסים מעצמם; אבל שמשון כוח האל עליו, ושונהשפה מתיר אותם בדיבור, פסוק אחר פסוק. |
| 16.13a | tasya ha smarcy-r̥cy uktāyāṃ vi pāśo mumuce, | וכל פעם שנאמר פסוק, פסוק, הותר חבל, | `וַיִּקְרָא אֵלָיו מַלְאַךְ יְהוָה מִן הַשָּׁמַיִם` (בראשית כב:יא) | absent | בבראשית קול מן השמים עוצר את היד; כאן אין קול: הבן מציל את עצמו בתפילה. מוטיב משותף (הצלת הכפות), לא מקור. |
| 17.1b | tvam eva no 'syāhnaḥ saṃsthām adhigachety. | "אתה, דווקא אתה, קח עלינו את השלמת היום הזה." | `וַיָּשָׁב אַבְרָהָם אֶל נְעָרָיו וַיָּקֻמוּ וַיֵּלְכוּ יַחְדָּו אֶל בְּאֵר שָׁבַע` (בראשית כב:יט) | absent | בבראשית יצחק נעלם מן הסיפור אחרי העקדה; כאן הנער שהותר מן העמוד נעשה מיד לכוהן הראשי של אותו זבח. מוטיב משותף (הקורבן שניצל), לא מקור. |
| 17.1k | śunaś cic chepaṃ niditaṃ sahasrād ity | בפסוק "את שׁוּנַהְשֵׁפָּה הכפות מן האלף …" | — | equivalent | `פִּתַּחְתָּ לְמוֹסֵרָי` (תהילים קטז:טז) – הכפות ששוחרר מודה לאל לפני המזבח. מוטיב משותף, לא מקור. |
| 17.2a | atha ha Śunaḥśepo Viśvāmitrasyāṅkam āsasāda. | אז ישב שׁוּנַהְשֵׁפָּה בחיקו של וִישְׁוָמִיטְרָה. | `וַתִּקַּח נָעֳמִי אֶת הַיֶּלֶד וַתְּשִׁתֵהוּ בְחֵיקָהּ וַתְּהִי לוֹ לְאֹמֶנֶת` (רות ד:טז); `וְתֵלֵד עַל בִּרְכַּי וְאִבָּנֶה גַם אָנֹכִי מִמֶּנָּה` (בראשית ל:ג) | equivalent | ו־ – גם במקרא ההושבה בחיק או על הברכיים היא מעשה של אימוץ. כאן הנער מתיישב בעצמו בחיקו של מי שבחר בו. מוטיב משותף (החיק כטקס אימוץ), לא מקור. |
| 17.2d | devā vā imam mahyam arāsateti. | "האֵלִים נתנו אותו לי." | `וַיִּתֵּן יְהוָה לִי אֶת שְׁאֵלָתִי אֲשֶׁר שָׁאַלְתִּי מֵעִמּוֹ` (שמואל-א א:כז) | equivalent | הבן כמתנת האל. כאן המתנה ניתנת לא לאב הביולוגי אלא לאב החדש. מוטיב משותף, לא מקור. |
| 17.2e | sa ha Devarāto Vaiśvāmitra āsa. | והוא נעשה דֵּוַרָאטָה בן וִישְׁוָמִיטְרָה. | `וְהָיָה שִׁמְךָ אַבְרָהָם כִּי אַב הֲמוֹן גּוֹיִם נְתַתִּיךָ` (בראשית יז:ה) | equivalent | שם חדש לחיים חדשים. ו"דֵּוַרָאטָה", "שהאלים נתנו", הוא שם מאותו סוג של שמות עבריים כמו נְתַנְאֵל ויְהוֹנָתָן. מוטיב משותף, לא מקור. |
| 17.3h | 'darśus tvā śāsahastaṃ na yac chūdreṣv alapsata \ | "ראו אותך והסכין בידך – מה שלא מצאו (אפילו) בשׁוּדְרָה; | `וַיִּשְׁלַח אַבְרָהָם אֶת יָדוֹ וַיִּקַּח אֶת הַמַּאֲכֶלֶת לִשְׁחֹט אֶת בְּנוֹ` (בראשית כב:י); `וְלֹא חָשַׂכְתָּ אֶת בִּנְךָ אֶת יְחִידְךָ מִמֶּנִּי` (בראשית כב:יב) | divergence | אותה תמונה, האב והסכין ביד מול הבן; אבל בבראשית התמונה היא שיא של מסירות, וכאן היא עדות להרשעה: הבן מזכיר לאב את מה ש"ראו" כולם. ובבראשית האל אומר לאב  כשבח; כאן אותו מעשה הוא חרפה. מוטיב משותף (האב שהרים סכין על בנו), והשיפוט הפוך. |
| 17.3i | gavāṃ trīṇi śatāni tvam avr̥ṇīthā mad Aṅgira | שלוש מאות פרות בחרת על פני, בן אַנְגִּירַס!" | `וַיִּמְכְּרוּ אֶת יוֹסֵף לַיִּשְׁמְעֵאלִים בְּעֶשְׂרִים כָּסֶף` (בראשית לז:כח) | equivalent | מחיר של אדם. מוטיב משותף, לא מקור. |
| 17.4g | nāpāgāḥ śaudrān nyāyād asaṃdheyaṃ tvayā kr̥tam \\ | לא סרת מדרך השׁוּדְרָה; מה שעשית אין לו תקנה." | `אָרוּר כְּנָעַן:  עֶבֶד עֲבָדִים יִהְיֶה לְאֶחָיו` (בראשית ט:כה) | divergence | גם שם בן שופט את אביו (או אב את בנו) במונחים של מעמד: מי שעשה מעשה שפל יורד אל מעמד העבדים. כאן הבן מוריד את אביו הברהמין ל"דרך השודרה". מוטיב משותף (חטא שמוריד במעמד), לא מקור. |
| 17.5d | asthān, maitasya putro bhūr mamaivopehi putratām \\ | הוא עמד (שם). אַל תהיה בנו – בוא והיה לי לבן!" | `וַיְהִי לָהּ לְבֵן; וַתִּקְרָא שְׁמוֹ מֹשֶׁה` (שמות ב:י) | equivalent | "היה לו לבן" היא לשון האימוץ המקראית, והיא מתרגמת כאן את *úpa √i putratā́m*, "לבוא אל הבנוּת". מוטיב משותף (אימוץ של ילד שניצל ממוות), לא מקור. |
| 17.6f | jyeṣṭho me tvam putrāṇāṃ syās tava śreṣṭhā prajā syāt \ | "אתה תהיה הגדול בבני; צאצאיך יהיו המעולים; | `אֶפְרַיִם וּמְנַשֶּׁה כִּרְאוּבֵן וְשִׁמְעוֹן יִהְיוּ לִי` (בראשית מח:ה) | equivalent | יעקב מאמץ את בני יוסף ומשווה אותם לבכורים; כאן הבן המאומץ נעשה "הגדול" (*jyéṣṭha*), מעל מאה בנים טבעיים. מוטיב משותף (המאומץ שנעשה בכור), לא מקור. |
| 17.7g | ye keca bhrātaraḥ sthanāsmai jyaiṣṭhyāya kalpadhvam \\ | וכל האחים שאתם – הסכימו לבכורה שלו!" | `כִּי הוּא רֵאשִׁית אֹנוֹ לוֹ מִשְׁפַּט הַבְּכֹרָה` (דברים כא:יז) | equivalent | הבכורה כמעמד משפטי שיש לו זכויות. אבל בתורה האב אינו רשאי להעביר את הבכורה מן הבכור (דברים כא:טז); כאן האב מעביר אותה בגלוי, וזקוק להסכמת הבנים. מוטיב משותף, לא מקור. |
| 18.2b | tān anuvyājahārāntān vaḥ prajā bhakṣīṣṭeti. | עליהם גזר: "צאצאיכם יקבלו לחלקם את הקצוות." | `אָרוּר כְּנָעַן:  עֶבֶד עֲבָדִים יִהְיֶה לְאֶחָיו` (בראשית ט:כה) | equivalent | אב גוזר על חלק מבניו (או מצאצאיו) גורל של שוליים, ומסביר בכך את מוצאם של עמים. |
| 18.2b | tān anuvyājahārāntān vaḥ prajā bhakṣīṣṭeti. | עליהם גזר: "צאצאיכם יקבלו לחלקם את הקצוות." | `וְהוּא יִהְיֶה פֶּרֶא אָדָם יָדוֹ בַכֹּל וְיַד כֹּל בּוֹ; וְעַל פְּנֵי כָל אֶחָיו יִשְׁכֹּן` (בראשית טז:יב) | equivalent | בן שנדחה הוא אבי עם שחי בשולי העולם המיושב. מוטיב משותף (סיפור מוצא של עמים "פראים" כבנים שנדחו), לא מקור. |
| 18.2d | udantyā bahavo bhavanti Vaiśvāmitrā dasyūnām bhūyiṣṭhāḥ | רבים יושבים מעבר לגבולות; בני וִישְׁוָמִיטְרָה הם רוב הדַּסְיוּ. | `וְגַם אֶת בֶּן הָאָמָה לְגוֹי אֲשִׂימֶנּוּ:  כִּי זַרְעֲךָ הוּא` (בראשית כא:יג) | divergence | גם בבראשית הבן שנדחה נעשה אבי עם; אבל ישמעאל זוכה להבטחה, ובני וישוומיטרה הגדולים לקללה. מוטיב משותף, לא מקור. |
| 18.5a | te vai putrāḥ paśumanto vīravanto bhaviṣyatha \ | "אתם, הבנים, תהיו בעלי בהמות, בעלי גיבורים, | `יַעַבְדוּךָ עַמִּים וְיִשְׁתַּחֲוֻ (וְיִשְׁתַּחֲווּ) לְךָ לְאֻמִּים הֱוֵה גְבִיר לְאַחֶיךָ` (בראשית כז:כט) | equivalent | ברכת האב לבן הנבחר, ובצידה קללה. מוטיב משותף, לא מקור. |
| 18.9a | adhīyata Devarāto rikthayor ubhayor r̥ṣih \ | לדֵּוַרָאטָה, החוזה, ניתנו שני העיזבונות: | `כִּי אֶת הַבְּכֹר בֶּן הַשְּׂנוּאָה יַכִּיר לָתֶת לוֹ פִּי שְׁנַיִם בְּכֹל אֲשֶׁר יִמָּצֵא לוֹ` (דברים כא:יז) | equivalent | הבכור מקבל כפליים. כאן ה"גדול" החדש מקבל שתי ירושות. מוטיב משותף, לא מקור. |
| 18.11a | tad dhotā rājñe 'bhiṣiktāyācaṣṭe | אותו מספר כוהן־הקריאה למלך שיצקו עליו. | `וַיִּקַּח שְׁמוּאֵל אֶת פַּךְ הַשֶּׁמֶן וַיִּצֹק עַל רֹאשׁוֹ` (שמואל-א י:א) | divergence | גם בישראל המלך מוקדש ביציקה; אבל שם יוצקים שמן על הראש, וכאן מים ונוזלים מעורבים על כל הגוף. מוטיב משותף (יציקה כטקס המלכה), לא מקור. |
| 18.13a | om ity r̥caḥ pratigara, evaṃ tatheti gāthāyā. | "אוֹם" – התשובה לפסוק; וכך "כן" – לגאתה. | `וְעָנוּ כָל הָעָם וְאָמְרוּ אָמֵן` (דברים כז:טו) | equivalent | הסכמה טקסית קבועה לדברים שנאמרו. "אוֹם" אינה מתורגמת כ"אמן", כי היא הברה קדושה שאין לה משמעות מילונית; ה"כן" (*tathā́*) הוא ה"אמן" האנושי. מוטיב משותף, לא מקור. |
| 18.16a | sahasram ākhyātre dadyāc chatam pratigaritra ete caivāsane, | אלף יתן למספר, מאה לעונה, וגם את המושבים הָאֵלֶּה; | `וַיִּמְכְּרוּ אֶת יוֹסֵף לַיִּשְׁמְעֵאלִים בְּעֶשְׂרִים כָּסֶף` (בראשית לז:כח) | divergence | הסיפור על בן שנמכר בעד מאה ובעד מאתיים נגמר בשכר: אלף למספר, מאה לעונה. מוטיב משותף (מחיר), והאירוניה היא של הברהמנה עצמה. |
| 18.17a | putrakāmā hāpy ākhyāpayeram̐l, labhante ha putrām̐l labhante ha putrān | גם המשתוקקים לבנים יניחו לספר אותו; הם משיגים בנים, הם משיגים בנים. | `אֶל הַנַּעַר הַזֶּה הִתְפַּלָּלְתִּי; וַיִּתֵּן יְהוָה לִי אֶת שְׁאֵלָתִי` (שמואל-א א:כז) | equivalent | הבן שניתן בזכות תפילה. מוטיב משותף, לא מקור. |

### Parallels index (AB7.1-12)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2.7a | yadi śarīrāṇi na vidyeran parṇa śaraḥ ṣaṣṭim trīṇi ca śatāni āhṛtya teṣām puruṣa rūpakam iva kṛtvā tasmin tām āvṛtam kuryuḥ | אם לא יימצאו שרידי־הגוף – אחרי שיביאו שלוש מאות ושישים קני־עלים, ויעשו מהם מעין צורת־אָדָם, יעשו בה את סדר־הטקס ההוא. | `וַיִּיצֶר יְהוָה אֱלֹהִים אֶת הָאָדָם עָפָר מִן הָאֲדָמָה` (בראשית ב:ז) | divergence | גם כאן עושים "אדם" מחומר, אבל לא כדי שיחיה: הבובה היא תחליף לגוף המת, כדי שישרפו אותו באשותיו. מוטיב משותף לתרבויות שלא נפגשו (צורת אדם עשויה בידיים), לא מקור; הכיוון הפוך. |
| 5.2d | atha enat dakṣiṇena pāṇinā abhimṛśya japati divam tṛtīyam devān yajñaḥ agāt tatas mā draviṇam āṣṭa antarikṣam tṛtīyam pitṝn yajñaḥ agāt tatas mā draviṇam āṣṭa pṛthivīm tṛtīyam manuṣyān yajñaḥ agāt tatas mā draviṇam āṣṭa | ואז, אחרי שייגע בו ביד ימין, הוא לוחש: "אֶל השמים, שליש – אֶל האֵלִים הלך הזבח: משם יגיע אליי נכס! אֶל חלל האוויר, שליש – אֶל האבות הלך הזבח: משם יגיע אליי נכס! אֶל הארץ, שליש – אֶל בני האנוש הלך הזבח: משם יגיע אליי נכס!" | `כֹּל אֲשֶׁר בּוֹ מוּם לֹא תַקְרִיבוּ: כִּי לֹא לְרָצוֹן יִהְיֶה לָכֶם` (ויקרא כב:כ) | divergence | במקרא מנחה פגומה נפסלת (), ואילו כאן גם מה שנשפך "מגיע" לאֵלִים בכוח הנוסח. מוטיב משותף לתרבויות שלא נפגשו, לא מקור. |
| 10.3b | śraddhā patnī satyam yajamānaḥ śraddhā satyam tat iti uttamam mithunam | האמונה – האשה; האמת – בעל־הזבח; האמונה והאמת – זה הזוג העליון. | `לֹא טוֹב הֱיוֹת הָאָדָם לְבַדּוֹ; אֶעֱשֶׂה לּוֹ עֵזֶר כְּנֶגְדּוֹ` (בראשית ב:יח) | divergence | גם כאן האדם לבדו אינו שלם, והזבח צריך זוג; אבל מי שאין לו אִשָּׁה ממלא את החסר במושגים: האמונה היא אשתו. מוטיב משותף לתרבויות שלא נפגשו (האדם כחצי של זוג), לא מקור. |
| 12.2i | tena eva tat jyotiṣā mṛtyum tamaḥ chāyām tarati | באור הזה הוא עובר את מָוֶת, את החושך, את הצל. | — | equivalent | `גַּם כִּי-אֵלֵךְ בְּגֵיא צַלְמָוֶת לֹא-אִירָא רָע כִּי-אַתָּה עִמָּדִי` (תהילים כג:ד) – שם "צל" ו"מוות" מתמזגים במלה אחת; כאן הם שלושה שמות לדבר אחד (מוות = חושך = צל), והאש־השמש היא הדרך לעבור אותם. מוטיב משותף לתרבויות שלא נפגשו (הצל והחושך כמוות, האור כהצלה), לא מקור. |

### Parallels index (AB7.19-34)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 19.1a | prajāpatiḥ yajñam asṛjata | פְּרַגָ'אפַּתִי שילח את הזבח. | `בְּרֵאשִׁית בָּרָא אֱלֹהִים אֵת הַשָּׁמַיִם וְאֵת הָאָרֶץ` (בראשית א:א) | divergence | הדבר הראשון שהבורא "משלח" כאן אינו העולם אלא הזבח, ומן הזבח יוצאים הכוחות והמעמדות. מוטיב משותף לתרבויות שלא נפגשו (סדר הבריאה כסדר של עולם חברתי), לא מקור; ההודים לא באו במגע עם ישראל. |
| 24.2a | saḥ hutvā āhutim āhavanīyam upatiṣṭheta na agneḥ devatāyāḥ emi na gāyatryāḥ chandasaḥ na trivṛtaḥ stomāt na brahmaṇaḥ bandhoḥ mā me agniḥ tejaḥ ādita mā gāyatrī vīryam mā trivṛt stomaḥ āyuḥ mā brāhmaṇāḥ brahma yaśaḥ kīrtim saha tejasā vīryeṇa āyuṣā brahmaṇā yaśasā kīrtyā indram devatām upaimi triṣṭubham chandaḥ pañcadaśam stomam somam rājānam kṣatram prapadye kṣatriyaḥ bhavāmi devāḥ pitaraḥ pitaraḥ devāḥ yaḥ asmi sa san yaje svam me idam iṣṭam svam pūrtam svam śrāntam svam hutam tasya me ayam agniḥ upadraṣṭā ayam vāyuḥ upaśrotā asau ādityaḥ anukhyātā idam aham yaḥ eva asmi saḥ asmi iti | אחרי שינסוך נסך, יעמוד לפני אש־הנסכים: "אינני הולך מאַגְנִי – הָאֵל, לא מן הגָּאיַטְרִי – המשקל, לא מ(השבח) התלת־שזור – השבח, לא מן הקרבה – של הנֹּסַח. אַל ייקח ממני אַגְנִי את הזוהר, אַל הגָּאיַטְרִי את הגבורה, אַל (השבח) התלת־שזור את החיים, אַל הברהמינים את הנֹּסַח, את הכבוד, את התהילה. עם הזוהר, הגבורה, החיים, הנֹּסַח, הכבוד, התהילה – אֶל אִינְדְּרָה – הָאֵל אני בא, אֶל הטְרִישְׁטוּבְּה – המשקל, אֶל (השבח) בן החמישה־עשר – השבח, אֶל סוֹמָה – המלך; אֶל השלטון אני נכנס; קְשַׁטְרִיָּה אני נעשה. אֵלִים־אבות, אבות־אֵלִים! מי שאני – בהיותי הוא, אני זובח. שלי הזבוח הזה, שלי הנתון, שלי העמל, שלי הנסוך. על זה – אַגְנִי הזה הוא המשגיח שלי, וָאיוּ הזה – השומע, השמש ההיא – המכריז. זה אני: מי שאני – הוא אני." | `וַיֹּאמֶר אֱלֹהִים אֶל מֹשֶׁה אֶהְיֶה אֲשֶׁר אֶהְיֶה` (שמות ג:יד) | divergence | הנוסחה *yo 'smi so 'smi* "מי שאני – הוא אני" מזכירה בצורתה את תשובת האל למשה, אבל כאן מדבר אדם, מלך, שחוזר אל זהותו המעמדית אחרי שהיה "ברהמין" לזמן. הדמיון הוא של תבנית לשון (טאוטולוגיה של זהות), לא של תוכן; לא מקור. מוטיב משותף לתרבויות שלא נפגשו, לא מקור. |
| 30.2b | nyagrodhasya avarodhāḥ ca phalāni ca audumbarāṇi āśvatthāni plākṣāṇi abhiṣuṇuyāt | את השלוחות־היורדות של הנְיַגְרוֹדְהָה ואת הפירות, ואת (פירות) האוּדוּמְבַּרָה, האַשְׁוַתְּהָה והפְּלַקְשָׁה – יסחט. | `וַיֹּאמְרוּ הָעֵצִים לַתְּאֵנָה: לְכִי אַתְּ מָלְכִי עָלֵינוּ` (שופטים ט:י); `וַתֹּאמֶר לָהֶם הַתְּאֵנָה הֶחֳדַלְתִּי אֶת מָתְקִי וְאֶת תְּנוּבָתִי הַטּוֹבָה` (שופטים ט:יא) | equivalent | בשני המקומות העץ ומלכות קשורים זה בזה, והתאנה עומדת במרכז: במשל יותם התאנה מסרבת למלוך, וכאן תאנת הבניאן היא "השלטון של העצים" (31.3a) ופירותיה הם משקה המלך. מוטיב משותף לתרבויות שלא נפגשו (העץ כסמל המלך), לא מקור. |
| 30.4d | parokṣa priyāḥ iva hi devāḥ | כי האֵלִים הם כמו אוהבי־העקיף. | `כְּבֹד אֱלֹהִים הַסְתֵּר דָּבָר; וּכְבֹד מְלָכִים חֲקֹר דָּבָר` (משלי כה:ב) | equivalent | גם במשלי האל מכובד בהסתר, והמלך – בחקירה; כאן המלך מקבל את הסוד מפי הכוהן. מוטיב משותף לתרבויות שלא נפגשו (האל אוהב את הנסתר), לא מקור. |

### Parallels index (AB8)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5.1a | athātaḥ punarabhiṣekasyaiva | ועתה מכאן – על היציקה־השנייה. | `וַיִּקַּח שְׁמוּאֵל אֶת פַּךְ הַשֶּׁמֶן וַיִּצֹק עַל רֹאשׁוֹ וַיִּשָּׁקֵהוּ; וַיֹּאמֶר הֲלוֹא כִּי מְשָׁחֲךָ יְהוָה עַל נַחֲלָתוֹ לְנָגִיד` (שמואל-א י:א) | equivalent | גם במקרא המלך נעשה מלך ביציקה על הראש, בידי איש־אלוהים, והפועל הוא `יצק`, אף שהמושג הוא "משיחה". מוטיב משותף לתרבויות שלא נפגשו (יציקה על ראש המלך בידי כוהן), לא מקור: הודו לא באה במגע עם ישראל. |
| 7.3a | yābhir indram abhyaṣiñcat prajāpatiḥ somaṃ rājānaṃ varuṇaṃ yamam manum tābhir adbhir abhiṣiñcāmi tvām ahaṃ rājñāṃ tvam adhirājo bhaveha | שבהם יצק פְּרַגָ'אפַּתִי על אִינְדְּרָה, על סוֹמָה המלך, על וַרוּנָה, על יָמָה, על מָנוּ – במים ההם יוצק אני עליך: היה אתה כאן מלך־על של המלכים! | — | equivalent | `מַלְכָּא מֶלֶךְ מַלְכַיָּא: דִּי אֱלָהּ שְׁמַיָּא מַלְכוּתָא חִסְנָא וְתָקְפָּא וִיקָרָא יְהַב לָךְ` (דנייאל ב:לז) – "מלך המלכים" כתואר של המלך הגדול, ובמקרא – מלכות שניתנה מאת האל. מוטיב משותף לתרבויות שלא נפגשו (המלכות ניתנת מלמעלה, והמלך הוא מלך על מלכים), לא מקור. |
| 12.2a | te devā abruvan saprajāpatikā ayaṃ vai devānām ojiṣṭho baliṣṭhaḥ sahiṣṭhaḥ sattamaḥ pārayiṣṇutama imam evābhiṣiñcāmahā iti tatheti tad vai tad indram eva | האֵלִים, יחד עם פְּרַגָ'אפַּתִי, אמרו: "זה מן האֵלִים – החסון ביותר, החזק ביותר, הגובר ביותר, הממשי ביותר, המיטיב להעביר יותר מכולם: עליו נצוק!" – "כן." – ועל אִינְדְּרָה (יצקו). | `וַיֹּאמְרוּ הָעֵצִים לַתְּאֵנָה: לְכִי אַתְּ מָלְכִי עָלֵינוּ` (שופטים ט:י) | equivalent | האֵלִים, כמו העצים במשל יותם, בוחרים מלך מתוכם; כאן הם בוחרים בחזק, ושם – הטובים מסרבים והאטד מסכים. מוטיב משותף לתרבויות שלא נפגשו (בחירת מלך בידי בני מינו), לא מקור. |
| 12.5a | tam etasyām āsandyām āsīnaṃ viśve devā abruvan na vā anabhyutkruṣṭa indro vīryaṃ kartum arhaty abhy enam utkrośāmeti tatheti taṃ viśve devā abhyudakrośann imaṃ devā abhyutkrośata samrājaṃ sāmrājyam bhojam bhojapitaraṃ svarājaṃ svārājyaṃ virājaṃ vairājyaṃ rājānaṃ rājapitaram parameṣṭhinam pārameṣṭhyaṃ kṣatram ajani kṣatriyo 'jani viśvasya bhūtasyādhipatir ajani viśām attājani purām bhettājany asurāṇāṃ hantājani brahmaṇo goptājani dharmasya goptājanīti | כשהוא יושב על הכס הזה, אמרו כָּל־הָאֵלִים: "אִינְדְּרָה, כל עוד לא הכריזו עליו, אינו יכול לעשות גבורה; נכריז עליו!" – "כן." – כָּל־הָאֵלִים הכריזו עליו: "הכריזו, אֵלִים, על זה: מלך עליון – מלכות־העל; שופע – אבי־השופעים; מולך־בעצמו – מלכות־עצמית; מולך־במרחב – מלכות־המרחב; מלך – אבי־המלכים; עומד־בפסגה – העמידה־בפסגה! השלטון נולד, הקְשַׁטְרִיָּה נולד; השר של כל היצורים נולד; אוכל השבטים נולד; שובר המבצרים נולד; הורג האַסוּרוֹת נולד; נוצר הנֹּסַח נולד; נוצר המשפט נולד!" | `וַיָּרִעוּ כָל הָעָם וַיֹּאמְרוּ יְחִי הַמֶּלֶךְ` (שמואל-א י:כד) | equivalent | גם שאול נעשה מלך בקריאת העם אחרי היציקה; כאן הקוראים הם האֵלִים, ובטקס האנושי (17.5a) – "עושי־המלך". מוטיב משותף לתרבויות שלא נפגשו (ההכרזה כחלק מן ההמלכה), לא מקור. |
| 15.2a | yāṃ ca rātrīm ajāyathā yāṃ ca pretāsi tad ubhayam antareṇeṣṭāpūrtaṃ te lokaṃ sukṛtam āyuḥ prajāṃ vṛñjīya yadi me druhyer iti | "בין הלילה שבו נולדת ובין (הלילה) שבו תמות – (מה ש)בין שניהם: את הזבוח־והנתון שלך, את העולם, את העשוי־היטב, את החיים, את הצאצאים אחטוף ממך, אם תשקר לי!" | `וַיִּכְרֹת יְהוֹיָדָע אֶת הַבְּרִית בֵּין יְהוָה וּבֵין הַמֶּלֶךְ וּבֵין הָעָם לִהְיוֹת לְעָם לַיהוָה; וּבֵין הַמֶּלֶךְ וּבֵין הָעָם` (מלכים-ב יא:יז) | equivalent | גם שם, בהמלכת יואש, הכוהן הוא שקושר את המלך בהתחייבות; כאן ההתחייבות היא כלפי הכוהן עצמו, וערבונה – כל חיי המלך ועולמו הבא. מוטיב משותף לתרבויות שלא נפגשו (הכוהן מחייב את המלך בשבועה בשעת ההמלכה), לא מקור. |
| 20.1a | indriyaṃ vā etad asmiṃlloke yad dadhi yad dadhnābhiṣiñcatīndriyam evāsmiṃs tad dadhāti raso vā eṣa oṣadhivanaspatiṣu yan madhu yan madhvābhiṣiñcati rasam evāsmiṃs tad dadhāti tejo vā etat paśūnāṃ yad ghṛtaṃ yad ghṛtenābhiṣiñcati teja evāsmiṃs tad dadhāty amṛtaṃ vā etad asmiṃlloke yad āpo yad adbhir abhiṣiñcaty amṛtatvam evāsmiṃs tad dadhāti | החלב החמוץ הוא העוצמה בעולם הזה: משום שהוא יוצק עליו בחלב חמוץ – את העוצמה הוא שם בו בזה. הדבש הוא המיץ שבצמחים ובאדוני־היער: משום שהוא יוצק עליו בדבש – את המיץ הוא שם בו בזה. החמאה המזוקקת היא הזוהר של הבהמות: משום שהוא יוצק עליו בחמאה מזוקקת – את הזוהר הוא שם בו בזה. המים הם האלמוות בעולם הזה: משום שהוא יוצק עליו במים – את האלמוות הוא שם בו בזה. | `אֶרֶץ זָבַת חָלָב וּדְבָשׁ` (שמות ג:ח) | divergence | החלב והדבש הם גם במקרא סמלי השפע; כאן הם ממש נוצקים על ראש המלך, ושפע הארץ עובר אל גופו. מוטיב משותף לתרבויות שלא נפגשו (חלב ודבש כשפע), לא מקור. |
| 21.10a | na mā martyaḥ kaścana dātum arhati viśvakarman bhauvana māṃ didāsitha nimaṅkṣye 'haṃ salilasya madhye moghas ta eṣa kaśyapāyāsa saṃgara iti | "שום בן־תמותה אינו רשאי לתת אותי; וִישְׁוַקַרְמַן בְּהָאוּוַנָה, ביקשת לתת אותי – אשקע אני בתוך המים; שווא הייתה הבטחתך זו לקַשְׁיַפָּה!" | `וְהָאָרֶץ לֹא תִמָּכֵר לִצְמִתֻת כִּי לִי הָאָרֶץ` (ויקרא כה:כג) | divergence | גם בתורה אין אדם רשאי להעביר את הארץ לצמיתות, כי היא של האל; כאן האדמה עצמה מדברת ומסרבת. מוטיב משותף לתרבויות שלא נפגשו (הארץ אינה קניין של המלך), לא מקור. |
| 24.6a | agnir vā eṣa vaiśvānaraḥ pañcamenir yat purohitas tasya vācy evaikā menir bhavati pādayor ekā tvacy ekā hṛdaya ekopastha ekā tābhir jvalantībhir dīpyamānābhir upodeti rājānaṃ sa yad āha kva bhagavo 'vātsīs tṛṇāny asmā āharateti tenāsya tāṃ śamayati yāsya vāci menir bhavaty atha yad asmā udakam ānayanti pādyaṃ tenāsya tāṃ śamayati yāsya pādayor menir bhavaty atha yad enam alaṃkurvanti tenāsya tāṃ śamayati yāsya tvaci menir bhavaty atha yad enaṃ tarpayanti tenāsya tāṃ śamayati yāsya hṛdaye menir bhavaty atha yad asyānāruddho veśmasu vasati tenāsya tāṃ śamayati yāsyopasthe menir bhavati | המועמד־בראש הוא אַגְנִי וַאישְׁוָנָרָה, בעל חמשת החצים. בדיבורו – חץ אחד; ברגליו – אחד; בעורו – אחד; בלבו – אחד; באבר־מינו – אחד. בהם, בוערים, לוהטים, הוא עולה אל המלך. מה שהוא (המלך) אומר: "היכן, נכבד, שהית? הביאו לו עשב!" – בזה הוא משקיט לו את זה – את החץ שבדיבורו. ומה שמביאים לו מים לרגליים – בזה הוא משקיט לו את זה – את החץ שברגליו. ומה שמקשטים אותו – בזה הוא משקיט לו את זה – את החץ שבעורו. ומה שמשביעים אותו – בזה הוא משקיט לו את זה – את החץ שבלבו. ומה שהוא שוכן בלי מעצור בביתו – בזה הוא משקיט לו את זה – את החץ שבאבר־מינו. | `יֻקַּח נָא מְעַט מַיִם וְרַחֲצוּ רַגְלֵיכֶם; וְהִשָּׁעֲנוּ תַּחַת הָעֵץ` (בראשית יח:ד) | equivalent | מים לרגליים, מקום לנוח, מאכל: מנהגי האירוח של אברהם לאורחיו האלוהיים; כאן הם הדרך "להשקיט" את הכוהן, שהוא אש. מוטיב משותף לתרבויות שלא נפגשו (אירוח האורח הקדוש), לא מקור. |
| 27.4a | bhūr bhuvaḥ svar om amo 'ham asmi sa tvaṃ sa tvaṃ asy amo 'haṃ dyaur aham pṛthivī tvaṃ sāmāham ṛk tvaṃ tāv eha saṃvahāvahai purāṇyasmāt mahābhayāt tanūr asi tanvam me pāhi | "בְּהוּר, בְּהוּוַס, סוּוַר! אוֹם! אני זה, אתה הוא; אתה הוא, אני זה; אני השמים, אתה הארץ; אני הנעימה, אתה הפסוק; שנינו – בוא, נוביל יחד! מן הפחד הגדול, מבצרים (?) – גוף אתה, את גופי שמור!" | `וְאֵרַשְׂתִּיךְ לִי לְעוֹלָם` (הושע ב:כא) | equivalent | הנוסח הוודי משתמש בברית הנישואין כדימוי לקשר בין שני צדדים שאינם בני זוג; בהושע – בין האל לעמו, כאן – בין הכוהן למלך. מוטיב משותף לתרבויות שלא נפגשו (הברית כנישואין), לא מקור. |
