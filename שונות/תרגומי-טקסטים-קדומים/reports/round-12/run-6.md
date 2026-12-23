# Round 12, run 6 (AK4): the pre-canonical Akkadian incantations

2026-12-23, 15:53–18:45 UTC, one agent at a time, no stop. Project `כשפים-ולחשים/2-הקסמים-הקדומים/`.

## Done
**92 texts, 1,630 lines, in twelve themes** (eight Old Assyrian texts, one Old Akkadian, the rest Old Babylonian):

| Key | Theme | Texts | Lines | Drafted | Reviewed |
|---|---|---|---|---|---|
| BR | birth | 8 | 183 | T1 | R1 |
| BB | the crying baby | 5 | 90 | T1 | R1 |
| LM | Lamaštu and the spirit-maiden | 6 | 129 | T1 | R1 |
| EE | the evil eye | 4 | 90 | T1 | R1 |
| DG | the biting dog | 7 | 92 | T1 | R2 |
| SC | the scorpion | 10 | 140 | T1 | R2 |
| SN | the snake | 3 | 46 | T1 | R2 |
| WM | flies, worms, leeches | 6 | 74 | T1 | R2 |
| GA | the heart and the belly | 12 | 211 | T1 | R3 |
| DS | diseases and demons | 14 | 281 | T2 | R3 |
| FH | field, herd and house | 5 | 62 | T1 | R2 |
| AN | anger, the trial, the witch | 12 | 232 | T2 | R4 |

**The selection** (`incant_tools.py select`): SEAL files 215 incantations under its three oldest periods; the 17 love spells stand in LAOS 4's project and are pointed to; 28 of the other 198 have no transliteration. Kept: at least 20 readable words, at least 70 % of the words readable, at least half of them Akkadian. The survey's 174 texts and 2,608 lines were before selection
(my own count: 170 with text, 2,500 lines). Left out: 3 mostly not Akkadian, 28 near misses (named in `project.md`), 35 too short, 12 too damaged.

