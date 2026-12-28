# The closing reading (Round 15 run 7)

Read: the 104 changed entries of `review-last-reading--A.md` and `--B.md` and HB 18.11, each checked against the Norse and its פירוק (by eye; the dictionary was not opened for the lines) and read in its stanza; all 149 footnotes; the 14 poem introductions and 4 project introductions; the key findings of `parallels-index.md`. Finnur Jónsson's commentary was opened where a sentence was in doubt, not for every footnote.

## 1. The lines
**No `>` line was changed:** all 105 stand. HV 162.4 / 162.6: פירוק only (`תהיה` belongs to *mvn* in 162.4, where the Hebrew has it). The fifth-day dossier already agrees with HM 22–24.

## 2. Footnotes and introductions
- **Footnotes cut: 10** (149 → 139). VS 21 → 15: 17.7, 20.5, 30.9, 32.5, 35.3, 55.5 (joined to 51.7). LS 19 → 15: 9.3, 23.8, 35.6, 39.1. The content stands in each entry's `הערות`. None added.
- **Footnotes corrected: 14.** VS 11.1 (Finnur Jónsson, not "some scholars"), 27.7 ("in return for its wisdom" is not in the poem), 51.7; HV 80.1 (runes "on wood and stone": from memory), 138.1; GM 36.1 (valkyries "bring the fallen to Odin": not in the lines), 46.1, 54.1 ("mask" rhetoric); AL 10.1 (only elves and giants have a marked character), 35.6 (a motive given to Thor); TK 13.5; HB 10.1 (`זקן אפור` → `אפור־הזקן`, as in GM 49); BD 9.1 (Hod as Baldr's brother: not in the lines); HL 5.3 (Finnur Jónsson rejects it).
- **Working notes corrected: 5.** VS 17.7, 27.7, 35.3, the note on Hod in VS (it cited BD 9 for "brother"; BD 9 does not say it), HB 10.1.
- **Introductions: 14 sentences corrected, 5 cut.** Cut: "names are pointed at their first appearance" (VS, HM, TK, BD: the poems point them always); TK "the laughter is not hidden". Corrected: VS 1, GM 1 (grammar), HB 4, HM 3, TK 1 (the giantess did not ask for coins), SK 1, BD 3 (the "brother"; the first stanza is shared with TK 14 only in part). Unchanged: HV, VM, AL, LS, RT, GS, HL and the four project introductions.

## 3. Key findings
Rewritten where they said more than the lines:
- "never met Israel … never a source" contradicted the Christian echoes; not every poem is in the manuscript of about 1270.
- GM 35 does not say that the tree holds the world (now GM 31, 35). VM 21 has no clouds (GM 41).
- VM 44–54 → 44–53; BD 8–12 is about Baldr, not the end. The runes are in HV 139. VS 28 does not say what the eye bought.
- Not *all* the gods are mocked in LS. RT 8–13 → 8, 12–13; GS now has stanzas (16–23).
- VS 6 names night, morning and midday. The Proverbs verses are now named. Hávamál says that a good name lasts, not that all the dead are "named".
- HM 22–24: the serpent is hooked and sinks back; it is not taken. Job asks in mockery. Samuel complains; "against her will" is said only of the seeress.

## Open
- `translation-*` and `translation.rtl.md` need a `build` (footnotes and introductions changed).
- The table of `parallels-index.md`, row Job 40:25, still has the old HM 22.1 (`שם פיתיון … הוא המציל`): run `build_parallels_index.py` (it keeps the text above the table).
- HV has `לא פעם` for *opt* in 9.4, 29.6, 65.5, 125.7 and elsewhere, HM and other lines `תדיר`; not among the changed lines, so left.

Checks: `verify --strict`: 0 problems, 4 licensed repeated-line differences, 0 dossier differences. `check_bible_quotes.py` on the touched files: 0.
