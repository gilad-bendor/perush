# eDiAna – the Hieroglyphic Luwian corpus

- **What:** *Digital Philological-Etymological Dictionary of the Minor Ancient Anatolian Corpus Languages* (LMU Munich / Marburg; "eDiAna Remade", V 1.1, 8/2026, Christiane Bayer and Markus Frank), corpus "Hieroglyphic Luwian": 287 texts, 12,012 words. The Iron Age texts follow J. D. Hawkins, *Corpus of Hieroglyphic Luwian Inscriptions* I (2000), readings brought up to date; the annotation began from ACLT (I. Yakubovich, 2015).
- **URL:** pages `https://www.ediana-remake.gwi.uni-muenchen.de/corpus/hieroglyphic/<id>`; the same data as JSON: `…/api/v1/corpora/hieroglyphic/documents/<id>`, ids **0**–286 (the list: `…/documents?limit=200&offset=0`). Lemmas: `…/api/v1/lemmas/<id>`.
- **Retrieved:** 2026-12-26 (Round 15 run 1): all 287 documents, and 88 of the pages for the control.
- **Licence: unclear, so nothing of it is committed.** The project page says "The entire project (under CC license)" and names no variant; the footer says "Cited content remains subject to the licences of its respective editions". `documents/` and `raw/` are git-ignored; this README, the recipes and the manifest item are committed.
- **Restore:** `python3 -I tools/sources_sync.py fetch` (the documents of our texts), or the API above for the rest.
- **In a document:** `sentences[]` with `sentence_no` and `words[]`; a word has `form` (transliteration, HTML marks for super-, subscript and italics), `transcription` (the words with `=` before clitics) and `morphemes[]`: `lemma_form`, `segment`, `logogram`, `translation`, `lexical` (part of speech), `grammar`, `lemma_id`.
- **Numbering: the page's § is `sentence_no` − 1.** The §§ are Hawkins's, a lost § has no entry (a gap in the numbers). The two copies of Karatepe 1 are numbered each for itself: align them by content.
- **Checked (2026-12-26):** JSON against page, label, order and every form: 902 §§ of 88 pages (Karatepe 1 Hu among them), 0 differences.
- **Slips to know:** `author` files Tell Ahmar 6 and Babylon under "Aleppo", Assur letter f+g under "Cilicia", Çineköy under "Commagene", the Karkamiš fragments under "Maraş". A form such as `(DEUS)TONITRUS` counts as glossed even where the ending is lost.
- **No translation of the texts is given**, only word glosses: there is no rank 3 here.
- **Use:** rank 1 (the text) and rank 2 (lemma, gloss, parse) for `כתבי-כרכמיש-ושכנותיה/`.
