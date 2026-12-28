# Round 15 harmonization, batch N – Greek law and the gold tablets (2026-12-28)

Corpora: `חוק-ומוות-ביוון/` (GT, CY, GO), and `הסיודוס/` where one split reached it. **14 `>` lines changed**: 5 in Gortyn by the reader, 9 in Hesiod and the hymns by the split.

## 1. The reader

**The method, and where it fell short.** For the 116 lines the Greek with the lexicon's parse was printed first, without our Hebrew. A short English understanding of each line was written down, and only then was the Hebrew read, in the running text of the whole tablet, law or column. But I was not blind:
- the last reader's file quotes some thirty of these lines before and after, and I had read it, the renderings and the key findings first, as the brief asks;
- the understanding is one phrase a line, and where several lines share a formula, one for all of them. It is a check, not a second translation.

| Text | On the list | Stand | Changed |
|---|---|---|---|
| GT | 30 | 30 | 0 |
| CY | 31 | 31 | 0 |
| GO | 55 | 51 | 4 (VII.24, VII.52, VIII.20, XI.46) |
| **Together** | **116** | **112** | **4** |

One more line, GO VIII.19, was found by the new trap. The other lines of the three texts were read in passing, beside the Greek but without the parse; nothing else changed there.

### Changed lines
| Line | Before | After | Why |
|---|---|---|---|
| GO VII.24 | `לאחר תינשא (הבאה), הבא אחרי (בנו) של הגדול` | `תינשא (הבאה) לְאַחֵר, לבא אחרי (בנו) של הגדול` | ἄλλο̄ι, "to another". At the head of the clause it was heard as "after she marries" |
| GO VII.52 | `ותינשא לאחר, מן השבט` | `ותינשא לְאַחֵר, מן השבט` | the same word |
| GO VIII.19 | `תינשא לאחר, למי שתוכל` | `תינשא לְאַחֵר, למי שתוכל` | the same word |
| GO VIII.20 | `ותינשא לאחר מן השבט` | `ותינשא לְאַחֵר מן השבט` | the same word |
| GO XI.46 | `בנוכחות השופט, על מה שהוא טוען נגדה` | `בנוכחות השופט, על מה שהוא (האיש) טוען נגדה` | "he" was heard as the judge, the last man named. The Greek has only the verb, ἐπικαλε̃ι; that it is the husband is our reading, hence the brackets |

**New trap:** bare `לאחר` in `MISHEARD`. Run over all three texts it fired on these four lines of Gortyn and nowhere else.

### The lexicon's parse
`lexicon.tsv` had one parse for each spelling, so a word with two uses was wrong in one of them. The tool now takes a row `form@UNIT` (43 rows; three asserts in the selftest). Seven words are also corrected for a whole text, and one adverb (`οὕτως`) got its own lemma. The main ones:

| Word | Was | Is |
|---|---|---|
| ἐς with a genitive, nine units of GO | εἰς | ἐκ ("the son *of* the eldest") |
| ἄ, XI.46 | neuter plural | "the woman *who*" |
| ο̃̓ι, ο̃̓ (IV.14, VI.25, VIII.20, IX.18; I.38) | "where" | the relative pronoun |
| πατρωιο̃κοι, VII.18, 24 | dative singular | nominative plural |
| αὐτόν, III.1, 9 | masculine | neuter, "the thing itself" |
| ἆς "as long as"; ὄτι, III.9, 12, XI.26 | "of which"; "that" | ἕως; "whatever" |
| ἄγει; ἔκει | indicative; subjunctive | the other way round (I.2 has both of ἄγω) |
| CY ζοόν; κολοσός; ὅ, 17 | neuter; masculine; "whatever" | masculine; feminine, as its article; "who" |
| GT τοι, B12.1, 3 | "to you" | the particle, as our line has it; the note says so |

None of these changed a Hebrew line: the lines already had the right sense. Still wrong: CY 43 and 63, where one spelling is subject and object in the same unit.

