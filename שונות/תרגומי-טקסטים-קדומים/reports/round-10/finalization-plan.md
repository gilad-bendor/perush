# Round 10 – the lead's finalization: plan (2026-12-22, 22:00 UTC)

Runs 1–6 are merged; run 7 (the Young Avestan Yasna) still works in `הוודה-והאווסטה/`. One harmonization agent at a time
beside run 7's two. Each batch owns its corpora; the agents never run git; the lead commits each batch.
Brief: `reports/round-9/harmonization-brief.md`, with the changes in §2 below.

## 1. The items (the runs' "Cross-corpus splits left for the lead" – read the full text in each report)
**Batch A – Egyptian** (`חכמה-ובריאה-במצרים/`; `run-3.md`): every split listed there, and the two notation questions. The lead's
view: survey them; keep real sense splits; align one lemma with two Hebrews in one sense. *ḥmw* "steering oar" and *mꜣꜣ*
"see" especially. Notation: a lost stem with a surviving suffix (`[…]ו`) – follow what the guidelines or the older corpora
do already; if nothing decides, write the suffix as a word (`[…] שלו`) so that a reader can read it. A wholly restored
one-letter prefix (`[ו]`, `[ל]`): the same, the older practice decides.

**Batch B – Sumerian, Akkadian, Hittite** (`run-2.md`, `run-4.md`, `run-5.md`):
- *Run 2:* Asag `אַסַג` / `אֲסַכּוּ` (a Sumerian and an Akkadian form of one name: by the language of the text, if the survey
  bears it); *esi* `אֶבֶן־הָהָבְנִים`; *bur₁₂* `עקר` / `תלש`; *ten* `צינן` / `כיבה`; *sig₉* `הושיב` / `הטיל`; the drums *a₂-la₂*, *šem₃*;
  *ab₂-za-za*; the bracket rule for a restored light verb. **Three gates of `myth_tools.py`** (fix the tool, then restore the
  plain words): `כפרה` (SUD A8), `עפר` (A124), `ערוה`'s plene form.
- *Run 4:* every item listed there. The lead's view: the Hittite `משפט חתי` stays.
- *Run 5:* *nīru* → `עול` everywhere (Num 19:2), unless a line forbids it; *unnīnu* `שוועה` / `תחנונים` and *tāḫāzu* `מערכה` /
  `מלחמה` – the survey's majority decides, with the cognate and reservation rules; the other five are kept.

**Batch C – Vedic and Avestan** (`הוודה-והאווסטה/`; `run-1.md`, `run-6.md`, `run-7.md`): after run 7 is merged.

## 2. Changes to the Round 9 brief
- Read `harmonization--2026-12-19.md` as the model of the format, and the reports of `reports/round-10/`.
- Write `reports/round-10/harmonization-batch-<X>.md`; the renderings line opens "2026-12-22 harmonization (after Round 10): …".
- Scratch: `/tmp/claude-0/s/268722362467/scratchpad/batch-<X>/`. No range ends the work, but save as you go.
- Missing local sources: `tools/sources_sync.py` fetches one item (see its help); fetch only what your verifiers need. Hosts that
  are down: CAB, ORACC (upenn), etcsl.orinst, cdli.earth. A verifier that fails for a missing source is reported, not bent.

## 3. After the batches
Every verifier and selftest, `check_bible_quotes.py` over the folder; guidelines §5.2 / §6.7, STATUS, history, `final.md`;
`branches.py finish --into-main`; Round 11's session.
