# Round 14, run 4 – Sumerian myths II (report)

Session `Round14/Run4`, branch `translation-round-14-run-4`, 2026-12-26 01:12 to ≈ 03:45 UTC (range A), one agent at a time, no quota stop.

## Read this first
- **Five texts, 1,087 lines, whole**: a first draft, every line reviewed by a reader who had first written his own reading from the Sumerian alone, held once more against ETCSL's English, and read last as Hebrew alone.
- **The two planned companions were left out** (Pabilsaĝ's Journey, Ninurta B): too broken, by a measured rule (below).
- **Nobody has read the last reader's 101 changed lines against the Sumerian** (labels below). Of all the places still open, the two stretches of the Heron and the Turtle (A110–128, A131–138) are the least certain.

## Done
Projects 4–7 of `מיתוסים-שומריים/`, each with the annotated file, the clean translation, notes, reviews and a print stub:

| Key | Text | Lines | Lines with a lost sign |
|---|---|---|---|
| SKT | Inana and Šu-kale-tuda (`4-אינאנה-ושוכלטודה`) | 298 | 14 % |
| NSJ | Nanna-Suen's Journey to Nibru (`5-מסע-ננה-לניפור`) | 328 | 19 % |
| MTU | The Marriage of Martu (`6-נישואי-מרטו`) | 135 | 23 % |
| HRT | The Heron and the Turtle (`7-סיפורי-הביצה`) | 198 | 40 % |
| FSH | The Home of the Fish (`7-סיפורי-הביצה`) | 128 | 16 % |

- **The base** is ETCSL's composite in ORACC's copy, with lemma and morphology, from the zip already on disk; ETCSL's own site was down at the start. Held against CDLI's composites and against ETCSL's page when it came back: the same words, only sign conventions differ.
- **New tools:** `tools/oracc_comp2md.py`, `tools/cdli_score.py`. **Changed:** `myth_tools.py` (five keys, new gates, a table of misheard words), and `canon_tools.py`, whose search for related lines is four times quicker with the same output.
- **Shared files:** the myths' `renderings.md` §8, `corpus.md`, the parallels index; guidelines §5.2 and §6.7; STATUS, plan row, history, source registry, `tools.md`.
- **Older texts touched:** 15 `>` lines of ENL, SUD, ANG and LUG got vowels on a word that is misheard without them. No word changed.

## Readers
| Reader | Read | `>` lines changed (with copies) | fidelity / consistency / Hebrew |
|---|---|---|---|
| R1, SKT and MTU, blind first | 433 | 51: SKT 39, MTU 12 | SKT 8 / 0 / 32; MTU 6 / 1 / 5 |
| R2, NSJ, HRT, FSH, blind first | 654 | 107: NSJ 26, HRT 45, FSH 36 | NSJ 4 / 3 / 19; HRT 17 / 3 / 29; FSH 11 / 3 / 24 |
| R1 and R2 again, each line against ETCSL's English | 1,087 | 96: SKT 18, MTU 0, NSJ 21, HRT 37, FSH 20 | |
| R1, HRT read blind by someone new | HRT | 2 (A80, A112) | |
| Last reader, the Hebrew alone, then the source | 1,087 | 101: SKT 39, NSJ 26, MTU 11, HRT 12, FSH 13 | |

A line may count in more than one pass. The changed labels stand in each project's `review-*.md`.

**Where the readings were not quite independent**
- R1 and R2 know ETCSL's English of these poems in outline, from memory.
- R2 printed three sections of the translator's brief (rules, no Hebrew of ours) before the blind reading.
- The translator saw CDLI's English of SKT 65–66 before drafting them.
- The last reader opened the briefs after project 4, so projects 5–7 were not read quite cold.
- R1's consistency pass was a sample, not every lemma.

**What they found**
- **HRT A22–31, 72–78:** someone the text never names wants the heron's eggs, forbids the gift (*na-ak-e*, "shall not"), and smashes them. The draft and the first review both had the scene otherwise.
- **NSJ:** the five goddesses *bring out* of the house what does not come out of it.
- **SKT 95 and its copies said the opposite in Hebrew** (`מה לא היה (שם)!`, for "what was lacking there!"). The translator and the reviewer, with the Sumerian beside them, passed it; the reader of the Hebrew alone heard it.
- **MTU 2:** crown and diadem were exchanged.

## Verification
- `myth_tools.py verify --strict`: the five keys and the older five OK; its selftest OK. The remaining "same source, different Hebrew" notes are deliberate.
- `canon_tools.py verify all`: no problems, after the change to its search.
- `check_bible_quotes.py` over `מיתוסים-שומריים` and this round's reports: 0 problems.
- **`tools/verify_all.sh`:** the failures are Etana, Erra I, Maqlû and `hymn` SK1.2, all known changes in eBL. `wisdom` failed for want of a generated table and passes since I made it (run alone, not the whole script again).
- **Rows without a verse: 0 of 14** (SKT 3, NSJ 2, MTU 7, HRT 2, FSH 0).
- **Not checked:** the tablets' photographs; the HTML and PDF pages; no layout modules were made.

## Key findings
With the verses: `מיתוסים-שומריים/parallels-index.md`.

**The ancient mind**
- **A wrong, a search, and a name.** A gardener lies with the goddess asleep under his tree. She fills the wells of the land with blood and searches for him through all the lands. Her sentence has two halves: he will die, and his name will live in the song of the singer and the shepherd. No line calls the second half mercy.
- **The first date palm.** A raven doing "a man's work" plants it, and a tree nobody has seen stands in the plot.
- **Giving as a plot.** Nanna-Suen's boat goes from quay to quay with animals, birds, fish and eggs for his father's house; he asks for flood, barley, fish, honey and long life, and "he gave him" answers "give me" item by item.
- **How a city talks of a nomad.** No house, no bent knee, raw meat, no burial: the bride's friend counts what Martu is said to lack. The bride answers in one line: "I will marry Martu!"
- **A bird goes to court.** The heron tells Enki of the wrecked nest in the first person. No verdict stands in the lines that survive.
- **A song that talks to a fish** and names a house, food, beer and friends to bring him in. It does not say who speaks, or what happens to him.

**The Bible** (few contacts, and none a source)
- Water turned to blood (SKT 131 ↔ Exod 7:21): there it cannot be drunk, here the people drink it.
- The tent as reproach (MTU ↔ Jer 35:7, where it is a commandment).
- The list of a land's gifts (NSJ ↔ Deut 33:13).

## Decisions taken (minor; `renderings.md` §8)
- **Companions left out by a rule:** a text goes out when more than two lines in five have a lost sign. Pabilsaĝ's Journey has 63 % (82 lines), Ninurta B 43 % (96 lines). The Heron and the Turtle, at 40 %, is the nearest that stayed in.
- **Every line of the five texts is an entry**, the broken ones too.
- **The gardener's deed keeps the Sumerian's plain verb** (`בעל`). `אנס` never stands in a line; the note says that the wrong is in the scene.
- **Names:** Šu-kale-tuda with ט, Martu `מַרְטוּ` (`אמורי` only in the notes). Fish and reeds: a transparent name is translated, an opaque one transcribed.
- *tuku* of a wife `נשא`, after the harmonization of 2026-12-23; *men* `עטרה` and *aga* `כתר`, because MTU 2 has both.

## Questions for the user
None.

## Problems and skipped items
- **ETCSL refused every connection until about 02:53 UTC.** So its English came after the drafts and the blind readings, as a pass of its own.
- **Still down:** ETCSL's bulk zip (`llds.ling-phil`), zora, web.archive.org, CAB, sabaweb, titus.fkidg1. None of them held anything this run could not do without.
- **No English was found for the translator of HRT**; ETCSL's came only at the later pass.
- **Not understood, and marked in the lines or the notes:**
  - SKT 38, 54–55, 67–68, 72, 76, 107, 187, 190, 216–218, 291–293, 302–306
  - NSJ 28–30, 204–208, 330, 349–352
  - MTU 7–8, 32–33, 45, 49, 51, 63–64, 67, 73–75, 142
  - HRT who acts in A22–31 and 72–78; A110–129, A131–138
  - FSH A5, A81, A96–101, C2
- **For a later run:** Lugal-e, Angim, Inana and Enki and the two Enlil marriages now have ORACC's morphology in the zip on disk. Round 10 worked without it.

## Lines nobody read after their last change
**The last reader's 101 lines.** I read each in a list of before and after, the Hebrew only, not against the Sumerian; no independent reader has seen them.
- **SKT:** 3 7 38 54 55 59 63 64 66 73 78 79 91 95 103 108–111 116 143 151 156–159 164 242–244 247 265 273 278–281 286 298.
- **NSJ:** 43 63 127 157 159 167 180 188 192 196 205 211 216 244 265 267 275 288 296 300 304 316 319 330 337 346.
- **MTU:** 17 18 32 43 59 65 66 92 99 106 116.
- **HRT:** A13 A15 A16 A26 A49 A56 A74 A96 A115 A126 A169 A170.
- **FSH:** A1–A3 A13 A26 A35 A40–A44 A110 B4.
- His headings, introductions and footnotes (37 footnotes in the four files).

**Vowels added by script after the last reading:**
- HRT, 19 lines: `ביצים` → `בֵּיצִים`.
- ENL 38–39, 76–77, 102–103, 128–129; SUD A140; ANG 177; LUG 296, 380, 386, 617, 639, 673.

## Cross-corpus splits left for the lead
| Word | Here | Elsewhere | Suggested |
|---|---|---|---|
| *tuku* of a wife | `נשא` (MTU 43) | `קח` in proverbs 1 D13–14, the same saying | `נשא` in the proverbs too |
| *men* / *aga* | `עטרה` / `כתר` | split in the finished texts | this pair, wherever both can stand |
| *kiĝ₂-tur* | `הַקִּיגְטוּר`, a marsh animal (HRT A29, A77) | `דג־הקִיגְטוּר` in Lugalbanda 393 (written with "fish"); `הַקִּינְטוּר` in Nanše A 43, a copper instrument | the two animals alike; the instrument is another word, but the transcription should be one |
| *mi₂ zid … e / dug₄* | `בחיבה נאמנה` (NSJ 319) | `בטיפוח נאמן` in Lugal-e and Angim | `בחיבה נאמנה`, as the canon's `בחיבה טובה` |
| the formula of SKT 84 | plural | Lugalbanda 200, singular | look at both forms |
| *ĝešnimbar* | `דקל` (the fruit `תמר`) | `תמר` in one of the Sumerian songs (BH B61) | `דקל`; the harmonization of 2026-11-02 gave `תמר` to the Akkadian word |
| *geme₂* | `אמה` | `שפחה` in some finished texts | `אמה` |
