# Cross-corpus harmonization after Round 15 (2026-12-28; the lead, by the user's delegation)

Principle (as in the earlier passes, guidelines §6.7): one Hebrew per source word across the corpora; the majority / earliest corpus wins unless the cognate rule, a fixed formula, a reservation or a recorded reason decides.
The items are the "Cross-corpus splits left for the lead" of the run reports in `reports/round-15/` (`finalization-plan.md`). Each batch agent was also **the first independent reader of the lines that nobody had read since their last change**. The batches ran one after another, in range A and beside the runs in range B.

| Batch | Read | Changed by the reader | Lines of splits | `>` lines changed or added |
|---|---|---|---|---|
| G, Greek: Hesiod and the Homeric Hymns | 155 | 6 | 7 | 43 |
| H, Hittite, with the older HPM editions parsed again | 97 | 2 | 44 | 52 |
| C, Chinese: the Songs of the South | 50 | 1 | 0 | 5 |
| N, Greek law and the gold tablets | 116 | 4 | 9 | 14 |
| L, Luwian, and the lines of the batches before it | 246, Zarpiya's 9, and 113 of the earlier batches | 4 | 0 | 4 |
| C2, Chinese: the Zhuangzi | 70 | 8 | 3 | 12 |
| E, Old Norse: the Edda | 105 | 0 | 0 | 0 |
| **Together** | **961** | **25** | **63** | **130** |

The rest of the changed lines come from traps run over a corpus, from the repaired base (batch H) and from sources found (batch C). **The lead read every changed line** beside its old form, and batch L read those of G, H, N and C once more; those of L and C2 have no other reader. The Edda's 105 lines were read by the run's own closing reader.

**The lead's rulings:** 功 stays `מפעל` in the Tianwen, against the lead's own leaning (batch C2: the work of Gun failed, and `הישגו` would say that he succeeded); TW 125 may stand on an unsigned page, for the line is starred and its note says so; ἁγνός `זך` in Hesiod and the hymns too (batch N).

**Open for a later pass:** what the pass after Round 14 left (its file); bare `שם` ("put" / "there") and `אומר` ("I will say" / "says") in the corpora outside the Greek; bare `לאחר` "to another man" in some five lines elsewhere.

## Batch G – Greek: Hesiod and the Homeric Hymns

Corpus: `הסיודוס/`, all eight texts. **43 `>` lines changed**: 7 by the splits, 6 of the lines on the reader's list, 30 found by new traps or beside the list. 32 of the 43 are changed in vocalization only.

### 1. The reader

**The method, and where it fell short.** The Greek and its word analysis (without our Hebrew glosses) were printed first, in batches, and the running Hebrew of the whole hymn after it. So:
- DM, AP, HR and HY were read in the order asked, except some lines whose Hebrew the survey of the splits had already shown (such as DM 270, 350, 410, AP 165, 486). For **AF** the Hebrew of lines 1–194 was on the screen before the Greek. The eleven older lines were printed with Greek and Hebrew together.
- No blind translation was written down for any line. This was a check against the source, not an independent translation.

| Text | Read | Stand | Changed |
|---|---|---|---|
| DM | 52 | 51 | 1 (282) |
| AP | 30 | 29 | 1 (486) |
| HR | 29 (157 is one of them) | 29 | 0 |
| AF | 16 | 15 | 1 (30) |
| HY | 17 | 17 | 0 |
| TH, WD, SH, the vocalized lines | 11 | 8 | 3 (TH 153, 259; WD 80) |
| **Together** | **155** | **149** | **6** |

#### Lines of the list that changed
| Line | Before | After | Why |
|---|---|---|---|
| AF 30 | `ונטלה את הדשן (שבקרבנות)` | `ונטלה את השומן (שבקרבנות)` | πῖαρ is the fat, Hestia's share. "Took the `דשן`" is heard as taking the ashes off the altar (Lev 6:3), a false echo with the opposite sense |
| DM 282 | `ולא כלל את יַלְדָּהּ` | `וכלל לא את יַלְדָּהּ` | heard as "and did not include her child" |
| AP 486 | `כפי שאומר` | `כפי שאוֹמַר` | "as I shall say"; heard as "as he says" |
| TH 153 | `בְּמַרְאֶה הגדול` | `בַּמַּרְאֶה הגדול` | the noun was pointed without the article, and its adjective has one |
| TH 259 | `ערבה בקומתה` | `עֲרֵבָה בקומתה` | as TH 355; `בְּמַרְאֶה` stands |
| WD 80 | `שם כָּרוֹז הָאֵלִים` | `שָׂם כָּרוֹז הָאֵלִים` | θῆκε, "put"; heard as "there" |

#### Lines outside the list
| Lines | Change | Why |
|---|---|---|
| HR 533 | `אך הניבוי, הנעלה, חניך־זאוס, שעליו אתה שואל,` → `אך הניבוי שעליו אתה שואל, הנעלה, חניך־זאוס,` | φέριστε, διοτρεφές address Hermes; they were heard as describing the prophecy |
| HR 208 | `ובילד, הנעלה בגברים (ובבירור אינני יודע), נדמה לי שהבחנתי,` → `ונדמה לי, הנעלה בגברים, שהבחנתי בילד (ובבירור אינני יודע),` | φέριστε addresses Apollo; it was heard as describing the child |
| TH 400, 450, 601, 732, 886, 937, 953, 974; WD 18, 169c, 581; SH 123, 128, 136; AP 462 | `שם` → `שָׂם` | τίθημι; "there" |
| TH 645; WD 202; DM 406; AP 261, 534; HR 459, 550 | `אומר` → `אוֹמַר` | "I will say", as WD 286, 661 already had; in DM 406 a goddess would otherwise speak in the masculine |
| TH 909; AP 179, 422, 477; HR 186, 421 | `הערבה` → `הָעֲרֵבָה` | "the steppe", as TH 136, 353, 355 already had |

**New traps** in `hesiod_tools.py`: `שם`, `אומר`, `הערבה` in the table that binds all eight texts, each tied to its Greek; `לא כלל` and `את הדשן` in `MISHEARD`, which the tool applies to the hymns. `MISHEARD` was run once by hand over TH, WD and SH: one hit, WD 474 `אם האולימפי`, a plain "if"; it stands.

#### Prose
Read: the five introductions, the headings of projects 4–8, all 50 footnotes (the 13 new ones are not marked), and "The Homeric Hymns" in `parallels-index.md`. The projects' `project.md` files have no findings of their own beside their tables of parallels; the comments in those tables were read. The line notes (**הערות**) were not read through.

| Place | Before | After | The lines |
|---|---|---|---|
| DM, introduction | the song says of the rites "only" three things | also that whoever is not initiated has another lot after death | 481–482 |
| DM, footnote 4 (38) | line 38 tells of a second cry | perhaps one was told in the gap; 38–39 say only that hills and sea echoed her voice, and that her mother heard | 38–39 |
| HR, heading 260–292 | "The oath by the father's head" | "Hermes denies, and offers an oath by his father's head" | 274 |
| HR, footnote 2 (36) | a proverb "of Hesiod" | the line also stands in Hesiod | who took it from whom is not known |
| HR, footnote 4 (111) | Hermes does not bring fire, he invents a way to make it | he is the first who gave it, and the fire-sticks | 111 |
| HR, footnote 8 (274) | he offers to swear "if they want" | if Apollo wants | the verb is singular |
| HR 383, the parallel | an oath "when there is no witness" | in Exodus no one sees; here Hermes claims that no witness was brought, though a man had seen him | 354, 372 |
| AF, footnote 6 (224) | Dawn "forgot" to ask for youth | it did not occur to her | 223 |
| HY, introduction | only two pieces of hymn 1 are left | this edition has two; papyrus lines found since are not here | `project.md` |
| Key findings | the cattle quarrel "with an oath and no witness" | with an oath by the accused, who says that no witness was brought | HR 354, 372, 383 |

The introductions of AP, HR and AF stand, and all the other headings, footnotes and findings.

**Word analysis mended** where a line read had it wrong: DM 102, 151, 259, 435; AP 84, 470; HR 12, 457, 501; AF 60, 233.

### 2. Splits

