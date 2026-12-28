# DAMOS – Database of Mycenaean at Oslo

- **What:** three Linear B tablets as DAMOS's item address gives them (JSON: transliteration, notes, find-place, scribe, bibliography): PY Tn 316, PY Un 718, KN Fp(1) 1.
- **Editor:** Federico Aurora, University of Oslo. Cite: Aurora, F. 2015. "DAMOS (Database of Mycenaean at Oslo). Annotating a fragmentarily attested language", *Procedia – Social and Behavioral Sciences* 198, 21–31, doi:10.1016/j.sbspro.2015.07.415.
- **URLs:** https://damos.hf.uio.no/ajaxitem/4985/ , …/5012/ , …/1/ . The numbers come from DAMOS's own document list (the address that fills the filter of its home page, `ajaxgetfilter`), which leads from a tablet's name to its item.
- **Retrieved:** 2026-12-28 (Round 16 run 1), with plain curl. **The next request (PY Ep 704, item 4579) was refused: HTTP 403, "The request for damos.hf.uio.no was denied … contact it-hjelp@uio.no".** We stopped there and asked for nothing more. A person who wants the whole corpus should write to the editor for a dump.
- **Licence:** content CC BY-NC-SA 4.0 (stated on every page). Our `base.tsv` quotes these three texts under it, with spacing, dividers and the subscript numbers normalized.
- **Not used:** a copy of DAMOS of 2018 on GitHub (`marksteward/damos-toys`): it is a scrape of the site that refused us.
- **Line numbering:** the edition's tablet lines; `v.` = the back.
- **Usefulness:** the best single source for Linear B (all sites, licence open). It keeps Bennett's 1992 readings beside later ones.
