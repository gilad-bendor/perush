# Round 12, run 2 – Sumerian companions II: laments, the Dumuzid cycle, elegies, A Man and his God, proverbs (report)

Session `Round12/Run2: Sumerian laments, Dumuzid, elegies, proverbs`, branch `translation-round-12-run-2`; 2026-12-23, 11:29 – about 14:05 UTC, one agent at a time.

## Done
Plan row SU5 (candidates sumer-11, 13, 17, 18, 22): **1,471 entries**, a first draft, every text independently reviewed.

| Key | Text (ETCSL) | Folder | Entries (of) | Left out |
|---|---|---|---|---|
| LNI | The Lament for Nibru (2.2.4) | `קינות-על-ערים/4-הקינה-על-ניפור/` | 326 (326) | – |
| LER | The Lament for Eridug, with the Urim version (2.2.6) | `קינות-על-ערים/5-הקינה-על-ארידו/` | 180 (191) | A75–80, C54–58 |
| DGA | Dumuzid and Ĝeštin-ana (1.4.1.1) | `העולם-התחתון/7-דומוזי-וגשתין-אנה/` | 73 (73) | – |
| IBL | Inana and Bilulu (1.4.4) | `העולם-התחתון/8-איננה-ובילולו/` | 126 (137) | 8–26 (11 lines) |
| NAN | Lu-diĝira's elegy on his father Nannaya (5.5.2) | `קולות-היום-יום/4-קינותיו-של-לו-דינגירה/` | 102 (112) | 42–46, 58–62 |
| NAW | his elegy on his wife Nawirtum (5.5.3) | same | 66 (66) | – |
| MH | A Man and his God (5.2.4) | `ספרות-החכמה-והצדיק-הסובל/9-אדם-והאל-שלו/` | 122 (141) | 20–27, 82–97 (19 lines) |
| P4 | Proverb collection 4 (6.1.04) | `קולות-היום-יום/2-משלים-שומריים/` | 58 (66) | 4.13 4.19 4.20 4.41 |
| P5 | Proverb collection 5 (6.1.05) | same | 220 (240) | 5.16 5.17 5.18 5.25 5.33 5.40 5.53 5.x8 5.x9 5.85 5.105 5.114 5.e1 5.e2 |
| P8 | Proverb collection 8 (6.1.08) | same | 102 (120) | 8.a3 8.a7 8.b1 8.b26 8.c3 8.c4 8.d1 8.d3 8.d4 8.d5 8.e9 |
| P13 | Proverb collection 13 (6.1.13) | same | 96 (105) | 13.2 13.30 13.31 13.32 13.56 13.58 13.59 |

**The rule for leaving out** (`python3 -I -B tools/sux_companions.py damage`). A line is readable when at least 60 % of its words stand outside brackets and gaps, and at least two remain. Out of a poem: a stretch of five or more lines
that begins and ends unreadable, less than a third of it readable, never two readable lines in a row. Out of the proverbs: a proverb with fewer than two readable words, or under 60 % readable.
Near misses, kept (60–70 %): 4.42 4.53 4.55 4.56; 5.8 5.9 5.47 5.51 5.52 5.x1 5.88 5.91; 8.e1 8.e10; 13.1 13.27 13.29 13.37 13.44 13.47 13.55. ETCSL's numbering skips lines in places, so a range can hold fewer lines than its numbers suggest.

**Files.** Each project: `annotated*.rtl.md`, `translation--intro*.rtl.md`, `translation.rtl.md` (generated), `project.md` (decisions, proposals, key findings, review); six new print stubs in `הדפסה/`. Eleven new folders in `sources/ETCSL/`
(committed, CC BY-NC-SA). Corpus files: `corpus.md`, `renderings.md` (laments §12, netherworld §15, everyday voices §11, wisdom §13), `parallels-index.md` with key findings. Shared files, once: STATUS, the plan row, guidelines §5.2 and §6.7,
history, tools.md, sources-registry §4.4ag, `tools/verify_all.sh`. Briefs: `run-2--translator-brief.md`, `run-2--reviewer-brief.md`.
**Tools:** the new `tools/sux_companions.py`; new keys and gate licences in `lament_tools.py`, `netherworld_tools.py`, `kol_tools.py`, `wisdom_config.py` / `wisdom_tools.py`; the index builders.

