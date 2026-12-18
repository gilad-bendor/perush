# Round 9, run 4 – the Egyptian Instructions, each whole papyrus (report)

Session: Round9/Run4 (child of the Round 9 orchestrator). Branch `translation-round-9-run-4`. Worked in range B
(2026-11-15 22:30 – 2026-11-16 ≈ 00:50 UTC) and range A (2026-12-18 13:22 – ≈ 15:00 UTC), one agent at a time.

## Done

Five new projects in `חכמה-ובריאה-במצרים/`, nine keys, **668 lines** (≈ 11,600 Egyptian words), every line drafted,
reviewed three times by its translator and once by an independent reviewer:

| Project | KEY | Text | Lines |
|---|---|---|---|
| `11-פפירוס-פריס/` | KG | the end of the Instruction for Kagemni (pPrisse 1,1–2,9) | 21 |
| | PH | the Instruction of Ptahhotep, version P (pPrisse 4,1–19,9) | 195 |
| `12-פפירוס-סאלייה-2/` | AH | the Instruction of Amenemhat (pSallier II 1,1–3,8) | 28 |
| | KH | the Instruction of Khety, the Satire of the Trades (3,9–11,5) | 69 |
| | NH | the Hymn to Hapy, the Nile (11,6–14,11) | 35 |
| `13-מוסר-אני/` | AD | the Instruction of Any, its opening (pDeM 1 x+1.1–x+7.6, lost in pBoulaq 4) | 50 |
| | AN | the Instruction of Any (pBoulaq 4 13,x+1–23,17), with the son's reply and the father's answer | 179 |
| `14-נבואת-נפרתי/` | NF | Neferti (pPetersburg 1116B) | 71 |
| `15-תלונות-חחפרעסנב/` | KP | the Complaints of Khakheperreseneb (BM EA 5645) | 20 |

Files per project: `project.md` (scope, decisions, the translators' and reviewers' sections, the parallels index),
`annotated-<KEY>.rtl.md`, `translation--intro-<KEY>.rtl.md`, `translation--head.rtl.md` (11, 12, 13), the generated
`translation-<KEY>.rtl.md` and `translation.rtl.md`; print stubs `הדפסה/חכמה-ובריאה-במצרים/11-…`–`15-….rtl.md`.
Corpus files: `renderings.md` §14 (the coordinator's renderings, gates, names) and §14.5.1–§14.5.7 (every translator's
proposals merged), §9 (9 new gate tests), `translator-brief--egyptian.md` §12, `corpus.md` (five rows),
`parallels-index.md` (regenerated: 2,250 rows), `egypt_tools.py` (nine keys, `INSTR` gates and traps, `lexmap`, `freq`),
`build_parallels_index.py`. Sources: 26 AED-TEI texts (bases and witnesses), `sources/AED-TEI/` + README
(CC BY-SA 4.0, committed).

## Verification

- `python3 -I -B egypt_tools.py verify KG PH AH KH NH AD AN NF KP --strict`: 668 entries = 668 base lines = 668
  translation lines; **0 problems, 0 repeated-line differences**.
- `egypt_tools.py verify` (whole corpus): 2 problems and 1 repeated-line difference, all **pre-existing** in the Pyramid
  Texts / Book of the Dead keys (UN7 271.6 `סולם`, UN8 284.1 `נשך`, NU5 132.1 / 132-2.1) – present before this run's
  first change; not touched.
- `egypt_tools.py selftest`: 54 lines, 0 failures.
- `egypt_tools.py build` (all nine keys): the combined `translation.rtl.md` of each project equal to its per-key files;
  footnotes matched.
- `python3 -I tools/check_bible_quotes.py` over every `.md` of projects 11–15 and `parallels-index.md`: **0 problems**.

## Key findings

**What the texts show of the ancient mind**
- *The Instruction is a father speaking to a son, and the whole art is hearing.* Ptahhotep's epilogue repeats sḏm
  "hear" some twenty times: the hearer is the one the god loves, the non-hearer "a living dead man every day"; "it is
  the heart that makes its owner a hearer or a non-hearer". The reward is old age: the book opens with the failing body
  listed organ by organ ("the good has become bad") and ends with the vizier's 110 years.
- *Silence and self-control are a career.* "The tent is open to the silent"; restraint is "conquering the heart"; the
  "hot" man (hot-bellied, hot-hearted) is the anti-ideal, the "cool-bellied" the model. Greed is a disease without
  treatment, and the greedy man "has no tomb" – the worst Egyptian fate.
