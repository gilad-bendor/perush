# Notes – BAU3.7-9 (translator T2; 292 clauses, 3.7.1a–3.9.28o)

Compared with Hume 1921 section by section, after drafting from the Sanskrit (exception: his 3.9.26–28 was already on my screen when I wrote those lines). Śaṅkara's commentary (GRETIL) was consulted on the hard places, not read through.
Three passes done: (a) fidelity (every distinct gloss of the פירוק read as lemma + sense + form), (b) consistency (`verify --strict` 0; one repeated-line difference, 3.9.12e / 15e, justified below), (c) Hebrew. `check_bible_quotes.py` 0. Hume's quotations were compared with the OCR by script.

## Decisions
- **3.7.3a, the frame (21×):** *antara* + ablative `פנימי מ־` (Śaṅkara, and the name *antar-yāmin*), not Hume's "other than". *eṣa ta ātmā* `זו הנפש שלך`, as 3.4.1c (same Sanskrit), against the draft `הוא נפשך`. *śarīra* `גוויה`.
- ***sūtra*** `החוט`; ***antaryāmin*** `המרסן־מבפנים` (√*yam* of the reins), masculine beside `הנפש`, as in the source.
- ***akṣara*** `הבלתי־כלה`; "syllable" only in the note. The 23 negatives of 3.8.8a: adjectives `לא X`, nouns `בלי X`; *anantaram abāhyam* `אין לו תוך ואין לו חוץ`.
- **3.8.11a = 3.7.23b**, one Hebrew, though the gender differs (n. / m.).
- ***vi-√vac*** `ענה על` (3.8.1b, 3.8.5a, 3.9.26s): `השיב` forms hit the שבת gate.
- **3.9.1–9:** *mahiman* `גדולה`; *adhyardha* `אחד וחצי`, and its pun *adhyārdhnot* `צמח והוסיף`; *tyad* `'ההוא'` (2.3.1e).
- **3.9.10–17:** clause b opens with the vocative that the base cuts off from a. Clause d (*vadaiva śākalya tasya kā devatā*) is Yājñavalkya's, e is Śākalya's: the base has no change of speaker (so Hume); Śaṅkara splits d. *vadaiva* `רק אמור`; *sa vai veditā syāt* `הוא אכן יהיה יודע` (review R2: the optative; `הוא הוא` is only *sa eṣaḥ*, clause c). *parāyaṇa* `יעד אחרון`, also 3.9.28n.
- **3.9.20–24:** *kiṃdevata* `מי האֵל שלך`; *prati-√sthā* `מבוסס על`; *hṛdayena … jānāti* impersonal plural `בלב מכירים`.
- **3.9.26k–p:** the neti-neti set word for word as in `renderings.md` §5.10.2.
- ***aupaniṣada*** (3.9.26r) `של תורת־הסוד`: at this date *upaniṣad* is the hidden connection a teacher reveals, not a kind of book (as 2.1.20). Hume: "taught in the Upanishads".
- ***na mene*** `לא ידע` (= 2.1.16b). ***ati-√kram*** `עבר אֶל מעבר`: the *ati-* thread of 3.1–3.6 goes on (*ativyādhin*, *ati-√vad*, *atyakrāmat*).
- **3.9.28:** the verses are literal, limb against limb. *vanaspati* `אדון־היער`; *pretya* `אחרי המָוֶת`.

