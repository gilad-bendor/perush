# Round 9, run 2 – Ur III kingship: the long Šulgi hymns, the Death of Ur-Namma, the Sumerian King List whole (with the Rulers of Lagaš)

Session `Round9/Run2: Ur III kingship` (a child of the Round 9 orchestrator), branch `translation-round-9-run-2`.
Worked 2026-11-15 22:30 – 2026-11-16 ≈ 01:00 UTC (range B) and 2026-12-18 14:29 – ≈ 17:30 UTC (range A).

## Done
Three new projects of the legends-of-kings corpus (`אגדות-מלכים/`), **2,256 entries**, all drafted, each by a translator
with three passes, then independently reviewed (four reviewers), all built (`translation.rtl.md`), with print stubs:

| Project | Texts (key, entries) | Base |
|---|---|---|
| `12-מזמורי-שולגי/` | Šulgi B (SHB, 385), Šulgi C (SHC, 253), Šulgi D (SHD, 262), Šulgi E (SHE, 221), Šulgi X (SHX, 155) | ETCSL 2.4.2.02–05, 2.4.2.24; ORACC Q000396–399, Q000416 |
| `13-מות-אור-נמה/` | the Death of Ur-Namma (UN, 396: the Nibru version 1–242 with A, B; the Susa version S.A1 … S.D…) | ETCSL 2.4.1.1; ORACC Q000386 |
| `14-רשימת-המלכים-השומרית/` | the Sumerian King List whole (KL, 435: 1–431, the pluses, the single-manuscript lines A–D) and the Rulers of Lagaš (RL, 155) | ETCSL 2.1.1, 2.1.2; ORACC Q000371–372 |

