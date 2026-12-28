# Round 15 – the brief of every run (written by the orchestrator, 2026-12-26)

Parent: `session_01UnH1L1dhc4NXBMG7aAiGo1`, branch `translation-round-15`. `<M>` = your run's number; your branch `translation-round-15-run-<M>`; your report `reports/round-15/run-<M>.md`.
All paths are relative to `שונות/תרגומי-טקסטים-קדומים/`. Part A holds for all, part B has your run.

# A. The common part

## A1. Before the first line
1. In the background, at once: `python3 -I tools/sources_sync.py fetch` (about an hour on a fresh machine); then the commands of its SKIP lines (`seal_base.py …`), and what your corpus needs of `egypt_tools.py allen-convert`,
   `incant_tools.py base`, `hymn_tools.py base all`, `vedic_tools.py convert`. Without them the verifiers show false failures. Meanwhile read.
2. Read whole: `translation-guidelines.md`, `STATUS.md`; your rows in `translation-program.md` ("Round 15"); your candidates in `curation-surveys/program-2026-11/region--<region>.md`; your corpus's `corpus.md`, `renderings.md`, briefs; the report and the briefs of the last run in it.
3. **Down on 2026-12-26:** ORACC, CAB, web.archive.org, zora, sabaweb, titus.fkidg1, and the ETCSL bulk zip (`llds.ling-phil.ox.ac.uk`). ETCSL's own site answers at times (`tools/etcslhtml2md.py`). eDiAna, zh.wikisource, HPM, archive.org, Perseus's and First1KGreek's GitHub, IGCyr, CHS and Kanripo's **raw** files (`raw.githubusercontent.com/kanripo/<ID>/<branch>/…`) answered.
   **Save your whole base first, before you read on:** a living edition can be withdrawn (eBL did it in Round 14). The orchestrator has its own copies of all the bases, made on 2026-12-26; ask for one only if the source is gone. Do not wait for a dead host; record what it cost.

## A2. The rules of a child session (`reports/child-prompt-template.md`, rules 1–4, in full), with these points
- **Never talk to the user.** Settle minor questions yourself and record them; the rest goes into the report ("Questions for the user"). Only a complete block: `BLOCKED: …` to the parent.
- **The schedule of guidelines §5.1 holds in full.** The waivers of 22 December ended on 25 December. Before every heavy step and on every wake-up: `get_session` (no id) → `external_metadata.rate_limit_info` →
  `../../claude/quota-related-instructions.ts check '<that JSON>'`. Work only on `GO`, with at most the smaller of its `agents` and your own share (**one**, until the parent writes otherwise). You and a sub-agent never produce at once: launch it, end your turn or run scripts, and go on when it reports.
  A weekly warning stops range A. Paid overage never.
- Ranges: A until Saturday 26 December 11:23 UTC; B from Sunday 27 December 22:00 UTC to Monday 28 December 07:00 UTC; the script prints the later ones.
- `WAIT` inside the range: push, `send_later`, end the turn. `WAIT` into another range: push, `RUN PAUSED – …` to the parent, no wake-up of your own.
- **Git:** only your branch; commit after every part, `branches.py push` before a turn ends and about hourly. Never `git add -A`, `docs/`, a force-push, a pull request, `git fetch --depth 1` (it cuts the history that `finish` needs). Sub-agents never run git.
- No `model` for sub-agents (inherited). No pirate sources, no purchases; copyrighted sources stay git-ignored, with a recipe and a manifest item (add only the new items).

## A3. The method (what paid in Rounds 13 and 14; put it into your briefs)
Briefs to copy from: `reports/round-14/run-*--translator-brief.md` (and `round-13/`), `…--reviewer-brief.md`, `…--last-reader-brief.md`. Yours go to `reports/round-15/run-<M>--…`.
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
   **New in this round (run 5):** all four translators saw some of the modern translation before their own lines, because a file or a command printed it beside the source. Look at the exact output of every command the translator is told to run, and keep rank 3 behind a command of its own.
11. A corpus text finished by others changes only by exact strings, after its verifier; list every such line.

