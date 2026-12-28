# Round 16, run 4 – the Hittite kings speak, II: Muršili II and his father (report)

Session `Round16/Run4`, branch `translation-round-16-run-4`, 2026-12-28, 01:34 to ≈ 03:35 UTC (range B), one agent at a time, no quota stop.

## Read this first
- **Three of the four texts (TY, TW, DS: 835 of 914 entries) stand on composites of our own, and no open edition or modern translation was on disk to hold them against.** Their only control is the blind reading. The printed editions (Goetze 1933 and Grélois 1988 for the Annals, Güterbock 1956 and del Monte 2009 for the Deeds) are under copyright and were not consulted. Some restorations in TY come from the parallel passages of the Comprehensive Annals; the `note` column of the TSV names each.
- **The Deeds of Šuppiluliuma are not translated whole.** 378 lines pass the measured rule, in five connected passages; some seventy tablets and fragments are left out.
- **The Comprehensive Annals (CTH 61.II) were not in this run** and are not begun.

## Done
Plan row HI8, three new projects in `כתבי-המלכים-החתיים/`: **914 entries, a first draft. Each was reviewed after a blind reading of the Hittite, then read once more as Hebrew alone.**

| Project | Text | Entries | Base |
|---|---|---|---|
| `5-דברי-עשר-השנים-של-מורשילי/` | the Ten-Year Annals of Muršili II, CTH 61.I (TY) | 286 | our composite, TLHdig |
| `6-מורשילי-המלכה-והדיבור-שהתמעט/` | the case against the queen, the Tawananna, CTH 70 (TW) | 171 | our composite, TLHdig |
| | the ritual after the king's speech "grew small", CTH 486 (SP) | 79 | HPM, S. Görke (CC BY-SA) |
| `7-מעשי-שופילוליומה/` | the Deeds of Šuppiluliuma I, CTH 40 (DS) | 378, in 31 §§ | our composite, TLHdig |

- **What is left out, by script.** TY and TW: a stretch in which fewer than half of the lines keep two whole words (TY: the end of year 7, year 8, the beginnings of years 3 and 9). DS: only runs of 20 lines or more, of which 70 % keep two whole words and a third keep four. The lists, with the near misses of DS, stand in the heads of the `composite-*.tsv` files.
- **Tools:** `hittite_tools.py` (keys TY, TW, SP, DS; formulas F90–F99; seven new traps), `build_parallels_index.py` (four keys).
- **Shared files:** `renderings.md` G7, `corpus.md`, `parallels-index.md` (41 new rows, 222 in all; "Key findings, part II"), guidelines §5.2 and §6.7, STATUS, the plan row, history, the source registry, `tools.md`, two source READMEs, three print stubs.

## Readers
| Reader | Read | `>` lines changed | fidelity / consistency / Hebrew |
|---|---|---|---|
| R1: TY | 286, blind first | 68 (24 %) | 62 / 4 / 7 (five lines counted twice) |
| R2: TW | 171, blind first | 44 (26 %) | 34 / 2 / 8 |
| R2: SP | 79, blind first | 15 (19 %) | 11 / 2 / 2 |
| R3: DS | 378, blind first | 121 (32 %) | 95 / 15 / 11 |
| Last reader, the Hebrew alone | 914 | 54 (TY 15, TW 17, SP 6, DS 16) | and 13 sentences of the introductions, 5 of the key findings, footnotes |
| Second reader, the changed lines | 281 | 10 (TY 3, TW 1, SP 1, DS 5) | and some notes and glosses |

Their files: `review-<KEY>.md`, `review-last-reading.md` in the projects, `5-…/review-changed-lines.md` (all four texts).
**What they found that mattered:** *namma* with "not" is "no more", and had been "and also not"; a participle with *ḫark-* is a plain past, and had been "was holding"; in DS 8.2–3 the land of Maša was the attacked and is the attacker; in DS 30.20 the Egyptians speak of a son of Šuppiluliuma, not of an heir for their dead king; `שעבדתי` ("I subjected") was heard as "that I worked"; a priestess's title was heard as "mother of God".

## Verification
- `hittite_tools.py verify --strict`, all Hittite texts: 0 problems (27 repeated-line differences, listed for a look, not errors); `selftest`: 141 lines, 0 failures.
- `check_bible_quotes.py` on every Markdown file of the run, shared files included: 0 problems.
- **`tools/verify_all.sh`: four checks fail, all known before this run:** Etana OB, Erra I, Maqlû, `hymn` SK1.2 (eBL changed its editions; not re-based).
- **After the merge of run 3, `persian` fails too on this machine** (17 problems). Its corpus here is identical to the parent's; the units named stand on TITUS, whose text is git-ignored and was not fetched here, so the checks find no Persian word to license the Hebrew. Run 3 reports 0 problems with the text on disk; I did not fetch it to confirm.
- **War formulas, counted by script:** "the gods ran before me" in 13 lines of TY and 7 of DS; "I overcame" in 22 lines; "this I did in one year" in 7; "there was no counting" in 4; no copy deviates.
- **Rows of the index without a verse:** three of the 41 new ones: TY 6.11, SP 20, DS 27.8. Each is the second half of a comparison whose verse stands in the row beside it.
- **Not checked:** photographs of the tablets; the printed editions; the Chicago dictionary; the HTML and PDF pages. No layout modules were made.

