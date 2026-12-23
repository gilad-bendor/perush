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
| *X er₂ a-še-er ma-ra-ba* | 53 / 55 | `X דמעות ואנחה לך קוצב(ות),` |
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
| *bal-zu in-su₃-ud-dam*; *bal-bi in-su₃-ud-da-am₃* | 199 = 200; 237 | `תקופתך תאריך`; `תקופתה ארוכה` |
| *(na-aĝ₂)-še₃ bi₂-ib-tar-re* / *nam-še₃ … tar-ra* | 194, 281 / 25 | `לגורל גוזר` / `לגורל נגזר` |
| *arḫuš (šag₄-ne-ša₄) … tuku* | 133, 150, 158, 184, 265 | `רחמים (ותחינה) על… היו / יהיו לו` |
| *a₂-bi … tag … en₃-bi nu-tar-ra-am₃* | 112, 115 | `בזרועו לא נגע, עליו לא שאל.` |
| *šu-bi … gi₄* | 95, 153 | `את ידה / ידו השיב` |
| *šu ḫul dug₄*; *šu pe-el-la dug₄*; *šu la₂*; *šu suḫ₃-a dug₄* | 57, 167, 263, 299; 13; 169; 15 | `יד רעה שלח ב־`; `יד טמאה נשלחה ב־`; `יד מתח על`; `נבוך` |
| *mu-ni-in-kur₉* "turn into" | 99, 102, 160, 191, 193, 202, 261 | `הכניס (אל)` |
| the infinitive lists *ud … e-ne im-mi-in-…-a* | 248–261 | `יום של` + infinitive, then the finite verb: `יום … – הוא …`; the infinitives as `לְ` + infinitive |
| the infinitive lists *ud … nu-di / -e* | 284–293 | `יום אשר בו …`, participle; negated `לא` + future (`לא יאמר`) |
| rubrics | 50, 76, 113 …; 52, 78 … | `קירוגו ראשון.` …; `הגישגיגל שלו.` |

### Rulings
1. **Line-final *-am₃* / *-a-am₃*** on a finite verb (95–112, 119–133, 157–175 and later): the plain Hebrew past (or participle for *marû*), no `הוא`, no `אכן`; explained once, at 95. *-dam* = what is about to be done.
2. ***ba-ra-*:** ablative "out of" before verbs of motion (28 *šub*, 29 *sag₂ dug₄*, 77 and 111 *e₃*, 114 *dal*), all with an agent *-n-*, so transitive: the lord did it. Before *pad₃* and *zu* (18, 21): the emphatic negation, `בַּל`.
3. **Who struck** (2 = 6 = 11): the wind (*lil₂-e*, the ergative, resumed by *-b-*). In 104 the agent is *-n-*, the lord, and *lil₂-e* is the goal: `למשב הכה אותו`.
4. **Who scattered:** 4 stays a question; 28–29 an unnamed "he" (*-n-*, *e-ne*), named `אדונה` at 70 and Enlil only at 134. ETCSL's added "Enlil" is refused.
5. ***-b-* as agent** (in *ḫamṭu*) is the people (17, 35, 39, 73), or the enemy (94, 107, 129, 167), never the lord (*-n-*): so 94 is the stranger's deed, not the lord's.
6. **Second person** (*-ra-*, *-ri-*, *-e-ši-*): the addressee is the city, feminine, in *kirugu* 2 (53, 55), 5 and 6.
7. ***kirugu* 4 is spoken by the city** (first person, feminine); *-ĝu₁₀* in 120–131 is "my groan, my heart …", not ETCSL's "my people".
8. *ni₂ sun₅-sun₅* (60) = "humble oneself" (as 286, 290A), against the lemma "to enter".

## Proposals
- `הנה עתה` *a₂-še* · `עד אימתי` *en-na-me-še₃* · `עד מתי` also *en-še₃* · `די!` *ib₂-si* · `רַב לָהּ!` *muš₃-am₃-bi* · `גאה` *dirig* (tears, weariness, the heart) · `קצב` *ba* (rations) · `נתיב נאמן תפס` *us₂ zid dab₅* · `שאל על` *en₃ tar* · `נאחז לב` *šag₄ dab₅* · `השליך צוואר` *gu₂ šub* · `הסיט יד` *šu dag* · `הקים חזה` *gaba zig₃* · `ניער ראש` *saĝ dub₂* · `זעף` *ib₂* · `נהה קול` *ad ša₄* · `אומר הַבָּלַג` *balaĝ di* · `"אוּ־אָה"` *u₅-a*, *u₈-a* · `מנת־היום` *šukur₂-ud* · `מעמד־המלך` *KI.LUGAL.GUB* · `סעודת־המתים` *ki-sig₁₀-ga* · `צח` *šen*, *dadag* · `מרירות עשה` *aĝ₂-gig ak* (for *niĝ₂-gig ak*, 290A–291A, see then) · `פסק` *gul* of tears · `המיה` *za-pa-aĝ₂* · `כבד נאה` *ur₅ sag₉* · `שחט` *šar₂* · `מתחם` *muš₃* · `נציב` *maškim* · `המפרנס` *u₂-a* · `צהלה` *ul*.
- Always vocalized: `לִבְנֵי` / `לְבֵנֶיהָ`, `שָׂם`, `אַתְּ` (at the head of a line), `חָלָב`, `מֵי`.

## Key findings
- **The ancient mind.** A ruined city is not dead but displaced: the wind (*lil₂*) has struck it, and the only question is when it will "return to its place"; the same phrase is the refrain (2), the city's own plea (135) and Enlil's deed (164).
- The destroyer is the city's own lord, "an evil wind" (95), and the poem will not say his name for 133 lines. It asks what the house did (74) and gives no answer; no sin is named.
- The house is the mourner: it opens its seals, drops its load, hums the nursemaid's *u₅-a* to children spread like sheaves (66), and lows like a cow (68).
- *Kirugu* 4–5 describe the lament's own work: singers turn an animal groan into words (120), "cool" the heart (131), and the poet dictates to the city what to say: "say to him!" (142–149).
- Undoing mirrors doing, verb by verb: joy / lament brought out of the bricks (92 / 159), eyes turned away / "look at me" (71 / 143), 100 = 164, the scattered *me* (4 / 168).
- **The Bible.** `עַד מָתַי … לֹא תְרַחֵם` (Zech 1:12) with an answer in both texts; the poet telling the city to plead (Lam 2:19), there without an answer; `רַב` (2 Sam 24:16) beside *muš₃-am₃* and *ib₂-si*; the doves (Isa 60:8) return there, are driven out here.

## Progress
- 2026-12-23: **LNI 1–178** drafted, read three times, verified (translator T1); header and `translation--intro.rtl.md` written.
- 2026-12-23: base secured, skeleton generated, tools and brief ready (the coordinator, Round 12 run 2).

## Parallels index
