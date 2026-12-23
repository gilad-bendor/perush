# Translator brief: Inana's hymns and songs (Round 11 run 2, 2026-12-22; adapted from the Sumerian myths' brief)

The coordinator's prompt says which texts are yours. Paths are relative to `הימנוני-אינאנה-ושיריה/`; the folder root is
`..`. Run every script with `python3 -I -B`.

## 0. Read first (binding, in this order)
1. `../translation-guidelines.md`: §1, §2.3, §3, all of §5.2 "Drafting" to "Sumerian" and "Organizing a run", §6 (whole;
   in §6.7 the Sumerian rows and the harmonizations), §7.2.
2. `corpus.md`; `renderings.md` (whole: names, Emesal, fixed strings, key terms, gates; §5 = the translators before you);
   `../קנון-בית-הטבלה/renderings.md` (whole: it binds this corpus).
3. Your project's `project.md`, and the drafted annotated files of this corpus (header + the lines yours share).
4. **Each of your texts in full before its first line**: `inana_tools.py lines KEY FIRST LAST` (ETCSL + its lemmas; no ORACC
   morphology: parse every verbal chain yourself and say "ניתוח שלנו" where a reading depends on it). ETCSL's English
   (`tr`) only **after** your own reading.

## 1. The rules (guidelines §5.2 ★, in short)
- ★ Draft **unvocalized, plene**, from the first line; vocalize only names at their first occurrence in each text, the ★
  names and traps always, and ambiguous words.
- ★ Never retype the backticked line. Replace `> טרם תורגם` with your Hebrew and add the bullets. One Sumerian line = one
  Hebrew line, in the order of its images.
- ★ **Brackets** (§6.8) – the commonest fault of a fast draft. `[ ]` marks a whole restored *word*, never part of one:
  - `[nu-u₈]-⸢gig⸣ an-ta e₃-a-ra` (a sign restored, the word is sure) → `לנוגיג היוצאת מלמעלה`, no bracket;
  - `ki aĝ₂-[ĝu₁₀]`, `mu-un-ši-[bar]` with a clear stem (an ending or a prefix restored) → no bracket;
  - `[silim-ma] ga-na-ab-be₂-en` (a whole word restored) → `["שלום!"] אומר לה`;
  - `mu-un-[ĝen]` (the stem itself restored) → the whole Hebrew verb bracketed, `[הלך]`;
  - never `ה[בית]`, `[א]הוב`, `שלו[ם]`; a lost word or a few signs `[…]`; an unread written sign (X) `…`; ⸢ ⸣ is not marked.
- ★ **Print every Bible verse before quoting it** (`python3 -I ../tools/check_bible_quotes.py --show "שיר השירים" "ד יא"`); quote
  it `` `…` (שיר השירים ד:יא) ``, with the book's name; then run the checker on your files.
- ★ **Reserved words** (`renderings.md` §4): `verify KEY` checks the `>` lines; you keep them out of intros and notes too
  (except inside a quoted verse or where the note is about the word). A paraphrase "because the gate forbids" is a gate
  bug: write the plain word and report it.
- ★ **Fix every refrain and repeated passage at its first copy**, copy it letter for letter (brackets follow each copy), and
  list it in your Proposals. Look for it in the transliteration (`rel`, `../tools/sumerian_workbench.py conc '<regex>'`).
- ★ **Look a word up before fixing its Hebrew**: `inana_tools.py src '<Sumerian word>'` (how the whole folder rendered it), `rel
  KEY FROM TO` (near-identical lines), `grep all '<Hebrew>'`. One source word = one Hebrew word.
- ★ **Read the transliteration before believing anyone** – ETCSL's English, the literature's famous paraphrase, this brief.
  Check every tense, negation, modal prefix, copula and pronoun. Narrative *marû* → participle by default; *ḫe₂-* is not
  always a wish; *na-* + *ḫamṭu* is affirmative unless the context needs the negation; *nu-* `לֹא`, *ga-* / Emesal *da-*
  cohortative; *bara-* `בַּל`; "X-me-en / -ĝen" = `X אני`, `X את`, `X אתה`.
- **Who speaks?** Sumerian marks neither gender nor speaker; ETCSL's quotation marks are its interpretation. Decide from the
  dialect (Emesal = Inana or a woman; but a song may mix), the vocatives and the sense; Hebrew then has to choose a gender.
  Say in **הערות** at each change of voice who speaks and how sure it is; put the speeches in quotation marks.
