# Translator brief: Round 14 run 5 (Bīt mēseri, Marduk's Address to the Demons, the akītu ritual), 2026-12-25

`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<K>` = `<R>/כשפים-ולחשים`, `<DATA>` = `/tmp/claude-0/s/179731965073/scratchpad/data`. Scripts: `cd <K>; export LC_ALL=C.UTF-8; python3 -I -B incant_tools.py …`. Use absolute paths; keep a command under a minute.
**Never** run git, `build`, start a sub-agent, edit a tool, `renderings.md`, the guidelines or another project. Never ask questions: decide, record, go on. You write `annotated-<KEY>.rtl.md`, `translation--head.rtl.md`, `translation--intro-<KEY>.rtl.md` and your block in `project.md`.

| Key | Project | Lines | What it is |
|---|---|---|---|
| BM | `3-בית-מסרי` | 297 in 15 texts | the script of a night rite that guards a sick man's house: incantations over figures, the seven sages, the instructions |
| MA | `4-פניית-מרדוך-לשדים` | 245 | one long incantation: the god speaks, then a litany of what demons do, then the expulsion |
| AK | `5-טקס-האכיתו` | 340 | the temple ritual of Babylon for days 2–5 of the first month: instructions and prayers |

## 0. Read first
1. `<R>/translation-guidelines.md`: §1; §5.2 from its start to "Sumerian", then "The Old Babylonian hymns and prayers", "The Standard Babylonian hymns and prayers", "The pre-canonical Akkadian incantations", "Akkadian wisdom and humour", "The Late Egyptian tales"; §6.1–§6.6, §6.8, §7.2; in §6.7 the witchcraft, hymns and wisdom rows and every harmonization.
2. `<K>/renderings.md`: §0–§8, §10, §12, and **§13 whole**. `../הימנונות-ותפילות-אכדיים/renderings.md` §2, §4, §7.
3. The format: `2-הקסמים-הקדומים/annotated-DS.rtl.md`, the head and two texts. Then your key whole in `<DATA>/<KEY>--source.txt`, before its first line.

