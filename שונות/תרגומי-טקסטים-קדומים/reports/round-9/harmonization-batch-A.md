# Round 9 harmonization – batch A (Egyptian), 2026-12-19

Batch agent A, by the lead's delegation (`harmonization-brief.md`). Items: `finalization-plan.md` §2 "Batch A – Egyptian"
(run 4's splits inside the Egyptian corpus, its gate workarounds, and the whole-corpus `verify`'s 2 + 1 pre-existing
problems). Corpus touched: `חכמה-ובריאה-במצרים/` only (and its `egypt_tools.py`). Surveyed with the corpus's own
`egypt_tools.py lex` / `lexmap` / `data` / `grep` (the TLA lemma ids decide "same lemma") and `tools/harmonize_survey.py heb`
for the one new Hebrew (`בלען`: free in every corpus). Egyptian is non-Semitic: synonyms may share a Hebrew (§6.7
principle 1, the Round 8 batch A practice), but one lemma takes one Hebrew unless a recorded sense split, and a lemma does
not take a Hebrew the corpus gives another lemma. Counts are lines.

## A. Changes

| # | Source word | Hebrew (binding) | Survey before | Lines changed | Reason |
|---|---|---|---|---|---|
| 1 | ḫm tla116920 "the ignorant" (noun) | `בּוּר` | `בור`: WE 6,25, NU7 116.3, PH 5,9, 7,3, KP V5 (5); `בַּעַר`: AM 27.10–11, NU8 64K.21 (3) | AM 27.10 `לַבּוּר`, 27.11 `הַבּוּר`, NU8 64K.21 `כְּבוּר` (3; parses, notes, the NU8 `[היתר שער]` removed; AM, NU and PH `project.md` decision lines annotated; renderings §14.6) | the majority, and the genre's triad rḫ `ידע` / ḫm `בור` / wḫꜣ `כסיל` (§6.7, the Instructions); NU8 64K.21 is the same BD phrase as NU7 116.3 (`ꜥq.n=j m ḫm`), which already had `כבור`; `בַּעַר` is the root of the Deut 26:13 gate and needed a gate pass. AM's Prov 12:1 `בָּעַר` stays in the apparatus. The בער gate lost its ḫm licence (never licensed now) |
| 2 | ḫsf "ward off, repel" | `הָדַף` | `הדף` ≈ 45 (MK E135, SI B17/B98/B183, BD, NU2–NU10, UN, MR E51/E88/E123/E135, PH 5,12, 12,6); KH 8,1, 8,3 `מרחיק` 2; NF 28 `תדחה` 1; KP V5 `דחיית` 1 | KH 8,1, 8,3 `אינו הודף את בתו?`, NF 28 `רוח הדרום תהדוף את רוח הצפון`, KP V5 `הדיפת ניב` (4; parses, notes) | the corpus's sense split (renderings §12, §14): "punish" `ייסר` (WE, MR, PH, KG, NH) / "ward off" `הדף`; `הִרְחִיק` is dr's (renderings: "dr `הרחיק`; `הדף` stays ḫsf's"), `דחה` had no precedent. The plan's "AH `הרחיק`" is KH 8,1 / 8,3 (no ḫsf in AH) |
| 3 | jmj.t-pr tla854489 "house document, conveyance" | `שְׁטַר־בַּיִת` | NU1 17.63 `שטר־הבית` 1; PH 10,5 `צוואה` 1 | PH 10,5 `עושה הוא שטר־בית בזאת` (1; parse, note; PH `project.md` proposal 5 annotated) | one lemma; the earliest (NU1, Round 6) and the literal sense (the TLA: "Besitzübertragung per Hausurkunde"); `צוואה` narrows it to a will |
| 4 | ḥnwtj tla107390 "the Greedy One" (crocodile enemy of the gods) | `הַבַּלְעָן` | AM 8.2 `הרעבתן` 1; skn tla650002 "greedy eater" KG 1,9 `רעבתן` 1 | AM 8.2 `הוא הַבַּלְעָן של החלש` (1; parse, note; PH `project.md` note annotated) | two lemmas, one Hebrew: skn is the literal glutton (Prov 23:21 in KG's apparatus); the demon epithet moves – a "devourer" fits the crocodile; `בלען` is free in every corpus |
| 5 | qnd / qnd.t "be angry, anger" | `כַּעַס` | `כעס` AD 6.1, AN 16.4, 20.15, 22.7, 22.8 (5); `זעם` TB 3,8, MR E28 (2) | TB 3,8 `כנמר־הדרום בכעס`, MR E28 `רב־הכעס` (2; parses, notes, TB note's Gen 39:8 divergence wording) | the majority; and `זעם` is ꜣd's (NU3 72.4, NU7 130.34, 136A.14, NU9 144.12, 151.2,6, AN 15.13): moving qnd's two lines frees `זעם` for ꜣd with the fewest changes (renderings §11.12's "`זעם` is qnd.t's" annotated) |
| 6 | nšnj "rage, storm" | `רוֹגֶז` | `רוגז` ≈ 15 (SS 31, 98, NU1 17.36–37, NU3, NU5, NU6, NU7, NU9, NU10, UN7 261.9; renderings §11.12); PH 12,8 `זעם`, UN6 255.11 `זעף`, AN 23.2 `סערה` | PH 12,8 `אחרי הרוגז`, UN6 255.11 `{טטי} תשים היא רוגז`, AN 23.2 `עוזב את רוגזו` (3; parses, notes) | one lemma; the earliest and the majority; `זעף` was refused in §11.12 (Jonah 1:15 left to the apparatus), `זעם` is ꜣd's (row 5) |
| 7 | wsmw "poverty" (AN 18.10) | `עֹנִי` | AN 18.10 `במצוקה` (a gate workaround); `מצוקה` is gꜣw.t's (NH 13,1) | AN 18.10 `הבא אליך בעוני` (1; parse) | run 4's workaround undone: `בעוני` (ע) is not Deut 26:14's `בְאֹנִי` (א); the gate fixed (below) |
| 8 | ḫꜣm "kneel, bow" (AN 22.10) | `כָּרַע` | AN 22.10 `כְּרַע` (vocalized to pass the trap) | AN 22.10 `כרע לאשר הוא עושה` (1) | run 4's workaround undone: the friend / Re traps read `כרע` as כ + `רע`; the trap fixed (below) |

| 9 | sḫpr "bring into being" (creation) – the lead's ruling on "For the lead" 1 | `הִוָּה` (vocalized: unvocalized it reads as the present) | `הווה` / `מהווה`: MT 52b, 58 (the earliest), SI B262, NH 11,10, 12,4, 12,6, 13,4, PH 16,7; `חולל` for creation: NU4 79.2, NU6 78.16 (the BD binding, renderings §12) | NU4 79.2 `אשר הִוָּה את הזרע`, NU6 78.16 `אשר הִוָּה הוא` (2; parses, NU4 note; NU `project.md` row narrowed to "stir up, cause"; renderings §12 row annotated, §14.6) | the earliest and the majority; the causative of ḫpr `נִהְיָה`. `חולל` (NU2 27.2–3, 30A.3, BD 78, MR E24) / `הקים` (AH, KP) stay for "stir up, cause", `גידל` for "raise". NU4 117.3 `אני המחולל את המים` (sḫpr mw) was not in the ruling and is unchanged |

**Total: 19 `>` lines** (AM 3, NU4 1, NU6 1, NU8 1, KH 2, NF 1, KP 1, PH 2, TB 1, MR 1, UN6 1, AN 3, plus their parses and notes), the AM /
NU / PH `project.md` decision lines (annotated, not rewritten), renderings §11.12 (annotated), §9 (5 new gate tests), §14.6
(the log line), the generated `translation*.rtl.md` (rebuilt), and the per-project parallels tables and
`parallels-index.md` (regenerated by `build_parallels_index.py`, 2,250 rows).

### Gate fixes in `egypt_tools.py` (run 4's workarounds, fixed in the tool)
1. **Deut 26:14:** `בעוני` removed from the `אוני` gate (`בְאֹנִי` is spelled with א; `עֹנִי` "poverty" is another word).
2. **The Re / friend traps:** when the line's source has ḫꜣm / ksi̯ ("kneel, bow"), an unvocalized `כרע` is masked before
   the traps run (as `לשבת` is for ḥmsi̯) – it is not כ + `רע`.
3. **The refusal gate (Gen 39:8):** the verbs `מאן` / `סרב` take the imperfect prefixes `[אתינ]` (`תסרב`, `ימאן`, `אסרב`,
   `יסרבו` …) and the further pi'el forms (`מסרבת`, `סירבו`, `מיאנה` …).
4. **The root בער:** never licensed (ḫm is `בּוּר`; the ḫm licence is gone).
5. **`lexmap`:** a segment whose Hebrew quote runs on (`("מַהֵר"; כב־…)`) is read, and a multi-word segment
   (`jw=f ⟨ꜥrq⟩` – *ꜥrq* …) is assigned to the one word its italic lemma names: `lexmap 39630` now lists KH 10,4, `lexmap 266`
   KH 9,6 and 10,9.
6. **The repeated-line check:** a lacuna `[…]` in the Hebrew is ignored, as `plain_src` already drops it from the source key
   – the pre-existing NU5 132.1 / 132-2.1 difference (`לחש לתת שיסתובב הוא […]` / `… הוא`) is gone (no line changed).

### The 2 pre-existing `verify` problems (UN7 271.6 `סולם`, UN8 284.1 `נשך`)
Not content problems: as in Round 8 (batch A's Verification), the git-ignored `sources/Allen-2013-…/allen-transcription.json`
was missing on this VM, so the `{אלן}` lines had no licence text. `python3 -I -B egypt_tools.py allen-convert` regenerated it
from the PDF (842 spells) and both errors went. No line changed.

## B. Kept, with reasons

| Source words | Hebrew | Reason |
|---|---|---|
| nḥm | `הִצִּיל` "save" / `נָטַל` "take away" | a recorded sense split (renderings §11, BD 125 and §12: "nḥm `נטל` / 'save' `הציל`"); the two senses are opposite in Hebrew and in the TLA's glosses ("retten" / "wegnehmen") |
| wṯs | `הֵרִים` (UN3 214.11, lift) / `פֵּאֵר` (NH 14,9, "extol" the Ennead) / `הִכְרִיז` (wṯs jb "disclose the heart", AD Dx+4.7, AN 15.2, 20.7) / `הִלְשִׁין` (wṯs.t "denunciation", WE 12,16, 12,23) / `נשיאת־` (NU9 137A.28, a name) | four senses of one verb (lift → extol → make public → denounce); each Hebrew is used for its sense only and none is another lemma's (`רומם` is sqꜣi̯'s, so "extol" does not move there) |
| hꜣd | `פָּלַשׁ` (AM 7.15, 8.9: trespass on a boundary, Prov 23:10) / `הִפְרִיז` (AN 17.6, "overdo" drinking; the TLA "sich übernehmen") | a recorded sense split (AN 17.6 note); "trespass on beer" is no Hebrew |
| zni̯ | `חָרַג` (KG 1,8: "do not transgress what is set") / `חָלַף` (AN 16.14 "when she passes by"; SS 124 `עבר`) | a recorded sense split (AN 16.14 note) |
| ky-ḏd | `נוסח אחר:` (HC, BD: a scribal variant) / `במלים אחרות` (AN 17.5: "that is to say") | a split by function: in BD the phrase introduces another reading; in Any it glosses the same sentence (AN 17.5 note) |
| dwꜣ.t "abyss" tla854583 / dwꜣ.t "netherworld" | `מעמקים` (AD Dx+7.6, AN 21.9) / `הַדּוּאַת` | two lemmas (the TLA: "Abgrund" vs the Duat); AD and AN, the same sentence in two papyri, already agree. Not a split |
| nḏnḏ | `התייעץ` (PH 5,8: nḏnḏ … ḥnꜥ X "take counsel with"; SI B113 `התדיין`, NU9 145.33 `היוועצות`) / `שאל` (nḏnḏ X "ask X": AM 11.19, AD Dx+3.6, Dx+5.5, AN) | a split by construction: PH 5,8's object follows in 5,9 with ḥnꜥ ("with the ignorant as with the knower"), which `שאל` cannot take |
| ꜣd / ḏnd (dndn) | both `זעם` / `זועם` | a synonym pair (as mꜣj / rw `אריה`, Round 8), never in one line; after rows 5–6 no third lemma shares `זעם` |
| skn "greedy eater" | `רַעַבְתָּן` (KG 1,9) | stays; ḥnwtj moved (row 4). skn tla146840 "lust" (PH 9,13 `תאווה`) is another lemma |
| sḫpr (superseded by row A9, the lead's ruling) | by sense: "bring into being" `הִוָּה` (MT 52b, 58, SI B262, NH 11,10, 12,4, 12,6, 13,4, PH 16,7) / `חולל` (BD binding, renderings §12: NU2 27.2–3, 30A.3, NU4 79.2, NU6 78.16, BD 78, MR E24); "set up, cause (enmity, a plot)" `הקים` (AH 1,5–1,6, 3,6, KP V5; §14.5.4); "raise (a child)" `גידל` (TB 3,10, PH 7,7); AM 14.9 `קידם`, SS 55 `הצתי` (fire) | too wide for this batch: one sub-split is real inside one sense – "bring into being" is `הווה` in MT (the earliest) and the Instructions but `חולל` in BD (its own binding) – see "For the lead" |

## Verification
- `python3 -I -B חכמה-ובריאה-במצרים/egypt_tools.py allen-convert`: `allen-transcription.json: 842 spells` (the local, git-ignored
  Allen file; it removed the two pre-existing UN7 / UN8 errors).
- `python3 -I -B חכמה-ובריאה-במצרים/egypt_tools.py build AM TB NU8 MR UN6 PH KH AN NF KP` (and `build AM` again after a note
  change): every `translation-<KEY>.rtl.md` and project `translation.rtl.md` of the ten keys rebuilt; equal to annotated.
- `python3 -I -B חכמה-ובריאה-במצרים/build_parallels_index.py`: the per-project parallels tables and `parallels-index.md` (2,250
  rows) regenerated.
- `python3 -I -B חכמה-ובריאה-במצרים/egypt_tools.py verify --strict` (every key, 43 keys): **exit 0, 0 problems, 0 repeated-line
  differences** (before: 2 problems + 1 repeated-line difference); `MK: 7 line(s) shared with the dossier's MK checked`,
  `WE: 27 … the dossier's WC`, `MR: 9 … project 2's MK`.
- `python3 -I -B חכמה-ובריאה-במצרים/egypt_tools.py selftest`: **59 lines, 0 failures** (54 before + 5 new tests in renderings §9:
  AN 18.10 `בעוני` ok, AN 18.10 `תסרב` err, AN 22.10 `כרע` ok, AN 22.10 unvocalized `רע` err, NU8 64K.21 `כבער` err).
- `python3 -I -B חכמה-ובריאה-במצרים/egypt_tools.py lexmap 39630` / `lexmap 266`: now list KH 10,4 and KH 9,6, 10,9.
- `python3 -I tools/check_bible_quotes.py` over every `.md` of projects 1, 4, 6, 9, 10, 11, 12, 13, 14, 15 (124 files),
  `parallels-index.md` and `renderings.md`: **0 problems** (a first run flagged my own AM 27.10 note, where a backticked
  `בַּעַר` before "משלי יב:א" was read as a quotation; the note was reworded).
- `python3 -I tools/harmonize_survey.py heb 'בלען' --src …`: no entry in any corpus.
- After the sḫpr ruling: `egypt_tools.py build NU4 NU6`, `build_parallels_index.py` (2,250 rows), `verify --strict` (whole
  corpus) exit 0, 0 problems, 0 repeated-line differences; `selftest` 59 / 0 failures; `check_bible_quotes.py` on every `.md`
  of project 6, `renderings.md`, `parallels-index.md`: 0 problems.
- No git command was run; no shared file (guidelines, STATUS, history, tools.md) was edited; no other corpus was touched.

## For the lead
1. **(Ruled and applied: row A9.)** **sḫpr "bring into being":** MT (the earliest), SI, NH and PH 16,7 say `הִוָּה` / `מְהַוֶּה` (5–8 lines, the
   causative of ḫpr `נִהְיָה`); the Book of the Dead binds `חולל` (renderings §12; NU2 27.2–3, 30A.3, NU4 79.2, NU6 78.16, BD
   78, and MR E24 for "cause strife"). My recommendation: `הִוָּה` for creation (NU4 79.2, NU6 78.16: 2 lines move), `חולל`
   kept for "stir up, bring about" (NU2 27.2–3, 30A.3, BD 78, MR E24) beside the Instructions' `הקים` (AH, KP) – or one of
   `חולל` / `הקים` for both. Not applied: it overrides a corpus binding.
2. **Layout modules:** the rebuilt `translation.rtl.md` of projects 1 (AM), 4 (TB), 6 (NU8), 9 (MR) and 10 (UN6) no longer
   match their `translation.rtl.layout.ts` `SOURCE_MD5` (MR's was already stale before this batch). A layout session's work.
3. **The Allen file** (`sources/Allen-2013-…/allen-transcription.json`) is git-ignored and was missing again on this VM: the
   two UN7 / UN8 "problems" of run 4's report were this, not content. `sources_sync.py fetch` (or the VM setup) could run
   `egypt_tools.py allen-convert` after the PDF is restored.
4. No item reached another corpus. `check_bible_quotes.py` reading Ben Sira as Genesis (run 4's note) was not looked at.
