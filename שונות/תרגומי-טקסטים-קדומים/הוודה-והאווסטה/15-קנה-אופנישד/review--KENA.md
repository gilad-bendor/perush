# Review of KENA (the Kena Upaniṣad) – Round 9 run 3, reviewer R3

Scope: all 83 DCS lines, every verb form against the DCS morphology (`data KENA`) and every line against Hume 1921
§§ 1–34 (OCR lines 20298–20670); notes, headings and intro scanned for the reserved and gated words; every Hume
quotation compared with the OCR.

## Counts (lines fixed)
| Kind | Lines |
|---|---|
| fidelity | 0 |
| brackets | 0 |
| tense / mood | 0 (1 פירוק gloss) |
| consistency | 0 |
| Hebrew | 0 |
| notes | 3 |
| **total** | **3** (no `>` line changed) |

After the fixes: `build KENA`; `verify KENA --strict` 0 problems, 0 repeated-line differences; `check_bible_quotes.py`
on the annotated, intro and built files 0.

## Fixed lines
| Label | Before | After | Why |
|---|---|---|---|
| 1.3a (תרגומים) | Hume: the syntax "`כמעט בלתי אפשרי`" | "apparently impossible" – `כנראה בלתי אפשרי` | Hume's note says "apparently impossible", not "almost": a misquotation |
| 3.5a (הקבלה) | `בדמות מוזרה` | `בצורה מוזרה` | `דמות` is reserved (§7.1), in notes too |
| 4.13b (פירוק) | *abrūma* "אאוריסט" | "אימפרפקט" | *abrūma* is the imperfect of √*brū* (the tense, past, unchanged) |

## Checked and kept
- Every verb against DCS: the perfects of narrative (3.1a *vijigye*, 3.4a *vijajñau*, 3.5a *prādurbabhūva*, 3.14a
  *nidadhau*, 3.15a *upapreyāya*, 3.32a *tirodadhe*, 4.2a/4.4b/4.6b *vidāṃcakāra*, 4.4a *paspṛśuḥ*) past; *veda*,
  *vidma*, *vettha* (perfects of state) present; the optatives 1.5a *anuśiṣyāt*, 3.13a *daheyam*, 3.24a *ādadīya*
  (`ילמד`, `אוכל`); the gerundives 2.2a *mīmāṃsyam*, 4.11a *upāsitavyam* (`עליך`, `יש ל־`); 4.1a *mahīyadhve* present
  (DCS; Hume's imperative noted).
- 2.2a `לא נודע` follows DCS *a viditam* against Hume's "it is known": the reversal is noted in the entry and the intro –
  right as a base-first rendering.
- The Kena refrain (1.8a–1.12a), the Agni / Vāyu / Indra scenes (3.7a–3.34a) and 4.4b = 4.6b: identical Hebrew where
  the Sanskrit is; 1.7a ↔ ISA 10b/13b differ only in *pūrveṣām* / *dhīrāṇām*.
- F15 with the pronoun inside (4.12a `מי שיודע זאת כך`, 4.15a `מי שיודע אותה כך`), as §11.36.

## Base gaps (DCS against Hume)
Confirmed, as the translator listed them: 4.1a lacks *sā* "she"; 4.10a lacks *abhīkṣṇaṃ saṃkalpaḥ* (Hume 30 "by which
one repeatedly remembers – that conception"); 4.15a lacks the repeated *pratitiṣṭhati*. 4.5a (*indraḥ* alone) is a DCS
line Hume does not render (noted). No other gap found.

## Open questions (for the coordinator)
1. *tatas* `משם` in 4.2a ("thereupon he knew", Hume) reads oddly in Hebrew; the corpus has `משם` 17×, `מכאן`, `ואז`
   once each. Kept; `מכאן ידע` would be the natural sense.
2. *svarga loka* `עולם האור` (4.15a) beside `האור` / `אל עולם האור` elsewhere: the same Hebrew, fine.
