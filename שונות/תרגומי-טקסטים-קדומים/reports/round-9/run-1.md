# Round 9, run 1 – the Rigveda, Book 3, whole

Child session `Round9/Run1: the Rigveda Book 3`, branch `translation-round-9-run-1`. Worked in range B 2026-11-15 22:30 →
2026-11-16 ≈ 00:30 UTC (set-up, parts 1–2, part 3 begun) and in range A 2026-12-18 16:45 → ≈ 20:30 UTC (the rest); one
agent at a time throughout. Candidate `iran-india-02`; models: Book 7 (Round 7 run 1) and Book 2 (Round 8 run 3).

## Done
- **The whole of Rigveda Book 3** (the Viśvāmitra / Kuśika family book): **62 hymns, 617 stanzas, 2,357 pādas**, every
  pāda with the full apparatus (a פירוק of every word from the Zurich morphology, rank-3 translations from `tr`,
  parallels, notes on the text's own terms), each hymn with a Hebrew introduction.
  - Project `הוודה-והאווסטה/10-ריגוודה-ספר-ג/`: `annotated-RV3.<n>.rtl.md` and `translation--intro-RV3.<n>.rtl.md`
    (n = 1…62), the generated `translation-RV3.<n>.rtl.md` and the book's `translation.rtl.md` (head
    `translation--head.rtl.md`); `project.md` (scope, the seven parts, seven translator sections, seven reviews, the
    consistency pass); `translator-prompt.md`. Print stub `הדפסה/הוודה-והאווסטה/10-ריגוודה-ספר-ג.rtl.md`.
- **Workflow:** seven translators one after another (3.1–7: 372 pādas; 3.8–17: 297; 3.18–29: 316; 3.30–33: 296;
  3.34–43: 355; 3.44–53: 308; 3.54–62: 413; ≈ 30–37 minutes each), each followed by an independent fidelity reviewer
  (≈ 8–10 minutes), then a book-wide consistency pass (48 lines). Part 3 was drafted twice in effect: its first
  translator stopped on the 5-hour limit after 3.18–3.28; a second translator took over the saved files on a new VM.
- **Tool** (`vedic_tools.py`): keys RV3.1–RV3.62, project P10, `RV3` / `RV3.a-b` ranges; `convert KEY…`; the "(RV n)"
  name-row scope as a regex; units with a missing git-ignored base skipped in the corpus-wide line search and in `build`'s
  closing verify; gate fixes (`שמחי`, `שבחי`, `לשבת` exempted; `חושך` licensed by *tamo-*). The 62 Zurich TSVs committed.
