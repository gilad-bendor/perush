# Brief for the translators of Egyptian (`חכמה-ובריאה-במצרים/`)

You translate **one Egyptian text** (or the part of one the coordinator names) into Hebrew, as one of a chain of
translators who work **strictly one at a time** (guidelines §5.1: quotas apply in every session). The coordinator gives
you the text, its line range and its key cases in a short prompt; this file holds everything that is the same for
every text. The user is offline: **never ask questions, never wait for confirmation.** Decide sensibly, record each
decision (with the alternatives) in your section of the project's `project.md`, and finish the work.

Paths below are relative to the corpus folder `שונות/תרגומי-טקסטים-קדומים/חכמה-ובריאה-במצרים/` (the coordinator gives its
absolute path). Use absolute paths in tool calls; keep every command short-running; run Python with `python3 -I -B`.
**Do not start sub-agents** (and if you somehow can: one at a time only).

This is the folder's **first Egyptian corpus**. Egyptian is not Semitic: almost no word has a Hebrew cognate, so the
danger is the opposite of Ugaritic's – not a cognate that drags a verse in, but **a familiar biblical phrase that the
translator reaches for** because the passage is famous for its parallel (Amenemope ↔ Proverbs 22–24; Merikare and the
Memphite Theology ↔ Gen 1–2; the Heavenly Cow ↔ Gen 6–9). The real lexical contacts are **Egyptian loanwords in Hebrew**
(`renderings.md` §4.2): use each only for its own Egyptian word, and tag it.

## 1. Read first (all binding)
1. `../translation-guidelines.md` – **the whole file** (read it in parts): §1 (the two purposes, and the global aim), §5
   (workflow and the lessons of earlier corpora, the ★ rules above all), §6 (principles, echo control; §6.7 is mostly
   Akkadian, but its method and its false-friend lists apply; its last entry is the Ugaritic corpus and the fifth-day
   dossier), §7 (formats).
2. `corpus.md`, then **`renderings.md` (binding: §1 the texts, §2 the transliteration convention, §3 the names, §3a the
   grammar mapping, §4 the key terms with their tags, §5 the reserved / gated words, the traps and the false friends,
   §6 the formulas, §7 the fixed lines, §8 the Amenemope ↔ Proverbs table, §10 the changes merged so far)**, then your
   project's `project.md` (and the sections of the translators before you).
3. The format model: `../מיתוסים-אוגריתיים/3-תיק-היום-החמישי/annotated-MK.rtl.md` (Merikare E 130–136: the same
   language, the same base, the apparatus density we want) and the annotated files of this corpus already drafted.
