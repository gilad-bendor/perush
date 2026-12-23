# avesta.org – the Yasna, Joseph H. Peterson's transcription of Geldner 1886

- **What:** *Avesta. The Sacred Books of the Zoroastrians, Part I: Yasna* – the whole Yasna (Y 0–72) in transcription,
  "based on edition of Karl F. Geldner, Avesta, the Sacred Books of the Parsis, Part I – Yasna, Stuttgart, 1886";
  this edition 1995, last updated 3 March 2021.
- **URL:** https://www.avesta.org/yasna/yasna_transcription.pdf (380 KB).
- **Retrieved:** 2026-12-22 (Round 10 run 7).
- **Licence:** **CC BY 4.0** (stated on its first page: https://creativecommons.org/licenses/by/4.0/). Attribution:
  Joseph H. Peterson, avesta.org. So the table made from it is committed; the PDF and its text stay out of git (binaries).
- **What is here:**
  - `yasna_transcription.pdf`, `yasna_transcription.txt` (`pdftotext -layout`; local) – the text in an ASCII font encoding
    (`aCvm WohU` = *aṣ̌əm vohū*): the key is `FONT` in `../../האווסטה/ya_convert.py`.
  - **`yasna.tsv`** (committed) – the base of the Young Avestan Yasna translation: Y 0–27 (without the prayers 27.13–14 and
    27.15c–e), 42, 52, 55–72 and the frame lines around the Old Avestan texts (key `FR`), decoded and divided into lines.
  - **`yasna-variants.tsv`** (committed) – every place where it differs from TITUS's e-text of the same edition.
- `vendidad_transcription.pdf`, `.txt` (local; 2026-12-23, Round 10.2) – the same editor's *Part IV, Vendidad*, after Geldner 1896,
  https://www.avesta.org/vendidad/vd_tr.pdf, **CC BY 4.0**, the same font encoding: the control of Vd 2 (`../../האווסטה/control_check.py`).
- **Line numbering:** Geldner's chapter and paragraph; the letters are ours (`1.3b`): the lines follow the sense and the
  metre, using TITUS's arrangement as a guide.
- **Changes made:** the font encoding decoded, commas dropped, the speakers' rubrics (*zōt*, *rāspī*) and the editor's English
  footnotes left out; `…` = Geldner abbreviates; `(3)` = said three times; `(rōz)`, `(māh)` = the day's, the month's name.
- **Usefulness:** high. Compared word by word with TITUS (an independent e-text of the same edition), some 15,000 words show
  about 26 different readings, the rest being abbreviations; most of the 26 are in the variants file with the better one
  open (e.g. 19.6 *manō* / *marō*, 63.1 *xᵛāiš* / *yaiš*, 68.12 *kairikanąm* / *kainikanąm*).
