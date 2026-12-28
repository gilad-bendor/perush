# The Poetic Edda: the mythological poems (`האדה-השירית/`)

The folder's first Old Norse: the ten poems on the gods in the Codex Regius, and four of the same kind from other manuscripts. Begun and drafted whole in Round 15 run 7 (NO1), 2026-12-27/28; approved by the user on 2026-12-27.

**Status (2026-12-28):** all 3,044 entries drafted, reviewed after a blind reading, and read once more as Hebrew alone (`review-last-reading--A.md`, `--B.md`); `review-closing.md` has the last look at their changes, the footnotes and the prose. A first draft: the open points are in `../reports/round-15/run-7.md`.

| Project | KEYs | What | Stanzas | Entries |
|---|---|---|---|---|
| `1-חזון-הרואה/` | VS Vǫluspá | a seeress tells the world from its void to its end, and the green earth after it | 66 | 268 |
| `2-דברי-הרם/` | HV Hávamál | how to be a guest, a friend, a drinker; what lasts; Odin on the tree; the charms | 164 | 690 |
| `3-חידות-העולם/` | VM Vafþrúðnismál, GM Grímnismál, AL Alvíssmál | three contests of knowledge | 55 + 54 + 35 | 224 + 270 + 140 |
| `4-מסעות-תור/` | HM Hymiskviða, TK Þrymskviða, HB Hárbarðsljóð | Thor fishes, Thor is a bride, Thor misses the ferry | 39 + 32 + 60 | 152 + 129 + 147 |
| `5-גידופי-לוקי-ומסע-סקירניר/` | LS Lokasenna, SK Skírnismál | Loki insults the gods; Skírnir woos by gifts and by a curse | 65 + 42 | 293 + 178 |
| `6-שירים-מחוץ-לקודקס/` | BD Baldrs draumar, RT Rígsþula, HL Hyndluljóð, GS Grottasǫngr | not in the Codex Regius | 14 + 48 + 50 + 24 | 57 + 192 + 199 + 105 |

**748 stanzas, 5,044 printed half-lines, 3,044 entries** (90 of them the compilers' prose), some 18,500 words. The survey counted 744 stanzas and 5,054 half-lines.

## Date
The exception of guidelines §1, criterion 1: the poems are thought to be of about 900–1050, when Norway and Iceland were pagan or newly baptized; the Codex Regius was written about 1270, by Christians. The compiler's prose is the later frame, and is tagged (`{מסגרת}`).

## The base
Bugge 1867 (`../sources/Bugge-1867--Saemundar-Edda/`, PD), in the scribe's spelling.
- **The entry is the long line:** two printed half-lines with ` / ` between them, or a full line of ljóðaháttr alone. Its label is the stanza and the number of its first half-line, as Bugge counts them; the halves of a stanza come from his marginal numbers. A script counts the half-lines in both languages.
- **Völuspá** follows Bugge's normalized text and numbers, but the Codex Regius's words where they can stand (listed in `proposals-VS.md`). Lines only in Hauksbók are tagged `{הוקסבוק}`, one from Snorri's manuscripts `{סנורי}`.
- **The word analysis:** Menota's for Völuspá in the Codex Regius (CC BY-SA); for the rest our own, with lemma hints from Wiktionary (`lemmas.tsv`, CC BY-SA).
- **Dictionary:** Cleasby–Vigfusson 1874. **Commentary:** Finnur Jónsson 1932. **Old translation, opened after our own lines:** Bellows 1923 (none for Grottasǫngr). No modern translation or edition was on disk.

## Tool
`edda_tools.py` (a layer over `../הסיודוס/hesiod_tools.py`): `units`, `brief`, `compile`, `verify`, `build`, `readings`, `bellows`, `dict`, `lemma`, `lexmap`, `grep`, `gates`, `selftest`. `build_parallels_index.py`.
The fifth-day dossier's Hymiskviða 22–24 (`../מיתוסים-אוגריתיים/3-…/`, HY) is kept identical by `verify HM`.

## Left for a later round
The heroic poems of the Edda (europe-north-06), the skaldic poems (europe-north-02), Svipdagsmál (its pages are not saved).
