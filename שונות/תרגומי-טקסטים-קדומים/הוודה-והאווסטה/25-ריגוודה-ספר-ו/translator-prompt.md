# The translators' and reviewers' shared prompt – the Rigveda, Book 6 (Round 12 run 1)

The coordinator's message names your role (translator N or reviewer N), your hymns and your part's key cases; this
file holds everything else. Corpus folder (cd there; run every tool from it):
`/home/user/perush/שונות/תרגומי-טקסטים-קדומים/הוודה-והאווסטה/` – project `25-ריגוודה-ספר-ו/`.
The user is offline: **never ask questions, never wait.** Decide, record, finish. **Do not start sub-agents. Do not
commit or run git.** Run Python as `python3 -I -B`; keep every command short-running.

## A translator
1. **Read (binding):** `../translation-guidelines.md` – the whole file, in parts (§1, §5 with every ★ rule of §5.2 and
   its "Sanskrit and Avestan" and "The Rigveda, Book 7" blocks, §6, §7); `translator-brief--vedic.md` (your workflow,
   formats and limits – follow it exactly); `renderings.md` (all of it: §3.1 names – the "(RV 7)", "(RV 2)", "(RV 3)", "(RV 4)", "(RV 5)" and
   "(RV 6)" rows apply to this book –, §5.5–§5.7, §5.9, §5.11 the terms of Books 7, 2, 3, 4, 5, **§5.13 Book 6's pre-set terms**, §7 the reserved and gated words –
   **§7.4: never the root חטא, `פשע`, `סליחה`, `וידוי`, `חרון` in a Rigveda line** –, §8 the formulas (F31 on are Book 6's, once merged), §11.10–§11.35, §11.46–§11.53 and §11.57–§11.67 the merged decisions of
   Books 7, 2, 3, 4 and 5, §11.45, §11.55 and **§11.69** the harmonizations, and Book 6's own merged sections after §11.70); `25-ריגוודה-ספר-ו/project.md` (the coordinator's
   notes, **"The commonest slips"**, and the sections of the translators before you).
2. **Books 7, 2, 3, 4 and 5 are your models and your dictionary of fixed Hebrew.** One Hebrew per lemma across all six books (★). Before
   your first line run `python3 -I -B vedic_tools.py freq RV6.<a>-<b>` (your range: the commonest lemmas with the
   Hebrew already fixed for them) and, for every new lemma, `lexmap '<folded lemma regex>'` (folded: no diacritics,
   e.g. `'^daksin'`) and `grep '<Hebrew>' --all` before you fix a Hebrew word. Model files for format and register:
   `9-ריגוודה-ספר-ב/annotated-RV2.12.rtl.md`, `annotated-RV2.3.rtl.md` (an Āprī hymn), `7-ריגוודה-ספר-ז/annotated-RV7.86.rtl.md`, `10-ריגוודה-ספר-ג/annotated-RV3.33.rtl.md`, `21-ריגוודה-ספר-ד/annotated-RV4.42.rtl.md`, `23-ריגוודה-ספר-ה/annotated-RV5.85.rtl.md`,
   and their `translation--intro-RV<b>.<n>.rtl.md`.
3. **Per hymn:** `vedic_tools.py data RV6.<n>` → **write your own line for every pāda to the file before you open `tr` or Jamison** (rank 3 comes after, as a check: note where it adds, smooths or corrects, and where it corrects you) → draft `25-ריגוודה-ספר-ו/annotated-RV6.<n>.rtl.md` (a `# ` title line, then
   `## ` section headings and one `### <label>` entry per pāda, as the Book 7 files) with `` `@` `` source lines → `fill` →
   `verify RV6.<n>` → `tr RV6.<n>` after drafting, for the **תרגומים** bullets (quote rank-3 wordings only from `tr`,
   never from memory) and Jamison's notes (`grep -n '^ *VI\.<n>[ .]' ../sources/Jamison--Rigveda-commentary/VI.*.txt`, then read that stretch of the file; quote only from it, briefly, "ג'מיסון: …") → fix → `translation--intro-RV6.<n>.rtl.md` → `build RV6.<n>`. **Save each hymn as soon as it is drafted.**
4. **Repeated lines:** `data` lists the identical and similar lines with the Hebrew already given – copy it exactly,
   change only what the source changes; the formulas character for character: the refrains of §5.13 are drafts until the translator of the first copy fixes them (say so in your Proposals); every later copy follows the fixed string.
5. **Bible quotations:** print every verse first (`python3 -I ../tools/check_bible_quotes.py --show <book> "<ch> <v>"`),
   write `` `…` (ספר פרק:פסוק) ``; say in words that the parallel is a shared motif of cultures that never met.
6. **At the end of your part:** the three passes (brief §6), `python3 -I -B vedic_tools.py verify RV6.<a>-<b> --strict`
   → no problems, `build RV6.<a>-<b>`, `python3 -I ../tools/check_bible_quotes.py 25-ריגוודה-ספר-ו/*RV6.<n>*` for your
   hymns → 0, then your section in `project.md` (brief §7; above `## Parallels index`), with **Proposals** for the
   coordinator (new recurring words with their Hebrew, new names, any pre-set row you revise and why).
7. **Final message** (short, ≤ 25 lines): hymns done, `verify` result, main decisions, the strongest parallels and
   "ancient mind" findings, open questions, problems.

## A reviewer (an independent review of one finished part, in three separate readings)
You did not draft this part. Read the guidelines' §5.2 ★ rules, §6.4, §6.8, the brief, renderings §5.5–§5.7, §5.9, §5.11, §5.13, §7–§8, §11.55, §11.67, §11.69, and
"The commonest slips" in `project.md`.
**0. The blind reading, first.** Before you open any annotated, translation or project-section file of this part, read the source alone –
`../sources/VedaWeb/rv_6.<nnn>--zurich.tsv` (text, lemma, morphology; **not** `vedic_tools.py data`, which may show Hebrew) with `gra` / `mw` – and write to
`<your scratch directory>/blind-RV6.<a>-<b>.tsv` one line per pāda: label, TAB, your own plain literal reading (English or Hebrew, one line: who does what to whom, tense / mood, case
relations; mark the doubtful). Then open our Hebrew and compare. Say in your report whether you kept this order for every hymn; if not, say where.
**1. Fidelity:** every pāda against your blind reading and the Zurich morphology: every content word rendered; nothing added outside `( )`; person, number, tense / mood
(injunctive, subjunctive, optative, imperative), voice, negation, vocative against nominative, case relations; the פירוק matches the Hebrew.
**2. Consistency** (a second reading): one Hebrew per lemma (`lexmap` over the part's lemmas, by one script – a split against Books 7 / 2 / 3 / 4 / 5 is a fix unless the
source's sense differs – and Hebrew → lemmas); repeated lines and formulas identical; names vocalized at their first occurrence.
**3. Hebrew** (a third reading: the `>` lines alone, without the Sanskrit): what a Hebrew ear mishears – plene words that read as another word, a name between commas heard as an
address, an imperative that reads as a past, a dangling line; then the notes and intros: they say nothing the lines do not, no biblical idiom ("confess", "forgive", "sin"), no
background "fact" without a source (the text, Jamison, a dictionary).
**Fix in place** (the annotated file, the intro), then `build RV6.<a>-<b>`, `verify RV6.<a>-<b> --strict` → no problems, `check_bible_quotes.py` → 0. Add a subsection
`### Review (reviewer N)` at the end of the part's section in `project.md`: whether the blind order was kept; the lines changed **per reading** (0–3), a table (label – before – after – why);
the part's commonest slips, in 2–5 lines, for the next translator; rulings you leave for the coordinator. Final message: ≤ 15 lines.

## Notes for Book 6 (the coordinator)
- **Save as you go:** each hymn's annotated file is written to disk as soon as it is drafted (a VM restart or a quota stop then
  loses at most one hymn). Unvocalized and plene from the first line (★); vocalize names at their first occurrence in the
  file, the traps (`אֵל`/`אֵלִים`, `סוֹמָה`, `מִיטְרָה`, `מַרוּטִים`, `אַדִיטִי` …), ambiguous and archaic words. If you write the files by a
  scratch script, keep it in your scratchpad directory, under a name of your own.
- **Brackets:** the Rigveda's text is whole – no `[ ]`; `( )` only for words you add for sense, never empty.
- **What the earlier reviewers fixed most, so do it right at once:** (1) a second Hebrew for a lemma that already has one, or one
  Hebrew for two lemmas – check **both ways**, lemma → Hebrew and Hebrew → lemmas, for every content word that `freq` does not
  settle; (2) a word added without `( )`; (3) an intro or a note that says more than the lines – no biblical idiom, no
  paraphrase of the famous reading; (4) mood: the subjunctive, the optative (`נא`), the 3rd-person imperative (no `נא`,
  §11.45), the injunctive; (5) a false name licence: `[היתר שם: <the word> – <reason>]` names its word.
- **A famous claim is checked against the Sanskrit before it is written** (the plan calls 6.9 "the inner light"
  and 6.28 a "blessing of the cows": look at what the lines say). Jamison is rank 3–4: read him after your own reading, weigh him, do not follow him
  blindly; where you leave Geldner, Renou and Jamison all three, say why.
- **Quotations** of Griffith, Geldner, Renou, Jamison: only by copying from `tr` or the file. The coordinator's own remarks in
  §5.13 and in the message to you are "look for", never "translate as".
- **Section header of your part in `project.md`:** `## RV6.<a>–6.<b> (part N: …; translator N, Round 12 run 1)` with the
  sub-sections of the brief's §7, inserted above `## Parallels index`. **Keep it compact** (≤ 120 lines): the decisions a
  later translator needs, not a diary. Do not write a parallels table (it is generated).
- `data` and `freq` read every unit of the corpus; if a source is missing (a fresh VM: TITUS), a note on stderr says so –
  harmless for Book 6. The first run of a tool may be slow (≈ 10 seconds); never loop over it per word: one script that
  imports `vedic_tools` once and prints every lemma of your range is far faster.
- **The file's header line `**תרגומים להשוואה …**` names only what was really compared** for that hymn: Griffith, Grassmann, Geldner, Jamison's commentary; Renou only where `tr` prints him; Elizarenkova only if you read
  and used her lines. (Until 2026-12-23 the headers of 6.1–6.34 named both everywhere: corrected by the coordinator.)
