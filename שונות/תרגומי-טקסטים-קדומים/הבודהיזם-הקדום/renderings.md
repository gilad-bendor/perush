# Renderings – early Buddhism (`הבודהיזם-הקדום/`)

Binding for every text of the corpus (guidelines §6.6): the Dhammapada (Round 13 run 3) and, later, the Sutta Nipāta and the Therīgāthā. Fixed by the coordinator before the first line (2026-12-25), from the dictionaries, the whole text and the
precedents of `../הוודה-והאווסטה/renderings.md`, which binds this corpus by the cousin-language rule (guidelines §6.7, 2026-11-02): a Pali word and its Vedic cognate take one Hebrew **where the meaning matches**. Where the Buddhist sense has moved away, §3 records the split and
its reason. Every pre-set row is a draft until its first line is translated. `pali_tools.py` reads the tables marked with a letter (F, R, G, T, ok / bad) and the chapter table from this file.

## 1. The line and the grammar mapping (Pali → Hebrew)
- **One line = one half-verse** (two pādas; `1a` = pādas 1–2, `1b` = 3–4, `1c` = 5–6). Measured on the whole text: a pāda has 2.8 words and only 53 % of the pādas have a finite verb; a half-verse has 5.7 words, and 80 % have one; the PTS edition prints its lines so. The caesura shows in the
  Hebrew as a comma or a dash where the sense allows. A sentence runs over the line end as in the Pali; no word moves to the other line unless Hebrew grammar forces it (say so).
- **Present** → participle or present; **optative** (`-eyya`, `-e`, `-aye`, `kayirā`, `siyā`) → a rule or a wish: Hebrew future (`ישמור`), `אל` + future in a prohibition (`na … -eyya`: `לא` + future where it states what a wise man does not do), never "should" words added; **imperative** → imperative, vocalized where it
  reads as a past (`שִׁמְרוּ`); **mā + aorist / optative** → `אַל` + future, always vocalized; **aorist** → past; **future** → future; **absolutive** (`-tvā`, `-tvāna`, `-ya`) → `אחרי ש…`, `כש…` or a coordinated verb; **past participle in `-ta`** → passive or state (`gata` active); **gerundive** (`kattabba`) → `יש ל…`.
- **Correlatives** `yo … so`, `yassa … taṁ`, `yamhi … so` → `מי ש… – הוא …`, `זה ש…`. `ce` is "if" (never "and"), `ca` "and" or "but"; `hi` `כי` / `הרי`; `ve`, `have` `אכן`; `eva` / `va` "only, itself, the very" – **`va` may be `iva` "like", `eva` or `vā` "or": decide at every line** (the dictionary lists the split).
- **Compounds**: a bahuvrīhi → `ש…` or `בעל־…`; a negative `a-`, `ni-`, `vi-`, `vīta-` keeps its negative shape in Hebrew (`בלי`, `חסר`, `אי־`), because the text thinks in negations.
- **Speech** ends with `ti` in Pali: quotation marks in Hebrew, never a word for `ti`.
- **Gender:** the speaker addresses men (*bhikkhave* `הנזירים`); `yo naro` is a man, *jantu*, *satta*, *pajā* are not only men.
- **Metre and sandhi** lengthen, shorten and join (`satīmato`, `sammantīdha` = *sammanti idha*, `matthi` = *me atthi*): the פירוק divides the words.

## 2. Names, and words that stay in their own form
Hebrew already has three of these words, in their Sanskrit shape; a transcription of the Pali would mislead: `נִבָּנָה` reads "was built", `הדהמה` "astonishing".

