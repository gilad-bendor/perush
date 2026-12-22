# Round 10, run 6 – the Bṛhadāraṇyaka Upaniṣad, whole: report

Session `session_01UnH1L2RvxgaJmWMPKzv719` (title `Round10/Run6: the Bṛhadāraṇyaka Upaniṣad`), branch `translation-round-10-run-6`.
2026-12-22, 18:18 – ≈ 22:00 UTC, outside the time ranges by the user's one-time waiver. Two agents at a time; one at a time between ≈ 19:35 and 20:45 UTC, as the
parent asked. No quota stop: every gate said `allowed`, no overage. All agents inherited the session's model.

## Done
**The plan row whole:** the Bṛhadāraṇyaka Upaniṣad in the Kāṇva recension, `הוודה-והאווסטה/22-בריהדארניקה-אופנישד/`: 6 adhyāyas, 46 brāhmaṇas, 434 sections, **2,707 clauses**, every
one drafted, annotated, independently reviewed and read again in the consistency pass. (The plan's 3,109 counted some 25 sections twice: GRETIL prints them in verse markup as well.)

| KEY | Clauses | Content | `>` lines the reviewer changed |
|---|---|---|---|
| BAU1.1-3 | 225 | the horse that is the world; Death as hunger; the contest by the high chant | 18 |
| BAU1.4-6 | 347 | the self alone splits into husband and wife; "I am brahman"; the seven foods | 17 |
| BAU2.1-3 | 173 | Bālāki and Ajātaśatru; the two forms of brahman, "not thus, not thus" | 3 |
| BAU2.4-6 | 201 | Yājñavalkya and Maitreyī; the honey; the first lineage | 8 |
| BAU3.1-6 | 198 | the debate for a thousand cows: Aśvala to Gārgī | 5 |
| BAU3.7-9 | 292 | the inner controller; the imperishable; Śākalya and the number of the gods | 29 |
| BAU4.1-2 | 168 | six one-footed teachings; the person in the eye | 11 |
| BAU4.3-4 | 277 | the light of man; dream, deep sleep, death, rebirth by deeds | 18 |
| BAU4.5-6 | 143 | Maitreyī again; the second lineage | 0 |
| BAU5 | 229 | the supplements: "full is that", *da da da*, the Gāyatrī, the dying man's prayer | 20 |
| BAU6.1-2 | 195 | the quarrel of the breaths; the five fires and the two roads of the dead | 20 |
| BAU6.3-5 | 259 | the mixture; the rite of begetting; the lineage by mothers' names | 7 |

Files: per key `annotated-`, `translation--intro-`, the built `translation-<KEY>.rtl.md`, `notes--<KEY>.md`, `review--<KEY>.md`; for the project `project.md`, `names--lineages.md`,
`translation--head.rtl.md`, `review--consistency.md`, the built `translation.rtl.md`; the print stub. For the corpus: `renderings.md` §5.10 and §11.54, `translator-brief--bau.md`,
`reviewer-brief--bau.md`, `corpus.md`, `parallels-index.md` (77 new rows and a key-findings paragraph), `vedic_tools.py` (twelve keys, `convert_bau`, `BAU_ADD`). Sources: GRETIL's TEI and
`gretil_bau.tsv` (committed). Shared files, one commit at the end: STATUS, the plan row, guidelines §5.2 (a block) and §6.7 (a line), history (story and changelog), sources-registry,
tools, the GRETIL and DCS READMEs, `.gitignore`, `fetch-recipes.tsv`, `MANIFEST.json` (the TITUS address only).

**Base text.** The line is GRETIL's clause (the root text bold inside Śaṅkara's commentary, CC BY-NC-SA); DCS's lemma and morphology stand under each word, aligned by script. Three things were found:
1. **The end of 4.4.22 is missing in both sources** (16 clauses: "what shall we do with offspring?", the third "not thus, not thus", "what he did and did not do do not burn him"). The translator found it against TITUS and
   Hume. It is restored in the base (4.4.22o–zd) from the lemmas of Śaṅkara's commentary in the same GRETIL file and from the same sentences in 3.5.1 and 4.2.4. A comparison with TITUS's Kāṇva text in the other direction showed no other gap.
