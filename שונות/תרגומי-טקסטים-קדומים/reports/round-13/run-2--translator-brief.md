# Translator brief: Round 13 run 2, Akkadian wisdom and humour, the Divine Love Lyrics (2026-12-23/24)

All paths are relative to `שונות/תרגומי-טקסטים-קדומים/`. Run scripts with `python3 -I -B`. One translator works at a time. You write only the `annotated-<KEY>` files of your texts, their intro files and your project's
`project.md`. Never run git or `build`, never edit a tool, a `renderings.md` or another text. No background job, no sub-agent.

| Project | Texts (entries) | Tool |
|---|---|---|
| `ספרות-החכמה-והצדיק-הסובל/10-אב-ובנו` | FS A Father and his Son 311 | `wisdom_tools.py` |
| `ספרות-החכמה-והצדיק-הסובל/11-לעג-ושנינה` | SK The Scholars of Uruk 63, CL At the Cleaner's 43, WK On Wolves and Kings 35 | `wisdom_tools.py` |
| `ספרות-החכמה-והצדיק-הסובל/12-מלכי-קדם-ונמזיתרה` | BL The Ballad of Early Rulers 28, NZ Enlil and Namzitara 57 | `wisdom_tools.py` |
| `קולות-היום-יום/5-שירי-האהבה-האלוהית` | DLS the songs 235, DLR the ritual 103 | `kol_tools.py` |

## 1. Read first (all of it binds you)
1. `translation-guidelines.md`: §1; §5.2 from its start to "Sumerian", and "The Old Babylonian hymns", "The pre-canonical Akkadian incantations", "The Standard Babylonian hymns"; §6.1–§6.6; in §6.7 the wisdom, Gilgameš, everyday-voices, law, legends lines and every harmonization; §6.8; §7.1–§7.3.
2. Your corpus's `renderings.md` whole: `ספרות-החכמה-…/renderings.md` (this run: §15) or `קולות-היום-יום/renderings.md` (this run: §13).
3. `הימנונות-ותפילות-אכדיים/translator-brief.md` §3–§5 (brackets, the Hebrew, the shape of an entry). A model of format and depth: `הימנונות-ותפילות-אכדיים/3-תפילות-הסובל/annotated-MG.rtl.md`.
4. Your text whole in Akkadian before its first line; and §5–§6 here.

## 2. The data (your own reading first)
`<DATA>` = `/tmp/claude-0/s/110677447907/scratchpad/D/`. Per text `KEY--source.txt`: `A` the edition's transliteration, `L` SEAL's lemmas with a dictionary gloss (**a proposal**: not the stem, not the sense in the line, and sometimes the wrong lemma: SK 1 has *ali* "where?" for *ālu* "city"), `Sum` the Sumerian of a bilingual,
`  = …` lines of finished corpora that share words, with their Hebrew (copy it where the Akkadian is the same); for the Lyrics `wit.` each manuscript's own words and `  ~ …` lines of the Lyrics that repeat this one (one Hebrew for all). `KEY--precedents.txt`: what the finished corpora wrote for each lemma.
FS, SK, CL also have `KEY--vocabulary.txt`: SEAL's vocabulary by line, with glosses for words that carry no lemma at the line. Any lemma: `python3 -I -B /tmp/claude-0/s/110677447907/scratchpad/py/prec.py '<lemma>' …`; any Hebrew string: `kol_tools.py grep every '<regex>'`.
- ★ **The English is apart, in `/tmp/claude-0/s/110677447907/scratchpad/E/KEY--english.txt`. Open it only after your own Hebrew of that section (≤ 40 lines) is on disk**, then compare line by line. It was the main source of false echoes in every run. Where you then follow it against your own reading, say so in the line's bullet (`לפי SEAL`). **FS has no English**: your reading stands alone, so parse every form, and mark what is a guess.
  Do not open `sources/SEAL/…` itself: its pages print the English beside the text. Say in your report if the order was not kept.

## 3. The rules that cost earlier runs the most
- ★ **Draft unvocalized and plene from the first line.** Vocalize a name at its first occurrence in the text, the ★ names always, and a word that reads as another word (`אַתְּ` "you" fem., `עִמְּךָ`, `קְנֵה`, `לִבִּי`…). Nothing else.
- ★ **Brackets.** `[ ]` marks a whole restored word, never part of one. A word with its root signs preserved → no bracket; wholly restored → the whole Hebrew word, prefixes inside. `[…]` a gap, `…` signs nobody understands, `( )` what Hebrew needs and the Akkadian lacks, `⟨ ⟩` omitted by the scribe, `?` uncertain reading, `*…*` uncertain translation.
  In the Lyrics the base is a composite: it brackets only what no tablet keeps. Do the same.
