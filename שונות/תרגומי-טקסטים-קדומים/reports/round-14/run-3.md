# Round 14, run 3 – oaths and duties of the Hittites (report)

Session `Round14/Run3`, branch `translation-round-14-run-3`, 2026-12-25 21:54 to 2026-12-26 ≈ 01:15 UTC (range A), one agent at a time, no stop.

## Read this first
- **The plan's CTH 428 is a wrong number.** It is a broken battle ritual. The Second Military Oath is CTH 493, and that is what was translated.
- **Eight of the ten bases are our own composites.** HPM has an edition of CTH 493 and 272 only (looked up on 2026-12-25, section by section). No open modern translation exists of the other eight texts: the blind readings are their only control.

## Done
Plan row HI5, five new projects in `חוקים-ובריתות/`; **1,286 lines, a first draft, each line independently reviewed after a blind reading, then read once more as Hebrew alone.**

| Project | Text | Lines | Base |
|---|---|---|---|
| `10-השבועות-הצבאיות/` | the First Military Oath, CTH 427 (OS1) | 155 | our composite, lead KBo 53.33+ |
| | the Second, CTH 493 (OS2): the seven paragraphs that can be read | 34 | HPM |
| `11-דברי-המלך-למשרתיו/` | the king's reprimand of his nobles, CTH 272 (RD) | 34 | HPM |
| | the palace servants, the king's purity, CTH 265 (KS) | 59 | our composite |
| `12-מושל-הגבול-ראש-העיר-והצבא/` | the governor of the border, CTH 261 (BG) | 247 | our composite |
| | the mayor of Ḫattuša, CTH 257 (TM) | 109 | our composite, five tablets |
| | the army, CTH 259 (MI) | 45 | our composite |
| `13-שומרי-המלך/` | the bodyguard, CTH 262 (PG) | 262 | our composite, practically one tablet |
| `14-שבועות-האדונים-והסריסים/` | the oath of the lords, CTH 255.2 (OL) | 167 | our composite |
| | the oath of the eunuchs, CTH 255.1 (OC) | 174 | our composite |

- **The rule of choice, by script:** a text is taken when its best copies keep two whole words in at least 60 % of the lines, over some 30 lines; inside it a paragraph is left out when fewer than half of its lines can be read. OS2 fails the text rule (41 %) and was taken because the plan names it, with its seven readable paragraphs only.
- **Near misses, left out:** CTH 260 (KBo 51.4+, KUB 31.42), 268, 252, 258.1. **Too broken:** 251, 253, 254, 256, 263, 266, 267, 269–271, 275, 124.
- **Tools:** `hittite_tools.py` (ten keys, `DUTY_KEYS`), `hpm2md.py` (kind `KE`), the corpus's `build_parallels_index.py`. **Shared files:** `renderings--oaths-and-instructions.md` (new), `corpus.md`, the parallels index (91 rows, key findings), guidelines §5.2 and §6.7, STATUS, the plan row, history, the source registry, `tools.md`, two source READMEs, five print stubs.

## Readers
| Reader | Read | `>` lines changed | fidelity / consistency / Hebrew |
|---|---|---|---|
| R1, OS1 OS2 RD KS | 282, blind first | 44 (16 %) | 13 / 3 / 30 (two lines twice) |
| R1, BG TM MI | 401; BG blind, TM and MI not quite (below) | 67 (17 %) | 38 / 12 / 19 (two lines twice) |
| R2, TM again | 109, blind first | 9 (8 %) | 8 / 0 / 1 |
| R2, PG | 262, blind first but for seven lines | 68 (26 %) | 29 / 4 / 35 |
| R3, OL OC | 341, blind first | 143 (42 %) | 41 / 8 / 94 |
| Last reader 1, the Hebrew alone: OS1–BG | 529 | 90 (and 6 in PG, one string) | 14 new footnotes |
| Last reader 2: TM–OC | 757 | 72 | 35 new footnotes |

Their files: `review-<KEY>.md`, `review-last-reading.md` in the projects.
**What they found that mattered:** a present read as a past ("you keep saying", OL 12.5); a sentence cut at the wrong place (OC 23.4–23.5); the "mayor of Ḫatti", not "the obligation of Ḫatti" (TM 51.1); a guard who runs behind the others, not to them (PG 6.2–6.3); seven curses whose "as this wax melts –" was followed by "and whoever", so that the comparison never landed; the god, not his priest, to be "made anew" (BG 33.5).

