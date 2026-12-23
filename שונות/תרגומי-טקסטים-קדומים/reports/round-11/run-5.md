# Round 11, run 5 – the Chāndogya Upaniṣad, whole: report

Session `session_01UnH1L27qXirNgUgpSmozHC` (title `Round11/Run5: the Chāndogya Upaniṣad`), branch `translation-round-11-run-5`.
2026-12-23, 07:00 – ≈ 11:15 UTC, outside the time ranges by the user's waiver. One agent at a time until 08:51 UTC, then two, as the parent allowed. One quota stop (below); no paid overage. All agents inherited the session's model.

## Done
**The plan row whole:** the Chāndogya Upaniṣad, `הוודה-והאווסטה/24-צהאנדוגיה-אופנישד/`: 8 prapāṭhakas, 154 khaṇḍas, 628 sections, **2,529 clauses**, every one drafted, annotated, independently reviewed and read again in the consistency pass.
(The plan's 3,235 apparently counted bold colophons and commentary lines too.)

| KEY | Clauses | Content | `>` lines the reviewer changed |
|---|---|---|---|
| CHU1 | 389 | the syllable *om* and the high chant; the golden person in the sun; the starving priest; the dogs' chant | 18 |
| CHU2 | 365 | the chant in everything; the ten melodies; the three branches of duty | 13 |
| CHU3 | 298 | the sun as the gods' honey; "all this is brahman"; a life as a sacrifice; the egg | 41 |
| CHU4 | 306 | the man under the cart; Satyakāma and his mother; the animals that teach; the silent priest | 36 |
| CHU5 | 342 | the quarrel of the breaths; the five fires and the two roads; Aśvapati | 26 |
| CHU6 | 279 | Uddālaka and his son: "that is what you are" | 32 |
| CHU7 | 293 | the ladder from the name to fullness | 44 |
| CHU8 | 257 | the small room in the heart; Indra's hundred and one years with Prajāpati | 20 |
| the whole | 2,529 | the consistency pass | 73 (and 8 in BAU and TU1) |

Files: per key `annotated-`, `translation--intro-`, the built `translation-<KEY>.rtl.md`, `notes--<KEY>.md`, `review--<KEY>.md`; for the project `project.md`, `translation--head.rtl.md` (the general introduction, with its own section on *bráhman*; no paragraph opens with bold),
`review--consistency.md`, the built `translation.rtl.md`; the print stub. For the corpus: `renderings.md` §3.1 (names), §5.12, §11.68; `translator-brief--chu.md`, `reviewer-brief--chu.md`; `corpus.md`; `parallels-index.md` (53 new rows and a key-findings paragraph); `vedic_tools.py` (eight keys, `convert_chu`).
Sources: GRETIL's TEI and `gretil_chu.tsv` (committed). Shared files, one commit at the end: STATUS, the plan row, guidelines §5.2 (a block) and §6.7 (a line), history, sources-registry, tools, the GRETIL and DCS READMEs, `fetch-recipes.tsv`.

**Base text.** The line is GRETIL's clause (the root text bold inside the commentary ascribed to Śaṅkara, CC BY-NC-SA), with DCS's lemma and morphology under each word. Compared in both directions with TITUS (local only) and with Hume 1921:
1. **Five sections stand in GRETIL without a number** and were missing from its root text: 3.15.5, 4.7.1, 4.7.2, 6.2.4, 8.3.5. DCS lacks the first four too. They are restored from the same file.
2. DCS does not analyse 2.13, 2.14 and 7.16; the translator parsed them, and a reviewer parsed them again.
3. Words missing in the e-text are supplied in `( )` with a note (5.10.5a, 7.8.2a, 8.4.1b); other slips are noted at their lines or in the key's notes. At 6.13.2n the line follows the base (*tat*), against Hume (*sat*); at 8.7.3f the transmitted "you lived" is translated "we", with a note.

## Verification
- `vedic_tools.py verify <every key but VD2> --strict` (410 keys): **0 problems**; 16 repeated-line differences. The one in the Chāndogya, 1.8.4e / 4g, is justified (a base slip); the other 15 stand in older texts and were not re-examined.
  **VD2 (Vīdēvdād 2) was not checked:** CAB's host refuses connections; this run did not touch it.
- `vedic_tools.py selftest`: 28 lines, 0 failures. The Bṛhadāraṇyaka's table came out byte-identical from the generalized converter.
- `tools/check_bible_quotes.py` (with the round's fix for book names with a maqaf) over every `.md` of `הוודה-והאווסטה/`, its print stubs and the changed shared files: **0 problems**.
- **Reviews:** four independent reviewers changed 230 `>` lines, the consistency reader 73. By the git diff 280 of the 2,529 lines (11 %) differ from their first draft, 250 of them in more than vowel signs and punctuation. The commonest fault was one word, *eva* ("only, itself"), left out or put on the wrong word; then other small words, words added without `( )`, mood and tense.
- Quotations of Hume were matched with the OCR by script; the mismatches (OCR noise, page breaks) were compared by eye.

## Key findings
**What the text shows of the ancient mind.** It is a book of the singers' school, and it starts from the one syllable they sing first. From there it asks again and again what a thing rests on, and its favourite movement is "more than that".
- **Teachers are where one does not look for them:** a man scratching himself under a cart, a bull, a fire, a goose, a diver-bird, a pack of dogs who sing for food (1.12, 4.1–4.8). A boy who does not know his father's house is accepted because he says so (4.4).
- **The unseen is tested, not asserted:** a fast of fifteen days that empties the memory and a meal that brings it back; a seed split until "nothing at all" is left; salt tasted at the edge and in the middle of the water (6.7, 6.12, 6.13).
- **Nobody makes the world.** Being thinks "may I be many" and lets heat, water and food out of itself (6.2); elsewhere non-being becomes an egg and splits (3.19). The father argues against the second story by name.
- **Learning does not cure grief** (7.1.3), and strength is ranked above understanding, food above strength (7.8–7.9): the ladder does not climb from body to spirit.
- **A wrong answer that satisfies is the danger:** the demon goes home content with his reflection in a bowl of water; Indra turns back three times with "I see nothing here to enjoy" (8.7–8.11).
- **Unguarded passages:** a priest eats leavings to stay alive and refuses the water, since for that he has a choice (1.10); sex as a chant (2.13); births "stinking" and "pleasant" by conduct, with the low caste beside the dog and the pig (5.10.7). They stand as the text has them, and the notes neither soften nor judge.

**The famous lines, read from the Sanskrit.** *tat tvam asi* is `זה מה שאתה`: *tat* is neuter, what it points to is disputed, and a footnote says so. *vācārambhaṇa* (6.1.4 and six copies) is a crux and marked as one in each copy. *Brahman* never stands alone in chapter 6. *bhūman* is `השפע`, "abundance", the noun of the word "more", not "the Infinite".

**The Bible in the apparatus** (53 rows, all typological): 6.2.1 and 3.19.1 against Gen 1:1–2, 1:7 and Deut 6:4 [divergence]; 6.10.1 against Qoh 1:7 (from sea to sea); 7.1.3 against Qoh 1:18; 7.8.1 against Qoh 9:16 (the opposite verdict); 6.16 against Num 5:28 (the ordeal); 3.14.3 against 1 Kgs 8:27; 3.17.4 against Mic 6:8; 4.5.1 against Num 22:28.

## Decisions taken (minor, by the coordinator)
- Eight keys, one per prapāṭhaka. The Bṛhadāraṇyaka's words bind wherever the Sanskrit is the same.
- *loha* `נחושת` in the whole text (6.1.5 sets it before iron; Hume has "iron" at 4.17.7, noted). *mahīyate* `זוכה לגדולה`, since `מתפאר` reads "boasts". *kila* `באמת`. *tejas* `זוהר` also where it makes one sweat, with a footnote.
- **Lines changed in finished texts:** BAU 1.3.24a, 3.9.28f, 6.2.3d, 6.3.13d; TU1 1.5.10a, 15a, 20a, 25a, 1.7.3a.
- The Brereton 1986 reading named in the footnote to *tat tvam asi* was confirmed by a web search; Olivelle's agreement with it was found only at second hand. Neither is on disk, and neither is quoted.

## Questions for the user
None that blocks anything. One choice the user may want to overrule: *tat tvam asi* as `זה מה שאתה` and not the familiar `אתה הוא`.

## Problems and skipped items
- **One quota stop:** the 5-hour limit ended both agents at ≈ 09:15 UTC (the translator in CHU8, the second reviewer in CHU4); the parent resumed the run at 10:22 and both went on from the disk. Nothing was lost.
- The reviewers compared the word analyses with DCS mostly by script, and read the commentary at the hard places, not throughout. The consistency reader read about 300 of some 3,000 cited labels beside the line they cite; the script checked that all of them exist.
- Not checked: that the Śatapatha Brāhmaṇa (10.6.1) also tells of Aśvapati (from memory, so it is not claimed in the text); the Muṇḍaka's section numbers as cited in the notes of the other Upaniṣads.
- The project has no layout module and prints by the folder's default rule. The HTML page of the stub was not looked at.
- `vedic_tools.py convert` without a key stops at VD2 on a machine without CAB; naming the keys works (noted in `tools.md`).

## Cross-corpus splits left for the lead
- *śuddha* `נקי` (BAU 5.5.2, 5.14.8; CHU 5.10.10, 7.26.2, beside *pūta* `מטוהר`) / `טהור` (KU 4.15a, ISA 8a, SVU 2.15b, MUU 3.1.13a, 15a, 16a): at least six lines to change if one word is wanted; `טהור` also renders *śuci* and *pavitra* there.
- *gati* alone `יעד` (CHU) / the phrase *paramā gatiḥ* `המטרה העליונה` (KU, BAU 4.3.32); *mahīyate* `התפאר` in KENA 3.2a, 4.1a (kept by sense).
- Recorded, no change proposed: *pāda* `רבע` / BAU `רגל`; *puṇḍarīka* `לוטוס` / BAU `לוטוס לבן`; *smara* `זיכרון` / KSU `כיסופים`; *śrī* `תפארת` / AB `הצלחה`; *citta*, *sattva*, *tīrtha*, *saṃstāva*, *prajāḥ* by sense; *so 'ham* `אני, אפוא` / BAU `אני`; *majjan* `המח` in SB1.2.3 8b.
