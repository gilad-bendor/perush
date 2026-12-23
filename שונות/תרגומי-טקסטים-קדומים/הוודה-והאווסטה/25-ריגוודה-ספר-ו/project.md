# 25-ריגוודה-ספר-ו – the Rigveda, Book 6, whole (RV 6.1–6.75)

Part of the Vedic and Avestan corpus (`../corpus.md`); renderings `../renderings.md` (binding; Book 6's pre-set terms: §5.13, its names: the §3.1 rows marked "(RV 6)" –
the "(RV 7)", "(RV 2)", "(RV 3)", "(RV 4)" and "(RV 5)" rows apply here too); brief `../translator-brief--vedic.md`; the shared prompt `translator-prompt.md`.
**Books 7, 2, 3, 4 and 5 are the models**: their Hebrew for every lemma they fixed binds this book (`freq`, `lexmap`), and so do the harmonizations of 2026-11-13,
2026-11-15, 2026-12-19, 2026-12-22 and **2026-12-23** (renderings §11.22, §11.28, §11.45, §11.55, §11.67, §11.69; the Rigveda's reserved root חטא, `פשע`, `סליחה`, `וידוי`,
`חרון`: §7.4; the prohibitive `אַל` always vocalized; *bráhmaṇas páti* `בְּרַהְמַנַסְפַּתִי`; the sun masculine; *bráhman* `נֹסַח`).

## Scope
The whole of Book 6 (the *maṇḍala* of the Bharadvājas): **75 hymns, 765 stanzas, 2,919 pādas** (VedaWeb's Zurich text). Round 12 run 1 (2026-12-23 →), candidate
`iran-india-05` of `../../translation-program.md`.
- One KEY per hymn, `RV6.1` … `RV6.75`; one annotated file per hymn, `annotated-RV6.<n>.rtl.md`, with its `translation--intro-RV6.<n>.rtl.md`; the builder makes
  `translation-RV6.<n>.rtl.md` and this project's `translation.rtl.md` (the whole book, in order; head: `translation--head.rtl.md`). `RV6` = all of Book 6 and `RV6.1-6` = a
  range, in `verify`, `build`, `freq` and `convert`.

## Base and tools
- Base: VedaWeb, the Zurich text with its human-made morphology (CC BY 4.0), `../../sources/VedaWeb/rv_6.<nnn>--zurich.tsv` (made by `vedic_tools.py convert RV6` from
  `rv_book_06.tei`, downloaded 2026-12-23 from raw.githubusercontent.com). Line unit: the pāda (`1a`). **Counted before the first line:** 2,919 converted rows = the TEI's
  2,919 `_zur_` lines; 75 hymns, 765 stanzas (= the plan).
- Dictionaries: Grassmann (`gra`), Monier-Williams (`mw`). Rank 3 (after drafting): `tr` (Griffith, Grassmann, Geldner, Elizarenkova, Renou), and **Jamison's commentary on
  Book VI** (from the user's Google Drive, 2026-12-23; ©, git-ignored, quoted briefly and only from the file): `../../sources/Jamison--Rigveda-commentary/VI.1–29-9-25-26.txt`
  and `VI.30–75-9-25-26.txt`. No rank-3 wording from memory.
- Lemmas written with `~` by Zurich (*dyú* ~ *div*, *rayí* ~ *rāy*, *gáv* ~ *gó*, *gír* ~ *gīr*, *sá* ~ *tá*, *áhar* ~ *áhan*, *pánthā* ~ *path*) show "—" in `freq`: their
  Hebrew is fixed (`שמים`, `עושר`, `פרה` / `שור`, `שיר`, `יום`, `דרך` – check `lexmap` with the short form).

## Coordinator's notes (Round 12 run 1)
- Fixed before drafting (2026-12-23): renderings §5.13 (key terms and the drafts of the refrains), the 43 §3.1 "(RV 6)" names, the tool's Book 6 keys and project (`P25`).
- **The book's own repetitions** (by script, on the folded pādas): 6.4.8d = 10.7b = 12.6d = 13.6d = 17.15b = 24.10d (the family refrain); 6.2.11 = 14.6 (e also 15.15e);
  6.43.1–4c; 6.44.1–3cd; 6.53.5–7c; 6.53.7a = 8d; 6.1.12d = 74.2d; 6.15.3e = 16.33a; 6.16.29b = 36b; 6.19.9d = 35.2d; 6.23.3a = 44.15a; 6.29.5c = 37.5d; 6.48.16c = 59.8b;
  6.49.1d = 51.10c; 6.54.6b = 60.15b; 6.71.3d = 75.10d; 6.75.12d = 17d. **With other books:** 6.15.12 = 7.4.9; 6.19.11 = 3.47.5; 6.45.27 = 3.41.6; 6.47.13ab = 3.1.21cd; 6.48.7de = 5.23.4de;
  6.52.7 = 2.41.13; 6.60.8ab = 4.47.4ab, and some forty single pādas. `data` shows every identical and similar line of the corpus with the Hebrew already given: **the later copy copies the first**.
- **The parts** (one agent at a time; an independent reviewer reads each finished part, beginning with a blind reading of the source):

| Part | Hymns | Pādas | Content |
|---|---|---|---|
| 1 | 6.1–6.8 | 273 | Agni; the first refrains; Vaiśvānara 6.7–8 |
| 2 | 6.9–6.15 | 230 | **6.9 the light set inside, the poet's fear of the weaving**; Agni 6.10–15 |
| 3 | 6.16–6.18 | 266 | the long Agni hymn 6.16 (Bharadvāja, Divodāsa, Dadhyañc); Indra 6.17–18 |
| 4 | 6.19–6.24 | 276 | Indra; the named enemies and protégés 6.20; 6.21–22 the old and the new songs |
| 5 | 6.25–6.34 | 257 | Indra; **6.27 the question and the answer, the battle at Hariyūpīyā; 6.28 the cows** |
| 6 | 6.35–6.44 | 264 | Indra, the short hymns; the refrains of 6.43–44 |
| 7 | 6.45–6.47 | 277 | Indra; Br̥bu; **6.47: Soma, the wide world asked for, Indra of every form, the donors, the chariot and the drum** |
| 8 | 6.48–6.52 | 336 | 6.48 Agni, the Maruts, Pūṣan, Pr̥śni; the All-Gods |
| 9 | 6.53–6.61 | 270 | **Pūṣan 6.53–58**; Indra–Agni 6.59–60; **Sarasvatī 6.61** |
| 10 | 6.62–6.68 | 265 | the Aśvins, Dawn, the Maruts, Mitra–Varuṇa, Indra–Varuṇa |
| 11 | 6.69–6.75 | 205 | the pairs of gods, Savitṛ, Br̥haspati; **6.75 the weapons** |

### The commonest slips (kept by the coordinator from the reviews; read before every part)
Book 5's reviewers: a name in the nominative between two commas is heard as an address (`…, אִינְדְּרָה, …`: set it beside its verb); an imperative or jussive that reads as a past or as another word needs niqqud
(`הָבֵא`, `יֵדַע`, `יֵשֵׁב`); a request told as a fact in an intro; a second Hebrew for a lemma, or one Hebrew for two; a word added without `( )`; a dative "for me" made a possessive.

<!-- The translators insert their sections here, above "## Parallels index". -->

## Parallels index
