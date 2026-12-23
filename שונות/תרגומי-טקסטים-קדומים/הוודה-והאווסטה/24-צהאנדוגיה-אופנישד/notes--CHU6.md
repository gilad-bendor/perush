# Notes – CHU6 (translator T1; 279 clauses, 6.1.1a–6.16.3f)

The whole prapāṭhaka was read in Sanskrit, with the commentary ascribed to Śaṅkara (in the TEI), before the refrain was fixed; then drafted and compared with Hume 1921 (no sentence of Hume is missing in the base). Three passes: (a) fidelity (every gloss printed and read; 6.13.2b, 6.16.1b–c corrected),
(b) consistency (`verify --strict`: 0 problems, 0 repeated-line differences; the refrain is written by one function, and a script counted its copies), (c) Hebrew (6.16.3b, 6.10.1c). `check_bible_quotes.py` 0 on the annotated, intro and built files. The word glosses of 6.2.4 are mine (DCS has none), and so are the words DCS lacks in 6.2.3g, 6.7.6b, 6.13.2k, 6.13.2n (*vāva*), 6.14.1b.

## Decisions
- **The refrain (6.8.7):** the draft of §5.12.2 kept, `הדקות` vocalized `הדַּקּוּת` in every copy (unvocalized it reads "minutes"). *etad ātmyam* `היא הנפש של כל זה` (the commentary takes one word, *aitadātmya*). 6.9.4, 6.10.3, 6.11.3c–h, 6.12.3, 6.13.3, 6.14.3, 6.15.3 are identical. **6.16.3** has no *aṇiman* and no request: `זאת – היא הנפש של כל זה;` and the three lines after it, then `את זה הבין ממנו – הבין.` (= 6.7.6g).
- ***tat tvam asi*** `זה מה שאתה, שְׁוֵטַקֵטוּ."`: accepted after reading 6.8–6.16. The neuter is kept and the referent left open. Note and footnote at 6.8.7d; Brereton 1986 and Olivelle 1998 are named as holding the view, not quoted.
- ***vācārambhaṇaṃ vikāro nāmadheyam*** `השינוי – *אחיזה בדיבור*, שֵׁם;`: the draft fits all seven copies (6.1.4–6, 6.4.1–4) and stands marked in each. Three readings in the note at 6.1.4b (a hold for speech; resting on speech only, the commentary; an undertaking by speech), a footnote. *X ity eva satyam* `'X' – רק זו האמת`.
- ***tejas* `זוהר`** kept for the chapter: it bears sweat (6.2.3), the red form (6.4), bone and speech (6.5.3, through oil and ghee, the commentary) and the cooling of the dying (6.8.6), where BAU 4.4.1c has `מידות הזוהר`. Note and footnote at 6.2.3c.
- ***sat / asat*** `היֵשׁ / האַיִן` (3.19). 6.2.1b = 3.19.1c. ***ekam evādvitīyam*** `אחד בלבד, בלי שני`.
- ***bahu syāṃ prajāyeya*** `'אהיה נא רבים; אוולד נא!'` = TU 2.6 letter for letter (the Sanskrit is the same), not `רב`; the plural of the waters `נהיה נא רבים; ניוולד נא!`.
- ***devatā*** `האֵל` of *sat*, `שלושת האֵלִים` of heat, water, food; *parā devatā* `האֵל העליון` (*para* as MUU; the note says that it is *sat*).
- ***jīva ātman*** `בחי הזה, בנפש`: *jīva* is a noun in 6.11 (`החי עוזב ענף`, `החי אינו מת`), so it is one here; the phrase of Gen 2:7 is avoided.
- ***trivṛt*** `תלת־שזור` (AB); the doubled word is given once, with `כל אחד ואחד`; said in the note.
- ***sam-√pad*** `התאחד עם` throughout (6.8.1, 6.8.6, 6.9.2, 6.14.2, 6.15): one verb for sleep, death, honey and release. *api-√i* `נכנס אֶל` (4.3).
- ***loha*** `נחושת` here, since `מתכת שחורה` (*kṛṣṇāyasa* `ברזל`) follows it; so 4.17.7.
- ***anṛta*** `אי־סדר` (BAU, PRU, MUU, CHU 1.2.3) also in the ordeal; the note says "falsehood". ***abhisaṃdha*** `כוונה`.
- **6.14.1b *pradhmāyīta*** `יצעק` (the commentary, MW), so that "with eyes bound I was brought" is the cry; Hume "blown forth" in the note.
- **6.13.2n** the base has *tat*; Hume and the commentary read *sat*. The line follows the base (`בו`). *kila* `באמת` here and in 6.11.3b (review R3).
- **The puns:** 6.8.1 `סְוַפִּיטִי` / `סְוַם אַפִּיטַה`; 6.8.3 `אַשַׁנָאיָא`; 6.8.5 `אוּדַנְיָא`: in brackets in the line, explained in the note.
- **Overruled in §5.12:** only the singular `רב` of *bahu syām* (above).

