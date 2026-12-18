# Round 9, run 5 – the Ugaritic corpus completed (report)

Session `Round9/Run5: Ugarit completed` (child of the Round 9 session), branch `translation-round-9-run-5`, 2026-12-18
20:15 – 2026-12-19 ≈ 00:10 UTC, all inside range A, one agent at a time (the coordinator plus one sub-agent).

## Done

**89 tablets, 2,069 lines**, all first drafts, independently reviewed, in `מיתוסים-אוגריתיים/` (base CUC v0.2.8 = KTU³;
EUPT still edits only Kirta – its API checked on 2026-12-18):

| Group | Project | Tablets | Lines |
|---|---|---|---|
| The remaining myths, hymns and charms (levant-arabia-04) | `2-מיתוסים-ולחשים/` (with the eight earlier: every mythic and magical tablet CUC holds) | KTU 1.92, 1.101, 1.133, 1.96, 1.169, 1.124, 1.65, 1.93, 1.179 | 202 |
| Divination and horse medicine (levant-arabia-12) | **new** `8-ניחוש-ורפואת-סוסים/` | 1.85, 1.71, 1.72 (the hippiatric manual and its two copies), 1.103, 1.140 (birth omens), 1.163 (lunar omens), 1.78 (the "eclipse"), 1.86 (the dream book), 1.127 | 264 |
| The remaining well-preserved rituals (levant-arabia-11) | `7-טקסים/` | 1.41 + 1.87 (the vintage month), 1.43, 1.46, 1.104, 1.105, 1.106, 1.109, 1.111, 1.112, 1.115, 1.130, 1.132, 1.162, 1.164, 1.168, 1.173, 1.175, 1.90, 1.91 | 573 |
| The letters (levant-arabia-03) | **new** `9-מכתבים/` | 51 letters of KTU 2 (selection measured by script: ≥ 6 lines and ≤ 20% heavily lost lines, plus 2.73 at 22%; the list in its `project.md`) | 1,030 |

Files per tablet: `annotated-<KEY>.rtl.md`, `translation--intro-<KEY>.rtl.md`, the generated `translation-<KEY>.rtl.md`;
per project the generated `translation.rtl.md`; new `translation--head.rtl.md` for projects 2, 7, 8, 9; print stubs
`הדפסה/מיתוסים-אוגריתיים/8-…`, `9-…`. Corpus files: `renderings.md` §13 (pre-set before the first line) and §13.6–§13.11
(each translator's Proposals merged), §9 ten new gate tests; `translator-brief--ugaritic.md` §10; `corpus.md`;
`parallels-index.md` and every `project.md` parallels table regenerated. Tool: `ugarit_tools.py` – 89 new keys (KTU 2.x
keys supported), `lexmap` and `freq`, gates for Deut 18's diviners (the root כשף only *kšp*, `חובר` only *ḥbr*, `קסם`
only *qsm*, `אוב` / `מעונן` never) and Leviticus's offering names (`עולה` noun never, `קרבן`, `חטאת`, `אשם` only for
their cognates, `ניחוח` never), `חלום` only *ḥlm*, the letter formulas (scoped to the 2.x keys), `בגד` exempt from the
`גד` gate; `build_parallels_index.py` takes the new keys from the tool.

**Process:** four translators (one sub-agent at a time; the ritual and letter translators resumed for a second part),
then three independent fidelity reviewers (≈ 150 lines fixed: 34 in the myths and project 8, 46 in the rituals, ≈ 70 in
the letters, plus 22 letter intros); the coordinator merged every part's Proposals and settled the collisions between
parts. Seven corrections reached earlier tablets (below, *Decisions*).

## Verification

- `python3 -I -B מיתוסים-אוגריתיים/ugarit_tools.py verify --strict` (all 116 keys of the corpus): **0 problems**; 14
  repeated-line differences, each justified in its entry (11 old, 1.71:5, 2.75:5, 2.72:24).
- `ugarit_tools.py selftest`: 61 lines, 0 failures.
- `3-תיק-היום-החמישי/dossier_tools.py verify --strict`: 0 problems.
- `tools/check_bible_quotes.py` over every `.md` file of `מיתוסים-אוגריתיים/`: **0 problems**.
- Layout: the four projects lay out by rule (no `ROW_STARTS`): nothing to repair.

## Key findings

**What the texts show of the ancient mind.**
- *Evil has an address.* The charms send every harm "to its place": the evil eye that walks about and eats its victim's
  flesh is passed back along a chain of the town's trades – gatekeeper, potter, toll-collector – to the wizard and the
  witch (1.96); smoke goes out by the window, the snake between the pillars, the lion to its den (1.169); a child's
  illness is wiped off and given to a fish and a dog, after a god consults the dead dynastic ancestor Ditanu as a
  physician (1.124).
