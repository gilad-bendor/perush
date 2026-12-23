# Notes – CHU7 (translator T1; 293 clauses, 7.1.1a–7.26.2l)

All fifteen rungs were read in Sanskrit, with the commentary ascribed to Śaṅkara (in the TEI), before the frame was written; then drafted and compared with Hume 1921 (no sentence of Hume is missing in the base, except the doubled last sentence: *Base slips*). Three passes: (a) fidelity (every gloss printed and read; 7.4.2a, 7.16.1a–b corrected),
(b) consistency (`verify --strict`: 0 problems, 0 repeated-line differences; the frame, the list of sciences, the directions are each written by one function, and a script counted 14 copies of every frame line and 8 of the *vijijñāsa* pair), (c) Hebrew (7.5.3d–e). `check_bible_quotes.py` 0 on the annotated, intro and built files.

## Decisions
- **The frame (7.1.5a–e)** as in §5.12.2, no change. The slots: *nāman* `השֵׁם` (`לַשֵּׁם`), *vāc* `הדיבור`, *manas* `המחשבה`, *saṃkalpa* `הכוונה`, *citta* `תשומת־הלב`, *dhyāna* `ההגות`, *vijñāna* `ההבנה`, *bala* `הכוח`, *anna* `המזון`, *ap* `המים`, *tejas* `הזוהר`, *ākāśa* `החלל`, *smara* `הזיכרון`, *āśā* `התקווה`; after them *prāṇa* `הנשימה`. Fifteen different words, all from the corpus but `תשומת־הלב`.
- ***kāmacāra*, *yathākāmacāra*** `הולך כחשקו` (7.1.5b, 7.25.2d), *akāmacāra* `אינם הולכים כחשקם` (7.25.2f). 8.1.6, 8.4.3, 8.5.4 should copy 7.25.2d.
- ***bhūman*** `השפע`: by meaning (MW "abundance, plenty"; the commentary: great, unsurpassed, much), and free: AB 8.5.4 and CHU 1.5.4 have the same word, the RV's *bhū́man* is another ("earth, region"). It is the noun of *bhūyas* `יותר`. Hume "Plenum" and the common "the Infinite" are in the note and a footnote (7.23.1a). *alpa* `המועט` (7.23–24), `הקטנים` of people (7.6.1i), `מעט` with *vid* (7.5.2d).
- ***saṃkalpa / saṃ-√kḷp*** 7.4.2: the noun is `כוונה`, *saṃkalpayate* `מתכוון`; the simple middle is `התכונן` (MW, citing this Upaniṣad: "to be brought about, come into existence", "to be in order or ready"), so that the pun stays in one Hebrew root (כון); *kḷpta* `מכוונים`. The commentary hears "as if they had intended"; Hume "were formed". (Review R4; the draft had `התכוונו`.)
- ***citta*** `תשומת־לב`, *cetayate* `שׂם לב`, *acitta* `חסר תשומת־לב`: 7.5.2 shows that it means presence of mind. PRU, SVU `תודעה / מחשבה`, KSU `דעתו`: a split by sense, already in §5.12.
- ***mati*** `החשיבה` (AIU `רעיון`): it has to carry √*man* `חשב` of its own frame, and to differ from *manas* `המחשבה`.
- ***niṣṭhā, nis-√sthā*** `ההתמדה, התמיד`, marked at 7.20.1a only: "stand out to the end": Hume "grow forth", the commentary devotion to the teacher, 6.9.1 `מכינים`.
- ***sukha*** `נחת` (KU, KSU, SVU), the opposite `סבל` (7.26.2b). It is also the word of *ka* (4.10).
- ***ati-√vad, ativādin*** `מתעלה בדיבורו (על הכול)`: BAU 3.9.19 `עלית בדיבורך על`. The hitpael avoids the gated string `עולה`. MUU 3.1.4 has another construction.
- ***satyena*** 7.16.1 `על ידי האמת`: `באמת` would read as "really".
- ***svarāj*** `מולך־בעצמו` (AB 8.12, 8.14), *anyarājan* `אחרים מולכים בהם`.
- ***ahaṃkārādeśa*** `ההוראה בלשון 'אני'`, *ātmādeśa* `ההוראה בלשון 'הנפש'`: not the "ego" of the later systems (SVU 5.8 `עשיית־האני`); the note says so. ***aham evedaṃ sarvam*** `אני עצמי כל זה`: *eva* `עצמי` as in 5.2.6f; the note says that it closes a list of directions.
- ***ātmakrīḍa, ātmarati*** `שמח בנפש`, `מתענג בנפש`: MUU 3.1.4.
- ***tejas*** `הזוהר` bears 7.11: the heat before the rain (`יוקד, לוהט – יירד גשם!`), then lightning. Note at 7.11.1a.
- ***smara*** `הזיכרון` (KSU 2.4 `הכיסופים`), and *smṛti* 7.26.2i also `הזיכרון` (AIU 3.2).
- ***sattva*** 7.26.2 `המהות` (KU 6.7); MUU has `הבהירות` for *viśuddhasattva*: a split, open to the coordinator. *śuddhi* `ניקיון`, as *śuddha* `נקי` in ch. 5.
- ***anu-√bhū*** 7.3.1b `תופס` (6.7), of a fist and of the mind.
- **Overruled in §5.12:** nothing.

