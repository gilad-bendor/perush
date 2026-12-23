# Round 11, run 4 – the Hittite rites of kingship and the dead (report)

Session `Round11/Run4: Hittite rites of kingship and the dead`, branch `translation-round-11-run-4`; 2026-12-23 03:30 – ≈ 09:15 UTC, outside the time ranges by
the user's waiver, one agent at a time.

## Done
Projects 2–5 of the corpus of Hittite rites (plan row HI3; candidates anatolia-19, -14, -17, -24): 12 keys, **2,689 entries**, a first draft, every text independently reviewed.
The corpus was **renamed `טקסי-שילוח-וטיהור/` → `טקסים-חתיים/`**, as the plan asked ("retitle"): its scope is now all the Hittite rites.

| Project | Text (key, CTH) | Entries | Base |
|---|---|---|---|
| `2-טקסי-המלוכה-הקדומים/` | the four Old Hittite rituals for the royal couple (RC, 416) | 268 | HPM, C. Montuori |
| | the palace-building ritual (PB, 414.1) | 224 | HPM, S. Görke |
| `3-טקסי-המתים-של-המלכים/` | the royal funerary ritual *šalliš waštaiš*: days 1–2, 8–9, 10–11, 12–13 (D1, D8, D10, D12, 450) | 170 + 139 + 62 + 271 | HPM, M. Kapełuś |
| | the bones brought home (BT, 451) | 25 | HPM, S. Görke |
| | the Journey of the Soul (JS, 457.7.1–3) | 132 | HPM, F. Fuscagni |
| `4-האלים-הקדמונים-ואלת-הלילה/` | the bloodstained house and the primeval gods (DG, 446) | 255 lines | our composite, TLHdig |
| | the new temple of the Deity of the Night (NG, 481) | 255 lines | our composite, TLHdig |
| `5-כעס-האל-ונדרי-המלכה/` | the oracle inquiry on the deity of Arušna (OA, 566) | 486 | HPM (HDivT), B. Christiansen |
| | dreams and vows of the royal couple (QV, 584; six tablets) | 402 lines | our composite, TLHdig |

