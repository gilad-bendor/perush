# Law and death in Greece (`חוק-ומוות-ביוון/`)

Round 15, run 4 (2026-12-27; `../translation-program.md`, "Round 15", GR1): what Greeks wrote on gold and on stone about purity, the household and the dead; the two laws and the oldest long tablets are of the 5th–4th centuries BCE, the latest tablet of the 2nd CE. No contact between these texts and Israel is known; the notes record a parallel as a shared concern, not as a source.

| Project | Key | Text | Date | Units | Base |
|---|---|---|---|---|---|
| `1-לוחיות-הזהב/` | GT | **The gold tablets**: 39 of the 44 leaves of Tzifopoulos's appendix | c. 400 BCE – 2nd c. CE (one earlier, doubtful: D1) | 157 verses | `../sources/Tzifopoulos-2010--Paradise-Earned/` (CC BY) |
| `2-חוק-הטהרה-של-קירנה/` | CY | **The cathartic law of Cyrene** (SEG 9.72), 158 stone lines | last quarter of the 4th c. BCE | 59 clause groups | `../sources/IGCyr/` (CC BY-NC) |
| `3-חוקת-גורטין/` | GO | **The Law Code of Gortyn**, 12 columns, some 620 stone lines | 5th c. BCE, about the middle | 166 clause groups | Buck 1910, keyed by us: `../sources/Gortyn--public-domain-editions/` (PD). **Awaits a check against Willetts 1967** |

**Why one corpus:** three groups of documents, mostly in dialect, each written for use: to be laid in a grave, or cut on stone as law; they share a tool, a lexicon and the terms of the oath, the sacrifice and the clean. They do not belong in `../הסיודוס/` (epic) nor in `../חוקים-ובריתות/` (cuneiform and Hittite law), but both bind them: Hesiod's names, LXX renderings and reserved words are checked by the tool, and the law corpus's class terms (`בן חורין`, `עבד`, `אמה`, `אם` always) hold for Gortyn.

## Files
- `renderings.md` – names, terms, formulas, reserved words. `lexicon.tsv` – every word form with lemma and parse, by us.
- `greek_law_tools.py` – units / brief / build / verify / lexmap / grep / missing / selftest. `make_bases.py` – the three `base.tsv` from the sources.
- Per project: `base.tsv` (generated), **`lines.md` (the source of truth: line, one Hebrew item per Greek word, notes)**, `translation--intro.rtl.md`, `annotated--head.rtl.md`; generated: `annotated.rtl.md`, `translation.rtl.md`.
- `parallels-index.md` – key findings (by hand) and the table (generated).

## Reading order
The tablets (what the dying hoped), Cyrene (how the living stayed clean), Gortyn (what belonged to whom).