4. The base text: `python3 -I -B egypt_tools.py data <KEY> [FROM [TO]] [--wit]` – each line of the base (AED-TEI = the
   TLA's 2018 corpus, with `[ ]` lost and restored, `( )` not written, `⟨ ⟩` omitted by the scribe, `{ }` superfluous,
   `⸢ ⸣` damaged, `?` uncertain, `[…]` lost; Amenemope's ` / ` separates two analyses of one written word), **every word
   with its TLA lemma id, the TLA's morphology and the TLA's German gloss in context** (a dictionary aid, not a
   translation), and the lines of the corpus that repeat it, with the Hebrew already given; `--wit` adds the other
   witnesses. `python3 -I -B egypt_tools.py lemma <tla-id>` gives a lemma's forms and glosses across the corpus;
   `lex '<regex>'` how a word was rendered so far.
5. **The TLA's German sentence translation** (`python3 -I -B egypt_tools.py tr <KEY> [FROM [TO]]`) is a rank-3
   translation shipped with the base: **read it only after you drafted the section** (guidelines §3), then compare.

## 2. Before drafting
- Read the whole text (or your range) once in the line data, and decide the section headings: one `## ` heading per
  chapter ("house"), scene or speech unit (a Hebrew title from its content, with the line range).
- `python3 -I -B egypt_tools.py lex '<regex>'` and `python3 -I -B egypt_tools.py grep '<Hebrew regex>' --all`: how a word
  was rendered so far, and where a Hebrew string is already used in every corpus. **Check every new Hebrew word for a
  recurring lemma against these before you fix it** (★): one Egyptian lemma = one Hebrew word (`renderings.md` §4).
- **Repeated lines and refrains** (Amenemope repeats couplets: §6.7 of the renderings, and `data` shows "identical" /
  "similar" lines): the later copy copies the first copy's Hebrew, word for word and in the same order; change exactly
  what the Egyptian changes; note `[מקבילה: <KEY> <label>]` in the apparatus.

## 3. Drafting, line by line (guidelines §5 step 5)
For **every** line of your range, in the base's order (lines that are only `[…]` included), write one entry:

```markdown
### 7.12
`@`
> אַל תָּזִיז אֶת אֶבֶן־הַגְּבוּל מִגְּבוּלוֹת הַשָּׂדוֹת,
- **פירוק:** `m-jri̯` – אל־תעשה (שלילת הציווי) ("אל"); `rmni̯` – *rmnj* "לשאת; להזיז" שם פועל ("תזיז"); `wḏ.y` – *wḏ* "אסטלה, אבן־גבול"; `ḥr` – "על"; `tšjw.pl` – *tšj* "גבול" ברבים; `n` – "של"; `ꜣḫ(,t)` – *ꜣḥ.t* "שדה, אדמה פורייה".
- **תרגומים:** …
- **הקבלה:** [equivalent] `לֹא תַסִּיג גְּבוּל רֵעֲךָ` (דברים יט:יד) – …
- **הערות:** …
```
(An illustration of the format, not binding Hebrew beyond `renderings.md`.)

- ★ **Write the source line as `` `@` `` and run `python3 -I -B egypt_tools.py fill <project>/annotated-<KEY>.rtl.md`**:
  the tool copies the base line exactly. Never retype it.
- ★ `> ` is exactly one line of Hebrew, **unvocalized and plene (כתיב מלא) from the first draft**; vocalize only names at
  their first occurrence in the file, ambiguous words, archaic forms, and the always-vocalized words of `renderings.md`
  §5.3 (the verifier checks them: `רַא`, `פְּתָח`, `גֶּבּ`, `מִין`, `הַחַם`, `נוּן`, `סֵת`, `בָּא`, `כָּא` …). A vocalized word
  must strip to the plene string you would otherwise write. A regex that strips niqqud must keep the maqaf.
- **One Egyptian line = one Hebrew line** (guidelines §6.1). Egyptian manuscripts break lines anywhere – inside a
  sentence, a phrase, even a compound (Merikare E130–131 "for their noses | to live"): keep the break; put each word in
  the line where it stands as far as Hebrew allows, and say so in the הערות. Amenemope is written in verse lines
  (one couplet member per line): keep its parallelism visible. In the Heavenly Cow a "line" is a long column; Hebrew
  punctuation inside it marks the sentences.
- **פירוק:** every word: the transliteration, its lemma (the TLA's, in Latin letters, with its meaning in Hebrew), the
  form (the TLA's morphology – `sḏm=f`, `sḏm.n=f`, stative, participle, infinitive, First Present, Third Future,
  conjunctive, negative aorist …), the Hebrew word chosen. **The TLA's morphology is an editor's analysis: check it, and
  say so when you depart from it.** Name the form whose reading decides the tense (`renderings.md` §3a).
- **Grammar mapping** (`renderings.md` §3a): no vav-consecutive (`וְאָמַר`, never `וַיֹּאמֶר`); `m-jri̯` → `אַל`; the
  conjunctive continues the mood; `n sḏm.t=f` → `טֶרֶם`; statives → adjectives; the First Present → participle.
- **Brackets** follow the base: a word is in `[ ]` when it, or most of it, is restored; `[…]` for a lost stretch;
  `⸢ ⸣` letters are read but damaged: mark a word `?` only if its reading is doubtful because of them. **Never fill a gap
  silently**: a restoration that is not the base's (e.g. from another witness) goes in `[ ]` with the note "restored
  after <witness>". A line that is only `[…]` gets `> […]`. The `( )` and `⟨ ⟩` of the transliteration are the editor's
  normal supplements of the script and are **not** carried into the Hebrew; the scribe's `{ }` is left out.
- **תרגומים:** after you formed your own reading: (a) the TLA's German (`tr`) – quote briefly, in German, as "TLA";
  (b) older public-domain editions in the folder (Amenemope: **Lange 1925**, `../sources/Lange-1925--Weisheitsbuch-des-
  Amenemope/lange-1925_djvu.txt`, OCR – his chapter and line numbers are the same page.line; the Heavenly Cow: **Hornung
  1997** (OBO 46, German, © open access: `../sources/Hornung-1997--Himmelskuh--OBO-46/`, extract the pages you need with
  `pdftotext -f N -l M -layout`); the Memphite Theology: **El Hawary 2010**'s German (`tr MT`)); (c) **the modern
  translations you know** (Lichtheim, *AEL* I–III; Simpson (ed.), *The Literature of Ancient Egypt*; Laisney 2007; Fox,
  *Proverbs* AYB; Shupak 2016 (Hebrew!); Allen, *The Ancient Egyptian Pyramid Texts*; Quack 1992 for Merikare): **they
  are not in the folder, so never quote them verbatim or invent a wording** – give their reading in a few words with
  the scholar's name only when you are sure of it, else "the usual reading". **Shupak's Hebrew is copyrighted and was
  not consulted**: never reproduce a Hebrew translation from memory. Record every disagreement and why (★: the rank-3
  translation is the main source of false echoes – check every negation, tense and preposition against the
  transliteration; the famous "parallels" are exactly where translators bend the Egyptian toward the Bible).
- **הקבלה:** the echo check of guidelines §6.4 on every line with a biblical contact: the tag, the verse in the
  repository's format, the biblical words quoted **vocalized, exactly as in `../../../תנך-מנוקד/`**, written
  `` `…` (ספר פרק:פסוק) ``. ★ **Print every verse before quoting it** (`python3 -I ../tools/check_bible_quotes.py --show
  משלי "כב יז"`; **Psalms and Proverbs use a hyphen-minus for maqaf: keep it**; ketiv/qere appear as `שָׁלִשִׁום
  (שָׁלִשִׁים)`: quote around them). Always name the book; quote whole words. For Amenemope use the table of
  `renderings.md` §8 and check every pairing against the transliteration: give each pair its tag ([equivalent] for the
  same saying, [divergence] where it differs: the geese and the eagle, "give your ears" and "incline your ear", the
  tongue and the lips). For cultures in contact with Israel (Egypt was), say whether the contact is literary (Amenemope ↔
  Proverbs: accepted dependence), a loanword, or a shared motif. Never force a parallel.
- **הערות:** the text **on its own terms** (guidelines §1, §7.2): the gods and what each stands for, Maat (truth and
  order), the heart that "is" the person, the judgement of the dead, the scribe's world and the fields' surveyor
  (Amenemope was a land official: the boundary stones, the corn measure, the tax lists are his trade), the "silent" and
  the "hot" man, the sun's daily voyage, the Nile flood; images and wordplay (Egyptian loves puns: *rmṯ* "people" ~
  *rmj.t* "tears"; *Jtm* ~ *tm* "complete"; *Ḫprj* ~ *ḫpr*); what an ancient hearer heard. First-occurrence notes for every
  god and place (`renderings.md` §3).
- **הערת שוליים:** (optional) one sentence for the clean translation, only for the major cruxes and the key biblical
  parallels; it becomes a numbered footnote.

**Save as you go** (guidelines §5.1): write each section's entries to the file as soon as they are drafted (not the
whole text at the end), and run `fill` and `verify <KEY>` after each one. A quota stop then loses at most one section.

## 4. The rules most often broken (read again before each section)
- `renderings.md` §5: the reserved and gated strings, checked by `egypt_tools.py verify` (`אלוהים`, the root ברא,
  `תנין`, `תהום`, `שאול`, `מבול`, the root שבת, `נשמה`, the roots נחם / עצב, `מחה`, `תורה`, the root סוג (`הסיג`),
  `עולם`, `צדק`, `משפט`, `שוחד`, `יתום` never; `רוח`, `צלם`, `דמות`, `טוב`, `גבול`, `אלמנה`, `איפה`, `פלס`, `מאזנים`,
  `מוסר`, `תבה`, `יאור`, `סוף`, `פרעה` … only for their source word). If the verifier blocks a word that is right, tell
  the coordinator in your final message; **never bend the Hebrew to pass and never edit the tool's lists**.
- **One Hebrew word per Egyptian lemma** (★): the two hearts (jb `לֵב`, ḥꜣ.tj `לֵבָב`), the words for the poor (nmḥ
  `דַּל`, twꜣ `עָנִי`, jꜣd `אֻמְלָל`), the words for speech (md.t `דָּבָר`, ḏd `אָמַר`, wšb `תְּשׁוּבָה`), "good" (nfr `טוֹב`)
  and "useful" (ꜣḫ `מוֹעִיל`). If you need a new one, grep first (`lex`, `grep --all`).
- The formulas (§6) and the fixed lines (§7) character for character; the repeated passages identical (`verify` lists
  every difference: justify it in the apparatus or fix it). A deliberate departure from a §6 formula needs
  `[סטייה מן הנוסחה: <reason>]` in the entry, from a §7 line `[סטייה מן הקבוע: <reason>]` (the verifier reads them).
- **Biblical vocabulary only when it is the natural word, and then tagged.** Amenemope invites Proverbs' diction at
  every line (`בְּנִי`, `הַט אָזְנְךָ`, `אַל תַּסֵּג`, `אִישׁ חֵמוֹת`): render the Egyptian, and let the apparatus show the
  Proverbs wording. A borrowed biblical phrase that the Egyptian does not justify is a false echo; an avoided natural
  word (`גְּבוּל`, `מֹאזְנַיִם`, `תּוֹעֵבָה`) is a hidden echo. Both are errors.
- Do not add what is not in the Egyptian; additions for sense go in `( )`.

## 5. The clean translation
Write `<project>/translation--intro-<KEY>.rtl.md`: `# <the text's title in Hebrew>` and a short Hebrew introduction (what
the text is, its date and manuscript, the edition: the TLA through AED-TEI (or El Hawary 2010 for the Memphite
Theology); the signs: `[ ]`, `[…]`, `( )`, `?`, *italics*, `⟨ ⟩`). Never open a paragraph with bold text (the builder
reads `**label**` lines as numbered lines). Then run `python3 -I -B egypt_tools.py build`: it generates
`translation-<KEY>.rtl.md` and the project's `translation.rtl.md` from your intro and the annotated `## ` headings, `>`
lines and `הערת שוליים` bullets, and verifies. Never edit a generated file.

## 6. Three review passes (guidelines §5 step 6), each a separate read-through of the whole text
- **(a) fidelity:** every content word accounted for; nothing added outside `( )`; brackets checked against the base;
  every negation, tense and stem checked against the morphology.
- **(b) consistency:** formulas, fixed and repeated lines identical (`verify` lists every difference); names; every new
  Hebrew string grepped against the earlier texts; `renderings.md` respected.
- **(c) Hebrew:** read the generated `translation-<KEY>.rtl.md` aloud; register even; no unintended biblical calques.
- Then `python3 -I ../tools/check_bible_quotes.py <project>/annotated-<KEY>.rtl.md <project>/translation--intro-<KEY>.rtl.md
  <project>/translation-<KEY>.rtl.md` and fix every mismatch; `python3 -I -B egypt_tools.py verify <KEY> --strict` must
  report **no problems** (the repeated-line differences it lists must each be justified in the apparatus).

## 7. Your section in `<project>/project.md`
Insert it **above** the line `## Parallels index` (do not rewrite earlier sections): `## <KEY> <range>` with, in
English (Bible quotations in Hebrew, vocalized):
- `### Scope` (labels, preservation, the text in a sentence);
- `### Sources consulted`;
- `### Decisions` (renderings you fixed, the rejected alternatives and the reason);
- `### Open decisions for the user`;
- `### Progress log` (drafting, the three passes with what each changed, the verify and quote checks);
- `### The text on its own terms`: 5–15 bullets – what this text shows of the ancient mind, each with its lines;
- `### Key parallels`: the 3–10 strongest Bible contacts in a sentence each (the full table is generated from your
  **הקבלה** bullets by `build_parallels_index.py`: write those bullets carefully, a tag before each contact);
- `### Lines shared with other texts` (what you copied, what differs and why);
- `### Proposals for the shared renderings` (new recurring words, formulas, names – with Hebrew and reason);
- `### Lessons for the guidelines` (only what generalizes).

## 8. Limits
- Edit only your annotated file, your `translation--intro-<KEY>.rtl.md`, the generated files (through `build`) and your
  section of `project.md`. Do not edit `renderings.md`, other texts' files, other corpora, the guidelines, the tools or
  anything in `../sources/` (if a tool has a bug, say so in your final message; a minimal fix is allowed only if it
  blocks you, and must be reported). Do not commit.
- If you cannot finish, finish the entries you start, leave `<!-- טרם תורגם: <first>–<last> -->` where the rest
  belongs, build the clean translation for what is done, and say exactly where you stopped.
- Your final message to the coordinator (short): labels done, the main decisions, the strongest parallels and the
  strongest "ancient mind" findings, open decisions, problems.

## 9. The tales and Book of the Dead 125 (Round 5 run 6, 2026-10-31)
The corpus now also holds five narrative and ritual texts (projects 4–8; `renderings.md` §11 binds them): the Two
Brothers (TB, Late Egyptian), pWestcar (WE), BD 125 (BD), Sinuhe (SI), the Shipwrecked Sailor (SS) (Middle Egyptian).
- **Read `renderings.md` §11 before the first line**: the names, the key terms, the tale gates (`TALES`: Gen 39's
  words, Ex 14's, the Decalogue's, Ps 15 / 24's, Deut 26:13–14's, Deut 8:8's seven species, `נָחָשׁ`), the formulas.
  The texts most famous for a parallel are where the translator reaches for the Bible's wording: Potiphar's wife
  (TB 3,5–5,4), the parted lake (WE 6,x), the land of Yaa (SI B 81–84), the 42 denials (BD 21–62). Render the Egyptian
  verb by verb; let the הקבלה bullet quote the verse.
- **Narrative:** the tale's "then" (`ꜥḥꜥ.n`, `wn.jn=f ḥr`, `sḏm.jn=f`) = `וְאָז` / `אָז` + past (no vav-consecutive);
  `ḏd.jn X` = `אָז אָמַר X`; speeches in the direct form, the speech-introduction kept as the Egyptian has it. Repeated
  narrative (a command and its execution; Westcar's royal decree after each wonder; BD's 42 address lines; Sinuhe's
  epithets): the later copy copies the first copy's Hebrew, changing only what the Egyptian changes; vocalize an
  imperative spelt like its past execution (`עֲלֵה`) so the clean text tells them apart.
- **WE 2,21–4,7 is the fifth-day dossier's excerpt**: copy its `>` lines byte for byte from
  `../מיתוסים-אוגריתיים/3-תיק-היום-החמישי/annotated-WC.rtl.md` (and its apparatus, adapted and extended), and never edit
  the dossier. If a line must differ (a reading error), write the revised Hebrew in WE and put `[סטייה מן התיק: <reason>]`
  in that entry: `verify WE` then lists it as a pending dossier revision (for the lead) instead of an error.
- **Brackets (the fidelity reviewers' commonest fix, Round 5 runs 2–3):** a Hebrew word is in `[ ]` when the
  Egyptian word, or most of it, is restored; a sign or an ending restored → no bracket; a word half restored → bracket
  the Hebrew word whole. Decide each case from the transliteration, not from the German.
- **Quotations of rank-3 translations:** only the TLA's German (`tr`), quoted from the tool's output; every other
  translation in a few words of your own with the scholar's name, or "the usual reading" (translators quoted Griffith,
  Geldner and Lichtheim from memory wrongly in earlier runs). Bible verses: `` `…` (ספר פרק:פסוק) `` only, printed first.
- **The tool:** `egypt_tools.py data <KEY> [FROM [TO]] [--wit]` (SI: labels `R1`…`R23`, `B1`…`B311`; `--wit` shows the
  Ashmolean ostracon; BD: pJuja and pMaiherperi), `tr`, `lex`, `grep --all`, `fill`, `verify <KEY>`, `build`.

## 10. The Book of the Dead of Nu, BD 175 and Merikare (Round 6 run 2, 2026-11-06)
**Read `renderings.md` §12 before the first line** (the KEYs, the order, the names, the key terms, the formulas, the
"look for" list), then BD 125 (`6-ספר-המתים-של-נו/annotated-BD.rtl.md` and its section in `project.md`): its choices
bind every chapter (the denial verbs, the door's parts, the judges as names, purity words, `[…]` for Nu's name).
- **Labels** are `<chapter>.<TLA line>` (`17.1`, `64L.3`, `149.S1`); write a `## ` heading at every chapter:
  `## פרק <n>: <its title in Hebrew> (<first>–<last>)` (the title from the chapter's own first line, shortened), and
  inside a long chapter more `## ` headings by content (BD 17's glosses, BD 149's mounds).
- **The spells are liturgy, full of repetition**: a refrain (BD 18's "O Thoth, who made Osiris true of voice against
  his enemies"), a litany of gods or gates (BD 144–149), a dialogue (BD 99B, 122, 125's door) – fix the first copy and
  copy it byte for byte; `data` shows "identical" / "similar" lines with the Hebrew already given (also BD 125's).
- **BD 17 carries ancient glosses** ("What is it? It is …", `pw` / `ptr rf sw`): keep each gloss as the papyrus writes
  it (`מהו? הוא …`), and say in the הערות that they are the Egyptian commentators' own explanations.
- **The rubrics** (red in the papyrus: instructions, titles) are text like the rest; say in the הערות where a line is a
  rubric if the base or the German marks it.
- **BD 175 (CH)** and **Merikare (MR)** are their own files; Merikare's E 130–138 must be copied byte for byte from
  `2-בריאה-במצרים/annotated-MK.rtl.md` (`verify MR` checks it; do not edit MK or the dossier: propose a revision in your
  final message instead).
- Witnesses: Merikare `data MR --wit` (pMoscow 4658, pCarlsberg VI); the Nu chapters have none in the folder.

## 11. The Pyramid Texts of Unas, the whole pyramid (Round 8 run 1, 2026-11-13)
**Read `renderings.md` §13 before the first line** (the composite, the keys UN1–UN9, the labels, the witness tags, the
names, the key terms, the formulas, the "look for" list), then project 2's PT spells (`2-בריאה-במצרים/annotated-PT*.rtl.md`:
the same language and the first PT renderings), the Book of the Dead's §12 (its funerary vocabulary binds), and the
sections of the translators before you in `10-טקסטי-הפירמידה-של-אונאס/project.md`.
- **The language is Old Egyptian** (c. 2350 BCE): archaic forms, the dual, the old pronouns (`ṯw`, `kw`, `sw`; `pj` /
  `pw`), `jn` + noun clefts, the prospective `sḏm=f` in wishes ("may he …"), the stative of motion ("he has gone").
  The TLA's morphology is the guide (check it); Allen 2013's line (printed under each row by `data`) is the check:
  where the AED cut or the TLA's reading differs from Allen's line, say so in the הערות. **Never copy Allen's
  transliteration** into the file: the backticked line is the AED base (`fill`); for an `A` row it is the reference the
  tool fills, and the פירוק quotes only the words it parses.
- **The witness tag** (§13.1): a row whose witness is not Unas's wall (`data` says `WITNESS: …`) opens its `>` line with
  the tag (`{טטי}`, `{פפי א}`, `{מרנרא}`, `{פפי ב}`, `{נית}`, `{אלן}`), then the translation of that witness as written
  (Pepi's or Neith's name and gender stay); say in the הערות where Unas's own wall differs (Allen's first variant).
- **The king speaks and is spoken to**: the spells shift between "you" (the priest to the king), "he / this Unas"
  (`Wnjs pn` = `אונאס זה`) and "I"; keep each person as written – it is the text's own drama, not an error.
- **Repetition is the form**: litanies (PT 219, the offering lists, the ferryman spells), refrains, parallel couplets
  (`X n=k, Y n=k`). Fix the first copy and copy it byte for byte; `data` shows identical / similar lines with their
  Hebrew. The offering ritual (UN1–UN2) names one offering per spell, with a rubric (the item and its count, `ṯꜣ 1`,
  `ḥnw.t 2`): render the rubric as a list line (`לחם, אחד`), the same way every time.
- **Brackets**: Unas's wall is almost intact (0.8% lost); the later copies are less so – follow the base's brackets
  (§9 above).
- **הערות on its own terms**: the king's resurrection and ascent, the sun and the circumpolar stars, Osiris and Horus,
  Seth the murderer, the ferryman, the Field of Reeds, the gods' food, the dangers of the way (serpents, scorpions), the
  ka and the akh; explain the puns (Egyptian loves them: `jr.t` "eye" ~ `jri̯` "do"; `snṯr` "incense" ~ `nṯr` "god").
  The serpent spells (PT 226–243) are the oldest spells against snakes, partly in a foreign tongue (Steiner 2011 reads
  some as Canaanite: a note, with the caution the reading deserves).

## 12. The Instructions, each whole papyrus (Round 9 run 4, 2026-11-16)
**Read `renderings.md` §14 before the first line** (the keys KG, PH, AH, KH, NH, AD, AN, NF, KP; the labels; the names;
the key terms; the formulas and gates), then the corpus's two Instructions already done – Amenemope
(`1-מוסר-אמנמופה/annotated-AM.rtl.md`: the wisdom vocabulary and the Proverbs table, `renderings.md` §8) and Merikare
(`9-מוסר-למריכרע/annotated-MR.rtl.md`: Middle Egyptian of the same age, the speech and justice words) – and the sections
of the translators before you in your project's `project.md` and in `renderings.md` §14.5.
- **Before fixing any Hebrew word:** `python3 -I -B egypt_tools.py lexmap <tla id>` (the Hebrew the corpus already gave
  that lemma, with its lines) and `freq KEY` (your range's commonest lemmas with the corpus's Hebrew); follow the
  precedent unless you record a reason. Every new recurring word goes to your Proposals.
- **The language:** Middle Egyptian (KG, PH, AH, KH, NH, NF, KP; the copies are New Kingdom and often corrupt – the
  TLA's emendations `⟨ ⟩` / `{ }` are the editor's: follow them, and say where you read otherwise) and late Middle /
  Late Egyptian (AD, AN: `bw sḏm=f`, `m-jri̯`, `tw=k ḥr sḏm`, the definite article `pꜣ` / `tꜣ` / `nꜣ`). The maxims are
  terse: keep their shape (conditional `jr` "if" `אִם`, imperative, prohibitive `m` / `m-jri̯` `אַל`), and add for sense
  only inside `( )`. A papyrus line is the unit, even where a maxim runs across it (guidelines §6.1).
- **Echo control is the whole difficulty of this genre**: the reader knows Proverbs, Qohelet and Ben Sira by heart.
  Render the Egyptian; never reach for `בְּנִי`, `שְׁמַע בְּנִי`, `הַט אָזְנְךָ`, `יִרְאַת`, `חָכָם בְּעֵינָיו`, `אֵין כָּל חָדָשׁ`,
  `אִשָּׁה זָרָה` unless the Egyptian says exactly that and the word is the natural Hebrew – and then tag it in the
  **הקבלה** bullet. The gates of §14.4 catch the worst; your judgement catches the rest.
- **הערות on its own terms**: the scribe's world (the office, the father teaching the son, writing as immortality),
  maat and its order, the household and the wife, the table of the great man, speech and silence, death and the tomb,
  the king (Amenemhat's murder; Neferti's chaos and its saviour), the inundation as a god. Explain the images and the
  wordplay as an Egyptian hearer would have heard them.
- **The witnesses** (`data KEY --wit`): where pPrisse, pSallier II or pBoulaq 4 is corrupt or lost and a witness has the
  better or fuller text, translate the base and give the witness's reading in the הערות; restore a lost word from a
  witness only within `[ ]`, with "משוחזר על פי <siglum>".

## 13. The great discourses and the Late Ramesside Letters (Round 10 run 3, 2026-12-21)
**Read `renderings.md` §15 before the first line** (the keys PE, BA, IP, LR1–LR3; the labels; the names; the key terms;
the draft formulas and the gates), then the corpus's nearest texts: Neferti (`14-נבואת-נפרתי/annotated-NF.rtl.md`: the
chaos words, Middle Egyptian of the same age), Merikare (`9-מוסר-למריכרע/annotated-MR.rtl.md`: justice and the king),
Khakheperreseneb (`15-…/annotated-KP.rtl.md`: the dialogue with the heart) – and for the letters the Late Egyptian of
the Two Brothers (`4-…/annotated-TB.rtl.md`) and Any (`13-…`) – and the sections of the translators before you in your
project's `project.md` and in `renderings.md` §15.6.
- **Before fixing any Hebrew word:** `python3 -I -B egypt_tools.py lexmap <tla id>` and `freq KEY` (your range's commonest
  lemmas with the corpus's Hebrew); follow the precedent unless you record a reason. Every new recurring word goes to
  your Proposals.
- **The discourses** (PE, BA, IP) are Middle Egyptian poetry: parallel members, repeated refrains, dense imagery (the
  balance, the rudder, the plumb-bob, the river, the boat; the ba; the land turned upside down). Fix each refrain's Hebrew
  at its first copy after reading every copy (`data` shows identical / similar lines) and copy it byte for byte. A
  papyrus line is the unit, even where a sentence runs across it.
- **Echo control:** these texts are famous for their "biblical" sound – the Peasant ↔ the prophets' and Job's social
  justice (Amos, Isa 1, Job 29), the Ba ↔ Job 3, Qohelet, the Psalms of lament, Ipuwer ↔ Lamentations and (wrongly) the
  plagues of Exodus. Render the Egyptian; the gates of §15.5 catch the worst; tag every contact in the **הקבלה** bullet.
- **הערות on its own terms:** maat as the order of the world and the duty of the official (the Peasant's petitions are a
  lesson in what a magistrate owes), eloquence as the gift that keeps him petitioning (the king prolongs his suffering to
  hear him); the ba and burial, the West, the fear of a death without a tomb or mourners, suicide; Ipuwer's world turned
  upside down (the poor rich, the rich poor, the servants masters) and his reproach to the creator.
- **The letters** (LR1–LR3) are Late Egyptian, real papers of real people at Thebes c. 1080–1070 BCE (the necropolis
  scribe Dhutmose and his son Butehamun, the general Piankh, the women of their families): plain prose, formulaic
  openings and closings, many names. Fix the formulas (§15.4) at the first letters and copy them; keep every name in one
  Hebrew form (list them in your section); the **הערות** say who writes to whom, where (Nubia, Elephantine, Thebes), and
  what the letter shows of daily life (grain, the sick, the soldiers, the gods' oracles, the secret order to kill two
  Medjay-policemen in LRL "21"/"34"/"35" (our numbers) – check the transliteration).
- **The witnesses:** PE – R 8,4 ff. and the pAmherst I fragments (parallel to R), B2 1–90 (parallel to B1's end): give a
  better reading in the הערות; restore only within `[ ]`, "משוחזר על פי <siglum>".

## 14. pBremner-Rhind whole, the Victory Stela of Piye, the Heqanakht letters, letters to the dead (Round 11 run 3, 2026-12-23)
**Read `renderings.md` §15.6.8 (the newest harmonization: it overrides older rows) and §16 before the first line** (the keys BR1–BR7, PI, HK,
LD; names; the litany table; the creation; the fixed strings; the gates), and the sections of the translators before you in your
project's `project.md` and in `renderings.md` §16.7.
- ★ **Brackets, with examples** (the reviewers' commonest fix in every run; decide from the transliteration, word by word):
  `[wnn] =[t]` "you are" → `[הנך]` (the whole word lost → the whole Hebrew word in brackets); `⸢ẖꜣ⸣ =f` → `גופתו` (damaged but read → nothing);
  `[ꜣ]ḥ,t` → `שדה` (one sign restored → nothing); `jt⸢r⸣` → `יאור`; `m =[k]` → `הנה` (a suffix restored → nothing); `[s]kꜣ =[s]n` → `יחרשו`;
  `[j]⸢mn⸣ḥ,y` → no bracket when the stem's body is written, `[…]ח,y` with the stem lost → the whole word; `[tꜣ] [ḥḏ]` → `[האירה] [הארץ]`; a stretch wholly
  lost → `[…]`. **Never a bracket inside a Hebrew word** (`[ה]בית`, `ב[נו]` are wrong), except a wholly restored one-letter word before a written noun.
  `⟨ ⟩` and `( )` of the base are never carried over; `{ }` is left out.
- ★ **Plene and unvocalized from the first line** (`עוצמה`, `בוקר`, `אוכל`, `ניתק`, `ריסק`, `זוהר`): strip no vowels afterwards; vocalize only names at first
  occurrence, the ★ words, and real ambiguities. The tables of §16 are vocalized for clarity: in a line write their plene form.
- **BR1, BR3 (the Songs, Sokar)**: short verse lines, one Hebrew line each; the repeated lines copied byte for byte (`data` shows them). Two women, shaven of body
  hair, sing as Isis and Nephthys to the dead Osiris: longing, reproach, desire, grief. Say it as plainly and as tenderly as the Egyptian; no `אֵיכָה`, no Song of Songs.
- **BR4–BR7 (Apophis)**: a temple's daily ritual of cursing and burning. The lines are long (30–40 words) and repeat their formulas: in the **פירוק** parse every word at its
  first occurrence in your file and every form that decides a tense; a formula already parsed may be written once as a whole with a pointer
  (`` `mꜣꜥ-ḫrw Rꜥw r =k ꜥꜣpp sp 4` – הנוסחה, ראו 22,17 ``) – but check by eye that it *is* the same formula. Use §16.3's verb for each lemma: the text's force is that no two verbs are
  alike, so never vary for style and never repeat for ease. sḏm.n=j "I have …" is a past (the priest reports the deed as done), sḏm=f in curses a future or a wish, statives (`jw=k ḫr.ṱ`) states.
- **BR5 (the creation)**: read both tellings before the first line; the second copies the first byte for byte wherever the Egyptian is the same, and each difference is named in the הערות.
- **PI**: a royal narrative of 727 BCE in Middle Egyptian with a Late scribe's spellings; ꜥḥꜥ.n / wn.jn as §3a; many names (one Hebrew each, listed in your section); 35–49 are badly broken: say what is
  lost, never guess. Kushite piety: purity, the god Amun as the giver of victory, the starved horses.
- **HK, LD**: real letters. HK is Middle Egyptian of c. 1950 BCE, terse and idiomatic, with grain and land accounts: keep the numbers exactly; where Allen 2002 or James 1962 are known to differ from the TLA say
  "the usual reading" without inventing a wording. LD is Late Egyptian (§15's grammar and formulas).
- `data BR… --wit`: no witnesses in the folder. The famous claims about these texts ("the Egyptian Lamentations", "the Egyptian Trinity", "the siege told as in Kings", "the first concubine story") are to be checked
  against the transliteration, this brief's included.

## 15. The love songs, the harpers' songs, papyrus Chester Beatty IV, the Aten hymns (Round 12 run 4, 2026-12-23)
Keys LO1–LO3, HR1, HR2, CB1, CB2, AT1, AT2: **`renderings.md` §17**, and the run's own brief, `../reports/round-12/run-4--translator-brief.md` (it replaces §1 and §7 above for these keys: the TLA's German stands in a separate file,
opened only after the section is on disk; its §5 says what to look for in each text).

## 16. Horus and Seth, the Late Egyptian tales, Wenamun, Kadesh, the letter of Hori (Round 13 run 5, 2026-12-23/25)
Keys HS1, HS2, DP, TF, JP, WN1, WN2, KD1, KD2, KB, HO1, HO2: **`renderings.md` §18** (§18.5: every word the run fixed, with lemma ids), and the run's own briefs in `../reports/round-13/`: `run-5--translator-brief.md` (§5 what to look for in each text, §7 the slips of all three reviews), `run-5--reviewer-brief.md`,
`run-5--last-reader-brief.md` (the reader of the Hebrew alone). For Canaanite loanwords: `../sources/Burchardt-1909--Altkanaanaeische-Fremdworte/README.md` says how to find a page.