**Older lines changed, in the run's four corpora:** proverbs 1.115 and 2.100 (*bid₃* `פי־הטבעת`, was `צואה`); 1.D6, 1.D105, 2.A113, 2.A117 (the written *-e-še* now has its `– כך אמר`). **87 rows of the Lament for Sumer and Urim had never entered
the laments' index** since Round 6 (its builder read `###` headings only): repaired.

## Verification
- Final run, all with `--strict`: `lament_tools.py` LU CA LSU LNI LER, `netherworld_tools.py` IS IN NE GEN DD DGA IBL, `kol_tools.py` LOVE PROV LET ELE, `wisdom_tools.py`: 0 problems. ER fails, as before this run (eBL changed its edition).
- The repeated lines that still differ in the laments differ in gender, number or a bracket (LNI 54 / 56, 100 / 164; LER A39 / A40, C8 / C14 / C20 / C25, C19 / C24).
- `tools/verify_all.sh` whole, on this machine: beside the three known eBL editions, `hymn`, `kings-AK`, `kings-RE` and `vedic` stop because their git-ignored base files are not on a fresh machine, and `egypt` reports 2 problems.
  This run changed nothing that those five read; the cause of the 2 in `egypt` was not looked into.
- `tools/check_bible_quotes.py`: 0 problems on every new or changed `.md` of the four corpora and the shared files.
- Index rows: laments 580, netherworld 825, everyday voices 552, wisdom 1,789.
- **Not checked:** the HTML / PDF pages of the stubs; no layout modules were made.

### The independent review, per pass
Three fresh reviewers, none of whom had drafted. In the blind reading the reviewer wrote a reading from the source and lemmas alone, saved it, and only then opened our Hebrew.

| Text | Reviewer | Blind | Fidelity | Consistency | Hebrew | Lines changed |
|---|---|---|---|---|---|---|
| LNI | R1 | 77–178, 212–323 | 14 | 6 | 15 | 34 of 326 |
| LER | R1 | C2–C53, C59, U.A1–U.B8 | 9 | 4 | 11 | 24 of 180 |
| DGA | R2 | all | 7 | 0 | 3 | 10 of 73 |
| IBL | R2 | 65–124, 137–177 | 12 | 2 | 10 | 24 of 126 |
| NAN | R2 | 63–112 | 11 | 5 | 8 | 22 of 102 |
| NAW | R2 | all | 12 | 4 | 4 | 19 of 66 |
| MH | R2 | all | 20 | 2 | 13 | 33 of 122 |
| P4, P5, P8, P13 | R3 | P5 C1–D89, P8 A1–B70, P13 1–50 | 29 + 14 | 10 | 52 | 104 of 476 |

Together 936 of the 1,471 lines were read blind, and 270 lines changed. The proverbs' first number is what the blind reading alone found: 29 lines that followed ETCSL's English against the Sumerian or beyond it, or were unclear.
**After the reviews** the coordinator made one more change, which no reviewer saw: twelve lines with a doubled verb for a *marû* stem were undoubled (LNI 110, 118, 153, 165, 214, 221; LER A7, A8; P5 B11, D65; P8 B17; P4 B25).

## Key findings
**The ancient mind.**
- **The Lament for Nibru.** The city was destroyed by its own lord, and the poem does not say his name for 133 lines. "What did it do?" (74) is never answered, and no sin is named. The restoration undoes the ruin verb by verb (92 / 159, 71 / 143, 4 / 168).
  The poet dictates to the city what to plead (142–149). A good day is first of all one when "no one shall say a strange word to another" (284–293). The king's tears are oil and honey on the god's flesh (305–308).