2. At **4.3.1b** and **4.6.3b–c** GRETIL prints the other (Mādhyandina) recension's reading; the translation follows the Kāṇva, with a note.
3. Many copying slips, each corrected and noted at its line or listed in the key's notes.

## Verification
- `vedic_tools.py verify <every key but VD2> --strict` (315 keys): **0 problems**; 12 repeated-line differences, all justified (the 9 old ones, and 3.9.12e / 15e, 5.10.1e / i, 6.1.12b).
  **VD2 (Vīdēvdād 2) was not checked:** its local base comes from CAB, whose host refuses connections; this run did not touch it.
- `vedic_tools.py selftest`: 26 lines, 0 failures (with the ŚB base restored from TITUS).
- `tools/check_bible_quotes.py` over every `.md` of `הוודה-והאווסטה/` and its print stubs, and over the changed shared files: **0 problems**.
- **Reviews:** four independent reviewers changed about 160 `>` lines, the consistency reader 28, the coordinator about 55 (mostly the vocalized `אֶל` and the quotation marks of two refrains). By the git diff 235 of 2,707 lines differ from their first draft, 161 of them (6 %) in
  more than vowel signs and quotation marks. The commonest faults: small words (*eva*, *evam eva*, *etad*), an optative read as "is", where a quotation closes, words added without `( )`, notes and intros that said more than the lines.
- By script: the links of 4.6 and 6.5 against the Sanskrit; 5.15 = the Īśā's Hebrew; the 63 lines that 4.5 shares with 2.4 (letter for letter); every clause label cited in the notes exists.
- Five Rigveda hymns quoted in 6.3–6.4 and not translated here before (1.90, 1.164, 5.78, 10.85, 10.184): the wording differences our notes report were checked against DCS's Rigveda.
- The print layout: the project has no layout module; it prints by the folder's default rule. The HTML page of the stub was not looked at.

## Key findings
**What the text shows of the ancient mind.** The book grows out of the sacrifice and turns it inside out. It opens with the king's horse, whose body is the year, and ends with a man alone who makes a whole Soma sacrifice in a cup of porridge (6.3) and a marriage bed described as
an altar (6.4). Knowledge works like a rite: the sentence it closes with again and again is "he who knows thus". Its arguments are sounds: the heart, truth, thunder and the Gāyatrī are each taken apart into syllables, and each syllable is a verb.
- **The beginning is a feeling.** The first word is "I am", said to nobody; then fear, then "of what am I afraid?", then joylessness, then two (1.4.1–3). Hunger is Death, and Death is what there was before anything (1.2.1).
- **The self is described by what happens to it,** not by a definition: salt dissolved in water, a sleeper who is woken, lights going out one by one until only the man himself shines (2.4, 2.1, 4.3). The one formula is a refusal, "not thus, not thus", and it always stands beside a positive picture.
- **The debate is a contest with stakes:** a thousand cows with gold on their horns, a head that will burst. Gārgī alone asks twice, and it is she who tells the men that no one will defeat him (3.8.12). The winner's last question, from what root does a man grow again, is answered by silence (3.9.28).
- **Rebirth is still a secret, then a teaching:** spoken by two men who go aside for it (3.2.13), then said to a king (4.4.5: "as one does, as one behaves, so one becomes"); beside it stands an older map of roads, by flame or by smoke, to the sun or to the moon and back with the rain (6.2).
- **Death is told by daily things:** a loaded cart that creaks, a fruit that lets go, a village waiting for the king, a leech, an embroiderer, a snake's slough (4.3.35–4.4.7).
- **Unguarded passages:** the gods do not like men to know, since they would lose their cattle (1.4.10); a brahmin turned elephant for want of one detail (5.14.8); a rite for a learned daughter (6.4.17), which the commentator plays down; and an order to the husband to force his wife (6.4.7). The last is translated as it stands, and the note says plainly what it is.

**The Bible in the apparatus** (77 rows, all typological): 1.4.1–4 against Gen 2:18–24 and 5:2 [divergence: no maker sees the loneliness; the one alone feels it and splits himself]; 1.4.1 against Exod 3:14; 3.9.1–9 against Deut 6:4 (one god, reached by counting down);
3.7.23 against Ps 94:9; 3.9.28 against Job 14:7–10 [equivalent: the felled tree]; 4.4.5 against Jer 17:10 (no one repays); 4.3.6 against Isa 60:19; 2.4.12 against Qoh 9:5; 6.4.5 against Lev 15:16 (lost seed: strength, not impurity); 5.2 against Mic 6:8.

