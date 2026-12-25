# Project: Ugaritic rituals (KTU 1.40, 1.119, 1.39)

Round 5, run 3. Coordinator: the run's session; translators as sub-agents, one at a time, each with
`../translator-brief--ugaritic.md`.

## Scope

**KTU 1.40** (43 lines), the ritual of atonement / purification for the men and women of Ugarit – a refrain repeated
for each group (the sons of Ugarit, the women, the king, the queen …): "whether you sinned … by your anger, your
impatience, … this is the offering we offer … may it be borne to the father of the sons of El …", with a donkey (*ʿr*)
and a sheep (*š*) – the Ugaritic text closest to **Lev 16** (the bearing away, Lev 16:22) and Lev 4–5. Then, if the
time allows (the plan's "short selection of 1.39–1.148"): **KTU 1.119** (36, a sacrifice calendar ending with a prayer to
Baal for a city besieged: ↔ Ps 20, 2 Kgs 3:27) and **KTU 1.39** (22, a sacrifice list: the shape of a Ugaritic offering
day; ↔ Num 28–29, Lev 1–7).

## Base text and versions

CUC v0.2.8 (KTU³) with its machine parses; DULAT. EUPT edits only the poetic texts. Rank 3 (not in the folder; never
quoted verbatim): Pardee, *Les textes rituels* (1999) and *Ritual and Cult at Ugarit* (2002); del Olmo Lete, *Canaanite
Religion* (1999/2014); Miller (1971) for 1.40.

## Line numbering

KTU's (= CUC's), one-column tablets: `### <line>`.

## Files

As the other projects.

## Decisions (coordinator, before the first line)

- 1.40's refrain is fixed at its best-preserved copy (lines 24–34) and copied into every other copy (the restored ones
  too), with the second-person masculine / feminine as the tablet has it. The ritual words: *dbḥ* `זבח`, *šlmm* `שלמים`
  [cognate] (Lev 3), *ḫṭu* the root חטא [cognate] (Lev 4–5), *nšʾ* `נשא` (Lev 16:22 `וְנָשָׂא הַשָּׂעִיר עָלָיו`), *npy*
  by its sense (DULAT "purification / expiation"; never `כִּפֵּר`: the root כפר is not on the tablet – Lev 16's word is the
  finding), *ʿr* `עַיִר` (§10), *š* `שֶׂה` [cognate].

## Progress log (coordinator)

- 2026-10-31: keys 1.40, 1.119, 1.39 in the tool.

## KTU 1.40

### Scope
1–43 (43 lines; translator 3, Round 5 run 3). The purification ritual: one formula in four copies – I (1–17) men, -*km*, "here is the ram"; II (18–25) women, -*kn*, ram; III (26–34) men and the king, "the donkey of rectitude"; IV (35–43) women, after "and return to the recitation", donkey. Lines 1–17 are mostly KTU³'s restoration from the other copies. The project's first tablet: its header and intro carry the signs.

### Sources consulted
CUC v0.2.8 (KTU³) via `data`, `pars`, `lex`, `dulat`; the corpus files; the Hebrew Bible through `check_bible_quotes.py --show`. Rank 3 (Miller 1971, Pardee 1999/2002, del Olmo Lete) not in the folder.

