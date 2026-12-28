# Round 16 – the brief of every run (written by the orchestrator, 2026-12-28)

Parent: `session_01UnH1L4kjrVCzb3uKQdXQoC`, branch `translation-round-16`. `<M>` = your run's number; your branch `translation-round-16-run-<M>`; your report `reports/round-16/run-<M>.md`.
All paths are relative to `שונות/תרגומי-טקסטים-קדומים/`. Part A holds for all, part B has your run.

# A. The common part

## A1. Before the first line
1. In the background, at once: `python3 -I tools/sources_sync.py fetch` (about an hour on a fresh machine); then the commands of its SKIP lines (`seal_base.py …`), and what your corpus needs of `egypt_tools.py allen-convert`,
   `incant_tools.py base`, `hymn_tools.py base all`, `vedic_tools.py convert`. Without them the verifiers show false failures. Meanwhile read.
2. Read whole: `translation-guidelines.md`, `STATUS.md`; your rows in `translation-program.md` ("Round 16"); your candidates in `curation-surveys/program-2026-11/region--<region>.md`; your corpus's `corpus.md`, `renderings.md`, briefs; the report and the briefs of the last run in it.
3. **Down on 2026-12-28:** ORACC, CAB, web.archive.org, zora, sabaweb, titus.fkidg1, hal.science, ETCSL and its bulk zip. TITUS's main host, CDLI, zh.wikisource, HPM, Zenodo, archive.org, CAL and Kanripo's **raw** files (`raw.githubusercontent.com/kanripo/<ID>/<branch>/…`) answered.
   **Save your whole base first, before you read on:** a living edition can be withdrawn (eBL did it in Round 14). The orchestrator saved on 2026-12-28 the TITUS Old Persian pages, the OCR of Tolman, King–Thompson, Weissbach and Cooke, and the Chinese files; ask only if a source is gone. A site that refuses a script (403, a bot page) is not worked around: no changed user agent, no other door; record it, and use another open source. Do not wait for a dead host; record what it cost.

## A2. The rules of a child session (`reports/child-prompt-template.md`, rules 1–4, in full), with these points
- **Never talk to the user.** Settle minor questions yourself and record them; the rest goes into the report ("Questions for the user"). Only a complete block: `BLOCKED: …` to the parent.
- **The schedule of guidelines §5.1 holds in full.** The waivers of 22 December ended on 25 December. Before every heavy step and on every wake-up: `get_session` (no id) → `external_metadata.rate_limit_info` →
  `../../claude/quota-related-instructions.ts check '<that JSON>'`. Work only on `GO`, with at most the smaller of its `agents` and your own share (**one**, until the parent writes otherwise). You and a sub-agent never produce at once: launch it, end your turn or run scripts, and go on when it reports.
  A weekly warning stops range A. Paid overage never.
- Ranges: B until Monday 28 December 07:00 UTC, under a weekly warning since its first minute: a stop may come at any time, so save every section at once and **push after every part**. Then A from Friday 1 January 13:29 UTC (one agent over the whole tree); the script prints the later ones.
- `WAIT` inside the range: push, `send_later`, end the turn. `WAIT` into another range: push, `RUN PAUSED – …` to the parent, no wake-up of your own.
- **Git:** only your branch; commit after every part, `branches.py push` before a turn ends and about hourly. Never `git add -A`, `docs/`, a force-push, a pull request, `git fetch --depth 1` (it cuts the history that `finish` needs). Sub-agents never run git.
- No `model` for sub-agents (inherited). No pirate sources, no purchases; copyrighted sources stay git-ignored, with a recipe and a manifest item (add only the new items).

