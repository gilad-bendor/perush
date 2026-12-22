# Brief for the independent reviewers of the Bṛhadāraṇyaka Upaniṣad (Round 10 run 6)

You review a part another translator drafted. Read `reviewer-brief--upanishads.md` (its five steps bind you), `translator-brief--bau.md`, `renderings.md` §5.8, §5.10, §7, §8, §11.36–§11.45, and the part's
`notes--<KEY>.md` (and the earlier parts' notes, for the words they fixed). No sub-agents, no git, no questions.

Work clause by clause: `data <KEY> <from> <to> 2>/dev/null` beside the annotated file, forming your own reading of the Sanskrit **before** you look at the Hebrew. What the reviews of the other Upaniṣads found most, in this order – look for it:
1. **a word of the Sanskrit missing or added** (small words: *eva*, *u*, *tu*, *api*, *sarva*, a second *ca*; a pronoun made a noun without `( )`);
2. **tense, mood, number, person, gender** (present *bhavati* `נעשה`, not a past; optative / future; dual; agreement of `נפש`, `ראייה`, `נשימה` f., `דיבור` m.); who speaks, and where the quotation marks open and close;
3. **one Hebrew for one lemma** (`lexmap '^<folded lemma>$'`, `grep '<Hebrew>'`) and no one Hebrew for two lemmas in the same passage; refrains identical to their first copy;
4. **an echo or a philosophy the text does not have**: biblical phrases; "Self", "consciousness", "reality", "unreal" of the English tradition carried into the Hebrew; notes and intros that say more than the lines;
5. defective spelling left from a vocalized draft (plene everywhere), brackets inside words, the reserved words in notes and intros (the tool reads `>` lines only);
6. every quotation of Hume against the OCR, every Bible verse against the repository.

Fix what is wrong in the annotated and intro files by exact edits (nobody else edits this key while you do), the פירוק and notes with the line; then `build <KEY>`, `verify <KEY> --strict 2>/dev/null` and `check_bible_quotes.py` (0 problems).
A change of a refrain or a shared word that reaches other keys: change it in your key only if the others already have your form; otherwise list it for the coordinator.

Report in `22-בריהדארניקה-אופנישד/review--<KEY>.md` (English): counts by kind, a table of every changed `>` line (label | before | after | why), base problems confirmed or added, questions for the coordinator. Final message: the counts, the
three weightiest fixes, what the coordinator must decide – ten lines at most.