The King List and the Rulers of Lagaš **complete** texts first excerpted in the flood references
(`סיפורי-המבול-המסופוטמיים/6-אזכורי-המבול/` §1 = KL 1–47, §4 = RL 1–31, 99–108, 117–124): the excerpts were copied into
the skeletons with their apparatus, revised by the later rules, and the revisions applied to both copies (KL 1, 43; RL
12, 20, 24, 99, 100, 102, 103, 104, 107, 108, 118 – also in the flood references' `translation.rtl.md`); `ur3_tools.py
verify KL|RL` keeps them identical.

Files per project: `annotated-<KEY>.rtl.md`, `translation--intro-<KEY>.rtl.md`, `translation--intro.rtl.md`,
`translation.rtl.md` (generated), `project.md`, the parts' `project--<PART>.md` (progress, parallels table, findings,
decisions, proposals, the reviews). Corpus files: `corpus.md` (the projects), `renderings.md` §14 (fixed before
drafting; §14.7 the merges and the coordinator's rulings), `translator-brief--ur3.md`, `reviewer-brief--ur3.md`,
`build_parallels_index.py` (projects 12–14; `parallels-index.md` regenerated, 1,033 rows), the new tool **`ur3_tools.py`**
(built on `../קנון-בית-הטבלה/canon_tools.py`, which got a small hook, `VOC_EXEMPT`). Sources: ETCSL and ORACC folders
for the six new compositions and ORACC for KL / RL (`sources/ETCSL/2.4.1.1--…`, `2.4.2.0[2-5]--…`, `2.4.2.24--…`;
`sources/ORACC/epsd2-literary--Q0003{71,72,86,96–99}…`, `…Q000416…`), from the local OTA and ORACC zips; READMEs written.
Print stubs: `הדפסה/אגדות-מלכים/12-…`, `13-…`, `14-…`.

Parts: KL1, RL1 (translator A); SH1, SH2 (translator B); SH3 (translator B′, after the quota stop); UN1 (translator C);
reviews R1 (SHB, SHC), R2 (SHD, SHE, SHX), R3 (UN), R4 (KL, RL).

## Verification
- `python3 -I -B אגדות-מלכים/ur3_tools.py verify <KEY> --strict` for SHB SHC SHD SHE SHX UN KL RL: **all OK**; the KL and
  RL excerpt checks against the flood references: **OK**. Remaining notes are intended "same source, different Hebrew"
  pairs (SHD 230 / 346: the vow's restored `[פיזרתי]` and the fulfilment's `פיזר`; UN's gift formula `בהיכלו` /
  `בהיכלה` for a god / a goddess; KL 334 `מלכותו`, KL 362 `{20}`).
- `ur3_tools.py build` – three `translation.rtl.md`, each verified equal to the `>` lines.
- `python3 -I -B קנון-בית-הטבלה/canon_tools.py verify all` – 12 / 12 OK after the hook.
- `python3 -I tools/check_bible_quotes.py` on every file of projects 12–14, the corpus files and the intros: **0
  problems**. Every quoted verse was printed first by the translators and reviewers.
- R4 checked every number of the King List against ETCSL by script (digits, `+ X`, brackets, `{N}`, the *šu-ši*
  conversions): all equal.
- The four reviews changed: SHB 6 lines, SHC 32 (+3 apparatus), SHD 46, SHE 17, SHX 8, UN 21 (+5 apparatus), KL 8, RL 9 –
  mostly brackets (empty `[ ]` for lost text → `[…]`; restored stems), then tense / mood, and in SHE–SHX consistency
  with SHB–SHD (the second translator had drifted).

## Key findings
**What the texts show of the ancient mind.**
- **Kingship as a single line passed from city to city** (KL): "after kingship descended from heaven" – before the flood
  a city "fell"; after it every city "was struck with weapons" (`X בנשק הוכתה,`; ETCSL's "defeated" drops the weapon); a
  Sippar copy says instead "its term (*bala*) was changed". Ku-Baba the tavern-keeper "was king" with every formula of a
  full dynasty; "who was king? who was not king?" (KL 284) for an anarchy; humble origins (shepherd, fisherman, smith,
  cupbearer) and a few biographical notes (Etana who went up to heaven, Gilgameš whose father was a phantom, the
  founders who "built" their city) inside a ledger of numbers.
- **The Rulers of Lagaš answer the King List from the city it leaves out**: the same flood line, then a mankind without
  hoe, basket or canals, waiting for rain, until a god gives them tools (50–56 reverse 11–13, 22–25 in the same words);
  rulers measured by the canals they dug and their personal god; it begins "when there was no writing" and ends
  "written in the school – Nisaba be praised!".
- **The king in his own voice** (the Šulgi hymns): the runner, the scholar who knows the scribal art, music and the
  languages, the omen-reader, the judge, the warrior; and above all **a poetry that plans its own survival**: Šulgi B
  and E list their song genres, who composed them and where they are kept ("two houses of Nisaba's wisdom"), swear by
  the gods that the royal inscriptions hold no lie (SHB 320–336 – inside a poem of boundless boasting), and curse
  whoever erases the king's name from the songs (SHE: barley at ≈ 600 times its price, "crime as the city's judge");
  the songs are written "like the stars of heaven", and the singer comes to the scribe (SHE 249, against ETCSL).
  Death enters the praise twice (SHB 180, 281–282) and the answer is the song. Šulgi D: a vow before battle (211–234)
  fulfilled in the same words after it (331–348); Enki does *not* come out of the Abzu – he raises one eye and the
  mountain falls (312–313, *bara-*). Šulgi X: a voyage of four fates (Inana in the women's dialect, Utu, Ninazu, Nanna);
  Inana's love song ends in a fate – kingship over the lands –, not a blessing.
- **A king's own death** (UN): the founder abandoned on the battlefield "like a broken jar", his gifts to each god of the
  netherworld suited to the god (Ereškigal receives Inana's *pala* robe, the one taken from Inana at the seventh gate),
  his seat as a judge beside Gilgameš, and his complaint against the gods from below – "no god stood in my place … what
  reached my hand?" (156–163) – a righteous-sufferer voice; the narrator himself says the gods changed their word
  (8–9). The Susa version keeps the story with its own variants (S.B11 preserves line 72 whole: `נהפך`, not "crossed").

**The Bible in the apparatus** (all recorded with the echo tags; for these Sumerian texts a shared motif unless said
otherwise):
- KL: Gen 10:10 – two of Nimrod's four cities (Erech, Akkad) are capitals of the list, and the list has no `ממלכה` of its
  own (gated); the shrinking reigns ↔ Gen 5, 11; the reign formula ↔ the Kings' `וַיִּמְלֹךְ … שָׁנָה`; Tirigan's 40 days ↔
  Zimri's 7 (1 Kgs 16:15); Ku-Baba ↔ Athaliah (who has no formula); RL: Gen 9:20 (Noah begins farming himself) and Gen
  3:23 (farming as punishment) against farming as a god's gift.
- Šulgi: the king's run (1 Kgs 18:46); Solomon's wisdom (1 Kgs 5:9–14); the refrain "let me magnify what I did" ↔ `הִגְדַּלְתִּי
  מַעֲשָׂי` (Qoh 2:4), with fields, trees and water-works following in both; the liver omen before war (SHB 148 ↔ Ezek 21:26)
  and the nose-rope (SHB 201 ↔ 2 Kgs 19:28) – contacts through Mesopotamian practice, not only shared motifs; Ps 72:4 (the
  king who shields the weak); SHX: "wall … door" ↔ Song 8:9–10, kohl `פּוּךְ` [cognate], Ps 45 [divergence]. About ten
  false echoes of ETCSL's English corrected ("righteousness", "blessed", "begotten", "violence" not `חמס` …).
- UN: Deut 20:5–7, 28:30 (the unfinished house, the wife not taken); Jer 22:28 (the unwanted vessel and the land they do
  not know, both of UN's images in one verse); Isa 14:9–20 (the kings of the netherworld greet the dead king); Josiah's
  death in battle; Dumuzid / `תַּמּוּז` [cognate] as a name, [absent] as a motif. `שְׁאוֹל` never in a line.

## Decisions taken (minor, by the coordinator; all recorded in `אגדות-מלכים/renderings.md` §14.7)
- Gilgameš `גִּלְגָּמֶשׁ` (the Sumerian poems' form), Etana `אֵתָנָה` (also in the flood references' notes), Subir `שׁוּבִּיר`
  (the canon), Nergal `נֵרְגַּל`, Ninsumun `נִינְסוּמוּן` in these Sumerian texts; *mitum* `מִתּוּם` in every text of the run
  (`אַלָּה` is the prophecies' *narʾantu*).
- The canon's renderings bind the Šulgi hymns whole; the Psalm gates apply to every key (fixed in the tool at the UN
  merge); weapons and road words by source word (*šukur* `חנית`, *ĝiš-gid₂-da* `רומח`, *tun₃* `קרדום`, *dur₁₀* `כשיל`;
  *ḫar-ra-an* `אורח`, *kaskal* `דרך`); the drums as the canon (`תוף־השֶׁם`, `תוף־האָלָה`).
- One bracket rule for the run: a restored ending (or *-me-en*) alone → no bracket; a restored verb stem → the Hebrew
  verb bracketed; a compound verb with only its nominal half restored → only that word; a half-restored noun bracketed
  only when no root syllable survives; an empty lacuna is `[…]`.
- The `{N}` mark in the King List for a number taken from another manuscript than ETCSL's lead (the intro explains it).
- Gate licences and exemptions in `ur3_tools.py` (names, not meanings): Meš-Ane-pada (`פדה`), Būr-Suen and the verb `שבר`
  (`בור`), the canal *gana₂-ḫi-li-an-na* (`גן`), `מָגֵן` "shield" (`גן`), `הַבְּדִיל` "the tin" (`הבדיל`), *šim* (`קטורת`),
  `הרטיט` (`טיט`), `כפר־בר` (`כפר`), Meš-ḫe (`משחה`); a line of ≤ 4 words may be vocalized whole (names).
- §14.5 corrected: Šulgi X has no Gilgameš and no marriage; the plan's "look for" had it wrong.
- ETCSL's untranslated stretches of Šulgi C (182 entries) are our own reading from the morphology, cautious and marked.

## Questions for the user
None that only the user can answer.

## Problems and skipped items
- **Quota stop:** the 5-hour limit was hit (HTTP 429, "resets 3am UTC") at about 01:00 UTC on 2026-11-16, during SH3
  (Šulgi E + X), before any SH3 line was written; it was the run's own agent (translator B), not overage. The session then
  stayed idle: a VM restart woke it on 2026-12-14, outside the ranges, and it sent the parent `RUN PAUSED`; the parent
  resumed it on 2026-12-18 (range A). **The stopped translator could not be resumed** after the VM restarts ("this
  session no longer has the saved settings of agent …"): a new translator took SH3 over from its predecessor's proposals
  and `lexmap`; reviewer R2 then aligned 21 of its lines with SHB–SHD and the canon.
- **The gate on resuming:** `get_session` gave no `rate_limit_info` at first (a fresh session), so the script said
  "WAIT … unknown"; the run went on because the parent had run the gate and resumed it, and the next `get_session`
  reported `allowed`, after which every gate said GO.
- **Open readings, left as drafted and flagged** (`project--UN1.md` Review R3): *ba-ra-* read as a negation in UN 180,
  210 but as the plain prefix chain in 6–7, 18, 182; UN 194 *ḫe₂-* + *ḫamṭu* read as a wish; KL `PN, בן Y` (no comma) vs
  RL `PN, בן Y,` – punctuation only; KL 353A Šumer unbracketed (only *ki* survives).
- `lexmap` does not read the KL / RL analysis bullets (not in the `("…")` form); R4 checked lemma ↔ Hebrew by its own
  script.
- **Layout:** the three new translations have no layout module yet (they print by the folder's default rule); the flood
  references' `translation.rtl.md` changed in 13 lines without a change in their number, so its layout's `SOURCE_MD5` is
  obsolete – a layout session's work.
- Not done: the Victory of Utu-ḫeĝal (2.1.6) as an appendix to the King List (optional in the survey); the 15 short Šulgi
  hymns (mostly damaged; optional).

## Cross-corpus splits left for the lead
- *nam-lugal*: `מלוכה` in KL (the flood references) / `מלכות` in the hymns (the canon) – kept by text.
- *šukur*: `חנית` (the Šulgi hymns, beside *ĝiš-gid₂-da* `רומח`) / `רומח` (the proverbs).
- *mitum*: `מִתּוּם` (this run) / `מֵפִיץ` (the Lament for Ur).
- Ninsumun: `נִינְסוּמוּן` (the Sumerian texts: the canon, this run) / `נִינְסוּן` (the Akkadian epic, the Bilgameš poems).
- *unken* `כינוס` (this run) beside Akk. *puḫrum* `אספה`.
- Etana `אֵתָנָה` now also in the flood references' notes (§1 47, §5 9).
- Inherited collisions noted by translator B: *ra* / *sag₃* both `הכה`, *tud* / *ugu* both `ילד` (the canon); *tillug* /
  *am-si* both `פיל`, *uš₂* / *u₃-mun* both `דם`, *ki-ur₃* / *šubtum* both `מאורה` (kept by sense in this run).
