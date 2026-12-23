# Project 4: the Lament for Nibru (ETCSL 2.2.4)

The translators' and reviewers' brief: `../../reports/round-12/run-2--translator-brief.md`.

## Scope
The whole composition: **326 entries** (ETCSL 1–323 with the pluses 255A, 290A, 291A), twelve *kirugu*; 4 unreadable lines, nothing left out.

## Base text
- ETCSL 2.2.4 (`../../sources/ETCSL/2.2.4--Lament-for-Nibru/`, CC BY-NC-SA 3.0; TEI from the OTA bulk corpus). ETCSL's own lemmas stand in the TEI.
- **No ORACC** (unreachable from the cloud on 2026-12-23): no morphology; every verbal chain is our own analysis ("ניתוח שלנו").
- Rank 3: ETCSL's English (`translation.md`), read only after our own reading.
- Not available: Tinney 1996 (*The Nippur Lament*, the scholarly edition), © and not owned.

## Tools
`python3 -I -B ../../tools/sux_companions.py data|tr|rel|src|heb|lexmap …` (reading); `python3 -I ../lament_tools.py verify LNI [--strict]`, `build LNI`.

## Line numbering
ETCSL's composite numbers, straight through. Files: `annotated-1.rtl.md` (1–178, *kirugu* 1–6), `annotated-2.rtl.md` (179–323, *kirugu* 7–12).

## Decisions
### Repeated strings: one fixed Hebrew each (binding for both files)
| Sumerian | Lines | Hebrew |
|---|---|---|
| *lil₂-e a-gin₇ ib₂-sag₃ ki-bi me-na gi₄-gi₄* | 2 = 6 = 11 | `המשב – איך הכה אותה! למקומה – מתי תשוב?` |
| *X … ba-du₃-a-bi* | 1, 7–10 | `X ההוא, אשר נבנה –` (gender and number by X; 1 `הרפת ההיא, אשר … נבנתה –`) |
| *X er₂ a-še-er ma-ra-ba* | 53 / 55 | `X דמעות ואנחה לך קָצַב / קָצְבוּ,` (ḫamṭu) |
| *šir₃ gig-ga im-me šu-luḫ zid ḫa-lam-ma-še₃* | 54 / 56 | `שיר מר אומר(ות), על הטהרה הנאמנה שאבדה.` (the verb agrees with the house / the bricks) |
| *a₂-še*; *i₃-ne-eš₂* | 119, 123, 140, 157, 182, 214, 247, 297; 121, 184, 247, 248, 297 | `הנה עתה`; `עתה` (247 `עתה, הנה עתה`) |
| *en-še₃* / *en₃-še₃*; *ud en₃-še₃* | 37, 80, 143, 181; 36, 179, 195 | `עד מתי`; `הימים – עד מתי –` |
| *en-na-me-še₃*; *me-na* | 31; 2 = 6 = 11 | `עד אימתי`; `מתי` |
| *a-na-še₃*, *a-na-aš*; *ta-aš*, *ta-še* | 34, 39, 81, 92; 83, 90, 144 | `למה`; `על מה` (as LU 324) |
| *u₃-mu-un-bi*; *u₃-mu-un-zu* | 70, 75, 79, 95, 111; 142, 157, 182, 184 | `אדונה` / `אדונו`; `אדונך` |
| *(e-ne) dug₄-mu-na-ab* | 142–149 | `– (אליו,) אמרי לו!` |
| *…(e-ne) in-na-an-dug₄-ga-am₃*; *e-ne-er in-na-an-dug₄-ga-am₃* | 166, 171, 173, 187, 188, 201, 277, 278; 314–317 | `– אמר לו`; `– אליו אמר` |
| *ki-bi … gi₄* | 2, 100, 164, 165, 214, 221, 225 | `למקומו השיב` / `שב` |
| *aĝ₂ ul-bi ki-bi bi₂-in-gi₄-am₃* | 100 = 164 | `את הדברים הקדומים שלה למקומם השיב` |
| *ki-bi-še₃ … ĝar* | 168, 267, 269, 280 | `במקומו שָׂם` |
| *na-aĝ₂-zu in-tar-ra* | 158, 196, 203; 199 = 200 with *gal-zu* | `את גורלך גזר` |
| *bal-zu in-su₃-ud-dam*; *bal-bi in-su₃-ud-da-am₃* | 199 = 200; 237 | `תקופתך תאריך`; `את תקופתה האריכו` (four gods act) |
| *(na-aĝ₂)-še₃ bi₂-ib-tar-re* / *nam-še₃ … tar-ra* | 194, 281 / 25 | `לגורל גוזר` / `לגורל נגזר` |
| *arḫuš (šag₄-ne-ša₄) … tuku* | 133, 150, 158, 184, 265 | `רחמים (ותחינה) על… היו / יהיו לו` |
| *a₂-bi … tag … en₃-bi nu-tar-ra-am₃* | 112, 115 | `בזרועו לא נגע, עליו לא שאל.` |
| *šu-bi … gi₄* | 95, 153 | `את גמולה השיב` / `את גמולו ישיב` (2026-12-23; "השיב את ידו" reads "drew back his hand") |
| *šu ḫul dug₄*; *šu pe-el-la dug₄*; *šu la₂*; *šu suḫ₃-a dug₄* | 57, 167, 263, 299; 13; 169; 15 | `יד רעה שלח ב־`; `יד טמאה נשלחה ב־`; `יד מתח על`; `נבוך` |
| *mu-ni-in-kur₉* "turn into" | 99, 102, 160, 191, 193, 202, 261 | `הכניס (אל)` |
| the day list *ud … e-ne im-mi-in-…-a* | 248–261 | `יום, ש…` + future for the infinitives, then `– הוא …` in the past |
| the day list *ud … nu-di / -e* | 284–293 | `יום, ש…` + future; negated `לא יאמר` |
| *in-de₃-(a-)ĝen-na* "went along with" | 190, 309, 318 | `עם … הלך` |
| *lu₂(-u₃) lu₂-ra inim kur₂ nu-di* | 284, 291 | `שאיש לאיש דבר נכרי לא יאמר` |
| *e-ne / e-ne-eš … bi₂-in-eš-am₃* | 215, 223, 225, 233, 238 | `הם אמרו` / `אמרו` |
| *inim-bi im-de₆-a(m₃)* | 217, 227 | `את הדבר ההוא הביאו` |
| rubrics | 50, 76, 113 …; 52, 78 … | `קירוגו ראשון.` …; `הגישגיגל שלו.` |