- **Renderings** (`הוודה-והאווסטה/renderings.md`): §3.1 ten "(RV 3)" names; **§5.7** Book 3's pre-set terms; formulas
  **F12** (3.55 `גדולה היא שררת הָאֵלִים האחת`, 22×), **F13–F13d** (the Indra closing stanza, 12×), **F14–F14d** (the
  Agni closing stanza, 7×); three selftest lines; §11.29–§11.35 (each part's merged decisions).
- **Shared files:** STATUS, the plan row, history (H2 story, changelog), guidelines §5.2 (one lesson block), tools.md,
  sources-registry.md, corpus.md, the Jamison README, fetch-recipes / MANIFEST (new items only); the corpus parallels
  index regenerated (678 rows).

## Verification
- `vedic_tools.py verify RV3 --strict`: **0 problems** (2,357 entries = the base). The repeated-line differences listed
  are justified at their lines (3.1.21d / 10.14.6d, 3.17.4d / 2.40.1d, 3.35.6c ≈ 10.14.5d, 3.53.7d / 7.103.10d,
  3.56.5d / 3.54.11b, 3.59.4d), with the two known ones outside Book 3.
- `verify --strict` over every unit whose base this VM holds (all but SB1.8.1, SB1.2.3, AB7, MBH3.185, VD2: TITUS was
  unreachable, and the others' local bases were not restored by the time of the check): **0 problems**.
- `tools/check_bible_quotes.py` over every `.md` of `הוודה-והאווסטה/` and the print stubs: **0 problems**.
- `build`: every `translation-RV3.<n>.rtl.md` equals its `>` lines.
- **Not run:** `selftest` (it needs the ŚB base from TITUS; it passed 26/26 in November, after the three new lines); the
  print layout (Book 3 has no layout module – a layout session's work).

## Key findings
**The ancient mind.**
- **Fire is born, and born again every day:** Agni is the embryo of the waters and the plants (3.1), his own father's
  son; the kindling sticks are his mother and father (3.29: "churn!" and "beget!" are said to the same men; the ten
  fingers are ten unmarried sisters holding the newborn); he "becomes Mitra" when kindled (3.5.4); the Bhāratas
  Devaśravas and Devavāta churn him "in the track of Refreshment" (3.23).
- **The felled tree that sprouts:** the sacrificial post (3.8) is asked to grow a hundred branches, and the poet's people
  a thousand; the posts in a row are geese and become gods.
- **The poet and the rivers (3.33):** the Bharatas cross because a poet speaks to two rivers and they consent "as a mother
  bends to her child"; they ask in return to be remembered in the song.
- **The word as craft and protection:** the song is forged like a chariot and "born from the heart" (3.38–3.39); "this
  formulation of Viśvāmitra protects the Bharata people" (3.53.12); "will you not make me a seer who has drunk soma?"
  (3.43.5).
- **One lordship, many gods:** 3.55's twenty-two stanzas end "great is the one lordship of the gods" – unity as a
  quality the gods share, not one god; 3.54 asks who truly knows how heaven and earth came to be.
- **Small worlds:** a herdsman's fears – poverty, no sons, no cows, reproach (3.16.5); the newborn Indra drinking the
  soma as his mother's first milk (3.48); the oxen "who did no wrong" (3.33); the Kīkaṭas whose cows give no milk to the
  sacrifice (3.53.14).
- **The Gāyatrī (3.62.10)** asks to receive Savitṛ's radiance and to have the thoughts spurred (*dhīmahi* √*dhā*); the
  later "meditate" is in the note.
**The Bible in the apparatus** (each a shared motif of cultures that never met, said so in words): 1 Kgs 8:19 (F14c, the
son "of one's own body"), Job 14:7 [divergence] (3.8.11, the felled tree), 1 Kgs 8:22 (3.14.5b), Ps 91 (3.15.1c *śárman*
`מחסה`), Eccl 11:5 (3.29.2), Ezek 38:12 / Judg 9:37 (3.29.4b, the navel of the earth), Ps 121:4 (3.29.14c), Isa 40:12
(3.30.5d), 1 Kgs 8:27 (3.32.7d, 3.36.4c), Ps 74:13 / Isa 27:1 (3.32.11a), Judg 14:14 (3.30.14b), Josh 3:16 [divergence]
(3.33), Gen 1:2, 4, 7 (3.38.3d, 3.39.5d / 7a – the lines keep to the Sanskrit, no `הבדיל`), 1 Sam 15:27 / Zech 8:23
(3.53.2c), 2 Kgs 2:8, Ps 139:21–22 (3.53.21), Deut 22:10, Eccl 1:7 (3.46.4d), Deut 6:4 [divergence] (3.54.8c, 3.55),
Job 38:19, Num 6:25. No word of the root חטא, `פשע`, `סליחה`, `וידוי`, `חרון`, `תהום`, `רקיע`, `שאול` in any line, note or
intro; Geldner's "Vergib … die getane Sünde" (3.7.10d) is a false echo – the line has √*daśasy* `חנן` and *énas* `עוון`.

## Decisions taken (minor, by the coordinator, under the user's standing rule)
- The project layout (one KEY / file per hymn), the seven parts, the review after each part (one agent at a time).
- The pre-sets (§5.7) and their revisions: F14b–c revised by translator 1 (`תמיד־ביותר, לקורא (לך), הבא להצלחה`; *vijā́van*
  `מגופנו`); F12 and F13 kept; *asuratvá* `שְׂרָרָה` (never a transliteration: `אסורות` reads "forbidden"); *śuná* `מזל`
  (*śū́na* "lack" `חוסר`); *vánaspáti* `אדון־היער`; **√*manth* `חבץ`** ("churn"; the pre-set `חבט` "beat" was wrong);
  *araṇí* `עצי־השפשוף` (Book 7); *bhárgas* `יִפְעָה`.
- The removal of every Jamison attribution in the restarted part 3 (written without the commentary on disk).
- The consistency pass: 3rd-person imperatives without `נא` (Books 7 / 2's majority practice); √*kā* `השתוקק` and √*hary*
  `התאווה`; *iṣitá* `מוזעק`; √*jñā* `הכיר`; √*hā* `נטש`; ≈ 10 single lemmas aligned to Books 7 / 2. No Book 7 or Book 2
  line changed.
- Vocalizations against misreading: `הֶעֵר` (*jā́gr̥vi*, four lines), `אֵלֶּה` in a hymn to the gods, `שָׂם`.

## Questions for the user
1. **Jamison's commentary is no longer reachable by script** (CrowdSec bot challenge since December 2026). Parts 3–7
   were checked against `tr` (Griffith, Geldner, Grassmann, Elizarenkova, Renou) and the dictionaries only. If you want
   it for the later Rigveda books, a person can save the PDFs from a browser into `sources/Jamison--Rigveda-commentary/`.
2. The network: TITUS (`titus.fkidg1.uni-frankfurt.de`) and several other hosts were unreachable on 2026-12-18 (the
   operator's list); the ŚB / AB bases and `selftest` need TITUS.
3. Readings in the lines, alternatives in the notes (marked `(?)` where uncertain): 3.1.1ab *vákṣi*; 3.1.6a *ánadant*;
   3.9.5d *mathitá* ("churned", not "stolen"); 3.31.1–2 (the father–daughter riddle); 3.34.7c Vivasvant (name, not "the
   sacrificer"); 3.38 (the riddle hymn); 3.55.2a *juhuranta* √*hvr̥* "lead astray" (against Zurich's √*hr̥̄*); 3.62.5c
   *cake*; 3.62.10 *dhīmahi* √*dhā* "may we receive".

## Problems and skipped items
- **Quota stop:** translator 3 failed on the 5-hour limit (HTTP 429, "resets 3am UTC") at ≈ 00:30 UTC on 2026-11-16,
  after drafting 3.18–3.28 – the gate had said GO (`allowed`) before it. The session was next woken on 2026-12-14 20:17 UTC
  (outside the ranges, after VM restarts): it committed the partial work as a save (a685d9df) and sent the parent
  `RUN PAUSED`; the parent resumed it in range A on 2026-12-18. A sub-agent stopped before a VM change cannot be resumed:
  its part was restarted from the disk.
- **A fresh VM:** Jamison (bot challenge) and TITUS (unreachable) could not be restored; the tool was taught to skip a
  missing base in its corpus-wide steps.
- Not done: the print layout module (a layout session); the parallels index is generated, not reviewed by hand; the
  parallels table in `project.md` is the generator's.

## Cross-corpus splits left for the lead
- **Proposed changes in Books 7 / 2** (from the consistency pass; not touched): 7.25.5b, 7.29.1d, 7.32.5a, 7.91.2c,
  7.94.9b, 7.95.4c √*yā* 2 → `התחנן`; 2.3.10c, 2.10.6a √*jñā* → `הכיר`; 2.10.1b `במדרך הרוויה` → `בעקבות הרוויה`; 7.32.16d
  √*vr̥* → `חוסמים`; 7.2.5d → `כרווקות`; 7.21.3c √*vañc* → `התפתלו`; 2.14.3d *vástra* → `בבגדים`; Book 2's `נוסע` (5 lines)
  for √*yā*; a corpus rule on `נא` with 3rd-person imperatives (Book 2: 26 with it, Book 7: 15 outside the Āprī copies).
- **Kept in Book 3, recorded at their lines:** *jániman* `לידה` / Book 7 `דורות`; √*vañc*; *yogyā́* `רתמה` / Book 7
  `מפעל`; *ágra* `קצה`; *sápti* `רתום` / Books 7, 2 `סוס־מרוץ`; *kukṣí* `לחיים`; *pakvá* `אפוי` / `בשל`; *padá* `עקבות` /
  `מדרך`; *védas* `ידע` / `רכוש`; ví √*muc* `התיר` (also √*sā*'s) / √*muc* `שחרר`; `משכן` for *ásta* and *sadhástha*;
  *sunīthá* / *supráṇīti* both `טוב־ההנהגה` (Book 2); *subhága* `טוב־המזל` beside *śuná* `מזל`.
- **With the Kaṭha:** *araṇí* `עצי־השפשוף` (RV) against KU2 4.8a `מקלות האש` (the Kaṭha quotes 3.29.2).
