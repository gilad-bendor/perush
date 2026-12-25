# Translator brief: early Buddhism (Pali) – the Dhammapada (Round 13 run 3, 2026-12-25)

All paths are relative to `שונות/תרגומי-טקסטים-קדומים/`. `<T>` = `python3 -I -B הבודהיזם-הקדום/pali_tools.py`. You translate one text in four parts (the coordinator names the part), 26 chapters, one file per chapter: `הבודהיזם-הקדום/1-דהמפדה/annotated-D<n>.rtl.md`.
You write only those files and `1-דהמפדה/notes--D<n>.md` (your part's notes). Never run git or `build`, never edit the tool, `renderings.md` or `project.md`; no sub-agent, no background job; never ask questions: decide, record, go on.

## 1. Read first (all of it binds you)
1. `translation-guidelines.md`: §1; §5.2 from its start to "Sumerian", and "Sanskrit and Avestan", "The Kaṭha Upaniṣad", "The Chāndogya Upaniṣad", "The Rigveda, Book 6"; §6.1, §6.2, §6.4, §6.8, §7.2.
2. `הבודהיזם-הקדום/renderings.md`, whole. Its rows are drafts until you translate their first line: overrule one with a reason, in every line, and report it.
3. As a model of format and depth: `הוודה-והאווסטה/8-קטהה-אופנישד/annotated-KU2.rtl.md`, the first 60 lines.
4. Your part whole in Pali, before its first line.

## 2. The data: your own reading first
- `<T> lines 21-32` (or `lines D2`): each line with its variants, the PTS 1995 reading where it differs, every word in the Digital Pali Dictionary (★ = the sense for which the dictionary itself quotes this verse, « » = the old commentary's gloss), and the lines that share its words, with their Hebrew. `<T> word appamāda` adds the PTS dictionary. `<T> conc`, `grep`, `lex`, `lexmap` search.
- **The dictionary carries a tradition**: a gloss marked (comm), or a doctrinal paraphrase, is the later commentary's opinion. The line says what its words say; the commentary's reading goes into a note, named as such. Parse every form yourself: case, number, tense, voice, who acts.
- `<T> par 21`: the same verse in the Gāndhārī, Patna and Sanskrit collections. Look there for a hard word or a doubtful reading (the note then names the collection).
- ★ **`<T> english 21-32` only after your own Hebrew of those verses is on disk.** Then compare verse by verse. English translations of this book are famous, and they smooth: check their "should", their capital letters, their doctrine, their added "like". Where you then follow one against your own reading, say so in the line's bullet (`לפי סוג'אטו`). Say in your report whether the order was kept.
- `<T> comm 294`: the old commentary itself, word by word, in Pali (rank 4). It settles what a riddle was taken to mean, and nothing more.
- **The commentary's stories** (to whom each verse was said) are not in our text and not in our notes. Never quote a translation or a scholar from memory.

## 3. The rules that cost earlier runs the most
- ★ **Draft unvocalized and plene from the first line.** Vocalize a name at its first occurrence in the file, the ★ and trap words always (renderings §2, §7), and a word that would be read as another word. Nothing else.
- ★ **One line = one line**, its images in their order; every content word there, none added outside `( )`. Small words get lost most: `eva` "only, itself", `pi` "even", `ca`, `ve`, `hi`, `kho`, `vata`.
- ★ **A repeated line, pāda or frame has one Hebrew, letter for letter** (renderings §5; `lines` shows the copies). Read all the copies before fixing the first: chapters 8, 15, 16, 20–26 are built of frames, and a pair of verses that differ by one word must differ by one word in Hebrew.
- ★ **One Pali word = one Hebrew word**; a split only by sense, and recorded in your notes.
- ★ **Tense and mood** (renderings §1): an optative is what one does or is told to do, not "should"; `mā` is `אַל`; a participle of the present is not a past; `ce` is "if".
- ★ **Wordplay carries the thought here** (vera / avera, kāsāva / anikkasāva, samaṇa / sameti, dosa / dosa, nibbana / vana, muni / mona). Keep it where Hebrew has it without bending the sense, and say it in one plain sentence in the note otherwise.
- ★ **Reserved, gated and trap words** (renderings §6, §7) are checked by `verify`; keep them out of headings and notes too, except inside a quoted verse or when the note is about the word. If a gate stops the plain right word, that is a **gate bug**: write the right word and report the licence it needs. Never paraphrase around a gate.
- ★ **Notes state what the line, a dictionary or a text on disk carries**: no background from memory, no "Buddhism teaches", no moral judgement, no advice to the reader, nothing the line does not say. Hard words of the text (293–295, 97, 283, 294, 370) are explained from the dictionary's commentary gloss, and named as its reading.
- ★ **The Bible**: Proverbs, Psalms and Qohelet say near things. A real contact gets a **הקבלה** bullet with `[equivalent]`, `[divergence]` or `[absent]` (never `[cognate]`) and the words "מוטיב משותף": India and Israel had no contact in these texts. Print the verse first: `python3 -I tools/check_bible_quotes.py --show משלי "כה ד"`, and write
  `` `…` (משלי כה:ד) ``. Ask of each one whether your Hebrew made it. Perhaps one verse in eight has one worth a reader's time.
- At the end of each chapter read the `>` lines alone, aloud: a word heard as another word, a sentence nobody can parse, biblical idiom the Pali lacks, a tone of preaching the Pali lacks. The Pali is short, dry and exact: so is the Hebrew.

## 4. The entry
```markdown
### 21a
`Appamādo amatapadaṁ, | pamādo maccuno padaṁ;`
> השקידה – מקום האלמוות, הרשלנות – מקום המָוֶת;
- **פירוק:** `appamādo` – *appamāda* nom. sg. ("השקידה"); `amatapadaṁ` – *amatapada*, compound *amata* + *pada* ("מקום האלמוות"); …
- **תרגומים:** only a difference worth knowing.
- **הקבלה:** [equivalent] `…` (משלי …) – מוטיב משותף: …
- **הערות:** the line on its own terms: the image, the wordplay, a hard word, a variant that changes the sense (`נוסח ה־PTS: …`), what a sister collection has.
- **הערת שוליים:** (few: some thirty in the whole book) one sentence that the reader of the clean text must have.
```
`<T> skeleton D1` makes the file. Replace the `>` line and add the bullets; never touch the backticked line. A **פירוק** segment has the shape `` `form` – *lemma* grammar ("Hebrew of the line") ``, joined by `; `: tools read it, so the lemma stands between asterisks in the dictionary's form and the Hebrew equals the line's. Every content
word; a particle only where it decides something. A repeated line: `- **פירוק:** כמו ב־3a.` and only what is new. **Be brief**: a note at perhaps one line in three.
A heading `## <from>–<to>: <Hebrew heading>` before each group of verses that belong together (one verse may stand alone); headings appear in the clean text: a few plain words, no interpretation. The notation of §6.8: `( )` added, `?` uncertain, `*…*` an uncertain rendering. The base has no gaps, so `[ ]` is not used.

## 5. Look for (a coordinator's guess until you read the line; never "translate as")
- D1: 1–2 *dhammā*; 7 the wind and the tree; 9–10 two words one letter apart; 19 the cowherd. D2: 21 *pada*; 25 island or lamp (*dīpa*); 30 Indra. D3: 37 the cave; 39; 40 the pot and the city. D4: 44 who picks; 49 the bee; 54–56 scents against the wind. D5: 62 "his own"; 64–65 the spoon and the tongue; 70 the sixteenth part; 71 milk
  (*muccati* or *mucchati*); 74. D6: 80 = 145; 83 *cajanti* / *vajanti*; 85–86 the shore.
- D7: 92–93 the track of birds; **97 a verse whose every word can be heard as an insult**. D8: the frame "a thousand … better one"; 103–105; 106–108 against sacrifice. D9: 119–122. D10: 129–130 "making oneself the likeness"; 137–140 the ten; 141 the ascetics' practices; 143–144 where the verse is cut. D11: 146; 147–150 the body; **153–154
  the builder of the house** (*anibbisaṁ*; the rafters; *visaṅkhāra*). D12: 157 the watch; 160 = 380; 164 the reed that bears fruit; 166 one's own good. D13: 170; 174; 178.
- D14: 179–180 the trackless; 183–185; 188–192 the refuges; 194. D15: the frame of 197–200; 202 *kali*; 203 hunger. D16: the frame of 212–216; 209 *yoga*; 218. D17: 221–223; 227 an old saying about blame. D18: 235–238; 239 the silversmith; 240 rust; 241–243; 244–245; 252 chaff and the dice-player. D19: definitions, "not by this is one … " (who is called
  *thera*, *samaṇa*, *bhikkhu*, *muni*, and why the name fits). D20: 273; 275–276; 277–279 (*saṅkhārā*, then *dhammā*); 282; 283 forest and undergrowth; 285.
- D21: **294–295 the killed parents**; 296–301; 302; 304. D22: 306; 311; 315; 316–319. D23: 320–327 the elephant; 328–330 = the companion; 331–333. D24: 334; 338; 339; 344 out of the forest, into the forest; 345–347 the bond, the spider; 348; 352; 353; 354; 356–359. D25: 360–361; 368; 369 the boat; 370 the fives; 371; 381. D26: 383 *akataññū*; 385; 387; 388;
  389; 393–396 who is a brahmin; 398; 401; 414; 418; 423.

## 6. The commonest slips so far (check your own part for each)
(From the Upaniṣads and Round 13.) 1. *eva*, *pi*, *ca* left out, and then in every copy of a frame. 2. A participle or a present read as a past; a rule told as advice. 3. One lemma, two Hebrew words; one Hebrew word, two lemmas. 4. Plene Hebrew heard as another word. 5. Notes and headings that claim more than the line, or judge. 6. The English syntax inside the Hebrew line.
7. Words added without `( )`. 8. A guess without `?` or `*…*`.

## 7. Deliver (each part)
1. **Save each group of verses (≤ 12) to disk as soon as it is drafted**; then its English; then correct.
2. Three separate readings of your own: fidelity against the Pali; consistency (`lexmap`, the frames); the Hebrew alone.
3. `notes--D<n>.md` for the part (n = its first chapter), English: `### Key findings` (the ancient mind first, then the Bible; at most ten lines), `### Decisions`, `### Proposals` (words and strings that will recur, or rows of `renderings.md` to change, one line each).
4. `<T> verify D1 D2 …`: 0 problems but gate bugs you report; `python3 -I tools/check_bible_quotes.py <your files>`: 0.
5. Report in under 300 words: lines done, strongest findings, changed strings, gate bugs, open points, whether the English waited.
