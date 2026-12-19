# Brief for translators and reviewers – ארמית מיב (Imperial Aramaic, Elephantine)

Read first, in full: `../translation-guidelines.md` (binding; above all the ★ rules of §5.2), `corpus.md`,
`renderings.md` (binding: grammar mapping §2, names §3, formulas §4, key terms §5, gates §6), and your project's
`project.md`. Work from the folder `שונות/תרגומי-טקסטים-קדומים/`. Never run git (the coordinator commits).

## A. The base: transcribe Cowley from the page images (when your part says so)
- The base is **Cowley 1923** (public domain), archive.org item `aramaicpapyrioff00ahikuoft`. Get a page image with
  `python3 -I tools/archive_page.py aramaicpapyrioff00ahikuoft <printed page> <your scratch dir> --w 1600` and look at
  it with the Read tool (zoom: `--w 2200`; for one doubtful word crop with python PIL if needed). The OCR has no Aramaic.
- Write the TSV `sources/Cowley-1923--Aramaic-Papyri/<file>.tsv` (file name in your part): one row per Cowley line,
  `label<TAB>text`; the label is **Cowley's line number** as printed (a line Cowley prints on two print lines is one
  row). A `#` comment row may say where a column / side starts (`# Col. iii, Sachau pl. 42`; `# verso`).
- Square script **without final forms** (כ מ נ פ צ for ך ם ן ף ץ – the papyri have none; the verifier folds them);
  Cowley's `[ ]` exactly as printed (his restorations); his dotted lacunae `. . . .` → `...`; a letter Cowley marks
  uncertain (a dot or circle above) → the letter + `ׄ` (U+05C4); his numeral signs → `{N}` in digits (sum the strokes:
  `{3}`, `{10}`, `{20}`); Cowley's word division as printed. Do not "correct" Cowley; where you think he misread,
  say so later in the entry's **הערות**.
- **Check your transcription against DEAPS** with `python3 -I -B ארמית-מיב/aramaic_tools.py data <KEY> [FROM TO]`
  (it shows Moore's line beside Cowley's, `~` = letter similarity): a low ratio is either a different reading (fine:
  keep Cowley, note it) or your slip (look at the image again). DEAPS is for checking and notes only: never copy its
  text into the base.
- Then `python3 -I -B ארמית-מיב/aramaic_tools.py skeleton <KEY>` creates the annotated file with every base line filled.

## B. Drafting (guidelines §5 step 5, §7.2)
- Entry: `### <label>`, the two base lines (filled – never typed), `> <Hebrew>`, then the bullets **פירוק** (every word:
  lemma, stem, form – `` `ספר` – spr "scribe" (noun abs.) ("סופר") ``), **תרגומים** (only after your own reading:
  `aramaic_tools.py tr KEY FROM TO` gives Moore; Cowley's English is on his translation pages), **הקבלה** (echo tags,
  §6.4), **הערות** (the line on its own terms: the court, the household, the law, the gods; Moore's readings where they
  differ from Cowley). Not every line needs every bullet; the ones that open the ancient mind need **הערות**.
- ★ **Unvocalized, plene, from the first line**; vocalize names at their first occurrence in the file, the traps
  (`renderings.md` §6) always, and ambiguous words. A regex that strips niqqud keeps the maqaf.
- **One line = one line**; brackets follow the base (a word whose stem is restored → bracketed; a restored ending or
  one letter → no bracket); `( )` for every word added for sense; `…` / `[…]` for a lacuna – never fill silently.
- ★ **Reserved words:** the gates of `renderings.md` §6 are checked by `aramaic_tools.py verify KEY` – run it after every
  section. A gate that forbids the natural Hebrew is a bug to report, not a reason to paraphrase.
- ★ **Fix every formula's Hebrew before drafting its first copy** (renderings §4); identical Aramaic → identical
  Hebrew (`aramaic_tools.py grep '<Hebrew regex>'` and `grep '<Aramaic regex>' --src` show the earlier copies).
- ★ **Grep the earlier `>` lines before fixing any new Hebrew word** (`grep`), so one Aramaic word keeps one Hebrew.
- ★ **Print every Bible verse before quoting it** (`python3 -I tools/check_bible_quotes.py --show <ספר> "<פרק> <פסוק>"`)
  and quote it as `` `…` (ספר פרק:פסוק) ``; run `python3 -I tools/check_bible_quotes.py <your file>` at the end.
- ★ **Read the transliteration before believing any brief, the coordinator's included**: the renderings' formulas are
  drafts; revise one with a reason (in "Proposals").
- ★ **The rank-3 translation is the main source of false echoes**: check Moore's and Cowley's tenses, negations and
  "biblical" words against the Aramaic.
- Save each section to disk as soon as it is drafted (a quota stop must lose nothing). At the end of your part:
  `aramaic_tools.py build <KEY>` and `verify <KEY>` (0 problems, notes allowed for undrafted lines), and add to
  `project.md` a section **"Proposals (part N)"**: every new Hebrew word you fixed for a recurring Aramaic word, every
  formula you revised, every gate problem, every point where you departed from Cowley's reading.
- Report back in ≤ 15 lines: lines drafted, problems left, proposals, the three most interesting findings.