## A4. At the end
- The verifiers of your corpus with `--strict`, the selftests, `tools/verify_all.sh` (85 checks, about 80 seconds; known failures, not ours: eBL changed Etana, Erra I, Maqlû and, on a machine with a fresh copy, `hymn` SK1.2; never re-base), `tools/check_bible_quotes.py` on every file you touched. New keys go into `verify_all.sh`. The print stub.
- The shared files once, in one commit: guidelines §5.2 (one block) and §6.7 (one row), `STATUS.md`, `history.md`, `sources-registry.md`, `tools.md`, the program row.
- The report: the sections of the template, a table of the readers (entries, changed, per reading), **"Lines nobody read after their last change"** by label, the splits for the lead as a table, the rows without a verse.
- `python3 -I tools/branches.py finish -m "Ancient-texts translations: Round 15 run <M> – <texts>" --trailer "<the attribution lines of your own session's system reminder>"`. A conflict in a shared file is two additions: keep both.
- Title `Round15/Run<M>/Done: …`; `RUN DONE – Round 15 run <M> – report: …, commit …` to the parent; stop.

# B. The runs

## Run 5 (HI6): healing and purification among the Hittites
- **Texts** (some 2,540 clauses by the survey; count again): the "Old Women": Maštigga against a family's quarrel (CTH 404.1.I–III), Paškuwatti (406), Alli (402), Tunnawiya of the river (409); Kizzuwatna: Papanikri (476), Ammiḫatna (471), Ammiḫatna, Tulbi and Mati (472), the birth ritual (477), Kuwanni (474.1);
  more sending-away: Zarpiya (757), Ambazzi against slander (429.1), Tapalazunauli (424.1), Uruwanda (411).
