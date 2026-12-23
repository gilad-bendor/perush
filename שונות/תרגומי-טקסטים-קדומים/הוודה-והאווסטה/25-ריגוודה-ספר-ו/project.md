# 25-ריגוודה-ספר-ו – the Rigveda, Book 6, whole (RV 6.1–6.75)

Part of the Vedic and Avestan corpus (`../corpus.md`); renderings `../renderings.md` (binding; Book 6's pre-set terms: §5.13, its names: the §3.1 rows marked "(RV 6)" –
the "(RV 7)", "(RV 2)", "(RV 3)", "(RV 4)" and "(RV 5)" rows apply here too); brief `../translator-brief--vedic.md`; the shared prompt `translator-prompt.md`.
**Books 7, 2, 3, 4 and 5 are the models**: their Hebrew for every lemma they fixed binds this book (`freq`, `lexmap`), and so do the harmonizations of 2026-11-13,
2026-11-15, 2026-12-19, 2026-12-22 and **2026-12-23** (renderings §11.22, §11.28, §11.45, §11.55, §11.67, §11.69; the Rigveda's reserved root חטא, `פשע`, `סליחה`, `וידוי`,
`חרון`: §7.4; the prohibitive `אַל` always vocalized; *bráhmaṇas páti* `בְּרַהְמַנַסְפַּתִי`; the sun masculine; *bráhman* `נֹסַח`).