## Verification
- `hittite_tools.py verify` of the ten keys `--strict`: 0 problems (two repeated lines differ, each explained in its entry); `selftest`: 115 lines, 0 failures; `comp-check` of the eight composites: 0; `check_bible_quotes.py` on the five projects and the shared files: 0.
- **`tools/verify_all.sh`: 85 checks, four fail, all known before this run:** Etana OB, Erra I, Maqlû, `hymn` SK1.2 (eBL changed its editions; not re-based).
- The index: none of the 91 new rows is without a verse; one verse in the notes is not in the index (Josh 1:4, at OS1, a name only). The 44 rows of the corpus without a verse are older.
- **Not checked:** photographs of the tablets; TLHdig's transliterations; the © editions; the HTML and PDF pages; no layout modules were made. BG was not read a second time against the Hittite.

## Key findings
With the verses: `parallels-index.md` and the `project.md` files.

**The ancient mind**
- **The curse is something one sees.** Wax melts, salt bursts, malt has no offspring, the fire goes out; the curse takes the verb of the thing, and the oaths themselves seize the man. In the Second Oath, of the wine, the text says "is" and not "like": "this is not wine, it is your blood".
- **The king's one-line argument to his nobles:** "you too are a tool, he too is a tool". He also lists what was taken, down to the cheeses.
- **Nothing in the bodyguard's day is left to chance**: to go out, a guard's request climbs from mouth to ear to the chief, and the king himself counts him.
- **The governor of the border** counts roads and enemies, measures firewood in fingers, repairs houses of gods, sees that every spring gets its offering, and judges by each town's own custom: here they used to kill, there to banish.
- **In the oaths to Tudḫaliya the offence is silence.** Whoever hears and does not tell comes under the same oath; and the disloyal are quoted ("am I not your lord's son too?", "on this tablet these words do not stand").

**The Bible** (shared motifs)
- The answer to a curse: `יהיה זה!`, a wish, where Deut 27 and Num 5:22 have `אָמֵן`; written in three paragraphs only.
- The figure full of water and the raised belly ↔ Num 5:27; the river that decides between clean and unclean ↔ Num 5, where the woman drinks.
- The judge: no favour, no gift, in the order of Deut 16:19. The old standing stone is set up, where Exod 23:24 breaks it.
- "Come, let us stand with another!" and the duty to report ↔ Deut 13:7–9: there another god, here another lord.

## Decisions taken (minor; `renderings--oaths-and-instructions.md`)
- LÚ.SAG `סריס` throughout; the introductions say that scholars disagree (eunuch, or courtier) and that the tablets do not decide.
- PG stands in the Hebrew present, prohibitions too: it describes a procedure.
- The refrain `תחת שבועת הָאֵל יונח!` (38 lines) was weighed by the reviewer and kept.
- *luštani-* "postern" `השער הקטן`: `פשפש` is heard "bedbug", and is that word in Esarhaddon's treaty.
- KUB 26.17+ (filed under CTH 261) and KBo 50.122 (under 255) belong to other texts and were not used.
- Changes in tables of finished texts: two names and one gate made narrower (Azzi, Dankuwa, Ḫapalla, Kaška), two licences wider (`דרש`, `ירא`); no finished line changed.

## Questions for the user
None.

## Problems and skipped items
- **R1's blind order broke for TM and MI:** closing BG it printed `project.md` to the end and saw their word lists. TM, the weakest text, was read blind again by someone new; **MI was not.**
- R2 saw our Hebrew of seven PG lines through a search (3.7, 16.3, 24.4, 25.4, 26.3, 38.1, 39.4), and knows the gist of the published edition from memory.
- The translator saved PG, OL and OC in one go each, not by sections, and read the Hebrew alone once per text.
- Last reader 2 ran git twice against the brief, read-only but for a fetch.
- One fragment (KBo 22.46) had been listed as KUB 22.46 and so credited to two texts; found by R3, corrected; no line had rested on it.
- **Not understood, and marked:** OS2 53–57; BG 12.1, 13.2, 19, 27.2, 36.8, 46.2, 47, 54; TM 5.5, 9.7, 16, 32, 34, 40, 51.3; MI 1.2, 3.3, 8.1–8.3; PG 1.6, 3.5–3.14, 27.1, 31.5, 34.3–34.4, 37.3–38.4, 40.2–40.5; OL 2.6, 11.4, 16.4–16.7, 23.7–23.10, 25.1–25.2; OC 11–13, 14.4–14.12, 20.7, 25.6, 28. Unknown words are transliterated with (?).
- **Unreachable hosts** (oracc, zora, llds, web.archive, cab): cost this run nothing. **Not consulted** (©): von Schuler 1957, Oettinger 1976, Güterbock – van den Hout 1991, Miller 2013.
- The one-off scripts that measured the copies and made the composites were not kept; the TSV files are the source, with the rule in each `project.md`.