- **Sexual imagery:** the line says what the Sumerian says, in the plain word of `renderings.md` §4, neither softened nor
  heightened; the note says in one plain sentence what the image is. No euphemism the text lacks, no wink it lacks.
- **Famous claims are claims:** "sacred marriage" (what exactly does the line say, who does what?), Enheduana's authorship
  (what does the colophon say; the Temple Hymns also hold a hymn for Šulgi's temple), "male prostitutes", "the first love
  songs". Say what the tablet has, and name the claim as the literature's.
- **Variants** in the backticked line (`(*1 ms. has instead:* …)`): translate the main line; the variant in **פירוק** or **הערות**.
  **Akkadian glosses** (`(gloss: …)`): read them – an ancient reader's understanding of the word – and give them in the
  **פירוק**; they are not part of the line. ETCSL's catalogue notes are mentioned once in the header.

## 2. The annotated entry (guidelines §7.2)
Header of the file (Hebrew): `# <title> – תרגום מוער`, then paragraphs **נוסח הבסיס**, **סימנים**, **תרגומים להשוואה**, **תגי הקבלה**, a paragraph
on the text on its own terms (who sings, to whom, when), **הדוברים**, **מלים שמורות**, **שמות**; `---`; then sections `## <from>–<to>: <Hebrew
heading>`, each right before its first entry. For the short songs keep the header to what is particular to the song (the
shared conventions stand in `project.md`).
```markdown
### 21
`the ETCSL line, as in the skeleton`
> העברית
- **פירוק:** `form` – lemma "gloss", the verbal chain, cases ("Hebrew"); `form` – … ("Hebrew")
- **תרגומים:** ETCSL: "…" – only where it differs or decides something.
- **הקבלה:** [equivalent] `…` (שיר השירים ב:ו) – … (only real contacts; say if a shared motif or a possible source)
- **הערות:** the line on its own terms – the image, the rite, the household, the wordplay; the rendering decisions.
- **הערת שוליים:** (optional; few) one sentence for the clean translation.
```
A repeated line needs only a short **פירוק** ("כמו בשורה 13") and what is new. The **פירוק** segments keep the shape `` `form` – lemma …
("Hebrew") `` separated by `; ` (`lexmap` reads them). Never open a header paragraph with bold text other than the labels.

Also write `<project>/translation--intro-<KEY>.rtl.md` for each text: `# <Hebrew title>` and a short Hebrew introduction (what it is, who
sings, date and manuscripts as ETCSL has them, the edition; brackets only if damaged) – no bold-opened paragraph, no
claim the lines do not carry. For the songs: 3–8 lines each.

## 3. The Bible
The apparatus records where the texts meet it, always as what it is: Israel knew Ishtar's cult (Jer 7, 44; Ezek 8:14 for
Tammuz), so for the evening star, the cakes and Dumuzid a historical contact is possible; the love songs and the Song of
Songs share a repertoire (sister / bride, honey under the tongue, the garden, the door, the hair like a palm), a shared
motif or a common Near Eastern tradition, not a quotation. Expected: DI ↔ Song 1–8; Prov 7; Judg 14; ENK ↔ Gen 4:2–5
[divergence]; IDA ↔ Jer 7:18, 44:17–19; Deut 22:5; Ps 45; INC ↔ Job 38–41, 1 Sam 2:6–8, Isa 45:7, Qoh 3, Deut 32:39; TH ↔ Ps
48, 84, 87, 122, 132. These are "look for", never "translate as".

## 4. What to deliver (each part)
1. The entries, header, headings and intro files. **Save as you go: each song (or section of ~30 lines) to disk as soon as it
   is drafted** – a quota stop can cut a run.
2. Three separate review passes: fidelity; consistency; the Hebrew read aloud.
3. In `project.md`, above `## Parallels index`, your section `## Part N (<keys>)`: **Progress**; **Open decisions** (numbered on);
   **Proposals for the corpus renderings** (every fixed string and every new word that recurs); **Key findings** (the ancient mind
   first; then the Bible).
4. `inana_tools.py verify KEY` with 0 problems for each key; `check_bible_quotes.py` 0 on your files.
5. Do not edit `renderings.md`, the tools or other corpora; do not run `build`; do not commit.

Report back in under 300 words: lines done, the strongest findings, gate bugs, open decisions.
