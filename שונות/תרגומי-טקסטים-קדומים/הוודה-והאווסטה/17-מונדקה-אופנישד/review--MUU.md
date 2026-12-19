# Review of MUU (the Muṇḍaka Upaniṣad) – Round 9 run 3, reviewer R1

Scope: all 143 DCS lines, against the DCS base (lemma and morphology checked where a fix depended on them) and Hume
1921 verse by verse; notes, headings and intro scanned.

## Counts (lines fixed)
| Kind | Lines |
|---|---|
| fidelity | 0 |
| brackets | 1 |
| tense / mood | 1 |
| consistency (one Hebrew per lemma; corpus precedent) | 12 |
| Hebrew / echo (in the `>` lines; counted above where also consistency) | (2.1.9a, 3.2.1a, 3.2.8a, the four *divya* lines) |
| notes, headings, intro | 2 |
| **total** | **16** |

After the fixes: `build MUU`; `verify MUU --strict` 0 problems, 0 repeated-line differences; `check_bible_quotes.py` on
the annotated, intro and built files 0.

## Fixed lines
| Label | Before | After | Why |
|---|---|---|---|
| 1.1.3a | `הוא אמר אותה` | `הוא אמר (אותה)` | *prāha* has no object here (the line before is missing in DCS): the pronoun is added |
| 1.2.9a | `הנסכים הזוהרים` | `הנסכים רבי־הזוהר` | *suvarcas* `רב־זוהר` (RV 10.14.8d) |
| 1.2.13a | `חושבים התינוקות` | `חושבים הנערים` | *bāla* `נער` (KU1 2.6a); `תינוק` was a third Hebrew (the translator asked the reviewer) |
| 1.2.20a | `יאמר היודע` | `אומר היודע` | *provāca* is a perfect (DCS Tense=Past), not a future; read as a rule in the present (Hume "Teaches"); Śaṅkara's "should tell" in the פירוק |
| 2.1.3a | `אלוהי, חסר־צורה הוא האדם` | `שמימי, חסר־צורה הוא האדם` | *divya* `שמימי` (RV, 20+ lines; SVU 2.5b; Hume "heavenly"); `אלוהי` adds a theology the word does not carry |
| 2.2.13a | `בעיר־הנֹּסַח האלוהית` | `בעיר־הנֹּסַח השמימית` | *divya* (as above) |
| 3.1.10a | `גדול הוא, אלוהי,` | `גדול הוא, שמימי,` | *divya* (as above) |
| 3.2.15a | `אֶל האדם האלוהי` | `אֶל האדם השמימי` | *divya* (as above) |
| 2.1.9a | `ההקדשות` | `החניכות` | *dīkṣā* `חניכה` (§11.41); `ההקדשות` carried the root קדש, gated to *médhya* / *yajñíya* – it passed because the gate's form list (`gates`, line 74) has no `הקדש־` forms (`הקדשה`, `הקדשות`, `מוקדש`): reported to the coordinator |
| 2.2.9b | `כחץ – יהיה (איש) בו.` | `כחץ – יהיה (איש) עשוי ממנו.` | *tanmaya*: *-maya* `העשוי מ־` (§11.37; SVU 5.6b *tanmayāḥ* `עשויים ממנו`); the content word was only in the פירוק |
| 3.1.16a | `את העולם ההוא הוא כובש, ואת החשקים ההם` | `בעולם ההוא הוא זוכה, ובחשקים ההם` | "winning a world" (*lokaṃ jayati*) is `זכה ב־` in PRU 1.9c, 1.10a, 5.1c |
| 3.2.1a | `את משכן־הנֹּסַח` | `את תחום־הנֹּסַח` | *dhāman* `תחום` (RV; SVU 2.5b, 6.6b); `משכן` is the Tabernacle's word (the translator's `(?)`) |
| 3.2.8a | `אֶל משכן־הנֹּסַח` | `אֶל תחום־הנֹּסַח` | as above |
| 3.2.3a | `ומהרהר בהם` | `וחושב (עליהם)` | √*man* (`חושבים` at 1.2.12a, 1.2.15a); `הרהר` is √*īkṣ*'s (§11.36) |
| heading 2.1.1a–2.1.4a | `האדם האלוהי` | `האדם השמימי` | *divya* (as above) |
| intro | `והיודע ששוקע באדם האלוהי` | `והיודע שבא אֶל האדם השמימי` | *divya*; and the knower "goes to" (*upaiti*) the person – the rivers sink, not he |

## Base gaps
- Confirmed (DCS against Hume): 1.1.2ab missing; *satyavāhāya* (1.1.2cd) missing; *agrāhyam*, *avarṇam* (1.1.6) missing;
  *nāma* (1.1.9) missing; the closing *om* of DCS 1.2.4a is not in Hume; *ādadāyan* (DCS 1.2.7a) corrupt.
- No other gap: every other pāda of Hume's 64 verses is in the base.

## Checked and kept
- The copies: 1.2.12a ≈ KU1 2.5; 2.2.19–20 = KU2 5.15; 3.1.1a = SVU 4.6a+b; 3.1.2a–3a = SVU 4.7a–b; 3.2.5a–6b = KU1 2.23;
  3.2.15a with PRU 6.5's words; the formulas `אמר לו:`, `כחישורים בטבור המרכבה`, `זה נאמר בפסוק:`, `זו האמת:`.
- `טוב` in `>` lines only for *su-* (*sukṛta*) and *śreyas* (KU `טוב יותר`); no ברך; `חטא` for *pāpman* (prose, allowed).
- 1.2.3a *ācaratha*: DCS present indicative; translated as an exhortation (`עשו`, Hume "Follow them") – kept.

## Open questions (for the coordinator)
1. *kratu* in the list of rites: MUU 2.1.9a `הטקסים`, SVU 4.9a `הרצונות` (the one-Hebrew rule; RV `רצון`). The same
   context in two texts now has two Hebrews, and `הטקסים` is also *kriyā*'s here (3.1.6a, 3.2.19a `עושי הטקסים`). A
   recorded split *kratu* "rite" (`טקס`, with *kriyā* moved to `פעולה`?) or `רצון` in both – a decision for §11.
2. *yoṣit* `אישה` (2.1.8a) vs *yoṣā* `נערה` and *strī* `אישה` (SVU 4.3a): kept as the translator's `(?)` split.
3. *raśmi* `קרן` (1.2.8a–9a) vs `מיתר` (RV, ISA, PRU 1.6, 1.8): kept as the translator's sense split; the coordinator
   may prefer `מיתר` everywhere.
4. *bhāva* (pl.) `היויות` (2.1.2a, intro; SVU 6.4a `ההיויות`): an unusual plural of `היות`, kept to keep it apart from
   *bhuvana* `הוויה`.
