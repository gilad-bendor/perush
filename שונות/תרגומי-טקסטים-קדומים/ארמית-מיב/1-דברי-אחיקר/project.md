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
- `בב` (the court's "gate", Akk. *bābu*) = `שער`; `תרע` = `פתח` (line 44 only so far) – **a deliberate split against the
  cognate rule** (`תרע` is the cognate of `שער`): `בב היכלא` is the court formula (×3) and `תרע היכלא` (×1) its
  variant; the lead may prefer `תרע` = `שער` and `בב` = something else.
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
  prohibitives; the lead may want to keep it.

**Departures from Cowley's reading / points to check:**
- Line 41: Cowley prints `הילל` (I first misread `היליל`); line 61: `סריס` (checked on the zoomed image).
- Moore reads otherwise at many restored points; the notable ones are in the entries' הערות: 3 `בבית עזקתה` ("in the
  house of the seal", not "seal-bearer"); 10 `נגרוהי`; 11 `חינ ש[מש]` ("Shamash's favour", not "life"); 26 a forged
  letter; 60 `רב [שקה` – Ahiqar "chief cupbearer", Tobit's title (Tob 1:22) and 2 Kgs 18:17's `רבשקה`.
- 34: Cowley's restored `אכל` is left untranslated (his own translation ignores it).
- 65: Cowley prints the whole line without brackets, though Moore has only its first words: check Cowley's image
  and notes in part 2.
