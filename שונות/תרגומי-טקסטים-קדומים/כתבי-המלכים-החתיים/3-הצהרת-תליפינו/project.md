# Project: the Proclamation of Telipinu (key TP)

Round 12 run 3 (2026-12-23). Read `../corpus.md`, `../renderings.md`, `../translator-brief--kings.md`.

## Scope and base
- **TP** – the Proclamation of Telipinu, CTH 19: `composite-TP.tsv` from TLHdig 0.3, the lead in each § by the most preserved signs (the list in its head); the Akkadian version KBo 71.215+ in `akk`, and as
  rows of its own in §§14–16 and 36. 241 lines. §§ as the literature numbers them (§28 the succession, §49 blood, §50 sorcery). Lost or too damaged: §§41–43, 45.
- No open critical edition (Hoffmann 1984 is ©); no open modern translation on disk.

## Progress
Set up 2026-12-23. (The coordinator records each part and review here.)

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
