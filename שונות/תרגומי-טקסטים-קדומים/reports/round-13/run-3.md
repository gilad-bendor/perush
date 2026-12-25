# Round 13, run 3 (PA1): the Dhammapada, whole

2026-12-25, one agent at a time, one stop (the 5-hour limit, 10:51 to 12:10 UTC). The folder's first Pali text, in a new corpus: `הבודהיזם-הקדום/`, project `1-דהמפדה/`.

## Done
**All 423 verses, 26 chapters (keys D1–D26): 885 lines, drafted, reviewed and built**, with an introduction, 46 footnotes, 57 Bible parallels and a print stub.

- **Base:** SuttaCentral's Pali (CC0). **Control:** the critical edition of the Pali Text Society (1995), which GRETIL holds under CC BY-SA. It differs by more than spelling at 147 lines, and each difference is shown at its line. Left out of the base, by script: the commentary's story titles, the chapter colophons, the closing index, and one verse (416) printed twice.
- **The line is the half-verse**, as the PTS prints it. Measured: 80 % of the half-verses have a finite verb, against 53 % of the quarter-verses.
- **Tool:** `pali_tools.py` (base, dictionary, old commentary, sister texts, checks, builder). It holds one text; the next Pali run must generalize it.
- **Renderings:** `renderings.md`. Its §3 is the table of shared Indian words, which run 6 (the Jain text) can use now.
- **New sources:** SuttaCentral, the Digital Pali Dictionary, the PTS dictionary, the old Pali commentary, GRETIL's PTS edition and Udānavarga, Müller 1881. What may not be published is git-ignored, with recipes and manifest items.

## Verification
- `pali_tools.py verify all --strict`: 0 problems, 885 of 885 lines; `selftest`: OK. `check_bible_quotes.py` on the corpus and the guidelines: 0 problems. The new ignored sources match the manifest (9 of 9).
- **Two independent reviewers read every line blind**: each wrote its own reading to disk before opening our Hebrew.

| Reader | Lines | Changed | For the Pali | Consistency | For the Hebrew |
|---|---|---|---|---|---|
| R1 | D1–D13, 376 | 38 (10 %) | 7 | 3 | 28 |
| R2 | D14–D26, 509 | 85 (17 %) | 19 | 2 | 64 |
| R3, the Hebrew alone, then the reviewers' changes against the Pali | all 885 | 32 (4 %) | 2 (at that check) | | 30 |

- After R3 I changed one more line (29b). In all, 155 lines differ from the draft.
- **Not run:** `tools/verify_all.sh` for the other corpora. The restarted machine lost the source fetch, and this run touched no other corpus's files.

## Key findings
**The ancient mind**
1. **A deed ripens; nobody judges it** (1–2, 66–71, 119–120, 240). It follows like a wheel, waits like an ember under ash, has not curdled yet, eats its maker like rust. Good deeds wait for a man too, like relatives for a traveller (219–220).
2. **The heart is an animal** (33–37, 326): it flaps like a fish on land, alights where it likes, lies in a cave, and is tamed like an elephant.
3. **The best words are negations**: "non-neglect", "non-enmity". Enmity is quieted by its absence (5); the "love" of the familiar English is not in the line.
4. **Titles are taken from birth and dress and given to conduct** (256–270, 383–423): the elder, the monk, the silent one, the brahmin.
5. **The verses can shock and leave it so.** An "ingrate, housebreaker" is the highest of men (97), and a brahmin walks on untroubled "having killed mother and father" (294–295). Only the old commentary turns both into riddles; our lines say what the words say, and the notes name the commentary.
6. **Not to kill rests on likeness, not on a command** (129–130): all tremble at the stick, so a man should take himself as the measure.
7. **They are dry about people** (227, 252): the silent, the talkative and the moderate are all blamed; everyone hides his own fault as a gambler hides the losing die.

