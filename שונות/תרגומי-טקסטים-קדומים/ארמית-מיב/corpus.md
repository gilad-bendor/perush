# ארמית מיב – Imperial Aramaic from Elephantine: Ahiqar and the archives (corpus)

The folder's first Aramaic corpus (Round 9 run 6, 2026-12-19; `translation-program.md` Round 9 run 6, candidates
levant-arabia-01 and -07). The texts come from one place and one century: the island of Yeb (Elephantine) at the First
Cataract, where a garrison of Judeans ("the Judean force") served the Persian king in the fifth century BCE, beside
Arameans, Egyptians and Persians. Their language was the empire's Aramaic.

| # | Project | Texts | Base | Lines |
|---|---|---|---|---|
| 1 | `1-דברי-אחיקר/` | **The Words of Ahiqar** (TAD C1.1, the upper text of the palimpsest, c. 475 BCE): the story of the Assyrian sage betrayed by his adopted nephew, and about 100 sayings | Cowley 1923 pp. 212–220 (PD; our transcription from the page images) | Cowley 1–223 |
| 2 | `2-ארכיון-מבטחיה/` | **The archive of Mibtaḥiah** (TAD B2.1–4, 6–11; 471–410 BCE): ten deeds of one Judean woman's family – a wall, a house given to a daughter, a marriage with a divorce clause, oaths, withdrawals, the division of slaves | Cowley nos. 5, 6, 8, 9, 15, 13, 14, 20, 25, 28 | (see `aramaic_tools.py units`) |
| 3 | `3-מכתבי-הקהילה/` | **The community's letters** (TAD A4.1–5, 7–10; 419–c. 405 BCE): the Passover letter, the troubles with the priests of Khnum, the petition to Bagohi after the temple of YHW was destroyed (two drafts), the memorandum allowing its rebuilding, the leaders' offer | Cowley nos. 21, 37, 38, 56, 27, 30, 31, 32, 33 | |

**Left out, with the reasons** (STATUS §6 rules): the Ananiah–Tamet archive (TAD B3, the Brooklyn papyri): its only
edition, Kraeling 1953, is lending-only on archive.org and DEAPS states no licence – no open base
(`../sources/_records-only--Elephantine/`); TAD B2.5 (Cowley 48): a 5-line fragment, 40% lost; TAD A4.6: not in Cowley
(a later find; DEAPS only). The communal letters are taken as one dossier: 157 lines, 8% heavily damaged, although the
Passover letter alone (10 lines, 3 heavy) would fail the rule for a single text (guidelines §1: "a corpus of
well-preserved texts that make one whole").

**Tool:** `aramaic_tools.py` (keys AH, C5 … C33; `units`, `skeleton`, `fill`, `data`, `tr`, `grep`, `verify`, `build`,
`selftest`). **Renderings:** `renderings.md`. **Brief:** `translator-brief--aramaic.md`.

## Reading order
Ahiqar first (the Aramaic-speaking world's own classic, copied for 1,500 years), then the Mibtaḥiah deeds in date
order, then the letters (the temple's destruction in 410 BCE, the petition of 407, the memorandum).

## Key findings (Round 9 run 6; details in the projects' notes and `parallels-index.md`)
- **Ahiqar's sayings share Proverbs' sentences, not only its themes:** line 98 `מכל משמר נצור פיך` is Prov 4:23
  word for word with "mouth" for "heart"; the rod sayings (81–82) are Prov 13:24 and 23:13 – with `חטר` where Proverbs has
  `שבט`; also Prov 27:7 (188), Prov 31:2 `בר בטני` (139), Jer 9:22 (207). The story's Bible-like phrases rest on
  restorations: Dan 3:19 (32) and "righteous" (43) are Cowley's, "chief cupbearer" (60; Tob 1:22, 2 Kgs 18:17) is Moore's.
  Nabusumiskun feeds the hidden sage "bread and water" (48, 72) as Obadiah does in 1 Kgs 18:4.
- **The Mibtaḥiah deeds:** the marriage formula `הי אנתתי ואנה בעלה` is the positive of Hos 2:4; either spouse may stand
  in the congregation and say "I hate" (Deut 24:3's verb), and the wife leaves with her dowry; C20's deposit clause has
  Lev 5:23's three terms; `כנותה דיניא` (C6) = Ezra 4:9; the family swears by YHW and by the Egyptian goddess Sati; the
  judge of their suits is Vidranga, who later let the temple be destroyed.
- **The letters:** the Passover letter's Passover words are nearly all Cowley's restorations – the papyrus keeps the
  dates 15–21, purity, "do not drink", "bring into your chambers and seal"; the petition (C30) tells the temple's end in
  2 Kgs 25's terms and asks for its rebuilding in Ezra 5:15's words; the memorandum (C32) silently drops the burnt
  offering, and the leaders' offer (C33) renounces sheep, oxen and goats; the two drafts differ (C31 names the bribe).
- **The ancient mind:** a Judean community that greets with "may the gods seek your welfare", swears by Egyptian gods
  in court, writes to Jerusalem and Samaria alike, and mourns its temple in sackcloth, fasting, the wives "like
  widows"; a sage whose wisdom is the guarded mouth, the king's word "like a flame".
