# Review of ISA (the Īśā Upaniṣad) – Round 9 run 3, reviewer R3

Scope: all 36 GRETIL half-verse lines, word by word against the GRETIL text (no morphology: forms checked with MW where
a fix depended on them) and verse by verse against Hume 1921 (OCR lines 22225–22460); notes, headings and intro scanned
for the reserved and gated words; every Hume quotation in the notes compared with the OCR.

## Counts (lines fixed)
| Kind | Lines |
|---|---|
| fidelity | 0 |
| brackets | 0 |
| tense / mood | 0 |
| consistency | 1 (a note) |
| Hebrew | 1 |
| notes | 2 |
| **total** | **4** (1 `>` line) |

After the fixes: `build ISA`; `verify ISA --strict` 0 problems, 0 repeated-line differences; `check_bible_quotes.py` on
the annotated, intro and built files 0.

## Fixed lines
| Label | Before | After | Why |
|---|---|---|---|
| 13a | `מן אי־ההיווצרות` | `מאי־ההיווצרות` | Hebrew: `מן` before a word without the article |
| 12a (note) | "`היווצרות` ל־*bhúvana*" | "`הוויה` ל־*bhúvana*" | the note had the wrong word: *bhuvana* is `הוויה` (renderings §11.37) |
| 8b (הקבלה) | `אינו בורא מחוץ לעולם` | `אינו עומד מחוץ לעולם ועושה אותו` | the root ברא in a note |
| 16b (פירוק) | gloss `המבורך ביותר` | `המשובח ביותר` | the root ברך in a gloss (*kalyāṇa*, gated to *āśís* / *svastí*) |

## Checked and kept
- Tenses: 4a *āpnuvan* (imperfect; past), 7a *abhūt* (aorist; past), 8a *paryagāt* (aorist), 8b *vyadadhāt*
  (imperfect), 10a/13a *āhuḥ* (perfect of state; present), 10b *śuśruma*, *vicacakṣire* (perfect; past); 1b
  *bhuñjīthāḥ* optative `תיהנה`, *mā gṛdhaḥ* prohibitive; 15b, 16a, 17b, 18ab imperatives; 18b *vidhema* (F1's `נכבד`).
- Hume's wordings in the notes (1a, 1b, 2a, 2b, 3a–b, 4a–b, 5a, 6a–b, 7a–b, 8a–b, 9a–b, 10a–b, 11b, 12a, 13a, 14a,
  15a–b, 16a–b, 17a–b, 18a–b): all match the OCR.
- Repeated lines (9 ↔ 12, 10b = 13b, 11 ↔ 14; 10b ↔ KENA 1.7a): identical where the Sanskrit is.
- The הקבלה bullets (Jer 23:23–24, Ex 20:13, Ps 139:7, Ps 104:19, Ex 33:20, Gen 3:19, Eccl 12:7) all say "shared
  motif, not a source", quotes verified by the tool.

## Base gaps
None: the 18 verses are all in GRETIL. The GRETIL slips the translator noted (8b *yāthātathyator 'thān*, 9b
*uvidyāyāṃ*, 10a *vidyayān yad*) are real and translated as corrected.

## Open questions (for the coordinator)
1. *raśmi* 16a `את מיתריך` (the sun's rays). §11.42 ruled *raśmi* `קרן` (ray) / `מיתר` (rein, string) by sense, but
   PRU 1.6, 1.8 (after R1) keep `מיתר` for the sun's rays and cite ISA 16; MUU 1.2.8a–9a has `קרן`. Kept here to stay
   with PRU; a decision for §11 (the sun's rays = reins in the RV, 7.36.1b).
2. *lip* `נדבק` (2b, of the deed) vs KU2 5.11a `נכתמת` (of the self): a split by subject recorded in the entry only.
3. 16a *yama* `יָמָה` (the name rule) where Hume has "Controller": kept, with the note.
