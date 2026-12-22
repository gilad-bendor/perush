# Round 10, run 2 – the Sumerian myths of the gods (report)

Session `Round10/Run2: Sumerian myths of the gods`, branch `translation-round-10-run-2`; 2026-12-20/21 (range B) and
2026-12-22 (resumed outside the ranges by the user's one-time instruction, relayed by the parent).

## Done
The new corpus **`מיתוסים-שומריים/`** (plan row SU3; candidates sumer-02, sumer-08, sumer-04), 1,859 entries, every
text whole:

| Project | Text (key, ETCSL) | Entries |
|---|---|---|
| `1-מעשי-נינורתה/` | Lugal-e (LUG, 1.6.2) | 712 |
| | Angim (ANG, 1.6.1) | 208 |
| `2-אינאנה-ואנקי/` | Inana and Enki (IE, 1.3.1; segments A–I, ≈ 240 lines lost) | 592 |
| `3-נישואי-אנליל/` | Enlil and Ninlil (ENL, 1.2.1) | 154 |
| | Enlil and Sud (SUD, 1.2.2; Version A in segments A–B, Version B `V.`) | 193 |

Files: per project `annotated-<KEY>.rtl.md`, `translation--intro[-KEY].rtl.md`, `translation.rtl.md` (generated),
`project.md` (tables of the stones, trophies, refrains, the *me*, the disguises; the translators' and reviewers'
sections; the generated parallels tables); corpus `corpus.md`, `renderings.md` (§5: seven merged parts),
`translator-brief.md`, `reviewer-brief.md`, `myth_tools.py`, `build_parallels_index.py`, `parallels-index.md` (156
rows, key findings); sources `sources/ETCSL/1.6.2…`, `1.6.1…`, `1.3.1…`, `1.2.1…`, `1.2.2…` (committed, CC BY-NC-SA);
print stubs `הדפסה/מיתוסים-שומריים/` (3). Shared files updated once at the end: STATUS, the plan row, guidelines §5.2
(a block) and §6.7 (a line), history (a "Learned on" block and a changelog line), tools.md, sources-registry §4.4ac.

Process: one agent at a time (the run's share). Translators: ENL then SUD (one agent, resumed), LUG in two parts (one
agent, resumed), ANG, IE in two parts (one agent, resumed); reviewers R1 (ENL, SUD, ANG: 31 lines changed), R2 (LUG: 33
lines + ≈ 45 note lines), R3 (IE: 62 lines + ≈ 35 note places). Each translator made three review passes of its own.

## Verification
- `python3 -I -B מיתוסים-שומריים/myth_tools.py verify all --strict`: all five keys OK (0 problems; the only notes are
  justified "same source, different Hebrew" pairs: ENL 94/99 (ETCSL's `(?)`), IE H224).
- `myth_tools.py selftest`: OK (gate cases incl. the licences added in drafting).
- `myth_tools.py build`: the three `translation.rtl.md` written and verified identical to the `>` lines.
- `python3 -I tools/check_bible_quotes.py` over every `.md` of the corpus and the print stubs: 0 problems.
- No other corpus's file was touched (the canon's tool is imported, not changed). The new translations have no layout
  module yet: they print by the folder's default rule (a layout session's work).

## Key findings
**The ancient mind.**
- *Lugal-e*: the cosmos is founded by a young god's war on the mountain – Asag, born of Heaven and Earth, is ground up
  and renamed "Stone"; a wall of stones turns the mountain waters into the Tigris and makes the land fertile, ending a
  "before" in which the gods themselves carried hoe and basket. Then each stone receives its fate for its conduct in
  the war – the origin of every craft use of stone (bead-boring, moulds, Gudea's statues, weights, flint, kohl), often
  by a pun on its name. Ninurta renames his mother Ninḫursaĝa, and the harvest is handed to Nisaba, the scribes'
  goddess: the epic is a lesson in materials as much as a myth.
- *Angim*: victory abroad must be tamed before it enters the father's house – the gatekeeper Nuska stops the warrior,
  he lays down his weapons, and his power is turned into civic blessing for Nibru; the trophies become an inventory.
- *Enlil and Ninlil*: the gods call Enlil "impure" (*uzug*), not guilty, and he "goes out" of the city; there is no verb
  of force, only the girl's refusal; Ninlil follows him, and his disguises father the netherworld gods as substitutes for
  the moon. The women speak Emesal.
- *Enlil and Sud*: the same marriage told as courtship – the same look, a refusal, then gifts that "return the insult",
  a go-between, washing, escort, blessing; the bride becomes the grain and receives writing and surveying.
- *Inana and Enki*: civilisation as a list – about a hundred *me* (kingship, priesthoods, crafts, music, sex, war, lament,
  judgement, truth and **falsehood**) given by a drunk god and carried by boat from Eridug to Unug; Inana later turns
  his gift "falsehood" against him; at Unug the *me* are shared out to elders, old women, young men and children, and
  she brings more than she was given.

**The Bible in the apparatus** (156 rows; none a source – shared motifs, said so in words):
- the chaos battle and the waters' limit (LUG ↔ Ps 74:13–14, 104:9; Job 38:10–11; Isa 27:1 – here the limit brings
  water *to* the land); the sun and moon fleeing the battle (↔ Josh 10:12, reversed); the monster's birthday among the
  days of ruin (↔ Job 3:3); the stones' fates beside the curses of Gen 3:14–19 [divergence]; *gidim* ~ `אִטִּים` (Isa 19:3);
- the warrior's return (ANG ↔ Ps 24:7–10 reversed: the gate stops him; Ps 68:18–19; Hab 3:5; Deut 32:39 / Isa 45:5's
  "no other" said of the son as Enlil's only champion);
- the seized girl (ENL ↔ Deut 22:23–29, Gen 34, 2 Sam 13 [divergence]; Deut 23:11, Lev 15:18 for "impure … goes out";
  2 Sam 11:2 the bathing woman seen);
- the courtship (SUD ↔ Gen 24; Gen 34:12's `מֹהַר` beside *niĝ₂-de₂-a*; the Song of Songs' "my sister", the cedar bed);
- the gifts of culture (IE ↔ Gen 4:12, 17, 21–22; Exod 31:3; Gen 9:24 and 19:33 for the drunk father; Ps 89:35,
  Num 30:3 for the broken word; Deut 23:18 for *amalu*).
- ETCSL's English corrected in several places that would have made false echoes: "holy" for *kug* "pure" and *gi-rin*
  "flowers", "not yet" in SUD A9–A10, "truly it was so" for the stones' decree, "throne room" for the assembly hall.

## Decisions taken (minor, by the coordinator; recorded in `renderings.md` §5 and the project files)
- The corpus name and folders (`מיתוסים-שומריים/`, three projects); the keys; Sud's Version B labelled `V.`.
- ETCSL's TEI lemmas as the gates' licence in place of ORACC; every verbal analysis marked "our analysis".
- Asag `אַסַג` (the Sumerian form); *kurun* `סובא` (canon); *esi* `אֶבֶן־הָהָבְנִים` (Gudea's Hebrew; diorite in the
  apparatus); the stones' refrain `– כך יהי לו!` as a decree; *niĝ₂-de₂-a* `מַתְּנוֹת־הַכְּלוּלוֹת`; *ušbar* `חותן`.
- Gate licences added between parts for homographs (`שֶׁבָּהּ`, `רֶחֶם`, `ממהר` – the `מהר` gate now reserves only
  `מוהר` –, `עֵינָהּ`, Uraš, Ereš, *u₂-zug₄*); the reviewers' rule for *na-* + ḫamṭu (affirmative unless the context
  needs the negation); the splits *luḫ* / *tu₅* `רחץ` and *ab₂-za-za* / *alim* `תאו` kept by sense.