### Decisions
- **The refrain** (fixed at 24–34, copied into every copy, restored ones too; m. / f. as the tablet): `או (אם) תחטאו` (I–II) / `או (אם) השתנה יָפְיְכֶם` (III–IV); `או לפי הקַּטִּי, … הַדַּדְמִי, … החֻרִּי, … החִתִּי, … האַלַתִּי, … הגִּבְרִי, … חובטיכם, … מדלדליכם, … קַרְזְבִּל`; `או באפכם, או בקוצר נפשכם, או ב*קלקלה* (אשר) *תקלקלו*`; `או (אם) תחטאו לזבחים ולהגשה – זִבְחֵנוּ נזבח; זו ההגשה (אשר) נגיש, זו השחיטה (אשר) נִשְׁחֲטָה: יִנָּשֵׂא אל אבי בני אֵל, יִנָּשֵׂא אל דור בני אֵל, אל קהל בני אֵל, אל תַּכְמָן וְשׁוּנַם: הנה השֶּׂה / העַיִר!`
- Coordinator's words kept: *dbḥ* `זבח`, *ḫṭʾ* `חטא`, *nšʾ* Gt `יִנָּשֵׂא`, *npy* `טָהֳרָה` (by sense; never `כִּפֶּר`), *ʿr* `עַיִר`, *š* `שֶׂה`.
- **New collision settled:** *šqrb* (Š of *qrb*) is the cognate of `הקריב`, so it takes it (`והקרב`); *ṯʿ* / *ṯʿy* "offering / offer" take `הגשה` / `הגיש` (Amos 5:25 `הִגַּשְׁתֶּם`). 1.161:27–30 (merged as `והקרב`) changed to `והגש` in the same session.
- *u* `או` throughout ("whether … or"), with `(אם)` before a verb; *l p* `לפי` [cognate] (Gen 47:12) – "according to (the mouth of)", keeping the ambiguity (by the manner / the accusation of).
- Ethnic adjectives: `הקַּטִּי`, `הַדַּדְמִי`, `החֻרִּי` (Ugaritic form; `הַחֹרִי` Gen 14:6 in the note), `החִתִּי` (the biblical form), `האַלַתִּי` (*alṯy* Alashia; `אֱלִישָׁה` in the note), **`הגִּבְרִי`** for *ġbr* – transcribed with ג, not ע, because `העברי` would be a false echo ("the Hebrew"); *ġ* ≠ *ʿ*.
- *ḫbtkm* `*חובטיכם*` (DULAT "oppressor"), *mdllkm* `*מדלדליכם*` (D/Š ptc. of *dll*), *qrzbl* `קַרְזְבִּל`.
- *b apkm* `באפכם`, *b qṣrt npškm* `בקוצר נפשכם` [cognate] (Num 21:4; 1.16 VI:34 `קצר־הנפש`), *qṭt tqṭṭ* `*קלקלה* … *תקלקלו*` (L-stem reduplication kept; DULAT "transgression").
- *šn ypkm* `השתנה יָפְיְכֶם` (*šnw* "be disfigured"; `שָׁנָה` stays *ṯny*'s; *yp* `יֹפִי` [cognate]).
- *mšr* `מֵישָׁרִים` [cognate] (the law corpus's *mīšarum*); *mpḫrt* `קהל` (new; `אֲסֵפָה` is *pḫr*'s), *dr* `דור` (§4.2), *nkt* `שחיטה` (new), *mspr* `מִסְפָּר` (`ושוב אל המִסְפָּר` copies 1.4 V:42), *gr* `גֵּר` [cognate], *yman* `יָוָן` (biblical form), *aṯt* `האִשָּׁה`.
- 34 ⟨l mpḫrt bn il⟩ (scribal omission) rendered ⟨…⟩; 39 *l šn* read as a slip for *u šn* (`*או*`).

### Open decisions for the user
- *npy* `טָהֳרָה` (or `נִקּוּי`, closer to "sieve").
- *ġbr* `הגִּבְרִי` (g-transcription against §2's ע, to avoid `העברי`).
- *qṭt* `*קלקלה*` (or a plainer "transgression" word).
- *ṯʿ* `הגשה` (new, replacing the merged `הקרב`).

### Progress log
- Drafted 1–43; `verify 1.40` clean; quotes: three remembered wordings corrected (Gen 47:12 `הַטָּף`, Ps 29:1, Lev 4:22/27).
- Pass (a) fidelity: 9 `(של)` added for the parallel with 26.
- Pass (b) consistency: the four copies against 24–34 (verify: 0 repeated-line differences); m./f. per tablet.
- Pass (c) Hebrew: read the generated translation; no change.
- `verify 1.40 --strict`: 0; `check_bible_quotes.py`: 0.
- Independent fidelity review (Round 5 run 3), 2026-10-31: every line checked against CUC / KTU³ (the parses, DULAT; no EUPT for this text). **12 `>` lines changed**, all brackets, with notes: one sign or an ending restored → no bracket (19, 22, 25, 26, 37, 39, 40, 42); a word read in CUC had been bracketed (4 *ġbr*, 20 *p*, 43 *ṯkmn*); 10 and 36 *[np]y* bracketed whole. **The refrain** (6–8, 16–17, 24–25, 32–34, 40–43) is identical Hebrew in every copy; masculine (copies I, III: *-km*, `תחטאו`, `תקלקלו`) and feminine (copies II, IV: *-kn*, `תחטאנה`, `תקלקלנה`) follow the tablet; the restorations of copy I (6–17) each name the copy they are restored from. No meaning, negation, *l* or person errors found; every restoration from a parallel says so in its פירוק. Rebuilt; `verify 1.20 1.21 1.22 1.161 1.40 1.119 1.39 --strict` 0 problems, 0 repeated-line differences; quotes 0.

### The text on its own terms
- Sin as a catalogue of possibilities: the ritual does not know what was done, so it names every way – foreign influence, oppressors, anger, impatience, a petty misdeed, a fault in the cult itself – and covers them all (11–15, 28–32).
- The city's whole population is named: men, women, the resident alien "of the walls", the Ionians, the king (18, 26–28, 35–36): purity is collective.
- The bodily state counts like sin: "if your beauty is disfigured" stands in the place of "if you sin" (28, 39).
- The offering is "lifted" to El and his assembly (24–25): the gods receive it, nothing is sent away.
- The donkey of "rectitude" (26): an animal that restores *mšr*, the right order.

### Key parallels
- [divergence] Lev 16:22 `וְנָשָׂא הַשָּׂעִיר עָלָיו אֶת כָּל עֲוֹנֹתָם` – the same verb *nšʾ*, the opposite direction (to the gods, not away from them); a donkey, not a goat.
- [cognate] Lev 4:3 `וְהִקְרִיב עַל חַטָּאתוֹ אֲשֶׁר חָטָא` – *šqrb* + *ḫṭʾ*; [divergence] Lev 4 by status (priest, congregation, ruler, individual) ↔ the groups here.
- [equivalent] Num 15:26, Lev 16:29 – the `גֵּר` included in the atonement (18, 35–36).
- [cognate] Num 21:4 `וַתִּקְצַר נֶפֶשׁ הָעָם` – *qṣrt npš*.
- [cognate] Gen 10:2 `וְיָוָן`; Gen 15:20 `הַחִתִּי` – the peoples around Ugarit.
- The finding of absence: `כִּפֶּר` (Lev 16) is not on the tablet; its word is *npy*.

### Lines shared with other tablets
35 = 1.4 V:42 (`ושוב אל המִסְפָּר`); 25 *dr* ↔ §4.2 `דּוֹר אֵל`; the four internal copies.

### Proposals for the shared renderings
- *ṯʿ* `הגשה`, *ṯʿy* `הגיש` (revising §12.8's `הקרב`); *šqrb* `הקריב` [cognate].
- *npy* `טָהֳרָה`; *mpḫrt* `קהל`; *nkt* `שחיטה`; *mšr* `מֵישָׁרִים`; *l p* `לפי`; *qṣrt npš* `קוצר נפש`; *yp* `יֹפִי` (collides with 1.5–1.6 *ysmt* `יופי`: the cognate should keep it – for the next Baal-cycle session); *šnw* `השתנה`; *ġbr* `גִּבְרִי`; *gr* `גֵּר`.

### Lessons for the guidelines
- Transcribing *ġ* as ע can manufacture a biblical word (*ġbr* → `העברי`): check a transcribed name against Hebrew words before fixing it.

## KTU 1.119

### Scope
1–36 (36 lines; translator 3). A month's sacrifice calendar (1–25: the 7th, 17th, 18th days of Ibaʿlat; the king's ablution and "profane" state at sunset; offerings to Baal of Ugarit, El, the Baals, Ġlm, the two Ġlmt, Išḫara, the deified dead kings) and the prayer for a besieged city (26–36).

### Sources consulted
As 1.40.

### Decisions
- Offering words (shared with 1.39): *gdlt* `גְּדֵלָה` (literal "the big one"; the גדל gate licensed by *gdlt*), *dqt* `דַּקָּה`, *alp* `בקר`, *š* `שֶׂה`, *imr* `כבש`, *ynt qrt* `יונת קריה`, *ʿṣr* `צפור`, *npš* `נפש` (an offal portion; licensed), *ur* `אוּר`, *šnpt* `הנפה` (Š → hifʿil; `תְּנוּפָה` [cognate] in the note), *kbd* `כָּבֵד`, *ššrt* `שַׁרְשֶׁרֶת` [cognate].
- *ʿrb špš w ḥl mlk* `בא שַׁפְּשׁ – וחוֹל המלך` (*ḥl* `חֹל` [cognate], Lev 10:10); *yrtḥṣ mlk brr* `יתרחץ המלך, בָּר` (*brr* `בַּר`, Ps 24:4); *mḥllm* `*מחללים*`.
- *rišyt* `ראשית` [cognate] (25) – the cognate keeps it: 1.22 I:24 *prʿ* changed from `*ראשית*` to `*תנובה*`. *mtk* `*הַתָּכָה*` (`נֶסֶךְ` is *nsk*'s).
- **The prayer:** *k gr ʿz ṯġrkm* `כי יתגרה עַז (ב)שעריכם` (*gry* `הִתְגָּרָה` [cognate], Deut 2:5; not `גֵּר`); *qrd* `לוחם`; `את עיניכם אל בעל תשאו`; *al* (II) `אָנָּא` (positive; *al* (I) "not" would invert the prayer); *ydy* `השליך`; *ibr* `אַבִּיר`; *šqdš* `הקדיש` (licensed); *mḏr* `נדר` [cognate] – **the `נדר` gate's licence widened to *mḏr* / *nḏr* (tool fix)**; *mlʾ* D `נְמַלֵּא`; **31 *ḏkr* `זָכָר`, not "firstborn"**: KTU³ reads ⸢d⸣kr – the old *bkr* reading built the 2 Kgs 3:27 parallel; `בְּכוֹר` not used; *ḥtp* `*חֶתֶף*`; *ʿšrt … nʿšr* `*מעשר* … *נעשר*` (the tithe reading, Gen 28:22; DULAT's "banquet" in the note); *ntbt* `נתיב`; *ntlk* `נתהלך`; *ṣlt* `תפילה`.
- 12 *mdgl* (metathesis of *mgdl*) `מגדל` – **the `גדל` gate's licence widened to *mdgl* (tool fix: the prefix class reads `למגדל` as ל־מ־גדל)**.

### Open decisions for the user
- 32 *ʿšrt / nʿšr*: tithe (chosen) or banquet.
- 8 *bt ṯʿy*: "the house of the officiant" (chosen) or "the daughter of …".
- 22 *tdn*: `*תדון*` (CUC) – sense unclear.

### Progress log
- Drafted 1–36; `verify` blocked 12 (`למגדל`) → licence fix; 30 `נדר` → licence fix; then clean. Passes (a)–(c): no further change. `verify 1.119 --strict` 0; quotes 0.
- Independent fidelity review (Round 5 run 3), 2026-10-31: every line checked against CUC / KTU³ (the parses, DULAT; no EUPT for this text). **8 `>` lines changed**, all brackets, with notes: one sign or an ending restored → no bracket (11, 19, 31, 32, 34); a word read in CUC had been bracketed (9, 15 *bʿl*; 33 *bt*). No meaning, negation, *l* or person errors found; every restoration from a parallel says so in its פירוק. Rebuilt; `verify 1.20 1.21 1.22 1.161 1.40 1.119 1.39 --strict` 0 problems, 0 repeated-line differences; quotes 0.

### The text on its own terms
- Holiness has hours: at sunset the king becomes "profane" again (4, 23–24), after washing himself "pure" (5) – the king moves in and out of sacred status by the calendar.
- The dead kings (*ṯʿ*, *mlkm*) are on the calendar beside the gods (11, 25).
- War theology in a liturgy: when the enemy is at the gate, lift the eyes to Baal, promise a bull, a vow, a male, a tithe, a pilgrimage – and Baal "will hear your prayer" (26–36): the ritual text guarantees the answer.

### Key parallels
- [cognate] Ps 121:1 `אֶשָּׂא עֵינַי אֶל-הֶהָרִים מֵאַיִן יָבֹא עֶזְרִי` – lifting the eyes to the god for help.
- [cognate] Judg 11:30 – a vow in war; Gen 28:22 `עַשֵּׂר אֲעַשְּׂרֶנּוּ` – a vow with a tithe (figura etymologica).
- [divergence] 2 Kgs 3:27 – Mesha's firstborn on the wall: the situation is shared, the word is not (*ḏkr*, not *bkr*).
- [cognate] Lev 10:10 `בֵּין הַקֹּדֶשׁ וּבֵין הַחֹל` – *ḥl*.
- [cognate] Ex 29:24 `תְּנוּפָה` – *šnpt*; Lev 1:3 `זָכָר` as offering.
- [cognate] Ps 127:5 `בַּשָּׁעַר`; Deut 2:5 `תִּתְגָּרוּ`.

### Lines shared with other tablets
4 = 23–24 (`בא שַׁפְּשׁ – וחוֹל המלך`); 28 ↔ 35–36 (the request and its promised fulfilment, the same words).

### Proposals for the shared renderings
*gdlt* `גְּדֵלָה`, *dqt* `דַּקָּה`, *ḥl* `חֹל`, *brr* `בַּר`, *mḥll* `מחלל`, *šnpt* `הנפה`, *rišyt* `ראשית` (and *prʿ* `*תנובה*`), *mtk* `*הַתָּכָה*`, *gry* `התגרה`, *ʿz* (adj.) `עַז`, *al* (II) `אָנָּא`, *mḏr* `נדר`, *ḏkr* `זָכָר`, *ʿšr(t)* `מעשר` / `עשר`, *ṣlt* `תפילה`, *ššrt* `שַׁרְשֶׁרֶת`, *ynt* `יונה`; names `אִבַּעְלַת`, `אִשְׁחַרַי` / `אוּשְׁחַרַי`.

### Lessons for the guidelines
- The famous detail again: "a firstborn we will offer" (the base of the Mesha parallel) is not on the tablet (*ḏkr*).
- A gate's prefix class can read a metathesized source word's Hebrew as a gated root (`למגדל`): license the metathesized spelling.

## KTU 1.39

### Scope
1–22 (22 lines; translator 3). A sacrifice list for one ritual day: *ṯʿ* offerings, the "loins and liver", bovid and ram for El, *ilh* / *ilhm*, the gods of the cycle, "burnt offering and peace offering", at night Šapšu-pgr and the *ṯrmnm* in the king's house, "thirty times", the altar steps, the Lady of the House, "the people of the gods".

### Sources consulted
As 1.40.

### Decisions
- *šrp* `שְׂרֵפָה` ([equivalent] `עֹלָה`, never `עֹלָה` itself), *šlmm* `שְׁלָמִים` [cognate] (Lev 3), *dbḥ* `זבח`, *ṯʿ* `הגשה` (CUC's "title of dead kings" rejected here: an offering list).
- ***ilhm* `אִלָהוּם` / *ilh* `אִלָהוּ`** (transcribed, always vocalized): the plural is the form of `אֱלֹהִים` (never in a line, §5.1) – the finding is in the note.
- *mtntm* `מָתְנַיִם` [cognate], *kbd* `כָּבֵד` (CUC "total" rejected) – Lev 3:4.
- *trṯ* `תִּירוֹשׁ` (the god "Must"), *ilt mgdl* `אֵלַת המגדל`, *ilt asrm* `אֵלַת האסירים`, *špš pgr* `שַׁפְּשׁ־פֶּגֶר` (*pgr* `פֶּגֶר` [cognate], Ezek 43:9), *ṯrmnm* `תַּרְמָנִים`, *dqt* (DN) `דַּקִּית` (apart from the offering `דַּקָּה`), *ʿnt ḫbly* `עֲנָת ה*מחבלת*`, *iltm ḫnqtm* `שתי האֵלוֹת החוֹנְקוֹת`, *bʿlt bhtm* `בעלת הבית`, *inš ilm* `אנוש האֵלִים` (*inš* `אֱנוֹשׁ`, apart from *nšm* `אֲנָשִׁים`).
- *rmṣt* `*רֶמֶץ*`, *dṯt* `*דשא*` [cognate] (Gen 1:11, a word contact only), *mlun* `*מלואות*` (`מִלֻּאִים` of Lev 8 avoided), *ḫṣt* `חצי`, *pamt* `פעמים`, *yrdt mdbḥt* `*מורדות* המזבחות` (DULAT "steps"; Ex 20:22 forbids altar steps).
- The scribe's deletions ({kṯr}, {ršp}, {k}, {š}) are not translated.

### Open decisions for the user
- *ilhm* transcribed (chosen) or rendered "the gods" (`אֵלִים`, colliding with *ilm*).
- 20 *yrdt*: noun "steps" (chosen) or verb "she / you shall descend".

### Progress log
- Drafted 1–22; `verify 1.39` clean; quotes: three wordings aligned with the verses (Lev 3:4, Ps 8:5 maqaf, 1 Kgs 17:17). Passes (a)–(c): no further change. `--strict` 0.
- Independent fidelity review (Round 5 run 3), 2026-10-31: every line checked against CUC / KTU³ (the parses, DULAT; no EUPT for this text). **5 `>` lines changed**, all brackets, with notes: one sign restored → no bracket (5, 17, 18, 19, 20). No meaning, negation, *l* or person errors found; every restoration from a parallel says so in its פירוק. Rebuilt; `verify 1.20 1.21 1.22 1.161 1.40 1.119 1.39 --strict` 0 problems, 0 repeated-line differences; quotes 0.

### The text on its own terms
- The pantheon as a table of portions: every god gets an animal by size and kind – "big" (*gdlt*) or "little" (*dqt*), ram, bird – an economy of honour.
- Dead kings by night: Šapšu "of the corpse" and the *ṯrmnm* receive sacrifices in the king's house (12, 17): the royal ancestor cult inside the palace.
- Dangerous goddesses are fed too (the "stranglers", 18; Anat "the destroyer", 17).
- The same two-way division as Leviticus: the offering burnt whole and the offering shared (4).

### Key parallels
- [cognate] Lev 3:1 `זֶבַח שְׁלָמִים`; [equivalent] Lev 1:3 `עֹלָה` ↔ *šrp*.
- [equivalent] Lev 3:4 – kidneys and liver as the god's portion (2).
- [cognate] Gen 1:1 – *ilhm*, the form of `אֱלֹהִים`, as a group of gods.
- [cognate] Ezek 43:9 `וּפִגְרֵי מַלְכֵיהֶם` – *pgr* in a royal cult beside the sanctuary.
- [divergence] Ex 20:22 – altar steps forbidden / part of the rite (20).

### Lines shared with other tablets
Offering words as 1.119; 7 *dr il w pḫr bʿl* ↔ 1.40 `דור בני אֵל … קהל בני אֵל`; 6 *ṯkmn w šnm* ↔ 1.40.

### Proposals for the shared renderings
*ilh* `אִלָהוּ`, *ilhm* `אִלָהוּם` (always vocalized); *šrp* (n.) `שְׂרֵפָה`; *mtnt* `מָתְנַיִם`; *pgr* `פֶּגֶר`; *ṯrmnm* `תַּרְמָנִים`; *inš* `אֱנוֹשׁ`; *ḫnqt* `חונקת`; *ḫbly* `*מחבלת*`; *mdbḥ* `מזבח`; *yrdt* `*מורדות*`; *pʿm* `פעם`.

### Lessons for the guidelines
- An offering list keeps its source's word order ("god – victim" or "victim – god"): a fixed Hebrew pattern (`X – Y`) keeps the order visible without adding verbs.

## Round 9 run 5 (2026-12-18): the remaining well-preserved rituals (coordinator)

Twenty more tablets (plan: levant-arabia-11; 573 lines): **KTU 1.41 + 1.87** (the vintage month: the king's purification,
the full moon, the offerings – two copies that restore each other: one Hebrew where the Ugaritic is the same), **1.43**
(the gods brought into the palace), **1.46**, **1.104**, **1.105**, **1.106**, **1.109**, **1.111**, **1.112**, **1.115**,
**1.130**, **1.132**, **1.162**, **1.164**, **1.168**, **1.173**, **1.175**, **1.90**, **1.91** (offering lists, the royal
calendar, the cult of the dead kings). Base CUC v0.2.8; §12.9's ritual words bind (renderings §13.2); the 1.41 formula of
the king's purification is fixed by its translator and copied into 1.87 and every other copy.

## KTU 1.41, 1.87, 1.43, 1.46, 1.104, 1.105, 1.106, 1.109 (the rituals, part A)

Translator 3 of Round 9 run 5, 2026-12-18. Part B (1.111 …) follows after the coordinator's merge.

### Scope
- **1.41** (55; rev., low.e.): the month of Rišu-yêni (the vintage): the first cluster for El on the new-moon day, the
  king's ablution on the 13th, the offering list of 1.39 (12–19), oil, honey, wine and flour, the altar steps, the
  spring (*nbk*), days 5–7, "the day becomes free … the king becomes free" at sunset, and **the eight huts of vine
  branches on the roof** (50–52). Much restored from 1.87.
- **1.87** (61): the second copy of 1.41 (1–53 = 1.41:1–49, other line breaks), then a short rite of another month
  (*šmʿt*?, 54–57) and a list of persons with numbers (58–61).
- **1.43** (26): ʿAṯtartu-ḫr and then the *gṯrm* enter the royal palace; gifts of clothing and gold; the king, in Hurrian
  dress, goes on foot after the gods, seven times.
- **1.46** (18, broken on the right): new-moon offerings to the great gods; the 14th (ablution) and the full-moon day;
  10–17 = 1.109:1–13.
- **1.104** (29 very short lines, many damaged): "request" of the gods; days 9–10; sanctuary, chapel (*ḫmn*), garments.
- **1.105** (27): offerings in the pit (*ġb*) to Rašap-mhbn and the brazier; the month Ḫiyyaru (new moon, 14th, 18th).
- **1.106** (33): Rašap of the locust, three unknown (royal?) names; the king's house, Yariḫ and Nikkal, a singer before
  the king; in the garden: the fish stew, "return the word … the king is free", the 25th (ablution), the meal.
- **1.109** (37): the 14th and the full-moon day; three god lists (the temple of Baal of Ugarit, the *šlmm*, the window);
  the wave offering, the *gṯrm*, Baal of Ṣapan "in the tamarisk", the brazier, the Lady's table, "the next day".

### Sources consulted
CUC v0.2.8 (KTU³) through `data`, `pars`, `freq`, `lex`, `lexmap`, `dulat`; the corpus files (renderings §12.9, §13);
the three earlier ritual tablets (1.40, 1.119, 1.39) and 1.78 (project 8); the Hebrew Bible through
`check_bible_quotes.py --show`. Rank 3 (Pardee 1999/2002, del Olmo Lete) not in the folder: named only as "the usual
reading", never quoted.

### Decisions
- **The ritual formulas** (fixed at their first occurrence in 1.41, copied everywhere; listed in the 1.41 header):
  *b yrḫ X* `ביֶרַח X`; *b ym ḥdṯ* `ביום החֹדֶשׁ` (with the article: = `בְּיוֹם הַחֹדֶשׁ`, Ezek 46:1; 1.78:1's `יום חֹדֶשׁ` has
  no *b*); *b ym mlat* `ביום המְּלֵאָה`; the dates *b ṯlṯt / arbʿt / ṯmnt ʿšrt* `בשלושה־ / בארבעה־ / בשמונה־עשר` (as
  1.119); the composite numbers *ṯn l ʿšrm*, *ṯmn l ṯlṯm*, *ḫmš l ʿšrm* literally `שתיים לעשרים`, `שמונה לשלושים`,
  `בחמש לעשרים` (the Ugaritic form kept, the value in the note); bare ordinal days *b ḫmš / ṯdṯ / šbʿ / ṯlṯ / ṯmn* →
  `בחמישי / בשישי / בשביעי / בשלישי / בשמיני` (Kirta's `בשביעי`); **`יתרחץ המלך, בָּר`** and **`בא שַׁפְּשׁ – וחוֹל המלך`**
  copied from 1.119 (the formula split across lines keeps its dash: `בא שַׁפְּשׁ` / `– וחוֹל המלך`); *ṣbu špš (w ḥl X)*
  `*שקיעת* שַׁפְּשׁ – וחוֹל X` (1.19 IV:47's `*שקיעת*`); *ʿlm* (II) "the next day" `למחרת`, *ym ʿlm* `יום המחרת` (apart
  from *ʿlm* (I) `עוֹלָם`; CUC's "ʿl + m" rejected everywhere); *rgm yṯṯb* `מלה ישיב`, *ṯṯb rgm* `הָשֵׁב מלה`, *ṯb rgm*
  `שוב מלה` (the letter formula `מִלָּה הָשֵׁב` of §13.3, *rgm* n. `מִלָּה`); *kmm* `כמו כן`; *šrp w šlmm* as 1.39.
- **Month names:** *riš yn* `רֵאשׁ־הַיַּיִן` (by sense, §13.1; *Rīšu-yêni* in the note); *ḫyr* `חִיָּר` (project 8); 1.87:54
  *šmʿt* `שְׁמַעַת?` (unknown).
- **Prescriptive tense:** prefix forms in the instructions → Hebrew future (`יתרחץ`, `יֵשֵׁב`, `יזבח`, `ייפלו`); infinitives
  → infinitive absolute (`מָחֹה`, `קָרֹא`, `הָשֵׁב`, `שוב`); *w* + suffix form → `ועלה` (the Torah's instruction form).
- **1.39's Hebrew copied** into 1.41:12–19 and 1.87:13–21 (and the later god lists) string for string; differences
  only where the tablets differ (1.41:13 ⟨dqt⟩ omitted; 1.41:18 *mlu dṯt w ksm* against 1.39's *dṯt w kšm*).
- **The vintage huts (1.41:50–52):** *mṯbt* `מושבות` (the corpus's *mṯb* `מוֹשָׁב`; DULAT "hut"; `סֻכָּה` is *skt*'s, not used),
  *azmr* `זמורה` [cognate], *gg* `גג`; the Sukkot comparison (Lev 23:39–43, Neh 8:16) in the הקבלה and a footnote,
  with its limits (no one is said to sit in them; no joy, no four species).
- **New one-lemma renderings** (all checked with `lexmap` / `grep --all`): *uṯkl* `אשכול`; *šmtr* `קטיפת` (not `כריתה`:
  Num 13:23's `וַיִּכְרְתוּ`); *argmn* `מס` (§10); *dd* (II) `דּוּד` (the pot; 1 Sam 2:14), *dd ilš* `*דּוֹד*־אִלְשׁ`; *ʿdb*
  `תקן` (corpus); *ntk* `יִתַּךְ`; *urbt* (cult window) `אֲרוּבָּה`; *ksm* `כוסמת`; *mʿrb* (I) `*הכניסה*` (`מערב` avoided); *mr*
  `מור`, *rqḥ* `רֹקַח`, *nbt* `נֹפֶת`; *mtnt* sg. `מותן`; *ḥtm* `*חיטים*`; *kd* `כד`; *prs* `*פְּרָס*`; *mʿlt* `מעלות`; *mdbḥ*
  `מזבח`; *nbk* `נֵבֶךְ` (cognate of *mbk* `נִבְכֵי`); *ridn* (DN) `רִאדַן`; *ilib* `אֵל־אָב` (no suffix: §12.2's suffixed
  forms otherwise); *ʿly* (II) `*עלייתו*`; *prgl ṣqrn* `פַּרְגַּל־צַקְרָן`; *id* `בשעה ש־`; *k lbh* `כִּלְבּוֹ`; *ṣp* (II)
  `*רקומים*`, *ṣp* (III) `*כבשה לבנה*`; *ʿṯtrt ḫr* `עַתְּתַרְת־חֻר`; *gb* (I) `גֵּב` (§10); *ʿšr ʿšr* `*משתה, משתה*`; *trmt*
  `תְּרוּמָה` (§10); *ktn* `כותונת`; *ušpġt* `*אֻשְׁפַּגַּת*`; *mzn* `מאזניים` (`משקל` avoided: *ṯql* is `שקל`); *drk* `*דרך*`;
  *ṯql* `שקל`; *ksp ṭb* `כסף טוב` (licensed by *ṭb*); *ap w npš* `אף ונפש`; *ʿnth* `עֲנָתוֹ`, *ʿntm* `עֲנָתוֹת`; *ḏkr*
  (*dkrm*) `זכרים` (1.119); *slm* `סֻלָּם`; *pʿnm* `ברגליים`; *slḫ* `*לַח*` (not `סלח`); *mlat* `מְלֵאָה`; *qyl* `ייפלו`
  (*ql* `נפל`, §6.3); *rmš* `רַמְשׁ`; *ʿṯtpl* `עַתְּתַפַּל`; *bʿl knp* `בעל כָּנָף`; *bbt* `בִּבִּת`; *ʿnt ṣpn* `עֲנָת צָפוֹן`;
  *iršt* `אֲרֶשֶׁת` (§10); *spl* `סֵפֶל`; *ḫmn* `חַמָּן` [cognate, Lev 26:30]; *npṣ* `בגדים`; *šr* (II) `שָּׁר`, *šr* vb `ישיר`;
  *ġb* `בּוֹר` (§10 `*בור*`); *ḫršḫ* `*חַרְשַׁח*`; *tzġ* `*תַּזְגּ*`; *gt* `גַּת`; *ʿrk* (II) `*ערוכות*`, *ʿrk* vb `נערך`; *nskt*
  `נֶסֶךְ`; *ḥgb* `חָגָב`; *tar* `*תֹּאַר*`; *yd* "monument" `*יד*`; *šbšlt* `*תבשיל*`; *šlḥmt* `סעודה` (the root of *lḥm*
  `סעד`); *ʾṣl* `נאצל`; *uz* `אַוָּז`; *ddmš* `דַּדְמִשׁ`; *il tʿḏr* `אֵל העזרה`; *bʿl ḫlb* `בעל חַלַבּ` (Aleppo); *ḥlš* `חִלְשׁ`;
  *ġṣb* untranslated (`…`); *qẓrt* `כִּירָה`; *ṯlḥn* `שולחן`; *š* pl. *šm* `שֵׂיִים`.
- **Names transcribed:** `אִלְשׁ`, `רִאדַן`, `פַּרְגַּל־צַקְרָן`, `הַגַּתָּרִים` / `גַּתָּר`, `רַמְשׁ`, `עַתְּתַפַּל`, `תַּמְרָם?`, `רֶשֶׁף־מַהְבַּן`,
  `אִתְּתַקַּב`, `בַּתְבַּת`, `יַדְבִּאִל`, `יַרְשִׁאִל`, `עַמְתַּר`, `דַּדְמִשׁ`; the persons of 1.87:58–61.
- **Readings against CUC's machine parse** (each said in the פירוק): *ʿlm* "next day" (not *ʿl*); *ḥl* (II) "free" (not
  "strength"); *bt* "house" (not "daughter") in the lists; *nkl* Nikkal (1.41:26; 1.106:14, where DULAT has the verb);
  *ṯʿ* "offering" (1.46:1, as 1.39); *kbd* "liver" (not "total"); 1.41:47 *hl ym* read *ḥl* (the formula, DULAT, 1.87:51).
- **Scribal errors kept and noted:** 1.41:3 *ṯlṯṯ*, 1.41:20 *dbh*, 1.41:9 *ʿgml*, 1.87:35 *bqtm*, 1.87:44 *ʿšrm* (for
  *ʿṣrm*?), 1.109:12 *kkdm*, 1.106:11 *pdr.y*.

### Open decisions for the user
- 1.41:50–52: *mṯbt* `מושבות` (the corpus's *mṯb*) or a word for "hut" (`צריפים`); `סֻכָּה` deliberately not used.
- *ʿšrt* (I): `*מעשר*` (1.119's tithe reading, kept in 1.46:11 / 1.109:5) against `משתה` (Kirta 1.16 I:62; 1.43:2 here) –
  one Hebrew should be chosen for the lemma; DULAT says "banquet" everywhere.
- *gṯr* / *gṯrm* as a divine name `גַּתָּר` / `הַגַּתָּרִים` (1.43, 1.109) against 1.108's adjective `הגיבור` (and *ġzr* `גיבור`).
- 1.41:47 *hl ym*: read as *ḥl* `וחוֹל היום` (chosen) or the deictic `הִנֵּה היום` (CUC's letter).
- *ṣbu špš* "sunset" (DULAT, chosen, `*שקיעת*`) or "sunrise".
- 1.43:2 *ʿšr ʿšr*: noun twice (chosen) or "a banquet shall be given".
- 1.106:18 *gn*: the garden (chosen) or the month Gn.

### Progress log
- Drafted unvocalized and plene (names at first occurrence, §5.3 words and ambiguous words vocalized), in the order
  1.41, 1.87, 1.43, 1.46, 1.104, 1.105, 1.106, 1.109; each saved, filled and verified before the next (0 problems each).
- Pass (a) fidelity: brackets checked against the partial-restoration rule (1.41:10, 11, 27, 29 fixed before the first
  verify); words split across lines translated where they begin (1.87 throughout, 1.41:28/38, 1.105:19, 1.106:3, 21);
  one restored sign in a word → no bracket.
- Pass (b) consistency: `lexmap` over the eight tablets: every recurring lemma one Hebrew (accepted splits: *ṣp* II/III,
  *ʿlm* I/II, *mtnt* sg./du., *id* here / 1.163); 1.41 ↔ 1.87 and 1.46 ↔ 1.109 copied word for word; 1.39's and 1.119's
  strings reproduced; `verify --strict`: 0 repeated-line differences in these keys.
- Pass (c) Hebrew: read all eight generated translations; a stray `("ייאמר")` in 1.41:53's פירוק removed (it misled
  `lexmap`); 1.43:3's note wording.
- `build 1.41 1.87 1.43 1.46 1.104 1.105 1.106 1.109`; `verify <those> --strict` → 0 problems; `check_bible_quotes.py`
  over the 25 files → 0 (three fixed: 1.41:30 unresolved, 1.41:49 1 Kgs 11:5, 1.46:2 Judg 16:23).
- The project had no `translation--head.rtl.md`: written (title, the formulas, the signs).

### The text on its own terms
- Holiness has a calendar and a body: the king washes on the 13th / 14th / 18th / 25th and is "pure"; at sunset he is
  "free" again – the day itself becomes "free" first (1.41:47–48): the sacred is a state one enters and leaves by the sun.
- The moon structures the month: the new-moon day and "the day of fullness" are the two poles (1.41:1, 1.46:11,
  1.109:3), and the moon god and his wife Nikkal receive cattle on them.
- The first of the harvest belongs to El: the vintage month opens with a cluster cut for him as a *šlmm* (1.41:2).
- Things of the cult are persons: the brazier, the Lady's table, the chapel, the sanctuary, the altar-steps, the spring
  each receive a ram (1.105:2, 1.109:30–31, 1.106:13–14, 1.41:23–24, 32).
- The gods live in the palace: their statues are dressed, given gold, and brought in procession, the king walking
  behind them on foot, "seven times, for all of them" (1.43).
- A cosmopolitan pantheon: Baal of Aleppo, Hurrian goddesses and garments, Rašap "of the locust", Anat in the plural
  (`עֲנָתוֹת`) and in local forms (of Ṣapan, of Ḥlš, "his Anat").
- A liturgy with words: "return the word", the singer's "song of glory before the king", the hands lifted to heaven
  (1.41:55; 1.106:15–16, 23, 32).

### Key parallels
- [equivalent] Lev 23:42 `בַּסֻּכֹּת תֵּשְׁבוּ שִׁבְעַת יָמִים`; [cognate] Neh 8:16 `אִישׁ עַל גַּגּוֹ` – the huts of vine
  branches (*mṯbt azmr*, from the root ישב) on the roof in the vintage month, for seven days (1.41:47–51).
- [cognate] Num 13:23 `זְמוֹרָה וְאֶשְׁכּוֹל` – *azmr*, *uṯkl* (1.41:2, 51).
- [cognate] Ezek 46:1 `וּבְיוֹם הַחֹדֶשׁ` – *b ym ḥdṯ*, a ruler's new-moon rite; [equivalent] Ps 81:4 `בַחֹדֶשׁ … בַּכֵּסֶה`
  – new moon and full moon as the two feast days.
- [divergence] Ex 20:22 (repository numbering) `וְלֹא תַעֲלֶה בְמַעֲלֹת עַל מִזְבְּחִי` – *mʿlt mdbḥt* "the steps of the
  altars", and the king "goes up" to them (1.41:23–24, 37).
- [cognate] Gen 28:12 `סֻלָּם` – *slm* "staircase" (1.43:21); [cognate] Josh 21:18 `עֲנָתוֹת` – *ʿntm*, Anat in the
  plural (1.43:17).
- [equivalent] 2 Sam 6:13 – the king in the procession that brings the god into the royal city, with sacrifices (1.43:24).
- [cognate] Deut 32:40 `כִּי אֶשָּׂא אֶל שָׁמַיִם יָדִי` – *yšu … šmm ydh* (1.41:55).
- [cognate] Lev 26:30 `חַמָּנֵיכֶם` – *ḫmn* (1.104:16, 1.106:13); 2 Sam 18:18 `יַד אַבְשָׁלוֹם` – *yd* "monument"
  (1.106:17); Lev 10:10 `הַחֹל` – *ḥl* (every copy of the formula).

### Lines shared with other tablets
- 1.41 ↔ 1.87 (1.41:1–49 = 1.87:1–53): one Hebrew; the differences listed in 1.87's notes (1.87 has no *pnh*, no *mlu*,
  *dd ilš* preserved, *ilhm dqt* for 1.41's restored *il*, *aṯrt* added at 38, *l šmn* for *dd šmn*, *yt* for *ym*).
- 1.41:12–19 = 1.39:3–10 (1.39's strings); 1.41:3, 1.87:3–4, 55, 1.46:10, 1.105:19–20, 1.106:26–27, 1.109:2 = 1.119:5;
  1.41:47–48, 53, 1.87:52, 56–57, 1.46:9–10, 1.106:23–24, 33 = 1.119:4.
- 1.46:10–17 = 1.109:1–13.

### Proposals for the shared renderings
- **The ritual-calendar formulas** of the Decisions above, for every later ritual tablet (part B): `ביום החֹדֶשׁ`,
  `ביום המְּלֵאָה`, `ביֶרַח X`, `בשלושה־ / בארבעה־ / בשמונה־עשר`, `בשתיים לעשרים` (composite numbers literally),
  `בחמישי / בשישי / בשביעי`, `למחרת` / `יום המחרת` (*ʿlm* II), `*שקיעת* שַׁפְּשׁ – וחוֹל X`, `מלה ישיב` / `הָשֵׁב מלה` /
  `שוב מלה`, `כמו כן` (*kmm*), `ייפלו` (*qyl*), `שֵׂיִים` (*šm*).
- Names: `רֵאשׁ־הַיַּיִן`, `אִלְשׁ`, `רִאדַן`, `פַּרְגַּל־צַקְרָן`, `עַתְּתַרְת־חֻר`, `גַּתָּר` / `הַגַּתָּרִים`, `רַמְשׁ`,
  `עַתְּתַפַּל`, `בעל כָּנָף`, `עֲנָת צָפוֹן`, `רֶשֶׁף־מַהְבַּן`, `רֶשֶׁף־חָגָב`, `רֶשֶׁף־בִּבִּת`, `אִתְּתַקַּב`, `בַּתְבַּת`,
  `דַּדְמִשׁ`, `אֵל העזרה`, `בעל חַלַבּ`, `עֲנָת חִלְשׁ`; *ilib* without suffix `אֵל־אָב`.
- The one-lemma list of the Decisions (*mṯb* `מושב` for the huts; *azmr* `זמורה`; *uṯkl* `אשכול`; *ḫmn* `חַמָּן`; *slm*
  `סֻלָּם`; *nbk* `נֵבֶךְ`; *dd* (II) `דּוּד`; *mʿlt* `מעלות`; *ʿly* (II) `*עלייה*`; *šlḥmt* `סעודה`; *qẓrt* `כִּירָה`; *ḫršḫ*
  `*חַרְשַׁח*`; *ġb* `בּוֹר` …).
- **Collisions for the lead:** *ʿšrt* (I) `*מעשר*` (1.119, kept) / `משתה` (Kirta; 1.43); *gṯr* DN `גַּתָּר` / 1.108 `הגיבור`;
  *qyl* `נפל` here and in 1.17 (§10) / 1.17 II:25 `סר` (Št *yštql* "arrive": another sense); *ilib* `אֵל־אָב` / `אֵל־אביו`
  (suffix only).
- Tool: none needed; the gates passed every line (`גדלה`, `קודש`, `נפש`, `טוב`, `ארובה`, `גן`, `דג`, `כסא`, `אור` licensed).

### Lessons for the guidelines
- Two copies with different line breaks: translate a word split across lines in the line where it begins, and let the
  later copy's note list every difference from the first copy (1.41 / 1.87): `verify` sees no repeated lines here, so
  the identity of the Hebrew is the translator's job, word by word.
- A Hebrew word in a פירוק's quoted gloss in the `("…")` shape is read by `lexmap` as a rendering: write glosses
  without parentheses.

## KTU 1.111, 1.112, 1.115, 1.130, 1.132, 1.162, 1.164, 1.168, 1.173, 1.175, 1.90, 1.91 (the rituals, part B)

Translator 3 of Round 9 run 5, 2026-12-18, resumed after the merge of part A (renderings §13.8).

### Scope
- **1.111** (24): Ugaritic and Hurrian. Offerings to the Hurrian gods, with the directive *-d(a)* "to" (El, Teššub,
  Kumarbi, Kušuḫ, Nikkal, Šimegi; *in atnd* "the god-father"), then Ugaritic days and offerings.
- **1.112** (32): the month Ḫiyyaru, from day 1 to day 17: the royal children "go up seven times", the gods go up into
  the *ḫmn*, ablutions on the 7th and the 13th, "the *gṯrm* go down" on the 14th, the wave offering on the 15th.
- **1.115** (14): one day. The king sacrifices to Ušḫara-ḫlmẓ; a ram for "the desacralization of the hands"; "everyone
  eats of it".
- **1.130** (29): a god list and then the full-moon day, close to 1.109:3–19.
- **1.132** (28): "the bed of Pidray shall be spread in the king's house" (day 19), with Hurrian offerings (Ḫebat,
  Allani, the birth goddesses); "before night the bed shall be shaken out"; at sunset the king is free.
- **1.162** (23): "sacrifice of the gods of our land" (*bldn*): a god list, then "twenty-two times", chariots.
- **1.164** (20): the king sacrifices in the *ḫmn* and to *ilib* (perhaps barefoot); "the king will see"; ends with
  "the desacralization".
- **1.168** (25, lines 14–25 mostly lost; the gaps are shown as they are): "when the king sees Rašap-ḥgb … Anat".
- **1.173** (17, broken): a god list, "the king's offering", "he will give his garments … and free".
- **1.175** (17, broken): a recipe ritual: bile, vinegar and salt, wine, the serpent's head, the back, the lad.
- **1.90** (22, mostly one or two letters a line after line 8): a copy of 1.168's Rašap formula, with an arrow for Rašap.
- **1.91** (36): the palace's wine list: the occasions (the king's sacrifices, "when Athtart of the field enters the
  king's house", "when the Rašaps enter …", the new moons), then the villages that supply wine, with quantities and a
  total.

### Sources consulted
As for part A: CUC v0.2.8 / KTU³ through `data`, `pars`, `freq`, `lexmap`, `dulat`; the Hurrian names follow the
Hittite-Hurrian corpus (`../../מיתוסים-חתיים-וחוריים/renderings.md`: `קוּמַרְבִּי`, `חֶבַּת`). Rank 3 is not in the folder.

### Decisions
- **The coordinator's three decisions (§13.8) are applied.**
  - *ʿšrt* (I) is `משתה` everywhere. Changed in 1.46:11, 1.109:5 and 1.119:32. In 1.119:32 the verb *nʿšr* became
    `נזמין` (*ʿšr* is `הזמין` in the corpus), and Gen 28:22 `עַשֵּׂר אֲעַשְּׂרֶנּוּ` moved from הקבלה to a note. The
    1.119 intro is changed too, and the files are rebuilt.
  - *gṯr* is split by sense. As a divine name it is transcribed `גַּתָּר` / `הַגַּתָּרִים`; in 1.108 the adjective stays
    `הגיבור`. The note is at 1.43:9.
  - *qyl* G stays `נפל`. Here it is `תיפול` (1.164:13) and `ייפלו`.
- **Part A's formulas are copied everywhere.**
  - `בא שַׁפְּשׁ – וחוֹל המלך` and `יתרחץ המלך, בָּר`, also when they are split over two lines.
  - `*שקיעת* שַׁפְּשׁ – וחוֹל`.
  - `ביום החֹדֶשׁ`, `ביום המְּלֵאָה`, `בשלושה־ / בארבעה־ / בחמישה־ / בשישה־ / בשבעה־ / בתשעה־עשר`, `בעַשְׁתֵּי־עשר` (*ʿšt ʿšrh*,
    the cognate of `עַשְׁתֵּי עָשָׂר`).
  - `בשני / בשלישי / בשביעי / בשמיני`, `למחרת`, `כמו כן`, `שתיים לעשרים`, `מלה ישיב`, `בשעה ש־` (*id*), `שֵׂיִים`.
- **The Hurrian lines are not translated word for word.**
  - The divine names are identified, and the directive *-d(a)* is `ל־`. *in* (Hurrian *eni*) is `אֵל`, and *in atnd*
    is `לאֵל־אָב` (the Hurrian twin of *ilib*).
  - Unidentified words are transcribed in italics (*aṯḫlm* `*אַתְחַלְם*`, *prz*, *ṯlnd* `*תַּלְנ*`).
  - CUC parses these words as Ugaritic. Those parses are rejected, and each rejection is said.
- **New names.**
  - Hurrian gods: `תֶּשֻּׁב` (★: unvocalized it reads "you will return"), `קוּשֻׁח`, `שִׁמִגִּי`, `אַלַּנִי`, `חֻדֶן־חֻדֶלֻּר`.
  - Other gods: `אוּשְׁחַרַי־חַלְמִץ`, `קַלְח`, `אֵל־מַלְכּ`, `כַּמְלַת?`, `שַׁבְּר`, `חַנַּנְג`, `נַבַּדִּג`, `תַּגְּנ`,
    `כַּלְדַּנ`, `הֵל`, `*לִיָּם*`, `אַמְשַׁרַת`.
  - Divine groups and forms: `הָרְשָׁפִים` (Ps 78:48's plural), `עַתְּתַרְת השדה`, `רֶשֶׁף הצבא`, `אדירה` (*alit*, the
    feminine of `אַדִּיר`).
  - The villages of 1.91: `לְבָנִם`, `חַלַבּ־גַּנְגַּנַת`, `בִּצְר`, `נַנֻּא`, `שַׁקְל`, `שַׁמְנִי`, `שַׁמְגִּי`, `הַזְפּ`,
    `בִּאְר`, `חֻפַּתִּי`, `אַגַּם`, `שַׁרְשׁ`, `רַקְד`, `אֻחְנַפּ`.
  - *bld(n)* is transcribed `*בְּלָדֵנוּ*`, following 1.22 I:18 `בְּלַד`; `ארץ` stays *arṣ*'s.
- **New one-lemma renderings** (each checked with `lexmap`):
  - Purity and the bed: *ḥll* and *ḥlt* (II) `חילול` (the noun of *ḥl* `חוֹל`); *rbd* `רבד`; *ʿrš* `ערש`.
  - Objects and offerings: *tr* `תּוֹר`; *šqym* `המשקים`; *šin* `*סְאוֹנִים*`; *db* `*סף*`; *qr* (III) `קיר`; *qlʿ* `*מגן*`
    (the cognate `קֶלַע` means something else in Hebrew); *nskt* `נֶסֶךְ`; *ḥẓ* `חֵץ`; *ḫlu* `*עוגה*`; *izr* `*אִזּוּר*`.
  - Verbs: *nʿr* `נער`; *phy* `יִרְאֶה`; *nṣl* `יִנָּצֵל`; *ndd* `תנדוד`; *ḥrk* `חרך`; *ḥmm* Š `חימם`; *ʾsp* `אסף`.
  - The recipe of 1.175: *mrrt* `מְרֹרָה`; *ḥmṣ* `חומץ`; *mlḥt* `מלח`; *ḫrt* `*חור*`; *mṭt* `מטה`; *nʿr* (n.) `נער`; *ġzr*
    `הגיבור` (§4.2).
  - Other nouns: *dm* `דם`; *mrkbt* `מרכבות`; *mtrn* `*מותר*`; *mlsm* `*מרוצים*`; *ṣʿ* `*קערה*` (1.101's `בקערה`);
    *ṯat* `כבשה` (1.93:8).
  - The wine list: *mṣb* `*מַצָּב*`; *tgmr* `*סך*`; *ḥsp* `*חָשׂוּף*` (1.3's *ḥsp* `חשף`); *kbd* (II) "exact total"
    `*בסך הכול*`, apart from *kbd* (I) `כָּבֵד`.
- **Readings against the machine parse.**
  - *ʿlm* "next day"; *ḥl* (II); *bt* "house".
  - *šd* "field" (never `שד`); *ʿšr* "ten" in the dates (not "invite" or "banquet").
  - *dgn* the god; *aṯrt* Athirat (not "nape").
  - *pdry* with a stray word-divider (1.106:11), *pd|ry* across a line break (1.132:2–3).
  - *k{b}d* is *kd* "jar" (1.112:12). 1.164:2 *l* is taken as the negation (shoes not put on) and noted.

### Open decisions for the user
- 1.164:2: "shoes – *l* he will (not) put" – the negation (chosen: the king sacrifices barefoot, compare Ex 3:5) or
  the asseverative.
- The Hurrian lines (1.111, 1.132): transcription with the names identified (chosen), or a full Hurrian analysis by a
  future Hurrian translator.
- 1.112:21 *qdš yšr*: "in the sanctuary he will sing" (chosen) or "the holy one will sing".
- 1.90:22 *mlk ynṣl*: "the king will withdraw / be released" (`יִנָּצֵל`, chosen) against a reading as a formula of
  return to the profane.

### Progress log
- The coordinator's decisions were applied first: 1.46, 1.109, 1.119 (and its intro) and 1.43:9 edited; rebuilt and
  verified.
- Drafted unvocalized and plene, in the order 1.111, 1.112, 1.115, 1.130, 1.132, 1.162, 1.164, 1.168, 1.173, 1.175, 1.90,
  1.91. Each tablet was filled and verified before the next (0 problems each time).
- Pass (a), fidelity: brackets checked (1.168:23), and split words placed where they begin (1.112 throughout, 1.132:2,
  14).
- Pass (b), consistency: `lexmap` over the twelve keys. Aligned three words with earlier tablets: *bld* `בְּלַד`
  (1.22), *ṯat* `כבשה` (1.93), *ḥsp* `חשף` (1.3). 1.90 copies 1.168's Hebrew; 1.130 follows 1.109's strings.
- Pass (c), Hebrew: read all twelve generated translations; 1.112:22 punctuation aligned with 1.109:24.
- `build` (the twelve keys) done. `verify` over all 23 keys of the project `--strict` gives 0 problems and 0
  repeated-line differences. `check_bible_quotes.py` over every file of `7-טקסים/` gives 0 problems.

### The text on its own terms
- **Two languages in one rite.** The Hurrian prayers and gods are part of Ugarit's own palace liturgy (1.111, 1.132):
  the scribe moves between the languages in the middle of a tablet.
- **The gods live in the palace.** Pidray's bed is made up in the king's house and shaken out before night (1.132).
  Athtart and "the Rašaps" "enter the king's house" (1.91:10–11). The king "sees" Rašap and Anat, that is, he visits
  them with gifts (1.168, 1.90).
- **Holiness is a state that is undone by a rite.** There is a ram for "the desacralization of the hands" (1.115:6);
  "the desacralization" ends 1.164; the king gives up his garments and is "free" (1.173:16–17).
- **The communion meal is shared.** "Everyone will eat of it" (1.115:10); a woman eats of the offering (1.115:8); the
  meal and the cupbearers (1.115:11; 1.106).
- **The economy behind the cult.** Fourteen villages each owe the palace jars of wine for the king's sacrifices, and
  there is a total (1.91).
- **Medicine as ritual.** Bile, vinegar, salt and a serpent's head, drunk and laid on the back; "the next day the lad
  will walk" (1.175).

### Key parallels
- [cognate] Prov 7:16 `מַרְבַדִּים רָבַדְתִּי עַרְשִׂי` – *rbd ʿrš*, the same verb and noun for the goddess's bed (1.132:2).
- [cognate] Num 7:72 `בְּיוֹם עַשְׁתֵּי עָשָׂר יוֹם` – *b ʿšt ʿšrh*, the rare numeral, used for a day of offerings (1.112:13).
- [cognate] Lev 1:14 `מִן הַתֹּרִים` – *tr* as an offering (1.115:5); Gen 40:1 `מַשְׁקֵה` – *šqym* (1.115:11).
- [cognate] Lev 21:4 `לְהֵחַלּוֹ` – *ḥll* "desacralization" (1.115:6).
- [equivalent] Ex 3:5 `שַׁל נְעָלֶיךָ` – the king without shoes, if *l* is the negation (1.164:2); [cognate] Isa 9:4
  `סְאוֹן` – *šin*.
- [cognate] Ps 78:48 `לָרְשָׁפִים` – *ršpm*, Rašap in the plural (1.91:11); Ps 76:4 `רִשְׁפֵי-קָשֶׁת` – the arrow for Rašap
  (1.90:5).
- [cognate] Num 6:3 `חֹמֶץ`, Job 16:13 `מְרֵרָתִי`, Prov 12:27 `יַחֲרֹךְ` – the recipe words (1.175).

### Lines shared with other tablets
- 1.90:1–4 = 1.168:1–3, in other line breaks.
- 1.130:8–15 = 1.109:15–18 (the same god order); 1.130:16–27 = 1.109:3–12; 1.130:3–4, 12 = 1.162:8–10.
- 1.112:9, 1.132:27–28, 1.173:17 = 1.119:4; 1.112:10–11, 15–17 = 1.119:5.
- 1.115:1, 1.164:1, 3 = 1.41:50 (`בשעה שיזבח המלך`); 1.162:16–17 = 1.39:7; 1.162:14 = 1.39:17.
- 1.111:8 = 1.132:4.

### Proposals for the shared renderings
- The Hurrian method: identify the names, render the directive *-d(a)* as `ל־`, render *in* as `אֵל`, and transcribe
  the rest in italics. Names: `תֶּשֻּׁב` ★, `קוּשֻׁח`, `שִׁמִגִּי`, `אַלַּנִי`, `חֻדֶן־חֻדֶלֻּר`, `חֶבַּת`.
- *ḥll* / *ḥlt* `חילול`; *rbd ʿrš* `רבד ערש`; *tr* `תּוֹר`; *šqy* `משקה`; *ḥẓ* `חֵץ`; *ršpm* `הָרְשָׁפִים`; *mṣb* `*מַצָּב*`;
  *tgmr* `*סך*`; *kbd* (II) `*בסך הכול*`; *bld* `בְּלַד` (`*בְּלָדֵנוּ*`); *ʿšt ʿšr* `עַשְׁתֵּי־עשר`.
- **Collision for the lead:** *kbd* (II) "total" needs its own Hebrew everywhere in the economic texts and letters. It
  must not take `כָּבֵד`.

### Lessons for the guidelines
- A bilingual tablet whose second language has no tool in the corpus (Hurrian in Ugaritic script) needs a method fixed
  before its first line: which elements are translated (names, case endings) and which are transcribed. CUC's
  Ugaritic parse of a Hurrian word is always wrong.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (KTU 1.40)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 18 | [… w n]py . g[r . ḥmyt . ugrt . w np]y | [… וטָהֳ]רַת הגֵּ[ר חומות אוּגָרִית, וטָהֳרַ]ת | `וְגֵרְךָ אֲשֶׁר בִּשְׁעָרֶיךָ` (שמות כ:ט) | cognate | הגר שבתוך העיר |
| 18 | [… w n]py . g[r . ḥmyt . ugrt . w np]y | [… וטָהֳ]רַת הגֵּ[ר חומות אוּגָרִית, וטָהֳרַ]ת | `וְנִסְלַח לְכָל עֲדַת בְּנֵי יִשְׂרָאֵל וְלַגֵּר הַגָּר בְּתוֹכָם` (במדבר טו:כו) | equivalent | הגר נכלל בכפרת העדה |
| 18 | [… w n]py . g[r . ḥmyt . ugrt . w np]y | [… וטָהֳ]רַת הגֵּ[ר חומות אוּגָרִית, וטָהֳרַ]ת | `הָאֶזְרָח וְהַגֵּר הַגָּר בְּתוֹכְכֶם` (ויקרא טז:כט) | equivalent | הגר ביום הכפורים. |
| 24 | hw . ṯʿ . nṯʿy . hw . nkt . n[k]t . ytši [l ab . bn . il] | זו ההגשה (אשר) נגיש, זו השחיטה (אשר) נִשְׁחֲטָה: יִנָּשֵׂא [אל אבי בני אֵל], | `וְנָשָׂא הַשָּׂעִיר עָלָיו אֶת כָּל עֲוֹנֹתָם אֶל אֶרֶץ גְּזֵרָה` (ויקרא טז:כב) | cognate | הפועל *nšʾ* "נשא": שם השעיר נושא את העוונות אל המדבר; כאן הקורבן "יינשא" אל האלים. |
| 24 | hw . ṯʿ . nṯʿy . hw . nkt . n[k]t . ytši [l ab . bn . il] | זו ההגשה (אשר) נגיש, זו השחיטה (אשר) נִשְׁחֲטָה: יִנָּשֵׂא [אל אבי בני אֵל], | `וְנָשָׂא הַשָּׂעִיר עָלָיו אֶת כָּל עֲוֹנֹתָם אֶל אֶרֶץ גְּזֵרָה` (ויקרא טז:כב) | divergence | הנשיאה זהה, הכיוון הפוך – אל האלים ולא הרחק מהם. |
| 25 | ytši . l dr . bn . il . l . mpḫrt . bn . i[l . l ṯkmn . w š]nm hn š | יִנָּשֵׂא אל דור בני אֵל, אל קהל בני אֵל, [אל תַּכְמָן וְשׁוּ]נַם: הנה השֶּׂה! | `הָבוּ לַיהוָה בְּנֵי אֵלִים` (תהלים כט:א) | cognate | `בְּנֵי אֵלִים` (§4.2) |
| 25 | ytši . l dr . bn . il . l . mpḫrt . bn . i[l . l ṯkmn . w š]nm hn š | יִנָּשֵׂא אל דור בני אֵל, אל קהל בני אֵל, [אל תַּכְמָן וְשׁוּ]נַם: הנה השֶּׂה! | `בִּקְהַל רְפָאִים יָנוּחַ` (משלי כא:טז) | equivalent | "קהל" של יצורים עליונים / מתים. |
| 26 | w . šqrb . ʿr . mšr mšr . bn . ugrt . w np[y….] ugr⟨t⟩ | והקרב עַיִר (של) מֵישָׁרִים – מֵישָׁרִים (ל)בני אוּגָרִית; וטָהֳרַת […] אוּגָרִי⟨ת⟩, | `וְהִקְרִיב עַל חַטָּאתוֹ אֲשֶׁר חָטָא פַּר בֶּן בָּקָר` (ויקרא ד:ג) | cognate | `הִקְרִיב` + `חָטָא`, אותם שני פעלים (*šqrb*, *ḫṭʾ*) בדיני החטאת |
| 26 | w . šqrb . ʿr . mšr mšr . bn . ugrt . w np[y….] ugr⟨t⟩ | והקרב עַיִר (של) מֵישָׁרִים – מֵישָׁרִים (ל)בני אוּגָרִית; וטָהֳרַת […] אוּגָרִי⟨ת⟩, | `וְנָשָׂא הַשָּׂעִיר עָלָיו` (ויקרא טז:כב) | divergence | שם שעיר, כאן עַיִר (חמור): בעל חיים "נושא" אחר. |
| 27 | w npy . yman . w npy . ʿrmt . w npy . ⸢x⸣ | וטָהֳרַת יָוָן, וטָהֳרַת עַרְמַת, וטָהֳרַת …, | `בְּנֵי יֶפֶת גֹּמֶר וּמָגוֹג וּמָדַי וְיָוָן` (בראשית י:ב) | cognate | `יָוָן`, היוונים, באותה צורה. |
| 28 | w npy . nqmd . u šn . ypkm . u l p . q[ṭy . u l p . ddm]y | וטָהֳרַת נִקְמַדּוּ: או (אם) השתנה יָפְיְכֶם, או לפי הקַּ[טִּי, או לפי הַדַּדְמִ]י, | `וְאִם נֶפֶשׁ אַחַת תֶּחֱטָא בִשְׁגָגָה מֵעַם הָאָרֶץ` (ויקרא ד:כז) | divergence | ויקרא ד מונה את החוטאים לפי מעמדם (הכהן, העדה, הנשיא, נפש מעם הארץ); כאן הקבוצות הן בני אוגרית, הנשים, הגר, יון, המלך – ורשימת העמים. |
| 29 | u l p . ḫry . u l p . ḫ⸢t⸣y . u l p . alty . u l [p . ġbr….] ⸢u⸣ l p | או לפי החֻרִּי, או לפי החִתִּי, או לפי האַלַתִּי, או ל[פי הגִּבְרִי, …] או לפי | `וְאֶת הַחִתִּי וְאֶת הַפְּרִזִּי וְאֶת הָרְפָאִים` (בראשית טו:כ) | cognate | `הַחִתִּי` ברשימת עמי הארץ |
| 29 | u l p . ḫry . u l p . ḫ⸢t⸣y . u l p . alty . u l [p . ġbr….] ⸢u⸣ l p | או לפי החֻרִּי, או לפי החִתִּי, או לפי האַלַתִּי, או ל[פי הגִּבְרִי, …] או לפי | `וְאֶת הַחֹרִי בְּהַרְרָם שֵׂעִיר` (בראשית יד:ו) | cognate? | `הַחֹרִי`, אם הם החורים (זיהוי שנוי במחלוקת) |
| 29 | u l p . ḫry . u l p . ḫ⸢t⸣y . u l p . alty . u l [p . ġbr….] ⸢u⸣ l p | או לפי החֻרִּי, או לפי החִתִּי, או לפי האַלַתִּי, או ל[פי הגִּבְרִי, …] או לפי | `וּבְנֵי יָוָן אֱלִישָׁה` (בראשית י:ד) | cognate? | `אֱלִישָׁה`, שרבים מזהים עם אַלַשִׁיָה (קפריסין). |
| 31 | u b apkm . u b q[ṣ]rt . npškm . u b qṭt . tqṭṭ | או באפכם, או בקוצר נפשכם, או ב*קלקלה* (אשר) *תקלקלו*; | `וַתִּקְצַר נֶפֶשׁ הָעָם בַּדָּרֶךְ` (במדבר כא:ד) | cognate | "קוצר נפש", אותו צירוף (*qṣr npš*), שם חוסר סבלנות שהוליך לחטא |
| 31 | u b apkm . u b q[ṣ]rt . npškm . u b qṭt . tqṭṭ | או באפכם, או בקוצר נפשכם, או ב*קלקלה* (אשר) *תקלקלו*; | `וַתִּקְצַר נַפְשׁוֹ בַּעֲמַל יִשְׂרָאֵל` (שופטים י:טז) | cognate |  |
| 31 | u b apkm . u b q[ṣ]rt . npškm . u b qṭt . tqṭṭ | או באפכם, או בקוצר נפשכם, או ב*קלקלה* (אשר) *תקלקלו*; | `וְלֹא שָׁמְעוּ אֶל מֹשֶׁה מִקֹּצֶר רוּחַ` (שמות ו:ט) | equivalent |  |
| 32 | u šn . ypkm . l d[b]ḥm . w l . ṯʿ . dbḥn . ndbḥ . hw . ṯʿ nṯʿy . | או (אם) השתנה יָפְיְכֶם לזבחים ולהגשה – זִבְחֵנוּ נזבח; זו ההגשה (אשר) נגיש, | `וְאִם נֶפֶשׁ כִּי תֶחֱטָא … וְלֹא יָדַע וְאָשֵׁם וְנָשָׂא עֲוֹנוֹ` (ויקרא ה:יז) | divergence | חטא בלי ידיעה ונשיאת העוון; כאן החטא האפשרי "לזבחים" – בפולחן עצמו. |

### Parallels index (KTU 1.119)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | b yrḫ . ibʿlt . ⸢b⸣ y⸢m⸣ [.] ⸢šbʿ⸣ | ביֶרַח אִבַּעְלַת, ביום השביעי: | `בַּחֹדֶשׁ הַשְּׁבִיעִי בֶּעָשׂוֹר לַחֹדֶשׁ` (ויקרא טז:כט) | equivalent | לוח טקסים לפי ימי החודש, כמו במדבר כח–כט. |
| 4 | ʿrb . šp⸢š⸣ . w ḥl m⸢lk⸣ . ⸢b šbʿt⸣ | בא שַׁפְּשׁ – וחוֹל המלך. בשבעה־ | `וּלְהַבְדִּיל בֵּין הַקֹּדֶשׁ וּבֵין הַחֹל וּבֵין הַטָּמֵא וּבֵין הַטָּהוֹר` (ויקרא י:י) | cognate | `חֹל` מול `קֹדֶשׁ`, אותו מושג. |
| 5 | ʿšrt . yrtḥṣ mlk brr | עשר: יתרחץ המלך, בָּר. | `נְקִי כַפַּיִם וּבַר-לֵבָב` (תהלים כד:ד) | cognate | `בַּר` "טהור", כמו *brr*. |
| 7 | gdlt . l ⸢ġ⸣lm . dqtm . w g⟨d⟩lt | גְּדֵלָה לעֶלֶם; *דַּקּוֹת* וגְּ⟨דֵ⟩לָה | `וְדַקּוֹת בָּשָׂר` (בראשית מא:ג) | cognate | `דַּק` "רזה, קטן". |
| 13 | u urm . u šnpt . l ydbḥ | או (ל)אוּר או (ל)הנפה – אכן יזבח | `וְהֵנַפְתָּ אֹתָם תְּנוּפָה לִפְנֵי יְהוָה` (שמות כט:כד) | cognate | *šnpt* הוא `תְּנוּפָה` / `הֲנָפָה`, אותו שורש (*nwp*, בבניין הגורם). |
| 21 | mm . ⸢w⸣ kbd . w . ššr⸢t⸣ . l bʿ⸢l⸣ | וכָבֵד, ושַׁרְשֶׁרֶת לבעל | `וּשְׁתֵּי שַׁרְשְׁרֹת זָהָב טָהוֹר` (שמות כח:יד) | cognate | `שַׁרְשְׁרֹת` במשכן. |
| 25 | b⸢ʿ⸣l . mtk . mlkm . rišyt | בעל, *הַתָּכָה* (ל)מלכים – ראשית. | בראשית א:א | cognate | `רֵאשִׁית` – *rišyt* "ראשית" (בראשית א:א); כאן "מן המובחר". |
| 26 | k gr ʿz . ṯġ⸢r⸣km . ⸢q⸣rd | כי יתגרה עַז (ב)שעריכם, לוחם | `אַל תִּתְגָּרוּ בָם` (דברים ב:ה) | cognate | `הִתְגָּרָה` "התקיף, התגרה במלחמה", אותו שורש |
| 26 | k gr ʿz . ṯġ⸢r⸣km . ⸢q⸣rd | כי יתגרה עַז (ב)שעריכם, לוחם | `כִּי תִקְרַב אֶל עִיר לְהִלָּחֵם עָלֶיהָ` (דברים כ:י) | equivalent |  |
| 27 | ḥmytkm . ⸢ʿn⸣km . l . ⸢bʿ⸣l tšun | (ב)חומותיכם – את עיניכם אל בעל תשאו: | `אֶשָּׂא עֵינַי אֶל-הֶהָרִים מֵאַיִן יָבֹא עֶזְרִי` (תהלים קכא:א) | cognate | אותו ביטוי (*nšʾ ʿnm l*), נשיאת עיניים אל האל לעזרה. |
| 28 | y bʿ⸢l⸣m . ⸢al⸣ . ⸢t⸣dy ⸢ʿz l ṯġ⸣rn | הוֹ בעל, אָנָּא, השלך עַז משערנו, | `יַעַנְךָ יְהוָה בְּיוֹם צָרָה יְשַׂגֶּבְךָ שֵׁם אֱלֹהֵי יַעֲקֹב` (תהלים כ:ב) | equivalent | תפילה לאל ביום מצוקה מלחמתית |
| 28 | y bʿ⸢l⸣m . ⸢al⸣ . ⸢t⸣dy ⸢ʿz l ṯġ⸣rn | הוֹ בעל, אָנָּא, השלך עַז משערנו, | `כִּי-יְדַבְּרוּ אֶת-אוֹיְבִים בַּשָּׁעַר` (תהלים קכז:ה) | cognate | האויב בשער. |
| 30 | b⸢ʿ⸣l . n⸢šq⸣dš . mḏr b⸢ʿ⸣l | בעל, נקדיש; נדר, הוֹ בעל, | `וַיִּדַּר יִפְתָּח נֶדֶר לַיהוָה וַיֹּאמַר אִם נָתוֹן תִּתֵּן אֶת בְּנֵי עַמּוֹן בְּיָדִי` (שופטים יא:ל) | cognate | נדר בשעת מלחמה, תמורת ניצחון. |
| 31 | nmlu . ⸢d⸣kr bʿ⸢l⸣ . n⸢š⸣[q]⸢dš⸣ | נְמַלֵּא; זָכָר, הוֹ בעל, נקדיש; | `וַיִּקַּח אֶת בְּנוֹ הַבְּכוֹר אֲשֶׁר יִמְלֹךְ תַּחְתָּיו וַיַּעֲלֵהוּ עֹלָה עַל הַחֹמָה` (מלכים ב ג:כז) | divergence | מישע מלך מואב מקריב את בכורו על החומה בשעת מצור; כאן "זכר" (*ḏkr*, בהמה), לא "בכור" (ראו ההערות) |
| 31 | nmlu . ⸢d⸣kr bʿ⸢l⸣ . n⸢š⸣[q]⸢dš⸣ | נְמַלֵּא; זָכָר, הוֹ בעל, נקדיש; | `אִם עֹלָה קָרְבָּנוֹ מִן הַבָּקָר זָכָר תָּמִים יַקְרִיבֶנּוּ` (ויקרא א:ג) | cognate | `זָכָר` כקורבן. |
| 34 | ntlk . w š⸢mʿ⸣ [. b]⸢ʿl⸣ . l . ⸢ṣl⸣t⸢k⸣[m] | נתהלך. וישמע בעל לתפילתכם: | `יַעַנְךָ יְהוָה בְּיוֹם צָרָה` (תהלים כ:ב) | equivalent | הבטחת המענה. |

### Parallels index (KTU 1.39)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2 | mtntm w kbd . a⸢l⸣p . ⸢š⸣ . l il | מָתְנַיִם וכָבֵד; בקר ושֶׂה לאֵל; | `וְאֶת הַיֹּתֶרֶת עַל הַכָּבֵד עַל הַכְּלָיוֹת` (ויקרא ג:ד) | equivalent | החלקים הפנימיים (הכליות, הכבד) של זבח השלמים |
| 2 | mtntm w kbd . a⸢l⸣p . ⸢š⸣ . l il | מָתְנַיִם וכָבֵד; בקר ושֶׂה לאֵל; | `וְאֶת הַיֹּתֶרֶת עַל הַכָּבֵד עַל הַכְּלָיוֹת` (ויקרא ג:ד) | cognate | `בָּקָר … צֹאן` – הצמד של ויקרא א. |
| 3 | gdlt . ilhm . {k}ṯkmn . ⸢w šn⸣m . dqt | גְּדֵלָה – אִלָהוּם; תַּכְמָן וְשׁוּנַם – דַּקָּה; | `בְּרֵאשִׁית בָּרָא אֱלֹהִים` (בראשית א:א) | cognate | הצורה *ilhm* היא הצורה של `אֱלֹהִים`. |
| 4 | ⸢r⸣šp . dqt . šrp . w šlmm . dqtm | רֶשֶׁף – דַּקָּה. שְׂרֵפָה ושְׁלָמִים: שתי דַּקּוֹת; | `וְאִם זֶבַח שְׁלָמִים קָרְבָּנוֹ` (ויקרא ג:א) | cognate | *šlmm* = `שְׁלָמִים`, אותה מלה ואותו סוג קורבן (זבח שחלקו נאכל) |
| 4 | ⸢r⸣šp . dqt . šrp . w šlmm . dqtm | רֶשֶׁף – דַּקָּה. שְׂרֵפָה ושְׁלָמִים: שתי דַּקּוֹת; | `אִם עֹלָה קָרְבָּנוֹ מִן הַבָּקָר` (ויקרא א:ג) | equivalent | *šrp* "שרפה" מקביל ל`עֹלָה` (קורבן שכולו נשרף), אבל המלה אחרת: לא `עֹלָה` (`עלה` הוא *ʿly*). |
| 9 | ⸢r⸣mṣt ilhm . bʿlm . dṯt . w kšm . ḫmš | *רֶמֶץ* – אִלָהוּם (ו)בעלים; *דשא* ותמרים; חמש־ | `תַּדְשֵׁא הָאָרֶץ דֶּשֶׁא` (בראשית א:יא) | cognate | *dṯʾ* = `דֶּשֶׁא`; כאן כמנחה, אם הקריאה נכונה. |
| 12 | w ⸢l l⸣l . špš pgr . w ṯrmnm . bt mlk | ובלילה – שַׁפְּשׁ־פֶּגֶר ותַרְמָנִים; (ב)בית המלך: | `עַתָּה יְרַחֲקוּ אֶת זְנוּתָם וּפִגְרֵי מַלְכֵיהֶם מִמֶּנִּי` (יחזקאל מג:ט) | cognate | "פגרי מלכיהם" ליד המקדש: הפגר כמושא פולחן מלכותי שהנביא דורש להרחיק. |
| 20 | ⸢w⸣ pamt . ṯlṯm . w yrdt . [m]⸢d⸣bḥt | ושלושים פעמים; ו*מורדות* המזבחות: | `וְלֹא תַעֲלֶה בְמַעֲלֹת עַל מִזְבְּחִי` (שמות כ:כב) | divergence | התורה אוסרת מדרגות למזבח; כאן "מורדות המזבחות" הם חלק מן הטקס. |
| 21 | ⸢g⸣dlt . l bʿlt bhtm . ʿṣrm | גְּדֵלָה לבעלת הבית; צפורים | `הָאִשָּׁה בַּעֲלַת הַבָּיִת` (מלכים א יז:יז) | cognate | האשה בצרפת: אותו צירוף, של אשה אנושית. |
| 22 | l inš ilm | לאנוש האֵלִים. | `מָה-אֱנוֹשׁ כִּי-תִזְכְּרֶנּוּ` (תהלים ח:ה) | cognate | `אֱנוֹשׁ`, אותה מלה. |

### Parallels index (KTU 1.41)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | b yrḫ . [riš yn . b ym . ḥdṯ] | ביֶרַח [רֵאשׁ־הַיַּיִן, ביום החֹדֶשׁ]: | `וּבְיוֹם הַחֹדֶשׁ יִפָּתֵחַ` (יחזקאל מו:א) | cognate | *b ym ḥdṯ* הוא `בְּיוֹם הַחֹדֶשׁ`, אותו צירוף, ושם כמו כאן יום טקס של השליט (הנשיא, יחזקאל מו:ב–ו) בפתח החודש |
| 1 | b yrḫ . [riš yn . b ym . ḥdṯ] | ביֶרַח [רֵאשׁ־הַיַּיִן, ביום החֹדֶשׁ]: | `וּבְרָאשֵׁי חָדְשֵׁיכֶם תַּקְרִיבוּ עֹלָה לַיהוָה` (במדבר כח:יא) | equivalent | קורבנות ראש החודש. |
| 2 | šmtr . [uṯkl . l il . šlmm] | קטיפת [אשכול לאֵל – שְׁלָמִים]. | `וַיִּכְרְתוּ מִשָּׁם זְמוֹרָה וְאֶשְׁכּוֹל עֲנָבִים אֶחָד` (במדבר יג:כג) | cognate | *uṯkl* = `אֶשְׁכּוֹל`, ו*azmr* (51) = `זְמוֹרָה`: שתי מלות הכרם של הפסוק בלוח אחד; הפועל *šmtr* אינו `כָּרַת`, ולכן "קטיפת" |
| 2 | šmtr . [uṯkl . l il . šlmm] | קטיפת [אשכול לאֵל – שְׁלָמִים]. | `וְחַג הָאָסִף בְּצֵאת הַשָּׁנָה בְּאָסְפְּךָ אֶת מַעֲשֶׂיךָ מִן הַשָּׂדֶה` (שמות כג:טז) | equivalent | חג האסיף בסוף השנה החקלאית. |
| 3 | b ṯlṯṯ ⸢ʿ⸣[šrt . yrtḫṣ . mlk . brr] | בשלושה־[עשר: יתרחץ המלך, בָּר]. | `נְקִי כַפַּיִם וּבַר-לֵבָב` (תהלים כד:ד) | cognate | `בַּר` "טהור", כמו *brr* [מקבילה: 1.119 5]. |
| 9 | ⸢k ʿ⸣g⸢ml⸣ [.] ⸢x⸣s . w [.] ⸢x x⸣ [… dqtm] | כאשר *תִּגְמוֹל* …, ו… […] [שתי דַּקּוֹת] | `וַיִּגְמֹל שְׁקֵדִים` (במדבר יז:כג) | cognate | `גָּמַל` "הבשיל, נגמר", השורש של *gml*. |
| 11 | w a⸢l⸣[p . š l] il . ⸢w⸣ b ⸢u⸣[rbt] | ובקר [ושה] לאֵל; וב[אֲרוּבָּה] | `וַאֲרֻבֹּת הַשָּׁמַיִם נִפְתָּחוּ` (בראשית ז:יא) | cognate | *urbt* היא `אֲרֻבָּה`; כאן מתקן במקדש (פתח בגג? חלון להנחת מנחות?), לא ארובת השמיים. |
| 13 | dqt [.] ⸢r⸣šp . ⟨dqt⟩ šrp . w š[lmm . dqtm] | דַּקָּה; רֶשֶׁף – ⟨דַּקָּה⟩. שְׂרֵפָה ו[שְׁלָמִים: שתי דַּקּוֹת]; | `וְאִם זֶבַח שְׁלָמִים קָרְבָּנוֹ` (ויקרא ג:א) | cognate | *šlmm* = `שְׁלָמִים` |
| 13 | dqt [.] ⸢r⸣šp . ⟨dqt⟩ šrp . w š[lmm . dqtm] | דַּקָּה; רֶשֶׁף – ⟨דַּקָּה⟩. שְׂרֵפָה ו[שְׁלָמִים: שתי דַּקּוֹת]; | `אִם עֹלָה קָרְבָּנוֹ מִן הַבָּקָר` (ויקרא א:ג) | equivalent | *šrp* מקביל ל`עֹלָה`, במלה אחרת. |
| 19 | ksm . ṯlṯm . [mlu . w] ⸢mʿr⸣[b] | כוסמת – שלושים [מלוא; ו]*הכניסה* | `וְהַחִטָּה וְהַכֻּסֶּמֶת לֹא נֻכּוּ` (שמות ט:לב) | cognate | *ksm* = `כֻּסֶּמֶת`, ושם כמו כאן לצד החיטה (22). |
| 20 | d yqḥ [.] bt [. ml]⸢k⸣ . dbh . [šmn . mr] | אשר ייקח בית [המלך]; זבח [שמן מור], | `שִׁשָּׁה חֳדָשִׁים בְּשֶׁמֶן הַמֹּר` (אסתר ב:יב) | cognate | *šmn mr* = `שֶׁמֶן הַמֹּר`, אותו צירוף. |
| 21 | šmn . rqḥ [.] ⸢n⸣bt . mtnt [. w ynt . qrt] | שמן רוֹקַח, נוֹפֶת, מותן, [ויונת קריה], | `וּמְתוּקִים מִדְּבַשׁ וְנֹפֶת צוּפִים` (תהלים יט:יא) | cognate | *nbt* = `נוֹפֶת`. |
| 23 | kdm . yn . prs . qmḥ . m[ʿlt] | כדי יין; *פְּרָס* קמח; [מעלות] | `וְלֹא תַעֲלֶה בְמַעֲלֹת עַל מִזְבְּחִי` (שמות כ:כב) | divergence | *mʿlt mdbḥt* (23–24) הוא `מַעֲלוֹת … מִזְבְּחוֹת`: מדרגות המזבחות, שהתורה אוסרת, הן כאן מקום של מנחות. |
| 44 | š . dd . šmn . gdlt . w . [mlk . brr] | שה, דּוּד שמן, גְּדֵלָה; ו[המלך, בָּר,] | `וְהִכָּה בַכִּיּוֹר אוֹ בַדּוּד אוֹ בַקַּלַּחַת` (שמואל א ב:יד) | cognate | *dd* (II) הוא `דּוּד`, כלי הבישול של המקדש בשילה. |
| 47 | b . ⸢š⸣[b]⸢ʿ⸣ . ⸢ṣ⸣bu . ⸢š⸣p⸢š⸣ . w . hl y⸢m⸣ . ⸢ʿ⸣[r]⸢b⸣ . [š]⸢pš⸣ | בשביעי: *שקיעת* שַׁפְּשׁ – וחוֹל היום; בא שַׁפְּשׁ | `וּלְהַבְדִּיל בֵּין הַקֹּדֶשׁ וּבֵין הַחֹל` (ויקרא י:י) | cognate | *ḥl* = `חֹל`; כאן גם היום, לא רק המלך, יוצא מן הקדושה. |
| 50 | i⸢d⸣ [. yd]⸢b⸣ḥ . mlk . l . prgl . ⸢ṣ⸣qrn . b . gg | בשעה שיזבח המלך לפַּרְגַּל־צַקְרָן בגג, | `וַיַּעֲשׂוּ לָהֶם סֻכּוֹת אִישׁ עַל גַּגּוֹ` (נחמיה ח:טז) | cognate | על הגג, *b gg* |
| 50 | i⸢d⸣ [. yd]⸢b⸣ḥ . mlk . l . prgl . ⸢ṣ⸣qrn . b . gg | בשעה שיזבח המלך לפַּרְגַּל־צַקְרָן בגג, | `וַיַּעֲשׂוּ לָהֶם סֻכּוֹת אִישׁ עַל גַּגּוֹ` (נחמיה ח:טז) | equivalent | לחג הסוכות בנחמיה ח: מושבות מענפים (51) על הגג, שבעה ימים (47). |
| 51 | a⸢r⸣[b]⸢ʿ⸣ . arbʿ . mṯbt . azmr . bh . š . š⸢r⸣[p] | ארבע (ו)ארבע מושבות זמורה בו: שה – שְׂרֵפָה; | `בַּסֻּכֹּת תֵּשְׁבוּ שִׁבְעַת יָמִים` (ויקרא כג:מב) | equivalent | המושבות (*mṯbt*, מן *yṯb* "לשבת") מקבילות לסוכות שבהן "תשבו": אותו שורש ישב, בפועל המקראי ובשם האוגריתי |
| 51 | a⸢r⸣[b]⸢ʿ⸣ . arbʿ . mṯbt . azmr . bh . š . š⸢r⸣[p] | ארבע (ו)ארבע מושבות זמורה בו: שה – שְׂרֵפָה; | `וַיִּכְרְתוּ מִשָּׁם זְמוֹרָה וְאֶשְׁכּוֹל עֲנָבִים אֶחָד` (במדבר יג:כג) | cognate | *azmr* = `זְמוֹרָה`, ענף הגפן |
| 51 | a⸢r⸣[b]⸢ʿ⸣ . arbʿ . mṯbt . azmr . bh . š . š⸢r⸣[p] | ארבע (ו)ארבע מושבות זמורה בו: שה – שְׂרֵפָה; | `וַעֲנַף עֵץ עָבֹת וְעַרְבֵי נָחַל` (ויקרא כג:מ) | equivalent | ענפים לחג. |
| 55 | b . ⸢b⸣[t] . w . km . iṯ y[šu . l….] ⸢š⸣mm . yd[h] | בבית. וכמו *יש* – [ישא …] שמים ידו. | `כִּי אֶשָּׂא אֶל שָׁמַיִם יָדִי` (דברים לב:מ) | cognate | אותו צירוף (*nšʾ … šmm yd*): נשיאת היד אל השמים, שם בשבועה, כאן בתפילה או בברכה בסוף הטקס. |

### Parallels index (KTU 1.87)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | [b y]⸢rḫ⸣ . ⸢r⸣išyn . b ym . ḥdṯ | ביֶרַח רֵאשׁ־הַיַּיִן, ביום החֹדֶשׁ: | `וּבְיוֹם הַחֹדֶשׁ יִפָּתֵחַ` (יחזקאל מו:א) | cognate | *b ym ḥdṯ* = `בְּיוֹם הַחֹדֶשׁ` [מקבילה: 1.41 1]. |
| 2 | [šmt]⸢r⸣ . uṯ{l}kl . l il . šlmm | [קטיפת] אשכול לאֵל – שְׁלָמִים. | `וַיִּכְרְתוּ מִשָּׁם זְמוֹרָה וְאֶשְׁכּוֹל עֲנָבִים אֶחָד` (במדבר יג:כג) | cognate | *uṯkl* = `אֶשְׁכּוֹל` (1.41:2). |
| 3 | b [ṯlṯt] . ʿšrt . yrtḥṣ . mlk | ב[שלושה]־עשר: יתרחץ המלך, | `נְקִי כַפַּיִם וּבַר-לֵבָב` (תהלים כד:ד) | cognate | `בַּר` (4) = *brr* [מקבילה: 1.119 5]. |
| 15 | w šlmm . ⸢d⸣[qtm . ilh . alp . w š] | ושְׁלָמִים: [שתי דַּקּוֹת; אִלָהוּ – בקר ושה;] | `וְאִם זֶבַח שְׁלָמִים קָרְבָּנוֹ` (ויקרא ג:א) | cognate | *šlmm* = `שְׁלָמִים` (1.39:4). |
| 22 | dbḥ šmn m⸢r⸣ [. šmn . rqḥ . nbt] | זבח שמן מור, [שמן רוֹקַח, נוֹפֶת,] | `שִׁשָּׁה חֳדָשִׁים בְּשֶׁמֶן הַמֹּר` (אסתר ב:יב) | cognate | *šmn mr* (1.41:20). |
| 25 | prs . qmḥ . mʿ[lt] | *פְּרָס* קמח; מעלות | `וְלֹא תַעֲלֶה בְמַעֲלֹת עַל מִזְבְּחִי` (שמות כ:כב) | divergence | *mʿlt mdbḥt* (25–26) "מעלות המזבחות" [מקבילה: 1.41 23]. |
| 48 | š dd šm⸢n⸣ [. gdlt . w . mlk] | שה, דּוּד שמן, [גְּדֵלָה; והמלך,] | `וְהִכָּה בַכִּיּוֹר אוֹ בַדּוּד אוֹ בַקַּלַּחַת` (שמואל א ב:יד) | cognate | *dd* = `דּוּד` (1.41:44). |
| 52 | yt . ʿrb šp⸢š⸣ [. w ḥl . mlk . w . b y] | …; בא שַׁפְּשׁ – [וחוֹל המלך. וביום] | `וּלְהַבְדִּיל בֵּין הַקֹּדֶשׁ וּבֵין הַחֹל` (ויקרא י:י) | cognate | *ḥl* = `חֹל` [מקבילה: 1.119 4]. |
| 55 | rt . yr[tḥṣ . m]⸢l⸣k . brr | [יתרחץ] המלך, בָּר. | `נְקִי כַפַּיִם וּבַר-לֵבָב` (תהלים כד:ד) | cognate | `בַּר` [מקבילה: 1.119 5]. |

### Parallels index (KTU 1.43)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3 | kb⸢kbm⸣ . {x} trmt . | כוכבים; תְּרוּמָה: | `וְיִקְחוּ לִי תְּרוּמָה` (שמות כה:ב) | cognate | *trmt* = `תְּרוּמָה`, אותה מלה של מנחות המקדש: ושם, כמו כאן, זהב, כסף וחומרי אריגה (שמות כה:ג–ד). |
| 4 | lbš [.] w ⸢k⸣tn . ušpġt | לבוש וכותונת, *אֻשְׁפַּגַּת*, | `וְעָשָׂה לוֹ כְּתֹנֶת פַּסִּים` (בראשית לז:ג) | cognate | *ktn* = `כְּתֹנֶת`, אותה מלה (שאולה, כנראה, מן האכדית *kitû* "פשתן"). |
| 7 | ṣin . šlm⸢m⸣ . šbʿ pamt | צאן – שְׁלָמִים, שבע פעמים | `וְאִם זֶבַח שְׁלָמִים קָרְבָּנוֹ` (ויקרא ג:א) | cognate | *šlmm* = `שְׁלָמִים`. |
| 12 | ṯql . ksp . ṭb . a⸢p⸣ [.] ⸢w np⸣[š] | שקל כסף טוב; אף ונפש | `וּזֲהַב הָאָרֶץ הַהִוא טוֹב` (בראשית ב:יב) | cognate | `טוֹב` של מתכת, "טהור, מזוקק": *ksp ṭb*. |
| 15 | ṯ⸢ql⸣ [. ksp] . ṭb . ap . w npš | שקל [כסף] טוב; אף ונפש | `וּזֲהַב הָאָרֶץ הַהִוא טוֹב` (בראשית ב:יב) | cognate | `טוֹב` של מתכת [מקבילה: 12]. |
| 17 | [w l ʿnt]m . l gṯrm . | [ולעֲנָתוֹת], לגַּתָּרִים: | `אֶת עֲנָתוֹת וְאֶת מִגְרָשֶׁהָ` (יהושע כא:יח) | cognate | `עֲנָתוֹת`, שם העיר בבנימין, הוא בדיוק הרבים של עֲנָת – "העֲנָתוֹת" של הלוח. |
| 19 | [š . alp . l g]⸢ṯ⸣rm . dkrm . | [שה, בקר ל]גַּתָּרִים – זכרים; | `אִם עֹלָה קָרְבָּנוֹ מִן הַבָּקָר זָכָר תָּמִים יַקְרִיבֶנּוּ` (ויקרא א:ג) | cognate | `זָכָר` כקורבן: לאלים הזכרים – בהמות זכרים. |
| 21 | [x x x x] ⸢l⸣ slm . | […] לַסּוּלָּם. | `וְהִנֵּה סֻלָּם מֻצָּב אַרְצָה` (בראשית כח:יב) | cognate | *slm* = `סֻלָּם`, המלה היחידה במקרא, כאן במקומה הרגיל: מדרגות של בית; אצל יעקב – מדרגות בין הארץ לשמים, שעליהן המלאכים "עולים ויורדים". |
| 24 | aṯr . ilm . ylk . pʿnm . | אחר האֵלִים ילך ברגליים, | `וַיְהִי כִּי צָעֲדוּ נֹשְׂאֵי אֲרוֹן יְהוָה שִׁשָּׁה צְעָדִים וַיִּזְבַּח שׁוֹר וּמְרִיא` (שמואל ב ו:יג) | equivalent | המלך בתהלוכה של העלאת האל אל עיר המלוכה, וקורבנות בדרך; שם דוד מכרכר לפני הארון, כאן המלך הולך ברגליו אחרי האלים. |

### Parallels index (KTU 1.46)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | [… b ym ḥd]ṯ . sl⸢ḫ⸣ . npš . ṯʿ ⸢w⸣ [ṯn] ⸢k⸣bdm | [… ביום החֹדֶשׁ]: *לַח* – נפש; הגשה, ו[שני] כבדים; | `וְאֶת הַיֹּתֶרֶת עַל הַכָּבֵד עַל הַכְּלָיוֹת יְסִירֶנָּה` (ויקרא ג:ד) | equivalent | הכבד כנתח של האל, כמו ב־1.39:2. |
| 7 | [dlt] gdlt . ṣpn . dqt . šrp . w šlmm | גְּדֵלָה; צָפוֹן – דַּקָּה. שְׂרֵפָה ושְׁלָמִים: | `וְאִם זֶבַח שְׁלָמִים קָרְבָּנוֹ` (ויקרא ג:א) | cognate | *šlmm* = `שְׁלָמִים` |
| 7 | [dlt] gdlt . ṣpn . dqt . šrp . w šlmm | גְּדֵלָה; צָפוֹן – דַּקָּה. שְׂרֵפָה ושְׁלָמִים: | `אִם עֹלָה קָרְבָּנוֹ מִן הַבָּקָר` (ויקרא א:ג) | equivalent | *šrp* מקביל ל`עֹלָה` (1.39:4). |
| 10 | [mlk . b ar]bʿt . ⸢ʿ⸣[š]⸢r⸣t . yrtḥṣ . mlk . brr | [המלך]. בארבעה־עשר: יתרחץ המלך, בָּר. | `נְקִי כַפַּיִם וּבַר-לֵבָב` (תהלים כד:ד) | cognate | *brr* = `בַּר` [מקבילה: 1.119 5]. |
| 11 | [b ym . ml]at . y⸢q⸣[ln] . ⸢ṯ⸣n . a⸢lpm⸣ . ⸢y⸣r⸢ḫ⸣ . . ʿšrt | [ביום המְּלֵאָה] ייפלו שני בקר (ל)יָרִחַ; משתה | `תִּקְעוּ בַחֹדֶשׁ שׁוֹפָר בַּכֵּסֶה לְיוֹם חַגֵּנוּ` (תהלים פא:ד) | equivalent | החודש (המולד) והכסה (הירח המלא) כשני ימי חג, כמו "יום החודש" (1) ו"יום המלאה" כאן |
| 11 | [b ym . ml]at . y⸢q⸣[ln] . ⸢ṯ⸣n . a⸢lpm⸣ . ⸢y⸣r⸢ḫ⸣ . . ʿšrt | [ביום המְּלֵאָה] ייפלו שני בקר (ל)יָרִחַ; משתה | `וּבַחֲמִשָּׁה עָשָׂר יוֹם לַחֹדֶשׁ הַזֶּה חַג הַמַּצּוֹת לַיהוָה` (ויקרא כג:ו) | equivalent | החג בירח המלא. |

### Parallels index (KTU 1.104)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | iršt | אֲרֶשֶׁת | `וַאֲרֶשֶׁת שְׂפָתָיו בַּל-מָנַעְתָּ סֶּלָה` (תהלים כא:ג) | cognate | *iršt* = `אֲרֶשֶׁת`, בקשה שהאל מקבל. |
| 7 | b ym ⸢ʿšr⸣ | ביום העשירי | `בַּחֹדֶשׁ הַשְּׁבִיעִי בֶּעָשׂוֹר לַחֹדֶשׁ` (ויקרא טז:כט) | equivalent | יום עשירי בחודש כיום טקס. |
| 16 | tpnn . npṣm . ḫ⸢m⸣[n]⸢h⸣ | *יַפְנוּ* בגדים (אל) חַמָּנוֹ; | `וְהִכְרַתִּי אֶת חַמָּנֵיכֶם` (ויקרא כו:ל) | cognate | *ḫmn* = `חַמָּן`, מקום פולחן קטן; במקרא, בין הבמות שהאל מאיים להשמיד. |

### Parallels index (KTU 1.105)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 15 | yrḫ . ḫyr . b ym ḥdṯ | יֶרַח חִיָּר, ביום החֹדֶשׁ: | `וּבְיוֹם הַחֹדֶשׁ יִפָּתֵחַ` (יחזקאל מו:א) | cognate | *b ym ḥdṯ* [מקבילה: 1.41 1]. |
| 18 | ʿrkm | *ערוכות*. | `וְשַׂמְתָּ אוֹתָם שְׁתַּיִם מַעֲרָכוֹת` (ויקרא כד:ו) | equivalent | לחם "ערוך" לפני האל, לחם המערכת. |
| 20 | tḥṣ . mlk brr | המלך, בָּר. | `נְקִי כַפַּיִם וּבַר-לֵבָב` (תהלים כד:ד) | cognate | `בַּר` [מקבילה: 1.119 5]. |
| 22 | nskt . ksp . w ḫrṣ ṯt ṯn šm l btbt | נֶסֶךְ כסף וזהב: שתיים; שני שֵׂיִים לבַּתְבַּת; | `הֵן כֻּלָּם אָוֶן אֶפֶס מַעֲשֵׂיהֶם; רוּחַ וָתֹהוּ נִסְכֵּיהֶם` (ישעיהו מא:כט) | cognate | `נֶסֶךְ` במובן "יציקה (של פסל)", כמו *nskt* "יציקת כסף וזהב". |
| 23 | alp . w š . šrp . alp šlmm | בקר ושה – שְׂרֵפָה; בקר – שְׁלָמִים | `וְאִם זֶבַח שְׁלָמִים קָרְבָּנוֹ` (ויקרא ג:א) | cognate | *šlmm* = `שְׁלָמִים` |
| 23 | alp . w š . šrp . alp šlmm | בקר ושה – שְׂרֵפָה; בקר – שְׁלָמִים | `אִם עֹלָה קָרְבָּנוֹ מִן הַבָּקָר` (ויקרא א:ג) | equivalent | *šrp* (1.39:4). |

### Parallels index (KTU 1.106)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | l ršp . ḥgb . ʿṣrm | לרֶשֶׁף־חָגָב – צפורים; | `וְאֶת הֶחָגָב לְמִינֵהוּ` (ויקרא יא:כב) | cognate | *ḥgb* = `חָגָב`. |
| 13 | ṣin . ḫmn⸢h⸣ . ⸢š⸣ . qdšh | צאן; (ל)חַמָּנוֹ – שה; (ל)קודשו, | `וְהִכְרַתִּי אֶת חַמָּנֵיכֶם` (ויקרא כו:ל) | cognate | *ḫmn* = `חַמָּן` [מקבילה: 1.104 16]. |
| 16 | šr . ta⸢r⸣ . l pn | שיר *תּוֹאַר* לפני | `וְאִישׁ תֹּאַר` (שמואל א טז:יח) | cognate | *tar* הוא `תּוֹאַר`, "יופי, הדר", ובאותו פסוק המשורר דוד, `יֹדֵעַ נַגֵּן`, שמובא לנגן לפני המלך. |
| 17 | mlk . ptḥ yd . mlk | המלך; (ב)פתח *יד* המלך: | `וַיִּקָּרֵא לָהּ יַד אַבְשָׁלוֹם` (שמואל ב יח:יח) | cognate | *yd* "מצבה" = `יָד`, מצבת זיכרון למלך (ושם נקראת גם `מַצֶּבֶת`). |
| 25 | tuṣl . šlḥmt . b ḫmš | תֵּאָצֵל הסעודה. בחמש | `וְאָצַלְתִּי מִן הָרוּחַ אֲשֶׁר עָלֶיךָ` (במדבר יא:יז) | cognate | *ʾṣl* = `אָצַל` "הפריש, לקח מן". |
| 27 | brr . w l ll {l}tʿ⸢r⸣[k] | בָּר. ובלילה *תיערך* | `תַּעֲרֹךְ לְפָנַי שֻׁלְחָן נֶגֶד צֹרְרָי` (תהלים כג:ה) | cognate | *ʿrk* = `עָרַךְ`, עריכת רהיט של סעודה. |
| 33 | w ḥl mlk | וחוֹל המלך. | `וּלְהַבְדִּיל בֵּין הַקֹּדֶשׁ וּבֵין הַחֹל` (ויקרא י:י) | cognate | *ḥl* = `חֹל` [מקבילה: 1.119 4]. |

### Parallels index (KTU 1.109)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2 | yrtḥṣ . mlk . ⸢b⸣[rr] | יתרחץ המלך, [בָּר]. | `נְקִי כַפַּיִם וּבַר-לֵבָב` (תהלים כד:ד) | cognate | `בַּר` [מקבילה: 1.119 5]. |
| 3 | b ym . mlat | ביום המְּלֵאָה | `תִּקְעוּ בַחֹדֶשׁ שׁוֹפָר בַּכֵּסֶה לְיוֹם חַגֵּנוּ` (תהלים פא:ד) | equivalent | יום הירח המלא כיום חג [מקבילה: 1.46 11]. |
| 8 | w kbd . w š . l šlm ⸢k⸣bd | וכָבֵד ושה לשָׁלֵם; כָּבֵד, | `וְאֶת הַיֹּתֶרֶת עַל הַכָּבֵד עַל הַכְּלָיוֹת יְסִירֶנָּה` (ויקרא ג:ד) | equivalent | המותניים (7) והכבד כחלקי האל, כמו ב־1.39:2. |
| 10 | dqt l ṣpn . šrp . w šlmm | דַּקָּה לצָפוֹן. שְׂרֵפָה ושְׁלָמִים, | `וְאִם זֶבַח שְׁלָמִים קָרְבָּנוֹ` (ויקרא ג:א) | cognate | *šlmm* = `שְׁלָמִים` |
| 10 | dqt l ṣpn . šrp . w šlmm | דַּקָּה לצָפוֹן. שְׂרֵפָה ושְׁלָמִים, | `אִם עֹלָה קָרְבָּנוֹ מִן הַבָּקָר` (ויקרא א:ג) | equivalent | *šrp* (1.39:4). |
| 19 | w b urbt . ilib š | ובאֲרוּבָּה: אֵל־אָב – שה; | `וַאֲרֻבֹּת הַשָּׁמַיִם נִפְתָּחוּ` (בראשית ז:יא) | cognate | *urbt* = `אֲרֻבָּה`, כאן מתקן במקדש (1.41:11). |
| 24 | w . šnpt . il š | וההנפה: אֵל – שה; | `וְהֵנַפְתָּ אֹתָם תְּנוּפָה לִפְנֵי יְהוָה` (שמות כט:כד) | cognate | *šnpt* = `תְּנוּפָה`, אותו שורש בבניין הגורם [מקבילה: 1.119 13]. |
| 30 | pamt ṯlṯm ⸢š⸣ l qẓ⸢r⸣t | שלושים פעמים; שה לַכִּירָה, | `תַּנּוּר וְכִירַיִם יֻתָּץ` (ויקרא יא:לה) | equivalent | `כִּירַיִם`, כלי האש; כאן הכלי עצמו מקבל שה. |

### Parallels index (KTU 1.111)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (KTU 1.112)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3 | ṯn ⸢š⸣m . ḫmnh . ⸢w⸣ ṯq⸢l⸣ | שני שֵׂיִים (ל)חַמָּנוֹ, ושקל | `וְהִכְרַתִּי אֶת חַמָּנֵיכֶם` (ויקרא כו:ל) | cognate | *ḫmn* = `חַמָּן` [מקבילה: 1.106 13]. |
| 9 | ʿ⸢r⸣b špš w ḥl mlk . | בא שַׁפְּשׁ – וחוֹל המלך. | `וּלְהַבְדִּיל בֵּין הַקֹּדֶשׁ וּבֵין הַחֹל` (ויקרא י:י) | cognate | *ḥl* = `חֹל` [מקבילה: 1.119 4]. |
| 13 | yn . l ⸢ʿ⸣ṯtrt ḫr . b ʿšt | יין לעַתְּתַרְת־חֻר. בעַשְׁתֵּי־ | `בְּיוֹם עַשְׁתֵּי עָשָׂר יוֹם` (במדבר ז:עב) | cognate | *b ʿšt ʿšrh* "ביום האחד־עשר", אותו מספר נדיר (`עַשְׁתֵּי` ולא `אַחַד`), ושם כמו כאן יום של קורבנות במניין ימים. |
| 22 | ⸢š⸣rh . šn⸢p⸣t . il š b⸢ʿl⸣ ṣ | עשר: הנפה: אֵל – שה; בעל צָפוֹן | `וְהֵנַפְתָּ אֹתָם תְּנוּפָה לִפְנֵי יְהוָה` (שמות כט:כד) | cognate | *šnpt* = `תְּנוּפָה` [מקבילה: 1.109 24]. |

### Parallels index (KTU 1.115)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5 | w tr . l qlḥ | ותּוֹר לקַלְח; | `וְהִקְרִיב מִן הַתֹּרִים אוֹ מִן בְּנֵי הַיּוֹנָה אֶת קָרְבָּנוֹ` (ויקרא א:יד) | cognate | *tr* = `תּוֹר`, אותה ציפור כקורבן. |
| 6 | w š ḥl⸢l⸣ . ydm | ושה – חילול הידיים | `לֹא יִטַּמָּא בַּעַל בְּעַמָּיו לְהֵחַלּוֹ` (ויקרא כא:ד) | cognate | השורש חלל "יצא מן הקדושה", כמו *ḥll* ו־*ḥl* "חול" (1.119:4). |
| 9 | š l il bt . šlmm | שה לאֵל־הבית – שְׁלָמִים; | `וְאִם זֶבַח שְׁלָמִים קָרְבָּנוֹ` (ויקרא ג:א) | cognate | *šlmm* = `שְׁלָמִים`: הזבח שחלקו נאכל (10). |
| 11 | w l bbt šqym | ולבִּבִּת – המשקים; | `חָטְאוּ מַשְׁקֵה מֶלֶךְ מִצְרַיִם וְהָאֹפֶה` (בראשית מ:א) | cognate | *šqy* = `מַשְׁקֶה`, שר המשקים של המלך. |

### Parallels index (KTU 1.130)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 8 | w ⸢šl⸣[mm] | ושְׁלָמִים. | `וְאִם זֶבַח שְׁלָמִים קָרְבָּנוֹ` (ויקרא ג:א) | cognate | *šlmm* = `שְׁלָמִים`. |

### Parallels index (KTU 1.132)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2 | trbd . ʿrš [.]pd | תְּרוּבַּד ערש פִּדְרַי | `מַרְבַדִּים רָבַדְתִּי עַרְשִׂי` (משלי ז:טז) | cognate | אותו פועל ואותו שם עצם, *rbd ʿrš* = `רָבַד עֶרֶשׂ`: הצעת המיטה בבדים; שם – מיטת האשה הזרה, כאן – מיטת האלה. |
| 25 | pn ll . tnʿr | לפני הלילה תְּנוֹעַר | `גַּם חָצְנִי נָעַרְתִּי` (נחמיה ה:יג) | cognate | *nʿr* = `נָעַר` "ניער (בגד)". |
| 28 | w ḥl ml⸢k⸣ | וחוֹל המלך. | `וּלְהַבְדִּיל בֵּין הַקֹּדֶשׁ וּבֵין הַחֹל` (ויקרא י:י) | cognate | *ḥl* = `חֹל` [מקבילה: 1.119 4]. |

### Parallels index (KTU 1.162)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4 | šrp . w šlmm | שְׂרֵפָה ושְׁלָמִים; | `וְאִם זֶבַח שְׁלָמִים קָרְבָּנוֹ` (ויקרא ג:א) | cognate | *šlmm* = `שְׁלָמִים` |
| 4 | šrp . w šlmm | שְׂרֵפָה ושְׁלָמִים; | `אִם עֹלָה קָרְבָּנוֹ מִן הַבָּקָר` (ויקרא א:ג) | equivalent | *šrp* (1.39:4). |
| 22 | mlsm mrkbt | *מרוצים*, מרכבות; | `וַיַּרְכֵּב אֹתוֹ בְּמִרְכֶּבֶת הַמִּשְׁנֶה אֲשֶׁר לוֹ` (בראשית מא:מג) | cognate | *mrkbt* = `מֶרְכָּבָה`. |

### Parallels index (KTU 1.164)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1 | id . ydbḥ . mlk b ḫmn | בשעה שיזבח המלך בחַמָּן, | `וְהִכְרַתִּי אֶת חַמָּנֵיכֶם` (ויקרא כו:ל) | cognate | *ḫmn* = `חַמָּן` [מקבילה: 1.106 13]. |
| 2 | [xx]⸢ś⸣[x] . w šinm . l yšt | […]…; ו*סְאוֹנִים* – לא ישית. | `כִּי כָל סְאוֹן סֹאֵן בְּרַעַשׁ` (ישעיהו ט:ד) | cognate | *šin* = `סְאוֹן`, הנעל (של חייל) |
| 2 | [xx]⸢ś⸣[x] . w šinm . l yšt | […]…; ו*סְאוֹנִים* – לא ישית. | `שַׁל נְעָלֶיךָ מֵעַל רַגְלֶיךָ` (שמות ג:ה) | equivalent | יחף במקום קדוש, אם *l* היא שלילה. |
| 6 | šrp . l ilib . w šl⸢mm⸣ | שְׂרֵפָה לאֵל־אָב, ושְׁלָמִים | `וְאִם זֶבַח שְׁלָמִים קָרְבָּנוֹ` (ויקרא ג:א) | cognate | *šlmm* = `שְׁלָמִים`. |

### Parallels index (KTU 1.168)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 12 | w šlmm | ושְׁלָמִים, | `וְאִם זֶבַח שְׁלָמִים קָרְבָּנוֹ` (ויקרא ג:א) | cognate | *šlmm* = `שְׁלָמִים`. |

### Parallels index (KTU 1.173)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 17 | […] ṯʿh . w ḥl | […] הגשתו – וחוֹל. | `וּלְהַבְדִּיל בֵּין הַקֹּדֶשׁ וּבֵין הַחֹל` (ויקרא י:י) | cognate | *ḥl* = `חֹל` [מקבילה: 1.119 4]. |

### Parallels index (KTU 1.175)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2 | […] mrrt . alp . ⸢ti⸣ | […] מְרוֹרַת בקר; … | `יִשְׁפֹּךְ לָאָרֶץ מְרֵרָתִי` (איוב טז:יג) | cognate | *mrrt* = `מְרֵרָה` / `מְרֹרָה`, המרה. |
| 6 | […] ⸢w⸣ ḥmṣ . w mlḥt | […] וחומץ ומלח; | `חֹמֶץ יַיִן וְחֹמֶץ שֵׁכָר לֹא יִשְׁתֶּה` (במדבר ו:ג) | cognate | *ḥmṣ* = `חֹמֶץ`. |
| 7 | [y]⸢ḥr⸣kn . w yšḥmm | יחרכו ויחממו, | `לֹא-יַחֲרֹךְ רְמִיָּה צֵידוֹ` (משלי יב:כז) | cognate | *ḥrk* = `חָרַךְ`, צליית הבשר. |

### Parallels index (KTU 1.90)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5 | w . ḥẓ [.] ⸢a⸣lp | וחֵץ; בקר | `שָׁמָּה שִׁבַּר רִשְׁפֵי-קָשֶׁת` (תהלים עו:ד) | cognate | רשף והקשת: "רשפי קשת" הם החיצים; כאן רשף מקבל חץ. |

### Parallels index (KTU 1.91)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 11 | k . tʿrbn . ršpm . bt . mlk | כאשר ייכנסו הָרְשָׁפִים (ל)בית המלך; | `וּמִקְנֵיהֶם לָרְשָׁפִים` (תהלים עח:מח) | cognate | `רְשָׁפִים` ברבים, שם כמכה (מגפה, ברק); כאן – האל רשף בצורותיו הרבות, כקבוצה. |