**Applied**
| Word | Lines | Before | After | Reason |
|---|---|---|---|---|
| ἄγε | SH 108, 449 | `אבל, קדימה,` | `אבל הָבָה,` | both lines bear it: each has a command after it. In 108 the command is vocalized too, `לְבַשׁ` |
| μῆνις | SH 21 | `קצפם` | `חרונם` | one word in all four places. `קצף` is also the foam of SH 389 |
| ἔπεα πτερόεντα | SH 117, 326, 445 | `במלים מכונפות` | `במילים מכונפות` | plene everywhere |
| διαμπερές | TH 402 | `מן הקצה אל הקצה` | `עד תום` | Zeus "fulfilled" (403) what he had promised to all: to the end, not from end to end. The old words are also those of Exod 26:28, the bar of the Tabernacle |

With the lines: the פירוק, the notes that quote them, `3-מגן-הרקלס/project.md`, both renderings files.

**Kept**
| Word | Hebrew | Reason |
|---|---|---|
| διαμπερές elsewhere | `בלי הפסק` (AP 485, AF 197, 209, 248) / `תמיד` (WD 236, HR 167, 508) / `מן הקצה אל הקצה` (DM 162) | beside "all the days" or "always", and of generations / standing alone / of a report told whole |
| ὕμνος, χλωρός, μινύθω, νηός | as they are | the lead's leaning. ὕμνος was checked in WD 657, 662; the other three were not surveyed again |

### 3. Verification
| Command | Result |
|---|---|
| `hesiod_tools.py verify --strict`, before the first edit | 0 problems, 2 repeated-line differences (both known) |
| the same at the end | the same, exit code 0 |
| `hesiod_tools.py selftest` | 40 lines (3 new: WD 80, WD 202, TH 909), 0 failures |
| `hesiod_tools.py build`, `build_parallels_index.py` | built; 626 rows |
| `python3 -I tools/check_bible_quotes.py` on the 32 changed `.md` files | 0 problems |
| every annotated file against a copy | 43 `>` lines differ, all listed here; the new traps fire on the old form of each line they are meant for, and on no unchanged line |

**Not checked:** the HTML and PDF pages, the print stubs, West's text.

### 4. For the lead
1. **`run-6.md`, "Key findings", and guidelines §5.2, "The Homeric Hymns":** "stolen cattle, an oath and no witness" should follow the index. "Hermes offers an oath and never swears it" is true of the oath by his father's head (274); before Zeus he does swear, by the porches of the gods (383–384), and later he promises with a nod (521).
2. **Guidelines §6.7:** the traps `שָׂם`, `אוֹמַר`, `הָעֲרֵבָה`; μῆνις `חרון`; ἄγε `אבל הָבָה`. Other corpora may have the bare `שם` and `אומר` too; I did not look.
3. **The layouts of TH, WD and SH** were already obsolete by their checksum after run 6, and are so again.
4. **AP 60** `אין לך דשן מתחת לקרקע` (πῖαρ of soil) may be heard as "fertilizer"; the sense survives, and I left it.
5. Weak words that I could not better either: `אמא` (DM 147), `ההומה` (Artemis), `משפטם` (AP 458), `עסק` (AP 397, 453).

## Batch H – Hittite, with the older HPM editions parsed again

Corpora: `טקסים-חתיים/`, and the Hittite parts of `חוקים-ובריתות/`, `מיתוסים-חתיים-וחוריים/`, `תפילות-חתיות/`, `כתבי-המלכים-החתיים/`; `sources/HPM/`.
52 `>` lines changed or added: 6 by the new base, 2 by the reader, 44 by the splits.

### Read this first
- **The parse I was given had a fault, and I did not use it as it was.** In rows without a clause number `hpm2md.py` took the empty number cell for the siglum: 2,765 manuscript rows that had a siglum would have lost it (`?`). I parsed the same raw pages again with a corrected copy and replaced from that. `tools/hpm2md.py` is outside my permitted files and is **not** mended (§6.1).
- **`verify` of HE, and with it `dossier`, fails with 2 problems, by design:** the fifth-day dossier still has two glued footnote numbers that our text no longer has. I may not edit it (§6.2).
- **CTH 324.4 is not one of our texts** (only 324.1 is, as TE), so its § 4' 17 needed no translation. The clause is now in the source.

### 1. The re-parse
198 editions compared: **170 changed, 28 identical**. 225 base lines repaired in 35 annotated files, all found by exact string, and 4 words quoted in the פירוק.

| Kind of change | Count |
|---|---|
| Composite: a footnote number gone (`dāi21` → `dāi`) | 246 |
| Composite: was empty, now there (SH 151, PP 4:61, MW 1) | 3 |
| Composite: changed at HPM itself (HL1 41 `šuwāe[z]zi` → `šuwāezzi`) | 1 |
| Translation: a footnote number gone | 2,004 |
| Translation: moved to its right clause, or was missing (CTH 324.3, 325, 341.III.1, 346.5) | 7 |
| Manuscript rows: a footnote number gone from the text | 1,091 clauses |
| Manuscript rows: a siglum that was missing or carried a footnote number (`F95` → `F`) | 157 |
| Manuscript rows new, mostly HPM's remarks ("the text breaks off") | 159 |
| Clauses new: CTH 416 250, 285; 324.4 17; 345.I.3.1 150 | 4 |
| Editions with more footnotes, mostly those of the translation | 66 |

The rest: a few glosses and line numbers of the Laws (CTH 291.1, 291.2). No lone numeral of a text was lost, except three that were footnote numbers (by script). MU 178–179 and GI 1:220–221, whose translations moved, were read again: the Hebrew agrees.
Notes made obsolete were removed or corrected (SH 151, MW 1, "HPM's footnote digit … is not text" in PP, GA, MP, EL).

### 2. The missing clauses
| Clause | Hittite | Hebrew | Note |
|---|---|---|---|
| RC 250 | `t(a)=uš=(š)ta šarā tumēni` | `ואותם אנו מרימים.` | It was not missing: it stood at the end of 249, which now ends `נכנסים אנו, החירש ואני,`. The tablet does not say who "them" is: a note |
| RC 285 | `[(nu natta) pa]imi` | `[איני] הולך.` | as 172 and 232. RC 284 now ends `ואם אינם [אומרים],` (its `[…]` stood for this clause) |
| UL 3.1:150 | `[ ... ]` | `[…]` | as the text's other empty clauses |
| SH 151 | was empty | stands | our line had been made from manuscript A1, and agrees |
| PP 4:61 | `kinun=ay[a ... ]` | `[…]` → `ועתה […]` | as 1:99 |
| MW 1 | was empty | stands | |

RC has 270 of 285 clauses, UL 813: corrected in the project files and `corpus.md`; the introduction of RC lost its sentence on 250. The headings stand.

### 3. The reader

**Not blind.** The Hittite and its parse stood first, but the Hebrew was on the same page. The running Hebrew of all fourteen texts was read as context.

| Text | Read | Stand | Changed |
|---|---|---|---|
| MA1, MA2, MA3 | 5, 4, 2 | 11 | 0 |
| PN, BI, AI1, AI2 | 14, 5, 1, 3 | 23 | 0 |
| PK, AL, TU | 6, 17, 18 | 40 | 1 |
| ZR, AB, UR | 1, 5, 2 | 8 | 0 |
| The older texts (AS, IN, GA, DG, HE, NG, MW) | 14 | 13 | 1 |
| **Together** | **97** | **95** | **2** |

| Line | Before | After | Why |
|---|---|---|---|
| AL 232 | `ביעה ידחף (אותם) אחריו,` | `בְּיָעֶה ידחף (אותם) אחריו,` | "with a shovel": the bare word is not recognized |
| NG 26.1 | `ואת טקס הזוּרְקִי בִּגְדִי הם מקריבים,` | `… בַּגְּדִי הם מקריבים,` | `בִּגְדִי` is letter for letter also "my garment"; now a trap |

#### Introductions, footnotes, findings of projects 6–9
All introductions, headings, footnotes and key findings were held against the lines.

| Place | Before | After | The lines |
|---|---|---|---|
| MA1 | the hand on the bread is only in the first version | only the scene at the head of the rite | it returns in MA2 163, MA3 79 |
| PK | he sets up a jar, a stone or an image **for** her | sets **her** up as one | 141–144 |
| PK, AL | the clauses missing from the count are "lost" | almost wholly broken, not translated (AL: with their numbers) | PK 29–32, 109–112; AL 105, 255–259, 261–262 |
| TU | the gate comes "from § 27" | made in § 28; perhaps another in the broken § 27 | 27.4, 28.3 |
| BI | pegs on both sides of the entrance | two pegs outside the room, one here and one there | 43 |
| AI2 | 78 clauses "and with them" the two lines on the edge | they are among the 78 | 77–78 |
| UR | three days she holds bread, beer, wine | three days she does this, and holds … | 14'–15' |
| ZR | eight Luwian lines | nine | 99–103, 106–109; also `project.md` |
| AI1, footnote on the stone-house | its food is food of the dead | `כנראה` added | 6 says only "of the stone-house" |