## Questions for the user
None.

## Problems and skipped items
- **Quota stop:** the 5-hour limit (`rejected`, HTTP 429, reset 03:00 UTC) stopped the Angim translator at ≈ 01:00 UTC
  on Mon 21 Dec, inside range B; it had finished all 208 lines (its notes were on disk). No wake-up reached the session
  in the range; the parent resumed the run on Tue 22 Dec ≈ 04:26 UTC by the user's one-time instruction (outside the
  ranges, quota permitting; it read `allowed` throughout). Nothing was lost (every part committed and pushed).
- ORACC unreachable (TLS) and its zip not local: no ORACC morphology for any of the five texts.
- The © editions (van Dijk 1983, Cooper 1978, Farber-Flügge 1973, Behrens 1978, Civil 1983) and the 1st-millennium
  bilingual recensions of Lugal-e, Angim and Sud are records only.
- Two lines still pass a gate by a paraphrase: SUD A8 `כמו פרה` (the `כפרה` gate) and A124 `*מחצבים*` (`עפרות` / the
  `עפר` gate) – to be licensed in the tool.
- The `ערוה` gate passes `ערוותה` only because the plene form is missing from its list (license it by *gal₄-la*).
- Uncertain readings kept in asterisks with alternatives (ENL 78–79; LUG 382, 384, 709 *di* unrendered; IE F23, I142).

## Cross-corpus splits left for the lead
- Asag: `אַסַג` here and in Šulgi E / `אֲסַכּוּ` in Bilgameš, Enkidu and the Netherworld.
- *esi*: `אֶבֶן־הָהָבְנִים` (Gudea, here) – diorite; harmonize the word folder-wide if preferred.
- *bur₁₂* `עקר` (here, the Lament for Sumer and Urim) / `תלש` (Lugalbanda).
- *ten* `צינן` (IE) / `מכבה־אש` (the Flood Story); *sig₉* `הושיב` (IE) / `הטיל` (Enki and Ninmaḫ).
- The drums *a₂-la₂*, *šem₃*: `תוף־האָלָא` (the canon, here) / `תֹּף־הָאַלָּה` (the laments).
- *ab₂-za-za* `תאו` (here) – optionally `תאו־מים` folder-wide (would touch the Curse of Agade).
- The bracket rule when only the light verb of a compound verb is restored (IE G8, E32–33, H23, H248 left unbracketed).
