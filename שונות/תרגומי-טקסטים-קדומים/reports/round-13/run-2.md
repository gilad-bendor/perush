# Round 13, run 2 (AK5): Akkadian wisdom and humour, the Divine Love Lyrics of Babylon

2026-12-23, 21:08 UTC to 2026-12-25, one agent at a time, two stops (the 5-hour limit, 23 December about 21:26 UTC; the user's pause, 24 December 07:20 to 25 December 07:18). Two corpora: `ספרות-החכמה-והצדיק-הסובל/` (projects 10–12) and `קולות-היום-יום/` (project 5).

## Done
**875 lines, all drafted, reviewed and built:**

| Project | Key | Text | Lines | Changed in review |
|---|---|---|---|---|
| wisdom `10-אב-ובנו` | FS | A Father and his Son | 311 | 20 |
| wisdom `11-לעג-ושנינה` | SK | The Scholars of Uruk | 63 | 23 |
| | CL | At the Cleaner's | 43 | 15 |
| | WK | On Wolves and Kings | 35 | 17 |
| wisdom `12-מלכי-קדם-ונמזיתרה` | BL | The Ballad of Early Rulers | 28 | 5 |
| | NZ | Enlil and Namzitara (S1–S27 from the Sumerian, ETCSL 5.7.1) | 57 | 17 |
| voices `5-שירי-האהבה-האלוהית` | DLS | The Divine Love Lyrics, 25 songs | 235 | 66 (both units) |
| | DLR | the ritual that quotes them | 103 | |

**Where the texts went, and why.** The Lyrics stand beside the Old Babylonian love lyrics, because they share the gates on the Song of Songs' words. The six others are wisdom texts by SEAL's own classification.

**The plan's 2,520 lines** counted every manuscript line. The Lyrics' 1,630 numbered lines on 46 tablets became one text of 338. In the wisdom texts one measured rule (`seal_texts.py base` prints it) left out stretches of six or more nearly lost lines: FS 59 lines (iii0'–iii5', aii14–aiii7, aiii12–aiv'10', vii1'–viii7', viii46'–base2), WK 35–45, NZ 4–15 and r33–l45. Near miss: **WK 44**, nearly whole (Sumuqan and the herding of the cattle), stands inside such a stretch.

**The composite of the Lyrics is ours.** SEAL edits each tablet alone. `dll_base.py` builds one song by song: the tablet with the most preserved words leads, and another tablet supplies what it lost. Six songs were too broken: WOL (3 lines), GRD (7, 2 readable), BRE (6, 3), CHA (5, 2), CRA (7, 3), KIS (6, 3); and RT2 column iv 1–34. The clean text opens with the ritual, then the songs.

**Files:** per project the annotated and clean files, intros, `project.md`, a print stub. Renderings: wisdom §15, voices §13. Parallels indexes rebuilt (1,908 and 603 rows) with new key findings (31–37; 25–30). Tools: `seal_texts.py`, `dll_base.py`; small additions to `wisdom_config.py`, `wisdom_tools.py`, `kol_tools.py`, the wisdom index builder and `tools/verify_all.sh`. Sources: 52 SEAL pages (recipes, manifest), ETCSL 5.7.1.

## Verification
- `wisdom_tools.py verify --strict`: 0 problems; `kol_tools.py verify … DLL --strict`: OK; `dll_base.py check`: 0; `check_bible_quotes.py` on both corpora's new files, the indexes and the guidelines: 0.
- **Three independent reviewers read every line blind**: each wrote a reading of all its lines to disk before opening our Hebrew. They changed 163 of 875 lines: FS 6 %, the five short texts 34 %, the Lyrics 20 %. Not every reviewer made the three later passes as three full readings: the Lyrics' reviewer checked consistency mostly by script.
- **A last reader** read the Hebrew alone, then the reviewers' changes against the source, and changed 27 lines.
- **`tools/verify_all.sh`, the whole folder:** what still fails is not from this run: Etana, Erra and Maqlû (known), `hymn` SK1.2 (eBL has changed the line since our copy: `[ša? anu …]` for `[anu …]`), `egypt` (2 problems in a corpus this run did not touch; not looked into).

## Key findings
**The ancient mind**
1. **A son asks why love of fathers was never decreed** (FS i60–62). Enlil said "let the father love the son"; why, he asks, was the reverse not said? The line is a question, neither a ban nor a refusal.
2. **Wisdom is "not precious" without luck** (FS i8–20): the sage kneels at the gate of the man with a guardian spirit.
3. **A father goes to a death without lament** (FS viii11'–15'), where no son or wife will weep and no friend will say "woe, my brother!". The lines do not call it bad. The text ends in curses on the son: a house and a wife, in vain.
4. **Two scribes insult each other, then wish it over** (SK 10–16): may the days, nights and years of quarrel go, and those of friendship stand.
5. **A cleaner answers a know-all customer in his own words** (CL): "do nothing of your own" (3) comes back as "put the labour on yourself" (35).
6. **Life runs down** (NZ 20–22), and nothing answers "where are the great kings?" (BL 11–17).
7. **Mockery inside a cult** (the Lyrics): jealousy is a named rite, performed, stopped and counted; crude insults of a woman's body are quoted outdoors on the way to the city gate; a ship of precious stones describes itself; the king drinks what the gods leave.

**The Bible**
1. **NZ 23:** 120 years are mankind's *ikkibu*, its forbidden bound (Gen 6:3, Deut 34:7).
2. **WAL 1–11:** "I will raise you like a wall", and five verbs returned in order (Song 8:9–10).
3. ***qinnayātu* "jealousies"** is the cognate of `קְנָאֹת` (Num 5:15); water given to drink and a loosened head stand near it (Num 5:18, 24), but who drinks is not said.
4. **KIN 10:** a house for the wise woman, wool for the foolish (Prov 14:1; the reverse of 31:13).
5. **FS iii13'–14', iv21'–25', base4:** honour as weight, contempt as lightness (1 Sam 2:30; Deut 27:16).
6. **FS iii56'–58':** whoever said "my guilt!" was released (Ps 32:5; Prov 28:13). It is said of any man, not of the son.
7. **BOA 4:** *kupru … kaprāku*, the noun and verb of Gen 6:14 [cognate].

## Decisions taken
- ***ḫiāṭu* = `חָקַר` in every corpus** (left open after Round 12). *barû* owns `בָּחַן` (some thirty lines, and the diviner), and five lines pair the two verbs as `חקר` // `בחן` (BG 48, 181; NM 37; NS 18; QN D+23). `סָקַר` is *ašāru*'s, `חִפֵּשׂ` *buʾʾû*'s, `בָּדַק` *sanāqu*'s. Two senses stay apart: "weigh out" `שָׁקַל` (Theodicy 53), the witch's "spy" `רִגֵּל` (Maqlû III 4, 134). Nothing changes in this run's two corpora. **Lines for the lead:**

| Corpus | Line | Now | Proposed |
|---|---|---|---|
| Gilgameš SB | I 5 (= flood references 5) | `[בחן]` | `[חקר]` |
| | I 19, XI 324 (= flood references 19) | `בחן את היסוד` | `חקור את היסוד` |
| | I 41 *ḫāʾiṭ kibrāti* | `בוחן קצות (הארץ)` | `חוקר קצות (הארץ)`, as SL1b.3 has for the same words |
| Atra-ḫasīs OB | I 75 | `בחן [את השער?]` | `חקר` |
| Enūma eliš | IV 141 (and its `renderings.md`, line 235) | `את הַזְּבוּל בדק` | `חקר` |
| Etana SB | I.23 (and the kings' `renderings.md`, 383, 388) | `בוחן` | `חוקר` |
| Erra | I 36 | `ו*חפש* את החוג` | `ו*חקור* את החוג` |
| Prayers to Ištar | AN.69 | `סקר את הליכותיו` | `חקר` |
| Assyrian prophecies | SAA 9 2 ii 32' (D stem) | `אחפש את הבלתי נאמנים` | `אחקור`; by sense `אחפש` may stay |

- *ikkibu* is `איסור` in NZ 23 (as MG 14), not `תועבה`. *aḫāzu* "marry" is `בעל` in FS, after Gilgameš. *šerru* `ילד`. *nazāru* and *ezēru* share `גידף`.
- Plain sexual words in the Lyrics: *biṣṣūru* `ערווה`, *rēmu* `רחם`, *niāku* `בא על`; one plain sentence in the note.
- Against SEAL: KIN 15–16 "in the teeth", not "in urine"; BOA 1 "I", not "lead"; SLE 1–2 "she is asleep"; BEA 9 "three times"; BL 19 a life without *light*, not "happiness".
- The gates of the Lyrics are licensed by our own **פירוק** lemmas, since SEAL gives none.

## Questions for the user
None.

## Problems and skipped items
- **My composite had thirteen wrong lines that its self-check could not see** (a word from the wrong tablet, a doubled clause, a lost ending). The translator found two and the reviewer eleven; each was checked against the witnesses and corrected. The check only proves that every word stands on some tablet.
- **A Father and his Son has no translation on disk in any language.** Our two readings are its only control, and both rest on SEAL's transliteration. Open: i9–10, i37, ii24–26, ii49–50, iii17', iii38'–40', iii51'–52', viii14', viii37', base3, base7, base14.
- **Weak texts:** On Wolves and Kings is mostly guesswork, and marked so. SK 22, 25, 39–42; CL 28–29, 36; NZ l38, r29–r32 rest on SEAL or are guesses. In the Lyrics about 130 lines carry an asterisk, and who says "he will say" in RIT.ii15, ii34, iii19, iii25 is open.
- **SEAL's page of the Ballad** translates seven lines after its line 23 that have no Akkadian there; they are not in our text.
- **Rules broken by sub-agents, all harmless:** four ran a read-only git command (`git status` or `git diff`); one opened SEAL's catalogue lines early; the Lyrics' translator opened the English after blocks of 48–58 lines instead of 40, always after its own Hebrew. The second translator folded two of its three readings into one, so its texts went to a reviewer told to look for that.
- **The stops lost no drafted line.** The source fetch died with the machine twice; until it ended, `wisdom_tools.py verify` showed 212 false problems on old texts. On this machine CAB does not answer, and some PDFs are missing.

## Lines nobody read after the reviews
- No independent reader has seen the last reader's 27 lines. I read each against its parse and accept them: FS i8, ii25, aii12, base4; SK 15, 36, 47, 52, 59; CL 41; KIN.7, 8, 14, 15, 16; ELL.2–5; DON.5; BOA.3; SHR.9; DOV.1, 2; RIT.ii7, ii21, ii31. Most only gained vowel points; the wording changed in FS aii12, SK 36, SK 59, DON.5 and DOV.2.
- The last reader checked the source only at lines it flagged and at the reviewers' changes. Its nine new or reworded footnotes were read by me alone.
- The key findings I wrote above the two parallels indexes, and in this report, were drawn from the reviewed `project.md` files, but nobody has checked them against the lines.

## Cross-corpus splits left for the lead
- *ḫiāṭu*: the table above.
- *aḫāzu* "marry": `בעל` (Gilgameš, FS) / `נשא` (the law corpora; SHE.1 has `אשא (לנשים)`).
- *riksu*: `טקס` (the performed rite, the Lyrics) / `מערך` (the laid-out offerings, the hymns) / `קשר`: by sense.
- *ikkibu*: `תועבה` (wisdom) / `איסור` (MG 14, NZ 23).
- *izuzzu*: `עמד`, but `נעצר` of the donkey (DON.5).
- `חוטר` for both *perʾu* and *ḫuṭāru* (as recorded after Round 9).
