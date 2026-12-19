# Cross-corpus harmonization after Round 9 (2026-12-19; the lead, by the user's delegation)

Principle (as in the passes of 2026-10-21, 10-23, 10-30, 11-02, 11-09, 11-13 and 11-15, guidelines §6.7): one Hebrew per
source word across the corpora; the majority / earliest corpus wins unless the cognate rule, a fixed formula, a
reservation or a recorded reason decides; across languages the principles of 2026-10-30, 2026-11-02 and 2026-11-09.
The items are the "Cross-corpus splits left for the lead" of `reports/round-9/run-1.md` … `run-6.md`
(`reports/round-9/finalization-plan.md` §2). Applied in range A by three agents **one after another** (range A allows one
agent; brief: `reports/round-9/harmonization-brief.md`); the lead committed each batch.

**The lead's rulings on the items the batches left open:** Egyptian sḫpr "bring into being" (creation) `הִוָּה` (the
earliest, MT, and the majority) – NU4 79.2, NU6 78.16 moved; `חולל` / `הקים` stay for "stir up, cause" (NU4 117.3, the
waters made to flow, keeps `חולל`); Akk. *ḫaṭṭu* in the love songs (14 o.3′, o.15′) keeps `חֹטֶר`: *ḫaṭṭu* is the
Hebrew word's cognate, so the split with *perʾu*'s `חֹטֶר` (Isa 11:1's "shoot") is recorded, not aligned; batch B's
other open items (*unken* `מועצה` / `קהל` in Enki and the World Order and Gudea; EE IV 29 *palû* `תקופת מלוכה`;
*ki-ur₃* / *šubtum* `מאורה`) are recorded only; batch C's left-open pairs (KSU4's triad, tejas / varcas, ásta /
sadhástha, sápti / átya, citta, śarīra / deha) are recorded for the next Vedic run.

**Totals:** batch A (Egyptian) 9 rows changed, 19 `>` lines; batch B (Sumerian, Akkadian, Ugaritic, Aramaic) 5 rows,
78 `>` lines in 8 corpora; batch C (Vedic) 13 rows, 72 `>` lines (with two corpus rules: no `נא` with a 3rd-person
imperative; √yā by direction – `בא` / `הלך` / `נסע`). Every verifier afterwards: 60 runs, 55 pass; the 5 failures are
not lines of this pass (three eBL editions changed since our copy: Etana OB, Erra I, Maqlû RT; and the Avestan prayers
Y 27.13–15, whose TITUS base is unreachable) – `reports/round-9/final.md`.


## Batch A – Egyptian

Batch agent A, by the lead's delegation (`harmonization-brief.md`). Items: `finalization-plan.md` §2 "Batch A – Egyptian"
(run 4's splits inside the Egyptian corpus, its gate workarounds, and the whole-corpus `verify`'s 2 + 1 pre-existing
problems). Corpus touched: `חכמה-ובריאה-במצרים/` only (and its `egypt_tools.py`). Surveyed with the corpus's own
`egypt_tools.py lex` / `lexmap` / `data` / `grep` (the TLA lemma ids decide "same lemma") and `tools/harmonize_survey.py heb`
for the one new Hebrew (`בלען`: free in every corpus). Egyptian is non-Semitic: synonyms may share a Hebrew (§6.7
principle 1, the Round 8 batch A practice), but one lemma takes one Hebrew unless a recorded sense split, and a lemma does
not take a Hebrew the corpus gives another lemma. Counts are lines.

### A. Changes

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

#### Gate fixes in `egypt_tools.py` (run 4's workarounds, fixed in the tool)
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