### The refrains (copy character for character)
| Sanskrit | Hebrew | First copy |
|---|---|---|
| *sa ya eṣo 'ṇimaitad ātmyam idaṃ sarvam / tat satyam / sa ātmā / tat tvam asi śvetaketo iti* | `הדַּקּוּת הזאת – היא הנפש של כל זה;` / `זו האמת;` / `זו הנפש;` / `זה מה שאתה, שְׁוֵטַקֵטוּ."` | 6.8.7a–d |
| *bhūya eva mā bhagavān vijñāpayatv iti / tathā somyeti hovāca* | `"ילמדני הנכבד עוד להבין!"` / `"כן, יקירי," אמר.` | 6.5.4d, 6.1.7d |
| *annamayaṃ hi somya manaḥ / āpomayaḥ prāṇaḥ / tejomayī vāk* | `כי המחשבה, יקירי, עשויה ממזון,` / `הנשימה עשויה ממים,` / `הדיבור עשוי מזוהר."` | 6.5.4a–c |
| *yad X-sya rohitaṃ rūpaṃ tejasas tad rūpam … apāgād X-ād X-tvam* | `הצורה האדומה של X – צורתו של הזוהר;` / `הלבנה – של המים;` / `השחורה – של המזון.` / `מן X סר היותו X;` | 6.4.1a–d |
| *evam eva khalu somya* | `כך ממש, יקירי,` | 6.6.2a |
| *tan me vijānīhi* | `את זה הָבֵן ממני.` | 6.3.4b |
| *sanmūlāḥ somyemāḥ sarvāḥ prajāḥ …* | `כל הצאצאים הָאֵלֶּה (כל מי שנולד), יקירי – היֵשׁ שורשם, היֵשׁ מעונם, היֵשׁ בסיסם.` | 6.8.4e |
| *vāṅ manasi saṃpadyate manaḥ prāṇe …* | `הדיבור מתאחד עם המחשבה, המחשבה – עם הנשימה, הנשימה – עם הזוהר, הזוהר – עם האֵל העליון` | 6.8.6f |
| *ta iha vyāghro vā … tad ābhavanti* | `כאן, נמר, או אריה, … – כל מה שהם, זה הם נעשים (שוב).` | 6.9.3a |

## Beside the rest of the corpus
| Here | There | What differs |
|---|---|---|
| 6.2.1 | 3.19.1, TU 2.7, BAU 1.2.1 | there non-being comes first; here the father argues against it |
| 6.3.2 | BAU 1.4.7 | the same "name and form", *vy-ā-√kṛ*, and the entering; there of *brahman*/the self, here into three |
| 6.5–6.7 | BAU 1.5.3 | the same three, mind, speech, breath: there Prajāpati's foods, of which the self is made; here made themselves of food, water, heat |
| 6.4 | BAU 1.6 | there the triad is name, form, act; here three colours |
| 6.7.1 | BAU 1.5.14, PRU 6 | sixteen parts: nights of the year-god; parts that sink in the Person; here a fast that proves it |
| 6.8.2 | BAU 4.3.19 | there a free bird goes home, here a tethered one comes back to the string |
| 6.8.6, 6.15 | BAU 4.4.1–2 | there the breaths gather in the self, "he becomes one", and the self goes on to another body; here each power is united with the next; nothing is said of a self that goes on |
| 6.10 | PRU 6.5, MUU 3.2.15a | there the rivers lose name and form, once, the end of the knower; here it happens to all, and they do not know it |
| 6.3.1 | AIU 3.3.5b | four births there, three here |

## New words and names
*kulīna* `בן משפחה`, *brahmabandhu* `קרוב של ברהמינים`, *anūcānamānin* `חושב את עצמו לבקי בוֵדָה`, *stabdha* `נוקשה` 6.1 | *mṛtpiṇḍa* `גוש טיט`, *lohamaṇi* `חרוז נחושת`, *nakhanikṛntana* `קוצץ־ציפורניים`, *vikāra* `שינוי`, *ārambhaṇa* `אחיזה` 6.1.4–6 | √*svid* `הזיע` 6.2.3 | *āṇḍaja, jīvaja, udbhijja* `הנולד מביצה, מחי, מנבט` 6.3 | *apa-√gā* `סר`, *samāsa* `צירוף` 6.4 | *sthaviṣṭha* `הגס ביותר`, *aṇiṣṭha* `הדק ביותר`, *dhātu* `מרכיב`, *purīṣa* `צואה`, *mūtra* `שתן` 6.5 | *samudīṣ-* `התרומם` 6.6 | *prati-√bhā* `זרח ל־`, *khadyota* `גחלילית`, *abhyāhita* `שהוסקה`, *anu-√bhū* `תפס`, *pra-√jval* `התלקח`, `ליבה` 6.7 |
*śuṅga* `נבט`, *upa-√śri* `נשען`, *gonāya* `מוליך־פרות` 6.8 | *nistiṣṭhati* `מכין`, *nānātyaya* `שונה`, *viveka* `הבחנה`, *daṃśa* `זבוב־עוקץ` 6.9 | *abhy-ā-√han* `היכה`, √*sru* `נטף` 6.11 | *dhānā* `גרעין`, *ni-√bhal* `הבחין`, *śrad-√dhā* `האמין` 6.12 | *ava-√mṛś* `מישש`, *vi-√lī* `נמס` 6.13 | *abhinaddhākṣa* `בעיניים קשורות`, *atijana* `מקום שאין בו איש`, *medhāvin* `בעל־דעת` 6.14 | *upatāpin* `חולה`, *jñāti* `קרוב` 6.15 | *paraśu* `גרזן`, *steya* `גניבה`, *antar-√dhā* `כיסה` 6.16.
**Names:** Gandhāra `הגַנְדְהָארָה` 6.14.