- *Wisdom is learned and found low:* "no one is born wise; the limit of skill is not reached"; good speech is hidden
  like greenstone yet found with the maids at the grindstones. Any's son doubts it ("everyone follows his nature"); the
  father answers with trained animals, the foreigner who learns Egyptian and the crooked stick made a dignitary's staff
  – the only Egyptian Instruction that argues for education against nature.
- *The household and the body:* the wife as a "useful field" (a pun ꜣḥ.t / ꜣḫ.t), the mother's bread to be doubled
  (she carried you, nursed you three years, took you to school), the belly as a storehouse of words with the heart as
  its gatekeeper, the personal god who hears the mother's complaint and hates shouting in prayer.
- *Kingship from the inside:* Amenemhat, murdered, speaks from death "in a revelation of truth": "know no friend, guard
  your heart yourself", the generous king betrayed by those he fed; "there is no strong man at night". Neferti turns
  propaganda into foretelling: the sun veiled, the Nile crossed on foot, the son an enemy, Asiatics in the Delta – and a
  king from the south who restores Maat.
- *The scribal class laughing at itself:* Khety's trades, each with its stench, wounds and debts; only the scribe "has no
  director – he is the director"; the pupil Inena dedicates his copy to his teachers' ka.
- *The inundation as a god:* Hapy rises "out of the earth", unseen, his cave "not found in writings"; when he is
  sluggish the gods lack cakes and the great and small steal – cult and society hang on the flood; "one does not eat
  lapis lazuli".
- *A writer's anxiety:* Khakheperreseneb wants "words not yet said, new phrases that have not occurred", and talks to his
  heart as to a companion.

