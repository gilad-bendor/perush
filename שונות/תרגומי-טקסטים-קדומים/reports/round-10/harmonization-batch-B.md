# Round 10 harmonization – batch B (Sumerian, Akkadian, Hittite), 2026-12-22

Batch agent B, by the lead's delegation (`../round-9/harmonization-brief.md`, `finalization-plan.md` §1–§2). Items: "Batch B" of
the plan and the lists "Cross-corpus splits left for the lead" in `run-2.md`, `run-4.md`, `run-5.md`. Counts are `>` lines.
Each touched corpus's `renderings.md` ends with a "2026-12-22 harmonization (after Round 10)" line that lists its changed lines;
superseded rows are annotated, not rewritten. No Ugaritic line needed a change.

## A. Changes

| # | Source word | Hebrew (binding) | Survey before | Lines changed | Reason |
|---|---|---|---|---|---|
| 1 | Sum. *a₂-sag₃* | `אַסַג` | Lugal-e, Šulgi, proverbs `אסג`; GEN `אֲסַכּוּ` | 4: GEN 226, 234, MT.A14, MT.A23 | the Sumerian name; `אסכו` is the Akkadian loan |
| 2 | Akk. *asakku* | `אַסַּכּוּ` | four vocalizations | 5: Gilg XII 52; LH 3606'; Atr I 363, II B 5; AN NA.a+15 | one spelling |
| 3 | Sum. *{na₄}esi* | `אבן־הָבְנִים` | Gudea, Lugal-e; laws `דִּיּוֹרִיט`, Enki `אבן־אֵסִי` | 2: Ur-Namma laws 9; Enki-Ninḫursaĝa 49I | majority |
| 4 | Sum. *bur₁₂* | `עקר` (*ze₂-er* `תלש`) | laments, Lugal-e `עקר`; others `תלש` | 7: LC 295, 310, 322; LZ 403; proverbs c2 A150, c3 A101, A208 | the pair *bur₁₂* / *ze₂-er* needs two words |
| 5 | Sum. *zir* | `*תלש*` | LC `*עקר*` | 1: LC 11 | = *ze₂-er* |
| 6 | Sum. *ten* | fire `כיבה`; heart `צינן`; oneself `הצטנן` | IE fire `צינן`; SU heart `שיכך`; EA `התקרר` | 7: IE D18, E29, I84; SU 274, 275; EA 343, 385 | by sense, each sense one Hebrew |
| 7 | Sum. *šem₃/šem₅/si-im*; *a₂-la₂* (drums) | `תוף־השֶׁם`; `תוף־האָלָה` | bare transliterations and three spellings | 14: EJ 94; KH 118; IE H245, I99; LU 356; LSU 436; Gudea A.xviii.18, A.xxviii.18, B.xv.20, B.xix.1; Inana's Descent 35, 177, 317; EWO 447 | Round 9's rule |
| 8 | Sum. *ab₂-za-za* | `תאו־מים` | `תאו`, which is *alim*'s | 3: SUD A108; letters 4; CA 21 | two animals |
| 9 | lines bent to a gate | the plain word | – | 2: SUD A8 `כְּפָרָה`, A124 `*עפרות*` | the gate was wrong; repaired (below) |
| 10 | Hitt. *ḫaliḫla-*; *aruwai-* | `כרע`; `השתחווה` | prayers `כרע`; HE `השתחווה`; SR, ZA `קד` | 4: HE 2:2, 8:36; SR 15.12.1; ZA 5.4 | majority; `קד` is *ḫink-*'s |
| 11 | *IṢBAT* | `תפס` | all Hittite texts but one | 1: ST 1:8 (prayers) | majority |
| 12 | Hitt. *nanna-* | `הרחיק?` | rituals; KU `העביר?` | 1: KU 277 | majority |
| 13 | Hitt. *kariyašḫa-* | `*התחשבות*` | prayers; UL `*חנינה*` | 1: UL 2:101 | the earlier rule |
| 14 | Akk. *nīru*; *abšānu* | `עול`; `מוטה` | EE, Atr; the Theodicy had them reversed | 3: Theodicy 74, 176, 240 | majority |
| 15 | Akk. *unnīnu* | `שוועה` | hymns `שוועה`; others `תחנונים` | 7: Etana II.73; Gilg V 180; Maqlû VIII A+40; EE II 84, 102, 108; love song 15 o.i.8 | `תחנונים` / `תחינה` are other words' |
| 16 | Akk. *tāḫāzu* | `מלחמה` | Gilg, EE, laws, wisdom, netherworld; `מערכה` in 27 (kings, hymns, Atr) | 27: GU.30', 47; ZL.ii24, ii28; AN II.42, 47, 87, 127, OBII.74, OBIII.6, OBIII.a+31; EN.45, 50; FL.iv8'; RA.r6', r8', r10'; ISL.i33, ii26; HM.i17; DA.62; Atr I 62, 108, 129, 141, 145א, II G 89 | one word per battle lemma |
| 17 | Akk. *tamḫāru* | `מערכה` | EE, LH; kings and hymns `עימות` | 13: AN II.34, II.154, III.8, OBII.79; EN.32; FL.ii5, iii13'; ST.2, 24, 29'; AGA.iii7, iii11; PG.v18' | frees `עימות`; the title is now `מלך המערכה` |
| 18 | Akk. *tuqumtu* | `תגרה` | Anzû, hymns, Gilg | 8: Atr I 61, 130, 142, 146, 159–160; Maqlû VI 41, VIII 22, 24 | majority |
| 19 | Akk. *anuntu* | `מדון` | *anantu* `מדון`; `מלחמה` in Anzû | 3: AN I.14, I.b+180, I.b+182 | a byform of *anantu* |

