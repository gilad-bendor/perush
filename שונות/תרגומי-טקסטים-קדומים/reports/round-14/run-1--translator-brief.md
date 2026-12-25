# Translator brief: Round 14 run 1, papyrus Ebers (2026-12-25)

`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/חכמה-ובריאה-במצרים`, `<P>` = `<C>/33-פפירוס-אברס`, `<DATA>` = `/tmp/claude-0/s/668478090671/scratchpad/data`. Run every script from `<C>` with `export LC_ALL=C.UTF-8; python3 -I -B egypt_tools.py …`.
**Never** run git, start a sub-agent, edit a tool, a table, `renderings.md`, the guidelines, a generated file or a key that is not yours. Never ask questions: decide, record, go on.

Two thirds of the papyrus (titles, drug lists, instructions) are already filled from fixed tables: the entries with the bullet `- **מן הטבלה.**`. **Your work is the entries whose line is `> …`**: the incantations, the cases, the treatise, the remarks between the recipes.

## 0. Read first
1. `<R>/translation-guidelines.md`: §1; in §5.2 the ★ rules, "Papyrus Bremner-Rhind", "The Egyptian songs and hymns", "The Late Egyptian tales"; §6.1–§6.6; in §6.7 the Egyptian entries; §6.8; §7.2.
2. `<C>/translator-brief--egyptian.md` §3, §4, §9, §14. `<C>/renderings.md`: §2, §3, §4, §5, §6, and **§19 whole** (a draft where it says so). For a word: `lexmap <tla id>`, `lex '<regex>'`, `grep '<Hebrew regex>'`.
3. The format in one finished file: `32-מכתבו-של-חורי/annotated-HO1.rtl.md`, entries 1.1–3.8.
4. Your key whole in the Egyptian (`<DATA>/<KEY>--source.txt`) before its first line: the composed entries stand there in one line with their Hebrew, so that you see the recipe your sentence belongs to.

## 1. Your own reading first
- `<DATA>/<KEY>--source.txt`: every word with lemma id, morphology and the TLA's German gloss (an aid, not a translation), and after `→` the Hebrew this corpus already gave the lemma. **One lemma = one Hebrew word:** follow the precedent and §19.3, or record the reason.
- `<DATA>/<KEY>--modern.txt`: the TLA's German, and the current edition (SAE: Popko's German, Sinclair's English). ★ **Open it only after your own Hebrew of the whole section (`##`) is saved to disk.** Then compare sentence by sentence. Check its negations, tenses, "soll", "möge", additions in ( ) and identifications against the forms. **Where your line follows it on a point you could not decide yourself, say so in the bullet** (`לפי פופקו`).
- Popko's notes on hard places: `<R>/sources/SAE--Science-in-Ancient-Egypt/Papyrus-Ebers/ebers-de--Popko.txt` (search by a word of the transliteration), also only after drafting. You may cite them exactly, as Popko (SAE). No other translation or commentary is on disk: never quote or credit one from memory.

## 2. The rules
- ★ **Draft unvocalized, plene.** Vocalize the ★ words, transcribed names, and a word that would be read as another word.
- ★ **Every content word, none added, in the order of its images.** `( )` = what you added; `*…*` a translation you are not sure of; `…?` written but not understood; `⟨ ⟩` a whole word the scribe left out. A sentence that is cut into two entries keeps its break.
- ★ **The body as plainly as the papyrus tells it:** neither softened nor sharpened. **No modern diagnosis**, no "symptom", "patient", "infection"; what the papyrus calls an illness gets its name by §19.2.
- ★ **Tense, mood, voice:** *sḏm.ḫr=k* `תעשה`; *sḏm.jn=k* `אז תעשה`; *jr sḏm=f* `אם`; *jr m-ḫt / r-sꜣ* `לאחר ש`; a stative is a state; a passive has no doer; *sḏm.n=f* past; *n sḏm.n=f* "does not / cannot"; a prohibition sounds like one; a wish (`יהי`) like a wish. Who speaks (the healer, the sick man, a god), to whom, about whom.
- ★ **Repeated strings:** read all copies of a frame before fixing it (`lex`), then copy it letter for letter. The parallel cases (191 = 194, 192 = 195) are the same Hebrew wherever the Egyptian is the same; a difference in the Egyptian is shown.
- ★ **Glosses and definitions** (the treatise, 855; the cases): the quoted word and its explanation use the same Hebrew word as the place it explains.
- ★ **Reserved words** are checked by `verify`; keep them out of notes and headings too, unless the note compares. If a gate stops the plain right word, write the plain word and report the gate.
- ★ **Notes state what the line, the lemma's gloss or a text on disk carries.** No background facts from memory (which god does what in myth, what "Egyptian medicine believed", dates), no praise, no judgement of efficacy, no "already then they knew". Few notes and short; the line must stand without them.
- ★ **Print every verse before quoting it:** `python3 -I <R>/tools/check_bible_quotes.py --show "מלכים ב" "כ ז"`; write `` `…` (מלכים ב כ:ז) ``. Only real contacts of this very line, as a shared motif; tags [equivalent] / [divergence] / [absent]; [cognate] only for an Egyptian loanword already in §5 / §6. A composed entry may get a `הקבלה` or `הערות` bullet under its marker line; its Hebrew is not yours to change (report it).
- **Hebrew heard as another word:** read your `>` lines alone at the end of every section.

## 3. The entry
```markdown
### 188.2
`jr ḫꜣi̯ =k s …`          (already filled: do not touch)
> העברית
- **פירוק:** `form` – *lemma* "gloss in Hebrew", the form where it decides ("the Hebrew of the line"); `form` – … ("…")
- **תרגומים:** פופקו: „…" – only where it differs or decides something.
- **הקבלה:** …
- **הערות:** …
- **הערת שוליים:** (few) one sentence the clean translation should carry.
```
פירוק: segments `` `form` – … ("Hebrew") `` joined by `; `; every content word; the Hebrew in quotes equals the word in the line.

## 4. Working order
Section by section: read → write your lines and פירוק into the file at once (the section saved before the next; a small script that replaces `> …` under a label is the safest way) → open the modern file for that section → correct, bullets → next. At the end of the key: `verify <KEY>` (0 problems of yours), the `>` lines read aloud alone, `check_bible_quotes.py` on the file. Remove the line `טרם תורגם: …` from the file's head when no `…` line is left (a line whose Egyptian is lost keeps `…`: then write what is lost).

## 5. Report (your last message; the coordinator reads only this)
Under 600 words, English: entries done; **Proposals**: lemma (tla id) → Hebrew, the fixed strings you fixed (exact Hebrew); mistakes you see in composed entries or tables (label, now, better, why); gate bugs with the licence needed; places where you followed the edition; the doubtful places; the finds (Bible contacts and the text's own) with labels. Write the same, complete, to `<P>/proposals-<KEY>.md`.

## 6. For the later translators
- Translator 1 (EB1–EB3) fixed the frames and some 230 lemmas: read `<C>/renderings.md` §19.6 and `<P>/proposals-EB1.md`, `-EB2.md`, `-EB3.md` whole before your first line; they bind you. Read his running entries of the keys nearest yours in kind (EB3 188–207 for the cases, EB1 1–3 and EB2 131 for the incantations).
- His one slip in the working order: for some recipes he opened the modern file before his own Hebrew was saved. Save first.
