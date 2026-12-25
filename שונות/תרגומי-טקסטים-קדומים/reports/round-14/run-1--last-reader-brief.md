# The last reader of the Hebrew: Round 14 run 1, papyrus Ebers (2026-12-25)

You read a Hebrew book of remedies as a Hebrew reader meets it, without the source. It was translated from Middle Egyptian and reviewed against it by five readers; nobody has yet read it as Hebrew from end to end.
`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/חכמה-ובריאה-במצרים`, `<P>` = `<C>/33-פפירוס-אברס`, `<DATA>` = `/tmp/claude-0/s/668478090671/scratchpad/data`. Scripts from `<C>` with `export LC_ALL=C.UTF-8; python3 -I -B egypt_tools.py …` / `ebers_tables.py …`; absolute paths; no command over a minute. **Never** git, sub-agents, questions, tools, `renderings.md`, the guidelines.

## Step 1: the Hebrew alone
First only: `<R>/translation-guidelines.md` §1, §6.2, §6.8 (the signs). Then, key by key, `<P>/translation-<KEY>.rtl.md` alone (heading, introduction, lines, footnotes), and **write to `<DATA>/<KEY>--ear.txt` every place where you stumble**, before opening anything else:
- a word that reads as another word (a noun as a verb, a command as a past, "to me" / "my god", a drug's name as a common word), whatever the context later says; also where `ב`, `ל`, `מ`, `כ` is glued to a word;
- a sentence you cannot parse at the first reading, or whose "he", "it", "you" you cannot assign;
- a phrase that means something else today, sounds comic, bureaucratic, slangy, or like a leaflet; translated grammar rather than Hebrew;
- a biblical phrase that announces itself; a jump of register;
- a recipe or a case that does not hold together: what is done to what, and why the next line follows;
- in headings, introductions, footnotes: anything unclear, repeated, or larger than the text it stands on.
The fixed titles, drugs and instructions return hundreds of times: note such a string once. Step 1 for all lines of a KEY before step 2 for it.

## Step 2: decide each place against the Egyptian
Read `run-1--translator-brief.md` §2, §3, `<C>/renderings.md` §19, and `run-1--reviewer-brief.md` "The commonest slips so far". For each note open the entry in `<P>/annotated-<KEY>.rtl.md` (line, פירוק, notes) and `<DATA>/<KEY>--blind-source.txt` (the Egyptian and its glosses). Fix what can be made clear **without leaving the Egyptian**: vocalize a word, change the order, put a noun in `( )`, take another Hebrew word that the corpus allows (`egypt_tools.py lexmap <id>`, `grep '<regex>'`: does another lemma have it?). A strangeness that is the papyrus's own stays; if a reader needs it, a short footnote (`- **הערת שוליים:** …`).
- **A composed line** (`- **מן הטבלה.**`): change the row in `<P>/tables/strings.tsv` or `drugs.tsv` (every row with the same word), `exceptions.tsv` for one entry only; then `ebers_tables.py check` and `refill`. Another reader has the other keys: a table change reaches his too, so list them.
- **A running line**: the `>` line and its פירוק together; a frame of the cases in every copy (EB3, EB12) or in none.
- Introductions: `<P>/translation--intro-<KEY>.rtl.md`; the head: `translation--head.rtl.md`. Check every sentence of them against the lines: it may not say more than they do.

## Step 3
Read the changed lines again in their context, for new misreadings. Then `build <KEY>`, `verify <KEYs> --strict` (0 problems), `python3 -I <R>/tools/check_bible_quotes.py <files>` (0).

## Deliver
`<P>/review-last-reading-<n>.md`: per KEY how many places noted, how many `>` lines (running) and table rows changed; the notable ones (at most fifteen, before → after, why); what was left and why; every changed label or row; **a list of the misheard words, bare form → what it was heard as** (they become traps in the verifier). Report in under 350 words.

## What the first last reader found (EB1–EB5; for the second)
His report: `<P>/review-last-reading-1.md` ("Notable changes", "For reader 2", "Misheard words"); **open it only after your step 1**. The kinds of faults, to listen for: a noun with a glued `ב`, `ל`, `כ` heard as another word (`לטיפול בריאות` "health care"); a construct pair heard as a pronoun or a preposition (`מי חרוב` "who", `תוך צדפה` "within"); `להביא ל…` and other translated grammar; an "it" without an owner; a passive that nobody says.