## Decisions taken (minor, by the coordinator)
- Twelve keys by brāhmaṇa, each with its own files; clause labels after `z` are `za`, `zb` ….
- *neti neti* `לא כך, לא כך`; *aham asmi* `אני יֶשְׁנִי` (never `אהיה`); *antaryāmin* `המרסן־מבפנים`; *akṣara* `הבלתי־כלה` / `הברה`; *setu* `סכר`; *peśaskārī* `רוקמת`; *dṛṣṭi* and *cakṣus* both `ראייה`, *mati* and *manas* both `מחשבה` (they never meet in one line). All in `renderings.md` §5.10, §11.54.
- Where the base prints the other recension, or a clear slip, the translation follows the Kāṇva text; at 3.9.15e *asu* `החיוּת` for the base's *satyam* rests on Śaṅkara and Hume (TITUS's Kāṇva text lacks that section); at 6.4.13c *upahanyāt* "touch" for *apahanyāt*.
- **Lines changed in finished texts:** KSU1 1.5.23a (*udgītha* `שירת־הרום`), MAU 6, MUU 3.2.12a, SVU 3.2b, TU1 1.7.4, TU2 2.8.13a.
- TITUS's recipes and manifest rows now name the main host, which answers; the mirror refuses. Eight pages were restored from it, identical to our copies.

## Questions for the user
None that blocks anything. Two choices the user may want to overrule:
1. *ātman* is `נפש` and *brahman* `נֹסַח`, as in the other Upaniṣads; in this book they carry its most famous sentences (`אני הנֹּסַח`, `הנפש הזאת היא 'לא כך, לא כך'`).
2. In the rite of 6.4 everything is translated literally, including the order to force the wife (6.4.7).

## Problems and skipped items
- **No quota stop.** A background `sources_sync.py fetch` of everything reached its one-hour limit and was not restarted; the sources this run needed were fetched one by one. CAB (the Avestan corpus) refuses connections.
- Slips by the agents: one reviewer once ran a read-only `git diff` / `git status`; one translator read Hume before drafting 3.1–3.6, and saw his 3.9.26–28 and 4.4.1–23 before those lines were written to the file. The reviewers compared these parts with the Sanskrit independently.
- Śaṅkara's commentary was read on the hard places, not throughout. The consistency reader checked the notes by search and through their cross-references, not by reading them whole.
- The coordinator's brief said that Hume leaves parts of 6.4 in Latin; his 1921 edition does not. Corrected.
- Known tool limits, left: `verify` asks for vowels in `שָׁאַל` when a line has *deva* (3.9.1a), and does not count a name's first occurrence behind a prefix (4.6.2c).

## Cross-corpus splits left for the lead
- *rasa* `מיץ` (BAU, RV, AB) / `טעם` (TU); *setu* `סכר` (BAU, RV) / `גשר` (KU2); *amūrta* `לא־מגובש` (BAU) / `חסר־צורה` (MUU, PRU); *kha* `פתח` (BAU 5, KU2) / `חלל` (PRU, MUU); *abhi-√man* `התנכל` (BAU) / `התעלל` (AB7 28.1a); *anuśāsana* `הלימוד` / `הוראה` (AB7).
- *purāṇa*: RV 4.18.1a still has `העתיקה`; everywhere else `קדמון`.
- `גוויה` (about 30 places in RV, KU, ISA, AIU, TU, SVU) / `גווייה` (BAU): spelling only; RV 1.32 is tied to the fifth-day dossier. 5.15.1e keeps the Īśā's spelling.
- *samidh* `זרד` / *samitpāṇi* `עצי־ההצתה` (KSU1); KSU4's causative "do not make me discuss" / BAU 2.1's simple verb (a real difference in the Sanskrit).
- For run 7 (the Young Avestan Yasna), words fixed here that have an Avestan cognate: *asu* `חיוּת` (Av. *ahu*), *setu* `סכר` (Av. *haētu*).
