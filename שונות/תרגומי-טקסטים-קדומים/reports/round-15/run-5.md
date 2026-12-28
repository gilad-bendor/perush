# Round 15, run 5 – healing and purification among the Hittites (report)

Session `Round15/Run5`, branch `translation-round-15-run-5`, 2026-12-26, 04:29 to ≈ 07:55 UTC (range A), one agent at a time, no quota stop.

## Read this first
- **Kuwanni (CTH 474.1), named in the plan, is not translated.** Measured by script, 55 % of its clauses can be read; the rule asks for 60 %. CTH 474.2–5 are fragments.
- **Our converter `hpm2md.py` had a fault that also touched finished Hittite editions:** footnote numbers were glued to words of the transliteration (e.g. AM 31, 105, 221; PB 35, 49, 52; many prayers, myths and king texts). The Hebrew is not affected. The tool is mended; the older editions were **not** parsed again (see "Left for the lead").

## Done
Plan row HI6, four new projects in `טקסים-חתיים/`; **2,282 lines in 14 texts, a first draft, each line reviewed by a reader who first read the Hittite blind, then read once more as Hebrew alone.**

| Project | Text | Lines | Base |
|---|---|---|---|
| `6-משתיגה-נגד-ריב-במשפחה/` | Maštigga against a family's quarrel, CTH 404.1.I–III (MA1, MA2, MA3) | 256, 215, 121 | HPM, Mouton |
| `7-נשים-מרפאות/` | Paškuwatti, CTH 406 (PK) | 141 | HPM, Mouton |
| | Alli against sorcery, CTH 402 (AL) | 311 | HPM, Mouton |
| | Tunnawiya's ritual of the river, CTH 409.I (TU) | 230 | **our composite**, one tablet, KUB 7.53+ |
| `8-לידה-וטהרה-בקיזוותנה/` | Papanikri, the broken birth-stool, CTH 476 (PN) | 209 | HPM, Mouton |
| | a birth ritual, CTH 477 (BI) | 88 | HPM, Mouton |
| | Ammiḫatna, CTH 471 (AI1) | 224 | HPM, Strauß |
| | Ammiḫatna, Tulbi and Mati, CTH 472 (AI2) | 78 | HPM, Strauß |
| `9-מגפה-ולשון-רעה/` | Zarpiya against plague, CTH 757 (ZR) | 118 | HPM, Görke |
| | Ambazzi against slander, CTH 429.1 (AB) | 208 | HPM, Christiansen |
| | Tapalazunauli against plague, CTH 424.1 (TA) | 58 | HPM, Fuscagni |
| | Uruwanda against the evil tongue, CTH 411 (UR) | 25 | HPM, Görke |

- **The rule of choice, by script:** a clause can be read when it has no gap, or two whole words for every gap; a text is taken at 60 %, and a paragraph with fewer than half is left out. **Left out:** PK §§ 5, 15; AL §§ 17, 36, 37', 39'; BI §§ 1–8, 30–32; TU § 29 and Rs. III 35–36; AB §§ 2', 3', 4', 26', 29', 31'; TA §§ 7', 8'; UR § 6''.
- **Tools:** `hittite_tools.py` (14 keys, `HEAL_KEYS`; `data --blind` prints no Hebrew at all), `hpm2md.py` (three faults: the glued footnote numbers, dropped Luwian rows, translations with a wrong number), `build_parallels_index.py`.
- **Shared files:** `renderings--healing-and-purity.md` (new), `corpus.md`, `parallels-index.md` (62 rows, key findings), guidelines §5.2 and §6.7, STATUS, the plan row, history, the source registry, `tools.md`, two source READMEs, four print stubs.

## Readers
| Reader | Read | `>` lines changed | fidelity / consistency / Hebrew |
|---|---|---|---|
| R1: MA1, MA2, MA3 | 592, blind first | 31 (5 %) | 7 / 10 / 14 |
| R2: PN, BI, AI1, AI2 | 599, blind first | 17 (3 %) | 5 / 4 / 8 |
| R3: TU, PK, AL | 682, blind first | 50 (7 %) | 21 / 6 / 23 |
| R4: ZR, AB, TA, UR | 409, blind first | 35 (9 %) | 19 / 1 / 15 |
| Last reader 1, the Hebrew alone: projects 6 and 8 | 1,191 | 34 | and some 28 sentences of prose, 5 findings |
| Last reader 2: projects 7 and 9 | 1,091 | 49 | and 17 sentences, 3 findings, 23 new footnotes |

