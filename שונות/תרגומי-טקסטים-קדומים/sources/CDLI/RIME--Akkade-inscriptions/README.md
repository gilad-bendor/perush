# CDLI: the inscriptions of the kings of Akkade (RIME 2.1.1–2.1.5), composites with their witnesses

- **Texts:** every composite CDLI has of Sargon, Rimuš, Maništušu, Narām-Sîn and Šar-kali-šarrī, with the dedications of their servants (numbers from 1001) – after D. R. Frayne, *Sargonic and Gutian Periods* (RIME 2, 1993). ATF, an English line under each case line. The seals are not here.
- **URL:** `https://cdli.earth/artifacts/<number>/json` (P461926–P462069; the collective tablets of Nippur P227509, P227510, P227513, P227517, P227520 …). Retrieved 2026-12-25.
- **Licence:** CDLI data, free re-use with attribution (CDLI, cdli.earth); committed.
- **Files:** `P<number>--RIME-<no>.atf`: the composite, then `#### witness P…` with the part of each tablet that holds the text (CDLI marks where each begins on the big tablets). Made by `../../../אגדות-מלכים/akkade_base.py save <dir of the json files>`; `base/<text>.tsv` by the same script (columns in its head):
  `S2` = Sargon 2 = RIME 2.1.1.2; R Rimuš, M Maništušu, N Narām-Sîn, K Šar-kali-šarrī; `S11x` = the Sumerian version of a bilingual.
- **Know before use:** the originals of most texts are lost: the bases rest on two Old Babylonian tablets from Nippur (CBS 13972 + 14545, Ist Ni 3200) and a few more. The composite's brackets mark what no copy keeps. The logograms stand between `_…_` in the ATF (capitals in the tables).
  CDLI's numbering skips and joins lines (Rimuš 6 `74-75.`, Rimuš 7 `30..`, Sargon 6 `4.` for 48): a pattern that knows only `N.` drops them. `REC169` / `REC159` is the sign for "battle". CDLI links no witness to some composites; the script finds them by the headings on the tablets.
- **Not here:** the Obelisk of Maništušu (P213188): CDLI has no transliteration of it.
- **Usefulness:** the base (rank 1) of `אגדות-מלכים/15-…` and `16-…`; the English is the rank-3 check, kept out of the translators' source files.
