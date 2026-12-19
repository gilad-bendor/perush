# Review of AIU (the Aitareya Upaniṣad) – Round 9 run 3, reviewer R3

Scope: all 141 DCS lines, every verb form against the DCS morphology (`data AIU`) and every line against Hume 1921
(OCR lines 17711–18160); `lexmap` on every AIU lemma; notes, headings and intro scanned for the reserved and gated words;
every Hume quotation compared with the OCR.

## Counts (lines fixed)
| Kind | Lines |
|---|---|
| fidelity | 0 |
| brackets | 0 |
| tense / mood | 1 |
| consistency | 1 |
| Hebrew | 0 |
| notes / intro | 1 (intro) |
| **total** | **3** (2 `>` lines) |

After the fixes: `build AIU`; `verify AIU --strict` 0 problems, 0 repeated-line differences; `check_bible_quotes.py`
on the annotated, intro and built files 0.

## Fixed lines
| Label | Before | After | Why |
|---|---|---|---|
| 2.1.1a | `באָדָם זה נהיה תחילה לעובר` | `באָדָם זה נעשה תחילה לעובר` | *bhavati* is a present (DCS; Hume "becomes"); unvocalized `נהיה` reads as a past. `נעשה` is the corpus's present of √*bhū* (AB7.1-12 12.6a `אוכל־מזון, אדון־מזון הוא נעשה`; the same fix in TU1–3) |
| 2.4.1a | `למעשי־הזכות` | `למעשים הכשרים` | *puṇya* `כשר` (§11.40, PRU, KSU2 2.3.2a); `זכות` was a second Hebrew |
| intro | `"ולא היה דבר אחר ממצמץ"` | `"לא (היה) דבר אחר כלשהו מעפעף"` | the intro misquoted 1.1.1a: √*miṣ* is `מעפעף` (§11.36), `מצמץ` is ni-√*miṣ*'s (KENA 4.7a) |

## Checked and kept
- Every verb against DCS: the imperfects and perfects of the story past; the subjunctives 1.1.2a, 1.1.9a, 1.3.1a
  `אשלחה`, 1.2.3a *adāma* `נאכל`, 1.3.32a *prapadyai* `אכנס`; the conditionals 1.3.8a–1.3.26a *agrahaiṣyat* /
  *atrapsyat* `אילו … היה שבע`; 1.3.38a *vāvadiṣat* (Hume's first reading, his note quoted correctly); the presents of
  ch. 2 present; 2.3.1a gerundive `ראויה לטיפוח`.
- The feminine verbs for *ātmán* (§11.36), *devatā* `אֵלִים`, the formulaic three-line tries of 1.3.6a–1.3.26a, the
  repeats 1.2.5a = 1.2.7a, 1.3.43a = b: identical.
- 2.4.2a `משבאה בימים` (*vayogata*): the biblical idiom, tagged [equivalent] with Gen 24:1 – the source justifies it
  (*vayas* "age" + *gata* "gone"); kept.
- Hume quotations (1.1.1a … 3.4.1a, incl. the long notes at 1.3.34a, 1.3.37b, 1.3.38a, 2.5.1a, 3.3.5b): all match.
- 1.2.3a note names `מִשְׁכָּן` only as the rejected alternative to `מעון`: kept.

## Base gaps (DCS against Hume)
None missing. The base readings that differ from Hume are noted at their lines and translated from DCS: 1.2.20a
*abhiprajānīhi* (Hume emends after Böhtlingk; the `גם` follows the emendation – noted), 2.1.3a *strīṇām* for
*striyām*, 2.5.1a *adha* (DCS = the RV; Hume's printed texts *adhaḥ*).

## Open questions (for the coordinator)
1. *pāpa*: ISA 8a `חטא` (renderings §7.4 allows it in prose), TU2 2.9.5a `החטא`, but AB7.1-12 / AB8 `רע` 8×. One
   Hebrew, or *pāpa* `רע` / *pāpman* `חטא` as the AB has it – a decision for §11.
2. 1.2.20a: the Hebrew `גם` follows Hume's emended *api*, not DCS *ava abhiprajānīhi*; acceptable as noted, but it is
   the one place where the line follows the translation, not the base.
