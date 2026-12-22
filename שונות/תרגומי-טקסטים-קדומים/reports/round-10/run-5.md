# Round 10, run 5 – the Old Babylonian hymns and prayers: report

Session `session_01UnH1L1UA83Gqeej8u3SaVq` (title `Round10/Run5: Old Babylonian hymns and prayers`), branch
`translation-round-10-run-5`. 2026-12-22, 18:18–≈ 21:00 UTC, outside the time ranges by the user's instructions to the
parent (first "work now, outside the time ranges, until I say otherwise"; later "Ignore the weekly limit warning: take it
to the end"). One sub-agent at a time. Every quota check said `allowed`; no overage, no stop.

## Done
**The plan row, less one fragment: the new corpus `הימנונות-ותפילות-אכדיים/` – 13 texts, 1,649 entries**, every one
drafted, built and independently reviewed. Base: SEAL (Streck and Wasserman), transliteration with a lemma per word.

| Project | Text | Entries |
|---|---|---|
| `1-שירת-אגושיה/` | AGA Agušaya A (VS 10 214) | 277 |
| | AGB Agušaya B (RA 15 159) | 140 |
| `2-הימנונות-לאשתר/` | ISA Ammī-ditāna's hymn | 60 |
| | ISL the Louvre hymn (AO 6035) | 198 |
| `3-תפילות-הסובל/` | MG a man and his god | 68 |
| | IB "Ištar Baghdad" | 92 |
| | AN to Anuna (PBS 1/1 2) | 156 |
| | MD the prayer to Marduk (CT 44 21 + late copies) | 205 |
| | MM the weeping of Mama | 55 |
| `4-הימנונות-לאל-ולמלך/` | PG Papulegara | 123 |
| | HM the hymn of Hammurabi (CT 21 40–42) | 67 |
| `5-תפילות-הבוחן/` | DA YOS 11 22 | 66 |
| | DB YOS 11 23 | 142 |

The plan's 1,928 "lines" counted every duplicate manuscript line; a duplicate now stands inside its entry.

Files: per text `annotated-<TEXT>.rtl.md`; per project `translation--intro.rtl.md`, the built `translation.rtl.md`,
`project.md` (parallels, key findings, open decisions, proposals, review). For the corpus: `corpus.md`, `renderings.md`
(§6.1–§6.9 the merges and reviews), `translator-brief.md`, `reviewer-brief.md`, `hymn_tools.py`,
`build_parallels_index.py`, `parallels-index.md` (331 rows). Print stubs in `הדפסה/הימנונות-ותפילות-אכדיים/`. Shared
files, in one commit: STATUS, the plan row, guidelines §5.2 and §6.7, history, sources-registry §4.4ad, tools.md, the SEAL
README, 14 recipes and 28 manifest items. `tools/seal_base.py` now reads pages with several manuscripts or two languages.

**Process:** set-up ≈ 10 minutes; three translators, two parts each (≈ 15–20 minutes a part); three fresh reviewers
(≈ 8–10 minutes each).

## Verification
- `hymn_tools.py verify all --strict`: exit 0; 417 + 258 + 576 + 190 + 208 entries OK; one notice (two unreadable lines,
  HM ii2 and iii10, "x x x x x"). `selftest`: 49 lines, 0 failures.
- `check_bible_quotes.py` over every `.md` of the corpus and its print stubs: 0 problems.
- **The three independent reviews changed 153 of 1,649 `>` lines (9 %)**, counted from the git diff: R1 (AGA, AGB, ISA, ISL)
  34 of 675; R2 (MG, IB, AN, MD, MM) 82 of 576; R3 (PG, HM, DA, DB) 37 of 398. By the reviewers' kinds: brackets and gap
  marks ≈ 55, meaning 30, a doubt not shown 26, tense / person / case 20, Hebrew 13, words added 7, consistency 2.
- Other corpora, because `seal_base.py` changed: `kings_tools.py verify --strict` passes for EA, SB, CL, LC, LZ, ES, AN, AK,
  RE, ID. The ten Round 8 SEAL texts give the same `base.tsv`, byte for byte.
- **Two older verifiers fail, not through this run:** Etana (`ET`, line OBM.13) and Maqlû (2 lines, one of them RT 170′):
  eBL changed its text under the finished translations. OBM.13 and RT 170′ were already recorded in Round 9; nothing was
  re-based. The verifiers of the corpora this run does not touch were otherwise not all run (the netherworld corpus's IS,
  Gilgameš, the wisdom corpus and the everyday voices were, and pass).
- The print layout: the new projects have no layout module and print by the folder's default rule; not looked at as a page.

## Key findings
**What the texts show of the ancient mind**
1. **Agušaya: a god's boundless force is answered by a double, not by a punishment.** Ea builds "Strife" from the dirt of his
   nail, in Ištar's own words and measure. Ištar meets her own clamour, complains of it, and learns. The wildness is not
   abolished: it gets a day and a street, the yearly whirling dance *gūštû* that carries her name.
2. **The Louvre hymn: opposites have an owner.** To scatter a house and to found one, to kindle war and to quench it: "yours,
   Ištar". Then men with spindles and women with bows act the list out, "to calm your liver".
3. **The personal god is an advocate.** In "Ištar Baghdad" the god of the father stands before Ištar with the vizier and
   pleads. In the Marduk prayer the difference between people is whether their god walks with them (109–110).
4. **Guilt is not one thing.** The man of MG does not know his sin; IB names anger and a penalty, but no sin; AN and MD name
   both; the goddess Mama, who weeps outside her ruined temple, names neither.
5. **The god's answer to the sufferer (MG)** is a deadline ("the years are over") and a task (feed the hungry, give water to the
   thirsty), with no explanation and no rite.
