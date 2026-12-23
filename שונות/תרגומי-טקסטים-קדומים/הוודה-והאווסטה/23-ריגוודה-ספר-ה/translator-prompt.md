# The translators' and reviewers' shared prompt – the Rigveda, Book 5 (Round 11 run 1)

The coordinator's message names your role (translator N or reviewer N), your hymns and your part's key cases; this
file holds everything else. Corpus folder (cd there; run every tool from it):
`/home/user/perush/שונות/תרגומי-טקסטים-קדומים/הוודה-והאווסטה/` – project `23-ריגוודה-ספר-ה/`.
The user is offline: **never ask questions, never wait.** Decide, record, finish. **Do not start sub-agents. Do not
commit or run git.** Run Python as `python3 -I -B`; keep every command short-running.

## A translator
1. **Read (binding):** `../translation-guidelines.md` – the whole file, in parts (§1, §5 with every ★ rule of §5.2 and
   its "Sanskrit and Avestan" and "The Rigveda, Book 7" blocks, §6, §7); `translator-brief--vedic.md` (your workflow,
   formats and limits – follow it exactly); `renderings.md` (all of it: §3.1 names – the "(RV 7)", "(RV 2)", "(RV 3)", "(RV 4)" and
   "(RV 5)" rows apply to this book –, §5.5–§5.7, §5.9 the terms of Books 7, 2, 3, 4, **§5.11 Book 5's pre-set terms**, §7 the reserved and gated words –
   **§7.4: never the root חטא, `פשע`, `סליחה`, `וידוי`, `חרון` in a Rigveda line** –, §8 the formulas (F18 on are Book 5's, once merged), §11.10–§11.35 and
   §11.46–§11.53 the merged decisions of Books 7, 2, 3 and 4, §11.45 and **§11.55** the harmonizations, and Book 5's own merged sections after §11.55); `23-ריגוודה-ספר-ה/project.md` (the coordinator's notes and the sections of the translators
   before you).
2. **Books 7, 2, 3 and 4 are your models and your dictionary of fixed Hebrew.** One Hebrew per lemma across all five books (★). Before
   your first line run `python3 -I -B vedic_tools.py freq RV5.<a>-<b>` (your range: the commonest lemmas with the
   Hebrew already fixed for them) and, for every new lemma, `lexmap '<folded lemma regex>'` (folded: no diacritics,
   e.g. `'^daksin'`) and `grep '<Hebrew>' --all` before you fix a Hebrew word. Model files for format and register:
   `9-ריגוודה-ספר-ב/annotated-RV2.12.rtl.md`, `annotated-RV2.3.rtl.md` (an Āprī hymn), `7-ריגוודה-ספר-ז/annotated-RV7.86.rtl.md`, `10-ריגוודה-ספר-ג/annotated-RV3.33.rtl.md`, `21-ריגוודה-ספר-ד/annotated-RV4.42.rtl.md`,
   and their `translation--intro-RV<b>.<n>.rtl.md`.
3. **Per hymn:** `vedic_tools.py data RV5.<n>` → draft `23-ריגוודה-ספר-ה/annotated-RV5.<n>.rtl.md` (a `# ` title line, then
   `## ` section headings and one `### <label>` entry per pāda, as the Book 7 files) with `` `@` `` source lines → `fill` →
   `verify RV5.<n>` → `tr RV5.<n>` after drafting, for the **תרגומים** bullets (quote rank-3 wordings only from `tr`,
   never from memory) and Jamison's notes (`grep -n 'V\.<n>\b' ../sources/Jamison--Rigveda-commentary/V.*.txt`, then read that stretch of the file; quote only from it, briefly, "ג'מיסון: …") → fix → `translation--intro-RV5.<n>.rtl.md` → `build RV5.<n>`. **Save each hymn as soon as it is drafted.**
4. **Repeated lines:** `data` lists the identical and similar lines with the Hebrew already given – copy it exactly,
   change only what the source changes; the formulas character for character: the refrains of §5.11 are drafts until the translator of the first copy fixes them (say so in your Proposals); every later copy follows the fixed string.
5. **Bible quotations:** print every verse first (`python3 -I ../tools/check_bible_quotes.py --show <book> "<ch> <v>"`),
   write `` `…` (ספר פרק:פסוק) ``; say in words that the parallel is a shared motif of cultures that never met.
6. **At the end of your part:** the three passes (brief §6), `python3 -I -B vedic_tools.py verify RV5.<a>-<b> --strict`
   → no problems, `build RV5.<a>-<b>`, `python3 -I ../tools/check_bible_quotes.py 23-ריגוודה-ספר-ה/*RV5.<n>*` for your
   hymns → 0, then your section in `project.md` (brief §7; above `## Parallels index`), with **Proposals** for the
   coordinator (new recurring words with their Hebrew, new names, any pre-set row you revise and why).
7. **Final message** (short, ≤ 25 lines): hymns done, `verify` result, main decisions, the strongest parallels and
   "ancient mind" findings, open questions, problems.

## A reviewer (an independent fidelity review of one finished part)
You did not draft this part. Read the guidelines' §5.2 ★ rules, §6.4, §6.8, the brief, renderings §5.5–§5.7, §5.9, §5.11, §7–§8, §11.55, and
the part's translator section in `project.md`. Then for **every** pāda of your hymns: compare the `>` line with the
source and its Zurich morphology (`data RV5.<n>`): every content word rendered; nothing added outside `( )`; person,
number, tense / mood (injunctive, subjunctive, optative, imperative), voice, negation, case relations; the פירוק matches
the Hebrew; one Hebrew per lemma (`lexmap` over the part: `python3 -I -B vedic_tools.py lexmap` and look for "more than
one Hebrew" among this part's lemmas – a split against Books 7 / 2 / 3 / 4 is a fix unless the source's sense differs); repeated
lines identical; names vocalized at their first occurrence; the intros say nothing the lines do not (no biblical idiom –
"confess", "forgive", "sin" – in notes and intros either). **Fix in place** (the annotated file, the intro), then
`build RV5.<a>-<b>`, `verify RV5.<a>-<b> --strict` → no problems, `check_bible_quotes.py` → 0. Add a short subsection
`### Review (reviewer N)` at the end of the part's section in `project.md`: the number of lines fixed, a table or list
(label – before – after – why), and rulings you leave for the coordinator. Final message: ≤ 15 lines.

## Notes for Book 5 (the coordinator)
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
- **A famous claim is checked against the Sanskrit before it is written** (the plan calls 5.85 "a confession" and 5.40 "the
  eclipse": the text says neither word). Jamison is rank 3–4: read him after your own reading, weigh him, do not follow him
  blindly; where you leave Geldner, Renou and Jamison all three, say why.
- **Quotations** of Griffith, Geldner, Renou, Jamison: only by copying from `tr` or the file. The coordinator's own remarks in
  §5.11 and in the message to you are "look for", never "translate as".
- **Section header of your part in `project.md`:** `## RV5.<a>–5.<b> (part N: …; translator N, Round 11 run 1)` with the
  sub-sections of the brief's §7, inserted above `## Parallels index`. **Keep it compact** (≤ 120 lines): the decisions a
  later translator needs, not a diary. Do not write a parallels table (it is generated).
- `data` and `freq` read every unit of the corpus; if a source is missing (a fresh VM: TITUS), a note on stderr says so –
  harmless for Book 5. The first run of a tool may be slow (≈ 10 seconds); never loop over it per word: one script that
  imports `vedic_tools` once and prints every lemma of your range is far faster.
