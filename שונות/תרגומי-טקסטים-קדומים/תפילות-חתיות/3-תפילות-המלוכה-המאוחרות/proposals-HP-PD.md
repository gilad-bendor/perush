# Proposals and progress – HP and PD (Round 10 run 4, translator of HP + PD)

For the coordinator to merge into `project.md` (Progress, Proposals). Written beside the MW/MK/UT translator, who works in
the same folder: I edited none of their files nor `project.md`.

## Progress
- **HP** (CTH 383.1–2, Ḫattušili III and Puduḫepa): 200/200 entries, `annotated-HP.rtl.md`; intro
  `translation--intro-HP.rtl.md`. `verify HP --strict`: 0 problems.
- **PD** (CTH 384.1–3, Puduḫepa): 190/190 entries, `annotated-PD.rtl.md`; intro `translation--intro-PD.rtl.md`.
  `verify PD --strict`: 0 problems (one listed repeated-line difference, justified in the entry: PD 1:86 `ša` is a
  broken word, GI 3:59 reads `של?`).
- `check_bible_quotes.py` on the four files: 0 problems.
- The three review passes done on both keys (fidelity: brackets, rank-3 disagreements; consistency: lexmap by lemma,
  HP ↔ PD ↔ MK; Hebrew, and a script scan of notes and intros for the reserved words).

## Proposals

### Round 10 run 4, translator of HP + PD
**The vow.** PD has **no** *malt-* / *maltešnar*: Puduḫepa's promises (PD 1:119–1:120 to Lelwani, 1:131 Zintuḫi, 1:142
Mezzulla, 1:161–1:163 the Storm-god of Zippalanda) are plain conditionals, *mān* … *-ši* / *-ti* (2sg present) … *iyami*
/ *peḫḫi* (1sg present) = `ואם … – אעשה / אתן`. So `נדר` stays out and no licence is needed now; the [absent] is recorded
at PD 1:119 (with 1 Sam 1:11, 1 Sam 6:5). **Proposed licence for later texts** (Puduḫepa's vow tablets, CTH 584–585, if
ever taken): `נֶדֶר` / `נָדַר` licensed only by *maltešnar* / *malt-* (licence regex `malt`), since that is the Hittite vow
term proper; until then `הבטחה` / `הבטיח` for any other promise word.

**Fixed strings (copy byte for byte):**
- The Sun-goddess's address (HP 1:1 = PD 1:1, 1:58): `לאֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה, גבירתי, גבירת ארצות חַתִּי, מלכת
  השמים והארץ`; the goddess in the feminine (`אַתְּ`, `אֲמָתֵךְ`), the Storm-god of Zippalanda in the masculine
  (`אֲמָתְךָ`, `הוֹדַע`, `הַגַּע`, `הֵעָנֵה`). DINGIR-LIM / DINGIR-LUM of a goddess `אֵלָה` / `הָאֵלָה`, of a god `אֵל`.
- `חַתּוּשִׁילִי, עבדך, (ו)פּוּדוּחֶפָּה, אֲמָתֵךְ, טענה כך עשו:` (HP 1:8); `… אני, פּוּדוּחֶפָּה, אֲמָתֵךְ, טענה עשיתי:` (PD
  1:58, 1:136); *arkuwar ēššaḫḫi* `טענה אני עושה` (PD 1:157).
- The refrain `את זה, אֵלַת־הַשֶּׁמֶשׁ שֶׁל אֲרִינָּה, גבירתי, אַתְּ יודעת.` (*n=at … šakti*, PD 1:15 = 1:38 = 1:78; HP 1:89
  as a question `לא [יודעת]?`).
- *kāri tiya-* "give in, comply" = `הֵעָנִי לי!` (PD 1:59 = 1:64), `הֵעָנֵה!` (1:150), `נַעֲנֶה` (1:62); the proverb `"לאשה
  שעל הַמַּשְׁבֵּר הָאֵל נַעֲנֶה."` (PD 1:62; *ḫarnau-* "birth-stool" = `מַשְׁבֵּר`, [equivalent] Isa 37:3, Hos 13:13).
