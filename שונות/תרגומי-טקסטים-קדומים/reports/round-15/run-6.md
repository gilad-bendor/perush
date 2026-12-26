# Round 15, run 6 – the Homeric Hymns, the whole collection (report)

Session `Round15/Run6`, branch `translation-round-15-run-6`, 2026-12-26, 07:51 to ≈ 10:10 UTC (range A), one agent at a time, no quota stop.

## Done
Plan row HH1: five new projects in `הסיודוס/`; **2,342 lines, all 33 hymns, a first draft. Each line was reviewed by a reader who first read the Greek blind, then read once more as Hebrew alone.**

| Project | KEY | Text | Lines |
|---|---|---|---|
| `4-ההימנון-לדמטר/` | DM | hymn 2, to Demeter | 498 |
| `5-ההימנון-לאפולון/` | AP | hymn 3, to Apollo | 552 |
| `6-ההימנון-להרמס/` | HR | hymn 4, to Hermes | 586 |
| `7-ההימנון-לאפרודיטה/` | AF | hymn 5, to Aphrodite | 293 |
| `8-ההימנונות-הקצרים/` | HY | hymns 1 and 6–33 | 413 |

- **Base:** Evelyn-White 1914 (Perseus); word analysis: the AGDT for Demeter, GLAUx (automatic) for the rest, our own for hymn 8, which GLAUx lacks. Commentary: Allen and Sikes 1904 (OCR).
- **What the manuscript has and what the editors supply** is told apart in the Hebrew: `[ ]` in the torn lines of Demeter (387–401, 462–470), `{השלמה}` for a line that only a modern editor wrote (137a, 403a; Apollo 81a, 317a, 402a, 539a–b; Hermes 91a, 409a–b, 526a, 568a–b; 31.15a), `{חשודה}` (Apollo 136–138, 18.12), `[…]` where lines are lost. The tool checks all of these against the base.
- **Hymn 1** has the 21 lines of the open edition; the papyrus lines found later stand only in copyrighted ones.
- **The folder's name stays `הסיודוס`.** The hymns share Hesiod's diction, base, tool and renderings; a rename would break published pages, print stubs and other corpora's links while runs work beside this one. `corpus.md` now has the title "Early Greek epic".
- **Files:** `renderings--homeric-hymns.md` (new, binding), `corpus.md`, `parallels-index.md` (26 lines with a parallel; key findings), five print stubs; tools `hesiod_tools.py`, `perseus2md.py`, `build_parallels_index.py`; five source folders with READMEs; the shared files.

## Readers
| Reader | Read | `>` lines changed | fidelity / consistency / Hebrew |
|---|---|---|---|
| R1: DM | 498, blind first | 21 (4 %) | 12 / 2 / 7 |
| R2: AP | 552, blind first | 30 (5 %) | 10 / 2 / 18 |
| R3: HR | 586, blind first | 39 (7 %) | 15 / 9 / 15 |
| R4: AF | 293, blind first | 26 (9 %) | 11 / 3 / 12 |
| R4: HY | 413, blind first | 34 (8 %), and AP 485 | 15 / 7 / 12 |
| Coordinator, from the traps, and HR 59 | the lines found | 16 | – |
| Last reader, the Hebrew alone: all five | 2,342 | 144 (50 of them only vocalized) | and some 30 sentences of prose |

Their files: `review-<KEY>.md` in the projects, `הסיודוס/review-last-reading--hymns.md`.
**What they found that mattered:** a verb of Demeter bent to the old English ("pry into" for "learn", 478); our introduction said that Hermes swears, but he only offers to; it gave the narrator's version of the pomegranate and not Persephone's; Anchises does not beg for his life but not to be left without strength; two background facts from memory (Dardanos, the Hyperboreans) were taken out; Demeter "pushed the old woman off her" (old age, 276).

## Verification
- `hesiod_tools.py verify --strict`, all eight keys: 0 problems; two repeated lines differ on purpose (DM 320 / HR 435, gender; TH 13 / AF 8, the clause before). `selftest`: 37 lines, 0 failures. `check_bible_quotes.py` on every file of the corpus and the guidelines: 0.
- `tools/verify_all.sh`: four fail, all known before this run (`hymn`, Etana, Maqlû, Erra I: eBL changed its editions; not re-based).
- The index: no hymn row is without a verse, and every verse named in the notes is in it.
- **Not checked:** the פירוק was made by script from the word analysis. Outside Demeter that analysis is automatic and errs in about one word of thirty; it was mended where a reader met an error, not word by word, so wrong cases and genders remain. The commentary was read beside the lines and at the cruxes, not whole. West's text (2003) was not available. The HTML and PDF pages were not looked at, and no layout modules were made.

## Key findings
With the lines: `הסיודוס/parallels-index.md`.

