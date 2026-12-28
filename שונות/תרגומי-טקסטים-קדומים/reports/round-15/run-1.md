# Round 15, run 1 – the Neo-Hittite kings speak: Hieroglyphic Luwian (report)

Session `Round15/Run1`, branch `translation-round-15-run-1`. Two sittings: 2026-12-26, 10:34–11:11 UTC (the end of range A), and range B from 2026-12-27, 22:02 UTC. One agent at a time. No quota stop inside a range.

## Done
Plan row HI7: the new corpus `כתבי-כרכמיש-ושכנותיה/`, the folder's first Luwian; **26 texts, 660 §§, a first draft. Every § was reviewed by a reader who first read the Luwian blind, then read once more as Hebrew.**

| Project | KEYs | §§ |
|---|---|---|
| `1-אזתיודה-ומלך-אדנה/` | KT Karatepe 1 (two copies), CN Çineköy | 72 + 12 |
| `2-סוחי-וקתווה/` | SU, KA, KB, KC, KD, KE (Karkamiš A1a, A11a, A11b+c, A2+3, A12, A23) | 38 + 27 + 39 + 32 + 15 + 20 |
| `3-ירירי-וקמני/` | YA, YB, YC (A6, A15b, A7), MA, MB, MC (A31, A4a, Cekke), KO Körkün, ZA (A5a) | 31 + 29 + 14 + 16 + 14 + 45 + 11 + 14 |
| `4-מלכי-תל-אחמר/` | HA, HB, HC (Tell Ahmar 6, Borowski 3, Aleppo 2), AR (Tell Ahmar 1) | 35 + 11 + 26 + 31 |
| `5-מכתבי-אשור/` | LA, LB, LC, LD, LE, LF, the letters on lead from Assur | 12 + 10 + 11 + 10 + 31 + 54 |

- **Base:** eDiAna (LMU Munich): text, lemma, gloss and parse, no translation. Its licence names no variant, so it is git-ignored, with recipes and a README.
- **The choice is by a measured rule, by script:** at least 10 §§, and at least 75 % of them readable. **The 75 % was set after the shares were seen.** The near misses: Karkamiš A21 (0.71), Tell Ahmar 5 (0.71), Karkamiš A13d (0.70), Tell Ahmar 2 (0.65). Left out as too short, though well preserved: Karkamiš A4b, N1, A14a, Adana 1, Tilsevet, Tünp 1.
- **The plan's ≈ 1,160 §§ counted the fragments.**
- **A second part is possible:** Sultanhan, Bulgarmaden, Boybeypınarı, Arsuz 1–2, Kululu, Hama 4 and Babylon 1 are well preserved and outside this run's scope.
- **Files:** `renderings.md`, `corpus.md`, `parallels-index.md`, `luwian_tools.py`, `build_parallels_index.py`, `review-last-reading.md`, five print stubs; `sources/eDiAna/`; the shared files; two rows in `tools/verify_all.sh`.

## Readers
| Reader | Read | `>` lines changed | fidelity / consistency / Hebrew |
|---|---|---|---|
| R1: KT, CN | 84, blind first | 17 (20 %) | 11 / 3 / 3 (the first two were one joint reading) |
| R1: KA, KB, KC | 98, blind first; had seen the shared renderings | 5 (5 %) | in the `review-*.md` files |
| R2, fresh: KD, KE, SU, project 3 | 247, blind first | 37 (15 %) | 17 / 8 / 12 (the first and third ran partly together) |
| R3, fresh: projects 4, 5 | 231, blind first | 32 (14 %) | 23 / 6 / 3 |
| Coordinator, by script and exact strings | the lines found | 28, and 4 after the last reader | – |
| Last reader, the Hebrew alone | 660 | 65 (10 %) | and 67 footnotes, 16 sentences of introductions, 13 passages of the key findings |

Two translators drafted: one KT, CN and project 2, the other projects 3–5.

