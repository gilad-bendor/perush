# Project 9: A Man and his God (ETCSL 5.2.4)

The translators' and reviewers' brief: `../../reports/round-12/run-2--translator-brief.md`.

## Scope
The Sumerian poem of the sufferer and his personal god: **122 of 141 entries** (key MH; the Akkadian "Man and his God" is `../../הימנונות-ותפילות-אכדיים/3-תפילות-הסובל/`, key MG).
**Left out by the measured rule** (`../../tools/sux_companions.py damage`): 20–27 and 82–97 (19 surviving lines, two readable; ETCSL has no lines 92–96).

## Base text
- ETCSL 5.2.4 (`../../sources/ETCSL/5.2.4--Man-and-his-god/`, CC BY-NC-SA 3.0; TEI from the OTA bulk corpus). ETCSL's own lemmas stand in the TEI.
- **No ORACC** (unreachable from the cloud on 2026-12-23): no morphology; every verbal chain is our own analysis ("ניתוח שלנו").
- Rank 3: ETCSL's English (`translation.md`), read only after our own reading.
- Not available: Kramer 1955 ("Man and his God"), © and not owned.

## Tools
`python3 -I -B ../../tools/sux_companions.py data|tr|rel|src|heb|lexmap …` (reading); `python3 -I ../wisdom_tools.py verify MH [--strict]`, `build`.

## Line numbering
ETCSL's composite numbers. One file, `annotated-MH.rtl.md`.

## Decisions
### Repeated strings
| Sumerian | Lines | Hebrew |
|---|---|---|
| *nam-maḫ diĝir-ra-na zid-de₃-eš-še₃ …-me* | 1 / 133 | `את נשגבות אֵלוֹ בנאמנות יאמר!` / `אומר` |
| *gu-gin₇ … si-il* | 3, 59, 68 (115 with *ka tar*) | `כחוט … פילח` |
| *i-si-iš … šag₄ diĝir-ra-na … ḫuĝ* | 8 / 121 | `יללה … את לב אֵלוֹ יָנִיחַ` / `הניחו` |
| *a₂ ḫul* | 10, 16, 36 | `זרוע(ו) … לרעה`, `זרוע רעה` |
| *šu ḫul dug₄* | 14, 66, 75 | `יד רעה שלח ב־` / `היד הרעה אשר נשלחה ב־` |
| *inim zid dug₄-ga-* | (29), 38 / 122 | `דבר האמת אשר אמרתי` / `אשר אמר` |
| *lul-še₃ i₃-kur₉* / *ḫul₂-la … kur₉* | 29 / 130 | `אל שקר נכנסה` / `אל שמחה הכניס` |
| *ur₅ (mu-)uš₂*, *šag₄ (mu-un-)sag₃* | 33, 34, 71 | `הכָּבֵד מת`, `הלב נכה` |
| *šag₄ ḫul … dim₂ / du₃*, *ud … ib₂* | 43, 48 / 111 | `לב רע עיצב` / `הוקם`; `זעף` |
| *la₂* | 44, 45, 62 | `אני פָּחוּת` |
| *dam-bi nu-me-en-na*; *… tal₂-tal₂*; *ulu₃ ak-gin₇ … sig₁₀* | 78–80 / 126–128 | `אף שאשתו אינני`; `הרחיבה והרחיבה`; `כמעשה רוח הדרום הִנִּיחָה` |
| *ḫa-lam-ma … bur₂-ra / bad* | 106–107 / 114 | `האבוד`; `*הגלוי*` (*bur₂*) / `*הפתוח*` (*bad*) |
| *inim ḫi-li-a ḫe₂-ni-be₇* | 108, 111 (112) | `דבר חן יאמר!` |
| *ki-bi ḫa-ma-gi₄-gi₄* | 119, 141 | `למקומו ישוב לי!` (= INC 271, IB 110) |

