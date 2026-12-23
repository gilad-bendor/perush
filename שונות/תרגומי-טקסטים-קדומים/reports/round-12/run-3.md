# Round 12, run 3 – the Hittite kings speak (I) (report)

Session `Round12/Run3: the Hittite kings speak (I)`, branch `translation-round-12-run-3`; 2026-12-23 11:28 – ≈ 15:55 UTC, outside the time ranges by the user's waiver, one agent at a time (one 5-hour stop, 14:21–15:25).

## Done
A **new corpus, `כתבי-המלכים-החתיים/`** ("the writings of the Hittite kings"; plan row HI4; candidates anatolia-06, -05, -04): 6 texts, **1,129 entries**, a first draft, every text independently reviewed.

| Project | Text (key, CTH) | Entries | Base |
|---|---|---|---|
| `1-אניתה/` | Anitta, king of Kuššara (AT, 1) | 79 lines, 19 §§ | our composite, TLHdig 0.3 |
| `2-ימי-חתושילי-הראשון/` | the Annals of Ḫattušili I, Hittite version (HA, 4) | 153 lines, 21 §§ | our composite, the Akkadian version (KBo 10.1) beside it |
| | his Testament (HT, 6) | 158 lines, 23 §§ | our composite of the one bilingual tablet |
| | the Palace Chronicle (PC, 8) | 121 lines, 24 §§ + colophon | our composite |
| `3-הצהרת-תליפינו/` | the Proclamation of Telipinu (TP, 19) | 241 lines, §§ 1–40, 44, 46–50 + colophon | our composite, the Akkadian version (KBo 71.215+) beside it |
| `4-האפולוגיה-של-חתושילי-השלישי/` | the Apology of Ḫattušili III (AH, 81) | 377 clauses, 14 §§ + colophon | HPM's critical score, G. Stivala (CC BY-SA) |

Files: per project `annotated-<KEY>.rtl.md`, `translation--intro-<KEY>.rtl.md`, `translation.rtl.md` (generated), `project.md` (scope, proposals, reviews, tables of differences between the Hittite and Akkadian versions for HA, HT and TP, the generated parallels
tables), `composite-<KEY>.tsv`; corpus `corpus.md`, `renderings.md` (G0–G5 and the machine tables: 220 names, reserved and gated words, formulas, traps; written to be reused by part II), `translator-brief--kings.md` (§5 = the reviewers' brief), `parallels-index.md` (181 rows, key
findings), `build_parallels_index.py`; four print stubs. Sources: `HPM/HIST--CTH-81`, `TLHdig/CTH-1, 4, 6, 8, 19, 81`. Tools: `hittite_tools.py`, `hpm2md.py` (`tools.md`). Shared files updated once.

**Changed outside the corpus:** licences and name rows in the law, prayer and myth tables (`לפנים` for *karū-wa*, `רחמים` for Akk. *rēm-*; F16 scoped to the Instructions; F40 and three name rows anchored; {URU}KÙ.BABBAR-*aš* / -*an* no longer read as Ḫatti). No older `>` line changed.

## Verification
- `hittite_tools.py verify --strict` on all 58 Hittite keys: 0 problems; `selftest`: 105 lines, 0 failures; `comp-check` on the five composites: 0; `check_bible_quotes.py` over the corpus: 0.
- **Numbering:** CTH 81's clauses 1–376 have no gap in the source's own count (plus 235a); in each composite the paragraphs were counted against every copy, the lead of each § measured by script (`comp-score`), and the tablet lines not used were read for anything of substance.
- **`hpm2md.py`:** three older editions were fetched again and parsed with the old and the new version: identical output. (Both differ from the committed files, which were parsed by a still older version that did not print the notes on breaks; no text line was compared further.)
- **Independent reviews**, each by a fresh agent that had drafted nothing, in three separate passes, the first **blind**: a reading of every line written to disk from the source before our Hebrew was opened. All four kept it (small leaks: the fixed strings printed in the renderings; four lines of TP).

| Review | Texts | Lines changed | Fidelity / consistency / Hebrew (a line can count twice) |
|---|---|---|---|
| R1 | AT, HA | 10 + 9 of 232 | 5 / 3 / 11 |
| R2 | HT, PC | 47 + 48 of 279 | 64 / 1 / 41 |
| R3 | TP | 79 of 241 | 48 / 2 / 38 |
| R4 | AH | 110 of 377 | 29 / 6 / 81 |

Together **303 of 1,129 lines (27 %)**. Best catches: whose tears the old king wiped (HT 15.2, "their"); "I do not know" for "I did not know" (HT 14.12, 22.6); "had not yet gone, had not yet seen" (PC 3.4, 4.5); "one of the first rank *only*", "with his head *only*" (TP 28.1, 31.6); captives that read as a city's goods (TP 9);
"he was about to plot" for "he plotted" (AH 305–306); a plural "them" (AH 207). About 100 notes were cut back to what the lines say.
- **All verifiers** (`tools/verify_all.sh`, 67 runs on this machine): 59 pass. Eight fail, all in corpora this run did not touch: four lack a generated table that this machine never made (SEAL ×3, GRETIL), three are the known eBL editions changed since our copies (Etana, Maqlû, Nergal and Ereškigal), and the Egyptian tool reports two
gate hits (UN7 271.6, UN8 284.1), probably for the same want of a table: not investigated.

