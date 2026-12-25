# Project 5: the Divine Love Lyrics of Babylon (SEAL "DLL")

The translator's brief: `../../reports/round-13/run-2--translator-brief.md`; the corpus table: `../renderings.md` §13.

## Scope
- **DLS**, 25 songs, 235 lines: `annotated-songs-1.rtl.md` (KIN … BOA, 110), `annotated-songs-2.rtl.md` (KNI … LIT, 125). Labels = a song's code and the line.
- **DLR**, the ritual tablets, 103 lines: `annotated-ritual.rtl.md` (RIT = RT2, BM 40090+; RIU = RT3 ii 5'–13'). In the clean translation the ritual comes first.
- Left out by the measured rule (`../dll_base.py`): the songs WOL, GRD, BRE, CHA, CRA, KIS; ritual col. iv 1–34; the ritual lines of col. i that the numbering skips.

## Base text
- SEAL (Leipzig / Jerusalem), 46 manuscripts, each edited by itself. By SEAL's catalogue: Babylon 20, Nineveh 18, Sippar 7, Assur 1 (list with museum numbers: `../../sources/SEAL/README.md`, "Added 2026-12-25").
- **The composite is ours**, made by script (`../dll_base.py`, rules in its docstring): per song the tablet with the most preserved words leads; a line it lacks, or keeps with under 80 % of the best tablet's words, comes from the best; a word lost in the lead comes from a tablet that has it. A composite `[ ]` is SEAL's restoration with no witness.
- No lemmas on the pages: every lemma in the **פירוק** bullets is ours.
- Rank 3: SEAL's English, opened per section only after our own Hebrew of that section was on disk. Where it was then followed, the line's **תרגומים** bullet says `לפי SEAL`.

## Tools
`python3 -I -B ../kol_tools.py verify DLS DLR`; `python3 -I ../../tools/check_bible_quotes.py <file>`.

## Progress
- 2026-12-25: all 338 lines drafted; three readings by the translator (fidelity against the Akkadian; consistency by lemma; the Hebrew alone). Not yet reviewed.

## DLR
### Key findings
- The rite leaves the temple: each day closes "at noon and in the evening, in the street of Eturkalamma and the river". The insults of the body (RIT.iii7–11) are quoted on the way from the Akītu house to the city gate, outdoors.
- Jealousy is an act and a genre: "Zarpānītu, when she became jealous, went up to the ziggurat" is quoted three times; *qinnayātu* "jealousies" are performed "of the interior", stopped, and counted in the scribe's last line [cognate `קְנָאֹת`, Num 5:15].
- War as play: *mēlelī qablu* (RIT.iii16) uses the word of "Marduk's games" (KIN.1) ↔ 2 Sam 2:14 [equivalent].
- The kurgarrû looses his head(-hair) and wails (RIT.iii24) ↔ Num 5:18, Lev 10:6 [equivalent].
- *rābiṣu* at a gate (RIT.ii33) ↔ Gen 4:7 [cognate].
### Decisions
- A quoted incipit has the song's Hebrew byte for byte, in `"…"`. Quotations of songs that are not among the 25 are in quotation marks too, after SEAL and the past tense of the verb.
- `šu-ri-da-a i-da-a` = two imperatives (*warādu* Š, *nadû*): RT3 writes *-ma* after the first.
- *qinītu* = `בת־הקנאה` (the rival; the root kept visible), also GEC.8.
### Proposals
See DLS.

## DLS
### Key findings
- KIN.10: the wise woman is told to make a house, the foolish one wool ↔ Prov 14:1 [equivalent], 31:13 [divergence: there wool is the praise].
- BOA: a speaker (probably a woman: the addressee is masculine) describes herself as a ship, part by part, stone by stone ↔ Ezek 27 (Tyre) [equivalent]; *kupru … kaprāku* ↔ Gen 6:14 [cognate], the pitch being lapis.
- WAL: "I will raise you like a wall", then the same verbs returned by the woman to the man ↔ Song 8:9–10 [equivalent].
- HAR: sheaves, threshing floor and heap of wheat set beside a prostitute, a man's (wife?) and a virgin; our proposal: a key to his answer "from where?" ↔ Hos 9:1, Song 7:3 [equivalent].
- BIR.3 "do not wake Bēl who sleeps" ↔ Song 2:7 [equivalent].
- GAR: the goddess goes down to the garden and calls the gardener ↔ Song 6:2, 6:11 [equivalent]; Gilgameš VI (Išullānu).
- TOW.17–20: the king drinks what the gods leave, the officers what the king leaves.
### Decisions
- The composite's *al-lak* at the end of EQU.1 is read *al-ka* (B17, RT5, A1).
- `ki.min`, `min` = `כנ״ל`.
- KIN.15–16 *ina šinnāti* = "in the teeth" (written with *-nn-* throughout); SEAL "in urine". Footnote.
- KIN.6, DON.6 *ina šanītīya* = "my second time"; SEAL "in my hostility".
- BOA.1 *ana-ku* = "I"; SEAL *annaku* "lead".
- ELL *el-la-su* = *ellassu* "his company"; SEAL "its celebration".
- The song order differs between A13 and RT5 (SIN / DOG), and RT5 also has SIN 8–10 before SIN 4–7: the docstring's "the same lines in the same order" does not hold for SIN.
### Proposals
Changed against the pre-set strings of `renderings.md` §13: `היכן יראו אותך` → `היכן יראו אוֹתָךְ` (fem., vocalized).
New words: *riksu* `טקס`; *biṣṣūru* `ערווה`; *lipištu* `*פּוֹת*`; *rēmu* `רַחַם` (vocalized with suffixes); *singu* `*מטלית*`; *kapāru* "wipe" `ניגוב`, "pitch" `כֻּפַּר`; *tappattu* `חברה`; *qinītu* `בת־הקנאה`; *ša rēšēti* `נשות *הראשית*`; *šāqû* `מַשְׁקֶה` (vocalized); *ērib bīti* `בָּאֵי־הבתים`; *rab banê* `*ראש הנוטעים*`; *agillu* `מושך הסירה`; *parrisu* `מוט`, *gišallu* `משוט`, *sikkānu* `הגה`; *arammu* `*גשר*`; *lurindu* / *lurimû* `רימון`; *qiššû* `קישוא`; *ḫallūru* `אפונים`; *buʾšānu* `סירחון`; *ṣumāmītu* `צימאון`; *sarru* "stack" `*אלומות*`, *rāḫiṣu* `*גדיש*`, *maškanu* `גורן`; *pizallurtu* `שממית`, *ṣurārû* `לטאה`, *arrabu* `נמנמן`, *ḫulû* `חדף`, *murašû* `חתול־בר`; *išippu* `כוהן־טיהור`; *muṣlālu* `צהריים`, *līlâtu* `ערב`, *kaṣû* `קרירות`; *aššūtu* `*נישואין*`, *qallatu* `שפחה`; *mekû* `הזניח`; *kunnû* `כיבד`.
Transliterated, meaning unknown: *kizzānītu*, *ḫarbaqānu*, *ḫulmiṭṭu*, *natīpu*, *kaminnu*, *maksindû*, *ḫasḫastu*, *tumānû*, *merdu*; the stones *muššaru*, *pappardilû*, *sangilmud*, *turminû*, SAG.DU, *šadânu*.
### Gate bugs
- `kol_tools.py` FORMULAS, *sukkallu* = `וזיר`: fires on the temple name *é-sal-sukkal* (RIT.i30'). Licence needed: skip `é-sal-sukkal`.
