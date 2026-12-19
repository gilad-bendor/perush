# Review of AB7.1-12 (Aitareya Brāhmaṇa 7.1–12) – Round 9 run 3, reviewer R2

Scope: all 263 DCS lines, read against the DCS line (lemma and morphology where a fix depended on them) and Keith 1920
(HOS 25, vii.1–12 = xxxi.1–xxxii.11) paragraph by paragraph; every Keith quotation in the notes checked against the
OCR text; notes, הקבלה bullets and intro scanned for echo words; gate hits (`טוב`, `ברך`, `קדש`) and the one name
escape checked.

## Counts (lines fixed)
| Kind | Lines |
|---|---|
| fidelity (a word misconstrued or doubled) | 3 (6.1b, 7.4b, 9.7a) |
| tense / mood / person / number | 1 (11.5d) |
| brackets / clause structure | 1 (12.8a) |
| consistency (one Hebrew per lemma; corpus precedent) | 1 (10.3d) |
| Hebrew / echo in `>` lines | 0 |
| notes, apparatus, intro | 6.1a, 6.1b, 6.4b, 8.4b, 9.7a, 11.5d (Keith misquoted or reworded); 2.7a, 6.1c, 7.1a, 1.2–12 פירוק glosses (71×), 4 הקבלה bullets, the intro |
| **total `>` lines** | **6** |

After the fixes: `build AB7.1-12`; `verify AB7.1-12 --strict` 0 problems, 0 repeated-line differences;
`check_bible_quotes.py` on the annotated, intro and built files 0.

## Fixed lines
| Label | Before | After | Why |
|---|---|---|---|
| 6.1b | `אחרי שיפריד, ישים את הקודמת ואת המאוחרת.` | `אחרי שירחיק את הקודמת, ישים את המאוחרת.` | *pūrvam* is the object of *udūhya*, *aparam* of *nidadhyāt* (Keith: "removing the former (fire) he should put down the other"); the draft made both objects of "put" |
| 7.4b | `יעלה (אותן) יחד (על עצי ההצתה); או שיציל את עצי־ההצתה או אוד` | `יעלה (אותן) יחד על עצי־ההצתה, או שיציל אוד` | *araṇī* was rendered twice (once added in brackets, once as the object of *mokṣayet*); it is the goal of *sam-āropayet* (Keith: "mount (the fires) on the two fire sticks or take out a fire brand") |
| 9.7a | `כששמע על חי קול (בשורת) מוות` | `ששמע, בעודו חי, את הקריאה "מת"` | *jīve mṛtaśabdam śrutvā*: he hears himself called dead while alive (Keith: "should live, hearing himself spoken of as dead") |
| 10.3d | `הוא כובש את עולמות האור` | `הוא זוכה בעולמות האור` | "winning a world" (*lokān jayati*) is `זכה ב־` (renderings §11.42, PRU / MUU); `כבש` stays for conquering the earth (AB8 21–23) |
| 11.5d | `בימים האחרונים זובחים סוֹמָה` | `בימים האחרונים סוֹמָה זובח` | *somaḥ yajate*: nominative singular, active (Keith: "Soma sacrifices"); the draft made it an impersonal plural with Soma as object; the corrupt sense noted `?` |
| 12.8a | `– אחרי שהיה בדרך, או כשחזר, או יום יום?` | `, או כשחזר אחרי שהיה בדרך, או יום יום?` | *proṣya … pratyetya*: one case, "returning after an absence" (Keith); three cases, not four |

Notes:
- **Keith misquoted** (the quoted English is not in Keith's text): 6.1a ("if they take out a fire on to a fire" → Keith's
  "If they take out a fire (and put it with) a man's fire"), 6.1b ("he should separate them and set down first the one
  and then the other" → "removing the former (fire) he should put down the other"), 9.7a ("if he hears the cry of death
  over a living man" → "should live, hearing himself spoken of as dead"), 6.4b ("Agni Ksamavant" → "Agni the charred",
  with his "Ksamavant is doubtful"), 8.4b ("Agni Tapasvant, Janadvant, and Pavakavant" → "Agni, the fervid, connected
  with man, the purifying"). A quotation in a note must be copied from the file, never reconstructed.
- 71 פירוק glosses of *prāyaścitti* read `"תיקון, כפרה (על שגיאה בטקס)"`: the root כפר is reserved (§7.1) and the
  translator's own note (2.2c) says the rite is not atonement → `"תיקון (של שגיאה בטקס)"`.
- 2.7a note `דמות אדם` → `צורת אדם` (`דמות` reserved, §7.1); 6.1c and 7.1a notes and the intro `אש של כפר` / `(הכפר)` →
  `יישוב` (the line already avoids `כפר`); 7.1a `האשות הקדושות` → `אשות הזבח` (קדש gated to *médhya* / *yajñíya*).
- The four הקבלה bullets now say "מוטיב משותף לתרבויות שלא נפגשו" (2.7a, 5.2d, 10.3b, 12.2i; 5.2d had no
  shared-motif sentence).

## Checked and kept
- Gate hits: `הטוב` (1.2w *subrahmaṇyā*), `טוב` (3.3a *sūyavasa*), `לטוב` (12.8c *śreyas*, the Kaṭha's `הטוב`, KU1
  2.1a): licensed by the source. The name escape at 9.8a (*yamau* "twins", not Yama) is real and silences nothing else.
- 5.3b follows the base (Viṣṇu guards the ill-sacrificed, Varuṇa the well-sacrificed); Keith has the reverse – noted
  here, not changed (DCS = Aufrecht).
- 2.1b, 9.14a `יזבחו` for the causative *yājayet* (impersonal plural, as in AB7): kept.

## Base gaps
- **Confirmed:** 11.1a – after *tat āhuḥ* DCS lacks Keith's sentence "In that he fasts … 'May the gods eat my
  oblation'" (noted in the entry); 10.3c doubles half of 10.3b (Keith has it once); 7.3 (= AB 5.27) is not translated by
  Keith ("As in AB. v. 27").
- **None added.**

## Open questions
- 11.5b–d: Keith calls 11.5 corrupt; the Hebrew follows the base word for word, marked `?`.
- 2.8a: the numbers (*dvipañcāśe ca viṃśe ca*) differ from Keith's "a hundred and forty … fifty"; the literal Hebrew is
  kept with the translator's note.
