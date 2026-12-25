# Round 14 – the brief of every run (written by the orchestrator, 2026-12-25)

Parent: `session_01UnH1L4BiVsRtc27HgRhsgi`, branch `translation-round-14`. `<M>` = your run's number; your branch `translation-round-14-run-<M>`; your report `reports/round-14/run-<M>.md`.
All paths are relative to `שונות/תרגומי-טקסטים-קדומים/`. Part A holds for all, part B has your run.

# A. The common part

## A1. Before the first line
1. In the background, at once: `python3 -I tools/sources_sync.py fetch` (about an hour on a fresh machine); then the commands of its SKIP lines (`seal_base.py …`), and what your corpus needs of `egypt_tools.py allen-convert`,
   `incant_tools.py base`, `hymn_tools.py base all`, `vedic_tools.py convert`. Without them the verifiers show false failures. Meanwhile read.
2. Read whole: `translation-guidelines.md`, `STATUS.md`; your rows in `translation-program.md` ("Round 14"); your candidates in `curation-surveys/program-2026-11/region--<region>.md`; your corpus's `corpus.md`, `renderings.md`, briefs; the report and the briefs of the last run in it.
3. **Down on 2026-12-25:** ORACC, CAB, web.archive.org, zora, sabaweb, titus.fkidg1, and the ETCSL bulk zip (`llds.ling-phil.ox.ac.uk`). ETCSL's own site **answers** (`tools/etcslhtml2md.py`). Do not wait for a dead host; record what it cost.

## A2. The rules of a child session (`reports/child-prompt-template.md`, rules 1–4, in full), with these points
- **Never talk to the user.** Settle minor questions yourself and record them; the rest goes into the report ("Questions for the user"). Only a complete block: `BLOCKED: …` to the parent.
- **The schedule of guidelines §5.1 holds in full.** The waivers of 22 December ended on 25 December. Before every heavy step and on every wake-up: `get_session` (no id) → `external_metadata.rate_limit_info` →
  `../../claude/quota-related-instructions.ts check '<that JSON>'`. Work only on `GO`, with at most the smaller of its `agents` and your own share (**one**, until the parent writes otherwise). You and a sub-agent never produce at once: launch it, end your turn or run scripts, and go on when it reports.
  A weekly warning stops range A. Paid overage never.
- Ranges: A until Saturday 26 December 11:23 UTC; B from Sunday 27 December 22:00 UTC to Monday 28 December 07:00 UTC; the script prints the later ones.
- `WAIT` inside the range: push, `send_later`, end the turn. `WAIT` into another range: push, `RUN PAUSED – …` to the parent, no wake-up of your own.
- **Git:** only your branch; commit after every part, `branches.py push` before a turn ends and about hourly. Never `git add -A`, `docs/`, a force-push, a pull request, `git fetch --depth 1` (it cuts the history that `finish` needs). Sub-agents never run git.
- No `model` for sub-agents (inherited). No pirate sources, no purchases; copyrighted sources stay git-ignored, with a recipe and a manifest item (add only the new items).

