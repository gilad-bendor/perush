# The Words of Ahiqar (TAD C1.1) – project

- **Scope:** the whole upper text of the Elephantine papyrus (Berlin P. 13446 + Cairo), Cowley's lines 1–223 in his
  order (cols. i–v the story, vi–xiv the sayings).
- **Base:** Cowley 1923, pp. 212–220 (PD), our transcription from the page images:
  `../../sources/Cowley-1923--Aramaic-Papyri/ahiqar.tsv` (key AH). **Consulted:** DEAPS record 12283 (Moore 2026, the
  TAD order and readings; git-ignored), Cowley's translation and notes; the Syriac and later versions only as the
  apparatus's witnesses.
- **Numbering:** Cowley's continuous line numbers; `aramaic_tools.py data AH` gives the plate / column / line of DEAPS
  (= Sachau's plates A–L; TAD's columns) for each line. Cowley's column order is Sachau's; the modern order of the
  sayings' columns differs (TAD C1.1): see the notes.
- **Status:** see the progress log below.

## Progress log
- 2026-12-19 (Round 9 run 6, translator part 1): the base transcribed from Cowley pp. 212–220 – 224 rows (lines 1–223
  less 181–183, which Cowley prints as dots, plus his fragments 197*–200*), checked against DEAPS line by line; the
  story drafted, lines 1–78 (cols. i–v), with section headings; `verify AH` 0 problems; intro written. Next: the
  sayings, lines 79–223 (part 2).
- 2026-12-19 (part 2): the coordinator's rulings applied to 1–78 (`בב` = `פתח`, `תרע` = `שער`); 1–78 swept for
  defective spellings (`היתה` → `הייתה`, `מלים` → `מילים` …) and `גבר` made `גבר` throughout (see below); the sayings
  drafted, lines 79–223 and 197*–200* (cols. vi–xiv), with a `##` heading per column and the DEAPS plate/column in a note
  at each column head; `verify AH` 0 problems, no undrafted line; `check_bible_quotes` 0; intro extended. The whole
  text is drafted; next: the review passes.

## Proposals (part 1)

**Transcription conventions (TSV), beyond brief §A:**
- Cowley's lines are bracketed at the line edges only on one side (a restoration that runs off the line's start or
  end has no partner bracket): kept as printed; the Hebrew closes each such bracket at the line's end, so every `>`
  line is balanced.
- The papyrus's saying divider (Cowley's cross sign) → `+`; Cowley's `?` after a restoration kept (`[זפתא?`); his
  overline / dot marks → `ׄ`; his fragment sigla A–H in cols. xiii–xiv left out, the fragments of one line joined by
  ` ... ` (a `#` row says so); his fragments (c)/(d) of col. xiii as rows `197*`–`200*`; 181–183 (only dots) a `#` row.
- 19: Cowley prints `יה[ו]ה` under line 19 (a wrap); his translation and Moore put it in line 20's answer. Kept in 19.
- 102: Cowley prints a small `לך` under the line (a correction?): left out of the base, to be noted in part 2.

