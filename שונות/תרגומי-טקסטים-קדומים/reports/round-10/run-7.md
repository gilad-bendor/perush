# Round 10, run 7 (AVS1) – the Young Avestan Yasna: report

Session `session_01UnH1L4FJo6GdXifdAk2cC9` (title `Round10/Run7: the Young Avestan Yasna`), branch `translation-round-10-run-7`.
2026-12-22, 19:33 – ≈ 22:30 UTC, outside the time ranges by the user's one-time waiver. Two agents at a time (three for a short while, until the parent corrected the share). No quota stop: every gate said `allowed`, no
overage. All agents inherited the session's model.

## Done
**The plan row whole, and with it the whole Yasna (Y 0–72):** the Young Avestan chapters around the Gāthās, **3,054 lines** (15,463 words of Avestan; the plan's ≈ 12,300 was an estimate), every one drafted, annotated, independently
reviewed, and covered by a consistency pass.

| Project (`האווסטה/`) | KEYs | Lines | Content | `>` lines the reviewer changed |
|---|---|---|---|---|
| `4-פתיחת-הטקס/` | Y0–Y8 | 661 | the opening: the lords of time and the gods announced, invited, served; the communion | 6 |
| `5-מזמור-ההאומה/` | Y9–Y11 | 527 | the Hōm Yašt, Haoma's hymn | 26 |
| `6-ההצהרה-והפירושים/` | Y12–Y27 | 710 | the creed, the days of the month, the commentaries on the prayers, the pressing | 39 |
| `7-סיום-הטקס/` | Y42, Y52, Y55–Y72, FR | 1,156 | after the Gāthās: Sraoša, the house, the fire, the waters, the close; the frame lines | 93 |

Two additions to the plan's list, without which the Yasna would have holes: **Y 42**, and the Young Avestan frame lines around the Old Avestan texts (key `FR`: 28.0, 35.1, 41.8a, the hymn-closing formulas, 54.2).

Files: per project `annotated-<KEY>.rtl.md`, `translation--intro-…`, `translation--head`, the built `translation-<KEY>.rtl.md` and `translation.rtl.md`, `project.md`, a print stub. For the corpus: `renderings.md` §3.1, §8 (F20–F46), §12
(addendum), §13; `translator-brief--young-avestan.md`, `reviewer-brief--young-avestan.md`; `corpus.md`; `parallels-index.md` (52 rows); `avesta_tools.py` (keys, `convert-ya`, `prefill`, `rd`, new gates), `ya_convert.py`. Shared files:
STATUS, the plan row, guidelines §5.2 and §6.7, history, sources-registry §4.4y, tools, `domains.txt`, `fetch-recipes.tsv`, `MANIFEST.json`, `sources/.gitignore`, three source READMEs.

**Base text.** CAB, the plan's base, refuses connections. The base is Joseph H. Peterson's transcription of Geldner's edition (1886) from avesta.org (CC BY 4.0), decoded from its ASCII font encoding by a table and committed as
`sources/Avesta-org/yasna.tsv`. TITUS's e-text of the same edition is the control and the guide for the line division; it stays local and git-ignored, as its terms require. The two differ at 69 places, about 26 of them true
differences of reading (`yasna-variants.tsv`). What Geldner prints is translated every time it recurs; what he abbreviates with `…` is pointed to.

## Verification
- `avesta_tools.py verify --strict` (all keys, projects 1–7): **0 problems**; 29 repeated-line differences, listed for review and all justified (another governing verb, a repetition count, `…`, a quotation mark).
  **Not checked: the Old Avestan lines of projects 1–3 (except Y 27.13–15) against their base**, because CAB is down; for them the tool tests the annotated files only. To do where CAB answers: `convert`, then `verify`.
- `avesta_tools.py selftest`: 7 lines, 0 failures.
- `tools/check_bible_quotes.py` over `האווסטה/*/*.md` and `האווסטה/*.md`: **0 problems**.
- Y 27.13–15 (9 lines) compared with TITUS's main host: all match.
- `tools/sources_sync.py verify --only 'Avesta-org|TITUS/avest'`: 76 ok. A full `fetch`: 2,369 ok, 142 changed, 20 failed (CAB, the old TITUS mirror, two others known before), 44 skipped.
- **Reviews:** three independent reviewers, who read every line against the Avestan, changed **164 of 3,054 `>` lines (5 %)** and about 210 parse bullets. Most fixes were grammar (a promise read as an unreal condition, a compound split
  in two, a vocative read as a preposition), then "as in 1.3b" pointers that went wrong on homographs. The consistency pass changed 71 lines more.
- **Limits of the checking:** the consistency reader checked the ≈ 830 notes by script and did not read them whole (the reviewers had read them). Quotations of Mills and Darmesteter were checked by script and by sample. The
  print layout and the stubs' HTML pages were not looked at.

## Key findings
**What the text shows of the ancient mind.**
- **A list is an act.** The opening says one list of gods, hours, months and waters again and again, each time under a new verb: I announce, I invite, I hand over, we worship. Time is among those addressed: the hours of the day and
  the seasons are lords (*ratu*), and an offence against one of them is made good by praising it (1.21).
- **Haoma is a plant, a juice and a god at once,** and he talks. He asks to be pressed, rewards the first four men who pressed him with famous sons (Yima, Θraētaona, Kərəsāspa, Zaraϑuštra), and curses whoever keeps back his share,
  beside the cow and the horse with their own complaints (11.1–3). The hymn has humour, and a line between his intoxication and the drunkenness of wrath (10.8).
- **Faith is a spoken choice.** The creed (Y 12) says "I choose", and among its first promises is to stop stealing cattle and plundering villages. It gives all good things to Mazdā, is silent about where evil comes from, and does not
  mention the two spirits.
- **Among the oldest commentaries in the world:** Y 19–21 explain three short prayers word by word. The prayer was spoken before the sky, the water and the earth; the text does not say that it created them.
- **The human being has five parts** (26.4): life, outlook (*daēnā*), perception, soul and *frauuaṣ̌i*.
- **The war is fought in the house:** "may obedience overcome disobedience in this house, peace overcome strife, giving overcome not-giving" (60.5). The fire looks at the hands of everyone who passes: what does the friend bring the
  friend? (62.8). The waters are repaid for whatever harm was done to them (68). Sraoša has not slept since the two spirits made the creations (57).
- **The last word:** "one is the path" (72.11), probably a scribe's addition.

**The Bible in the apparatus** (52 rows in the index; 40 tagged bullets in the new projects: 23 [equivalent], 14 [divergence], 3 [cognate], no [absent]). Only the two loanwords below are historical contacts; the rest are shared motifs.
- [cognate] *dāta* "law" / `דָּת` (Ezra 7:12) at 0.10a and 1.13a, the Iranian word that Hebrew borrowed; *hiṇdu* / `הֹדּוּ` (Esth 1:1) at 57.29g.
- The Haoma hymn: Isa 49:10 (9.5b); Isa 65:20 (9.5c) [divergence: Yima's age without death is past, the prophet's is to come]; Ps 74:14 (9.8b, the three-headed dragon); Prov 31:6–7 (10.13c); Num 22:28 and Deut 25:4 (11.1, the animals complain).
- The creed and the commentaries: Josh 24:15, 23 (12.1); Isa 2:4 (12.9b); Prov 8:25 (19.2a); Gen 1:3 (19.8d) [divergence]; Deut 4:2 (19.7c); Gen 2:2 (16.3h).
- The rest: Deut 26:17 (0.1b), Num 5:22 (8.3d), Num 15 (1.21b), Ps 118:5 (8.8a), Ps 121:4 (57.16a), Lev 6:6 (62.3a), 1 Sam 7:6 (68.1a) [divergence], Jer 5:14 (71.8c), Ps 103:12 (71.15c), Ps 1:6 (72.11).

## Decisions taken (minor, by the coordinator)
- The base is the open transcription, with TITUS as control. Two readings follow TITUS: 12.7h *kauuā*, 19.6c *marō*. At 69.1d *vohu manō vahištəm* is kept, since both sources have it.
- *yazamaide* `ל־X אנו זובחים`; the liturgical words of renderings §13.4 are reserved (`אמן`, `תפילה`, `חטא`, `כפר`, `קטורת`, `מנחה` … never in a line); *daēuua* stays `אֵלִים`, as in the Gāthās; *xᵛarənah* `זוהר`; *ratu* `מכריע`; `ההקשבה תהיה כאן` without `נא`.
- 9.22–23 is translated as it stands: it names no heroes, and has "maidens long without a man", not "virgins".
- Disagreements between translators and reviewers are ruled in renderings §13.9, the consistency pass in §13.10.

## Questions for the user
None.

## Problems and skipped items
- **No quota stop.** CAB is down (see Verification).
- **Bartholomae was read through a poor OCR**, and no modern edition or translation of these chapters was available. The new readings at 9.26 and 10.12–14 rest on that OCR and deserve a check against the page images.
- Remarks in the notes about the Yašts and the Bundahišn are general knowledge: no Yašt text is on disk.
- A stray replacement broke `avesta_tools.py` in one local commit (da5f1d59), fixed in the next (14993fa0).
- `pd`'s chapter cuts of Mills and Darmesteter are unreliable at Y 11, 12, 13, 60, 71, 72 (noted in `tools.md`).

## Cross-corpus splits left for the lead
Full list: `האווסטה/renderings.md` §12, the 2026-12-22 addendum.
- **Inside the corpus** (the Old Avestan lines were not touched): *səuuišta* `הכביר ביותר` (28.5b, 33.11a), 34.8a *iϑiiejah* `אבדון` → `סכנה`, 44.15e *vananā* `ניצחון` → `הבסה`, 32.14c *dūraoša*.
- **Avestan / Vedic pairs with two Hebrew words:** *aojah* `עוז` / *ójas* `חוסן`; *uγra* `חזק` / *ugrá* `עז`; *sūra* `כביר` / *śū́ra* `גיבור`; *ama* `עוצמה` / *áma* `אימה`; *vərəϑrajan* / *vr̥trahán*; *zaotar* / *hótar* (kept 2026-11-13); *xšaϑra* `מלכות` /
  *kṣatrá* `שלטון`; *mada* `שיכרון` / *máda* `התבסמות`; *vadar* / *vádhar*; *t̰baēšah* `איבה` / *dvéṣas* `שנאה`; *srauuah* / *śrávas* `תהילה`; *vaiiu* `וָיוּ` / *vāyú* `הרוח`; *xšaēta* `מאיר` / Vd 2.20 `הזוהר`.
- **From run 6:** *asu* `חיוּת`, while Av. *ahu* stays `קיום` (`חיות` is *uštāna*'s here).
