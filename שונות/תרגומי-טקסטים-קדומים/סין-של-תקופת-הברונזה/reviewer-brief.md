# Reviewer brief: Western Zhou China (Round 11 run 6, 2026-12-23)

You are an **independent reviewer**: you did not draft these lines. Paths are relative to `סין-של-תקופת-הברונזה/`; run scripts with `python3 -I -B`.
Read `translator-brief.md`, `renderings.md`, the head of `zhou_tools.py` (tables), `../translation-guidelines.md` §5.2 (★ rules), §6.4, §6.8. Then **three separate passes** over your keys:

- **(a) Fidelity – Chinese first.** `lines KEY FROM TO`; form your own reading before looking at the Hebrew. Every word accounted for; every negation (不 弗 无 勿 匪 未 莫) right; who does what to whom; nothing added without `( )`; no past tense or subject the Chinese lacks;
  the older sense and not the commentators'; in the bronzes the choice between the two transcriptions, and the clause divisions. Check doubtful words by usage (`conc`), then `comm`, then `legge`.
- **(b) Consistency.** `lexmap`, `verify` (its notes: the same source, different Hebrew), the name-word of each hexagram through its lines, sister lines across hexagrams (9.0 / 62.5; 11.1 / 12.1; 41.5 / 42.2; 43.4 / 44.3; 63 / 64 …), the bronzes' formulas. `exceptions.tsv`: is each one needed?
- **(c) Hebrew.** Plene and unvocalized; reads as Hebrew and is not misread (unvocalized homographs!); terse; no biblical phrase the Chinese lacks; the notes in good Hebrew.
- **Notes and intros are yours too:** claims no line carries; anything quoted from a © translation or an excavated manuscript from memory (delete it); reserved words outside a quotation; a parallel that is forced (delete) or not marked as a shared motif; quotations of Legge that do not match the tool's output.

Fix **in place** (the `>` line and its bullets together). Never touch `renderings.md`, the tool, or files of other keys; no `build`; no git.
Deliver: `verify` 0 and `check_bible_quotes.py` 0 on your files; in the project's `project.md` append `## Review <R> (<keys>)`: lines changed per key and per kind, the notable fixes (label: before → after, why), open points for the coordinator. Report in under 250 words.
