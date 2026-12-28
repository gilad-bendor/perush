# HPM – Hethitologie-Portal Mainz: critical editions (Hittite)

- **What:** the clause-numbered critical editions ("kola") of the Hethitologie-Portal Mainz, `hethport.net` (the new address
  of `hethiter.net`; it was offline on 2026-10-21 and answered again on 2026-10-23/24). Each edition gives, per clause, the
  editor's composite (`--`), every manuscript's line with its tablet label, and the editor's translation.
  - `CHiL--CTH-291.1` … `CHiL--CTH-291.PT`: **the Corpus of Hittite Laws** (G. Torri, L. Warbinek, A. Carnevale, ed.,
    hethiter.net/: CTH 291.x, TX 2026-08-30, TR 2026-07-31), the first tablet "If a man" in its six versions: 291.1 the
    Old Hittite manuscripts (KBo 6.2 = KBo 22.62+ etc.), 291.2 the 13th-century standard text (KBo 6.3 etc.; the base of
    the usual § numbering, HL 1–100), 291.3–291.5 deviating versions, 291.PT the "late parallel text" (KBo 6.4, the
    scribe Ḫanikkuili; §§ I–XLI). Words carry TLHdig's lemma and German gloss; the translation is **Italian**.
    CTH 292 (the second tablet, "If a vine", HL 101–200) is **not edited** in CHiL yet (2026-10-24): its composite is ours,
    from TLHdig (`../TLHdig/CTH-292/`).
  - `BESRIT--CTH-394` (Ašḫella, A. Chrzanowska, TX 13.07.2016, German), `BESRIT--CTH-410` (Uḫḫamuwa, S. Görke, German),
    `BESRIT--CTH-407` (Puliša, B.-J. Collins, English), `BESRIT--CTH-391.1` and `BESRIT--CTH-391.2` (Ambazzi and its second
    version, B. Christiansen, German): the project "Beschwörungsrituale der Hethiter" (txhet_besrit).
  - Added 2026-12-23 (Round 11 run 4): `BESRIT--CTH-414.1` (S. Görke, German), `416` (C. Montuori, Italian), `450.1.1.1`–`450.1.1.4` (M. Kapełuś,
    English), `451` (S. Görke, German), `457.7.1`–`457.7.3` (F. Fuscagni, German); `HDIVT--CTH-566` (B. Christiansen, English), the oracle-text corpus
    HDivT (`tools/hpm2md.py fetch HDIVT …`). No HPM edition (2026-12-23) of CTH 446, 481, 584: composites ours, from TLHdig.
  - `HIST--CTH-81` (added 2026-12-23, Round 12 run 3): **"Historische Texte"** (`txhet_hist`): the Apology of Ḫattušili III (G. Stivala, TX 06.01.2016, German; the notes Italian). The survey of 2026-11 had
    recorded that HPM has no historical section (a 404); its index is `https://hethport.net/txhet_hist/textindex.php`, and on 2026-12-23 it lists **CTH 63, 72, 81–86, 90, 101**. Fetch: `python3 -I tools/hpm2md.py
    fetch HIST "CTH 81" sources/HPM/HIST--CTH-81 "G. Stivala" DE`, then `parse`. Not there: CTH 1, 4, 6, 8, 19 (composites ours, from TLHdig).
  - Added 2026-12-25 (Round 14 run 3): `BESRIT--CTH-493` (the Second Military Oath, S. Görke, German); `KE--CTH-272`, from "Königserlässe" (`txhet_ke`, index `https://hethport.net/txhet_ke/textindex.php`; no editor named; German):
    `python3 -I tools/hpm2md.py fetch KE "CTH 272" sources/HPM/KE--CTH-272 "" DE`, then `parse`.
  - Added 2026-12-26 (Round 15 run 5), all `BESRIT`: `402`, `404.1.I`–`III`, `406`, `476`, `477` (A. Mouton, French), `411`, `757` (S. Görke, German), `424.1` (F. Fuscagni, German), `429.1` (B. Christiansen,
    German), `471`, `472` (R. Strauß, German), `474.1`–`474.5` (fragments, not translated). No HPM edition of CTH 409. 757 has no clauses 76–77.
  - Added 2026-12-28 (Round 16 run 4): `BESRIT--CTH-486` (the ritual for Muršili II's speech, S. Görke, German). No HPM edition of CTH 40, 61, 70: composites ours, from TLHdig.
  - **The editions parsed before 2026-12-26 were parsed again that day** (Round 15 finalization, batch H): the footnote numbers glued to words are gone, dropped rows are back. The tool itself was mended the same day (rows without a clause number had lost their siglum), and run 5's fourteen editions were parsed once more with it: their sigla are back.
  - The Instructions for Temple Personnel (CTH 264) have **no HPM edition** (2026-10-24): composite ours, from TLHdig.
  - `MYTH--CTH-<n>` (added 2026-10-30, Round 5 run 2): **"Mythen der Hethiter"** (E. Rieken et al., Marburg, 2009–;
    `txhet_myth`, German), the same page format as BESRIT: CTH 321 (Illuyanka), 324.1–9 (Telipinu), 342.1.1–2.5
    (Elkunirša), 344 (the Song of Emergence), 345.I.1–10 (Ullikummi), 346.1–21 (Kumarbi fragments), 348.I.1–29 (Ḫedammu),
    360.1–4 (Appu). Fetch: `python3 -I tools/hpm2md.py fetch MYTH "CTH 348.I.1" sources/HPM/MYTH--CTH-348.I.1 "E. Rieken et
    al." DE`, then `parse`. The index: `https://hethport.net/txhet_myth/textindex.php?g=myth&x=`. Added 2026-11-14 (Round 8 run 5): CTH 323.1–2, 325, 331.1–2, 333, 343.1–6, 364.1–6, 341.III.1–19. Not in HPM: the Tale of
    Zalpa (CTH 3) and the Song of Release (CTH 789): our composites from TLHdig.
  - `GEBET--CTH-<n>` (added 2026-12-21, Round 10 run 4): **"Hymnen und Gebete"** (E. Rieken et al., `txhet_gebet`, German),
    the same page format: CTH 371.1–387.1 (47 editions; the list in `../../sources-registry.md`). Fetch: `python3 -I
    tools/hpm2md.py fetch GEBET "CTH 378.1" sources/HPM/GEBET--CTH-378.1 "E. Rieken et al." DE`, then `parse`. The index:
    `https://hethport.net/txhet_gebet/textindex.php?g=gebet&x=`.
- **URL:** `https://hethport.net/txhet_chil/partitur.php?xst=CTH%20291.2&lang=EN&praep=1`;
  `https://hethport.net/txhet_besrit/partitur.php?xst=CTH%20394&prgr=§1&lg=DE&ed=A.%20Chrzanowska` (one page per §) and
  `…/translatio.php?…`.
- **Retrieved:** 2026-10-24 (Round 4 run 6).
- **Licence:** **CC BY-SA 4.0** (stated on every page: "This work is licensed under a Creative Commons Attribution-ShareAlike
  4.0 International License"). The parsed files are committed; the raw HTML (`*/raw/`, 8 MB) is git-ignored and re-fetched
  by `python3 -I tools/hpm2md.py fetch CHIL "CTH 291.2" sources/HPM/CHiL--CTH-291.2` (or `fetch BESRIT "CTH 394"
  sources/HPM/BESRIT--CTH-394 "A. Chrzanowska" DE`), then `parse`.
- **Files per edition:** `edition.json` (sections, clauses: composite, words with lemma and gloss [CHiL], manuscripts,
  translation, notes), `reading-edition.md` (no translation), `translation-rank3.md` (the editor's translation: **rank 3,
  read only after drafting**), `fetch-meta.json`.
- **Numbering:** the clause numbers ("kola") of each edition are our line labels (the HPM citation form "CTH 394 §2, kolon
  4"); the Laws' § numbers (HL n, Hoffner's numbering) are CHiL's section titles; the manuscript labels are the tablets'
  (Vs./Rs. column line).
- **Usefulness:** rank 1 for the composite (a current critical edition with every manuscript), rank 3 for the
  translations. Read through `tools/hpm2md.py` and `tools/hittite_tools.py`.