The key findings in `parallels-index.md` stand. The introductions of AS, UH and D10 changed only with *penna-*.

### 4. Splits

#### Changed
| Word | After | Lines | Why |
|---|---|---|---|
| *penna-* of animals, as the lead leaned | `נהג` (was `הסיע`) | HL1 457; HLPT 148; HL2 142.1, 163.2, 163.5; AS 20, 34, 43, 77, 90; UH 9, 18; AM 88; D10 5; DG 33.6; TE 13 | heard "drives a car". The Laws' pair *penna-* / *unna-* is now one Hebrew verb; the direction stands in the words beside it, and a note at HL1 457 says so. D10 5 has an addition, `נוהג (בה)`: with the plough |
| {GI}*paddani-* | `סל` (was `הַפַּדַּנִי`) | AM 14, 19, 60, 65, 135, 138, 143, 206 | RC, AL, AB; HPM "Korb" |
| *kurtali-*, MA.SÁ.AB | `סלסלה` (was `סל`) | D12 106, DG 27.6, SG 1:146 | AL, PN |
| *ambašši-* | `אַמְבַּשִּׁי` (was `שְׂרֵפָה?`) | NG 11.10, 14.4, 26.3, 26.12, 26.15; GI 6:46, 6:56; GA 1:38 | PN, AI2; a footnote at its first place in each text |
| *ḫarziyalla-* | `לטאות?` (was `שבלולים?`) | HE 2:16, 4:17 | Maštigga's animal has a swift foot, a back and a tooth (MA1 151–153), which no snail has; it stands beside frogs; HPM itself has "salamandre" in MA1. Still marked, with a footnote |
| GUNNI, *ḫašša-* | `הָאָח`, a footnote at the first place | IN 13.3; TE 21, 248; AZ 46, 69; MU 37, 242 | heard "the brother" |

#### Kept
| Word | Why |
|---|---|
| *penna-* without an object `נסע` | "travel": AH 306, PC 5.2, BG 30.1, TU 39.5 |
| *penna-* `*קיבלה*` TE 251–253, `*העלה*` TU 36.4 | by sense, marked |
| *pattar* `נפה` TE 167 | "of a thousand eyes": a sieve |
| *paḫḫur* / GUNNI `מוקדי־אש` MW 220, `מוקדו` HL1 119 | by sense; not in the lead's list |
| DÍLIM.GAL, *dammeli-*, *ḫarganu-* | the lead's ruling; not surveyed again |
| *parā aršanzi* of tears: UL 2:62, SI 2:12 `החוצה כמו פלגים`, GI 3:22 `הלאה כפלגים` | these became "the same line" when a footnote number fell away; GI's wording is its own, as GI 3:33 |

Traps: `מסיע` and its forms, bare `האח`, and `בִּגְדִי` now stand in the law file's H6, which every Hittite text reads; run over all keys. The selftest has a new line for `מסיע`.

### 5. Verification
| Command | Result |
|---|---|
| `hittite_tools.py verify`, all keys, before | 0 problems, 25 repeated-line differences |
| the same after the re-parse, before the clauses were added | 4 problems: the missing entries of RC and UL, and the two dossier lines |
| `hittite_tools.py verify --strict`, all keys, at the end | **2 problems**, both the dossier's (HE 2:14, 4:16); 26 repeated-line differences, the new one is GI 3:22 above |
| `hittite_tools.py selftest` | 122 lines, 0 failures |
| `tools/verify_all.sh 'hittite\|dossier'` | `hittite` and `dossier` fail with the same 2 problems; `hittite-self` passes |
| `check_bible_quotes.py` on the 133 changed `.md` files outside `sources/` | 0 problems |

**Not checked:** photographs of the tablets, the Chicago dictionary, the HTML and PDF pages. The layout modules of the Laws, the Temple Instructions, the elimination rituals and the myths' projects 1–5 may be obsolete by their checksum.

### 6. For the lead
1. **Mend `tools/hpm2md.py`**, `parse_besrit`. The line `ex = re.search(r'<div\s+class="(?:AOExemplar)?">(.*?)</div>', row, re.S)` should first look for `class="AOExemplar"`, and only without one take the **last** `class=""` cell. Then fetch and parse again the editions of run 5 whose sigla are lost: CTH 411, 429.1, 471, 472, 474.1, 757 (nearly all rows), and single rows of 404.1.III, 406, 424.1, 477. Their raw pages are not on this machine. The note in `sources/HPM/README.md` says so.
2. **The dossier** (`מיתוסים-אוגריתיים/3-…/annotated-HD.rtl.md`): HD 2:14 `nu=ššan3` → `nu=ššan`; 4:16 `UL?4]` → `UL?]`; its `project.md` quotes one of the old strings. The Hebrew of HD 2:16 and 4:17 differs too (the lizards): both are pending rows in the myth renderings §H8, so the tool does not count them. Delete the rows when applied.
3. **Guidelines §6.7:** *penna-* and *unna-* `נהג`; *ambašši-* `אַמְבַּשִּׁי`; *pattar* `סל`; *kurtali-* `סלסלה`; *ḫarziyalla-* `לטאה`; *šarā dā-* now cites RC 250.
4. **`הָאָח` without a footnote** in RC, PB, D1, DG, OS1: vocalized, so not wrong; I added notes only where your plan named the text.
5. Old project files (the word lists of the Laws' project and of Ḫattušili III's) still record `הסיע` as the proposal of their day.
6. The splits' 44 lines have no independent reader after this change.

## Batch C – Chinese: the Songs of the South

Corpus: `שירי-הדרום-של-סין/`, all five texts. `סין-של-תקופת-הברונזה/` was surveyed and not changed. **5 `>` lines changed:** TW 125, 222, 233, 373, DZ 39.

### 1. The readings from memory

Eight web searches of the forty. The main find is **Wang Guowei, 殷卜辭中所見先公先王考 (1917)**, public domain, in full on two sites; the Tianwen passage was read in both. Nothing in the lines rests on memory any longer.

| Line | The reading | Result |
|---|---|---|
| TW 217, 229 | 該, 恆 are Shang ancestors, sons of 季 | **found**: Wang Guowei; the names stay. Hong Xingzu (12th c.) already asks whether 恆 is a man's name |
| 219, 225, 234 | 有扈, 有狄 are Youyi, the neighbours who killed 該 | **found**: Wang Guowei, with the Shanhaijing (ch. 14) and the Bamboo Annals that he quotes. The Hebrew keeps the names as the line writes them |
| 233 | 昏微 is Wei, son of 該 | **found**: Wang Guowei: he followed "his forefathers". `(אביו)` → `(אבותיו)` |
| 230 | 朴牛 "draught oxen" | **found**: Wang Guowei. The line keeps Wang Yi's `הגדולים`; the reading stands in the note |
| 227 | the killing of 該 | **found**: Wang Guowei, who says "seems" |
| 221–222 | a woman is drawn to the dancer | **found only in an unsigned page** (maigoo.com). `(את ליבה)` left the line; the note names all three readings |
| 223–224 | the body is a woman's | **found at second hand**: Wen Yiduo, quoted in an unsigned page (dugushici.com). The line names nobody |
| 232 | "and did not return" | **found only in the unsigned page's version**; Wen Yiduo, at second hand, reads "returned before dawn". The line follows Wang Yi, as before |
| 235–240 | – | the lines already followed Wang Yi. Wang Guowei thinks that they too are about Wei, and declines to explain them |
| 55 | Yu came out of Gun's belly | **found**: Zhao Bingxiang (2022, open to read, ©) reports it from Gu Jiegang and Tong Shuye (1937) and Wen Yiduo, and rejects it himself. The Shanhaijing (ch. 18) and the Chuxueji (ch. 22) were read. The line stays, with its asterisks |
| 125 | 射𥷚 as weapons | **found at second hand**: Jin Kaicheng, quoted in the unsigned page. He reads "handed over", not our "returned to"; the line now says that, with its asterisks |
| 134, 151, and LS 138 | the "or" in the notes | **found**: Jiang Ji's commentary (1727) |

