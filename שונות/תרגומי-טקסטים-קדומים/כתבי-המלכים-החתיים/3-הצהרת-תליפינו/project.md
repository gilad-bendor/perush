# Project: the Proclamation of Telipinu (key TP)

Round 12 run 3 (2026-12-23). Read `../corpus.md`, `../renderings.md`, `../translator-brief--kings.md`.

## Scope and base
- **TP** – the Proclamation of Telipinu, CTH 19: `composite-TP.tsv` from TLHdig 0.3, the lead in each § by the most preserved signs (the list in its head); the Akkadian version KBo 71.215+ in `akk`, and as
  rows of its own in §§14–16 and 36. 241 lines. §§ as the literature numbers them (§28 the succession, §49 blood, §50 sorcery). Lost or too damaged: §§41–43, 45.
- No open critical edition (Hoffmann 1984 is ©); no open modern translation on disk.

## Progress
- 2026-12-23: set up; TP drafted (translator 1), then independently reviewed (reviewer 3; blind first pass): 79 of 241 lines changed. Built; `verify --strict` and `check_bible_quotes.py`: 0 problems.
- Where a row of the translator's Proposals and a reviewer's section differ, the reviewer's holds (`../renderings.md`, "Superseded by").

## Proposals

### Translator 1, TP
Written 2026-12-23 after drafting the whole key (241 entries). `check_bible_quotes.py`: 0. `verify TP --strict`: 1 false positive (25.4, tool point 1). CHD (the free volumes) one headword at a time: *pangariya-*, *palaḫḫ-*.

**The refrain, one set of strings.**
| Hittite | Hebrew | Lines |
|---|---|---|
| *n=apa* DUMU.MEŠ-ŠU ŠEŠ.MEŠ-ŠU LÚ.MEŠ*gaenaššeš* LÚ.MEŠ *ḫaššannaššaš* Ù ÉRIN.MEŠ-ŠU *taruppanteš ešer* | `(ואז) (גם) בניו (שלו), אחיו, מחותניו, אנשי משפחתו ואנשי הצבא שלו היו מאוחדים` | 1.2–4, 5.1–3, 8.1–3; wish `מאוחדים יהיו!` 29.1–3 (there the brothers come first) |
| *kuwatta=aš laḫḫa=ma paizzi* | `ולאן שהלך למערכה,` | 2.1, 5.3; undone in 21.3 `ולאן שהלכו אנשי הצבא למערכה, לא בטוב` |
| LÚ.KÚR-*an utne kuttanit tarḫḫan ḫarta* | `על ארץ האויב בזרוע גָּבַר, והחזיק בה` | 2.2, 5.3–4, 8.3; 29.3–4 `תגבר, ותחזיק בה` |
| *utne ḫarninkišket* | `ואת הארצות היה משמיד` | 3.1, 6.1 |
| *utne arḫa tarranut* | `ואת הארצות *החליש* עד תום` | 3.1, 6.1, 8.4 |
| *n=uš arunaš irḫuš iet* | `ואותן לים גבולות עשה` | 3.2, 6.1–2, 8.4 |
| *mān=aš laḫḫaz=ma EGIR-pa uezzi* | `וכאשר מן המערכה בחזרה היה בא` | 3.2–3, 6.2 |
| DUMU.MEŠ-ŠU *kuišša kuwatta utne paizzi* | `מבניו היה כל אחד אל ארץ כלשהי הולך` | 3.3, 6.2–3 |
| URU.DIDLI.ḪI.A GAL.GAL *tittiyanteš ešer* | `הערים הגדולות היו *נתונות*` | 4.3, 6.4 |

**Other fixed strings.** *ēšḫar šanḫer* `את דמו דרשו` 12.4, 19.2, 20.2; *ēšḫar pangariyattati* `הדם התפשט` 27.1, 27.3; SAG.DU-*az šarnikdu* `בראשו (ממש) יפצה` 31.3, 31.6, 32.1; *idālu lē takkiššanzi* `רע אַל יעשו` 31.5, 31.7, 32.2; *URRAM ŠERAM kuiš ammuk EGIR-anda* LUGAL-*uš kišari* `מחר ומחרתיים, מי שאחריי מלך ייעשה` 29.1, 40.1; *kitpantalaz* `מן הרגע הזה` 27.4, 44.1, 46.5, 48.3;
*azzikkandu akkuškandu* `ויהיו אוכלים, ויהיו שותים!` 23.2 (= HT 6.4); *duddumili* `בשקט` 16.10, 21.5, 25.6, 31.3; *karāp-* `זלל` 7.2 = 33.8 (one Hebrew, so that the two are heard together).