**The ancient mind**
- **A hymn may be an exchange:** the singer names the god, tells a story, greets it, and some then ask: a livelihood for the song, victory in the contest.
- **Demeter:** the father gives the daughter to his brother, against her will and far from her mother. The mother's answer is a famine that would have ended mankind and robbed the gods of their gifts; then Zeus acts.
- **Immortality fails men through a lack of understanding:** a mother looks and cries out; a goddess does not think of asking for youth.
- **Whoever has seen the rites is happy;** whoever has not has another lot after death.
- **The Muses sing** the gifts of the gods and the sufferings of men, who have no cure for death and no defence against old age.
- **A god may be laughed at and still be a god:** the newborn thief offers the great oath, Zeus laughs, and the quarrel ends in an exchange, the lyre for the herd.
- **Aphrodite** is overcome by her own power, so that she may not boast of it.

**The Bible** (no contact; motifs and words)
- ἁρπάζω, the verb of the snatching, is the Septuagint's for the daughters of Shiloh (Judg 21:21). κίθαρις is the `קַיתְרֹס` of Dan 3:5. The Ionians bear the name `יָוָן` (Gen 10).
- The stranger at the well (Gen 24:13); the land that gives no crop (Lev 26:20); stolen cattle, an oath and no witness, brought before the god (Exod 22:8–10).
- Aphrodite and the short hymns carry no parallel: none was found that the lines justify.

## Decisions taken (minor; `renderings--homeric-hymns.md`)
- χρηστήριον is `אורקל`, never a word of prophecy; νηός `מקדש` (the Septuagint's `הֵיכָל` in a note); Ionians `האיונים`, with `יָוָן` in the note; ὕμνος `הימנון`, though WD 657 has `רינה`; Helios and Dawn are translated names, as in Hesiod.
- Speeches carry no quotation marks, as in the whole corpus.
- In Demeter the narrator says that Hades "gave" the seed (372), Persephone that he forced her (413); the notes leave both standing.
- **Eleven lines of the three older poems were vocalized** (no word changed): TH 153, 259, 284, 879, 939; WD 80, 331, 563, 739; SH 5, 36. The layouts of these poems are now obsolete by their checksum.

## Questions for the user
None.

## Problems and skipped items
- **The first translator (DM) opened the whole English translation after line 89**, against the brief; from 90 on, R1's blind reading is the only independent control. After that the English stood behind a command that prints only compiled lines, and the others kept the order.
- R3 and R4 read blind from the Greek without the word parses. R2 compared with Evelyn-White only to line 330.
- Several of the agents read §5.2 of the guidelines only in part, though the briefs asked for its Greek and latest blocks.
- **Still doubtful, marked or noted at the line:** DM 23, 42, 205, 211, 228–229, 299–300, 328, 344–345, 364, 373; AP 5, 20, 53, 138, 162, 171, 208–213, 217, 231–238, 346, 402–403, 496, 539–541; HR 12, 41, 85–86, 133, 159, 188, 325, 336, 346, 357, 385, 407, 426–427, 457, 461, 473; AF 62–63, 87, 90, 163, 197, 244, 274–277; HY 1.2, 1.11, 7.55, 19.18, 24.4, 28.12, 29.9–12, 31.11–15a, 32.6, 33.13.
- Weak Hebrew for which nobody found better: `אמא` (DM 147), `ההומה` (Artemis), `משפטם` (AP 458), `עסק` (AP 397, 453).
- Hosts that were down (llds, CAB, web.archive, ORACC) cost this run nothing.

## Lines nobody read after their last change
- HR 157 (one word vocalized); TH 153, 259, 284, 879, 939; WD 80, 331, 563, 739; SH 5, 36 (one word vocalized in each).
- **The last reader's 144 lines** were read only by me, against the Greek, in a list of before and after; no independent reader has seen them. By label: `review-last-reading--hymns.md`, "Changed labels". The new and mended footnotes (13) and his sentences in introductions and findings: the findings were read by me, the rest by nobody.

## Cross-corpus splits left for the lead
| Word | In the hymns | Elsewhere | Suggested |
|---|---|---|---|
| ἄγε, ἄγετε | `אבל הָבָה` | `קדימה` (SH 108, 449) | move the Shield |
| μῆνις | `חרון` | `קצף` (SH 21) | move the Shield |
| ἔπεα πτερόεντα | `במילים מכונפות` | `במלים מכונפות` (SH 117, 326, 445) | plene, everywhere |
| ὕμνος | `הימנון` | `רינה` (WD 657, 662) | keep by sense |
| διαμπερές, of time | `בלי הפסק` | `מן הקצה אל הקצה` (TH 402), `תמיד` (WD) | by sense |
| χλωρός, of honey | `טרי` | `ירוק`, `חיוור` | keep by sense |
| μινύθω, of a person | `נמק` | `התמעט` (WD) | keep by sense |
| νηός / ναός | `מקדש` | LXX `הֵיכָל`, reserved | keep |

