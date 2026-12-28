# Round 16, run 6 – words in stone II: the Phoenician and Old Aramaic inscriptions (report)

Session `Round16/Run6`, branch `translation-round-16-run-6`, 2026-12-28, from 03:00 UTC (range B, under a weekly warning), one agent at a time, no quota stop.

## Done
Plan row LE3: `מילים-באבן/` projects 5–9, **15 stones, 250 lines, a first draft. Each line was reviewed by a reader who first read the stone blind; then one more reader read the Hebrew alone.**

| Project | KEY and text | Lines | Base |
|---|---|---|---|
| `5-מלכי-גבל/` | AH Aḥiram, YH Yeḥimilk, BE Elibaʿal, BS Shipiṭbaʿal, YM Yeḥawmilk | 2, 7, 3, 5, 15 | Dussaud 1924 (PD in the US); Wikipedia (CC BY-SA) for YH, BE, BS; Cooke 1903 (PD) |
| `6-מלכי-צידון/` | TB Tabnit, ES Eshmunazar | 8, 22 | Cooke |
| `7-מלכי-שמאל/` | KL Kilamuwa, HD Hadad, PN Panamuwa, BR Bar-Rakib | 16, 34, 23, 20 | Lidzbarski, *Ephemeris* III (PD); Cooke |
| `8-זכור-מלך-חמת/` | ZK Zakkur | 46 | Lidzbarski |
| `9-כומרי-נרב-ותימא/` | NA, NB the priests of Nerab; TM Taymāʾ | 14, 10, 25 | Cooke |

- **The plan's 380 lines are 250:** the plan's figure was an estimate; Karatepe's Phoenician side has no open edition, and the brief left it out.
- **The rule:** a stone is taken when 60 % of its lines keep two whole words (`stone_tools.py damage`). All pass; Zakkur is the border (28 of 46; its front 16 of 17).
- **Left out, by name:** no open base: Karatepe (KAI 26), the corner of Yeḥawmilk's stele joined after 1903 (the end of its curse). Broken or a few words: Abibaʿal (KAI 5), the graffito in Aḥiram's shaft (KAI 2), Kilamuwa's sheath (KAI 25), Bar-Rakib's smaller stones (KAI 217, 218), the building stamps of Bodashtart, Cooke's no. 70. By the brief: Tell Fekheriye, Sefire (Round 27).
- **Files:** the projects with their print stubs; `renderings.md` §7, `corpus.md`, `parallels-index.md`; `stone_tools.py` (fifteen keys, footnotes, `blind`, `damage`, `grep`, formulas); `tools/stone2_bases.py`; four source folders; the briefs `run-6--reviewer-brief.md`, `run-6--last-reader-brief.md`; the shared files.
- **The source of every column:** the letters, brackets and line numbers are the four editions', keyed by us from page images (Wikipedia's from its text); 17 departures stand in `corrections--phoenician-aramaic.tsv` with their reasons. Nothing of DEAPS or KAI is in a committed file but readings named in the corrections and notes.

## Readers
| Reader | Read | `>` lines changed | fidelity / consistency / Hebrew |
|---|---|---|---|
| 1: AH YH BE BS YM TB ES KL | 78, blind first | 32 (41 %) | 20 / 7 / 17 |
| 2: HD PN BR ZK NA NB TM | 172, blind first | 79 (46 %) | 53 / 12 / 37 |
| Last reader, the Hebrew alone, then the 111 corrections against the letters | 250 | 57 (23 %) | 51 for the ear, 6 of the corrections; 6 sentences of introductions, 7 headings, 26 footnotes, 7 sentences of key findings |

Their files: `מילים-באבן/review--PHOEN.md`, `review--ARAM.md`, `review--last-reading.md`. (A line changed in two passes counts in both.)
**What they found that mattered:** Hadad "gave into my hands" had been heard as "they gave into Hadad's hands" (HD 2, 8); "you will eat Panamuwa's soul" for "may Panamuwa's soul eat with you" (HD 17, 21); the prayer for long life heard as "a date"; "whoever you are" where our line had followed Cooke's "I adjure" against the stone's own object marker (ES 4, 20); two broken words that had been given a meaning (HD 20, ZK B6); a restoration of ours that was missing from the table of corrections (ZK B8).