**The Bible** (shared motifs only; 48 equivalents, 9 divergences)
1. Prov 16:32 // 103: who conquers himself is greater than a conqueror.
2. Prov 26:27 // 125 and Ezek 18:20 // 165: evil returns to its own doer.
3. Lev 19:18 // 129: the other measured by oneself; there love, here not killing.
4. Prov 25:4 // 239: the smith and the silver; here a man cleans himself.
5. Ps 121:1 // 188: eyes lifted to the mountains in fear; both texts send the hope elsewhere.
6. Job 14:7 // 338, a divergence: the felled tree that sprouts again is hope there and danger here.
7. Exod 20:12 // 246: killing, lying, theft and adultery in one list; here not as commandments.

## Decisions taken
- **Three words stay as loans:** `דהרמה` (as "thing" `דבר`, as "nature" `טבע`; a note says that one word stands behind the three), `נירוונה`, `בודהה`. Everything else is translated.
- **The modern vocabulary of Buddhism is barred by script**: `קרמה`, `מודעות`, `מדיטציה`, `הארה`; also the wisdom books' own words (`אשרי`, `הבל`, `צדיק`, `רשע`, `כסיל`) and `חטא`, `סליחה`.
- *ākāsa* is `אוויר`, against the Vedic `חלל`, which today is "outer space".
- **29b** puts the verb before the simile, against the Pali order: the literal order had to be read twice.
- **353b** `(כמורה)` is an addition from the old commentary; the note says so.
- The old commentary is used only by name, in notes and footnotes; its stories are not used.
- 339b follows the PTS reading (with the Patna text), not the base.

## Questions for the user
None.

## Problems and skipped items
- **The old commentary was fetched only after the drafting.** Ten notes of D14–D26 were then corrected from it by R2.
- **Lines that stay uncertain:** 6a, 240b and 266b are starred. Open in the notes: 44a (scope), 72a, 100–102 (*attha*), 143a (question or statement), 209b, 218a, 254–255 (*ākāseva*), 257b, 279, 342, 345b, 389a, 421.
- **Rules bent by sub-agents:** the translator's three readings of part 1 were one combined pass, and it ran one read-only `git status`.
- **Not used:** the Gāndhārī and Patna texts serve as local lookups only; they were not compared systematically with our lines.
- **The stop and two machine restarts** lost no line.

## Lines nobody read after the reviews
- **33 lines:** R3's 32 (27a, 42b, 43b, 67a, 67b, 68a, 70a, 77a, 85b, 104a, 108a, 109a, 179b, 180a, 180b, 221b, 243a, 259a, 259c, 283a, 286a, 287a, 307a, 308b, 316b, 317b, 318b, 319b, 323b, 353b, 369a, 419a) and my 29b. I read each change and accept it. The wording changed most in 29b, 67b, 180a, 323b, 353b, 369a and 419a.
- **Five new footnotes** (48b, 105a, 164c, 254a, 324a) were read by me alone.
- **The key findings** here and at the head of `parallels-index.md` are mine; no independent reader has checked them against the lines.

## Cross-corpus splits left for the lead
Each is deliberate, with its reason in `renderings.md` §3; the first Hebrew is the Vedic corpus's.

| Word | Vedic corpus | Here |
|---|---|---|
| *dharma* | `משפט` | `דהרמה` |
| *ātman* | `נפש` | `עצמו` |
| *brahmacarya* | `הליכה־בברהמן` | `חיי הטוהר` |
| *mitra* | `רֵעַ` | `ידיד` |
| *moha* | `מבוכה` | `תעייה` |
| *puṇya* | `כשר` | `זכות` |
| *citta* | `תשומת־לב` | `לב` |
| *paṇḍita* | `מלומד` | `נבון` |
| *vijñāna* | `הבנה` | `הכרה` |
| *muni* | `מתבודד` | `השותק` |
| *śramaṇa* | `סגפן נודד` | `פָּרוּשׁ` |
| *śuddhi* | `ניקיון` | `הזדככות`, `זך` |
| *ākāśa* | `חלל` | `אוויר` |
| *sārathi* | `עגלון` | `רַכָּב` |