### Prose
Read: `corpus.md`, the three introductions, the three heads, all 59 headings, all 46 footnotes (the 30 new or rewritten ones among them), the nine key findings with their preamble, the parallels and the working notes.

| Place | Before | After | The lines or the source |
|---|---|---|---|
| Parallels, 28 places | "without contact" | "without evidence of contact" | nobody knows more; two others said "no contact at all", "Gortyn did not know Israel" |
| `corpus.md` | Greeks "of the 5th–4th centuries BCE"; three documents, "not of literature" | the two laws and the oldest long tablets are; the latest is of the 2nd CE; "written for use" | A5; the tablets are verse. "No text here met Israel" had already become "No contact … is known" |
| Index, preamble | the LXX is later than "all three but the last tablets" | later than the two laws and the older tablets | the Cretan tablets are of the 3rd–1st c. BCE |
| Finding 1 | "on the long tablets … 'Who are you? Where are you from?'"; "knows what to ask" | that question is on the short Cretan tablets; the long ones ask what the dead one seeks; "what to say" | B3.3; B2.6, B10.9 |
| Finding 8 | force and adultery are fines, a man beside a woman | the man beside the woman only under force; an adulterer nobody ransoms is in his captors' hands | II.2, II.20, II.33 |
| GT, introduction | verses for the way, or only a name | also those that address Persephone or bless the dead; F8 and F9 are coins | A1–A5, D2 |
| GT, heading B6 | Mylopotamos | Eleutherna (Mylopotamos) | Tzifopoulos; B7 is then rightly "the fifth copy" |
| GT, notes B3.1, D1.1, F8.2 | laid on the mouth; of the 6th century, "the dead one says"; put in the mouth | a guess; perhaps of the 6th, and who says "I" is not written; found beside the skull | Tzifopoulos |
| GT, B1.6, the parallel | "therefore he has a part in heaven" | he says that his race is heavenly | B1.7 |
| GT, head | "`|` is the end of a line on the stone" | cut; the signs it does have are named | there is no `|` in GT |
| CY 26, 47b, the parallels | "the same instruction"; "the very same prohibition" | similar, after an unlawful sacrifice; one concern, and at Cyrene only until the tithe is paid | 26; 47b |
| GO, introduction | "a few lines" are lost in X and XII | most of fourteen, and fifteen | X.1–14, XII.1–15 |
| GO, footnote I.10 | rules "by witnesses" | by witnesses or an oath of denial | XI.26 |
| GO, footnote V.1 | the daughters' share runs from that year | probably | the sentence can be read otherwise |
| GO, note II.4 | "the new citizen" brings the offering | the man who adopts | X.37 |
| GO, note V.28; the parallels I.38, II.20, VI.46, VII.15 | until he "agrees"; nobody takes the slave out; the woman "is not mentioned"; the brother's "duty"; "the same solution", "every society" | until they divide; the law does not say; on her punishment it is silent; one of the brothers; a similar one, and Gortyn gives no reason | the lines |

### `renderings.md`
The sixteen rows that the last reader listed were already there, put in before this batch. Eight rows were still behind the lines and are mended: the child of Earth and Sky, thirst (the feminine), τέλη / ὄργια, ἀστεροβλῆτα, ἐπιβάλλει, ἰός, ἑκών, τόκα δή. Added: `לְאַחֵר`, ἔφηβος, ἀφικετεύω, δαμάσασθαι, διακρίνεσθαι, ἀτᾶσθαι, ἀποβαλε̃ν / ἀποθέμεν.

## 2. Splits

**Applied: ἁγνός / καθαρός / εὐαγής**

| Word | Here | Hesiod and the hymns before | Now |
|---|---|---|---|
| ἁγνός | `זך` | `טהור` (seven lines), `בטהרה` (two) | `זַךְ`, `בְּזוֹךְ` everywhere |
| καθαρός | `טהור` | `בנקיות` (WD 337, AP 121) | `טהור`, `בטהרה` everywhere |
| εὐαγής | `נקי` | `בטהרה` (DM 274, 369) | both kept |

