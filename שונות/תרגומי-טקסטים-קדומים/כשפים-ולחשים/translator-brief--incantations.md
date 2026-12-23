# Translator and reviewer brief: the pre-canonical incantations (Round 12 run 6), 2026-12-23

Project `2-הקסמים-הקדומים/`, one file per theme (`annotated-<KEY>.rtl.md`), 92 short texts. Paths are relative to `כשפים-ולחשים/` unless they start with `../`; run every script from there with
`python3 -I -B incant_tools.py …`. **Never** run git or `build`, never edit a tool, `renderings.md`, the guidelines or another project: you write the annotated files, the intros and your sections of `project.md`.

## 0. Read first (all of it binds you)
1. `../translation-guidelines.md`: §1; §5.2 from its start to "Sumerian", "The Old Babylonian hymns and prayers", "Sumerian companions II", "The writings of the Hittite kings"; §6 whole (§6.7: the wisdom, everyday-voices, witchcraft,
   Old Babylonian hymns rows and **every harmonization**); §7.2.
2. `renderings.md` §1–§5, §7, §8, §10 and **§12 whole** (this project's names, words, formulas); `../הימנונות-ותפילות-אכדיים/renderings.md` §2, §5, §6; `../קולות-היום-יום/renderings.md` §3.1, §9 (project 1).
3. `2-הקסמים-הקדומים/project.md`; as a model of format and depth, two pages of `../הימנונות-ותפילות-אכדיים/3-תפילות-הסובל/annotated-MG.rtl.md`.

## 1. The data (your own reading first)
`<DATA>` is the folder the coordinator names. `KEY--source.txt`: at the top the PRECEDENTS (what the finished Akkadian corpora wrote for each lemma), then every line with SEAL's lemmas and the near-identical lines of the whole project with
their Hebrew. A lemma is a **proposal**: check form, stem, person (about one in twenty is wrong). `KEY--english.txt`: SEAL's English. ★ **Open it only after your own Hebrew of that text is saved**, then compare line by line; it guesses,
smooths and restores. Six texts have none. `src '<regex>'` shows every line of the project with a word (transliteration, folded form or lemma) and its Hebrew; `prec '<lemma>'` the older corpora; `lexmap KEY…` your lemmas ↔ Hebrew both ways.

## 2. The rules that cost earlier runs the most
- ★ **Plene and unvocalized** from the first line; vocalize only a name at its first occurrence in the file, the ★ words, and a word that reads as another word.
- ★ **Brackets:** a word whose root survives is not bracketed, whatever sign or ending is restored; a wholly restored word is bracketed whole, `[ולילה]`, never inside a Hebrew word; several in a row share one pair. Lost: `[…]`; signs that are
  there and not understood: `…`; the scribe's omission `⟨ ⟩`; a word Hebrew needs and the Akkadian lacks `( )`; an uncertain sense `*מילה*` or `מילה?`. A restoration that stands only in the English is not translated.
- ★ **One line = one Hebrew line**, in the order of its images, every word there, none added. These lines are very short (often half a clause): keep the break even when the verb comes on the next line. Small words get lost most: *-ma*, *lū*, *u*, *ina*, the suffixes, *annû*.
- ★ **Repeated strings** inside a text, between texts and in the formulas (renderings §12.3): the same Hebrew letter for letter, and the *difference* between two copies shown, not smoothed. Look at "related lines" and `src` before you write.
- ★ **Look a word up before fixing its Hebrew.** One source word = one Hebrew word through all the themes; a split only by sense, and recorded.
- **Grammar.** Preterite and perfect → past; present → present or future; stative → adjective or participle (`זועמת היא`), never a past; precative → `י…` / `אֶ…נא`; *lū* + preterite is an oath or an affirmation (`אכן`); vetitive *ē / ayy-* and *lā* + present → `אל` / `לא`.
  -*ī/-ki* a woman or a feminine disease addressed; -*ā(nim)* plural. Old Assyrian drops doubling and mimation and writes *lá, tí, ší*; vowel assimilation (*ērubū, tērub*) hides the person. Š and D stems, and **who acts on whom**, are where the English is most often free.
- **Broken grammar stays visible:** these scribes confuse genders and cases; translate what stands, with `(כך בלוח)` in the notes, not in the line.
- **Words of no language** and mangled Sumerian: `«…»` in Hebrew letters (renderings §12.3). Do not hunt for a sense the edition does not see.
- **A gate that stops the plain right word is a gate bug:** write the plain word and report it with the licence it needs. Never paraphrase around a gate.
- ★ **Notes state what the line, a dictionary or a text on disk carries.** No medical or ritual "facts" from memory, no claims about "the ancient belief", no scholar quoted from memory (only SEAL's English is on disk), no verdict on the people. A guess is named as a guess.
- ★ **The Bible:** only real contacts, tagged, worded as a shared motif unless there is reason for more. Print every verse before quoting it: `python3 -I ../tools/check_bible_quotes.py --show תהלים "קלט יג"`; write `` `…` (תהלים קלט:יג) ``. Reserved words stay out of the
  headings, intros and notes too, except inside a quoted verse.
- **Hebrew that reads as another word:** at the end read `heb KEY` alone, aloud. Known: `דמו`, `גולה`, `אולי`, `שכן`, `אלי`, `אלה`, `אנו`, `אט`, `חלב`, `מעבר`, `ציר`, `עברה`, `הרה`, `הבא`, `שב`, `שם`, `אל`.

## 3. The entry
```markdown
### DG1.4
`the line: never touch it`
> העברית
- **פירוק:** `form` – *lemma* stem, tense, person ("Hebrew"); `form` – *lemma* … ("Hebrew")
- **תרגומים:** SEAL: "…" – only where it differs or decides something.
- **הקבלה:** [equivalent] `…` (איוב י:יא) – …
- **הערות:** the line on its own terms: the image, the body, the animal, the god; the rendering decision.
- **הערת שוליים:** (few) one sentence the clean translation should carry.
```
**פירוק** segments are joined by `; `, the lemma in `*…*`, the Hebrew in quotes = the word in the `>` line (`lexmap` reads them). **Be brief:** a plain line needs only its פירוק; a repeated line "כמו ב־DG1.4" and what is new.
Each text's heading: replace `[כותרת]` by a short Hebrew title that says what the text does (`## DG1: כלב ארוך רגליים (AMD 1, 243 (fig. 1))`), and the sub-heading comment by one line: period and place only as SEAL gives them, what kind of text
(`<!-- תת־כותרת: בבלית קדומה · קסם נגד נשיכת כלב, עם הוראות -->`). Under it, in the annotated file only, a short paragraph (2–5 lines) on the text on its own terms: who speaks, to whom, what is done, how it is built, what is lost.
The file's header (replace the bare title): `# … – תרגום מוער`, then **נוסח הבסיס**, **סימנים**, **על הקסמים האלה**, **שמות**; `---`. The introduction of the clean translation: `translation--intro-<KEY>.rtl.md`, 4–8 lines of Hebrew, no heading: what these texts fear, how they work, what is lost. No claim the lines do not carry.

## 4. Deliver (each part)
1. **Save each text to disk as soon as it is drafted.** A stop can come at any time.
2. Three separate readings of your own: fidelity against the Akkadian; consistency (`lexmap`, `formulas`, the "different Hebrew" notes of `verify`); the Hebrew alone.
3. In `project.md`, under the existing headings, one block per part (`### Part 1 (BR, BB, LM)`): **Decisions**; **Proposals** (fixed strings byte for byte, lemma → Hebrew, new names, gate bugs, SEAL's slips); **Key findings** (the ancient mind first, then the Bible; at most ten lines).
4. `verify KEY` 0 problems but the gate bugs you report; `python3 -I ../tools/check_bible_quotes.py <your files>` 0.
5. Reply in under 300 words: texts and lines done, strongest findings, gate bugs, open points.

## 5. For the reviewer
You did not draft these texts. Read §0–§3.
- **Pass 0, blind:** from `<DATA>/KEY--for-blind.txt` (lines and lemmas only, no Hebrew; do not open `KEY--source.txt` yet, nor `src`), before you open any annotated file, `project.md` or the English, write your own reading of every line to `<DATA>/KEY--blind.txt`: `label | literal rendering | who acts, on whom; tense, mood, person; doubts`. Save text by text. Then open our Hebrew and compare line
  by line: each difference is our mistake, yours, or an open point. **Say in the report whether the order was kept, and for which lines.**
- **Pass 1, fidelity** (every word, brackets, person, stem, tense; the English last), **pass 2, consistency** (`lexmap` over all the keys, `src`, `formulas`, the tables of §12; one lemma with two Hebrews, one Hebrew for two lemmas), **pass 3, the Hebrew and the apparatus** (first `heb KEY` alone; then headings,
  notes, intros: claims the lines do not carry, facts from memory, reserved words, wrong tags, SEAL misquoted). Three separate readings.
- Fix in place, the `>` line and its bullets together, by exact-string edits. In `project.md` under `## Review`: whether pass 0 was blind; the number of `>` lines changed **per pass**; at most fifteen notable changes (`label: before → after`, why); open points. `verify KEY` 0; quotes 0. Reply in under 300 words with **the list of the commonest slips**.

## 6. The commonest slips so far
- **Known in advance:** the translators report that some hard lines were changed to follow SEAL's English without saying so (WM2.12, WM3.9–14, WM5.1–3, WM6.19–21, FH2.29–31, FH3.2–7, FH5.16'–17'); check that the line rests on the Akkadian, mark a guess, and credit SEAL in **תרגומים**. Some glosses
  (*talīmu*, *lêmu* …) come from memory: name them as our reading unless a finished corpus (`prec`) or SEAL's lemma carries them.
- **R1 (BR, BB, LM, EE; 17 of 492 lines, about 25 notes):** 1. Notes and intros that say more than the line: motives, "died", "sent her", several texts run into one story. 2. An imperative that reads as a past after a run of pasts (`מַחֲצוּ`, `מַלְּאוּ`: vocalize).
  3. A singular stative given to a plural noun, or a plural read as singular. 4. A broken case blamed on the scribe where another parsing fits. 5. A Š shown as a plain active; Gt and Gtn mislabelled; a Gtn not doubled. 6. Plene words that read as others (`שערה`, `תעלה`). 7. SEAL quoted without its name, or its italics (= uncertain) not said.
- **R2 (DG, SC, SN, WM, FH; 26 of 414 lines):** 1. SEAL followed without credit, its guesses unstarred. 2. Notes and intros that say more than the line, or merge several texts. 3. Imperatives that read as pasts (`אִמְרוּ`, `הַכְנִיסוּ`). 4. Plene words that read as others (`האורח`, `לבנה`, `עיר`, `רעה`, `את`).
  5. A small word added without `( )` (`זאת`, `אל`, `בעל`). 6. SEAL's lemma trusted over the form (*nāšikam* "biter", not *nišku* "bite"). 7. Wrong stem labels (D for G, perfect for preterite). 8. The reserved `אלוהיו` in notes.
- **R3 (GA, DS; 25 of 492 lines):** 1. SEAL followed against the form (a vocative for an accusative, an imperative for a stative, a singular for a plural). 2. Guesses without an asterisk. 3. Notes, headings and intros that say more than the line. 4. A preposition or suffix added without `( )`. 5. Plene words that read as others (`ראו`, `שתה`, `לך`, `ילדת`).
  6. One lemma with two Hebrews (*lêmu*), one Hebrew for two lemmas (`תאום`).
- (From earlier runs: a second Hebrew for one lemma; the last word of a line dropped; active read as passive; the wrong noun bracketed; guesses without an asterisk; plene words that read as another word; notes that say more than the line.)