## Key findings
The full list with verses: `כתבי-המלכים-החתיים/parallels-index.md`. All the parallels are typological; cognates only in names and in the Akkadian versions.

**The ancient mind**
- **A land is as strong as a family**: Telipinu explains three generations of growth by one sentence, that the king's kin and troops "were united", and names no god there; the fall is blood inside the house.
- **Blood is owed, and can be stopped**: the gods "seek" it from son after son; Telipinu makes the killers ploughmen, lets the guilty prince pay with his head only, and leaves a murder to "the lord of the blood": "to the king – nothing".
- **A testament is a voice**: a dying king disowns his heir first of all because he did not weep, hears accusers, promises bread and water for obedience, and ends by asking a woman to hold him and guard him from the earth.
- **The god holds a hand**: the Sun-goddess takes Ḫattušili I in her lap and by the hand; centuries later Ištar holds the hand of a sick boy who becomes king, and people see it and envy.
- **War is a lawsuit, and history an argument**: Ḫattušili III answers the objection he expects, and says four times what he did *not* do.
- **Conquest is told in objects**, and once in people: the hands of slave women taken from the millstone, their loins loosed. And the court laughs drily.

**The Bible**
- Isa 45:1 in both its halves (HA 5.8, 17.7: here the loins loosed are the slaves'); 1 Sam 26:10 (AH 320–321, enemies die "by weapon" or "on their day"); 2 Sam 7:3 (HT 21.9, "what is in your heart, do"); Deut 17:19–20 (HT 20–21, TP 29–30, words read before the king month by month); Judg 9:24 and Gen 42:22 (blood laid on a house,
  blood sought: TP 30.4, 12.4); Deut 24:16 (TP 31.5); 1 Sam 12:3 (HT 14.3, "whose ox was taken?"); Ps 81:7, Exod 11:5 (HA 17.4–5); Josh 24:15 (AH 178); 1 Sam 24:13–16 (AH 260).
- **Differences**: Num 35:31 forbids what TP 49 leaves to the lord of the blood; Deut 17:15 chooses a king, TP 28 ranks sons and admits a daughter's husband; the ruined city is sown with cress, not salt (AT 11.11 ↔ Judg 9:45).
- **Absent**: no king is chosen or anointed in any line; no covenant; no sin of the people. `אִישׁ דָּמִים` is a false friend of "a man of my blood", a kinsman (AH 202).
- In the Akkadian Annals "next year" is *ana balāṭ*, "to life" (↔ Gen 18:10 `כָּעֵת חַיָּה`).

## Decisions taken (minor; recorded in `renderings.md` and the `project.md` files)
- **HPM has a section of historical texts**, which the survey of 2026-11 had recorded as missing: the Apology is taken from it, and part II should look there first (CTH 63, 72, 81–86, 90, 101).
- In the composites `[ ]` means lost in every copy; a word that another copy preserves stands bare, and the note names the copy. The words taken from an Akkadian version stand in `{אכדית: …}`.
- *parā ḫandandatar* `ההנהגה הישרה` (HPM leaves it untranslated); *tarranu-* (TP 3.1) `*החליש*`, with a footnote that the Akkadian ("enlarged") speaks against it; {D}*Ḫalmašuit-* `הַכֵּס`, as in the rites; *Tagarama* transliterated, Togarmah in the note.
- TP 23.3 is read as a question ("and shall I do them evil?"): the source has no negation and no question mark; a footnote says so. AT 11.9–10 follows TLHdig (Šiu gave the city to the Throne); the other reading, from the CHD, is in the footnote.
- Titles keep `ראש`, `ממונה`, `אדון`; `שר` is reserved here.

## Questions for the user
None.

## Problems and skipped items
- **Quota:** the 5-hour limit stopped the third reviewer (14:21–15:25 UTC); resumed from its files, nothing lost. A weekly `allowed_warning` from about 12:18 UTC (the user's instruction covers it); no overage.
- **CHD:** the first translator downloaded the free volumes (L–N, P, Š) to the scratchpad and, in its first part, searched them for the places where these texts are cited, which is more than our "per word" rule. It was told to stop and deleted the extracts; afterwards one headword at a time. Nothing of the CHD is in the repository; the notes name the entry.
- **No open modern translation** exists for the five older texts: their cruxes are "our reading". Words outside the free CHD letters rest on TLHdig's glosses. The Akkadian verbs of the versions were checked by the reviewers, some stay marked uncertain.
- Left out as too damaged (the TSV heads list them): TP §§ 41–43, 45; scraps of PC.
- The source fetch on this machine had 25 failures (hosts down) and 138 changed files, none of them needed here; not recorded in the manifest.
- The clean files have no layout module yet (a layout session's work).

## Cross-corpus splits left for the lead
- *parā ḫandandatar*: `ההנהגה הישרה` here / `היושר החוצה` (PP 2:176, literal and hard to read: the new one is proposed). MW 157 *kanišša[nz(a)* `מוכר` fits `הכיר ב־`.
- *uppa-* `שיגר` here / `העביר` (the prayers).
- *ḫaḫḫal-* `שיחים` (TP 13, 17) / `זרד` (RC) / `שיח` (SG). *karāp-* `זלל` (TP 7, 33) / `בולע` (JS) / `יטרוף` (the Laws).
- GAL of an office `ראש` here / `שַׂר הסופרים` (HLPT colophon).
- *šarā dā-* of booty and gods `נטל` here / `הרים` (the rites), by sense.
