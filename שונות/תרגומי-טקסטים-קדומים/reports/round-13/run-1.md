# Round 13, run 1 – the writings of Lagaš (report; a draft until the run ends)

Session `Round13/Run1`, branch `translation-round-13-run-1`.

## State of the run (coordinator's log; dropped at the end)
- 2026-12-23 21:08–21:30 UTC: set-up – corpus renamed `כתבי-לגש/` (was `בניין-המקדש/`; dated records keep the old path), bases, units, tools, renderings §11, briefs (6f32b14b). Weekly limit at ≈ 21:30, translator T1 stopped with nothing saved. Cleared 24 Dec 06:58 UTC.
- Order: T1 = GS → EN → U1, U3 → U5 (one translator, resumed part by part), then the hymns NSA, HSA; then a fresh reviewer each for GS, for EN + U1 + U3 + U5, for NSA + HSA (blind first; brief `run-1--reviewer-brief.md`). One agent at a time. After each part: verify, merge Proposals into renderings §11, brief §5–§6, commit, push.
- Translators' data (scratchpad, not in git): `python3 -I -B כתבי-לגש/lagash_tools.py data all <dir>`; `related` files by a scratch script.
- At the end: `lagash_tools.py build`, print stubs, `corpus.md`, `build_parallels_index.py` (new keys), `tools/verify_all.sh`, STATUS, plan row, guidelines §5.2 / §6.7, history, tools.md, sources-registry, MANIFEST if needed; check that no new pointer to `בניין-המקדש` came in; tell the parent of the rename.
- For the report: epsd2-royal.zip (restored by the fetch though ORACC is down) has lemma + morphology of all the inscriptions; U2 and the Stele of the Vultures out by the measured rule.