#### The 2 pre-existing `verify` problems (UN7 271.6 `סולם`, UN8 284.1 `נשך`)
Not content problems: as in Round 8 (batch A's Verification), the git-ignored `sources/Allen-2013-…/allen-transcription.json`
was missing on this VM, so the `{אלן}` lines had no licence text. `python3 -I -B egypt_tools.py allen-convert` regenerated it
from the PDF (842 spells) and both errors went. No line changed.

### B. Kept, with reasons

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

### Verification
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

### For the lead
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

## Batch B – Sumerian, Akkadian, Ugaritic, Aramaic

Items: `finalization-plan.md` §2, "Batch B" (from `run-2.md` – the Ur III kingship texts –, `run-5.md` – Ugarit –, and
`run-6.md` – Imperial Aramaic). Principles as in `harmonization--2026-11-15.md` and guidelines §6.7: one Hebrew per source
word across the corpora; the majority / earliest corpus wins unless the cognate rule, a fixed formula or a recorded reason
decides; the cross-language principles of 2026-10-30, rule (2) of 2026-11-02, the rule of 2026-11-09. Surveyed both ways
with `tools/harmonize_survey.py` (`parse` / `src` on the lemma, `words`, `heb` with `--src` on each candidate Hebrew).
Edits by a scratch helper (`scratchpad/batch-B/rep.py`: a regex replacement that prints every changed line before it is
written) and exact string replacements; every changed line was read. Every corpus touched has a
"2026-12-19 harmonization (after Round 9)" line in its `renderings.md`.

### A. Changes

| # | Source word | Hebrew (binding) | Survey before | Lines changed | Reason |
|---|---|---|---|---|---|
| 1 | Sum. *nam-lugal* (and Akk. *šarrūtu* in AK) | `מַלְכוּת` | `מלכות`: the canon (10), the Šulgi hymns (14), LI, LU (laws), LE, Enmerkar, Lugalbanda, the Bilgameš HA, the creation corpus (EWO, Eden ×2, Summer & Winter ×2), Ziusudra (3), proverbs, KL's own formula `מלכותה לY הובלה` (21), the flood corpus's renderings row `כַּאֲשֶׁר יָרְדָה הַמַּלְכוּת מִן הַשָּׁמַיִם`; Akk. *šarrūtu* `מלכות` in every Akkadian project that has it (15 projects; the one exception, AK RB.28 / RA.o16, is row 1's) (Etana `מלכות … מן השמים ירדה`). `מלוכה`: KL 1, 2, 41, 42, 427, RL 9; the flood references (12); laments LU 123, CA 6, 67, 68, 83, LSU (10); Gudea A.xi.4, B.xiv.8; DB E14; AK RA.o16, RB.28 (*ana šarrūtim*) | KL 1, 41 `כאשר המלכות ירדה מן השמים,`, 2 `המלכות הייתה בְּאֶרִידוּ.`, 42 `… בְּכִישׁ.`, 427 `[ערים] שבהן עשו מלכות.`; RL 9 `המלכות, כתר העיר,`; flood references (= KL / RL excerpts) 1, 2, 41, 42, 9, Dyn. Chron. BM 35572 4′, 5′, 14′, 15′ (`[... את המלכו]ת`), 16′, 18′, K 11261 15′; LU 123 `בית מלכותי`; CA 6 `אדנות ומלכות`, 67, 68, 83; LSU 17, 19, 28, 53, 99, 366 `לאוּר אכן ניתנה מלכות`, 368, 369 `מלכותה`, 452, 514 `מלכותך`; Gudea A.xi.4 `בית מלכותי`, B.xiv.8; DB E14; AK RA.o16 `למלכות נשאוהו`, RB.28 `נשאו למלכות` (+ the notes, the KL / RL / CA / LSU intros, the renderings rows of the lament corpus, LU, CA, LSU, Gudea, the flood references, the kings §14 KL formula row; the flood corpus's parallels row 10:8–10) – **38 lines** | one Hebrew per source word: the majority (≈ 60 against 38, and KL itself was split), Akk. *šarrūtu*'s Hebrew (the default that a Sumerian word takes its Akkadian equivalent's, §5.2 – no cognate is at stake), the flood corpus's own binding row. Both are biblical (`מְלוּכָה` 1 Sam 10:16; `מַלְכוּת` Esth, Dan); RB's note had kept `מלוכה` for "the phrase" – `נשא למלכות` reads as well |
| 2 | Sum. *unken* | `אֲסֵפָה` | `אספה`: Enmerkar (1, 7), Lugalbanda (5, 6), RL 197, the Bilgameš poems ×2, the canon; Akk. *puḫrum* `אספה` everywhere (EST, prophecies, EE, Nergal …); `כינוס`: Šulgi B, C, D, X, UN (6, run 2) | SHB 223 `האספה אשר שַׂמְתִּי`, SHC A60 `מן האספה`, SHD 394 `מלך החיוּת של אספתך – תהי!`, SHX 51 `באספה – המליצה שלך אני;`, UN 33 `[עֲדִי האספה]`, 34 `[עֲדִי] האספה` (+ notes) – **6 lines** | majority and earliest, and *puḫrum*'s Hebrew. Run 2 had kept `כינוס` so that *unken* (SHB 223) and the loan *pu-uḫ₂-ru-um* (SHB 226, SHC A57) differ, believing `אספה` in Lugalbanda / Enmerkar to be *puḫrum*'s – it is *unken*'s there. The loan takes its source word's Hebrew (principle (2) of 2026-10-30), so both are `אספה` |
| 3 | Sum. *šukur* / *ĝiš-gid₂-da* | *šukur* `חֲנִית`; *ĝiš-gid₂-da* `רֹמַח` | *ĝiš-gid₂-da* `רומח`: the canon EB 43, 102 (binding row), Šulgi B 138, C B12, B42, D 177, X 120, UN 92, S.C25 (9) / `חנית`: LU 220, LZ 319, 385 (3). *šukur* `חנית`: Šulgi B 34, 65, 339 / `רומח`: proverbs c2 A181, A194, c3 A52, Bilgameš HB 72; Akk. loan *šukurru* `רמח`: ZL i8, i10, i28, i30, iii21 | proverbs c2 A181 `בשכונה – חנית נועץ (בו) ונועץ!"`, A194 `הכלב יורד, החנית יורדת – …`, c3 A52 `את החנית הניח – …`; HB 72 `זוהר […] – כחנית – *נעץ*;`; ZL i8 `[הבחור, פותח] החנית`, i10 `פותח החנית`, i28 `שבר את חנית האויב.`, i30 `שובר חנית האויב,`, iii21 `חרבות, חניתות;`; LU 220 `האיש שהרומח מחץ אותו – …`; LZ 319, 385 `את רומחי – ביום הזה – תישא;` (+ notes; the LU renderings row) – **12 lines** | two Sumerian words, two Hebrew words. *ĝiš-gid₂-da* `רומח` is the canon's binding row and the majority; *šukur* then takes `חנית` (Šulgi B, the text that has both side by side) – the cheaper and the principled of the two ways (the other: 12 lines and the canon's row reversed). The Akkadian *šukurru* is the Sumerian word's loan and takes its Hebrew (principle (2)); ZL's note already cited `וְקִצֵּץ חֲנִית` (Ps 46:10), now exact. LZ's Ps 46:10 apparatus stays ([equivalent], a motif) |
| 4 | Sum. *mitum* | `מִתּוּם` (transcribed) | `מִתּוּם`: Šulgi D 158, 190, E 196, X 62, UN 88, S.C21, S.C25 (7); `מִיטוּם`: Gudea B.vii.14, B.vii.24, B.xiii.23, LC 20, 456 (5); `מֵפִיץ`: LU 222, LSU 139, 256 (3) | Gudea B.vii.14 `את המִתּוּם`, B.vii.24, B.xiii.23; LC 20 `את המִתּוּם שָׂם;`, 456; LU 222 `האיש שכלה במִתּוּם – …`; LSU 139 `אנליל את דּוּר־אַן־כִּי במִתּוּם הכה.`, 256 `את המִתּוּם על מתניו שָׂם.` (+ notes; Gudea and LU renderings rows) – **8 lines** | a weapon with no Hebrew name: transcribed (12 of 15 lines). The spelling follows the transcription rule (*t* → `ת`; `ט` is for *ṭ*: run 2's SH3 review), as `תִּידְנוּם` in the same LSU line. `מֵפִיץ` (Prov 25:18, printed) sat beside *šita₂* `מַפֵּץ` (creation, canon, Gudea, Šulgi): one root for two weapons |
| 5 | Ninsumun / Ninsun (the goddess) | `נִינְסוּן` in both languages | `נינסון`: the Akkadian epic (12+), the Bilgameš poems (22), GEN, the LU prologue (laws) – the Gilgameš corpus's "one name in both languages" (netherworld renderings: Gilgameš, Ninsun); `נינסומון`: the canon SA 7, Šulgi B, C, D, X (6), UN (4), Gudea, the Hoe, LSU (14; run 2 and earlier Sumerian projects) | SHB 7 `אל החזק, בן נינסון,`, 112, 184, SHC B94, SHD 41, SHX 47; UN 16, 63, 178, S.A6; Gudea B.xxiii.19; Hoe 78; LSU 219A; SA 7 `בן ילוד נינסון אני;` (+ every note, names list and intro; the name rows of the kings §14.1, the canon, Eden, Gudea, LSU) – **14 lines** | the majority in the Sumerian texts themselves (24 : 14) and the earliest corpus's recorded rule (the Gilgameš corpus renders the Sumerian Bilgames as `גִּלְגָּמֶשׁ` and Ninsumun as `נִינְסוּן`). The OB epic's case-ending forms `נִינְסוּנָּה` / `נִינְסוּמוּנָה` (Gilgameš OB II, Harmal₂ 42) are the Gilgameš corpus's own spellings of its manuscripts, untouched |

**Total: 78 `>` lines in 29 annotated files (8 corpora).** Rebuilt: see Verification.

### B. Kept / recorded, with reasons

| Source words | Hebrew | Reason |
|---|---|---|
| canon *ra* / *sag₃* | both `הכה` (*ra* also `מחץ`, LU 220) | two Sumerian "strike" verbs; `הכה` is the generic Hebrew and no cognate is at stake. Kept by sense (run 2) |
| canon *tud* / *ugu* | both `ילד` | *ugu* / *ugu₄* "beget, bear" is the same act as *tud*; Hebrew has one verb |
| *tillug* / *am-si* | both `פיל` | one animal; Hebrew has one word (as *u₃-sumun₂* / *immal₂* `פרת־הבר`, 2026-11-15) |
| *uš₂* / *u₃-mun* | both `דם` | synonyms "blood"; Hebrew has one word |
| *ki-ur₃* / *šubtum* | both `מאורה` (the Šulgi hymns' "den" of the snake) | run 2's sense choice for the animal's lair; *šubtu* elsewhere `מִשְׁכָּן` / `מוֹשָׁב` by text (2026-10-30). Recorded; a lead's look if *šubtum* is to be tied to one of those |
| Aram. *ḥṭr* / Akk. *perʾu* | both `חֹטֶר` | not a cognate lent to a non-cognate equivalent: *ḥṭr* is "rod" (Prov 14:3's sense), *perʾu* "shoot, offspring" (Isa 11:1's sense, the 2026-11-15 ruling); one Hebrew word in its two biblical senses for two words of different meaning. Kept (1 Aramaic line, 6 Akkadian) |
| `עִזְקָה` (*ʿzqh*) / `חוֹתָם` | both stay | *ʿzqh* "signet ring" keeps its Mishnaic cognate ★; `חוֹתָם` is Eg. ḫtm's (the loanword's source) and the natural word for Sum. *kišib* / Akk. *kunukku* (Šulgi, UN, Gudea, Etana, EST) – Hebrew has no other common word (principle (2) of 2026-10-30) |
| Ugar. *mḫṣ* Gt / Vedic | both `נאבק` | non-cognate; the Vedic words are non-Semitic (principle (1) of 2026-10-30). Recorded |
| the letter address | `אל X אמור:` | one formula across languages (Ugaritic letters, the Sumerian / Akkadian letters of `קולות-היום-יום/`): recorded in both corpora's renderings – change them together |
| Ugar. *sglt* / Akk. *sikiltu* | `סְגוּלָּה` (Ugarit 2.39:7, 12) / `סגולה` (LH 1633′) | the same word, consistent; the vocalization follows each file. Recorded |
| the flood references' layout | – | `6-אזכורי-המבול/translation.rtl.layout.ts`'s `SOURCE_MD5` was already obsolete (run 2) and is again after row 1: a layout session's work (recorded only) |
| Enūma eliš IV 29 *palû* | `תקופת מלוכה` | *palû* "reign, term", not *nam-lugal* / *šarrūtu*: outside row 1. The phrase now stands alone with `מלוכה`; a lead's look (`תקופת מלכות` would match LSU 368 *bal nam-lugal-la*) |

### Verification

- Builds: `ur3_tools.py build 12`, `13`, `14` (14 and 12 twice, after the intro edits; "KL / RL excerpt in the flood references:
  OK"); `kings_tools.py build LC`, `LZ`; `lament_tools.py build LU`, `CA`, `LSU` (CA, LSU twice); `temple_tools.py build GU`;
  `canon_tools.py build`; `kol_tools.py build PROV` ("verify: OK"); `bilgames_tools.py build`; Eden `build_translation.py`
  (after `translation-4-Hoe.rtl.md`, a hand-kept per-text file checked by `verify.py`, was aligned). The flood references
  (`6-אזכורי-המבול/`) have **no build tool**: `translation.rtl.md` was changed with the same replacement, and a script
  confirmed every one of the 294 `>` lines of `annotated.rtl.md` occurs verbatim in it.
  AK and RE: see below.
- `build_parallels_index.py` re-run in אגדות-מלכים (1033 rows), קינות-על-ערים (475), בניין-המקדש (561), קנון-בית-הטבלה
  (298), קולות-היום-יום (527), אפוס-גילגמש (2051); the flood corpus's index row 10:8–10 edited by hand (no generator).
- Verifiers, `--strict`, exit 0: `ur3_tools.py verify all` (SHB … UN, KL, RL, both flood excerpts OK); `kings_tools.py verify
  LC`, `LZ`; `lament_tools.py verify LU`, `CA`, `LSU`; `temple_tools.py verify GU`; `canon_tools.py verify all`; `kol_tools.py
  verify PROV`; `bilgames_tools.py verify all`; Eden `verify.py` (takes no `--strict`; all seven texts OK); `aramaic_tools.py
  verify --strict` (0 problems; renderings only touched).
- `python3 -I tools/check_bible_quotes.py` on the 74 changed `.md` files of the batch's corpora (annotated, translations,
  intros, renderings, parallels indexes) + the Ugaritic, Aramaic and laws renderings: **0 problem(s)**. Prov 25:18 (LU 222's
  and LSU 139's notes) printed from `../../תנך-מנוקד/` before the notes were rewritten.
- After the background fetch (pid 1634) ended: `ugarit_tools.py verify --strict` exit 0 (problems: 0; 14 repeated-line
  differences, pre-existing; renderings only touched). `kings_tools.py build AK` / `build RE` **wrote** both
  `translation.rtl.md` files (532 / 321 lines), but their verify step – and `kings_tools.py verify AK|RE --strict` – **cannot
  run on this VM**: the SEAL `base.tsv` files of the Akkade legends and the royal epics (Sargon-Conquering-Hero, Zimri-Lim-Epic
  and eight more) are `adhoc` sources that `sources_sync.py fetch` does not restore (`status`: "1 of 1 files missing"). In
  their place a script confirmed that every `>` line of both projects (532, 321) is in its rebuilt translation verbatim and no
  old string (`מלוכה`, `רמח`, `רֹמַח`) is left. The changed lines there (RA.o16, RB.28; ZL i8, i10, i28, i30, iii21) carry
  no reserved word. **For the lead:** run `kings_tools.py verify AK --strict` and `RE --strict` where SEAL is present.

### For the lead

1. **Inside the Akkadian corpora:** *ḫaṭṭu* (the cognate of `חֹטֶר`) is `שַׁרְבִיט` (EE, Etana, Gilgameš, LH, Erra, the Šamaš
   Hymn) / `מַקֵּל` (MAL, Maqlû) by sense, but `חֹטֶר` [cognate, Isa 11:1] in the love songs 14 o.3′, o.15′ – where it meets
   *perʾu*'s `חֹטֶר`. Not changed (the love songs' translator tagged it deliberately); align to `שרביט` (2 lines) or record.
2. Sum. *unken* has two more Hebrews outside the listed split: `מועצה` (Enki and the World Order 2, the Eden texts 1; EE's
   *ukkinnu* `מועצה` ×4 is Akkadian) and `קהל` (Gudea 1). Not changed: `מועצה` may be *ukkin*'s "council" sense; a lead's
   look.
3. Enūma eliš IV 29 *palû* `תקופת מלוכה` (B): the only `מלוכה` left in the Mesopotamian `>` lines.
4. *ki-ur₃* / *šubtum* `מאורה` (B): if *šubtum* is to be tied to `מִשְׁכָּן` / `מוֹשָׁב`, a ruling.
5. The flood references' `translation.rtl.layout.ts` `SOURCE_MD5` is obsolete (recorded only).
6. `kings_tools.py verify AK|RE --strict` not run (SEAL adhoc `base.tsv` missing on this VM): see Verification.
7. Process: no git command of any kind was run; the shared files (guidelines, STATUS, history, tools.md) are untouched; the
   §6.7 line ("Cross-corpus harmonization after Round 9") is the lead's. Decision-log paragraphs (project.md, renderings
   coordinator lines such as kings §14's "Ninsumun = `נִינְסוּמוּן`", "*mitum* `מִתּוּם`", the SH1 weapon line) are history
   and were left as written; each is superseded by the new renderings line.

## Batch C – Vedic

Items: `finalization-plan.md` §2, "Batch C – Vedic" (from `run-1.md` – Rigveda Books 7 / 2 against Book 3 – and `run-3.md`
– the Upaniṣads and AB 7–8). Principle as in `harmonization--2026-11-13.md` and the Round 8 batch C: one Hebrew per source
word; inside the Vedic corpus the lemma's corpus majority wins (Book 7 / the Rigveda is the earliest and the majority),
unless a recorded rule, a quoted verse or a collision decides; a different lemma or a real sense keeps its own Hebrew.
The corpus writes the lemma plain in the פירוק bullet, so the survey was by segment (a scratch script,
`batch-C/vs.py`, over every `annotated*.md` of `הוודה-והאווסטה/`: `` `form` – lemma "gloss" … ("Hebrew") ``), both
ways; `tools/harmonize_survey.py src / parse / heb` for the Upaniṣads (whose bullets often give no lemma) and for
collisions. No Vedic–Avestan cognate pair was touched: `האווסטה/` not edited.

### A. Changes

| # | Source word | Hebrew (binding) | Survey before | Lines changed | Reason |
|---|---|---|---|---|---|
| 1 | Skt √*yā* 2 "implore" (*ī́mahe*, *iyāná*, *īyate*) | `הִתְחַנֵּן` | Book 7 `התחנן` 9 (7.7.7a, 8.7a, 16.4d, 17.7b, 38.6b, 52.3b, 54.1c, 58.5d, 81.4c), `ביקש` 6; Book 2 `התחנן` 5 / 5; Book 3 `התחנן` 11 / 11. `ביקש` is √*iṣ* 2's ("three verbs of asking", §11.20) | `7-…/annotated-RV7.25` 5b `מתחננים לאִינְדְּרָה על עוז שהאֵלִים ממריצים;`; RV7.29 1d `… כשמתחננים לך.`; RV7.32 5a `ישמע (הוא); אל בעל־האוזן־השומעת מתחננים (על) טובות;`; RV7.91 2c `… השבח הטוב, המתחנן אליכם,`; RV7.94 9b `אשר עליו, של סוסים, אנו מתחננים לכם –`; RV7.95 4c `שמתחננים אליה נעוצי־הברכיים, ראויי־הקידה,` (+ פירוק, notes) – 6 lines | the majority of every book and run 1's proposal; the binding row of Book 7 (`project.md` part 5) already said `התחנן`. The passive / passive-sense middle (7.32.5a, 7.95.4c) is made active: `התחנן` has no passive. 7.39.2b `ממהרים (?)` (lemmatized √*yā* 2, "hasten") kept by sense |
| 2 | Skt √*jñā* "know, recognize" | `הִכִּיר` | the Rigveda `הכיר` ≈ 18 (Book 3 14, 7.44.4b, 7.54.1a …); `ידע` 2 (2.3.10c, 2.10.6a). `ידע` is √*vid*'s | RV2.3 10c `… ינהיג, המכיר (את הדרך),`; RV2.10 6a `יכיר נא את חלקו, המתעזז, לפי המבחר;` – 2 lines | the majority; the collision with √*vid*. (7.76.5b `מסכימים`, *sám* √*jñā*, kept by sense) |
| 3 | Skt *iḷás / iḷā́yās padé* (*padá*) | `בְּעִקְּבוֹת הָרְוָיָה` | Book 3 `בעקבות הרוויה` 2 (3.23.4b, 3.29.4a; renderings §5.7 row); Book 2 `במדרך הרוויה` 1 | RV2.10 1b `בעקבות הרוויה, כאשר הוצת בידי מָנוּ,` (+ פירוק, note) – 1 line | a fixed formula with a recorded rendering (§5.7: the cow-goddess's track). *padá* itself stays split by sense – section B |
| 4 | Skt √*vr̥* 1 "hold back" | `חָסַם` | `חסם` 4 (2.24.5b, 3.32.9d, 16b, 3.34.3a; *vr̥trá* `החוסם`); `עצר` 1 (7.32.16d) | RV7.32 16d `אין חוסמים אותך בפרות.` – 1 line | the majority; Vr̥tra's name is "the obstructor" |
| 5 | Skt *agrū́* "unmarried girl" | `רַוָּקָה` | Book 3 `הרווקות` (3.29.13c); Book 7 `כצעירות` (7.2.5d). `צעירה` is *yuvatí*'s (Round 8 batch C, #3) | RV7.2 5d `כרווקות בכנסים – קישטו (אותן).` – 1 line | the collision with *yuvatí*; Grassmann "unvermählt" |
| 6 | Skt √*vañc* "move crookedly" | `הִתְפַּתֵּל` | Book 3 `התפתל` 3 (3.6.1a, 2d, 3.39.1a); Book 7 `סטו` 1 (7.21.3c) | RV7.21 3c `מפניך התפתלו, כרוכבי־מרכבה, הזרמים;` – 1 line | the majority (Grassmann "sich krümmen"); the rivers wind away like chariots. SVU 4.3b `מתנודד` (an old man tottering on a staff) kept by sense |
| 7 | Skt *vástra* "garment, cover" | `בֶּגֶד` | `בגדים` 1 (3.39.2c), `בשמיכות` 1 (2.14.3d, horse-cloths in a simile) | RV2.14 3d `… כמו את (הסוסות) המהירות בבגדים!` – 1 line | one Hebrew per word; `בגד` is any cover (the note says horse-cloths) |
| 8 | Skt √*yā* 1 "go" | toward `בָּא`, away / along `הָלַךְ`, travel by chariot or steeds `נָסַע` | Book 7: `בא` the precedent (≈ 60, also with a chariot: 7.91.5b `במרכבה אחת בואו הנה`), `הלך` 7.9.5a, 74.6a, 83.1b, 95.1c, 98.1d, `נסע` 7.75.6c, 78.2c (§11.20); Book 3 by direction; Book 2 `נסע` 5 + `אסע` 2.27.16c | RV2.39 3d `הנה בואו – כשני רוכבי־מרכבה – יכולים!`; RV2.41 7b `עשיר־בסוסים – בואו, אַשְׁוִינִים –` – 2 lines | the rule by direction (Book 3's record, Book 7's practice). Book 2's other `נסע` lines (2.1.6c, 2.27.12c, 2.27.16c, 2.38.3a) are travel by chariot / steeds along a way, as Book 7's two: kept, and the rule now names `נסע` (renderings §11.45) |
| 9 | the 3rd-person imperative (Hebrew jussive) | **without `נא`**; niqqud where the bare form reads as a past | without `נא` ≈ 300 (Book 7 186, Book 3 61, RV 10 38, Book 2 12, AB 52, TU 8 …); with `נא` 48 (Book 2 26, Book 7 19 incl. the Āprī 7.2 = 3.4 copies, AB8 1) | 48 lines: RV 7.1.10b, 14a, 18c; 7.2.6d, 8d, 11d; 3.4.8d, 11d (the copies, kept identical); 7.3.10c; 7.4.2a, 8d, 10c; 7.20.10c; 7.21.9c, 10c; 7.22.9c; 7.23.6c; 7.25.3b; 7.28.1b; 7.97.3c, 4a; 2.2.5a; 2.3.1d, 2d, 5a, 5c, 8d, 9c, 9d, 10c; 2.4.2c; 2.5.7b; 2.11.15a; 2.20.3b; 2.23.6d; 2.28.1b; 2.33.1a; 2.34.12b, 15d; 2.37.3a, 4d; 2.40.4d, 6a, 6b, 6c; 2.41.20c, 21b; AB 8.19.1a (`יִצְקוּ` ×6 in the line). Niqqud: `יֵשֵׁב` (7.97.4a), `יֵשְׁבוּ` (7.2.8d, 3.4.8d, 2.41.21b), `יִצְקוּ` (AB 8.19.1a) | the plan's item; one corpus rule by the majority, applied mechanically (a script over the פירוק segments marked ציווי … 3, removing `נא` from the segment and the `>` line). The one reason for `נא` (R2's AB 8.19.1a: bare `יצקו` read as a past) is met by niqqud, as the corpus already does (`בּוֹאוּ`, `הַכֵּר`). The rule covers the imperative only: `נא` stays with the optative / precative / 1st person (7.88.4c, 2.10.6a, 7.94.9c) and MBh 3.185.25c `שמע נא` (a 2nd-person Hebrew for *śrūyatām*) |
| 10 | Skt *araṇí* "fire-drill stick" | `עֵץ־הַשִּׁפְשׁוּף` (dual `עצי־השפשוף`) | RV `עצי־השפשוף` 2 (7.1.1a, 3.29.2a; §5.7); KU2 4.8a `מקלות האש` (the Kaṭha quotes RV 3.29.2); SVU 1.14a `מקל־האש`, 1.15a `מקלות־האש`; AB 7.7.4b `עצי־ההצתה` – which is KSU1's *samidh* "fuel sticks" | KU2 4.8a `יודע־הנולדים, המונח בשני עצי־השפשוף, …`; SVU 1.14a `… לעץ־השפשוף (התחתון), ואת צליל־האוֹם – לעץ־השפשוף העליון,`; SVU 1.15a `… וכאש בעצי־השפשוף –`; AB7.1-12 7.4b `יעלה (אותן) יחד על עצי־השפשוף, …` (+ פירוק, notes) – 4 lines; the KU2 intro, RV 3.29's title and section heading, RV 3.23's intro (`מקלות האש` → `עצי השפשוף`), RV 3.29.2a's note | one Hebrew per word; a quoted verse keeps its source's Hebrew; the AB collision with *samidh*. SVU 1.14b's "rubbing of meditation" (`שפשוף־ההגות`) now matches |
| 11 | Skt *avyaya* "undiminishing" | `שֶׁאֵינוֹ פּוֹחֵת` | `שאינו פוחת` 5 (KSU1 1.7.1a, MUU 1.1.9a, 1.2.17a, 3.2.14a, SVU 3.12b); KU1 3.15a `אינו כלה`. `בלתי־כלה` is *akṣara*'s (≈ 20 lines, MUU, PRU, SVU) | KU1 3.15a `… אין בו צורה, אינו פוחת, וכך גם …` (+ פירוק; printed also in project 4) – 1 line | the majority, and the collision with *akṣara* |
| 12 | Skt *śastra* "recitation (of the soma rite)" | `דִּקְלוּם` | AB8 `דקלומים` 3 (1.1a, 4.3a, 4.6a, beside *stotra* `זמרים`); TU1 1.8.5a, KSU2 2.6.11a `דברי השבח` | TU1 1.8.5a `ב"אוֹם שוֹם" מדקלמים את הדקלומים;`; KSU2 2.6.11a `… הזוהרת ביותר בין הדקלומים –` – 2 lines | the majority; one technical sense in all three texts; TU's line is itself a figura (*śastrāṇi śaṃsanti*) |
| 13 | Skt *dhī* "(inspired) thought" in the Saṃhitā verses of SVU 2 | `הֲגוּת` (pl. `הגויות`) | the Rigveda `הגות` ≈ 25 (Books 7, 3, 2); SVU 2.1a, 2.3a, 2.4a `מחשבה` / `המחשבות` – beside *manas* `מחשבה` in the same line | SVU 2.1a `רותם תחילה את המחשבה ומותח את ההגויות, סַוִיטָר –`; 2.3a `… בהגות (אֶל) השמים,`; 2.4a `רותמים את המחשבה וגם רותמים את ההגויות הנלהבים …` (+ פירוק, note) – 3 lines | SVU 2.1–2.5 are White Yajurveda 11.1–5, 2.4 = RV 5.81.1 (the note says so): the RV's word; and two source words in one line need two Hebrews. KSU's *dhī* in the *prajñā* lists kept – section B |

**Total: 72 `>` lines** (2.3.10c in items 2 and 9), their פירוק segments and notes; the intros of KU2, RV 3.23, RV 3.29
(title and heading); one AB8 note (19.1a). Rebuilt with `vedic_tools.py build` (all keys; 51 generated files changed,
among them project 4's `translation.rtl.md`, which prints the Kaṭha); `build_parallels_index.py` (2 rows changed: RV 2.23.6d,
KU1 3.15a). Renderings: §11.45 "2026-12-19 harmonization (after Round 9)" (the rules, the `נא` rule, every changed line).

### B. Kept / recorded, with reasons

| Source words | Hebrew | Reason |
|---|---|---|
| *jániman* | `דורות` (≈ 10, the binding §11.17) / `לידה` (3.1.4d, 3.1.20a, AIU 2.5.1a) | by sense and number: the plural "races, generations" `דורות`, the singular "birth" of one god (3.1.4d "at his birth") `לידה`; Grassmann gives both |
| *yogyā́* | `רתמה` (3.6.6a) / `מפעל` (7.70.4b) | homograph-like split by sense (harness / undertaking), recorded in Book 3 |
| *sápti* / *átya* | *sápti* `סוס־מרוץ` (7.43.2a, 2.31.7d, 3.35.2a), `רתום` (3.22.1c) / *átya* `סוס־מרוץ` (≈ 16) | two words for the courser on one Hebrew, as *ucátha* / *ukthá* (kept 2026-11-15); 3.22.1c has both (*átyaṃ ná sáptim*), so *sápti* takes `רתום` there. A new word for *sápti* would hit *yogyā́* `רתמה`. Lead may rule |
| *pakvá* | `אפוי` (3.30.14b, 2.40.2c: the cooked milk in the cow) / `בשל` (3.45.4c: ripe fruit) | by sense |
| *padá* | `עקבות` (track, footprint: 3.5, 3.7, 3.55, RV 10.18) / `מדרך` (place, station: 7.41.6b, 7.87.4c, 2.23.16a, 2.35.14a, the Kaṭha 2.15a, 3.7b) | by sense (§5.7 for the formula *iḷás padé*, changed above) |
| *védas* | `ידע` / `רכוש` | homonyms (*védas* 1 "knowledge", 2 "property") |
| ví √*muc* / √*muc* | `התיר` / `שחרר` | by sense (unyoke / release), Book 3's record; the noun *vimócana* `התרה` |
| *ásta* / *sadhástha* | both `משכן` (*ásta* 5 RV lines; RV 10.14.8c, 10.34.10d `בית`, KU2 4.9a *astam* "setting") | every free word is another lemma's (`בית` *gr̥há*, `דירה`, *dám*, *gáya*); "home" and "seat" are one domain. Kept as recorded by run 1; a rule for the lead |
| *sunīthá* / *supráṇīti* | both `טוב־ההנהגה` | two compounds of *√nī* in one sense ("good guidance"), as *ucátha* / *ukthá* |
| *subhága* / *śuná* | `טוב־המזל` / `מזל` | the RV 10.10.10d precedent for *subhága*; *śuná* "good fortune" is the noun of the same sense – a shared Hebrew stem, not one word for two |
| *śloka* | `בית` (Upaniṣads: a verse) / `שמע` (RV: call, fame) | by period and sense |
| *svārājya* | `מלכות־עצמית` (AB ×16) / `שלטון־עצמי` (TU1 1.6.4a, KSU4 4.20.14–15; RV 2.8.5a *svarā́jya*) | recorded by review R3 (`review--consistency.md`): AB's series of kinds of rule all rest on `מלכות־X`; the Upaniṣads follow the RV. **For the lead:** KSU4's triad *śraiṣṭhya svārājya ādhipatya* is AB 7.18 / 8's formula (its note says so) and could take AB's `מלכות־עצמית` |
| *śarīra* | `גוף` (most) / `גוויה` (ISA 17a "ending in ashes", AIU 2.6.1a the body breaking at death, KU2 5.7a re-embodiment) / AB 7.2 `שרידי־הגוף` (the dead man's remains) | by sense: the mortal or dead body |
| *varcas* | `זוהר` (RV, *brahmavarcasa* `זוהר־הנסח` everywhere) / `הדר` (AB8 6.10a, 7.5a, 7.7a, 7.9a) | AB 8.7's formula sets *agnes tejasā* `בזוהר` beside *sūryasya varcasā* – both cannot be `זוהר`; but `הדר` is the RV's *dyumná*. **For the lead:** *tejas* (KSU `הזוהרת`) and *varcas* share `זוהר` outside AB |
| *payas* | `חלב` (AB ritual: the milk drunk) / `לשד` (RV: the swelling sap of cows, plants, waters) | by sense and genre |
| *indriya* | `עוצמה` (AB: Indra's power) / `חוש` (KU: a sense faculty) | by sense and period |
| *āditya* | `שמש` (Upaniṣads, the sun = *sūrya*) / RV the Ādityas, a name | the Upaniṣadic sun-word; two synonyms on one Hebrew, as *ucátha* / *ukthá* |
| *samṛdh* | `הצליח` (AB *samṛddha* `מוצלח` ×9) / `קיים` | by sense (succeed / fulfil a wish), as recorded by run 3 |
| *dhī* / *manas* / *citta* | *manas* `מחשבה`; *dhī* `הגות` in SVU's Saṃhitā verses (changed, #13), `מחשבה` in KSU's *prajñā* lists (KSU1 1.7.24a, 2.15.25–26a, 3.5.20a, 3.7.28a); *citta* `דעת` / `מחשבת` / `תודעה` (KSU, MUU, PRU, one each) | KSU's lists name the faculties, where *manas* does not stand beside it; *citta* has three single lines in three texts – left to the lead (a rule for new work: *citta* `תודעה`?) |
| *vaiśvānara* (MAU) | transcribed / *taijasa*, *prājña* translated | the name rule (Agni Vaiśvānara is a name in the RV); recorded by run 3 |

### Verification
- `vedic_tools.py convert`: the bare command stops at the TITUS units (ŚB 1.8.1: `sources/TITUS/sbm008.htm` missing; TITUS
  unreachable) – run instead with every non-TITUS key. **It emptied the seven committed DCS TSVs** (`sources/DCS/dcs_*.tsv`:
  the raw `conllu/` is git-ignored and absent, so `convert_dcs` wrote header-only files; verify then reported 207
  problems). Restored byte-identical from the HEAD commit (`gh api …/contents/…?ref=ac6125f4`; git blob SHA checked: same),
  and `convert_dcs` now keeps the committed TSV when no CoNLL-U is present (a 3-line guard in `vedic_tools.py`, checked
  with `convert KENA`). The regenerated GRETIL / VedaWeb TSVs are identical to the committed blobs.
  `avesta_tools.py convert` stops at `sources/TITUS/avest028.htm` (TITUS): not run further; `האווסטה/` not touched.
- `vedic_tools.py verify --strict` (whole corpus): before **0 problems** (after the DCS restore); after **0 problems**;
  the 8 repeated-line differences identical before and after (the ŚB 1.8.1 and AB7 TITUS bases read from their annotated
  files – check 2 trivially true there, as the tool says).
- `vedic_tools.py selftest`: 26 lines, 0 failures.
- `vedic_tools.py build` (all keys) and `build_parallels_index.py`: done; 51 generated `translation*.rtl.md` changed, all
  from the edits (project 4 prints KU1 3.15a); `parallels-index.md` 2 rows, `9-…/project.md` and `8-…/project.md` index rows.
- `python3 -I tools/check_bible_quotes.py` on every changed `.md` (64 hand-edited / regenerated source files + the generated
  ones, 332 files) and on `renderings.md`: **0 problems**. No Bible verse was added or quoted.
- Old strings: none left outside the historical records (Book 3 / Book 7 `project.md` hand-off lists, `review--*.md` tables,
  `reports/`).

### For the lead
- **A tool bug, fixed in the corpus tool:** a bare `vedic_tools.py convert` on a fresh VM overwrote the committed
  `sources/DCS/dcs_*.tsv` with empty files (no `conllu/`). Restored, and guarded (`convert_dcs` keeps the TSV when no
  CoNLL-U chapter is found). Worth a line in the round-start note: the brief's "run convert" step would have broken the
  Upaniṣad / AB verification for every agent.
- **Shared files** (yours): §6.7 / §5.2 may record the `נא` rule for 3rd-person imperatives (renderings §11.45) and the
  √*yā* direction rule with `נסע` for chariot travel.
- **Open, not changed** (section B): *svārājya* in KSU4's AB triad; *tejas* / *varcas* both `זוהר` outside AB, and AB's
  `הדר` = *dyumná*'s; *ásta* / *sadhástha* `משכן`; *sápti* / *átya*; *citta* (three Hebrews in three lines); *śarīra* /
  *deha* both `גוף` (SVU 1.14a *svadeha* `הגוף שלך`).
- The AB8 review table (`11-…/review--AB8.md`, 19.1a) still records R2's `יצקו נא`: a historical record, not edited.
- Nothing outside `הוודה-והאווסטה/` was edited (besides this report); no git command was run.