**New renderings.** *maršešš-* `נעשה רמאי` (PC *maršant-* `רמאי`), *maršatar* `מרמה`; *taštašešk-* `*להתלחש*`; *ulešš-* `*נצמד*`; *palaḫḫ-* `*קרא*`; *ḫaḫḫal-* `שיחים`; *weḫ-* `הסתובב`; *išduwa-* `נודע`; *waggariya-* act. `*המריד*`; *parā ḫark-* `הושיט`; *munnai-* `*הסתיר*`; *karša-* `*פשוט*`; *pangariya-* `התפשט`; *ḫantezzi-* `ראשון`, *tān pedaš* `של המקום השני`, *antiyant-* `חתן־בית`, *ēpp-* `תפס`;
*ḫatkišnu-* `לחץ`; *karši* `בגלוי`; *makkešš-* `רב`; *ilaliya-* `חמד`; *ezzan* GIŠ-*ru* `מוץ (או) עץ`; *āra* `מותר`; EGIR-*izzi-* `אחרון`; GISKIM `אות`; *wedant-* `בנוי`; É NA₄KIŠIB `בית החותם`; *imiul-* `*מספוא*`; *maknu-* `הרבה`; A.GÀR `חלקת שדה`; *ilaššar* `תוספת`; *gipeššar* `אמה`; *šiyešk-* `חתם`; *tepšanu-* `*דלדל*`; *galankant-* `מפויס`; *šarra-*, *šarratar* `חילק`, `חלוקה` / `חלק`; *šiuniyaḫḫ-* `*נפגע בידי אֵל*`; *šamen-* `הפסיד` (HL1 164); *išḫaš ēšḫanaš* `אדון הדם`; *šalašḫa-* transliterated `שַׁלַשְׁחָה`.

**Pre-set rows changed.** None. Escapes: 30.3 `[היתר שער: לפנים]`, 35.1 `[סטייה מן הנוסחה: …]` (F16).

**Tool points.** (1) 25.4 `VOCALIZE … קֶלָּה`: the myths' row `\{m\}k[ie]ll` (`קֶלָּה`) also fires on {M}*Killaš*; `_heb_has` allows a mater lectionis and so finds `קלה` in `קִילָּה`, while `_find_word` does not and returns an empty word. No escape reaches this check. The line is right as it stands. (2) The gate of `לפנים` does not know *ka-ru-ú-wa* (*karū* + *-wa*, 30.3). (3) F16 fires on *paḫḫašnuwanteš* said of cities (35.1): limit it to a line with *ēšten*. (4) Trap proposed: `גבר` with *tarḫ-* (`גָּבַר`; else "man").

**Cruxes.** 3.1 *tarranu-* (the lexicon of TLHdig: "make strong"; the Akkadian "enlarged"); 7.1 "servants of the princes" or "servants, the princes"; 11.1 *palḫer*; 14.1 who drives whom out; 23.3 "and I shall do them evil": no negation and no question mark in the source, read as a question; 26.3–26.4 the *panku-* and the hidden eyes; 28.1 *ḫantezziyaš* nominative or genitive (the son's rank or the mother's); 29.5 *ḫatkišnu-*; 31.1–2 "looks to the king's head", "his word goes"; 32.5 the lost object; 34.3 who takes whom; 35.3 "turn it ten, twenty times"; 38.8 *imiul-*; 39.4 the ells; 40 who advises the king not to seal; 47.1, 48.2 A-A-I PA-AB-BÍ; 48.1 *karpi-*; 48.3 *šiuniyaḫḫ-*; 49.3 "to the king – nothing" (no share, or no say).