**Returned to Wang Yi or Zhu Xi: none.** At 222 the woman was taken out of the line.
**The weak ones:** Wen Yiduo's and Jin Kaicheng's books were not seen; the two unsigned pages share most of their notes, so they are one witness, not two. If the lead wants only signed sources in a line, TW 125 is the one line that must go back to Wang Yi ("their deeds all led to evil").

**Shared source files touched**
| File | Change |
|---|---|
| `sources/Tianwen--modern-readings/` | new: README; Wang Guowei's two sections, extracts from zh.wikisource, three Wikipedia pages (to be committed); three HTML pages without an open licence (git-ignored) |
| `sources/Kanripo/KR4a0007--Jiang-Ji/` | new: files 002 (Li Sao) and 004 (Tianwen), CC BY-SA |
| `sources/Kanripo/README.md` | one row |
| `sources/.gitignore` | two lines at the end |
| `sources/fetch-recipes.tsv` | three rows at the end |

Refused, and not worked around: zh.wikisource's search (429) and its page of the essay (404), zhihu.com and eternalinkpoems.com (403).

### 2. The reader

**The method, and where it fell short.** The prose came first. Then, for each line, the Chinese with its glosses, Wang Yi and Hong were printed without the Hebrew, and the Hebrew in its context after that. But:
- the before-and-after words of the 48 lines stand in `review-last-reading.md`, which I had been told to read first; the Hebrew of the lines with a footnote was on the screen with the prose; and I had read TW 141–216 and 241–373 in Hebrew to check the headings;
- I wrote no blind translation to disk. This was a check against the source, not an independent translation.

| Text | Read | Stand | Changed |
|---|---|---|---|
| LS | 26 | 26 | 0 |
| JG | 9 | 9 | 0 |
| TW (30, 55, 295, 332; 264, 339) | 6 | 6 | 0 |
| ZH | 2 | 2 | 0 |
| DZ | 7 | 6 | 1 (39) |
| **Together** | **50** | **49** | **1** |

JG 4.2 is one of the 48.

#### Changed lines
| Line | Before | After | Why |
|---|---|---|---|
| DZ 39 | `(הקור) ממלא עד קצה הצפון` | `(הקור) ממלא את קצה הצפון` | 盈北極: "fills the northern limit" (so Zhu Xi); "fills up to" had no object |
| TW 125 | `*כולם חזרו אל החץ ואל הקשת,*` | `*כולם מסרו את החץ ואת הקשת,*` | section 1 |
| TW 222 | `במה משך אליו (את ליבה)?` | `במה משך אליו את הלב?` | the line does not say whose heart; the insertion answered the question |
| TW 233 | `בעקבות (אביו)` | `בעקבות (אבותיו)` | section 1 |
| TW 373 | `שם של נאמן` | `שֵׁם של נאמן` | heard as "there"; found beside the list |

**New trap** in `chu_tools.py`: bare `שם של`, with a line in the selftest; run over all five texts, no other hit.

#### Prose
Read: the introductions, all headings, all footnotes, the key findings, the comments of the 23 rows of parallels, `corpus.md`.

| Place | Before | After |
|---|---|---|
| TW, introduction | modern readings "from memory" | the names follow Wang Guowei (1917); this too is a conjecture |
| TW, heading 113 | "Yu, Qi, Yi and Ao" | "Yu, Qi, Yi the archer, and Gun again": Ao comes only at 169 |
| TW, heading 153 | "Wonders" | "Wonders, and after them Ao and Shaokang" (169–176) |
| TW, heading 269 | "The kings of Zhou, and after them" | "The kings of Zhou, and rulers before and after them": the last king of Shang, Tang and others stand there |
| TW 111, footnote | the ten suns told as a fact | "by a story that the commentators bring" |
| TW 217, footnote | "a modern reading" | Wang Guowei by name, and the brother who recovered the oxen |
| TW 249, footnote | none; heard as a real spring | new: "the Double Spring" is a place, where Tang was imprisoned (Wang Yi) |
| LS 12, footnote; JG, introduction; `corpus.md` | plants that "cannot be identified" | that **we** cannot identify |
| LS 218, footnote | the poet courts "goddesses and princesses" | the speaker; one goddess, and girls of ruling houses |
| TW 45, parallel | the Chinese flood "is not a punishment" | no line here calls it one |
| TW 62, parallel | "a man" fills the springs | someone whom the line does not name (Wang Yi: Yu) |
| ZH 54, parallel | a monster in every place | a danger in every place: in the north there is only ice and snow |
| ZH 62, parallel | "one can still return from there, and that is the whole poem" | the soul is warned not to go down |
| ZH 151, parallel | the feast is "the best thing one can offer a soul" | a part of what draws the soul back |

The introductions of LS and of the two Summons stand, and so do the other headings and footnotes and all the key findings. One footnote (JG 9.17) I changed and then restored: Wang Yi's note at the next line supports it.

### 3. Splits
All as proposed; no line changed.

| Word | Decision | Survey |
|---|---|---|
| 醴 (a river) / 厲 (a man) | keep `לִיי` for both | JG 3.34, 4.9, 4.36 / the bronze W5; they never meet |
| 益 | keep `בּוֹ־יִי` | TW 121, 127; in 127 he stands near 羿 `יִי` (133). W5 has an unrelated `בּוֹ־יִי־פוּ` |
| 魄 | keep `נשמה` | four lines, always beside 魂 `נפש`; not in a line of the Western Zhou corpus |
| 反 | keep by sense | eleven lines: `פנה` as in the Zhouyi (LS 123, 217, JG 7.21, ZH 75, 123, 156), `שב` (LS 108, JG 10.11), `התהפך` (TW 263, 281), a mere "but" (LS 40) |
| 靈, 德 | not touched | the Zhuangzi run decides |

### 4. Verification
| Command | Result |
|---|---|
| `chu_tools.py verify all --strict`, before the first edit | 0 problems |
| the same at the end | 0 problems, exit code 0 |
| `chu_tools.py selftest` | OK, before and after |
| `chu_tools.py build`, `build_parallels_index.py` | built; 23 rows |
| `python3 -I tools/check_bible_quotes.py` on the changed `.md` files outside `sources/` | 0 problems |
| the annotated files against a copy made at the start | 5 `>` lines differ, all listed here |

**Not done or not checked:**
- the notes (**הערות**) were read only at the lines treated here;
- `tools/sources_sync.py snapshot` was not run: it calls git, and it rewrites a shared file;
- the HTML and PDF pages and the print stubs were not looked at;
- the two sites' copies of Wang Guowei were compared by eye, in the Tianwen passage only.

### 5. For the lead
1. **Run `tools/sources_sync.py snapshot`** (three new recipe rows), and add the two new source folders to `sources-registry.md`.
2. **`run-2.md`, "Readings from memory",** is out of date, and so is item 1 of the questions in `review-TW.md` ("rest on modern readings that are recalled"); I left both as records.
3. **Guidelines §5.2, a line for the finalization block:** look for the source of a recalled reading before the line is drafted; finding it corrects it. The three lines whose wording changed here (TW 125, 222, 233) had each said more than the source, or something else.
4. **TW 125** rests on an unsigned page's report of a book (section 1): the lead may prefer Wang Yi.
5. **My own changes** (the five lines, the footnotes of TW 111, 217, 249 and LS 218) have been read by nobody else.

## Batch N – Greek law and the gold tablets

Corpora: `חוק-ומוות-ביוון/` (GT, CY, GO), and `הסיודוס/` where one split reached it. **14 `>` lines changed**: 5 in Gortyn by the reader, 9 in Hesiod and the hymns by the split.

### 1. The reader

**The method, and where it fell short.** For the 116 lines the Greek with the lexicon's parse was printed first, without our Hebrew. A short English understanding of each line was written down, and only then was the Hebrew read, in the running text of the whole tablet, law or column. But I was not blind:
- the last reader's file quotes some thirty of these lines before and after, and I had read it, the renderings and the key findings first, as the brief asks;
- the understanding is one phrase a line, and where several lines share a formula, one for all of them. It is a check, not a second translation.

| Text | On the list | Stand | Changed |
|---|---|---|---|
| GT | 30 | 30 | 0 |
| CY | 31 | 31 | 0 |
| GO | 55 | 51 | 4 (VII.24, VII.52, VIII.20, XI.46) |
| **Together** | **116** | **112** | **4** |

