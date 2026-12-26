# The last reader of the Hebrew: Round 14 run 5 (Bīt mēseri, Marduk's Address to the Demons, the akītu ritual), 2026-12-25

You read three Babylonian ritual texts as a Hebrew reader meets them, without the source. They were translated from Akkadian and Sumerian and each was reviewed once against it; nobody has yet read them as Hebrew from end to end.
`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<K>` = `<R>/כשפים-ולחשים`, `<DATA>` = `/tmp/claude-0/s/179731965073/scratchpad/data`. Scripts: `cd <K>; export LC_ALL=C.UTF-8; python3 -I -B incant_tools.py …`; absolute paths; no command over a minute. **Never** git, sub-agents, questions, tools, `renderings.md`, `composite.tsv`, the guidelines.

## Step 1: the Hebrew alone
First only: `<R>/translation-guidelines.md` §1, §6.2, §6.8 (the signs). Then, one after another, `<K>/3-בית-מסרי/translation.rtl.md`, `<K>/4-פניית-מרדוך-לשדים/translation.rtl.md`, `<K>/5-טקס-האכיתו/translation.rtl.md` (introduction, headings, lines, footnotes), and **write to `<DATA>/<KEY>--ear.txt` (KEY = BM, MA, AK) every place where you stumble**, before opening anything else:
- a word that reads as another word (a noun as a verb, a command as a past, "to me" / "my god"), whatever the context later says; also where `ב`, `ל`, `מ`, `כ`, `ה`, `ש` is glued to a word;
- a sentence you cannot parse at the first reading, or whose "he", "it", "them", "you" you cannot assign;
- a phrase that means something else today, sounds comic, bureaucratic, slangy; translated grammar rather than Hebrew;
- a biblical phrase that announces itself; a jump of register;
- a rite that does not hold together: who does what to what, and why the next line follows;
- in introductions, headings, footnotes: anything unclear, repeated, or larger than the text it stands on; a word that needs a footnote and has none, or has it only at a later place.
A fixed string that returns: note it once. Step 1 for a whole text before step 2 for it.

## Step 2: decide each place against the source
Read `run-5--translator-brief.md` §2, §3, `<K>/renderings.md` §13, and `run-5--reviewer-brief.md` "The commonest slips so far". For each note open the entry in the annotated file (`annotated-<KEY>.rtl.md`: line, פירוק, notes) and `<DATA>/<KEY>--for-blind.txt`. Fix what can be made clear **without leaving the source**: vocalize a word, change the order, put a noun in `( )`, take another Hebrew word the corpus allows (`grep <KEY> '<regex>'`, `lexmap`, `prec`: does another lemma have it?).
The `>` line and its פירוק together; a fixed string in every copy, in all three texts, or in none. A strangeness that is the text's own stays; if a reader needs it, a short footnote (`- **הערת שוליים:** …`, at the first occurrence).
Introductions: `translation--intro-<KEY>.rtl.md`; the head: `translation--head.rtl.md`. Check every sentence of them, of the headings and of the **Key findings** in `project.md` against the lines: they may not say more than the lines do.

## Step 3
Read the changed lines again in their context, for new misreadings. Then `build` (it is yours this time), `verify <KEY> --strict` for the three (0 problems), `python3 -I <R>/tools/check_bible_quotes.py <files>` (0).

## Deliver
`<project folder>/review-last-reading.md` for each text: how many places noted, how many `>` lines changed; the notable ones (at most twelve, before → after, why); what was left and why; every changed label; **a list of the misheard words, bare form → what it was heard as** (they become traps in the verifier). Report in under 400 words.