### The Hittite and the Akkadian versions: differences (TP)
The Akkadian (KBo 71.215+) is in scraps; where it is only broken words nothing is listed.
| Line | Hittite | Akkadian | What it changes |
|---|---|---|---|
| 1.4–2.1 | "the land was small" | "the lands were small" (*ṣeḫrū ibbašû*) | Number |
| 2.2 | "the enemy's land he held overcome by (his) arm" | "in whatever land of his enemy he set his face to the campaign, the land of the enemies he kept defeating(?)" | "Set his face"; the word after "with" (*ištu*) is broken: the arm may have stood there |
| 3.1 | *arḫa tarranut* "made powerless(?)" | *urappiš* "he enlarged" | The lands are weakened, or the realm widened |
| 3.2 | "made them borders of the sea" | "made the lands to the border of the sea" | The same, clearer |
| 3.3 | "each of his sons went to some land" | "[…] were trusting(?), and the king's sons, who to which land, goes" | A clause more |
| 4.1–4.2 | seven towns | four preserved: Ḫupišna, Landa, Zallara, Lušna | The order differs; the rest may be lost |
| 13.1–13.4 | the gods call the Hurrians, "foxes of the bushes" | "[…] of Muršili […] men of Ḫurri, donkeys […] they incited(?) (*uštaḫizzū*) against them […] they arrived(?) (*issanqūnim*, *sanāqu*); the land of Ḫatti […] and in the midst of the land they roamed […] defeat" | More of the raid; no foxes preserved |
| 14.1 | – | "the men of Ḫurri from my land they drove out" | Only Akkadian |
| 15.1–15.2 | […] Šukziya; "began to die" | "Ḫarapšili with her sons in Šugaziya"; "Ḫarapšili the queen fell ill" | Names the queen; illness ↔ dying |
| 15.3–16.8 | almost lost | Ilaliuma, the palace attendant; the plot; "let (her) die!", they seized (her) with (her) sons | The whole scene |
| 16.11 | "'let the queen of Šukziya die!', and they killed her" | "let (her) die!, they seized (her) with (her) sons" | Seizure and sons |
| 17.1–17.2 | "sought after the queen and her sons: who killed [them]?" | "when Ḫantili … the queen of Šukziya and her sons … he inquired: who killed them?" | The same: Hittite *-war-aš-kan* has "them" too |
| 17.3–17.4 | the chief of the palace attendants brought a message; the family […] to Tagarama | a "son of the house" brought word out to the gate; "of Ilaliuma, his family they seized"; to Tagalaḫa | Whose family; the town's name |
| 18.1–18.2 | "grew old and began to become a god" | "grew old, went to his fate" (*ana šīmtišu illik*) | The idiom of a king's death |
| 18.2 | (lost) | Pišeni, son of Ḫantili, with [his] sons | Supplies the name |
| 35.3 | "life […]" | "the life of the land" | Supports the restoration of 35.2 |
| 39.1 | "I multiplied the grain" | "the king in the cities […]" | Person |
| 46.1–46.3 | "they do … a *ḫāli*-bread they do not … beer, wine" | "others do; big bread they do not make; honey-beer they do not make" | Supplies the negations |
| 46.6 | "a knife behind, at his neck" | "knives behind the neck" | Confirms GÌR = GÍR |
| 48.3 | "therefore they were struck by a god(?)" (*šiuniyaḫḫati*) | "[…] from the god it was heavy(?)" (*ištu ili ikbit*) | Perhaps the same; no verb of speaking |
| 48.4–48.6 | "if the fathers live and someone calls for division" | "[if] father (and) mother live, and 'divide!' … [he who] says 'divide!' … his share shall pass from him" | Fathers ↔ father and mother; direct speech |
| 49.2–49.3 | "'let him die!' – let him die; … to the king – nothing" | "'let him die!' – and let him die"; *ana šarri lā mimma* | The same |
| 50.2–50.3 | "whoever knows sorcery within the family, seize him" | "[who] knows sorcery (*kaššāpūtam*) …; you, of whose family …, shall bring him; let him die!" | A death sentence only in Akkadian |