### Rulings
1. **104:** *ud na-me dumu nam-tag nu-tuku ama-a-ni nu-tu-ud*: two negations, "without guilt" and "did not bear", with *ud na-me* "ever": every child born has guilt. Said by the "wise youths" of 103 and quoted by the sufferer, who had called himself *gal-an-zu* too (44). It does not say that birth is the guilt.
2. **105:** *kuš₂* "toil" is the subject of *la-ba-sa₂* "did not reach / equal" (starred); *erin₂* is the troop or workforce: after the single child, the collective; after birth, "from of old".
3. *la₂* + *-na-* (44, 45, 62) = "be less than", decided by 63 *a-ga-še₃ … gi₄*; ETCSL "tied up with" in 44–45, "less qualified" in 62.
4. *-ra-* "to you" in 31 and *mu-e-rig₇* (32), *-gi₄-gi₄-in* (40), *-ta-DU-un* (41): from 31 he speaks to the god, who is the giver of the toil.
5. 101: *-ra- … -en* = "I do not rise for you" (first person), against ETCSL's "you do not let me rise".
6. 106–107, 114: forgotten and open sins, read by the pair *ḫa-lam* / *bur₂*, *bad*; ETCSL's prose of 106–112 differs.
7. 111–112: *ud …-a zu* = "who knows a day of wrath", not titles of prayers (ETCSL); 112 *ḫu-mu-dug₄* is *ḫamṭu*, affirmative (`אכן אמר`).
8. *u₃-mi-zu* (113) = *u₃-mu-e-zu*, second person: the god makes him know his guilt.
9. 126 keeps 78's first person inside the narrative: left as it stands, in quotation marks.
10. 125 *ba-ra-* with *-ta*: ablative, "drew his hand away from".
11. *niĝ₂-gig* (75) by sense `דבר מר` (as INC 160, 244), beside *šu ḫul dug₄* that he suffers; not `תועבה`.
12. *šag₄-ne-ša₄* `תחנונים` (the harmonization of 2026-12-22).

### 120–132: does the restoration answer the complaint word for word?
| Answer | Complaint | The word |
|---|---|---|
| 120 `דמעות מרות … שמע` | 16 | *er₂ gig, šeš₂ / še₈* |
| 121 `את לב אֵלוֹ … הניחו` | 8 | *i-si-iš, šag₄ diĝir, ḫuĝ* |
| 122 `את דבר האמת … לקח` | 29, 38 | *inim zid dug₄-ga* |
| 125 `מן הדבר הרע` | 42 | *ḫul-ĝal₂, inim* |
| 126, 127, 128 | 78, 79, 80 | whole clauses |
| 129 `את נַמְתָּר … עקר` | 73 (12) | *nam-tar*; Asag (74) is not named again |
| 130 `את עמלו … אל שמחה הכניס` | 29, 47, 72 | *du-lum*; *kur₉* |
**Not answered:** the friend and the companion, the shepherd and the herdsman, hunger, the dreams. The god removes what is in the body and the heart; nothing is said of society.

## Proposals
- `פילח כחוט` *gu-gin₇ si-il* · `הָנִיחַ את הלב` *šag₄ ḫuĝ* · `נשגבות` *nam-maḫ* · `רב־דעת` *gal-an-zu* · `איש השקר` *lu₂-lul* (Šuruppag `שקרן`) · `השתחוויה` *šu-kin* · `מחסור` *su-gu₇* · `פָּחוּת` *la₂* · `אנקה` *zaraḫ* · `עד אימתי` *en-na-me-še₃* · `נתיב נאמן תפס` *us₂ zid dab₅* · `יום קדרות` *su-mu-ug* · `דמעות תחנונים` *er₂-šag₄-ne-ša₄* · `עקר` *bu₃ ak*.

## Key findings
- **The ancient mind.** His "why" is only "why am I the lesser?" (44–45); he does not ask why the suffering came. His complaint against the god is one: "you do not answer the liar" (40), and "you gave me toil as a gift" (32), in the words of royal gifts.
- Grief has bodies: the stricken heart embraces him as a husband though he is "not its wife", moaning opens its lap like a mother (78–79), Asag bathes in him (74).
- Prayer is a team: mother, sister, wife and singer weep on his behalf (64–68), and prayer is oil on the god's flesh (124, as LNI 305–308).
- Confession is uttered as praise (*ka tar … si-il*, 115).
- The healer quotes the patient: 126 repeats "though I am not its wife" in the first person.
- **MH and its Akkadian companions.** MH alone has the saying that no child is born without guilt, the open confession at the gate, and the weeping women; Ludlul alone has the hidden mind of the gods (II 34–38), the catalogue of demons and illnesses, some sent back to their places (III 69–75); MG alone has the sinner who does not know his sin (13) and a god who answers, promises life and commands charity (48–67). In MH the god never speaks.
- **The Bible.** 104 beside Job 15:14 (`יְלוּד אִשָּׁה`), said there by Eliphaz against Job, here by the sufferer of himself; Eccl 7:20, 1 Kgs 8:46; Ps 51:7 (divergence: the first person, conception). `הֹדִיעֵנִי` (Job 13:23) = 113; `תֶן לוֹ תוֹדָה` (Josh 7:19) = 115; `אָבִי אַתָּה` (Jer 2:27) = 98; Ps 19:13 and 90:8, hidden and open sins = 106–107; Ps 30:12 = 130.

