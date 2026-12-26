# Round 15 harmonization, batch G – Greek (2026-12-26)

Corpus: `הסיודוס/`, all eight texts. **43 `>` lines changed**: 7 by the splits, 6 of the lines on the reader's list, 30 found by new traps or beside the list. 32 of the 43 are changed in vocalization only.

## 1. The reader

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

### Lines of the list that changed
| Line | Before | After | Why |
|---|---|---|---|
| AF 30 | `ונטלה את הדשן (שבקרבנות)` | `ונטלה את השומן (שבקרבנות)` | πῖαρ is the fat, Hestia's share. "Took the `דשן`" is heard as taking the ashes off the altar (Lev 6:3), a false echo with the opposite sense |
| DM 282 | `ולא כלל את יַלְדָּהּ` | `וכלל לא את יַלְדָּהּ` | heard as "and did not include her child" |
| AP 486 | `כפי שאומר` | `כפי שאוֹמַר` | "as I shall say"; heard as "as he says" |
| TH 153 | `בְּמַרְאֶה הגדול` | `בַּמַּרְאֶה הגדול` | the noun was pointed without the article, and its adjective has one |
| TH 259 | `ערבה בקומתה` | `עֲרֵבָה בקומתה` | as TH 355; `בְּמַרְאֶה` stands |
| WD 80 | `שם כָּרוֹז הָאֵלִים` | `שָׂם כָּרוֹז הָאֵלִים` | θῆκε, "put"; heard as "there" |

### Lines outside the list
| Lines | Change | Why |
|---|---|---|
| HR 533 | `אך הניבוי, הנעלה, חניך־זאוס, שעליו אתה שואל,` → `אך הניבוי שעליו אתה שואל, הנעלה, חניך־זאוס,` | φέριστε, διοτρεφές address Hermes; they were heard as describing the prophecy |
| HR 208 | `ובילד, הנעלה בגברים (ובבירור אינני יודע), נדמה לי שהבחנתי,` → `ונדמה לי, הנעלה בגברים, שהבחנתי בילד (ובבירור אינני יודע),` | φέριστε addresses Apollo; it was heard as describing the child |
| TH 400, 450, 601, 732, 886, 937, 953, 974; WD 18, 169c, 581; SH 123, 128, 136; AP 462 | `שם` → `שָׂם` | τίθημι; "there" |
| TH 645; WD 202; DM 406; AP 261, 534; HR 459, 550 | `אומר` → `אוֹמַר` | "I will say", as WD 286, 661 already had; in DM 406 a goddess would otherwise speak in the masculine |
| TH 909; AP 179, 422, 477; HR 186, 421 | `הערבה` → `הָעֲרֵבָה` | "the steppe", as TH 136, 353, 355 already had |

**New traps** in `hesiod_tools.py`: `שם`, `אומר`, `הערבה` in the table that binds all eight texts, each tied to its Greek; `לא כלל` and `את הדשן` in `MISHEARD`, which the tool applies to the hymns. `MISHEARD` was run once by hand over TH, WD and SH: one hit, WD 474 `אם האולימפי`, a plain "if"; it stands.

### Prose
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

## 2. Splits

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

## 3. Verification
| Command | Result |
|---|---|
| `hesiod_tools.py verify --strict`, before the first edit | 0 problems, 2 repeated-line differences (both known) |
| the same at the end | the same, exit code 0 |
| `hesiod_tools.py selftest` | 40 lines (3 new: WD 80, WD 202, TH 909), 0 failures |
| `hesiod_tools.py build`, `build_parallels_index.py` | built; 626 rows |
| `python3 -I tools/check_bible_quotes.py` on the 32 changed `.md` files | 0 problems |
| every annotated file against a copy | 43 `>` lines differ, all listed here; the new traps fire on the old form of each line they are meant for, and on no unchanged line |

**Not checked:** the HTML and PDF pages, the print stubs, West's text.

## 4. For the lead
1. **`run-6.md`, "Key findings", and guidelines §5.2, "The Homeric Hymns":** "stolen cattle, an oath and no witness" should follow the index. "Hermes offers an oath and never swears it" is true of the oath by his father's head (274); before Zeus he does swear, by the porches of the gods (383–384), and later he promises with a nod (521).
2. **Guidelines §6.7:** the traps `שָׂם`, `אוֹמַר`, `הָעֲרֵבָה`; μῆνις `חרון`; ἄγε `אבל הָבָה`. Other corpora may have the bare `שם` and `אומר` too; I did not look.
3. **The layouts of TH, WD and SH** were already obsolete by their checksum after run 6, and are so again.
4. **AP 60** `אין לך דשן מתחת לקרקע` (πῖαρ of soil) may be heard as "fertilizer"; the sense survives, and I left it.
5. Weak words that I could not better either: `אמא` (DM 147), `ההומה` (Artemis), `משפטם` (AP 458), `עסק` (AP 397, 453).
