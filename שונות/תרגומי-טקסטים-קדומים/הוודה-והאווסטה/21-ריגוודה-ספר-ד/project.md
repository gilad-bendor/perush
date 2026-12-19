# 21-ריגוודה-ספר-ד – the Rigveda, Book 4, whole (RV 4.1–4.58)

Part of the Vedic and Avestan corpus (`../corpus.md`); renderings `../renderings.md` (binding; Book 4's pre-set terms:
§5.9, its names: the §3.1 rows marked "(RV 4)" – the "(RV 7)", "(RV 2)" and "(RV 3)" rows apply here too –, its
formulas: §8 F16–F17, drafts until translators 3 and 6 fix them); brief `../translator-brief--vedic.md`. **Books 7, 2
and 3 (`../7-ריגוודה-ספר-ז/`, `../9-ריגוודה-ספר-ב/`, `../10-ריגוודה-ספר-ג/`) are the models**: their Hebrew for every
lemma they fixed binds this book (`freq`, `lexmap`), and the harmonizations of 2026-11-13, 2026-11-15 and 2026-12-19
bind it (the Rigveda's reserved root חטא, `פשע`, `סליחה`, `וידוי`, `חרון`: renderings §7.4; no `נא` with a 3rd-person
imperative; √*yā* by direction; √*yā* 2 "implore" `התחנן`).

## Scope
The whole of Book 4 (the *maṇḍala* of Vāmadeva Gautama): **58 hymns, 589 stanzas, 2,247 pādas** (VedaWeb's Zurich
text; `python3 -I -B ../vedic_tools.py units`). Round 10 run 1 (2026-12-19 →), candidate `iran-india-03` of
`../../translation-program.md` (approved with the program; under the 3,000-line rule of guidelines §1).
- One KEY per hymn, `RV4.1` … `RV4.58`; one annotated file per hymn, `annotated-RV4.<n>.rtl.md`, with its
  `translation--intro-RV4.<n>.rtl.md`; the builder makes `translation-RV4.<n>.rtl.md` and this project's
  `translation.rtl.md` (the whole book, in order; head: `translation--head.rtl.md`). `RV4` = all of Book 4 and
  `RV4.1-4` = a range, in `verify`, `build`, `freq` and `convert`.

## Base and tools
- Base: VedaWeb, the Zurich text with its human-made morphology (CC BY 4.0), `../../sources/VedaWeb/rv_4.<nnn>--zurich.tsv`
  (made by `vedic_tools.py convert RV4` from `rv_book_04.tei`, downloaded 2026-12-19 from raw.githubusercontent.com).
  Line unit: the pāda (`1a`). **Counted before the first line:** 2,247 converted rows = the TEI's 2,247 `_zur_` lines;
  58 hymns, 589 stanzas (= the plan).
- Dictionaries: Grassmann (`gra`), Monier-Williams (`mw`). Rank 3 (after drafting): `tr` (Griffith, Grassmann, Geldner,
  Elizarenkova, Renou). **Jamison's commentary is not reachable by script** (rigvedacommentary.alc.ucla.edu answers
  with a bot challenge since December 2026) and was not consulted: never quote a rank-3 wording from memory.
- `vedic_tools.py freq RV4.<a>-<b>`; `lexmap '<folded lemma regex>'`; `grep '<Hebrew>' --all`. Lemmas written with `~`
  by Zurich (*dyú* ~ *div*, *rayí* ~ *rāy*, *gó* ~ *gáv*, *sá* ~ *tá*, *áhar* ~ *áhan*) show "—" in `freq`: their
  Hebrew is fixed (`שמים`, `עושר`, `פרה` / `שור`, `יום`).

