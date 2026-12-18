# Project: the Ugaritic letters (KTU 2: 51 letters)

Round 9, run 5 (2026-12-18). Coordinator: the run's session; translators as sub-agents, one at a time, each with
`../translator-brief--ugaritic.md` (its §10 for this run).

## Scope

The correspondence of the last generations of Ugarit (13th – early 12th c. BCE), the city's "unguarded voices" (plan:
`../../translation-program.md`, Round 9 run 5; levant-arabia-03): the king to the queen his mother, servants to their
lady, the Hittite overlord and his officials, the kings of Tyre and Cyprus (Alashia), merchants and family. **The
selection** (measured by script on CUC, 2026-12-18): every KTU 2 tablet of **six lines or more** whose lines are **at
most 20% heavily lost** (a line is "heavy" when its lost or restored letters outnumber the certain ones), plus 2.73
(22%) – 51 letters, 1,030 lines:

2.5 2.8 2.10 2.11 2.12 2.13 2.14 2.15 2.16 2.17 2.26 2.30 2.32 2.33 2.36 2.38 2.39 2.40 2.42 2.49 2.60 2.61 2.62 2.63
2.64 2.68 2.69 2.70 2.71 2.72 2.73 2.75 2.80 2.82 2.84 2.85 2.86 2.87 2.88 2.89 2.90 2.91 2.97 2.98 2.101 2.103 2.104
2.108 2.110 2.111 2.112

Left out (recorded): the 54 other KTU 2 tablets (shorter than six lines, or more than 20% heavy: 2.1, 2.4, 2.7, 2.24,
2.35, 2.47, 2.77, 2.99, 2.100, 2.107 are the nearest, 23–30%).

## Base text and versions

CUC v0.2.8 (KTU³); CUC has human-reviewed parses for 2.10–2.16 and 2.38 (partly empty). DULAT. Rank 3 (not in the
folder; never quoted verbatim): Pardee in *COS* III and *The Ugaritic Texts and the Origins of West-Semitic Literary
Composition* / his letters' editions; Hawley (2003, the letter formulas); Cunchillos (1989, *TO* II).

## Line numbering

KTU's (= CUC's): the obverse and reverse continue one count (`### <line>`; the side is in `data`).

## Decisions (coordinator, before the first line)

- The letter formulas: renderings §13.3 (drafts; the first translator fixes them after reading five letters; checked by
  script, scoped to the 2.x keys).
- Order of translation: the royal family letters first (2.13, 2.30, 2.11, 2.12, 2.16 …), so the formulas are fixed on
  the fullest examples.

## Progress log (coordinator)

- 2026-12-18: keys in `ugarit_tools.py` (project 9), renderings §13, gates tested (`selftest`).

## KTU 2.5–2.64 (letters, part A: 25 letters, 460 lines)

Translator 4 of Round 9 run 5, 2026-12-18 (part A; part B follows after the merge). Drafted in the order 2.13, 2.30,
2.11, 2.12, 2.16 (the formula letters), 2.14, 2.15, 2.10, 2.5, 2.8, 2.17, 2.26, 2.32, 2.33, 2.36, 2.38, 2.39, 2.40,
2.42, 2.49, 2.60, 2.61, 2.62, 2.63, 2.64. Unvocalized and plene from the first character (names at first occurrence,
§5.3 words and ambiguous words vocalized).

### Scope
- 2.13 (18): the king to "the queen, my mother"; formulas; "Ṯ(y)ndr"; "the face of the king shone on us". Whole.
- 2.30 (24): the king to the queen mother; the courier Ysny; "if Ḫatti goes up … send I will send"; "put nothing in your heart". Whole (ll. 1–11 damaged edges).
- 2.11 (18): Talmiyanu and Aḫatmilku to "my mother, our lady"; formulas only. Whole.
- 2.12 (15): Talmiyanu to "the queen, my lady"; "seven times and seven times"; formulas only. Whole.
- 2.16 (20): Talmiyanu to Ṯarriyelli his mother: "I entered before the Sun, and the face of the Sun shone on me". Whole.
- 2.14 (19): Iwrdn to Iwrpḫn "my son, my brother": ask Ṯarriyelli whether she said my name to the king. Whole.
- 2.15 (10): Gnryn to Milkyatnu: "be gracious to me before the king", a permit for oil. Whole, obscure.
- 2.10 (19): Iwrdr to Plsy: "crushed, they were crushed"; "the hand of the gods here is like death, very strong". Whole.
- 2.5 (7): a short note "to the head of …"; mostly unread.
- 2.8 (6): line ends only.
- 2.17 (16): (address lost) "I did not bring the ḫbṯ-men nor their silver"; Pġsdb the šml; "my lord the skn". 10–16 broken.
- 2.26 (21): the king to Ḥyil: wood for the house of Dml, quotas on Ar, Ubrʿy, Mlk, Atlg; "do not overcharge".
- 2.32 (11): second halves of lines: talents of copper, "all your price".
- 2.33 (39): Irrṯrm to the queen: the enemy in Mukiš, Mount Amn, the 2000 horses, "enemies pressed me". 1–19 begin broken.
- 2.36 (22): Puduḫepa, queen of Ḫatti, to Niqmaddu: gold of the tribute, "you did not come to me", the road (toll) of Egypt, Nuḫašše, the king of Carchemish. Edges broken.
- 2.38 (27): the king of Tyre to the king of Ugarit "my brother": the ship sent to Egypt caught in "a mighty rain", grain saved, ship stripped at Acco. Whole.
- 2.39 (35): the Sun to ʿAmmurapi: "a servant, his sglt, are you"; "a year, two years – why do you not come?"; "there is no food in your land" – "the Sun will perish"; "the enemy is upon us". 22–31 broken.
- 2.40 (19): Ṯpṭbʿl to the king from Lwsnd (Lawazantiya?): "I watch with the king"; the king of Syr fled.
- 2.42 (27): the "chief of the hundred" to the king: prayer to Baal Ṣapan, Šapšu ʿlm, Athtart, Anat and the gods of Alṯy for Nimmureya (Amenhotep III); ten times sent; minas; ships and merchants. 14th c.
- 2.49 (15): "word of the king to the king …"; mostly short broken lines.
- 2.60 (6): six one-word lines.
- 2.61 (13): to Ġrdn "my lord": the ḫrn-man struck the guard, plundered the town, burnt the grain on the threshing floors, the vineyards destroyed; "know, know!". Whole.
- 2.62 (17): short broken lines: the Manda, vessels taken, rods and messengers.
- 2.63 (16): Wrbl to the king: "why did you not send one to ask after my well-being?". 11–16 broken.
- 2.64 (20): two letters on one tablet to Yabninu: Talmiyanu "your son" (1–8), ʿAbdilt "your servant" (9–20).