**Files:** twelve `annotated-<KEY>.rtl.md`, twelve intros, a head, one generated `translation.rtl.md` (102 footnotes), `project.md`; print stub `הדפסה/כשפים-ולחשים/2-הקסמים-הקדומים.rtl.md`; renderings §12; `translator-brief--incantations.md` (§5–§6 for reviewers); `incant_tools.py`; `build_parallels_index.py` now reads both projects (185 new rows; Maqlû's 567 unchanged). No layout module: it prints by the default rule.

## Verification
- `incant_tools.py verify all --strict` 0 problems on the twelve keys; `selftest` 35 checks; `check_bible_quotes.py` 0; the love, hymn and kings verifiers still pass; Maqlû shows only its two known problems (eBL changed RT).
- **Formulas, every copy counted** (`formulas`): "not mine" 14, *utammīka* 8, *tamuʾāti* 3, *mannam lušpur* 8, "seven and seven" 4, the rubric 26, TU₆ ÉN É.NU.RU 13: all as fixed.
- **Four independent reviews, 120 of 1,630 lines changed (7 %).** Per reading: fidelity 70, consistency 9, the Hebrew 41 (R1 7 / 1 / 9; R2 13 / 3 / 10; R3 17 / 4 / 4; R4 on AN 32 / 0 / 2; R4 on the rest 1 / 1 / 16).
- **Blind:** every line was read from the Akkadian and written to disk before the Hebrew was opened. Limits, by the reviewers' own word: the briefs named the weak lines; repeated lists were read as blocks; AN's reading was written in one go. SEAL's English was opened last by R2 and R3 only; R1 and R4 had it open during the fidelity reading (against the brief).
- The consistency reading of the whole was not blind; in it the notes of GA and DS were reread in full, those of the other ten themes only searched.
- **After the reviews** I changed FH1.6–7, SC9.11 and vocalized `אִמְרוּ` in GA1.iii19 and DS5.9: no one has read these five lines since. The head of the translation and the key findings of the index are mine and had no reviewer.

## Key findings
**The ancient mind**
1. **The spell is not mine:** the speaker disowns his words; a god threw them, he only took them (already in the Old Akkadian text).
2. **To heal is to say the harm again:** the seizing list returns with "release" (GA1–GA3), the diseases are named again as they are put out (DS1–DS3), the witch's acts return on her body (AN6).
3. **The unborn child is a bound prisoner in a dark sea,** whom the god only sees, unties and shows the road: "bring yourself out" (BR1–BR3). The crying baby is argued with: why did you not cry there?
4. **Harm is birth gone wrong:** the dog's bite bears a puppy (DG), the worm and the sty have pedigrees (WM4, DS12), Lamaštu is a midwife turned round (LM2).
5. **The house is hearth, threshold and noise** (EE1–EE3; AN1, BB4, AN7); a messenger drinks the cure for an absent patient (SC6); the pot of beer is put under oath like the eye (FH3).
6. **Maker against made:** "who turned you into a plant of death?" (SC2.16–20): no answer is given.

**The Bible** (shared motifs): Job 10:11, Ps 139:13–16, Job 38:8–10 at the birth texts; `נחש אשר אין לו קסם` (SN1.13) ↔ Jer 8:17, nearly the same phrase; "whom shall I send" ↔ Isa 6:8, word for word; fire from heaven on the sheep and the young ↔ Job 1:16; the evil eye ↔ Prov 23:6; *andurāru* `דרור` ↔ Lev 25:10; three phrases of Atra-ḫasīs in the mouth of a boasting speaker (AN9.12–16).

## Decisions taken
- *libbu* is `לב` everywhere, also for the belly, with a footnote; `עִבֵּר` for *reḫû* and `אִשֵּׁף` for *(w)ašāpu* keep the roots visible.
- Opaque disease and snake names are transcribed, transparent ones translated, the same in every copy; no modern diagnosis.
- Words of no language stand in `«…»`; Sumerian without Akkadian in `{שומרית: …}`.
- `בעל דברים` and `נודדת שנתו` were removed from FH1: the Hebrew, not the tablet, made half of the parallels with Exod 24:14 and Gen 31:40.
- The witch's vocabulary is Maqlû's; *kapāru* "wipe (a newborn)" is `קינח`, against the hymns' `כיפר` for the mouth: by sense.

## Questions for the user
None.

## Problems and skipped items
- **TIM 9 65 // 66a, the great snake incantation**, has only an English translation on SEAL and no ATF on CDLI; so has CUSAS 32 56. They wait for an open transliteration.
- **Six texts have no English on SEAL:** GA11, DS14, SC3, SC4, SN3 and AN12 rest on our two readings; **AN12 is mostly unread** (the rule measures preserved signs, not sense), and AN11's middle columns are too.
- Weakest lines, starred: BR4.17, BR5.16, BR8.4–13, BB5.2–9; LM3.2–3, 10; EE1.2–4, EE4.1–4; DG6.2–4; SC3.8–10, 22–28, SC4.1–3, SC9.14–15; SN3.1–13; GA4.22–24, GA8.1, 6, 11; DS6.27–34, DS9.8′–12′; AN2.18–24, AN4.21–23, AN7.5–8, AN8.4–5.
- No printed edition or dictionary was consulted (Wasserman, Zomer, George 2016, Farber 2014 are ©): a few glosses rest on our own reading, and say so.
- A page's vocabulary by line on SEAL was found only at the fourth review; I then ran it by script over the lines with a doubt in the other eleven themes (97 hits, one change).

## Cross-corpus splits left for the lead
- *qimmatu* `תלתלים` (AN4) / `צמרת` elsewhere; *šērtu* `אשמה` / `עונש`; *bāštu* `גאווה` (Maqlû) / the hymns' `הדר`; *ernittu* `ניצחון` here (as 2026-11-15) / Gilgameš `משאלה`.
- *sūqu* `שוק` (Maqlû, here) / `רחוב` (Gilgameš, wisdom): `רחוב` is *sulû*'s here.
- *kapāru* `קינח` / `כיפר`; *anzanuzû* transcribed / Ludlul `התהום`; *šuruppû* `צינה`.
- *ṣabātu* `אחז`, but `תפס` in a text that also has *aḫāzu* (the rule of 2026-10-21).

## Corrected after the report (the finalization, batch A, 2026-12-23)
"Whom shall I send" stands in twelve texts, not eight; the "release" list in GA1 and GA3 only (GA2's end is lost); in AN1 and BB4 the threshold is a comparison, not a place; that a god threw the spell and the speaker took it stands in three texts, and "the spell is not mine" in 14 of the 92. The index and the translation's head have the corrected claims.
