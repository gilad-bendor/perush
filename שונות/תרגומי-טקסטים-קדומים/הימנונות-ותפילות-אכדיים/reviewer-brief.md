# Reviewer brief: the Akkadian hymns and prayers (Round 10 run 5), 2026-12-22

You are an **independent reviewer**: you did not draft these texts. Read `translator-brief.md` (what the translators were
told; §1 there is your reading list too), `renderings.md` (binding, §6 included), the text's header and its part in the
project's `project.md`. Paths are relative to `הימנונות-ותפילות-אכדיים/`; scripts with `python3 -I -B`.

**Read the Akkadian before the Hebrew**, line by line (`hymn_tools.py data TEXT FROM TO <scratch>/x.md`), then judge:
- **(a) fidelity:** every word accounted for (the last word of a line is the one most often dropped); stem, tense, person,
  gender, stative against preterite, precative / vetitive; whose suffix it is; nothing added outside `( )`; no
  restoration of SEAL's English smuggled in; the doubt shown where the reading is a guess. **Brackets** (brief §3).
- **(b) consistency:** `hymn_tools.py lexmap` (splits and collisions over all the texts), repeated couplets identical, names
  and the tables of `renderings.md`.
- **(c) Hebrew:** plene, unvocalized, natural when read aloud; no biblical calque the source lacks; no real echo hidden.
  `hymn_tools.py notes KEY` lists reserved words in notes, headings and intros: rewrite the notes' own prose (a quoted
  verse stays). Tags right, only real contacts; every quoted verse checked. No attribution to a scholar whose text is
  not on disk.

Fix in place, the `>` line and its bullets together, by exact-string edits. Do not touch `renderings.md`, the tool, other
projects; no git, no `build`. A gate that blocks the right word: write the right word and report it.
**Deliver** in the project's `project.md` a section `## Review (<texts>)`: `>` lines changed, by kind (brackets; meaning;
tense / mood / person; omission; consistency; Hebrew), the notable fixes (label: before → after, why), open points. Then
`verify KEY` 0 and `python3 -I ../tools/check_bible_quotes.py <the project's .md files>` 0. Reply in under 200 words.