### Sources consulted
- CUC v0.2.8 through `ugarit_tools.py data` (machine parses; CUC's "reviewed" parse is empty in all these letters but 2.38);
  DULAT through `ugarit_tools.py dulat`; `lex`, `lexmap`, `pars`, `grep --all`; the Akkadian/Sumerian letters of
  `../../קולות-היום-יום/3-מכתבים/` for the address formula. Rank 3 (Pardee, Hawley, Cunchillos) not in the folder: no
  wording quoted; readings named only in general ("the usual reading"). No RS numbers given (none on disk; removed from
  the drafts).

### Decisions
- **The formula table** (Proposals, first item) – fixed after the five formula letters, then copied byte for byte.
- **špš as the Hittite king's title** (2.16, 2.36, 2.39, 2.40): `הַשַּׁפְּשׁ` – the corpus's form of the name, with the
  article as a title (`שֶׁמֶשׁ` is "never" by renderings §5.1); every first occurrence per file has a note "the Sun, the
  Hittite king's title (dUTU-ši, 'My Sun')". The goddess in a list (2.42:7 *špš ʿlm*) stays `שַׁפְּשׁ` without article
  (`שַׁפְּשׁ עוֹלָם`). 2.39:21 *špšn tubd*: the verb is feminine – the title keeps the goddess's gender (noted).
- **Names:** persons with *-u* where the reconstruction has it (as `נִקְמַדּוּ`): `תַּלְמִיָּנוּ`, `אֲחַתְמִלְכּוּ`,
  `גַּנְרִיָּנוּ`, `מִלְכְּיַתְנוּ`, `נוּרָנוּ`, `יַבְנִנּוּ`, `גַּרְדָּנוּ`, `אִלְתַּחְמוּ`; Hurrian and other foreign names as
  read: `אִוְרִדֶּן`, `אִוְרִפְחֶן`, `אִוְרִדֶּר`, `פִּלְסִי`, `תַרְגְּדָס`, `כַּלְבִּיָּה`, `אִיתְלוּם`, `פַּגְסִדּוּב`,
  `חַיְאִל`, `אִרִּתַרּוּמָה`, `פּוּדוּחֶפָּה` (Puduḫepa), `תִּפְטִבַּעַל`, `וַרְבַּל`, `עַבְדְּאִלַּת`, `יַסְנִי`; the corpus's
  `תַּרְיֶלִּי`, `נִקְמַדּוּ`, `עַמּוּרָפִי`. Gods: `דַּמַּל` (2.26). Places: biblical forms `צוֹר`, `עַכּוֹ`, `מִצְרַיִם`,
  `כַּרְכְּמִישׁ`, `צָפוֹן`; transcribed `אוּגָרִית`, `אַלַתִּי` (§13.1, Alashiya; Elishah of Gen 10:4 / Ezek 27:7 in a
  note only), `מוּגִּשׁ` (Mukiš), `נוּחַשֶּׁה` (Nuḫašše), `לַוְּסַנְד` (Lawazantiya?), `סִיר`, `אָר`, `אוּבְּרַעְיָה`,
  `אַתְלַג`, `קַט`, `עֵרְיָה`, `תִּינְדַּר` / `תִּידַר` (one place, 2.13, 2.30, 2.33), `הַר אַמָּן` (Amanus; Song 4:8 `אֲמָנָה`
  in a note only), `נִמּוּרְיָה` (Nimmureya). All plene in the strip (`נֻ` → `נוּ` etc.).
- **One lemma, one Hebrew (new):** *ḫbṯ* `חָפְשִׁי` [cognate]; *uḏr* `רץ`; *dḥṣ* `דאג`; *yḥl* `התייאש` (the Hebrew
  cognate `יחל` means "hope": noted); *mhk(m)* `מאומה`; *mnm* `כל` (formula and outside); *kll* `הכול`; *hlny* /
  *hnny* `פֹּה`; *hln* `הֵן` (as *hl*); *iky* `איך` [cognate]; *lḥ* (II) `לוח` [cognate]; *šml* `סוחר`; *mkr* `מוכר`
  [cognate]; *skn* (I) "prefect" `סוֹכֵן` [cognate, Isa 22:15] (apart from §12.2's *skn* stela `מצבה`); *sglt* `סְגוּלָּה`
  [cognate]; *uk* `אַךְ` [cognate] (`אָכֵן` stays *l* III); *šil* `שואל`; *bnny* `מתווך`; *tmtt* `צוות`; *gšm* `גשם`;
  *škḥ* N `נמצא` (`שכח` false friend); *ʿry* `ערום` (1.16's precedent); *dn* (II) `כלי`; *kkr* `ככר`; *ṯlṯ* (V)
  `נחושת`; *mn* (III) `מָנֶה`; *ʿšrid* `עשר פעמים`; *ṯnid* `פעמיים`; *mit* `מאה`; *amṣ* `אמיץ`; *ḫrd* `משמר` (1.103);
  *ʿtq* `נעתק` (§12.7); *hbṭ* `חבט`; *šll* `שלל`; *bʿr* `בער`; *ul* `כוח` (`חיל` is *ḫl*'s); *byt* `לן`; *nwr* `האיר`;
  *idn* `רשות`; *ʾṯr* (vb) `*צעד*`; *iblbl* `*שליח*`; *ʿlṣ* `עליצה`; *qrt* `קריה`; *dbr* (I) `דבר` (plural, apart from
  *tḥm* `דְּבַר` in the formula: noted split).
- **Readings against CUC's machine parse** (each in its פירוק): 2.13:16 *l* asseverative; 2.30:16 *ḫt* = Ḫatti (not
  "break"), 2.30:17 *ʿl* = *ʿly* "go up"; 2.10:6 *klby* a name (not "my dog"); 2.10:12 *p* "here", *kmtm* "like death";
  2.10:13 *ʿz* "strong" (not "goat"); 2.17:1 *ḫbṯ* adj. (not "flee"); 2.26:10 *ar* a town (not "light"); 2.33:26 *ytnhm*
  one word (the divider is deleted); 2.38:25 *ʿryt* 3 f. (the ship); 2.61:12 *ḫlqt* 3 f. (the town); 2.64:10 *rgm*
  imperative.

### Open decisions for the user
- 2.33 *ṯh* (DULAT "neighbour") rendered `*השכן*` in italics in three lines: the sense of the whole passage depends on it.
- 2.13 / 2.30 *t(y)ndr* (= 2.33 *ṯydr*): kept transcribed, in italics.
- 2.42: dated by Nimmureya to the 14th century (Amenhotep III) – the head says so; whether the writer is in Alashiya
  (the gods of Alṯy) or on the way to Egypt is open.

### Progress log
- Drafted all 25 letters, each saved, filled and `verify`ed as drafted; intros for all 25; the project head written.
- Pass (a) fidelity: brackets checked by script against CUC (whole words in `[ ]` only where the stem is restored; 2.36,
  2.42 fixed); 2.39:32 an addition removed; 2.15:7 person corrected (3 sg. with Gnryn as subject).
- Pass (b) consistency: `lexmap` over the letters (one Hebrew per lemma; *iky* aligned to `איך` in 2.14; *qrt* `קריה` in
  2.49; *byt* lemma fixed in 2.33); formulas checked by `verify` (0 departures); the repeated lines (2.14 10/15, 11/16)
  identical.
- Pass (c) Hebrew: read the generated `translation-<KEY>.rtl.md`; needless niqqud removed (2.13); qubuts in names made
  plene (`נוּחַשֶּׁה` – the unvocalized `נחשה` had tripped the `נחש` gate, correctly: the plene spelling is the fix);
  the `אלה` trap fixed with `הָאֵלֶּה` (2.33).
- `build <keys>`, `verify <keys> --strict` → 0 problems; `check_bible_quotes.py 9-מכתבים/*.rtl.md` → 0 (one remembered
  verse, Gen 31:7, caught by the checker and corrected).

### The text on its own terms
- 2.13, 2.30, 2.16: **the queen mother** – the king falls at his mother's feet, reports his journeys to the Hittite court,
  and calms her: "do not be distressed, put nothing in your heart", "let mother rejoice greatly and do not despair".
- 2.12, 2.64: **letters that are only formulas** – fourteen prostrations "from afar" and a request for word: the letter
  as an act of loyalty, the body replaced by the written gesture (`מרחוק` says so).
- 2.16:8–9, 2.13:17–18: **the shining face** of the overlord – "the Sun" (a title that keeps the goddess's gender, 2.39:21)
  whose face shines on the vassal.
- 2.39:7, 12: **the vassal as property** – "a servant, his *sglt*, are you"; and in return "his lord guards (him)".
- 2.36, 2.39: **the empire's complaints** – "you did not come to me", "a year, two years"; tribute in gold; and at the end
  hunger: "there is no food in your land … the Sun will perish".
- 2.10:11–13: **the plague** as "the hand of the gods … like death, very strong".
- 2.38: **the sea** – a ship to Egypt, a winter storm, a crew that saves the grain, a neighbour king who returns everything,
  a ship "naked" at Acco.
- 2.33, 2.61, 2.39:31, 2.62: **the end** – the enemy in Mukiš, horses demanded, "enemies pressed me, I will not leave my
  wife and my boys before the enemy"; grain burnt on the threshing floors, vineyards destroyed, "our town perished – know,
  know!"; "the enemy is upon us".
- 2.14, 2.15, 2.63: **the court as a web of favours** – reaching the king through the queen, "be gracious to me before the
  king", a permit for oil, and the duty to "ask after (someone's) peace".
- 2.26: **administration** – wood for a temple laid on villages by quota, and an official told not to overcharge.

### Key parallels
- 2.39:7, 12 *sglt* = `סְגֻלָּה` (Exod 19:5, Deut 7:6): the vassal as the overlord's property – [cognate].
- 2.12:8 "seven times and seven times" ↔ Jacob before Esau, Gen 33:3 – [equivalent] (genre formula).
- 2.13:13 *šlm* … *rgm ṯṯb* ↔ Gen 37:14 `רְאֵה אֶת שְׁלוֹם אַחֶיךָ … וַהֲשִׁבֵנִי דָּבָר` – [cognate].
- 2.16:9, 2.13:18 the shining face ↔ Prov 16:15, Num 6:25 – [equivalent].
- 2.10:12–13 "the hand of the gods here, like death, very strong" ↔ 1 Sam 5:11 (`כָּבְדָה מְאֹד יַד הָאֱלֹהִים שָׁם`) and Song
  8:6 (`עַזָּה כַמָּוֶת`) – [equivalent] / [cognate].
- 2.30:22–24, 2.38:26–27 "put nothing in your heart" ↔ 2 Sam 13:20 `אַל תָּשִׁיתִי אֶת לִבֵּךְ` – [cognate].
- 2.33:27 "enemies pressed me" (*šṣq*) ↔ Deut 28:53 `אֲשֶׁר יָצִיק לְךָ אֹיְבֶךָ` – [cognate].
- 2.61:9 grain and vineyards burnt (*bʿr*) ↔ Judg 15:5 – [cognate].
- 2.63:8 "one who asks after my peace" ↔ 1 Sam 25:5 – [cognate]; 2.17:8 *skn* ↔ Isa 22:15 `הַסֹּכֵן` – [cognate].

### Lines shared with other tablets
- The formulas are copied across the 25 letters (table below); `pars` shows them; `verify` reports 0 differences.
  Deliberate variations follow the Ugaritic: dual *qlny* `נפלנו`, *ʿmny* "with us (two)" `עמנו` (2.11), plural address
  `ינצרוכם` not needed yet; `מלה תָּשִׁיב` for the prefix form *tṯṯb* (2.12, 2.16).
- 2.13:5 = 2.30:4; 2.13:7–8 = 2.30:6–7 = 2.38:4–5 (in part); 2.14:10–11 = 15–16 (identical Hebrew).

### Proposals for the shared renderings
1. **The letter formulas (renderings §13.3, fixed):**

| Ugaritic | Hebrew (fixed) | Reason / change from the draft |
|---|---|---|
| *l X rgm* | `אל X אמור:` (unvocalized, as in the Akkadian letters; `אֱמוֹר` only in 2.13:2, the first) | byte-identical with the Akkadian/Sumerian letters of קולות-היום-יום (`אל אחיי אמור:`): one formula across languages; the draft's defective `אֱמֹר` written plene |
| *tḥm X* | `דְּבַר X:` | as drafted; vocalized (unvocalized `דבר` reads "spoke") |
| *l pʿn X … qlt* | `לרגלי X … נפלתי` (`נפלנו` for dual *qlny*) | as drafted |
| *šbʿd w šbʿ(i)d*; *ṯnid šbʿd* | `שבע פעמים ושבע פעמים`; `פעמיים שבע פעמים` | as drafted; *ṯnid* added |
| *mrḥqtm*, *mrḥqm* | `מרחוק` | as drafted |
| *yšlm lk*; *l X yšlm* | `יהי לך שלום!`; `לX יהי שלום!` | as drafted (the verb by its noun: `יִשְׁלַם` reads "be paid") |
| *ilm tġrk tšlmk* | `האֵלִים ינצרוך, ישלימוך!` (*ily ugrt*: `אֵלֵי אוּגָרִית ינצרוך`) | as drafted; unvocalized `ינצרוך` covers m. and f. |
| *hlny / hnny ʿmny kll šlm* | `פֹּה, עמדי, הכול שלום` (with *ʿmn* / dual *ʿmny* `עמנו`; with *mid* `הכול מאוד שלום`) | **revised:** *hlny* / *hnny* `פֹּה`, not `הִנֵּה` – the two forms fill one slot (2.11:10 vs 2.13:9), DULAT gives *hnny* "here", and the formula is a here/there pair with *ṯmny* `שם`; `הִנֵּה` stays *hn*'s, `הֵן` *hl*'s (and *hln*'s). `עמדי`, not `עמי` ("my people") |
| *ṯmny / ṯmt ʿm X mnm šlm* | `שם, עם X, כל שלום –` | **revised:** *mnm* is an indefinite pronoun ("whatever, all that"), not a question: `כל שלום`, not `מה שלום` (a question) nor the draft's dash-less string |
| *rgm ṯṯb (l X)*; *rgm tṯṯb* | `מלה הָשֵׁב (לX)`; `מלה תָּשִׁיב` | as §13.8 |
| *adt*, *adn*, *bʿly* | `אדונתי` (`אֲדוֹנָתִי` first), `אדוני`, `בַּעֲלִי` | as drafted |
| *špš* (the Hittite king) | `הַשַּׁפְּשׁ` | new: title with the article; the goddess `שַׁפְּשׁ` |

2. The new one-lemma renderings and names listed under Decisions above (binding for part B).
3. **Gate note (no change asked):** a name with qubuts strips to a reserved string (`נֻחַשֶּׁה` → `נחשה` hit `נחש`); the
   plene spelling `נוּחַשֶּׁה` is right anyway – a reminder for every translator to write names plene.

### Lessons for the guidelines
- **A formula's slot can be filled by two lemmas** (*hlny* / *hnny*): fix the formula by its slot and its partner (here /
  there), not by one lemma's dictionary gloss.
- **A name written with qubuts strips to a defective string that a gate can read as a word**: write names plene from the
  first draft (`נוּ`, not `נֻ`).
- **A place name hidden as an "unknown word"** in one letter (*tyndr*) was identified by another letter (*ṯydr*, "the
  king spent the night at"): read the whole group before fixing an unknown word's note.

## KTU 2.68–2.112 (letters, part B: 26 letters, 570 lines)

Translator 4 of Round 9 run 5, 2026-12-18 (part B, after the merge of part A as renderings §13.10). Drafted in the
order given (2.68 … 2.112); each saved, filled and verified before the next; unvocalized and plene from the first
character (names at first occurrence and §5.3 words vocalized; names plene, no qubuts). `freq` run first; every
shared lemma follows part A's Hebrew (`lexmap`).

### Scope
- 2.68 (17): Urġtṯb to the queen, his lady: formulas only (9–13 restored).
- 2.69 (7): fragment ("ten … the king … from afar … to them").
- 2.70 (29): Pnḥṯ and Yrmhd to their lord Ydrm: Bn-ʿYn questioned the lord's maid, she "denied it" (*kḥd*), he took two shekels from her; the servants get no food; "all that your servant has".
- 2.71 (19): Talmiyanu to Pzy: the store (*ʿdn*), "put nothing in your heart until I come", "give to the merchant".
- 2.72 (45): the king to his mother: the guards she keeps sending, "my heart is broken"; the daughter of the king of Amurru – Yabninu brought 100 (shekels of) gold to the king of Amurru and "took oil in his horn and poured it on the head of the daughter of the king of Amurru"; "all her sin". 1–9 restored, 33–45 broken.
- 2.73 (23): fragmentary late letter: caravans through the lands, "the land shall not perish", embers in my house, the queen's people, hunters and dyers.
- 2.75 (12): a servant to the king: a border with Carchemish; "and Baal knows".
- 2.80 (12): fragment: numbers, "arrived", "plundered".
- 2.82 (21): a son to the queen his mother: "six days I fought all the time … whether ʿAbdimilku lives or dies – I will fight!".
- 2.84 (24): to Gr: a sister, garments (*md*), oxen, a maid, "struck" – a family dispute.
- 2.85 (37): two letters of ʿZilt: to Urtn and Bḏmr (plural greeting formula) and to "my father, my sister".
- 2.86 (24): Anntn to his lord Ḫḏmrt: the long peace-question; "let my lord not *bʿr* the house of his servant from his hand".
- 2.87 (34): Abniya to her brothers Urtṯb and Urtn: gifts by Bnil; "the heart of your sister is sick"; no one asks, no one gives; the oath "by your life and by my life".
- 2.88 (40): the queen to Urtn (a house with rooms and baths; "let nothing go out of your mouth until I come"; "your head will perish!") + Ilimilku to Urtn.
- 2.89 (21): the *skn* to the queen: barley, roasted grain, oils, vinegar, olives "for the sustenance of my lady".
- 2.90 (24): the queen to Yrmhd: the worker of her estate (*gt*) who left and returned to Yrmhd's house – "put him in the hands of my messengers".
- 2.91 (11): to "my lord": twenty trained oxen injured on the road.
- 2.97 (21): ʿZn to the king: priests (*khnm*), compensation, "his sanctuary", the Hittite *uryn* official.
- 2.98 (37): "your servant" to "the Sun, the great king, my lord": donkeys and guards; "Artṯb gathered ʿapiru with him and devastated the land of your servant"; "guard the land".
- 2.101 (17): the *skn* to the queen: list words, "your answer".
- 2.103 (33): broken letter of the sister of 2.87 ("the heart of your sister"; Bnil).
- 2.104 (13): ʿṯty to her brother Urtn: "three days – for there is no food".
- 2.108 (14): "all the men who are *ḫbṯ* – eight: put them in a document".
- 2.110 (8), 2.111 (12), 2.112 (15): short fragments (the *maryannu*; "which I request"; "a foreigner … night").

### Sources consulted
As in part A (CUC through `data`, DULAT through `dulat`, `lex`, `lexmap`, `freq`, `pars`); no rank-3 wording quoted.
The "famous" readings were checked against the tablets: no letter of part B reports enemy ships (the famous reports of that kind are
Akkadian letters, outside this corpus); the late-crisis letters here are 2.73, 2.82, 2.98, 2.104 (and
2.61, 2.33, 2.39 of part A), each translated from its own words.

### Decisions
- **Formulas** copied from §13.10 byte for byte; variations as the Ugaritic varies: plural `ינצרוכם, ישלימוכם`
  (2.85:8); reversed order `ישלימוך, ינצרוך` (2.71, 2.85, 2.104); `ושלום לבעלנו!` for *p šlm l bʿlny* (2.70); *hln hn*
  in the "here" slot kept as their own words `הֵן, הנה` (2.85:9: *hlny* `פֹּה` only for *hlny/hnny*); *hnn* "here" `כאן`
  (2.89:5, beside *hlny* `פֹּה`); the formula's *qlt* is a name in 2.72:12 (`בן־קְלַת`, marked `[סטייה מן הנוסחה]`).
- **New one-lemma renderings:** *amt* `אמה` [cognate]; *kḥd* `כיחד` [cognate, Gen 47:18]; *ṯql* `שקל`; *ḫpn* `כסות`;
  *mšmʿt* `משמעת` [cognate, 1 Sam 22:14]; *mṣqt* `מצוקה` [cognate]; *qrn* `קרן`; *ḫṭʾ* `חטא` (licensed); *šnʾ* `שנא`;
  *mrdt* `*שטיחים*`; *pit* "boundary" `גבול` (a sense split from `פאה`, noted); *annu* `זה`; *plṭ* N `נפלט`; *lḥm* (II)
  "fight" `נלחם` [cognate] (collides with *mḫṣ* Gt `נלחם`: see Proposals); *šqp* `*השקיף*`; *ikmy* `יהי מה`; *md*
  `מַד` [cognate]; *uškny* `האושכני`; *ʿr* (II) "donkey" `עַיִר`; *ʿr* (I) "city" `עיר`; *sp* `סַף`; *išpr* `*עוגות*`;
  *kbl* `*כבלים*`; *znt* `מזון`; *dnt* `צרה`; *ḥdr* `חדר`; *mrḥṣ* `מרחצות`; *gʿt* `געייה` [cognate, 1 Sam 6:12]; *nzq*
  `ניזוק` [cognate]; *lmd* `מלומד` [cognate, Jer 31:17]; *ntb* `נתיב`; *kd* `כד`; *šʿrm* `שעורים`; *zt* `זית`; *nʿr*
  (II) `*קלי*`; *nr* "lamp" `נר`; *gt* `גת` (an estate); *an* (II) `אנה`; *hndh* `הֵנָּה`; *khn* `כוהן` [cognate];
  *šlmt* (II) `*שילומים*`; *uryn* `*אוריין*`; *nqy* `*נקי*`; *rb* in *mlk rb* `המלך הרב` [cognate, Ps 48:3; `גָּדוֹל`
  stays gated]; *ṯlṯid* `שלוש פעמים`; *šdd* `שודד` (§13.7); *ʿprm* `*עפירים*` (the ʿApiru, transcribed: never
  `עברים`); *mlḥmt* `מלחמה`; *rqḥ* `רקח`; *ʿdn* (II) `*אסם*`; *ḥpr* `*צידה*`; *bšl* `בישל`; *mryn* `מריננו`; *nkr*
  `נכרי`; *ll* `ליל`; *ṯbt* `שֶׁבֶת` (licensed).
- **Names:** `אוּרְגִּתֶּשׁוּב`, `יַדְרַם`, `פַּנְחַת`, `יַרְמְהַד`, `בֶּן־עַיִן`, `פַּזִּי`, `בֶּן־קְלַת`, `בֶּן־אֲלִיַּי`, `אֲמוּרּוּ`
  (Amurru; Hebrew `אֱמֹרִי` only in a note), `עַבְדְּמִלְכּוּ`, `גֵּר`, `אַבְרַחַד`?, `אוּרְתֶּנּוּ`, `בִּדְמַר`, `עַזִּילַת`,
  `חַדְמַרַת`, `אַנַּנְתַּנוּ`, `נִכְּלִי`, `אַבְנִיָּה`, `אוּרְתֶּשׁוּב`, `בְּנָאִל`, `אַגְלַתֶּנּוּ`, `אַלְנִי`, `סַנְגַר`,
  `אוּנַג`, `אִלִימִלְכּוּ` (as the scribe), `עַזְּנוּ`, `אוּפּ`, `אַנְזַח`, `אַתְדַן`, `אַרְתֶּשׁוּב`, `עַתְּתַי`; months
  `חִיָּר` (§13.7), `חִיתַר`.

### Open decisions for the user
- 2.98:25 *ʿprm*: rendered `*עפירים*` (the ʿApiru), not "dust" (CUC) and never `עברים`; the old ʿApiru/Hebrew link is
  only named in the note as debated.
- 2.72:17–33: whether the anointing of the princess of Amurru is a betrothal (the reading taken) or part of the
  divorce affair known from the Akkadian documents.
- 2.82:9 *lḥm* (II) `נלחם`, the cognate, against *mḫṣ* Gt `נלחם` (renderings §10): proposal below.

### Progress log
- All 26 letters drafted, filled, verified; 26 intros. Pass (a) fidelity: a bracket script over every line (restored
  stems in `[ ]`, restored endings without), fixed in 2.72, 2.73, 2.75, 2.88, 2.90, 2.98, 2.101, 2.103; 2.71 was found
  missing by the script and drafted. Pass (b) consistency: `lexmap` over part B against part A (iky, mnm, kll, rgm, šyt,
  ṯwb, ʿm, bnš, ḫbṯ/ḫpṯ, adt, bʿly the same strings); the `אלה` trap fixed with `הָאֵלֶּה` (2.73:15), `כָּלָה`
  vocalized (2.72:43). Pass (c) Hebrew: the `>` lines read through; additions marked `( )`.
- `build` (all 51 keys), `verify` all 51 keys `--strict` → 0 problems (two repeated-line differences, both justified
  in the apparatus: 2.75:5 "to the king" in the wish against the address; 2.72:24/32); `check_bible_quotes.py
  9-מכתבים/*.rtl.md` → 0.

### The text on its own terms
- 2.87, 2.103, 2.104: **a sister's letters** – "the heart of your sister is sick", "no one asks after me, no one gives
  to me", an oath "by your life and by my life"; "three days – for there is no food".
- 2.72: **the queen mother and her son** – "my heart is broken"; and a royal marriage sealed with oil from a horn.
- 2.88, 2.90, 2.89: **the queen as a ruler of her household** – threats ("your head will perish!"), secrecy ("let
  nothing go out of your mouth until I come"), a runaway worker reclaimed, the pantry of the queen listed.
- 2.70, 2.86, 2.91, 2.108: **servants and their lords** – a maid questioned and robbed of two shekels, food withheld,
  "all that your servant has"; "let my lord not remove (his hand) from the house of his servant"; injured oxen; the
  list of the eight *ḫbṯ* to be written "in a document".
- 2.82, 2.98, 2.73: **war and the end** – "six days I fought", "whether he lives or dies, I will fight"; the ʿApiru
  and the devastated land; "the land shall not perish".
- 2.97, 2.98: **the empire** – the Hittite *uryn* official, "the Sun, the great king", the escorts and donkeys.

### Key parallels
- 2.98:8 *mlk rb* "the great king" ↔ `קִרְיַת מֶלֶךְ רָב` (Ps 48:3) – [cognate].
- 2.72:30–31 oil from a horn poured on the head ↔ 1 Sam 10:1 `וַיִּצֹק עַל רֹאשׁוֹ` – [cognate] / [divergence] (betrothal, not kingship).
- 2.72:11 *mšmʿt mlk* ↔ 1 Sam 22:14 `מִשְׁמַעְתֶּךָ` (David's bodyguard command) – [cognate].
- 2.72:16 "my heart is broken" ↔ Ps 69:21 – [cognate]; 2.72:21 *mṣqt* ↔ Deut 28:53 – [cognate].
- 2.82:17–21 "whether he lives or dies – I will fight" ↔ 2 Sam 15:21 (Ittai) – [equivalent].
- 2.88:21–22 "let nothing go out of your mouth until I come" ↔ Josh 6:10 – [equivalent].
- 2.87:12 "by your life" ↔ 1 Sam 1:26 `חֵי נַפְשְׁךָ` – [cognate]; 2.70:13 *kḥd* ↔ Gen 47:18 – [cognate].
- 2.91:2–4 oxen lowing on the road, "trained" ↔ 1 Sam 6:12, Jer 31:17 – [cognate].

### Lines shared with other tablets
- All formula lines identical with part A where the Ugaritic is (`pars`; `verify` 0 differences except the two
  justified above). 2.108:5 = 7; 2.90:8 ≈ 10; 2.87:8 ≈ 2.103:11; 2.87 / 2.103 share Bnil, the garments and the
  "sick heart".

### Proposals for the shared renderings
1. Formula variants (add to §13.10): `ינצרוכם, ישלימוכם` (plural); reversed `ישלימוך, ינצרוך`; `ושלום לX!` (*p šlm l
   X*); *hnn* "here" `כאן`; *hln hn* `הֵן, הנה` (not `פֹּה`).
2. The new one-lemma renderings and names under Decisions (binding for any later letter).
3. **Collision:** *lḥm* (II) "fight" (2.82) is the cognate of `נִלְחַם`, which renderings §10 gave to *mḫṣ* Gt (1.3 –
   1.6). By the cognate rule *lḥm* keeps `נלחם`; *mḫṣ* Gt could move to `התכתש` / `נאבק` – for the lead (a Baal Cycle
   change).
4. **Split noted:** *pit* `פאה` (1.17) / `גבול` (2.75:7, "border"); *alp* `בקר` / `שוורים` (2.91:3, draught oxen);
   *knt* `יציבות` / `עת` (2.98:10).

### Lessons for the guidelines
- **A script that checks brackets also checks completeness**: it found a letter of the part (2.71) that had not been
  drafted – run it over the whole key list, not only over the files on disk.
- **A word reserved against a false echo may meet its own historical debate** (*ʿprm*, the ʿApiru): transcribe, and
  put the debate in the note.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (KTU 2.5)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.8)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.10)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 12 | ilm . p . kmtm | האֵלִים פֹּה – כַּמָּוֶת, | `כִּי הָיְתָה מְהוּמַת מָוֶת בְּכָל הָעִיר כָּבְדָה מְאֹד יַד הָאֱלֹהִים שָׁם` (שמואל-א ה:יא) | equivalent | אותו צירוף: "יד האלים" (המגפה), "מאוד", "שם" / "פה", והמוות; באשדוד ובעקרון של הפלשתים, כאן באוגרית. |
| 13 | ʿz . mid | עזה מאוד. | `כִּי עַזָּה כַמָּוֶת אַהֲבָה` (שיר-השירים ח:ו) | cognate | אותו זוג: "עזה" ו"כמוות". שם האהבה, כאן יד האלים; שתיהן חזקות כמו המוות. |

### Parallels index (KTU 2.11)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 6 | mrḥqtm | מרחוק | `וַיַּרְא אֶת הַמָּקוֹם מֵרָחֹק` (בראשית כב:ד) | cognate | אותו שורש ואותו תפקיד של תיאור מקום. |

### Parallels index (KTU 2.12)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 8 | šbʿd | שבע פעמים | `וַיִּשְׁתַּחוּ אַרְצָה שֶׁבַע פְּעָמִים עַד גִּשְׁתּוֹ עַד אָחִיו` (בראשית לג:ג) | equivalent | יעקב משתחווה לעשו שבע פעמים: אותה מחווה של מנחה ופיוס, כמו בלשון המכתבים של אוגרית ושל עמרנה ("שבע ושבע פעמים"). |

### Parallels index (KTU 2.13)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5 | l . pʿn . umy | לרגלי אמי | `וַתִּפֹּל עַל רַגְלָיו וַתִּשְׁתַּחוּ אָרְצָה` (מלכים-ב ד:לז) | equivalent | הנפילה לרגלי האדם שמבקשים את חסדו; ובעיקר |
| 5 | l . pʿn . umy | לרגלי אמי | `וַיָּקָם הַמֶּלֶךְ לִקְרָאתָהּ וַיִּשְׁתַּחוּ לָהּ` (מלכים-א ב:יט) | equivalent | המלך משתחווה לאמו, אם המלך. |
| 7 | yšlm . ilm | יהי שלום! האֵלִים | `וְאַתָּה שָׁלוֹם וּבֵיתְךָ שָׁלוֹם וְכֹל אֲשֶׁר לְךָ שָׁלוֹם` (שמואל-א כה:ו) | equivalent | ברכת השלום שבפי השליחים, בראש הדברים; נוסחת סוגה משותפת של המכתב במזרח הקדום, לא שאילה. |
| 10 | kll . šlm | הכול שלום. | `הֲשָׁלוֹם לָךְ הֲשָׁלוֹם לְאִישֵׁךְ הֲשָׁלוֹם לַיָּלֶד; וַתֹּאמֶר שָׁלוֹם` (מלכים-ב ד:כו) | equivalent | אותה שאלה ותשובה של בני משפחה: "שלום". |
| 13 | w . rgm . ṯṯb . ly | ומלה הָשֵׁב לי. | `לֶךְ נָא רְאֵה אֶת שְׁלוֹם אַחֶיךָ וְאֶת שְׁלוֹם הַצֹּאן וַהֲשִׁבֵנִי דָּבָר` (בראשית לז:יד) | cognate | אותו זוג בדיוק: "שלום" של בני המשפחה שם, ו"השב (לי) דבר"; *ṯwb* Š = `הֵשִׁיב`, ו־*rgm* במקום `דָּבָר`. |
| 18 | mlk . nr bn | המלך האירו בנו. | `בְּאוֹר-פְּנֵי-מֶלֶךְ חַיִּים; וּרְצוֹנוֹ כְּעָב מַלְקוֹשׁ` (משלי טז:טו) | equivalent | פני המלך המאירות הן חסדו |
| 18 | mlk . nr bn | המלך האירו בנו. | `יָאֵר יְהוָה פָּנָיו אֵלֶיךָ וִיחֻנֶּךָּ` (במדבר ו:כה) | equivalent | אותה תמונה בברכת הכוהנים, על האל. השורש אחר (*nwr* מול `אור`), התמונה אחת. |

### Parallels index (KTU 2.14)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 7 | spr . d likt | הספר אשר שיגרתי | `וַיָּבֵא הַסֵּפֶר אֶל מֶלֶךְ יִשְׂרָאֵל לֵאמֹר:  וְעַתָּה כְּבוֹא הַסֵּפֶר הַזֶּה אֵלֶיךָ` (מלכים-ב ה:ו) | cognate | `סֵפֶר` במובן "מכתב", כמו *spr* כאן. |

### Parallels index (KTU 2.15)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3 | ḥnny l pn mlk | חָנֵּנִי לפני המלך! | — | cognate | `חָנֵּנִי וּשְׁמַע תְּפִלָּתִי` (תהילים ד:ב) – אותו ציווי עם הכינוי; שם אל האל, כאן אל חבר שיש לו גישה למלך. |

### Parallels index (KTU 2.16)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4 | yšlm . lk . ily | יהי לך שלום! אֵלֵי | `וְאַתָּה שָׁלוֹם וּבֵיתְךָ שָׁלוֹם` (שמואל-א כה:ו) | equivalent | ראו 2.13:7. |
| 9 | w pn . špš . nr | ופני הַשַּׁפְּשׁ האירו | `יָאֵר יְהוָה פָּנָיו אֵלֶיךָ וִיחֻנֶּךָּ` (במדבר ו:כה) | equivalent | הפנים המאירות כחסד |
| 9 | w pn . špš . nr | ופני הַשַּׁפְּשׁ האירו | `בְּאוֹר-פְּנֵי-מֶלֶךְ חַיִּים` (משלי טז:טו) | equivalent | של המלך. |

### Parallels index (KTU 2.17)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | l yblt . ḫbṯm | לא הובלתי חָפְשִׁים, | `וּבַשְּׁבִעִת יֵצֵא לַחָפְשִׁי חִנָּם` (שמות כא:ב) | cognate | *ḫbṯ* (*ṯ* = `שׁ`) הוא `חָפְשִׁי` העברי. |
| 8 | w bʿly skn . ydʿ . rgmh | ובַעֲלִי הַסּוֹכֵן יודע (את) מִלָּתוֹ. | `לֶךְ בֹּא אֶל הַסֹּכֵן הַזֶּה עַל שֶׁבְנָא אֲשֶׁר עַל הַבָּיִת` (ישעיהו כב:טו) | cognate | `סֹכֵן` הוא אותו תואר של פקיד בכיר בחצר המלך, ובאוגרית *skn* הוא הנציב, "סוכן" הארץ או העיר. |

### Parallels index (KTU 2.26)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.30)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 15 | ⸢y⸣sny . uḏrh | יַסְנִי – הרץ שלו. | `וַיֵּלְכוּ הָרָצִים בָּאִגְּרוֹת מִיַּד הַמֶּלֶךְ` (דברי-הימים-ב ל:ו) | equivalent | הרצים הנושאים את מכתבי המלך. |
| 24 | tšt | תָּשִׁיתִי! | `אַל תָּשִׁיתִי אֶת לִבֵּךְ לַדָּבָר הַזֶּה` (שמואל-ב יג:כ) | cognate | אותו פועל, אותה צורה (נוכחת, עם `אַל`), אותו עניין: אח מרגיע אישה ש"לא תשים בלבה". שם אבשלום לתמר, כאן בן לאמו. |

### Parallels index (KTU 2.32)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.33)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 27 | w . hn . ibm . šṣq . ⸢l⸣y | והנה אויבים הציקו לי, | `בְּמָצוֹר וּבְמָצוֹק אֲשֶׁר יָצִיק לְךָ אֹיְבֶךָ` (דברים כח:נג) | cognate | אותו פועל, באותו בניין גורם, עם `ל־` ועם האויב כנושא. |

### Parallels index (KTU 2.36)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 21 | [xx]⸢x⸣ . mlk . gr[gmš . xx] . ⸢r⸣[xxx] | […] מלך [כַּרְכְּמִישׁ] […] | `אֲשֶׁר הָיָה עַל נְהַר פְּרָת בְּכַרְכְּמִשׁ` (ירמיהו מו:ב) | cognate | אותה עיר על הפרת, בצורתה המקראית. |

### Parallels index (KTU 2.38)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 11 | likt . mṣrm | שיגרתָּ (ל)מצרים, | `שֵׁשׁ בְּרִקְמָה מִמִּצְרַיִם הָיָה מִפְרָשֵׂךְ` (יחזקאל כז:ז) | equivalent | צור ומצרים בקינה על אוניית צור; גם כאן הדרך הימית בין כנען למצרים עוברת בצור. |
| 14 | gšm . adr | גשם אדיר | `וַיְהִי הַגֶּשֶׁם עַל הָאָרֶץ אַרְבָּעִים יוֹם וְאַרְבָּעִים לָיְלָה` (בראשית ז:יב) | cognate | *gšm* הוא `גֶּשֶׁם` |
| 14 | gšm . adr | גשם אדיר | `רוּחַ הַקָּדִים שְׁבָרֵךְ בְּלֵב יַמִּים` (יחזקאל כז:כו) | equivalent | הסערה בים שפוגעת באוניית צור. |
| 25 | by . ⸢ʿ⸣ky . ⸢ʿ⸣ryt | בעַכּוֹ, עֲרוּמָּה. | `אָשֵׁר לֹא הוֹרִישׁ אֶת יֹשְׁבֵי עַכּוֹ` (שופטים א:לא) | cognate | עכו, בצורתה המקראית. |
| 27 | b . lbh . al . yšt | בלבו אל ישית. | `אַל תָּשִׁיתִי אֶת לִבֵּךְ לַדָּבָר הַזֶּה` (שמואל-ב יג:כ) | cognate | ראו 2.30:24. |

### Parallels index (KTU 2.39)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 7 | k . ⸢ʿ⸣[bdm .] ⸢s⸣glth . hw | כ[עבד] – סְגוּלָּתוֹ הוא; | `וִהְיִיתֶם לִי סְגֻלָּה מִכָּל הָעַמִּים` (שמות יט:ה) | cognate | אותה מלה, באותו יחס: העבד־הוואסל הוא ה"סגולה", הרכוש הפרטי והיקר, של אדונו |
| 7 | k . ⸢ʿ⸣[bdm .] ⸢s⸣glth . hw | כ[עבד] – סְגוּלָּתוֹ הוא; | `לִהְיוֹת לוֹ לְעַם סְגֻלָּה מִכֹּל הָעַמִּים` (דברים ז:ו) | cognate |  |
| 21 | špšn . t⸢u⸣bd | הַשַּׁפְּשׁ תֹּאבַד! | `רְדוּ שָׁמָּה וְשִׁבְרוּ לָנוּ מִשָּׁם וְנִחְיֶה וְלֹא נָמוּת` (בראשית מב:ב) | equivalent | בשנות הרעב התבואה הנשלחת מארץ אחרת היא ההבדל בין חיים למוות; כאן הממלכה הגדולה תלויה בתבואה של עבדה. |

### Parallels index (KTU 2.40)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.42)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3 | tḥm . rb . mi[t . ʿbdk] | דְּבַר רב המאה, [עבדך]: | `וְשַׂמְתָּ עֲלֵהֶם שָׂרֵי אֲלָפִים שָׂרֵי מֵאוֹת` (שמות יח:כא) | equivalent | "שר מאה", מפקד על מאה איש; כאן "רב המאה". |
| 8 | l . ⸢ʿ⸣nt . l . kl . il . alṯ⸢y⸣ [. šlm] | לעֲנָת, לכל אֵלֵי אַלַתִּי – [שלום]: | `וּבְנֵי יָוָן אֱלִישָׁה וְתַרְשִׁישׁ כִּתִּים וְדֹדָנִים` (בראשית י:ד) | cognate | `אֱלִישָׁה` מזוהה לרוב עם אלשיה |
| 8 | l . ⸢ʿ⸣nt . l . kl . il . alṯ⸢y⸣ [. šlm] | לעֲנָת, לכל אֵלֵי אַלַתִּי – [שלום]: | `תְּכֵלֶת וְאַרְגָּמָן מֵאִיֵּי אֱלִישָׁה הָיָה מְכַסֵּךְ` (יחזקאל כז:ז) | cognate | איי אלישה בקינה על אוניית צור (הזיהוי מקובל, לא ודאי). |
| 9 | nmry . mlk . ⸢ʿ⸣lm | נִמּוּרְיָה, מלך עולם, | — | cognate | `יְהוָה מֶלֶךְ עוֹלָם וָעֶד` (תהילים י:טז) – התואר "מלך עולם", כאן של פרעה, במקרא של האל (`../renderings.md` §4.2: *mlk ʿlm*). |

### Parallels index (KTU 2.49)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.60)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.61)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 9 | l . bʿr | אכן בוער! | `וַיַּבְעֵר מִגָּדִישׁ וְעַד קָמָה וְעַד כֶּרֶם זָיִת` (שופטים טו:ה) | cognate | אותו פועל, ואותם נפגעים (תיקון סוקר: `קורבנות` בהערה, §13.5): התבואה (בגורן, בגדיש) והכרמים; כך עושה מי שנוקם בארץ – שמשון בפלשתים, ה"בן חרן" באוגרית. |

### Parallels index (KTU 2.62)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.63)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 8 | ši⸢l⸣ . ⸢š⸣lmy | שואל (ל)שלומי? | `וּבָאתֶם אֶל נָבָל וּשְׁאֶלְתֶּם לוֹ בִשְׁמִי לְשָׁלוֹם` (שמואל-א כה:ה) | cognate | "לשאול לשלום" של מישהו: לשלוח שליח שיברר מה שלומו; אותם שני שורשים. |

### Parallels index (KTU 2.64)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.68)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.69)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.70)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 13 | w . lak . lh . w . kḥdnn | ושִׁגֵּר לו – וכיחדתו. | `לֹא נְכַחֵד מֵאֲדֹנִי כִּי אִם תַּם הַכֶּסֶף` (בראשית מז:יח) | cognate | אותו פועל, באותו עניין: עבדים, אדון וכסף; שם העבדים אינם מכחדים, כאן האמה הכחישה. |

### Parallels index (KTU 2.71)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.72)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 11 | p . mšmʿt . m⸢lk⸣ | ו(את) משמעת המלך? | `וְסָר אֶל מִשְׁמַעְתֶּךָ וְנִכְבָּד בְּבֵיתֶךָ` (שמואל-א כב:יד) | cognate | `מִשְׁמַעַת` היא משמר הראש של המלך, שדוד עמד בראשו. |
| 16 | ʿmy . w . tṯbrn . lby | אליי, ונשבר לבי. | — | cognate | `חֶרְפָּה שָׁבְרָה לִבִּי וָאָנוּשָׁה` (תהילים סט:כא) – "שבירת הלב" בשני השורשים, *ṯbr* = `שבר` ו־*lb* = `לב`. |
| 21 | mṣqt . y⸢ṯbt⸣ | מצוקה יושבת | `בְּמָצוֹר וּבְמָצוֹק אֲשֶׁר יָצִיק לְךָ אֹיְבֶךָ` (דברים כח:נג) | cognate | *mṣqt* מן השורש *ṣwq* (2.33:27 "הציקו לי"), מלה של מצור. |
| 31 | ⸢w⸣ . yṣq . hw . l . r⸢iš⸣ | ויצק הוא על ראש | `וַיִּקַּח שְׁמוּאֵל אֶת פַּךְ הַשֶּׁמֶן וַיִּצֹק עַל רֹאשׁוֹ` (שמואל-א י:א) | cognate | אותם שלושה: לקח, שמן, יצק על הראש |
| 31 | ⸢w⸣ . yṣq . hw . l . r⸢iš⸣ | ויצק הוא על ראש | `וַיִּקַּח שְׁמוּאֵל אֶת פַּךְ הַשֶּׁמֶן וַיִּצֹק עַל רֹאשׁוֹ` (שמואל-א י:א) | divergence | במקרא משיחה למלוכה, כאן משיחה של אישה, בת מלך. |

### Parallels index (KTU 2.73)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.75)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.80)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.82)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 21 | ank | אנוכי! | `אִם לְמָוֶת אִם לְחַיִּים כִּי שָׁם יִהְיֶה עַבְדֶּךָ` (שמואל-ב טו:כא) | equivalent | נאמנות שאינה תלויה בחיים ובמוות; שם אִתַּי לדוד, כאן הבן שנלחם, יחיה עבדמלכו או ימות. |

### Parallels index (KTU 2.84)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.85)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.86)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.87)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 12 | ḥ npšk . w ḥ n⸢pšy⸣ | חֵי נפשך וחֵי נפשי: | `חֵי נַפְשְׁךָ אֲדֹנִי` (שמואל-א א:כו) | cognate | אותה שבועה, בחיי הנפש של הנמען; בפי חנה, אישה המדברת אל מי שגדול ממנה. |

### Parallels index (KTU 2.88)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 22 | yṣi mnk . ⸢ʿ⸣d m⸢ġ⸣[yy] | יצא מאומה, עד בואי, | — | equivalent | `וְלֹא יֵצֵא מִפִּיכֶם דָּבָר עַד יוֹם אָמְרִי אֲלֵיכֶם` (יהושוע ו:י) – אותו צירוף ("לא יצא מפיכם … עד") לצו של שמירת סוד. |

### Parallels index (KTU 2.89)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.90)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.91)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2 | ⸢w⸣ . gʿt . b ntb | וגעייה בנתיב, | `בִּמְסִלָּה אַחַת הָלְכוּ הָלֹךְ וְגָעוֹ` (שמואל-א ו:יב) | cognate | הבהמות גועות בדרך; *gʿt* = `גָּעָה`. |
| 4 | ⸢ʿ⸣šrm . ⸢l⸣md | עשרים מלומדים | `כְּעֵגֶל לֹא לֻמָּד` (ירמיהו לא:יז) | cognate | אותה מלה לבהמה מאולפת לעבודה. |

### Parallels index (KTU 2.97)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.98)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 8 | p . rgm . špš . mlk . rb | ומלת הַשַּׁפְּשׁ, המלך הרב, | — | cognate | `הַר-צִיּוֹן יַרְכְּתֵי צָפוֹן; קִרְיַת מֶלֶךְ רָב` (תהילים מח:ג) – "מלך רב", התואר של המלך הגדול, שבמקרא עובר אל אל ציון (תיקון סוקר: `אלוהי` בהערה → `אל`, §5.1) (ובאותו פסוק `צָפוֹן`, הר בעל). |

### Parallels index (KTU 2.101)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.103)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.104)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.108)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.110)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.111)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 2.112)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
