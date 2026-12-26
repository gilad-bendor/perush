# Round 14, run 5 – Bīt mēseri, Marduk's Address to the Demons, the akītu ritual (report)

Session `Round14/Run5`, branch `translation-round-14-run-5`, 2026-12-25 19:13 to ≈ 21:55 UTC (range A), one agent at a time, no stop.

## Read this first: eBL has withdrawn Bīt mēseri
The plan counted 727 lines of a new edition on eBL (`Mag/4/1`, seen on 2026-11-02). On 2026-12-25 the page has no chapters and every chapter address answers 404. **The base is therefore our own composite**: 297 lines in 15 texts, put together by hand from 40 single tablets that eBL still shows, with the tablets named at every line.
eBL's Figurines text and most of its ritual tablet cannot be had any more, nor the incantations of which less than half can be read. If the edition comes back, project 3 should be compared with it line by line. For later runs: save a planned base when the survey finds it.

## Done
Plan row AK7, three projects in `כשפים-ולחשים/`; **882 lines, a first draft, each line independently reviewed after a blind reading, then read once more as Hebrew alone.**

| Project | Text | Lines | Base |
|---|---|---|---|
| `3-בית-מסרי/` (BM) | Bīt mēseri: the exorcist's night rite with figures, the seven sages among them | 297 | our composite |
| `4-פניית-מרדוך-לשדים/` (MA) | Marduk's Address to the Demons | 245 of the edition's 253; eight have no readable word | eBL `L/3/3` |
| `5-טקס-האכיתו/` (AK) | the akītu of Babylon, Nisannu 2–5 | 340 of 394; 54 left out, in stretches with hardly a readable word (listed in `project.md`) | SEAL, four tablets, with Thureau-Dangin's line numbers |

