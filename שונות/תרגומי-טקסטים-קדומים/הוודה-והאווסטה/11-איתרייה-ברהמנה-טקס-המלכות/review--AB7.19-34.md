# Review of AB7.19-34 (Aitareya Brāhmaṇa 7.19–34) – Round 9 run 3, reviewer R2

Scope: all 218 DCS lines, read against the DCS line (lemma and morphology where a fix depended on them) and Keith 1920
(HOS 25, vii.19–34 = xxxiv.1–xxxv.8) paragraph by paragraph; every Keith quotation in the notes checked against the
OCR text; notes, הקבלה bullets and intro scanned for echo words; the name escapes checked by removing them and
re-running `verify`.

## Counts (lines fixed)
| Kind | Lines |
|---|---|
| fidelity (subject / construction) | 3 (20.4a, 20.4b, 26.2a) |
| consistency (one Hebrew per lemma; corpus precedent) | 5 (20.2a, 20.2b, 20.5b, 26.5c, 32.4e) |
| Hebrew / echo in `>` lines | (20.2a, 20.2b `האלוהי`, counted above) |
| notes, apparatus | 20.1b, 22.1a (Keith misquoted), 20.4a, 26.2a, 26.5c, 20.5b (rewritten with the line), 33.1c (`האלוהי`), 4 הקבלה bullets |
| **total `>` lines** | **8** |

After the fixes: `build AB7.19-34`; `verify AB7.19-34 --strict` 0 problems, 0 repeated-line differences;
`check_bible_quotes.py` on the annotated, intro and built files 0.

## Fixed lines
| Label | Before | After | Why |
|---|---|---|---|
| 20.2a | `מן השלטון האלוהי יבקש` | `מן השלטון של האֵלִים יבקש` | *daiva* "of the gods": `של האֵלִים` (KSU *daiva parimara* `הגסיסה־סביב של האֵלִים`, §11.38); `אלוהי` adds a theology (R1's *divya* ruling, §11.42) |
| 20.2b | `השמש היא השלטון האלוהי;` | `השמש היא השלטון של האֵלִים;` | as 20.2a |
| 20.4a | `מה שהוא עושה כשביקשו ממנו – הולך (צעד) צפונה –` | `מה שהיא, כשמבקשים ממנה שם, זוחלת הלאה מעלה –` | the one asked is the sun (20.2b–3a; the translator's own note said so), not the king: the line read as if the king stepped north; *uttarām* adverbial "higher" (Keith: "being asked here he goes on his upward course", n.: "uttarām is adverbial"); "north" kept in the note `?` |
| 20.4b | `בזה הוא אומר: "אוֹם, כן, אני נותן."` | `בזה היא אומרת: "אוֹם, כן, אני נותנת."` | the sun's answer (feminine `שמש`, as in 20.2b–3a) |
| 20.5b | `מי שנשלח בידי הָאֵל סַוִיטָר` | `מי שהונע בידי הָאֵל סַוִיטָר` | *pra-√sū* "impel" = `הניע` (AB7 16.5b `בהנעות`, AB8 7.5a `בהנעת`); `שילח` is √*sṛj*'s (19.1a) |
| 26.2a | `אחרי שאכל נסוך (כשהוא) מן שאינם (אוכלי) הנסך` | `מי שאינו אוכל־נסך, אחרי שאכל נסוך` | *ahutād* is a nominative "non-eater of oblations" (19.1c *ahutādaḥ*; Keith "If he who is not an eater of the oblations were to eat"); DCS's ablative of *ahuta* gave a Hebrew that does not parse |
| 32.4e | `דלי־העץ` | `כלי־העץ` | *droṇakalaśa*: AB7 17.1f `כלי־העץ` (the first copy, Round 5) |
| 26.5c | `בזבח הם משלחים בזה את הזבח` | `בזבח הם מכניסים בזה את הזבח` | *api-ati-√arj* "hand over into" (Keith "They place the sacrifice in the sacrifice"), not √*sṛj* `שילח` (the translator's note derived it from √*sṛj*) |

Notes:
- **Keith misquoted:** 20.1b ("when about to be consecrated" → "when about to consecrate himself"), 20.4a ("in that,
  being asked, he moves northward" → "being asked here he goes on his upward course"), 22.1a ("a thing not won and to
  be won again" → Keith translates negatively, "These two libations are not a winning again of what has decayed"; the
  Hebrew follows Böhtlingk–Roth's dvandva, now said so).
- 33.1c note: Dadhikrā `הסוס האלוהי` → `הסוס השמימי`.
- The four הקבלה bullets (19.1a, 24.2a, 30.2b, 30.4d) now say "מוטיב משותף לתרבויות שלא נפגשו" (24.2a had none);
  30.2b's `(עץ כדמות המלך)` → `(העץ כסמל המלך)` (`דמות` reserved).

## Checked and kept
- The name escapes: 34.3a (Somāpa, not the god) and 34.9b (Somaka) silence only the Soma row – real.
- 27.1c–27.4b `המזבח` for *vedi* (§7.2: licensed); 23.1c / 24.1c *yaśas kīrti* `כבוד … תהילה` (§11.41).
- 28.1d *yena kṣatram samṛdhyate* follows the base (Keith "the holy power").
- The refrain `עזה נעשית ממלכתו, בלתי־מתנודדת – הקְשַׁטְרִיָּה בעל־הזבח, מי שלוגם כך את הלגימה הזאת` identical in 31.5b,
  33.3b, 34.4a, 34.10c (34.10c adds the doubled *yajamānaḥ*).

## Base gaps
- **Confirmed:** 23.3a *ye* for *yaḥ* (the translator's note). **None added** – Keith xxxiv–xxxv has nothing the DCS
  lines lack.

## Open questions
- 20.1b: *dīkṣiṣyamāṇam* is accusative (with *kṣatriyam*); the translator and Keith give it to the askers. Kept.
- 20.4a: *uttarām* "higher" (Keith) or "northward" (the sun's northern course).
