# Round 15 harmonization, batch L – Luwian (2026-12-28)

Corpora: `כתבי-כרכמיש-ושכנותיה/`, Zarpiya (ZR) in `טקסים-חתיים/` project 9, and the lines that batches H, G, N and C changed. **4 `>` lines changed:** ZR 100, 108 (meaning); YB 16, GO VII.24 (vocalization only). 18 passages of prose and notes changed, beside those of ZR.

## 1. The reader

**The method, and where it fell short.**
- The prose came first, as asked, so I had read the Hebrew of all 26 Luwian texts before the Luwian of the lines. For the lines, the Luwian with eDiAna's gloss and parse was then printed without the Hebrew, and compared with the running text. This was **not** a blind reading, and no translation was written down.
- For the lines of section 4 the source, its analysis and the Hebrew stood on one page.

### The Luwian lines
| What | Read | Stand | Changed |
|---|---|---|---|
| The last reader's 65; KT 39, YB 8, 9, LF 28 | 69 | 68 | 1 (YB 16) |
| The coordinator's list, beside those above | 22 | 22 | 0 |
| Beyond the list: the curses, and the lines that the introductions and findings rest on | 155 | 155 | 0 |
| **Together** | **246** | **245** | **1** |

The coordinator's list names 27 labels (the report counts 28); five of them (KA 10, KB 40, KC 9, 10, ZA 9) are also the last reader's. The 155 were held against the parse alone (glosses and cases). In the curses every negation, wish and actor agrees with eDiAna, except one place that departs from it on purpose: KC 32, "may he not see the face of Tarhunt (and) Kubaba", where eDiAna makes the two gods the subject. The note there gives both readings; the verb is singular and nothing on the stone says "his" face, so the line stands.

### Changed lines, all corpora
| Line | Before | After | Why |
|---|---|---|---|
| YB 16 | `אותם שילחתי אֶל קרב החברים,` | `אותם שילחתי אֶל קֶרֶב החברים,` | "in among the companions"; heard as "to the battle of the friends" |
| ZR 100 | `(אֵלֵי) הלולחי, אשר קושרים *גלימות* –` | `אשר קושרים *גלימות* של אנשי הלולחי –` | section 3 |
| ZR 108 | `*הַאֲכִילוּ* אתם (את עצמכם)!"` | `הַאֲכִילוּ *את עצמכם*!"` | section 3 |
| GO VII.24 | `תינשא (הבאה) לְאַחֵר, לבא אחרי (בנו) של הגדול` | `… לַבָּא אחרי (בנו) של הגדול` | το̄͂ι ἐπί, "to the next after"; the bare word is heard as "to come" |

**New traps:** bare `קרב` (`renderings.md` 7.3, two selftest lines), bare `לבא` (`greek_law_tools.py`). Each was run over its whole corpus: no other hit.

## 2. Prose, footnotes, sources (Luwian)

Read: the 31 introductions, all headings, all 84 footnotes (the 67 new ones among them), all line notes, the key findings with their table, `corpus.md`. The findings stand.

| Place | Before | After | Why |
|---|---|---|---|
| Project 4, introduction | four inscriptions "from Tell Ahmar and its surroundings" | "of men of Masuwari, which is Tell Ahmar" | eDiAna gives no find-spot for Borowski 3 and Aleppo 2; the lines tie the speakers to Masuwari |
| KT, introduction | in "a gate" | in "the gates" of a fortress | two copies; Wikipedia, "Karatepe bilingual" |
| YB, introduction | he spread protection over the children | "probably" | YB 17: eDiAna "protection(?), radiance(?)" |
| YC, heading 7–14 | "The children, one by one" | "Eight figures, one by one" | the stone gives names; its own note says it does not call them brothers, and the eighth is "mature" |
| `corpus.md` | seven letters | six | six texts; f+g is one |
| UH 18, note | the old noun of `הסיע` | `נהיגתו` | *penna-* is now `נהג` (batch H) |

### Notes that rested on the literature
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

## 3. Zarpiya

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

## 4. The lines of the earlier batches

| Batch | Read | Stand | Changed |
|---|---|---|---|
| H: the 44 split lines; RC 249, 250, 284, 285, PP 4:61; AL 232, NG 26.1 | 51 | 51 | 0 |
| G: all 43 (30 beside its list, 7 splits, 6 of the list) | 43 | 43 | 0 |
| N | 14 | 13 | 1 (GO VII.24, spelling) |
| C | 5 | 5 | 0 |
| **Together** | **113** | **112** | **1** |

RC 249–250 and 284–285 divide where the Hittite does. TW 125 was read against the note that quotes its source, not against the source itself.

## 5. Verification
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

## 6. For the lead
1. **`run-1.md`**: "Decisions" (*tarrawanni-* "may be a title of rulers") and "Notes that rest on the literature" are out of date. `run-5.md`, "The Luwian of Zarpiya": the six are confirmed, and there are nine lines, not eight.
2. **Guidelines §6.7**, Luwian: *tarrawanni-* `ישר`, an adjective and not a title; the trap `קֶרֶב` / `קרב`. Greek law: `לַבָּא` / `לבא`. Other corpora may have the bare words; I did not look.
3. **Guidelines §5.2, perhaps:** before a gloss is marked "from memory", ask whether the dictionary's site has the text itself. eDiAna's cuneiform corpus (259 documents) has more Kizzuwatna rituals with Luwian passages.
4. **Sources:** if the three documents should be kept, they need recipe rows beside the others of `sources/eDiAna/`: `…/api/v1/corpora/cuneiform/documents/1007`, `1008`, `1009`. I touched nothing under `sources/`.
5. **AM's eight lines `על הסל`** (*paddanī* with *-šan*): faithful and as AL 170, though HPM has "in den Korb" and "on the basket" is a little odd in Hebrew. Left.
