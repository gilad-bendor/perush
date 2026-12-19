# The letters of the Judean community of Yeb (TAD A4) – project

- **Scope:** TAD A4.1–5, 7–10 (= Cowley 21, 37, 38, 56, 27, 30, 31, 32, 33), in TAD order; A4.6 is not in Cowley.
- **Base:** Cowley 1923 (PD), our transcription from the page images (keys C21 … C33). **Consulted:** DEAPS (Moore 2026).
- **Numbering:** Cowley's lines per document (recto, then verso as Cowley numbers it).

## Progress log
- 2026-12-19 (Round 9 run 6, part 2): all nine letters (C21, C37, C38, C56, C27, C30, C31, C32, C33; 152 Cowley lines)
  transcribed from the page images (TSVs checked against DEAPS), drafted with apparatus and an intro each; `build` and
  `verify` (also `--strict`) 0 problems; `check_bible_quotes.py` 0. Not yet independently reviewed.

## Proposals (part 2)

**Letter formulas, fixed on C21 / C37 / C38 / C30 and kept (to merge into renderings §4):**
- address: `אל מראנ X עבדיכ Y` = `אֶל אֲדוֹנֵנוּ X, עֲבָדֶיךָ Y` (as pre-set); `מראי` = `אֲדוֹנַי`, `עבדכמ` = `עַבְדְּכֶם`; Hananiah's
  `אל אחי X … אחוכמ Y` = `אֶל אַחַי X … אֲחִיכֶם Y`; the verso address repeats the obverse's Hebrew.
- greeting: **revised**: the Aramaic order is kept and the preset `בִּשְׁלוֹם` dropped (Ps 122:6 `שַׁאֲלוּ שְׁלוֹם` takes the
  object directly): `שלמ X אלהיא ישאלו` = `שְׁלוֹם X – הָאֵלִים יִשְׁאֲלוּ` (C21, C37); `שלמ מראנ אלה שמיא ישאל שגיא בכל עדנ` =
  `שְׁלוֹם אֲדוֹנֵנוּ – אֱלֹהֵי הַשָּׁמַיִם יִשְׁאַל הַרְבֵּה בְּכָל עֵת` (C30, C38); `אלהיא ישאלו שלמכ` = `הָאֵלִים יִשְׁאֲלוּ (לִ)שְׁלוֹמְךָ`
  (C56); `לרחמנ תהוו / ישימנכ קדמ` = `לְרַחֲמִים תִּהְיוּ / יְשִׂימְךָ לִפְנֵי` (Neh 1:11; the noun `רחמנ` = `רחמים`, only the verb
  `רחמ` = `אהב`); `שלמ לנ תנה` = `שָׁלוֹם לָנוּ פֹּה`.
- transitions: `וכעת` = `וְעַתָּה`; bare `כעת` = `עתה`; `כענ` / `כענת` = `כעת` (Ahiqar's split kept); `למ` = `אָכֵן` also as the
  quotative in C30 6 and C32 2 (Cowley himself compares Ahiqar); `הנ על מראנ טב` = `אם על אדוננו טוב` (Neh 2:5).
- temple: `אגורא זי יהו אלהא זי ביב בירתא` = `הַמִּקְדָּשׁ אֲשֶׁר לְיָהוּ הָאֵל אֲשֶׁר בְּיֵב הַבִּירָה` (as pre-set); `בית מדבחא` = `בית
  המזבח`; `מנחה ולבונה ועלוה` = `מנחה ולבונה ועולה`; `שקקנ לבשנ … וצימינ … כארמלה עבידינ` as pre-set; `צדקה יהוה לכ` =
  `וּצְדָקָה תִּהְיֶה לְּךָ`; `נדש` = `הרס`; `עדי` H = `הסיר`; `מגר` = `מִגֵּר`; `חבל` = `חיבל`, `מחבל` = `חבלה`; `לחיא` =
  `הנבל`; `כמריא זי חנוב` = `כמרי חְנוּם`; `המונית` = `בתיאום`; `מזרק` = `מזרק`; `משח` = `מִשְׁחָה`, `חמר` = `חֶמֶר`;
  `דבר` "lead" = `הוליך` (Ps 47:4 in the note); `תלי` = `תְּלִי`, `זינ` = `זַיִן`; `שור` "wall" = `שׁוּר`; `אתעשת` = `הִתְעַשֵּׁת`
  (Jon 1:6); `מקלו` (C33) transliterated, kept apart from `עלוה`.
- Passover letter: `פסח` / `פטירנ` / `חמיר` = `פֶּסַח` / `מַצּוֹת` / `חָמֵץ` (gated; all three are Cowley's restorations
  except `חמיר`); **`דכי` = `זַךְ`** (the cognate; the open row of renderings §5 decided – `טָהוֹר` stays in the apparatus);
  `תונ` = `תָּא` [cognate, Ezek 40:7]; `עבידה` = `מלאכה`.
- `החוי` (H of ḥwy, "show") = `הֶרְאָה` (C30 16, C31 15) – Ahiqar has the D `חוה` "tell" = `חיווה`: the same root, two
  senses; the lead may prefer one Hebrew.

**C30 / C31:** C31's Hebrew was built from C30's wherever the Aramaic agrees (aligned by hand, phrase by phrase); every
difference is a note in C31 (about 25), the substantive ones: the bribe stated outright (C31 5), `נקרב` against
`יקרבונ` (25), `תעבד` (you) against `עבדו` (26), `זניהומ` against `תליהמ` (8), `חרי יהוד` against `חרי יהודיא` (18).

**Base / tool points:**
- C56 is Cowley's 4-line fragment only; TAD A4.4 / DEAPS join further fragments (the names of the arrested men and women,
  10 lines): not in our base, described in the notes. The coordinator may want a `{TAD}` supplement or a different key.
- `verify` treats any `>` line that *starts* with `…` as undrafted: lines that open on a lacuna are written `[…] …`.
- Cowley's restorations in C21 and C27 run across line ends: the TSV keeps his brackets per line (unbalanced), the Hebrew
  closes each at the line's end (the Ahiqar convention). Almost every "Passover" word of C21 is in Cowley's brackets.
- Departures noted per line: C37 7 (Cowley `בזז`, Moore `ב 2`), C38 12 (Cowley `בר צחא`, Moore `בר נתנ`), C27 5
  (`גורנא` / `יודנא`), 24 (`[ומדבח]א` / `[אגור]א`), C30 28 (Cowley's stroke read as the numeral 1, `{1} לפ`).