### Rulings
1. **Line-final *-am₃* / *-a-am₃*** on a finite verb (95–112, 119–133, 157–175 and later): the plain Hebrew past (or participle for *marû*), no `הוא`, no `אכן`; explained once, at 95. *-dam* = what is about to be done.
2. ***ba-ra-*:** ablative "out of" before verbs of motion (28 *šub*, 29 *sag₂ dug₄*, 77 and 111 *e₃*, 114 *dal*), all with an agent *-n-*, so transitive: the lord did it. Before *pad₃* and *zu* (18, 21): the emphatic negation, `בַּל`.
3. **Who struck** (2 = 6 = 11): the wind (*lil₂-e*, the ergative, resumed by *-b-*). In 104 the agent is *-n-*, the lord, and *lil₂-e* is the goal: `למשב הכה אותו`.
4. **Who scattered:** 4 stays a question; 28–29 an unnamed "he" (*-n-*, *e-ne*), named `אדונה` at 70 and Enlil only at 134. ETCSL's added "Enlil" is refused.
5. ***-b-* as agent** (in *ḫamṭu*) is the people (17, 35, 39, 73), or the enemy (94, 129, 167), never the lord (*-n-*): so 94 is the stranger's deed, not the lord's. Where no one is named it is passive or impersonal in Hebrew (106 `כָּלוּ`, 107 `נעשתה`; 65–67 `כילו`, `רידדו`, `היזו`); in 110 it is the house, in 302 the beer and the syrup.
6. **Second person** (*-ra-*, *-ri-*, *-e-ši-*): the addressee is the city, feminine, in *kirugu* 2 (53, 55), 5 and 6.
7. ***kirugu* 4 is spoken by the city** (first person, feminine); *-ĝu₁₀* in 120–131 is "my groan, my heart …", not ETCSL's "my people".
8. *ni₂ sun₅-sun₅* (60) = "humble oneself" (as 286, 290A), against the lemma "to enter".
9. **A split by sense:** *niĝ₂-gig ak* (290A–291A, 292) = `תועבה (עשה)`, the every-corpus Hebrew of *niĝ₂-gig*; the Emesal *aĝ₂-gig* (89, 94, 107, 131) stays `מרירות`.
10. *u₂* = `עשב` as pasture (35), `מזון` as the food of a city or a temple (105, 205, 275, 277).
11. 187: the bricks speak (*še-eb* stands before the verb), 188 Ninlil ("my women's quarters").
12. 208 *ba-da-an-gur-re-eš* and 209 *mu-e-de₃-re₇-eš*: deeds of restoration in the chain, against ETCSL's "whom they turned away"; 209 reverses LU 235 almost sign for sign.
13. 305–306: the agent is non-human (*-b-*), the king's tears and entreaty, and the flesh is Enlil's (as 308), against ETCSL's "the prince … treated his body with oil".
14. *kur₂* of a word (284, 291) = `דבר נכרי`, the word of the foe in *kirugu* 3–6.

