# Project 2: the Sumerian proverbs (ETCSL 6.1.01–6.1.05, 6.1.08, 6.1.13)

## Scope
- **Collection 1** (ETCSL 6.1.01), complete: 194 proverbs, 348 composite lines (segments A–G; the two "X X" variant lines C.A–C.B that ETCSL's converter drops are untranslatable).
- **Collection 2 (+6)** (6.1.02), complete since Round 6 (run 4, 2026-11-07): 306 composite lines (A1–A207, B1–B57; the "collection 6" segments C1–C15, D1–D27), proverbs 2.1–2.165 with 2.34A, 2.55A, 2.58A, 2.61A–B, and 2.c1–2.c15, 2.d1–2.d18. Round 2 drafted a selection of 51 proverbs (92 lines: the poor man, the scribe, the fox, lies, the donkey and the ox, the city of the lame, good and bad, marriage, the house, the palace); Round 6 added the other 214 lines (the destroyed place and fate 2.1–2.14, the rest of the poor man and the wanderer, the scribe and the singer, the fox, the donkey, the ox and the threshing floor, the lamentation priest *gala* 2.97–2.106, the dog 2.107–2.117, the field and the firewood, the house, the palace, and the birds and fish of "collection 6").
- **Collection 3** (6.1.03), complete since Round 6: 347 composite lines (A1–A328 with A12A, A16A; fragments B1–B8, C1–C5, D1–D4), proverbs 3.1–3.190 with 3.7A, 3.132A and 3.b1–3.d1. Round 2 drafted a selection of 32 proverbs (60 lines: the son whose god has turned, "I will go tomorrow", the heir, eating modestly, friendship, the open hand, wealth, the slave girl and the lady, the daughter-in-law, lies, the merchant, measure for measure, the king and the cupbearer, the garrulous, the mother's care, the tongue, the false witness, the aching heart, the personal god as shepherd, the good word, the "abominations" of the gods, fate, the uttered word, free and slave labour, justice); Round 6 added the other 287 lines.
- The three collections are now complete: 1,001 annotated lines (`annotated-c1-1/2/3`, `annotated-c2`, `annotated-c3`). The section headings (`## …`) of `annotated-c2` and `annotated-c3` were re-cut in Round 6 so that every proverb is under a thematic heading, in base order.
- **Collections 4, 5, 8 and 13** (6.1.04, 6.1.05, 6.1.08, 6.1.13; Round 12 run 2, 2026-12-23): 58 + 220 + 102 + 96 = 476 composite lines, 254 proverbs (39 + 112 + 51 + 52), in `annotated-c4`, `annotated-c5-1` (to D46), `annotated-c5-2`, `annotated-c8`, `annotated-c13`. **Left out by the measured rule** (fewer than two readable words, or fewer than 60 % of the words readable; `tools/sux_companions.py damage`, `drop` in `kol_tools.py`), 36 proverbs, 55 lines: 4.13 4.19 4.20 4.41 (8 lines); 5.16 5.17 5.18 5.25 5.33 5.40 5.53 5.x8 5.x9 5.85 5.105 5.114 5.e1 5.e2 (20); 8.a3 8.a7 8.b1 8.b26 8.c3 8.c4 8.d1 8.d3 8.d4 8.d5 8.e9 (18); 13.2 13.30 13.31 13.32 13.56 13.58 13.59 (9).
- The whole project: 1,477 lines, 845 proverbs.
Alster 1997 (*Proverbs of Ancient Sumer*) and Gordon 1959 are © and not owned (records only).

## Base text
ETCSL 6.1.01–03 (`../../sources/ETCSL/6.1.0N--…/`, CC BY-NC-SA) with ORACC epsd2/literary Q000795–Q000797 (lemma + morph for every word, `../../sources/ORACC/epsd2-literary--Q00079N--…/`, CC0). ETCSL's English is rank 3. Collections 4, 5, 8, 13: ETCSL 6.1.04, 6.1.05, 6.1.08, 6.1.13 with ETCSL's own lemmas; there is no ORACC file for them on disk, so every verbal chain there is our analysis.

## Line numbering
ETCSL composite lines with the segment letter (`A1` … `D138`, `E1`, `F1`, `G1`): ETCSL restarts the count in each segment. The proverb number (`1.9`, from the TEI `<lg n>`) is the unit: the clean translation prints it before the proverb's first line. Files: `annotated-c1-1.rtl.md` (A1–A82: 1.1–1.?), `annotated-c1-2.rtl.md` (segment B), `annotated-c1-3.rtl.md` (segments C–G), `annotated-c2.rtl.md` (all of 6.1.02: A, B and the "collection 6" segments C, D), `annotated-c3.rtl.md` (all of 6.1.03: A, B, C, D). Collections 4, 5 and 8 count by segment too; collection 5 has the extra lines A11A–A11E and D38A, and **AA–AE** are the second version of 5.1 (one manuscript, with Akkadian glosses), which ETCSL gives in place of A1–A5; collection 13 counts straight through, 1–101, with a line `A` after 52. Letters in a proverb's number (5.x1, 8.a1 …) are ETCSL's own.

## Repeated lines
1.65–1.66 = 2.118–2.119 (the city without dogs, the city of the lame): identical Hebrew (2.118 adds `הוא` for the copula *-am₃*). 1.152–1.153 = 3.9 (A22): the formula *giri₁₇-zal-še₃ nu-il₂* = `לששון – לא נשא` (not *ezen nu-tuku*, as the pre-set renderings said: corrected, and checked by `kol_tools.py`). 1.44 (A57) = 1.103 (B69) opening `מי שאוכל ואוכל דבר גדול`; 1.125 (C5) ≈ 3.112 (A205) `מן הדג את העצמות ילקט לי / אלקט לך`; 1.58 = 1.59 opening; 1.83 ≈ 1.84 (the boat of truth / of wickedness). **Round 6 (complete collections 2–3):** 2.161 (B53) = 3.165 (A293) `אל הבית – אלכה! – יקר הוא.`; 3.1 (A1) ≈ Gilgameš and Aga 25 `לעמוד ולעמוד, לשבת ולשבת,`; 2.154 (B39) = Šuruppak 94; 3.15 (A31) = Šuruppak 135; 3.120 (A219) ends like 1.1 (A1) `חיים היא ילדה`; 3.10 (A24) = 3.11 (A26) `צאנו – אל היד לא ישוב.`; 3.40 (A89) = 3.95 (A179) `ובטרוניה רטנה`; 2.28 (A46) ≈ 2.34A (A60) `הנדידה – לעוני זרוע הניחה`; 2.35 is the same couplet twice, in the main dialect (A61–A62) and in Emesal (A63–A64), with identical Hebrew; 3.31 (A66, restored) = 3.35 (A78) `נַנִּי – את זקנתו הוקיר`; 3.104 (A192) opens like 1.187 (D94) `אישי –`; the formula *niĝ₂-gig DN-kam* `תועבת DN הוא` (3.8 Utu, 3.14 the plough, 3.118 and 3.170 Suen, 3.168 the necromancer, 3.169 one's god, 3.171 Inana, 3.175 Ninurta), without a possessor `תועבה היא` (3.161). **Round 12 (collections 4, 5, 8, 13):** 5.3 (A7) = 3.14 (A29) `הראם – תועבת המחרשה הוא.`; 8.b7 (B11) = 3.111 (A203) `העז – אף שלא הלכה (שם) – את השממה יודעת.`; 5.93 (D106) ≈ 3.95 (A178–A179, two lines there, by a throw-stick); 4.4 (A5) ≈ 3.167 (A296); 4.18 (A24) = Šuruppak 211; 8.b27 (B46) ≈ 2.61B (A107); 8.b19 (B26) has the pattern of 2.65 (A113). Inside collection 5: A4–A5 = AD–AE (5.1 twice); `*עתה* – אני … – מה אוכל?` D54 and D64.

## Open decisions
1. *niĝ₂-gig DN* = `תּוֹעֲבַת DN` (1.23, 3.118, 3.170, 3.171, 3.175): the lament corpus gives `תּוֹעֵבָה` to *an-zil* – two Sumerian taboo words, one Hebrew word (corpus renderings §3.2). **Settled 2026-10-21 (the lead's harmonization): both `תּוֹעֵבָה`, kept.**
2. *gu₂* "neck" = `צַוָּאר` (aligned with runs 5–6), although project 1 gives `צוואר` to Akk. *ṣawāru*; the idiom *gu₂ šub* "neglect" is kept literal (`השליך צוואר`, 1.21).
3. *mu-ud-na* "spouse" = `בֶּן־זוּג` / `בַּת־זוּג` (C5, C13, B81), against the pre-set `בַּעַל`, which *dam* needs (C3 `בעלי` beside C5 `בן־זוגי`).
4. *il₂* "lift, carry, support" = `נָשָׂא` throughout, also in *dam nu-il₂* (1.153, 3.9), where Hebrew `נשא אשה` "marry" is a possible but not certain reading (ETCSL "support").
5. *sig₁₀* "put" by sense: `הונח` (1.38, 1.159), `שולם` (1.28, a purchase "put down"), `נבדק` (1.196, "put to the test"), `כבוש` (1.96).
6. *dirig* = `עוֹלֶה עַל` in comparisons (1.57, 1.154, 1.193, 2.60), but "float downstream" in 1.83–1.84 (`שטה במורד`) and "overflow" in 1.96, 1.101.
7. *zeb* "sweet, pleasant" = `עָרֵב` (1.126, 1.190), keeping `טוֹב` for *dug₃* and `מָתוֹק` for *ku₇* (5.5.1); *zil₂* = `נָעִים`; *sag₉* = `נָאֶה`; *ḫi-li* = `חֵן` (1.197; changed at the letters from `עֲגָבִים`, because 5.5.1 uses it of the mother).
8. *buru₅* = `דְּרוֹר` (1.18); *ḫu-ru-um* = `נִבְעָר` (3.103; ETCSL "fool"; `כְּסִיל` stays for *lil₂*); *gi₄-in*, *geme₂* = `אָמָה` ★ (*gi₄-in* was `שִׁפְחָה` until 2026-12-26).
9. **Settled 2026-10-21 (the lead's cross-corpus harmonization, `../renderings.md` §9):** *ra-gaba* = `צִיר` (always vocalized; [equivalent] ↔ Prov 13:17, 25:13), was `רוכב (שליח)` (2.72, A129); *guru₇* = `כְּרִי` [cognate via *karû*], was `אסם` (1.146, D14); *en₃-du* = `זִמְרָה`, number kept (`זִמְרָתָהּ … בּוֹחֲנָהּ`, was `זמירותיה הן בוחניה`, 1.70, B19); *šembi* = `פּוּךְ` (always vocalized), was `כחל` (1.150, D22); *šudu₃* = `בְּרָכָה` (B64) as before.

## Progress
Drafted by the run-7 coordinator acting as the translator (see `../handoff--round2-run7.md` §6), with `kol_tools.py verify` and `check_bible_quotes.py` clean after each file:
- 2026-10-21: Collection 1 segment A (82 lines, `annotated-c1-1.rtl.md`), segment B (98, `annotated-c1-2`), segments C–G (168, `annotated-c1-3`); Collection 2 selection (92, `annotated-c2`); Collection 3 selection (60, `annotated-c3`). All 500 lines; `translation.rtl.md` built.

### Review passes (2026-10-21)
1. **Fidelity and Hebrew**: a read-through of the `>` lines of all five files beside the transliteration; fixed `לא יָכְלָה` (1.195, unvocalized it read "will perish"), `ברעב היינו מתים` (the gate `יין` caught `היינו`), `שבו` "in it" (caught by the `שוב` gate: rephrased `אשר בו`), `שמן` for *u₅* (1.150: `*משחה*`), and several notes that had been written with a bare unchecked quotation (all removed or replaced by printed verses).
2. **Consistency** (by script): the key-lemma check over 60 Sumerian lemmas (*ninda* `לחם`, *ukur₃* `עני`, *dug₃* `טוב`, *gi₄* / *gur* `שוב`, *niĝ₂-gig* `תועבה`, *kal* `יקר`, *sag₉* `נאה`, *gu₂* `צוואר`, *nam* `גורל` …): the only misses were suffixed forms and the sense-renderings listed in the open decisions; `verify PROV` (gates, traps, the two formulas, identical lines).
3. **Echo control and quotations**: `check_bible_quotes.py` on all files (0 problems); ETCSL's "righteousness", "fool", "just man", "abomination" checked against the Sumerian (`נְכוֹנָה`, `נִבְעָר`, `אִישׁ אֱמֶת`, `תּוֹעֵבָה` tagged); the formula of 1.152–1.153 corrected.

## Key findings (project 2)
- **"Make your foot rare in your friend's house"**: 1.8 *e₂ dub₃-sa-na-ka lu₂ ba-ni-ib-kal-le* `בבית ידידו – האם יוקר אדם?` ↔ `הֹקַר רַגְלְךָ מִבֵּית רֵעֶךָ` (משלי כה:יז) – the same verb (*kal* "rare, precious" = `יקר`), the same house.
- **"A stranger will eat it"**: 1.9 *lu₂-kur₂-ra ib₂-gu₇* `איש נכרי יאכל` ↔ `כִּי אִישׁ נָכְרִי יֹאכְלֶנּוּ` (קהלת ו:ב).
- **Wealth with wings**: 1.18 `הרכוש – דרור עף ועף, מקום מושב לא ימצא` ↔ משלי כג:ה; and the sparrow that does find a house (תהלים פד:ד).
- **The sluggard's winter**: 2.20 `בחורף את השדה לא זרע, ובעת הקציר …` ↔ `מֵחֹרֶף עָצֵל לֹא-יַחֲרֹשׁ` (משלי כ:ד).
- **The poor man's word**: 2.27 `דבר העני – לא התקבל` ↔ `וּדְבָרָיו אֵינָם נִשְׁמָעִים` (קהלת ט:טז); 1.56 `"שם רע" – שמו` ↔ `שֵׁם רָע` (דברים כב:יד).
- **The personal god as shepherd**: 3.134 `האל של בן האדם – רועה המחפש עשב` ↔ `יְהוָה רֹעִי … בִּנְאוֹת דֶּשֶׁא` (תהלים כג).
- **The false witness as an "abomination"**: 3.118 `תועבת סואן הוא` ↔ the `עֵד שָׁקֶר` among the seven `תּוֹעֲבַות` (משלי ו:טז–יט); the *niĝ₂-gig* of three gods (Suen, Inana, Ninurta) against the one `תּוֹעֲבַת יְהוָה`.
- **One fate for all**: 3.176 `כאיש אמת דבר, כרשע דבר` ↔ `מִקְרֶה אֶחָד לַצַּדִּיק וְלָרָשָׁע` (קהלת ט:ב).
- **Family law in proverbs**: the girl chooses (1.148 ↔ בראשית כד:נז); "having children is divine" (1.160 ↔ בראשית ל:ב); the mother of eight (2.141 ↔ `וְרַבַּת בָּנִים אֻמְלָלָה`, שמואל א ב:ה); the free man worth two slave women (3.183 ↔ דברים טו:יח, reversed); the daughter-in-law (3.44 ↔ מיכה ז:ו); "raise the horn" (1.109 ↔ תהלים עה:ה).
- **The ancient mind**: the school (the scribe who knows no Sumerian, the hungry pupil, the "translations"), the fox's boasting, bread as the measure of life, the curse that breeds curses, the heart that no one can find (3.127 ↔ משלי יד:י), a mother cooling the soup with her mouth.

## Part P2–P3: completing collections 2 and 3 (Round 6, run 4, 2026-11-07)

Translator: a Round 6 run-4 sub-agent (range A), working from `reports/round-6/run-4--translator-brief.md`. 214 new entries in `annotated-c2.rtl.md` and 287 in `annotated-c3.rtl.md`, interleaved in base order with the Round 2 selection; both headers rewritten for the complete collections; the `## ` headings re-cut (15 in collection 2, 18 in collection 3: by theme, in base order, a heading at least every ~25–30 entries).

### Progress
- Drafted in sections of 29–61 entries, each merged into the file and checked (`kol_tools.py verify P2 P3`, `check_bible_quotes.py`) as soon as it was drafted: collection 2 in 5 sections (A1–A29; A37–A99; A101–A174; A175–B24; B28–D27), collection 3 in 5 (A1–A79; A80–A143; A144–A203; A206–A275; A276–D4). Unvocalized, plene from the first line (checked on the first section: only names, ambiguous forms and ★ words carry niqqud).
- **Review 1 (fidelity):** every new `>` line re-read beside its transliteration; negations, *ḫe₂-* / *na-* / *bara-* prefixes and copulas checked against ORACC; brackets only where the root is broken. Fixed: 3.104 (A193) a stray `★` in the line; 3.18 (A39) Hebrew order.
- **Review 2 (consistency):** `kol_tools.py verify P2 P3 --strict` (gates, traps, formulas, coverage) – clean except the `translation.rtl.md` mismatch (the coordinator rebuilds it); `tools/sumerian_rel.py … --self` over both files – every internal repeat and every repeat of collection 1, Šuruppak and Gilgameš and Aga copied (list under "Repeated lines"); key words looked up with `kol_tools.py lookup` before fixing (*nam-tar*, *ušur*, *ĝarza*, *ḫa-lam*, *ki-gul-la*, *du-lum*, *za-pa-aĝ₂*, *um-mi-a*, *gug*, *kindagal*, *tukur₂*, *umuš*, *ĝidru*, *gala*, *me-te*, *engur*, *a-nir*, *eš₂-dam*, *peš₂*, *dar*, *mušen-du₃*, *banšur*, *kur*, *abula*, *du₁₄*).
- **Review 3 (Hebrew aloud and echo control):** the `>` lines read aloud; `check_bible_quotes.py` on both files, this file and `renderings.md` – 0 problems (every verse printed before quoting; three remembered quotations were corrected by the check: Prov 26:27, 14:13, Ps 23:5).
- **Round 2 entries corrected:** 2.69 (A120) `בואי!` → `לְכִי!` and (A125) `בואי איתי` → `תלכי איתי`: *ĝen* in the imperative is `לכה/לכי` by the corpus renderings (§3.1, §5), and `בוא` is reserved for *ku₄*; A125's verb is lemmatized *ma* by ORACC, which the gate does not license for `לכי`, hence `תלכי` (open decision 13).

### Parallels index (P2)
| Line | Sumerian | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| A16 (2.5) | *ud nam-tar gig-ga-ka ba-tu-ud-de₃-en* | `ביום של גורל מר – נולדתי.` | `יֹאבַד יוֹם אִוָּלֶד בּוֹ` (איוב ג:ג) | [equivalent] | The ill-fated birthday; the proverb states it, Job curses it. |
| A79 (2.46) | *{na₄}za-gin₃* | `סַפִּיר` | `לִבְנַת הַסַּפִּיר` (שמות כד:י) | [equivalent] | The pierced lapis bead = the pupil who has been tested (with 2.45 carnelian `אֹדֶם`). |
| A120 (2.69) | *ĝa₂-nu* (imperative of *ĝen*) | `לְכִי!` | `לְכָה דוֹדִי נֵצֵא הַשָּׂדֶה` (שיר השירים ז:יב) | [equivalent] | Form only: the fox calls his wife out to conquer Unug (corrected from `בואי`). |
| A127 (2.70) | *kug-zu ka₅-a* | `חכם הוא השועל!` | – | [divergence] | *kug-zu* licenses `חכם`: here wisdom is the fox's cunning. |
| A137 (2.77) | *anše ki-nu₂ ni₂-ba-a gu₇-gu₇* | `חמור – את משכבו שלו – אוכל ואוכל.` | – | [equivalent] | *ki-nu₂* = *mayyālu* `מִשְׁכָּב` (gate licensed). |
| A139 (2.79) | *naĝa* | `רחיצה בבורית` | `וְתַרְבִּי לָךְ בֹּרִית` (ירמיהו ב:כב) | [equivalent] | The alkali plant for washing. |
| A152 (2.90) | *gud-de₃ saḫar ub-ak igi ni₂-ba zid₂-am₃* | `בעיניו שלו קמח הוא` | `כֹּרֶה-שַּׁחַת בָּהּ יִפּוֹל` (משלי כו:כז) | [equivalent] | The harm that returns to its maker. |
| A157 (2.94) | *am-da kar-ra-ĝu₁₀-ne immal₂-e gaba ba-an-ri-en* | `כשנמלטתי מן הראם – פרת־הבר התייצבה מולי.` | `כַּאֲשֶׁר יָנוּס אִישׁ מִפְּנֵי הָאֲרִי וּפְגָעוֹ הַדֹּב` (עמוס ה:יט) | [equivalent] | The same pattern of escape into a second danger; in Sumerian in the first person, bull and cow. |
| A193 (2.115) | *ur ni₂-bi-še₃ kug-zu-a* | `הכלב – בעיני עצמו חכם` | `אַל תְּהִי חָכָם בְּעֵינֶיךָ` (משלי ג:ז) | [equivalent] | Wise in one's own eyes; *kug-zu* licenses `חכם`. |
| B1 (2.131) | *a-šag₄ na-[ab-daĝal-e]* | `את השדה – אל [ירחיב]!` | `הוֹי מַגִּיעֵי בַיִת בְּבַיִת שָׂדֶה בְשָׂדֶה יַקְרִיבוּ` (ישעיהו ה:ח) | [divergence] | Practical advice (do not take more than you can work) against the prophet's land-grabbers. |
| C13 (2.c13) | *ir₇-saĝ{mušen} gu₃ de₂-de₂ {ĝiš}kiri₆ me-te-bi* | `ציפור האִירְסַג – השמעת קולה – עֲדִי הגן היא.` | `וְקוֹל הַתּוֹר נִשְׁמַע בְּאַרְצֵנוּ` (שיר השירים ב:יב) | [equivalent] | The bird's voice as the ornament of the garden; *kiri₆* licenses `גן`; `יונה` (reserved for *tu-gur₄*) not used. |
| D24 (2.d15) | *šir₃* | `בשיר` | – | [absent] | `שיר` only here, where *šir₃* stands. |

### Parallels index (P3)
| Line | Sumerian | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| A12A (3.7) | *niĝ₂-gur₁₁ lil₂-še₃ ba-an-te* | `הרכוש – אל הרוח קרב;` | `וּמַה יִּתְרוֹן לוֹ שֶׁיַּעֲמֹל לָרוּחַ` (קהלת ה:טו) | [equivalent] | Wealth gone to the wind; *lil₂* "wind, phantom" (not *lil₂* "fool" `כסיל`). |
| A20 (3.8) | *niĝ₂-gig {d}utu-kam* | `תועבת אוּתוּ הוא.` | `מֹאזְנֵי מִרְמָה תּוֹעֲבַת יְהוָה` (משלי יא:א) | [equivalent] / [divergence] | The formula; Utu's taboos are unwashed hands, spittle, sneezing and kissing in the midday sun – purity and manners, not morality. |
| A24 (3.10) | *udu-ni šu-a li-bi₂-in-gi₄* | `צאנו – אל היד לא ישוב.` | `וּכְצֹאן וְאֵין מְקַבֵּץ` (ישעיהו יג:יד) | [equivalent] | The flock without its shepherd. |
| A39 (3.18) | *eme sig gu₇-e* | `אכילת קֻרְצֵי (לשון)` | `וַאֲכַלוּ קַרְצֵיהוֹן דִּי יְהוּדָיֵא` (דניאל ג:ח) | [cognate via *karṣī akālu*] | The Sumerian idiom "to eat the slander" behind the Akkadian calque that reached Daniel's Aramaic. |
| A42 (3.20) | *su nam-lu₂-ulu₃-ka a gig i₃-ĝal₂* | `בבשר האנושות – בכי מר יש.` | `גַּם-בִּשְׂחֹק יִכְאַב-לֵב` (משלי יד:יג) | [equivalent] | Sorrow inborn in human flesh. |
| A66–A72 (3.31) | *na-an-ni … kur-ra ba-ra-an-de₆* | `נַנִּי … אל הארץ הובל.` | `הִגְדַּלְתִּי מַעֲשָׂי: בָּנִיתִי לִי בָּתִּים` (קהלת ב:ד) | [equivalent] | The builder-king who built and conquered and went down to the netherworld. |
| A125 (3.63) | *saĝ gu₂-ni-še₃ ḫe₂-bi₂-in-ed₃-de₃* (with A124 *gi duru₅-gin₇*) | `ראשו – אל צווארו – יֵרֵד!` | `הֲלָכֹף כְּאַגְמֹן רֹאשׁוֹ` (ישעיהו נח:ה) | [equivalent] | The head bowed like a wet reed: in Sumer a curse on the arrogant, in Isaiah the hypocrite's fast. |
| A128 (3.65) | *dam-gar₃-ra kug ta ba-an-tur* | `של התגר – הכסף, כמה הוקטן!` | `לְהַקְטִין אֵיפָה וּלְהַגְדִּיל שֶׁקֶל` (עמוס ח:ה) | [equivalent] | The merchant's short measure. |
| A169 (3.88) | *{id₂}idigna* | `החִדֶּקֶל` | `וְשֵׁם הַנָּהָר הַשְּׁלִישִׁי חִדֶּקֶל` (בראשית ב:יד) | [cognate] | The name. |
| A198 (3.107) | *niĝ₂ nu-kur₂-ra-am₃* | `דבר שאינו משתנה הוא.` | `אֵין כָּל חָדָשׁ תַּחַת הַשָּׁמֶשׁ` (קהלת א:ט) | [equivalent] | In thought, not in words. |
| A218 (3.119) | *ka ĝal₂ taka₄-a nim ba-an-ku₄-ku₄* | `אל פה פתוח שהושאר (כך) – זבוב נכנס ונכנס.` | `שֹׁמֵר פִּיו וּלְשׁוֹנוֹ    שֹׁמֵר מִצָּרוֹת נַפְשׁוֹ` (משלי כא:כג) | [equivalent] | Guarding the mouth, in a comic bodily image. |
| A219 (3.120) | *sizkur₂-re nam-til₃ i₃-u₃-tud* | `התפילה – חיים היא ילדה.` | – | [absent] | Copies 1.1's `חיים היא ילדה`: what gives birth to life – there firmness, here prayer and offering. |
| A220 (3.121) | *sun₇-na nam-tag al-ĝa₂-ĝa₂* | `על היהיר – עוון מוטל` | `לִפְנֵי-שֶׁבֶר גָּאוֹן` (משלי טז:יח) | [equivalent] | Pride brings punishment – in Sumer a disease demon (*Asag*). |
| A223 (3.123) | *gab₂-bu-zu kadra ḫe₂-da-ĝal₂* | `ובזרועך האחרת – מתנה יהא!` | `וְשֹׁחַד לֹא תִקָּח` (שמות כג:ח) | [divergence] | The gift (*kadra*) to the official is good manners, beside the kid for the god. |
| A231 (3.128) | *{d}inana-ke₄ šag₄ gig-ga-ĝu₁₀ i₃ ḫe₂-eb-de₂* | `אִינַנָּה – על לבי הכואב – שמן תצוק!` | `דִּשַּׁנְתָּ בַשֶּׁמֶן רֹאשִׁי` (תהלים כג:ה) | [equivalent] | The answer to 3.127's riddle: the aching heart no one finds – the goddess anoints. |
| A233 (3.130) | *du₁₄-da in-na di-da inim-ma ḫe₂-ri-ib-pad₃-de₃* | `בריב – לחרפה הנאמרת – דבר (מענה) תמצא!` | `אַל-תַּעַן כְּסִיל כְּאִוַּלְתּוֹ` (משלי כו:ד) | [divergence] | A blessing to find the apt answer. |
| A254 (3.140) | *mar-tu* | `המַרְתּוּ` | `כִּי לֹא שָׁלֵם עֲוֹן הָאֱמֹרִי עַד הֵנָּה` (בראשית טו:טז) | [cognate via *Amurru*] | Here the uncouth nomad who eats without knowing what, not yet a people. |
| A284 (3.157) | *ud mu-e-ši-zal a-na-am₃ šu mu-da-ti* | `הזמן עבר עליך – מה קיבלת בידך?` | `מַה-יִּתְרוֹן לָאָדָם בְּכָל-עֲמָלוֹ` (קהלת א:ג) | [equivalent] | The gain of time spent. |
| A294 (3.166) | *šag₄-ĝu₁₀ {ĝiš}kiri₆ ḫa-ra-dirig-ga* | `לבי – על גן עולה;` | `גַּן נָעוּל` (שיר השירים ד:יב) | [equivalent] | The heart as (more than) a garden; *kiri₆* licenses `גן`. |
| A297 (3.168) | *lu₂-gidim-ma* | `איש־רוחות־המתים` | `בַּקְּשׁוּ לִי אֵשֶׁת בַּעֲלַת אוֹב` (שמואל א כח:ז) | [equivalent] / [divergence] | The necromancer as a profession with its own food taboo; in the Bible forbidden. |

### Key findings
**The ancient mind first.**
- **Fate as an animal and a garment.** Collection 2 opens with a curse on a sacred place in the vocabulary of the city laments (2.1: rites, *me*, the ox in its station) and then a cycle on *nam-tar*: fate is a dog that bites, rags that cling, a cloth spread in the steppe, a red storm over the Land, a dog walking behind a man (2.11–2.14); the speaker was "born on a day of bitter fate" (2.5), and "my mother changed it" (2.6) – the parents' word as fate.
- **The school.** The scribe and the singer as a fixed pair (2.38–2.57): one line or one song is enough if the hand or the voice is good; the pupil who has not mastered the syllable drill "a-a" will never speak fluently (2.48); the pupil pierced like carnelian and lapis (2.45–2.46: tested and threaded); "a barber who knows Sumerian!" (2.55); the arithmetic scribe weak on clay and the clay scribe weak on arithmetic (2.50); "before the fire goes out, write your exercise tablet" (3.132); grammar drills disguised as proverbs (3.101, the same words in reverse order; 2.35 in the main dialect and in Emesal).
- **Mockery of the lamentation priest** (*gala*, 2.97–2.106): he speaks Emesal, refuses to wipe off what "belongs to the Lady of Heaven", sends the lion to the city where its "brother" the dog is beaten, walks dry while his grain boat sinks, and "the gala whose incantations are not sweet is the most eminent of the gala" – the earliest priest jokes.
- **Poverty and the household.** The wanderer who gets bread and the sitter who gets nothing (2.28, 2.34A, 2.35); the child who complains that even the dog is full and his mother will not give him a second portion (3.115); the lazy slave girl who blames the measure (3.40); the master who says "it is mine" of the lion in the trap (3.70); the fuller who swears by Enki that the garment will be back tomorrow and the "sayings of the trades" (3.87, 3.148); the drought: clouds without rain, rain that does not loosen a sandal (3.149); "where there are no reeds – that is the worst poverty" (3.106).
- **The gods.** The *niĝ₂-gig* proverbs show taboo as purity and manners (Utu: unwashed hands, uncovered spittle, kissing in the midday sun; the plough's taboo the wild bull; the necromancer's barley; one's god's wheat flour) – not the moral "abomination" of Proverbs. Enlil's temple as an office of accounts and wages (3.91–3.92) and his "great punishment, hunger" (3.93); Inana who anoints the aching heart (3.128); prayer that "gives birth to life" (3.120); Utu who at sunrise "stands" and gives kingship (3.83).
- **Animals and humour.** The fox with sceptre and seal and nothing to claim (2.66), with a tail like a harrow (2.61A); the donkey who eats his own bedding (2.77) and needs no soap (2.79); the ox who gets dust in its own eyes "like flour" (2.90); the dog who thinks itself wise (2.115) and the smith's dog who upsets the pot because it cannot lift the anvil (2.112); the monkey looking longingly in the singer's house in rich Eridug (3.150); the gecko with a crown (3.164).
- **History in the schoolbook.** Nanni who built and conquered and was carried to the netherworld (3.31, 3.35); Išbi-Erra, Ur-Namma (3.27, 3.34); Elam, where "the teeth are bound" and life is not good (3.138–3.139); the Martu nomad who eats without knowing what (3.140).

**Then the Bible.** The strongest contacts (index above): the escape into a second danger (2.94 ↔ Amos 5:19); the merchant's short measure (3.65 ↔ Amos 8:5); "eating slander" (3.18, the idiom behind Daniel 3:8); wise in one's own eyes (2.115 ↔ Prov 3:7); the harm that returns (2.90 ↔ Prov 26:27); the open mouth (3.119 ↔ Prov 21:23); nothing changes / what is gained (3.107, 3.157 ↔ Qoh 1:9, 1:3); the builder-king (3.31 ↔ Qoh 2:4); the necromancer (3.168 ↔ 1 Sam 28:7). Divergences matter as much: Utu's "abominations" are taboos of purity, not of justice; the gift to the official is advised (3.123 against Exod 23:8); the wise man is the fox.

### Open decisions (with my rulings)
1. *nam-tar* (noun) = `גּוֹרָל` (as *nam*; the laments `גורלה שנגזר`); *nam tar* (verb) = `גזר גורל` as before. Ruled: kept.
2. *gala* = `מְקוֹנֵן` (Round 2's 2.54), not the transliterated `גָּלָה` of the creation corpus; *nar* = `זמר`; *mu₇-mu₇* = `לַחַשׁ`. Ruled: kept for the project.
3. *ur₁₁* (*uru₄*) = `זרע` throughout (Round 2's 2.17, 2.20), also where ETCSL says "plough" (2.91, 2.140, 3.74). Ruled: kept; the note says the verb covers ploughing and sowing. **Harmonization 2026-11-09:** `חרש` (the creation corpus's binding *uru₄*), except A32 (grain object: `זרע`).
4. *lag* = `רגב` in the field (2.88, 3.154), `גוש` of bread and loads (2.104–2.105, 3.117): sense split noted.
5. *me-te* "what befits, ornament" = `עֲדִי` (as the temple corpus), against ETCSL "glory" (`כבוד` reserved).
6. *niĝ₂-gig* without a god = `תועבה היא` (3.161, as 1.23); with a non-divine possessor `תועבת X` (the plough, the necromancer).
7. *umuš* = `תְּבוּנָה` (wisdom corpus) at 2.64; Round 2's `שיקול דעת` at 2.124 renders *ĝalga*, a different word – both kept.
8. *piriĝ* = `לָבִיא`, *ur-maḫ* = `אַרְיֵה`; *peš₂* = `עכבר`, *niĝ₂-gilim* = `חולדה`; *geme₂*, *gi₄-in* `אָמָה` ★ (kept apart until 2026-12-26, 3.36–3.45 vs 3.41).
9. *eme sig gu₇* = `אכל קֻרְצֵי` (the corpus's *karṣī akālu*): the Sumerian idiom takes the Hebrew of its Akkadian calque.
10. *mar-tu* transliterated `המַרְתּוּ` (not `האמורי`): the cognate is noted in the apparatus, not built into the line.
11. *nam … kud* (3.59, spelled *kud*, not *ku₅*) = `גורל חָתַךְ (=קילל)`: `ארר` would be the corpus word, but the gate licenses it only for the spelling *ku₅*. Ruling: literal rendering; **proposal**: let the gate accept *kud* as well, and then 3.59 becomes `ארר`. **Done by the coordinator (2026-11-07):** the gate accepts *nam … kud* (and `שמאל` accepts *gab₂-bu*); 3.59 = `האדון – את אוּנוּג – אורר; …` (as LSU 26, 239).
12. *gab₂-bu* "left" (3.123): the gate licenses `שְׂמֹאל` only for *gub₃* / *šumēlu*, so the line has `ובזרועך האחרת`. **Proposal:** add *gab₂-bu* to the licence; the line becomes `ובשמאלך – מתנה יהא!`.
13. 2.69 (A125) *ĝa₂-nam-ma-da*: ORACC lemmatizes *ma* (not *ĝen*), so the gate does not license `לכי`; rendered `תלכי איתי` (was Round 2's `בואי`). **Proposal:** license `לכי` by *ma* too (it is *ĝen*'s suppletive stem), and then `לְכִי איתי`.

### Proposals for the corpus renderings
- *nam-tar* (noun) = `גּוֹרָל` (2.2–2.14, 3.176); *du-lum* = `עָמָל` (2.14, 2.157).
- *gala* = `מְקוֹנֵן`; *nar* = `זַמָּר` (written `זמר`); *mu₇-mu₇* = `לַחַשׁ` (`מְלַחֵשׁ` for *lu₂-mu₇-mu₇*); *um-mi-a* = `אוּמָּן`; *kindagal* = `גַּלָּב`.
- *me-te* = `עֲדִי` (2.c13–2.d1); *sizkur₂* = `תְּפִלָּה` (2.d1, 3.120: confirmed).
- *eme sig gu₇* = `אכל קֻרְצֵי` (3.18) [cognate via *karṣī akālu*].
- *lu₂-gidim-ma* = `איש־רוחות־המתים` [equivalent ↔ `בַּעֲלַת אוֹב`].
- *si-ĝar* = `בְּרִיחַ` (= *sikkūru*, 2.61B); *ki-nu₂* = `מִשְׁכָּב` (2.77, 3.163: confirmed).
- *kur₉* in the imperative = `היכנס` (3.26), keeping `בוא` for *ku₄* as the gate has it.
- The gates of open decisions 11–13 (*nam … kud*, *gab₂-bu*, *ma* "go").

## Part P4, P5, P8, P13 (Round 12 run 2)
Translator T3, 2026-12-23, by `reports/round-12/run-2--translator-brief.md`; order P5, P8, P4, P13.

**Independence of the draft (for the reviewer).** The brief asks that ETCSL's English be opened only after the Hebrew of a section is on disk. This was kept for 5.1–5.39, 5.86–5.125, P8, P4 and P13. **It was not kept for 5.41–5.84** (C1–D89, 108 lines): the English was opened when only 5.1–5.39 had been saved, so those lines are not an independent reading and need the closest check for echoes of ETCSL. After each comparison lines were changed toward ETCSL's syntax where the Sumerian allowed it; the changes were not counted.

### Decisions
Repeated strings, fixed at the first copy:

| Sumerian | Hebrew | Where |
|---|---|---|
| *X … u₃-(mu-ni-in-)…* (the opening of a fable) | `X – אחרי ש…:` | 5.38, 5.39, 5.55, 5.57, 5.58, 5.x5, 5.x10, 8.b14, 8.b20, 8.b35 |
| *ka₅-a ugu-bi-še₃ u₃-um-ĝen* | `השועל – אחרי שהלך אל מעליו / מעליהם:` | 5.58, 5.x5 |
| *-e-še* | `– כך אמר.` (`אמרה`, `אמרו`) | throughout |
| *DU ĝe₂₆-e a-na ga-* | `"*עתה*, אני – מה א…?` | 5.x7, 5.x10, 8.e2 |
| *ĝeštug₂-ga-ni in-gub-ma* | `את אוזנו הציב:` | 8.b24, 8.b33 |

1. **The dogs:** *ur-gir₁₅* and *ur* both `כלב` (the project's row; the פירוק names the word); *ur mu₂-da* `כלב *שוטה*`, starred: "rabid" is ETCSL's, the word *mu₂* is "to grow"; *ur-tur* `גור`; *nig* `כלבה`; *ur-bar-ra* `זאב`; *ur-maḫ* `אריה`, *piriĝ* `לביא`.
2. *anše* `חמור`, *anše-kur* `סוס`; *gud* `שור`, *am* `ראם`, *ab₂* `פרה`, *amar* `עגל`; *udu ḫi-a* `צאן`; *maš₂* `גדי` (8.b25 `ולד`), *maš₂ gal* `תיש`.
3. *dim₂* `עיצב` in both versions of 5.1; the Akkadian glosses (*zu-u₂*, *ze₂-a-ku*) seem to read "defecate", and ETCSL's English of the second version follows them. The `>` line keeps the Sumerian; a footnote gives the gloss.
4. The unread DU that opens a speech (5.x7, 5.x10, 5.102, 8.e2) = `*עתה*`, after ETCSL's "Now".
5. *bid₃* `פי־הטבעת`, *gu-du* `עכוז` (as 1.120), *dur₂* `אחוריים` / `מושב`. *bid₃-da* in 1.115 and 2.100 was `צואה`; the reviewer aligned both.
6. *galam* (13.13–13.21) `נוכל` (the binding row; ETCSL "crafty"); *lu₂-IM* `פושע`, *lu₂ gen₆-na* `איש נכון`: the pair stands in 4.58 and 13.52.
7. *kud-ku₅-ra₂* `קיטע` (from *kud* "cut"), apart from *ad₄* `חיגר` and *ba-za* `נכה` (2.119).
8. *lu₂-gub-ba* transliterated `לוּגוּבָּה` with a footnote; not `נביא`.
9. *gir₅* `זר` (as the Lament for Ur 308; Bilgameš, Enkidu and the Netherworld 207 has `גֵּר`): `גֵּר` here would build Exodus 22:20 into the line, so the verse stands in the apparatus. A split for the lead.
10. *SIG₇-a* (4.55, 13.27–13.28) stays `ה…`.
11. *lul-aš gen₆-na* (13.42) literally `בשקר נכון`; ETCSL "absolutely true".
12. 5.x10: ETCSL gives all of it to the wolf; we give D62–D63 to Utu (D61 is in the third person, D62 addresses "you"). Our own reading, open.
13. 5.28, 5.121–5.122 (*gud šabra-gin₇*, *nig lu₂-gin₇*, *nig dub-sar-ra-gin₇*) as genitives, "like the ox of …".
14. *en-na-me-še₃* is `עד אימתי` in questions, `כל עוד` in 8.b29; *en-na-bi-še₃-am₃* `עד כה` (3.135 has `כל עוד`).
15. *šu bar* and *šu ba* `שחרר`, *bur₂* `התיר` (5.55), "spread" `פרשׂ` (13.6).
16. 8.e2–8.e3 *uš-bar* `חותן` (ETCSL "relative"); that it is the wedge is our guess, said in a footnote; *uš-bar* is also "weaver" (note at 8.e3).

### Proposals
- *umun₂ … ak* `בקיאות עשה`; *igi-te-en* "measure" `מידה`; *šurum* `פֶּרֶשׁ`, always vocalized; *ḫub₂ sar* `דהר` / *lu₂-kaš₄* `רץ`; *saĝ en₃ tar* `דרש ב־`.
- **Gate licences needed** (`verify` stops the plain right word): `נשק` ← *tukul* (5.61); `כלה` / `לכלות` ← *til* (8.b20, 4.52); `לפת` "turnip" ← *lu-ub₂* (13.4); `נרד` "let us go down" ← *ed₃* (13.48); the letter formula *na-ab-be₂-a$* → `זה אשר … אומר:` only in the letters (5.78, 8.b6, 13.22).

### Key findings
- **To each its measure** (5.1): the elephant boasts that nothing is made like it; the little bird answers "by my measure, just like you". The Akkadian glosses seem to hear a coarser boast, defecation, and those of the last two lines stand crosswise to the Sumerian.
- **The name as a trap** (5.55): the goat tells the lion her name, "Cleverness-with-you-I-shall-do".
- **The fox's arithmetic** (5.x5): nine wolves and one sheep, one fox and nine sheep: ten and ten.
- **The butcher's words to the pig** (8.a2): the road your sire and your ancestors walked.
- **The horns** (8.b20): a granted wish that keeps the fox out of its burrow; he returns them as a *ĝarza* "to its owner".
- **The wolf before Utu** (5.x6, 5.x10, 5.x11): he swears off lambs in the trap, then asks what he shall eat; he weeps that he is alone.
- **The sty mended after the sow is lost** (8.b2); **the cripple** who orders his feet to walk (13.24).
- **A joke whose point is lost** (5.77): a dog enters a tavern, sees nothing, "I shall open this one".
- **The Bible.** Wronging a foreigner is a *niĝ₂-gig* of Ninurta (13.57) ↔ Exod 22:20; the punishment carried (4.5) ↔ Gen 4:13; the slave woman's son and his leftovers (4.43) ↔ Gen 21:10 [divergence]; the incantation after the snake (4.49) ↔ Qoh 10:11; many words (4.62) ↔ Prov 10:19; the burglar's breach (13.8) ↔ Exod 22:1.

## Review (P4, P5, P8, P13; Round 12 run 2)
Reviewer R3, 2026-12-23. **Pass 0 was blind and the order was kept** for P5 C1–D89 (all), P8 A1–B70 and P13 1–50: the reading was written from the sources alone (`P5--blind.txt`, `P8--blind.txt`, `P13--blind.txt`) before any annotated file, `project.md`, `renderings.md` or ETCSL's English of these texts was opened. P5 A1–B23 and D92–D95, P8 C1–E18, P13 51–101 and P4 were read in the Sumerian first, but no reading of them was written down. **P5 D96–D161 had no blind reading**: the source was read beside our Hebrew, after ETCSL's English.

**`>` lines changed, per pass:** 0: 29; 1: 14; 2: 10; 3: 52 (105 changes on 104 lines: P5 54, P8 24, P13 14, P4 11, and one line each in collections 1 and 2; P5 D85 was changed twice).

**Where the Hebrew followed ETCSL against or beyond the Sumerian** (pass 0, all 29): P5 C2, C3, C4, C6, C7, C8, D11, D17, D19, D21, D35, D36, D59, D61, D67, D70, D79, D82, D85; P13 17, 61, 86; P8 B18, B27, B39, B69, B70, E6; P4 B15. In a few of them (C3, C7, D17, D61) the fault was an unclear or loose rendering more than an echo.

**Notable changes**
- 5.79 (D79) `אינו נותן לי לשבת` → `אינו יושב`: *dur₂-ru-un* is the stem *durun* (as D11, 8.b2), not "me".
- 5.81 (D82) `"הנח!"` → `להניח`: only "take!" is an imperative.
- 5.83 (D85) `האוהב אותו` → `האהוב עליו`: *lu₂ ki aĝ₂-bi* "the man, its beloved".
- 5.46 (C8) `במקום צאן – אות אין לך בו` → `על אודות הצאן – אות אין לך עמו`: *bar udu ḫi-a-ka* is the string of D11.
- 5.55 (D11) `בקיאות עשית?` → `בקיאות עשית!`: no "but" and no question.
- 5.x2 (D36) `אחרי שאליו קרב` → `אחרי שהוא קרב`: *a-ne* is the subject's form.
- 5.x10 (D59) `כשאצא` → `אצא מכאן`: no "when".
- 5.58, 5.x5 (D18, D42) `אחרי שאל מעליו הלך` → `אחרי שהלך אל מעליו` (it read as "after he asked"); so also `אחרי שאל הגן יצא` (D95).
- 5.4, 5.78 (A8, D77) `הנאה שלך / שלי` → `הנאתך`, `הנאתי`, the word of 2.123.
- 8.b36 (B69) `ביסוד (מאורת) השועל` → `בחיק השועל` (as `בחיק הפיל`, B26); B70 `לפני הנמייה` → `על הנמייה`, `אמר` → `נאמר`.
- 8.b13 (B18) `"הרחב (מעלינו)!"` → `"הרחב!"`; 8.b29 (B54) `לֵךְ` → `בוא` (*ĝa₂-nu*).
- 8.e2 (E6) `לבי` → `הלב`: whose heart is not written.
- 8.e7 (E15) `משארותינו` → `השוקת שלנו` (the binding word for *buniĝ*).
- 13.11 (17) `מה שמראש הספינה נתתי לך` → `מראש הספינה אני נותן לך` (*marû*, no relative); 13.37 (61) `מי עמי יאכל` → `עם מי אוכל` (*-en*).
- *bid₃* = `פי־הטבעת` in 1.115 (B92) and 2.100 (A165) too: the word fits both (ETCSL "wipes his bottom" in 2.100), and `צואה` is *še₁₀*'s.

*-e-še* was checked by script: every written one has its `– כך אמר`, except where it stands only in a variant copy (5.2); a wholly restored one is now bracketed (5.x7, 13.36). In the older collections four lines have *-e-še* without `– כך אמר`: collection 1 D6 and D105, collection 2 A113 and A117 (`(אמר)`); not ours to change, left for the coordinator.

**The translator's open points**
- **5.x10 (D62–D63):** the blind reading reached the same result: Utu speaks ("you" in D62, "my true name" in D63). Still our reading, against ETCSL, and the note says so.
- **8.e2–8.e3 *uš-bar*:** open. `חותן` follows the lemma; "weaver" is written with the same signs. The wedge is a guess, and the notes now say so.
- ***ur mu₂-da*:** "rabid" rests on ETCSL alone; the star stays. ***SIG₇-a*:** unread; `ה…` stays everywhere.
- **5.77:** *ne-en ĝal₂ taka₄-en* is "this I open"; the point of the joke is not recoverable from the lines.

**Open after the review:** 5.43 (*a₂* "wage" or "arm"); 13.4 (who seizes whom); 8.b8 (who follows whom); 8.b33 ("I throw" or "I fall"); 5.28, 5.121 (genitive or plain comparison); 5.61.

**To do by the coordinator:** `build`: the clean translation still has the old lines, so `verify` reports a mismatch until then.