## Scope
The whole of Book 6 (the *maṇḍala* of the Bharadvājas): **75 hymns, 765 stanzas, 2,919 pādas** (VedaWeb's Zurich text). Round 12 run 1 (2026-12-23 →), candidate
`iran-india-05` of `../../translation-program.md`.
- One KEY per hymn, `RV6.1` … `RV6.75`; one annotated file per hymn, `annotated-RV6.<n>.rtl.md`, with its `translation--intro-RV6.<n>.rtl.md`; the builder makes
  `translation-RV6.<n>.rtl.md` and this project's `translation.rtl.md` (the whole book, in order; head: `translation--head.rtl.md`). `RV6` = all of Book 6 and `RV6.1-6` = a
  range, in `verify`, `build`, `freq` and `convert`.

## Base and tools
- Base: VedaWeb, the Zurich text with its human-made morphology (CC BY 4.0), `../../sources/VedaWeb/rv_6.<nnn>--zurich.tsv` (made by `vedic_tools.py convert RV6` from
  `rv_book_06.tei`, downloaded 2026-12-23 from raw.githubusercontent.com). Line unit: the pāda (`1a`). **Counted before the first line:** 2,919 converted rows = the TEI's
  2,919 `_zur_` lines; 75 hymns, 765 stanzas (= the plan).
- Dictionaries: Grassmann (`gra`), Monier-Williams (`mw`). Rank 3 (after drafting): `tr` (Griffith, Grassmann, Geldner, Elizarenkova, Renou), and **Jamison's commentary on
  Book VI** (from the user's Google Drive, 2026-12-23; ©, git-ignored, quoted briefly and only from the file): `../../sources/Jamison--Rigveda-commentary/VI.1–29-9-25-26.txt`
  and `VI.30–75-9-25-26.txt`. No rank-3 wording from memory.
- Lemmas written with `~` by Zurich (*dyú* ~ *div*, *rayí* ~ *rāy*, *gáv* ~ *gó*, *gír* ~ *gīr*, *sá* ~ *tá*, *áhar* ~ *áhan*, *pánthā* ~ *path*) show "—" in `freq`: their
  Hebrew is fixed (`שמים`, `עושר`, `פרה` / `שור`, `שיר`, `יום`, `דרך` – check `lexmap` with the short form).

## Coordinator's notes (Round 12 run 1)
- Fixed before drafting (2026-12-23): renderings §5.13 (key terms and the drafts of the refrains), the 43 §3.1 "(RV 6)" names, the tool's Book 6 keys and project (`P25`).
- **The book's own repetitions** (by script, on the folded pādas): 6.4.8d = 10.7b = 12.6d = 13.6d = 17.15b = 24.10d (the family refrain); 6.2.11 = 14.6 (e also 15.15e);
  6.43.1–4c; 6.44.1–3cd; 6.53.5–7c; 6.53.7a = 8d; 6.1.12d = 74.2d; 6.15.3e = 16.33a; 6.16.29b = 36b; 6.19.9d = 35.2d; 6.23.3a = 44.15a; 6.29.5c = 37.5d; 6.48.16c = 59.8b;
  6.49.1d = 51.10c; 6.54.6b = 60.15b; 6.71.3d = 75.10d; 6.75.12d = 17d. **With other books:** 6.15.12 = 7.4.9; 6.19.11 = 3.47.5; 6.45.27 = 3.41.6; 6.47.13ab = 3.1.21cd; 6.48.7de = 5.23.4de;
  6.52.7 = 2.41.13; 6.60.8ab = 4.47.4ab, and some forty single pādas. `data` shows every identical and similar line of the corpus with the Hebrew already given: **the later copy copies the first**.
- **The parts** (one agent at a time; an independent reviewer reads each finished part, beginning with a blind reading of the source):

| Part | Hymns | Pādas | Content |
|---|---|---|---|
| 1 | 6.1–6.8 | 273 | Agni; the first refrains; Vaiśvānara 6.7–8 |
| 2 | 6.9–6.15 | 230 | **6.9 the light set inside, the poet's fear of the weaving**; Agni 6.10–15 |
| 3 | 6.16–6.18 | 266 | the long Agni hymn 6.16 (Bharadvāja, Divodāsa, Dadhyañc); Indra 6.17–18 |
| 4 | 6.19–6.24 | 276 | Indra; the named enemies and protégés 6.20; 6.21–22 the old and the new songs |
| 5 | 6.25–6.34 | 257 | Indra; **6.27 the question and the answer, the battle at Hariyūpīyā; 6.28 the cows** |
| 6 | 6.35–6.44 | 264 | Indra, the short hymns; the refrains of 6.43–44 |
| 7 | 6.45–6.47 | 277 | Indra; Br̥bu; **6.47: Soma, the wide world asked for, Indra of every form, the donors, the chariot and the drum** |
| 8 | 6.48–6.52 | 336 | 6.48 Agni, the Maruts, Pūṣan, Pr̥śni; the All-Gods |
| 9 | 6.53–6.61 | 270 | **Pūṣan 6.53–58**; Indra–Agni 6.59–60; **Sarasvatī 6.61** |
| 10 | 6.62–6.68 | 265 | the Aśvins, Dawn, the Maruts, Mitra–Varuṇa, Indra–Varuṇa |
| 11 | 6.69–6.75 | 205 | the pairs of gods, Savitṛ, Br̥haspati; **6.75 the weapons** |

### The commonest slips (kept by the coordinator from the reviews; read before every part)
Book 5's reviewers: a name in the nominative between two commas is heard as an address (`…, אִינְדְּרָה, …`: set it beside its verb); an imperative or jussive that reads as a past or as another word needs niqqud
(`הָבֵא`, `יֵדַע`, `יֵשֵׁב`); a request told as a fact in an intro; a second Hebrew for a lemma, or one Hebrew for two; a word added without `( )`; a dative "for me" made a possessive.

Part 1 (reviewer 1): an epithet between two commas heard as an address, and a vocative heard as a verb; bare words that read as another word (`הרעות`, `בכבדו`, `מונעות`); a verb's object
marker that differs from the older books (√*tr̥̄* `עבר את`).
Part 2 (reviewer 1): headings, contexts and intros that interpret beyond the lines (6.9: weaving = song is the commentators' reading); a word cut off from its verb; an injunctive between modal verbs rendered as a statement.
Part 3 (reviewer 1): an adjective or a relative clause cut from its noun attaches to the nearest name; an unmarked object is heard as a subject; a verb supplied although the next line has one; "only here" written without checking `gra`.
Part 4 (reviewer 1): an accusative without `את`; a word of the text put inside `( )` (*te* is in the text); a second Hebrew for a recurring word; images in the notes that the lines do not have.
Part 5 (reviewer 1): a verb supplied although the line before governs both objects; a vocative heard as another man's epithet; plene words with a second reading (`אמות` "mothers" / "forearms", `חפץ`, `גוויות`); an intro that states the commentators' view as the line's; a header that names a translation nobody compared.
Part 6 (reviewer 2, a fresh reader: 39 lines): a vocative after a noun is heard as its epithet; a genitive or particle (*te*, *ná*, *yád*, *ápi*) attached to the wrong word; objects without `את`; bare words with a second reading (`בעז` "in a goat", `לגדול`, `התקפים`); a heading that cuts across a tercet; an intro that tells a wish as a fact.
Part 7 (reviewer 2): a title that says more than the lines; a lost case or small word (*hí*); a second Hebrew where `lexmap` has one (*purūtáma*); a fixed word that says something else in its new line; a note that gives Jamison a view the commentary does not hold.
Part 8 (reviewer 2): a phrase or lemma already in `lexmap` rendered anew; an epithet or a relative clause landing on the wrong noun; a supplied word where the text has its own.
Part 9 (reviewer 2): imperatives without niqqud heard as a past; a vocative or a nominative next to the wrong noun; a judgement of tone told as a fact.
Part 10 (reviewer 2): a bare spelling that is another word; a vocative or an adverb landing on the wrong noun; √*dhā* middle rendered "put". The word note of *ná* "like" says `כמו`, not `לא` (≈ 100 notes corrected by script).
Part 11 (reviewer 2): a bare word heard as another; a relative without its person; a heading that names the thing before the line does.

### For the consistency pass (the coordinator's list)
**Settled on 2026-12-23 by the consistency pass (its section, below): every point of this list, by the coordinator's rulings, but these:** 1.32.6c keeps `עבר על` (another sense; the dossier's line); 6.64.6 = 1.124.12 waits for Book 1.
- `גדול־הָרֵעוּת` to be vocalized in 2.1.5b, 4.4.15d, 7.5.6b; transitive √*puṣ* `הביא לשגשוג` (3.55.19b) / `שגשג` (four lines); bare `מונעי־הרוח` in 4.33.1c.
- `בגדלך` 4.3.6a ("in your size"?); √*tr̥̄* with `על` in 1.32.6c, 3.24.1c, 3.34.1a, 7.4.5b: `את` where the sense is "cross".
- `אמותיו` "his mothers" (3.1.7d, 7.3.9c) is heard as "his forearms": vocalize or `אימותיו`.
- *dāmán* `נתינה` / "giver" (6.44.2b); *ardhá* `לחצי` (6.44.18d, 2.30.5d) / `צד` (4.32.1b, 6.27.5d); `תְּקָפִים` vocalized in 3.3.5c, 3.26.4a, 3.31.13d, 4.19.4b. **Parts 1–5 (reviewer 1 alone) get a second reading by a fresh agent, above all for the slips of part 6's list.**
- *prámati* `דאגה` (7.29.4d, 2.29.2a, 4.16.18c), heard as "worry"; *dādhāra* `החזיק` (6.44.24d, 6.47.4d) past, or present as in 3.59.1b.
- 2.40.5c `עזרו` without niqqud (6.52.16a has `עִזְרוּ`); 2.41.6b *dā́nunas pátī* `אדוני המתן` against `נטף` in Books 5 and 6.
- 3.42.6c, 6.53.9c `את חסד… אנו מתחננים` (hard Hebrew: both or neither); `ניזוק` / `אינזק` (10.18.13b) / `ינזק` (7.20.6a); `הַמַּלְמַד` vocalized in 4.57.4d?
- 4.34.10b bare `עושר אתם שמים`; 6.52.4a the Dawns masculine (6.64–65 feminine); 6.64.6 = 1.124.12, for the later Book 1.

<!-- The translators insert their sections here, above "## Parallels index". -->

## RV6.1–6.8 (part 1: Agni – the first minder of the thought 6.1, the refrain of the crossing 6.2, the axe and the smelter 6.3, the family refrain 6.4, the forest fire 6.6; Vaiśvānara 6.7–6.8; translator 1, Round 12 run 1)

### Scope
RV 6.1–6.8, 273 pādas (52 + 45 + 32 + 32 + 28 + 28 + 28 + 28), all drafted, built and verified.

### Sources consulted
Zurich text and morphology (VedaWeb); Grassmann and MW per new word. The lines and word notes of all eight hymns were on disk before `tr` or Jamison was opened. After that:
`tr` (Griffith, Geldner, Grassmann, Renou) and Jamison's commentary VI.1–VI.8. Every rank-3 wording quoted in the notes was matched by script against `tr`, Jamison's file or `gra`.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| **6.2.11 (= 6.14.6; e = 6.15.15e)** | see Proposals: **fixed strings** | three unaccented *tarema* = three main clauses, optative: `נעבור נא` three times, with `את` (7.59.2b, 7.32.15d, 7.65.3d; reviewer 1); 11c √*vī* takes things and gods alike (Jamison), against the double accusative of Geldner and Renou |
| **6.4.8d, the family refrain** | `נתבסם נא, בני־מאה־חורפים, רבי־גיבורים.` | **the §5.13 draft revised only in its hyphens**: *śatáhimāḥ* is a bahuvrīhi, nom. pl. masc., as 2.1.11c *śatáhimā* `בת־מאה־חורפים`; not the accusative of time *śatáṃ hímāḥ* `מאה חורפים` (2.33.2b, 5.54.15d) |
| 6.1.12d (= 6.74.2d) | `לנו תהילות־טוב טובות יהיו.` | *sauśravasá* (*su-* + *śrávas*) beside *bhadrá*: "good" twice in the source; 3rd-person imperative, no `נא` |
| 6.1.1a *manótar* | `נותן־הדעת הראשון` | as 2.9.4d; not "inventor" |
| 6.1.1cd | `עשית אותו … עוז, לגבור על כל עוז` | infinitive in *-dhyai* with its object attracted into the dative; *sīm* stays an open "it" |
| 6.1.5d | `אב, אם, בכל עת, לבני האנוש` | an identification, no "like" and no added "and" |
| 6.1.4b *āpan* | past `השיגו` | Geldner, Renou, Grassmann; Zurich and Jamison: perfect subjunctive |
| 6.2.3d *juhvé* | `נָסַךְ` (√*hu*, with Zurich, Geldner, Renou) | Jamison and Sāyaṇa: √*hvā* "has called" – strong; in the note |
| 6.2.7c *jū́rya* | `זקן` | √*jr̥̄*; Jamison's √*jvar* "to be enflamed" in the note |
| 6.2.9cd *dhā́mā*, *śíkvasaḥ* | `תחומיך … כורתים, (תחומיך) של המסוגל` | gen. with *te* (Geldner, Renou); Zurich and Jamison: nom. pl. |
| 6.3.1d *tyájasā … áṃhaḥ* | `מן המצוקה (הבאה) בעזיבה` | *áṃhaḥ* is an accusative where an ablative is expected; Geldner's "-sünde" is not in the word |
| 6.3.3c | `*כמו כוחותיו של חמוש (?)*` | opaque; *héṣasvataḥ* read as genitive (Lüders, Jamison) |
| 6.3.6a *práti vasta usrā́ḥ* | `לובש את הוורודות` | the transmitted accent (finite verb; Renou, Zurich); the emended formula *vásta usrā́ḥ* "at daybreak" in the note |
| 6.3.7d *dáṃ supátnī* | `(ב)בית – בעלות הבעל הטוב`, verb supplied | no emendation (Oldenberg *tán*; *dáṃsupatnī*) |
| 6.4.3a *dyā́vo ná* | `מתפעלים, כמו השמים` | nominative: the heavens marvel (Jamison), against Geldner |
| 6.4.5cd | `על איבות *הזממים (?)* / … *מתעקל־סביב בעיקולים (?)*` | nearly insoluble; close to Jamison (a race-course) |
| 6.4.7d *vāyúm* | `(כמו) את רוּחַ` | no emendation to *āyúm* (Geldner, Jamison) |
| 6.7.1d | `כלי בפה, הולידו הָאֵלִים` | "in the mouth" – whose is not said |
| 6.8.3a *mitró ádbhutaḥ* | `הרֵעַ הנפלא` (name licence) | the common noun, as 4.6.7c; Griffith and Geldner: Mitra |
| 6.8.3b *antarvā́vat* | `*פנימה (?)*` | Grassmann, MW "inwardly"; Jamison "pregnant", Renou "un domaine-caché" in note and footnote |

**Zurich tags read otherwise** (in the word notes): 6.1.2c *prathamám* (masc.), 6.2.9c *dhā́ma* (neuter pl.), 6.2.11a *naḥ* (dative), 6.3.3c (above), 6.8.4a *agr̥bhṇata* (3rd plural).

### Open decisions for the user
- 6.2.3d "poured" or "called"; 6.8.3b, whether the darkness is hidden or pregnant with light.

### Progress log
- Drafted 6.1 → 6.8 in one go, then rank 3, then the notes. What rank 3 changed: 6.2.9a, 6.3.1d, 6.3.3c, 6.4.3a, 6.4.3c, 6.4.5cd.
- Pass (a): mood by mood (14 optatives `נא`; subjunctives future; 6.1.12d without `נא`). Pass (b), by script both ways: 6.4.5b `חולף` → `הולך`, 6.8.4b `ניגשו` → `עמדו ליד` (5.63.3c), 6.6.6c `הלאה` → `החוצה` (7.56.20c).
  Pass (c): nominative names that sounded like an address moved beside their verbs (6.1.6a, 6.4.2b, 6.7.1b, 6.8.2d, 6.8.4d); imperatives that read as a past vocalized.
- `verify RV6.1-8 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### The text on its own terms
- The fire is the first to *mind* the poem, before the poet (6.1.1); it is father and mother without a "like" (6.1.5); men too get "names fit for the sacrifice" from it (6.1.4).
- Distress is a narrow place; one crosses enemies "like the narrow place" (6.2.4), and the hymn ends by crossing three times (6.2.11).
- The rescuer is himself "to be rescued, like a son" (6.2.7, against 6.1.5c). A house, not a man, lives a hundred years (6.2.5).
- 6.3 looks at a fire for six stanzas: a bitted horse, an axe's tongue, a smelter, an archer, a bird, a hoarse singer. By day terrible, by night a lodging.
- One root in four words: `הַלְהֵט, הלוהט ביותר, בלהט, רב־להט` (6.5.4d); 6.4.8 asks for paths "without a wolf".
- 6.6: the fire *shaves* the earth (√*vap*, the barber's verb) with horses let loose.
- The gods cry to the newborn fire as cows to a calf, and became immortal by *its* will (6.7.4); fire is a trough and a cup for them (6.7.1–2).
- The newborn fire *finds* the sun (6.7.5), and the sun is its measuring eye (6.7.6); in 6.8 the fire itself measures and unrolls heaven and earth like two skins.
- Mātariśvan brings the fire "from afar" (6.8.4): the hymn speaks of no theft and no punishment.

### Key parallels
Shared motifs of cultures that never met, never sources: father and mother, Ps 103:13, Isa 66:13 – and, nearer, the Hittite prayers to the Sun ("אב ואם אתה"); the god's track, Ps 77:20;
the land shaved, Isa 7:20; the forest fire, Ps 83:15; the tongue of fire, Isa 5:24; the shout at a beginning, Job 38:7; the measured heaven, Isa 40:12, Job 38:5; heaven spread like a skin, Ps 104:2;
light and darkness, Gen 1:4 (divergence: here the light does something *to* the darkness).

### Proposals for the shared renderings
- **Formulas (fixed; §8, F31 on):** `madema satahimah suvirah` → `נתבסם נא בני־מאה־חורפים רבי־גיבורים` (6.4.8d, 10.7b, 12.6d, 13.6d, 17.15b, 24.10d);
  6.2.11 = 6.14.6: `acha no mitramaho deva devan` → `אל האלים למעננו גדול־הרעות אל` (written `אֶל הָאֵלִים, למעננו, גדול־הָרֵעוּת, אֵל,`); `agne vocah sumatim rodasyoh` → `אגני אמור את הרצון הטוב של שתי המחצות`;
  `vihi svastim suksitim divo nrn` → `רדוף אחר שלום אחר דירה טובה אחר גברי השמים`; `dviso amhamsi durita tarema` → `את השונאים את המצוקות את המכשולים נעבור נא` (reviewer 1);
  `ta tarema tavavasa tarema` → `אותם נעבור נא בעזרתך נעבור נא` (also 6.15.15e).
- **§5.13, revised row:** the refrain's `בני מאה חורפים` → `בני־מאה־חורפים`.
- **First copies:** 6.1.12d → 6.74.2d. **Near-copies:** 6.1.11a / 6.4.6b `פרשת את שתי המחצות לרווחה בנהרה`; *sūno sahasaḥ* `בן העוז`.
- **New words:** *cétya* `ראוי־להבחנה` (a predicate, no article); *saparyéṇya* `ראוי־לשירות`; *jñubā́dh* `דוחק־ברכיים`; *prétīṣaṇi* `חותר־קדימה`; *āréagha* `שהרע רחוק ממנו`; *vasútā* `טוּב`; *sauśravasá* `תהילת־טוב`;
  *kṣaítavant* `של בעלי־יישובים`; *rajastúr* `עובר־המרחב`; *níśiti* `השחזה`; *vayā́vant* `עתיר־ענפים`; *śatā́yus* `בן מאה שנות־חיים`; *dyút* `הברקה`; *jū́rya* `זקן`; *trayayā́yya* `ראוי־לחילוץ`;
  *dróṇa* `עריבת־עץ`; *kŕ̥tvya* `רב־מעש`; √*r̥dh* `הגשים`, *samŕ̥dh* `הגשמה`, *r̥dhádvāra* `מגשים־המבחר`; *ájuṣṭi* `אי־התענגות`; *prádr̥pti* `יוהרה`; *dr̥śatí* `מראית`; *héṣasvant* `חמוש (?)`;
  *vanejā́* `נולד־ביער`; *yamasāná* `מתרסן`; *vi* √*jeh* `שרבב`; *draví*, √*dru* caus. `מתיך`; *dhā́rā* 2 `להב`; *dhrájas*, *dhrajati* `סחיפה`; *druṣádvan* `יושב־בעץ`; *raghupátmajaṃhas* `קל־כנפיים־במעוף`;
  *rukṣá* `נוצץ`; *rabhasāná* `פראי`; *cakṣáṇi* `סוקר`; *vadmán* `דובר`; *admasádvan* `יושב־סעודה`; *ájman* `מסלול`; *ūrjasani* `זוכה־השובע`; *nítikti* `בחדות`; *vāraṇá* `מתנגד`; *rā́ṣṭrī* `בעל־ממלכה`;
  *ādíś* `זמם (?)`; *hrút* `עיקול (?)`; *arkaśoká* `התלקחות־הזמר`; *ádroghavāc* `שאין שקר בדיבורו`; *tápasvant* `רב־להט`; *rayivánt* `בעל־עושר`; *vr̥ścádvana* `כורת־יערות`; *kr̥ṣṇáyāma* `ששחורה נסיעתו`;
  √*bharv* `זלל`; *tuvimrakṣá* `עצום־הכתישה`; *śuciṣmant* `רב־הצחות`; √*vap* 1 `גילח`; *goṣuyúdh* `נלחם־על־פרות`; *kṣātí* `יקידה`; *citrakṣatra* `מבהיק־השלטון`; *āhāvá* `שוקת`; *visrúh* `נצר (?)`; *antarvā́vat* `פנימה (?)`.
- **Recorded splits:** √*dhā* middle `קיבל` "receive" (6.1.4c, 9d, 6.8.3d; as 4.7.9c); *téjas* `זוהר` also where it is an edge (6.3.5b, 6.8.5d; as 3.2.10b); √*i* 2 `הניע` / with *ví* `הרחיק` (4.10.7c).
  **Recorded collisions:** √*nad* and √*stan* `הרעים` / `רעם`; *rukṣá* / √*ruc* `נוצץ`; *cakṣáṇi* / *vicakṣaṇá* `סוקר`; *ájman* / *vartaní* `מסלול`.

### Lessons for the guidelines
- A "si-imperative" and a jussive injunctive read as a past in unvocalized Hebrew (`זבח`, `שמע`, `עשה`, `לחץ`): vocalize them while drafting.

### Review (reviewer 1)
**Blind order kept for all eight hymns:** the 273 readings were written from the Zurich text and `gra` alone before any annotated, translation, intro or project file, `data`, `tr` or Jamison was opened.
**Lines changed: 26 of 273** (each counted once, under its main reading): fidelity 4, consistency 7, Hebrew 15. Reading 0 itself changed no file.

| Reading | Label | Before | After | Why |
|---|---|---|---|---|
| 1 | 6.1.5c | `(אתה) החש, הראוי־להבחנה, היית` | `(אתה) החש, ראוי־להבחנה היית` | *cétyaḥ* is a predicate nominative; only *taraṇe* is a vocative |
| 1 | 6.2.9d | `(אתה) המסוגל` | `(תחומיך) של המסוגל` | read as a genitive with *te*, but written as an address |
| 1 | 6.3.1a | `אַגְנִי, הוא ישכון` | `אַגְנִי, ההוא ישכון` | *sá … yám* is the mortal; `הוא` was heard as Agni |
| 1 | 6.6.7b | `מעמיד־המרץ` | `את מעמיד־המרץ` | an accusative (of the wealth), heard as an address |
| 2 | 6.1.8a | `את משורר השבטים לאין ספור, אדון־השבט` | `של השבטים לאין ספור, אל המשורר, אדון־השבט` | the phrase of 3.2.10a, 5.4.3a |
| 2 | 6.2.1d | `כמו שגשוג מביא לשגשוג` | `כמו את השגשוג, משגשג` | √*puṣ* transitive as 3.45.3b, 5.6.6b, 5.26.6b, 7.32.16b; the old line read "as prosperity leads to prosperity" |
| 2 | 6.2.5c | `הוא מביא לשגשוג` | `הוא משגשג` | the same |
| 2 | 6.2.4d | `על השונאים, כמו על מצוקה` | `את השונאים, כמו את המצוקה` | √*tr̥̄* + *dvíṣ* as 7.59.2b |
| 2 | 6.2.11d | `על … על … על … נעבור נא` | `את … את … את … נעבור נא` | √*tr̥̄* + *duritá* as 7.32.15d, 7.65.3d; `עבר על` is also "transgress" |
| 2 | 6.2.11e | `עליהם נעבור נא` | `אותם נעבור נא` | the same |
| 2 | 6.4.4c | `אתה ההוא לנו` | `אתה לנו` | *sá tvám* = `אתה` (3.16.3a, 3.19.5c, 5.33.2a) |
| 3 | 6.1.8b, 8c, 8d | `את …` | `אל …` | the chain hangs on 7b `מתחננים אל`; `את` dangled |
| 3 | 6.1.9c | `יודע את הנסך מסביב` | `יודע מסביב את הנסך` | the adverb belongs to the verb |
| 3 | 6.2.6d | `ביופי, מטהר, נוצץ` | `ביופי, (אתה) המטהר, נוצץ` | the vocative was heard as a verb |
| 3 | 6.2.11a, 6.3.6b | `גדול־הרעות` | `גדול־הָרֵעוּת` | bare, it reads "great of evils" |
| 3 | 6.5.4b | `מי שקרוב, גדול־הרעות, יחמוס` | `מי שקרוב יחמוס, גדול־הָרֵעוּת` | the same, and the address was heard as the attacker's epithet |
| 3 | 6.3.2c | `כך אף לא אותו אי־ההתענגות` | `כך אותו – אף לא אי־ההתענגות` | heard "not even him" |
| 3 | 6.3.3d | `היכן שהוא עליז` | `היכן־שהוא – עליז` | "somewhere", heard "wherever he is merry" |
| 3 | 6.3.4a | `אף חד ההילוך` | `אף ההילוך חד` | heard `אף אחד` |
| 3 | 6.3.7a | `בכבדו` | `בְּכַבְּדוֹ` | "in his liver" |
| 3 | 6.5.1a | `קורא לכם לבן העוז` | `קורא, למענכם, לבן העוז` | *vaḥ* "for you", heard "I call you" |
| 3 | 6.6.3a | `מונעות־הרוח` | `מוּנָעות־הרוח` | "preventing" |
| 3 | 6.8.1b | `את המועצות, של …` | `את המועצות של …` | the comma left the genitive dangling |

Notes and intros: 6.3.1a "a man who fears the gods" (a biblical idiom) → the mortal of 1b, 1d; the footnote of 6.4.8d lost the soma and the sons that the line does not name; the intro of 6.4 counted the refrain once too often; the title and intro of 6.2 follow 11d; the intro of 6.8 `גוננה`.
**The two strings:** 6.4.8d **confirmed** as it stands. 6.2.11 (= 6.14.6): a (now with `הָרֵעוּת`), b and c confirmed, **d and e corrected** – copy the forms in the Proposals above (e also at 6.15.15e).
**The cases to weigh:** 6.1.12d (= 6.74.2d) confirmed. 6.2.3d √*hu* `נָסַךְ` confirmed: the middle *juhuté* "pours" stands in the same cycle (6.10.6b), and 2.9.3d pours into the fire *sámiddhe*; √*hvā* stays in the note. 6.3.3c, 6.4.5cd, 6.8.3 confirmed, with their question marks.
The five forms read otherwise than Zurich (6.1.2c, 6.2.9c, 6.2.11a, 6.3.3c, 6.8.4a) are right or defensible; so is the past *āpan* 6.1.4b.
**Commonest slips, for the next translator:** (1) an epithet between commas is heard as an address, and a vocative as a predicate: the article, `את` or `(אתה)` must show the case; (2) bare plene words that read as another word (`הרעות`, `בכבדו`, `מונעות`); (3) the object marker of a verb split against the older books although the lemma itself agrees – look at the nearest line with the same verb *and* object; (4) an accusative chain far from its verb needs that verb's own preposition.
**For the coordinator:** `גדול־הרעות` is still bare in 2.1.5b, 4.4.15d, 7.5.6b (4.4.15d stands in a list of evils); transitive √*puṣ* is `הביא לשגשוג` in 3.55.19b against `שגשג` in four lines; `מונעי־הרוח` is bare in 4.33.1c.
Checks after the changes: `build`, `verify RV6.1-8 --strict` no problems, `check_bible_quotes.py` 0; every rank-3 quotation of the notes matched by script against `tr`, Jamison's file or `gra`.

## RV6.9–6.15 (part 2: Vaiśvānara, the thread and the weft 6.9; Agni 6.10–6.15, the thief in the desert 6.12, the hungry wolf 6.13, the guest and the woolly nest 6.15; translator 1, Round 12 run 1)

### Scope
RV 6.9–6.15, 230 pādas (28 + 26 + 24 + 24 + 24 + 25 + 79), all drafted, built and verified.

### Sources consulted
Zurich text and morphology; Grassmann and MW per new word; hymn by hymn: own lines on disk → `tr` (Griffith, Geldner, Grassmann, Renou) and Jamison VI.9–VI.15 → fixes and notes.
The rank-3 wordings in the notes were matched by script against `tr` and Jamison's file.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| 6.9 as a whole | literal; the note says "contest" is disputed | the lines name a thread, a weft, "someone's son", a light set for seeing; nothing calls it inner. Oldenberg and Jamison reject the riddle contest |
| 6.9.1b *rájasī … vedyā́bhiḥ* | `מתגלגלים …, שני המרחבים, *בידיעתם (?)*` | *rájasī* subject (Geldner, Renou); Jamison: extent |
| 6.9.2b *samará* | `אורגים המשוטטים במפגש` | "meeting", not "contest" |
| 6.10.2 | verbless `אותו … את השבח`; `*מַמַטָא (?)*` | the source breaks off (Jamison); a hapax: a woman, or "mine-ness" |
| 6.11.1b *bā́dhaḥ* | `*בדחיפות (?)*` | adverb like *sabā́dhaḥ* (Oldenberg, Geldner, Renou, Jamison); Zurich: acc. pl. |
| 6.11.2d *yájasva tanvàm* | `זְבַח לגופך, שלך עצמך` | the body receives the sacrifice (Geldner); Renou: it is the offering |
| 6.11.4a, 6.12.2a *svápāka* | `*טוב־האחור (?)*` | one word, as 4.3.2d; Zurich and Grassmann: *sú* + *ápāka* "from afar"; Jamison "very clever" |
| 6.12.1ab | `מלך מצע העשב … (מלך) המַלְמָד` | *rā́ṭ* governs both genitives (Geldner, Jamison) |
| 6.12.3c *dravitár* | `*קוצר (?)*` | √*drū* "reap" (Hoffmann, Jamison); others "runner", "smelter" |
| 6.12.4d *jārayā́yi* | `*הוּעַר (?)*` | "awakened"; the pun on "lover" only in the note |
| 6.12.5d *rāṭ* | `*מיישר דרך (?)*` | √*rāj* "go straight" (Jamison), not "rule" |
| 6.13.4b *vedyā́* | `ב*ידיעה (?)*` | the text as transmitted, as 6.9.1b; the emendation "at the altar" (6.1.10c) in the note |
| 6.13.5cd | `מרץ לזאב, לָאָרִי הרעב` | a dative of benefit, unsoftened; against Thieme and Renou "against the wolf" |
| 6.13.6b *vājí no* | `זוכה־פרס, תן לנו` | as transmitted; Jamison *vājínaḥ* |
| 6.14.1 | `על המחווה, על ההגות, התענג … ילעס קדימה` | both accusatives with √*juṣ*; what is chewed is left open |
| 6.15.2c, 3d *vītáhavya* | `זה שרודפים אחר תקרובתו` | as 7.19.3a; Jamison now agrees; Geldner and Renou: a name |
| 6.15.14a *viśáḥ* | `אחר (תקרובת) השבט`, set in 14b beside `תרדוף` (reviewer 1) | accented, so outside the vocative phrase (Jamison) |
| 6.15.16bc | `הרחם בעל־הצמר, דמוי־הקן` | words only; what is described (grass, twigs) stays in the note |
| 6.15.17cd | `*מתחמק (?)*`, `*השחומות (?)*` | √*aṅkūy* hapax; *śyāvyā̀* from *śyāvá* `שחום` |
| 6.15.19c | `לא של סוס אחד יהיו אדנויות־הבית שלנו` | literal *asthūrí* |

**Zurich tags read otherwise:** 6.11.1b, 6.11.4a, 6.12.2a, 6.12.5d (above); 6.14.4c *trásanti* (3rd plural).

### Open decisions for the user
- Both ruled by reviewer 1 (below): *svápāka* stays `טוב־האחור (?)` in all three places (4.3.2d, 6.11.4a, 6.12.2a); *vītáhavya* is an epithet (6.15.2c, 3d, as 7.19.3a).

### Progress log
- What rank 3 changed after the own lines: 6.11.1b, 3b, 4a; 6.12.3c, 5d; 6.15.1c, 5c, 14a. Pass (b): 6.13.3a `מכה` → `הורג`, 6.14.4c `רועדים` → `חרדים`, 6.15.17c `הביאו` → `הנהיגו הנה` (√*nī*), 6.13.5c `רוב` → `הרבה`.
  Pass (c): 6.11.3a `בך חפצה` → `בתוכך … חפצה` (it read "desires you"); 6.15.2a, 8b `שמו` → `שָׂמוּ`; imperatives `הוֹשֵׁט`, `הוֹבֵל` vocalized.
- `verify RV6.9-15 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### The text on its own terms
- The poet does not know the thread or the weft, and asks whose son could speak "beyond the father below" (6.9.2); ears, eye and mind fly off in all directions (6.9.6).
- The gods bow in fear to the fire that stands in the dark (6.9.7).
- Fire sacrifices to its own body (6.11.2); heaven itself sacrifices inside the fire (6.12.2).
- Fire runs like an indebted thief across the desert (6.12.5): praise, not blame.
- The god feeds the wolf and the rival too (6.13.5).
- A thought is enjoyed, chewed and chosen as food (6.14.1, if the object is the thought).
- "We who do not know" serve "the one who knows better" (6.15.10): not knowing is no guilt.
- A good household is "not one-horsed" (6.15.19).

### Key parallels
Shared motifs of cultures that never met: the god who feeds the predator, Ps 104:21 (6.13.5d); fire as messenger, Ps 104:4 (6.15.8a); the guard who does not sleep, Ps 121:4 (6.15.8c); words eaten, Jer 15:16 (6.14.1c, conditional);
speech as honey, Prov 16:24 (6.11.3d); the runner, Ps 19:6 (6.12.1d); two better than one, Eccl 4:9 (6.15.19c); light seen out of darkness, Isa 9:1 (6.10.4c).

### Proposals for the shared renderings
- **Formulas:** F31–F32e and 7.4.9 copied exactly. **First copy:** 6.15.3e `לבְּהַרַדְוָאגַ'ה, נרחב!` → 6.16.33a.
- **Near-copies:** *agníbhir idhānáḥ* `מוצת עם (כל) האַגְנִים` (6.10.2b, 11.6b, 12.6b); *purvaṇīka hotar* `רב־הפנים, כוהן־הקריאה`; 6.15.6d after 5.4.3d.
- **New words:** *ótu* `עֵרֶב` (always vocalized); √*vā* / *u* `ארג`; *samará* `מפגש`; √*at* `שוטט`; *sáketa* `אחיד־כוונה`; *dūráādhī* `שהגותו ברחוק`; *puruvā́ja* `רב־פרסים`; *áva* √*tr̥̄* `הוריד`; *purás* √*dhā* `העמיד בראש`;
  *hotrá* `כהונת־הקריאה`; *práyukti* `רתימה`; *vépiṣṭha* `הנלהב ביותר`; *chandá* `מזמר (?)`; √*sraṃs* `החליק`; *jáṃhas* `כנף (?)`; *vanerā́j* `מולך ביער`; *avartrá* `שאין לעצור אותו`; *dhávīyaṃs* `רץ מהר יותר`;
  *r̥ṇá* (masc.) `בעל־חוב`; *nídā* `גנאי`; *dasmávarcas* `מופלא־הזוהר`; *kṣattár* `המקצה`; *pūrtí* `מלאות`; *vedhástama* `הנבון ביותר`; *avratá* `חסר־תקנות`; *apsā́* `זוכה־המים`; *r̥tīṣáh* `עומד־בהתקפה`; √*tras* `חרד` (√*rej* is `רעד`);
  *ávr̥ta* `בלתי־חסום`; *ūrdhváśocis* `זקוף־הבערה`; *táruṣa* `העובר את`; *dyukṣávacas* `שמימי־הדיבור`; *ū́rṇāvant* `בעל־צמר`; *kulāyín* `דמוי־קן`; *atharvavát* `כמו אַתְהַרְוַן`; *asthūrí* `לא של סוס אחד`; *gā́rhapatya* `אדנות־הבית`.
- **Recorded splits:** *vedyā́* `ידיעה (?)` (6.9.1b, 6.13.4b; against 7.21.5b, 3.56.1c); √*tūrv* `עבר את` (as 5.70.3c; against 5.65.4c); *táruṣa* (against the noun `עליונות`, 3.2.3a).
  **Recorded collisions:** *dravitár* and *dā́tar* 2 `קוצר`; *nídā* and *níd* `גנאי`; *bā́dhas* and *sabā́dhas* `בדחיפות`.

### Lessons for the guidelines
- `חפץ ב־` is a Hebrew idiom ("desires"): a locative beside √*vaś* needs `בתוך` or distance. `שמו` (√*dhā*, 3rd plural) reads "his name": vocalize `שָׂמוּ`.

### Review (reviewer 1)
**Blind order kept for all seven hymns:** the 230 readings were written from the Zurich files and `gra` alone, before our files, `data`, `tr`, Jamison or this section were opened. (The coordinator's message had already named the uncertain places.)
**Lines changed: 9 of 230:** fidelity 1, consistency 4, Hebrew 4. None in 6.9.

| Reading | Label | Before | After | Why |
|---|---|---|---|---|
| 1 | 6.15.15a | `כי תביט אל המעדנים` | `הַבֵּט אכן אל המעדנים` | an injunctive used as a command, beside 15b (optative) and 15c (imperative); `כי` was heard "for" or "when" |
| 2 | 6.10.4c, 4d | `ואז אף את החושך הרב … / דרכו, בבערתו, נראה` | `ואז אף דרך החושך הרב … / בבערתו נראה` | *tirás* + *támas* + *dadr̥śe* as 7.9.2d; `את … דרכו` did not hold together |
| 2 | 6.14.3c | `עוברים על הַדַּסְיוּ` | `עוברים את הַדַּסְיוּ` | √*tūrv* + *dásyu* as 5.70.3c |
| 2 | 6.15.3b | `העובר על הָאָרִי` | `העובר את הָאָרִי` | √*tr̥̄* "cross" takes `את` (§11.71) |
| 3 | 6.10.6b | `אשר לך, יושב, נוסך נושא־המנחה` | `אשר לך נוסך, יושב, נושא־המנחה` | the one who sits is the offerer, not the god |
| 3 | 6.12.3b | `בגדלו` | `כשהוא גדל` | heard "in his size" |
| 3 | 6.15.14a, 14b | `כאשר היום, אחר (תקרובת) השבט, … / תרדוף –` | `כאשר היום, … / תרדוף אחר (תקרובת) השבט –` | `היום, אחר` was heard "today, after"; the object moved beside its verb |

**6.9, line by line:** all 28 lines say what the Sanskrit says and stay as they are. *dhruváṃ jyótir níhitaṃ dr̥śáye kám* `אור יציב, מונח לראייה`: "set down", nothing "inner". *máno jáviṣṭham* `מחשבה, המהירה ביותר`: beside the light, without a link. *ví … patayataḥ* `לכל עבר עפות`: literal.
The notes and the intro did say more, and were cut back: the weaving *is* the song (now: the commentators' reading), "all the gods come to him" (the text: "to one will"), the son "must" surpass his father (Jamison's reading), the unkindled fire (now `כנראה`), a light "inside man" (6b). The riddle contest stands only as a disputed reading.
**Rulings:**
- ***svápāka*: keep `טוב־האחור (?)`, one word, in 4.3.2d, 6.11.4a, 6.12.2a.** It is built like two sure epithets of the fire, *svánīka* "fair-faced" and *suprátīka* "of fair appearance", both in 6.15; and in 4.3.2d it stands beside *pratīcī́ḥ* "facing". Jamison's "very clever" (*a-pāka* "not simple") is possible, "from afar" is not (her objection holds). Hence the question mark.
- ***vītáhavya*: an epithet, `זה שרודפים אחר תקרובתו`.** It is the epithet of Sudās in 7.19.3a; in 6.15.3de the echo puts Bharadvāja in its place, so epithet and name are one person; and the hymn plays on √*vī* (1c, 14b). The name in the Anukramaṇī is probably drawn from these two lines (Jamison). 7.19.3a stays.
**The uncertain places, confirmed with their marks:** 6.10.2, 6.11.1b, 6.12.2c, 3c, 4d, 5d, 6.15.1c, 9a, 17. **Emendations refused, rightly:** 6.13.6b; 6.13.4b too, though the case for *védyā* "at the altar" is strong (6.1.10c; *vedyā́* is otherwise only plural), and the note now says so. 6.13.5d: the datives are plain; the wolf is fed.
**Copies:** 6.15.12 = 7.4.9, 6.14.6 = 6.2.11 and the refrain F31 are identical. 6.15.3e `לבְּהַרַדְוָאגַ'ה, נרחב!` is confirmed for 6.16.33a.
Other notes, headings and intros: 6.13 `מכה` → `הורג`, and `אף לזאב` lost the `אף` that its own note says is not in the text; the intros of 6.10, 6.12 and 6.15 and the contexts of 6.12–6.14 follow the lines (no "rein", "dam" or "rich men").
**Commonest slips, for the next translator:** (1) the lines are close, but the headings, contexts and intros interpret: check each phrase against its line; (2) a word cut from its verb by a comma or a line end (`את … דרכו`, `היום, אחר`); (3) an injunctive between modal verbs is a command, not a statement.
**For the coordinator:** `בגדלך` (*vr̥dhasāná*) in 4.3.6a has the ambiguity of 6.12.3b; √*tr̥̄* with `על` remains in older lines (1.32.6c, 3.24.1c, 3.34.1a, 7.4.5b), some of them another sense.
Checks: `build`, `verify RV6.9-15 --strict` no problems, `check_bible_quotes.py` 0; the rank-3 quotations of the notes matched by script against `tr` and Jamison's file.

## RV6.16–6.18 (part 3: Agni 6.16, the string of tercets, the lotus and the offering in verse; Indra 6.17, the serpent and Tvaṣṭar's club; 6.18, "is it, or is it not?"; translator 1, Round 12 run 1)

### Scope
RV 6.16–6.18, 266 pādas (148 + 58 + 60), all drafted, built and verified.

### Sources consulted
Zurich text and morphology; Grassmann for the new words; hymn by hymn: own lines on disk → `tr` (Griffith, Geldner, Grassmann; Renou only for 6.16) and Jamison VI.16–VI.18 → fixes and notes. In 6.16 Jamison was opened
minutes before `tr`, after all 148 lines were written. The rank-3 wordings in the notes were matched by script against `tr`, Jamison's file or `gra`.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| 6.16.5 | `אתה (נתת) את דברי המבחר` | no verb; Geldner and Renou supply "give!" |
| 6.16.8a *yakṣi* | `להופעתך אזבח נא קדימה` | 1st singular (Zurich, Geldner); Renou and Jamison: imperative – open |
| 6.16.13c | `מקודקודו של כל איש־טקס` | *vāghátaḥ* gen. sg.; nom. pl. "the priests … from the head of all" (Geldner, Renou) in the note |
| 6.16.15a *pāthyó vŕ̥ṣā* | `הפר פָּאתְהְיָה` | a name (Geldner, Renou); Grassmann: an adjective |
| 6.16.16b | `כך את השירים האחרים` | object of *brávāṇi* (Jamison's correction); not "the hymns of rivals" |
| 6.16.18ab | `מלואך לא *נופל־בעין (?)* / יהיה` | *akṣipát* "what falls into the eye", a speck; unaccented *nemānām* belongs to the vocative |
| 6.16.31 | `המרושע אשר אותנו … מגיש לנשק הקטל – / ממנו (ו)מן המצוקה` | √*dāś*, the verb of offering, kept; *tásmāt* resumes *yáḥ* (Jamison) |
| 6.16.35b *akṣáre* | `ב*בלתי־כלה (?)*` | as 3.55.1b; "syllable" (Geldner, Jamison) in the note |
| 6.16.40a *khādín* | `*צמיד (?)*` | "one with a bangle"; all translators: the bangle |
| **6.16.47** | `לך, אַגְנִי, בפסוק, המנחה, / המחושלת בלב, – אנו מביאים (אותה); / אלה יהיו לך שוורים, …` | literal; verse *as* bulls (Geldner) or bulls beside the offering (Grassmann): both in the note |
| 6.17.1ab *abhí yám … tárdaḥ* | `אשר אליה תפלח … / (אל) מכלאת הפרות` | the relative points to the pen (Jamison); Geldner: to the soma |
| 6.17.7a *paprā́tha* | `מילאת` | √*prā*, 2nd person, as 7.20.4b (Grassmann, Jamison); Geldner, Zurich: √*prath* |
| 6.17.9a *sā́* | `(ו)היא, (הארץ)` | a second subject beside heaven (Jamison) |
| 6.17.9d | `למשכב לכל אורך החיים` | *śayáthe* as purpose (Geldner, Jamison); "in his lair" in the note |
| 6.17.10a *maháḥ* | `לך, הגדול` | genitive with *te*; Grassmann, Zurich: "great Tvaṣṭar" |
| 6.17.11c *dhāvan* | `*שטפו (?)* שלושה אגמים` | √*dhāv* 2 "rinse" (Jamison), as 7.32.6d; not "made flow" |
| **6.18.3cd** | `האם יש עתה, אִינְדְּרָה, הגבורה הזאת שלך? / האם אין היא?` | two questions, the doubt unsoftened; 4a answers |
| 6.18.8ab | `אינו איש להתבלבל, ואינו (איש) בכזב, / ששמו קל להרהר בו` | *muhé* infinitive, *míthū* adverb |
| 6.18.9d *abhí prá manda* | `בַּסֵּם קדימה … את התחבולות` | the verb is always positive: Indra's own wiles (Jamison); Geldner: the enemy's |
| 6.18.13b | `כאשר לו את קוּטְסָה, את אָיוּ, את אַתִיתִיגְוָה` | no verb supplied: the names hang on *ní śiśāḥ* of 13c (review); a verb from 1.53.10 (Geldner) in the note; here Indra is against Kutsa |
| 6.18.14c *káraḥ* | `תעשה` | subjunctive, future (Jamison); Geldner: past |

**Zurich tags read otherwise:** 6.16.27b *iṣáyantaḥ* (with √*iṣay*), 6.17.7a, 6.17.10a, 6.17.11c (above).

### Open decisions for the user
- 6.16.47: are the verses the bulls? 6.16.8a: "I sacrifice" or "sacrifice!".

### Progress log
- What rank 3 changed after the own lines: 6.16.18b, 19a, 31c; 6.17.1a, 7a, 9a, 9d, 10a, 11c; 6.18.8a, 9d, 13b.
- Pass (c): 6.16.31a (`אַגְנִי, מרושע` sounded like an address to a wicked Agni), 6.18.14c `לַלָּחוּץ` ("to press"), 6.16.1ab, 23a.
- **One justified difference from an older copy:** 6.16.40c `של השבטים, את אַגְנִי טוב־הטקס` against 5.9.3d without `של`: there the genitive hangs on the line before; here the bare `השבטים` would be heard as the subject of `נושאים`.
- `verify RV6.16-18 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### The text on its own terms
- Atharvan churns the fire out of a lotus, his son kindles it (6.16.13–14): three lines, no story told.
- The fire is its father's father in its mother's belly (6.16.35), a babe carried in the arms (6.16.40).
- One comes to the *fire* "as to shade from the heat" (6.16.38).
- The wicked man "offers" us, with the verb of piety, to the weapon (6.16.31).
- The serpent is struck down to lie "for a whole lifetime", dead (6.17.9); the club has a will of its own (6.17.10).
- The poet asks Indra whether his strength still exists, and answers himself: "it does, I think" (6.18.3–4).
- The last request is for what has *not* yet been done (6.18.15).

### Key parallels
Shared motifs of cultures that never met: lips for bulls, Hos 14:3 and Ps 69:32 (6.16.47, only if the verse is the offering); shelter and shade from the heat, Isa 25:4 (6.16.38); hands spread in prayer, Ps 88:10 (6.16.46d);
heaven's pillars shaking at the rebuke, and then the serpent, Job 26:11–13 (6.17.9); a new song, Ps 96:1 (6.17.13d); "where are all his wonders", Judg 6:13 (6.18.3c); none to compare, Ps 89:7 (6.18.12c).
Nearer in kind: Kothar's two axes for Baal, KTU 1.2 IV (6.17.10).

### Proposals for the shared renderings
- **Copies:** 6.15.3e, F31, 7.16.9b, 5.26.1c, 5.21.3d, 5.52.4b, 7.15.15a, 4.3.1b, 5.6.5a exactly; 6.16.29b = 36b `יוֹדֵעַ־הַנּוֹלָדִים, שאין לך גבול`.
- **Names:** Pāthya `פָּאתְהְיָה` (6.16.15a; no row yet).
- **New words:** *áñjasā* `היישר`; *dasyuhántama* `הורג־הַדַּסְיוּ ביותר`; *pūrtá* `מלוא`; *akṣipát* `נופל־בעין (?)`; *purucétana* `רב־המודעות`; *ávāta* `בלתי־מנוצח`; *ástr̥ta* `בלתי־מופל`; *pratnavát* `כמו לפנים`; √*iṣay* `התרענן`;
  *surékṇas* `טוב־ירושה`; *sahantya* `הגובר`; *śaryahán* `ההורג־בחץ`; *vasuvíttama* `מוצא־הטוב ביותר`; *r̥ṣabhá* `פר־עדר`; √*tr̥h* `מחץ`; *amitríya* `שאינו בן־רעות`; *śípravant* `בעל־השפתיים`; *vajrabhŕ̥t* `נושא־הוַגְ'רָה`;
  *víbhūti* `המשתרע`; *prasáh* `הגובר`; *abhyóhasāna* `המצהיר (על עצמו) נגד`; *śayátha* `משכב`; *śatā́śri* `בעל־מאה־הפאות`; *arámaṇas* `שמחשבתו כראוי`; √*r̥d* caus. `הזרים`; *nadanumánt* `המרעים`; *br̥hádreṇu* `שאבקו רם`;
  √*damāy* `אילף`; *sahiṣṭha* `הגובר ביותר`; *radhratúr* `מעביר־העלובים`; *tokásāti* `זכייה בעולל`; *vitantasā́yya* `ראוי־להתמודדות (?)`; *sámokas* `שותף־לבית`; *sumántunāman* `ששמו קל להרהר בו`; *míthu* `בכזב`; √*muh* `התבלבל`;
  *pányaṃs* `נערץ יותר`; *purudatra* `רב־המתנות`; √*dhvan* caus. `העלים (?)`; √*dambh* `הונה`; *tuvivā́ja* `עצום־הפרסים`; *pratiṣṭhí* `עומד־מנגד`; *sáhyu* `הגובר`; *áhighna* `הריגת־הנחש`; *ánu* √*hā* `נענה ל־`.
- **Recorded splits:** *pánthā* `מסלול` in 6.16.3b, beside *ádhvan* `דרך` in 3a; *gárbha* `בטן` in 6.16.35a. **Recorded collisions:** *prasáh*, *sahantya*, *sáhyu* and √*sah* `גובר`; *gárbha* and *jaṭhára* `בטן`; *śatā́śri* and *kakúbh* `פאה`.

### Lessons for the guidelines
- In a tercet the adjective often stands a line before its noun (6.16.2ab, 12, 21): move the noun or a parenthesis up, or the adjective dangles. A nominative adjective beside the vocative `אַגְנִי` is heard as his.

### Review (reviewer 1)
**Blind order kept for all three hymns:** the 266 readings were written from the Zurich files and `gra` alone, before our files, `data`, `tr`, Jamison or this section were opened (the coordinator held back the points to weigh until then).
**Lines changed: 12 of 266:** fidelity 3, consistency 2, Hebrew 7.

| Reading | Label | Before | After | Why |
|---|---|---|---|---|
| 1 | 6.16.18a | `לא *כנופל בעין (?)*` | `לא *נופל־בעין (?)*` | the "like" was added without `( )` |
| 1 | 6.18.13b, 13c | `כאשר (הכנעת) לו את קוּטְסָה, … / אלפים רבים, השחזת ארצה` | `כאשר לו את קוּטְסָה, … / אלפים רבים השחזת ארצה` | below |
| 2 | 6.16.23b | `ישב, כוהן־הקריאה,` | `ישב ככוהן־הקריאה,` | √*sad* + *hótā* as 6.1.2a, 6.16.10c |
| 2 | 6.16.45a | `רב־הדר` | `ברב־הדר` | *dyumát* is an adverb here, as 5.11.1d, 5.23.4e; it was heard as Agni's epithet |
| 3 | 6.16.36c | `אַגְנִי, אשר יאיר בשמים!` | `(נוסח) אשר יאיר, אַגְנִי, בשמים!` | what shines is the formulation (*yát*, neuter), not Agni |
| 3 | 6.17.11c | `שלושה אגמים *שטפו (?)*` | `*שטפו (?)* שלושה אגמים` | the lakes, an object, were heard as a third subject after the two gods |
| 3 | 6.17.14b | `לעושר, שים, אִינְדְּרָה,` | `לעושר שִׂים, אִינְדְּרָה,` | a verb cut off from its phrase |
| 3 | 6.18.2c, 2d | `המטלטל את האנושיות, / את האומות; לבדו` | `המטלטל את האומות / האנושיות; לבדו` | the adjective was heard as the noun "humanity" |
| 3 | 6.18.4b | `של העובר` | `של הָעוֹבֵר` | heard "of the embryo", just after `רב־הלידה` |
| 3 | 6.18.10d | `*העלים (?)*` | `*הֶעֱלִים (?)*` | heard "the leaves" |

**6.18.13b: the supplied verb is not justified inside the line.** The next line has a verb of the same sense, *ní śiśāḥ* `השחזת ארצה`, used of named men in 7.19.8c too; so read Griffith, Grassmann and Jamison's published translation, and our own 6.18.8bc is built in the same way (names in b, verb in c).
Against it: the verb of c is unaccented, so it does not strictly belong to the *yád* clause; Geldner's supplement (1.53.10, the same three names with *asmai*) is therefore a real alternative, which Jamison now half favours. It stands in the note.
**`פָּאתְהְיָה` is confirmed:** *th* `ת` + `ה` as in `אַתְהַרְוַן`, *y* `י`, final *-a* `־ָה`. It needs a §3.1 row (6.16.15a). The adjective "heavenly" (Grassmann) stays in the note.
**The other points weighed, all confirmed as they stand:**
- 6.16.8a *yakṣi*, 1st person: with an imperative *táva saṃdŕ̥śam* has no construction (Jamison admits that hers is "ungrammatical"). It can leave the user's open list.
- 6.16.13c: genitive singular, *víśvasya* beside *vāghátaḥ*. 6.16.18b: `(אתה) הטוב של מקצתם`, literal. 6.16.35b: `בלתי־כלה (?)`. 6.16.40a: `צמיד (?)`, the "one with" in the note. 6.16.40c: `של` is the genitive, not an addition; without it the clans would be heard as those who carry.
- 6.16.47: the line says "an oblation, by a verse, fashioned by the heart", then "let these be oxen for you". It does not say what "these" are, and our Hebrew does not either.
- 6.17.1ab: *yám* is the pen (2d and 3d repeat *abhí* √*tr̥d* of the cows and the prizes); `אליה` agrees with `מכלאה` only. 6.17.7a: 2nd person, the ending is *-tha*. 6.17.9a: `(ו)היא, (הארץ)` rests on Jamison alone; the note now gives the other reading (heaven itself, feminine). 6.17.11c: "rinsed", with its mark.
- 6.18.3cd: a real question, unsoftened. 6.18.5c, 6d: the marks stay. 6.18.8a, 9d: as they stand; `את התחבולות` leaves open whose they are. 6.18.10cd: `(בקליע)` from 10a, not Geldner's "voice".
**Notes and tags:** 6.18.3a said that √*damāy* occurs only here (also 6.47.16) and compared the Dasyus to an animal (cut); in the parsing of 6.16.16b and 6.17.7a the tag contradicted the Hebrew. The intros and contexts say no more than the lines.
**Commonest slips, for the next translator:** (1) an adjective or a relative clause left without its noun at a line's start or end attaches itself to the nearest name (6.16.36c, 45a, 6.18.2c); (2) an unmarked object beside nominatives is heard as a subject (6.17.11c); (3) before supplying a verb, see whether the next line has one; (4) "only here" in a note must be checked in `gra`.
**For the coordinator:** `העובר` "the crosser" is also bare in 6.12.2c and 6.15.5c (part 2; in 6.15 the embryo of 1d is near): vocalize there too, `הָעוֹבֵר`.
Checks: `build`, `verify RV6.16-18 --strict` no problems (one justified repeated-line difference, 6.16.40c), `check_bible_quotes.py` 0; the rank-3 quotations of the notes matched by script against `tr` and Jamison's file (6.18.10d *verhüllen*: in `gra`).

## RV6.19–6.24 (part 4: Indra – come to us from every side 6.19, enemies and protégés 6.20, "where is he?" and the ancient, middle and new poets 6.21, a newer thought as of old 6.22, formulations that strengthen 6.23, the axle, the branches and the god whom the years do not age 6.24; translator 1, Round 12 run 1)

### Scope
RV 6.19–6.24, 276 pādas (52 + 52 + 48 + 44 + 40 + 40), all drafted, built and verified.

### Sources consulted
Zurich text and morphology; Grassmann (`gra`) for the new words; hymn by hymn: own lines on disk → `tr` (in our files here: Griffith, Geldner, Grassmann; no Renou) and Jamison VI.19–VI.24 → fixes and notes. **Order not kept in two hymns:** in 6.23 Jamison was opened just before `tr`, after the lines
were written; in **6.24 Jamison's text was printed before our lines** were written (`tr` after them). The rank-3 wordings in the notes were matched by script against `tr`, Jamison's file or `gra`.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| 6.19.1b *aminá* | `בלתי־נגרע` | √*mī* (Geldner, Jamison); Grassmann: √*am* |
| 6.19.4a *catín* | `*המסתתר (?)*` | Grassmann; Geldner differs |
| 6.19.5c *rā́yaḥ* | `שבילי העושר` | read as a genitive, as 7.18.3c; the accent is that of a nominative |
| 6.20.1ab | `כמו השמים מעל האדמה, … העושר אשר / עומד … מעל אנשי הָאָרִי` | wealth above the stranger's people; the words are interlaced |
| 6.20.3d | `כאשר עזר למבקיע` | subject open in the line; soma (Geldner, Jamison's correction) in the note |
| 6.20.4d | `מן המאכל לא הותיר דבר` | opaque; Jamison does not understand it either |
| **6.20.8ab** | two accusatives, no verb | who does what to Vetasu and Daśoṇi stays unclear in the line |
| **6.20.8cd** | in quotation marks, `אשלח` | 1st person = Indra speaks (Geldner, Jamison) |
| 6.20.11c *anudéya* | `*שיש למוסרו (?)*` | the debt to the fathers (Jamison) in the note |
| 6.21.3ab *avayuná, vayúnavat* | `*חסר־המנהגים (?)* … *בעל־מנהגים (?)*` | *vayúna* `מנהג` of the earlier books; "timeless … ordered in time" (Geldner) in the note |
| 6.21.5 | `הנולדים מקדם, / העתיקים … / אמצעיים וגם חדשים; / … הקרוב ביותר` | *avamá* the latest in time: the poet himself |
| 6.21.11d *úpara* | `*מאוחר (?)* לדַסָה` | "later" (Geldner); "above" lacks lexical support |
| 6.22.2c *nakṣaddābhá* | `*מכשיל־המתקרבים (?)*` | only here |
| 6.22.5 *vépī, vákvarī* | `*הרוטט, הדובר (?)*` | said of the song, which itself asks and seeks its way |
| 6.22.6a *māyáyā* | `בתחבולה הזאת את ההוא, שגדל` | whose wile: open in the line, as in the source |
| 6.23.2c *dákṣasya bibhyúṣaḥ* | `בעוד הכשרון מפחד` | genitive absolute (Geldner); Grassmann: the god Dakṣa |
| 6.23.5a *vāvā́na* | `את אשר בו זכה` | √*van* "win" (Geldner: "earned"); Jamison: "holds dear" |
| 6.23.7a *bodhi* | `הִתְעוֹרֵר אל עוגת־הזבח שלנו` | √*budh* (Geldner), as 6.21.5d: the cake is an object; Zurich: √*bhū* |
| 6.24.1c *arcatryà* | `שעל הגברים לזמר לו` | the dative is the agent (Jamison) |
| **6.24.3ab** | `כמו ציר משני גלגלים, גיבור, (הגודל) הרם / שלך עודף קדימה` | noun supplied after 6.21.2 (Geldner, Jamison); Oldenberg: "the lofty axle" |
| 6.24.4d | `בעלות־קשר, בלי קשר, טוב־המתן` | *dā́man* is both "bond" and "gift"; pun in the note |
| **6.24.5ab** | `פעולה אחת היום, ואחרת מחר; / ואת האַיִן ליֵשׁ, ברגע, עושה אִינְדְּרָה` | Geldner, Grassmann; Jamison's chiasm (today's deed is, tomorrow's is not yet) in the note |
| 6.24.5cd | `עוקף את רצונו של הָאָרִי הוא` | singular verb: Indra (Grassmann, Jamison) or each of the three gods (Geldner); `עוקף` as 7.40.3d |
| 6.24.6ab | `ממך לכל עבר, … התנהלו` | subject unnamed: worshippers (Geldner) or thoughts (Jamison, after 6.34.1) |
| **6.24.7ab** | `אשר לא הסתווים מזקינים אותו, לא החודשים, / לא הימים מרזים את אִינְדְּרָה` | *śarád* `סתו` kept, not "years" |
| 6.24.8b *stavā́n* | `*המשובח (?)*` | √*stu* (Geldner, Jamison); review, with 2.19.5b, 2.20.5c to follow |

**Zurich tags read otherwise:** 6.20.8d *iyádhyai* (√*i*, not √*yā*), 6.21.3d *íyakṣantaḥ* (√*naś*), 6.23.7a *bodhi* (√*budh*).

### Open decisions for the user
- 6.20.8c: is Dyotana a man or "the shining one"? 6.23.7a: "take note of our cake" or "be generous to us"?

### Progress log
- What rank 3 changed after the own lines: 6.20.3d; 6.23.2c, 7a; in 6.24 only the order of 8b.
- Pass (c): objects marked in 6.23.4c (`את הגיבור`) and 6.24.8b (the epithet moved away from the enemy); 6.23.5a put in Hebrew order; `פּוּשָׁן` respelled.
- **Copies:** 6.19.11 = 3.47.5; 6.19.2b = 3.32.7b; 6.19.3b = 3.54.22b, 5.4.2d; 6.20.5a = 4.28.2d; 6.20.6b = 5.30.8b; 6.23.7c = 3.53.3c; 6.23.9b = 2.14.10b; 6.24.10d = F31. **First copies:** 6.19.9d (→ 6.35.2d), 6.23.3a (→ 6.44.15a).
- `verify RV6.19-24 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### The text on its own terms
- Indra has "makers" (6.19.1d) and was given the gods' own lordship by the gods (6.20.2).
- The question "where is he?" is the poet's own, not a scoffer's (6.21.4); he measures praise by knowledge: "as far as we indeed know" (6.21.6).
- The poet asks what the ancients really got from the god (6.22.4). The song itself goes out and arrives (6.22.5).
- The hater of the formulation is to be burnt with earth and *water* (6.22.8).
- The god makes the formulations that make him grow (6.23.5–6).
- Help grows from the god like branches (6.24.3); his powers bind "without a bond", like a calf's rope (6.24.4).
- Time does not wear him down, and yet he is still to grow, by praise (6.24.7).

### Key parallels
Shared motifs of cultures that never met: the god as herdsman, Ezek 34:11 (6.19.3c); a way through the sea, Isa 43:16 (6.20.12c); "where is your God", Ps 42:4 (6.21.4a, there said by others); the fathers and the days of old, Ps 44:2 (6.21.8c, 6.22.2a); none like you, none beside you, 2 Sam 7:22 (6.21.10d);
a new deed, Isa 43:19 (6.24.5a); years without end, Ps 102:28 (6.24.7a, but this god still grows); mountains made level, Isa 40:4 (6.24.8c).

### Proposals for the shared renderings
- **Names:** Dyotana `דְּיוֹטַנָה` (6.20.8c: a dative in a stanza of names; Grassmann, Geldner; Jamison: adjective). Not names: *pakthín* `המבשל` (√*pac*, the third of four ritual tasks; Oldenberg weighed the people Paktha), *śā́radīḥ* `הסתוויים` (feminine adjective beside "forts"), *dhúni* in 6.20.12 `שואג`.
  Dabhīti `דַּבְּהִיטִי` is a name (existing row).
- **New words, 6.19–6.20:** *aminá* `בלתי־נגרע`; *catín* `המסתתר (?)`; *ásāmi* `לא לחצאין`; *uttarā́t* `מלמעלה`; *sahásrabhara* `נושא־אלף`; *vr̥ddhámahas* `שרוממותו גדלה`; *dartnú* `מבקיע`; *arkásāti* `זכייה בזמר`; *pátana* `מעוף`; *áhimāya* `שתחבולותיו נחש`; *sudāman* `טוב־המתן`;
  *dáśamāya* `בעל־עשר־התחבולות`; *svabhiṣṭísumna* `שחסדו חסות טובה`; *vacoyúj* `נרתם־בדיבור`; *śā́rada* `סתווי`; *anudéya* `שיש למוסרו (?)`; *dhúnimant* `שואג`; *idhmábhr̥ti* `נושא־העצים`; *pakthín* `המבשל`.
- **6.21–6.22:** *ratheṣṭhā́* `העומד־במרכבה`; *yajñávr̥ddha* `שגדל־בזבח`; *avayuná* `חסר־המנהגים (?)`; *vayúnavant* `בעל־מנהגים (?)`; *tā́t* `כך`; *éṣṭi* `חיפוש`; *áśrama* `בלתי־נלאה`; *nakṣaddābhá* `מכשיל־המתקרבים (?)`; *parvateṣṭhā́* `העומד־על־ההר`; *khidvas* `לוחץ (?)`; *vépī* `רוטט (?)`;
  *vákvan* `דובר (?)`; *tuvigrābhá* `עצום־התפיסה`; *rabhodā́* `נותן־הפראות`; *manojū́* `המהיר־כמחשבה`; √*vīḍ* `איתן`; *animāná* `חסר־המידה`; *suváhman* `הטוב־בהובלה`; *drúhvan* `המשקר`; *śatrutū́rya* `הכנעת־האויבים`; *madryadrík* `פונה אליי`.
- **6.23–6.24:** *nímiśla* `מעורב`; *ábibhyant* `בלי פחד`; *pā́tar*, *papí* `שותה`; *praṇenī́* `המוביל־קדימה`; *rā́ṇḍya* `משמח (?)`; *vákṣaṇa* `מפריח`; *arcatryà* `שיש לזמר לו`; *urvyū̀ti* `שסיועו רחב`; *śā́ka* `יכולת`; *tantí* `חבל`; *adāmán* `בלי קשר`; *kárvara* `פעולה`; *śvás* `מחר`;
  *ācakrí* `עושה`; *áva* √*kr̥ś* `הִרזה`; *dásyujūta* `מומרץ־בידי־הַדַּסְיוּ`; *amatrín* `בעל־הכלי`; *sutapā́van* `שותה־הנסחט`; *nāyá* `מנהיג`; *áraṇya* `יער`.
- **Recorded splits:** *párā* √*dā* `מסר` (6.20.11d); √*ric* `הותיר` (6.20.4d); *avamá* `הקרוב ביותר` (6.21.5d); *dā́manvant* `בעל־קשר` (6.24.4d) beside `בעל־מתנות` (5.79.4d), the pun; √*nī* middle `התנהל` (6.24.6b); *amā́* `בבית` (6.24.10c). **Collision:** *śā́ka* and *śácī* `יכולת` (one root).

### Lessons for the guidelines
- A finite form can look like a name to the checker (*yamyāḥ*, 6.23.8d): license it in the note.
- In a stanza of accusatives without a verb, leave the gap and say so in the note; every supplied verb decides who is friend and who is enemy.

### Review (reviewer 1)
**Blind order kept for all six hymns:** the 276 readings were written from the Zurich files and `gra` alone, before our files, `data`, `tr`, Jamison or this section were opened. The coordinator's message had already named the points to weigh and quoted a few renderings (6.24.3a, 6.24.8b, 6.23.7a and others).
**6.24, independently:** the blind reading agrees with the lines except in 3ab, 6c and 8b (below) and in 4b, where I read *srutí* as "path" (`זרם` stays: 2.13.12b `הזרימה`, and the note gives Geldner's "Wege"); no line there says something only Jamison says.
**Lines changed: 17 of 276:** fidelity 7, consistency 7, Hebrew 3. None in 6.19.

| Reading | Label | Before | After | Why |
|---|---|---|---|---|
| 1 | 6.20.8a | `את וֵטַסוּ, את דַשׁוֹנִי בעל־עשר־התחבולות` | `את וֵטַסוּ בעל־עשר־התחבולות, את דַשׁוֹנִי` | *dáśamāya* stands beside Vetasu (Grassmann, Geldner) |
| 1 | 6.20.8b | `הדוחק – אִינְדְּרָה` | `את הדוחק – אִינְדְּרָה` | *tū́tujim* is an accusative; it was heard as Indra's epithet |
| 1 | 6.22.9a | `היית מלך` | `תהיה מלך` | *bhúvas* as 4.2.6c, 4.16.18a, 5.12.3b; not a past |
| 1 | 6.24.3a, 3b | `(גודלך) הרם / עודף קדימה` | `(הגודל) הרם / שלך עודף קדימה` | *te* is in the text, only the noun is supplied |
| 1 | 6.24.6c | `אליך, אותו האחד,` | `אליך,` | *táṃ tvā* is `אליך` / `אותך` everywhere; "the One" was an addition |
| 1 | 6.24.8b | `*החזק (?)*` | `*המשובח (?)*` | below |
| 2 | 6.20.8c | `פמליה לעולם, לדְיוֹטַנָה` | `פמליה תמיד, לדְּיוֹטַנָה` | *śáśvat* as 6.21.8d (`לעולם` is *nū́ cit*); the dagesh as in `דִּיווֹדָאסָה` |
| 2 | 6.21.11d | `לדַסָה` | `לדַּסָה` | the dagesh, as `דָּאסָה` |
| 2 | 6.23.5d | `הנוסח הגדלה` | `הנוסח מגדיל` | *bráhma várdhanam* as 2.12.14c, 5.73.10a |
| 2 | 6.23.6a | `עשית לך הגדלות` | `עשית לך למגדילים` | the same; also the title and the intro |
| 2 | 6.23.7a | `שִׂים לב לעוגת־הזבח` | `הִתְעוֹרֵר אל עוגת־הזבח` | √*budh* has one Hebrew (6.21.5d, 3.14.7c) |
| 2 | 6.23.8a | `התבסם נא לפי` | `אתה – התבסם אכן לפי` | *sá mandasvā hí* = 3.41.6a |
| 2 | 6.23.9a | `כאשר יחד בסחוטים` | `כדי (שיהיה) יחד בסחוטים` | *yáthā* as 5d and 10c of the hymn, whose verb is the one missing here |
| 3 | 6.20.10c | `שבעת המבצרים, המחסה, הסתוויים, בקע` | `שבעת המבצרים הסתוויים, המחסה, בקע` | the adjective was cut off from its noun |
| 3 | 6.21.1b | `הראוי־לקריאה, גיבור` | `את הראוי־לקריאה, גיבור` | after 1a it was heard as said of the bard |
| 3 | 6.22.10a | `הנה לנו, אִינְדְּרָה, שלום` | `הנה (הָבֵא) לנו, אִינְדְּרָה, שלום` | a request was heard as a statement; *ā́ … bhara* stands in 3d |

**6.24.3a: the line needs a noun.** *br̥hán* and *te* are both there without one, and Indra, who is addressed, cannot be the subject of a 3rd person; only the noun goes in `( )`. "The lofty axle" (Oldenberg) stays in the note.
**6.24.8b, ruling: *stavā́n* = `*המשובח (?)*`, with its mark.** The form occurs three times, always of Indra. I found no root for "strong"; √*stu* is the only one that Oldenberg and Jamison leave standing, and Geldner has it here. The formation stays unexplained, hence the question mark.
It touches two older lines, which I did not edit: 2.19.5b → `פינה, הָאֵל, לבן התמותה, המשובח (?),` and 2.20.5c → `בגוזלו את השחרים יחד עם השמש – המשובח (?) –`, with their notes ("strong (Grassmann)" in 2.19.5b: here his translation has "der Donnrer").
**6.24.5cd, 6ab, confirmed:** the verb of 5d is singular and `הוא` leaves Indra or each god open; in 6b `התנהלו` names no subject, as the source.
**6.20, confirmed:** 8ab without a verb (the next line opens another clause, so nothing in the text fills the gap); 8cd Indra's own speech (*sr̥jai*, 1st person; an imperative *sr̥ja* would have contracted with *iyádhyai*); 4d; 11c with its mark. Dyotana is a name (the recipient, in a stanza of names), spelled `דְּיוֹטַנָה`; *pakthín* `המבשל` and *śā́radīḥ* `הסתוויים` are not names.
**6.21–6.23, confirmed:** 6.21.3ab with the marks; 6.21.11d (`מאוחר (?)`); *nakṣaddābhá*, *khidvas*, *vépī* / *vákvarī* with their marks; *sutúka* as 7.18.9c. 6.23.7a: √*budh*, because the cake needs a verb that governs it, and √*rā* "grant" would make Indra its giver.
**First copies, confirmed letter for letter:** 6.19.9d = 6.35.2d `אִינְדְּרָה, הדר בעל־אור שִׂים בנו!`; 6.23.3a = 6.44.15a `יהיה אִינְדְּרָה שותה הסוֹמָה הסחוט,`.
**Notes and intros that said more than the lines, cut:** "each worshipper sits under another branch" (6.24.3c), "drinks big, gives big" (6.24.9a), the danger to the praisers as a fact (6.22.2c, now Jamison's suggestion); in the intros, wealth that comes "by itself" (6.19), Dabhīti "awake" (6.20), the poet "seeking the answer" among the ancients (6.21), "god and sacrifice need each other" and "what he loves" (6.23, where the line says "won").
**Commonest slips, for the next translator:** (1) an accusative without `את` beside a nominative (6.20.8b, 6.21.1b); (2) a word that *is* in the text put inside the `( )` with the supplied one (6.24.3a); (3) a second Hebrew for a word that recurs in the same part (*bodhi*, *yáthā*, *śáśvat*); (4) an image in a note that no line has.
**For the coordinator:** the two lines of Book 2 above; the §3.1 row of Daśoṇi has `דַשׁוֹנִי` without the dagesh of the other names in initial ד (`דַּשׁוֹנִי`: the row, 6.20.4b, 8a); rows for Dyotana and Dasa.
Checks: `build`, `verify RV6.19-24 --strict` no problems, `check_bible_quotes.py` 0; the rank-3 quotations of the notes matched by script against `tr` and Jamison's file.

## RV6.25–6.34 (part 5: Indra – the nearest and the farthest help 6.25, "you … you" and the protégés 6.26, five questions and five answers, and the battle at Hariyūpīyā 6.27; the cows 6.28; the dancer in a fragrant cloak 6.29, half of him against both worlds 6.30, sole lord of riches 6.31, a poet among poets 6.32, enemies Dāsa and Ārya 6.33, the man in the desert 6.34; translator 2, Round 12 run 1)

### Scope
RV 6.25–6.34, 257 pādas (36 + 32 + 32 + 32 + 24 + 20 + 21 + 20 + 20 + 20), all drafted, built and verified.

### Sources consulted
Zurich text and morphology; Grassmann and MW for the new words; then `tr` (in our files here: Griffith, Geldner, Grassmann; no Renou) and Jamison VI.25–VI.34. `tr` was opened after our lines of each hymn were on disk, in all ten. Jamison too in 6.25–6.30 and 6.32;
**not in 6.31, 6.33 and 6.34**, whose stretch of her file (6.34: down to its stanza 4) was printed with the hymn before, so those lines are not independent of her. The rank-3 wordings in the notes were matched by script against `tr` and Jamison's files.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| 6.25.1c *avīḥ*, 2d *áva tārīḥ* | `עֲזוֹר`, `הוֹרֵד` | injunctives as requests (Hoffmann, Jamison) |
| 6.25.2b √*vyath* caus. / 3c *vithurá* | `הָנֵד` / `המתנודדות` | one root (`התנודד`); 3c is governed by `רַסֵּק` of 3d, no verb supplied (Jamison: "(render) … faltering") |
| 6.25.4d *krándasī* | `שתי הזעקות` | as 2.12.8a (10.121.6a has `שתי המערכות`): they *speak* here |
| 6.25.4c, 4d, 6c; 6.31.1c, the locatives of the stake | `על עולל, על פרות …` | what the battle is about (Geldner "um") |
| 6.25.6c *mahó* | `דירה גדולה, רבת־גברים` | not congruent; Geldner. "Mightily" in the note |
| 6.25.7c *aryáḥ* | `*האָרִיִּים (?)*` | nom. pl., the patrons (Geldner), as 7.92.4b (review); Jamison: abl. with *puráḥ*, which she calls problematic |
| 6.26.5b *dárṣi* | `כדי שמאות … תבקיע` | a -*si* form, an old subjunctive, in a *yád* clause: purpose (Hoffmann, Jamison; review); Geldner: temporal |
| 6.26.6c *rajím* | object of `הרגת` of 6d | Geldner; "handing Raji over" (Griffith, Grassmann) in the note |
| 6.26.7cd *tváyā … náhuṣā* | `איתך … עם נַהוּשׁ משולש־המגן` | accompaniment (Jamison), against Geldner's "praised by you" |
| **6.27.1–2** | `מה` ×5, `יֵשׁ` ×5, each in the same place | *sát* as 6.24.5b, 10.129; Geldner's "das Wahre" and Grassmann's "Heil" in the note. *ráṇā(ḥ)* nom. pl. (padapāṭha, Geldner); Jamison: instr. |
| 6.27.3a *samasya* | `כל גדולה שלך` | "any" (Jamison's correction); Geldner "whole" |
| 6.27.4d *paramá* | `הרחוק ביותר` | the farthest man, not "the highest" (Geldner, Grassmann) |
| 6.27.6a *triṃśácchatam* | `מאה ושלושים` | dictionaries, Geldner; Griffith's 3,000 rejected |
| 6.27.6d *pā́trā bhindānā́ḥ* | `בוקעים כלים` | a warriors' slang, opaque; literal, no "like" |
| 6.27.7ab | `אשר שני שוריו …` | whose they are is left open (Indra: Sāyaṇa, Jamison; Sr̥ñjaya: Geldner) |
| **6.28.5a** | `הפרות – בְּהַגָה, הפרות – אִינְדְּרָה, נראו לי` | bare; no "like" (against Geldner) |
| **6.28.5c** | `אלה, אשר הן פרות, הוא – אנשים! – אִינְדְּרָה.` | F11 exact |
| 6.28.2b *svám* | `(רכושו) שלו` | the sacrificer's own, not Indra's (Jamison) |
| 6.28.2d, 4a, 4b | `*שדה־בור בלתי־בקוע (?)*`, `*מאובק־העורף (?)*`, `*מקום־הביתור (?)*` | rare or only here |
| 6.28.8 *upapárcana*, √*pr̥c* | `המיזוג`, `יימזג` | plain; Jamison "inseminator" in the note |
| 6.29.2–4 √*myakṣ*, *ā́miślatama* | `הוצמדו` ×2, `המעורב ביותר` | the hymn's "attachment" (Jamison); *nímiśla* is `מעורב` in 6.23 |
| 6.29.5b | `הוא … בגודלו` | 3rd person after "your might", as the source |
| 6.30.1d | `רק חציו – כנגד שתי המחצות, שתיהן.` | *ardhá* against *ródasī* |
| 6.30.5a | no verb supplied | two verbs (Jamison) or one with two accusatives (Geldner): in the note |
| 6.31.3c *dáśa* | `*(ב)עשרה (?)*` | the numeral (Grassmann's translation, Oldenberg, Jamison); Zurich, Geldner: √*daṃś* "goad!" |
| 6.31.3d *áviver ápāṃsi* | `פעלת את המפעלים` | Zurich, Jamison; Geldner *rápāṃsi* |
| 6.32.2c *vāvaśāná* | `חפץ` | √*vaś* (Zurich, Geldner); Jamison hears "bellowing" too |
| 6.32.4a *nīvyā̀bhiḥ* | `ב*צרורות (?)*` | "tied in the loincloth" (Geldner); Jamison now √*vī* |
| 6.33.2c *ví … aśāyaḥ* | `לכל עבר *השגת (?)*` | the form is unclear; Jamison now "you penetrated through" |
| 6.33.3c *átkaiḥ* | `ב*גלימות (?)*` | the word is "cloak" everywhere; "lightnings" (Griffith, Grassmann) and the emendation *arkaíḥ* rejected |
| 6.33.3cd *vádhīḥ … darṣi* | `קטול … הַבְקַע` | both commands (Geldner) |
| 6.34.4ab | `*שני המאירים, (השמש) והירח (?)*`, `*צמוד (?)*` | near-insoluble; an elliptical dual (Geldner) |

**Zurich tags read otherwise** (in the word notes): 6.27.6c *pátyamānāḥ* (√*pat* 1), 6.28.3a *naśanti* (√*naś* "be lost": Grassmann, Geldner), 6.29.3a *dúvaḥ* (nominative), 6.31.2b *cyāvayante* (plural), 6.31.3c *dáśa*, 6.33.5b *mr̥ḷīká* (locative: Oldenberg, Jamison).

### Open decisions for the user
- 6.27.7: whose two red cattle? 6.28.8: "the mixing" or "the inseminator"?

### Progress log
- What rank 3 changed after the own lines: 6.25.4b, 6c; 6.26.1c, 6c, 7c; 6.27.3a, 4d; 6.28.2b; 6.29.3b; 6.32.4c, 5b; 6.33.3cd.
- Pass (b), by script both ways: 6.27.8a `זוגות` → `שניים־שניים` (*mithuná*), 6.32.3c `מנפץ` → `מרסק־המבצרים` (√*han*, beside √*ruj* `ניפץ` in 3d), 6.27.7a `המרעה` → `האחו הטוב`.
  Pass (c): `ההרים ישבו מַטָּה` (`מטה ההרים` read "below the mountains"), `מַטָּה` vocalized in 6.29.6d, 6.31.4a (it read "tilts"), `מִפַּחַד` 6.31.2a, `יוֹנֶה` 6.28.3a.
- **Copies:** 6.26.3d = 7.19.8d; 6.28.7c after 2.42.3c, 7d after 2.33.14a; 6.30.4c = 3.32.11a, 4.19.2c; 6.32.4b = 4.22.3b; near: 6.26.2b (6.10.6d), 6.30.1a (6.19.1c), 6.31.1a (2.9.4c), 6.33.2d (7.56.23d).
- `verify RV6.25-34 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### The text on its own terms
- Kin and non-kin alike can be the enemy (6.25.3); both armies' strength is the god's (6.25.6); Ārya and Dāsa foes are felled together (6.33.3).
- Peoples in dispute call one god, who holds them all in his two hands (6.31.1, 6.33.2).
- A question is answered by its own stanza with one word changed, "what?" to "it is" (6.27.1–2). What the "it" is, is not said.
- The mere noise of the thrown weapon bursts the farthest man (6.27.4).
- The cows are the god, without a "like", in the words of the heroic refrain of 2.12; the hymn does not call itself a blessing (6.28.5).
- Heaven and earth, "the two halves", equal one half of Indra (6.30.1). The rivers' work goes on "even today, even now" (6.30.3).
- The poet urges the god into a battle long since won (6.31.3).
- Indra breaks the rock with singers on their knees, "being a poet" (6.32.3).
- Insights go out from the god, songs come together in him (6.34.1); he is the thirsty man, and the offerings are the water (6.34.4).

### Key parallels
Shared motifs of cultures that never met: the god as water for the thirsty, Ps 63:2 (6.34.4c, **reversed**); cattle and god, 1 Kgs 12:28 (6.28.5a, divergence: living cows, praised); pasture and still water, Ps 23:2 (6.28.7b); the giver enriched, Prov 11:24 (6.28.2b);
thunder that breaks an army, 1 Sam 7:10 (6.27.4c); heaven too small for the god, 1 Kgs 8:27 (6.30.1d); the sun touched in battle, Josh 10:13 (6.31.3d); a law of nature not passed, Ps 148:6 (6.30.2b); doors and the sea, Job 38:8 (6.30.5a, divergence); rivers that always go, Eccl 1:7 (6.32.5d).

### Proposals for the shared renderings
- **First copies:** 6.29.5c → 6.37.5d `את אלה ממלא הנדבן, הנדחק קדימה,`; 6.26.2c → 6.46.1c `לך במחסומים, אִינְדְּרָה, לאדון־הקיימים, …`. **Near-copies to come:** 6.25.4c (6.66.8c), 6.33.5c (6.68.8c), 6.32.1b (6.49.12a), 6.29.2d (6.44.19a).
- **§5.13, the cows, revised:** √*pr̥c* `מזג` (4.38.10d, 6.20.6d), not `ערבב`; *goṣṭhá* `מרבץ־הפרות` (`רפת` is *gotrá*'s, `מכלאה` *vrajá*'s); *khilyá* `שדה־בור (?)`; *saṃskr̥tatrá* `מקום־הביתור (?)`. *táskara* `השודד`, *stená* `הגנב`, *gópati* `אדון־הפרות`, *hetí* `קליע` confirmed.
- **Names:** all the §3.1 rows of 6.25–27 hold; the peoples `בני וְרִצִ'יוַנְט`, `בני פְּרִתְהוּ`. Kuyava `קוּיַוָה` (6.31.3b) by hand, as the older books.
- **New words, 6.25–6.27:** *vithurá* `מתנודד`; *nr̥ṣáhya* `הכנעת־הגברים`; *vājineyá* `בן־זוכת־הפרס`; *sadhavīra* `שהגיבורים יחד איתו`; *mahína* `הכביר`; √*tū* red. aor. `העצים`; *maghavattvá* `היות בעל־שפע`; *varmín* `משוריין`; *sūyavasyú* `שוחר־האחו־הטוב`; *dūṇā́śa* 1 `קשה להשיגו`; *dvayá* `שניים־שניים`.
- **6.28–6.30:** *āmitrá* `שאינו בן־רעות`; *reṇúkakāṭa* `מאובק־העורף (?)`; √*med* caus. `השמין`; *aśrīrá* `חסר־תפארת`; *bhadravā́c* `טוב־הדיבור`; √*riś* `תלש`; *upapárcana* `מיזוג`; *brahmakārá* `עושה־נוסח`; *devávātatama* `הנחשק־ביותר־לָאֵלִים`; *ánūti* `אי־סיוע` (in the line `בלי סיוע`); *ásamātyojas* `שחוסנו אין לו שווה`.
- **6.31–6.34:** *sutakra* `הקנוי־בנסחט`; *satyasatvan* `אביר־האמת`; *prapathín* `המרחיק־במסע`; *madrík* `פונה אליי`; *nidā́na* `מוֹסֵרָה`; *purukŕ̥tvan* `רב־העשייה`; *purohán* `מרסק־המבצרים`; *nīvyā̀* `צרור (?)`; √*tak* `שעט`; *ánapāvr̥t* `בלי לסור`; *saúvaśvya* `שפע־הסוסים`; *svabhiṣṭí* `טוב־החסות`;
  *aparā́ya* `להבא`; *goṣátama* `הזוכה ביותר בפרות`; *stutí* `שבח`; *ukthārká* `אמירות־וזמרים`; *purugūrtá* `שרבים מהללים אותו`; *ŕ̥bhvan* `המיומן`; *purupraśastá* `המקולס־בידי־רבים`; *mimikṣá* `צמוד (?)`.
- **Recorded splits:** *paramá* `הרחוק ביותר` (6.27.4d); *pū́rva* / *ápara* `קדמי` / `אחורי` of place (6.27.5d); √*naś* 2 `אבד`; *mā́s* `ירח` (6.34.4a); *svabhiṣṭí* `טובת־החסות` against 7.101.2d `המיטיב`; *krándasī* (above). **Collisions:** *yodhá* and *yudhmá* `לוחם`; *mahína* and *mahín* `כביר`; *ájman* and *vartaní* `מסלול`; *stutí* and *stóma* `שבח`.

### Lessons for the guidelines
- `מטה` before a noun or after `אתה` is heard as "below" or "tilts": vocalize `מַטָּה`, or put the noun first.
- Read the commentary file one hymn at a time: a stretch cut by line numbers runs on into the next hymn and spoils its first reading.

### Review (reviewer 1)
**Blind order kept for all ten hymns:** the 257 readings were written from the Zurich files and `gra` alone, before our files, `data`, `tr`, Jamison or this section were opened. The coordinator's message had already named the points to weigh.
**Lines changed: 11 of 257:** fidelity 5, consistency 2, Hebrew 4. None in 6.28, 6.30, 6.33, 6.34.

| Reading | Label | Before | After | Why |
|---|---|---|---|---|
| 1 | 6.25.7c | `אשר לפני הָאָרִי,` | `אשר – *האָרִיִּים (?)* –` | below |
| 1 | 6.26.5b | `כאשר מאות, אלפים, … תבקיע` | `כדי שמאות, אלפים, … תבקיע` | "you made … when you will split" does not hold together; the form is an old subjunctive: purpose |
| 1 | 6.27.7d | `בהשתדלו (למסור) את בני וְרִצִ'יוַנְט לבן דֵּוַוָאטָה` | `את בני וְרִצִ'יוַנְט, בהשתדלו למען בן דֵּוַוָאטָה` | no verb is missing: 7c governs both accusatives; √*śak* desid. + dative as 5b |
| 1 | 6.31.3c | `*(את) העשרה (?)*` | `*(ב)עשרה (?)*` | the article was added outside `( )`, and `את` did not hang on `הילחם`, which has `ב` in 3ab |
| 1 | 6.31.4d | `הסוחט, הקנוי־בנסחט,` | `הסוחט, (אתה) הקנוי־בנסחט,` | a vocative of Indra, heard as an epithet of Divodāsa |
| 2 | 6.31.5a, 6.32.4a | `(אתה) ההוא,` | `אתה,` | *sá* with a 2nd person is `אתה` everywhere (6.17.2d, 6.22.11a, 6.33.4a) |
| 3 | 6.25.4a | `יזכה, בגוויותיהם,` | `בגוויותיהם, יזכה,` | heard "wins their corpses" |
| 3 | 6.29.6d | `ויהרוג מַטָּה מחסומים רבים` | `ומחסומים רבים יהרוג מַטָּה` | heard "below many obstacles", the part's own lesson |
| 3 | 6.32.2a | `שתי אמות המשוררים` | `שתי אמהות המשוררים` | heard "forearms" (6.19.3a); `אמהות` as 6.17.7d. Also note and intro |
| 3 | 6.32.2c | `חפץ` | `חָפֵץ` | heard "object" |

**6.31, 6.33, 6.34.1–4, independently:** the blind reading agrees with the lines, apart from 6.31.3c and 4d above; it left *dáśa* and 6.34.4a open. What rests on Jamison there and not on the text is in the notes, with her name.
**6.25.7c:** every other noun and adjective of the two lines, apart from the address, is a nominative plural, and the construction *puráḥ* + ablative is, in Jamison's own words, "problematic". 7.92.4b already has the plural for the poets' own men. The mark stays, and the note says that this is not `הָאָרְיָה`.
**6.27.1–2: the responsion is exact:** five `מה` and five `יֵשׁ`, in the same places, the rest of the two stanzas word for word the same. `יֵשׁ` is right in each: it is `אַיִן` / `יֵשׁ` of 6.24.5b and 10.129, and one word must serve all five. In 2a it can be heard as "there is", which the Sanskrit does not exclude; with the article it would be heard as a question.
**6.27, the rest, confirmed:** 1c (a nominative plural); 6a "a hundred and thirty" (the compound; "thirty hundred" has no support in the dictionaries); 7ab open; the names.
**6.28: the lines bless nothing and symbolize nothing,** and all 32 stay. 2d, 4a, 4b with their marks; 5a bare; 5c = F11. **√*pr̥c* `מזג` is right:** by `lexmap` it is `מזג` in nearly all its forms in Books 2–7 and 10 (with some preverbs `הפריד`, `התערב`), and `ערבב` only in *madhupŕ̥c* 2.10.6d (and for other roots).
In the notes and intro the mating of 8 was told as a fact, and the intro had the bull's seed "mixed into them"; now the lines are quoted, and the mating stands as Geldner's and Jamison's reading.
**The other points, confirmed:** 6.25.6c `גדולה` (Geldner; the form does not agree, and the note says so); 6.26.7cd (two parallel instrumentals, both "with"); 6.29.4ab; 6.33.2c with its mark; 6.33.3c (*átka* is a cloak everywhere); 6.34.4ab with the marks. **The six Zurich tags read otherwise are all justified.**
**First copies, confirmed:** 6.29.5c = 6.37.5d; 6.26.2c = 6.46.1c but for the last word.
**Consistency with 6.1–6.24 and the older books, by script, both ways:** the splits left are of sense or of number and are recorded above. *mahína* `הכביר` beside *mā́hina* `העצום` (2.19.3a) are two lemmas.
**Commonest slips, for the next translator:** (1) a verb supplied in `( )` although the line before governs both objects (6.27.7d); (2) a vocative beside another man's epithets needs `(אתה)` (6.31.4d); (3) plene words with a second reading (`אמות`, `חפץ`, `גוויות`); (4) an intro that says what the commentators say, not what the line says (6.28.8).
**For the coordinator:** `אמותיו` "his mothers" has the same ambiguity in 3.1.7d and 7.3.9c.
Checks: `build`, `verify RV6.25-34 --strict` no problems, `check_bible_quotes.py` 0; the rank-3 quotations of the notes matched by script against `tr` and Jamison's files.

## RV6.35–6.44 (part 6: Indra – eight times "when?" 6.35, rivers to the sea 6.36, the two kinds of bays 6.37, the months and days that make him grow 6.38, "this one", Soma, who lit the unlit nights 6.39, "for you it is pressed" 6.40, "without anger, come" 6.41, a call to the priests 6.42, the refrain "pressed for you: drink!" 6.43; eight tercets on Indra and Soma 6.44; translator 2, Round 12 run 1)

### Scope
RV 6.35–6.44, 264 pādas (7 × 20, 16, 12, 96), all drafted, built and verified.

### Sources consulted
Zurich text and morphology; Grassmann and MW for the new words; then `tr` (Griffith, Geldner, Grassmann; it has no Renou here, and Elizarenkova was filtered out unread) and Jamison VI.35–VI.44, printed one hymn at a time.
**Our lines of each of the ten hymns were on disk before `tr` or Jamison was opened for it** (a script refuses otherwise). The rank-3 wordings in the notes were matched by script against `tr` and Jamison's file.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| 6.35.2b *nīḷáyāse* | `*תקבץ־לקן־אחד (?)*` | from *nīḷá* "nest" (Jamison); Geldner "entangle in battle" |
| 6.35.5ab *gr̥ṇīṣé* | `*אני מהלל (?)*` | 1st sg., as everywhere else in our books and Jamison; Zurich, Geldner, Griffith: "you are praised" (the verb's accent suits their subordinate clause: hence the mark of doubt, reviewer 2). The stanza stays dark |
| 6.35.5b | `(פתחת)` | the doors have no verb |
| 6.36.2a–d | `אחרי חוסנו …`; `הֶעמידו עצמם אחרי …`; `אליו כופפים את הרצון` | *ánu* `אחרי` in both pādas; *ánu dadhire* also governs 2c (Jamison); Geldner joins 2c to 2d; *ápi* √*vr̥j* "bend toward" is one idiom: `אליו`, not `גם` (reviewer 2) |
| 6.36.5b | `העושרים מעל (עושרי) הָאָרִי` | as 6.20.1ab |
| 6.37.1c *svàrvān* | `הדל בעל־האור` | one caller, no commas (it was heard as an address); Jamison: two callers |
| 6.37.4a *váriṣṭhaḥ* | `הרחב ביותר` | our Hebrew for both Zurich lemmas; "choicest" (Grassmann, Jamison) in the note |
| 6.37.4d *sūrī́n* | `לנדבנים` | second accusative (Oldenberg, Jamison); Geldner genitive |
| 6.38.1 | subject unnamed | Agni or Indra; left open |
| 6.38.2b *ghóṣāt* | `יאזין!` | verb (Zurich, Geldner); Grassmann: "from the sound" |
| 6.38.3d *ádhi vardhat* | `יגדל על אִינְדְּרָה` | Geldner; Jamison "puts strength in Indra" |
| 6.39.2ab | no verb supplied | `ניפץ` of 2c serves it (Jamison) |
| 6.39.2d *yodhat* | `יילחם` | subjunctive (Zurich, Jamison); Geldner preterite |
| 6.40.3a | `בסוֹמָה הסחוט` | locative (padapāṭha) |
| 6.40.5a *pā́rye diví* | `ביום המעביר` | the decisive day (Geldner); "highest heaven" (Grassmann) |
| 6.42.4c *jényasya* | `של כל (איש) מולד מתגרה` | a genitive that depends on "the slander" of 4d (reviewer 2); a man of our own birth (Geldner); "high-born" (Griffith) |
| 6.43.2b *mádhyam ántam* | `על האמצע ועל הקץ` | objects of *rákṣase*; the pressings only in the note |
| 6.44.2b *dāmā́* | `נתינה` | the lemma's Hebrew; "giver" (Geldner, Grassmann) in the note |
| 6.44.6c *vípaḥ* | `*המלהיבות (?)*` | as elsewhere, words (Jamison); "fingers(?)" (Geldner), "twigs" (Grassmann) |
| 6.44.7b *papānáḥ* | `אחרי שנשתה` | passive with 8a: 7–8 are about Soma (Geldner, Jamison) |
| **6.44.7c** | `*העבות המנערות (?)*` | two words only here; Geldner leaves a gap |
| 6.44.1–3c *te* | `לך / הוא ההתבסמות` | the genitive belongs to *mádaḥ* ("is your exhilaration": Geldner), not to the soma (reviewer 2) |
| 6.44.3ab *ná* | `כמו מי שגדל …`, `כמו נמרץ …` | *ná* follows the word compared (Geldner, Jamison; reviewer 2) |
| 6.44.18d *ardháṃ* √*kr̥* | `לחצי` | the idiom of 2.30.5d (Jamison, Grassmann); Geldner "take sides" (reviewer 2) |
| 6.44.12d *maghónaḥ* | `אותך, (וגם) את בעלי־השפע` | acc. pl. (Zurich); Geldner and Jamison: "cheat them of you" |
| 6.44.17c *abhiṣeṇá* | `אשר צבאם עלינו` | *sénā* `צבא` (Geldner); missiles (Grassmann) |
| 6.44.22b √*stabhāy* | `עצר` | elsewhere `תמך`; here an enemy is made immobile |
| **6.44.23d** *tritéṣu* | `*השלישיים (?)*` | adjective to "realms of light" (Grassmann, Griffith, Jamison); Zurich and Geldner: Trita |
| 6.44.24c | no verb supplied | `החזיק` of 24d serves it; Geldner supplies "laid" |

### Open decisions for the user
- 6.44.23d: "the third realms of light" or "among the Tritas"? 6.38.1a: name the one who drank?

### Progress log
- What rank 3 changed after the own lines: 6.35.4b, 5a, 5b; 6.36.2b–d, 5b; 6.38.1c, 1d; 6.39.2d, 3c; 6.40.5a; 6.44.6a, 7b, 12d, 18c, 23cd. Further own corrections: 6.36.4c, 5a; 6.37.1c; 6.41.2a, 4a; 6.42.1cd, 4cd; 6.43.2b.
- Pass (b), by script both ways: no second Hebrew introduced except the splits below. Pass (c): bare nominatives between commas moved beside their verb (6.44.14b); `שָׁתָה`, `יוֹנוּ`, `תְּאָרִים`, `נְסוֹךְ` vocalized.
- **Copies:** 6.35.2d = 6.19.9d; 6.36.4d = 3.46.2c; 6.37.5d = 6.29.5c; 6.40.4c = 7.29.2d; 6.40.5d = 4.34.7b; 6.44.15a = 6.23.3a; near: 6.36.3d (6.19.5d), 6.36.5b (6.20.1ab), 6.44.19a (6.29.2d), 6.44.21b (7.5.2b).
- `verify RV6.35-44 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### The text on its own terms
- "When?" is asked of the god's gifts and of his coming alike (6.35.1–3).
- One word, "the bays", is the god's horses and then the drops of Soma (6.37.1–2).
- Praise, sacrifice and time itself make the god grow: months, autumns, days (6.38.4); in 6.24.7 they do not age him.
- Soma is a poet and a speaker (6.39.1), and lights the nights (6.39.3).
- Vigour goes from god to worshipper and back in the same formula (6.40.1d, 4d).
- The god may come angry; the first request is that he should not (6.41.1).
- The strength that looks like Indra's own is what Soma gave him (6.44.1–3, Jamison's reading of *ná*).
- Soma does the deeds usually Indra's: holds the Paṇi fast, props heaven and earth, puts light *inside* the sun (6.44.22–24). The tercet names him only in its last line.

### Key parallels
Shared motifs of cultures that never met: "when shall I come?", Ps 42:3 (6.35.1a, divergence: here the god is to come); one king of all, Ps 47:8 (6.36.4d); the poor man who calls, Ps 34:7 (6.37.1c); night made bright, Ps 139:12 (6.39.3a, divergence);
no helper among men, Ps 146:3 (6.44.10c); the light of the sky, Gen 1:17 (6.44.23b, divergence).

### Proposals for the shared renderings
- **Refrains, fixed at the first copy:** 6.43.1–4c `זה הסוֹמָה ההוא, אִינְדְּרָה, סחוט לך: שְׁתֵה!` (replaces the §5.13 draft); 6.44.1–3c `הסוֹמָה הסחוט ההוא, אִינְדְּרָה, לך` (corrected by reviewer 2), 1–3d `הוא ההתבסמות, אדון־הכוח־העצמי.` (*svadhā́* `כוח עצמי`, not transcribed).
- **New words, 6.35–6.40:** *ráthakṣaya* `שוכן־מרכבה`; *sahasrapoṣyà* `שגשוג של אלף`; *viśvápsu* `של כל הצורות`; *áśvaścandra* `שזוהרו סוסים`; *śukradúgha* `שחליבתו בוהקת`; *syūmagŕ̥bh* `תופס־המושכות`; *dúdhi* `משתולל`; *uktháśuṣma* `שסערו אמירות`; *sucakrá* `טוב־גלגלים`; *rathyà* `(סוס) המרכבה`;
  *tuvikūrmítama* `עצום־המעש ביותר`; *vajrivant* `בעל־הוַגְ'רָה`; *hániṣṭha* `הורג ביותר`; *índrahūti* `קריאה לאִינְדְּרָה`; √*vas* 3 `שהה`; √*tan* `רעם`; *vípramanman* `שהרהוריו נלהבים`; *vacaná* `הדובר`; *sacaná* `המתלווה`; *árugṇa* `שלא נופץ`; *adyút* `חסר־ברק`; *arúc* `חסר־נצנוץ`; *aviṣá* `בלי רעל`.
- **6.41–6.44:** *áheḷamāna* `בלי רוגז`; *kākúd* `חך`; *araṃgamá* `הבא־כראוי`; *ápaścāddaghvan* `שאינו מפגר מאחור`; *somapā́tama* `שותה־הסוֹמָה ביותר`; *tīvrasút* `חריף־הסחיטה`; *mā́ghona* `של בעל־השפע`; *rayíṃtama* `רב־העושר ביותר`; *dyumnávattama* `בעל־ההדר ביותר`; *svadhāpati* `אדון־הכוח־העצמי`;
  *tuviśagma* `עצום־התועלת`; *áprahan* `שאינו הורג`; *sakṣít* `שוכן יחד`; *uruṣyā́* `בהרחיבו`; *várṣīyaṃs* `גבוה יותר`; *martyatrā́* `בקרב בני־התמותה`; *radhracódana* `מדרבן־העלוב`; *jásvan* `המורעב`; *jeṣá* `כיבוש`; *vŕ̥ṣaraśmi* `שמיתריו פרים`; *asmatrā́ñc* `הפונה אלינו`; *vajraváh* `מוביל־הוַגְ'רָה`; *svādú* `מתוק`; *dáśayantra* `בעל־עשרת־הרסנים`.
- **Recorded splits:** *śrútya* `ראוי־לשמיעה` beside √*śru* `מפורסם`; √*stabhāy* `עצר` (6.44.22b); *adāmán* `חסר־נתינה` (6.44.12d) beside `בלי קשר` (6.24.4d: another *dā́man*); *mitrá* `רֵעַ` (6.44.7a, common noun); *tritá* `שלישי (?)` (6.44.23d); *vr̥trá* `מחסום` (6.44.14b). **Collisions:** *svādú* and *mádhumant* `מתוק`; *vacaná* and √*brū* ptc. `הדובר`; *barháṇā* and *śávas* `עוצמה`; √*tan* (6.38.2b) and √*stan* `רעם`; *áprahan* and *ághnant* `שאינו הורג`.

### Lessons for the guidelines
- An epithet of the caller between two commas, in a line addressed to a god, is heard as the god's: write it without commas (6.37.1c).
- Where stanzas do not name their subject (6.39.2–4 "this one", 6.44.7–8), say who it is in the notes and keep the line bare.

### Review (reviewer 2)
**Order.** Reading 0 was kept for all ten hymns: `blind-RV6.35-44.tsv` (264 lines) was written from the Zurich files, `gra` and `mw` alone; the annotated files, intros, this section and the list of points were
opened after it. (A `grep '^##'` of this file, for the coordinator's notes, showed this part's header line; nothing else.) The blind reading was itself wrong in 6.35.3c (*dhíyo ná*: the thoughts are the simile) and 6.44.7b (*papānáḥ* passive).
**39 `>` lines changed:** 15 for fidelity (against the blind reading and the Zurich morphology), 6 for consistency, 18 for the Hebrew.

| Label | Before | After | Why |
|---|---|---|---|
| **1. Fidelity** | | | |
| 6.35.2a, 2b | `גברים אל גברים`, `גיבורים אל גיבורים` | `עם` … `עם` | instrumental; "with" also leaves battle or alliance open |
| 6.35.4d | `הַנְצֵץ נא (אותם), טובי־נצנוץ!` | `… הַנְצֵץ נא את טובי־הנצנוץ!` | an object, heard as an address to the Bharadvājas |
| 6.35.5b | `אני מהלל` | `*אני מהלל (?)*` | the accent suits the *yád* clause ("you are praised"): a crux needs its mark |
| 6.36.2d | `(אליו) כופפים …, גם ב…` | `אליו כופפים …, ב…` | *ápi* is the preverb, rendered twice |
| 6.38.1d | `במתנת העם` | `במתנת העם (הזה)` | *daívyasya … jánasya* is one phrase over the line-end |
| 6.38.5b | `שגדל למתת ולמפורסם` | `ושגדל למתת מפורסמת` | *śrutā́ya* qualifies *rā́dhase*; *ca* joins the participles |
| 6.42.4c, 4d | `הלא מכל מולד המתגרה (בנו), / מן ההשמצה, יציל` | `הלא – של כל (איש) מולד מתגרה – / מן ההשמצה יציל` | genitive, not ablative |
| 6.44.1c, 2c, 3c | `… אִינְדְּרָה, שלך,` | `… אִינְדְּרָה, לך` (+ `הוא ההתבסמות`) | **the refrain:** *te* belongs to *mádaḥ* |
| 6.44.3a, 3b | `גדלת, כמו בעוצמה, / נמרץ, כמו בסיועים שלך` | `(אתה) כמו מי שגדל בעוצמה, / כמו נמרץ בסיועים שלך` | *ná* follows *vr̥ddháḥ*, *turáḥ* |
| 6.44.6d | `לכל עבר עולים, כאשר הם שוכנים יחד` | `כאשר לכל עבר הם עולים, שוכנים יחד` | *yád* governs *róhanti* |
| **2. Consistency** | | | |
| 6.36.2a, 2b, 2c | `אל חוסנו` / `אחר` / `ואחר` | `אחרי` ×3 | one *ánu*; `אחרי` in 34 lines |
| 6.44.17d | `נסוגים, כְּתוֹשׁ` | `את הנסוגים כְּתוֹשׁ` | as 3.30.6c; an unmarked object |
| 6.44.18d | `לצד שלנו` | `לחצי שלנו` | the idiom of 2.30.5d |
| 6.44.23d | `המוסתר` | `החבוי` | *gūḷhá* in every book |
| **3. Hebrew** | | | |
| 6.35.3b, 5d; 6.37.4d | `נוסח של כל הצורות, העצום ביותר`; `בנוסח, הנלהב, קַדֵּם`; `ושפע, נועז, אתה מחלק` | the vocative moved away from the noun | heard as the epithet of "formulation", "bounty" |
| 6.35.5a | `אף אחרת` | `אף (בדרך) אחרת` | heard as "even another (community)" |
| 6.36.3b, 5a, 5d; 6.37.2c; 6.40.2d; 6.41.3b; 6.44.5d, 8d | – | commas and word order only | a word cut off from its verb; a bare name between commas |
| 6.37.4c | `אשר בו` | `(שכר) אשר בו` | a relative cut from its noun by 4b |
| 6.38.5c; 6.41.4d; 6.44.13a | `בגדול, בעז`; `התקפים`; `לגדול` | `בַּגָּדוֹל, בָּעַז`; `הַתְּקָפִים`; `לַגָּדוֹל` | "with strength / a goat"; "attacks"; "to grow" |
| 6.44.6b, 7d | `להציע`; `בהרחבה` | `להציע (כמצע)`; `בהרחיבו (להם)` | "to propose"; "at length" |

**Notes, headings, intros:** the headings of 6.44 cut two tercets (now 7–9, 10–12, 13–15); `kadā́` / `kárhi` counted (eight times "when?", not six); intros of 6.35 (a quotation that was 6.39.1d's), 6.37, 6.38, 6.40, 6.42 told requests as facts or
said more than the lines ("the same meeting", "what frightens the speaker"); 6.39 `החשוכים` ("the benighted"); three missing forms in the word analyses.
**Refrains:** 6.43.1–4c **confirmed** (*te* dative with *sutáḥ*, *indra* vocative, *ayám* the subject, *sá sómaḥ* the predicate); 6.44.1–3c **corrected**, 1–3d confirmed.
**The points weighed:** *nīḷáyāse* stays (7.56.1a *sánīḷa* `בני קן אחד`); 6.38.1 stays without a subject, and does not mislead: the full stop after `שָׁתָה מכאן` leaves both readings; 6.44.6c stays `המלהיבות`, as 4.48.1b; 6.44.7c: the guess stays, in italics with `(?)`, and
the note says it is one; 6.44.12d `(וגם)` stays (two accusatives, the only reading that needs no unparalleled construction); 6.44.22b `עצר` stays (Grassmann: "festhalten, fesseln").
**6.44.23d, ruling:** `השלישיים (?)`, not the name: Trita has no other plural, no story has several Tritas finding soma (Jamison), and the form agrees with *rocanéṣu*; the name stays in the note. **6.44.21–24:** 21 is Indra ("you"), every *ayám* of 22–24 is Soma (22d *índuḥ*, 24d *sómaḥ*).
**All six copies** (6.35.2d, 6.36.4d, 6.37.5d, 6.40.4c, 6.40.5d, 6.44.15a) are identical in wording to their first copies.

**The commonest slips:** a vocative after a noun with the article is heard as its epithet; a genitive or a particle (*te*, *ná*, *yád*, *ápi*) attached to the wrong word, above all over a line-end; an unmarked object; bare plene words with a second reading
(`בעז`, `לגדול`, `התקפים`); an intro that tells a wish as a fact.
**Left to the coordinator:** 2.30.5d and 6.44.18d now share `לחצי` (against `צד` in 4.32.1b, 6.27.5d, another sense); *dāmán* `נתינה` in 6.44.2b, where Grassmann and Geldner have "giver" (kept: the lemma's Hebrew, with the note);
vocalizing `תְּקָפִים` in 3.3.5c, 3.26.4a, 3.31.13d, 4.19.4b.
`build` done; `verify RV6.35-44 --strict`: no problems; `check_bible_quotes.py`: 0.

## RV6.45–6.47 (part 7: Indra – the young friend, and Br̥bu the generous Paṇi 6.45; a threefold shelter, the darts in the air, the horses like hawks 6.46; the composite 6.47: Soma, the wide world, Indra of every form, the narrow earth, the gifts, the chariot, the drum; translator 2, Round 12 run 1)

### Scope
RV 6.45–6.47, 277 pādas (100 + 56 + 121), all drafted, built and verified.

### Sources consulted
Zurich text and morphology; Grassmann and MW for the new words; then `tr` (Griffith, Geldner, Grassmann; no Renou here, Elizarenkova filtered out unread) and Jamison VI.45–VI.47, one hymn at a time.
**Our lines of each hymn were on disk before `tr` or Jamison was opened for it.** The rank-3 wordings in the notes were matched by script. For 6.47.18 our own Hebrew of BAU 2.5.19 (Book 22) was read before drafting, as the coordinator asked.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| 6.45.2c, 12c, 15c √*ji hitáṃ dhánam* | `כבש את ההון המוצב` | one phrase through the hymn; *jétar* `כובש` here (elsewhere `מנצח`) |
| 6.45.8b *ūcúḥ* | `אמרו` | Zurich, Geldner; Jamison, Oldenberg: √*uc* "are at home" |
| 6.45.22c | `לבעל־היכולת, כמו לשור` | the simile kept as it stands |
| 6.45.24a *kuvítsa* | `*מישהו (?)*` | an indefinite (Grassmann, Geldner, Jamison), not a name |
| 6.45.26b | `פרה אתה` | bare, no "like" (Geldner adds it) |
| 6.45.16a *yá éka ít* | `אשר לבדו אכן` | as 6.22.1a (reviewer 2) |
| 6.45.31a, 31c | `בְּרִבּוּ, של הַפַּנִי`; `*הסבך (?)* שעל הגַנְגָּה` | the genitive goes with "peak" (Grassmann, reviewer 2); Geldner: "high above the Paṇis"; 31c Geldner; Jamison: "girth"; Grassmann: a man's name |
| 6.45.33a *aryáḥ* | `(אף) הָאָרִיִּים` | nom. pl. (Zurich, Geldner); Jamison: "away from the *arí*" |
| 6.46.4b | `*הפראי (?)*, (אתה) *שכמוך כפסוק (?)*` | *ŕ̥cīṣama* is unexplained (Geldner leaves dots) |
| 6.46.4d | `על הגופים, על המים, על השמש` | locatives of the stake, as 6.25.4 |
| 6.46.9d–10b | `מאלה, אשר …` | the patrons; 10ab depends on *ebhyaḥ* (Geldner, Jamison) |
| 6.46.14b, 14d | `*כאשר אחרי הקריאה (בא) הרעש (?)*`; `*על הפרה (?)*` | the cow is the prize (Geldner, Jamison now); Grassmann: the rein |
| 6.47.1a *svādú* | `טעים` | beside *mádhumant* `מתוק` in one line |
| 6.47.2cd | one verb, `ריסק לגזרים` | Grassmann; Geldner and Jamison supply "did" |
| 6.47.8b *svàrvat* | `אור של שמש` | `אור בעל־אור` is no Hebrew |
| 6.47.9d | `*אַל יעבור אותנו עושר הָאָרִי (?)*` | *rā́yo aryáḥ* one phrase, as 4.48.1b (Geldner; reviewer 2); Thieme, Zurich: *rā́yaḥ* accusative |
| **6.47.15d** | `את הקודם למאוחר` | the text's order (Geldner, Grassmann); Jamison: the last first. In walking both happen; in the note |
| 6.47.16d, 17c | `*מכסה ומכסה (?)*`, `*אי־ההיענויות (?)*` | √*sku*, *ánānubhūti*: no agreement |
| **6.47.18** | BAU 2.5.19bc word for word | see Proposals |
| 6.47.21ab | noun left out, as the source | the nights (Geldner) or the enemy's brood (Jamison) |
| 6.47.21d *udávraje* | `באוּדַוְרַגַ'ה` | a place (Geldner); Jamison: an epithet |
| 6.47.25b *abhy àyaṣṭa* | `לבני בְּהַרַדְוָאגַ'ה זבח` | Zurich √*yaj*; "honoured" (Geldner) in the note |
| 6.47.26c, 27c *góbhiḥ* | `בפרות` | the riddle stays; the leather is in the note |
| 6.47.29b *víṣṭhita* | `העומד (וגם) הנע` | Geldner, Grassmann: "spread out" |

### Open decisions for the user
- 6.47.15d: "the first last" (the text's order) or "the last first" (Jamison)?

### Progress log
- What rank 3 changed after the own lines: 6.45.33a; 6.46.6cd, 14b–d; 6.47.8c, 15c, 20d. Further own corrections: 6.45.5b, 7c–8c, 16a, 22a, 23a; 6.47.6d, 7c, 9d, 13c, 14d, 20ac.
- A slip: Jamison's 6.47 was printed before `tr` 6.47 was (a missing gloss stopped the script); the lines were already on disk.
- **Copies:** 6.45.27 = 3.41.6; 6.46.4c = 7.32.25c; 6.46.1c = 6.26.2c (to `לאדון־הקיימים`); 6.47.12d = 4.51.10d; 6.47.13ab = 3.1.21cd = 3.59.4cd; 6.47.18 = BAU 2.5.19bc; near: 6.45.25c (3.41.5c), 6.47.10b (6.3.5b), 6.47.13d (7.58.6c).
- `verify RV6.45-47 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0. (The one repeated-line difference it lists, 10.14.6d, is an older one: "their" / "his".)

### The text on its own terms
- The god gives vigour even to the uninspired and wins even with a slow horse (6.45.2); he helps "one, two, and such as we are" (6.45.5).
- A Paṇi, elsewhere the enemy who hides cattle, is praised as the greatest giver (6.45.31–33).
- The poet asks for himself whatever strength the other peoples have (6.46.7–8). The hymn ends in mid-race, without a main clause (6.46.13–14).
- "Lead us to a wide world" (6.47.8) and "the earth, though wide, has become narrow" (6.47.20) stand in one hymn.
- Indra helps only the strong, drops old friends for later ones, hates the prosperous (6.47.15–17); the stanza of the many forms follows directly (6.47.18). It says that he takes every form, to be looked at, by his *māyā́s*; it speaks of no One behind the many.
- The chariot is a tree, water and cows, and is addressed as a god (6.47.26–28). The drum is Indra's fist (6.47.30).

### Key parallels
Shared motifs of cultures that never met: the race is not to the swift, Eccl 9:11 (6.45.2c); the arrow that flies, Ps 91:5 (6.46.11c); brought out to a wide place, Ps 18:20 (6.47.8a); he brings low and lifts up, 1 Sam 2:7 (6.47.15d);
"you saw no form", Deut 4:15 (6.47.18a, divergence); from the narrow place, Ps 118:5 (6.47.20b, divergence); the trumpets of war and remembrance, Num 10:9 (6.47.29b).

### Proposals for the shared renderings
- **6.47.18 and BAU 2.5.19:** the Upaniṣad's Hebrew fits the Rigveda and was copied unchanged (`תואם`, `בתחבולות`, `רב־צורות` carry no later doctrine). One loss in both: `תואם` hides the figure *rūpáṃ-rūpam práti-rūpaḥ*; it is in the note. Reviewer 2 proposes `תואם־צורה` for both places.
- ***svādú* `טעים`:** 6.44.21d has `מיץ מתוק`; `מיץ טעים` would make the lemma one (not changed: a reviewed line).
- **New words, 6.45:** *súnīti* `הנהגה טובה` / `טוב־ההנהגה`; *aviprá* `שאינו נלהב`; *anāśú* `שאינו מהיר`; *ukthaśaṃsín* `מקלס־אמירות`; *amitrahán* `הורג שאינם בני־רעות`; *makṣū́javastama* `המהיר ביותר במרוצתו`; *rathī́tama* `רוכב־המרכבה ביותר`; *abhiyúgvan* `תוקף`; *rakṣohátya* `הריגת הרקשסים`; *kīricódana* `מדרבן־הדל`; *bráhmavāhastama* `מובל־הנוסחים ביותר`;
  *kákṣa* `סבך (?)`; *gāṅgyá* `שעל הגַנְגָּה`; *sahasradā́tama* `הנותן־אלף ביותר`.
- **6.46:** *sahásramuṣka* `בעל־אלף־האשכים`; *mīḷhá* `קרב־שלל`; *pibdaná* `מוצק (?)`; *suṣáha* `קל־לגבור־עליו`; *svastimánt* `בעל־השלום`; *parṇín* `בעל־נוצות`; *tigmámūrdhan* `חד־ראש`; *klóśa* `קריאה`; *sváni* `רעש`; *ā́mis* `בשר`.
- **6.47:** *varimán* `רוחב`, *varṣmán* `גובה`; *citradŕ̥śīka* `מבהיק למראה`; *śukrásadman* `שמושבו בוהק`; *rayisthā́na* `מקום־העושר`; *atipārayá* `מעביר־מֵעֵבֶר`; *vāmánīti* `מנהיג־אל־הטוב`; *śatāvan* `בעל־המאות`; *jīvā́tu* `חיים`; *devávant* `מלווה בָּאֵלִים`; *sutrā́man* `טוב־החילוץ`; *edhamānadvíṣ* `שונא־המתעשר`; *prátirūpa* `תואם`; *praticákṣaṇa* `שיביטו בו`; *pákṣas* `צד`;
  *agavyūtí* `בלי מרעה`; *aṃhūraṇá* `צר`; *jā́* `צאצאה`; *kóśayī* `תיבה (?)`; *ádhibhojana* `הנאה נוספת (?)`; *hiraṇyapiṇḍá* `גוש זהב`; *práṣṭimant* `עם סוסי־צד`; *vīḍvàṅga* `איתן־איברים`; *asmátsakhi* `חבר שלנו`; *āsthātár* `העומד על`; *jétva* `שיש לכבוש`; *ojmán* `כוח`; *dundubhí* `תוף`; *muṣṭí* `אגרוף`; *áśvaparṇa* `שכנפיו סוסים`; *Udavraja* `אוּדַוְרַגַ'ה` (by hand).
- **The drum's verbs:** *úpa* √*śvas* caus. `בנשימתך מַלֵּא`, √*krand* `שאג`, √*stan* `רעם`, √*pruth* `נחר`; √*vad* int. `מדבר ומדבר`.
- **Recorded splits:** *supārá* `טוב־ההעברה` of a god (6.47.7c) beside `נוח לחצייה` of rivers; *svàrvant* `של שמש` (6.47.8b); *pánthā* `מסלול` beside *ádhvan* `דרך` (6.46.13c, as 6.16.3b); *asamaná* `לא־חֲלָקָה` (against 7.5.3b `מפוזרים`); *dhenú* `חולבת` beside *gó* (6.45.28c); √*vr̥t* int. `פונה` of birds (6.46.14c); *jétar* (above). **Collision:** *ojmán* and *bála* `כוח`.

### Lessons for the guidelines
- When two lemmas with one Hebrew word meet in one line (6.47.1a *svādú*, *mádhumant*), split there and propose the change for the older place.

### Review (reviewer 2)
**Order.** Reading 0 was kept for all three hymns: `blind-RV6.45-47.tsv` (277 lines) was written from the Zurich files and `gra` alone, before our files, this section, `data`, `tr` or Jamison were opened. Before it, this part was seen only through the coordinator's
table of parts and the pre-set rows of renderings §5.13 (Br̥bu, the drum), read for part 6. The blind reading left open 6.45.8b, 6.46.14b, 6.47.9d, 6.47.16d, 17c.
**19 `>` lines changed:** 6 for fidelity, 5 for consistency, 8 for the Hebrew.

| Label | Before | After | Why |
|---|---|---|---|
| **1. Fidelity** | | | |
| 6.45.8b | `הטובות מונחות` | `הטובות (מונחות) מטה` | only *ní* is in the text |
| 6.45.31a | `מעל הַפַּנִי` | `של הַפַּנִי` | *paṇīnā́m* is a genitive (with "peak"); *ádhi* governs the locative of 31b |
| 6.45.33a | `(אף) הָאָרִי` | `(אף) הָאָרִיִּים` | nom. pl. (Zurich), as 7.92.4b |
| 6.47.9d | `אַל יעבור את עושרינו (איש) של הָאָרִי` | `*אַל יעבור אותנו עושר הָאָרִי (?)*` | *rā́yo aryáḥ* is one phrase in our books (4.48.1b, 6.14.3b, 6.36.5b), and no man need be supplied; the singular verb stays a crux |
| 6.47.14a | `כמו גל במורד` | `כמו גל מן המורד` | *pravátaḥ* ablative (Zurich) |
| 6.47.26a | `הֱיֵה נא` | `אכן הֱיֵה נא` | *hí* was left out |
| **2. Consistency** | | | |
| 6.45.16a | `אשר הוא האחד לבדו` | `אשר לבדו אכן` | *yá éka ít* as 6.22.1a; one *éka* had two words, and "the One" is not in the line |
| 6.45.22a | `ליד הסחוט` | `בסחוט, יחד` | *suté sácā* as 3.53.10b |
| 6.45.29a | `המרובה ביותר ברבים` | `הראשון מן הרבים, ברבים` | *purūtáma* in all nine older lines |
| 6.46.13c | `הלא־ישרה, בנתיב` | `הלא־חֲלָקָה, במסלול` | *pánthā* beside *ádhvan* as 6.16.3b; "uneven" (Jamison), not a second "crooked" |
| 6.47.25a | `לנוטלים` | `למקבלים` | √*dhā* middle "receive" (§11.71) |
| **3. Hebrew** | | | |
| 6.45.4c | `דאגתנו הגדולה` | `הדאגה הגדולה לנו` | heard as "our great worry" |
| 6.45.6c, 6.47.16a | `אתה נאמר`; `נשמע שהוא גיבור` | `נאמר שאתה`; `נשמע שהגיבור מאלף` | no Hebrew; "it sounds as if he is a hero" |
| 6.46.4b | `שכמוהו כפסוק` | `(אתה) שכמוך כפסוק` | the vocative was heard as an epithet of the battle |
| 6.47.29a | `הַנְשֵׁם את הארץ` | `בנשימתך מַלֵּא את הארץ` | heard as "resuscitate"; *úpa* √*śvas* caus. "fill with roaring" (Grassmann) |
| 6.47.30b; 6.45.12c, 6.47.25b | – | `(הלאה)`; a comma dropped | "presses the obstacles"; verb cut from its object |

**Headings, intros, notes:** the title of 6.45 was "the one god" (`האל האחד`) and a heading "the One": now `החבר הצעיר` and words of the lines; the heading "the great worry" is gone. The intro of 6.47 said "one god" of stanza 18: now "Indra".
Notes corrected: 6.46.9d (Jamison does not read "the spear of these"; 10a refers to the patrons in that commentary too), 6.47.18c (Jamison does see *māyā́* nearing "illusion" here), 6.47.22c (Atithigva: "probably" another name).
**The points weighed.** *kuvítsa*, *kákṣa*, *ŕ̥cīṣama*, 6.46.14b, 14d, 6.47.4c, 16d, 17c, 21, 22b, 23b: kept, the marks of doubt are right. 6.46.9d–10b: "these" are the patrons. *ayám* in 6.47.1–5 is Soma throughout (4d), though 5cd uses Indra's epithets; `אשר` of 2c is Indra.
**6.47.15d, ruling:** `את הקודם למאוחר` stays: the text's order, and stanza 17 tells the same (the former friends dropped, the later taken); Jamison's reading in the note. 6.47.25b `זבח` stays (Zurich √*yaj*), with its note. 6.47.29b `העומד (וגם) הנע` stays: MW has *viṣṭhita* "stationary, opposed to *jagat*" for the Rigveda.
**6.47.18:** every word fits the Rigveda's Sanskrit, and line, note and intro keep the later doctrine out. A Hebrew that shows *rūpáṃ-rūpam práti-rūpaḥ*: `לכל צורה וצורה נהיה תואם־צורה` ("form-matching", the compound as it is built). Recommended for both places, **not entered**: it must change BAU 2.5.19b too.
**6.44.21d** `מיץ טעים`: confirmed. **The gift list 22–25:** all numbers and things confirmed (10 chests, 10 horses; 10 horses, 10 casks, 10 garments, 10 lumps of gold; 10 chariots, 100 cows). **The drum:** √*śvas* `נשימה`, √*krand* `שאג`, √*stan* `רעם`, √*pruth* `נחר`, one Hebrew each.
**All copies** (6.45.27, 6.46.1c, 4c, 6.47.12d, 13ab, 18) hold.

**The commonest slips:** a title or heading that says more than the lines ("the one god"); a case or a small word lost (*pravátaḥ*, *paṇīnā́m*, *hí*); a second Hebrew for a word that `lexmap` has (*purūtáma*, √*dhā* middle, *éka ít*); a fixed word that says something else in its new line (`דאגתנו`, `הַנְשֵׁם`, `נשמע ש`);
a note that gives Jamison a view the commentary does not hold.
**Left to the coordinator:** `תואם־צורה` in 6.47.18a and BAU 2.5.19b; *prámati* `דאגה` in 7.29.4d, 2.29.2a, 4.16.18c ("our worry" to the ear); *dādhāra* `החזיק` (6.44.24d, 6.47.4d; Jamison, after Kümmel: always "holds", as 3.59.1b `מחזיק`).
`build` done; `verify RV6.45-47 --strict`: no problems; `check_bible_quotes.py`: 0.

## RV6.48–6.52 (part 8: the composite 6.48: Agni, the cow of all milk, Pūṣan, the Maruts, "one single time"; the All-Gods: the two daughters and the stars 6.49, the motherly healers 6.50, the wrong done by another, and *námas* itself 6.51, seeing the sun rise 6.52; translator 2, Round 12 run 1)

### Scope
RV 6.48–6.52, 336 pādas (89 + 61 + 60 + 64 + 62), all drafted, built and verified.

### Sources consulted
Zurich text and morphology; Grassmann and MW for the new words; then `tr` (Griffith, Geldner, Renou, Grassmann; Elizarenkova filtered out unread) and Jamison VI.48–VI.52, one hymn at a time.
**Our lines of each hymn were on disk before `tr` or Jamison was opened for it.** The rank-3 wordings in the notes were matched by script. Sāyaṇa is cited (6.52.16c) only through Jamison.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| 6.48.1d *mitrá* | `כמו רֵעַ אהוב` | the noun (Geldner, Jamison); Renou: the god |
| **6.48.2a** *hinā́yám* | `כי הוא, זה, נוטה אלינו` | *hiná* + *ayám* (Grassmann, Geldner); Jamison: *hí nā́ ayám* "for this man" |
| 6.48.5b *píprati* | `*מעבירים (?)*` | √*pr̥* "carry over" (Jamison); "nourish" (Geldner), "fill" (Renou) |
| 6.48.13a *dhukṣata* | `חִלְבוּ` | imperative (Geldner, Jamison); Renou: 3rd sg. |
| 6.48.14c *sr̥prábhojas* | `*שמזונו חלקלק (?)*`, of Aryaman | Jamison; Geldner joins it to Viṣṇu |
| **6.48.16c** | `האיבות הָרָעוֹת של הָאָרִי!` | first copy: **6.59.8b copies it** |
| 6.48.17 | 17cd between `*…(?)*` | no agreement on the stanza; no verb in 17c |
| 6.48.18a | the god is likened to the skin | the genitive (Jamison); Geldner: the friendship |
| 6.48.20ab | `טובה, של הטוב, / תהיה ההנהגה, נדיבה` | two predicates (review); Geldner: attributive |
| 6.48.21a | `אשר` | left open; Jamison: Indra |
| **6.48.22** | `פעם אחת נולדו השמים, …` | every *sakŕ̥t* `פעם אחת`; √*jan* `נולד`, never "made" or "created" (Griffith) |
| 6.49.1d = 6.51.10c | `טובי־השלטון – וַרוּנָה, מִיטְרָה, אַגְנִי.` | first copy |
| 6.49.2d *yájadhyai* | `לזבוח` | who worships whom is open (Geldner: I; Jamison: Agni) |
| 6.49.6cd, 8ab | `*העומד של הנע (?)*`; `*עשוי בחשק, הוא השיג את הזמר (?)*` | addressees change; who reaches whom is open |
| 6.49.7a *pā́vīravī* | `*בת־הברק (?)*` | Griffith; Geldner: "daughter of Pavīru" |
| 6.49.12cd | `הוא יַגִּיעַ (אותן) אל גופו … – את המלהיבות` | causative *pispr̥śati* (Jamison), as 6.15.18d |
| 6.49.15e *ā́devīḥ* | `*דבקי־הָאֵלִים (?)*` | Zurich's own lemma, as 7.92.4b (review); Griffith; Geldner, Renou: "godless" |
| 6.50.3cd | the objects of `תעשו` stand in 3ab | Jamison; Geldner, Renou supply a verb there |
| 6.50.5b *abhyardhayájvan* | `*שזובחים לו לחוד (?)*` | Renou; Jamison the opposite: with half the sacrifice |
| 6.50.5d *právikte* | `*הנסערת (?)*` | √*vij* (Grassmann, Jamison); "chosen" (Geldner, Renou) |
| 6.50.10c | `שחררתם` | past (Zurich); Oldenberg, Jamison: a request |
| 6.50.13b | `*הממלא נטף (?)*` | *dā́nu* as 5.31.6d, 5.68.5b (review), Griffith: "dew"; Geldner: gifts |
| 6.51.4c *divó nr̥̄́n* | `המולכים, גברי השמים` | the fixed phrase (review), Geldner; Jamison: "rule over heaven" |
| 6.52.17b *mahā́ námasā* | `במזמור, בקידה גדולה` | as 7.12.1a (review); Geldner: "great song" |
| 6.51.4b *suvasaná* | `*הלבוש הטוב (?)*` | Grassmann, Renou; "good dwelling" (Geldner, Jamison) |
| **6.51.7ab** | `אַל נשלם על עוון כלפיכם שעשה אחר,` | √*bhuj*, *énas* as 7.52.2; 7b = 7.52.2d |
| **6.51.8** | `הקידה` six times, twice the subject | *námas* itself, no "power of" added; 8d `לגבור` splits *ā́ vivāse* (8a `לזכות`) |
| 6.51.10d *vakmarā́jasatya* | `*מלכי־הנאום באמת (?)*` | Oldenberg, Renou, Jamison; Grassmann otherwise |
| 6.51.13c *asya* | `הַשְׁלֵךְ` | imperative (Zurich, Geldner); Renou, Jamison: "his" |
| 6.51.14b *vāvaśúḥ* | `חפצות` | Geldner, Renou; Jamison: "bellow" |
| 6.52.1ab | `(בשם)` | instrumentals of the oath (Geldner, Jamison) |
| 6.52.1d *atiyājá* | `*זבח־היתר (?)*` | Geldner, Renou; Griffith: a man's name |
| 6.52.5d *óhāna* | `*המוצהר בין הָאֵלִים (?)*` | √*uh* as in the older books; Geldner: "may boast" |
| 6.52.15ab | `במשכן השמים, (במשכן) המים` | both genitives with *sadhásthe* (Geldner) |
| 6.52.16c | `האחד מוליד …, האחר …` | which god does which is open (Renou and Sāyaṇa are opposite) |

### Open decisions for the user
- None new. (6.48.17 stays a crux; its note gives Geldner's reading.)

### Progress log
- What rank 3 changed after the own lines: 6.48.20ab; 6.49.12cd, 15cd; 6.50.3cd; 6.51.2b, 8a, 10d; 6.52.1ab, 5d, 15b, 16c. Further own corrections: 6.48.3a, 15ab; 6.49.2d; 6.51.4c, 16cd; 6.52.8a.
- The work was cut by the 5-hour limit after the lines of 6.51. For 6.49 Jamison was printed before `tr` (a word count in 15d stopped the script); the own lines were already on disk.
- **Copies:** 6.48.7de = 5.23.4de; 6.49.1c = 10.15.5c; 6.51.2c = 4.1.17d, 7.60.2d; 6.51.7b = 7.52.2d; 6.52.3d = 3.30.17d; 6.52.7 = 2.41.13; 6.52.17a = 4.6.4a; near: 6.49.4a (3.33.5c), 6.50.15c (6.50.4b), 6.51.5d (5.55.9b), 6.51.8b (3.59.1b), 6.52.16a (2.40.5c).
- `verify RV6.48-52 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### The text on its own terms
- Sky, earth and Pr̥śni's milk are each "one single time"; nothing is born after it (6.48.22). The verb is birth.
- The friendship of Pūṣan is praised by a skin of sour milk, whole and well filled (6.48.18).
- One daughter of the ruddy one is adorned with stars; the song is to touch the god as the stars touch the vault (6.49.3, 12).
- The waters are "human" and the most motherly healers (6.50.7). The sun is asked to go after the gods for the sake of blamelessness (6.50.2).
- The eye of Mitra and Varuṇa sees straight and crooked; the prayer is not to pay for what another did (6.51.1–2, 7).
- *námas* holds earth and heaven and is master of the gods (6.51.8).
- To see the sun rise is asked for as a good in itself (6.52.5).

### Key parallels
Shared motifs of cultures that never met: "what has been is what will be", Eccl 1:9 (6.48.22a, divergence); lightnings, rain and wind, Ps 135:7 (6.49.6a); the healer of the broken-hearted, Ps 147:3 (6.50.7c, divergence);
the fathers' sour grapes, Jer 31:28 in the numbering of our Bible text (6.51.7a); good for the eyes to see the sun, Eccl 11:7 (6.52.5b).

### Proposals for the shared renderings
- **New words, 6.48:** *hiná* `כי`; *túc* `צאצאים`; *áprayutvan* `שאינו מתרשל (?)`; *ánapasphura* `שאינה בועטת`; *viśvádohas* `חולבת־הכל`; *sr̥prábhojas* `שמזונו חלקלק (?)`; *apikarṇá* `באוזן`; *dadhanvánt* `מלא־החלב־החמוץ`; *súpūrṇa* `המלא היטב`; *vr̥trahá* `הורג־וְרִטְרָה`; *Kākambīra* `קָאקַמְבִּירָה` (by hand).
- **6.49:** *suvratá* `טוב־התקנות`; √*sumnay* `שוחר־חסד`; *ádr̥ptakratu* `שרצונו מפוכח`; *br̥hádrayi* `רם־העושר`; *rathaprā́* `ממלא־המרכבה`; *virúkmant* `מנצנץ`; *parjányāvā́ta* `פַּרְגַ'נְיָה ורוּחַ`; *pā́vīravī* `בת־הברק (?)`; *citrā́yus* `שחייה מבהיקים`; *vīrápatnī* `אשת הגיבור`; *durādhárṣa* `שקשה לתקוף`; *páripati* `האדון־מסביב`; *prathamabháj* `שחלקו ראשון`; *ŕ̥bhva* `מיומן`; *paśurákṣi* `שומר־הבהמות`; *ā́deva* `דבק־הָאֵלִים (?)`, as 7.92.4b.
- **6.50:** *abhikṣadā́* `הנותן בלי שיבקשו (?)`; *dvijánman* `כפול־לידה`; *árbha* `קטן`; *bādhá* `לחץ`; *abhyardhayájvan* `שזובחים לו לחוד (?)`; *dátravant* `רב־מתן`; *pápri* `ממלא`; *dā́nu* 2 `נטף (?)`.
- **6.51:** *gopá* `רועה`; *ádabdhadhīti* `שהגותו לא הונתה`; *suvasaná* `לבוש טוב (?)`; *vr̥kī́* `זאבה`; √*ci* 2 `העניש`; *pastyasád* `יושב־הבית`; *vakmarā́jasatya* `מלך־הנאום באמת (?)`; *sadmán* `מושב`; *bhā́radvāja* `בן בְּהַרַדְוָאגַ'ה`; *daviṣṭhá* `הרחוק ביותר`; *sakhitvaná* `רֵעוּת`; *svastigā́* `ההולך אל השלום`.
- **6.52:** *atiyājá* `זבח־היתר (?)`; *yaṣṭár* `זובח`; *abhiśastipā́* `שומר מן ההשמצה`; *tváṣṭr̥mant* `עם תְּוַשְׁטָר`; *vayunaśás* `לפי המנהגים`; *iṣí* `רענון`; *agnī-parjanya* `אַגְנִי ופַּרְגַ'נְיָה`.
- **Recorded split:** *ā́* √*van* desid. `מבקש לזכות` / `מבקש לגבור` (6.51.8a, 8d). **Collisions:** *túc* and *prajā́* `צאצאים`; *hiná* and *hí* `כי`; *sakhitvaná* `רֵעוּת` beside *mitrá* `רֵעַ`.

### Lessons for the guidelines
- None new.

### Review (reviewer 2)
**Order.** Reading 0 was kept for all five hymns: `blind-RV6.48-52.tsv` (336 lines) was written from the Zurich files, `gra` and `mw` alone, before the translator's points, our files, this section, `tr` or Jamison were opened.
**19 `>` lines changed:** 5 for fidelity, 6 for consistency, 8 for the Hebrew.

| Label | Before | After | Why |
|---|---|---|---|
| **1. Fidelity** | | | |
| 6.48.20a, 20b | `הטובה, של הטוב, / תהיה (לנו) ההנהגה, הנדיבה` | `טובה, של הטוב, / תהיה ההנהגה, נדיבה` | read as predicates the two feminines need no supplied "us"; Geldner's attributive reading in the note |
| 6.50.3c | `עֲשׂוּ` | `תעשו` | *karathaḥ* is a subjunctive (Zurich) |
| 6.51.12d | `מוקיר` | `הוקיר` | perfect *vavanda*, as 3.54.4d, 5.25.9b |
| 6.52.9b | `אשר (הם בני) האלמוות` | `אשר (הם) של האלמוות` | the genitive alone; "sons" is already in 9a |
| **2. Consistency** | | | |
| 6.49.14a, 14b | `את זה … ישים לעונג` | `בזה … ישים עונג` | *cánas* √*dhā* as 6.10.6a (also 2.35.1b, 6.4.2b, 7.38.3c) |
| 6.49.15e | `*המסורים לָאֵלִים (?)*` | `*דבקי־הָאֵלִים (?)*` | *ā́deva* as 7.92.4b; "godless" stays in the note |
| 6.50.13b | `*הממלא מתנות (?)*` | `*הממלא נטף (?)*` | *dā́nu* is `נטף` in 5.31.6d, 5.59.8b, 5.68.5b; "gifts" (Geldner) in the note |
| 6.51.4c | `המולכים על השמים, הגברים` | `המולכים, גברי השמים` | *divó nr̥̄́n* is one phrase (5.54.10b, 6.2.11c; Geldner); Jamison: "rule over heaven", in the note |
| 6.52.17b | `במזמור גדול, בקידה` | `במזמור, בקידה גדולה` | *mahā́ námasā* as 7.12.1a; Geldner's "great song" in the note |
| **3. Hebrew** | | | |
| 6.48.16b | `באוזנך, הלוהט:` | `הלוהט, אקלס נא עתה באוזנך:` | heard as "your glowing ear" |
| 6.49.12c, 12d | `הוא יַגִּיעַ אל גופו`; a comma | `הוא יַגִּיעַ (אותן) אל גופו`; a dash | heard as "he will arrive"; the verb is causative, as 6.15.18d |
| 6.50.11b | `הֱיוּ נותנים, רב־הגברים` | `הֱיוּ נותנים – את רב־הגברים` | the epithets of the wealth were cut from it |
| 6.52.8a, 8b | `(במנה) …, / בתקרובת, מתייצב –` | `(בזו) … – / בתקרובת – מתייצב,` | the noun is in 8b; no second one is needed |
| 6.52.9a | `ישמעו מקרוב הבנים את השירים שלנו, / אשר` | `ישמעו מקרוב את השירים שלנו – הבנים / אשר` | "who" was attached to the songs |
| 6.52.16a | `עזרו` | `עִזְרוּ` | heard as a past |

**Intros:** 6.50 no longer calls the words to the waters "the warmest"; 6.52 told as a fact that somebody sacrificed an over-sacrifice, and spoke of anger: now it quotes the three rivals of 1d–2b. Headings unchanged.
**First copies.** **6.48.16c is confirmed** as `האיבות הָרָעוֹת של הָאָרִי!`: 6.59.8b copies it word for word; the predicative reading ("evil are …", Geldner, Jamison) stays in the note. 6.49.1d = 6.51.10c confirmed. All twelve comparisons with older lines hold (by script).
**The points weighed.** 6.48.22: every *sakŕ̥t* is `פעם אחת`, the verb is birth, and nothing of a creation stands in line, note or intro. 6.51.7: `עוון כלפיכם שעשה אחר`, with none of the words of sin and pardon anywhere in the part. 6.51.8: *námas* itself is the subject; the split `לזכות` / `לגבור` of *ā́ vivāse* is accepted, since its note says it is an attempt.
Kept as marked: 6.48.2a, 5b, 14c, 17; 6.49.6cd, 7a, 8b; 6.50.5b, 5d; 6.51.4b, 10d, 14b; 6.52.1d, 5d, 15ab, 16c.

**The commonest slips:** a fixed phrase or lemma that `lexmap` has, rendered anew (*ā́deva*, *cánas* √*dhā*, *divó nr̥̄́n*, *mahā́ námasā*); an epithet or a relative clause that lands on the wrong noun when the Hebrew keeps the Sanskrit order (6.48.16b, 6.50.11b, 6.52.9ab); a supplied word where the text has its own (6.52.8a, 9b); an intro that tells a wish or an accusation as an event.
**Left to the coordinator:** the near copy 2.40.5c `עזרו להגות שלי` has no niqqud (6.52.16a now has it); 2.41.6b *dā́nunas pátī* `אדוני המתן` stands alone against `נטף` in Book 5 and here.
`build` done; `verify RV6.48-52 --strict`: no problems; `check_bible_quotes.py`: 0.

## RV6.53–6.61 (part 9: Pūṣan – the awl and the Paṇi's heart 6.53, "may none be lost" 6.54, his mother's suitor 6.55, the porridge-eater 6.56, one wants soma and one porridge 6.57, golden ships 6.58; Indra and Agni – the twins with mothers here and there 6.59, "both of you" 6.60; Sarasvatī, river and goddess 6.61; translator 3, Round 12 run 1)

### Scope
RV 6.53–6.61, 270 pādas (31 + 30 + 18 + 19 + 18 + 16 + 40 + 51 + 47), all drafted, built and verified.

### Sources consulted
Zurich text and morphology; Grassmann and MW for the new words; then `tr` (Griffith, Geldner, Grassmann, Renou; Elizarenkova filtered out unread) and Jamison VI.53–VI.61, one hymn at a time.
**Our lines of each hymn were on disk before `tr` or Jamison was opened for it.** Oldenberg, Hoffmann and Sāyaṇa are cited only through Jamison.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| **6.53.5–7c** (refrain) | `ואז הַכְנֵעַ אותו לנו!` | first copy, confirmed (review); *īm* "him" = the Paṇi (`הַפַּנִי` is a singular form in Hebrew); Griffith adds "our will" |
| 6.53.5a *paṇīnā́m* | `סביב פַּלַּח לַפַּנִי` | the genitive as a possessive dative, since the hearts come in 5b; `לַפַּנִי` always vocalized (bare: "before"); `מסביב ל־` would read "around the Paṇi" |
| **6.53.7a = 8d** *kikirā́ kr̥ṇu* | `שְׂרוֹט, עֲשֵׂה לקרעים` | MW, Grassmann ("Fetzen"); Jamison: a play of sounds, perhaps with no lexical meaning |
| 6.53.6b *priyám* | `את מה שאהוב` | a neuter (review) |
| 6.53.6a √*tud* | `נַקֵּר` | as 10.16.6a; `דקר` is √*śnath*'s, `נקב` √*vyadh*'s |
| 6.53.8ab | `במדרבן־הנוסח, … במרצע אשר אתה נושא` | the relative drawn into the case of 8c *táyā* `בו` |
| 6.53.9a *góopaśa* | `*שגדילו (עור) פרה (?)*` | Grassmann, MW; Geldner: a horn tip |
| 6.54.1c, 2c *evá* | `ממש` | emphatic, as in the Upaniṣads (beside `כך`) |
| 6.54.7 *mā́kis*, *mā́kīm* ×2 | `אַל … אף אחת` ×3 | one subject (Geldner, Jamison); Grassmann: "nimmer" |
| 6.54.10a *parástāt* | `מן העבר הרחוק` | horizontal here (beside `מלמעלה`) |
| 6.55.1a *vimúco napāt* | `נכד ההתרה מן הרתמה` | *vimúc* is the unharnessing (5.46.1c); "Deliverance" (Griffith) in the note |
| 6.55.2c *rāyáḥ* | `לעושר` | acc. (Zurich); Jamison hears "friend of wealth" too |
| 6.55.4c, 5a | `"מאהב אחותו"`, `אל המבקש את אמו (לאישה)` | plain words; one sentence in the note |
| 6.55.6b | both hapaxes in italics | Jamison would emend to *tejana-śríyam*: not followed |
| 6.56.1c *ná téna … ādíśe* | `אין האֵל (נתון) להצבעה בידי ההוא` | left as open as the line |
| 6.56.2b *sátpatiḥ* | `עם חבר, שותף־הרתימה – אדון־הקיימים` | a nominative, of Indra (review) |
| 6.56.2a, 3c *rathī́tama* | no name supplied | Geldner, Renou: Indra; Jamison: Pūṣan |
| 6.57.6a *úd* √*yu* | `*אנו מושכים מעלה (?)*` | read in opposite directions: "pull tight" (Grassmann), "slacken" (Geldner, Jamison) |
| **6.58.1ab** | `בוהק האחד שלך, ראוי לזבח האחר שלך – / שני הימים …` | the two are day and night (so Jamison); the others supply two "forms" of Pūṣan |
| 6.58.3d, 4d *kā́mena kr̥tá* | `העשוי בחשק` | as 6.49.8b |
| 6.59.1c | `הרוגים אבותיכם, שהָאֵלִים אויביהם` | bahuvrīhi by its accent; who they are stays open |
| 6.59.4cd | `*דשני־הנסך (?)* – את המדבר … אף לא תלעסו` | √*bhas* as a verb (Oldenberg, Renou, Jamison); Geldner: a noun |
| **6.59.6** | the riddle keeps `זאת`; 6cd masculine | the participles are masculine; no Dawn, Agni or Sun in the line |
| 6.60.6ab | `את מחסומי הָאָרְיָה … את (אלה) של הדָּאסָה` | as 7.83.1c, 6.22.10c |
| 6.60.2d *yuvase* | `אתה מְחַבֵּר לך` | as 6.47.14d (review) |
| 6.60.11c | `(יעשה לו)` | an accusative without a verb; as 7.97.8d (all) |
| **6.61.1a** *r̥ṇacyút* | `*מזיז־החובות (?)*` | the parts, literally (√*cyu* `הזיז`, 2.12.9d); both readings in the note |
| 6.61.1c *ācakhā́da* | `נגסה את מזונו של כל פַּנִי ופַּנִי` | double accusative (cf. 1.93.4, Jamison); Grassmann: ate him and his goods |
| 6.61.2c *pārāvataghnī́* | `*בהורגת־המרחק (?)*` | MW, Grassmann; Griffith, Renou: the people Pārāvata |
| 6.61.3b | `כל בְּרִסַיָה` | *víśvasya* with a name: kept |
| 6.61.9 | one verb for the stanza | `פרשה` (9c); Geldner, Renou supply a verb in 9a |
| 6.61.14d | `אַל נלך ממך אל שדות זרים!` | *kṣétra* `שדה` as everywhere |

### Open decisions for the user
- None new.

### Progress log
- Corrected after rank 3: 6.54.6b (`הזובח`, as the older books), 6.54.7ab, 6.55.1b, 6.57.3ab (*sámbhr̥tā* `מצוידים`, as 7.73.4b), 6.59.1a, 4cd, 10a, 6.60.11c, 6.61.1c. Changed in the reading aloud: 6.53.5a, 6.53.9a and 6.58.2c (`הַמַּלְמַד` vocalized: bare "the teacher"), 6.60.7ab, 6.61.2c, 8c.
- **Copies:** 6.53.8d = 7a; 6.57.1b = 4.31.11b; 6.59.8b = 6.48.16c; 6.59.10d = 4.49.5c; 6.60.5b = 5.86.4b; 6.60.8ab = 4.47.4ab; 6.60.14d = 5.86.2d; 6.60.15b = 6.54.6b; 6.60.15d = 7.74.2d. **6.61.9a = 5.25.9c with `היא` for `הוא`** (the goddess; `verify` lists it).
  Near: 6.59.8c (3.16.5d), 6.60.5c (4.57.1d), 6.61.3a (2.23.8c), 6.61.7a (7.95.4a).
- `verify RV6.53-61 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### The text on its own terms
- The Pūṣan hymns speak with tools and food: awl, goad, wheel, chariot box, porridge, reins (6.53–57).
- The poet asks the god to pierce the hearts of those who do not give (6.53.5–8); the same awl "impels the formulation" (8a).
- Finding: someone who knows and says "this is it!" (6.54.1–2); none lost, none hurt, none broken in a pit (7).
- The god's kin: mother, sister, brother, "my friend" (6.55.4–5). Two friends with two tastes (6.57.2).
- Day and night belong to Pūṣan; his golden ships go in the sea and the mid-air on the Sun's errand; the gods give *him* to Sūryā (6.58).
- Three riddles in a row (6.59.4–6), one asked aloud: "what mortal will perceive this?" (5ab).
- Fire "embraces all the forests" and blackens them with its tongue (6.60.10).
- One river finds channels for the settlements and poison for "them" (6.61.3); she is asked, like a cow, not to kick and not to withhold milk (14b).

### Key parallels
Shared motifs of cultures that never met: a god tears the heart, Hos 13:8 (6.53.7b); the lost and the broken of the flock, Ezek 34:16 (6.54.7a); he who knows where the lost asses are, 1 Sam 9:20 (6.54.1c); rivers cleave the land, Hab 3:9 (6.61.2b);
poisoned water from a god, Jer 8:14 (6.61.3d). Divergences: the awl and the ear, Exod 21:6 (6.53.5b); the sister, Lev 18:9 (6.55.4c); foreign ground, Ps 137:4 (6.61.14d).

### Proposals for the shared renderings
- **The refrain 6.53.5–7c:** `athem asmabhyam randhaya` → `ואז הכנע אותו לנו` (a formula row for §8).
- **New words, 6.53:** *práyatadakṣiṇa* `שהושיט את שכר־הכוהנים`; *áditsant* `שאינו רוצה לתת`; √*mrad* `ריכך`; *ā́rā* `מרצע` (as SVU 5.8); √*tud* `ניקר` (as 10.16.6a); √*rikh* `שרט`; *kikirā́* `קרעים`; *brahmacódana* `מדרבן־הנוסח`; *góopaśa* `שגדילו (עור) פרה (?)`; *paśusā́dhana* `מביא־הבהמות־להצלחה`; *goṣáṇi* `זוכה־פרות`; *aśvasā́* `זוכה־סוסים`; *vājasā́* `זוכה־פרסים`.
- **6.54–6.55:** *mā́kīm* `אַל … אף אחת`; *kévaṭa* `בור`; *ánaṣṭavedas* `שרכושו אינו אובד`; *kádā caná* `אף פעם`; *ajā́śva* `שסוסיו תישים`; *didhiṣú* `המבקש (לאישה)`; *niśr̥mbhá* `בטוח־הצעד (?)`; *janaśrī́* `תפארת־האנשים (?)`.
- **6.56–6.58:** *karambhā́d* `אוכל דייסת־השעורה`; *mantumant* `רב־העצה`; *úpāvasu* `שהטוב קרוב אליו`; *rít* `זורם`; *vā́japastya* `שהפרס בביתו`; *árpita* `קבוע`; *dūtī́* `שליחות`; *úd* √*vr̥j* int. `הניף מעלה שוב ושוב`; *Sūryā* `סוּרְיָא` (by hand).
- **6.59–6.60:** *deváśatru* `שהָאֵלִים אויביו`; *ihéhamātar* `שאימותיו כאן וכאן`; *okivás* `מורגל`; *ádana* `אכילה`; *joṣavāká* `דברי־עונג (?)`; *pajrahoṣín* `דשן־הנסך (?)`; *párā* √*vr̥j* `הרחיק הלאה`; *viśvā́yupoṣas* `ששגשוגו לכל אורך החיים`; *ukthávāhas* `נישא־האמירות`; *sáhastama* `בעל־העוז ביותר`; √*irajy* `משל`; *vighanín* `ההורג לכל עבר`; *vā́javant* `בעל־פרסים`; √*svaj* `חיבק`.
- **6.61:** *r̥ṇacyút* `מזיז־החובות (?)`; √*khād* `נגס`; *avasá* `מזון`; *bisakhā́* `חופר שורשי־לוטוס`; *pārāvataghnī́* `הורגת־המרחק (?)`; *áhruta* `בלתי־נעקם`; *saptásvasar* `ששבע אחיות לה`; *sújuṣṭa* `שהתענגו עליו היטב`; *stómya* `ראוי־לשבח`; *upastútya* `ראוי לשבח־הקריאה`; *apástama* `רב־העשייה ביותר`; *vibhván* `להקיף (?)`; *veśyà* `שכנות (?)` (4.26.3c `חווה`).
- **Recorded splits:** *evá* `ממש` (6.54.1c, 2c); *parástāt* (6.54.10a); *jātá* n. pl. `הילודים` (6.61.12b); √*yu* 1 `משך` (6.57.6a); *padá* `מדרך` (6.59.6d); √*brū* with *úpa* `פנה אל` (6.61.5b, as 2.30.11b). **Collisions:** *áṣṭrā* and *todá* `מלמד`; *avasá* and *ánna* `מזון`; *rít* and √*sr̥* `זורם`; *kévaṭa* and *vavrá* `בור`; *paśupā́* and *paśurákṣi* `שומר־הבהמות`.

### Lessons for the guidelines
- None new. (`מסביב ל־` + a possessive dative says "around": found only in the reading aloud.)

### Review (reviewer 2)
**Order.** Reading 0 was kept for all nine hymns: `blind-RV6.53-61.tsv` (270 lines) was written from the Zurich files, `gra` and `mw` alone, before the points, our files, this section, `tr` or Jamison were opened.
**13 `>` lines changed:** 2 for fidelity, 2 for consistency, 9 for the Hebrew.

| Label | Before | After | Why |
|---|---|---|---|
| **1. Fidelity** | | | |
| 6.53.6b | `את האהוב` | `את מה שאהוב` | *priyám* is a neuter: a thing, not "the beloved" |
| 6.56.2b | `שותף־הרתימה, אדון־הקיימים` | `שותף־הרתימה – אדון־הקיימים` | *sátpatiḥ* is a nominative, of Indra (2c), not of the friend |
| **2. Consistency** | | | |
| 6.54.4c | `טוֹב` | `טוּב` | the noun *vásu*; *vindate vásu* as 7.32.21a, 2.13.11b |
| 6.60.2d | `אתה מושך אליך` | `אתה מְחַבֵּר לך` | the near copy 6.47.14d (*apó gā́ … yuvase*) |
| **3. Hebrew** | | | |
| 6.54.1a | `הנהג` | `הַנְהֵג` | bare: "the driver" |
| 6.54.7a | `אַל תאבד` | `אַל תֹּאבַד` | after "Pūṣan, go" heard as "do not lose any" |
| 6.59.4b, 4c | `את המדבר *דברי־עונג (?)*, *דשני־הנסך (?)*` | `*דשני־הנסך (?)* – את המדבר *דברי־עונג (?)*` | the vocative was heard as an epithet of the speaker, and cut the object from its verb |
| 6.60.10a | `אליו התפלל, אשר` | `אליו הִתְפַּלֵּל! – אשר` | heard as "he prayed to him" (the niqqud alone cannot tell) |
| 6.60.13c | `נותני הרענונים, העושר` | `נותני הרענונים, (נותני) העושר` | the second genitive dangled |
| 6.59.9c, 6.60.7c, 15c | `הושיטו`, `שתו`, `רדפו` | `הוֹשִׁיטוּ`, `שְׁתוּ`, `רִדְפוּ` | imperatives that read as a past |

**The refrain 6.53.5c, 6c, 7c** `ואז הַכְנֵעַ אותו לנו!` **is confirmed as it stands**: √*randh* causative `הכניע` with the dative as in the older books (7.19.2d, 2.11.19d, 2.19.6a), *īm* `אותו` = the Paṇi, no "our will" added; the three copies are identical. *īm* does not show the number (Geldner: "them"); the collective `הַפַּנִי` covers both. 7a = 8d confirmed.
**Notes and intros:** 6.53.1a said of the Pūṣan hymns, without a source, that their language is simple: now Jamison's remark on their popular register. Dropped: "without softening" (6.53.5a), "the hymn is softer from here" (6.53.9b), "the hearer knows who is who" (6.57.2a). 6.56.1b guessed at mockery or affection: now Grassmann and Jamison by name. The intro of 6.60 said that the two gods are "always" called together: now "here".
No other background about Pūṣan stands without a source. Headings unchanged.
**The points weighed.** 6.53.5a `לַפַּנִי`, 6.53.9a, 6.55.6b, 6.56.1c, 6.57.6a: kept, with their marks. 6.56.3: no name in the line, right. 6.58.1ab: the line says only "the one … the other" and "the two days", and decides nothing more. 6.58.4: the gods give **him** to Sūryā, confirmed (*yám* acc., *sūryā́yai* dat.).
6.59.4d: a verb, confirmed. 6.59.6: no name in the line, and the masculine in 6cd is right. 6.60.11c: the supplied verb is the one all supply. 6.61.1a, 1c, 2c, 3cd, 13c: kept. 6.61.14b: `בלשד` stays with the second prohibition (Geldner, Renou); Jamison's argument (*mā́* opens its clause) is good, and the reading is in the note.
**All twelve comparisons of copies** hold (by script); 6.61.9a differs from 5.25.9c only by `היא`.

**The commonest slips:** imperatives without niqqud that are heard as a past or as a noun; a vocative or a nominative beside the wrong noun in a short pāda; background or a judgement of tone told in a note as a fact. For a first part, the consistency with 6.1–6.52 is very good.
**Left to the coordinator:** 6.53.9c `את חסדו … אנו מתחננים` follows 3.42.6c (*sumnám īmahe*), but `התחנן` with `את` is hard Hebrew; if it is changed, both together (`לחסד`). `תיזוק` / `ניזוק` stand beside `אינזק` (10.18.13b) and `ינזק` (7.20.6a).
`build` done; `verify RV6.53-61 --strict`: problems 0 (one repeated-line difference, 6.61.9a, justified); `check_bible_quotes.py`: 0.

## RV6.62–6.68 (part 10: the Aśvins – Bhujyu, Śayu's cow and the liar's word 6.62, the Sun's daughter on the chariot 6.63; Dawn – the breast unveiled 6.64, "now" four times 6.65; the Maruts – one name, "cow", for two udders 6.66; Mitra and Varuṇa – the holders of the people and their rivals 6.67; Indra and Varuṇa – one kills, the other accompanies 6.68; translator 3, Round 12 run 1)

### Scope
RV 6.62–6.68, 265 pādas (44 + 41 + 24 + 24 + 44 + 44 + 44), all drafted, built and verified.

### Sources consulted
Zurich text and morphology; Grassmann and MW for the new words; then `tr` (Griffith, Geldner, Grassmann, and Renou for 6.64–6.68; Elizarenkova filtered out unread) and Jamison VI.62–VI.68, one hymn at a time.
Our lines of each hymn were on disk before `tr` or Jamison was opened for it, **with one exception: Jamison's remarks on 6.67.1–2 were seen (printed along with 6.66) before the lines of 6.67 were written.** Oldenberg, von Bradke and Sāyaṇa are cited only through Jamison.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| 6.62.1c *usrā́ḥ* | `בהפצעת הוורודה` | genitive (Oldenberg, Jamison); Zurich: a dual |
| 6.62.3cd | `*כדי לשכב (?)*`, `*סביב (?)* תעייתו` | the infinitive and *pári* are open |
| 6.62.6c, 10d | `*מתעקלים (?)*`, `*כּוֹפְפוּ (?)*` | the roots are disputed |
| 6.62.8a *bhū́mā* | `*על האדמה (?)*` | *bhū́man* as in the older books (review), Jamison, Grassmann; Geldner: "abundantly" |
| 6.62.9ab | `מי אשר, (מבין) שני המלכים …` | Mitra or Varuṇa |
| 6.63.3c *vavanda* | `הוקרתי` | 1st person (the form allows both) |
| 6.63.7d *iṣídh* | `*הגשות (?)*` | unknown |
| 6.64.1d | `ונִהְיתה, טובה, שכר־הכוהנים, בעלת־השפע` | Dawn as Dakṣiṇā (Jamison); the epithet feminine, as 2.11.21b |
| 6.64.4b *avāté* | `בלי רוח` | locative (Geldner, Jamison); Griffith reads *ávātā*, the word of 5a |
| 6.65.2a *tád* | `אותו (את החושך)` | Geldner, Renou; "then" in the note |
| 6.65.4c *járate* | `ניעור` | √*jar* as 6.62.1b, 4a (review); Geldner joins "wake" and "sing" |
| 6.65.4d | `הובלתן … אף לפנים` | present with *purā́* |
| 6.65.6b | `כמו (אל) בְּהַרַדְוָאגַ'ה` | Renou; Geldner: he who worships like Bharadvāja |
| **6.66.1** | `מה שאדון הוא לשם המשותף, "פרה"; האחד … פעם אחת …` | the riddle stays: the second "one" is not supplied |
| 6.66.3c *maháḥ* | `(כ)אם של הגדול` | genitive, the flock (Jamison); Geldner, Zurich: acc. pl. |
| 6.66.3d *subhvè* | `*לטוב (?)*` | Pr̥śni plants the embryo (Jamison); Geldner, Renou supply Rudra |
| 6.66.4d *ukṣámāṇa* | `פורחים` | "growing" (Geldner, Renou, Jamison), as 2.2.4a (review); Zurich, Grassmann: "sprinkling" |
| 6.66.5c *stauná* | `*עצלים (?)*` | hapax; the contrast with `הבלתי־נלאים` |
| 6.66.7a *anená* | `בלי *צְבָיִים (?)*` | vocalized always: bare it reads "armies"; not "without guilt": the stem ends in *-a* (review) |
| **6.67.3c** *apnasthás* | `*כמו אנשי־מפעל את העומדים במעש (?)*` | Geldner, Renou; Jamison: of the people |
| 6.67.3d *śrudhīyát* | `*האומרים "שְׁמַע" (?)*` | Oldenberg, Renou, Jamison; Grassmann: obedient |
| 6.67.4d *ní dīdhaḥ* | `*החזיקה (אתכם) מטה (?)*` | as 4.2.12b |
| 6.67.6d *dhāsínāyóḥ* | `של אָיוּ` | Padapāṭha, Zurich; Geldner, Renou, Jamison: *ayóḥ* "of these two" |
| **6.67.10d** *nákis* | `*לעולם אינכם מתיישרים עם הָאֵלִים בגודלכם (?)*` | Geldner, Renou; Jamison: a broken sentence, "No one …" |
| **6.67.11cd** | `*כאשר הפרות יקפצו אחרי ישר־המעוף (?)*` | literal; bowstring and arrow (Geldner, Renou) or milk and soma (Jamison) in the note |
| 6.68.3cd | `האחד … הורג את וְרִטְרָה, / האחר, נלהב, מתלווה בחבורות` | no names in the line |
| 6.68.7a *sutrātrá* | `שמחלציו טובים` | the wealth is protected (Geldner, Renou, Grassmann; review); of gods `מחלץ טוב` (5.70.3b, 6.51.11d) |
| 6.68.4d | `(וכך גם) הייתם (אתם), השמים והארץ, הרחבים` | vocatives: Heaven and Earth are addressed |

### Open decisions for the user
- None new.

### Progress log
- Corrected after rank 3: 6.64.1d, 6.65.2a, 4d, 6.66.5d, 7a, 7c, 6.67.3cd, 7b, 6.68.1b, 6c, 7d. In the reading aloud: 6.66.2c, 3c, 8b (a relative beside the wrong noun), 6.67.2d, 6.68.3b.
- **Copies:** 6.64.6 = 1.124.12 (Book 1 not yet translated); 6.68.8d = 7.65.3d. Near: 6.66.1d (4.3.10d), 6.66.8c (6.25.4c), 6.68.6b (4.34.10b, 7.84.4b), 6.68.8c (6.33.5c), 6.68.11d (6.52.13d).
- `verify RV6.62-68 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### The text on its own terms
- Dawn is seen: mountains made easy to tread, a bared breast, oxen that draw her (6.64.1–4); at her light the birds fly up and the men eat (6).
- "Now" is the hour of reward (6.65.4–5a), and in the same "now" the Aṅgirases praise the cow-pens.
- The Maruts are "milked out" of a mother who does not suckle them (6.66.4–5); their journey needs no horse, no reins and no charioteer (7).
- Mitra and Varuṇa hold people like a rein (6.67.1), have spies who are not deceived (5d), and rivals who break their domains (9).
- Indra and Varuṇa are told apart only once (6.68.3cd), and by "the one … the other".

### Key parallels
Shared motifs of cultures that never met: drawn out of many waters, Ps 18:17 (6.62.6a); a god hears the barren, Gen 30:22 (6.62.7b); the earth quakes before the god, Ps 68:9 (6.66.9d). Divergence: at dawn the beasts gather home, Ps 104:22 (6.64.6a).

### Proposals for the shared renderings
- **New words, 6.62:** *váras* `רוחב`; *áradhra* `שאינו עלוב`; *mánojava* `מהיר־כמחשבה`; *vyáthis* `תעייה`; *citrárāti* `שמתנותיו מבהיקות`; *puruśā́katama* `רב־היכולת ביותר`; *yójana* `יוּגַ'נָה`; *jayúṣ* `מנצח(ת)`; *bhuraṇyú* `נחפז`; *rakṣoyúj* `רתום־לָרַקְשָׁס`; *drógha* `שקרי`; *ā́nava* `של בן־אַנוּ`; *sánutya* `מרוחק`; *tyájas* `עזיבה`. Names by hand: `בְּהוּגְ'יוּ`, `טוּגְרָה`, `וַדְהְרִימַטִי`, `שַׁיְיוּ`.
- **6.63:** *várīman* / *váriman* `מרחב` / `רוחב`; *suprāyaṇátama* `הנוח ביותר לדריכה`; *jūrṇín* `לוהט`; *gūrtámanas* `שמחשבתו מהללת`; *nr̥tú* `רקדן`; *ásakra* `שאינו חדל`; *stút* `שבח`. Names: `פּוּרַיָה`, `סוּמִילְהָה`, `פֵּרוּקָה`, `שָׁאנְדָה`, `פּוּרוּפַּנְתְהָא`.
- **6.64–6.65:** *avātá* 1 `בלי רוח`; *pr̥thuyāman* `רחב־המסע`; *pitubháj* `נוטל־המזון`; *divojā́* `יליד־השמים`; *aruṇayúj* `רתום, אדמדם`; *adrisānu* `(השוכן) ברכס הסלע`; *bharadvājavát* `כמו (אל) בְּהַרַדְוָאגַ'ה`.
- **6.66:** *areṇú* `בלי אבק` (6.62.6b `שאין בו אבק`); *dā́dhr̥vi* `מחזיק איתן`; *stauná* `עצל (?)`; *sváśocis* `שבערתו משלו`; *róka* `נצנוץ`; *anená* `בלי צְבָיִים (?)`; *árathī* `מי שאינו רוכב־מרכבה`; *anavasá* `בלי עצירה`; *tarutár* `מכריע`; *dártar* `בוקע`; *tr̥ṣucyávas* `נע בצמא`; *arcátri* `מזמר`; *bhrā́jajjanman* `שלידתו מבזיקה`; *havás* `קריאה`.
- **6.67:** *raśmán* `מושכה`; *yámiṣṭha* `המרסן ביותר`; *apnasthá* `עומד במעש (?)`; √*śrudhīy* `אמר "שְׁמַע" (?)`; *pūtábandhu* `טהור־הקרבה`; *vigrá* `רב־המרץ (?)`; *sábhr̥ti* `בן אותו הגידול (?)`; *viśvajinva* `מקדם־הכל`; *yuvádhita* `שקבעתם`; *óhas* `ערך (?)`; *áyajñasac* `שאינו נלווה לזבח`; *kīstá* `מרנן (?)`.
- **6.68:** *dāśvàdhvara* `מגיש־הטקס`; √*bhañj* `שבר`; *sutrātrá* of wealth `שמחלציו טובים`; *máhivrata* `גדול־התקנה`.
- **Recorded splits:** √*yam* `ריסן` with *sám* (6.67.1c; as *yatáraśmi*), `הורם` with *úd* (6.68.1a); *juhū́* of Agni `לשון` (6.66.10b, as 7.3.4d); √*sphr̥̄* `קפץ` (6.67.11c); *nákis* with a 2nd person `לעולם אינכם` (6.67.10d); *gó* m. of Dawn's team `השוורים` (6.64.3b). **Collisions:** *juhū́* and *jihvā́* `לשון`; *tarutár* and *tárutra* `מכריע`; *havás* and *háva* `קריאה`; *dártar* and √*bhid* `בקע`; *arcátri* and √*r̥c* `זימר`.

### Lessons for the guidelines
- None new. (A vocative before a relative takes it over: `מַרוּטִים, אשר לו …` → `אשר לו תעזרו, מַרוּטִים, …`.)

### Review (reviewer 2)
**Order.** Reading 0 was kept for all seven hymns: `blind-RV6.62-68.tsv` (265 lines) was written from the Zurich files, `gra` and `mw` alone, before the points, our files, this section, `tr` or Jamison were opened.
**14 `>` lines changed:** 3 for fidelity, 5 for consistency, 6 for the Hebrew.

| Label | Before | After | Why |
|---|---|---|---|
| **1. Fidelity** | | | |
| 6.62.10d | `אף את ראשי החומסים` | `את ראשי החומסים` | *ápi* is the preverb of the verb, not "even" |
| 6.66.4d | `מזים בתפארת` | `פורחים בתפארת` | see the ruling below |
| 6.68.7a | `מחלץ טוב` | `שמחלציו טובים` | the wealth is the one protected (Geldner, Renou, Grassmann), parallel to `שהָאֵלִים שומריו` |
| **2. Consistency** | | | |
| 6.62.8a | `אשר ישנו, שתי המחצות, מימי קדם, *לרוב (?)*` | `שתי המחצות! אשר ישנו מימי קדם, *על האדמה (?)*` | Zurich's lemma is *bhū́man*, `אדמה` / `אזור` in all 17 older lines; and the vocative was heard as the subject |
| 6.64.1a | `השחרים הנוצצים` | `השחרים הנוצצות` | the Dawns are feminine in 6.65 and in most older lines, and 1c goes on with `היא` |
| 6.65.4c | `הוא מהלל` | `הוא ניעור` | √*jar* as 6.62.1b, 4a and all ten older lines; `הלל` is √*gr̥̄* |
| 6.66.5b, 6.67.7a | `השמים עליהם את השם`; `תשימו לכם את` | `המקבלים עליהם את השם`; `תקבלו את` | √*dhā* middle "receive"; the first was also heard as "the sky" |
| **3. Hebrew** | | | |
| 6.64.3c | `כמו גיבור, יורה, את האויבים` | `כמו הגיבור היורה, את האויבים` | heard as "she shoots the enemies" |
| 6.65.1a | `הבת ילידת־השמים; לנו,` | `לנו, הבת ילידת־השמים;` | a dangling word; the order of the text |
| 6.65.3d | `למכבד היום` | `שִׂימוּ היום … למכבד` | "today" went to the worshipper |
| 6.66.1b | `האדון לשם המשותף` | `מה שאדון הוא לשם המשותף` | a neuter: the riddle spoke of "the lord", a person |
| 6.66.9d | `הקרביים` | `הַקְּרָבִיִּים` | bare: "the entrails" |
| 6.68.6b | `עושר שמים` | `עושר שָׂמִים` | bare: "the wealth of heaven" |

**Two rulings.**
- **6.66.4d *ukṣámāṇāḥ* is "growing"** (`פורחים`), against Zurich's lemma: the same participle is `הפורח` in 2.2.4a, *ukṣitā́ḥ* of the Maruts' birth is `פרחו` in 5.55.3a, nothing is named that they would sprinkle, and Geldner, Renou and Jamison agree. "Sprinkling" (Grassmann) stays in the note.
- **6.66.7a *anená* is "without deer", not "without guilt"**: from *an-énas* the nominative would be *anenā́ḥ* (it stands in 7.28.4c, 7.86.4d), and the text has *anenó vaḥ* (stem in *-a*); three more words of the stanza say what the drive does without (horse, rest, reins). `צְבָיִים (?)` stays, with its niqqud; the reason is now in the note.

**The points weighed.** 6.62.3cd, 6c: kept, marked. 6.63.7d: kept, marked. **The gift list 6.63.9–10:** all numbers and things confirmed (two mares of Puraya; a hundred at Sumīḷha; cooked or ripe things at Peruka; Śāṇḍa's gold-decked ones, no number; ten cows; hundreds and thousands of horses of Purupanthan). 6.64.5–6 and 6.65.2a: kept.
6.66.1: the riddle is kept, and the second "one" is not supplied. 6.66.3 (*maháḥ* the flock, *subhvè*), 4a, 5c: kept with their marks; in 2c the supplied `(המרכבות)` follows Geldner, and the note gives Jamison's reading.
**6.67, read with extra care:** in stanzas 1–2, where the translator had seen Jamison's remarks first, the lines agree with my blind reading except that 2b supplies `(קוראת)`, which the note says and 3b supports. 3cd, 4d, 7b, 9cd, 10a, 10d, 11cd: the marks are right, and no line decides more than the Sanskrit. 6.68.4d: heaven and earth are vocatives, confirmed.
**The duals:** the pair addressed is clear in every line; "they" and "you" alternate only where the Sanskrit does (6.62.2–4).
**The copy** 6.68.8d = 7.65.3d holds. No other repeated line differs.
**Intros:** 6.63 said "the stones are ready", which is not in the hymn; 6.64 had "a simple morning" and "the men eat": now the words of the lines.

**The commonest slips:** a bare spelling that is another word (`שמים`, `השמים`, `הקרביים`); a vocative, an adverb or an adjective that lands on the wrong noun in the Sanskrit order; the middle of √*dhā* as "put"; a preverb taken for a particle (*ápi*).
**Left to the coordinator:** 4.34.10b has the same bare `עושר אתם שמים` (its pronoun helps, 6.68.6b had none); 6.52.4a `השחרים, בהיוולדם` is masculine beside the feminine Dawns of 6.64–65 (older lines have both).
`build` done; `verify RV6.62-68 --strict`: no problems; `check_bible_quotes.py`: 0.

## RV6.69–6.75 (part 11: Indra and Viṣṇu – two jars of soma, and the thousand in three 6.69; Heaven and Earth – clarified butter and honey 6.70; Savitṛ – the golden arms, today and tomorrow 6.71; Indra and Soma – "you found the sun" 6.72; Br̥haspati, breaker of the rock 6.73; Soma and Rudra – the guilt bound in our bodies 6.74; the weapons – "the formulation is my inner armour" 6.75; translator 3, Round 12 run 1)

### Scope
RV 6.69–6.75, 205 pādas (32 + 24 + 24 + 20 + 12 + 16 + 77), all drafted, built and verified. The book's last part.

### Sources consulted
Zurich text and morphology; Grassmann and MW for the new words; then `tr` (Griffith, Geldner, Grassmann; Renou for 6.69–6.71, 6.73–6.74; Macdonell for parts of 6.71, read and not quoted; Elizarenkova filtered out unread) and Jamison VI.69–VI.75.
**Our lines of each hymn were on disk before `tr` or Jamison was opened for it.** Renou on 6.75, Oldenberg and the VS commentary are cited only through Jamison.

### Decisions
| Where | Hebrew | Why / rejected |
|---|---|---|
| 6.69.1b *pāré* | `בחוף הרחוק` | a locative (review), as 2.11.8c |
| 6.69.2b, 6d *kaláśa somadhā́na* | `כדים מכילי־סוֹמָה`, `הכד מכיל־הסוֹמָה` | the gods themselves are the jars; no "like" supplied |
| 6.69.3c *aktúbhiḥ* | `במשחות` | the figure with √*añj* (all); "through the nights" in the note |
| **6.69.8** | `לא נוצח אף אחד מן השניים שבהם … אלף – בשלושה (חלקים)` | the line only; the later shares (2/3, 1/3) in one sentence of the note, from Jamison |
| 6.70.1a *abhiśrī́* | `ראשי ההוויות` | as 7.91.3b |
| 6.70.2c–3d | `שתי המחצות` feminine beside masculine `השמים והארץ` | the Hebrew nouns decide; the address is the text's |
| 6.70.4b, 5b | three compounds of *ghr̥tá*, three of *mádhu* | every one visible |
| 6.71.1b *sávanāya* | `להאצה` | √*sū* 1 (Zurich, Jamison); Grassmann: the gift |
| **6.71.3d** = 6.75.10d | `גוֹנֵן; אַל ישלוט בנו אף מקלס־רע!` | first copy; √*īś* as 6.28.7c |
| 6.71.6c *kṣáyasya* | `כי בטוב, בדירה רבה` | the text as handed down; the emendation *kṣáyasi* (Geldner, Renou, Jamison) in the note |
| 6.72.4d *jágatīṣu* | `הנעות` | "moving" (Jamison); "cow", "female" in the note |
| 6.72.5ab | `(העושר)` | as 2.30.11 (Geldner, Jamison) |
| **6.73.1c** | `*שמסלולו כפול (?)*, *היושב־קדימה אצל החלב החם (?)*` | the transmitted words; Jamison's emendation in the note |
| 6.74.3cd | `הַתִּירוּ, שַׁחְרְרוּ, את אשר יש לנו / כפות בגופינו, את העוון העשוי, מאיתנו!` | no confession and no forgiveness: a thing tied on is untied |
| 6.75.3–5, 11 | the riddles stand; `זאת הַיֶּתֶר` (3d), `שתי קְצוֹת־הקשת` (4d), `הָאַשְׁפָּה` (5c), `החיצים` (11d) | named only where the Sanskrit names them; gender kept until the name |
| 6.75.3c *śiṅkte* | `*מְזַמְזֶמֶת (?)*` | Grassmann, MW: whirr, hum; "whispers" is Griffith's |
| 6.75.5a *bahúr asya putráḥ* | `רבים בניו` | a singular in Sanskrit (note) |
| 6.75.6d *raśmí* | `המיתרים` | the lemma's Hebrew; the note says that they are the reins |
| 6.75.7d *ánapavyayant* | `בלי לחדול` | Grassmann, MW; Jamison: "without divesting" |
| 6.75.8a | `"מנחה" הוא שמו` | the word as it stands; Geldner: the oblation cart |
| 6.75.9b *kr̥chreśrít* | `*הניצבים בסכנה (?)*` | MW, Grassmann; Geldner: a refuge in need |
| 6.75.16b *śaravyā̀* | `יְרִיָּה` | a feminine is needed for the address; `שֶׁלַח` is *śáru*'s |
| 6.75.15c *parjányaretas* | `לזו שֶׁזַּרְעָהּ פַּרְגַ'נְיָה – זאת` | bahuvrīhi: "whose seed is Parjanya's"; vocalized always (review) |
| **6.75.17b** *viśikhá* | `*פרועי־שיער (?)*` | Geldner, Jamison; "without hair" (Grassmann, MW) and "unshorn" (Griffith) in the note |
| 6.75.19d | `הנוסח הוא שריוני הפנימי` | *ántara* "inner" (Geldner) |

### Open decisions for the user
- None new.

### Progress log
- Corrected after rank 3: 6.69.3b, 6.70.3ab, 4a, 4d, 6.71.2ab, 2d, 3ab, 6.72.4bcd, 5, 6.73.1a, 6.74.3d, 6.75.3d, 4d, 5c, 6d, 15c, 17b, 19ab.
- **Copies:** 6.71.3d = 6.75.10d; 6.74.2d = 6.1.12d; 6.75.12d = 17d; 6.74.1c = 5.1.5c (dual participle). Near: 6.69.4d and 7d; 6.71.1a and 4a (7.38.1a, 2.38.1a); 6.74.1d (7.54.1d).
- `verify RV6.69-75 --strict`: no problems; `build` done; `check_bible_quotes.py`: 0.

### The text on its own terms
- Two gods who are always named together part company in the last stanza: they contended, and neither lost (6.69.8).
- Heaven and Earth are wet: butter, honey, milk and seed (6.70.1–5), and only at the end "father and mother" (6b).
- One gesture, two arms raised, sets the world going and lays it to rest (6.71.1–2).
- Guilt, like illness, is something that has entered or been tied on; remedies and untying are asked for in one breath (6.74.2–3).
- The weapons have kin and bodies: a woman at the ear, a mother's lap, a father of many, a tooth, a mouth of metal (6.75.3–5, 11, 15). The last armour is speech (19d).

### Key parallels
Shared motifs of cultures that never met: the hills drip sweet wine, Joel 4:18 (6.70.5b); the pillars of heaven, Job 26:11 (6.72.2c); a wrong as a rope, Prov 5:22 (6.74.3d); sons as arrows and the quiver, Ps 127:5 (6.75.5a); poisoned arrows of a god, Job 6:4 (6.75.15b); armour that is no metal, Isa 59:17 (6.75.19d).

### Proposals for the shared renderings
- **A formula row for §8:** `raksa makir no aghasamsa isata` → `גונן; אל ישלוט בנו אף מקלס־רע` (6.71.3d, 6.75.10d); `aditih sarma yachatu` → `אדיטי תושיט מחסה` (6.75.12d, 17d).
- **6.69–6.70:** *madapati* `אדון־ההתבסמות`; *panayā́yya* `ראוי להתפעלות`; *agrādvan* `האוכל־ראשון`; *katará* `אחד מן השניים`; *aktú* "ointment" `משחה`; *madhudúgha* `חולב־דבש`; *bhū́ridhāra* `רב־זרמים`; *krámaṇa* `פסיעה`; *sávrata* `שתקנתו אחת`; *ghr̥tapŕ̥c* `ממוזג בחמאה מזוקקת`; *ghr̥tāvŕ̥dh* `הגדל בחמאה מזוקקת`; *hotr̥vū́rya* `בחירת כוהן־הקריאה`; √*mikṣ* `ערבב`; *mádhuvrata* `שתקנתו דבש`; *viśváśambhū* `מביא־האושר לכול`.
- **6.71–6.72:** *sávana* 2 `האצה`; √*pruṣ* `התיז`; *híraṇyajihva* `בעל לשון־הזהב`; *pratidoṣám* `לעת ערב`; *áyohanu* `שלסתו מתכת`; *róhas* `מרום`; *pariṣṭhā́* `המקיף`; *ánapinaddha* `שאינו קשור`; *jágatī* `נעה`.
- **6.73–6.74:** *adribhíd* `מבקיע־הסלע`; *dvibárhajman* `שמסלולו כפול (?)`; *prāgharmasád* `היושב־קדימה אצל החלב החם (?)`; *parācaís* `הלאה`; √*gopāy* `היה רועה`; √*sumanasy* `בהיותו טוב־לב`.
- **6.75, the weapons:** *várman* `שריון`; *dhánus* / *dhánvan* `קשת`; *jyā́* `יֶתֶר`; *ā́rtnī* `קצה־הקשת`; *iṣudhí* `אַשְׁפָּה`; *íṣu* `חץ`; *bāṇá* `חץ־קנה`; *śaravyā̀* `יְרִיָּה`; *aśvā́janī* `שוט־סוסים`; *hastaghná* `מגן־היד`; *rathavā́hana* `נושא־המרכבה`.
- **6.75, the rest:** *jīmū́ta* `ענן־סערה`; *ánāviddha* `שלא ננקב`; *apakāmá* `היפך־חשק`; √*śiñj* `זמזם (?)`; *ciścā́* `צִ'ישְׁצָ'א`; *sáṅkā* `תגרה`; √*kam* `חשק`; *suṣārathí* `עגלון טוב`; √*panāy* `התפעל`; *vŕ̥ṣapāṇi* `שפרסותיו פרים`; *prápada* `קצה הרגל`; *svāduṣaṃsád* `היושב־יחד־אצל־המתוק`; *citrásena* `שצבאו מבהיק`; *íṣubala* `שכוחו חיצים`; *satóvīra* `גיבור כאחד`; *vrātasāhá* `גובר־על־חבורות`; *ŕ̥jīti* `הולך־הישר`; *ā́lākta* `משוח ברעל`; *rúruśīrṣan* `שראשו ראש־צְבִי`; *parjányaretas* `שֶׁזַּרְעוֹ פַּרְגַ'נְיָה`; *bráhmasaṃśita* `מחודד־בנוסח`; √*śiṣ* `השאיר`; √*chad* `כיסה`; *níṣṭya* `נוכרי`.
- **Recorded splits:** √*ji* `זכה ב־` with cows, race and regions (6.75.2, 6.73.3a) / `ניצח` (6.69.8, 6.75.1c, 5d, 18d); *pāṇí* `כף` / `פרסה` of a horse (6.75.7a); √*vr̥* 1 with *abhí* `כיסה` (6.70.4a); *sā́nu* `גב` of a horse (6.75.13a, as 1.32.7b). **Collisions:** *sávana* 2, *sávīman* and *prasavá* `האצה`; *raśmí* `מיתר` beside *jyā́* `יֶתֶר` in one hymn; *áhi* in 6.75.14a is a plain snake, in a simile.

### Lessons for the guidelines
- None new.

### Review (reviewer 2)
**Order.** Reading 0 was kept for all seven hymns: `blind-RV6.69-75.tsv` (205 lines) was written from the Zurich files and `gra` alone, before the points, our files, this section, `tr` or Jamison were opened; it was saved in three steps (6.69–70, 71–74, 75).
**5 `>` lines changed:** 1 for fidelity, 4 for the Hebrew, none for consistency.

| Label | Before | After | Why |
|---|---|---|---|
| **1. Fidelity** | | | |
| 6.69.1b | `אל החוף הרחוק` | `בחוף הרחוק` | *pāré* is a locative (Geldner: "am Schluß"), as 2.11.8c; "to the far shore" is the accusative *pārám* (7.73.1a, 2.33.3c) |
| **3. Hebrew** | | | |
| 6.69.5d | `לחיות` | `לִחְיוֹת` | bare: "to the beasts" |
| 6.70.3a | `אשר לכם` | `מי אשר לכם` | "which is yours"; the man comes only in 3b |
| 6.75.7a | `פרסותיהם פרים` | `שפרסותיהם פרים` | a clause of its own: "their hooves are bulls" |
| 6.75.15c | `זאת לזו שזרעה פַּרְגַ'נְיָה,` | `לזו שֶׁזַּרְעָהּ פַּרְגַ'נְיָה – זאת,` | bare: "who sowed Parjanya"; and `זאת` belongs to `קידה` (15d) |

**Headings, intros, notes:** the heading of 6.75.13–14 named the whip and the hand-guard before the lines do, and so did the intro for the hand-guard: now `על הגב, סביב הזרוע` and `מי שסובב את הזרוע`. The intro of 6.69 said that the double name "opens" almost every stanza: it stands in every stanza but the last. 6.71.2d (note): "night and morning" is now `כנראה`.
**The points weighed.**
- √*prath* `הפיץ` (6.69.5d, 6.72.2d): **stays**. It is the word for the transitive verb in the older books, with the earth itself as object (2.15.2c, 4.42.4d, 7.86.1d); `פרש` is √*tan*'s.
- 6.69.8: the lines say no more than the Sanskrit; the shares of the later texts are in the note only.
- 6.70.2c–3d: clear who is addressed; `שתי המחצות` opens the address in 2c and stands again in 3a. The three compounds of *ghr̥tá* and the three of *mádhu* are all visible.
- 6.71.6c, 6.73.1c: the text as handed down, the emendations in the notes: right. 6.74.3cd: an untying, with no word of confession or pardon.
- **6.75, the riddles 3–5 and 11:** nothing is solved before the Sanskrit solves it (3d, 4d, 5c, 11d); what the lines leave open (the arrow in 3d and 4b, the arrows as sons and daughters in 5a) is only in the notes.
- **6.75.6d `המיתרים`: stays.** *raśmí* has this word in all 21 older lines, among them the reins of a chariot (5.33.3d, 6.29.2c), and 6c names the reins (*abhī́śu* `המושכות`) just before, with a colon; `המושכות` twice would hide the second word. The note tells the reader.
- 6.75.7d, 8a, 9b, 16b, 17b, 19: kept with their marks and notes. 19d `הפנימי`: *ántara* is elsewhere "near"; "inner" is Geldner's and fits an armour.

**Formulas for §8, confirmed letter for letter:** 6.71.3d = 6.75.10d `גוֹנֵן; אַל ישלוט בנו אף מקלס־רע!`; 6.75.12d = 17d `אַדִיטִי תושיט מחסה`. 6.74.2d = 6.1.12d holds.
**The book's head** (`translation--head.rtl.md`): read against the book. The 75 hymns and 765 stanzas (counted by script), the grouping by gods with 28 and 47–48 set apart, and the closing hymn are right; **nothing changed**. One inexact word is common to the heads of all our books (2–7): *pāda* as `רבע־בית`, though many stanzas have three pādas, and some five.

**The commonest slips:** a bare word that is heard as another (`לחיות`, `שזרעה`); a relative without its person; a heading that gives a thing its name before the line does. The translator's third part is the cleanest of the three.
**Left to the coordinator:** `רבע־בית` in the heads of Books 2–7 (perhaps `שורת־שיר, לרוב רבע בית`).
`build` done; `verify RV6.69-75 --strict`: no problems; `check_bible_quotes.py`: 0.

## Second reading, RV6.1–6.34 (reviewer 3, Round 12 run 1)
**52 of 1,302 `>` lines changed:** 3 for fidelity, 2 for consistency, 47 for the Hebrew (19 of them niqqud only). **Order:** reading 1 (the `>` lines alone; `ear-RV6.1-34.tsv`, 23 lines noted before the Sanskrit was opened) → reading 2 → reading 3; reviewer 1's tables of parts 1–5 were opened only after the edits.
The first list was too short: 22 of the 52 lines below come from it; the other 30 were found only when the vocatives and the imperatives of the Zurich files were printed beside the Hebrew, or bare words were searched for.

| Label | Before | After | Why |
|---|---|---|---|
| **Fidelity (3)** | | | |
| 6.4.8a, 6.4.8b | `עתה לנו, אַגְנִי, ב(דרכים) שאין בהן זאב, לשלום, / רדוף אחר העושר בדרכים; הַעֲבֵר (אותנו) מעבר למצוקה!` | `עתה לנו, אַגְנִי, לשלום, באלה שאין בהן זאב – / בדרכים – רְדוֹף אחר העושר; הַעֲבֵר (אותנו) מעבר למצוקה!` | *avr̥kébhiḥ … pathíbhiḥ* is one phrase; a second "ways" had been supplied in `( )` |
| 6.17.12c | `לאורך המורדות שלהם, אִינְדְּרָה, את הדרך,` | `לאורך המורדות שלהם, אִינְדְּרָה, (לאורך) הדרך,` | *ánu* governs both accusatives (Geldner "ihrem Weg entlang"); `את הדרך` hung on nothing |
| **Consistency (2)** | | | |
| 6.23.10c | `כדי שיהיה למהלל אף נדבן,` | `כדי שיהיה למהלל גם נדבן,` | *utá* is `וגם` / `גם` in 6.35–6.75 and the older books |
| 6.17.4b | `האלה, השתויות, רם יפריחו, את רב־ההדר,` | `האלה, שנשתו, רם יפריחו, את רב־ההדר,` | √*pā* "drink", as 4.37.2d `משנשתו`; heard as "the drunken women" |
| **Hebrew (47): a vocative or a nominative on the wrong noun** | | | |
| 6.1.1b | `על ההגות הזאת היית, מופלא, – כוהן־הקריאה;` | `על ההגות הזאת, מופלא, היית כוהן־הקריאה;` | "you were wonderful" |
| 6.1.7d | `באזור־האור הרם, אַגְנִי, של השמים –` | `באזור־האור הרם של השמים, אַגְנִי –` | "Agni of heaven", and the genitive cut off |
| 6.1.11c | `בפרסים רמים, איתנים, לנו,` | `לנו, בפרסים רמים, איתנים,` | 11d `עשירים` was heard of "us", not of the prizes |
| 6.1.12a | `(עושר) רב־גברים, טוֹב, בכל עת שים בנו,` | `(עושר) רב־גברים בכל עת שים בנו, (אתה) הטוב,` | heard as the epithet of the wealth |
| 6.2.1d | `טוֹב, כמו את השגשוג, משגשג.` | `(אתה) הטוב, כמו את השגשוג, משגשג.` | heard as an adverb |
| 6.2.6a | `הסוער, העשן שלך, קם,` | `העשן הסוער שלך קם,` | heard as an address |
| 6.5.5c | `הוא, בין בני התמותה, בן־האלמוות, רב־קשב,` | `הוא, רב־קשב בין בני התמותה, (אתה) בן־האלמוות,` | heard as the epithet of the mortal |
| 6.5.7b | `נשיג נא עושר, בעל־העושר, רב־גיבורים,` | `נשיג נא, בעל־העושר, עושר רב־גיבורים,` | the vocative stood between "wealth" and its adjective |
| 6.16.8b | `וגם על הרצון (שלך), טובי־המתן,` | `וטובי־המתן גם על הרצון (שלך)` | heard as an address |
| 6.17.11d | `לו, את הגבעול המרנין, הורג־וְרִטְרָה.` | `לו, את הגבעול המרנין הורג־וְרִטְרָה.` | the stalk is the killer; heard as an address to Indra |
| 6.19.12a | `את האיש, נושא הוַגְ'רָה, החושב (עצמו) אף גדול,` | `נושא הוַגְ'רָה, את האיש החושב (עצמו) אף גדול,` | the enemy was "the man, bearer of the vajra" |
| 6.20.3b, 6.20.5c, 6.20.5d | `אִינְדְּרָה, שנוסחו עשוי, שרוממותו גדלה, / עשה רחב, במרכבה אחת, לעגלון, / הוא, אִינְדְּרָה, לקוּטְסָה, בזכייה בשמש.` | `אִינְדְּרָה שנוסחו עשוי, שרוממותו גדלה, / עשה רחב, במרכבה אחת, לעגלון – / הוא, אִינְדְּרָה – לקוּטְסָה, בזכייה בשמש.` | a nominative between commas |
| 6.21.5d, 6.27.6b | `וגם אל הקרוב ביותר, שרבים קוראים לך, הִתְעוֹרֵר! / ביַוְיָאוַטִי, שרבים קוראים לך, בתאוות־תהילה,` | `וגם אל הקרוב ביותר, (אתה) שרבים קוראים לך, הִתְעוֹרֵר! / ביַוְיָאוַטִי, (אתה) שרבים קוראים לך, בתאוות־תהילה,` | heard of "the nearest", of the river |
| 6.24.9a | `ב(כלי) העמוק, הרחב, בעל־הכלי, לנו` | `ב(כלי) העמוק, הרחב, (אתה) בעל־הכלי, לנו` | heard as a third item of the list |
| 6.25.8c | `(ניתן) השלטון, (ניתן) העוז, הראוי לזבח,` | `(ניתן) השלטון, (ניתן) העוז, (אתה) הראוי לזבח,` | heard as the epithet of the might |
| 6.26.7d | `העצום ביותר, עם נַהוּשׁ משולש־המגן.` | `(אתה) העצום ביותר, עם נַהוּשׁ משולש־המגן.` | a singular address after a plural |
| **Hebrew: a subject, an object or an adjective not marked** | | | |
| 6.4.7d | `(כמו) את רוּחַ, ממלאים במתת הגבריים ביותר.` | `(כמו) את רוּחַ, הגבריים ביותר ממלאים במתת.` | "in the gift of the manliest": the subject was lost |
| 6.14.3c | `עוברים את הַדַּסְיוּ בני אָיוּ,` | `עוברים בני אָיוּ את הַדַּסְיוּ,` | "the Dasyus, sons of Āyu" |
| 6.16.2a, 6.16.2b | `אתה, למעננו, בטקס, במשמחות, / בלשונות, זְבַח לגדולים;` | `אתה, למעננו, בטקס, בלשונות / משמחות זְבַח לגדולים;` | an adjective before its noun, over the line-end |
| 6.17.5d, 6.17.13b | `דחפת, הבלתי־מוסעת, ממושבה שלה. / הגדול, העז, הבלתי־מזדקן, נותן־העוז,` | `דחפת, את הבלתי־מוסעת, ממושבה שלה. / את הגדול, העז, הבלתי־מזדקן, נותן־העוז,` | an accusative without `את` |
| 6.24.8b | `– *המשובח (?)* – לא לפני המתגרה, מומרץ־בידי־הַדַּסְיוּ;` | `– *המשובח (?)* – לא לפני המתגרה, המומרץ־בידי־הַדַּסְיוּ;` | a dangling participle |
| 6.28.4c, 6.28.4d | `לאורך חוסר־הפחד רחב־הצעד שלו הן, / הפרות, של בן התמותה הזובח, נודדות לכל עבר.` | `הן, לאורך חוסר־הפחד רחב־הצעד שלו, / של בן התמותה הזובח, נודדות לכל עבר – הפרות.` | two genitives and two subjects could not be followed |
| **Hebrew: a bare word that is another word (niqqud only)** | | | |
| 6.3.7d | `בעלות` | `בַּעֲלוֹת` | heard "ownership" |
| 6.4.1d, 6.10.6a | `חפץ` | `חָפֵץ` | heard "object" |
| 6.4.2d, 6.18.4d, 6.30.2c | `נהיה` | `נִהְיָה` | heard "we shall be" |
| 6.5.2d | `שמו` | `שָׂמוּ` | heard "his name" |
| 6.8.7b, 6.16.30a | `שמור` | `שְׁמוֹר` | heard "guarded" |
| 6.9.4a | `ראו` | `רְאוּ` | heard "they saw" |
| 6.15.12b | `מקלון` | `מִקָּלוֹן` | heard "a small stick" |
| 6.19.3b | `מדוד` | `מְדוֹד` | heard "measured" |
| 6.23.8a | `התבסם` | `הִתְבַּסֵּם` | heard "he got drunk" |
| 6.23.9b | `מלאו` | `מַלְּאוּ` | heard "they filled" |
| 6.24.9b | `הושט` | `הוֹשֵׁט` | heard "was held out" |
| 6.24.10a | `התלווה` | `הִתְלַווֵּה` | heard "he accompanied" |
| 6.31.1b | `שמת` | `שַׂמְתָּ` | heard "that died" |
| 6.33.3c | `קטול` | `קְטוֹל` | heard "slain" |
| 6.34.4b | `הושט` | `הוּשַׁט` | heard "hold out!" |

**What the sample showed.** 6.4, 6.13, 6.18, 6.22, 6.29 (184 lines, every word with its Zurich morphology): no wrong case, mood, tense, voice or attachment; only the doubled noun of 6.4.8a. Reviewer 1's fidelity reading is sound (far below one error in 40 lines), so the full comparison was not extended.
A lighter one was: all the other 1,118 lines against the text, with the morphology printed only for the subjunctives, optatives, imperatives, infinitives, ablatives, vocatives and the middle of √*dhā*. It gave 6.4.8b and 6.17.12c, nothing else. `gra` and `mw` were not opened again for single words; the cruxes and their marks were left as they stand.
What reviewer 1 did not hear is what part 6's reviewer named: vocatives beside a noun (most of them without `(אתה)`, which the same part uses elsewhere), and bare imperatives.
**Consistency** by script, lemma → Hebrew and Hebrew → lemmas, 6.1–6.34 against 6.35–6.75 (word analyses): about 110 lemmas flagged, all but the two above splits of sense or already recorded (§11.71–§11.75). The script passes two Hebrew words that share their consonants, so a split of form inside one root can still stand.
**Headings, intros, contexts:** the heading of 6.1.3–4 said "the first who followed the light": now `אחרי אַגְנִי הזוהר`. Intros: 6.4 ("light between the halves": the line spreads the halves), 6.8 (the two Dhiṣaṇās told as heaven and earth: now `כנראה`), 6.19 and 6.29 (a request told as a fact), 6.20 ("two demons": the text has two names), 6.21 (the poet as the last of the line: now `כנראה`), 6.31 (`האל אחד`: now `לבדו`). Contexts of 6.1–34: the same in 6.8, 6.20, 6.31; an "altar" in 6.11.
**Left to the coordinator**
- **Niqqud in the older books, the same traps:** the imperative `הוֹשֵׁט` is bare in 3.1.22c, 3.36.9d, 3.36.10a, 4.2.20d, 4.12.5d, 4.32.7c, 7.5.9c, 7.16.8d, 7.88.6d, and the passive `הוּשַׁט` in 2.41.2b, 4.47.1a; `הִתְלַווֵּה` in 3.53.17d, 5.31.2b; `מִקָּלוֹן` in 7.4.9b (= 6.15.12b, same wording); `בַּעֲלוֹת` in 6.44.23a and 10.18.7a. Bare `חפץ`, `שמו` (√*dhā*), `שמת`, `מדוד`, `מלאו` occur in some lines of each book: by script in the consistency pass.
- 3.32.7b = 6.19.2b `הרם, הנישא, …`: accusatives, heard as nominatives; `את הרם` would have to go into both. Not changed.
- *taráṇi* `החש` (all books; 6.1.5c) is heard as "who feels"; `רדוף אחר` in F32c could be `רְדוֹף` (6.4.8b now has it).

`build` done; `verify RV6.1-34 --strict`: problems 0 (one repeated-line difference, 6.16.40c, justified); `check_bible_quotes.py`: 0.

## Consistency pass over the six books (reviewer 3, Round 12 run 1)
**`>` lines changed: 577**, 42 of them in wording, the rest niqqud only.

| Book | 7 | 2 | 3 | 4 | 5 | 6 | RV 10.18 |
|---|---|---|---|---|---|---|---|
| all | 137 | 103 | 152 | 110 | 44 | 30 | 1 |
| wording | 8 | 5 | 6 | 4 | 5 | 14 | 0 |

**Changes in wording**

| Label | Before | After | Why |
|---|---|---|---|
| 7.32.16b, 3.45.3b, 5.26.6b; 5.6.6b; 6.2.1d, 5c | `(אתה) משגשג את …`; `משגשגים`; `משגשג` | `מביא לשגשוג`; `מביאים לשגשוג`; `מביא לשגשוג` | ruling 2: √*puṣ* transitive |
| 7.56.5b; 4.21.1d; 5.9.7c | `משגשג בגבריות`; `ישגשג`; `ישגשג (אותנו)` | `מביא לשגשוג את הגבריות`; `יביא לשגשוג`; `יביא (אותנו) לשגשוג` | the same (an object, or the causative) |
| 3.24.1c, 3.34.1a, 7.4.5b | `עבר על`, `העובר על` | `עבר את`, `הָעוֹבֵר את` | ruling 4: √*tr̥̄* |
| 7.82.6c, 2.23.5b, 3.49.2b, 2.11.19ab | `עבר עליו`, `עברו עליו`, `עובר (עליו) – את`, `(על)` | `עבר אותו`, `עברו אותו`, `עובר הוא את`, `(את)` / `(ואת)` | the same, found by script |
| 4.20.1d, 5.35.3d, 6.46.8d | `העובר על`, `(על אויבים)`, `לגבור … על` | `הָעוֹבֵר את`, `(את האויבים)`, `לעבור … את` | *turváṇi*, √*tūrv*, as 5.70.3c, 6.14.3c |
| 3.1.7d, 7.3.9c | `אמותיו` | `אימותיו` | ruling 5 |
| 7.29.4d; 2.29.2a, 4.16.18c; 7.93.3b, 4a | `דאגתנו`; `דאגה`; `את הדאגה (שלכם)` | `דאגה לנו`; `דאגה (לנו)`; `את הדאגה (לנו)` | ruling 7: *prámati* |
| 2.41.6b | `אדוני המתן` | `אדוני הנטף` | ruling 9 |
| 3.42.6c, 6.53.9c | `את חסדך / חסדו … מתחננים` | `על …` | ruling 10 |
| 6.52.4a | `בהיוולדם` | `בהיוולדן` | ruling 14 |
| 6.19.2b | `הרם` | `את הרם` | ruling 16; see below for 3.32.7b |
| 6.39.1c | `מזה המתלווה, אֵל` | `אֵל, מזה המתלווה` | the vocative was heard as Soma's epithet |
| 6.50.6b | `בנוסח חדש, המהלל,` | `המהלל, בנוסח חדש,` | "a new formulation that praises" |
| 6.59.4b, 6.63.8c, 6.63.10d | `מגדלי הסדר`; `בעלי־הדבש`; `רבי־הנפלאות` | `(אתם) …` | heard of "those", of the praises, of the rakṣases |
| 6.12.3d | `שאין לעצור אותו` | `שאין לחסום אותו` | *avartrá* had taken *ádhrigu*'s Hebrew; √*vr̥* is `חסם` |
| 6.66.7d, 6.70.3b | `מצליחה`, `הוא מצליח` | `באה להצלחה`, `הוא בא להצלחה` | √*sādh* as 5.45.3c, 6.53.4c; `המצליח` is *kr̥tnú* |
| 4.3.6a | `בגדלך` | `כשאתה גדל` | heard "in your size"; *vr̥dhasāná* as 6.12.3b (2.2.5c, the plural: `בַּגְּדֵלוֹת`) |
| 5.58.5d | `*נדבקו יחד (?)*` | `*הוצמדו יחד (?)*` | √*myakṣ* as 6.11.5c, 6.29.2a, 3a, 6.50.5a |

**Niqqud only (535 lines), by script, the unvocalized line unchanged:**
- Second-person imperatives (396 lines; the tables of the scratch files list each): singulars heard as a noun, a passive participle or a past (`זְבַח`, `הָבֵא`, `הֱיֵה`, `שְׁמוֹר`, `הֲרוֹג`, `נְקוֹב`, `הוֹשֵׁט`, `הַעֲנֵק`, `חַלֵּק` …); plurals in `־ו` heard as a past (`שְׁתוּ`, `שִׁמְעוּ`, `עִזְרוּ`, `הָסִירוּ` …), but not where the line has `!` or `אתם`. Lines with a formula of §8 were skipped.
- √*dhā*: `שָׂמוּ` ("his name"), `שַׂמְתָּ` ("that died"), `שָׂמָה`, `שָׂמִים` ("heaven"); √*bhū*: `נִהְיָה` 3rd / 2nd sg. ("we shall be"). `חָפֵץ` where it opens a phrase; `לַגָּדוֹל` (10 lines), `לִחְיוֹת`, `לָעַז`, `רֵעוּת` / `הָרֵעוּת` (7.18.10b, 15c, 7.28.4b), `הָעוֹבֵר` "the crosser" (3.24.1c, 4.20.1d, 4.40.3d, 6.15.3b).
- 6.35–6.75, imperatives: 6.45.27a, 6.47.10d, 6.52.3d, 7b, 7c (with 2.41.13bc), 6.60.15d. The vocatives of 6.35–6.75 (257 lines read): the five lines in the table; no other lands on the wrong noun.

**The rulings.** Done: 1–3, 5, 6, 7, 9, 10, 12–15.
- **4:** done, and the same verb in seven more places. **1.32.6c is not changed:** the sense is "withstood", not "crossed", and the line is the dossier's. *duṣṭára* `שקשה לעבור עליו` and *átūrta* `שלא עברו עליו` stay: fixed adjectives in all the books.
- **8:** no line changed. 3.32.8c, 6.44.24d and 6.47.4d (as 10.121.1c) stand in rows of past deeds: `החזיק`; 3.59.1b, 6.30.2b, 6.51.8b stand alone: `מחזיק`.
- **11:** nothing to change.
- **16:** 6.19.2b has `את הרם`; **3.32.7b stays**: there the object hangs on `זובחים … לאִינְדְּרָה` (7a), so `את` would be wrong. (My note to the coordinator had not looked at 3.32.7a.) The note of 6.19.2b says so.
- **17:** no free word (`זריז` is *ajirá*, *jīrá*, *írya*; `חרוץ` *suprāvī́*; `מהיר` *āśú*; `נחפז` *bhuraṇyú*). *taráṇi* stays, vocalized `הֶחָשׁ`, `הֶחָשִׁים`, `חָשׁ` in every line, as 7.26.4b already was.

**Lemma ↔ Hebrew.** Book 6 against Books 7, 2, 3, 4, 5: 73 lemmas whose Hebrew in Book 6 has nothing like it in the older books, 170 where it is their minority word, 112 Hebrew words with a new lemma in Book 6. The rest are splits of sense or recorded. **New to the record** – splits: √*tūrv* `גובר וגובר` (6.47.17b, beside √*tr̥̄* int. in 17d); *mahína* `הכביר` / *mā́hina* `העצום` (two lemmas).
Collisions: *pratnavát*, *pūrvavát*, *pūrváthā* `כמו לפנים`; *muṣṭí* and *kāśí* `אגרוף`; *samára*, *saṃgá*, *sáṃgati* `מפגש`; *jū́rya* and √*vr̥dh*, √*jr̥̄* `זקן`; *vákṣas* and *ápsas* `חזה`; *tantí* and *pā́śa* `חבל`; √*bhañj* and √*bhid* `שבר`; *purudatra* and *bhūridā́tra* `רב־המתנות`; *vígra (?)* and *váyasvant* `רב־המרץ`; *klóśa* and *háva* `קריאה`.
**Repeated pādas** (81 pairs of Book 6 that share all words but one, read by script): they differ only where the Sanskrit or the Hebrew syntax does.
**Justified repeated-line differences left by `verify`** (number, gender, or a noun on the line-end): 2.40.1d = 3.17.4d; 3.35.6c = 10.14.5d; 3.1.21d = 3.59.4d = 6.47.13b = 10.14.6d; 3.53.7d = 7.103.10d; 3.54.11b = 3.56.5d; 4.38.7b = 7.19.2b; 4.7.4b = 5.23.1c; 4.32.12c = 5.79.6a; 5.9.3d = 6.16.40c; 5.25.9c = 6.61.9a; 5.72.1–3c; 7.38.6b = 7.52.3b; **new:** 3.32.7b = 6.19.2b.
**Left to the coordinator:** §11.72 of `renderings.md` still has *avartrá* `שאין לעצור אותו`; the generated parallels tables (`parallels-index.md`, Book 7's `project.md`) still quote 7.29.4d with `דאגתנו`; the masculine Dawns in some older lines were not searched for; the prose and Upaniṣad files were not touched.

`build` and `verify --strict` of RV2, RV3, RV4, RV5, RV6, RV7, RV10.18: problems 0. `check_bible_quotes.py` on the files touched: 0.

**The coordinator's check of the pass (2026-12-23):** every distinct vocalized form (147) was read, and `נִהְיָה`, `שָׂמוּ`, `שַׂמְתָּ`, `שָׂמִים`, `שָׂמָה`, `הֱיֵה`, `הֱיוּ` were compared by script with the Zurich tag of their line. Corrected: twelve
presents (*bhavati*, *bhavasi*) that the script had made pasts, `נִהְיָה` → `נִהְיֶה` (2.1.4b, 9c; 3.5.4a; 3.8.4b; 3.18.5b; 3.29.11b; 3.53.8a; 5.3.1b, 2a; 5.81.4d, 5b; 7.83.2b); `גְּבוֹר` → `גְּבַר`; `דְּחַף` → `דְּחֹף`; `מוּנָעי` → `מוּנָעֵי`.

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (RV6.1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4a | padáṃ devásya námasā vyántaḥ | רודפים אחר עקבת הָאֵל בקידה, | `וְעִקְּבוֹתֶיךָ לֹא נֹדָעוּ` (תהלים עז:כ) | divergence | שם עקבות האל אינן נודעות, וכאן הכוהנים הולכים אחר עקבת האל ומשיגים בה תהילה. מוטיב משותף לתרבויות שלא נפגשו. |
| 5d | pitā́ mātā́ sádam ín mā́nuṣāṇām | אב, אם, בכל עת, לבני האנוש. | `כְּרַחֵם אָב עַל-בָּנִים רִחַם יְהוָה עַל-יְרֵאָיו` (תהלים קג:יג); `כְּאִישׁ אֲשֶׁר אִמּוֹ תְּנַחֲמֶנּוּ כֵּן אָנֹכִי אֲנַחֶמְכֶם` (ישעיהו סו:יג) | divergence | שם דימוי ("כ־"), כאן זיהוי: האש **היא** האב והאם. קרוב יותר נוסח התפילות החתיות לאל השמש, "של האדם העשוק והיתום – אב ואם אתה". מוטיב משותף, לא מקור. |
| 6d | úpa jñubā́dho námasā sadema | דוחקי־ברכיים, בקידה, נשב נא קרוב. | `בֹּאוּ נִשְׁתַּחֲוֶה וְנִכְרָעָה נִבְרְכָה` (תהלים צה:ו) | equivalent | כריעה על הברכיים לפני האל. מוטיב משותף. |

### Parallels index (RV6.2)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5d | kṣáyam agne śatā́yuṣam | דירה, אַגְנִי, בת מאה שנות־חיים. | `כִּי הַנַּעַר בֶּן מֵאָה שָׁנָה יָמוּת` (ישעיהו סה:כ) | equivalent | מאה שנים כמידת החיים השלמים. מוטיב משותף. |
| 6a | tveṣás te dhūmá r̥ṇvati | העשן הסוער שלך קם, | `וַיַּעַל עֲשָׁנוֹ כְּעֶשֶׁן הַכִּבְשָׁן` (שמות יט:יח) | divergence | שם העשן עולה כי האל ירד באש; כאן העשן עולה מן האל, שהוא האש. |

### Parallels index (RV6.3)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4c | vijéhamānaḥ paraśúr ná jihvā́ṃ | משרבב כמו גרזן את הלשון, | `לְשׁוֹן אֵשׁ` (ישעיהו ה:כד) | equivalent | הלהבה כלשון, בשתי תרבויות שלא נפגשו. |

### Parallels index (RV6.4)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.5)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.6)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1c | vr̥ścádvanaṃ kr̥ṣṇáyāmaṃ rúśantaṃ | אל כורת־היערות, ששחורה נסיעתו, הזוהר, | `כְּאֵשׁ תִּבְעַר-יָעַר וּכְלֶהָבָה תְּלַהֵט הָרִים` (תהלים פג:טו) | equivalent | שריפת היער ככוח שאין לעצור. שם דימוי לאל הרודף אויבים; כאן האש עצמה היא האל. מוטיב משותף. |
| 4b | kṣā́ṃ vápanti víṣitāso áśvāḥ | מגלחים את התבל – הסוסים המוּתָּרִים – | `יְגַלַּח אֲדֹנָי בְּתַעַר הַשְּׂכִירָה` (ישעיהו ז:כ) | divergence | גם שם גילוח הוא חורבן ארץ, אבל התער הוא מלך אשור והמגולח הוא אדם. כאן האש מגלחת את התבל מצמחיה. מוטיב משותף לתרבויות שלא נפגשו. |
| 5a | ádha jihvā́ pāpatīti prá vŕ̥ṣṇo | ואז לשון הפר עפה ועפה קדימה, | `כֶּאֱכֹל קַשׁ לְשׁוֹן אֵשׁ` (ישעיהו ה:כד) | equivalent | לשון האש. כאן הלשון היא של הפר. |

### Parallels index (RV6.7)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2a | nā́bhiṃ yajñā́nāṃ sádanaṃ rayīṇā́m | אֶל טבור הזבחים, מושב העושרים, | `יֹשְׁבֵי עַל טַבּוּר הָאָרֶץ` (יחזקאל לח:יב) | divergence | שם הטבור הוא מקום בארץ; כאן הטבור הוא האש, מרכז הזבחים. מוטיב משותף. |
| 4b | śíśuṃ ná devā́ abhí sáṃ navante | הָאֵלִים, כמו אֶל תינוק, צועקים יחד; | `וַיָּרִיעוּ כָּל-בְּנֵי אֱלֹהִים` (איוב לח:ז) | divergence | גם שם צווחת בני האל מלווה התחלה, ייסוד הארץ; כאן היא באה בלידת האש, "כמו אֶל תינוק". מוטיב משותף. |
| 6a | vaiśvānarásya vímitāni cákṣasā | בעין של וַאישְׁוָנָרָה מדודים לרווחה | `וְשָׁמַיִם בַּזֶּרֶת תִּכֵּן` (ישעיהו מ:יב) | divergence | שם מודדים את השמים בכף יד, בשאלה שתשובתה "אין איש"; כאן הם מדודים בעינו של וַאישְׁוָנָרָה. מוטיב משותף: העולם הוא דבר שנמדד. |
| 7a | ví yó rájāṃsy ámimīta sukrátur | אשר מדד לרווחה את המרחבים, טוב־הרצון, | `מִי-שָׂם מְמַדֶּיהָ כִּי תֵדָע` (איוב לח:ה) | divergence | שם שאלה לאדם; כאן תשובה ששמה אַגְנִי. מוטיב משותף. |

### Parallels index (RV6.8)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3b | -antarvā́vad akr̥ṇoj jyótiṣā támaḥ | עשה, באור, את החושך *פנימה (?)*, | `וַיַּבְדֵּל אֱלֹהִים בֵּין הָאוֹר וּבֵין הַחֹשֶׁךְ` (בראשית א:ד) | divergence | שם האור והחושך מובדלים; כאן האור עושה משהו לחושך עצמו: מכניס אותו פנימה, או ממלא אותו. מוטיב משותף, לא מקור. |
| 3c | ví cármaṇīva dhiṣáṇe avartayad | גלגל לרווחה, כמו שני עורות, את שתי הדְּהִישַׁנוֹת; | `נוֹטֶה שָׁמַיִם כַּיְרִיעָה` (תהלים קד:ב) | equivalent | פריסת העולם כמו בד או עור. שם האל פורש את השמים; כאן האש מגלגלת לרווחה את שמים וארץ. מוטיב משותף. |

### Parallels index (RV6.9)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1a | áhaś ca kr̥ṣṇám áhar árjunaṃ ca | היום השחור והיום הלבן | `וַיְהִי עֶרֶב וַיְהִי בֹקֶר יוֹם אֶחָד` (בראשית א:ה) | divergence | גם שם היממה בנויה משני חצאים; אבל שם הלילה אינו נקרא "יום", וכאן יש יום שחור ויום לבן, ושניהם "יום". מוטיב משותף לתרבויות שלא נפגשו. |
| 2a | nā́háṃ tántuṃ ná ví jānāmy ótuṃ | לא את החוט, לא את הָעֵרֶב אני מכיר, | `הִנֵּה לֹא יָדַעְתִּי דַּבֵּר כִּי נַעַר אָנֹכִי` (ירמיהו א:ו) | divergence | מי שצריך לדבר אומר שאינו יודע. שם האל שם את הדיבור בפיו; כאן איש אינו עונה לדובר. מוטיב משותף. |
| 6b | vī̀dáṃ jyótir hŕ̥daya ā́hitaṃ yát | לכל עבר – האור הזה, המושם בלב; | `נֵר יְהוָה נִשְׁמַת אָדָם חֹפֵשׂ כָּל-חַדְרֵי-בָטֶן` (משלי כ:כז) | divergence | גם שם אור ואדם. שם הנר הוא של האל, והוא מחפש פנימה; כאן האור מושם "בלב", והוא יוצא לכל עבר. מוטיב משותף. |
| 7b | tvā́m agne támasi tasthivā́ṃsam | לך, אַגְנִי, העומד בחושך. | `וּמֹשֶׁה נִגַּשׁ אֶל הָעֲרָפֶל אֲשֶׁר שָׁם הָאֱלֹהִים` (שמות כ:יז) | equivalent | האל שוהה בחושך, ומי שקרב אליו ירא. מוטיב משותף, לא מקור. |

### Parallels index (RV6.10)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4c | ádha bahú cit táma ū́rmyāyās | ואז אף דרך החושך הרב של הלילה – | `הָעָם הַהֹלְכִים בַּחֹשֶׁךְ רָאוּ אוֹר גָּדוֹל` (ישעיהו ט:א) | equivalent | אור הנראה מתוך חושך. כאן הדברים כפשוטם: אש בלילה. מוטיב משותף. |

### Parallels index (RV6.11)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3d | mádhu chandó bhánati rebhá iṣṭaú | מכריז דבש, ה*מזמר (?)*, הרונן, בחיפוש. | `צוּף-דְּבַשׁ אִמְרֵי-נֹעַם` (משלי טז:כד) | equivalent | הדיבור הוא דבש. מוטיב משותף. |

### Parallels index (RV6.12)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1d | dūrā́t sū́ryo ná śocíṣā tatāna | מרחוק, כמו השמש, נפרש בבערה. | `וְהוּא כְּחָתָן יֹצֵא מֵחֻפָּתוֹ; יָשִׂישׂ כְּגִבּוֹר לָרוּץ אֹרַח` (תהלים יט:ו) | equivalent | השמש כרץ בדרכו. כאן האש כמו השמש, ובבית 5 היא הרצה. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.13)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5d | váyo vŕ̥kāyāráye jásuraye | מרץ לזאב, לָאָרִי הרעב. | `הַכְּפִירִים שֹׁאֲגִים לַטָּרֶף; וּלְבַקֵּשׁ מֵאֵל אָכְלָם` (תהלים קד:כא) | equivalent | האל מאכיל גם את הטורף. שם זה סדר העולם, וכאן זו כנראה הנמקה: אם אפילו לזאב, קל וחומר לנו. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.14)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1c | bhásan nú ṣá prá pūrvyáḥ- | עתה הוא, הקדום, ילעס קדימה, | `נִמְצְאוּ דְבָרֶיךָ וָאֹכְלֵם וַיְהִי דְבָרְיךָ (דְבָרְךָ) לִי לְשָׂשׂוֹן` (ירמיהו טו:טז) | equivalent | הדברים שהאל נתן נאכלים. המקבילה תלויה בקריאה שהמושא הוא ההגות. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.15)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 8a | tvā́ṃ dūtám agne amŕ̥taṃ yugé-yuge | אותך, אַגְנִי, בן־האלמוות, לשליח, עידן אחר עידן, | `עֹשֶׂה מַלְאָכָיו רוּחוֹת; מְשָׁרְתָיו אֵשׁ לֹהֵט` (תהלים קד:ד) | equivalent | האש כשליח. שם היא משרתת של האל; כאן השליח הוא אל בעצמו. מוטיב משותף של תרבויות שלא נפגשו. |
| 8c | devā́saś ca mártāsaś ca jā́gr̥viṃ | הָאֵלִים וגם בני התמותה – את הער, | `הִנֵּה לֹא-יָנוּם וְלֹא יִישָׁן שׁוֹמֵר יִשְׂרָאֵל` (תהלים קכא:ד) | equivalent | השומר הער, כמו "לשומר" של 8b ו"הער" של 8c. מוטיב משותף. |
| 19c | asthūrí no gā́rhapatyāni santu | לא של סוס אחד יהיו אדנויות־הבית שלנו; | `טוֹבִים הַשְּׁנַיִם מִן הָאֶחָד` (קהלת ד:ט) | equivalent | האחד לבדו הוא חיסרון. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.16)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 38a | úpa chāyā́m iva ghŕ̥ṇer | כמו אל צל מן החום | `מַחְסֶה מִזֶּרֶם צֵל מֵחֹרֶב` (ישעיהו כה:ד) | equivalent | האל כמחסה וכצל בחום, ושתי המלים יחד גם שם. כאן הפרדוקס: המחסה מן החום הוא האש. מוטיב משותף של תרבויות שלא נפגשו. |
| 46d | uttānáhasto námasā́ vivāset | פשוט־ידיים, בקידה, יבקש נא לזכות. | `שִׁטַּחְתִּי אֵלֶיךָ כַפָּי` (תהלים פח:י) | equivalent | הידיים הפשוטות בתפילה. מוטיב משותף. |
| 47c | té te bhavantūkṣáṇaḥ- | אלה יהיו לך שוורים, | `וּנְשַׁלְּמָה פָרִים שְׂפָתֵינוּ` (הושע יד:ג); `וְתִיטַב לַיהוָה מִשּׁוֹר פָּר` (תהלים סט:לב) | equivalent | דיבור במקום פרים. המקבילה תלויה בקריאה הראשונה. שם הדיבור עדיף על השור, וכאן הוא "יהיה" לשוורים. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.17)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 9b | dvitā́namad bhiyásā svásya manyóḥ | התכופפו שוב הלאה, בפחד הכעס שלך, | `עַמּוּדֵי שָׁמַיִם יְרוֹפָפוּ; וְיִתְמְהוּ מִגַּעֲרָתוֹ` (איוב כו:יא) | equivalent | השמים נבהלים מכעס האל הלוחם, ומיד אחר כך, גם באיוב (כו:יג), הנחש. מוטיב משותף של תרבויות שלא נפגשו. |
| 13d | ā́ bráhma návyam ávase vavr̥tyāt | יפנה נא הנה הנוסח החדש, לעזרה. | `שִׁירוּ לַיהוָה שִׁיר חָדָשׁ` (תהלים צו:א) | equivalent | לאל הלוחם אומרים דבר חדש. כאן הנוסח החדש צריך להביא את האל. מוטיב משותף. |

### Parallels index (RV6.18)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3c | ásti svin nú vīryàṃ tát ta indra | האם יש עתה, אִינְדְּרָה, הגבורה הזאת שלך? | `וְאַיֵּה כָל נִפְלְאֹתָיו אֲשֶׁר סִפְּרוּ לָנוּ אֲבוֹתֵינוּ` (שופטים ו:יג) | equivalent | ספק בגבורות האל שמספרים עליהן. מוטיב משותף של תרבויות שלא נפגשו. |
| 12c | nā́sya śátrur ná pratimā́nam asti | אין לו אויב, אין שקול (לו), | `כִּי מִי בַשַּׁחַק יַעֲרֹךְ לַיהוָה` (תהלים פט:ז) | equivalent | אין מי שישווה לו. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.19)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3c | yūthéva paśváḥ paśupā́ dámūnāḥ- | כמו שומר־בהמות אל עדרי הבהמה, שוכן־הבית, | `הִנְנִי אָנִי וְדָרַשְׁתִּי אֶת צֹאנִי` (יחזקאל לד:יא) | equivalent | האל כרועה הפונה אל עדרו. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.20)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 12c | prá yát samudrám áti śūra párṣi | כאשר קדימה מעבר לים, גיבור, תעביר, | `הַנּוֹתֵן בַּיָּם דָּרֶךְ וּבְמַיִם עַזִּים נְתִיבָה` (ישעיהו מג:טז) | equivalent | האל מעביר עמים במים. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.21)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4a | yás tā́ cakā́ra sá kúha svid índraḥ | היכן הוא אִינְדְּרָה, שעשה את אלה? | `כָּל-הַיּוֹם אַיֵּה אֱלֹהֶיךָ` (תהלים מב:ד) | equivalent | "היכן האל?" שם שואלים האחרים, וכאן שואל המשורר עצמו. מוטיב משותף של תרבויות שלא נפגשו. |
| 8c | tváṃ hy ā̀píḥ pradívi pitr̥̄ṇā́ṃ | כי אתה ידיד האבות מימי קדם, | `אֲבוֹתֵינוּ סִפְּרוּ-לָנוּ: פֹּעַל פָּעַלְתָּ בִימֵיהֶם בִּימֵי קֶדֶם` (תהלים מד:ב) | equivalent | האל שעזר לאבות, והדור הזה מבקש אותו דבר. מוטיב משותף. |
| 10d | ná tvā́vām̐ anyó amr̥ta tvád asti | אין אחר כמוך, בן־האלמוות, מלבדך. | `כִּי אֵין כָּמוֹךָ וְאֵין אֱלֹהִים זוּלָתֶךָ` (שמואל ב ז:כב) | equivalent | גם שם שתי השלילות יחד, "כמוך" ו"זולתך". כאן יש אלים אחרים (בית 9), והשורה משבחת אחד מהם. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.22)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2a | tám u naḥ pū́rve pitáro návagvāḥ | אליו אכן אבותינו הקדמונים, הַנַּוַגְוָה, | `אֱלֹהִים בְּאָזְנֵינוּ שָׁמַעְנוּ אֲבוֹתֵינוּ סִפְּרוּ-לָנוּ` (תהלים מד:ב) | equivalent | הפנייה אל האל נשענת על האבות. כאן האבות הם משוררים. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.23)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.24)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5a | anyád adyá kárvaram anyád u śvó | פעולה אחת היום, ואחרת מחר; | `הִנְנִי עֹשֶׂה חֲדָשָׁה עַתָּה תִצְמָח` (ישעיהו מג:יט) | equivalent | גם שם המעשה הבא אינו חוזר על הקודם. כאן זה כך בכל יום. מוטיב משותף של תרבויות שלא נפגשו. |
| 7a | ná yáṃ járanti śarádo ná mā́sāḥ- | אשר לא הסתווים מזקינים אותו, לא החודשים, | `וְאַתָּה-הוּא; וּשְׁנוֹתֶיךָ לֹא יִתָּמּוּ` (תהלים קב:כח) | equivalent | הזמן אינו פוגע באל. שם הוא אינו משתנה; כאן הוא עוד גדל, בשבח שבני־אדם נותנים לו. מוטיב משותף של תרבויות שלא נפגשו. |
| 8c | ájrā índrasya giráyaś cid r̥ṣvā́ḥ- | מישורים הם לאִינְדְּרָה אף ההרים הנישאים, | `וְכָל הַר וְגִבְעָה יִשְׁפָּלוּ` (ישעיהו מ:ד) | equivalent | גם שם ההר נעשה דרך ישרה בבוא האל. כאן ההרים אינם זזים; לו הם מישור. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.25)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5b | ná tvā yodhó mányamāno yuyódha | לא לוחם החושב (עצמו גיבור) נלחם בך; | `לֹא-אַכְזָר כִּי יְעוּרֶנּוּ; וּמִי הוּא לְפָנַי יִתְיַצָּב` (איוב מא:ב) | equivalent | גם שם אין גיבור שיעמוד מול הָאֵל. מוטיב משותף של תרבויות שלא נפגשו. |
| 7a | ádha smā te carṣaṇáyo yád éjān | ואז, כאשר העמים שלך ירטטו, | `שָׁמְעוּ עַמִּים יִרְגָּזוּן` (שמות טו:יד) | divergence | שם רועדים העמים האחרים; כאן רוטטים העמים של האל עצמו, והוא מתבקש לחלץ אותם. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.26)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 6b | dabhī́taye cúmurim indra siṣvap | למען דַּבְּהִיטִי את צ'וּמוּרִי, אִינְדְּרָה, הרדמת; | `אֶשְׁתּוֹלְלוּ אַבִּירֵי לֵב נָמוּ שְׁנָתָם` (תהלים עו:ו) | equivalent | גם שם האל מנצח בשינה הנופלת על הלוחמים. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.27)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4c | vájrasya yát te níhatasya śúṣmāt | כאשר מסַעַר הוַגְ'רָה שלך, שהונחתה, | — | equivalent | `וַיַּרְעֵם יְהוָה בְּקוֹל גָּדוֹל בַּיּוֹם הַהוּא עַל פְּלִשְׁתִּים וַיְהֻמֵּם` (שמואל־א ז:י) – גם שם הרעש מן השמים שובר את האויב בקרב. כאן הרעש הוא של נשק. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.28)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2b | úpéd dadāti ná svám muṣāyati | עוד נותן הוא, אכן, לא בוזז את (רכושו) שלו. | `יֵשׁ מְפַזֵּר וְנוֹסָף עוֹד` (משלי יא:כד) | equivalent | גם שם הנותן מקבל יותר. כאן האל הוא המוסיף. מוטיב משותף של תרבויות שלא נפגשו. |
| 5a | gā́vo bhágo gā́va índro me achān | הפרות – בְּהַגָה, הפרות – אִינְדְּרָה, נראו לי; | — | divergence | `וַיַּעַשׂ שְׁנֵי עֶגְלֵי זָהָב; וַיֹּאמֶר אֲלֵהֶם רַב לָכֶם מֵעֲלוֹת יְרוּשָׁלִַם הִנֵּה אֱלֹהֶיךָ יִשְׂרָאֵל` (מלכים־א יב:כח) – שם צלמי בקר מוצגים כאל, והספר מגנה זאת; כאן פרות חיות, שחולבים אותן, הן האל, והמשורר משבח. מוטיב משותף של תרבויות שלא נפגשו. |
| 7b | śuddhā́ apáḥ suprapāṇé píbantīḥ | שותות מים נקיים במקום־שתייה טוב, – | `בִּנְאוֹת דֶּשֶׁא יַרְבִּיצֵנִי; עַל-מֵי מְנֻחוֹת יְנַהֲלֵנִי` (תהלים כג:ב) | divergence | גם שם מרעה, מים טובים וביטחון. שם הצאן הוא משל לאדם; כאן הפרות הן פרות. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.29)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3d | svàr ṇá nr̥tav iṣiró babhūtha | כאור, רקדן, היית מרענן. | `וְנֹגַהּ כָּאוֹר תִּהְיֶה קַרְנַיִם מִיָּדוֹ לוֹ` (חבקוק ג:ד) | equivalent | גם שם האל הלוחם נראה כאור, וידו מתוארת. כאן הוא גם רקדן בגלימה. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.30)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1d | ardhám íd asya práti ródasī ubhé | רק חציו – כנגד שתי המחצות, שתיהן. | — | equivalent | `הִנֵּה הַשָּׁמַיִם וּשְׁמֵי הַשָּׁמַיִם לֹא יְכַלְכְּלוּךָ` (מלכים־א ח:כז) – גם שם השמים קטנים מן האל. כאן זו השוואה בין גופים: חצי האל כנגד שני חצאי העולם. מוטיב משותף של תרבויות שלא נפגשו. |
| 2b | yā́ni dādhā́ra nákir ā́ mināti | את אשר הוא מחזיק, אין מי שמפר. | `חָק-נָתַן וְלֹא יַעֲבוֹר` (תהלים קמח:ו) | equivalent | גם שם מה שהאל קבע בטבע אינו מופר. מוטיב משותף של תרבויות שלא נפגשו. |
| 4a | satyám ít tán ná tvā́vām̐ anyó asti- | אמת, אכן, הדבר: אין אחר שכמותך, | — | equivalent | `אֵין כָּמוֹךָ אֱלֹהִים בַּשָּׁמַיִם מִמַּעַל וְעַל הָאָרֶץ מִתָּחַת` (מלכים־א ח:כג) – גם שם אין מי שדומה לאל. כאן זה נאמר לאחד מאלים רבים. מוטיב משותף של תרבויות שלא נפגשו. |
| 5a | tvám apó ví dúro víṣūcīr | אתה – את המים, את הדלתות, לרווחה, לכל עבר; | `וַיָּסֶךְ בִּדְלָתַיִם יָם` (איוב לח:ח) | divergence | גם שם מים ודלתות, אבל שם האל סוגר את הים, וכאן הוא פותח. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.31)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1b | ā́ hástayor adhithā indra kr̥ṣṭī́ḥ | בשתי ידיך שַׂמְתָּ, אִינְדְּרָה, את האומות; | `אֲשֶׁר בְּיָדוֹ מֶחְקְרֵי-אָרֶץ` (תהלים צה:ד) | equivalent | גם שם העולם ביד האל. כאן אלה העמים, הנתונים בשתי ידיו בעודם מתנצחים ביניהם. מוטיב משותף של תרבויות שלא נפגשו. |
| 2a | tvád bhiyéndra pā́rthivāni víśvā- | מִפַּחַד מפניך, אִינְדְּרָה, כל הארציים, | `הָרִים רָעֲשׁוּ מִמֶּנּוּ` (נחום א:ה) | equivalent | גם שם ההרים והתבל נעים מפני האל הבא. מוטיב משותף של תרבויות שלא נפגשו. |
| 3d | muṣāyáś cakrám áviver ápāṃsi | את הגלגל בזזת, פעלת את המפעלים. | `וַיִּדֹּם הַשֶּׁמֶשׁ וְיָרֵחַ עָמָד עַד יִקֹּם גּוֹי אֹיְבָיו` (יהושע י:יג) | divergence | גם שם הקרב נוגע במהלך השמש. שם היא נעצרת, וכאן האל נוטל את גלגלה. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.32)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5d | divé-dive viviṣur apramr̥ṣyám | הבלתי־נשכח, יום יום הם פועלים. | `כָּל הַנְּחָלִים הֹלְכִים אֶל הַיָּם וְהַיָּם אֵינֶנּוּ מָלֵא` (קהלת א:ז) | equivalent | גם שם המים הולכים תמיד אל יעדם. שם זה סימן שאין חדש, וכאן זו מלאכה שאינה נשכחת. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.33)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.34)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4c | jánaṃ ná dhánvann abhí sáṃ yád ā́paḥ | כמו אל איש במדבר, כאשר המים (באים) אליו יחד, | `צָמְאָה לְךָ נַפְשִׁי כָּמַהּ לְךָ בְשָׂרִי; בְּאֶרֶץ-צִיָּה וְעָיֵף בְּלִי-מָיִם` (תהלים סג:ב) | divergence | שם האדם צמא במדבר, והאל הוא המים. כאן האל הוא האיש במדבר, והזבחים וההזמנות של בני־האדם הם המים. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.35)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1a | kadā́ bhuvan ráthakṣayāṇi bráhma | מתי יהיו הנוסחים שוכני־מרכבה, | `מָתַי אָבוֹא; וְאֵרָאֶה פְּנֵי אֱלֹהִים` (תהלים מב:ג) | divergence | שם האדם שואל מתי יבוא הוא אל האל. כאן, שמונה פעמים בשלושה בתים, השאלה היא מתי ייתן האל, ומתי יבוא (3d). מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.36)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4d | éko víśvasya bhúvanasya rā́jā | (אתה) המלך האחד של כל ההוויה. | `כִּי מֶלֶךְ כָּל-הָאָרֶץ אֱלֹהִים` (תהלים מז:ח) | equivalent | גם שם האל הוא מלך הכל. כאן זה אחד מאלים רבים. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.37)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1c | kīríś cid dhí tvā hávate svàrvān | כי אף הדל בעל־האור קורא לך; | `זֶה עָנִי קָרָא וַיהוָה שָׁמֵעַ` (תהלים לד:ז) | equivalent | גם שם העני הוא הקורא. כאן קוראים לאל כדי שיבוא לשתות. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.38)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.39)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3a | ayáṃ dyotayad adyúto vy àktū́n | זה הבריק לרווחה את הלילות חסרי־הברק, | `וְלַיְלָה כַּיּוֹם יָאִיר` (תהלים קלט:יב) | divergence | שם הלילה מאיר לפני האל עצמו. כאן המשקה הוא שהבריק את הלילות. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.40)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.41)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.42)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.43)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.44)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 10c | nákir āpír dadr̥śe martyatrā́ | אין ידיד נראה בקרב בני־התמותה; | `אַל תִּבְטְחוּ בִנְדִיבִים בְּבֶן אָדָם שֶׁאֵין לוֹ תְשׁוּעָה` (תהלים קמו:ג) | equivalent | גם שם אין עוזר בין בני האדם. שם זה לקח; כאן זו טענה שנאמרת לאל, אם הוא "מדרבן־העלוב". מוטיב משותף של תרבויות שלא נפגשו. |
| 23b | ayáṃ sū́rye adadhāj jyótir antáḥ | זה שָׂם אור בתוך השמש, | `וַיִּתֵּן אֹתָם אֱלֹהִים בִּרְקִיעַ הַשָּׁמָיִם לְהָאִיר עַל הָאָרֶץ` (בראשית א:יז) | divergence | שם האל נותן את המאורות ברקיע. כאן הסוֹמָה, משקה שהוא אל, שם אור בתוך השמש. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.45)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2c | índro jétā hitáṃ dhánam | כובש אִינְדְּרָה את ההון המוצב. | `לֹא לַקַּלִּים הַמֵּרוֹץ` (קהלת ט:יא) | equivalent | גם שם המהיר אינו המנצח. שם זה עניין של עת ופגע; כאן האל הוא שכובש, אף בסוס איטי. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.46)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 11c | yád antárikṣe patáyanti parṇíno | כאשר בחלל האוויר עפים בעלי־הנוצות, | `מֵחֵץ יָעוּף יוֹמָם` (תהלים צא:ה) | equivalent | גם שם האל הוא מחסה מפני מה שעף באוויר. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.47)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 8a | urúṃ no lokám ánu neṣi vidvā́n | אל עולם רחב הַנְהֵג אותנו, (אתה) היודע, | `וַיּוֹצִיאֵנִי לַמֶּרְחָב` (תהלים יח:כ) | equivalent | גם שם האל מוציא למקום רחב. שם זה סיפור; כאן זו בקשה. מוטיב משותף של תרבויות שלא נפגשו. |
| 15d | kr̥ṇóti pū́rvam áparaṃ śácībhiḥ | הוא עושה את הקודם למאוחר, ביכולות. | `מַשְׁפִּיל אַף מְרוֹמֵם` (שמואל א ב:ז) | equivalent | גם שם האל הופך את סדר בני האדם. כאן הוא עושה זאת כמי שהולך, ובלי טעם מוסרי. מוטיב משותף של תרבויות שלא נפגשו. |
| 18a | rūpáṃ-rūpam prátirūpo babhūva | לכל צורה וצורה נִהְיָה תואם; | `לֹא רְאִיתֶם כָּל תְּמוּנָה` (דברים ד:טו) | divergence | שם לאל לא נראתה שום צורה. כאן האל לובש כל צורה, כדי שיביטו בה. מוטיב משותף של תרבויות שלא נפגשו. |
| 20b | urvī́ satī́ bhū́mir aṃhūraṇā́bhūt | האדמה, אף שהיא רחבה, נעשתה צרה. | `מִן הַמֵּצַר קָרָאתִי יָּהּ; עָנָנִי בַמֶּרְחָב יָהּ` (תהלים קיח:ה) | divergence | אותו ניגוד של צר ורחב. שם נענה הקורא; כאן האדמה הרחבה עצמה נעשתה צרה, והדרך עוד מתבקשת. מוטיב משותף של תרבויות שלא נפגשו. |
| 29b | purutrā́ te manutāṃ víṣṭhitaṃ jágat | במקומות רבים יחשוב עליך העומד (וגם) הנע! | `וַהֲרֵעֹתֶם בַּחֲצֹצְרֹת; וְנִזְכַּרְתֶּם` (במדבר י:ט) | equivalent | גם שם קול כלי במלחמה מעלה זיכרון. שם האל זוכר את העם; כאן העולם יחשוב על התוף. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.48)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 22a | sakŕ̥d dha dyaúr ajāyata | פעם אחת נולדו השמים, | `מַה שֶּׁהָיָה הוּא שֶׁיִּהְיֶה` (קהלת א:ט) | divergence | שם הכל חוזר. כאן השמים, האדמה וחלב פְּרִשְׁנִי היו פעם אחת, ואין אחריהם. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.49)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 6a | párjanyavātā vr̥ṣabhā pr̥thivyā́ḥ | פַּרְגַ'נְיָה ורוּחַ, שני פרי הארץ, | `בְּרָקִים לַמָּטָר עָשָׂה; מוֹצֵא רוּחַ מֵאוֹצְרוֹתָיו` (תהלים קלה:ז) | equivalent | גם שם הגשם והרוח יחד. שם האל מוציא את הרוח; כאן הגשם והרוח הם עצמם האלים. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.50)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 7c | yūyáṃ hí ṣṭhā́ bhiṣájo mātŕ̥tamāḥ- | כי אתם הרופאים האימהיים ביותר, | `הָרֹפֵא לִשְׁבוּרֵי לֵב` (תהלים קמז:ג) | divergence | שם האל הוא הרופא. כאן המים עצמם רופאים ואימהות. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.51)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 7a | mā́ va éno anyákr̥tam bhujema | אַל נשלם על עוון כלפיכם שעשה אחר, | `לֹא יֹאמְרוּ עוֹד אָבוֹת אָכְלוּ בֹסֶר; וְשִׁנֵּי בָנִים תִּקְהֶינָה` (ירמיהו לא:כח) | equivalent | גם שם רוצים שאיש לא יישא במה שעשה אחר. שם זו הבטחה לימים הבאים; כאן זו בקשה בפי המתפלל. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.52)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5b | páśyema nú sū́ryam uccárantam | נראה נא עתה את השמש כשהוא עולה! | `וְטוֹב לַעֵינַיִם לִרְאוֹת אֶת הַשָּׁמֶשׁ` (קהלת יא:ז) | equivalent | גם שם לראות את השמש הוא לחיות. כאן זו בקשה מאדון הטוב. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.53)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3c | paṇéś cid ví mradā mánaḥ | רַכֵּךְ אף את מחשבתו של הַפַּנִי! | `וְאֵל הֵרַךְ לִבִּי` (איוב כג:טז) | equivalent | גם שם אֵל מרכך לב של אדם, מפחד; כאן מרככים מחשבה כדי שתיתן. מוטיב משותף של תרבויות שלא נפגשו. |
| 5b | ā́rayā hŕ̥dayā kave | במרצע את הלבבות, משורר; | `וְרָצַע אֲדֹנָיו אֶת אָזְנוֹ בַּמַּרְצֵעַ` (שמות כא:ו) | divergence | אותו כלי של בית מנקב גוף של אדם: שם אוזן, במעשה של חוק; כאן לב, בבקשה מאֵל. התרבויות לא נפגשו. |
| 7b | paṇīnā́ṃ hŕ̥dayā kave | את לבבות הַפַּנִי, משורר; | `וְאֶקְרַע סְגוֹר לִבָּם` (הושע יג:ח) | equivalent | גם שם אֵל קורע את הלב, כדוב שַׁכּוּל, ומי שנקרע הוא עמו. כאן המשורר מבקש זאת על אחרים. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.54)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1c | yá evédám íti brávat | אשר יאמר: "ממש זה!" | `וְלָאֲתֹנוֹת הָאֹבְדוֹת לְךָ הַיּוֹם שְׁלֹשֶׁת הַיָּמִים אַל תָּשֶׂם אֶת לִבְּךָ לָהֶם כִּי נִמְצָאוּ` (שמואל א ט:כ) | equivalent | גם שם הולכים אל מי שיודע, והוא אומר היכן הבהמות. מוטיב משותף של תרבויות שלא נפגשו. |
| 7a | mā́kir neśan mā́kīṃ riṣat- | אַל תֹּאבַד אף אחת, אַל תיזוק אף אחת, | `אֶת הָאֹבֶדֶת אֲבַקֵּשׁ וְאֶת הַנִּדַּחַת אָשִׁיב וְלַנִּשְׁבֶּרֶת אֶחֱבֹשׁ` (יחזקאל לד:טז) | equivalent | גם שם אֵל הוא רועה, והסכנות הן אותן סכנות: ללכת לאיבוד ולהישבר. שם הצאן הוא העם; כאן הפרות הן פרות. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.55)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4c | svásur yó jārá ucyáte | אשר נאמר (עליו) "מאהב אחותו". | `עֶרְוַת אֲחוֹתְךָ בַת אָבִיךָ אוֹ בַת אִמֶּךָ` (ויקרא יח:ט) | divergence | שם הקרבה הזאת אסורה על בני אדם; כאן היא כינוי שבח של אֵל. ב־10.10 יָמִי מבקשת אותה ויָמָה מסרב. התרבויות לא נפגשו. |

