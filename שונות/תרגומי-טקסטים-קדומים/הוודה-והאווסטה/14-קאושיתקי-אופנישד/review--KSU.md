# Review of KSU1, KSU2, KSU3, KSU4 (the Kauṣītaki Upaniṣad) – Round 9 run 3, reviewer R4

Scope: all 613 DCS lines (KSU1 102, KSU2 222, KSU3 180, KSU4 109). Every verb form was read against the DCS morphology
(`data KSU1–4`, condensed into one sheet per key: label, source, finite and non-finite verb forms with tense / mood /
person, Hebrew). Every section was read beside Hume 1921 (OCR lines 18177–20290). Every Hume quotation in the תרגומים
bullets was compared with the OCR by script. The only misses were OCR breaks (`Vcda`, `India` for Indra, footnote
numbers, `Kaushltaki`), so no wording was quoted from memory. `lexmap` was run on the KSU lemmas, and against the other
eleven new keys in the consistency pass (`../review--consistency.md`). Notes, headings and intros were scanned for the
reserved and gated roots, and each `ברך` / `קדש` / `טוב` / `דמות` hit was checked.

## Counts (lines fixed)
| Kind | Lines |
|---|---|
| fidelity | 1 (2.6.16a) |
| brackets | 0 |
| tense / mood | 0 (no present of √*bhū* was read as past: every *bhavati* is `נעשה` or a verbless clause; the injunctives with *mā* are prohibitions, and the augmentless forms are glossed correctly) |
| consistency | 28 `>` lines (one Hebrew per lemma, the coordinator's rulings) |
| Hebrew / echo | 3 `>` lines (`ברכו` "his knee" vocalized; the root משח ×2) |
| notes / intros | 14 (reserved roots in notes, glosses and the KSU2 / KSU3 intros) + 17 **הקבלה** bullets re-tagged |
| **total** | **63** (32 `>` lines) |

After the fixes: `build KSU1 KSU2 KSU3 KSU4`; `verify KSU1 KSU2 KSU3 KSU4 --strict` 0 problems, 0 repeated-line
differences; `check_bible_quotes.py` on the annotated, intro and built files 0.

## Fixed lines
| Label | Before | After | Why |
|---|---|---|---|
| KSU2 2.6.16a | `וזו נעשית נפשו של אִינְדְּרָה – מי שיודע כך.` | `וזה נעשה נפשו של אִינְדְּרָה – מי שיודע כך.` | fidelity: *eṣa* (masc.) is the knower (Hume B "he who knows this, becomes the soul of Indra"). `וזו נעשית` made "the soul" the subject |
| KSU1 1.7.1a | `הוא, הבלתי־כלה –` | `הוא, שאינו פוחת –` | *avyaya* `שאינו פוחת` (§11.39: `הבלתי־כלה` is *akṣara*'s); note rewritten |
| KSU1 1.2.9a | `מן הרואה־למרחוק` | `מן הסוקר` | *vicakṣaṇa*: RV 2.23.6a, 3.3.10b `הסוקר` (earlier precedent) |
| KSU1 1.3.2a | gloss `("הרואה־למרחוק")` | `("הסוקר")` | the same, in the gloss of the name Vicakṣaṇā (and the pun note at 1.5.15b) |
| KSU2 2.9.2a | `רחב־הראייה` | `הסוקר` | as above (there were three Hebrew words for one lemma inside the KSU) |
| KSU1 1.5.13a, 1.5.20a | `– לאורכו;` | `– הקורות־לאורך;` | *anūcya*: the same throne in AB8 5.3a, 12.3a, 17.2a (Hume himself compares Ait. Br. 8.12) |
| KSU1 1.5.14a | `– לרוחבו.` | `– הקורות־לרוחב.` | *tiryañc*: the pair of `הקורות־לאורך` |
| KSU1 1.5.19a | `– שני ראשיו;` | `– הקורות־לראש;` | *śīrṣaṇya*: AB8 |
| KSU1 1.5.21a | `– המיתרים לאורך; … – (המיתרים) לרוחב;` | `– השתי; … – הערב;` | *prācīnātāna* / *tiraścīna*: AB8 12.3a `השתי` / `הערב` (the woven couch) |
| KSU1 1.5.23a | `שירת־הפתיחה – הכר;` | `שירת־הפתיחה – המשענת;` | *apaśraya* "bolster" (MW), freeing `הכר` |
| KSU1 1.5.24a | `ההצלחה – הכרית.` | `ההצלחה – הכר.` | *upabarhaṇa*: AB8 12.3a, 17.2a `הכר` |
| KSU2 2.1.7a, 2.1.8a, 2.2.6a, 2.2.7a | `מביאים מנחת־מס` | `מביאים מס` | *bali*: RV 7.18.19d `כמס`, AB7.19-34 `מס` (earlier precedent; `מנחה` is also a Temple word). TU1 1.5.29a moved too |
| KSU2 2.3.3a–2.3.7a | `אלוהות ששמה "X" – משיגה היא; תשיג נא לי …; לה – סְוָאהָא!` | `האֵל ששמו "X" – משיג הוא; ישיג נא לי …; לו – סְוָאהָא!` | singular *devatā* `האֵל` (§11.42 ruling, AB7.19-34 23–24). `אלוהות` echoed `אֱלוֹהַּ`. The five lines remain identical to one another |
| KSU2 2.6.3a, 2.6.5a, 2.6.7a; KSU4 4.15.4a | `לבכורתו` | `למעלתו` | *śraiṣṭhya* `מעלה` (§11.43 ruling, AB7 18.8b, AB8) |
| KSU4 4.20.14a, 4.20.15a | `את הבכורה, את השלטון־העצמי ואת השררה` | `את המעלה, את השלטון־העצמי ואת השרות` | *śraiṣṭhya* `מעלה`, *ādhipatya* `שרות` (§11.43, AB7 18.9b, AB8). SVU 5.3b moved too. The note was rewritten |
| KSU2 2.15.39a | `תחת שלטון בנו` | `תחת ריבונות בנו` | *aiśvarya*: AB7.19-34 20.5c, AB8 ×3 `ריבונות` |
| KSU3 3.8.35a | `היא שליט העולם;` | `היא שר העולם;` | *adhipati* `שר` (AB7.19-34 20.2c, AB8; §11.39 *adhipa* `שר`) |
| KSU3 3.8.36a | `היא ריבון העולם.` | `היא שליט העולם.` | *īśa* `השליט` (§11.39). `ריבון` is *prabhu*'s |
| KSU2 2.3.2a | `יכרע על ברכו הימנית` | `יכרע על בִּרְכּוֹ הימנית` | *jānu* "knee": the string passed the ברך gate by accident; it is now vocalized |
| KSU2 2.3.8a, 2.4.9a | `ומשח את איבריו במשיחת החמאה המזוקקת` | `ומירק את איבריו במריחת החמאה המזוקקת` | the root משח is reserved (§11.41, `מָשִׁיחַ`); anu-vi-√*mṛj* `מירק` (§11.44); *lepana* `מריחה` |

### Notes, glosses and intros (no `>` line)
| Where | Before | After |
|---|---|---|
| KSU1 1.2.2a note | `הירח מתמלא בנשמות` | `בנשימות` (*prāṇaiḥ*; `נשמה` reserved) |
| KSU1 1.2.9a note | `הנשמה החוזרת מן הירח` | `המת החוזר מן הירח` |
| KSU2 context line | `ברכת הבן השב` | `האב השב מריח את בנו` |
| KSU2 2.1.10a note | `והכפר נאלץ` | `והיישוב נאלץ` (as the line: §11.38) |
| KSU2 2.7.2a תרגומים | `החוט הקדוש` | `חוט־הזבח` (as the line) |
| KSU2 2.8.3a, 2.8.8a notes | `בנשמות (המתים)` ×2 | `בנשימות` |
| KSU2 2.11.16a note | `כפרה הגועה` | `כמו פרה הגועה` (the homograph of the reserved root) |
| KSU3 context line + intro | `אל משכנו של אִינְדְּרָה` | `אל תחומו האהוב של אִינְדְּרָה` (*dhāman* `תחום`; `משכן` reserved, §11.42) |
| KSU3 3.1.1a gloss | `"תחום, משכן"` | `"תחום, מקום מושב"` |
| KSU3 3.3.24a note | `תמונה של בריאה וכליון` | `של היווצרות וכיליון` (the root ברא) |
| KSU3 3.8.27a הקבלה | `הגלגל … הוא דמות לנפש` | `משל לנפש` |
| KSU4 4.2.3a gloss | `"חיות, נשמת החיים"` | `"חיוּת, כוח החיים"` |
| KSU2–KSU4, 17 **הקבלה** bullets | `[תמונה משותפת]` / `[ניגוד]`, no closing formula | `[equivalent]` / `[divergence]` + `מוטיב משותף, לא מקור.` (the parallels builder reads only the four English tags, so these rows showed `—` in the index) |

Kept after a check: `חטא` for *pāpman* (KSU2 2.7.3a–7a, KSU4 4.20.15a) and `רע` for *pāpa* (2.7.8a, 2.7.10a, 3.1.14a)
follow the ruling of §11.44. `טוב` (*sādhu*, *su-*, *niḥśreyasa*) is licensed in each hit. `מקדש` / `כפרה` / `ברכה` occur
only on the Bible side of a comparison.

## Base gaps
Confirmed against Hume: KSU2 2.3 (the Eye oblation, both recensions), KSU3 3.8.31a (*ananta* for Hume's *ānanda*
"bliss"), and KSU4 4.19.15–16 (Bālāki's silence and the restated question). The rest of the translator's list (2.9.4a
*annādam*, 3.4.11a, 3.8.14a, 4.1.2a) was read in place and agrees. No other gap was found.

## Open questions (for the coordinator)
- KSU1 1.6.2a *sambhūtaḥ* `נהייתי` and KSU2 2.11.2a *sambhavasi* `אתה נוצר`: sam-√*bhū* has `נהיה` (AIU, TU, MUU), `נעשה`
  (AB8) and `נוצר` (KSU2; cf. ISA *sambhūti* `היווצרות`). Both were left as they are. A ruling on one verb would settle all six.
- The translator's four open decisions (3.1.5a *avaraḥ*, 2.12.9a, *dhī* / *manas*, *smara*) stand as they were.
- The parallels tables in `project.md` and `../parallels-index.md` are generated. They need `../build_parallels_index.py`
  rerun to pick up the 17 re-tagged bullets. Not run here (outside the files this review may edit).
- The project's Decisions section still quotes the old formulas (`אלוהות ששמה …`, *bali* `מנחת־מס`, *ādhipatya*
  `שררה`). That section is the translator's, so it was left as written.
