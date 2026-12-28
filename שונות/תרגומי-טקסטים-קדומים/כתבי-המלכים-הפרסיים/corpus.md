# The writings of the Persian kings (`כתבי-המלכים-הפרסיים/`)

The folder's first Old Persian: the inscriptions of Darius I, Xerxes and two later kings, 522–about 360 BCE, from the rock of Behistun, Persepolis, Naqš-i-Rustam, Susa, the canal in Egypt, Van and Ecbatana. These are the kings of Ezra, Esther, Haggai and Zechariah, in their own words. Begun in Round 16 run 3 (OP1), 2026-12-28.

| Project | KEYs | What | Units |
|---|---|---|---|
| `1-כתובת-ביסותון/` | DB (Behistun, 76 §§, whole), DC (the captions b–k) | how Darius became king: the magus, nineteen battles, nine kings, the Lie | 482 + 19 |
| `2-כתובות-דריוש/` | NA (DNa), NB (DNb), NC (DNc–d), NE (DNe), PD (DPd), PE (DPe), PH (DPh = DH), SE (DSe), SF (DSf), SA (DSab), ZC (DZc) | his tomb, his terrace, the palace at Susa, his statue, the canal | 27 + 34 + 2 + 3 + 12 + 9 + 7 + 23 + 40 + 9 + 11 |
| `3-כתובות-אחשורוש/` | XA (XPa), XF (XPf), XH (XPh), XL (XPl), XV | the gate, the choice of the heir, the daivas, the king's qualities, Van | 11 + 23 + 30 + 30 + 10 |
| `4-המלכים-האחרונים/` | DH (D²Ha), AS (A²Sa) | Darius II, Artaxerxes II | 9 + 7 |

**798 units** (595 distinct), some 5,700 Persian words. The unit is a clause or a short sentence, cut by us inside the §§ of the editions.

## The choice, by a measured rule
Taken: at least 40 words; at least a quarter of its word triples not already in a longer text taken here; fewer than half of its words lost. Outside the rule, on purpose: XPa (0.20 new; the plan names it) and the captions of monuments that are taken (DBb–k, DNc–e).
**Left out, near misses first:** XPc (just under 0.25 new), XPb (0.20), XPd (0.17), XE (0.10), DE (0.07); DBa (0, the same words as DB §§ 1–4), DH (= DPh); for damage DSj (0.58 lost), A¹Pa (0.80), DSm (0.88); for length DSa, DSd, DSg, DSi, DSk, DSs, DSt, XPg (34 words), XPj, XSc, D²Sb, A¹I. AmH and AsH (gold tablets in the names of Ariaramnes and Arsames) pass the measure; they were left out because their age is, as far as we remember, disputed; nobody has checked this on a source.

## The base
See `1-כתובת-ביסותון/project.md`, "The base". In short: Tolman 1908 (public domain) wherever he has the text whole, with `corrections.tsv`; for the rest TITUS, whose text may not be republished and is only pointed to.

## Files and tool
`persian_tools.py` (a layer over `../הסיודוס/hesiod_tools.py`); `base.tsv`, `corrections.tsv`, `lexicon.tsv` (our parse of every form), `hebrew.tsv` (the Hebrew of every lemma), `renderings.md`, `build_parallels_index.py` → `parallels-index.md`.