## Verification
- `stone_tools.py verify --strict`: 0 problems on all 22 keys (the seven older texts too); `selftest` 0 failures; `check_bible_quotes.py` on the corpus and the shared files: 0.
- **The letters:** compared by script with DEAPS (consulted only): letter similarity .92–1.00 by stone, and each difference looked at was a difference of reading. The reviewers then held twelve of the fifteen against the page images and found no slip of the keying but in Zakkur (a bracket, and the unlisted restoration), both mended.
- The formula check: a formula that could not fire was found and mended; the lines where each of the eleven fires were printed.
- The index: 88 rows for these stones, as many as the notes' parallel bullets; none without a verse.
- `tools/verify_all.sh`: @VERIFY@
- **Not checked:** YH, BE and BS against a photograph (their base is Wikipedia's text); the HTML and PDF pages; no layout modules were made.

## Key findings
With the lines: `מילים-באבן/corpus.md`, "Projects 5–9".
**The ancient mind**
- **The curse shows what each man had to lose:** staff, throne and peace (Aḥiram's son); seed, and a bed with the *rpʾm* (Tabnit); root below and fruit above (Eshmunazar, taken before his time); the concord of two groups of people (Kilamuwa). Sin-zer-ibni alone adds a blessing: who guards mine, may his be guarded.
- **The grave speaks to a finder, "whoever you are",** and its defence is poverty: nothing was laid here.
- **The dead may be disturbed, lie with the *rpʾm*, or eat:** Panamuwa asks his heirs to say to Hadad, "may the soul of Panamuwa eat with you".

**The Bible**
- Zakkur besieged lifts his hands to Baʿalshamayin, is answered through seers (*ḥzyn*) with "do not fear, for I …, and I will deliver you"; the besieger is Bar-Hadad son of Hazael (2 Kgs 13:3).
- "By my father's *ṣdq* and my own" (PN 19, BR 4) beside Deut 9:5, the same root.
- Idioms shared word for word: root and fruit (Isa 37:31), wheat, *śōrāh* and barley (Isa 28:25), the winter house and the summer house (Amos 3:15), to hold the hem (Zech 8:23), to disturb the dead (1 Sam 28:15).

## Decisions taken (minor; `renderings.md` §7)
- *mmlkt* of a person is `שליט`, not `בן־מלוכה` (heard as a prince; the goddess made Yeḥawmilk a king). A footnote gives the literal word.
- *bʿlt gbl*, *bʿlšmyn* are names and stay so, with a footnote; the god *ṣlm* of Taymāʾ is `צַלְם`, never `צֶלֶם`.
- The stone line is the unit; a word cut by its end stands whole where it begins.
- Zakkur's god's speech has no closing quotation mark: the stone does not show where it ends.

## Questions for the user
None that stops the work. If the PDF of an open or bought edition of **Karatepe's Phoenician text** or of **Yeḥawmilk's joined corner** can be had, a session could add them.

## Problems and skipped items
- **The coordinator drafted all fifteen,** and had seen Cooke's English, printed under the text, while keying the bases. The reviewers' blind readings are the independent control; they say that such famous stones cannot be read quite blind.
- Reviewer 2 gathered the changes of its three passes in one sitting and ran `git status` once, against the brief; nothing was changed by it. The last reader had the letters in view (they stand under each line) and had seen the coordinator's suspects, which stood in the brief: next time in a file of their own.
- **Still doubtful, marked or noted at the line:** AH 2 (the last words); YM 4–5; ES 3 = 12, 4 = 20, 16–17; TB 4; KL 4, 6, 8; HD 1, 3, 4, 10–15, 19, 24, 26–34 as a whole; PN 2, 5, 7, 10, 18, 21; BR 16; ZK A2, A12, B5, B11; NA 10, 13; NB 5–6, 8; TM 4, 13, 18.
- Hosts that were down (zora, CAB, web.archive, HAL) cost this run nothing; Wikipedia answered 429 to quick requests and was asked slowly.

## Lines nobody read after their last change
**The last reader's 57 lines** and his 26 footnotes were read afterwards only by the coordinator, in one list; no independent reader has seen them: BE 2 · BS 4 · YM 2, 5, 8, 9, 11 · ES 1, 4, 5, 6, 9, 10, 11, 16, 19, 20, 22 · KL 7, 12 · HD 2, 8, 17, 20, 21, 22, 24, 27, 28, 33, 34 · PN 4, 7, 10, 12, 13, 15 · BR 3, 8 · ZK A4, A5, A12, A14, B5, B24 · NA 2, 9 · NB 1, 8, 9 · TM 2, 4, 10, 12, 16, 17, 18.

## Cross-corpus splits left for the lead
| Word | Here | Elsewhere | Suggested |
|---|---|---|---|
| *ʾrq* | `ארץ` | `קרקע` (the Elephantine papyri: a plot) | keep, by sense |
| *hdd* | `הֲדַד` in `בַּר־הֲדַד` (the Bible's Ben-Hadad) | `הַדַּד` the god (HD, and Ugarit) | keep: a king's name in its biblical form |
| *ʿštrt* | `עַשְׁתַּרְת` | `עַתְּתַרְת` (Ugarit), `עַשְׁתַּרְת` (Egypt) | keep: each language's own sound |
| *mmlkt* | `שַׁלִּיט` | `שַׁלִּיט` is *šlyṭ* in the papyri | keep; no line has both |
| *ʾrn*, *ḥlt*, *ʾrṣth* | `ארון`, all three | – | keep; the last is a guess and starred |
| *nṣb*, *swtʾ* (a guess) | `מצבה` | Ugaritic *nṣb*, *skn* `מצבה` | the same |
| *nsḥ* | `נסח` | Akk. *nasāḫu* `נסח` | the same |
| *ṣlm* the god | `צַלְם` | *ṣalmu* `צֶלֶם` | keep |
| *kmr* | `כומר` | `כומר` (papyri) | the same |

Rows without a verse: none.