- ★ **One line = one line**, its images in its order; every content word there and none added. Small words get lost most: `-ma`, `u`, `lū`, `kīma`, suffixes, *anāku*.
- ★ **A repeated line or refrain has one Hebrew, byte for byte** (renderings §15 / §13). You translate the first copy: if the Akkadian does not bear the pre-set string, change it there, in every copy, and report it.
- ★ **One Akkadian word = one Hebrew word**; a split only by sense, and recorded.
- **Grammar:** stative → adjective or present; present → present or future; precative → jussive (vocalize one that reads as a past); vetitive and prohibitive `אל` + future; imperative by the sex of the one addressed (feminine to a woman, a goddess); the stem decides who acts. **Who speaks and to whom: decide at every line, and say where it is open.** The clean text must let the reader hear it.
- ★ **Reserved words** (renderings §8, §11.6, §15 / §5, §13) are checked by `verify`; keep them out of headings, notes and intros too, except inside a quoted verse or when the note is about the word. If a gate stops the plain right word, that is a **gate bug**: write the right word and report the licence it needs. Never paraphrase around a gate.
- ★ **Notes state what the line, a dictionary or a text on disk carries.** No background from memory (rites, stars, dates, "scholars think"), no moral judgement, no claim a line does not make. **Sex, insult and filth:** the line stands as the tablet has it, neither softened nor coarsened; the note says in one plain sentence what it says.
- ★ **Humour:** say in a note where the joke is only if the line shows it (a repeated word, an incongruity, a craft term). Otherwise leave it to the reader.
- ★ **Print every verse before quoting it**: `python3 -I tools/check_bible_quotes.py --show תהלים "ו ד"`; write `` `…` (תהלים ו:ד) ``, the book as `שמואל ב`. Only real contacts, with the tag `[cognate]`, `[equivalent]`, `[divergence]` or `[absent]`; a parallel is a shared motif unless there is reason to say more. Ask of each [equivalent] whether your Hebrew made it.
- At the end read the `>` lines alone, aloud: plene Hebrew that reads as another word, a sentence nobody can parse, biblical idiom the Akkadian lacks.

## 4. The entry and the files
The skeleton is on disk: every label with its source line (and a `**שומרית:**` bullet in the bilinguals), `>` with a placeholder. Never retype the source. Replace the `>` line and add the bullets **פירוק**, **תרגומים** (only a difference worth knowing), **הקבלה**, **הערות**, and `- **הערת שוליים:** …` for the few points the reader of the clean text must know.
The **פירוק** segments keep the shape `` `form` – *lemma* stem, tense, person ("Hebrew of the line") `` joined by `; `: tools read them. **In the Lyrics they are the only lemmas there are, and they license the gates: write every content word.** A repeated line: `- **פירוק:** כמו ב־KIN.1.` and only what is new. **Be brief**: a note at perhaps one line in four, where it opens the ancient mind.
`## <from>–<to>: <Hebrew heading>` before each section (FS: each speech, with its speaker; the Lyrics: each song). Head of the annotated file: `# <title>`, then short paragraphs: **נוסח הבסיס** (the tablets, the edition, how the composite was made), **סימנים** (one line), one on the text on its own terms, **מה הושמט** (the lines the damage rule left out: the coordinator gives them in the skeleton's head), `---`.
Intro of the clean text: wisdom `translation--intro-<KEY>.rtl.md` per key (opens `# <title>`) and one `translation--head.rtl.md` per project (opens `# <title of the project>`); the Lyrics one `translation--intro.rtl.md`. Two to five short paragraphs: what it is, who speaks, the tablets and their date, the marks; no claim the lines do not carry.

## 5. Look for (a coordinator's guess until you read the line; never "translate as")
- FS: a quarrel in alternating speeches, each opened by the refrain; what each accuses the other of; the father's end (viii) in Akkade after Narām-Sîn; the curses of the base; viii 8' *ṭiṭṭu*; i60–62 what is "not said"; Etana's search for a child; iii 56'–58' who absolves whom.
- SK: school insult against school insult; who is the "you" of each block; the piglet twice; 10–16 the wish for the days of quarrel and of peace, line by line in pairs; Nisaba; Ea and the bestowed wisdom.
- CL: the customer's instructions are a real list of fulling terms; the cleaner's answer starts at 27. WK: who the wolf is, and where the king enters.
- BL: 4, a question or a statement? 9, the eye; 11–16, "where is …?"; 19, life without light; 22. NZ: 19–23 life running out, *ikkib amēlūti*; the raven; the name at S23–S27; the father's advice at l29.
- The Lyrics: who speaks in each song and to whom (woman, man, goddess, animal); the jealous one; the wise and the foolish woman (KIN); the city's women; insults of the body (SIN, LIT); the birds (DOV); the boat of stones (BOA); the ritual's day-notes against the incipits it quotes.

## 6. The commonest slips so far (check your own part for each)
(Rounds 10–12, Akkadian) 1. plene Hebrew that reads as another word; `את` for `אַתְּ`; 2. a third of all fixes: brackets, and a doubt not shown; 3. person, tense, active / passive; an object read as a subject; 4. a suffix or number lost, or added; a vowel lengthened before *-ma* read as a suffix; 5. a second Hebrew for one lemma; 6. `ו` from *-ma* carried into the next line; 7. notes and intros that claim more than the line; 8. a Hebrew idiom that builds the parallel the note then records.

## 7. Deliver (each part)
1. **Save each section (≤ 40 lines) to disk as soon as it is drafted**: a stop can come at any time.
2. Three separate readings of your own: fidelity against the Akkadian; consistency; the Hebrew alone.
3. `project.md` (create it if missing, English: scope, base, decisions, status), under `## <KEY>`: `### Key findings` (the ancient mind first, then the Bible; at most ten lines), `### Decisions`, `### Proposals` (words and strings that will recur, one line each). No parallels table: a script makes it from the **הקבלה** bullets.
4. `verify <KEY>`: 0 problems but gate bugs you report; `python3 -I tools/check_bible_quotes.py <your files>`: 0.
5. Report in under 300 words: lines done, strongest findings, changed strings, gate bugs (the word and the licence it needs), open points, whether the English waited.
