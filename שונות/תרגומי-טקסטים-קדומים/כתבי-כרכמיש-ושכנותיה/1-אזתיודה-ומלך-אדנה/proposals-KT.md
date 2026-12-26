# Proposals from KT (Karatepe 1), Round 15 run 1

**Superseded where they differ by `review-KT.md` and `../renderings.md` §9 (2026-12-26).**

## Strings fixed (Luwian → Hebrew, §§)
| Luwian | Hebrew | §§ |
|---|---|---|
| *harnissa-* | `מבצר` | 18, 22, 24, 37, 39, 42, 47, 49, 61 |
| *hilan-* | `שער` (also "palace" in eDiAna) | 59, 62, 65, 69 |
| *alaman-*; *alaman tuwa-* | `שֵׁם`; `שם לו שֵׁם` | 38, 57, 59, 60, 66, 71, 72 |
| *ahha i(ya)di-* | `הסיר`: of the name (59) and of the gods' punishment (70), the same verb on purpose | 59, 70 |
| *anta tub(a)i-* | `חרת בו`, 1st person vocalized `אֶחְרֹת` (bare: "others", f.pl.) | 60, 66 |
| *alunazza-*, *alunam(i)-* | `חמד`, `חמדה` | 61, 67 |
| *attuwalastarr(i)-*; *haniyattastarr(i)-*, *haniyatt(a)-* | `רוע`; `רשעה`, `מעשי רשע` | 68; 69, 12 |
| *anta tama-* | `בנה (בו)` | 22, 62, 67, 69 |
| *ammiyanz halliyanz* "in my days" | `בימיי` | 6, 31, 34, 35, 41 |
| *zin ibami tawiyan, zin=ba kistami tawiyan* | `מִזֶּה לעבר המערב, ומִזֶּה לעבר המזרח` | 5, 31 (24, 29 `לעבר`) |
| *landra-*; *walilid-*; *irh(i)-* | `הרחיב`; `תחום`; `גבול` | 5, 31, 36, 29 |
| *ahha* | in the Hebrew verb; no word of its own (item `-`) | 4, 11, 13, 47, 59, 70 |
| *kwiba* | `אכן` | 11, 22, 30, 34, 39, 49, 50 |
| *-ba* after a pronoun | `ואילו` | 21, 27 |
| *zanta usa-*; *zanta isnu(wa)-* | `הוריד`; `הושיב` | 28; 29, 30 |
| X *azzuwi sarranta izzi(ya)-* | `וסוס על סוס עשיתי` | 8–10, CN 4–5 |
| *hantil(i)-* | `ראשון` | 25, 46 |
| *tanima sannawiya* | `כל הטובות` | 6, 15 |
| *wariyamalla* | `בנחת` (`שלום` is gated) | 23, 36 |
| *izziyaru* (medial) "become" | `יהיה`, `יהיו` | 46, 49, 51 |
| *hassu-* | `צאצאים` | 15 |
| *PUGNUS.PUGNUS-li-* + *annan* | `עמד תחת` (F15 has `תעמוד`) | 20 |
| *habad(i)-* | `ארץ־נהר` | 44 |
| *appan tazza-* | `אחרי כן יוסיף לעמוד` | 71 |
| *kwari* (closing formula) | `כל עוד` | 72 |

## Against `renderings.md`
- `usnu(wa)-` = `בירך` holds in 45, 47 (and CN 12), but KT 14 has a house as object and *sannawi* "well": `היטב היטבתי`. The table already allows this by sense.
- *taskwar(i)-* had no row: `ארץ` (KT 12–13, CN 10). It shares the word with *wattani(ya)-* (KT 50); `אדמה` was refused because "the evil that was in the soil" is heard as buried. The MC places and `גבירת האדמה` should be weighed.
- *attan(i)-* (sign COR) had no row: `עצמי` in CN 10, since *atri-* holds `נפש`.
- *-mina* (CN 12): `יהיה מבורך`, "is to be …". Only a fragment stands there, so MB and MC may overrule it.

## Gate or tool points
- **Names:** the NAME check strips the points of the table's form, so a bare name must be `אחיוה`, `אזתיודה`, `אזתיודיה` with one vav; plene `אחיווה`, `אזתיודה` is refused. The lines follow the table. The folder name and the title in `luwian_tools.py` have `אזתיודה`: one of the two should give way.
- `עבד` is refused in CN 1, where SERVUS is wholly restored and has no lemma: allowed there by `[היתר שער: עבד]`. The licence could read `SERVUS`.
- GAP fires on CN 6 for a word restored whole inside `[ ]`: allowed there by `[היתר פער]`.
- `compile` writes a default title when the annotated file does not exist; it was replaced by hand.

## Parses corrected
- KT 16 *abassan=ha=wa=an=tta* (copy 2): "his" belongs to the father's throne; the object is the clitic "him".
- KT 20 *PUGNUS.PUGNUS-litta*: plural (subject *kwinzi*), not 3sg.
- KT 24 the final *-ha-há* holds *=ha* "and", as copy 2 shows.
- KT 33 *kwissaya* is a present, said of the past: `היה פוחד`.

## Cruxes
- 11 *mariyaninzi*, *makkissa-*: both glosses carry eDiAna's "(?)"; `*שדות*`, `*ניקזתי*`.
- 10 *harralli*: a weapon, kind unknown.
- 17 the opening is from copy 2 (its § 18); copy 1 has only traces of "made", which eDiAna reads as 3sg.
- 28–30 who was brought down and settled: grammatically "the fortresses"; the note says "probably their people".
- 41 the verb is lost but for its stem "make".
- 44 *mari* "during (?)"; "grapes" rests on the sign VITIS alone.
- 47 *tamihi(d)-* "non mobile watch" stands only here: `*משמר*`.
- 48 copy 1 has no object; `*עוז*` is copy 2's *pihassa* "vigour (?), glory (?)". The parse of its *tanimanz* as dative is not followed.
- 50 "those who dwell in the land": *kwiya* is neuter plural; copy 2 has "settle".
- 55 REX-*ta-ti-i* is taken with eDiAna as a verb "becomes king"; an ablative "from among kings" is possible by form.
- 62, 67, 69 what "build in" does to the gates (rebuild, block up) the Luwian does not say.
- 71 ARHA is doubted by the edition and is not in copy 2; not translated, noted.
- CN 9 *zaya* "these" agrees neither with "places" (dative) nor with "marshes" (common plural).
