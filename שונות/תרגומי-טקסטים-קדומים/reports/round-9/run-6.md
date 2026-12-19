# Round 9, run 6 – Aramaic: the Words of Ahiqar and the Elephantine archives (report)

Session `Round9/Run6: Aramaic – Ahiqar and Elephantine`, branch `translation-round-9-run-6`, 2026-12-18/19, range A
(one agent at a time). Plan row: `translation-program.md`, Round 9 run 6 (LE2; candidates levant-arabia-01, -07).

## Done
- **The new corpus `ארמית-מיב/`** – the folder's first Aramaic: `corpus.md`, `renderings.md` (grammar mapping, names,
  formulas, key terms, gates), `translator-brief--aramaic.md`, `parallels-index.md` (≈ 275 rows), the tool
  `aramaic_tools.py`, three projects, print stubs `הדפסה/ארמית-מיב/1–3`.
- **608 lines translated, all independently reviewed:**
  - `1-דברי-אחיקר/` – the Words of Ahiqar whole (TAD C1.1): Cowley lines 1–223 (181–183 lost) + the fragments
    197*–200*, 224 entries; the story (1–78) and the sayings (79–223) by column.
  - `2-ארכיון-מבטחיה/` – the archive of Mibtaḥiah, ten deeds (TAD B2.1–4, 6–11 = Cowley 5, 6, 8, 9, 15, 13, 14, 20,
    25, 28), 232 lines, each with an intro.
  - `3-מכתבי-הקהילה/` – the community letters (TAD A4.1–5, 7–10 = Cowley 21, 37, 38, 56, 27, 30, 31, 32, 33), 152
    lines; C31 aligned with C30 wherever the Aramaic agrees.
- **Base:** Cowley 1923 (PD), transcribed by the translators from the page images into
  `sources/Cowley-1923--Aramaic-Papyri/*.tsv` (committed); DEAPS (Moore 2026, no licence) downloaded as record pages
  (`sources/DEAPS/`, git-ignored, recipes + manifest) and shown beside every line.
- **New tools:** `ארמית-מיב/aramaic_tools.py`, `tools/deaps2md.py`, `tools/archive_page.py` (`tools.md`).
- Agents: translator A (Ahiqar, two parts), translator B (deeds, then letters), reviewer 1 (Ahiqar: 35 lines changed),
  reviewer 2 (documents: 131 lines changed, ≈ 90 of them brackets inside words).

## Verification
- `aramaic_tools.py verify --strict` (all 20 keys): **0 problems**; `selftest`: 0 failures.
- `tools/check_bible_quotes.py ארמית-מיב/*/*.rtl.md`: **0 problems**.
- Every base line checked against DEAPS by the translators (`data`); the reviewers diffed the formulas by script (41
  deed and 35 letter phrase pairs agree) and built a lemma → Hebrew map across the three projects.
