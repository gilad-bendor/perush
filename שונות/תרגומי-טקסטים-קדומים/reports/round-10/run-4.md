# Round 10, run 4 – the Hittite prayers: report

Session `session_01UnH1L4UzokmsiCaDXUhWg5` (title `Round10/Run4: the Hittite prayers`), branch `translation-round-10-run-4`.
Set-up and the first translator on 2026-12-21 ≈ 23:55–01:30 UTC (range B); stopped by the 5-hour limit; resumed on
2026-12-22 ≈ 04:27–08:30 UTC by the parent's RESUME (the user's one-time instruction to work outside the ranges; the quota
part of the gate kept: every check `allowed`, no overage). One agent at a time until 06:38 UTC, then up to three (the
parent's share once runs 2–3 were done). Model: Opus 5.5 for the coordinator, six translators and five reviewers.

## Done
**The plan row whole: the new corpus `תפילות-חתיות/` – 15 texts, 2,708 entries** (HPM's 2,638 clauses, plus the clauses
HPM numbers twice, labelled `b`), every one drafted, built and independently reviewed. Base: the HPM "Hymnen und Gebete"
editions (E. Rieken et al., CC BY-SA 4.0), all 47 editions of CTH 371–384 and 387.1, the small parallel editions taken as
parts of their composition's key (the scope rule in `corpus.md`).

| Project | KEY: text | Entries |
|---|---|---|
| `1-התפילות-לאלי-השמש/` | ST: to the Sun-goddess of the Earth (CTH 371.1–2) | 101 |
| | SH: the hymn and plea to the Sun-god (372) | 211 |
| | KZ: Kantuzili (373) | 103 |
| | KP: a king's plea to the Sun-god (374) | 113 |
| | AA: Arnuwanda I and Ašmunikal on the Kaška (375.1–17) | 256 |
| `2-תפילות-מורשילי-השני/` | AR: Muršili II to the Sun-goddess of Arinna (376.1–4) | 258 |
| | TL: to Telipinu (377) | 63 |
| | PP: the Plague Prayers (378.1–8) | 533 |
| | MP: a prayer of Muršili II (379) | 57 |
| | GA: for Gaššuliyawiya (380.1–3) | 65 |
| `3-תפילות-המלוכה-המאוחרות/` | MW: Muwatalli II to the assembly of the gods (381) | 293 |
| | MK: Muwatalli II to the Storm-god of Kummanni (382) | 153 |
| | HP: Ḫattušili III and Puduḫepa (383.1–2) | 200 |
| | PD: Puduḫepa (384.1–3) | 190 |
| | UT: Muršili III / Urḫi-Teššub (387.1) | 112 |

Files: per key `annotated-<KEY>.rtl.md`, `translation--intro-<KEY>.rtl.md`, the built `translation-<KEY>.rtl.md`; per
project `project.md` (Progress, every translator's Proposals, every review), `translation--intro.rtl.md`, the built
`translation.rtl.md`; the corpus's `corpus.md`, `renderings.md` (P0–P3, H2–H9), `translator-brief--prayers.md`,
`parallels-index.md` (198 rows, key findings at its top), `build_parallels_index.py`; print stubs
`הדפסה/תפילות-חתיות/1-…`, `2-…`, `3-…`. Sources: 47 HPM editions (`sources/HPM/GEBET--CTH-*`, parsed files committed, raw
HTML ignored) and 14 TLHdig folders (`sources/TLHdig/CTH-371` … `CTH-387`). Tools: `hpm2md.py` kind GEBET;
`hittite_tools.py` 15 keys (`PRAYER_KEYS`: all four Hittite renderings files apply), alternatives in a name row's Hebrew,
an empty composite licensed by its manuscripts; ≈ 40 licence and row fixes in the law, ritual and myth tables (each
reported by a translator; all keys re-verified). Shared files (one commit at the end): STATUS, the plan row, guidelines
§5.2 ("The Hittite prayers") and §6.7 (the prayer line), history (story + changelog), sources-registry, tools.md, the HPM
and TLHdig READMEs.

**Process:** set-up (≈ 15 min); translator 1 (SH 1–119, stopped by the quota) → translator 1b (SH 120–211, ST, KZ;
resumed for KP, AA) → translator 3 (AR, TL) → translator 4 (PP, MP, GA) → translator 5 (MW, MK, UT) beside translator 6
(HP, PD; its Proposals in a separate file, merged) and reviewer A; then reviewers B, C, D, E; the coordinator merged
every part, fixed the tool between parts, committed and pushed at every step.

## Verification
- `python3 -I -B tools/hittite_tools.py verify --strict` (all 40 Hittite keys: Laws, Instructions, rituals, myths,
  prayers): **0 problems**; entries = base lines and translation lines = annotated `>` lines for every key; the dossier
  copies (IL, HE) identical; 11 repeated-line notices (the 10 old ones and PD 1:86 ~ GI 3:59, a broken one-word line,
  justified in the entry).
- `hittite_tools.py selftest`: 83 lines (14 new prayer lines), 0 failures.
- `מיתוסים-אוגריתיים/3-תיק-היום-החמישי/dossier_tools.py verify --strict`: 0 problems.
- `tools/check_bible_quotes.py` over every `.md` of `תפילות-חתיות/` and its print stubs: **0 problems** (the coordinator's
  own three renderings quotations with `ה'` for the Name were corrected; translators' memory misquotations – Isa 42:6,
  Deut 32:25 – caught by the checker and fixed).
- **The independent reviews changed 135 of 2,708 `>` lines (5.0 %)**, counted from the git diff of the annotated files:
  project 1 – 34 (review A) + 1 (SH 120, review B); project 2 – 41 (review B, with the coordinator's AR 2:25); MW, MK, UT
  – 35; HP – 11; PD – 13. By kind (the reviewers' tallies): brackets ≈ 65 %, fidelity ≈ 15 %, consistency ≈ 12 %,
  tense / mood / person ≈ 8 %. Besides, ≈ 60 note and intro lines lost a reserved word (`בעל דין`, `אשמה`, `משפט`, `מקדש`,
  `גורל`, `השאול`, `כבוד` …).
- The print layout: the three new projects have no layout module; they print by the folder's default rule.

## Key findings
**What the texts show of the ancient mind.** The Hittite word for prayer, *arkuwar*, is the laying out of a case in court:
the king stands before the gods as a defendant and an advocate at once – he names the god "just" (*ḫandant-*) and "lord of
judgement", argues the facts, confesses by "letting go before" the god the offence and the sin (*peran tarna-*), offers
restitution (*šarnink-*, the Laws' word) and asks that the god's anger be "loosened" (*lā-*) and his soul "soothed" –
there is no word of forgiveness. Guilt is searched out, not felt: Muršili's twenty-year plague sends him to the old
tablets and the oracles, which name two causes his father left him (the broken oath with Egypt over Kuruštamma, the
neglected offerings to the Euphrates); "the father's sin reaches the son", and the son confesses a deed he did not do.
The gods are masters fed by their land, and the king's strongest argument is economic: if all die, who will bring you
thick bread and libations? Only Ḫatti feeds the gods well (Arnuwanda and Ašmunikal on the temples burned by the Kaška).
The oldest layer borrows a Babylonian sun hymn and makes the Sun-god judge, shepherd and "father and mother" of the
oppressed; the kings copied it into their own pleas (KP, AR) word for word. Kantuzili's sick man claims his god "since my
mother bore me" and swears what he has not done; the plague prayer's bird "takes refuge in its nest". In the 13th
century the plea becomes a court ceremony – Muwatalli's litany of the gods of every town, with offering tables set on the roof, the
confession repeated before each god invoked – and a family affair: Puduḫepa pleads for Ḫattušili's life before
Lelwani, Zintuḫi and Mezzulla, promising gifts in plain conditionals ("if you … I will give"), and Muršili III builds his
case from oracle answers.

**The Bible in the apparatus** (all typological; details in `parallels-index.md`, 198 rows): the famine for Saul's broken
oath with the Gibeonites, the oracle and the restitution (2 Sam 21:1–14) against the Plague Prayers [equivalent]; the
plague of 2 Sam 24; inherited guilt (Exod 20:5, Jer 31:29, Ezek 18:2, Lam 5:7) [divergence: the Hittite sin "reaches",
it is not "visited"]; the bargain that the dead give the gods nothing (Ps 30:10, 88:11–13, Isa 38:18); the sun as judge
and shepherd (Ps 19:5–7, 23:1, 68:6, 82); "from my mother's womb" (Ps 22:10–11, 71:6) and the oath of innocence (Job 31)
in Kantuzili; the burned sanctuaries (Ps 74, 79; Lam 1:10) in AA; the confession (Lev 16:21) and the vow (1 Sam 1:11,
Gen 28:20) [absent: no vow word in Puduḫepa's promises]; the goddess drinking blood (Lev 17:10–14) [divergence] in GA;
Egypt `מִצְרַיִם` and Tegarama `תֹּגַרְמָה` (Gen 10:3) [cognate names]. The Psalms' words (`חסד`, `צדק`, `ישועה`, `סלח`,
`תפילה` …) are [absent] by finding, kept out of the lines by the reservations.

## Decisions taken (minor, by the coordinator, under the user's standing rule)
- **The corpus and its scope:** a new corpus `תפילות-חתיות/` in three projects (by period); every HPM edition of the plan's
  three rows taken, the small parallel editions included as parts of their key (they repeat the main text's Hebrew).
- **The reservations (renderings P0, §H3–§H4):** the Psalms' and Job's vocabulary never in a prayer line; the real
  counterparts gated. **The genre word:** *arkuwar* = `טענה` (GI's precedent; HPM "Falldarlegung"), not `תפילה`; the corpus
  and folder names keep the modern genre label "prayers", the intros explain the Hittite word.
- **Renderings (P2–P3):** *duwaddu* `אָנָּא`; *genzu-* `רחמים`; *ḫandant-* `ישר`; *arnu-* `הגיע` / *uwate-* `הביא` /
  *upp(a)-* `העביר`; *naḫšaratt-* `יראה` (pl. `אימות`); *uttar* `דבר` everywhere; *nakki-* / DUGUD `נכבד`; ALAM `פסל` for a
  god's statue (the myths' `תואר` for a figure: by sense); SISKUR `מנחה` / `טקס` by sense (as the myths' M3);
  *arkamman piddai-* `העלה מס`; the Sun-deity `אֵל הַשֶּׁמֶשׁ` / `אֵלַת־הַשֶּׁמֶשׁ` by the deity addressed.
- **Tool and table fixes:** the law name row no longer reads Ḫattušili as Ḫattuša (`ḫattuš(?!il)`), the myth row no longer
  reads Kummanni as Kumme, the Storm-god row skips a theophoric personal name, *taknāš* with ā, the `מגדל` gate licensed
  by *šallanu-* (the participle), exemptions for `שמעתי`, `כתבה`, `העבירה`; every escape these made unnecessary removed.

## Questions for the user
None that block. Two choices could be revisited:
1. *arkuwar* "prayer" is translated `טענה` ("plea, case") throughout, to keep the Hittite forensic sense and the Psalms'
   `תפילה` out of the lines; the folder is still called `תפילות-חתיות`.
2. Tegarama is written in its biblical form `תֹּגַרְמָה` (Gen 10:3, an identification scholars hold probable, not certain).

## Problems and skipped items
- **Quota stop:** the 5-hour limit (`rejected`, 21 Dec ≈ 01:30 UTC, after ≈ 1.5 hours of range B: set-up + SH 1–119)
  stopped translator 1 and the session; no wake-up came before range B ended. Nothing was lost (SH 1–119 on disk, committed
  at resumption). Resumed on 22 Dec outside the ranges by the user's one-time instruction (the parent's RESUME); the quota
  part of the gate held (`allowed` throughout; no overage). The stopped sub-agent could not be resumed after the VM
  restart: a new translator continued from the disk.
- **Base:** HPM's composite is empty in a few clauses (SH 151, ST 1:90, MW 1, the MW `b` clauses 89b–159b, PP 4:61):
  translated from the named manuscript, said so in each entry; MW 161 was missing from the coordinator's skeleton and added
  by the translator.
- **Not taken:** CTH 385–386, 387.2–5, 389 (other prayer fragments).
- **Left open (recorded in the projects):** borderline partial restorations (a stem half preserved) left as drafted in
  ≈ 25 lines; cruxes listed in each Proposals section (SH 151, 194; KP 85–86; AA 1:62, 1:80; AR 1:27, 1:80, 2:42; PP 1:1, the
  *wet / wēr* lines; MW 27, 115; MK *tarawiya-*, *neyari*; HP 1:126; PD 1:4, 1:11 …).
- `verify` still checks reserved words in `>` lines only; the reviewers scanned notes and intros by hand and by script.

## Cross-corpus splits left for the lead
- *ḫaliḫla-* "bow" `משתחווה` (HE, two lines) / ST 1:9 `כורע` (*aruwai-* has `השתחווה`): move HE to `כרע`?
- KU 277 *nanna-* `העביר?` – `העביר` is now *upp(a)-*'s in the prayers; `הרחיק` would align it with ST, AA, AM.
- UL 2:101 `חנינה` (reserved in the prayers) / PD *kariyašḫa-* `התחשבות`.
- IṢBAT `אחז` (ST 1:8) / AṢBAT `תפסתי` (MW 122, with *epp-* `תפס`).
- *kunnan-* and URUDU both `נחושת` (AA 1:34, 1:40, 1:52).
- {D}Ḫepat `חֶבַּת` (the myth row) against the transcription rule's `חֶפַּת`.
- *tapariyalli-* `מפקדים` shares the root פקד that the prayers reserve (the gate lets the form pass; `ראשים` would avoid it).
- The intros' grammatical phrase `משפט חתי` ("a Hittite sentence", in all 27 Hittite intros) matches the `שפט` reservation
  of the prayers by its letters: harmless in prose, left as is.
