# Round 10, run 1 – the Rigveda, Book 4, whole

Child session `Round10/Run1: the Rigveda, Book 4`, branch `translation-round-10-run-1`. Worked in range A on
2026-12-19, 07:40 → 11:05 UTC, and in range B on 2026-12-20/21, from 22:00 UTC. One agent at a time throughout.
Candidate `iran-india-03`. Models: Book 3 (Round 9 run 1) and Book 2 (Round 8 run 3).

## Done
- **The whole of Rigveda Book 4** (Vāmadeva's book, the Gotamas): **58 hymns, 589 stanzas, 2,247 pādas**. Every pāda has
  the full apparatus: a פירוק of every word from the Zurich morphology, rank-3 translations from `tr` (and from Jamison
  for the later parts), parallels, and notes on the text's own terms. Each hymn has a Hebrew introduction.
  - Project `הוודה-והאווסטה/21-ריגוודה-ספר-ד/`:
    - `annotated-RV4.<n>.rtl.md` and `translation--intro-RV4.<n>.rtl.md` (n = 1…58);
    - the generated `translation-RV4.<n>.rtl.md` and the book's `translation.rtl.md` (head `translation--head.rtl.md`);
    - `project.md`: scope, the parts, nine translator sections, eight reviews, the consistency pass, and the generated
      parallels tables;
    - `translator-prompt.md`.
  - Print stub: `הדפסה/הוודה-והאווסטה/21-ריגוודה-ספר-ד.rtl.md`.
- **Workflow:** one translator per part, each followed by an independent fidelity reviewer:
  - 4.1–4 (290 pādas); 4.5–15 (347); 4.16–20 (305); 4.21–29 (297);
  - part 5 cut to the end of range A: 4.30–32 (191) and 4.33 (44), each with a hard stop time, then 4.34–36 (116) in
    range B;
  - 4.37–48 (341); 4.49–58 (316).

  After that came a book-wide consistency pass by lemma against Books 7, 2 and 3 (19 lines), with a Jamison spot-check
  of 4.1–4.32. Drafting took ≈ 15–38 minutes per part and review ≈ 5–12. The reviewers changed ≈ 70 `>` lines in all;
  the consistency pass changed 19 more.
- **Tool** (`vedic_tools.py`): the keys `RV4.1` … `RV4.58` and project P21; the `RV4` / `RV4.a-b` ranges; the Soma name
  row no longer matches the prince Somaka. The 58 Zurich TSVs are committed.
- **Renderings** (`הוודה-והאווסטה/renderings.md`):
  - §3.1: eight "(RV 4)" names (Vāmadeva, Gotama, Trasadasyu, Purukutsānī, Kṛśānu, Sāhadevya, Somaka, Sṛñjaya);
  - **§5.9**: Book 4's pre-set terms;
  - **§8**: **F16–F16d** (the Vāmadeva Indra closing stanza, 8× plus 4.56.4d) and **F17–F17b** (the Vāyu refrain,
    4.48.1–4cd);
  - §11.46–§11.53: each part's merged decisions.
- **Shared files:** STATUS, the plan row, history (H2 story, changelog), guidelines §5.2 (one lesson block), tools.md,
  sources-registry.md, corpus.md and the Jamison README. The corpus parallels index was regenerated (788 rows).

## Verification
- `vedic_tools.py verify RV4 --strict`: **0 problems** (2,247 entries = the base). One repeated-line difference is
  listed and justified at its line: 4.38.7b copies 7.19.2b with the horse in the 3rd person.
- `verify --strict` over every unit whose base this VM holds (all but MBH3.185 and VD2, whose local bases are missing;
  the TITUS units are read from their annotated files): **0 problems**, 9 known, justified repeated-line differences.
- `selftest`: 26 lines, 0 failures.
- `tools/check_bible_quotes.py` over every `.md` of `הוודה-והאווסטה/` and its print stubs: **0 problems**.
- `build`: every `translation-RV4.<n>.rtl.md` equals its `>` lines.
- **Not done:**
  - **`האווסטה/avesta_tools.py verify` fails with 829 problems.** The cause is not in this run: its local CAB base is
    missing on this VM (TITUS / CAB data not restored), so every entry reads as "not in the base". That corpus was
    untouched.
  - The print layout: Book 4 has no layout module (work for a layout session).
  - The other corpora's verifiers: no file of theirs changed.

## Key findings
**The ancient mind.**
- **The god born against the rules (4.18):** Indra refuses the usual way out of the womb and comes out through the side.
  His mother hides him. He kills his father. The gods abandon him. In the dialogue the poet, in want, cooks a dog's guts
  and finds no helper among the gods.
- **The poet as everyone (4.26–4.27):** "I was Manu, I was the sun." A falcon brings the soma from heaven past the archer
  Kṛśānu, and one feather falls.
- **A god for sale (4.24.10):** "who buys this Indra of mine for ten cows?" – to be given back once he has struck the
  enemy. The god is a hired ally, and a trade is a way to speak of him.
- **The craftsmen who became gods (4.33–4.37):**
  - the Ṛbhus win immortality by their work: they make the one cup four, make their old parents young, and fashion a cow
    from a hide;
  - they sleep twelve days in the house of "the one not to be concealed";
  - their names (*vā́ja* "prize", *víbhvan* "far-reaching") are puns the hymn plays on.
- **Order as a living force:** in 4.3.9–12 the raw black cow gives cooked white milk, "by order". In 4.23.8–10 the
  *r̥tá* has many refreshments and its hymn opens deaf ears.
- **Guilt as a knot, not a sin:** in 4.12 Agni unties it like the wild cow "bound by the foot". 4.54.3 asks Savitṛ for
  freedom from what was done "through thoughtlessness". No confession and no forgiveness: the §7.4 reservation holds in
  every line, note and intro.
- **The king who is half a god (4.42):** Varuṇa and Indra each say "I"; Purukutsānī's sacrifice brings Trasadasyu, "the
  half-god".
- **Farming and the kitchen:**
  - 4.57 is a ploughing charm: "luck" for the oxen, the men, the ploughshare, the furrow;
  - 4.58 is the riddle of the ghee: "four horns, three feet, two heads, seven hands";
  - Dadhikrā, the racehorse (4.38–4.40), is praised in invented speed-words, then bound and whipped.

**The Bible in the apparatus.** Each parallel is a shared motif of cultures that never met, and the apparatus says so in
words:
- 4.3.5b against 1 Sam 20:1 ("what is my guilt?");
- 4.4.13b against Lev 19:14 (the blind and the stumbling-block);
- 4.1.17 against Prov 15:3 and Gen 1:3 [divergence];
- 4.12.4b against Lev 4:13 (guilt "without discernment");
- 4.13.5 = 4.14.5 against Job 26:7 (the sun unpropped);
- 4.18 against Gen 2:21 and 38:29 [divergence], 2 Kgs 6:25 and Isa 63:5;
- 4.24.10 against Judg 17:10;
- 4.42.8–9 against Gen 6:4 [divergence];
- 4.56.3 against Gen 1:1 (here √*jan* "beget", no ברא);
- 4.57.8 against Gen 2:5;
- 4.58.3 against Ezek 1:6;
- the Ṛbhus against Bezalel (Exod 31:3).

No line uses `צלע` for *pārśvá*, `נשר` for *śyená* (`נץ`), or `אדמה` for the field.

## Decisions taken (minor, by the coordinator, under the user's standing rule)
- **Structure:** seven parts; part 5 cut in three to fit the end of range A; under the weekly warning the last
  translator went before the sixth review.
- **Pre-sets and their revisions:**
  - F16 was fixed by translator 3 (*pīpeḥ* as a causative wish `הַגְאֵה נא`);
  - F17 was fixed by translator 6 (*sutá* `הסחוט`; the name in parentheses only at Vāyu's first occurrence);
  - *śyená* `נץ`; *kathā́* `איך`; *aditi* `אַדִיטִי`.
- **Collisions settled:**
  - √*nu* `צעק`; √*kr̥p* `התגעגע`; √*śam* `טרח`; dual *pitárā* `שני ההורים`;
  - *óha* `תרומה` (*dátra* keeps `שי`);
  - √*nādh* `נזקק` (`התחנן` is √*yā* 2's);
  - √*vadh* `קטל`; *sudhī́* `טובי־העיון`;
  - *iṣṭí* `החיפוש` (4.4.7d);
  - *dúrya* `מגורים` (`בית` is *dáma* / *gr̥há*'s).
- **Readings:**
  - 4.53.2a *prajā́pati* as Savitṛ's epithet, not the name;
  - 4.15.8c *dade* as 1st person (all of `tr`);
  - 4.33.4c *bhā́sas* `זוהרה (?)` with Jamison's "dung" in the note.
- **Jamison's commentary on Book IV** was taken from the user's Google Drive at the parent's message (git-ignored, never
  committed). It was used from part 5c on, and in the consistency pass.

## Questions for the user
1. **Readings left open**, each in the line with `(?)` or italics and the alternatives in the note:
   - 4.1.9a *mánuṣaḥ*; 4.1.11a *pastyā̀* "houses" or "rivers";
   - 4.3.3d *īḷé* (1st or 3rd person);
   - 4.5.5d, 4.5.9d (the riddle hymn); 4.5.11b *āśás*;
   - 4.6.8a *saṃvásānāḥ*;
   - 4.18.13, who speaks (Indra or the poet); 4.18.8–9 *mámat*;
   - 4.16.10c; 4.17.14c; 4.19.5a;
   - 4.24.9–10, the speakers; 4.27.2b *āsa*;
   - 4.30.3ab; 4.30.24a *ādure*;
   - 4.33.4c *bhā́sas*; 4.33.11b *r̥té* / *r̥tá*;
   - 4.42.3a, the speaker; 4.42.8b *daurgahá*;
   - 4.54.3a `(משהו)` or Jamison's `(אשמה)`; 4.55.6;
   - whether *śúnāsīrau* stays a name (4.57).
2. **Jamison:** only Book IV is on disk. The site still refuses scripts, so on a fresh VM it can be restored only
   through the Drive connector. The other books are in the same Drive folder, if wanted for later books.
3. **The network:** TITUS is still unreachable, so the ŚB / AB bases and the CAB base of the Avestan corpus are missing on
   this VM. That corpus's verifier cannot run here.

## Problems and skipped items
- **Range A ended at 11:19 UTC.** The run paused at 11:05, with 4.1–4.33 drafted and 4.1–4.32 reviewed, and sent the
  parent `RUN PAUSED`. The parent resumed it at the start of range B. The VM rebooted in between; nothing was lost
  (everything was pushed).
- **The weekly limit** stood at `allowed_warning` from ≈ 23:00 UTC in range B. In range B the rule is to go on, and the
  run did, with no stop.
- **The first source fetch** (range A) was killed at its background time limit. It was re-run in range B: 2,160 items
  restored, 27 failed (TITUS, web.archive.org, the Jamison site, ORACC's ePSD2 folder).
- **Process slips:**
  - two translators each ran one read-only git command (`git diff --stat`, `git status`) against the brief; nothing
    changed;
  - translator 3 read `tr` before saving each draft (after its own reading), and recorded it.
- **Not done:**
  - the eight names written by hand in 4.30–4.33 (Etaśa, Kulitara, Varcin, Turvaśa, Yadu, Sarayu, Arṇa, Citraratha) are
    not yet §3.1 rows;
  - the parallels tables are generated, not reviewed by hand;
  - the consistency pass compared lemmas by script and then read ≈ 290 candidates by eye, so a small split may remain;
  - no print layout module.

## Cross-corpus splits left for the lead
- **Proposed changes in Books 7, 2 and 3** (from the consistency pass; not touched):
  - Book 2's √*nādh* (2.12.6b, 2.29.4b, 2.33.6b) → `הנזקק`;
  - 7.20.9b √*kr̥p* → `התגעגע`;
  - 7.20.3c *svójas* → `טוב־החוסן`;
  - 7.42.1b *nabhanyà* needs its own word; 3.30.3b → `המתפרץ`;
  - 2.42.2a → `יקטול`;
  - Book 3's *vipaścít* `חכם` (also *dhī́ra*'s) → `מבין־השראה` (Book 4);
  - 7.19.3c translates Trasadasyu, while §3.1 transliterates it.
- **Kept in all four books, recorded:**
  - *ūrvá* / *vrajá* `מכלאה`; *yajatá* / *yájatra* `ראוי לזבח`; √*naś* / √*aś* `השיג`;
  - *abjā́* / *r̥tajā́* `הנולד מן …` (4.40.5 = KU 5.2) against Book 7's `ילוד־המים`, `ילידת־הסדר`;
  - *ī́vant* `כאלה` / Book 7 `רב כל־כך`;
  - *tuvyójas* `רב־החוסן`.
- **Words new to the corpus, for the next harmonization:**
  - *óha* `תרומה` (general sense, not the sanctuary term);
  - √*nādh* `נזקק` (free in the Vedic corpus; used in Akkadian and Egyptian lines);
  - `עליז` (*raṇvá*, *ghŕ̥ṣvi*, *súmakha*) and `קילוס` (*śáṃsa*, *śastí*), each shared by several lemmas since earlier
    books.