Their files: `review-MA.md`, `review-<KEY>.md`, `review-last-reading.md` in the projects.
**What they found that mattered:** the gods of Zarpiya are not "bound by an oath", the people swear; a goddess of Paškuwatti is offered a place, a house and servants, not "a husband's worship"; our own project head had called what is taken from Paškuwatti's patient "the evil thing", which judged him; in Maštigga's rite the animals that take the spittle are killed, and only the *nakkušši* is not; the third version was called "shorter", though its beginning is lost.

## Verification
- `hittite_tools.py verify` of the 14 keys and of the seven older texts I touched, `--strict`: 0 problems (11 repeated-line differences, listed by the tool for a look, not errors); `selftest`: 121 lines, 0 failures; `comp-check TU`: 0; `check_bible_quotes.py` on every corpus file changed: 0.
- **`tools/verify_all.sh`: 85 checks, four fail, all known before this run:** Etana OB, Erra I, Maqlû, `hymn` (eBL changed its editions; not re-based).
- The index: none of the 62 new rows is without a verse; no verse is named in the notes that the index lacks.
- **The Luwian of Zarpiya** (8 lines): 14 of the 20 glosses agree with eDiAna's headwords on a second look. *annarummi-*, *ḫuppar*, *ta-*, *ad-*, *adari-*, *ša-* were not found again and rest on the translator's reading of the articles. **(Finalization, 2026-12-28: all six confirmed in eDiAna's analysis of the tablets themselves; ZR 100 and 108 changed, nine Luwian lines, not eight.)**
- **Not checked:** photographs of the tablets; TLHdig's transliterations; the Chicago dictionary (rare words rest on the glosses of TLHdig and HPM); the HTML and PDF pages. No layout modules were made, and the layouts of the older projects named below are now obsolete by their checksum. **TU has no edition and no translation to hold it against**: the blind reading is its only control.

## Key findings
With the verses: `טקסים-חתיים/parallels-index.md`.

**The ancient mind**
- **A spoken word is a thing.** It is made of dough and wax, pegged down, burned, spat into an animal's mouth; drawn out of a child with a thread.
- **A quarrel is treated, not judged.** Father and son, husband and wife, brother and sister are both patients; the tablet does not ask who was right.
- **Evil has an owner.** Alli gives the sorcery back "to its lord", colour by colour.
- **Paškuwatti's patient:** a spindle and a distaff in his hand, a passage under gates of reeds, and a bow in their place: "I have taken womanhood from you, and given manhood back to you". What ailed him the tablet says in two lines only ("no begetting", "not a man toward a woman"). The two readings of the literature stand in one note and one sentence of the introduction, undecided.
- **What breaks at a birth asks a question:** the stool is damaged, and the woman must ask whether a god is angry.
- **Three versions of one ritual:** most clauses are the same word for word, and the same in Hebrew; the third treats one person instead of two (`6-…/table-MA.md`).

**The Bible** (shared motifs; the one cognate is the loanword *nitri-* `נֶתֶר`)
- Lev 16: the load goes over by spitting or swinging, never by confession; it is carried by a sheep that is not killed, by figurines, by a donkey.
- Num 5: in Maštigga both sides cursed and both are treated, where the Torah tests the wife alone.
- Exod 12:23: in a plague a door is smeared, with oil, and the door itself keeps the evil out.
- Gen 28:21–22, 1 Sam 1:11, 1 Kgs 3:5: a deity taken as one's own, the children who will be hers, the dream after offerings (Paškuwatti).

## Decisions taken (minor; `renderings--healing-and-purity.md`)
- *nakkušši-* is transcribed (`נַקּוּשִׁי`), never "scapegoat"; EME is `לשון`, never "slander"; *ḫarnau-* `הַמַּשְׁבֵּר`.
- MÁŠ.TAR (TA 4, 5, 14, 47) `*גדי*`, marked: it rests on HPM alone.
- In the shared law table five licences were made wider (other spellings of the same Hittite words) and one formula now also takes `עתה` without `ו־`; every older Hittite text still verifies.
- **Fourteen lines of finished texts changed:**
  - AS 54, IN 18.17, 18.18, 19.18: `נתנו` → `נָתַנּוּ` ("we gave", heard "they gave"); IN 18.12, 18.17, GA 1:39: `לאלה` → `לָאֵלֶּה`.
  - DG 38.6, HE 6:11: `הָרֶגֶל`; NG 26.1: `בִּגְדִי` ("with a kid", heard "in the clothes of").
  - AS 103: `הַקִּילָאוּוָה(?)` → `הקֵילוּאִים(?)`, as Zarpiya; NG 28.3, MW 6, 164, 184: `טַרְנָה` → `תַּרְנָה`.

## Questions for the user
None.

## Problems and skipped items
- **All four translators saw some of the modern translation before their own lines:** MA1 1–20, PN 1–30, PK 1–12, and ZR, TA and UR whole. The blind reviewers were the control there.
- R1's blind readings of MA2 and MA3 are not independent where they repeat MA1. R2 saw a general section of the translator's brief too early. R3 and R4 ran git, read-only but for a fetch. Last reader 1 had MA1's notes open before reading MA2 and MA3; last reader 2 read project 9 in one go and wrote its stumbles down afterwards.
- **Not understood, and marked:** MA1 101 / 160, 232, MA2 180, MA3 6, 115; PN 7, 30, 50, 55, 71 / 117, 200–201; BI 53, 58, 68; AI1 54, 65–69, 74–77 (a Hurrian spell), 87, 104, 152, 196; AI2 32, 37–38, 45; PK 35, 53, 62 / 119, 131; AL 36–38, 83, 89, 99–103, 138, 227–234, 245; TU 1.5, 5.4, 14–15, 21, 30–31, 35; ZR 4, 7–14, 39, 56, 80, 109; AB 36–37, 62, 72–73, 92, 150–153; TA 6, 15; UR 13', 27'''.
- Unreachable hosts (llds, CAB, web.archive) cost this run nothing. HPM's own gaps: 757 has no clauses 76–77; CTH 416 jumps from 249 to 251 (a finished text: worth a look).

## Lines nobody read after their last change
- **MA1:** 32 98 112 151 210. **MA2:** 55 69 108 167. **MA3:** 26 83.
- **PN:** 8 17 35 44 50 55 73 81 132 136 148 155 156 200. **BI:** 69 70 80 92 114. **AI1:** 153. **AI2:** 19 71 72.
- **PK:** 27 28 38 57 145 146. **AL:** 14 40 90 98 101 129 138 147 172 205 206 210 212 232 239 274 304. **TU:** 1.1 1.6 2.1 4.4 5.1 8.1 16.3 17.2 20.3 21.1–21.4 23.6 23.7 32.1 35.8 37.4.
- **ZR:** 92. **AB:** 22 62 73 95 171. **UR:** 7 13'.
- The fourteen lines of older texts above; the new and rewritten footnotes; the last readers' changes in introductions, headings and findings. I read the changed lines in a list of before and after; no independent reader has.

## Cross-corpus splits left for the lead
| Word | Here | Elsewhere | Suggested |
|---|---|---|---|
| *penna-* of animals | `נוהג` (BI 92, TU 35.8) | `מסיע` (AS 20, 34, 43, 77, 90, UH 9, 18, D10 5: heard "drives a car") | move the older ones; *unna-* is `נוהג` too |
| *ambašši-* | `אַמְבַּשִּׁי` | `שְׂרֵפָה?` (NG, myths) | one form; the transcription |
| {GIŠ}*pattar* | `סל` (as RC, NG) | `הַפַּדַּנִי` (AM) | `סל` |
| *kurtali-*, MA.SÁ.AB | `סלסלה` | `סל` (D12) | `סלסלה` |
| *ḫarziyalla-* | `*לטאה*` | `שבלולים?` (HE) | look again at HE |
| DÍLIM.GAL | `קערה גדולה` | `אגן` (AM, MW) | keep by text |
| *dammeli-* | `לא מעובד` | `רענן` (MU 202) | by sense |
| *ḫarganu-* | `*מלבין*` (AL 89, a colour; so PU 34) | `השמיד`, `החריב` | keep by sense |
| GUNNI, *ḫašša-* "hearth" | `הָאָח` with a footnote at its first place (heard "the brother") | bare `האח` (TE 21, 248, AZ 46, 69, MU 37, 242) | a footnote there too |

## Left for the lead
Parse the older HPM editions again with the mended `hpm2md.py` and compare: the base lines in the annotated files change with them, the Hebrew does not. I did not start it, because it touches some thirty finished texts.
