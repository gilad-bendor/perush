# GLAUx – the Homeric Hymns, word by word

- **What:** the GLAUx corpus (A. Keersmaekers, KU Leuven): lemma, morphology and syntax in the AGDT format, with the line of each word: `0013-001.xml` … `0013-033.xml`. **Made by machine** but for Demeter (that is the AGDT's): it errs in about one word of thirty here. **Hymn 8 (to Ares) is missing in GLAUx**: `ours--0013-008.tsv` / `.xml` is our own analysis (Round 15 run 6).
- **URL:** https://raw.githubusercontent.com/alekkeersmaekers/glaux/main/xml/0013-0NN.xml – **Licence:** CC BY-SA 4.0 (metadata.txt of the project, source "Perseus"); committed. Cite: Keersmaekers 2021, doi:10.18653/v1/2021.lchange-1.6. **Retrieved:** 2026-12-26.
- **Encoding:** NFD in the source; `../../tools/perseus2md.py parse_tb` reads it as NFC. Three words do not align (κα- of a crasis).
- **Usefulness:** every Greek text of the program but the Orphic Hymns has a file here (`<TLG author>-<work>.xml`).
