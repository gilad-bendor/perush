# Round 11, run 3 – papyrus Bremner-Rhind, the Victory Stela of Piye, the Heqanakht letters, letters to the dead (report)

Session: Round11/Run3 (child of the Round 11 orchestrator). Branch `translation-round-11-run-3`. Worked 2026-12-22 22:51 –
2026-12-23 ≈ 07:05 UTC, outside the time ranges, by the user's waiver relayed by the parent; one agent at a time.

## Done

Four new projects in `חכמה-ובריאה-במצרים/`, ten keys, **1,315 lines** (≈ 19,700 words), drafted by five translators, then read whole by
four independent reviewers who had translated none of it (**221 `>` lines changed**):

| Project | KEY | Text | Lines | Changed in review |
|---|---|---|---|---|
| `20-פפירוס-ברמנר-רינד/` | BR1 | the Songs of Isis and Nephthys | 455 | 19 |
| | BR2 | the colophon of the priest Nesmin | 41 | 0 |
| | BR3 | the ritual of Bringing out Sokar | 101 | 0 |
| | BR4 | the Book of Overthrowing Apophis, the ritual | 115 | 16 |
| | BR5 | the Book of Knowing the Creations of Re, told twice | 72 | 21 |
| | BR6 | the secret book and the last books against Apophis | 77 | 17 |
| | BR7 | the Names of Apophis, the figures to burn, the closing hymn | 60 | 4 |
| `21-אסטלת-הניצחון-של-פיי/` | PI | the Victory Stela of Piye: the captions and 159 lines | 178 | 66 |
| `22-מכתבי-חקא-נחט/` | HK | the Heqanakht letters I–IV, and the letter of the scribe Nakht (an appendix) | 135 | 43 |
| `23-מכתבים-אל-המתים/` | LD | letters to the dead: pLeiden I 371, oLouvre 698 | 81 | 35 |

