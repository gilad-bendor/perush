# Round 13 harmonization – batch E (Egyptian, Pali, the index builders), 2026-12-25

Batch agent E, by the lead's delegation (`finalization-plan.md` "Batch E" and §2; `../round-9/harmonization-brief.md`). I did not draft or review these lines. Binding logs: `חכמה-ובריאה-במצרים/renderings.md` §18.5 item 7,
`הבודהיזם-הקדום/renderings.md` §10.8.

**Totals:** 92 lines read, **7 changed**; key findings: 5 sentences corrected; 5 footnotes stand; one split applied (chariot words, 5 more `>` lines), 4 kept; 12 builders fixed and their indexes rebuilt; a tested patch for 5 more.

## 1. The reading
**How:** for each line the source with the lemmas first (`egypt_tools.py data`, `pali_tools.py lines --blind`), then our entry with the two `>` lines before and after it (for the Pali, its whole verse). In the Pali the old commentary was opened for the doubtful places
(48, 67, 70, 105, 164, 243, 254, 324, 419). The German and English translations were not opened, except where our own notes quote them.

| Lines | Read | Changed |
|---|---|---|
| Run 5: the last reader's 58 | 58 | 2 |
| Sinuhe B29 (`גְּבַל`) | 1 | 0 |
| Run 3: R3's 32 and 29b | 33 | 5 |

| Line | Before | After | Why |
|---|---|---|---|
| HS2 14,7 | `האריה הצד לו (ציד)` | `האריה הַצָּד לו (ציד)` | the bare word is heard "the side"; vocalized as in Amenemope 12.9 |
| KD1 O5 | `אינו מכיר כל ארץ, (גם) מחוברת` | `אינו מכיר ארץ כלשהי, (גם) מחוברת` | *bw ḫm.tn=f tꜣ nb*: "no land at all"; the line was heard "he does not know every land", which turns the praise around |
| D5 67a | `לא טוב שנעשה המעשה, שהעושה אותו מתחרט אחריו` | `לא טוב שנעשה מעשה שהעושה אותו מתחרט אחריו` | *taṁ kammaṁ … yaṁ*: "a deed that…"; with the article and the comma the second `ש` was heard as a second complement |
| D5 68a | `וטוב שנעשה המעשה, שהעושה אותו אינו מתחרט אחריו` | `וטוב שנעשה מעשה שהעושה אותו אינו מתחרט אחריו` | the same; the half that 314b repeats is untouched |
| D5 70a | `את מזונו בקצה של עשב הַקּוּסָה` | `את מזונו בקצה עלה של עשב הַקּוּסָה` | *kusaggena*, an instrument: "with the tip of a blade"; it was heard "at the edge of the grass" |
| D18 243a | `וכתם גדול מן הכתמים האלה` | `וכתם גדול יותר מן הכתמים האלה` | *malatara*, a comparative; it was heard "a big stain, one of these" (as 42b, 43b got `יותר`) |
| D26 419a | `מי שיודע את נפילתם ואת בואם של היצורים כולם` | `מי שיודע מכל צד את נפילתם ואת בואם של היצורים` | *sabbaso* goes with "knows" ("in every way"; the old commentary: *sabbākārena*), not with "beings" |

**Footnotes** (48b, 105a, 164c, 254a, 324a): each agrees with its line; 164c, 254a and 324a say what the old commentary says. No change.

