# DEAPS – Digital Editions of Aramaic and Phoenician Sources (Ohio State University)

- **What:** https://deaps.osu.edu – line-by-line digital editions (James D. Moore; the TAD texts revised, 2026), with
  word analyses and English translations. **No licence stated: consulted only, git-ignored** (guidelines §8).
- **In this folder:** `raw/<record id>.html` – the record pages of the Words of Ahiqar (12283; its recto columns are the
  story and sayings, the rest the erased customs account) and of TAD B2.1–11 and A4.1–10 (the ids are in
  `ארמית-מיב/aramaic_tools.py` TEXTS). Parsed by `tools/deaps2md.py` (`parse`, `meta`). Retrieved 2026-12-19
  (`python3 -I tools/deaps2md.py fetch <id>…`; the server sometimes answers 500 – the fetcher retries).
- **Search:** `https://deaps.osu.edu/text_objects?search[text_string]=<Aramaic>` (also `search[title]`, `search[name]`);
  per-word analyses are POST requests (not scraped).
- **Usefulness:** the modern readings and Moore's translation (rank 3) beside our Cowley base; the TAD concordance.
