# Nanna-Suen's Journey to Nibru

Round 14 run 4 (2026-12-26). Corpus rules: `../corpus.md`, `../renderings.md` (§8 for these texts).

## Scope and base

| Key | ETCSL | ORACC | Lines | Copies |
|---|---|---|---|---|
| NSJ | 1.5.1 | Q000349 | 328 (1–352, with ten A/B lines; 34 lines lost) | 31 tablets, most of them from Nibru (CDLI) |

**Base (rank 1):** ETCSL's composite as ORACC epsd2/literary has it (CC0), with ePSD2 lemma and morphology (`../../sources/ORACC/epsd2-literary--Q…`); checked line by line against CDLI's copy of the composite. **Control:** CDLI's transliterations of single tablets (`../../sources/CDLI/Sumerian-myths-II/`). ETCSL's site came back during the run: its English (`../../sources/ETCSL/`) was opened only after the drafts and the blind reviews, as a check of its own.
**Numbering:** ETCSL's. A line lost in every copy has no entry; the head of the annotated file names the gaps.

## Proposals

### Translator, NSJ
**Fixed strings, one per slot (fixed before the first line).** N = `נַנָּה־סוּאֵן` / `אַשִׁימְבַּבַּר`, in turn.
| Refrain | Lines | String |
|---|---|---|
| His ear | 2, 4, 6, 8 | `N את אוזנו הציב` |
| I will go | 9–16 | `אל … אלכה!` |
| The orders | 39–58 | `בעבור X של ספינת־המגור` (then `X שלה`)`, אל Y,` / `שולח N איש;` |
| Their fulfilment | 59–78 | `כאשר את X …, מן Y,` / `הביאו ל־N,` – the same X and Y |
| The cargo, told | 157–197 | `… אוגר` (third person, the subject in the second line) / `N, אל בית אנליל;` |
| The cargo, at the door | 265–305 | `… אני אוגר;` / `N אני, אל בית אנליל! שוער, פתח את הבית!` |
| The five towns: the offering | 198, 209, 220, 231, 242 (253) | `הקורבן – ראשו ב־X, סופו ב־Y;` |
| What she brings out | 199, 210, 221, 232, 243 | `את אשר מן הבית אינו יוצא, מן הבית אינו יוצא – מן הבית הוציאה;` |
| The goddess | 200, 211, 222, 233, 244 | `X – את אשר מן הבית אינו יוצא, מן הבית הוציאה:` |
| The greeting | 201–202, 212–213, 223–224A, 234–235, 245–246 | `"שלום לָךְ, שלום לָךְ, ספינה, שלום לָךְ!"` / `"ספינת X, שלום לָךְ, ספינה, שלום לָךְ!"` |
| Flour and bran | 203, 214, 225, 236, 247 | `לספינת־המגור קמח היא מציבה, סובין היא פורשת;` |
| Vat and peg | 204–204A, 215–215A, 226–226A, 237–237A, 248–248A | `*לרגליה היא מכסה את גיגית־התסיסה של ארד*;` / `באצבעה היא עוקרת לו יתד תאשור:` |
| Her wishes | 205–207, 216–218, 227–229, 238–240, 249–251 | `"את *מחסומה* (227, 238, 249: `*מחסומך*`)` ` בשמן־השובע אמרח!` / `בתוכך חמאה, דבש (ו)יין יִרְבּוּ!` / `בקרן חרטומך דגי־סוחור (ו)דגי־אשתוב *יצהלו*!"` |
| The boat refuses | 208, 219, 230, 241, 252 | `הספינה אינה נותנת לה את צווארה: "אל ניפור אני הולך!"` |
| The door | 260–264, 306 | `פתח את הבית, שוער, פתח את הבית!` |
| The doorman's joy | 309–314 | `בשמחה`; `השוער בשמחה פתח את הבית;` |
| The requests | 331–339 | `ב־X Y תן לי – אל אוּר אלכה!` |
| The giving | 340–348 | `ב־X Y נתן לו – אל אוּר הלך.` |

**Copies.** 163 entries are copies of 50 Sumerian lines (`rep.py` carried 56; the pairs told / at the door were written by hand). The script check finds no difference but brackets and, at 157–196 = 265–305, the person. The two forms *aškud₂-bi* / *-zu* (205, 216 against 227, 238, 249) are kept.

**New renderings.** *gub* of the ear `הציב`; *ĝiš-kin₂* `עץ־הַקִּין`; *kid-bur₂* `מחצלות־הקנים`; the boat's parts: *gi* `הקנים`, *esir* `החמר`, *a-numun₂* `חלפת־המים`, *mi-ri₂-za* `*הקרשים*`, *eme-sig* `*הלוחות*`, *a-da-ma₂* `עצי־הָאַדַמָּה` (opaque), *u₃* `*הסיפון*`, *u₃-suḫ₅* `עצי־הָאוּסוּחַ` (Gudea); *a-u₃-a* `אַ־אוּ־אָה` (opaque; the lemma "musician" is not used); *aškud₂* `*מחסום*` (Enki's Journey 43); *gakkul* `גיגית־התסיסה`; *duḫ* `סובין`; *kun-saĝ* `מדרגות־הכניסה`; *lu₂-ĝiš-e₃* `מוציא־הבריח`, *lu₂-ĝišmud* `איש־הבריח`; *saĝ* … *egir* `ראש … סוף` (198–253, 307–308); *gu₂ šum₂* `נתן צוואר` "submit"; *a-a ugu* `אביו, אשר הוֹלִידוֹ`; *utua₂* `איל־ההרבעה`; *šeg₉* / *šeg₉-bar* `איל־בר` / `יחמור`; *an-edin* `הערבה העליונה`; names `דּוּ־אַשַׁגָּה`, `כּוּגְנוּנָה`, `לַנְגִּי`, `גִּיבִּיל`.

**Gate bug.** `סלה` (182, 290) is found inside `סלסלה` (*ĝir₃-lam*, the word of the finished texts); licensed in the entries, but `verify --strict` still shows the two lines.

**Cruxes.** 17, 24–27; 28–30 (who speaks; the tree); 36; 37–38 *im-nu₂-e*, *im-gi₄-gi₄*; 48A *a-da-ma₂*; 60 *ri*; 103–143 *a-u₃-a*; 148, 150, 178, 286 *zag la₂*; 159, 168, 176 *šag₄* (the hold of the boat?); 165; 170 *kud-da*; 180; 184 *mud ĝal₂ im-me*; 204; 205 *aškud₂*; 207 *ul-ul*; 208 (who says "I go"); 324; 330 *a-GABA*; 334 *ku₆-da*; 349–352 (speaker; "bear seven days").

**The English (CDLI, one tablet) read after all lines were saved.** No line changed; 350–352 names its other reading.

## Parallels index