**Key findings,** each sentence against its lines:
- *Pali* (`parallels-index.md`, 16 items): one correction. The heart "straightened" (33) is the image of a fletcher and a shaft, not of an animal; it now says so. The rest stand.
- *Egyptian* (the head of run 5; not in the plan's list): four corrections. "Cried a great cry" (HS1 1,5) is Isis, **in joy**, beside Esau's bitter cry, and Seth is "elder brother" only in 4,8 (the note of HS1 1,5 corrected too); the second `חֶבֶר` is WN2 **2,1**, not 2,2; the day-books are read
  before Wenamun, not before the ruler (2,8–2,9); the bulls are in KD1 S2,**8** (the reference is now S2,6–S2,8).

## 2. Splits
**Applied – the chariot words**, one Hebrew per Egyptian word:

| Word | Hebrew (binding) | Before | Lines changed | Reason |
|---|---|---|---|---|
| tꜣ-n,t-ḥtr (850297), n,ṯ-ḥtr (79350) | `חיל־הרכב` | `חיל־הרכב` in Kadesh; `אנשי־הצמדים` 3 | TB 11,10, PI 10, LD 1.15 | one sense, the arm of the army; the majority. Run 5's "Late Ramesside Letters" was a slip: the word is not there |
| snn, znn (137560) | `לוחם־רכב` | 7 lines; `קציני־מרכבה` 1 | LD 1.15 | the same lemma and rank |
| wrr.t (47970) | `מרכבה` | 4 lines; `רכב` 2 | PI 30, PI 89 | `עלה על הרכב` is heard today as "got into the car"; the majority. The loanword *mrkbt* shares the Hebrew and alone is [cognate] |

*ḥtr* `צמד`, *kṯn* `רַכָּב` ★: unchanged. The notes, the footnote of PI 89 and the rows in the project files follow.

**Kept:** *ꜥq,w* `פת` / `לחם`; *wꜥwꜥ* `קטל ב־`; *jmw* `ספינה` / `כלי־שיט` (all three as run 5 suggests); run 3's fourteen splits from the Vedic corpus (the lead's ruling).

## 3. The index builders
**The faults:** a verse was lost to the "Verse" column when (a) its book was spelled `תהילים`, `קוהלת`, `יהושוע`, `דנייאל`, `ישעיה` or `ירמיה`; (b) the tag had an addition (`[cognate: loanword]`, `[cognate?]`) or was `[motif]`, so the segment was not cut or its verse was dropped;
(c) the verse stood in the running text and not as `` `quotation` (reference) ``. No verse was missing altogether: it was filed under "No specific verse", or in the row before. The Vedic builder already had (a) and (c); its code was copied, and (b) added to all.
The tag column now shows the whole tag.

Counted by an independent script from the annotated files. "Naming" = rows under "no verse" whose own text names one. Segments beyond the rows are tags inside a bracket, folded into their row on purpose.

| Corpus | Bullets | Segments | Rows before → after | No verse before → after | Naming before → after |
|---|---|---|---|---|---|
| `חכמה-ובריאה-במצרים/` | 2,506 | 3,050 | 3,048 → 3,051 | 395 → 359 | 34 → 0 |
| `מיתוסים-אוגריתיים/` | 1,365 | 1,716 | 1,710 → 1,714 | 257 → 232 | 25 → 0 |
| `הסיודוס/` | 520 | 601 | 600 → 600 | 31 → 15 | 16 → 0 |
| `האווסטה/` | 52 | 52 | 52 → 52 | 13 → 0 | 13 → 0 |
| `מיתוסים-חתיים-וחוריים/` | 325 | 356 | 356 → 356 | 131 → 129 | 2 → 0 |
| `כשפים-ולחשים/` | 629 | 756 | 752 → 753 | 66 → 65 | 1 → 0 |
| `סין-של-תקופת-הברונזה/` | 11 | 11 | 11 → 11 | 1 → 0 | 1 → 0 |
| `הוודה-והאווסטה/` | 1,023 | 1,192 | 1,191 → 1,191 | 25 → 25 | 0 |
| `הבודהיזם-הקדום/` | 57 | 57 | 57 → 57 | 0 | 0 |
| `טקסים-חתיים/` | 234 | 273 | 273 → 273 | 34 → 34 | 0 |
| `תפילות-חתיות/` | 190 | 198 | 198 → 198 | 9 → 9 | 0 |
| `כתבי-המלכים-החתיים/` | 179 | 181 | 181 → 181 | 1 → 1 | 0 |

The last five had no loss, only the fault; they are fixed so that it cannot come back. `ארמית-מיב/` (276 bullets, 276 rows) and `מילים-באבן/` (72, 72) have one row per bullet, made by their tools: nothing to fix.

### Batch S's corpora and `אגדות-מלכים/` (only surveyed; nothing written there)
**The exact patch:** `harmonization-batch-E--builders.patch`, five builders. From this folder: `patch -p1 < reports/round-13/harmonization-batch-E--builders.patch`, then run the six builders below. Tested on a scratch copy taken while batch S was at work; the dry run on the real files passes.

