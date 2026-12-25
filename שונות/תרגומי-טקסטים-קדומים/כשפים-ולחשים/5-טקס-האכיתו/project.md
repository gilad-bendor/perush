# Project 5: the akītu, the New Year ritual of Babylon, Nisannu 2–5 (Round 14 run 5, 2026-12-25; key AK)

What the *šešgallu*, the first priest of Esagil, does and says on the second to the fifth day of Nisannu. Candidate akkad-07 (`../../curation-surveys/program-2026-11/region--akkad.md`), run AK7.
The renderings: `../renderings.md` §13; Leviticus 16's words were reserved before the first line (§13.4).

## Base text and line numbers
SEAL's pages of the four tablets (© HUJI, git-ignored: `../../sources/SEAL/Akitu-Ritual/`), joined by `../rites_base.py` in Thureau-Dangin's order and with his continuous line numbers (1921, pp. 127–146), which the literature quotes:

| Tablet | SEAL node | Lines (Thureau-Dangin's concordance, pp. 128–129) | Note |
|---|---|---|---|
| BM 92704 (DT 15) | 38079 | 1–79, 155–216 | tablet 22 of the series: days 2–3 |
| BM 92686 (DT 114) | 37964 | 217–234, 265–278, 434–440, the colophon | tablet 23, days 4–5; one tablet with the next; SEAL has no English for it |
| BM 32485 + BM 92707 (DT 109) | 37757 | 239–264, 283–306, 441–463 | tablet 23; the join BM 32485 is later than Thureau-Dangin |
| MNB 1848 | 39359 | 259–428 | another copy of tablet 23 |

Where two tablets have a line, each word comes from the one that keeps it (`AK_JOIN`). `216a`, `216b` the colophon of DT 15 (SEAL's 217, 218), `216c` the upper edge of DT 114, `c1`–`c7` its colophon; `415-416`, `426-427` are double numbers.
**Left out** (54 of 394 lines, stretches with hardly a readable word): 45–49, 64–75, 78–79, 154–156, 160–183, 232–239. 330 of the 340 lines kept are readable by the rule of `hymn_tools.readable`.
**Copies:** late. Thureau-Dangin (1921, foreword): from Babylon or its region by all appearance, and, it seems, not earlier than the Greek conquest; like all such tablets copies, and "it would be rather vain to try to fix the time" when the text was first written. SEAL has them in its project "Late Babylonian Priestly Literature".
Editions named by SEAL: Hehn 1906, Thureau-Dangin 1921, Linssen 2004, Debourse 2020; only Thureau-Dangin is on disk (public domain, `../../sources/Thureau-Dangin-1921--Rituels-accadiens/`).

## Progress
- 2026-12-25: base, renderings §13, brief, skeleton (coordinator).
- 2026-12-25: AK.1–77 (56 entries) drafted, then compared with SEAL's English and Thureau-Dangin's French.

## Decisions

### Part 1 (AK), 2026-12-25
- The modern file was opened after our Hebrew of 1–77 was on disk. By a slip the same command also printed SEAL's English of 155–216, and a search in it that of 245–249, 280–288 and 360–382, before our Hebrew of those lines existed: their agreement with SEAL is not independent.
- *N bēr mūši* `<N> בֵּרוּ של לילה`: the tablet does not say from which end of the night it counts; Thureau-Dangin takes it as before dawn.
- 26 *qa-bu-u*: a plural participle, subject of 25 (as SEAL); the other reading (an epithet of the god) in the notes.
- 33: the 21 lines are 5–32 with each Sumerian line counted together with its Akkadian.
- *-ku* is read as *-ka* throughout; no Sumerian line is repaired from the Akkadian beside it.

## Proposals

### Part 1 (AK)
**Fixed strings (byte for byte, for the whole key):**
- The opening of a day: `בניסן, ביום ה<n>, <N> בֵּרוּ של לילה,`; `הששגלו יקום, ובמי הנהר יטבול`; `לפני בֵּל ייכנס, ואת מסך הפשתן אשר לפני בֵּל (ובלתיה)` … `ירים`; `אל X את התפילה הזאת יאמר:`.
- The end of a prayer and the doors: `אחרי אשר אמר את האמירה (הזאת),`; `את הדלתות יפתח; באי־הבתים (כולם)`; `ייכנסו` (38 only: `יקומו`); `את פולחניהם כפי הקבע`; `לפני בֵּל ובלתיה`; `יעשו`; `המקוננים והזמרים – כנ״ל.`
- The secrecy note: `<n> שורות, נצורות אסגיל:` / `היָרֵא את X` … `לא יַרְאֶה`.
- The hour of the day: `כאשר <N> בֵּרוּ גבה היום` (190, 338, 366–367).
- The prayers: `קְנֵה רחמים`; `האוחז(ת) ביד המוטל`; `האומר את חסדיך`; `אנשי־החסות`; `אדון הארצות`; `היושב(ת) באאואול`.
- The litanies: `{שומרית: אדוני, …}`; `{שומרית: אדוני, אדוני, נוּחַ!}` (301–315); `{שומרית: "גבירתי" שמה}` (324–332).
**Lemma → Hebrew:** *ramāku* G `טבל`; *dekû* (a curtain) `הרים`; *nekelmû* `הזעפת פנים`; *lapātu* `נגיעה`; *zâzu* D `חילק`; *ûrtu* `צַו`; *saḫāru* D (the face) `הסב`; *alla* `זולת`; *aššu* `בשל`; *arratu*, *arāru* `מארה`, `ארר`; *lā napšuri* `שאין לה התרה`; *lā turri* `שאין להשיבו`; Sum. bára `דוכן`, za-pa-áĝ `שאון`.
**Splits:** *zāmânû* `צורר` here (`יריב` in the hymns), because BM fixed *māḫiru* `יריב` and AK has both.
**Changes to §13:** `באי־הבית` → `באי־הבתים` (É.MEŠ; so the love rituals); *ki.min* `כנ״ל` (the same); *kīma ša ginâ* `כסדר הקבוע` → `כפי הקבע` ("order" is not in the words; BM `של קבע`); `בּוֹרְסִפָּה` → `בּוֹרְסִיפָּה` (plene, as the hymns).

## Key findings

## Parallels index
