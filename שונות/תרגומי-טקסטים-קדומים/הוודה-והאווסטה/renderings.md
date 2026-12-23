# Renderings – the Vedic and Avestan corpus (`הוודה-והאווסטה/`)

Binding for every text of the corpus (guidelines §6.6). Fixed by the coordinator of Round 5 run 1 (2026-10-30) before the
first line; the translators propose additions and changes in their `project.md` sections ("Proposals"), and the
coordinator merges them here (§11). The verifier (`vedic_tools.py verify`) reads §3.1 (names) and §8 (formulas) from this
file; the reserved words and traps (§5, §7) are in the tool (`vedic_tools.py gates` prints them).

## 1. The texts and the bases
| KEY | Text | Base (our line data: `vedic_tools.py data KEY`) | Line unit |
|---|---|---|---|
| RV… | the Rigveda hymns | VedaWeb, the Zurich text with its human-made morphology (CC BY 4.0; committed TSVs) | the pāda (`1a`) |
| SB1.8.1, SB1.2.3 | Śatapatha Brāhmaṇa (Mādhyandina) 1.8.1.1–10; 1.2.3.6–9 | TITUS (Weber 1855, accented; TITUS forbids republication: local TSV) | kaṇḍikā + TITUS sentence (`1a`, `1b`) |
| MBH3.185 | Mahābhārata 3.185 (Matsya) | GRETIL (the BORI critical text; local TSV) | the half-śloka (`1a`, `1c`, `17e`); a bare number = the speaker line |
| VD2 | Vīdēvdād 2 (Yima) | CAB, the basis edition's linguistic corpus (= Geldner's numbering; local TSV) | the stanza (`1`…`43`) |
| AB7 | Aitareya Brāhmaṇa 7.13–18 (Śunaḥśepa) | TITUS (Aufrecht 1879; local TSV) | the TITUS line inside a sentence (`13.1a`) – prose lines and the gāthās' half-verses |
| KU1 | Kaṭha Upaniṣad, adhyāya 1 (vallīs 1–3) | GRETIL TEI (CC BY-NC-SA; committed TSV) | the half-verse (`1.1a` = vallī 1, verse 1, first half) |
| AB7.1-12, AB7.19-34, AB8 | Aitareya Brāhmaṇa 7.1–12, 7.19–34, 8.1–28 (Round 9 run 3; with AB7 = the whole of pañcikās 7–8) | DCS (Hellwig's Digital Corpus of Sanskrit, CC BY 4.0; committed TSVs, `../sources/DCS/`): the analysed text with a lemma and morphology per word | khaṇḍa + DCS line + sentence (`13.2b`); one DCS sentence = one Hebrew line |
| AIU, TU1–3, KSU1–4, KENA, MUU | the Aitareya, Taittirīya, Kauṣītaki (= Śāṅkhāyana Āraṇyaka 3–6), Kena (= Jaiminīya Upaniṣad Brāhmaṇa 4.18–21) and Muṇḍaka Upaniṣads (Round 9 run 3) | DCS, as above | section(s) + DCS line + sentence (`1.2.3a`: TU vallī 1, anuvāka 2, DCS line 3, first sentence); a verse is usually one or two DCS lines |
| ISA, PRU, MAU, SVU | the Īśā (Kāṇva), Praśna, Māṇḍūkya and Śvetāśvatara Upaniṣads (Round 9 run 3) | GRETIL TEI (CC BY-NC-SA 4.0; committed TSVs): the root text (Īśā, Praśna: the bold text inside Śaṅkara's commentary) | ISA, SVU: the half-verse (`1a`; `1.1a`); PRU, MAU: section + sentence at the daṇḍas (`1.2b`; `7a`) |
| CHU1 … CHU8 | the Chāndogya Upaniṣad, whole, one key per prapāṭhaka (Round 11 run 5) | GRETIL TEI, in the same way as BAU: the bold root text inside the commentary (five sections restored: 3.15.5, 4.7.1–2, 6.2.4, 8.3.5), with DCS's lemma and morphology aligned by script (DCS has no analysis of 2.13, 2.14, 7.16) | prapāṭhaka.khaṇḍa.section + clause at the daṇḍas (`6.8.7d`) |
| BAU1.1-3 … BAU6.3-5 | the Bṛhadāraṇyaka Upaniṣad, Kāṇva recension, whole, in twelve parts (Round 10 run 6) | GRETIL TEI (CC BY-NC-SA 4.0; the bold root text inside Śaṅkara's commentary, checked by its editors against Limaye–Vadekar 1958 and TITUS; committed TSV), **with DCS's lemma and morphology per word aligned to it by script** | adhyāya.brāhmaṇa.section + clause at the daṇḍas (`2.4.5a`; after `z` come `za`, `zb` …) |

- The **TITUS texts are written without word division** where Weber and Aufrecht print Devanāgarī-style sandhi
  (`avanégyamudakamā́jahruryáthedám`): the `פירוק` divides the words. The edition's abbreviation dots (`...`, ŚB 1.2.3.6)
  stand for repeated phrases: the Hebrew expands them in `( )`.
- **The DCS text (Round 9 run 3)** is an *analysed* text, not the transmitted one: sandhi is resolved and compounds are
  split (`kena iṣitam patati` for *keneṣitaṃ patati*, `sarva vidyā pratiṣṭhām`); a few AB 8 chapters keep the sandhi
  text. DCS's `_` (an unanalysed particle) is replaced by the word's lemma. **DCS can omit a line** (Muṇḍaka 1.1.2ab
  *atharvaṇe yāṃ pravadeta brahmā …* is not in it): compare every section with Hume 1921 / Keith 1920 and record each
  gap in the annotated file (`[…]` + a note), never fill it from memory.
- **The GRETIL Praśna** marks the root text in bold inside Śaṅkara's commentary, and the input bolded commentary words
  in places (2.9: corrected in `vedic_tools.py` `PRASNA_FIX`): compare each section with Hume, and report any further
  commentary words.
- **The CAB text** separates words by dots (`yimō. srīrō.`), marks emendations with `+`, and keeps the long repeated
  blocks of Vd 2 in full (unlike its "without repetitions" label).
- RV 1.32 is **aligned with the fifth-day dossier** (`../מיתוסים-אוגריתיים/3-תיק-היום-החמישי/annotated-RV.rtl.md`,
  stanzas 1, 2, 4, 5, 8, 11): `verify` requires the same Hebrew in both files for those pādas; a revision is made in both
  files at once (§9).

## 2. Hebrew conventions
### 2.1 The line
- **One pāda = one Hebrew line** (RV, MBh's half-ślokas, the Kaṭha's half-verses, the gāthās of AB); the sentence runs
  over the line ends as in the source. The prose units (ŚB, AB, Vd) are one Hebrew line each, however long.
- **Speech:** the Brāhmaṇas and the Avesta mark speech by `iti` at its end; the Hebrew opens it with a colon and closes it
  with a quotation mark only where needed for sense (`אמר: "…"`), and never translates `iti` as a word.
- Sanskrit particles: `ha`, `vai`, `vā́ u` (narrative emphasis in the Brāhmaṇas) are not translated (the פירוק says
  so); `íti` closes speech; `iva` / `ná` (after a noun) = `כְּ־` / `כְּמוֹ`; `kíla` = `בֶּאֱמֶת`; `nú` = `עַתָּה`.

### 2.2 Sanskrit and Avestan in the Hebrew apparatus
In the apparatus, Sanskrit and Avestan words are written in Latin transliteration in italics or backticks (`*rétas*`,
`` `vr̥trám` ``), never in Hebrew letters (the names excepted).

### 2.3 Transcription of names into Hebrew (for names not in §3)
- Consonants: k `ק`, kh `ק` (with a note), g `ג`, gh `ג`, c `צ׳`, ch `צ׳`, j `ג׳`, jh `ג׳`, ṭ / t `ט`, ṭh / th `ת`,
  ḍ / d `ד`, ḍh / dh `ד`, ṇ / n `נ`, p `פ`, ph `פ`, b `ב`, bh `ב`, m `מ`, y `י`, r `ר`, l `ל`, v `ו` (`וו` inside a
  word where it could be read as a vowel), ś / ṣ `ש`, s `ס`, h `ה`, ṃ / ṁ `מ`, ḥ `ה` (or dropped at the word end).
  Avestan: ϑ `ת`, δ `ד`, γ `ג`, x `ח`, xᵛ `חוו`, š / ṣ̌ `ש`, ž `ז`, ŋ `נ`, β `ב`, f `פ`, z `ז`.
- Vowels: final -a `־ָה` (`אִינְדְּרָה`, `וַרוּנָה`), medial ā `א` where it helps (`נָארַדָה`), i / ī `י`, u / ū `ו`,
  e `ֵ`, o `וֹ`, ai `ַי`, au `ָאוּ`, ṛ `רִ` (`וְרִטְרָה`).
- **Vocalize every name at its first occurrence in each file** (the verifier checks the names of §3.1), and the names of
  §7 at every occurrence.

## 3. Names (binding; checked by script: where the source regex matches the folded line, the Hebrew must be in it)
Rows marked **(BAU)** apply to the Bṛhadāraṇyaka Upaniṣad only, **(CHU)** to the Chāndogya only, **(BAU, CHU)** to both. Rows marked **(RV 7)**, **(RV 2)**, **(RV 3)**, **(RV 4)**, **(RV 5)** or **(RV 6)** apply to the whole-book projects only – Book 7 (Round 7 run 1), Book 2 (Round 8 run 3), Book 3 (Round 9 run 1) Book 4 (Round 10 run 1) and Book 5 (Round 11 run 1) – every kind to every book. The regex is matched on the **folded** source (`vedic_tools.py` `fold`: lower case, no accents or diacritics, ś/ṣ/š =
s, ṛ = r, ϑ = th, ə = e, spaces around words). A name used as a common noun in another text (Agni = fire, Mitra =
friend, Vṛtra = obstacle) is written here only for the texts where it is a name (§3.2 says how the common noun is
rendered).

### 3.1 The table
| Source name | folded regex | Hebrew | ★ | Note |
|---|---|---|---|---|
| Indra | ` indr(?!iy\|ady)` | `אִינְדְּרָה` |  | the storm and warrior god; Av. Indra a demon (Vd 10.9) |
| Vṛtra (RV 1.32) | ` vrtr` | `וְרִטְרָה` |  | "the Obstruction" (√*vr̥* "cover, block"); the dossier's form |
| Tvaṣṭṛ | ` tvast(?!v)` | `תְּוַשְׁטָר` |  | the divine craftsman (the dossier's form) |
| Dānu (1.32.9) | ` danu(?!c\|m)` | `דָּאנוּ` |  | Vṛtra's mother |
| Varuṇa | ` varun` | `וַרוּנָה` |  | lord of the truth-order and its fetters (AB: the god who demands the son) |
| Mitra–Varuṇa (ŚB 1.8.1.7) | ` mitravarun` | `מִיטְרָה וְוַרוּנָה` | ★ |  |
| Soma | ` som(?!a \|ak\|y)` | `סוֹמָה` | ★ | the pressed drink and its god (`סומה` "blind") |
| Yama | ` yam(?:a\|ah\|am\|asya\|aya\|ena\|e\|o\|au\|ad\|an)\b` | `יָמָה` | ★ | "Twin"; the first mortal, king of the dead (`ימה` "to the sea") |
| Yamī | ` yami\b\| yamy\b\| yamyah\b\| yamyam\b` | `יָמִי` | ★ | his twin sister (`ימי` "days of") |
| Vivasvant | ` vivasv` | `וִיוַסְוַנְט` |  | father of Yama and Manu (Av. Vīuuaŋhvant, the cognate) |
| Saraṇyū | ` saranyu` | `סַרַנְיוּ` |  | Tvaṣṭṛ's daughter, Yama's mother (10.17) |
| Pūṣan | ` pus(?:a\|an\|anam\|nah\|ne\|nas\|na)\b` | `פּוּשָׁן` |  | guardian of roads and of the dead's way |
| Savitṛ | ` savit` | `סַוִיטָר` |  | the Impeller |
| Sarasvatī | ` sarasvat(?:i\|y)` | `סַרַסְוַתִי` |  | river and goddess |
| Aditi | ` aditi\b\| aditer\b\| aditeh\b` | `אַדִיטִי` | ★ | "Boundlessness", mother of the Ādityas (10.72) |
| Bṛhaspati | ` brhaspat` | `בְּרִהַסְפַּתִי` |  | Lord of the Formulation |
| Brahmaṇaspati | ` brahmanas ?pat` | `בְּרַהְמַנַסְפַּתִי` |  | the same god (10.72.2) |
| Prajāpati | ` prajapat` | `פְּרַגָ'אפַּתִי` |  | "Lord of creatures / offspring" (10.121.10; AB 7) |
| Hiraṇyagarbha | ` hiranyagarbh` | `עֻבַּר הַזָּהָב` |  | translated (an epithet): "the golden embryo" |
| Viśvakarman | ` visvakarm` | `וִישְׁוַקַרְמַן` |  | "All-Maker" |
| Mātariśvan | ` matarisv` | `מָאטַרִישְׁוַן` |  |  |
| Rudra | ` rudr` | `רוּדְרָה` |  |  |
| Parjanya | ` parjany` | `פַּרְגַ'נְיָה` |  | the rain god (7.103) |
| Aṅgiras(es) | ` angir` | `אַנְגִּירַס` |  | the ancestral priest-seers (10.14) |
| Agni (RV) | ` agn` | `אַגְנִי` |  | **RV only**: the fire is the god; elsewhere *agní* "fire" = `אֵשׁ` (§3.2) |
| Manu | ` man(?:u\|uh\|ur\|um\|una\|ave\|oh\|or)\b` | `מָנוּ` | ★ | the first sacrificer, father of mankind; the flood's survivor (`מנו` "they counted") |
| Hariścandra | ` hariscandr` | `הַרִישְׁצַנְדְּרָה` |  | the king (AB 7.13) |
| Rohita (AB) | ` rohit` | `רוֹהִיטָה` |  | his son |
| Nārada | ` narad(?!h)` | `נָארַדָה` |  | the sage |
| Śunaḥśepa | ` sunahsep` | `שׁוּנַהְשֵׁפָּה` |  | "Dog's Tail" (a note) |
| Ajīgarta | ` ajigart` | `אַגִ'יגַרְטָה` |  | his father; Sauyavasi `סָאוּיַוַסִי` |
| Viśvāmitra | ` visvamitr` | `וִישְׁוָמִיטְרָה` |  |  |
| Vasiṣṭha | ` vasisth` | `וַסִישְׁטְהָה` |  |  |
| Naciketas | ` naciket` | `נַצִ'יקֵטַס` |  | (KU) |
| Vājaśravas(a) | ` vajasrav` | `וָאגַ'שְׁרַוַס` |  | his father (KU) |
| Mṛtyu (Death) | ` mrtyu` | `מָוֶת` |  | translated, a name without the article (KU; RV 10.18): always vocalized (§7) |
| Mārkaṇḍeya | ` markandey` | `מַרְקַנְדֵּיָה` |  | the narrator (MBh) |
| Himavat (Himālaya) | ` himavat(?:ah\|as)\b` | `הִימָוַנְט` |  | the snow-mountain (MBh 3.185) |
| Naubandhana | ` naubandhan` | `נָאוּבַּנְדְהַנָה` |  | "Ship-Binding", the peak (a note) |
| Ahura Mazdā | ` ahur\w* mazd` | `אֲהוּרָה מַזְדָּה` |  | (Vd) "the Wise Lord" |
| Zaraθuštra | ` zarathustr` | `זָרָתוּשְׁטְרָה` |  | (Vd) |
| Yima | ` yim(?:a\|o\|ai\|ahe\|em\|om\|e)\b` | `יִימָה` | ★ | (Vd) = Vedic Yama (a cognate pair: the note) |
| Virāj | ` viraj(?!o \|ah \|ati)` | `וִירָאג'` |  | (10.90.5) the female principle born from the Man |
| the Sādhyas | ` sadhy` | `הַסָּאדְהְיָה` |  | (10.90) a class of ancient gods |
| Mārtāṇḍa | ` martand` | `מָארְטָאנְדָּה` |  | (10.72.8–9) "from the dead egg" |
| Ārmaiti | ` a?ra?mait` | `אָרְמַאִיטִי` |  | (Vd 2.10) the earth's goddess, "Right-mindedness" |
| Airyana Vaējah | ` airii?ene vaejah` | `אַירְיָנֶם וַאֵגָ'ה` |  | (Vd 2.20) "the Aryan Expanse" |
| Aryaman (RV 7) | ` aryam` | `אַרְיַמַן` |  | the Āditya of hospitality and of the bride's escort (Round 7 run 1) |
| Bhaga (RV 7) | ` bhag(?:a\|ah\|o\|am\|asya\|aya\|ena\|e)\b` | `בְּהַגָה` |  | the Āditya "Portion, Fortune" (7.41); the common noun *bhága* "portion" takes `[היתר שם: …]` |
| the Ādityas (RV 7) | ` aditya` | `אָדִיטְיָה` |  | Aditi's sons (Mitra, Varuṇa, Aryaman, Bhaga …); `הָאָדִיטְיָה` |
| the Maruts (RV 7) | ` marut` | `מַרוּטִים` | ★ | the storm troop, Rudra's sons (`מרוטים` "plucked": always vocalized) |
| the Aśvins (RV 7) | ` asvin` | `אַשְׁוִינִים` |  | the twin horsemen (precedent `האשוינים`, AB, RV 10.17) |
| Nāsatya (RV 7) | ` nasaty` | `נָאסַטְיָה` |  | the Aśvins' name ("the Nāsatyas") |
| Viṣṇu (RV 7) | ` visnu` | `וִישְׁנוּ` |  | the god of the three strides (precedent KU 3.9b) |
| Sudās (RV 7) | ` sudas(?!am\b)` | `סוּדָאס` |  | the Tṛtsu-Bharata king, Vasiṣṭha's patron (7.18, 7.33, 7.83) |
| the Tṛtsus (RV 7) | ` trts` | `טְרִטְסוּ` |  | Sudās's clan |
| the Bharatas (RV 7) | ` bharat(?:ah\|asya\|aya\|anam\|am\|ebhyah\|aih\|an\|as)\b` | `בְּהַרַטָה` |  | Sudās's people (Agni Bhārata) |
| Divodāsa (RV 7) | ` divodas` | `דִּיווֹדָאסָה` |  | Sudās's ancestor |
| Paijavana (RV 7) | ` paijavan` | `פַּיְגַ'וַנָה` |  | Sudās's patronymic |
| Agastya (RV 7) | ` agasty` | `אַגַסְטְיָה` |  | the seer (7.33) |
| Urvaśī (RV 7) | ` urvas` | `אוּרְוַשִׁי` |  | the apsaras, Vasiṣṭha's mother (7.33) |
| Kutsa (RV 7) | ` kuts` | `קוּטְסָה` |  | Indra's charioteer-companion |
| Śambara (RV 7) | ` sambar` | `שַׁמְבַּרָה` |  | the Dāsa chief of the ninety-nine forts |
| Paruṣṇī (RV 7) | ` parusn` | `פַּרוּשְׁנִי` |  | the river of the battle of the ten kings (7.18) |
| Yamunā (RV 7) | ` yamun` | `יַמוּנָה` |  | the river (7.18.19) |
| Dadhikrā(van) (RV 7) | ` dadhikr` | `דַּדְהִיקְרָא` |  | the divine racehorse (7.44) |
| Vāstoṣpati (RV 7) | ` vastospat` | `וָאסְטוֹשְׁפַּתִי` |  | "Lord of the dwelling" (7.54–55) |
| the Ṛbhus (RV 7) | ` rbhu` | `רִבְּהוּ` |  | the three craftsmen-gods (7.48) |
| Sarasvant (RV 7) | ` sarasvan` | `סַרַסְוַנְט` |  | Sarasvatī's male counterpart (7.96) |
| Vaiśvānara (RV 7) | ` vaisvanar` | `וַאישְׁוָנָרָה` |  | "belonging to all men", Agni's epithet, transliterated |
| Jātavedas (RV 7) | ` jatavedas` | `יודע־הנולדים` |  | Agni's epithet, translated (precedent RV 10.16) |
| Apāṃ Napāt (RV 7) | ` apam napa[td]` | `נכד המים` |  | the fire in the waters, translated (7.34–35, 47) |
| Mitra (RV 7) | ` mitr(?:a\|ah\|o\|am\|asya\|aya\|ena\|e\|au\|as\|ayoh)\b` | `מִיטְרָה` | ★ | alone (the god); the common noun *mitrá* "ally" takes `[היתר שם: …]` (part 1) |
| Bhāratī (RV 7) | ` bharati` | `בְּהָארַטִי` |  | the goddess of the Āprī hymns (7.2.8) |
| Nahus (RV 7) | ` nahus` | `נַהוּשׁ` |  | an ancestral people / king (7.6.5) |
| Jarūtha (RV 7) | ` jaruth` | `גָ'רוּתָה` |  | a demon slain by Agni (7.1.7, 7.9.6) |
| Gṛtsamada (RV 2) | ` grtsamad` | `גְּרִטְסַמַדָה` |  | the poet family of Book 2 (pl. "the Gṛtsamadas" `בני גְּרִטְסַמַדָה`, as *vásiṣṭhāḥ*; Round 8 run 3) |
| Śuṣṇa (RV 2) | ` susn` | `שׁוּשְׁנָה` |  | the demon "Hisser" slain by Indra (2.14, 2.19) |
| Dabhīti (RV 2) | ` dabhit` | `דַּבְּהִיטִי` |  | Indra's protégé (2.13, 2.15) |
| Sinīvālī (RV 2) | ` siniva` | `סִינִיוָאלִי` |  | the goddess of the new moon and of offspring (2.32) |
| Rākā (RV 2) | ` rak(?:a\|am\|e)\b` | `רָאקָא` |  | the goddess of the full moon (2.32) |
| Kuśika (RV 3) | ` kusik` | `קוּשִׁיקָה` |  | Viśvāmitra's clan (pl. *kuśikā́saḥ* "the Kuśikas" `בני קוּשִׁיקָה`, as the Gṛtsamadas; Round 9 run 1) |
| Vipāś (RV 3) | ` vipa(?:t\|sam)\b` | `וִיפָּאשׁ` |  | the river of 3.33 (the Beas) |
| Śutudrī (RV 3) | ` (?:s\|c?ch)utudri` | `שׁוּטוּדְרִי` |  | the river of 3.33 (the Sutlej) |
| Devaśravas (RV 3) | ` devasrav` | `דֵּוַשְׁרַוַס` |  | one of the two Bhāratas who churned the fire (3.23) |
| Devavāta (RV 3) | `(?<=devasrava) devavatah\b` | `דֵּוַוָאטָה` |  | the other (3.23.2b; not *devávant*, 7.18.22a) |
| the Kīkaṭas (RV 3) | ` kikat` | `קִיקַטָה` |  | a people whose cows give no milk to the sacrifice (3.53.14) |
| Pramaganda (RV 3) | ` pramagand` | `פְּרַמַגַנְדָה` |  | their chief (3.53.14) |
| Sasarparī (RV 3) | ` sasarpar` | `סַסַרְפַּרִי` |  | the speech given by Jamadagni's line (3.53.15–16) |
| Jamadagni (RV 3) | ` jamadagn` | `גַ'מַדַגְנִי` |  | the seer (3.53.15–16, 3.62.18) |
| the Saudhanvanas (RV 3) | ` saudhanvan` | `בְּנֵי סוּדְהַנְוַן` |  | the Ṛbhus, "sons of Sudhanvan" (3.60) |
| Vāmadeva (RV 4) | ` vamadev` | `וָאמַדֵוָה` |  | the poet of Book 4 (named once, 4.16.18a; Round 10 run 1) |
| Gotama (RV 4) | ` gotam` | `גּוֹטַמָה` |  | Vāmadeva's family (pl. *gótamāḥ* "the Gotamas" `בני גּוֹטַמָה`, as the Kuśikas; 4.4.11, 4.32.9, 12) |
| Trasadasyu (RV 4) | ` trasadasy` | `טְרַסַדַסְיוּ` |  | the Pūru king, "the half-god" (4.38.1, 4.42.8–9) |
| Purukutsānī (RV 4) | ` purukutsan` | `פּוּרוּקוּטְסָאנִי` |  | Trasadasyu's mother, Purukutsa's wife (4.42.9a) |
| Kṛśānu (RV 4) | ` krsanu` | `קְרִישָׁאנוּ` |  | the archer who shot at the soma-falcon (4.27.3d) |
| Sāhadevya (RV 4) | ` sahadev` | `סָאהַדֵוְיָה` |  | the prince of 4.15.7–10 ("son of Sahadeva"), Somaka |
| Somaka (RV 4) | ` somak` | `סוֹמַקָה` |  | the same prince (4.15.9c); vocalized against `סומה` |
| Sṛñjaya (RV 4) | ` srnjay` | `סְרִנְגַ'יָה` |  | Daivavāta's people / king (4.15.4a) |
| Atri (RV 5) | ` atr(?:i\|ih\|ir\|im\|er\|eh\|e\|aye\|ayah\|ayas\|ayo\|inam\|ibhyah\|ivat)\b` | `אַטְרִי` |  | the seer of Book 5 and his family (pl. *átrayaḥ* "the Atris" `בני אַטְרִי`, as the Gotamas; *atrivát* `כמו אַטְרִי`; Round 11 run 1); Book 7's form. The noun *atrín* "devourer" takes `[היתר שם: …]` |
| Svarbhānu (RV 5) | ` svarbhan` | `סְוַרְבְּהָאנוּ` |  | the *ā́sura* who struck the sun with darkness (5.40.5–9) |
| Śyāvāśva (RV 5) | ` syavasv` | `שְׁיָאוָואשְׁוָה` |  | "Dark-horse", the poet of the Marut cycle (5.52.1, 5.61.5, 5.81.5) |
| Saptavadhri (RV 5) | ` saptavadhr` | `סַפְּטַוַדְהְרִי` |  | the man caught in the tree (5.78.5–6) |
| Satyaśravas (RV 5) | ` satyasravas(?:i\|y)` | `סַטְיַשְׁרַוַס` |  | Satyaśravas Vāyya (`בן וַיְיָה`), the patron of 5.79 |
| Tryaruṇa (RV 5) | ` tryarun` | `טְרְיַרוּנָה` |  | the patron of 5.27 (Traivṛṣṇa `בן טְרִיוְרִשַׁן`) |
| Aśvamedha (RV 5) | ` asvamedh` | `אַשְׁוַמֵדְהָה` |  | a patron's name in 5.27.4–6, not the horse sacrifice |
| the Ruśamas (RV 5) | ` rusam` | `רוּשַׁמָה` |  | the people whose king gave four thousand cows (5.30.12–15) |
| Ṛṇaṃcaya (RV 5) | ` rnamcay` | `רִנַנְצַ'יָה` |  | their king (5.30.12, 14) |
| Rathavīti (RV 5) | ` rathavit` | `רַתְהַוִיטִי` |  | the patron in the hills (5.61.18–19) |
| Purumīḷha (RV 5) | ` purumil` | `פּוּרוּמִילְהָה` |  | 5.61.9 |
| Dvita (RV 5) | ` dvitaya\b` | `דְוִיטָה` |  | the seer or patron of 5.18.2a; the adverb *dvitā́* is another word |
| Śvaitreya (RV 5) | ` svaitrey` | `שְׁוַיטְרֵיָה` |  | 5.19.3a: a man (Geldner, Renou) or the fire (Jamison) |
| Br̥haduktha (RV 5) | ` brhadukth(?:o\|ah)\b` | `בְּרִהַדוּקְתְּהָה` |  | 5.19.3c; the form of AB 8.23.13a |
| Viśvasāman (RV 5) | ` visvasaman` | `וִישְׁוַסָאמַן` |  | 5.22.1a |
| Uśanā (RV 5) | ` usana\b` | `אוּשַׁנָא` |  | Kāvya Uśanas, Kutsa's and Indra's ally (5.29.9, 5.31.8); Book 4's form |
| Gaviṣṭhira (RV 5) | ` gavisthir` | `גַוִישְׁתִירָה` |  | the seer of 5.1.12c |
| Gaurivīti (RV 5) | ` gaurivit` | `גָּאוּרִיוִיטִי` |  | 5.29.11a |
| Vaidathina (RV 5) | ` vaidathin` | `וִידַתְהִין` |  | patronymic `בן־וִידַתְהִין` (4.16.13b, 5.29.11b) |
| R̥jiśvan (RV 5) | ` rjisv` | `רִגִ'ישְׁוַן` |  | the same man (4.16.13b, 5.29.11c) |
| Pipru (RV 5) | ` pipru` | `פִּיפְּרוּ` |  | a demon felled by Indra (2.14.5c, 4.16.13a, 5.29.11b) |
| Namuci (RV 5) | ` namuc` | `נַמוּצִ'י` |  | the Dāsa beheaded by Indra (2.14.5c, 5.30.7–8, 7.19.5d) |
| Babhru (RV 5) | ` babhru(?:dhut\|s catvar)` | `בַּבְּהְרוּ` |  | the poet of 5.30.11, 14; elsewhere *babhrú* is "brown" `חום` |
| the Navagvas (RV 5) | ` navagv` | `נַוַגְוָה` |  | the companions of the Aṅgirases (`הַנַּוַגְוָה`) |
| the Daśagvas (RV 5) | ` dasagv` | `דַשַׁגְוָה` |  | the same (`הַדַּשַׁגְוָה`) |
| Etaśa (RV 5) | ` etas(?:a\|ah\|o\|am\|e)\b` | `אֵטַשָׁה` |  | the Sun's horse; the plural is "dappled horses" (7.62.2b) |
| Turvaśa (RV 5) | ` turvas` | `טוּרְוַשָׁה` |  | with Yadu, a pair of peoples |
| Yadu (RV 5) | ` yadu\b\| yadav\| yadva(?:m\|h\|sya)?\b` | `יַדוּ` |  | 5.31.8a, 4.30.17a; *yā́dva* `בן־יַדוּ` (7.19.8c) |
| Anu (RV 5) | ` anav(?:as\|ah\|o\|asya)\b` | `אַנוּ` |  | the people "the Anus" `בני אַנוּ` (5.31.4a, 7.18.13c) |
| Purukutsa (RV 5) | ` paurukuts` | `פּוּרוּקוּטְסָה` |  | in Trasadasyu's patronymic `בן פּוּרוּקוּטְסָה` (5.33.8a, 7.19.3c) |
| Girikṣit (RV 5) | ` gairiksit` | `גִּירִיקְשִׁיט` |  | patronymic `בן …` (5.33.8d) |
| Marutāśva (RV 5) | ` marutasv` | `מַרוּטָאשְׁוָה` |  | patronymic `בן …` (5.33.9a) |
| Cyavatāna (RV 5) | ` cyavatan` | `צְ'יַוַטָאנָה` |  | 5.33.9c |
| Dhvanya (RV 5) | ` dhvany` | `דְהְוַנְיָה` |  | 5.33.10a |
| Lakṣmaṇa (RV 5) | ` laksmany` | `לַקְשְׁמַנָה` |  | patronymic `בן …` (5.33.10b) |
| Saṃvaraṇa (RV 5) | ` samvaranasya rs` | `סַמְוַרַנָה` |  | the seer of 5.33.10c; elsewhere *saṃváraṇa* is `סוגר` |
| Agniveśa (RV 5) | ` agnives` | `אַגְנִיוֵשָׁה` |  | patronymic `בן …` (5.34.9a) |
| Śatri (RV 5) | ` satri(?:m\|h\|r)\b` | `שַׁטְרִי` |  | 5.34.9b |
| Śrutaratha (RV 5) | ` srutarath` | `שְׁרוּטַרַתְהָה` |  | 5.36.6d |
| Kaṇva (RV 5) | ` kanv` | `קַנְוָה` |  | 5.41.4a; the family of Books 1 and 8 |
| Trita (RV 5) | ` trit(?:a\|ah\|as\|o\|am\|asya\|aya\|e)\b` | `טְרִיטָה` |  | an old god beside Indra and the Maruts (Av. Θrita `תְרִיתָה`) |
| Āptya (RV 5) | ` apty` | `אָאפְּטְיָה` |  | Trita's surname (5.41.9c) |
| Auśija (RV 5) | ` ausij` | `אָאוּשִׁיגָ'ה` |  | `בן אָאוּשִׁיגָ'ה` (4.21.6–7, 5.41.5c) |
| Vibhvan (RV 5) | ` vibhva\b\| vibhvatast` | `וִיבְּהְוַן` |  | one of the three Ṛbhus; the adjective *vibhū́* is `מקיף` |
| Dhiṣaṇā (RV 5) | ` dhisana(?:m\|ya)?\b` | `דְּהִישַׁנָה` |  | the goddess of the soma vessel and of gifts; pl. `הדְּהִישַׁנוֹת` |
| Diti (RV 5) | ` diti(?:m\|h\|s)\b` | `דִּיטִי` |  | beside Aditi (4.2.11d, 5.62.8d, 7.15.12c) |
| Saramā (RV 5) | ` sarama\b\| sarameya` | `סַרַמָא` |  | Indra's bitch, who found the cows (3.31.6a, 5.45.7–8) |
| Krivi (RV 5) | ` krivi` | `קְרִיוִי` |  | 2.17.6c, 2.22.2a, 5.44.4d |
| Rasā (RV 5) | ` rasa(?:ya\|nitabha)?\b` | `רַסָה` |  | the mythical river (4.43.6a, 5.41.15c, 5.53.9a); *rása* is `מיץ` |
| Anitabhā (RV 5) | ` \w*anitabha\b` | `אַנִיטַבְּהָא` |  | a river (5.53.9a) |
| Kubhā (RV 5) | ` kubha\b` | `קוּבְּהָא` |  | a river (5.53.9a) |
| Krumu (RV 5) | ` krumu` | `קְרוּמוּ` |  | a river (5.53.9a) |
| Sarayu (RV 5) | ` sarayu` | `סַרַיוּ` |  | a river (4.30.18b, 5.53.9c) |
| Tiṣya (RV 5) | ` tisy` | `טִישְׁיָה` |  | a star (5.54.13c; Av. Tištriia `תִּישְׁתְּרִיָה`) |
| Śyāva (RV 5) | ` syavaya\b` | `שְׁיָאוָה` |  | short for Śyāvāśva (5.61.9b); *śyāvá* is `שחום` |
| Vaidadaśvi (RV 5) | ` vaidadasv` | `וִידַדַשְׁוָה` |  | patronymic `בן …` (5.61.10b) |
| Taranta (RV 5) | ` taranta iva` | `טַרַנְטָה` |  | 5.61.10c |
| Dārbhya (RV 5) | ` darbhy` | `דַּרְבְּהָה` |  | patronymic `בן …` (5.61.17b) |
| Arcanānas (RV 5) | ` arcananas` | `אַרְצַ'נָאנַס` |  | 5.64.7e |
| Paura (RV 5) | ` paur(?:am\|aya)\b` | `פַּאוּרָה` |  | 5.74.4; *paurá* in 2.11.11d is `הממלא` |
| Cyavāna (RV 5) | ` cyavana(?:m\|ya\|j\|t)\b` | `צְ'יַוָאנָה` |  | the old man the Aśvins made young (5.74.5, 7.68.6, 7.71.5) |
| Sunītha (RV 5) | ` sunithe(?= saucad)` | `סוּנִיטְהָה` |  | 5.79.2a; elsewhere `טוב־ההנהגה` |
| Śucadratha (RV 5) | ` saucadrath` | `שׁוּצַ'דְרַתְהָה` |  | patronymic `בן …` (5.79.2a) |
| Vayya, Vāyya (RV 5) | ` vayy(?:e\|aya)\b` | `וַיְיָה` |  | 2.13.12b, 4.19.6b; `בן וַיְיָה` 5.79.1–3 |
| Trivr̥ṣan (RV 5) | ` traivrsn` | `טְרִיוְרִשַׁן` |  | patronymic `בן …` (5.27.1c) |
| Bharadvāja (RV 6) | ` bharadvaj` | `בְּהַרַדְוָאגַ'ה` |  | the poet of Book 6 and his family (pl. `בני בְּהַרַדְוָאגַ'ה`, as the Atris; the patronymic *bhā́radvāja* `בן בְּהַרַדְוָאגַ'ה`, 6.51.12b; *bharadvājavát* `כמו בְּהַרַדְוָאגַ'ה`); the Brāhmaṇas' and Upaniṣads' Bhāradvāja keeps its long ā (Round 12 run 1) |
| Tugra (RV 6) | ` tugr` | `טוּגְרָה` |  | 6.20.8c, 6.26.4c; Bhujyu's father, 6.62.6b |
| Vetasu (RV 6) | ` vetas(?:um\|ave)\b` | `וֵטַסוּ` |  | 6.20.8a, 6.26.4c |
| Daśoṇi (RV 6) | ` dason(?:im\|aye)\b` | `דַּשׁוֹנִי` |  | 6.20.4b, 8a |
| Daśadyu (RV 6) | ` dasadyu` | `דַּשַׁדְיוּ` |  | 6.26.4b |
| Tuji (RV 6) | ` tujim\b` | `טוּגִ'י` |  | 6.26.4d |
| Pīṭhīnas (RV 6) | ` pithinas` | `פִּיתְהִינַס` |  | 6.26.6c |
| Raji (RV 6) | ` rajim\b` | `רַגִ'י` |  | 6.26.6c |
| Pratardana (RV 6) | ` pratardan` | `פְּרַתַרְדַּנָה` |  | patronymic `בן …` (6.26.8c); the form of KSU 3 |
| Kṣatraśrī (RV 6) | ` ksatrasri` | `קְשַׁטְרַשְׁרִי` |  | 6.26.8c |
| Abhyāvartin (RV 6) | ` abhyavart` | `אַבְּהְיָאוַרְטִין` |  | the donor of 6.27.5b, 8c |
| Cayamāna (RV 6) | ` cayamanaya\b\|(?<=abhyavarti) cayamano` | `צַ'יַמָאנָה` |  | patronymic `בן …` (6.27.5b, 8c); *cā́yamāna* in 7.18.8d is a participle |
| Varaśikha (RV 6) | ` varasikh` | `וַרַשִׁיקְהָה` |  | 6.27.4b, 5a |
| the Vr̥cīvants (RV 6) | ` vrciv` | `וְרִצִ'יוַנְט` |  | 6.27.5–7 |
| Hariyūpīyā (RV 6) | ` d?hariyupi` | `הַרִיוּפִּייָא` |  | 6.27.5c: a place or a river |
| Yavyāvatī (RV 6) | ` yavyavat` | `יַוְיָאוַטִי` |  | 6.27.6b: a river |
| Pr̥thu (RV 6) | ` parthav` | `פְּרִתְהוּ` |  | *pārthavá* `בני פְּרִתְהוּ` (6.27.8d) |
| Tūrvayāṇa (RV 6) | ` turvayan` | `טוּרְוַיָאנָה` |  | 6.18.13d |
| Cumuri (RV 6) | ` cumur\|cumuri\b` | `צ'וּמוּרִי` |  | with Dhuni `דְּהוּנִי` (by hand: *dhúni* is also "roaring" `שואג`); 2.15.9a, 7.19.4c, 6.18.8b, 6.20.13b, 6.26.6b |
| Namī (RV 6) | ` namim\b` | `נַמִי` |  | 6.20.6c |
| Sāpya (RV 6) | ` sapyam\b` | `סָאפְּיָה` |  | Namī's surname or patronymic (6.20.6c) |
| Dyotana (RV 6) | ` dyotanaya` | `דְּיוֹטַנָה` |  | 6.20.8c (Grassmann, Geldner; Jamison: an adjective) |
| Dasa (RV 6) | ` uparam dasaya\b` | `דַּסָה` |  | 6.21.11d |
| Navavāstva (RV 6) | ` navavastv` | `נַוַוָאסְטְוָה` |  | 6.20.11c |
| Śāṇḍa (RV 6) | ` sando\b` | `שָׁאנְדָה` |  | a donor (6.63.9c) |
| Sumīḷha (RV 6) | ` sumilhe\b` | `סוּמִילְהָה` |  | 6.63.9b |
| Peruka (RV 6) | ` peruke` | `פֵּרוּקָה` |  | 6.63.9b |
| Puraya (RV 6) | ` purayasya\b` | `פּוּרַיָה` |  | 6.63.9a |
| Purupanthā (RV 6) | ` purupanth` | `פּוּרוּפַּנְתְהָא` |  | 6.63.10b |
| Br̥bu (RV 6) | ` brbu` | `בְּרִבּוּ` |  | the generous Paṇi carpenter (6.45.31–33) |
| Prastoka (RV 6) | ` prastok` | `פְּרַסְטוֹקָה` |  | 6.47.22a |
| Sārñjaya (RV 6) | ` sarnjay` | `סְרִנְגַ'יָה` |  | patronymic `בן …` (6.47.25b) |
| Aśvatha (RV 6) | ` asvathah payave` | `אַשְׁוַתְהָה` |  | 6.47.24c |
| Pāyu (RV 6) | ` payave\b` | `פָּאיוּ` |  | 6.47.24c; elsewhere *pāyú* is `שומר` |
| Varcin (RV 6) | ` varcin` | `וַרְצִ'ין` |  | 2.14.6c, 4.30.15a, 7.99.5c, 6.47.21d |
| Udavraja (RV 6) | ` udavraj` | `אוּדַוְרַגַ'ה` |  | 6.47.21d: a place |
| Vadhryaśva (RV 6) | ` vadhryasv` | `וַדְהְרְיַשְׁוָה` |  | Divodāsa's father (6.61.1b) |
| Br̥saya (RV 6) | ` brsay` | `בְּרִסַיָה` |  | 6.61.3b |
| the Paṇis (RV 6) | ` pan(?:im\|ir\|ih\|er\|eh\|inam\|imr\|imh\|in\|ayah)\b` | `פַּנִי` |  | the rich who give nothing (`הַפַּנִי`, as Books 7, 2, 3, 4, 5) |
| Atithigva (RV 6) | ` atithigv` | `אַתִיתִיגְוָה` |  | Divodāsa's other name (6.18.13b, 6.26.3d, 6.47.22c) |
| Dadhyañc (RV 6) | ` dadhyann` | `דַּדְהְיַנְץ'` |  | Atharvan's son (6.16.14a); the form of BAU 2.5 |
| Atharvan (RV 6) | ` atharv` | `אַתְהַרְוַן` |  | 6.15.17a, 6.16.13–14, 6.47.24b |
| Pāthya (RV 6) | ` pathyo vrsa` | `פָּאתְהְיָה` |  | the bull Pāthya, who kindled Agni (6.16.15a) |
| Tr̥kṣi (RV 6) | ` trks` | `טְרִקְשִׁי` |  | 6.46.8a |
| Druhyu (RV 6) | ` druhy(?:av\|u\|avas\|avah\|avo\|um)\b` | `דְּרוּהְיוּ` |  | 6.46.8a, 7.18 |
| Vadhrimatī (RV 6) | ` vadhrimat` | `וַדְהְרִימַטִי` |  | "she whose husband is a gelding" (6.62.7b) |
| Kākambīra (RV 6) | ` kakambir` | `קָאקַמְבִּירָה` |  | a tree (6.48.17a) |
| Yājñavalkya (BAU) | ` yajnavalky` | `יָאגְ'נַוַלְקְיָה` |  | the sage of BAU 2–4 (Round 10 run 6) |
| Maitreyī (BAU) | ` maitrey` | `מַיְטְרֵיִי` |  | his wife, "who spoke of brahman" (2.4, 4.5) |
| Kātyāyanī (BAU) | ` katyayan(?!iputr)` | `קָאטְיָאיַנִי` |  | his other wife |
| Janaka (BAU) | ` janak(?:o\|a\|ah\|as\|am\|asya)\b` | `גַ'נַקָה` |  | the king of Videha (KSU 4 precedent; not Jānaki, 6.3.10–11) |
| Videha (BAU) | ` vaideh\| videh` | `וִידֵהָה` |  | KSU 4 precedent; *janako vaidehaḥ* `גַ'נַקָה מלך וִידֵהָה` (as KSU 4's *kāśya* `מלך קָאשִׁי`) |
| Ajātaśatru (BAU) | `ajatasatr` | `אַגָ'אטַשַׁטְרוּ` |  | king of Kāśi (KSU 4) |
| Gārgya (BAU) | ` gargya(?:h\|s)?\b\| gargyo\b` | `גָּארְגְּיָה` |  | the proud Bālāki (KSU 4 precedent); the lineages |
| Gārgī (BAU) | ` gargi` | `גָּארְגִּי` |  | Gārgī Vācaknavī, the woman who questions twice (3.6, 3.8) |
| Uddālaka (BAU, CHU) | ` uddalak(?!ayan)` | `אוּדָּאלַקָה` |  | Uddālaka Āruṇi `אָרוּנִי` (KSU 1) |
| Śākalya (BAU) | ` sakaly` | `שָׁאקַלְיָה` |  | Vidagdha Śākalya, whose head bursts (3.9) |
| Dadhyañc (BAU) | ` dadhyann?\b\| dadhic` | `דַּדְהְיַנְץ'` |  | the seer with the horse's head (2.5); Ātharvaṇa `בן אַתְהַרְוַן` |
| Śvetaketu (BAU, CHU) | ` svetaket` | `שְׁוֵטַקֵטוּ` |  | (KSU 1) |
| Pravāhaṇa (BAU, CHU) | ` pravahan` | `פְּרַוָואהַנָה` |  | Pravāhaṇa Jaivali, the king who teaches the five fires (6.2) |
| Satyakāma (CHU) | ` satyakam(?:o\|a\|e\|aya)\b` | `סַטְיַקָאמָה` |  | Satyakāma Jābāla (4.4–4.14, 5.2.3; Round 11 run 5); the adjective *satyakāmaḥ* "whose desires are real" (8.1.5, 8.7) is not the name |
| Upakosala (CHU) | ` upakosal` | `אוּפַּקוֹסַלָה` |  | Satyakāma's student (4.10–4.15) |
| Raikva (CHU) | ` raikv(?!aparn)` | `רַיְקְוָה` |  | the man under the cart (4.1–4.3) |
| Jānaśruti (CHU) | ` janasrut` | `גָ'אנַשְׁרוּטִי` |  | the generous king (4.1–4.2) |
| Uṣasti (CHU) | ` usasti` | `אוּשַׁסְטִי` |  | the starving priest (1.10–1.11) |
| Sanatkumāra (CHU) | ` sanatkumar` | `סַנַטְקוּמָארָה` |  | "Ever-a-boy", Nārada's teacher (7.1, 7.26) |
| Skanda (CHU) | ` skanda` | `סְקַנְדָה` |  | the name given to Sanatkumāra at the end (7.26.2) |
| Virocana (CHU) | ` virocan` | `וִירוֹצַ'נָה` |  | the asura who goes to Prajāpati with Indra (8.7–8.9) |
| Rāhu (CHU) | ` rahu` | `רָאהוּ` |  | the demon who swallows the moon (8.13.1) |
| Somasavana (CHU) | ` somasavana` | `סוֹמָה־סַוַנָה` |  | the fig-tree in the world of *bráhman* (8.5.3) |
| Airaṃmadīya (CHU) | ` airammadiya` | `אַיְרַמַּדִייָה` |  | the lake there (8.5.3) |

### 3.2 Common nouns that are names elsewhere
- *agní* outside the RV (ŚB, AB, KU, MBh): `אֵשׁ` (the fire), and `אַגְנִי` only where the text speaks of the god.
- *sū́rya* `שֶׁמֶשׁ` (the RV's Sun is both; one Hebrew), *uṣás* `שַׁחַר` (the dossier), *dyú / dyáus* `שָׁמַיִם`
  (Father Sky in 10.10 and 1.32: `שָׁמַיִם`, a name without the article where personified), *pr̥thivī́* `אֶרֶץ`,
  *dyā́vāpr̥thivī́* `שָׁמַיִם וָאָרֶץ`, *vā́ta / vāyú* `רוּחַ` (§5.2).
- *mitrá* as a common noun "ally, friend" (10.34) = `רֵעַ` (vocalized).
- *Ka* "Who?" (10.121's refrain, read as a god's name in the Brāhmaṇas): the question `לְאֵיזֶה אֵל`; the god Ka only in
  the apparatus.

## 4. Grammar mapping (Vedic Sanskrit → Hebrew)
- **Imperfect, aorist and perfect of narrative → Hebrew past** (no vav-consecutive). The **injunctive** (the augmentless
  form: `vocam`, 1.32.1a) has no tense of its own: past or present by context, with a note. The **perfect** of a state
  (`véda` "knows") → present. The **present** → present or habitual.
- **Subjunctive, optative, imperative → future, wish (`יְהִי`, `נָא`), command.** The Brāhmaṇas' optative of rule
  (`juhuyāt` "he should offer") → `יַקְרִיב`-type future with the sense of a rule.
- **Participles** → Hebrew participles; the **absolutive** (-tvā, -ya: "having done") → a subordinate clause (`אחרי
  ש…`, `ב…`) or a coordinated past; **infinitives** → the Hebrew infinitive.
- **Middle voice** → reflexive only where it is reflexive; the **passive** (-ya-, the past participle in -ta) → נפעל /
  פֻּעַל.
- **Causatives** (-aya-) → הפעיל / פיעל by function (*janáya-* `הוֹלִיד`, *pāraya-* `הֶעֱבִיר`).
- **The dual** → `שְׁנֵי` / the Hebrew dual where natural (the twins, Heaven-and-Earth).
- **Cases:** instrumental `בְּ־` / `עַל יְדֵי`; dative `לְ־`; ablative `מִ־`; locative `בְּ־` / `עַל`; genitive `שֶׁל` or
  the construct.
- **Compounds:** a bahuvrīhi ("having X") → `בַּעַל X` / `שֶׁ־X לוֹ`, a tatpuruṣa → the construct; with a note on the
  compound in the פירוק.
- **Avestan** (Young Avestan of the Vīdēvdād) by the same rules; its *āat̰* "then" `אָז`, the question formula
  `pərəsat̰ … ahurəm mazdąm` (§8), and its dual / ablative as in Sanskrit.

## 5. Key terms (one source lemma = one Hebrew word; tags in the apparatus)
### 5.0 Echo control in a corpus that never met Israel
The Vedic and Avestan texts had **no contact with Israel** (Iran's contact with Judah came centuries after these texts
took shape, and the Vīdēvdād's written form is late: the note says so where it matters). Every parallel is a shared
motif, not a source: the apparatus says so in words (guidelines §1, §6.4). The cross-language principles of guidelines
§6.7 (2026-10-30) apply: the Akkadian corpora's cognate reservations (`עָבַר` *ebēru*, `לָקַח` *leqû*, `נָשָׂא`, `קָרָא`,
`שָׂם` …) **do not apply** here; the natural Hebrew by sense, [equivalent]. What is reserved here is the vocabulary of
the Bible passages the corpus is compared with (Gen 1–3, 6–9, 22; Lev 18): **§5.1–§5.2 and the tool's RESERVED list**.

### 5.1 The beginning (RV 10.129, 10.121, 10.72, 10.190, 10.90)
| Source | Hebrew | Not | Why |
|---|---|---|---|
| *ásat* / *sát* | `אַיִן` / `יֵשׁ` | `תֹּהוּ` | "non-existent / existent"; the philosophical Hebrew pair (with a note that it is ours) |
| *ágre* | `בַּתְּחִלָּה` | `בְּרֵאשִׁית` (reserved) | "at the front, in the beginning": Gen 1:1 in the apparatus [equivalent] |
| *prathamá* | `רִאשׁוֹן` |  |  |
| *támas* | `חֹשֶׁךְ` [equivalent] (gated: only *támas*) |  | 10.129.3 "darkness hidden by darkness" ↔ Gen 1:2 |
| *salilá* | `נַחְשׁוֹל` | `תְּהוֹם`, `מַיִם` | "flood, surge" (Grassmann "wogendes Wasser"): a word that is not Gen 1:2's |
| *ámbhas* | `מַיִם` | `תְּהוֹם` | 10.129.1d; *ā́pas* also `מַיִם` (a shared word, noted at their lines) |
| *gáhana* / *gabhīrá* | `אֵין לוֹ חֵקֶר` / `עָמֹק` | `תְּהוֹם` | "impenetrable" / "deep" (10.129.1d) |
| *rájas* | `מֶרְחָב` | `רָקִיעַ` | "the airy space, the middle realm" |
| *vyòman* | `מָרוֹם` | `רָקִיעַ` | *paramé vyòman* = `בַּמָּרוֹם הָעֶלְיוֹן` |
| *antárikṣa* | `חֲלַל הָאֲוִיר` | `רָקִיעַ` | the intermediate space |
| *ékam* | `אֶחָד` (*tád ékam* `הָאֶחָד הַהוּא`) |  | Deut 6:4 only in the apparatus (a link through the Hebrew) |
| *tápas* | `לַהַט` |  | "heat, (ascetic) ardour" |
| *kā́ma* | `חֵשֶׁק` | `תְּשׁוּקָה` (reserved: Gen 3:16) | the Hesiod corpus's ἔρος |
| *mánas* | `מַחְשָׁבָה` |  | "mind, thought" (the dossier's note at 1.32.8b "דעת" is a gloss) |
| *rétas* | `זֶרַע` [equivalent] (gated) |  | "seed, semen" (10.129.4–5); *bī́ja* (MBh) and Av. *taoxman* also `זֶרַע` (one Hebrew, three source words: noted) |
| *svadhā́* | `כֹּחַ עַצְמִי` (10.129) / `סְוַדְהָא` + note (the funeral hymns, the call to the Fathers) |  | a split by sense, recorded |
| *√sr̥j*, *visŕ̥ṣṭi* | `שִׁלַּח`, `הַשְׁלָחָה` | the root ברא (never) | "let go, emit"; the noun keeps the verb's root |
| *√bhū*, *ā́ √bhū* | `נִהְיָה` / `הָיָה` | the root ברא | "become, come into being" |
| *√as* | `הָיָה` |  | "be" |
| *√jan*, caus. *janáya-* | `נוֹלַד`, `הוֹלִיד` (dossier: `בהולידך`) |  |  |
| *gárbha* | `עֻבָּר` |  | 10.121.1, 7 |
| *√kr̥* | `עָשָׂה` |  |  |
| *√takṣ* | `חִשֵּׁל` throughout (the dossier) |  | "fashion, carve, forge" |
| *√dhā* | `הֶעֱמִיד` (and `שָׂם` by sense); *dhātár* = `הַמַּעֲמִיד` (§11.1) | `הַמְּסַדֵּר` (`סֵדֶר` = *r̥tá*) |  |
| *r̥tá* | `סֵדֶר` | `צֶדֶק`, `חֹק` | "the cosmic truth-order"; Av. *aša* (its cognate) also `סֵדֶר` [cognate across Indo-Iranian] |
| *satyá* | `אֱמֶת` |  |  |
| *púruṣa* | `אָדָם` [equivalent] (gated) | `אִישׁ` | 10.90 the cosmic Man (the name Puruṣa in the apparatus); ŚB 1.2.3 a human victim |
| *nár / nŕ̥* | `גֶּבֶר` |  |  |
| *mártya* | `בֶּן תְּמוּתָה` |  | "mortal" |
| *mánuṣa / mā́nuṣa / manuṣyà* | `אֱנוֹשׁ` / `אֱנוֹשִׁי` |  | "human (Manu's kin)"; the name Manu `מָנוּ` |
| *jána* | `עַם` / `אֲנָשִׁים` by sense |  |  |
| *rūpá* | `צוּרָה` | `צֶלֶם`, `דְּמוּת` (never) | Gen 1:26 in the apparatus |
| *devá* | `אֵל`, pl. `אֵלִים` (always vocalized) | `אֱלֹהִים` (never) | the hymns' gods; *devī́* `אֵלָה` |
| *ásura* | `אַסוּרָה` + note ("lord", the Av. *ahura*) |  |  |
| *yajñá*, *√yaj* | `זֶבַח`, `זָבַח` | `קָרְבָּן` | the same root in both (10.90.16 *yajñéna yajñám ayajanta*) |
| *havís* | `מִנְחָה` |  | "oblation" (10.121's refrain) |
| *√hu*, *āhuti* | `נָסַךְ`, `נֶסֶךְ` | `עֹלָה` (never) | pouring into the fire (ŚB 1.8.1.7, 9) |
| *√vidh* | `כִּבֵּד` |  | the refrain of 10.121 (§8) |
| *paśú* | `בְּהֵמָה` |  | "domestic / sacrificial animal" |
| *bráhman* (n.) | `נֹסַח` |  | "sacred formulation"; *brāhmaṇá* (a priest) `בְּרַהְמִין`; *brahmán* (m., a priest) `כֹּהֵן־הַנֹּסַח`. **In the Upaniṣads: `בְּרַהְמַן`** (§11.56) |
| *r̥ṣi* | `חוֹזֶה` |  | "seer"; *saptarṣi* `שִׁבְעַת הַחוֹזִים` |
| *kaví* | `מְשׁוֹרֵר` |  | "poet-sage" |
| *hŕ̥d* | `לֵב` |  |  |
| *loká* | `עוֹלָם` (*pitr̥loká* `עוֹלַם הָאָבוֹת`, *svargá loká* `עוֹלַם הָאוֹר`) | `מֶרְחָב` (= *rájas*) | "free space, world": settled 2026-10-30 (§11.1) to keep *rájas* `מֶרְחָב` alone |

### 5.2 The serpent and the waters (RV 1.32; the dossier's renderings, §9)
| Source | Hebrew | Note |
|---|---|---|
| *áhi* | `נָחָשׁ` (gated) | the dossier's comparison word; Av. *aži* also `נָחָשׁ` |
| *ā́pas* | `מַיִם` |  |
| *samudrá* | `יָם` |  |
| *vájra* | `וַגְ'רָה` (the dossier: `הַוַּגְ'רָה`) | Indra's weapon |
| *párvata* | `הַר` | ; *girí* also `הַר` (shared, noted) |
| *√han* | `הָרַג` |  |
| *dhenú* / *gó* | `פָּרָה` |  |
| *māyā́* | `תַּחְבּוּלָה` | not `כְּשָׁפִים` (Maqlû's) |

### 5.3 The flood (ŚB 1.8.1, MBh 3.185, Vd 2)
| Source | Hebrew | Not | Why |
|---|---|---|---|
| *ógha* | `שֶׁטֶף` | `מַבּוּל` (never) | "torrent, flood"; Gen 6–9 and the Mesopotamian corpus's *abūbu* = `מַבּוּל` in the apparatus |
| *saṃplava* / *jalaplava* (MBh) | `הֲצָפָה` | `מַבּוּל` |  |
| *náu* | `סְפִינָה` | `תֵּבָה` (never) | as *elippu* in the flood corpus |
| *mátsya* / *jhaṣa* | `דָּג` / `דַּג` (one Hebrew; noted) |  |  |
| *śŕ̥ṅga* | `קֶרֶן` |  | the fish's horn; MBh's *śr̥ṅga* of Himavat "peak" = `פִּסְגָּה` |
| *pā́śa* | `חֶבֶל` |  |  |
| *girí* | `הַר` |  | ŚB's "this northern mountain" `הָהָר הַצְּפוֹנִי הַזֶּה` |
| *pāraya-* (√*pr̥*) | `הֶעֱבִיר` | `הִצִּיל` | "carry across (the flood)", "save": the Hebrew keeps the image (a note) |
| *prajā́* | `צֶאֱצָאִים` | `בְּרִיּוֹת` (the root ברא) | "offspring, creatures" |
| *prajā́ti* | `הוֹלָדָה` |  |  |
| *prajā́kāma* | `מִשְׁתּוֹקֵק לְצֶאֱצָאִים` |  |  |
| *duhitár* | `בַּת` |  |  |
| *yóṣit* | `אִשָּׁה` (vocalized where `אִשֶּׁה` could be read) |  |  |
| *bī́ja* | `זֶרַע` (gated) |  | MBh 3.185.30's "all the seeds" ↔ Gen 7:3 `לְחַיּוֹת זֶרַע` |
| Av. *vara* | `מִתְחָם` |  | Yima's enclosure (the name *vara* in the note) |
| Av. *taoxman* | `זֶרַע` (gated) |  | Vd 2.25–28 |
| Av. *zima* | `חֹרֶף` |  | ↔ Gen 8:22 `וְקַיִץ וָחֹרֶף` |
| Av. *xšaϑra* | `מַלְכוּת` |  |  |
| Av. *daēnā* | `הַשְׁקָפָה` | `דָּת` (*dāta*'s) | as the Gāthās (`../האווסטה/renderings.md` §5.2); in Young Avestan "religion" (Vd 2.1's note). Was `דָּת` until the 2026-11-13 harmonization (§11.22): `דָּת` belongs to *dāta*, the source of the Hebrew loan |
| Av. *gaēϑā* | `בַּעֲלֵי הַחַיִּים` | the root יצר | "the living beings, the living world"; *astuuant* "bony, material" = `בַּעַל עֲצָמוֹת` |
| Av. *maṣ̌iia* | `אָדָם` |  | "man, mortal" |
| Av. *pasu* / *staora* | `צֹאן` / `בְּהֵמָה גַּסָּה` |  | small / large cattle |

### 5.4 The binding (AB 7.13–18, ŚB 1.2.3.6–9, KU 1)
| Source | Hebrew | Not | Why |
|---|---|---|---|
| *yū́pa* | `עַמּוּד הַזֶּבַח` | `מִזְבֵּחַ` | the sacrificial post |
| *√bandh*, *niyojana* | `כָּפַת`, `כְּפִיתָה` | the root עקד (never) | Gen 22:9 `וַיַּעֲקֹד` in the apparatus |
| *así* | `חֶרֶב` | `מַאֲכֶלֶת` (never), `סַכִּין` | the sacrificer's blade |
| *√śas*, *viśasana* | `נִתַּח`, `נִתּוּחַ` |  | cutting up the victim |
| *śamitár* | `הַמַּשְׁקִיט` + note | `הַשּׁוֹחֵט` | "the quietener" (the euphemism kept) |
| *ā́ √labh* | `תָּפַס` |  | seizing the victim |
| *médha* | `לְשַׁד הַזֶּבַח` | `עֶצֶם` (= *ásthi* "bone") | "the sacrificial essence" (Eggeling) |
| *áśva* / *gó* / *ávi* / *ajá* | `סוּס` / `שׁוֹר` (`פָּרָה` for the cow) / `כֶּבֶשׂ` / `תַּיִשׁ` | `אַיִל`, `שֶׂה` | ŚB 1.2.3.6 |
| *vrīhí* / *yáva* | `אֹרֶז` / `שְׂעוֹרָה` |  |  |
| *putrá* | `בֵּן` |  |  |
| *√yaj* (with the son as victim) | `זָבַח` | `הֶעֱלָה לְעֹלָה` | AB's *tena yajasva* "sacrifice with him" |
| *várа* (KU, a boon) | `מַשְׁאָלָה` |  | Naciketas's three boons |

### 5.5 The Rigveda, Book 7 (Round 7 run 1; pre-set by the coordinator before the first line, from the book's commonest lemmas: `vedic_tools.py freq RV7`)
The book is a **hymnal of one priestly family** (the Vasiṣṭhas): most of its words are the words of praise, gift and
help that every hymn uses. One Hebrew per lemma, from the first line to the last (★); the precedents of RV 10 / 1.32 /
the Brāhmaṇas hold where they exist (`freq` prints them). Pre-set here (translator 1 may revise a row, with a reason, in
its Proposals; later translators follow the merged table):
| Source | Hebrew | Why / note |
|---|---|---|
| *svastí* | `שָׁלוֹם` | precedent (KU 1.9b, RV 10.14.11d, *svastidā́* `נותן השלום`); the book's refrain F6 |
| √*pā* "protect" | `שָׁמַר` (`שמר על`) | precedent RV 10.17.4; √*pā* "drink" `שָׁתָה` (another root) |
| *sádā* | `תָּמִיד` |  |
| *śám* | `אֹשֶׁר` (*śáṃ naḥ* … *bhavatu* `לאושר יהיה לנו …`) | 7.35's refrain; not `שלום` (= *svastí*) nor `טוב` (gated) |
| *vásu* | `טוּב` (n., goods) / `טוֹב` (adj.) | licensed by the gate; the gods *vásavaḥ* `הַוַּסוּ` (a name, transliterated) |
| *rayí* | `עֹשֶׁר` | precedent |
| *rā́dhas* | `מַתָּת` | "bounty, the patron's gift" |
| *rátna* | `אוֹצָר` | precedent *suratna* `רבות־האוצרות` |
| *vā́ja* | `פְּרָס` | "prize, the stake of the contest"; *vājín* `זוכה־הפרס` (the horse: `סוס זוכה־הפרס`); not `שלל` (Akk. *šallatu*'s cognate) |
| *maghávan* | `בַּעַל־הַשֶּׁפַע` | precedent; of the patrons too (pl. `בעלי־השפע`) |
| *sūrí* | `נַדְבָן` | "patron (of the sacrifice)"; not `נדיב` (= *suvidátra*, Av. *spəṇta*) |
| √*av*, *ávas* | `עָזַר`, `עֶזְרָה` | precedent `יעזרו` (RV 10.15.1d); *ūtí* `סִיּוּעַ` |
| *śárman* | `מַחְסֶה` | "shelter, refuge" |
| *áṃhas* | `מְצוּקָה` | "narrowness, distress" |
| √*pr̥* caus. (*piprtam*), √*tr̥̄* | `הֶעֱבִיר` | precedent *pāraya-*; "carry across (troubles)" |
| √*mr̥ḍ* | `רִחֵם` | precedent RV 10.34.14a; F7 |
| *sumatí* | `רָצוֹן טוֹב` | precedent RV 10.14.6c |
| *bráhman* (n.) | `נֹסַח` | precedent (the Rigveda and the Brāhmaṇas only; the Upaniṣads `בְּרַהְמַן`, §11.56); *brahmakŕ̥ti* `עשיית הנוסח` |
| *dhī́* | `הֲגוּת` | precedent RV 10.10.1d; *dhītí* `הגייה` |
| *gír* | `שִׁיר` |  |
| *stóma*, √*stu*, *stotár* | `שֶׁבַח`, `שִׁבֵּחַ`, `מְשַׁבֵּחַ` | one root for the family |
| √*gr̥̄* "sing, praise", *jaritár* | `הִלֵּל`, `מְהַלֵּל` | precedent `הללו` (RV 10.15.6b) |
| √*juṣ* | `הִתְעַנֵּג` (`התענג על`) | precedent RV 10.15 |
| √*mad*, *máda* | `הִתְבַּסֵּם`, `הִתְבַּסְּמוּת` | soma's exhilaration (precedent RV 10.14.4d); not `שכרון` (Ugaritic *škrn*'s cognate) |
| *námas* | `קִדָּה` | "homage, the bow" (precedent AB 7.16.8d) |
| *havyá* | `תִּקְרֹבֶת` | "the offering"; *havís* keeps `מִנְחָה` |
| *adhvará* | `טֶקֶס` | "the (sacrificial) ceremony" |
| *hótar* | `כֹּהֵן־הַקְּרִיאָה` | precedent (AB) |
| *dūtá* | `שָׁלִיחַ` | Agni the messenger |
| *ródasī* | `שְׁתֵּי הַמַּחֲצוֹת` | "the two world-halves" (heaven and earth as a pair); *dyā́vāpr̥thivī́* keeps `שמים וארץ` |
| *sáhas*, *sūnúḥ sáhasaḥ* | `עֹז`, `בֶּן הָעֹז` | Agni "son of strength" |
| *śávas* | `עוֹצְמָה` (plene `עוצמה`, since 2026-12-23: the bare `בעצמה` reads "by herself") | *bála* keeps `כוח` |
| *ŕ̥tāvan* | `נֶאֱמַן הַסֵּדֶר` | the cousin-cognate of Av. *aṣ̌auuan* (§11.3; guidelines §6.7) |
| *amŕ̥ta* (a god, adj.) | `בֶּן־אַלְמָוֶת` | the noun *amŕ̥ta* / *amr̥tatvá* keeps `אלמוות` (plene) |
| *jyótis* | `אוֹר` | *svàr* keeps `האור` (the sun-world: noted where both meet) |
| *ā́rya* | `אָרְיָה` ★ | transliterated with a note ("the Ārya", the poets' own people; never "Aryan" in its modern sense); `אריה` "lion": always vocalized |
| *dā́sa* / *dásyu* | `דָּאסָה` / `דַּסְיוּ` | transliterated with a note (the poets' enemies, human and demonic) |
| *rakṣás*, *yātudhā́na* | `רַקְשָׁס`, `קוֹסֵם` | 7.104: the demons and the sorcerers; not the root כשף (Akk. *kaššāpu*'s cognate, Maqlû) |
| *vr̥trá* (not the name), *vr̥trahán* | `מַחְסוֹם`, `הוֹרֵג־וְרִטְרָה` | the name Vṛtra keeps §3.1 where the text means the serpent |

### 5.6 The Rigveda, Book 2 (Round 8 run 3; pre-set by the coordinator before the first line, from `vedic_tools.py freq RV2`)
Book 2 is a hymnal of one family too (the Gṛtsamadas); **Book 7's Hebrew binds every lemma it fixed** (§5.5, §11.10–§11.20,
§11.22, and its files: `freq` and `lexmap` print them) – one Hebrew per lemma across the two books. Pre-set here, for the
words Book 2 uses much more than Book 7 or that Book 7 left open (translator 1 may revise a row, with a reason, in its
Proposals; later translators follow the merged table):
| Source | Hebrew | Why / note |
|---|---|---|
| *bṛhád vadema vidáthe suvī́rāḥ* | `נדבר נא (בקול) רם במועצה, רבי־גיבורים` | the family refrain (F9, 22 hymns): √*vad* `דיבר`, *bṛhánt* `רם` (Book 7), *vidátha* `מועצה` (Book 7; Jamison "ritual distribution" in the note), *suvī́ra* `רב־גיבורים` (Book 7); `(בקול)` for the adverbial neuter |
| *vidátha* | `מוֹעֵצָה` | Book 7's word (the ritual assembly where the gifts are shared out); *vidathya* `של המועצה` |
| √*vad* | `דִּבֵּר` | √*vac* keeps `אמר`, √*brū* `אמר` (Book 7) |
| *ukthyà* | `רָאוּי־לָאֲמִירָה` | 14× in Book 2, absent from Book 7; from *ukthá* `אמירה` (the 2026-11-13 pair) |
| *dákṣiṇā* | `שְׂכַר־הַכּוֹהֲנִים` | "the priestly gift" (in the Indra closing stanza personified as a cow, *maghónī*); RV 10.18.10c and KU 1.2a precedents; *mīḍhá* keeps the bare `שָׂכָר` (the Avestan cognate rule); *dákṣiṇa* "right / south" `ימין` / `דרום` |
| *maghónī* | `בַּעֲלַת־הַשֶּׁפַע` | the feminine of *maghávan* `בעל־השפע` |
| *r̥tú* | `עוֹנָה` | the ritual season (2.36–37 the season-cups; precedent RV 10.18.5b, 7.103.9b); *r̥túbhiḥ* `עם העונות` |
| *r̥ṇá*, *r̥ṇayā́* | `חוֹב`, `גּוֹבֵה־הַחוֹב` | precedent AB 7.13.4a (2.23.17, 2.27.4, 2.28.9) |
| *duṣvápnya* | `חֲלוֹם רַע` | not in Book 2 (the pre-set row's "2.28.10" was wrong: that pāda has *svápne* "in sleep"; translator 4); kept for the later books |
| *bheṣajá*, *jálāṣa* | `תְּרוּפָה`, `מַרְפֵּא` | Rudra 2.33 (precedents 7.46.3c, 7.35.6c) |
| *ā́gas*, *énas*, √*muc*, √*mr̥ḍ*, √*hr̥̄*, *héḷas*, *pā́śa* | `אשמה`, `עוון`, `שחרר`, `רחם`, `זעף`, `רוגז`, `חבל` | the Varuṇa vocabulary of Book 7 (§11.18); 2.27–29, 2.33; **never** the root חטא, `פשע`, `סליחה`, `וידוי`, `חרון` (§7.4) |
| *bráhmaṇas páti* | `בְּרַהְמַנַסְפַּתִי` | §3.1 (the name); *bŕ̥haspáti* `בְּרִהַסְפַּתִי` – the same god, two names, kept apart as the hymns keep them |
| *apā́ṃ nápāt* | `נכד המים` | §3.1 (RV 7) |

### 5.7 The Rigveda, Book 3 (Round 9 run 1; pre-set by the coordinator before the first line, from `vedic_tools.py freq RV3` and the book's repeated pādas)
Book 3 is the hymnal of the Viśvāmitras (the Kuśikas): 29 hymns to Agni (3.1–29), 24 to Indra (3.30–53, with the
dialogue of Viśvāmitra and the rivers, 3.33), the All-Gods' "one great lordship" (3.55), and the closing hymns with the
Gāyatrī (3.62.10). **Books 7 and 2 bind every lemma they fixed** (§5.5, §5.6, §11.10–§11.28; `freq` and `lexmap` print
them) – one Hebrew per lemma across the three books. Pre-set here (translator 1 may revise a row, with a reason, in its
Proposals; later translators follow the merged table):
| Source | Hebrew | Why / note |
|---|---|---|
| *mahád devā́nām asuratvám ékam* | `גדולה היא שררת הָאֵלִים האחת` | the refrain of 3.55 (22×, F12): *asuratvá* `שְׂרָרָה` ("lordship", the *ásura*'s quality; *ásura* keeps Book 7's transliteration `אַסוּרָה`); `אסורות` would read "forbidden" – never transliterate the abstract; Deut 6:4 only in the apparatus, as a shared motif ([divergence]: one lordship of many gods) |
| *śunáṃ huvema maghávānam índram / asmín bháre nŕ̥tamaṃ vā́jasātau / śr̥ṇvántam ugrám ūtáye samátsu / ghnántaṃ vr̥trā́ṇi saṃjítaṃ dhánānām* | `למזל נקרא נא לבעל־השפע, אינדרה,` / `לגברי ביותר בפשיטה הזאת, בזכייה בפרס,` / `השומע, העז, לסיוע בהתגוששויות,` / `ההורג מחסומים, מנצח־ההון.` | the Viśvāmitra Indra refrain (12×: 3.30.22, 31.22, 32.17, 34.11, 35.11, 36.11, 38.10, 39.9, 43.8, 48.5, 49.5, 50.5; F13): *śuná* `מַזָּל` ("luck, success", Geldner *zum Glück*; `הצלחה` is √*sādh*'s `הביא להצלחה`; Book 2's *śū́na* "lack" `חוסר` is another word – check the accent), √*hū* `קרא` (Book 7), *bhára* `פשיטה` (Book 7), *nŕ̥tama* `הגברי ביותר` (Book 7), *vā́jasāti* `זכייה בפרס` (Book 7), *ūtí* `סיוע`, *samád* `התגוששות` (Book 7), *vr̥trá* pl. `מחסומים` (§5.5), *saṃjít* = *dhanajít* `מנצח־ההון` (Book 2) |
| *íḷām agne purudáṃsaṃ saníṃ góḥ / śaśvattamáṃ hávamānāya sādha / syā́n naḥ sūnús tánayo vijā́vā / ágne sā́ te sumatír bhūtv asmé* | `רוויה, אַגְנִי, רבת־נפלאות, זכייה בפרות,` / `תמיד־ביותר, לקורא (לך), הָבֵא להצלחה;` / `יהי לנו בן, תולדה, מגופנו;` / `אַגְנִי, יהי רצונך הטוב הזה עמנו.` | the Agni refrain (7×: 3.1.23, 5.11, 6.11, 7.11, 15.7, 22.5, 23.5; F14): *íḷā* `רְוָיָה` (Book 7 *íḍā*; the goddess Iḷā of the Āprī hymn 3.4.8 `אִילָה`), *purudáṃsa* `רב־הנפלאות` (Book 7), *saní* `זכייה` (Books 7, 2), *śaśvattamá* `תמיד־ביותר` (Book 2), √*sādh* `הביא להצלחה` (Books 7, 2), *tánaya* `תולדה`, *vijā́van* `מגופנו` ("bodily, own": Grassmann, MW, Geldner; translator 1, 2026-11-15), *sumatí* `רצון טוב` |
| *asuratvá* | `שְׂרָרָה` | see F12 (also outside 3.55) |
| *śuná* | `מַזָּל` | see F13 |
| *íḷā*, *iḷā́yās padé* | `רְוָיָה`, `בְּעִקְּבוֹת הָרְוָיָה` | the "track of Refreshment" where the fire is set down (3.23.4, 3.29.3–4): the cow-goddess's footprint – say so in the note |
| *yū́pa* | `עַמּוּד הַזֶּבַח` | 3.8 (§5.4); *vánaspáti* "lord of the wood" `אדון־היער` (Books 7 and 2; translator 1) |
| *araṇí*, √*manth* | `עֲצֵי־הַשִּׁפְשׁוּף` (Book 7), `חָבַץ` (*mathitá* `שנחבץ`) | the fire drill: the lower and the upper stick, the mother and the father of Agni; √*manth* "churn" = Hebrew `חבץ` (churning milk), the coordinator's ruling of 2026-12-18 (the pre-set `חבט` "beat" was wrong; translator 3 found the dictionaries for "churn") |
| *puroḍā́ś* | `עוּגַת־זֶבַח` | Book 7 (7.18.6a); 3.28, 3.52 |
| *Viśvāmitra*, *Gāthin* | §3.1 | 3.33, 3.53 (*gāthin* is not in the text; the father's name only in the Anukramaṇī) |
| *tát savitúr váreṇyam bhárgo devásya dhīmahi / dhíyo yó naḥ pracodáyāt* | (translator 7; read Jamison on 3.62.10 first) | the Gāyatrī (3.62.10): *dhīmahi* is √*dhā* (root aorist optative middle: "may we receive / set in us"), not √*dhī* "meditate" (the later reading – put it in the note); *váreṇya* `הראוי־לבחירה` (Book 2); *bhárgas* `זוהר` → check `lexmap`; √*cud* caus. `דרבן` (Book 7) |

### 5.8 The Upaniṣads and the Aitareya Brāhmaṇa 7–8 (Round 9 run 3; pre-set by the coordinator before the first line from the Kaṭha's and AB 7.13–18's precedents – drafts, which the dictionaries and the first translator may overrule with a reason)
| Source | Hebrew | Not | Why |
|---|---|---|---|
| *ātmán* | `נֶפֶשׁ` (the reflexive "himself" by sense: `עצמו`) | `נְשָׁמָה` (never), `עצמי` | the Kaṭha and AB 7.13 precedent; a first-occurrence note per text: "the self" |
| *bráhman* (n.) | **`בְּרַהְמַן`** (always vocalized, no article; *brahmaloka* `עולם בְּרַהְמַן`) – since 2026-12-23, the user's decision, §11.56 | `נֹסַח` (the rendering until then: a modern ear hears "version"), `אלוהות`, `האחד`, `המוחלט` | the name itself; the note at its first occurrence in each text says that it is the Rigveda's `נֹסַח`, and what it has become. AB 7–8 keep `נֹסַח` |
| *brahmán* (m., the priest) / *brāhmaṇá* | `כוהן־בְּרַהְמַן` (AB 7–8: `כוהן־הנוסח`) / `ברהמין` | | AB 7.16 / KU precedents |
| *Brahmā* (the god, Muṇḍaka 1.1.1, Kauṣītaki 1) | `בְּרַהְמָא` | `בְּרַהְמַן` | the masculine personal god |
| *prāṇá* (pl. "the breaths, the vital powers") | `נְשִׁימָה` / `הנשימות` | `רוּחַ`, `נְשָׁמָה` (§7) | §7.2 |
| *mánas* / *vā́c* / *cákṣus* / *śrótra* (the faculties) | `מחשבה` / `דיבור` / `ראייה` / `שמיעה`; the organ itself `עין` / `אוזן` / `פה` by context | | the faculties as the Upaniṣads count them; one Hebrew each across the texts |
| *amŕ̥ta* (n.), *amṛtatvá* / *amŕ̥ta* (adj.) | `אלמוות` / `בן־אלמוות` | | precedent |
| *satyá* / *r̥tá* | `אמת` / `סֵדֶר` | | precedent |
| *tápas* | `להט` | `סיגוף` | precedent (the heat of ascetic effort; the note says so) |
| *śraddhā́* | `אמונה` | | precedent (Book 7 = Av.) |
| *vidyā́* / *avidyā́* | `ידיעה` / `אי־הידיעה` | | precedent (KU) |
| *loká* | `עולם` | | precedent |
| *ánna* | `מזון` | `לחם` | precedent |
| *ākāśá* | `חלל` | `רקיע` (§7.1), `שמים` | "the open space, ether" |
| *ānandá* | `עונג` | `אושר` (*śám*'s) | TU 2–3 |
| *puruṣa* | `אָדָם` (§7.2) | | precedent (RV 10.90; KU) |
| *om* | `אוֹם` | | AB 7.18 precedent |
| *ya evaṃ veda* | `מי שיודע כך` | | F15 |
| *agni* / *vāyu* / *āditya* / *candramas* | the god by name where the text speaks of the god (`אַגְנִי`; Vāyu `וָאיוּ`) – else the thing: `אֵשׁ` / `רוּחַ` / `שֶׁמֶשׁ` / `יָרֵחַ` | | §3.2 |
| *upa-√ās* | (the first translator fixes one verb: "venerate / contemplate X as Y") | | Kena 1.4–8, TU, KSU, Praśna |

### 5.9 The Rigveda, Book 4 (Round 10 run 1; pre-set by the coordinator before the first line, from `vedic_tools.py freq RV4` and the book's repeated pādas)
Book 4 is Vāmadeva's (the Gotamas'): 15 hymns to Agni (4.1–15), 17 to Indra (4.16–32, with Indra's birth 4.18 and the
soma-falcon 4.26–27), the Ṛbhus (4.33–37), Dadhikrā (4.38–40), Indra–Varuṇa (4.41–42), the Aśvins, Vāyu, Bṛhaspati,
Dawn, Savitṛ, Heaven and Earth, the lord of the field (4.57) and the ghee (4.58). **Books 7, 2 and 3 bind every lemma
they fixed** (§5.5–§5.7, §11.10–§11.35, the harmonizations §11.22, §11.28, §11.45; `freq` and `lexmap` print them) – one
Hebrew per lemma across the four books. Pre-set here (drafts: the translator named may revise a row, with a reason, in
its Proposals; later translators follow the merged table):
| Source | Hebrew | Why / note |
|---|---|---|
| *nū́ ṣṭutá indra nū́ gr̥ṇānáḥ / íṣaṃ jaritré nadyò ná pīpeḥ / ákāri te harivo bráhma návyaṃ / dhiyā́ syāma rathyàḥ sadāsā́ḥ* | `עתה משובח, אינדרה, עתה מהולל,` / `רענון למהלל, כנהרות, הַגְאֵה נא;` / `נעשה לך, בעל־הצהבהבים, נוסח חדש;` / `בהגות נהיה נא רוכבי־מרכבה, זוכי־תמיד.` (fixed by translator 3, 4.16.21) | the Vāmadeva Indra closing stanza (8×: 4.16.21, 17.21, 19.11, 20.11, 21.11, 22.11, 23.11, 24.11; d also 4.56.4d) – **F16, fixed by translator 3 at 4.16.21 and added to §8 at the merge**: √*stu* `שיבח` (*stutá* `משובח`, Book 7), √*gr̥̄* `הילל` (`מהולל`), *nú* `עתה`, *íṣ* (check `lexmap '^is$'` – the noun, not √*iṣ*), √*pī* `גאה` ("swell", Books 7 and 3; the perfect injunctive *pīpeḥ* "make swell" – causative sense), *bráhman* n. `נוסח` (Book 7), *návya* `חדש`, *hárivant* `בעל־הצהבהבים`, *rathī́* `רוכב־המרכבה`, *sadāsā́* `זוכה־תמיד` (RV 7.39.6c) |
| *vā́yav ā́ candréṇa ráthena / yāhí sutásya pītáye* | `רוּחַ, הנה, במרכבה הבהירה,` / `בוא לשתיית הסחוט!` (fixed by translator 6, 4.48.1; *sutá* `הסחוט`; the name `(וָאיוּ)` at Vāyu's first occurrence 4.46.1b, not in the refrain) | the Vāyu refrain (4.48.1–4cd) – **F17, fixed by translator 6**: *vāyú* `רוח` (with the name in parentheses at the first occurrence, as Book 7), *candrá* `בהיר`, √*yā* toward the sacrifice `בוא` (the 2026-12-19 rule), *sutá* (√*su* "press") – `lexmap '^su$'`, *pīti* `שתייה` |
| *śyená* | `נֵץ` | the corpus's word (RV 1.32.14d, Books 7, 2, 3): the bird that brought the soma (4.26–27) is a falcon, not an eagle; `נשר` never for it |
| *kṣétra*, *kṣétrasya páti* | `שָׂדֶה`, `אֲדוֹן הַשָּׂדֶה` | 4.57 (the lord of the field, a god); *sī́tā* "furrow" – a goddess here (4.57.6–7): `תֶּלֶם` (translator 7 checks `gra`), *lā́ṅgala* "plough" `מחרשה`, *śúnāsīrau* (two deities of the plough; `gra`); *śunám* "with luck" `למזל` (Book 3's *śuná* `מזל` – the same word); `אדמה` is *bhū́mi*'s (gated) |
| *ghr̥tá* | `חמאה מזוקקת` | Books 7, 3; 4.58 (the riddle of the ghee: "four horns, three feet, two heads, seven hands") – keep every number and body word; the note explains the ritual reading (the Veda, the sacrifice) as a later tradition (Yāska), not the line |
| *r̥bhú* (and *vā́ja*, *víbhvan*) | `רִבְּהוּ` (names); *vā́ja* `פרס`, *víbhvan* `ויבהון` (Book 7 RV 7.48) | 4.33–37: the three craftsmen are named by words that also mean "prize" and "far-reaching": where the line plays on both, the name stays in the line and the meaning goes to the note |
| *camasá* | `כוס` | the one cup made four (4.33–36; RV 10.16, AB) |
| *dadhikrā́(van)* | `דַּדְהִיקְרָא` | the racehorse (4.38–40; §3.1 RV 7) |
| *aditi* | `אַדִיטִי` | 4.18 (Indra's mother speaks; §3.1) |
| *kathā́* | `אֵיךְ` | the questions of 4.3, 4.18, 4.23 (16×): one Hebrew, so the litany of questions stays a litany |

### 5.10 The Bṛhadāraṇyaka Upaniṣad (Round 10 run 6; pre-set by the coordinator before the first line, after reading the whole root text; drafts – a translator may overrule a row with a reason, in its Proposals)
**§5.8 and §11.36–§11.45 bind it whole** (`lexmap`, `grep` print the Hebrew in use). What this text adds:

#### 5.10.1 Key terms
| Source | Hebrew | Not | Why |
|---|---|---|---|
| *ātmán* | `נֶפֶשׁ` (feminine; first-occurrence note "the self") | `עצמי` | §5.8. **In the story 1.4.1–1.4.8** the self is "like a man" (*puruṣavidha* `כמין־אָדָם`), fears, desires and splits into husband and wife: after 1.4.1a its verbs follow `אָדָם` (masculine); note it |
| *bráhman* / *kṣatra* / *viś* / *śūdra* | `הנֹּסַח` / `השלטון` / `וִישׁ` (the people) / `שׁוּדְרָה` | | AB 7–8; *ahaṃ brahmāsmi* `אני בְּרַהְמַן` (§11.56); in BAU 1.4.11–15 the pair is `בְּרַהְמַן` / `השלטון` |
| *neti neti* | `לא כך, לא כך` | `לא זה` | *na iti*: "not – thus" (the translator reads 2.3.6e–f before accepting it) |
| *vijñāna*, *vi-√jñā*, *vijñātṛ* / *prajñā*, *prājña ātman* / *saṃjñā* / *jñāna*, √*jñā* | `הבנה`, `הבין`, `המבין` / `בינה`, `נפש־הבינה` / `הכרה` / `ידיעה`, `הכיר` | `תודעה`, `דעת` | Kaṭha, TU, AIU 3.2, KSU 3 |
| √*dṛś*, √*śru*, √*man*, *ni-√dhyai* | `ראה`, `שמע`, `חשב`, (translator of 2.4 fixes; √*dhyai* `הגה` KSU) | | the four gerundives of 2.4.5k: one frame `יש ל…` |
| *antaryāmin*, *antaro yamayati* | `המרסן־מבפנים`, `מרסן מבפנים` | `השליט` | √*yam* = RV `ריסן` (*yantár* `מרסן`); 3.7, 27× |
| *sarvāntara*, *antara*, *bāhya* | `שבתוך הכול`, `פנימי`, `חיצוני` | | 3.4–3.5 |
| *akṣara* | `הבלתי־כלה` (3.8, "the imperishable") / `הברה` (5.2–5.5, 5.14) | | KU / MAU, by sense |
| *otaṃ ca protaṃ ca* | `ארוג שתי וערב` | | "woven, and woven across" (*ota* `ארוג`, MUU 2.2.10); Lev 13:48 in the apparatus |
| *ākāśa* / *antarikṣa* / *vyoman* | `חלל` / `חלל האוויר` / `מרום` | `רקיע` | §5.8 |
| *bhūta* | `יצור` (pl. `היצורים`); *mahad bhūtam* `היצור הגדול` | the root ברא | KSU |
| *pratiṣṭhā*, *pratiṣṭhita* / *āyatana* / *parāyaṇa* / *ekāyana* | `בסיס`, `מבוסס` / `מעון` / `יעד אחרון` / (translator of 2.4 fixes) | | AIU, TU |
| *puṇya* / *pāpa* / *pāpman* / *sādhu* | `כשר` / `רע` / `חטא` / `טוב` | | §11.43–§11.44 |
| *kāma* / *kratu* / *eṣaṇā* | `חשק` / `רצון` / `כמיהה` | `תשוקה` (Gen 3:16, reserved) | 3.5, 4.4.5, 4.4.22 |
| *kāmāya* + genitive (2.4.5, 4.1.3, 4.4.12) | `למען` | `לאהבת` | MW "for the sake of"; the note gives the pun with *kāma* |
| *are* (to Maitreyī) | not translated (`"–"`; a note at 2.4.1) | | an address particle with *vai* |
| *svapna* / *suṣupta* / *svapnānta*, *buddhānta* / *samprasāda* | `חלום` (sleep-with-dream `שינה` by sense) / `ישן שינה עמוקה` / `קצה החלום`, `קצה הערוּת` / `השלווה` | | KU 4.4; MAU 5 |
| √*sañj*, *asaṅga* | `נצמד`, `לא־נצמדת` | the root דבק (Gen 2:24) | the *neti neti* set, 4.3.15 |
| *udgītha* / *ud-√gā* / *udgātṛ* / *sāman* | `שירת־הרום` / `שר (את שירת־הרום)` / `כוהן־הזמרה` / `נעימה` | `שירת־הפתיחה` | the high chant, not the opening (*prastāva*); KSU1 1.5.23a changed with it; 1.3.23 puns *ud* "up" (*uttabdha*) + *gīthā* |
| *adhyātmam* / *adhidaivatam* / *adhibhūtam* | `בעניין הנפש` / `בעניין האֵלִים` / `בעניין היצורים` | | TU 1.3, 1.7; KENA 4 |
| *mṛtyu* / *punarmṛtyu*, *apa-√ji* | `מָוֶת` (in 1.2 a person) / `המָוֶת החוזר`, `ניצח (והרחיק)` | | re-death: the oldest layer of the rebirth idea (note) |
| *aśvamedha* / *arka* / *aśanāyā* | `זבח־הסוס` / (translator 1; the pun √*arc* – *arka* – *ka*) / `הרעב` | | 1.1–1.2 |
| *upaniṣad* | `אוּפַּנִישַׁד`; as a common noun ("secret meaning, name", 2.1.20, 5.5) `תורת־הסוד` | | KENA; KSU |
| *upastha* / *yoni* / *retas* | `אבר־המין` / `רחם` / `זרע` | `ערווה` (reserved) | KSU 3; 6.4 is a rite of begetting: sober, literal Hebrew, nothing left out and nothing made coarser |
| *samrāj* / *bhagavat* (address) | `מלך עליון` / `נכבד` | | AB 8; TU |
| *om* as assent (3.9.1, 5.2) | `אוֹם` | `כן` (= *tathā*) | AB 7.18 |
| *vaṃśa* (2.6, 4.6, 6.5) | `שושלת`; the entries `X מ־Y;` | `תולדות` | the lineage of teachers; the third is by mothers' names (`בֶּן־` + the mother's name) |

#### 5.10.2 The refrains (fix at the first copy; every later copy character for character – `verify` lists every difference)
| Where | Source | Hebrew (draft) |
|---|---|---|
| 1.3.2–7 | *tvaṃ na udgāya* / *tebhyo X udagāyat* / *te 'vidur anena vai na udgātrātyeṣyanti* / *tam abhidrutya pāpmanāvidhyan* | `"שיר לנו את שירת־הרום!"` / `X שר להם את שירת־הרום.` / `הם (האַסוּרוֹת) ידעו: "בכוהן־הזמרה הזה הם יעלו עלינו."` / `רצו אליו ונקבו אותו בחטא.` (the faculties: `דיבור` m.; `נשימה`, `ראייה`, `שמיעה`, `מחשבה` f.) |
| 2.1.2–13 | the twelve persons | KSU 4's frame: `אמר גָּארְגְּיָה: "האדם ההוא שבX – לו אני סוגד, כִּבְרַהְמַן."` / `אמר אַגָ'אטַשַׁטְרוּ: "אַל תשוחח איתי עליו!` / `'Y' – כך אני סוגד לו."` / `מי שסוגד לו כך – …` |
| 2.3.6, 3.9.26, 4.2.4, 4.4.22, 4.5.15 | *sa eṣa neti nety ātmā / agṛhyo na hi gṛhyate / aśīryo na hi śīryate / asaṅgo na (hi) sajyate / asito na vyathate / na riṣyati* | `הנפש הזאת היא 'לא כך, לא כך'.` / `לא־נאחזת היא, כי אינה נאחזת;` / `לא־מתפוררת היא, כי אינה מתפוררת;` / `לא־נצמדת היא, כי אינה נצמדת;` (3.9.26n without *hi*: `לא־נצמדת היא, אינה נצמדת;`) / `לא־כבולה היא; אינה מתערערת,` / `אינה ניזוקה.` |
| 2.4 = 4.5 | the two dialogues with Maitreyī | the second copies the first wherever the Sanskrit is the same, and changes exactly what it changes: `לא למען X אהוב X, אלא למען הנפש אהוב X.` / `בְּרַהְמַן הפקיר את מי שיודע את בְּרַהְמַן במקום אחר מאשר בנפש.` / `אחרי המוות אין הכרה` |
| 2.5.1–14 | *ayaṃ X sarveṣāṃ bhūtānāṃ madhu …* | `X הזה הוא דבש לכל היצורים;` / `לX הזה כל היצורים הם דבש.` / `והאָדָם העשוי מזוהר, העשוי מאלמוות, שבX הזה, והאָדָם … ש(הוא), בעניין הנפש, Y – הוא זה שהוא הנפש הזאת.` / `זה האלמוות, זה בְּרַהְמַן, זה הכול.` |
| 3.1–3.9 | *yājñavalkyeti hovāca* / *atha hainaṃ X papraccha* / *tato ha X upararāma* | `"יָאגְ'נַוַלְקְיָה," אמר,` / `ואז שאל אותו X:` / `ואז השתתק X.` |
| 3.2, 1.2, 3.3 | *apa punarmṛtyuṃ jayati* | `הוא מנצח את המָוֶת החוזר.` |
| 3.4–3.7 | *eṣa ta ātmā sarvāntaraḥ* / *ato 'nyad ārtam* | `זו הנפש שלך, שבתוך הכול.` / `מה שאחר ממנה – דווי.` |
| 3.6 | *kasmin nu khalu X otāś ca protāś ca* | `"ועל מה, אם כן, X ארוגים שתי וערב?"` / `"על Y, גָּארְגִּי."` |
| 3.7.3–23 | *yaḥ X tiṣṭhan …* | `מי שעומד בX, פנימי מן X, שX אינו יודע אותו, שX גוויתו, שמרסן את X מבפנים – זו הנפש שלך, המרסן־מבפנים, בן־האלמוות.` |
| 3.8.9 | *etasya vā akṣarasya praśāsane gārgi* | `במצוותו של הבלתי־כלה הזה, גָּארְגִּי,` |
| 3.9.1; 3.9.10–17; 3.9.20–24 | the count of the gods; the eight persons; the directions | `"כמה הם, באמת, האֵלִים, יָאגְ'נַוַלְקְיָה?"` … `"אוֹם," אמר,`; `… על מה מבוסס X?` (one frame each) |
| 4.1.2–7 | the six partial teachings | one frame of ≈ 20 clauses, fixed at 4.1.2 (`אלף (פרות), עם פר כפיל, אני נותן`) |
| 4.3.14–16, 33; 3.7.2 … 4.3.6 | *so 'haṃ bhagavate sahasraṃ dadāmi* / *ata ūrdhvaṃ vimokṣāyaiva brūhi* / *evam evaitad yājñavalkya* | `אני נותן לנכבד אלף (פרות).` / `מכאן ואילך – לשם השחרור בלבד אמור לי!` / `כך הוא, יָאגְ'נַוַלְקְיָה.` |
| 4.3.15–17, 34; 4.3.23–30; 4.4.2 | *sa vā eṣa … ratvā caritvā …*; *yad vai tan na paśyati*; *ekībhavati na paśyatīty āhuḥ* | one frame each, fixed at the first copy |
| 4.3.33 | the ladder of bliss | TU2 2.8's Hebrew (`מאה עונגים של X – הם עונג אחד של Y`), changed only where the text differs |
| 4.4.16–25 | *sa vā eṣa mahān aja ātmā* | `היא, הנפש הגדולה הזאת, הבלתי־נולדת` |
| 5.13; 5.14; 6.1; 6.3; 6.4.14–18 | the litanies | one frame each, fixed at the first copy |

#### 5.10.3 Passages the corpus already has (copy the Hebrew; `data` shows it)
5.15.1a–h = ISA 15a–18b; 4.4.7a–b = KU2 6.14; 4.4.10 = ISA 9; 4.4.11a ~ ISA 3a; 4.4.14b ~ SVU 3.10b; 4.4.15b = KU2 4.5b; 4.4.19 = KU2 4.11a + 4.10b;
1.5.23a ~ KU2 4.9a; 1.4.10h = RV 4.26.1a; 6.3.6a, e, h = RV 3.62.10 (the Gāyatrī, split by the honey verses); 4.2.2c ~ AIU 1.3.43, AB 7.30.4d; 4.3.33 ~ TU2 2.8;
2.1 ~ KSU 4; 6.1 ~ KSU 2.14 / 3.3 (the quarrel of the breaths); 6.2 ~ KSU 1 (the path of the dead); 1.5.17 ~ KSU 2.15 (the father's handing over);
6.4.20 ~ AB 8.27.4a (the wedding formula); 6.5 / 2.6 / 4.6 one name table. RV verses not translated here yet (RV 1.116.12, 1.117.22, 6.47.18 in 2.5; 10.88.15 in 6.2.2;
1.90.6–8 in 6.3.6; 10.85.22, 10.184, 5.78.7–8, 1.164.49 in 6.4) are translated here by the Rigveda's renderings, the RV reference in the note.

#### 5.10.4 Echo control for this text
Never in a line, a note or an intro as if the text said it: `צלע`, `עזר כנגדו`, the root דבק, `לא טוב`, `אהיה (אשר אהיה)`, `בראשית`, the root ברא, `בצלם`, `דמות`, `תולדות`, `שמע …`, `אין עוד`. **1.4.1–4** (the self alone, afraid, joyless, splits into
husband and wife "like a half") is the text's great neighbour of Gen 2:18–24 and 5:2: the Hebrew must stay the Sanskrit's (`לבדה`, `חצי`, `מילאה`), and the apparatus compares. *aham asmi* (1.4.1c) never with `אהיה`.
The famous paraphrases are to be checked, not followed: "From the unreal lead me to the real" (*asat* / *sat* are `אַיִן` / `יֵשׁ` here), "thou art that" (not in this text), "the whole is full" (*pūrṇa* `מלא`), "the bridge" of 4.4.22 (*setu*: RV `סכר`, Kaṭha – look).

### 5.11 The Rigveda, Book 5 (Round 11 run 1; pre-set by the coordinator before the first line, from `vedic_tools.py freq RV5` and the book's repeated pādas)
Book 5 is the hymnal of the Atris: 28 hymns to Agni (5.1–28, the Āprī 5.5), 12 to Indra (5.29–40, with the darkened sun
5.40.5–9), 11 to the All-Gods (5.41–51), the great Marut cycle of Śyāvāśva (5.52–61), 11 to Mitra and Varuṇa (5.62–72),
the Aśvins (5.73–78, with Saptavadhri and the birth charm), Dawn (5.79–80), Savitṛ (5.81–82), Parjanya (5.83), the Earth
(5.84), Varuṇa (5.85), Indra–Agni (5.86), Viṣṇu and the Maruts (5.87). **Books 7, 2, 3 and 4 bind every lemma they
fixed** (§5.5–§5.7, §5.9, §11.10–§11.35, §11.46–§11.53, and the harmonizations §11.22, §11.28, §11.45, **§11.55**; `freq` and
`lexmap` print them) – one Hebrew per lemma across the five books. The rows are drafts: the translator who meets the
first copy fixes the string (read the Sanskrit and the morphology first), and every later copy follows it.
| Source | Hebrew (draft) | Why / note |
|---|---|---|
| *íṣaṃ stotŕ̥bhya ā́ bhara* | `רענון למשבחים הבא!` | 5.6.1–10e (10×): *íṣ* `רענון`, *stotár* `משבח`, ā́ √*bhr̥* `הבא` (Book 7) – translator 1 |
| *utaídhi pr̥tsú no vr̥dhé* | `והיֵה לנו במאבקים לגדילה!` | 5.9.7e, 5.10.7e, 5.16.5e, 5.17.5e: *edhi* √*as* imperative, *pŕ̥t* `מאבק` (Books 2, 3), √*vr̥dh* `גדל` – translator 2 |
| *vŕ̥ṣann indra vŕ̥ṣabhir vr̥trahantama* | F20 | 5.40.1–3c: fixed by translator 2 (a vocative: no article) |
| 5.40.5–9, the sun struck with darkness | – | √*vyadh* `נקב` ("pierce": Book 2; check `lexmap '^vyadh$'`), *támas* `חושך`, *māyā́* `תחבולה`, *gūḷhá* `חבוי`, *turī́ya bráhman* `הנוסח הרביעי`, *ápavrata* `נוגד־התקנה` (*vratá* `תקנה`), ápa √*guh*; the word "eclipse" (`ליקוי`) belongs to the commentators: never in a line or a heading as if the text said it – translator 5 |
| the Aśvin closing stanza *sám aśvínor ávasā …* | F21–F21d | 5.42.18 = 43.17 = 76.5 = 77.5: fixed by translator 2 at 5.42.18 (the pre-set draft took *amr̥tā* as an adjective: wrong, it is a vocative dual) |
| *haṃsā́v iva patatam ā́ sutā́m̐ úpa* | F28 | 5.78.1–3c: fixed by translator 3 |
| *ā́ yāhy agne atrivát / suté raṇa* | F22, F22b | 5.51.8–10cd: fixed by translator 2; `abhí práyaḥ` (5.51.5–7d) `אל המעדן.` |
| *śúbhaṃ yātā́m ánu ráthā avr̥tsata* | F23 | 5.55.1–9d: the draft confirmed by translator 3 and reviewer 7 |
| F24 | `haye naro maruto mrlata nas` | `הוי גברים מרוטים רחמו עלינו` | RV 5.57.8a = 5.58.8a (the Marut closing stanza; translator 3) |
| F24b | `tuvimaghaso amrta rtajnah` | `עצומי־השפע בני־אלמוות יודעי הסדר` | RV 5.57.8b = 5.58.8b |
| F24c | `satyasrutah kavayo yuvano` | `שומעי־האמת משוררים צעירים` | RV 5.57.8c = 5.58.8c |
| F24d | `brhadgirayo brhad uksamanah` | `שהריהם רמים פורחים ברום` | RV 5.57.8d = 5.58.8d |
| F25 | `madhvi mama srutam havam` | `בעלי־הדבש שמעו את קריאתי` | RV 5.75.1e–9e (translator 3) |
| F26 | `asvinav eha gachatam` | `אשוינים לכאן בואו` | RV 5.75.7a = 5.78.1a |
| F26b | `nasatya ma vi venatam` | `נאסטיה אל תערגו הרחק \(מאיתנו\)` | RV 5.75.7b = 5.78.1b (reviewer 9) |
| F27 | `ta vam ese rathanam` | `אתכם בבקשת המרכבות` | RV 5.66.3a = 5.86.4a |
| F28 | `hamsav iva patatam a sutam upa` | `כשני אווזים עופו הנה אל הסחוטים` | RV 5.78.1c, 2c, 3c (translator 3) |
| F29 | `sujate asvasunrte` | `טובת־הלידה נדיבת־הסוסים` | RV 5.79.1e–10e |
| F29b | `satyasravasi vayye` | `אצל סטישרוס בן וייה` | RV 5.79.1d, 2d, 3d |
| F30 | ` evayamarut` | `המרוטים הולכי־המסלול` | RV 5.87.1b–9b (the end of the pāda; a cry with no syntax of its own) |
| *háye náro máruto mr̥ḷátā nas …* | F24–F24d | 5.57.8 = 5.58.8: fixed by translator 3; *ukṣámāṇāḥ* is √*vakṣ* "grow" |
| *mā́dhvī máma śrutaṃ hávam* | F25 | 5.75.1–9e: the draft confirmed (`שִׁמְעוּ` vocalized) |
| *sújāte áśvasūnr̥te* | F29 | 5.79.1–10e: the draft confirmed |
| *satyáśravasi vāyyé* | F29b | 5.79.1–3d: a patron's name (Jamison), not "whose fame is true" (the meaning in the note) |
| *evayā́marut* | F30 | 5.87.1–9b: an exclamation with no syntax of its own (Jamison), built on *evayā́ marútaḥ* (5.41.16b); confirmed by translator 3 |
| the Marut cycle (5.52–61, 5.87) | Book 7.56–59's words | *r̥ṣṭí* `כידון`, *khādí* `צמיד`, *rukmá* `עדי־זהב`, *añjí* `קישוט`, *śúbh* `נוי`, *márya* `בחור`, *gaṇá* `להקה`, *śárdha(s)* `גדוד`, *dhū́ti* `מנערים`, *pŕ̥śni* `פְּרִשְׁנִי`, √*stan* `רעם`, *vidyút* `ברק`; new and recurring: *śíprā* (on the head, 5.54.11: a helmet?), *vā́śī*, *pŕ̥ṣatī* (their dappled mares), *párijri*, *syandrá*, *parvatacyút* – translator 7 fixes them, translator 8 follows |
| *samrā́j* | `מלך עליון` | Varuṇa (5.63, 5.85; Books 7, 2) |
| 5.85, the hymn to Varuṇa | Book 7's Varuṇa words | *ā́gas* `אשמה`, √*śrath* `התיר` (4d, 7d, and *śithirá* 8c: one root three times – keep it visible), *vratá* `תקנה`, *māyā́* `תחבולה`, *mā́na* the measuring instrument (5c–d √*mā* `מדד`: Isa 40:12, Job 38:5 only in the apparatus), *kitavá* `המהמר` (RV 10.34), *aryamyà* / *mitryà* the guilt toward a companion or an ally (`gra`). **No confession and no forgiveness** (§7.4): the survey's "a confession" is the plan's word, not the hymn's |
| 5.78.5–9, the tree and the birth | – | ví √*hā* middle "gape, open" (`נפער`, BAU 5.10), *yóni* `רחם`, *sū́ṣyantī* "about to give birth", *vánaspáti* `אדון־היער`, *jarā́yu* `שליה`, *gárbha* `עובר`, √*ej* (AB / ISA `רטט`; BAU 6.4.23 translated 5.78.7–8 first – copy it where the words agree), *jīvá* `חי` (gated) – translator 9/10 |
| 5.83, Parjanya | 7.101–102's words | *rétas* `זרע` (gated), *óṣadhi* `צמח`, *kóśa* `חבית`, √*stan* `רעם`, *duṣkŕ̥t* `עושה־הרע`; the bull, the whip and the wet-nurse of the plants are the storm: leave them as images – translator 10 |
| *kumārá*, *yuvatí*, *máhiṣī* (5.2.1–2) | `נער`, `צעירה`, `המלכה־הָרָאשִׁית` (always vocalized; `[היתר שער: הראשית – …]` at the line) | the riddle of the hidden boy: keep it a riddle; who the mothers are goes to the note (*péṣī*: `gra`, Jamison). 5.2.7 has the name Śunaḥśepa in tmesis (*śúnaś cic chépaṃ*): `שׁוּנַהְשֵׁפָּה` by hand, as AB 7 – translator 1 |
| 5.44, the enigma hymn | – | even the editors give it up in places: a plain, literal Hebrew with `(?)` and italics; never smooth it – translator 6 |

### 5.12 The Chāndogya Upaniṣad (Round 11 run 5; pre-set by the coordinator before the first line, after reading the whole root text; drafts – a translator may overrule a row with a reason, in the notes)
**§5.8, §5.10, §11.36–§11.45, §11.54–§11.56 bind it whole**: the Bṛhadāraṇyaka (BAU) is its nearest neighbour, and wherever the Sanskrit is the same the Hebrew is the same. What this text adds:

#### 5.12.1 Key terms
| Source | Hebrew | Not | Why |
|---|---|---|---|
| the chant's parts: *hiṅkāra* / *prastāva* / *udgītha* / *pratihāra* / *nidhana* (and, in the sevenfold chant, *ādi*, *upadrava*) | `ה"הִים"` / `הפתיחה` / `שירת־הרום` / `המענה` / `הסיום` (`ההתחלה`, `הריצה`) | | the priests' titles bind (`כוהן־הפתיחה`, `כוהן־הזמרה`, `כוהן־המענה`, AB 7.1.2, BAU 1.3.28); *hiṅkṛta* `'הִים'`, *nidhana* `הסיום`: BAU 6.3.4. 2.9 and 1.11 pun on every name (*pra-stu*, *ud-gā*, *prati-hṛ* "hold back, take to oneself", *upa-dru* "run to", *ni-dhā* "lay down"): the note says the pun |
| *sāman*, *pañcavidha* / *saptavidha* | `נעימה`, `בת חמשת החלקים` / `בת שבעת החלקים` | | BAU 1.3.22; *sā* + *ama* = *sāma* (1.6–1.7) shown by transcription: `"סָא"`, `"אַמַה"` |
| *ṛc* / *yajus* / *trayī vidyā* | `פסוק` / `אמרת־הזבח` / `הידיעה המשולשת` | | §11.37, §11.44 (translator 1 checks `lexmap '^trayi'`) |
| *akṣara* | `הברה` (the syllable *om*, 1.1, 1.4; the counting of 2.10) | `הבלתי־כלה` | MAU; the pun with "imperishable" in the note |
| *svara* | `קול` (1.3–1.4, 1.8) | | BAU 1.3.25; in 2.22 *svara* / *ūṣman* / *sparśa* are the grammarians' vowels / spirants / stops: translator 1 fixes three literal words |
| *rasa* | `מיץ` | `טעם` | BAU 6.4.1 = 1.1.2a |
| *upa-√ās* | `סגד ל־X כ־Y`; *upāsīta* `יסגוד (איש)` | | AIU, BAU |
| *ya etad evaṃ vidvān … upāste* | `מי שיודע (זאת) כך וסוגד …` | | BAU 4.1.5t |
| *pāda* of *brahman* (3.18, 4.5–4.8), of the Gāyatrī (3.12) | `רבע` (*pāda* the foot of a body `רגל`, 5.17.2) | | 3.12.6 is RV 10.90.3 (`רבע`); in 4.5–4.8 a *pāda* has four sixteenths (*kalā* `חלק`: BAU 1.5.14, PRU 6); the note says "also: foot" (BAU 4.1 has `רגל`: a recorded split) |
| *sat* / *asat* | `היֵשׁ` / `האַיִן` (ch. 3.19, 6) | "Being", `הוויה` | TU 2.7, BAU 1.3.28; *sadāyatana*, *satpratiṣṭha*, *sanmūla*: `שהיֵשׁ מעונם / בסיסם / שורשם` |
| *bahu syāṃ prajāyeya* | `אהיה נא רבים; אוולד נא!` in the form the subject needs | `פרו ורבו` | TU 2.6 (copy its Hebrew where the number agrees) |
| *tejas* | `זוהר` (ch. 6–7: "heat and glow", the element that makes one sweat; the note at 6.2.3 says it) | `אש`, `חום` | one Hebrew through the corpus; the translator of ch. 6 may overrule it for that chapter if the line cannot bear it |
| *nāmarūpa*, *vy-ā-√kṛ* | `שם וצורה`, `פרט` | `הבדיל` | BAU 1.4.7 |
| *vācārambhaṇaṃ vikāro nāmadheyam* | `השינוי – אחיזה בדיבור, שֵׁם;` (draft) | "a mere name", "illusion" | the line does not say "only"; the crux goes to the note |
| *aṇiman* | `דקות` (vocalized `דַּקּוּת` at the first copy) | "essence" | KSU 4, BAU 4.3; *aṇu* `דק` |
| ***tat tvam asi*** | `זה מה שאתה, שְׁוֵטַקֵטוּ.` (draft) | `אתה הוא`, `ההוא אתה` | *tat* is **neuter**, and Sanskrit prose of this age turns the pronoun to the predicate's gender (4.11.1 *so 'ham asmi*; *sa ātmā* two clauses before): so "thou art that", said of a person or a god, is not what stands here. `זה מה שאתה` keeps the neuter and leaves open what scholars dispute ("that is what you are" / "that is how you are", Brereton 1986, Olivelle 1998). The footnote says so; translator 2 reads the whole of 6.8–6.16 before accepting it |
| *etadātmyam idaṃ sarvam* | `היא הנפש של כל זה` | | the refrain below |
| *citta*, *cetayate* / *saṃkalpa* / *dhyāna* / *vijñāna* / *smara* / *āśā* / *bhūman* (ch. 7) | `תשומת־הלב`, `שׂם לב` / `הכוונה` / `ההגות` / `ההבנה` / `הזיכרון` / `התקווה` / `השפע` | "consciousness", `תודעה` | *saṃkalpa*, *vijñāna*: BAU; *dhyāna*: SVU; *bhūman*: AB 8.5.4; it is the noun of *bhūyas* "more" (`יותר מן X`), so the ladder of "more than" ends in it (note); *smara* in KSU 2 is `כיסופים` (a split by sense) |
| *ka* / *kha* (4.10) | `נחת` / `פתח` | | BAU 1.2.1, 5.1.1; *ākāśa* keeps `חלל` |
| *saṃvarga* (4.3) | `החוטף־כליל` | | BAU 6.3.4r |
| *samprasāda* / *setu*, *vidhṛti* / *brahmaloka* / *brahmapura* (ch. 8) | `השלווה` / `הסכר`, (translator 2) / `עולם בְּרַהְמַן` / `עיר־בְּרַהְמַן` | `הגשר` | BAU 4.3, 4.4.22 |
| *apahatapāpman, vijara, vimṛtyu, viśoka, vijighatsa, apipāsa, satyakāma, satyasaṃkalpa* (8.1.5, 8.7.1, 8.7.3) | `שהחטא הדוף ממנה, בלי זקנה, בלי מָוֶת, בלי צער, בלי רעב, בלי צמא, שחשקיה אמת, שכוונותיה אמת` | | one string, three times (of *ātman*, f.) |
| *caṇḍāla*, *Vaiśvānara*, *agnihotra*, *vyāhṛti*s | `צַ'אנְדָאלָה` (BAU 4.3.22b), `וַאישְׁוָנָרָה`, `נסך־האש`, `בְּהוּר, בְּהוּוַס, סוּוַר` | | BAU, AB, TU |
| *somya* (Uddālaka, the teachers) / *bhagavaḥ* / *bhoḥ* / *tāta* | `יקירי` / `נכבד(י)` / `אדוני` / `יקירי` | | PRU, MUU; BAU |
| *brahmacarya*, *brahmacārin*, *ācārya*, *antevāsin* | `הליכה־בִּבְרַהְמַן`, `תלמיד־בְּרַהְמַן`, `מורה`, `תלמיד` | | §11.56, TU 1 |
| ***bráhman*** | `בְּרַהְמַן`, §11.56 | `נֹסַח` | the lineage 3.11.4 = 8.15.1 names *Brahmā* `בְּרַהְמָא`; *brahmán* the priest (4.16–4.17) `כוהן־בְּרַהְמַן`; verses quoted from the Rigveda (3.17.7, 5.2.7) follow Books 1–10 |

#### 5.12.2 The refrains (fix at the first copy; every later copy character for character)
| Where | Source | Hebrew (draft) |
|---|---|---|
| 1.2.2–6 | *taṃ hāsurāḥ pāpmanā vividhuḥ* / *pāpmanā hy eṣa viddhaḥ* | `האַסוּרוֹת נקבו אותה בחטא;` / `כי בחטא היא נקובה.` (BAU 1.3: √*vyadh* `נקב`, *pāpman* `חטא`) |
| 1.6–1.7 | *tad etad etasyām ṛcy adhyūḍhaṃ sāma / tasmād ṛcy adhyūḍhaṃ sāma gīyate / X eva sā / Y amaḥ / tat sāma* | `הנעימה הזאת מונחת על הפסוק הזה;` / `לכן שרים את הנעימה כשהיא מונחת על הפסוק.` / `"סָא" היא X;` / `"אַמַה" – Y;` / `זו הנעימה.` |
| 1.8.6, 1.10–1.11 | *mūrdhā te vipatiṣyati* | `ראשך יינתז` (BAU 3.6, 3.9) |
| 2.2–2.7 | *X-eṣu pañcavidhaṃ sāmopāsīta* / *A hiṅkāraḥ …* | `בX יסגוד (איש) לנעימה בת חמשת החלקים:` / `A – ה"הִים";` … `E – הסיום.` |
| 2.11–2.20 | *sa ya evam etad X Y protaṃ veda … sarvam āyur eti / jyog jīvati / mahān prajayā paśubhir bhavati / mahān kīrtyā / … na nindet / tad vratam* | `מי שיודע כך את X, ארוגה בY –` … `הוא מגיע למלוא החיים,` (BAU 1.2.7r) / `זמן רב הוא חי,` / `גדול הוא נעשה בצאצאים, בבהמות,` / `גדול בתהילה.` / `לא יגנה (איש) את Z;` (TU 3.7) / `זו התקנה.` |
| 2.24 | *lokadvāram apāvṛṇu …*; *lokaṃ me yajamānāya vinda …* | the notes of the song (lengthened vowels, numbers) are not translated, the note describes them |
| 3.1–3.5; 3.6–3.10; 3.13; 3.15; 3.18 | the honey; the five nectars; the five openings; the refuges; the four quarters | one frame each |
| 4.5–4.8 | *brahmaṇaḥ somya te pādaṃ bravāṇi … X-vān* | one frame; *prakāśavat* / *anantavat* / *jyotiṣmat* / *āyatanavat* `בעל־X` |
| 4.11–4.13 | *ya eṣa X puruṣo dṛśyate so 'ham asmi sa evāham asmi* | `האָדָם הזה הנראה בX – הוא אני, הוא עצמו אני.` |
| 4.15.1, 8.3.4, 8.7–8.11 | *eṣa ātmeti hovāca / etad amṛtam abhayam etad brahmeti* | `"זו הנפש," אמר;` / `"זה האלמוות, אין־הפחד; זה בְּרַהְמַן."` (*abhaya* as BAU 4.4.25; *etad* is neuter: not "he") |
| 4.15.5 = 5.10.1–2 | the road of light | BAU 6.2.15, changed exactly where the text differs; the first copy is 4.15.5 |
| 5.1; 5.2; 5.3–5.10 | the quarrel of the breaths; the mixture; the five fires and the two roads | **BAU 6.1; 6.3; 6.2** (§5.12.3) |
| 5.12–5.17; 5.19–5.23 | the six partial selves; the five offerings to the breaths | one frame each |
| 6.8.7 = 9.4, 10.3, 11.3, 12.3, 13.3, 14.3, 15.3 (16.3) | *sa ya eṣo 'ṇimaitadātmyam idaṃ sarvam / tat satyam / sa ātmā / tat tvam asi śvetaketo iti / bhūya eva mā bhagavān vijñāpayatv iti / tathā somyeti hovāca* | `הדקות הזאת – היא הנפש של כל זה;` / `זו האמת;` / `זו הנפש;` / `זה מה שאתה, שְׁוֵטַקֵטוּ."` / `"ילמדני הנכבד עוד להבין!"` / `"כן, יקירי," אמר.` |
| 7.1–7.15 | *sa yo X brahmety upāste / yāvad X-sya gataṃ tatrāsya yathākāmacāro bhavati … / asti bhagavo X-ād bhūya iti / X-ād vāva bhūyo 'stīti / tan me bhagavān bravītv iti* | `מי שסוגד לX כִּבְרַהְמַן –` / `עד היכן שX מגיע – שם הוא הולך כחשקו, מי שסוגד לX כִּבְרַהְמַן."` / `"היש, נכבד, יותר מן X?"` / `"יש ויש יותר מן X."` / `"את זה יאמר לי הנכבד!"` |
| 7.16–7.23 | *X tv eva vijijñāsitavyam iti / X bhagavo vijijñāsa iti* | `אבל את X עצמו (עצמה) יש לבקש להבין."` / `"את X, נכבד, אני מבקש להבין."` |
| 8.2 | *sa yadi X-lokakāmo bhavati / saṃkalpād evāsya X samuttiṣṭhanti / tena X-lokena saṃpanno mahīyate* | one frame, ten times |
| 8.4–8.5 | *teṣāṃ sarveṣu lokeṣu kāmacāro bhavati*; *atha yad X ity ācakṣate brahmacaryam eva tat* | one frame each (*kāmacāra* as in ch. 7) |
| 8.7–8.12 | *sa sarvāṃś ca lokān āpnoti …*; *nāham atra bhogyaṃ paśyāmi*; *vasāparāṇi …* | one frame each |
| the doubled last words of a chapter (*ya evaṃ veda ya evaṃ veda*) | the Hebrew doubles them too | the oral closing mark: the note says it once |

#### 5.12.3 Passages the corpus already has (copy the Hebrew; change exactly what the Sanskrit changes; `data` shows the nearest lines)
1.1.2a = BAU 6.4.1a; 1.2 ~ BAU 1.3.1–7 (another telling: here the breath "in the mouth" is worshipped, not asked to sing); 1.2.10–12 ~ BAU 1.3.8, 1.3.19–20; 1.3.6 ~ BAU 1.3.23; 3.12.6 = RV 10.90.3; 3.14 ~ ŚB 10.6.3
(not translated here) and BAU 5.6; 3.17.7 = RV 8.6.30 + 1.50.10 (not translated here yet: by the Rigveda's renderings); 3.19 ~ BAU 1.2.1, TU 2.7; 4.3.6–7 a riddle in verse; **5.1 = BAU 6.1.1–14** (also KSU 2.14, 3.3); **5.2.4–8 = BAU 6.3** (5.2.3 = 6.3.7–12;
5.2.7 = RV 5.82.1, Book 5); **5.3–5.10 = BAU 6.2** (and KSU 1); 5.24.3 ~ BAU 5.14.8; 6.8.6d, 6.15 ~ BAU 4.4.2; 6.10 ~ PRU 6.5, MUU 3.2.8; 7.1.2 ~ BAU 2.4.10; 7.26.2b ~ MUU 3.2; 8.1.5 ~ KU 5.1; 8.3.4 = 8.12.3; 8.4.1 ~ BAU 4.4.22k;
8.6.1 ~ BAU 4.3.20; 8.6.6 = KU 6.16; 8.12.1 ~ BAU 4.4.7; 8.15.1 = 3.11.4. **Inside the text:** 4.15.5 = 5.10.1–2; 6.5.4 = 6.6.5 = 6.7.6; 7.7.1 ~ 7.2.1; 8.9.2 = 8.9.1, 8.10.3–4 = 8.10.1–2, 8.11.2 = 8.11.1.

#### 5.12.4 Echo control for this text
Never in a line, a note or an intro as if the text said it: `בראשית`, the root ברא, `ה' אחד` / `שמע`, `אין עוד`, `נשמת חיים`, `בצלם`, `נשמה`, `תחיית המתים`, `גלגול`, `עדן`, `קול דממה`, "a still small voice", `מלכות`, `שבת`, `חוטא`.
- **6.2** (*sad eva … ekam evādvitīyam*) is the great neighbour of Gen 1:1 and Deut 6:4: `אחד בלבד, בלי שני`; nobody makes the world here, the existent "thinks" (√*īkṣ* `הרהר`, AIU) and lets go (√*sṛj* `שילח`). **3.19** the egg: Gen 1:1–2 in the apparatus only.
- **1.10** (a priest eats a beggar's leftovers), **1.12** (the dogs' chant): comic and unguarded; no moral in the notes that the text does not draw.
- **2.13** (the chant woven on the act of love) and **5.8** (the woman as a fire): translate as it stands; the note says in one plain sentence what it says, 2.13.2h (*na kāṃcana pariharet*) included.
- **5.10.7** (birth in a good or a foul womb, "a dog's, a pig's, or a *caṇḍāla*'s") and **5.24.4**: the caste words stand as the text has them; the note says plainly what they mean, without softening.
- The famous paraphrases are to be checked, not followed: "thou art that", "Being", "the Infinite" (*bhūman*), "the Self", "the city of Brahman", "I am indeed this whole world" (7.25.1: *aham evedaṃ sarvam* in a list of directions).

### 5.13 The Rigveda, Book 6 (Round 12 run 1; pre-set by the coordinator before the first line, from `vedic_tools.py freq RV6` and the book's repeated pādas)
Book 6 is the hymnal of the Bharadvājas: 16 hymns to Agni (6.1–16), 30 to Indra (6.17–27, 29–46, with the blessing of the cows 6.28), the composite 6.47 (Soma,
Indra, the donors, the chariot, the drum) and 6.48, the All-Gods (6.49–52), the Pūṣan group (6.53–58), Indra–Agni (6.59–60), Sarasvatī (6.61), the Aśvins, Dawn, the
Maruts, the pairs of gods (6.67–74), and the blessing of the weapons (6.75). **Books 7, 2, 3, 4 and 5 bind every lemma they fixed** (§5.5–§5.7, §5.9, §5.11,
§11.10–§11.35, §11.46–§11.53, §11.57–§11.67, and the harmonizations §11.22, §11.28, §11.45, §11.55, **§11.69**; `freq` and `lexmap` print them) – one Hebrew per
lemma across the six books. The rows are **drafts**: the translator who meets the first copy reads the Sanskrit, its accents and cases, fixes the string, and every later copy follows it.
| Source | Hebrew (draft) | Why / note |
|---|---|---|
| *mádema śatáhimāḥ suvī́rāḥ* | F31: `נתבסם נא, בני־מאה־חורפים, רבי־גיבורים.` | the family refrain (6×: 6.4.8d, 10.7b, 12.6d, 13.6d, 17.15b, 24.10d): fixed by translator 1, confirmed by reviewer 1; *śatáhimāḥ* an adjective, as 2.1.11c `בת־מאה־חורפים` |
| *áchā no mitramaho deva devā́n … tā́ tarema távā́vasā tarema* | F32–F32e | 6.2.11 = 6.14.6 (the last pāda also 6.15.15e): fixed by translator 1, pādas a, d, e corrected by reviewer 1 (√*tr̥̄* takes `את`) |
| *ayáṃ sá sóma indra te sutáḥ píba* | F33 | 6.43.1–4c – translator 2 (`סוֹמָה` always vocalized) |
| *sómaḥ sutáḥ sá indra te / ásti svadhāpate mádaḥ* | F34, F34b | 6.44.1–3cd: *svadhā́* `כוח עצמי` (Books 7, 4) – translator 2 |
| *áthem asmábhyaṃ randhaya* | F35 | 6.53.5–7c: √*radh* `lexmap '^radh'` – translator 3 |
| the weapons of 6.75 | *várman* `שריון`; *dhánus* / *dhánvan* `קשת` (one bow, two stems; *dhánvan* "waste land" is `מדבר`); *jyā́* `יֶתֶר` (vocalized: "remainder"); *ā́rtnī* the bow's two tips; *iṣudhí* `אַשְׁפָּה` (always vocalized: "rubbish"); *íṣu* `חץ`; *bā́ṇa* another word than *íṣu*; *hastaghná* `מגן־היד`; *áśvājani* `שוט־סוסים` (5.62.7d) | the hymn blesses each weapon in turn: **the riddles of stanzas 3–5 stay riddles in the line** (the bowstring whispers like a woman, the quiver is the father of many) – the solution only where the Sanskrit names it; the Bible's `אשפה` with sons (Ps 127:5) and `מגן` only in the apparatus – translator 3 |
| 6.28, the cows | *gā́vaḥ* `הפרות`; *goṣṭhá*, *khilyá*, *saṃskr̥tatrá*, *taskará* `השודד`, *stená* `הגנב`, *gópati* `אדון־הפרות`, *hetí* `קליע`, √*pr̥c* `מזג` (the pre-set `ערבב` was wrong: `lexmap`), *goṣṭhá* `מרבץ־הפרות` | "the cows are Bhaga, the cows are Indra": keep the bare identification; no `ברכה` for *bhadrá* (`טוב`) – translator 2 |
| Pūṣan 6.53–58 | *ā́ghr̥ṇi* `הלוהט`; *ajā́śva* "whose horses are goats"; *ā́rā* the awl; *karambhā́d* (`דייסת־שעורה`, 3.52); *paśupā́* `שומר־הבהמות`; *pathás pati* "lord of the road"; √*rikh* + *kikirā́* | the god of roads who finds lost cattle; the violence of 6.53 (tear open the Paṇis' hearts with an awl) stands as it is – translator 3 |
| Sarasvatī 6.61 | *vājínīvatī* `בעלת סוסות־הפרס`; *saptásvasar*; *triṣadhásthā*; *r̥ṇacyút* | river and goddess at once; *r̥ṇacyút* is disputed ("debt-remover" / "who shakes the debtor", Jamison) – translator 3 |
| the drum 6.47.29–31 | *dundubhí* `תוף` (BAU) | the drum is addressed; √*śvas*, √*krand*, √*stan* `רעם` one Hebrew each – translator 3 |
| the donors 6.27, 6.45.31–33, 6.47.22–25, 6.63.9–10 | §3.1 "(RV 6)" | the gift lists: every number and kind of thing; words opaque to the editors marked `(?)` |
| 6.9 the light inside | *jyótis* `אור`, *mánas* `מחשבה`, *hŕ̥d* `לב`; the weaving words *tántu*, *ótu* | Agni Vaiśvānara, "a light set for seeing"; the poet's "my ears fly open, my eye": no "enlightenment", no "soul" in line, note or intro – translator 1 |
| *hímā*, *hemantá* | `חורף` | "a hundred winters" is a full life; Ps 90 / Gen 6:3 only in the apparatus, if at all |
| *ari*, *aryá*, *ā́rya* | `הארי` … by `lexmap` | Book 7's distinctions: never "Aryan" |
| *ā́bharat … bhr̥ṣṭí*, *vájra* | `וַגְ'רָה` | Books 7, 2, 3, 4, 5 |

## 6. (reserved for the LXX layer – not applicable: no Greek)

## 7. Reserved and gated words, and traps (checked by `vedic_tools.py verify`; `gates` prints the regexes)
### 7.1 Never in a line
`אֱלֹהִים`; the root ברא (also `בְּרִיּוֹת`, `בְּרִיאָה`); `תְּהוֹם`; `תֹּהוּ` / `בֹּהוּ`; `רָקִיעַ`; `רֵאשִׁית` /
`בְּרֵאשִׁית`; `מַבּוּל`; `תֵּבָה`; `תַּנִּין` / `לִוְיָתָן` / `רַהַב`; `שְׁאוֹל`; `עֵדֶן`; `צֵלָע`; `עֵזֶר כְּנֶגְדּוֹ`;
`צֶלֶם` / `דְּמוּת`; the root עקד; `מַאֲכֶלֶת`; `שֶׂה`; `עֹלָה`; `נִיחוֹחַ`; `נְשָׁמָה`; `עֶרְוָה`; `מָאוֹר`; the root כפר;
the root שבת; `נָח` (the string of Noah: write `שָׁכַב`, `שָׁקַע`, `נִרְגַּע`).

### 7.2 Only for their source counterpart
`נָחָשׁ` (*áhi*, Av. *aži*; *sarpá* "snake", RV 10.16.6b, as the tool licenses: §11.8), `חֹשֶׁךְ` (*támas*), `רוּחַ` (*vā́ta / vāyú* – the wind; *ātmán* `נֶפֶשׁ`, *prāṇá* `נְשִׁימָה`,
*ásu* `חִיּוּת`), `זֶרַע` (*rétas*, *bī́ja*, Av. *taoxman*), `קֶשֶׁת` (*dhánus*), `אַיִל` (*meṣá*), `עָפָר` (*pāṃsú*),
`אֲדָמָה` (*bhū́mi*), `אָדָם` (*púruṣa*; Av. *maṣ̌iia*), `טוֹב` (*bhadrá*, *vásu*, *vāmá*, *sādhú*, *su-*, Av. *vohu*),
the root ברך (*āśís*, *svastí*), the root ארר (*√śap*), the root קדש (*médhya*, *yajñíya*, Av. *spəṇta*), `מִזְבֵּחַ`
(*védi*), `חַי` / `חַיִּים` / `חַיָּה` (*jīvá*, *ásu*, *ā́yus*, *mr̥gá*, Av. *gaiia*).

### 7.4 Never in a Rigveda line (the 2026-11-13 harmonization, table A row 8)
The root חטא (every form: `חֵטְא`, `חַטָּאת`, `חוֹטֵא`, `חָטָא`, `הֶחֱטִיא`, `חִטֵּא` …), `פֶּשַׁע` (and the verb), `סְלִיחָה` / `סָלַח`,
`וִדּוּי` / `הִתְוַדָּה`, `חֲרוֹן` (אַף) – never in a `>` line of the Rigveda keys (kind `rv`: projects 1, 2, 5, 6, 7). The Varuṇa
hymns ask for loosening and mercy, never for forgiveness or confession, and the Bible's vocabulary of sin would make
Psalms of them: *ā́gas* `אַשְׁמָה`, *énas* `עָוֹן`, √*muc* `שִׁחְרֵר`, √*mr̥ḍ* `רִחֵם`, √*hr̥̄* `זָעַף`, *héḷas* `רֹגֶז`. The prose texts
(AB 7, MBh 3.185, also ŚB, KU, Vd 2) are not gated: they keep `חטא` for *pāpá* / *pāpmán* (a later, nearer notion).
Checked by `vedic_tools.py verify` (`RV_RESERVED`, anchored at a word start; the verbal prefixes are a separate group
after the W prefixes; exempt: `מִפְשָׂעָה`, `תּוֹדָה` / `תּוֹדוֹת`, Asalluḫi `אסלוחי`); tested on every `>` line of the
folder (no false hit) and on bracketed forms (`ח[טא]`); selftest §10.

### 7.3 Always vocalized (traps)
`אֵל` / `אֵלִים` / `אֵלָה` / `אֵלוֹת` (gods: "to", "these"), `יָמָה` (Yama), `יִימָה` (Yima), `יָמִי` (Yamī), `מָנוּ`
(Manu), `סוֹמָה` (Soma), `מִיטְרָה` (Mitra), `אַדִיטִי` (Aditi), `מָוֶת` (and every `מות`), `אֲהוּרָה`, `אִשָּׁה` / `אִשֶּׁה`
where the fire-offering is near. The prohibitive *mā́* `אַל` (since 2026-12-23, §11.69: a bare `אל` is "to"; in the accented texts `verify` checks it).

## 8. Formulas (fixed; checked by script: | F | folded-source regex | Hebrew regex | lines |)
| F | Source (folded regex) | Hebrew (regex on the unvocalized line) | Lines |
|---|---|---|---|
| F1 | `kasmai devaya havisa vidhema` | `לאיזה אל נכבד במנחה` | RV 10.121.1–9 (the refrain: "To which god shall we do honour with an oblation?") |
| F2 | `ahann ahim` | `הרג את הנחש` | RV 1.32.1c, 2a (the dossier) |
| F3 | `peresat zarathustro ahurem mazdam` | `שאל זרתושטרה את אהורה מזדה` | Vd 2.1 (the question formula) |
| F4 | `ahura mazda mainiio spenista datare gaethanam astuuaitinam asaum` | `אהורה מזדה, הרוח הנדיבה ביותר, מעמיד בעלי החיים בעלי העצמות, נאמן הסדר` | Vd 2.1 (fixed by the VD translator, §11.3; *dātar* `מעמיד` since 2026-11-02, §11.9) |
| F4b | `datare gaethanam astuuaitinam asaum` | `מעמיד בעלי החיים בעלי העצמות, נאמן הסדר` | Vd 2.39, 42, 43 (the short address) |
| F5 | `sah? h[ao] ?u?vaca` | `אמר` | ŚB, AB: "he said" (DCS's analysed form *saḥ ha uvāca* added in Round 9 run 3) |
| F15 | ` yah? evam veda` | `מי שיודע כך` | the Brāhmaṇas' and Upaniṣads' "he who knows thus" (Round 9 run 3; pre-set – the first translator may revise it with a reason) |
| F6 | `yuyam pata svastibhih sada nah` | `אתם, שמרו עלינו בשלום תמיד` | RV 7, the Vasiṣṭha refrain closing 76 hymns ("Do you protect us always with well-being"; Round 7 run 1) |
| F7 | `mrla suksatra mrlaya` | `רחם, טוב־השלטון, רחם` | RV 7.89.1–4c (the refrain to Varuṇa) |
| F8 | `ta apo devir iha mam avantu` | `המים האלה, האלות, יעזרו לי כאן` | RV 7.49.1–4d |
| F9 | `brhad vadema vidathe suvirah` | `נדבר נא \(בקול\) רם במועצה רבי־גיבורים` | RV 2, the Gṛtsamada refrain closing 22 hymns ("May we speak loftily at the ritual distribution, rich in heroes"; Round 8 run 3) |
| F10 | `somasya ta mada indras cakara` | `בהתבסמות הסומה את אלה עשה אינדרה` | RV 2.15.2–9d ("These things Indra did in the exhilaration of soma") |
| F11 | `sa janasa indrah` | `הוא אנשים אינדרה` | RV 2.12.1–14d ("He, o peoples, is Indra"; written `הוא – אנשים! – אינדרה`) |
| F12 | `mahad devanam asuratvam ekam` | `גדולה היא שררת האלים האחת` | RV 3.55.1–22d ("Great is the one lordship of the gods"; Round 9 run 1) |
| F13 | `sunam huvema maghavanam indram` | `למזל נקרא נא לבעל־השפע אינדרה` | RV 3, the Indra refrain, pāda a (12×; F13–F13c together) |
| F13b | `asmin bhare nrtamam vajasatau` | `לגברי ביותר בפשיטה הזאת בזכייה בפרס` | pāda b |
| F13c | `srnvantam ugram utaye samatsu` | `השומע העז לסיוע בהתגוששויות` | pāda c |
| F13d | `ghnantam vrtrani samjitam dhananam` | `ההורג מחסומים מנצח־ההון` | pāda d |
| F14 | `ilam agne purudamsam sanim goh` | `רוויה אגני רבת־נפלאות זכייה בפרות` | RV 3, the Agni refrain, pāda a (7×) |
| F14b | `sasvattamam havamanaya sadha` | `תמיד־ביותר לקורא \(לך\) הבא להצלחה` | pāda b |
| F14c | `syan nah sunus tanayo vijava` | `יהי לנו בן תולדה מגופנו` | pāda c |
| F14d | `agne sa te sumatir bhutv asme` | `אגני יהי רצונך הטוב הזה עמנו` | pāda d |
| F16 | `nu stuta indra nu grnanah` | `עתה משובח אינדרה עתה מהולל` | RV 4.16.21a, 17.21a, 19.11a, 20.11a, 21.11a, 22.11a, 23.11a, 24.11a (the Vāmadeva Indra closing stanza, pāda a) |
| F16b | `isam jaritre nadyo na pipeh` | `רענון למהלל כנהרות הגאה נא` | pāda b |
| F16c | `akari te harivo brahma navyam` | `נעשה לך בעל־הצהבהבים נוסח חדש` | pāda c |
| F16d | `dhiya syama rathyah sadasah` | `בהגות נהיה נא רוכבי־מרכבה זוכי־תמיד` | pāda d; also RV 4.56.4d |
| F17 | `vayav a candrena rathena` | `רוח הנה במרכבה הבהירה` | RV 4.48.1c, 2c, 3c, 4c (the Vāyu refrain, pāda c; translator 6) |
| F17b | `yahi sutasya pitaye` | `בוא לשתיית הסחוט` | RV 4.48.1d, 2d, 3d, 4d (pāda d) |
| F18 | `isam stotrbhya a bhara` | `רענון למשבחים הבא` | RV 5.6.1e–10e (the refrain "bring refreshment to the praisers"; Round 11 run 1, translator 1) |
| F19 | `utaidhi prtsu no vrdhe` | `והיה לנו במאבקים לגדילה` | RV 5.9.7e, 5.10.7e, 5.16.5e, 5.17.5e (written `וֶהֱיֵה …`; translator 1) |
| F20 | `vrsann indra vrsabhir vrtrahantama` | `פר אינדרה עם הפרים הורג־ורטרה ביותר` | RV 5.40.1c, 2c, 3c (translator 2) |
| F21 | `sam asvinor avasa nutanena` | `עם עזרתם החדשה של האשוינים` | RV 5.42.18a = 43.17a = 76.5a = 77.5a (the Atris' Aśvin closing stanza; translator 2, reviewer 5) |
| F21b | `mayobhuva supraniti gamema` | `עם ההנהגה הטובה מביאת־ההנאה נתאחד נא` | pāda b (both instr. sg. fem.) |
| F21c | `a no rayim vahatam ota viran` | `הנה הובילו אלינו עושר וגם גיבורים` | pāda c |
| F21d | `a visvany amrta saubhagani` | `וגם בני־אלמוות את כל המזלות הטובים` | pāda d (*amr̥tā* an unaccented vocative dual) |
| F22 | ` a yahy agne atrivat` | `בוא אגני כמו אטרי` | RV 5.51.8c, 9c, 10c (translator 2) |
| F22b | ` sute rana` | `עלוז בסחוט` | RV 5.51.8d, 9d, 10d |
| F23 | `subham yatam anu ratha avrtsata` | `אחרי הנוסעים אל הנוי התגלגלו המרכבות` | RV 5.55.1d–9d (translator 3) |
| F31 | `madema satahimah suvirah` | `נתבסם נא בני־מאה־חורפים רבי־גיבורים` | RV 6.4.8d, 10.7b, 12.6d, 13.6d, 17.15b, 24.10d (the Bharadvājas' refrain; Round 12 run 1, translator 1, reviewer 1) |
| F32 | `acha no mitramaho deva devan` | `אל האלים למעננו גדול־הרעות אל` | RV 6.2.11a = 6.14.6a (written `אֶל הָאֵלִים, למעננו, גדול־הָרֵעוּת, אֵל,`) |
| F32b | `agne vocah sumatim rodasyoh` | `אגני אמור את הרצון הטוב של שתי המחצות` | RV 6.2.11b = 6.14.6b |
| F32c | `vihi svastim suksitim divo nrn` | `רדוף אחר שלום אחר דירה טובה אחר גברי השמים` | RV 6.2.11c = 6.14.6c |
| F32d | `dviso amhamsi durita tarema` | `את השונאים את המצוקות את המכשולים נעבור נא` | RV 6.2.11d = 6.14.6d |
| F32e | `ta tarema tavavasa tarema` | `אותם נעבור נא בעזרתך נעבור נא` | RV 6.2.11e = 6.14.6e = 6.15.15e |
| F33 | `ayam sa soma indra te sutah piba` | `זה הסומה ההוא אינדרה סחוט לך שתה` | RV 6.43.1c–4c (written `… לך: שְׁתֵה!`; translator 2, reviewer 2) |
| F34 | `somah sutah sa indra te` | `הסומה הסחוט ההוא אינדרה לך` | RV 6.44.1c–3c (*te* goes with *mádaḥ*; reviewer 2) |
| F34b | `asti svadhapate madah` | `הוא ההתבסמות אדון־הכוח־העצמי` | RV 6.44.1d–3d |
| F35 | `athem asmabhyam randhaya` | `ואז הכנע אותו לנו` | RV 6.53.5c–7c (written `ואז הַכְנֵעַ אותו לנו!`; translator 3, reviewer 2) |
| F35b | `a rikha kikira krnu` | `שרוט עשה לקרעים` | RV 6.53.7a, 8d (written `שְׂרוֹט, עֲשֵׂה לקרעים`) |
| F36 | `raksa makir no aghasamsa isata` | `גונן אל ישלוט בנו אף מקלס־רע` | RV 6.71.3d = 6.75.10d (written `גוֹנֵן; אַל …!`; translator 3, reviewer 2) |
| F37 | `aditih sarma yachatu` | `אדיטי תושיט מחסה` | RV 6.75.12d = 17d |


## 9. Repeated lines and the dossier
- Identical folded source lines get identical Hebrew (`verify` lists every difference: justify or fix). Vd 2's three
  enlargements of the earth (2.8–11, 12–15, 16–19) and its command / execution pairs (2.25 ↔ 2.33 …) are the corpus's
  great repetitions: the later copy copies the first copy's Hebrew and changes exactly what the Avestan changes.
- **RV 1.32 and the fifth-day dossier:** `data RV1.32` shows the dossier's Hebrew for its 24 pādas. Copy it; revise only
  with a reason, and record the revision in your section of the project (the coordinator applies it to the dossier, so
  the two stay identical).

## 10. Self-test lines (`vedic_tools.py selftest`: | KEY label | expect | Hebrew |)
| Line | Expect | Hebrew |
|---|---|---|
| RV10.129 1a | ok | `לא היה אז אַיִן, ולא היה יֵשׁ;` |
| RV10.129 1a | err | `לא היה אז תהו, ולא היה יש;` |
| RV10.129 3a | ok | `חושך היה, בחושך מכוסה, בתחילה;` |
| RV10.129 1d | err | `מה היו המים, חושך עמוק?` |
| RV1.32 1c | ok | `הרג את הנחש, פילח (מעבר) למים,` |
| RV1.32 1c | err | `הרג את התנין, פילח (מעבר) למים,` |
| RV10.121 1d | ok | `לְאֵיזֶה אֵל נכבד במנחה?` |
| RV10.121 1d | err | `לאיזה אל נעבוד בקרבן?` |
| RV10.10 7a | err | `חשק ימה בא עלי, ימי,` |
| SB1.8.1 1b | err | `אל מנו הביאו מים בבוקר, והנה דג בתבה` |
| SB1.8.1 4b | err | `בשנה פלונית יבוא המבול` |
| SB1.8.1 4b | ok | `בשנה פלונית יבוא השטף` |
| RV7.86 4a | ok | `מה הייתה האשמה, וַרוּנָה, הגדולה,` |
| RV7.86 4a | err | `מה היה החטא, וַרוּנָה, הגדול,` |
| RV7.86 4d | err | `מטה אליך אלך נא – בלי ח[טא], בקידה, נמרץ.` |
| RV7.86 3d | err | `"וַרוּנָה הזה, בחרון אפו, זועף עליך."` |
| RV7.88 6c | err | `סלח לנו, (אנו) בעלי־העוון, כלפיך, בעל־התעתועים (?) –` |
| RV7.86 3c | ok | `אותו הדבר אכן אומרים לי המשוררים האחרונים:` |
| RV2.1 16d | ok | `נדבר נא (בקול) רם במועצה, רבי־גיבורים.` |
| RV2.1 16d | err | `נדבר נא גדולות במועצה, רבי־גיבורים.` |
| RV2.12 1d | ok | `הוא – אנשים! – אינדרה.` |
| RV2.28 5a | err | `התר ממני את החטא כמו חבל;` |
| RV3.55 1d | ok | `גדולה היא שררת הָאֵלִים האחת.` |
| RV3.55 2d | err | `גדולה היא אלוהות הָאֵלִים האחת.` |
| RV3.30 22a | ok | `למזל נקרא נא לבעל־השפע, אינדרה,` |
| AB7 15.2e | ok | `שוכבים כל חטאיו, הרוגים ביגיעה שבדרך.` |
| RV7.20 3c | ok | `פיזר אִינְדְּרָה את הקרבות, טוב־החוסן,` |
| RV7.20 9b | err | `וגם הגנבני (?) הטוב התגעגע, בעל־השפע;` |
| RV2.23 12c | ok | `בְּרִהַסְפַּתִי – אַל ישיג אותנו נשק הקטל שלו!` |
| RV2.23 12c | err | `בְּרִהַסְפַּתִי – אל ישיג אותנו נשק הקטל שלו!` |

## 11. Merged from the translators (numbered by part; the coordinator)
### 11.1 RV 10.129, 10.121, 10.72, 10.190 (translator 1; merged 2026-10-30)
- Confirmed in real lines: every pre-set row of §5.1 it met. New (binding from now on): *a-vātá* `בלי רוח` (the wind
  stays visible; `vedic_tools` now licenses `רוח` by *avāta*); *praketá* `סימן` (`אות` reserved by sense: Gen 1:14),
  *apraketá* `חסר־סימן`; *amŕ̥ta* `אלמוות` (plene, as Hesiod); *ābhú* `הַנִּהְיֶה`; *bándhu* `קרבה` / `קרוב`;
  *raśmí* `מיתר`; *sám √vr̥t* `התהווה` (the formula *sám avartata ágre* `התהווה בתחילה`); √*an* `נשם`; *visárjana*
  `שילוח`; *páti* `אדון`; √*dhr̥* `החזיק`; √*stambh* `תמך`; √*dr̥h* `מוצק`; *dhárman* `יסוד`; *nā́ka* `הכיפה`; *ásu*
  `חִיּוּת`; *dákṣa* (common noun) `כשרון`; *yugá* `עידן`; *ā́śā* `פאות`; *uttānápad* `פשוקת־הרגליים`; *bhū́* `אדמה`;
  *sám √dham* `נפח`, *karmā́ra* `נַפָּח` (the natural smith's verb, tagged against Gen 2:7); *reṇú* `אבק`; √*kl̥p* caus.
  `ערך`; *vaśín* `מושל`; *ví √dhā* `חילק`; *ahorātrá* `ימים ולילות`; *arṇavá* `גועש`; *svàr* `האור`. Names: Dakṣa
  `דַּקְשָׁה`, Rasā `רַסָה`, Mārtāṇḍa `מָארְטָאנְדָּה`, the Yatis `יַתִּים` (always vocalized: "orphans").
- **Rulings:** *dhātár* = `הַמַּעֲמִיד` (accepted: `סֵדֶר` is *r̥tá*'s, and √*dhā* = `העמיד` keeps the root);
  *yathāpūrvám* (10.190.3b) = `זה אחר זה (?)` by the RV dictionaries (accepted; "as before", the later cyclic reading, in
  the apparatus; an open question for the user); *loká* = `עוֹלָם`, so that *rájas* keeps `מֶרְחָב` alone.
- Tool fixes (2026-10-30): the Himavat regex no longer matches the adjective *himávant* "snowy"; the `עולה` gate blocks
  only the cult forms (`העולה`, `עולות`, `לעולה`), not the participle "rising".

### 11.2 RV 10.90, RV 1.32 (translator 1, part 2; merged 2026-10-30)
- Also from part 1: *mahimán* `גדולה`, *mahitvá* `גודל`; *tuchyá* `ריקות`; √*guh* `חבוי`; ápi √*dhā* `סגור`; *addhā́*
  `בוודאות`; *aṅgá* `אכן`; *ádhyakṣa* `המשגיח`; *manīṣā́* `תבונה`; *tadā́nīm* `אז`, *tárhi* `באותה עת`; *rā́jan* `מלך`;
  *jágat* `העולם הנע`; √*īś* `שלט`; *dvipád / cátuṣpad* `בעל שתי הרגליים / בעל ארבע הרגליים`; *bála* `כוח`; *br̥hánt*
  `רם`; *pradíś* `כיוונים`; *tīvrá* `חריף`; √*nr̥t* `רקד`; *bhúvana* `ההוויות` (not `עולם`, which is *loká*'s: 10.72.7b
  changed); *saṃvatsará* `שנה`; *rā́trī* `לילה`; the closing formula *vayáṃ syāma pátayo rayīṇā́m* `נהיה נא אדוני עושר`.
- 10.90: *púruṣa* `אדם` (the name Puruṣa in a note and footnote); √*tan* + *yajñá* `פרש (זבח)`; *yajñéna yajñám
  ayajanta* `בזבח זבחו האֵלִים את הזבח`; *sarvahút* `נוסך הכל`; *amr̥tatvá* `אלמוות`; *ánna* `מזון`; *pā́da* (quarter)
  `רבע`; *ā́jya* `חמאה מזוקקת`; *idhmá* `עצים`; *samídh* `זרד`; *paridhí* `מקל־גדר`; *barhís* `מצע העשב`; the classes
  `בְּרַהְמִין`, `רָאגַ'נְיָה`, `וַאישְׁיָה`, `שׁוּדְרָה`; names Virāj `וִירָאג'`, the Sādhyas `הַסָּאדְהְיָה` (added to §3.1).
- 1.32: *vŕ̥ṣan* `פר`; *maghávan* `בעל־השפע`; *sā́yaka* `חץ`; *suta* `סחוט`; *tríkadruka* `שלושת הגביעים`; √*han* `הרג`,
  but `הנחית` where the object is the weapon (7b); √*pr̥tany* `ערך קרב`; √*yudh* `נלחם`; √*ji* `ניצח`; *vyàṃsa*
  `פרוש־הכתפיים`; *vadhá* `נשק הקטל`; *vatsá* `עגל`; *vidyút* `ברק`, *tanyatú* `רעם`, *míh* `ערפל`, *hrādúni* `ברד`;
  *śyená* `נץ`; *carṣaṇí* `עמים`. The dossier's 1.32 revised in 5a and 5d (both files identical: `verify RV1.32`).
- Tool fixes: the `עפר` licence no longer includes *reṇú* (`אבק`); the כפר gate allows the simile "like a bull / cow"
  where the source has *iva* / *ná* with a cattle word.

### 11.3 The flood: ŚB 1.8.1, MBh 3.185, Vd 2 (translator 2; merged 2026-10-30)
- F4 fixed: `אֲהוּרָה מַזְדָּה, הרוח הנדיבה ביותר, עושה בעלי החיים בעלי העצמות, נאמן הסדר!` (*dātar* `עושה` → `מעמיד`, 2026-11-02, §11.9); F4b the short address
  (2.39, 42, 43). Av. *spəṇta* `נדיב` (not the root קדש: `הרוח הקדושה` would echo Ps 51:13 – open for the user);
  *aṣ̌auuan* `נאמן הסדר`; *mrū-* `אמר`, *aog-* `דיבר`, *paiti-aog-* `השיב`, *pərəs-* mid. `נועץ`; *yazata* `ראויי
  הזבח`, *māzdaiiasni* `זובחי מזדה` (Av. *yaz-* = Skt *yaj* = `זבח`); *frād-* / *vard-* `הצמיח` / `הגדיל` (not
  `פרה` / `רבה`); *vi-šu* `התרחב` / `הרחיב`; *ham-gam* / *haṇjamana* `התאסף` / `אספה`; *aŋra mainiiu* `הרוח
  המזיקה`; *raōcana* `חלון`; *miϑβara* `זוגות־זוגות`; *frakauua* `גיבן`.
- Names: Vaivasvata `מָנוּ בן וִיוַסְוַנְט`; Av. *vīuuaŋhana* `בן וִיוַנְגְהְוַנְט` (Yama, Manu and Yima visibly
  brothers); Brahmā `בְּרַהְמָה`; Vaiśaṃpāyana, Gaṅgā, Karšiptar, Uruuatat̰.nara as in the files.
- Sanskrit: √*bhr̥* `גידל`; *pralaya* `כיליון`; √*sr̥j* / *sarga* `שילח` / `שילוח` (the RV's root kept); *tapas* +
  √*tap* `התלהט להט`; *animiṣa* `שאינו ממצמץ`; *āśís* `ברכה`. Recorded splits: *éka* + *evá* `לבדו`; epic *salila*
  `מים` (the RV's *salilá* keeps `נחשול`); √*bandh* of a boat `קשר` (a victim `כפת`); *upa-* √*kl̥p* `הכין`, *ava-*
  `ערך`.
- Tool fixes: the `רוח`, `טוב`, `חי` licences widened (*vāta* in compounds, the vocative *sādho*, CAB's *gaiia*); the
  deva trap no longer fires on `אל` "to" because of an unrelated *dev*-string; `ave` prints the whole CAB record; the
  Nārada regex skips *narādhipa*.

### 11.4 The binding: ŚB 1.2.3.6–9, AB 7.13–18, KU vallī 1 (translator 3; merged 2026-10-30)
- √*yaj* with the instrumental kept (`ובו אזבח לך`, `זבח לי בו!`); *niṣ-√krī* `פָּדָה` [equivalent, Ex 13:13, 34:20 –
  open for the user]; *ni-√yuj*, *ni-√dā* `כפת`; *śā́sa* `סַכִּין` (a split from *así* `חֶרֶב`: two source words);
  *vi-√śas* `נִתַּח`; the four priests `כוהן־הקריאה` / `כוהן־המעשה` / `כוהן־הנוסח` / `כוהן־הזמרה`; *abhí-√sic* `יצק על`
  (not `משח`); *om* `אוֹם` (not `אמן`); *tathā́* `כן`; *jyéṣṭha* / *kániṣṭha* / *madhyamá* `הגדול` / `הקטן` /
  `האמצעי`; *jyaiṣṭhya* `בכורה` (open); *tāta* `יקירי`; *sákhi* `חבר` (*mitrá* is `רֵעַ`); √*car* `נדד`, the refrain
  *carā evá* `"נדוד!"`; √*jan* `נולד` throughout (the son, the teeth, the dropsy); √*labh* `השיג`; *médhya* `ראוי
  לזבח` (instead of the root קדש: the RESERVED licence stays, the rendering changes); *kimpúruṣa* `מֵעֵין־אָדָם` (not
  `מה אדם`: Ps 144:3); *pā́ṅkta* `מחומש`; *mr̥tyupāśa* `חבלי מָוֶת` [equivalent, Ps 18:5, 116:3]; *uṣṭra* `גמל` (open:
  MW "buffalo"). Names: Devarāta `דֵּוַרָאטָה`, Jamadagni `גַ'מַדַגְנִי`, Ayāsya `אַיָאסְיָה`, Madhuchandas
  `מַדְהוּצְ'נְדַס`, Gautama `גָּאוּטַמָה`; Uṣas `שַׁחַר`, the Viśve Devāḥ `כָּל־הָאֵלִים`.
- Tool fixes: the name check splits on `…`; the Agni name rule applies in the RV only; the `עֶרְוָה` gate no longer reads
  `שערות` "hairs" as ש + ערות.

### 11.5 Yama and the dead: RV 10.10, 10.14–10.18 (translator 4; merged 2026-10-30)
- *svadhā́* in the funeral hymns `סְוַדְהָא` (pl. `קריאות־הסְוַדְהָא`), *svā́hā* `סְוָאהָא` (the split from 10.129's
  `כֹּחַ עַצְמִי` recorded); 10.10: *sahaśéyya* `משכב־יחד`, *ni √gam* `בא על`, *jāmí* `אחווה` (`בני־אחווה`), *ájāmi*
  `לא־אחווה`, *pāpá* `רע` (no Lev 18 word in a line); *parā́ √i* `הלך למרחוק`; *sám √gam* `התאחד`, *saṃgámana*
  `מאחד`; *jīvaloká* `עולם החיים`; *ásunīti* `הנהגת־החִיּוּת`; *kṣám* `תבל`; √*dah* `שרף`, √*śuc* `בער`, √*tap* `להט`,
  √*hi* `שגר`; *kravyā́d* `אוכל־הבשר`, *jātávedas* `יודע־הנולדים` (translated epithets); *yóni* `רחם` (`מיטה` in
  10.18.7d: a split by sense). Names: Gandharva, Mātalī, the Kavyas, Vairūpas, Navagvas, Atharvan, Bhṛgu, Saramā, Viṣṇu,
  the Aśvins, the Vasiṣṭhas, as in the files.
- **Rulings:** *śárīra* = `גְּוִיָּה` everywhere, *tanū́* = `גוף` (RV 1.32.10b changed from `הגוף`); *svadhā́* stays
  transliterated in the funeral hymns; 10.10.14d `הסכמה טובה מאוד` kept, with its note that the echo of Gen 1:31 exists
  only in Hebrew.
- Tool fixes: `בֶּרֶךְ` "knee" licensed by *jā́nu*; the `טוב` licence covers *vásiṣṭha*.

### 11.6 The gambler and the frogs: RV 10.34, 7.103 (translator 4, part 2; merged 2026-10-30)
- *akṣá* `קובייה` (feminine), *kitavá* `מהמר`, √*dīv* `הימר`, √*krīḍ* `שיחק`, *íriṇa* `גומת ההימור`, *sabhā́*
  `בית־הוועד`, *babhrú* `החומות`, *vrā́ta* / *gaṇá* `להקה`; *maṇḍū́ka* `צְפַרְדֵּעַ` (feminine verbs, as Exod 8:2);
  *ugrá* `עז`, *dhr̥ṣṇú* `נועז` (RV 10.16.7c changed); *manyú* `כעס`; *mitrá* (friendship) `רעות`; *kr̥ṣí* / √*kr̥ṣ*
  `חריש` / `חרש`; *vā́cam akrata* `השמיעו קול`. Names: Mūjavant `מוּגַ'וַנְט`; *vibhī́daka* `וִיבְּהִידַקָה`.
- **Rulings:** *vratá* splits by sense – a god's ordinance `תקנה`, a person's observance `נדר` (*vratacārín*
  `מקיימי־נדר`); RV 10.34.11d keeps `אַגְנִי` (in the RV the fire is the god: renderings §3.2).

### 11.7 The Kaṭha Upaniṣad, vallīs 2–3 (translator 3, part 2; merged 2026-10-30)
- *śréyas* / *préyas* `הַטּוֹב` / `הַנָּעִים` (`נעים` split from *priyá* `אהוב`); *buddhí* `שכל`, *indriyá* `חוש`,
  *vijñāna* `הבנה`, *avyakta* `הבלתי־גלוי`; *bráhman* `בְּרַהְמַן` also in the Upaniṣad (*brahmaloka* `עולם בְּרַהְמַן`);
  *akṣára* `הבלתי־כלה` (noted: also "syllable"); *rátha* `מרכבה`, *sā́rathi* `עגלון`, *pragraha* `מושכות`, *háya*
  `סוס`, *gocara* `מרעה`, √*yuj* `רתם`, *yoga* `רתימה`; *saṃsāra* `הסבב`; *padá* `מדרך`; *nitya* `קבוע`, *dhruvá*
  `יציב`, *dhárma* `משפט`; *kṣura* `תער`; *medhā́* `דעת`. The base (GRETIL) lacks KU 2.15 (noted at 2.14b).
- Tool fixes: the `טוב` licence covers *śreyas*; the Indra name rule skips *indriya* "sense".

### 11.8 Cross-text consistency review (merged 2026-10-30)
Pass (b) across the 20 texts, after the four translators: `lexmap` (every "more than one Hebrew" lemma judged; most are
inflection, preverbs, particles, or homographs merged by the folding: *hu* "pour" / *hū* "call", *kr̥* / *kr̥̄*, *śū́ra* /
*sū́ra*, √*āp* / *áp*), `lemma`, `grep`, and a reverse lookup of the key Hebrew words. The key words agree across the
Sanskrit texts: *devá* `אֵל`, *ātmán* `נפש`, *prāṇá* `נשימה`, *ásu* `חִיּוּת`, *tanū́* `גוף`, *śárīra* `גְּוִיָּה`, *mánas*
`מחשבה`, *pr̥thivī́* `ארץ`, *bhū́mi* `אדמה`, *dyú* `שמים`, *ā́pas* `מים`, *samudrá* `ים`, *párvata* / *girí* `הר`, *yajñá* /
√*yaj* `זבח` (Av. *yaz-* too), *havís* `מנחה`, √*hu* / *ā́huti* `נסך`, *médha* `לשד הזבח`, *paśú* `בהמה`, √*han* `הרג`,
√*bandh* / *ni-√yuj* `כפת`, *así* `חרב`, *putrá* `בן`, *pitŕ̥* `אב` / `האבות`, *mr̥tyú* `מָוֶת`, *amŕ̥ta(tva)* `אלמוות`,
*r̥tá* `סדר` (Av. *aša* too), *satyá* `אמת`, √*sr̥j* `שלח` / `שילוח`, √*jan* `נולד` / `הוליד`, √*bhū* `נהיה` / `היה`, √*kr̥*
`עשה`, *loká* `עולם`, *rájas* `מרחב`, *prajā́* `צאצאים`, and the names (Manu, Yama, Yima, Agni – `אש` outside the RV
except where the god speaks or is invoked, AB 7.16–17 –, Indra, Varuṇa, Prajāpati, Vivasvant).

**Changes (13 `>` lines, 11 rows; the פירוק and the generated files follow):**
| Lemma | Old Hebrew | New Hebrew | Lines | Reason |
|---|---|---|---|---|
| *nár / nara* | `איש` | `גבר` | KU1 2.8a, 3.9a | §5.1 *nár* `גֶּבֶר`, as MBh 3.185.54c (*naraḥ* `הגבר`) and the RV |
| *vadhá* (pl.) | `כלי־הקטל` | `נשקי הקטל` | RV1.32 6c | §11.2 *vadhá* `נשק הקטל` (5b); `כלי־ההרג` stays *vádhar*'s (9b) – no dossier pāda touched |
| √*bhū* | `נעשה` | `נהיה` | MBH3.185 13a | §5.1 √*bhū* `נִהְיָה`; `נעשה` is √*kr̥*'s passive |
| *súkr̥ta* | `המתוקן` | `העשוי היטב` | RV10.34 11b | as RV 10.15.13d and KU 3.1a |
| *iṣṭāpūrtá* | `הזבחים והנדבות` | `הזבחים ומעשי הנדיבות` | RV10.14 8b (and its note) | the earlier precedent, KU 1.8a `זבחים ומעשי נדיבות` |
| *purú* | `מרחבי (הגועש)` | `(הגועש) הרב` | RV10.10 1b | `מרחב` is *rájas*'s alone (§5.1, §11.1) |
| *uruvyácas* | `רחבת־המרחב` | `רחבת־ההיקף` | RV10.18 10b | the same: *vyácas* "extent" is not *rájas* |
| *yazata* | `ראויי־הזבח` | `ראויי הזבח` | VD2 20, 21 | §11.3's form, as RV *yajñíya* (10.14.5a, 6c; 10.18.2d) |
| *mártya* | `לבן־התמותה` | `לבן התמותה` | RV10.15 7b | §5.1 `בֶּן תְּמוּתָה`, as everywhere else |
| *vaivasvata* | `בן־ויוסונט` | `בן ויוסונט` | KU1 1.7b | as RV 10.14.1c and MBh 3.185 (1c, 10c, 11a, 51c) |
| *gharmá* | `החלבים` | `החֲלָבִים` (vocalized) | RV7.103 9d | "milks", not *médas* `חֵלֶב` "fat" (RV 10.16) |

**Splits checked and kept** (each has a line in its apparatus; the five marked + got it in this review):
- *nár* `אנשים` in VD2 41 (a pair of man and woman); *zam* `ארץ` (and `אדמה` as material, VD2 31) against RV *kṣám*
  `תבל` (+ VD2 8); Av. *dā-* `עושה` (by sense; *dātar* = `מעמיד` since 2026-11-02, §11.9) beside Skt *dhātár* `הַמַּעֲמִיד`, Av. *maṣ̌iia* `אדם` (§5.3) against
  *mártya*, Av. *mainiiu* `רוח` against *manyú* `כעס` (+ VD2 1); Av. *ahu-* "existence" `הקיום` against *ásu* (+ VD2 22);
  Av. *pasu* `צאן` against *paśú* `בהמה` (§5.3).
- *páyas* `לשד` (RV 10.17.14) beside *médha* `לשד הזבח` (+ RV10.17 14a); *suvidátra* `נדיב` (RV 10.14–10.17) beside Av.
  *spəṇta* `נדיב` (+ RV10.14 10c).
- *dhárma* `הדבר` (KU 1.21a) / `משפט`; *rūpá* `יופי` (AB 7.13.8b, the gāthā) / `צורה`; *yóni* `רחם` / `מיטה` / `קן`
  (RV 10.34.11b); *vā́c* `קול` / `מלה` / `דיבור` by sense; *dyú* "day" `הימים` (RV 10.17.11a); √*as* `נעשה` in AB 7.17.2e
  (the change of name, noted); √*bandh* of a boat `קשר`; *śā́sa* `סכין` / *así* `חרב`; *svadhā́*; *vratá*; *salilá*; the
  recorded *éka* + *evá* `לבדו`; *zam* `אדמה` in VD2 31 (Gen 2:7 tagged [divergence]).
- One Hebrew for several near-synonyms (kept, not reserved words): `מים` (*ā́pas*, *ámbhas*, *udaka*, *jala*, epic
  *salila*), `ים` (*samudrá*, *sāgara*), `גיבור` (*vīrá*, *śū́ra*), `אישה` (*strī́*, *nā́rī*, *yóṣit*, *jāyā́*), `טוב־לב`
  (*sumánas*, MBh's vocative *sādho*, *suhŕ̥daya-*).
- `נָחָשׁ` for *sarpá* (RV 10.16.6b): the tool licenses it and the entry says so; §7.2 now names it.

**Bible-comparison lines** (the key parallels of the six projects, ~55 lines): every tag fits the Hebrew of its line; no
false echo found (`חרב` / `סכין`, `כפת`, `ספינה`, `שטף`, `זבח`, `נסך` keep Gen 6–9 and 22's words out of the lines), and
the real hidden echoes are written and tagged (`חושך`, `רוח`, `זרע`, `אדמה` RV 10.18.10a, `אדם` RV 10.90, `גיבן` Vd 2.29,
`חורף` Vd 2.22). No line of the RV 1.32 dossier excerpt changed.

**Open (for the user):**
- Av. *dā-* / *dātar* against Skt *dhā* / *dhātár*: the cognate rule (*aša* = *r̥tá*) would give `מעמיד`, but F4's
  `עושה` follows the Avestan sense "create"; kept, open. **Settled 2026-11-02** (§11.9): *dātar* = `מעמיד`.
- `עושה` was then both Av. *dātar* and √*kr̥* / Av. *kar-* (`עשה`; settled 2026-11-02: *dātar* `מעמיד`); `נדיב` both *spəṇta* and *suvidátra*; `לשד` both
  *páyas* and *médha*'s head word – each recorded, none a reserved word.
- RV 10.10.13d / 14b (the one repeated-line difference `verify` lists: `תחבק` / `יחבק`) is justified by the change of
  subject.

### 11.9 2026-11-02 harmonization (the Round 5 finalization; the lead's decision)
**2026-11-02 harmonization** (the Round 5 finalization): Av. *dātar* (Ahura Mazdā's epithet) = `מַעֲמִיד` – the Hebrew of
its Sanskrit cognate *dhātár* `הַמַּעֲמִיד` (RV 10.190.3; RV 10.18), by the cousin-cognate principle (*aša* = *r̥tá* `סדר`;
guidelines §6.7, 2026-10-30, principle 3), and because `עושה` also renders Av. *kar-* / √*kr̥* in the same text
(`שעשה יִימָה`), which hid that the Avestan uses two verbs. Meaning: "establisher, creator". The verb *dā-* itself stays
by sense (*daδuuā̊* `העושה`, Vd 2.20–21; *dātō* "I was made"). Changed: F4 → `אֲהוּרָה מַזְדָּה, הרוח הנדיבה ביותר,
מעמיד בעלי החיים בעלי העצמות, נאמן הסדר`, F4b → `מעמיד בעלי החיים בעלי העצמות, נאמן הסדר` (§8); Vd 2.1, 2.39, 2.42,
2.43 (`עושה בעלי החיים` → `מעמיד בעלי החיים`, with their glosses and the note of 2.1). The open item of §11.8 is settled.

### 11.10 RV 7.1–7.9 (Book 7, translator 1 = part 1; merged 2026-11-09)
- **Binding for Book 7:** every row of the part's Decisions and Proposals (`7-ריגוודה-ספר-ז/project.md`, part 1). §5.5 confirmed in real lines, with **one refinement:** √*tr̥̄* simplex "cross, overcome" `עבר` (precedent 1.32.14d); `העביר` only for the causative / *prá* (as √*pr̥* caus.).
- New (selection): √*śaṃs* `קילס` (*praśastá* `מקולס`, *nárāśáṃsa* `קילוס־הגברים`) kept apart from √*stu* `שיבח` and √*gr̥̄* `הילל`; √*īḍ* `התפלל אל`, *īḷénya* `ראוי־לתפילה`; √*idh* `הצית`; *samídh* `זרד`; *ghr̥tá* `חמאה מזוקקת`; *suvr̥ktí* `שזירה טובה`, √*vr̥j* `שזר`; *arká* `זמר`, √*arc* `זימר`; *mántra* `מימרה`; *matí* `רעיון`; *vácas* `דיבור`; √*vand* `הוקיר`; *íṣ* `רענון`; *śrávas* `תהילה`; *rātí* `מתנה`; *dráviṇa* `נכסים`; √*dāś* `הגיש`; *dyumná* `הדר`; *ketú* `משואה`; *bhānú* `זיו`; *bhā́s* `נהרה`; *pā́jas* `נגה`; √*dī* `האיר`; √*śuc* `בער`, *śocís* `בערה`; √*bhā* `זרח`; √*ruc* `נצץ`; *ánīka* `פנים`; *prátīka* `חזות`; *pāvaká* `מטהר`; *śukrá* `בוהק`; *mandrá* `משמח`; *vípra* `נלהב`; *krátu* `רצון`; *cétas* `קשב`; *gr̥hápati* `אדון־הבית`; *viśpáti* `אדון־השבט`; *yáviṣṭha* `הצעיר ביותר`; *átithi* `אורח`; *sahasāvan* / *sáhasvant* `בעל־העוז`; *suvī́ra* `רב־גיבורים`; *śéṣas* `נצר`; *tánaya* `תולדה`; *ápatya* `ולד`; *púr* `מבצר`; *paṇí* `הַפַּנִי` (always vocalized); *arí* `אָרִי`; √*uruṣy* `הרחיב (ל־)`; √*hū* `קרא`; the plural *agnáyaḥ* `אַגְנִים` (the fire is the god).
- For the later parts (not met in 7.1–9; confirm in real lines): *ukthá* `אמירה`; *purohita* `המועמד־בראש`; *ŕ̥tvij* `כוהן־העונה`; *yúvan* `צעיר`; *stóma* `שבח`; *manīṣā́* `תבונה`; *ūtí* `סיוע`.
- **Recorded split** (for the round's harmonization): *havyá* `תקרובת` in Book 7 (§5.5) against `מנחה` in RV 10.14–16 (where it shares *havís*'s word).
- Names added to §3.1 (RV 7): Mitra alone, Bhāratī, Nahus, Jarūtha; Pūru `פּוּרוּ`, Iḷā `אִילָה`, Puraṃdhi `פּוּרַמְדְהִי`, Āyu `אָיוּ` are kept in the files only (their regexes would catch *purú* "much", *íḷā* "refreshment", *puraṃdhí* "plenitude", *āyú* "living").
- **Ruling (the coordinator, after the part 1 review):** *śū́ra* keeps `גיבור`, shared with *vīrá* – the precedent of RV 1.32.12c (the dossier, aligned by script) and the near-synonyms kept in §11.8; *nár* `גבר` stays apart. Review of part 1: 9 lines fixed (one Hebrew for two lemmas ×4, mood / meaning ×3, vocalization ×2).
- Tool fixes (2026-11-09): a name in -י now matches its plural -ים (`אגני` → `אגנים`); the forms of בִּקֵּשׁ (`מבקשת` …) are exempt from the `קשת` gate (`EXEMPT_WORDS`).

### 11.11 RV 7.10–7.19 (Book 7, translator 2 = part 2; merged 2026-11-09)
- **Binding for Book 7:** the part's Decisions and Proposals (`7-ריגוודה-ספר-ז/project.md`, part 2), with its ~35 names (7.18's tribes and kings, 7.19's adversaries and protégés) as written in its files (`אַנוּ` the Anus always vocalized: "we"). Confirmed from part 1: *yúvan* `צעיר`, *stóma* `שבח`, *r̥tvíj* `כוהן־העונה`, *ukthá* `אמירה`, *ūtí* `סיוע`.
- New (selection): √*rakṣ* `גונן על` (√*pā* keeps `שמר`; RV 10.14's `שומרים` a recorded split); √*vī* `רדף אחר` (part 1's 7.1.18c `ביקש` open for the harmonization); *havyavā́h* `מוביל־התקרובות`; *uśíj* `החפצים`; *mánman* `הרהור`; *ū́rj* `שובע`; *yáśas* `כבוד`; *śrī́* `תפארת`; *sudína* `ימים בהירים`; *amítra* `שאינם בני־רעות` (*śátru* `אויב`); *śaraṇá* `מקלט` (*śárman* `מחסה`); *vádhrivāc* `מסורסי־הדיבור`.
- **Rulings after the part 2 review** (7 lines fixed): *āśú* `מהיר`, *ajirá* `זריז` (7.11.2a changed); 7.18.4b keeps the 3rd person (*sasr̥je*). Left for the harmonization: "distribute" (√*day*, *ví* √*dhā*, *ví* √*bhaj* `חילק`).
- Tool fixes (2026-11-09): every form of בִּקֵּשׁ is exempt from the `קשת` gate (`EXEMPT_RX`); the `טוב` licence takes *su-* before a vowel (*svadhvará*); `tr`/`data` accept a bare stanza number.

### 11.12 RV 7.20–7.31 (Book 7, translator 3 = part 3; merged 2026-11-09)
- **Binding for Book 7:** the part's Decisions and Proposals (`7-ריגוודה-ספר-ז/project.md`, part 3). Indra's epithets: *śatákratu* `בעל־מאה־הרצונות`, *śakrá* `יכול` (√*śak* `יכל`), *ádrivant* `בעל־האבן`, *suśiprá* `יפה־השפתיים`, *svadhā́vant* `בעל־הכוח־העצמי`, *vr̥trahán* `הורג־וְרִטְרָה`; *ójas* `חוסן`, *táviṣī* `תוקף`; *samád* `התגוששות`, *yúdh* `מלחמה`, *pŕ̥tanā* `קרב`, *samaryá* `מערכה`; √*su* `סחט`, *sávana* `סחיטה`, *ándhas* `עסיס`, *índu* `טיפה`; *turá* `נמרץ` (7.2.11b changed); *árvan* `סוס דוהר` (*átya* `סוס־מרוץ`); *manīṣín* `בעל־התבונה` (*vedhás* `נבון`); √*daśasy* `חנן`; √*han* `הרג`, but `ריסק` with forts or a weapon as object.
- For the harmonization: √*san* / √*van* both `זכה`; *yúdh* `בקרב` in 7.18.7d; √*daśasy* `העניק` in 7.5.7d; *tū́ya* `מהר` beside *āśú* `מהיר`.
- Tool fix: the Bharata regex no longer matches the verb *bharate*.
- Review of part 3 (15 lines fixed). **For Book 7's final consistency pass:** *turá* `נמרץ` vs part 1's *yahvá* `נמרץ`; *vrajá* `מכלאה` vs part 1's *pā́thas* `המכלאה` (move *pā́thas*); *sudā́nu* / *sudátra* `טוב־המתנות`; *abhí √bhū* `היה עליון` vs *paramá* `עליון`; across the book *vŕ̥ṣan* / *vr̥ṣabhá* `פר`, *bhū́ri* / *purú* `רב`, *jána* / *carṣaṇí* `עמים`; with RV 10: √*kr̥p* / √*nāth*, *sūktá* / *mántra*, *jaraṇā́* / *jarás*.
- **The Old Avestan cognates (Round 7 run 2, `../האווסטה/renderings.md` §12; the cousin-language rule, guidelines §6.7: one Hebrew per cognate pair).** Follow in Book 7 from part 5 on, where Book 7 has not fixed another word: *druh* `שֶׁקֶר`; *arámati* `מְסִירוּת`; *sarvátāt* `שְׁלֵמוּת`; *mīḍhá* `שָׂכָר`; *miyédha* `סעודת הזבח`; *gnā́* `אִשָּׁה`; *íḍā* (common noun) `רוויה`; *yajatá* `הראוי לזבח`; *amr̥tatvá* `אלמוות`, *amŕ̥ta* `בן־אלמוות`, *námas* `קידה`, *ŕ̥ṣi* `חוזה`, *śraddhā́* `אמונה` (already one). **Kept as Book 7 fixed them** (splits for the lead: the report's "Cross-corpus splits"): *krátu* `רצון` (Av. `תבונה`, which is Vedic *manīṣā́*'s), *mántra* `מימרה` (Av. `מנתרה`), *hótar* `כוהן־הקריאה` (Av. `מנסך`; the Vedic precedent of AB), *ukthá* `אמירה` (Av. `מלה`), *vīrá* `גיבור` (Av. `אנשי חיל`), *gír* `שיר` (Av. `שירה`), *kaví* `משורר` (Av. `קוי`), *uśíj* `החפצים`, *vr̥trahán* `הורג־וְרִטְרָה` (Av. `הורג החוסם`).

### 11.13 RV 7.32–7.37 (Book 7, translator 4 = part 4; merged 2026-11-09)
- **Binding for Book 7:** the part's Decisions and Proposals (`7-ריגוודה-ספר-ז/project.md`, part 4; ~150 new words). **7.35's *śám* frame:** `לאושר יהיה לנו X` (the copula after `לאושר`, then `לנו`); no verb: `לאושר לנו X`; a second *śám*: `ולאושר`; another verb: `לאושר תנשב עלינו …`; *śambhú* `מביא־האושר`; *śáṃ yóḥ* `לאושר ולרווחה`. *vásiṣṭhāḥ* `בני וַסִישְׁטְהָה`; *apsarás* `אַפְּסַרַס`; Māna `מָאנָה` (always vocalized); *gnā́* `אִשָּׁה` (the Avestan cognate rule); *pā́thas* `נווה` (7.4.9c, 7.5.7b changed by the coordinator: *vrajá* keeps `מכלאה`); *máyas* `הנאה`; *nírr̥ti* `אֲבַדּוֹן` (the RV 10.10.11b precedent; tagged Job 28:22; open for the user).
- For the final consistency pass: √*nud* / √*cud*; √*rāj* / √*kṣā* (`מלך`); *dyukṣá* (`שמימית` 7.31.2b / `שוכן־השמים`); *suvitá* / *yós* (`רווחה`); *puraetár* (AB `מנהיג`) / *yantár*; *gábhasti* / *hásta* (`יד`); *nadī́* / *síndhu* (`נהר`); *sūnŕ̥tā* (KU `נועם דיבור` / `נדיבות`).
- Tool fix: the `טוב` licence covers *vásyas*.
- Review of part 4 (9 lines; the helper-script grammar checked pair by pair, all correct). *jánman* `לידה` (KU, AB; 7.33.10c changed). For the final pass: 7.10.2c *jánman* `התולדות`; *perú* / *pā́rya* `המעביר`; *dūrá* `מרחוק` / *āré* `רחוק`; *arbhaká* `הקטנטנים` (AB `קטנים` = *kánīyas*); √*ās* / √*sad* `ישב`.

### 11.14 RV 7.38–7.55 (Book 7, translator 5 = part 5; merged 2026-11-09)
- **Binding for Book 7:** the part's Decisions and Proposals (`7-ריגוודה-ספר-ז/project.md`, part 5; ~150 new words). √*sū* "impel" `האיץ`, *savá* `האצה` (√*jū* `המריץ`, √*cyu* `הניע`); *amáti* "form" `מראה` (*amáti* "poverty" `דלות`); *bhága* (common noun) `חלק`, √*bhaj* `חילק`, *bhágavant* `בעל־חלק`; √*yā* 2 "beg" `התחנן` (7.39.2b `ממהרים (?)` a recorded split); *didyút* `רומח`, *r̥ṣṭí* `כידון`; √*car* `נדד`; √*brū* `אמר`; the 7.50 refrain `אַל ימצא אותי הזוחל בפגע של הרגל`; 7.55 `הֵרָדֵם היטב!`; *anamīvá* `חסר־מחלה` (*ámīvā* `מחלה`).
- For the final pass: √*sū* / √*jū*; √*ās* / √*sad* `ישב`; √*sru* / √*kṣar* `זרם`; *jñātí* / *bándhu* `קרוב`; *śáṃtama* `המאושר ביותר` (RV 10 `נעים`).
- Tool fixes: the Bharata regex skips the imperative *bharata*; the name Rohita applies to AB only ("(AB)" rows).
- Review of part 5 (12 lines). **Tool fix (Book 7 only):** a licence of 1–3 letters must start a word (the *vam* of *tvám*, the *nr* of *satyānr̥té* no longer license), and the Avestan *gaiia* licences no longer apply to Vedic *gáya* "household"; the stricter check found 7.3.1b (*yájiṣṭha* `הזובח ביותר`, as 7.15), and added licences for *viśvā́yu*, *bhójana* (`מחיה`, the book's word) and *svapivāta*. For the final pass: *rohít* `אדום` / RV 10.15 *aruṇá* `האדומות`; pári √*vr̥j* `עקף` / *paryetár* `עוקף`; *jániman* `תולדות` / *tánaya* `תולדה`.

### 11.15 RV 7.56–7.63 (Book 7, translator 6 = part 6; merged 2026-11-09)
- **Binding for Book 7:** the part's Decisions and Proposals (`7-ריגוודה-ספר-ז/project.md`, part 6; ~170 words – the Maruts' ornaments and noise, the Ādityas' watching). E.g. *márya* `בחור`, *añjí* `קישוט`, *śúbh* `נוי`, *khādí* `צמיד`, √*cit* `הבחין` (*cetár* `מבחין`), *sumná* `חסד`, *dvéṣas* `שנאה`, *ánāgas* `חסר־אשמה`, *r̥jú* / *vr̥jiná* `ישר` / `עקום`, *spáś* `מרגל`, *tryàmbaka* `טְרְיַמְבַּקָה`, *drúh* `שקר` (the Avestan cognate rule). The part was finished on disk when the 5-hour limit stopped it (2026-11-09 03:10 UTC); its section was complete.
- Review of part 6 (9 lines; 7 intros aligned with their lines): √*nī* `הנהיג` (part 3; √*vah* `הוביל`) – the part's Proposals row "√*nī* `הוביל`" is superseded. For the final pass also: *árṇas* / *ūrmí* `גל`; √*r̥* / √*cyu* `הניע`; *janúṣ* / *jánman* `לידה`; *śubhrá* / √*dyut* `מבריק`.
- For the final pass: *drúh* `שקר` vs 7.16.8c `התרמית`; *sarvátāti* `שלמות` vs 7.18.19b `כליל`; *sámr̥ti* `התנגשות` (1.32.6c) / `הסתערות`; *cárman* / *tvác* `עור`; *śatín* / *śatasvín*; √*muc* `שחרר` / *práti* √*muc* `עטה`.

### 11.16 RV 7.64–7.74 (Book 7, translator 7 = part 7; merged 2026-11-09)
- **Binding for Book 7:** the part's Decisions and Proposals (`7-ריגוודה-ספר-ז/project.md`, part 7). The Aśvins: *mā́dhvī* `בעל־הדבש`, *dasrá* `עושה־הפלאות`, *vartís* `סבב`, *vartaní* `מסלול`, *omán* `סעד`, *chardís* `סכך`, *usrá* `ורוד`, *vadhū́* `כַּלָּה`; their protégés Atri `אַטְרִי`, Cyavāna `צְ'יַוָאנָה`, Bhujyu `בְּהוּגְ'יוּ`, Pedu `פֵּדוּ`, Jāhuṣa `גָ'אהוּשָׁה`, Sūryā `סוּרְיָא`, Śayu `שַׁיְיוּ` (the double yod: `שיו` is the `שֶׂה` gate). *nirṇíj* `מלבוש`, *gárta* `כס`, *sétu* `סכר`, *íḷā* `רוויה` (Avestan cognate); √*gr̥* "wake" intr. `ניעור`, tr. `העיר` (*járatam* 7.67.10c = 7.69.8c `העירו` after Oldenberg and Jamison, against Zurich's √*jr̥̄*: open); *śíras* `ראש`, *mūrdhán* `פסגה`; *ghraṃsá* `חום` (*tápas* `להט`); *śáru* `שֶׁלַח`; *ánirā* `כפן`; *vásiṣṭha* 7.70.6c, 7.73.3d the name (open).
- Review of part 7 (12 lines; 3 intros, 6 headers aligned). For the final pass: *vára* `מבחר` / `משאלה` (7.54.3c, 7.59.2d, KU); 7.1.23b `בן־תמותה` (hyphen); *sámbhr̥ta* `מצוידים` / MBh *yuj*.
- Tool fix (by the translator, accepted): `_find_word` takes the -י → -ים plural, as `_heb_has` does.

### 11.17 Consistency pass, RV 7.1–7.74 (merged 2026-11-09; table in `7-ריגוודה-ספר-ז/project.md`)
52 lines in 34 hymns aligned. **Binding from now on:** *drúh* `שקר`, *sarvátāti* `שלמות`, *íḷā* (common noun) `רוויה` (the Avestan cognate rule); *yahvá* / *yahvī́* `תוסס` (*turá* `נמרץ`); *sudā́nu* `טוב־המתן` (*sudátra* `טוב־המתנות`); *jániman* `דורות` (*tánaya* `תולדה`, *jánman* `לידה`); √*cud* `דרבן` (√*nud* `דחף`); √*kṣar* `ניגר` (√*sru* `זרם`); *árṇas* `משבר` (*ūrmí* `גל`); *śubhrá* `נאה` (√*dyut* `הבריק`); *suvitá* `הליכה טובה` (*yós* `רווחה`); *abhí* √*bhū* / √*as* `התעלה על` (*paramá* `עליון`); *vára* `מבחר`; *ártha* `יעד`; *yáti* / *yantár* `מרסן`; *sahasrín* `בעל־אלף`; √*cyu* `הסיע` from part 8 on (RV 10.17.3a; √*r̥* `הניע`). **Kept** (every free Hebrew collides): *janúṣ* / *jánman* `לידה`; √*ās* / √*sad* `ישב`; √*san* / √*van* `זכה`; √*bhaj* / √*day* / *ví* √*dhā* `חילק`; *vŕ̥ṣan* / *vr̥ṣabhá* `פר`; *bhū́ri* / *purú* `רב`; *gábhasti* / *hásta* `יד`; *nadī́* / *síndhu* `נהר`; √*rāj* / √*kṣā* `מלך`; *jána* `עם` / `אנשים` by sense (§5.1). Cross-corpus splits for the lead: the report.

### 11.18 RV 7.75–7.88 (Book 7, translator 8 = part 8; merged 2026-11-09)
- **Binding for Book 7:** the part's Decisions and Proposals (`7-ריגוודה-ספר-ז/project.md`, part 8). Uṣas the goddess `שַׁחַר` without the article, feminine verbs (pl. "dawns" `השחרים`). **The Varuṇa vocabulary (7.86–88; for 7.89 on):** *ā́gas* `אשמה`, *ánāgas* `חסר־אשמה`; *énas* `עוון`, *anenás* `חף־מעוון`; √*muc* `שחרר`; √*mr̥ḍ* `רחם`, *mr̥ḷīká* `רחמים`; √*hr̥̄* "be angry" `זעף`, *héḷas* `רוגז`; *dāsá* "slave" `עבד` (open); *súrā* `שֵׁכָר` (always vocalized; `שָׂכָר` is *mīḍhá*'s); *drugdhá* `שקר`. No word of the root חטא, nor `פשע`, `סליחה`, `וידוי`, `חרון` in Book 7's lines (the translator's proposal to reserve them is for the lead: MBh 3.185 and AB 7 use `חטא` for *pāpá* / *pāpmán*).
- For the final pass: √*bhuj* `ניזון` / `נשלם`; *úpara* `מאוחר` / `תחתון`; *bhū́man* `אזור` / 7.34.7b `אדמה`; *ūrvá* / *vrajá* `מכלאה`.
- Tool fixes: `לשאול` "to ask" is exempt from the `שאול` gate; the `טוב` licence covers *saúbhaga*, *svápas*, *ántivāma*.

### 11.19 RV 7.89–7.97 (Book 7, translator 9 = part 9; merged 2026-11-09)
- **Binding for Book 7:** the part's Decisions and Proposals (`7-ריגוודה-ספר-ז/project.md`, part 9). 7.89: *mr̥nmáya gr̥há* `בית החומר` (Job 4:19 tagged; open), F7 first copies, *dīnátā* `חולשה`, *tŕ̥ṣṇā* `צמא`, *abhidrohá* `שקר` (the √*druh* family; open); *vāyú* `רוּחַ` without the article (masc.), *indra-vāyú* `אִינְדְּרָה ורוח`, *niyút* `צמד`, *śucipā́* `שותה־הצח`; *indrāgní* `אִינְדְּרָה ואַגְנִי`; *prámati* `השגחה`; √*śrath* `התיר`; *stána* `שַׁד`; *yóni* `קן` in 7.97 (superseded: 7.97.4a is `רחם` since Round 8 run 3's consistency pass, as the rest of the corpus; `קן` stays *vásman*'s, RV 2.31.1c, and RV 10.34.11b's *yóni* by sense – §11.28); names Dhiṣaṇā `דְּהִישַׁנָה`, Jamadagni `גַ'מַדַגְנִי`, *nā́huṣa* `בן־נַהוּשׁ`. First copies for part 10: 7.97.10 = 7.98.7.
- Review of part 9 (18 lines; 7.89.5b √*car* + object `נהג ב־`, not "walk in" – Jer 23:14). For the last consistency pass: *prámati* `השגחה` / 7.29.4d `דאגתנו`; 7.48.3d `בתחרות ()` (empty brackets); *saparyú* `משרתים` (7.2.4a) / `המכבדים` (7.94.10c).
- Tool fix: the Sarasvatī regex no longer matches *sárasvataḥ* (Sarasvant's genitive).

### 11.20 Consistency pass 2, RV 7.75–7.97 (merged 2026-11-09; table in `7-ריגוודה-ספר-ז/project.md`)
23 lines in 15 hymns aligned. **Binding from now on:** *prámati* `דאגה` (*ádhyakṣa* `המשגיח`); *mithatí* `מצה` (*spŕ̥dh* `תחרות`); *saparyú* `משרת` (√*sap* `שירת`; √*vidh* `כיבד`); *purā́* `לפנים`; *sadhástha* `משכן`; √*kṣi* `שכן`; *áriṣṭa* `שלא ניזוק`; √*prath* tr. `הפיץ`; √*tan* `פרש`; √*han* `הרג`; √*īr* `הניע`; *sumedhás* `טוב־הדעת`; *ā́deva* `דבק־האֵלִים`. Kept: √*sr̥* / √*sru* `זרם` (1.32.12d); √*yā* 2 `התחנן` / `ביקש` (for the lead). Open for part 10: *kīrí* (7.97.10 = 7.98.7), *dakṣā́yya*.

### 11.21 The Kaṭha Upaniṣad, adhyāya 2 = KU2, vallīs 4–6 (Round 7 run 3, translator 1; merged 2026-11-09)
- **Kept from KU1 (one Hebrew inside one text):** *ātmán* `נפש`, *bráhman* `בְּרַהְמַן` (*brahmaloka* `עולם בְּרַהְמַן`), *mr̥tyú* `מָוֶת` (a name; *vimr̥tyu* `נטול־מָוֶת`), *dhīra* `חכם`, *amr̥tatva* `אלמוות`, *dhruva* `יציב`, *guhā* `הסתר`, *puruṣa* `אָדָם`, *manas* `מחשבה`, *buddhi* `שכל`, *indriya* `חוש`, *avyakta* `הבלתי־גלוי`, *yoga* `רתימה`, *vidyā* `ידיעה` (also *jñāna*, as KU1), *śarīra* `גוויה`, *agni* `האש`, but `אַגְנִי` where the text speaks of the god (4.8b, a quotation of RV 3.29.2; 6.3a, in a list of gods: §3); 6.7–6.8 = KU1 3.10–3.11 word for word; 4.4b = KU1 2.22b.
- **The refrain** *etad vai tat* `זהו, באמת, הדבר ההוא.` (identical in every occurrence).
- **New:** *svayaṃbhū* `הקיים־מעצמו`; *kha* `פתח`; *parāñc* / *pratyañc* `החוצה` / `פנימה`; *antarātman* `הנפש־שבפנים`; *pāśa* `חבל` (`חבל מָוֶת`); *araṇi* `מקל האש`; *aṅguṣṭhamātra* `בגודל אגודל`; *muni* `המתבודד` (open); *pur* `עיר`, *dvār* `שער`; *haṃsa* `ברבור`; *vyoman* `מרום` (`רקיע` reserved); *apāna* `הנשימה־הנכנסת`; *sukha* `נחת` (`אושר` stays *śám*'s); *śānti* `שקט`; harmonized with KU1 in the revision: *sanātana* `הנצחי`, *duḥkha* `סבל`, *vaśin* `המושל`, *jantu* `היצור`, pra-√*vr̥h* `הפריד`, *pūrvam* `קודם`, √*iṣ* `רצה`, pra-√*arth* `ביקש`; KU1 3.14a *ni-√budh* `למד` (as 1.14a); *aśvattha* `עץ האַשְׁוַתְּהָה` (transcribed: not `תאנה`, Gen 3:7); *sarga* `שנוצרו` (ברא is reserved); *nāḍī* `עורק`; *granthi* `קשר`; *virajas* `נקי מאבק` (the Virāj name regex of §3.1 now excludes *virajo*); the full list in `8-קטהה-אופנישד/annotated-KU2.rtl.md`.
- **Open for the review:** √*śri* `נשען` (5.8c, 6.1c) / `שוכן` (6.14a); *amr̥ta* adj. `בן־אלמוות` written plene unvocalized (the table has it vocalized); the cruxes 4.6a, 5.1b, 5.2b, 6.4, 6.5b, 6.13a (noted in the file).

### 11.22 2026-11-13 harmonization (the Round 7 finalization; the lead's table A, `../harmonization--2026-11-13.md`)
The cousin-language rule of 2026-11-02 (one Hebrew per Sanskrit / Avestan cognate pair) and one Hebrew per source word
inside the corpus; the generated files rebuilt. **Settled pairs** (also `../האווסטה/renderings.md` §12):
- *mántra* = Av. *mąϑra* `מַנְתְּרָה` (was `מימרה` in Book 7, `המזמורים` in RV 10.14.4c): RV7.7 6b, RV7.32 13a (and its
  section heading), RV7.76 4d (*satyámantra* `שמַּנְתְּרָתָם אמת`), RV10.14 4c; the intros of 7.7 and 7.76. The verbs
  *ā́-mantraya-* / *upa-mantraya-* (AB 7) are another word ("address, invite") and keep `קרא` / `מזמין`.
- *ukthá* = Av. *uxδa* `אֲמִירָה`: RV10.72 1c (was `שירי־השבח`; the same sense, the hotar's recitation); the Gāthās and
  YH followed (20 lines, there). Note: Book 7's *ucátha* (7.18.5c) also has `אמירה` – a split inside Book 7, for the lead.
- *gír* = Av. *garah* `שִׁיר`: the Gāthās and YH followed (6 lines and F7 `בית השיר`, there); no Vedic line changed.
- Av. *daēnā* `הַשְׁקָפָה` (§5.3): VD2 1, 2, 3, 4, 42 (was `דָּת`), the section heading, the notes (2.1 now says that in
  Young Avestan the word means "religion", and that `דָּת` is kept for *dāta*, the source of the Hebrew loan), the intro.
- *purā́* `לְפָנִים`: KU1 1.21a (was `מקדם`). *purājā́* (Book 7 `הנולדים מקדם`) is another lemma and keeps it (`הנולדים
  לפנים` is *pūrvajá*'s).
- Not applied: *vīrá* = Av. *vīra* `גִּבּוֹר` – in the Gāthās `גיבור` is already *taxma*'s (Y 43.4a); left for the lead.

**Inside the corpus: the earlier projects against Book 7** (table A row 7; the same lemma in the same sense takes Book 7's
Hebrew):
- *havyá* `תִּקְרֹבֶת` (*havís* keeps `מנחה`): RV10.14 15b, RV10.15 4b, 12b, RV10.16 9d, 11c (was `מנחה`).
- √*tr̥̄* "overcome" `עבר (על)` and *sámr̥ti* `הסתערות`: RV1.32 6c (was `גבר על התנגשות`; not a dossier pāda); the notes
  of 7.21.9c, 7.56.22a, 7.60.10a (`התנגש` is *sám* √*r̥*'s, 7.25.1b).
- *rakṣitár* (√*rakṣ* `גונן`) `מגונן`: RV10.14 11a (was `השומרים`; `שמר` is √*pā*'s).
- *puraetár* `ההולך־בראש`: AB7 18.6a (was `מנהיג`, which is √*nī*'s: *netrī́* `מנהיגה`).
- *śáṃtama* `המאושר ביותר`: RV10.15 4c (was `הנעים ביותר`; `נעים` is the Kaṭha's *préyas*).
- *anamīvá* `חסר־מחלה`: RV10.14 11d (a noun: `חוסר־מחלה`), RV10.17 8d, RV10.18 7c (was `בלי־חולי`).
- Kept (another lemma or sense, or already one Hebrew): √*sr̥* / √*sru* `זרם` (1.32.12d, 14c as Book 7); *arbhaká*
  `הקטנטנים` / AB *kánīyas* `קטנים` (two lemmas); *rohít* / *aruṇá* `אדום` in both books; *sujániman* `בעל הלידות
  הטובות` (RV 10.18.6c = 7.62.4b) / *jániman* `דורות`; *jaraṇā́* / *jarás* `זקנה` in both books; √*kr̥p* / √*nāth*
  `התחנן` in both books; *sūktá* `מזמור` (AB 7.16.9e as Book 7) – *mántra* is now `מנתרה`; *sámbhr̥ta* `מצוידים` (7.73.4b)
  / RV 10.90.8b `נאספה` (another sense: "gathered") / MBh *yukta* `מצויד` (another lemma – a collision for the lead).
- **The Rigveda reserves** the root חטא, `פשע`, `סליחה`, `וידוי`, `חרון` (§7.4; the gate `RV_RESERVED`, selftest §10).

### 11.23 RV 2.1–2.10 (Book 2, translator 1 = part 1; merged 2026-11-14)
- **Binding for Books 2 and 7 from now on:** every row of the part's Decisions and Proposals (`9-ריגוודה-ספר-ב/project.md`, part 1). The priests as one family: *néṣṭar* `כוהן־ההנהגה`, *praśāstár* `כוהן־ההדרכה`, *agnídh* `מצית־אַגְנִי`, the neuter offices `כהונת־` + the same noun (*hotrá* `כהונת־הקריאה`; *hótrā* keeps `נסך`: a recorded split). The 2.1 frame `אתה, אַגְנִי, X`. √*añj* `קישט` (never `משח`); *védi* `מזבח` (gate-licensed). Names in the files only: Aṃśa `אַמְשָׁה`, Atri `אַטְרִי`, Pṛśni `פְּרִשְׁנִי`, the Bhṛgus `בני בְּרִגוּ`, Āyu `אָיוּ` (*āyú* adj. `נע`), Puraṃdhi `פּוּרַמְדְהִי`, Iḷā `אִילָה`. *svadhā́* outside the funeral hymns `כוח עצמי` (as RV 10.129); *anuṣvadhám* `לפי הכוח העצמי`; *svā́hākr̥ta* `שנעשה בסְוָאהָא`. F9 confirmed in real lines; no pre-set row revised.

### 11.24 RV 2.11–2.16 (Book 2, translator 2 = part 2; merged 2026-11-14)
- **Binding:** the part's Decisions and Proposals (`9-ריגוודה-ספר-ב/project.md`, part 2). **The Indra closing stanza** (first copy 2.11.21abc; 2.15–2.20 copy it): `עתה היא, את מבחרך, אל המהלל` / `תחלוב נא, אִינְדְּרָה, שכר־הכוהנים, בעלת־השפע;` / `השתדל למען המשבחים; אל יחלוף על פנינו בְּהַגָה!` (*bhága* read as the god). *sá asi ukthyàḥ* `אתה הוא הראוי־לאמירה` (2.13). F10, F11 confirmed. Names in the files: Vala `וַלָה`, Trita `טְרִיטָה`. The folded name regexes of Bhāratī (*bhárati* "bears") and Yamī (*yāmi* "I go") cannot tell the verbs apart: `[היתר שם: …]` at those lines.
- For the consistency pass: *viśvárūpa* `בעל כל הצורות` / *viśvápsnya* `בעל־כל־הצורות`; *mandín* / *mádya* `המבסם`.

### 11.25 RV 2.17–2.24 (Book 2, translator 3 = part 3; merged 2026-11-14)
- **Binding:** the part's Decisions and Proposals (`9-ריגוודה-ספר-ב/project.md`, part 3). The 2.22 refrain `הוא התלווה אליו, הָאֵל אֶל הָאֵל, אֶל אִינְדְּרָה האמיתי –` / `הטיפה האמיתית.`; the Brahmaṇaspati closing (first copy 2.23.19abc = 2.24.16abc; 19c = 2.35.15c). Zurich writes *bráhmaṇas páti* as two words: the §3.1 regex does not fire on Book 2, the name is written `בְּרַהְמַנַסְפַּתִי` by hand (RV 10.72 precedent), alternating with `בְּרִהַסְפַּתִי` as the hymns do. Enemy words from Book 7; new: *pariráp* `מלעיז`, *dvayāvín* `כפול־הלשון`, *dhvarás* `מכשילה`, *hváras* `מלכודת`, *duchúnā* `פורענות`, *pīyú* `מלעיג`; *r̥ṇacít* `נוקם־החוב`; *gotrá* `רפת`; *yugá* `עול`; *sā́man* `נעימה`; *paribhū́* `סובב`.
- For the consistency pass: *bhāgá* `נתח` (2.17.7d) / `חלק`; *ā́deva* `חסר־האלים` (2.22.4f) / `דבק־האלים` (part 1).

### 11.26 RV 2.25–2.33 (Book 2, translator 4 = part 4; merged 2026-11-14)
- **Binding:** the part's Decisions and Proposals (`9-ריגוודה-ספר-ב/project.md`, part 4). The 2.25 refrain `כל מי שבְּרַהְמַנַסְפַּתִי עושה (אותו) לשותף־הרתימה שלו.`; the closing 2.27.17abc = 2.28.11abc = 2.29.7abc; 2.32.6d (= 2.41.17d) `צאצאים, אֵלָה, הקצי לנו!`. *raśanā́* `רסן` (RV 10.18.14d; *pā́śa* `חבל`, *dā́man* `רצועה`); *abhí* √*kṣam* `היה מתון`; Rudra: `הרופא שברופאים`, √*krudh* `הקציף`, *hetí* `קליע`, *áva* √*tan* `הרפה`; Indrāṇī `אשת אִינְדְּרָה`.
- For the consistency pass: √*ci* 2 `תבע` / Book 7 `מענישים`; √*śās* `ייסר` / `כוון`; √*vyadh* `נקב` / `שהושלך`; *khā́* `מקור` / *khá* `פתח`; *vásman* / *yóni* `קן`.
- Scratch-generator trap (translators 2, 4): a grammar note with `("…")` inside a פירוק segment is read by `lexmap` as the Hebrew – write such notes with `:` and commas.

### 11.27 RV 2.34–2.43 (Book 2, translator 5 = part 5; merged 2026-11-14)
- **Binding:** the part's Decisions and Proposals (`9-ריגוודה-ספר-ב/project.md`, part 5). The season-cups 2.36–37: the offices in the ablative (`מכהונת־הקריאה` …; new `מכהונת־מצית־אַגְנִי`, the neuter `מכהונת־הנוסח`), the refrain `… שתה עם העונות!`; the superlative of a class `האם שבאמהות, הנהר שבנהרות, האֵלָה שבאֵלוֹת` (2.41.16, as 2.33's `הרופא שברופאים`); *śakuní* `צִפּוֹר`, *śakúnti* `צִפּוֹרִית`, *sumaṅgála* `טוב־הבשורה`, *udgātár* `כוהן־הזמרה`. The §3.1 Apāṃ Napāt regex now takes the sandhi form *nápād* (` apam napa[td]`).

### 11.28 2026-11-15 harmonization (after Round 8; batch C, `../reports/round-8/harmonization-batch-C.md`)
**2026-11-15 harmonization (after Round 8):** the Book 7 items found by Book 2's consistency pass, decided by lemma and
sense (one Hebrew per lemma; the corpus majority of the lemma); the generated files rebuilt. **Changed lines:**
- √*vakṣ* `פרח` (√*puṣ* keeps `שגשג`): RV7.8 2d `בצמחים פרח` (+ note); and *puṣpín* `מלבלב` (RV 2.13.7a): AB7 15.2d
  `מלבלבות שתי שוקי הנודד` (was `פורחות`, now √*vakṣ*'s; + note).
- √*jinv* `קידם` (`עורר` is √*budh* caus.'s): RV7.104 6d `קדמו` (+ note). The compound *parjányajinvita* (RV7.103 1c
  `שעורר פַּרְגַ'נְיָה`, also in project 6) is kept: another lemma, and the frogs wake at the rain.
- *yuvatí* `צעירה` (`נערה` is *yóṣā*'s, `עלמה` *kanyā̀*'s): RV7.1 6a `הצעירה` (+ note), RV10.18 10c `צעירה רכה כצמר`.
- √*śū* `תפח`: RV7.74 6c `תפחו` (+ note).
- √*guh* `החביא`: RV7.104 17b `בהחביאה`. The Kaṭha's *gūḍha* / *guhya* `הנסתר` (beside *gúhā* `סתר`) kept by sense.
- √*str̥* `שיטח` (`פיזר` is √*vap*'s; √*str̥̄* `הציע`): RV7.18 11b (+ note).
- *haṃsá* `אווז` (the Rigveda; `ברבור` is Greek κύκνος's): KU2 5.2a `האווז` (the verse is RV 4.40.5; + note).
- §11.19's *yóni* `קן` marked superseded (above).
**Kept:** *ucátha* / *ukthá* both `אמירה` (two nouns of √*vac* in one sense; the Avestan pair is *ukthá*'s only);
*majmán* `עוצמה` beside *śávas* `עָצְמָה` (every free word of strength is another lemma's: *ójas* `חוסן`, *sáhas* `עוז`,
*tavasyà* `עוצם`, *mahimán* `גדולה`, *máhas* `רוממות`, *vīryà* `גבורה`, *dyumná* `הדר`) – reasons in the batch report.

### 11.29 RV 3.1–3.7 (Book 3, translator 1 = part 1; merged 2026-11-15)
- F14 revised (b `תמיד־ביותר, לקורא (לך), הבא להצלחה`, c `יהי לנו בן, תולדה, מגופנו`; §5.7, §8); every copy follows.
- *vánaspáti* `אדון־היער` (Books 2, 7); Tanūnapāt `נכד־גופו` (translated, as Apāṃ Napāt `נכד המים`); the Āprī lines
  shared with 7.2 / 2.3 copied character for character; *íḍ* / *íḷā* `רוויה`, the goddess `אִילָה` (3.4.8b).
- Names written by hand (no row): the Bhṛgus `בני בְּרִגוּ`, *viśvā́mitrāḥ* `בני וִישְׁוָמִיטְרָה`; *dhiṣáṇā* `דְּהִישַׁנָה`.
- √*daśasy* `חנן` (3.7.10d: no "forgive"); *énas* `עוון`.
- Splits left for the round's harmonization (kept by sense): *jániman* "birth" `לידה` / Book 7 "generations" `דורות`;
  √*vañc* `התפתל` / Book 7 `סטה`; *yogyā́* `רתמה` / Book 7 `מפעל`; *ágra* "tip" `קצה` (adverb *ágre* `בתחילה`).

### 11.30 RV 3.8–3.17 (Book 3, translator 2 = part 2; merged 2026-11-15)
- 3.8 (the post): *sváru* `יתד־הזבח` (Book 7), √*añj* `קישט` (never `משח`), √*śri* `השעין` / `הִשָּׁעֵן`, *caṣā́la*
  `טבעת־הראש`, *haṃsá* `אווז`; *yū́pa* is not in the hymn (`עמוד הזבח` in the title and notes only).
- *mathitá* `שנחבט` (√*manth* `חבט`, §5.7; "stolen" in the note); *ásredhant* `בלי כשל`, *devayā́* `המתחנן לאלים`,
  *vyùṣṭi* `בהפציע`, *śárman* pl. `מחסות`.
- Tool: `שמחי`, `שבחי` exempted from the חַי gate (false hits). Left for the harmonization: *sunīthá* and *supráṇīti*
  both `טוב־ההנהגה` (2.8.2a).

### 11.31 RV 3.18–3.29 (Book 3, translator 3 = part 3; merged 2026-12-18)
- √*manth* `חבץ` everywhere (3.9.5d, 3.23, 3.29; the coordinator's ruling: "churn", not `חבט` "beat"); *araṇí*
  `עצי־השפשוף` (Book 7; KU2 4.8a `מקלות האש` left for the harmonization); Narāśaṃsa `קילוס־הגברים` (Books 7, 2);
  *iḷā́yās padé* `בעקבות הָרְוָיָה`; *āsurá* (3.29.11a) `עובר האַסוּרָה`.
- 3.27.13b *tirás* `דרך` (Book 7). Left for the harmonization: 3.22.1c *sápti* `רתום` against Books 7 / 2 `סוס־מרוץ`.
- Tool: `build`'s closing verify and the corpus-wide search skip units whose git-ignored base is missing (TITUS
  unreachable on a fresh VM); `selftest` still needs the ŚB base (its two ŚB test lines).

### 11.32 RV 3.30–3.33 (Book 3, translator 4 = part 4; merged 2026-12-18)
- F13 confirmed as pre-set (§8); *śuná* `מזל` (Grassmann "Gedeihen, Glück"), *śū́na* "lack" `חוסר` (3.33.13d; Zurich
  files both under *śuná*); *subhága* `טוב־המזל` keeps its root (a second lemma on מזל, left for the harmonization).
- *índrasya kárma súkr̥tā purū́ṇi* `מעשי אינדרה – עשויים היטב, רבים.` (3.30.13d, 3.32.8a; 3.34.6b follows); 3.30.20 is
  the first copy of 3.50.4.
- The Vṛtra name row fires on the plural common noun *vr̥trā́ṇi*: every F13d copy carries `[היתר שם: וְרִטְרָה …]`
  (as Books 7 and 2 do for *vr̥trá* "obstacle").
- 3.33: speakers in the headings; Viśvāmitra named only in notes and intro (the text says "son of Kuśika"). New: √*vr̥*
  "cover" `חסם`, *manthín* `החבוץ`, *prasavá* `האצה`, √*śvañc* `התרכן`.

### 11.33 RV 3.34–3.43 (Book 3, translator 5 = part 5; merged 2026-12-18)
- F13 copied in 3.34, 35, 36, 38, 39, 43 (with the Vṛtra escape); first copies made here: 3.36.2d = 3.43.7a,
  3.37.11a/d = 3.40.8a/9c, 3.40.4a = 3.42.5a.
- √*vr̥* "hold back" `חסם` (3.34.3a keeps the pun on *vr̥trá*), "cover" `כסה`, *ápa* √*vr̥* `פתח`, √*vr̥* 2 `בחר`;
  √*i* `הלך`, √*gam* `בא`; the Vala vocabulary of part 4 (*gotrá* `רפת`, *usríyā* `הוורודה`, Vala `וָלָה`).
- Collisions avoided by grep: *makhá* `הקרבי`, *kukṣí* `לחיים` (Grassmann "belly"; `כרס` is AB 7's), *sákmya* `תכונה`,
  *mūrá* `חפוזים`. Left for the harmonization: ví √*muc* `התיר`; *vástra* `בגד` / 2.14.3d `שמיכות`; *vándana* `הוקרה` /
  7.21.5b `החנפנויות`; √*vyac* and pári √*vr̥* both `הקיף`.
- Tool: the `חושך` gate licensed by the compound *tamo-* too; `לשבת` "to sit" exempted from the שבת gate.

### 11.34 RV 3.44–3.53 (Book 3, translator 6 = part 6; merged 2026-12-18)
- F13 copied (3.48.5, 3.49.5, 3.50.5); 3.50.4 = 3.30.20; 3.52.7d = 3.47.2b; 3.48.4b = 7.101.3b.
- 3.53: names per §3.1 (RV 3); new names written by hand (Śāryāta, Naicāśākha, Palasti, Vibhvan; the trees *khadira*,
  *spandana*, *śiṃśapā*, *śimbala*); the curse stanzas 21–24 have no √*śap* (no ארר): √*dviṣ* `שנא`, *padīṣṭa* `ייפול נא`.
- *karambhá* `דייסת־שעורה`, *ákṣa* `ציר`, *vīḷú* `קשה`, *rā́sabha* `עַיִר`. 3.50.3a *supārá* `נוח לחצייה` carries a
  `[היתר שער: נוח …]` (the נָח gate is kept strict: `נוח` is also "rest", the root of Noah's name).
- Left for the harmonization: *kukṣí* `לחיים` (three places; Grassmann "belly"); *pakvá* `בשל` / `אפוי`; 3.44.2a
  *arcayaḥ* `הבהקת` against √*r̥c* `זימר`.

### 11.35 RV 3.54–3.62 (Book 3, translator 7 = part 7; merged 2026-12-18)
- F12 confirmed as pre-set (22 copies). The Gāyatrī (3.62.10): `את ההיא – של סַוִיטָר – הראויה־לבחירה,` / `יִפְעַת
  הָאֵל נשים נא (בתוכנו),` / `אשר את הגויותינו ידרבן.` – *dhīmahi* √*dhā* `שם` (the later "meditate" in the note);
  *bhárgas* `יִפְעָה` (`זוהר`, `זיו`, `נגה` are *tejas* / *várcas*, *bhānú*, *pā́jas*'s).
- 3.54.5a copies 10.129.6a; Mitra `מִיטְרָה` always vocalized, *mitrá* "ally" `רֵעַ`; 3.59.1a follows 7.36.2d.
- 3rd-person imperatives without `נא`, optatives and precatives with `נא` (the part's practice; the corpus is uneven –
  for the harmonization).
- 3.55.2a *juhuranta* read with Grassmann / Geldner / Renou as √*hvr̥* `התעה` (Zurich: √*hr̥̄*). Left for the
  harmonization: *védas* `ידע` / `רכוש`; *sajātyà*, *pratīcī́na*, *padá* `עקבות` / `מדרך`.

### 11.36 The Aitareya, Kena and Īśā Upaniṣads (Round 9 run 3, translator U = part 1; merged 2026-12-19)
- **Fixed for every later part:** *upa-√ās* `סגד (ל־X כ־Y)` (KU2 5.3b precedent; gerundive `יש לסגוד לו`; the Kena refrain `לא זה שסוגדים לו כ"זה"`); *ātmán* `נפש` (feminine: the creating self of AIU takes feminine verbs); *bráhman* `בְּרַהְמַן`, *brahmā* `בְּרַהְמָא`; the faculties `מחשבה` / `דיבור` / `ראייה` / `שמיעה`; *prāṇa* `נשימה`, *apāna* `הנשימה־הנכנסת`; √*sṛj* `שילח`; *agre* `בַּתְּחִלָּה`; F15 `מי שיודע כך` (with a pronoun inside where the source has one).
- **AIU:** √*īkṣ* `הרהר` (AB 7.16); abhi-√*tap* `ליהט` (never a רחף verb); √*mūrch* caus. `גיבש`, *mūrti* `גוש`; nir-√*bhid* `נבקע`; *devatā* `אֵלִים`; *āyatana* `מעון`; *pratiṣṭhā* / prati-√*sthā* `בסיס` / `התבסס`; *prajñāna* / *prajñā* `בינה` (`תבונה` is *manīṣā*'s); *vidṛti* `הקרע`; *āditya* `שמש` (a recorded split with *sūrya*); names Idandra `אִידַנְדְּרָה`, Vāmadeva `וָאמַדֵּוָה`.
- **Kena:** the speaking gods by name (`אַגְנִי`, `וָאיוּ`, `אִינְדְּרָה`, Maghavan `בעל־השפע`); *yakṣa* `מראה־פלא` (RV 7.61); Umā Haimavatī `אוּמָא הַיְמָוַטִי`; *vināśa* `כיליון`; *upaniṣad* `אוּפַּנִישַׁד`.
- **Īśā:** *īś* `השליט` (never `ה'` / `אֱלֹהִים`; `אדון` is *páti*'s); √*gṛdh* `חמד` ([equivalent] Ex 20); *sambhūti* / *sambhava* `היווצרות` (part 2: `הוויה` is *bhuvana*'s); *svayambhū* `הקיים־מעצמו`; *kavi* `משורר`; *anila* `הנושב`.
- Aligned to the corpus: √*miṣ* `מעפעף`, *mati* `רעיון`, *dhṛti* `עמידה`, √*ej* `רוטט`, vi-√*vic* `הבדיל`, *śāśvata* `תמידי`.

### 11.37 The Taittirīya Upaniṣad (Round 9 run 3, translator U = part 2; merged 2026-12-19)
- *-maya* `העשוי/ה מ־` (the Kaṭha), *rasa* `טעם`; the sheath refrain fixed (`מזה, מן העשויה מ־X, אחרת היא הנפש הפנימית, העשויה מ־Y` / `בה מלא זה.` / `גם זה – כמין־אָדָם הוא;` – `דְּמוּת` reserved) and the bird-altar parts; *tad apy eṣa śloko bhavati* `על כך יש גם בית זה:` (*śloka* `בית` in the Upaniṣads; RV `שמע` – a split by sense); the measure of bliss `מאה עונגים של X – הם עונג אחד של Y, וגם של בקי־הוֵדָה שלא הוכה בחשק.`; Bhṛgu's refrain `בלהט בקש להבין את בְּרַהְמַן; / הלהט – בְּרַהְמַן.`, `הוא התלהט בלהט.`; 2.6 `הוא חשק: "אהיה נא רבים; אוולד נא!"` (`פרו ורבו` avoided); 2.7.1a = RV 10.72.2d (`אַיִן … היֵשׁ`); *anṛta* `אי־הסדר`; 1.11 `דבר אמת! לֵךְ במשפט!`, `היה (איש) שאמו אֵל לו!`; *kuśala* `הראוי`; the vyāhṛtis transcribed (`בְּהוּר`, `בְּהוּוַס`, `סוּוַר`, `מַהַס`), *vyāhṛti* `ביטוי`; *vyāna* / *udāna* / *samāna* `הנשימה־המתפשטת` / `־העליונה` / `־המאזנת`; *brahmacārin* `תלמיד־בְּרַהְמַן`, *brahmavarcasa* `זוהר־בְּרַהְמַן`, *svāhā* `סְוָאהָא`, *vrata* `תקנה`; names Bhṛgu `בְּרִיגוּ`, Triśaṅku `טְרִישַׁנְקוּ`, Atharvan `אַתְהַרְוַן` and the teachers of 1.6–1.9; Varuṇa `וַרוּנָה` (a father here). Aligned to the RV: *sāman* `נעימה`, *ṛc* `פסוק`, *yajus* `אמרת־הזבח`, *chandas* `משקל`, *mahas* `רוממות`, *prathamaja* `בכור`, *bhuvana* `הוויה`.
- **Revision of part 1:** the Īśā's *sambhūti* / *sambhava* `היווצרות` (applied there).
- **Base gaps (DCS against Hume):** 1.4.10a lacks *annapāne ca sarvadā*; 2.1.19a lacks *annād retaḥ, retasaḥ*; the peace chant *saha nāv avatu* stands at 2.1 and 3.1 (not in Hume); slips noted in the entries.

### 11.38 The Kauṣītaki Upaniṣad (Round 9 run 3, translator U = part 3; merged 2026-12-19)
- Names: Citra Gāṅgyāyani `צִ'יטְרָה גָּאנְגְיָאיַנִי`, Āruṇi `אָרוּנִי`, Śvetaketu `שְׁוֵטַקֵטוּ`, Gautama `גָּאוּטַמָה`, Kauṣītaki `קָאוּשִׁיטַקִי`, Paiṅgya `פַּיְנְגְיָה`, Śuṣkabhṛṅgāra `שׁוּשְׁקַבְּהְרִינְגָּארָה`, Pratardana `פְּרַטַרְדַנָה` (son of Divodāsa `דִּיווֹדָאסָה`), Gārgya Bālāki `גָּארְגְּיָה בָּאלָאקִי`, Ajātaśatru `אַגָ'אטַשַׁטְרוּ`, Janaka `גַ'נַקָה`; Brahmā's world: Āra `אָרָה`, Vijarā `וִיגַ'רָה`, Ilya `אִילְיָה`, Amitaujas `אַמִיטָאוּגַ'ס`; the Yatis, Tvaṣṭṛ's son and the asuras as the RV has them.
- Terms: *ṛtu* `עונה`, *ārtava* `בן־העונות`; *prajñātman* `נפש־הבינה`; *bhūtamātrā* / *prajñāmātrā* `יסוד־היצורים` / `יסוד־הבינה`; *daiva parimara* `הגסיסה־סביב של האֵלִים`; *niḥśreyasa* `הטוב־העליון`; *yaśas* `כבוד` (TU's `תהילה` is *kīrti*'s); *asu* `חיוּת`.
- Formulas (copied exactly): the handing-over `"את X־י אשים נא בך," – האב.` / `"את X־ך אני שם בי," – הבן.`; the dying-around `בְּרַהְמַן הזה מאיר כש־X; / וזה מת כש־לא X;`; Ajātaśatru's refusal `אמר לו אַגָ'אטַשַׁטְרוּ: "אל תגרום לי לשוחח עליו!` (16×).
- **Kept as decided by the coordinator:** a repeated Sanskrit line keeps its Hebrew even where the grammar of the context differs (KSU2 2.12.9a = 2.12.6a), with a note; *dhī* and *manas* both `מחשבה` for now (a split to watch); *smara* `כיסופים`.
- **Base gaps (DCS against Hume):** KSU2 2.3 (the oblation to the eye), 2.9.4a *annādam*; KSU3 3.4.11a (the "all-obtaining" sentence), 3.8.14a *vistāram* for *vijñātāram* (`?`), 3.8.31a *ananta* for *ānanda*; KSU4 4.19.15–16 (Bālāki's silence and the king's question again).
- Tool fix: the `צלם` / `דמות` gate now catches every suffixed form (`ודמותה` had passed).

### 11.39 The Śvetāśvatara and Māṇḍūkya Upaniṣads (Round 9 run 3, translator U = part 4; merged 2026-12-19)
- *deva* `הָאֵל` ★; *īśa* / *īśāna* / *īśvara* `השליט`, *maheśvara* `השליט הגדול`; *adhipa* `שר`, *pati* `אדון`, *prabhu* `ריבון`; adhi-√*sthā* `הנהיג`.
- *śiva* translated `המיטיב` (the RV's word; a name only in later texts – noted), *Hara* `הנוטל`, *Rudra* `רוּדְרָה` (the coordinator keeps it so: one Hebrew per lemma).
- *māyā* `תחבולה`, *māyin* `בעל־התחבולה` (the RV's sense, not "illusion"); *prakṛti* `הטבע`, *pradhāna* `החומר־הראשון`, *guṇa* `תכונה`, *tattva* `מהות`, *svabhāva* `הטבע־העצמי`; *yoga* `רתימה`, *yoni* `רחם`; *avyaya* `שאינו פוחת` (`הבלתי־כלה` stays *akṣara*'s); *ajā* `עז` (4.5) / `בלתי־נולדת` (1.9a; the pun noted); *bhakti* `דבקות` (`המסירות` is *ārmaiti*'s); *haṃsa* `אווז` (§11.28).
- Refrains: `כשיודעים את הָאֵל – משתחררים מכל החבלים.` (5×); `המקיף היחיד של הכול` (4×); `יחבר אותנו נא בשכל בהיר.`; verses shared with the Kaṭha and the RV copy their Hebrew (SVU 3.13, 3.20, 4.17, 4.20, 6.12–14; 3.14–15 = RV 10.90.1–2; 4.13b = F1).
- MAU: *pāda* `רבע` (RV 10.90), *mātrā* `יסוד`, *akṣara* `הברה` (the pun noted), *vaiśvānara* `וַאישְׁוָנָרָה` (the name rule), *taijasa* `בן־הזוהר`, *prājña* `בן־הבינה`, *caturtha* `הרביעי` – a mix kept (the coordinator).
- For the Muṇḍaka: SVU 4.6 = Muṇḍaka 3.1.1 (copy), 4.7 ~ 3.1.2.

### 11.40 The Praśna and Muṇḍaka Upaniṣads (Round 9 run 3, translator U = part 5; merged 2026-12-19)
- PRU names: Sukeśan Bhāradvāja `סוּקֵשַׁן בְּהָארַדְוָאגַ'ה`, Śaibya Satyakāma `שַׁיְבְּיָה סַטְיַקָאמָה`, Sauryāyaṇin Gārgya `סָאוּרְיָאיַנִין גָּארְגְּיָה`, Kausalya Āśvalāyana `קָאוּסַלְיָה אָשְׁוַלָאיַנָה`, Bhārgava Vaidarbhi `בְּהָארְגַּוָה וַיְדַרְבְּהִי`, Kabandhin Kātyāyana `קַבַּנְדְּהִין קָאטְיָאיַנָה`, Pippalāda `פִּיפַּלָאדָה`.
- Formulas: `ואז שאל אותו X:`, `אמר לו:` (MUU too), `על כך – בית זה:`, `כחישורים בטבור המרכבה`, *ṛcābhyuktam* `זה נאמר בפסוק:`, *somya* `יקירי`; the rivers into the sea (PRU 6.5 = MUU 3.2.15a) one Hebrew.
- Terms: *rayi* `עושר` ("matter" here, noted), *kalā* `חלק`, *puṇya* `כשר` (KSU2 2.3.2a changed from `מבורך`, which had passed the ברך gate by accident), *viddhi* `פגע` (the pun noted); MUU "truth alone conquers" `האמת לבדה מנצחת, לא אי־הסדר.`; copied verses: MUU 1.2.12 = KU1 2.5, 2.2.19–20 = KU2 5.15, 3.1.1–3 = SVU 4.6–7, 3.2.5–6 = KU1 2.23.
- **Base problems:** MUU (DCS) lacks 1.1.2ab and *satyavāhāya*, *agrāhyam avarṇam* (1.1.6), *nāma* (1.1.9) – noted, not filled; PRU (GRETIL) has seven copying errors translated as corrected (noted at their lines) and a mis-segmented 4.10–11.
- **For the reviewers:** the splits marked `(?)` (*śarīra*, *yoni*, *bāla*, *raśmi*, *kratu*, *tejas*); one Hebrew for several lemmas (`מחשבה` for *manas* / *dhī* / *citta*; `הבלתי־כלה` *akṣara* vs *avyaya* in KSU1); gates that pass by accident (grep ברך, טוב, דמות in all nine texts).

### 11.41 The Aitareya Brāhmaṇa 7.1–12, 7.19–34, 8 (Round 9 run 3, translator B; merged 2026-12-19)
- **Anointing:** *abhi-√sic* `יצק על` (the AB 7.18 precedent; the AB pours a mixture through a fig branch), *abhiṣeka* `יציקה`, *punarabhiṣeka* `היציקה־השנייה`, *mahābhiṣeka* `היציקה־הגדולה`; the root משח and `מָשִׁיחַ` never (1 Sam 10:1 `וַיִּצֹק עַל רֹאשׁוֹ` – the parallel shows in the apparatus). The coordinator keeps it.
- *bráhman* / *kṣatra* `הנֹּסַח והשלטון`; *brahmán* `כוהן־הנוסח`, *brāhmaṇa* `ברהמין`, *kṣatriya* `קְשַׁטְרִיָּה`, *rājanya* `רָאגַ'נְיָה`, *vaiśya* `וַאישְׁיָה`, *śūdra* `שׁוּדְרָה`, *varṇa* `מעמד`; *rājan* `מלך`, *rājya* `מלכות`; *purohita* `המועמד־בראש` (the RV's word for Agni; one Hebrew per lemma – kept), *purodhā* `ההעמדה־בראש`.
- *āsandī* `כס`; the four figs transcribed (`נְיַגְרוֹדְהָה`, `אוּדוּמְבַּרָה`, `אַשְׁוַתְּהָה`, `פְּלַקְשָׁה`); *surā* `סוּרָה`; the kinds of rule on `מלכות` (`מלכות־העל`, `מלכות־השפע`, `מלכות־עצמית`, `מלכות־המרחב`, `המלכות־הגדולה`, `העמידה־בפסגה`, `שרות`, `עצמאות`, `עליונות`, `ריבונות`) and the titles (`מלך עליון`, `שופע`, `מולך־בעצמו`, `מולך־במרחב`, `עומד־בפסגה`, `מלך־על`, `יחיד־המלך`).
- *prāyaścitti* `תיקון` (כפר and `חַטָּאת` never), with its formulas `מה התיקון לכך?` / `זה התיקון לכך.`; *agnihotra* `נסך־האש`, *āhavanīya* `אש־הנסכים`, *gārhapatya* `אש־בעל־הבית`, *dīkṣā* `חניכה`, *stuta* / *śastra* `זמר` / `דקלום`, *stoma* `שבח`, *bhakṣa* `לגימה`; the oath of 8.15 and the refrains fixed (`project.md`); about 45 names (`project.md`).
- Kept splits, for the reviewer: *varcas* `הדר` (*tejas* `זוהר`), *payas* `חלב`, *indriya* `עוצמה`; *yaśas* `כבוד` (AB7 18.12b `תהילה` – align at review).
- **Base gaps (DCS against Keith):** AB7 11.1a (a sentence), 10.3c duplicates 10.3b; AB8 11.1–3 (verse joins garbled, 11.2a broken off), 19.2a *vairājyam*.
- Tool fix (translator B): `fill` accepts keys with a hyphen.

### 11.42 Review R1: SVU, MAU, PRU, MUU (Round 9 run 3; merged 2026-12-19; tables in each project's `review--<KEY>.md`)
- 53 lines fixed (SVU 20, MAU 2, PRU 15, MUU 16): echo words (*dīkṣā* `חניכה`; *dhāman* `תחום` – `משכן` reserved by sense; *divya* `שמימי`, never `אלוהי`); tense / mood / number; one Hebrew per lemma (*jagat* `העולם הנע`, √*manth* `חבץ`, √*tṝ* `עבר`, *prabhava* / *apyaya* `מוצא` / `כיליון` (the Kaṭha), *bhageśa* `שליט`, singular *devatā* `האֵל`, "winning a world" `זכה`).
- **The coordinator's rulings:** *kratu* by sense (`רצון` in SVU 4.9a, `טקס` in a list of rites, MUU 2.1.9a – a recorded split); the verb api-√*i* "go into" `נכנס` / the noun *apyaya* "dissolution" `כיליון` (by sense); *raśmi* `קרן` (ray) / `מיתר` (rein, string) by sense; the PRU emendations stay marked in their notes (§6.8 has no sign for them).
- Tool fix: the קדש gate now catches `הקדשה`, `הקדשות`, `מוקדש`, `התקדש`.

### 11.43 Review R2: AB 7.1–12, 7.19–34, 8, and AB 7.13–18 aligned (Round 9 run 3; merged 2026-12-19; tables in `11-…/review--*.md`)
- 40 `>` lines changed (34 in the new keys, 6 in AB7), 9 misquoted Keith wordings replaced by his text, 71 פירוק glosses `כפרה` removed (the root כפר is reserved), the abbreviations `…` of the anointing formulas written out (AB8 14.3a, 19.1a).
- **The coordinator's rulings:** AB8 27.4a, the wedding formula said to the king, masculine (the base has *sa*); *śraiṣṭhya* `מעלה` (AB7 18.8b), *ātiṣṭha* `עליונות`; *devatā* `אֵלִים` in AB8 too; *samṛdh* by sense (`הצליח` of a rite, `קיים` of a wish – AB7 18.12b, ŚB 1.8.1); AB7: *yaśas* `כבוד`, *ādhipatya* `שרות` (18.9b).
- **Lesson for the tool:** a `[היתר שם: …]` escape silences every name check in its entry (`vedic_tools.py` `check_line`), so one escape hid a failed Aṅgiras check (AB8 21.12a); the escape should name its word. Left for a tool session (the corpus's ≈ 70 escapes name their word in mixed ways).

### 11.44 Review R3: ISA, KENA, AIU, TU (Round 9 run 3; merged 2026-12-19; tables in `review--*.md`)
- 44 lines fixed (24 `>` lines): the present of √*bhū* (*bhavati*) `נעשה` (16 refrain lines had the past `נהיה`); *yaśas* `כבוד` (TU), √*mṛj* `מירק` (`טיהר` is √*pū*'s), *puṇya* `כשר`, TU3 3.10.11a = F15; reserved words removed from notes and intros (ברא, `דמות`, `משכן`, `אלוהי`, ברך / קדש).
- **The coordinator's rulings (applied in the final consistency pass, R4):** *raśmi* of the sun `קרן` (ISA 16a, PRU 1.6 / 1.8 move from `מיתר`; `מיתר` stays for a rein or string); *pāpman* `חטא` / *pāpa* (adj.) `רע` (by part of speech, every text); *yajus* `אמרת־הזבח` (AB8 moves); *yogakṣema* `רכישה ושמירה` (AB8 moves); *ślokakṛt* `מחבר־הבית` (TU3 3.10.49a: `עושה־הבית` reads "house-maker").

### 11.45 2026-12-19 harmonization (after Round 9; batch C, `../reports/round-9/harmonization-batch-C.md`)
- **Binding from now on** (supersedes the older rows that differ): √*yā* 2 "implore" `התחנן` in every book (§11.20's `ביקש`
  superseded; a passive or passive-sense middle is turned active: 7.32.5a `אל … מתחננים`, 7.95.4c `שמתחננים אליה`);
  √*jñā* `הכיר` (`ידע` is √*vid*'s); *iḷás / iḷā́yās padé* `בעקבות הרוויה` (§5.7) in Book 2 too; √*vr̥* 1 "hold back"
  `חסם`; *agrū́* `רווקה`; √*vañc* `התפתל` (SVU 4.3b `מתנודד`, an old man tottering, kept by sense); *vástra* `בגד`;
  *araṇí* `עֵץ־הַשִּׁפְשׁוּף` in every text (the Kaṭha quotes RV 3.29.2; SVU 1.14a–15a, AB 7.7.4b too: `עצי־ההצתה` is
  *samidh*'s); *avyaya* `שאינו פוחת` (`בלתי־כלה` is *akṣara*'s); *śastra* `דקלום` (TU, KSU as AB); *dhī* `הגות` in the
  Śvetāśvatara's Saṃhitā verses (SVU 2.1a, 2.3a, 2.4a = RV 5.81.1, beside *manas* `מחשבה`).
- **√*yā* "go":** toward the speaker or the sacrifice `בא` (also by chariot, 7.91.5b); away or along `הלך`; travel by
  chariot or steeds `נסע` (7.75.6c, 7.78.2c; 2.1.6c, 2.27.12c, 2.27.16c, 2.38.3a). Book 2's 2.39.3d, 2.41.7b `סעו` → `בואו`.
- **The 3rd-person imperative:** the Hebrew jussive / imperfect **without `נא`** (≈ 300 lines in every book against 47);
  where the bare form reads as a past (a פ"י verb: `ישב`, `ישבו`, `יצקו`), niqqud disambiguates (`יֵשֵׁב`, `יֵשְׁבוּ`,
  `יִצְקוּ`), not `נא`. `נא` stays with the optative / precative and the 1st person (e.g. 7.88.4c `ינהיג נא`, 2.10.6a
  `יכיר נא`, 7.94.9c `נזכה נא`) and with a 2nd-person Hebrew for a 3rd-person Sanskrit (MBh 3.185.25c `שמע נא`).
- **Lines changed (72 `>` lines; 2.3.10c in two items):** RV 7.25.5b, 7.29.1d, 7.32.5a, 7.91.2c, 7.94.9b, 7.95.4c; 2.3.10c, 2.10.6a, 2.10.1b,
  7.32.16d, 7.2.5d, 7.21.3c, 2.14.3d, 2.39.3d, 2.41.7b; KU2 4.8a, SVU 1.14a, 1.15a, AB 7.7.4b (AB7.1-12); KU1 3.15a;
  TU1 1.8.5a, KSU2 2.6.11a; SVU 2.1a, 2.3a, 2.4a; `נא` dropped: RV 7.1.10b, 14a, 18c; 7.2.6d, 8d, 11d (= 3.4.8d, 11d);
  7.3.10c; 7.4.2a, 8d, 10c; 7.20.10c; 7.21.9c, 10c; 7.22.9c; 7.23.6c; 7.25.3b; 7.28.1b; 7.97.3c, 4a; 2.2.5a; 2.3.1d,
  2d, 5a, 5c, 8d, 9c, 9d, 10c; 2.4.2c; 2.5.7b; 2.11.15a; 2.20.3b; 2.23.6d; 2.28.1b; 2.33.1a; 2.34.12b, 15d; 2.37.3a,
  4d; 2.40.4d, 6a, 6b, 6c; 2.41.20c, 21b; AB 8.19.1a (×6 in the line). Titles / intros: RV 3.29 (`עצי השפשוף ולידת
  אַגְנִי`, the heading of 1–4), RV 3.23's intro, the Kaṭha's KU2 intro.

### 11.46 RV 4.1–4.4 (Book 4, translator 1 = part 1; merged 2026-12-19)
- 4.1.2–3 *ā́ vavr̥tsva* middle "turn (yourself) to your brother Varuṇa"; 4.1.4b *áva yāsisīṣṭhāḥ* `התחנן נא (והורד אותו) מטה` (√*yā* 2 `התחנן`), 5c `זבח (והורד) … מטה`.
- *kathā́* `איך` (with `מה` where the source has *kím*) through the litany 4.3.5–8; √*gr̥h* `התלונן`; *ā́gas* `אשמה` (Book 7); *r̥téna* `בסדר` (4.3.9–12).
- √*yam* "restrain" `ריסן` (*yantár* `מרסן`); √*kr̥p* `התגעגע` (`השתוקק` is √*kā*'s, `התחנן` √*yā* 2's; reviewer 1); √*nu* `צעק` (Books 7, 2, 3; reviewer 1); *dúrya* `מגורים` (Book 7.1.11c `בתים`: for the consistency pass); *nīḷá* `מרבץ`; *prásiti* "net" `רשת`.
- 4.1.15d is the first copy of 4.16.6d (copy it). §5.9's *aditi* aligned to §3.1 `אַדִיטִי`.
- Older splits noted for the harmonization (not changed): `עליז` (*raṇvá*, *ghŕ̥ṣvi*, *súmakha*), `קילוס` (*śáṃsa*, *śastí*).

### 11.47 RV 4.5–4.15 (Book 4, translator 2 = part 2; merged 2026-12-19)
- *padá* `עקבה` through 4.5 (4.5.8d = 3.5.5a, *rupáḥ*/*ripáḥ* `התלולית (?)`); *āśás* `תקווה`; *niṇík* `בלחישה`; *ā́sant* `אַיִן` (as *ásat*).
- 4.12: Book 7's Varuṇa words (`אשמה`, `עוון`, √*śrath* `התיר`, √*muc* `שחרר`). 4.15.8c *dade* read 1st person `קיבלתי` (against Zurich's 3sg; Geldner, Renou, Griffith).
- Collisions replaced at drafting: `הילוך`, `עורר`, `דורון` (*óha* later `תרומה`, §11.48) (for words other lemmas held). About a dozen splits against Books 7, 2, 3 explained at their lines – for the consistency pass.
- The Soma name row no longer matches *sómaka* (` som(?!a |ak)`); Somaka `סוֹמַקָה` (§3.1 RV 4).

### 11.48 RV 4.16–4.20 (Book 4, translator 3 = part 3; merged 2026-12-19)
- **F16–F16d fixed** (§8, §5.9): every copy (4.17.21, 4.19.11–4.24.11, 4.56.4d) follows character for character. *pīpeḥ* a causative wish `הַגְאֵה נא`.
- 4.18: speakers marked by `##` headings and quotation marks, no speaker words in the lines; Aditi named only in the notes; body words literal (`מן הצד` – `צלע` reserved –, `מעי הכלב`, `שתי הלסתות`). Vr̥tra as Books 7, 2, 3 (pl. `מחסומים`); *áhi* `נחש` (gated). *javás* `מרוצה`.
- **Collision:** *dátra* `שי` (Book 3) and *óha* `שַׁי` (reviewer 2, 4.10.1d): *dátra* keeps `שי`; *óha* `תרומה` (reviewer 3; the general sense, not the sanctuary term). √*śam* `טרח` (Books 2, 3; 4.2.9c, 13c and 4.16.15c aligned).

### 11.49 RV 4.21–4.29 (Book 4, translator 4 = part 4; merged 2026-12-19)
- F16 copied (4.21.11–4.24.11). 4.23: *kathā́* `איך` ×7, *kím* / *kát* `מה`; 4.23.8–10 open every pāda with `הסדר` in its case (as 4.3.9–12).
- 4.24.9–10, the sale of Indra: *vasná* `מחיר`, √*krī* `קנה`, *ávikrīta* `לא־נמכר`, *bhū́yas* / *kánīyas* `גדול / קטן יותר`, *vasnám* √*car* `נקב`.
- 4.26.1–3 an unnamed "I" (Indra per Geldner, Grassmann: in the notes); 4.27.1 the falcon speaks, 4.27.2 the one carried (Soma). *śyená* `נץ`; Kr̥śānu; *jyā́* `יתר` (`מיתר` is *raśmí*'s). The tool's title of RV4.27 now "הסומה והנץ".
- Open for the consistency pass: √*nādh* `המתחנן` (Book 2, 4.16, 4.29.4a) collides with √*yā* 2 `התחנן` – one must move (superseded 2026-12-22, §11.55); √*ric* rendered by sense (three Hebrew words).

### 11.50 RV 4.30–4.32 (Book 4, translator 5 = part 5a; merged 2026-12-19; reviewed by reviewer 5a: 12 lines aligned with Books 7, 2, 3 – √*maṃh* `הנדיב`, *ukthá* `אמירה`, *satrā́* `כליל`, *kṣám* `תבל`)
- 4.30's "this too" refrain `שבו וגם` / `וגם` wherever the Sanskrit repeats; 7a = 22a `וגם אתה, הורג־ורטרה`; *ā́tiraḥ* `העברת`.
- √*vadh* `קטל` (Book 7; Book 2 `יכה`, 4.17 `הכה`: for the consistency pass); √*muṣāy* `בזז`; √*śnath* `דקר`; √*piṣ* `מעך`; *úttara* `גבוה` (`עליון` is *paramá*'s); *carṣaṇí* `העמים`. 4.32.16 = 3.52.3 (copied).
- Names written by hand, for §3.1 at the run's end: Etaśa `אֵטַשָׁה`, Kulitara `קוּלִיטַרָה`, Varcin `וַרְצִ'ין`, Turvaśa `טוּרְוַשָׁה`, Yadu `יַדוּ`, Sarayu `סַרַיוּ`, Arṇa `אַרְנָה`, Citraratha `צִ'יטְרַרַתְהָה`.

### 11.51 RV 4.33–4.36 (Book 4, translators 5b and 5c = parts 5b–5c, the Ṛbhu hymns; merged 2026-12-20)
- Names `רִבְּהוּ`, `וָאגַ'ה` (also pl. *vā́jāḥ* as the name), `וִיבְּהְוַן`; *r̥bhukṣā́* `שליט־הרבהו`; *camasá* `כוס`; the Saudhanvanas `בני סוּדְהַנְוַן`; √*takṣ* `חישל`; *svadhā́* `כוח עצמי`; *víbhū* adj. `המקיף`; *ágohya* `הבלתי־נסתר`; *amr̥tatvá* `אלמוות`. The name plays go to the notes.
- *caturdhā́* `לארבעה חלקים`; 4.36.4b copies 3.60.2b. *vipaścít* `מבין־השראה` (4.36.7c, beside *dhī́ra* `חכם`; Book 3's *vipaścít* `חכם` – for the consistency pass).
- Jamison's commentary on Book IV on disk from 2026-12-20 (the user's Drive; git-ignored): used from part 5c on.

### 11.52 RV 4.37–4.48 (Book 4, translator 6 = part 6; merged 2026-12-20)
- **F17–F17b fixed** (§8; 4.48.1–4cd identical). 4.37 follows §11.51 (*tryudāyá* `*העלייה־המשולשת*`).
- Dadhikrā 4.38–4.40: √*kṝ* 2 "commemorate" `הזכיר`; 4.40.5 (*haṃsáḥ śuciṣád*) copies the Kaṭha's Hebrew of KU 5.2 word for word. 4.38.7b copies 7.19.2b with the horse in the 3rd person (a listed, justified difference).
- 4.42: Book 7's Varuṇa vocabulary; *kṣatríya* `בעל־השלטון`; *ardhadevá* `חצי־אֵל`; speakers only by quotation marks and headings where the source names them. 4.44.7 = 4.43.7.
- For the consistency pass: *abjā́* / *r̥tajā́* `הנולד מן …` (4.40.5d = KU 5.2b) against Book 7's `ילוד־המים`, `ילידת־הסדר`; 7.19.3c translates Trasadasyu, §3.1 transliterates (a mistake: it transliterates, §11.55); *ī́vant* `כאלה` / Book 7 `רב כל־כך`.

### 11.53 RV 4.49–4.58 (Book 4, translator 7 = part 7; merged 2026-12-20)
- `אִינְדְּרָה ובְּרִהַסְפַּתִי`; the Vala words as 2.24; *brahmán* m. `כוהן־הנוסח`. Dawn `שחר` (pl. `השחרים`, feminine); √*sū* "impel" `האיץ`; 4.54.3 Book 7's `חוסר־הבחנה`, `חסרי־אשמה`. 4.56.4d = F16d.
- 4.57: `אדון השדה`, `תֶּלֶם`, `מחרשה`, *śunám* `למזל` (12×); *śúnāsīrau* one dual name `שׁוּנָאסִירָה`. 4.58: every number and body word kept; Yāska's and Patañjali's readings only in the note.
- For the consistency pass: *ūrvá* / *vrajá* `מכלאה`; *yajatá* / *yájatra* `ראוי לזבח`; √*naś* / √*aś* `השיג`; √*rū* / √*krand* `שאג`. 4.53.2a *prajā́pati* is an epithet of Savitṛ (the §3.1 name row is lifted at the line by the reviewer).

### 11.54 The Bṛhadāraṇyaka Upaniṣad, by part (Round 10 run 6; each part's full tables: `22-בריהדארניקה-אופנישד/notes--<KEY>.md`)
- **BAU1.1-3 (translator T1; merged 2026-12-22).** The refrains of 1.3 as in its notes. √*arc* / *arka* / *ka* `זימר` / `הזמר` / `נחת`; *X-tva* `זה מה שעושה את X ל־X`; *ati-√i* `עלה על` (the pre-set `עבר על` reads "transgress");
  *ati-√vah / muc / kram* + *mṛtyu* `אֶל מעבר למָוֶת`; *rasa* `מיץ` through the whole text (RV, AB; TU's `טעם` a recorded split); `נפש` also where *ātman* is the body (say so in the note); *devatā* of one power `האֵל`; √*śvi* `תפח`;
  *annādya* `המזון הראוי לאכילה`, *annāda* `אוכל־מזון`; *sāyujya* / *salokatā* `חיבור` / `עולם אחד`; *asat* / *sat* `מן האַיִן אֶל היֵשׁ הוליכני!`; Ayāsya Āṅgirasa `אַיָאסְיָה בן־אַנְגִּירַס`.
  Review R1 (18 `>` lines): *arka* `הזֶּמֶר` and *adhipati* `שַׂר` always vocalized ("singer", "sang"); *asau* `ההוא`; *eva* rendered where it limits (`בלבד`, `רק`); what shatters on the breath (1.3.7e) are the asuras.
- **BAU1.4-6 (T1; merged 2026-12-22).** *aham asmi* `אני יֶשְׁנִי` (never `אהיה`), *aham brahmāsmi* `אני בְּרַהְמַן`; *sṛṣṭi* / *visṛṣṭi* / *atisṛṣṭi* `השילוח` / `ההשלחה` / `השילוח־מעבר`; *vy-ā-√kṛ* `פורט`, *avyākṛta* `בלתי־מפורט` (not `הבדיל`);
  *vi-√bhū* `הגיע למלואו`; *kṛtsna* `שלם`; *padanīya* `העקבה`; *pāṅkta* `מחומש` (AB; TU1's `בן חמישה` for the consistency pass); a quoted phrase repeats its verse's Hebrew exactly (1.5.1–3); the 1.6 frame.
- **BAU2.1-3, BAU2.4-6 (T1; merged 2026-12-22).** `לא כך, לא כך` confirmed (2.3.6d); 2.1's refusal `אַל תשוחח איתי עליו!` (simple verb; KSU 4 has the causative); *mūrta* / *amūrta* `המגובש` / `הלא־מגובש`; *sat* / *tya* `היֵשׁ` / `"ההוא"` (the split of *satya* in the note);
  *satyasya satyam* `האמת של האמת`; *upaniṣad* `תורת־הסוד`, *ādeśa* `ההוראה`, *anuśāsana* `הלימוד`; *nididhyāsitavya* `יש להגות לעומק`; *dvaita* `שניוּת`; *ekāyana* `מקום־הכינוס האחד`; *vijñānaghana* `גוש הבנה בלבד`; *moha* `מבוכה`; *pur* `עיר` (KU 5.1);
  the whole of 2.4 is tabled against 4.5 in `notes--BAU2.4-6.md`; the honey frame 2.5.1.
  Review R1 (11 `>` lines): *anantaram abāhyam* `אין לו תוך ואין לו חוץ`; *na mene* one Hebrew (2.1.16b = 3.9.26t); *cakṣus* `העין` for the solid organ; *tvāṣṭraṃ madhu* the honey "of Tvaṣṭṛ"; 2.4.12b, d as in the notes' table for 4.5.
- **BAU3.1-6 (translator T2; merged 2026-12-22).** *mukti* / *atimukti* `השחרור` / `השחרור־מעבר`; *graha* / *atigraha* `אוחז` / `אוחז־על`; *brahmiṣṭha* `הגדול בִּבְרַהְמַן`; *sākṣād aparokṣāt* `שלנגד העין, לא מעבר לעין`; *eṣaṇā* `כמיהה`; *nir-√vid* `נפטר מ־`;
  *muni* `מתבודד` (KU); *ati-√prach* `שאל אֶל מעבר`; the bursting head (*vi-√pat*) `יינתז` / `ניתז`; *uparararāma* `השתתק`; *otaṃ ca protaṃ ca* `ארוג שתי וערב על`; *ud-√aj* `נהג החוצה`. *dṛṣṭi* / *cakṣus* both `ראייה`, *mati* / *manas* both `מחשבה`: decide at 4.3.23–31.
  Review R1 (5 `>` lines): the bracketed referents of 3.3.2 (`את בני פָּארִיקְשִׁטָה`, `הגַּנְדְהַרְוָה`); 3.3.1h opens the question to Yājñavalkya; *tena* rendered (3.5.1l).
- **BAU3.7-9 (T2; merged 2026-12-22).** The frame of 3.7: *antara* + ablative `פנימי מן`, *eṣa ta ātmā* `זו הנפש שלך` (as 3.4); *sūtra* `החוט`, *sam-√dṛbh* `שזור יחד`; 3.7.23b = 3.8.11a `אין רואים אותו, והוא הרואה; …`; the negatives of 3.8.8 `לא X` / `בלי X`;
  *vi-√vac* `ענה על`; *praśāsana* `מצווה`, *vidhṛta* `מוחזק כל אחד לחוד`; *brahmodya* `ויכוח על בְּרַהְמַן`; *kṛpaṇa* `אומלל`; *nivid* `ההכרזה`; *adhyardha* `אחד וחצי`; *mahiman* `גדולה`; *āyatana* `מעון`, *parāyaṇa* `יעד אחרון`; *kiṃdevata* `מי האֵל שלך`; *dīkṣā* `חניכה`; *aupaniṣada* `של תורת־הסוד`; *vanaspati* `אדון־היער`; *rātir dātuḥ* `מתנת הנותן`.
  Review R2 (29 `>` lines, 16 of them the frame of 3.9.10–17): *sa vai veditā syāt* `הוא אכן יהיה יודע,`, *vada* `רק אמור`; *bahu √man* `חשב לדבר גדול`; *aṣṭau* + a definite noun `שמונת` (3.2.1d, 3.2.9d too).
- **BAU4.1-2 (T2; merged 2026-12-22).** The frame of 4.1.2–7 as in its notes (`מי שיש לו אם, שיש לו אב, שיש לו מורה`; `בעל רגל אחת הוא`; `X עצמו הוא מעונו, החלל בסיסו; יסגוד לו (איש) כ'Y'`; *-tā* `מה עושה אותו ל'Y'`; `הוא נעשה אֵל, ונכנס אֶל האֵלִים`; `אבי חשב: 'בלי ללמד – אין לקחת.'`); *samrāj* `מלך עליון`; *abhi-√kṣar* `זרם אֶל`;
  *vṛndāraka* `ראש לרבים`; *indha* `אִינְדְהָה`; *saṃstāva* `מקום־השבח המשותף`; *praviviktāhāra* `נזון ממזון מעודן`; *abhaya* `אין־הפחד`. **Decided for the whole text:** *dṛṣṭi* and *cakṣus* both `ראייה`, *mati* and *manas* both `מחשבה` (they never meet in one line; the note says which word it is).
  Review R2 (11 `>` lines): *kā X-tā* as *X-tva* (`מה עושה אותו ל'X'`, 1.2.1h, 1.3.22b); *evam eva* `כך ממש`; `על רגל אחת` (Hillel's idiom) out of the intro. `עמידה` is both *sthiti* (4.1.7) and *dhṛti* (1.5.3; KU, AIU): a recorded collision.
- **BAU4.5-6 (T1; merged 2026-12-22).** The second farewell copies 2.4 wherever the Sanskrit is the same (table of 17 differences in `notes--BAU4.5-6.md`); *bhavatī* `גבירתי`; *prajñānaghana* `גוש בינה` beside *vijñānaghana* `גוש הבנה`; *mohānta* `קצה המבוכה`; *anucchittidharman* `תכונתה – שאינה נקטעת`; *strīprajñā* `בינת־נשים`; *pra-√vraj* `יצא לנדודים`; *vi-√hṛ* `הלך לו`; `זה שיעורו של האלמוות`.
- **BAU4.3-4 (T2; merged 2026-12-22).** The refrains as in its notes; *puruṣa* m. `האָדָם`, *ātman* f. `הנפש`; *samprasāda* `השלווה`; *svapnānta* / *buddhānta* `קצה החלום` / `קצה הערוּת`; *salila* `מים`, *advaita* `בלי שניוּת`; *karman* `מעשה`, *kratu* `רצון`, *kāma* `חשק` (the chain of 4.4.5; `אינו חושק` 4.4.6); *setu* `סכר` (it keeps the worlds apart; the Kaṭha's `גשר` a recorded split);
  *peśaskārī* `רוקמת` (MW; "goldsmith" in the note); *ākrama* `פסיעה`; *śramaṇa* `סגפן נודד`, *tāpasa* `בעל־להט`; *krodha* `כעס`; *pañca pañcajanāḥ* `חמש חמישיות־האנשים`; *virajas* `בלי אבק`; 4.3.1b the Kāṇva reading *sa mene na vadiṣye* `לא אדבר`.
  Review R2 (18 `>` lines): the others' saying in 4.4.5 ends at h; *etasya eva* `לבדו`; the dying man named in brackets (4.3.35b, 38c); *antakāla* `שעת הסוף` (not `קץ`: Daniel; SVU 3.2b, MUU 3.2.12a to follow at the consistency pass, and TU2 2.8.13a to the present `מגיעים`).
- **BAU5 (T1; merged 2026-12-22).** The table of puns in its notes; *kha* `פתח` (5.1, 5.10; `חלל` in the lists of elements of PRU, MUU); *yakṣa* `מראה־הפלא` (KENA 3); *ud-√ac* `נשאב`; *anṛta* `אי־סדר`; *damyata, datta, dayadhvam* `רסנו את עצמכם / תנו / חמלו`; *pada* `רגל` through 5.14 (*turīya* `הרביעית`, *darśata* `הנראית`, *parorajas* `שמעבר למרחב`);
  *gaya* `"גַיַה" (בני־הבית)`; *gāyatrī, sāvitrī, anuṣṭubh* transcribed; *vi-√hā* `נפער`; *śuddha* `נקי`; *hanta* as a cry `הַנְטַה`; *a-tra* `שאינו זקוק למחלץ`. 5.15 = ISA 15a–18b, copied by script.
- **BAU6.1-2 (T2; merged 2026-12-22).** *vasiṣṭha / -ā* `המיטב` (the seer's name in the note); *jyeṣṭha* `הבכיר`, *śreṣṭha* `המעולה`; *saṃpad / saṃ-√pad* `השלמות / נשלם`; *prajāti* `הריבוי`; *ahaṃśreyas* `מי מהן הטובה ביותר`; *devayāna / pitṛyāṇa* `דרך־האֵלִים / דרך־האבות`; the fire frame of 6.2.9–14 (*samidh* `הזרד`, *arcis* `השלהבת`, *aṅgāra* `הגחלים`,
  *viṣphuliṅga* `הניצוצות`); *upa-√i* `בא אל` (as a student); *āvṛtti* `שיבה`; √*bhakṣ* of Soma `לגם`; *anupari-√vṛt* `סבב שוב ושוב`. RV 10.88.15 `על שני נתיבים שמעתי אני, …`.
- **BAU6.3-5 (T1; merged 2026-12-22).** *mantha* `התערובת`, *saṃsrava* `השארית`, *svāhā* `סְוָאהָא`; the titles of 6.1 as dedications; *saṃvarga* `החוטף־כליל`; *vidharaṇa* `המחזיק לחוד`; *āvṛt* `סדר־הטקס`; the ten grains (table); *adhopahāsa* `"משחק שלמטה"`; *artha* (6.4) `אברו`; *indriya* `עוצמה`, *yaśas* `כבוד`; *abhi-prāṇ / apān* `ינשום אליה / ישאף`;
  *garbha* `עובר`; *malodvāsas* `שפשטה את בגדיה המלוכלכים`; 6.4.20 = AB 8.27.4a, the bride in the feminine; the lineage of 6.5 `בֶּן־X – מבֶּן־Y;` (metronyms always `בֶּן־`, 5.1.1f too). RV 1.90.6–8, 10.85.22, 10.184.1–3, 5.78.7–8, 1.164.49 translated here first.
  Review R3 of BAU5 and BAU6.1-2 (40 `>` lines): *vi-√hā* with its own subject (`שם היא נפערת לו`); *śraiṣṭhya* `מעלה`; *saṃ-√bhū* of what comes out of the fire `נעשה`; *tathā … yathā* as an oath `כך … כשם (שאמת הוא) ש־`; *tīrthena* `במעבר (הנכון)`; *śraddhāṃ satyam* `לאמונה כאמת`.
  **Recorded splits:** *īśāna* `אדון` (4.4.15, 4.4.22, 5.6; KU2) but the god's name in the list 1.4.11c `השליט`; *samidh* `זרד`, in the student's formula *samitpāṇi* `עצי־ההצתה` (KSU1) (superseded 2026-12-22, §11.55); *pra-√i* "die" `הסתלק`, on the way `יצא`; *setu* `סכר` / the Kaṭha's `גשר`; *rasa* `מיץ` (TU `טעם`); *jyeṣṭha* `הבכיר` (6.1) / `הגדול`.
  Review R4 of BAU6.3-5 (7 `>` lines): *viśva* / *sarva* `לכל דבר` / `לכול`; homographs vocalized (`נָשִׂים` "we put", `בהיריון`).
- **The consistency pass (C1; merged 2026-12-22; 28 `>` lines, then 51 more from its list and in the refrains' quotation marks: the coordinator).** *purāṇa* `קדמון` (4.4.8, 4.4.18); *svāḥ* `אנשיו`; *prajāḥ* `הצאצאים (כל מי שנולד)`; `אֶל` "to" vocalized through the whole text; *īśāna* beside *adhipati* `האדון`; *puṣkariṇī* `אגם־לוטוס`; *śrotriya* `בקי־הוֵדָה`; a quotation inside a speech in single marks, the refrains too;
  in the neighbours: MAU 6 `המרסן־מבפנים`, SVU 3.2b and MUU 3.2.12a `שעת הסוף`, TU1 1.7.4 `מחומש`, TU2 2.8.13a the present. **Recorded:** *amūrta* `לא־מגובש` / `חסר־צורה` (MUU, PRU) (superseded 2026-12-22, §11.55); *√krudh* `קצף` / *krodha* `כעס`; *soma rājan* `המלך סוֹמָה` (2.1, KSU4) / `סוֹמָה המלך` (6.2, AB); *anūcāna* and *śrotriya* both `בקי־הוֵדָה`; *apa-√an* `נשם פנימה` / `שאף` (6.4).

### 11.55 2026-12-22 harmonization (after Round 10): the open splits of runs 1 and 6 (`../reports/round-10/harmonization-batch-C.md`)
**Changed (the `>` lines, their word analyses and the notes that quote them; binding from here):**
- √*nādh*, √*nāth* (Grassmann: *nāth* arose from *nādh*) "be in need" `נזקק`: RV 2.12.6b, 2.29.4b, 2.33.6b, 7.33.5a, 10.34.3b (4.16.9b, 4.29.4a had it); `התחנן` is √*yā* 2's alone.
- √*kr̥p* `התגעגע`: 7.20.9b. *svójas* `טוב־החוסן`: 7.20.3c (`רב־החוסן` is *tuvyójas*'s; the gate for `טוב` now knows *svoj-*, two selftest lines in §10). *nabhanyà* `המגיח`: 7.42.1b (a free word; `המתפרץ` is *ŕ̥ghāvan(t)*'s). *ŕ̥ghāvant* `המתפרץ`: 3.30.3b (was `המתפרע`).
- √*vadh* `קטל`: 2.42.2a. *vipaścít* `מבין־השראה`: 3.3.4a, 3.26.9b, 3.27.2a, SVU 2.4a (= RV 5.81.1); in KU1 2.18a and TU2 2.1.11a, said of the Self and of *brahman*, `החכם` stays. Trasadasyu `טְרַסַדַסְיוּ` as §3.1: 7.19.3c (it was already transliterated; only the vowels).
- *amūrta* / *mūrta* `לא־מגובש` / `מגובש`: MUU 2.1.3a, PRU 1.5b; *mūrti* `גוש`: PRU 1.5c (`חסר־צורה` is *arūpa*'s; *mūrti* "appearance" stays `צורה` in KSU1, SVU 1.13a).
- *purāṇa* `קדמון`: RV 4.18.1a, MBH3.185 53a; the genre stays `מסורת־הקדם` (BAU 2.4.10a, 4.1.2m, 4.5.11).
- *rasa* by sense: the sap of plants, food and limbs `מיץ`, what the tongue tastes `טעם`: MUU 2.1.13a → `המיץ`. TU2's sheath `העשוי מטעם המזון` and the play of TU2 2.7 stay.
- *samidh* `זרד` everywhere: KSU1 1.1.6a (`זרדים בידו`), MUU 2.1.7a, 2.1.11a. *anuśāsana* `לימוד`: KU2 6.15b, AB7 22.1a (`הוראה` is *ādeśa*'s and *pravacana*'s).
- *śarīra*: one spelling `גוויה` (`גווייה` in BAU before: 44 lines, 23 of them in 3.7–9). *xšaēta* `המאיר`: VD2.20, 21 (the Avestan corpus's word).

**Kept (recorded):** *setu* by sense: `גשר` one crosses (KU1 3.2a, MUU 2.2.10c, SVU 6.19b) / `סכר` that holds apart (RV 7.65.3a, BAU 4.4.22k); *kha* `פתח` / `חלל` (the element); *abhi-√man* `התנכל` (BAU 1.2.5a, the plan) / `התעלל` (AB7 28.1a, the deed); the pairs that all four Books of the Rigveda share: *ūrvá* / *vrajá*, *yajatá* / *yájatra*, √*naś* / √*aś*, *abjā́* / *r̥tajā́*, *ī́vant*. The Avestan / Vedic pairs: `../האווסטה/renderings.md` §12.

### 11.56 *bráhman* `בְּרַהְמַן` in the Upaniṣads (2026-12-23, the user's decision)
`נֹסַח` "sounds like 'the edited version'" (the user). In the Upaniṣads (projects 8, 12–20, 22, and every later one) the word is now the name itself; the Rigveda and the Brāhmaṇas (AB 7–8, project 11) keep `נֹסַח`, where it means the powerful formulation. The introductions tell the road from the one to the other (in full: `22-בריהדארניקה-אופנישד/translation--head.rtl.md`; in short: the first introduction of each Upaniṣad).
- **Form:** always vocalized; no article, masculine: `אני בְּרַהְמַן`, `בְּרַהְמַן הזה`, `בְּרַהְמַן העליון`. Prefixes: `בִּבְרַהְמַן`, `לִבְרַהְמַן`, `כִּבְרַהְמַן`, `וּבְרַהְמַן`, `מִבְּרַהְמַן`, `שֶׁבְּרַהְמַן`.
- **Never confuse** with *Brahmā* `בְּרַהְמָא` (the god, masculine) and *brāhmaṇa* `בְּרַהְמִין` (the priest).

| Sanskrit | Hebrew in the Upaniṣads | (was) |
|---|---|---|
| *ahaṃ brahmāsmi* | `אני בְּרַהְמַן` | `אני הנֹּסַח` |
| *brahmaloka* | `עולם בְּרַהְמַן` | `עולם הנֹּסַח` |
| *brahmavid*, *brahmavidyā* | `יודע־בְּרַהְמַן`, `ידיעת־בְּרַהְמַן` | `…־הנֹּסַח` |
| *brahmacārin*, *brahmacarya* | `תלמיד־בְּרַהְמַן`, `הליכה־בִּבְרַהְמַן` | `תלמיד־הנֹּסַח`, `הליכה־בנֹּסַח` |
| *brahmavarcasa* | `זוהר־בְּרַהְמַן` | `זוהר־הנֹּסַח` |
| *brahmán* (m., the overseeing priest) | `כוהן־בְּרַהְמַן` | `כוהן־הנֹּסַח` |
| *brahmiṣṭha*, *brahmodya*, *brahmagavī* | `הגדול בִּבְרַהְמַן`, `ויכוח על בְּרַהְמַן`, `פרות־בְּרַהְמַן` | |
| *brahmavādin*, *brahmarṣi*, *brahmaniṣṭha* | `אומרי־בְּרַהְמַן`, `חוזי־בְּרַהְמַן`, `עומד בִּבְרַהְמַן` | |
| *brahman* / *kṣatra* (BAU 1.4.11–15, 2.4.6, KU1 2.25a, PRU 2.6b) | `בְּרַהְמַן` / `השלטון` | `הנֹּסַח` / `השלטון` |
- **The exception:** a verse of the older Veda quoted inside an Upaniṣad, where the word is still the poet's: SVU 2.5a (= RV 10.13.1), 2.7a `הנֹּסַח הקדמון`, with a note.
- Not the same word: `נוסח` for a formula to be spoken (√*mantray*, BAU 6.4.5a, 6a, 28a) stays.

### 11.57 RV 5.1–5.6 (Book 5, translator 1 = part 1; merged 2026-12-23)
- **F18 fixed** (§8): `רענון למשבחים הבא!`. First copies: 5.6.7a = 5.10.5a `השלהבות ההן שלך, אַגְנִי,`; 5.2.11b = 5.29.15d `כמו מרכבה, חכם, טוב־מלאכה, חישלתי.`
- Atri `אַטְרִי`, *atrivát* `כמו אַטְרִי`; Gaviṣṭhira `גַוִישְׁתִירָה`. 5.3.1–3: the identifications as 2.1.3–4 (`אתה וַרוּנָה` …). 5.2: the riddle's names only in the notes; *yū́pa* `עמוד הזבח`, Śunaḥśepa as AB 7.17.
- √*ji*: an enemy, a battle `ניצח` / a prize, booty `זכה ב־`; √*aj* `נהג` (a herd) / `גירש`; √*van* against a person `זכה נגד`; *hí* + imperative `הרי`; *ā́gas* `אשמה`, *énas* `עוון`.
- New: *puruniṣṭhá* `בולט־בין־רבים`; *mārjālyà* `הראוי־למירוק`; *bhándiṣṭha* `המזהיר ביותר`; *bhānumánt* `בעל־הזיו`; *péṣī* `אומנת (?)`; *máhiṣī* `המלכה־הָרָאשִׁית`; *vás* / *vasatí* `מקום־הלינה`; *níndya* `ראוי־לגינוי`; √*nikṣ* `חורר`; *svāná* `רעש`; *paribā́dh* `הלוחצת־מסביב`; *svàrvant* `בעל־האור`; *tuvigrī́va* `עצום־הצוואר`; *aśatrú* `בלי אויב`; *barhíṣmant* `בעל־מצע־העשב`; *anukthá* `חסר־האמירה`; *dvayá* `כפילות`; *pr̥tsutí* `התגרות־המאבק`; *mádhuhastya* `שדבש בידו`; *vayovŕ̥dh* `מגדיל־המרץ`; *raghudrú* `קל־הריצה`; *pánīyas* `מעורר־ההתפעלות יותר`; *āśváśvya* `שפע־הסוסים־המהירים`.
- Recorded: √*śrī* / √*pr̥c* `ערבב`; *marjayanta* transitive / reflexive (7.39.3b). *kīrí* / *kīrín* `דל` (§11.67); *aratí* `סוכן` at 5.2.1d.
- Review (reviewer 1; 17 `>` lines): *ásta* `המשכן`; *prá* √*vac* `הכריז`; *prá* √*as* `(היה) בראש` (`עודף` is √*ric*'s); *sám* √*i* 2 `קיבץ יחד`; *pátvan* `התעופפות`. For the consistency pass: *kīrí* `הדל (?)` (7.21.8a) / `מזמר` (7.97.10c, 7.98.7c, 7.100.4c, 2.12.6b, *kīrín* 5.4.10a); *prá* √*vac* `נאמר` (7.58.6a, 4.32.10a).

### 11.58 RV 5.7–5.17 (Book 5, translator 1 = part 2; merged 2026-12-23)
- **F19 fixed** (§8): `וֶהֱיֵה לנו במאבקים לגדילה!`. First copy: 5.9.7b = 5.23.2b `את העושר, (אתה) בעל־העוז, הבא!`.
- *r̥tá* `סדר` in every case (5.12, seven times), *ánr̥ta* `אי־הסדר`; *r̥tupā́* `שומר־העונה` (√*pā* "protect", 5.12.3c) / `שותה־בעונה` (3.20.4b, 4.34.7c); √*sap* `שירת`; √*mī* `השמיד` / `הפר`; √*śubh* tr. `ייפה` / `התנאה`; √*rī* `זרם` / caus. `הזרים`; *dharúṇa* `בסיס`, *dhárman* `יסוד`; pl. *tanvàḥ* `הגופים` (never `הגופות`).
- New: *svéda* `זיעה`; √*dā* 2 "mow" `קצר`; *svájenya* `המולד־משלו (?)`; *svā́dana* `המטעים`; *ástatāti* `מקום־משכן`; *híriśmaśru* `זהוב־הזקן`; *suṣū́* `קלת־הלידה`; *ápr̥ṇant* `שאינו ממלא`; *br̥hátketu* `רם־המשואה`; *ratnadhā́tama* `מעמיד־האוצרות ביותר`; *suyáj* `טוב־הזובח`; *ghr̥taśrī́* `שתפארתו חמאה מזוקקת`; *dharṇasí* `המחזיק־מעמד`; *tvíṣi* `התלקחות`; *urujráyas* `רחב־השטח`; *codayánmati* `מדרבן־רעיון`; *dágdhar* `שורף`; *dhūmín* `עשן`; √*tur* `עבר על`; *áśvarādhas* `שמתתו סוסים`; *vibhvāsáha* `הגובר על הגדולים (?)`; *ásammr̥ṣṭa* `לא־ממורק`; *sādhuyā́* `כראוי`; √*dhūrv* `הרע`; √*r̥jūy* `נהג ביושר`; *ghr̥táprasatta* `היושב בחמאה מזוקקת`; *aṃhoyú* `מרחיק־המצוקה`; *saṃvát* `חבל־ארץ`; *dógha* `חליבה`; *vr̥ddháśocis* `שבערתו גדלה`; *tuviṣván* `רב־השאון`; *citráśocis* `מבהיק־הבערה`; √*dham* `נפח`, *dhmā́tar* `נַפָּח`.
- Recorded collisions: *tuviṣván* / *tuviṣvaṇás* `רב־השאון`; √*tur* / √*tr̥̄* `עבר`; √*rī* / √*sr̥* `זרם`. AB 7.6.3c, a quotation of RV 5.8.3a, now has its Hebrew.
- Review (reviewer 2; 5 `>` lines): *cittá* by sense `הבנה` (5.7.9d) / `כוונות` (7.59.8b); *pári* √*bhū* `הקיף` (*paribhū́* `סובב`); *bódhati tmánā* `מתעורר מעצמו` (2.25.2b); a locative singular is written so that it does not read as an address (`ברב־השאון`).

### 11.59 RV 5.18–5.28 (Book 5, translator 1 = part 3; merged 2026-12-23)
- 5.19 stays a riddle (no solution in the lines); the Anukramaṇī's poets made of the hymns' words (Vavri, Sasa, Viśvavārā, Vasūyu) stay words in the line. Aśvamedha is a donor, never the sacrifice. *máhiṣī* `המלכה־הָרָאשִׁית` (5.25.7c).
- First copies: 5.20.3a = 5.26.4c; 5.22.2a–d = 5.26.7a, 7c, 8a, 8b. 5.23.1c drops the `(מושל)` of 4.7.4b (the verb stands in the next line; listed by `verify`).
- New: *mr̥ktávāhas* `שרכבו נפגע`; *dīrghā́yuśocis* `שבערתו ארוכת־חיים`; *aśvadāvan* `נותן־הסוסים`; *niṣkágrīva* `שענק בצווארו`; *vā́jajaṭhara* `שהפרס בבטנו`; *anyávrata* `בעל־תקנה־אחרת`; *abhímāti* `התנכלות`; *súsaṃśita* `מושחז־היטב`; *śravā́yya* `הראוי־להישמע`; √*pan* caus. `עורר התפעלות`; *mandrátama* `המשמח ביותר`; *devávyacastama* `המרווח לאלים ביותר`; *cikitvínmanas* `שמחשבתו מבחינה`; *dámpati* `בעל־הבית`; *prāsáh* `התגברות`; *varūthyà* `בעל־מגן`; *vásuśravas* `שתהילתו טובה`; *śociṣṭha* `הבוער ביותר`; *r̥ṣú* `להבה (?)`; *tuvíbrahman* `רב־נוסח`; *atū́rta* `שלא עברו עליו`; *śrāvayátpati* `המשמיע את (שם) אדונו`; *rocís* `זוהר`; *sahasrajít* `הזוכה באלף`; *hotravā́h* `מוביל־הנסכים`; *ánasvant* `שעגלה עמו`; *paruṣá* `מנומר`; *tryā̀śir* `משולש־העירוב`; *śatadā́van* `נותן־המאה`; *jāspatyá* `אדנות־המשפחה`; *viśvávāra* `בעל כל המבחר`.
- Splits: √*naś* 1 `הַגַּע` (5.24.2b) / `השיג`. Open: 5.19.1a, 5.19.5 (hapaxes); 5.27.3 "the ninth" and Trasadasyu.
- Review (reviewer 3; 14 `>` lines): *śatā́* pl. `מאות`; √*kā* `השתוקק`; 5.25.1c the son is the subject; *me … sūráye* `הנדבן שלי` (5.27.4). The renderings of the hapaxes of 5.19.5 are those of the review table in `23-ריגוודה-ספר-ה/project.md`.

### 11.60 RV 5.29–5.34 (Book 5, translator 1 = part 4; merged 2026-12-23)
- Names by hand (no rows): Gaurivīti `גָּאוּרִיוִיטִי`, Babhru `בַּבְּהְרוּ` (the poet of 5.30, beside *babhrú* `חום`), Dhvanya `דְהְוַנְיָה`, Cyavatāna `צְ'יַוַטָאנָה`, Saṃvaraṇa `סַמְוַרַנָה`, Śatri `שַׁטְרִי`; patronymics `בן …` (`בן פּוּרוּקוּטְסָה`, `בן גִּירִיקְשִׁיט`, `בן מַרוּטָאשְׁוָה`, `בן לַקְשְׁמַנָה`, `בן אַגְנִיוֵשָׁה`), as 7.19.3c.
- 5.29.10c *anā́s* `חסרי־הפה` ("mouthless", with *mr̥dhrávāc* beside it; "noseless" in the note); 5.29.10d = 5.32.8d *duryoṇé* `בבית (?)`; 5.34.4 Indra killed the man's father, mother, brother (*kílbiṣa* `עוולה`; not `עוון`, `אשמה`). Speakers are named only in the notes (5.30.8, 5.31.9).
- A nominative `אִינְדְּרָה` between two commas is heard as a vocative: set it beside its verb.
- New: *áparīta* `שאין להקיפו`; *sukháratha* `שמרכבתו נוחה`; *sárvasena* `שכל הצבא שלו`; *amená* `חסר־אישה`; *jánivant* `בעל־בת־זוג`; *śáktīvant* `בעל־הכושר`; *dā́nucitra* `מבהיק־נטף`; *vŕ̥ṣaprabharman* `שהבאתו פר`; *katpayá* `מתנפח (?)`; *asūryá* `חסר־שמש`; *asinvá* `שאינו שבע`; *abrahmátā* `חוסר־נוסח`; *ahiśuṣma* `שסערו נחש`; *tuvimaghá* `עצום־השפע`; *ájātaśatru* `שלא נולד לו אויב`; *mahā́vadha* `גדול־נשק־הקטל`; *sudhána* `טוב־ההון`; *viśváśardhas* `שכל הגדוד לו`; *vibhī́ṣaṇa* `מבעית`; *cakramāsajá* `מחבר־הגלגל (?)`; *bhogá* `פיתול`; √*vaś* `חפץ`; √*grabh* `תפס`.
- Review (reviewer 4; 15 `>` lines): 5.30.8 Indra twirls the head; √*sthā* + a chariot `עמד על` (for the consistency pass: `עלה על` in 2.12.8c, 2.23.3b); jussives that read as a past are vocalized (`יֵדַע`, `וְיִשְׁמַע`).

### 11.61 RV 5.35–5.42 (Book 5, translator 2 = part 5; merged 2026-12-23)
- **F20, F21–F21d fixed** (§8). First copies for part 6: 5.42.16cd = 43.15cd `כל אֵל ואֵל קל־קריאה יהיה לי; / אל תשים אותנו האם הארץ ברצון רע!`; 5.42.17a = 43.16a `ב(מקום) רחב, אֵלִים, בבלי־מעצור, נהיה נא!`.
- 5.40.5–9: √*vyadh* `נקב`, *āsurá* `בן האַסוּרָה`, *ápavrata* `נוגד־התקנה` (said of the darkness); "eclipse" only as the commentators' word in the notes. 5.42.9–10: no √*śap*, no ארר.
- Names by hand: Śrutaratha `שְׁרוּטַרַתְהָה`, Kaṇva `קַנְוָה`, Āptya `אָאפְּטְיָה`.
- New: *vŕ̥ṣantama* `הפר ביותר`; *vŕ̥ṣajūti* `בהמרצת־פר`; *ābhū́* `העומד־ליד`; *svákṣatra* `בעל שלטון משלו`; √*amitray* `נהג כמי שאינו בן־רעות`; *puroyā́van* `הנוסע־בראש`; *sayā́van* `הנוסע־יחד`; *dhanvacará* `הנודד־במדבר`; *vŕ̥ṣaratha* `שמרכבתו פר`; *duvoyā́* `בפאר`; *góṣakhi* `שחברותיו פרות`; *satvaná* `אביר`; *mehánā* `בזרם`; *ketasáp* `המשרת את הכוונה`; *ubhayāhastí* `בשתי הידיים`; *ditsú* `חפץ־נתינה`; *ákūpāra* `שאין לו גבול (?)`; √*muh* `התבלבל`; *irasyā́* `קנאה`; *éṣa* `בקשה`; *rathayúj* `רותם־המרכבה`; *poṣyā́vant* `בעל־השגשוג`; *svaítu* `ההולך מעצמו`; *vr̥kṣákeśa* `שעצים שערו`; *candrā́gra* `שהבהיר בראשו`; *áchokti* `אמירה־אליהם`; *práśravas* `שתהילתו בראש`; *upamātiváni* `הזוכה־בפנייה (?)`; *átūrtapanthā* `שלא עברו על דרכו`; *visarmán* `זרימה־לכל־עבר`; *sviṣú*, *sudhánvan* `טוב־חץ`, `טוב־קשת`; *udanimánt*, *abdimánt* `בעל־מים`, `בעל־עננים`.
- Collisions recorded: *jarā́* / *jarás* / *jarimán* `זקנה`; *satvaná* / *sátvan* `אביר`; √*vip* / √*rej* `רעד`; *mehánā* / *dhā́rā* `בזרם`.
- Review (reviewer 5; 14 `>` lines): *túj* `נדחק קדימה` (4.1.3f) also in 5.41.9a; a dative "for me" is not a possessive (5.41.15a). For the consistency pass, in the older books: 7.31.8b *sayā́van* → `הנוסעת־יחד`; 7.98.4c *vŕ̥t* → `פלוגה` (Books 4, 5); 2.34.14c vocalize `לַחָסוּת`.

### 11.62 RV 5.43–5.51 (Book 5, translator 2 = part 6; merged 2026-12-23)
- **F22, F22b fixed** (§8). First copy: 5.43.11a = 5.76.4c `אלינו, מן השמים, מן ההר הרם,`. *svastí* `שלום` / `לשלום` / `בשלום` (5.51.11–15).
- 5.44: literal, solved nowhere; in 44.10–13 a word with a clear sense is translated, an opaque one transliterated with `(?)` (`סַדְהְרִי`, `אַוַטְסָארָה`, `בָּאהוּוְרִקְטָה`, `טַרְיָה`, `קְרַוַנָה`). √*gr̥* perfect `ער`.
- New: *tridhā́tuśr̥ṅga* `משולש־הקרניים`; *sādádyoni* `היושב־ברחם`; *āṇí* `פין`; √*(ś)cand* `זהר`; *jyeṣṭhátāti* `בכירות`; *áriṣṭagātu* `שנתיבו לא ניזוק`; *abhī́śu* `מושכה`; *pravaṇá* `מדרון`; *yādŕ̥ś … tādŕ̥ś* `כפי ש … כזה`; *udáñcana* `דלי`; *nyòkas* `שוכן־מעון`; *hástayata* `מרוסנת־היד`; *saptā́śva* `בעל שבעת הסוסים`; *trā́man* `חילוץ`; *divikṣayá* `השוכן־בשמים`; *devápatnī* `שבעליהן אֵלִים`; *cáturanīka* `בעל ארבעת הפנים`; *puruṣatvátā* `אנושיות`; *purubhuj* `רב־הסעודה`; *sacathyà* `ליווי`; *patheṣṭhā́* `העומד־בדרך`; *ráthaspáti* `אדון־המרכבה`; *sárvagaṇa* `שכל להקתו עמו`; *sajū́s* `יחד עם`; *anarváṇa* `שאין לו מתקיף`.
- Splits: *yamī́* `תאומה` / the name; *ádhi* √*i* `למד`; √*iṣ* of rivers `מתרענן`; *āvŕ̥t* `פנייה שוב` / `תור`. Collisions: √*arthay* / √*r̥j* `כיוון`; *suśévya* / *suśéva* `חביב`; *táru* / *vanín* `עץ`.
- Review (reviewer 6; 12 `>` lines). For the consistency pass, in the older books: 4.33.10d √*kṣemay* → `כמבקשי־מנוחה` (`שלום` is *svastí*'s); *śávasā* `בעצמה` → plene `בעוצמה` (≈ 20 lines of Books 7, 2, 3, 4: it can read "by herself").

### 11.63 RV 5.52–5.56 (Book 5, translator 3 = part 7; merged 2026-12-23)
- **F23 fixed** (§8). **The Marut cycle's words, binding for 5.57–5.61 and 5.87:** *śíprā* pl. on the head `שָׂפוֹת` (always vocalized; a footnote says "visors"); *vā́śī* `גרזן`; *pŕ̥ṣatī* `המנומרות`; *kilāsī́* `בעלות־הכתמים`; *éta* / *énī* `ססגוני`; *párijri* `הרץ־סביב`; *syandrá* `שועט`; *parvatacyút* `מסיע־ההרים`; *vrā́ta* `חבורה`; *yā́man* `מסע`, *yā́ma* `נסיעה`; *svábhānu* `בעל זיו משלו`; *tveṣá* `סוער`, *tvíṣ* `התלקחות`, *vā́tatviṣ* `שהתלקחותו רוח`; *áma* `הסתערות`; *śíkvas* `מסוגל`; *purīṣín* `בעל־הלחות`; *udanyú* `שוחר־המים`; √*svar* `הדהד`; *kabandhín* `בעל־החביות` (*kávandha* `חבית`, 5.85.3); *mahitvaná* `גודל`; *rodasī́* the goddess `רוֹדַסִי`; *rudrā́ḥ* pl. `הרוּדְרָה`, in addresses too.
- 5.52.10 the four "ways"; 5.54.9 `מורדות` at the head of all four pādas; 5.56.3 *mīḷhúṣmatī* `בעלת־גומל`. Rivers of 5.53.9: `רַסָה, אַנִיטַבְּהָא, קוּבְּהָא, קְרוּמוּ, סִינְדְהוּ, סַרַיוּ`; Tiṣya `טִישְׁיָה`.
- New: *dhr̥ṣadvín* `מעיז`; *ásāmiśavas* `שעוצמתו אינה חצויה`; *satyáśavas* `שעוצמתו אמת`; *r̥ṣṭívidyut* `שברקיו כידונים`; *chandastúbh* `מפזם במשקל`; *gharmastúbh* `מפזם כמו החלב החם`; *yā́maśruta* `מפורסם־במסעו`; *bandhveṣá* `בקשת הקרבה`; *sudevá* `טוב־הָאֵלִים`; *pr̥ṣṭhayájvan* `זובח־על־הגב`; *dyumnáśravas* `שתהילתו הדר`; *vidyúnmahas* `שרוממותו ברק`; *áśmadidyu* `שרומחו צור`; *hrādunīvŕ̥t* `מגלגל־הברד`; *údojas* `מתרומם־החוסן`; *ágr̥bhītaśocis* `שבערתו לא נתפסת`; *arṇasá* `גועש`; *kapanā́* `זחל`; *grāmajít* `מנצח־מחנות`; *sábharas* `נושא־משא־יחד`; *svàrṇar* `גבר־האור`; *agníbhrājas* `שהבזקו אַגְנִי`; *píppala* `פרי`; *sā́mavipra* `נלהב־בנעימה`; *śruṣṭimánt* `בעל־משמעת`; *sadyáūti* `שסיועו מיידי`; *didr̥kṣéṇya* `שחפצים לראותו`; *bhīmásaṃdr̥ś* `נורא־המראה`; *bhīmayú* `מטיל־מורא`; *ŕ̥kṣa* `דוב`; *durdhúr* `שרע לו המוט`; *ratheśúbh* `שנויו במרכבה`; *panasyú* `שוחר־הערצה`.
- Splits by sense: √*ram* `הרגיע` / `השהה`; √*śrath* middle `התרופף` / `התיר`; *párvata* `הסלעי` / `הר`; *áma* `הסתערות` / `אימה`. Collisions kept (review 7; 5 `>` lines): *áma* / *sámr̥ti* `הסתערות`; *tvíṣ* / *tvíṣi* `התלקחות`; *kabandhín* / *kóśa* `חבית`; *vr̥jána* / *vrā́ta* `חבורה`; *aktú* / *śárvarī* `לילה`; *vā́śī* / *paraśú* / *svádhiti* `גרזן`.

### 11.64 RV 5.57–5.64 (Book 5, translator 3 = part 8; merged 2026-12-23)
- **F24–F24d fixed** (§8). 5.61: *śáśīyasī* a word (`מתמידה יותר`; 4.32.3a `הרב יותר`, a split by sense), *bruve* passive (5.61.8b); the later legend of the marriage only in the note. 5.64.7b words, not a patron's name.
- Names by hand: Śyāva `שְׁיָאוָה`, Vaidadaśvi `בן וִידַדַשְׁוָה`, Taranta `טַרַנְטָה`, Dārbhya `בן דַּרְבְּהָה`, Arcanānas `אַרְצַ'נָאנַס`.
- Maruts: *vā́śīmant* `בעל־גרזן`; *pŕ̥śnimātar* `שאימו פְּרִשְׁנִי`; *piśáṅgāśva* `שסוסיו אדמונים`; *aruṇā́śva* `שסוסיו אדומים`; *prátvakṣas* `רב־החיל`; *purudrapsá* `רב־הטיפות`; *añjimánt* `בעל־הקישוטים`; *tveṣásaṃdr̥ś* `סוער־המראה`; *satyaśrút* `שומע־האמת`; *br̥hádgiri* `שהריו רמים`; *āśvàśva* `מהיר־סוסים`; *khā́dihasta* `שצמידים בידיו`; *dhúnivrata* `שתקנתו שאגה` (also 5.87.1e); *udavāhá* `מוביל־המים`; *muṣṭihán* `המכה באגרוף`; *bāhújūta* `מומרץ־הזרועות`; *rábhiṣṭha* `הפראי ביותר`; *ajyeṣṭhá*, *ákaniṣṭha*, *ámadhyama* `שאין בו בכיר / קטן ביותר / אמצעי`; *nabhanú* `מבוע`; √*mā* 2 `המה`; *vará* `חתן`; *códa* `דורבן`; *kathám* `כיצד`; *arādhás* `חסר־המתת`; *vaíradeya* `תשלום־הדמים`; √*rap* `מלמל`.
- Mitra and Varuṇa: *yatáraśmi* `מרוסן־המיתרים`; *dhr̥tádakṣa* `מחזיק־הכשרון`; *ákravihasta* `שידו בלי דם`; *híraṇyanirṇij* `לבוש־זהב`; *áyasthūṇa* `שעמודו מתכת`; *sahásrasthūṇa* `בעל אלף העמודים`; *aśvā́janī* `שוט־סוסים`; *tílvila* `פורה`; *báṃhiṣṭha* `הצפוף ביותר`; *ádhigartya* `אשר על הכס`; *tanyú* `רועם`; *áhiṃsāna* `שאינו פוגע`; *devákṣatra* `שלטון־הָאֵלִים`; *rúśadgav* `שפרותיו זוהרות`.
- Collisions: *syandrá* / *tū́rṇi* `שועט`; *vr̥ṣṭí* / *varṣá* `גשם`; *aruṇá* / *róhita* `אדום`. `שמש` is masculine as *sū́rya*. A bare vocative `עזים` reads "goats": `(אתם) העזים`.
- Review (reviewer 8; 6 `>` lines). For the consistency pass, in the older books: 4.19.7a *nabhanú* → `מבועים`; 4.41.4b the vocative `עזים`.

### 11.65 RV 5.65–5.77 (Book 5, translator 3 = part 9; merged 2026-12-23)
- **F25, F26–F26b, F27 fixed** (§8). *ví* √*ven* `ערג הרחק` (5.31.2a, 5.36.4d). 5.72.1c = 2c `שְׁבוּ …`, 3c `יֵשְׁבוּ …` (*sadatām* is 3rd dual: `verify` lists the difference). √*bhuj* 2 "pay for" `נשלם` (5.70.4b, 7.52.2c, 7.88.6c) / `ניזון`.
- Names by hand: Paura `פַּאוּרָה` (the puns of 5.74.4 only in the note), Dhiṣaṇā pl. `הדְּהִישַׁנוֹת`.
- Mitra and Varuṇa: *śréṣṭhavarcas* `שזוהרו מעולה`; *cetúna* `קשב`; *prá* √*tūrv* `גבר קדימה`; *sapráthastama* `הנרחב ביותר`; *tvóti* `נעזר בך`; *gopīthá* `משמר`; *r̥tápeśas* `שעיטורו סדר`; *ávihruta* `בלתי מעוקם`; *pūtádakṣas* `שכשרונו טהור` (*dákṣa* is always `כשרון`); *śravaeṣá* `בקשת התהילה`; *jrayasāná* `מתפשט`; *īyacakṣas* `שעינו נוסעת`; *bahupā́yya* `השומר על רבים`; *báṭ* `נכון` (also 5.84.1a); *máhikṣatra* `ששלטונו גדול`; *vr̥ṣṭídyav* `ששמיו גשם`; *rītyàp* `שמימיו זורמים`; *dā́numant* `בעל־הנטף`; *purūrú* `לרוחב רב`; *adruhvan* `שאינו משקר`; *sutrātrá* `מחלץ טוב`; *ádbhutakratu* `שרצונו נפלא`; *tánas* `צאצא`.
- The Aśvins: *purubhū́tama* `המרובה ביותר`; *dáṃsas* `מעשה־פלא`; *varasyā́* `בקשת המבחר`; *tuvíṣṭama* `העצום ביותר`; *ātáp* `להט`; *cétas* `קשב`; *yayí* `נוסע`; *saṃtaní* `המולה`; *madhūyú* `שוחר־הדבש`; *yāmahū́tama* `הנקרא־למסע ביותר`; *mr̥ḷayáttama* `הרחמן ביותר`; *kú* `איפה`; *gr̥bhītátāti* `אחיזה`; *carkr̥tí* `הזכרה`; *kárhi cid* `מתי שלא יהיה`; *pŕ̥c* `מזיגה`; *vasuvā́hana* `מוביל־הטוב`; *híraṇyavartani* `שמסלולו זהב`; *suṣumná* `טוב־החסד`; *bodhínmanas* `שמחשבתו ערה`; *rúśatpaśu* `שבהמותיו זוהרות`; *saṃgavá* `שעת איסוף־הפרות`; *sāyám* `בערב`; *vánīyas* `הזוכה יותר`; *híraṇyatvac* `שעורו זהב`; *mádhuvarṇa* `שצבעו דבש`; *vā́taraṃhas* `שמרוצתו רוח`; *ánūrdhvabhās* `שזיוו אינו זקוף`.
- Splits: *samyáñc* adverb `במשותף`; *gŕ̥dhra* `חמדן` / `עיט`. Collisions: *ātáp* / *tápas* `להט`; *gr̥há* / *duroṇá* `בית`; *cetúna* / *cétas* `קשב`.
- Review (reviewer 9; 4 `>` lines). For the consistency pass, in the older books: 4.3.13d *mā́ … bhujema* `ניזון` → "pay for" (`נשלם`).

### 11.66 RV 5.78–5.87 (Book 5, translator 3 = part 10; merged 2026-12-23)
- **F28–F30 fixed** (§8). 5.78.7–8 share the Hebrew of BAU 6.4.23 where the words agree; 5.81.1 = SVU 2.4. 5.85: √*śrath* visible three times (`מַתִּירִים` 4d, `הַתֵּר` 7d, `מוּתָּרִים` 8c); no confession, no forgiveness: a request to be untied. 5.79.6a is feminine (Dawn) against 4.32.12c (listed by `verify`).
- Names by hand: Sunītha `סוּנִיטְהָה`, Śaucadratha `בן שׁוּצַ'דְרַתְהָה`, Vāyya `בן וַיְיָה`; *aryamyà* `איש־אַרְיַמַן`, *mitryà* `איש־מִיטְרָה`.
- New, 5.78–82: *hariṇá* `צבי`; *r̥bī́sa* `נקיק`; *ákṣata* `בלי פגע`; *dáśamāsya* `בן עשרת החודשים`; *ābharádvasu* `מביא־הטוב`; *dā́manvant* `בעל־מתנות`; *surātí* `טוב־ההענקה`; *maghátti* `נתינת־שפע`; *gavyá* `של פרות`; *dyutádyāman* `זוהר־המסע`; *aruṇápsu* `אדום־המראה`; *br̥hadrathá* `שמרכבתו רמה`; *áprāyu* `שאינו סר`; *vyènī* `מגוונת`; *ubhayátas* `משני הצדדים`; *sarvadhā́tama* `המעמיד הכל ביותר`; *duṣvápnya* `חלום רע`; *satyásava* `שהאצתו אמת`.
- New, 5.83–87: *vŕ̥ṣṇyāvant* `בעל כוח־הפר`; *káśā* `שוט`; *stanátha*, *stanayitnú* `רעם`; *írā* `מזון`; *nipādá* `עמק`; *suprapāṇá* `שתייה טובה`; *khidrá* `משא`; √*heṣ* `צהל`; *nīcī́nabāra* `שפתחו מטה`; √*rip* `רימה`; *dī́v* `משחק`; *dā́ru* `עץ`; *adábha* `שאין להונותו`; *sukhādí* `טוב־הצמידים`; *suśúkvan* `בוער`; *svávidyut* `שברקו משלו`; *víṣpardhas* `מתחרה`; *vímahas* `רב־הרוממות`; *sthā́raśman* `שמיתריו איתנים`; *vr̥ddháśavas* `שעוצמתו גדלה`; *adveṣás* `בלי שנאה`; *durdhártu* `שקשה לעצור אותו`.
- Splits by sense: *ví* √*hā* `נפער` / *úd* √*hā* `קם`; √*añc* `כופף` / `שאב`; √*kr̥ṣ* `משך` / `חרש`; √*gr̥bhāy* `אחז` / `קיבל` / `תפס`; *ví* √*han* `הכה לגזרים` / `הכה לרווחה`. Collisions: *dā́ru* / *vr̥kṣá* `עץ`.
- Review (reviewer 10; 6 `>` lines): a vocative "you" to the Earth is `(אַתְּ)`, vocalized; *saṃdŕ̥ś* `ראייה`; *daṃsánā* `נפלאות־המעשה`. 5.81.1 keeps SVU 2.4's `הגדול` (*br̥hatáḥ*) and `יודע הדרכים` (*vayunāvíd*). Splits by sense: *mitryá*, *śithirá*, *ámavant* (the review table).

### 11.67 Consistency pass over the five books (Round 11 run 1; merged 2026-12-23; table in `23-ריגוודה-ספר-ה/project.md`)
- 81 `>` lines in Book 5 (9 in wording), 60 in Books 7, 2, 3, 4. **Binding from now on:** *kīrí* / *kīrín* `דל` ("poor, mere": Geldner, Monier-Williams' supplement, Jamison, against Grassmann's "singer"; only 5.52.12b `מזמר`); *śávas* `עוצמה`, plene in every form; *prá* √*vac*, *prá* √*brū* `הכריז`; *ā́* √*sthā* + a chariot `עמד על`; √*kṣemay* `ביקש מנוחה`; *nabhanú* `מבוע`; *vŕ̥t* `פלוגה`; *sayā́van* `הנוסע־יחד`; *práti* √*muc* middle `עטה`; √*rā* `העניק`; the sun masculine (*sū́rya*).
- Vocalized in every occurrence: the prohibitive `אַל` (Book 5; the older books still have 53 bare ones), imperatives that read as a past (`הָבֵא` "bring" / "the next one": so F18 is written `רענון למשבחים הָבֵא!`), `לַחָסוּת`.
- **Left for the harmonization** (all done on 2026-12-23: §11.69)**:** *bráhmaṇas páti* `אדון הנוסח` in 7.41.1c, 7.44.1c, 7.97.3b, 9a against the name `בְּרַהְמַנַסְפַּתִי`; 2.28.9b √*bhuj* ("pay for", with 4.3.13d, 5.70.4b, 7.52.2c, 7.88.6c); the bare `אל`; the feminine sun in 2.24.9d, 4.25.4b, 7.104.24d.

### 11.68 The Chāndogya Upaniṣad, by part (Round 11 run 5; each part's full tables: `24-צהאנדוגיה-אופנישד/notes--<KEY>.md`)
- **CHU1 (translator T1; merged 2026-12-23).** §5.12 confirmed. *upavyākhyāna* `פירוש`; *gati* `יעד` (*parāyaṇa* `היעד האחרון`; BAU 4.3.32d `מטרה`: a split); √*ṛdh* `הצליח`, *samṛddhi* `הצלחה` (one root for 1.1.8); *anujñā* `הסכמה`; *praṇava* `הֶמְיַת האוֹם`, *pra-√nu* `המה`; *mukhya* `שבפה`; *ākhaṇa* `מטרה`; *parovarīyas* `רחב מן הרחב`;
  *bhūman* `שפע`; *anvāyatta* `קשור ל־`; *stobha* `קריאת־שיר`; *anirukta* `שלא נאמר במפורש`; *svarga loka* `עולם האור`; *kuśala* `מיומן`; *ucchiṣṭa* `שיריים`; the syllables `אוּד־גִּי־תַה`, `"סָא"`, `"אַמַה"`; `– כך בעניין הנפש.` / `ועתה – בעניין האֵלִים:`; `לו נחלב הדיבור ונותן את חֲלָבוֹ, את חֲלֵב הדיבור;`.
  **GRETIL and TITUS share slips** (one e-text behind both): DCS, Hume and the commentary's lemmata catch them. Tool: `כְּפָר` "village" is licensed by *grāma*.
- **CHU2 (T1; merged 2026-12-23).** The frames of the fivefold and sevenfold chant and of the ten melodies as in its notes (`מי שיודע כך את X הזאת, ארוגה בY –`); *svara* / *ūṣman* / *sparśa* `קולות (התנועות)` / `נשיפות (השורקים)` / `מגעים (הסותמים)`; *megha* / *abhra* `עב` / `ענן`; *dharmaskandha* `ענפי המשפט`; the melodies transcribed
  (*gāyatra* `הגָּאיַטְרָה`), the verses *śakvaryaḥ*, *revatyaḥ* `פסוקי הX`; *majjan* `מוח־העצם`. Base slips: 2.3.2a (*varṣati hāsmai* missing), 2.2.3a.
- **CHU3 (T1; merged 2026-12-23).** The honey (3.1–3.5), the nectars (3.6–3.10), the openings (3.13), the refuges (3.15), the quarters (3.18) as in its notes. *tajjalān* transcribed `"טַגַּ'לָאן"` (the crux in the note); *kośa* `ארגז`; *pāda* `רבע`; *caturthaḥ pādaḥ* `רבע אחד מארבעת רבעיו`; *amṛta* `אלמוות` (the nectar too); *śrī* `תפארת`; *upa-√tap* `הציק`.
  Base slips: 3.11.2a *nimumloca*, 3.11.6b (doubled), 3.12.9c *pūrṇām*. The lineage 3.11.4 (= 8.15.1): `בְּרַהְמָא`, then `בְּרַהְמַן`.
- **CHU4 (T1; merged 2026-12-23).** 4.15.5 the first copy of the road of light; 4.15.1 `האָדָם הזה הנראה בעין – זו הנפש," אמר;` / `"זה האלמוות, אין־הפחד; זה בְּרַהְמַן."`; the quarters `'בעל־בהירות'` … (notes); *sayugvan* `בעל־העגלה`, *kṛta* `ההטלה השלמה`, *gotra* `בית־אב`, *vāmanī* `מוביל־הטוב`, *mānava* / *amānava* `בן־אנוש` / `שאינו בן־אנוש`; *upasad* `ימי־ההתקרבות` (as BAU 6.3.1a; 3.17.2a changed);
  *antavelā* `שעת הסוף` (3.17.6c). Its notes end with a list of what CHU1–4 fixed for CHU5–8.
- **CHU5 (T1; merged 2026-12-23).** BAU 6.1–6.3 copied; the table of differences in its notes. *saṃpāta* `הנותר`; *ātman vaiśvānara* `הנפש וַאישְׁוָנָרָה`, its six names in single quotes, repeated in 5.18.2; *cakṣus* `העין` where it is a limb (5.13, 5.18). 5.10.5a: *yathetam* missing in GRETIL.
- **CHU6 (T1; merged 2026-12-23).** The refrain 6.8.7a–f `הדַּקּוּת הזאת – היא הנפש של כל זה;` / `זו האמת;` / `זו הנפש;` / `זה מה שאתה, שְׁוֵטַקֵטוּ."` in eight copies; 6.16.3 without *aṇiman* and without the request. *vācārambhaṇa* `*אחיזה בדיבור*` (marked in all seven copies); *sat* `היֵשׁ`, *ekam evādvitīyam* `אחד בלבד, בלי שני`; *bahu syām* `אהיה נא רבים` (= TU 2.6; overrules `רב` in §5.12);
  *sam-√pad* `התאחד עם`; *trivṛt* `תלת־שזור`; *jīva* `חי`; *parā devatā* `האֵל העליון`; *loha* `נחושת` (before *kṛṣṇāyasa* `ברזל`, 6.1.5–6; 4.17.7b changed to match). 6.13.2n follows the base's *tat* (Hume *sat*).
- **CHU7 (T1; merged 2026-12-23).** The ladder's frame and the *vijijñāsitavyam* pair as §5.12.2 (14 and 8 copies). *bhūman* `השפע`, *alpa* `המועט`; *kāmacāra* `הולך כחשקו` (8.1.6, 8.4.3, 8.5.4 copy it); *citta* `תשומת־הלב`, *mati* `החשיבה`, *niṣṭhā* `*ההתמדה*`, *sukha* `נחת`; *saṃ-√kḷp* `התכונן` (R4; the pun with *saṃkalpa* `כוונה`); *ativādin* `מתעלה בדיבורו (על הכול)`; *svarāj* `מולך־בעצמו`;
  *ahaṃkārādeśa* / *ātmādeśa* `ההוראה בלשון 'אני'` / `'הנפש'`. The disputed sciences are marked at 7.1.2 only. *sattva* 7.26.2 `המהות` (KU) stays apart from MUU's *viśuddhasattva* `הבהירות`. Skanda added to §3.1; the Tvaṣṭṛ gate skips *tvāstv* (7.15.2b's escape removed). 7.26.2l is doubled only in Hume.
- **Review R1, CHU1–2 (31 `>` lines; `24-…/review--CHU1.md`, `review--CHU2.md`).** *yad … tena* 1.2.10–13 is one sentence (`משום כך.` closes it); *svarga-saṃstāva* `משובח כעולם האור`; *jaya* of the sun `זכייה` (AB `ניצחון`, by sense); *virūpa* `שונה־צורה` (the corpus's); 2.13 *jñapayate* `מבקש`, *mithunī-√bhū* `נעשה בעל־זיווג`; *puṇyalokā bhavanti* `נעשים בעלי עולמות כשרים`. Commonest slip: *eva* left out or put on the wrong word.
- **Review R2, CHU3–4 (77 `>` lines; `24-…/review--CHU3.md`, `review--CHU4.md`).** 3.6–3.10: *eva* visible in the frame (`הם רק רואים את האלמוות הזה, ושבעים.`, `אֶל הצורה הזאת עצמה`); *akṣita* `בלתי־נגרע` (3.17.6c; RV `שאינו נגרע`; `בלתי־כלה` is *akṣara*'s); *ha smāha* `היה אומר`; 4.4.2 = 4.4.4 the mother's words without added links; 4.14 the teacher speaks *of* the fires. *prajāḥ* `האנשים` where it is "people" (4.1, 8.1.5), else `הצאצאים`.
- **CHU8 (T1; merged 2026-12-23).** The self's epithets `שהחטא הדוף ממנה, בלי זקנה, …, שחשקיה אמת, שכוונותיה אמת` (8.1.5d = 7.1a, 7.3d); *satya kāma* `החשקים האמיתיים`; *mahīyate* `זוכה לגדולה` (KU; TU1 1.5 changed too; KENA 3.2, 4.1 `התפאר`), *mahay-* `פיאר`; *lokadvāra* `דלת העולם` (2.24, 8.6.5e); *saṃpanna* `משופע ב־`; *setu* `הסכר` with a footnote (BAU); *saṃprasāda* `השלווה`; *nāham atra bhogyaṃ paśyāmi* `איני רואה כאן דבר ליהנות ממנו`;
  *ātman* in 8.7–8.8 `הנפש` / `עצמו` where the speaker looks at himself (the story's misunderstanding); *srāma* `*צולע*`, *vicchādayanti* `*מפשיטים*`, *śyeta* `*לבנבן*` marked. 8.6.6 = KU 6.16; 8.15.1a = 3.11.4. 8.7.3f *avāstam* translated by the sense ("we"); 8.4.1b "nor evil-doing": see review R4. Seas Ara `אַרָה`, Ṇya `נְיָה`.
- **Review R3, CHU5–6 (58 `>` lines; `24-…/review--CHU5.md`, `review--CHU6.md`).** *kila* `באמת` in the whole Chāndogya, and in BAU 6.2.3d (before: `הלא`); *vi-√jñā* imperative `הָבֵן` vocalized (else "the son"); 6.4.5a the plural of 3.16.7a's formula; *vi-√vac* of a question `ענה` (BAU); √*jñā* `הכיר` (5.2.8c); *tejasa eva*, *āpa eva* `לבדו` / `לבדם`. 5.10.7: no judgement of the *caṇḍāla* in note or intro. The refrain and `זה מה שאתה` confirmed.
- **Review R4, CHU7–8 (64 `>` lines; `24-…/review--CHU7.md`, `review--CHU8.md`).** 7.4.2 *saṃ-√kḷp* `התכונן` (MW: "come into existence, be in order"; the commentary hears "intend"), *saṃkalpayate* `התכוון`: one root with `כוונה`; the *vijijñāsitavyam* frame with `עצמו / עצמה` (*tv eva*); *so 'ham* `אני, אפוא` (BAU `אני`); 8.4.1b `(ולא מעשה רע)` supplied (the commentary and Hume); 8.14.1f without "not to be born again", which no source on disk says.
- **Consistency pass C1 (73 `>` lines in CHU, 8 in BAU and TU1; `24-…/review--consistency.md`).** *majjan* `מוח־העצם` in BAU 3.9.28 and TU1 1.7.3 too; Caikitāneya `צַ'יְקִיטָאנָה` (BAU 1.3.24); 7.8.1 `נעשה מי ש…` for an agent noun + *bhavati* where the participle does not work. Always vocalized: `הַשָּׁלָךְ`, `שֵׁירֵת`, `שֵׁב` (imperative), `וּמָאש`, `הזֵּרִים`, `שֵׁם` beside "there".
  **Kept splits:** *gati* `יעד` alone, *paramā gatiḥ* `המטרה העליונה` (KU, BAU 4.3.32; `יעד` is *artha* in KU); *śuddha* `נקי` (BAU, CHU, beside *pūta* `מטוהר`) / `טהור` (KU, ISA, SVU, MUU): since §11.70 `נקי` everywhere; *pāda* `רבע` / BAU `רגל`; *puṇḍarīka* `לוטוס` / BAU `לוטוס לבן`; *smara* `זיכרון` / KSU `כיסופים`; *śrī* `תפארת` / AB `הצלחה`; *citta*, *sattva*, *tīrtha*, *saṃstāva*, *prajāḥ* by sense; Uṣasti / Uṣasta, Ara / Āra: the Sanskrit's own.

### 11.69 2026-12-23 harmonization (after Round 11): the open splits of run 1, the Rigveda and the Brāhmaṇas (`../reports/round-11/harmonization-batch-C.md`)
**Changed (the `>` lines, their word analyses, and the notes and introductions that quote them; binding from here):**
- *bráhmaṇas páti* `בְּרַהְמַנַסְפַּתִי` in every book, written in one word or in two: 7.41.1c, 7.44.1c, 7.97.3b, 9a (before: `אדון הנוסח`, now only the gloss of the name). The row of §3.1 matches both spellings, so `verify` checks it.
- √*bhuj* 2 with *mā́* "pay for" `שילם על`: 2.28.9b too (`אַל אשלם אני, מלך, על מה שעשה אחר.`), as 7.52.2c, 7.88.6c, 4.3.13d, 5.70.4b; `ניזון` / `נהנה` is the other sense (7.81.5d, 2.24.10d).
- *sū́rya*, *sū́ra* **masculine in every Rigveda line**: 2.24.9d, 4.25.4b, 7.104.24d, and also 7.3.6d, 10.90.13b, 10.121.6c. *sū́ryam uccárantam* at the end of a pāda = `את השמש כשהוא עולה` (4.25.4b, 7.104.24d; `בעלותו` reads "his ownership"). The prose of AB 7–8 and the Upaniṣads keep the everyday feminine (`השמש היא …`).
- The prohibitive *mā́* `אַל`, **vocalized everywhere**, as Book 5 does: 65 lines (Book 7: 25, Book 2: 14, Book 3: 8, Book 4: 7; RV 10.15, 10.16, 10.18, 10.34: 9; AB 7.7.1c, 7.27.1d). A bare `אל` is "to", and the poets put words between *mā́* and its verb (`אַל את החוב של אח … תרדוף`, `אַל נא, וַרוּנָה, אל בית החומר`); headings, introductions and quotations in the notes follow. `verify` now checks it in the accented texts (§7.3, two lines in §10); `לבל` is allowed.
- **Names of Book 5: 49 rows added to §3.1** (after Uśanā), so that `verify` checks them in every Rigveda book; the regexes keep out the homographs (*babhrú* "brown", *saṃváraṇa* `סוגר`, *paurá* `הממלא`, *sunīthá* `טוב־ההנהגה`, *étaśa* pl. "dappled horses", *rása* `מיץ`). Two spellings made one: Yadu `יַדוּ` (7.19.8c had `יָדוּ`), Vayya `וַיְיָה` (2.13.12b, 4.19.6b had `וַיְּיָה`).
  **Still by hand (no regex on the folded text can tell them from a common word):** Āyu `אָיוּ` (*ā́yu* "life"), Pūru `פּוּרוּ` (*purú* "many"), Iḷā `אִילָה` (`רוויה`), Rodasī the Maruts' companion `רוֹדַסִי` (*ródasī* `שתי המחצות`: only the accent differs), Sindhu `סִינְדְהוּ` (`נהר`), Pr̥śni `פְּרִשְׁנִי`, Sūryā `סוּרְיָא`; and the opaque words of 5.44.10–12 and *viśiśiprá* 5.45.6c, of which it is not certain that they are names.
- **הקבלה** bullets have only the four tags of the guidelines (§6.4): `[motif]` / `[shared]` in RV 7.99, 7.100, 7.104, 4.56, 4.57 (16 rows) became `[equivalent]` or, where the note itself states a difference, `[divergence]`. The index now files a row by a verse that its note names without a quotation, too: 27 of the 48 rows without a verse have one; 21 name none and stay.
- *majján* `מוח־העצם`: SB1.2.3 8b (`הוא שם בו את מוח־העצם`; a bare `המח` reads "the brain"), as TU1 1.7.3, BAU 3.9.28, CHU 2.19 and 6.5.

**Kept (recorded):** √*mahīy* `התגדל` of the Dawn and of the Maruts' goddess (4.30.9b beside *mahā́n* `הגדול`, 5.56.9c) / `זכה לגדולה` in the Upaniṣads; *gáti* `הליכה` (5.64.3a, "the way to go") / `יעד`, `המטרה העליונה`; *śrī* `תפארת` / AB `הצלחה` (what the rite gives the king); *pāda* in AB is always a leg or a foot, `רגל`.

### 11.70 The reader of the *bráhman* change, and *śuddha* (2026-12-23, after Round 11; `../reports/round-11/review--brahman.md`)
Additions to §11.56 (binding for every Upaniṣad):
- **"from / made of *bráhman*" `מִבְּרַהְמַן`**, never `מן בְּרַהְמַן` (a name without an article takes the prefix): the lineages BAU 2.6.3zj, 4.6.3zk, 6.5.4m; *brahma-maya* KSU1 1.7.1a.
- ***bráhman* in apposition to a feminine noun** gets `(שהיא)`, or it reads as a vocative: KSU2 2.1.2a, 3a, 7a, 2.2.2a, 6a `הנשימה הזאת, (שהיא) בְּרַהְמַן`.
- *etad eṣāṃ brahma* `זהו בְּרַהְמַן של אלה` (BAU 1.6.1f, 2e, 3e): `זה` before the bare name reads as "this *bráhman*".
- ***brahmán* the priest is `כוהן־בְּרַהְמַן` in the line, never `בְּרַהְמָא`**, also where the base writes *brahmā*: TU1 1.8.7a. `בְּרַהְמָא` is the god alone (AIU 3.3.1a, KSU1, MUU 1.1.1a, SVU 5.6a, 6.18a, CHU 3.11.4a, 8.15.1a).
- The word glosses (`פירוק`) of the Upaniṣads give `בְּרַהְמַן`, not `נוסח`; a note may name the Rigveda's `נֹסַח` when it tells the word's history.

**One Hebrew per root for "clean, pure":** *śuddha*, *viśuddha*, *śuddhi* **`נקי`** (the Rigveda's 10.18.2d *śuddhā́ḥ pūtā́ḥ* `נקיים, מטוהרים`; BAU 5.14.8f, CHU 5.10.10b `נקי, מטוהר`: beside *pūta* `טהור` would say one word twice) / *śuci* **`טהור`** (KU1 3.7a, 3.8a, SVU 2.10a, CHU 8.15.1b; "bright" stays `בהיר`, KU2 5.2a, `צח` in the Rigveda) / √*pū*, *pūta* **`טהר`, `מטוהר`** / *pavitra* `מסננת` (SVU 6.21b).
Changed: KU2 4.15a, ISA 8a, SVU 2.15b, MUU 3.1.13a, 15a, 16a, 3.2.11a (*viśuddhasattva* `בהירותו נקייה`), CHU 8.15.1b (`במקום טהור`, as SVU 2.10a). Kept: *śuddhapakṣa* `החצי המואר` (KSU2 2.3.2a, a term of the calendar), *ūrdhvapavitra* `טהור מלמעלה` (TU1 1.10.1a, a crux).
- **The lead, after both passes (2026-12-23):** the prohibitive *mā* is `אַל`, vocalized, in the Upaniṣads too (27 lines: TU1 1.11.4a, 5a; TU2 2.1.4a; TU3 3.1.4a; KSU2 2.10.3a, 2.11.13a; KSU4 4.3.2a–4.18.2a; ISA 1b; PRU 2.3b; SVU 3.6b, 4.22a, 4.22b), as in every Rigveda book (§11.69).

### 11.71 RV 6.1–6.8 (Book 6, translator 1 = part 1; merged 2026-12-23)
- **F31, F32–F32e fixed** (§8). First copy: 6.1.12d = 6.74.2d `לנו תהילות־טוב טובות יהיו.` *manótar* `נותן־הדעת`; √*tr̥̄* "cross" takes `את` (7.59.2b, 7.32.15d, 7.65.3d).
- **New words:** *cétya* `ראוי־להבחנה` (a predicate, no article); *saparyéṇya* `ראוי־לשירות`; *jñubā́dh* `דוחק־ברכיים`; *prétīṣaṇi* `חותר־קדימה`; *āréagha* `שהרע רחוק ממנו`; *vasútā* `טוּב`; *sauśravasá* `תהילת־טוב`;
  *kṣaítavant* `של בעלי־יישובים`; *rajastúr* `עובר־המרחב`; *níśiti* `השחזה`; *vayā́vant* `עתיר־ענפים`; *śatā́yus* `בן מאה שנות־חיים`; *dyút* `הברקה`; *jū́rya* `זקן`; *trayayā́yya* `ראוי־לחילוץ`;
  *dróṇa* `עריבת־עץ`; *kŕ̥tvya* `רב־מעש`; √*r̥dh* `הגשים`, *samŕ̥dh* `הגשמה`, *r̥dhádvāra* `מגשים־המבחר`; *ájuṣṭi* `אי־התענגות`; *prádr̥pti* `יוהרה`; *dr̥śatí* `מראית`; *héṣasvant* `חמוש (?)`;
  *vanejā́* `נולד־ביער`; *yamasāná* `מתרסן`; *vi* √*jeh* `שרבב`; *draví*, √*dru* caus. `מתיך`; *dhā́rā* 2 `להב`; *dhrájas*, *dhrajati* `סחיפה`; *druṣádvan* `יושב־בעץ`; *raghupátmajaṃhas* `קל־כנפיים־במעוף`;
  *rukṣá* `נוצץ`; *rabhasāná* `פראי`; *cakṣáṇi* `סוקר`; *vadmán* `דובר`; *admasádvan* `יושב־סעודה`; *ájman* `מסלול`; *ūrjasani* `זוכה־השובע`; *nítikti* `בחדות`; *vāraṇá* `מתנגד`; *rā́ṣṭrī* `בעל־ממלכה`;
  *ādíś* `זמם (?)`; *hrút* `עיקול (?)`; *arkaśoká* `התלקחות־הזמר`; *ádroghavāc* `שאין שקר בדיבורו`; *tápasvant* `רב־להט`; *rayivánt* `בעל־עושר`; *vr̥ścádvana* `כורת־יערות`; *kr̥ṣṇáyāma* `ששחורה נסיעתו`;
  √*bharv* `זלל`; *tuvimrakṣá* `עצום־הכתישה`; *śuciṣmant* `רב־הצחות`; √*vap* 1 `גילח`; *goṣuyúdh* `נלחם־על־פרות`; *kṣātí* `יקידה`; *citrakṣatra* `מבהיק־השלטון`; *āhāvá* `שוקת`; *visrúh* `נצר (?)`; *antarvā́vat* `פנימה (?)`.
- **Recorded splits:** √*dhā* middle `קיבל` "receive" (6.1.4c, 9d, 6.8.3d; as 4.7.9c); *téjas* `זוהר` also where it is an edge (6.3.5b, 6.8.5d; as 3.2.10b); √*i* 2 `הניע` / with *ví* `הרחיק` (4.10.7c).
  **Recorded collisions:** √*nad* and √*stan* `הרעים` / `רעם`; *rukṣá* / √*ruc* `נוצץ`; *cakṣáṇi* / *vicakṣaṇá* `סוקר`; *ájman* / *vartaní* `מסלול`.
- Review (reviewer 1; 26 `>` lines): *mitrámahas* `גדול־הָרֵעוּת`, always vocalized (bare: "the evils"); the other changes in the table of `25-ריגוודה-ספר-ו/project.md`.

### 11.72 RV 6.9–6.15 (Book 6, translator 1 = part 2; merged 2026-12-23)
- **Formulas:** F31–F32e and 7.4.9 copied exactly. **First copy:** 6.15.3e `לבְּהַרַדְוָאגַ'ה, נרחב!` → 6.16.33a.
- **Near-copies:** *agníbhir idhānáḥ* `מוצת עם (כל) האַגְנִים` (6.10.2b, 11.6b, 12.6b); *purvaṇīka hotar* `רב־הפנים, כוהן־הקריאה`; 6.15.6d after 5.4.3d.
- **New words:** *ótu* `עֵרֶב` (always vocalized); √*vā* / *u* `ארג`; *samará* `מפגש`; √*at* `שוטט`; *sáketa* `אחיד־כוונה`; *dūráādhī* `שהגותו ברחוק`; *puruvā́ja* `רב־פרסים`; *áva* √*tr̥̄* `הוריד`; *purás* √*dhā* `העמיד בראש`;
  *hotrá* `כהונת־הקריאה`; *práyukti* `רתימה`; *vépiṣṭha* `הנלהב ביותר`; *chandá* `מזמר (?)`; √*sraṃs* `החליק`; *jáṃhas* `כנף (?)`; *vanerā́j* `מולך ביער`; *avartrá* `שאין לחסום אותו`; *dhávīyaṃs* `רץ מהר יותר`;
  *r̥ṇá* (masc.) `בעל־חוב`; *nídā* `גנאי`; *dasmávarcas* `מופלא־הזוהר`; *kṣattár* `המקצה`; *pūrtí* `מלאות`; *vedhástama* `הנבון ביותר`; *avratá* `חסר־תקנות`; *apsā́* `זוכה־המים`; *r̥tīṣáh* `עומד־בהתקפה`; √*tras* `חרד` (√*rej* is `רעד`);
  *ávr̥ta* `בלתי־חסום`; *ūrdhváśocis* `זקוף־הבערה`; *táruṣa* `העובר את`; *dyukṣávacas* `שמימי־הדיבור`; *ū́rṇāvant* `בעל־צמר`; *kulāyín* `דמוי־קן`; *atharvavát* `כמו אַתְהַרְוַן`; *asthūrí* `לא של סוס אחד`; *gā́rhapatya* `אדנות־הבית`.
- **Recorded splits:** *vedyā́* `ידיעה (?)` (6.9.1b, 6.13.4b; against 7.21.5b, 3.56.1c); √*tūrv* `עבר את` (as 5.70.3c; against 5.65.4c); *táruṣa* (against the noun `עליונות`, 3.2.3a).
  **Recorded collisions:** *dravitár* and *dā́tar* 2 `קוצר`; *nídā* and *níd* `גנאי`; *bā́dhas* and *sabā́dhas* `בדחיפות`.
- Review: reviewer 1; 9 `>` lines. *svápāka* stays `טוב־האחור (?)` (4.3.2d, 6.11.4a, 6.12.2a; built like *svánīka*); *vītáhavya* is an epithet, not a name (6.15.2c, 3d, 7.19.3a).

### 11.73 RV 6.16–6.18 (Book 6, translator 1 = part 3; merged 2026-12-23)
- **Copies:** 6.15.3e, F31, 7.16.9b, 5.26.1c, 5.21.3d, 5.52.4b, 7.15.15a, 4.3.1b, 5.6.5a exactly; 6.16.29b = 36b `יוֹדֵעַ־הַנּוֹלָדִים, שאין לך גבול`.
- **Names:** Pāthya `פָּאתְהְיָה` (6.16.15a; no row yet).
- **New words:** *áñjasā* `היישר`; *dasyuhántama* `הורג־הַדַּסְיוּ ביותר`; *pūrtá* `מלוא`; *akṣipát* `נופל־בעין (?)`; *purucétana* `רב־המודעות`; *ávāta* `בלתי־מנוצח`; *ástr̥ta* `בלתי־מופל`; *pratnavát* `כמו לפנים`; √*iṣay* `התרענן`;
  *surékṇas* `טוב־ירושה`; *sahantya* `הגובר`; *śaryahán* `ההורג־בחץ`; *vasuvíttama* `מוצא־הטוב ביותר`; *r̥ṣabhá* `פר־עדר`; √*tr̥h* `מחץ`; *amitríya* `שאינו בן־רעות`; *śípravant* `בעל־השפתיים`; *vajrabhŕ̥t* `נושא־הוַגְ'רָה`;
  *víbhūti* `המשתרע`; *prasáh* `הגובר`; *abhyóhasāna* `המצהיר (על עצמו) נגד`; *śayátha* `משכב`; *śatā́śri* `בעל־מאה־הפאות`; *arámaṇas* `שמחשבתו כראוי`; √*r̥d* caus. `הזרים`; *nadanumánt* `המרעים`; *br̥hádreṇu* `שאבקו רם`;
  √*damāy* `אילף`; *sahiṣṭha* `הגובר ביותר`; *radhratúr* `מעביר־העלובים`; *tokásāti* `זכייה בעולל`; *vitantasā́yya* `ראוי־להתמודדות (?)`; *sámokas* `שותף־לבית`; *sumántunāman* `ששמו קל להרהר בו`; *míthu* `בכזב`; √*muh* `התבלבל`;
  *pányaṃs* `נערץ יותר`; *purudatra* `רב־המתנות`; √*dhvan* caus. `העלים (?)`; √*dambh* `הונה`; *tuvivā́ja* `עצום־הפרסים`; *pratiṣṭhí* `עומד־מנגד`; *sáhyu* `הגובר`; *áhighna* `הריגת־הנחש`; *ánu* √*hā* `נענה ל־`.
- **Recorded splits:** *pánthā* `מסלול` in 6.16.3b, beside *ádhvan* `דרך` in 3a; *gárbha* `בטן` in 6.16.35a. **Recorded collisions:** *prasáh*, *sahantya*, *sáhyu* and √*sah* `גובר`; *gárbha* and *jaṭhára* `בטן`; *śatā́śri* and *kakúbh* `פאה`.
- Review: reviewer 1; 12 `>` lines. 6.18.13b has no supplied verb (the names hang on 13c); `הָעוֹבֵר` "the crosser" vocalized (bare: "the embryo").

### 11.74 RV 6.19–6.24 (Book 6, translator 1 = part 4; merged 2026-12-23)
- **Names:** Dyotana `דְּיוֹטַנָה` (6.20.8c: a dative in a stanza of names; Grassmann, Geldner; Jamison: adjective). Not names: *pakthín* `המבשל` (√*pac*, the third of four ritual tasks; Oldenberg weighed the people Paktha), *śā́radīḥ* `הסתוויים` (feminine adjective beside "forts"), *dhúni* in 6.20.12 `שואג`.
  Dabhīti `דַּבְּהִיטִי` is a name (existing row).
- **New words, 6.19–6.20:** *aminá* `בלתי־נגרע`; *catín* `המסתתר (?)`; *ásāmi* `לא לחצאין`; *uttarā́t* `מלמעלה`; *sahásrabhara* `נושא־אלף`; *vr̥ddhámahas* `שרוממותו גדלה`; *dartnú* `מבקיע`; *arkásāti* `זכייה בזמר`; *pátana* `מעוף`; *áhimāya* `שתחבולותיו נחש`; *sudāman* `טוב־המתן`;
  *dáśamāya* `בעל־עשר־התחבולות`; *svabhiṣṭísumna* `שחסדו חסות טובה`; *vacoyúj* `נרתם־בדיבור`; *śā́rada* `סתווי`; *anudéya* `שיש למוסרו (?)`; *dhúnimant* `שואג`; *idhmábhr̥ti* `נושא־העצים`; *pakthín* `המבשל`.
- **6.21–6.22:** *ratheṣṭhā́* `העומד־במרכבה`; *yajñávr̥ddha* `שגדל־בזבח`; *avayuná* `חסר־המנהגים (?)`; *vayúnavant* `בעל־מנהגים (?)`; *tā́t* `כך`; *éṣṭi* `חיפוש`; *áśrama* `בלתי־נלאה`; *nakṣaddābhá* `מכשיל־המתקרבים (?)`; *parvateṣṭhā́* `העומד־על־ההר`; *khidvas* `לוחץ (?)`; *vépī* `רוטט (?)`;
  *vákvan* `דובר (?)`; *tuvigrābhá* `עצום־התפיסה`; *rabhodā́* `נותן־הפראות`; *manojū́* `המהיר־כמחשבה`; √*vīḍ* `איתן`; *animāná* `חסר־המידה`; *suváhman* `הטוב־בהובלה`; *drúhvan* `המשקר`; *śatrutū́rya* `הכנעת־האויבים`; *madryadrík* `פונה אליי`.
- **6.23–6.24:** *nímiśla* `מעורב`; *ábibhyant* `בלי פחד`; *pā́tar*, *papí* `שותה`; *praṇenī́* `המוביל־קדימה`; *rā́ṇḍya* `משמח (?)`; *vákṣaṇa* `מפריח`; *arcatryà* `שיש לזמר לו`; *urvyū̀ti* `שסיועו רחב`; *śā́ka* `יכולת`; *tantí* `חבל`; *adāmán* `בלי קשר`; *kárvara* `פעולה`; *śvás* `מחר`;
  *ācakrí* `עושה`; *áva* √*kr̥ś* `הִרזה`; *dásyujūta* `מומרץ־בידי־הַדַּסְיוּ`; *amatrín* `בעל־הכלי`; *sutapā́van* `שותה־הנסחט`; *nāyá* `מנהיג`; *áraṇya* `יער`.
- **Recorded splits:** *párā* √*dā* `מסר` (6.20.11d); √*ric* `הותיר` (6.20.4d); *avamá* `הקרוב ביותר` (6.21.5d); *dā́manvant* `בעל־קשר` (6.24.4d) beside `בעל־מתנות` (5.79.4d), the pun; √*nī* middle `התנהל` (6.24.6b); *amā́* `בבית` (6.24.10c). **Collision:** *śā́ka* and *śácī* `יכולת` (one root).
- Review: reviewer 1; 17 `>` lines. *stavā́n* `המשובח (?)` (√*stu*: Geldner, Jamison) in 2.19.5b, 2.20.5c, 6.24.8b (Book 2 had `החזק (?)`, after Grassmann); 6.23.7a *bodhi* from √*budh* `הִתְעוֹרֵר אל`, as 6.21.5d.

### 11.75 RV 6.25–6.34 (Book 6, translator 2 = part 5; merged 2026-12-23)
- **First copies:** 6.29.5c → 6.37.5d `את אלה ממלא הנדבן, הנדחק קדימה,`; 6.26.2c → 6.46.1c `לך במחסומים, אִינְדְּרָה, לאדון־הקיימים, …`. **Near-copies to come:** 6.25.4c (6.66.8c), 6.33.5c (6.68.8c), 6.32.1b (6.49.12a), 6.29.2d (6.44.19a).
- **§5.13, the cows, revised:** √*pr̥c* `מזג` (4.38.10d, 6.20.6d), not `ערבב`; *goṣṭhá* `מרבץ־הפרות` (`רפת` is *gotrá*'s, `מכלאה` *vrajá*'s); *khilyá* `שדה־בור (?)`; *saṃskr̥tatrá* `מקום־הביתור (?)`. *táskara* `השודד`, *stená* `הגנב`, *gópati* `אדון־הפרות`, *hetí* `קליע` confirmed.
- **Names:** all the §3.1 rows of 6.25–27 hold; the peoples `בני וְרִצִ'יוַנְט`, `בני פְּרִתְהוּ`. Kuyava `קוּיַוָה` (6.31.3b) by hand, as the older books.
- **New words, 6.25–6.27:** *vithurá* `מתנודד`; *nr̥ṣáhya* `הכנעת־הגברים`; *vājineyá* `בן־זוכת־הפרס`; *sadhavīra* `שהגיבורים יחד איתו`; *mahína* `הכביר`; √*tū* red. aor. `העצים`; *maghavattvá* `היות בעל־שפע`; *varmín* `משוריין`; *sūyavasyú* `שוחר־האחו־הטוב`; *dūṇā́śa* 1 `קשה להשיגו`; *dvayá* `שניים־שניים`.
- **6.28–6.30:** *āmitrá* `שאינו בן־רעות`; *reṇúkakāṭa* `מאובק־העורף (?)`; √*med* caus. `השמין`; *aśrīrá* `חסר־תפארת`; *bhadravā́c* `טוב־הדיבור`; √*riś* `תלש`; *upapárcana* `מיזוג`; *brahmakārá* `עושה־נוסח`; *devávātatama* `הנחשק־ביותר־לָאֵלִים`; *ánūti* `אי־סיוע` (in the line `בלי סיוע`); *ásamātyojas* `שחוסנו אין לו שווה`.
- **6.31–6.34:** *sutakra* `הקנוי־בנסחט`; *satyasatvan* `אביר־האמת`; *prapathín* `המרחיק־במסע`; *madrík* `פונה אליי`; *nidā́na* `מוֹסֵרָה`; *purukŕ̥tvan* `רב־העשייה`; *purohán* `מרסק־המבצרים`; *nīvyā̀* `צרור (?)`; √*tak* `שעט`; *ánapāvr̥t* `בלי לסור`; *saúvaśvya* `שפע־הסוסים`; *svabhiṣṭí* `טוב־החסות`;
  *aparā́ya* `להבא`; *goṣátama* `הזוכה ביותר בפרות`; *stutí* `שבח`; *ukthārká* `אמירות־וזמרים`; *purugūrtá* `שרבים מהללים אותו`; *ŕ̥bhvan* `המיומן`; *purupraśastá* `המקולס־בידי־רבים`; *mimikṣá* `צמוד (?)`.
- **Recorded splits:** *paramá* `הרחוק ביותר` (6.27.4d); *pū́rva* / *ápara* `קדמי` / `אחורי` of place (6.27.5d); √*naś* 2 `אבד`; *mā́s* `ירח` (6.34.4a); *svabhiṣṭí* `טובת־החסות` against 7.101.2d `המיטיב`; *krándasī* (above). **Collisions:** *yodhá* and *yudhmá* `לוחם`; *mahína* and *mahín* `כביר`; *ájman* and *vartaní* `מסלול`; *stutí* and *stóma* `שבח`.
- Review: reviewer 1; 11 `>` lines. 6.27.1–2 the responsion `מה` ×5 / `יֵשׁ` ×5 confirmed; 6.31.3c `*(ב)עשרה (?)*`; 6.25.7c `*האָרִיִּים (?)*`.

### 11.76 RV 6.35–6.44 (Book 6, translator 2 = part 6; merged 2026-12-23)
- **Refrains, fixed at the first copy:** 6.43.1–4c `זה הסוֹמָה ההוא, אִינְדְּרָה, סחוט לך: שְׁתֵה!` (replaces the §5.13 draft); 6.44.1–3c `הסוֹמָה הסחוט ההוא, אִינְדְּרָה, לך` (corrected by reviewer 2), 1–3d `הוא ההתבסמות, אדון־הכוח־העצמי.` (*svadhā́* `כוח עצמי`, not transcribed).
- **New words, 6.35–6.40:** *ráthakṣaya* `שוכן־מרכבה`; *sahasrapoṣyà* `שגשוג של אלף`; *viśvápsu* `של כל הצורות`; *áśvaścandra* `שזוהרו סוסים`; *śukradúgha* `שחליבתו בוהקת`; *syūmagŕ̥bh* `תופס־המושכות`; *dúdhi* `משתולל`; *uktháśuṣma* `שסערו אמירות`; *sucakrá* `טוב־גלגלים`; *rathyà* `(סוס) המרכבה`;
  *tuvikūrmítama* `עצום־המעש ביותר`; *vajrivant* `בעל־הוַגְ'רָה`; *hániṣṭha* `הורג ביותר`; *índrahūti* `קריאה לאִינְדְּרָה`; √*vas* 3 `שהה`; √*tan* `רעם`; *vípramanman* `שהרהוריו נלהבים`; *vacaná* `הדובר`; *sacaná* `המתלווה`; *árugṇa* `שלא נופץ`; *adyút* `חסר־ברק`; *arúc* `חסר־נצנוץ`; *aviṣá* `בלי רעל`.
- **6.41–6.44:** *áheḷamāna* `בלי רוגז`; *kākúd* `חך`; *araṃgamá* `הבא־כראוי`; *ápaścāddaghvan* `שאינו מפגר מאחור`; *somapā́tama* `שותה־הסוֹמָה ביותר`; *tīvrasút* `חריף־הסחיטה`; *mā́ghona* `של בעל־השפע`; *rayíṃtama* `רב־העושר ביותר`; *dyumnávattama* `בעל־ההדר ביותר`; *svadhāpati* `אדון־הכוח־העצמי`;
  *tuviśagma* `עצום־התועלת`; *áprahan* `שאינו הורג`; *sakṣít* `שוכן יחד`; *uruṣyā́* `בהרחיבו`; *várṣīyaṃs* `גבוה יותר`; *martyatrā́* `בקרב בני־התמותה`; *radhracódana* `מדרבן־העלוב`; *jásvan* `המורעב`; *jeṣá* `כיבוש`; *vŕ̥ṣaraśmi* `שמיתריו פרים`; *asmatrā́ñc* `הפונה אלינו`; *vajraváh* `מוביל־הוַגְ'רָה`; *svādú* `מתוק`; *dáśayantra* `בעל־עשרת־הרסנים`.
- **Recorded splits:** *śrútya* `ראוי־לשמיעה` beside √*śru* `מפורסם`; √*stabhāy* `עצר` (6.44.22b); *adāmán* `חסר־נתינה` (6.44.12d) beside `בלי קשר` (6.24.4d: another *dā́man*); *mitrá* `רֵעַ` (6.44.7a, common noun); *tritá* `שלישי (?)` (6.44.23d); *vr̥trá* `מחסום` (6.44.14b). **Collisions:** *svādú* and *mádhumant* `מתוק`; *vacaná* and √*brū* ptc. `הדובר`; *barháṇā* and *śávas* `עוצמה`; √*tan* (6.38.2b) and √*stan* `רעם`; *áprahan* and *ághnant* `שאינו הורג`.
- Review: reviewer 2 (a fresh reader); 39 `>` lines. F33, F34, F34b fixed (§8). 6.44.22–24 every *ayám* is Soma; *tritéṣu* `*השלישיים (?)*`, not Trita.

### 11.77 RV 6.45–6.47 (Book 6, translator 2 = part 7; merged 2026-12-23)
- **6.47.18 and BAU 2.5.19:** the Upaniṣad's Hebrew fits the Rigveda and was copied unchanged (`תואם`, `בתחבולות`, `רב־צורות` carry no later doctrine). One loss in both: `תואם` hides the figure *rūpáṃ-rūpam práti-rūpaḥ*; it is in the note. Reviewer 2 proposes `תואם־צורה` for both places.
- ***svādú* `טעים`:** 6.44.21d has `מיץ מתוק`; `מיץ טעים` would make the lemma one (not changed: a reviewed line).
- **New words, 6.45:** *súnīti* `הנהגה טובה` / `טוב־ההנהגה`; *aviprá* `שאינו נלהב`; *anāśú* `שאינו מהיר`; *ukthaśaṃsín* `מקלס־אמירות`; *amitrahán* `הורג שאינם בני־רעות`; *makṣū́javastama* `המהיר ביותר במרוצתו`; *rathī́tama* `רוכב־המרכבה ביותר`; *abhiyúgvan* `תוקף`; *rakṣohátya* `הריגת הרקשסים`; *kīricódana* `מדרבן־הדל`; *bráhmavāhastama* `מובל־הנוסחים ביותר`;
  *kákṣa* `סבך (?)`; *gāṅgyá* `שעל הגַנְגָּה`; *sahasradā́tama* `הנותן־אלף ביותר`.
- **6.46:** *sahásramuṣka* `בעל־אלף־האשכים`; *mīḷhá* `קרב־שלל`; *pibdaná* `מוצק (?)`; *suṣáha* `קל־לגבור־עליו`; *svastimánt* `בעל־השלום`; *parṇín* `בעל־נוצות`; *tigmámūrdhan* `חד־ראש`; *klóśa* `קריאה`; *sváni* `רעש`; *ā́mis* `בשר`.
- **6.47:** *varimán* `רוחב`, *varṣmán* `גובה`; *citradŕ̥śīka* `מבהיק למראה`; *śukrásadman* `שמושבו בוהק`; *rayisthā́na* `מקום־העושר`; *atipārayá* `מעביר־מֵעֵבֶר`; *vāmánīti* `מנהיג־אל־הטוב`; *śatāvan* `בעל־המאות`; *jīvā́tu* `חיים`; *devávant* `מלווה בָּאֵלִים`; *sutrā́man* `טוב־החילוץ`; *edhamānadvíṣ* `שונא־המתעשר`; *prátirūpa* `תואם`; *praticákṣaṇa* `שיביטו בו`; *pákṣas* `צד`;
  *agavyūtí* `בלי מרעה`; *aṃhūraṇá* `צר`; *jā́* `צאצאה`; *kóśayī* `תיבה (?)`; *ádhibhojana* `הנאה נוספת (?)`; *hiraṇyapiṇḍá* `גוש זהב`; *práṣṭimant* `עם סוסי־צד`; *vīḍvàṅga* `איתן־איברים`; *asmátsakhi* `חבר שלנו`; *āsthātár* `העומד על`; *jétva* `שיש לכבוש`; *ojmán* `כוח`; *dundubhí* `תוף`; *muṣṭí* `אגרוף`; *áśvaparṇa* `שכנפיו סוסים`; *Udavraja* `אוּדַוְרַגַ'ה` (by hand).
- **The drum's verbs:** *úpa* √*śvas* caus. `בנשימתך מַלֵּא`, √*krand* `שאג`, √*stan* `רעם`, √*pruth* `נחר`; √*vad* int. `מדבר ומדבר`.
- **Recorded splits:** *supārá* `טוב־ההעברה` of a god (6.47.7c) beside `נוח לחצייה` of rivers; *svàrvant* `של שמש` (6.47.8b); *pánthā* `מסלול` beside *ádhvan* `דרך` (6.46.13c, as 6.16.3b); *asamaná* `לא־חֲלָקָה` (against 7.5.3b `מפוזרים`); *dhenú* `חולבת` beside *gó* (6.45.28c); √*vr̥t* int. `פונה` of birds (6.46.14c); *jétar* (above). **Collision:** *ojmán* and *bála* `כוח`.
- Review: reviewer 2; 19 `>` lines. *svādú* `טעים` (6.44.21d, 6.47.1a, 2a), *mádhumant* `מתוק`. **Ruling (the coordinator):** *prátirūpa* stays `תואם` in 6.47.18a as in the Upaniṣads (KU 5.9, BAU 2.1, 2.5.19, KSU 4, CHU 8.8); the figure *rūpáṃ-rūpam / práti-rūpa* is told in the note.

### 11.78 RV 6.48–6.52 (Book 6, translator 2 = part 8; merged 2026-12-23)
- **New words, 6.48:** *hiná* `כי`; *túc* `צאצאים`; *áprayutvan* `שאינו מתרשל (?)`; *ánapasphura* `שאינה בועטת`; *viśvádohas* `חולבת־הכל`; *sr̥prábhojas* `שמזונו חלקלק (?)`; *apikarṇá* `באוזן`; *dadhanvánt* `מלא־החלב־החמוץ`; *súpūrṇa* `המלא היטב`; *vr̥trahá* `הורג־וְרִטְרָה`; *Kākambīra* `קָאקַמְבִּירָה` (by hand).
- **6.49:** *suvratá* `טוב־התקנות`; √*sumnay* `שוחר־חסד`; *ádr̥ptakratu* `שרצונו מפוכח`; *br̥hádrayi* `רם־העושר`; *rathaprā́* `ממלא־המרכבה`; *virúkmant* `מנצנץ`; *parjányāvā́ta* `פַּרְגַ'נְיָה ורוּחַ`; *pā́vīravī* `בת־הברק (?)`; *citrā́yus* `שחייה מבהיקים`; *vīrápatnī* `אשת הגיבור`; *durādhárṣa* `שקשה לתקוף`; *páripati* `האדון־מסביב`; *prathamabháj* `שחלקו ראשון`; *ŕ̥bhva* `מיומן`; *paśurákṣi* `שומר־הבהמות`; *ā́deva* `דבק־הָאֵלִים (?)`, as 7.92.4b.
- **6.50:** *abhikṣadā́* `הנותן בלי שיבקשו (?)`; *dvijánman* `כפול־לידה`; *árbha* `קטן`; *bādhá* `לחץ`; *abhyardhayájvan* `שזובחים לו לחוד (?)`; *dátravant* `רב־מתן`; *pápri* `ממלא`; *dā́nu* 2 `נטף (?)`.
- **6.51:** *gopá* `רועה`; *ádabdhadhīti* `שהגותו לא הונתה`; *suvasaná* `לבוש טוב (?)`; *vr̥kī́* `זאבה`; √*ci* 2 `העניש`; *pastyasád* `יושב־הבית`; *vakmarā́jasatya* `מלך־הנאום באמת (?)`; *sadmán* `מושב`; *bhā́radvāja* `בן בְּהַרַדְוָאגַ'ה`; *daviṣṭhá* `הרחוק ביותר`; *sakhitvaná* `רֵעוּת`; *svastigā́* `ההולך אל השלום`.
- **6.52:** *atiyājá* `זבח־היתר (?)`; *yaṣṭár* `זובח`; *abhiśastipā́* `שומר מן ההשמצה`; *tváṣṭr̥mant* `עם תְּוַשְׁטָר`; *vayunaśás* `לפי המנהגים`; *iṣí* `רענון`; *agnī-parjanya* `אַגְנִי ופַּרְגַ'נְיָה`.
- **Recorded split:** *ā́* √*van* desid. `מבקש לזכות` / `מבקש לגבור` (6.51.8a, 8d). **Collisions:** *túc* and *prajā́* `צאצאים`; *hiná* and *hí* `כי`; *sakhitvaná* `רֵעוּת` beside *mitrá* `רֵעַ`.
- Review: reviewer 2; 19 `>` lines. First copy: 6.48.16c → 6.59.8b `האיבות הָרָעוֹת של הָאָרִי!`. *ā́deva* `*דבקי־הָאֵלִים (?)*` (6.49.15e, as 7.92.4b); *dā́nu* `נטף (?)` (6.50.13b).

### 11.79 RV 6.53–6.61 (Book 6, translator 3 = part 9; merged 2026-12-23)
- **The refrain 6.53.5–7c:** `athem asmabhyam randhaya` → `ואז הכנע אותו לנו` (a formula row for §8).
- **New words, 6.53:** *práyatadakṣiṇa* `שהושיט את שכר־הכוהנים`; *áditsant* `שאינו רוצה לתת`; √*mrad* `ריכך`; *ā́rā* `מרצע` (as SVU 5.8); √*tud* `ניקר` (as 10.16.6a); √*rikh* `שרט`; *kikirā́* `קרעים`; *brahmacódana* `מדרבן־הנוסח`; *góopaśa* `שגדילו (עור) פרה (?)`; *paśusā́dhana* `מביא־הבהמות־להצלחה`; *goṣáṇi* `זוכה־פרות`; *aśvasā́* `זוכה־סוסים`; *vājasā́* `זוכה־פרסים`.
- **6.54–6.55:** *mā́kīm* `אַל … אף אחת`; *kévaṭa* `בור`; *ánaṣṭavedas* `שרכושו אינו אובד`; *kádā caná* `אף פעם`; *ajā́śva* `שסוסיו תישים`; *didhiṣú* `המבקש (לאישה)`; *niśr̥mbhá* `בטוח־הצעד (?)`; *janaśrī́* `תפארת־האנשים (?)`.
- **6.56–6.58:** *karambhā́d* `אוכל דייסת־השעורה`; *mantumant* `רב־העצה`; *úpāvasu* `שהטוב קרוב אליו`; *rít* `זורם`; *vā́japastya* `שהפרס בביתו`; *árpita* `קבוע`; *dūtī́* `שליחות`; *úd* √*vr̥j* int. `הניף מעלה שוב ושוב`; *Sūryā* `סוּרְיָא` (by hand).
- **6.59–6.60:** *deváśatru* `שהָאֵלִים אויביו`; *ihéhamātar* `שאימותיו כאן וכאן`; *okivás* `מורגל`; *ádana* `אכילה`; *joṣavāká* `דברי־עונג (?)`; *pajrahoṣín* `דשן־הנסך (?)`; *párā* √*vr̥j* `הרחיק הלאה`; *viśvā́yupoṣas* `ששגשוגו לכל אורך החיים`; *ukthávāhas* `נישא־האמירות`; *sáhastama* `בעל־העוז ביותר`; √*irajy* `משל`; *vighanín* `ההורג לכל עבר`; *vā́javant* `בעל־פרסים`; √*svaj* `חיבק`.
- **6.61:** *r̥ṇacyút* `מזיז־החובות (?)`; √*khād* `נגס`; *avasá* `מזון`; *bisakhā́* `חופר שורשי־לוטוס`; *pārāvataghnī́* `הורגת־המרחק (?)`; *áhruta* `בלתי־נעקם`; *saptásvasar* `ששבע אחיות לה`; *sújuṣṭa* `שהתענגו עליו היטב`; *stómya* `ראוי־לשבח`; *upastútya* `ראוי לשבח־הקריאה`; *apástama* `רב־העשייה ביותר`; *vibhván* `להקיף (?)`; *veśyà* `שכנות (?)` (4.26.3c `חווה`).
- **Recorded splits:** *evá* `ממש` (6.54.1c, 2c); *parástāt* (6.54.10a); *jātá* n. pl. `הילודים` (6.61.12b); √*yu* 1 `משך` (6.57.6a); *padá* `מדרך` (6.59.6d); √*brū* with *úpa* `פנה אל` (6.61.5b, as 2.30.11b). **Collisions:** *áṣṭrā* and *todá* `מלמד`; *avasá* and *ánna* `מזון`; *rít* and √*sr̥* `זורם`; *kévaṭa* and *vavrá* `בור`; *paśupā́* and *paśurákṣi* `שומר־הבהמות`.
- Review: reviewer 2; 13 `>` lines. F35, F35b fixed (§8). 6.53.6b *priyám* neuter `את מה שאהוב`; 6.60.2d `מְחַבֵּר לך`, as 6.47.14d.

### 11.80 RV 6.62–6.68 (Book 6, translator 3 = part 10; merged 2026-12-23)
- **New words, 6.62:** *váras* `רוחב`; *áradhra* `שאינו עלוב`; *mánojava* `מהיר־כמחשבה`; *vyáthis* `תעייה`; *citrárāti* `שמתנותיו מבהיקות`; *puruśā́katama* `רב־היכולת ביותר`; *yójana* `יוּגַ'נָה`; *jayúṣ* `מנצח(ת)`; *bhuraṇyú* `נחפז`; *rakṣoyúj* `רתום־לָרַקְשָׁס`; *drógha* `שקרי`; *ā́nava* `של בן־אַנוּ`; *sánutya* `מרוחק`; *tyájas* `עזיבה`. Names by hand: `בְּהוּגְ'יוּ`, `טוּגְרָה`, `וַדְהְרִימַטִי`, `שַׁיְיוּ`.
- **6.63:** *várīman* / *váriman* `מרחב` / `רוחב`; *suprāyaṇátama* `הנוח ביותר לדריכה`; *jūrṇín* `לוהט`; *gūrtámanas* `שמחשבתו מהללת`; *nr̥tú* `רקדן`; *ásakra* `שאינו חדל`; *stút* `שבח`. Names: `פּוּרַיָה`, `סוּמִילְהָה`, `פֵּרוּקָה`, `שָׁאנְדָה`, `פּוּרוּפַּנְתְהָא`.
- **6.64–6.65:** *avātá* 1 `בלי רוח`; *pr̥thuyāman* `רחב־המסע`; *pitubháj* `נוטל־המזון`; *divojā́* `יליד־השמים`; *aruṇayúj* `רתום, אדמדם`; *adrisānu* `(השוכן) ברכס הסלע`; *bharadvājavát* `כמו (אל) בְּהַרַדְוָאגַ'ה`.
- **6.66:** *areṇú* `בלי אבק` (6.62.6b `שאין בו אבק`); *dā́dhr̥vi* `מחזיק איתן`; *stauná* `עצל (?)`; *sváśocis* `שבערתו משלו`; *róka* `נצנוץ`; *anená* `בלי צְבָיִים (?)`; *árathī* `מי שאינו רוכב־מרכבה`; *anavasá* `בלי עצירה`; *tarutár* `מכריע`; *dártar* `בוקע`; *tr̥ṣucyávas* `נע בצמא`; *arcátri* `מזמר`; *bhrā́jajjanman* `שלידתו מבזיקה`; *havás* `קריאה`.
- **6.67:** *raśmán* `מושכה`; *yámiṣṭha* `המרסן ביותר`; *apnasthá* `עומד במעש (?)`; √*śrudhīy* `אמר "שְׁמַע" (?)`; *pūtábandhu* `טהור־הקרבה`; *vigrá* `רב־המרץ (?)`; *sábhr̥ti* `בן אותו הגידול (?)`; *viśvajinva* `מקדם־הכל`; *yuvádhita* `שקבעתם`; *óhas* `ערך (?)`; *áyajñasac* `שאינו נלווה לזבח`; *kīstá* `מרנן (?)`.
- **6.68:** *dāśvàdhvara* `מגיש־הטקס`; √*bhañj* `שבר`; *sutrātrá* of wealth `שמחלציו טובים`; *máhivrata* `גדול־התקנה`.
- **Recorded splits:** √*yam* `ריסן` with *sám* (6.67.1c; as *yatáraśmi*), `הורם` with *úd* (6.68.1a); *juhū́* of Agni `לשון` (6.66.10b, as 7.3.4d); √*sphr̥̄* `קפץ` (6.67.11c); *nákis* with a 2nd person `לעולם אינכם` (6.67.10d); *gó* m. of Dawn's team `השוורים` (6.64.3b). **Collisions:** *juhū́* and *jihvā́* `לשון`; *tarutár* and *tárutra* `מכריע`; *havás* and *háva* `קריאה`; *dártar* and √*bhid* `בקע`; *arcátri* and √*r̥c* `זימר`.
- Review: reviewer 2; 14 `>` lines. *anená* `צְבָיִים (?)` ("without deer"; "without guilt" would be *anenā́ḥ*); √*dhā* middle "receive"; vocalized: `הַקְּרָבִיִּים` (bare: "entrails"), `עושר שָׂמִים` (bare: "wealth of heaven").

### 11.81 RV 6.69–6.75 (Book 6, translator 3 = part 11; merged 2026-12-23)
- **A formula row for §8:** `raksa makir no aghasamsa isata` → `גונן; אל ישלוט בנו אף מקלס־רע` (6.71.3d, 6.75.10d); `aditih sarma yachatu` → `אדיטי תושיט מחסה` (6.75.12d, 17d).
- **6.69–6.70:** *madapati* `אדון־ההתבסמות`; *panayā́yya* `ראוי להתפעלות`; *agrādvan* `האוכל־ראשון`; *katará* `אחד מן השניים`; *aktú* "ointment" `משחה`; *madhudúgha* `חולב־דבש`; *bhū́ridhāra* `רב־זרמים`; *krámaṇa* `פסיעה`; *sávrata* `שתקנתו אחת`; *ghr̥tapŕ̥c* `ממוזג בחמאה מזוקקת`; *ghr̥tāvŕ̥dh* `הגדל בחמאה מזוקקת`; *hotr̥vū́rya* `בחירת כוהן־הקריאה`; √*mikṣ* `ערבב`; *mádhuvrata* `שתקנתו דבש`; *viśváśambhū* `מביא־האושר לכול`.
- **6.71–6.72:** *sávana* 2 `האצה`; √*pruṣ* `התיז`; *híraṇyajihva* `בעל לשון־הזהב`; *pratidoṣám* `לעת ערב`; *áyohanu* `שלסתו מתכת`; *róhas* `מרום`; *pariṣṭhā́* `המקיף`; *ánapinaddha* `שאינו קשור`; *jágatī* `נעה`.
- **6.73–6.74:** *adribhíd* `מבקיע־הסלע`; *dvibárhajman* `שמסלולו כפול (?)`; *prāgharmasád* `היושב־קדימה אצל החלב החם (?)`; *parācaís* `הלאה`; √*gopāy* `היה רועה`; √*sumanasy* `בהיותו טוב־לב`.
- **6.75, the weapons:** *várman* `שריון`; *dhánus* / *dhánvan* `קשת`; *jyā́* `יֶתֶר`; *ā́rtnī* `קצה־הקשת`; *iṣudhí* `אַשְׁפָּה`; *íṣu* `חץ`; *bāṇá* `חץ־קנה`; *śaravyā̀* `יְרִיָּה`; *aśvā́janī* `שוט־סוסים`; *hastaghná* `מגן־היד`; *rathavā́hana* `נושא־המרכבה`.
- **6.75, the rest:** *jīmū́ta* `ענן־סערה`; *ánāviddha* `שלא ננקב`; *apakāmá* `היפך־חשק`; √*śiñj* `זמזם (?)`; *ciścā́* `צִ'ישְׁצָ'א`; *sáṅkā* `תגרה`; √*kam* `חשק`; *suṣārathí* `עגלון טוב`; √*panāy* `התפעל`; *vŕ̥ṣapāṇi* `שפרסותיו פרים`; *prápada* `קצה הרגל`; *svāduṣaṃsád* `היושב־יחד־אצל־המתוק`; *citrásena* `שצבאו מבהיק`; *íṣubala* `שכוחו חיצים`; *satóvīra* `גיבור כאחד`; *vrātasāhá* `גובר־על־חבורות`; *ŕ̥jīti* `הולך־הישר`; *ā́lākta* `משוח ברעל`; *rúruśīrṣan* `שראשו ראש־צְבִי`; *parjányaretas* `שֶׁזַּרְעוֹ פַּרְגַ'נְיָה`; *bráhmasaṃśita* `מחודד־בנוסח`; √*śiṣ* `השאיר`; √*chad* `כיסה`; *níṣṭya* `נוכרי`.
- **Recorded splits:** √*ji* `זכה ב־` with cows, race and regions (6.75.2, 6.73.3a) / `ניצח` (6.69.8, 6.75.1c, 5d, 18d); *pāṇí* `כף` / `פרסה` of a horse (6.75.7a); √*vr̥* 1 with *abhí* `כיסה` (6.70.4a); *sā́nu* `גב` of a horse (6.75.13a, as 1.32.7b). **Collisions:** *sávana* 2, *sávīman* and *prasavá* `האצה`; *raśmí* `מיתר` beside *jyā́* `יֶתֶר` in one hymn; *áhi* in 6.75.14a is a plain snake, in a simile.
- Review: reviewer 2; 5 `>` lines. F36, F37 (§8). *raśmí* `המיתרים` "the reins" stays beside `יֶתֶר` in 6.75; √*prath* `הפיץ`; vocalized: `לִחְיוֹת`, `שֶׁזַּרְעָהּ`.

### 11.82 The second reading of RV 6.1–6.34 and the consistency pass over the six Rigveda books (Round 12 run 1, reviewer 3; merged 2026-12-23; tables in `25-ריגוודה-ספר-ו/project.md`)
**Binding for the later Rigveda books (8, 9, 1, 10):**
- √*puṣ* transitive `הביא לשגשוג`, intransitive `שגשג`. √*tr̥̄*, √*tūrv*, *turváṇi* "cross, overcome" `עבר את` (the fixed adjective *duṣṭára* `שקשה לעבור עליו`). √*sādh* intransitive `בא להצלחה`. √*yā* 2 "implore" `התחנן על`.
- *prámati* `דאגה ל־` (bare: "worry"). *dā́nu* `נטף` (2.41.6b too). *dādhāra* `מחזיק`, but `החזיק` in a row of past deeds (3.32.8c, 6.44.24d, 6.47.4d). *ádhrigu* `שאין לעצור אותו`, *avartrá* `שאין לחסום אותו`.
- *svādú* `טעים`, *mádhumant* `מתוק`. *ardhá* `חצי` / `צד` by sense.
- "His mothers" `אימותיו` (`אמותיו`: "his forearms").
- **A vocative beside a noun takes `(אתה)` / `(אתם)` or moves**; a name in the nominative stands beside its verb.
- **Vocalized wherever the bare form is misheard:** 2nd-person imperatives (`שְׁתֵה`, `הָבֵא`, `הוֹשֵׁט`, `עִזְרוּ`, `גְּבַר`, `דְּחֹף` …), `שָׂמוּ`, `שַׂמְתָּ`, `שָׂמִים`, `לַגָּדוֹל`, `לִחְיוֹת`, `חָפֵץ`, `תְּקָפִים`, `הַקְּרָבִיִּים`, `גדול־הָרֵעוּת`, `הָעוֹבֵר`.
- **√*bhū* `נהיה` has two vowels: present *bhavati*, *bhavasi* `נִהְיֶה`, past *abhavat*, *abhūt*, *babhū́va* `נִהְיָה`.** The pass vocalized twelve presents as pasts by script; the coordinator found them by reading each vocalized form beside the Zurich tag and corrected them (2.1.4b, 9c; 3.5.4a; 3.8.4b; 3.18.5b; 3.29.11b; 3.53.8a; 5.3.1b, 2a; 5.81.4d, 5b; 7.83.2b).
- *taráṇi* `החש` (vocalized `הֶחָשׁ`): it can still be heard as "who feels"; no free word was found.

### 11.83 2026-12-23 harmonization (after Round 12): the independent reading of the lines that the consistency pass changed (`../reports/round-12/harmonization-batch-V.md`)
2026-12-23 harmonization (after Round 12): of the 553 changed lines of Books 7, 2, 3, 4, 5 (and 10.18) and by the patterns found in them, 110 `>` lines of the six books changed; binding from here: *ā́* √*bhaj* `תן … חֵלֶק` (never `חַלֵּק`: 4.32.21c, 7.27.1d); a feminine plural or dual addressee (rivers, Dawns, doors, goddesses, the two halves) takes a feminine imperative (`הֱיֶינָה`, `הוֹשֵׁטְנָה`, `הִפָּתַחְנָה`, `מַלֶּאנָה`, `הַעֲבֵרְנָה`, `שְׁמֹרְנָה`, `שֵׂמְנָה`, `שַׁחְרֵרְנָה`), but where a stanza speaks to `שמים וארץ` in the masculine throughout, it stays (6.50.3, 6.70, 7.53); the Dawns `השחרים` take feminine adjectives and verbs (`הזורחות`, `רבות`, `הקדמונות`); *sá* before a 2nd-person imperative `(אתה) הוא`; √*pī* causative `הִגְאָה` / `הַגְאוּ` (not `הגיא`); the goad, absolute, `הַמַּלְמָד`; `כְּאָב` "like a father" ("pain"); F14b and F7 vocalized (`הָבֵא להצלחה`, `רַחֵם`); an imperative whose bare form is a past or a noun is vocalized where its line has no `!`, or has another vocalized imperative (`שֵׁב`, `לֵךְ`, `הוֹבֵל`, `הַפְנֵה`, `עֲשׂוּ` …).

**The imperatives that are also a past are always vocalized** (the lead, 2026-12-23; 73 more `>` lines of Books 7, 2, 3, 4): `הֱיֵה`, `הֱיוּ`, `עֲשֵׂה`, `עֲשׂוּ`, `שְׁתֵה`, `שְׁתוּ`, `נִסְכוּ`, `שְׂבַע` – also in a line that ends with an exclamation mark, since the reader meets the word first. The past (`היה`, `עשה`, `שתה`) stays bare.
