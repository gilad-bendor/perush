# Translator brief: Round 12 run 5, the Standard Babylonian hymns and prayers (2026-12-23)

Work in `הימנונות-ותפילות-אכדיים/` (call it HOME; all paths below are relative to it unless they start with `../`). Run scripts from there with `python3 -I -B`. One
translator works at a time. You write only your texts' `annotated-<TEXT>.rtl.md`, your project's `translation--intro.rtl.md` and `project.md`. Never run git or `build`, never edit a tool,
`renderings.md`, another text. No background job, no sub-agent.

| Project | Texts (entries) |
|---|---|
| `6-נשיאת-יד-לאשתר` (UI) | SI1 50, SI2 123, SI3 29, SI4 27, SI5 10, SI8 10, SI10 54, SI11 27, SI12 40, SI13 61, SI23 15, SI31 55 |
| `7-נשיאת-יד-לאלים` (UG) | SN1 26, SL1a 34, SL1b 41, SE1a 44, SE2 17, SD1 23, SB1 41, SB2 22, SG1a 28, SG1b 43, SA1a 40, SA1b 32, SA2 17, SA4 30, SS1 58, SS2 21, SS3 32, SS5 25, SS6 46, SK1 11, SK5 12 |
| `8-ההימנונות-לגולה` (GU) | BG 200, SYG 179 |
| `9-התפילות-הגדולות` (GP) | GPN 153, GPI 133 |
| `10-ההימנונות-התאולוגיים` (TH) | NS 55, NM 68, SYI 36, ESM 88, QN 173 |
| `11-רוממות-בבל` (EL) | EB 145 |

## 1. Read first (all of it binds you)
1. `../translation-guidelines.md`: §1; §5.2 from its start to "Sumerian"; §6 whole (in §6.7: the wisdom, Maqlû, netherworld, Enūma eliš, hymns lines, and every harmonization); §7.1–§7.3.
2. `../harmonization--2026-12-23.md`, the general rules at its head. 3. HOME's `renderings.md` whole – **§7 is this run's table, with the fixed strings (§7.2)**. 4. `translator-brief.md` §3–§5
(brackets, the Hebrew, the shape of an entry), with the corrections of §3 below. 5. `../ספרות-החכמה-והצדיק-הסובל/renderings.md` §2, §3; `../כשפים-ולחשים/renderings.md` §3.
6. As a model of format and depth: `3-תפילות-הסובל/annotated-MG.rtl.md`. 7. Your text whole in Akkadian, before its first line.

## 2. The data (your own reading first)
`<DATA>` = `/tmp/claude-0/s/568508176577/scratchpad/D/`. Per text:
- `TEXT--source.txt`: `N` eBL's normalization (eBL writes `h` for ḫ, `|` `||` feet and caesura), `L` its lemmas with the dictionary's first gloss (**not** the sense in the line, not the stem: parse every form yourself; eBL slips),
  other copies' variants, for GPN / GPI Rozzi's transliteration (2024), and `  = …` lines of every Akkadian corpus of the folder that share words, with their Hebrew: **copy it where the Akkadian is the same**.
- `TEXT--precedents.txt`: what the finished corpora wrote for each lemma. `hymn_tools.py prec '<lemma>'` asks for one.
- ★ **The English is apart, in `/tmp/claude-0/s/568508176577/scratchpad/E/TEXT--english.txt` (eBL's English and notes; Rozzi's). Open it only after your own Hebrew of that section (≤ 40 lines) is on disk**, then compare line by line. In every run it was the main source of
  false echoes and of syntax the text lacks. Say in your report if the order was not kept. The manuscripts (rarely needed): `../sources/eBL/<folder>/reading-edition.md` – it has the English beside the line, so it too waits.

