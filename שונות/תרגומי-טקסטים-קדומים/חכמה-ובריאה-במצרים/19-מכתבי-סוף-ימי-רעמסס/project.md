# Project 19: The Late Ramesside Letters (`מכתבי סוף ימי רעמסס`)

## Scope (Round 10 run 3, 2026-12-21)
Every letter AED dates to Ramesses XI (61 records with text, 1,037 lines; KEYs LR1 1–15, LR2 16–37, LR3 38–61): the
archive of the necropolis scribe Dhutmose (Tjaroy), his son Butehamun and their families, the general and viceroy of
Kush Piankh, and their correspondents, at Thebes and in Nubia, c. 1080–1070 BCE (the "Renaissance" era, year 6–10 and
after). Late Egyptian.

## Base text
AED-TEI (TLA 2018, CC BY-SA 4.0; the "bbawbriefe" records, ed. I. Hafemann), `../sources/AED-TEI/LRL--Late-Ramesside-Letters/`.
The order and our numbers: `../renderings.md` §15.1 (`LR_ORDER` in `../egypt_tools.py`).

### Concordance (our no. – papyrus – Černý 1939 page – Wente 1967 page – TLA id)
(generated from `LR_ORDER`; Černý's order, then the letters published later)

| No. | Papyrus | Černý 1939 p. | Wente 1967 p. | TLA id |
|---|---|---|---|---|
| 1 | pLeiden I 369 | 1 | 19 | XQIBKZICNBHLNKFCY3OQOZ7IXY |
| 2 | pBN 199.5-9+196.V+198.IV | 5 | 21 | BO3UM7W6A5EF5NLC2GVPSZSODY |
| 3 | pTurin 1972 | 7 | 24 | VR47O7E6QBFKXHIGUDTB24XO7A |
| 4 | pLeiden I 370 | 9 | 27 | KLYLW4LBA5GANHF4YGZN23ZEW4 |
| 5 | pGriffith (pAshmolean 1945.93) | 12 | 32 | HT5NT5XWFRC75P3Z2IJZREZ6PQ |
| 6 | pBN 197.IV | 13 | 32 | L4H7G4Z5TFA6TIULI5REUZC36A |
| 7 | pGeneva D 407 | 13 | 33 | H257VVDYLFCS5JG5L62R3YOKM4 |
| 8 | pGeneva D 407 (receipt) | 13 | 33 | CTLKU4K3SBGMRPEE5ZSDGNUM5Y |
| 9 | pBM 10326 | 17 | 37 | 2T4IOR3NSJF77JOUK37I4EZC6E |
| 10 | pBN 196.II | 21 | 42 | ZPYHBZYCQJBTBJDPAR7LKICGV4 |
| 11 | pBN 197.II | 22 | 43 | SKUAN2UWBNAPFPNOQJZNJFBOIM |
| 12 | pBerlin 10494 | 23 | 44 | 2GLER46REVGX3AMOGOT64MDKHQ |
| 13 | pTurin s.n./1 | 24 | 45 | BLMW24HE3ZER5FWQVE3ZQOSAKQ |
| 14 | pBM 10417 | 27 | 46 | TA2CTRHBXBHB3MX3OTRD576J3Y |
| 15 | pPhillipps | 28 | 46 | PELPOARYUVBJRJ43M5W6LMRPEA |
| 16 | pTurin 1971 | 31 | 49 | 6JVF4X6D6NBYJHLVXKYA2GLH7M |
| 17 | pGeneva D 192 | 33 | 51 | 3VB5M3QJMNDAPKUUM3M236Z53I |
| 18 | pBN 197.III | 34 | 52 | 6VZND2OIUZAIPE7TKXSU62EW44 |
| 19 | pBN 197.V | 35 | 52 | IKFFT3UH7BHPBLA4M4ZDN5SJ4I |
| 20 | pBN 196.I | 35 | 52 | 4TZGLHDHDBF35AQG4V7B3B2JX4 |
| 21 | pBerlin 10487 | 36 | 53 | P66LILDF5VH47KXWC4C3DYJ3CY |
| 22 | pTurin 1975 | 37 | 54 | 6RHSW5QAONHUJCVLC7WGNVU4DQ |
| 23 | pBM 10300 | 37 | 55 | ZLGJNRVFVBCVDJKUELMMIIE7NM |
| 24 | pTurin 1974+1945 | 39 | 56 | XA7LQXV4RNCHHIUMNYJTVHBTGI |
| 25 | pBN 196.IV | 40 | 56 | U2YBJVTO2JHPVL22ITWCTKYCTA |
| 26 | pGeneva D 187 | 41 | 57 | 7JLG7KMGTFD6PJACQLU5J23HLE |
| 27 | pTurin 1979 | 42 | 58 | GVI4GIKRDBD5FHUTRPSBSKK7NU |
| 28 | pBM 10433 | 43 | 59 | QCTCDOMISVH2VDMDGMVENMCPA4 |
| 29 | pBM 10375 | 44 | 59 | QBCSH4W6YBCIVGNRZOGAZHDPQU |
| 30 | pBM 10284 | 48 | 65 | IKSWRDYLOBEDPFXIZUNNAGTIPE |
| 31 | pBM 10100 | 50 | 65 | IGJLORBF4RDTZKMHGZXWZYNC2Y |
| 32 | pBN 196.III | 51 | 67 | TDEQNJW245DFLENYG43WTTZY44 |
| 33 | pBN 199.I | 53 | 68 | COLXNF4NWVHUHFQ6FLRLDQ5WAI |
| 34 | pBerlin 10488 | 53 | 69 | JQD5XCLYJNGZLIW6BPXF7CKQCI |
| 35 | pBerlin 10489 | 54 | 69 | KXC2KXQ2NZC5TEPWU6Q6QODUYQ |
| 36 | pBM 10412 | 55 | 70 | B6ZCNVVD5ZCDPOVS4AHHDJWAYU |
| 37 | pGeneva D 191 | 57 | 71 | 3FSGXM3IOZENPCOPVZFDB7ORZM |
| 38 | pTurin s.n./2 | 60 | 74 | QYVVNBW7IZDXJPXHASETYBAQFY |
| 39 | pTurin 2021 vs. | 61 | 75 | FSACTRURMVDH7KM25MTTSDLHGM |
| 40 | pTurin 2069 | 61 | 75 | XG7OFUBDV5H5NIMHLNCOFX3WSM |
| 41 | pCairo 58061 | 62 | 75 | 7E2MEWCE2VDIBGOWP5T7RTWWPU |
| 42 | pBN 197.VI | 64 | 76 | EPLWMEFTJJAPXMQPDDHES667OI |
| 43 | pBournemouth 17/1931 vs. | 65 | 77 | S6HCT6AVMRE5ZDXYA7QAC2HCCU |
| 44 | pBournemouth 17/1931 | 65 | 77 | GSZWU6DPNJEVLGHYP2VSJWVGVE |
| 45 | pBN 198.I | 65 | 78 | V4M2I6L475EDBF4HINRWTGFGWE |
| 46 | pBN 198.II | 67 | 81 | 6O6VXXIJQFH7VMEZR7Y4ABGVJY |
| 47 | pBN 198.III | 68 | 79 | ESP34Y3VTNBLROIJ56JQDI7EEU |
| 48 | pBN 199.III | 70 | 82 | VFRZRO7Z6JFDXPQ5MIXZY2EECA |
| 49 | pBN 199.IV | 71 | 83 | Z2ELMX2YEJCUBMNYPKERZCNZCM |
| 50 | pTurin 2026 | 71 | 83 | 7RJDO7MA6ZBI5MPBT2CTXL4BSQ |
| 51 | pBM EA 75017 (Bankes II) | – | – | 5YRQVAKUCVCBJDC3UK43DHNZBI |
| 52 | pBM EA 75025 (Bankes) | – | – | AF6KNMHK4RF5HBT6VFKBLDXVOU |
| 53 | pBM EA 75020 (Bankes) | – | – | 3BK3LBCT2JBQHLR7VX2D4TXHVA |
| 54 | pBM EA 75021 (Bankes) | – | – | A6SC75XYXNDTNA4RFMYDLJN5KA |
| 55 | pBM EA 75019+10302 (Bankes) | – | – | FIX5SHZLFZFBLPTDM5PLPBQWJM |
| 56 | pBM 10411 | – | – | T2FLXFJCLNGPNE66MEVDBJERGE |
| 57 | pBM 10419 | – | – | R2HMDJLSUFHQJFTOBYSXP3UZPA |
| 58 | pBM 10440 | – | – | ICIOXTCPNNCHZESUQWULNN2VQU |
| 59 | pBM 10190 | – | – | JI4AG5GZIFCJHO5WEBOUIA7QAI |
| 60 | pLouvre 3169 | – | – | 2UL2JJDAKRFXPHWPO2MLLXZUKM |
| 61 | pTurin 1896 | – | – | 67NHTAMXEJFOVNVQPPO2FLRJ3Q |

## What to look for (check the transliteration)
- The formulas of greeting and prayer, the news of the sick, the grain and the rations, the soldiers, the oracles of
  Amun, the robbery of the tombs, the order of Piankh to kill two Medjay-policemen secretly (our 21, 34, 35), the wives
  who run the household while the men are away.
- Bible: letters are unguarded voices; contacts are few (the greeting formulas ↔ the Lachish and Arad letters and
  `שָׁלוֹם` greetings, 1 Sam 25:6; the secret order ↔ 2 Sam 11:14–15, the letter of David to Joab) – motifs, said so.

## LR1 1–15 (Round 10 run 3, translator 4 – the first translator of the letters)

### Scope
Letters 1–15 (321 lines, `1.1`–`15.v11`, all drafted): mostly the letters of the necropolis scribe Dhutmose (Tjaroy)
written on his way south with the general Piankh (Herakleopolis, Hermopolis, Edfu, Elephantine, Nubia: Kuban, Aniba,
"Yar"), year 10 of the *wḥm-msw.t*, to his son Butehamun, Shedemdua, Hemesheri, the guardian Kar and the crew; and the
answers to him (7 Butehamun; 13 the stone-mason Amenemopetnakht; 14–15 the priest of Amenhotep I, Amenhotep, and
Butehamun); 8 is a receipt for 17 spears; 11–12 are from Tjaroy after his return (12 to the deputy Hori of the house of
Amun, with the army scribe Pentahunakht, from Medinet Habu). 13 and 2 are fragmentary. Files: `annotated-LR1.rtl.md`,
`translation--intro-LR1.rtl.md` (the archive's intro), `translation--head.rtl.md` (the project head, for LR2/LR3 too),
generated `translation-LR1.rtl.md`, `translation.rtl.md`.

### Sources consulted
The AED-TEI base (`egypt_tools.py data LR1`), the TLA's German (`tr`, read after each letter was drafted; quoted
briefly in every תרגומים bullet), the corpus's precedents (`lexmap`, `grep`). Wente, *Late Ramesside Letters* (1967)
and *Letters from Ancient Egypt* (1990) from memory only, by name and never quoted.

### Decisions
- **The letters' formulas (§15.4), fixed after reading the 15 openings; copy them byte for byte** (each shortening or
  addition of the Egyptian is shortened / added in the Hebrew, nothing else changes):
  1. Opening / verso address, `zẖꜣ.w X n pꜣ ḫr ꜥꜣ šps.j n ḥḥ.w m rnp.wt n pr-ꜥꜣ ꜥ.w.s. n zẖꜣ.w Y n pꜣ ḫr`:
     `הסופר X של הקבר הגדול והנכבד של אלפי אלפי השנים של פרעה – חיים, שלום, בריאות – אל הסופר Y של הקבר`
     (short: `הסופר X של הקבר אל הסופר Y`; further addressees `(ואל) משוררת אמון Z`). **Superior first:** in a letter
     to a superior the addressee stands first in the same formula; the Hebrew keeps `אל` (the Egyptian *n*) and a
     הערת שוליים says who wrote (7, 12, 14); where the TLA reads *n* as "von her" the Hebrew is `מאת` (13.1, 15.1,
     10.v1, 15.v4). The short verso address `jw=st n X` = `הוא (מכתב) אל X`.
  2. Greeting `m ꜥnḫ-wḏꜣ-snb m ḥzw.t Jmn-Rꜥ nsw.t-nṯr.w` = `בחיים, שלום, בריאות, בחסד אמון־רַא, מלך הָאֵלִים.`
  3. The daily prayer `tw=j ḏd n X jmi̯ n=k ꜥ.w.s. ꜥḥꜥw qꜣ jꜣw.t ꜥꜣ.t nfr.t jmi̯ n=k ḥzw.t m-bꜣḥ nṯr.w rmṯ rꜥw-nb zp-2` =
     `אומר אני אל X לתת לך חיים, שלום, בריאות, משך ימים ארוך, זקנה גדולה וטובה; לתת לך חסד לפני הָאֵלִים ובני האדם
     בכל יום ויום` (the imperative *jmi̯ n=k* rendered by the infinitive `לתת לך`: a Hebrew imperative "תן לך" would read
     "give yourself"; *jmi̯* + *sḏm=f* with a 2nd-person verb = `תנו שתחיו / תן שתחיה`); `ꜥḥꜥw qn.w` `משך ימים רב`;
     `ḥzw.t.pl qn.w ꜥšꜣ` `חסדים רבים ומרובים`; `m-bꜣḥ pꜣ jmj-rʾ mšꜥ pꜣy=k nb` `לפני שר־הצבא, אדונך`; the gods' list
     with `(אל)` where the Egyptian has no *n*; `jw=f wbn ḥtp` `כשהוא זורח ונח`, `m wbn=f m ḥtp=f` `בזורחו ובנוחו`.
  4. `ḥnꜥ-ḏd r-n.tj` = `ועוד זאת:` (`ḥnꜥ-ḏd` alone `ועוד:`).
  5. `tw=j m-šs tw=j snb.kw` = `כשורה אני, בריא אני`; `m-dj ḥꜣ.tj=k m-sꜣ=j` = `אל תניח ללבבך (ללכת) אחריי`.
  6. `mntk pꜣ n.tj jb=j r ptr=k` = `אתה הוא אשר לבי (נכסף) לראות אותך`; `sḏm ꜥ=k m-mn.t` `לשמוע את מצבך יום יום`.
  7. `yꜣ tw=j ꜥnḫ.kw m pꜣ-hrw dwꜣw ḥr ꜥ.wj pꜣ nṯr` = `אכן, חי אני היום; מחר – בזרועות האל` (AM 22.7's
     `בזרועות האל`).
  8. `wnn tꜣy=j šꜥ.t spr r=k` = `כאשר מכתבי יגיע אליך`; `jw=k ḏd n Jmn jni̯ wj jw=j ꜥnḫ.kw` = `תאמר אל אמון: הבא אותי
     כשאני חי` (`… כשאני שלם` for *wḏꜣ.kw*); `jḫ ḏd=tn` `אמרו נא`.
  9. `mtw Jmn jni̯=k jw=k wḏꜣ.tj mtw=j mḥ qnj=j jm=k` = `ויביא אותך אמון כשאתה שלם, ואמלא את חיקי בך` (SS 133).
  10. `jw=j hꜣb r rḏi̯.t ꜥm=k` = `שולח אני כדי להודיע לך`; `hꜣb n=j ꜥ=k` = `שלח לי (ידיעה על) מצבך`;
     `m-jri̯ rwi̯=k hꜣb` `אל תסור מלשלוח`; `m-jri̯ nni̯` `אל תילאה` (*m-dj tm nni̯* too).
  11. Closing `nfr snb=k` = `טובה בריאותך.` (the same for a woman; `nfr snb=k ḥzw.t` `טובה בריאותך, (ו)החסד?`).
  12. `ky-ḏd n X` = `דבר נוסף אל X:` (`מאת` where *n* is the sender).
