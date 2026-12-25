# Project: Ugaritic divination and horse medicine (KTU 1.86, 1.103, 1.127, 1.163, 1.140, 1.78; 1.85, 1.71, 1.72)

Round 9, run 5 (2026-12-18). Coordinator: the run's session; translators as sub-agents, one at a time, each with
`../translator-brief--ugaritic.md` (its §10 for this run).

## Scope

How Ugarit read signs and cured (plan: `../../translation-program.md`, Round 9 run 5; `../../curation-surveys/program-2026-11/region--levant-arabia.md`, levant-arabia-12):
- **KTU 1.86** (34 lines), "the document of dreams" (*spr ḥlmm*): dream omens of animals and men; badly damaged after
  line 12 – translated whole, the gaps shown.
- **KTU 1.103** (59), birth omens on the Babylonian *šumma izbu* model: "when a ewe gives birth to …, the land / the
  king / the enemy …" (CUC holds 1.103 without the join 1.145).
- **KTU 1.127** (32), a list of sacrifices and vows with omens at its end ("if a town is seized, if death goes up …").
- **KTU 1.163** (18), lunar omens ("if the moon at its rising …").
- **KTU 1.140** (14), birth omens (a second tablet, broken on the right).
- **KTU 1.78** (6), the "eclipse" text: on the sixth day of the new moon of Ḫiyyaru the sun set, her gatekeeper Rashap;
  the livers were examined.
- **KTU 1.85** (32), the hippiatric manual "document of the good (remedies?) for horses": symptom → recipe → "pour it
  into his nostrils"; **1.71** (29) and **1.72** (40), its damaged copies, translated as their own files (each copy's
  readings; the Hebrew copies 1.85's wherever the Ugaritic is the same).

## Base text and versions

CUC v0.2.8 (KTU³) with its machine parses; DULAT (the CUC lexicon). Rank 3 (not in the folder; never quoted verbatim):
Pardee, *Les textes hippiatriques* (1985) and *Ritual and Cult at Ugarit* (2002); Cohen and Sivan (1983); del Olmo Lete
(2014). The Akkadian omen series (*šumma izbu*, *Enūma Anu Enlil*) are the model of 1.103, 1.140, 1.163: the folder's
Akkadian omen formula *šumma* `אִם` is the Ugaritic *hm*'s Hebrew too (renderings §13.2).

## Line numbering

KTU's (= CUC's), one-column tablets: `### <line>`.

## Decisions (coordinator, before the first line)

- renderings §13 (pre-set; the translator may revise with a reason).
- 1.71 and 1.72 are copies of 1.85: one Hebrew for the same Ugaritic (`pars` shows the lines); where a copy's reading
  differs, the copy's own reading is translated and noted.

## Progress log (coordinator)

- 2026-12-18: keys in `ugarit_tools.py` (project 8), renderings §13, gates tested (`selftest`).

## KTU 1.85, 1.71, 1.72, 1.103, 1.140, 1.163, 1.78, 1.86, 1.127 (Round 9 run 5, translator 2)

Translator 2 of Round 9 run 5, 2026-12-18. One section for the nine tablets (brief §10), one line per tablet under each
sub-heading where they differ. Files: `annotated-<KEY>.rtl.md`, `translation--intro-<KEY>.rtl.md`, generated
`translation-<KEY>.rtl.md` for each key; the project head `translation--head.rtl.md` (new: the project had none);
`translation.rtl.md` built.

### Scope

All 264 CUC lines, every line translated with its gaps:
- **1.85** (32): the hippiatric manual *spr nʿm śśwm* `ספר נועם הסוסים`: six symptoms (*ygʿr*, *ḫr*, no dung or urine,
  *aḫd akl*, *yraš*, *yraš w ykhp*), each with its materia medica and the formula "pounded together and poured into its
  nose"; 20–29 partly broken.
- **1.71** (29) and **1.72** (40): its copies, very broken (most lines restored by KTU³ from 1.85); translated as their own
  files, 1.85's Hebrew wherever the Ugaritic is the same.
- **1.103** (59, without the join 1.145): the birth omens of a ewe, *šumma izbu* style: "and it has no X: the land / the
  king / the enemy …".
- **1.140** (14): birth omens of a woman (*k tld aṯt*), the right half lost.
- **1.163** (18): lunar omens (new moon, third day, colour at rising, a falling star on day 30).
- **1.78** (6): the "eclipse" report.
- **1.86** (34): the dream book; legible to line ~12, a few words after.
- **1.127** (32): a list of sacrifices and vows; the omen + rite of 30–32 (a town seized, death going up: each house takes
  a goat and looks into the distance).

### Sources consulted

- CUC v0.2.8 (KTU³) through `ugarit_tools.py data / pars / lex / lexmap / freq / dulat`; DULAT through CUC's lexicon (and
  `../../sources/CUC/…/lexicon_and_grammar/ugaritic_lexicon.txt`, which has no full entries).
- Rank 3 (Pardee 1985 and 2002, Cohen & Sivan 1983, del Olmo Lete 2014) is not in the folder: never quoted; named only for
  the general state of a question (the eclipse dates, the *šumma izbu* model).
- ≈ 75 verses printed with `check_bible_quotes.py --show` before quoting; the checker run over all my files.

### Decisions

- **The recipe formula (1.85, binding for 1.71/1.72 and any later hippiatric line):** *k X śśw* = `כי X סוס` – without
  the article, the casuistic style of `וְכִי יִגַּח שׁוֹר` (Exod 21:28); *ydk aḥdh w yṣq b aph* = `יוּדַךְ יחדו וְיוּצַק
  באפו.` – both verbs passive (DULAT lists *dkk* only as "to be pounded"; *yṣq* read as the Gpass, as 1.3 II:31 `הוּצַק`
  and Lev 21:10 `יוּצַק`), against §13.2's active `יִצֹּק` (the active "one pours" is noted at 1.85:4). Shortened forms
  as the tablet shortens them (`יוּדַךְ וְיוּצַק באפו.`, `יוּצַק יחדו [באפו.]`). `יוּדַךְ`, `יוּצַק` always vocalized.