**Bible parallels the apparatus records** (tags in the הקבלה bullets; full tables in each `project.md` and the corpus
`parallels-index.md`)
- Ptahhotep: the great man's table ↔ Prov 23:1–3 [equivalent] (Kagemni and PH 6,11, with Amenemope 23.17 between them);
  old age ↔ Qoh 12:3, 2 Sam 19:36; human plans and the god's command ↔ Prov 19:21, 16:9; "follow your heart" ↔ Qoh
  11:9; love your wife ↔ Qoh 9:9, Prov 5:18; the bad son ↔ Deut 21:18 [divergence]; hearing as doing ↔ Prov 1:8, 15:31,
  Ex 24:7; "add nothing, take nothing away" ↔ Deut 4:2 [divergence]; the 110 years ↔ Gen 50:26 (the Egyptian ideal
  life span, Joseph's age).
- Amenemhat: trust no friend, no brother ↔ Mic 7:5–6, Jer 9:3; "he who ate my food" ↔ Ps 41:10; a king killed on his
  bed ↔ 2 Sam 4:5. Two loanwords tagged [cognate]: ḫtm `חוֹתָם`, pr-ꜥꜣ `פַּרְעֹה`.
- Khety: Ben Sira 38:24–39:11 (outside the Tanakh, cited in words); "better one day in X" ↔ Ps 84:11.
- The Nile Hymn: Ps 104:10–15, Ps 65:10–14, Deut 11:10–11 (Egypt's water against the land that drinks rain).
- Any: the woman "from outside", deep water whose course is unknown ↔ Prov 2:16–19, 5:3–6, 7:5–27, 23:27 (`אִשָּׁה זָרָה`
  kept out of the lines by the gate; ḏrḏr is the corpus's `נָכְרִי`); drink ↔ Prov 23:20, 29–35; silent prayer ↔ 1 Sam
  1:13, Qoh 5:1; the mother's bread and nursing ↔ Ex 20:12, Prov 23:22, 1 Sam 1:23; revenge left to the god ↔ Prov 20:22;
  the soft answer ↔ Prov 15:1; nature and teaching ↔ Prov 22:6, 22:15, Jer 13:23, the crooked stick ↔ Qoh 1:15
  [divergence]; the Nubian taught Egyptian ↔ Dan 1:4.
- Neferti: Isa 19:1–15 (the Nile dries, brother against brother), Amos 8:9, Mic 7:6, Isa 11:1–9 (the king who restores
  order) – `משיח`, the root ישע and the root נבא are gated out of the lines.
- Khakheperreseneb: Qoh 1:9–10, 12:12 (`חדש` licensed only by mꜣw "new").

## Decisions taken (minor, by the coordinator)

- **Scope:** Any's base is pBoulaq 4; its lost opening is translated from pDeM 1 x+1.1–x+7.6 as its own key (AD), cut
  where D joins B by content (D x+7.7 = B 13,x+3); Any's title survives only on tBerlin 8934 and is quoted in the AD
  intro. Papyrus Prisse: column 3 is blank. Khety's 18 other witnesses and Neferti's ostraca: in AED, not used (the
  papyrus is the unit).
- **Folders and titles:** `14-נבואת-נפרתי` keeps the customary title; the Egyptian has no word for prophecy, so the root
  נבא is gated out of the lines (the intro says the text is a vaticinium ex eventu for Amenemhat I).
- **Genre renderings** (renderings §14, §14.5): sbꜣ.yt `מוסר`, the title formula (AM 1.1), the colophon (Sinuhe B311),
  sḏm `שמע` everywhere, ḫm `בור`, wḫꜣ `כסיל` (my first gate barred it against the corpus's licence – corrected, a lesson
  in §5.2), ḫnms `רֵעַ` ★, ḏrḏr `נכרי`, msd.t `שנואה` (not bw.t's `תועבה`), jqr `מעולה` / mnḫ `מיטיב`.
- **Gates** (`INSTR`): Proverbs' and Qohelet's words (`זר`, `אויל`, `הבל`, `חכם` licensed, `חדש` licensed), the
  prophetic and messianic words never; traps for Any (`אני`) and the friend (`רע`). Exempted whole words misread by the
  prefix class: `לבסוף`, `הופרעה`, `מעולם`. Translators' two minimal licence fixes kept (`נחש` zꜣ-tꜣ; `גבול` tšꜣ).
- **Collisions settled by the reviewers:** jqr / mnḫ, zꜣw `הישמר`, qꜥḥ `כתף`, ḫbn `עיוות` (jsf.t keeps `עוול`), sf.t
  `רכות` (ḥs.wt keeps `חסד`), tjwr `מטה` / šꜣbd `מקל`, ꜥḥꜥw `קהל` / mšꜥ `צבא`, the two "ancestors" words.

## Questions for the user

None that block. Readings left open with `?` and recorded in the projects (scholarly cruxes, not decisions for the
user): KG 2,6 `st`; PH 9,13, 12,6, 14,4 (`nk ḥm.t ẖrd`, the consent reading), 15,9, 15,13, 18,7; AH 1,4, 2,1–2,2;
KH 3,9 (the author's name order), 7,9 (stnyw "charcoal-maker?"); AD 2.5–2.6, 4.6; AN 16.1, 22.6, 22.12–22.13.

## Problems and skipped items

- **Quota stop:** the second translator hit the **5-hour limit (HTTP 429)** on 2026-11-16 at ≈ 00:50 UTC, inside range B,
  with NH and KP finished and NF drafted. The session did not wake again until 2026-12-14 20:18 UTC (outside the ranges;
  the VM had been restarted), saved the work on disk as a commit, sent `RUN PAUSED`, and was resumed by the parent in
  range A on 2026-12-18 13:21 UTC. Nothing was lost. Recorded in `history.md`.
- **Gate workarounds left for the tool** (the translators wrote around them; the finalization should fix the tool):
  `בעוני` (poverty) trips the Deut 26:14 `באוני` gate (AN 18.10 `במצוקה`); `כרע` "kneel" trips the Re trap (written
  `כְּרַע`); the refusal-verb gate's prefix class lacks the imperfect prefixes (`תסרב` passed in a draft); `lexmap` misses
  surfaces with editorial marks (`⟨ꜥrq⟩`, `ꜣs{t}`).
- **Layout:** the five new `translation.rtl.md` files have no layout module yet (a layout session's work).
- **Pre-existing problems** in other keys (UN7, UN8, NU5): reported above, not touched.
- `check_bible_quotes.py` reads a Ben Sira reference in quotation form as Genesis: Ben Sira is cited in words.

## Cross-corpus splits left for the lead

Inside the Egyptian corpus (recorded in renderings §14.5.x; for the finalization):
- AM 27.10–11 `הבער` → `הבור` (ḫm), proposed by translator 1.
- skn `רעבתן` (PH) also AM 8.2's ḥnwtj.
- ḫsf: `ייסר` (PH, MR) / `הרחיק` (AH) / `דחה` (NF, KP).
- jm.t-pr `צוואה` (PH) / NU1 `שטר־הבית`.
- nḥm `הציל` / `נטל`; wṯs `הכריז` / `המפארת` / `ירים`; hꜣd `פלש` (AM) / `הפריז` (AN); zni̯ `חרג` / `חולפת`; ky-ḏd `נוסח
  אחר` (BD) / `במלים אחרות`; dwꜣ.t `מעמקים` (AD 7.6) against the netherworld's `הַדּוּאַת`; ḏnd / ꜣd both `זעם` (older);
  nḏnḏ `התייעץ` (PH 5,8) / `שאל`; sḫpr's earlier renderings.
No split with another corpus was opened.