## A3. The method (what paid in Rounds 13 and 14; put it into your briefs)
Briefs to copy from: `reports/round-15/run-*--translator-brief.md` (and `round-14/`), `…--reviewer-brief.md`, `…--last-reader-brief.md`. Yours go to `reports/round-16/run-<M>--…`.
1. **Measure damage by script before choosing**, per line and per stretch; state the rule, name what it leaves out and the near misses. Hold every gap mark against the edition's own translation: it may be a loss, a second reading, or a passage this copy never had.
2. **Survey the shared words first:** every line already translated elsewhere in the folder (`tools/sumerian_rel.py`, the corpus tool's `prec` / `rel` / `data`), every name and term in guidelines §6.7 and the corpus renderings. Formulas and lists are tables of fixed strings before the first line, and every copy is counted at the end.
3. **Test the gates** on the new genre's commonest words before the first line. A paraphrase "because the gate forbids" is a gate bug: fix it in the tool between parts.
4. **The translator** works from the source and the lemmas; the edition's modern translation lies in a **separate file**, opened only after its own line is saved. Where a line follows rank 3, its bullet says so. Draft plene and unvocalized. A fact in a note stands on the text, a source on disk, a dictionary; never on memory. Look at the first saved section yourself: brackets, spelling, bullets.
5. **The coordinator's guesses** ("look for …") stand in a file of their own; the reviewer opens it only after its blind reading is on disk. They never stand in the message or in the brief.
6. **The independent reviewer reads blind first:** a reading of every line, from the source alone, on disk before our Hebrew is opened. Then three separate readings (fidelity, consistency, the Hebrew and the apparatus), with the changed lines counted per reading. Each reviewer gets the slips of those before. A long text gets a fresh reviewer in the middle.
7. **After the reviews, one more reader begins with the Hebrew alone** and notes every stumble before opening anything else. Each misheard word it finds becomes a trap in the verifier, run over all the texts.
8. **Headings, introductions, notes and key findings say no more than the lines.** They need a reader too.
9. **The index:** count the rows without a verse, and the verses named in the notes against the index. A tag needs a real contact; ask of each [equivalent] whether our Hebrew made it.
10. **New in Round 14:** (a) test every data file made for a blind reviewer by script for a single Hebrew letter; (b) name to the reviewer the files that it may not open: a `project.md` printed too early broke two readings, so the cruxes and proposals of a text not yet reviewed stand in a file of their own;
   (c) turn a misheard word into a trap at once and run it over the whole corpus, the older texts too; (d) rank 3 that comes late is worth a pass of its own over every line; (e) a coordinator's ruling is a draft: let the translator and the reviewer argue against it; (f) a scene with several actors: write who is the subject of every verb before the lines.
   **From Round 15, run 5:** all four translators saw some of the modern translation before their own lines, because a file or a command printed it beside the source. Look at the exact output of every command the translator is told to run, and keep rank 3 behind a command of its own.
11. **From Round 15:** (a) a reading recalled from memory gets a source on disk or goes back; (b) compare the base with a second edition graph by graph or word by word before the first line: a "clean" digital text may print modern emendations silently; (c) put rank 3 behind a command that refuses it until the line is saved;
   (d) write the project's head and key findings before the last reader comes, and give them to him; (e) a check that cannot fire looks like one that passes: give each formula and trap one line that must fail; (f) in a text with several persons, write who does what before the lines, and leave a gap a gap.
12. A corpus text finished by others changes only by exact strings, after its verifier; list every such line.

## A4. At the end
- The verifiers of your corpus with `--strict`, the selftests, `tools/verify_all.sh` (95 checks, about 90 seconds; known failures, not ours: eBL changed Etana, Erra I, Maqlû and, on a machine with a fresh copy, `hymn` SK1.2; never re-base), `tools/check_bible_quotes.py` on every file you touched. New keys go into `verify_all.sh`. The print stub.
- The shared files once, in one commit: guidelines §5.2 (one block) and §6.7 (one row), `STATUS.md`, `history.md`, `sources-registry.md`, `tools.md`, the program row.
- The report: the sections of the template, a table of the readers (entries, changed, per reading), **"Lines nobody read after their last change"** by label, the splits for the lead as a table, the rows without a verse.
- `python3 -I tools/branches.py finish -m "Ancient-texts translations: Round 16 run <M> – <texts>" --trailer "<the attribution lines of your own session's system reminder>"`. A conflict in a shared file is two additions: keep both.
- Title `Round16/Run<M>/Done: …`; `RUN DONE – Round 16 run <M> – report: …, commit …` to the parent; stop.

# B. The runs

## Run 4 (HI8): the Hittite kings speak (II)
- **Texts** (some 1,530 lines by the plan; count again): Muršili II's dossier: the case against the Tawananna (CTH 70) and the ritual after his speech failed in a storm (CTH 486); his Ten-Year Annals (CTH 61.I); the Deeds of Šuppiluliuma (CTH 40), only the connected tablets that pass your measured rule. The Comprehensive Annals (61.II) are not in this run.
- **Place:** `כתבי-המלכים-החתיים/`, projects 5 and on; `tools/hittite_tools.py`, new keys in `KINGS_KEYS`. Its `renderings.md` G0–G5 and `translator-brief--kings.md` were written to be reused, and bind you; so do the prayers (Muršili's own plague prayers and the prayers about the Tawananna).
- **Base:** composites of ours from TLHdig (the Zenodo zip of the fetch; extract the CTH folders, commit them, CC BY), by the rules of guidelines §5.2 "Hittite". HPM's `txhet_hist` index lists none of these on 2026-12-28 (only CTH 63, 72, 81–86, 90, 101); look for 486 among HPM's rituals, and look once more before you compose.
- **Order:** the Annals (the formulas of war), then 70 and 486 with the prayers beside them, then the Deeds. War formulas are a table before the first line, held against the Apology's and Ḫattušili I's.
- **What the literature says and the tablet may not:** the names "Tutankhamun" / "Akhenaten" for the dead pharaoh, "Ankhesenamun" for his widow, "a meteorite" for the *kalmišana-*, "a stroke" for the king's speech: line and heading say what the tablet says, one note names the readings.

## Run 5 (ZH9): the Daodejing, and the Liji's Tan gong
- **Texts:** the Daodejing, 81 chapters (1,179 lines by the plan); the Tan gong I–II (2,242). Two projects, two keys sets.
- **Place:** `חכמי-סין-העתיקה/`, projects 2 and 3; `masters_tools.py`. The corpus's renderings (the Zhuangzi) and the Western Zhou's §1, §5–§7 bind.
- **Base:** Kanripo `KR5c0057` (Daodejing, TLS, 001–081), `KR1d0052` files 003 and 004 (檀弓上, 下), branch `master`. **The TLS Daodejing is an emended text:** chapter 1 already prints 非恒道 where the received text has 常, without a note in the line. Compare it graph by graph with the received editions (Wang Bi's text, `KR5c0073`; Heshang Gong's; zh.wikisource) before the first line, decide which text you translate, and record it; the usual rule of the corpus (`RESTORE`) restores the transmitted reading. Readings of Mawangdui and Guodian only from an open source on disk.
  For the Tan gong: Zheng Xuan's commentary (rank 4; `KR1d0054` is a print of the Liji with it, 纂圖互註禮記, or the 禮記註疏: look which is complete). Legge 1885 is in the public domain (rank 3, behind a command).
- **The Daodejing is read with everyone's words** and has many Hebrew translations: reserve the modern lexicon as the Zhuangzi does. One Hebrew for each key word, argued from all its places, the Zhuangzi's first (道 `הדרך`, 德 `מעלה`, 無為 `בלי עשייה`, 天下 `כל שתחת השמים`); new ones (玄, 樸, 谷, 母, 嬰兒, 柔弱) are a table. It rhymes and is terse: the Hebrew stays terse, and where the syntax is open the line keeps it open.
- **The Tan gong** is anecdotes of the dead and the mourners: who speaks and who is dead is written down before the lines; ranks of mourning dress and kin are a table. 仁 / 義 / 禮 as the corpus has them; `君子` weigh again, as the Western Zhou renderings ask. Reserve the Hebrew words of Jewish mourning (`שבעה`, `שלושים`, `קריעה`, `קדיש`, `אבלות` as a legal term) and say in a note where the customs meet.
- Two agents may work side by side only if the parent writes so; the two texts are independent tracks.

## Run 3 (OP1): the Old Persian royal inscriptions
- **Texts** (some 1,000 lines by the plan): Behistun whole (DB I–V and the small captions, 414 lines and more); Darius: DNa, DNb, DPd, DPe, DSe, DSf, DZc …; Xerxes: XPa, XPf, XPh (the daivas), XPl …; the later kings by your measured rule: a formula copied without anything new is listed, not translated.
- **Place:** a new corpus (you name the folder); a tool as a thin layer over an existing one (`luwian_tools.py` over `hesiod_tools.py` is the model).
- **The base, settle this first.** The plan asks for "Kent 1953 checked by a person"; nobody has done it, and archive.org's copies of Kent and of Schmitt 1991 are lending-only or uploads without a right: do not use them. What stands open:
  - TITUS, `https://titus.uni-frankfurt.de/texte/etcs/iran/airan/apers/apers001.htm` … (pages 008–012 are DB I–V): sign transliteration, normalization, cuneiform. **Its copyright forbids republishing: local only, git-ignored, with a recipe**, as the Avesta pages.
  - Public domain, archive.org: Tolman 1908, *Ancient Persian Lexicon and Texts* (`cu31924026893150`), King and Thompson 1907 (`sculpturesinscri00brituoft`; the Elamite and Babylonian versions too), Weissbach 1911 (`diekeilinschrift00weis`). Inscriptions found later (XPh was found in 1935, much of Susa) are in none of them.
  A base that can be committed is best made from the public-domain editions, corrected line by line where the modern reading differs, with the difference named; TITUS is the control, compared by script word by word. Where a text stands only in TITUS (XPh), say so, keep its transliteration out of the committed files beyond short quotations, and let the Hebrew stand on it. Decide, and write the decision with its reasons into `project.md`. If you find that this cannot be done honestly, tell the parent.
- **The first Old Persian of the folder:** grammar mapping, a transcription table, a name table (the kings and lands that the Bible names in its form: `דָּרְיָוֶשׁ`, `כּוֹרֶשׁ`, `אֲחַשְׁוֵרוֹשׁ`, `פָּרַס`, `מָדַי`, `עֵילָם`), before the first line. The Avestan corpus binds as the cousin language (*aša* / *arta*, *druj* / *drauga* `שֶׁקֶר`, *daēuua* / *daiva*, *dāta* `דָּת`), the Elephantine corpus for the Persian kings' names.
- **A text of refrains** ("Says Darius the king", "by the favour of Ahuramazda", the nineteen battles, "he lied; thus he said"): a table of fixed strings, every copy counted. Restored words of the rock are bracketed; who restored them is said.
- "Zoroastrian", "the magus' religious reform", "propaganda" stay out of lines, headings and introductions; a note may name them as the literature's.

## Run 6 (LE3): words in stone II, Phoenician and Old Aramaic
- **Texts** (some 380 lines by the plan): Phoenician: Byblos (Aḥiram, Yeḥimilk, Yeḥawmilk …), Sidon (Tabnit, Eshmunazar), Kilamuwa; Old Aramaic: Zakkur, Hadad and Panamuwa of Samʾal, Bar-Rakib, Nerab, Taymāʾ. **Not here:** Tell Fekheriye and Sefire (Round 27), Karatepe's Phoenician side (no open edition).
- **Place:** `מילים-באבן/`, projects 5 and on; `stone_tools.py`, mode `translation` (Phoenician and Aramaic are translated, guidelines §6.7).
- **Base:** Cooke 1903 and Lidzbarski 1898, public domain, from their page images (Hebrew type: no OCR); finds after 1903 (Aḥiram 1923, Zakkur 1908, Yeḥimilk 1930, Kilamuwa 1902–1911) need an open edition of their own: look for the first publications (Pognon 1907; Dussaud 1924 is public domain by age, check), Wikipedia (CC BY-SA). DEAPS and KAI only to consult. What has no open base is recorded and left out.
- Measure damage by line before choosing (Hadad, Panamuwa and Zakkur are broken): a short or broken stone is not a candidate for itself, only as a part of the whole.
- **A cousin language next to Hebrew:** the cognate where the meaning matches; the imperial Aramaic corpus (`ארמית-מיב/`) binds the Aramaic, the Punic tariffs the Phoenician. Reserve `רפאים`, `נפש`, `צלם`, `נביא` / `חוזה` for their own words (*rpʾm*, *nbš*, *ṣlm*, *ḥzyn*). Names of gods as names (Baʿalšamayin, El, Rākibʾēl).
- The curses on whoever opens the grave are one table, and the differences between the kings are the finding.

## Run 1 (GR2): the Linear B religious tablets
- **Texts:** 60–100 tablets by the plan: Pylos Tn 316, Un 2, Un 718, Fr, Es, Ep 704; Knossos Fp, Gg, Fs … A tablet of a name and a sign is not a text: state a measured rule and let the corpus be small and whole.
- **Place:** a new corpus (Mycenaean Greek), bound by Hesiod's names and Greek rules (Poseidon, Zeus, Hera, Dionysus, the Erinys).
- **Base and its limits.** DAMOS (Oslo; CC BY-NC-SA 4.0). On 2026-12-28 some of its pages answered 403, "not allowed", to a script, and others answered; the item address `/ajaxitem/<n>/` was seen working in November. **Do not walk through its item numbers** (an earlier session's permission check refused exactly that) **and do not disguise the client.** Ask only for tablets you can name from a published list, one at a time, slowly; if it refuses, stop and look for another open source (the first publications are © or, for Evans's *Scripta Minoa*, partly open). If the texts cannot be had, write what is missing and send `BLOCKED:`; the run then waits.
- The syllabary is ambiguous: transliteration, then the Greek word behind it with its doubt, then the Hebrew. Logograms and quantities are translated as such. "Human sacrifice" (Tn 316, *po-re-na*) is a reading of the literature: line and heading say what the tablet says.

## Run 2 (AK9): the Amarna letters of the great kings (EA 1–44)
Approved by the user on 2026-12-28, this part only (EA 1–44). Its brief is written before its launch in range A.