## Proposals
- `הנה עתה` *a₂-še* · `עד אימתי` *en-na-me-še₃* · `עד מתי` also *en-še₃* · `די!` *ib₂-si* · `רַב לָהּ!` *muš₃-am₃-bi* · `גאה` *dirig* (tears, weariness, the heart) · `קָצַב` *ba* (rations) · `גדע` *kud* · `צָנַן` / `צינן` *sed₄* (never `הצטנן`) · `נתיב נאמן תפס` *us₂ zid dab₅* · `שאל על` *en₃ tar* · `נאחז לב` *šag₄ dab₅* · `השליך צוואר` *gu₂ šub* · `הסיט יד` *šu dag* · `הקים חזה` *gaba zig₃* · `ניער ראש` *saĝ dub₂* · `זעף` *ib₂* · `נהה קול` *ad ša₄* · `אומר הַבָּלַג` *balaĝ di* · `"אוּ־אָה"` *u₅-a*, *u₈-a* · `מנת־היום` *šukur₂-ud* · `מעמד־המלך` *KI.LUGAL.GUB* · `סעודת־המתים` *ki-sig₁₀-ga* · `צח` *šen*, *dadag* · `מרירות עשה` *aĝ₂-gig ak* (for *niĝ₂-gig ak*, 290A–291A, see then) · `פסק` *gul* of tears · `המיה` *za-pa-aĝ₂* · `כבד נאה` *ur₅ sag₉* · `שחט` *šar₂* · `מתחם` *muš₃* · `נציב` *maškim* · `המפרנס` *u₂-a* · `צהלה` *ul* / `מקדם` *ul-ta* · `עם … הלך` *-da- ĝen* "agree" · `שפת האגם` *sug-zag* · `הביא דבר` *inim de₆* · `איש העתירה` *šita* · `קמח־*אֵשָׁה*` *eša* · `בעלי הנפש` *niĝ₂-zi-ĝal₂*, *zi-ĝal₂* · `הַגַּלָּב` *kindagal* · `לַרְסָה` · `נוּנַמְנִיר`.
- Always vocalized: `לִבְנֵי` / `לְבֵנֶיהָ`, `שָׂם`, `אַתְּ` (at the head of a line), `חָלָב`, `מֵי`.