- The intercessor chain (PD 1:127–1:159): *parā arnu-* `הלאה הַגִּיעִי` / `הלאה הַגַּע` / `הלאה מַגִּיעָה` (P3 *arnu-* `הִגִּיעַ`);
  *tarkummai-* `הודיע` (KZ); *parranda memai-* `מעבר אומרת` (IN *parranda* `מעבר`); *uwainu-* "make pitiable" `עשה
  עלובה` (PD 1:139, 1:141, 1:152, 3:5; `רחמים` is *genzu-*'s); *ištamašš-* … *UL waḫnu-* `שומעים … לא מסובבים`.
- The Nerik argument, identical in both keys: *SAG.DU … ZI … uššaniške-* `את ראשי (ו)את נפשי הייתי מציע למכירה` (HP
  1:101; PD 1:32, 1:154 3rd person); *wete-* `בנה` (`בחזרה בנה`); *dariya-* "toil" `עמל` (HP 1:118, 1:137; PD 1:153);
  *tarḫ-* `גבר` (HP 1:104, PD 1:18, 1:25: SH's `גבר`; HP 1:104 moved from my draft's `ניצח`); *šarā dā-* `לקח למעלה`
  (HP 1:5, PD 1:9); *ZI-anza ēšta* "was (the deity's) wish" `בנפש היה` (HP 1:17–1:47, 1:67; Gen 23:8 `אִם יֵשׁ אֶת
  נַפְשְׁכֶם`); *karū* "already" `לפנים` (F2), *DINGIR-LIM-iš kišat* "died" `נעשה אֵל`; *IŠTU SAG.DU-ŠU* `בראשו`.

**New renderings (lemma → Hebrew, lines):** *tapar-* (Luw.) `משל` (HP 1:2; Luwian 3sg *-ti*), *tapariya-* "decision"
`החלטה` (HP 1:26, 1:35, 1:42, 1:52); *zuppari-* `לפיד` (HP 1:1, SI); *šallakartai-* `העליב` (1:10); *tepnumar* `השפלה`
(1:17, 1:19); *kuwatqa* `באופן כלשהו`; *arnummar* `ההגעה` (1:35, 1:38: the transfer of the gods); GEŠPU-*aḫḫ-* `כפייה`
(1:36); *weritešš-* `נבהל` (1:39, HE); *ḫarga-* / *ḫarganna-* `אובדן` (HP 1:46, 1:49; PD 1:43; not `אבדון`, the Bible's
netherworld); *antuḫšatar* of a household `הפמליה` (HP 1:45; PP's `האוכלוסייה` is a land's: a split by sense);
*appezzi-* `האחרונים`; *kariyašḫa-* "consideration, compliance" `התחשבות` (HP 1:69, 1:129–1:130; UL 2:101 has
`חנינה`, reserved here by P0 – the lead may align UL); *pašiḫai-* `מעך` (UL); *kurkurimma-* `חשש` (1:111);
*warḫueššar* `סבך`; *ašešanu-* `הושיב` (GI); *uda-* `הביא`; *NÍG.TUKU* `עושר`; *daḫanga-* `הַדַּחַנְגָּה` (transcribed);
*šai-* "seal in" `סגר` (1:130; not *šāi-* `זָעַם`); *waškuwan-* `משגה` (1:157); *weriya-* part. `מוזעק` (EL `הזעיק`);
*išḫanattalla-* `קרוב־הדם` (HP 2:33; `גואל הדם` kept out, root גאל reserved); *ḫuwappa-* `המזיק` (2:6; `רע` is
*idālu-*'s); *takšan* `יחד`; *dammešḫa-* `עושק`; ÙMMEDA `הָאֹמֶנֶת`; *duškiya-* `שימח`; *imma* `אכן` (IN, SH).
PD: {d}*ḫepat* `חֶבַּת` (the name row); *arallai-* `צירף` (PD 1:10; `צירף` is SH's *ḫarp-* "join" too – same sense, two
verbs: for the lead); *pul-* "lot" `בהגרלה` (PD 1:11: `גורל` reserved); *ḫap(p)-* mid. `הוקצה`; *pittalai-* `הפקיר`
(AS); *ḫantezzi-* `הראשונים`; *annalli-* `הקודם` (PD 1:6, 1:55, with MK 58); *ištapp-* `סגור`; *ḫazziwi-*
`עבודת־פולחן` (AA); *parḫ-* `רדף`; *aggatar* "death" `מיתה` (PD 1:44; a man's *ḫinkan* `מוות`, SH); *tuḫš-* `נקטע`;
*daḫušiyai-* `שתק`; *wek-* `ביקש`, *wekuwar* `בקשה`; *ḫarp-* mid. `הצטרף` (IL; PD 1:98, 1:156, with F18 `בטובה`);
*aršanattalla-* `המקנא`; *išpar-* with GÌR "trample" `רמס` (AS *išpar-* "spread" `פרש`: split by sense); *kanganu-*
"weigh" `שקל`; *mašiwant-* `כגודל`; ALAM `פסל` (P3); *ḫašša-* `נכדה`, *ḫuḫḫa-* `סב`, *ḫanna-* (grandmother) `סבתא`;
TUDITTUM `סיכה`; *unuwašḫa-* `תכשיט` (IN); {KUŠ}ARITUM `מָגֵן`; MA.NA `מָנֶה`; NAM.RA `שבויים` (HL1);
*maninkuwant-* `קצר`; {MUNUS}É.GI4.A `כלה`; DUMU.LUGAL `נסיך`; *kanešš-* `הכיר`.
Names: `קָטַפָּה` (Katapa, HP 1:91, PD 1:28), `פּוּפּוּתַנָה` (Puputana, PD 1:163), Ḫakpiš `חַקְפִּישָּׁה` (as MW 75).

**P2 / P3 rows checked against HP and PD:** confirmed – *arkuwar* `טענה` (HP 1:8, 2:4 `טוען`; PD ×5), *genzu-* `רחמים`
(HP 1:51), *genzuwai-* `רַחֲמִי!` (HP 1:138), *waštul* / *wašta-* `חטא` (HP 1:124–1:131), *ḫanna-* `דן` (HP 1:50, 2:2),
DI / *DINU* `דין`, *šarnink-* `פיצה` (HP 1:58, 1:62; PD 1:151), *ḫandandatar* `יושר` (PD 1:126), *tuliya-* `אספה` (HP
1:154–1:164, PD 1:70), *lingai-* `שבועה` (HP 2:23), *šanḫ-* `דרש` (HP 1:119, 1:126; PD 1:19, 1:21), *idālu-*
`רע` / `הָרָעָה`, *kartimmiya(tt)-* `זָעַם` / `זַעַם`, *tamašš-* `לחץ` (HP 1:112–1:113), *aššul(i)* `בטובה`, *parkunu-*
`טיהר` (PD 1:51), *naḫḫ-* `ירא` (PD 1:76, 1:83), *nakki-* `נכבד` (P3; HP 1:156), *nakkiyatar* `כובד` (HP 1:7, 1:64; KU),
GÉME-KA `אֲמָתֵךְ` / `אֲמָתְךָ`, GÉME-KUNU `אֲמַתְכֶם`, DUMU.NAM.LÚ.U19.LU / DUMU AMILUTTI `בני האדם` / `בן־אדם`,
*arnu-* `הִגִּיעַ` (P3), *uda-* `הביא` (P3), ALAM `פסל` (P3). Not in HP / PD: *ḫinkan* "plague", *ariya-*, *takšulai-*,
*peran tarna-*, {LÚ}SIPA, *walliya-*, *mugai-*, *duwaddu*.

**Gate and name bugs (escaped, never written around):** (1) the Storm-god name row `\{d\}(?:im|10|…)` fires on the
name Urḫi-Teššub ({m}urḫi-{d}10-up / {d}IM-up: HP 1:65, 1:107; PD 1:35, 1:102) – exclude `urḫi-\{d\}`; (2) the `מגדל`
gate (SR's tower) reads the participle of *šallanu-* "raise" (`מגדל`, HP 1:134; UL 1:6 has the same word) – license
it by *šallanu-* or limit it to AN.ZA.GÀR lines; (3) PD's {d}*ḫepat* matches only the old row `חֶבַּת` (I followed it;
the corpus might prefer `חֶפַּת`, since HPM and P1 transcribe *p*); (4) the `ירא` gate passes `יֵרָאוּ` "they will be
seen" (HP 1:164) only because `יראו` is missing from its word list – fine here (*auš-*), but the list may want it.

**Rank-3 disagreements worth the lead's eye:** HP 1:2 (*taparti* is Luwian 3sg: my draft's 2sg corrected to HPM's);
HP 1:16 / 1:34 (*šakta* 2sg: "you who knew", not a question); HP 1:50 (`עליו` "about him", the son); HP 1:59 (2sg
mid. `אַל תמשכי`); HP 1:126 (HPM supplies a negation that the composite lacks: we read a question); HP 1:98 (*šer
daḫḫun* `עליי לקחתי`, HPM "took [the city]"); HP 1:43 *wet* (`*לימים*`, as HPM "später"; PP keeps "came").

**Cruxes:** HP 1:4 *IŠTU ŠA* (`מאשר ל…`); HP 1:73 *GAB-i pašiḫai-* ("rubbed it on your breast"); HP 1:88 *IKTAŠAD
… šakuwašš[a-]*; HP 1:92 *-za memai-* "accept" (`לא אמרתי (כן)`); HP 1:130 *:yašḫanduwanti* (`הנאמן`?); HP 1:159
*EGIR-an ar-* (`מאחוריו עומד` = takes care of it); HP 2:15 / 2:34 *tāišten* pret. or imp.; PD 1:4 the "cedar land";
PD 1:11 *pulaz … ḫaptat*; PD 1:69, 1:75–1:77 (broken); PD 1:103 *maninkuwantaš* ("of short [life]").

**Parallels for the index:** HP 1:5–1:6 – 1 Sam 2:7, Ps 113:7 (the deity who raises and casts down); HP 1:7 – Deut
32:8–9 (the land taken as the god's portion); HP 1:8 – Job 13:6 (the plea as a case); HP 1:14 – 1 Kgs 15:13 (the
queen mother deposed); HP 1:17 – Gen 23:8 (`אִם יֵשׁ אֶת נַפְשְׁכֶם`); HP 1:58 – 1 Kgs 2:33 (paid on his head); HP
1:59 – 1 Kgs 21:29, 2 Kgs 20:19 (not in my days) [divergence]; HP 1:97 – Ps 40:3 (brought up from the depths); HP
1:100 – Amos 9:14; HP 1:101 – Judg 12:3 (life in one's hand); HP 1:116 – Num 23:10; HP 1:117 – Ps 8:5; HP 1:119 – 1 Kgs
3:11 (wealth not sought); HP 1:124 – Lam 5:7 [divergence]; HP 1:127 – Mic 7:19, Isa 38:17 (sin cast away); HP 1:135 –
Exod 2:9 (the nurse's wage); HP 1:138 – 2 Kgs 20:6 (for the city's sake); HP 1:160 – Ps 82:1 (the assembly); HP 2:33 –
Num 35:19 (the blood-avenger). PD 1:8 – Deut 32:9; PD 1:11 – 1 Chr 24:5 (priestly lots); PD 1:62 – Isa 37:3, Hos 13:13
(the birth-stool); PD 1:67, 1:115 – Ps 21:5 (life and length of days for the king); PD 1:73 – 1 Chr 29:9 (`בְּלֵב
שָׁלֵם`); PD 1:103 – Job 14:1 (`קְצַר יָמִים`); PD 1:106 – 2 Chr 19:7 [divergence: gods that can be bribed]; PD 1:114 –
Deut 8:3 (life from the god's mouth); PD 1:119 – 1 Sam 6:5 (golden images to the god who strikes), 1 Sam 1:11 (a woman's
conditional promise, "your maidservant") [absent: no vow word]; PD 1:122 – Song 8:6 (the seal on the heart); PD 2:10 –
2 Sam 7:13 (the throne of kingship).
