# Translator brief: Western Zhou China (Round 11 run 6, 2026-12-23)

The coordinator's prompt says which keys are yours. Paths are relative to `סין-של-תקופת-הברונזה/`; the folder root is `..`. Run scripts with `python3 -I -B`.

## 0. Read first (binding, in this order)
1. `../translation-guidelines.md`: §1, §3, §5.2 (the ★ rules; "Reserved words"; "Consistency"; "Reading the sources critically"), §6.1, §6.2, §6.4, §6.8, §7.2. Skip the rest.
2. `renderings.md` (whole), the head of `zhou_tools.py` down to `TRAPS` (the fixed strings and gates), `corpus.md`, your project's `project.md`.
3. The files drafted before yours: `grep`, `conc` and `lexmap` show their words.

## 1. For each statement (hexagram statement, line) or bronze sentence
1. `zhou_tools.py lines KEY FROM TO`: the text, the variants, Unihan's glosses. `char 孚`, `conc '…'` (every occurrence here and in 800 bronzes: **usage decides over a gloss**). A hard word: Wiktionary
   (`curl -sS "https://en.wiktionary.org/w/index.php?action=raw&title=<char>"`, one page at a time, a few seconds apart).
2. Form your own reading and **write your line to disk**. Only then open `comm 24.3` (the commentaries: Wang Bi, Li Dingzuo, Zhu Xi) and `legge 24` (Legge 1882). They are the later, moral reading: they correct a word, they do not give the sense.
   Where Legge or the commentators read another thing, one clause in **תרגומים**.
3. **Translate the Bronze-Age sense:** a concrete image and a verdict on it. Terse Chinese stays terse Hebrew: no explaining word without `( )`, no "one should", no subject the text lacks.
   Where the later moral reading parts from it, **הערות** says so in one sentence. Where the sense is open, translate the likelier, mark `?` or `*…*`, and give the other in **הערות**.
4. **Never from memory:** no quotation of Rutt, Shaughnessy, Kunst, Wilhelm, Waley, Karlgren or any © translation; no excavated variant (Shanghai Museum, Mawangdui, Fuyang) – we have no open source for them. A modern reading may be named as
   "קריאה מודרנית" without a name and without quotation marks. Legge and the commentaries are quoted only from the tool's output.

## 2. The rules (guidelines §5.2 ★)
- ★ **Unvocalized, plene, from the first line** (`שואל`, `ציווה`, `מאוד`, `זוהר`). Vocalize names (first occurrence in the file; the ★ names always) and a word that would be misread. No vav-consecutive.
- ★ **Do not touch** the `###` label, the backticked line, or a prefilled formula clause (its sentence punctuation you may fit to the statement: `,` `.` `:` `;` `–`). A formula that cannot stand in its context: write what is right and add a line to `exceptions.tsv`
  (tab-separated: key, label, `formula` or the term's name, the reason). The same for a term. Use it rarely, and never to avoid the work.
- ★ **One source word = one Hebrew word** (`TERMS`, §4–§5 of the renderings; `grep` before fixing a new one). The hexagram's name-word keeps its root inside the lines. Identical clauses get identical Hebrew (`verify` notes them).
- ★ **Reserved words** (§7) also in notes, headers and intros. A gate that blocks the plain right word is a bug: write the plain word and report it.
- ★ **Brackets:** `( )` a word added for sense; `[…]` a lost graph (□); `?` / `*…*` uncertain. Never a bracket inside a word.
- ★ **Bible verses:** print before quoting (`python3 -I ../tools/check_bible_quotes.py --show "איוב" "לח א"`), quote as `` `…` (איוב לח:א) `` with the book's name, then run the checker on your file. **China never met Israel**: every parallel is
  [equivalent] or [divergence] and says "מוטיב משותף" – never a source, never [cognate]. Only a real meeting of thought or image: most statements have none. Do not hunt.
- A famous claim (the authorship of King Wen, "the oldest …", "the first mention of China") is a claim: say who says it, or leave it out.

## 3. The entry
```markdown
### 24.3a
`六三：頻復，`
> שש במקום השלישי: שיבה אחר שיבה,
- **פירוק:** `頻` – "repeatedly; at the water's edge" ("אחר"); `復` – "come back" ("שיבה").
- **תרגומים:** Legge: "…" – only where it differs in sense.
- **הקבלה:** [equivalent] … (rare)
- **הערות:** the image on its own terms; a disputed reading; where the later reading parts.
```
- **פירוק** in every drafted entry: each content word as `` `字` – "gloss" ("the Hebrew") ``, joined by `; ` (`lexmap` reads this shape: straight quotes, the Hebrew exactly as in the line). Prefilled clauses have theirs already.
- **הערות**: for the statement as a whole, on its first or most telling clause – not on every clause. Two or three sentences at most; a crux may have more. The ancient hearer: what is this animal, tool, rite, rank? why is it lucky or not?
- A repeated line: "כמו 9.0b" and what is new.
- The Zhouyi: `verify` wants the line name (`שש במקום השלישי:`) or the hexagram's name at the head of the first clause; it is there already. Replace only `טרם תורגם`.
- The bronzes: `lines` shows the two transcriptions where they differ (`W` zh.wikisource / zh.wikipedia, `B` BIRD). Weigh each: every difference that changes the sense goes into the entry as **- **נוסח:** …** (which graph, who reads what, why ours). The base line itself is the coordinator's:
  report a better reading, do not change it. Add `##` section headings (Hebrew) before the first entry of each section, and write `2-כתובות-הברונזה/translation--intro-KEY.rtl.md`: 4–8 lines, no heading, no bold opening: what the vessel is, who speaks to whom, when, what happens;
  what is damaged or disputed. The wikitext in `../sources/Wikisource-zh--Western-Zhou-bronzes/raw/` has the facts of each vessel.

## 4. Deliver
1. Save every hexagram or inscription to its file **as soon as it is drafted** (edit the file in place; a script of exact replacements is fine).
2. Then three passes over your part: fidelity (every word, every negation), consistency (`lexmap`, `verify`'s notes), the Hebrew read aloud.
3. `verify KEY` 0 problems; `check_bible_quotes.py` 0 on your files.
4. In your project's `project.md`, append `## Part <keys>`: **Proposals** (every new recurring word: Chinese → Hebrew, where), **Open readings** (label, the choice, the alternative), **Findings** (what the text shows of its people; 3–6 lines).
5. Do not edit `renderings.md`, the tool, or another key's file; do not run `build`; never git.
Report in under 250 words: what is done, gate bugs, base readings to change, the strongest findings.