### The refrains (copy character for character)
| Sanskrit | Hebrew | First copy |
|---|---|---|
| *sa yo X brahmety upāste* | `מי שסוגד לX כִּבְרַהְמַן –` | 7.1.5a |
| *yāvad X-sya gataṃ tatrāsya yathākāmacāro bhavati yo X brahmety upāste* | `עד היכן שX מגיע – שם הוא הולך כחשקו, מי שסוגד לX כִּבְרַהְמַן."` | 7.1.5b |
| *asti bhagavo X-ād bhūya iti / X-ād vāva bhūyo 'stīti / tan me bhagavān bravītv iti* | `"היש, נכבד, יותר מן X?"` / `"יש ויש יותר מן X."` / `"את זה יאמר לי הנכבד!"` | 7.1.5c–e |
| *X vāva Y-ād bhūyaḥ* / *X upāssveti* | `"X הוא יותר מן Y.` / `סגוד לX!` | 7.2.1a, 7.1.4c |
| *dhruvān dhruvaḥ pratiṣṭhitān pratiṣṭhito 'vyathamānān avyathamāno 'bhisidhyati* | `הוא זוכה בעולמות …, ביציבים – והוא יציב, במבוססים – והוא מבוסס, בשאינם מתערערים – והוא אינו מתערער;` | 7.4.3b |
| *draṣṭā bhavati śrotā bhavati …* | `נעשה רואה, נעשה שומע, נעשה חושב, נעשה משכיל, נעשה עושה, נעשה מבין` | 7.8.1f |
| *X tv eva vijijñāsitavyam iti / X bhagavo vijijñāsa iti* | `אבל את X עצמו/ה יש לבקש להבין."` / `"את X, נכבד, אני מבקש להבין."` | 7.16.1c–d |
| *sa evādhastāt … / sa evedaṃ sarvam* | `הוא עצמו למטה, הוא למעלה, הוא במערב, הוא במזרח, הוא בדרום, הוא בצפון;` / `הוא עצמו כל זה.` | 7.25.1a–b |
| *evaṃ paśyann evaṃ manvāna evaṃ vijānan* | `מי שרואה כך, חושב כך, מבין כך` | 7.15.4b |

### The list of sciences (7.1.2 = 7.1.4 = 7.2.1 = 7.7.1)
Marked `*…*` at 7.1.2 only; one note, one footnote. *vedānāṃ veda* `וֵדַת הוֵדוֹת`; *pitrya* `(טקסי) האבות`; *rāśi* `(תורת) המספרים`; *daiva* `(תורת) האותות`; *nidhi* `(תורת) המטמונים`; *vākovākya* `(אמנות) הוויכוח`; *ekāyana* `(תורת) הדרך האחת`; *deva-, brahma-, bhūta-, kṣatra-, nakṣatravidyā* `ידיעת האֵלִים, ידיעת־בְּרַהְמַן, ידיעת היצורים, ידיעת השלטון, ידיעת הכוכבים`; *sarpadevajanavidyā* `ידיעת הנחשים והמון־האֵלִים`.
Beside BAU 2.4.10, 4.1.2 (4.5.11): common to both are the three Vedas and *itihāsa-purāṇa* (`סיפור־המעשה`, `מסורת־הקדם`, copied). BAU has *atharvāṅgirasa*, *vidyā, upaniṣad, śloka, sūtra* and the commentaries; here *ātharvaṇa* and the practical sciences. The grammar also allows *pitryaṃ rāśim* and *daivaṃ nidhim* as pairs (in the note).

