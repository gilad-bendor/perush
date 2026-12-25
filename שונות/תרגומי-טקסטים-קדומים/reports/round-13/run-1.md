# Round 13, run 1 – the writings of Lagaš (report)

Session `Round13/Run1`, branch `translation-round-13-run-1`, 2026-12-23 to 2026-12-25.

## Done
| Project | Texts | Entries | Changed by the blind reviewer | by the last reader |
|---|---|---|---|---|
| `כתבי-לגש/2-פסלי-גודאה/` | GS: fifteen statue inscriptions of Gudea (A–I, K, M–Q) | 246 units, 1,144 case lines | 28 | 39 |
| `כתבי-לגש/3-לגש-הקדומה/` | EN: Enmetena's border cone | 46 / 223 | 6 | 0 |
| | U1, U3: Uru-inimgina's reforms, two versions | 76 / 334; 30 / 144 | 11; 9 | 6; 1 |
| | U5: the lament over Lagaš | 23 / 105 | 4 | 0 |
| `כתבי-לגש/4-המנוני-הצדק/` | NSA: Nanše A | 251 lines | 195 (120 in words or order, 74 in punctuation, 1 in vowels) | 10 |
| | HSA: Ḫendursaĝa A | 200 lines | 43 | 3 |

872 entries: 421 units of 1,950 case lines, and 451 verses. Clean translations, introductions, print stubs, 76 new rows in the parallels index (637 in all).
- **The corpus was renamed:** `בניין-המקדש/` is now **`כתבי-לגש/`** ("the writings of Lagaš"), the print stubs too. Every live pointer was changed; dated records (history, harmonizations, old reports and plans) keep the old path. **A run that writes a new pointer to `בניין-המקדש` must use the new name.**
- **For run 4 (the kings of Akkade):** the royal formulas (titulary, dedication, naming, curses) stand in one table: `כתבי-לגש/renderings.md` §11.3; the offices and measures in §11.4. `case_base.py` aligns any CDLI composite with ORACC's lemmatised text.
- **How the case lines read:** an entry is a sense unit of several cells (`units.tsv`), the cells parted by ` / ` in both languages, one Hebrew segment per cell, counted by script.
- **Left out by the measured rule** (≥ 14 case lines, ≥ 75 % of the words on the artifact, 90 % if it is in pieces): the Stele of the Vultures (69 %, 18 breaks), Uru-inimgina 2 (72 %, 8 breaks); near misses among the statues L (78 %, 7 breaks), R (74.6 %), S (68 %); T, U, V, W, X, Y, Z, AA. In the hymns NSA 238–242, HSA A55–A73.

## Verification
- `temple_tools.py verify GU --strict`, `lagash_tools.py verify all --strict` and `selftest`: 0 problems; `check_bible_quotes.py` over the corpus: 0.
- `tools/verify_all.sh`: run once here, before the git-ignored sources were restored: 60 checks passed, 15 failed (egypt, gilg, hymn, incant, kings-AK, kings-AN, kings-CL, kings-ET*, kings-RE, maqlu*, neth-ER*, neth-NE, ugarit, vedic, wisdom). Several of these stopped on a missing source file; I did not establish the cause of each. The parent runs all of them after the merge.
- **Reviews.** One translator (T1) for all seven texts, with the English in a separate file. Three fresh reviewers, each of whom wrote a reading of **every** entry of their texts to disk before opening the Hebrew, the English or my points. The last reader read the Hebrew of all seven before anything else about them, then the lines the reviewers had changed.
- **What was shorter than asked,** as the agents say: the translator's own readings of HSA were lighter than the others; the GS reviewer searched fidelity and consistency in one reading and read the Hebrew alone only for A–I (the last reader did it for all); the hymns' reviewer drew both kinds of change largely from one comparison. The translator saw CDLI's English of three case lines (U1 1, 96; U3 113′) before translating them; the blind reviewer read them without it.

## Key findings
**The ancient mind**
- **A statue is born, not made.** Gudea "begets" the stone (*tud*, the verb of birth), gives the statue a name that is a whole sentence, feeds it bread and beer, and sends it to the god with a message in its mouth.
- **The border belongs to gods.** On Enmetena's cone Enlil draws it for two gods; the levee, the field and the barley are theirs, so a trespass is against them. The last curse is that the trespasser's own citizens kill him in his own city.
- **One verb holds the reforms together** (*dab₅*, "seize"): officials seize boats, sheep and the blind worker; the god seizes the king by the hand; the king seizes the god's word. Each undoing speaks in the words of its abuse. But not everything is undone: the ruler's garlic beds, the donkeys and the blind workers get no answer, and burial becomes cheaper, not free.
- **After the ruin, a question of guilt.** The list of burned shrines ends: Lagaš is destroyed, but the wrong is toward Ninĝirsu; none of it is the king's; the enemy's goddess shall carry it on her neck.
- **Justice as knowing.** Nanše "knows" the orphan and the widow; she examines her own household first, and a servant is set on the clay tablet or cut out of it.
- **The night watch.** Ḫendursaĝa stands on the roofs, opens the gate at daybreak, counts the living and is the great officer of the dead; the sun god turns to him when someone buys an ox or marries.