Also: the fifth-day dossier's Apophis excerpt (17 lines) revised from the whole papyrus and kept identical by script; print
stubs; `corpus.md` rows; `renderings.md` §16 (keys, names, the litany, the gates, the merged proposals §16.7.1–§16.7.14);
`translator-brief--egyptian.md` §14; `egypt_tools.py` (ten keys, new gates, licences); both parallels indexes regenerated.
The option of the letters to the dead was **taken** (reason in project 23's `project.md`).

## Verification

- `egypt_tools.py verify --strict`, the whole corpus: 59 keys, 0 problems, 0 repeated-line differences. `selftest`: 69 lines, 0 failures.
- `dossier_tools.py verify --strict`: 0 problems; `verify BR4` / `verify BR7`: the 17 shared lines identical.
- `check_bible_quotes.py` over every `.md` of the Egyptian and the Ugaritic corpora: 0 problems.
- Not run here: the verifiers of the other corpora (untouched, except the dossier).

## Key findings

**The ancient mind**
- *Nothing that is, is safe.* The five texts of the papyrus share one fear, that what exists will stop existing, and one answer: a name said, a body
  gathered, a voice that is "true". Apophis is felled "for ever", yet his binding "is repeated" and he kneels in his "place of yesterday".
- *The creation is recited as a weapon.* The curses turn the story round: the god came to be, the enemy "shall not come to be" (thirty times, with the same
  verb); the god begets, the enemy shall not copulate; mankind came from the god's tears, and the tears are called up against the serpent.
- *Grief scolds.* The goddesses reproach the dead ("you found no matter against me") and call him home as a lover; he who left "not at his time" returns as
  the one who "shines at his time". Seth, the murderer there, fights for the sun in the Apophis books.
- *War as purity.* Piye's soldiers bathe before Thebes; "there is no strength for the strong without his knowledge", a phrase that passes from Amun to Piye.
  In the end only the one who is pure and eats no fish enters the palace. The stela calls five men "king" by one word, and so does the Hebrew.
- *Unguarded voices.* Heqanakht counts rations in a famine, threatens, and spoils one boy; "whatever is done to her is done to me", he says of his
  concubine. A widower sues his dead wife and never writes "you died". Nesmin was "priest of the gods who have no priest".

**Bible parallels** (all shared motifs, tagged; none a source)
- Piye 82, "two ways are before you: open – live; seal – die" ↔ Jer 21:8, both to a besieged city. Piye 53 "in your shade" ↔ Isa 30:2, in the chapter that names `חָנֵס`.
- Bremner-Rhind 23,15 ↔ Job 26:13 (the sky cleared and the serpent beaten in one breath); 23,7 ↔ Ps 68:3 (wax in the fire); 26,3 ↔ Jer 51:63; 26,16 ↔ Gen 1:22
  (the water-serpent cursed with barrenness, the biblical *tanninim* blessed); BR5 ↔ Ps 33:6, Isa 44:24 (creation by the mouth, "alone").
- The colophon 35 ↔ Ezek 29:5 ("not gathered", said there to Pharaoh); its father's name is built like Potiphera's, also a priest.
- The Songs ↔ Song 3 and 5, Ezek 8:14. HK 2.26 ↔ Qoh 9:4; 3.6 `אֵיפָה` ↔ Deut 25:14 [cognate]. LD ↔ Mic 6:3, and the Bible's refusal of the practice: Deut 26:14, 1 Sam 28:15, Isa 8:19, Ps 88:11.
- **False claims removed:** Piye 12 is "the god who *sends* us", not "who gives strength"; Memphis gives no haughty answer (86); the "one god … three gods" of
  BR5 is a count of father and children, no Trinity.

## Decisions taken

- Piye 150 ꜥmꜥm: `טמאים`; the usual "uncircumcised" in the note, which says what our base cannot show (no hieroglyphs).
- ḫpr.w `הֲוָויָה` in the creation, `צורה` in the Songs. The begetting (hand, seed, mouth) stands plainly.
- ḥbs.wt `פילגש`, with the dispute (concubine or new wife) in the note; "they have begun to eat people here" as a statement, its truth left open.
- Two of the dossier's Bible contacts dropped: they rested only on old Hebrew words (`להט` ↔ Ex 7:11, `קורבן` ↔ Lev 6:2).
- nm.t `בית־המטבחיים` in the stela as in the papyrus (the coordinator, at the merge).

## Questions for the user

None that blocks. Optional: a photograph or a hieroglyphic edition of Piye's line 150 would settle `טמאים` / `ערלים`.

## Problems and skipped items

- **Two 5-hour quota stops:** 2026-12-22 ≈ 23:15 UTC (reset 00:20; nothing was on disk, nothing lost) and 2026-12-23 ≈ 03:31 UTC (reset 05:20; 101 of 135 Heqanakht
  entries were on disk). Paid overage was never used. The machine restarted three times; no text was lost.
- **Not in the base:** Heqanakht's accounts (V–VII, P) and fragments; Bremner-Rhind 20,1–2. The survey's "account" is the letter of another scribe.
- No commentary or modern edition of these texts was on disk (Faulkner, Grimal, James, Allen are in copyright): the TLA's German is the only rank-3 check.
  Notes on myth, ritual and history rest on common knowledge, and each annotated file says so at its head.
- `sources_sync.py fetch` on this machine: the Lenzi PDF failed, some living editions show `CHANGED`; neither touches this run.
- The reviewers warn that "כמו כאן" may still stand in a few notes where the TLA has a past and we a present.

## Cross-corpus splits left for the lead

| Egyptian | Now | Elsewhere |
|---|---|---|
| dndn | `זעף` (BR) | `זעם` NU9 145.58 |
| sꜣw "smash" | `ניפץ` (BR) | `שבר` AM, AN |
| nm.t | `בית־המטבחיים` (BR, PI, BD 36) | `ספסל־הטבח` AM 15.3 |
| nnw / nn.wt | `לאות` (BR) | `רפיון` NU5 64L.36, if it is the same word |
| Bastet | `בָּאסְטֶת` (NU1, BR) | `בַּסְטֶת` NF 9 |
| ḥm-nṯr | `כוהן` | `משרת־האל` NU2 1.13 |
| sfj / nḫn | `תינוק` / `פעוט` (BR) | nḫn `תינוק` AN, IP |
| sḫm-jb | `נועז־לב` (HK, MR) | `שולט־הלב` IP 11,13 |
| ḫnti̯ | `הפליג דרומה` (HK, LR) | `העפיל דרומה` (SI, PI) |
| Km.t | `כֵּמֶת` always vocalized (PI) | mostly unvocalized |
| mḏꜣ.t | `ספר` (BR) | `מגילה` HC, UN, LR (by sense: could stay) |
| Letopolis | `סֶחֶם` (written Sḫm: PI, BR) | `חֶם` BD (could stay) |