**Left out by a measured rule** (by script; listed in each `project.md`, in the intros and in the tool's `OMIT`): sections where fewer than a quarter of the clauses keep two whole words – 122 clauses of RC, the funerary
ritual and JS; in QV, tablets and paragraphs of which too little survives (near misses: KUB 48.119, 48.126, 48.118, KBo 46.131).

Files: per project `annotated-<KEY>.rtl.md`, `translation--intro[-KEY].rtl.md`, `translation.rtl.md` (generated), `project.md` (scope, proposals, reviews, the generated parallels tables), `composite-*.tsv`; corpus `corpus.md`,
`renderings--kingship-and-dead.md` (K0–K5 and the machine tables), `translator-brief--kingship-and-dead.md`, `parallels-index.md` (273 rows, 171 of them new, key findings); four print stubs. Sources: 11 HPM editions (CC BY-SA), 9 TLHdig folders
(CC BY). Tools: `hittite_tools.py` (12 keys), `hpm2md.py` (kind HDIVT), the corpus's index builder (five projects). Shared files updated once.
**Changed outside the corpus:** the law table (licences for `נדר`, `טהר`, `קדש`, `נשא`, `נסך`, `שחט`, `מחץ`, `שבועה`; F2 scoped to the laws; the {D}UTU-ŠI name row), the myth table (`הבדיל` licensed for AN.NA "tin"; the Enkidu row), and
the renamed path in the law, myth, prayer and Vedic corpora (a path only; three files of `הוודה-והאווסטה/`, where run 1 works).

Process: four fresh translators one after another, each one's words merged and its gate gaps fixed before the next; then **four fresh reviewers, none of whom had drafted**:

| Review | Texts | Lines changed |
|---|---|---|
| R1 | RC, PB, BT, JS | 25 + 20 + 5 + 20 of 649 |
| R2 | D1, D8, D10, D12 | 13 + 25 + 11 + 41 of 642 |
| R3 | DG, NG | 43 + 36 of 510 |
| R4 | OA, QV | 33 + 42 of 888 |

Together **314 of 2,689 lines (12 %)**, counted by script against the drafts (a few of them vowels added by the coordinator). R2, R3 and R4 made three separate passes. R1 first folded them into one reading and was sent back for separate consistency and Hebrew
passes, which changed 33 more lines.

## Verification
- `tools/hittite_tools.py verify … --strict`: all 52 Hittite keys (the 40 older, the 12 new), 0 problems. Repeated-line notices only; the new ones (D1 / D8 3, OA 1) are justified in Proposals.
- `hittite_tools.py selftest`: 91 lines, 0 failures. `comp-check` DG, NG, QV: 0 problems. `build`: the clean files equal the `>` lines.
- The fifth-day dossier (`dossier_tools.py verify --strict`): 0 problems.
- `tools/check_bible_quotes.py` on every `.md` of the corpus and every `.md` the run changed: 0 problems.
- **Not checked:** the HTML / PDF pages of the stubs; no layout module for projects 2–5 (they print by the folder's default rule); `vedic_tools.py` (only a path in a note changed there); the CHD (no volume on disk).

## Key findings
**The ancient mind.**
- **Evil is a thing; the question is where it is, not who did it.** A house where blood was shed groans; the blood is dug out of its corners, given a body as "the god of blood", judged, harnessed and pushed away (DG). Nobody asks for the murderer.
- **The king's body is made and remade.** Goddesses of fate spin his years; he is remade of tin and iron while his house is built (PB). "The tongues of the inhabitants of the land" are spat onto an army of clay and buried (RC).
- **Death makes the king a god, and a danger.** "Whether the king or the queen becomes a god" opens the funeral. He receives an ox, a spring, a meadow that no one may contest, a plough, a vine; and he is asked: "be angry no more, and be good to your sons" (D12 232).
- **Gods are questioned, bargained with, divided and threatened.** A sick king's court asks the god of Arušna yes-and-no questions until each grievance has a name and a price (OA). A gift has the shape of the request: a silver city for a city that may burn, an ear for a god who listens (QV). The Deity
  of the Night is asked to keep her body and divide her divinity (NG 21). If the primeval gods judge falsely, the ground shall be their mortar and heaven the pestle (DG 32).
- **An unguarded voice**: the queen's dream-book, where Puduḫepa is called by her name, horsemen laugh at her, and an overdue vow is counted (QV C, D, E3).

**The Bible in the apparatus** (171 new rows; typological, never a source; the only cognates are place names and Akkadian loanwords):
- the earth that swallows blood (DG 38.7 ↔ Gen 4:11, where it cries out instead); chaff before the wind (DG 24.4 ↔ Ps 1:4), sin pulled like a cart (DG 42.6 ↔ Isa 5:18);
- a house cleansed with birds and water (DG ↔ Lev 14:49–53); the released bird (RC 148 ↔ Lev 14:7), here a messenger; evil under a lead lid (RC 265 ↔ Zech 5:8);
- how can a deity live in a house? (NG 21.5 ↔ 1 Kgs 8:27); blood, then holiness (NG 31.9–10 ↔ Exod 29:37, Lev 16:18–19); gods, not the dead, come up from the pit (DG 12.5, NG 12.7 ↔ 1 Sam 28:13);
- the wailing women, the broken bread, the cup (D1 ↔ Jer 9:16, 16:7), the gift to the dead (↔ Deut 26:14); the dead who can still be angry (D12 232 ↔ Qoh 9:6);
- suspects narrowed by yes and no (OA 285 ↔ 1 Sam 14:38), the sign reversed (OA 4 ↔ Judg 6:39); the conditional vow (QV A1.4–5 ↔ Gen 28:20, 1 Sam 1:11).
- **The plan's and the brief's famous details that the lines do not carry:** no threshing-floor is burned in the funeral; no line calls the queen "slighted" or the jewels "hidden"; no line of JS 2 says that those who do not recognize each other are the dead.

## Decisions taken (minor; recorded in `renderings--kingship-and-dead.md` and the `project.md` files)
- The funerary ritual stands here and not in `העולם-התחתון/` (a pointer there): it is a rite prescribed act by act. CTH 451 and 584 were added to the plan's list: they complete the funeral and the queen's side of the oracle.
- *āpi-* `שוחה`, never `אוב` (the comparison is in the notes); *pangawaš* EME `לשון הקהל`; EN SÍSKUR `אדון הטקס`; *šipant-* `ניסך` / `הקריב`; IKRUB `נדר`; the Hurrian exta terms and NG's obscure objects transliterated, not guessed.
- The speaker of RC, and the god of Arušna, are masculine by the default of Hebrew; the Deity of the Night is feminine (NG 24.3 addresses her so). Each intro says it.
- "He drinks": the text never says who, and the translation does not supply it.
- Readings that are ours alone (no open edition): all of DG, NG and QV at their cruxes; above all NG 21.6 (2nd person), NG *apē=ma* "but they", QV C1 (the dream of the father). OA 263–264 departs from HPM, with a note.

## Questions for the user
None.

## Problems and skipped items
- **Quota:** no stop. `allowed_warning` (five_hour) from ≈ 08:45 UTC; no overage. One pause was the session's own mistake: its first turn ended when the source fetch finished (≈ 03:31–05:20 UTC), until the parent's RESUME.
- DG, NG and QV have not been compared with the © editions (Otten, Collins, Miller, de Roos): not in hand. DG 25.9 and 31.5 and NG 1.1 could be improved from the duplicates (the composites were left as they are; `4-…/project.md`).
- HPM's composite of CTH 416 drops clause 250 (translated at 249); its composite of JS 1:40 drops *uriš* (translated from the manuscript).
- **Older Hittite editions with a missing clause number, not checked** – perhaps the same HPM gap: GEBET 378.3 [28], MYTH 345.I.3.1 [150]; and GEBET 374 [1], MYTH 348.I.3 [1], 324.4 [17].
- Two escapes remain (NG 14.3 *gangatai-*; QV C2.34, a half-broken verb).

## Cross-corpus splits left for the lead
- **A misreading in an older text, in two copies:** Ḫedammu HE 4:15 `וכחמור ישן` reads "an old donkey"; it is `יָשֵׁן` "asleep" (the myth corpus and the fifth-day dossier's HD; both must change at once).
- {MUNUS}ENSI: `השואלת` (here, as Sum. *ensi*) / `מגידה` (the prayers KZ, SH, KP, AA). TUDITTUM: `כְּבֵנָה` (here) / `סיכה` (AZ, PD).
- *malk-*: SR 15.9.1 `שוזרים`, here `טווים` ("spin"). SG 1:169 `מקריב` for a liquid (elsewhere `ניסך`).
- *ḫaḫḫal-* `זרד` (RC) / `שיח` (SG 1:16); *karap-* `בולע` (JS) / `יטרוף` (Laws); *ark-* `טיפס` (PB 36) / `עולה` (ZA 2.4); *war-* `נשרף` (DG) / `דולק` (AZ 60); *šarā dā-* `הרים` (the funerary ritual) / `לקח מעלה` (BT, RC); *karš-* `חתך` (the meadow) / `כרת` (the vine).
- *Āra* (the god "Permitted"): `אָרָה` here. *wellu-* / Ú.SAL: SI 2:82 `אחו` / here `כַּר`. *galgalturi-*: `מצלתיים` (HE, NG), while TLHdig glosses "tambourine(?)".