| Pali | Hebrew | Note at the first occurrence |
|---|---|---|
| *buddha*, *sambuddha*, *sammāsambuddha* | `הַבּוּדְהָה`, pl. `הַבּוּדְהוֹת`; *sammā-* `הבודהה השלם` | "the one who woke up" (√*budh*). **As a predicate of the brahmin (398, 419, 422): `שהתעורר`**; *pabujjhati* `התעורר` (296–301: the pun in the note) |
| *dhamma* | (1) the teaching, and the order it states: `דַּהַרְמָה`; (2) a thing, a state, a way: `דבר`; (3) at a compound's end, "having the nature of": `טבע` | the note says that one word stands behind the three; every פירוק names it |
| *nibbāna* | `נִירְוָנָה` (feminine) | literally the going out of a fire; *nibbuta*, *parinibbuta* `כָּבוּי`, *parinibbāti* `כבה כליל` |
| *brāhmaṇa* | `בְּרַהְמִין` | as in the Vedic corpus |
| *Brahmā* | `בְּרַהְמָא` | |
| *arahant* | `אַרַהַנְט`, pl. `אַרַהַנְטִים` | "the worthy one"; the verb *arahati* `יאה ל־` |
| *tathāgata* | `טַתְהָאגַטָה` | "thus gone" or "thus come" |
| *Gotama* | `גּוֹטַמָה` | the Buddha's family name (Vedic Gautama `גָּאוּטַמָה`) |
| *Māra* | `מָארָה` ★ | the god of death and desire, "the killer" (√*mṛ*); never `השטן` |
| *Yama* | `יָמָה` ★ | the Vedic king of the dead |
| *maccu* (death, a person in 44–48, 86, 170) | `מָוֶת` ★, *maccurājā* `המלך מָוֶת` | as in the Vedic corpus |
| *antaka* | `הַמְּסַיֵּם` | the one who makes an end |
| *Maghavā* | `בעל־השפע` | Indra (the Vedic corpus's Hebrew for *maghávan*) |
| *gandhabba* | `גַּנְדְהַבָּה` | the Vedic *gandharvá* |
| *Dhanapāla*, *Jambonada*, *Himavant* | `דְהַנַפָּאלָה`, `ג'מבונדה`, `הרי השלג` | |
| plants: *tagara*, *mallikā*, *vassikī*, *candana*, *uppala*, *paduma* / *pokkhara*, *sāla*, *māluvā*, *bīraṇa*, *usīra*, *kusa*, *naḷa* | `טגרה`, `יסמין`, `יסמין־הגשם`, `אלגום`, `לוטוס כחול`, `לוטוס`, `עץ הסאלה`, `מאלובה`, `עשב בירנה`, `אושירה`, `עשב הקוסה`, `קנה` | drafts: the translator checks the dictionary |

## 3. Key terms: the shared Indian vocabulary
**For every Indian corpus after this one (the Jain Ācārāṅga first): the words below are shared by the traditions of ancient India.** "=" the Vedic corpus's Hebrew kept; "≠" a split, with the reason.

| Pali (Sanskrit) | Hebrew | Vedic corpus | Why |
|---|---|---|---|
| *dhamma* (*dharma*) | `דַּהַרְמָה` / `דבר` / `טבע` (§2) | ≠ `משפט` | in the Upaniṣads a rule of right; here the teaching itself, a refuge beside the Buddha, and also any "thing". `משפט` cannot be "the teaching", and today it is also "a sentence" |
| *kamma* (*karman*) | `מעשה` | = | never `קרמה`: the text speaks of deeds that ripen |
| *attā* (*ātman*) | `עצמו`, `האדם עצמו`; in a compound also `נפשו`; *anattā* (279) `לא עצמי` | ≠ `נפש` | in the Upaniṣads the self that is brahman; here nearly always the plain reflexive "oneself", and where doctrine speaks it denies a self. `נפש` would put a soul into lines that say "yourself" |
| *brahmacariya* (*brahmacarya*) | `חיי הטוהר` | ≠ `הליכה־בִּבְרַהְמַן` | no brahman here: the celibate life; the note gives the older sense |
| *amata* (*amṛta*) | `אלמוות` | = | |
| *deva* | `אֵל`, `אֵלִים` ★ | = | |
| *mitta* (*mitra*) | `ידיד` | ≠ `רֵעַ` | beside *pāpa* `רע` ("bad friends") `רֵעִים` cannot be read; *amitta* `אויב`; *sahāya* `חבר לדרך` |
| *loka* / *sagga* (*svarga*) | `עולם` / `עולם האור` | = | *devaloka* `עולם האֵלִים`; *idha … pecca* `כאן … אחרי המוות`; never `העולם הבא` |
| *niraya* | `הַתֹּפֶת` | new | the place of torment after death, "the going down"; not eternal |
| *saṁsāra* | `הסבב` | = (KU) | of birth after birth; `גלגול` never |
| *dukkha* / *sukha* | `סבל` / `נחת` | = | one pair through the whole text; *sukha* as an adjective too (`נחת היא …`), *sukhī* `שרוי בנחת`, *dukkho* `סבל הוא …` |
| *taṇhā*, *tasiṇā* (*tṛṣṇā*) | `צמא`, always vocalized `צָמָא` | = | literally thirst: keep the image |
| *kāma* | `חשק`, pl. `חשקים` | = | |
| *rāga* / *dosa* (*dveṣa*) / *moha* | `תאווה` / `שנאה` / `תעייה` | *moha* ≠ `מבוכה` | the three fires; `מבוכה` is "embarrassment" today; *mūḷha* `תועה`. *dosa* (*doṣa*) "fault" `פגם` (356–359: a pun, for the note) |
| *lobha*, *icchā*, *nandī*, *rati*, *pema*, *piya* | `חמדנות`, `רצייה`, `עליצות`, `הנאה` (*ramati* `נהנה`), `אהבה`, `אהוב` | *priya* = | |
| *kodha* / *vera* / *verī* | `כעס` / `איבה` / `אויב` | | *avera* `אי־איבה` |
| *soka* / *bhaya* | `צער` (*asoka* `חסר־צער`, *sokī* `השרוי בצער`; the verb *socati* `דאב`; never `מצטער`, "sorry") / `פחד` | = | |
| *māna* / *makkha* | `גאווה` / `זלזול` | | |
| *pāpa* / *puñña* (*puṇya*) | `רע` / `זכות`, pl. `זכויות` | *puṇya* ≠ `כשר` | in the Upaniṣads the fit act; here a store that a man gathers and that waits for him after death (118, 220) |
| *kusala* | `הראוי` | = (TU) | 44: `המיומן` |
| *citta* / *mano* / *ceto* | `לב` / `מחשבה` / `לֵבָב` | *citta* ≠ `תשומת־לב` | the thinking and wanting heart, a thing that flutters, is guarded and tamed; *mano* beside body and speech |
| *paññā* / *medhāvī*, *sumedha*, *dummedha* | `בינה` / `בעל־דעת`, `טוב־הדעת`, `חסר־דעת` | = | |
| *dhīra* / *paṇḍita* / *bāla* | `חכם` / `נבון` / `פתי`, pl. `פתאים`, *bālya* `פתיות` | *dhīra*, *bāla* =; *paṇḍita* ≠ `מלומד` | *bāla* is "a child, childish". The Bible's own pair is `כסיל` // `חכם`: `כסיל` stays out |
| *viññū* / *viññāṇa* | `מבין` / `הכרה` | ≠ `הבנה` | 41: what leaves the body |
| *saddhā* (*śraddhā*) | `אמונה` | = | trust, not a creed |
| *sacca* | `אמת`; *ariyasacca* `האמיתות האציליות` | = | |
| *ariya* (*ārya*) | `אציל` | = (RV 10.34) | not a people here |
| *tapo*, *ātappa* | `להט` | = | the heat of effort |
| *jhāna*, *jhāyati*, *jhāyin* (*dhyāna*) | `הגות`, `הגה`, `הוגה` | = | the note: sunk in meditation |
| *yoga* | `רתימה`; *yogakkhema* `המנוחה מן הרתימה` | = | the yoke that ties (417), the yoking of effort (209, 282) |
| *samādhi*, *samāhita* | `ריכוז`, `מרוכז` | new | |
| *sīla* | `מידות` (pl.), *sīlavā* `בעל־מידות`, *dussīla* `רע־מידות` | new | |
| *muni* / *mona* | `השותק` / `שתיקה` | ≠ `מתבודד` | 268 plays on silence |
| *isi* (*ṛṣi*) | `חוזה` | = | |
| *samaṇa*, *sāmañña* (*śramaṇa*) | `פָּרוּשׁ` ★, `פרישות` | ≠ `סגפן נודד` | who has left house and trade; not the Pharisees; 265 puns on *sameti* "quiets" |
| *bhikkhu* | `נזיר` | new | "one who begs" (266 puns); not the Nazirite of Num 6 |
| *pabbajita*, *pabbajati* / *paribbajati* | `היוצא מן הבית`, `יצא מן הבית` / `נדד` | new | |
| *thera* | `זָקֵן` ★ | new | 260: old in years, or an Elder |
| *kāya* / *vācā* | `גוף` / `דיבור` (what is said: `מילים`) | = | the triad with `מחשבה` |
| *nāmarūpa* | `שם וצורה` | = | |
| *jarā*, *maraṇa*, *jāti*, *roga* | `זקנה`, `מיתה`, `לידה`, `מחלה` | = | |
| *haṁsa* | `אווז` | = | |
| *phala* | `פרי` | = | |
| *daṇḍa* | `מקל` | = | also punishment: the note |

## 4. Key terms of this text
| Pali | Hebrew | Not | Why |
|---|---|---|---|
| *appamāda*, *appamatta*, *na-ppamajjati* | `שקידה`, `שוקד`, `שקד` | `ערנות` (*jāgara* is `ער`), `זהירות` | literally "non-neglect": the note says that the Pali word is a negation. `שקד` is both "wakes" and "persists" |
| *pamāda*, *pamatta*, *pamajjati* | `רשלנות`, `מתרשל`, `התרשל` | | the Taittirīya Upaniṣad's `תתרשל` |
| *sati*, *satimā*, *sata* | `קשב`, `קשוב` | `זיכרון` | the word also means memory |
| *viriya*, *āraddhaviriya* / *uṭṭhāna* | `מאמץ`, `נחוש במאמץ` / `קימה לפעולה`, `הקם לפעולה` | | |
| *kusīta*, *alasa* | `עצל`, `עצלן` | | |
| *āsava*, *khīṇāsava*, *anāsava* | `זליגות`, `שזליגותיו כלו`, `חסר־זליגות` | "taints" | what oozes, as from a sore |
| *sota* / *ogha* | `זרם` / `שטף` | | |
| *upādāna*, *anupādāya* / *ādāna* | `אחיזה`, `בלי אחיזה` / `נטילה` | | |
| *saṁyojana* / *gantha* / *bandhana* / *saṅga* | `כבל` / `קשר` / `מוסרות` / `היצמדות` | | |
| *akiñcana* | `שאין לו דבר` | | |
| *saṅkhāra* / *visaṅkhāra*, *visaṅkhata* / *khandha* | `צירוף`, pl. `צירופים` / `פירוק הצירופים`, `פורק` / `צביר`, pl. `צבירים` | `הרכבות` ("trains") | what is put together |
| *anicca* | `לא קבוע` | | |
| *udayabbaya* | `ההתהוות והכיליון` | `ההופעה` ("the show") | |
| *saṁvara*, *saṁvuta* / *gutta*, *rakkhati* | `שמירה`, `שמור` / `נצור`, `נצר` | | |
| *dama*, *danta*, *dameti* / *saṁyama*, *saññata* | `אילוף`, `מאולף`, `אילף` / `ריסון`, `מרוסן` | | the images are elephants and horses |
| *bhāvita*, *bhāveti*, *bhāvanā* | `טופח`, `טיפח`, `טיפוח` | | of a person never `מטופח` ("well groomed") |
| *pasanna*, *vippasanna* | `צלול` | | of trust in the teaching: `בוטח` |
| *suddha*, *visuddhi*, *visodheti* / *suci* | `זך`, `הזדככות`, `זיכך` / `טהור` | *suddhi* ≠ the Upaniṣads' `ניקיון` | "cleaning" today |
| *mala* / *raja* / *aṅgaṇa* / *kilesa* | `כתם` / `אבק` / `רבב` / `זוהמה` | `סיג` ("reservation") | 239 ↔ Prov 25:4: the note |
| *santi*, *santa*, *upasanta*, *upasama*, *sammati* | `שקט` (noun, adjective, verb) | | |
| *santo*, *sappurisa* / *sādhu* | `הטובים`, `האיש הטוב` / `טוב` | `צדיק` | |
| *sāsana* / *desanā*, *deseti* | `הוראה` / `לימד` | `תורה` | |
| *sāvaka* | `תלמיד` | | "hearer" |
| *saṅgha* | `הקהילה` | | |
| *saraṇa* / *nātha* / *tāṇa* | `מחסה` / `מגן` / `הצלה` | | |
| *magga* / *patha* | `דרך` / `נתיב` | | |
| *pada* | by sense: `מקום` (21, 114, 368, 381), `עקבות` (93, 179, 254), `מילה` (100–102, 352), `רגל` | | a word of many senses: the פירוק says which |
| *sugati* / *duggati* | `מקום טוב` / `מקום רע` | | where one goes after death |
| *attha* | `תועלת`, `טובה`, `משמעות`, `עניין` by sense | | |
| *dhana* / *bhoga* | `הון` / `רכוש` | | |
| *khantī* / *titikkhati* | `סבלנות` / `נשא` | | |

## 5. Fixed strings (`verify` checks them; drafts until the first copy is translated)
The first column's regex is matched on the Pali without diacritics, the second on the unvocalized Hebrew without punctuation.

| F | Pali | Hebrew | Where |
|---|---|---|---|
| F | `tam ?aham brumi brahmanam` | `לו אני קורא ברהמין` | the refrain of ch. 26 (32×) |
| F | `asmim loke paramhi ca` | `בעולם הזה ובעולם האחר` | 168, 169, 242, 410 |
| F | `sabbadukkha pamuccati` | `משתחרר מכל סבל` | 189, 192, 361 |
| F | `natthi soko kuto bhayam` | `אין צער מניין פחד` | 212–216 |
| F | `yo ca vassasatam jive` | `מי שיחיה מאה שנה` | 110–115 |
| F | `ekaham jivitam seyyo` | `טובים מזה חיי יום אחד` | 110–115 |
| F | `manopubbangama dhamma manosettha manomaya` | `המחשבה הולכת לפני הדברים המחשבה בראשם ממחשבה הם עשויים` | 1–2 |
| F | `suppabuddham pabujjhanti sada gotamasavaka` | `ערים היטב מתעוררים תמיד תלמידי גוטמה` | 296–301 |
| F | `yada pannaya passati` | `כשרואים זאת בבינה` | 277–279 |
| F | `esa maggo visuddhiya` | `זו הדרך אל ההזדככות` | 277–279 |
| F | `tinadosani khettani` | `העשבים הם פגם השדות` | 356–359 |
| F | `dinnam hoti mahapphalam` | `המתנה נושאת פרי רב` | 356–359 |
| F | `somam lokam pabhaseti abbha muttova candima` | `הוא מאיר את העולם הזה כירח שהשתחרר מענן` | 172, 173, 382 |
| F | `satta gacchanti duggatim` | `הולכים היצורים אל מקום רע` | 316–318 |

## 6. Reserved words
The natural Hebrew of sayings is the Hebrew of Proverbs, Psalms and Qohelet. The words below never stand in a line, and in notes, headings and intros only inside a quoted verse or where the note is about the word. India had no contact with Israel in these texts: every parallel is a **shared motif**, and the note says so.

| R | Hebrew | Why |
|---|---|---|
| R | `אשרי` | Ps 1; *sukho*, *sukhī* are `נחת` |
| R | `הבל\|הבלים\|יתרון\|עמל` | Qohelet |
| R | `תורה\|תורת\|מצווה\|מצוות\|חוקה` | *dhamma*, *sāsana* have their own words |
| R | `צדיק\|צדיקים\|צדק\|צדקה\|צדקות` | *santo*, *sappurisa* are "the good" |
| R | `רשע\|רשעים\|רשעה` | *pāpa* is `רע` |
| R | `חסד\|חסדים\|חסיד\|חסידים\|(?<!כ)תמים\|תמימים` | |
| R | `חטא\|חטאים\|חוטא\|חוטאים\|חטאת\|עוון\|עוונות\|פשע\|פשעים` | a deed ripens; there is no judge, and no word for sin |
| R | `סליחה\|מחילה\|כפרה\|תשובה\|וידוי` | |
| R | `ישועה\|גאולה\|גואל\|מושיע\|פדות` | *vimokkha*, *mutta* are `שחרור`, `משוחרר` |
| R | `נביא\|נביאים\|נבואה\|משיח\|מלאך\|מלאכים\|שטן` | |
| R | `קדוש\|קדושה\|קודש\|קדושים\|מקדש` | |
| R | `ברכה\|ברכת\|ברוך\|מבורך\|מבורכים` | *bhaddaṁ vo* (337) `יהי לכם טוב` |
| R | `אלוהים\|אלהים\|אלוהי\|אלהי\|אלוהות` | *deva* is `אֵל` |
| R | `בורא\|נברא\|נבראו\|בריאה\|בריות` | |
| R | `שאול\|גיהינום\|גיהנום\|גן עדן` | *niraya* `תופת`, *sagga* `עולם האור` |
| R | `עולם הבא\|גלגול\|גלגולים\|תחיית המתים` | |
| R | `נשמה\|נשמות\|יצר הרע` | *citta* is `לב` |
| R | `כסיל\|כסילים\|אוויל\|אווילים\|סכל\|לץ\|לצים` | the fools of Proverbs: *bāla* is `פתי` |
| R | `תוהו\|בוהו\|תהום\|מבול` | |
| R | `קרמה\|מדיטציה\|הארה\|מודעות\|מיינדפולנס` | the modern lexicon of Buddhism: each has its own Hebrew above |

A gated word stands only where the Pali has its counterpart (regex on the Pali without diacritics).

| G | Hebrew | Licence |
|---|---|---|
| G | `דהרמה` | `dhamm` |
| G | `נירוונה` | `nibban` |
| G | `כבוי\|כבויים\|כבו` | `nibbut\|nibbant` |
| G | `ברהמין` | `brahman\|brahmann` |
| G | `חכם\|חכמים\|חכמה` | `dhir` |
| G | `נבון\|נבונים` | `pandit` |
| G | `פתי\|פתאים\|פתיות` | `bal[aeoiy]` |
| G | `בינה\|בינת` | `pann` |
| G | `דעת` | `medh\|nnut\|natv` |
| G | `צמא` | `tanh\|tasin` |
| G | `חשק\|חשקים` | `kam[aeio]` |
| G | `תאווה\|תאוות` | `rag` |
| G | `נחת` | `sukh\|sotth\|phasu` |
| G | `סבל` | `dukkh\|dukh` |
| G | `צער` | `sok\|soc` |
| G | `נזיר\|נזירים` | `bhikkh` |
| G | `פרוש\|פרושים\|פרישות` | `saman\|samann` |
| G | `שקידה\|שוקד\|שוקדים\|שקד\|שקוד` | `appam\|pam[ajd]` |
| G | `רשלנות\|מתרשל\|מתרשלים\|התרשל\|יתרשל\|תתרשל` | `pama[djt]\|pamaj` |
| G | `לב\|ליב\|לבבות` | `citt\|cet[aeo]\|suhajj` |
| G | `מחשבה\|מחשבת` | `man[aeo]` |
| G | `אלמוות` | `amat` |
| G | `אמת\|אמיתות` | `sacc` |
| G | `אמונה\|מאמין\|מאמינים` | `saddh` |
| G | `זכות\|זכויות` | `punn\|labh` |
| G | `מחסה` | `saran` |
| G | `תופת` | `niray` |
| G | `קשב\|קשוב\|קשובים` | `sat[aio]\|patissat` |
| G | `אציל\|אצילים\|אצילות\|אציליות` | `ariy\|ajan` |
| G | `הגות\|הוגה\|הוגים` | `jha` |
| G | `כעס\|כועס` | `kodh\|kujjh` |
| G | `איבה\|איבות` | `ver` |
| G | `זליגות` | `asav` |

## 7. Traps: a bare form that reads as another word (vocalize it every time)
| T | Form | Otherwise read |
|---|---|---|
| T | `אלים\|האלים\|ואלים\|והאלים\|לאלים\|שהאלים\|כאלים` | "violent" |
| T | `מות\|המות\|ומות\|והמות` | the construct "death of": the person is `מָוֶת` |
| T | `ימה\|לימה\|וימה` | "westward, lake" |
| T | `מארה\|ומארה\|למארה\|שמארה` | "a curse" |
| T | `פרוש\|הפרוש\|לפרוש\|ופרוש` | "spread out, sliced" |
| T | `כבו` | "extinguish!" |
| T | `צמא\|הצמא\|בצמא\|לצמא\|והצמא\|וצמא` | "thirsty": the noun is `צָמָא` |
| T | `הזקן` | "the beard" |
| T | `רעות\|הרעות\|ורעות` | "friendship": `רָעוֹת` |

Also to be heard at the reading of the Hebrew alone: `מצטער` "sorry"; `מטופח` "well groomed"; `הרכבות` "trains"; `האלפים` "the Alps"; `שכבו` "that went out" / "they lay"; `אישם` ; `מוסר`; `לבם` / `לבן`; `חברה`; `מקום רע`.

## 8. The chapters
| KEY | Pali | Hebrew | |
|---|---|---|---|
| D1 | Yamakavagga | הזוגות | |
| D2 | Appamādavagga | השקידה | |
| D3 | Cittavagga | הלב | |
| D4 | Pupphavagga | הפרחים | |
| D5 | Bālavagga | הפתי | |
| D6 | Paṇḍitavagga | הנבון | |
| D7 | Arahantavagga | הארהנט | |
| D8 | Sahassavagga | אלף | |
| D9 | Pāpavagga | הרע | |
| D10 | Daṇḍavagga | המקל | |
| D11 | Jarāvagga | הזקנה | |
| D12 | Attavagga | האדם עצמו | |
| D13 | Lokavagga | העולם | |
| D14 | Buddhavagga | הבודהה | |
| D15 | Sukhavagga | הנחת | |
| D16 | Piyavagga | האהוב | |
| D17 | Kodhavagga | הכעס | |
| D18 | Malavagga | הכתם | |
| D19 | Dhammaṭṭhavagga | העומד בדהרמה | |
| D20 | Maggavagga | הדרך | |
| D21 | Pakiṇṇakavagga | דברים מפוזרים | |
| D22 | Nirayavagga | התופת | |
| D23 | Nāgavagga | הפיל | |
| D24 | Taṇhāvagga | הצָמָא | |
| D25 | Bhikkhuvagga | הנזיר | |
| D26 | Brāhmaṇavagga | הברהמין | |

## 9. Self-test lines (`pali_tools.py selftest`)
| ok / bad | Pali | Hebrew |
|---|---|---|
| ok | natthi soko kuto bhayaṁ | אין צער – מניין פחד? |
| bad | natthi soko kuto bhayaṁ | אין עצב, מניין פחד? |
| ok | Nibbānaṁ paramaṁ sukhaṁ | הנירוונה – הנחת העליונה. |
| bad | paramaṁ ārogyaṁ | הנחת העליונה. |
| bad | santo have sabbhi pavedayanti | הצדיקים מלמדים את הטובים. |
| ok | santo have sabbhi pavedayanti | הטובים אכן מלמדים את הטובים. |
| bad | paṇḍito vāpi tena so | הוא חכם בזה. |
| ok | paṇḍito vāpi tena so | בזה הוא כבר נבון. |
| bad | devāpi tesaṁ pihayanti | גם האלים מקנאים בהם. |
| ok | devāpi tesaṁ pihayanti | גם הָאֵלִים מקנאים בהם. |
| ok | taṇhāya jāyatī soko | מן הצָמָא נולד צער, |
| bad | kodhaṁ jahe | יעזוב את החטא, |
| ok | appamādo amatapadaṁ | השקידה – מקום האלמוות, |
| ok | tamahaṁ brūmi brāhmaṇaṁ | לו אני קורא ברהמין. |

## 10. Merged from the translators and the reviewers (by part)
The prohibition is always `אַל`, the god `אֵל`; "to" is a bare `אל` (since 2026-12-25), unless one of the others stands in the line.
### 10.1 D1–D6 (translator; merged 2026-12-25; decisions in `1-דהמפדה/notes--D1.md`)
- **Four verbs of pain, kept apart:** *socati* `דאב`, *vihaññati* `התייסר`, *tappati* `נכווה`, *anutappati* `התחרט`. **Of joy:** *modati* `שמח`, *pamodati* `צהל`, *nandati*, *abhinandati* `עלץ`, *ramati* `נהנה`; *pīti* `עונג`.
- *viharati* `חי` of a way of living, `שכן` of a place (98; 197–199 beside *jīvati* `חי`); *carati* `הלך`, `נהג`; *sukhaṁ seti* `שוכב בנחת`; *bhajati* `דבק ב־`; *cajati* `ויתר`; *anuyuñjati* `התמסר ל־`; *avekkhati* `הביט`; *adhigacchati* `הגיע אל`, *pappoti* `השיג`, *vindati* `מצא`, *nigacchati* `ירד אל`; *pasahati* `הכריע`; *phusati* `נגע`; *paccati* `הבשיל`, *vipāka* `הבשלה`.
- *paduṭṭha* `מושחת`; *pajā* `ההמון`, *jana* `אנשים`, *manussa* `בני אדם`, *puthujjana* `פשוטי העם`, *macca* `בן־תמותה`, *nara* `אדם`; *pathavī* `ארץ`, *raṭṭha* `ממלכה`, *-dheyya* `תחום`; *pāra* `העבר שמנגד`, *tīra* `גדה`; *sāra* `עיקר`, *asāra* `לא־עיקר`; *saṅkappa* `כוונה`; *gocara* `מרעה`; *sammā* / *micchā* `נכון` / `מוטעה`;
  *vajja* `דופי`; *kasāva* `חלאה`, *kāsāva* `הבגד החום`; *yasa* `כבוד` (the Upaniṣads' *yaśas*); *pūjā* `הוקרה`, *sakkāra* `כיבודים`, *issariya* `שררה`; *nindā* / *pasaṁsā* `גנאי` / `שבח`; *viveka* `התבודדות`; *kaṇha* / *sukka* `אפל` / `בהיר`; *vasa* `מרות`; *sambodhi* `ההתעוררות`; *daḷha* `איתן`; *parakkama* `חתירה`; *yojana* `פרסה`;
  *dhammika* `איש דהרמה`; *saddhamma* `הדהרמה הטובה`; *parinibbuta* `כבוי כליל`.
- **Strings that come back:** 47b = 287b; 61b, second pāda = 330a (`אין חֲבֵרוּת לדרך עם פתי`); 80 = 145 but for the last word; 69a, second pāda = 119a (`כל עוד אין הרע מבשיל`); 68a = 314b (`שהעושה אותו אינו מתחרט אחריו`); 37b = 276b (`ממוסרות מָארָה`); 59b = 187b (`תלמידו של הבודהה השלם`).
### 10.2 D7–D13 (translator; merged 2026-12-25; decisions in `1-דהמפדה/notes--D7.md`)
- **The coordinator:** *ākāsa* `אוויר` (`באוויר`), not the Vedic row's `חלל`, which is "outer space" today (92, 93, 175, 254, 255); *antalikkha* keeps `חלל האוויר`.
- 160a = 380 `הרי האדם עצמו הוא המגן של עצמו`; 172b = 382b; 94b ~ 181 `גם הָאֵלִים מקנאים`; *paṭijaggati* `היה על המשמר`; *uttama* of persons `נעלה`, else `עליון`; *citta* "painted" `מצויר`.
- *pariḷāha* `יקידה`; *uyyuñjati* `נרתם ויוצא`; *pallala* `אגמון`, *rahada* `אגם`; *niketa* `מקום מגורים`; *sannicaya* `מאגר`; *pariññāta* `הבין עד תום`; *āhāra* `מחיה`; *antalikkha* `חלל האוויר`; *gati* `מהלך`; *suññata* `ריק`, *animitta* `חסר־סימן`, *vimokkha* `שחרור`; *tādī* `איש כזה`; *vata* `נדר`, *subbata* `שנדריו טובים`; *kaddama* `בוץ`, *paṅka* `רפש`.
- *vītarāga* `חסר־תאווה`; *ramaṇīya* `מהנה`; *āsā* `תקווה`; *visoka* `בלי צער`; *gāthā* `שיר`; *yajati* `זבח`, *huta* `נסך`; *pūjeti* `חלק הוקרה ל־`; *bhāvitatta* `שטיפח את נפשו`; *abhivādana* `קידה`; *vuḍḍha* `גדול`; *āyu* `חיים`; *bala* `כוח`; *chanda* `חפץ`; *uccaya*, *ācināti* `הצטברות`, `צבר`; *kumbha* `כד`; *visa* `רעל`; *vaṇa* `פצע`.
- *dussati* `הרע ל־`; *pacceti* `חזר אל`; *upapajjati*, *uppajjati* `בא אל`; *tasati* `רעד`, *bhāyati* `פחד`; *bhūta* `יצורים`, *pāṇī* `בעלי חיים`; *hiṁsati* `פגע ב־`; *labhati* `זכה ב־`; *pharusa* `קשה`; *sārambha* `זעם`; *bujjhati* `התעורר ל־`; *ābādha* `חולי`; *ñāti* `קרובים`; *pabhaṅgura* `התפוררות`, `מתפורר`; *khaya* `כיליון`; *jaṭā* `שיער סבוך`; *kaṅkhā* `ספק`; *niyata* `מיושב`; *hirī* `בושה`; *ātāpī* `להוט`; *saṁvegī* `נסער`; *vinicchaya* `בירור`; *vijjācaraṇa* `ידיעה והתנהגות`.
- *ānanda* `עליצות`; *andhakāra* `חושך`; *ātura* `חולה`; *dhuva* `יציב`; *jīrati* `הזקין`; *bhijjati* `נשבר`; *koñca* `אנפה`; *patirūpa* `נאות`; *kilissati*, *saṅkilissati* `הזדהם`, *visujjhati* `הזדכך`; *anusāsati* `הורה`; *kira* `אומרים`; *diṭṭhi* `השקפה`; *paṭikkosati* `דחה`; *sevati* `התחבר אל` (293, 310); *sucarita* / *duccarita* `הליכות טובות` / `הליכות רָעוֹת` (168–169, 231–233, 242); *visīdati* `שקע`; *kadariya* `קמצן` (223); *dāna* `נתינה`; *anumodati* `שמח ב־`; *iddhi* `כוח פלא`; *vara* `מובחר`; *paraloka* `העולם האחר`; *yāma* `אשמורת`.
### 10.3 D14–D20 (translator; merged 2026-12-25; decisions in `1-דהמפדה/notes--D14.md`)
- *khandha* `צביר`, pl. `צבירים` (`צברים` are cactuses). The doctrinal lines say only their words: *sabbe dhammā anattā* `כל הדברים לא עצמי`.
Strings that recur
- 183b = 185c `זאת הוראת הבודהות`; 185a, second pāda = 375b `שמור לפי הכללים`; 202a = 251a, first pāda; 203b = 204b `הנירוונה היא הנחת העליונה`; 226b = 293c `זליגותיהם הולכות אל סופן`; 238b = 348b `לא תבוא שוב אל לידה וזקנה`; 248a = 307a `מי שטבעם רע אינם מרוסנים`; 250a = 263a; 254a = 255a; 267b = 367b `הוא אכן נקרא "נזיר"`; 261a, first pāda = 393b; 267a, first pāda ~ 412a `מי שכאן … גם זכות וגם רע`; 189b, 192b, second pāda = 361c.
- Ch. 19's frame: `לא בזה הוא …, ש…`; `הוא נקרא "…"`.
New words
- *kiccha* `קשה`; *nekkhamma* `ויתור`; *pasuta* `מסור ל־`; *upasampadā* `לקח על עצמו`; *pariyodapeti* `מירק`; *upavāda* `השמיץ`, *upaghāta* `הזיק`, *viheṭheti* `הציק`; *panta* `מבודד`; *āyoga* `להירתם ל־`; *titti* `שובע`; *dibba* `של אֵלִים`; *cetiya* `מקום פולחן`; *khema* `בטוח`; *samuppāda*, *uppāda* `הופעה`; *atikkamati* `התגבר על`; *aṭṭhaṅgika* `בת שמונה החלקים`; *kula* `משפחה`; *edhati* `שגשג`; *sāmaggī* `אחדות`; *papañca* `הסתעפות`; *pariddava* `קינה`.
- *ussuka* `טרוד`; *kiñcana* `דבר`; *ābhassara* `מאיר`; *pasavati* `הוליד`; *parājita* `מובס`; *jighacchā* `רעב`; *ārogya* `בריאות`; *santuṭṭhi* `הסתפקות` (375); *lābha* `רווח`; *vissāsa* `אמון`; *niddara* `בלי חרדה`; *saṁvāsa* `לדור עם`; *dhorayha* `שנושא בעול`; *samāgacchati* `נפגש`; *phuṭa* `ספוג`; *paṭibaddha* `קשור אל`; *sotthi* `בשלום`; *suhajja* `ידיד־לב`; *paṭigaṇhāti* `קיבל`.
- *kadariya* `קמצן`, *macchera*, *maccharī* `צרות־עין`, `צר־עין`; *issukī* `מקנא`; *saṭha* `נוכל`; *kitava* `מהמר`; *pakopa* `התפרצות`; *accuta* `שאין נופלים ממנו`; *adhimutta* `פונה אל`; *porāṇa* `עתיק`; *sārathi* `רַכָּב`; *pātheyya* `צידה לדרך`; *niddhamati* `נשף`; *vāyamati* `התאמץ`; *kammāra* `צורף`; *manta* `מַנְתְּרָה`; *kosajja* `עצלות`, *ālasiya* `עצלנות`; *avijjā* `אי־ידיעה`; *pagabbha* `חצוף`; *līna* `נרפה`; *ājīva* `פרנסה`; *pāṇa* `יצור חי`, *pāṇī* `בעלי חיים`; *surā*, *meraya* `משקה חריף`, `שיכר`; *maṅku* `עגום`; *samucchinna* `נכרת`, *samūhata* `נעקר`; *gaha* `לפיתה` (326); *opunāti* `זרה`; *sassata* `נצחי`; *iñjita* `תנודה`.
- *sāhasa* `כפייה`; *niccheyya* `מברר`; *yāvatā*, *tāvatā* `בזה … ש`; *vanta* `שהקיא`; *sādhurūpa* `טוב־צורה`; *bhikkhati* `קיבץ נדבות`; *bāheti* `הרחיק`; *tulā* `מאזניים`; *virāga* `אי־תאווה`; *cakkhumant* `בעל העיניים`; *dvipada* `ההולך על שתיים`; *paṭipajjati* `הלך ב־`; *akkhāti* `אמר`; *nibbindati* `סלד מן`; *bhūri* `תבונה`; *vanatha* `סבך` (344); *sineha* `חיבה`; *kumuda* `נופר`; *brūheti* `קידם`; *sugata* `מי שהליכתו טובה`; *antarāya* `סכנה`; *bandhava* `בני משפחה`.
### 10.4 D21–D26 (translator; merged 2026-12-25; decisions in `1-דהמפדה/notes--D21.md`)
- `עֵרִים` vocalized (bare: "cities"). Riddling verses (97, 294–295, 398, 421) say what the words say; the commentary's key stands in the note, named.
Strings that recur inside the part
- 368b = 381b; 342a = 343a; 386b = 403b; 396c = 421b; 346b ~ 347b; 361c = 192b, second pāda; 360–361 `להיות שמור ב… – טוב, טוב להיות שמור ב…`; 415a ~ 416a `מי שכאן, אחרי שעזב את …, ינדוד חסר־בית`.
New words
- *pariccāga* `ויתור`; *vipula* `רחב`; *kicca* / *akicca* `מה שיש / אין לעשות`; *unnaḷa* `יהיר`; *sampajāna* `יודע היטב`; *khattiya* `לוחם`; *sotthiya* `מלומד`; *anīgha* `בלי צרה`; *addhagū* `ההולך בדרך`; *atandita* `אינו נלאה`; *nihīna* `נחות`; *sithila* `רפוי`; *saṅkassara* `שיש בו חשד`; *dukkaṭa* / *sukata* `מעשה רע` / `טוב`; *khaṇa* `רגע`; *lajjati* `התבייש`; *samādāna* `לקח על עצמו`.
- *ativākya* `דברי גידוף`; *seṭṭha* `הטוב מכול`; *assatara* `פרד`; *disā* `כיוון`; *yoniso* `מן השורש`; *niggaṇhāti* `אחז`; *dugga* `קשה למעבר`; *nipaka* `פיקח`; *abhibhavati* `גבר על`; *parissaya* `פגעים`; *matteyyatā* and its like `המסירות ל־`.
- *plavati* `קפץ`; *sahati* `הכריע`; *jammī* `נבזה`; *khaṇati* `חפר תחת`; *anusaya* `רדום`; *vāha* `נחשול`; *latā* `צמח מטפס`; *somanassa* `שמחות`; *sāta* `מתוק`; *purakkhata* `סוגר עליו`; *apekkhā* `כמיהה`; *bhava* `קיום`; *vitakka* `הרהור`; *byanti* `קץ`; *anupalitta* `לא דבק`.
- *mettā* `ידידות`; *siñcati* `הריק`; *saṅgātiga* `שהתגבר על ההיצמדויות`; *loha* `מתכת`; *suñña* `ריק`; *vipassati* `רואה בבהירות`; *pāmojja* `צהלה`; *paṭisanthāra* `מסביר פנים`; *pamuñcati* `השיר` (377); *lokāmisa* `פיתיון העולם`; *codeti* `המריץ`; *yuñjati* `נרתם`.
- *saṁyoga* `רתימה`, *visaṁyutta* `לא רתום`; *dara* `חרדה`; *viraja* `בלי אבק`; *uttamattha* `התכלית העליונה`; *tapati* `לוהט`; *tejas* `זוהר`; *dhī* `חרפה`; *namassati* `השתחווה`; *gotta* `שושלת`; *gahana* `סבך`; *paṁsukūla* `סמרטוטי אשפה`; *bhovādī* `אומר־הו`; *akkosa* `עלבון`; *anussada* `לא מתנפח`.
- *ālaya* `היאחזות`; *akathaṅkathī* `אינו שואל "איך"`; *amatogadha* `עומק האלמוות`; *aneja* `בלי רטט`; *upadhi* `משען`; *sītibhūta* `צונן`; *cuti* / *upapatti* `נפילה` / `בוא`; *apāya* `אובדן`; *nhātaka* `רחוץ`; *usabha* `פר`; *pubbenivāsa* `משכנות קודמים`; *vosita* `הושלם`.
### 10.5 Review R1, D1–D13 (merged 2026-12-25; table in `1-דהמפדה/review--R1.md`)
- *tādī* `איש כזה` in every copy; *abhabba* `אינו יכול`; *kusala* in number `מעשים ראויים`; *samaṁ*, *sama* `במידה שווה`; *vara* `מובחר מ־`; *bhaya* as an adjective `מפחיד`; a past participle of going is past (`אחרי שהלך אל`); *mutto* `שהשתחרר`.
### 10.6 Review R2, D14–D26 (merged 2026-12-25; table in `1-דהמפדה/review--R2.md`)
- *upasama* before a genitive `השקטת`; *pāragū* `הגיע אל העבר שמנגד`; *piyaṁ karoti* `הפך לְאָהוּב על`; *attha* / *anattha* (256) `לעניין` / `לא לעניין`; *sevati* with a deed `עסק ב־`; *aduṭṭha* `בלי לשנוא`; *ñāti* in the singular `קרוב־המשפחה`; *seyyo … yañce* `מוטב … מש־`; the causative *ramessu* `תיתן … ליהנות`.
### 10.7 The last reader (merged 2026-12-25; `1-דהמפדה/review--R3.md`)
- *dhammadhara* `נושא את הדהרמה` (`נושא הדהרמה` is "the topic"); *seyyo* before an infinitive `מוטב` (104, 308); *pāpiyo* / *seyyaso* `רע יותר` / `טוב יותר`; *mā* without a verb of its own `לא`; *abhivādanasīlī* `שהקידה היא דרכו`. Vocalized: `לִזְכוּת` ("to merit"), `לְמִרְעֵהוּ`, `הַגָּדָה`, `מִבָּנִים`, `אָגוּר`, `מוֹסֵרוֹת`.
- 29b (the coordinator): the verb before the simile, against the Pali order: the other order had to be read twice.
### 10.8 2026-12-25 harmonization (after Round 13)
- The fourteen splits of §3 from the Vedic corpus stand (the lead): the Buddhist sense differs, or the Vedic Hebrew would mislead here. Nothing changed for them.
- The independent reading of the 33 lines changed after the reviews, 5 changed: 67a, 68a `לא / וטוב שנעשה מעשה ש…` (*taṁ kammaṁ … yaṁ* "a deed that"; `המעשה, ש…` was heard as a second "that"); 70a *kusagga* `קצה עלה של עשב הַקּוּסָה` (`בקצה של עשב` was heard "at the edge of the grass"); 243a *malatara* `כתם גדול יותר מן`; 419a *sabbaso* with a verb of knowing `מכל צד` (the old commentary: *sabbākārena*), not "all the beings".