## Key findings
With the verses: `כתבי-המלכים-החתיים/parallels-index.md`, part II.

**The ancient mind**
- **A taunt is the frame of the Annals.** The enemies call the new king "a child"; he repeats the word to the goddess and to the king of Arzawa, and closes with what he did in ten years with his own hands.
- **Before the first campaign, the festivals.** The father's long war had let the goddess's festivals lapse; the son attends to them first.
- **War is told in fixed sentences, and what is not fixed stands out:** a log or brand thrown by the Storm-god that both sides saw; women kneeling, for whose sake he turned back.
- **A curse kills, and the gods who listened are asked why.** The case against the queen is a lawsuit in which the gods are not only the judges. The oracle determined that she be killed; the king gave her a house, bread and water, and asks about it.
- **A king tells his own failing:** thunder, fear, few words, neglect, dreams, and a mouth that "went to the side". The tablet names no illness.
- **A father's greatness is told with his doubts:** Šuppiluliuma does not trust the message of the Egyptian queen, and her answer is on record.

**The Bible** (shared motifs; the cognates are names: Egypt, Carchemish, perhaps Togarmah)
- Lev 16:21, 26 and SP 20–29: a hand on a living animal that is sent away, and washing; no words are spoken over it, and it goes to a god's house.
- 1 Kgs 15:13, 2:36 and TW 9: an old queen removed; a house to live in where death was due.
- 1 Sam 25 and TY 24: women go out and kneel, and the war is given up. Judg 11:27 and TY 14: the battle as a god's verdict.
- 1 Kgs 3:1 against DS 26: here Egypt's queen asks for a foreign king's son.

**What the literature says and the tablets do not:** Tutankhamun or Akhenaten, Ankhesenamun, a meteorite, an eclipse, a stroke. They stand in notes only, as the literature's.

## Decisions taken (minor; `renderings.md` G7)
- The second project is named after the tablet, "the speech that grew small", not "lost".
- *kalmišana-* `*אוּד*`, starred: the sign for wood stands before it; that it burned is our guess.
- *išḫanattalla-* `*אשת־דם*`; *kuwapi* with *man* `אי־פעם`.
- In three shared Hittite tables licences were widened for other spellings (silver as the name of Ḫatti, *pēter*, *tetḫ-*, *kumm-*).
- **Eight lines of finished texts changed,** vocalized only: HT 20.8 `הָרַע`; PC 15.3, AH 43 `נֶשֶׁק`; AH 4, BG 32.1, 32.2, 37.4 `יִרְאָה`; AH 129 `נָס`.

## Questions for the user
None.

## Problems and skipped items
- **The coordinator drafted all four texts itself, fast;** 27 % of the lines changed in the first review. The פירוק was put together by a script from the tablets' lexicon, so its glosses were wrong at homographs; the reviewers mended many (some eighty words in DS alone), and others may be left.
- **Limits of the blind readings:** R1 and R3 read the composite line, and looked at the single copies only for some lines; R2 and R3 wrote their readings in one go. R3 decided *arānzi* (24.6) and *auer* (24.1) without a dictionary. The second reader wrote no reading down for TY.
- **Not understood, or open, and marked:** TY 11.6, 15.3, 15.6, 17.3, 24.2–8 (restored after KBo 16.104+, which was not checked), 25.8; TW 5.6–14, 6.4, 7.18–19, 7.22, 9.2, 9.24, 9.25, 10.6, 10.18, 11.10–16; SP 34, 52, 72; DS 1.1, 3.11, 3.15, 3.24, 8.2–3, 9.5, 13.8–13, 24.1, 24.6, 26.14, 26.15, 27.3–6, 29.16, 29.19.

## Lines nobody read after their last change
- The second reader's ten: **TY** 11.9 25.8 33.2; **TW** 11.15; **SP** 74; **DS** 3.23 3.24 13.12 29.13 30.15.
- The eight older lines above (vowels only).
- The second reader's notes, and the last changes in the key findings.

## Cross-corpus splits left for the lead
| Word | Here | Elsewhere | Suggested |
|---|---|---|---|
| *išḫanattalla-* | `*אשת־דם*` (TW 11) | `קרוב־הדם` (HP 2:33) | the same case: one word; look at HP again |
| *piddai-* "flee" | `ברח` (DS 3.33, 25.17, 25.21) | `נס` (AH 129, KU 17, 30) | `ברח`, or `נָס` vocalized where it stays |
| Kaššiya | `קַשִׁיָּה` (DS 8.4, BG 39.5) | `גַּשִּׁיָּה` (AH) | one form; and is `כִּישִּׁיָּה` (TY 27.2) the same land? |
| *annala-*, *nanna-* of an animal | `ישן`; `נהג` | `הרחיק` for *nanna-* (2026-12-22) | by sense |
| NA.GAD | `נוקד` (DS 20.2) | `רועים` (the Laws' colophon, HLPT; corrected by batch H) | `נוקד` |
| *luli-* | `אגם` (DS 3.14) | `בריכה` (the Laws) | by sense |
| *išiyaḫḫ-* | `הלשין` / `גילה` | – | by sense |
| AN.ZA.GÀR | `מגדל` | `מגדל` (gated in the myths) | keep |