### The refrains
| Sanskrit | Hebrew | First copy |
|---|---|---|
| *yaḥ X-e tiṣṭhan X-ād antaro yaṃ X na veda yasya X śarīraṃ ya X-am antaro yamayati eṣa ta ātmāntaryāmy amṛtaḥ* | `מי שעומד בX, פנימי מן X, שX אינו יודע אותו, שX גוויתו, שמרסן את X מבפנים – זו הנפש שלך, המרסן־מבפנים, בן־האלמוות.` | 3.7.3a |
| *adṛṣṭo draṣṭāśrutaḥ śrotāmato mantāvijñāto vijñātā* | `אין רואים אותו, והוא הרואה; אין שומעים אותו, והוא השומע; אין חושבים עליו, והוא החושב; אין מבינים אותו, והוא המבין.` | 3.7.23b, 3.8.11a |
| *nānyo 'to 'sti draṣṭā* … | `אין רואה אחר ממנו` … | 3.7.23c, 3.8.11b–e |
| *evam evaitad yājñavalkya* | `כך הוא, יָאגְ'נַוַלְקְיָה.` (4.3.2d) | 3.7.2e |
| *mūrdhā te vipatiṣyati* / *mūrdhā vipapāta* | `ראשך יינתז` / `וראשו ניתז.` | 3.7.1o, 3.9.26s / u |
| *na vai jātu yuṣmākam imaṃ kaścid brahmodyaṃ jetā* | `לא ינצח אותו לעולם איש מכם בוויכוח על בְּרַהְמַן.` | 3.8.1c, 3.8.12b |
| *yad ūrdhvaṃ divo … kasmiṃs tad otaṃ ca protaṃ ca* / *ākāśa (eva) tad …* | `מה שמעל השמים … – על מה הוא ארוג שתי וערב?` / `… על החלל (עצמו) הוא ארוג שתי וערב.` | 3.8.3a / 4a |
| *etasya vā akṣarasya praśāsane gārgi … vidhṛtau tiṣṭhataḥ* | `במצוותו של הבלתי־כלה הזה, גָּארְגִּי, עומדים … מוחזקים כל אחד לחוד.` | 3.8.9a |
| *katy eva devā yājñavalkyeti* / *om iti hovāca* / *katame X* | `"כמה הם, באמת, האֵלִים, יָאגְ'נַוַלְקְיָה?"` / `"אוֹם," אמר,` / `מי הם X?` | 3.9.1 |
| *X eva yasyāyatanaṃ Y loko mano jyotiḥ, yo vai taṃ puruṣaṃ vidyāt sarvasyātmanaḥ parāyaṇaṃ sa vai veditā syāt* | `האָדָם שX מעונו, Y עולמו, המחשבה אורו – מי שיודע אותו, את היעד האחרון של כל נפש, הוא אכן יהיה יודע,` | 3.9.10a |
| *kiṃdevato 'syāṃ X-yāṃ diśy asi* / *kasmin nu X pratiṣṭhitaḥ* / *hṛdaye hy eva X pratiṣṭhitaḥ* | `מי האֵל שלך בכיוון הX הזה?` / `על מה מבוסס X?` / `כי רק על הלב מבוסס X.` | 3.9.20 |
| *martyaḥ svin mṛtyunā vṛkṇaḥ kasmān mūlāt prarohati* | `בן־תמותה שכרת אותו המָוֶת – מאיזה שורש הוא צומח?` | 3.9.28h, l |

## New words and names
*yājñika* `לומדי־הזבח`, *para loka* `העולם שמעבר`, *sam-√dṛbh* `שזור יחד`, *brahmagavī* `פרות־בְּרַהְמַן` 3.7.1 | *vi-√sraṃs* `התפרק` 3.7.2c | *brahmodya* `ויכוח על בְּרַהְמַן` 3.8.1c | *ugraputra* `בן לאב עז`, *ujjya* / *adhijya* `רפויה` / `דרוכה` 3.8.2a | *praśāsana* `מצווה`, *vi-√dhṛ* `מוחזק לחוד`, *nimeṣa* `עפעופי־העין`, *muhūrta* `רגע`, *pra-√śaṃs* `קילס`, *anvāyatta* `קשור אֶל`, *darvī* `מצקת` 3.8.9 | *kṛpaṇa* `אומלל` 3.8.10a |
*nivid* `הכרזה` 3.9.1b | *aśani* `חזיז` 3.9.6d | *pavate* `נושב` 3.9.8g | *āyatana* `מעון`, *veditṛ* `היודע` 3.9.10a | *prātiśrutka* `שבהד` 3.9.13c | *aṅgārāvakṣayaṇa* `מכבה־הגחלים` 3.9.18b | *dīkṣā* `חניכה` 3.9.23d | *dhruvā diś* `הכיוון היציב` 3.9.24a | *ahallika* `פטפטן (?)` 3.9.25a | *parimoṣin* `גנב` 3.9.26v | *utpaṭa* `שְׂרף`, *śakara* `שכבות העץ`, *kināṭa* `הסיב הפנימי` 3.9.28.
Names: Kabandha Ātharvaṇa `קַבַּנְדְהָה בן אַתְהַרְוַן`; Gautama `גָּאוּטַמָה`; Vidagdha Śākalya `וִידַגְדְהָה שָׁאקַלְיָה`; the Kurupañcālas `הקוּרוּ־פַּנְצָ'אלָה`.

## Base slips (translated as corrected, noted in the entry)
- Spelling: 3.7.2a, 3.8.5a `hovaca`; 3.7.15b `bhutāni`; 3.7.23b `avijñato`; 3.8.9e `praśasanti`; 3.9.2d `aindraś`; 3.9.7b `antarikṣaś`; 3.9.13a `ākaśa`; 3.9.23e `dikṣā`. Not noted in an entry: 3.9.13e `hovaca`.
- **3.8.9e:** *dadataḥ* is missing; GRETIL's own repetition of the line, Śaṅkara, TITUS (Kāṇva) and Hume have it: `(את הנותנים)`.
- **3.8.10a:** *aviditvā* is written twice; translated once.
- **3.9.15e:** `satyam`, copied from 3.9.12e; Śaṅkara quotes *asur iti hovāca*, Hume "Life (*asu*)": translated `החיוּת`, with a gate escape. TITUS omits the whole of Kāṇva 3.9.15, so it is no witness here. This is the one repeated-line difference.
- **3.9.21m:** *jānāti* is missing; TITUS (Kāṇva) and the parallels 3.9.20j, 23k have it: supplied as `(מכירים)`.
- DCS doubles the clauses 3.9.28m–n; GRETIL is followed.
- 3.9.26n has no *hi* (4.2.4 has it). 3.9.26q *aṣṭau devāḥ* is marked in GRETIL as one edition's plus. 3.9.13c: GRETIL *prātiśrutkaḥ* kept against TITUS *prātiśrutaḥ*.
- Hume's plusses, not in the base: "he knows created things" (3.7.1l), "Thus far with reference to the divinities" (after 3.7.14). Noted, not supplied.

