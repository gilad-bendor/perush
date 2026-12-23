# Round 11 – the lead's finalization: plan (2026-12-23)

Runs 1, 2, 3, 4 and 6 are merged; run 4 last (09:07 UTC); run 5 (the Chāndogya, `הוודה-והאווסטה/`) is drafting. Each batch owns its
corpora; the agents never run git; the lead commits each batch by path. Brief: `reports/round-9/harmonization-brief.md`, with §2 below.

## 1. The items (the runs' "Cross-corpus splits left for the lead" – read the full text in each report)
**Batch A – Egyptian** (`חכמה-ובריאה-במצרים/`, and the fifth-day dossier where a line is shared; `run-3.md`): the twelve rows of its last table.
The lead's view: one lemma with two Hebrews in one sense is aligned with the majority, unless the word is another lemma's (check it by `lexmap`);
Bastet and Kemet are names: one spelling each; mḏꜣ.t and Letopolis may stay as recorded splits. May start as soon as an agent slot is free.

**Batch B – Sumerian, Akkadian, Hittite** (`run-2.md`, ten bullets; `run-4.md`, when merged):
- *ni₂ te-en* `הצטנן` reads "caught a cold" in modern Hebrew: a reader must not laugh. `צינן את עצמו` (or `נרגע` if free), in every text that has it.
- *zeb* / *ze₂-ba*, *tuku* of a wife, *nesaĝ*, *maš₂-anše*, *muš₃*, *silim*, *nitalam* / *mu-ud-na*, *šen*: survey; keep a real split by sense.
- Grain and Sheep 187 `מצאת אוּתוּ`: vocalize (`מִצֵּאת`).
- *Run 4* (every item of its last section). First: **Ḫedammu HE 4:15 `וכחמור ישן`** reads "an old donkey"; it is `יָשֵׁן` "asleep" – in the myth corpus and
  in the fifth-day dossier's HD, both at once (`hittite_tools.py verify HE` keeps them identical). Then {MUNUS}ENSI, TUDITTUM, *malk-* ("spin"), SG 1:169,
  *ḫaḫḫal-*, *karap-*, *ark-*, *war-*, *šarā dā-*, *karš-*, *wellu-*, *galgalturi-*: align one lemma in one sense, keep a real split by sense.
- The older HPM editions with a missing clause number (GEBET 378.3 [28], 374 [1]; MYTH 345.I.3.1 [150], 348.I.3 [1], 324.4 [17]): look at the edition on disk;
  if a clause of the text was dropped by our converter, report it (the lead decides), do not translate it.

**Batch C – Vedic** (`הוודה-והאווסטה/`; `run-1.md`, seven items; `run-5.md`) – only after run 5 is merged:
- *bráhmaṇas páti* – the name in every book; √*bhuj* 2.28.9b; the sun masculine in 2.24.9d, 4.25.4b, 7.104.24d; `אַל` vocalized in the 53 lines
  of Books 7, 2, 3, 4; the names of Book 5 without a row in §3.1; the 48 rows of the index without a verse.
- **The bráhman change of ea5bf020 (ten Upaniṣads) had no independent reader:** a fresh reader goes over every changed `>` line and every
  introduction's paragraph (prefixes, agreement with a masculine name, a line that reads wrongly without the article).

Run 6 (the Zhouyi) left nothing to change.

## 2. Changes to the Round 9 brief
- The model of the format is `harmonization--2026-12-22.md`; the reports are those of `reports/round-11/`; write
  `reports/round-11/harmonization-batch-<X>.md`; the renderings line opens "2026-12-23 harmonization (after Round 11): …".
- Scratch: `/tmp/claude-0/s/742580000621/scratchpad/batch-<X>/`. Run your corpora's verifiers once **before** the first edit (guidelines §5.2, "The Round 10 finalization").
- Hosts that are down: CAB, ORACC, etcsl.orinst, web.archive.org, zora. A verifier that fails for a missing source is reported, not bent.

## 3. After the batches
- Every verifier and selftest; `check_bible_quotes.py` over the folder (fixed by the lead on 2026-12-23: it now reads `שמואל־ב` with a maqaf; 0 problems
  before the batches).
- `harmonization--2026-12-23.md`, guidelines §5.2 / §6.7, STATUS, history, tools.md, `final.md`; `branches.py finish --into-main`; the watchdog deleted;
  Round 12's session, if the special schedule or the ranges allow, with the user's words in its prompt.
