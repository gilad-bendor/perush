# Round 15 harmonization, batch H – the Hittite texts (2026-12-26)

Corpora: `טקסים-חתיים/`, and the Hittite parts of `חוקים-ובריתות/`, `מיתוסים-חתיים-וחוריים/`, `תפילות-חתיות/`, `כתבי-המלכים-החתיים/`; `sources/HPM/`.
52 `>` lines changed or added: 6 by the new base, 2 by the reader, 44 by the splits.

## Read this first
- **The parse I was given had a fault, and I did not use it as it was.** In rows without a clause number `hpm2md.py` took the empty number cell for the siglum: 2,765 manuscript rows that had a siglum would have lost it (`?`). I parsed the same raw pages again with a corrected copy and replaced from that. `tools/hpm2md.py` is outside my permitted files and is **not** mended (§6.1).
- **`verify` of HE, and with it `dossier`, fails with 2 problems, by design:** the fifth-day dossier still has two glued footnote numbers that our text no longer has. I may not edit it (§6.2).
- **CTH 324.4 is not one of our texts** (only 324.1 is, as TE), so its § 4' 17 needed no translation. The clause is now in the source.

## 1. The re-parse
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

## 2. The missing clauses
| Clause | Hittite | Hebrew | Note |
|---|---|---|---|
| RC 250 | `t(a)=uš=(š)ta šarā tumēni` | `ואותם אנו מרימים.` | It was not missing: it stood at the end of 249, which now ends `נכנסים אנו, החירש ואני,`. The tablet does not say who "them" is: a note |
| RC 285 | `[(nu natta) pa]imi` | `[איני] הולך.` | as 172 and 232. RC 284 now ends `ואם אינם [אומרים],` (its `[…]` stood for this clause) |
| UL 3.1:150 | `[ ... ]` | `[…]` | as the text's other empty clauses |
| SH 151 | was empty | stands | our line had been made from manuscript A1, and agrees |
| PP 4:61 | `kinun=ay[a ... ]` | `[…]` → `ועתה […]` | as 1:99 |
| MW 1 | was empty | stands | |

RC has 270 of 285 clauses, UL 813: corrected in the project files and `corpus.md`; the introduction of RC lost its sentence on 250. The headings stand.

## 3. The reader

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

### Introductions, footnotes, findings of projects 6–9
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

## 4. Splits

### Changed
| Word | After | Lines | Why |
|---|---|---|---|
| *penna-* of animals, as the lead leaned | `נהג` (was `הסיע`) | HL1 457; HLPT 148; HL2 142.1, 163.2, 163.5; AS 20, 34, 43, 77, 90; UH 9, 18; AM 88; D10 5; DG 33.6; TE 13 | heard "drives a car". The Laws' pair *penna-* / *unna-* is now one Hebrew verb; the direction stands in the words beside it, and a note at HL1 457 says so. D10 5 has an addition, `נוהג (בה)`: with the plough |
| {GI}*paddani-* | `סל` (was `הַפַּדַּנִי`) | AM 14, 19, 60, 65, 135, 138, 143, 206 | RC, AL, AB; HPM "Korb" |
| *kurtali-*, MA.SÁ.AB | `סלסלה` (was `סל`) | D12 106, DG 27.6, SG 1:146 | AL, PN |
| *ambašši-* | `אַמְבַּשִּׁי` (was `שְׂרֵפָה?`) | NG 11.10, 14.4, 26.3, 26.12, 26.15; GI 6:46, 6:56; GA 1:38 | PN, AI2; a footnote at its first place in each text |
| *ḫarziyalla-* | `לטאות?` (was `שבלולים?`) | HE 2:16, 4:17 | Maštigga's animal has a swift foot, a back and a tooth (MA1 151–153), which no snail has; it stands beside frogs; HPM itself has "salamandre" in MA1. Still marked, with a footnote |
| GUNNI, *ḫašša-* | `הָאָח`, a footnote at the first place | IN 13.3; TE 21, 248; AZ 46, 69; MU 37, 242 | heard "the brother" |

### Kept
| Word | Why |
|---|---|
| *penna-* without an object `נסע` | "travel": AH 306, PC 5.2, BG 30.1, TU 39.5 |
| *penna-* `*קיבלה*` TE 251–253, `*העלה*` TU 36.4 | by sense, marked |
| *pattar* `נפה` TE 167 | "of a thousand eyes": a sieve |
| *paḫḫur* / GUNNI `מוקדי־אש` MW 220, `מוקדו` HL1 119 | by sense; not in the lead's list |
| DÍLIM.GAL, *dammeli-*, *ḫarganu-* | the lead's ruling; not surveyed again |
| *parā aršanzi* of tears: UL 2:62, SI 2:12 `החוצה כמו פלגים`, GI 3:22 `הלאה כפלגים` | these became "the same line" when a footnote number fell away; GI's wording is its own, as GI 3:33 |

Traps: `מסיע` and its forms, bare `האח`, and `בִּגְדִי` now stand in the law file's H6, which every Hittite text reads; run over all keys. The selftest has a new line for `מסיע`.

## 5. Verification
| Command | Result |
|---|---|
| `hittite_tools.py verify`, all keys, before | 0 problems, 25 repeated-line differences |
| the same after the re-parse, before the clauses were added | 4 problems: the missing entries of RC and UL, and the two dossier lines |
| `hittite_tools.py verify --strict`, all keys, at the end | **2 problems**, both the dossier's (HE 2:14, 4:16); 26 repeated-line differences, the new one is GI 3:22 above |
| `hittite_tools.py selftest` | 122 lines, 0 failures |
| `tools/verify_all.sh 'hittite\|dossier'` | `hittite` and `dossier` fail with the same 2 problems; `hittite-self` passes |
| `check_bible_quotes.py` on the 133 changed `.md` files outside `sources/` | 0 problems |

**Not checked:** photographs of the tablets, the Chicago dictionary, the HTML and PDF pages. The layout modules of the Laws, the Temple Instructions, the elimination rituals and the myths' projects 1–5 may be obsolete by their checksum.

## 6. For the lead
1. **Mend `tools/hpm2md.py`**, `parse_besrit`. The line `ex = re.search(r'<div\s+class="(?:AOExemplar)?">(.*?)</div>', row, re.S)` should first look for `class="AOExemplar"`, and only without one take the **last** `class=""` cell. Then fetch and parse again the editions of run 5 whose sigla are lost: CTH 411, 429.1, 471, 472, 474.1, 757 (nearly all rows), and single rows of 404.1.III, 406, 424.1, 477. Their raw pages are not on this machine. The note in `sources/HPM/README.md` says so.
2. **The dossier** (`מיתוסים-אוגריתיים/3-…/annotated-HD.rtl.md`): HD 2:14 `nu=ššan3` → `nu=ššan`; 4:16 `UL?4]` → `UL?]`; its `project.md` quotes one of the old strings. The Hebrew of HD 2:16 and 4:17 differs too (the lizards): both are pending rows in the myth renderings §H8, so the tool does not count them. Delete the rows when applied.
3. **Guidelines §6.7:** *penna-* and *unna-* `נהג`; *ambašši-* `אַמְבַּשִּׁי`; *pattar* `סל`; *kurtali-* `סלסלה`; *ḫarziyalla-* `לטאה`; *šarā dā-* now cites RC 250.
4. **`הָאָח` without a footnote** in RC, PB, D1, DG, OS1: vocalized, so not wrong; I added notes only where your plan named the text.
5. Old project files (the word lists of the Laws' project and of Ḫattušili III's) still record `הסיע` as the proposal of their day.
6. The splits' 44 lines have no independent reader after this change.
