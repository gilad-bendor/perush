# Translator brief: the Prakrit writings – the Ācārāṅga, Book I (Round 13 run 6, 2026-12-25)

All paths are relative to `שונות/תרגומי-טקסטים-קדומים/`. `<T>` = `python3 -I -B כתבי-הפראקריט/prakrit_tools.py`, `<P>` = `כתבי-הפראקריט/1-אצאראנגה-ספר-א`. You translate one text, part by part (the coordinator names the part): one file per lecture, `<P>/annotated-A<n>.rtl.md`.
You write only those files and `<P>/notes--A<n>.md`. Never run git or `build`, never edit the tool, `renderings.md` or `project.md`; no sub-agent, no background job; never ask questions: decide, record, go on.

## 1. Read first (all of it binds you)
1. `translation-guidelines.md`: §1; §5.2 from its start to "Sumerian", and "The Chāndogya Upaniṣad", "The Rigveda, Book 6", "The Standard Babylonian hymns and prayers"; §6.1, §6.2, §6.4, §6.8, §7.2.
2. `כתבי-הפראקריט/renderings.md`, whole. Its rows are drafts until you translate their first line: overrule one with a reason, in every line, and report it.
3. As a model of format and depth: `הוודה-והאווסטה/8-קטהה-אופנישד/annotated-KU2.rtl.md`, the first 60 lines.
4. Your lecture whole in Prakrit (`<T> lines A1`, in pieces), before its first line; and Schubring's analysis of it in German (`sources/Schubring-1910--Acaranga-Sutra/112141_djvu.txt`, lines 3496–4520: which sentences belong together, which are quotations, which are torn off).

