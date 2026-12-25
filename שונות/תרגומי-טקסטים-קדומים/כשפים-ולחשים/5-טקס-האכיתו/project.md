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
- 2026-12-25: AK drafted whole (340 of 340), compared section by section with SEAL's English and Thureau-Dangin's French, three readings; head and introduction written.
- 2026-12-25: independent review 2 (`review-AK.md`).

## Decisions

### Part 1 (AK), 2026-12-25
- **What was read before our own Hebrew.** 1–77, 217–234, 250–279 and 285–359, 385–471: the modern files only after our Hebrew of the section was on disk. 155–216, and parts of 245–249, 280–288, 360–382: SEAL's English was seen earlier by a slip (one command printed it); the lines were parsed anew from the forms, and the bullets say where SEAL could be wrong. For these the blind review is the only independent check.
- *N bēr mūši* `<N> בֵּרוּ של לילה`: the tablet does not say from which end of the night it counts; Thureau-Dangin takes it as before dawn.
- *-ku* is read as *-ka*, *-šú* as *-ša* where the goddess is meant; case endings are not pressed (396 *šá ilānu* `שבאלים`). No Sumerian line is repaired from the Akkadian beside it.
- 33: the 21 lines are 5–32 with each Sumerian line counted together with its Akkadian (so already Thureau-Dangin).
- **Who does what on day 5.** 338–345: the *šešgallu* calls, the *mašmaššu* scours, sprinkles, carries the censer, and does not enter the two cellas; 346–359 the *mašmaššu* in Ezida, and with the carcass to the river; 353 the slaughterer cuts off the head; 360–363 both stay out. 385–406 the *šešgallu*; 407–413 the craftsmen; 413–414 plural, no subject written. 415–421: "when he arrives" the king; all the verbs after it the *šešgallu*, who takes the insignia in, comes out, strikes, places the king behind him, brings him in, pulls the ears, makes him kneel; 422 the king speaks. 447 "when he has said" the *šešgallu*; 452 "his downfall" the king's.
- 374 *bīt ullalū* is read as the first line of the cry, its subjects the gods of 375–377 (as Thureau-Dangin; SEAL: an instruction).
- 437 *ú-šar-bi* (a preterite form) in the future, after 438. 434–446: the speaker is not named on the tablet.
- Followed the modern translations where we could not decide: 301–319 (*ḫuĝ* as an imperative), 316 and 333 (Sumerian as questions), 396, 447 (*kabat appi*). 26 is read as the tablet has it, without the edition's ⟨*ku*⟩: a third epithet of the god (review).
- Left open: *karri* (214), the place KI.IGI.ŠÚ.ÉRIN.DÙ (407, 409), *ḫalālu* D (343), *nagbe* (458), *ki šuššān* (453), most Sumerian lines.

## Proposals