- **Symptoms:** *gʿr* keeps the corpus's `גער` (`*יגער*` italic: a horse's cry/snort; Arabic *ǧaʾara* "to low"); *ḫrr*
  `*מתפתל*` (DULAT "spasms"; `התכווץ` is *ġṣ*'s); *ḫrʾ* `יחרא` / `חרא` (the cognate; 2 Kgs 18:27 ketiv/qere in the note)
  and *ṯn* Gt `ישתין` [cognate]; *ʾḫd akl* `אחז אוכל` (1.85 suffix `אחז`, the copies' prefix *yiḫd* `יאחז`); *rʾš*
  `*ינענע־ראש*` (one verb, maqaf); *khp* `ישוח`; *mid* `מאוד`.
- **Materia medica:** cognates where sure – *dblt* `דבלה`, *ṣmq* `צימוקים`, *qmḥ* `קמח`, *ṯqd* `שקד`, *yṯn* `ישן`, *bln*
  `בליל` (Job 6:5, Isa 30:24), *pr* (I) `פרי`, *drʿ* `זרע`, *grn* `גורן`, *mskt* `מסך`, *dlḥt* `דלוח` (Ezek 32:2), *mss*
  (vb) `יימס`, *ḥmr* `חמור`, *gd* `גד`; by meaning – *mss* (n.) `מיץ`, *mkšr* `סולת`, *aškrr* `שעווה`, *qṭ* `פשתה`, *bql*
  `לתת`, *tmṯl* `מידה שווה` (the root משל is *mšl*'s gate), *bṣql* `ניצן` (as 1.19 II:13); transcribed in italics,
  vocalized, DULAT in the note – *ʿqrbn* `*עַקְרַבָּן*`, *mndġ* `*מַנְדַּג*`, *mġmġ* `*מַגְמַג*`, *ʿrgz* `*עַרְגַּז*`,
  *ḫndrṯ* `*חַנְדַּרְת*`, *qlql* `*קַלְקַל*`, *nnu* `*נִנּוּ*`, *irġn* `*אִרְגַּן*`, *ʿṯrb* `*עַתְרַב*`, *ṯmrg* `*תַּמְרַג*`,
  *ʿbk* `*עַבַּךְ*`, *ḥḏrt* `*חַזֶּרֶת*?` (perhaps Mishnaic חזרת), *dprn* `*דַּפְרָן*`. *ṯqd mr* = `שקד מר` (*mr* (II)
  "bitter"; CUC's "myrrh" in the note).
- **št (II)** (before plants, wax, semolina): transcribed `*שֵׁת*` everywhere – DULAT/CUC "root?" fits "juice of the *št*
  of cardamom" but not "*št* of wax"; the verb "put" (*š-t*) is the other reading; the Hebrew letters keep both.
- **1.85:1** *spr nʿm śśwm* = `ספר נועם הסוסים` (*nʿm* `נועם`, §4.3).
- **Omens – the protasis:** *k tld* `כי תלד` (§13.2) – only 1.103:1 and 1.140; 1.103's own protasis is *w in X bh*
  `ואין X בו` (no conditional particle; the heading line governs); *hm* `אם` in 1.163, 1.86:7, 1.127:30.
- **The apodosis strings (fixed in 1.103, repeated identically in 1.140 and 1.163):** `המדינה תיספה`; `רעב יִכּוֹן במדינה`
  (*kn* = `כון`, as 1.17 I:25); `המלך יאחז את מדינת אויבו`; `בהמת המדינה תיספה`; `האויב יספה את בהמת המדינה` (*ḫlq* D =
  qal `ספה`, Gen 18:23, beside G `נספה`); `המלך לא יפיק משפחה`; `האויב ישדד את המדינה`; `ויחסלנה` / `ייחסל` (*ḥsl* =
  `חסל`, Deut 28:38); `האלים ייטשו את המדינה` (*bʿr* II = `נטש`, Kirta's); `מדינת האויב תיספה`; `המלך ישלים לאויבו`;
  `המלך יעוז על …` (Ps 9:20); `עזרה תִּכּוֹן` (1.140:8).
- **ḥwt** = `מדינה` (§13.2 kept: the meaning word for "land, country"); *ib* `אויב`; *rġbn* `רעב`; *bhmt* `בהמה`; *at* (II)
  "ominous sign, anomalous foetus" = `אות` (probably the cognate, as Akk. *ittu*); *ṯknt* `צורת`.
- **Body parts (1.103):** cognates – *šq* `שוק`, *pit* `פאה`, *ušk* `אשכים`, *krʿ* `כרע`, *udn* `אוזן`, *lšn* `לשון`, *špt*
  `שפה`, *ṭḥl* `טחול`, *šr* (IV) `שֹׁר` (navel; Ezek 16:4), *qrn* `קרן`, *šir* `שְׁאֵר`; by meaning – *lṣb* `מצח`
  (corpus), *aṯrt* (I) "back of the head" `עורף` (not the goddess), *ḥrṣp* `*קרסול*`, *ḥr* `קרביים` (Lev 1:9; `מעיים`
  is 1.3 V:25's *mmʿm*), *kb* (II) `קבה`, *ušr* `איבר` (plene, apart from *ibr* `אבר`), *irn* "puppy" `*כלבלב*` (`גור`
  is *inr*'s), *ḫpṯ* "fugitive" `*פליטיו*` (the cognate `חָפְשִׁי` would mislead: a note).
- **1.103 others:** *ʿṭp* `יעטפו` [cognate, Gen 30:42]; *rps* `ירפוס`; *spʾ* `יטרוף` (corpus); *šdd* `ישדד`; *prš* N
  `תיפרש`; *mrḥ* `רמחי`; *dll* `*תדללנה*` / `*תדלדל*`; *ḫrd* `משמר`; *tpšlt* `דיכוי`; *mṣqt* `מצוקה`; *ṯnn* `*שִׁנְאָן*`
  (Kirta's); *mṯn rgm* `משנה מילה` ("a variant", the scribe's note; §12.4); *madt* `לרוב`; *ʾṯr* `*יְאַשֵּׁר*` (Prov 4:14);
  *špšn* (45) = `השַּׁפְּשׁ` – the sun goddess or the Hittite king's title "the Sun" (note).
- **1.163:** *yrḫ* moon `הַיָּרֵחַ` / month `יֶרַח`; *ḥdṯ* (II) "new moon" = `חֹדֶשׁ` (1 Sam 20:5), vocalized; *ʿlyh* = *ʿly* G
  inf. `בעלותו` (CUC's "place of sacrifice" rejected); *pḥm* `פחם` [cognate, Prov 26:21: a glowing coal – red]; *yrq*
  `ירקרק` [cognate, Lev 13:49]; *qdr* `קדרות` [cognate, Joel 2:10]; *ġrplt* `ערפל` (the gate licensed by *ġrpl*); *mẓr*
  `גשם` (`מטר` is *mṭr*'s); *yh* `יכהה`; *phy* N `ייראה`; *bṣr* N `*יִצָּפוּ*`; *irš* (n.) `*תביעה*`; *qbṣt* `קבוצה`;
  *kbkb* `כוכב`.
- **1.78:** *bṯṯ* = L of *bṯ* `*בּוֹשֵׁשׁ*` (Exod 32:1's form) – the text's one word and CUC's parse; *b ṯṯ* "on the sixth"
  in the notes and the intro; *ḫyr* `חִיָּר` (= Iyyar); *ʿrbt* `נכנסה` (§5.4); *ṯġrh* `שוערה`; *kbdm tbqrn* `כְּבֵדִים
  בִּקְּרוּ` (§12.9, §13.2; Ezek 21:26); *skn* (III) `סכנה` [cognate] (CUC's "prefect" and §12.4's *skn* (II) stele in the
  note).
- **1.86:** `ספר החלומות` (§13.2, §9; CUC's *ḥlm* (II) "growing animal" in the note – 28 *b ḥlm* decides); *alp* `בקר`;
  *pr* `פר`; *prt* `פרה`; *nkt* `*תּוּקְרַב*`; *ʿṯtrt* the goddess (CUC's TN rejected); *mdl* `*חבוש*`; *llu* `טלה` (1.1
  IV:32 `טלאים`); *imr* `כבש` (corpus; Aram. `אִמַּר` in the note); *ʿz* (II) `עז`; *ḫrmṯt* `חרמש` [cognate]; *mʿbd*
  `*מעבד*`; *šqym* `המשקים` (Gen 40); *šin* `*נעלים*`; *ʿṯtr* `עַתְּתַר`; *šʿrm* `שעורים`.
- **1.127:** §12.9's words; *nat* `קינה` (`אֲנִיָּה` would collide with *any* `אֳנִיָּה`); *sprt* `מרשם`; *qrwn*
  `*קְרָוָן*` (`קָרְבָּן` reserved for *qrb*); *ypḫ* `*יָפֵחַ*?`; *ṯr dgn* `השור דָּגָן`; *qrt* `קריה`; *tuḫd* `תיאחז`;
  *mt yʿl bnš* `מָוֶת יעלה (על) אֱנוֹשׁ` (Jer 9:20); *ʿz* `עז`; *ḥdy* `חזה`; *mrḥqm* `מרחוק`.
- **bnš** = `אֱנוֹשׁ` (sg., collective "people", always vocalized: unvocalized it reads "mortal, sick"), pl. *bnšm* `בני
  אֱנוֹשׁ` – by the etymology *bin-nāši* and the meaning; `אנשים` stays *nšm*'s (see Proposals).
- **Drafting note:** the lines were first drafted vocalized and then stripped by a script (keeping the maqaf) to plene
  spelling, the vocalization kept only for names (first occurrence), §5.3 words, transcriptions and ambiguous words
  (`יוּדַךְ`, `מֶסֶךְ`, `שָׁקֵד מַר`, `כֶּרַע`, `עַז`/`עֵז`, `שָׁנָה`, `בָּקָר`, `אֱנוֹשׁ`, `חֹדֶשׁ` …); the plene forms were
  fixed by a word map (`ייפול`, `תיספה`, `ייחסל`, `אוזן`, `צימוקים` …) and the result read line by line.

### Open decisions for the user

- 1.78:1 *bṯṯ*: "was put to shame" (`*בּוֹשֵׁשׁ*`, chosen: the eclipse reading) or *b ṯṯ* "on the sixth (day)".
- 1.78:6 *skn*: "danger" (chosen) or "the prefect".
- 1.86:1 *ḥlmm*: "dreams" (chosen) or "growing animals" (CUC; Job 39:4).
- *št* (II) in 1.85 and copies: noun "root?" or the verb "put" (transcribed, undecided).
- 1.103:45 *špšn*: the sun goddess or the Hittite king ("the Sun").
- 1.103:58 *ybʿr*: "abandon / drive away" (`*יטוש*`, chosen) or "burn".
- 1.127:12 *l k*: "for you" (chosen) or two particles.

### Progress log

- Drafted in the order 1.85, 1.71, 1.72, 1.103, 1.140, 1.163, 1.78, 1.86, 1.127; each saved at once, `fill`, `verify KEY`
  and the quote check run after each.
- **(a) fidelity:** brackets checked against CUC (a restored root or most of it `[ ]`; one restored letter or suffix no
  bracket); 1.127:6 an added `ל־` removed (`תַּרְמָן, ו`); 1.103:17 *yuḫd* passive `ייאחז` (not `יאחז`).
- **(b) consistency:** `lexmap` over every lemma of the nine tablets: *bṣql* moved from `נבט` to the corpus's `ניצן`
  (1.19 II:13); *ḥr*, *irn*, *ušr*, *mẓr*, *nat*, *qrwn*, *tmṯl* chosen to avoid existing words; the formula and the
  apodosis strings checked by `verify` (one repeated-line difference, 1.71:5 vs 1.85:5: KTU³'s inner gap `…`, justified
  in the entry).
- **(c) Hebrew:** the generated translation read whole; the whole draft converted from vocalized to plene unvocalized
  (see Decisions); `אֱנוֹשׁ`, `בָּקָר`, `שָׁנָה`, `יֵצֵא`, `כְּבֵדִים בִּקְּרוּ`, `שֹׁר` vocalized.
- **Quotes:** the checker flagged five quotations on its first runs, each fixed after printing: one remembered wrongly
  (Gen 41:26 `הַטֹּבֹת`), three single words whose verse has another form (Isa 22:15 `הַסֹּכֵן`, twice; Judg 6:11 `חֹבֵט`),
  and a Mishnah reference read as Genesis (reworded); two citations written `` `…`, Book `` (unchecked) were rewritten.
  `check_bible_quotes.py` over all my files: 0 problems. `verify <9 keys> --strict`: 0 problems.

### The text on its own terms

- **A horse worth a book** (1.85:1): the only West-Semitic veterinary manual is for horses – the chariot animal of the
  *mrynm* nobility; it was copied at least three times (1.71, 1.72), a professional text taught and kept.
- **Medicine as kitchen and field** (1.85:2–32): figs, raisins, malt flour, almonds, coriander, fodder, wax and the
  threshing floor's semolina – what the stable and the store-room held; "old" figs and raisins chosen on purpose.
- **One gesture for every illness** (1.85:6 …): pound, mix, pour into the nostrils – the horse cannot be made to swallow.
- **The casuistic mind** (1.85, 1.103, 1.140): "if X – then Y" for the horse's colic and for the kingdom's fate alike:
  the same legal-scientific sentence as the law codes.
- **The body as a text** (1.103): every missing or extra limb of a lamb is a word about the land, the king, the enemy;
  right is "ours", left the enemy's (35/37); the logic is often transparent (no testicles – "the seed of that land will
  be finished", 14; a large member – "the king's lances will be raised", 47).
- **Scholarship in the margin** (1.103:6, 18): *mṯn rgm* "variant" – the Ugaritic scribe collated omen collections like
  his Babylonian teachers.
- **Gods who leave** (1.103:41, 56): the worst apodosis is not famine but "the gods will abandon the land".
- **Resheph at the gate** (1.103:40; 1.78:4): the plague god finishes the herd, and keeps the sun's gate.
- **Watching the sky nightly** (1.163): the new moon, its colour at rising (red as an ember, yellow-green), a falling
  star on day 30 – the same colour words as the priest's inspection of a skin disease (Lev 13:49).
- **A report, not a manual** (1.78): date, sign, liver inspection, answer ("danger") – divination at work.
- **Dreams of animals** (1.86): an ox means "a year" – the logic of Pharaoh's cows; the king's cupbearers appear inside
  the dreams.
- **A rite for the city in danger** (1.127:30–32): siege or plague – each house takes a goat and "looks into the distance".

### Key parallels

- 1.85:2 *k ygʿr śśw* ↔ Exod 21:28 `וְכִי יִגַּח שׁוֹר` [equivalent]: the casuistic sentence with an animal.
- 1.85:4 *yṣq b aph* ↔ Lev 21:10 `אֲשֶׁר יוּצַק עַל רֹאשׁוֹ` [cognate]; 1.85:3 *dk* ↔ Num 11:8 `אוֹ דָכוּ בַּמְּדֹכָה`.
- 1.85:31 *dblt*, *ṣmqm* ↔ 1 Sam 25:18 `וּמֵאָה צִמֻּקִים וּמָאתַיִם דְּבֵלִים` [cognate]; 1.85:18 *bln* ↔ Job 6:5, Isa 30:24.
- 1.103:2 *ʿṭp* ↔ Gen 30:42 `הָעֲטֻפִים` [cognate]: the weak lambs of the flock.
- 1.103:3, 40, 2 (famine, Resheph, cattle) ↔ Deut 32:24 `מְזֵי רָעָב וּלְחֻמֵי רֶשֶׁף … וְשֶׁן בְּהֵמֹת` [cognate].
- 1.103:14 *ušk* ↔ Lev 21:20 `מְרוֹחַ אָשֶׁךְ` [cognate; divergence: a blemish as omen vs as disqualification]; *ḥsl* ↔ Deut
  28:38; 1.103:58 *šr* ↔ Ezek 16:4 `לֹא כָרַּת שָׁרֵּךְ` [cognate].
- 1.163:12–14 *pḥm*, *yrq* ↔ Lev 13:49 `יְרַקְרַק אוֹ אֲדַמְדָּם`, Joel 3:4; 1.163:2, 7 ↔ Isa 47:13 `הַחֹזִים בַּכּוֹכָבִים
  מוֹדִעִים לֶחֳדָשִׁים`.
- 1.78:5 *kbdm tbqrn* ↔ Ezek 21:26 `רָאָה בַּכָּבֵד` [cognate]; 1.78:1 *bṯṯ* ↔ Exod 32:1 `בֹשֵׁשׁ`.
- 1.86:1 ↔ Gen 41:26 (cows = years) [equivalent], Deut 13:2 (dream and sign); 1.86:24 *šqym* ↔ Gen 40:9 `שַׂר הַמַּשְׁקִים`.
- 1.127:30–31 ↔ Jer 9:20 `כִּי עָלָה מָוֶת בְּחַלּוֹנֵינוּ` [cognate]; Lev 16:10 the goat [divergence].

### Lines shared with other tablets

- 1.71 and 1.72 copy 1.85 line for line where the Ugaritic is the same (each line marked `[מקבילה: 1.85 …]`); their own
  readings translated and noted: 1.71:7 *ššw* (error for *śśw*), 1.71:9 / 1.72:12 *ḫra* `חרא`, 1.71:11 / 1.72:16, 21
  *yiḫd* `יאחז`, 1.72:21 *arl* (error for *akl*, `אוכל?`), 1.72:26 *yṣq* without *ydk*, 1.72:28 *dprn*, 1.72:39 *tdkn*
  `תּוּדַכְנָה`, 1.71:27 / 1.72:37 the extra *w*, 1.71:22 *ʿqrb*.
- 1.140:6 = 1.103:59's apodosis; 1.140:11 = 1.103:29 (`לא יפיק משפחה`); 1.140:4 ↔ 1.103:57; 1.163:1, 15 ↔ 1.103:8.
- 1.163:16 = 1.163:12 (brackets differ only).

### Proposals for the shared renderings

1. **The recipe formula** (for any hippiatric or medical line): `כי X סוס` + `יוּדַךְ יחדו וְיוּצַק באפו.` (both passive;
   §13.2's `יִצֹּק` replaced, reason above). *aḥdh* `יחדו` (spelt without yod, apart from Kirta's *mʿ* `*יחדיו*`).
2. **The omen formulas** (for any later omen line, and the letters that quote omens): protasis `כי תלד …` / `ואין X בו`
   / `אם …`; the apodosis strings listed under Decisions; *ḫlq* D `ספה` (qal), G `נספה`; *ḥsl* `חסל`; *kn* `כון`.
3. **bnš** = `אֱנוֹשׁ` / pl. `בני אֱנוֹשׁ` (always vocalized). For the letters translator: *bnš* "a man, personnel" – the
   same Hebrew (`אֱנוֹשׁ`, `בני אֱנוֹשׁ המלך` for *bnš mlk*), or a reasoned change before the first letter.
4. **ḥwt** `מדינה` kept, and **mdnt** (1.3 II:16 `מדינות`) should move: DULAT *mdnt* "city, town, townsfolk" – the
   cognate of `מדינה`, but its meaning is the Aramaic "city", not the Hebrew "province/land"; meaning first (§6.4): e.g.
   `עיירות` / `*יושבי עיר*`, the cognate in the note – so that `מדינה` stays one lemma's (*ḥwt*).
5. **ḥmr** "donkey" keeps its cognate `חמור`; *pḥl* (1.4 IV:5, 9 `חמור`) collides – the cognate keeps the word (§5.2):
   *pḥl* to another word (e.g. `עַיִר` is *ʿr*'s; `*פֶּחֶל*` transcribed, or `חמור` kept as an accepted split, noted).
6. **New one-lemma renderings:** *spr nʿm* `ספר נועם`; *gʿr* (of a horse) `*יגער*`; *ḫrr* `*מתפתל*`; *ḫrʾ* `חרא`; *ṯn* Gt
   `השתין`; *rʾš* `*ינענע־ראש*`; *khp* `שח`; *dkk* `יוּדַךְ`; *mss* (vb) `נמס`, (n.) `מיץ`; *mskt* `מסך` (with *msk*:
   noted split); *dlḥt* `דלוח`; *bln* `בליל`; *qṭ* `פשתה`; *mkšr* `סולת`; *aškrr* `שעווה`; *bql* `לתת`; *qmḥ* `קמח`;
   *dblt* `דבלה`; *ṣmq* `צימוק`; *yṯn* `ישן`; *ṯqd* `שקד`; *pr* (I) `פרי`; *tmṯl* `מידה שווה`; *grn* `גורן`; *at* (II)
   `אות`; *ṯknt* `צורה`; *ʿṭp* `עטף`; *šdd* `שדד`; *rps* `רפס`; *dll* `דלל`; *prš* N `נפרש`; *ḫrd* `משמר`; *tpšlt* `דיכוי`;
   *mṣqt* `מצוקה`; *šq* `שוק`; *ušk* `אשך`; *krʿ* `כרע`; *udn* `אוזן`; *ṭḥl* `טחול`; *pit* `פאה`; *ḥr* `קרביים`; *kb*
   `קבה`; *šr* (IV) `שֹׁר`; *ušr* `איבר`; *aṯrt* (I) `עורף`; *ḫrṣp* `קרסול`; *irn* `כלבלב`; *ḫpṯ* `פליט`; *qṣr*, *qṣrt*
   `קצר`, `קוצר`; *ḥdṯ* (II) `חֹדֶשׁ`; *qdr* `קדרות`; *pḥm* `פחם`; *yrq* `ירקרק`; *mẓr* `גשם`; *yh* `כהה`; *qbṣt* `קבוצה`;
   *skn* (III) `סכנה`; *ḫyr* `חִיָּר`; *ʿḏrt* `עזרה`; *ḫrmṯt* `חרמש`; *šqy* `משקה`; *llu* `טלה`; *ʿz* (II) `עז`; *šʿrm*
   `שעורים`; *nat* `קינה`; *sprt* `מרשם`; *qrwn* `*קְרָוָן*`; *mrḥq* `מרחוק`.
7. **Gate note (no change needed):** the `עֲרָפֶל` gate passes *ġrplt* (substring of the licence); a translator should not
   use `עָנָן`/`עֲנָנִים` for *ġrplt*.

### Lessons for the guidelines

- **The ★ "draft unvocalized" rule broke again** (this translator drafted all nine tablets vocalized and converted them
  by script at the end): the conversion needs a plene word map (`ייפול`, `תיספה`, `ייחסל`, `אוזן`, `שלוש` …) and a keep
  list – the cost the rule warns about; the brief should put the rule in the first line of the prompt.
- **A list-text needs its lexical collisions checked before drafting** (`lexmap` on every materia-medica and body-part
  lemma): three of my first choices (`נבט`, `גור`, `מעיים`) were already other lemmas' words in the epics.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (KTU 1.86)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | ⸢s⸣[p]⸢r⸣ ḥlmm . alp . šnt . w | ספר החלומות: בָּקָר – שָׁנָה, ו | `כִּי יָקוּם בְּקִרְבְּךָ נָבִיא אוֹ חֹלֵם חֲלוֹם; וְנָתַן אֵלֶיךָ אוֹת אוֹ מוֹפֵת` (דברים יג:ב) | cognate | החלום והאות באותו פסוק, שתי הדרכים לדעת את העתיד שהלוחות האלה רושמים |
| 1 | ⸢s⸣[p]⸢r⸣ ḥlmm . alp . šnt . w | ספר החלומות: בָּקָר – שָׁנָה, ו | `שֶׁבַע פָּרֹת הַטֹּבֹת שֶׁבַע שָׁנִים הֵנָּה` (בראשית מא:כו) | equivalent | פרעה חולם בקר, ויוסף פותר: כל פרה היא שנה. |
| 9 | w ḥm⸢r⸣[xxx] . ⸢xx⸣ ḥmr . ⸢xx⸣ | וחמור[…] … חמור … | — | cognate | `חֲמוֹר` (`../renderings.md` §13.2). |
| 15 | llu . bn . ⸢md/l⸣ | טלה, בן … | `וַיִּקַּח שְׁמוּאֵל טְלֵה חָלָב אֶחָד` (שמואל א ז:ט) | equivalent | "טלה חלב", היונק. |
| 16 | imr . ḫ⸢mx⸣ | כֶּבֶשׂ … | `וְדִכְרִין וְאִמְּרִין` (עזרא ו:ט) | cognate | *imr* הוא `אִמַּר` הארמי. |
| 23 | mʿbd . ḫrm⸢ṯt⸣ […] | *מַעֲבָד* חרמש […] | `מֵהָחֵל חֶרְמֵשׁ בַּקָּמָה` (דברים טז:ט) | cognate | אותה מלה בדיוק. |
| 24 | w kśt . šq⸢ym⸣ | ו*כֶּשֶׂת*? הַמַּשְׁקִים | `וַיְסַפֵּר שַׂר הַמַּשְׁקִים אֶת חֲלֹמוֹ לְיוֹסֵף` (בראשית מ:ט) | cognate | המשקים, ובחלום. |
| 28 | b ḥlm . ⸢a/tṯyxxxxx⸣n⸢px⸣ | בחלום … | `בַּחֲלוֹמִי וְהִנֵּה גֶפֶן לְפָנָי` (בראשית מ:ט) | cognate |  |

### Parallels index (KTU 1.103)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | ṯknt ṣin . [k t]⸢l⸣d at . abn . madtn tqln b ḥwt | צורת הַצֹּאן: [כי] תלד אות – אבנים לרוב תיפולנה במדינה. | `וְנָתַן אֵלֶיךָ אוֹת אוֹ מוֹפֵת` (דברים יג:ב) | cognate? | *at* (DULAT: "אות מבשר רע, עובר משונה") הוא כנראה בן דודו של `אוֹת` העברי ושל *ittu* האכדי ("סימן, אות") |
| 1 | ṯknt ṣin . [k t]⸢l⸣d at . abn . madtn tqln b ḥwt | צורת הַצֹּאן: [כי] תלד אות – אבנים לרוב תיפולנה במדינה. | `אִשָּׁה כִּי תַזְרִיעַ וְיָלְדָה` (ויקרא יב:ב) | equivalent | `כִּי תֵלֵד` – הנוסחה הקזואיסטית של . |
| 2 | ʿlh n⸢ḥ⸣[š .] ⸢y⸣aṯr yld . bhmth t⸢ʿṭpn⸣ | עליו נָחָשׁ *יְאַשֵּׁר* – ילדי בהמתו יעטפו. | `וּבְהַעֲטִיף הַצֹּאן לֹא יָשִׂים; וְהָיָה הָעֲטֻפִים לְלָבָן` (בראשית ל:מב) | cognate | אותו פועל, באותו עולם: רועי הצאן מבחינים בוולדות החלשים (`הָעֲטֻפִים`) ובחזקים |
| 2 | ʿlh n⸢ḥ⸣[š .] ⸢y⸣aṯr yld . bhmth t⸢ʿṭpn⸣ | עליו נָחָשׁ *יְאַשֵּׁר* – ילדי בהמתו יעטפו. | `וּבְהַעֲטִיף הַצֹּאן לֹא יָשִׂים; וְהָיָה הָעֲטֻפִים לְלָבָן` (בראשית ל:מב) | cognate | *bhmt* = `בְּהֵמָה` (`../renderings.md` §13.2). |
| 3 | gm š⸢š⸣[xx . rġ]⸢b⸣n ykn b ḥwt | גם …[…] – [רעב] יִכּוֹן במדינה. | `מְזֵי רָעָב וּלְחֻמֵי רֶשֶׁף וְקֶטֶב מְרִירִי; וְשֶׁן בְּהֵמֹת אֲשַׁלַּח בָּם` (דברים לב:כד) | cognate | רעב, רשף ובהמות: אותן שלוש מלות פורענות של הלוח (3, 40, 2) בפסוק אחד. |
| 9 | ⸢w⸣ in šq . ⸢š⸣[ma]⸢l b⸣h . mlkn ⸢y⸣ | ואין שוק שמאל בו – המלך … | `וְאֵת שׁוֹק הַיָּמִין תִּתְּנוּ תְרוּמָה לַכֹּהֵן` (ויקרא ז:לב) | cognate | השוק, ימין ושמאל: אותו גוף של בהמה, פעם כמנת הכוהן ופעם כאות. |
| 11 | ⸢w⸣ qrn ši⸢r⸣ [b] ⸢p⸣ith . š⸢m⸣[al mlkn xxxx]? ⸢ḥwt ib⸣h | וקרן שְׁאֵר [ב]פאתו השמאלית […]? מדינת אויבו | `לֹא תַקִּפוּ פְּאַת רֹאשְׁכֶם` (ויקרא יט:כז) | cognate | *pit* הוא `פְּאַת הָרֹאשׁ`, הרקה. |
| 13 | mlkn . l ypq ⸢š⸣[p]ḥ | המלך לא יפיק משפחה. | `וַיָּפֶק רָצוֹן מֵיְהוָה` (משלי יח:כב) | equivalent | `הֵפִיק` "השיג". |
| 14 | ⸢w⸣ in uškm b⸢h⸣ . ḏ⸢r⸣[ʿ ḥwt hyt]? ⸢yḥsl⸣ | ואין אשכים בו – זרע [המדינה ההיא]? ייחסל. | `אוֹ מְרוֹחַ אָשֶׁךְ` (ויקרא כא:כ) | cognate | אותה מלה, ברשימת המומים הפוסלים כוהן |
| 14 | ⸢w⸣ in uškm b⸢h⸣ . ḏ⸢r⸣[ʿ ḥwt hyt]? ⸢yḥsl⸣ | ואין אשכים בו – זרע [המדינה ההיא]? ייחסל. | `כִּי יַחְסְלֶנּוּ הָאַרְבֶּה` (דברים כח:לח) | cognate | *ḥsl* הוא הפועל של הארבה המכלה את הזרע. |
| 15 | ⸢w⸣ in . krʿ y⸢d⸣h ⸢š⸣[mal mlkn]? ⸢y⸣ḫlq . bhmt [ib]⸢h⸣ | ואין כֶּרַע יד [שמאלו – המלך]? יספה את בהמת [אויבו]. | `וְקִרְבּוֹ וּכְרָעָיו יִרְחַץ בַּמָּיִם` (ויקרא א:ט) | cognate | `כְּרָעַיִם`, הרגליים של בהמת הקרבן. |
| 26 | ⸢w⸣ i⸢n⸣ . šq ymn . b⸢h⸣ | ואין שוק ימין בו | `שׁוֹק הַיָּמִין` (ויקרא ז:לב; ראו 9) | cognate |  |
| 28 | w in . krʿ . ydh ⸢y⸣[mn mlkn] | ואין כֶּרַע יד [ימינו – המלך] | `אֶת יַד שְׂמֹאלוֹ … יֶרֶךְ יְמִינוֹ` (שופטים ג:כא) | equivalent | אותו צירוף עברי של יד וצד. |
| 34 | ⸢y⸣my . bʿlhn bh⸢m⸣[t ib tḫlq] | ימי בעלו; בהמת [אויב תיספה]. | `וּשְׁנוֹת רְשָׁעִים תִּקְצֹרְנָה` (משלי י:כז) | cognate | אותו פועל לקיצור החיים. |
| 36 | [hyt w y]ḥslnn | [ההיא, ו]יחסלנה. | `כִּי יַחְסְלֶנּוּ הָאַרְבֶּה` (דברים כח:לח; ראו 14) | cognate |  |
| 40 | y . ykly ⸢rš⸣p | הוֹ, יְכַלֶּה רֶשֶׁף! | `וּלְחֻמֵי רֶשֶׁף` (דברים לב:כד) | cognate | רשף, אל המגפה, שהמקרא הפך לשם המגפה עצמה (`../renderings.md` §1.1). |
| 50 | [ibn y]⸢r⸣ps ḥwt | [האויב] ירפוס את המדינה. | `וַתִּדְלַח מַיִם בְּרַגְלֶיךָ וַתִּרְפֹּס נַהֲרוֹתָם` (יחזקאל לב:ב) | cognate | `רָפַס` "רמס, דלח". |
| 52 | ⸢w i⸣[n .] ⸢p⸣ʿnt . bh . ḫrdn . yhpk . l mlk | ואין רגליים בו – המשמר ייהפך למלך. | `נַחֲלָתֵנוּ נֶהֶפְכָה לְזָרִים` (איכה ה:ב) | equivalent | `נֶהְפַּךְ לְ־` "עבר אל (צד אחר)". |
| 54 | b ⸢ḥ⸣[x]⸢z⸣ ḥrh . b pith . mlkn . yšlm l ibh | ב…[…]… קרביו בפאתו – המלך ישלים לאויבו. | `וְאִם-לֹא תַשְׁלִים עִמָּךְ` (דברים כ:יב) | equivalent | `הִשְׁלִים` "עשה שלום". |
| 55 | w ⸢i⸣[n .] ⸢k⸣bm . bh . ḏrʿ . ḥwt . hyt . yḥsl | ואין קבות בו – זרע המדינה ההיא ייחסל. | `וְנָתַן לַכֹּהֵן הַזְּרֹעַ וְהַלְּחָיַיִם וְהַקֵּבָה` (דברים יח:ג) | equivalent | הקבה כמנת הכוהן מן הזבח; אותו פרק בדברים אוסר כמה שורות אחר כך את הניחוש (יח:י). |
| 57 | ⸢w ʿ⸣n⸢h⸣ [b l]ṣbh . mlkn yʿzz ʿl ḫpṯh | ועינו [ב]מצחו – המלך יעוז על *פליטיו*. | `אַל-יָעֹז אֱנוֹשׁ` (תהלים ט:כ) | cognate | אותו פועל, `עָזַז` "גבר" |
| 57 | ⸢w ʿ⸣n⸢h⸣ [b l]ṣbh . mlkn yʿzz ʿl ḫpṯh | ועינו [ב]מצחו – המלך יעוז על *פליטיו*. | `חָפְשִׁי` (שמות כא:ב) | divergence | *ḫpṯ* הוא בן דודו של , אבל באוגרית אין זה "בן חורין" אלא מעמד נמוך של נמלטים ושכירים – מלה משותפת, עולם חברתי אחר. |
| 58 | w ḥr . ⸢w šr⸣ . bh . mlkn ybʿr ibh | וקרביים וְשֹׁר בו – המלך *ייטוש* את אויבו. | `בְּיוֹם הוּלֶּדֶת אוֹתָךְ לֹא כָרַּת שָׁרֵּךְ` (יחזקאל טז:ד) | cognate | אותה מלה, וגם שם על ולד ביום היוולדו. |

### Parallels index (KTU 1.127)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | dbḥ kl yrḫ | זבח כל יֶרַח | `וּבְרָאשֵׁי חָדְשֵׁיכֶם תַּקְרִיבוּ עֹלָה לַיהוָה` (במדבר כח:יא) | equivalent | הקרבן החודשי. |
| 2 | ndr | נדר | `וַיִּדַּר יַעֲקֹב נֶדֶר` (בראשית כח:כ) | cognate | הנדר, הבטחה לאל בתנאי (`../renderings.md` §12.2). |
| 8 | kl ykly | כל – יִכְלֶה. | שמואל א ז:ט | equivalent | `כָּלִיל` (`עוֹלָה כָּלִיל`, שמואל א ז:ט) – הקרבן שכולו נשרף. |
| 16 | š ⸢š⸣[rp] | שֶׂה – [שְׂרֵפָה] | — | equivalent | *šrp* = `שְׂרֵפָה`, הקרבן הנשרף כולו – `עֹלָה` של המקרא (`../renderings.md` §12.9). |
| 17 | w ⸢š⸣[lmm] | ו[שְׁלָמִים] | `וְאֵת שׁוֹק הַיָּמִין תִּתְּנוּ תְרוּמָה לַכֹּהֵן מִזִּבְחֵי שַׁלְמֵיכֶם` (ויקרא ז:לב) | cognate | `שְׁלָמִים`; הצמד "שרפה ושלמים" הוא הצמד המקראי "עולה ושלמים". |
| 30 | hm qrt tuḫd . hm mt yʿl bnš | אם קריה תיאחז, אם מָוֶת יעלה (על) אֱנוֹשׁ – | `כִּי עָלָה מָוֶת בְּחַלּוֹנֵינוּ בָּא בְּאַרְמְנוֹתֵינוּ` (ירמיהו ט:כ) | cognate | אותו צירוף, "המוות עלה", והמוות כפולש אל העיר |
| 30 | hm qrt tuḫd . hm mt yʿl bnš | אם קריה תיאחז, אם מָוֶת יעלה (על) אֱנוֹשׁ – | `וְהַשָּׂעִיר אֲשֶׁר עָלָה עָלָיו הַגּוֹרָל לַעֲזָאזֵל` (ויקרא טז:י) | divergence | ראו 31. |
| 31 | bt bn bnš yqḥ ʿz | בית בן אֱנוֹשׁ ייקח עֵז, | `וְהַשָּׂעִיר אֲשֶׁר עָלָה עָלָיו הַגּוֹרָל לַעֲזָאזֵל יָעֳמַד חַי לִפְנֵי יְהוָה לְכַפֵּר עָלָיו לְשַׁלַּח אֹתוֹ לַעֲזָאזֵל הַמִּדְבָּרָה` (ויקרא טז:י) | divergence | העז שנושא את הפורענות אל מחוץ למקום: גם כאן, בשעת מצור או מגפה, כל בית לוקח עז; אבל אין כאן כפרה, ולא שילוח – רק לקיחה ו"חזיון מרחוק". |
| 32 | w yḥdy mrḥqm | ויחזה מרחוק. | `וַיַּרְא אֶת הַמָּקוֹם מֵרָחֹק` (בראשית כב:ד) | equivalent | הראייה מרחוק לפני המעשה בהר. |

### Parallels index (KTU 1.163)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2 | [hm . yrḫ xxx] . ⸢b⸣ ḥdṯ yrḫ . bnšm | [אם הַיָּרֵחַ …] בַּחֹדֶשׁ הַיָּרֵחַ – בני אֱנוֹשׁ | `מוֹדִעִים לֶחֳדָשִׁים מֵאֲשֶׁר יָבֹאוּ עָלָיִךְ` (ישעיהו מז:יג) | cognate | "המודיעים לחודשים": חוזי הכוכבים של בבל, שהנביא לועג להם – בדיוק המלאכה של הלוח הזה. |
| 4 | [hm . b ṯ]⸢lṯ⸣ . y⸢m⸣ . yh . yrḫ . kslm . mlkm . tbṣrn | [אם ב]שלישי יום יכהה הַיָּרֵחַ – כסלי מלכים *ייצפו*. | `שֶׁמֶשׁ וְיָרֵחַ קָדָרוּ וְכוֹכָבִים אָסְפוּ נָגְהָם` (יואל ב:י) | equivalent | הירח המחשיך כאות. |
| 6 | [ġrp]lt . mẓrn ylk | [ערפל] – הגשם ילך. | `עֲרָפֶל` (דברים ד:יא) | cognate | *ġrplt* הוא צורה נקבית של *ġrpl*, אותה מלה. |
| 7 | [hm .] ⸢k⸣bkb . yql . b ṯlṯm . ym . mlkn . ⸢l⸣ . ⸢y⸣[i]⸢ḫd/ibh⸣ | [אם] כוכב ייפול ביום השלושים – המלך לא יאחז? | `הַחֹזִים בַּכּוֹכָבִים` (ישעיהו מז:יג) | cognate | הצופים בכוכבים. |
| 10 | ⸢h⸣m . ⸢b⸣ ḥ⸢dṯ⸣ . ⸢yrḫ⸣ . ⸢w⸣ [q]⸢dr⸣ . ⸢ir⸣šn . ykn | אם בַּחֹדֶשׁ הַיָּרֵחַ וקדרות – *תביעה* תִּכּוֹן. | `שֶׁמֶשׁ וְיָרֵחַ קָדָרוּ` (יואל ב:י) | cognate | אותו שורש לחשכת הירח. |
| 12 | hm . yrḫ . b ⸢ʿl⸣[yh] . w pḥm | אם הַיָּרֵחַ בעלותו – ופחם, | `פֶּחָם לְגֶחָלִים וְעֵצִים לְאֵשׁ` (משלי כו:כא) | cognate | `פֶּחָם` העברי |
| 12 | hm . yrḫ . b ⸢ʿl⸣[yh] . w pḥm | אם הַיָּרֵחַ בעלותו – ופחם, | `וְהַיָּרֵחַ לְדָם` (יואל ג:ד) | equivalent | הירח האדום כאות. |
| 14 | [hm .] ⸢y⸣rḫ . b ʿlyh . ⸢yr⸣q | [אם] הַיָּרֵחַ בעלותו ירקרק – | `וְהָיָה הַנֶּגַע יְרַקְרַק אוֹ אֲדַמְדָּם` (ויקרא יג:מט) | cognate | אותו צבע, ואותה מלאכה: הכוהן בודק את צבע הנגע כמו שהסופר בודק את צבע הירח – "ירקרק או אדמדם" (12, 14). |

### Parallels index (KTU 1.140)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | k ⸢t⸣[ld aṯt] | כי [תלד אישה] | `אִשָּׁה כִּי תַזְרִיעַ וְיָלְדָה זָכָר` (ויקרא יב:ב) | equivalent | אותה תבנית קזואיסטית (`כִּי` + "תלד"), ובשני המקומות הלידה היא עניין של דין: בויקרא דין הטומאה, כאן דין העתיד. |

### Parallels index (KTU 1.78)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | bṯṯ . ym . ḥdṯ | *בּוֹשֵׁשׁ* יום חֹדֶשׁ | `כִּי בֹשֵׁשׁ מֹשֶׁה לָרֶדֶת מִן הָהָר` (שמות לב:א) | cognate | אותה צורה (פועלל של `בוש`), שם "התמהמה" |
| 1 | bṯṯ . ym . ḥdṯ | *בּוֹשֵׁשׁ* יום חֹדֶשׁ | `הִנֵּה חֹדֶשׁ מָחָר` (שמואל א כ:ה) | cognate | `חֹדֶשׁ` הוא יום המולד. |
| 2 | ḫyr . ʿrbt | חִיָּר; נכנסה | — | cognate | *ḫyr* הוא החודש הבבלי *Ayyaru* – `אִיָּר` של לוח השנה העברי (המאוחר, שלקח את שמות החודשים מבבל; לא במקרא העברי). |
| 4 | ršp | רֶשֶׁף. | `לְפָנָיו יֵלֶךְ דָּבֶר וְיֵצֵא רֶשֶׁף לְרַגְלָיו` (חבקוק ג:ה) | cognate | רשף בפמליית האל, כמו השוער של השמש כאן. |
| 5 | kbdm . tbqrn | כְּבֵדִים בִּיקְּרוּ: | `קִלְקַל בַּחִצִּים שָׁאַל בַּתְּרָפִים רָאָה בַּכָּבֵד` (יחזקאל כא:כו) | cognate | מלך בבל "רואה בכבד", בדיוק המעשה של שורה זו |
| 5 | kbdm . tbqrn | כְּבֵדִים בִּיקְּרוּ: | `לֹא-יְבַקֵּר הַכֹּהֵן לַשֵּׂעָר הַצָּהֹב` (ויקרא יג:לו) | cognate | `בִּקֵּר` "בדק" במבט מקצועי. |
| 6 | skn | סכנה. | `בּוֹקֵעַ עֵצִים יִסָּכֶן בָּם` (קהלת י:ט) | cognate | השורש של `סַכָּנָה`. |

### Parallels index (KTU 1.85)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | spr . nʿm . śśwm | ספר נועם הסוסים. | — | cognate | `סוּס` – המלה העברית והאוגריתית אחת (*śśw*, בשי"ן שמאלית; סמ"ך בעברית). |
| 2 | k . ygʿr . śśw . št . ʿqrbn | כי *יגער* סוס: *שֵׁת* *עַקְרַבָּן* | `וְכִי יִגַּח שׁוֹר אֶת אִישׁ` (שמות כא:כח) | equivalent | אותה תבנית קזואיסטית: `כִּי` + פועל + בעל החיים בלי ה"א הידיעה, ואחריה הדין; כאן "הדין" הוא מרשם. |
| 3 | ydk . w . ymsś . hm . b . mskt . dlḥt | יוּדַךְ ויימס, אם בְּמֶסֶךְ דלוח, | `אוֹ דָכוּ בַּמְּדֹכָה` (במדבר יא:ח) | cognate | *dk* הוא `דָּךְ` של המן |
| 3 | ydk . w . ymsś . hm . b . mskt . dlḥt | יוּדַךְ ויימס, אם בְּמֶסֶךְ דלוח, | `מָסְכָה יֵינָהּ` (משלי ט:ב) | cognate | *msk* "מזג, ערבב" |
| 3 | ydk . w . ymsś . hm . b . mskt . dlḥt | יוּדַךְ ויימס, אם בְּמֶסֶךְ דלוח, | `וַתִּדְלַח מַיִם בְּרַגְלֶיךָ` (יחזקאל לב:ב) | cognate | *dlḥ* "עכר, דלח". |
| 4 | hm . b . mndġ . w . yṣq . b . aph | אם ב*מַנְדַּג*?, וְיוּצַק באפו. | `אֲשֶׁר יוּצַק עַל רֹאשׁוֹ שֶׁמֶן הַמִּשְׁחָה` (ויקרא כא:י) | cognate | אותו פועל, באותו בניין סביל (`יוּצַק`): שם השמן על ראש הכוהן, כאן התרופה לאפו של הסוס. |
| 9 | ⸢w⸣ . k . l . yḫru . w . l . yṯtn . śśw | וכי לא יחרא ולא ישתין סוס: | `לֶאֱכֹל אֶת חֹרָיהָם (צוֹאָתָם)` (מלכים ב יח:כז) | cognate | המלה העברית נכתבה בכתיב ונקראה בקרי בלשון נקייה |
| 9 | ⸢w⸣ . k . l . yḫru . w . l . yṯtn . śśw | וכי לא יחרא ולא ישתין סוס: | `מַשְׁתִּין בְּקִיר` (שמואל א כה:כב) | cognate |  |
| 18 | w . k . yraš . śśw . št . bln . qṭ | וכי *ינענע־ראש* סוס: *שֵׁת* בליל פשתה | `אִם יִגְעֶה-שּׁוֹר עַל-בְּלִילוֹ` (איוב ו:ה); `בְּלִיל חָמִיץ יֹאכֵלוּ` (ישעיהו ל:כד) | cognate | *bln* הוא `בְּלִיל`, מספוא הבהמות המעורב. |
| 20 | ⸢w⸣ . ⸢k⸣ [. xxxxx] ⸢ʿ⸣bd . śśw . ⸢gd⸣ . ḫlb | וכי […] *עָבַד*? סוס: גַּד חַלַבּ? | `וְהוּא כְּזֶרַע גַּד לָבָן` (שמות טז:לא) | cognate | *gd* "כוסברה" = `גַּד` (; `../renderings.md` §5.4). |
| 25 | tmṯl . g⸢d⸣ [. w . t]⸢mṯ⸣l . ṯmrg . ⸢x⸣[xxx] | מידה שווה גַּד [ו]מידה שווה *תַּמְרַג* …[…] | `בַּד בְּבַד יִהְיֶה` (שמות ל:לד) | equivalent | גם מרשם הקטורת קובע "חלק כחלק" של כל סם. |
| 31 | dblt . yṯnt . ṣmqm . y⸢ṯ⸣[nm] | דבלה יְשָׁנָה, צימוקים יְשָׁנִים | `וּמֵאָה צִמֻּקִים וּמָאתַיִם דְּבֵלִים` (שמואל א כה:יח) | cognate | אותן שתי מלים, ובאותו פסוק גם `חֲמֹרִים` – מזונות היובש של הדרך. |
| 32 | w . qmḥ . bql . yṣq . aḥd[h . b . aph] | וקמח לֶתֶת – יוּצַק יחדו [באפו.] | שמואל א כה:יח | cognate | `קֶמַח` (`../renderings.md` §13.2; שמואל א כה:יח מונה `קָלִי` ולא קמח – שם ההערה). |

### Parallels index (KTU 1.71)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 1.72)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