### Parallels index (RV6.56)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.57)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.58)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.59)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.60)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.61)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2b | sā́nu girīṇā́ṃ taviṣébhir ūrmíbhiḥ | את רכס ההרים, בגלים עצומים. | `נְהָרוֹת תְּבַקַּע אָרֶץ` (חבקוק ג:ט) | equivalent | גם שם כוח אלוהי בוקע את הארץ בנהרות; כאן הנהר עצמו הוא האֵלָה. מוטיב משותף של תרבויות שלא נפגשו. |
| 3d | viṣám ebhyo asravo vājinīvati | רעל להם הזרמת, בעלת סוסות־הפרס. | `וַיַּשְׁקֵנוּ מֵי רֹאשׁ` (ירמיהו ח:יד) | equivalent | גם שם אֵל משקה מים מורעלים; שם את עמו, כאן את מגני־הָאֵלִים. מוטיב משותף של תרבויות שלא נפגשו. |
| 14d | mā́ tvát kṣétrāṇy áraṇāni ganma | אַל נלך ממך אל שדות זרים! | `עַל אַדְמַת נֵכָר` (תהלים קלז:ד) | divergence | שם השרים כבר יושבים בגולה, ליד נהרות זרים; כאן מבקשים מן הנהר עצמו שלא ללכת ממנו אל שדות זרים. התרבויות לא נפגשו. |

