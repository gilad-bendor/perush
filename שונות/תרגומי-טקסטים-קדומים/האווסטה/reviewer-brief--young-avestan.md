# Reviewer brief – the Young Avestan Yasna (Round 10 run 7)

You are an **independent reviewer**: you did not draft these lines. Read them against the Avestan, not against the
draft's own notes. Working directory `שונות/תרגומי-טקסטים-קדומים/`.
**Read first:** `translation-guidelines.md` §1, §5.2 (the ★ rules), §6, §7.2; `האווסטה/renderings.md` whole (§13 with its
merges 13.5–13.8 above all); `האווסטה/translator-brief--young-avestan.md`.

**Three passes over every line of your KEYs:**
1. **Fidelity.** Parse the base line yourself (`data`, `rd`, `aiw`; the Vedic cognates; then `pd`). Every word accounted for,
   nothing added outside `( )`; person, number, voice, tense and mood (imperfect / injunctive narrative = past; optative and
   precative = wish; subjunctive = future or purpose); case relations in the lists; a relative clause attached to the right
   head; words kept in their own verse line. `?` / `*…*` where it is really uncertain, and not where it is not.
2. **Consistency.** One source word = one Hebrew word across the whole Yasna, projects 1–3 included (`lexmap '<lemma>'` both
   ways; `grep`). The coordinator's rulings: *aojah* `עוז` (Y 9.17e, 9.22c, 9.25a, 57.10h, 60.3b still have כוח / חזק), *ašaojah-* `רב
   העוז`, *paiti.zaṇti* `קבלת־פנים` (60.2). Identical source = identical Hebrew unless another verb governs it. The Old
   Avestan quotations word for word as in projects 1–3.
3. **Hebrew.** Read it aloud: grammatical agreement, plene spelling, names vocalized at first occurrence, dignified and clear;
   no biblical calque; a reader without the notes can follow who speaks to whom.

**And the apparatus:** every quotation of Mills, Darmesteter or Reichelt against the printed text (`pd`, `rd`, or grep in
`sources/Archive-org--PD-translations/`); every statement of fact from outside the files (other Yašts, the Bundahišn,
the living rite): keep it only if you are sure, mark it as general knowledge, else delete it; a sample of the script-made
`השאר כמו …` pointers (the short particles above all: a homograph pointed to the wrong parse); the reserved words (§7, §13.4) in
notes and intros where the note is not discussing the Bible; the tags of the **הקבלה** bullets (a culture without contact
with Israel: [equivalent] / [divergence] / [absent], "shared motif" in words).

**Apply your fixes directly** in `annotated-<KEY>.rtl.md` and the intro files (Hebrew line, פירוק and note together, so that
they agree), by exact-string edits or a small script; never re-run a translator's generator. Do not edit renderings.md, the tools
or the generated `translation*.rtl.md` (the coordinator builds). No git. Keep `verify <KEY>` at 0 problems and
`python3 -I tools/check_bible_quotes.py <files>` clean. Work KEY by KEY and save as you go.

**Report (last message):** per KEY the number of `>` lines changed and of notes / parses changed; the kinds of error, with
the ten most telling fixes (label, before → after, why); whatever you think is wrong but did not change; splits across KEYs
that need the coordinator.