### Reviewer 3, TP
2026-12-23. Blind reading of all 241 lines on disk before ours was opened (leaks: `data`'s "similar" lines and H9 showed the Hebrew of 1.3, 5.1, 5.2, 19.2). Changed `>` lines: fidelity 48, consistency 2, Hebrew 38; 79 different lines of 241.
- **Changed strings** (they replace translator 1's above): *tittiyant-* `*מוצבות*` (4.3, 6.4; as HL1); SAG.DU-*az-pat* `בראשו בלבד יפצה` (31.6, 32.1) and *ḫantezziyaš-pat* `ראשון בלבד` (28.1): -*pat* "only"; the refrain `וכאשר בחזרה מן המערכה היה בא, מבניו היה כל אחד הולך אל ארץ כלשהי`; *lē kuiški* `אף אחד אַל`; *arḫa parkunummi* `עד תום אטהר` (as HT 10.2); *utniyant-* `תושבי הארץ` (11.2); EGIR-*an šakk-* `זכר` (33.3, CHD); *nai-* `הפנה` (35.3); *karši-* (persons) `של אמת` (26.4–5, CHD "real"); A-A-I PA-AB-BÍ `*חלילה*` (47.1, 48.2, CHD); *mān* in a law `אם`.
- **Tags corrected:** 17.1 "and" is restored in the Akkadian too; 17.2 "them" stands in the Hittite (-*aš*).
- **Footnotes** (12): new at 3.1 (*tarranu-*) and 23.3 (no negation, no question mark); dropped at 12.2 and 39.5.
- **Open:** 3.1 *tarranu-* (both witnesses on disk speak against `*החליש*`); 14.1; 23.3; 26.4 the eyes; 31.1–2; 34.3; 35.3; 37.16 "of the mountain"; 47.1; 48.3 ("went crazy(?)", CHD); 49.3.

## Part TP: parallels index (the Proclamation of Telipinu, CTH 19)

Generated by `../build_parallels_index.py` from the הקבלה bullets of `annotated-TP.rtl.md` (one row per tagged segment; the full discussion is in the entry).

### Parallels index
| Line | Original | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1.4 | `⸢Ù⸣ ÉRIN{MEŠ}-ŠU ta-ru-up-pa-an-⸢te⸣-eš e-še-e[r]` | ואנשי הצבא שלו היו מאוחדים. | תהלים קלג:א | [equivalent] | ↔ `הִנֵּה מַה טּוֹב וּמַה נָּעִים שֶׁבֶת אַחִים גַּם יָחַד` (תהלים קלג:א) – אחדות האחים כמקור של טובה. שם היא תהילה; כאן היא הסבר לכוחה של מדינה, והיא באה לפני כל ניצחון. |
| 3.2 | `nu-uš a-ru-na-aš ir-ḫu-uš i-e-et ma-a-na-aš la-aḫ-ḫa-az-ma EGIR-⸢pa⸣` | ואותן לים גבולות עשה. וכאשר בחזרה מן המערכה | תהלים עב:ח | [equivalent] | ↔ `וְיֵרְדְּ מִיָּם עַד יָם` (תהלים עב:ח) – הים כגבולה של מלכות. שם זו ברכה למלך; כאן זו עובדה, שסופר מונה על שלושה מלכים. |
| 7.1 | `ma-a-an ap-pé-ez-zi-ia-an-ma ⸢ARAD⸣{MEŠ} DUMU{MEŠ} LUGAL mar-še-eš-še-er nu É{MEŠ}-ŠU-NU` | וכאשר לאחר מכן עבדי בני המלך נעשו רמאים, את בתיהם | מלכים א טז:ט | [equivalent] | ↔ `וַיִּקְשֹׁר עָלָיו עַבְדּוֹ זִמְרִי` (מלכים א טז:ט) – עבד של בית המלך קם על אדונו. שם זהו מעשה של איש אחד; כאן קמה שכבה שלמה. |
| 10.1 | `{M}ḫa-an-ti-l[i-iš-š]a {LÚ}SAGI.A-aš ⸢e⸣-eš-ta nu-za {F}ḫa-r[a-ap]-še-li!-in` | וחַנְטִילִי מַשְׁקֶה היה; והוא את חַרַפְּשֶׁלִי, | מלכים א טז:ט | [equivalent] | ↔ `וְהוּא בְתִרְצָה שֹׁתֶה שִׁכּוֹר` (מלכים א טז:ט) – מלך נרצח בידי עבדו כשהוא שותה. כאן הרוצח עצמו הוא איש היין, והלוח אינו אומר איך נעשה הדבר. |
| 11.1 | `[nu {M}ḫa-an]-ti-li-iš na-aḫ-ša-ri-ia-ta-ti [ ÉR]IN{MEŠ}-an pa-a[l]-ḫe-er` | וחנטילי נעשה ירא. […] את אנשי הצבא *קראו*; | בראשית ד:יד | [equivalent] | ↔ `וְהָיָה כָל מֹצְאִי יַהַרְגֵנִי` (בראשית ד:יד) – הרוצח שאחרי מעשהו חי בפחד. |
| 12.1 | `[ {M}ḫ]a-an-ti-li-iš-ša {URU}ta-ga-ra-ma a-a[r-aš nu me-mi-iš-ke]-⸢u⸣-wa-an` | […] וחנטילי הגיע אל תַּגַרַמָה, [והחל לומר]: | בראשית י:ג | [cognate] | שם העיר תגרמה הוא כנראה השם שבמקרא ↔ `וּבְנֵי גֹּמֶר אַשְׁכְּנַז וְרִיפַת וְתֹגַרְמָה` (בראשית י:ג). |
| 12.2 | `[ k]i-i-wa i-ia-nu-un ku-it nu-wa {M}zi-dan-t[a-aš {LÚ}ga-e-na-aš-m]a-aš(?)` | "[…] מה (הוא) זה שעשיתי? זידנטה, [מחותני], […] | בראשית ג:יג | [equivalent] | ↔ `מַה זֹּאת עָשִׂית` (בראשית ג:יג) – אותה שאלה, אבל שם שואל אותה האלוהים, וכאן שואל אותה הרוצח את עצמו, ובמשפט הבא נזכר זידנטה. |
| 12.4 | `[ ] e-eš-ḫar DINGIR{MEŠ}-iš ša-an-ḫ[e-er]` | […] את הדם הָאֵלִים דרשו. | בראשית מב:כב | [equivalent] | ↔ `וְגַם דָּמוֹ הִנֵּה נִדְרָשׁ` (בראשית מב:כב) – אותו צירוף: דם שנדרש מן המשפחה שעשתה אותו. שם הדורש אינו נאמר; כאן הם האלים, והפועל חוזר בכל דור (19.2, 20.2). |
| 13.1 | `[ DI]NGIR{M[EŠ} ḫ]ur-lu-uš KA₅.A{ḪI.A}-uš ḫ[a-aḫ-ḫal-la-aš ú]-⸢e⸣-ri-er` | […] הָאֵלִים את הַחוּרִּים, שועלי [השיחים], קראו. | שיר השירים ב:טו | [equivalent] | ↔ `אֶחֱזוּ לָנוּ שֻׁעָלִים שֻׁעָלִים קְטַנִּים מְחַבְּלִים כְּרָמִים` (שיר השירים ב:טו) – השועל כמי שבא מן הסבך ומשחית. |
| 17.2 | `EGIR-an ša-an-aḫ-ta ku-iš-wa-ra-aš-kán k[u-en-ta]` | דרש: "מי הרג אותם?" | שופטים ו:כט | [equivalent] | ↔ `מִי עָשָׂה הַדָּבָר הַזֶּה וַיִּדְרְשׁוּ וַיְבַקְשׁוּ` (שופטים ו:כט) – אותה חקירה, ואותו פועל. בחתי *šanḫ-* משמש גם לאלים הדורשים את הדם (12.4). |
| 19.3 | `DINGIR{MEŠ} {LÚ}KÚR{MEŠ}-ŠU i-e-er nu-kán {M}zi-dan-ta-⸢an ad-da-aš-ša-an⸣ ku-e[n-ta]` | הָאֵלִים לאויבו עשו; ואת זידנטה, אביו, הרג. | שמואל ב יב:יא | [equivalent] | ↔ `הִנְנִי מֵקִים עָלֶיךָ רָעָה מִבֵּיתֶךָ` (שמואל ב יב:יא) – גם שם העונש על דם בא מתוך הבית, ביד בן. שם נביא מודיע אותו מראש; כאן הסיפור עצמו מגלה מי עשה את הבן לאויב. |
| 20.3 | `GEŠTIN{ḪI.A}-uš GU₄{ḪI.A}-uš UDU{ḪI.A}-uš Ú-U[L ] ki-iš-ša-ri [ ]` | היין, השוורים, הצאן לא […] ביד […]. | שמואל ב כא:א | [equivalent] | ↔ `אֶל שָׁאוּל וְאֶל בֵּית הַדָּמִים` (שמואל ב כא:א) – שלוש שנות רעב בגלל דם שעשה מלך קודם. גם כאן הדם שלא נענש פוגע ביבול של המלך הבא. |
| 22.4 | `ma-a-nu-⸢uš⸣-kán {M}ḫu-uz-zi-ia-aš ku-en-ta nu ut-tar iš-du-wa-a-ti` | חוּזִּיָּה היה הורג אותם, אבל הדבר נודע, | שמות ב:יד | [equivalent] | ↔ `אָכֵן נוֹדַע הַדָּבָר` (שמות ב:יד) – אותו משפט: הריגה שבסתר מתגלה, ומשנה את מהלך הדברים. |
| 23.2 | `nu-wa-[z]a az-zi-ik-kán-du ak-ku-uš-kán-du i-da-a-lu-ma-aš-ma-aš-kán le-e ku-[iš-ki]` | ויהיו אוכלים, ויהיו שותים! ורע להם אף אחד אַל | מלכים א ב:ט | [divergence] | ↔ `וְעַתָּה אַל תְּנַקֵּהוּ` (מלכים א ב:ט) – מלך חדש ויריביו שבבית: שם הצוואה דורשת את מותם, וכאן המלך נותן להם בתים ואוכל. |
| 24.1 | `ma-a-[a]n-ša-an {M}te-li-pí-nu-uš I-NA {GIŠ}GU.ZA A-BI-IA e-eš-ḫa-at` | כאשר אני, תֶּלִיפִּינוּ, ישבתי על כיסא אבי, | מלכים א ב:יב | [equivalent] | ↔ `וּשְׁלֹמֹה יָשַׁב עַל כִּסֵּא דָּוִד אָבִיו` (מלכים א ב:יב) – אותה לשון לתחילת מלוכה. |
| 26.1 | `[LUGA]L-uš Ú-⸢UL⸣ š[a-ga₅-a]ḫ-[ḫu]-u-u[n nu-kán] {⸢M⸣}[ḫu]-u[z-z]i-i[a-a]n Ù ⸢ŠEŠ⸣{MEŠ}-ŠU an-d[a` | (אני), המלך, לא ידעתי. ואת חוּזִּיָּה ואת אחיו […]. | מלכים א ב:לב | [equivalent] | ↔ `וְאָבִי דָוִד לֹא יָדָע` (מלכים א ב:לב) – אותה טענה: הדם נעשה בבית המלך, והמלך לא ידע. |
| 26.5 | `{[LÚ.M]EŠ}APIN.LÁ i-ia-nu-un {GIŠ}TUKUL{ḪI.A}-uš-šu-⸢uš⸣-ta ZAG.UDU-za da-aḫ-ḫu-un nu-uš-ma-aš x x[ x ] pé-eḫ-ḫu-un` | לחורשים *של אמת*. את כלי נשקם מן הכתף לקחתי, ולהם […] נתתי. | ישעיהו ב:ד | [equivalent] | ↔ `וְכִתְּתוּ חַרְבוֹתָם לְאִתִּים` (ישעיהו ב:ד) – המעבר מנשק למחרשה. שם זהו חזון לכל הגויים; כאן זה גזר דין של מלך, במקום מוות. |
| 27.2 | `MUNUS.LUGAL BA.ÚŠ EGIR-pa-ma ú-et {M}am-mu-na-aš DUMU.LUGAL BA.ÚŠ! nu ši-ú-na-an an-tu-uḫ-ši-iš-ša` | המלכה, מתה; ואחר כך בא אַמּוּנָה, בן המלך, (ו)מת. ואנשי הָאֵלִים | שמואל א ב:כז | [equivalent] | ↔ `וַיָּבֹא אִישׁ אֱלֹהִים אֶל עֵלִי` (שמואל א ב:כז) – "איש האלים" כמי שמודיע לבית גדול על המוות שבתוכו. |
| 28.1 | `LUGAL-uš-ša-an ḫa-an-te-ez-zi-ia-aš-pát DUMU.LUGAL DUMU-RU ki-ik-ki-i[š]-ta-ru ták-ku DUMU!.L[UGAL]` | מלך – בן מלך ראשון בלבד, בן, ייעשה! אם בן מלך | דברים יז:טו | [divergence] | ↔ `שׂוֹם תָּשִׂים עָלֶיךָ מֶלֶךְ אֲשֶׁר יִבְחַר יְהוָה אֱלֹהֶיךָ בּוֹ` (דברים יז:טו) – שני חוקים על מי ימלוך. במקרא קובע האל, והתנאי הוא "מקרב אחיך"; כאן קובע הסדר במשפחה, ושום אל אינו נזכר. |
| 28.4 | `nu-uš-ši-iš-ša-an {LÚ}an-ti-ia-an-ta-an ap-pa-a-an-du nu LUGAL-uš a-pa-a-aš ki-š[a-ru]` | לה יתפסו חתן־בית, והוא מלך ייעשה! | דברי הימים א ב:לה | [equivalent] | ↔ `וַיִּתֵּן שֵׁשָׁן אֶת בִּתּוֹ לְיַרְחָע עַבְדּוֹ לְאִשָּׁה` (דברי הימים א ב:לה) – כשאין בנים, הבית נמשך דרך הבת ואישה. שם במשפחה, וכאן במלוכה. |
| 29.3 | `ta-ru-u[p]-pa-an-te-eš a-ša-an-du nu-za ú-wa-ši {LÚ}KÚR-an ut-né-e ku-ut-ta-ni-i[t]` | מאוחדים יהיו! ואתה תבוא, ועל ארץ האויב בזרוע | דברים יז:כ | [equivalent] | ↔ `לְבִלְתִּי רוּם לְבָבוֹ מֵאֶחָיו` (דברים יז:כ) – גם שם חוק המלך מסתיים ביחס לאחיו, ובשכר: ימים על הממלכה. כאן השכר הוא ארץ האויב. |
| 30.1 | `nam-ma ku-i-ša LUGAL-uš ki-ša-ri nu ŠEŠ-aš NIN-aš i-da-a-lu ša-an-aḫ-zi` | ועוד, מי שמלך ייעשה, וידרוש רעת אח (או) אחות – | משלי יא:כז | [equivalent] | ↔ `וְדֹרֵשׁ רָעָה תְבוֹאֶנּוּ` (משלי יא:כז) – אותו צירוף, "דרש רעה". ההצהרה מפרטת איך היא תבוא: האספה, והראש. |
| 30.3 | `tup-pí-az a-ú ka-ru-ú-wa e-eš-ḫar {URU}ḫa-at-tu-ši ma-ak-ke-eš-ta` | מן הלוח ראה: לפנים רַב הדם בחַתּוּשָׁה, | דברים יז:יט | [equivalent] | ↔ `וְהָיְתָה עִמּוֹ וְקָרָא בוֹ כָּל יְמֵי חַיָּיו` (דברים יז:יט) – מלך שיש לפניו כתב, והוא מוגבל בו. כאן אחרים מראים לו את הלוח, כשהוא כבר עומד לחטוא. |
| 30.4 | `nu-wa-ra-⸢ta⸣-pa DINGIR{MEŠ}-iš šal-la-i ḫa-aš-ša-an-na-*i* da-a-er` | ואותו הָאֵלִים על המשפחה הגדולה שָׂמוּ!" | שופטים ט:כד | [equivalent] | ↔ `וְדָמָם לָשׂוּם עַל אֲבִימֶלֶךְ אֲחִיהֶם` (שופטים ט:כד) – אותו ניב ממש, "לשים את הדם על" הבית שעשה אותו, אחרי רצח של אחים בידי מי שנעשה מלך. |
| 31.3 | `nu SAG.⸢DU⸣-na-az šar-ni-ik-du du-ud-du-mi-li-ma {M}zu-ru-wa-aš` | בראשו יפצה! ובשקט, כמו זוּרוּ, | מלכים א ב:לב | [equivalent] | ↔ `וְהֵשִׁיב יְהוָה אֶת דָּמוֹ עַל רֹאשׁוֹ` (מלכים א ב:לב) – הראש כמקום שהדם חוזר אליו. החתי אומר "יפצה" (*šarnink-*), הפועל של תשלום על שור או שדה: הראש הוא המחיר. |
| 31.5 | `É-ri-iš-ši-iš-ši A-NA DAM-ŠU DUMU{MEŠ}-ŠU i-da-a-lu le-e ták-ki-iš-ša-an-zi` | לביתו, לאשתו, לבניו רע אַל יעשו! | דברים כד:טז | [equivalent] | ↔ `לֹא יוּמְתוּ אָבוֹת עַל בָּנִים וּבָנִים לֹא יוּמְתוּ עַל אָבוֹת` (דברים כד:טז) – אותו עיקרון. במלכים ב יד:ו הוא מיושם במעשה דומה: מלך הורג את רוצחי אביו, ואת בניהם אינו ממית. |
| 32.3 | `iz-za-an GIŠ-ru Ú-UL a-a-ra ki-i-ma i-da-a-la-u-wa ud-da-a-ar ku-i-e-eš e-eš-[š]a-an-zi` | מוץ (או) עץ – לא מותר! ואלה שעושים את הדברים הרעים האלה, | בראשית יד:כג | [equivalent] | ↔ `אִם מִחוּט וְעַד שְׂרוֹךְ נַעַל` (בראשית יד:כג) – צמד של דברים חסרי ערך, כדי לומר "כלום ממש", כשמדובר ברכוש של אחרים. |
| 32.5 | `DUM]U.⸢LUGAL⸣ da-an-na i-〈〈da〉〉-la-li-ia-an-zi nu ki-iš-ša-an [da]-ra-an-z[i]` | [את בתי] בן מלך הם חומדים לקחת, וכך אומרים: | מיכה ב:ב | [equivalent] | ↔ `וְחָמְדוּ שָׂדוֹת וְגָזָלוּ וּבָתִּים וְנָשָׂאוּ` (מיכה ב:ב) – אותה שרשרת: חמדה, ואחריה רעה לאדון הבית. שם אומר זאת נביא על התקיפים; כאן מלך על ראשי ההיכל שלו. |
| 32.6 | `⸢a-ši⸣-ma-an-wa URU-aš am-me-el ki-ša-ri nu-uš-ša-an A-NA EN URU-LIM i-da-a-lu` | "לוּ העיר ההיא שלי תיעשה!" והוא לאדון העיר רע | מלכים א כא:ב | [equivalent] | ↔ `תְּנָה לִּי אֶת כַּרְמְךָ` (מלכים א כא:ב) – החמדה שמתחילה במשפט אחד ונגמרת בדם. שם החומד הוא המלך; כאן המלך מזהיר ממנה. |
| 33.4 | `{M}ta-ḫur-wa-i-li-iš {M}ta-ru-uḫ-šu-uš-ša I-NA PA-NI-KU-NU GISKIM-iš e-eš-⸢du⸣` | תַּחוּרְוַאִילִי ותַרוּחְשׁוּ לפניכם אות יהיו! | במדבר יז:ג | [equivalent] | ↔ `וְיִהְיוּ לְאוֹת לִבְנֵי יִשְׂרָאֵל` (במדבר יז:ג) – חוטאים שנשאר מהם סימן, כדי שיראו אחרים. שם הם מתו, והסימן הוא כליהם; כאן הם חיים, חורשים, והם עצמם האות. |
| 37.3 | `UR]U{DIDLI.ḪI.A} ŠA É{MEŠ} {NA₄}KIŠI[B` | […] הערים של בתי החותם: | מלכים א ט:יט | [equivalent] | ↔ `וְאֵת כָּל עָרֵי הַמִּסְכְּנוֹת אֲשֶׁר הָיוּ לִשְׁלֹמֹה` (מלכים א ט:יט) – גם שם מלך מונה ערים לפי מחסניו. "בית החותם" הוא מחסן שחותם המלך עליו. |
| 39.5 | `⸢ḫa⸣-mi-in-ki-iš-ke-*er* na-aš-ta ut-ne-e e-eš-ḫar ak-ku-uš-ker` | היו כורכים; ואת דם הארץ היו שותים. | מיכה ג:ג | [equivalent] | ↔ `וַאֲשֶׁר אָכְלוּ שְׁאֵר עַמִּי` (מיכה ג:ג) – עושק של נושאי משרה כאכילת גוף העם. שם בשר ועור; כאן דם, המלה החוזרת לאורך ההצהרה. |
| 48.6 | `[n]a-aš-ta É-er-za pa-ra-a pé-eš-ši-ia-an-du na-aš-⸢kán⸣ šar-ra-na-za-pát ša-me-en-du` | ישליכו (אותו) מן הבית החוצה, והוא מן החלק ממש יפסיד! | משלי כ:כא | [equivalent] | ↔ `נַחֲלָה מְבֹחֶלֶת (מְבֹהֶלֶת) בָּרִאשׁוֹנָה וְאַחֲרִיתָהּ לֹא תְבֹרָךְ` (משלי כ:כא) – מי שממהר אל חלקו בבית אביו, מאבד אותו. שם משל, כאן חוק. |
| 49.2 | `iš-ḫa-a-aš te-ez-zi ták-ku te-ez-zi a-ku-wa-ra-aš na-aš a-ku ták-ku te-ez-zi-ma` | יאמר: אם יאמר: "ימות!" – ימות; ואם יאמר: | במדבר לה:לא | [divergence] | ↔ `וְלֹא תִקְחוּ כֹפֶר לְנֶפֶשׁ רֹצֵחַ` (במדבר לה:לא) – שם אסור לקבל תשלום על נפש, וגם מי שהדם שלו אינו רשאי להסכים לו; כאן ההכרעה כולה שלו. |
| 49.3 | `šar-ni-ik-du-wa nu šar-ni-ik-du LUGAL-i-ma-pa le-e ku-it-ki` | "יפצה!" – יפצה. ולמלך – אַל (יהיה) שום דבר! | שמואל ב כא:ד | [equivalent] | ↔ `אֵין לָיּ (לָנוּ) כֶּסֶף וְזָהָב עִם שָׁאוּל וְעִם בֵּיתוֹ` (שמואל ב כא:ד) – גם שם שואל המלך את מי שהדם שלהם מה ייעשה, והם המכריעים; אלא שהם דוחים את התשלום. |
| 50.2 | `ku-iš-za ḫa-aš-ša-an-na-an iš-tar-na ⸢al⸣-wa-an-za-tar ša-ak-ki šu-me-e-ša!-an` | מי שבתוך המשפחה כשפים יודע – אתם אותו | דברים יח:י | [equivalent] | ↔ `לֹא יִמָּצֵא בְךָ` … `וּמְכַשֵּׁף` (דברים יח:י) – גם שם האיסור הוא על מי שנמצא "בך", בתוך הקהילה. |