## Key findings
- **The ancient mind.** A ruined city is not dead but displaced: the wind (*lil₂*) has struck it, and the only question is when it will "return to its place"; the same phrase is the refrain (2), the city's own plea (135) and Enlil's deed (164).
- The destroyer is the city's own lord, "an evil wind" (95), and the poem will not say his name for 133 lines. It asks what the house did (74) and gives no answer; no sin is named.
- The house is the mourner: it opens its seals, drops its load, hums the nursemaid's *u₅-a* to children spread like sheaves (66), and lows like a cow (68).
- *Kirugu* 4–5 describe the lament's own work: singers turn an animal groan into words (120), "cool" the heart (131), and the poet dictates to the city what to say: "say to him!" (142–149).
- Undoing mirrors doing, verb by verb: joy / lament brought out of the bricks (92 / 159), eyes turned away / "look at me" (71 / 143), 100 = 164, the scattered *me* (4 / 168).
- **What a good time is** (284–293): first of all, how people speak: "a day when no one shall say a strange word to another". Safe roads, no abuse, the weak not oppressed, the elder teaching the younger.
- **Prayer is touch** (305–308): the king's tears work on Enlil's flesh "like oil, like sweet honey".
- **The Bible.** `עַד מָתַי … לֹא תְרַחֵם` (Zech 1:12) with an answer in both texts; the poet telling the city to plead (Lam 2:19), there without an answer; `שַׁבְתִּי לִירוּשָׁלִַם בְּרַחֲמִים` (Zech 1:16) is that answer, as 197; `רַב` (2 Sam 24:16) beside *muš₃-am₃* and *ib₂-si*; the doves (Isa 60:8) return there, are driven out here.

## Progress
- 2026-12-23: **LNI 179–323** drafted, read three times, verified: the text is complete.
- 2026-12-23: **LNI 1–178** drafted, read three times, verified (translator T1); header and `translation--intro.rtl.md` written.
- 2026-12-23: base secured, skeleton generated, tools and brief ready (the coordinator, Round 12 run 2).

## Review
Reviewer R1 (independent), 2026-12-23. **Pass 0 was blind** for 77–178 and 212–323: all these lines were read from `LNI--source.txt` and saved before any annotated file, this file, the translation or ETCSL's English was opened (the two briefs, with a dozen fixed words of the text, were read first). The other lines were read beside the Hebrew.

**Changed `>` lines per pass:** pass 1 (fidelity) 14; pass 2 (consistency) 6; pass 3 (the Hebrew) 15; 34 different lines of 326. Eight footnotes added (1, 36, 52, 58, 66, 95, 100, 162).

Notable changes:
- 53, 55: `לך קוצב / קוצבות` → `לך קָצַב / קָצְבוּ`: *ma-ra-ba* is ḫamṭu; 71 `קול הם נוהים` → `קול נָהוּ`, likewise.
- 106: `את ימיה כילה` → `ימיה ההם כָּלוּ`; 107: `מרירות עשה` → `מרירות נעשתה`: the agent is *-b-*, so not the lord (ruling 5).
- 110: `לו משיב` → `לו (הבית) משיב`: *-bi* and *-b-* are the house, which answers the singer; the line read as if the singer answered.
- 186: `בקשה שָׂמָה לפניו` → `בקשה שָׂמָה`: "before him" is not in the Sumerian.
- 230: `אוּמָּה` → `בְּאוּמָּה`: the locative was lost.
- 302: `ודבש מילא` → `ודבש מילאו (אותה)`: *-b-*.
- 314: `שנות נסיכותו הרחוקות` → `הארוכות`: *sud* of years is "long", as in 199 and 237.
- 278: `ביד` → `[ביד]`: *[šu]* is wholly restored.
- 64: `את הדבר הטוב כרתו` → `גדעו`: *kud*; "cut off the good" read as a covenant.
- 275: `שמחת לב` → `לב שמח`, as 160; 298: `הטיב` → `עשה נאה`, *sag₉* as in 183.
- 145, 264: `יצטנן`, `הצטנן` → `יִצְנַן`, `צָנַן`.
- 268: `את דבריה הלבנים` ("her words, the bricks") → `את הדברים הַלְּבָנִים שלה`.
- 209 `עמך` → `עִמָּךְ`; 257–258 `עמה` → `עִמָּהּ`; 255A `בדירה` → `בְּדִירָהּ`; 103 `שינה` → `שִׁנָּה`; 68 `עגלה` → `עֶגְלָהּ`.
- Notes: claims the lines do not carry were cut or softened (71, 117, 124, 190, 207, 222, 231); 94 cited 169 for *-b-*, which has *-n-*.