## 1. Your own reading first
- `<DATA>/<KEY>--source.txt`: every line, its lemmas where the edition has them (a **proposal**: check form, stem, person), for BM the tablets behind our composite, and near-identical lines of the finished corpora with their Hebrew. `--precedents.txt`: what the corpora wrote for each lemma. `prec '<lemma>'` and `src '<regex>'` look further.
- `<DATA>/<KEY>--modern.txt`: the modern translations. ★ **Open it only after your own Hebrew of the whole text or section is saved to disk**, then compare line by line; it guesses, smooths and restores. **Where your line follows it on a point you could not decide, say so in the bullet.** Most of BM has none: there your reading is the only one.
- `<R>/sources/eBL/Marduks-Address-SB/reading-edition.md` (eBL's notes, variants) counts as modern too.

## 2. The rules that cost earlier runs the most
- ★ **Plene and unvocalized** from the first line; vocalize names at their first occurrence, the ★ words, and a word that reads as another word.
- ★ **Every content word, none added, in the order of its images; one entry = one Hebrew line.** Small words get lost most (*-ma*, *lū*, *u*, *ina*, suffixes, *annû*).
- ★ **Brackets:** a word whose root survives is not bracketed, whatever sign is restored; a wholly restored word is bracketed whole, never inside a Hebrew word; several in a row share one pair. Lost: `[…]`; written but not understood: `…`; the scribe's omission `⟨ ⟩`; added for Hebrew `( )`; an unsure sense `*מילה*` or `מילה?`.
- ★ **Repeated strings** and litanies: read all copies first, fix one string with a slot, copy it letter for letter; the difference between two copies is shown. §13.3 has drafts: revise at the first copy, with a reason.
- ★ **One source word = one Hebrew word**, through the three projects; look it up before you fix it; a split only by sense, recorded.
- ★ **Grammar.** Preterite and perfect → past; present → future in instructions, present or future elsewhere; stative → adjective or participle, never a past; precative → `י…`; vetitive and *lā* + present → `אל` / `לא`; Gtn, Št, D, N: say what the stem does. **Who acts on whom, who speaks to whom, singular or plural "you".**
- ★ **Bilinguals** (`Sumerian ‖ Akkadian`): translate the Akkadian; say in the **הערות** where the Sumerian says something else; where the Akkadian is lost, `{שומרית: …}`; lines that are only Sumerian take `{שומרית: …}` round the whole. In AK the Sumerian lines of the prayers are followed by Akkadian lines that often do not translate them: each its own entry.
- **Logograms** are read as Akkadian (KEŠ₂ *rakāsu*, ŠID *manû*, GUB *uzuzzu*, NU *ṣalmu*, IGI *pānu* / *maḫru*); say the reading in the פירוק. A form of address in instructions is "you" (sg.), the exorcist; in AK the priest is "he".
- ★ **Reserved words** (§8, §12.4, §13.4) are checked by `verify`; keep them out of notes, headings and intros too, except inside a quoted verse. If a gate stops the plain right word, write the plain word and report the gate.
- ★ **Notes state what the line, the lemma's gloss or a text on disk carries.** No facts from memory (what a festival meant, what a god does in myth, dates), no scholar quoted from memory, no verdict on the people. Few notes, short; the line must stand without them.
- ★ **The famous details** (the sages, the king's cheek and tears, the sheep, Enūma eliš): the line says what the tablet says, no more. If a commonplace of the literature is not in the text, a short note may say so.
- ★ **Print every verse before quoting it:** `python3 -I <R>/tools/check_bible_quotes.py --show ויקרא "טז טז"`; write `` `…` (ויקרא טז:טז) ``. Only real contacts of this very line, tagged ([cognate] only for a shared root with a shared sense), as a shared motif unless there is reason for more. Ask of each [equivalent] whether our Hebrew made it.
- **Hebrew that reads as another word:** at the end of every text read `heb <KEY>` alone.

## 3. The entry
```markdown
### MA.12
`…`                              (filled: never touch it)
> העברית
- **פירוק:** `form` – *lemma* stem, tense, person ("Hebrew"); `form` – … ("Hebrew")
- **תרגומים:** eBL: "…" – only where it differs or decides something.
- **הקבלה:** [cognate] `…` (ויקרא טז:טז) – …
- **הערות:** the line on its own terms; the rendering decision.
- **הערת שוליים:** (few) one sentence the clean translation should carry.
```
פירוק segments are joined by `; `, the lemma in `*…*`, the Hebrew in quotes = the word in the line. **Be brief:** a plain line needs only its פירוק, a line of a litany only its new words ("כמו ב־MA.8'").
Headings: replace `## BM5: [כותרת]` by a short Hebrew title that says no more than the text, and `<!-- תת־כותרת: … -->` by one line (what kind of text; what is lost). In MA and AK cut the text into sections with `## MA: …` headings of your own, each followed by its `<!-- תת־כותרת: … -->` line (AK: by days and acts). Under a heading, in the annotated file only, 2–4 lines: who speaks, to whom, what is done, what is lost.
The file's head: `# … – תרגום מוער`, then **נוסח הבסיס**, **סימנים**, **על הטקסט**, **שמות**; `---`. The clean translation: `translation--head.rtl.md` opens with `# <title>`, then 6–12 lines: what it is, the tablets and their date as the data gives them, how the base was made and what is left out, the signs; `translation--intro-<KEY>.rtl.md` 4–8 lines more, no heading. No claim the lines do not carry.

## 4. Order of work and delivery
Text by text: read → write lines and פירוק into the file at once (saved before the next text) → open the modern file for that text → correct, bullets → next. A stop can come at any time. Then three separate readings of your own (fidelity; consistency with `lexmap <KEY>` and `formulas`; the Hebrew alone), `verify <KEY>` (0 problems of yours), `python3 -I <R>/tools/check_bible_quotes.py <your files>` (0).
In `project.md`, `### Part <n> (<KEY>)` under **Decisions**, **Proposals** (fixed strings byte for byte; lemma → Hebrew; names; gate bugs with the licence they need; slips of the edition) and **Key findings** (the ancient mind first, then the Bible; at most ten lines).
Report in under 400 words: entries done; whether the modern file was opened only after your own Hebrew, and where not; gate bugs; places where you followed the edition; the doubtful places; the finds.
