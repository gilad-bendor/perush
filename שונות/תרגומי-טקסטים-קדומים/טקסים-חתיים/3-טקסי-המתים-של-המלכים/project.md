# Project: the royal funerary ritual, the bones and the soul (keys D1, D8, D10, D12, BT, JS)

Round 11 run 4 (2026-12-23). Read `../corpus.md`, `../renderings--kingship-and-dead.md`, `../translator-brief--kingship-and-dead.md`.

## Scope and base
- **D1, D8, D10, D12** – *šalliš waštaiš*, the surviving days 1–2, 8–9, 10–11, 12–13 (CTH 450.1.1.1–4; days 3–7 and 14 are lost): HPM, ed. M. Kapełuś (English). 642 of 741 clauses.
- **BT** – the transfer of the bones, CTH 451: HPM, ed. S. Görke. All 25 clauses.
- **JS** – the Journey of the Soul, CTH 457.7.1–3 (labels `<edition>:<clause>`): HPM, ed. F. Fuscagni. 132 of 179 clauses.
- **Placement:** here and not in `../../העולם-התחתון/` (the survey's proposal): it is a rite, prescribed act by act, with this corpus's vocabulary, tables and tool; the netherworld corpus's `corpus.md` points here.

**Left out as too damaged** (fewer than a quarter of the section's clauses keep two whole words): D1 §§7, 8′, 9′, 32‴, 33⁗, 35⁗, 36*; D8 §§1–3, 4′, 21‴, 22‴, 23⁗–25⁗, 27⁗, 29⁗, 30⁗, 36*–38**; D10 §§6″, 9‴; D12 §§18, 28; JS 1 §§4′, 6″, 2 §§1, 3, 4′.

## Progress
Set up 2026-12-23. (The coordinator records each part and review here.)
- 2026-12-23: drafted whole by one translator (799 entries), merged as §K3 of `../renderings--kingship-and-dead.md`, built; `verify --strict` 0 problems. **Next: the independent review.**

## Proposals

### Translator 2, D1, D8, D10, D12, BT, JS
Written 2026-12-23 after drafting the six keys whole (D1 170, D8 139, D10 62, D12 271, BT 25, JS 132 = 799 entries). `verify <KEY> --strict` and
`check_bible_quotes.py`: 0 problems (three "repeated line" differences, explained below). Rank 3 was read after each part was drafted (`tr`, and the HPM
introductions and footnotes, on disk); every `תרגומים` bullet quotes the tool's output. The CHD was not consulted.

**Fixed strings (the rounds; byte for byte, brackets apart; checked by script over the six files).** The slot is `X`.
| Hittite | Hebrew | First, and the variants |
|---|---|---|
| (EGIR-*anda=ma*) X *ekuzi* | `(ואחר כך) את X הוא שותה;` | D1 67; EGIR=ŠU=*ma* `ואחריו` D10 54, 67; EGIR-*anda=ma namma* `ואחר כך עוד` D1 114, D12 170; EGIR-*anda* without -*ma* `אחר כך` D12 211 |
| *apel* ZI-*an* 3-ŠU *ekuzi* | `את נפשו שלוש פעמים הוא שותה;` | D1 132; *akkantaš* ZI-*an* `את נפש המת` D12 170, 176, 180, 190, 221, 225 |
| (GIM-*an / maḫḫan=ma*) INA 3 KASKAL-NI *apel* ZI-*an ekuzi* | `וכאשר בפעם השלישית את נפשו הוא שותה,` | D1 138, D8 111 |
| {D}UD.SIG₅=*ia=ššan anda tezzi* | `וגם את היום הטוב הוא מוסיף ואומר` | D8 112, D10 55; INA 3 KASKAL=*ma … anda tezzi* `ובפעם השלישית הוא מוסיף ואומר את היום הטוב.` D1 178, D10 68 |
| the four gods, *kuinna arḫaian* 1-ŠU *ekuzi* | `את אֵל הַשֶּׁמֶשׁ, את אֵל הַסְּעָרָה, את אֵל הַמָּגֵן, את אֵלַת־הַשֶּׁמֶשׁ שֶׁל הָאֲדָמָה – כל אחד לבדו, פעם אחת, הוא שותה;` | D8 95, D10 53, D12 50 (with *nu*); without 1-ŠU D10 66 |
| *ḫuḫḫiš ḫanniš ekuzi* | `את הסבים (ו)הסבתות הוא שותה;` | D8 100, D12 211; the order reversed, and "they give to drink", D12 55 |
| {LÚ.MEŠ}NAR *ḫunzinarit* SÌR-RU | `המשוררים שרים בחוּנְזִינַר;` | D1 71; {LÚ}NAR `המשורר שר בחוּנְזִינַר;` D8 82 |
| {LÚ}NAR GIŠ {D}INANNA.GAL SÌR-RU | `המשורר שר בנבל גדול;` | D8 96; {LÚ.MEŠ} D12 138; QĀTAMMA `המשורר כמו כן שר …` D12 191 |
| {LÚ.MEŠ}ALAM.ZU₉ *aḫā ḫalzianzi* (*ḫalziššanzi, ḫalziyanzi*) | `השחקנים קוראים "אַחָא";` | D1 72; QĀTAMMA `השחקנים כמו כן קוראים "אַחָא";` D12 192 |
| *memian=ma ḫuštiškanzi* | `ואת הדבר לוחשים` | D1 73; without -*ma* `את הדבר לוחשים` D12 63; QĀTAMMA D12 193 |
| {LÚ}*kīdaš UL ḫalzāi* | `איש־הַקִּיתָה אינו קורא` | D8 85, 109, D12 142 |
| {LÚ}SAGI.A (n) NINDA.GUR₄.RA EMṢA *āškaz udāi* | `הַמַּשְׁקֶה לחם עבה חמוץ (אחד) מבחוץ מביא,` | D1 100, 109 (two breads), 118, 127, 143 |
| *n=an* ANA DUMU.É.GAL *pāi* – *n=an paršiya* – *n=an* EGIR-*pa* ANA SAGI.A *pāi* – *n=an=kan parā pēdai* | `ואותו לנער ההיכל נותן,` – `ואותו הוא פורס,` – `ואותו בחזרה לַמַּשְׁקֶה נותן,` – `ואותו החוצה נושא.` | D1 101–104, 110–113, 119–122, 128–131 |
| NINDA.GUR₄.RA *paršiya* / NINDA.GUR₄.RA{MEŠ} *paršiyanzi* / … KU₇ *paršiya* / … KU₇ *paršianzi* / … NU.GÁL | `לחם עבה הוא פורס` / `לחמים עבים פורסים` / `לחם עבה מתוק הוא פורס,` / `לחם עבה מתוק פורסים,` / `לחם עבה – אין.` | D8 104 / 99 / D12 174 / 184 / D1 95 |
| *n=an=šan akkantaš* ZI-*ni* ANA NINDA.ÉRIN{MEŠ} *tianzi* / *dāi* | `ואותו, לנפש המת, על לחם־הצבא שָׂמִים.` / `שָׂם.` | D12 163, 169, 185 / 175; ZI-*aš* (gen.) D12 195 |
| GUNNI-*i* (*ḫaššī*) *ištarna pidi* | `על הָאָח, במקום האמצעי,` | D1 137, 146, 191 |
| GAL GIR₄ ŠA ZI-ŠU *waḫnuzi* – *dāgan* GUL-*aḫzi* – *nu kalgalināizzi* – {MUNUS(.MEŠ)}*taptaraš weškiuwan dāi* | `וכאשר את כוס החרס של נפשו הוא מסובב,` – `ואותה על הקרקע מוחץ;` – `*ומצלצל*,` – `והמקוננת מתחילה / והמקוננות מתחילות ליילל.` | D1 147–150, D8 178–181, D10 3, 10–11, D12 78–80, 266–270 (*duwarniya-* `שובר`) |
| UD{KAM}-*aš* NAPTANU GAL *ḫalziya* | `והסעודה הגדולה של היום נקראת;` | D8 92, 135, D12 134; without "of the day" D12 49; *ḫalzianzi* `ואל הסעודה … קוראים` D10 64 |
| {MUNUS.MEŠ}*taptar-* … {NINDA}*šaramma pianzi* | `לחם־שָׁרַמָּה נותנים` | D1 153, D8 93, 136, D12 94, 135 |
| *n=ašta* ALAM IŠTU {GIŠ}GIGIR *ašannaš katta danzi* … | `ואת הפסל ממרכבת־הישיבה מורידים,` – `ואותו אל תוך האוהל נושאים,` – `ואותו על כיסא זהב מושיבים.` – `ואם אישה היא –` – `אותה על שרפרף זהב מושיבים.` | D8 86–91, D10 59–63 (silver), D12 44–48 |
| EGIR-*an=ma taptaraš iyattari – nu wēškanzi* | `ומאחור המקוננות מתקדמות, – ומייללות.` | D8 158, D12 9, 87 |
| SAG.DU{MEŠ} ANŠE.KUR.RA … GU₄ *kuwapi warandat – n=uš apiya išḫūwanzi* | `והיכן שראשי הסוסים (ו)ראשי השוורים נשרפו, – לשם זורים אותו.` | D8 64, 76, D10 15, 37 (oxen first) |
| *n=an apēdani=pat pidi arḫa warnūwanzi*; *arḫa duwarnanzi* | `במקום ההוא ממש שורפים כליל`; `שוברים כליל` | D10 13, 35; D1 15, D8 61, D12 74 |
| INA É.NA₄ *pēdanzi* | `אל בית־האבן נושאים` | D8 60, D10 45, D12 67, 126, 131 |
| *nu=war=aš=ši=ššan šarrizzi ḫannari lē kuiški* | `ואַל יחלק אותו ממנו, (ואַל) יתדיין עליו, אף אחד!` | D8 74 (49–50, D12 41–42, D10 56–57 by their word order) |
| {D}UTU-*i menaḫḫanda ēpp-* | `כלפי אֵל הַשֶּׁמֶשׁ מחזיק` | D8 46, 69, 71 |
| BT: 1 UDU(=*ma=kan*) … BAL-*ti*; *akkantaš* ZI-*ni* BAL-*ti* | `(ו)שה אחד לאֵל הַשֶּׁמֶשׁ וגם לְאֵלֵי השמים הוא מקריב,` …; `לנפש המת הוא מקריב.` | BT 11–24 |
| JS: *n=at* (NIM.LÀL) *udau – n=at=šan pēdi=šši dāu* | `X תביא אותו, – ובמקומו תשים אותו!` | JS 1:9–24 |
| JS: … UL *kanēšzi / kanēššanzi*; *šanizziyaz=kan* X-*az* UL *adanzi / akuanzi* | `… אינו מכיר,`; `מX נעים אינם אוכלים / שותים,` | JS 2:5–16 |

**Renderings the next texts will meet.** {LÚ}ALAM.ZU₉ `השחקנים`; {LÚ}*kīta-* `איש־הקיתה`; {LÚ}SAGI.A `הַמַּשְׁקֶה` ★; *wešk-* `ייליל` (inf. `ליילל`); *taptara-* `מקוננת`;
*ḫušt-* `לחש`; *paršiya-* of bread `פרס` (AM); NINDA.GUR₄.RA `לחם עבה`; *āškaz* `מבחוץ` (the Laws' *āšk-* `שער`); GU₄ *āšgaš* `שור־חוץ`; *tuḫḫušta* `נגמר`, *āppāi* `נשלם /
מסתיים`, *zinna-* `סיים`; *panku-* `קהל`; *parā parḫ-* `גירש החוצה` (a person: the Laws have `רדף`); ALAM the statue `פסל`, a drawn figure `תואר` (D8 169); *šaramma* `לחם־שָׁרַמָּה`,
*takarmu-* `לחם־תַּקַרְמוּ`, *arpamar* `לחם־אַרְפַּמַר`, *ḫarašpawant-* `לחמי־חַרַשְׁפָּוַנְט`, *tallu-* `לחמי־תַּלּוּ`; NINDA.GÚG `עוגה`; {GIŠ}INBI `תנובה` (R3); *išqaruḫ* `אִשְׁקָרוּחַ`;
{GIŠ}AL `מכוש` beside {GIŠ}MAR `מעדר` (SG 1:136); {GIŠ}*intaluzzi-* `יעה`; PÚ `מעיין`; {GIŠ}ŠEN `צינור`; {NA₄}*paššila-* `חלוק־אבן`; {GIŠ}ÉRIN ZI.BA.NA (also written {GIŠ}NUNUZ
ZÉ.BA.NA) `מאזניים`; *zapzagi-* `כלי זכוכית`; *šeli-* `ערמה`; *ḫarpali-* `צְבָר`; ŠĀTI `סאה`; MÁŠ `משפחה`; PĀŠU `גרזן`; {TÚG}ŠÀ.KA.DÙ `חגורה`; *muri-* `אשכול`; *gapanu-* `*השורש*`;
*annaš* {GIŠ}GEŠTIN `אֵם־הגפן`; *gurtali-* `סל`; MUŠEN ḪURRI `ציפור־חורים`; *kurakki-* `עמוד`; *šummanza-* `חבל`; *karuššiya-* `השתתק` / -*nu-* `השתיק`; *wagāi-* `נגס` (KU `נשך`);
*kattan ēpp-* `החזיק תחתיו`, *menaḫḫanda ēpp-* `החזיק כלפי` (*ēpp-* `תפס`); *lelḫundai-* `יצק` beside *laḫuwa-* `שפך`; *lila-* `פייס`, *mugai-* `הפציר` (M4); *āra* `מותר` / {D}*Āra* `אָרָה` ★
(the vocalization with two qamatses, against K1's `אָרַה`: H2 has no row); {D}UD-MAM `אֵל הַיּוֹם`; ḫuḫḫaš ḫannaš `הסבים והסבתות`. JS: *šupp-* `ישן`; *kaddu-* `טופר`; *titti(t)ta-* `חוטם`;
{LÚ}KASKAL-*la-* `איש־הדרך`; *šaluina-* `שָׁלוּאִינָה` (as RC 240), *mirmirra-* `מִירְמִירּוּ`; *ḫuwala-* `החוּוָלָה`; *kiš-* imp. `הֵעָשֵׂה`.
`שָׂם` / `שָׂמִים` "put" is vocalized everywhere (unvocalized: "there", "heaven"): worth a trap row.

**Pre-set rows (K1) changed or confirmed.** ALAM: `פסל` (above). *marnuwala-* `נעלמת` without the article (the Hittite is indefinite: "a great road … a vanished road").
*šalliš waštaiš*: HPM says "great **calamity**", not "great loss" (K1's note; the note at D1 1 quotes the tool). "The plough and the threshing-floor burned" (brief §3): the text
burns the plough, the hoe and spade, the vine and the *tarša-*; no threshing-floor is burned; *šartuliyali-* (D10 39, 56, HPM "thresher") is `*המורג*`. All other rows confirmed.

**Gate and base bugs (escaped in the entry).** `נשא` lacks *pidāi* (D1 122); `שחט` lacks *ḫukanzi* (D12 26); `נסך` lacks *šipanz-* (D12 226; the `הקריב` gate has it).
HPM's composite drops *uriš* at JS 1:40 (the manuscript has `u-ri-iš`; translated), and `AMA-an` at JS 2:9 is a correction of `AMA-aš`.
**"Repeated line" differences left:** *nu kiššan memanzi* D1 9 `ואומרים כך:` (K2) against MW 140's future; *nu kiššan memai* D8 72 feminine (the Old Woman); *n=at … appanzi* D8 69 (the
meadow) / 71 (the scales): the Hebrew pronoun follows the noun.

**Brackets.** Rule applied: at least half of the stem's letters preserved → no bracket; less → the whole Hebrew word. A single sign written with two or three letters (ZI, NAR, ALAM) counts
as preserved when any of it is.

**Cruxes for the reviewer.**
- D1 7 *šarlumaš*; 49 GE₆-*an laknu-* (literally "make the night lean"); 86–87 which cup is poured into which; 139 *waḫnu-* of the cup: "turn" (ours) or "turn over" (HPM); 149 *kalgalinai-*: a sound
  (ours, after *galgalturi-*) or a lament (HPM). D8 22 DUḪ.ŠÚ.A; 38 the pig "diverts" the water (irrigation); 46 {D}UTU: HPM "Sun-goddess", ours the masculine by the H2 row; 94, 137 *waššanza* "dressed";
  169 "draw a figure of fruit" (HPM: decorate the statue); 176–177 *makkuya-* "churn"?; 188 *kallikalla-*. D10 9 (very broken); 12 *arḫa kišanzi*; 22 *ḫatta tianzi*; 39, 56 *šartuliyali-*.
- D12 13 *gapanu-* (HPM: the vine itself); 18 {GIŠ}*tarša-*, left transliterated; 32 *wēšš-* "wear" (HPM "graze?"); 102 "they are thirty; also living ones" (HPM: "thirty … are living"); 109 *lappina-*;
  124, 127 is the statue burned, or are the birds burned beside it (ours; the statue is back at 147); 234 *ēšta* "was" for *ēšdu*; 240 *karaptari*; 247 the rope; 268 *taršanzipa-*.
- BT: §§1–5 are the end of another ritual (Görke); whom one entreats there is not said.
- JS: the text 2 fragment may not belong to the poem (Fuscagni, Polvani), and its lines do not say "the dead": the notes and the intro say so. 1:5 unknown; 1:8–13 what "it" is; 1:18 *iyatarmet* one word?;
  1:26 *tapakaliya-*, 1:28 *šappu-* after HPM, starred; 1:33–34; 1:36; 1:47 *aruša*; 1:54 "to the meadow, do not […]". The quotation mark closes at 1:40, where -*wa* stops.
- D1 1, 53, 199; D12 274: one wording for "happens" (*kiš-* `קורה`) and "becomes" (`נעשה`): a split by sense.

**Parallels (for the index):** D1 2, 3, 8, 14, 15, 32, 49, 67, 69, 72, 73, 77, 137, 172; D8 42, 45, 51, 60, 62, 65, 73, 75, 79, 100, 158; D10 13, 39; D12 102, 124, 128, 163, 178, 232, 234, 247; BT 5, 7;
JS 1:17, 1:40, 1:45, 2:5. The strongest: D1 67 / 69 ↔ Jer 16:7 (bread broken and a cup drunk for the dead); D10 13 ↔ 1 Kgs 19:21, 2 Sam 24:22 (the oxen's gear burned); D8 73 ↔ Isa 30:23 (`כַּר נִרְחָב`);
D12 232 ↔ Qoh 9:6 (the anger of the dead); BT 7 ↔ Exod 13:19, 2 Sam 21:13; JS 2:5 ↔ Job 7:10. Not used in the lines' apparatus: 1 Sam 28 and Amos 6:9 (no necromancy and no burning of a body is in these lines).

### Reviewer 1, BT, JS
Written 2026-12-23. All 157 entries read whole against the transliteration, the manuscripts and rank 3 (Görke, Fuscagni, with the HPM introductions and footnotes on disk), for fidelity, brackets (also by script), consistency (lemma ↔ Hebrew by script) and Hebrew. The clean files are not rebuilt.

**BT: 4 `>` lines changed.** 1 *anda ēpp-* `*פותחים*` → `*מצרפים*` ("take in": HPM "bezieht man ein"; "begin" has no support); 5 *šarā dā-* `*מסלקים*` → `*לוקחים מעלה*` (literal, as RC 249; the clearing-away stays in the note);
8 `וכל עוד (נמשכים) ימי ההפצרה,` (a broken sentence); 22 `[מקריב]`. Notes: 2 and the introduction (the first ritual too is probably for a dead person: HPM; the tablet does not say), 5, 12 (Allani and the Sun-goddess of the Earth are listed side by side, not identified), 15 (a fear no line states), 20.

**JS: 9 `>` lines changed.**
- *Misreadings:* 1:27, 1:34 `מָחוּץ`, 1:32 `מְחוּצָה` vocalized (unvocalized: "outside").
- *Grammar:* 1:115 `והם מפוזרים אל כלי־טִיפִּי אחד.` (*=at* is the subject); 3:15 *šēliyaš* pl. `הערמות`.
- *Brackets:* 1:52 `אני [הולך]?`, 2:13 `[משרפרף]`, 2:15 `[טוב]`, 3:23 `[הרעה]`.
- *Notes and claims:* 1:1 ("the soul is awake"), 1:8 ("lost in sleep"), 1:30, 1:40 ("the most famous lines"), 1:47, 1:51, 1:54, 2:9 (sisters, not brothers), 2:17 (figurines are not said to be made of *šaluina-*) corrected or softened; the heading of 2 § 2 no longer says "mud and muddy water"; the introduction names Polvani's view (birth, not death).

**Cruxes.** Confirmed: BT 7 ("the bones … were brought"), 14–15; JS 1:5 left as `…?`; 1:8–13 "it" left open; 1:18 `השפע שלי` (all scholars before the edition); 1:26, 1:28 starred; 1:33–36; 1:43 `דרך נעלמת`; 1:47 `*הצידה*`; the quotation mark closed at 1:40, where -*wa* stops (HPM: the speech
goes on; said in the note). JS 2: no line says "the dead" or that they "know": only *UL kanešš-* "do not recognize"; the notes say so, and Qoh 9:5 stands as a [divergence]. What is eaten and drunk stays transliterated (`שָׁלוּאִינָה`, `מִירְמִירּוּ`), glossed in the notes.

**For other texts.** OA (project 5) has `מחוצה` unvocalized twice (`נִי, שִׁי, הדרך משמאל מחוצה,`; `"פַּתִּיָּה מחוצה מטה."`): it reads "outside"; vocalize `מְחוּצָה`. A trap row for `מחוץ` / `מחוצה` with *walḫ-* would catch it (a table gap). SISKUR in BT 9 is `מנחה` (an offering given), as in OA and QV:
K5's "rites `טקס`" needs the words "by sense".
**Index.** BT 5 ↔ Gen 50:10 is now conditional (whether the first ritual is for a dead person is not said).

**Second and third read-throughs, separately (after the merge and build).**
- **(b) Consistency:** BT 0, JS 1: JS 1:114 *līta* is PB 202's *lēti-*: `לֶיטִי?`. The bone rite's offerings (BT 11–25) and the poem's refrains agree copy against copy.
- **(c) Hebrew:** BT 1, JS 10.
  BT 7 `מארץ (אחרת)` (`מן הארץ` reads "from the Land" or "from the ground"; HW² and CHD in HPM's footnote: a distant land).
  **JS 1:1–4** `יָשֵׁן`, `יְשֵׁנִים`, `יְשֵׁנָה` vocalized: unvocalized, the poem opened with an *old* ox, sheep, heaven and earth (the heading and the introduction too).
  JS 1:10, 13, 16, 21, 24 `ותשים אותו במקומו!` / `וישימו …` (`ובמקומו תשים אותו` reads "and instead of it"): **this replaces the fixed string of translator 2's table**, at all five copies.
  JS 1:119 `ומתחת (לה) לחם־צבא` (it read "and beneath a soldier-bread").
- **For other texts:** `ישן` "asleep" stands unvocalized in HE 4:15 (`וכחמור ישן`: "an old donkey"); a trap row for `ישן` with *šupp-* would catch it.