**Fixed Hebrew for recurring Aramaic words (story; to merge into `renderings.md`):**
- `למ` (Ahiqar's quotative / asseverative particle) = `אכן` everywhere (a note at line 2).
- `קרבתא` "immediately" (Moore) = `מיד`; `באדינ` = `אז`; narrative `אחר` = `אחר כך`; `כענ` = `כעת` (kept apart from
  `כעת` = `ועתה`); `הנלו` = `הרי`; `הא` = `הנה`; `לקבלזי` = `כפי ש־`; `עלזי` = `על אשר`; `עדזי` = `עד אשר`;
  `על אחרנ` = `לאחר זמן`; `כמנדע` = `כידוע`; `כותא` = `כך`; `אפו` = `אפוא` [cognate].
- `בב` / `תרע` – **ruled by the coordinator (2026-12-19): the cognate rule wins**: `תרע` = `שַׁעַר` [cognate] (Dan 2:49
  `בִּתְרַע מַלְכָּא`), `בב` (Akk. *bābu*) = `פֶּתַח` in the court formula (`בפתח ההיכל`, lines 9, 17, 23; `בשער ההיכל`
  line 44). Applied.
  - `היכלא` = `ההיכל` (the palace; gated); `רב` / `רביא` (Nabusumiskun's title) = `רַב` / `הָרַב` (vocalized: "rabbi",
  "much"); `רבי אבי` = `רַבֵּי אבי` (Jer 39:13); `סגדוהי` (Cowley; Moore `נגרוהי`) = `סוגדיו`; `כנותה` = `כנוותיו`
  (renderings); `עלימ` = `עֶלֶם` [cognate] (vocalized); `סריס` = `סריס` [cognate].
- verbs: `רבי` D "raise" = `גידל`; `חכמ` D = `החכים`; `קומ` H = `הקים`; `קרב` D = `הקריב`; `ybl` H = `הוביל`; `שיזב` =
  `הציל` (renderings); `צפנ` H = `הצפין` [cognate, Exod 2:2]; `עדי` H "remove" = `הסיר` (not `העביר`: 2 Sam 12:13);
  `ḥyy` H = `החיה`; `qṭl` = `הרג`, `קטיל` = `נהרג`; `ḥbl` D = `חיבל` (the slander's key verb ×3); `bdʾ` = `בדה`
  [cognate, Neh 6:8]; `ʿšt` = `עָשַׁת` [cognate, Jon 1:6] (vocalized); `ḥmr` "be angry" = `קצף`; `rgš` = `רגז`
  (`רגש` Ps 2:1 in the note); `dḥl` = `פחד` (`זחל` Job 32:6 in the note; `ירא` kept free); `ghn` = `כרע`; `sgd` =
  `סגד` [cognate]; `bʿy` = `ביקש`; `škḥ` H = `מצא`; `ḥzy` = `ראה`; `mny` D = `מִנָּה`; `sbl` D "support" = `כלכל`, noun
  `סבל` = `כלכלה` (the Modern sense of `סבל` avoided, guidelines §6.7); `bzʿ` = `קרע`; `yll` H = `היליל`; `ṣwt` H =
  `האזין`, `qšb` H = `הקשיב`.
- nouns: `עבידה` = `מלאכה`; `חלפ` = `חלף` [cognate, Num 18:21] (vocalized), `חלפיכ` = `מחליפך`; `שב` / `שבא` = `שָׂב` /
  `הַשָּׂב` [cognate, Job 15:10] (vocalized); `מתא` = `הארץ`; `עדנ` = `עת`; `אתר` = `מקום`; `טור` = `הר`; `פגר` = `פגר`
  [cognate]; `נכסנ` = `נכסים` [cognate]; `זכי` = `זכאי`; `רחמנ` "merciful" = `רחמן` (the verb `רחמ` stays `אהב`);
  `ספר חכימ ומהיר` = `סופר חכם ומהיר` (renderings); `בעל עטתא טבתא` = `בעל העצה הטובה`.
- `יהוה` / `יהוו` (lines 2, 6, 19, 21; 11) = `יהיה` / `יהיו` (renderings: `יְהִי` for the jussive by sense; in the
  story they are plain futures).

**Gate / tool problems found and fixed in `aramaic_tools.py`:**
- The `צדק` gate's licence `צדק` did not match the base's `צדיק` (lines 43, 126, 128): licence now `צדי?ק`.
- The `אל` trap read `שאל` "asked" as ש + אל (line 77): the trap no longer takes the ש prefix. The trap also forces
  `אַל` (prohibitive) and `אֶל` (preposition) to be vocalized – harmless but heavy in Ahiqar, which has many `אל`
  prohibitives; the coordinator ruled to keep it (2026-12-19).

**Departures from Cowley's reading / points to check:**
- Line 41: Cowley prints `הילל` (I first misread `היליל`); line 61: `סריס` (checked on the zoomed image).
- Moore reads otherwise at many restored points; the notable ones are in the entries' הערות: 3 `בבית עזקתה` ("in the
  house of the seal", not "seal-bearer"); 10 `נגרוהי`; 11 `חינ ש[מש]` ("Shamash's favour", not "life"); 26 a forged
  letter; 60 `רב [שקה` – Ahiqar "chief cupbearer", Tobit's title (Tob 1:22) and 2 Kgs 18:17's `רבשקה`.
- 34: Cowley's restored `אכל` is left untranslated (his own translation ignores it).
- 65: Cowley prints the whole line without brackets, though Moore has only its first words: check Cowley's image
  and notes in part 2.

## Proposals (part 2)

**Changed in the story (1–78) for consistency with the sayings:** `גבר` / `גברנ` = `גבר` / `גברים` (was `איש` /
`אנשים`: lines 37, 39, 40, 42, 56, 58, 62, 67, 77), because the sayings keep three words apart: `איש` = `איש`, `גבר` =
`גבר`, `אנש` / `אנשא` = `אדם` / `האדם`. Line 52 got Prov 24:29 (`כאשר עשה לי כן אעשה לו`) as [divergence].

**Fixed Hebrew for the sayings' recurring words (to merge into `renderings.md`):**
- the gods: `שמש` = `שַׁמַשׁ` (92, 93, 138, 171; 108 `כַּשֶּׁמֶשׁ` – sun or god, noted); `אל` (god) = `אֵל` (107, 154, 156,
  161, 173); `אלהנ` = `אֵלִים` (vocalized: "rams/strong"), `אלהיא` = `האֵלִים`, `אלהא` = `האֵל`; `בעל קדשנ` = `בַּעַל
  הַקְּדוֹשִׁים` (95). The plural `אלהיא` with a singular verb (126 `יסגה`) is noted.
- the rod: `חטר` = `חֹטֶר` (81; `שבט` never; Prov 13:24 shares the verb `חשך` – [cognate] in the apparatus).
- people: `לחה` / `לחיה` / `לחיתא` "base, wicked; wickedness" = `נבל` / `נבלה` (124, 130, 134, 138, 139, 163, 164,
  198, 200; the verb `ילחונ` = `ינבלו`); `רשיע` = `רשע`; `צדיק` = `צדיק`; `כנת` (sg.) = `כְּנָתוֹ` (90, 163; pl. `כנוותיו`);
  `רחמ` (n.) = `רֵעַ` (vocalized; 141, 176); `רחימ` = `אהוב`; `עתיר` / `עתר` = `עשיר` / `עושר`; `תותב` = `תושב` [cognate].
- `מחא` / `מחאה` = `הכה` / `מכה`; `שבק` = `עזב`; `נטר` = `נצר` [cognate], `מנטרה` = `משמר`; `יקיר` = `נכבד` / `כבד` (one
  Hebrew root for honour and weight), `הוקר` (H) = `הוֹקֵר` (98, 176: not `הכביד לב`, Exod 8:11); `חוה` (H) = `חיווה`;
  `נפק` = `יצא`, H = `הוציא`; `זפ` / `זפתא` = `לווה` / `הלוואה`; `ממלל` = `דיבור`; `מאנ` = `כלי`; `סבל` G "carry" =
  `סבל` (90), D "sustain" = `כלכל`, `סבול` = `כלכלה` (205); `נשק` "burn" = `נִשַּׂק` [cognate, Ps 78:21] (103, 222);
  `דלח` = `דלח` [cognate]; `ערד` = `ערוד` [cognate]; `סס` = `סָּס` [cognate]; `סניא` = `סנה` [cognate]; `קשיטא` =
  `קושט` [cognate]; `בר חרנ` = `בן חורין`; `אגר` "wage" (164) = `שכר` – a different lemma from the deeds' `אגר` "wall".
- `ענוה` (105) = `עוני` "poverty": a false friend of Hebrew `ענוה` "humility" (add to renderings §6).
- The `+` divider is kept as `+` in the Hebrew (Cowley's cross; the intro says so).

**Gate:** the `שנא` gate's licence did not match the base spelling `שאני` "my haters" (174, 210): licence now
`שנא|שאנ` (and the Hebrew forms `שונאי`, `שונאיך` added). `selftest` 0 failures. **Trap:** `מהר` "quickly" (103) and
`לשאול` "to ask" (110) were caught by the traps; vocalized (`מַהֵר`, `לִשְׁאֹל`).

**Readings and departures (each noted in its entry):**
- 96: Cowley's `אל ת[ב]ט יתרא עד תחוה [כל מ]לה` stands (checked on the zoomed image); Moore reads "do not curse the
  day until you see night" – probably better; the lead may tag the line `{TAD}`.
- 102 / 103: the small `לך` that Cowley prints under 102 is the papyrus's supralinear addition in 103 (Moore `הנ פקיד
  /לכ\`): left out of the base of 102, rendered `(לך)` in 103.
- 65: Cowley prints the whole line unbracketed, but DEAPS has only `עלוהי ולבב אסרחא[דנ`: the rest is in effect his
  restoration (noted; the base is not changed).
- 120: Cowley's `רבא` makes no sense; translated with Moore's `דבא` "the bear" (`*הדוב*`, noted).
- 222: the TSV corrected – Cowley marks the `ז` of `זנה` uncertain (`זׄנה`).
- 103: Cowley's `אלתהנ שק` read with Moore as one verb `אל תהנשק` "let it not burn you".

**Notable parallels found (for corpus.md's key findings):** 98 `מכל משמר נצור פיך` = Prov 4:23 `מִכָּל מִשְׁמָר נְצֹר
לִבֶּךָ` with "mouth" for "heart"; 82 = Prov 23:13 ("strike him – he will not die"); 81 the verb `חשך` of Prov 13:24
with `חטר` for `שבט`; 105–106 the soft tongue that breaks bones (Prov 25:15); 188 = Prov 27:7; 207 = Jer 9:22; 139
`בר בטני` = Prov 31:2; 132 = Job 12:11; 104 / 107 the king's word (Qoh 8:4, Prov 20:2); 165 the bramble fable (Judg 9).


## Independent review (2026-12-19)

Three passes over all 224 entries (fidelity, consistency, Hebrew), plus the apparatus and the intro. **35 `>` lines
changed**: fidelity 15, brackets 10, consistency 5 (+ 3 פירוק bullets), Hebrew 6 (some lines in two kinds), readings 2.
`build AH`, `verify AH` 0 problems, `check_bible_quotes` 0.

**Main fixes:**
- *Meaning / grammar:* 43 `ירעכ` was `*רָעֵךְ*` ("your (f.) friend") – Cowley's "has injured you(?)": now `*יָרַע לְךָ*`;
  33–34 Cowley's restored `אכל` (start of 34) translated in its own line, not as `(אכל)` in 33 (one line = one line);
  37 `שני` added beside the numeral `2` – removed; 64 `ויבאש` (Hebrew "stink", a false friend) → `וְיֵרַע`
  (Neh 13:8); 92–93 imperfects rendered as participles (`ושומע`, `מחווה`, `ששותה`, `משקהו`) → `וישמע`, `יחווה`,
  `שישתה`, `וישקהו`; 164 restored `לא` rendered as the prohibitive `אַל` → `[לא]`; 166 `לכל מי` → `למי` (no `כל`);
  219 `ו[אשתו]` → `ואישה` (`אנת[ה]`, Moore "a woman"); words added without `( )`: 9 `לו`, 10 `והוא`, 107 `הוא`;
  83 Cowley's `אל[פנא` was `[מוסר]` (Proverbs' key word) → `[לימוד]` (`אלפ` = `למד`, line 80).
- *Brackets:* a restored single letter or ending bracketed (103 `[אַל]`, 141 `[ו]אַל`, 161, 164 `[עם]`, 165 `[רוב]`,
  210 `[יבוא]`), a visible word inside the brackets (59 `אשר`, 86 `ולא`), split brackets merged (196), 186 a
  conjecture in `( )` inside a word (`(בי)ת`) → `[בבית?]` (Moore's reading, noted).
- *Consistency:* 46 `שזבכ` `הצלתיך` → `חילצתיך` (the renderings' ruling: `שיזב` = `חִלֵּץ`, `הִצִּיל` = *nṣl*, line
  81; also the intro and the note at 49); 73 `יסתבלונ` `יובלו` (collided with *ybl* H `הוביל`) → `יכולכלו` (*sbl* D =
  `כלכל`; Moore "supported"); 90 `ינשא` once `ישא`, once `[ויישא]` → `[וישא]`; 118 `פגע` `פגש` → `פגע` (as 89
  `פגיעתם`); 142 `תעבר` `תיכנס` (= *ʿll*, 84, 206) → `תעבור`; bullets 39, 56, 77 still said `אנשים` for `גבריא`.
- *Hebrew:* 3 a missing opening quote; vocalized 54 `וְיַחֲיֵנִי` (H, as 51 `החייתיך`), 147 `יִדְעַךְ`, 194 `רְחַק`;
  184/186 the half-vocalized `הסָּס` → `הַסָּס`. No defective spellings or niqqud fragments left; no vav-consecutive.
- *Apparatus / intro:* 140 `עד חמס` (Exod 23:1) was [cognate] – the papyrus has `שהד`: now [equivalent] (`חמס`
  cognate); the intro's `דברו` (for `מלת מלך`) → `מילתו`, `במקל` → `בחֹטֶר`, `הציל` → `חילץ`.

**Decisions:**
- **96: Moore/TAD's reading translated, tagged `{TAD}`**: `בני, אַל תקלל (את) היום עד תראה [לילה].` Cowley's
  `אל ת[ב]ט יתרא עד תחוה [כל מ]לה` rests on a restored letter and an `יתרא` with no fitting sense; Moore's
  `אל תל[ו]ט יומא עד תחזה [לי]לה` gives a whole saying. `לוט` = `קילל`, as 151 `ילוטונ` `יקללו`. Cowley's reading
  stays in the base and in the entry.
- **120: tagged `{TAD}`** – the translator already followed Moore's `⸢ד⸣בא` "the bear" for Cowley's `רבא`, without the
  tag; now `{TAD}`, `הדוב` unstarred, `הטלאים` unbracketed (Moore sees the stem). The first half is the same in both.

**Left open:** 61 Cowley's restored `זכי` stays untranslated (his own translation skips it; noted); 4 `(נשען עליהם)`
kept (Cowley's "relied"), though 28, 43, 55, 60 have the same construction without it; 105's tag [divergence] marks a
false friend (`ענוה` "poverty"), not a parallel; 97 `כזי` rendered `כי` (renderings: `כאשר`) by sense; 109's gnomic
perfects rendered as participles (Moore has the present). A prefix letter before a bracketed stem (`ו[יועץ`) is kept –
it is the corpus's convention (C15, C27, C31 …).