- **Grammar:** the First Present = participle (`אומר אני`, `עוגנים אנו`); `jw=f ḥr sḏm` / *jw=f* + infinitive in the
  narrative = past; the Third Future = future; the conjunctive continues the mood (`ו` + future; after a prohibition
  `ואל`); `bw jri̯=f sḏm` `אין הוא …` / `לא`; `bw-pw=f sḏm` `לא` + past; the "second tense" emphasis named in the parse;
  `jr X` `הנה X`; `ḫr` `והרי`; `ḫr m-dj X` `והרי, (באשר) ל־X`; `yꜣ` `אכן`; `jḫ` (question) `מה`, (wish) `נא`.
- **Plain prose:** no biblical costume; biblical words only where they are the natural Hebrew (`חלה פנים` for *swnwn*,
  `ממגורות`, `עלייה`, `מקטן ועד גדול`), each tagged in the הקבלה bullet.

### Open decisions for the user
- *jtj* "father / forefather" kept `אב` (9.21–9.22: Horisheri and Amennakht are the writer's forefathers; the note says so).
- *ꜥnḫ r* "alive to" (= concerned about, 9.19, 9.v1, 9.v18) kept literal `חי אני ל(עניין)` with a note: an idiom the
  reader learns once; the alternative `ער אני ל־` would break *ꜥnḫ* = `חַי`.
- *btꜣ* "wrong" `פשע` also in `אין פשע נגדה` / `אין אצלם פשע` (14.v9, 15.v10: "nothing amiss"): kept for one Hebrew per lemma.

### Progress log
- 2026-12-22: all 15 letters drafted (1.1–15.v11), each saved and checked (`fill`, `verify`) at once; Bible verses
  printed with `--show` before quoting from letter 4 on (letters 1–3's verses were printed and corrected afterwards:
  1 Sam 25:6, Gen 29:13, Prov 27:1, Num 25:7, Joel 1:17, Ex 29:40 – a lesson, below).
- Pass (a) fidelity: `(אל)` for every god in a list where the Egyptian has no *n* (1.3, 3.v3, 4.2–4.3, 6.v1, 7.2–7.3);
  partial restorations normalized (3.1, 3.2, 13.6, 13.v7); the verb of *m-dj tm nni̯* placed in its line (2.10–2.12).
  Pass (b) consistency: the greeting, prayer, closing and address formulas grepped across the file – identical;
  `הָאֵלִים`/`אֵלֵי`/`אֵלָה`, `פְּתָח`, `פָּרַא` vocalized everywhere. Pass (c) Hebrew: the generated file read through;
  register plain.
- `verify LR1 --strict`: 321/321 entries, 0 repeated-line differences; **2 gate false positives left unfixed** (reported,
  not written around): 14.v9 `בְּרִיאָה` ("healthy", fem. of *snb*) trips the root-ברא gate; 15.4 `הָאוֹנִי` ("the
  Heliopolitan", *Jwnw*) trips the Deut 26:14 `בְאֹנִי` gate. 15.12 `לִשְׁאֹל` (to ask) passes only vocalized (the
  Sheol gate). `check_bible_quotes.py`: 0 problems. `build LR1` done.

### The text on its own terms
- The letter as a prayer: every letter opens with the writer "saying to" the gods of the place he passes (1.3, 4.2–4.3,
  5.3 "the gods around me", 9.3 the Horuses of the Nubian forts, 10.3 Khnum and Anukis of Elephantine): gods belong to
  places, and the traveller greets each place's gods.
- "Today I am alive; tomorrow is in the god's hands" (1.5–1.6, 7.15, 7.v13, 14.10): the formula of the archive.
- The family runs an estate from afar in writing: grain received "registered and full" (4.8), donkeys lent, a cargo
  ship, wood and charcoal, trees thinned, three garments reclaimed, clothes for the servants (4.v6), the grandchildren
  kept at school (4.v5).
- The crew makes weapons for the general: 17 spears weighed in deben of copper (8), the copper accounted to the half
  deben (9.v18–9.v20).
- The old scribe's rations from Piankh (9.11–9.12) and his illness (1.v3, 4.v19, 9.8); his son's "my eye is blind, not
  seeing you" (15.v8–15.v9).
- Documents rained on in Horisheri's house, unrolled and stored in Amennakht's tomb (9.19–9.22): a family archive in a tomb.
- The oracle of the deified Amenhotep I: the priest "lays" Dhutmose before the god when he appears, and quotes the god's
  answer in the first person (14.v3–14.v5).
- Medinet Habu as a fortress: the crew sits inside "the House", fears the Meshwesh, looks first at "this wall" (12.6–12.v6).
- Mail across the river: messengers arrive on the Thebes side, others carry the letters to the west bank (7.v7–7.v8); a
  piece of wood folded inside a letter (9.v21); "a letter in your own hand, that I may know you are alive" (15.v8).
- The superior-first heading: the letters to Dhutmose name him first (7, 12, 14, 15), a social grammar of the address.

### Key parallels
- [cognate] Panehsy `פָּנֶחְסִי` = `פִּינְחָס` (Num 25:7) – the same name, "the Nubian" (3.9).
- [cognate] `פַּרְעֹה` (2.1), `הִין` (9.12, Ex 29:40), `מֶרְכָּבָה` (9.v7, a Semitic loan into Egyptian, Gen 46:29),
  `חָנֵס` (1.3, Isa 30:4), `יֵב`/Syene (3.6, Ezek 29:10).
- [equivalent] `נֹא אָמוֹן` (Nah 3:8) – *Nʾ.t* "the City" (7.16).
- [equivalent] the greeting `וְאַתָּה שָׁלוֹם וּבֵיתְךָ שָׁלוֹם` (1 Sam 25:6) – 3.2.
- [equivalent] `בְּשֵׂיבָה טוֹבָה` (Gen 15:15) – "a great and good old age" (1.4); Prov 27:1 – "tomorrow" (1.6).
- [equivalent] the general as the writer's lord, David's letter to Joab (2 Sam 11:14) – 7.6 (the secret order of LR2).
- [equivalent] the god's promise to guard the traveller (Ps 121:7) – the oracle's answer (14.v4).
- [equivalent] `וַתְּחִי רוּחַ יַעֲקֹב` (Gen 45:27) – "my heart lives" at the news of the son (9.7).

### Lines shared with other texts
The prayer and greeting lines repeat across the letters (identical where the Egyptian is identical; the `verify`
repeated-line check finds no difference). `שב לך בזרועות האל` (AM 22.7) gives `בזרועות האל` (1.6); SS 133's
`תמלא את חיקך` gives the embrace formula.

### Proposals for the shared renderings
- **The formulas above (Decisions 1–12)**: for `verify` in LR1–LR3.
- **Words (lemma id → Hebrew):** šꜥ.t (tla152350) `מִכְתָּב`; hꜣb (tla97580) `שָׁלַח`, the noun `שְׁלִיחָה`; ḥzw.t
  (tla109800) `חֶסֶד`; ꜥ "condition" (tla34360, the lemma of "arm") `מַצָּב` (a split by sense: ꜥ.wj `זְרוֹעוֹת`); m-šs
  (tla600392) `כַּשּׁוּרָה`; snb (tla136950) `בְּרִיאוּת`, the stative `בָּרִיא`; ḥnꜥ-ḏd (tla852474) `וְעוֹד`; r-n.tj
  (tla850953) `זֹאת`; ky-ḏd (tla500002) `דָּבָר נוֹסָף`; jmj-rʾ mšꜥ (tla400043) `שַׂר־הַצָּבָא`; nsw.t-nṯr.w (tla550228)
  `מֶלֶךְ הָאֵלִים`; Jmn-nsw.t-tꜣ.wj (tla853143) `אָמוֹן כִּסְאוֹת שְׁתֵּי הָאֲרָצוֹת`; ḥr.j (tla108310) `הַמְּמֻנֶּה (עָלַי)`,
  ḥr.j-ḥr.jw `מְמֻנֵּה־הַמְּמֻנִּים`; ꜥꜣ n jz.t (tla35000) `רֹאשׁ־הַצֶּוֶת`; rmṯ-jz.t (tla94590) `אַנְשֵׁי־הַצֶּוֶת`; zꜣw
  (tla855948) `שׁוֹמֵר`; šmꜥ.yt n Jmn (tla851078) `מְשׁוֹרֶרֶת אָמוֹן`; rmṯ-mšꜥ (tla94610) `אַנְשֵׁי־הַצָּבָא`; zẖꜣ-mšꜥ
  `סוֹפֵר־הַצָּבָא`; jdnw (tla34120) `סְגָן`; rwḏw (tla93850) `סוֹכֵן` (AM 15.11); ms-ḫr (tla854717) `יַלְדֵי־הַקֶּבֶר`;
  ẖr.tj-nṯr (tla855947) `חוֹצֵב`; šms.w `מְלַוֶּה`; mḏꜣ.y `מְגַ׳אִי`, ḥr.j-mḏꜣ.y `רֹאשׁ־הַמְּגַ׳אִים`; ꜥḏd (tla42290) `עֶלֶם`,
  ꜥḏd.t (tla42300) `נַעֲרָה`; qnj (tla161180) `חֵיק` (mḥ qnj `מִלֵּא אֶת הַחֵיק`); nni̯ (tla84820) `נִלְאָה`, nnw (tla84700)
  `רִפָּיוֹן`; šdi̯ (tla854561) `חִלֵּץ`; swnwn (tla130320) `חִלָּה פָּנִים`; smꜣꜥ (tla134640) `הִתְפַּלֵּל`; mr (tla71790)
  `חוֹלֶה`, mr (tla71810) `מַחֲלָה`; bṯꜣ/btꜣ (tla58130) `פֶּשַׁע`; th (tla172920) `פָּגַע`; pḥ (tla61370) `הִגִּיעַ` /
  `הִשִּׂיג` (reach / attack: a split by sense; PE's spr is `הִגִּיעַ` too – for the finalization); jt (tla32830)
  `שְׂעוֹרָה`; šnw.t (tla155970) `אָסָם`; mẖr (tla74650) `מַמְּגוּרָה`; ꜥqꜣy (tla41410) `סְפִינַת־מַשָּׂא`; ꜥq "loaf" `כִּכָּר`;
  njwj (tla80060) `חֲנִית`; ḥmt.j (tla600034) `חָרַשׁ־הַנְּחֹשֶׁת`, ḥmt `נְחֹשֶׁת`; qd.t (tla162490) `קֶדֶת` [2026-12-22 harmonization, renderings §15.6.8: `קֶדֶט`, pl. `קדטים`, as AM and renderings §4.3] (AM 17.18
  `הקדטים`: for the finalization); mrkbt (tla73010) `מֶרְכָּבָה` [cognate]; ꜣtj (tla21140) `חָסֵר` (AN 18.17 `אומלל`:
  for the finalization; `אֻמְלָל` is jꜣd's); ꜣti̯ n (tla335) `טִפֵּל בְּ־`; wḫꜣ (tla49120) `בִּקֵּשׁ`; nḥi̯ (tla86050)
  `בִּקֵּשׁ` too (MR's precedent; for the finalization); mꜥḥꜥ.t (tla68920) `בֵּית־קְבוּרָה`; ftt (tla64190) `טִשְׁטֵשׁ`;
  djw `מָנָה`; jpw.t `מְשִׂימָה`, sḥn (tla140790) `הוֹרָאָה`; wbꜣ (tla45020) `חָצֵר`; mšwš (tla76410) `מֶשְׁוֶשׁ`; ḥw.t (of
  Medinet Habu) `הַבַּיִת`; Nʾ.t `נֹא` (§3.2).
- **Names (one Hebrew each; vocalized at the first occurrence in each file):** Ḏḥwtj-ms `גְּ׳חוּתִימֶס`, Ṯꜣry/Ṯry/Ṯrj.y/Ṯrr.y
  `טְיָארוֹי`, Bw-th-Jmn `בּוּתֶהָאָמוֹן`, Šd-m-dwꜣ.t `שֶׁדֶמְדּוּאַת`, Ḥm.t-šrj.t `חֶמֶת־שֵׁרִית`, Pꜣ-ꜥnḫ `פִּיעַנְח`,
  Pꜣ-nḥsj `פָּנֶחְסִי`, Kr/Kꜣry/Krj `כָּר` / `כָּארִי` / `כָּרִי` (one man, each letter's spelling), Ḥr-Jmn-pnꜥ=f
  `חֶר־אָמוֹן־פֶּנַעֵף`, Pꜣ-n-tꜣ-ḥw.t-nḫt `פֶּנְתָּחוּנַחְט`, Sbk-nḫt `סוֹבֶּכְנַחְט`, Ḥr-j `חוֹרִי`, Ḥr-j-šrj `חוֹרִי־שֵׁרִי`,
  Jmn-nḫt `אָמוֹנַחְט`, Jmn-ḥtp (the man and the king) `אָמֶנְחֹתֶפּ`, Nfr.t-jrj `נֶפֶרְתָּרִי`, Ḫns.w-ms `חוֹנְסוּמֶס`,
  Qnj-Ḫnmw `קֶנִי־חְנוּם`, Jmn-pꜣ-nfr `אָמוֹן־פָּנֶפֶר`, Jmn-qnj `אָמוֹן־קֶנִי`, Jmn-m-jp.t-nḫt `אָמֶנֶמִיפֶּת־נַחְט`,
  Jmn-jp.t-nḫt `אָמוֹן־אִיפֶּת־נַחְט`, Bꜣk-n-Mw.t `בָּאכֶנְמוּת`, Qꜣi̯-ḏr.t `קַאיגֶ׳רֶת`, Pꜣ-n-tꜣ-wmt `פֶּנְתָּאוֹמֶת`,
  Pꜣ-by `פָּבִּי`, Pꜣ-ḫrw `פָּחָרוּ`, Sḏꜥ `סֶגֶ׳עַ`, Šdi̯-sw-Jmn `שֶׁדְסוּאָמוֹן`, Jr.j-Mw.t `אִירִימוּת`, Bꜣk-Jmn `בָּאכְּאָמוֹן`,
  Jḫ-tꜣj `אִיחְתַּאי`, Pꜣ-n-tꜣ-wn-ḥr `פֶּנְפָּוֶנְחוֹר`, ꜣs.t (a person) `אָסֶת`, Tꜣ-nḏm.t `תָּא־נֶגֶ׳מֶת`, Nn-šrj.t
  `נֶן־שֵׁרִית`, Ḥnw.t-ꜥꜣ `חֶנוּת־עָא`, Jrj.t-Mw.t `אִירִית־מוּת`, Bꜣk.t-Mw.t `בָּאכֶת־מוּת`, Qrj-nfr `קֶרִי־נֶפֶר`, Tꜣ-spꜣ
  `תָּא־סֶפָּא`, Pꜣ-ꜥꜣ-ḏꜣḏꜣ `פָּעָא־גָ׳אגָ׳א`, Bꜣk.y `בָּאכִּי`, Tꜣy=w-ḥnw.t `תָּאוּחֶנוּת`, N.j-sw-Jmn `נֶס־אָמוֹן`, N.j-sw-Mnṯw
  `נֶס־מוֹנְתוּ`, Sr-Mnṯw `סֶר־מוֹנְתוּ`, Ṯꜣw-mḥ.j-m-ḥꜣb `צָ׳אוּמֶחִי־אֶם־חָב`, Ḏḥwtj-ḥtp `גְּ׳חוּתִי־חֹתֶפּ`, Stẖ.j `סֵתִי`,
  Pꜣ-nfr-m-nb `פָּנֶפֶר־אֶם־נֶבִּי`, Jwi̯-nfr `אִיוּנֶפֶר`, Ksj `כֶּסִי`, Hd-nḫt `הֶדְנַחְט`, Ḫns.w-pꜣ-ṯꜣw `חוֹנְסוּ־פָּצָ׳או`,
  Pꜣ-n-ns.t-tꜣ.wj `פֶּנְנֶסֶתְתָּאוִי` (15.v1 `פֶּנְנֶסְתִּתָּאוִי`), Nfr-Jmn `נֶפֶרְאָמוֹן`, Ḥr-j-ms `חוֹרִימֶס`, Wn-Jmn
  `וֶנְאָמוֹן`, Pꜣ-nḫt-n-jp.t `פָּנַחְטֶנִּיפֶּת`, Pꜣ-nb-ꜥq.w `פָּנֶבְּעַקוּ`, Qꜣ-ḏꜣḏꜣ `קָאגָ׳אגָ׳א`, Ḥr=f-r-nʾ.t=f
  `חֶרֶפְרֶנָתֶף`, Pꜣ-ḥr-n-tꜣ-ḥꜣ.t-nḫt `פָּחֶרֶנְתָּחָאתְנַחְט`, Nfr.tj `נֶפֶרְתִּי`.
  Gods and places: Ḥr.j-š=f `חֶרִישֶׁף` (PE), Mri̯.t-s-gr `מֶרֶתְסֶגֶר`, Mw.t `מוּת`, Ḫns.w `חוֹנְסוּ`, Rꜥ-Ḥr-ꜣḫ.tj `רַא־חַרְאַחְתִּי`
  (TB), Pꜣ-Rꜥ `פָּרַא` ★ (always vocalized: `פרא` "wild"), Jmn-ẖnm.t-nḥḥ `אָמוֹן־הַמְּאֻחָד־בַּנֶּצַח`, Jmn ḏsr-s.t `אָמוֹן
  קְדוֹשׁ־הַמָּקוֹם`, Jmn-Wsr-ḥꜣ.t `אָמוֹן־וֶסֶרְחָאת`, Jmn-ṯḥn-nfr `אָמוֹן־הַפְּגִישָׁה־הַטּוֹבָה`, Jmn Ḏꜣm.t `אָמוֹן שֶׁל
  גֶ׳מֶה`, Ḫnmw / Ꜥnq.t `חְנוּם` / `עַנְקֶת`, Ḥr n Bꜣk / Ḥr Mjꜥm `חוֹרוּס שֶׁל בָּאכִּי` / `חוֹרוּס שֶׁל מִיעַם`, Jp.t-s.wt
  `אִיפֶּת־סוּת`, Ḫft-ḥr-nb=s `חֶפְתְּחֶרְנֶבֶּס`, Ḏbꜣ `אֶדְפוּ`, Yꜥr `יָעַר` ★ (always vocalized: "forest"), Wsr-mꜣꜥ.t-Rꜥ
  mry-Jmn `וֶסֶרְמָאַתְרַא־מֶרִיאָמוֹן`, šrdn `שֶׁרְדֶּן`.
- **Gate requests (for the coordinator):** the root-ברא gate should exempt `בריאה` / `בְּרִיאָה` licensed by *snb*
  (tla136950 / tla851676; the masculine `בריא` already passes); the Deut 26:14 gate should not fire on `האוני` / `הָאוֹנִי`
  licensed by *Jwnw*; the Sheol gate fires on `לשאול` "to ask" (passes vocalized).

### Lessons for the guidelines
- **Print the verse even when sure of it**: three of the first nine verses quoted from memory were wrong in wording
  (1 Sam 25:6, Gen 29:13) or form (Prov 27:1 maqaf); the ★ rule holds for the "famous" verses too.
- **Letters invert the heading for superiors**: read the content before titling a letter "X to Y"; the TLA's German
  itself reads the heading literally in some letters (7, 14) and by the convention in others (12, 13, 15).

## LR2 16–37 (Round 10 run 3, translator 4)

### Scope
Letters 16–37 (346 lines, 22 papyri: pTurin 1971 … pGeneva D 191), in `annotated-LR2.rtl.md`; the intro
`translation--intro-LR2.rtl.md` ("# מכתבים 16–37: שר־הצבא, הבית והפקודה בלילה"); built into `translation-LR2.rtl.md` and
`translation.rtl.md`. The LR1 formulas and names (renderings §15.6.5) copied byte for byte.

### Sources consulted
`egypt_tools.py data LR2` (TLA lemmas and glosses), `tr LR2` (the TLA German, read only after drafting), `lexmap`,
renderings §§3–4, §11–§15 (ẖdb `הֵמִית` §14; qnb.t `מוֹעֶצֶת־הַשּׁוֹפְטִים`, smtr `חֲקִירָה`; ṯꜣtj `וְזִיר`; ẖꜣr `שַׂק`;
jp.t `אֵיפָה`), the LR1 section above.

### Decisions
1. **Piankh's letters** (18–22, 24, 28?, 29 reply, 31, 33?, 34, 35): opening `שר־הצבא של פרעה – חיים, שלום, בריאות – אל הסופר
   טיארוי (של הקבר)` (the LR1 opening with `שר־הצבא של פרעה` for the scribe's title); closing *jḫ rḫ=k sw* `דע נא את זאת.`
   Piankh's letters have no prayer; 35 (to Nodjmet) has the full greeting and prayer.
2. **The order on the two Medjay (21, 34, 35):** wherever the Egyptian is identical the Hebrew is identical (21.2 = 34.2,
   21.3 = 34.3; 35.5–35.v2 the feminine of 34.2–34.6); *ẖdb* `המית` (34.6 `ותמית`, 35.v2 `תגרמי שימיתו`); *ḫꜣꜥ* `הטיל`;
   *mstj* `סל`; *m grḥ* `בלילה`. The differences are kept and noted (see "On its own terms"). A footnote at 21.7, 34.6, 35.v2.
3. **Addresses:** superior first as in LR1 (30.1 Butehamun → Shedsuhori; footnote); 35.v4 `… נוג׳מת, מאת הסופר קני־חנום`
   (TLA "von"; footnote); `הוא (מכתב) אל X` for *jw=st n X* (30.v2).
4. **Grain arithmetic (37):** numbers in words (`מאה שישים ושניים וחצי`); ẖꜣr `שק`, jp.t `אֵיפָה` (vocalized at first),
   hnw `הין`; jt `שעורה`, bd.t `כוסמת`; ḥtp-nṯr `קורבן־האל`; Jmn-ẖnm-nḥḥ `אמון־המאוחד־בנצח` (Medinet Habu).
5. **ḫt "closure" `סגירה`** (37.v3, as 29.v10), never `חותם` (§4.2 gate); mhn `ארגז` (`תיבה` is ḏbꜣ.t's, gate).
6. **šꜥ.t "knife"** (31.v5, tla152310) = `סכין`, the homograph of šꜥ.t "letter" `מכתב` (tla152350); noted.
7. **ms-ḫr** `ילד־הקבר` (LR1 `יַלְדֵי־הַקֶּבֶר`); wꜥb `הטהור` (the corpus); jtj-nṯr `אבי־האל`; (j)m(j)-rʾ-pr `ממונה־הבית`; stm
   `כוהן־הסם`; jdnw `סגן`; ꜥꜣ-n-št `גובה־המס` (TLA "(?)": `?` at the first, 33.3).
8. **Jwnw in 36.5** is Armant (`אִיוּנוּ`), not Heliopolis; noted.

### Open decisions for the user
- 37.15–37.17 (the crew's "third measuring", *sꜣwj*) and 30.7/30.10–30.11 (Butehamun's sayings) are obscure; rendered
  literally with `?` and a note.
- 37.v4 *mtw=n* "and we will speak": kept as written (TLA emends to "ihr").
- The three gate false positives below (verify reports them; the Hebrew is the plain verb).

### Progress log
- 2026-12-22: letters 16–37 drafted letter by letter, `fill` + `verify LR2` after each; three review passes (formulas
  byte for byte against LR1 and 21/34/35; names vocalized at first occurrence and the trap words; bracket and gate check);
  `build LR2`; `verify LR2 --strict`: 346/346, 0 repeated-line differences, **3 problems = gate false positives**:
  25.2 `שלחתם` ("you sent", root שלח) trips the חתם gate; 29.17 `שנביא` ("that we bring", root בוא) trips the נבא gate;
  29.v4 `הלכתם` ("you went") trips the `כֶּתֶם` gate. Reported, not written around. (2026-12-22: fixed in the tool by the coordinator, §15.6.6; `verify LR2 --strict` now 0 problems.) `check_bible_quotes`: 0 problems
  (annotated, intro, translation-LR2, translation).

### The text on its own terms
- **The secret order** (21, 34, 35). To the old scribe Tjary (21) it is conditional and indirect: "if it is found true",
  two baskets, the water at night, no verb of killing; to the controller Payshuuben (34) it is plain: "and kill (them)
  (*ẖdb*), and throw them into the water at night", no condition, no baskets, "let no one in this land know"; to Nodjmet
  (35) – after a warm greeting and prayer – "have them killed, have them thrown into the water at night". Each of the
  three is told to unite with the other two. There is no court: the inquiry is in Piankh's house; the river leaves no
  body and no tomb. In the same letter (21.7–21.v1) Piankh asks "Pharaoh – over whom is he still superior?".
- **The army and the tomb:** Piankh asks for chariot poles (31), for gold and silver (21), orders an ancestor's tomb
  opened and kept closed till he comes (29); he gives five Nubian servants to the crew "from the commanders to the
  crewmen" and forbids one to oppress his fellow (31.12).
- **The households:** women run the estates and the temple grain (Henuttawy 37, Mutemope 36, Hemesheri 32); oracles of
  Khnum at Elephantine (32) and of Amun of Medinet Habu (37.v3) decide practical matters.

### Key parallels
- 21.7 / 34.6 2 Sam 11:15 [equivalent] (a letter ordering a man's death in secret).
- 31.12 `לֹא תַעֲשֹׁק אֶת רֵעֲךָ` Lev 19:13 [equivalent] (*ꜥšg*).
- 37.7 `אֵיפָה וְאֵיפָה` Deut 25:14 [cognate: loanword] (a measure larger than the standard).
- 29: Ex 24:3, 1 Sam 30:19, Gen 10:6, Ps 23:1; 16.13 Zech 1:3; 26.5 Prov 12:17.

### Lines shared with other texts
- 21.2 = 34.2 (= 35.5, feminine); 21.3 = 34.3; 34.5 ≈ 35.v1; 21.7 ≈ 34.6–34.v1 ≈ 35.v2. 31.16–31.v1 ≈ 33.3b ("for a
  testimony"). The LR1 formulas throughout (greeting, prayer, `כאשר מכתבי יגיע אליך`, `טובה בריאותך`).

### Proposals for the shared renderings (new in LR2; with lemma ids)
- Formulas: Piankh's opening (Decision 1); *jḫ rḫ=k sw* `דַּע נָא אֶת זֹאת`; *jri̯ mtr.w* (tla77770) `הָיָה לְעֵדוּת`.
- ẖdb (tla124950) `הֵמִית`; ḫꜣꜥ `הִטִּיל` (37.v6 "abandon" `עָזַב` by sense); mstj (tla76010) `סַל`; ꜥšg (tla41170) `עָשַׁק`;
  smy (tla134830) `דִּוּוּחַ`; mrkbt (tla73010) `מֶרְכָּבָה`; šꜥ.t "knife" (tla152310) `סַכִּין`; tkꜣ (tla173620) `לַפִּיד`;
  ḏḥ (tla185230) `עוֹפֶרֶת?`; mḥnk (tla855703) `מְקֹרָב`; bnj.t (tla56000) `מַמְתָּק`; mhn (tla73180) `אַרְגָּז`; ẖꜣr
  (tla122580) `שַׂק`; jp.t (tla24120) `אֵיפָה`; hnw (tla98700) `הִין`; ṯnf (tla175920) `מָדַד`; ḫꜣy (tla113660) `מוֹדֵד`; jtḥ
  (tla33410) `מָשַׁךְ`; ḥtp-nṯr (tla111480) `קָרְבַּן־הָאֵל`; bd.t (tla58430) `כֻּסֶּמֶת`; sṯꜣ.t (tla148840) `סְטָאת`; dqr
  (tla180950) `פְּרִי`; snq (tla138280) `הֵינִיק`; rnj (tla94810) `עֵגֶל`; ḥsq (tla110200) `כָּרַת`; sḥḏ (tla141250) `נִקָּה?`;
  ḫꜥ.w (tla114680) `כֵּלִים`; kꜣ.wtj (tla853549) `פּוֹעֵל`; qnb.t (tla161350) `מוֹעֶצֶת־הַשּׁוֹפְטִים`; smtr (tla135950)
  `חֲקִירָה`; šꜣ.jw (tla151300) `כְּפִי הַמַּגִּיעַ`; mss (tla600233) `כֻּתֹּנֶת`; ḥmꜣ.t (tla105070) `מֶלַח`; ḥtr (tla111840)
  `מַס`; kr (tla165030), bjr (tla56310) `סְפִינָה`; pš (tla62290) `חֵלֶק`; wr.t-ḫnr (tla853624) `גְּדוֹלַת־הַהַרְמוֹן`; jtj-nṯr
  (tla32860) `אֲבִי־הָאֵל`; wꜥb (tla855694) `הַטָּהוֹר`; stm (tla856043) `כֹּהֵן־הַסֶּם`; zẖꜣ-wdḥw (tla852686)
  `סוֹפֵר־שֻׁלְחַן־הַמִּנְחָה`; ṯꜣtj (tla856143) `וְזִיר`; ꜥꜣ-n-št (tla35050) `גּוֹבֵה־הַמַּס`; jnb (tla27190) `גָּדַר`; sm.w
  (tla134140) `עֵשֶׂב`; sꜣi̯ (tla126200) `שָׂבַע`; gr (tla167750) `שָׁתַק`; Km.t (tla164430) `כֵּמֶת`.
- Names (first occurrence vocalized): `שֶׁדְסוּחוֹרִי`, `עַגְנִי`, `חֶרֶרֶת`, `טוּטוּ`, `אָחְמֶנוּ`, `סָטֶת`, `טוּיָא`,
  `תָּאמֶגָ׳א`, `נֶס־אָמֶנוֹפֶּה` (N,j-sw-Jmn-jp,t, tla600386), `מוּתֶמוֹפֶּה`, `נֶס־סוֹבֶּךְ`, `אִיוּנוּ` (Armant),
  `פֶּן־אִיוֹף־נֶרִי`, `עַחָא־עָא`, `סְעַנְחְ־סוֹבֶּךְ`, `סֶחָאי־אֶן־אִיתִי` (tla853525), `פֶּן־חַעְפִּי`, `עָא־נֶרִי`, `נֶס־אָמוֹן`,
  `עַחָאוּ־נֶפֶר`, `חֶנוּת־תָּאוִי` (§15.2), `פֶּנְתָּחוּנַחְט`, `סָארִי`, `אִיתִי־נֶפֶר`, `פַּסֶנִי`, `נֶס־פָּא־מֶדוּ־שֶׁפֶס`,
  `פָּרַא־חֶר־וֶנֶמֶף`, `פָּוֶנֶשׁ`, `טְמָאם`, `מֶן־מָאַת־רַא־נַחְט`, `מֶרִי־גֶ׳חוּתִי`, `נֶבֶת־וּוּ`; Jmn-ẖnm-nḥḥ
  `אָמוֹן־הַמְּאֻחָד־בַּנֶּצַח`; 16–29 names as listed in the file (פִּיעַנְח, נוֹגֶ׳מֶת, פַּיְשׁוּוֶבֶּן, קֶנִי־חְנוּם, חֶקָא־נֶפֶר …).

### Lessons for the guidelines
- The gates on roots (חתם, נבא, כתם) match inside ordinary inflected verbs (`שלחתם`, `שנביא`, `הלכתם`): a word-boundary
  or morphology-aware match would remove these false positives.
- Parallel copies of one order (21/34/35) are best drafted together: copy the Hebrew of the identical lines first, then
  mark the differences – the differences are the content.

## LR3 38–61 (Round 10 run 3, translator 4)

### Scope
Letters 38–61 (370 lines): the rest of Černý's edition (38–50) and the later-published letters (51–61: the Bankes
papyri, pBM 10411, 10419, 10440, 10190, pLouvre 3169, and the royal order to Panehsy, pTurin 1896), in
`annotated-LR3.rtl.md`; the intro `translation--intro-LR3.rtl.md` ("# מכתבים 38–61: הבית, המחנה והמלך"); built into
`translation-LR3.rtl.md` and `translation.rtl.md`. The archive intro (`translation--intro-LR1.rtl.md`) gained one paragraph
on the three parts. The LR1/LR2 formulas and names (§15.6.5–6) copied byte for byte.

### Sources consulted
`egypt_tools.py data LR3`, `tr LR3` (the TLA German), renderings §§3–4, §11–§15, the LR1 and LR2 sections above.

### Decisions
1. **Superior first** as before: 53.1 and 56.1 (Butehamun to his father; 56.1 and 56.v5 `מאת` for the TLA's "von"),
   footnotes. 39.1 is the only letter where the general names himself: `שר־הצבא (ו)מנהיג קשתי פרעה – חיים, שלום, בריאות –,
   פִּיעַנְח` (the title wraps the name).
2. **The prayer formulas** extended without new wording: `לתת לכם`, `תנו שתחיי` (feminine), `בזורחו ובנוחו` (56.3),
   `אכן, חי אני היום; מחר – בזרועות האל` split over 52.7–52.8; 57.7 *ꜥ* (one arm) `ביד האל`, noted.
3. **Gods of the west bank** (45, 50, 53, 56): `אמון־המאוחד־בנצח`, `אמון קדוש־המקום`, `אמון־הפגישה־הטובה`,
   `אמון כסאות שתי הארצות`, `מֶרֶתְסֶגֶר`, `אָמֶנְחֹתֶפּ`, `נֶפֶרְתָּרִי`; `חוֹרוּס של בָּאכִי` (Kuban); `הנוּבְּתִי` (Seth, 47.2, 57.4);
   gods without *n* in a list get `(אל)`.
4. **The royal titulary (61.1–61.3)** translated by meaning, the throne and birth names transliterated
   (`מֶנְמָאַתְרַא־סֶטֶפֶּנְפְּתָח`, `רַעְמְסֵס־חַעֶמְוָאסֶת־מֶרֶרְאָמוֹן`); Jwnw = `אוֹן` [cognate: loanword, Gen 41:45].
5. **Gate-driven choices:** `ענית` for *ḫsf* (not `השבת`, the שבת gate); `באחרית עונת־הקציר` (not `סוף`, the סוּף gate);
   ꜥfd `ארון`/`ארגז`, fꜣy.t `אפריון` (not `תיבה`, the ḏbꜣ.t gate); 60.7 *m-jri̯* at a line end `אַל` + `[סטייה מן הנוסחה…]`
   (as LR1 2.v6).
6. **Names harmonized:** Pꜣ-n-tꜣ-ḥw.t-nḫt `פֶּנְתָּחוּנַחְט` (LR1's form; LR2 37.6 corrected from `פן־תא־חות־נחט`).

### Open decisions for the user
- 46 (the joke letter) and 47 (the detained fishermen) have obscure lines (46.v1–v2, 47.5–47.6, 47.13); rendered
  literally with `?` and notes. 47.v2 *mtw=tn* kept as written (TLA "wir").
- 61.11 the stones and pigments: transliterated with a gloss; `אודם` for carnelian only in brackets.

### Progress log
- 2026-12-22: letters 38–61 drafted letter by letter (38–44, 45–49, 50, 51–55, 56–61), `fill` + `verify LR3` after each;
  three review passes (formulas against LR1/LR2; names vocalized at first occurrence and the trap words; gates);
  `build LR3` (and LR1, LR2 rebuilt: 0 problems each); `verify LR3 --strict`: 370/370, **0 problems**;
  `check_bible_quotes`: 0 problems (annotated LR2/LR3, intros LR1/LR3, translation-LR3, translation).
- Also fixed in LR2: a wrong character (U+A8F3 for ꜣ) in two apparatus quotes.

### The text on its own terms
- **Prayer as daily practice:** Butehamun stands "every day in the forecourt" of Medinet Habu praying for his father
  (53.v1–v2, 56.4); the old scribe, sick in Nubia, prays to the god "who rests in this mountain" (50.3, 58.3).
- **Honour and insult:** 46 – an older man apologizes and defies at once, with the parable of the wife blind in one eye
  whom her husband "discovered" after twenty years; 53.8 – the son denies "neglect" of his father.
- **Power:** the general's luxury requests and the remark that "the great ones of the Meshwesh are over me daily" (55.v9);
  the vizier and the Meshwesh in the Delta (60); the king's order to Panehsy in year 17, before the war (61).

### Key parallels
- 41.4 `לֹא תַעֲנֶה בְרֵעֲךָ עֵד שָׁקֶר` Ex 20:12 (the corpus numbering) [equivalent] (*mtr n ꜥḏꜣ* "false testimony").
- 61.3 `אֹן` Gen 41:45 [cognate: loanword]; 61.6 `שַׂר הַמַּשְׁקִים` Gen 40:2 [equivalent] (*wdpw* of Pharaoh).

### Lines shared with other texts
- 42.6 ≈ LR2 30.9 (`תן יד … באנייה`); 45.9 ≈ LR2 30.3–4; 56.8 ≈ LR2 30.4–5; 56.9–56.11 answer 50.6–50.8 (the same names);
  58.8 / 50.13–20 the seventeen spears.

### Proposals for the shared renderings (new in LR3; with lemma ids)
- dyw (tla177820) `מָנָה`; smj (tla134820) `הִתְלוֹנֵן` / `דִּוֵּחַ`; tkn (tla173680) `פָּגַע`; ḥty (tla112400) `נֶזֶק`; jmw
  (tla25990) `אֳנִיָּה`; ꜥš ḥꜣ.t (tla40890) `קָרָא בַּחַרְטוֹם`; rs-tp (tla96000) `בְּעֵרָנוּת`; jwꜣ.yt (tla22230) `עוֹזֶרֶת?`; ḥnw
  "jar" (tla106280) `כַּד`; wꜣḏ (tla43620) `אֶבֶן יְרֻקָּה`; mnḥ (tla70920) `שַׁעֲוָה`; sw-mḏ (tla129720) `עָשׂוֹר`; psḏ.t (tla62500)
  `תְּשִׁיעִיָּה`; smd.t (tla136030) `פְּקוּדִים`; sḫr.t (tla142830) `צְרוֹר`; nḏnḏ (tla91600) `שָׁאַל לִשְׁלוֹם`; ḥḏn (tla112780)
  `כָּעַס`; šf (tla154080) `כָּבוֹד`; sḥwr (tla852704) `קְלָלָה`; sbj (tla853499) `הֲלָצָה`; kꜣmn (tla163570) `עִוֵּר`; nmḥw (tla84370)
  `דַּל` (`יָתוֹם` reserved); qbꜥ (tla160150) `הִתְלוֹצֵץ`; ṯtṯt (tla177530) `רָב`; sktj (tla146540) `סְפִינָה`; wjꜣwjꜣ (tla600207)
  `קַלּוּת`; ḏdḥ (tla186320) `כָּלָא`; bꜣkw (tla53820) `עֲבוֹדָה`; wtn (tla51170) `פָּרַץ`; wrš (tla48130) `בִּלָּה (אֶת הַיּוֹם)`
  / `הַתּוֹרָן`; ḥmꜣy (tla105080) `חִלְבָּה?`; spẖr (tla133040) `רָשַׁם`; smḫ (tla135600) `שָׁכַח`; nḥb.t (tla85920) `מִשְׁאָלָה`;
  wšb (tla50340) `הֵשִׁיב`, ḫsf `עָנָה`; šrdn (tla156880) `שֶׁרְדֶּן`; wdf (tla51620), jsq (tla31730) `הִתְמַהְמֵהַּ`; ꜥfd.t
  (tla37490) `אֲרוֹן` / `אַרְגָּז`; mwt (tla69320) `מֵת`; dḥꜣ (tla180380) `קַשׁ`; ḥrr.t (tla109110) `פְּרָחִים`; ṯbw (tla174560)
  `גָּבִיעַ`; sty (tla147890), ꜥḥꜣ `חֵץ`; znḥ (tla500330) `רְצוּעָה`; pr-pḏ.t (tla854386) `נַרְתִּיק־הַקֶּשֶׁת`; jsp.t `אַשְׁפָּה`; mꜣmꜣ
  (tla67120) `דּוּם?`; šꜥy (tla152490) `עוּגַת־שַׁעַי`; ḏprtj (tla183720) `כַּד־גֶ׳פֶּרֶת`; sqnn (tla147240) `שֶׁמֶן`; bꜥ `זִלְזוּל`;
  ḫnti̯ (tla119140) `הִפְלִיג דָּרוֹמָה`; ꜣq (tla290) `אָבַד`; wdpw (tla853409) `מַשְׁקֶה`; fꜣy.t (tla63550) `אַפִּרְיוֹן`; ḥrs.t
  (tla109190) `חֶרֶסֶת (אֹדֶם)`; ḫnm.t (tla118140) `חֶנֶמֶת`; ḫsbd (tla120720) `כָּחֹל`; wḫꜣ "letter" `אִגֶּרֶת`; nbw.ty (tla81820)
  `הַנּוּבְּתִי`; Jmn-ẖnm.t-nḥḥ (tla853501) `אָמוֹן־הַמְּאֻחָד־בַּנֶּצַח`; Mšwš (tla76410) `מֶשְׁוֶשׁ`; šmw (tla154850)
  `עוֹנַת־הַקָּצִיר`; ḥm.t "servant" (tla104810) `שִׁפְחָה`; qnqn (tla161450) `הִכָּה`; bnd (tla850454) `קִשּׁוּא?`.
- Names (first occurrence vocalized): `פַּסֶג`, `בָּאכֶנְחוֹנְסוּ`, `עַנְחֶף`, `הֶדְנַחְט`, `קָאשׁוּתִי`, `תָּא־בָּאכִי`,
  `וֶסֶרְמָאַתְרַא־מֶרִיאָמוֹן`, `אִיוּפֶנְאָמוֹן`, `חוֹנְסוּמֶס`, `מֶנִינֶפֶר`, `תָּא־כָּמֶנֶת־שֵׁרִית`, `שֶׁדְסוּמוּת`, `תָּא־נֶגֶ׳מֶת`,
  `תָּא־פֶּסֶס־[…]`, `כֶּסִי`, `אָמוֹן־פָּנֶפֶר`, `תָּנֶתְתָּבֶּחֶנֶת`, `פָּחַאגִ׳י`, `פֶּתֶרְפַּינֶב`, `עַנְחְמָאַת`, `פַּיפְּנוּ`,
  `צָ׳אוּ־אֶן־מֶחִי־אֶם־חָב`, `אִימוֹתִי`, `אָמֶנֶמִיפֶּת־נַחְט`, `חָאפִי`, `בָּאכֶנְמוּת`, `סֶר־[…]`, `פֶּר־חֶבִּית`, `אִינֶס`; Sṯj `סֶטִי`.

### Lessons for the guidelines
- Gates on Hebrew roots also catch ordinary words (`השבת` "you answered", `סוף` "end"); the remedy here was a synonym.
- The TLA's `data` output for LR3 has letters whose first line is labelled `.x` (45.x, 49.x) or begins at `.2` (47.2):
  keep the labels as given.

## Independent review (Round 10 run 3, reviewer 2): LR1, LR2, LR3

Every line read against the base (`data`, `tr`), the `?` readings given a second opinion in their entries
(`- **סקירה:** **קריאה שנייה (?):** …`), every change noted in a `- **סקירה:**` bullet of its entry; `build`, `verify --strict`
0 problems, `check_bible_quotes.py` 0 problems per key.

**Bracket rule applied (stated once):** no `[ ]` or `( )` inside a Hebrew word, except a one-letter prefix that renders a
wholly restored separate Egyptian word (`[ה]` for a restored *pꜣ*, by `../renderings.md` §2.1; by the same reading `[ו]` for
a restored *mtw* / *jw*, `[ל]` / `[ב]` for a restored *n* / *m*), since bracketing the whole Hebrew word would mark the
written verb or noun as restored. A Hebrew coordinating `ו` needed by Hebrew syntax in a list is not marked (as in the
formulas' `ובני האדם`); an added preposition is a separate word `(מן)`, `(אל)`, `(על)`, never `(מ)X`.

### LR1 (letters 1–15): 92 lines changed
- **Tense, mood, voice (17):** 1.7 `jry=j jḫ r=tn` is "what have I done to you" (the verb, tla851809), not `אליי`;
  1.8 *bw jri̯* aorist `האין … גורם` (was `לא יגרום`); 1.v5 Third Future `תלכו … ותיטלו` (was imperatives, against
  formula 8); 3.5 *ḏi̯=f jwi̯* `גרם שתבוא` (was `שלח`); 3.8 *jw=j ṯzy* `אעלה` (was First Present); 3.13 perfective
  *sḏm=f* `עשה` (was `עושה`); **4.7 `– אמרת. כשורה הוא, זה אשר עשית.`** (was `אמרת אותו כשורה. זה אשר תעשה:`: *j.n=k* closes
  the quote, *sw m-šs pꜣj j:jri̯=k* is a First Present with a past relative form, as 2.v4 and the TLA; the same misreading
  fixed in LR2 22.4); 4.v4 conjunctive prohibition `ואל` (was `ו(ש)לא`); 4.v13 relative past `מצאת`; 6.4 cleft participle
  with auxiliary `(הם) אשר יראו` (was `העושים, הרואים`); **9.v3, 9.v15 *j:jri̯.t* + infinitive = "until"** (`עד אשר יביא
  אותי אמון`, `עד (אשר) אבוא`; was a "second tense" and `(כאשר)`); 9.v15 `שלא תדבר`; 9.v18 `והוא עשה`; 9.v19 `והוא אמר`;
  9.v21 infinitive `(כדי) לגרום`; 12.v3 `תגרום שיבוא`; 9.4 *jmi̯* to the gods `לתת שיביא` (formula 3).
- **Brackets (≈ 35):** partial restorations unbracketed (2.v3, 2.v8, 2.v9, 4.13, 4.v17, 4.v19, 7.v13, 9.16, 13.v5, 14.v5);
  missing brackets added (1.3 `[וכל]`, 2.11 `[ליטול]`, 7.v17 `[אל]`, 9.1 `[פרעה]`, 9.v11 `[כל] דבר אשר`, 11.5 `[ואמלא]`,
  13.6, 13.9); brackets inside words removed (1.7, 7.v11, 9.14, 9.v1, 11.v1, and every `(מ)X` / `(ו)X` / `(ש)X`: 1.10,
  2.12, 3.v3, 4.13, 6.6, 6.v1, 7.10, 7.v1, 7.v15, 9.2, 9.5, 9.17, 10.4, 12.7, 12.v1, 12.v4, 13.8, 14.2, 15.13, 15.15);
  7.1 `[ה]קבר`, 7.11 `ו[ל]נטוע`, 14.v2 `[…]? […]?` (was `[ו]?`).
- **Words added outside `( )` / omitted (4):** 3.v4 `הזאת` dropped (not in *pꜣ ky ḫrw*); 3.11 the missing verb `(ותיתן)`;
  9.12 subject and object `היא סילקה את המחלה` (was `סילקה (אותה) המחלה`, reversed); 9.v10 `כאחד` (was `לבדך`, against
  *m šmi̯ wꜥ jrm*).
- **Consistency (≈ 22):** plene `תיתן / ותיתן / ותיתנו / ייתן` everywhere (`תתן` / `יתן` mixed before; all three files);
  *Nʾ.t* always `נֹא` (12.5, 12.8, 12.10: unvocalized `נא` reads "please"); 15.14 *r-ḏr zp-2* `כולנו, כולנו` as in its own
  line (was `כליל, כליל`); 15.v2 `סג׳ע` (3.v2 `סֶגֶ׳עַ`); Ṯꜣry vocalized `טְיָארוֹי` (1.v7, 7.v18, 9.14, the notes and the
  intro), so that its letters are those of the 43 unvocalized `טיארוי` of the three files and of `../renderings.md`
  §15.6.6's formula; 1.1 Bꜣk-n-Mw.t `בָּאכֶנְמוּת` (LR3's, as `בָּאכֶנְחוֹנְסוּ`; was
  `בָּאךְ־אֶן־מוּת`); 12.2 Wsr-mꜣꜥ.t-Rꜥw-mry-Jmn `וֶסֶרְמָאַתְרַא־מֶרִיאָמוֹן` (LR3 45.x; `מָאַתְרַא` as LR2 37.v15, LR3 61.3;
  was `אוּסֶרְמָאעַתְרַע`).
- **Notes and intro (reserved words, 7):** `נסוג` → `נדחק` (3.9, intro), `נמחה` → `נמחק` (9.20), `הבריאה` → `האל הקדמון`
  (9.3), `שאולה` → `שעברה אל` (9.v7), `אלים זרים` → `אלי מקומות אחרים` (7.5), `לסרב` → `לומר "לא"` (10.8).
- **Formulas §15.6.5:** checked by script over the three files (greeting, prayer, `ועוד זאת:`, `כשורה אני`, `אל תניח
  ללבבך (ללכת) אחריי`, the "today / tomorrow" formula, `כאשר מכתבי יגיע`, `שולח אני כדי להודיע`, `מלשלוח`, the closing,
  `דבר נוסף`, `הוא (מכתב) אל`): identical wherever the Egyptian is.
- **Second opinions (`?`):** 27 entries; all kept as marked (the `?` follows the base or a genuinely obscure word); 14.v2
  only changed. The third pass: `translation-LR1.rtl.md` read through after the fixes; register plain, no further change.
- **For the lead:** `../renderings.md` §15 (the name table, line "Ḏḥwtj-ms (Ṯꜣry)") still has `טְיָרוֹי`: change it to
  `טְיָארוֹי` (the files and §15.6.6 write `טיארוי`). The bracket reading above (`[ו]` / `[ל]` / `[ב]` by analogy with §2.1's
  `[ה]`) is the reviewer's: confirm or rule.

### LR2 (letters 16–37): 74 lines changed
- **Tense, mood, voice (≈ 18):** **18.4–18.5 and 22.4** `– אמרת. הוא כשורה – מה שעשית. תעשה כמו כן` / `– אמרת. כשורה
  היא, השליחה אשר עשית.` (was `אמרת אותו כשורה …`: the misreading of LR1 4.7); 16.8–16.9 *wnn=f … jw=f ḫpr* `כאשר
  יהיה … יהיה כשורה` (was two main clauses); 17.8 `ותשלח` (*=k* singular); 23.7 the gods addressed in the plural `חלצו …
  הביאו`; **27.5–27.6** *j:jri̯ X wḏi̯ … jw jri̯.y=k* `(כאשר) ייצא הכוהן … תתאחד עמו` (was past `יצא … ותתאחד`); **27.9–27.10,
  27.v5, 29.v4, 37.16** *j:jri̯(.t) X sḏm* "until" `עד אשר יבוא` etc. (was `(עד) אשר יעשה … בוא` and `(עד)` in brackets:
  `עד` renders the form); 29.22 *jmi̯ jni̯.tw* `תנו שיביאו`, *ḏi̯.t jwi̯=w* `ותגרמו שיבואו`; 31.7 Third Future `תביאו`
  (formula 8); 35.v3 conjunctive `ותשלחי`.
- **Brackets (≈ 40):** partial restorations unbracketed (16.4, 16.11, 19.1, 22.4, 26.3, 27.v1, 29.8 ×2, 32.1, 37.v19);
  missing brackets added (29.28, 29.29, 31.4, 31.v1, 24.v4 `[יום יום]` – and LR1 1.6 to match); brackets inside words
  removed (24.v6, 25.4, 25.5, 26.v4, 27.2 ×2, 27.v3, 29.3 ×2, 29.11, 29.13, 29.15, 29.19, 31.2, 31.3, 31.v6, 32.v6, 35.3,
  35.4, 36.7, 36.10, 36.v9, 37.v15–37.v17); 37.v12–37.v13 the restored *[nb]* `[כל]` placed with its noun (was `[...]`).
- **Consistency (≈ 20):** *Nʾ.t* `נֹא` (23.7, 26.1, 26.v7, 29.9, 29.14, 29.24, 30.6 ×2); Jmn-ẖnm(.t)-nḥḥ (tla853501) one
  Hebrew in the three files, `אמון־המאוחד־בנצח` (LR1's, as Sinuhe R7 *ẖnm* `מאוחד`; LR2 had both, LR3 `המתאחד`; 7 lines here);
  the formula `ואמלא את חיקי` (17.6, 23.7: `(את)`); 17.7 `אֵל` vocalized; `אמון־רַא` vocalized (27.1, 27.2, 32.3); plene
  `תיתן` (8 lines).
- **Reserved word in a `>` line:** 29.v13 `ונסוגים אנו` (root נסג, Deut 19:14) → `וחוזרים אנו לאחור`. **Gate bug:** the
  נסג gate (`…|נסוג|נסג)(?![א-ת])`) misses inflected forms (`ונסוגים`, `נסוגה`); reported, not written around.
- **Notes:** 27.5 `התנין` → `התמסח`; 25.3, 26.v4, 34.6 `משפט` (justice) → `תביעה` / `הכרעה` / `מועצת־שופטים`; 27.v2 `בעולם`
  → `במנגנון`.
- **Second opinions (`?`):** 28 entries, all kept (the `?` follows the base's `?` or an obscure word: *ꜥrw*, *ḥy*, *ḏḥ*, *wḏḥ*,
  *swḏ*).
- **Left for the lead:** 29.21 *mtw=f tm ḏd* is read `ולא יאמר` (conjunctive); the TLA has a past ("er sagte nicht"):
  kept, the conjunctive does not continue a past narrative.

### LR3 (letters 38–61): 92 lines changed
- **Tense, mood, voice (≈ 12):** 42.4 the restored conjunctive `[ותשלח] [לנו]` (was the imperative `[ו]שלח`); 45.v5, 56.15
  Third Future after *wnn … spr* `תשלח` (formula 8); 48.5 *gmi̯.n=n* `אשר מצאנו` (was `נמצא`); **55.5 *jw=k tm r ḏi̯.t*
  `ולא תגרום שיבוא מהר`** (Third Future, was past `ולא גרמת`); 55.4, 53.11, 56.v5 *ḏi̯ … jwi̯* `גרם שיבוא` (was `שלחתי`,
  `שיביאו`); 50.v12 *r ḏi̯.t jni̯.tw* `לגרום שיביאו`; 52.8 *jry=f* `יעשה` (was `ייתן`); 52.9 *jḫ ḏd=k* `אמור נא`, 57.v1 *j[ḫ]?*
  `נא?` (was `הוי`); 47.3, 53.8 *yꣳ* `אכן` (was `הוי`); 56.13 *[jni̯.tw] [=tw]?* `[יביאו] [אותך]?` (was `[הביאו] [אותו]`,
  against `כשאתה חי`); 59.v1 *jni̯=j* `שאובא` (was `(יביאו)` for a written verb); 47.v2 `ותבואו` (written, was in `( )`).
- **Brackets (≈ 45):** partial restorations unbracketed (38.4, 38.7, 42.1, 45.2 `אומר`, 50.6, 50.v4, 55.11, 55.v12, 57.v2
  `חמת־שרית`); **47.3 reversed** (`[בכל] יום` → `בכל [יום]`: *rꜥw* is restored, *nb* written); brackets inside words removed
  (38.1, 40.7, 47.10, 49.x, 50.7, 50.11, 50.12, 50.v6 – `ב[בית]ך`: the noun is lost, `בית` was a guess –, 50.v12, 52.2, 53.2,
  53.12, 54.1, 56.1, 56.2, 56.v5, 57.v2, 58.3, 58.7, 58.vA, 59.3, 59.9, and every `(ו)X` / `(ש)X` / `(ל)X`); 50.13
  `[לא]`, 50.11 `[דבר] נוסף` added.
- **Names, one Hebrew in the three files (by TLA id):** Hd-nḫt (tla704461) `הֶדְנַחְט` (42.5, 53.v8, 54.v4, 56.15: was
  `חֶדְנַחְט`, against §2.2 *h* = ה and LR1–LR2); Ṯꜣw-(n)-mḥ.j-m-ḥꜣb (tla853599) `צָ׳אוּמֶחִי־אֶם־חָב` / `צָ׳אוּ־אֶן־מֶחִי־אֶם־חָב`
  (54.2, 54.5, 54.6, 54.v5: was `טָאוּ…חַאבּ`, *ṯ* = צ׳); Jmn-ṯḥn-nfr (tla853144) `אמון־הפגישה־הטובה` (50.9, 53.5, 53.v2, 56.13:
  was `אמון של המפגש הטוב`); Jmn-pꜣ-nfr (tla705603) `אָמוֹן־פָּנֶפֶר` (50.v1); Jmn-ẖnm(.t)-nḥḥ `אמון־המאוחד־בנצח` (≈ 10 lines);
  šrdn `שֶׁרְדֶּן` (50.16); `אָתוּם`, `בָּאכִּי` vocalized as LR1; Bꜣk-n-Mw.t `בָּאכֶנְמוּת` kept (LR1 aligned to it).
- **Consistency:** *Nʾ.t* `נֹא` (49.2, 52.9, 53.v7); *ḫr-ꜥ* `איך` (50.6–50.7, was `מה שלומכם / מה שלום`); 58.6 `ובני האדם`
  (formula); 57.2 `אֵלְךָ` vocalized (`אלך` = "I shall go"); 39.1 the titles asyndetic.
- **Notes and intro:** 61.5 `נסוג` → `נדחק`; intro `לעולם הקבר` → `לתחום הקבר`.
- **Second opinions (`?`):** 41 entries; all kept except 56.13 and 57.v1 (above). **For the lead:** 43.1 *mḥ*, 47.13
  *sṯn?*, 58.7 *ḏi̯? n?* are written but obscure words rendered `[…]?` (as if lost) [2026-12-22 harmonization, renderings §15.6.8: now `…?`, with 40.6 and 44.10]: an italic `*…*?` would be truer; left.
- **Not changed (checked):** 45.16, 47.v3, 50.15 *bw jri̯=k sḏm* kept `לא` + past (the project's rule allows `לא`; the TLA
  reads a past); 50.3 `תן שיחלץ` (one god; LR1 9.4 now `לתת שיביא` for three gods, as 3.3).

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (LR1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1.3 | n pꜣ ḫr r-ḏr tw=j ḏd n Ḥr,j-šft nb-Nn-nswt Ḏḥw,tj nb-ḫmn,w nṯr nb [nṯr,t] [nb] | של הקבר כולו. אומר אני אל חֶרִישֶׁף, אדון חָנֵס, (אל) תְּחוּת, אדון חֶמְנוּ, (אל) כל אֵל [וכל] [אֵלָה] | `כִּי הָיוּ בְצֹעַן שָׂרָיו וּמַלְאָכָיו חָנֵס יַגִּיעוּ` (ישעיהו ל:ד) | cognate | חנס (*Nn-nswt*, הרקלאופוליס) היא העיר הנזכרת בישעיהו, כזיהוי המקובל. |
| 1.4 | n,tj tw=j zni̯ r =w jmi̯ n =tn [ꜥnḫ-wḏꜣ-s(nb]) ꜥḥꜥ,w qꜣi̯ jꜣw,t ꜥꜣ.t nfr.t jmi̯ n =tn ḥ⸢z(w),t⸣ | אשר עובר אני על פניהם, לתת לכם [חיים, שלום, בריאות], משך ימים ארוך, זקנה גדולה וטובה; לתת לכם חסד | `וְאַתָּה תָּבוֹא אֶל אֲבֹתֶיךָ בְּשָׁלוֹם תִּקָּבֵר בְּשֵׂיבָה טוֹבָה` (בראשית טו:טו) | equivalent | "זקנה טובה" כברכה; במצרית "זקנה גדולה וטובה" היא חלק קבוע מן הברכה במכתב. |
| 1.6 | dwꜣ,w ḥr ꜥ.wj pꜣ nṯr jnk pꜣ n,tj jb (=j) r ptr =tn r sḏm ꜥ =tn m-[mn,t] yꜣ | מחר – בזרועות האל. אני הוא אשר לבי (נכסף) לראות אתכם, לשמוע את מצבכם [יום יום]. אכן, | `אַל-תִּתְהַלֵּל בְּיוֹם מָחָר כִּי לֹא-תֵדַע מַה-יֵּלֶד יוֹם` (משלי כז:א) | equivalent | אותה ענווה לפני המחר; [מקבילה: AM 22.7 `שב לך בזרועות האל`] – במוסר אמנמופה "זרועות האל" הן מקום המנוחה של השותק; כאן הן המקום שבו מונח המחר. |
| 1.9 | nfr bn jnk pꜣy =tn bjn jwnꜣ jḫ ḏd =tn n Jmn-ns,wt-tꜣ,wj Mri̯-s-gr jni̯ wj jw [=j] [ꜥnḫ.k] | הטוב שלכם, אינני הרע שלכם כלל! אמרו נא אל אָמוֹן כִּסְאוֹת שְׁתֵּי הָאֲרָצוֹת ואל מֶרֶתְסֶגֶר: הבא אותי כשאני [חי] | `וְשַׁבְתִּי בְשָׁלוֹם אֶל בֵּית אָבִי` (בראשית כח:כא) | divergence | נדר הנוסע להשיבו בשלום אל ביתו; כאן הבקשה נאמרת בפי בני הבית אל אלי עירם, לא בפי הנוסע. |
| 1.v6 | jrm =tn mtw =tn swnwn n =f mtw =tn ḏd n =f šdi̯ wj | עמכם, ותחלו את פניו, ותאמרו לו: חלץ אותי! | `וַיְחַל מֹשֶׁה אֶת פְּנֵי יְהוָה אֱלֹהָיו` (שמות לב:יא) | equivalent | "לחלות פנים" של אל: לרכך אותו בתחינה; *swnwn* הוא "ללטף, להחניף", אותה תנועה של ריכוך. |
| 2.1 | [zẖꜣ(,w]-) [Ḏḥw,tj-ms,w] [-n-pꜣ-ḫr-ꜥꜣ-šps,j] ⸢n⸣ ⸢ḥḥ⸣ ⸢m⸣ ⸢rnp,t.pl⸣ n [pr]-ꜥꜣ n ⸢zẖꜣ(,w)-⸣ Bw-[t]h-Jmn -n-pꜣ-ḫr | [הסופר] [גחותימס] [של הקבר הגדול והנכבד] של אלפי אלפי השנים של [פרעה] אל הסופר בותהאמון של הקבר. | — | cognate | `פַּרְעֹה` – *pr-ꜥꜣ*, "הבית הגדול", כינוי המלך, הוא מקור המלה העברית (מלה שאולה; `../renderings.md` §4.2). |
| 3.2 | m ꜥnḫ-wḏꜣ-s(nb) ḥz(w,t) Jmn-Rꜥw nswt-nṯr,pl tw=j ḏd n nꜣ nṯr.pl n pꜣ tꜣ jmi̯ n =t[n] [ꜥnḫ-wḏꜣ-s(nb]) [ꜥḥꜥ,w] [qn,w] | בחיים, שלום, בריאות, בחסד אמון־רַא, מלך הָאֵלִים. אומר אני אל אֵלֵי הארץ לתת לכם [חיים, שלום, בריאות], [משך] [ימים] [רב], | `וַאֲמַרְתֶּם כֹּה לֶחָי וְאַתָּה שָׁלוֹם וּבֵיתְךָ שָׁלוֹם וְכֹל אֲשֶׁר לְךָ שָׁלוֹם` (שמואל א כה:ו) | equivalent | ברכת השלום שבראש הדברים אל אדם רחוק; במצרית – "חיים, שלום, בריאות" (*ꜥnḫ wḏꜣ snb*) ובחסד האל. |
| 3.3 | jꜣw,t ꜥꜣ.t nfr jmi̯ n =tn ḥz(w,t).pl qn,w jmi̯ jwi̯ =j [mtw] =j ⸢mḥ⸣ [qn]j | זקנה גדולה וטובה; לתת לכם חסדים רבים; לתת שאבוא [ו]אמלא [חיקי] | `וַיָּרָץ לִקְרָאתוֹ וַיְחַבֶּק לוֹ וַיְנַשֶּׁק לוֹ` (בראשית כט:יג) | divergence | החיבוק של הבא מן הדרך; במצרית "למלא את החיק" באהוב (SS 133 "תמלא את חיקך בילדיך"). |
| 3.6 | Ḏbꜣ jw =j pḥ =f r dmj Ꜣbw jw =f ḏd n =j r-ḏd ky zp bn jw =k jy | אדפו, והגעתי אליו אל העיר יֵב, והוא אמר לי לאמור: פעם אחרת – לא תבוא?, | `מִמִּגְדֹּל סְוֵנֵה וְעַד גְּבוּל כּוּשׁ` (יחזקאל כט:י) | cognate | העיר שבגבול הדרום של מצרים: יב (*Ꜣbw*, "פיל", אלפנטינה) עומדת מול סְוֵנֵה (אסואן), וכך נקראת ב"פפירוסי יב" הארמיים של המושבה היהודית שישבה בה מאות שנים אחר כך. |
| 3.9 | r pḥ Pꜣ-nḥsj r pꜣ n,tj sw j:m =f ḫru̯ =f jḫ ḏd =k n Jmn-ns,wt-tꜣ,wj pꜣy =j nb | להשיג את פָּנֶחְסִי במקום אשר הוא בו – אמר הוא. אמור נא אל אמון כסאות שתי הארצות, אדוני: | `פִּינְחָס בֶּן אֶלְעָזָר בֶּן אַהֲרֹן הַכֹּהֵן` (במדבר כה:ז) | cognate | השם העברי פינחס הוא השם המצרי *Pꜣ-nḥsj*, "הכושי" (כך גם פינחס בן עלי, שמואל א א:ג). |
| 4.11 | m nꜣ n,tj ḫnr m sḫ,t.pl jw nꜣ n,tj m nꜣ mẖr.ypl smn s.w,t.pl ⸢wnn⸣ pꜣ | מאלה המפוזרים בשדות, כשאלה אשר בממגורות נשארים במקומם. כאשר | `נָשַׁמּוּ אֹצָרוֹת נֶהֶרְסוּ מַמְּגֻרוֹת כִּי הֹבִישׁ דָּגָן` (יואל א:יז) | equivalent | הממגורות של התבואה; במצרית *mẖr*, ממגורת הלבנים העגולה של החצר. |
| 4.v10 | r šꜣꜥ-m pꜣ tꜣš n Pꜣ-Rꜥw nfr,yt-r tꜣ šd,w n pꜣ tꜣš mtw =k nwi̯ r tꜣj šrj,t n | מגבול פָּרַא עד החלקה של הגבול, ותדאג לבתו הזאת של | `לֹא תַסִּיג גְּבוּל רֵעֲךָ` (דברים יט:יד) | equivalent | *tꜣš* "גבול" של שדה; כאן בלי איסור, רק תיאור של חלקה (`../renderings.md` §5.2: `גְּבוּל` רק ל־*tꜣš*). |
| 7.6 | pꜣ ⸢(j)m(,j)-rʾ⸣-mšꜥ pꜣy =k nb mtw Jmn jni̯ =k jw =k wḏꜣ.t mtw =j mḥ | שר־הצבא, אדונך; ויביא אותך אמון כשאתה שלם, ואמלא | `וַיִּכְתֹּב דָּוִד סֵפֶר אֶל יוֹאָב` (שמואל ב יא:יד) | equivalent | שר־הצבא כאדונו של הכותב: פיענח, "שר־הצבא", הוא השליט של הדרום, ואליו נשלחים מכתבים ומאתו פקודות (ראו מכתבים 21, 34, 35 ב־LR2). |
| 7.8 | jkm-ꜥꜣ n,tj hn =k n =f ꜣ,t =k mtw nꜣy =k sn.pl nꜣy =k sḫpr.pl ptr =k | המגן הגדול, אשר השענת עליו את גבך; ויראו אותך אחיך וחניכיך | `מָגִנִּי וְקֶרֶן יִשְׁעִי` (שמואל ב כב:ג) | equivalent | האל כמגן; כאן "המגן הגדול" הוא כינוי של אמון כסאות שתי הארצות. |
| 7.16 | ḫr m-dj ⸢pꜣ⸣ ḏd j:jri̯ =k n =j tꜣ mdw n tꜣ r(m)ṯ m nʾ,t r-ḏd m-jri̯ ḫꜣꜥ | והרי, (באשר) לדבר אשר אמרת לי בעניין האשה אשר בנֹא, לאמור: אל תטיל | `הֲתֵיטְבִי מִנֹּא אָמוֹן` (נחום ג:ח) | equivalent | *Nʾ.t*, "העיר" (תבי), היא `נֹא` של המקרא, ואמון שלה הוא "נֹא אָמוֹן". |
| 9.7 | nḏnḏ =k m-dj =f jw =f ḏd n =j tw=k ꜥnḫ.tj tw=k m-šs jw ḥꜣ,tj =j ꜥnḫ jw jr,t.j =j wn jw =j fꜣ.y ḏꜣḏꜣ =j | שאלתי אותו עליך, והוא אמר לי: חי אתה, כשורה אתה. ולבבי חי, עיניי פקוחות, נושא אני את ראשי, | `וַתְּחִי רוּחַ יַעֲקֹב אֲבִיהֶם` (בראשית מה:כז) | equivalent | האב הזקן ששומע שבנו חי, ו"רוחו חיה"; כאן "לבבי חי". |
| 9.9 | j.n =k pḥ =w r =j r-ḏr wp tꜣj šꜥ,t j:ḏi̯ =k n ꜣꜥꜥ Stẖ,j pꜣ sn n wḥꜥ,w Pꜣ-nfr-m-nb jn | – אמרת. הגיעו אליי כולם, חוץ מן המכתב הזה אשר נתת למתורגמן סֵתִי, אחיו של הצייד פָּנֶפֶר־אֶם־נֶבִּי: הוא | `וְהֵם לֹא יָדְעוּ כִּי שֹׁמֵעַ יוֹסֵף כִּי הַמֵּלִיץ בֵּינֹתָם` (בראשית מב:כג) | equivalent | המתורגמן בין מצרים לזרים; כאן *ꜣꜥꜥ*, "המדבר לשון זרה", מתורגמן במחנה בנוביה. |
| 9.12 | 5 hnw n ḥ(n)q(.t) m-mn,t m pꜣy =f bꜣk,w ḫr srwi̯ =st pꜣ mr j:wn j:m =j [m-dy] | חמישה הִין של שכר יום יום כתמורתו. והרי היא סילקה את המחלה אשר הייתה בי. [אל] [תניחו] | `בְּשֶׁמֶן כָּתִית רֶבַע הַהִין` (שמות כט:מ) | cognate | *hnw* "הין", מלה מצרית שאולה בעברית (`../renderings.md` §15.6.1). |
| 9.20 | pꜣ rꜥy,t ḫr m-dj nꜣ zẖꜣ(,w).pl j:ḥwi̯ tꜣ p,t r =w m tꜣ ꜥ,t n zẖꜣ(,w) Ḥr(,w)-j-šrj | של שער הבית. והרי, (באשר) לכתבים אשר המטירו עליהם השמיים בחדר של הסופר חוֹרִי־שֵׁרִי, | `וַיהוָה הִמְטִיר עַל סְדֹם וְעַל עֲמֹרָה גָּפְרִית וָאֵשׁ` (בראשית יט:כד) | equivalent | "להמטיר" כפעולה של השמיים; במצרית *ḥwi̯ tꜣ p.t* "השמיים היכו", דרכה של המצרית לומר "ירד גשם" – דבר נדיר בתבי, ולכן ראוי לדיווח. |
| 9.22 | jw =j sfḫ =w ꜥn jw =k jni̯.t =w r-ẖr,j jw =n wꜣḥ m tꜣ mꜥḥꜥ,t Jmn-nḫt,w pꜣy =j jtj | אתיר אותם שוב; ואתה הורדת אותם, והנחנו (אותם) בבית־הקבורה של אָמוֹנַחְט, אבי. | `וּנְתַתָּם בִּכְלִי חָרֶשׂ לְמַעַן יַעַמְדוּ יָמִים רַבִּים` (ירמיהו לב:יד) | equivalent | גניזה של מסמכים לשמירה לאורך ימים; כאן הכתבים נגנזים בקבר המשפחה. |
| 9.v3 | r mdwi̯ m-dj r(m)ṯ.pl-nb j:ṯtṯt jrm ky j:jri̯.t Jmn jni̯.t ⟨=j⟩ jw =j wḏꜣ.k | מלדבר עם כל אדם הרב עם אחר, עד אשר יביא אותי אמון כשאני שלם. | `עֹבֵר מִתְעַבֵּר עַל רִיב לֹּא לוֹ` (משלי כו:יז) | equivalent | ההרחקה מן המעורב בריב של אחרים; כאן עצת אב פוליטית: בתבי של פיענח, דיבור עם המתקוטטים מסוכן. |
| 9.v7 | mrkb,t.pl n nꜣ r(m)ṯ.pl n,tj m ⸢sḫ,tj⸣ [mj,tt] [mtw] ⸢=k⸣ wḏi̯ mḏꜣ,w H⸢d⸣-[n]ḫt | המרכבות של האנשים אשר בשדה [כמו] [כן], [ו]תשגר את המגאי הֶדְנַחְט, | `וַיֶּאְסֹר יוֹסֵף מֶרְכַּבְתּוֹ` (בראשית מו:כט) | cognate | *mrkbt* היא המלה השמית "מרכבה", ששאלה המצרית בימי הממלכה החדשה, עם המרכבה עצמה; המכתב משתמש בה כמלה מצרית רגילה. |
| 10.4 | Ꜥnq,t jmi̯ ꜥnḫ =tn jmi̯ snb =tn jmi̯ rnpi̯ =tn rꜥw-nb zp-2 | ועַנְקֶת: תנו שתחיו, תנו שתבריאו, תנו שתתחדשו בכל יום ויום. | `תִּתְחַדֵּשׁ כַּנֶּשֶׁר נְעוּרָיְכִי` (תהלים קג:ה) | equivalent | ההתחדשות כברכה; במצרית *rnpi̯*, מן *rnp.t* "שנה": "להיות צעיר כשנה החדשה". |
| 14.v4 | jw =j zꜣu̯ =k jw =j jni̯.t =k jw =k ⸢w⸣ḏꜣ.tj jw =k mḥ jr,t.j =k m pꜣ wbꜣ =j | אשמור אותך, אביא אותך כשאתה שלם, ותמלא את עיניך בחצרי – | `יְהוָה יִשְׁמָרְךָ מִכָּל רָע יִשְׁמֹר אֶת נַפְשֶׁךָ` (תהלים קכא:ז) | equivalent | הבטחת השמירה של האל לנוסע; כאן היא ניתנת בתשובת אורקל, בגוף ראשון של האל. |
| 15.v9 | kꜣmn jw bw jri̯ =f ptr =k ḫr nꜣy =k r(m)ṯ.pl ḏr,w ꜥnḫ-wḏꜣ-s(nb) | עיוורת, כי אינה רואה אותך. והרי אנשיך כולם חיים, שלמים, בריאים; | `וְעֵינֵי יִשְׂרָאֵל כָּבְדוּ מִזֹּקֶן לֹא יוּכַל לִרְאוֹת` (בראשית מח:י) | equivalent | עיני האב שאינן רואות; כאן ההפך: עיני הבן "עיוורות" מגעגועים, כי אינן רואות את האב. |
| 15.v10 | mn ⟨m⟩-dj =w btꜣ m šrj r ꜥꜣ | אין אצלם פשע, מקטן ועד גדול. | `וְאֶת הָאֲנָשִׁים אֲשֶׁר פֶּתַח הַבַּיִת הִכּוּ בַּסַּנְוֵרִים מִקָּטֹן וְעַד גָּדוֹל` (בראשית יט:יא) | equivalent | "מקטן ועד גדול", הצירוף של הכלל, כמו במצרית *m šrj r ꜥꜣ*. |

### Parallels index (LR2)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 16.13 | sw-mḏ bw jri̯ =j nni̯ m ṯꜣi̯ n =f mw ḫr nfr jw =k ḏi̯.t ḥꜣ,tj =k n =f ḏi̯ =f n =k ḥꜣ,tj =f | העשור; אינני נלאה מליטול לו מים. והרי טוב שתיתן את לבבך אליו, ייתן הוא את לבבו אליך, | `שׁוּבוּ אֵלַי נְאֻם יְהוָה צְבָאוֹת וְאָשׁוּב אֲלֵיכֶם` (זכריה א:ג) | equivalent | הדדיות של אדם ואל: "תן לבבך אליו – ייתן לבבו אליך". |
| 21.7 | jw =tn ḏi̯.t sw ⟨m⟩ mstj 2 mtw =w ḫꜣꜥ ⟨=w⟩ ⟨m⟩ pꜣ mw m grḥ jw m-dj ꜥm r(m)ṯ nb n pꜣ tꜣ kt md(w),t jr pr-ꜥꜣ ꜥnḫ-wḏꜣ-s(nb) | תשימו אותם בשני סלים, ויטילו אותם אל המים בלילה, ואל תניחו לשום אדם בארץ לדעת. דבר אחר: הנה פרעה – חיים, שלום, בריאות – | `הָבוּ אֶת אוּרִיָּה אֶל מוּל פְּנֵי הַמִּלְחָמָה הַחֲזָקָה וְשַׁבְתֶּם מֵאַחֲרָיו וְנִכָּה וָמֵת` (שמואל ב יא:טו) | equivalent | מכתב של אדון אל מבצעיו, להמית בסתר אדם שאיננו רצוי; שם המלך אל שר־הצבא, כאן שר־הצבא אל הפקידים. מוטיף משותף לממלכות, לא תלות. |
| 26.5 | ḫr jw mꜣꜥ,t m nꜣy =f mdw,t j.n =k n bw-pw =k sḏm […] sḏd r-ḏd mꜣꜥ =tw ḏd m-wꜥ(ꜥ,w) jr jw pꜣy =k ḥr,j jwi̯ […] | והרי יש אמת בדבריו – אמרת. האם לא שמעת […] את האמרה: אמת היא (דברי) המדבר ביחידות? אם הממונה עליך יבוא […] | `יָפִיחַ אֱמוּנָה יַגִּיד צֶדֶק` (משלי יב:יז) | divergence | אמרה על דובר האמת; במצרית האמרה מעדיפה את מי שמתלונן בשקט, ביחידות, ולא ברבים. |
| 29.2 | zꜣ-[nswt]-n-Kꜣš ⸢(j)m(,j)-rʾ⸣-ḫꜣs,w[t]-rs,pl (j)m(,j)-rʾ-šnw,t.pl-n-šnw,t.pl-pr-ꜥꜣ-ꜥnḫ-wḏꜣ-s(nb) | בן־[המלך] של כּוּשׁ, הממונה על הארצות הנכריות של הדרום, הממונה על אסמי פרעה – חיים, שלום, בריאות –, | `וּבְנֵי חָם כּוּשׁ וּמִצְרַיִם וּפוּט וּכְנָעַן` (בראשית י:ו) | cognate | *Kꜣš* היא `כּוּשׁ` של המקרא: נוביה שמדרום למצרים. |
| 29.13 | nꜣ rmṯ-jz,t.pl ḫr jw =j ꜥḥꜥ m-ẖnw =w jw =j ⸢ꜥš⸣ =st n =w jw =w {r}ḏd jri̯.y =n zp-2 | (ואת) אנשי־הצוות; והרי עמדתי בתוכם וקראתי אותו להם, והם אמרו: נעשה, נעשה | `כָּל הַדְּבָרִים אֲשֶׁר דִּבֶּר יְהוָה נַעֲשֶׂה` (שמות כד:ג) | equivalent | הקריאה בקול באוזני הקהל, והקהל עונה פה אחד "נעשה"; כאן הפקודה היא של שר־הצבא, והתשובה – "נעשה, נעשה". |
| 29.14 | m pꜣ j:ḏd pꜣy =n nb m pꜣy =w ꜥꜣ m pꜣy =w šrj ḫr wnn tw=j nꜥy m Nʾ,t jni̯ nꜣ | כפי שאמר אדוננו – גדולם וקטנם. והרי כאשר הלכתי בנֹא להביא את | `וְלֹא נֶעְדַּר לָהֶם מִן הַקָּטֹן וְעַד הַגָּדוֹל` (שמואל א ל:יט) | equivalent | "גדול וקטן", הצירוף של הכלל. |
| 29.v14 | ḫr jri̯ n =k Jmn-Rꜥw nswt-nṯr,pl nfr nb bn jw =k (j)ꜣt m nkt jw =j hꜣb r rḏi̯.t | והרי יעשה לך אמון־רַא, מלך הָאֵלִים, כל טוב, ולא תחסר דבר. שולח אני כדי להודיע | `יְהוָה רֹעִי לֹא אֶחְסָר` (תהלים כג:א) | equivalent | "לא תחסר דבר" כברכה; במצרית *ꜣtj* "לחסור" (LR1 3.11). |
| 31.7 | jni̯ pꜣ mn n nꜣ ꜥ n mrkbt n,tj m tꜣ s,t | תביאו את שארית המוטות של המרכבה אשר במקום | — | cognate | `מֶרְכָּבָה` – *mrkbt*, מלה שמית במצרית (LR1 9.v7). |
| 31.12 | nfr,yt nꜣ r(m)ṯ-jz.pl r-ḏr jw m-dj ꜥšg wꜥ | ועד אנשי־הצוות כולם; ואל תניחו לאחד לעשוק | `לֹא תַעֲשֹׁק אֶת רֵעֲךָ` (ויקרא יט:יג) | equivalent | איסור לעשוק את הרע; כאן פקודה של שר־הצבא על חלוקת העבדים, שלא ישתלט אחד על חלקו של חברו. |
| 37.7 | mtw =w tm jtḥ =w m wꜥ jp,t ꜥꜣ.t j.n =k tꜣy =k šꜥ,t spr.tw r pꜣ n,tj ṯꜣ,tj jm | ולא ימשכו אותם באֵיפָה גדולה – אמרת. מכתבך הגיע אל (המקום) אשר הווזיר שם, | — | — | [cognate: loanword] `אֵיפָה` – *jp.t*, מידת התבואה; `לֹא יִהְיֶה לְךָ בְּבֵיתְךָ אֵיפָה וְאֵיפָה` (דברים כה:יד) – "גדולה וקטנה"; איפה גדולה למדידה היא בדיוק מה שהסופר חושש ממנו. |

### Parallels index (LR3)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 41.4 | pꜣ mtr n ꜥḏꜣ j:ḏd.n =j […] pꜣj r(m)ṯ jw =st m mdw,t n | עדות השקר אשר אמרתי […] האיש הזה, כשהיה זה עניין של | `לֹא תַעֲנֶה בְרֵעֲךָ עֵד שָׁקֶר` (שמות כ:יב) | equivalent | "עדות שקר" כצירוף קבוע; כאן הכותב מודה בעדות שקר ומבקש לסגור את העניין. |
| 61.3 | Mn-mꜥꜣ,t-Rꜥw-stp-n-Ptḥ ꜥnḫ-wḏꜣ-s(nb) zꜣ-Rꜥw nb-ḫꜥ,w Rꜥw-msi̯-s(w)-ḫꜥi̯-m-Wꜣs,t-mrr-Jmn-nṯr-ḥqꜣ-Jwn,w ꜥnḫ-wḏꜣ-[s(nb]) | מֶנְמָאַתְרַא־סֶטֶפֶּנְפְּתָח – חיים, שלום, בריאות –; בן רַא, אדון הכתרים: רַעְמְסֵס־חַעֶמְוָאסֶת־מֶרֶרְאָמוֹן, האל, שליט אוֹן – חיים, [שלום, בריאות]. | — | — | [cognate: loanword] `אוֹן` – *Jwnw*, עיר השמש: `וַיִּתֶּן לוֹ אֶת אָסְנַת בַּת פּוֹטִי פֶרַע כֹּהֵן אֹן לְאִשָּׁה` (בראשית מא:מה). |
| 61.6 | pꜣ ꜥꜣ-n-pr wdp,w-n-pr-ꜥꜣ ꜥnḫ-wḏꜣ-s(nb) ḏḏ,w jwt =f m nꜣ sḥn.pl n pr-ꜥꜣ ꜥnḫ-wḏꜣ-s(nb) pꜣy =f nb | גדול־הבית, המשקה של פרעה – חיים, שלום, בריאות –, אשר נשלח, ובא בהוראות פרעה – חיים, שלום, בריאות –, אדונו, | `שַׂר הַמַּשְׁקִים` (בראשית מ:ב) | equivalent | משקה המלך כאיש אמונו; כאן הוא שליח המלך לדרום. |