## Verification
- `luwian_tools.py verify --strict`, all 26 texts: 0 problems. `selftest`: 12 lines, 0 failures. `check_bible_quotes.py` on the corpus and on the shared files touched: 0.
- The JSON base against the site's pages: 902 §§ on 88 pages, 0 differences. The blind files hold no Hebrew letter.
- Every word that eDiAna glosses with "?" is starred in the line, checked by script.
- `tools/verify_all.sh`: this corpus passes, and so do the others except ten rows, none in a folder this run changed. Four failed before this run, for eBL changed its editions (`hymn`, `kings-ET`, `maqlu`, `neth-ER`). Six could not be checked here, because generated base tables are missing on this machine (`incant`, `kol`, `vedic`, `prakrit` and its self-test, `wisdom`'s Father and Son): **run them again at the finalization**, after `sources_sync.py fetch` and the recipes' "regenerate" commands. The command for `SEAL/CH-Prologue-Epilogue` stops with "duplicate label v1".
- **Not checked:** the HTML and PDF pages were not looked at; no layout modules were made. The פירוק is made by script from eDiAna's analysis and carries its slips.

## Key findings
With the lines: `כתבי-כרכמיש-ושכנותיה/parallels-index.md` (49 rows: 40 [equivalent], 5 [cognate], 4 [divergence]).

**The ancient mind**
- **Power is told as care, by men who are not always kings.** Azatiwada never calls himself king: a king raised him, and he seated someone, probably of his lord's house, on the father's throne (KT 2, 14–16). Yariri raises the child Kamani, builds him a seat and puts his brothers beside him (YA 8–18; some glosses doubtful).
- **A safe road is the sign of good days:** where a man feared to walk, women now walk with spindles (KT 33–34).
- **A name can be erased, and must not be.** The curses guard the name, the gate, the stones and the gifts; the dogs of Nikarawa eat the man's head (YA 31), Tarhunt is to be a lion to him (HA 32–33).
- **A man may boast of learning:** Yariri names four scripts and says that he knew twelve languages (YB 19–21).
- **The letters are not solemn:** you have not written (LA 5–7); send two good dogs (LB 9–10); the donkeys died and I come on foot (LF 22–25).

**The Bible** (neighbours; shared names, shared motifs, no source)
- The names: Karkamiš, Harran, Assur, Egypt, Babylon; by eDiAna's glosses also Tyre and Tema; Muška is probably Meshech. No text here mentions Israel.
- "Servant of Tarhunt" (KT 1) and `עֶבֶד יְהוָה`; "mother and father" to a land and "father" to kings (KT 3, 17), and Joseph (Gen 45:8); a wider border and a man who may covet (KT 5, 61), and Exod 34:24; a name that stands with the Moon and the Sun (KT 72), and Ps 72; dogs that eat the guilty (YA 31), and Jezebel; a town bought at a stated price (MC 10–11), and Gen 23.
- **Rows without a verse, on purpose:** HA 8, HA 23.

## Decisions taken (minor; `renderings.md`)
- *tarrawanni-* is `ישר`, never `צדיק`. (Finalization, 2026-12-28: an adjective; the older reading "ruler", which eDiAna's dictionary calls moot, is out of the notes.)
- The Storm-god is called by his name, `תַּרְחוּנְט`, for the texts write it out.
- The land of KT is `אַחִיַּוָה`, by eDiAna's reading; "Adanawa" and Que are in a note.
- Karatepe's line follows the first copy; what only the second has stands in `{עותק ב: …}`.
- A sign that nobody can read is transcribed, starred and noted.

## Questions for the user
None.

## Problems and skipped items
- **No translation of these texts was on disk**, so the blind readings are the only control of sense. The Phoenician versions of Karatepe and Çineköy were not used (no open edition on disk).
- **Notes that rest on the literature, not on a source on disk:** Mopsus, the god of grain, Que and `מִקְוֵה` (1 Kgs 10:28), "Adanawa", *tarrawanni-* as a title. **(Finalization, 2026-12-28: each now names an open source or was cut, `harmonization-batch-L.md`.)**
- **Two slips against the brief:** I once ran `git add -A <the corpus folder>` (only the run's own files went in); the last reader ran a read-only `git status` and `git log`.
- The last reader had read `renderings.md` before projects 2–5, so only project 1 was read knowing nothing, and in the second step opened only the entries of the places noted.
- KD, KE and SU were drafted very fast; SU changed most (13 of 38 §§).
- **Still doubtful, marked or noted at the line:** KT 28–30, 43, 55, 62–69; CN 9, 12; SU 14, 20–21, 36, 38; KA 5–6, 14; KC 3–5, 18, 26, 31, 32; KD 10–13; KE 7–9, 11; MB 2; MC 12, 16, 18, 37, 47; KO 3, 6, 8, 12; ZA 3–9; HA 3, 15, 16, 28, 34; HC 7, 11, 13, 23; AR 12, 13, 15; LA 6–9; LC 4; LE 6, 9–17, 30; LF 5–7, 10, 15, 28, 30, 53, 54.
- Hosts that were down (ORACC, zora, llds, web.archive) cost this run nothing.

## Lines nobody read after their last change
- **The last reader's 65 lines** were read only by me, each beside its former form; no independent reader has seen them. By label: `review-last-reading.md`, "Every changed label"; his 67 footnotes and the mended prose likewise.
- **Mine, after the last reader:** KT 39, YB 8, 9, LF 28 (one word vocalized in each), and the footnote of KB 29.
- Mine before the last reader (28: SU 19, 28, YA 13, ZA 9, HB 9, KB 40, and lines that only got a star) were heard by him as Hebrew, but nobody held them against the Luwian again: KA 3, 10, 20, 26, KB 32, 41, KC 2, 9, 10, 33, HA 4, HB 3, HC 12, 17, 21, AR 4, 13, 15, MA 15, MB 13, KO 9.

## Cross-corpus splits left for the lead
| Word | Here | Elsewhere | Suggested |
|---|---|---|---|
| the Storm-god | `תַּרְחוּנְט`, by name | Hittite `אֵל הַסְּעָרָה` | keep: here the name is written out |
| *tarrawanni-* | `ישר` | Hittite *ḫandant-* `ישר` | one word; no split |
| *wassaradi* | `*בחיבה*` | Sumerian *mi₂ … dug₄* `בחיבה` | keep by sense |
| *massanami-* (HA 23) | `נביא` | Akk. *raggimu* `נביא` | keep; the note says "one of the god" |
| Šauška | `סַאוּסְקָה` | Akk. `אִשְׁתַּר` | keep: the Hurrian name is written out |
| Muška | `מוּשְׁקִי` | – | binding for any later text, Akkadian too |
| Luwian words in Zarpiya's ritual (run 5) | – | `טקסים-חתיים/` project 9 | compare its few Luwian words with this corpus's `lemma` |
