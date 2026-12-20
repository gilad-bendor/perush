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
- **The boat words:** **ḥmw (tla105300) `מָשׁוֹט־הַהֶגֶה`** (PH 12,5; AM's `משוט` ×3 for the finalization); ḥmy (tla105210)
  `הַגַּאי`; sbn (tla131760) `נִסְחַף` (UN's `זחל` of a gliding snake: a split by sense); ḥtꜣ `מִפְרָשׂ`; sgrg `קוֹרוֹת־הַמִּפְרָשׂ`;
  ḫt "mast" `תֹּרֶן` (ḫt "wood" `עֵץ`: split); dp.t `סְפִינָה`; mnj `הֶעֱגִין` (corpus); bgꜣw (tla58010) `הַנִּטְרָף`.
- **Justice and wrong:** mꜣꜥ.t `אֱמֶת`, *jri̯ mꜣꜥ.t* `עשה אמת`; **grg (tla168040) `כָּזָב`** – the corpus's precedent (TB 7,4,
  §11.3), not §15.3's `שֶׁקֶר` (which §11.3 keeps for ꜥḏꜣ): for the coordinator; **jy.t (tla21340) `פֻּרְעָנוּת`** (PH's
  `(הרעה) הבאה` ×2 reads badly in "officials do jy.t": a split for the finalization); jw (tla21990) `פֶּגַע`; ḏw.t `רָעָה`;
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
- grg `כזב` (corpus) against §15.3's `שקר`; jy.t `פורענות` against PH's `(הרעה) הבאה`; ṯꜣi̯ / nḥm both `נטל`.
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
4. ḥmw (tla105300) `מָשׁוֹט־הַהֶגֶה` (AM's `משוט` for the finalization); ḥmy (tla105210) `הַגַּאי`; sbn (tla131760) `נִסְחַף`.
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

## Parallels index