One more line, GO VIII.19, was found by the new trap. The other lines of the three texts were read in passing, beside the Greek but without the parse; nothing else changed there.

#### Changed lines
| Line | Before | After | Why |
|---|---|---|---|
| GO VII.24 | `לאחר תינשא (הבאה), הבא אחרי (בנו) של הגדול` | `תינשא (הבאה) לְאַחֵר, לבא אחרי (בנו) של הגדול` | ἄλλο̄ι, "to another". At the head of the clause it was heard as "after she marries" |
| GO VII.52 | `ותינשא לאחר, מן השבט` | `ותינשא לְאַחֵר, מן השבט` | the same word |
| GO VIII.19 | `תינשא לאחר, למי שתוכל` | `תינשא לְאַחֵר, למי שתוכל` | the same word |
| GO VIII.20 | `ותינשא לאחר מן השבט` | `ותינשא לְאַחֵר מן השבט` | the same word |
| GO XI.46 | `בנוכחות השופט, על מה שהוא טוען נגדה` | `בנוכחות השופט, על מה שהוא (האיש) טוען נגדה` | "he" was heard as the judge, the last man named. The Greek has only the verb, ἐπικαλε̃ι; that it is the husband is our reading, hence the brackets |

**New trap:** bare `לאחר` in `MISHEARD`. Run over all three texts it fired on these four lines of Gortyn and nowhere else.

#### The lexicon's parse
`lexicon.tsv` had one parse for each spelling, so a word with two uses was wrong in one of them. The tool now takes a row `form@UNIT` (43 rows; three asserts in the selftest). Seven words are also corrected for a whole text, and one adverb (`οὕτως`) got its own lemma. The main ones:

| Word | Was | Is |
|---|---|---|
| ἐς with a genitive, nine units of GO | εἰς | ἐκ ("the son *of* the eldest") |
| ἄ, XI.46 | neuter plural | "the woman *who*" |
| ο̃̓ι, ο̃̓ (IV.14, VI.25, VIII.20, IX.18; I.38) | "where" | the relative pronoun |
| πατρωιο̃κοι, VII.18, 24 | dative singular | nominative plural |
| αὐτόν, III.1, 9 | masculine | neuter, "the thing itself" |
| ἆς "as long as"; ὄτι, III.9, 12, XI.26 | "of which"; "that" | ἕως; "whatever" |
| ἄγει; ἔκει | indicative; subjunctive | the other way round (I.2 has both of ἄγω) |
| CY ζοόν; κολοσός; ὅ, 17 | neuter; masculine; "whatever" | masculine; feminine, as its article; "who" |
| GT τοι, B12.1, 3 | "to you" | the particle, as our line has it; the note says so |

None of these changed a Hebrew line: the lines already had the right sense. Still wrong: CY 43 and 63, where one spelling is subject and object in the same unit.

#### Prose
Read: `corpus.md`, the three introductions, the three heads, all 59 headings, all 46 footnotes (the 30 new or rewritten ones among them), the nine key findings with their preamble, the parallels and the working notes.

| Place | Before | After | The lines or the source |
|---|---|---|---|
| Parallels, 28 places | "without contact" | "without evidence of contact" | nobody knows more; two others said "no contact at all", "Gortyn did not know Israel" |
| `corpus.md` | Greeks "of the 5th–4th centuries BCE"; three documents, "not of literature" | the two laws and the oldest long tablets are; the latest is of the 2nd CE; "written for use" | A5; the tablets are verse. "No text here met Israel" had already become "No contact … is known" |
| Index, preamble | the LXX is later than "all three but the last tablets" | later than the two laws and the older tablets | the Cretan tablets are of the 3rd–1st c. BCE |
| Finding 1 | "on the long tablets … 'Who are you? Where are you from?'"; "knows what to ask" | that question is on the short Cretan tablets; the long ones ask what the dead one seeks; "what to say" | B3.3; B2.6, B10.9 |
| Finding 8 | force and adultery are fines, a man beside a woman | the man beside the woman only under force; an adulterer nobody ransoms is in his captors' hands | II.2, II.20, II.33 |
| GT, introduction | verses for the way, or only a name | also those that address Persephone or bless the dead; F8 and F9 are coins | A1–A5, D2 |
| GT, heading B6 | Mylopotamos | Eleutherna (Mylopotamos) | Tzifopoulos; B7 is then rightly "the fifth copy" |
| GT, notes B3.1, D1.1, F8.2 | laid on the mouth; of the 6th century, "the dead one says"; put in the mouth | a guess; perhaps of the 6th, and who says "I" is not written; found beside the skull | Tzifopoulos |
| GT, B1.6, the parallel | "therefore he has a part in heaven" | he says that his race is heavenly | B1.7 |
| GT, head | "`|` is the end of a line on the stone" | cut; the signs it does have are named | there is no `|` in GT |
| CY 26, 47b, the parallels | "the same instruction"; "the very same prohibition" | similar, after an unlawful sacrifice; one concern, and at Cyrene only until the tithe is paid | 26; 47b |
| GO, introduction | "a few lines" are lost in X and XII | most of fourteen, and fifteen | X.1–14, XII.1–15 |
| GO, footnote I.10 | rules "by witnesses" | by witnesses or an oath of denial | XI.26 |
| GO, footnote V.1 | the daughters' share runs from that year | probably | the sentence can be read otherwise |
| GO, note II.4 | "the new citizen" brings the offering | the man who adopts | X.37 |
| GO, note V.28; the parallels I.38, II.20, VI.46, VII.15 | until he "agrees"; nobody takes the slave out; the woman "is not mentioned"; the brother's "duty"; "the same solution", "every society" | until they divide; the law does not say; on her punishment it is silent; one of the brothers; a similar one, and Gortyn gives no reason | the lines |

#### `renderings.md`
The sixteen rows that the last reader listed were already there, put in before this batch. Eight rows were still behind the lines and are mended: the child of Earth and Sky, thirst (the feminine), τέλη / ὄργια, ἀστεροβλῆτα, ἐπιβάλλει, ἰός, ἑκών, τόκα δή. Added: `לְאַחֵר`, ἔφηβος, ἀφικετεύω, δαμάσασθαι, διακρίνεσθαι, ἀτᾶσθαι, ἀποβαλε̃ν / ἀποθέμεν.

### 2. Splits

**Applied: ἁγνός / καθαρός / εὐαγής**

| Word | Here | Hesiod and the hymns before | Now |
|---|---|---|---|
| ἁγνός | `זך` | `טהור` (seven lines), `בטהרה` (two) | `זַךְ`, `בְּזוֹךְ` everywhere |
| καθαρός | `טהור` | `בנקיות` (WD 337, AP 121) | `טהור`, `בטהרה` everywhere |
| εὐαγής | `נקי` | `בטהרה` (DM 274, 369) | both kept |

- The nine lines: WD 122, 337, 465; SH 203; DM 203, 337, 439; AP 121; HR 187. With them the פירוק, four notes, WD's parallel at 337, `project.md`, the renderings row and the index.
- **Why Hesiod moved and not the tablets:** καθαρός is the Septuagint's word for `טָהוֹר`, and in Hesiod's corpus a Septuagint equation binds; there the word had been given to ἁγνός, and WD 337 had to explain in a note why its parallel with Gen 7:2 did not show. In Prov 20:9 the Septuagint has the two words in this very order beside `זִכִּיתִי לִבִּי` and `טָהַרְתִּי מֵחַטָּאתִי` (משלי כ:ט). And "holy Persephone" is one phrase in DM 337 and on tablet A2.6, where `הטהורה` is taken: the speaker is "pure from the pure" five lines earlier.
- **Against it:** the Septuagint also has ἁγνός for `טהור` (Prov 15:26), and "the clear Olympus" (SH 203) is a shade weaker than "the pure".
- **εὐαγέως stays `בטהרה`:** `מקריבים בנקיות` is heard as hygiene. It now shares its Hebrew with καθαρῶς, but not in one text.

**Kept, as proposed**
| Word | Hebrew | Reason |
|---|---|---|
| λύω | `שחרר` (D2) / `התיר` (Hesiod) | `התיר אותך` is heard "permitted you" |
| νηός, ἱερόν | `מקדש` | the same place |
| εὐδαίμων | `של אושר` / `בר־מזל` | here it describes an honour, there a man |
| δοῦλος, δούλη; ζαμία | `עבד`, `אמה`; `קנס` | the law corpus's words |
| ἀπόμνυμι | `נשבע שבועת הכחשה` | new; it meets nothing |