- **Tools:** `rites_base.py` (new: the bases and their check); `incant_tools.py` extended (three keys, a reviewer's file without a word of Hebrew, the list of misheard words).
- **Shared files:** `renderings.md` §13, `corpus.md`, the parallels index (42 new rows and key findings), guidelines §5.2 and §6.7, STATUS, the plan row, history, the source registry, `tools.md`, `verify_all.sh` (one new check), recipes and 50 manifest items, three print stubs.

## Readers
| Reader | Read | `>` lines changed | fidelity / consistency / Hebrew |
|---|---|---|---|
| R1, BM | 297, blind first | 34 (11 %) | 27 / 0 / 7 |
| R2, AK | 340, blind first | 38 (11 %) | 18 / 2 / 18 |
| R3, MA | 245, blind first | 25 (10 %) | 9 / 1 / 15 |
| **together** | **882** | **97 (11 %)** | **54 / 3 / 40** |
| Last reader, the Hebrew alone | 882 | 51 (BM 22, MA 8, AK 21); 48 footnotes added | |

All three reviewers report the blind order kept for every line. Their files, with every changed label: `review-BM.md`, `review-AK.md`, `review-MA.md`, `review-last-reading.md` in the projects.
**What they found that mattered:** three gods had each other's deeds, because the sentences run over the line's end (BM2.54–56); "I slaughtered *for* you", not "you" (BM14.1); Asalluḫi himself adjures the demons (MA.105'–109'); the king's tears "went", which is heard as "are gone" (AK.450–451).

## Verification
- `incant_tools.py verify all --strict` (all fifteen keys): 0 problems; `selftest`: 35 checks, 0 failures; `rites_base.py check`: 0 problems; `check_bible_quotes.py` on the corpus and the shared files: 0.
- **`tools/verify_all.sh`: 85 checks, four fail, all known before this run:** Etana OB, Erra I, Maqlû, `hymn` SK1.2 (eBL changed its editions; not re-based).
- The index: none of the 42 new rows is without a verse, and no verse stands in a note outside the index.
- **Not checked:** tablet photographs; the HTML and PDF pages; no layout modules were made. `rites_base.py check` sees that a word is on a tablet, not that a sentence is cut rightly.

## Key findings
With the verses: `parallels-index.md` and the `project.md` files.

**The ancient mind**
- **The house is a body and a party in court.** Evil sits in its *zumru*; its counsel and its mind have been altered; it has a lawsuit. The exorcist does not know the attackers, and says so to the god, who does.
- **The guards are made, fed, posted, and released:** "Ea built you, Ea released you". At the end the figures go into the river and the drawings are wiped off the wall.
- **To drive out an unknown demon, say all that it can be:** ninety lines of "or you who …", a likeness, a place, an hour, a way of dying. Some of the demons are the dead whom nobody looks after.
- **The sages:** seven, carps of the sea, born in the river. Of the seventh the line says only that he went up to heaven. Of the four of human birth, one angered Adad, and one angered Ea and was struck by a fuller with his own seal.
- **The king:** his insignia are taken before the first blow and given back before the second. He says that he struck no citizen's cheek. If his tears flow, Bēl is reconciled; if not, Bēl is angry.

**The Bible** (shared motifs; in the first three the words are the same)
- *bīta ukappar* and `וְכִפַּרְתֶּם אֶת הַבָּיִת` (Ezek 45:20): verb and object, in the first month; Lev 16:16 has the verb, of the sanctuary. On the tablet it is a wiping, with a sheep's carcass; it says nothing of sins or of blood. The animal is a sheep, not a ram as the plan has it.
- Flesh threshed with thorns (Judg 8:7); to "eat the pieces of" a man, to accuse him (Dan 3:8).
- The ruler struck on the cheek (Mic 4:14), measuring the sea (Isa 40:12), night and noon as hours of danger (Ps 91:5–6).

## Decisions taken (minor; `renderings.md` §13)
- The priest's title *šešgallu* is transcribed, `הַשֶּׁשְׁגַּלּוּ`: `הכוהן הגדול` is Leviticus's, `האח הגדול` a television programme. The rite's instructions stand in the Hebrew future.
- The repeated action of the demons is shown by doubling the verb (`יושבים ויושבים`), and by nothing else.
- Leviticus 16's own words were reserved before the first line; `כיפר` alone stands, for its cognate.
- The Sumerian lines of the akītu prayers are late and often unreadable: none was repaired from the Akkadian beside it.
- **Nine lines of the older project 2 were vocalized**, because the new list of misheard words named them: EE3.16', SC7.6', GA4.3, GA4.10, FH2.26, AN4.19, AN5.7, AN6.37, AN6.53. No word was changed.

## Questions for the user
None that must be answered. One matter of taste: the litany `אדוני, אדוני, נוּחַ!` (AK.301–315) can be heard as the army's "at ease"; nothing better was found, and a footnote explains it.

## Problems and skipped items
- **The working order of the translators was not kept everywhere:** a search that was too wide printed eBL's English of BM7, BM8 and the opening of BM13, and SEAL's of AK.155–216 and parts of 245–249, 280–288, 360–382, before our Hebrew was written. The reviewers read these lines blind.
- **A slip of mine:** for about a minute `renderings.md` stood without its §13, and one commit (05718b5d) has it so; the next commit restored it, and the translator who was starting was told to read it again.
- The last reader once ran a read-only git command against the brief; nothing was changed by it.
- **Not understood, and marked:** BM1.1–2, 2.41 (what the ox does), 9.10, 10.5, 14.21, much of BM15; MA.18', 65, 71', 73'; AK.214, 343, 407–409, 437, 453, 458, 464–471 and most of the Sumerian. The lists are in the `project.md` and review files.
- BM5.12 leaves open who withheld the rain, the sage or Adad, as the Akkadian does.
- **Not consulted** (©): Geller 2016, Linssen 2004, Debourse 2020. SEAL's project has other temple rituals of Babylon and Uruk, which could follow.

## Lines nobody read after their last change
I read each of these in a list of before and after; no independent reader has.
- **The last reader's 51:** BM1.4 1.14 2.9 2.13 2.16 2.38 2.49 2.51 2.61 2.70 3.12 4.6 4.8 5.14 7.8 9.10 12.9 13.10 14.7 14.22 14.23 15.34; MA.19 108 24' 105'–109'; AK.5 27 201 213 214 241 251 253 258 309 341 348 353 360 361 413 424 446 447 468 c7. (BM2.13 and 14.22 were touched once more by me: vowels only.) Most are vowels; words or order changed in BM2.9 2.16 2.38 2.51 9.10 14.7 and AK.27 201 213 424 447 468.
- **His 48 footnotes**, and his changes in the introductions, subtitles and key findings; one sentence of mine on the order of the texts in the head of BM; the key findings in `parallels-index.md`.
- **The nine vocalized lines of project 2** (above).

## Cross-corpus splits left for the lead
| Word | Here | Elsewhere | Suggested |
|---|---|---|---|
| *asurrû* | `ביב` (MA; Maqlû) | `תחתית הקיר` in the pre-canonical DG, AN | one word for the corpus; eBL's English has "the foot of the wall" |
| *namru* | `זוהר` | `בהיר` in the creation corpus, the hymns, the love songs | keep by text |
| *lānu*, a figure's height | `קומה` (AK.201; the wisdom corpus) | `גזרה` in Maqlû | `קומה` |
| *purussû*, *parāsu* | `גזרה`, `גזר` (Maqlû, creation) | `הכרעה`, `הכריע` in the hymns | the lead's choice |
| *zāmânû* | `צורר` | `יריב` in the hymns; here `יריב` is *māḫiru* | keep |
| *itpēšu* | `בקיא` | `נבון` in the hymns; here `נבון` is *eršu* | keep |
| *paṭāru* | `פטר` (a knot, a set-up of offerings; Maqlû) | `פינה` (a table, a censer) in AK | keep by sense |
| *kippatu* | `חוג` (the sky) | `חישוק` (the king's hoop) in AK | keep by sense |
| *šasû* | `צעק` | `קרא ל־` in AK, of calling a craftsman | keep by sense |
| *bābu kamû* | `הפתח החיצון` (a house, BM) | `השער החיצון` (the netherworld, MA) | keep by sense |

## Corrected after the report (the finalization, batch R, 2026-12-26)
The sentence on *bīta ukappar* above (it had given Leviticus 16:16 the month too), three key findings of the index, three footnotes, the heads and introductions of BM and AK, and seven heading paragraphs (`harmonization-batch-R.md`). The 60 lines stand.