## Beside the rest of the corpus
| Here | There | What differs |
|---|---|---|
| 7.1.1 | TU 3.1 | the same request; there it names *brahman*, here the object is missing |
| 7.1.3 | MUU 3.2.9 | *tarati śokam*: there of the knower of *brahman*, here of the self |
| 7.15.1b | BAU 2.5.15, PRU 2.6 | the spokes: there in the self, here in the breath |
| 7.15.4a | 5.1.15c | the same clause; there of the powers, here of father, mother, teacher |
| 7.24.1 | BAU 4.3.23–31, 2.4.14 | there seeing no other is a riddle (deep sleep, after death) to be explained; here it is the definition of fullness, and joy |
| 7.25.1d | 5.2.6f | there a wish in a rite (*asāni*), here a statement |
| 7.25.2c | MUU 3.1.4 | two compounds are the same; *mithuna* and *ānanda* are added here |
| 7.26.2b | MUU 3.1.3 (*paśya*), SVU 2.12 | the seer sees no death / the yogin has none |
| 7.26.2j | KU 6.15, MUU 2.2.8, 3.2.9 | there the knots are cut by seeing; here by pure food, and memory |

## New words and names
*vākovākya, ekāyana, pitrya, rāśi* (above) 7.1 | *hṛdayajña* `קרוב ללב`, *adharma* `אי־משפט` 7.2 | *āmalaka* `פרי אַמְלָה` (not transcribed: `אמלק`), *kola* `שיזף`, *akṣa* `אגוז־קובייה`, *muṣṭi* `אגרוף`, √*manasy* `חשב במחשבתו` 7.3 | *īray* `הניע`, *saṃkḷpti* `התכוננות`, *abhi-√sidh* `זכה ב־` 7.4 | *śuśrūṣante* `רוצים לשמוע` 7.5 |
*āpāda* `שכר`, *kalahin* `בעל מריבה`, *upavādin* `מוציא דיבה`, *prabhu* `רב־יכולת`, *mahattā* `גדוּלה` 7.6 | *ākampay* `הרעיד` 7.8 | *suvṛṣṭi* `גשם טוב`, *vyādhīyate* `חולה`, *tṛptimat* `שָׂבֵעַ` 7.10 | *ni-√śuc* `יקד`, *ni-√tap* `לוהט`, *āhrāda* `קול רעם`, *bhāsvat* `מאיר` 7.11 | *asaṃbādha* `שאין בו דוחק`, *urugāyavat* `רחב־צעד` 7.12 | *amogha* `לא לשווא`, √*indh* `הצית` 7.14 |
*dhik* `בוז`, *X-han* `הורג X`, *śūla* `שיפוד`, *apa-√hnu* `הכחיש` 7.15 | *kṛti* `עשייה` 7.21 | *kṣayyaloka* `שעולמותיו כלים` 7.25 | *āvirbhāva, tirobhāva* `הופעה, היעלמות`, *āhāra* `מאכל`, *vipramokṣa* `שחרור`, *kaṣāya* `כתם` 7.26.
**Names:** Nārada `נָארַדָה`, Sanatkumāra `סַנַטְקוּמָארָה` (§3.1). **Skanda** `סְקַנְדָה` 7.26.2l: new, for the table.

## Base slips
- **7.16** has no analysis in DCS. Parsed by hand: 7.16.1a *eṣa, tu, vai, ativadati* (*ati-√vad*, pres. 3 sg.), *yaḥ, satyena, ativadati*; b *saḥ, aham, bhagavaḥ, satyena, ativadāni* (subj. 1 sg.), *iti*; c *satyam, tu, eva, vijijñāsitavyam* (gerundive of the desiderative of *vi-√jñā*), *iti*; d *satyam, bhagavaḥ, vijijñāse* (pres. mid. 1 sg.), *iti*.
- **Words DCS lacks or has under a neighbour**, supplied from the clause line: 7.2.1a *vāva*; 7.2.1b–c *hṛdayajña, ahṛdayajña*; 7.2.2b *yathākāma-*; 7.2.2d *vāva*; 7.4.3e; 7.5.2a *cittātmāni*; 7.9.1d (all six); 7.11.1d *tiraścībhiḥ, āhrādāḥ*. DCS splits *vāva* as *vā ava* from 7.7 on.
- **7.4.1d, 7.5.1e** *nāmnīyūati* for *nāmnīrayati*. **7.6.2c** *dyānād*. **7.12.1d–e** *sṛṇoti*. **7.12.2e** *ākāśad*. **7.13.1b** *a smaranto* divided.
- **7.8.2a** without *brahmety* (GRETIL, TITUS; Hume has it): supplied in `( )`. **7.14.2f** without *vāva*.
- **7.24.2b–c** *bravīmi* twice (GRETIL, TITUS; Senart omits one). **7.26.2l** once in GRETIL and TITUS; Hume has the sentence twice (the closing doubling): the line follows the base, the note says it.