Open points: 91 (*aĝ₂ sikil du₃-a*, perhaps the idiom "abomination"); 100 (the restored verb against its context); 124 (what *-bi* refers to); 141; 155; 161–162 (who stands before whom); 190 ("his" or "her" word); 212 (*tab*); 215 (*e-ne-eš*: "they", or an Emesal spelling of *i₃-ne-eš₂* "now"); 261 (`לעוזר`: who is brought in as a helper); 287 (who sits at whose word); 318 (whose word it is).

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated file(s); merged by Bible verse into `../parallels-index.md`. Do not edit the table by hand.

### Parallels index (LNI)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2 | lil₂-e a-gin₇ ib₂-sag₃ ki-bi me-na gi₄-gi₄ | הַמַּשַּׁב – איך הכה אותה! למקומה – מתי תשוב? | `עַל מֶה עָשָׂה יְהוָה כָּכָה לָאָרֶץ הַזֹּאת וְלַבַּיִת הַזֶּה` (מלכים א ט:ח) | equivalent | גם שם שואלים על בית הרוס "איך" ו"על מה" (כאן 81, 83, 90, 92). |
| 37 | en-še₃ bar bi₂-ib-tab₂ šag₄ nu-ub-ši-ḫuĝ-e | עד מתי החוץ לוהט, הלב לא ינוח אליו? | `עַד מָתַי אַתָּה לֹא תְרַחֵם אֶת יְרוּשָׁלִַם וְאֵת עָרֵי יְהוּדָה` (זכריה א:יב) | equivalent | אותה שאלה על עיר חרבה, ובשני הטקסטים התשובה באה באמצע: האל שב אל העיר והבית נבנה (158, 164, 197). |
| 64 | lu₂-kur₂-ra sag₉ ḫul nu-zu-ne niĝ₂ dug₃ bi₂-ib-ku₅-ru-uš-a-aš i-lu gig im-me | מפני שהנכרים, אשר אינם יודעים נאה ורע, את הדבר הטוב גדעו – נהי מר אומר; | `וּבְנֵיכֶם אֲשֶׁר לֹא יָדְעוּ הַיּוֹם טוֹב וָרָע` (דברים א:לט) | divergence | הביטוי דומה; שם הוא נאמר בילדים שטרם גדלו, וכאן בזרים שאין להם טעם מה יפה ומה לא. בשומרית *sag₉* "נאה", ולא *dug₃* "טוב" שבהמשך השורה. |
| 70 | uru₂ u₃-mu-un-bi saĝ ib₂-ta-an-dub₂-ba-aš | מפני שאדון העיר את ראשו ממנה ניער, | `שָׁרְקוּ וַיָּנִעוּ רֹאשָׁם עַל בַּת יְרוּשָׁלִָם` (איכה ב:טו) | divergence | שם מנענעים ראש העוברים בדרך, הלועגים; כאן אדון העיר עצמו. |
| 74 | a-na ib₂-ak a-na im-ḫa-lam-ma-bi-še₃ | מה עשה, מה איבד, שבגלל זאת | `עַל מֶה עָשָׂה יְהוָה כָּכָה לָאָרֶץ הַזֹּאת וְלַבַּיִת הַזֶּה` (מלכים א ט:ח) | equivalent | שם הנוכרים שואלים ויש להם תשובה (`עַל אֲשֶׁר עָזְבוּ אֶת יְהוָה אֱלֹהֵיהֶם`, מלכים א ט:ט); כאן השאלה נשארת בלי תשובה בכל השיר. |
| 80 | en-še₃ la-ba-ši-gur-ru muš₃-am₃-bi nu-um-me | עד מתי לא ישוב אליה, "רַב לָהּ!" לא יאמר? | `רַב עַתָּה הֶרֶף יָדֶךָ` (שמואל ב כד:טז) | equivalent | קריאה דומה בפי האל, העוצרת את המשחית בעיר; "רב" הוא הבחירה שלנו בעברית ל־*muš₃-am₃*. |
| 82 | tum₁₂{mušen} za-pa-aĝ₂ ĝa₂-ĝa₂-bi ab-ta ib₂-ta-an-dal | יוניה, השָׂמוֹת המיה – מן החלון העיף. | `מִי אֵלֶּה כָּעָב תְּעוּפֶינָה וְכַיּוֹנִים אֶל אֲרֻבֹּתֵיהֶם` (ישעיהו ס:ח) | divergence | שם יונים שבות אל ארובותיהן, תמונת השיבה לעיר; כאן הן מועפות מחלונן, תמונת החורבן. מוטיב משותף. |
| 90 | ta-še eĝer na-aĝ₂-bi i-bi₂-ni-a la-ba-an-barag₂ | על מה את אחרית גורלו לעיניו לא פרש? | `לֹא זָכְרָה אַחֲרִיתָהּ` (איכה א:ט) | divergence | שם העיר היא שלא חשבה על סופה; כאן האדון. |
| 95 | u₃-mu-un-bi im-ḫul-am₃ šu-bi bi₂-in-gi₄-am₃ | אדונה, רוח רעה הוא, את גמולה השיב, | `הָיָה אֲדֹנָי כְּאוֹיֵב` (איכה ב:ה) | equivalent | גם שם האדון, ולא רק האויב, הוא המחריב. |
| 142 | na-aĝ₂-bi-še₃ u₃-mu-un-zu-ur₂ sizkur e-ne dug₄-mu-na-ab | על כן, לאדונך – תפילה, אליו, אמרי לו! | `שִׁפְכִי כַמַּיִם לִבֵּךְ נֹכַח פְּנֵי אֲדֹנָי` (איכה ב:יט) | equivalent | גם שם המקונן פונה אל העיר בלשון נקבה, ומצווה עליה לדבר אל האל שהחריב אותה. באיכה אין אחריה תשובה; כאן באה התשובה מיד (150–153, 157–175). |
| 159 | šeg₁₂-zu a-še-er ib₂-ta-an-e₃-a ib₂-si bi₂-in-dug₄-ga-am₃ | מִלְּבֵנַיִךְ את האנחה הוציא, "די!" אמר, | `רַב עַתָּה הֶרֶף יָדֶךָ` (שמואל ב כד:טז) | equivalent | מלה אחת של האל עוצרת את החורבן. |
| 197 | uru₂-ĝu₁₀ šag₄ kug-ĝu₁₀ mu-e-ši-ḫuĝ za-a-ar ma-ra-an-gur-ra-am₃ | "עירי, ליבי הטהור אלייך נָח" – אלייך שב. | `שַׁבְתִּי לִירוּשָׁלִַם בְּרַחֲמִים בֵּיתִי יִבָּנֶה בָּהּ` (זכריה א:טז) | equivalent | התשובה ל"עד מתי" של זכריה א:יב: גם שם האל שב אל עירו והבית נבנה. |
| 267 | iri du₆-du₆-da ba-ĝar-ra-za ki-bi-še₃ in-ĝar-re-eš-am₃ | את עירך, אשר לתלים שׂוּמָה, במקומה שָׂמוּ; | `וְנִבְנְתָה עִיר עַל תִּלָּהּ` (ירמיהו ל:יח) | equivalent |  |
| 291A | [ud] ⸢iri⸣-ta iri kur₂-še₃ du-u₃ [edin]-na ni₂ nu-teĝ₃-ĝe₂₆-e niĝ₂-gig nu-ak | [יום], שמעיר אל עיר נכריה ילך, שבערבה לא יירא, שתועבה לא יעשה, | `וִישַׁבְתֶּם לָבֶטַח בְּאַרְצְכֶם` (ויקרא כו:ה) | equivalent | מוטיב משותף: בימים הטובים אין פחד בארץ. |