For these I looked at our lines and at Hesiod's tables, not at every corpus again.

### 3. Verification
| Command | Result |
|---|---|
| `greek_law_tools.py verify --strict`, before the first edit | 0 problems; one pair with the same Greek and different Hebrew, on purpose (B1.6 / B2.8) |
| the same at the end | the same, exit code 0 |
| `greek_law_tools.py selftest` | ok (three new asserts) |
| `greek_law_tools.py build` | built; 43 index rows, none without a tag or a verse |
| `hesiod_tools.py verify --strict`, all eight texts, after the split | 0 problems, 2 repeated-line differences (both known), exit code 0 |
| `hesiod_tools.py selftest`; `build_parallels_index.py` | 40 lines, 0 failures; 626 rows |
| `python3 -I tools/check_bible_quotes.py` on all `.md` of `חוק-ומוות-ביוון/`, on the changed `.md` of `הסיודוס/`, and on this report | 0 problems |
| every annotated file against a copy | 14 `>` lines differ, all listed here |

**Not checked:** the HTML and PDF pages; Willetts 1967 (not in the folder, and nothing is said here of what he reads); the lexicon's forms in lines that I read only in passing.
**Not done as asked:** `hesiod_tools.py verify` was not run before my first edit there, only after.

### 4. For the lead
1. **`run-4.md`, "Key findings"**, should follow the index before the final report copies it: the visitor sent against a house gets his two figures only if the sender is dead and his name unknown (CY 111–113); the fines, as in finding 8 above; and "Which spring to pass by, whom to answer" is of the long tablets only.
2. **Guidelines §6.7:** the Hesiod row and the row of this corpus: ἁγνός `זַךְ`, καθαρός `טָהוֹר`; the trap `לְאַחֵר` / `לאחר`. Other corpora may have the bare `לאחר` "to another"; I did not look.
3. **Guidelines §5.2, perhaps:** a lexicon with one parse for each spelling is wrong wherever a dialect writes two words alike; give it a row for one unit.
4. **The layouts of WD and SH** (and any of the hymns) are obsolete again by their checksum.
5. The fourteen changed lines were read by nobody after me.

## Batch L – Luwian, and the lines of the batches before it

Corpora: `כתבי-כרכמיש-ושכנותיה/`, Zarpiya (ZR) in `טקסים-חתיים/` project 9, and the lines that batches H, G, N and C changed. **4 `>` lines changed:** ZR 100, 108 (meaning); YB 16, GO VII.24 (vocalization only). 18 passages of prose and notes changed, beside those of ZR.

### 1. The reader

**The method, and where it fell short.**
- The prose came first, as asked, so I had read the Hebrew of all 26 Luwian texts before the Luwian of the lines. For the lines, the Luwian with eDiAna's gloss and parse was then printed without the Hebrew, and compared with the running text. This was **not** a blind reading, and no translation was written down.
- For the lines of section 4 the source, its analysis and the Hebrew stood on one page.

#### The Luwian lines
| What | Read | Stand | Changed |
|---|---|---|---|
| The last reader's 65; KT 39, YB 8, 9, LF 28 | 69 | 68 | 1 (YB 16) |
| The coordinator's list, beside those above | 22 | 22 | 0 |
| Beyond the list: the curses, and the lines that the introductions and findings rest on | 155 | 155 | 0 |
| **Together** | **246** | **245** | **1** |

The coordinator's list names 27 labels (the report counts 28); five of them (KA 10, KB 40, KC 9, 10, ZA 9) are also the last reader's. The 155 were held against the parse alone (glosses and cases). In the curses every negation, wish and actor agrees with eDiAna, except one place that departs from it on purpose: KC 32, "may he not see the face of Tarhunt (and) Kubaba", where eDiAna makes the two gods the subject. The note there gives both readings; the verb is singular and nothing on the stone says "his" face, so the line stands.

#### Changed lines, all corpora
| Line | Before | After | Why |
|---|---|---|---|
| YB 16 | `אותם שילחתי אֶל קרב החברים,` | `אותם שילחתי אֶל קֶרֶב החברים,` | "in among the companions"; heard as "to the battle of the friends" |
| ZR 100 | `(אֵלֵי) הלולחי, אשר קושרים *גלימות* –` | `אשר קושרים *גלימות* של אנשי הלולחי –` | section 3 |
| ZR 108 | `*הַאֲכִילוּ* אתם (את עצמכם)!"` | `הַאֲכִילוּ *את עצמכם*!"` | section 3 |
| GO VII.24 | `תינשא (הבאה) לְאַחֵר, לבא אחרי (בנו) של הגדול` | `… לַבָּא אחרי (בנו) של הגדול` | το̄͂ι ἐπί, "to the next after"; the bare word is heard as "to come" |

**New traps:** bare `קרב` (`renderings.md` 7.3, two selftest lines), bare `לבא` (`greek_law_tools.py`). Each was run over its whole corpus: no other hit.

### 2. Prose, footnotes, sources (Luwian)

Read: the 31 introductions, all headings, all 84 footnotes (the 67 new ones among them), all line notes, the key findings with their table, `corpus.md`. The findings stand.

| Place | Before | After | Why |
|---|---|---|---|
| Project 4, introduction | four inscriptions "from Tell Ahmar and its surroundings" | "of men of Masuwari, which is Tell Ahmar" | eDiAna gives no find-spot for Borowski 3 and Aleppo 2; the lines tie the speakers to Masuwari |
| KT, introduction | in "a gate" | in "the gates" of a fortress | two copies; Wikipedia, "Karatepe bilingual" |
| YB, introduction | he spread protection over the children | "probably" | YB 17: eDiAna "protection(?), radiance(?)" |
| YC, heading 7–14 | "The children, one by one" | "Eight figures, one by one" | the stone gives names; its own note says it does not call them brothers, and the eighth is "mature" |
| `corpus.md` | seven letters | six | six texts; f+g is one |
| UH 18, note | the old noun of `הסיע` | `נהיגתו` | *penna-* is now `נהג` (batch H) |

#### Notes that rested on the literature
Six web searches of the 25. The Wikipedia passages were read in the articles' source text, not in a summary.

| Note | Result |
|---|---|
| *tarrawanni-* as a title of rulers (KA 1) | **the claim was out of date and is cut.** eDiAna's own dictionary (lemma 1998): "just, loyal"; the reading "ruler" (Hawkins 2000, Giusfredi 2010) is "now moot", after Melchert 2019. The note now says so. `renderings.md` §4 too |
| Mopsus (KT 20) | **found:** eDiAna's gloss, and Wikipedia, "Mopsus". The note names both |
| "grandson of Muksa" (CN 1) | "can also be a remoter descendant" → "probably a descendant"; Wikipedia, "Hiyawa": the later kings claimed descent from Muksas |
| "Adanawa" (KT 2) | **found:** Wikipedia, "Karatepe bilingual", has Adanawa in this text. "The older reading of the same signs" is cut: no open source read says so |
| Que and `מִקְוֵה` (KT 2, the parallel) | **found:** Wikipedia, "Hiyawa": the land stands in the Hebrew Bible as קוה, a trading partner of Solomon. Still "perhaps" and [equivalent] |
| The god of grain (KT 49, KC 7, KA 9) | **found, and hedged:** Wikipedia, "Luwian religion": Kumarma a grain *goddess*, Tipariya the wine god; "Kumarbi": Kumarma is presumed a late form of Kumarbi, whose link with grain has little direct evidence. Our notes had "god" of grain |
| Runtiya (KT 39) | "god of the gazelle" → "of the deer": the sign is CERVUS; Wikipedia, "Runtiya". The note at YA 1 already had it |
| Nikarawa (YA 31) | "a god or goddess" → a goddess; Wikipedia, "Nikarawa" |

Pages: en.wikipedia.org/wiki/ `Hiyawa` (also `Quwê`), `Karatepe_bilingual`, `Luwian_religion`, `Kumarbi`, `Mopsus`, `Runtiya`, `Nikarawa`; ediana-remake.gwi.uni-muenchen.de `/api/v1/lemmas/1998`.
**Refused, and not worked around:** Melchert 2019 on the UCLA site (a bot check). I know it only through eDiAna. An Oxford repository PDF on the word was not readable by the tool and was left.

### 3. Zarpiya