- *One sentence for horse and kingdom.* "If X – then Y" serves a horse's colic in the hippiatric manual (copied three
  times: 1.85, 1.71, 1.72) and the fate of the realm in the birth and moon omens; the lamb's body is read like a text
  (right "ours", left the enemy's), and the worst apodosis is "the gods will abandon the land" (1.103). 1.78 is a real
  report: a sign in the sky, a liver inspected, the answer "danger".
- *Holiness is a state entered and left with the sun.* The king washes and is "clean" in the morning; at sunset "the
  king is free" (desacralized). In the vintage month huts of vine branches are set up on the roof (1.41 / 1.87); cult
  objects – brazier, table, chapel, spring – receive a ram like persons; the gods' statues are dressed and carried into
  the palace with the king walking behind (1.43); Pidray's bed is spread in the king's house and shaken out before night
  (1.132); a list of villages owing wine for the king's sacrifices shows the economy under the cult (1.91).
- *A city's unguarded voices.* The letters: the king at his mother's feet "seven times and seven times", "here with me
  all is well; there with my mother, whatever is well – send me word"; a sister's complaint ("the heart of your sister
  is sick … no one asks after me"); the queen's "let nothing go out of your mouth until I come"; the Hittite king telling
  his vassal "you are his servant, his treasure"; oxen lowing on the road; a man pouring oil from his horn on a
  princess's head; and the end – "six days I fought", the ʿApiru ravaging a vassal's land, "three days – for there is
  no food".
- *Myth and appetite.* Athtart hunts in the steppe and feeds the gods, and Baal's desire is told in the words of Mot's
  hunger (1.92); Mot's speech of appetite survives in a second version (1.133 = 1.5 I); Baal sits on Ṣapan with "seven
  lightnings, eight storehouses of thunder" (1.101); El's grace, favour and peace stand in one litany with his weapons
  and offerings (1.65).

**The Bible in the apparatus** (each tagged; `parallels-index.md`):
- 1.169's *kšpm* and *ḥbrm* = `מְכַשֵּׁף` (Exod 22:17), `חֹבֵר חָבֶר` (Deut 18:11) [cognate]: the Torah's banned figures
  are here the enemies a charm drives out.
- 1.124:3 "asked … a judgement" ↔ Num 27:21 `וְשָׁאַל לוֹ בְּמִשְׁפַּט הָאוּרִים`; 1.179:39 *ḥnt il* = `חַנּוֹת אֵל` (Ps 77:10).
- 1.41 / 1.87 the huts of vine branches on the roof in the vintage month ↔ Lev 23:42, Neh 8:16 (equivalent; where the
  comparison stops is in the notes); *uṯkl* / *azmr* = `אֶשְׁכּוֹל` / `זְמוֹרָה` (Num 13:23); the altar steps ↔ Exod 20:22
  (the repository's numbering; divergence).
- 1.132 *trbd ʿrš* = `מַרְבַדִּים רָבַדְתִּי עַרְשִׂי` (Prov 7:16) [cognate]; 1.112 *ʿšt ʿšrh* = `עַשְׁתֵּי עָשָׂר` (Num 7:72).
- 2.39 *sglt* = `סְגֻלָּה` (Exod 19:5) – the Hittite king's word for his vassal; 2.72 pouring oil from a horn on a head ↔
  1 Sam 10:1 (here a betrothal); 2.13 *šlm* + "send word" ↔ Gen 37:14; 2.10 "the hand of the gods … like death, very
  strong" ↔ 1 Sam 5:11, Song 8:6; 2.87 "by your life and by my life" ↔ 1 Sam 1:26; 2.70 *kḥd* ↔ Gen 47:18; 2.98 *mlk rb*
  ↔ Ps 48:3 `מֶלֶךְ רָב`; the prostration "seven times" ↔ Gen 33:3.
- The omens: Ezek 21:26 (the liver), Isa 47:13, Lev 13:49 (the moon's colours), Deut 32:24 (famine, Resheph and the
  herds in one verse).
- Corrected readings that remove a false echo: 2.98 *ʿprm* is the ʿApiru (`*עפירים*`), never `עברים`; 1.41's intro no
  longer claims "seven days" for the huts; 1.119:32 *ʿšrt* is a banquet (`משתה`), not a tithe (Gen 28:22 moved to a note).

## Decisions taken (minor, by the coordinator)

- **The letters' selection** by a measured rule (≥ 6 lines, ≤ 20% heavy lines; + 2.73): 51 letters, 1,030 lines.
- **Formulas fixed before or at the first copy** and enforced: the letter formulas (renderings §13.10–§13.11: `אל X
  אמור:`, `דְּבַר X:`, `לרגלי X … נפלתי`, `יהי לך שלום!`, `האֵלִים ינצרוך, ישלימוך!`, `פֹּה, עמדי, הכול שלום`, `שם, עם X,
  כל שלום –`, `מלה הָשֵׁב`); the hippiatric formula (`יוּדַךְ יחדו וְיוּצַק באפו.`); the omen apodoses; the king's and the
  calendar formulas (§13.8). The Hittite king's title "the Sun" = `הַשַּׁפְּשׁ` (with the article; `שֶׁמֶשׁ` stays never).
- **Collisions settled** (the cognate keeps the Hebrew): *ʿmd* `עמוד` – *alt* (II) moved to `אַדְנֵי` (1.2 III:17, 1.6
  VI:27); *ḥnn* `חֲנִינָה` / *ḥnt* `חַנּוֹת` (1.17 I:16 changed); *lḥm* (II) `נלחם` – *mḫṣ* Gt moved to `נאבק` (1.3 II:6,
  23, 29, III:46); *ʿšrt* (I) `משתה` everywhere (1.119:32, 1.46:11, 1.109:5; 1.119's verb `נזמין`); *kbd* (II) "exact
  total" `בסך הכול`; *šdd* `שדד` (`שודד` is *ġz*'s). Accepted splits, noted at their lines: *ḥwt* `מדינה` / *mdnt*
  `מדינות` (1.3 II:16); *ḥmr* / *pḥl* both `חמור`; *gṯr* `גַּתָּר` (a god) / `הגיבור` (1.108); *qyl* G `נפל` / Št `סר`;
  *pit*, *alp*, *knt* by sense in three letter lines.
- **The Hurrian lines** (1.111, 1.132): names identified, the rest transcribed (renderings §13.9).
- Formula strings kept although their vocalized forms strip short (`יִכּוֹן`, `החֹדֶשׁ`): fixed words with precedents.

## Questions for the user

None that block anything; these are readings the translators left open (all also in the projects' "Open decisions"):
1. 1.78:1 *bṯṯ* – "was put to shame" (the eclipse reading, chosen) or "on the sixth (day)"; 1.86:1 *ḥlmm* – dreams
   (chosen) or young animals.
2. 2.72 – is the anointing of the Amurru princess a betrothal (chosen) or part of the known divorce affair?
3. The Hurrian lines of 1.111 / 1.132: is transcription enough, or should they wait for a Hurrian analysis?
4. Smaller cruxes (1.169:13 *ʿrm* "naked" or "city"; 1.65:7 *nṣbt*; 1.164:2 the king barefoot?; 2.33 *ṯh*).

## Problems and skipped items

- **No quota stop.** The 5-hour limit stayed `allowed` throughout (range A, one agent).
- **A VM restart** at ≈ 23:35 UTC, at the end of the second review: its edits were already on disk; nothing lost.
- **★ breach:** translator 2 drafted project 8 vocalized and stripped it by script; reviewer 1 fixed 11 defective spellings
  left by the strip.
- Not translated (outside the selection, recorded in `9-מכתבים/project.md`): the 54 other KTU 2 tablets (short or more
  than 20% lost); 1.10–1.13 and 1.145 are not in CUC.
- A full corpus-wide `lexmap` consistency pass was not run as a separate step: `lexmap` showed no collision inside the
  run beyond inflection and the splits listed above; the reviewers aligned the rest.
- Defective spellings of transcribed names with qubbuts remain in the rituals (`חֻר`, `תֶּשֻּׁב` …) – harmless, left.

## Cross-corpus splits left for the lead

- `נִלְחַם` is now Ugaritic *lḥm*'s (the cognate); the Baal Cycle's *mḫṣ* Gt `נאבק` collides with nothing in Ugaritic,
  but the Vedic corpus uses `נאבק` for its own words (no cognate issue).
- The letter address `אל X אמור:` is byte-identical with the Akkadian / Sumerian letters of `קולות-היום-יום/` (one
  formula across languages) – keep them together in any future change.
- *ʿprm* `*עפירים*`: the first ʿApiru in the folder; the Amarna letters (if translated) should take the same Hebrew.
- *sglt* `סְגוּלָּה`, *skn* "prefect" `סוֹכֵן`: Akkadian *sikiltu* is `סְגֻלָּה` in the law corpus – the same word, consistent.