## Gate bugs (the plain word is written; 9 hits)
- `כָּבֵד` (4, 33, 71): license the root כבד by Sum. *ur₅*.
- `רחמים` (99, 118): license by Sum. *arḫuš*.
- `דעת` (61, 103): license by Sum. *gal-an-zu*.
- `ישר` (103): license by *si* + *sa₂* as separate lemmas (`si[…] sa2[…]`).
- `לקח` (122): license by Sum. *šu … ti* (ETCSL's lemma is `te`).

## Progress
- 2026-12-23: 122/122 drafted, read three times, verified; header, `translation--head.rtl.md` and `translation--intro-MH.rtl.md` written (translator T2). ETCSL's English was opened after the whole draft; it led to a second look at 44–45, 62–63, 75, 105, 109 and 111–112, each decided from the Sumerian.
- 2026-12-23: base secured, skeleton generated, tools and brief ready (the coordinator, Round 12 run 2).

## Review
Reviewer R2 (independent), 2026-12-23. **Pass 0 was blind for all 122 lines**: read from `MH--source.txt` and saved before any annotated file, this file, the translation or ETCSL's English was opened (the shared word list in §5 of the translators' brief had been seen).

**Changed `>` lines per pass:** pass 1 (fidelity) 20; pass 2 (consistency) 2; pass 3 (the Hebrew) 13; 33 different lines of 122.