**The six glosses are confirmed**, and by a better witness than the dictionary: eDiAna's *Cuneiform* Luwian corpus has the tablets themselves, analysed word by word (documents 1007 = KUB 9.31, 1008 = HT 1, 1009 = KUB 35.9). All nine lines were held against it.

| Word | Our gloss | eDiAna |
|---|---|---|
| *annarummi-* (99) | strong, virile | the same (lemma 2759), here a group of gods |
| *ḫuppar-* (100) | cloak | dictionary "cloak" (640, with the dispute); corpus "sash / belt". The asterisk stays |
| *ta-* (101) | "step, stand" | **corrected:** "stand, arrive". `תפסעו` stands by the Hittite line 63, and the note says so. In this corpus *ta-* is `עמד` |
| *ad-* (102, 103) | eat | the same |
| *adari-* (108) | feed | the same (1022), "justified general agreement": the asterisk is gone |
| *ša-* (109) | release | the same |

**Two lines were wrong in who does what:**
- **100:** *Lūlaḫinzaš* is an accusative that describes the cloaks, not the subject (eDiAna, lemma 3879, against Starke and the Chicago dictionary). So the line says what its Hittite twin, 39, says. HPM still has "Lūlaḫi-Gottheiten"; the note gives both.
- **108:** *uzaš* is "you" as the object in eDiAna's corpus, so "yourselves" is on the tablet and was not our addition. Its dictionary has "nom. (?)" for the form and accusative as possible here: hence the asterisk on `את עצמכם`.

Of the shared lemmas, *za-*, *nis*, *attuwalahid-*, *parn-*, *la(la)-*, *tadi(ya)-*, *hishiya-*, *sa-*, *ad-* agree in sense with this corpus. Still dark in eDiAna too: *zaganin dūinin*, *ḫūinaimman*; and *ḫūpalziyatiyaza* is "?" in its corpus, "skull-shaped" only in its dictionary (starred already).

### 4. The lines of the earlier batches

| Batch | Read | Stand | Changed |
|---|---|---|---|
| H: the 44 split lines; RC 249, 250, 284, 285, PP 4:61; AL 232, NG 26.1 | 51 | 51 | 0 |
| G: all 43 (30 beside its list, 7 splits, 6 of the list) | 43 | 43 | 0 |
| N | 14 | 13 | 1 (GO VII.24, spelling) |
| C | 5 | 5 | 0 |
| **Together** | **113** | **112** | **1** |

RC 249–250 and 284–285 divide where the Hittite does. TW 125 was read against the note that quotes its source, not against the source itself.

### 5. Verification
| Command | Result |
|---|---|
| `tools/verify_all.sh 'luwian\|hittite\|greek\|hesiod\|chuci\|dossier'`, before the first edit | all 11 rows pass |
| the same at the end | all 11 pass: `luwian` 0 problems, 0 repeated-line differences; `hittite` 0 and 26; `hesiod` 0 and 2 (both as before); `greek-law`, `chuci`, `dossier` 0; the five selftests pass (`luwian` 14 lines, two of them new) |
| `luwian_tools.py build`, `greek_law_tools.py build`, `hittite_tools.py build UH ZR`, the parallels builders of the Luwian and Hittite corpora | built; 49 and 335 rows |
| `python3 -I tools/check_bible_quotes.py` on the 34 changed `.md` files and this report | 0 problems |
| every annotated file against a copy made at the start | 4 `>` lines differ, all listed here |

**Not checked or not done:**
- the HTML and PDF pages, the print stubs, the layouts' checksums;
- the פירוק of the Luwian texts was read only at the lines above;
- Greek, Hittite and Chinese lines were held against the analysis in the annotated files, which could itself be wrong;
- `CLAUDE.md` asks for the session operator's hook. I did not run it: it calls git, which my brief forbids;
- my own changes (the four lines, the notes, the prose) have been read by nobody else.

### 6. For the lead
1. **`run-1.md`**: "Decisions" (*tarrawanni-* "may be a title of rulers") and "Notes that rest on the literature" are out of date. `run-5.md`, "The Luwian of Zarpiya": the six are confirmed, and there are nine lines, not eight.
2. **Guidelines §6.7**, Luwian: *tarrawanni-* `ישר`, an adjective and not a title; the trap `קֶרֶב` / `קרב`. Greek law: `לַבָּא` / `לבא`. Other corpora may have the bare words; I did not look.
3. **Guidelines §5.2, perhaps:** before a gloss is marked "from memory", ask whether the dictionary's site has the text itself. eDiAna's cuneiform corpus (259 documents) has more Kizzuwatna rituals with Luwian passages.
4. **Sources:** if the three documents should be kept, they need recipe rows beside the others of `sources/eDiAna/`: `…/api/v1/corpora/cuneiform/documents/1007`, `1008`, `1009`. I touched nothing under `sources/`.
5. **AM's eight lines `על הסל`** (*paddanī* with *-šan*): faithful and as AL 170, though HPM has "in den Korb" and "on the basket" is a little odd in Hebrew. Left.

## Batch C2 – Chinese: the Zhuangzi

Corpora: `חכמי-סין-העתיקה/` (ZZ1–ZZ7); by the split of 功 also `סין-של-תקופת-הברונזה/`; in `שירי-הדרום-של-סין/` only a line in `renderings.md`. **12 `>` lines changed:** 8 of the reader's list, 1 beside it, 3 by the split. One has a new sense (ZZ4 278).

### 1. The reader

**The method, and where it fell short.** For each line the Chinese in its context and the commentaries were printed first; a reading of every line was written to disk (`blind.tsv` in the scratch folder, 70 lines); only then the Hebrew was opened, and `review-last-reading.md` after the verdicts. But:
- The run's report and `renderings.md`, read before, quote some of the Hebrew (the four 功 lines, ZZ2 131, and others). For those the reading was not blind.
- Guo Xiang (with Lu Deming) and Cheng were read at every line; Lin Xiyi at ZZ1, the first lines of ZZ5 and a few others only.
- ZZ4 278 I first let pass, though my own written reading was the right one. I found it when I checked the quotation in the note beside it. So one fault in eight nearly got through a reader who had the reading on disk.

| Chapter | Read | Stand | Changed |
|---|---|---|---|
| ZZ1 | 20 | 18 | 2 (69, 166) |
| ZZ2 | 13 | 12 | 1 (121) |
| ZZ3 | 3 | 3 | 0 |
| ZZ4 | 12 | 11 | 1 (278) |
| ZZ5 | 8 | 5 | 3 (54, 131, 239) |
| ZZ6 | 3 | 3 | 0 |
| ZZ7 | 11 | 10 | 1 (53) |
| **Together** | **70** | **62** | **8** |

(The last reader's 52, the coordinator's 4 after him that are not among them, and the 14 after the reviewers.)