## Open readings
- 7.1.2 the six marked names. 7.4.2e–k *saṃkḷptyai* (Senart *saṃkḷptyā*): "through" or "for the sake of". 7.20 *niṣṭhā*. 7.22.1b *nāsukhaṃ labdhvā*: literally "having got non-happiness, one does not act". 7.24.2b–c whether *bravīmi* repeats the denial (Hume) or opens 7.25 (the commentary). 7.26.2h *āhāra*: food, or all that the senses take in (the commentary). 7.26.2i *smṛti*: memory, or tradition (Hume).

## The text on its own terms
- A learned man confesses that his learning has not cured his grief (7.1.3); the teacher does not despise it: it is "name", and name too can be served, up to its limit (7.1.5).
- "More" (*bhūyas*) means that a thing contains what is below it: the fist holds two fruits (7.3.1), space holds sun and fire (7.12.1). The ladder does not climb from body to spirit: after understanding come strength, food, water, heat (7.8–7.11).
- Observed daily life is the proof: the absent-minded scholar "is not here" (7.5.2); ten days without food (7.9.1); the sultry air before rain (7.11.1); a crowd without memory (7.13.1); the pyre, where the son pushes his father's body with a stake and nobody calls him a murderer (7.15.3).
- The still earth and mountains "as it were" meditate; small people quarrel and gossip (7.6.1).
- After breath Nārada stops asking, and the teacher goes on by himself with "but" (7.16.1). The second chain runs inward: one acts only where one finds happiness (7.22).
- Fullness is defined by what is absent: no other to see (7.24.1). It rests on nothing, not even on "greatness", which people measure in cows, gold, slaves and wives (7.24.2).
- "I" and "the self" are put in the place of "it" in one formula (7.25): an exercise in speech, not a doctrine of the ego.
- The end is practical: clean food, a clean nature, a firm memory, the knots undone (7.26.2). The boy-teacher is called Skanda, another god who is "a boy".

## Key parallels
- 7.1.2 / 1 Kgs 5:13 (the list of a wise man's subjects); 7.1.3c / Eccl 1:18 (knowledge and grief: there its cause, here only no cure); 7.8.1b / Eccl 9:16 (wisdom and strength, the opposite verdict); 7.15.2c / Exod 21:17 (a word against father and mother); 7.25.1a / Ps 139:8 (above, below, everywhere: another, or no other).
- Slighter: 7.2.1c / Prov 18:21; 7.10.1c / Joel 2:23; 7.14.1a / Prov 13:12; 7.23.1b / Prov 15:16; 7.24.2a / Eccl 2:7. All in the apparatus, none in a line.

## For the consistency pass
- **To copy later:** 7.25.2d `בכל העולמות הוא הולך כחשקו.` ← 8.1.6, 8.4.3, 8.5.4 (*teṣāṃ sarveṣu lokeṣu kāmacāro bhavati*: plural `הם הולכים כחשקם`); *saṃkalpa* `כוונה` ← 8.2; *mahīyate*, *saṃpanna* open; *paśya* `הרואה`; `החוף שמעבר ל־` ← 8.4.
- Splits by sense: *vijñā* `הבין`, of sons and cattle `הכיר` (7.13.1d); *citta*; *sattva*; *smara*; *ekāyana* `מקום־הכינוס האחד` / a science; *prabhu*.
- Hebrew collisions: `הזיכרון` for *smara* and *smṛti*; `זכה ב־` for *abhi-√sidh* and √*ji*; `מגיע` for *gata* and *pra-√āp* (7.6.1h).
- One escape: 7.15.2b `[היתר שם: Tvaṣṭṛ …]` (*tvāstv* = *tvā astu*).
