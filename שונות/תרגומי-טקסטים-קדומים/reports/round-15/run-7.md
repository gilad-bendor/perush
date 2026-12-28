# Round 15, run 7 – the Poetic Edda, the mythological poems whole (report)

Session `Round15/Run7`, branch `translation-round-15-run-7`, 2026-12-27 23:07 to 2026-12-28 ≈ 01:24 UTC (range B). One agent at a time, two from 00:17 on (the parent's message). No quota stop.

## Done
Plan row NO1 (Round 14's run 2, approved by the user on 2026-12-27): the new corpus `האדה-השירית/`, the folder's first Old Norse. **14 poems, 748 stanzas, 5,044 printed half-lines, 3,044 entries, a first draft. Each entry was reviewed by a reader who first read the Norse blind, then read once more as Hebrew alone.**

| Project | KEYs | Entries |
|---|---|---|
| `1-חזון-הרואה/` | VS Vǫluspá | 268 |
| `2-דברי-הרם/` | HV Hávamál | 690 |
| `3-חידות-העולם/` | VM Vafþrúðnismál, GM Grímnismál, AL Alvíssmál | 224 + 270 + 140 |
| `4-מסעות-תור/` | HM Hymiskviða, TK Þrymskviða, HB Hárbarðsljóð | 152 + 129 + 147 |
| `5-גידופי-לוקי-ומסע-סקירניר/` | LS Lokasenna, SK Skírnismál | 293 + 178 |
| `6-שירים-מחוץ-לקודקס/` | BD Baldrs draumar, RT Rígsþula, HL Hyndluljóð, GS Grottasǫngr | 57 + 192 + 199 + 105 |

- **Unit:** the long line, two half-lines with ` / ` between them (a full line of ljóðaháttr alone), labelled `<stanza>.<first half-line>` as Bugge counts them. 90 entries are the compilers' prose, tagged `{מסגרת}`.
- **Base:** Bugge 1867. Völuspá follows his normalized text and numbers, with the Codex Regius's words where they can stand (12 places); lines of Hauksbók alone are tagged.
- **Word analysis:** Menota's for Völuspá (CC BY-SA; the survey had found no open morphology); every other word was parsed by the translators.
- **Sources got:** Cleasby–Vigfusson 1874 (dictionary), Finnur Jónsson 1932 (commentary), Bellows 1923 (old English, opened only after our own lines; no Grottasǫngr), Menota's Vǫluspá.
- **The fifth-day dossier:** Hymiskviða 22–24 was revised with the whole (six of its 22 half-lines) and is kept identical by `verify HM`.
- **Files:** `edda_tools.py`, `build_parallels_index.py`, `lemmas.tsv`, `renderings.md`, `corpus.md`, `parallels-index.md` (36 rows), six print stubs, the shared files.

## Readers
| Reader | Read | `>` lines changed | fidelity / consistency / Hebrew |
|---|---|---|---|
| R1: HM, TK, BD, VS | 606, blind first | 38, 42, 22, 18 | 35 / 9 / 76 |
| R2: HV | 690, blind first | 100 | 32 / 11 / 57 |
| R3: VM, GM, AL | 634, blind first | 30, 33, 41 | 24 / 3 / 77 |
| R4: LS, HB, SK | 618, blind first | 49, 30, 22 | 39 / 4 / 58 |
| R5: GS, RT, HL | 496, blind first | 21, 23, 34 | 25 / 8 / 47 |
| **The five** | 3,044 | **503 (17 %)** | |
| Last reader A, the Hebrew alone: VS, HV, VM, GM, AL | 1,592 | 68 | |
| Last reader B, the Hebrew alone: the other nine | 1,452 | 36 | |
| Closing reader: the 105 lines that A, B and the coordinator changed; all footnotes, introductions, key findings | 105 | 0 | 10 footnotes cut, 14 corrected; 19 sentences of the introductions; the key findings rewritten |

R5's numbers per pass add up to two more than its changed lines: two lines changed in two passes.
Their files: `review-<KEY>.md` in the projects, `review-last-reading--A.md`, `--B.md`, `review-closing.md`.

## Verification
- `edda_tools.py verify --strict`, all 14 keys: 0 problems; four repeated half-lines differ on purpose (goat and stag GM 25 / 26, a question and its denial SK 17 / 18, two in AL by gender or negation). `selftest`: 0 failures. `check_bible_quotes.py` on the corpus and the dossier: 0.
- `tools/verify_all.sh` (with the new `edda`, `edda-self`): four fail, all known before this run (`hymn`, Etana, Maqlû, Erra I: eBL changed its editions; not re-based).
- The index: 36 rows, none without a verse.
- **Not checked:** the פירוק word by word: the reviewers parsed every line anew, but mended the printed parses only where they met an error. Finnur Jónsson was read beside the lines and at the cruxes, not whole. No modern edition or translation was on disk (Neckel–Kuhn, Dronke, Larrington are ©). The Hebrew versions (Tchernichovsky, Stav) were not consulted. The HTML and PDF pages were not looked at; no layout modules were made.

## Key findings
With the lines: `האדה-השירית/parallels-index.md`.
No contact between the Norse world and ancient Israel is known. But the main manuscript was written in Christian Iceland about 1270, and some scholars hear Christian echoes in a few lines (VS 65, HV 138). A row below claims a shared motif, not a source.

**What the poems show of the ancient mind**
- **The gods will die, and know it.** The seeress tells Odin of the end (VS 28, 44–57), and he asks about it himself, his own death included (VM 44–53). After it a green earth rises, fields grow unsown, and Baldr comes back (VS 59–62).
- **The world is a body.** Earth from Ymir's flesh, sea from his blood, hills from his bones (VM 21, GM 40), clouds from his brain (GM 41). Hel, giants and men live under the roots of a tree, and the tree suffers (GM 31, 35).
- **A name is what lasts.** Cattle die, kinsmen die, you die the same; a good name does not, nor the judgement on each dead man (HV 76–77).
- **Wisdom is practical and dry:** watch the doors, drink in measure, do not outstay the welcome, be moderately wise and never too wise (HV 1, 12, 19, 35, 54–56).
- **Knowledge has a price:** Odin's eye is a pledge in Mimir's well (VS 28); he hangs nine nights on the tree, "myself to myself", before he takes up the runes (HV 138–139); a head is the stake in a contest of wisdom (VM 19).
- **The gods can be laughed at:** Thor in a bride's veil (TK), Thor shouting over a water that he does not get across (HB), and one god after another mocked by Loki (LS).
- **The low are seen, and not kindly:** Rígsþula describes the thrall's hands and back as closely as the earl's hair and eyes, and gives the thrall's children names like insults (RT 8, 12–13, 34); but two enslaved women foretell a king's ruin, and grind until the stone breaks (GS 16–23).

**Where the Bible stands beside them**
- Before the world: a gap and no grass (VS 3) and Gen 1:2; the gods in council name night, morning and midday (VS 6) and Gen 1:5; breath given to man and woman by a god (VS 18) and Gen 2:7; earth out of the sea, but after the end (VS 59) and Gen 1:9; two who are saved, and mankind from them (VM 45) and Gen 7:23.
- Hávamál and Proverbs think alike on the tongue (HV 73, Prov 18:21), drink (HV 12, Prov 20:1), the long visit (HV 35, Prov 25:17) and the fool who is silent (HV 27, Prov 17:28). They part over the enemy (HV 127, Prov 25:21) and over false smiles, which Hávamál advises and Proverbs exposes (HV 46, Prov 26:24). For Qohelet neither the wise nor the fool is remembered (2:16); in Hávamál a good name does not die (HV 76).
- Thor hooks the sea-serpent and hauls it to the gunwale, but it sinks back (HM 22–24); Job 40:25 asks in mockery whether a man could do it. A dead seeress rises against her will (BD 4), and Samuel complains that he was disturbed (1 Sam 28:15).

## Decisions taken (minor; `האדה-השירית/renderings.md`)
- *Ragna rǫk* is `גורל השליטים`; the familiar `רגנרוק` stands once, in a footnote.
- Gods by the names Hebrew readers know, always vocalized where the bare form is a word: `תּוֹר`, `בַּלְדֶר`. The kinds: `אֵסִים`, `ואנים`, `אֶלְפִים` (elves), `גמד`, `ענק`, `מפלץ` (þurs).
- Names are transcribed, but the people of Rígsþula, whose names are the poem's joke, and Odin's "father" epithets are translated.
- *Argr*, the gravest insult, is `נקבה` said of a male god.
- Quotation marks follow the base, unlike the Greek corpus: the dialogues need them.
- The poem's sexual insults and the threats to Gerðr stand as the text has them.

## Questions for the user
None.

## Problems and skipped items
- heimskringla.no now asks for proof that the visitor is no script: not used. The GitHub copies of the dictionaries were not opened (outside the session's repositories).
- R1 and R3 folded parts of their three passes together; a separate reading of the Hebrew followed for all their poems. R5 had read the commentary before its blind parse, and compared Bellows for only a part of HL.
- `proposals-<KEY>.md` hold the translators' first words; the reviews bind over them (said in `renderings.md` §11).
- CAB, TITUS's mirror, ORACC and ETCSL's zip were down; it cost this run nothing.
- **Still doubtful, marked or noted at the line:** VS 2.5, 21.3, 27.5, 31.1, 47.7, 56.11; HV 2.4, 10.6, 33, 39.3, 70.4–6, 83.3, 88.6, 99.3, 107, 127.5, 137.10–12, 139.1, 143; VM 35.6, 43.8, 49.1; GM 21, 33.1, 42, 45, 50; AL 4.6, 11.4 and four starred names; HM 1.7, 18.1, 24.1, 27.9, 39.5–7; TK 9.7, 20.5; BD 9.1, 12.5–7, 14.3; LS 3.4, 16, 19, 33.3, 36.6, 48.4, 49.4, 56.6; HB 13.3, 31.1, 48.1, 51.1, 58.3, 60.1; SK 1.6, 8, 26.1, 29.1, 31, 42.6; RT 7.5, 16.7, 32.5; GS 2.3, 3.1, 5.1, 16.7, 17.3, 18.1, 20.7, 22.3, 24.3; HL 9.1, 19.7, 35.5, 41.1, 42.7, 46.5.

## Lines nobody read after their last change
None of the `>` lines. The closing reader's own changes to prose (some 40 sentences and footnotes, the key findings) were read only by me, and only the key findings in full.

## Cross-corpus splits left for the lead
| Word | In the Edda | Elsewhere | Suggested |
|---|---|---|---|
| fate: *ørlǫg*, *rǫk* | `גורל` | Gk. μοῖρα `חלק`, the Moirai `המוירות`; Sum. *nam tar* `גורל` | keep |
| *ǫrn*, *ari* the eagle | `עיט` | `נשר` (Akk. *erû*, Ug. *nšr*) | keep `נשר` for its cognate; `עיט` here |
| *ormr* / *naðr* / *dreki* | `נחש` / `צפע` / `דרקון` | Gk. ὄφις `נחש`, δράκων `דרקון` | agree |
| *harpa* | `נבל` | Eg. bn.t `נֵבֶל`; Gk. λύρα `לִירָה` | keep |
| *ǫl* / *bjórr* / *mjǫðr* | `שיכר` / `בירה` / `תְּמָד` | Sum. *kaš* `שיכר` | keep |
| *spá* | `חיזיון` | Greek μαντεία `ניבוי` | keep: `ניבוי` would be as good; `נבואה` never |
| *seiðr* | `סֵיידְר` (transcribed) | Akk. *kišpū* `כשפים` | keep |