## A3. The method (what paid in Round 13; put it into your briefs)
Briefs to copy from: `reports/round-13/run-*--translator-brief.md`, `…--reviewer-brief.md`, `…--last-reader-brief.md`. Yours go to `reports/round-14/run-<M>--…`.
1. **Measure damage by script before choosing**, per line and per stretch; state the rule, name what it leaves out and the near misses. Hold every gap mark against the edition's own translation: it may be a loss, a second reading, or a passage this copy never had.
2. **Survey the shared words first:** every line already translated elsewhere in the folder (`tools/sumerian_rel.py`, the corpus tool's `prec` / `rel` / `data`), every name and term in guidelines §6.7 and the corpus renderings. Formulas and lists are tables of fixed strings before the first line, and every copy is counted at the end.
3. **Test the gates** on the new genre's commonest words before the first line. A paraphrase "because the gate forbids" is a gate bug: fix it in the tool between parts.
4. **The translator** works from the source and the lemmas; the edition's modern translation lies in a **separate file**, opened only after its own line is saved. Where a line follows rank 3, its bullet says so. Draft plene and unvocalized. A fact in a note stands on the text, a source on disk, a dictionary; never on memory. Look at the first saved section yourself: brackets, spelling, bullets.
5. **The coordinator's guesses** ("look for …") stand in a file of their own; the reviewer opens it only after its blind reading is on disk. They never stand in the message or in the brief.
6. **The independent reviewer reads blind first:** a reading of every line, from the source alone, on disk before our Hebrew is opened. Then three separate readings (fidelity, consistency, the Hebrew and the apparatus), with the changed lines counted per reading. Each reviewer gets the slips of those before. A long text gets a fresh reviewer in the middle.
7. **After the reviews, one more reader begins with the Hebrew alone** and notes every stumble before opening anything else. Each misheard word it finds becomes a trap in the verifier, run over all the texts.
8. **Headings, introductions, notes and key findings say no more than the lines.** They need a reader too.
9. **The index:** count the rows without a verse, and the verses named in the notes against the index. A tag needs a real contact; ask of each [equivalent] whether our Hebrew made it.
10. A corpus text finished by others changes only by exact strings, after its verifier; list every such line.

## A4. At the end
- The verifiers of your corpus with `--strict`, the selftests, `tools/verify_all.sh` (82 checks; known failures, not ours: eBL changed Etana, Erra I, Maqlû and, on a machine with a fresh copy, `hymn` SK1.2; never re-base), `tools/check_bible_quotes.py` on every file you touched. New keys go into `verify_all.sh`. The print stub.
- The shared files once, in one commit: guidelines §5.2 (one block) and §6.7 (one row), `STATUS.md`, `history.md`, `sources-registry.md`, `tools.md`, the program row.
- The report: the sections of the template, a table of the readers (entries, changed, per reading), **"Lines nobody read after their last change"** by label, the splits for the lead as a table, the rows without a verse.
- `python3 -I tools/branches.py finish -m "Ancient-texts translations: Round 14 run <M> – <texts>" --trailer "<the attribution lines of your own session's system reminder>"`. A conflict in a shared file is two additions: keep both.
- Title `Round14/Run<M>/Done: …`; `RUN DONE – Round 14 run <M> – report: …, commit …` to the parent; stop.

# B. The runs

## Run 1 (EG7): papyrus Ebers, whole
- **Text:** every record of the papyrus in AED-TEI (53 records, some 2,340 lines, by the survey's count; count again, by script, and check the order and the Eb. numbers): remedies, incantations, the treatise on the heart and its vessels.
- **Place:** `חכמה-ובריאה-במצרים/`, project 33, with `egypt_tools.py` and the corpus's renderings. A new corpus only if you find a strong reason.
- **A text of formulas:** the headings (kt, phr.t n.t …), the measures, "boil, strain, drink for four days", the drug lists. Make the table first and let a script fill what is identical; the running texts (incantations, the heart, the tumours, "a man who suffers in …") are where the translator's time belongs.
- **Drugs and diseases:** one rule, fixed before the first line, for a plant or an illness that is identified, disputed or unknown (Round 12 run 6 has the model: a transparent name is translated, an opaque one transcribed, the same in every copy). **No modern diagnosis** in a line or a heading. Say in the introduction that these are historical remedies, not advice.
- The body is told as plainly as the papyrus tells it. Gate the Hebrew words that are loans from Egyptian, or that Leviticus 13–15 owns.
- **Divide it into keys** by the papyrus's own sections, each with its own files, so that a reviewer can work beside the next translator in range B.

## Run 3 (HI5): oaths and duties of the Hittites
- **Texts:** the Military Oaths, the First and the Second (CTH 427, 428); the royal instructions: the border governor (CTH 261), the bodyguard (262), the palace servants (265), the mayor of Ḫattuša (257), and others of the genre that pass your measured rule. Some 1,190 lines by the plan.
- **Place:** `חוקים-ובריתות/`, after project 9 (the Instructions for Temple Personnel, whose Hebrew binds the genre), with `tools/hittite_tools.py`.
- **Base:** look first for an edition in every section of HPM (its index page `hethport.net/HPM/index.php`; a quick search on 2026-12-25 found none of these CTH numbers); else our composites from TLHdig, by the rules of guidelines §5.2 "Hittite": the lead manuscript by a measured rule, every restoration noted, every copy's paragraphs counted.
- Miller 2013 and Oettinger 1976 are ©: do not use a copy that is not open. A text without an open modern translation needs the blind reading most.
- The curses are acted out: one table for act, words, and the men's answer. Reserve the vocabulary of the biblical oath and curse (Deuteronomy 27–28, Numbers 5) before the first line.

## Run 4 (SU7): Sumerian myths II
- **Texts:** Inana and Šu-kale-tuda (ETCSL 1.3.3), Nanna-Suen's Journey to Nibru (1.5.1), the Marriage of Martu (1.7.1), the Heron and the Turtle (5.9.2), the Home of the Fish (5.9.1); 1,087 lines by the plan. The survey's optional companions (Pabilsaĝ's Journey 1.7.8, Ninurta B 4.27.02) only if they pass your measured rule and the range has room.
- **Place:** `מיתוסים-שומריים/`, projects 4 and on, with `myth_tools.py`. The five texts are not on disk and the bulk zip is down: take them from ETCSL's site with `tools/etcslhtml2md.py` (all five pages answered on 2026-12-25; the page carries ETCSL's lemma in each word's tooltip). Check that the gates, which read the TEI's lemmas, read these too.
- **What binds:** Enki's Journey to Nibru (the school canon) for the other journey; Bird and Fish and the debates of the creation corpus for the birds, the fish and the reeds; Inana's hymns; the Dumuzid songs for the lure and the wooing.
- Šu-kale-tuda tells a rape and a goddess's vengeance: line and note say what the text says, neither softer nor larger. The Marriage of Martu mocks a foreign people: the note says whose voice it is.

## Run 5 (AK7): ritual and exorcism
- **Texts:** Bīt mēseri (eBL `Mag/4/1`: the Incantation Tablet, Ritual Tablet A, the Figurines; 727 lines), Marduk's Address to the Demons (eBL `L/3/3`, 253), the akītu ritual of Babylon, Nisannu 2–5 (SEAL nodes 38079, 37757, 39359, 37964; 443). See whether eBL has the main Ritual Tablet by now.
- **Place:** `כשפים-ולחשים/`, projects 3–5, beside Maqlû, whose Hebrew binds; `incant_tools.py` (on `hymn_tools.py`) reads both SEAL and eBL shapes: extend it rather than write a new tool.
- **What binds:** Maqlû and the pre-canonical incantations (the formulas, the demons' names), the hymns and prayers of `הימנונות-ותפילות-אכדיים/` (Marduk, Bēl, Asalluḫi), Enūma eliš (it is recited on day 4) and Adapa for the sages.
- The Sumerian lines of the bilinguals by guidelines §5.2 "Bilinguals" and the notation `{שומרית: …}`.
- **The famous details are where the literature speaks louder than the tablet:** the seven sages, the slapped king and his tears, the ram. Read the transliteration first. The akītu tablets are late copies: say so in the introduction. Reserve Leviticus 16's words before the first line.

## Waiting (not to be started): run 2 (NO1, the Edda), run 6 (AK8, the omens): the user's approval.
