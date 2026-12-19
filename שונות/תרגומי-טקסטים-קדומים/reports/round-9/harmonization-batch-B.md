# Round 9 harmonization – batch B: Sumerian, Akkadian, Ugaritic, Aramaic (2026-12-19, by the lead's delegation)

Items: `finalization-plan.md` §2, "Batch B" (from `run-2.md` – the Ur III kingship texts –, `run-5.md` – Ugarit –, and
`run-6.md` – Imperial Aramaic). Principles as in `harmonization--2026-11-15.md` and guidelines §6.7: one Hebrew per source
word across the corpora; the majority / earliest corpus wins unless the cognate rule, a fixed formula or a recorded reason
decides; the cross-language principles of 2026-10-30, rule (2) of 2026-11-02, the rule of 2026-11-09. Surveyed both ways
with `tools/harmonize_survey.py` (`parse` / `src` on the lemma, `words`, `heb` with `--src` on each candidate Hebrew).
Edits by a scratch helper (`scratchpad/batch-B/rep.py`: a regex replacement that prints every changed line before it is
written) and exact string replacements; every changed line was read. Every corpus touched has a
"2026-12-19 harmonization (after Round 9)" line in its `renderings.md`.

## A. Changes

| # | Source word | Hebrew (binding) | Survey before | Lines changed | Reason |
|---|---|---|---|---|---|
| 1 | Sum. *nam-lugal* (and Akk. *šarrūtu* in AK) | `מַלְכוּת` | `מלכות`: the canon (10), the Šulgi hymns (14), LI, LU (laws), LE, Enmerkar, Lugalbanda, the Bilgameš HA, the creation corpus (EWO, Eden ×2, Summer & Winter ×2), Ziusudra (3), proverbs, KL's own formula `מלכותה לY הובלה` (21), the flood corpus's renderings row `כַּאֲשֶׁר יָרְדָה הַמַּלְכוּת מִן הַשָּׁמַיִם`; Akk. *šarrūtu* `מלכות` in every Akkadian project that has it (15 projects; the one exception, AK RB.28 / RA.o16, is row 1's) (Etana `מלכות … מן השמים ירדה`). `מלוכה`: KL 1, 2, 41, 42, 427, RL 9; the flood references (12); laments LU 123, CA 6, 67, 68, 83, LSU (10); Gudea A.xi.4, B.xiv.8; DB E14; AK RA.o16, RB.28 (*ana šarrūtim*) | KL 1, 41 `כאשר המלכות ירדה מן השמים,`, 2 `המלכות הייתה בְּאֶרִידוּ.`, 42 `… בְּכִישׁ.`, 427 `[ערים] שבהן עשו מלכות.`; RL 9 `המלכות, כתר העיר,`; flood references (= KL / RL excerpts) 1, 2, 41, 42, 9, Dyn. Chron. BM 35572 4′, 5′, 14′, 15′ (`[... את המלכו]ת`), 16′, 18′, K 11261 15′; LU 123 `בית מלכותי`; CA 6 `אדנות ומלכות`, 67, 68, 83; LSU 17, 19, 28, 53, 99, 366 `לאוּר אכן ניתנה מלכות`, 368, 369 `מלכותה`, 452, 514 `מלכותך`; Gudea A.xi.4 `בית מלכותי`, B.xiv.8; DB E14; AK RA.o16 `למלכות נשאוהו`, RB.28 `נשאו למלכות` (+ the notes, the KL / RL / CA / LSU intros, the renderings rows of the lament corpus, LU, CA, LSU, Gudea, the flood references, the kings §14 KL formula row; the flood corpus's parallels row 10:8–10) – **38 lines** | one Hebrew per source word: the majority (≈ 60 against 38, and KL itself was split), Akk. *šarrūtu*'s Hebrew (the default that a Sumerian word takes its Akkadian equivalent's, §5.2 – no cognate is at stake), the flood corpus's own binding row. Both are biblical (`מְלוּכָה` 1 Sam 10:16; `מַלְכוּת` Esth, Dan); RB's note had kept `מלוכה` for "the phrase" – `נשא למלכות` reads as well |
| 2 | Sum. *unken* | `אֲסֵפָה` | `אספה`: Enmerkar (1, 7), Lugalbanda (5, 6), RL 197, the Bilgameš poems ×2, the canon; Akk. *puḫrum* `אספה` everywhere (EST, prophecies, EE, Nergal …); `כינוס`: Šulgi B, C, D, X, UN (6, run 2) | SHB 223 `האספה אשר שַׂמְתִּי`, SHC A60 `מן האספה`, SHD 394 `מלך החיוּת של אספתך – תהי!`, SHX 51 `באספה – המליצה שלך אני;`, UN 33 `[עֲדִי האספה]`, 34 `[עֲדִי] האספה` (+ notes) – **6 lines** | majority and earliest, and *puḫrum*'s Hebrew. Run 2 had kept `כינוס` so that *unken* (SHB 223) and the loan *pu-uḫ₂-ru-um* (SHB 226, SHC A57) differ, believing `אספה` in Lugalbanda / Enmerkar to be *puḫrum*'s – it is *unken*'s there. The loan takes its source word's Hebrew (principle (2) of 2026-10-30), so both are `אספה` |
| 3 | Sum. *šukur* / *ĝiš-gid₂-da* | *šukur* `חֲנִית`; *ĝiš-gid₂-da* `רֹמַח` | *ĝiš-gid₂-da* `רומח`: the canon EB 43, 102 (binding row), Šulgi B 138, C B12, B42, D 177, X 120, UN 92, S.C25 (9) / `חנית`: LU 220, LZ 319, 385 (3). *šukur* `חנית`: Šulgi B 34, 65, 339 / `רומח`: proverbs c2 A181, A194, c3 A52, Bilgameš HB 72; Akk. loan *šukurru* `רמח`: ZL i8, i10, i28, i30, iii21 | proverbs c2 A181 `בשכונה – חנית נועץ (בו) ונועץ!"`, A194 `הכלב יורד, החנית יורדת – …`, c3 A52 `את החנית הניח – …`; HB 72 `זוהר […] – כחנית – *נעץ*;`; ZL i8 `[הבחור, פותח] החנית`, i10 `פותח החנית`, i28 `שבר את חנית האויב.`, i30 `שובר חנית האויב,`, iii21 `חרבות, חניתות;`; LU 220 `האיש שהרומח מחץ אותו – …`; LZ 319, 385 `את רומחי – ביום הזה – תישא;` (+ notes; the LU renderings row) – **12 lines** | two Sumerian words, two Hebrew words. *ĝiš-gid₂-da* `רומח` is the canon's binding row and the majority; *šukur* then takes `חנית` (Šulgi B, the text that has both side by side) – the cheaper and the principled of the two ways (the other: 12 lines and the canon's row reversed). The Akkadian *šukurru* is the Sumerian word's loan and takes its Hebrew (principle (2)); ZL's note already cited `וְקִצֵּץ חֲנִית` (Ps 46:10), now exact. LZ's Ps 46:10 apparatus stays ([equivalent], a motif) |
| 4 | Sum. *mitum* | `מִתּוּם` (transcribed) | `מִתּוּם`: Šulgi D 158, 190, E 196, X 62, UN 88, S.C21, S.C25 (7); `מִיטוּם`: Gudea B.vii.14, B.vii.24, B.xiii.23, LC 20, 456 (5); `מֵפִיץ`: LU 222, LSU 139, 256 (3) | Gudea B.vii.14 `את המִתּוּם`, B.vii.24, B.xiii.23; LC 20 `את המִתּוּם שָׂם;`, 456; LU 222 `האיש שכלה במִתּוּם – …`; LSU 139 `אנליל את דּוּר־אַן־כִּי במִתּוּם הכה.`, 256 `את המִתּוּם על מתניו שָׂם.` (+ notes; Gudea and LU renderings rows) – **8 lines** | a weapon with no Hebrew name: transcribed (12 of 15 lines). The spelling follows the transcription rule (*t* → `ת`; `ט` is for *ṭ*: run 2's SH3 review), as `תִּידְנוּם` in the same LSU line. `מֵפִיץ` (Prov 25:18, printed) sat beside *šita₂* `מַפֵּץ` (creation, canon, Gudea, Šulgi): one root for two weapons |
| 5 | Ninsumun / Ninsun (the goddess) | `נִינְסוּן` in both languages | `נינסון`: the Akkadian epic (12+), the Bilgameš poems (22), GEN, the LU prologue (laws) – the Gilgameš corpus's "one name in both languages" (netherworld renderings: Gilgameš, Ninsun); `נינסומון`: the canon SA 7, Šulgi B, C, D, X (6), UN (4), Gudea, the Hoe, LSU (14; run 2 and earlier Sumerian projects) | SHB 7 `אל החזק, בן נינסון,`, 112, 184, SHC B94, SHD 41, SHX 47; UN 16, 63, 178, S.A6; Gudea B.xxiii.19; Hoe 78; LSU 219A; SA 7 `בן ילוד נינסון אני;` (+ every note, names list and intro; the name rows of the kings §14.1, the canon, Eden, Gudea, LSU) – **14 lines** | the majority in the Sumerian texts themselves (24 : 14) and the earliest corpus's recorded rule (the Gilgameš corpus renders the Sumerian Bilgames as `גִּלְגָּמֶשׁ` and Ninsumun as `נִינְסוּן`). The OB epic's case-ending forms `נִינְסוּנָּה` / `נִינְסוּמוּנָה` (Gilgameš OB II, Harmal₂ 42) are the Gilgameš corpus's own spellings of its manuscripts, untouched |

**Total: 78 `>` lines in 29 annotated files (8 corpora).** Rebuilt: see Verification.

## B. Kept / recorded, with reasons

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

## Verification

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

## For the lead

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
