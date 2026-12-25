# Project 18: The Admonitions of Ipuwer (`דברי איפואר`)

## Scope (Round 10 run 3, 2026-12-21)
The whole recto of pLeiden I 344 (KEY IP, 225 lines; the beginning and the end are lost): the laments of the world
upside down, with their refrains, the call to destroy the enemies of the residence, the "remember" stanzas, and the
reproach to the creator ("where is he today? is he asleep?"). Middle Egyptian, composed c. 1800–1650 BCE; the manuscript
19th dynasty.

## Base text
AED-TEI (TLA 2018, CC BY-SA 4.0). Labels: `../renderings.md` §15.1. Gardiner 1909 (public domain) is the classic
edition; not downloaded (the TLA follows it and Enmarch 2005).

## What to look for (check the transliteration)
- The refrains (jw ms, m=tn, sḫꜣ, ḥwj …), the reversal of the social order, the river of blood, the creator as a
  shepherd who did not see, the "sleeping" god.
- Bible: Lam 1–5, Isa 24, Ps 44:24, Ps 74, Ezek 34 (the shepherd), Hab 1:2–4; the "Exodus plagues" reading
  (Velikovsky and his followers) is recorded only as a rejected reading (the survey's rule).

## IP 1,1–17,3 (Round 10 run 3, translator 3, 2026-12-21)

### Scope
All 225 base lines of pLeiden I 344 recto (`1,1`–`17,3`; `2,1-2` and `8,13-14` are the base's interlinear labels – the
tool gives no `b` label here: the "repeated" label of the brief does not occur in this base). Preservation: 1,1–1,12 broken
at the right; 2,1–13,14 nearly whole; 14,6–17,3 heavily broken (14,7–14,8, 15,7–15,9, 16,4–16,9 wholly lost: `> […]`).
The text: a lament on Egypt turned upside down (social reversal, civil war, plundered tombs, the king removed, foreigners in
the Delta), built on five refrains, with the reproach to the creator (11,11–13,8) and the frame "what Ipuwer said when he
answered the Majesty of the Lord of All" (15,13; 16,10–16,11).

### Sources consulted
The base (AED-TEI through `egypt_tools.py data IP`); the TLA translation (`tr IP`, an English rendering close to Enmarch
2005/2008), read only after each section was drafted. From memory (not quoted verbatim): Lichtheim, *AEL* I; Enmarch,
*A World Upturned* (2008); Gardiner 1909 (the classic edition, not in the folder). The corpus: NF, BA, PE, MR (lexmap).

### Decisions
**The refrains (every copy read first, then fixed and copied byte for byte; `verify` reports 0 repeated-line differences):**
| Egyptian | Copies | Hebrew |
|---|---|---|
| *jw ms* (tla21881 + tla74800) | 63 in 52 lines, 1,9–10,11; *nn ms* / *n ms* 3 (2,8; 3,2; 3,6); *ms* alone 3,5, 6,10, 10,7 | `אכן,` + the clause (BA ms `אכן`); *nn ms* `אכן, אין`; split *jw* / *ms* (3,4/3,5): written in the line of *ms* |
| *m=tn (js)* (tla64440) | 52 in 36 lines, 7,1–9,7 (and 11,12; 12,5; 8,14 restored) | `הנה,` (corpus *m=k* `הנה`; *js* not rendered); *m=k* (2,12; 10,2; 12,13) the same |
| *ḥꜣ r=f* (tla100160 + tla28170) | 5,14; 6,5 (*ḥꜣ* alone 3,3; 12,2; 13,5) | `הלוואי אפוא` (*ḥꜣ* alone `הלוואי`) |
| *ḥḏi̯ ḫft.jw n.w ẖnw pf šps* (+ a varying epithet) | 6 (10,6–10,11; 10,7–10,9 restored, 10,9/10,10 split) | `החריבו את אויבי הבירה הנהדרת ההיא` + `פיקחית־המועצה` / `רבת־החוקים` / `רבת־הלשכות` |
| *sḫꜣ* (imperative, tla141620) | 8 in 7 lines, 10,12–11,6 | `זכרו את` + the verbal noun |
| *jw jr=f ḥmw nfr* (tla28170 + tla104600 + tla854519) | 10 in 9 lines, 13,9–14,5 | `אך טוב אפוא, (כאשר)` (BA ḥm `אך`); split *jw jr=f* / *ḥmw nfr* (13,10/13,11): written whole in 13,11 |

Long repeated passages, copied: 1,9 = 2,2 (`אכן, הפנים חוורות`); 4,3 = 5,6 (children dashed against walls); 4,4 = 6,14
(the embalmers' secrets); 4,5 = 5,12–5,13 (`אלה – אבדו, אשר נראו אתמול [2026-12-22 harmonization, renderings §15.6.8: `אשר נחזו אתמול`]; הארץ נשארה לחולשתה כקטיפת הפשתן`); 5,12 = 13,5
(`נוטלים את אשר עליו, משמחים אותו בחבטות המקל, הומת הוא שלא כדין`); 6,9 = 10,3 (`"אני יורד, ומביאים לי"`); 12,10 ≈ 16,14
(`נחרכים הפסלים … נהרסים`).

**The chaos words (NF §14.5.5 and the corpus bind; one Hebrew per lemma):** ḥḏi̯ (tla112660) `חרב` (NF 24 `נחרבה`; the
noun ḥḏ tla112400 `חורבן`; imperative `החריבו`; the TLA's "fehlen" sense kept as `חרב` so the refrain is heard); ẖnnw
`מהומה` (§14.3); shꜣ / swhꜣ (tla140010) `מבוכה` (NF); ḥꜣꜥ.yt (tla101000) `התקוממות` (`מהומה` is ẖnnw's); ꜣq `אבד`, ꜣqw
`אבדון`; ḫbꜣ `נותץ` (PE); jsf.t `עוול`, ꜥḏꜣ `שקר`, grg (tla168040) `כזב`; ḫrwy `צר`, ḫftj `אויב`; šwꜣw `רש`; ḥwrw `חלש`;
nḏs `האיש הפשוט`; jwtj `חסר־כל`, n.tj-wn `בעל־היש`, jwtj-n=f `אשר־אין־לו`; ꜥḥꜥw `עושר`; špss `יקרות`; šps.w `אציל`, šps.t
`אצילה`; gꜣw (tla166220) `מחסור`, gꜣw.t (tla166250) `מצוקה`; mꜣjr `מסכנות` (BA), mꜣjr (tla67170) `מסכן`; nḫ.wt `קובלנה` (BA),
jm `נאק` (AN), jnd `יגון`, jrtjw `אבל` (KP), snm `נוגה` (KP); sbj `מרד` (NF); wꜣi̯ r "be about to" `נוטה אל` (NF 62) but
"be far from" `רחוק` (AM; 4,7) – a split by sense.

**New words (no corpus precedent, grepped):** ꜥꜣd (tla35550) `חוור`; msnḥ `התהפך` (AM `הופך`); nḥp (tla86360) `אבניים`;
hbnj (tla98180) `הובנים` [cognate]; ḏbꜣ.t `תבה` (the licence), qrs (tla161980) `ארון`; wtj (tla51020) `חונט`; sštꜣ
(tla145700) `רז` / štꜣw (tla158120) `סוד`; sḥꜣi̯ (tla140390) `נחשף` / kfꜣ (tla164200) `הופשט`; šdi̯ (tla854561) `הוציא`
("dig" 13,13 `חפר`, by sense); ḥwi̯ (tla854530) `הכה` (5,10; 12,2; 4,9) but `מציף` of the flood (2,3; 10,13), `מוטחים`
(4,3; 5,6), `כבושות` (4,6) – recorded at the lines; mnjw `רועה`, nwi̯ `דאג ל־`, jdr `עדר`; nb-tm `אדון־הכלל` (UN6), Nb-r-ḏr
`אדון הכל` (AM); Ḥw `חו`, Sjꜣ `ההכרה` (UN7, the same lemma as sjꜣ "recognition", 2,14); šꜥ.t `קטל` (NF 63), ẖdb
`המית`, smꜣm `הרג`, sft `שחט`, rḫs `ביתר`, ḥntꜣ `טבח`; ḫnr.t `המתחם־הסגור`; mꜥbꜣy.t `בית־השלשים`; ḥw.t-wr.t
`הבתים־הגדולים` (MR); ḏ.t `צמיתים` (PE); twt `פסל` (`צלם` not needed); qrḥ.t `קֶרְחֶת` (transliterated, always vocalized:
the Hebrew word "baldness"); jtrw `יְאֹר`, snf `דם` (the natural words; the river of blood note); dp.t (tla179040) `אנייה`
(`ספינה` is ꜥḥꜥ); jꜣd.t (tla21160) `פֶּגַע` (not `מגפה` / `נגף`, gated).

**Rejected:** `מכות`, `נגף`, `מגפה`, the plague names, `דבר` "pestilence" (jꜣd.t is `פֶּגַע`); `ענו` for sf (Ps 37:11; `הנוחים`);
`עולל` / `רטש` for the children dashed (Nah 3:10, Ps 137:9; `תינוקות … מוטחים`); `גמא` for rdm.t (Ex 2:3; `רדמת`); `דביר`
for wn.t (`הקודש־הפנימי`); `עקרת הבית` for nb.t-pr (Ps 113:9; `גבירת־הבית`); `מעולם` for n pꜣ (the IP gate blocks it: `לא
… מימיו`); `אדמה` (gated; `פקעות־הצ׳ופה` for wꜥḥ).

### Open decisions for the user
1. *ḥwi̯* (tla854530) has four Hebrew renderings by sense (`הכה`, `מציף`, `מוטחים`, `כבושות`): unify on `הכה` (Lichtheim
   "dashed", "beaten path" read it so), or keep the split?
2. *ḥḏi̯* `חרב` also where the TLA has "fehlen" (3,8 "gold is lacking" `חרב הזהב`): keep the one root (it lets the refrain
   "החריבו" be heard), or `אזל` there?
3. The addressee of 15,13 ff. ("the Majesty of the Lord of All"): the king or the creator? The notes leave it open.

### Progress log
- 2026-12-21: drafted 1,1–17,3 in nine sections, each saved, `fill` + `verify IP` after each (fixes: the false-positive
  formula hit at 2,3 recorded as `[סטייה מן הנוסחה]`; `אדמה`, `עור`, `מעולם`, `חרבה` gate hits rewritten; `לָאֵלִים`, `הָאֵלֶּה`,
  `בתי־הַכָּא` vocalized).
- Pass (a) fidelity: the TLA read after each section; corrected 2,12 (the crocodiles *do not* seize), 2,13 (the fearful does not
  distinguish *it*), 4,3 ("it is finished"), 4,4 / 6,14 ("fall on it"), 5,3–5,4 (Maat "in name only"); `⟨ ⟩` stripped from the
  `>` lines (§2.1).
- Pass (b) consistency: a script counted each refrain in source and Hebrew per line (all differences explained: `הנה` in
  `הנהדרת`, *nn ms*, *jw grt*); renderings unified: dp.t `אנייה`, šꜥ.t `קטל`, ẖdb `המית`, rḫs `ביתר`, šd.yt `בורות` (`תעלה` is
  mr), pr.t `גרעין` (`זרע` is sty.t), ḫnd `פוסע` (`דרך` is dgꜣs), wꜣ.t `אורח` / mtn `דרך`, jtḥ `נמשך`, srwd `ביסוס`, sštꜣ `רז`,
  rwi̯ `חלף` (NF), sḏr `לן` / `ישן`.
- Pass (c) Hebrew: the generated `translation-IP.rtl.md` read; one stray untagged parallel removed (10,5).
- `build IP`; `verify IP --strict`: 0 problems; `check_bible_quotes.py` on the three files: 0 problems (9 quotations corrected
  against the printed verses).

### The text on its own terms
- The world order is social and cosmic at once: the poor rich and the rich poor (2,4–2,5; 7,1–9,7), the river a tomb and the
  tomb a river (2,6–2,7), the red land "throughout the land" (3,1) – one disorder.
- The land "turns like a potter's wheel" (2,8), and Khnum, the potter god, stops shaping children (2,4) and moans (5,6).
- The economy is maat: "good is the king's heart when maat comes to him" (3,12) – taxes, offerings and order are one thing;
  "maat is in the land in name only" (5,3–5,4).
- Burial is the measure of civilisation: the dead thrown in the river (2,6), no cedar from Byblos for mummies (3,6–3,8), the
  pyramid emptied (7,2), the coffinless owning tombs (7,8), statues burned (12,10; 16,14).
- Writing and secret knowledge hold the state: the scribes killed, the registers and laws thrown into the streets (6,5–6,10),
  the secrets of the embalmers and of the kings "exposed" (4,4; 7,4–7,5).
- Silence is order, noise is chaos: "would that mankind ended – then the land would be silent of noise" (5,14–6,1; 12,13).
- Memory as repair: "remember" lists the temple rites (10,12–11,6), against the dangerous "remembering" of spells by the
  crowd (6,7).
- The reproach to the creator: the shepherd of all whose herd is few, who should have seen men's nature "in the first
  generation", who drives away evil and creates it, who sleeps (12,1–12,6), who "has spoken falsehood" (13,2).
- The enemy is within: Nubians, Libyans, Asiatics could be fought, but "every man kills his brother" and the levy has become
  "barbarians" (14,12–15,1).

### Key parallels
- 2,10 "the river is blood, one drinks from it" – Ex 7:20–21 [divergence]: the famous "Exodus" reading (Velikovsky 1952),
  rejected; here the blood of the civil war's dead (2,6), and men *do* drink.
- 12,5 "where is he today? is he asleep?" – Ps 44:24 `עוּרָה לָמָּה תִישַׁן אֲדֹנָי` [equivalent]; Ps 121:4 as the answer.
- 12,1 "the shepherd of all" – Ps 23:1, Ezek 34:2–3 [divergence: the reproach goes to the divine shepherd himself]; 9,2 the
  herd without herdsmen – Ezek 34:5, 1 Kgs 22:17 [equivalent].
- 12,2 "would that he had perceived their nature in the first generation" – Gen 6:5 [divergence].
- 2,8 the potter's wheel – Jer 18:3 `הָאָבְנָיִם` [equivalent/divergence].
- 5,1 the gashed sycomore figs *nqꜥ.wt* – Amos 7:14 `בּוֹלֵס שִׁקְמִים` [equivalent: the same agricultural technique].
- 3,5 *hbnj* = `הָובְנִים` (Ezek 27:15) [cognate: loanword]; 3,7 Byblos `גְּבַל` (Ezek 27:9) and 3,8 Keftiu `כַּפְתּוֹר` (Amos 9:7)
  [cognate: names]; 7,8 *ḏbꜣ.t* `תֵּבָה` [cognate] and *qrs* `אָרוֹן` (Gen 50:26) [equivalent].
- 5,10 "a man strikes his brother of his mother" – Isa 19:2 (the oracle on Egypt) [equivalent].
- 8,6 "eat your goods in joy … god allots it to whom he favours" – Qoh 9:7, 5:18 [equivalent].

### Lines shared with other texts
NF (the lament on the land turned over): ḫrwy "enemy" (NF 44, here 1,5), the land "not hidden", the Asiatics, `האירה הארץ`;
the corpus's 5,12 = 13,5 pattern has no NF copy. No line is copied from another text.

### Proposals for the shared renderings
1. The five IP refrains as fixed above (*jw ms* `אכן,`; *m=tn* `הנה,`; *ḥꜣ r=f* `הלוואי אפוא`; *ḥḏi̯ ḫft.jw n.w ẖnw pf šps*
   `החריבו את אויבי הבירה הנהדרת ההיא`; *sḫꜣ* `זכרו את`; *jw jr=f ḥmw nfr* `אך טוב אפוא, (כאשר)`) – for the verifier.
2. ḥḏi̯ (tla112660) `חרב` / ḥḏ (tla112400) `חורבן` corpus-wide in the chaos texts (NF 24's precedent; MR's `הזיק` stays for
   "harm" – a split by sense for the finalization).
3. ḥꜣꜥ.yt (tla101000) `התקוממות` (SI `מהומה` / UN6 `מבוכה` collide with ẖnnw and shꜣ).
4. sštꜣ (tla145700) `רז` vs štꜣw (tla158120) `סוד`; sḥꜣi̯ (tla140390) `נחשף`; kfꜣ (tla164200) `הופשט`.
5. ꜥꜣd (tla35550) `חוור`; msnḥ (tla75520) `התהפך`; nḥp (tla86360) `אבניים`; hbnj (tla98180) `הובנים` [cognate]; wtj
   (tla51020) `חונט` [equivalent Gen 50:2]; qrs (tla161980) `ארון`; mnjw (tla70310) `רועה`; nwi̯ (tla81230) `דאג ל־`; šꜥ.t
   (tla152300) `קטל`; ẖdb (tla124950) `המית`; rḫs (tla95870) `ביתר`; sft (tla133940) `שחט`; ḥntꜣ (tla107470) `טבח`; dp.t
   (tla179040) `אנייה`; jꜣd.t (tla21160) `פֶּגַע`; ḫnr.t (tla118470) `המתחם־הסגור`; ḏbꜣ.t `תבה` and ḫtm `חתום` used under their
   licences.
6. Splits to review at the finalization: ḥwi̯ (four renderings), wꜣi̯ r (`נוטה אל` / `רחוק`), sḫr (tla142800: `ענייני` /
   `עצה`), šdi̯ (`הוציא` / `חפר`), mr.t (tla72040: 4,13 `אורגים` / 9,5 `משועבדים` [2026-12-22 harmonization, renderings §15.6.8: 9,5 `נתינים`]), sḏr (`לן` / `ישן` / corpus `שכב`).

### Lessons for the guidelines
- A tool gate can block a word that a merged proposal fixed: §14.5.2 fixed n pꜣ `מֵעוֹלָם לֹא` and §14.5.1 exempted `מעולם`,
  but the `עולם` gate still fires in IP (the exemption seems limited to the INSTR keys) – check exemptions per key.
- The `n ḫpr.t` formula fires on the suffix *=n* "we" (2,3 *n rḫ=n ḫpr.t*): the regex should require a word boundary before
  *n* that excludes `=`.
- The `יבשה / חרבה` gate (*šwi̯*) blocks the feminine of `חרב` "be ruined" (10,2): a text whose chaos verb is ḥḏi̯ `חרב`
  needs the gate to tell `חָרְבָה` from `חָרָבָה`.
- Quote verses only after printing them (★): 9 quotations written from memory failed the checker; print first, even for
  short phrases.

## Independent review (Round 10 run 3, reviewer 1): IP

All 225 lines read against the base (the verb form of every line; `tr` after the reading), the brackets checked by script
against the base, the lemma map of IP against the corpus, the notes and the intro scanned for the reserved words.
**61 `>` lines changed**, nearly all brackets; 8 places in the notes.

| Kind | Lines | Old → new (examples) | Reason |
|---|---|---|---|
| brackets: a restored stem bracketed only in part → the whole word | 2,11, 3,7, 4,2, 4,12, 4,14, 5,12, 8,11, 10,5, 10,7, 10,13, 11,11, 11,12, 11,13, 12,6, 12,11, 14,4, 15,3, 16,1, 16,2, 16,11, 16,12, 16,13 | `[המנגנ]ות` → `[המנגנות]`, `ה[חריבו]` → `[החריבו]`, `[גְּבַ]ל` → `[גְּבַל]`, `[ל]אִיפּוּ־וֶר` → `[לאִיפּוּ־וֶר]` | never a bracket inside a Hebrew word (§5.2) |
| brackets: a stem mostly restored but unbracketed | 4,8, 13,11, 14,12 | `הבצות` → `[הבצות]` (*j[dḥ].w*), `[המכמורת]`, `[העַאמוּ]` | the base restores the stem |
| brackets: only a sign or an ending restored → none | 1,4, 1,8, 3,11, 3,12, 4,1, 4,2, 4,3, 4,10, 5,7, 5,9, 6,2, 8,7, 8,9, 8,14, 10,11, 10,12, 11,5, 11,6, 11,7, 11,12, 12,7, 12,8, 12,9, 15,3, 15,6, 15,10, 15,12, 15,13, 16,11, 16,13 | `[ה]בצות` → `הבצות`, `ב[יתור]` → `ביתור`, `א[כן]` → `אכן` | a restored sign or ending takes no bracket |
| brackets on what is not restored | 7,7, 8,2, 9,13, 12,10, 14,5 | `[רכוש]ו`, `ה[מוז]גים`, `[העושים]`, `[הארץ]`, `[נטועים]` → no bracket | `⸢ ⸣` (damaged but read) and `⟨ ⟩` (the editor's supplement) are not restorations |
| `?` of the base carried | 3,8, 4,13, 8,9, 9,14, 12,11, 14,5, 16,13 | `[צבירת]` → `[צבירת]?`, `[דברים]` → `[דברים]?` | the base marks the reading `?` |
| consistency (lemma) | 2,12 | `לא חטפו הם` → `לא לקחו הם` | jṯi̯ (tla33560) is `לקח` (PE, BA, IP 5,9); `חטף` is ḫnp's |
| false echo | 12,14 | `לעשות תשובה` → `להשיב תשובה` | "עשה תשובה" reads as "repent"; wšb stays `תשובה` |

**Notes:** `הכלכלה והצדק אחד` → `הכלכלה והאמת (מאת) אחת הן` (3,12), `על צדקת הבורא` → `על יושרו של הבורא` (12,5), `תשובה
משפטית` → `תשובה בדין` (12,14), `היכל המשפט` / `בתי המשפט` → `היכל הדין` / `בתי הדין` (6,12), `תורת השלטון` → `סדרי השלטון`
(7,4), `בעלי ברית` → `שותפים` (14,14), `הצדקתו של החיבור` → `טעמו של החיבור` (6,5). `הבורא` for Atum-Re in the notes and the
heading "התוכחה לבורא" is the corpus's usage in notes (HC, NU, MT, UN …) and was kept; the intro's rejection of the
"prophecy" and "plagues" readings is the apparatus's (kept).

**Second opinions on the `?` readings** (a `סקירה` bullet in 26 entries: 1,6, 2,12, 3,5, 3,10, 4,3, 4,8, 4,11, 4,12, 5,1, 5,9,
5,11, 5,14, 6,6, 6,7, 7,3, 8,1, 8,10, 9,1, 9,5, 10,1, 11,6, 12,11, 12,14, 13,4, 14,5, 16,13): all kept – each is marked in the
base or doubted by the TLA (Enmarch's English). 6,7 `הזיקו?` rests on the editor's ⟨w⟩; the TLA reads *sḫꜣ* "recall" – noted,
not changed. The other `?` words (≈ 25 single fragments in lacunae) follow the base's marks.

**Checked and kept:** the refrains byte for byte (`verify`: 0 differences, `החריבו את אויבי הבירה הנהדרת ההיא` in 10,6–10,11
with each copy's own brackets); the passive *sḏm=f* / *sḏm.w=f* (5,12, 13,5), *n sḏm.n=f* "cannot" (2,4–2,5, 12,6), *r sḏm.t=f*
(5,11), *kꜣ sḏm=f* (5,3, 12,2, 13,6, 14,13–14), *n sḏm.t=f* → `טרם` (16,1–16,2).

**Left for the lead:** a lost stem with a surviving suffix is written `[…]ו`, `[…]ם`, `[…]כם` (9,8, 9,9, 10,10, 14,6, 14,10,
14,12, 15,4, 15,11, 15,13, and `[…]הן` 8,13-14) – a notation question for the corpus, not changed [2026-12-22 harmonization, renderings §15.6.8: kept: the older corpora's practice]; mꜣꜣ `ראה` here [2026-12-22 harmonization, renderings §15.6.8: now `חזה`] against the
corpus's `חזה` (see BA); ḥḏi̯ `חרב` here against PE's `הזיק` / `הרס` (see PE). `verify IP --strict`: 0 problems;
`check_bible_quotes.py`: 0 problems.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (IP)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1,5 | […] […] ⸢snm⸣ mꜣꜣ z zꜣ =f m ḫrw,y =f s(w)hꜣ | […] […] נוגה. חוזה איש את בנו כצרו. שאגה | `אֹיְבֵי אִישׁ אַנְשֵׁי בֵיתוֹ` (מיכה ז:ו) | equivalent | הבית המתפורר כסימן לעולם שהתהפך; מוטיב משותף לספרות הקינה של המזרח הקדום (וכן נפרתי 44: "אציג לפניך בן כצר"), ולא מקור. |
| 2,6 | ḫt tꜣ snf m s,t nb(.t) ⟨nn⟩ ⟨gꜣ,w⟩ n(,j) mwt wnḫ,yt ḥr ḏd n⟨n⟩ tkn jm =st jw ms mwt.pl ꜥšꜣ qrs m jtwr nw,y | בכל הארץ, דם בכל מקום, אין מחסור במוות; תכריך־החניטה מדבר בלי שיקרבו אליו. אכן, מתים רבים קבורים ביְאֹר; הגאות | בראשית מא:א; שמות ב:ג | cognate | `יְאֹר` – *jtrw*, "הנהר", הוא מקור המלה העברית (מלה שאולה מן המצרית; בראשית מא:א, שמות ב:ג), ונשמר רק למלה זו. |
| 2,8 | jw ms r(m)ṯ.pl mj ⸢gm⸣.w.pl zb,w ḫt tꜣ nn ms ḥḏ ḥbs,w m pꜣ rk jw [ms] tꜣ ḥr msnḥ mj jrr nḥp | אכן, בני האדם כאִיבִּיסִים, זוהמה בכל הארץ; אכן, אין לבן־בגדים בעת הזאת. [אכן], הארץ מתהפכת כמו שעושים האָבְנַיִם; | `עֹשֶׂה מְלָאכָה עַל הָאָבְנָיִם` (ירמיהו יח:ג) | equivalent | `וָאֵרֵד בֵּית הַיּוֹצֵר` …  – אותו כלי, אבניי הקדר, כדימוי; אבל בירמיהו הקדר (האל) מעצב מחדש את הכלי שנפגם, וכאן הארץ עצמה מסתובבת כאופן – תנועה בלי קדר. *nḥp* הוא גם אבני האל חנום (2,4). |
| 2,8 | jw ms r(m)ṯ.pl mj ⸢gm⸣.w.pl zb,w ḫt tꜣ nn ms ḥḏ ḥbs,w m pꜣ rk jw [ms] tꜣ ḥr msnḥ mj jrr nḥp | אכן, בני האדם כאִיבִּיסִים, זוהמה בכל הארץ; אכן, אין לבן־בגדים בעת הזאת. [אכן], הארץ מתהפכת כמו שעושים האָבְנַיִם; | `עֹשֶׂה מְלָאכָה עַל הָאָבְנָיִם` (ירמיהו יח:ג) | divergence |  |
| 2,10 | jw ms jtr,w m snf swrj =tw jm =f nyw =tw m r(m)ṯ.pl jbi̯ =tw mw jw ms sbḫ,t.pl wḫꜣ.w.pl ḏr,jwt.pl ꜣmm | אכן, היאור – דם, ושותים ממנו; נרתעים מבני האדם וצמאים למים. אכן, האכסדרות, העמודים ומחיצות־העץ שרופים; | `וַיֵּהָפְכוּ כָּל הַמַּיִם אֲשֶׁר בַּיְאֹר לְדָם` (שמות ז:כ); `וְלֹא יָכְלוּ מִצְרַיִם לִשְׁתּוֹת מַיִם מִן הַיְאֹר` (שמות ז:כא) | divergence | ו־: המקבילה הנודעת ביותר של "הקריאה היציאתית". אבל ההבדלים מכריעים: כאן "שותים ממנו", ובשמות אין שותים; כאן הדם הוא דם ההרוגים במלחמת האזרחים (2,6: "דם בכל מקום"; 2,6: המתים "קבורים ביאור"), ובשמות זה נס שהאל מחולל. המחקר (גרדינר 1909, ליכטהיים, אנמרץ' 2008) דוחה את זיהוי החיבור עם עשר המכות (וליקובסקי 1952; ממשיכיו): הנושא הוא מוטיב ספרותי של קינה מצרית, והחיבור מוקדם מכל זמן אפשרי של יציאת מצרים. |
| 2,10 | jw ms jtr,w m snf swrj =tw jm =f nyw =tw m r(m)ṯ.pl jbi̯ =tw mw jw ms sbḫ,t.pl wḫꜣ.w.pl ḏr,jwt.pl ꜣmm | אכן, היאור – דם, ושותים ממנו; נרתעים מבני האדם וצמאים למים. אכן, האכסדרות, העמודים ומחיצות־העץ שרופים; | `וַיֵּהָפְכוּ כָּל הַמַּיִם אֲשֶׁר בַּיְאֹר לְדָם` (שמות ז:כ); `וְלֹא יָכְלוּ מִצְרַיִם לִשְׁתּוֹת מַיִם מִן הַיְאֹר` (שמות ז:כא) | equivalent | ב־*snf* / `דָּם` ו־*jtrw* / `יְאֹר` (מלה שאולה): המלים הטבעיות, ולא בחירה מכוונת. |
| 2,14 | m s,t nb.t mdw.pl ⸢rḫ,w-ḫ,t⸣ [wꜥr]? =f […] [jwi̯]? =f n⟨n⟩ ⸢wḏfꜣ⸣ [j]w ms zꜣ-z ⸢nb{.t}⸣ ⸢gꜣ.w⸣ sjꜣ =f ḫpr ms nb,t =f m zꜣ ḥm,t =f | – בכל מקום. דברי היודע־דבר – [ממהר]? הוא […] [בא]? הוא בלי היסוס. אכן, כל בן־איש – חסר הכרתו; ילד גבירתו נהיה לבן שפחתו. | `תַּחַת שָׁלוֹשׁ רָגְזָה אֶרֶץ … תַּחַת עֶבֶד כִּי יִמְלוֹךְ … וְשִׁפְחָה כִּי תִירַשׁ גְּבִרְתָּהּ` (משלי ל:כא-כג) | divergence | אותו עולם הפוך: השפחה במקום הגבירה; במשלי היא "יורשת" את גבירתה, וכאן בן הגבירה יורד למעמד בן השפחה. |
| 3,2 | […] nn ms wn r(m)ṯ.pl m s,t nb(.t) jw ms nbw ḫsbd ḥḏ mfk,t ḥmꜣgꜣ,t ḥsmn jbh,t [ꜥꜣ,t]? =n? | […] אכן, אין בני אדם בכל מקום. אכן, הזהב, הלפיס־לזולי, הכסף, הטורקיז, החֶמָגֶת, האַחְלָמָה, אבן־האִבְּהַת, [אבני־החן]? שלנו | `וְהַטּוּר הַשְּׁלִישִׁי לֶשֶׁם שְׁבוֹ וְאַחְלָמָה` (שמות כח:יט) | equivalent | *ḥsmn* "אמתיסט" הוא כנראה ה`אַחְלָמָה` המקראית (לפי התרגומים הקדומים); אבנים יקרות מאותה רשימה של אוצרות המזרח. הזיהוי משוער, והקשר הוא בעצמים, לא בטקסט. |
| 3,5 | ⸢ms⸣ gmgm hnw.pl n.w hꜣbnj ssnḏm šps{t} swꜣ.tw? =f m ꜣt,wt.⸢pl⸣ […] | אכן, ארגזי ההָבְנִים מנופצים; עץ־הסֶסְנֶגֶ׳ם היקר נגדע? למיטות […] | `קַרְנוֹת שֵׁן וְהָובְנִים (וְהָבְנִים) הֵשִׁיבוּ אֶשְׁכָּרֵךְ` (יחזקאל כז:טו) | cognate | *hbnj* "הובנה" היא המלה שנשאלה לעברית (וליוונית ἔβενος): עץ שחור יקר מארצות הדרום, שבא למצרים מנוביה; ביחזקאל – בין סחורות צור. |
| 3,7 | [Kp]nj mjn pw-trj jri̯.tj =n r ꜥš.w.pl n sꜥḥ.w.pl =n qrs.tw wꜥb[.pl] [m] jn,w =sn sdwḫ.tw | [גְּבַל] היום. מה נעשה לארזים למען חנוטינו? בתוצרתם נקברים הכוהנים־הטהורים, ובשמן | `זִקְנֵי גְבַל וַחֲכָמֶיהָ` (יחזקאל כז:ט) | cognate | *Kbn* היא גבל (ביבלוס) שבחוף הלבנון, נמל העצים של מצרים; השם אחד. |
| 3,7 | [Kp]nj mjn pw-trj jri̯.tj =n r ꜥš.w.pl n sꜥḥ.w.pl =n qrs.tw wꜥb[.pl] [m] jn,w =sn sdwḫ.tw | [גְּבַל] היום. מה נעשה לארזים למען חנוטינו? בתוצרתם נקברים הכוהנים־הטהורים, ובשמן | `אֶרֶז מִלְּבָנוֹן לָקָחוּ` (יחזקאל כז:ה) | equivalent | *ꜥš* / `אֶרֶז` – עץ הלבנון, שמצרים ייבאה לארונות קבורה ולספינות (). |
| 3,8 | ⸢wr.w⸣.pl m sft.pl jr,j r-mn-m Kfꜣt,jw n jy.n =sn ḥḏi̯ nbw qn [wꜣḥ]? ⟨jnr⟩ n{.t} kꜣ,t nb(.t) | (של אלה) נחנטים הגדולים – עד כַּפְתּוֹר. לא באו הם. חרב הזהב; תם [צבירת]? האבן לכל מלאכה; | `וּפְלִשְׁתִּיִּים מִכַּפְתּוֹר` (עמוס ט:ז) | cognate | *Kftjw* היא `כַּפְתּוֹר` (באכדית *Kaptara*): כרתים, או חופי הים התיכון המערבי בכלל; השם אחד. |
| 3,11 | [ḥꜣ]ꜥ,yt ḥḏi̯ ={j} wꜥḥ ḏꜥb,t jrt,jw mꜣꜥ,w nw,t štꜣ,w kꜣ,t.pl ḥmw.pl ḏꜣ[r,t] | ההתקוממות. חרבו פקעות־הצ׳וּפָה, הפחם, צבע־הכחול, עץ־המָאאוּ, עץ־הנוּת, עץ־השְׁטָאוּ?, מעשי בעלי־המלאכה, הפקועות, | `וַיְלַקֵּט מִמֶּנּוּ פַּקֻּעֹת שָׂדֶה` (מלכים ב ד:לט) | equivalent | *ḏꜣr.t* היא הקולוקינת, ה"פקועה" המקראית; צמח מר, ששימש לרפואה. קשר של עצם בלבד. |
| 4,2 | ḥr ḫrw n⟨n⟩ ꜥqꜣ[_] [ḫr]w m rnp,t.pl n.t ḫrw nn pḥ[,wj] [n(,j]) ḫrw jw ms wr šrj ⟨ḥr⟩ mri̯ =j mwt =j ẖrd.pl ktt.y[.pl] | מפני הקול; אין מדייק [בקול] בשנות הקול; אין קץ [ל]קול. אכן, גדול וקטן אומרים: "רוצה אני שאמות!" התינוקות הקטנים | `טוֹב מוֹתִי מֵחַיָּי` (יונה ד:ג); `לָמָּה לֹּא מֵרֶחֶם אָמוּת` (איוב ג:יא) | equivalent | ו־: משאלת המוות של הנואש, מוטיב משותף לספרות הקינה (וכן BA: "המוות לפניי היום"). |
| 4,3 | ḥr tm.w sw r r(ʾ)-ꜥ? ꜥnḫ jw ⟨ms⟩ ms.pl sr.w.pl ḥwi̯.tw r sꜣ,wt.pl ẖrd.pl n.w ⟨nḥ,t⟩ ⟨ḏi̯.tw⟩ ḥr qꜣ~n~[rʾ] | אומרים: "תם הוא!" – על דבר החיים?. אכן, ילדי השרים מוטחים אל הקירות, תינוקות המשאלה מונחים על הגבעה; | `עֹלָלֶיהָ יְרֻטְּשׁוּ בְּרֹאשׁ כָּל חוּצוֹת` (נחום ג:י); `וְנִפֵּץ אֶת עֹלָלַיִךְ אֶל הַסָּלַע` (תהלים קלז:ט) | divergence | וכן : ריטוש התינוקות כאכזריות המלחמה; בתנ"ך זה מעשה האויב (או משאלת נקם), וכאן – ייאוש פנימי של מלחמת אזרחים. התרגום לא שאל את `עוֹלָל` ו`רטש`, כדי שלא לייצר הד. |
| 4,4 | jw ms wn.w m wꜥb,t [ḏi̯.tw] ⸢ḥr⸣ q[ꜣ~n]~rʾ sštꜣ.pl pw n(.w) wt(,j).pl ḥr sḫr{w} ḥr =f jw ms | אכן, אשר היו בבית־הטהרה [מונחים] על הגבעה – זהו: רזי החונטים נופלים עליו. אכן, | `וַיְצַו יוֹסֵף אֶת עֲבָדָיו אֶת הָרֹפְאִים לַחֲנֹט אֶת אָבִיו` (בראשית נ:ב) | equivalent | המלה העברית `חָנַט` משמשת בתנ"ך רק לחניטה המצרית (יעקב ויוסף); *wtj*, "החונט", הוא בעל המקצוע המצרי עצמו. |
| 4,8 | sw ḫꜣs,tj.pl ⸢ḥmu̯.w⸣? ⸢m⸣ kꜣ,t j[dḥ],w jw ms ḏi̯.tw ẖnm.pl ḥr bny,t.pl ḥbs.y⟨.pl⟩ pq,t.pl | אותו. אנשי־הנכר מיומנים? במלאכת [הבצות]. אכן, בני־הבית מושמים אל הרחיים; לובשי המלמל | `קְחִי רֵחַיִם וְטַחֲנִי קָמַח גַּלִּי צַמָּתֵךְ` (ישעיהו מז:ב) | equivalent | בת בבל, הגבירה, יורדת לטחון ברחיים כשפחה; אותו מוטיב של השפלת המעמד העליון. מוטיב משותף, לא מקור. |
| 4,11 | jwhꜣ st ẖr ꜥnḏ,w.pl mḥ ẖr ⸢mw⸣? [n]? rḫ =st qnj,w ḫr wbꜣ{.pl} ḥḏi̯ sw nfr-pw | "העמיסו עליהן כדי־אחסון מלאים במים?!" [אינן]? מכירות את האפריון. והרי המשרת – חרב הוא. אין | `אַפִּרְיוֹן עָשָׂה לוֹ הַמֶּלֶךְ שְׁלֹמֹה` (שיר השירים ג:ט) | equivalent | `אַפִּרְיוֹן` הוא כסא־המשא של המלך; *qnjw* הוא כסא־המשא של האצילים המצרים. מלה טבעית לחפץ, לא הד. |
| 5,1 | pr =f jw r(m)ṯ.pl r ḏd sḏm =sn st ḥḏi̯ ⟨fqꜣ.pl⟩ n-ḥꜣ,w n ẖrd.w.pl nn kꜣ,w nqꜥ,wt […] | ביתו. יאמרו בני האדם כשישמעו זאת: "חרבו העוגות, למכביר?, לתינוקות; אין פגי־שקמה, (אין) שקמים מחורצים […] | `לֹא נָבִיא אָנֹכִי … כִּי בוֹקֵר אָנֹכִי וּבוֹלֵס שִׁקְמִים` (עמוס ז:יד) | equivalent | *nqꜥ.wt*, פרי השקמה ש"חורץ" כדי שיבשיל, הוא בדיוק מלאכתו של עמוס, "בולס שקמים": אותה טכניקה חקלאית מצרית־ארצישראלית. קשר של ממש בעולם החומרי, לא בטקסט. |
| 5,3 | ḥr nḫ,wt jw ms tꜣ,w ⸢ḥr⸣ ḏd j⸢r⸣ ⸢sjꜣ⸣ =j rḫ.n =j nṯr tn(j) kꜣ jri̯.y =j n =f jw ms [mꜣꜥ,t] ⸢ḫt⸣ | בקובלנה. אכן, הרותחים אומרים: "אילו הכרתי – ידעתי היכן האל – אז הייתי עושה לו!" אכן, [האמת] בכל | `מִי יִתֵּן יָדַעְתִּי וְאֶמְצָאֵהוּ אָבוֹא עַד תְּכוּנָתוֹ` (איוב כג:ג) | equivalent | אותה משאלה של המתלונן לדעת את מקום האל; באיוב – כדי להתווכח עמו, וכאן – "כדי לעשות לו" (לעבוד אותו). מוטיב משותף של ספרות הקינה, לא מקור. |
| 5,5 | ꜥwꜣ,y{t} jṯi̯.tw ḫ,t =f nb.t jw ms ꜥw,t nb.t jb.pl =sn rmi̯.w mnmn,t ḥr jm{.t} m-ꜥ sḫr ⸢tꜣ⸣ | והשודד – כל רכושו נלקח. אכן, כל הצאן – לבם בוכה; המקנה נואק בגלל ענייני הארץ. | `מַה נֶּאֶנְחָה בְהֵמָה נָבֹכוּ עֶדְרֵי בָקָר כִּי אֵין מִרְעֶה לָהֶם` (יואל א:יח) | equivalent | הבהמות המתאבלות על חורבן הארץ; מוטיב משותף. |
| 5,10 | […] ḫt tꜣ nḫt ḥr hꜣb n bw-nb.pl ḥwi̯ z sn =f n(,j) mw,t =f jšsj pw jri̯.yt ḏd =j | […] בכל הארץ; החזק שולח אל כל אדם; מכה איש את אחיו בן־אמו. מה הוא הנעשה? אומר אני | `וְסִכְסַכְתִּי מִצְרַיִם בְּמִצְרַיִם וְנִלְחֲמוּ אִישׁ בְּאָחִיו וְאִישׁ בְּרֵעֵהוּ` (ישעיהו יט:ב) | equivalent | משא מצרים של ישעיהו מתאר את מצרים במלחמת אחים – מוטיב "הארץ ההפוכה" המצרי עצמו, בעיני נביא ישראלי. |
| 5,10 | […] ḫt tꜣ nḫt ḥr hꜣb n bw-nb.pl ḥwi̯ z sn =f n(,j) mw,t =f jšsj pw jri̯.yt ḏd =j | […] בכל הארץ; החזק שולח אל כל אדם; מכה איש את אחיו בן־אמו. מה הוא הנעשה? אומר אני | `וְסִכְסַכְתִּי מִצְרַיִם בְּמִצְרַיִם וְנִלְחֲמוּ אִישׁ בְּאָחִיו וְאִישׁ בְּרֵעֵהוּ` (ישעיהו יט:ב) | divergence | אצל ישעיהו האל מסכסך, וכאן אין יד אל נראית. |
| 5,11 | n ꜣq.w jw ms wꜣ,t.pl nw? mtn.pl zꜣw ḥmsi̯ =tw ḥr bꜣ,t.pl r jy.ṱ ḫꜣwj | לאובד. אכן, האורחות מושגחים?, הדרכים שמורות; יושבים בשיחים עד בוא ההולך־בערב, | `בִּימֵי יָעֵל חָדְלוּ אֳרָחוֹת וְהֹלְכֵי נְתִיבוֹת יֵלְכוּ אֳרָחוֹת עֲקַלְקַלּוֹת` (שופטים ה:ו) | equivalent | הדרכים שנעשו מסוכנות בימי אנרכיה; מוטיב משותף. |
| 5,14 | jwi̯{.tj.pl} ḥr swnu̯ nby[_] […] ⸢m-m⸣? ⸢nw⸣? ḥꜣ r =f grḥ pw m r(m)ṯ.pl n⟨n⟩ jwr n⟨n⟩ | ובאו בייסורים; שוחים? […] בתוך? המים?. הלוואי אפוא – חדלון הוא לבני האדם: אין הריון, אין | `יֹאבַד יוֹם אִוָּלֶד בּוֹ וְהַלַּיְלָה אָמַר הֹרָה גָבֶר` (איוב ג:ג) | equivalent | הקללה על ההריון והלידה; כאן המשאלה כללית – שיחדלו בני האדם כולם. מוטיב משותף של ספרות הקינה. |
| 7,5 | sti̯.t mw r tꜣ jṯi̯ n =f nḫt-ꜥ m mꜣjr m =tn šdi̯.w qrḥ,t m tpḥ,t{.pl} =s sḥꜣw.w sštꜣ.pl n(.w) | שפיכת מים (ארצה); תופס לו החזק־בזרוע – במסכנות. הנה, הקֶרְחֶת הוצאה ממאורתה; נחשפו רזי | `כִּי מוֹת נָמוּת וְכַמַּיִם הַנִּגָּרִים אַרְצָה אֲשֶׁר לֹא יֵאָסֵפוּ` (שמואל ב יד:יד) | equivalent | מים שנשפכו ארצה כדימוי לאבדן שאין לו תקנה; מוטיב משותף. |
| 7,8 | tm jri̯ n =f ḏbꜣ,t m nb ḥꜣ,t m =tn nb.w.pl wꜥb,t dr ḥr qꜣ~n~rʾ.pl tm jri̯ n =f qrs m ⟨nb⟩ pr-ḥḏ | אשר לא עשה לו תֵּבָה – בעל אחוזת־קבר. הנה, בעלי בית־הטהרה מורחקים אל הגבעה; אשר לא עשה לו ארון – (בעל) בית־הכסף. | `וַתִּקַּח לוֹ תֵּבַת גֹּמֶא` (שמות ב:ג) | cognate | *ḏbꜣ.t*, "ארון (מתים), קופסה", היא מקור המלה העברית `תֵּבָה` (מלה שאולה), ונשמרה רק לה (כך גם באמנמופה; בראשית ו:יד). |
| 7,8 | tm jri̯ n =f ḏbꜣ,t m nb ḥꜣ,t m =tn nb.w.pl wꜥb,t dr ḥr qꜣ~n~rʾ.pl tm jri̯ n =f qrs m ⟨nb⟩ pr-ḥḏ | אשר לא עשה לו תֵּבָה – בעל אחוזת־קבר. הנה, בעלי בית־הטהרה מורחקים אל הגבעה; אשר לא עשה לו ארון – (בעל) בית־הכסף. | `וַיַּחַנְטוּ אֹתוֹ וַיִּישֶׂם בָּאָרוֹן בְּמִצְרָיִם` (בראשית נ:כו) | equivalent | *qrs*, ארון הקבורה המצרי, כ`אָרוֹן` של יוסף. |
| 7,13 | m =tn jw,tj šw,yt.ṱ =f m nb šw,yt nb.w.pl šw,yt m ⟨wḫ,t⟩ n⟨.t⟩ ḏꜥ.w m =tn ḫm ḏꜣḏꜣ,t m nb bn,t | הנה, אשר לא היה לו צל – בעל צל; בעלי הצל – בחשכת הסערה. הנה, אשר לא ידע כינור – בעל נֵבֶל; | `הוּא הָיָה אֲבִי כָּל תֹּפֵשׂ כִּנּוֹר וְעוּגָב` (בראשית ד:כא) | equivalent | `כִּנּוֹר` ו`נֵבֶל` הם שמות הכלים העבריים הטבעיים לשני סוגי הנבל המצרי; קשר של עצם, לא של טקסט. |
| 8,6 | kꜣ.pl =f snm ḫ,t =k m ꜣw(,t)-jb nn n =k ḥnḥn r =k ꜣḫ,w pw n z wnm kꜣ.pl =f wḏ sw nṯr n | את מזונו. סעד את רכושך ברוחב־לב, אין לך מעצור; מועיל הוא לאיש לאכול את מזונו – האל מצווה אותו לאשר | `לֵךְ אֱכֹל בְּשִׂמְחָה לַחְמֶךָ … כִּי כְבָר רָצָה הָאֱלֹהִים אֶת מַעֲשֶׂיךָ` (קהלת ט:ז); `גַּם כָּל הָאָדָם אֲשֶׁר נָתַן לוֹ הָאֱלֹהִים עֹשֶׁר וּנְכָסִים … לֶאֱכֹל מִמֶּנּוּ … מַתַּת אֱלֹהִים הִיא` (קהלת ה:יח) | equivalent | ו־: האכילה בשמחה כמתנת האל למי שרצה בו – מוטיב משותף לחכמת מצרים (BA, "שירי הנבל") ולקהלת; אין קשר ספרותי ידוע. |
| 9,2 | m jri̯.t n =sn m =tn jꜣw,t{.pl} nb.t nn st r s,t =st mj jdr tnbwẖ{.t} nn mnj,w.pl =f m =tn jḥ.pl m wḏ.yw nn nwy | ממה שנעשה להם. הנה, כל משרה – אין היא במקומה, כעדר תועה שאין לו רועים. הנה, הבקר נודד, אין דואג | `וַתְּפוּצֶינָה מִבְּלִי רֹעֶה` (יחזקאל לד:ה); `כַּצֹּאן אֲשֶׁר אֵין לָהֶם רֹעֶה` (מלכים א כב:יז) | equivalent | ו־: העם (והמשרות) כעדר בלי רועה – אותו דימוי בשתי התרבויות; ראו גם 12,1 ("רועה של כל אדם"). |
| 11,6 | rnp,t.pl rḫ sḫꜣ.pl sft jwꜣ.pl rḫ[s] […] nꜥ.pl =tn sḫꜣ.pl pri̯(.t) ⸢wḫꜣ⸣ | והשנים ידועות. זכרו את שחיטת השוורים, את ביתור […] התמימים שלכם. זכרו את היציאה – מרוקנים? | `שֶׂה תָמִים זָכָר בֶּן שָׁנָה יִהְיֶה לָכֶם` (שמות יב:ה) | equivalent | *nꜥ*, "ללא מום", הבהמה הכשרה לקורבן; אותו רעיון של שלמות הקורבן. מוטיב משותף לפולחן המזרח הקדום. |
| 12,1 | jw ḏd =tw mnj,w pw n(,j) bw-nb nn bjn m jb =f ꜥnd jꜣdr =f jri̯.n =f js hrw r nwi̯(.t) st | אומרים: "רועה הוא של כל אדם; אין רָע בלבו". מעט עדרו, אף שבילה את היום לדאוג להם, | `יְהוָה רֹעִי לֹא אֶחְסָר` (תהלים כג:א); `הוֹי רֹעֵי יִשְׂרָאֵל … הַצֹּאן לֹא תִרְעוּ` (יחזקאל לד:ב-ג) | equivalent | האל כרועה; וכן : בתנ"ך התוכחה מופנית אל הרועים האנושיים (המלכים), והאל הוא הרועה הטוב; כאן התוכחה מופנית אל הרועה האלוהי עצמו. |
| 12,1 | jw ḏd =tw mnj,w pw n(,j) bw-nb nn bjn m jb =f ꜥnd jꜣdr =f jri̯.n =f js hrw r nwi̯(.t) st | אומרים: "רועה הוא של כל אדם; אין רָע בלבו". מעט עדרו, אף שבילה את היום לדאוג להם, | `יְהוָה רֹעִי לֹא אֶחְסָר` (תהלים כג:א); `הוֹי רֹעֵי יִשְׂרָאֵל … הַצֹּאן לֹא תִרְעוּ` (יחזקאל לד:ב-ג) | divergence |  |
| 12,2 | ḫ,t n jb jr,j ḥꜣ ꜥd =f bj(ꜣ),t =sn m ẖ,t.pl tp,(j)t kꜣ ḥwi̯ =f sḏb,w ḏꜣi̯ =f ꜥ r =s ski̯.y =f | כי אש לבם. הלוואי וחש באופיים בדור הראשון – אז היה מכה בנזק, שולח את זרועו נגדה, כורת | `וַיַּרְא יְהוָה כִּי רַבָּה רָעַת הָאָדָם בָּאָרֶץ וְכָל יֵצֶר מַחְשְׁבֹת לִבּוֹ רַק רַע כָּל הַיּוֹם` (בראשית ו:ה) | divergence | האל הרואה את רוע לב האדם מן הדור הראשון; בבראשית האל ראה – ומחה; כאן הדובר מצטער שהאל *לא* הבחין ולא פעל "בדור הראשון". הלשון (`ראה`, `מחה`, `יצר`) לא נשאלה לשורה. |
| 12,5 | dr n(,j) jw.pl m sḫpr sn n(n) jꜥš-n(,j)-ḥꜣ,t m wnw,t =sn jn jw r =f tnj mjn jn jw =f trj sḏr m =tn | והמרחיק את הפגעים – הוא המהווה אותם. אין נווט בשעתם. היכן הוא אפוא היום? האם ישן הוא? הנה, | `עוּרָה לָמָּה תִישַׁן אֲדֹנָי הָקִיצָה אַל תִּזְנַח לָנֶצַח` (תהלים מד:כד); `הִנֵּה לֹא יָנוּם וְלֹא יִישָׁן שׁוֹמֵר יִשְׂרָאֵל` (תהלים קכא:ד) | equivalent | האל ה"ישן" בשעת צרת עמו; וכן , כתשובה. אותה שאלה נועזת בשתי התרבויות; מוטיב משותף של ספרות הקינה, ללא קשר ספרותי. |
| 12,6 | n mꜣꜣ.n.tw bꜣ.pl jr,j jr snm.n.tw =n n gmi̯.n =j tw n jꜥš.n =tw n ={j} =⟨k⟩ m šwi̯ ꜣd{yw} r =s s[swn] | לא נחזה עוזו. אם הועצבנו – לא מצאתיך; לא יקראו לך – (בהיותך) ריק מזעם נגדה; [השמדת] | `הֵן קֶדֶם אֶהֱלֹךְ וְאֵינֶנּוּ וְאָחוֹר וְלֹא אָבִין לוֹ` (איוב כג:ח) | equivalent | המתלונן מחפש את האל ואינו מוצאו; מוטיב משותף (וכן 5,3 כאן). |
| 12,11 | mꜣꜣ =f hrw ⸢pꜣ⸣? j⸢ꜣ⸣[dr]? […] nb-tm jri̯.n =f jwd p,t r zꜣtw snḏ ḥr ḥr-nb {y}⟨jyi̯⟩ =f | – חוזה הוא את היום, (אבל) [העדר]? הזה […]. אדון־הכלל עשה את הבדלת השמים מן הקרקע – (אבל) יראה על כולם בבואו. | `וַיַּבְדֵּל בֵּין הַמַּיִם אֲשֶׁר מִתַּחַת לָרָקִיעַ וּבֵין הַמַּיִם אֲשֶׁר מֵעַל לָרָקִיעַ` (בראשית א:ז) | divergence | מעשה הבריאה כהפרדה; במצרים – הפרדת השמים (נות) מן הארץ (גב) על ידי שו, בפקודת הבורא. *jwd* תורגם `הבדלת` במובנו ("להפריד"; 4,14 `נפרד`); `רָקִיעַ` אינו בא בשורות (§5). |
| 12,14 | ḥr wꜣ,t gmm.tw m z 2 jn ꜥšꜣ,t smꜣmw ꜥnd,t jn jw m mnj,w mri̯ m(w)t ḫr kꜣ wḏ =k jri̯.t wšb | באורח – נמצאים שניים: הרבים הם ההורגים את המעטים. האם רועה (הוא) האוהב את המוות? אז תצווה להשיב תשובה: | `הֶחָפֹץ אֶחְפֹּץ מוֹת רָשָׁע … הֲלוֹא בְּשׁוּבוֹ מִדְּרָכָיו וְחָיָה` (יחזקאל יח:כג) | divergence | השאלה אם האל רוצה במוות; ביחזקאל האל עונה שאינו חפץ במות החוטא, וכאן השאלה נשארת מכוונת אל הבורא עצמו, כתוכחה. הקשר – בשאלה בלבד. |
| 13,2 | ḏd.n =k grg tꜣ m kꜣkꜣ sḥtm r(m)ṯ.pl n kꜣi̯ =tw m ꜥnḫ nn r-ꜣw n(,j) rnp.t.pl m ḥꜣꜥ,y(t) | (כי) אמרת כזב. הארץ – (כ)עשב־קאקא, ובני האדם – מוכלים; אין חושבים על החיים; כל השנים האלה – התקוממות. | `אַף-אָמְנָם אֵל לֹא-יַרְשִׁיעַ` (איוב לד:יב) | divergence | האשמת האל ב"כזב" או בעוול; אליהוא דוחה אותה בתוקף, וכאן היא נאמרת בגלוי. הקשר – ברעיון. |
| 13,7 | m mk,y m jnbw m ⸢ḥꜣ,w⸣ ⸢ẖr⸣? […] […] | כסוכך, כחומה, ביתר […] […] | `וַאֲנִי אֶהְיֶה לָּהּ נְאֻם יְהוָה חוֹמַת אֵשׁ סָבִיב` (זכריה ב:ט) | equivalent | האל או המלך כ"חומה" לעמו; דימוי משותף (וכן במצרים: המלך "חומה" למצרים). |
| 14,3 | ꜥꜣ ḫtmw ḥr ={f} sḏr ⸢m⸣ bꜣj(,t) jw jr =f ḥmw nfr p(ꜣ)q,t ⸢sš⸣.tj hrw | והשער חתום על הישן בשיח. אך טוב אפוא, (כאשר) המלמל פרוש ביום | `חֹתָמְךָ וּפְתִילֶךָ` (בראשית לח:יח) | cognate | השורש העברי חתם נשאל מן המצרית *ḫtm* "חותם, לחתום" (§4.2); כאן "השער חתום" – נעול בחותם. |
| 15,14 | ꜥw,t nb(.t) ḫm st pw m ⸢nḏm,t⸣ ḥr jb jw jri̯.n =k nfr ḥr jb.pl =sn sꜥnḫ.n =k r(m)ṯ.pl jm =sn jw ḥbs{.pl} =sn | כל הצאן – אי־הידיעה היא, מתוקה ללב. עשית טוב בלבם, החיית בו את בני האדם; (אבל) הם מכסים | `כִּי בְּרֹב חָכְמָה רָב כָּעַס וְיוֹסִיף דַּעַת יוֹסִיף מַכְאוֹב` (קהלת א:יח) | equivalent | אי־הידיעה מתוקה, הידיעה מכאיבה; מוטיב משותף לספרות החכמה. |