- Not done: no page image was re-read by the reviewers (the transcription rests on the translators' check against
  DEAPS). The new `translation.rtl.md` files have no layout module yet (a layout session's task).

## Key findings
**The ancient mind.** A Judean garrison on the Nile, in its own words: a community that greets "may the gods seek your
welfare", lets its daughters swear by the Egyptian goddess Sati in a property suit, marries a woman to an Egyptian
under a contract that lets either spouse stand up in the congregation and say "I hate", writes to Jerusalem and to
Samaria alike, and mourns its destroyed temple in sackcloth and fasting, "our wives like widows". Its classic, Ahiqar,
is a court tale of a sage betrayed by the nephew he raised and saved by the officer he once spared, and a wisdom of
the guarded mouth, the king's word "like a flame", and the rod that does not kill the son.

**Bible parallels the apparatus records** (`parallels-index.md`):
- Ahiqar 98 `מכל משמר נצור פיך` = Prov 4:23 word for word, "mouth" for "heart" [divergence]; the rod sayings 81–82 =
  Prov 13:24 and 23:13, with `חטר` where Proverbs has `שבט`; 188 = Prov 27:7; 139 `בר בטני` = Prov 31:2; 207 = Jer
  9:22; the hidden sage fed "bread and water" (48, 72) = 1 Kgs 18:4.
- **Parallels that rest on restorations** (marked line by line): Dan 3:19 (Ahiqar 32) and "righteous" (43) are Cowley's;
  "chief cupbearer" (60; Tob 1:22, 2 Kgs 18:17) is Moore's; the Passover letter's "Passover", "unleavened bread" and
  "let it not be seen" are Cowley's – the papyrus keeps the dates 15–21, purity, "do not drink", "bring into your
  chambers and seal".
- The marriage formula (C15) is the positive of Hos 2:4; the divorce verb is Deut 24:3's `שנא`; C20's deposit clause has
  Lev 5:23's three terms; `כנותה דיניא` (C6) = Ezra 4:9; `כוין פתיחן` (C25) = Dan 6:11.
- The temple petition (C30) tells the destruction in 2 Kgs 25's terms (burnt with fire; the gold and silver basins
  taken) and asks for rebuilding "in its place as formerly" (Ezra 5:15); `צדקה תהיה לך` = Deut 24:13; Yohanan the high priest
  = Neh 12:22, Sanballat (whose sons are addressed) = Neh 2:10. The memorandum (C32) drops the burnt offering, and the leaders'
  offer (C33) renounces sheep, oxen and goats – a finding against Ezra 6–7's decrees.

## Decisions taken (minor, by me)
- Scope: the Ananiah–Tamet archive (TAD B3, 13 docs) dropped – its only edition (Kraeling 1953) is lending-only and
  DEAPS has no licence; B2.5 (Cowley 48, a 5-line fragment) dropped; A4.6 (not in Cowley) dropped; the letters kept as
  one dossier (8% heavy lines; the Passover letter alone 30%, kept because the plan names it); C56 kept although Cowley
  has only 4 of TAD A4.4's 10 lines (the rest described in notes).
- Base = Cowley, numbering = Cowley's; a line translated by Moore's modern reading is tagged `{TAD}` (Ahiqar 96, 120;
  C15 6–7, 31; C13 4; C30 10).
- Renderings: `תרע` `שער` / `בב` `פתח` (the cognate rule); *šyzb* `חילץ` (`הציל` is *nṣl*'s); *ḥwh* `חיווה` in all
  three projects; `בר` → `בן` always; `דכי` `זך` (cognate); *ʾgwr* `מקדש` (gated; `היכל` *hykl*'s); the greeting
  keeps the Aramaic word order (`שלום X – … ישאל`); recorded sense splits (`ארח` `אורח` / `דרך`, *šbq*, *lhn*).

## Questions for the user
None that block. For the lead's harmonization: Aramaic *ḥṭr* = `חֹטֶר` [cognate] against Akk. *perʾu* `חֹטֶר` (2026-11-15).

## Problems and skipped items
- No quota stop (range A, GO at every gate).
- The survey's size (943 lines) included the Ananiah archive, which has no open base (above): 608 lines done.
- Translator A drafted Ahiqar's story vocalized against the ★ rule and converted it by script; both it and the reviewer
  swept for defective spellings. Translators printed Moore's English before drafting parts of Ahiqar (their reading of
  the Aramaic came first, from transcribing).
- Open small points (in the projects' review sections): Ahiqar 61 (a restored `זכי` untranslated), 97 (`כזי` `כי`), 4
  (a `( )` addition), 109 (gnomic perfects as participles); C15 16's supralinear line left `(…)`; C13 12, 17 an
  omission marked `( )` rather than `⟨⟩`.
- Tool notes: `archive_page.py --w` cannot exceed the scan's width; `verify` treats a `>` line opening with `…` as
  undrafted (lines opening on a lacuna are written `[…]`).

## Cross-corpus splits left for the lead
- *ḥṭr* (Aramaic) / *perʾu* (Akkadian) both `חֹטֶר`: the Aramaic is the cognate.
- `עִזְקָה` for *ʿzqh* (Mishnaic cognate) beside the Egyptian loanword `חוֹתָם` (ḫtm).
- Aramaic *ʿdy* (pre-set `עֲדֵי` by the inscriptions corpus) did not occur in these texts.