Notable changes:
- 9: `כי אדם` → `אדם`: "for" is ETCSL's.
- 42: `דבר *בושה* …` → `דבר *בושה הביא*`: *mu-DU* is written; the ergative subject and an object call for "bring", as 41.
- 73: `בידי נַמְתָּר פניי שונו` → `בידו של נַמְתָּר – את (פניי) שינה`: active (*-n-*), and "my" is not written.
- 74: `רוחץ` → `רחץ`; 112: `שמחה יאמר!` → `שמחה אכן אמר!`: *ḫamṭu*, in 112 with the affirmative *ḫu-*.
- 101: `לא אקום לך` → `איני קם לך`: the same marû as 102. The first person stands: *-ra-* "to you" excludes "you do not let me rise".
- 104: `ביום כלשהו` → `בשום יום`: *ud na-me* with a negation, as Šulgi B 274 and E 201.
- 107: `והדבר הגלוי` → `הדבר *הגלוי*`: no "and"; *bur₂* starred. 114: `*הגלוי*` → `*הפתוח*`: *bad* is another word.
- 106: `אֵלִי, האבוד` read "my god, the lost one" → `אֵלִי – האבוד`.
- 11 `את יומו` → `את היום`; 19 `בלב` → `בלבו`; 140 the bracket set on the restored word only.
- 80, 128 `הניחה` ("soothed", the poem's own word for *ḫuĝ*) → `הִנִּיחָה`; 131 `נוצרת פה` ("is created here") → `נוֹצֶרֶת פֶּה`; 28 `עמי` ("my people") → `עִמִּי`; 63 `מושב` → `מוּשָׁב`; 67 `תגלה` → `תְּגַלֶּה`.
- Notes: "he does not ask why" (he does, 44–45); the friends "left him" (they do not tell him the truth); Job 3:20 at 32 removed (no real contact).

**Asked by the coordinator.** The negations of 40, 78–79, 101–105 and 126 are right, with 104 as above. 126–128 repeat 78–80 in the same words, except where the Sumerian differs (*a₂* "arm" for *ur₂* "lap").

Open points: 4 (who soothes whom); 30 (*mu-un-na-dab₅*: "I bowed" or "he made me bow"); 31; 44–45, 62 (*la₂* "less" or "tied"); 98; 105 *kuš₂ la-ba-sa₂*; 106–112, where ETCSL reads quite differently (prayer titles).

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated file(s); merged by Bible verse into `../parallels-index.md`. Do not edit the table by hand.

### Parallels index (MH)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 35 | šul-me-en sipad zid-ĝu₁₀ mu-da-ib₂ igi erim₂ mu-un-du₈ | עלם אני; רועי הנאמן זעף עליי, בעין אויב ראה אותי; | `לָמָּה-פָנֶיךָ תַסְתִּיר; וְתַחְשְׁבֵנִי לְאוֹיֵב לָךְ` (איוב יג:כד) | equivalent |  |
| 38 | gu₅-li-ĝu₁₀ inim zid dug₄-ga-ĝu₁₀-uš lul ma-ši-ĝa₂-ĝa₂ | רֵעִי, על דבר האמת אשר אמרתי, שקר לי שָׂם; | `גַּם-אִישׁ שְׁלוֹמִי אֲשֶׁר-בָּטַחְתִּי בוֹ אוֹכֵל לַחְמִי; הִגְדִּיל עָלַי עָקֵב` (תהלים מא:י) | equivalent | בלודלול I 84–88 האח, הרֵעַ, החבר והעמית. |
| 44 | gal-an-zu-me-en šul nu-zu-ra a-na-aš mu-un-na-la₂-en | רב־דעת אני; מול עלם אשר אינו יודע – למה אני פָּחוּת? | `גַּם לִי לֵבָב כְּמוֹכֶם לֹא-נֹפֵל אָנֹכִי מִכֶּם` (איוב יב:ג); `וְעַתָּה שָׂחֲקוּ עָלַי צְעִירִים מִמֶּנִּי לְיָמִים` (איוב ל:א) | equivalent |  |
| 47 | ud uĝ₃ šar₂-re ḫa-la ba-ba du-lum ḫa-la ba-ĝu₁₀-um | ביום אשר לעם הרב חלקים חולקו – העמל הוא החלק שחולק לי. | `וְלֵילוֹת עָמָל מִנּוּ-לִי` (איוב ז:ג) | equivalent | גם שם העמל הוא מנה שחולקה. |
| 54 | kaskal-la DI? X-la-bi ĝiš-gin₇ mu-un-kud-e | בדרך – … …ו כעץ כורת; | `וַיַּסַּע כָּעֵץ תִּקְוָתִי` (איוב יט:י) | equivalent |  |
| 69 | diĝir-ĝu₁₀ kalam-e ud ba-zalag ĝa₂-ar ud ma-ku₁₀-ku₁₀ | אֵלִי, על הארץ היום הֵאִיר, לי היום חשך; | `וַאֲיַחֲלָה לְאוֹר וַיָּבֹא אֹפֶל` (איוב ל:כו) | equivalent | בלודלול II 119 `חשך היום לכל משפחתי`, ו־I 119–120 `אוּלַי ביום יישר חסדי … תאיר שִׁמְשִׁי`. |
| 77 | ud šu₂-uš-e maš₂-ĝi₆ nu-ĝar-ra ĝa₂-la nu-mu-ta-dag-ge | יום־יום חזיון לילה של זדון אינו חדל ממני. | `וְחִתַּתַּנִי בַחֲלֹמוֹת; וּמֵחֶזְיֹנוֹת תְּבַעֲתַנִּי` (איוב ז:יד) | equivalent |  |
| 98 | diĝir-ĝu₁₀ za-e a-a ugu-ĝu₁₀-me-en igi-ĝu₁₀ ḫe₂-⸢ši⸣-[X-il₂] | אֵלִי, אתה אבי מולידי אתה; עיניי אליך [יינשאו]! | `אֹמְרִים לָעֵץ אָבִי אַתָּה` (ירמיהו ב:כז) | equivalent | אותה פנייה עצמה בפי עובדי האלילים, "אבי אתה"; ושם בהמשך: "ילידתנו". |
| 100 | en-na-me-⸢še₃⸣ en₃-ĝu₁₀ nu-tar-re-en ki-ĝu₁₀ nu-kiĝ₂-kiĝ₂-en | עד אימתי עליי לא תשאל, את מקומי לא תבקש? | `עַד-אָנָה יְהוָה תִּשְׁכָּחֵנִי נֶצַח` (תהלים יג:ב) | equivalent |  |
| 104 | ud na-me dumu nam-tag nu-tuku ama-a-ni nu-tu-ud | 'בשום יום, ילד אשר עוון אין לו – אִמו לא ילדה; | `כִּי אָדָם אֵין צַדִּיק בָּאָרֶץ אֲשֶׁר יַעֲשֶׂה טּוֹב וְלֹא יֶחֱטָא` (קהלת ז:כ); `כִּי אֵין אָדָם אֲשֶׁר לֹא יֶחֱטָא` (מלכים א ח:מו) | equivalent |  |
| 104 | ud na-me dumu nam-tag nu-tuku ama-a-ni nu-tu-ud | 'בשום יום, ילד אשר עוון אין לו – אִמו לא ילדה; | `מָה-אֱנוֹשׁ כִּי-יִזְכֶּה; וְכִי-יִצְדַּק יְלוּד אִשָּׁה` (איוב טו:יד) | equivalent | גם שם אלה דברי חכם אל הסובל, ובלשון של לידה; אלא ששם אומר אותם אליפז אל הסובל, וכאן הסובל עצמו מצטט אותם. |
| 104 | ud na-me dumu nam-tag nu-tuku ama-a-ni nu-tu-ud | 'בשום יום, ילד אשר עוון אין לו – אִמו לא ילדה; | `הֵן-בְּעָווֹן חוֹלָלְתִּי; וּבְחֵטְא יֶחֱמַתְנִי אִמִּי` (תהלים נא:ז) | divergence | שם בגוף ראשון ובשעת ההריון; כאן כלל על כל ילד. |
| 106 | diĝir-ĝu₁₀ ḫa-lam-ma niĝ₂ saĝ-bi-še₃ mu-da-ab-sud-da-ĝu₁₀ | אֵלִי – האבוד, הדבר אשר *לראשיתו רחק ממני*, | `שְׁגִיאוֹת מִי-יָבִין; מִנִּסְתָּרוֹת נַקֵּנִי` (תהלים יט:יג) | equivalent |  |
| 107 | niĝ₂ bur₂-ra X-bi igi-zu-še₃ ĝe₂₆-e bi₂-ak-a-ĝu₁₀ | הדבר *הגלוי*, …ו, אשר אני לפניך עשיתי – | `שַׁתָּ (שַׁתָּה) עֲוֹנֹתֵינוּ לְנֶגְדֶּךָ; עֲלֻמֵנוּ לִמְאוֹר פָּנֶיךָ` (תהלים צ:ח) | equivalent |  |
| 113 | diĝir-ĝu₁₀ X X nam-tag-ĝu₁₀ igi-ĝu₁₀ u₃-mi-zu | אֵלִי, … … את עווני לעיניי כשתודיע – | `כַּמָּה לִי עֲוֹנוֹת וְחַטָּאוֹת; פִּשְׁעִי וְחַטָּאתִי הֹדִיעֵנִי` (איוב יג:כג) | equivalent | אותה בקשה: שהאל יודיע לסובל את עוונו. איוב מבקש ראיה; כאן ההודעה היא הדרך אל הווידוי (114–115). |
| 115 | ĝuruš-me-en ka tar nam-tag-ĝu₁₀ igi-zu-še₃ ga-si-il | בחור אני; *תשבחת*, את עווני, לפניך אֲפַלֵּחַ! | `שִׂים נָא כָבוֹד לַיהוָה אֱלֹהֵי יִשְׂרָאֵל וְתֶן לוֹ תוֹדָה; וְהַגֶּד נָא לִי מֶה עָשִׂיתָ` (יהושע ז:יט); `אוֹדֶה עֲלֵי פְשָׁעַי לַיהוָה` (תהלים לב:ה) | equivalent | גם שם הווידוי על החטא הוא "תודה" לאל. והשוו . |
| 130 | ⸢ĝuruš⸣-a du-lum-ma-ni ḫul₂-la mu-ni-in-kur₉ | את עמלו של הבחור אל שמחה הכניס; | `הָפַכְתָּ מִסְפְּדִי לְמָחוֹל לִי` (תהלים ל:יב) | equivalent |  |
| 131 | {d}udug sig₅ ka?-e en-nu-uĝ₃ ak maškim mu-un-da-an-tab | רוּחַ־מָגֵן מעולה, נוֹצֶרֶת פֶּה?, נציב, צירף אליו; | — | divergence | בלודלול I 45–46 רוח־המגן ואלת־המגן עוזבות; כאן הן ניתנות. |
| 142 | [nam-tag-ĝu₁₀] ḫe₂-mu-e-du₈ | [את עווני] תפטור! | `וּמֶה לֹא-תִשָּׂא פִשְׁעִי וְתַעֲבִיר אֶת-עֲוֹנִי` (איוב ז:כא) | equivalent |  |
