# Project 16: The Eloquent Peasant (`הכפרי צח־הלשון`)

## Scope (Round 10 run 3, 2026-12-21)
The whole tale as one composite (KEY PE, 428 lines): the frame (the peasant Khun-Anup of the Wadi Natrun goes down to
Herakleopolis, is robbed by Nemtinakht, and appeals to the chief steward Rensi), the nine petitions, and the end (the
petitions read before the king; Nemtinakht's goods given to the peasant). Middle Egyptian, composed c. 1850 BCE; the
manuscripts late 12th–13th dynasty.

## Base text
AED-TEI (TLA 2018, CC BY-SA 4.0): R = pRamesseum A (pBerlin 10499) 1,1–8,3; B1 = pBerlin 3023 (+ pAmherst I) 1–326;
B2 = pBerlin 3025 (+ pAmherst II) 91–142. The cut and the labels: `../renderings.md` §15.1. Witnesses: R 8,4 ff., the
pAmherst I rows of B1, B2 1–90.

## What to look for (check the transliteration)
- The images of maat: the balance and the hand-balance, the plumb-bob, the rudder, the boat, the flood; the official as
  "father of the orphan, husband of the widow"; the petitions' crescendo and the steward's silence (ordered by the king,
  who wants to hear more of the peasant's speech).
- Bible: the prophets' social justice (Amos 2:6–8, 5:7–12; Isa 1:17, 23; Mic 3), the judge (Ex 23:6–8, Deut 16:19–20),
  Job 29:12–17, Ps 68:6 – all motifs, no literary contact: say so.

## PE R1.1–B1.140 (Round 10 run 3, translator 1, 2026-12-20)

### Scope
190 base lines: R1.1–R8.3 (pRamesseum A: the peasant and his wife, the list of the oasis's goods, the journey, Nemtinakht's
sheet) and B1.1–B1.140 (pBerlin 3023: the robbery, ten days of pleading, the appeal to Rensi and the officials, the first
petition, the king's order, the second petition, the heading and first line of the third). Well preserved; the R list
(R2.1–R5.6) has many unidentified products. There is no B1.83 in the base (the TLA's "alt" numbering skips it; the TLA's
own translation of B1.84 covers the missing words "without letting him know").

### Sources consulted
The AED-TEI base and the TLA's lemmas and German glosses (`data PE`); the TLA's German sentence translation (`tr PE`, read
after drafting each section); the corpus's precedents (`lexmap`, `lex`, `grep --all`); `renderings.md` §1–§9, §14, §15. No
modern translation was quoted; where one is mentioned ("some read …") it is not named.

### Decisions
- **The formulas (§15.4), fixed from all nine copies** (B1.52, 88, 139, 194, 226, 240, 266, 290, B2.91): *ḏd.jn sḫ.tj pn*
  `אז אמר הכפרי הזה`; the heading *jwi̯.jn r=f sḫ.tj pn r spr n=f N.nw sp ḏd=f* `אז בא הכפרי הזה לעתור אליו בפעם ה…, אומר הוא:`
  (השנייה, השלישית, הרביעית … התשיעית). **`אז בא`, not the draft's `ואז בא`**: every *sḏm.jn* is `אָז` + past (*ḏd.jn*
  `אָז אָמַר`), *ꜥḥꜥ.n* is `וְאָז` (§11.3) – one form, one Hebrew. The first petition (B1.52–53) has no number and Rensi's
  full name: `אז בא הכפרי הזה לעתור אל רב־הבית בן מרו, / רנסי, אומר הוא:`. *ḏd=f* `אוֹמֵר הוּא` (§3a). The vocative
  *(j)m.(j)-rʾ-pr-wr nb=j* `"רב־הבית, אדוני,` and *wr n wr.w* `גדול הגדולים` (B1.53 = B1.88 byte for byte).
- **Rensi's name** *Mr.w zꜣ Rnsj* (father first) = `בן מרו, רנסי` everywhere, keeping the Egyptian order across line breaks
  (B1.16–17, B1.52–53: `… רב־הבית בן מרו, / רנסי …`); the title alone `רב־הבית` (§15.2).
- **spr** (tla132830): "petition (to)" `עָתַר אֶל` (`לעתור`, `עותר`); the petitioner *spr.w* (tla132900) `הָעוֹתֵר` (B1.128).
  The same lemma "arrive at" (R6.3) is `הִגִּיעַ` (TB 4,2) – a split by sense. Rejected `פנה בבקשה` (a phrase, not a word),
  `ביקש` (PH 9,4 has `המבקש` for spr.w: a split for the finalization). `עתירה` is today's legal "petition"; Gen 25:21 is
  the apparatus's [equivalent] (entreating God), not the line's.
- **The balance words:** jws.w (tla23100) `פֶּלֶס` (§4.3); **tḫ (tla173100) `מִשְׁקֹלֶת`** (the plummet of the balance; 2 Kgs
  21:13, Isa 28:17 `מִשְׁקָלֶת` [equivalent]); **ḫꜣy (tla113420) `אֲנָךְ`** (the plumb-line; Amos 7:7 [equivalent]);
  wdnw (tla51810) `הַמִּשְׁקָל` (the plumb-weight, B1.91, B1.128); sꜣw (tla126360) `קוֹרָה`; gsꜣ (tla168510) `נָטָה`; nnm
  (tla84980) `סָטָה`; nwdw (tla81600) `תְּנוּדָה` (the TLA's "Schwankung"; three times); mtj (tla400854) `יָשָׁר`; ꜥqꜣ
  (tla41310 verb / tla41340 noun) `דִּיֵּק` / `דִּיּוּק`; tp-ḥsb `תֶּקֶן` (PH 5,7).
- **The boat words:** **ḥmw (tla105300) `מָשׁוֹט־הַהֶגֶה`** (PH 12,5; AM's `משוט` ×3 for the finalization [2026-12-22 harmonization, renderings §15.6.8: done, all lines]); ḥmy (tla105210)
  `הַגַּאי`; sbn (tla131760) `נִסְחַף` (UN's `זחל` of a gliding snake: a split by sense); ḥtꜣ `מִפְרָשׂ`; sgrg `קוֹרוֹת־הַמִּפְרָשׂ`;
  ḫt "mast" `תֹּרֶן` (ḫt "wood" `עֵץ`: split); dp.t `סְפִינָה`; mnj `הֶעֱגִין` (corpus); bgꜣw (tla58010) `הַנִּטְרָף`.
- **Justice and wrong:** mꜣꜥ.t `אֱמֶת`, *jri̯ mꜣꜥ.t* `עשה אמת`; **grg (tla168040) `כָּזָב`** – the corpus's precedent (TB 7,4,
  §11.3), not §15.3's `שֶׁקֶר` (which §11.3 keeps for ꜥḏꜣ): for the coordinator; **jy.t (tla21340) `פֻּרְעָנוּת`** (PH's
  `(הרעה) הבאה` ×2 reads badly in "officials do jy.t": a split for the finalization [2026-12-22 harmonization, renderings §15.6.8: PH and MR now `פורענות`; AH 2,6 keeps its pun]); jw (tla21990) `פֶּגַע`; ḏw.t `רָעָה`;
  bjn `רַע`; bw-ḥwrw (tla55250) `שִׁפְלוּת`; nḏ.yt (tla91360) `קַטְנוּת` (the pun on *nḏs* "small"); nw (tla80770) `קִלְקָלָה`;
  ḫꜣbb (tla122520) `נְלוֹזוּת`; sjꜣṯ / sjꜣṯj (tla127960 / 127970) `קִצֵּץ` / `מְקַצֵּץ`; ḫsf (tla854535) `הָדַף` ("ward off",
  B1.102) / `יִסֵּר` ("punish", B1.17, 47, 106), noun `יִסּוּר` (B1.108) – the 2026-12-19 split; *rḏi̯ ḥr gs* "be partial"
  `שָׂם עַל הַצַּד`; sḏm.yw (tla150700 / 150680) `הַשּׁוֹמְעִים` (the judges; §14.5.1).
- **Robbery:** ꜥwꜣ (tla854497) `שָׁדַד` (SI B97), ꜥwꜣ "robber" (tla850342) `שׁוֹדֵד`; ḫnp (tla117850) `חָטַף`; ḥꜥḏꜣ (tla102240)
  `בָּזַז`; ṯꜣw (tla174470) `גָּנַב` (§11.3); nḥm (tla86430) `נָטַל` (§14.6); ṯꜣi̯ (tla174260) `נָטַל` (AM ×3) – **a collision
  with nḥm** inherited from the corpus (left for the finalization); jṯi̯ `לָקַח`; ꜥꜣg (tla854496) `חָבַט` (ḥwi̯ keeps `הִכָּה`).
- **The weak:** nmḥ `דַּל` (§4.3; the TLA's "Waise" in the note), ḫꜣr.t `אַלְמָנָה`, wḏꜥ.t (tla52470) `גְּרוּשָׁה`, hj (tla97770)
  `בַּעַל`, šnḏ.yt (tla156540) `סִינָר`; mꜣjr (tla67170) `מְדֻכָּא` (MR); ḥwrw (tla103150) `חָלָשׁ` (PH); twꜣ (tla170120)
  `עָנִי`; ḫwd (tla115320) `עָשִׁיר`; ꜥwn-jb `בֶּצַע־לֵב`, ꜥwn `בָּצַע`; sf (tla851877 noun / tla133390 verb) `רֹךְ` / `רַךְ`.
- **Speech:** ḫn (tla117520) `אִמְרָה`, *ḫn n md.t* `אִמְרַת־דָּבָר` (B1.19, 37); nḫw.t (tla87000) `קֻבְלָנָה` (KH 8,9); nfr mdw
  `טוֹב־דִּבּוּר` (B1.75), mdw (tla78150) `דִּבּוּר`; ḏḏ-rʾ `הַטּוֹעֵן`; gr `שָׁתַק`; wšb `עָנָה`.
- **Goods and measures:** ḥn.w (tla106280) `כְּבוּדָה` (Judg 18:21: the traveller's baggage); sšr (tla145520) `חֲפָצִים`;
  ḫ.t (tla30750) `רְכוּשׁ` / `דָּבָר` (B1.110–111, as PH); šmꜥ (tla154800) `דָּגָן` (jt keeps `שְׂעוֹרָה`); ḥqꜣ.t (tla110440)
  `חֶקָת`; **hnw (tla98700) `הִין` [cognate: Egyptian loanword, Ex 29:40]**; šnꜥ (tla155810) `שֶׁנַע`; ds (tla180600) `כַּד`;
  ꜥq.w `פַּת`; ꜥnḫ "livelihood" (tla38540) `פַּרְנָסָה` (`מִחְיָה` is ḏfꜣw's).
- **Places and people:** dmj (tla179330) `נָמָל`; mr.yt (tla72540) `גָּדָה`; zmꜣ-tꜣ (tla851866) `שְׂפַת־הַמַּיִם`; jḫm.t (tla30870)
  `סוֹלְלָה`; rʾ-wꜣ.t (tla92830) `פִּי־הָאֹרַח`; wꜣ.t (tla42490) `אֹרַח` (the corpus's majority; "side" in R7.5 `צַד`); **mtn
  (tla77960) `דֶּרֶךְ`** (the double sense "road / conduct": "טובה דרכי"); ḏꜣt.t (tla854544) `אֲחֻזָּה`; ḥqꜣ-ḥw.t (tla400221)
  `מוֹשֵׁל־הַמָּחוֹז`; ḏ.t (tla181430) `צָמִית`; šms.w `מְלַוֶּה` (corpus); šnw.t `חָצֵר` (corpus); jsr (tla31610) `אֵשֶׁל`
  (the Sumerian corpora's *šinig*); jbw (tla450607) `מַחְסֶה`. Names: `נֶבּ־כָּאוּ־רַא`, `אֶרֶץ־הַבָּקָר` (Tꜣ-jḥ.w, Farafra:
  translated like Sḫ.t-ḥmꜣ.t), `פֶּר־פֶפִי`, `מֶדֶנִית`, nb-sgr `אֲדוֹן הַדְּמָמָה` (sgr ≠ gr `שתק`), Nb.t-jdw
  `גְּבִירַת־הַמַּגֵּפָה`, Ḫntj `חֶנְתִּי`. The unidentified products of R2.1–R5.6 are transliterated, with `צמחי־` / `אבני־` /
  `עופות־` where the determinative gives the class.
- **The narrative "X-ing is what he did"** (*sḏm.t pw jri̯.n=f*) literal, as NF 2: `ירידה היא שעשה`, `הליכה היא שעשה`,
  `שתיקה היא שעשה` (B1.49). *jri̯ ꜥḥꜥw* "spend time" `עשה זמן` (B1.31). mꜣꜣ `חָזָה` (the corpus's majority).

### Open decisions for the user
- grg `כזב` (corpus) against §15.3's `שקר`; jy.t `פורענות` against PH's `(הרעה) הבאה` [2026-12-22 harmonization, renderings §15.6.8: PH now `פורענות`]; ṯꜣi̯ / nḥm both `נטל`.
- B1.14 (*wꜥ.t ḥḏi̯.t 10*) and B1.115 (*ꜥnbrw*, "basket"? the TLA's "Verwahrer (?)") are cruxes: translated with `?`.

### Progress log
- Drafted in eight sections, each saved, filled and verified at once (R1.1–R1.7, R2.1–R6.1, R6.2–R8.3, B1.1–B1.30,
  B1.31–B1.51, B1.52–B1.71, B1.72–B1.87, B1.88–B1.111, B1.112–B1.138, B1.139–B1.140); `tr` read after each.
- Pass (a) fidelity: words moved back to their own line (B1.64–65, 97–98, 118–119, 121–122, 126–127, 136–137: a
  preposition or a noun had been pulled into the previous line); B1.28 tense (the beating is past); B1.58 `היבשה` →
  `הארץ` (*tꜣ*). Pass (b) consistency: the formulas, the name string and the vocative checked in every copy; every key
  lemma above checked against `lexmap`. Pass (c) Hebrew: the generated `translation-PE.rtl.md` read through; B1.130
  `בריאה` (ambiguous: "creation") → `ותבריא`.
- `verify PE --strict`: 4 problems in the range, all gate bugs (below); 0 repeated-line differences.
  `check_bible_quotes.py` on the three files: 0 problems. `build PE` done.

### The text on its own terms
- The peasant goes "down to Egypt" (Km.t) from his oasis: the Nile valley is a foreign land of officials, and the
  stranger without a patron is fair game (R1.2–3, B1.44–46).
- The trap is legal, not violent at first: the sheet across the narrow path makes any step an offence (R7.3–B1.12); the
  robber's power is his lord's, and he says so: "the poor man's name is spoken only because of his lord" (B1.19–21).
- The officials see a quarrel between a master and "his peasant", over "a little natron and a little salt" (B1.44–48):
  the class view of justice the petitions answer.
- Silence as a theme: Rensi's silence (B1.49–51), the king's order to keep silent so that the peasant will go on speaking
  (B1.78–80), "Lord of Silence" as a threat (B1.27–29) – and the peasant's only weapon is speech.
- The king wants literature: the petitions are to be written down and read to him (B1.80); the tale describes its own birth.
- Maat is a thing to be *made* (*sḫpr mꜣꜥ.t*, B1.67; *jri̯ mꜣꜥ.t*, B1.68), by the official as by the creator.
- The official as the balance, the plummet, the plumb-line, the beam and the steering-oar (B1.90–92, 96, 126–128): justice
  pictured with the tools of the weigher, the builder and the boatman.
- The world upside down: every guardian has become his opposite – the breath-giver chokes, the sharer robs, the harbour
  floods, the guide misleads (B1.100–107, 113–114).
- Reciprocity as the social bond: "act for him who acts" (B1.109–111).
- Death the leveller: "the mortal dies with his dependants – will you be a man of eternity?" (B1.95).
- Secret charity: Rensi feeds the peasant and his family without telling him (B1.81–87).

### Key parallels
- [equivalent] Job 1:1 `אִישׁ הָיָה בְאֶרֶץ עוּץ אִיּוֹב שְׁמוֹ` – the same opening formula (R1.1).
- [equivalent] Ps 68:6 `אֲבִי יְתוֹמִים וְדַיַּן אַלְמָנוֹת`, Job 29:16 – the ruler as "father of the poor, husband of the widow" (B1.62–63).
- [equivalent] Prov 6:30 `לֹא-יָבוּזוּ לַגַּנָּב כִּי יִגְנוֹב לְמַלֵּא נַפְשׁוֹ כִּי יִרְעָב` – theft befits the destitute, not the rich (B1.122).
- [equivalent] Amos 8:5 (the false measure) – the grain-measurer who skims for himself (B1.104–105).
- [equivalent] Isa 1:23, Mic 3:11 – the officials and judges who rob (B1.98–101); Ex 23:8 / Isa 42:20 – the seer blind, the hearer deaf (B1.113).
- [equivalent] Isa 28:17, 2 Kgs 21:13 (`מִשְׁקֹלֶת`), Amos 7:7 (`אֲנָךְ`), Prov 16:11 (`פֶּלֶס`) – justice as the plummet and the balance (B1.91, 96).
- [cognate] Isa 30:4 `חָנֵס` = Nn-nswt (R6.3); Ex 29:40 `הִין` = hnw (B1.94); Gen 41:1 `יְאֹר` = jtrw (B1.60).
- [equivalent] Gen 42:2, 43:11 – going down to Egypt for food, the land's produce carried down (R1.3, R6.1).

### Lines shared with other texts
None copied. NF's literal *sḏm.t pw jri̯.n=f* pattern and its king's titles (`מלך־הדרום־והצפון`) followed.

### Proposals for the shared renderings
1. PE formulas (bind B1.141–B2.142): `אז אמר הכפרי הזה` (tla185810 *ḏd.jn* + tla141500); the heading `אז בא הכפרי הזה
   לעתור אליו בפעם ה…, אומר הוא:` (tla21930 *jwi̯.jn*, tla132830 *spr*, tla854543 *sp*, ordinal tla600235); the vocative
   `"רב־הבית, אדוני,`; `בן מרו, רנסי`; `גדול הגדולים`. Enforce them in `verify` (the heading regex: `אז בא הכפרי הזה לעתור`).
2. spr (tla132830) `עָתַר` (petition) / `הִגִּיעַ` (arrive); spr.w (tla132900) `הָעוֹתֵר`; the noun spr.t "petition" `עֲתִירָה`.
3. tḫ (tla173100) `מִשְׁקֹלֶת`; ḫꜣy (tla113420) `אֲנָךְ`; wdnw (tla51810) `מִשְׁקָל`; sꜣw (tla126360) `קוֹרָה`; jws.w `פֶּלֶס`;
   mḫꜣ.t `מֹאזְנַיִם`; gsꜣ (tla168510) `נָטָה`; nnm (tla84980) `סָטָה`; nwdw (tla81600) `תְּנוּדָה`; mtj (tla400854) `יָשָׁר`;
   ꜥqꜣ (tla41310 / 41340) `דִּיֵּק` / `דִּיּוּק`. Gate candidates: `אנך` only for ḫꜣy, `משקלת` / `משקולת` only for tḫ.
4. ḥmw (tla105300) `מָשׁוֹט־הַהֶגֶה` (AM's `משוט` for the finalization [2026-12-22 harmonization, renderings §15.6.8: done]); ḥmy (tla105210) `הַגַּאי`; sbn (tla131760) `נִסְחַף`.
5. grg (tla168040) `כָּזָב` (§15.3 to be corrected); jy.t (tla21340) `פֻּרְעָנוּת`; jw (tla21990) `פֶּגַע`; bw-ḥwrw (tla55250)
   `שִׁפְלוּת`; ꜥwꜣ (tla854497) `שָׁדַד`, ꜥwꜣ (tla850342) `שׁוֹדֵד`; ḫnp (tla117850) `חָטַף`; ḥꜥḏꜣ (tla102240) `בָּזַז`.
6. hnw (tla98700) `הִין` – add to §4.2 (loanword, Ex 29:40, Lev 19:36) and gate it.
7. ḥn.w (tla106280) `כְּבוּדָה`; mtn (tla77960) `דֶּרֶךְ`; wꜣ.t (tla42490) `אֹרַח`; šmꜥ (tla154800) `דָּגָן`; ḥqꜣ.t `חֶקָת`;
   nḫw.t (tla87000) `קֻבְלָנָה`; ḫn (tla117520) `אִמְרָה`; sꜣjr (tla126810) `דֹּחַק`; nb-sgr `אֲדוֹן הַדְּמָמָה`.
8. The tool: `tr PE` crashed (UNITS["PE"][3] is None); the translator's minimal fix in `cmd_tr` reads `PE_FILES`. `tr LR1–3`
   likely fails the same way (UNITS[3] None; their rows carry `tid`): fix before the letters.
9. Gate bugs (not written around): the number six `שש` (R1.4, R1.6) trips the linen gate `שֵׁשׁ` – exempt it where the source
   has the numeral 6; `עיוור` is licensed by `špw` but the base writes `šp.w` (B1.113: add `šp\.w` / tla153620); the root
   חזה is licensed by `mꜣꜣ` but the base writes the participle `mꜣ.w` (B1.113: add `mꜣ\.w` / tla66270); the plague gate's
   `מכה` also blocks the participle `מַכֶּה` "strikes" (ḥwi̯, the corpus's own `מכה` in AM 15.3, MR E49; B1.28 was put in
   the past tense for sense, not for the gate); `בריאה` "healthy" (fem.) trips the ברא gate.

### Lessons for the guidelines
- A composite key needs every subcommand tested before the first line (`tr` failed on the first composite of three files).
- Number words collide with reserved loanwords (`שש` "six" / `שֵׁשׁ` "linen"): a gate on a short word must exempt the
  numerals the base writes as digits.

## PE B1.141–B2.142 (Round 10 run 3, translator 1 resumed, 2026-12-20)

### Scope
238 base lines: B1.141–B1.326 (the rest of the third petition, Rensi's flogging of the peasant, petitions four to eight)
and B2.91–B2.142 (the ninth petition, the threat to appeal to Anubis, the longing for death, the reading of the scroll,
the king's verdict, Nemtinakht's goods given to the peasant, the colophon's first words). B1 is well preserved; B2's
end is damaged (B2.136–142). The tale is now complete (428 lines).

### Sources consulted
As for R1.1–B1.140; and the witness B2 1–90 (parallel to B1.236–326), read from `AED-TEI/Eloquent-Peasant--pBerlin-P-3025-B2/`
through `aed2md`: its better or different readings are given in the הערות (B1.249, 252, 255, 259, 260, 285, 309, 317,
320, 322; e.g. B1.309 B1 *smꜣm tꜣ* "die?" against B2 *zmꜣ tꜣ* "unite with the earth" – the burial idiom, followed with `?`;
B1.255 the editor's *srḫ.y* "accuser" from B2 8).

### Decisions
- **The formulas copied** (§15.6.1): the heading in B1.194 (no *ḏd=f*: `[סטייה מן הנוסחה]` noted), 225–226, 239–240,
  266, 289–290, B2.91–92, split across lines where the papyrus splits it; the vocative `"רב־הבית, אדוני,`; `בן מרו, רנסי`
  in every copy (B1.185 *sꜣ*); `אז אמר הכפרי הזה` (B1.187, B2.118); *rḏi̯.jn* "caused" `אז גרם` (as B1.39).
- **Repeated lines:** B1.204–205 = B1.117–118 (copied: `הרוך חלף מעליך. מה עלוב המדוכא / אשר אתה מכלה`); B1.256 = B1.273
  `אין יודעים את אשר בלב.`; B2.108 = B1.109 `עשה למי שעושה` and B1.269–270 `ויקראו לאדם / על עניינו של אמת`; B1.293 =
  B1.202–203 `שיעמוד אדם על עניינו הטוב באמת`; B2.134 = B2.116 (the two guards).
- **New words** (one Hebrew each, checked with `lexmap`): nwy (tla81240) `גֵּאוּת`; Ḥꜥpj `חַעְפִּי`; sfn (tla133620)
  `רִחֵם` (MR); snnw (tla550359) `עָמִית` (AN); ḫsf.t (tla120880) `יִסּוּר`; nfry.t (tla83890) `חֶבֶל־הַהֶגֶה`; dbn
  (tla178610) `דֶּבֶן`; rmn (tla854523) `כָּתֵף`; rḫtj `כּוֹבֵס`; mḥnk `יְדִיד`; ḫnms "friendship" (tla118250) `רֵעוּת`;
  mẖntj `מַעְבּוֹרְתָן`, hm.t `דְּמֵי־הַמַּעֲבָר`, mẖn.t `מַעְבֹּרֶת` (corpus); ṯnḥr `טֶנְחֶר`; rḫ.yt `הָעָם`; wdpw
  `מְשָׁרֵת־שֻׁלְחָן`; mnjw `רוֹעֶה`; jbw `מַחְסֶה`; ꜣd.w `הַזּוֹעֵם` (ꜣd `זָעַם`); km (tla164380) `תַּכְלִית`; grg
  "found, prepare" (tla854571) `כּוֹנֵן` / `הֵכִין` (the pun on grg "lie" noted); jm.j-sꜣ "guard" `זָקִיף`; smj "whip"
  `שׁוֹט`; šnt "policeman" `שׁוֹטֵר`; (j)m.j-rʾ-w `מְמֻנֶּה־פֶּלֶךְ`; ḥꜥḏꜣ (noun) `בִּזָּה`; ẖ.t "corporation"
  (tla122080) `דּוֹר` (AN's `דורות`); sḫry `רַב־חוֹבֵל`; smꜣy.t `פְּלֻגָּה`; Ḥrj-š=f `חֶרִישֶׁף`; msdd `שָׂנוּא`; tbwtj
  `סַנְדָּלִים`; sḏr "sleep" `יָשַׁן` (2026-11-15); mḥw `צַיָּד`; db `סוּס־הַיְּאֹר` (AM); smꜣ "wild bull" `שׁוֹר־הַבָּר`
  (UN); ḫꜣḫ-rʾ / ḫꜣḫ-jb `נִמְהַר־פֶּה` / `נִמְהַר־לֵב`; js-jb `קַל־לֵב`; dns `כָּבֵד`; wꜣḥ `הִתְמִיד`; dꜣjr `מָשַׁל`;
  sẖm `הִתְפָּרֵץ`; fn (tla63810) `רָפֶה` (ḥwrw keeps `חָלָשׁ`); th.w `עֲבַרְיָן`; dnj.t `סֶכֶר`; ng.t `פִּרְצָה`; ꜣhw
  `צַעַר` (mn.t keeps `מַכְאוֹב`); psšw (tla851900) `בּוֹרֵר`; ꜥwnw (tla36190) `נוֹכֵל`; shrr `מַשְׁכִּין שָׁלוֹם`; wsf /
  wsfw `רַשְׁלָנוּת` / `רַשְׁלָן`; ḥnt (tla851907) `לְהִיטוּת`; ꜥwn-jb "the greedy man" (tla851288) `בַּעַל בֶּצַע־הַלֵּב`;
  wh.t `כִּשָּׁלוֹן`; ṯs.t "complaint" (tla177030) `תְּלוּנָה` (nḫw.t keeps `קֻבְלָנָה`); šd.w `חֲלָקוֹת`; skw `פְּלֻגָּה`
  (the collision with smꜣy.t is by sense: both "troop"; for the finalization); ꜥr `קָנֶה`, šfdw `מְגִלָּה`, gstj `קֶסֶת`
  [cognate]; ḥnkw `כַּפּוֹת`; prw `עֹדֶף`; ẖsi̯ `בָּזוּי`; ẖrj-sꜣ `הָאַחֲרוֹן`; sꜣḥ `נָגַע (בָּאָרֶץ)`; ḏꜥr `דָּרַשׁ` (NF);
  nmꜥ `צִדֵּד`; wṯs.w "accuser" `תּוֹבֵעַ` (srḫ.y keeps `מַאֲשִׁים`); ḫft.j `יָרִיב`; Jnpw (the god) `אֲנוּבִּיס` (UN; the
  peasant's name keeps `חוּן־אִנְפּוּ`); ḫsf.w "approach" (tla120900, not ḫsf) `קִרְבָה`; ꜥnḫ "oath" `שְׁבוּעָה`; spr.t
  (tla132870) `עֲתִירָה`; ꜥr.t `מְגִלָּה`; wpw.t "list" `רְשִׁימָה`; šꜣw `חֲזִיר`; btj `כֻּסֶּמֶת`.
- **Splits by sense (recorded at the lines):** šdi̯ (tla854561) `חָלַץ` (rescue, ship), `הוֹצִיא` (B1.157), `מָשַׁךְ`
  (pull the rope, B1.163), `קָרָא` (read, B2.128); twt (tla170480) `דּוֹמֶה` / `הוֹלֵם` / `שָׁלֵם` (B1.261); ḥbs.w "covering"
  `כְּסוּת` (B1.155; clothes `בֶּגֶד`); ḫt "stick" `מַקֵּל` (B1.258); sp `מַעֲשֶׂה` / `עִנְיָן` ("his cause") / `פַּעַם` /
  "success" `הַצְלָחָה` (B1.291); ḏꜣi̯ `חָצָה` / `הֶעֱבִיר` / "reach (the milk)" `הַגָּעָה` (B2.119); ẖr.t `מָנָה` (also
  "content", B2.129); sšmi̯ `הִנְהִיג` (B1.105) / "lead (to separation)" `הוֹלִיךְ` (B1.254).
- **Gates and formulas:** `טרם` for *n sḏm.t=f* (B1.183, 271) and *n ḫpr.t* (B1.272, the §6.5 formula: `אשר טרם נהיה`);
  `[סטייה מן הנוסחה: ꜣḫ "מועיל", אין כאן השוואה]` at B1.293; no `שוחד` in B1.192 ("מקבל"), `מחה` avoided (sjn `נמחק`),
  `נסוג` avoided (ḫti̯ `מסתלק`), smꜣm.w "killer" `הורג` (`רוצח` never).

### Open decisions for the user
- B1.153–155 (the *snm.yt*-plant, "the covering grows"), B1.212–213, B1.258 (the pole and "the water-case") and B2.97
  are obscure in the TLA too: translated literally, with `?` where the reading is doubtful.
- The colophon B2.142: only `בא הוא […]` survives; the rest of the corpus formula is in the note, not restored.

### Progress log
- Drafted in seven sections, each saved, filled and verified at once (B1.141–193, B1.194–224, B1.225–238, B1.239–265,
  B1.266–289, B1.290–326, B2.91–114, B2.115–142).
- Pass (a) fidelity: every line checked against the base; prepositions kept in their own line (B1.150–151, 183–184, 201–202,
  246–247, 303–304, B2.104–105); B2 1–90 compared with B1.236–326 and its readings noted. Pass (b) consistency: the
  formula copies, the repeated lines above, every key lemma against `lexmap`; ndb.yt (B1.56, 156) moved from `סערה?`
  to `משב־פתע?` (ḏꜥ "storm" B1.244 is `סערה`). Pass (c) Hebrew: the generated translation read through; the formula
  check caught `שטרם` (now `אשר טרם`).
- The intro now covers the whole tale. `build PE`: 428 lines. `check_bible_quotes.py`: 0 problems (one wrong quotation
  of Deut 21:19 replaced by Amos 5:15). `verify PE --strict`: 1 problem, a gate bug (below).

### The text on its own terms
- The official is the Nile flood itself, Hapi (B1.141–144): life for everyone – or a destroying flood.
- "Doing maat is breath for the nose" (B1.146), and robbing the poor "stops his nose" (B1.232–233).
- The judge as the balance: tongue the plummet, heart the weight, lips the arms (B1.165–166); Thoth, the balance and the
  hand-balance do not "show mercy" (B1.148–151).
- The gallery of bad officials: washerman, ferryman who takes only those who pay, falcon of the common people, butler
  who enjoys carving, herdsman who does not count, hunter, fisherman (B1.169–178, 205–207, 227–230).
- Proverbs in the speech: "do not prepare for tomorrow before it comes" (B1.183), "the eater tastes, the questioned
  answers, the sleeper dreams" (B1.215–217), "one cannot know what is in the heart" (B1.256, 273).
- Maat outlives its doer: it goes down with him into the necropolis, and his name is not wiped out (B1.306–310).
- Speech as a broken dam: "my belly is full … I have washed my dirty linen" (B1.276–279).
- Despair: the appeal to Anubis (B2.114–115) and death longed for "like water by the thirsty, milk by the infant" (B2.119–122).
- The happy end of a literary work: the petitions are read from a new scroll, the king is delighted, and the case is
  decided (B2.127–141).

### Key parallels
- [equivalent] Prov 27:1 `אַל-תִּתְהַלֵּל בְּיוֹם מָחָר` – "do not prepare for tomorrow before it comes" (B1.183, 272).
- [equivalent] Lam 4:20 `רוּחַ אַפֵּינוּ` – the "breath of the nose" as life (B1.146, 233).
- [equivalent] Job 3:21 `הַמְחַכִּים לַמָּוֶת וְאֵינֶנּוּ` – death longed for and delayed (B2.121).
- [equivalent] Prov 10:7 `זֵכֶר צַדִּיק לִבְרָכָה` – the name remembered for the good (B1.310).
- [equivalent] Hab 1:14–15 – the oppressor as fisherman (B1.230); Isa 25:4 – the protector as "shade" and "refuge" (B1.223).
- [equivalent] Deut 16:19 (partiality, the gift that blinds) (B1.171, B2.104); Isa 58:7 (feeding the hungry, clothing the naked) (B1.243).
- [equivalent] Job 18:19 – the wicked without descendants (B2.100); Job 32:18 – the words that fill the belly (B1.276).
- [cognate] Ezek 9:2 `קֶסֶת` = gstj (B1.305).

### Lines shared with other texts
None copied from another text. Inside PE: the repeated lines listed under Decisions.

### Proposals for the shared renderings
1. Enforce the PE heading regex on all nine copies (`אז בא הכפרי הזה` + `לעתור אליו בפעם ה`), allowing the line splits
   of B1.225/226, B1.239/240, B1.289/290 and B2.91/92, and B1.194 without `אומר הוא`.
2. spr.t (tla132870) `עֲתִירָה`; ṯs.t (tla177030) `תְּלוּנָה`; wṯs.w (tla51460) `תּוֹבֵעַ`; srḫ.y `מַאֲשִׁים`.
3. sfn (tla133620) `רִחֵם`; snnw (tla550359) `עָמִית`; nwy (tla81240) `גֵּאוּת`; jbw (tla450607) `מַחְסֶה`.
4. Jnpw (tla27360, the god) `אֲנוּבִּיס` corpus-wide (§15.2 suggests `אִנְפּוּ` for the god: only in the name חוּן־אִנְפּוּ).
5. Gate bug (not written around): `עיוור` at B1.188 – the source writes bare `šp` (tla153620); the licence covers `šp.w`
   only. Add `\bšp\b` or the lemma id.

### Lessons for the guidelines
- A gate licence keyed to one spelling (`šp.w`) fails on the next copy of the same lemma (`šp`): license by lemma id.

## Independent review (Round 10 run 3, reviewer 1): PE

All 428 lines read against the base (`data`, the verb forms of every line; `tr` after the reading), the brackets checked
by script against the base, the lemma map (`lexmap`) of PE against the corpus, the notes and the intro scanned for the
reserved words. **11 `>` lines changed**; 17 places in the notes and the intro.

| Kind | Label | Old → new | Reason |
|---|---|---|---|
| consistency (lemma) | B1.109 | `המופת שב` → `המופת בא` | jwi̯ (tla21930) is `בא` everywhere (B1.44, 57, 77); "return" is the TLA's bracketed gloss |
| consistency (lemma) | R8.2 | `צנחו` → `נחתו` | ḫnn (tla117680) is `חנה` / `נחת` in the corpus (SI, and BA 37, 51, 153) |
| consistency (repeated line) | B1.168 | `יהדוף את השפלות` → `ייסר את השפלות` | the same words as B1.106 (*nm jr=f ḫsf=f bw-ḥwrw*), rendered `ייסר` there |
| consistency (lemma) | B1.217 | `השופט בשער` → `הדן בשער` | wḏꜥ is `דָּן` (§14.5.2; B1.234, B1.269); the Amos 5:15 contact moved from the note to a tagged **הקבלה** |
| fidelity (nothing added) | B1.218 | `נהיה לראש` → `ראש הוא` | *jw=f m* is a nominal sentence; "became" (ḫpr) is B1.193's, not this line's |
| Hebrew form | B2.97 | `הוראתו` → `הורקתו` | swꜣḏ "make flourish" (B1.142 `המוריק`); `הוראה` "teaching" was a wrong form |
| brackets inside a word | B2.129, 131, 132, 138, 140 | `מנת[ה]`, `לב[ו]`, `מלכות[ו]`, `וצאנ[ו]`, `צמית[יו]` → no brackets | only an ending / a suffix is restored (the stems stand) |

**Notes and intro (reserved words and biblical idiom, gates read `>` lines only):** intro `הסדר והצדק של העולם` → `הסדר
הנכון של הכל והיושר`, `בתורת השלטון` → `בדרכי השלטון`, `מכה את הכפרי` → `חובט בכפרי` (ꜥꜣg `חבט`), `לשפוט` → `לדון`; notes:
`המוצדק (במשפט המתים)` → `הזכאי (בדין המתים)` (B1.73), `משפט` → `דין` / `דיון` (B1.35, 78, 98, 145, 200, 217), `העולם הבא`
→ `דין המתים` / `חיי המתים` / `המתים` (B1.96, 305, 310, B2.115), `לעולם` → `לנצח` (B2.126), `בתורת המלוכה` → `בתפיסת
המלוכה` (B1.177), `המכות` → `ההכאה` / `החבטות` (B1.28, 48).

**Second opinions on the `?` readings** (a `סקירה` bullet in each entry): R1.4, B1.14, B1.16, B1.56, B1.58, B1.112, B1.115,
B1.131, B1.138, B1.213, B1.235, B1.242, B1.259, B1.265, B1.278, B1.309, B2.95, B2.97, B2.99, B2.128, B2.136, B2.140 – all
kept: the base or the TLA marks each, and the base supports no other reading clearly. B1.278 *mrj*: the image (a dam,
water, bailing) suits a punting pole better than `מוט־המדידה?` – a proposal, not a change.

**Checked and kept:** the tense of every *n sḏm=f* / *n sḏm.n=f* (past or "cannot" by context: B1.50–51, 298, 312–325,
B2.98–104), the relative forms and the passive *sḏm=f* (B1.23, 76, 123, 197, B2.135), *n sḏm.t=f* → `טרם` (B1.183, 271–272);
the other brackets agree with the base (a restored sign or ending, no bracket: 16 lines; a restored preposition `[ב]` as
its own word: B1.125, 127).

**Left for the lead:** ḥḏi̯ (tla112660) is `הזיק` (B1.14, 169) and `הרס` (B1.197, 201, 274) here [2026-12-22 harmonization, renderings §15.6.8: those three now `חרב`], `חרב` in IP and NF – a
split by sense for the finalization; wšd (tla50700) `נשאל` (B1.216, 220) / `פנה` (B1.275, 314, 315); ḏꜣt.t? is marked `?`
only at B1.16 (not B1.24, 301); the open ṯꜣi̯ / nḥm collision (above) stands. `verify PE --strict`: 0 problems;
`check_bible_quotes.py`: 0 problems.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (PE)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| R1.1 | z pw wn Ḫwi.n-Jnpw rn =f sḫ,tj pw n Sḫ,t-ḥmꜣ,t | איש היה, חוּן־אִנְפּוּ שמו; כפרי היה, משְׂדֵה־הַמֶּלַח. | `אִישׁ הָיָה בְאֶרֶץ עוּץ אִיּוֹב שְׁמוֹ` (איוב א:א) | equivalent | אותה פתיחה בדיוק: "איש היה … X שמו", וגם שם איש מן הספר, שסבלו הוא נושא הסיפור ודבריו הם עיקרו. מוטיב משותף של פתיחת סיפור, לא קשר ספרותי. |
| R1.3 | r Km,t r ⸢jni̯.t⸣ ꜥq.w jm n ẖrd.w.pl =j šm swt ḫꜣi̯ n =j nꜣ n jt | אל כֵּמֶת, להביא משם פת לילדיי. לכי, אפוא, מדדי לי את השעורה | `רְדוּ שָׁמָּה וְשִׁבְרוּ לָנוּ מִשָּׁם וְנִחְיֶה וְלֹא נָמוּת` (בראשית מב:ב) | equivalent | אב יורד (או שולח) "אל מצרים" להביא מזון לבני ביתו; כאן מן הנווה אל העמק, ובמסחר חליפין. מוטיב משותף. |
| R1.7 | hꜣi̯.t pw jri̯.n sḫ,tj pn r Km,t ꜣtp.n =f ꜥꜣ.[pl] =f | ירידה היא שעשה הכפרי הזה אל כֵּמֶת, אחרי שטען את חמוריו | `טַעֲנוּ אֶת בְּעִירְכֶם וּלְכוּ בֹאוּ אַרְצָה כְּנָעַן` (בראשית מה:יז); `וַיִּשְׂאוּ אֶת שִׁבְרָם עַל חֲמֹרֵיהֶם` (בראשית מב:כו) | equivalent | החמורים הטעונים בדרך בין מצרים לארץ אחרת. מוטיב משותף. |
| R6.1 | mḥ m jn,w nb nfr n Sḫ,t-ḥmꜣ,t | מלאים כל תוצרת טובה של שדה־המלח. | `קְחוּ מִזִּמְרַת הָאָרֶץ בִּכְלֵיכֶם וְהוֹרִידוּ לָאִישׁ מִנְחָה: מְעַט צֳרִי וּמְעַט דְּבַשׁ נְכֹאת וָלֹט בָּטְנִים וּשְׁקֵדִים` (בראשית מג:יא); `וּגְמַלֵּיהֶם נֹשְׂאִים נְכֹאת וּצְרִי וָלֹט הוֹלְכִים לְהוֹרִיד מִצְרָיְמָה` (בראשית לז:כה) | equivalent | רשימת "תוצרת הארץ" המורדת אל מצרים. מוטיב משותף של סחר הדרכים אל העמק. |
| R6.3 | r Nn-nswt spr pw jri̯.n =f r w n Pr-Ffj | אל חָנֵס. הגעה היא שעשה אל מחוז פֶּר־פֶפִי, | `כִּי הָיוּ בְצֹעַן שָׂרָיו; וּמַלְאָכָיו חָנֵס יַגִּיעוּ` (ישעיהו ל:ד) | cognate | *Nn-nswt* (קופטית ϩⲛⲏⲥ, ערבית אהנאסיה) היא `חָנֵס` של ישעיהו, בזיהוי המקובל: אותו שם. |
| B1.2 | n ḫnd =k ḥr ḥbs.w.pl =j ḏd.jn sḫ,tj | לא תדרוך על בגדיי!" אז אמר הכפרי | `לֹא תַטֶּה מִשְׁפַּט גֵּר יָתוֹם; וְלֹא תַחֲבֹל בֶּגֶד אַלְמָנָה` (דברים כד:יז); `וְעַל בְּגָדִים חֲבֻלִים יַטּוּ אֵצֶל כָּל מִזְבֵּחַ` (עמוס ב:ח) | divergence | הבגד כמכשיר עושק של החזק בחלש; בתורה ובנביאים הבגד נלקח מן העני, וכאן בגד העשיר הוא המלכודת. מוטיב משותף. |
| B1.22 | ꜥḥꜥ.n ṯꜣi̯.n =f n =f jꜣꜣ,yt n.t jsr wꜣḏ | ואז נטל לו ענף של אשל רענן | `וַיִּטַּע אֶשֶׁל בִּבְאֵר שָׁבַע` (בראשית כא:לג) | equivalent | *jsr* הוא האשל (Tamarix), עץ המדבר של שתי הארצות. אין כאן הקבלה עניינית; רק זיהוי הצמח. |
| B1.30 | ḫ,t =j jḫ tm =j sbḥ ⟨n⟩ nr,(w) =k | את רכושי, כדי שלא אצעק אל אימתך!" | `אִם עַנֵּה תְעַנֶּה אֹתוֹ כִּי אִם צָעֹק יִצְעַק אֵלַי שָׁמֹעַ אֶשְׁמַע צַעֲקָתוֹ` (שמות כב:כב) | equivalent | צעקת העשוק אל האל כמענה אחרון לעושק. מוטיב משותף. |
| B1.53 | Rnsj ḏd =f (j)m,(j)-rʾ-pr-wr nb =j wr n wr.w.pl | רנסי, אומר הוא: "רב־הבית, אדוני, גדול הגדולים, | `כִּי גָבֹהַּ מֵעַל גָּבֹהַּ שֹׁמֵר וּגְבֹהִים עֲלֵיהֶם` (קהלת ה:ז) | equivalent | סולם השררה של הפקידים, "גדול מעל גדול"; בקהלת – לבאר מדוע "עֹשֶׁק רָשׁ" אינו מפתיע, וכאן – לתבוע מן הגדול שבהם את חובתו. מוטיב משותף. |
| B1.60 | n.t jtr,w nn mꜣ =k ḥr snḏ jwi̯ n =k | היאור; לא תחזה בפני האימה; יבואו אליך | `וְהִנֵּה עֹמֵד עַל הַיְאֹר` (בראשית מא:א) | cognate | *jtrw* "הנהר" הוא `יְאֹר` העברי, מלה שאולה מן המצרית. |
| B1.62 | ḏdꜣ ḥr-n,tt ntk jt n nmḥ | השמנים. כי אתה אב לדל, | `אֲבִי יְתוֹמִים וְדַיַּן אַלְמָנוֹת` (תהלים סח:ו); `אָב אָנֹכִי לָאֶבְיוֹנִים` (איוב כט:טז) | equivalent | אותו צמד, אב ליתום (לעני) ומגן לאלמנה, תכונת השליט (במצרים – הפקיד; בתהלים – האל; באיוב – הצדיק). מוטיב משותף למזרח הקדום, לא שאילה. |
| B1.63 | hj n ḫꜣr,t sn n wḏꜥ,t šnd,yt | בעל לאלמנה, אח לגרושה, סינר | `שִׁפְטוּ יָתוֹם רִיבוּ אַלְמָנָה` (ישעיהו א:יז); `כָּל אַלְמָנָה וְיָתוֹם לֹא תְעַנּוּן` (שמות כב:כא) | equivalent | הדאגה לאלמנה וליתום כמבחן השליט והשופט. מוטיב משותף. |
| B1.66 | m ꜥwn-jb wr šwi̯ m nḏ,yt | מבצע־לב, גדול ריק מקטנוּת, | `כִּי אֵין עֵינֶיךָ וְלִבְּךָ כִּי אִם עַל בִּצְעֶךָ` (ירמיהו כב:יז) | equivalent | "בצע הלב" כחטאו של השליט. מוטיב משותף. |
| B1.91 | sꜣw n tꜣ ḫꜣy fꜣi̯ wdn,w ḥmw m sbn | קורת הארץ, אנך הנושא את המשקל! משוט־ההגה – אל תיסחף! | `כֹּה הִרְאַנִי וְהִנֵּה אֲדֹנָי נִצָּב עַל חוֹמַת אֲנָךְ; וּבְיָדוֹ אֲנָךְ` (עמוס ז:ז) | equivalent | האנך כמידת היושר שבה נבחן העם; כאן השופט עצמו הוא האנך. מוטיב משותף (ופירוש `אֲנָךְ` בעמוס שנוי במחלוקת). |
| B1.94 | ḥ(n)q,t hnw 1 ḥnꜥ tʾ 3 p(w)-tr pnq.t =k m ssꜣi̯.t twꜣ.w.pl =k | שכר – הין אחד – ולחם – שלוש (ככרות). מה הוא אשר תוציא בהשבעת ענייך? | `וְנֵסֶךְ רְבִיעִת הַהִין יָיִן לַכֶּבֶשׂ הָאֶחָד` (שמות כט:מ) | cognate | *hnw*, מידת לח מצרית, היא `הִין` העברי: מלה שאולה מן המצרית. |
| B1.95 | jn m(w)t m(w)t ḥnꜥ ẖr.pl =f jn jw =k r z n nḥḥ n jw | בן־התמותה – מת הוא יחד עם הכפופים לו. האם תהיה איש של נצח? האין זה פגע – | `כִּי לֹא בְמוֹתוֹ יִקַּח הַכֹּל; לֹא יֵרֵד אַחֲרָיו כְּבוֹדוֹ` (תהלים מט:יח) | equivalent | המוות משווה את העשיר לעני, ועושרו אינו מועיל לו. מוטיב משותף. |
| B1.96 | js pw jws,w gsꜣ.w tḫ nnm mt(j) | הפלס הנוטה, המשקולת הסוטה, הישר | `פֶּלֶס וּמֹאזְנֵי מִשְׁפָּט לַיהוָה` (משלי טז:יא); `מֹאזְנֵי מִרְמָה תּוֹעֲבַת יְהוָה` (משלי יא:א) | equivalent | המאזניים כסמל המשפט, והמאזניים המעוותים כסמל העוול. במצרים זה כלי השקילה של הלב בדין המתים ושל תחות, כאן – השופט עצמו. |
| B1.96 | js pw jws,w gsꜣ.w tḫ nnm mt(j) | הפלס הנוטה, המשקולת הסוטה, הישר | `וְשַׂמְתִּי מִשְׁפָּט לְקָו וּצְדָקָה לְמִשְׁקָלֶת` (ישעיהו כח:יז); `אֵת קָו שֹׁמְרוֹן וְאֶת מִשְׁקֹלֶת בֵּית אַחְאָב` (מלכים ב כא:יג) | equivalent | `מִשְׁקֹלֶת` היא המלה העברית למשקולת האנך, וגם שם היא דימוי של משפט. |
| B1.98 | s,t =s sr.w.pl ḥr jri̯.t jy,t tp-ḥsb n md,t ḥr rḏi̯.t ḥr gs | ממקומה. השרים עושים פורענות; תקן הדבר שם על הצד; | `לֹא תַעֲשׂוּ עָוֶל בַּמִּשְׁפָּט לֹא תִשָּׂא פְנֵי דָל וְלֹא תֶהְדַּר פְּנֵי גָדוֹל` (ויקרא יט:טו) | equivalent | משוא הפנים של השופט כעוול. מוטיב משותף. |
| B1.99 | sḏm,y.w.pl ḥr ḫnp jti̯ =f sjꜣt,j pw n md,t m ꜥqꜣ =s ḥr | השומעים חוטפים כשהוא לוקח. המקצץ את הדבר בדיוקו – הוא | `רָאשֶׁיהָ בְּשֹׁחַד יִשְׁפֹּטוּ` (מיכה ג:יא) | equivalent | השופטים הלוקחים במקום לשפוט. מוטיב משותף. |
| B1.101 | ḥr rḏi̯.t nšp =tw psš.w m ꜥwn.w dr sꜣjr{r} | גורם שיתנשפו. המחלק – בוצע הוא; המרחיק את הדוחק – | `שָׂרַיִךְ סוֹרְרִים וְחַבְרֵי גַּנָּבִים כֻּלּוֹ אֹהֵב שֹׁחַד וְרֹדֵף שַׁלְמֹנִים` (ישעיהו א:כג) | equivalent | השרים שהיו צריכים לשמור הם הגונבים. מוטיב משותף. |
| B1.105 | ꜥḥꜥ ḥr sjꜣṯ n =f mḥ n ky ḥr hqs hꜣw =f sšmi̯ r | הערמה מקצץ לעצמו; הממלא לאחר מקפח את סביבתו; המנהיג על פי | `לְהַקְטִין אֵיפָה וּלְהַגְדִּיל שֶׁקֶל וּלְעַוֵּת מֹאזְנֵי מִרְמָה` (עמוס ח:ה) | equivalent | מודד התבואה הגונב במידה; אצל עמוס הסוחרים, כאן פקיד המלך. מוטיב משותף. |
| B1.113 | m qbḥ,w =k pri̯ mꜣ.w šp.w{t} sḏm.w sḫ.w | בעופות־המים שלך! יצא החוזה עיוור, השומע חירש, | `רָאֹית (רָאוֹת) רַבּוֹת וְלֹא תִשְׁמֹר; פָּקוֹחַ אָזְנַיִם וְלֹא יִשְׁמָע` (ישעיהו מב:כ); `כִּי הַשֹּׁחַד יְעַוֵּר פִּקְחִים` (שמות כג:ח) | equivalent | הרואה שאינו רואה, השומע שאינו שומע; ובשמות – השוחד המעוור את השופט. מוטיב משותף. |
| B1.122 | ḫnr t(w)t ṯꜣw.t n jw,tw ḫ,t =f | לפושע. הולמת הגניבה את מי שאין לו רכוש, | `לֹא-יָבוּזוּ לַגַּנָּב כִּי יִגְנוֹב לְמַלֵּא נַפְשׁוֹ כִּי יִרְעָב` (משלי ו:ל) | equivalent | הגנב הרעב ראוי להבנה; ובשני המקומות זה רק צדו האחד של המשל: הגנב העשיר (כאן) והנואף (משלי) אין להם תירוץ. מוטיב משותף של חכמה מעשית. |
| B1.132 | pw n z ꜥ,t jm =f m ḏd grg sꜣw sr.w.pl | לאדם – האבר אשר בו. אל תאמר כזב, הישמר מן השרים! | `מִדְּבַר שֶׁקֶר תִּרְחָק` (שמות כג:ז) | equivalent | האיסור על דבר שקר בהקשר המשפט. מוטיב משותף. |
| B1.146 | mri̯ wꜣḥ mj ḏd ṯꜣw pw n fnd jri̯.t mꜣꜥ,t | אהב להתמיד, כאמרה: "רוח לאף היא עשיית האמת." | `רוּחַ אַפֵּינוּ מְשִׁיחַ יְהוָה נִלְכַּד בִּשְׁחִיתוֹתָם` (איכה ד:כ) | equivalent | אותו דימוי, "רוח האף" כמקור החיים של העם: באיכה – המלך, כאן – עשיית האמת. מוטיב משותף (גם המלך המצרי הוא "רוח האף" של נתיניו). |
| B1.171 | sn =f pw jyi̯.y jni̯ n =f m =k tw ⟨m⟩ | אחיו הוא – מי שבא ומביא לו. הנה אתה | `כִּי הַשֹּׁחַד יְעַוֵּר עֵינֵי חֲכָמִים וִיסַלֵּף דִּבְרֵי צַדִּיקִם` (דברים טז:יט) | equivalent | השופט שאחיו הוא המביא לו מתנה. מוטיב משותף. |
| B1.183 | grg r tꜣ m grg dwꜣ n jyi̯.t =f n | הכזב לארץ. אל תכין את המחר טרם בא; | `אַל-תִּתְהַלֵּל בְּיוֹם מָחָר: כִּי לֹא-תֵדַע מַה-יֵּלֶד יוֹם` (משלי כז:א) | equivalent | אותה מימרה בשני חלקיה: אל תסמוך על המחר, כי אין יודעים מה יביא. מוטיב משותף של חכמה מעשית, מנוסח כמעט זהה. |
| B1.191 | nn sḫry jm ⟨mj⟩ smꜣy,t nn sšm,w =s | אין רב־חובל בה; כחבורה – אין מנהיג לה. | `וְלֹא תִהְיֶה עֲדַת יְהוָה כַּצֹּאן אֲשֶׁר אֵין לָהֶם רֹעֶה` (במדבר כז:יז) | equivalent | הקהל בלי מנהיג; כאן הדימויים מן העיר, הספינה והחבורה. מוטיב משותף. |
| B1.217 | rs,wt jr wḏꜥ rw,t m | חלום. הדן בשער – | `וְהַצִּיגוּ בַשַּׁעַר מִשְׁפָּט` (עמוס ה:טו) | equivalent | הדין נעשה בשער, במצרים כבעיר העברית (*wḏꜥ rw.t*, "לדון (ב)שער"). מוטיב משותף. |
| B1.223 | ḥtm =tw šw,yt m jri̯ m šw {b}jb,w | שיוכחדו! צל, אל תהיה כשמש! מחסה, | `כִּי הָיִיתָ מָעוֹז לַדָּל מָעוֹז לָאֶבְיוֹן בַּצַּר לוֹ: מַחְסֶה מִזֶּרֶם צֵל מֵחֹרֶב` (ישעיהו כה:ד) | equivalent | המגן כ"צל" וכ"מחסה" לעני; כאן מופנה אל השופט, ובישעיהו אל האל. מוטיב משותף. |
| B1.230 | r pꜣqr.w.pl jw wḥꜥ ḫbꜣ =f jtr,w | אחר דגי־הפָּאקֶר; והצייד מנתץ את היאור. | `וַתַּעֲשֶׂה אָדָם כִּדְגֵי הַיָּם … כֻּלֹּה בְּחַכָּה הֵעֲלָה יְגֹרֵהוּ בְחֶרְמוֹ` (חבקוק א:יד–טו) | equivalent | העושק כדייג, והחלשים כדגים. מוטיב משותף. |
| B1.233 | mꜣjr ḫ,t =f dbb fnd =f pw nḥm | למדוכא רכושו; סתימת אפו היא – נטילת | `רוּחַ אַפֵּינוּ מְשִׁיחַ יְהוָה` (איכה ד:כ) | equivalent | "רוח האף" כחיים עצמם (ראו B1.146). מוטיב משותף. |
| B1.243 | ḏr =f ḥqr ḥbs,w ḏr =f ḥꜣ,wt | ומסלק הוא את הרעב, הלבוש – מסלק הוא את העירום; | `הֲלוֹא פָרֹס לָרָעֵב לַחְמֶךָ … כִּי תִרְאֶה עָרֹם וְכִסִּיתוֹ` (ישעיהו נח:ז) | equivalent | להשביע את הרעב ולכסות את העירום, מעשי הצדקה הבסיסיים. מוטיב משותף. |
| B1.272 | m ḥꜥ.w n n,tt n ḫpr.t jw wḫd sꜣw =f m ḫnms | אל תשמח במה אשר טרם נהיה. הסבלן – מאריך הוא ברֵעוּת, | `אַל-תִּתְהַלֵּל בְּיוֹם מָחָר` (משלי כז:א) | equivalent | ראו B1.183. מוטיב משותף. |
| B1.276 | ẖ,t =j mḥ.t(j) jb =j ꜣṯp pri̯ js m ẖ,t =j n ꜥ jr,j | בטני מלאה, לבי טעון; יוצא (הדבר) מבטני מחמת זה. | `כִּי מָלֵתִי מִלִּים הֱצִיקַתְנִי רוּחַ בִּטְנִי` (איוב לב:יח) | equivalent | הדברים הממלאים את הבטן ומוכרחים לצאת. מוטיב משותף. |
| B1.301 | jw fqꜣ =k m ḏꜣt,t? jw ꜥq,w =k m šnꜥ jw sr.w.pl ḥr rḏi̯.t n =k | שכרך באחוזה, פתך במחסן; השרים נותנים לך, | `וְשֹׁחַד לֹא תִקָּח` (שמות כג:ח) | equivalent | השופט שמקבל משכורת ומתנות ועדיין לוקח. מוטיב משותף (`שָׂכָר` כאן הוא משכורתו הכשרה). |
| B1.305 | ꜥr šfd,w gstj Ḏḥwtj | קנה, מגילה, קֶסֶת של תחות – | `וְקֶסֶת הַסֹּפֵר בְּמָתְנָיו` (יחזקאל ט:ב) | cognate | *gstj*, לוח הצבעים של הסופר, הוא `קֶסֶת` העברית, מלה שאולה מן המצרית. |
| B1.310 | rn =f tp tꜣ ={f} jw sḫꜣ.tw =f ḥr bw-nfr | שמו על הארץ, ונזכרים בו בשל הטוב. | `זֵכֶר צַדִּיק לִבְרָכָה; וְשֵׁם רְשָׁעִים יִרְקָב` (משלי י:ז) | equivalent | שמו של העושה טוב נזכר אחרי מותו. מוטיב משותף. |
| B2.93 | r(m)t.pl ns =sn jn jws,w ḏꜥr | בני האדם – לשונם; הפלס הוא הדורש | `פֶּלֶס וּמֹאזְנֵי מִשְׁפָּט לַיהוָה` (משלי טז:יא) | equivalent | הפלס והמאזניים, שני כלי השקילה; ובמשלי, כאן, הלשון היא הנבחנת. מוטיב משותף. |
| B2.100 | jr ḫwd ẖr =f nn ms.w.[pl] =f | העשיר בו – אין לו ילדים, | `לֹא נִין לוֹ וְלֹא-נֶכֶד בְּעַמּוֹ` (איוב יח:יט) | equivalent | הרשע שאין לו זרע ויורש. מוטיב משותף. |
| B2.104 | m jhm n ḫꜣḫ =k m nmꜥ m sḏm n | אל תאט – לא מיהרת; אל תצדד; אל תשמע | `לֹא תַטֶּה מִשְׁפָּט לֹא תַכִּיר פָּנִים` (דברים טז:יט) | equivalent | איסור משוא הפנים על השופט. מוטיב משותף. |
| B2.121 | ⸢n⸣[t]f [m](w)t nḥi̯.y mꜣ =f n jyi̯.y =f | כזה הוא המוות, שמשתוקקים לחזות בבואו, | `הַמְחַכִּים לַמָּוֶת וְאֵינֶנּוּ; וַיַּחְפְּרֻהוּ מִמַּטְמוֹנִים` (איוב ג:כא) | equivalent | המוות המיוחל שמתמהמה לבוא. מוטיב משותף (השוו גם "שיחת האיש עם הבא שלו", `../17-שיחת-האיש-עם-הבא-שלו/`: "המוות לפני היום"). |