- **The Lament for Eridug.** A god is present in his city when his name is said at the evening meal; the other gods' names still are, Enki's is not (C5–C33). His own chair and bed call him home (C45–C48). The storm "knows no good, knows no evil" (A20).
- **Dumuzid and Ĝeštin-ana.** The demons say what they are, "no mother, no wife", in words close to the sister's lament for her hunted brother (44, 49). The substitute argues his case in court, and no one answers it (24–28). There is no half-year ending here.
- **Inana and Bilulu.** Vengeance makes the killer useful: the old woman becomes a skin of cold water in the desert, and the dead man is "found" by an offering where he vanished. "Equal" is the poem's first and last verb.
- **The elegies.** Illness is someone who meets the father, seven times (NAN 3–9); beside it stands "the place of murder", and the poem does not reconcile the two. The sun, the moon, Gilgameš and Etana now help the newly dead. The husband asks nine times "where? let me find you!" (NAW 48–56).
- **A Man and his God.** "On no day did a mother bear a child without guilt" (104) is a saying of wise youths, which the sufferer quotes of himself. He does not ask why he suffers, only why he is "less" (44–45). The healing repeats the complaint in its own words for the body and the heart;
  friends, shepherd, hunger and dreams are never mentioned again, and the god never speaks.
- **The proverbs.** The elephant and the small bird: to each its measure (5.1, with Akkadian glosses that seem to hear a coarser boast). The goat saved by her name (5.55); the fox's arithmetic (5.x5); the wolf who swears off lambs before Utu (5.x6, 5.x10).

**The Bible in the apparatus** (echoes of thought and wording; none is a source):
- "How long … will you not have mercy?" and its answer (LNI 80, 133–150, 197 ↔ Zech 1:12, 16); the city told what to cry (↔ Lam 2:19, where no answer comes); defiled by a stranger's look (LER A86–87 ↔ Lam 1:10); living in a strange city (LER C40 ↔ Ps 137:4: there the people, here the god).
- MH 104 ↔ Job 15:14, said there against Job; Ps 51:7 is a divergence, since the line does not say that birth is the guilt. MH 113 ↔ Job 13:23; MH 115 ↔ Josh 7:19.
- The mourning cry *a šeš-ĝu₁₀* = `הוֹי אָחִי` (DGA 42–46 ↔ Jer 22:18). Wronging a stranger is an abomination of Ninurta (13.57 ↔ Exod 22:20). The slave woman's son (4.43 ↔ Gen 21:10, a divergence).