- The nine lines: WD 122, 337, 465; SH 203; DM 203, 337, 439; AP 121; HR 187. With them the פירוק, four notes, WD's parallel at 337, `project.md`, the renderings row and the index.
- **Why Hesiod moved and not the tablets:** καθαρός is the Septuagint's word for `טָהוֹר`, and in Hesiod's corpus a Septuagint equation binds; there the word had been given to ἁγνός, and WD 337 had to explain in a note why its parallel with Gen 7:2 did not show. In Prov 20:9 the Septuagint has the two words in this very order beside `זִכִּיתִי לִבִּי` and `טָהַרְתִּי מֵחַטָּאתִי` (משלי כ:ט). And "holy Persephone" is one phrase in DM 337 and on tablet A2.6, where `הטהורה` is taken: the speaker is "pure from the pure" five lines earlier.
- **Against it:** the Septuagint also has ἁγνός for `טהור` (Prov 15:26), and "the clear Olympus" (SH 203) is a shade weaker than "the pure".
- **εὐαγέως stays `בטהרה`:** `מקריבים בנקיות` is heard as hygiene. It now shares its Hebrew with καθαρῶς, but not in one text.

**Kept, as proposed**
| Word | Hebrew | Reason |
|---|---|---|
| λύω | `שחרר` (D2) / `התיר` (Hesiod) | `התיר אותך` is heard "permitted you" |
| νηός, ἱερόν | `מקדש` | the same place |
| εὐδαίμων | `של אושר` / `בר־מזל` | here it describes an honour, there a man |
| δοῦλος, δούλη; ζαμία | `עבד`, `אמה`; `קנס` | the law corpus's words |
| ἀπόμνυμι | `נשבע שבועת הכחשה` | new; it meets nothing |

For these I looked at our lines and at Hesiod's tables, not at every corpus again.

## 3. Verification
| Command | Result |
|---|---|
| `greek_law_tools.py verify --strict`, before the first edit | 0 problems; one pair with the same Greek and different Hebrew, on purpose (B1.6 / B2.8) |
| the same at the end | the same, exit code 0 |
| `greek_law_tools.py selftest` | ok (three new asserts) |
| `greek_law_tools.py build` | built; 43 index rows, none without a tag or a verse |
| `hesiod_tools.py verify --strict`, all eight texts, after the split | 0 problems, 2 repeated-line differences (both known), exit code 0 |
| `hesiod_tools.py selftest`; `build_parallels_index.py` | 40 lines, 0 failures; 626 rows |
| `python3 -I tools/check_bible_quotes.py` on all `.md` of `חוק-ומוות-ביוון/`, on the changed `.md` of `הסיודוס/`, and on this report | 0 problems |
| every annotated file against a copy | 14 `>` lines differ, all listed here |

**Not checked:** the HTML and PDF pages; Willetts 1967 (not in the folder, and nothing is said here of what he reads); the lexicon's forms in lines that I read only in passing.
**Not done as asked:** `hesiod_tools.py verify` was not run before my first edit there, only after.

## 4. For the lead
1. **`run-4.md`, "Key findings"**, should follow the index before the final report copies it: the visitor sent against a house gets his two figures only if the sender is dead and his name unknown (CY 111–113); the fines, as in finding 8 above; and "Which spring to pass by, whom to answer" is of the long tablets only.
2. **Guidelines §6.7:** the Hesiod row and the row of this corpus: ἁγνός `זַךְ`, καθαρός `טָהוֹר`; the trap `לְאַחֵר` / `לאחר`. Other corpora may have the bare `לאחר` "to another"; I did not look.
3. **Guidelines §5.2, perhaps:** a lexicon with one parse for each spelling is wrong wherever a dialect writes two words alike; give it a row for one unit.
4. **The layouts of WD and SH** (and any of the hymns) are obsolete again by their checksum.
5. The fourteen changed lines were read by nobody after me.