6. **The ideal king has learned to laugh in the temple** (Papulegara). The hymn names its god in a chain of storm, net and lion
   without "like". Hammurabi has every gift and is asked five times: "for whom are you waiting?"
7. **The diviner fears a false answer.** YOS 11 22 asks eight times for truth, and never for a good result. YOS 11 23 does ask
   for good signs for the client, and then asks for the same signs reversed, against him.

**Where they meet the Bible** (331 rows in the index)
- The same words in one phrase: *šipruš nukkur* ↔ Isa 28:21; *libbāti malû* ↔ Ezek 16:30; *šunnû ṭēmi* ↔ Ps 34:1; *pilakkī
  ukallū* ↔ 2 Sam 3:29; *rēma šakānu* ↔ Isa 47:6; "let the house lift its head" (Papulegara) ↔ Ps 24:7; *imtu* poured ↔ Ps 79:6.
- The same thought: life asked and given (ISA 45–48 ↔ Ps 21:5, but there a goddess asks for the king); the hungry and the
  thirsty (MG 63 ↔ Prov 25:21); womb and mercy in one word (AN 47 ↔ Isa 49:15); the right hand held (AN 112 ↔ Ps 73:23);
  "dead dust – what can it add to the god?" (MD 69 ↔ Ps 30:10). Of that line only "dead dust" is on the Old Babylonian
  tablet; the question itself is in the first-millennium copies.
- *kapāru* "wipe", on the diviner's lips (DA 6 ↔ Isa 6:7): the physical sense of `כִּפֵּר`.
- Reversed: a god "builds" a woman over against someone, but as a rival (AGA v27′ ↔ Gen 2:22); a house with its head in the sky
  is a blessing (PG vi25′ ↔ Gen 11:4); a goddess leaves her temple and no guilt is named (MM ↔ Ezek 10).

## Decisions taken
- *Ṣāltum* is a speaking name, `מְרִיבָה`; *bukratu* `צאצאית`, not "first-born"; the Louvre refrain `– שלך הוא, אשתר.`; *kapāru*
  `כִּפֵּר` and *qadištu* `קְדֵשָׁה` as the cognates they are; `{הלוח הקדום}`, `{לוח B}` as witness tags in the line.
- AGA vii2′ is read *šūpîš* "in splendour", against SEAL's "to pray". It needs a corrected sign, so it carries an asterisk.
- HM *iddikkum* "he gave you" and *tuqaʾʾa* "you wait", against SEAL's lemma in the first and its English in the second; the
  Sumerian column supports both.
- The full lists are in each `project.md` and in `renderings.md` §6.

## Questions for the user
None that blocks the work. If a copy of **Starr 1983, *The Rituals of the Diviner*,** can be had, YOS 11 23 should be compared
with it.

## Problems and skipped items
- **Left out: the Hammurabi fragments UET 1 146 // VS 24 41** (SEAL 7523): three isolated windows of 8, 12 and 10 half-lines, with
  no beginning, end or connection. Its one complete sentence is mentioned in HM's head.
- **YOS 11 23 (142 lines) rests on our own reading.** SEAL gives no English and Starr is not at hand; only grammar and SEAL's
  lemmas control it. Lines 33, 68–69, 93, 125, 136, 138–139 and 142 are guesses or `…`.
- Other weak places, marked in the lines: the Louvre hymn, column ii and v24′–47′; AGB vi1–10; IB 21–23; AN 76–80; MD 47–56 and
  70–103; every speaker of MM.
- **Damage** (lines with at most one readable word): AGA 21 %, AGB and PG 17 %, HM 14 %, AN 12 %, MD 11 %, ISL and MM 7 %, MG 5 %.
- The reviewers had no dictionary on disk, no tablet photographs, and knew Oshima 2011 (Marduk) only through SEAL.
- `seal_base.py` fails on the page of the Hammurabi prologue (node 7520, "duplicate label v1"), and did before this run.
- eBL lists "Prayer to Marduk 1" (L/3/1) without lines: check again before Round 11's run 5.
- **Sources (`sources_sync.py fetch`):** 142 files changed online since our copies (84 eBL, 48 eBL fragmentarium, 10 others),
  and 19 failed (TITUS, CAB, web.archive.org, the OTA's entity file, ORACC's literary zip). None is a base text of this run.
- The first eight commits of the branch lack the attribution lines; they were already pushed and were not rewritten.

## Cross-corpus splits left for the lead
| Word | Here | Elsewhere | Our view |
|---|---|---|---|
| *nīru* "yoke" (also the part of the liver) | `עול` | Theodicy `מוטה` | `עול` everywhere |
| *ḫāwiru* | `אִישָׁהּ` (a wife's husband); `חתנים` (IB 84) | Gilgameš `חתן` | keep, by sense |
| *unnīnu* | `שוועה` (so Ludlul) | `תחנונים` (harmonization 2026-10-21) | `שוועה`; `תחנון` is *teslītu*'s here |
| *anzillu* / *ikkibu* | MG 14: `תועבה` / `איסור` | *ikkibu* `תועבה` | keep, that line only |
| *tāḫāzu* | `מערכה` | `מלחמה` | the lead's choice |
| *utukku*, *utukkatu* | `רוח` | wisdom: transliterated in demon lists | keep, by sense |
| *nannāru*, common noun (ISA 31) | `מְאוֹר` | the god's name transliterated | keep |
| *tarāku*, *paṭāru*, *nasāḫu*, *liptu* in DB | by sense (`כהה`, `נבקע`, `מרט`, `מגע`) | `הלם`, `פטר`, `נסח`, `נגע` | keep: extispicy terms |
