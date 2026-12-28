# The tablets of the Mycenaean palaces (`לוחות-הארמונות-המיקניים/`)

The folder's first Mycenaean Greek: 54 clay tablets in Linear B, 14th–13th/12th centuries BCE, on which palace clerks noted what went to gods, shrines, priestesses and feasts. The oldest Greek there is; the oldest record of Zeus, Hera, Poseidon, Hermes, Artemis, Dionysus. Begun in Round 16 run 1 (GR2), 2026-12-28.

| Project | KEYs | What | Tablet lines |
|---|---|---|---|
| `1-פילוס--האלים-והארמון/` | TN (Tn 316), UN (Un 718, 2, 138, 219; Fn 187), EP (Eb 297, Ep 704), ES (15 tablets), SV (An 1281, Ae 303, Cn 1287, Jn 829) | gold vessels for the gods; contributions, provisions, handouts; the priestess against the community; the yearly contribution to Poseidon; people and bronze | 18 + 55 + 11 + 79 + 43 |
| `2-פילוס--שמן-הבושם/` | FR (9 tablets) | scented oil | 13 |
| `3-כרתים-ומיקנה/` | FP (10 tablets), KN (V 52, Gg 702, Gg 705, M 719, F 51; Khania Gq 5; Mycenae Oi 701, 704) | oil by months; honey, barley, names of gods | 32 + 24 |

**54 tablets, 275 lines.** The unit is the line of the tablet. A word that a clerk wrote above the line is read into its line. Rulings without text are left out.

## The choice, by a rule
1. **A published list first:** the series that the plan names (Pylos Tn, Un, Fr, Es, Ep; Knossos Fp, Gg), the tablets of Palaima's two selections (2004), and those that LiBER's search gives for 44 names of gods, shrines, cult people and feasts. 81 tablets were read.
2. **Taken:** a tablet that names a god, a cult place, a cult person or a feast, **with at least three spelled words standing whole and at least two thirds of its words whole.** Es 652 (5 of 9) is taken outside the rule: it closes the set of thirteen.
3. **Left out, near misses first:** Pylos Fr 1235 (3 of 6), Fr 1219, 1222, 1227, 1228 (two words each; the last four and 1235 name *wa-na-so-i*, "the two queens"?), Fr 1204, 1230, Knossos Ga 1058, Od 714, Od 715 (two words or fewer); broken: Pylos Un 6, 47, 853, Fr 343, 1231, 1240, 1251, 1355; Knossos Fp 18, 30, E 842, M 729, 745, Od 716; Mycenae Oi 702, 703, Fu 711. Not looked at: the Knossos Fs series (a name and five signs a tablet), the land lists where "slave of the god" is only a man's description, the flocks "of the Lady". Thebes is not in LiBER.

## The base
DAMOS refused after four requests (HTTP 403), and we stopped. From it: Tn 316, Un 718, Fp 1 (CC BY-NC-SA 4.0), in `base.tsv`. The other 51 stand on LiBER (all rights reserved; limited re-use in scholarly works): their text is git-ignored, and `base.tsv` has only a pointer. `make_base.py` says where each column comes from. **Without LiBER's pages the verifier cannot check those 51**: run `make_base.py fetch`, then `make_base.py`.

## Files and tool
`mycenaean_tools.py` (a layer over `../כתבי-המלכים-הפרסיים/persian_tools.py`), `make_base.py`, `base.tsv`, `lexicon.tsv` (our reading of every form, with its doubt), `hebrew.tsv`, `renderings.md`, `build_parallels_index.py` → `parallels-index.md`.
