# Review of Darius's other inscriptions (NA, NB, NC, NE, PD, PE, PH, SE, SF, SA, ZC; 177 units), reviewer 2, 2026-12-28

**Order.** Pass 0 was blind for all 177 units: the reading (`data/<KEY>--blind.txt` in the scratch folder) was on disk before any Hebrew of ours was opened. NB was written before XL, NA before SE. Then three separate passes, rank 3 (Livius), the coordinator's guesses.

**`>` lines changed:** pass 1: 34; pass 2: 5; pass 3: 17 (47 different lines); after rank 3 and the guesses: 0. Livius has no page for SA and ZC: not compared.

## Notable changes
- SE 5.4: `אחר כך עשיתי [חומה] אחרת, [משם] ועד ….` → `משם והלאה, אחר כך, עשיתי [חומה] אחרת.` The line had a gap that the text does not have.
- SE 4.3, 4.4: `האחת את האחרת` → `האחד את האחר`: masculine forms, so men and not lands (Livius: "people"); note.
- SE 2.1: the brackets now stand where the words are lost (`מלך המלכים` is whole, `[עד]` is not).
- SE 4.2: `עשוי רע` → `מעשה רע`, as `renderings.md` § 4. Note: "good" is a restoration.
- PE 1.1: `הארצות הרבות האלה` → `הארצות הרבות`: no "these" in the Persian.
- PE 2.2: `יראו` (heard "they will see") → `אשר יָרְאוּ`; the relative had been dropped.
- PD 2.2: `זאת הארץ, פָּרַס,` → `הארץ הזאת, פָּרַס,`: it is the subject of "fears no other" in 2.3.
- PD 2.3: `מפני אויב` → `מפני אַחֵר`, the same phrase as PE 3.2.
- PD 3.5: `זאת המתת אשר מבקש אני` → `את המתת הזאת מבקש אני`: no relative.
- SA 1.5: a purpose clause (`למען`) → `לכן, מי אשר יראה אותה לעתיד, לו [ייוודע] כי`.
- SF 3.9, 4.2: `פקדתי`, `פוקד` → `פֻּקַּד`: the passive stays.
- SF 3.13: `החפר … באחד … באחר` → `נחפרה (האדמה) … (במקום) אחד … (במקום) אַחֵר`.
- SF 3.4: `היו אבי … שניהם חיים` → `אבי, וישטספה, ואַרְשָׁם, סבי – שניהם היו חיים`, as XF 3.5.
- NB 2.5: an added `גם` out. NB 2.18: `וזה עוד` → `זה שוב`.
- NB 2.7: `איש שקר איני אוהב` (heard "I am not a man of lies") → `את איש השקר איני אוהב`.
- NB 2.9: `איש העמל` (heard "man of toil") → `איש אשר עָמֵל`.
- NB 2.28: `[ששמעו] אוזניך` → `[שנשמע] באוזניך`; "that too" had been dropped.
- NE 1.2: `אלה הסכים` → `זה הסַכִּי`: "this", as in every other caption.
- Stars where our own gloss has "?": NB 2.21, 2.31, NC d.1, PD 3.2, 3.5, 3.6, PE 3.4, SE 5.3.

Headings of NB: "the gifts" and "what the king loves" said more, or less, than the lines. Introductions: not every inscription opens with the creation; NB ("whom he believes", "his anger"); PH ("DH" is a KEY of ours for another text); NE has 18 of the 30 captions, and now says so.
Notes: NA 4.3 (a restoration that the base does not have) out; NA 4.7 ("thirty men, in the dress of their lands") cut to what DNe says; SF 3.32 ("every material from another land"); SE 3.6.

## Open points
- NA 3.5, SE 3.5: "my law held them", or passive, "by my law they were held"; the form in NA looks passive, the clitic "them" speaks for the active.
- NB 2.13: "until he hears" by our form; Livius has "I hear", as XL.
- NB 2.19–2.21: how the clauses hang together; Livius takes them as one sentence.
- PE 3.4: *Aurā*, a god or "down here".
- NA 4.6 `ואם` renders "if" with *-patiy*.
- NA 2.2: that "Iran" comes from *ariya* has no source on disk that I looked for.

## Corrections for the tables (the coordinator's)
- `lexicon.tsv`: *abara* is 3pl in PE 2.2, SE 3.3, SF 3.19, and *atarsa* in PE 2.2; *naipatimā* stands under *apiy*, it is *naiy* + *patiy*; *adāraiya* in SA 1.5 is active.
- `hebrew.tsv`: *bar-* + `יבא`; then the escape at PD 3.2 can go. *bav-* at SF 3.13 has an escape.
- `renderings.md` § 4: *frataram* `נַעֲלֶה`; *hacā aniyanā* `מפני אַחֵר`; *fra-mā-* `פֻּקַּד`.
- `persian_tools.py rank3` prints only the first 5,000 characters of a page: NA § 4–5, NB from 2.14, SE § 4–6, SF from 3.13, XF from 4.4 and XH § 4–5 never appear. I read them from the pages themselves.

## Words heard as other words
`יראו` "they will see"; `יראה` (fears) "will see"; `תיראה` "you will fear"; `ייראה` "he will fear"; `אחר` "after"; `הודע` "was made known"; `נעלה` "we shall raise"; `יפגע` "will be hurt"; `העמל` "the toil"; `מזקנה` "from an old woman"; `שמור` "guard!" / "guarded"; `רגלי` "my foot"; `עם העם`; `דריוש מלך` "Darius reigned"; `פוקד`.

## Every changed label
NA 3.6, 5.6. NB 1.1, 2.5, 2.7, 2.9, 2.10, 2.11, 2.12, 2.13, 2.15, 2.18, 2.21, 2.24, 2.27, 2.28, 2.31. NC d.1. NE 1.2. PD 1.1, 1.3, 2.2, 2.3, 3.2, 3.5, 3.6. PE 1.1, 2.2, 3.2, 3.3, 3.4. PH none. SA 1.4, 1.5. SE 2.1, 4.2, 4.3, 4.4, 5.3, 5.4. SF 3.4, 3.9, 3.13, 3.20, 3.23, 3.28, 4.2. ZC 3.5.
