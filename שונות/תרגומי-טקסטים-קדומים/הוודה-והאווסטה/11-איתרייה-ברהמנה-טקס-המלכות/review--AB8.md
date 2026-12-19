# Review of AB8 (Aitareya Brāhmaṇa, pañcikā 8) – Round 9 run 3, reviewer R2

Scope: all 227 DCS lines, read against the DCS line (lemma and morphology where a fix depended on them) and Keith 1920
(HOS 25, viii.1–28 = xxxvi.1–xl.5) khaṇḍa by khaṇḍa; the oath (15.1a–15.3a) and the anointing formulas (7.2a–7.9a,
13.2a, 18.1a) word for word; every Keith quotation in the notes checked against the OCR; the name escapes tested by
removing them and re-running `verify`; the פירוק scanned for words without a Hebrew (the translator's per-lemma
shortcut).

## Counts (lines fixed)
| Kind | Lines |
|---|---|
| fidelity (words omitted, added, misconstrued) | 9 (1.6a, 7.7a, 9.12a, 14.3a, 15.2a, 15.3a, 19.1a, 22.7a, 27.4a) |
| tense / mood / voice | 1 (7.8a; 19.1a's imperative counted under fidelity) |
| consistency (one Hebrew per lemma; corpus precedent; the shared AB7 line) | 10 (2.2a, 9.6a, 12.2a, 14.4a, 15.1a, 19.2a, 21.12a, 22.1a, 28.2a, 28.11a) |
| Hebrew (vocalized `אֶל` in the new wording) | (14.4a, 15.1a, 15.3a, 19.2a – counted above) |
| notes, פירוק, apparatus, intro | 1.6a, 22.7a (Keith misquoted); 7.6a, 7.7a, 9.12a, 15.1a–15.3a, 17.5a, 27.4a (פירוק); 14.3a, 19.1a, 14.4a, 28.2a notes; 21.12a, 21.14a (escapes); 9 הקבלה bullets; the intro (4 places) |
| **total `>` lines** | **20** |

After the fixes: `build AB8`; `verify AB8 --strict` 0 problems, 0 repeated-line differences; `check_bible_quotes.py` on
the annotated, intro and built files 0.

## Fixed lines
| Label | Before | After | Why |
|---|---|---|---|
| 1.6a | `היא מן הימים, (השיר) של בְּרַהְמַנַסְפַּתִי, בעל־המעלה – צורת …` | `היא מן הימים. (בית־הזמר) של בְּרַהְמַנַסְפַּתִי – בעל "מעלה": צורת …` | two statements, not one (Keith: "it is (that) of the days. (The Pragatha) addressed to Brahmanaspati contains (the word) 'up'"); *udvat* "containing *ud*", parallel to 2.1a *abhivat* `בעל "על־"` |
| 2.2a | `הבְּרִהַת הוא העליונות – בעליונות` | `הבְּרִהַת הוא המעלה – במעלה` | *śraiṣṭhya* `מעלה` (AB7 18.8b `ולמעלתו`); `עליונות` is *ātiṣṭha*'s (§11.41) – it had two lemmas |
| 7.7a | `ייעשה (לו) מעל לכול, לאחר (אחריו)` | `ביותר מן הכול נעשה (הטקס) בידו בשביל אחר` | *atisarveṇa ha asya parasmai kṛtam bhavati* (Keith: "by using too much it is performed by him for another"); the draft's Hebrew did not parse and lost *asya* |
| 7.8a | `"אבל זה שוב נפסל: שיוצקים עליו …` | `אבל את זה שוב פוסלים: "מי שיוצקים עליו …` | *paricakṣate* is active plural and the narrator's (Keith: "This again they reject"), not inside Satyakāma's quotation |
| 9.6a | `תחת שלטון הנֹּסַח` (×2) | `תחת שליטת הנֹּסַח` | *vaśa* `שליטה` (AIU); `שלטון` is *kṣatra*, the subject of the same sentence |
| 9.12a | `יסדרו (אותו) לי האֵלִים` | `בי הסתדרו, למען האֵלִים` | *mayi devebhyaḥ kalpata*: 2 pl. imperative to the quarters, *devebhyaḥ* dative (Keith: "In me be ye ordered for the gods"); the draft made the gods the subject; פירוק *astu* `("אתה")` → `("יהיה")` |
| 12.2a | `האמיתי ביותר, המביא־אֶל־המטרה ביותר` | `הממשי ביותר, המיטיב להעביר יותר מכולם` | the same Sanskrit as AB7 16.9b: the later copy copies the first (`האמיתי` is *satya*'s); AB7 16.9b in turn takes this line's `החסון ביותר` / `הגובר ביותר` (review--AB7.md) |
| 14.3a | four `…` in the line | the repeated phrases written out | the source has them in full: a `>` line may not omit base words (the note said the abbreviation was "for readability"); also a doubled `קוראים להם` removed |
| 14.4a, 15.1a, 15.3a, 19.2a | `לעליונות, לבכירות, לגובה` | `אֶל המעלה, אֶל העליונות, אֶל הגובה` | *śraiṣṭhya* `מעלה`; *atiṣṭhā* is the list's *ātiṣṭha* `עליונות` (§11.41; Keith "pre-eminence" in both); the draft gave *atiṣṭhā* `בכירות` and *śraiṣṭhya* the list word |
| 15.2a | `שבו תמות – כל מה שבין שניהם:` | `שבו תמות – (מה ש)בין שניהם:` | the oath: *tad ubhayam antareṇa* "between those two" – `כל` is not in the source |
| 15.3a | `שבו אמות – כל מה שבין שניהם:` | `שבו אמות – (מה ש)בין שניהם:` | the king's copy, as 15.2a; פירוק: *yām* `("אם")` → `("ש־")`, *lokān* `("את העולם")` → `("העולמות")`, *me* `("שלי")`, the five *aham* accounted |
| 19.1a | `יצקו עליך` (×6), four `…` | `יצקו נא עליך` (×6), written out | *abhiṣiñcantu* is an imperative (the translator's own note: "יצקו נא"); `יצקו` read as a past, like 14.1a; and the abbreviations, as 14.3a |
| 21.12a | `סַמְוַרְטָה אָאנְגִירַסָה על מַרוּטָּה אָאוִיקְשִׁטָה` | `סַמְוַרְטָה בן אַנְגִּירַס על מַרוּטָּה בן אָוִיקְשִׁיט` | *āṅgirasa* `בן אַנְגִּירַס` (AB7 17.3d); *āvikṣita* `בן אָוִיקְשִׁיט` as in the verse 21.14a; the old Hebrew failed the Aṅgiras name gate and was silenced by an escape that spoke of Marutta (below) |
| 22.1a | `אוּדַמַיָה אָאטְרֵיָה` | `אוּדַמַיָה בן אַטְרִי` | *ātreya* `בן אַטְרִי` (22.4a, 22.6a, 22.7a; AB7.1-12 1.2j) |
| 22.7a | `ביקש (עוזרים) מן הפָּארִיקוּטוֹת באַוַצַ'טְנוּקָה` | `באַוַצַ'טְנוּקָה – … ביקש פָּארִיקוּטוֹת` | *pārikuṭān* is the direct object of *praipsat* (Keith: "sought for attendants"), not a source; *avacatnuke* goes with *dattvā* (Keith: "having given at Avacatnuka") |
| 27.4a | `אני זה, את היא; … בואי, נובילה … שמרי!` | `אני זה, אתה הוא; … בוא, נוביל … שמור!` | the base reads *sa tvam* (masculine) twice; the feminine came from the wedding formula's *sā*, which the base does not have; the wedding echo stays in the note and the הקבלה. פירוק: *sa* `("שנינו")`, *me* `("אני")`, *bhuvaḥ* fixed |
| 28.2a, 28.11a | `האלוהויות` | `האֵלִים` | *devatā* `אֵלִים` in every other text of the corpus (AB7.19-34 23.1a, AIU, KSU; §11.42 the singular `האֵל`); `אלוהויות` is the root of `אֱלֹהִים` |

Notes and apparatus:
- **Keith misquoted:** 1.6a ("the same, undivided; the Brāhmaṇaspatya with *ud*…" → his "the same, and unaltered; it
  is (that) of the days. (The Pragatha) addressed to Brahmanaspati contains (the word) 'up'"); 22.7a ("Weary… he sought
  helpers… to give the gifts away" → "Atreya, having given at Avacatnuka, Wearied, sought for attendants").
- **The escapes.** No `[היתר שער: …]` is left in this project's files (the translator's lesson in `project.md` says one
  was removed). Of the `[היתר שם: …]` escapes: 11.1a (*vṛtrāṇi*), 12.5a and 17.5a (*virāj* as a title), 21.5a
  (Somaśuṣman) are real – each silences only the row it names. **21.12a's escape** ("מַרוּטָּה – שם של מלך") silenced
  nothing about Marutta (the Maruts row is RV-only) but did silence the **Aṅgiras** row: `אָאנְגִירַסָה` lacked
  `אנגירס`. Fixed in the line (above) and the escape removed; 21.14a's identical escape silenced nothing and was
  removed. An `[היתר שם: …]` silences every name row of its entry (`vedic_tools.py` line 962) – worth a tool fix that
  checks the named word (reported).
- פירוק segments added where the grammar was unclear: 7.6a and 27.4a *bhuvaḥ* `("בְּהוּוַס")` (was `בְּהוּר`), 7.8a
  *yat*, 15.1a / 15.3a *ā … ā* `("–" / "ועד")`, *tām* (the *-tām* of *paramatām*), *vindeta* gloss "למצוא", 17.5a
  *rājānām* (DCS's genitive plural; read *rājānam*, as 12.5a) and *viśvasya*. Particles elsewhere left as they are.
- 14.3a, 19.1a notes now say the repeats are written in full; 14.4a note on *śraiṣṭhya* / *atiṣṭhā*; 28.2a note on
  *devatā*; 27.4a note on the masculine.
- The nine הקבלה bullets now say "מוטיב משותף לתרבויות שלא נפגשו".
- Intro: `תחת שלטון הנֹּסַח` → `תחת שליטת הנֹּסַח`; "ומלך אחד ששיקר לכוהנו" → "ושליט אחד, שלא היה מלך" (Atyarāti is
  *arājā*, 23.14a); "והוא נשבע עם המלך בנוסח הנישואין" → "והוא פונה אל המלך בנוסח הנישואין" (27.4a is no oath); the
  `…` sign no longer describes abbreviated repeats.

## Checked and kept
- **The oath** (15.2a): *yāṃ ca rātrīm ajāyathāḥ* `בין הלילה שבו נולדת`, *yāṃ ca pretāsi* (periphrastic future)
  `ובין (הלילה) שבו תמות`, *iṣṭāpūrtaṃ te lokaṃ sukṛtam āyuḥ prajām* (five objects, in order), *vṛñjīya* (opt. 1 sg.)
  `אחטוף ממך`, *yadi me druhyeḥ* (opt. 2 sg.) `אם תשקר לי` – right after the `כל` fix; the king's first-person copy
  (15.3a) mirrors it exactly; 19.2a and 23.15a–16a use the same √*druh* `שיקר` and *śāpayitvā* `אחרי שהשביע`.
- **The anointing formulas:** 7.2a–7.5a word for word (*prasave* `בהנעת`, *bāhubhyām* `בזרועות`, *hastābhyām*
  `בידי`, *tejasā / varcasā / indriyeṇa* `בזוהר / בהדר / בעוצמת`, *balāya śriyai yaśase 'nnādyāya* `לכוח, להצלחה,
  לכבוד, למזון הראוי לאכילה`), identical in 7.7a and 7.9a; the pointers in 13.2a / 18.1a; 12.4a / 17.4a follow the
  source's different order of the Maruts and the Sādhyas.
- The kings' formula (21.1a–23.1a) identical in every copy; the purohita refrain (25.2a–27.3a) identical.
- Gate hits: `טוב` (1.4a *vaso*, 13.1a / 18.1a *sukratu*, 26.12a *vasīyas*), `ברך` (6.2a / 6.4a *jānu*), `הטובה`
  (7.4a *bhadrā*) – all licensed by their source word.
- 28.4a `כשמישהו מת` (DCS *enām* is feminine; Keith "When a man dies") kept.

## Base gaps
- **Confirmed:** 11.1a–11.3a (the *prapada* joins garbled; 11.2a breaks off – Keith has "with [cattle] … For the
  booty, O purifying one, thou dost plunge"); 19.2a lacks *vairājyam* – but Keith's list lacks it too ("self rule, supreme authority, kingship"),
  so this is the edition's text, not a DCS gap (the translator's note should say so); 19.1a *adhiṣṭhāya*;
  9.9a *eṅkṣva*; 28.16a (rain → lightning) not in Keith.
- **Added:** 17.5a *rājānām* (DCS) for *rājānam*.

## Open questions
- 27.4a: masculine (the base) or feminine (the wedding formula) – changed to the base; the coordinator may restore the
  feminine with a `[סטייה …]`-style note if the allusion is preferred.
- *samṛdh* is `הצליח` in AB 7.19–8 and `קיים` / `התקיים` in AB7 18.12b and ŚB 1.8.1: one should be chosen.
- 7.6a *imam eva praty annam adyāt* `זה לבדו יאכל מזון כנגד (אחר)` (Keith only "May he eat food") – kept with `?`.
- 7.9a *āpnot* (Keith emends *āptoḥ*) – the Hebrew follows the base.