- **Place:** `טקסים-חתיים/`, projects 6 and on, `tools/hittite_tools.py` (new keys). Base: HPM `txhet_besrit` (`tools/hpm2md.py fetch BESRIT "CTH 406" <dir> "A. Mouton" FR`: Mouton's editions are in French, the others in German); 409 has no HPM edition: our composite from TLHdig, by the rules of guidelines §5.2 "Hittite".
- **What binds:** the corpus's `renderings.md` and `renderings--kingship-and-dead.md` K1–K5, its projects 1–5 (Ambazzi's other rituals are project 1), the purity words of the Temple Instructions. The three versions of Maštigga are one table before the first line: identical Hittite, identical Hebrew, and the differences are the finding.
- **Reserve before the first line** the vocabulary of Leviticus 12–16 and Numbers 5, 19 (the corpus's list is long: extend it, and test it on birth, blood and washing). Hurrian and Luwian ritual words (*zurki*, *uzi*, *keldi*) are transcribed and glossed, one form in every copy; Zarpiya's Luwian lines are given as readings with eDiAna's glosses.
- **Paškuwatti:** the literature calls it a ritual against impotence, or against a man's desire for men; the survey quotes "I took away womanhood and gave manhood". Read the tablet first. Line, heading and note say what the tablet says; one note names the two readings.
- Order: Maštigga first (the longest, and its tables serve the rest), then Kizzuwatna, then the short ones.

## Run 6 (HH1): the Homeric Hymns, the whole collection
- **Texts:** all 33 hymns, 2,342 lines by the survey: to Demeter (498), Apollo (552), Hermes (586), Aphrodite (293), and the 29 short ones (413); hymn 1 (Dionysus) as far as the open edition has it.
- **Place:** `הסיודוס/`, project 4 and on, with `hesiod_tools.py`; Hesiod's names, formulas and LXX rules bind (guidelines §6.7). Weigh at the start whether the folder's name still fits (`corpus.md`: "early Greek epic"); a rename touches the stubs, the verifiers and the links: do it once, by script, or leave it and say why.
- **Base:** Perseus `tlg0013.tlg001`–`tlg033` (`perseus-grc2`, Evelyn-White 1914, PD); the AGDT treebank for Demeter, GLAUx for the rest (`tools/perseus2md.py`). Where the manuscript of Demeter is torn, tell what it has from what the editors supply, and bracket it.
- **A poem of formulas:** epithets, "so he spoke", the opening and the closing (`I will remember you and another song`) are tables before the first line, checked against Hesiod's.
- **What binds beyond the corpus:** the Descents of Inana and Ištar for Demeter only in the notes, never in the Hebrew. Demeter: the rape is told in the text's own words (ἁρπάζω), with Zeus's consent; neither softened nor enlarged. Hermes is comic: the Hebrew must be allowed to laugh.

## Run 1 (HI7): the Neo-Hittite kings speak (Hieroglyphic Luwian)
- **Texts** (some 1,160 §§, 4,350 words by the plan): Karatepe 1 (Azatiwada; the two copies Hu and Ho), Çineköy; Karkamiš (Suhi, Katuwa, Yariri, Kamani …: A1–A31); by the survey also Tell Ahmar (Hamiyata) and the seven Assur letters: take them if they pass your measured rule.
- **Place:** a new corpus (you name the folder); a new tool, or new keys of `hittite_tools.py`: decide by the shape of the base.
- **Base:** eDiAna remake (`https://www.ediana-remake.gwi.uni-muenchen.de/corpus/hieroglyphic/<id>`, ids 1–286, the list at `/corpus`; Karatepe 1 Hu is 105). The data stand in the page's `__NUXT_DATA__` (lemma, string, logogram, gloss, morphology). Read the licence on the site before you commit anything; if it is unclear, git-ignore with a recipe.
- **The first Luwian of the folder:** a grammar mapping, a transcription table, a name table, before the first line. The Hittite corpora bind as the closest relatives (the kings' writings, the oaths), and the royal formulas of the Mesopotamian ones only by sense. Kings and places that the Bible names take its form (Karkamiš `כַּרְכְּמִישׁ`, Hamath `חֲמָת`, Assur `אַשּׁוּר`).
- The Phoenician of Karatepe has no open edition: do not quote it from memory. Where the literature reads a Luwian word by the Phoenician, the note says "after the Phoenician, by eDiAna's gloss".
- Logograms whose reading is unknown are translated by sense and marked. The curses at the end are one table.

## Run 2 (ZH7): the Chuci core
- **Texts** (1,320 lines by the plan): the Li Sao (376), the Nine Songs (266), the Tianwen (371), the two Summons of the Soul (307).
- **Place:** a new corpus (you name the folder), bound by `סין-של-תקופת-הברונזה/renderings.md` §1, §5–§7 (grammar mapping, transcription, reserved words); `zhou_tools.py` is the model tool.
- **Base:** Kanripo KR4a0001, branch `master`, files 001 (Li Sao), 002 (Nine Songs), 003 (Tianwen), 009–010 (the Summons); Wang Yi's commentary KR4a0002 (2nd century, rank 4); zh.wikisource as the second text: compare by script, list every difference.
- Every plant, star, river and spirit is a table with its source (Wang Yi, a dictionary on disk) before the first line; a transparent name is translated, an opaque one transcribed. Flowers are not given a botanical name that nobody can prove.
- **What the literature says and the text does not:** Qu Yuan's life and drowning, "shamans", who is man and who is woman in the Nine Songs. The apparatus names the readings, the line and the heading do not choose. The refrain particles (兮, 些, 只) need one decision.
- The Song of Songs' and the Psalms' vocabulary is reserved. The quarters of the Summons: `ארבע הרוחות`; the soul 魂 / 魄 one Hebrew each, never `שאול` for the dark city.

## Run 4 (GR1): Greek sacred law and the afterlife
- **Texts** (some 1,090 lines by the plan): the gold tablets (about 40, some 300 lines), the Cyrene cathartic law (158), the Law Code of Gortyn (12 columns, about 630 lines).
- **Place:** you decide: one new corpus, or the three where they belong; Hesiod's Greek rules (the LXX layer, the names) bind, and for Gortyn the law corpus's class terms and `אִם`.
- **Base:** the tablets: Diels (First1KGreek `tlg0579.tlg010`) and Tzifopoulos 2010 (CHS, online: read its licence); finds known only from © editions: translate only what an open source prints, name the rest. Cyrene: IGCyr `igcyr016700` (CC BY-NC). Gortyn: no open digital text: transcribe a public-domain edition from its page images, by columns and lines, and check it against a second one:
  archive.org `dieinschriftvon00baungoog` (Baunack 1885), `dasrechtvongort01philgoog` (Bücheler and Zitelmann 1885), `lawcodegortynai00cretgoog` (Merriam 1886); look for Comparetti 1893. The translation says that it awaits a check against Willetts.
- The tablets are the believers' own words: what is known of "Orphics" and "Bacchics" stands in the note as the literature's. Copies of one formula (the two springs; "I am a child of Earth and of starry Heaven") are a table.
- Gortyn's rape and seduction clauses, slaves, heiress: plain words, the law's own; the levirate comparison (`יבם`) only in the apparatus.

## Run 3 (ZH8): the Zhuangzi, the seven Inner Chapters
- Approved by the user on 2026-12-27. **Text:** chapters 1–7 whole, 13,681 characters, some 2,970 clauses by the plan; count again.
- **Place:** a new corpus of the Masters (you name the folder), bound by `סין-של-תקופת-הברונזה/renderings.md` §1, §5–§7 and by `שירי-הדרום-של-סין/renderings.md` (the Chuci, this round's run 2: merged). Its tool `chu_tools.py` is the nearest model; its 魂 `נפש`, 魄 `נשמה` and 靈 (the root פלא) are proposals for you: decide by this book.
- **No reading from memory:** the Chuci run had to mark some 26 lines whose modern readings it recalled and could not find on disk. Look for open sources before the drafting; what cannot be found is said to be the commentary's.
- **Base:** `sources/Kanripo/KR5c0051--Zhuangzi/` (on your branch): files 001–003 hold the seven chapters. Guo Xiang's notes stand in parentheses between the words: cut them out by script, keep them as rank 4. After its commentary each file may repeat lists or glosses (phonetic notes): take the text once. Kanripo KR5c0138 and zh.wikisource are second texts: compare by script, list the differences.
- **The unit** is the clause, grouped by scene: every parable, dialogue and argument has its heading, and every speech its speaker, checked at each line (the Chinese often leaves him out).
- **A thinker plays with words:** one Hebrew for each key word, fixed before the first line and argued from all its places (道, 德, 天, 氣, 心, 神, 知, 是 / 非, 物, 化, 無爲, 真人). `סין-…` has 德 `מַעֲלָה` and 天 `הַשָּׁמַיִם`: see whether they carry this book, and if not, say why. Where one word must split, the note says so.
- **It is read with everyone's words:** reserve the modern lexicon of "Taoism" (`זֶן`, `זרימה`, `אנרגיה`, `הרמוניה`, `מודעות`, `האני`), Ecclesiastes' (`הבל`, `רעות רוח`) and Job's. The humour must be heard, and an argument that breaks off on purpose stays broken.
- What belongs to the later chapters (the dead wife, the joy of the fishes) is not in this text: do not bring it into the notes as if it were.

## Run 7 (NO1, from Round 14): the Poetic Edda, the mythological poems
- Approved by the user on 2026-12-27. **Texts:** Völuspá, Hávamál, Vafþrúðnismál, Grímnismál, Skírnismál, Hárbarðsljóð, Hymiskviða, Lokasenna, Þrymskviða, Alvíssmál; and outside the Codex Regius Baldrs draumar (Vegtamskviða), Rígsþula, Hyndluljóð, Grottasöngr: 744 stanzas, some 2,530 long lines. Each poem is a key of its own.
- **Place:** a new corpus (you name the folder), its tool modelled on `hesiod_tools.py`; labels `<stanza>.<line>` as Bugge. The fifth-day dossier's HY (Hymiskviða 22–24, `מיתוסים-אוגריתיים/3-…`) is kept identical to yours by a verifier check: its lines bind you or are revised in both.
- **Base:** `sources/Bugge-1867--Saemundar-Edda/` (on your branch), Völuspá in `voluspa/` (nine pages: a normalized text, the Codex Regius and Hauksbók; the Codex Regius leads, Hauksbók's plusses are tagged). Its Danish notes are rank 4. Dictionaries: Cleasby–Vigfusson and Zoëga (public domain, www.germanic-lexicon-project.org): get them on disk before the first line, with a recipe. No open morphology: every form is parsed by hand, so the blind reviewer parses every line anew.
- **The first Old Norse of the folder:** grammar mapping, a transcription table for names, and a rule for speaking names (translate or transcribe) before the first line, by the precedent of Hesiod. Kennings stay as the poem has them, and the note solves them.
- **The date is part of the text** (guidelines §1, criterion 1, the exception): the introduction says that the poems are of about 900–1050 and the manuscript of about 1270. The compiler's prose links are translated and tagged as the later frame. Where scholars suspect a Christian echo, the note says so, and the Hebrew does not help it: reserve the vocabulary of creation, flood, resurrection and judgement, and of Isaiah's end of days.
- Names of the poems and the gods as Hebrew readers know them (Odin, Thor, Loki) unless a rule says otherwise; Tchernichovsky and Stav are © or older: only after drafting, for register.
- The comic poems must be allowed to laugh, and the insults of Lokasenna stay insults.

## Declined by the user on 2026-12-27: Round 14's run 6 (AK8, the omens).