## Base slips
- **6.2.4** restored by the coordinator from the same file; TITUS and Hume have it. DCS set four words of 6.2.3g under 6.2.4d–e.
- **6.6.3b** *sā prāno* for *sa prāṇo*. **6.9.3a** *vyaghro*. **6.13.2b** *an;gāsyāntād*. **6.7.5b** *tṛnair*. 6.8.6d *sad āyatanāḥ* divided. *mahāmanā anūcānamānī*: TITUS writes them together.
- **6.13.2n** *tat* for *sat* (GRETIL and TITUS; Hume and the commentary's paraphrase have *sat*).
- **6.2.1c** *saj jāyata* (GRETIL, TITUS; Senart *sad ajāyata*). **6.4.6a** Senart *tejaso rūpam*. **6.7.6b** *prājvālī*: the commentary knows *prājvālīt*.
- **6.14.1b** the west is in GRETIL, TITUS and the commentary, not in Hume.
- DCS's analysis: 6.8.1c, e *apīta* cut as *api itas*; 6.8.3c *aśanāya* as a dative; 6.11.3b *vāva* as a verb; 6.13.2k *abhiprāsya etat* and 6.14.1b *pradhmāyīta* missing; the first word of a clause at the end of the one before in 6.5.1–3, 6.16.1c.

## Open readings
- 6.1.4b *vācārambhaṇa*. 6.4.5c *ebhyaḥ* "from these": the three forms, or those teachers. 6.8.1a *svapnānta*. 6.8.7a *aitadātmya*, 6.8.7d *tat*. 6.9.3a *ābhavanti* "become again" (after sleep, or in another birth). 6.13.2m who speaks. 6.14.1b *pradhmāyīta*. 6.14.2d who says "I". 6.16.3a the comparison is broken off.

## The text on its own terms
- The proud son and the three words his father turns on him (6.1.2–3).
- To know the clay is to know every pot (6.1.4); so one thing known makes the unheard heard.
- Nobody makes the world: what is thinks, wants to be many, and sends out heat; heat sends out water, and water food (6.2).
- Proofs from the body: sweat, tears, rain and harvest (6.2.3–4); the red, white and dark in a flame (6.4).
- The mind is made of food: a fast of fifteen days, one ember, a handful of straw (6.7).
- Sleep and death are the same road, home (6.8.1, 6.8.6); nobody on it knows where he is (6.9, 6.10).
- "Nothing at all, Sir": out of that nothing stands the banyan (6.12).
- What cannot be seen can be tasted (6.13).
- One who has a teacher is a blindfolded man who has been told the direction; he still has to walk (6.14).
- The relatives' question, "do you know me?", is answered by silence (6.15).
- He who tells the truth covers himself with truth (6.16).

## Key parallels (shared motifs, no contact)
Gen 1:1 and Deut 6:4 (6.2.1a, apparatus only); 1 Sam 30:12 (6.7.4a: he ate, and his spirit came back); Eccl 1:7 (6.10.1b: from the sea to the sea); Isa 42:16 (6.14.2b: the blind on an unknown road); Num 5:28 (6.16.1b: the ordeal, apparatus only).

## For the consistency pass
- Splits: *sam-√pad* `התאחד עם` / `נשלם` (5.1, BAU 6.1); *kalā* `חלק`; *mahāmanas* `גדול־לב` in praise (2.11–2.20) and in mockery (6.1).
- Collisions: `נבט` *śuṅga* + *udbhid*; `הבחין` *ni-√bhal* / `הבחנה` *viveka*; `קשר` *bandhana* + *abhinahana*; `נמר` *vyāghra*.
- To copy later: 6.8.7e–f; 7.1.1 ff. *vijñāpay-*; 7.15.4 ← 5.1.15c; 8.6.4 ← 6.15.1a (the relatives at the bedside); 8.3.2 ~ 6.9.2 (creatures who do not know).
