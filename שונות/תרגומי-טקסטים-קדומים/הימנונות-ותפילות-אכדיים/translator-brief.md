# Translator brief: the Akkadian hymns and prayers (Round 10 run 5), 2026-12-22

Paths are relative to `הימנונות-ותפילות-אכדיים/` unless they start with `../`. Run scripts with `python3 -I -B`.
**You translate; the coordinator does git, the tool, `renderings.md` and the build.** One translator works at a time.

## 1. Read first
`../translation-guidelines.md` §1, §5 (step 5), §5.2 (every ★ rule), §6 in full (§6.7: at least the wisdom, netherworld,
love-lyrics, legends-of-kings and harmonization paragraphs), §6.8, §7.1–§7.3; this corpus's `corpus.md` and
`renderings.md` in full; `../ספרות-החכמה-והצדיק-הסובל/renderings.md` §2, §3, §5; as a model of the format
`../אגדות-מלכים/9-אגדות-מלכי-אכד/annotated-RB.rtl.md` (a SEAL text) and its `translation--intro.rtl.md`.

## 2. How to work
- `hymn_tools.py data TEXT FROM TO <scratch>/data-X.md`: at the top the **precedents** (the Hebrew that the finished Akkadian
  corpora gave each lemma); then per line the transliteration, SEAL's lemmas (**a draft: check the form, stem and person
  yourself; SEAL slips**), related lines with their Hebrew. SEAL's whole English is in
  `../sources/SEAL/<Text>--node-N/node-N.md`, section `## Translation`: **rank 3, read it only after your own reading of a
  section**, then record real disagreements in **תרגומים**. SEAL's English is often free, guesses at hapaxes, and for MD
  follows another edition's text, not the transliteration above it.
- `hymn_tools.py skel TEXT` writes the annotated file with every label; you fill it. Never retype a transliteration: leave
  `` `@` `` and run `hymn_tools.py fill KEY`.
- **Save every section to the file as soon as it is drafted** (a quota stop or a VM restart loses only what is not on
  disk). Before you start, look at the file: entries already drafted are yours to continue from.
- After the first section, and after every section: `verify KEY` – and look at your lines for exactly two things:
  **plene and unvocalized** (names at first occurrence, traps, truly ambiguous words only), and **brackets**.

## 3. ★ Brackets (the reviewers of every run spent most of their fixes here)
- A word whose root survives is **not** bracketed, even if a sign or its ending is restored: `li-n[u-uḫ` → `ינוח`;
  `ma-ḫ[ir-ka]` → `מתחרך`; `[i]l-ta-am` → `האלה`; `re-m[u]-uk` → `רחמיך`; `⌈…⌉` half brackets are never shown.
- A word that is restored wholly, or of which no root letter survives, is bracketed **whole**: `[lib-bu-uk]` → `[לבך]`;
  `[mu-ši]` → `[לילה]`; a preposition or `ו` attached to it goes inside: `[ולילה]`.
- **Never a bracket inside a Hebrew word** (`רחמ[יך]` is wrong; the tool reports it). Several restored words in a row share
  one pair: `[ינוח לבך]`.
- What is lost is `[…]`; signs that are there but not understood are `…`. A line that is only a gap is an entry: `> […]`.
- `x` signs → `…`; `(ras.)` erasures are ignored; `<…>` omitted by the scribe → `⟨ ⟩`; an uncertain sense `מילה?` or
  `*מילה*`. A restoration of SEAL's **English** that is not in the transliteration is not translated (note it).

