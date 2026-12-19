# 21-ריגוודה-ספר-ד – the Rigveda, Book 4, whole (RV 4.1–4.58)

Part of the Vedic and Avestan corpus (`../corpus.md`); renderings `../renderings.md` (binding; Book 4's pre-set terms:
§5.9, its names: the §3.1 rows marked "(RV 4)" – the "(RV 7)", "(RV 2)" and "(RV 3)" rows apply here too –, its
formulas: §8 F16–F17, drafts until translators 3 and 6 fix them); brief `../translator-brief--vedic.md`. **Books 7, 2
and 3 (`../7-ריגוודה-ספר-ז/`, `../9-ריגוודה-ספר-ב/`, `../10-ריגוודה-ספר-ג/`) are the models**: their Hebrew for every
lemma they fixed binds this book (`freq`, `lexmap`), and the harmonizations of 2026-11-13, 2026-11-15 and 2026-12-19
bind it (the Rigveda's reserved root חטא, `פשע`, `סליחה`, `וידוי`, `חרון`: renderings §7.4; no `נא` with a 3rd-person
imperative; √*yā* by direction; √*yā* 2 "implore" `התחנן`).

## Scope
The whole of Book 4 (the *maṇḍala* of Vāmadeva Gautama): **58 hymns, 589 stanzas, 2,247 pādas** (VedaWeb's Zurich
text; `python3 -I -B ../vedic_tools.py units`). Round 10 run 1 (2026-12-19 →), candidate `iran-india-03` of
`../../translation-program.md` (approved with the program; under the 3,000-line rule of guidelines §1).
- One KEY per hymn, `RV4.1` … `RV4.58`; one annotated file per hymn, `annotated-RV4.<n>.rtl.md`, with its
  `translation--intro-RV4.<n>.rtl.md`; the builder makes `translation-RV4.<n>.rtl.md` and this project's
  `translation.rtl.md` (the whole book, in order; head: `translation--head.rtl.md`). `RV4` = all of Book 4 and
  `RV4.1-4` = a range, in `verify`, `build`, `freq` and `convert`.

## Base and tools
- Base: VedaWeb, the Zurich text with its human-made morphology (CC BY 4.0), `../../sources/VedaWeb/rv_4.<nnn>--zurich.tsv`
  (made by `vedic_tools.py convert RV4` from `rv_book_04.tei`, downloaded 2026-12-19 from raw.githubusercontent.com).
  Line unit: the pāda (`1a`). **Counted before the first line:** 2,247 converted rows = the TEI's 2,247 `_zur_` lines;
  58 hymns, 589 stanzas (= the plan).
- Dictionaries: Grassmann (`gra`), Monier-Williams (`mw`). Rank 3 (after drafting): `tr` (Griffith, Grassmann, Geldner,
  Elizarenkova, Renou). **Jamison's commentary is not reachable by script** (rigvedacommentary.alc.ucla.edu answers
  with a bot challenge since December 2026) and was not consulted: never quote a rank-3 wording from memory.
- `vedic_tools.py freq RV4.<a>-<b>`; `lexmap '<folded lemma regex>'`; `grep '<Hebrew>' --all`. Lemmas written with `~`
  by Zurich (*dyú* ~ *div*, *rayí* ~ *rāy*, *gó* ~ *gáv*, *sá* ~ *tá*, *áhar* ~ *áhan*) show "—" in `freq`: their
  Hebrew is fixed (`שמים`, `עושר`, `פרה` / `שור`, `יום`).

## Coordinator's notes (Round 10 run 1)
- Fixed before drafting (2026-12-19): renderings §5.9 (Book 4's key terms), the §3.1 "(RV 4)" names, the formula drafts
  F16 (the Vāmadeva Indra refrain) and F17 (the Vāyu refrain of 4.48); the tool's Book 4 keys and project (`P21`).
- **The book's own repetitions** (counted by script on the folded pādas): **the Vāmadeva Indra closing stanza** – 8
  copies: 4.16.21, 4.17.21, 4.19.11, 4.20.11, 4.21.11, 4.22.11, 4.23.11, 4.24.11 (pāda d also 4.56.4d); 4.48.1–4cd (the
  Vāyu refrain). `data` shows every identical and similar line in the whole corpus with the Hebrew already given:
  **the later copy copies the first copy's Hebrew exactly** (guidelines §5.2; `verify` lists differences).
- **The parts** (translators strictly one after another – this run's share is one agent at a time; an independent
  fidelity reviewer reads each finished part before the next translator starts):

| Part | Hymns | Pādas | Content |
|---|---|---|---|
| 1 | 4.1–4.4 | 290 | Agni: 4.1 (Agni turns Varuṇa toward us; the Aṅgirases break the rock, the cows; 20 stanzas), 4.2 (the fire and the first sacrificers), 4.3 (Agni asked how he will answer Varuṇa and the gods – the "how?" questions), **4.4 Agni the demon-killer** |
| 2 | 4.5–4.15 | 347 | Vaiśvānara 4.5 (the hidden word, the cow's secret track); Agni 4.6–4.13; 4.14 (the dawn gods); **4.15 (the prince Sāhadevya, the horse)** |
| 3 | 4.16–4.20 | 305 | Indra 4.16–4.17 (the first copies of F16), **4.18: the birth of Indra – his mother, the side, the dog's guts, "I was alone"** (the dialogue), 4.19–4.20 (the waters released) |
| 4 | 4.21–4.29 | 297 | Indra 4.21–4.25 (**4.24.10 "who buys this Indra of mine for ten cows?"**); **4.26–4.27: "I was Manu, I was the sun" and the falcon who brought the soma** (Kr̥śānu's arrow); 4.28–4.29 |
| 5 | 4.30–4.36 | 351 | Indra 4.30 (Dawn's cart smashed; the deeds), 4.31–4.32; **the Ṛbhus 4.33–4.36** (the one cup made four, the parents made young, the cow from a hide; the gods' year) |
| 6 | 4.37–4.48 | 341 | the Ṛbhus 4.37; **Dadhikrā the racehorse 4.38–4.40**; Indra and Varuṇa 4.41, **4.42: "I am king Varuṇa" / Trasadasyu's birth**; the Aśvins 4.43–4.45; Vāyu and Indra 4.46–4.48 (F17) |
| 7 | 4.49–4.58 | 316 | Indra and Bṛhaspati 4.49–4.50; **Dawn 4.51–4.52**; Savitr 4.53–4.54; the All-Gods 4.55; Heaven and Earth 4.56; **4.57: the lord of the field, the furrow, the plough**; **4.58: the ghee – "four horns, three feet, two heads, seven hands"** |

<!-- The translators insert their sections here, above "## Parallels index". -->

## Parallels index
(generated at the end of the run)