### Parallels index (RV6.62)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 6a | tā́ bhujyúṃ víbhir adbhyáḥ samudrā́t | אתם את בְּהוּגְ'יוּ, בעופות, מן המים, מן הים, | `יַמְשֵׁנִי מִמַּיִם רַבִּים` (תהלים יח:יז) | equivalent | גם שם אֵל מוציא אדם מן המים; כאן אלה שניים, ובעופות. מוטיב משותף של תרבויות שלא נפגשו. |
| 7b | śrutáṃ hávaṃ vr̥ṣaṇā vadhrimatyā́ḥ | שמעתם, הפרים, את קריאת וַדְהְרִימַטִי, | `וַיִּשְׁמַע אֵלֶיהָ` (בראשית ל:כב) | equivalent | גם שם אֵל שומע לאישה בלי ילדים; כאן לא נאמר מה ביקשה. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.63)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.64)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 6a | út te váyaś cid vasatér apaptan | אף העופות עפו מעלה ממקום־הלינה, | `תִּזְרַח הַשֶּׁמֶשׁ יֵאָסֵפוּן` (תהלים קד:כב) | divergence | גם שם האור מניע את החיות, והאדם יוצא לעבודתו; שם הן חוזרות אל מקומן, וכאן העופות עפים מקינם. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.65)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.66)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 9d | réjate agne pr̥thivī́ makhébhyaḥ | רועדת, אַגְנִי, הארץ מפני הַקְּרָבִיִּים. | `מִפְּנֵי אֱלֹהִים` (תהלים סח:ט) | equivalent | `אֶרֶץ רָעָשָׁה` …  – גם שם הארץ רועדת מפני בוא האל, עם גשם. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.67)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.68)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.69)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.70)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5b | madhuścútā madhudúghe mádhuvrate | נוטפי־דבש, חולבי־דבש, שתקנתם דבש, | `יִטְּפוּ הֶהָרִים עָסִיס` (יואל ד:יח) | equivalent | גם שם העולם עצמו נוטף מתיקות; שם זו הבטחה ליום אחד, וכאן תואר. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.71)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.72)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2c | úpa dyā́ṃ skambháthu skámbhanena- | תמכתם את השמים בעמוד־תמך, | `עַמּוּדֵי שָׁמַיִם יְרוֹפָפוּ` (איוב כו:יא) | equivalent | גם שם השמים עומדים על עמודים; שם הם רועדים, וכאן האֵלִים תומכים. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.73)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV6.74)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3d | tanū́ṣu baddháṃ kr̥tám éno asmát | כפות בגופינו, את העוון העשוי, מאיתנו! | `וּבְחַבְלֵי חַטָּאתוֹ יִתָּמֵךְ` (משלי ה:כב) | equivalent | גם שם המעשה הרע הוא חבל; שם הוא אוחז באיש, וכאן מבקשים להתיר. מוטיב משותף של תרבויות שלא נפגשו. |