## Lines nobody read after their last change
I read each of these in a list of before and after; no independent reader has.
- **OS1:** 2.2 2.4 2.5 3.2 3.6 4.5 5.6 6.1 6.3 6.5 6.9 7.4 7.9 7.10 9.10 10.5–10.8 11.1 12.3 12.4 14.3 14.4 14.6 15.4 15.10. **OS2:** 43. **RD:** 7 8 9 14 15 18 27 35. **KS:** 2.1 2.5 2.6 6.3 8.6.
- **BG:** 4.1 5.2 8.2 8.3 8.5 9.2–9.5 11.1 14.2 15.3–15.5 16.3 17.2 18.6 19.1–19.3 20.2 21.1 21.4 22.6 24.3 26.2 27.1 27.4 29.2 32.1 33.5 34.4 36.2–36.4 36.7 36.8 39.7 40.2 40.5 44.3 45.4 46.1 46.3 46.4 50.2 53.5 53.6 54.1–54.3.
- **TM:** 1.5 1.6 1.8 5.5 5.7 8.3 8.4 12.3 16.1 31.1 31.3 33.4 33.6 34.3 35.1. **MI:** 1.4 2.2–2.4 3.3–3.5 4.1 5.2 8.1 8.2.
- **PG:** 1.6 2.5 6.4 8.1 13.4 22.1 22.3 27.1 28.1 30.6 31.3 31.5 33.1 37.2 38.3 38.4 40.5 41.1 41.2 44.4 44.5 45.2 45.4 45.5 47.6 51.3.
- **OL:** 3.3 4.2 5.1 5.4 9.5 10.4 12.1 12.5 15.3 16.4 16.7 22.12 23.15. **OC:** 3.3 13.5 14.6 16.3 23.9 25.4 25.5.
- The 49 new footnotes, the last readers' changes in introductions and headings, and my key findings in `parallels-index.md`.
- **Additions in `( )` that rest on our notes, not on the Hittite, and deserve a look:** BG 15.5 `(כממונים)`, 19.1 `(החומה?)`, 27.1 `(העץ)`; MI 8.1 `(לטובת)`.

## Cross-corpus splits left for the lead
| Word | Here | Elsewhere | Suggested |
|---|---|---|---|
| *šarra-* | `עבר על` (an oath) | `חצה` (a line, a sea), `חילק` (a share) in the Laws, the Instructions, the myths | keep by sense; one verb in Hittite: a note is there |
| *ḫenkan* | `מוות` (of a man) | `מגפה` (of a land) in the prayers; `מוות` in the king texts | keep by sense |
| *pankur* | `*שבטו*` (OS1 9.9) | `הלהקה` (HT 8.5, a wolf's) | keep; HT's is an image |
| *ḫazziya-* of a tablet | `חָרַט` (RD 22) | `חרט` is *gulš-*'s; *ḫazziya-* elsewhere `פגע`, `חבט`, `ניגן` | keep: Hebrew has no third word |
| *zammurai-* | `*פוגע בכבוד*` (MI 6.2) | `בזז(?)` (IN 11.7, 18.19) | look again at IN |
| *daššu-*, *daššeš-* | `כבד` (a stone, OS2) | `חזק`, `עז` | keep by sense |
| *karši* | `*בנחרצות*` (fighting, MI) | `בגלוי` (speech, TP) | keep by sense |
| *luštani-* | `השער הקטן` | – | binding for later texts |

## Corrected after the report (the finalization, batch H, 2026-12-26)
The list of unread lines has 164 labels (not 168): 161 stand, three changed. MI was read truly blind by someone new: two lines changed. *zammurai-* is settled: `פגע ב־`, marked uncertain, in IN 11.7, 18.19 and MI 6.2. Four footnotes, some sentences of five introductions and of the findings were corrected (`harmonization-batch-H.md`).
