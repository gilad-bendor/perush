# The archive of Mibtaḥiah (TAD B2) – project

- **Scope:** ten deeds of Mibtaḥiah's family, TAD B2.1–4, 6–11 (= Cowley 5, 6, 8, 9, 15, 13, 14, 20, 25, 28), in TAD
  (date) order; B2.5 (Cowley 48, a 5-line fragment) left out.
- **Base:** Cowley 1923 (PD), our transcription from the page images (`../../sources/Cowley-1923--Aramaic-Papyri/C<n>.tsv`,
  keys C5 … C28). **Consulted:** DEAPS (Moore 2026; git-ignored).
- **Numbering:** Cowley's lines per document (= the papyrus lines; the endorsement as Cowley numbers it).

## Progress log
- 2026-12-19 (Round 9 run 6, part 1): all ten deeds (C5, C6, C8, C9, C15, C13, C14, C20, C25, C28; 232 Cowley lines)
  transcribed from Cowley's page images (TSVs checked line by line against DEAPS with `data`), drafted with apparatus
  and a Hebrew intro each; `build` and `verify` 0 problems; `check_bible_quotes.py` 0. Not yet independently reviewed.

## Proposals (part 1)

**Transcription conventions (TSVs), beyond brief §A and the Ahiqar part's:**
- Cowley's supralinear additions (C6 8, 13, 14; C14 4; C15 6, 8, 16) are left out of the base, as the renderings say;
  the Hebrew gives them in `( )` with a note (C6 13's `אח ואחה לי קריב ורחיק` is printed *under* line 12 – it is the
  supralinear of 13, as DEAPS's `/…\` confirms).
- Cowley's stroke `\` is the numeral 1 (also when it counts persons: C28 2 `בר נתנ {1}`); a bracket that cuts a numeral is
  kept (`ב{20}[{5}]`, `י[ומ {3}] {4}`); his parenthesized erased words (C15 36) kept in `( )`, Hebrew `(( ))`.
- Pencil marks of a former owner on the scan (C5 7 "= זי", C8 passim) are not Cowley's and were ignored.

**Formulas fixed on C5 and kept in all ten deeds (to merge into renderings §4):**
- date: `ב־N ל־M1, הוא יום N ל־M2, שנת Y ל־KING המלך` (the `ל` before the king is added Hebrew, noted at C5 1);
  `בירח` = `בירח`; `אדינ` "then" = `אז`.
- `זכ` / `זנכ` "that" = `ההוא` / `ההיא`, `זנה` = `הזה` (so `ארקא זכ` = `הקרקע ההיא`, `ספרא זנה` = `הספר הזה`).
- `אפמ` = `גם כן` (C5 8 "`(שלך)`"; the Persian loan kept in the notes), not transliterated.
- `כלא` "restrain" = `כָּלָא` [cognate, Num 11:28 `כְּלָאֵם`], vocalized (Modern "imprison").
- `הנ כליתכ` = `אם כָּלָאתִי אותך` (perfect kept); `מחר או יומ אחרנ` = `מחר או יום אחר`.
- withdrawal: `רחקת מנכ` = `רחקתי ממך`; `רחיק` = `רחוק`; `ספר מרחק` = `ספר הַרְחָקָה`; `גרי` D = `תבע`;
  **`רשי` "bring (suit) against" = `הביא (על)`** (a second suit verb: two lemmas, two Hebrew words); `קבל על` = `קָבַל על`
  (vocalized); `דינ ודבב` = `דין וריב`; `ולא דינ ולא דבב` = `ולא דין ולא ריב`.
- `למנ זי רחמת(י) תנתננה` = `ולמי שאהבת(ם) – תתנהו` (the Aramaic perfect; renderings' `שֶׁתֹּאהַב` revised);
  `למנ זי צבית` = `למי שתרצה / שתרצי` (C13, C15, C28: `צבי` = `רצה`, Dan 4:14); `ברחמנ` / `רחמת` = `באהבה`.
- `בעל דגל וקריה` = `בעל דגל וקריה` (C13 `ובעל קריה`), `קריב ורחיק` = `קרוב ורחוק`, `איש זילכ` = `איש שלך`, `אנש` =
  `אדם` (C28, Ahiqar's ruling).
- money: `כרשנ` = `כַּרְשִׁים` (vocalized every time: the trap), `ר {2} לעשרתא` = `2 רביעיות לעשרה`, `ל{10}` = `ל־10`,
  `במתקלת מלכא` = `במשקל המלך` (C28; Persian `אבינגרנ` / `אביגרנ` = `קנס`, C20, C25, C28).
- boundaries: `תחומוהי` = `גבולותיו`; `עליה לה` / `תחתיה לה` = `למעלה ממנו` / `למטה ממנו`; `מוע(א) שמש` = `מוצא שמש`;
  `מערב שמש` = `מערב שמש`; `שוקא` = `השוק`; `ארח מלכא` = `אֹרַח המלך`.
- `שליט` (and `שליטה`) = `שַׁלִּיט` / `שליטה`; `ספר … בידכי` = `הספר … בידך`; `על דבר` = `על דבר`; `טב / טיב לבב` = `טוב
  לבב`, H = `היטיב את לבב`; `על עליכ` (payment received) = `נכנס אליך`.
- `ארק` = `קרקע`, `ארע` = `ארץ` (kept apart, also inside one deed, C6 16); `שטר` "side" = `צד`, `שטר מנ` = `חוץ מן`.

**The marriage deed C15 (new rows):** `מהר` = `מֹהַר`; `לאנתו` = `לְאִשּׁוּת`; `הנעלת` (H of ʿll) = `הכניסה`,
`תהנפק` = `תוציא`; `מנ חמ עד חוט` = `מן *חם* ועד חוט`; `תרך` D = `גירש` [equivalent, Gen 21:10]; `ירת` = `ירש`; `נכסנ
וקנינ` = `נכסים וקניין`; `דכר ונקבה` = `זכר ונקבה`; `מוזנא` = `המאזניים`; `תקל` = `שקל`; dowry: `לבש` = `לבוש`, `עמר`
= `צמר`, `חטב` = `חֲטוּב` [cognate Prov 7:16], `שוה` = `שווה`, `מחזי` = `מַרְאָה`, `נחש` = `נחושת` (everywhere: never
`נחש`), `כס` = `כוס`, `כפ` = `כף`, `גמא` = `גֹּמֶא`; transliterated in italics with a note: `ארדכל`, `שביט`, `נשחט`,
`תמחי`, `זלוע`, `שוי`, `נעבצנ`, `פק`, `סלק`, `פרכס`, `חצנ`, `תתב` (`תשים(?)`); `תכונה` = `תְּכוּנָה`.
- `{TAD}` used four times only, where Cowley's reading or restoration reverses the law: C15 6–7 (`הנעלת לי`: the
  bride brings the dowry, not the groom), C15 31 (`ויעבד`, not Cowley's `ויע[די]` "annul"), C13 4 (`אכלת` for Cowley's
  doubtful `אפׄלת`).

**Other new words:** `מהחסנ` = `מַחֲסִין`, `החסנ` = `הֶחְסִין`, `נהחסנ` = `נַחְסִין` (Mishnaic `החסין`); `הנצל` H =
`הציל` (Gen 31:9; Ahiqar 81 already) – **for the lead:** renderings §2 pre-set `שיזב` = `הציל`; by the cognate rule `נצל` keeps `הציל` (no drafted line has `שיזב` = `הציל`), so that §2 row should move (`חילץ`?); `פקדונ` = `פִּקָּדוֹן`, `הפקד` = `הופקד`, `התיב` =
`השיב` (C20 7 = Lev 5:23 word for word); `פלג` "half" (n.) = `חצי` (C9), but `פלג` (v.) = `פִּלֵּג`, `פלגנ` (n.) =
`פְּלֻגָּה` (C28); `עבור` = `עֲבוּר`; `פרזל` = `ברזל`; `כתנ` = `כִּתָּן`; `עק` = `עץ`; `כוינ` = `חלונות` (Dan 6:11 in the
note); `סגנ` = `סְגָן`; `כדב` = `כוזב`; `צדק` "win a suit" = `צדק`; `עתד` = `עַתֵּד` (Prov 24:27); `שנית` / `שניתת` =
`מסומן` / `סימן`, `מקרא` = `מִקְרָא`; `עלימ` = `עֶלֶם` (Ahiqar); the goddess `אלהתא` = `הָאֵלָה`, `סתי` = `סָתִי`;
`כמר` = `כֹּמֶר`; `אגורא` = `המקדש` (gate as set); the god's spelling `יהה` (C13 14) vocalized `יָהָה`.
- Untranslated, in italics: `לנשנ` (C8 2), `בעשתא` (`במוט המידה`, rendered), `בהמיתה` (C9 5), `הנדז` (C13 4), `נפרת`
  (C14 3), `נפא`, `פרתרכ` (C20 4), `קמר`, `חוצנ` (C20 5–6), `יוד` (C28 4–5).
- Names: Mibtahiah is `מִבְטַחְיָה` also where Nathan b. Ananiah writes `מפטחיה` (C13, C15; noted); `מחסה` (short form)
  = `מַחְסֶה` vocalized; `בלא` = `בֵּלֶא` (vocalized: "without"); `ינדיה` (C5 2) = `יְדַנְיָה`.

**Gate / tool changes in `aramaic_tools.py` (selftest 0):**
- `שבט` was "never" with no licence, so the month `שְׁבָט` (C28 1) failed: licence now the base's own `שבט`.
- `נביא` was "never": the verb "we shall bring (suit)", the natural Hebrew of `נרשה` (C28 9), failed; licence now
  `נרשה` (C20 13 had been rephrased to `יביאו`, which is also the literal 3rd person). Ahiqar unaffected.
- C5's title in `TEXTS` changed from `על חומה` to `על קיר` (renderings §5: `אגר` = `קיר`).

**Departures from Cowley's reading / points for the reviewer:** Cowley's `הנעלת` 1st person and "give up" (C15 24) –
the modern reading followed (notes); C15 29 Cowley's `מנ` before `לא דינ` untranslated; C13 11 `אמ` read as `אפמ`;
C20 6 Cowley `ורשינ` against DEAPS `נכסנ`; date differences noted (C6 1 day 7/17; C8 1 day 1/21; C13 1 day 3/2; C15 year
lost: Cowley c. 441, Moore 449).