| Corpus | Bullets | Segments | Rows | No verse | Naming one | With the patch |
|---|---|---|---|---|---|---|
| `חוקים-ובריתות/` | 2,720 | 3,843 | 3,090 | 50 | 7 | 43, 0 |
| `מיתוסים-שומריים/` | 143 | 157 | 156 | 25 | 3 | 22, 0 |
| `אגדות-מלכים/` | 1,900 | 2,196 | 1,114 | 22 | 2 (LZ 47, 293) | 20, 0 |
| `העולם-התחתון/` | 662 | 827 | 825 | 229 | 2 | 227, 0 |
| `הימנונות-ותפילות-אכדיים/` | 1,233 | 1,504 | 1,227 | 298 | 1 (EB 42) | 297, 0 – through the kings' builder, which it imports; no patch of its own |
| `קנון-בית-הטבלה/` | 267 | 299 | 298 | 7 | 0 | 299 rows (IB 73 cut in two) |

No row to repair, so not in the patch: `הימנוני-אינאנה-ושיריה/` (224 bullets, 271 rows), `נבואה-ומלכות/` (423, 822), `קולות-היום-יום/` (606, 632: one row per verse), `אפוס-גילגמש/`, `כתבי-לגש/`, `ספרות-החכמה-והצדיק-הסובל/`, `קינות-על-ערים/`, `סיפורי-הבריאה-המסופוטמיים/`; `סיפורי-המבול-המסופוטמיים/` has no builder (a hand-made table, 415 rows).

**A larger gap, which no patch closes.** Where the builder merges tables that were copied by hand into `project.md`, verses of the bullets never reached the index at all (distinct verses missing / in the bullets):
`חוקים-ובריתות/` 298 / 1,790; `סיפורי-הבריאה-המסופוטמיים/` 293 / 1,039; `ספרות-החכמה-והצדיק-הסובל/` 204 / 1,667; `אגדות-מלכים/` 145 / 1,106; `סיפורי-המבול-המסופוטמיים/` 145 / 156 distinct (its table has its own form, so this count is only a hint); `אפוס-גילגמש/` 119 / 1,295; `קינות-על-ערים/` 110 / 760;
`כתבי-לגש/` 83 / 811 (all in the Cylinders); `הימנונות-ותפילות-אכדיים/` 71 / 828; `קולות-היום-יום/` 1 / 425 (Qoh 5:15). Passing mentions are counted too. The texts whose tables are generated from the bullets have none of this; the cure is `generate()`, as the laments' and the wisdom corpus's newer texts have it.

## 4. Verification
- `tools/verify_all.sh .` before the first edit: only the known failures (Etana, Erra I, Maqlû).
- After the last edit, `tools/verify_all.sh 'egypt|pali|dossier|ugarit|hesiod|avesta|vedic|incant|zhou|hittite|maqlu|control'`: 19 of 20 exit 0; Maqlû fails as before (2 problems, eBL's change). `egypt_tools.py verify --strict`: 0 problems; `pali_tools.py verify all --strict`: 0.
- `check_bible_quotes.py` on the changed projects, the renderings, the rebuilt indexes and their project files: 0 problems.
- Rebuilt: the clean files of HS2, KD1, TB, PI, LD and the Dhammapada; twelve indexes with the generated tables in their `project.md`.

## 5. For the lead
1. **Apply the patch** when batch S and run 4 have finished; then rebuild those six indexes.
2. **The hand-copied tables:** decide whether to generate them from the bullets in a later round. It would replace the hand-written English comments of those rows with the bullets' Hebrew.
3. `run-5.md` still says "The great cry of the brother: Gen 27:34" (it is Isis, in joy) and that the Late Ramesside Letters have `אנשי־הצמדים`; I did not edit the run's report. Of its own list of findings I checked only what the index head also says.
4. **Lines nobody read after me:** my 7 lines of §1, and TB 11,10, PI 10, PI 30, PI 89, LD 1.15.
5. The counting script is only in the scratchpad (`batch-E/idx.py`); it could become a check in `tools/`, so that a new corpus copied from an old builder does not bring the fault back.