## Open readings
- 3.9.26k–p: who speaks (the text itself, outside the story: Śaṅkara). 3.9.28d *tasmāt* "therefore" (DCS; ours) or "from him" (Hume).
- 3.7.3a *antara* (inner than / other than). 3.8.8a *agātram* / *amātram*. 3.9.10d who speaks. 3.9.15a `הלב` (GRETIL, DCS) or "the eye" (Hume). 3.9.24a *dhruvā* (zenith or nadir). 3.9.25a *ahallika* (a hapax; MW guesses). 3.9.26r *tvā* (DCS parses *tu*).
- 3.9.28j *pretya* "having died" (Śaṅkara; ours) or *apretya* "without having died" (Hume); the Mādhyandina, where the word before it ends in *-ḥ*, can only be *pretya*. 3.9.28m one speaker, or an objection and its answer (Śaṅkara).
- **3.9.28n** we read *rātir dātuḥ* (GRETIL, DCS, TITUS Kāṇva) `מתנת הנותן`. The Mādhyandina *rāter dātuḥ*, "of the giver of gifts", is the sense of Śaṅkara and Hume: in the note.

## The text on its own terms
- The answer is one sentence said twenty-one times: what is repeated is "your", not the list (3.7).
- The one who holds a thing is not known by the thing; understanding itself does not understand him (3.7.22).
- Gārgī comes back with two arrows, and she, not a man, gives the verdict (3.8.2, 3.8.12).
- The world hangs on what can only be denied; and what has no mouth gives orders (3.8.8–9).
- The gods are counted down like a price, from 3306 to one, through "one and a half" (3.9.1).
- Every direction rests on the heart; asked what the heart rests on, he answers with an insult and with dogs (3.9.25).
- The threat of 3.6 and 3.7 comes true in one short line (3.9.26u), and even the bones are lost.
- The last question is a riddle nobody answers: a tree has a root to grow from; what is a man's? (3.9.28)

## Key parallels (shared motifs, no contact)
Ps 94:9 (3.7.23b: the eye and the one who sees); Ps 148:6 (3.8.9a: sun and moon by command); Deut 6:4 (3.9.9d: the one god, by the opposite road); Deut 28:26 (3.9.25c: the body left to the birds); Job 10:11 (3.9.28e: skin, bones, sinews); Job 14:7, 10 (3.9.28g: the felled tree grows, the man does not; Hume refers to Job too).
Inside the corpus: RV 3.9.9 (3.9.1c, the number of the gods), MAU 1a (3.8.3a, time), 2.5.6 (3.9.13c), 2.1.12 (3.9.14c), 1.3.24 and 3.6.1 (the head).

## For the consistency pass
- **`ראייה` for *cakṣus*:** 3.7.18a, 3.8.8a (*acakṣuṣka*), 3.9.12a, 3.9.20d, e, g. ***dṛṣṭi*** does not occur in this key; √*dṛś* is `ראה` (3.7.23b–c, 3.8.11a–b). *cakṣus* as the solid eye: none here.
- **`מחשבה` for *manas*:** 3.7.20a, 3.8.8a (*amanas*), 3.9.10a–3.9.17a (*mano jyotiḥ*, 8×). ***mati*** does not occur; √*man* is `חשב` (3.7.23b–c, 3.8.11a, d), but *na mene* `לא ידע` (3.9.26t). So nothing here blocks another pair at 4.3.23–31, but a new noun for *cakṣus* or *manas* would touch the lines above.
- Splits: *sthā* `עמד` / *prati-√sthā* `מבוסס`; *pra-√i* `הסתלק` / `יצא` (3.9.28d, of blood); *tvac* `עור` twice in 3.9.28c (skin and bark), `(של העץ)` added; *āditya* `השמש` / the troop `אָדִיטְיָה` (3.9.2–5); *ātman* `נפש`, here and in 3.9.26a of the heart (Śaṅkara).
- Collisions: `מעבר` for *para* and *ati-*; `יודע` for √*vid* and √*man* (3.9.26t only); `רגע` for *muhūrta*; `אדון־היער` is *vanaspati*, not a god.
- For 4.2.4, 4.4.22, 4.5.15: the neti-neti set with *hi*. For 4.3.2d and on: `כך הוא, יָאגְ'נַוַלְקְיָה.`