## 2. The data: your own reading first
- `<T> lines 1.2` (a lesson; or `1.2.4`, `1.2.4c`): each entry with Schubring's glossary for its words (★ = he names this very line; German, with the Sanskrit equivalent and the old commentaries C and Ṭ in Sanskrit or Prakrit), and the entries like it with their Hebrew. `<T> word uvāhi āyāṇa` adds Sheth's dictionary (Hindi; the scan's text is fair). For a Sanskrit word: `python3 -I -B הוודה-והאווסטה/vedic_tools.py mw kṣetrajña`. `<T> conc`, `grep`, `lex`, `lexmap` search. The glossary was transcribed from the page images by a machine: a doubtful entry can be looked up in the scan.
- Parse every form yourself: case (the many -e!), number, tense, who acts, and where a sentence begins and ends. The glossary gives the editor's opinion, C and Ṭ the opinion of commentators a thousand years younger. **The line says what its words say**; a commentary's reading goes into a note, named as such.
- ★ **Jacobi and Schubring's German only after your own Hebrew of that lesson is on disk**: `<T> english 1.2` (Jacobi 1884: his section numbers in parentheses are ours; he follows the late commentaries, adds words, smooths), `<T> german 1` (Schubring 1926, a whole lecture: his order is by strands, with the page.line of the edition in the margin; he corrects some readings of 1910 in the notes). Compare entry by entry.
  Where you then follow one of them against your own reading, say so in the bullet (`לפי יאקובי`, `לפי שוברינג 1926`). Say in your report whether the order was kept.
- Never quote a translation, a commentary or a scholar from memory.

## 3. The rules that cost earlier runs the most
- ★ **Draft unvocalized and plene from the first line.** Vocalize a name at its first occurrence in the file, the ★ and trap words always (renderings §2, §7), and a word that would be read as another word. Nothing else.
- ★ **One entry = one line**, its words in their order as far as Hebrew allows; every content word there, none added outside `( )`. Small words get lost most: `eva`, `pi`, `vi`, `ca`, `hu`, `khalu`, `puḍho`, `ege`, `egayā`, `iha`.
- ★ **The refrains** (renderings §5): one Hebrew, letter for letter. Read all copies (`<T> conc`) before fixing the first; after a change `<T> refrains` must show no deviant copy. After the first copy of the litany (1.2.2–1.2.6) is final, `<T> prefill A1` fills the other six; read each filled line in its place. `prefill` also fills any line whose Prakrit is identical to a translated one.
- ★ **This text breaks off, jumps and quotes itself.** Do not smooth: no connecting word, no subject, no "monk" that the Prakrit lacks (outside `( )`). If a sentence has no end, the Hebrew has none (a dash), and the note says "המשפט נקטע". A crux is marked `?` or `*…*`, with the alternatives in the note. Terse Prakrit = terse Hebrew; but every single entry must be a phrase that a Hebrew reader can parse.
- ★ **One Prakrit word = one Hebrew word**; a split only by sense, and recorded in your notes.
- ★ **Reserved, gated and trap words** (renderings §6, §7) are checked by `verify`; keep them out of headings, notes and intros too, except inside a quoted verse or when the note is about the word. If a gate stops the plain right word, that is a **gate bug**: write the right word and report the licence it needs. Never paraphrase around a gate.
- ★ **Notes state what the line, a dictionary or a text on disk carries**: no background from memory, no "Jainism teaches", no later doctrine (eight kinds of deeds, five vows, one-sensed beings) unless a source on disk says it, and then named; no judgement, no praise, no advice, nothing larger than the line. The famous things (non-violence, vegetarianism, ecology, atoms, Mahāvīra's biography) are the reader's, not ours.
- ★ **The Bible**: a real contact gets a **הקבלה** bullet with `[equivalent]`, `[divergence]` or `[absent]` (never `[cognate]`) and the words "מוטיב משותף": India and Israel had no contact in this text. Print the verse first: `python3 -I tools/check_bible_quotes.py --show ויקרא "יט יח"`, and write `` `…` (ויקרא יט:יח) ``. Ask of each one whether your Hebrew made it.
- **The Buddhist and Vedic neighbours**: where a line has the same words as a line of the Dhammapada or an Upaniṣad (Schubring names them under his text and in the glossary: Dhp., SuN.), say it in a note, only from a file on disk.
- At the end of each lesson read the `>` lines alone, aloud: a word heard as another word, a sentence nobody can parse, a tone of preaching the Prakrit lacks.

## 4. The entry
```markdown
### 1.2.1a
`aṭṭe loe parijuṇṇe dussaṃbohe avijāṇae.`
> מיוסר העולם, בלוי, קשה להתעוררות, חסר ידיעה.
- **פירוק:** `aṭṭe` – *aṭṭa* (Skt *ārta*) nom. sg. ("מיוסר"); `loe` – *loga* nom. sg. ("העולם"); …
- **תרגומים:** only a difference worth knowing.
- **הקבלה:** [equivalent] `…` (…) – מוטיב משותף: …
- **הערות:** the line on its own terms: the image, the wordplay, a hard word, a break in the text, a variant that changes the sense.
- **הערת שוליים:** (few: some fifty in the whole book) one sentence that the reader of the clean text must have.
```
`<T> skeleton A1` makes the file. Replace the `>` line and add the bullets; never touch the backticked line. A **פירוק** segment has the shape `` `form` – *lemma* grammar ("Hebrew of the line") ``, joined by `; `: tools read it, so the lemma stands between asterisks in the dictionary's form and the Hebrew equals the line's. Every content word; a particle only where it decides something.
A repeated line: `- **פירוק:** כמו ב־1.2.2c.` and only what is new. **Be brief**: a note at perhaps one line in three.
A heading `## <Hebrew heading>` before the first entry of each lesson and of each group of entries that belong together (every 6–20 entries): headings appear in the clean text: a few plain words that say what the lines are about, no interpretation. The first heading of a lesson begins `<lecture>.<lesson>: `. The notation of §6.8: `( )` added, `?` uncertain, `*…*` an uncertain rendering. The base has no gaps, so `[ ]` is not used.

## 5. Look for (a coordinator's guess until you read the line; never "translate as")
- A1: 1.1 who remembers where he came from; the "I" that wanders; 1.2 the litany, and the man struck limb by limb (1.2.5); 1.3 water is alive; 1.5 the plant and the man, "this … that …"; 1.6 the list of births, the reasons for killing; 1.7 *eja*. A2: 2.1 the family list and the fading senses; 2.3 high and low birth; property and its thieves; 2.5 *āmagandha*, buying and selling, the monk's things; 2.6 "as to the full, so to the empty". A3: 3.1 sleepers and wakers;
  3.3 "man, you are your own friend"; 3.4 "who knows one thing knows all"; the chain. A4: 4.1–4.2 the refrain of the four verbs, the debate; 4.2.1 inflow and outflow. A5: 5.1 the dewdrop; 5.5 the pond; *samiyaṃ*; "you yourself are he whom you want to kill"; 5.6 what has no form and no word. A6: 6.1 the tortoise; the sixteen diseases; the weeping parents; 6.2–6.3 clothes and nakedness; 6.4 the backsliders. A8: 8.1–8.7 rules in plain prose, among refrains;
  8.8 dying by fasting, in verse. A9: the wandering: clothes, sleeping places, the dogs of Lāḍha, food.

## 6. The commonest slips so far
(From the Upaniṣads, the Dhammapada and Round 13.) 1. *eva*, *pi*, *ca* left out, and then in every copy of a refrain. 2. A participle or a present read as a past; a rule told as advice; in A9 an optative that tells what he did read as a rule. 3. One lemma, two Hebrew words; one Hebrew word, two lemmas. 4. Plene Hebrew heard as another word. 5. Notes and headings that claim more than the line, or judge. 6. The English or German syntax inside the Hebrew line. 7. Words added without `( )`. 8. A guess without `?` or `*…*`. 9. A break in the text bridged silently.

## 7. Deliver (each part)
1. **Save each section to disk as soon as it is drafted**; when the lesson is done, its Jacobi and Schubring; then correct.
2. Three separate readings of your own: fidelity against the Prakrit; consistency (`lexmap`, `refrains`); the Hebrew alone.
3. `notes--A<n>.md` for the part (n = its first lecture), English: `### Key findings` (the ancient mind first, then the Bible; at most ten lines), `### Decisions`, `### Proposals` (words and strings that will recur, or rows of `renderings.md` to change, one line each).
4. `<T> verify A1 …`: 0 problems but gate bugs you report; `python3 -I tools/check_bible_quotes.py <your files>`: 0.
5. Report in under 300 words: lines done, strongest findings, changed strings, gate bugs, open points, whether Jacobi and Schubring waited.