## 4. ★ The Hebrew
- The line is the unit; keep the order of the images; one source verb = one Hebrew verb; the same Akkadian = the same
  Hebrew (the hymns are built on it: a couplet returns with the god's name filled in).
- The Psalms' and Job's own words are reserved or gated (renderings §4): **the parallel appears in the apparatus, not in
  the translation**. This holds for the notes, headings and intros too: do not call Marduk's mercy `ישועה` or a hymn
  `מזמור` in your own prose (you may quote a verse).
- Print every verse before quoting it: `python3 -I ../tools/check_bible_quotes.py --show "תהלים" "ו ד"`; quote it as
  `` `…` (תהלים ו:ד) ``, never the reference first; then run the checker on your files.
- Before fixing a new Hebrew word: `hymn_tools.py prec '<lemma>'`, and `python3 -I ../tools/harmonize_survey.py heb
  '<Hebrew>' --show 2` for a collision.

## 5. The entry
```
### ISA.9
`@`
> …
- **פירוק:** `form` – *lemma* stem / tense / person ("העברית שבשורה"); …
- **תרגומים:** SEAL: "…" – (only where it differs or a crux needs it)
- **הקבלה:** [cognate|equivalent|divergence|absent] … (only where there is a real contact)
- **הערות:** what an ancient hearer heard: the god, the rite, the body, the image, the wordplay, the social world
```
The פירוק bullet: one segment per word, separated by `;`, the lemma in `*…*`, the Hebrew of the `>` line last in `("…")`
(the tool's `lexmap` reads it). Not every line needs notes; the ones that open the ancient mind do. A footnote for the
clean translation: `- **הערת שוליים:** …` (few). The file's head: `# <title>`, `<!-- כותרת־נוסח: <Hebrew title> -->`,
the Hebrew header paragraphs (נוסח הבסיס, מספור, סימנים, על הטקסט, מלים שמורות, שמות) as in the model, `---`, then sections
`## <from>–<to>: <Hebrew heading>` that cover every entry. No heading starts with bold text.

## 6. What to look for (never "translate as")
- **AGA / AGB (Agušaya):** Ištar's wildness as a cosmic nuisance; Ea offended; the gods cannot do it, Ea can; the creature
  made from the dirt of his fingernails, scraped seven times (↔ Gen 2:7; the *galatura* and *kurgarra* of Inana's Descent
  in `../העולם-התחתון/`); her body described; Ea's briefing of her; Ninšubur's reconnaissance; Ištar's demand that she go
  back to her cave; the founding of the yearly whirling dance in the street as the poem's own aetiology; the king
  Hammurabi, who "heard this song". The creature matches the goddess: not a helper but an opponent (Gen 2:18 in words
  only). AGA vii2' *su-pí-iš* and AGB ii13' *šu-pí-iš*: SEAL reads the first "to pray" – check (*šūpîš* "in splendour"?).
- **ISA:** the hymn's couplets; the goddess of love who holds everyone's fate; her place in the council beside Anu; the king
  who loves her, and the long life she asks for him (↔ Ps 21:5; 72; 1 Kgs 3; Song in words only).
- **ISL:** the great list "yours, Ištar" – opposites laid side by side (Qoh 3 in form); the reversal of the sexes in her
  cult (↔ Deut 22:5, 23:18); the ecstatic performers (*assinnu*); the night rites at the gate; the festival. The text is
  hard and the edition new: mark what is guessed. Translate sexual language plainly and soberly, as the text has it.
- **MG:** a man weeps before his god like a foal; he does not know his sin; the friends; the god's answer – "I am your
  god, your maker, your trust" – and the duty laid on the healed man: feed the hungry, water the thirsty (↔ Job 42; Isa
  58:7; Ps 22; Lam 3).
- **IB, AN:** the lament to a goddess: the anger, the abandoned body, friends who turn away, unmarried youth, the mother; "how
  long"; the mediators (Ninšubur, Nanaya, "the god of my father") (↔ Ps 6; 13; 38; 88; Job 19:13–19; 30).
- **MD:** the angry lord like a deluge and merciful like a father (↔ Ps 103:13); the sins known and unknown (↔ Ps 19:13); "what
  does clay add to the god?" – a living servant reveres, the dead does not (↔ Ps 30:10, 88:11–13, 115:17; Job 10:9); "who has
  not sinned?" (↔ 1 Kgs 8:46; Ps 143:2; Qoh 7:20); the morass (↔ Ps 69:3, 15); the personal god as the giver of right
  speech; "only the Lord revives the dead".
- **MM:** the mother goddess driven out of her temple like a dove from a window, sleeping in the corner of a wall, coming back and
  weeping; the broken instruments (↔ Lam 1–2; Ezek 10–11 and Jer 8:18–23 – a god who leaves and a god who weeps; Isa 38:14).
- **PG:** the warrior's epithets piled up; the king enthroned; "its head high, its roots grasp the netherworld" of the temple
  (↔ Gen 11:4; Ps 78:69; Isa 14 in words only). **HM:** "whom do you wait for?" – the gods have given everything; the
  Sumerian column (in `node-7521.md`, `col. … A`) goes into the apparatus, and where the Akkadian is lost, `{שומרית: …}`.
- **DA, DB:** the diviner washes his mouth and hands, hides cedar in his hair, and asks the gods to sit, eat and judge; "put truth
  in the lamb"; the sun-god comes down the stairs of lapis and opens the bolts of heaven (↔ Gen 28:12, 17; Exod 24:10–11;
  Ps 78:23; 1 Sam 14:41 for the oracle's yes and no); then the whole inner lamb is prayed over, organ by organ, once for a
  favourable and once, reversed left for right, for an unfavourable answer.

## 7. Hand-off
In your project's `project.md`, under `## <part> (<date>)`: progress and your three passes; `### Parallels index (<part>)`
with exactly `| Line | Source | Hebrew rendering | Bible | Tag | Comment |` (Line = `ISA 9`, the Bible cell a Hebrew
reference `תהלים כא:ה`); `### Key findings` (the ancient mind first); `### Open decisions`; `### Proposals` – every new or
revised rendering (lemma → Hebrew, lines), the fixed strings byte for byte, gate bugs, SEAL's slips. **Run `lexmap TEXT…`
and settle its splits and collisions before you hand off.** Then `verify KEY` 0 problems, the quote checker 0. Reply in
under 250 words: lines done, checks, main findings, open points. Do not run git, `build`, or any background job.