## 3. The rules that cost earlier runs the most
- ★ **Draft unvocalized and plene from the first line.** Vocalize a name at its first occurrence in the text, the ★ names and traps always (`אֵלִי`, `אֵלוֹ`, `אֵלֵי` "gods of", `אֵלָה`, `כָּבֵד` and its suffixes, `הֵן`, `סִין`, `שַׁמַשׁ`, `אָנוּ`, `נָבוּ`, `גּוּלָה`, `רַב!`), and a word that reads as another word. Nothing else.
- ★ **Brackets.** `[ ]` marks a whole restored word, never part of one. A word with its root signs preserved → no bracket (`[al]sīkī` → `צעקתי`); wholly restored → the whole Hebrew word, prefixes inside. `[…]` a gap, `…` signs nobody understands (eBL's `...` outside brackets), `( )` what Hebrew needs and the Akkadian lacks, `⟨ ⟩` omitted
  by the scribe, `?` uncertain reading (eBL's `?`), `*…*` uncertain translation. eBL's round brackets in N (`(u)`, `( ... )`) mark what only some copies have: translate the word without a mark, say so in the **פירוק**.
- ★ **One line = one line**, its images in its order; every content word there and none added. Small words get lost most: `-ma`, `u`, `lū`, `kīma`, `mala`, suffixes. Do not double a Hebrew verb for a Gtn: `פעם אחר פעם` or `תמיד` only where the sense needs it.
- ★ **Fixed strings (renderings §7.2) byte for byte.** `hymn_tools.py formulas` counts them. You translate the first copy of many: if the Akkadian does not bear the string, change it there, everywhere in your texts, and report it. A prayer known in two versions (1a / 1b), or two prayers with the same lines (SB1 = SG1a; SL1a = SL1b), keeps identical Hebrew wherever the Akkadian is identical.
- ★ **One Akkadian word = one Hebrew word**, through all the texts of the run; a split only by sense, and recorded. Epithets come in piles of synonyms: keep them apart. The words fixed by the translators before you stand in §5.
- **Grammar:** stative → adjective or present, never a past; precative → jussive (vocalize one that reads as a past: `יֵשֵׁב`); imperative, feminine to a goddess; vetitive `אל` + future; the stem decides who acts (Š, D, N, Št); terminative *-iš* and locative *-um / -uš* with suffix; who speaks and to whom – decide, and say so where it is open.
- ★ **Reserved words** (renderings §4) are checked by `verify`; keep them out of headings, notes and intros too, except inside a quoted verse or when the note is about the word. If a gate stops the plain right word, that is a **gate bug**: write the right word and report the licence it needs. Never paraphrase around a gate.
- ★ **Notes state what the line, a dictionary or a text on disk carries.** No background from memory (rites, stars, dates, "scholars think"), no moral judgement, no claim a line does not make. The rite's instructions are translated as plainly as the prayer.
- ★ **Print every verse before quoting it**: `python3 -I ../tools/check_bible_quotes.py --show תהלים "ו ד"`; write `` `…` (תהלים ו:ד) ``, the book as `שמואל ב`. Only real contacts, with the tag `[cognate]`, `[equivalent]`, `[divergence]` or `[absent]`; a parallel is a shared motif unless there is reason to say more.
- At the end read the `>` lines alone, aloud: plene Hebrew that reads as another word (`עמדי` "stand!" / "with me", `רצוי`, `שמך`, `אמרי`, `מלא`, `חיי`, `ענה`), a sentence nobody can parse, biblical idiom the Akkadian lacks.

## 4. The entry and the files
The skeleton is on disk: every label with its Akkadian line, `> טרם תורגם`. Never retype the Akkadian. Replace the `>` line and add the bullets as in `translator-brief.md` §5. The **פירוק** segments keep the shape `` `form` – *lemma* stem, tense, person ("Hebrew of the line") `` joined by `; ` (`lexmap` reads the last quoted Hebrew).
**Be brief:** a plain line needs only its פירוק, and that can leave out *u*, *ina*, *ša*; a repeated line: `- **פירוק:** כמו ב־SB1.4.` and only what is new. Notes where the line opens the ancient mind: perhaps one line in four.
The head of each file: `# <Hebrew title>`, `<!-- כותרת־נוסח: <Hebrew title> -->`, then short paragraphs: **נוסח הבסיס** (eBL, its editors, how many copies, from where: the table `manuscripts.md` of the eBL folder), **סימנים** (one line), one paragraph on the text on its own terms, **מה הושמט** where something was (the `project.md` has it), `---`; then
`## <from>–<to>: <Hebrew heading>` before each section (praise · self-presentation · the plea · the vow · the rite). `translation--intro.rtl.md` of the project (it opens with `# <title of the project>`): one paragraph per text or group, one on the genre, one on the parallels, one on the base, and the marks; no claim the lines do not carry.

## 5. Fixed in this run (merged by the coordinator after each part)
★ Read first: `renderings.md` §7.4, and in each finished part's `project.md` its **Decisions** and **Proposals**: they are accepted and bind you (words, epithets, the rite). So far: `6-נשיאת-יד-לאשתר/project.md` § UI-A and § UI-B; `7-נשיאת-יד-לאלים/project.md` § UG-A and § UG-B; `8-ההימנונות-לגולה/project.md` whole (its tables of strength, splendour and war, and of the names); `9-התפילות-הגדולות/project.md`; `10-ההימנונות-התאולוגיים/project.md`; `11-רוממות-בבל/project.md`. Before fixing any word: `prec '<lemma>'` shows this run's texts too (`הימנון`).

## 6. The commonest slips so far (check your own part for each)
- (from run 2, Sumerian) 1. the agent; 2. plene Hebrew that reads as another word; 3. tense; 4. a second Hebrew for one lemma; 5. unmarked additions; 6. notes that claim more than the line; 7. a wholly restored word left unbracketed.
- (from Round 10 run 5, Akkadian) brackets and gap marks a third of all fixes; a doubt not shown; active / passive; person and case.

## 7. Deliver (each part)
1. **Save each section (≤ 40 lines) to disk as soon as it is drafted**: a stop can come at any time.
2. Three separate readings of your own: fidelity against the Akkadian; consistency (`hymn_tools.py lexmap TEXT…`, `formulas`, the notes of `verify`); the Hebrew alone.
3. In `project.md`, under `## <part> (2026-12-23)`: `### Parallels index (<part>)` with exactly the columns `| Line | Source | Hebrew rendering | Bible | Tag | Comment |` (Line = `SI2 44`; Bible = `תהלים כא:ה`), every הקבלה of the part; `### Key findings` (the ancient mind first; at most ten lines); `### Decisions`; `### Proposals` (words and strings that will recur, one line each).
4. `hymn_tools.py verify KEY`: 0 problems but gate bugs you report (undrafted entries are only notes); `python3 -I ../tools/check_bible_quotes.py <your files>`: 0.
5. Report in under 300 words: lines done, strongest findings, changed fixed strings, gate bugs (the word and the licence it needs), open points, whether the English waited.