## Coordinator's notes (Round 10 run 1)
- Fixed before drafting (2026-12-19): renderings §5.9 (Book 4's key terms), the §3.1 "(RV 4)" names, the formula drafts
  F16 (the Vāmadeva Indra refrain) and F17 (the Vāyu refrain of 4.48); the tool's Book 4 keys and project (`P21`).
- **The book's own repetitions** (counted by script on the folded pādas): **the Vāmadeva Indra closing stanza** – 8
  copies: 4.16.21, 4.17.21, 4.19.11, 4.20.11, 4.21.11, 4.22.11, 4.23.11, 4.24.11 (pāda d also 4.56.4d); 4.48.1–4cd (the
  Vāyu refrain). `data` shows every identical and similar line in the whole corpus with the Hebrew already given:
  **the later copy copies the first copy's Hebrew exactly** (guidelines §5.2; `verify` lists differences).
- **The parts** (translators strictly one after another – this run's share is one agent at a time; an independent
  fidelity reviewer reads each finished part before the next translator starts):

| Part | Hymns | Pādas | Content |
|---|---|---|---|
| 1 | 4.1–4.4 | 290 | Agni: 4.1 (Agni turns Varuṇa toward us; the Aṅgirases break the rock, the cows; 20 stanzas), 4.2 (the fire and the first sacrificers), 4.3 (Agni asked how he will answer Varuṇa and the gods – the "how?" questions), **4.4 Agni the demon-killer** |
| 2 | 4.5–4.15 | 347 | Vaiśvānara 4.5 (the hidden word, the cow's secret track); Agni 4.6–4.13; 4.14 (the dawn gods); **4.15 (the prince Sāhadevya, the horse)** |
| 3 | 4.16–4.20 | 305 | Indra 4.16–4.17 (the first copies of F16), **4.18: the birth of Indra – his mother, the side, the dog's guts, "I was alone"** (the dialogue), 4.19–4.20 (the waters released) |
| 4 | 4.21–4.29 | 297 | Indra 4.21–4.25 (**4.24.10 "who buys this Indra of mine for ten cows?"**); **4.26–4.27: "I was Manu, I was the sun" and the falcon who brought the soma** (Kr̥śānu's arrow); 4.28–4.29 |
| 5 | 4.30–4.36 | 351 | Indra 4.30 (Dawn's cart smashed; the deeds), 4.31–4.32; **the Ṛbhus 4.33–4.36** (the one cup made four, the parents made young, the cow from a hide; the gods' year) |
| 6 | 4.37–4.48 | 341 | the Ṛbhus 4.37; **Dadhikrā the racehorse 4.38–4.40**; Indra and Varuṇa 4.41, **4.42: "I am king Varuṇa" / Trasadasyu's birth**; the Aśvins 4.43–4.45; Vāyu and Indra 4.46–4.48 (F17) |
| 7 | 4.49–4.58 | 316 | Indra and Bṛhaspati 4.49–4.50; **Dawn 4.51–4.52**; Savitr 4.53–4.54; the All-Gods 4.55; Heaven and Earth 4.56; **4.57: the lord of the field, the furrow, the plough**; **4.58: the ghee – "four horns, three feet, two heads, seven hands"** |

<!-- The translators insert their sections here, above "## Parallels index". -->

## RV4.1–4.4 (part 1: the first Agni hymns – Varuṇa, the Aṅgirases, the "how?" litany, the demon-killer; translator 1, Round 10 run 1)

### Scope
RV 4.1–4.4, 290 pādas: 4.1 (86; stanzas 1–3 of six, five and seven pādas; Agni turns to his brother Varuṇa; the
Aṅgirases split the rock), 4.2 (80; the messenger between "both kinds of the born"; the worshippers want to be born as the
first Aṅgirases), 4.3 (64; the *kathā́* litany; *r̥téna* 9–12), 4.4 (60; the *rakṣohan* hymn; Gotama 11b; Māmateya 13a).
Four annotated files, four intros, built (`build RV4.1-4`); `verify RV4.1-4 --strict`: no problems; `check_bible_quotes.py`
on all my files: 0 problems. This book has no earlier sections: Books 7, 2 and 3 were the models.

### Sources consulted
The Zurich text and morphology (`data`); `freq RV4.1-4` and a `lexmap` script over every lemma of the range (the Hebrew
of Books 7, 2, 3); `grep` for every new Hebrew word; Grassmann (`gra`) for the hapaxes (*yajñávanas*, *yajñábandhu*,
*sadhanitvá*, *vipanyā́*, *dr̥dhrá*, *vrā́*, *ájra*, *ráṃhi*, *samanyú*, *kārá*, *prásiti*, *naś*, *prá* √*sad*); after
drafting each hymn `tr` (Griffith, Grassmann, Geldner, Elizarenkova, Renou), quoted briefly in the הערות / תרגומים bullets.
**Jamison not consulted** (not reachable); no wording is attributed to him.

### Decisions
- **4.1.2–3 *ā́ vavr̥tsva*** (perfect imperative middle): "turn yourself hither, to (your brother) Varuṇa" (Geldner,
  Elizarenkova, Renou), not "bring Varuṇa" (Griffith, Grassmann): `אתה הוא, אַגְנִי – אֶל האח, אֶל וַרוּנָה, פנה הנה`;
  3b *āśúm* is the swift (horse) the wheel turns to (`כמו גלגל אל המהיר`).
- **4.1.4b *áva yāsisīṣṭhāḥ***: √*yā* 2 `התחנן` (§11.45) with *áva* "down": `את רוגז הָאֵל – התחנן נא (והורד אותו) מטה`
  (Geldner "abbitten"); its partner 5c *áva yakṣva* `זבח (והורד) … מטה`. The Varuṇa words of Book 7 kept: *héḷas*
  `רוגז`, *mr̥ḷīká* `רחמים`, √*muc* `שחרר`, *ā́gas* `אשמה` (4.3.5b); no §7.4 word in lines, notes or intros.
- **The *kathā́* litany (4.3.5–8):** *kathā́* `איך` everywhere (§5.9), *kád* `מה`, √*brū* `תאמר`, √*gr̥h* `תתלונן`
  ("verklagen"), *práti* √*brū* `תאמר בתשובה`; the subjunctives as "will you…", the pāda breaks kept inside the questions.
- ***r̥téna*** (4.3.9–12) `בסדר` at the head of each stanza; *r̥tá* `סדר` throughout (also 4.1.12b, 13b, 4.2.3b, 14d, 16b,
  19b; the masculine 4.3.8a `לסדר`).
- **The Aṅgiras myth:** *ádri* `אבן` (Books 7, 2), √*dr̥* `הבקיע`, √*bhid* `בקע`, √*ruj* `נפץ`, *vrajá* `מכלאה`,
  *ūrvá* `מכלאה`, *usrá* `ורוד`, ví √*vr̥* / ápa √*vr̥* `פתח`, *támas* `חושך` (licensed), *svàr* `האור`, *jyótis* `אור`.
  4.1.15d (= 4.16.6d, first copy) `את המכלאה בעלת־הפרות – החפצים פתחו לרווחה.`
- **New recurring words:** √*nu* "shout, roar" `הריע` (4.1.16c, 4.3.11b); *dúrya* (f. pl., "dwellings") `מגורים`
  (`דירה` is *kṣáya* / *kṣití*'s); *nīḷá* "nest, lair" `מרבץ` (`קן` is *vásman*'s); *ráṃhi* `החשה`; *sadhanitvá*
  `שותפות`, *sadhanī́* `שותפים`; *yajñábandhu* `קרוב־הזבח`; *yajñávanas* `אוהב־הזבח` (as *gírvaṇas*); *ájra* `מישור`;
  *vrā́* `המון`; *bhramá* `מערבולת`; *ulkā́* `לפיד`; *tápus* `צריבה`; *yātujū́* `מונע־הקסם` (*yātú* `קסם`); *ámavant*
  `בעל־האימה`; *viśvábharas* `נושא־הכל`; *ātithyá* `הכנסת־האורחים`; *satyatāti* `אמיתות`; *anuṣṭhuyā́* `כראוי`;
  √*gr̥h* `התלונן`; √*ghuṣ* "listen" `האזין`; √*ci* + ví `מיין`; *dhíṣṇya* f. pl. "fire-places" `מוקדים`.
- **√*yam*:** "hold, restrain" `ריסן` (4.1.15b, 4.2.14d, 4.3.9a), the root of *yantár* `מרסן` (§11.17); "extend, give"
  keeps `הושיט` (4.2.20d). **√*kr̥p*** `השתוקק` (4.1.14d, 4.2.18c; Geldner "verlangt", Renou "aspirèrent").
- **Splits by sense (each said at its line):** *jániman* "births" `לידות` (4.1.7b; Book 7 `דורות` kept for "generations",
  4.2.17b, 18b); *prásiti* "net" `רשת` (4.4.1a, c; Book 7 `מתקפה`, RV 10.34 `כבלי`); *kārá* `שיר־הניצחון` (4.1.14c;
  3.49.3c `התמודדות`); *paścā́* `אחר כך` (2.27.11b `לאחור`); *mūrdhán* of a man's head `קודקוד` (4.2.6b; `פסגה`);
  *páti* "husband" `בעל` (4.3.2b); *iṣṭí* "wish" `המבוקש` (4.4.7d; `חיפוש`); ā́ √*car* "attend upon" `טיפל` (4.4.9a);
  *dhíṣṇya* (above); √*śās* `הדריך` (4.2.12a, as *praśāstár* `כוהן־ההדרכה`; 7.1.20a `כוון`, Book 2 `ייסר`).
- **Uncertain words in italics:** 4.1.14c *paśváyantra*; 4.2.3a *vr̥dhasnú*; 4.2.7b *niśíṣan* (Zurich √*śās*; Geldner and
  Renou √*śā* "whet": `*מגרה*`); 4.2.8c *hemyā́vant*; 4.2.11d *díti* / *áditi*; 4.3.9d *jā́marya*; 4.4.1b *íbha*.
- **Names:** Māmateya `מָאמַטֵיָה` (4.4.13a, new); Āyu `אָיוּ` (4.2.12b, 18d), Pr̥śni `פְּרִשְׁנִי` (4.3.10d), Díti
  `דִּיטִי` (4.2.11d) as in Books 7, 2; Gotama `גּוֹטַמָה` (4.4.11b); the Urvaśīs `האוּרְוַשִׁיּוֹת` (4.2.18c, plural).
  Escape: `[היתר שם: אשוינים …]` at 4.2.5a (*aśvī́* "rich in horses"); `[היתר שער: טוב …]` at 4.3.4b (*svādhī́* = *su-ādhī́*).
- **The optative keeps `נא`, the 3rd-person imperative has none** (§11.45): 4.1.20d `יהיה`, 4.4.12d `ישמרו`;
  4.4.15a `בזרד נכבד נא` (cf. 7.14.2a without `נא`, before §11.45).

### Open decisions for the user
- 4.1.9a *mánuṣaḥ* accusative plural (Zurich: `את בני מָנוּ`) or genitive singular (Geldner, Renou: "kinsman of Manu").
- 4.1.11a *pastyā̀* "houses" (Book 7, Grassmann) or "streams" (Geldner, Elizarenkova, Renou: Agni's birth in the waters).
- 4.1.12d *janayanta*: "were born" (Zurich: not causative; Geldner, Renou) – kept; "begot (him)" is possible.
- 4.2.11d *díti* / *áditi* (gift / non-gift? bond / unbound?): the names kept, the line in italics.
- 4.3.3d *īḷé* 1st person (Zurich) or 3rd (Geldner, Renou).

### Progress log
- Drafted hymn by hymn (4.1, 4.2, 4.3, 4.4), each written to disk, `fill`-ed and `verify`-ed as soon as drafted (a scratch
  generator built each פירוק from the Zurich data and my per-word Hebrew); `tr` after each hymn, then fixes (4.1: 2a–3b
  the middle voice, 10d *satyám* predicative, 12d, 14c; 4.2: 1d, 7a, 11b, 12d, 17b, 18c).
- **Pass (a) fidelity:** 4.1.16a word order of the פירוק (*prathamám* / *nā́ma*); the gender of `אבן` in 4.1.15a–c;
  4.3.10a √*añj* `קישט` (never `משח`).
- **Pass (b) consistency:** a lexmap script over every lemma of the range against Books 7 / 2 / 3: *máh* `גדול` (4.2.20d),
  *dā́svant* `נותן` (4.2.7d), *dhāsí* `מקור־המזון` (4.3.9c), √*car* `נדד` (4.3.10c), √*kr̥p* one Hebrew (4.1.14d), `אֶל` /
  `אֵלֶּה` / `הָאֵלִים` vocalized where the verifier asked; the reserved strings (§7.4, `רקיע`, `שאול`) removed from notes.
- **Pass (c) Hebrew:** the four generated `translation-RV4.<n>.rtl.md` read through; vocalization and the order of
  parenthetical additions adjusted.
- `verify RV4.1-4 --strict`: no problems; `check_bible_quotes.py`: 0.

### The text on its own terms
- **Fire as the near god and Varuṇa as the far one** (4.1.2–5): Agni is asked to "turn" to his brother, to be "lowest"
  (nearest) to men, to beg down Varuṇa's anger and to loosen "all hatreds" from us – mercy, not forgiveness.
- **The three births of Agni** (4.1.7) and his birth "without feet, without head, hiding his two ends" in the lair of the
  bull (4.1.11) – fire before it has a shape.
- **The Aṅgiras myth as the model sacrifice** (4.1.13–18, 4.2.14–17, 4.3.11): "our fathers, the human ones" split the
  rock "with divine speech", "thought the first name of the cow" and the "thrice seven" names of the mother; darkness
  vanished, Dawn and the Sun rose. The worshippers want "to be born from the mother, from Dawn" as those seven
  (4.2.15) – every sacrifice repeats the first one.
- **The sacrifice as craft** (4.2.14, 19): "with feet, hands, bodies … like those who make a chariot"; "we have worked
  for you; we were good workers".
- **Fear of the witness** (4.3.5–8): the fire in the house sees everything and goes up to the gods; the poet asks how
  it will speak of him before each of them – a litany of eleven gods.
- **The paradoxes of *r̥tá*** (4.3.9–10): the raw (black) cow gives the cooked (white) milk; the male Agni gives milk –
  the Order is the law of such wonders.
- **The debt of others** (4.3.13): do not "pursue the debt of a crooked brother" – collective liability feared.
- **Fire as hunter and archer** (4.4.1–5): the net, the arrows, the "spies", the firebrands; the bows of the sorcerers
  unstrung; "kin and non-kin" alike.
- **Poetry as inheritance** (4.4.11): the power to "break with words" "went after me from the father, from Gotama" –
  the family of Vāmadeva names itself.
- **The guardians who do not sleep** (4.4.12–13) and the blind Māmateya kept from the stumbling-block.

### Key parallels
- 4.3.5b "how will you complain before Heaven? what is our guilt?" – [equivalent] 1 Sam 20:1 `מֶה עָשִׂיתִי מֶה עֲוֹנִי` …
  `לִפְנֵי אָבִיךָ`: the accused asks the intermediary what his guilt is before the superior.
- 4.4.13b the blind man and the stumbling-block – [equivalent] Lev 19:14 `וְלִפְנֵי עִוֵּר לֹא תִתֵּן מִכְשֹׁל`.
- 4.1.17d the Sun "seeing in mortals the straight and the crooked" (= 7.60.2d) – [equivalent] Prov 15:3.
- 4.1.17a darkness vanishing at the opening of the rock – [divergence] Gen 1:3 `יְהִי אוֹר` (light released by men's song,
  not created by a word); 4.1.13d – [divergence] the same.
- 4.1.10d *dyaúṣ pitā́* – [divergence] the Indo-European "Father Sky" (Ζεὺς πατήρ), absent from the Bible.
- 4.4.4d burning the enemy "like dry brushwood" – [equivalent] Obad 1:18; 4.3.2b the adorned bride – [equivalent] Isa 61:10.

### Proposals for the shared renderings
- **§5.9 *aditi* row:** `אֲדִיטִי` there, `אַדִיטִי` in §3.1 (the verified form, used here): align the §5.9 row to §3.1.
- **New recurring words** (for §5.9): √*nu* `הריע`; *dúrya* (f. pl.) `מגורים`; *nīḷá* `מרבץ`; *sadhanitvá* / *sadhanī́*
  `שותפות` / `שותף`; *ráṃhi* `החשה`; √*gr̥h* `התלונן`; *yātú* `קסם` (*yātujū́* `מונע־הקסם`); *bhramá* `מערבולת`; *ulkā́*
  `לפיד`; *ájra* `מישור`; *vrā́* `המון`.
- **√*yam*** "restrain" `ריסן` beside "extend" `הושיט` (one root, two senses, as Grassmann; *yantár* `מרסן`).
- **√*kr̥p*** `השתוקק` (Book 7.20.9b `התחנן` to move: `התחנן` is √*yā* 2's since §11.45).
- **Splits for the harmonization:** *jániman* `לידות` / `דורות`; *prásiti* `רשת` / `מתקפה` / `כבלי`; *kārá*
  `שיר־הניצחון` / `התמודדות`; √*śās* `הדריך` / `כוון` / `ייסר`; *pakvá* `בשל` / `אפוי`; *dhíṣṇya* `מוקדים` / `נערצים`.
- **One Hebrew for several lemmas (pre-existing, now met here):** `עליז` = *raṇvá*, *ghŕ̥ṣvi*, *súmakha*; `קילוס` =
  *śáṃsa* and *śastí* (one root); `השיג` = √*naś* 2 and √*aś* (one root); `מבהיק` (*citrá*) – *ścandrá* moved to `בהיר`
  (*candrá*, F17), against 3.31.15a.
- **Name:** Māmateya `מָאמַטֵיָה` (4.4.13a) – files only (no regex needed).

### Lessons for the guidelines
- **Run the reserved-word grep over notes and intros, not only the verifier over lines:** my first drafts had `רקיע`
  (in a "not `רקיע`" remark), the root חטא (in a "not 'sin'" remark) and King Saul's name `שאול` in a note, and a gloss
  `לשאול` – all invisible to `verify`. The coordinator's rule ("in lines, notes or intros") needs a script check.
- **Read the rank-3 translations for voice before fixing a refrain-like pattern:** 4.1.2–3's middle *vavr̥tsva* reads
  "turn yourself to Varuṇa" in three of five translations; my first draft followed the older "bring Varuṇa".

### Review (reviewer 1)
Independent fidelity review of RV 4.1–4.4 (290 pādas), each `>` line against the Zurich text and morphology (`data`),
with the פירוק; `lexmap` over the part against Books 7, 2, 3; `grep --all` for the six new Hebrew words; a script scan of
notes, intros and תרגומים bullets for §7.4 / reserved strings and "Jamison" (clean); every quoted rank-3 wording checked
against `tr` / `gra`. **8 `>` lines changed**, 8 פירוק segments, 3 quotations, 4 intros / head; `build RV4.1-4`,
`verify RV4.1-4 --strict` (no problems, 0 repeated-line differences), `check_bible_quotes.py` (0).

| Label | Before | After | Why |
|---|---|---|---|
| 4.1.16c, 4.3.11b | `הריעו` | `צעקו` | √*nu* "shout" is `צעק` in Books 7, 2, 3 (7.31.4b, 7.32.22a, 7.42.1c, 7.87.2a, 2.34.10c, 3.51.1b): a split, not a new word; `הריעו` is also 3.51.9b's √*mad* |
| 4.1.14d, 4.2.18c | `השתוקקו` | `התגעגעו` | `השתוקק` is √*kā*'s in Books 7, 2, 3 (7.27.1c, 2.31.7c, 3.3.3d, 3.3.10a, 3.5.2c, 3.9.2a, 3.62.5c): two lemmas in one Hebrew; `התגעגע` is free in the Vedic corpus |
| 4.3.1d | `עשו (אותו) הנה` | `עשו (אותו הנה)` | the preverb *ā́* is already `הנה` in 1a (tmesis): no second unbracketed `הנה` |
| 4.3.2d | `טוב־האחור` | `*טוב־האחור*` | *svapāka* hapax, "uncertain" in the note: italics (§6.8) |
| 4.4.4a | `כנגד (הם)` | `כנגד (האויב)` | Hebrew; as 3a |
| 4.4.9a | `יטפל` | `יטפל נא` | *caret* optative: the optative keeps `נא` (§11.45), as 4.1.19a, 4.3.12d, 15d |
| 4.1.8a; 4.2.9d; 4.2.18a, c; 4.4.3c, 5a, 5c, 13d | פירוק | – | the Hebrew in `("…")` matched to the line (*abhí*, *pári*, *áva*, *áha* `–`; *ná* glossed "לא"; *mártānām* `אל בני התמותה`; *yūthā́* `בעדרי`; *yáḥ* `מי`; *ádhi* + abl. `הרחק`) |
| all four files | `"…; …"` in 39 glosses | `"…, …"` | a `; ` inside a gloss split the פירוק segment, so `lexmap` lost those lemmas (√*kr̥p* among them) |
| 4.1.3 (Griffith), 4.1.4 (Griffith), 4.3.11a (Geldner) | wordings not in `tr` | the `tr` wordings ("swift as a wheel, like two car-steeds in rapid course"; "put far away from us the God's displeasure"; "gesprengt") | quote only from `tr` |
| intros 4.2, 4.3, 4.4; head | 4.2 "פתחו" (16d is subjunctive `יפתחו`); 4.3 title "איך תדבר אל וַרוּנָה?" and "כסוס מרוץ" (not in the lines); 4.4 "בחצים"; head `הסומה` | the lines' own words; `הסוֹמָה` | the intros say nothing the lines do not; §7.3 trap |
| 4.2.18c note | "במלך מת" | "במלך בן תמותה" | Purūravas is mortal, not dead |

**Rulings for the coordinator:**
- renderings §11.46 and §5.9 proposals: √*nu* `צעק` (not `הריע`), √*kr̥p* `התגעגע` (not `השתוקק`); 3.51.9b √*mad* `הריעו`
  stays an outlier of Book 3 (√*mad* `התבסם`).
- *dúrya* f. pl. `מגורים`: no collision in Books 7, 2, 3, but 7.1.11c renders the same noun `בבתים` (and `מגורים` is the
  Gāthās' *hušiti*); keep `מגורים` (`בית` is *dáma*, *duroṇá*, *gr̥há*, *pastyā̀*) or align 7.1.11c.
- *prásiti* `רשת` (no Rigveda collision; SVU's *jāla* is also `רשת`, the same sense); *nīḷá* `מרבץ`, √*yam* `ריסן`
  (= 3.38.3c, 7.66.10c `ריסנו`): no collisions.
- Left by sense, as recorded: √*ghuṣ* `האזין` (4.4.8a; 3.33.8b `ישמיעו`), ví √*yu* 2 `ייפרד` (4.2.9c; elsewhere `הסיר`),
  pári √*vr̥* 1 `תקיף` (4.2.9d; cf. `מוקפים`), 4.4.11a `(בדיבורי) הגדול` (Geldner's reading, kept).

## Parallels index
(generated at the end of the run)
