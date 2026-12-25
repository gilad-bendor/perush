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
- 2026-12-25: all 338 lines drafted; three readings by the translator (fidelity against the Akkadian; consistency by lemma; the Hebrew alone). Reviewed the same day (see "Review DLS / DLR"), then read by a last reader; built and verified.

## DLR
### Key findings
- The rite leaves the temple: days 4 and 5 and the last one kept close "at noon and in the evening, in the street of Eturkalamma and the river" (day 3, broken: "at noon"). The insults of the body (RIT.iii7–11) are quoted on the way from the Akītu house to the city gate, outdoors.
- Jealousy is an act and a genre: "Zarpānītu, when she became jealous, went up to the ziggurat" stands three times; *qinnayātu* "jealousies" are performed "of the interior", stopped, and counted in the scribe's last line [cognate `קְנָאֹת`, Num 5:15].
- Jealousy, water given to drink and a loosened head (RIT.ii15, iii24–25) ↔ Num 5:18, 5:24 [cognate *šaqû* / `השקה`; `פרע ראש` equivalent]; who drinks is not said.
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
- WAL: "I will raise you like a wall", then the same five verbs returned in the same order ↔ Song 8:9–10 [equivalent].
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
New words: *riksu* `טקס`; *biṣṣūru* `ערווה`; *lipištu* `*פּוֹת*`; *rēmu* `רַחַם` (vocalized with suffixes); *singu* `*מטלית*`; *kapāru* "wipe" `ניגוב`, "pitch" `כֻּפַּר`; *tappattu* `חברה`; *qinītu* `בת־הקנאה`; *ša rēšēti* `נשות *הראשית*`; *šāqû* `מַשְׁקֶה` (vocalized); *ērib bīti* `בָּאֵי־הבתים`; *rab banê* `ראש הנוטעים`; *agillu* `מושך הסירה`; *parrisu* `מוט`, *gišallu* `משוט`, *sikkānu* `הגה`; *arammu* `*גשר*`; *lurindu* / *lurimû* `רימון`; *qiššû* `קישוא`; *ḫallūru* `אפונים`; *buʾšānu* `סירחון`; *ṣumāmītu* `צימאון`; *sarru* "stack" `*אלומות*`, *rāḫiṣu* `*גדיש*`, *maškanu* `גורן`; *ṣullû* `תחינה`; *puḫru* `אספה`; *pizallurtu* `שממית`, *ṣurārû* `לטאה`, *arrabu* `נמנמן`, *ḫulû* `חדף`, *murašû* `חתול־בר`; *išippu* `כוהן־טיהור`; *muṣlālu* `צהריים`, *līlâtu* `ערב`, *kaṣû* `קרירות`; *aššūtu* `*נישואין*`, *qallatu* `שפחה`; *mekû* `הזניח`; *kunnû* `כיבד`.
Transliterated, meaning unknown: *kizzānītu*, *ḫarbaqānu*, *ḫulmiṭṭu*, *natīpu*, *kaminnu*, *maksindû*, *ḫasḫastu*, *tumānû*, *merdu*; the stones *muššaru*, *pappardilû*, *sangilmud*, *turminû*, SAG.DU, *šadânu*.
### Gate bugs
- `kol_tools.py` FORMULAS, *sukkallu* = `וזיר`: fires on the temple name *é-sal-sukkal* (RIT.i30'). Fixed 2026-12-25.

## Review DLS / DLR
Independent reviewer, 2026-12-25. **Pass 0 was blind for all 338 lines** (235 + 103): the reading was on disk for both units before the points file, `renderings.md` §13, our Hebrew and SEAL's English were opened. SEAL's English was read after the first comparison.

`>` lines changed: **66** in all: fidelity 31, consistency 14, the Hebrew 21; some 45 notes, tags and headings. The three figures sort the changes by kind: fidelity was read entry by entry together with the notes, consistency was checked mostly by script (lemmas, incipits, bullets against lines), and only the Hebrew alone had a full separate reading.

### Notable changes
- SLE.1–2: "you (m.) are asleep / awake" → "she is"; *ṣal-la-a-tu* is the spelling of Zarpānītu asleep in the cella (RIT.i2), and "you (m.)" ends in *-ta* in these songs. SEAL has "you".
- BEA.9: "three fingers" → "a finger, three times" (*3-šú* as *6-šú*, *7-šú* in SLE.2). SEAL has "three fingers".
- WAL.5: past → present-future (*assir*), as its four companions and WAL.11.
- BIR.5: "I will make for you" → "I will make you" (of silver).
- HAR.3: *ṣu-la-ka* (A5) added, "your plea"; the note that A5 writes the god-sign before *Erua* was wrong (SEAL's restoration).
- DOV.1: "throw down, bring down" added from B18.
- TOW.7–8, GAR.4–5: words given twice by the composite now stand once.
- SIN.10: *risnu* unbracketed (whole in A13); `המשרה` read "the job" → `ההשריה`.
- SIN.3: *muḫḫišu* `ראשו` → `עליו?`. RIT.iv36: "2" unbracketed. EQU.7–8: *ana muḫḫi* `בעד` → `על`.
- Heard as another word: `כזר` → `כְּזֵר`, `תוכי` → `תּוֹכִי`, `הביצות` → `הַבִּצּוֹת`, `אורחות` → `אֳרָחוֹת`, `הפנים` → `הפְּנִים`, `הכופר` → `הַכֹּפֶר`, `לשמחות` / `לשפחות` vocalized.
- Stars removed where the word is certain: *rab banê*, *sakrumaš*, *rūʾu*, *rābiṣu*, *ḫīpu*; added at KIN.6, DON.3, 6, 8, 12, EQU.6, BEA.5, 7, PUR.2, SHE.1, GEC.5, 9.
- Parallels removed: Prov 30:20 (SIN.5), Prov 30:28 (GEC.3), Song 2:14 (DOV.2). Changed: Song 3:2 → 3:3 (ZAB.1), Ps 78:65 → Ps 44:24 (BIR.3). Added: Num 5:24 (RIT.ii15), Dan 9:25 (WAL.2), Eccl 9:15 (HAR.7).

### Composite lines corrected after the review (all done in `dll_base.py`, 2026-12-25; KIN.14, HAR.3 and BOA.13 also in the Hebrew)
- TOW.7: ends at *a-gil-li* (A4 i'8'); "šá bēli rēmēnî Marduk" is TOW.8 (RT3 i9' = 7 + 8 on one line).
- DOV.1: `šu-ri-da-a i-da-a šu-rid-[…] šá {d}bēl(en) bābili …` (B18 ii'7').
- HAR.3: ends `ul-tu maš-ka-ni ṣu-la-ka` (A5 i'2').
- GAR.4–5: *al-lak nāru* once (B10 at the end of 4, B12 at the head of 5).
- SIN.10: `ki-i la ri-is-ni … ašlākī`, no `[la]`, no final `[…]` (A13 i'10').
- BOA.13: `ma-lu u sa-par ṭa-bu-tu` (B13 r4'; RT5 *sa-pár*), no gap.
- BEA.9: `3-šú` stands in RT5 (over an erasure), not `[3]`. RIT.iv36: `2 […] 152`, not `[2 …]`, and no gap before the last word.
- KIN.14: B1 le1 keeps `bīta(é?) ep-š[i?` after *ēmuqti*, where the composite has `[…]`.
- Form only: a stray `{` in WAL.6 (`{ma`) and PUR.5 (`{x`).

### Open points
- RIT.ii15, ii34, iii19, iii25: who says *iqabbi*, the rival or the performer; the Hebrew has "she says", the note says it is open.
- SIN.1, RIT.iii9: *tētenepuš* "you do" or "she does".
- HAR.6–7, the "key" to the man's answer, stays our proposal; HAR.6 can also be "he of a man's threshing floor" (SEAL).
- GAR.4–5: *al-lak nāru* "the river's course" (SEAL) or "I go to the river; I have purified you".
- KIN.14 *ṭēmānītu*; KIN.15–16 "teeth" is kept against SEAL's "urine": all copies write *-nn-*.
- Two lemmas in one Hebrew word: *perʾu* and *ḫuṭāru* are both `חוטר` (BOA.9, SHE.6); both have precedents.

## Last reader
2026-12-25: the clean Hebrew read alone first, then the source. `>` lines changed: 17 (DLS 14, DLR 3).
- KIN.7, KIN.8, BOA.3 `אֵלֶּה` (heard as "goddess"); ELL.2–5 `חֲבוּרָתוֹ` (heard as "his wound"); SHR.9 `שַׂמְתְּ` (heard as "that died"); KIN.14–16 `אוֹתָךְ`, as in every other line to a woman.
- DOV.1, RIT.ii7, RIT.ii31 `הַשְׁלִיכוּ`: an imperative, heard as a past.
- DON.5 `נעמד לי` (modern sexual slang) → `נעצר לי`: *izuzzu* "come to a stand", a split by sense. DOV.2 `היכן ש` → `במקום אשר` (*ašar*, as in Father and Son viii11').
- RIT.ii21 `לנצח?!` → `*לנצח*!`: the reviewer's change undone, since `?!` reads as an outraged question; the bullet says that the reading is uncertain.
- Headings: BEA `שביערה` → `שביער שלה`; GEC `במעבורת` → `במעבר`, the line's word.
- New footnotes: TOW.3 (Araḫtu), BEA.7 (Mušḫuššu), RIT.ii17 (kurgarrû, assinnu), RIT.iii5 (Akītu), RIT.iii24 ("loosening the head").
- Prose: the intro said that all the songs open with "games of Marduk" (it is KIN.2); "joke" cut from the head of the songs; the first DLR key finding said that every day closes with the full formula (day 3 has only "at noon" preserved).
- The reviewer's other 66 changes stand; KIN.14–16, ELL.5, DOV.1 and RIT.ii7 only gained vowel points.
