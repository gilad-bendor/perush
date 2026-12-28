# Round 15 – the lead's finalization: plan (grows with each run)

The general brief is `reports/round-9/harmonization-brief.md` with §2 of `reports/round-14/finalization-plan.md`. A batch agent never runs git; the lead commits each batch by path. Two jobs per batch: (a) the reader of the lines that nobody independent has read since their last change, and of introductions, footnotes and key findings, these first; (b) the splits. The lead's rulings are drafts: argue.

## Batch H – Hittite (`run-5.md`)
Corpora: `טקסים-חתיים/`, and the older Hittite texts that a split reaches (`חוקים-ובריתות/`, `מיתוסים-חתיים-וחוריים/`, `תפילות-חתיות/`, `כתבי-המלכים-החתיים/`).
- Reader: the lines listed in the report, "Lines nobody read …", the fourteen changed lines of older texts, the footnotes and the prose of projects 6–9.
- Splits, the lead's leanings: *penna-* of animals `נהג` everywhere (`הסיע` is heard as driving a car); *ambašši-* one form, the transcription; {GIŠ}*pattar* `סל`; *kurtali-* `סלסלה`; *ḫarziyalla-*: read HE again; `הָאָח` with a footnote in the Temple Instructions, Telipinu's companions too. DÍLIM.GAL, *dammeli-*, *ḫarganu-*: keep.
- **The re-parse of the older HPM editions** (done by script on 2026-12-26 into `/tmp/claude-0/s/338044940488/scratchpad/hpm-new/<edition>/`; the log beside it, `reparse.log`). 228 clauses differ from ours only by glued footnote numbers. The rest:
  - **missing altogether from ours:** CTH 416, clauses 250 (*t(a)=uš=(š)ta šarā tumēni*) and 285 (*[(nu natta) pa]imi*): two clauses of a finished text (RC); CTH 324.4 § 4' 17; CTH 345.I.3.1 § 14'''' 150 (an empty line);
  - composites that were empty in ours and are not: CTH 372 151, 378.4 61, 381 1 (see whether our line was translated from a manuscript, and whether it still stands beside the composite);
  - CTH 391.1 126, 346.9 24, HL 291.2 41: small.
- The manuscripts' rows and the German translations differ in many clauses more: see by a sample what changed (a note's number, a dropped Luwian row, a translation that stood at a neighbour's number), and whether any note of ours rests on a wrong one.

## Batch G – Greek (`run-6.md`)
Corpus: `הסיודוס/`.
- Reader: the last reader's 144 lines (`הסיודוס/review-last-reading--hymns.md`, "Changed labels"), HR 157, the eleven vocalized lines of TH, WD, SH; the 13 footnotes; the introductions, headings and key findings of projects 4–8, these first. The פירוק outside Demeter is automatic: where a line you read has a wrong case or gender there, mend it.
- Splits, the lead's leanings: ἄγε / ἄγετε `אבל הָבָה` in the Shield too, if its lines bear it; μῆνις one word, `חרון` (SH 21); ἔπεα πτερόεντα plene `במילים מכונפות` everywhere; διαμπερές by sense (TH 402: read the line). ὕμνος, χλωρός, μινύθω, νηός: keep.

## State (2026-12-26, 10:34 UTC)
Batches G and H are done, accepted and committed (`harmonization-batch-G.md`, `-H.md`). Left, after runs 1, 2 and 4: their batches; a new reader for H's 44 split lines and for G's lines beside the list; then the round's texts:
- guidelines §6.7, one harmonization row: Greek ἄγε `אבל הָבָה`, μῆνις `חרון`, ἔπεα πτερόεντα `במילים מכונפות`, διαμπερές `עד תום` (TH 402); `שָׂם`, `אוֹמַר`, `הָעֲרֵבָה` vocalized in the Greek corpus. Hittite *penna-* / *unna-* of animals `נהג`, *ambašši-* `אַמְבַּשִּׁי`, *pattar* `סל`, *kurtali-* `סלסלה`, *ḫarziyalla-* `לטאה?`; the hearth `הָאָח`, vocalized;
- guidelines §5.2, a finalization block: compare a converter's old output with its new one for every older edition when it is mended (two clauses of a finished text had been missing since Round 11); a mended tool may have a second fault: hold a sample against the page;
- a later pass: bare `שם` ("put" / "there") and `אומר` ("I will say" / "says") in the other corpora.

## Batch L – Luwian (`run-1.md`)
Corpus: `כתבי-כרכמיש-ושכנותיה/`, and Zarpiya (ZR) in `טקסים-חתיים/` project 9.
- Reader, prose first: the introductions, the 67 footnotes and the key findings; then the last reader's 65 lines (`review-last-reading.md`, "Every changed label"), KT 39, YB 8, 9, LF 28, and the coordinator's lines that nobody held against the Luwian again (the list in the report). Notes that rest on the literature alone (Mopsus, Que, "Adanawa"): find an open source or cut them.
- Splits: all kept, as proposed. ZR's nine Luwian lines against this corpus's lemmas.
- H's 44 split lines (batch H's report) may be read by the same new reader.

## Batch C – Chinese (`run-2.md`, later `run-3.md`)
Corpora: `שירי-הדרום-של-סין/`, `סין-של-תקופת-הברונזה/`, and the Zhuangzi's.
- **First: the readings from memory**, TW 55, 125, 217–240 (names of the Shang ancestors). Look for an open modern source (Wikipedia in Chinese or English on 王亥, 王恆, 上甲微 and the Tianwen; Wang Guowei's study of the Shang ancestors, 1917, is in the public domain; zh.wikisource). A line whose reading is found gets the source in its note; one that is not found goes back to Wang Yi, with the modern reading named as unverified.
- Reader, prose first: introductions, 36 footnotes, key findings; then the last reader's 48 lines, this time beside the Chinese, and JG 4.2, TW 264, 339.
- Splits: as proposed; 靈 and 德 across the three corpora when the Zhuangzi is done.

## Batch N – Greek law and the tablets (`run-4.md`)
Corpus: `חוק-ומוות-ביוון/`; Hesiod and the hymns only where a split reaches them.
- Reader, prose first: introductions, headings, the 30 new or rewritten footnotes, key findings, `corpus.md` ("No text here met Israel"); `renderings.md` against the lines (the last reader said that 16 rows were behind). Then the last reader's 116 lines against the Greek (`review-last-reading.md`, "Every changed label").
- Splits: ἁγνός / καθαρός / εὐαγής compared once with Hesiod and the hymns; the rest as proposed.
- **Also for L's reader:** the lines that the batches themselves changed and nobody independent has read: H's 44 split lines and RC 249–250, 284–285, PP 4:61 (`harmonization-batch-H.md`), G's lines beside its list (`-G.md`), N's 14 (`-N.md`), C's five (`-C.md`).

## For the round's texts (additions)
- §6.7: ἁγνός `זך` / καθαρός `טהור` / εὐαγής `נקי` in every Greek text; the trap `לְאַחֵר` ("to another"); §5.2: a reading recalled from memory gets a source or goes back; a lexicon with one parse per spelling fails where a form has two uses (`form@UNIT`).
- A later pass: bare `לאחר` "to another" in some five lines of the other corpora.
- §6.7: *tarrawanni-* `ישר`, an adjective, no title; the traps `קֶרֶב` ("battle"), `לַבָּא` ("to come").

## Batch C2 – the Zhuangzi (`run-3.md`)
Corpora: `חכמי-סין-העתיקה/`; `סין-של-תקופת-הברונזה/` and `שירי-הדרום-של-סין/` where a split reaches them.
- Reader, prose first: introductions, headings, the 20 new or changed footnotes (against the commentaries), key findings; then the last reader's 52 lines, the coordinator's after him, and the coordinator's after each reviewer (lists in the report), beside the Chinese. The ones that change the sense first: ZZ5 56, 62, 239.
- Splits: 功 `הישג` in the Zhouyi too, if its lines bear it (`מפעל` is heard "factory"); 德 and 天 as they are. The rest as proposed.

## Batch E – the Edda (`run-7.md`): when it is done