**The three that came first:** ZZ5 56 stands (two noun phrases; "the sign … is" is one possible reading, and Eno's too). ZZ5 62 stands, and has a note now: he uses ears and eyes as others do and does not need them (Guo, Cheng). ZZ5 239 changed.

#### Lines that changed
| Line | Before | After | Why |
|---|---|---|---|
| **ZZ4 278** 實喪易以危 | `את הממש האובד קל לסכן.` | `וכשהממש אובד, קל לבוא לידי סכנה.` | **sense.** The lost real is not what is endangered: where it is lost, danger comes easily (Guo, Cheng, Lin; Eno "easily turn to danger"). A note added |
| ZZ1 69 湯之問棘也是已 | `זו הייתה גם שאלתו` | `זו הייתה שאלתו` | "also" is not in the Chinese |
| ZZ1 166 不疵癘 | `ולא יינגעו` | `ולא יהיו נגועים` | heard as "will not be touched" |
| ZZ2 121 未成乎心 | `לפני שמשהו נגמר בלב` | `לפני שמשהו נעשה גמור בלב` | heard as "came to an end"; `גמור` keeps the word of 117, `לבנו הגמור` |
| ZZ5 54 幸能正生 | `ובמזלו` | `ולמזלו` | "luckily"; `במזלו` is also "in his zodiac sign" |
| ZZ5 131 猶若是 | `שהמורה עוד כזה` | `שהמורה עדיין כזה` | 猶 "still"; heard as "one more of that kind" |
| ZZ5 239 至通 | `שהגיע אל ההבנה` | `שהגיע אל ההבנה הגמורה` | 至 "utmost" was lost, and "the understanding" waited for a "that …" |
| ZZ7 53 順物自然 | `הסכם לדברים` | `הַסְכֵּם לדברים` | heard as "an agreement on the things" |
| ZZ4 476 (beside the list) 不受功 | `אינו מקבל תפקיד` | `אינו מקבל מטלה` | 功 is the share of forced labour (Cheng 功程); heard as "is not given a post" |

**The new trap** in `masters_tools.py` (`הסכם`, `במזלו`, `עוד כזה`, `יינגעו`, `נגמר בלב`) fires on the old form of the five lines it is meant for; run over all seven chapters, and once over the two older Chinese corpora: no other line. Three asserts in `selftest`.

### 2. The prose
Read: the general introduction, the seven chapter introductions, all headings, all footnotes, the key findings, `corpus.md`, `project.md`. **No modern notion of "Taoism" was found in the prose** (a search by words, and the reading).

**Footnotes.** The last reader's list has 15 new ones; 14 are there (ZZ1 119, on `מפעל`, went out with the word). With the 5 changed, 19 were held against their commentaries: 15 stand, 4 changed. One older note changed too:

| Place | Before | After | Why |
|---|---|---|---|
| ZZ1 131 (new) | a living man sat in the place of the dead "in the rite of the ancestors" | a boy sat in his place, silent and still (Giles 1889); Cheng reads the word here as "master" | reviewer 1 had taken this fact out as unsourced, and it had come back without a source |
| ZZ2 297 (new) | the "new" autumn hairs are "the thinnest" | the hair becomes soft and thin in autumn, and so stands for the small | Lu Deming says no more |
| ZZ6 181 (new) | the Dipper is the Great Bear | the Northern Dipper (Li Yi, Cheng), of the stars of the Great Bear | a part, not the whole |
| ZZ4 1 (changed) | Yan Hui, his "beloved" pupil | his pupil | no commentary here says "beloved" |
| ZZ2 266 (older) | whether hardness and whiteness are one thing or two | Sima Biao: the hard stone and the white horse | the older wording had no source on disk |

Notes added: ZZ4 278, ZZ5 62, ZZ6 88 (觚: "angle", or "alone"). The other older footnotes were compared with Guo and Cheng quickly, not one by one; I saw nothing else that they contradict.

**Introductions, findings**
| Place | Before | After |
|---|---|---|
| General introduction | a bird "for whom whole skies are too narrow" | "whose wings are like clouds" (ZZ1 10) |
| the same | a speaker "is not always right in the book's eyes, and the book does not say when" | not all that a figure says is the book's opinion |
| the same | "the one the book looks at" | the man whom it sets up as an example |
| ZZ1 | gourd and tree "have no use" | Master Hui finds no use in them (Zhuangzi disputes it) |
| ZZ2 | the arguments "sometimes laugh at themselves" | doubt themselves too (ZZ2 278–280) |
| Finding on chapter 5 | "Punished men are the teachers"; ZZ5 5–150 | the *first* teachers are men whose foot was cut off; the man without toes is ZZ5 118–150 |
| Finding on the cook | "Skill is a way of knowing"; "he is afraid" | he loves the Way, "beyond skill" (ZZ3 25–26: he says so); at every knot he starts, takes care, slows down |
| Eccl 7:16–17, finding and ZZ3 11 | "neither too much good nor too much evil" | that is Ecclesiastes; here: good without coming near fame, evil without coming near punishment. In both, the years given to a man |
| `corpus.md` | one Hebrew word for each key word | "as far as the lines allow" (情 is split) |
| `project.md` | cruxes carry `?` | only `*…*` or a note |

The introductions to ZZ3–ZZ7 and all headings stand.

### 3. Splits
**功: `הישג` in the Zhouyi and the bronzes, `מפעל` kept in the Tianwen.** This follows the lead for one corpus and argues for the other.

| Line | Before | After |
|---|---|---|
| Zhouyi 17.1c 出門交有功 | `יש מפעל הדדי` | `יש הישג הדדי` |
| BG 27 廣成厥功 | `והשלים לרוחב את מפעלו` | `והשלים לרוחב את הישגו` |
| GZ 4 壯武于戎功 | `ולוחם במפעל החמושים` | `ולוחם, בהישגי החמושים` |

- The first and the third were heard as a joint plant and an arms factory. In GZ 4 the comma is needed: without it he fights *against* the achievements.
- **TW 15, 51, 58, 113 stay.** There 功 is a work undertaken: the building of the sky, the taming of the flood. Gun failed and was punished (51–52), and Yu completes his father's 功 (58): `הישגו של אביו` would say that the father had succeeded. `השלים את מפעלו של אביו` is heard rightly. The reason stands in the Chuci's `renderings.md` §8.

**Kept, as proposed:** 氣 `נשימה` / `אוויר`; 靈 the root פלא (in the Zhuangzi ZZ1 60, 5.220; elsewhere a duke's name); 遊 the root שוט; 道 `הדרך`; 德, 天. A script over the seven chapters: every 氣, 遊 and 道 has its root, and `יושר` never stands without 義, so never for 正.

### 4. Verification
| Command | Result |
|---|---|
| `masters_tools.py verify all --strict`, `selftest`, before the first edit | 0 problems; OK |
| `tools/verify_all.sh 'masters\|zhou\|chuci'`, before | all six pass |
| `masters_tools.py build`, `build_parallels_index.py`, `zhou_tools.py build`, before | no byte changed, so the later differences are all mine |
| the same builds after the edits | 2,467 lines, 9 rows; 1,343 and 473 lines |
| `tools/verify_all.sh 'masters\|zhou\|chuci'`, at the end | all six pass, 0 problems |
| `python3 -I tools/check_bible_quotes.py` on the changed `.md` files | 0 problems |
| every annotated file against a copy | 12 `>` lines differ, all listed here |

**Not checked:** the HTML and PDF pages, the print stubs. `sources/Eno-2019--…/eno.txt` is git-ignored and not on this machine; I downloaded the PDF from its recorded address into my scratch folder only, looked up the lines in doubt, and did not hold every note that cites Eno against it (not ZZ4 45 and the note on 迷陽 near the end of ZZ4).

### 5. For the lead
1. **`run-3.md`, "Key findings"** (not mine to edit): "the teachers of a whole chapter" and "neither too good nor too bad" should follow the index.
2. **Guidelines §6.7:** the Masters' row says 功 `הישג` "(the Zhouyi: `מפעל`)": now `הישג` in the Zhouyi and the bronzes, `מפעל` in the Tianwen. New traps: `הסכם` (imperative), `במזלו`, `עוד כזה`, `יינגעו`, `נגמר ב…`.
3. **Nobody independent has read** my 12 lines, the three new notes and the changed prose.
4. **For §5.2, perhaps:** a last reader who adds footnotes can bring back what a reviewer had taken out as unsourced (ZZ1 131): give him the reviewers' lists of what went out.

## Batch E – Old Norse: the Edda

The run had its own closing reader, independent of its translators: 105 lines that the last readers and the coordinator had changed, all footnotes, introductions and key findings (`האדה-השירית/review-closing.md`): no line changed, 24 footnotes and 19 sentences of the introductions cut or corrected. So this batch is only the splits, decided by the lead from the report's table, without a new survey.

### Splits: all kept, as proposed
| Word | In the Edda | Elsewhere | Why |
|---|---|---|---|
| *ǫrn*, *ari* | `עיט` | `נשר` (Akk. *erû*, Ug. *nšr*) | `נשר` stays with its cognate |
| *ormr* / *naðr* / *dreki* | `נחש` / `צפע` / `דרקון` | Gk. ὄφις, δράκων | the same words |
| *ørlǫg*, *rǫk* | `גורל` | Gk. μοῖρα `חלק`; Sum. *nam tar* `גורל` | by sense |
| *harpa* | `נבל` | Eg. bn.t `נֵבֶל`; Gk. λύρα `לִירָה` | by sense |
| *ǫl* / *bjórr* / *mjǫðr* | `שיכר` / `בירה` / `תְּמָד` | Sum. *kaš* `שיכר` | three drinks, three words |
| *spá* | `חיזיון` | Gk. μαντεία `ניבוי` | `נבואה` never |
| *seiðr* | `סֵיידְר` | Akk. *kišpū* `כשפים` | `כשף` is the Akkadian cognate's |

### For the lead
The closing reader's own changes to prose were read only by the run's coordinator, and only the key findings in full.