**Total: 113 `>` lines.** Headers, intros, notes, word analyses, `project.md` parallels rows and footnotes that quote a changed
word were changed too.

**Gates.** `מיתוסים-שומריים/myth_tools.py`: `כפרה` is allowed by *ab₂*, `עפר` by *ḫa-šum*, and the plene `ערוות־` / `ערווה`
is now reserved to *gal₄-la*; six selftest lines (each word with and without its source word).

## B. Kept, with reasons

| Source word | Kept | Reason |
|---|---|---|
| Sum. *sig₉* | several | by sense |
| IE G8, E32–33, H23, H248 (brackets) | as is | the noun survives; only the light verb is restored |
| Hitt. *nanna-* SI 2:56, 2:89 | `דוחק?` | "drive in", with *anda* |
| *ḫink-* LI 1:70 | `קד` | another verb than *aruwai-* |
| *kunnan-* / URUDU | both `נחושת` | synonyms; UL 1:10 is a stone |
| Ḫepat | `חֶבַּת` | against personal names with the element |
| *tapariyalli-* | `מפקד` | about 40 lines, no collision |
| `משפט חתי` | as is | wording of the intros |
| Akk. *utnennu* Gilg VII 81, Ludlul V | `תחינה`, `התפלל` | other words than *unnīnu* |
| Sum. *šag₄-ne-ša₄* | `תחנונים` | non-Semitic |
| Sum. *ten* BF 147, Hoe-Plough 133 | `הרגיע`, `נרגעים` | of a person, not of fire or heart |
| Hitt. *laḫḫa-*; Sum. *šen-šen* | `מערכה`; mostly `מלחמה` (2 lines `מערכה`) | other languages, no cognate rule |
| Maqlû RT 125' *riksu*; RT 62' *nīru* | `מערכה` (ritual); thread | other senses |
| *ḫāwiru*, *anzillu* / *ikkibu*, *utukku*, *nannāru*, extispicy terms | as is | recorded reasons stand |
| Gilg / flood XI 5 *tuqumtu* | `מלחמה` | a recorded ruling; see "For the lead" |

## Verification

"Before" was run on a copy of the folder taken before the first change, against the same restored sources.

| Command | Before | After |
|---|---|---|
| `kings_tools.py verify KEY --strict`: EA SB CL LC LZ ES AN AK RE ID | OK | OK |
| `kings_tools.py verify ET --strict` | 1 (OBM.13, eBL changed) | the same 1 |
| `ur3_tools.py verify all`; `bilgames_tools.py verify all`; Gilgameš `verify.py` | OK | OK |
| `temple_tools.py verify GU`; `hymn_tools.py verify all`; `canon_tools.py verify all`; `kol_tools.py verify`; `lament_tools.py verify` LU CA LSU | OK | OK |
| `myth_tools.py verify all --strict` | OK (two lines bent to its gates) | OK |
| `netherworld_tools.py verify` IS IN NE GEN DD | OK | OK |
| `netherworld_tools.py verify ER` | fails: Erra I (eBL changed) | the same entries |
| `wisdom_tools.py verify --strict` | 0 problems | 0 problems |
| `maqlu_tools.py verify --strict` | 2 (VII 31, RT 170', eBL changed) | the same 2 |
| Enūma eliš, creation 2, Hammurabi `verify.py`; `sumerian_tools.py verify` 3–7; `laws_verify.py UN` | OK | OK |
| `hittite_tools.py verify --strict`; the Ugaritic dossier's `dossier_tools.py verify --strict` | 0 problems | 0 problems |
| selftests: `hymn_tools.py`, `hittite_tools.py`, `myth_tools.py` | OK | OK (`myth_tools.py` with 6 new lines) |
| parallels indexes of the 15 touched corpora that have a generator | – | rebuilt |
| `tools/check_bible_quotes.py`, the changed `.md` files | 0 problems | 0 problems |

The other tools have no selftest. Atra-ḫasīs has no verifier: its `build_translation.py` reports 0 problems.

## For the lead

1. **Flood XI 5** *tuqumtu* `מלחמה`: now the only Akkadian line with that pair. `תגרה` would be regular, but a recorded ruling keeps it.
2. **Sum. *suḫ***: `נסח` (GEN) and `קטף` (LC) in the same phrase. Not changed: a choice between two established lines.
3. `translation-guidelines.md` §6.7 still calls GEN's `אֲסַכּוּ` "a split for the lead"; it is settled (row 1). Shared file, not edited.
4. The print files (`הדפסה/`) and the layout modules' source checksums are stale for every rebuilt `translation*.rtl.md`.
5. ET OBM.13, ER (Erra I) and Maqlû VII 31, RT 170' wait for a decision on re-basing to the new eBL text.
6. `seal_base.py` fails on SEAL's CH-Prologue-Epilogue (node 7520: duplicate label v1), so that `base.tsv` is not made; no
   verifier run here needed it.
7. Judgement calls worth a look: row 16 (27 lines, `מערכה` → `מלחמה`) together with row 17, which gives `מערכה` to *tamḫāru*.
