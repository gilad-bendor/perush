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
| 29 | u l p . ḫry . u l p . ḫ⸢t⸣y . u l p . alty . u l [p . ġbr….] ⸢u⸣ l p | או לפי החֻרִּי, או לפי החִתִּי, או לפי האַלַתִּי, או ל[פי הגִּבְרִי, …] או לפי | `וְאֶת הַחִתִּי וְאֶת הַפְּרִזִּי וְאֶת הָרְפָאִים` (בראשית טו:כ); `וְאֶת הַחֹרִי בְּהַרְרָם שֵׂעִיר` (בראשית יד:ו); `וּבְנֵי יָוָן אֱלִישָׁה` (בראשית י:ד) | cognate | `הַחִתִּי` ברשימת עמי הארץ; [cognate?]  – `הַחֹרִי`, אם הם החורים (זיהוי שנוי במחלוקת); [cognate?]  – `אֱלִישָׁה`, שרבים מזהים עם אַלַשִׁיָה (קפריסין). |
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
| 25 | b⸢ʿ⸣l . mtk . mlkm . rišyt | בעל, *הַתָּכָה* (ל)מלכים – ראשית. | — | cognate | `רֵאשִׁית` – *rišyt* "ראשית" (בראשית א:א); כאן "מן המובחר". |
| 26 | k gr ʿz . ṯġ⸢r⸣km . ⸢q⸣rd | כי יתגרה עַז (ב)שעריכם, לוחם | `אַל תִּתְגָּרוּ בָם` (דברים ב:ה) | cognate | `הִתְגָּרָה` "התקיף, התגרה במלחמה", אותו שורש |
| 26 | k gr ʿz . ṯġ⸢r⸣km . ⸢q⸣rd | כי יתגרה עַז (ב)שעריכם, לוחם | `כִּי תִקְרַב אֶל עִיר לְהִלָּחֵם עָלֶיהָ` (דברים כ:י) | equivalent |  |
| 27 | ḥmytkm . ⸢ʿn⸣km . l . ⸢bʿ⸣l tšun | (ב)חומותיכם – את עיניכם אל בעל תשאו: | `אֶשָּׂא עֵינַי אֶל-הֶהָרִים מֵאַיִן יָבֹא עֶזְרִי` (תהלים קכא:א) | cognate | אותו ביטוי (*nšʾ ʿnm l*), נשיאת עיניים אל האל לעזרה. |
| 28 | y bʿ⸢l⸣m . ⸢al⸣ . ⸢t⸣dy ⸢ʿz l ṯġ⸣rn | הוֹ בעל, אָנָּא, השלך עַז משערנו, | `יַעַנְךָ יְהוָה בְּיוֹם צָרָה יְשַׂגֶּבְךָ שֵׁם אֱלֹהֵי יַעֲקֹב` (תהלים כ:ב) | equivalent | תפילה לאל ביום מצוקה מלחמתית |
| 28 | y bʿ⸢l⸣m . ⸢al⸣ . ⸢t⸣dy ⸢ʿz l ṯġ⸣rn | הוֹ בעל, אָנָּא, השלך עַז משערנו, | `כִּי-יְדַבְּרוּ אֶת-אוֹיְבִים בַּשָּׁעַר` (תהלים קכז:ה) | cognate | האויב בשער. |
| 30 | b⸢ʿ⸣l . n⸢šq⸣dš . mḏr b⸢ʿ⸣l | בעל, נקדיש; נדר, הוֹ בעל, | `וַיִּדַּר יִפְתָּח נֶדֶר לַיהוָה וַיֹּאמַר אִם נָתוֹן תִּתֵּן אֶת בְּנֵי עַמּוֹן בְּיָדִי` (שופטים יא:ל) | cognate | נדר בשעת מלחמה, תמורת ניצחון. |
| 31 | nmlu . ⸢d⸣kr bʿ⸢l⸣ . n⸢š⸣[q]⸢dš⸣ | נְמַלֵּא; זָכָר, הוֹ בעל, נקדיש; | `וַיִּקַּח אֶת בְּנוֹ הַבְּכוֹר אֲשֶׁר יִמְלֹךְ תַּחְתָּיו וַיַּעֲלֵהוּ עֹלָה עַל הַחֹמָה` (מלכים ב ג:כז) | divergence | מישע מלך מואב מקריב את בכורו על החומה בשעת מצור; כאן "זכר" (*ḏkr*, בהמה), לא "בכור" (ראו ההערות) |
| 31 | nmlu . ⸢d⸣kr bʿ⸢l⸣ . n⸢š⸣[q]⸢dš⸣ | נְמַלֵּא; זָכָר, הוֹ בעל, נקדיש; | `אִם עֹלָה קָרְבָּנוֹ מִן הַבָּקָר זָכָר תָּמִים יַקְרִיבֶנּוּ` (ויקרא א:ג) | cognate | `זָכָר` כקורבן. |
| 32 | ḥt⸢p⸣ bʿ⸢l⸣ . ⸢n⸣mlu . ⸢ʿšr⸣t . ⸢bʿl⸣ . ⸢n⸣[ʿ] | *חֶתֶף*, הוֹ בעל, נְמַלֵּא; *מעשר*, הוֹ בעל, *נְעַשֵּׂר*; | `וְכֹל אֲשֶׁר תִּתֶּן לִי עַשֵּׂר אֲעַשְּׂרֶנּוּ לָךְ` (בראשית כח:כב) | cognate | נדר יעקב: "עשר אעשרנו" – אותו מושא פנימי (*ʿšrt … nʿšr*), בסוף נדר. |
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