**The Bible** (shared motifs, not sources)
- Small stone for great, small measure for great, in the same order (NSA 142–143) ↔ Deut 25:13–14. A heap and a stele neither side may cross (EN) ↔ Gen 31:51–52. Offer, refusal and anger of a strong neighbour (U1 284–301) ↔ 1 Kgs 21.
- The king's innocence, then the guilt laid on the other's body (U5 94–105) ↔ 2 Sam 3:28–29. A guilt too heavy to bear (NSA 210) ↔ Gen 4:13. The builder without sleep (GS F.21) ↔ Ps 132:4–5. A statue neither silver nor lapis, meant to speak (GS B.257–259) ↔ Ps 115:4–5 [divergence].
- **Statue B names the Amanus**, as the Cylinders do not (↔ `אֲמָנָה`, Song 4:8), and has the daughter as heir whole (↔ Num 27:8) where Cylinder B is broken.
- A parallel that fell in review: 1 Sam 8:16, which had rested on a wrong preposition (U1 65).

## Decisions taken
1. *niĝ₂-erim₂* `רֶשַׁע` in all seven texts, as the Cylinders. 2. *in-dub-ba* = *im-dub-ba* `תל־הגבול` (one word in the cone, Statue B and Nanše A). 3. *a₂-zi* `אלימות`, the other corpora's word. 4. *inim … ka … keš₂* `את הדבר … בפה קשר`: the literature's "covenant" stays in the apparatus. 5. *šu … bad* (U5) read with CDLI against ORACC's *til*, by the case of the shrines. 6. U1 55 "the ruler's" with CDLI and U3; U1 245 370 with CDLI. 7. Two men to each woman (U3 81′), by the order of the words, starred; CDLI reads the reverse. 8. The traps found by the last reader are now checked by `lagash_tools.py` (`MISHEARD`), and the same words were vocalized in eleven lines of the Cylinders.

## Questions for the user
None that block. One to weigh when reading: *pa … ed₂* "make appear" is `הופיע` with an object (`את הדבר הראוי לו הופיע`), kept since the Cylinders; it strains modern Hebrew.

## Problems and skipped items
- **A base fault of mine:** in statues D, E, F, N, O the two editions were paired by position though they order the lines differently; found by the translator, repaired in `case_base.py`, 82 entries re-cut, a selftest added.
- **Stops:** the weekly limit at ≈ 21:30 UTC on 23 December (nothing saved yet, nothing lost but the reading); the user's pause from 24 December 07:20 to 25 December 07:18. No paid overage.
- **Not understood by anyone, and marked so:** NSA 86, 89–91, 132–134, 165, 171–174, 206; HSA A9, A37–39, B9, C58–59; GS B.150, B.360, I.41; U1 157; U3 76′–77′.
- **Who acts is open** in EN 83, 108, 138; U1 139–143; U3 115′; HSA C35, C39, C44, C49. The notes give the other reading.
- The pages have no layout module (`translation.rtl.layout.ts`); that is a layout session's work.
- The source fetch had not ended when this run closed, so the other corpora's verifiers were not run here with their sources: the parent runs them after the merge.

## Lines nobody read after the reviews
Changed by the last reader (mostly vowel signs; also word order and prepositions). I compared the twelve entries whose wording changed most with the Sumerian and found them sound; the others I saw in the Hebrew only. No independent reader has read any of them:
- **GS** A.21–24, A.31–32, B.21–27, B.150–151, B.157–159, B.169–173, B.190–194, B.217–227, B.254–259, B.356–357, C.10–16, C.43–52, D.5–12, D.32–35, D.41–45, D.75–77, E.58–64, E.164–176, F.47–62, G.35–39, H.14–17, H.23–25, I.45–52, K.4–13, M.13–16, N.13–16, O.13–16, P.45–52, Q.11–14.
- **U1** 63–66, 88–92, 104–107, 214–217, 269–271, 326–330. **U3** 103′–109′.
- **NSA** 7, 12, 44, 56, 108, 123, 131, 164, 168, 203. **HSA** A17, A21, C69.
Vocalized only, by me, after that reading: GS F.63–67, NSA 193, 205; in the Cylinders A.x.5 and the other nine lines with `לְשֵׁם קרא` or `הָאֵם` at their head.
Worth a reader first: B.190–194 (`באבנים רבות / ספינות גדולות / מילא`), E.174–176 (`זהו הפסל …`), U1 63–66 (`בעבור מנהלי־המקדשים`), U3 103′–109′ (`אשר קמה / הֶאֱבִיד`).

## Cross-corpus splits left for the lead
| Sumerian | Here | Elsewhere | Proposal |
|---|---|---|---|
| *in-dub-ba* | `תל־הגבול` | Lipit-Ištar 14 `התחום` | `תל־הגבול` |
| *su(g₆)* "repay" | `שילם` | Šuruppag 59 `החלף` | `שילם` |
| *gar₃ dar* | `*הדוף*` | Lipit-Eštar A 75 `המבקע את החיל?` | read both lines together |
| *asil₃-la₂* | `רינה` | LSU 319 `צהלה` | `רינה` |
| *gala(-maḫ)* | `המקונן (הנשגב)`, on pay-lists | `גָּלָה(־מַח)`, the laments | keep, by sense |
| *addir* | `משכורת` | the ferry | keep, by sense |
| *ĝir₃-lam* | `סל־גִּירְלַם` | the school disputes `סלסלה` | one of the two |
| *mi₂ … dug₄* | `טיפח` | `חיבב` | keep `טיפח` where a god supports |
| *gal₅-la₂*; *udug* | `גַּלָּה`; `הָאוּדוּג` | `שֵׁד־גַּלָּה`, `השוטר`; `רוּחַ־מָגֵן` | keep, by sense |
| *sud-sud* (the sprinkler) | `המושיט` | Šulgi C A7 `מושיט ומושיט` | one verb |
| `האם` "the mother" at the head of a line | `הָאֵם` | bare in some 25 lines of the laments, the canon, the myths and Enūma eliš | vocalize: it reads "whether" |
