# Review of MA (Marduk's Address to the Demons), reviewer 3, 2026-12-25

**Pass 0 was blind for all 245 lines**: `data/MA--blind.txt` was complete on disk before any file with our Hebrew, `project.md`, renderings §13, the points, `MA--modern.txt` or `sources/eBL/Marduks-Address-SB/` was opened.
**`>` lines changed:** pass 1 (fidelity) 9; pass 2 (consistency) 1; pass 3 (the Hebrew alone) 15; 25 different lines in all.

## Notable changes
1. MA.105'–109': `השבעתי אתכם באסלוחי, …` → `השביע אתכם אסלוחי, …`. *utammī* is first or third person. The five lines continue five of *lissuḫkunūši Asalluḫi* (the god as subject), and in four of them the oath has its own word, *nīš DN*; "by Asalluḫi, by the life of Ninurta" doubled it. So also eBL. The other reading stands in the note. 118', 121' (no subject, an accusative) stay first person.
2. MA.8': `מתגרדים` → `מגרדים`: *ekēku* Gtn, not the reflexive; the wolf itched.
3. MA.89: `בגבול הכול` → `עד גבול הכול`: *ina pāṭ gimri*, "over the whole extent".
4. MA.105: `האל של` → `(האל) של`: *ša* only; an addition without brackets.
5. MA.113': `בשער הגדול של הארץ הרחבה` → `בשער הארץ הרחבה`: no "great" in the line (*abullu*).
6. MA.75: `באלים` → `בין האלים`, as 106 (*ina* "among").
7. MA.45: `במקום חוצפה לא יֹאמַר` → `במקומה של חוצפה אינו אומר (דבר)`: heard as "instead of insolence".
8. MA.120': `לא תסובבו ותסובבו` → `לא תסובו ולא תסובו`: a doubled verb after one `לא` says "do not turn, and do turn".
9. MA.22': the verb moved before its two objects: "a fine young man … seek" read them as the subject.
10. MA.99': `בין חברים יְשֵׁנִים` → `יְשֵׁנִים בין חברים`: "among old friends".
11. MA.24': `חוקר הפה של האנושות` → `החוקר את פיה של האנושות`: a dental researcher.
12. MA.40': `*משתתקים*` → `*קופאים*`: "fall silent", right after the lines on the mouth; the lemma is "be paralysed".
13. MA.47: `בדעתו נבנה` → `בדעתו שלו נבנה`: heard as "is built in his mind".
14. MA.115', 123', 124', 101, 26, 87'–88', 125': vowels only (see the last section).

**Notes:** 36', 106' ("other copies" → one tablet, which adds a line); 117 and the key findings (the verb is not "held back": 118 has one); 40' (a guess about imitation cut); the introductions of the first section and of "before the sick man", "like an ox" ("six big noisy animals": one is the badger). Added where we part from eBL without a word: 14, 64, 91, 15', 20', 21', 84', 112', 118'.

## The iteratives
Doubled and rightly so (Gtn, Ntn, Dtn, Štn): every *-tana-* / *-tene-* form of 4'–83', and 90; also 11' *tattallallâ* (irregular, probably *neʾellû*; starred). Not doubled and rightly so: G 28', 29', 37'; Dt 34', 35', 42'–44' (34', 35' could be a contracted Dtn); Gt or N 41'; Š 46', 84'; the statives 76'–78', 86'–93', 99'.
12' and 13' are one form: the tablets write *-an-bi-ṭu* in both; the edition's normalization differs, the Hebrew rightly does not. 53'–55' (Gtn) against 14', 62' (Ntn) of *ṣalāmu*: the Babylonian tablets have the Ntn in 53' too.
The participles 93 *muttakkipu*, 108' *muttašrabbiṭu* are titles and are not doubled, as Maqlû's *muttalliktu*.

**Read aloud:** the frame carries. Lines that stopped the reader and were mended: 8', 22', 24', 40', 87', 88', 99', 120'. Still heavy, left because the frame or the Akkadian asks for it: 33' (no object), 46' (`נְהָמָה משמיעים`), 76'–78' (`אל הנהר טבוחים`), 85' (`פוקד אין לכם`), 14', 53', 62' (`משחירים` can be transitive).

## Open points
- 9 *ukkiš*: "make off" (with NinNA14's *ayyābu*) or "drive off the enemy" (BM1.7, translated so there).
- 20', 72' *asurrû*: `ביב` (Maqlû) or "the foot of the wall" (`תחתית הקיר`, the pre-canonical DG, AN; eBL). Kept, with a note.
- 29–30: Sirsir and Laguda as those who name him, or as his own names. 31 *atû*. 81 *mušassik*: the line follows the variant *mušamsik*; the note says so.
- 18', 73', 65, 71' stay `…`; 11', 40', 58', 61', 67, 85, 95, 126' stay starred.
- 5', 7', 23' `חוקר` for the demon sounds like a detective; kept because the god has the same word (27, 86). Maqlû has *ḫayyāṭītu* `מְרַגֶּלֶת`: for the lead.
- 125' `מוברחים` can be heard as "smuggled"; the verb is fixed (*ṭarādu*), so a footnote.

## Rows of §13 that need a change
- §13.3 and §13.5 MA: *utammīkunūši Asalluḫi* → `השביע אתכם אסלוחי, …` (5); `השבעתי אתכם ב…` (2: 118', 121').
- §13.5 MA: *ekēku* `התגרד` → `גירד`; add *šamāmu* `*קפא*` (the hymns have `קפא` for *šuḫarruru*: a split by corpus); *abullu* of the netherworld `שער`, like *bābu*.
- **Gate:** the formula `conj` in `incant_tools.py` accepts only `השבעתי…` for *utammīk-*; it must also accept `השביע אתכם אסלוחי`. `verify MA --strict` reports exactly these five lines (105'–109').

## Every changed label
26, 45, 47, 75, 89, 101, 105, 8', 22', 24', 40', 87', 88', 99', 105', 106', 107', 108', 109', 113', 115', 120', 123', 124', 125'.

## Words heard as other words
`שערכם` ("your hair", with `יאחז`!) → `שַׁעַרְכֶם`; `בצל` ("onion", after the incense) → `בַּצֵּל`; `בשביל` ("for") → `בַּשְּׁבִיל`; `במהלך` ("during"), `ובמעמד` ("in the presence of") → `בַּמַּהֲלָךְ ובַמַּעֲמָד`; `הכפות` ("the palms", after `בידיו`) → `הַכָּפוּת`; `הדך` → `הַדַּךְ`; `הזוהר` ("the radiance") → `הַזּוֹהֵר`; `מחוצים` ("from outside") → `מְחוּצִים`; `נסוחים` ("worded") → `נְסוּחִים`; `במקום` + noun ("instead of"); `חברים ישנים` ("old friends"); `משתתקים` ("fall silent"); `מתגרדים` ("itch").
