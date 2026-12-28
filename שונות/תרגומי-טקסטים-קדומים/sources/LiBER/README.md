# LiBER – Linear B Electronic Resources (CNR, Rome)

- **What:** the pages of 51 Linear B tablets from Pylos, Knossos, Khania and Mycenae (and of the three that we have from DAMOS), chosen by name.
- **Editors:** Maurizio Del Freo, Francesco Di Filippo, Françoise Rougemont (2024), *Linear B Electronic Resources (LiBER)*, Roma: CNR Edizioni, ISBN 978-88-8080-690-5, https://liber.cnr.it . Its Pylos texts follow Olivier and Del Freo, *The Pylos Tablets Transcribed*², Padova 2020; Knossos follows Melena, *The Knossos Tablets*⁶, Philadelphia 2019; Mycenae follows Melena and Olivier, *TITHEMY*, Salamanca 1991.
- **Licence:** "All rights reserved." Terms of use: "Texts are reproduced with the kind permission of their respective authors. Their limited re-use in scholarly works is permitted according to standard academic practice." **So the text is local only and git-ignored; committed files hold our Hebrew, a pointer and single words.** The photographs are for personal use; we took none.
- **Automated requests:** the site has no robots.txt and its terms say nothing of them (read 2026-12-28). We asked for named tablets only, one at a time, 4 seconds apart, and used its public search form to find which tablets name a god.
- **How to get it again:** `python3 -I -B ../../לוחות-הארמונות-המיקניים/make_base.py fetch`, then the same command without `fetch`. The page numbers of the tablets stand in that script; they are LiBER's own, from its public list.
- **What is here (ignored):** `items/<page>.html`; `units-local.tsv` (key, label, text), made by `make_base.py`.
- **Retrieved:** 2026-12-28 (Round 16 run 1).
- **Usefulness:** the most recent printed editions, with an apparatus. It has no Thebes archive tablets and none from Hagios Vasileios.
