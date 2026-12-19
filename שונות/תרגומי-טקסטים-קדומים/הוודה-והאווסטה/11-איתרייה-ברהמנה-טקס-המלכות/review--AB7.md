# Alignment of AB7 (Aitareya Brāhmaṇa 7.13–18, Round 5) – Round 9 run 3, reviewer R2

Scope: not a full review. AB7 was aligned where this run's renderings (§11.38, §11.41) or the new AB keys now differ
from its Hebrew, found by comparing `lexmap` of AB7 with AB7.1-12, AB7.19-34 and AB8. Its base is read from its own
annotated file (TITUS is down): the backticked source lines were not touched; only `>` lines, פירוק and notes.

After the changes: `build AB7` (it also regenerates `../4-העקדה/translation.rtl.md`, which embeds AB7 – the six lines
below changed there too); `verify AB7 --strict` 0 problems; `check_bible_quotes.py` on the annotated, intro and built
files 0.

## Changes
| Label | Before | After | Why |
|---|---|---|---|
| 18.12b | `הזהב הוא תהילה: בתהילה הוא מקיים אותו בזה.` | `הזהב הוא כבוד: בכבוד הוא מקיים אותו בזה.` | *yaśas* `כבוד` (§11.38, §11.41; `תהילה` is *kīrti*'s, AB7.19-34 23.1c) |
| 18.9b | `את השלטון על בני גַ'הְנוּ` | `את השרות על בני גַ'הְנוּ` | *ādhipatya* `שרות` (§11.41); `שלטון` is *kṣatra* |
| 17.1j | `אֶל אש הנסכים` | `אֶל אש־הנסכים` | *āhavanīya* `אש־הנסכים` (§11.41) |
| 17.1h | `אֶל טבילת הסיום` | `אֶל טבילת־הסיום` | *avabhṛtha* `טבילת־הסיום` (AB8 5.2a) |
| 15.5d | `את תאנת־האוּדוּמְבַּרָה` | `את (תאנת) האוּדוּמְבַּרָה` | *udumbara* transcribed (§11.41); the gloss "fig" is not in the source, so bracketed |
| 16.9b | `העז שבאֵלִים, החזק ביותר, הגיבור ביותר, הממשי ביותר, …` | `החסון ביותר שבאֵלִים, החזק ביותר, הגובר ביותר, הממשי ביותר, …` | the same Sanskrit as AB8 12.2a, now one Hebrew: *ojiṣṭha* `החסון ביותר` (*ojas* `חוסן` throughout AB8; `עז` is *ugra*'s), *sahiṣṭha* `הגובר ביותר` (`גיבור` is *vīra*'s); AB8 12.2a took AB7's *sattama* `הממשי ביותר` and *pārayiṣṇutama* |
| 15.5d (הקבלה) | `` `אֶרֶץ זָבַת חָלָב וּדְבָשׁ` `` with no reference, "(אין צורך בפסוק)" | `` `אֶל אֶרֶץ זָבַת חָלָב וּדְבָשׁ` (שמות ג:ח) `` printed and checked, tag [divergence], "מוטיב משותף לתרבויות שלא נפגשו" | ★ every quotation printed and referenced |

## Not changed (for the coordinator)
- *samṛdh* caus.: AB7 18.12b `מקיים` (ŚB 1.8.1 `התקיים`) vs AB 7.19–8 `מצליח` – a split to decide.
- √*stu* `הלל` (AB7 16.7) vs the noun *stuta* `זמר` (§11.41): different words, kept.
- Stale copies outside this project still carry the old Hebrew: `../4-העקדה/project.md` (lines 60–61: `אש הנסכים`,
  `טבילת הסיום`; line 281: 15.5d) and `../parallels-index.md` (line 723, AB7 15.5d, generated – rerun
  `build_parallels_index.py`).
