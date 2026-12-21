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
(the embalmers' secrets); 4,5 = 5,12–5,13 (`אלה – אבדו, אשר נראו אתמול; הארץ נשארה לחולשתה כקטיפת הפשתן`); 5,12 = 13,5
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
(`ספינה` is ꜥḥꜥ); jꜣd.t (tla21160) `שואה` (not `מגפה` / `נגף`, gated).

**Rejected:** `מכות`, `נגף`, `מגפה`, the plague names, `דבר` "pestilence" (jꜣd.t is `שואה`); `ענו` for sf (Ps 37:11; `הנוחים`);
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
   (tla179040) `אנייה`; jꜣd.t (tla21160) `שואה`; ḫnr.t (tla118470) `המתחם־הסגור`; ḏbꜣ.t `תבה` and ḫtm `חתום` used under their
   licences.
6. Splits to review at the finalization: ḥwi̯ (four renderings), wꜣi̯ r (`נוטה אל` / `רחוק`), sḫr (tla142800: `ענייני` /
   `עצה`), šdi̯ (`הוציא` / `חפר`), mr.t (tla72040: 4,13 `אורגים` / 9,5 `משועבדים`), sḏr (`לן` / `ישן` / corpus `שכב`).

### Lessons for the guidelines
- A tool gate can block a word that a merged proposal fixed: §14.5.2 fixed n pꜣ `מֵעוֹלָם לֹא` and §14.5.1 exempted `מעולם`,
  but the `עולם` gate still fires in IP (the exemption seems limited to the INSTR keys) – check exemptions per key.
- The `n ḫpr.t` formula fires on the suffix *=n* "we" (2,3 *n rḫ=n ḫpr.t*): the regex should require a word boundary before
  *n* that excludes `=`.
- The `יבשה / חרבה` gate (*šwi̯*) blocks the feminine of `חרב` "be ruined" (10,2): a text whose chaos verb is ḥḏi̯ `חרב`
  needs the gate to tell `חָרְבָה` from `חָרָבָה`.
- Quote verses only after printing them (★): 9 quotations written from memory failed the checker; print first, even for
  short phrases.

## Parallels index
