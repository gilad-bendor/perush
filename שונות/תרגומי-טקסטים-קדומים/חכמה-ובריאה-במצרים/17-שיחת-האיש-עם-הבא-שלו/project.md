# Project 17: The Dialogue of a Man and his Ba (`שיחת האיש עם הבא שלו`)

## Scope (Round 10 run 3, 2026-12-21)
The whole papyrus (KEY BA, 164 lines): the fragments of its lost opening (pAmherst 3), the dispute with the ba, the
ba's two parables, the four poems ("my name reeks", "to whom shall I speak today?", "death is before me today", "he who is
yonder"), and the ba's last word. Middle Egyptian, 12th dynasty (c. 1850 BCE), a single manuscript.

## Base text
AED-TEI (TLA 2018, CC BY-SA 4.0): pBerlin 3024 + pAmherst 3. Labels: `../renderings.md` §15.1.

## What to look for (check the transliteration)
- The ba (not a "soul": the person's power to move and appear after death), the West, burial, the fear of a death
  without a tomb, the debated reading of suicide (fire? the "going over"?); the refrains.
- Bible: Job 3 and 7:15–16, Qoh 4:2–3, 9:4, Ps 88, Jer 9:3–5 (no friend to trust), 1 Kgs 19:4 – motifs, said so.

## BA AmF–155 (the whole text; Round 10 run 3, translator 2, 2026-12-20)

### Scope
All 164 base lines: the pAmherst 3 fragments (`AmF`, `AmL1`–`AmL4`, `AmJ-K.1`–`AmJ-K.4`, in the base's order), `x+1`, `2`–`155`.
pBerlin 3024 is well preserved from line 2 on (lacunae in 2, 8, 14, 28, 38–40, 48, 106); the fragments are a few words each
and are translated as they stand, `[…]` for the rest, nothing restored. Nine `## ` sections: the fragments; the man's
complaint (2–30); "you are no man" and the promise of burial (31–55); the ba's answer (56–67); the two parables (68–79,
80–85); the four poems (86–103, 104–129, 130–141, 142–147); the ba's last word and the colophon (148–155).

### Sources consulted
The AED-TEI base and the TLA's German (`tr BA`, read after drafting each section and quoted in every entry); the corpus
precedents (`lexmap`, `freq BA`, `grep --all`), `renderings.md` §15 and §15.6.1–§15.6.2 (PE). Modern translations known
from memory (Lichtheim AEL I; Allen 2011; Parkinson 1997) only as "the usual reading" or "others", never quoted.

### Decisions
- **The ba** `הַבָּא` ★ (with suffix `הַבָּא שלי`; "another ba" `בָּא אחר`), never `נפש` / `נשמה`; a first-occurrence note at 4.
- **The four refrains**, fixed after reading every copy and copied byte for byte (a split copy keeps each word in its line):
  P1 *m=k bꜥḥ rn=j m-ꜥ=k r stj X* `הנה, מבאיש שמי בגללך יותר מריח X` (87–102; 98–102 drop *stj*: `יותר מ־X`);
  P2 *ḏd=j n m mjn* `למי אוֹמַר היום?` (103–129; *ḏd* = `אמר` per §4, vocalized `אוֹמַר` so it is not read as the participle;
  104/105 split as the papyrus does: `אוֹמַר` / `למי היום?`); P3 *jw mwt m ḥr=j mjn mj X* `המוות לפניי היום, כמו X` (130–140;
  *mj* = `כמו`, not §3a's `כְּ`, because the papyrus breaks the refrain after *mj* in 136 and 138); P4 *wnn ms n.tj-jm m X*
  `אכן, יהיה אשר־שם X` (142–145). The minor refrain *sḏdm=k ky bꜣ* `ותקניא בָּא אחר` (44, 46, 49), the speech headings
  `ופתחתי / את פי אל הַבָּא שלי, לענות על אשר אמר:` (3–4 = 85–86; 55 in the third person) and `אשר אמר לי / הַבָּא שלי:` (30–31 = 147–148).
- **bꜥḥ** (tla55080) `הִבְאִישׁ` (participle `מבאיש`): the natural Hebrew and an exact [equivalent] of Ex 5:21 / Gen 34:30
  (a name or "smell" made to stink); alternatives `מסריח` (ḫnš is `הסריח`, §14.5.6), `נמאס` (sense, not image). **stj** `ריח` (corpus).
- **ms** (tla74800) `אכן`; therefore ḥm (151) `אך` (UN3), nḥm-n (34) `ודאי` (SI B46), tr (31) `האמנם` (UN5).
- **n.tj-jm** "he who is yonder" `אשר־שם` (NU9) and its counterpart **ḥrj-tꜣ** "the survivor, one on earth" `אשר־על־הארץ` (42, 64; new).
- **nṯr ꜥnḫ** `אל חי` (142): the plain words (*nṯr* `אל`, *ꜥnḫ* `חי`); tagged [divergence] Ps 42:3 / 84:3.
- **Follows PE (§15.6.1–2):** spr `עתר` (146), grg `כזב`, ḥꜥḏꜣ `בזז`, jw (tla21990) `פגע`, wꜣ.t `אורח`, nwy `גאות`, sn.nw `עמית`,
  wsf `התרשלות`, ḫsf `הדף` (§14.6), sꜣḥ tꜣ `ייגע בארץ` (PE B1.326), Ḫntj `חֶנְתִי`, ꜥwn jb `בוצע` (PH, PE), dmj `נמל`.
- **Splits by sense (recorded at the lines):** ḫꜣꜥ `השליך` (13, 58; corpus `עזב`); ḥtp `המרצה` (23, transitive; `נח` / `נוח` 108);
  wꜣḥ `מתמידה` (22) / wꜣḥ jb `הנח את לבך` (51); wdn `כבד` (28) / `זבח` (149); dmj (tla179330) `נמל` (38, 154) / `עיר` (102);
  sꜣi̯ (tla126200) `יצייד` (54; corpus `שבע`); jhm `דחק` (18, 49; PE B1.56 `לא תאט`); jni̯ m `פנה אל` (117, 124; corpus `הביא`);
  ḥwi̯ `מכה` (129) / `כבוש` (137, "trodden").
- **Gated words avoided:** `העצבה` (57 sjnd = `הדאבה`), `נמחקו` (119 ḥtm = `נשמדו?`), `רוח` for mḥ.yt (72 `הצפון`), `מרד`
  (sbj's) for bštw (102 `התקוממות`), `צדיקים` (122 mꜣꜥ.tj = `אמיתיים`), `שחת`, `בער` (13 `לשרוף`).
- **Departures from the TLA:** 2–3 (the unidentified word left `…`); 43–45 njꜣj `צינה?` (TLA "fan"); 89 sbn.w `דגה` (TLA "catfish");
  136 tḫ.t `השכרון` (TLA a place name "Paradies, Trunkenheitsland"); 119 ḥtm `נשמדו?` (corpus) for "ausdruckslos (?)".

### Open decisions for the user
- 13 "on the fire": suicide by burning, or an image? The note gives both; the line is literal.
- ꜥq-jb `מקורב־לב` (114, 124, 128) is new (built on PH's ꜥq `מְקֹרָב`); `איש־סוד` was the alternative.
- The refrain P2 `למי אוֹמַר היום?` keeps ḏd = `אמר`; the familiar Hebrew "אל מי אדבר היום" would break the corpus rule (mdwi̯ = `דבר`).

### Progress log
- Drafted in seven saved sections (fragments+2–30; 31–55; 56–79; 80–103; 104–155), `fill` and `verify BA` after each; `tr BA` read
  after drafting and a תרגומים bullet added to every entry (163 + AmL4, which the TLA leaves untranslated).
- Pass (a) fidelity: 17–19 restructured after the TLA (vocative "my ba," + "too foolish to"), 30 `בעד` removed (not in the
  Egyptian), 31 "you are no man!" (the *n … js* negation is a statement), 32/78 the prospective of mḥi̯ (`תדאג`, `אדאג`), 34–35
  "these are for the ground", 73–74 "Re enters and comes forth; and his wife and children perished", 76 past `לא בכיתי`,
  97 "more than sitting under …", 103 "when his (the ruler's) back is seen"; brackets of 39 and 43 corrected.
- Pass (b) consistency: the refrains checked by script against the transliteration (all copies identical); line 6 wsf aligned to
  PE (`התרשלות`); every new word grepped (`grep --all`, `lexmap`).
- Pass (c) Hebrew: the generated `translation-BA.rtl.md` read through; headings adjusted.
- `verify BA --strict`: 0 problems; `check_bible_quotes.py` on the annotated, intro and translation files: 0 problems (every
  verse printed with `--show` before quoting).

### The text on its own terms
- The person is plural: the man argues with his own ba as with another being, and calls it "my brother" (52); the ba answers
  in the same word (149). Unique in ancient literature (4, 52, 148–149).
- The ba needs a body and a tomb to "alight" on (*ḫni̯*: 37, 51, 153): without burial it is homeless; hence the man's promise of
  burial, coolness, water and shade, which will make "another ba" envious (43–49).
- The dispute is framed as a lawsuit before Thoth, Khonsu, Re and Isdes (23–29): the man pleads against his ba.
- The ba's scepticism about burial: the granite pyramids' offering-stones are as empty as the unburied dead on the riverbank,
  where only the fish talk to them (60–67) – a startling voice inside a culture of tombs.
- The "happy day" (*hrw nfr*, 68): the harpers' carpe diem, illustrated by two dark parables (68–85).
- The name is part of the person and can "stink" (P1, 86–103); death smells of myrrh and lotus (P3, 132, 135).
- Poem 2 is a lament for a world turned upside down (no brother, friend or "man of maat"; 103–129), the theme of Neferti and Ipuwer.
- Death as homecoming and release (P3: recovery, the trodden road, the captive's return, 130–141), and the dead as a living god
  in Re's bark (P4, 142–147).
- The reconciliation: the ba agrees that the man live on and die in his time; "then we shall make harbour together" (148–154).

### Key parallels
- 87: [equivalent] Ex 5:21 `אֲשֶׁר הִבְאַשְׁתֶּם אֶת רֵיחֵנוּ` / Gen 34:30 – the same image of a stinking name.
- 68: [motif] Qoh 9:7, 9 – enjoy life before death (the harpers' songs, Siduri).
- 60: [motif] Job 3:14 `הַבֹּנִים חֳרָבוֹת לָמוֹ` – the useless tombs of the great; 63: Ps 49:12.
- 103–129: [motif] Jer 9:3–4, Mic 7:2, 5, Ps 12:2, Ps 41:10, Ps 88:19 – no brother or friend to trust.
- 130, 141: [motif] Job 3:18, 21; Qoh 4:2 – death longed for as rest and release.
- 142: [divergence] Ps 42:3 `לְאֵל חָי` – the same words for the dead made god.
- 52: [motif] 2 Sam 18:18 – the heir who keeps the name alive; 77: 2 Sam 12:23 – no return from death.

### Lines shared with other texts
- 155 (with 154's end): the colophon `בא הוא, מתחילתו עד קצו, כפי שנמצא בכתב.` = SI B311, PH 19,9 (byte for byte, split over two lines).
- 55: `חלקת־האל` (§12.4.4). Within BA: 4 = 86 (+ `הנה,`), 12 = 19 ("אל המוות טרם באתי אליו"), 105–106 = 112, 103 = 117 ("האחים רָעִים").

### Proposals for the shared renderings
- bꜥḥ (tla55080) `הִבְאִישׁ` / `מבאיש`; stj (tla148990) `ריח` (stench and scent alike).
- bꜣ with a suffix: `הַבָּא שלי`; ky bꜣ `בָּא אחר` (vocalized: the trap).
- n.tj-jm (tla89900) `אשר־שם`; ḥrj-tꜣ (tla108880) `אשר־על־הארץ`.
- ms (tla74800) `אכן`; ḥm (tla104600) `אך`; tr (tla172720) `האמנם`; nḥm-n (tla650030) `ודאי`.
- ꜥq-jb (tla41260) `מקורב־לב`; mꜣꜥ.tj (tla500312) `אמיתי` (`צדיק` never); nḫt-ḥr (tla854612) `עזות־הפנים`; sf (tla851877) `עדינות`.
- sḏdm (tla150990) `הקניא`; njꜣj (tla650032) `צינה?`; mr.yt "crocodiles" (tla650038) `יושבי־הגדה` (mr.yt "bank" tla72540 `גדה`).
- qrs (tla161950) `קבורה`, qrs (tla161980) `ארון`, ḥꜣ.t (tla100280) `קבר`, ẖꜣ.t (tla122220) `גופה`.
- nḥꜣ.t-jb (tla86010) `מרירות־לב`; sjnd (tla128490) `הדאבה`; rm.yt (tla94200) `דמעה`; mꜣjr (tla67180) `מסכנות` (KP; NU9 `הדך`: a split for the finalization).
- nḫ.wt (tla87000) `קובלנה` (KH); ẖꜣꜣ (tla650052) `יתד`; ꜥḫ (tla40500) `כירה`.
- Names: Ḫnsw `חוֹנְסוּ`, Jsds `אִסְדֶּס`, nḥp.w `נֶחֶפּוּ` (transliterated epithet).

### Lessons for the guidelines
- A refrain that the papyrus breaks in different places (P2: after *ḏd=j*, after *n m*, or whole) should be fixed so that most
  split copies are byte-identical substrings of the whole; list the copies by script from the transliteration before
  choosing, and note the one split the Hebrew order cannot keep (BA 104/105).

## Parallels index
