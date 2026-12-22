# Brief supplement: the Bṛhadāraṇyaka Upaniṣad (Round 10 run 6)

Read `translator-brief--vedic.md` and `translator-brief--upanishads.md` first: they bind you whole. This file adds what differs for this text.
Work only with the tools and files named there; no sub-agents, no git, no questions.

## 1. The parts
Twelve keys, one project (`22-בריהדארניקה-אופנישד/`; its `project.md` has the table and the base's description). Each key has its own files:
`annotated-<KEY>.rtl.md`, `translation--intro-<KEY>.rtl.md`, and your report file `notes--<KEY>.md` (§5). Never edit another key's files, nor
`project.md`: a reviewer or another translator may be working beside you.

| KEY | clauses | Hume 1921 (OCR lines of `../sources/Archive-org--PD-translations/Hume-1921--Upanishads_djvu.txt`) |
|---|---|---|
| BAU1.1-3 | 225 | 4514–4966 |
| BAU1.4-6 | 347 | 4966–5624 |
| BAU2.1-3 | 173 | 5624–5940 |
| BAU2.4-6 | 201 | 5940–6501 |
| BAU3.1-6 | 198 | 6501–6936 |
| BAU3.7-9 | 292 | 6936–7722 |
| BAU4.1-2 | 168 | 7722–8051 |
| BAU4.3-4 | 261 | 8051–8720 (4.5 begins without a heading the OCR kept) |
| BAU4.5-6 | 143 | 8720–9076 |
| BAU5 | 229 | 9076–9538 |
| BAU6.1-2 | 195 | 9538–9897 |
| BAU6.3-5 | 259 | 9897–10700 (Hume leaves parts of 6.4 in Latin or omits them: you translate everything) |

## 2. The base line and its analysis
- `python3 -I -B vedic_tools.py data <KEY> [FROM [TO]] 2>/dev/null` (labels: `2.4.5a`; a bare `2.4.5` works too) shows each clause as GRETIL
  transmits it, **with sandhi** (`evāsyāyam` = *eva asya ayam*), and under it DCS's words with lemma and morphology. DCS's words were aligned to the clauses by
  script: a word at a clause's edge may stand under its neighbour, and a doubled or missing word is DCS's (project.md, "Base text"): **the clause line is
  the text**. A `BASE NOTE` tells a slip of the e-text: translate the corrected reading and say so in the **הערות**. Report any further slip you find (compare
  DCS's word and Hume), and never fill anything from memory.
- One clause = one Hebrew line. GRETIL's daṇḍas sometimes cut inside a sentence or join a question to its answer: keep the cut, let the punctuation carry on
  (`:`, `–`, quotation marks opened in one line and closed in another).
- Compare **each section with Hume for a missing sentence** before you finish it.

## 3. Renderings
- `renderings.md` **§5.10** (this text's names, terms, refrains, copied passages, echo control) and §5.8, §8, §11.36–§11.45. They are the coordinator's drafts: read
  the Sanskrit first, overrule a row when the text or MW demands it, and say so in your notes with the reason.
- ★ **The refrains are the texture of this text.** Fix the Hebrew at the first copy, then copy it character for character; change exactly what the Sanskrit
  changes. `data` shows identical and similar lines with their Hebrew; `verify <KEY>` lists every difference.
- ★ Grammar of the Hebrew: the faculties `דיבור` (m.), `נשימה`, `ראייה`, `שמיעה`, `מחשבה`, `לשון` (f.); `נפש` f.; `נֹּסַח` m.; `חלל` m.; `מָוֶת` m. Agreement errors are the reviewers' commonest find.
- *prāṇa* beside *apāna* … in one line: TU's five (`הנשימה`, `הנשימה־הנכנסת`, `הנשימה־המתפשטת`, `הנשימה־העליונה`, `הנשימה־המאזנת`). In 1.3.3 and 3.2.2 *prāṇa* is the smelling breath.
- `אֶל` "to" is vocalized in any line that has *deva*; `מָוֶת` always; `סוֹמָה`, `יָמָה`, `מָנוּ`, `אַדִיטִי` always.
- √*bhū*: the present `נעשה`, the past `נהיה` / `היה`; augmentless and optative forms by their mood (`נא` with optatives and the 1st person, not with a 3rd-person imperative).

## 4. Entries: full where the text is new, short where it repeats
- Every entry has `` `@` `` (then `fill`), `> `, and a **פירוק** with **every word** (`` `form` – lemma "meaning", form ("Hebrew") ``; the lemma from DCS; particles `("–")`).
- For a clause that repeats an earlier one of this text word for word (or changes one word), the פירוק gives the changed word(s) in full and `- **מקבילה:** = 2.5.1d` for the rest – no notes
  again. This saves a third of the work in the litanies; the `>` line is still written whole.
- **תרגומים** (after drafting the section): only where Hume's reading differs from yours or helps the reader; quote him from the OCR file, never from memory. Olivelle 1998 is copyrighted
  and not here: name a reading of his only when you are sure of it, without quoting.
- **הקבלה** where there is a real contact, with the tag, the printed verse and the words "מוטיב משותף – תרבויות שלא נפגשו". Do not force any.
- **הערות**: this is the oldest Upaniṣad, a Brāhmaṇa text turning into philosophy. Explain it on its own terms: the sacrifice behind each image (the horse, the priests' four offices, the chant's
  parts), the equations and etymologies (they are the argument: say what the pun is, since Hebrew cannot show it), the social scene (a debate for cows and gold, a woman questioner, a king teaching a brahmin), the
  daily life. One or two sentences; the first occurrence of each term; not on every line.
- `## ` headings: one per section or group of sections, `## <Hebrew title> (<adhyāya.brāhmaṇa.sections in digits>)`, e.g. `## הסוס שהוא העולם (1.1.1–2)`; a new brāhmaṇa always opens a new heading.
- **Save each section as you finish it** (append to the file), then `fill` and `verify <KEY> 2>/dev/null`; a stop then costs one section. Writing the entries through a small Python generator in your
  scratch folder is fine (make its own sub-folder), if every word was read by you, not by the script; write grammar notes inside a פירוק segment with `:` and commas, never `("…")`.

## 5. When the key is done
1. The intro `translation--intro-<KEY>.rtl.md`: `## <title with the brāhmaṇa range>` and 1–3 short paragraphs of Hebrew: what happens in this part, what to notice, what the signs mean. No bold at a
   paragraph's start; nothing the lines do not say; the reserved words (§5.10.4, §7) hold here too. (The project's head has its own general introduction, written by the coordinator.)
2. The three passes (Vedic brief §6), then `build <KEY>`, `verify <KEY> --strict 2>/dev/null` = 0 problems, `python3 -I ../tools/check_bible_quotes.py` on your annotated, intro and built files = 0.
3. `notes--<KEY>.md` (English, compact): *Decisions* (what you fixed or overruled, with the reason; the refrains' final Hebrew as a table: Sanskrit | Hebrew | first copy); *New words and names* (lemma | Hebrew |
   line); *Base slips*; *Open readings*; *The text on its own terms* (5–10 bullets with lines); *Key parallels* (3–8); *For the consistency pass* (splits, collisions you saw). This file is what the next translator reads.
4. Final message: lines done, the main decisions, problems – ten lines at most.
