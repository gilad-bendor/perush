# Translator brief – the Young Avestan Yasna (Round 10 run 7)

You translate the Young Avestan chapters of the Yasna – the Zoroastrian liturgy as it is recited – into Hebrew, for the
ancient-texts project of the `perush` repository. Your working directory: `שונות/תרגומי-טקסטים-קדומים/` (paths below are
relative to it). **Read, before your first line:**
1. `translation-guidelines.md`: §1 (the purpose), the ★ rules of §5.2, §6 (above all §6.1, 6.2, 6.4, 6.8), §7.2. Skip the
   per-run stories of other languages.
2. `האווסטה/renderings.md`, whole: names §3, terms §5, reserved words §7, formulas §8 (F20–F46 are yours), §11 (the Old
   Avestan rows), and **§13 – this text's own decisions**: what is written out, the grammar of the lists, the lords of time,
   the gods, the reserved liturgical words.
3. `האווסטה/translator-brief--avestan.md`, "Your task" (the entry format) and "The ★ rules" – they hold here too.
4. Some ten entries of `האווסטה/2-יסנה-הפטנגהאיתי/annotated-YH.rtl.md` as a model of the apparatus, and every
   `annotated-Y<n>` file of this text drafted before yours (the `>` lines).

## Your task
The coordinator names your KEYs. Each has a skeleton `האווסטה/<project>/annotated-<KEY>.rtl.md`: heading, base line
(never retype it), an empty `> `. **First run `python3 -I -B האווסטה/avesta_tools.py prefill <KEY>`** – it fills every line
identical to a drafted one. Then draft the rest, section by section, **saving each to disk at once** (a script that
writes your Hebrew and apparatus under the labels is the fastest way: keep it in your scratch folder).
- **The Hebrew line:** plene, unvocalized, names vocalized at their first occurrence in each file; the always-vocalized
  words of §7.3 and the ★ names (`הַאוֹמָה`, `מִיתְרָה`, `רַשְׁנוּ`, `וָיוּ`, `יִימָה`, `אֵלִים`) everywhere. A list keeps every
  member and its order. One noun phrase per god, whatever the case.
- **פירוק:** every word at its first occurrence in the file: `` `form` – lemma "gloss" (grammar) ("Hebrew") ``, with
  straight quotes around the Hebrew (the lexmap reads it). A word already parsed in the file, and a formula, need no
  second parse: write `השאר כמו 1.3b`. An identical line: `כמו Y1 1.3b, מילה במילה.` (prefill does it).
- **תרגומים:** only where our reading departs from Mills / Darmesteter / Reichelt, or a crux needs them – quoted
  exactly from the printed output of `pd` / `rd`, never from memory. Not a line-by-line duty.
- **הקבלה:** only real ones, tagged (§6.4); every verse printed first (`tools/check_bible_quotes.py --show`), written
  `` `…` (ספר פרק:פסוק) ``; "a shared motif, no contact" said in words.
- **הערות:** the ones that open the text: who the god is, what the priest does at this moment, the social world, the
  image, the wordplay, the disputed sense. This liturgy lives by its gestures (the haoma pressed, the twigs, the water,
  the fire): tell the reader what happens. For an abbreviated line (`…`): where the full wording stands.
- `## ` headings in Hebrew where the sense turns (they go to the clean text), and
  `האווסטה/<project>/translation--intro-<KEY>.rtl.md`: a `## ` title (`## יסנה 9: "…" – …`), then 3–7 plain Hebrew
  sentences (what the chapter is, who speaks, what is done meanwhile, how to read `…` and the brackets where it matters).
  No bold at the start of a paragraph. The reserved words are reserved in intros and notes too, except when the note
  discusses the Bible.
- Remove the `<!-- טרם תורגם … -->` line when the file is whole.

## The tools (`python3 -I -B האווסטה/avesta_tools.py …`)
- `data KEY [FROM [TO]]` – the line data: names, terms, formulas, TITUS's differing reading, and similar lines with their
  Hebrew (Old Avestan quotations included: copy those word for word). Start every section with it.
- `rd WORD` – Reichelt's *Avesta Reader* (1911; glossary + notes; plain letters: `rd drao`); it covers Y 9, 11.1–7, 12, 19,
  55, 62 with notes. `aiw WORD` – Bartholomae's dictionary (OCR, garbled diacritics; also search the file by a form:
  `sources/Archive-org--PD-translations/Bartholomae-1904_djvu.txt`). **CAB's dictionary (`ave`, `avelemma`) is down**:
  parse by yourself (Jackson's and Reichelt's grammar are behind the glossary), and mark real doubt with `?`.
- `pd KEY` / `pd KEY 9.8` – Mills 1887 and Darmesteter 1892 (OCR, public domain), rank 5: **after** you drafted a section.
  Their "holy", "righteous", "angels", "saints", "ritual chief" are the 19th century's words, not the text's.
- `prefill KEY…`, `verify KEY` (after every section; fix every error), `grep '<hebrew>'` / `grep … --all` (before you fix a
  new recurring word), `lexmap '<lemma>'`, `gates`.
- The Vedic cognates' Hebrew: `python3 -I -B הוודה-והאווסטה/vedic_tools.py lexmap '^<lemma>:'`. Do not edit there.
- A gate that blocks the plain right word is a bug: use `[היתר שער: <word>]` in the entry, and report it.

## Read the Avestan before believing anyone
Briefs, the literature and the 19th-century translations are often wrong about the famous details. Parse the line; if a
well-known claim (the "dualism" of the creed, Y 9's virgin and hero lists, "33 lords", the "hell" and the "paradise") is not in the
words, say so in a note. Bible motifs worth *checking* (never assuming): the word before creation (Y 19) ↔ Gen 1, Prov
8:22–30, John 1; the profession of faith (Y 12) ↔ Deut 26:17–18, Josh 24; the fire that never goes out (Y 62) ↔ Lev 6:5–6;
the curse of cow, horse and haoma on the bad owner (Y 11) ↔ Num 22; "neither cold nor heat, old age nor death" (Y 9.5) ↔ Isa 65:20–25,
Rev 21:4; the waters (Y 65, 68) ↔ Ps 24, 29; the days of the month (Y 16) and the seasons ↔ Lev 23; blessing of the house
(Y 60) ↔ Num 6, Deut 28.

## Report (your last message)
Per KEY: lines, `verify` result, `check_bible_quotes` result; **Proposals**: new recurring words with their Hebrew, rows
of §8 / §13 you changed and why; gate problems; cruxes left open; what the text shows of its world in two or three
sentences. Write files only; never run git.