### Parallels index (RV6.75)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5a | bahvīnā́m pitā́ bahúr asya putráś | אב לרבות, רבים בניו; | `אֲשֶׁר מִלֵּא אֶת אַשְׁפָּתוֹ מֵהֶם` (תהלים קכז:ה) | equivalent | `אַשְׁרֵי הַגֶּבֶר` …  – שם הבנים הם חיצים, וכאן החיצים הם בנים. מוטיב משותף של תרבויות שלא נפגשו. |
| 15b | átho yásyā áyo múkham | ואשר מתכת פיה – | `כִּי חִצֵּי שַׁדַּי עִמָּדִי אֲשֶׁר חֲמָתָם שֹׁתָה רוּחִי` (איוב ו:ד) | equivalent | גם שם חץ מורעל בידי כוח אלוהי; כאן קדים לחץ עצמו. מוטיב משותף של תרבויות שלא נפגשו. |
| 19d | bráhma várma mámā́ntaram | הנוסח הוא שריוני הפנימי. | `וַיִּלְבַּשׁ צְדָקָה כַּשִּׁרְיָן` (ישעיהו נט:יז) | equivalent | גם שם השריון אינו עשוי חומר: שם צדקה, וכאן דיבור. מוטיב משותף של תרבויות שלא נפגשו. |