### Part 1 (AK)
**Fixed strings (byte for byte):**
- The opening of a day: `בניסן, ביום ה<n>, <N> בֵּרוּ של לילה,`; `הששגלו יקום, ובמי הנהר יטבול`; `לפני בֵּל ייכנס, ואת מסך הפשתן לפני בֵּל (ובלתיה) … ירים`; `אל X את התפילה הזאת יאמר:`.
- The end of a prayer and the doors: `אחרי אשר אמר את האמירה (הזאת),`; `את הדלתות יפתח; באי־הבתים (כולם)`; `ייכנסו` (38 only: `יקומו`); `ואת פולחניהם כפי הקבע יעשו;`; `המקוננים והזמרים – כנ״ל.`
- `<n> שורות, נצורות אסגיל:`; `היָרֵא את X`; `כאשר <N> בֵּרוּ גבה היום`; `ל<craftsman> יקרא`; `… עליו ישים`; `הששגלו של אאומושה`; `בני האומנים כולם`.
- The prayers: `קְנֵה רחמים`; `האוחז(ת) ביד המוטל`; `האומר את חסדיך`; `אנשי־החסות`; `אדון הארצות`; `היושב(ת) באאואול`; `המאירה שבכוכבים` (as the treaty of Esarhaddon).
- The litanies: `X, … – {שומרית: אדוני, אדוני, נוּחַ!}` (15 copies), `X, … – {שומרית: "גבירתי" שמה}` (9 copies).
**Lemma → Hebrew:** *ramāku* `טבל`; *dekû* (a curtain) `הרים`; *nekelmû* `הזעפת פנים`; *zâzu* D `חילק`; *ûrtu* `צַו`; *saḫāru* D (the face) `הסב`; *alla* `זולת`; *aššu* `בשל`; *arratu*, *arāru* `מארה`, `ארר`; *šasû* (a craftsman) `קרא ל־`; *makkūru* `רכוש`; *imittu* (a cut) `הימין`; *iḫzu* `משבצת`; *eru* (of a palm) `ענף` (`כפה` was heard as a skullcap or a dome); *tūru* `רמץ`; *ṣâtu* `ימים רחוקים?`; *qatû* `הסתיים`; *wabālu* Š `שיגר`; *erēšu* D, *mēreštu* `חרש`, `חריש`; *namru* `זוהר`; *šarû* Š, *lapānu* D `העשיר`, `רושש`; *pušqu* `מצוקה`, *dannatu* `צרה`; *papāḫu* `חדר פנימי`; *kisalmāḫu* `החצר הגדולה`; *ḫâbu*, *ḫūbu* `מירק`, `מירוק`; *batāqu* (a head) `התיז`; *arāmu* `עטף`; *ikkillu* `זעקה`; *uṣṣuru* `צִיֵּר` (past, 379); *šumû* `צלי`; *kamāsu* Š `הכריע`; *qalālu* (noun) `קלון`; *salāmu* stative `מפויס` (`משלים` was heard as "completes"; *pašāru* N is `התפייס`, 246); *alāku* of tears `זלג` (as Gilgameš; "הלכו" was heard as "are gone"); *sapāḫu* `פיזר` (as BM; `הפיץ` is Genesis 11's word, and the line is about Babylon); *ezēzu* `זועם`; *labānu appa* `ליטף אף`; Sum. bára `דוכן`, za-pa-áĝ `שאון`, alim `תאו`, a-ra-zu `תחנון`.
**Splits by sense:** *kippatu* `חוג` (sky) / `חישוק` (the king's hoop, 302, 415, 448); *būrtu* `באר` (of the rivers) / `בור` (dug in the court); *paṭāru* "clear away" `פינה`, *piṭir paššūri* `שארית השולחן` (what is cleared away; `פינוי` was heard as "evacuation"); *appu* `אף` (468) / `פנים` (447, *kabat appi* `כובד פניו`); *ginâ* `תמיד` (adverb) / `קבע`; *šarāku* `העניק` / `מנחיל` (304, the line of Enūma eliš VII 1); *zāmânû* `צורר` (accepted).
**Names:** the planets as in the treaty (`שִׁחְטוּ`, `כַּיָּמָנוּ`, `צַלְבָּטָנוּ`, `דִּלְבַּת`); `העריץ` (*dāpinu*), `החץ`, `הקשת`, `העז`, `העגלה`, `חזה העקרב`; `דִּימֶּרַנְקִיאָה`, `מוּבּוּכֶּשְׁדָּה`, `שׁוּפָּה`, `נֶנֶגַר`, `נַמַּשּׁוּ`, `חֶגַלָה`, `בַּלְטֶשָׁה`, `אֵרוּ`, `אִיקוּ`, `אֲסַרֵּה`, `גִּיבִּיל`; `מַדָּאנוּ`, `אֵחוּרְסַגְתִּילָה`, `אֵסִיסְכּוּר`, `אִידַּחֵדוּ`, `כּוּנַּת־אֲמַסּוּ`.
**Gate bugs (the plain word stands in the line; the licence needed):** 249 `נהרה` ← *namirtu*; 323, 377 `תחנון` ← Sum. `a-ra-(zu)`. `notes` flags `מרים` "lifts" as Numbers 5's word.
**Slips of the edition:** lemmas *nāru* "musician" for the river (2, 358, 408), *šumûm* "roast meat" for *šumātu*, *šumu* (33, 262), *samnum* "eighth" for *šamnu* (350, 457), *salāmu* for *šalāmu* (339, 346), *pānum* "basket"; the English of 327 "earth" for the tablet's heavens.

## Key findings

### Part 1 (AK)
- A god's inside is the sky: "the wide heavens are the whole of your liver" (18). His look fells, commands and pities (12, 21, 24).
- The prayer itself is guarded: its lines are counted, and only the *šešgallu* may see it (33–35); the *šešgallu* in turn may not see the scouring (364–365).
- The stars are one address: fifteen names, each called "my lord" and asked to rest; nine, each named "my lady" (301–332).
- The king loses his insignia before he is struck, and gets them back before the second blow. He says that he struck no citizen's cheek, in the very words of the blow (419, 426).
- The tears are an omen read in the stative: Bēl *is* at peace, Bēl *is* angry (450–451).
- The tablet does not say why the two figures are thrown on the embers (216), why Anu's crown is covered (284), or anything of sins or blood at the sheep (354).
- The Bible: *bīta ukappar* and `וְכִפַּרְתֶּם אֶת הַבָּיִת` (354; Ezek 45:20), the same verb and object, in the first month; the carcass and its carrier kept outside (359–363; Lev 16:22, 26), with the differences; measuring the sea (241; Isa 40:12); treading on the sea among the stars (313; Job 9:8); "ate the pieces of" (258; Dan 3:8); the ruler's cheek (419; Mic 4:14).

## Parallels index