## Decisions taken
Recorded in the `renderings.md` sections and the `project.md` files; the main ones:
- *niĝ₂-gig* by sense: a deed, or a god's, `תועבה`; suffered `הדבר המר`; the laments' Emesal *aĝ₂-gig* `מרירות`.
- *ḫe₂-* in LER C4–C25 affirms (`אכן`), in C45–C51 wishes. A line-final *-a-am₃* is a plain past.
- 5.x10: the end is given to Utu, not to the wolf (against ETCSL; the reviewer's blind reading agreed). *lu₂-gub-ba* `לוּגוּבָּה`, not `נביא`.
- *gir₅* `זר` in the proverbs, so that Exod 22:20 is not written into 13.57.

**The two points Round 11 left open**
- ***silim-eš₂ dug₄* "to praise":** my texts have no instance (only *silim(-ma)* as a greeting or "well-being": DGA 8, 53, NAW 60, NAN 96, MH 110), so there is **no new evidence**. The older lines do show that two verbs are involved. The Anzud Bird 97–98 has *iri … me* "praise" beside *silim-eš₂*, and `כשלם משבח` renders both.
  In the others the verb is only *dug₄ / e* "say". Suggested, not decided: `"בריא!" אמר` wherever the verb is *dug₄ / e*. That would change NG 63 and DIP A27, whose verbs are *e* "say"; in DIP B14 and B16 the verb is lost but for its *-e*, so they follow DIP A27.
- ***suḫ* `נסח` / `קטף`:** LNI 220 *me-bi me-ta suḫ* "chosen from" (`נבחרו`) and LER A44 *suḫ* of an ornament (`נעקרה`, uncertain) add the sense "pull out" and nothing for "pluck". The same clause, *ur₂-ba … bur₁₂, pa-ba … suḫ* "pulled up its roots, tore off its branches", stands in Bilgameš, Enkidu and the Netherworld
  30, 73, 117, 144 with `נסח`, and in Lugalbanda with `קטף`. **Ruling proposed: `נסח` of branches.**

| Text (outside my corpora) | Line | Now | Proposed |
|---|---|---|---|
| Lugalbanda in the Mountain Cave (`אגדות-מלכים/5-…/annotated-2.rtl.md`) | 295 | `… בשורשו עקר, את ענפיו קטף;` | `… בשורשו עקר, את ענפיו נסח;` |
| same | 310 | `… בשורשו עקר, את ענפיו קטף;` | `… בשורשו עקר, את ענפיו נסח;` |
| same (restored line) | 322 | `⟨… בשורשו עקר, את ענפיו קטף;⟩` | `⟨… בשורשו עקר, את ענפיו נסח;⟩` |

## Questions for the user
None.

## Problems and skipped items
- **Not every draft was independent of ETCSL's English**, which lay in the same data folder as the sources. It was opened before drafting for P5 5.41–5.84 (108 lines), LER C28–C59 and part of U, and a paragraph of IBL (1–5). The reviewers were told; 5.41–5.84 and the LER passages were read blind and corrected, and LER U.A1, A3 and A4 still lean on ETCSL and are starred.
- **535 lines were not read blind:** LNI 1–76, 179–211; LER segments A and B; IBL 1–45, 136; NAN 1–57; P4; P5 A, B, D90–D161; P8 C1–E18; P13 51–101. They were reviewed beside the Hebrew.
- No ORACC, so no morphology: every verbal chain is our analysis. The printed editions (Tinney, Green, Alster, Kramer, Jacobsen) are © and were not consulted.
- **Cruxes left open**, starred or footnoted: LNI 91, 100, 124, 141, 155, 161–162, 190, 212, 215, 261, 287, 318; LER A21, A24, A43, A52, C13, C18, C23, C36; IBL 1–5, 37–40; NAN 91–95; MH 30–31, 44–45, 105–112; proverbs 5.77, *uš-bar* (8.e2–e3), *ur mu₂-da*, *SIG₇-a*.
- **Quota:** a weekly `allowed_warning` throughout, no stop, no overage. For that reason everything was drafted and pushed before the later reviews.
- `sources_sync.py fetch` ended with 21 failures and 138 items "changed", none of them needed here.
- Several sub-agents ran a read-only `git status` although the brief forbade git; no effect.

## Cross-corpus splits left for the lead
- *suḫ*: the table above. *silim-eš₂ dug₄*: the suggestion above.
- **Ĝeštin-ana:** `גֶּשְׁתִּין־אַנָּה` (Dumuzid's Dream, the Šulgi hymns, both new Dumuzid texts, a debate poem in `annotated-4-Hoe`) / `גֶּשְׁטִינַנָּה` (the Inana songs C1, I and J; the diviner's prayer DB in Akkadian). Suggested: the first in Sumerian texts; the Akkadian form may stay.
- ***gir₅* "stranger":** `זר` (the laments, the Anzud Bird, the proverbs) / `גֵּר` in Bilgameš, Enkidu and the Netherworld 185, 207. Kept there: those lines are aligned with Gilgameš XII 14, 34, whose *ubāru* is `גר`.
- ***a₂-še*:** `הנה עתה` in LNI, which has *i₃-ne-eš₂* `עתה` beside it in the same lines (247, 297) / `עתה` in MH 64, GEN 295 and Lugal-e 149, 384, 482, 613, which do not. Suggested: keep.
- ***šag₄-ne-ša₄*:** `תחינה` (laments) / `תחנונים` (letters, proverbs, MH): kept by the harmonization of 2026-12-22.
- ***ki-ulutim₂*:** `מקום ההולדת` in all; nothing to do.
