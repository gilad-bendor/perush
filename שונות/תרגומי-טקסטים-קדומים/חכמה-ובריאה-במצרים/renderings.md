# The Egyptian corpus – shared renderings (`חכמה-ובריאה-במצרים/`)

Binding for every text of the corpus (guidelines §6.6). Set by the coordinator of Round 4 run 3 on 2026-10-23,
**before the first line**, from the base texts themselves (AED-TEI) and the earlier corpora's precedents; translators
propose changes in their `project.md` ("Proposals"), and the coordinator merges them into §10 (numbered by translator).
Checked by `egypt_tools.py verify` (§5–§7) and `egypt_tools.py selftest` (§9).

The ruling principle (guidelines §6.4), restated for a non-Semitic language: Egyptian is not Semitic, so **cognates are
rare**. The real lexical contacts with Hebrew are **loanwords** (Egyptian words that entered Hebrew: `תֵּבָה`, `יְאֹר`,
`סוּף`, `אָחוּ`, `אֵיפָה`, `שֵׁשׁ`, `חַרְטֹם`, `פַּרְעֹה`, `טַבַּעַת`, `חוֹתָם`, `שִׁטָּה`, `קֶסֶת`, `קוֹף`), a few shared Afroasiatic
roots, and **calques and borrowed sayings** (Amenemope ↔ Proverbs 22:17–24:22). So: (1) choose the Hebrew by meaning,
as if the Bible did not exist; (2) a loanword is used **only** for its Egyptian source word, and tagged [cognate];
(3) the vocabulary of the Bible passages we compare (Gen 1–2, 6–9; Prov 22–24; Lev 19; Deut 19, 25, 27) is reserved
(§5), so that the apparatus, not the translation, shows the parallels.

## 1. The texts (KEYs; `egypt_tools.py units`)

| KEY | Text | Base (AED-TEI file, or our transcription) | Lines (labels) | Project |
|---|---|---|---|---|
| AM | The Instruction of Amenemope, pBM EA 10474 recto | `AED-TEI/Amenemope--pBM-EA-10474/` (TLA ed. P. Dils) | 551 (page.line `1.1`–`28.1`) | `1-מוסר-אמנמופה/` |
| MK | The Instruction for Merikare, E 130–138 | `AED-TEI/Merikare--pPetersburg-1116A/` (verso) | 9 (`E130`–`E138`) | `2-בריאה-במצרים/` |
| MT | The Memphite Theology (the Shabaka Stone, BM EA 498) | `El-Hawary-2010--…/memphite-transliteration.tsv` (our transcription of El Hawary 2010) | El Hawary's lines (`1a`…`64`) | `2-בריאה-במצרים/` |
| PT571 | Pyramid Text 571 (Pepi I, west wall) | `AED-TEI/PT-571--West-wall/` | 4 (`P/V/W.34`–`37`) | `2-בריאה-במצרים/` |
| PT486 | Pyramid Text 486 (Pepi I, antechamber west wall) | `AED-TEI/PT-486--West-wall/` | 3 (`P/A/W.58`–`60`) | `2-בריאה-במצרים/` |
| PT527 | Pyramid Text 527 (Merenre) | `AED-TEI/PT-527--West-wall/` | 4 (`M/C.med/W.84`–`87`) | `2-בריאה-במצרים/` |
| PT600 | Pyramid Text 600 (Pepi II) | `AED-TEI/PT-600--East-wall/` | 7 (`N/F/E.inf.17`–`23`) | `2-בריאה-במצרים/` |
| HC | The Book of the Heavenly Cow, KV 17 (Seti I) | `AED-TEI/Heavenly-Cow--KV17-Seti-I/` | 95 (columns `1`–`95`) | `3-ספר-הפרה-השמימית/` |

The other witnesses (`egypt_tools.py data KEY --wit`): five fragmentary Amenemope copies (tablets and ostraca, 21st
dynasty – **older** than the papyrus: their variants go in the apparatus); Merikare pMoscow 4658 and pCarlsberg VI;
the Heavenly Cow on Tutankhamun's first shrine (the oldest copy, c. 1325 BCE) and in Ramesses VI's tomb (KV 9).

**Amenemope's `/`:** where the TLA analysed one written word **or a stretch of several words** in two ways, AED puts a
`<gap/>` between the two analyses; the corpus tool prints it as ` / ` (no text is lost there). Translate the stretch once
(the other analysis in the פירוק). Until 2026-10-23 the tool caught only a gap between two similar single words, and printed
the multi-word ones as `[…]` (§10.6). The real losses are only the line-end gaps of 27.17, 27.18 and 28.1.

## 2. The transliteration convention (the Hebrew apparatus)

### 2.1 The base text's marks (AED / Leiden)
`[x]` lost, restored by the editor · `(x)` not written (a defective writing), supplied · `⟨x⟩` omitted by the scribe,
supplied · `{x}` written by the scribe, superfluous · `⸢x⸣` damaged · `x?` reading uncertain · `[…]` lost · `,` and `.`
inside a word: the TLA's segmentation (`ḥꜣ,t` "front", `.pl` plural, `.du` dual, `.t` feminine) · `=f` suffix pronoun ·
`i̯` a weak radical not written · `ṱ` a feminine `t` before a suffix · `~` a group-writing (syllabic) spelling of a
foreign or Late word. The Hebrew follows the brackets: `[ ]` in the source = `[ ]` in the Hebrew; `( )` / `⟨ ⟩` of the
source are **not** carried into the Hebrew (the word is read whole); `{ }` is left out of the Hebrew; the damage mark
`⸢ ⸣` is **not** carried into the Hebrew either (the word is read as written; a reading in doubt takes `?`) – in every
file, the fifth-day dossier's WC excerpt included (the lead, 2026-11-02, §11.14). Partial restorations: a restored
sign, ending or suffix → no bracket; the body of the word written → no bracket; a word half or mostly restored → the
whole Hebrew word in `[ ]`; a wholly restored article `pꜣ` before a written noun → `[ה]`.

### 2.2 Egyptian words and names in Hebrew letters
For names (and for an Egyptian word quoted in a Hebrew note): `ꜣ` → א · `j`, `y` → י (word-initial `j` → א) · `ꜥ` → ע ·
`w` → ו · `b` → ב · `p` → פ · `f` → פ · `m` → מ · `n` → נ · `r` → ר · `h` → ה · `ḥ` → ח · `ḫ` → ח · `ẖ` → ח · `z`, `s` → ס ·
`š` → שׁ · `q` → ק · `k` → כ · `g` → ג · `t` → ת · `ṯ` → צ׳ · `d` → ד · `ḏ` → ג׳. Vowels: the conventional Egyptological
ones (the script writes none), or the Greek / Coptic form where it is the familiar one. **Familiar names keep their
familiar Hebrew form** (§3: `אוֹסִירִיס`, `אִיסִיס`, `חוֹרוּס`). In running notes write the transliteration in Latin
letters in backticks (`` `snk n mw` ``), as the dossier did.

## 3. Names

### 3.1 Gods (never assimilated to a biblical name; guidelines §6.4)
| Egyptian | Hebrew (ours) | Notes |
|---|---|---|
| Rꜥ (Re) | `רַא` ★ | **not** `רַע` (= "evil"; Amenemope speaks of evil on every page); first occurrence per file: note "רע/רא, אל השמש". Always vocalized. |
| Jtmw / Tm (Atum) | `אָתוּם` | "the complete / not-yet-being one" (Jtm ~ tm "complete; not be") |
| Ḫprj (Khepri) | `חֶפְּרִי` | ~ ḫpr "come into being" (the pun is noted) |
| Ptḥ (Ptah) | `פְּתָח` ★ | unvocalized `פתח` = "open"; always vocalized |
| Tꜣ-ṯnn (Tatenen) | `תָּא־טֶנֶן` | "the risen land" |
| Nwn (Nun) | `נוּן` ★ | the primeval water (Gen 1:2 `תְּהוֹם` in the apparatus only); `נוּן` is also Joshua's father: always vocalized |
| Šw (Shu) | `שׁוּ` ★ | the air; Tfnwt (Tefnut) `תֶּפְנוּת` |
| Gb (Geb) | `גֶּבּ` ★ | unvocalized `גב` = "back" |
| Nwt (Nut) | `נוּת` ★ | the sky goddess |
| Wsjr (Osiris) | `אוֹסִירִיס` | Wn-nfr (Onnophris) `וֶנֶּפֶר` |
| Ꜣst (Isis) | `אִיסִיס` | |
| Ḥrw (Horus) | `חוֹרוּס` | |
| Stš (Seth) | `סֵת` ★ | **never** `שֵׁת` (Gen 4:25) |
| Nb.t-ḥw.t (Nephthys) | `נֶפְתִּיס` | |
| Ḥw.t-Ḥr (Hathor) | `חַתְחוֹר` | "house of Horus" |
| Sḫm.t (Sekhmet) | `סֶחְמֶת` | "the powerful one" |
| Ḏḥwtj (Thoth) | `תְּחוּת` | Hebrew usage; the Egyptian `ג׳חוּתִי` in a note |
| Ḫnmw (Khnum) | `חְנוּם` | the potter god |
| Jmn (Amun) | `אָמוֹן` | the Bible's form for the same god (Jer 46:25 `אָמוֹן מִנֹּא`; Nah 3:8 `נֹא אָמוֹן`): [equivalent] noted; the king of Judah `אָמוֹן` is another matter |
| Mnw (Min) | `מִין` ★ | unvocalized `מין` = "kind" (Gen 1:21 `לְמִינֵהֶם`): always vocalized |
| Jtn (the Aten, the sun disk; Amenemope's `pꜣ Jdn`) | `אָטוֹן` | Hebrew usage; not `אתון` ("she-ass") |
| Šꜣy and Rnn.t (Fate and Fortune) | `שַׁאי` ★ and `רֶנֶנֶת` | `שי` = "gift" |
| Mꜣꜥ.t (Maat, the goddess) | `מַאַת` ★ | the concept: `אֱמֶת` (§4.1) |
| Ḥkꜣ (Heka, magic) | `חֶקָא` (the god) / `קְסָמִים` (the power; the dossier's E135) | |
| Ꜥꜣpp (Apophis) | `אַפּוֹפִּיס` | the Egyptian `עַאפֶּפּ` in a note |
| Nb-r-ḏr ("the Lord to the Limit", "the Lord of All") | `אֲדוֹן הַכֹּל` | an epithet, translated |
| Ḥꜥpj (the Inundation) | `חַעְפִּי` | |
| Wꜣḏ.t / Nḫb.t (the Two Ladies) | `וָאגֶ׳ת` / `נֶחְבֶּת` | |
| Ḥw / Sjꜣ (Utterance / Perception) | `חוּ` / `סִיא` | (Memphite Theology, the Cow) |

### 3.2 Places and peoples
| Egyptian | Hebrew | Notes |
|---|---|---|
| Km.t ("the Black Land") | `כֵּמֶת` | note at first occurrence: Egypt = `מִצְרַיִם`; Egypt's own name is kept |
| Tꜣ-mrj | `תָּא־מֶרִי` | another name of Egypt |
| Jwnw (Heliopolis) | `אוֹן` ★ | the Bible's form (Gen 41:45): [equivalent]; unvocalized `און` = "strength, iniquity" |
| Mn-nfr / Jnb-ḥḏ (Memphis) | `מֹף` ★ | the Bible's form (Hos 9:6; `נֹף` Isa 19:13); "the White Wall" `הַחוֹמָה הַלְּבָנָה` |
| Wꜣs.t (Thebes) / Njw.t "the City" | `וָאסֶת` / `נֹא` | `נֹא` (Nah 3:8) only for Njw.t |
| Jpw (Akhmim, Panopolis) | `אִפּוּ` | Amenemope's home |
| Tnj (This) / Ṯꜣ-wr (the Thinite nome) | `תְּנִי` / `צָ׳א־וֶר` | |
| ꜣbḏw (Abydos) | `אַבְּגֶ׳ו` | the Greek `אַבִּידוֹס` in a note |
| Snw.t (Senut) | `סֶנוּת` | |
| Ḫmnw (Hermopolis) | `חֶמְנוּ` | |
| Dwꜣ.t (the netherworld) | `הַדּוּאַת` | transliterated; `שְׁאוֹל` never |

### 3.3 Persons (Amenemope's prologue)
Jmn-m-jp.t (Amenemope) `אֲמֶנֶמוֹפֶּה` ("Amun is in Opet"; Hebrew forms in use: אמנמופה, אמנמאופה) · Kꜣ-nḫt (his
father Kanakht) `כָּא־נַחְט` · Ḥr-m-mꜣꜥ-ḫrw (his son Hor-em-maakheru) `חוֹר־אֶם־מָאעַ־חֶרוּ` · Tꜣ-wsr.t (the son's
mother) `תָּא־וֹסֶרֶת` · Sn.w (the copyist Senu, 28.1) `סֶנוּ` · Merikare `מֶרִיכָּרֶע` (the dossier's form, kept: here
`ע` is the Egyptian `ꜥ` of Rꜥ, inside the name) · Shabaka `שַׁבַּכָּה` · Pepi `פֶּפִּי` · Merenre `מֶרֶנְרַא` · Seti `סֵתִי`.

## 3a. Grammar mapping (Egyptian → Hebrew)
Draft from the form, not from the German. The TLA's morphology (`data`) names the form; check it.

**Middle Egyptian** (Merikare, the Cow, the Pyramid Texts; Amenemope's archaizing passages):
- `sḏm.n=f` (past / perfect) → Hebrew past (`עָשָׂה`). In a relative form ("which he made") → `אֲשֶׁר עָשָׂה`.
- `sḏm=f` (the "aorist" / prospective / circumstantial – the TLA labels it `suffixConjugation`) → by context:
  general present (`זוֹרֵחַ הוּא`), future or wish (`יִחְיֶה`, `יְהִי`), purpose after a main clause (`כְּדֵי שֶׁ…` or a bare
  future: `עָשָׂה רוּחַ – יִחְיוּ`). Say in the parse which reading you chose.
- `sḏm.jn=f`, `ꜥḥꜥ.n sḏm.n=f`, `wn.jn=f ḥr sḏm` (narrative "then") → `אָז` / `וְאָז` + past; **no vav-consecutive**.
- the stative ("old perfective", TLA `pseudoParticiple`) → adjective, participle or nominal clause, keeping its
  resultative force (`שׁוֹכֵב הוּא`, `זָקֵן`; "his bones are silver" `עַצְמוֹתָיו כֶּסֶף`).
- `jw=f ḥr sḏm` / `sw ḥr sḏm` (progressive) → participle (`וְהוּא שׁוֹמֵעַ`).
- participles → `הַ…` / `אֲשֶׁר …`; the passive `sḏm.tw=f` → passive or impersonal (`נַעֲשָׂה`, `עָשׂוּ`).
- `n sḏm.t=f` "he has **not yet** heard" / "before he heard" → `טֶרֶם` (§6.5: the Pyramid Texts' "not yet").
- `n sḏm=f` "he did not hear / cannot hear" and `n sḏm.n=f` "he cannot hear / has not heard": parse them; never guess.
- `nn` + infinitive / noun → `אֵין`; `jmi̯=k sḏm` / `m sḏm` (prohibitive) → `אַל` + future.
- the non-verbal sentences (`X pw`, "it is X"; `jnk X` "I am X") → nominal sentences (`צְלָמָיו הֵם`, `אֲנִי X`).
- `jn X sḏm` (cleft: "it is X who hears") → `X הוּא הַשּׁוֹמֵעַ`.

**Late Egyptian** (Amenemope's main idiom; the Cow's later forms):
- `m-jri̯ sḏm` (the negative imperative) → `אַל` + future (`אַל תָּזִיז`, §6.2); the conjunctive `mtw=k sḏm` that follows
  continues the mood: after `m-jri̯` it is **also prohibited** → `וְאַל` + future, or `וְ…` when the sense is "and so";
  after an imperative → `וְ` + imperative / future.
- the First Present `sw ḥr sḏm`, `tw=k ḥr sḏm` → participle (`הוּא מְדַבֵּר`); with a stative → adjective.
- the Third Future `jw=f r sḏm` → future; the negative future `bn sḏm=f` → `לֹא` + future.
- the negative aorist `bw jri̯=f sḏm` "he does not (ever) hear" → `אֵינֶנּוּ שׁוֹמֵעַ` / `לֹא יִשְׁמַע לְעוֹלָם`?? – no
  `עוֹלָם` (§5): `אֵין הוּא שׁוֹמֵעַ` / `לֹא יִשְׁמַע לְעֵת מִן הָעִתִּים`; habitual `ḫr sḏm=f` → `וְאָז` / `וַהֲרֵי` + present.
- the "second tense" `j:jri̯=k sḏm` (emphasizing an adverb) → render the emphasis on the adverb (`בְּזְהִירוּת עֲשֵׂה`) or
  a plain imperative where Amenemope uses it as an exhortation (`j:jri̯=k sjꜣꜣ` "beware" `הִזָּהֵר`).
- `jr X` (topicalization "as for X") → `הִנֵּה X` (§10.1.6; `אֲשֶׁר לְ־X` only where it reads well); the circumstantial `jw` → `כְּשֶׁ…` / `וְ…` / a participle.
- the definite article `pꜣ`, `tꜣ`, `nꜣ` → `הַ־`; the possessive article `pꜣy=f` → the suffix (`בֵּיתוֹ`).
- the Late Egyptian `ḥr` before a verb (written or not, `(ḥr)`) is the First Present: participle.

**Particles and connectives** (fixed): `ptr` "look" → `רְאֵה`; `ḫr-rʾ-ꜥ` → `וּבְכֵן`; `jst` → `וַהֲרֵי`; `m-ḏr` "when"
→ `כַּאֲשֶׁר`; `r-ḏd` (quoting) → `לֵאמֹר`; `ḏd=f` "he says" → `אוֹמֵר הוּא`; `j` (vocative) → `הוֹ`; `mj` "like" → `כְּ`,
`mj` "come!" → `בּוֹא`.

## 4. Key terms (one Hebrew per lemma; echo tags; first come the Bible-sensitive ones)

### 4.1 God, truth, the person
| Egyptian (TLA lemma) | Hebrew | Not | Why / tag |
|---|---|---|---|
| nṯr, pꜣ nṯr (90260) | `הָאֵל` (`אֵל`); pl. `אֵלִים` ★ | `אֱלֹהִים`, `יהוה` | the dossier's E130. Amenemope's "the god" is God in general (Proverbs' `יְהוָה` in the apparatus: [equivalent]) |
| mꜣꜥ.t (66620) | `אֱמֶת` | `צֶדֶק`, `מִשְׁפָּט`, `יֹשֶׁר` | "truth, order, right": one Hebrew word (the goddess `מַאַת`) |
| mꜣꜥ (adj.) "true" | `אֲמִתִּי` / `בֶּאֱמֶת` | | gr mꜣꜥ = `הַשּׁוֹתֵק הָאֲמִתִּי` (§6.4) |
| mꜣꜥ-ḫrw "true of voice" (of the dead) | `אֲמִתִּי־הַקּוֹל` | `צַדִּיק`, `זַכַּאי` | literal; note: "vindicated (at the judgement), the late" |
| jsf.t | `עָוֶל` | `רֶשַׁע` | Lev 19:35 `עָוֶל` [equivalent] |
| ꜥḏꜣ "false" | `שֶׁקֶר` | | md.t n ꜥḏꜣ `דִּבְרֵי שֶׁקֶר`; `n-ꜥḏꜣ` "falsely" `בְּשֶׁקֶר` |
| bw.t "abomination" | `תּוֹעֵבָה` | | [equivalent] Prov 6:16, 11:1, 20:10, 23; Deut 25:16 `כִּי תוֹעֲבַת יְהוָה אֱלֹהֶיךָ` – `tꜣ bw.t n pꜣ nṯr` = `תּוֹעֲבַת הָאֵל` (§6.6) |
| jb (heart) | `לֵב` | | one Hebrew per lemma: |
| ḥꜣ.tj (heart) | `לֵבָב` | | … the two Egyptian hearts take the two Hebrew ones (both biblical) |
| ẖ.t (belly, body) | `בֶּטֶן` | `קֶרֶב` | Prov 22:18 `בְּבִטְנֶךָ` [equivalent] (Amen. 3.13 "the casket of your belly") |
| ḥꜥ.w (body, limbs) | `גּוּף` | | the dossier's E131 `מִגּוּפוֹ` |
| ns (tongue) / rʾ (mouth) / sp.t (lip) | `לָשׁוֹן` / `פֶּה` / `שָׂפָה` | | |
| ꜥnḫ.wj (ears) | `אָזְנַיִם` | | `jmm ꜥnḫ.wj=k` = `תֵּן אָזְנֶיךָ` – **not** `הַט אָזְנְךָ` (Prov 22:17: [divergence] "give" / "incline") |
| fnḏ (nose) | `אַף` | | Gen 2:7 `בְּאַפָּיו` [equivalent] (the dossier's E131 `אַפֵּיהֶם`) |
| ṯꜣw (breath, wind, air) | `רוּחַ` | `נְשָׁמָה` | the dossier's E130; Gen 2:7 `נִשְׁמַת חַיִּים` [equivalent], Gen 1:2 `רוּחַ` |
| ꜥnḫ (life, to live) | `חַיִּים`, `חַי` | | `pꜣ ꜥnḫ` "life" (Amen.) `הַחַיִּים`; `wḏꜣ` "be sound, prosper" = `שָׁלֵם` / `שָׁלוֹם` (§4.4) |
| kꜣ / bꜣ / ꜣḫ (the spirits) | `כָּא` ★ / `בָּא` ★ / `אָח` | | transliterated, always vocalized; a note at the first occurrence per file. bꜣ.w (pl.) "power, wrath" = `עָצְמָה` (`bꜣ.w n nṯr` `עָצְמַת הָאֵל`) |
| rmṯ (people, mankind) | `בְּנֵי הָאָדָם` | `אָדָם` alone | the dossier's E130 (`rmṯ` ~ `rmj.t` "tear": the pun noted) |
| z (man, a person) | `אִישׁ` / `אָדָם` | | `z nb` `כָּל אִישׁ` |
| nḏs (commoner) / srj, sr (official) | `אִישׁ פָּשׁוּט` / `שַׂר` | | |
| ḥm=f (His Majesty) | `הוֹד מַלְכוּתוֹ` | `פַּרְעֹה` | `ꜥnḫ-wḏꜣ-snb` (after the king) `חַיִּים, שָׁלוֹם, בְּרִיאוּת` |
| nsw (king) | `מֶלֶךְ` | | pr-ꜥꜣ only = `פַּרְעֹה` (§4.2) |

### 4.2 Egyptian loanwords in Hebrew (each Hebrew word **only** for its Egyptian source; tag [cognate] – "loanword")
| Egyptian | Hebrew | Bible |
|---|---|---|
| ḏbꜣ.t "chest, coffin, shrine" (Amen. 11.4 `ḏb(ꜣ),t=k`) | `תֵּבָה` | Gen 6:14, Ex 2:3 |
| jtrw "river" (Amen. 26.16?, 27.2 `jtwr`) | `יְאֹר` | Gen 41:1, Ex 2:3 |
| ṯwf(j) "papyrus, reeds" | `סוּף` | Ex 2:3, 5 |
| ꜣḫ(w) "reed-meadow" | `אָחוּ` | Gen 41:2 |
| jp.t "oipe" (a grain measure, ≈19 l; Amen. 18.21–23) | `אֵיפָה` | Deut 25:14–15, Lev 19:36, Prov 20:10 |
| šs "fine linen" | `שֵׁשׁ` ★ | Gen 41:42, Ex 25:4 |
| ḥry-tp "chief (lector priest)" | `חַרְטֹם` | Gen 41:8, Ex 7:11 (Westcar; not in these texts) |
| pr-ꜥꜣ "the Great House" | `פַּרְעֹה` | |
| ḏbꜥ.t "seal(-ring)" | `טַבַּעַת` | Gen 41:42 – `ḏbꜥ` "finger" = `אֶצְבַּע` |
| ḫtm "seal, to seal" (Amen. 19.21 `sw ḫtm m ḏbꜥ=f`) | `חוֹתָם`, `חָתַם` | Gen 38:18; 1 Kgs 21:8 |
| šnḏ.t "acacia" | `שִׁטָּה` | Ex 25:5 |
| gf "monkey" | `קוֹף` | 1 Kgs 10:22 – the baboon `jꜥnꜥ` (Thoth's animal, Amen. 17.9, 17.22) = `בַּבּוּן`, **not** `קוֹף` |
| gstj "palette" | `קֶסֶת` | Ezek 9:2 |
| ktm.t "fine gold" (Amen. 18.12) | `כֶּתֶם` ★ | Job 28:16, Lam 4:1 (always vocalized: "stain") |
| ḫsbḏ "lapis lazuli" | `סַפִּיר` | not a loanword: the cross-corpus rule (*uqnû* = `סַפִּיר` [equivalent], guidelines §6.7) |
| zšn / sšn "lotus" (NU5 81A) | `שׁוֹשָׁן` / `שׁוֹשַׁנָּה` | Song 2:1–2, 1 Kgs 7:19, 22 (added 2026-11-06, Round 6 run 2) |
| msḥ "crocodile" | `תִּמְסָח` | Arabic *timsāḥ* < Coptic < Egyptian msḥ; Modern Hebrew `תִּמְסָח`. `תַּנִּין` never (the dossier rule; Ex 7:9–12 in the apparatus) |

### 4.3 Amenemope and the Torah / Proverbs (fixed before drafting; see also §8)
| Egyptian | Hebrew | Not | Why / tag |
|---|---|---|---|
| sbꜣ.yt "teaching, instruction (also: discipline)" | `מוּסָר` | `תּוֹרָה`, `הוֹרָאָה` | Prov 1:8, 23:12, 23:23 [equivalent]: both mean "teaching" and "chastisement" |
| sbꜣ "teach" | `לִמֵּד` | | |
| ḥw.t (a "house" = a chapter, 3.8, 27.7) | `בַּיִת` | `פֶּרֶק` | literal: the stanza is a "house" in both languages; §6.1 |
| tꜣš / tšj "boundary" | `גְּבוּל` | | Deut 19:14, 27:17, Prov 22:28, 23:10 [equivalent] |
| wḏ "boundary stone, stela" | `אֶבֶן־גְּבוּל` | `מַצֵּבָה` | (7.12 `wḏ.y ḥr tšjw n ꜣḫ.t` "the boundary-stone on the borders of the fields") |
| rmni̯ "carry; remove" | `נָשָׂא` / of a boundary stone `הֵזִיז` | `הִסִּיג` | the Torah's `הִסִּיג` is reserved (§5): [equivalent] in the apparatus |
| hꜣd "trespass, encroach upon" | `פָּלַשׁ` | `בָּא`, `הִסִּיג` | Prov 23:10 `וּבִשְׂדֵי יְתוֹמִים אַל תָּבֹא` [equivalent] |
| ḫꜣr.t "widow" | `אַלְמָנָה` | | 7.15: the source of the emendation of Prov 23:10 `גְּבוּל עוֹלָם` → `גְּבוּל אַלְמָנָה`; Deut 24:19–21 |
| nmḥ "poor (free) man; orphan" | `דַּל`; abstract nmḥ.w `דַּלּוּת` | `יָתוֹם` | Late Egyptian sense "poor" |
| twꜣ "poor, humble" | `עָנִי` | | |
| jꜣd "wretched" | `אֻמְלָל` | `דַּל` | (4.4; Prov 22:22 `דָּל`: [equivalent] in the apparatus) |
| zꜣw-ꜥ / sꜣ-ꜥ "weak-armed" | `חֲלַשׁ־זְרוֹעַ` | | (4.5; Merikare E135 – the dossier has `הַחַלָּשׁ`: the MK translator aligns) |
| ḥwrꜥ "rob" | `גָּזַל` | | Prov 22:22 `אַל-תִּגְזָל` [equivalent] |
| pꜣ šmm "the heated man" | `הַחַם` ★ | `בַּעַל אַף`, `אִישׁ חֵמוֹת` | literal ("the hot one"); Prov 22:24 `אִישׁ חֵמוֹת` [equivalent]; always vocalized (Ham) |
| gr "silent", pꜣ gr | `הַשּׁוֹתֵק` | `הַמַּחֲרִישׁ` | Prov 17:28 `מַחֲרִישׁ` [equivalent] |
| gr mꜣꜥ "the truly silent" | `הַשּׁוֹתֵק הָאֲמִתִּי` | | §6.4 |
| mḫꜣ.t "balance" | `מֹאזְנַיִם` | | Lev 19:36, Prov 11:1, 16:11 [equivalent] |
| jws(w) "hand-balance, beam" | `פֶּלֶס` | | Prov 16:11 `פֶּלֶס וּמֹאזְנֵי מִשְׁפָּט` [equivalent]: the Egyptian also has two words |
| qd.t "kite" (a weight, ≈9 g) | `קֶדֶט` | `אֶבֶן`, `שֶׁקֶל` | transliterated, like `שֶׁקֶל`; Deut 25:13 `אֶבֶן וָאָבֶן`, Lev 19:36 `אַבְנֵי צֶדֶק` [equivalent] |
| dbḥ "measure (of grain)" | `מִדָּה` | | Lev 19:35 `בַּמִּדָּה` [equivalent] |
| ḫꜣr "sack" (a grain measure) | `שַׂק` | `כֹּר` | |
| wḏꜣ.t (the Udjat measure / the Eye of Horus) | `הַוּגָ׳את` | | transliterated, note "the healed eye of Horus, as a measure" |
| fqꜣ "reward, payment" | `שָׂכָר` | `שֹׁחַד` | Ex 23:8, Deut 16:19 `שֹׁחַד` [equivalent] in the apparatus |
| kꜣmn "blind" | `עִוֵּר` | | Lev 19:14, Deut 27:18 [equivalent] |
| nmw "dwarf" | `גַּמָּד` | | |
| qbqb "lame" | `פִּסֵּחַ` | | Lev 21:18 [equivalent] |
| ꜣḫ "useful, profitable" | `מוֹעִיל` | `טוֹב` | in the "better X than Y" saying (`ꜣḫ X r Y`): `מוּטָב X מִ־Y` (§6.3) |
| nfr "good, beautiful, perfect" | `טוֹב` / `יָפֶה` by sense | | `טוֹב` only for nfr (§5) |
| bjn "bad, evil" / ḏw "evil" | `רַע` / `רָעָה` | | so Re is `רַא` (§3.1) |
| qd "build, form" (24.14 "the god is his builder") | `בָּנָה`, `בּוֹנֶה` | `יוֹצֵר` | Gen 2:22 `וַיִּבֶן` [equivalent]; Isa 64:7 `יֹצְרֵנוּ` in the apparatus |
| ꜥmꜥ.t "clay, mud" | `טִיט` | `חֹמֶר` | Job 33:6 `מֵחֹמֶר קֹרַצְתִּי` [equivalent]; `חֹמֶר` collides with the Akkadian corpora's `חֵמָר` (bitumen) |
| dḥꜣ "straw" | `תֶּבֶן` | | Ex 5:7 (the clay and straw of the bricks) [equivalent] |
| jtj / jt "barley, grain" | `שְׂעוֹרָה` / `תְּבוּאָה` | | |
| šnw.t "granary" / wḏꜣ "storehouse" | `אָסָם` / `אוֹצָר` | | Prov 15:16 `מֵאוֹצָר רָב` |

### 4.4 Words of the creation texts and the Cow
| Egyptian | Hebrew | Not | Why / tag |
|---|---|---|---|
| jri̯ "make, do" | `עָשָׂה` | | the dossier; Gen 1:7, 16, 25–26 `וַיַּעַשׂ` [equivalent] |
| qmꜣ "create, form" | `יָצַר` | `בָּרָא` | Gen 2:7 `וַיִּיצֶר` [equivalent]; `בָּרָא` never |
| ḫpr "come into being, become" | `נִהְיָה` (future: `יִהְיֶה`, §10.3) | `הָיָה`, `נִבְרָא` | Gen 1:3 `וַיְהִי` [equivalent]; Khepri `חֶפְּרִי` |
| ms "give birth" / ms.w "children" | `יָלַד` / `יְלָדִים` | | |
| ḥtp "rest, be content" (Memphite 59 "Ptah rested") | `נָח` | `שָׁבַת` | Ex 20:11 `וַיָּנַח בַּיּוֹם הַשְּׁבִיעִי` [equivalent]; Gen 2:2 `וַיִּשְׁבֹּת` [divergence]. ḥtp.w (offerings) `קָרְבָּנוֹת` |
| md.t "word, matter" | `דָּבָר` | | "every divine word" (md.t nṯr) `כָּל דְּבַר אֵל` |
| ḏd "say" | `אָמַר` | | Gen 1:3 `וַיֹּאמֶר` [equivalent] |
| wḏ "command" | `צִוָּה` | | |
| kꜣ.t / kꜣj "thought; to plan" | `מַחֲשָׁבָה` / `חָשַׁב` | `יֵצֶר` | the dossier's E133 `מחשבתם`; Gen 6:5 [equivalent] |
| p.t / tꜣ | `שָׁמַיִם` / `אֶרֶץ` | `רָקִיעַ`, `אֲדָמָה` | |
| mw (water) | `מַיִם` | | snk n mw "the greed of the water" `תַּאֲוַת הַמַּיִם` (the dossier) |
| snn "image, likeness" | `צֶלֶם` | | the dossier's E131 [equivalent Gen 1:26–27] |
| twt / tjt "image, statue, form" | `דְּמוּת` | | [equivalent Gen 1:26] |
| ꜣpd (birds) / rm (fish) | `עוֹפוֹת` / `דָּגִים` | `צִפּוֹרִים` | the dossier's E132 |
| ꜥw.t "small cattle, flock" | `צֹאן` | `בְּהֵמָה` | the dossier's E130, E132 (`צֹאן הָאֵל`) |
| sm.w "plants" | `עֵשֶׂב` | `צֶמַח`, `דֶּשֶׁא` | the dossier's E132; Gen 1:29–30 [equivalent] |
| smꜣ / smꜣm "slay, slaughter" | `הָרַג` | `הִשְׁחִית`, `מָחָה` | the dossier's E132, E136 (`הרג`) |
| sbj "rebel; rebellion" | `מָרַד` / `מֶרֶד` | | the dossier's E133 |
| jr.t (eye; the Eye of Re) | `עַיִן` (`עֵין רַא`) | | |
| ḥnq.t "beer" | `שֵׁכָר` | `בִּירָה` | = Sum. *kaš* (Šuruppag) |
| ddj "red ochre" | `אֹדֶם` | | |
| Nwn (the primeval water) | `נוּן` ★ | `תְּהוֹם` | |
| wꜥ "one, alone" | `אֶחָד`, `לְבַדּוֹ` | | "the One who made himself into millions" |
| ḏ.t / nḥḥ "eternity" (two words) | `עַד` / `נֶצַח` | `עוֹלָם` | the cross-corpus rule (`עוֹלָם` never) |

## 5. Reserved and gated Hebrew (checked by `egypt_tools.py verify`; the code's RESERVED list is authoritative)

### 5.1 Never in an Egyptian line (the Bible's own words; the apparatus compares them)
`אֱלֹהִים`, the root `ברא`, `תַּנִּין`, `לִוְיָתָן`, `תְּהוֹם`, `תֹּהוּ`, `בֹּהוּ`, `רָקִיעַ`, `שְׁאוֹל`, `מַבּוּל`, the root `שבת`,
`נְשָׁמָה`, the roots `נחם` and `עצב`, `מָחָה` (Gen 6:7), the noun `יֵצֶר`, `אֲדָמָה`, `תּוֹרָה`, the roots `סוג` / `נסג`
(`הִסִּיג`), `גֵּר`, `זֶרֶת`, `צֶדֶק` / `צַדִּיק`, `מִשְׁפָּט`, `בְּרִית`, `עוֹלָם`, `שֹׁחַד` (fqꜣ = `שָׂכָר`), `יָתוֹם`.

### 5.2 Only for their source word (licensed by the line's transliteration or TLA lemma ids)
`רוּחַ` (ṯꜣw) · `צֶלֶם` (snn, twt, tjt) · `דְּמוּת` (twt, tjt) · `טוֹב` (nfr) · `גְּבוּל` (tꜣš/tšj) · `אַלְמָנָה` (ḫꜣr.t) ·
`אֵיפָה` (jp.t) · `פֶּלֶס` (jws) · `מֹאזְנַיִם` (mḫꜣ.t) · `עִוֵּר` (kꜣmn) · `פִּסֵּחַ` (qbqb) · `מוּסָר` (sbꜣ.yt) · `שְׁלֹשִׁים`
(the number 30) · `הַחַם` (šmm) · the fool words `כְּסִיל` / `אֱוִיל` / `נָבָל` (wḫꜣ, ḫm) · the loanwords of §4.2
(`תֵּבָה`, `יְאֹר`, `סוּף`, `אָחוּ`, `פַּרְעֹה`, `חַרְטֹם`, `שֵׁשׁ`, `קֶסֶת`, `טַבַּעַת`, `חוֹתָם`, `שִׁטָּה`, `קוֹף`).
The verb `יָצַר` only for qmꜣ (and qd? no: qd = `בָּנָה`).

### 5.3 Always vocalized (the verifier's traps)
`רַא` (Re; and never `רע` for him) · `פְּתָח` · `גֶּבּ` · `מִין` · `הַחַם` · `אֵלִים` / `אֵלֵי` / `אֵלָה` · `אוֹן` · `מֹף` · `בָּא` ·
`כָּא` · `נוּן` · `נוּת` · `שׁוּ` · `סֵת` · `שַׁאי` · `מַאַת` · `שֵׁשׁ`.

### 5.4 False friends and traps
- Egyptian `rʾ` "mouth" ≠ Hebrew `רֹאשׁ`; `ḥr` "face" ≠ `חֹר`; `jb` "heart" ≠ `אָב`; `mw` "water" ~ `מַיִם` (an
  Afroasiatic cognate? say so only with a reference); `sn` "brother" ≠ `שֵׁן`.
- `nfr` "good, beautiful" ≠ the name `נֶפֶר`- in compounds (Wn-nfr).
- the Late Egyptian article `pꜣ` ≠ Hebrew `פֹּה`; `nꜣ` ≠ `נָא`.
- **AED's German is a rank-3 translation** (guidelines §3): hidden from `data`; read `tr` only after drafting.
- **Modern-Hebrew traps:** `מוּסָר` reads as "morality" (and is: the Egyptian sbꜣ.yt is both; a note at 1.1);
  `הַחַם` reads as "Ham"; `תִּמְסָח` is unfamiliar (a note at its first occurrence).

## 6. Formulas (fixed Hebrew; enforced by regex in `egypt_tools.py`)
1. **The chapter heading** `ḥw.t mḥ-N.t` "the N-th house": `הַבַּיִת הַשֵּׁנִי` … `הַבַּיִת הָעֲשִׂירִי`, `הַבַּיִת
   הָאַחַד־עָשָׂר` … `הַבַּיִת הַשְּׁלֹשִׁים` (cardinals with the article above ten); 3.8 `ḏd=f ḥw.t tp.t` `אוֹמֵר הוּא:
   הַבַּיִת הָרִאשׁוֹן`. One line each, nothing added. 27.7 `tꜣj 30 n ḥw.t` `שְׁלֹשִׁים הַבָּתִּים הָאֵלֶּה`.
2. **The prohibitive** `m-jri̯ X` = `אַל` + future; `mtw=k Y` after it = `וְאַל` + future (or `וְ` + future when it states
   the consequence: the translator says which in the parse).
3. **"Better X than Y"** `ꜣḫ X r Y` = `מוּטָב X מִ־Y` (9.5–8, 16.11–14: 9.6–8 = 16.12–14 identical, §7; 9.5 "poverty in the god's hand" ≠ 16.11 "praise and the love of men": only the frame `מוטב … ` is shared).
4. **The two men:** `pꜣ šmm` = `הַחַם`; `gr mꜣꜥ` = `הַשּׁוֹתֵק הָאֲמִתִּי`; `pꜣ gr` = `הַשּׁוֹתֵק`.
5. **The Pyramid Texts:** `ḏd-mdw` "words to be spoken" = `דְּבָרִים לֵאמֹר:`; `n ḫpr.t X` "before X came into being"
   = `טֶרֶם נִהְיָה X` / `טֶרֶם נִהְיוּ X` [equivalent Gen 2:5 `טֶרֶם יִהְיֶה בָאָרֶץ`].
6. `tꜣ bw.t n pꜣ nṯr` = `תּוֹעֲבַת הָאֵל` (13.16, 15.21; with `ꜥꜣ.t` "great" 14.3: `תּוֹעֲבָתוֹ הַגְּדוֹלָה`).
7. **The refrains of Amenemope** (§7): 3.17 = 5.18 = 17.15 (`jr jri̯.y=k hꜣw=k jw nn m jb=k`); 4.2 = 7.10 (`wḏꜣ ḥꜥ.t=k
   ḥr-tp tꜣ`); 9.6–8 = 16.12–14 (9.5 / 16.11 differ); 22.5–8 = 23.8–11 (22.1–4 does not repeat); 5.8 = 5.13? (only the shared half); 6.4 = 6.12 except the last word.
8. The king's blessing `ꜥnḫ-(w)ḏꜣ-s(nb)` = `חַיִּים, שָׁלוֹם, בְּרִיאוּת`.

## 7. Fixed lines (enforced character by character, niqqud and marks ignored)
The refrains are fixed by their **first** drafted occurrence: the translator of AM drafts the first copy, and the
later copies copy it byte for byte (guidelines §5.2 "a fixed passage's plene form is fixed once"). The coordinator
writes them here after the first part, so that the verifier enforces them.

| Lines | Source | Hebrew |
|---|---|---|
| AM 3.17; AM 5.18; AM 17.15 | `jr jri̯.y=k hꜣw=k jw nn m jb=k` | `אם תבלה את עתך ואֵלֶּה בלבך,` |
| AM 4.2; AM 7.10 | `wḏꜣ ḥꜥ.t=k ḥr-tp tꜣ` | `יהיה גופך שלם על פני הארץ.` |
| AM 5.19; AM 17.16 | `r nꜣyw=k ms.w (r) ptr=w` | `ילדיך יִרְאוּ אותן.` |
| AM 9.6; AM 16.12 | `r wsr m wḏꜣ` | `מעושר באוצר;` |
| AM 9.7; AM 16.13 | `ꜣḫ pꜣw.t.pl jw ḥꜣ.tj nḏm` | `מוטב עוגות כשהלבב נעים` |
| AM 9.8; AM 16.14 | `r wsr ẖr šnn` | `מעושר עמוס צער.` |
| AM 8.10; AM 13.9 | `tm ḥry.t jni̯=k` | `פן תביא אותך האימה.` |
| AM 22.5; AM 23.8 | `ḫr-rʾ-ꜥ bw rḫ=k sḫr.w n nṯr` | `ובכן, אינך יודע את עצות האל,` |
| AM 22.6; AM 23.9 | `tm=k ṯm ⟨m⟩ dwꜣw` | `פן תיכלם מחר.` |
| AM 22.7; AM 23.10 | `ḥmsi̯ n=k r ꜥ.wj pꜣ nṯr` | `שב לך בזרועות האל,` |
| AM 22.8; AM 23.11 | `r pꜣy=k gr (r) ḥdb=w` | `שתיקתך תפיל אותם.` |

## 8. Amenemope ↔ Proverbs 22:17–24:22 and the Torah: the shared sayings (fixed before drafting)
The literature's pairings, **to be checked against the transliteration** (guidelines §5.2: a brief says "look for",
never "translate as"). The Hebrew of Amenemope renders the Egyptian; the Proverbs wording goes into the apparatus with
its tag, and the reserved words of §5 keep the translation from borrowing it. Each pair gets a row in the project's
parallels table.

| Amenemope | Content | Bible | Words to watch |
|---|---|---|---|
| 1.5–6 | to answer the one who spoke, to report to the one who sent him | Prov 22:21 `לְהָשִׁיב אֲמָרִים אֱמֶת לְשֹׁלְחֶיךָ` | wšb "answer" `לְהָשִׁיב` [equivalent]; hꜣb "send" `שָׁלַח` |
| 3.8–4.2 (ch. 1) | give your ears, hear the sayings; give your heart; the casket of the belly; a mooring-post on the tongue | Prov 22:17–18 `הַט אָזְנְךָ וּשְׁמַע דִּבְרֵי חֲכָמִים` … `בְּבִטְנֶךָ` … `עַל-שְׂפָתֶיךָ` | `תֵּן` not `הַט`; ẖ.t `בֶּטֶן`; ns "tongue" against `שְׂפָתֶיךָ` [divergence] |
| 27.7 | "look at these thirty houses" | Prov 22:20 `הֲלֹא כָתַבְתִּי לְךָ` (ketiv `שלשום`, qere `שָׁלִשִׁים`) | `שְׁלֹשִׁים` (the emendation "thirty" rests on Amenemope) |
| 4.4–5 (ch. 2) | beware of robbing the wretched, of being violent to the weak | Prov 22:22 `אַל-תִּגְזָל-דָּל כִּי דַל-הוּא` | ḥwrꜥ `גָּזַל`; jꜣd `אֻמְלָל` against `דָּל` |
| 11.13–14 (ch. 9) | do not befriend the hot man, nor approach him to converse | Prov 22:24 `אַל-תִּתְרַע אֶת-בַּעַל אָף` | `הַחַם` ★ |
| 13.8–9 | do not leap to join such a one, lest terror carry you off | Prov 22:25 `פֶּן-תֶּאֱלַף אֹרְחֹתָו` | |
| 7.12–15 (ch. 6) | do not move the boundary stone … do not encroach on the boundaries of a widow | Prov 22:28, 23:10 `אַל-תַּסֵּג גְּבוּל עוֹלָם`; Deut 19:14 `לֹא תַסִּיג גְּבוּל רֵעֲךָ`; Deut 27:17 | `גְּבוּל`; `הֵזִיז` (not `הִסִּיג`); ḫꜣr.t `אַלְמָנָה` – Prov 23:10's `עוֹלָם` / `אַלְמָנָה` emendation |
| 8.9–10 | beware of trespassing on the boundaries of the fields | Prov 23:10–11 | |
| 9.10–10.5 (ch. 7) | do not set your heart on riches … they made themselves wings like geese, flew to the sky | Prov 23:4–5 `כִּי עָשֹׂה יַעֲשֶׂה-לּוֹ כְנָפַיִם כְּנֶשֶׁר` | jri̯ `עָשָׂה` [equivalent]; dnḥ "wings" `כְּנָפַיִם`; r "geese" `אֲוָזִים` against `נֶשֶׁר` [divergence] |
| 9.5–8; 16.11–14 (9.6–8 = 16.12–14) | better poverty in the god's hand than riches in the storehouse; better bread with a happy heart than riches with sorrow | Prov 15:16–17, 16:8, 17:1 (`טוֹב … מִ־`) | the form `מוּטָב … מִ־` (§6.3); `אוֹצָר` |
| 14.5–10, 14.17–18 (ch. 11) | do not covet the poor man's goods … a big mouthful you swallow and vomit | Prov 23:6–8 `פִּתְּךָ-אָכַלְתָּ תְקִיאֶנָּה` | |
| 22.11–14 (ch. 21) | do not empty your belly to everyone | Prov 23:9 | |
| 23.13–18 (ch. 23) | do not eat bread before a noble … look at the bowl before you | Prov 23:1–3 `כִּי-תֵשֵׁב לִלְחוֹם אֶת-מוֹשֵׁל` | |
| 27.16–17 | the scribe skilled in his office is found worthy to be a courtier | Prov 22:29 `חָזִיתָ אִישׁ מָהִיר בִּמְלַאכְתּוֹ` | sšꜣ "skilled" `בָּקִי` (not `מָהִיר`); smḥr "courtier" `רֵעַ הַמֶּלֶךְ` / `יוֹעֵץ`? (the translator decides; not `מֶלֶךְ`) |
| 19.11–13 | do not say "today is like tomorrow" | Prov 27:1 `אַל-תִּתְהַלֵּל בְּיוֹם מָחָר` | |
| 19.16–17 | one thing are the words men say, another is what the god does | Prov 16:9, 19:21 `וַעֲצַת יְהוָה הִיא תָקוּם` | |
| 5.3–6 | lift him up, give him your hand, leave him in the god's hands, fill his belly with your bread | Prov 25:21–22, 20:22 | |
| 22.1–8 = 23.8–11 | do not say "I have found a strong patron" … sit in the god's arms | Prov 20:22 | the refrain |
| 17.18–19, 17.22–18.3 (ch. 16) | do not move the balance, nor falsify the kite-weights, nor diminish the parts of the measure; the ape by the balance | Lev 19:35–36; Deut 25:13–16; Prov 11:1, 16:11, 20:10, 23 | `פֶּלֶס`, `מֹאזְנַיִם`, `קֶדֶט`, `מִדָּה` |
| 18.15–19.9 (ch. 17) | do not falsify the measure; do not make an oipe that holds two | Deut 25:14 `אֵיפָה וְאֵיפָה`; Prov 20:10 | `אֵיפָה` [cognate: loanword] |
| 16.5–7 (ch. 13) | a large debt of a poor man: make it three parts, release two | Deut 15:1–2 (the release) | `שָׁמַט` never (no cognate): `וִתֵּר`? |
| 20.21–21.4 (ch. 20) | do not confound a man in the court … do not accept the reward of the powerful | Ex 23:6–8; Deut 16:19 | fqꜣ `שָׂכָר` (`שֹׁחַד` in the apparatus) |
| 24.9–12 (ch. 25) | do not laugh at a blind man, nor tease a dwarf, nor injure a lame | Lev 19:14; Deut 27:18; Prov 17:5 | `עִוֵּר`, `גַּמָּד`, `פִּסֵּחַ` |
| 24.12–17 | man is clay and straw, the god is his builder; he tears down and builds up daily | Gen 2:7; Job 33:6; Isa 64:7; 1 Sam 2:7–8; Eccl 3:3 | `טִיט`, `תֶּבֶן`, `בּוֹנֶה` |
| 26.9–13 (ch. 28) | do not pounce on a widow you find (gleaning) in the field; do not pass a stranger by with your oil jar; the god loves him who honours the poor | Deut 24:19–21 (the stranger, the orphan, the widow at the harvest); Prov 14:31, 19:17 | `אַלְמָנָה`; the stranger: `נָכְרִי` (`גֵּר` never) |
| 6.1–12 (ch. 4) | the hot man in the temple is like a tree grown indoors … the truly silent is like a tree grown in a garden: it flourishes, its fruit is sweet, its shade pleasant | Ps 1:3; Jer 17:5–8 | [equivalent] the two trees; `נָטַע`? (not in the Egyptian: rd "grow" `צָמַח`) |
| 22.1–8 | do not say "find me a strong patron … a protector": sit in the god's arms | Prov 20:22; Prov 23:11 `כִּי-גֹאֲלָם חָזָק` | `גֹּאֵל` never (the wisdom corpus's reservation): the Egyptian "protector" by its own sense |
| 13.15–16, 15.20–21 | do not speak falsely; the abomination of the god | Prov 12:22 `תּוֹעֲבַת יְהוָה שִׂפְתֵי-שָׁקֶר` | `תּוֹעֲבַת הָאֵל` |

## 9. Gate tests (`egypt_tools.py selftest`; every gate tested before the first line, guidelines §5.2)

| Line | expect | Hebrew |
|---|---|---|
| AM 7.12 | ok | `אַל תָּזִיז אֶת אֶבֶן־הַגְּבוּל מִגְּבוּלוֹת הַשָּׂדוֹת,` |
| AM 7.12 | err | `אַל תַּסִּיג אֶת אֶבֶן־הַגְּבוּל מִגְּבוּלוֹת הַשָּׂדוֹת,` |
| AM 7.15 | ok | `וְאַל תִּפְלֹשׁ אֶל גְּבוּלוֹת הָאַלְמָנָה.` |
| AM 7.13 | err | `וְאַל תִּפְלֹשׁ אֶל גְּבוּלוֹת הָאַלְמָנָה.` |
| AM 3.8 | ok | `אוֹמֵר הוּא: הַבַּיִת הָרִאשׁוֹן.` |
| AM 4.3 | ok | `הַבַּיִת הַשֵּׁנִי.` |
| AM 4.3 | err | `הַפֶּרֶק הַשֵּׁנִי.` |
| AM 11.13 | ok | `אַל תִּתְחַבֵּר אֶל הַחַם,` |
| AM 11.13 | err | `אַל תִּתְחַבֵּר אֶל החם,` |
| AM 11.13 | err | `אַל תִּתְחַבֵּר אֶל אִישׁ הַחֵמָה,` |
| AM 1.1 | ok | `רֵאשִׁית הַמּוּסָר לַחַיִּים,` |
| AM 1.1 | err | `רֵאשִׁית הַתּוֹרָה לַחַיִּים,` |
| AM 18.21 | ok | `אל תעשה לך איפה הנוטלת שתיים,` |
| AM 18.22 | err | `אֵיפָה תַּעֲשֶׂה לְךָ,` |
| AM 17.18 | ok | `אַל תָּזִיז אֶת הַפֶּלֶס, וְאַל תְּזַיֵּף אֶת הַקְּדָטִים,` |
| AM 9.5 | ok | `מוּטָב הַדַּלּוּת בְּיַד הָאֵל` |
| AM 9.5 | err | `טוֹבָה הַדַּלּוּת בְּיַד הָאֵל` |
| AM 11.4 | ok | `תִּהְיֶה נִכְבָּד, נִסְתָּר בְּתֵבָתְךָ;` |
| AM 11.3 | err | `תִּהְיֶה נִכְבָּד, נִסְתָּר בְּתֵבָתְךָ;` |
| AM 13.16 | ok | `תּוֹעֲבַת הָאֵל.` |
| MK E130 | ok | `בְּנֵי הָאָדָם, צֹאן הָאֵל – עשה שמים וארץ למענם, הדף את תַּאֲוַת הַמַּיִם, עשה את רוח הלב – יחיו` |
| MK E130 | err | `בְּנֵי הָאָדָם, צֹאן הָאֱלֹהִים – ברא שמים וארץ למענם` |
| MK E131 | ok | `אַפֵּיהֶם. צלמיו הם, שיצאו מגופו; זורח הוא בשמים למענם; עשה` |
| MK E132 | err | `להם עשב, צאן, עופות ודגים – צלמיו הם` |
| PT571 P/V/W.35 | ok | `טרם נהיו השמים, טרם נהייתה הארץ,` |
| PT571 P/V/W.35 | err | `בְּטֶרֶם נִבְרְאוּ הַשָּׁמַיִם` |
| PT571 P/V/W.35 | err | `כַּאֲשֶׁר לֹא הָיוּ שָׁמַיִם` |
| HC 3 | err | `וַיִּנָּחֶם רַא` |
| HC 3 | ok | `אָז אָמַר הוֹד מַלְכוּתוֹ אֶל אֲשֶׁר בְּעִקְּבוֹתָיו: קִרְאוּ לִי אֶת עֵינִי, וְאֶת שׁוּ` |
| HC 1 | ok | `[נִהְיָה, אֵפוֹא, שֶׁזָּרַח רַא], הָאֵל שֶׁנִּהְיָה מֵעַצְמוֹ` |
| HC 1 | err | `[נִהְיָה, אֵפוֹא, שֶׁזָּרַח רע], הָאֵל שֶׁנִּהְיָה מֵעַצְמוֹ` |
| TB 1,7 | ok | `ושכב הוא` |
| TB 1,2 | err | `ושכב הוא` |
| TB 1,2 | ok | `והוא עושה לו בגדים` |
| TB 1,5 | err | `והוא עושה לו בגדים` |
| TB 3,8 | err | `ויחר אפו` |
| BD 25 | ok | `הוֹ נחא־חר, היוצא מרא־סטאו: לא הרגתי אדם.` |
| BD 25 | err | `הוֹ נחא־חר, היוצא מרא־סטאו: לא רצחתי אדם.` |
| BD 17 | err | `נקי אני` |
| SI B81 | ok | `ארץ טובה היא, יָאָא שמה; אין כמוה בארץ; יש בה תאנים` |
| SI B82 | ok | `ועמהן ענבים; רב בה היין מן המים, רב` |
| SI B80 | err | `ועמהן ענבים` |
| SS 61 | ok | `על פניי, ומצאתי: נחש` |
| SS 64 | err | `נחש הוא` |
| AM 7.12 | ok | `וְאַל תִּשְׁכַּב` |
| AH 1,3 | ok | `אַל תִּבְטַח בְּאָח, אַל תֵּדַע רֵעַ,` |
| AH 1,3 | err | `אַל תִּבְטַח בְּאָח, אַל תֵּדַע רע,` |
| AN 22.17 | err | `הסופר אני` |
| AN 22.17 | ok | `הַסּוֹפֵר אָנִי` |
| AN 22.17 | err | `אִשָּׁה זָרָה` |
| PH 12,10 | ok | `הֶחָכָם` |
| AN 18.10 | ok | `הבא אליך בעוני` |
| AN 18.10 | err | `אל תסרב לו` |
| AN 22.10 | ok | `בקש לך שתיקה; כרע לאשר הוא עושה` |
| AN 22.10 | err | `התרועע עם רע` |
| NU8 64K.21 | err | `נכנסתי כבער` |
| NF 1 | err | `הַנָּבִיא` |
| NF 1 | err | `הַמּוֹשִׁיעַ` |
| KP R1 | err | `הֲבֵל הֲבָלִים` |
| BR1 1,12 | ok | `הוֹ אִיחִי היפה, בוא אל ביתך!` |
| BR1 3,14 | ok | `אני אחותך אִיסִיס, אהבת לבך.` |
| BR1 3,14 | err | `אני רעייתך אִיסִיס` |
| BR4 22,2 | err | `ארור אתה, אַפּוֹפִּיס` |
| BR4 22,2 | err | `טעם נא, אַפּוֹפִּיס! לא זאת לך, רע` |
| BR5 26,22 | ok | `לא נהיו השמים, לא נהייתה הארץ, לא נוצרו הקרקע והזוחלים במקום הזה` |
| BR5 26,22 | err | `טרם נבראו השמים והארץ` |
| BR5 27,4 | ok | `יצרתי את כל הזוחלים` |
| PI 150 | ok | `הם עֲרֵלִים` |
| PI 149 | err | `הם עֲרֵלִים` |
| LO3 C1,1 | ok | `אחות אחת, אין שנייה לה, יפה מכל אדם` |
| LO3 C1,1 | err | `אחת היא רעייתי` |
| LO3 C2,1 | err | `כלה לבי` |
| LO1 5,6 | ok | `קול הסנונית מדבר, אומר: האירה הארץ` |
| LO1 5,6 | err | `קול התור נשמע בארצנו` |
| LO1 4,6 | ok | `משוח במור הטוב` |
| LO1 1,2 | ok | `אם תבקש למשש אותי` |
| LO1 3,12 | ok | `כשפניי אל גן הדִידִית` |
| LO1 5,12 | ok | `בשל אחרת, (שהוא) מוזר?` |
| LO2 K3 | ok | `כמו חֵלֶב בדבש` |
| LO2 T1,9 | ok | `במקום שמור` |
| LO2 T1,11 | ok | `שקמת התאנים נתנה את פיה` |
| LO2 T1,13 | ok | `שישימו אותי בגן־העצים שלה` |
| LO2 T2,4 | ok | `עצה כצבע הנֶשְׁמֶת` |
| LO3 C1,4 | ok | `מבהיקת חזה` |
| LO1 4,7 | err | `ריח המור` |
| LO3 G2,1 | ok | `מהר, כצבי הקופץ במדבר` |
| HR1 A6,3 | ok | `הזמר בַּנֵּבֶל` |
| HR1 A6,3 | err | `הזמר בנבל` |
| HR1 B2 | err | `הבל הבלים, תחת השמש` |
| HR1 B4 | ok | `אָתוּם נח בְּמָאנוּ` |
| CB1 8,11 | ok | `אשר בפֶּגַע – על חותמו` |
| CB2 v6,1 | ok | `ניתנת לו פת במאזניים` |
| CB2 v6,2 | ok | `רצועת־עור, מוט־משא וסל` |
| AT1 G7 | ok | `כמה רבים הם הדברים שאתה עושה; נסתרים הם מן הפנים, הוֹ האל` |
| AT1 G7 | err | `מה רבו מעשיך` |
| AT1 G8 | ok | `היחיד, אין אחר חוץ ממנו` |
| AT1 G8 | err | `היחיד, אין עוד מלבדו` |
| AT1 G4 | err | `כל כפיר יוצא ממעונתו` |
| CB1 9,10 | err | `מה שלו אתה, אמן` |
| CB2 v2,6 | err | `הסופרים אשר ניבאו את הבאות` |
| WN2 2,71 | ok | `קרא אל מועדו, ועמד בתוכם` |
| WN2 2,70 | err | `אומר לך אותו מחר במועד` |
| WN1 1,8 | ok | `הים הגדול של חָארוּ` |
| HO1 1.1 | err | `מהיר ללמוד` |
| HO2 18.4 | ok | `סופר מָהִיר אני` |
| HO2 18.4 | err | `סופר מהיר אני` |
| KD1 S1,6 | ok | `את שריונו; כמו בַּעַל היה בשעתו` |
| KD1 S5,9 | err | `אריה, איש מלחמה הוא` |
| KD1 S1,1 | err | `מושל חתי` |
| KD1 S1,1 | ok | `חַתִּי` |
| HO2 19.8 | ok | `מרכבתך מונחת על כתפך` |
| HS2 12,3 | err | `משפט חוֹרוּס` |
| EB1 21.1 | err | `לטיפול בריאות` |
| EB1 21.1 | ok | `לטיפול ברֵיאוֹת` |
| EB3 189.1 | err | `ידך על פי־לבו` |
| EB3 189.1 | ok | `ידך על גבי פי־לבו` |
| EB10 811.2 | err | `השד הוא אשר סבלה` |
| EB12 865.2 | err | `יוצאים מי בטנו` |
| EB12 857.2 | err | `אבחנה של סרטן` |
| EB1 66.1 | err | `נהיה מידי תולעת` |

## 10. Changes and proposals merged (by run and translator)

### 10.1 Round 4 run 3, sub 1 – Amenemope part 1 (1.1–7.10), merged 2026-10-23
1. **Fixed lines (§7)** from the first drafted copies: 3.17 = 5.18 = 17.15; 4.2 = 7.10; 5.19 = 17.16. The two trees 6.4 `קצו מובא אל מגרש־העצים;` / 6.12 `קצו מובא במטע.` and 6.2 / 6.8 `הוא כעץ הצומח בפנים:` / `…בפרדס:` stay parallel (the Egyptian differs in the place word and the preposition).
2. **Verbs:** ꜥn "return (a report, an answer)" = `הֵשִׁיב` (1.6, 4.11, 5.17; Prov 22:21 `לְהָשִׁיב` [equivalent]); ḫsf (+ wšb.t) "reply" = `הֶחֱזִיר (תְּשׁוּבָה)`, ḫsf "ward off" = `הָדַף` (MK E135); wšb(.t) = `תְּשׁוּבָה`; ḫꜣꜥ = `עָזַב`; jmm "give!" = `תֵּן`, rḏj "put" = `שָׂם`; jnj = `הֵבִיא` (passive `מוּבָא`); gmj = `מָצָא`; sꜣj = `שָׂבַע`; ṯm "be ashamed" = `נִכְלַם`; wsfꜣ = `הִתְאַפֵּק`; mdwj = `דִּבֵּר` (`הַדִּבּוּר`); thꜣ = `פָּגַע` / `פּוֹגֵעַ`; ḥtp = `נָח` (§4.4); zꜣw tw r "beware of" = `הִשָּׁמֵר לְךָ מִ־`.
3. **Nouns:** wḏꜣ (verb / noun) = `שָׁלֵם` / `שָׁלוֹם`, swḏꜣ = `הֶחֱזִיק שָׁלֵם`; wḏꜣ "storehouse" = `אוֹצָר` (the pun noted, 4.1); hꜣw "time, lifetime" = `עֵת`; kꜣrj "shrine" = `מִקְדָּשׁ` (the dossier), ḥw.t-nṯr = `בֵּית הָאֵל`; the storm words ḏꜥ `סְעָרָה`, pḫpḫ `סוּפָה`, qrjw `רַעַם`; fire ḫ.t `אֵשׁ`, stꜣ `לֶהָבָה`; tꜣ-rʾ "hot-mouthed" = `לוֹהֵט־הַפֶּה` (not `חַם־הַפֶּה`: the hot man's `הַחַם` is šmm's alone); jꜣw `זָקֵן`, ꜥꜣ and wr `גָּדוֹל`; nb "lord" `אָדוֹן` / "owner of" `בַּעַל`; smḥr "courtier" = `רֵעַ (הַמֶּלֶךְ)` (1.4; also 27.17: 1 Kgs 4:5 `רֵעֶה הַמֶּלֶךְ` [equivalent]); sšꜣ "skilled" `בָּקִי`, jꜣw.t "office" `מִשְׂרָה`; jmj-rʾ X `הַמְּמֻנֶּה עַל X`; nfr.y "grain" = `בָּר` ★ (always vocalized); ḥzw.t "favour" = `חֵן`; mḥy.t "north wind" = `הַצָּפוֹן` (Song 4:16; `רוּחַ` is ṯꜣw's).
4. **Animals:** msḥ `תִּמְסָח` (§4.2); dby "hippopotamus" = `סוּס־הַנָּהָר` (`יְאוֹר` is jtrw's); wnš "jackal" = `תַּן` (vocalized `תַּנִּים`: unvocalized it is close to the reserved `תנין`).
5. **Semitic loanwords in Late Egyptian** take their Hebrew cognate, tagged [cognate]: ꜥšq = `עָשַׁק` (6.14), mkmr.t = `מִכְמוֹרֶת` (7.6; = the cross-corpus `מִכְמוֹרֶת` of *kamāru*: the same Semitic word).
6. **The topicalizer** jr X = `הִנֵּה X` (§3a's `אֲשֶׁר לְ־` becomes `לַחַם` "bread" before `הַחַם`): §3a amended accordingly.
7. **Names:** Jꜥḥ (the moon god) `יָעַח` ★; Mnw-kꜣ-mw.t=f `מִין־כָּמוּתֶף`; the §3 forms of Wn-nfr, Tnj, Ṯꜣ-wr, ꜣbḏw, Snw.t confirmed.
8. **Ruling (the coordinator):** the Akkadian corpora's cognate reservations (`עָבַר` only for *ebēru*, `עָזַב` for *ezēbu*, `חָלַף` for *etēqu* …) bind **Akkadian** source words; an Egyptian word with no Semitic cognate takes the Hebrew word of its meaning (one Hebrew per Egyptian lemma), so ḫꜣꜥ = `עָזַב` stands. A Semitic loanword in Egyptian takes its cognate (item 5).
9. **Gate fix (egypt_tools.py):** the `חם` gate no longer reads `לחם` "bread" (with prefixes: `בלחם`, `ולחם` …) as the hot man (5.5 had been passed by `[היתר שער]`). The hot man after `ל` is licensed by šmm anyway, and the unvocalized trap still checks it.

### 10.2 Round 4 run 3, sub 1 – Amenemope part 2 (7.11–13.9), merged 2026-10-23
1. **Fixed lines (§7):** 9.6–9.8 = 16.12–16.14 and 8.10 = 13.9. **Correction of §6.3/§6.7 and §8:** the "better" saying is not a four-line refrain: 9.5 `ꜣḫ pꜣ nmḥ m-ḏr.t pꜣ nṯr` (`מוטב הדלות ביד האל`) and 16.11 `ꜣḫ ḥs.wt m mr.wt n rmṯ` differ; only 9.6–8 = 16.12–14.
2. **House 6:** rmni̯ = `הֵזִיז`, wḏ = `אֶבֶן־גְּבוּל`, hꜣd = `פָּלַשׁ`, ḫꜣr.t = `אַלְמָנָה` (as §4.3); 7.12 copies 1.19's Hebrew.
3. **Words:** jmꜣḫ "revered (dead)" = `נִכְבָּד` (3.5 bw-wꜣy moved to `רָם־מַעֲלָה` to keep it free); ḏbꜣ.t = `תֵּבָה` (11.4), jp.t = `אֵיפָה` (8.19) [cognate: loanwords]; ꜥḥꜥw "lifetime" = `מֶשֶׁךְ הַיָּמִים`; snk "be greedy" = `הִתְאַוָּה` (never `חָמַד`); sḫt "trap" = `צָד`; spḥ "lasso" = `לָכַד בְּלוּלָאָה`; nḥp "potter" = `קַדָּר` (`יוֹצֵר` stays qmꜣ's); ḥry.t "terror" = `אֵימָה`; ḫr.t "needs" = `מִחְיָה`.
4. **8.1** `j:jri̯=k sjꜣ r` with an object = `תַּכִּיר אֶת` (recognize); §3a's `הִזָּהֵר` stays for sjꜣ without an object.
5. **Ruling (ḫꜣꜥ):** `עָזַב` "leave, abandon" stays the rendering; ḫꜣꜥ "throw" (11.17, words thrown like a lasso) = `הִשְׁלִיךְ` – a split by sense of one Egyptian lemma whose two senses Hebrew must separate; noted at the line.
6. **Formula fix (egypt_tools.py):** the "better" formula no longer fires on the `r` inside `ḥr-r-rʾ` (8.16 had a `[סטייה מן הנוסחה]`).

### 10.3 Round 4 run 3, sub 1 – Amenemope part 3 (13.10–19.9), merged 2026-10-23 (the second translator)
1. **Verbs and nouns** (one Hebrew per lemma): shꜣ "pervert, cheat" = `עִוֵּת` (Lam 3:36, Amos 8:5 `וּלְעַוֵּת מֹאזְנֵי מִרְמָה` [equivalent]); sꜥḏꜣ = `זִיֵּף`; msḏj = `שָׂנֵא`, ḫbd = `מְגֻנֶּה`, bꜥꜣ = `מָאַס`; wšd = `בֵּרַךְ`, the greeting jꜣw.tw=k = `"הלל לך!"`; gꜣnjsꜣ = `כְּפִיָּה`; dns = `כָּבֵד` (`כְּבַד־מִשְׁקָל`); wḥm = `שָׁנָה`; mj.t = `דֶּרֶךְ`, wꜣ.t = `אֹרַח`; rʾ "part (of a measure)" = `פִּיּוֹת` (rʾ stays `פֶּה`); ḏbꜥ "to seal" = `טָבַע` (`חָתַם` stays ḫtm's); ḥjy = `פָּקִיד`; ꜣ.tj "have-not" = `חֲסַר־כֹּל` (the poverty words now: nmḥ `דַּל`, twꜣ `עָנִי`, jꜣd `אֻמְלָל`, zꜣw-ꜥ `חֲלַשׁ־זְרוֹעַ`, ꜣ.tj `חֲסַר־כֹּל`); swꜣ "pass by" = `חָלַף` (snj has `עָבַר`); ḫꜣj = `מָדַד`, ḫꜣ.y = `הַמּוֹדֵד`; pr-ḥḏ = `בֵּית־הַכֶּסֶף`; dḫj = `מִשְׁקֹלֶת`; ḏnw "threshing floor" = `מְדוּשָׁה` (ḫtjw keeps `גֹּרֶן`, 8.18); jꜥnꜥ = `בַּבּוּן`, Hbj = `הָאִיבִּיס`, Pr-Ḫmnw = `בֵּית־חֶמְנוּ`; rwḏ.w = `סוֹכֵן`; ꜥḥwtj "tenant" = `חוֹכֵר` (item 2).
2. **Collisions settled (the coordinator):** ꜥḥwtj `אָרִיס` → `חוֹכֵר` (19.4): `אָרִיס` is the Hebrew loan of Akkadian *errēšu* (the law corpus), and a cognate keeps its word (guidelines §5.2; this refines §10.1.8: an Egyptian word takes the Hebrew of its meaning, **but not a Hebrew word that is the cognate or loan of another corpus's source word**). rwḏ.w `סוֹכֵן` stays: in Gudea (*aĝrig*) and the Advice (*šatammu*) it is a sense rendering too.
3. **Loanword:** ktm.t "fine gold" = `כֶּתֶם` ★ [cognate: loanword] (§4.2, gated and always vocalized).
4. **ḫpr in the future** = `יִהְיֶה` (§4.4 amended: `נִהְיָה` has no living future).
5. **Open for part 5:** twr – 15.7 `הִנָּזֵר מִן` (with r); the sense "respect" (25.7, 25.9, 26.14, 27.12) is settled by the part-5 translator, one Hebrew if the Egyptian sense allows.
6. Fixed lines 16.12–14, 17.15–16 copied byte for byte; 13.16 = 15.21 `תועבת האל.`; 14.3 `תועבתו הגדולה`.

### 10.4 Round 4 run 3, sub 1 – Amenemope part 4 (19.10–24.20), merged 2026-10-23 (the second translator)
1. **Fixed lines (§7):** 22.5–22.8 = 23.8–23.11 (the refrain is these four lines; 22.1–4 does not repeat, §8 corrected in spirit).
2. **The court:** qnb.t = `מוֹעֶצֶת־הַשּׁוֹפְטִים` (not `בֵּית דִּין`: `דִּין` is the Hebrew cognate of Akkadian *dīnu*, §10.3.2; not `שַׁעַר`, which would manufacture Prov 22:22); smtr `חֲקִירָה`, mtr `עֵד`; mꜥbꜣ.yt "the (court of) Thirty" = `הַשְּׁלֹשִׁים` (gated by the number); wḥm.w "herald" = `מַזְכִּיר` [equivalent 2 Sam 8:16].
3. **Words:** fqꜣ `שָׂכָר` (§4.3), fꜣ.t "gift" `מַשְׂאֵת`, jnw `מַתָּנָה`; ḫtm `חָתַם` (§4.2); stꜣ "protector" = `מְגוֹנֵן` (TLA "Erlöser"; `גֹּאֵל` never, `מָגֵן` avoided); mnḫ (noun) `מַעֲלָה`, whꜣ `כִּשָּׁלוֹן`; rwj … rwj `לְחוּד … לְחוּד`; ḥrj "fear" `פָּחַד`, snḏ `חָשַׁשׁ`, mkḥꜣ `הִתְעַלֵּם`; šww `הֵרִיק`, ẖꜥꜣ `רוֹקֵן` (18.20 changed to `מרוקנת`); mꜣꜣ `חָזָה`, ptr `רָאָה`, nw `הִבִּיט`; sḏr `יָשַׁן`, qdd `נָם`; šfj.t `יְקָר` ★, nrw `מוֹרָא`; ꜥqw `פַּת`, tʾ `לֶחֶם`; wꜣḥ `שָׁת`; sbj "laugh at" `לָעַג` (Prov 17:5 `לֹעֵג`; `צָחַק` is *ṣiāḫu*'s cognate), pjṯꜣ `הִתֵּל`; qs `עֲצָמוֹת`; kꜣmn / nmw / qbqb, ꜥmꜥ.t / dḥꜣ, qd as §4.3.
4. **Settled by the coordinator (the translator's open points):** mnḫ `מַעֲלָה` beside 3.2 `מעלות` (stairs) and 3.5 `רם־מעלה` (rank) – three senses of one Hebrew noun, kept: each is the natural word and no line confuses them (noted, not a collision of one sense); 21.13 bjꜣ.t "oracle, wonder" = `מוֹפֵת?` stays (`נְבוּאָה` and `אוֹת` would import a reserved theme; the TLA's "Orakel" in the apparatus); 22.1 by its own sense, Prov 23:11 in the apparatus.

### 10.5 Round 4 run 3, sub 1 – Amenemope part 5 (24.21–28.1), merged 2026-10-23 (the second translator)
1. **twr, split by construction** (settled by the coordinator: no Hebrew verb holds all three senses): with r "keep apart from" = `הִנָּזֵר מִן` (15.7); with a direct object "respect" = `הוֹקִיר` (25.7, 25.9, 26.14); without an object "become pure" = `נִטְהַר` (27.12); noted at the lines. wꜣš "honour" = `כִּבֵּד` (26.13; ↔ Prov 14:31 `וּמְכַבְּדוֹ`).
2. **The ship words, one Hebrew each** (the translator found and fixed a collision of part 4's jmw with part 2's sk.tj): sk.tj `סְפִינָה`, kꜣr `סִירָה`, jmw `כְּלִי־שַׁיִט` (20.5), dp.t `אֳנִיָּה`; ḥmw "steering oar" `מָשׁוֹט` [2026-12-22 harmonization, renderings §15.6.8: `מָשׁוֹט־הַהֶגֶה`], ḥp.t `מְשׁוֹט־חֲתִירָה`, mḫn.t `מַעְבֹּרֶת`; 20.5–20.6 changed accordingly.
3. **Words:** ḏrḏr "stranger" = `נָכְרִי` (`גֵּר` never); ḥnq.t = `שֵׁכָר` ★ always vocalized (unvocalized it reads fqꜣ's `שָׂכָר`); šrj `זוּטָר`, kd `קָטָן`, nḏs "young, lesser" `צָעִיר` (in the age sense; §4.1's `אִישׁ פָּשׁוּט` for the commoner), ẖrd `נַעַר`; ꜣ.t "back" `גֵּו`; ḫm (noun) `בַּעַר`; šfd "book, scroll" `סֵפֶר`; splits by sense noted at their lines: wꜣḥ `חָדַל` (26.10, beside `שָׁת` 23.14), bꜥꜣ "waive (a fare)" `פָּטַר` (27.5), šdj "extract" `חִלֵּץ` (27.4).
4. **27.7** `ראה לך את שלושים הבתים האלה:` (ptr n=k = `רְאֵה לְךָ`; §6.1's `שְׁלֹשִׁים הַבָּתִּים הָאֵלֶּה` kept inside it); **27.16–17** `הנה סופר שהוא בקי במשרתו –` / `ימצא את עצמו ראוי להיות רֵעַ (המלך) […].` (`מָהִיר`, `מְלָאכָה` only in the apparatus).
5. **Gate fix:** the `יאור` licence now includes the spelling `jwtwr` (26.16; the same TLA lemma tla33370 as 27.2).

### 10.6 Review pass (a), fidelity, the whole text (2026-10-23)
1. **A converter bug found by the reviewer:** `egypt_tools.py` `_alt_gaps` printed AED's `<gap/>` between two **multi-word** analyses as `[…]`, so the drafts showed eight false lacunae and translated both analyses side by side (14.7, 16.8, 18.12, 22.2, 22.4, 23.16, 25.15, 27.8; the notes at 22.2, 22.4, 25.15 called it a scribal doubling). Fixed: every single gap inside an AM line is now ` / ` (14.10 too: the TLA's German marks no loss); each line is translated once, with the other analysis in the פירוק. 22.2 / 22.4 read "he injured me" (`פגע בי`), not the TLA's first "I injured": the man seeking a patron is the victim, and 22.8's "them" are those who harmed him.
2. Fidelity fixes: 8.4 `נלקחו` (passive sḏm=f, past), 8.19 `שנתן` (jw + sḏm=f, past circumstantial), 10.6 `אל תשמח לך` (n=k restored), 13.5 `שהוא נצמד אליו` (the relative form's subject), 16.16 `(את עצמך)` (not written). No negation or tense misread in the whole text.
3. The §9 gate sample of 18.21 aligned with the drafted line (`הנוטלת שתיים`).

### 10.7 Review pass (b), consistency (2026-10-23)
1. **Throw / leave:** ḫꜣꜥ = `עָזַב` in all its lines; ḫꜣꜥ "throw (words)" 11.17 = `הֵטִיל` (not `הִשְׁלִיךְ`, which is qmꜣm's, 9.10; qmꜣm "rush" 22.18 `הִסְתָּעֵר` by sense). Supersedes §10.2.5.
2. **wꜣḥ, split by sense:** `שָׁת` "set" (2.3, 23.14), `הִשְׁאִיר` "leave behind" (10.9), `הִרְפָּה מִן` "leave off" (26.10); `חָדַל` is jꜣb's alone (17.1). Supersedes §10.4.3 / §10.5.3 on wꜣḥ. rḏj "let" = `הִנִּיחַ` (`אַל תַּנִּיחַ`).
3. ḫꜣb "bow" = `הִרְכִּין` (5.12, 25.11); bgꜣ "be slack?" = `הִתְרַשֵּׁל` (4.10; qbb and ṯnj keep `חָלַשׁ`); 11.19 = 25.4 `איש כשיעורך`; `הַשֵּׁכָר` (9.2) and `אֵל` (18.2) vocalized.
4. **The cognate rule of §10.3.2, narrowed (the coordinator):** it applies to **loanwords and rare technical words** whose very presence would suggest a lexical contact with another language (`אָרִיס` < *errēšu*), not to the **common Semitic vocabulary** that every corpus uses for its own word: `אַלְמָנָה` (Akk. *almattu*), `שֵׁכָר` (*šikaru*), `מִדָּה` (*maddattu*), `טִיט` (*ṭiṭṭu*), `תֶּבֶן` (*tibnu*), `כָּבֵד` (*kabtu*) are shared words: in an Akkadian line they carry [cognate], in an Egyptian line [equivalent] (Egyptian has no cognate), and the comparisons with Prov 23:10, Lev 19:35, Job 33:6, Ex 5:7 stand.

### 10.8 Round 4 run 3, sub 2 – Merikare E130–138 and the Pyramid Texts 571, 486, 527, 600, merged 2026-10-23 (translator 1)
1. **Names:** Nfr-kꜣ-Rꜥ `נֶפֶרְכָּרֶע`, Mry-Rꜥ `מְרִירַא`, Nmtj-m-zꜣ=f `נֶמְתִּי־אֶם־סָאֶף`, Srq.t `סֶרְקֶת`, Atum-Khepri `אָתוּם־חֶפְּרִי`; Ḥw.t-bnw `בֵּית־הַבֶּנוּ`, sḫ.t-ḥtp `שְׂדֵה־הַקּוֹרְבָּנוֹת` (plene), nn.t `שְׁמֵי־הַמַּטָּה`.
2. **The Heliopolitan words:** psḏ.t (the Ennead) = `התשיעייה` (plene), psḏ.t ꜥꜣ.t = `התשיעייה הגדולה`, the dual `שתי התשיעיות`; bnbn = `הַבֶּנְבֶּן`; qꜣꜣ "the high hill" = `גִּבְעָה` and qꜣj = `גָּבַהּ` (the sound-pun `גבהת כגבעה`; qꜣj of nails, PT486 59, `ארך` – a split by sense); kꜣ = `כָּא`, ꜥ kꜣ = `זרוע־כָּא`; mḥr = `פירמידה` (as AM 2.9).
3. **Verbs:** wdj "put" = `שָׂם` (sharing rḏj's "put"; rḏj "give" = `נָתַן`, rḏj "let" = `הִנִּיחַ`); dr "drive away" = `הִרְחִיק` (MK E130; `הָדַף` stays ḫsf's); ḥḏj = `הִזִּיק לְ־` (MK E132, as AM); ṯs "join, tie" = `קָשַׁר` (MK E133; ṯsj "raise" = `הֵקִים`); mꜣꜣ = `חָזָה` (MK E133, as AM); dnḫnḫ = `סוֹכֵךְ`; nḏ "protect" = `שָׁמַר` (nḏ ḥr, the greeting, = `שָׁלוֹם לִפְנֵיכֶם`: a split by construction); ḫwj + ḫpr = `הֵגֵן לְבַל יִהְיֶה`; ḏꜣj "ferry across" = `צָלַח` (2 Sam 19:18). The Akkadian corpora's reservation of the root שמר (for *naṣāru* = `נָצַר`) binds Akkadian words only (§10.1.8).
4. **Nouns and particles:** ẖnnw = `מְרִיבָה`; snḏ (noun) = `יִרְאָה`; j.ḫm-sk = `בִּלְתִּי־כָלֶה`; n-ḏ.t-ḏ.t = `עֲדֵי עַד`; hꜣ = `הוֹי`; the particle m "behold" = `הִנֵּה`; sꜣ-ꜥ / zꜣw-ꜥ = `חֲלַשׁ־הַזְּרוֹעַ` in MK too.
5. **The rubric** `ḏd-mdw zp N` = `דְּבָרִים לֵאמֹר, N פְּעָמִים:` (a variant of §6.5).
6. **Ruling (the coordinator) – kꜣ.t "work" (tla163020) = `מְלָאכָה`**, not translator 1's `מפעל` (Modern "factory"): `מְלָאכָה` is the natural Hebrew for a god's or a builder's work (Ex 36 of the Tabernacle's building), and the Memphite Theology's "work" beside "Ptah rested" then shows Gen 2:2 `מְלַאכְתּוֹ` as an [equivalent] (as Akkadian *šipru*, guidelines §6.7). kꜣ.t "thought" (tla162980) keeps `מַחֲשָׁבָה` (§4.4). PT600's lines are aligned by translator 1 in its next part.
7. **The Merikare dossier aligned:** E130, E132–E136 of `../מיתוסים-אוגריתיים/3-תיק-היום-החמישי/annotated-MK.rtl.md` now carry this project's Hebrew (dr `הרחיק`, ḥḏj `הזיק ל־`, mꜣꜣ `חזה`, ṯs `קשר`, sꜣ-ꜥ `חלש־הזרוע`, the base's brackets, plene `תאוות` / `המאורעות`); its notes adjusted; `dossier_tools.py verify --strict` 0 problems.
### 10.9 Round 4 run 3, sub 2 – the Memphite Theology (1a–64), merged 2026-10-23 (translator 1)
1. **ḥtp = `נָח` in every verbal use** (MT 9, 15c, 29b, 59, 60, 61): Ptah's rest (59) is the same word as the reconciliation of Horus and Seth; the noun of the heart's content `נַחַת` (60); ḥtp / ḥtp.t "offering" = `קָרְבָּן`. The root שבת only in the apparatus.
2. **The theology's words:** kꜣ.t = `מְלָאכָה` (§10.8.6; 57 `כל מלאכה וכל חרושת`); ḥmw.t "craft" = `חֲרֹשֶׁת` (`אָמָּנוּת` would bring the loan `אָמָּן` < *ummânu*); kꜣꜣ.t "thought" = `מַחֲשָׁבָה`; wḏ.t-mdw = `צִוּוּי־דְּבָרִים`; md.t-nṯr = `דְּבַר־אֵל`; pr.t m ns = `מוֹצָא הַלָּשׁוֹן`; ꜥrqj.t = `הֲבָנָה`; mꜣṯ "devise (a name)" = `הָגָה`; the theology's heart is ḥꜣ.tj `לֵבָב` throughout (jb `לֵב` in 60–61).
3. **Verbs and nouns:** swt = `הוּא` (the independent pronoun, with El Hawary); jꜥb = `אָסַף`; dmḏ = `צֵרֵף` (smꜣ = `אִחֵד`); snsn = `הִתְחַבֵּר`; ẖnm = `דָּבַק`; wpj-ẖ.t "first-born" = `פֶּטֶר־בֶּטֶן` (Ex 13:2 `פֶּטֶר רֶחֶם` [equivalent]); jwꜥ.t / jwꜥw = `יְרֻשָּׁה` / `יוֹרֵשׁ`; msḫn.t = `אָבְנַיִם` (Ex 1:16 [equivalent]); ḫm "shrine" = `דְּבִיר`; ḏ.t "body" = `גְּוִיָּה`.
4. **Names and titles:** Zkr `סוֹכַּר` ★ (always vocalized: "sugar"); Nn.t `נוּנֶת`; Nfr-tm `נֶפֶרְתֵּם`; Wpj-wꜣ.wt `וֶפְּוָאוֶת`; Ḥw.t-kꜣ-Ptḥ `בֵּית־כָּא־פְּתָח`; njsw.t-bjtj `מֶלֶךְ־הַדָּרוֹם־וְהַצָּפוֹן`, bjtj `מֶלֶךְ־הַצָּפוֹן`; tꜣ-šmꜥw / tꜣ-mḥw `אֶרֶץ־הַדָּרוֹם` / `אֶרֶץ־הַצָּפוֹן`.
5. **Rubrics:** `ḏd-mdw X ḫft Y` = `דְּבָרִים לֵאמֹר, X אֶל Y:`; the scene labels `חוֹרוּס: הַצָּפוֹן.`; the stone's empty space (Spatium) `( )` = `(רווח ריק)`.
6. **Gates widened (the coordinator):** the `גבול` licence now includes El Hawary's spelling `ṯꜣš` (MT 9), the `דמות` licence `tj.t` (MT 53); the two `[היתר שער]` notes removed.
7. The transcription (TSV) checked against the page images at the flagged points (30b `[Stš]`, 61 `šnw.t`, 59 `Ḏḥwtj`): no error found.
### 10.10 Round 4 run 3, sub 2 – the Heavenly Cow, columns 1–48, merged 2026-10-23 (translator 2)
1. **The Cow's formulas:** `ḏd.jn ḥm n X` = `אָז אָמַר הוֹד מַלְכוּת X`; `ḏd.jn=sn ḫft ḥm=f` = `אָז אָמְרוּ נֹכַח הוֹד מַלְכוּתוֹ`; `nṯr.t tn` = `הָאֵלָה הַזֹּאת`; the aetiologies `ḫpr X pw` = `כָּךְ נִהְיָה X` (gender and number); `jy.wj m-ḥtp` = `בּוֹאִי בְּנַחַת` (the ḥtp family stays in נוח).
2. **Names:** Ꜣbw (Elephantine) `יֵב` ★ (the name of the Aramaic papyri's colony; not a biblical name); Nn-nsw (Herakleopolis) `חָנֵס` [equivalent Isa 30:4]; Jmꜣw `אִימָאוּ`; Ḥḥ.w `אֵלֵי־חֶח` ★; ḥnsktj `בַּעַל־הַצַּמָּה`.
3. **Words:** md.t "plot" = `דָּבָר` (the same lemma as AM's "word"); smꜣ `הָרַג`, šꜥ.t "slaughter" `טֶבַח`; mkj "protect" `נָצַר` (Egyptian: the Akkadian *naṣāru* reservation binds Akkadian only, §10.1.8); šbb.t "mash" `בְּלִיל` (Sekhmet "the mash of the night", 15; the beer mash, 18); sḏr.t "sleeping-draught" `מַשְׁקֵה־שֵׁנָה`; wꜣj "plot" `חָרַשׁ (רָעָה)`; wrd "be weary" `עָיֵף`; jḥ.t / jd.t `פָּרָה` / `עֶגְלָה`; ḥr.t "the upper sky" `מָרוֹם`; mnꜥ / mnꜥ.t `אָמַן` / `אוֹמֶנֶת`; ḥḥ "millions" `אַלְפֵי אֲלָפִים`; wjꜣ (the sun's bark) `צִי` ★ (Isa 33:21; every other ship word is taken, §10.5.2); ḥmy.t "rudder" `הֶגֶה` ★.
4. **Collision settled (the coordinator):** fꜣj "lift, carry" = `נָשָׂא` (21, 35 and later; fꜣj ḥr = `נָשָׂא פָּנִים`, the Hebrew idiom); rmni̯ "carry (on the shoulders)" in PT486 59–60 moves from `נשא` to `סָבַל` (`יסבלו`), a split by sense from AM's rmni̯ "remove" `הֵזִיז` (noted at the lines).
5. **Kept, recorded:** psḏ (MK E135) and sꜣ (the cow's back, HC) both `גַּב` – two Egyptian words for the same body part, never in one line; AM's ꜣ.t keeps `גֵּו`.
6. **Echo control held:** Re's change of heart is rendered only in the Egyptian's words (15 "Do not diminish them!", 20 "I will protect mankind from her", 27 "my heart is very weary of being with them"); the beer "fills" the fields (mḥ `מִלֵּא`); the flood only in the notes. The Tutankhamun shrine has nothing of 1–48 (Hornung p. 33: only his verses 202–234, 306–312 and the cow's picture); its differences in the cow drawing (44–48) are noted from Hornung's notes 114–120.
### 10.11 Round 4 run 3, sub 2 – the Heavenly Cow, columns 49–95, merged 2026-10-23 (translator 2)
1. **The ba:** `בָּא` ★, plural `בָּאִים` ★ (`בָּאוֹת` rejected); `הַבָּא` and its prefixed forms always vocalized; `אֵלוֹ` "his god" vocalized.
2. **Serpents and magic:** ḥfꜣw / ḥfꜣ.t = `נָחָשׁ` (the dossier's comparison word for every culture's serpent; `תַּנִּין` never); msḥ.w `תִּמְסָחִים`; ḥkꜣ.w "magic" = `קְסָמִים`; the TLA's "magician" lemma = the god `חֶקָא` where it is one being (60, 87–90), `קוֹסְמִים` in the plural (95) – a split by number, recorded; ꜣḫ.w "spells, efficacy" = `סְגֻלּוֹת`.
3. **Thoth and the court:** s.tj "deputy" = `מְמַלֵּא־מָקוֹם` (keeps the pun on s.t `מָקוֹם`); ṯꜣtj = `וְזִיר` (the cross-corpus word of *sukkallu*: [equivalent] here); the second ibis word and the baboon word transliterated (`תְּחֶנִי`, `עַנְעַן`; `בַּבּוּן` is AM's jꜥnꜥ).
4. **Purity:** wꜥb = `טָהוֹר` (AM 27.12's twr "become pure" `נִטְהַר` shares the root: kept, two Egyptian words of purity, never in one line); bd "natron" = `בֹּרִית` (Jer 2:22; `נֶתֶר` kept free); j-gr.t "the silent land" = `הַשּׁוֹתֶקֶת` (the root of AM's gr `הַשּׁוֹתֵק`); ẖr.t-nṯr = `נַחֲלַת־הָאֵל`.
5. **Eternity:** nḥḥ / ḏ.t = `נֶצַח` / `עַד`; as two divine names `נֶצַח וָעַד`. Column 49 `jw=j jm=j` "I am there (as) I" = `אֲנִי (הוּא) אֲנִי` (Hornung's "Ich bin, der ich bin" has a verb and a relative the Egyptian lacks; Ex 3:14 in the apparatus).
6. **Gate widened (the coordinator):** `השיג` (Hifil of נשג "reach") is no longer caught by the סוג / נסג gate; it is licensed by pḥ "reach" (MK E138, HC 29, 94) in its own gate.
7. Part 1 aligned by the translator: 26 `*המצב*?`, 28 `שולט` (`שַׁלִּיט` is ḥqꜣ's word).
### 10.12 Review pass (b), consistency, projects 2–3 (2026-10-24)
1. **New fixed words** (each the earlier text's word where one existed): šꜣs "hasten" `שׁוּט` (HC 17, 57; `רוּץ` stays sjn's); wḏꜣ "go, proceed" `נָסַע` (MT 28b, HC 33; `הָלַךְ` is šm's); ꜥḥ "palace" `אַרְמוֹן` (MT 64, HC 34), stp-sꜣ `בֵּית־הַמֶּלֶךְ`, šny.t `חָצֵר`; wpj "judge between" `פָּסַק (בֵּין)` (MT 7, 12a; AM 8.12); swḏ "hand over" `מָסַר` (MT 53; AM 21.17); smn `קָבַע` (HC 85; AM, PT486); ḥꜣw "abundance" `שֶׁפַע` (HC 81; AM); jḫ.t "property" `רְכוּשׁ` (HC 83; AM); ꜣḫ.w (HC 57) `גְּבוּרוֹת` (`סְגֻלָּה` is the law corpus's cognate of *sikiltu*: §10.11.2's `סְגֻלּוֹת` withdrawn); ḫw "deeds" `מַעֲלָלִים` (HC 35; the root זמם is MK E136's ẖꜣk.w-jb); njsw.t paired with bjtj = `מֶלֶךְ־הַדָּרוֹם` (MT 4, 8; the title njsw.t-bjtj `מֶלֶךְ־הַדָּרוֹם־וְהַצָּפוֹן` as §10.9.4); sꜣ-Rꜥ `בֶּן רַא` (MT, HC 95); mꜣꜣ `חָזָה` (HC 74, as §10.8.3).
2. **Splits by sense, recorded at the lines:** njs `קָרָא` / `הִכְרִיז`; šdj `קָרָא` / `חִלֵּץ`; qmꜣ `יָצַר` / `הִשְׁלִיךְ` (qmꜣm, AM 9.10); ḫpš `שׁוֹק` / `כָּתֵף`; spr `הִגִּיעַ` / `הִתְיַצֵּב`; pḥ `הִגִּיעַ` / `הִשִּׂיג`; ḥꜣ `סָבִיב` / `מֵאֲחוֹרֵי`.
3. **Two lemmas in one Hebrew word, kept (never in one line):** wꜣj / ḥrj `רָחוֹק`; zꜣw / nḏ `שָׁמַר` (one line has both since 2026-11-15, PT 224.4 = 224.18 `שמור על ילדיך! הישמר לך`: the binyan keeps them apart, §13.7); šww (AM 13.3) / sšp `אוֹר`; bw / s.t `מָקוֹם`; md.t / jḫ.t `דָּבָר` (besides §10.10.5, §10.11.4).
4. **Spelling:** the formula of §6.5 keeps the fixed spelling `דברים לאמר:` (the verifier's form, the biblical spelling of the infinitive); elsewhere the plene `לאמור` (AM, HC) – both accepted. Plene in vocalized words: `שְׂדֵה־הַקּוֹרְבָּנוֹת`, `קורבן`, `אוֹדֶם`, `אמיתי` (§4.1's `אֲמִתִּי` strips to the plene `אמיתי` in drafted lines).
5. **Changed (2026-10-30 harmonization, row 8):** ẖr.t-nṯr = `חֶלְקַת־הָאֵל` (HC 93; was `נַחֲלַת־הָאֵל`, kept here earlier by the coordinator): *ẖr.t* is "portion, possession"; `נַחֲלָה` is the Ugaritic *nḥlt*'s cognate (Mot's land, KTU 1.4 VIII), and `נַחֲלַת ה'` would read as the biblical inheritance (a false echo). **Kept (the coordinator, §10.7.4):** MT's `פֶּטֶר־בֶּטֶן` (common Hebrew, not a loan or rare technical word).
### 10.13 The fifth-day dossier's Egyptian additions (WC: pWestcar, the wax crocodile; AP: pBremner-Rhind, Apophis), 2026-10-24
In `../מיתוסים-אוגריתיים/3-תיק-היום-החמישי/` (KEYs `WC`, `AP`), following this corpus: msḥ `תִּמְסָח`, ḥf / ḥfꜣw `נָחָשׁ`, Re `רַא` ★, ḥry-tp `חַרְטֹם` [cognate: loanword] (the full title `הַכֹּהֵן־הַקּוֹרֵא הַחַרְטֹם`), ḫꜣꜥ "throw" `הֵטִיל` (§10.7.1), ḫpr m `נִהְיָה לְ־`, šꜣs `שׁוּט` (§10.12.1; its past `שָׁט` shares the letters of MK E133's sqdj `שָׁט` "sails" – two verbs, never in one line), sḏ.t `שַׁלְהֶבֶת`, ḫ.t `אֵשׁ`, sḫr "overthrow" `הִכְרִיעַ`, mḏꜣ.t "book" `מְגִלָּה`; new: mnḥ "wax" `שַׁעֲוָה`, š "lake" `אֲגַם`, ḏꜣ.t "depth" `עֹמֶק`, ḥry-pr "steward" `סוֹכֵן הַבַּיִת`, hbnj `הָבְנִים` [cognate: loanword, Ezek 27:15]. The dossier's own gates check them.

- **2026-10-30 harmonization** (`../harmonization--2026-10-30.md`, row 8): ẖr.t-nṯr = `חֶלְקַת־הָאֵל` (was `נַחֲלַת־הָאֵל`; §10.12 item 5). Changed line: HC 93 `חי בנחלת־האל` → `חי בחלקת־האל` (gloss and note; the parallels indexes rebuilt).

## 11. The tales and Book of the Dead 125 (Round 5 run 6, 2026-10-31; fixed by the coordinator before the first line)

**Why here, not a new corpus.** The tales share this corpus's language (Middle Egyptian: Sinuhe, the Shipwrecked Sailor,
Westcar, BD 125; Late Egyptian: the Two Brothers, as Amenemope), its base (AED-TEI), its tool and its renderings; BD 125's
forty-two denials are the other face of Amenemope's ethics ("no one is sinless"), and Westcar's wax crocodile is
already in the fifth-day dossier from this corpus's words. A new corpus would have duplicated the renderings and
opened splits for the lead to harmonize; the folder name stays (renaming breaks the print stubs), `corpus.md` says
that it now holds the tales too.

### 11.1 The texts (KEYs)
| KEY | Text | Base (AED-TEI) | Lines (labels) | Project |
|---|---|---|---|---|
| TB | The Tale of the Two Brothers, pD'Orbiney (pBM EA 10183) recto, Late Egyptian, c. 1200 BCE (Seti II) | `AED-TEI/Two-Brothers--pDOrbiney-BM-EA-10183/` | 185 (page,line `1,1`–`19,10`, the colophon `20,1`) | `4-מעשה-בשני-האחים/` |
| WE | The Tales of pWestcar (pBerlin P 3033), the end of a tale, the tales of Nebka's and Snefru's time, Djedi, the birth of the three kings | `AED-TEI/Westcar--pBerlin-P-3033/` | 305 (`1,1-11`, `1,12` … `12,25`) | `5-פפירוס-וסטקר/` |
| BD | The Book of the Dead, chapter 125 (the hall of the Two Truths, the negative confession), pNu (pBM EA 10477), 18th dynasty | `AED-TEI/BD-125--pNu-BM-EA-10477/` (+ pJuja, pMaiherperi: `data BD --wit`) | 115 (`1`–`115`) | `6-ספר-המתים-של-נו/` |
| SI | The Story of Sinuhe: R 1–23 (pBerlin P 10499, the opening lost in B), then B 1–311 (pBerlin P 3022) | `AED-TEI/Sinuhe--pBerlin-P-10499-R/`, `…-3022-B/` (+ the Ashmolean ostracon AOS: `--wit`) | 334 (`R1`–`R23`, `B1`–`B311`) | `7-סינוהה/` |
| SS | The Shipwrecked Sailor, pPetersburg 1115 | `AED-TEI/Shipwrecked-Sailor--pPetersburg-1115/` | 191 (`1`–`189`, `30-31`, `40-41`) | `8-המלח-הנטרף/` |

Sinuhe: R 24 = B 1 (`njs.n=tw n wꜥ jm …`); B's Amherst fragments (`Am.`, `An.` …: its lost start, parallel to R)
and AOS (the Ramesside ostracon, nearly the whole text) are witnesses for the apparatus. **pWestcar 2,21–4,7** (the
wax crocodile, 27 lines) is the fifth-day dossier's excerpt WC: the WE file copies the dossier's `>` lines byte for
byte (`verify WE` checks it); the dossier is **not** edited from here: a revision is written in the WE entry as
`[סטייה מן התיק: <reason>]` and listed for the lead.

### 11.2 Names (★ = always vocalized)
| Egyptian | Hebrew | Notes |
|---|---|---|
| Jnpw (Anubis, the elder brother) | `אַנוּבִּיס` | the Greek form (familiar); the god's name, borne by a man |
| Bꜣtꜣ (Bata, the younger) | `בָּטָה` | a god of Saka (the 17th nome); "the ba of the land"? (a note) |
| Ḫnmw (Khnum) | `חְנוּם` (§3.1) | he "builds" Bata a wife (qd = `בָּנָה`: Gen 2:22 `וַיִּבֶן` [equivalent], §11.3) |
| the Seven Hathors (Ḥw.t-Ḥr 7) | `שֶׁבַע הַחַתְחוֹרוֹת` | the fate-decreeing goddesses |
| pꜣ jn.t pꜣ ꜥš (the Valley of the Cedar) | `עֵמֶק הָאֶרֶז` | ꜥš = `אֶרֶז` [equivalent] (the conifer of Lebanon; cedar / pine / fir debated: a note) |
| Snfrw, Ḫwfw, Ḏd-f-Rꜥ, Ḫꜥ-f-Rꜥ, Bꜣw-f-Rꜥ, Ḥr-ḏd-f | `סְנֶפְרוּ`, `ח׳וּפוּ`, `גֶ׳דֶפְרַא`, `חַעֶפְרַא`, `בָּאוּפְרַא`, `חוֹרְגֶ׳דֶף` | Khufu: Herodotus's Cheops (a note); ḫ = ח (§2.2), `ח׳` only to tell Khufu from a Hebrew word |
| Nb-kꜣ, Ḏsr, Ḏd(j), Wbꜣ-jnr, Ḏꜣḏꜣ-m-ꜥnḫ | `נֶבְּקָה`, `גֶ׳וֹסֶר`, `גֶ׳דִי`, `וֶבָּאוֹנֶר` (the dossier's), `גָ׳אגָ׳אאֶמְעַנְח` | |
| Rd-ḏd.t; Wsr-kꜣ=f, Sꜣḥ-Rꜥ, Kꜣkꜣj | `רוּדְגֶ׳דֶת`; `וֹסֶרְכָּאֶף`, `סָאחוּרַא`, `כָּאכָּאי` | the three kings' mother and the kings |
| Zꜣ-nh.t (Sinuhe) | `סִינוּהֶה` | "son of the sycamore" (a note); the Hebrew usage |
| Z-n-wsr.t, Jmn-m-ḥꜣ.t | `סֶנוּסֶרֶת`, `אַמֶנֶמְחַת` | `שְׂנֻסֶרֶת` rejected |
| Rṯnw (Retjenu), Jꜣꜣ (Yaa), Qdm (Qedem), Kpnj (Byblos) | `רֶצֶ׳נוּ`, `יָאָא`, `קֶדֶם` ★, `גְּבַל` ★ (until 2026-12-25 `כֶּפֶּנִי`) | Qedem: the Bible's `קֶדֶם` (Gen 25:6, 29:1 `אֶרֶץ בְּנֵי קֶדֶם`) [equivalent], always vocalized ("east, before"); Byblos = `גְּבַל` (Ezek 27:9) in the note |
| ꜥmw-nnšj (Ammunenshi) | `עַמּוּנֶנְשִׁי` | the West Semitic name in the note (*ʿAmmu-…*) |
| ꜥꜣm.w (Asiatics) | `הָעַאמוּ` | transliterated (a people word; "Asiatics" a note); not `עַם`, not `כְּנַעֲנִים` |
| ḥqꜣ (ruler) | `שַׁלִּיט` (§10.11.7) | `ḥqꜣ ḫꜣs.wt` "ruler of the foreign lands" = `שַׁלִּיט אַרְצוֹת־הַנֵּכָר` (the source of "Hyksos": a note) |
| the island's serpent (SS) | `הַנָּחָשׁ` | ḥfꜣw = `נָחָשׁ` (§10.11.2; the dossier rule) |
| the "Lord of Punt" (SS), Pwnt | `פּוּנְט` | |
| Wsjr NN (BD: "the Osiris Nu") | `אוֹסִירִיס נוּ` | the dead man becomes "an Osiris" (a note); the scribe's lost name `[…]` |

### 11.3 Key terms (one Hebrew per lemma; first the Bible-sensitive ones)
| Egyptian | Hebrew | Tag / note |
|---|---|---|
| sḏr "lie, sleep"; nk "copulate" | `שָׁכַב`; `שָׁכַב עִם` | the only words for the root שכב (gate): Gen 39:7, 12 `שִׁכְבָה עִמִּי` [equivalent] |
| ḥbs "clothes, garment" | `בֶּגֶד` / `בְּגָדִים` | the only word for `בֶּגֶד` with dꜣjw, mnḫ.t (gate); Gen 39:12–18 [divergence]: no garment in the wife's hand in TB |
| qd "build" | `בָּנָה` | as AM; Khnum "builds" a wife (Gen 2:22 [equivalent]) |
| ḥm.t "wife, woman" | `אִשָּׁה` | ḥm.t ṯꜣy "a man's wife" = `אֵשֶׁת אִישׁ` (Lev 20:10 [equivalent]) |
| ḥm=f; pr-ꜥꜣ | `הוֹד מַלְכוּתוֹ`; `פַּרְעֹה` [cognate: loanword] | as §4.2 (TB writes pr-ꜥꜣ 17 times: the Bible's own word for the king, from this period) |
| ꜥḥꜥ.n (narrative) | `וְאָז` (the dossier's WC `ואז`) | `ḏd.jn X` = `אָז אָמַר X` (§10.10.1) |
| bjꜣ.yt "wonder, marvel" (WE) | `פֶּלֶא` | Ex 15:11 `עֹשֵׂה פֶלֶא` [equivalent] |
| ḥkꜣ.w "magic"; šdj "recite" | `קְסָמִים` (§3.1); `קָרָא` (§10.12.2) | |
| ẖry-ḥb (ḥry-tp) | `הַכֹּהֵן־הַקּוֹרֵא (הַחַרְטֹם)` | the dossier's; ḥry-tp = `חַרְטֹם` [cognate: loanword], Ex 7:11 |
| msḥ | `תִּמְסָח` | never `תַּנִּין` (§5.1) |
| mw "water"; š "lake" | `מַיִם`; `אֲגַם` | the dossier's |
| mꜣꜥ.t; jzf.t; wꜥb | `אֱמֶת`; `עָוֶל`; `טָהוֹר` | §4.1; jzf.t (the opposite of Maat) = `עָוֶל` (Deut 32:4 `אֵין עָוֶל` in the note); wꜥb as HC (§10.11.4); `נָקִי` never in a tale (gate) |
| BD's `n jri̯=j X` | `לֹא עָשִׂיתִי X` | the negated past; one Hebrew verb per Egyptian verb through the 42 denials |
| smꜣ "kill"; ṯꜣw/jṯꜣ "steal"; grg "lie" | `הָרַג`; `גָּנַב`; `כָּזָב` (§11.6: ꜥḏꜣ keeps `שֶׁקֶר`) | Ex 20:13–16 [equivalent] in the apparatus; `רָצַח`, `נָאַף`, `חָמַד` never (gate) |
| nmḥ; ꜥwꜣ "rob"; nḥm "take away; save" | `דַּל` (§4.3); `גָּזַל`; the translator fixes nḥm (precedent AM 1.11 `להצילו`), by sense if needed, recorded | |
| wsḫ.t (hall) n.t Mꜣꜥ.tj | `אוּלַם שְׁתֵּי הָאֱמֶת` | "the Two Truths": a note |
| ḥsb qd.w "the reckoning of characters" | `חֶשְׁבּוֹן הַמִּדּוֹת` | |
| ḫꜣs.t | `אֶרֶץ־נֵכָר` (TB, SI); `מִדְבָּר` where the sense is desert (HC) | split by sense, recorded at the lines (§11.13.1) |
| the seven species (SI B81–83) | dꜣb `תְּאֵנָה`, jꜣrr.t `עֲנָבִים`, jrp `יַיִן`, bj.t `דְּבַשׁ`, bꜣq `עֲצֵי־הַשֶּׁמֶן` (§11.13.4) / ḏd.t `זַיִת`, jt `שְׂעוֹרָה`, bd.t `כֻּסֶּמֶת` | Deut 8:8 [equivalent]: each word gated to its Egyptian word |
| tꜣ pw nfr (SI B81) | `אֶרֶץ טוֹבָה הִיא` | nfr = `טוֹב` (§5.2): Deut 8:7 `אֶרֶץ טוֹבָה` [equivalent] |
| qrs "bury", qrs.w "burial", wt "coffin" | `קָבַר`, `קְבוּרָה`, `אָרוֹן` | Gen 50:26 `וַיִּישֶׂם בָּאָרוֹן` [equivalent]; Gen 47:30, 50:5 (burial in the homeland); ḏbꜣ.t (chest, coffin) = `תֵּבָה` only (§4.2) |
| jꜣw.t "old age"; ḥꜣ.t-zp / rnp.t | `זִקְנָה`; `שָׁנָה` | Djedi's 110 years (WE 7,2): Gen 50:26 `בֶּן מֵאָה וָעֶשֶׂר שָׁנִים` [equivalent: the Egyptian ideal life span] |
| kꜣ, bꜣ | `כָּא` ★, `בָּא` ★ | §3.1 |

### 11.4 Reserved and gated in the tales (`TALES` in `egypt_tools.py`; added to §5)
Never in a tale line: the roots מאן / סרב (Gen 39:8), חרה (39:19), `סֹהַר` (39:20), `עִבְרִי`, the root בקע (Ex
14:16, 21), `נֵד` (Ex 15:8), the root גזר (Ps 136:13), the roots רצח / נאף / חמד (Ex 20), `נָקִי` and `בַּר לֵבָב`
(Ps 24:4), `נֶשֶׁךְ` / `תַּרְבִּית` (Ps 15:5), `אוֹנִי` (Deut 26:14), the root בער (Deut 26:13), `זָבַת` (Ex 3:8). Only for
their Egyptian word: the root שכב (sḏr, nk), `בֶּגֶד` (ḥbs …), the root צחק (sbṯ), `חוֹמָה` (jnb, sbtj), `יַבָּשָׁה` /
`חָרָבָה` (šwi̯, wšr), `נָחָשׁ` (ḥfꜣw …), the Deut 8:8 words (`תְּאֵנָה` dꜣb, `גֶּפֶן` / `עֲנָבִים` jꜣrr.t, `דְּבַשׁ` bj.t,
`זַיִת` ḏd.t / bꜣq). And everything of §5.1–§5.2.

### 11.5 Formulas
1. BD 125 B (21–62): `j X pri̯ m Y n jri̯=j Z` = `הוֹ X, הַיּוֹצֵא מִ־Y: לֹא עָשִׂיתִי Z.` (the vocative `j` = `הוֹ`, §3a;
   `pri̯ m` = `הַיּוֹצֵא מִ־`; the denial's verb by its own Egyptian verb). Fixed by its first line (21); checked by the
   verifier's formula (`הו … היוצא`).
2. BD 125: `jw=j wꜥb.kw` (×4) = `טָהוֹר אֲנִי` (the `zp-4` "four times" as `(אַרְבַּע פְּעָמִים)`).
3. Westcar's royal decree after each wonder (1,17ff., 4,17ff., 6,22ff.): fixed by its first drafted copy; the later
   copies copy it (`verify` lists differences).
4. Sinuhe's letter formula and the king's epithets: fixed by their first copy.
5. `ḏd.jn X` = `אָז אָמַר X`; `ꜥḥꜥ.n sḏm.n=f` = `וְאָז` + past (§3a).

### 11.6 Round 5 run 6 – TB part 1 (1,1–9,9), merged 2026-10-31 (translator 1)
1. **Kinship:** ꜥꜣ / šrj (the elder / younger brother) = `הַגָּדוֹל` / `הַקָּטָן` (Gen 27:15's pair; `קָטָן` "child" keeps the
   pun of 1,1–1,2); AM's `זוטר` stays for the social sense; AM 2.13 ktj `הקטן` – two lemmas, never in one line (kept).
2. **grg "lie" = `כָּזָב`** (TB 7,4, 7,8; BD 29 `n ḏd=j grg` follows), ꜥḏꜣ "false" = `שֶׁקֶר` / ꜥḏꜣ "the false one" `הַשַּׁקְרָן`
   against mꜣꜥ.tj `הָאֲמִתִּי`.
3. **Late Egyptian particles:** wn.jn / ꜥḥꜥ.n = `וְאָז` + past; ḫr-jr-m-ḫt = `וְאַחֲרֵי כֵן`; j.n=f = `– כָּךְ אָמַר לוֹ`; ḫr =
   `הֲרֵי`; js / jstw = `וְאָכֵן`; jḫ = `אֵפוֹא` (interrogative `מָה`); wꜥ-n (the indefinite article) not translated.
   **Collision settled (the coordinator): ḫr-jr = `וְהִנֵּה`** (the topicalizing `jr` = `הִנֵּה`, §3a), because `וּבְכֵן` is fixed
   for AM's ḫr-rʾ-ꜥ (§3a); ḫr-rʾ-ꜥ "still" (TB 8,6) = `עוֹד` by sense. TB part 1's `ובכן` for ḫr-jr changes in part 2's pass.
4. **Fixed narrative strings (copied at every repetition):** the dawn `וְאַחֲרֵי כֵן – הֵאִירָה הָאָרֶץ, וְיוֹם שֵׁנִי נִהְיָה –`;
   `יָמִים רַבִּים אַחֲרֵי זֶה`; `כְּמִנְהָגוֹ שֶׁל כָּל יוֹם`; `נִהְיָה … כִּנְמַר־הַדָּרוֹם`; `בּוֹא, נַעֲשֶׂה לָנוּ [שָׁעָה], נִשְׁכַּב` (3,7;
   5,1 and 7,6 without `לנו`); `אֶצְלִי כְּמִנְהַג אֵם / אָב` (3,9–3,10; 5,2; 7,4–7,5).
5. **Words:** mḥ m "seize" `אָחַז`; wꜥr "flee" `בָּרַח`; rḫ (sexually) `יָדַע`; qd `בָּנָה`, jrj `עָשָׂה` (9,6 / 9,7: the command
   and the execution differ in the Egyptian); hꜣy `בַּעַל`, ꜥḥꜣwtj `גֶּבֶר`, ꜥḏd `עֶלֶם`, jhꜣ.t `רֶפֶת`, jḥ `בָּקָר` / jḥ.t `פָּרָה`,
   mnjw `רוֹעֶה`, jꜣw.t "herd" `עֵדֶר` (≠ jꜣw.t "old age" `זִקְנָה`), ẖdb `הֵמִית`, njwj `חֲנִית`, dm.t `חֶרֶב`, bḫn `מִבְצָר`; ḥm.t
   and s.t-ḥm.t both `אִשָּׁה` (kept: one meaning).
6. **Names:** Rꜥ-Ḥrw-ꜣḫ.tj `רַא־חַרְאַחְתִּי`; Pꜣ-Rꜥ `רַא`.
7. **Gate fixed (the coordinator):** `לברוח` and `מרוח` are no longer read as `רוח` (the prefix class); `השבת` "you returned"
   still trips the שבת gate: write another form or an `[היתר שער]`.

### 11.7 Round 5 run 6 – TB part 2 (10,1–20,1), merged 2026-10-31 (translator 1)
1. y~mꜥ "sea" = `יָם` [cognate: a Semitic loanword in Late Egyptian; the god Yam in the note].
2. ꜥḥꜣ by sense: "fight" `נִלְחַם`, "quarrel" `רָב`; jrj-ꜥḥꜣwtj "adversary" `בַּעַל־רִיב`.
3. Cult: ꜥbt `מִנְחָה`, wdn `זֶבַח`, mꜣꜥ "offer" `הִקְרִיב`, hrw nfr `יוֹם טוֹב`.
4. Court: špsj.t `גְּבִירָה`, jrj-pꜥ.t `נָסִיךְ`, zꜣ-nsw `בֶּן־הַמֶּלֶךְ`, jmj-rʾ mšꜥ wr `הַמְּמֻנֶּה עַל הַצָּבָא הַגָּדוֹל`; the
   impersonal tw "one" for the king = `(הַמֶּלֶךְ)`.
5. Splits by sense: šrj.t "daughter" `בַּת` (šrj `קָטָן`); wpj "open (the heart)" `גִּלָּה`.
6. Gates fixed (the coordinator): the `זבת` gate takes only `ו` as a prefix (`הכוזבת` "the liar", 17,6); the `ענבים` licence
   includes the spelling `jꜣ~jr` (13,8); the two `[היתר שער]` notes may go.

### 11.8 Round 5 run 6 – WE part 1 (1,1-11–4,17), merged 2026-10-31 (translator 2)
1. **The royal decree after each wonder** (fixed by 1,12–1,17, copied at 4,12–4,17; binding for 6,22ff. and the later
   wonders, only the names and brackets change): `אז אמר הוד מלכות מלך־הדרום־והצפון X אמיתי־הקול: תן שיתנו תקרובת: לחם
   אלף, שֵׁכָר – כדים מאה, שור אחד, קטורת – כדורים שניים, למלך… ; וכן לגרום שיתנו עוגה אחת, שֵׁכָר – קנקן אחד, בשר – נתח
   גדול, קטורת – כדור אחד לכוהן־הקורא החרטום Y, ראיתי את מעשהו [2026-12-22 harmonization, renderings §15.6.8: `חזיתי את מעשהו`] של דעת. אז עשו כמצוות הוד מלכותו, כולן.`
2. **Narrative:** `X pw jri̯.n Y` = a plain past verb; ḫr-m-ḫt `ואחרי`; jst `והרי`; the jn-cleft `X הוא ה…`; ḏi̯=j sḏm `אשמיע`;
   jt (forefather) `אב`; the dawn as TB's string without `כן`; `שָׁטָה` / `שָׁטוּ` always vocalized (`שִׁטָּה` gate).
3. **Words:** mꜣꜥ (offering) `תקרובת`, sntr `קטורת`, šzp.t `ביתן`, wbꜣ.yt `משרתת`, pds `ארגז` (`תֵּבָה` only ḏbꜣ.t), wn.t `דְּבִיר`,
   ḥw.t-nṯr `בית־האל`, ẖnw `הבירה`, jtrw `יאור` [loanword]; splits by sense recorded at the lines: jṯj `תפס`/`לקח`,
   rḏj `נתן`/`גרם`/`שם`, ꜥḥꜥ `קם`/`חיכה`, wꜥb `טהור`/`רחץ`.
4. **Gate fixed (the coordinator):** `לשבת` "to sit" is allowed where the line has ḥmsj.
5. The 27 dossier lines (2,21–4,7) copied byte for byte by script; no pending dossier revision.

### 11.9 Round 5 run 6 – WE part 2 (4,18–7,26), merged 2026-10-31 (translator 2; review passes pending)
1. The third decree (6,17–6,22) copies §11.8.1 with the Egyptian's three differences (recorded at the lines).
2. The lake (6,8–6,12): `שם חצי מי האגם על האחד מהם`, `נהפך`; no Ex 14 word in the lines (Ex 14:21–22 [divergence] in the apparatus).
3. Words: `מקום־רענון` / `התרענן`, pr-nswt `בית־המלכות`, `סירה`, ꜥḥꜥ.w `אניות`, `נערה`, `חתר` / `חתירה`, `תליון־הדג`, mfkꜣ.t `טורקיז`,
   `סופר־המגילה`, Ḏd-Snfrw `גֶ׳דֶד־סְנֶפְרוּ`, ꜣḫ.t (the pyramid) `אופק`, `כיסא־משא`; nfr by sense `טוב` / `יפה` (a split, recorded:
   the טוב gate licenses both); šꜣs `שָׁט` throughout.
4. **Kept (the coordinator):** wsr "oar" (WE) and AM's ḥmw "steering oar" both `משוט` – never in one line; to be reviewed at the lead's harmonization [2026-12-22 harmonization, renderings §15.6.8: done: ḥmw = `מָשׁוֹט־הַהֶגֶה`, wsr `משוט`].
5. Gate trap: `ולבסוף` "finally" trips the סוף gate – write `ובאחרונה` (no gate change: `סוף` must stay licensed by ṯwfj).

### 11.10 Round 5 run 6 – WE part 3 (8,1–12,25) and the three passes over WE, merged 2026-11-01 (translator 2)
1. No decree after Djedi's wonder (the tale moves to the prophecy); his rations (9,20) repeat the decree's list.
2. The three births (10,7–11,3) fixed at the first copy and copied twice; the name puns kept in the lines (wsr `תתחזק` /
   `וֹסֶר־רֶף`, sꜣḥ `תבעט` / `סָאחוּרַא`, kkw `תחשיך` / `כָּאכָּאי`).
3. Court address `הו הריבון, חיים, שלום, בריאות, אדוני` (jty `ריבון`); rmṯ `בני האדם`, ꜥw.t `צאן` (Merikare E130); ẖrd `ילד` in the
   tales (AM's `נער` stays); msj `ילד` / `הוליד` (`יצר` only qmꜣ); ḫtm: the verb `נעל`, the noun `חותם` [loanword].
4. Words: `אווז`, `אולם־העמודים`, `אסיר` / `בית־הכלא`, ḫsbḏ `ספיר` (lapis, the cross-corpus rule), jt `שעורה`, `כתר`, `לבנה`,
   `קולר־מנת`, `מנענעים`; ꜥfd.t and pds both `ארגז` (kept: never in one line).
5. Gate traps (no change; vocalize): `בְּעוֹר` "in leather" (the עִוֵּר gate), `הָאֵלֶּה` "these" in a line with nṯr, `ייטב` (write another form).

### 11.11 Round 5 run 6 – BD 125 (1–115), merged 2026-11-01 (translator 3)
1. **The formula** `הו X, היוצא מ־Y: לא …` on the 40 lines with pri̯ m; 58 and 62 (no pri̯ m in Nu) `הו X: לא …`.
2. **The denial verbs** (one Hebrew per Egyptian verb in both confessions; the full table in `6-ספר-המתים-של-נו/project.md`):
   jri̯ `עשה`, smꜣ `הרג`, ṯꜣw `גנב`, ꜥwꜣ `גזל`, ḏd grg `אמר כזב`, nk `שכב עם` (nkk `נשכב`), dꜣdꜣ `זנה`, thj `עבר על` (Deut 26:13
   `לֹא עָבַרְתִּי` [equivalent]), ḫbj `גרע`, ḥḏj `הזיק` (AM 17.19), nḥm `נטל` / "save" `הציל`, ꜥwn `בצע` (AM 10.10), šnṯ `גידף` (šnṯ.t
   `ריב`), sꜣt `פגם` (HC 83), ꜥm-jb `בלע לב`; smj `הגיד (על)`; ḥrw "fear" `פחד`; tꜣ "be hot" `רתח` (the `חם` gate is šmm's).
3. **The judges** as hyphenated names without the article (`רחב־צעדים`, `חובק־שלהבת`, `בולע־צללים` …); opaque names transliterated.
4. **Purity:** wꜥb `טהור`, ꜥbw `זוך`, twr `מזוקק` (three words). **The door:** `דלת`, `מזוזות`, `משקוף`, `בריחים`, `שוער`, `רצפה`.
5. **Settled (the coordinator):** Herakleopolis Nn-nsw = `חָנֵס` (the Cow's form, §10.10.2; BD 18, 29 changed from `נֶן־נֶסוּ`);
   qd.w `חשבון המידות` beside dbḥ `מִדָּה` (AM) kept – one Hebrew for two lemmas, never in one line (open for the lead).
6. **Gates fixed:** `משקוף`, `מרוחה` exempted (the קוף / רוח prefix classes); the `זית` licence takes pNu's spelling `bq`. The
   place names `בָּאחוּ`, `מחֶם`, a name with `חרי` pass by `[היתר שער]`.

### 11.12 Round 5 run 6 – the Shipwrecked Sailor (1–189), merged 2026-11-01 (translator 4)
1. **Frame and court:** šms.w `מלווה`, ḥꜣ.tj-ꜥ `נגיד` (as Sinuhe); jqr `מצוין` (mnḫ keeps `מעולה`) – one word ties 1, 183, 188.
2. **The sea:** wꜣḏ-wr `הירוק־הגדול` (literal; `ים` is the Semitic loanword y~mꜥ's, §11.7); nšnj "storm, rage" `רוגז` (`זעם` is
   qnd.t's – since the 2026-12-19 harmonization ꜣd's, qnd.t is `כעס`, §14.6; `זעף` would pre-empt Jonah 1:15, left to the apparatus).
3. **Verbs:** hꜣi̯ `ירד` everywhere (the star "came down", 129–130: no Isa 14:12 `נָפַלְתָּ` in the line); sbṯ `לעג` (as AM 24.9:
   the corpus precedent wins over the tale gate's licence for `צחק`); rḏj "put" `הוּשַׂם`; zbj-n-sḏ.t `שילוח־לשלהבת`; dp "taste" `טעם`.
4. **Fixed by the consistency pass against the parallel texts:** zꜣtw `רצפה` (BD 111), sr `הכריז` (BD 50), zb.t `משלוח` (WE's qnj
   `מטען`), gs.w-pr `בתי־הפולחן`, jbj `אִיבִּי` (transliterated; `משחה` is HC's mrḥ.t), šdj "draw out" `שלף`.
5. **Repeated passages** copied byte for byte (26–41 = 89–110; 67–71 = 81–85) and the promise / fulfilment pairs (140–141 → 162–163,
   143–144 → 176, 5 → 171). The colophon (186–189) is the formula of Sinuhe B 311: aligned there.
6. **Kept:** pḥ and spr both `הגיע` in SS (never in one line; `השיג` stays licensed for pḥ where a translator wants it).
7. **Gates fixed:** the `קוף` licence takes the spelling gwf (165); the שחת gate no longer reads the construct `משחת` "ointment of".

### 11.13 Round 5 run 6 – Sinuhe (R1–R23, B1–B311), merged 2026-11-01 (translator 5)
1. **Places and peoples:** ḫꜣs.t `ארץ־נכר` (as TB; `מדבר` only where the sense is desert: the §11.3 row is amended so),
   Stt.jw `הַסֶּטְיוּ`, Nmj.w-šꜥ `חוצי־החול` (the pun of B294); Qedem `קֶדֶם` ★ at B29, B182, B219 (the TLA reads Qatna: open).
2. **Verbs:** wḏꜣ `נסע` (death as a journey, TB 19,7), mnj `עגן` (the marriage B78 and "the day of mooring" B310), thj `התעה`
   (Gen 20:13 `הִתְעוּ`), ḥtp `נוח ל־` / the noun `נחת`, snḏ `יראה`, ḥr.yt `אימה`, zbj `הוביל`, fḫ `ניתק`.
3. **War:** pr.y `אלוף` (champion; `אִישׁ הַבֵּנַיִם` only in the apparatus), ḫpš `כתף` (as AM).
4. **Yaa:** bꜣq `עצי־השמן` (moringa, the TLA; not `זית`: Deut 8:8 [divergence] in the note; the §11.3 row amended). B81 `tꜣ pw nfr`
   `ארץ טובה היא` [equivalent Deut 8:7].
5. Loanwords tagged: ḫtm `חותם`, jtrw `יאור`, šsr `שֵׁשׁ` (Gen 41:42). Repeated passages copied (B227 = B41, B255 = B39, B229 = B156,
   B263 = B236, B290 = B247); B311 copies SS 186–187 (pḥ.wj `קץ`).
6. **Kept, for the lead:** dmj `עיירה` in SI (where nʾ.t is `עיר`, B66) against AM 8.5 and TB's dmj `עיר` – a split by text;
   jdr (SI) and TB's jꜣw.t both `עדר` (two herd words, never in one line); ḏrḏr (SI) = AM's ḏrjḏrj `נכרי`.
7. **Gates fixed (the coordinator):** `שמחה` no longer read as ש־מחה; the `עור` gate also licenses `עוֹר` "skin" (jnm, dḥr); the
   ba trap no longer fires on bꜣ,t "bush".

### 11.14 2026-11-02 harmonization (the Round 5 finalization; the lead's decisions)
**2026-11-02 harmonization** (the Round 5 finalization): **one notation for pWestcar 2,21–4,7 in WE and in the
fifth-day dossier's WC = this corpus's rule (§2.1)**: `⸢ ⸣` is not carried into the Hebrew `>` lines, and the
partial-restoration rule decides the brackets (checked against the transliteration). Changed `>` lines (both files,
kept identical by `verify WE`): 2,22 `⸢ו⸣זהב־לבן; *[א]וליד*? … [ש]לח שלי[ח] […]. [ואז] [תפס] [תמ]סח` → `וזהב־לבן;
*אוליד*? … [שלח] שליח […]. [ואז] [תפס] [תמסח]` (the independent reviewer's proposal); 3,1 `⸢ב⸣[…]` → `ב[…]`; 3,2
`[אחרי]` → `אחרי` ([m]-ḫt), `[ה]אגם` → `האגם` (p[ꜣ]); 3,5 `שלחה` → `[שלחה]` ([hꜣ]b.n); 3,13 `⸢ל⸣תמסח` → `לתמסח`;
3,14 `⸢אשר עשה⸣`, `⸢תפס⸣` → plain, `[והרי]` → `והרי` ([j]st); 3,16 `ב⸢*פשע*⸣?`, `⸢עומק⸣`, `⸢נשימה⸣` → plain; 3,21
`⸢האיש הפשוט⸣` → plain; 3,22 `את האיש` → `את [ה]איש` ([pꜣ] nḏs), `⸢מ⸣[עומק]` → `מ[עומק]`; 3,23 `⸢התמסח⸣` → plain;
3,24 `⸢אותו⸣` → plain; 3,25 `ואז נתן` → `ואז [נתן]` ([r]ḏi̯.n), `[ל][וֶבָּאוֹנֶר]` → `ל[וֶבָּאוֹנֶר]` (a restored
preposition written as a Hebrew prefix). WE only (lines between the dossier's): 2,24, 3,9, 3,17, 3,18 – `⸢ ⸣` dropped.
- **The echo tag on a proper name** (the lead's rule, 2026-11-02; guidelines §6.4): `[cognate]` when the name is the
  Bible's own name (also as a loan or a transcription), `[equivalent]` only for another name of the same thing (Sinuhe's
  "Ways of Horus" ↔ `דֶּרֶךְ אֶרֶץ פְּלִשְׁתִּים`, *jꜣb.tjw* ↔ `בְּנֵי קֶדֶם`). Changed: SI B29 Qedem ↔ `אֶרֶץ קֶדֶם`
  (Gen 25:6, 29:1) [equivalent] → [cognate]; no `>` line changed. The lead then changed SI B29 *Kpny* `כֶּפֶּנִי` ↔ Ezek 27:9 `גְבַל` [equivalent] → [cognate]
  (Kpny is the Egyptian form of the same name, *Gubla*).


## 12. The Book of the Dead of Nu, BD 175 and Merikare (Round 6 run 2, 2026-11-06; fixed by the coordinator before the first line)

**Scope** (the plan's Round 6 run 2; guidelines §1 "completing means the whole text"): project 6 becomes **the Book of the
Dead of Nu** (`6-ספר-המתים-של-נו/`, renamed from `6-ספר-המתים-125/`): all 136 AED chapter texts of pNu (pBM EA 10477,
c. 1400 BCE) in the papyrus's order, BD 125 (KEY BD, Round 5 run 6) in its place, and **BD 175** from pCha (pTurin 8438;
not in Nu) as an appendix. **Merikare** gets its own project (`9-מוסר-למריכרע/`, KEY MR, all 149 lines of pPetersburg
1116A verso); its E 130–138 are project 2's MK, byte for byte (`verify MR`), and MK's E 130–136 are the fifth-day
dossier's MK, byte for byte (`verify MK`): a revision goes to all copies at once, by the coordinator.

### 12.1 The texts (KEYs)
| KEY | Chapters (papyrus order) | Lines | Labels |
|---|---|---|---|
| NU1 | 17, 18, 18 PS | 159 | `17.1` … (`<chapter>.<TLA line>`) |
| NU2 | 1, 22, 23, 25, 26, 28, 28-2 (= CT 389), 27, 30A, 30B, 43, 24, 31, 33, 34, 35, 74, 45, 93, 91, 41, 42 | 153 | |
| NU3 | 14, 68, 92, 63A, 105, 95, 72, 71, 106, 40, 90, 108, 47, 104, 103, 51, 119, 36, 37 | 140 | |
| NU4 | 79, 117, 118, 21, 12, 122-1, 122-2, 98, 76, 85, 82, 77, 86, 124 | 127 | |
| NU5 | 83, 84, 81A, 87, 88, 132, 148, 52, 53, 61, 56, 57, 54, 38B, 55, 29, 46, 109, 9, 132-2, 94, 63B, 8, 64L | 180 | `64L` = Tb 64 long version |
| NU6 | 2, 3, 152, 75, 78, 65, 67, 179, 123, 141 (= 141/143), 190 | 230 | |
| NU7 | 133, 136A, 134, 130, 131, 89, 154, 115, 116, 112, 113, 138, 187, 189 | 222 | |
| NU8 | 44, 50, 188, 4, 96 (= 96/97), 153A, 153B, 64K, 11, 6, 5, 99B, 7, 176 | 173 | `64K` = the short version; `7.2b` (a repeated TLA label) |
| BD | 125 (Round 5 run 6) | 115 | `1`–`115` |
| NU9 | 126, 145, 144, 137A, 151, 101, 156, 155, 100, 102 | 228 | `126.x` (the TLA's `?`), `151.1,1` |
| NU10 | 136A2, 136B, 149, 150 | 166 | `149.S1` (the TLA's "1. Stätte", the mound headings), `150.D1` ("Darstellung"), `149.58b` |
| CH | BD 175, pCha (Kha, TT 8, Amenhotep III) | 65 | `1`–`65` |
| MR | the Instruction for Merikare, pPetersburg 1116A verso (E = the n-th line) | 149 | `E1`–`E149` |

**The order** is the Bonn Totenbuch-Projekt's object record (TM 134299, "Inhalt"), matched to AED's 136 texts
(`../sources/AED-TEI/README.md`). Where the record and AED do not map one to one: 18 PS, 28-2 (CT 389), 30B and 122-2
follow the text they belong to; the record names 132, 64, 136/136A and 151 twice – the second 132 is AED's 132-2, the
second 136/136A is 136A2; for 64 AED has a long and a short version (`64L` placed first, `64K` second: an assumption,
recorded in the project); AED has one 151 (placed at its first position) and one 50 (placed at the record's "50", not
its "50B"). 125A–D are BD.

### 12.2 Names (★ = always vocalized; the corpus's §3 and §11.2 hold)
- The owner: **Nu** (Nw) `נוּ` – the TLA leaves his name out (`[…]` in the base): the Hebrew has `[…]` wherever the base
  does (BD 125's practice), and `Wsjr […]` = `אוֹסִירִיס […]` ("the Osiris N": the dead man as an Osiris, §11.2). His
  titles where written (jm.j-rʾ pr n jm.j-rʾ ḫtm.t "the steward of the overseer of the seal"): by sense, fixed by the
  first translator.
- New gods and places: each translator fixes them at first occurrence, transliterated by §2.2 unless the name is an
  ordinary word (then translated as a name without the article, as BD 125's judges: `רחב־צעדים`), and lists them in
  its Proposals; the coordinator merges them here (§12.6). The known ones keep §3: `רַא` ★, `אָתוּם`, `חֶפְּרִי`,
  `אוֹסִירִיס`, `וֶנֶּפֶר`, `אִיסִיס`, `חוֹרוּס`, `סֵת` ★, `נֶפְתִּיס`, `תְּחוּת`, `חַתְחוֹר`, `אַנוּבִּיס`, `שׁוּ` ★, `תֶּפְנוּת`,
  `גֶּבּ` ★, `נוּת` ★, `נוּן` ★, `פְּתָח` ★, `אַפּוֹפִּיס`, `אוֹן` ★, `חֶמְנוּ`, `גֶ׳דוּ` (Busiris), `אַבְּגֶ׳ו`, `רֶא־סְטָאוּ`,
  `חָנֵס` (Herakleopolis), `הַדּוּאַת`.
- Kha (pCha) `חַע`; Merikare `מֶרִיכָּרֶע` (§3.3).

### 12.3 Key terms (one Hebrew per lemma; BD 125's choices bind: `6-ספר-המתים-של-נו/project.md`, §11.11)
| Egyptian | Hebrew | Note |
|---|---|---|
| rʾ "spell, chapter" (also "mouth") | `לַחַשׁ` (spell) / `פֶּה` (mouth) | BD 125 and HC 44; split by sense |
| pri̯.t m hrw "going out by day" | `יְצִיאָה בַּיּוֹם` / `לָצֵאת בַּיּוֹם` | the book's own name (rʾ.w nw pri̯.t m hrw `לַחֲשֵׁי הַיְּצִיאָה בַּיּוֹם`) |
| ẖr(.t)-nṯr "necropolis" | `חֶלְקַת־הָאֵל` | the 2026-10-30 harmonization (`נַחֲלָה` is Ugaritic *nḥlt*'s) |
| dwꜣ.t | `הַדּוּאַת` | §3.2; `שְׁאוֹל` never |
| ꜣḫ (the transfigured spirit) / sꜣḫ "transfigure" | `אָח` (§4.1) / `הִפְלִיא לְאָח`? – the first translator fixes the verb | |
| bꜣ / kꜣ / šw.t (shadow) / ḫꜣ.t (corpse) / sꜥḥ (mummy) | `בָּא` ★ / `כָּא` ★ / `צֵל` / `גְּוִיָּה` / `חֲנוּט`? (the first translator fixes) | |
| mꜣꜥ-ḫrw / smꜣꜥ-ḫrw | `אֲמִתִּי־הַקּוֹל` / `אִמֵּת אֶת קוֹל X` | `הִצְדִּיק` never (צדק, §5.1) |
| ḫftj "enemy" | `אוֹיֵב` | HC 35 |
| sḫm "have power over" | `שָׁלַט בְּ־` | AM 20.15; sḫm (noun) `שִׁלְטוֹן` (MT 54) |
| ḏꜣḏꜣ.t "council, tribunal" | `מוֹעָצָה`? – the first translator fixes (SI B209 has `הוועד` for a crown's "head" sense: check) | |
| ḥḥ "a million" | `אַלְפֵי אֲלָפִים` | HC 41, BD 115 |
| nḥḥ / ḏ.t | `נֶצַח` / `עַד` | §4.4; `עוֹלָם` never |
| ḥsb / jp | `חֶשְׁבּוֹן` / `מִפְקָד` | BD 6, 68 |
| wsḫ.t (n.t Mꜣꜥ.tj) | `אוּלַם (שְׁתֵּי הָאֱמֶת)` | §11.3 |
| zḫ.t-jꜣr.w / zḫ.t-ḥtp | `שְׂדֵה הַקָּנִים` / `שְׂדֵה הַנַּחַת`? (`ḥtp` = `נָח` / `נַחַת`, §4.4, SI) | the first translator who meets them fixes |
| wjꜣ "the bark" / mskt.t / mꜥnḏ.t (the night / day barks) | `הַסִּירָה`? / transliterated | the first translator fixes |
| Nu's food taboos (bw.t, ḥs "excrement", wzšt "urine") | `תּוֹעֵבָה`, `צוֹאָה`, `שֶׁתֶן` | BD 125 bw.t `תועבה` |

### 12.4 Formulas (enforced by `egypt_tools.py verify` in the Book of the Dead keys)
1. **The title** `rʾ n X` (a chapter's first line) = `לַחַשׁ לְ־X` (an infinitive or a noun: `לחש לפתיחת הפה` /
   `לחש לפתוח את הפה` – the first translator fixes the style and keeps it); `rʾ n tm X` = `לַחַשׁ לִבְלִי` + infinitive
   (`לחש לבלי להירקב`); `ky rʾ (n X)` = `לַחַשׁ אַחֵר (לְ־X)`.
2. `ḏd-mdw jn X` = `דְּבָרִים לֵאמֹר, בְּפִי X:` (BD 2); with Nu's lost name `דברים לאמר, בפי […] אמיתי־הקול:`.
3. `mꜣꜥ-ḫrw` = `אֲמִתִּי־הַקּוֹל` (fem. `אֲמִתִּית־הַקּוֹל`, pl. `אֲמִתִּיֵּי־הַקּוֹל`); `smꜣꜥ-ḫrw X r ḫftj.w=f` = `אִמֵּת אֶת קוֹל X
   נֶגֶד אוֹיְבָיו` (participle `הַמְאַמֵּת`); BD 18's litany (`j Ḏḥwtj smꜣꜥ-ḫrw Wsjr r ḫftj.w=f …`) is fixed by its first
   line and copied (§7 after NU1).
4. `ẖr-nṯr` = `חֶלְקַת־הָאֵל`.
5. `jnk X` = `אֲנִי X`; `jw=j rḫ.kw X` = `יוֹדֵעַ אֲנִי X` (§3a: a stative); `ḏd n=j rn=j j.n X` (the ferryman's and the
   door's questions, BD 99B, 122, 125) = `אֱמֹר לִי אֶת שְׁמִי, אוֹמֵר X` – the first copy fixes the rest of the dialogue.
6. The rubrics: `šs-mꜣꜥ ḥḥ n zp` = `דָּבָר נָכוֹן בֶּאֱמֶת, אַלְפֵי אֲלָפִים פְּעָמִים` (BD 115); `jr rḫ rʾ pn` = `מִי שֶׁיּוֹדֵעַ
   אֶת הַלַּחַשׁ הַזֶּה` (`jr` topicalization: `הִנֵּה`/`מִי ש־` by sense, §3a); `ḏd.tw rʾ pn ḥr X` = `יֵאָמֵר הַלַּחַשׁ הַזֶּה עַל X`
   (HC 44).
7. The denial `n jri̯=j X` = `לֹא עָשִׂיתִי X` and BD 125's verbs (§11.11.2) wherever a chapter repeats them; Nu's food
   formula (BD 52–53, 102, 189 …) `bw.t=j pw ḥs, nn wnm=j sw` = `תּוֹעֲבָתִי הִיא צוֹאָה – לֹא אֹכַל אוֹתָהּ` (the first
   copy fixes it; the later ones copy).

### 12.5 Reserved and gated (added)
The tale gates (§11.4: the Decalogue's, Ps 15 / 24's, Deut 26:13–14's words …) now apply to the Book of the Dead keys,
CH and MR as well (`TALES` in `egypt_tools.py`); §5.1 everywhere (`שְׁאוֹל`, `מַבּוּל`, `תְּהוֹם`, the roots ברא, נחם,
עצב, מחה, שחת …). **Look for** (the brief says "look for", never "translate as"): BD 17 (Atum alone in Nun, Gen 1:2;
"yesterday … tomorrow"); BD 30B (the heart that must not witness against its owner; Ps 139, Jer 17:10); BD 175 (Atum
will destroy what he made and the earth return to Nun as at first: Gen 6:7, 8:21–22, 9:11; render the Egyptian verbs by
their own sense: the Cow's gates bind); BD 99B (the ferryman's interrogation); BD 151–154 (the body that does not decay:
Ps 16:10); BD 64's rubric (a text found under a god's feet in Hermopolis: 2 Kgs 22:8); Merikare E 53–57 (the judges of
the dead; "they see a lifetime as an hour", Ps 90:4; a man's deeds heaped beside him), E 91–98 (the Asiatic, §11.2
`הָעַאמוּ`), E 128–129 ("more acceptable is the character of the straight-hearted than the ox of the evildoer": 1 Sam
15:22, Prov 21:3, 15:8, Hos 6:6 – no `זֶבַח` unless the Egyptian has an offering word; mꜣꜥ-jb by the `אֱמֶת` family).

### 12.6 Proposals merged (filled by the coordinator after each translator)
#### 12.6.1 NU1 (BD 17, 18, 18 PS), translator 1, merged 2026-11-06 (binding for NU2–NU10 and CH; full tables in `6-ספר-המתים-של-נו/project.md`, "NU1")
1. **BD 17's glosses:** `ptr rf sw / st` = `מה הוא? / מה היא?`; `pw tr rf sw` = `מי אפוא הוא?`; `X pw` = `X הוא / היא / הם`;
   `ky-ḏd` = `נוסח אחר:` (as HC); `jr X` = `אשר ל־X –`, `jr gr.t X` = `ואשר ל־X –`.
2. **Formulas:** `nḥm=k N mꜣꜥ-ḫrw m-ꜥ X` = `תציל את N אמיתי־הקול מיד X`; smꜣꜥ-ḫrw: participle `אשר אימת את קול X נגד
   אויביו`, wish `תאמת`, prospective `יאמת`, infinitive `לאמת`, passive `אימתו` (no unvocalized imperative `אמת`: it
   reads "truth"); BD 18's refrain: `הוֹ תְּחוּת, אשר אימת את קול אוֹסִירִיס נגד אויביו, תאמת את קול` + `נגד אויביו
   בוועד הגדול אשר ב־X`; `ṯz-pẖr` `ולהפך`; `zp-2` `(פעמיים)`; days / nights `ביום / בלילה ההוא של X`; the rubric `יאמר
   אדם את הלחש הזה (כשהוא) טהור`; pri̯.t m hrw (noun) `יציאה ביום`.
3. **The chapter title:** `rʾ n` + infinitive = `לחש ל־` + Hebrew infinitive (`לחש לצאת ביום`, `לחש לבלי להירקב`); + noun
   `לחש ל־` + noun; `rʾ n jri̯.t ḫpr.w m X` = `לחש לעשות צורה של X` (ḫpr.w `צורה`).
4. **Key terms (replacing §12.3's suggestions):** ḏꜣḏꜣ.t `ועד` (as SI B209; `מועצה` is AM's qnb.t); wjꜣ `צִי` ★ (HC);
   sḫ.t-jꜣr.w `שְׂדֵה־הָאַגְמוֹנִים` (HC 40), sḫ.t-ḥtp `שְׂדֵה־הַקּוֹרְבָּנוֹת` (PT527); ẖꜣ.t `גופה` (`גוויה` is MT's ḏ.t);
   šw.tj "plumes" `שתי־נוצות`; ḥnn `זכרות`; ḫry.t `הטבוחים`; sṯꜣ.w `מכות`. Suggested for their first translator: sꜣḫ
   `עשה לאָח`, sꜣḫ.w `לחשי־אָח`; šw.t `צֵל`; sꜥḥ `חנוט`?; mskt.t / mꜥnḏ.t `מֶסְקְטֶת` / `מַעַנְגֶ׳ת`.
5. **Names:** about 40 gods and places (the list in project.md, NU1 "Decisions"); Letopolis `חֶם`, Rosetau `רֶא־סְטָאוּ`,
   Herakleopolis `חָנֵס` [cognate Isa 30:4], On `אוֹן` ★.
6. **Gates fixed (the coordinator):** the `חם` gate licenses the place name Ḫm; `רא־סטאו` (Rosetau) is no longer read as
   the root ברא; the "better than" formula no longer fires on the noun ꜣḫ,w. (The `[היתר שער]` notes already written stay.)
7. **Open (for the user, from NU1):** zš `סבך` (WE's word) for the pools of purification (`בצות` would suit both);
   `ועד` sounds like modern "committee"; the gloss question `מה` against the TLA's "Wer"; ḫꜣw.t `שולחן־הקרבנות` / WE's
   `מזבחות` (a kept split).
#### 12.6.2 NU2 (BD 1 … 42), translator 2, merged 2026-11-06 (full table in project.md, "NU2")
1. **Titles:** `rʾ n rḏi̯.t X n N` = `לחש לתת את X של N … לו`; `rʾ n tm rḏi̯.t sḏm.tw=f` = `לחש לבלי לתת ש־` + future;
   passive titles `לחש לבלי להינשך / להיאכל … בידי X`; `rʾ n ḫsf X` = `לחש להדוף X`.
2. **The heart (30A / 30B):** mtr.w `עֵד` ★ (always vocalized: `עַד` is ḏ.t; BD 125 69, 75 vocalized by the coordinator);
   ꜥḥꜥ r `עמד נגד` (MT, HC; not Deut 19's `קום`); sḫsf `התנגד`; rqi̯ `צרר`, rq.w `איבה`; the plurals keep the two hearts
   apart (`לבות` / `לבבות`).
3. **Verbs and nouns:** wn `פתח`, wpi̯ `פילח` (SS 67/81 wpi̯ rʾ `פתח`: a kept split by sense), wbꜣ `פער`; wḏꜥ(-mdw) `שפט`;
   znj `עבר`; ḏꜣi̯ `הסיע`; ḫnḏ `כרע`; qꜥḥ `שכם`; ṯpḥ.t `מחילה`; ḫnj `נעל`; ḥkꜣ `קסם` / `קסמים`; wrḏ `יגע`, nni̯ `נלאה`; pzḥ
   `נשך` (verb only); ḫfꜥ `לפת`, ꜣmm `אחז`, nḏri̯ `לכד`; mki̯ `הַנּוֹצֵר`; ḥqꜣ (verb) `משל`; jsr `אֵשֶׁל`; wnb `ציץ`; sḫpr
   `חולל` ("stir up, cause"; creation `הִוָּה` since the 2026-12-19 harmonization, §14.6); ḏbꜥ "seal" `הטביע`, ḏbꜥ.w "reproach" `תוכחה`; qfdn.w `בבון` (= AM's jꜥnꜥ: two baboon words, one Hebrew – kept).
4. **Gates fixed (the coordinator):** the שיטה gate no longer reads the verb `משיט(ים)` / `השיט`; the חם gate no longer
   reads `לוחם(ים)`; the "better than" formula no longer fires on ꜣḫ.kw r ("more akh than"); the `אלה` trap no longer
   fires on ẖr-nṯr. **Rule (the coordinator):** where a base line has `ḏd-mdw jn mꜣꜥ-ḫrw` without `[…]`, the Hebrew has no
   `[…]` either (`דברים לאמר, בפי אמיתי־הקול:`) – the bracket follows the base.
5. **Older splits noted for the lead's harmonization** (not changed now): sḏ.t `שלהבת` (NU1) / `להבה` (BD); nḏ and zꜣu̯ both
   `שמר` (NU1); `זוהר` ꜥḏ (HC) / psḏ (NU1); jꜣ.t `נֵס` (MT) / `מוט` (BD 77); ṯꜣi̯ and nḥm both `נטל`.
#### 12.6.3 NU3 (BD 14 … 37), translator 3, merged 2026-11-06 (full tables in project.md, "NU3")
1. **BD 71's refrain** (six copies, across line breaks: 71.2, 71.4, 71.7, 71.9, 71.10, 71.18): `תשלים אותי כשם שהשלמת את
   עצמך – שחררו אותו, התירו אותו, תנו אותו לארץ, תנו את אהבתו – אומר אדון־פנים־אחד עליי.` (byte for byte; the
   imperatives plural, as the TLA).
2. **Formulas:** BD 68's litany sḫm=j m X `שולט אני ב־X`; the food formula's first copy (51.2) `תועבתי היא צואה – לא אֹכַל
   אותה` (§12.4.7: the later copies copy it).
3. **Terms:** špt `זעף`; sḥtp `הניח את דעת` (AM 8.11; the offerings `מניחי־הדעת`); zn `פרץ`, wḥꜥ `שחרר`, sfḫ `התיר`, mr
   `אסר`; dbn `הקיף`, pẖr `סובב`, pnꜥ `הפנה`; ẖnm `התאחד עם`, zmꜣ `התחבר`; šw.t `צל`; sꜥḥ `אציל`; mskt.t `מֶסְקְטֶת`; ds
   `מאכלת`; nšnj `רוגז` (SS); bjꜣ `מתכת`; ḥw.t-nṯr `בית האל`; šzp "image" `דיוקן` (`צלם` gated), šzp "upper lip" `שפם`; rmn
   "upper arm" `קיבורת`. Names: `תֶּכֶם`, `האִמְחֶת`, `בולע־החמור`, `אדון־פנים־אחד`, `ההולך־על־בטנו` (Gen 3:14 in the
   apparatus), `האָכֶרוּ`, `בָּאחוּ`.
4. **Gates fixed:** the place Bꜣẖ.w licenses `באחו`; `המושבות` no longer read as the root שבת.
5. **For the lead's harmonization:** mjḥ.w (here) / AM's ḥmw both `משוט` [2026-12-22 harmonization, renderings §15.6.8: ḥmw = `משוט־ההגה`]; jm.j-rʾ and ns both `לשון`; ꜥb.w `עבֵרה` / NU1's jw
   `עבירות`; sẖp `גמע` = BD 125's swallowing verb; ṯꜣy `גבר` / TB's `אשת איש`.
#### 12.6.4 NU4 (BD 79 … 124), translator 4, merged 2026-11-06 (full tables in project.md, "NU4")
1. **Becoming:** `rʾ n ḫpr m X` = `לחש להיות ל־X` (ḫpr infinitive `לִהְיוֹת`, as the future `יִהְיֶה`); `jri̯.t ḫpr.w m X`
   §12.6.1.3.
2. **The gate / ferry interrogation (BD 122; for BD 99B in NU8):** `מי אפוא אתה? אתה – מי? היכן נהיית? – אני אחד מכם.`;
   named parts `"X" – שמו / שמה / שמם של Y`; "on what do you live?" `על מה אפוא אתה חי?` – `חי אני על X` (NU1's ꜥnḫ m).
3. **Food formula:** 82.3 = NU3 51.2 with `אותה` for *sw*; 124.3–5 copy NU3 51.2–3 (only ḫmi̯ `לא אֵהָרֵס בה` differs).
4. **Terms:** `jri̯ n=j wꜣ.t` = `עֲשֵׂה לי אורח` (wꜣ.t `אֹרַח`; NU2 has `דרך`: a split for the lead); mnj `עגן` (the moor /
   die pun; SI); ḏꜣj `צלח` / `הסיע` / `חסם` by sense; pꜣj `עף`, jṯṯ `דאה`, ngg `קרקר`; mn.t "swallow" `סנונית`; wꜥr.t `אפיק`;
   jp `מנה` / ṯnw `ספר`; ḥt.yt `גרגרת`; pꜣw.tj.w `הראשונים` (tp.jw-ꜥ `הקדמונים`); sꜣḫ.w `לחשי־אָח`; ḏ.t "body" `גְּוִיָּה`
   (the MT's) / ḏ.t "eternity" `עַד` – the pun kept (85.9–10 = 85.14–15).
5. **For the lead:** wꜣ.t `דרך` / `אורח`; jꜣḫ.w `זיו` (NU1) / `אורה` (NU2, NU4); wḏꜥ `הקצה` / `שפט` (by sense); jꜥn.w `הידד` /
   `צער`; ꜣḫ.t `תועלת` (AM) hides the akh-sense; wsr.w `משוטי־החתירה` / AM's ḥp.t.
#### 12.6.5 NU5 (BD 83 … 64L), translator 5, merged 2026-11-06 (full table in project.md, "NU5")
1. **Loanword added (§4.2, gated):** zšn "lotus" = `שׁוֹשָׁן` [cognate: loanword].
2. **Terms:** jd.t (cow) `עגלה` (HC; Gen 41's `פָּרוֹת`, `יְפוֹת מַרְאֶה` only in the apparatus); šr.t `נחיר`; ssn `נשם`; the
   winds `משב־הצפון / הדרום / המערב / המזרח` (`רוּחַ` is ṯꜣw's); the breath formula `תתן לי / תן לי את הרוח הנעימה אשר
   בנחיריך`; wḥm ꜥnḫ m-ḫt mt `אחזור על החיים אחרי המוות`; sḏfꜣ / ḏfꜣ.w / kꜣ.w `כלכל` / `מזון` / `צידה`; mk.t `הגנה`; mꜥwḥ.w
   `משוט` (= NU3's mjḥ.w); BD 64's light words sšp `אור`, šw `שמש`, stw.t `קרני־אור`, mꜣw.t `אלומות`, wꜣwꜣ `בוהק`, jꜣḫ.w
   `אורה`; rʾ-pr `היכל` / jwꜣ.y `קודש`. Names: `מֶנְכָּאוּרַא`, `חוֹרְגֶ׳דֶף`, `סָאח` (Orion), `סֶשָׁאת`, `רוּטִי`, `חוֹנְסוּ`,
   `חַיִת`, `נֶדוּ` (**2026-11-15: `נֶדִי`**, §13.7); the seven cows, the bull and the four rudders translated as names.
3. **Copy for the later parts:** 64L.19, .32, .35, .41 ↔ 64K (NU8); 109.3–5, 109.7 ↔ BD 149 (NU10); 52.3–7 ↔ BD 189 (NU7):
   copy where the Egyptian is the same (`data` lists them).
4. **Gates:** `כתיבה` no longer read as ־תיבה; `לשאול` "to ask" stays passed line by line with `[היתר שער]` (an exemption
   could hide a real "to Sheol").
5. **Open (for the user):** 84.5–6 `n rḫ=j` kept as a negation ("I did not know") against the TLA's rhetorical question;
   BD 109's "northern" gate as Nu writes it (the TLA: sic); BD 83, 84, 124's shifted titles in Nu.
#### 12.6.6 NU6 (BD 2 … 190), translator 6, merged 2026-11-06 (full table in project.md, "NU6")
1. **Refrains:** BD 78 `יחששו ממני אֵלֵי הַדּוּאַת, ישגיחו הם על שעריהם בעדי` (×6; ꜥḥꜣ "watch over", the TLA's "achthaben";
   "fight" `נלחם` for the other sense); BD 78's mission `הידר אותי חוֹרוּס בבָּא שלו, כדי לקחת את עניינו לאוֹסִירִיס אל
   הַדּוּאַת` (×3); BD 65 / 179's victory `נתון הוא לי, גמור הוא תחתיי בוועד`; the litany frame `n X` = `ל־X;` (one item a line;
   141.17–28 copy NU5 148's names).
2. **Terms:** sꜥḥ (verb) `הידר` / `הָדוּר` (2026-11-09 harmonization, §12.7; was `האציל` / `מואצל`; Num 11:17 an [equivalent] of the concept only); ḏsr (verb) `קידש`,
   relics `הקדשים`; sqꜣi̯ `רומם`; ṯni̯ `הבליט` / `בולט`; jṯi̯ `לקח`; wsr.t `מפרקת`; wsr.w `חוסן`; sḫm (epithet) `האדיר`, the
   sceptre `שרביט־הסֶחֶם`; nms `נֶמֶס`; jz.t `פלוגה`; ḥꜣ.t `בית־הקבר`; zḥ `ביתן`; ḥꜣw-mr `האספסוף`. Names: Swnw `סְוֵנֵה` [cognate Ezek 29:10]; **Rw.tj `שני־אריות` everywhere** (the coordinator: NU5's
   `רוּטִי` changed, 53.2, 55.2, 109.x); about 35 new names (project.md).
3. **Gates:** `ברַא` (b + Re) and `ברֶא־חֶנֶת` read as ברא – passed with `[היתר שער]` (kept: an exemption keyed to Re could hide the
   root); `בגדה` "bank" avoided (`בשפת־המים`).
4. **Open (for the user):** `האציל` for sꜥḥ (settled 2026-11-09, §12.7: `הידר` / `הָדוּר`); ꜥḥꜣ "watch over" against "fight"; ḏsr `קידש` against
   "clear (the way)"; 65.11–13's cosmic threat rendered literally.
#### 12.6.7 NU7 (BD 133 … 189), translator 7, merged 2026-11-06 (full table in project.md, "NU7")
1. **Copies:** 189.2–13 copy NU5 52.1–7, NU4 82.2–4 / 124.3–5, NU3 51.2–3 where the Egyptian is the same; 133.1, 133.20,
   136A.21–22 copy NU6 190.107 / 112–113; 116.6 the food formula in the third person `תועבתו היא צואה`; `jr rḫ rʾ pn` =
   `מי שיודע את הלחש הזה`.
2. **BD 154's decay verbs** (one Hebrew each; `שחת` never): zbi̯ `גווע`, ẖnn `התעפש`, jmk `נמק`, snsn `הבאיש`, ḥwꜣ `נרקב`,
   ski̯ `אבד`, ḥtm `נשמד`.
3. **Terms:** nꜥi̯ `הפליג`; dp.w `משוט־ההגה`; ḥp.wt `משוט־חתירה`; ḫꜣbꜣs.w `הנוצצים`; bjꜣ "sky-water" `ימת־השמים` (§12.6.13); qmꜣ II "throw"
   `השליך`; sk `ניגב`; smꜣ.yw `שאר`; ḏdf.t `זוחל`; mj.tj `עמית`; ḫrp `הנהיג`; mꜥbꜣ `רומח`; `בָּאֵי X` (the bas of a city);
   Pe `פֶּה` ★; Apis `אַפִּיס`; ḏbꜣ.t (a tree) `גֶ׳בָּאת`.
4. **Gates fixed:** `קוף` licensed by gꜣf, `נחש` by ḥfy.t (spellings of gf, ḥfꜣ.t).
5. **For the lead:** šꜥd / ḥsq both `כרת`; jꜣ.w / dwꜣ both `הלל`; sk / zjn both `ניגב`; rri̯ / šꜣj both `חזיר`; nrw / SI's ḥr.yt
   both `אימה`; 189.3 ḫmi̯ `מישוש` against NU4 124.4 `לא אֵהָרֵס בה`.
#### 12.6.8 NU8 (BD 44 … 176), translator 8, merged 2026-11-07 (full table in project.md, "NU8")
1. **BD 99B's frame** (completing §12.4.5; 99B.10–30): `אמור לי את שמי, אומר / אומרת / אומרים X.` – `"Y" – שמך / שמכם /
   שמותיכם.` (NU4's 122, BD 125's door).
2. **The nets** (Egyptian words, [equivalent]): jꜣd.t `רשת` (WE), ḥꜣm.t `חרם` (Hab 1:15), jss.t `מָצוֹד` (Job 19:6); `מְצוֹדָה`
   stays ḥꜣd's (NU1, NU7); `מכמורת` not used. Verbs: ḥꜣm `דג`, jss `תפס`, sḫt `צד` (AM; BD 125, 14 `לכד ברשת`: a split for the
   lead), ḏsf `שלה`, nḏri̯ `לכד`.
3. **The leg:** rd `רגל`, mn.t `ירך`, ḫpš `שוק`, sbq `כֶּרַע` ★, ḫnd `קרסל`, wꜥr.t `גַּפָּה`.
4. **The shabti (BD 6):** wšb.tj `וֶשֶׁבְּתִי`; m=k wj `הנה אני!` (HC 60; `הִנֵּנִי` only in the apparatus).
5. **Others:** mẖn.t `מעבורת`, ṯz "sandbank" `שרטון`, ḫrp.w `מקבת` (SS), ꜣw.t-ꜥ `מתנה` (SI B175), ḫm `בַּעַר` (AM); 64K copies
   NU5's 64L wherever the Egyptian is the same; 176.2–3 copy NU1 17.99.
6. **Gates fixed:** `עור` licensed by mskꜣ "hide"; `בער` licensed by ḫm "ignoramus" (AM's word).
7. **For the consistency review (NU5 and NU8 together):** twr `מזוקק` (BD 125) / `מטוהר` (NU5, NU8); mꜣꜥ "see" `חזה` / NU5 64L.3
   `רואים`; ṯz `קשר` / NU5 64L.12 `מחוברת`; 64K.13 / 64L, 64K.10 / 64L.21 read differently.
#### 12.6.9 NU9 (BD 126 … 102), translator 9, merged 2026-11-07 (full table in project.md, "NU9")
1. **The three openings:** sbḫ.t `מָבוֹא` (new; NU6 141.56 aligned by the coordinator, `למבואות הַדּוּאַת`; MT 63's `שער` is
   another text: kept), ꜥrr.yt `שער` (NU5–NU7), sbꜣ `דלת` (BD 125) – all three in 144.44.
2. **BD 145's portal frame** (×14; 11–14 changed where the Egyptian changes): `בהגיעו אל המבוא ה־N של (בית) אוֹסִירִיס: עֲשֵׂה
   לי אורח! יודע אני אותך, יודע אני את שמך, יודע אני את שם האל השומר אותך. "…" – שמך; "…" – שמו של שוערו.` **BD 144's
   gate frame** (×7): `השער ה־N: "X" – אשר־על השער ה־N;` / `"Y" – שמו של השומר אותו;` / `"Z" – שמו של המגיד שבו.`
3. **Refrains:** 137A `עין־חוֹרוּס – חסותך; תפרוש היא את חסותה עליך, תפיל היא לך את כל אויביך, ואויביך נופלים לך.`; 101 `אם
   שלם אתה – שלם הוא. הוֹ רַא, בשמך זה של רַא:`.
4. **Terms:** tkꜣw `אֲבוּקָה`; zꜣ `חסות` (PT571); sjn `טִין`; ḏb.t `לבנה`; bb.t `גומחה`; sꜣw.t `קיר`; zmꜣ-tꜣ `ההתאחדות־עם־הארץ`;
   tp.j-rnp.t `ראשית־השנה`; ḏd `גֶ׳ד`; tj.t `תִּית`; ḫnm.t `יָשְׁפֵה`; ṯḥn.t `פָּיַנְס`; wꜣḏ `קמע`; šs-nsw `שֵׁשׁ־המלך`; bs `שביב`;
   pꜥw `יקוד`; rkḥ `הצית`; ꜣḫ jqr `האָח המצוין`; mꜣr `הַדַּךְ` [2026-12-22 harmonization, renderings §15.6.8: `המדוכא`]; jrw `מראה`; about 40 portal / gate names.
5. **Gate fixed:** the "better X than Y" formula (§6.3) is Amenemope's saying: no longer checked in the Book of the Dead
   keys (it misfired on ꜣḫ "akh" + r "to" ten times in NU1–NU9; the `[סטייה מן הנוסחה]` notes written stay).
6. **For the lead / the review:** 102.4 / NU4 124.4 / NU7 189.3 – one formula line (`nn ḫmi̯ jm=f`) with three renderings
   (`לא אזון ממנה` / `לא אֵהָרֵס בה` / `אין מישוש בה`); splits by sense ḫsr, sṯꜣ, dnj; dndn `זעם` [2026-12-23: `זעף`, §16.7.15] / NU5's `השוחט` (another lemma).
#### 12.6.10 NU10 (BD 136A2, 136B, 149, 150) and CH (BD 175), translator 10, merged 2026-11-07 (project.md, "NU10 … and CH")
1. **BD 149's mound frame** (×14, and BD 150's captions): `התל ה־N – ירוק.`; `האל אשר בו: X`; `הוֹ התל הזה של X`; jꜣ.t `תל`
   (BD 77's jꜣ.t `מוט` / MT's `נֵס` are other senses); qnj.t (the paint) `צהוב` / HC's `זרניך` (the substance): by sense.
2. **Copies:** NU5 109.2–9 → 149.6–19 (twice: BD 149 repeats it); NU3 108.3, 108.9–14 → 149.26–33; NU7 136A.1–5 → 136A2;
   NU4 82.2 → 149.79–80.
3. **Water words, one each:** nwy `זרם`, nwi̯.t `גל`, wꜣ.w `נחשול`, jtrw `יְאֹר` [loanword], ḥꜥpi̯ `חַעְפִּי`. Others: ꜣḫ.t
   "flame" `אוּר` ★, qꜣḥ `בוץ`, npr `דגן`, pꜣq `רקיק`, mn.w `אנדרטאות`, srḫ `סֶרֶח`, gbꜣ `סנוור`.
4. **BD 175:** ḥḏi̯ `הזיק` / `היזק` (the dossier's MK E132 binds; "destroy" is the usual reading – open for the user: a change
   would go to MK, AM and CH at once); zjn `ניגוב` (`מחה` reserved); Nww `נוּן` ★; ḥḥ.wt `מֵי־חֶח` (HC's `אֵלֵי־חֶח`; `מבול`,
   `שיטפון`, `תהום` avoided); zpi̯ `נותר`; tp.t-ꜥ `כמעמדה מקדם`; wjꜣ-n-ḥḥ `צִי־אלפי־האלפים`; a change of speaker marked by a dash.
5. **Gates fixed:** `קוף` licensed by gfw; the root שכב by the TLA lemma tla150740 (sḏr written ḫr).
6. **For the lead:** the horizon god `רַא־חַרְאַחְתִּי` (TB) / `חוֹרוּס־אָחְתִּי` (NU5) – two TLA lemmas, each kept; wḏꜥ `הפריד` /
   `הקצה` / `שפט` (by sense); ḫsf `הדף` / `בא לקראת`.
#### 12.6.11 MR (the Instruction for Merikare, E1–E149), translator 11, merged 2026-11-07 (`9-מוסר-למריכרע/project.md`)
1. **E130–E138** copied byte for byte from MK (`verify MR`); no revision proposed (E134's singular "supporter" in the TLA is
   an alternative reading, not an error).
2. **Speech:** md.t `דבר`, mdw.tj `דברן`, tꜣḥ `מסית`, ẖnn `איש־המהומה`, shꜣ `התסיס` / `תסיסה`; ḫpš "strength" `עוז` (E31 `עוזו
   של מלך – לשונו; תקיף הדבר מכל קרב`).
3. **Punishment and justice:** sfn `ריחם`; ḫsf "punish" `ייסר` (WE) / "ward off" `הדף` (MK) – by sense; nmꜥ `נטה`; nf `זדון`;
   sqr `קטל`; ḏꜣḏꜣ.t `ועד`, wḏꜥ `שפט`.
4. **The poor:** šwꜣ.w `רָשׁ` (twꜣ `עני`; both in E27; AM's one šwꜣ.w `עני`: for the lead); ẖsj `עלוב`; ꜥꜣm.w `הָעַאמוּ`.
5. **Character:** ꜥqꜣ(-jb) `ישר` / `ישר־הלב` / `יושר־הלב` (the base has ꜥqꜣ, not mꜣꜥ); qd.w `המידות`; bjꜣ.t `תכונה`; jwn `טבע`.
6. **Others:** mr.w "following" `חבורה` (SI `אנשים`: for the lead); mnj `עגן`; mn.w `אנדרטה`; wdḥw `שולחן־הקרבן`; jwꜣ `שור`; no
   `זבח` in a line.
7. **Open (for the user):** E119 the base "through what I did" against pCarlsberg "not through what I did" (the base kept);
   E128 `ככר?` (the TLA's lemma) against the usual "character" (the colophon's same word is "character").
#### 12.6.12 The three independent fidelity reviews (2026-11-07; sections in the two project.md files)
Review 1 (NU1–NU3) 22 lines, review 2 (NU4–NU7) 22 + 3 copies in NU10, review 3 (NU8–NU10, CH, MR) 26 – mostly tense and
mood (n sḏm=f read as a future; relative forms without .n read as past), person / number, brackets, a homonym lemma
(spḥ "reach" / "lasso"), one word read as two. **Applied to all copies at once (the coordinator, review 3's proposal):**
Merikare E132 `הרג את אויב[יו]` → `הרג את אויביו` (only the suffix =[f] is restored: no bracket, §2.1) – in MR, MK and
the fifth-day dossier's MK (`verify MK`, `verify MR`, `dossier_tools.py verify` pass).
#### 12.6.13 The consistency pass over the book (2026-11-07; 108 `>` lines in NU1–NU10, BD, CH; the full list in `6-ספר-המתים-של-נו/project.md`, "Consistency pass")
One Hebrew per lemma across the parts (superseding the earlier rows where they differ): wꜣ.t `אורח` (NU2–NU3 aligned);
jꜣḫ.w `אורה`; twr `מזוקק`; ṯni̯ `בולט` / `הבליט`; the food formula's ḫmi̯ (tla117020) `לא אֵהָרֵס בה` (NU4, NU7, NU9); nwy
`זרם`; sḏ.t `שלהבת` (BD 125's six lines aligned, the judge `חובק־שלהבת`); jṯi̯ `לקח` (not reserved in an Egyptian line,
guidelines §6.7 principle 1; `תפס` is jss's); bjꜣ "sky-water" `ימת־השמים`; wdn `זבח` (`הקריב` is mꜣꜥ's); šꜥd `חתך` (`כרת`
ḥsq's); ḏꜥr "search" `חקר`; mꜣꜣ `חזה` (25 lines); ḏd `אמר` (`הגיד` is smj's); wsr `חסין` (`חזק` nḫt's); snḏ verb `חשש` /
noun `יראה`; ꜥḥꜥ r `עמד נגד`; ꜥꜣ "door-leaf" `כנף־הדלת`; jrw `מראה`; sšmi̯ `הנחה`; ṯz `קשר`; pr.t-r-ḫrw `יציאות־לקול`;
šfšf.t `יראת־הכבוד`. **Splits kept, by sense:** wḏꜥ (`שפט` / `הקצה` / `הפריד`), ḏꜥr "care for" `דרש`, jꜥn.w `צער` (NU4 82.11),
nḥm, mri̯, ski̯ (`אבד` / `כילה` / "spend time" `בלה`), ꜥḥꜥ "rise", ḫsf "go to meet", dndn (two lemmas). **For the lead (two
lemmas, one Hebrew):** jꜣ.w / dwꜣ (`הלל`), sk / zjn (`ניגב`), nḏ / zꜣu̯, ꜥḏ / psḏ, ṯꜣi̯ / nḥm, the oar words, jm.j-rʾ / ns,
rri̯ / šꜣj, nrw / ḥr.yt, sḫt; bs (`לפיד` / `שביב`).

### 12.7 2026-11-09 harmonization (the Round 6 finalization; the lead's batch B, rows 5–9 of `../reports/round-6/final--plan.md`)
2026-11-09 harmonization: **changed** – (row 9) sꜥḥ (verb) = `הידר`, its stative = `הָדוּר` (vocalized: `הדור` is "generation",
NU7 112.12, 113.9, 133.10): the hiphil `האציל` has one biblical sense, Num 11:17 and `וַיָּאצֶל מִן הָרוּחַ` (במדבר יא:כה), and "האציל אותי חוֹרוּס
בבָּא שלו" re-made that verse in Hebrew, while sꜥḥ is "honour, invest with rank" (the TLA's "auszeichnen"); `עיטר` is ḏbꜣ's (NU7
130.5, 130.36, NU8 96.7, NU10 136B.6), `רומם` sqꜣi̯'s, `מכובד` jmꜣḫ.y's (WE 7,20), `מפואר` ꜣḫ's (NU5 8.2); the root הדר was free, and
HC 91 already renders the noun sꜥḥ `הדר השמים` (the noun stays `אציל` / `אצילות` in BD). Changed lines: NU6 78.13 `מואצל` →
`הָדוּר`, 78.19 `האציל` → `הידר`, 78.21 `הרי מואצל אתה` → `הרי הָדוּר אתה`, 78.32 and 78.39 `האציל אותי חוֹרוּס` → `הידר אותי
חוֹרוּס` (the refrain stays byte-identical in its three copies), the NU6 intro; Num 11:17 stays an [equivalent] of the concept
(78.13). (Row 7) the horizon god: two TLA lemmas, two names – Rꜥ-Ḥr.w-ꜣḫ.tj (tla70002) `רַא־חַרְאַחְתִּי`, Ḥr.w-ꜣḫ.tj
(tla107800) `חוֹרוּס־אָחְתִּי`, both kept; but NU6 141.3 had a third form for tla70002, `לרַא־חוֹרוּס־אשר־באופק;` → `לרַא־חַרְאַחְתִּי;`
(as TB, NU10 149.S2, 150.D1). **Kept** – (row 8) ḥḏi̯ [2026-12-22 harmonization, renderings §15.6.8: "harm" only; "destroy, lay waste" in PE, NF, IP is `חרב`] `הזיק` / `היזק`: of its 33 tokens (31 lines: AM ×10, MK E132, WE 6,4, BD 11,
26, NU9 137A.26, 145.16, CH 3, 6, 7, 21, MR ×13) the great majority is "harm, damage" (speech, colour, the heart, measures,
cakes, a monument, a city, the sick man's days, "hidden harm" in BD 175); "destroy" fits only CH 21, E132 (MR = MK = the
dossier), NU9 145.16 and perhaps MR E84 – no change in any copy; WE 6,4 `הפריעה` (the rowing girl's stroke) is a narrative
split by sense. (Row 5) the two-lemma pairs of §12.6.13 (jꜣ.w / dwꜣ `הלל`, sk / zjn `ניגב`, nḏ / zꜣu̯ `שמר`, ꜥḏ / psḏ `זוהר`, ṯꜣi̯ /
nḥm `נטל`, the oar words, jm.j-rʾ / ns `לשון`, rri̯ / šꜣj `חזיר`, nrw / ḥr.yt `אימה`, qfdn.w / jꜥnꜥ `בבון`): synonyms in a
non-Semitic corpus (guidelines §6.7, principle 1); they share texts but no line renders the two lemmas alike (NU4 122-1.3
keeps wsr.w `משוטי־החתירה` apart from ḥmw `המשוט` [2026-12-22 harmonization, renderings §15.6.8: `משוט־ההגה`]); twꜣ is `עני` throughout; šwꜣ.w `רָשׁ` (MR E27, E42, beside twꜣ `עני`) /
SI B309 `מסכן` by text, AM 26.13 a double analysis (šwꜣ / twꜣ) `עני`. (Row 6) mr.w, sḫt, jꜣ.t, qnj.t, ḫꜣw.t, wpi̯: by text and
sense, as §12.6.10–12.6.11 record.

## 13. The Pyramid Texts of Unas, the whole pyramid (Round 8 run 1, 2026-11-13; fixed by the coordinator before the first line)

**Scope** (the plan's Round 8 run 1, egypt-01; guidelines §1 "completing means the whole text"): project 10
(`10-טקסטי-הפירמידה-של-אונאס/`): every spell on the walls of the pyramid of Unas (Wnjs, last king of the 5th dynasty,
c. 2350 BCE, Saqqara) in **wall order** – Sethe's columns 1–649, Allen 2013's 231 occurrences of 228 spells: the burial
chamber (north wall: the offering ritual, PT 23–171; east gable, south and east walls: the resurrection ritual, PT
204–224 with the litany PT 219; west gable: the serpent spells PT 226–243), the passage (PT 199, 32, 23, 25, 200,
244–246), the antechamber (west gable and wall PT 247–260, south wall PT 260–272, east gable PT 273–276 with the "Cannibal
Hymn" 273–274, east wall PT 277–301, north wall PT 302–312) and the corridor (PT 313–321). Project 2's four PT spells
(571, 486, 527, 600) are not Unas's (Pepi I, Merenre, Pepi II) and stay there; this project points to them in its
`project.md`.

### 13.1 The base, the keys, the labels, the witness tags
- **The composite** `10-…/composite-UN.tsv` (made by `10-…/make_composite.py`; `../sources/AED-TEI/README.md`): one row
  per **line of Allen 2013** (*A New Concordance of the Pyramid Texts* I, the standard numbering: `PT 213.1` …) of each
  Unas occurrence, cut from an AED-TEI record: **Unas's own (1,232 lines)**, or, where the TLA did not record Unas's copy,
  the earliest good later copy – Teti (68), Pepi I (61), Merenre (18), Pepi II (26), Queen Neith (142, mostly the
  offering ritual, where the kings' copies are broken) – or, for the few spells AED lacks or holds only in copies that
  do not match (PT 39, 40, 44, 52, 86, 167, 169, 271, 281, 284, 303: 58 lines), **Allen's transcription** (©, consulted
  locally, `egypt_tools.py allen`; the annotated file carries a reference instead of the transliteration line).
- **Labels** `<spell>[#<occurrence>].<Allen line>`: `213.1`; `23-24.2` (Allen's combined numbers); the ritual's repeated
  spells `25#2.3`, `32#4.2` (the 2nd … 4th occurrence on the walls); `278.2b`, `301.35b` (Allen's numbering repeats a
  number). Allen's lines that the witness lacks (most often a rubric of other pyramids) are not rows.
- **The keys** (one annotated file each, in wall order): UN1 burial chamber north wall, registers i–ii (PT 23–116; 217
  lines); UN2 north wall register iii (PT 117–171; 143); UN3 east gable and south wall (PT 204–218; 185); UN4 the litany
  PT 219 and the east wall (PT 220–224; 209); UN5 the west gable (the serpent spells, PT 226–243) and the passage (PT 199,
  32, 23, 25, 200, 244–246; 124); UN6 antechamber west gable and west wall (PT 247–260; 206); UN7 antechamber south wall
  and east gable (PT 260–276; 198); UN8 antechamber east wall (PT 277–301; 127); UN9 antechamber north wall and the
  corridor (PT 302–321; 198).
- **The witness tag** (guidelines §6.8 `{<siglum>}`): a line from another pyramid opens with `{טטי}` (Teti), `{פפי א}`
  (Pepi I), `{מרנרא}` (Merenre), `{פפי ב}` (Pepi II), `{נית}` (Neith); a line read from Allen with `{אלן}`. Checked by
  `verify` (`WITNESS`). **The other king's name is translated as written** (`פֶּפִּי`, `טֶטִי`; Neith's copy speaks of
  "the Osiris Neith", feminine): the tag tells the reader why; the intro says that Unas's wall has his own name there.
- `data UN<k> [FROM [TO]]` shows, under each line, **Allen's line** (all the pyramids' variants, the oldest first – a
  check of the AED cut and of Unas's own reading; never copied into the file) and the witness; `tr` the TLA's German
  (after drafting); `allen UN<k> [FROM [TO]]` Allen's lines alone.

### 13.2 Names (★ = always vocalized; §3, §11.2, §12.2 hold)
| Egyptian | Hebrew | Note |
|---|---|---|
| Wnjs (Unas, Unis, Wenis) | `אוּנָאס` (plain `אונאס`) | **never `אונס`** ("rape"; a TRAP in `verify`); the Hebrew usage (Wikipedia `אונאס`) |
| Ttj; Ppy (Pepi I, Mry-Rꜥ); Mrj-n-Rꜥ; Ppy Nfr-kꜣ-Rꜥ (Pepi II) | `טֶטִי`; `פֶּפִּי` (`מְרִירַא`); `מֶרֶנְרַא`; `פֶּפִּי נֶפֶרְכָּרֶע` | as project 2 |
| N(j).t (Queen Neith; the goddess Neith) | `נֵית` ★ | |
| Wsjr Wnjs ("the Osiris Unas") | `אוֹסִירִיס אוּנָאס` | the dead king addressed as Osiris (a note at the first occurrence per file) |
| Jtm(w), Rꜥ, Šw, Tfnwt, Gbb, Nwt, Wsjr, ꜣs.t, Ḥrw, Stš, Nb.t-ḥw.t, Ḏḥwtj, Jnpw, Ḫprj | `אָתוּם`, `רַא` ★, `שׁוּ` ★, `תֶּפְנוּת`, `גֶּבּ` ★, `נוּת` ★, `אוֹסִירִיס`, `אִיסִיס`, `חוֹרוּס`, `סֵת` ★, `נֶפְתִּיס`, `תְּחוּת`, `אַנוּבִּיס`, `חֶפְּרִי` | §3.1 |
| psḏ.t (ꜥꜣ.t) | `התשיעייה (הגדולה)` | §10.8 |
| Jwnw; Bꜣẖ.w; Dwꜣ.t; ẖr-nṯr | `אוֹן` ★; `בָּאחוּ`; `הַדּוּאַת`; `חֶלְקַת־הָאֵל` | §3.2, §12 |
| sḫ.t-jꜣr.w; sḫ.t-ḥtp | `שְׂדֵה־הָאַגְמוֹנִים`; `שְׂדֵה־הַקּוֹרְבָּנוֹת` | §12.6.1 (project 2 wrote `הַקָּרְבָּנוֹת`: the same word) |
| Ḫntj-jmn.tjw; Wp-wꜣ.wt; Spd(w); Sbk; Mꜣfd.t; Srq.t | `חֶנְתִּי־אִמֶנְתִּיו` ("Foremost of the Westerners"); `וֶפְּוָאוֶת` ("Opener of the Ways"); `סֹפְּדוּ`; `סוֹבֶּךְ`; `מַאפְדֶת`; `סֶרְקֶת` | the first translator who meets a new god fixes it by §2.2 and lists it (Sobek and Mafdet take the Book of the Dead's forms: 2026-11-15 harmonization) |

### 13.3 Key terms (one Hebrew per lemma; the corpus's precedents bind – grep them: `lex`, `grep --all`)
| Egyptian | Hebrew | Note |
|---|---|---|
| ꜣḫ (spirit); ꜣḫ (be an akh, "effective"); sꜣḫ | `אָח`; `היה לאָח` / `מועיל` by sense; `עשה לאָח` | §4.1, §12.6.1 |
| ꜣḫ.t (the horizon, the "Akhet") | `הָאֹפֶק` (plain `האופק`) | BD precedent |
| bꜣ / kꜣ / ḏ.t "body" / ẖꜣ.t "corpse" | `בָּא` ★ / `כָּא` ★ / `גְּוִיָּה` (MT's) / `גופה` | §12.6.1 |
| j.ḫm-sk (the circumpolar stars, "who know no destruction") | `בלתי־כלה` (pl. `הבלתי־כלים`) | project 2 (`בלתי־כָלֶה`) |
| sbꜣ "star"; sꜣḥ (Orion); Spd.t (Sothis) | `כוכב`; `סָאח` (Orion); `סוֹפְּדֶת` (Sothis) | names noted (Orion, Sirius) |
| mꜣq.t "ladder" | `סֻלָּם` (gated) | [equivalent] Gen 28:12 – the only word of the ladder |
| wjꜣ; mskt.t / mꜥnḏ.t | `צִי` ★; `מֶסְקְטֶת` / `מַעַנְגֶ׳ת` | §12.6.1 |
| jr.t-Ḥr.w (also the offering "Eye of Horus") | `עין־חוֹרוּס` | project 2, BD |
| ḥtp.w / ḥtp-dj-nsw | `קורבנות` / `קורבן שהמלך נותן` | |
| qbḥ.w (libation, the cool water) | `מי־הצינה` (the Book of the Dead's word; §13.6.1) | |
| snṯr (incense); nṯr.j (natron); bd (natron, another word) | `קטורת` (translator 1 confirms); `נֶתֶר` (gated) [cognate: loanword – Egyptian nṯr.j > Hebrew `נֶתֶר`, Greek νίτρον]; `בֹּרִית` | Jer 2:22 `כִּי אִם תְּכַבְּסִי בַּנֶּתֶר וְתַרְבִּי לָךְ בֹּרִית` (ירמיהו ב:כב) holds both words of the ritual's two natrons |
| mꜣꜥ-ḫrw | `אֲמִתִּי־הַקּוֹל` | §4.1 (`verify` FORMULA) |
| nb-r-ḏr | `אֲדוֹן הַכֹּל` | §3.1 |
| nsw / nsw-bjtj | `מֶלֶךְ` / `מֶלֶךְ־הַדָּרוֹם־וְהַצָּפוֹן` (HC, WE) | §13.6.1 |
| ḥqꜣ "rule"; sḫm "have power" | `משל`; `שלט בְּ־` | §12.6.2 |
| ḫftj; sbj | `אויב`; `מרד` / `מורד` | §4.4 |
| ḏ.t / nḥḥ | `עַד` / `נֶצַח` | `עוֹלָם` never |
| wnm "eat" (the Cannibal Hymn); ḥkꜣ.w | `אכל`; `קסמים` (the god Ḥkꜣ `חֶקָא`) | |
| ḥfꜣw and the serpent words | `נחש` (gated) | Gen 3 [divergence] only in the apparatus |

### 13.4 Formulas (checked by `verify` in the UN keys)
1. `ḏd-mdw` = `דְּבָרִים לֵאמֹר:` (§6.5); `ḏd-mdw zp 4` = `דברים לאמר, ארבע פעמים:` (project 2's PT527 86); `zp 2` =
   `(פעמיים)`.
2. `hꜣ NN` = `הוֹי` NN (project 2; `הוי אונאס`) – FORMULA in `verify`.
3. The offering formula `Wsjr NN m n=k X` = `אוֹסִירִיס אונאס, קח לך X` (fem. `קחי לך`) – FORMULA in `verify`; `jꜥb n=k
   s(j) r rʾ=k` "join it to your mouth" – the first translator fixes the rest of the offering ritual's frame and lists it
   (the later copies copy it).
4. `mꜣꜥ-ḫrw`, `smꜣꜥ-ḫrw`, `ẖr-nṯr` as §12.4 (FORMULAS scoped to the UN keys too).
5. `n sḏm.t=f` = `טֶרֶם` (§6.5; PT 219's and the "not yet" lines).
6. PT 219's litany (`ꜥnḫ=f ꜥnḫ NN pn, n mt=f n mt NN pn` "as he lives, this Unas lives …", addressed to god after god):
   fixed by its first copy (219.1–219.6) and copied byte for byte, changing only the god and his place.

### 13.5 Reserved and gated (added to §5; `UNAS` in `egypt_tools.py`)
The tale gates (§11.4, `TALES`) apply to the UN keys. Added: `סֻלָּם` only for mꜣq.t (Gen 28:12); `שָׂרָף` never (Num
21:6–8, Isa 6:2, 14:29, 30:6: the serpent spells render each serpent word by its own sense); `מַלְאָךְ` never (wpw.tj =
`שָׁלִיחַ`). **Look for** (the brief says "look for", never "translate as"): the ladder and the ascent to the sky (PT
304–306, 310: Gen 28:12; Elijah 2 Kgs 2:11); the king among the stars (Isa 14:13 "I will ascend above the stars of God" –
a [divergence]: the Egyptian king succeeds); the gates of heaven opened (PT 220–222: Ps 24:7–9 `שְׂאוּ שְׁעָרִים`); the
sun's son / the father's embrace (Ps 2:7); the serpent spells (Gen 3:14–15 "dust", the heel; their possible Semitic
words: Steiner 2011, a note); the Cannibal Hymn (PT 273–274: no biblical parallel – say so, and explain it on its own
terms); "he did not go dead, he went alive" (PT 213.1: Gen 5:24 Enoch, 2 Kgs 2:11); the offering ritual's lists (Lev
1–7: [divergence] – food for the dead king, not for a god); Nun and "not yet" (Gen 1:2, 2:5).

### 13.6 Proposals merged (filled by the coordinator after each translator)
#### 13.6.1 UN3 (PT 204–218), translator 1, merged 2026-11-13 (binding for UN1–UN9; full list in `10-…/project.md`, "UN3", Proposals)
1. **Address:** `hꜣ Wnjs` `הוֹי אונאס`; `Wnjs pn` `אונאס זה`; `j` `הוֹ`; the emphatic `r=f` / `jr=k` / `jr=ṯn` `אפוא`; mn "So-and-so" `פלוני`.
2. **Refrains (copied byte for byte):** PT 217 `אָתוּם, בא אליך אונאס זה, אָח בלתי־כלה, …`; `בָּא אפוא אונאס זה, אָח בלתי־כלה:`
   (the verb vocalized in all copies); `X, לכו, הודיעו לאֵלֵי Y ולאָחִים שלהם:`; `אשר יחפוץ שיחיה – יחיה הוא; …`; 213.1
   `הוֹי אונאס, לא הלכת מת – הלכת חי!`.
3. **The offering vocabulary (UN1–UN2 follow it):** tʾ `לחם`, ḥnq.t `שֵׁכָר`, jt `שעורה`, bd.t `כוסמת`, jrp `יין`, (j)ḫ.t `מנה`,
   jš.tt `ארוחה`, ꜥꜣb.t `מנחה`, ḥtp.t `קורבנות`, ḏfꜣw `מזון`, qbḥ `מי־הצינה`, wdpw `מֶלְצַר`, sšm `טבח`; the rubric as a list
   line (`שוק עם עוגת־סָאשֶׁרֶת! ארבעה חופני מים!`); bw.t `תועבה`, bwi̯ `תיעב`, ḥs `צואה`, wzš.t `שתן`, twri̯ `נִזָּר מ־`.
4. **Terms:** bꜣ (verb) `היה לבָּא` beside ꜣḫ `היה לאָח`; j:ḫm-sk `בלתי־כלה` / `הבלתי־כלים`; wpw.t `שליחויות` (`שליח` = wpwtj);
   jnw `צירים`; ḥwwtj `רצים`; jp (hearts) `פקד`; ṯnj `ייחד` (`הבדיל` never); mḫnt `קלסתר`; zꜣ.tj Jtm `התאומים של אָתוּם`;
   nsw-bjtj `מֶלֶךְ־הַדָּרוֹם־וְהַצָּפוֹן`; ḫwrr transliterated `?`. Mut `מוּת` ★ (unvocalized "die"). ~25 new names in project.md.
5. **Open (for the user):** zj and šmj both `הלך`; jꜣq `עלה` / sjꜥ `העלה` (one root, two lemmas).
#### 13.6.2 UN4 (PT 219–224), translator 2, merged 2026-11-13 (full list in `10-…/project.md`, "UN4")
1. **PT 219's frame** (byte for byte in every copy; only the god and the kinship word change): `X, בנך הוא זה, אוֹסִירִיס,
   אשר נתת לו *להחלים* ולחיות:` / `חי הוא – חי אונאס זה; לא מת הוא – לא מת אונאס זה;` / `לא כָּלָה הוא – …` / nhp `*השכים*?`
   (the Cow's; later pyramids have wḏꜥ); Seth and Thoth passive `אשר ניתן לו …`.
2. **Terms:** causative rḏi̯ + verb `נתן ל־` + infinitive (`הניח`: `הנחתם` trips the `חתם` gate); ski̯ `כָּלָה` ★ ("bride");
   the Red Crown `הכתר־האדום`, nsr.t `נֶסֶרֶת`, wr.t-ḥkꜣ.w `גדולת־הקסמים`; ḥtp ḥr `נח על`; ꜥb.w "purity" `זוך` / "impurity"
   `טומאה`; hj `הֵי`, jh `אִיהּ`; nḏ `הגן` (PT486 / PT600 `שמר`: a split for the lead; **2026-11-15: `שמר`**, §13.7); bꜣ "leopard skin" `פרוות־נמר`.
3. **Open (for the user):** wn / wpi̯ both `פתח`; nhp `השכים`?; ꜥb.w `טומאה` vs NU3 `עבֵרה`; ꜥḥꜥ `עמוד` (not `קום`); Ndj `נֶדִי` / NU5 `נֶדוּ`.
#### 13.6.3 UN5 (PT 226–243, 199, 32, 23, 25, 200, 244–246), translator 3, merged 2026-11-13 (full list in `10-…/project.md`, "UN5")
1. **The passage's copies of PT 32, 23–24, 25 bind UN1's** (UN1 changes only what its Egyptian changes): `האלה, אוֹסִירִיס,
   מי־הצינה שלך האלה, הוֹי אונאס, יצאו מאת בנך, יצאו מאת חוֹרוּס.`; `הלך ההולך עם הכָּא שלו; …`. Rubrics: an action =
   verbal noun + full stop (`נתינת מי־הצינה.`, `ניסוך.`), an item = the bare noun (`קטורת.`).
2. **The serpents (bind UN8's PT 277, 289, 297–299):** ḥfꜣw `נחש` (the only licensed serpent word); nꜥw / nꜥ.t `המתפתל` /
   `המתפתלת`; kꜣ "male snake" `הזכר`; ḏ.t "cobra" `המזדקפת`; srq.t `עקרב`; zpꜣ `נַדָּל`; hjw `הִיוּ` ★ (TRAP added);
   j:ḫr zbn `נְפוֹל! זְחַל!`; šnj "encircle" `הוקף` / "conjure" `הושבע`; tf `ריר`, jšw `רוק`, ṯf `פלוט` (psg `ירק`); ḫm `התנכר`
   / `לא הכיר`; bdd `בושם` (`ניחוח` avoided); the possibly foreign words transliterated with `?`, one note on Steiner 2011.
3. **Gate fixed (the coordinator):** the `נשך` "interest" gate now licenses the verb by pzḥ (tla62220).
4. **Open (for the user):** hjw transliterated; sḏr `שכב` beside nk `שכב עם`; sṯ `ריח` (TB) / MK E134 `בושם`; `מָאפְדֶת` /
   NU `מַאפְדֶת`.
#### 13.6.4 UN6 (PT 247–260; the whole of PT 260), translator 4, merged 2026-11-13 (full list in `10-…/project.md`, "UN6")
1. **Fixed for later copies:** PT 254.7 `אשר ימצא אונאס בדרכו – יאכל הוא אותו לו, *נָא*?.` (the Cannibal Hymn's line:
   UN7 273-274.45 and UN8 299.5 copy it); PT 260.1 `הוֹ גֶּבּ, שור נוּת! חוֹרוּס הוא אונאס, יורש אביו.` (PT 260 is UN6's
   whole; UN7 begins at 261.1).
2. **Terms:** jꜥr.t (uraeus) `פתן` (BD); ꜣḫ.t (uraeus) `הָאָחֶת` ★ ("one"); zššn `שׁוֹשָׁן`, zšzš transliterated, nḫb `ניצן`;
   wḏꜥ "separate" `הפריד`, wḏꜥ mdw `דן (דין)`; wpi̯ `פלח`; ḏꜣḏꜣ.t `ועד`; mꜣꜥ.tj `שתי האמת`; mtrw `עֵד`; snḏ `יראה`, nrw
   `אימה`, sdꜣ `רעד`, snhd `הבעית`; bjꜣ `ימת־השמים` (`רקיע` never); pšn `סדק`; ꜣm `להט`; pḥ.wj `אחרית`; Jmn.t nfr.t
   `המערב־היפה`; `ברַא` "with Re" → `את רַא` (the ברא gate); `האלה` "these" vocalized `הָאֵלֶּה`.
3. **Ruling (the coordinator):** tfn / tfn.t "orphan" (260.5) = `יָתוֹם` / `יְתוֹמָה` – the natural word; avoiding it would
   hide an echo (guidelines §6.4): the `יתום` gate now licenses tfn; the UN6 reviewer replaces the draft's `חסר־האב`.
4. **Open (for the user):** bḏ / pꜣḏ both `כדור`; šꜣs / swꜣ `חלף`; ḥnw.t / ꜥb both `קרן`; `הָאָחֶת` (a coinage); 247.15,
   252.7 partly unintelligible.
#### 13.6.5 UN7 (PT 261–276, the Cannibal Hymn), translator 5, merged 2026-11-13 (full list in `10-…/project.md`, "UN7")
1. **Copied:** 273-274.45 = PT 254.7 (changing only `wr`, `=f`). **For later copies:** UN8 299.5 copies 273-274.45, UN9
   307.15 copies 270.4; PT 262's litany `אל תתנכר לאונאס, X: הרי יודע אתה אותו – הרי יודע הוא אותך.`
2. **The hymn:** wnm `אכל`, ꜥm `בלע`, rḫs `שחט`, ḏꜣd `דקר`, mds `קטל` (**2026-11-15: `ערץ`**, §13.7), fsj `בישל`; wḥꜣ.t `קלחת`, ktj.t `כירה`, kꜣp.t `מוקד`;
   ḥkꜣ `קסם`, ꜣḫ.w "powers" `גבורות` (BD), sjꜣ `הכרה`; smsw `בכיר` (`בכור` never here: no Ex 12:29 echo, [absent] at
   273-274.20); jḥy `קדר` (kkw `חושך`); jꜥj `נסק` (jꜣq `עלה`); ḏꜣi̯ intransitive `חצה` / transitive `העביר`; Geb's "back"
   `גַּב` vocalized beside `גֶּבּ`.
3. **Open (for the user):** mds `קוטל` / BD `עורץ`; mšrw.t `סעודת־ערב` / UN6 ms.wt `ארוחת־ערב`; the ḏꜣi̯ split by valence;
   jꜥj / sjꜥ two roots; PT 271's unclear lines (Allen only); 273-274.56 fjw "be disgusted" (TLA), not "rejoice".
#### 13.6.6 UN8 (PT 277–301), translator 6, merged 2026-11-13 (full list in `10-…/project.md`, "UN8")
1. **Copied:** 277.2, 289.2 = UN5 229.3 (`נְפוֹל! זְחַל!`; 297.5 `נְפוֹל! שכב! זְחַל!`); 299.5 = UN7 273-274.45; 293.7 = UN5
   237.2; 299.1 = UN5 240.1.
2. **Collisions settled in the draft:** ṯfj `נוּס`, jfn `סוֹב`, šꜣs (trample) `דרס`, nḥb.t `צוואר`, ḏnj.t `חבית`, šw (shade)
   `סוכך`; ḫsf `הדף`; Ṯḥnw `צְ׳חֶנוּ` (not `לוב`); PT 301 "in this your name of X" `בשמך זה, "X"`; šnḏ.t `שִׁטָּה` [cognate].
3. **Gate fixed (the coordinator):** the `חם` gate licenses Ḫm after a hyphen (`Ḫnt(,j)-Ḫm`).
4. **Kept by sense (the coordinator):** mtw.t "semen" `זרע` / a snake's "venom" `ארס` (298.4) – one lemma, two senses.
5. **Open (for the user):** nꜣš.wtj (a name that sounds like `נחש`) kept transliterated; the unidentified words of PT 281,
   284, 285–286 (Steiner 2011 might read some); 300.3–4 the AED's "our brother (?)" against Allen's "these two brothers";
   Sobek `סֻבֶּךְ` / NU7 `סוֹבֶּךְ` (for the lead).
#### 13.6.7 UN9 (PT 302–321), translator 7, merged 2026-11-13 (full list in `10-…/project.md`, "UN9")
1. **The ladder:** mꜣq.t `סֻלָּם` (304.2, 305.1–2, 306.9 `בשמה זה, "סולם"`); ṯꜣz "tie" `קשר` (the ladder is tied); Gen 28:12
   written out at 305.1. **Copied:** 307.15 = UN7 270.4; 314.2 = UN5 229.3.
2. **Collisions settled:** `סגריר`, `שליחה`, `מְנַחֶה` ★, `מסכן` (≠ twꜣ `עני`).
3. **The coordinator's fix (2026-11-13): the composite had dropped every word of an AED record before the first or after
   the last word the alignment matched** – the opening rubric `ḏ(d)-mdw` of 83 spells (each first line now opens
   `דְּבָרִים לֵאמֹר:`, applied by script to UN3–UN9, a note in each פירוק) and the tail of 302.24 ("people, Unas flies away
   from you", now translated). `make_composite.py` extends each occurrence's first and last rows to the record's edges.
4. **Open (for the user):** sḏr `לן` (UN5 `שכב`); ḥꜣj `עירומות` (NU8 `חשוף`); 311.3 / 311.7 keep both layers of the wall
   (first person and its correction); 321.1 sfr.t ḥtp.t; ty `ציה?`.
#### 13.6.8 UN1 (PT 23–116, the offering ritual i–ii), translator 8, merged 2026-11-13 (full list in `10-…/project.md`, "UN1"; binding for UN2)
1. **The frame:** `m n=k X` `קח לך X`; `jꜥb n=k s(j) r rʾ=k` `קבץ לך אותה אל פיך!`; `ḫwi̯ … sḏm=f` `הגן – פן …`; PT 23–24, 25, 32
   = UN5's copies (verify: identical but for the Egyptian's own differences). Neith's rows keep the masculine grammar the
   Egyptian is written in (`קח לך`, `נֵית זה`; the TLA makes them feminine): open for the user.
2. **The rubrics:** action = verbal noun + full stop (`ניסוך.`, `הרמה.`); item = bare noun + count (`לחם־וּט, אחד.`, `יין,
   לגין־גביש שחור, אחד.`, `בורית, גרגר אחד.`, `מים, שני ספלים.`); Allen's cross-reference rows `{אלן} (ראו 39.1)`.
3. **The items:** bd `בורית`, nṯr.j `נֶתֶר`, ṯꜣ `גרגר`, snṯr `קטורת`; mnw `גביש`, hꜣṯs `קנקן` (**2026-11-15: `לָגִין`**), ḥnw.t `קערה`, ꜥ `ספל`, ḏwj.w
   `כד` (**2026-11-15: `קנקן`**, as WE and BD); ḥnq `ליחה` / ḥnq.t `שֵׁכָר`; ḥtp-nzw `קורבן־המלך`, ḥtp-wsḫ.t `קורבן־החצר`; the seven oils `ריח־החג`, `חֶקֶנוּ`,
   `סֶפֶצ׳`, `נֶחֶנֶם`, `תְּוָאוֶת`, `שמן־משובח של ארז`, `שמן־משובח של צְ׳חֶנוּ`; mḏ.t `מרקחת`, mrḥ.t `משחה`; sdm `כחל`,
   msdm.t `פוך`; breads transliterated after `לחם־`.
4. **For the lead:** NU3 105.3 bd `נתר` against §13.3 / HC / UN1 `בורית`; the mineral ḥtm `קערת־אבן?` (57.3: the `חתם`
   loanword gate would block `חֶתֶם`).
#### 13.6.9 UN2 (PT 117–171, the offering ritual iii), translator 9, merged 2026-11-13 (full list in `10-…/project.md`, "UN2")
1. **Copied from UN1 / UN4:** the frame `קח לך את עין־חוֹרוּס, אשר …!`, `הגן – פן …`, `פתח בה את פיך!`, `השלם את עצמך בליחה
   היוצאת ממך!`; Neith's rubric `לנֵית זה. הגשה, ארבע פעמים.`; ḥnk.t `הגשה`.
2. **Items:** ꜣšr.t `צלי`, mjz.t `כָּבֵד`, nnšm `טחול`, ḫpš `כתף`, jwꜥ `עצם־הירך`, spr `צלע`, rʾ `אווז`, zꜣ.t `ברווזה`, mnw.t
   `יונה`, dꜣb `תאנים`, nbs `שיזף`, ꜥgw.t `קלי`, ḥwn.t (the pupil) `אישון`; ꜥ (measure) `ספל`; wines by their place names.
3. **For the lead (splits found):** ꜥ tla34360 `ספל` / `זרוע`; ꜥḥ, sḫt both `צד`; jp `פקד` (UN3) / `מנה` (UN4, UN2); mz `קרב` /
   WE `נגש`; ḏwj.w, ds `כד` / WE `קנקן`; zḫz `עקר` / NU5; spr `צלע` beside UN4's šbtjw `צלעותיך`.

### 13.7 2026-11-15 harmonization (after Round 8; the lead's batch A, `../reports/round-8/harmonization-batch-A.md`)
2026-11-15 harmonization (after Round 8): **changed** – nḏ `שמר` (PT600, BD; `הגן` is ḫwi̯'s): UN4 223.7 `אשר שומרת עליו`,
224.4 = 224.18 `שמור על ילדיך! הישמר לך` (nḏ and zꜣu̯ meet in one line for the first time: the binyan keeps them apart, §10.12.3),
UN6 250.6 `השמור`, 254.46 `שמר אונאס על עצמו`; ꜥb.w tla36300 `טומאה` (as UN4 222.25, 222.32; `עבירה` is jw's): NU3 105.4
`הטומאה הרעה ההיא`; bd `בֹּרִית` (HC 76, UN1): NU3 105.3 `בורית וקטורת` (+ NU4 79.7's note) – and the `נתר` gate now covers the
whole corpus (`נֶתֶר` nṯr.j, `נתרון` ḥzmn); mds `ערץ` (BD 17.86, 144.18–19, 149.77, UN6 254.18; `קטל` is Merikare's sqr):
UN7 273-274.28 `העורץ את האדונים`; sḏr `שכב` (§11.3; the vigil of BD 18.15): UN9 302.10 `אשר שוכבים` (the sense "sleep",
opposite rs "wake", keeps `ישן`: AM ×4, UN3 210.2); ḥꜣi̯ "be naked" `עירום` (UN9 308.5; `חשף` is kfi̯'s): NU8 96.9 `עירום היום
לפניי`; sṯj tla148990 `ריח` (UN1, UN5, UN7, NU4 86.2; `בושם` is bdd's): MK E134 = MR E134 `*[מן] הריח*?` (the fifth-day
dossier's copy is the lead's: `[סטייה מן התיק]`, and `verify` now lists it as pending, as WC's); Sobek `סוֹבֶּךְ`, Mafdet
`מַאפְדֶת` (BD's forms; §13.2): every UN line and note; Ndj / Ndw tla90700 `נֶדִי` (UN4 222.5, 222.33; as Ndj.t `נֶדִית`):
NU5 64L.24; ḏwj.w `קנקן` (WE, BD 149.2; `כד` is ds's): UN1 110.3; hꜣṯs moved to `לָגִין` (free; `קנקן` is ḏwj.w's): UN1 43.4,
47.4, 48.3 `לגין־גביש`; wpi̯ (the BD's sense split, §12.6.2.3): "cleave, open (a way, the earth)" `פלח` – UN1 81.7 `תפלחי
את דרכו`, UN4 222.30 `תפלח את דרכך`, UN6 254.19 `פילח הוא את הארץ`; "judge between" `פסק בין` (NU8 4.1, TB, MT) – UN6 252.6
`הפוסק (בין) שני האֵלִים`; "open the mouth" (wpi̯ rʾ) `פתח` – NU2 23.4 `אשר פָּתַח בה את פי הָאֵלִים`; spr `הגיע` (the whole
corpus): UN7 268.17 `הגיע אליו הכָּא שלו`; the negated sḏm=f in a promise reads future (PT571, the BD passives NU8 44.4,
NU7 130.8; UN3 211.1, 215.16, 215.35): UN6 258-259.10 `לא ייהרס הוא; אין הורס אותו שם;` (ḫmi̯ `הרס`, BD), 258-259.11 `לא
יֵשֵׁב הוא בוועד האל`. **Kept** (reasons in the batch report): ꜥ tla34360 `ספל` (the offering lists' measure) / `זרוע`
(arm); jp `פקד` (UN3: the judgment of the hearts, as §12.3's jp `מִפְקָד`) / `מנה` (count, assign); mz `קרב` (the Pyramid
Texts: PT600, UN) / `נגש` (the tales; in the offering ritual `הגשה` is ḥnk's); ds `כד`; zḫz `עקר` (tear out the Eye) / NU5
`ייסוטו` (draw back the bolts); mꜣj / rw both `אריה`; the in-project synonym pairs zj / šmj `הלך`, bḏ / pꜣḏ `כדור`,
ḥnw.t / ꜥb `קרן`, spr / šbtjw `צלע`, jni̯ (tla26870) / pḥ / spr `הגיע` (§6.7 principle 1).

## 14. The Instructions, each whole papyrus (Round 9 run 4, 2026-11-16; fixed by the coordinator before the first line)

The plan row: `../translation-program.md`, Round 9 run 4 (EG2); the survey entries egypt-02, egypt-06, egypt-07, egypt-08
(`../curation-surveys/program-2026-11/region--egypt.md`). Five projects, nine KEYs, 668 base lines (≈ 11,600 words), all
from AED-TEI (TLA 2018, CC BY-SA 4.0). The corpus's §3–§13 bind (names, the grammar mapping, the key terms, the gates);
this section adds what the Instructions need. A brief says "look for", never "translate as": read the transliteration.

### 14.1 The texts (KEYs) and the labels
| KEY | Project | Text | Base (AED folder) | Lines | Labels |
|---|---|---|---|---|---|
| KG | `11-פפירוס-פריס/` | the end of the Instruction for Kagemni | pPrisse cols. 1–2 (`Kagemni--pPrisse`) | 21 | `1,1`–`2,9` |
| PH | `11-פפירוס-פריס/` | the Instruction of Ptahhotep, version P | pPrisse cols. 4–19 (`Ptahhotep--pPrisse`) | 195 | `4,1`–`19,9` (`5,6-7`, `9,12-13`: the TLA's own labels; no `13,7` in the TLA) |
| AH | `12-פפירוס-סאלייה-2/` | the Instruction of Amenemhat | pSallier II 1,1–3,8 | 28 | `1,1`–`3,8` |
| KH | `12-פפירוס-סאלייה-2/` | the Instruction of Khety (the Satire of the Trades) | pSallier II 3,9–11,5 | 69 | `3,9`–`11,5` |
| NH | `12-פפירוס-סאלייה-2/` | the Hymn to Hapy (the Nile) | pSallier II 11,6–14,11 | 35 | `11,6`–`14,11` |
| AD | `13-מוסר-אני/` | the Instruction of Any: the opening, lost in pBoulaq 4 | pDeM 1 (Quack's D) x+1,1–x+7,6 | 50 | `Dx+1.1`–`Dx+7.6` (`Dx+2.0`, `Dx+5.0`: the dates written between the lines) |
| AN | `13-מוסר-אני/` | the Instruction of Any | pBoulaq 4 recto (Quack's B) 13,x+1–23,17 | 179 | `13.x+1`–`23.17` (`14.1-5` one TLA line) |
| NF | `14-נבואת-נפרתי/` | Neferti | pPetersburg 1116B verso | 71 | `1`–`71` |
| KP | `15-תלונות-חחפרעסנב/` | the Complaints of Khakheperreseneb | the writing board BM EA 5645 | 20 | `R1`–`R14`, `V1`–`V6` |

- The TLA's opening `?` row of PH, KH, AN, NF (only gap marks: "the lost beginning") is not an entry; each text's intro
  says what is lost before its first line.
- **AD joins AN** at D x+7.7 = B 13,x+3 (`dgꜣs =k r s,t` ~ `[dgs]? =k m s,t`): AD ends at D x+7.6, and AN's first four
  lines are the fragments of B's damaged first page. The title of Any (`ḥꜣ,t-ꜥ m sbꜣ,yt mtr.wj …`) survives only on the
  tablet tBerlin 8934 (`data AD --wit`): the AD intro quotes it in Hebrew.
- The witnesses (`data KEY --wit`): PH – pBM 10371+10435 (L1), pBM 10509 (L2), tCarnarvon 1 (C); AH – pMillingen; NH –
  pChester Beatty V, pAnastasi VII; AD – tBerlin 8934, pGuimet 16959; AN – pDeM 1, pGuimet, pSaqqara, pChester Beatty V
  and six ostraca; KP – oCairo JE 50249. A restoration from a witness is `[ ]` with "משוחזר על פי <siglum>" in the entry.

### 14.2 Names (★ = always vocalized; §3, §11.2, §12.2, §13.2 hold)
| Egyptian | Hebrew | Note |
|---|---|---|
| Kꜣ-gm.n=j | `קָגֶמְנִי` | |
| Ḥwnj; Snfrw | `חוּנִי`; `סְנֶפְרוּ` | Kagemni's kings (KG 2,x); Neferti's king (NF) |
| Ptḥ-ḥtp | `פְּתָח־חֹתֶפּ` ★ | the Ptah trap (§5.3) fires on an unvocalized `פתח` before the maqaf |
| Jssj | `אִיסֶסִי` | the king of PH 4,1 |
| Jmn-m-ḥꜣ.t; Sḥtp-jb-Rꜥ | `אֲמֶנֶמְחַת`; `סְחֶתֶפּ־אִיבּ־רַא` | AH's king (the pattern of `אֲמֶנֶמוֹפֶּה`); Re = `רַא` (§3) |
| Z-n-Wsr.t | `סֶנוּסֶרֶת` | §11.2 |
| Ḫty; Dwꜣ-ḫty / Dwꜣ=f | `חֶתִי` (MR); `דּוּאָאוּף` | KH's author and his father; spell the father as the base writes him |
| Ḥꜥpj | `חַעְפִּי` | the Nile flood as a god (NH); jtrw = `יְאֹר` (§4.2, the loanword: only for jtrw) |
| Jnj | `אָנִי` ★ | trap (`אני` "I"): in a line that names him, the pronoun is vocalized `אֲנִי` |
| Ḫnsw-ḥtp | `חוֹנְסוּ־חֹתֶפּ` | Any's son |
| Nfr.tj | `נֶפֶרְתִּי` | |
| Jmnj | `אָמֵנִי` | Neferti's coming king (= Amenemhat I) |
| Bꜣst.t | `בָּאסְטֶת` | [2026-12-23, §16.7.15: NU1's spelling; was `בַּסְטֶת`] |
| Ḫꜥ-ḫpr-Rꜥ-snb | `חַע־חֶפֶּר־רַא־סֶנֶבּ` | `רַא` per §3 (an unvocalized `רע` would trip the Re trap); Snj `סֶנִי` (his other name) |
| Jwnw | `אוֹן` ★ | §3 |
| ꜥꜣm.w; Sṯ.tjw | `הָעַאמוּ` (§11.2); `הַסֶּטִיּוּ` | the Asiatics (NF) |

### 14.3 Key terms (one Hebrew per lemma; the corpus's precedents bind – check `lexmap <lemma id>` and `grep --all`)
- **The genre's own words:** sbꜣ.yt = `מוּסָר` (corpus; `תּוֹרָה` never); the title ḥꜣ.t-ꜥ m sbꜣ.yt = `רֵאשִׁית הַמּוּסָר`
  (AM 1.1; a formula below); sbꜣ "teach" = `לִמֵּד` (unless the corpus has fixed another: `lexmap tla131380`); mtr.t
  "instruction, testimony" = check MR / NU (`עֵד` is mtr.w, §12); sḏm "hear, obey" = `שָׁמַע` [equivalent Prov 1:8;
  4:1] – Ptahhotep's epilogue on hearing (PH 16–19) turns on sḏm: one Hebrew for every form (sḏm.w "the hearer"
  `הַשּׁוֹמֵעַ`); md.t = `דָּבָר`, ḏd = `אָמַר`, mdwi̯ = `דִּבֵּר` (§4).
- **Knowing and not knowing:** rḫ = `יָדַע`; rḫ-ḫ.t = `יוֹדֵעַ־דָּבָר`; ḫm "ignorant" = `בּוּר` (Proverbs' `כְּסִיל`,
  `אֱוִיל`, `סָכָל` never, gated); sꜣꜣ / šsꜣ "wise, skilled" = `חָכָם` (gated to them). The "great-hearted" (ꜥꜣ jb, the
  arrogant) = `גְּבַה־לֵב`? – the first translator fixes it (Prov 16:5 `גְּבַהּ־לֵב` would be [equivalent]).
- **The hot and the silent:** pꜣ šmm `הַחַם` ★, gr `שָׁתַק`, gr mꜣꜥ `הַשּׁוֹתֵק הָאֲמִתִּי` (§6.4) – where Ptahhotep and Any use
  them; ꜥwn-jb "greedy" (PH's maxim 19) and ꜥwn.t "greed" = the first translator fixes it (`חַמְדָן` is the root חמד:
  never, TALES; consider `רְעַבְתָּן` / `תַּאַוְתָן`).
- **People:** zꜣ = `בֵּן`; sn = `אָח`; ḫnms "friend" = `רֵעַ` ★ (vocalized always: Re / "evil", the trap); ḫnms.w
  "friends" `רֵעִים` ★; jry "companion" (tla550359) = `חָבֵר`; ḏrḏr "stranger" = `נָכְרִי` (corpus: AM, SI) – where Any
  warns of the woman ḏrḏr / m rwtj, `נָכְרִיָּה` and `מִבַּחוּץ` [equivalent Prov 2:16, 5:20, 7:5] – and `זָר`,
  `זָרָה` never (gated: Prov's own pair); ḥm.t = `אִשָּׁה` (ḥm.t z `אֵשֶׁת אִישׁ`); mw.t = `אֵם`; jt = `אָב`; zẖꜣ.w /
  sš = `סוֹפֵר` (corpus); sr = `שַׂר`; nb = `אָדוֹן`; ḥm=f = `הוֹד מַלְכוּתוֹ` (corpus).
- **Neferti:** ẖry-ḥb = `הַכֹּהֵן־הַקּוֹרֵא` (§11.3); sr "foretell" (tla138950) = `הִגִּיד מֵרֹאשׁ` (the root נבא never);
  the saviour king: nḥm = `הִצִּיל` (משיח and the root ישע never, gated); the chaos words by their own sense, one each
  (ẖnnw `מְהוּמָה` from CH/MR); mꜣꜥ.t `אֱמֶת` / jsf.t `עָוֶל` (§4.1) at NF 68–69 ("Maat comes back, isfet is driven out").
- **Khakheperreseneb:** mꜣw "new" = `חָדָשׁ` (gated to mꜣw: Qoh 1:9–10 `אֵין כָּל חָדָשׁ` is the apparatus's); `הֶבֶל`
  and `תַּחַת הַשֶּׁמֶשׁ` never in a line; ḫpr.t "what happens" = `הַנִּהְיֶה` (corpus ḫpr `נִהְיָה`).
- **Khety (the trades):** the trades by their own words, one Hebrew each, decided by the translator of KH and recorded
  (the professions' list is the text: no Ben Sira 38:24–39:11 diction in the lines; the parallel goes in the apparatus,
  tagged and said to be outside the Tanakh).
- **The Nile Hymn:** jtrw `יְאֹר` (only for jtrw), Ḥꜥpj `חַעְפִּי`, wꜣḏ-wr `הַיָּרֹק־הַגָּדוֹל` (§11.3); mḥ "flood, fill"
  by sense, never `מַבּוּל`; Ps 104 and Ps 65:10–14 in the apparatus only.
- **Amenemhat:** "trust no brother, know no friend" (AH 1,3) – mḥ jb "trust" = `בָּטַח` (check `lexmap` for mḥ-jb); the
  famous echoes Mic 7:5–6, Ps 41:10, Ps 55:13–15 belong to the apparatus.

### 14.4 Formulas and gates (checked by `verify` in the INSTR keys)
- ḥꜣ.t-ꜥ m sbꜣ.yt (jri̯.t.n X) = `רֵאשִׁית הַמּוּסָר (אֲשֶׁר עָשָׂה X)` (AM 1.1).
- m + negative imperative (Middle Egyptian `m jri̯`, tla64410) = `אַל` + future (§6.2).
- ꜣḫ X r Y = `מוּטָב X מִ־Y` (§6.3; the formula fires on any ꜣḫ … r): where ꜣḫ is "useful" / "effective" and not a
  comparison, write `[סטייה מן הנוסחה: ꜣḫ "מועיל", אין כאן השוואה]` in the entry.
- The colophons (jw=f pw … "it has come, from its beginning to its end, as it was found in writing") = one Hebrew,
  fixed by the first translator who meets it and copied byte for byte (PH 19,x; KH, NH ends; AN 23).
- Gated / never (INSTR; `egypt_tools.py gates`): `זר`, `זרה` never; `כסיל`, `אויל`, `אוולת`, `סכל` never; `חכם` /
  `חכמה` only for sꜣꜣ / šsꜣ; `הבל` never; `חדש` only for mꜣw; the root נבא never; `משיח` and the root ישע never; the
  root חזה only for a seeing verb; and the TALES gates (the Decalogue, Gen 39, Ps 15 / 24, Deut 26) apply to INSTR.
  Traps: `אני` (Any), `רע` (the friend ḫnms).

### 14.5 Proposals merged (filled by the coordinator after each translator)
- **14.5.1 Translator 1 (KG 1,1–2,9; PH 4,1–8,14), merged 2026-11-16** (the full list with lemma ids: `11-פפירוס-פריס/project.md`, Proposals 1–12). Bind the later texts: sbꜣ (tla131210) `לִמֵּד`; sbꜣ.yt n.t X `מוּסַר X`; md.t nfr.t `הַדָּבָר הַטּוֹב`; sḏm `שָׁמַע` in every form (sḏm.yw `הַשּׁוֹמְעִים`); rḫ `יָדַע` / rḫ (noun) `דַּעַת` / rḫ.w `הַיּוֹדֵעַ`; ḫm (tla116920) `בּוּר`, ḫm (verb) `לֹא יָדַע`; ꜥꜣi̯ jb `יִגְדַּל לֵב` (`גְּבַהּ לֵב` only in the apparatus), wr jb `גְּדוֹל־הַלֵּב`; gr.w `הַשּׁוֹתֵק`, gr `שָׁתַק`, gr (noun) `שְׁתִיקָה`; ꜥwn-jb `בֶּצַע־לֵב` (BD 23), ꜣfꜥ `גַּרְגְּרָנוּת` / `גַּרְגְּרָן`, skn `רַעַבְתָּן`, ḥnti̯ `לָהוּט`; mꜣꜥ.t `אֱמֶת`, hp `חוֹק`; ṯꜣ.tj `וָזִיר`; sḫr `עֵצָה`; ḏꜣjs.w `מִתְוַכֵּחַ`; zni̯ `חָרַג` (`עָבַר עַל` stays thi̯'s). **The colophon** jwi̯=f pw (ḥꜣ.t=f r pḥ.wj=fj mj gmi̯.t m zẖꜣ) = `בא הוא, מתחילתו עד קצו, כפי שנמצא בכתב.` (Sinuhe B311, byte for byte; KG 2,9 has only `בא הוא`). Open: AM 27.10–11 `הבער` → `הבור` (for the finalization); skn `רעבתן` also AM 8.2's ḥnwtj (a split, kept for review). Gate exemptions added (whole words a prefix class misread): `לבסוף`, `הופרעה`, `מעולם`.
- **14.5.2 Translator 1, PH 9,1–14,13, merged 2026-11-16** (`11-פפירוס-פריס/project.md`): ḫnms `רֵעַ` / `רֵעוּת` / `הִתְרוֹעֵעַ`; ꜥq "confidant" `מְקֹרָב`; tꜣ-ẖ.t `רוֹתֵחַ־הַבֶּטֶן`, tꜣ jb `רוֹתֵחַ־הַלֵּב` (BD's tꜣ `רותח`), qb ẖ.t `קַר־הַבֶּטֶן`; qꜣi̯ jb `יָרוּם לֵב` (≠ ꜥꜣi̯ jb `יִגְדַּל לֵב`); ꜥwn (verb) `בָּצַע`; wḏꜥ `דָּן`, wḏꜥ.t `הַכְרָעָה`; psš.t `חֲלֻקָּה`; kꜣ.w "food" `מָזוֹן` (the kꜣ pun noted); n pꜣu̯ `מֵעוֹלָם לֹא`. **Coordinator's rulings:** msd.t "what is hated" = `שְׂנוּאָה` / `הַשָּׂנוּא` (`תּוֹעֵבָה` stays bw.t's: the collision is fixed in PH); jm.t-pr "house-deed" `צַוָּאָה` kept as a split from NU1's `שטר־הבית` (for the finalization); ꜥḥꜥ, qꜥḥ, dꜣjr, sḫr – one Hebrew each inside this run (the translator of each later text follows PH). Tool gap (for the finalization): the refusal-verb gate's prefix class lacks the imperfect prefixes (`תסרב` passed; fixed in KG by hand).
- **14.5.3 Translator 1, PH 15,1–19,9, merged 2026-11-16:** PH whole. rḫ-ḫ.t `יוֹדֵעַ־הַדָּבָר`; jmꜣḫ / jmꜣḫ.y `כָּבוֹד` / `נִכְבָּד`; jsf.t `עָוֶל`; the colophon string used (PH 19,9). **Correction (the coordinator):** §14.4's gate wrongly barred `כסיל`, which the corpus licenses for wḫꜣ (§5.2, Amenemope): the gate now bars only `אויל` / `אוולת` / `סכל`, and wḫꜣ is `כְּסִיל` in every text (PH's `שוטה` lines are aligned by the reviewer).
- **14.5.4 Translator 2, AH 1,1–3,8 and KH 3,9–11,5, merged 2026-11-16** (`12-פפירוס-סאלייה-2/project.md`, Proposals): the title `רֵאשִׁית הַמּוּסָר אֲשֶׁר עָשָׂה X`; the Sallier colophon jwi̯=s pw nfr m-ḥtp `בא הוא, בטוב, בנחת,` (PH's `בא הוא` byte for byte; AM 27.18 likewise ignores the feminine) and the dedication `לכָּא של המשובח, המעולה, הטוב בהתנהגות` (AH 3,8 = KH 11,5); jqr `מְעֻלֶּה` (ꜣḫ keeps `מועיל`); mḥ jb `בָּטַח`; sḫpr `הֵקִים`; Elephantine `יֵב`; sš / zẖꜣ.w `סוֹפֵר`, ʿ.t-sbꜣ `בֵּית־הַסֵּפֶר`, director `מְפַקֵּחַ`; the trades, one Hebrew each (the list in the project). Splits for the finalization: ḫsf `הִרְחִיק` (AH) / `יִסֵּר` (PH, MR); sḫpr's earlier corpus renderings. Tool: the `נחש` gate's licence gained the spelling `zꜣ-tꜣ` (the translator's minimal fix, reviewed and kept). `check_bible_quotes.py` reads a Ben Sira reference in the quotation form as Genesis: cite Ben Sira in words.
- **14.5.5 Translator 2, NH 11,6–14,11, KP R1–V6, NF 1–71, merged 2026-12-18** (the run stopped at the 5-hour limit on 2026-11-16 with NF drafted and reviewed; resumed in range A): rḏi̯ n=k "I show you (the land)" `אַצִּיג לְפָנֶיךָ`; jꜥrꜥ.t `אוּרֵאוּס`; ḫtmw `נוֹשֵׂא־הַחוֹתָם`; shꜣ `מְבוּכָה` / `נָבוֹךְ`; mn.t `מַכְאוֹב`; ḏfꜣw `מִחְיָה`; nt "flood" `שֶׁטֶף`; names `חֶקָא־עַנְגֶ׳`, `חֶן־נֶחֶן`, `הַתְּמֶחוּ`. The `גבול` licence gained tšꜣ / tla169650 (the same lemma as AM's tꜣš; the translator's minimal fix, kept). For the finalization: nḥm `הציל` / `נטל` (a split by sense); NF's doubled analyses print as `[…]` (the tool's ` / ` treatment is Amenemope's only).
- **14.5.6 Translator 3, AD Dx+1.1–Dx+7.6 and AN 13.x+1–17.17, merged 2026-12-18** (`13-מוסר-אני/project.md`): the interlinear dates `החודש הראשון של עונת־ההצפה, היום השלישי` (SI R5's pattern); Nefertari `נֶפֶרְתָּרִי`; nḏnḏ `שָׁאַל`, gmḥ `הֵצִיץ`, qnd `כָּעַס`, ꜣd `זָעַם`, wṯs `הִכְרִיז`, mtr (verb) `הֵעִיד`, "instruct" `הִדְרִיךְ` (mtr.w `עֵד` ★); wn.w `נְכָסִים`; ṯꜣy `גִּנּוּי`; snnw "second-rate" `פָּסוּל`; ẖ.t "generations" `דּוֹרוֹת`; jn.t `גֵּיא־הַמֵּתִים`; ꜥḏd `עֶלֶם`, rnn `בָּחוּר`, ḥwn `צָעִיר`; bꜣk.w "wage" `תְּמוּרָה`; ḫnš `הִסְרִיחַ` (KH), ṯnḥ `מִצְמֵץ` (AM). Splits by sense for the finalization: hꜣd (AM `פלש` / AN `הפריז`), zni̯ (`חרג` / `חולפת`), ky-ḏd (BD `נוסח אחר` / AN `במלים אחרות`), dwꜣ.t "abyss" `מעמקים` (AD 7.6, against the netherworld `הַדּוּאַת`). `לשאול` stays barred (guidelines §6.7: reads "to Sheol"): `לִשְׁאָלְךָ`.
- **14.5.7 Translator 3, AN 18.1–23.17, merged 2026-12-18:** Any whole (no colophon: pBoulaq 4 ends at 23.17). AN 18.9–21.10 repeat AD Dx+1.1–7.6: AD's Hebrew copied where the Egyptian agrees, every difference named (`[מקבילה]`); AD 2.0/2.2 and 4.1 aligned to B. The dialogue formula jw wšb zẖꜣ.w X `וְאָז עָנָה הַסּוֹפֵר X לְאָבִיו / לִבְנוֹ` (wšb `עָנָה`, ꜥn `הֵשִׁיב`); ꜣḫ "spirit" `אָח` (corpus); ḥꜥwy `שֵׁבֶט`; jnw "nature" `טֶבַע`; ꜥrq `תְּבוּנָה`; ḫꜣnj `טִפֵּשׁ`; mnḥ `נַעַר`; kꜣjry.t `קָאִירִית` (`קוֹף` is gf's); Ḫꜣrw `חָארוּ`. Collisions left to the reviewer: tjwr / šꜣbd both `מטה`, ꜥḥꜥw / mšꜥ both `קהל`. Gate workarounds to fix in the tool at the finalization: `בעוני` (poverty) trips the Deut 26:14 `באוני` gate; `כרע` trips the Re trap (vocalized `כְּרַע`).

### 14.6 2026-12-19 harmonization (after Round 9; the lead's batch A, `../reports/round-9/harmonization-batch-A.md`)
2026-12-19 harmonization (after Round 9): **changed** – ḫm (tla116920) "the ignorant" `בּוּר` corpus-wide (WE 6,25, NU7 116.3,
PH, KP; `בַּעַר` gone): AM 27.10 `לַבּוּר`, 27.11 `הַבּוּר`, NU8 64K.21 `כְּבוּר` (its `[היתר שער]` removed; the root בער is now
never licensed); ḫsf "ward off" `הָדַף` (MK, SI, BD, UN; `הִרְחִיק` is dr's, `ייסר` stays the "punish" sense): KH 8,1 and 8,3
`אינו הודף את בתו?`, NF 28 `תהדוף`, KP V5 `הדיפת ניב`; jmj.t-pr (tla854489) `שְׁטַר־בַּיִת` (NU1 17.63, the earliest): PH 10,5
`עושה הוא שטר־בית`; ḥnwtj (tla107390, the crocodile "Greedy One") `הַבַּלְעָן` (`רַעַבְתָּן` is skn's, KG 1,9): AM 8.2; qnd /
qnd.t `כַּעַס` (AD, AN ×4; `זעם` stays ꜣd's, NU ×5, AN 15.13): TB 3,8 `בכעס`, MR E28 `רב־הכעס`; nšnj `רוֹגֶז` (§11.12, SS, BD,
UN7): PH 12,8 `אחרי הרוגז`, UN6 255.11 `תשים היא רוגז`, AN 23.2 `עוזב את רוגזו`. **Gate fixes** (`egypt_tools.py`; the plain
words restored): `בעוני` (ע, poverty) is not Deut 26:14's `בְאֹנִי` – AN 18.10 wsmw `בעוני` (`מצוקה` stays gꜣw.t's, NH 13,1);
`כרע` "kneel" (ḫꜣm, ksi̯) is not כ + `רע` in the Re / friend traps – AN 22.10 `כרע` unvocalized; the refusal gate takes the
imperfect prefixes (`תסרב`, `ימאן` …); `lexmap` reads a multi-word segment by its italic lemma and a quote that runs on;
the repeated-line check ignores a lacuna `[…]` (NU5 132.1 / 132-2.1). Tests in §9. **Kept** (by sense or construction,
recorded in the entries): nḥm `הציל` / `נטל`; wṯs `הרים` (lift) / `פיאר` (extol) / `הכריז` (wṯs jb "disclose") / `הלשין`
(wṯs.t); hꜣd `פלש` / AN 17.6 `הפריז`; zni̯ `חרג` / AN 16.14 `חולפת`; ky-ḏd `נוסח אחר` (a variant) / AN 17.5 `במלים אחרות`;
dwꜣ.t "abyss" (tla854583, another lemma) `מעמקים` / the Duat `הַדּוּאַת`; nḏnḏ ḥnꜥ "take counsel with" `התייעץ` (PH 5,8) /
nḏnḏ X "ask" `שאל`; ꜣd / ḏnd `זעם` (a synonym pair, as mꜣj / rw `אריה`). **sḫpr (the lead's ruling, 2026-12-19):** "bring into being" (creation)
`הִוָּה` – MT 52b, 58 (the earliest) and the majority (SI B262, NH 11,10, 12,4, 12,6, 13,4, PH 16,7), the causative of ḫpr
`נִהְיָה`: NU4 79.2 `אשר הִוָּה את הזרע`, NU6 78.16 `אשר הִוָּה הוא` (from `חולל`); `חולל` (BD, MR E24) / `הקים` (AH, KP) stay
for "stir up, cause", `גידל` for "raise (a child)" (TB 3,10, PH 7,7).

## 15. The great discourses and the Late Ramesside Letters (Round 10 run 3, 2026-12-21; fixed by the coordinator before the first line)

The plan row: `../translation-program.md`, Round 10 run 3 (EG3); the survey entries egypt-03, egypt-04, egypt-05, egypt-17
(`../curation-surveys/program-2026-11/region--egypt.md`). Four projects, seven KEYs, 1,854 base lines, all from AED-TEI
(TLA 2018, CC BY-SA 4.0). §3–§14 bind (names, the grammar mapping, the key terms, the gates); this section adds what
these texts need. A brief says "look for", never "translate as": read the transliteration.

### 15.1 The texts (KEYs) and the labels
| KEY | Project | Text | Base (AED folder) | Lines | Labels |
|---|---|---|---|---|---|
| PE | `16-הכפרי-צח-הלשון/` | the Eloquent Peasant, a composite | R = pRamesseum A (`Eloquent-Peasant--pRamesseum-A-R`) 1,1–8,3; B1 = pBerlin 3023 (`…-B1`) 1–326; B2 = pBerlin 3025 (`…-B2`) 91–142 | 51 + 325 + 52 = 428 | `R1.1`–`R8.3` (R's page.line), `B1.1`–`B1.326` (Parkinson's B1 numbers = the TLA's "alt"; no `B1.221`? – the TLA's), `B2.91`–`B2.142` |
| BA | `17-שיחת-האיש-עם-הבא-שלו/` | the Dialogue of a Man and his Ba | pBerlin 3024 + the pAmherst 3 fragments of its lost opening (`Man-and-his-Ba--pBerlin-P-3024`) | 164 | `AmF`, `AmJ-K1`…, `AmL1`–`AmL4` (the fragments), `x+1`, then `1`–`155` |
| IP | `18-דברי-איפואר/` | the Admonitions of Ipuwer | pLeiden I 344 recto (`Ipuwer--pLeiden-I-344-recto`) | 225 | page,line: `1,1`–`17,3` (a label the TLA repeats gets `b`) |
| LR1 | `19-מכתבי-סוף-ימי-רעמסס/` | the Late Ramesside Letters 1–15 | 61 AED records dated Ramesses XI (`LRL--Late-Ramesside-Letters`) | 321 | `<letter>.<line>`: `1.1`, `1.v1` (verso), `29.vA` (an address) |
| LR2 | | letters 16–37 | | 346 | |
| LR3 | | letters 38–61 | | 370 | |

- **The Peasant's composite** (the coordinator's cut, checked line by line): R preserves the opening (the peasant, his
  wife, the list of the oasis's products) and runs to R 8,3 "… on the road of all people", where B1 1 begins ("… all.
  Then Nemtinakht said"). The TLA's B1 rows 1–31 are pAmherst I fragments parallel to R 2,1–8,3 (left to the apparatus:
  `data PE --wit` does not print them; quote them from `../sources/AED-TEI/Eloquent-Peasant--pBerlin-P-3023-B1/`).
  B1 ends at its 326; B2 1–90 parallel B1 ≈ 236–326 (a witness: give its better readings in the הערות), and B2 91–142
  carry the ninth petition's end and the conclusion. R 8,4 ff. (another copy of B1's opening) is a witness.
- **The letters' order and numbers** (`LR_ORDER` in `egypt_tools.py`): Černý's *Late Ramesside Letters* (1939) order, by
  his page (the TLA's bibliography), numbered 1–50 by us; then the letters published later (the Bankes papyri, pBM 10411,
  10419, 10440, 10190, pLouvre 3169, the royal order pTurin 1896) as 51–61. Wente's numbers (LRL 1–50 of Wente 1967) are
  *not* our numbers: the project's concordance gives Černý's and Wente's pages for each. pGeneva D 407's first record
  is empty in AED (no lines; not an entry). Each letter is a `## ` section: `## מכתב N: X אל Y (papyrus)`.

### 15.2 Names (★ = always vocalized; §3, §11.2–§14.2 hold)
| Egyptian | Hebrew | Note |
|---|---|---|
| sḫ.tj (tla141500) | `הַכַּפְרִי` | "the field-man, the countryman": **not** `אִכָּר` (the loanword of Sum. *engar*, reserved: guidelines §6.7) and not `אִישׁ שָׂדֶה` (Gen 25:27) |
| Ḫwn-Jnpw | `חוּן־אִנְפּוּ` | the peasant ("Protected of Anubis"); the god Anubis stays `אנוביס` (corpus, UN) |
| Mr.t | `מֶרֶת` | his wife |
| Sḫ.t-ḥmꜣ.t | `שְׂדֵה־הַמֶּלַח` | the Wadi Natrun oasis: translated, as sḫ.t-jꜣr.w `שְׂדֵה־הָאַגְמוֹנִים` |
| Nn-nswt | `חָנֵס` | Herakleopolis = Isa 30:4 `חָנֵס` [cognate] (the usual identification; say so) |
| Nmtj-nḫt; Jsry | `נֶמְתִי־נַחְט`; `אִסְרִי` | the robber; his father |
| Mrw; Rnsj | `מֶרוּ`; `רֶנְסִי` | the chief steward Rensi, son of Meru |
| (j)m.j-rʾ-pr-wr (tla550317) | `רַב־הַבַּיִת` | "overseer of the great house": [equivalent] Gen 43:16 `אֲשֶׁר עַל בֵּיתוֹ`, Isa 22:15 (the apparatus) |
| Nb-kꜣ.w-Rꜥ | `נֶבּ־כָּאוּ־רַא` | the king (Herakleopolitan) |
| bꜣ | `הַבָּא` ★ | the ba (the trap `בא` exists); never `נֶפֶשׁ` / `נְשָׁמָה` (the note explains the ba) |
| Jpw-wr | `אִיפּוּ־וֶר` | the sage of IP (his name survives at 17,x? – check) |
| Ḏḥwtj-ms (Ṯꜣry) | `גְּ׳חוּתִימֶס` (`טְיָארוֹי`) | the necropolis scribe; Thoth stays `תְּחוּת` (§3) as a god |
| Bw-th-Jmn | `בּוּתֶהָאָמוֹן` | his son |
| Pꜣ-ꜥnḫ (the general) | `פִּיעַנְח` | the viceroy of Kush and general; Pꜣ-nḥsj `פָּנֶחְסִי` (Panehsy; Hebrew `פִּינְחָס` is the same name: [cognate] in the note) |
| Nḏm.t; Ḥnw.t-tꜣ.wj | `נוֹגֶ׳מֶת`; `חֶנוּת־תָּאוִי` | |
| pꜣ ḫr | `הַקֶּבֶר` | "the Tomb", the institution of the royal necropolis and its crew; a note at first occurrence |
The letters' translators fix every other name at its first occurrence (one Hebrew, vocalized once per file) and list it.

### 15.3 Key terms (one Hebrew per lemma; check `lexmap <tla id>` and `grep --all` before fixing any word)
- **Maat and its opposites** (the Peasant's whole subject): mꜣꜥ.t `אֱמֶת` (§4.1; `צֶדֶק` never, gated); jsf.t `עָוֶל`;
  grg "lie" `כָּזָב` (corrected at the first merge: the corpus's §11.3; `שֶׁקֶר` stays ꜥḏꜣ's); mḫꜣ.t "balance" `מֹאזְנַיִם` (gated: §5.2), jws "hand-balance" `פֶּלֶס` (gated), tḫ "plumb-bob" –
  the first translator fixes it (`מִשְׁקֹלֶת` is Isa 28:17, 2 Kgs 21:13: tag it); ḥmw "steering-oar" `מָשׁוֹט־הַהֶגֶה`? [2026-12-22 harmonization, renderings §15.6.8: fixed, the whole corpus]
  (the translator fixes it); ꜥwꜣ "rob" `שָׁדַד` (SI B97); nmḥ `דַּל` (§4.3: `יָתוֹם` never – the Peasant's "father to the
  nmḥ, husband to the widow" (B1 62–63?) is Ps 68:6 `אֲבִי יְתוֹמִים` in the apparatus, not in the line); ḫꜣr.t `אַלְמָנָה`
  (gated); fqꜣ "reward" `שָׂכָר` (§5.1: `שֹׁחַד` never); spr "petition" (verb and noun, tla132830) – one Hebrew, fixed by
  the first translator (`עָתַר`? `פָּנָה בִּבְקָשָׁה`?: grep first); the petition number N.nw zp `בַּפַּעַם הַ־N`.
- **Speech** (the Peasant is about eloquence): md.t `דָּבָר`, ḏd `אָמַר`, mdwi̯ `דִּבֵּר` (§4); nfr md.t "fine of speech";
  sḏm `שָׁמַע` in every form (§14.5.1).
- **The Ba and death:** mt / mwt `מָוֶת` / `מֵת`; jmn.t "the West" `הַמַּעֲרָב`; ẖr-nṯr `חֶלְקַת־הָאֵל` (formula, §12.4.4);
  krs "burial" and jz "tomb" by the corpus's precedents (`lexmap`); jb `לֵב` / ḥꜣ.tj `לֵבָב` (§4: two hearts); ꜥnḫ `חַיִּים`.
- **Ipuwer's chaos:** the corpus's Neferti words bind where the lemma is the same (`lexmap` against NF and MR); the
  refrains (jw ms "indeed", m=tn "behold", sḫꜣ "remember", ḥwj "would that") get one Hebrew each, fixed by the
  translator at the first copy and copied byte for byte. snf "blood" `דָּם` and jtrw `יְאֹר` (the loanword, gated) are
  the natural words: Ex 7:20 is an [equivalent] in the apparatus, and the note says the "Exodus" reading of Ipuwer is
  rejected scholarship (the survey's rule: record it only as a rejected reading).
- **The letters:** the greeting and the prayer formulas (below) fixed once; ꜥnḫ-wḏꜣ-snb `חַיִּים, שָׁלוֹם, בְּרִיאוּת` (§4.1); ḥzw.t
  `חֶסֶד` (corpus); ptr "see" `רְאֵה` (the letters' imperative: one Hebrew); pꜣ ḫr `הַקֶּבֶר`; rmṯ-ꜥꜣ / the crew's titles by
  the corpus where it has them; jt "barley", bd.t "emmer" (corpus); ḥr-mḏꜣ.y "Medjay-policeman" `מְגַ׳אִי`; the units
  (ḫꜣr "sack", dbn) transliterated with a note at first occurrence.

### 15.4 Formulas (drafts: the first translator of each text fixes them after reading five copies, then they are copied byte for byte)
- PE: ḏd.jn sḫ.tj pn `אָז אָמַר הַכַּפְרִי הַזֶּה` (ḏd.jn = `אָז אָמַר`, §3a); the petition heading jwi̯.jn r=f sḫ.tj pn r spr
  n=f N.nw zp `וְאָז בָּא הַכַּפְרִי הַזֶּה לַעֲתֹר אֵלָיו בַּפַּעַם הַ־N` (the verb as the translator fixes it).
- BA: the poems' refrains (mk bꜣḥ / bꜣš rn=j "behold, my name reeks", ḏd=j n mj mjn "to whom shall I speak today", mt m
  ḥr=j mjn "death is before me today", ntj jm "he who is yonder") – read every copy before fixing them.
- LR: the opening zẖꜣ.w X n pꜣ ḫr n zẖꜣ.w Y `הסופר X של הקבר אל הסופר Y`? and the greeting m ꜥnḫ-wḏꜣ-snb m ḥzw.t Jmn-Rꜥ
  nsw nṯr.w `בְּחַיִּים, שָׁלוֹם, בְּרִיאוּת, בְּחַסְדֵּי אָמוֹן־רַא מֶלֶךְ הָאֵלִים`?; the daily prayer tw=j ḏd n X … r ḏi̯.t n=k ꜥnḫ wḏꜣ snb
  ꜥḥꜥw qꜣ jꜣw.t ꜥꜣ.t nfr.t "to give you life … a long lifetime and a great, good old age"; the closing / the verso address.
  The first letters' translator fixes them; `verify` will enforce the fixed strings once merged.

### 15.5 Reserved and gated (added; `DISC`, `LETTERS`, `WISE` in `egypt_tools.py`)
- The Instructions' gates (§14.4) apply to the three discourses and the letters (`WISE`): `זר`, the fools, `חכם` only for
  sꜣꜣ / šsꜣ, `הבל`, `חדש` only for mꜣw, the root נבא (Ipuwer is often called a "prophecy": it is not one), `משיח` and the
  root ישע (Ipuwer's ideal ruler), the root חזה only for a seeing verb; the friend trap `רֵעַ` (ḫnms).
- New: `אֵיכָה` never (DISC, LETTERS); `תַּחַת הַשֶּׁמֶשׁ` never (Qoh 1:3); `מַכָּה` / `מַכּוֹת` / `נֶגֶף` never and the plague names
  (`צפרדע`, `ערוב`, `שחין`) never in a discourse line (the Exodus reading of Ipuwer stays in the apparatus).
- The TALES gates (the Decalogue, Gen 39, Ps 15 / 24, Deut 26) apply too: the Peasant's justice words never borrow
  `צֶדֶק`, `מִשְׁפָּט`, `שֹׁחַד`, `נָקִי` (gated everywhere).

### 15.6 Proposals merged (filled by the coordinator after each translator)
- **15.6.1 Translator 1, PE R1.1–B1.140, merged 2026-12-20** (`16-הכפרי-צח-הלשון/project.md`, Proposals, with lemma ids). Bind the later texts: ḏd.jn sḫ.tj pn `אז אמר הכפרי הזה`; the petition heading `אז בא הכפרי הזה לעתור אליו בפעם ה־N, אומר הוא:` (sḏm.jn = `אָז`, ꜥḥꜥ.n = `וְאָז`); the vocative `רב־הבית, אדוני`, `גדול הגדולים`; Mr.w zꜣ Rnsj `בן מרו, רנסי`; spr (tla132830) `עָתַר` ("arrive" `הִגִּיעַ`), spr.w `הָעוֹתֵר`, spr.t `עֲתִירָה`; tḫ (tla173100) `מִשְׁקֹלֶת`, ḫꜣy (tla113420) `אֲנָךְ`, wdnw `מִשְׁקָל`, jws.w `פֶּלֶס`, sꜣw `קוֹרָה`; gsꜣ `נָטָה`, nnm `סָטָה`, nwdw `תְּנוּדָה`, mtj `יָשָׁר`, ꜥqꜣ `דִּיֵּק`; ḥmw (tla105300) `מָשׁוֹט־הַהֶגֶה` (PH 12,5), ḥmy `הַגַּאי`, sbn `נִסְחַף`; ꜥwꜣ `שָׁדַד`, ḫnp `חָטַף`, ḥꜥḏꜣ `בָּזַז`; grg `כָּזָב` (§11.3); jy.t `פֻּרְעָנוּת` (a split with PH's `(הרעה) הבאה`, for the finalization) [2026-12-22 harmonization, renderings §15.6.8: one Hebrew now]; jw `פֶּגַע`; mtn `דֶּרֶךְ`, wꜣ.t `אֹרַח`; ḥn.w `כְּבוּדָה`; šmꜥ `דָּגָן`; ḥqꜣ.t `חֶקָת`; hnw `הִין` [cognate: loanword, Ex 29:40; gated since this merge]. **Tool fixes (the coordinator):** `tr` reads PE (the translator's fix) and the letters; the six `שש` licensed by `6`; the blind word licensed by šp.w, the seeing gate by mꜣ.w / tla66270; `מכה` "strikes" freed (the plague gate keeps `מכות`, `נגף`). Open: ṯꜣi̯ / nḥm both `נטל` (older).
- **15.6.2 Translator 1, PE B1.141–B2.142, merged 2026-12-20** (PE whole; ≈ 70 new words with lemma ids in `16-…/project.md`): nwy `גאות`, sfn `רחם`, snnw `עמית`, nfry.t `חבל־ההגה`, dbn `דבן`, gstj `קסת` [cognate: loanword], ṯs.t `תלונה`, wṯs.w `תובע`, wsf `רשלנות`, ꜥwnw `נוכל`, fn `רפה`; sjn `נמחק` (`מחה` gated), ḫti̯ `מסתלק`; the god Anubis `אנוביס` (§15.2 corrected). Splits by sense recorded at the lines (šdi̯, twt, sp, ḏꜣi̯). For the finalization: skw / smꜣy.t both `פלוגה`. Tool: the blind gate licensed by bare šp / tla153620.
- **15.6.3 Translator 2, BA (whole, 164 lines), merged 2026-12-20** (`17-…/project.md`, Proposals with lemma ids): the refrains `הנה, מבאיש שמי בגללך יותר מריח X` (bꜥḥ `הִבְאִישׁ`: Ex 5:21 in the apparatus), `למי אוֹמַר היום?`, `המוות לפניי היום, כמו X`, `אכן, יהיה אשר־שם X`; the ba `הַבָּא` (`בָּא אחר`); n.tj-jm `אשר־שם`, ḥrj-tꜣ `אשר־על־הארץ`; ms `אכן` (ḥm `אך`); ꜥq-jb `מקורב־לב`; mꜣꜥ.tj `אמיתי`; sḏdm `הקניא`; mr.yt `יושבי־הגדה`; nḥꜣ.t-jb `מרירות־לב`; nḫ.wt `קובלנה`; names `חוֹנְסוּ`, `אִסְדֶּס`, `נֶחֶפּוּ`. For the finalization: mꜣjr `מסכנות` (BA, KP) / NU9 `הדך` [2026-12-22 harmonization, renderings §15.6.8: the state `מסכנות`, the person `מדוכא`].
- **15.6.4 Translator 3, IP (whole, 225 lines), merged 2026-12-21** (`18-…/project.md`): the refrains jw ms `אכן,` (nn ms `אכן, אין`), m=tn `הנה,`, ḥꜣ r=f `הלוואי אפוא`, ḥḏi̯ ḫft.jw n.w ẖnw pf šps `החריבו את אויבי הבירה הנהדרת ההיא`, sḫꜣ `זכרו את`, jw jr=f ḥmw nfr `אך טוב אפוא, (כאשר)`; Neferti's chaos words followed (ḥḏi̯ `חרב`, ḥḏ `חורבן`, shꜣ `מבוכה`, ẖnnw `מהומה`, ḥꜣꜥ.yt `התקוממות`); jꜣd.t `פֶּגַע`; sštꜣ `רז`, štꜣw `סוד`; sḥꜣi̯ `נחשף`, kfꜣ `הופשט`; hbnj `הובנים` [cognate: loanword, Ezek 27:15]; wtj `חונט`, qrs `ארון`; the killing verbs šꜥ.t `קטל`, ẖdb `המית`, smꜣm `הרג`, sft `שחט`, rḫs `ביתר`, ḥntꜣ `טבח`; dp.t `אנייה`. Splits by sense for the finalization: ḥwi̯ (`הכה` / `מציף` / `מוטחים` / `כבושות`), wꜣi̯ r, sḫr, šdi̯, mr.t, sḏr. **Tool:** the `n ḫpr.t` formula no longer fires on the suffix `=n`; the `חרבה` gate licensed by ḥḏi̯ "be ruined" too. The translator's report that `מעולם` is blocked was checked: the exemption works (unvocalized), IP 7,1's `מימיו` stays.
- **15.6.5 Translator 4, LR1 (letters 1–15, 321 lines), merged 2026-12-22** (`19-…/project.md`, Decisions 1–12 and Proposals with ≈ 60 lemma ids; binding for LR2, LR3, byte for byte): the opening / verso address `הסופר X של הקבר הגדול והנכבד של אלפי אלפי השנים של פרעה – חיים, שלום, בריאות – אל הסופר Y של הקבר` (to a superior the addressee first, literal; `jw=st n X` `הוא (מכתב) אל X`); the greeting `בחיים, שלום, בריאות, בחסד אמון־רַא, מלך הָאֵלִים.`; the prayer `אומר אני אל X לתת לך חיים, שלום, בריאות, משך ימים ארוך, זקנה גדולה וטובה; לתת לך חסד לפני הָאֵלִים ובני האדם בכל יום ויום`; `ועוד זאת:`; `כשורה אני, בריא אני`; `אל תניח ללבבך (ללכת) אחריי`; `אכן, חי אני היום; מחר – בזרועות האל` (AM 22.7); `כאשר מכתבי יגיע אליך`; `תאמר אל אמון: הבא אותי כשאני חי`; `ויביא אותך אמון כשאתה שלם, ואמלא את חיקי בך`; `שולח אני כדי להודיע לך`; `שלח לי (ידיעה על) מצבך`; the closing `טובה בריאותך.`; `דבר נוסף אל X:`. šꜥ.t `מכתב`, ꜥ "condition" `מצב`, m-šs `כשורה`, jmj-rʾ mšꜥ `שר־הצבא`, qnj `חיק`, nni̯ `נלאה`, btꜣ `פשע`, njwj `חנית`, mrkbt `מרכבה` [cognate], jdnw `סגן`, rwḏw `סוכן`, ms-ḫr `ילדי־הקבר`; always vocalized `פָּרַא`, `יָעַר`. Splits for the finalization: pḥ `הגיע` / `השיג` (and spr `הגיע`), qd.t `קדת` [2026-12-22 harmonization, renderings §15.6.8: `קדט`] / AM 17.18, ꜣtj `חסר` / AN 18.17, nḥi̯ / wḫꜣ both `בקש`. **Tool:** `בריאה` "healthy" (snb) and `האוני` "the Heliopolitan" (Jwnw) exempted from the ברא and Deut 26:14 gates.
- **15.6.6 Translator 4, LR2 (letters 16–37, 346 lines), merged 2026-12-22** (`19-…/project.md`, "LR2 16–37"): Piankh's opening `שר־הצבא של פרעה – חיים, שלום, בריאות – אל הסופר טיארוי (של הקבר)`, his closing `דע נא את זאת.`; the order about the two Medjay (21, 34, 35) identical where the Egyptian is (21.2 = 34.2, 21.3 = 34.3; 35 the feminine of 34); ẖdb `המית` (IP); ẖꜣr `שק`, jp.t `אֵיפָה` [cognate: loanword]; ḫt `סגירה`, mhn `ארגז` (`תיבה` stays ḏbꜣ.t's); šꜥ.t "knife" a homograph of "letter"; Jwnw (Armant) `אִיוּנוּ`; ms-ḫr `ילד־הקבר`. **Tool:** `שלחתם`, `שנביא`, `הלכתם` exempted (inflected verbs of שלח, בוא, הלך, not חתם, נבא, כתם).
- **15.6.7 The independent reviews (Round 10 run 3, 2026-12-22):** reviewer 1 (PE 11 lines, BA 4, IP 61 – mostly brackets; jṯi̯ `לקח` not `חטף`; `להשיב תשובה` not `לעשות תשובה`), reviewer 2 (LR1 92, LR2 74, LR3 92 – brackets, tense (the Third Future after `כאשר מכתבי יגיע אליך`; j:jri̯ X sḏm `עד אשר`; *j.n=k sw m-šs pꜣ j:jri̯=k* `– אמרת. כשורה הוא, זה אשר עשית`), names unified: Ṯꜣry `טְיָארוֹי`, `אמון־המאוחד־בנצח`, Nʾ.t `נֹא` always vocalized); sections in each `project.md`. **Tool:** the נסג gate takes the inflected forms (`ונסוגים` passed in LR2 29.v13). For the finalization: mꜣꜣ `ראה` (BA, IP) / `חזה` (PE, corpus); ḥḏi̯ `חרב` (IP, NF) / PE `הזיק` / `הרס`; the notation of a lost stem with a surviving suffix (`[…]ו`, IP) and of a restored one-letter prefix word (`[ו]`, LR).
- **15.6.8 2026-12-22 harmonization (after Round 10): one Hebrew per lemma, 110 `>` lines** (`../reports/round-10/harmonization-batch-A.md`: the lines, the counts, the reasons). Binding for the later texts:
  - mꜣꜣ "see" (tla66270) = `חָזָה` in every text (passive `נחזה`; `חזה ב־` or `חזה את`); `ראה` is ptr's and the particle m=k's, `הביט` nw's and dgi̯'s.
  - ḥmw "steering oar" (tla105300) = `מָשׁוֹט־הַהֶגֶה` (indefinite `משוט־הגה`), jri̯ ḥmw "steer" = `הטה את משוט־ההגה`, the rudder names of BD 141 / 148 `משוט־הגה־טוב`; wsr (and mjḥ.w) "oar" = `משוט`, wsr.w / ḥp.t `משוטי־החתירה` / `משוט־חתירה`.
  - ḥḏi̯ (tla112660): "harm" `הזיק`, "lay waste, destroy" `חרב` / `החריב` (NF, IP, PE); the noun ḥḏ / ḥt "harm" (tla112400) `נזק` (AN, LR; AM `היזק`, the same root), "ruin" `חורבן` (KP, IP).
  - jy.t "the coming (evil)" (tla21340) = `פורענות` (AH 2,6 keeps `הבאה`, the pun jwi̯ … jy.t); mꜣjr the person `מדוכא`, the state `מסכנות` (NU6 78.36 `העלוב`, the enemy's epithet, kept); smꜣy.t "band" `חבורה` (robbers `כנופיה`; `פלוגה` is skw's); wšd "address" `פנה אל`, "greet" `ברך`; šdi̯ "rescue" `חילץ`; sḫr "fell" `הפיל`; mr.t "serfs" (tla72040) `נתינים` (`צמית` is ḏ.t's; weavers `אורגים`); qd.t `קֶדֶט`, pl. `קדטים`.
  - **Notation:** a lost stem with a surviving suffix stays `[…]ו`, `[…]ם`; a wholly restored one-letter prefix word stays `[ו]`, `[ל]`, `[ב]` (both the older corpora's majority practice); a word that is *written* but not understood is `…?`, never `[…]?` (brackets are for what is lost).

## 16. pBremner-Rhind whole, the Victory Stela of Piye, the Heqanakht letters, letters to the dead (Round 11 run 3, 2026-12-23; fixed by the coordinator before the first line)

The plan row: `../translation-program.md`, Round 11 run 3 (EG4); the survey entries egypt-16, egypt-20, egypt-18
(`../curation-surveys/program-2026-11/region--egypt.md`). Four projects, ten KEYs, 1,315 base lines (≈ 19,700 words), all
from AED-TEI (TLA 2018, CC BY-SA 4.0). §3–§15 bind, **§15.6.8 (the 2026-12-22 harmonization) above all**; this section adds
what these texts need. The tables below are drafts to be checked at the first occurrence (a translator may revise a row
with a reason, in its Proposals); a brief says "look for", never "translate as".

### 16.1 The texts (KEYs) and the labels
| KEY | Project | Text | Lines | Labels |
|---|---|---|---|---|
| BR1 | `20-פפירוס-ברמנר-רינד/` | the Songs of Isis and Nephthys, cols. 1–17 | 455 | `1,1`–`17,12` (`x+1,5`: the TLA's own) |
| BR2 | | the colophon of the priest Nesmin (year 12 of Alexander IV, 305 BCE), with the curse on whoever moves the book | 41 | `1`–`39` (`6-7` …) |
| BR3 | | the ritual of Bringing out Sokar, cols. 18–21 | 101 | `18,1`–`21,6` (after `19,25`: `19,32a`, `19,32b`, `19,26` …: the TLA places line 19,32 there; no `20,1`, `20,2` in the TLA – say so) |
| BR4 | | the Book of Overthrowing Apophis: the ritual, the first books | 115 | `22,1`–`26,20` |
| BR5 | | the Book of Knowing the Creations of Re, told twice | 72 | `26,21`–`29,15` (the 2nd telling begins at `28,20`) |
| BR6 | | the secret book of Overthrowing Apophis; the last two books | 77 | `29,16`–`32,12` |
| BR7 | | the Names of Apophis; the figures to burn; the closing hymn | 60 | `32,13`–`33,18` |
| PI | `21-אסטלת-הניצחון-של-פיי/` | the Victory Stela of Piye (Cairo JE 48862): the captions of the picture (`A1.1`–`A13.2`), then the text | 178 | `1`–`159` |
| HK | `22-מכתבי-חקא-נחט/` | the Heqanakht letters I–IV (1–4) and, as an appendix, the letter of the scribe Nakht (5: pCairo CG 58045, not of the archive) | 135 | `<letter>.<line>`, `1.v3` (verso) |
| LD | `23-מכתבים-אל-המתים/` | letters to the dead: a widower to his wife (1: pLeiden I 371), the scribe Butehamun to his wife's coffin (2: oLouvre 698) | 81 | `1.5`, `2.v3` |

- **A papyrus line is the unit** (guidelines §6.1), also in BR4–BR6, where a line holds 30–40 words: one Hebrew line, its
  sentences parted by punctuation.
- **The dossier's lines** (`../מיתוסים-אוגריתיים/3-תיק-היום-החמישי/annotated-AP.rtl.md`: BR4 26,8–26,20; BR7 32,43–32,45,
  32,50): start from the dossier's Hebrew and apparatus and **revise them by §16.3**; mark each entry whose `>` line changed
  `[סטייה מן התיק: <reason>]`. The coordinator then copies the revised lines into the dossier and the marks go; `verify BR4` /
  `verify BR7` check that the two copies are identical.

### 16.2 Names (★ = always vocalized; §3, §11.2–§15.2 hold)
- **Bremner-Rhind:** Tefnut `תֶּפְנוּת`, Shu `שׁוּ` ★, Khepri `חֶפְּרִי`, Nb-r-ḏr `אֲדוֹן הַכֹּל`; **J (tla21980) = Thoth: `תְּחוּת`** (25,22 calls him lord of
  Hermopolis; the dossier's `אִי` goes); Ihy `אִיחִי`; Tenen `טֶנֶן`; Sokar `סוֹכַּר` ★; Tebeh, a name of Seth, `תֶּבֶּהּ`; Nbḏ (Seth, "the Evil One")
  `נֶבֶּג׳`; Baba `בָּבִּי`; the two kites ḏr.tj `שתי הדַּיּוֹת` (UN5); the two women ḥnk.tj `שתי בעלות־הצמה` (HC, WE); Onnophris `וֶנֶּפֶר`; Wps.t
  `וֶפְּסֶת`, Nsr.t `נֶסֶרֶת`, Wꜣḏ.t `וָאגֶ׳ת`, Sothis `סוֹפְּדֶת` (the dossier's `סוֹתִיס` goes), Mḥn.t `מֶחֶנְתּוֹ`; Nesmin `נֵסְמִין`; Alexander `אֲלֶכְּסַנְדְּרוֹס`. Apophis's epithets:
  ḏw-qd `רַע־הָאֹפִי`, nḥꜣ-ḥr `אֲיֹם־הַפָּנִים` (BD 25), hmhm.tj `הַשּׁוֹאֵג`; ms.w-bdš.t `בני־הָעֲיֵפָה` (NU1).
- **Piye:** `פִּיֵי`; Tefnakht `טֶפְנַחְט`; Nimlot (Nmrṯ) `נִימְלוֹת` – **not** Nimrod (Gen 10:8): a note; Osorkon `אוֹסוֹרְכּוֹן`; Iuput `אִיוּפּוּט`;
  Sheshonq `שֵׁשׁוֹנְק` (the name of the Bible's `שִׁישַׁק`, 1 Kgs 14:25, borne by another man: a note); Peftjauawybast `פֶּפְטְיָאוּעָאוּיבַּסְט`;
  Padiese `פֶּטֶ־אִיסִיס`; Purem `פּוּרֶם`; Mꜥ (the Libyan Ma) `הַמָּא`; the rest by §2.2. Places: Hermopolis `חֶמְנוּ`, its city Wnw `וֶנוּ`; Herakleopolis `חָנֵס`
  [cognate Isa 30:4]; Memphis `מֹף` ★; On `אוֹן` ★ [cognate]; Pr-Bꜣst.t (Bubastis) `פִּי־בֶסֶת` [cognate Ezek 30:17]; Thebes Wꜣs.t `וָאסֶת`; Karnak Jp.t-s.wt
  `אִיפֶּת־סוּת`; Itj-tawi `אִתְ־תָּאוִי` (SI B247); Busiris `גֶ׳דוּ`; Tꜣ-mḥw / Tꜣ-šmꜥw `אֶרֶץ־הַצָּפוֹן` / `אֶרֶץ־הַדָּרוֹם`.
- **The letters:** Heqanakht `חֶקָא־נַחְט`; Merisu `מֶרִיסוּ`; Heti's son Nakht `נַחְט בן חֶתִי`; Sihathor `סִיחַתְחוֹר`; Sinebniut `סִינֶבְּנִיוּת`; Anpu `אִנְפּוּ`; Snefru
  `סְנֶפְרוּ`; Ipi `אִיפִּי`; Hetepet `חֶתֶפֶּת`; Nofret `נֶפֶרֶת`; Iutenhab `אִיוּתֶנְחָאבּ`; Herunefer `חֶרוּנֶפֶר`; Herishef `חֶרִישֶׁף` (PE, LR); Montu `מוֹנְתוּ`; Khentkhety `חֶנְתְחֶתִי`;
  Nebesyt `נֶבֶּסִית`; Perhaa `פֶּר־הָאָא`; Ankhiry `עַנְחִירִי`; Akhtay `אִיחְתַּאי` (LR1 3.v2); Butehamun `בּוּתֶהָאָמוֹן` (§15.2).

### 16.3 The litany of the Apophis book (one Hebrew per lemma, BR4–BR7; the book's force is the piling up of verbs)
| Egyptian (TLA) | Hebrew | Note |
|---|---|---|
| ḫr (119610) / sḫr (142780) | `נָפַל` / `הִפִּיל` | one root in both languages; **sḫr is `הפיל`** (§15.6.8): the dossier's `הכריע` / `הכרעת` go: *Book of* sḫr ꜥꜣpp = `סֵפֶר הַפָּלַת אַפּוֹפִּיס` |
| ḥmi̯ / sḥmi̯; ḥꜣ=k | `סָר` (imp. `סוּר!`) / `הֵסִיר`; `אָחוֹרָה!` | NU1, NU2 |
| ḫti̯ / sḫtḫt | `הִסְתַּלֵּק` / `סִלֵּק` | the roots סוג / נסג never |
| ḫsf; dr | `הָדַף`; `הִרְחִיק` | corpus |
| tm / dm (854578) | `כָּלָה` | the dossier |
| sḥtm; ḥtm; ski̯ | `הִשְׁמִיד`; `הִכְחִיד`; `אָבַד` / `אִבֵּד` | |
| bḥn; šꜥd (noun šꜥyd); ḥsq; snj; jw (21960) | `גָּדַע`; `חָתַךְ` (`חִתּוּךְ`); `כָּרַת`; `הִתִּיז`; `נִתֵּק` | the dossier's `ביתור`, `כורתים` (snj), `חותכים` (jw) go |
| mds; wsḥ; sjꜣt | `עָרַץ`; `גָּזַם`; `קִצֵּץ` | |
| njk; sswn; wšꜥ; qq; wnm | `עָנַשׁ`; `רִסֵּק`; `לָעַס`; `כִּרְסֵם`; `אָכַל` | |
| snwḫt; wbd; ntb; ꜣm; rkḥ; ss | `שָׂרַף`; `חָרַךְ`; `צָרַב`; `לָהַט`; `הִצִּית`; `כִּלָּה בָּאֵשׁ` | the root בער never |
| ḫ.t; sḏ.t; nsr.t; hh; nbj.t; wꜣwꜣ; tkꜣ.w | `אֵשׁ`; `שַׁלְהֶבֶת`; `לֶהָבָה`; `לַהַט`; `דְּלֵקָה`; `גַּחֶלֶת`; `אֲבוּקָה` | hh is `להט` in the corpus: the dossier's `להט` for nsr.t goes |
| ꜣḫ.t (the Eye that glows); wnm.yt | `הַזּוֹהֶרֶת`; `הָאוֹכֶלֶת` | names of the Eye of Horus / of Re |
| ꜣ.t (the moment of attack); ꜣd, dndn; nšnj; ḫꜥr | `הִסְתַּעֲרוּת`; `זַעַם`; `רֹגֶז`; `קָצַף` | the dossier's `ברגעה` goes; ḫꜥr as BA 110; Piye's "raged like a panther" too |
| qꜣjs; snḥ; ntt; sjp n; wḏ n | `כָּפַת`; `אָסַר`; `כָּבַל`; `מָסַר לְ־`; `צִוָּה` | |
| snb / sbn (131760) | `זָחַל` | UN5 `נְפוֹל! זְחַל!`; the dossier's `החלק` goes |
| sjn; pgꜣs ḥr; šp (153620) / šp (153630) | `מָחַץ` (with the foot); `יָרַק עַל`; `סוּמָא` / `אָבַד` | `מחה` never |
| bnbn / tꜣtꜣ | `הִזְדַּקֵּר` / `הִזְדַּוֵּג` | plainly |
| nm.t; ḫb.t; ds; mꜥbꜣ; mtꜣ | `בֵּית־הַמִּטְבָּחַיִם` (NU1); `גַּרְדֹּם`; `סַכִּין`; `רֹמַח`; `שִׁפּוּד` / `שִׁפֵּד` | the dossier's `ספסל־הטבח` goes |
| ḫft-n-Rꜥ; sbj; ḫr.y; ẖꜣk.w-jb | `אוֹיֵב־רַא`; `מוֹרֵד`; `הַנּוֹפֵל`; `נְלוֹזֵי־הַלֵּב` (NF) | |
| bꜣ / ẖꜣ.t / ꜣḫ / šw.t / ḥkꜣ.w / ꜣḫ.w / rn | `בָּא` ★ / `גּוּפָה` / `אָח` / `צֵל` / `קְסָמִים` / `גְּבוּרוֹת` / `שֵׁם` | the dossier's `פגר` goes |

Fixed strings: `ḫr ḥr ḥr=k` `נפול על פניך`; `mꜣꜥ-ḫrw X r Y sp 4` `אמיתי קול X נגד Y – ארבע פעמים!` (`Pr-ꜥꜣ ꜥnḫ-wḏꜣ-snb` `פרעה, חיים, שלום, בריאות,`); `ḏd-mdw(.pl)` `דברים לאמר:`;
`sp 2` / `sp 4` `– פעמיים` / `– ארבע פעמים` (they are text, so no `( )`; every BR key); `nn ḫpr=k nn ḫpr X=k` (31,4–31,9, 27 times) `לא תהיה, לא יהיה X שלך` / the suffix;
`m mwt m ꜥnḫ` `במתים ובחיים`; `rmṯ nb pꜥ.t nb rḫ.yt nb ḥnmm.t nb ḥmw.t-rʾ` `כל אדם, כל האצולה, כל העם, כל החֶנְמֶמֶת, וכן הלאה`; `m s.t=sn nb m bw nb n.tj-jw=sn jm` `בכל מקומותיהם, בכל מקום אשר הם שם`;
`ḥr šww n mꜣw` `על גיליון חדש`; `m ry wꜣḏ` `בדיו ירוק`; `m rd=k jꜣb.j` `ברגלך השמאלית`; `m-ẖr.t-hrw n.t rꜥ-nb` `במשך כל יום ויום`; `ḥtp=f m ꜥnḫ.t` `כשהוא נח בארץ־החיים` (the west); the
feasts `ראש־החודש`, `חג־השישי`, `חג־החמישה־עשר`, psḏn.tjw `יום־המולד` (NU5).

### 16.4 The creation, told twice (BR5 26,21–27,6 and 28,20–29,7): one Hebrew wherever the Egyptian is the same
**Superseded 2026-12-23 by the clause table in `20-…/project.md` ("BR5: the creation, telling 1 / telling 2"): the strings below are the drafts it started from (telling 1 = 26,21–27,6; telling 2 = 28,20–29,6).**
ḫpr / ḫpr.w / Ḫpr.j is the passage's one pun: `נִהְיָה` / `הֲוָיוֹת` / `חֶפְּרִי` (ḫpr.w is `צורה` in the Book of the Dead: a split by sense). Draft strings, for the first
telling's translator to confirm: `jnk pw ḫpr m Ḫpr.j` `אני הוא, שנהיה כחֶפְּרִי`; `ḫpr.n=j ḫpr ḫpr(.w)` `כשנהייתי – נהיו ההוויות`; `ꜥšꜣ ḫpr.w m pri̯ m rʾ=j` `רבות ההוויות היוצאות מפי`;
`nn ḫpr p.t nn ḫpr tꜣ nn qmꜣ sꜣtꜣ ḏdf.t m bw pwy` `לא נהיו השמים, לא נהייתה הארץ, לא נוצרו הקרקע והזוחלים במקום הזה`; `ṯꜣs.n=j jm=sn m Nw.w m nnw` `קשרתי מהם בנוּן, מתוך רפיון`; `nn gmi̯.n=j bw
ꜥḥꜥ.n=j jm` `לא מצאתי מקום לעמוד בו`; `snti̯.n=j m jb=j / m ḥr=j` `ייסדתי בלבי` / `בפניי`; `wꜥ.kw` `לבדי`; `nn jšš.n=j m Šw nn tf.n=j m Tfn.t` `לא עטשתי את שׁוּ, לא ירקתי את תֶּפְנוּת` (PT600); `nn ḫpr ky jri̯.n=f
ḥnꜥ=j` `לא נהיה אחר שעשה עמי`; the hand and the mouth plainly, as the text has them; `ḫpr.n=j m nṯr wꜥ nṯr 3 pw r=j` `נהייתי מאל אחד – שלושה אלים הם לי`; `ḥꜥꜥ jr=f Šw Tfn.t m Nw.w wnn=sn jm=f`
`עלזו שׁוּ ותֶּפְנוּת בנוּן אשר היו בו` (ḥꜥj is `עלז`: §16.7.3); `rmi̯.n=j ḥr=sn, ḫpr rmṯ pw m rm.wt pri̯ m jr.t=j` `בכיתי עליהם: כך נהיו בני האדם – מן הדמעות אשר יצאו מעיני` (the pun rmṯ / rm.t: a note, as MK E130). **Look for:** Gen 1:2, 2:5
("not yet"), 2:7, 1:20–21; Ps 33:6 (creation by the mouth), Prov 8:22–31, Isa 44:24 `לְבַדִּי`: motifs, tagged, never in a line. The "one god … three gods" is no
Trinity: say so in one sentence.

### 16.5 Fixed strings of the other texts (drafts)
- **The Songs:** `j jḥy-nfr mj r pr=k` `הוֹ אִיחִי היפה, בוא אל ביתך!`; `ḥwn-nfr` `העלם היפה`; `jwi̯=k m ḥtp nb=n, mꜣꜣ=n tw` `תבוא בנחת, אדוננו, ונחזה אותך!`; `mj m ḥtp` `בוא בנחת` (HC: ḥtp is
  `נחת`; `שלום` is wḏꜣ's); `jwi̯=k r pr=k nn snḏ=k` `תבוא אל ביתך, לא תירא!`; `mj mꜣꜣ=j tw` `בוא, ואחזה אותך!`; `smꜣ=k jm=n mj ṯꜣy` `תתחבר עמנו כגבר!`; `rnp nn-js r tr=f` `הצעיר, לא בעתו`;
  `sꜣ=k Ḥr r nḏ ḥr=k` `בנך חוֹרוּס ישמור עליך!`; `pr.t ꜥꜣ.t m-m nṯr.w` `אבל גדול בין הָאֵלִים!`; nb-mrw.t `אדון־האהבה`, nb-nḏmnḏm `אדון־העונג`; sn / sn.t `אח` / `אחות`.
(Piye: the frames of table (b) in `21-…/project.md` replace the drafts below where they differ: `שם הוא את עצמו על בטנו`, `ערמת־פגרים גדולה`, `כענן־גשם של מים`, `האירה הארץ, בבוקר השכם`.)
- **Piye:** `rdi̯.n=f sw ḥr ẖ.t=f` `השליך את עצמו על בטנו`; `ḥḏ.n rf tꜣ dwꜣ.w` `האירה הארץ, עם שחר,`; `wḏꜣ pw jri̯.n ḥm=f` `נסע הוד מלכותו`; `ḫdi̯ pw` `הפליג הוד מלכותו צפונה`; the oath `ꜥnḫ=j mri̯ wj Rꜥ
  ḥsi̯ wj jtj=j Jmn` `חי אני, אוהב אותי רַא, משבח אותי אבי אָמוֹן`; `mj gp n mw` `כענן של מים` (MR E72); `ḫꜥr … mj ꜣby` `קצף … כנמר`; `sjp pr-ḥḏ=f r pr-ḥḏ šnw.t=f r ḥtp-nṯr` `נמסר בית־כספו לבית־הכסף,
  ואסמו לקורבן־האל`; `jwꜣ.w wnḏ.w ꜣpd.w` `שוורים, בקר קצר־קרניים, עופות`; `sqr-ꜥnḫ` `שבויים`; `jri̯ ẖꜣy.t ꜥꜣ.t jm=sn` `עשו בהם הרג רב`; the princes who may not enter (150: ꜥmꜥm, TLA "Unreiner"; the usual reading
  "uncircumcised", ꜥmꜥ): the translator decides between `עֲרֵלִים` and `טְמֵאִים` from the lemma and says why; `עָרֵל` is licensed only there.
- **The letters:** `ꜥḥꜣ ṯw zp-2` `היזהר מאוד!`; `zꜣu̯` `הישמר`; `m=k` `הנה`; `m ꜥm jb=k ḥr=s` `אל תתרשל בזה`; ꜥq.w `מנות`; jt-mḥ `שעורת־הצפון`; bd.t `כוסמת`; qdb `חכירה`; ẖꜣr `שק`; ḥqꜣ.t `חֶקָת`; sṯꜣ.t
  `סְטָאת`; ḥbs.wt `פילגש`; ḥm-kꜣ `משרת־הכָּא` (SI B305); bꜣk-jm `העבד הזה` (SI); a fraction of land (`2/4`) as written, with a note (units of ten arouras).
- **Letters to the dead:** `ꜣḫ-jqr` `האָח המצוין` (NU9 – "excellent spirit", said of a woman: a note); `jri̯=j jḫ r=t` `מה עשיתי נגדך?`; `ḫr ptr` `הרי ראי`; `wy bw rwḏ Jḫ-tꜣj` one string in its six copies; the
  opening and closing words of the Late Ramesside Letters where the Egyptian is the same (§15.6.5).

### 16.6 Reserved and gated (added)
The gates of §15.5 (`WISE`) and of the tales (`TALES`) apply to every key of the run. New (`RUN11` in `egypt_tools.py`): Genesis 3's curse on the serpent and the sea-dragon's
epithets never: the root ארר (`אָרוּר`), `גָּחוֹן`, `בָּרִחַ`, `עֲקַלָּתוֹן`, `רַהַב`; `קִינָה` never, `דּוֹד` / `רַעְיָה` never (the Song of Songs' words: the Songs' goddesses say sn `אח`);
`עָרֵל` only for ꜥmꜥ. **Look for:** the Songs ↔ Song 3:1–4, 5:2–8 (the search for the beloved), Ezek 8:14 (the women weeping for Tammuz), Lam 1; Apophis ↔ Isa
27:1, 51:9, Ps 74:13–14, 104:26, Gen 3:14–15, Deut 25:19 and Ps 109:13 (the name blotted out), Jer 51:63–64 (the written curse sunk in the Euphrates); Piye ↔ 2 Kgs
18–19 / Isa 36–37, 10:5–15 (the siege, the king as the god's tool), Judg 7:2 (victory is the god's), Josh 5:9, Lev 11:9–12; Heqanakht ↔ Gen 41–43, 47:13–19
(famine and rations), Gen 16, 21 (the household and the concubine), Qoh 9:4; the letters to the dead ↔ Deut 26:14, 1 Sam 28, Isa 8:19. All motifs: Egypt on its own terms first.

### 16.7 Proposals merged (filled by the coordinator after each translator)
- **16.7.1 Translator 1, BR1 1,1–1,28, merged 2026-12-23** (`20-פפירוס-ברמנר-רינד/annotated-BR1.rtl.md`): `nn snḏ=k` `לא תירא` (nn + sḏm=f, a negated future); rnp `צעיר` (`רענן` is wꜣḏ's); smꜣ (tla134180) `התחבר`, ẖnm (tla123420)
  `התאחד`; nw `מועד` beside tr `עת`; tni̯ `נישא`; s.t-ꜥ `נֶגַע`; mj-n.tj nn ḫpr=f `כאילו לא נהיה`; tš `נעלם`; wr-mrw.t `גדול־האהבה`; wpi̯-ẖ.t `פֶּטֶר־בטן`; ḫsr (of an evil) `גירש`; `אֵבֶל` always vocalized ("but"); a promise with r + infinitive ends in a full stop.
  **Ruling (the coordinator):** `sp-2` the intensifier (tla70011: `ḏr-ꜥ sp-2`, `qꜣi̯ sp-2`) = the Hebrew word itself twice (`מכבר, מכבר`); `sp 2` / `sp 4` the direction to repeat (tla854543) = `– פעמיים` / `– ארבע פעמים`.
- **16.7.2 Translator 1, BR1 2,1–9,12, merged 2026-12-23** (the full list with lemma ids: `20-…/project.md`, "Proposals"). Binding for the later parts: ḫy `עולל`, ḥwn `עלם`, sḏ.tj `נער`, nww `ילד`, msṯ `יליד`, jty `ריבון`, bj.tj `מלך־הצפון`,
  ḥqꜣ-ḏ.t `שליט־העד`, nb-nḥḥ `אדון־הנצח`, dšr.w `האדומים` (Seth's band), njk `בן־העונש`, Tebeh `תֶּבֶּהּ` ★; pẖr `סבב`, ḫsf `הדף`, wdi̯ + sḏm=f `גרם ש־`, jnq `כרך`, ms `הוביל`, ḫpi̯ `חלף`, ḥtm (tw) `השלים (את עצמו)`, jꜥb `קיבץ`, sꜣq `אסף`, nbj `יצק`,
  mki̯ `נצר`, wšb ḥr `ענה בעד`, sḥꜣp `החביא`, jmn `הסתיר`, bꜥḥ `הציף`; nn.t `שחקים`, sꜣṯ.w `קרקע`, šn `חוג`, ḫb.t `גרדום`, ꜥḏ `שחיטה`, rḏw `הפרשה`, ḫm `דביר`; the mourning words pr.t `אֵבֶל` ★, bjf `התייפח`, nḫi̯ `ספד`, mꜣṯ `הגה` / `הגיג`,
  mḥi̯ `דאג`, wꜥ.w `בדידות`, smꜣ.wt `עלטה`, jhꜣy `הוֹי`, hy n=k `הידד לך`.
  **Rulings:** jwḥ (tla23000) `השקה` (KH, NF; so `הציף` is bꜥḥ's alone); `גדול־האהבה` for wr- and ꜥꜣ-mrw.t both (synonyms, a note), ꜥšꜣ-mrw.t `רב־האהבה`; `הרחיק` for dr and sḥri̯ both (the corpus's older practice); ḫpr.w `צורה` in the Songs, `הוויה` in BR5.
- **16.7.3 Translator 1, BR1 9,13–17,12, merged 2026-12-23** (the full list with lemma ids: `20-…/project.md`, "Proposals", the second half). Binding for BR3–BR7: sšp `אור` / `האיר`, mꜣw.t `אלומה`, jꜣḫ.w `אורה`, ḥḏḏ.wt `נוגה`, snk.w `אפלה`, psḏ `זהר`
  (the Eye's name ꜣḫ.t stays `הזוהרת`), wbn `זרח`, ꜥpi̯ `דאה`, sp-tpj `הפעם הראשונה`; jꜣkb `התאבל`, ḥꜣb `אבל על`; **ḥꜥj `עלז`** (NU, UN), hnw `צהל`, hn `צהלה`, ḫntš `חדה` / `חדווה`, ṯḥḥw.t `שמחה`; ꜣbi̯ (tla73) `חפץ`, the call hꜣy `הֵי`, jhꜣy `הוֹי`, dwꜣ `הילל`;
  the body: qs `עצם`, jnm `עור`, ṯz.t `חוליה`, sꜥḥ `גוף חנוט`, ṯꜣz `קשר`; mfkꜣ.t `טורקיז`, ḫsbḏ `ספיר`, bjꜣ `מתכת`, ꜥntjw `מור`, kꜣp `מוגמר`; sḏb `תקלה`, jri̯-ḏw `עושה־הרע`, hꜣy `הַנּוֹעֵר`, nkn `חבלה`, smꜣ.yt-Nbḏ `חבורת נבג׳`; mꜣꜣ-sḏm `החוזה־השומע`,
  rs-wḏꜣ `המקיץ שלם`, tꜣ-nṯr `ארץ־האל`, ṯsi̯ tw `הרם את עצמך`, Wp-wꜣ.wt `וֶפְּוָאוּת`, Jsdn `אִסְדֶּן`, Ꜣh.t `אִיהֶת`, šnty.t `שֶׁנְתָּאִית`.
  **Rulings:** §16.4's `צהלו` for ḥꜥj goes; `האיר` for sšp, sḥḏ and ḥꜣi̯ (one act, a note where two meet); `השלים` for ḥtm "complete" and swḏꜣ (15,7); `הוליד` for bnn and wtṯ (older precedent); smsw `בכור` of Osiris (WE 9,7, NU4 85.9; the `בכיר` of §13 is the Pyramid Texts').
- **16.7.4 Translator 2, BR2 and BR3, merged 2026-12-23** (the full lists with lemma ids: `20-…/project.md`, BR2 and BR3, "Proposals"). Binding for BR4–BR7 and PI: ḥm-nṯr `כוהן` (never `נביא`), ḥm-nṯr-tp.j `הכוהן הראשון`, wꜥb `הכוהן־הטהור`, jt-nṯr `אבי־האל`, ḥꜣ.tj-ꜥ `הנגיד` (PI: look, a Libyan prince may need `רוזן`),
  sꜣ "phyle" `משמרת`, jtn.w `סגן`, jḥy.t `נגנת־המנענע`; šfd / šft `מגילה`, qbḥ `מי־צינה`, stj.t `קרני־האור`, ꜥbꜣ `אבן־הקורבן`, mnmn (trans.) `טלטל`, rwj `הסיר`, nn ski̯ `בלי אובדן`, jꜥb of a corpse `קיבץ`; Sokar `סוֹכַּר` ★, štꜣ.yt `מקום־הסתר`, ḥnw `הַחֶנוּ`, the bark wjꜣ `צִי`, mskt.t `מֶסְקְטֶת`,
  wrd-jb `עייף־הלב`, pꜣw.tj `קדמון`, nb-snḏ `אדון־היראה`, stni̯ `מוכתר`; Hathor `גבירת־הקרניים`, `הזהובה`, ḥn.wt `גברת`; sḫm m `שלט ב־`, ḥꜣbi `חגג`, snj tꜣ `נשק את הארץ`, sꜣ-tꜣ `חסות־הארץ`, stp-sꜣ `פרישת־חסות`, šdi̯ "recite" `קרא`, mnj.t `יתד־עגינה`, ḫḫ `צוואר`, `m rn=s pwy n X` `בשמה זה, "X"` (pfy `ההוא`).
  A place name that is an ordinary word is translated where the ritual plays on it (`ראש־הבקר`, `הטורקיז`, `החומה`, `האגם האדום`). **For the finalization** [settled 2026-12-23, §16.7.15]**:** sfj `תינוק` / nḫn `פעוט` (BR1), `תינוק` (AN, IP); Bastet `בָּאסְטֶת` (NU1, BR3) / `בַּסְטֶת` (NF 9); ḥm-nṯr `משרת־האל` (NU2 1.13).
- **16.7.5 Translator 3, BR4, merged 2026-12-23. The litany's table is now the one in `20-…/project.md` ("BR4–BR7: the litany's table")**: 111 lemma ids, checked against the base by script; it replaces §16.3 wherever they differ. Changed against §16.3: šp "perish" (153630) `נספה` (`אבד` is ski̯'s);
  dndn `זעף` (`זעם` is ꜣd's); ꜣm(m) `כווה`, `כווייה` (`להט` is hh's); wsḥ 49780 "burn" `שדף` / 49010 "slaughter" `גזם`. New: ḫnfy `הוקיד` / `יקוד`, hwt `פיחם`, wps `קלה`, nsr (verb) `לִהֵב`, psi̯ `בישל`, sti̯ `ירה`, qnqn `חבט`, mḏd `פגע ב־`, sꜣw `ניפץ`, sd `שבר`, ḫnj `נעל`, sjꜣd `שיתק`, rdḥ `הבעית`,
  wnwn `התקדם נגד`; mḏꜣ.t `ספר` (in this book and its title), sb-n-sḏ.t `שילוח־לשלהבת`, jm.j-krjw=f `אשר־במקדשו`, krjw `מקדש`, sḏb `תקלה`. For the other texts: js.t `צוות`, mꜣꜥ `הפליג`, ꜥḥꜥ (40380) `צהריים`, sšm (144990) `הוראה` [2026-12-26 harmonization, §19.6.11], šn (155940) `חבל`, šnꜥ `עבים`, twr `מזוקק`.
  **For the finalization** [settled 2026-12-23, §16.7.15]**:** dndn is `זעם` in NU9 145.58; sꜣw `שבר` in AM, AN; mḏꜣ.t `מגילה` in HC, UN, LR (by sense: kept).
- **16.7.6 Translator 3, BR5, merged 2026-12-23** (the clause table and the Proposals: `20-…/project.md`). ḫpr / ḫpr.w / Ḫpr.j `נִהְיָה` / `הֲוָויָה`, `הֲוָויוֹת` (always vocalized) / `חֶפְּרִי`; bw pwy `במקום הזה`; `קשרתי אותם מתוך נוּן, ברפיון`; `לא מצאתי מקום אשר אעמוד בו`; m nṯr wꜥ `כְּאֵל אחד`; jr.w `העשויים`; ꜣḫ.n=j m jb=j `הייתי לאָח בלבי`;
  pꜣw `קדם`, pꜣw.t `קדמות`, pꜣw.tj `קדמון`; `אדון הכל, אומר הוא`; the acts of begetting plainly (`אוֹנֵן`, `הזדווג`, `טיפת־זרע`). The litany's table gained its "Added in BR5" block (binding for BR6–BR7).
- **16.7.7 Translator 3, BR6 and BR7, merged 2026-12-23: pBremner-Rhind drafted whole.** The litany's table is settled (324 lines counted by script, no verb missing). The 29 names of Apophis: one rule (a sense given by the TLA is translated, a doubtful one starred, an opaque name transcribed) and a numbered table in `20-…/project.md`, "BR7: the names of Apophis"; `אפופיס הנופל, X.`
  Hymn: ršw `שמחה`, ꜣw.t-jb `שמחת־לב`, nḏm `נעם`, jhꜣy `רינה`. For PI: the rage words keep the table (ḫꜥr `קצף`, ꜣ.t `הסתערות`); mḥ.w (tla73860) `רוח הצפון`; ḥm.t=s `הוד מלכותה`.
- **16.7.8 Translator 4, PI A1.1–84, merged 2026-12-23** (tables (a) people, titles, places and (b) formulas: `21-…/project.md`; they bind both halves). nswt `מלך` for Piye and the four others alike; ḥꜣ.tj-ꜥ `הנגיד` (the Libyan princes too: §16.7.4's doubt is settled), jr.j-pꜥ.t `הנסיך`, wr `גדול`, wr-n-Mꜥ `גדול־המא`, ḥqꜣ-ḥw.t `שליט־אחוזה`;
  nꜥi̯ `שט` / ḫdi̯ `הפליג צפונה` / wḏꜣ `נסע`; ḫꜣy.t `ערמת־פגרים` (SS); gwꜣ `צר על`, whn `הרס`, ṯrry `סוללה`, sbtj `ביצורים`, jnb `חומה`, sꜣ `קיר`, qn `תקיף`, nhdh `בהלה`; places: a name built on a god's or a king's name `בית־…`, an opaque one `פֶּר־…`.
  **Rulings:** wꜣ.t `אורח` in PI 52 and 82 (AM, KH `דרך החיים` kept: the proverb's own phrase); wn / sš both `פתח`, nḫ.w / nḫt both `חזק`: synonyms, accepted. `sp 2` inside speech = the words twice (as §16.7.1).
- **16.7.9 Translator 4, PI 85–159, merged 2026-12-23: the stela whole** (the tables and the Proposals: `21-…/project.md`). ꜥmꜥm (150) `טמאים` (the text sets them against Nimlot, who is wꜥb `טהור`; `ערלים` in the note); sꜣṯ `קרקע`, ṯsm `מעקה`, ḥsmn `נתרון`, pr-dwꜣ.t `בית־הבוקר`, šꜥy-qꜣi̯ `החול־הגבוה`, ꜥnḫ nṯr `שבועת אל`, ẖr-ḏbꜥ `תחת־אצבע`,
  jws.w `פלס`, qd.t `קדט`, `בלי ידיעתו / ידיעתך`; Letopolis (written Sḫm) `סֶחֶם` / BD `חֶם`. Licences added: tla33370 (`יאור`), sdb (`בגד`), sšr-nswt (`שֵׁשׁ־המלך`), `נביא` "we will bring" (jni̯ =n), the place Ḥry-pꜣ-dmj.
- **16.7.10 Translator 5, HK and LD, merged 2026-12-23** (the tables of people, places, measures: `22-…/project.md`; the frames of LD: `23-…/project.md`). ḥm-kꜣ `משרת־הכָּא`; `ꜥḥꜣ ṯw zp-2` `היזהר, היזהר!` (not §16.5's `מאוד`), `m ꜥm jb=k` `אל תסיח את לבך מ־`; ḥbs.wt `פילגש`, ꜥq.w `מנות`, qdb `חכירה`, šnꜥ.t `ערך`, jp `מנה על`, jkn `תחח`, šm.w `עונת־הקציר`; bꜣk.t "maid" `אָמָה`, with a suffix always vocalized (`אֲמָתָהּ`), `אֲמַת־הבית`;
  letter frames `מצבך כְּחַי, אלפי אלפים פעמים!` (vocalized: "my strength"), `יעשה למענך X`, `ינעים X את לבך בחיים`, `יהי כבודך טוב לפני הכָּא של X`. LD: `מה עשיתי נגדך?`, `הרי ראי`, `ישפטו אותך עמי`, `כמנהג X`, `אוי, לא איתנה אִיחְתַּאי`; ꜥfd `ארון` (the loanword `תֵּבָה` is ḏbꜣ.t's). Splits by sense: mrḥ.t `שמן` / `משחה`; š `אגן` / `אגם`; spꜣ.t `אחוזה` / `מחוז`; šdi̯ `גבה` in accounts.
- **16.7.11 Reviewer 1 (BR1–BR3; 19 of 597 lines changed), merged 2026-12-23. Amends §16.7.2–§16.7.3:** ḫsf "punish" (the editor's supplement in 2,19 = 6,21) `ייסר` (`הדף` stays "ward off"); sṯꜣ.w `התקפה` (AH 2,3); sḫnti̯ `קידם`; nḏ (tla90910) `קיבל` / "greet" `ברך את פני`; dndn `זעף` in the Songs too; ḫsf.w "approach" `התקרבות`; a promise in sḏm=f is a future (`תהיה מוגן`), the stative `מוגן אתה`.
- **16.7.12 Reviewer 2 (BR4–BR7; 58 of 324 lines changed), merged 2026-12-23. Amends §16.7.5–§16.7.7** (the rows marked (R2) in the two tables of `20-…/project.md`): nnw (tla84700) `לאות` in both places (`מתוך נוּן, מתוך הלֵּאוּת`; not `ברפיון`); ꜣḫ.n=j m jb=j `גברתי בלבי` (the verb tla200; not "I was an akh"); `כשנהייתי – (כך) נהייתה ההֲוָויָה`; ḥn.tj `זמן אין־תכלית`; sḫnti̯ m-ḥr `קוּדַּם … לפניי`;
  jmi̯=k a prohibition, `אל` + future; ḫft Rꜥw + sḏm=f `כאשר רַא …`; sḫm r `שלט על` / sḫm m `שלט ב־`; ḥkꜣ (verb, an enemy) `הטיל קסם ב־`; dp.t `אונייה`; nqm `דאב` (the root עצב is reserved: the gate now sees `תתעצב`). The fifth-day dossier's AP carries the whole's 17 lines since this merge.
  **For the finalization** [settled 2026-12-23, §16.7.15]**:** nn.wt `רפיון` in NU5 64L.36, if it is the same word.
- **16.7.13 Reviewer 3 (PI; 66 of 178 lines changed, 16 of them only in vowels or punctuation), merged 2026-12-23. Amends §16.7.8–§16.7.9** (rows marked (R3) in the tables of `21-…/project.md`): `wn.jn … ḥr sḏm` `ואז היו …`; the narrative infinitive a past; tp n `אשר בראש`; `mj ꜥšꜣ=sn` `ככל ריבוין`; nḫt (87620) `חוזק`; wꜣ.t `אֹרַח`, pl. `אֳרָחוֹת` (unvocalized "guest", "women guests");
  always vocalized in PI: `כֵּמֶת`, `וֶנוּ`, `הַמָּא`, `אִתְ־תָּאוִי`. 150 `טמאים` stays on the base's lemma; the contrast with wꜥb proves nothing either way (the note says so). **Ruling:** nm.t `בית־המטבחיים` in PI too. **For the finalization** [settled 2026-12-23, §16.7.15]**:** nm.t `ספסל־הטבח` in AM 15.3; `כמת` vocalized or not across the corpus.
- **16.7.14 Reviewer 4 (HK 43 of 135, LD 35 of 81 lines changed), merged 2026-12-23. Amends §16.7.10:** ḫr=k sḏm=k `עליך ל…`; `הֵנָּה` "hither" vocalized; sḫm jb `נועז־לב` (MR E109); in LD a written article or possessive before a lost noun is `ה־[…]` (project 19's practice), a restored one `[…]`; the coffin masculine, the woman feminine.
  **For the finalization** [settled 2026-12-23, §16.7.15]**:** sḫm-jb `שולט־הלב` in IP 11,13; ḫnti̯ `העפיל דרומה` (SI, PI) / `הפליג דרומה` (LR, HK).
- **16.7.15 2026-12-23 harmonization (after Round 11): one Hebrew per lemma, 32 `>` lines** (`../reports/round-11/harmonization-batch-A.md`: the lines, the counts, the reasons). Binding for the later texts:
  dndn "rage" `זעף` / `זועף` (NU9 145.58, NF 64); nm.t `בית־המטבחיים` (AM 15.3, 21.20; UN4 223.4); nnw "weariness" `לֵאוּת` (BA 45) and nn.w "the weary" `הנלאים` (IP 7,7; NU2 93.2); Bastet `בָּאסְטֶת` (NF 9, 17);
  ḥm-nṯr `כוהן` (NU2 1.13); nḫn `תינוק` (IP 16,1; PI 55, 86; BR1 13,1; BR3 20,33), sfy `פעוט` (BR3 18,14); sḫm-jb `נועז־לב` (IP 11,13); ḫnti̯ "sail south" `הפליג דרומה`
  (SI B94, B271; NU3 72.11; NU9 145.12, 137A.38; PI 3, 154; KH 3,9, 9,3; LR2 29.21; `העפיל` no longer); Km.t `כֵּמֶת`, always vocalized (SI B165, B178, B188; PE R1.7).
  **Kept by sense:** sꜣw `ניפץ` (transitive) / `נשבר`, `שבור`; ḫꜣꜥ nnw n `הטיל רפיון ב־`; nn.wt `רפיון` (another lemma); mḏꜣ.t `מגילה` / `ספר`; Letopolis `חֶם` / `סֶחֶם`, by the written form.

## 17. The love songs, the harpers' songs, papyrus Chester Beatty IV, the Aten hymns (Round 12 run 4, 2026-12-23; fixed by the coordinator before the first line)

The plan row: `../translation-program.md`, Round 12 run 4 (EG5); the survey entries egypt-11, egypt-12, egypt-14, egypt-13. Four projects, nine KEYs, 739 base lines
(≈ 12,400 words with the suffixes), all from AED-TEI (TLA 2018, CC BY-SA 4.0). §3–§16 bind, **§15.6.8 and §16.7.15 (the last two harmonizations) above all**. The tables are
drafts, to be checked at the first occurrence (a translator may revise a row with a reason, in its Proposals); a brief says "look for", never "translate as".

### 17.1 The texts (KEYs), the labels, and what was left out
| KEY | Project | Text (TLA) | Lines | Labels |
|---|---|---|---|---|
| LO1 | `24-שירי-האהבה/` | pHarris 500 (pBM EA 10060) recto: songs 1–19, three collections | 76 | the papyrus's page,line `1,1`–`8,3` (`4,1b`: the second collection's title, on the line where the first ends) |
| LO2 | | the Cairo vase (oCairo CG 25218 + oDeM 1266), songs 20–21 (the old numbers 20–27); pTurin Cat. 1966, songs 28–30 (the speaking trees) | 29 + 30 | `K1`–`K28` (`K18b`: group B begins); `T1,1`–`T2,15` |
| LO3 | | pChester Beatty I: verso C (songs 31–37), verso G (38–40), recto 16,9–17,13 (41–47, "Nakhtsobek's"); four ostraca | 71 + 31 | `C1,1`…, `G1,1`…, `N16,9`…; `OB` (oBorchardt 1; `v` verso), `OG` (oGardiner 304), `OL` (oLeipzig 6), `ON` (oNash 12) |
| HR1 | `25-שירי-הנוגנים-בנבל/` | the Antef song (pHarris 500, 6,2–7,3); Neferhotep's three songs (TT 50); Paser (TT 106); Inherkhau (TT 359) | 115 | the literature's text letter + the line: `A6,2`, `B1`, `G1`, `J1`, `C1`, `D1` |
| HR2 | | the other tomb songs: Nefersekheru (`S`), Thotemhab TT 194 (`F`), Tjanefer TT 158 (`H`), Panniut TT 331 (`I`), Piay TT 263 (`K`), Amenemhet TT 163 (`L`) | 89 | `S1` … |
| CB1 | `26-פפירוס-צסטר-ביטי-4/` | pChester Beatty IV (pBM EA 10684) recto: the hymns to Amun-Re, columns 6–11 | 81 | `6,1`–`11,15` |
| CB2 | | verso 1,1–7,2: the scribe's teaching, with the praise of the ancient writers (`v2,5`–`v3,11`) | 84 | `v1,1`–`v7,2` (a line shared by two sections: `b`) |
| AT1 | `27-הימנוני-האטון/` | the Great Hymn (tomb of Ay, `G`); the Short Hymn (tomb of Apy, `S`) | 23 | columns `G1`–`G13`, `S1`–`S10` |
| AT2 | | the hymns and prayers of the other walls: Ahmes `H`; Parennefer `P`; Meryra `M`, `N`, `O`; Ay `A` (east wall), `D` (doorjamb), `E` (ceiling); Ramose `R`; Apy `Y` | 110 | columns |

**The rule of the selection, measured by script** (a word counts as lost when at least half of it is restored, and a gap as one lost word): a text, or a column of a papyrus, is taken with at least
30 readable words (100 on the Amarna walls, where titles and royal names fill the short ones), at most 17 % of its words lost, and at most 10 open gaps in 100 words. **Left out, with the share lost:**
the love songs pHarris 500 19A–B (31.6 %), the loose scraps of pTurin 1966, oDeM 1078 (23 %), 1079 (36 %), oGardiner 339 (22 %), 1635, 1636, 1646–1653, 1716, 1733, oCairo 25761 (26 %), oGardiner 186, oMichaelides 55, 86, oPrague 3827, oTurin 57367, pDeM 43, pAnastasi II verso (14 words);
the harpers Djehutimes TT 32 (26 %: the most substantial loss), Tjanefer song 1 (44 %), TT 355, two private pieces, Raia, Samut and Sul (too short); pChester Beatty IV recto columns 1–5 (22–47 %) and 12 (22 %: only the inner half of each line is left), the verso list 7,3–10,15 (35 %);
the Amarna hymns of Huya (27 %), Meryra's second prayer (26 %), TA tomb Bouriant (31 %). **Another genre, though numbered among the love songs:** oDeM 1038 (a hymn, 19 %), oDeM 1040 (a model letter), oHermitage 1125 (a hymn to a king), Louvre C 100 (the praise of a princess, 22 %).
**Not in AED:** the hymns of Tutu, May and Suty at Amarna. **Other copies of a text taken** (`data KEY --wit`, for the apparatus): the Antef song in Paatenemheb's tomb; text F in TT 364 and TT 23; text H in TT 373, 178, 159; the Short Hymn in Meryra's tomb and four times in Mahu's.

### 17.2 Names (★ = always vocalized; §3, §11.2–§16.2 hold)
- **The songs:** Mḥy `מֶחִי` ★ (a man the girls admire: a prince? a god? unknown); Nbw.t "the Golden One" `הזהובה` (Hathor: BR3); Nb.t-p.t `גבירת־השמים`? – Jer 7:18, 44:17 `מְלֶכֶת הַשָּׁמַיִם` is only the apparatus's; Nfr-tm `נֶפֶרְתֵּם`; Jꜣd.t `יָאדֶת`; the Memphite Ptah `פְּתָח` ★, Sḫm.t `סֶחְמֶת`; Pꜣ-Rꜥ `פָּרַא` ★ (LR);
  Ḫꜣrw `חָארוּ` (Syria: AN), Kš `כּוּשׁ`, Pwn.t `פּוּנְט`, Jsy `אִיסִי` ★ (Cyprus?); Nḫt-Sbk `נַחְט־סוֹבֶּךְ`; Sbꜣ.t (C1,1) `הכוכב`.
- **The harpers:** Antef (Jni̯-tw=f) `אִנְתֶּף`; Imhotep `אִימְחוֹתֶפּ`; Hardjedef `חוֹרְגֶ׳דֶף` (§11.2); Neferhotep `נֶפֶר־חֹתֶפּ`; Paser `פָּסֶר`; Inherkhau `אִנְחֶרְחַעוּי`; Nefersekheru `נֶפֶר־סֶחֶרוּ`; Thotemhab `גְּ׳חוּתִימְחֶבּ`; Tjanefer `צָ׳אנֶפֶר`; Panniut `פָּנִיוּת`; Piay `פִּיאַי`; Amenemhet `אֲמֶנֶמְחַת`; Mꜣnw `מָאנוּ`; Wnn-nfr `וֶנֶּפֶר`.
- **The writers (CB2 v3,5–v3,7, v6,9–v7,2):** Hardjedef, Imhotep, Neferti `נֶפֶרְתִּי`, Khety `חֶתִי`, Ptahemdjehuti `פְּתָח־אֶם־גְּ׳חוּתִי`, Khakheperreseneb `חַע־חֶפֶּר־רַא־סֶנֶבּ`, Ptahhotep `פְּתָח־חֹתֶפּ` ★, Kaires `כָּאִירֶס`; king Sehetepibre `סְחֶתֶפּ־אִיבּ־רַא`. Mersekhmet, the painter of CB1 7,2 `מֶרְסֶחְמֶת`.
- **Amarna:** the Aten `אָטוֹן` ★, never `אתון` ("she-ass"), with the article where the Egyptian has pꜣ (`הָאָטוֹן החי`); Akhenaten Ꜣḫ-n-Jtn `אַחֶנְאָטוֹן` (first occurrence: the usual Hebrew form is אחנתון); Nefertiti: Nfr-nfr.w-Jtn Nfr.t-jy.tj `נֶפֶר־נֶפֶרוּ־אָטוֹן נֶפֶרְטִיטִי`; the throne name `נֶפֶר־חֶפֶּרוּ־רַא וַע־אֶן־רַא`, and Wꜥ-n-Rꜥ alone `וַע־אֶן־רַא`
  (first occurrence: "the only one of Re"); Akhetaten `אַחֶת־אָטוֹן` ("the Horizon of the Aten", Tell el-Amarna); Pr-Jtn `בית־אָטוֹן`; the Benben house `בית־הַבֶּנְבֶּן`; Ay `אָיִי` ★ ("islands of", "woe"); Tiy his wife `תִּיי` ★; Apy `אִפִּי` ★; Ahmes `אָחְמֶס`; Parennefer `פָּרֶנְנֶפֶר`; Meryra `מֶרִירַא`; Ramose `רַעְמֶס`? (LR3 has Ramesses `רַעְמְסֵס`: the translator fixes); Nebmaatra `נֶבּ־מָאעַת־רַא`.

### 17.3 Key terms
- **Love:** sn / sn.t `אָח` / `אָחוֹת` ("brother", "sister": the lovers' names for each other, not kinship: a note at the first occurrence, and the same words for real siblings); mrw.t `אַהֲבָה`, mri̯ `אָהַב`, mry / mry.t (a noun, "the beloved") `אָהוּב` / `אֲהוּבָה`, mr.y.w "the lovers" by sense; nfr of persons and limbs `יָפֶה` / `יוֹפִי`, of the rest `טוֹב` (the recorded split); sn "kiss" `נָשַׁק` (the homograph
  of sn "brother": the songs play on it), ḥpt `חיבק`, qnj `חֵיק` / `חיבק`, ẖnm "smell; join" by lemma; mḥr `חָלָה` / `חולה`, ḫꜣy.t `מַחֲלָה`; ḫnms.t `רֵעָה`? (vocalized); ḥnw.t "mistress" `גבירה`; tꜣ-n.t-… by sense.
- **The garden, the river, the birds:** rrm.t "mandrake (fruit)" `דּוּדָאִים` (Song 7:14, Gen 30:14 [equivalent]); zšn / sšn `שׁוֹשָׁן` [cognate: loanword]; nḥm.t / nḥb.t "lotus bud" `ניצן` (UN6 nḫb) ; prḫ `פֶּרַח` [cognate? the TLA says: a Semitic loanword]; nh.t `שִׁקְמָה` (NU5); ꜥ.t-n.t-ḫt "the room of trees" `גן־העצים` (T; `פַּרְדֵּס` and `גַּן נָעוּל` are the Song's); kꜣm "gardener"
  `גנן`; šꜣ `צמחים` / `חורשה` / `עלווה` by sense in the songs (`ביצה` reads "egg"; `אחו` only ꜣḫ's); mn.t "swallow" `סנונית` (NU4; `קוֹל הַתּוֹר` only in the apparatus); gb "goose" by the corpus; pḫꜣ "bird-trap" `מלכודת`; msḥ `תִּמְסָח`; gꜣḥs "gazelle" `צְבִי`; ssm.t `סוס`; ṯꜣ / wnš "jackal, wolf" `תַּן` (AM); mẖn.t `מעבורת`; ꜥntjw `מוֹר` (BR1), snṯr `קטורת`, qmj "gum, resin" by the corpus, bꜣq `שמן־בָּאק` (the tree: SI `עצי־השמן`).
- **ḥs / ḥsj "sing", ḥs.t "song", ḥs.w "singer":** `שִׁיר` (`שָׁר`, `זַמָּר`: LR1; the title ḥꜣ.t-ꜥ m ḥs.wt n.t sḫmḫ-jb `ראשית שירי שעשוע הלב`, one string in its copies; sḫmḫ-jb "entertainment"); ḏd.n pꜣ ḥs `אמר הזמר`; **bn.t "harp" `נֵבֶל` ★** (always vocalized: "scoundrel"; the older lines had `כינור`, which in Modern Hebrew is the violin: §17.7), the Leiden sage's ḏꜣḏꜣ.t `כינור`.
- **Death and the good day:** jri̯ hrw nfr `עֲשֵׂה יום טוב` (hrw nfr `יום טוב`: TB, WE); **šms jb `הלך אחר הלב` (`לֵךְ אחר לבך`: PH, MR; Qoh 11:9, Num 15:39 in the apparatus)**; ẖ.t "generation" `דור` (AN `דורות`); ḏꜣm "the young men" `נוער` (MR) / "generation" by sense; mnj "moor = die" `עגן` / `עגינה` (SI, TB), hrw n mnj `יום העגינה`; ẖr.t-nṯr `חלקת־האל`; mr / mꜥḥꜥ.t / js / ḥr.t the tomb words by the corpus's Hebrew, one each;
  zbi̯ "pass away" by the corpus (UN `הלך`, NU `גווע`: the first translator settles it by sense); wrḏ-jb `עייף־הלב`; sḏm.n=j `שמעתי`; nn-wn `אין`; ꜥn "again" `שוב`; sꜥḥ `אציל` / "mummy" by the corpus; jy ꜥn `שב`.
- **The writers (CB2):** rḫ.w-(jḫ.t) `יודעי־דבר` (PH); zẖꜣ.w "writings" `כתבים`, zẖꜣ.w "scribe" `סוֹפֵר`; šfd `ספר`, sbꜣ.yt `מוּסָר`; rn `שם`; sr "foretell" `הגיד מראש` (NF: never the root נבא); ḥm-kꜣ `משרת־הכָּא`; pr.w / ḥw.wt / mr.w the monuments one Hebrew each; ẖr.j-ḥꜣb.t `כוהן־קורא`; msḏr, jwꜥ `יורש`; wḏ "stela" `אסטלה` / `אבן־גבול` (AM) by sense; sšsꜣ "skilled" `בקי` (AM).
- **Amun and the Aten:** jtn `אָטוֹן` (as a name and as "the disk": NU, UN); wbn `זרח`, ḫꜥi̯ `הופיע`, psḏ `זהר`, ḥtp "set" `נח` (corpus; `שקע` is a paraphrase), sḥḏ `האיר`, stw.t `קרני־אור`, mꜣw.t `אלומות`, šw "light" `אור` in the Aten's name (AM 13.3) / `שמש`; nfr.w "beauty, perfection" of the sun `יופי`; ꜣḫ.t `אופק`; qmꜣ `יצר` (`ברא` never), jri̯ `עשה`, msi̯ `ילד`, sḫpr `הִוָּה` (creation), sꜥnḫ `החיה`; ḥꜥpj "the flood" `חַעְפִּי`, jtrw `יאור`;
  wꜥ / wꜥ.tj `אחד` / `יחיד`, wꜥi̯.tj `לבדך`; **nṯr wꜥ.tj nn ky ḥr-ḫw=f `האל היחיד, אין אחר חוץ ממנו`** (`אֵין עוֹד`, `מִלְבַדּוֹ`, `זוּלָתִי` are Deut 4:35's and Isa 45:5's: never in a line); ḥr-nb `כולם` / `כל פנים` as the corpus; CB1's refrain tjw is the pronoun "you" (tla174900): `מה שָׁלֵו אתה`, never `הֵן` or `אָמֵן`; mnj.w "herdsman" `רועה`; jꜣ.w n=k `הלל לך` (AM, UN); rḏi̯.t jꜣ.w `נתינת הלל`; tr.w "seasons" `מועדים`? / `עונות` (KH, HK).

### 17.4 Formulas (fixed; the first copy fixes the rest, then byte for byte)
- **The royal protocol of the Amarna walls** (never varied; commas as here): the Aten's later name (Rꜥw-Ḥr,w-ꜣḫ,tj-ḥꜥi̯-m-ꜣḫ,t M-rn≡f-m-šw-n,tj-m-Jtn) `רַא־חַרְאַחְתִּי, העולז באופק, בשמו "האור אשר באָטוֹן",`; the other one (Rꜥw-ḥqꜣ-ꜣḫ,tj-ḥꜥi̯-m-ꜣḫ,t M-rn≡f-m-Rꜥw-jtj-jy-m-Jtn) `רַא, שליט האופק, העולז באופק, בשמו "רַא האב, הבא כאָטוֹן",`
  (which of the two is earlier: say it only from Davies or the line); ḏi̯ ꜥnḫ ḏ,t nḥḥ after the god's name `הנותן חיים לעד ולנצח` (an active participle), after the king's `נתון חיים …` (passive); nsw-bjt `מלך־הדרום־והצפון`; ꜥnḫ-m-Mꜣꜥ,t `החי על האמת` (NU8 96.9); nb-tꜣ.du `אדון שתי הארצות`; zꜣ-Rꜥw `בן־רַא`; nb-ḫꜥ.pl `אדון הכתרים` (LR3 61.3); ꜥꜣ-m-ꜥḥꜥ,w≡f `הגדול בימי חייו`; ḥm,t-nzw-wr,t `אשת־המלך הגדולה`; mri̯.t =f `אהובתו`; nb,t-tꜣ.du `גבירת שתי הארצות`; ꜥnḫ.t `החיה`; wḥm-ꜥnḫ `השב־לחיות`;
  nṯr-nfr `האל הטוב`; ḥz,y-n-nṯr-nfr `משובח האל הטוב`; ṯꜣ,y-ḫw-ḥr-wnm,j-nzw `נושא־המניפה לימין המלך`; jt(j)-nṯr `אבי־האל`; zẖꜣ,w-nzw-mꜣꜥ-mri̯≡f `סופר־המלך האמיתי, אהובו`; n kꜣ n X `לכָּא של X`; mꜣꜥ-ḫrw `אמיתי־הקול`; ḥꜣb-sd `חג־סֶד`.
- grḥ (the scribe's stop between songs, TLA "Pause"): `הפסקה.` – a rubric, not a part of the song: one note, then always the same word; ḥw.t mḥ-N.t `הבית ה־N` (§6.1; LO3 C: the stanzas are "houses"); ḥꜣ~n~rʾ n=j `הלוואי ואהיה…` / `הלוואי` (corpus); the refrain nfr.wj wbn=k Rꜥ `מה יפה זריחתך, רַא` (CB1 11,8–12) and the hru̯.wj tjw litany (CB1 9,9–10,13): fix them at the first copy.
- The harpers' opening `ḏd.n pꜣ ḥs(.w) m bn.t n.tj m tꜣ mꜥḥꜥ.t n Wsjr X mꜣꜥ-ḫrw` `אמר הזמר בַּנֵּבֶל, אשר בבית־הקבורה של אוֹסִירִיס X אמיתי־הקול` (HR1: js is already `קבר`).

### 17.5 Reserved and gated (added; `LOVE`, `HARP`, `ATEN`, `RUN12` in `egypt_tools.py`)
The gates of the tales (§11.4) and of the Instructions (§14.4) apply to every key of the run. New:
- **The Song of Songs' own words, never in a line:** `דּוֹד` in every form, `רַעְיָה`, `אֲחוֹתִי כַלָּה`, `תּוֹר`, `כֶּרֶם`, `סְמָדַר`, `נֵרְדְּ`, `קִנָּמוֹן`, `כַּרְכֹּם`, `נֹפֶת`, `חוֹלַת אַהֲבָה`, `הִשְׁבַּעְתִּי`, `מְלֶכֶת הַשָּׁמַיִם`. **Only for their Egyptian counterpart:** `דּוּדָאִים` rrm.t, `שׁוֹשָׁן` zšn, `צְבִי` gꜣḥs, `מוֹר` ꜥntjw, `גַּן` / `גַּנָּן` kꜣm (and a garden word), `יוֹנָה` mnw.t, `תַּפּוּחַ` dpḥ, `לְבָנוֹן` rmnn, `שִׁיר` ḥs / šmꜥ. `כלה` ("bride" / "ended", tm) always vocalized in a love song.
- **Psalm 104's and the one God's words, never in an Aten or Amun line:** `מָה רַבּוּ`, `מַעֲשֶׂיךָ`, `כְּפִיר`, `לִוְיָתָן`, `בָּרְכִי`, `הַלְלוּיָהּ`, `אָמֵן`, `אֵין עוֹד`, `מִלְבַד־`, `מִבַּלְעֲדֵי`, `זוּלַת־`, `קָדוֹשׁ` (only ḏsr); the English "manifold", "sole God", "beside whom there is none" are the literature's.
- **Qohelet's, never in a harper's or a writer's line:** `הֶבֶל`, `תַּחַת הַשֶּׁמֶשׁ`, `עָמָל`, `יִתְרוֹן`, `רְעוּת רוּחַ`, `אֵיכָה`. **Traps:** `נבל` (bn.t), `שר` (ḥs "sings" / sr "official"), `אתון`.
- **Look for** (motifs; nothing is a source unless the line and a named scholar say so): the "one, without her second" (C1,1) ↔ Song 6:9; the descriptions of the body ↔ Song 4, 5, 7; "his left arm / my head" ↔ Song 2:6; the door and the bolt ↔ Song 5:2–6; the lover at the sick-bed ↔ 2 Sam 13; the crocodile and the river ↔ Song 8:7; the speaking trees ↔ Judg 9; the harpers ↔ Qoh 3:12–13, 5:17, 9:7–9, 11:9, Job 7:9, Isa 22:13; the writers ↔ Qoh 1:11, 2:16, 12:12, Job 19:23, Prov 10:7;
  the shepherd ↔ Ps 23, 80:2, 121; the Great Hymn ↔ Ps 104 **verse by verse, with what is absent on each side** (the lions 104:20–22, the ships 104:26, "how many" 104:24, the breath 104:29–30; the chick in the egg, the peoples' tongues and the two floods have no verse there), Gen 11, Deut 4:35, Isa 45:5–7.

### 17.6 Proposals merged (filled by the coordinator after each translator)
Each text's full list, with reasons: `## <KEY>` in its `project.md`. Binding for the later parts:
1. **LO1 (2026-12-23).** The lovers `אח` / `אחות` with the article where the Egyptian has no suffix ("the brother"), "my" only where it is written; address `אָח`. mrw.t `אהבה` (`אַהֲבָתְךָ`, `אַהֲבָתִי` vocalized), mri̯ `אהב`, ꜣbi̯ `חפץ`, jb (verb) `רצה`, wḫꜣ `ביקש`, ḫꜣꜥ `עזב`, sḫs `רץ` / ꜣs `מיהר`, gmgm `מישש`, sḏr `שכב`. Second-person suffixes vocalized, so that
   the reader hears who speaks to whom. **Fixed:** `ראשית שירי שעשוע הלב`; grḥ `הפסקה.`, grḥ jri̯.w `הפסקה. נַעֲשָׂה.`; ḥꜣ~n~rʾ n=j `הלוואי ו־` + future; the plant's name + jm=f `X בו:`; tw=j m ḫdi̯ `מפליג אני צפונה`.
   **The body:** mnḏ `שד` (`שָׁדַיי`), msd.t / mn.t `ירך`, gꜣb.t `זרוע`, qꜣb.t `חזה`, qnj `חיק`, dhn.t `מצח`, mꜣꜥ `רקה`, šnj `שיער`, nbd `קלע` / `קליעה`, ẖ.t `בטן`, ḫnm "breath, scent" `ניחוח` (stj `ריח`). **Birds and the trap:** gb `אווז־בר`, mn.t `סנונית`, bjk `בז`, ꜣpd `עוף`, gry `ציפורים`, pḫꜣ `מלכודת`, wꜥw.yt `פיתיון`, šnw `רשת`, ṯb.w `כלוב`, grg `הציב`, sfḫ `התיר`, wnš `תן`.
   **Plants:** rrm.t `דודאים`, zšn `שושן`, nḥm.t `ניצן`, ḥrr.t `פרח` (prḫ `פריחה`), jsj `קנים`, šwꜣb `פרסאה`, qmy.t `שרף`, smw `עשב`, ḫꜣ.w `צמח`, šꜣ `צמחים`, mrw `ברוש`, mꜣḥ `זר` (a wreath: licensed). **House:** ḥnk.yt `חדר־מיטה`, sbꜣ / ꜥꜣ `דלת`, ꜥꜣ.wj `כנפי־הדלת`, jr.j-ꜥꜣ `שוער`, bḫn `טירה`; swtwt `התהלך`, sḏꜣ-ḥr `עונג`, šdḥ `שֶׁדֶח`, nḥ.t `משאלה`, mẖn.t `מעבורת`, wꜣ.t `אֹרַח`; bꜥḥi̯ `שפע`, tꜣḥ `הרעיש`, ḫr.t `עניין`.
2. **LO2, LO3 (2026-12-23).** ḫtm "seal-ring" `חותם` [cognate: loanword, Song 8:6]; ꜥ.t-n.t-ḫt `גן־העצים`; bꜣq `שמן־בָּאק`; nb.t (N16,10, LO1 5,3) `סוכה`; ḥḏ-ẖ.t / ꜥḏ "fat" `חֵלֶב`; ḥnw.t of the goddess and of the sister `גבירה`; Nbw.t `הזהובה`, Nb.t-p.t `גבירת־השמים`; wḏ (the goddess) `ציווה … ל־`; jri̯ hrw m nfr `בילה את היום בטוב`;
   sfy `נער` of a young man whom women desire (by sense; `פעוט` stays for the child); rrw.t "lair" `מאורה`; ḫnms `רֵעַ`; sn "kiss" `נשק`; nh.t `שקמה`, kꜣ.w `פגי־שקמה` [2026-12-26 harmonization, §19.6.11]; ṯr.t `ערבה`; mss `כותונת`; pꜣq.t `מלמל`; sšr-nsw `שֵׁשׁ־המלך`; gmḥ `התבונן`, dwꜣ `הילל`, sqꜣi̯ `רומם`, ḥꜥi̯ `עלז`, wrr `גדל`, tfi̯ `קפץ`, jfd `נמלט`, zwꜣ `חלף`, sšwꜣ `הוקיר`, smj `הגיד`,
   ẖꜥm `ניגש` / tkn `קרב`; ršrš / wnf / ršw `שמח`, ꜥḏꜥḏ `רינן`, ṯḥḥ.wt `גילה`, ḫntš `חדה`, nhm `הריע`; qbb "calm" `רגוע`; wḏꜥ `שפט`; ḏr.t `דיה`; qꜣr `בְּרִיחַ`, ṯr `מנעול`; pnꜥ.t `מפתן`; ḏ.t "body" `גוף` (C4,7); dnj `הקצה`; msnḥ (of necks) `הסתובב`; mnḫ `מצוין`; ḥmw `אומן`; wnḏw `בקר`; the vocative pꜣ `(הוֹ) ה־`; rḫ wsj `כמה היטב יודע` (`מה יודע` is heard as a question).
3. **HR1, HR2, CB2 (2026-12-23).** **The tomb words:** ḥw.t `אחוזת־קבר` (a god's: `בית`; IP has the phrase for ḥꜣ.t), mꜥḥꜥ.t `בית־קבורה`, js `קבר`, ḥr.t `מתחם־קבר`, mr `פירמידה`, ꜥꜥ `כוך`, wḏ `אסטלה`, bḫn `טירה`, jm.j-wr.t `צד־המערב` / jmn.t(t) `המערב`. zbi̯ of generations `עבר` (Qoh 1:4's `הֹלֵךְ` is the apparatus's), mn `נשאר`, šfd `מגילה` (not `ספר`),
   sr j:jy.t `הגיד מראש את הבאות`, dm / ḏm (a name) `הגה`, ṯꜣs `מימרה` / sḏd.w `אמרה` / ḫnw `ניב`, Ḏd.w `ג׳דו`. ꜣḫ, pl. always `אָחִים` ("brothers"), sꜥḥ `אציל` / `גוף חנוט`, ꜥḥꜥ.w `משך־ימים`, mnj `עגן` / `עגינה`, šꜣ.w `גורל` / the god `שַׁאי`.
   **Fixed:** `עֲשֵׂה יום טוב`; `לֵךְ אחר לבך`; `דורות עוברים`, `ונוער בא אל מקומם`, `מאז ימי האל`; `עד בוא היום ההוא, שעוגנים בו`; `אין הולך אשר בא שוב`; `תן שפע על`; `אל ייעף לבך`; `שמן־קֶמְיוּ, שמן־הראשית`; `תקיץ בשלום`; `יקראו לך`; `יזכרו אותך`; `עם בוקר`; `הֱיֵה סופר`; `הכתב הוא הנותן שייזכר(ו)`; `הישמר לך מ־`.
   **People and things:** jwꜥ `יורש`, ḥm-kꜣ `משרת־הכָּא`, sm `כוהן־הסֶם`, wꜥw `חייל`, ꜥr `עט`, sbꜣ.yt pl. `מוּסָרִים`, ḥmt `נחושת`, jwtn `קרקע`, tri̯ / swꜣš `הוקיר`, mki̯ `נצר`, ẖnẖn `ניגש`, bjꜣ "firmament" `כיפת־השמים`, ẖ.t "generation" `דור`, ḏꜣm `נוער`, šmꜥ.w `נגן` (ḥs.w `זמר`), zꜣ-mrr=f `בן־אהוב`, bw-mꜣꜥ `דבר־האמת`; `יקראו לך` only without a named caller.
4. **CB1, AT1, AT2 (2026-12-23).** wbn `זרח`, ḫꜥi̯ `הופיע`, psḏ `זהר`, sḥḏ `האיר`, tḥn `נצץ`, twk `הבריק`, wbḫ `הבהיק`, ḥtp `נח` (never `שקע`), `מרוצה` where it means "content" (AT1 G5, CB1 10,1), hrw / hru̯ `שָׁלֵו`; ꜥn `נאה`, nfr(.w) of the god `יפה` / `יופי`, nfr.wj tjw `מה טוב אתה`; stw.t `קרני־אור`, `קרני־אוֹרְךָ` (always vocalized), mꜣw.t `אלומות`; wꜥ.tj `יחיד`; ḥr-ḫw `חוץ מ־` / wpw-ḥr `פרט ל־`;
   ḥr-nb `כולם`, bw-nb `כל אדם`, tmm `האנושות`; ꜥw.t `צאן`, mnmn.t `מקנה`, jḥ.w `בקר`; mnj.w `רועה`; ṯꜣ (in the egg) `אפרוח`; mnꜥ.t `מינקת`; tr `עונה`; kꜣ `מזון` / ḏfꜣ `מחיה`; sn.w `חלות`; smr `רֵעַ`; jmꜣḫ `הכבוד (של המת)`; tm-wnn `אלה שאינם` / `מי שאיננו`; wꜥb-ꜥ.wj `טהור־הזרועות`; jꜣd.t `פֶּגַע` (IP too: `שואה` is heard today as the Holocaust); ẖsj `עלוב`; zmꜣ-tꜣ `חבירה־לארץ`; ḏsr of the god `קדוש`.
   **Fixed:** `מה יפה זריחתך, רַא (אדוני)`; `תזרח – והם חיים` (AT1 G10 = CB1 11,8); `חיים הם, בזורחך להם`; `עשית את השמים רחוקים, לזרוח בהם, לחזות בכל אשר אתה עושה, כשאתה לבדך` (G11 = S9); `בהלל לכָּא שלך`; `תן שאשבע מראות אותך בלי הפסק`; `ברוך הבא`; the officials' titles (AT2, `27-…/project.md`).

### 17.7 bn.t "harp"
bn.t (the harp) = `נֵבֶל` ★ in the whole corpus from this run on: the harpers' songs are known in Hebrew by it, and `כינור` is the violin to a Modern Hebrew ear. The three older lines had `כינור` for bn.t, and one of them `נֶבֶל` for ḏꜣḏꜣ.t: exchanged (NH 14,2, IP 7,13, PI 134). Ps 33:2, 57:9 pair the two words; no contact.

## 18. The Late Egyptian tales, the Report of Wenamun, the Battle of Kadesh, the letter of Hori (Round 13 run 5, 2026-12-23; fixed by the coordinator before the first line)

The plan row: `../translation-program.md`, Round 13 run 5 (EG6); the survey entries egypt-09, -10, -21, -15, -19. Five projects, twelve KEYs, 934 base lines (≈ 19,600 words with the suffixes), all from AED-TEI (TLA 2018, CC BY-SA 4.0).
§3–§17 bind, **the harmonizations §15.6.8 and §16.7.15 above all**, and the Two Brothers (§11.6–§11.7), Westcar, and the Late Ramesside Letters (§15.6.5–§15.6.7) for the language. The tables are drafts, to be checked at the first occurrence (a translator may revise a row with a reason, in its Proposals); "look for" is never "translate as".

### 18.1 The texts (KEYs), the labels, and what was left out
| KEY | Project | Text (TLA) | Lines | Labels |
|---|---|---|---|---|
| HS1 HS2 | `28-מריבת-חורוס-וסת/` | the Contendings of Horus and Seth, pChester Beatty I recto | 94 + 105 | page,line `1,1`–`8,1`; `8,2`–`16,8` (`1,3b`: the TLA's own division) |
| DP | `29-סיפורי-הממלכה-החדשה/` | the Doomed Prince, pHarris 500 (pBM EA 10060) verso 4–8 | 72 | `4,1`–`8,14` (the end is lost) |
| TF | | Truth and Falsehood, pChester Beatty II (pBM EA 10682) | 71 | `1,8`–`11,4` (the beginning is lost) |
| JP | | the Taking of Joppa, pHarris 500 verso 1–3 | 41 | `1,1`–`3,14` (the beginning is lost) |
| WN1 WN2 | `30-מסע-ון-אמון/` | the Report of Wenamun, pMoscow 120 | 60 + 84 | `1,1`–`1,59`; `2,1`–`2,83` (the end is lost; `1,1-1,2`, `2,20-2,21`: words that the scribe or the TLA sets between two lines) |
| KD1 KD2 | `31-קרב-קדש/` | the Poem of the battle of Kadesh: the opening `O1`–`O10` from Luxor (the TLA's L2), then the papyrus, pRaifé `R1`–`R11`, pSallier III `S1,1`–`S11,7`, and its colophon `S11,9`, `S11,11` | 73 + 58 | KD1 to `S5,11`, KD2 from `S6,1` |
| KB | | the Bulletin of the battle, Abu Simbel (the TLA's I) | 45 | columns `1`–`45` |
| HO1 HO2 | `32-מכתבו-של-חורי/` | the letter of Hori ("the Satirical Letter"), pAnastasi I (pBM EA 10247) | 130 + 101 | page.line `1.1`–`16.8`; `17.1`–`28.8` |

**Measured by script** (a word is lost when at least half of it is restored; a gap counts as one lost word): Horus and Seth 0.8 %, Wenamun 3.2 %, the Doomed Prince 11.5 %, Joppa 9.9 %, Truth and Falsehood 14.8 %, the Poem's papyrus 2.8 %, Luxor L2 9.6 %, the Bulletin at Abu Simbel 1.7 %, Hori 5.5 %.
**Left out:** Truth and Falsehood 1,5–1,7, 11,5–11,6 and the four scraps `x`, `y` (each line with at most four readable words, the rest gaps). pLansing is not in the plan. The Poem's other walls and pChester Beatty III, the Bulletin's other copies and 24 ostraca of Hori are witnesses (`data KEY --wit`).
**The Poem's policy:** the papyrus is the text; its lost beginning is Luxor's (tagged in the headings, not in every line); a gap that another copy fills may be filled in the Hebrew inside `{לוקסור 1: …}`, `{כרנך: …}`; a variant that changes the sense is given in the הערות with its siglum (L1, L2, K1, ChB); the papyrus's own slips (`⟨ ⟩`, `{ }`) follow the TLA.

### 18.2 Names (★ = always vocalized)
- **Horus and Seth:** Pꜣ-Rꜥ-Ḥr,w-ꜣḫ,tj `פָּרַא־חַרְאַחְתִּי` ★; Nb-r-ḏr `אדון הכל`; sr-wr-jm,j-Jwn,w `השר הגדול אשר באוֹן`; psd,t `התשיעייה`, psd,t-ꜥꜣ,t `התשיעייה הגדולה`; zꜣ-Nw,t `בן נוּת`; Ḥr,w-zꜣ-ꜣs,t `חוֹרוּס בן איסיס`; Jni̯-ḥr,t (Onuris) `אוֹנוּרִיס`; Bꜣ-nb-Ḏd,t `בָּא־נֶבּ־גֶ׳דֶת` (the Ram of Mendes); N,t `נִית`, mw,t-nṯr `אֵם האל`; Bꜣ~bꜣ `בָּבִּי` (BR); Nmt,j `נֶמְתִי` (PE); nb(,t)-nhꜣ(,t)-rs,j(t) `גבירת השקמה הדרומית`; Ptḥ-Tꜣ-tnn `פְּתָח־תָּא־טֶנֶן`; Sꜣ,y (Sais) `סַאיִס`; Wnn-nfr `וֶנֶּפֶר`; Tꜣ-mrj `תָּא־מֶרִי`.
- **The tales:** Nꜣ~hꜣ~rn~nꜣ `נַהֲרִין` (`אֲרַם נַהֲרַיִם`, Gen 24:10: the note); Ḫꜣ~rw `חָארוּ`; the brothers Mꜣꜥ,t(j) and Grg(,j) are speaking names, two **men**: `אֱמֶת` and `כָּזָב`, masculine verbs, no article (a note at the first occurrence: Hebrew `אמת` is feminine, the Egyptian name is a man's); Ḏḥw,ty the general `גְּ׳חוּתִי`; Mn-ḫpr-Rꜥ (Thutmose III) `מֶנְחֶפֶּרַא`; Y~pw `יָפוֹ` ★ [cognate, Josh 19:46]; ꜥ~pw~jrʾ `עַפִּירוּ` ★ (never `עברי`: gated; the debate in a note).
- **Wenamun:** `וֶן־אָמוֹן`; Smendes (Nsj-sw-Bꜣ-nb-Ḏd,t) `סְמֶנְדֶּס` (the Greek form; the Egyptian in a note); Tj-n.t-Jmn `טֶנֶת־אָמוֹן`; Herihor `חֶרִיחוֹר`; Bꜣ~dj~rʾ `בֶּדֶר`; Mꜥ~n~gꜣ~bw~tj `מֶנְגֶבֶּת`; Ṯꜣ~kꜣ~rw-Bꜥ~rʾ `צֶ׳כֶּרְבַּעַל` (the usual reading, Zakar-Baal, with `זכר` and `בעל`, in a note); the Ṯꜣ~kꜣ~rʾ `הַצֶּ׳כֶּר`; Wꜣ~rʾ~kꜣ~tj~rʾ `וַרַכְּתִיר`; P(ꜣ)-n-Jmn `פֶּנְאָמוֹן`; Tj-n.t-nʾ,t `טֶנֶת־נֹא`; Ḥꜣ~tj~bꜣ `חַתִּבָּה`; Ḫꜥi̯-m-Wꜣs,t `חָאֶמְוָאסֶת`; Wsr-ḥꜣ,t-Jmn (Amun's bark) `וֹסֶרְחָת־אָמוֹן`; Jmn-tꜣ-mj,t `אָמוֹן של הדרך`.
- **Places, by the Bible's form where it is the same place** (guidelines §6.4.6; each checked in the line): Kpw~nꜣ (Byblos) `גְּבַל` ★ (IP; SI B29 aligned); Ḏꜥn,t (Tanis) `צֹעַן` ★; Dj~rʾ `דּוֹר` ★; Ḏꜣ~rʾ (Tyre) `צוֹר` ★; Ḏddnnꜣ, Ḏj~dw~nꜣ (Sidon) `צִידוֹן`; Rʾ~bꜣ~rʾ~nꜣ (Lebanon) `הַלְּבָנוֹן`; J~rʾ~sꜣ `אֲלַשִׁיָה` (the Hittite corpus); Qdš on the Orontes `קָדֵשׁ` ★ (not the Bible's Kadesh: a note);
  Ḏꜣ~jrʾ~p[w]~tj `צָרְפַת`; Sꜣ~kꜣ~mꜣ `שְׁכֶם`; Ḥw~ḏꜣ~rw `חָצוֹר`; Ḥꜣ~mꜣ~tj `חֲמָת`; Mꜥk~tj `מְגִדּוֹ`; Y~jrʾ~dw~nꜣ `יַרְדֵּן`; Rʾ~ḥw~bw `רְחוֹב`; Bꜣ~y~tj-Šꜣ~jꜣ~[jr]ʾ `בֵּית־שְׁאָן`; Qꜣ~ḏꜣ~tj `עַזָּה`; Rʾ~pḥ `רָפִיחַ`; Pꜣ-Kꜣ~nꜥ~nꜣ `כְּנַעַן`; J~sꜣ~rw (23.6) `אָשֵׁר`; the rest of Hori's towns: the translator, from the note in Gardiner 1911 and Burchardt 1909; an unknown one transcribed with `?` in the note.
- **Kadesh:** Rꜥw-msi̯-sw-mri̯.y-Jmn `רַעְמְסֵס מֶרִי־אָמוֹן`; Wsr-Mꜣꜥ,t-Rꜥw-stp.n-Rꜥw `וֹסֶר־מָאעַת־רַא סֶטֶפּ־אֶן־רַא`; Ḫt `חַתִּי` ★ (the Hittite corpora; `חתי` reads "my hook"; the Bible's `חִתִּים` in a note); N~h~r~n `נַהֲרִין`; J~r~ṯw `אַרְזַוָה`; Rw~kꜣ `לוּקָּה`; K~r~k~m~š `כַּרְכְּמִישׁ` [cognate, Isa 10:9]; J~k~r~ṯ `אוּגָרִית`; N~gs `נוּחַשֶּׁה`; Ḫ~r~b (Aleppo) `חָלַבּ` ★; J~m~r (Amurru) `אַמּוּרּוּ`; J~r~n~ṯ `אוֹרוֹנְטֶס`; Mn-nꜣ `מֶנָּא` ★; Mnṯ,w `מוֹנְתוּ`; Bꜥr `בַּעַל` [cognate]; Swtḫ `סֵת`; Š~r~d~n `הַשֶּׁרְדֶּן`; Šꜣ~s,w `הַשָּׁאסוּ`; Ṯꜣ~rw `צָ׳ארוּ`;
  Pr-Rꜥw-msi̯-sw `פֶּר־רַעְמְסֵס` [cognate, Exod 1:11]; the king's horses Nḫt,w-m-Wꜣs,t `ניצחון־בְּוָאסֶת`, Mw,t-hr,tj `מוּת־נחה`; Pn-tꜣ-Wr,t `פֶּנְתָאוֶר`.
- **Hori:** `חוֹרִי` ★ ("Hurrian", "my hole"), Jmn-m-Jp,t `אֲמֶנֶמוֹפֶּה`; Mꜥ~pw `מָאפּוּ` ★; ꜥꜣm `הָעַאמוּ` (§11.2); mꜥ~jrʾ~y~nꜣ `מַרְיַנּוּ` (the Ugaritic corpus); Nꜥ~ꜥꜣ~rw~nꜣ (17.4, 27.1): `נַעֲרִין`, [cognate] `נְעָרִים`, in a note.

### 18.3 Key terms
- **The lawsuit (Horus and Seth):** qnb,t `מועצת־השופטים` / `המועצה` (§10; `בית דין`, `משפט` never); sḫn "go to law" `התדיין` (LD 1); wḏꜥ `שפט` (LO, BD); wpi̯ "part, decide between" one verb of its own, fixed at its first copy (`הכריע בין`?); mꜣꜥ "be right" / ꜥḏꜣ "be wrong": `האמת עם X` / `השקר עם Y`? (Hebrew "right" is the reserved `צדק`: Exod 9:27, Deut 25:1 only in the apparatus) – fixed at 1,5 and 4,6 after reading 13,1 and 15,10; jꜣw,t "office" `משרה`, its homograph jꜣw,t "herd" `עדר` (the pun of 6,8–7,12 is the plot: it must be heard or explained); wḫꜣ `איגרת`, šꜥ,t `מכתב` (LR); r-ḏd / m-ḏd `לאמור`; hꜣb `שלח`; ḥqꜣ `שליט`; jri̯ ꜥnḫ n nṯr `נשבע שבועת אל` (PI);
  ꜥš sgꜣb ꜥꜣ "gave a great cry" one string in its sixteen copies (`צעק צעקה גדולה`? Gen 27:34, Esth 4:1 then tagged); r ḏww ꜥꜣ wr one string; Ptah's, Osiris's and Neith's epithets one string each; wn.jn / ꜥḥꜥ.n + ḏd `ואז אמר` (TB: `ואז` + past).
- **Bodies and sex (HS2 11,2–12,12; TF 4,4–4,5; HS1 4,2):** kꜣ,t "vulva", ḥnw "phallus", mtw,t "seed" `זרע`, mn,tj "thighs" `ירכיים`: the plain Hebrew noun, no euphemism the Egyptian does not have and no vulgarity it does not have; what is done and who does it exactly as the verb says.
- **The tales:** šꜣ,y "fate" `גורל`, pl. `גורלות`; msḥ `תמסח`, ḥfꜣ,w `נחש`, jw `כלב` / ṯsm,w `כלב־ציד`; wr of a foreign land or town `מושל` (a split by sense: the Egyptian and Libyan great stay `גדול`; ḥqꜣ `שליט`, nsw `מלך`), wr,t (WN) `מושלת`; ẖrd `ילד`, šrj `בן` / `קטן`, ꜥḏd `עלם`, sḏm,w "servant" `משרת`; the frame formulas of the Two Brothers (`ואחרי כן`, `ימים רבים אחרי זה`); jwi̯≡s-pw nfr `בא הוא, בטוב`: grep SI B311, TB 19,7–20,1.
- **Ships and wood (Wenamun):** bꜣ~jrʾ, mnš, jmw, wjꜣ (`צִי`, §12), ꜥḥꜥ,w `אונייה`: one Hebrew each, fixed at the first copy; ꜥš `ארז` (§11.2), ḫt `עץ`; ḥm-nṯr-tp,j-n-Jmn `הכוהן הראשון של אָמוֹן`; sḥn,w `שליחות`; jwpw,tj `שליח` (`מלאך` never); y~mꜥ `ים`, wꜣḏ-wr `הירוק־הגדול`; mw~ꜥdw (2,71) `מועד` [cognate: loanword; gated]; ḫbꜣ~rʾ (1,59, 2,1) – look for `חבר` in Burchardt before the note; ḫꜣwt(j) (1,38–1,40), the state of the youth whom the god seized: never the root נבא (1 Sam 10:10, 19:24 in the apparatus); ꜥḏdjw-ꜥꜣ literally.
- **War (Kadesh, Joppa, Hori):** pꜣ wr ẖs ḫr n Ḫt / pꜣ ḫr n Ḫt: wr `מושל`, ẖsj `עלוב`, ḫr "the fallen, the foe" `צַר` ★: one string, fixed at R4 (he is never called king: say so where the line shows it); mšꜥ `צבא`; tꜣ-n.t-ḥtr, n,ṯ-ḥtr.pl "chariotry" `חיל־הרכב`; ḥtr `צמד`, ꜥ-n-ḥtr `צמד־סוסים`; snn,j `לוחם־רכב`; kṯn, kꜣ~ṯꜣ~nꜣ "charioteer" `רַכָּב` ★; qrꜥ,w `נושא־המגן`; wꜥ,w `חייל`; mnfy,t `חיל־רגלים`; sr.w `שרים`; mꜥ~jrʾ~kꜣ~bw~tj `מרכבה` [cognate; gated]; ṯ~r~yn `שריון` [cognate; gated]; ḫꜥ,w `כלי־נשק`; nḫt,w `ניצחון`; ḫpš "arm" one word (SI `כתף`; look at the king's formulas before fixing); gꜣbgꜣb "heap of corpses" one word; bdš "grow weak" one word; ḥꜣ~p,wt "spies" `מרגלים`; the king's word to Amun: `אבי אָמוֹן`.
- **The scribe (Hori):** mꜥ~hꜣ~jrʾ `מָהִיר` ★ [cognate? Ps 45:2, Ezra 7:6 `סוֹפֵר מָהִיר`: check 18.4 `zẖꜣ,w mꜥ~hꜣ~jrʾ`; the etymology is debated: Gardiner 1911, note 7 to 18]; ꜣs "quick" `ממהר` / `זריז`, never `מהיר`; jr,j `עמית` (LR) / ḫnms `רֵעַ` ★; sšsꜣ `בקי`; jqr `מעולה` / `מצוין` by the corpus; nḏ-ḫr,t "greet"; my `נא`; the sums of 13–17 to the last digit.

### 18.4 Reserved and gated (added; `RUN13`, `LATE_TALES`, `KADESH`, `HORI` in `egypt_tools.py`)
The gates of the tales (§11.4) and of the Instructions (§14.4) apply to every key of the run. New: **loanwords only for their Egyptian spelling:** `מרכבה`, `שריון`, `מועד` (WN), `ים`, `מהיר`, `קמח`. **Never in a line of Kadesh:** the words of Exodus 14–15 and Psalm 22 as phrases: `איש מלחמה`, `סוס ורוכבו`, `רמה בים`, `אלי אלי`, `למה עזבתני`; **never in the run:** `מלאך`, the root נבא, `סוסי פרעה`, `מרכבות פרעה`.
**Look for** (motifs, unless the line and a dictionary say more): Horus and Seth ↔ Gen 27 (the younger, the deceived judge), 38, 1 Kgs 3; the Doomed Prince ↔ Judg 11, Song 2:9, the decreed death; Truth and Falsehood ↔ Gen 39:20, 1 Kgs 3:26, 2 Sam 12; Joppa ↔ Josh 2, 6, Judg 7; Wenamun ↔ 1 Kgs 5:15–25 (cedars from Lebanon), Jonah 1:3, 1 Sam 10, 19 (the seized youth), 2 Kgs 5 ("Amun made every land"); the Poem ↔ Exod 14–15, Ps 18, 20, 22, 44, Judg 7:2 (whose arm wins); Hori ↔ the towns of Joshua and Judges, Ps 45:2.

### 18.5 Proposals merged (filled by the coordinator after each translator)
1. **DP, TF, JP (translator 1, merged 2026-12-24).** šꜣ (151220) `קבע`, šꜣ,y (151300) `גורל`; skm (146770) `סיים`; tnw "grow" (172420) `התבגר`; hrw nfr `יום טוב`; wr of a foreign land (47280) `מושל`; snnj (137560) `לוחם־רכב`; kꜣ~ṯꜣ~nꜣ (165960) `רַכָּב` ★; šms,w (155030) `מלווה`; wꜥ,w (44390) `חייל`; jwꜥ,yt (22440) `חיל־מצב`; ḥtrj (111800) `צמד`, pl. `צמדים`; wr~jrʾ~y,t (47970) `מרכבה`; ḫꜥ,w (114680) `כלי־נשק`; rʾ-ꜥ-ḫt `מלחמה`; ṯsm (177290) `כלב־ציד`, jw (21970) `כלב`; sšd (145880) `חלון`; r(w)d (93830) `גדה` (`גדת`, never `הגדה`); qnj `חיבק`, sn `נשק`; wt `חבש`, sgnn `משח`; nḥb `רתם`; nḏnḏ (91600) `שאל`; qnd (161520) `כעס`; wꜥr `ברח`, wꜥr (44690) `בורח`; snḏm jb `הנעים את לב`; ꜥrq n nṯr `נשבע לאל`; wꜣḥ X (oath) `יתמיד X!`; jri̯ ꜥnḫ n nb `נשבע שבועת האדון`; mtw=tw in a condition `אם`; smj `הגיד`; wpw,tj `שליח`; nḥm m-ḏi̯ `לקח ממני`; šf,yt (154080) `יראת־כבוד`; qj=k "who you are" `מי אתה`; m-bꜣḥ `לפני`; smꜣm `הרג`, ẖdb `המית`; bw-pwy=f sḏm `לא` + past; ḫr `הרי`, ḫr-jr `והנה`, jstw `ואכן`, in a question `האכן`; jḫ + sḏm=f `אפוא`; ptrj `ראה` / nw `הביט` / gmḥ `הבחין`; psḏ,t `התשיעייה`; qnb,t (161350) `מועצת־השופטים`; ꜥḏꜣ,y `שקר (הוא)!`; Mꜣꜥ,tj `אֱמֶת`, Grg `כָּזָב`; kꜣmn `עיוור`; jr,j-ꜥꜣ (28730) `שוער`; sn ꜥꜣ / šrj `האח הגדול / הקטן`; sbꜣ,yt "punishment" `מוסר`; sḫ,t (141420) `מכה`, wbn `פצע פתוח`; smn (851677) `קבע`; ꜥ,t-n-sbꜣ `בית־ספר`; ꜥḏd (42290) `עלם`; nj~mꜥ rn `מה שם`; hꜣdmw (99680) `הֲדוֹם`; qnj,w (161290) `כיסא`; ẖn,t (123140) `נאד`; sf,t (133420) `סכין`; ḥꜥw (102130) `מקל`; mꜥ~hꜣj,t (73130) `משפחה`; db (178290) `קרן`; bḥs (56890) `עגל`; Pꜣ-jw-n-Jmn `האי־של־אָמוֹן`; Gbtjw `קופטוס`; mnmn,t `מקנה`; mꜥ~ḫꜣ (74240) `כבל`; qꜣ~ḥꜣ (858208) `קולר`; tꜣ~ḫ~bw~sꜣ~tj (173230) `סל`; ḥtp (111300) `סלסילה`; mꜣwḏ `מוט־משא`; bꜣk,w (53890) `מס`; ḥꜣq (101530) `שלל`; ḥn,wt (106350) `גבירה`; mꜣꜥ (66530) `רקה`; dmḏ `סך הכול`; tnr (550245) `עז`; jwi̯≡s-pw nfr `בא הוא, בטוב`; Y~pw `יָפוֹ`, ꜥ~pw~jrʾ `עַפִּירוּ`, mꜥ~jrʾ~y~nꜣ `מַרְיַנּוּ`, Mn-ḫpr-Rꜥ `מֶנְחֶפֶּרַא`, Ḏḥw,ty `גְּ׳חוּתִי`.
   **Rulings (the coordinator):** wpi̯ `פסק בין`, as the corpus (not §18.3's `הכריע`); ḫpš in JP 3,5: settled in item 4. The `ים` gate no longer reads `מבלים`, `כבלים`.
2. **HS1, HS2 (translator 1, merged 2026-12-25).** wpj (45640) between two parties `פסק בין`, of one person `שפט את`; wḏꜥ (52360) `שפט`; qnb,t (161350) `מועצת־השופטים`; sḫn (142520) `התדיין`; mꜣꜥj.ṱ X `האמת עם X`, ꜥḏꜣ,w Y `השקר עם Y`; jꜣw,t "office" (20430) `משרה`, "herd" (35870) `עדר` (the pun: a footnote); 30,yt `השלושים`; wḫꜣ `איגרת`; jw ḥr,j-jb `האי האמצעי`; ḥḏn `התרגז` / `רוגז`; ṯtṯt `התקוטט`; rwj (93540) `הסיר`; ḫꜣꜥ (113560) `הטיל`; ḥwi̯ (854530) "throw" `השליך`, "strike" `הכה`; nḥm (86430), jṯꜣ (33530) `לקח`; ṯꜣy (174260) `נטל`; gꜣ~bwj `קיפח`; qꜣjꜣ `נקלע`; jmw `ספינה`, ꜥḥꜥ,w `אונייה`; ḥkꜣ `קסם`; ḫtm `חותם`; mnš `חרטוש־השם`; ꜥrq (39650) "swear off" `התנזר מן`; nms,t (84460) `נֶמְסֶת`; ḥmt (450114) `נחושת`; mꜥ~ḫꜣ,w (74240) `חבל` (prisoners' `כבלים`); ḥm n X of a body struck `גופו של`; ꜥš sgꜣ~bw ꜥꜣ `צעק צעקה גדולה`; r ḏww ꜥꜣ wr `עד רעה גדולה מאוד`; r pꜣ n,tj X jm `אל המקום אשר X שם`; jri̯.t ḫpr,pl m X `עשתה לה צורה של X`; r-bw~n~rʾ `החוצה`; jri̯ ꜥnḫ n nṯr `נשבע שבועת אל`; r ꜥn `שוב`. Strings and epithets whole: `28-מריבת-חורוס-וסת/project.md`, `## HS1`.
   **Rulings (the coordinator):** Astarte (ꜥsṯrt) `עַשְׁתַּרְת` ★, never the biblical vocalization (a god's name is not assimilated, guidelines §6.4 rule 6; the equation stands in the apparatus); Anat `עֲנָת`. The gates `ים`, `שכב`, `צחק`, `קמח`, `שיטה`, `שלושים` licensed for the plain words of HS.
   **After review 1 (2026-12-25):** ꜥš n X (40890) `קרא ל־` / `אל` (`צעק` is sgb's); dj (177830) `כאן`; mjnꜣ (68400) "so" `כך`; mkj (77020) `נצר`; nkt n (600036) `מעט`; ḫtm of the seal `חותם`; ḫr `והרי`, jstw `ואכן`; jḫ pꜣ n,tj jw=nn r jri̯=f `… נַעֲשֶׂה?` always vocalized; ꜥq,w (41470) `פת` of bread given to eat in a story, `לחם` in a list of provisions and in "there is no bread" (a split by sense: the older corpus has both); wnm,t (46740) `אוכל` (`מזון` is ḏfꜣ's); `בא הוא, בטוב` (the colophon); šrj also `הצעיר`.
3. **WN1, WN2 (translator 2, merged 2026-12-25).** bꜣ~jrʾ (56310) `ספינה`; jmw (25990) `כלי־שיט` (HS `ספינה`, where no bꜣ~jrʾ stands beside it); mnš (71360) `אוניית־משא`; kꜣ~rʾ~j (165030) `סירה`; ḥr,j-mnš (852653) `רב־חובל`; mr,t (72540) `נמל`; wḏj (52300) `שילח` / hꜣb (97580) `שלח`; ṯꜣj (174470) `גנב`; ḫꜣwt (113800) `טירוף`; ꜥḏd-ꜥꜣ (42310) `עלם גדול`; rwj tw (93540) `הסתלק`; smn tw `הישאר`; ḫbr (115700) `חֶבֶר` [cognate, Burchardt 714]; ꜥrt (39570) `עֲלִיָּה` [cognate, Burchardt 279]; mw~ꜥdw (853912) `מוֹעֵד` [equivalent: no dictionary on disk has the equation]; jꜣ~yw~rʾ (21420) `איל` (Burchardt 12, open); msḫ (75630) `כד`; ꜥrf (39490) `צרור`; ḥn (105900) `הפקיד`; ḥḏn (112780) `התרגז`; ḏrjḏrj (185160) `נכרי`; ṯ,t (173890) `עצי־הבנייה`; šꜥd (152600) of trees `כרת`; srpt (139370) `שושן`; šwj.tj (153090) `סוחר`; ꜥr,t-hꜣw (39290) `מגילות־הימים`; mꜥrk (56560) `מתנה`; mnḫ,t (71140) `אומנות`; mšꜥ "journey" (600594) `מסע`; swgꜣ (130800) `שוטה`; ḏdḥ (186320) `כלא`; wr,t (850963) `מושלת`; mtr,t (77700) `עדות`; sf (133390) `רך`; ḫꜣꜥ of the timber `מוטל`, "leave" `עזב`. Strings: `30-מסע-ון-אמון/project.md`.
   **After review 2 (2026-12-25):** jṯꜣ (33530) of a theft `גנב`; mḥr (71790) of words `מכאיב`; ḫpr + infinitive (858535) `החל ל…`; gr after a negation `מצידך`; dj (177830) of the West `שם`.
4. **KD1, KD2, KB (translator 2, merged 2026-12-25).** ḫpš (116430) of the striking arm `כתף` (JP 3,4–3,5 too), ꜥ (34360) `זרוע`: KD2 S8,2 has both; pꜣ wr ẖs ḫr n Ḫt `המושל העלוב, הַצַּר של חַתִּי`, ḫr,w `צַר` ★, ḫft `אויב`; tꜣ-n,t-ḥtr (850297), n,ṯ-ḥtr (79350) `חיל־הרכב`; snn `לוחם־רכב`, kṯn `רַכָּב` ★, qrꜥ,w `נושא־המגן`, wꜥ,w `חייל`, mnfy,t `חיל־רגלים`, šms,w `מלווה`, jwpw,tj `שליח`; ḫrw,y (119910) `מערכה`; sky,w `שורות הקרב`; qn `תקיף`, qn,t `תוקף`; nḫt,w (87620) `ניצחון`; hd (854527) `פשט על`; wꜥwꜥ (44420) `קטל ב־` (shared with Merikare's sqr); ẖdb (124950) `המית`, smꜣ (134370) `הרג`; jnḥ (27710) `הקיף`; bdš (58470) `התמוטט`; gꜣbgꜣb (167090) `תִּלֵּי־גופות`; mšd,t (76620) `מעברה`; ṯs,t (176960) `רכס`; šdi̯ (854561) `חילץ`; mki̯ (77020) `נצר`; wꜥf (44640) `כופף`; ẖkr.w (124740) `עדיי הקרב`; ṯryn (176290) `שריון` [cognate, Burchardt 1162]; whꜣ (48330) `נכשל` / of the enemy `נמלט`; ḥꜣ~p,wt (101370) `מרגל`; smj (134830) `הודעה`; smtj (135940) `חקר`; mhw,t (73130) `משפחה`; ḏꜥm (182710) `אלקטרון`; ḫꜥr (114890) `קצף`; ṯꜣ,tj (856143) `וזיר`; swꜣš (129900) `הוקיר`; bꜣ,w `עוצמה`; "caused that" `נתן ש…` (`נתן ל…` reads "allowed"). (TB 11,10, PI 10, LD 1.15 aligned by the harmonization of 2026-12-25, item 7.) Strings: `31-קרב-קדש/project.md`, tables (a) and (b).
   **After review 2 (2026-12-25):** pḥ (61370) in battle `תקף`; ꜥḥꜣ,wtj (40060) in battle `לוחם` (HS, TF `גבר`); *mḥ* + object `מילא`, *mḥ m* `אחז ב־`; ḏꜥr (854589) `נתן את דעתו על`; smn jb `יהי איתן לבכם`. **A `[…]` of the Kadesh base may mark a numbered passage (§) that this copy never had, not a loss** (KB 3, 9, 13, 14, 19; R10, R11, S1,1, S6,7, S8,5, S8,6, S10,9): §18.1's shares for the Poem and the Bulletin count them as lost words, so they are upper bounds.
5. **HO1, HO2 (translator 3, merged 2026-12-25).** mꜥhꜣjrʾ `מָהִיר` ★ ([equivalent] only: Burchardt 486, 32 does not adduce it); zẖꜣ,w-sḥn `סופר ההוראות`; Mꜥ-pw `מָאפּוּ` (a name; the glosses in the note); sbꜣ,yt `מוסר` of books, `לימוד` of an office; mtr (77640) "instruct" `הדריך`; qꜣj (159670) `אופי` / of a shape `תואר`; stꜣ (148750) `סוללה`; tp,tj (170980) `בכיר` / `ראשון`; sššꜣ `בקי`; ẖr,j-ꜥ (124270) `שוליה`; ꜥwḏꜣjrʾ `עוזר` [cognate, Burchardt 303]; pri̯-ꜥ (60390) `בעל־זרוע`, zꜣw-ꜥ (126470) `חלש־זרוע`; ṯꜣi̯ m "scold" `נזף`; gꜣb (166950) `קיפח`; mn,t (69760) `משל`; mnw `אנדרטה`; ꜥw,tj `תעודה`; wḥꜥ (48760) `פירש` / `התיר`; ḫd of a town `זרם`; my,t (67910) `שביל`, mtn `דרך`, wꜣ,t `אֹרַח`; ḫrw,y `יריב`; tnm `תעה`; mšꜥ (verb) `צעד`; dḫ,wt `סלעים`, ꜥꜣjrʾrw `חצץ`; šꜣdjrtj `מצולה`; ꜥ (34390) `יצול`; nḥb (86150) `עול`; ẖꜥq (122800) `גילח`; tp-rd (171210) `כלל`; ḫpš (116480) `נפחיית־נשק`; jtrw of a road `מיל`; ft (64130) `קָץ` ★, pḥ,wj `קץ`; hꜣn (98810) `נענה`; `קִרְיַת־עֲנָב`, `בֵּית־סוֹפֵר` as written (Burchardt 390, 929 in the notes). A town takes its Hebrew form only when Burchardt has it. **The base's `[…]` between two readings of the same words is no lacuna** (the list: `32-מכתבו-של-חורי/project.md`, `## HO1` 1). Strings: there.
   **After review 3 (2026-12-25):** `mtr r` "instruct about" `הדריך על`; snnj `עבר`; jṯꜣ (33530) of a theft `גנב`; ṯꜣi̯ `נטל` (`אחז` in the idioms of 24.1, 24.8, 28.2); wbd `חרך`; m-mj,tt `כמו כן` (`גם כן` is m-rʾ-ꜥ's); swhꜣ `התהלל`; nni̯ `נלאה`; gꜣw,t-wꜣ,t `המעבר הצר`; Kꜣ-nḫt `השור־החזק`; sḥwj `אסף`; bnd `עטף`; rmn `כתף`; šmm `מדורים` / rʾgꜣtj `תאים`; ꜥnḫ.pl `בהמה דקה` / jꜣw,t `צאן`; ḥsꜣ (109520) `זועף`, of a face and of a lion (KD1 O6, JP); sdbḥ `מצויד`; tnr `עז`. Towns: Ḏꜣ~[m]ꜥ~jrʾ `צְמָר`, Jw~dꜣ~mj~mj `אֲדֻמִּים` (Burchardt 198), Tyre `צוֹר` ★ in every text. The tour's negatives are statements, not questions. **Splits by sense:** ḫꜥm (122780) `קרב` (KD) / `ניגש` (HO1 8.3); sḫsḫ (143040) `נחפז` (DP) / `רץ` (HO1 9.5).
6. **After the last reading of the Hebrew alone (2026-12-25).** mḏḥ (854517) of a ship `חצב` (`פסל` reads "disqualified"); hꜣy (97780) `צהלה` (KD2 S11,1); ḫꜣꜥ (113560) also `הניח`; pḫꜣ (61730) of words `הפריד`; ꜥnꜥn (38290) `סירוב`; nḫt.w (87580) `(לוחמים) חזקים`; ḥtr `צמד` with `(הסוסים)` at its first place in a text (bare: "a couple"); your foes `צָרֶיךָ`, vocalized (`צריך`: "needs").
7. **2026-12-25 harmonization (after Round 13):** the chariot words, one Hebrew per word: tꜣ-n,t-ḥtr (850297) `חיל־הרכב` in every text (TB 11,10, PI 10, LD 1.15: were `אנשי־הצמדים`; the Late Ramesside Letters do not have the word); snn, znn (137560) `לוחם־רכב` (LD 1.15: was `קציני־מרכבה`); wrr.t (47970) `מרכבה` (PI 30, 89: were `רכב`, today "a car"), shared with the loanword mrkbt, which alone is [cognate]; ḥtr `צמד`, kṯn `רַכָּב` ★, unchanged.
   **Kept, by sense:** ꜥq,w (41470) `פת` given to eat / `לחם` as provisions; wꜥwꜥ (44420) `קטל ב־`, shared with Merikare's sqr; jmw (25990) `ספינה` / `כלי־שיט` where bꜣ~jrʾ `ספינה` stands beside it. **The independent reading** of the 59 lines changed after the reviews: HS2 14,7 `הַצָּד` vocalized (bare: "the side"); KD1 O5 `אינו מכיר ארץ כלשהי` (`כל ארץ` was heard "does not know every land").

## 19. Papyrus Ebers, whole (Round 14 run 1, 2026-12-25; fixed by the coordinator before the first line)
Project 33, `33-פפירוס-אברס/`. Everything in this corpus's earlier sections binds it, unless a row here says otherwise. The composed Hebrew (three quarters
of the entries) stands in the tables of `33-…/tables/`; `ebers_tables.py` fills it, `verify` recomputes it. **To change a fixed string, change the table, never a line.**

### 19.1 The text, the keys, the labels
- **Base:** the TLA's records of the papyrus (ed. L. Popko; `sources/AED-TEI/Ebers--pLeipzig/`): 41 records of the text, 6 margin glosses (`nfr`), the calendar on the back; 5 records of page numbers hold no text.
  All 877 recipe numbers of the literature (Eb; with 272bis: 878) are there; the order is the papyrus's (Eb 236–237 stand in the margin after 226).
- **The unit is the sentence of a recipe, not the papyrus line** – a deviation from guidelines §6.1, for a measured reason: 1,781 of the 4,152 sentences (43 %) are copies of 186 strings, which the
  line breaks of the papyrus cut at every possible place; and the literature cites the papyrus by recipe. Labels: `<Eb>.<k>`; `185.g` a margin gloss; `K.<n>` the calendar.
  The papyrus's lines are not lost: `‹29,8›` in the source line marks where column 29, line 8 begins. Neighbouring short instructions are one entry; a sentence of more than 26 words is cut at a clause.
- **Types** (`base.tsv`): T title, L drug list, I instructions (T, L and I come from the tables), R running text (translated by hand).
- **Keys:** EB1 Eb 1–103; EB2 104–187; EB3 188–241; EB4 242–335; EB5 336–436; EB6 437–555; EB7 556–626; EB8 627–704; EB9 705–782; EB10 783–853; EB11 854–856; EB12 857–877 and the calendar.

### 19.2 The rule for names (one rule, before the first line; the same in every copy)
0. A precedent of this corpus wins.
1. A drug gets a Hebrew name where the current edition (SAE, Popko) names it without "(?)": *bj.t* `דבש`, *wꜥn* `ערער`.
2. A transparent compound is translated word by word: *sꜣ-wr* `ההגנה־הגדולה`, *ns-š* `לשון־האגם`, *dr-nkn* `מרחיק־החבלה`.
3. Whatever is opaque or disputed is transcribed, always vocalized (ḥ, ḫ `ח`, ẖ `ח`, ꜥ `ע`, ꜣ `א`, j `אִי`, ṯ `צ׳`, ḏ `ג׳`, q `ק`, k `כ`, t `ת`): *ꜥꜣꜥ* `עָאַע`, *šnf.t* `שֶׁנְפֶת`. The proposed identifications stand in the project's glossary, with their doubt.
4. The same for illnesses. **No modern diagnosis** in a line, a heading, a note or an intro; a note may say that the literature proposes one, once, at the word's first place, only from a source on disk.

### 19.3 Key terms
| Egyptian | Hebrew | Note |
|---|---|---|
| *s* | `איש` | with *s.t* `אישה`; *rmṯ* `אדם` |
| *ẖ.t* / *ḥꜥ.w* / *jwf* / *ꜥ.t* | `בטן` / `גוף` / `בשר` / `איבר` | *ḥꜥ.w* that grows in a wound or a gum: `בשר`; *ẖr.j-ẖ.t* `תחתית הבטן`; *kns* `שיפולי הבטן` |
| *mt.w* | `גידים` | one word for every *mt* (vessel, sinew, muscle: the papyrus has one word); *mt* "suppository" (77320) `פתילה` |
| *jb* / *ḥꜣ.tj* / *rʾ-jb* | `לב` / `לבב` / `פי־הלב` | §5; *rʾ-jb* is not decided as "stomach" |
| *pḥ.wyt* / *pḥ.wj* | `פי־הטבעת` / `אחוריים` | the `טבעת` gate is licensed for it |
| *mjs.t, zmꜣ, nnšm, špt.yt* | `כבד, ריאות, טחול, שלפוחית השתן` | |
| *dp, ḏꜣḏꜣ* / *mꜣꜥ* / *smꜣ* | `ראש` / `רקה` / `צד הראש` | |
| *šnb.t* / *mnḏ* / *qꜣb.t* | `חזה` / `שד` / `חיק` | |
| *jd.t* / *kꜣ.t* / *šd* | `רחם` / `ערווה` / `פּוֹת` ★ | plain words, as in §18.3; *jwf=s* `בשרה` where a drug is poured |
| *mḥr* / *mḥr.t* / *ḫꜣ.yt* / *mn.t* / *mn* (vb.) | `כאב` / `חולי` / `מחלה` / `מכאוב` / `סבל מ־` | |
| *wḫd.w* / *ꜥꜣꜥ* / *wḥꜣ.w* / *st.t* | `וֶחֶדוּ` ★ / `עָאַע` ★ / `וֶחָאוּ` ★ / `סֶתֶת` ★ | *wḫd.w* takes a plural or masculine verb |
| *ꜥꜣ.t* / *ḥnḥn.t* / *šf.wt* | `גידול` / `תפיחה` / `נפיחות` | |
| *ry.t* / *sṯꜣ* / *snf* | `מוגלה` / `נֶזֶל` / `דם` | *ry.t* "ink" `דיו` |
| *wbn.w* / *wbd.t* | `פצע` / `כוויה` | |
| *tꜣ.w* / *srf* / *srf.t* / *šmm.t* | `חום` / `חום` / `התחממות` / `להט` | |
| *šnꜥ* | `חסימה` | |
| *s.t-ꜥ nṯr, nṯr.t, mwt, mwt.t* | `פעולת אל, אֵלָה, מת, מתה` | never `נגע` (Leviticus 13); BR1 stands |
| *ḥkꜣ.w* / *rʾ* / *šn.t* | `קסמים` / `לחש` / `הלחש` | |
| *dr* / *srwjj* / *šdi̯* / *ḫsf* / *smꜣ* / *smꜣm* | `הרחיק` / `סילק` / `הוציא` / `הדף` / `הרג` / `המית` | |
| *srwḫ* / *ssnb* / *snb* / *snḏm* / *nḏm* | `טיפל ב־` / `הבריא` (tr.) / `הבריא` / `הנעים`, in a title `שינעם ל…` / `נָעֵם, ינעם לו` | |
| *sqbb* / *smn* / *srwd* / *sgnn* / *wḥꜥ* | `צינן` / `ייצב` / `חיזק` / `ריכך` / `התיר` | |
| *wt* / *sṯꜣm* / *gs* / *wrḥ* / *ḏi̯, rḏi̯* | `חבש` / `עטף` / `סך` / `משח` / `שׂם` | *rḏi̯* + verb `הביא לכך ש־`, `נתן ל־`, `הניח ל־` |
| *mꜣꜣ* "sight" (66280) | `הראייה` | deviation from `חזה` (the verb stays `חזה`): the noun of the eye's power |
| *swn.w* / *wꜥb-Sḫm.t* / *zꜣ.w* | `רופא` / `כוהן סֶחְמֶת` / `לוחש־מגן` | |
| *šsꜣ.w* | `בקיאות ב־` | the heading of the diagnostic cases; HS1 6,14 |

### 19.4 Fixed strings
- **Tables:** titles and instructions `strings.tsv`, drugs `drugs.tsv`. Frames: *k.t* `עוד אחת:` (never `אחרת`), *k.t n.t X* `עוד אחת, ל…:`, *ḥꜣ.t-ꜥ-m* `ראשית`, *šs-mꜣꜥ* `בדוק באמת.`, *jri̯ m jḫ.t wꜥ.t* `לעשות לדבר אחד.`, *wt ḥr=s* `לחבוש מעל זה.`, *… jn s* `האיש ישתה / יאכל.`; the instructions are Hebrew infinitives, because the Egyptian forms are impersonal passives ("be it ground").
- **Measures:** `1/8` (*rʾ-8*) is a part of a *dja*; a bare fraction of the papyrus (1/16, 1/32, 1/64) is a part of the oipe and gets `(איפה)`; *ḥsb* `רבע`, *gs* `חצי`; a bare number counts parts or portions.
- **The cases** (188–207, 857–877; drafts, the translator fixes them at the first copy, then letter for letter):
  *jr ḫꜣi̯=k s ḥr mn X* `אם תבדוק איש הסובל מ־X`; *… ẖr šnꜥ …* `אם תבדוק איש אשר תחת חסימה …`; *jr wpi̯=k X* `אם תבחין ב־X`; *gmm=k* `ותמצא`; *ḏd.ḫr=k r=f* `תאמר עליו:`, *r=s* `תאמר על כך:` (the feminine is neuter); *ḏd.jn=k r=s* `אז תאמר על כך:`;
  *jri̯.ḫr=k n=f* `תעשה לו`; *jri̯.jn=k* `אז תעשה`; *mḥr jri̯.y=j* `כאב אשר אעשה בו.`; *mḥr jri̯.y=j m ḏw-ꜥ* `כאב אשר אעשה בו במעשה־סכין.`; *mḥr ꜥḥꜣ=j ḥnꜥ* `כאב אשר אֵלָחֵם בו.`; *jri̯ mꜣꜣ=k* `עשה, ותחזה!`; *jw ḏd=tw r=f* `אומרים עליו:`.
- **Incantations:** *ḏd-mdw ḥr X* `דברים לאמר על X`; *ḏd-mdw sp 4* `דברים לאמר ארבע פעמים`; *ḥmw.t-rʾ* `וכן הלאה`; *ṯs-pẖr* `ולהפך`; the list of attackers one string in its copies.
- **The treatise:** *jw mt.w N n/m X* `N גידים ל־X / ב־X`; *jr X … Y pw* `אשר ל־"X …": …`; *ky-ḏd* `נוסח אחר:`.

### 19.5 Reserved and gated (added; `EBERS` in `egypt_tools.py`)
Never in an Ebers line, a heading, an intro (a note may name them to compare): Leviticus 13–15's words (`צרעת`, `נגע`, `שאת`, `ספחת`, `בהרת`, `שחין`, `מכווה`, `נתק`, `בוהק`, `זוב`, `נידה`, `קרחת`), Deuteronomy 28's (`שחפת`, `קדחת`, `דלקת`, `שידפון`, `ירקון`, `עפולים`), `מגפה`, `מכות`, `קללה`, `כפר`; modern diagnoses and medical terms (`זיהום`, `סוכרת`, `אסתמה`, `סרטן`, `אבחנה`, `תסמין` …). `טמא` only for *ꜥmꜥm*.
**Always vocalized:** `בַּטַּל` / `טַל` ("null"), `חֵלֶב` (*ꜥd*; "milk"), `שֵׁכָר` ("wages"), `שֵׂיבָה` ("return"), `לִכְחֹל` ("to the blue"), `סֶתֶת`, `עָאַע`, every transcribed name.
**Licensed:** `איפה` for the bare fractions; `פי־הטבעת`; `נתר` *ntr*; `חתם` in `אבן־חֶתֶם`; `טבעת` never elsewhere.

### 19.6 Proposals merged (filled by the coordinator after each translator)
1. **EB1–EB3 (translator 1, merged 2026-12-25; the full lists: `33-…/proposals-EB1.md` … `EB3.md`, binding).** The case frames of EB3 hold for EB12 letter for letter (`אם תבדוק איש הסובל מ־X,`; `ותמצא`; `תאמר על כך:`; `X הוא.`; `מרשמים עזים`; `אשר טרם נקשר(ה)`; `גש אליו!` / `אל תנטוש אותו!`).
   *ṯs-pẖr* `ולהפך`; *bjn* `רע` beside *ḏw* `מזיק` (*ḏw* alone `רע`); *sfḫ* (133780) `שחרר`, *wḥꜥ* (48760) `התיר`; *ꜣḫ* (253) `כוח מועיל`; the attackers' list one string; the margin gloss *nfr* `טוב.`; *ḫsd* (121080) `חָסָד` (`חֶסֶד` reads "grace"); *tꜣ* (854574) `חַם`; Eb 102 = Eb 296.
   **Rulings (the coordinator):** *spḫꜣ* (of the belly, of the body) `לניקוי` (`שחרר` is *sfḫ*'s, `פתח` *pḫꜣ*'s): in the tables; the `טבעת` and `חם` gates licensed for *pḥ.t*, *tꜣ*.
2. **EB4–EB10 (translator 2, merged 2026-12-25; the full list: `33-…/proposals-EB4-EB10.md`, binding).** `עשה, ותחזה!`; *dr X pw* `זוהי הרחקת X.`; *tm rḏi̯ … pw* `זהו לבלי לתת ל־…`; *jr-m-ḫt sḏm.ḫr=k* `אחרי כן ת…`, *jr m-ḫt sḏm=f* `לאחר ש…`; *jr gr.t* `ואם`; *jw gr.t* `וכן`; *jr ḏd=f X … pw* `אם יאמר "X": יחיה / ימות הוא.`; *ṯs* (176810) `חוליה`; *whn* of a swelling `התפורר`; *šꜣ* (151110) `בִּיצָּה` ★ ("marsh"; bare: "egg"), so *mw n.w zš* `מי בִּיצָּה`.
   **Rulings (the coordinator):** *r nḏm=f ḥr-ꜥ.wj* `עד שינעם לו מיד` everywhere (102.8, 296.11 too); *ꜥꜣg.t / ꜥꜣg.yt* (35500) `עָאגִית`; **homonyms** in the drug table are told apart by lemma id (`phrase#id` in `drugs.tsv`): *sw.t* the sedge (129610) `סוּת` / the wheat (129420) `חיטה`; *bj.t* the flat bread (54150) `פת־בִּית` / honey; *stj* "scent" `ריחני` / ochre; *mny.t* dove `יונה`, swallow `סנונית` / root `שורש`; *ḥmꜣ.yt* salt / a plant.
3. **EB11, EB12 (translator 3, merged 2026-12-25; the full lists: `33-…/proposals-EB11.md`, `proposals-EB12.md`, binding).** The definition: a noun `אשר ל"X": Y הוא.`, a clause `אשר ל"X": זהו ש…`; `נוסח אחר:`; `הם הנותנים`; `X הוא העושה זאת`; *mkḥꜣ* `עורף`, *šr.t* `חוטם`; *rwḏ* of flesh `מוצק`; *ḏw-ꜥ* `מעשה־סכין`; *ḥmm* `חֶמֶם`; *pr.t-Spd.t* `יציאת סוֹפְּדֶת`.
   **Rulings (the coordinator):** *hbhb wḫd.w* `רמיסת הוֶחֶדוּ` (AM 8.15 `תרמס`; "drive out" by the TLA's gloss); *ẖr* "as a result of" (850794) `בשל`; the clause *ꜥm jb=f pw* `זהו שנבלע לבו`.
4. **The fixed strings (reviewer R0a, merged 2026-12-25; `33-…/review-strings.md`).** *wšš, wsš.t* `הפריש, הפרשה` / *fgn* `השתין, השתנה`; *n sḏm.n=f* `אינו (יכול)`; *swš* `*פקעת*`; *nḫt.t* `נוקשות` / *snḫt.w* `התקשות`; *gs.w* `משחה לסוך בה` / *wrḥ.t* `משחה` / *nwd.t* `מרקחת`; *qn.t* `שמנונית`; *pds.t* = *pss.t* `גבשושית`; *šbi̯* `מהל` / *ꜣbḫ* `מזג`; *gꜣi̯* `טבל`; *qꜣꜥ* `פלט`; *ꜥrf* `צרר`; *ḥꜣ.w-jḫ.t* `עודף־הדברים`; *sḏ.t* (150140) `כוויית־אש`; *jwḥ* `מורטב`; *ẖr* "as a result of" `בשל`; "over four days, mornings" `במשך ארבעה …`.
   **Always vocalized, too:** `שַׁד`, `לִבְלִילָה`, `הַלְבָּנוֹת`, `לַבֶּרֶךְ`, `הַשּׁוֹק`, `בַּדּוּד`. **Never:** `לפי־הלב`, `על פי הנזל` ("according to"), `לצינון` ("for a cold"; `לְצַנֵּן`).
   **Rulings (the coordinator):** *sꜣḥ* `אצבע רגל` (`בוהן` is one toe); two pairs of synonyms share one Hebrew word, since Hebrew has no second plain one: *snwḫ / wbd* `שרף`, *nqr / sꜣr* `ניפה`.
5. **The drugs (reviewer R0b, merged 2026-12-25; `33-…/review-drugs.md`; the glossary of all 559 nouns, with the edition's proposal and the doubt: `33-…/tables/names.tsv`).** *kꜣp* `רצועה` / *ftt* `סיב`; *pꜣq.yt* `חרס`, of a tortoise `שריון`; *ꜥmm* `עֶמֶם`; *jf.t* = *tbn* `מוח־עצם`; *dgm* `קיקיון`, *kꜣkꜣ* `כֶּאכֶּא`; *nr.t* `נשר`; *ntr* (a plant) `צמח־נֶתֶר`; *kꜣ.w* (sycomore figs, unripe) `פגי־שקמה` (IP 5,2); *ꜥmꜥꜥ* `גרעין` (of grain), of a date `גלעין`, *jny.t* `גרעין`; a transcribed noun in ־ת takes a feminine adjective.
   **Rulings (the coordinator):** a compound that is understood is translated even where the edition identifies the plant (*pr.t-šnj* `פרי־שיער`; the identification stands in the glossary); *mrḥ.t ḥḏ.t* `שומן לבן` (*mrḥ.t* is oil and fat alike); *bj.t n.t ḫpr.j* `דבש של "נהיה"`; `עופות` without "?" (41 copies: the mark concerns one sign).
   **Always vocalized, too:** `אִנְסֶת`, `לְבֵנָה`, `הַלְּשַׁד`, every transcribed name in every list; *w* before *t* is written `ו` + segol (`מוּאֶת`, `חֶמְוֶת`, `חֶרְוֶת`: bare or with *u* they read "death", "mother-in-law", "freedom").
6. **EB1–EB3 reviewed (reviewer R1, merged 2026-12-25; `33-…/review-EB1-EB3.md`).** *ṯs* (176800) `נקשר` (never `התקשר`: "phoned"); *ḏdb* (186170) `*עקץ*`; *ḥns, ḥws* (400975) `צר`; *nwḏ.t* (81590) `מרקחת`; *nḥꜣ* (85980) `*מרירות*`; *ḥwrw* `שפל`; *šmꜣ* (854558) `משונה`; *wn.w* `עוּבָּר` ★; *jr.w* `מראה`; *jꜣb.t* (23990) `מלכודת?`; *sp* (132480) "case" `מקרה`; a clause + *pw* `זהו ש…`; `מעל פי־לבו`, `על גבי פי־לבו` (never `על פי־לבו`).
   **Rulings (the coordinator):** *dšr.w* (180900, a product of milling) `דֶּשְׁרוּ` / *dšr* (180740) `דֶּשֶׁר`; 102.1 = 296.2 keep `תחתיה` for *ẖr=s* (`בשלה` reads "ripe").
7. **EB4–EB10 reviewed (reviewer R2, merged 2026-12-25; `33-…/review-EB4-EB10.md`; it overrules the older words of `proposals-EB4-EB10.md`).** *wšꜥ* `כרסם`; *wꜣm* `*באש*`; *stf* `הגיר`; *ꜥwꜣ* `מותסס`; *wrḥ.t* `משחה`; *nꜥg.w* `מרוסק`; *kꜣp.t* `סם־עָשָׁן`, *kꜣp* (163310) `אפף בעשן`; *sšm* (144990) `הנהגה` [2026-12-26 harmonization, item 11: a written instruction is `הוראה`]; *dbn* `הקיף`; *sqb.w* `הצננה`; *qnj* `שמנוני`; *rwj* `סר`.
   **Always vocalized, too:** `הַשַּׁד`, `בְּנֵךְ` (to a mother), `אֵל־הַשַּׁחַר`, `שׁוֹק`, `פִּיהָ`. **Never:** `לעיסה` ("into a paste": `עיסה`), `זהו צינון`, `עישון`.
8. **EB11, EB12 reviewed (reviewer R3, merged 2026-12-25; `33-…/review-EB11-EB12.md`; it overrules the older words of `proposals-EB11.md`, `-EB12.md`).** *ḏw-ꜥ* `מעשה־סכין` / *ds* (180620) `סכין` / *ḏw* `להב`; *wp.t* `קדקוד`; *šꜥ.t* (152300) `טֶבַח` ★; *mn* (69590) `קבוע`; *jmj=f* `אל`; *wjꜣwy.t* (44090) `זקנה`; *stj* (854553) `*נשפך*`; *ṯhn* (176560) `*נגע*`; *zmꜣ.w* (134680) `התחברות`; *nhd* `רטט`; *ẖr.j n ẖ.t* `תחתית הבטן`; a verb that is not understood `…?`; the calendar's dot `*כנ״ל*` (the scribe wrote it: no `( )`).
   **Always vocalized:** `מִידֵי` (*m-ꜥ*; bare, "every, too much").
9. **The last reading of the Hebrew, reader 1 (EB1–EB5 and the tables they share with EB6–EB12; merged 2026-12-25; every row: `33-…/review-last-reading-1.md`).** *srf.t* `התחממות` ("bad cosiness"); `הונעם` is no longer used: `עד שינעם לו מיד`, `שינעם ל…` in titles; *sḫpr / ḫpr* "come to be" `להיווצר` in titles; *šs-mꜣꜥ* `בָּדוּק באמת`; *jm,j n* `תוכו של`; *ꜥqꜣ* (of urine) `תיקון`; *ḥdb.w* `עיכובים`; *sp, spp* "rest" `שארית`; *wr-mꜣ.w* `גדול־הרואים` (WE, NU7); *ꜥꜣm.w* `עַאמוּ` (SI, MR); "bandage X on it" `לחבוש את X מעל זה`.
   **Ruling (the coordinator):** 369.2 *šn.t=s* `לאחר *שכאבה* (העין)`, after the current edition: there is no spell in the recipe.
   **Always vocalized, too:** `רֵיאוֹת` with a prefix (`ברֵיאוֹת`: "health"), `מֵי` before a noun ("who"), `מֵימִי`, `הוּתַּר`, `חֳלִי` before a noun, `אוֹכֵל־הדם`, `יָדִי`, `הֲרָמוֹת`.
10. **The last reading of the Hebrew, reader 2 (EB6–EB12; merged 2026-12-25; `33-…/review-last-reading-2.md`).** *sš* (144320) "spread" `התפשט` (205.8 `התפרש`); *ḫm* `יבש כאבק`; *ḏꜥr* `נחקר`; *šmꜣ* of the ear `*משונה*`; *nwd.w-šps.w* `מרקחת נכבדה`; *swꜣḏ* `לרענן`, *sꜥnḫ* `להחיות` (as verbs, in titles); *sḫpr* `יצר`; *jrr.t r=s* `הנעשה נגד זאת`; *ẖr* + a thing `בשל`; *mw.t-rmṯ* `שליה` (the edition leaves "or womb" open: a footnote at 789.1).
   **Always vocalized, too:** `כְּעוֹר`, `כְּשַׁד`, `הַגָּדָה` (*wḏb*), `כָּבֵד` (the liver), `הָאוֹכֵל`, `בְּיָדִי`, `הֱיֵה`, `עוֹקֵץ`. **All the misheard words of the reviews are traps in `egypt_tools.py`** (TRAPS, scope EBERS); on their first run they found three more places that every reader had passed (198.2, 422.2, 855.88).
11. **2026-12-26 harmonization (after Round 14):** (`../reports/round-14/harmonization-batch-E.md`: the lines, the counts, the reasons.) Binding for the later texts:
   *kꜣ.w* (163060) `פגי־שקמה` in every text (SS 49, LO2 T2,3: were `פירות־שקמה`); *mt* (77310) `גיד` in every text (UN5 232.1 `*גיד*?`, HR2 L4 `גידיך`: were `עורק`); the tree *jmꜣ* (24810) `עץ־אִיאָם` in every text (NU3 68.10, NU4 82.6: were `השיזף`, which is *nbs*'s; NU9 151.2,14: was `עץ־אִימָא`, "mother's tree"); the town *Jmꜣw* keeps `אִימָאוּ`.
   *sšm* (144990), two senses: an instruction that is written or carried out `הוראה` (NU9 144.48 had it; now BR4 26,6, BR5 28,19, BR6 29,16, EB10 853.2, and IP 6,11, the House of Thirty's), the conduct or guidance of a man or a land `הנהגה` (PH, NH, HK, HO1; now IP 15,1). `נוהל` is no longer used; `לפי ההנהגה הזאת` is heard as "according to this leadership".
   Kept: *mꜣꜣ* the noun `הראייה`, *tꜣwr* `קנה־תֶּוֶר` / `הקנים` (BA 92), *bꜣq* `שמן־בָּאק` / the tree `עצי־השמן`.
   **The reader of the last-changed lines of Ebers** changed three: 201.2 `אשר אתה תשבור אותה` (bare `תשבור`: "which she will break"), 462.3 `תשים על זה` (*r=s*), 599.3 `(מקום) פעולת כל דבר` (a genitive, as in 131.8).
