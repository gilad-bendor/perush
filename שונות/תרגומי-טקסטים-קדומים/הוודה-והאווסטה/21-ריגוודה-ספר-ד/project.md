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
  with a bot challenge since December 2026): parts 1–5a were drafted and reviewed without it; **from 2026-12-20 (range B)
  the Book IV PDF is on disk** (from the user's Google Drive, git-ignored: `../../sources/Jamison--Rigveda-commentary/IV-9-25-26.txt`),
  used from part 5c on and in the consistency pass. Never quote a rank-3 wording from memory.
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

- **State at the end of range A (2026-12-19 11:05 UTC; the run paused until range B, Mon 21 Dec 22:00 UTC):** parts 1–4
  drafted and reviewed (4.1–4.29); part 5 cut in three – 5a 4.30–4.32 drafted and reviewed, 5b 4.33 drafted (not yet
  reviewed), 5c 4.34–4.36 not begun. Next: review 4.33 (+ draft 4.34–4.36, review), parts 6 and 7 with their reviews,
  the consistency pass with Books 7, 2, 3, the open coordinator rulings in the reviews (√*nādh* / √*yā* 2, √*vadh*,
  *dúrya*, *sudhī́* / *svādhī́* …), the §3.1 names of 4.30–4.33, then the run's end (parallels index, shared files, report).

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

## RV4.5–4.15 (part 2: Vaiśvānara's riddle, the Agni hymns 4.6–4.13, the dawn gods, Sāhadevya's gift; translator 2, Round 10 run 1)

### Scope
RV 4.5–4.15, 347 pādas in eleven hymns: 4.5 (60; the Vaiśvānara riddle hymn), 4.6 (44), 4.7 (44), 4.8 (24), 4.9 (24),
4.10 (33; the rare short metre, stanza 5 of five pādas), 4.11 (24), 4.12 (24; the Varuṇa vocabulary and the Gaurī cow),
4.13 (20), 4.14 (20; 5 = 4.13.5), 4.15 (30; the *dānastuti* of Sāhadevya / Somaka). Eleven annotated files, eleven intros,
built (`build RV4.5-15`); `verify RV4.5-15 --strict`: no problems, 0 repeated-line differences; `check_bible_quotes.py` on all
my files: 0 problems.

### Sources consulted
The Zurich text and morphology (`data`); `freq RV4.5-15` and a script over every lemma of the range against the Hebrew of
Books 7, 2, 3 and part 1 (`lexmap`), and a second script inverting the map (one Hebrew string used for two lemmas);
`grep --all` for the new Hebrew words; Grassmann (`gra`) for the hapaxes (*upamít*, *rúp*, *ā́rupita*, *jábāru*, *réku*,
*maryā́dā*, *anirá*, *phalgvà*, *kr̥dhú*, *patiríp*, *sā́tu*, *atharī́*, *dhvasmán*, *sujūrṇí*, *duvasaná*, *arcí*,
*haskartár*, *áśrita*, *éman*, *kūcidarthín*, *óha*, *hr̥dispŕ̥ś*, *árūkṣita*, *prāvī́*, *upavaktár*); after each hymn `tr`
(Griffith, Grassmann, Geldner, Elizarenkova, Renou), quoted only as `tr` prints them. **Jamison not consulted** (not
reachable); no wording is attributed to him. The scratch generator of part 1 (compact draft + Zurich TSV → פירוק) was
reused, with a guard that turns `; ` inside a gloss into `, `.

### Decisions
- **4.5, the riddle:** *padá* `עקבה` throughout the hymn (3c, 5d, 8d, 9c, 10c, 12d), so the key word stays one word:
  "the hidden track of the cow" (3c), "this deep track" (5d), "the track of the bird" (8d = 3.5.5a, copied word for word:
  *rupáḥ* here, *ripáḥ* there – one word, `התלולית (?)`), "the track of the Order" (9c), "the highest track of the
  mother" (10c), "an empty track" (12d). 5d *ajanata* (Zurich 2pl) read as 3pl `הולידו (?)`; the note gives both readings
  of the "deep track" (Griffith, Grassmann: the place below; Geldner, Renou: the mysterious word). 7d (*ā́rupita*,
  *jábāru*) and 14b (*pratī́tya*) in italics. *prá* √*vac* `הכריז` (3d; *pravā́cya* `ראוי־להכרזה` 8a); *niṇík* `בלחישה`
  (`בחשאי` is *sasvár*'s); *āśás* `תקווה` (as *āśā́*, KU 1.8a; `ברכה` stays *āśís*'s); *maryā́dā* `ציון־הגבול`; *ā́sant*
  `אַיִן` (14d, as 10.129.1a); √*bhas* `לעס`; *upamít* `קורת־תמך` (`עמוד־תמך` is *skámbhana*'s).
- **Splits by sense, each said at its line:** *víṣuṇa* `המשתנה` (4.6.6b; `השונה` 7.21.5c); *bhārá* "burden" `משא` (4.5.6b;
  *bhára* `פשיטה`); *anirá* `חסר־לשד` (4.5.14a; *ánirā* `כפן`); *vásman* 1 "garment" `כסות` (4.13.4b; `קן` 2.31.1c);
  *mitró ná* `כמו רֵעַ` (4.6.7c, with `[היתר שם]`, renderings §3.2); √*vāj* "spur on" `מזרז (אל הפרס)` (4.7.11d; `תאב־פרס`);
  *sádam* `לעולם` under the prohibitive (4.12.5c; else `בכל עת`); 4.15.8c *dade* read as 1st person `קיבלתי` (Zurich 3rd;
  Geldner, Renou, Griffith 1st).
- **New recurring words:** *éman* `הילוך` (`נתיב` is *gātú*'s); *arcí* `שלהבת` (as *arcís*); *atharī́* `*להבה*`;
  *dhvasmán* `המאפילים`; *haskartár* `מעורר־השמחה` (`המשמח` is *mandrá*'s); *āródhana* `מדרגה` (4.7.8d, 4.8.2b, 4c);
  *ví* √*sā* `פרום` (4.11.2a; `התיר` is √*śrath*'s, 4.12.4d); √*sā* `קשר` (4.12.6b); *óha* `דורון`; *idā́* `כעת`; √*stan*
  `רעם`; *vépas* `רטט`; *gaviṣá* `מבקש־פרות`; *paśupā́* `שומר־הבהמות`; *tigmájambha* `חד־הלסתות` (4.5.4a, 4.15.5c);
  *tigmábhr̥ṣṭi* `חד־החוד`; *triviṣṭí* `שלוש פעמים` (4.6.4d, 4.15.2a); *upavaktár* `המעודד`; *prāvī́* `הקשוב`;
  *gaurī́* `הפרה־הפראית`; *vā́japati* `אדון־הפרס`; *dīrghā́yus* `ארוך־חיים`; *skambhá* `עמוד־התמך` (one root with
  *skámbhana*); *ánāyata* / *ánibaddha* `לא מוחזק` / `לא קשור`; *ánavasyant* `שאינם חדלים`; *madhupéya* `שתיית־הדבש`.
- **Verbs:** √*budh* transitive `עורר` (4.15.7a; `העיר` is √*gr̥*'s, §11.16); *prá* √*tr̥̄* `העביר קדימה` / passive
  `יוארכו` (4.6.1d, 4.12.6d); *ví* √*pr̥c* `הפריד` (4.13.3a); *ví* √*hr̥* `מתח`; *áva* √*vyā* `פשט`; *úd* √*r̥* `קם`.
- **The Varuṇa vocabulary of 4.12.4–6** as Book 7: *ā́gas* `אשמה`, *ánāga* `חסר־אשמה`, *énas* `עוון`, *ví* √*śrath* `התיר`,
  √*muc* `שחרר`, *ácitti* `חוסר־הבחנה`, *áṃhas* `מצוקה`; no §7.4 word in lines, notes or intros (a script scan).
- **Repeated lines copied:** 4.5.2d (3.1.12d, first word changed), 4.5.8d (= 3.5.5a), 4.6.3b (= 3.19.2c), 4.6.5b
  (= 7.7.4d), 4.13.2a (= 7.72.4c), 4.14.5 (= 4.13.5, first copy here), 4.14.2a (4.13.2a with *ketú*).
- **Names:** Apnavāna `אַפְּנַוָאנָה` (4.7.1c, new); the Bhṛgus `בני בְּרִגוּ` (Books 7, 2), *bhŕ̥gavāṇa* `הבְּרִגִּי`;
  Sṛñjaya `סְרִנְגַ'יָה`, Daivavāta `בן דֵּוַוָאטָה`, Sāhadevya `סָאהַדֵוְיָה`, Somaka `סוֹמַקָה` (§3.1; 4.15.9c with
  `[היתר שם: סומה …]`, the Soma regex catches *sómakaḥ*); Pr̥śni `פְּרִשְׁנִי` (as part 1); Aṅgiras as Agni's epithet
  (4.9.7b). Escapes: `[היתר שער: הזרע – sahásraretas]` (4.5.3b), `[היתר שער: הטוב – vásu]` (4.8.2a), `[היתר שער: הוסו]`
  (4.12.6a).

### Open decisions for the user
- 4.5.5d: "this deep track" – the place below (Griffith, Grassmann) or the riddle's mysterious word (Geldner, Renou)?
- 4.5.9d *viveda*: Agni "knows" (Zurich 3sg) or the poet "I found" (Geldner, Renou)?
- 4.5.11b *āśás* `תקווה` ("trusting in you") vs Grassmann's "at your command".
- 4.6.8a *saṃvásānāḥ*: Zurich √*vas* 2 "wear" against the translators' "dwelling together" (followed).
- 4.11.4b *abhiṣṭikŕ̥t* `עושה־החסות` (Grassmann's *abhíṣṭi* "help") vs Geldner / Renou "who makes superiority".

### Progress log
- Drafted hymn by hymn, each file written, `fill`-ed and `verify`-ed as soon as drafted; `tr` after each hymn, then fixes
  (4.5: 6a, 9d, 11b notes; 4.6: 6d *dhvasmán*; 4.7: 9c singular "the mother", 11a–b the wind as messenger, 11d; 4.11: 2b, 4b).
- **Pass (a) fidelity:** 4.7.9a token order in the פירוק (*éma* / *rúśataḥ*); 4.15.5a *ásya* "of this"; 4.8.5a *té*.
- **Pass (b) consistency:** the two scripts: √*sac* `התלווה` (4.5.9b), *sácā* `בנוכחות` (4.5.10a), *sádam* `בכל עת`
  (4.7.7d), √*budh* `עורר` (4.15.7a), *ā́rupita* / *jábāru* away from √*ruj* / √*raghuy*, *éman* away from *gātú*, *óha* away
  from *nissidh*, *prá* √*sah* `גובר` (4.12.1c; `מכריע` is *tarutra*'s); `אַל`, `הָאֵל`, `אֵלֶּה`, `אֶל` vocalized where
  `verify` asked; the reserved strings removed from two notes and one intro (4.5.5c, 4.12).
- **Pass (c) Hebrew:** the eleven `translation-RV4.<n>.rtl.md` read through; 4.6.11d `קדים` (a typo `הקדים`), 4.8.5a.
- `verify RV4.5-15 --strict`: no problems; `check_bible_quotes.py`: 0.

### The text on its own terms
- **Knowledge as a track** (4.5.3, 8–10): the poet's insight is "like the hidden track of the cow"; the secret is spoken
  "in a whisper"; the words of the rivals are "sapless, meagre" and "go to the non-existent" (14). The riddle hymn is a
  contest of poets with a god as the source of the answer (3d "Agni proclaimed the insight to me").
- **The violators of the law** (4.5.4–5): those who break "the domains of Varuṇa and Mitra" are like brotherless women
  and wives who deceive their husbands; Agni will "chew" them. A social picture of disorder.
- **The fire's daily birth** (4.6.8, 4.7.9): "twice five sisters" (the fingers) beget him; the mother "who was not
  impregnated receives the embryo", and "as soon as born you are a messenger" – the two wonders of fire.
- **Agni in every priest's seat** (4.9.3–4): Hotṛ, Potṛ, leader of the wives, master of the house, Brahman – the fire is
  the whole priesthood.
- **"From you"** (4.11.3–4): poetic powers, insights, hymns, wealth, the racehorse – every gift flows from the fire.
- **Guilt as a knot** (4.12.4–6): guilt done "without discernment", "among men"; Agni loosens the debts "in every
  direction", as the gods once released the wild cow "bound by the foot". Fault is a bond that the god unties.
- **The sun's riddle** (4.13.5 = 4.14.5): "not held, not bound – how does he not fall?" "By what self-power does he go?
  Who has seen?" – the answer: he is himself "the prop of heaven".
- **Darkness folded like a hide** (4.13.4): the sun's rays "set the darkness down like a hide into the waters".
- **The poet's payment** (4.15.7–10): the young prince woke the poet with two bay horses; "I rose like one called"; the
  hymn ends in a wish for the patron's long life – the *dānastuti*, the Vedic poet's receipt.

### Key parallels
- 4.12.4b guilt incurred "without discernment" – [equivalent] Lev 4:13 `יִשְׁגּוּ וְנֶעְלַם דָּבָר מֵעֵינֵי הַקָּהָל` …
  `וְאָשֵׁמוּ`: liability for unknowing fault, a shared motif of cultures that never met; in the Veda the fault is a knot
  that Agni unties.
- 4.13.5 the sun hanging unsupported – [equivalent] Job 26:7 `תֹּלֶה אֶרֶץ עַל-בְּלִימָה`: in Job God hangs the earth;
  here the question stays open ("who has seen?").
- 4.14.2c the sun "filled heaven and earth" – [equivalent] Jer 23:24 `אֶת הַשָּׁמַיִם וְאֶת הָאָרֶץ אֲנִי מָלֵא`: God's
  presence there, the sun's light here.

### Proposals for the shared renderings
- **§5.9 rows:** *padá* `עקבה` (the riddle hymns, as 3.5.5a, 6c); *triviṣṭí* `שלוש פעמים`; *āródhana* `מדרגה`;
  *dīrghā́yus* `ארוך־חיים`; *tigmájambha* `חד־הלסתות`.
- **New recurring words** (list above): *éman* `הילוך`, *arcí* `שלהבת`, *haskartár* `מעורר־השמחה`, *ví* √*sā* `פרום` /
  √*sā* `קשר`, *idā́* `כעת`, √*stan* `רעם`, *vépas* `רטט`, *óha* `דורון`, *upavaktár* `המעודד`, *prāvī́* `הקשוב`, √*budh*
  transitive `עורר`.
- **Names (files only):** Apnavāna `אַפְּנַוָאנָה`, *bhŕ̥gavāṇa* `הבְּרִגִּי`. The §3.1 Soma regex ` som(?!a )` catches
  *sómaka* (4.15.9c): exclude ` somak` from it, as Somaka has its own row.
- **For the harmonization:** *jábāru* / √*raghuy* and *ā́rupita* / √*ruj* were near collisions (resolved); *kṣatríya* (n.)
  `שלטון` beside *kṣatrá* `שלטון` (one word, two stems); *yajatá* / *yájatra* / *yajñíya* all `ראוי לזבח` (pre-existing);
  *gnā́* and *yóṣan* `נשים` (pre-existing); *pāpá* `רָעִים` vocalized against `רֵעַ` (*mitrá*).

### Lessons for the guidelines
- **A reserved-word scan of notes must not use bare substrings:** `חרון` matches every `האחרון` – the check needs word
  boundaries (`\bחרון`), or it buries the two real hits (a remark and an intro sentence naming the reserved words) under false ones.
- **Check the inverse map too:** `lexmap` warns when one lemma has two Hebrew words, but not when a new Hebrew word is
  already another lemma's; inverting the map (Hebrew → lemmas) found six collisions in this part (`נתיב`, `העיר`,
  `מכריע`, `ממהר`, `שבור`, `תשורות`) that the forward check could not see.
- **Grammatical person in the perfect middle** (*dade*, 4.15.8c; *viveda*, 4.5.9d): Zurich's 3sg can be 1sg; read the
  context and the rank-3 translations before following it.

### Review (reviewer 2)
Independent fidelity review of RV 4.5–4.15 (347 pādas), each `>` line against the Zurich text and morphology (`data`) and
the פירוק; `lexmap` both ways (lemma → Hebrew against Books 7, 2, 3; Hebrew → lemmas over the Rigveda files); a scan of
notes, intros and תרגומים bullets for the §7.4 / reserved words (word-bounded; clean – the only hits were `האחרון`,
`מחלק`, `לשאול` "to ask"); every rank-3 wording checked by script against `tr` / `gra`; 4.13.5 = 4.14.5 diffed (identical).
**7 `>` lines changed**, 2 more פירוק segments, 4 quotations, notes in 4.5 / 4.6 / 4.10 / 4.12, two intros and two
headers; `build RV4.5-15`, `verify RV4.5-15 --strict` (no problems, 0 repeated-line differences), `check_bible_quotes.py` (0).
Jamison not consulted.

| Label | Before | After | Why |
|---|---|---|---|
| 4.5.6a | `*הקטן*` | `כמה (קטן אני)!` | *kíyant* is `כמה` (2.30.1d): a split; the "small" is the interpretation (Geldner, Renou "who am I"), now in `( )` |
| 4.5.7d | `*הנחפז*` | `*המתרוצץ*` | *jábāru* collided with *bhúrṇi* `הנחפז` (7.86.7b, 3.3.5d); `הממהר` is *raghuyánt* (9d) |
| 4.6.3a | `*לוהטת*` | `*מלובנת*` | *sujūrṇí* collided with √*tap* `לוהט`; Grassmann "sehr erhitzt" |
| 4.6.6b | `המשתנה` | `השונה` | *víṣuṇa* is `השונה` in 7.21.5c, 3.54.8d; Grassmann's own sense is "in seinen Erscheinungen wechselnd" – no different sense here; the note's Geldner "unstet" is not in `tr` |
| 4.9.6a | `רדוף` | `אתה רודף` | *véṣi* is indicative (as 5a `אתה רודף`), not an imperative |
| 4.10.1d | `נצליח נא … בדורונות` | `נגשים נא … בְּשַׁי` | √*r̥dh* is `הגשים` in Books 7, 2, 3 (2.28.5b the same form *r̥dhyā́ma*); *óha* `דורון` collided with *deṣṇá* (Book 7) |
| 4.12.4a | `אם אף (דבר) אשר לך` | `כי אף (דבר) אשר לך` | `אם` is not in the source and *hí* was unrendered; header and intro paraphrase ("אם") aligned |
| 4.7.9d, 4.11.6d | *cit* `("אף")` | `("–")` | the line has no `אף` |
| 4.5.5d note | Renou "le séjour profond" | Grassmann "jene tiefe Stätte" | Renou has "ce mot mystérieux" (as the תרגומים bullet says) |
| 4.6.8c, 4.11.2b notes | "Pfeil (?)", "להבה"; Renou "(tel) un chenal …" | "dem Zahn des Pfeils (?)", "den Flammenzahn"; "un chenal, grâce au tremblement-poétique" | quote only as `tr` prints |
| 4.5 notes 1b, 1d (footnote), 3b, 6d, 10c, 11b, 14d | "the light that 1d props", "the sun's light", "who impregnates the world", flat identifications | the line's own words; "perhaps", "probably" | the riddle: no claim the lines do not make |
| intro 4.5; 4.12 | "they begot the deep track" (no `?`), "the small one", "carries the song he received", Agni "thought them"; 4.12 "יגבר", "ישגשג" | the lines' wording, with `(?)`; `יתעלה`, `משגשג` | the intros say nothing the lines do not |

**Splits kept** (the source's sense differs, said at the line): *bhārá* `משא` (≠ *bhára*); *anirá* `חסר־לשד` (≠ *ánirā*);
*vásman* 1 `כסות` (≠ "nest"); *mitró ná* `כמו רֵעַ`; √*vāj* "spur on" `מזרז`; *prá* √*tr̥̄* `העביר קדימה` / `יוארכו`;
*ā́* √*dā* mid. `קיבלתי` and √*dhā* mid. + *gárbha* `מקבלת` (receive, conceive); *ví* √*pr̥c* `הפריד` (≠ *sám* √*pr̥c*
`מזג`); *ví* √*vac* `הסבר`; *cétana* n. `ההבחנה` (Books 2, 3 `המודע` are the adjective). **4.15.8c *dade***: kept as 1st
person `קיבלתי` – all five `tr` translators take it so, and 7a–c are 1st person; the perfect middle 1sg = 3sg.

**Rulings for the coordinator:**
- *sádam* `לעולם` under *mā́* (4.12.5c): kept as recorded (the negated "always" = "never"), but `לעולם` is also *nú* in
  7.32.5b, 7.56.15d; alternatively `בכל עת` everywhere.
- *triviṣṭí* `שלוש פעמים` (4.6.4d, 4.15.2a) shares its Hebrew with *trís* (Book 7, 17×). Grassmann gives the same sense
  ("dreimal"); `הקפה` is *páriṣṭi* (7.19.7a), `סיבוב` the KSU's *āvŕ̥t*, `סבבים` *trivártu* (7.101.2d) – left as is; the
  translator's §5.9 proposal should note the synonym or choose another word.
- Pre-existing collisions met here, not changed: `התר` (√*śrath*, √*muc*, √*sā*), `השחורה` (*ásita*, *kr̥ṣṇá*), `גרזן`
  (*paraśú*, *svádhiti*, *kuliśa*), `נשים` / `הנשים` (*yóṣan*, *gnā́*, *nā́rī*), `בעל־העוז` (four *sahas-* stems),
  `ראה` (√*dr̥ś*, Book 3's √*spaś*); *uttāná* `פשוק` (4.13.5b, with Books 2, 3) where the translators say "upside down".

## RV4.16–4.20 (part 3: the first Indra hymns – Kutsa and Śuṣṇa, Indra's birth, the waters released; translator 3, Round 10 run 1)

### Scope
RV 4.16–4.20, 305 pādas: 4.16 (84; Indra invited to the pressing, Kutsa and Śuṣṇa 9–13, Vāmadeva named 18a, the first
F16 at 21), 4.17 (81; stanza 15 is a single pāda in the Zurich text; "how much does Indra care for his mother?" 12),
4.18 (52; the dialogue of Indra's birth), 4.19 (44; the serpent and the released waters, the three small miracles of 9),
4.20 (44; the invitation, the gambler, the young man). Five annotated files, five intros, built (`build RV4.16-20`);
`verify RV4.16-20 --strict`: no problems, 0 repeated-line differences; `check_bible_quotes.py` on all my files: 0.

### Sources consulted
The Zurich text and morphology (`data`); `freq`/`lexmap` over every lemma of the range (a script printing each lemma's
Hebrew in Books 7, 2, 3 and parts 1–2), the inverse map (Hebrew → lemmas) and a split check (my Hebrew against the other
books' for the same lemma), both rerun after each hymn; `grep --all` for every new word; Grassmann (`gra`) for *r̥jrá*,
*muhuká*, *gádhya*, *jívri*; after each hymn `tr` (Griffith, Grassmann, Geldner, Elizarenkova; no Renou layer for these
hymns), quoted only as `tr` prints them. **Jamison not consulted** (not reachable); no wording attributed to him. The
part-2 scratch generator was reused (compact draft + Zurich TSV → פירוק), with a meaning cache that the draft overrides.

### Decisions
- **F16, the Vāmadeva Indra closing stanza (4.16.21; copied character for character at 4.17.21, 4.19.11, 4.20.11):**
  `עתה משובח, אינדרה, עתה מהולל,` / `רענון למהלל, כנהרות, הַגְאֵה נא;` / `נעשה לך, בעל־הצהבהבים, נוסח חדש;` / `בהגות
  נהיה נא רוכבי־מרכבה, זוכי־תמיד.` – pāda a is the §5.9 draft; *íṣ* `רענון` (Book 7); *pīpeḥ* is a perfect injunctive
  with causative sense ("make swell") – `הַגְאֵה` as 3.15.6a (√*pī* causative), with `נא` because the injunctive is a wish
  here (Geldner "mögest du … anschwellen lassen", Elizarenkova "Пусть сделаешь"); *ákāri* aorist passive `נעשה`; *rathī́*
  pl. `רוכבי־מרכבה`, *sadāsā́* pl. `זוכי־תמיד` (7.39.6c). The name is unvocalized in every copy (vocalized earlier in each
  hymn). 4.16.6d copies 4.1.15d; 4.16.5b copies 3.54.15b; 4.19.2c copies 3.32.11a (with its F2 escape: 2nd person); 4.19.8b
  copies 4.18.7d (first copy here; 4.18.7d's punctuation was settled before the copy).
- **4.18, the birth dialogue:** the speakers are marked by `## ` headings (as Book 3's 3.33: "האם", "אִינְדְּרָה, ברחם",
  "המספר", "שאלה אל אִינְדְּרָה", and for 13 the line's own words) and by quotation marks around each speech (1, 2, 3b,
  6–9, 11b, 11d) – no speaker word added in the lines. The mother is unnamed in the hymn: Aditi only in the header note.
  Body words literal: *pārśvá* `מן הצד` (`צֵלָע` is reserved), *āntrá* `מעי`, *śván* `הכלב`, *hánu* `שתי הלסתות`, *gr̥ṣṭí*
  `המבכירה` (the cow that has calved once; `עגלה` is the dossier's *vatsá*), *árīḷha* `שלא לוקק`, *vidhávā* `אלמנה`,
  *pādagŕ̥hya* `בתופסך ברגל`. 13 is "I" without a name: the note gives both readings (Indra – Geldner; the poet –
  the Indian tradition, Manu 10.106). 3b *ná ná ánu gāni* kept as a double negative `לא לא־אלך אחרי (?)`. 1c *janiṣīṣṭa*
  precative `ייוולד נא`; 8c *mamr̥ḍyuḥ* perfect optative `ירחמו נא`; 6c *pr̥cha* rendered 2sg (Zurich: pl.).
- **Kutsa (4.16.9–13):** the line keeps Geldner's speech reading open (no quotation marks: the speaker is unclear);
  *sárūpa* `שווי־צורה`, the woman *r̥tacít* `מבחינת־הסדר`, *kutsyéna* `בשל קוּטְסָה` (the name row needs `קוטסה`),
  *sū́raś cakrám* `גלגל האור` (*svàr* `האור`, §5.5), *todá* `מַלְמָד` (an ox-goad; `דרבן` is √*cud*'s).
- **Vr̥tra and the serpent:** the name `וְרִטְרָה` where the hymn tells the myth (4.16.7a, 4.17.1c, 3c, 8c, 4.18.7d,
  11c, 4.19.8b); *vr̥trā́* pl. `מחסומים` with `[היתר שם]` (4.17.19a); *vr̥trahátya* `הריגת־וְרִטְרָה`; *áhi* `נחש`
  (gate-licensed: 4.17.1d, 7d, 4.19.2c, 3d, 9c); the pun *vr̥trám vavrivā́ṃsam* `את וְרִטְרָה, שחסם` (√*vr̥* 1 `חסם`, §11.45).
- **New recurring words (grepped, no collision):** *áva √sā* "unharness" `פרוק`; *jívri* `זקן`; *muhuká* `הבזק`
  (`רגע` is *muhūrta*'s, `התפרץ` √*r̥ghāy*'s); *r̥jrá* `ערמוני` (`אדמדם` is *aruṣá*'s); *śaśamāná* √*śam* `עמל`
  (= *śámī*); *vŕ̥t* `פלוגה`; *śāká* `תומך`; *sambhará* `מקבץ`; *samóha* `גוש`; *rāśí* `ערימה`; *vibhañjanú* `מנתץ`;
  √*iṣ* 1 "send" `מניף` (`הטיל` is √*as*'s); √*ven* `ערג`; √*kruś* `צווח`; √*kṣī* `השחית`; *ā́dartar* `המבקיע`; *vartár*
  `חוסם`; *apavartár* `הפותח`; *abhinetár* `המנהיג אל`; *śvaghnín* `מנצח־בקוביות` (`מהמר` is *kitavá*'s); *sŕ̥ṇya* `קוצר`;
  *sīrā́* `תעלה`; *vamrī́* `נמלה`; *nabhanū́* `מעיין`; *ukhachíd* `*שובר־הסיר*` (`קדרה` is *carú*'s); *āsā́t* `מקרבה`;
  *saṃgá* `מפגש`; *turváṇi* `העובר על` (√*tr̥̄*); *aparván* `במקום שאין בו פרק`; *párvan* `פרק`; *bhū́man* `אזור`
  (Book 7; `אדמה` is gated for *bhū́mi*).
- **Aligned with the earlier books after the split check:** *javás* `מרוצה` (4.17.3d), *caná* `אף לא` (4.18.8a–9a),
  *aryá* voc. `אָרְיָה` (4.16.17c, as 7.86.7c; Grassmann "treugesinnter" in the note), *úd √sthā* `קם` (7.16.3a, 2.15.7b),
  *sutaraṇá* `קלים לעבור` (= *sutára* 7.97.8d), *dátra* `שי` (Book 3).
- **Splits kept by sense (said at the line):** *áma* `אימה` (7.34.19b `הסתערויות` collides with *sámr̥ti*; part 1 *ámavant*
  `בעל־האימה`); *amuyā́* `באופן ההוא`; *pūrvyám* adverb `קודם לכן`; *úttara* comparative `הגבוה יותר`; *carátha* `לנדוד`
  (√*car* `נדד`); *ádhi √i* `התחשב ב־`; *ní √r̥* `צנח` (√*r̥* `נע`); *ánu √man* `הסכים ל־`; √*gr̥̄* 2 "swallow" `בלע`
  (`lexmap` folds it with √*gr̥̄* 1 `הילל`); *ví √rī* "sever" `ביתר` (4.19.3d; Geldner "zertrennt") against √*rī* `הזרים`.
- **Mood:** the 3rd-person imperative without `נא` (4.16.1a–b, 4.20.2a); optatives, the precative and the 1st-person
  subjunctive with `נא` (4.16.16a, 18d, 19d; 4.17.9d; 4.18.1c, 8c; 4.20.3d, 10d); injunctives by context (narrative past;
  a wish in 4.16.9a, 9c, 10b, 18a–b; a prohibitive after *mā́*: 4.18.1d, 4.20.10a).

### Open decisions for the user
- 4.18.13 – who cooked the dog's entrails: Indra (Geldner) or the poet (the tradition)? The line says only "I".
- 4.16.10c *své yónau* – "in your own womb (seat)" (the two heroes) or "in her own lap" (Geldner)? Kept `ברחם שלכם`.
- 4.17.14c – Zurich √*hr̥̄* "be angry" (`הזועף`, kept) or √*hvr̥* "lead astray" (Geldner, Grassmann)? The line is in italics.
- 4.18.8–9 *mámat* – "for my sake" (Geldner, kept) or "now" (Grassmann)?
- 4.19.5a *dadruḥ* – √*drā* "ran" (Zurich, Grassmann; kept) or "opened" (Geldner)?

### Progress log
- Drafted hymn by hymn (4.16 → 4.20), each file written, `fill`-ed and `verify`-ed when drafted. For 4.16 `tr` was read
  after the first draft (fixes: 3, 4a–b, 8b, 9, 11, 12); for 4.17–4.20 my reading of the transliteration was made
  first, but `tr` was read before the draft was written to disk (an honest deviation from "after drafting"; the readings
  taken from it are attributed at the lines: 4.17.4a, 12a; 4.18.3b, 4a, 8–9; 4.19.3d, 5a; 4.20.3c).
- **Pass (a) fidelity:** a script listed every line with an optative, imperative, subjunctive or precative against its
  `נא`: all as the rules require; token counts checked for every פירוק.
- **Pass (b) consistency:** the inverse map after each hymn (*muhuká* moved off `התפרצות`, then `רגע`; *r̥jrá* off
  `אדמדם`; *aryá* off `נאמן`; *samóha* off `ערימה` / `צבירה`; √*ven*, *gr̥ṣṭí*, *ukhachíd*, *sīrā́* off taken words); the
  split check (above); the four F16 copies diffed by `verify` (identical); the §7.4 / reserved-word scan of notes and
  intros (word-bounded; one gloss `לשאול` "to ask" replaced).
- **Pass (c) Hebrew:** the five generated `translation-RV4.<n>.rtl.md` read through; 4.18.7d punctuation, 4.16.17b.
- `verify RV4.16-20 --strict`: no problems; `check_bible_quotes.py`: 0.

### The text on its own terms
- **The god invited as a traveller** (4.16.1–2, 4.20.1–2): unharness "as at the end of the road", the evening halt
  (*abhipitvá*) – the sacrifice as the inn where the god spends the night.
- **Light found by song** (4.16.3–4, 6, 8): the seven singers, the rock split "with words", Saramā on the cows' track;
  the Aṅgiras myth again as the model of every sacrifice.
- **Two heroes alike in form** (4.16.10–12): Indra and Kutsa ride one chariot; "the woman who discerns the truth" must
  tell them apart; Indra tears off the sun's wheel – the sun stopped in battle.
- **A birth against nature** (4.18.1–5): the foetus refuses "the ancient path by which all the gods were born" and
  comes out "from the side"; a thousand months in the womb; the mother hides him "as a disgrace"; he rises by himself,
  dressed, and fills both worlds.
- **Indra and his parents** (4.17.12, 4.18.12): "how much does Indra care for his mother, for the father who begot
  him?" – and the answer of 4.18: he made his mother a widow, seizing his father by the foot. The god of force owes
  nothing to his begetters.
- **The god abandoned** (4.18.11, 4.19.2): "those gods abandon you, my son"; "the gods let themselves down like old
  men" – Indra alone kills Vr̥tra, with Viṣṇu striding wide.
- **The bottom of need** (4.18.13): "in distress I cooked a dog's entrails; I found no one among the gods to have
  mercy"; then the falcon brought the honey (soma). Impurity and want end with the drink.
- **The waters as women and cows** (4.17.3d, 4.19.5–8): the waters "whose bull is slain"; the unmarried girls made
  fertile, the barren cows milked; the rivers made easy to cross for Turvīti and Vayya.
- **Small miracles** (4.19.9): the son of an unmarried girl, gnawed by ants, brought from his hiding-place; the blind
  man who sees when he grasps the snake; the "pot-breaker" whose joints come together.
- **Poetry as contest and craft** (4.16.20, 4.20.3, 5): the hymn built "as the Bhr̥gus a chariot"; the sacrifice as a
  gamble won "like a winning dicer"; the poet calls the god "like a young man thinking of a girl".

### Key parallels
- 4.18.2b birth "from the side" – [divergence] Gen 2:21 `וַיִּקַּח אַחַת מִצַּלְעֹתָיו` (the woman from the man's side) and
  Gen 38:29 `מַה פָּרַצְתָּ עָלֶיךָ פָּרֶץ` (a child breaking out out of turn): the irregular birth of the extraordinary.
- 4.18.13a the dog's entrails cooked in want – [equivalent] 2 Kgs 6:25 `עַד הֱיוֹת רֹאשׁ חֲמוֹר בִּשְׁמֹנִים כֶּסֶף`.
- 4.18.13b no merciful one among the gods – [equivalent] Isa 63:5 `וְאַבִּיט וְאֵין עֹזֵר`.
- 4.16.13d the forts worn out "as old age a cloak" – [equivalent] Ps 102:27, Isa 50:9 `כַּבֶּגֶד יִבְלוּ`.
- 4.19.7d the barren cows milked – [equivalent] Ps 113:9 `מוֹשִׁיבִי עֲקֶרֶת הַבַּיִת`.

### Proposals for the shared renderings
- **§8, F16 (fixed here; add to §8):**

| F | Source (folded regex) | Hebrew (regex on the unvocalized line) | Lines |
|---|---|---|---|
| F16 | `nu stuta indra nu grnanah` | `עתה משובח אינדרה עתה מהולל` | RV 4.16.21a, 17.21a, 19.11a, 20.11a, 21.11a, 22.11a, 23.11a, 24.11a (the Vāmadeva Indra closing stanza, pāda a) |
| F16b | `isam jaritre nadyo na pipeh` | `רענון למהלל כנהרות הגאה נא` | pāda b |
| F16c | `akari te harivo brahma navyam` | `נעשה לך בעל־הצהבהבים נוסח חדש` | pāda c |
| F16d | `dhiya syama rathyah sadasah` | `בהגות נהיה נא רוכבי־מרכבה זוכי־תמיד` | pāda d; also RV 4.56.4d |

- **§5.9 F16 row:** replace "(b–d: translator 3)" by the four lines above; the row's √*pī* note: the perfect injunctive
  *pīpeḥ* as a causative wish, `הַגְאֵה נא` (3.15.6a `הַגְאֵה`).
- **New recurring words** (list in Decisions): *áva √sā* `פרוק`, *muhuká* `הבזק`, *r̥jrá* `ערמוני`, *vŕ̥t* `פלוגה`,
  *śāká* `תומך`, *sīrā́* `תעלה`, *śvaghnín* `מנצח־בקוביות`, √*ven* `ערג`, √*kruś* `צווח`, √*kṣī* `השחית`, the agent
  nouns of √*vr̥* / √*dr̥* / √*nī* (`חוסם`, `הפותח`, `המבקיע`, `המנהיג אל`).
- **Names (files only, no row needed):** Uśanā `אוּשַׁנָא` (4.16.2c), Ṛjiśvan `רִגִ'ישְׁוַן` and *vaidathiná*
  `בן־וִידַתְהִין` (4.16.13b), Mṛgaya `מְרִגַיָה` (4.16.13a), Kuyava `קוּיַוָה` and Pipru `פִּיפְּרוּ` (as Books 7, 2),
  Saramā `סַרַמָא` (Book 3), Etaśa `אֵטַשָׁה` (Book 7), Kuṣavā `כֻּשַׁוָא` (4.18.8b), Turvīti `טוּרְוִיטִי` and Vayya
  `וַיְּיָה` (as 2.13.12b), Vyaṃsa as *vyàṃsa* `פרוש־הכתפיים` (the dossier's word, 4.18.9a).
- **For the coordinator / harmonization:** *dátra* `שי` (Book 3) now meets *óha* `שַׁי` (reviewer 2's 4.10.1d) – one
  Hebrew for two lemmas; *jániman* `לידה` (4.17.2a, a birth) beside Book 7's `דורות`; *girí* / *párvata* both `הר`
  (§5.2, noted); *māyā́vant* `בעל־התחבולות` = *māyín*'s (two stems, one sense); *jarimán* `זקנה` = *jarás* / *jaraṇā́*;
  *hánu* `לסת` beside part 2's *tigmájambha* `חד־הלסתות`.

### Lessons for the guidelines
- **Run the split check (my Hebrew vs the other books' for the same lemma) as well as the inverse map:** the inverse map
  finds a new word that is already another lemma's; only the split check found *javás* (`מרוצה` elsewhere) and *caná*
  (`אף … לא`), where I had used a fresh word for an already-fixed lemma.
- **Zurich's person and number need a look on short imperatives and perfects:** *pr̥cha* (4.18.6c) is tagged plural,
  *suṣuma* (4.16.1c) singular – both said in the פירוק.

### Review (reviewer 3)
Independent fidelity review of RV 4.16–4.20 (305 pādas), each `>` line against the Zurich text and morphology (`data`)
and its פירוק, by script both ways (every פירוק Hebrew found in its line; every line word covered by the פירוק or by
`( )`) and by reading; `lexmap` both ways (part 3's lemmas against Books 7, 2, 3; √*gr̥̄* 1 / 2 folded, as recorded); the
four F16 copies and their פירוק diffed; a word-bounded scan of notes, intros and תרגומים bullets for §7.4 / reserved
words and "Jamison" (hits: `צלע` in two glosses and a note – fixed; Jamison only in the "not consulted" header); every
rank-3 wording checked by script against `tr` / `gra`. 4.18 read word by word: every speaker heading and quotation mark
matches the person and number of the source (1st sg. 2a–d, 3b, 7c "my son", 8–9 *mámat*; 2nd sg. 6c, 9d, 11d, 12; 1st sg.
without a name in 13), no speaker word in the lines. **6 `>` lines changed** (one in part 2), 9 more פירוק segments, 5
notes, 1 intro; `build RV4.10`, `build RV4.16-20`, `verify RV4.1-20 --strict` (no problems, 0 repeated-line
differences), `check_bible_quotes.py` (0). Jamison not consulted.

| Label | Before | After | Why |
|---|---|---|---|
| 4.10.1d (part 2) | `בְּשַׁי` | `בתרומות` | *óha* collided with *dátra* `שי` (Book 3, kept); *óha* "Darbringung, Gabe" (Grassmann), instr. pl.: `תרומה` is free in the Vedic and Avestan corpus (`grep --all`: only Gilgameš's "תרומות־לחם"); `הגשה` is near *dāśváṃs* `מגיש`; the note says it is the general sense, not the Bible's sanctuary term |
| 4.16.10a | `בוא הביתה` | `בוא אל המשכן` | *ásta* is `משכן` in Books 7, 3 (7.1.2a, 7.37.4b, 3.53.6a) |
| 4.16.15c | `עמלים` | `טורחים` | √*śam* (*śaśamāná*) is `טרח` in Books 2, 3 (2.12.14b, 2.20.3c, 3.18.4b); `עמל` is the noun *śámī* |
| 4.17.17b | `מביט־עלינו` | `מביט` | "עלינו" is not in *abhikhyātár*, and was outside `( )`; `משגיח` is *adhyakṣá*'s |
| 4.18.9a | `(פגע) בך` | `לך` | *te* belongs to the jaws of 9b (Geldner "dir beide Kinnbacken"): a dative of possession, not an added verb |
| 4.18.11b | `עוזבים` | `נוטשים` | √*hā* is `נטש` in Books 7, 2 (7.5.3b, 7.18.15d, 2.24.7d); intro aligned |
| 4.16.2a, 10a, 12c | פירוק *áva* `("מטה")`, *ā́* `("הנה")`, *prá* `("קדימה")` | `("–")` | the words are not in the lines (`פרוק`, `בוא`, `כתוש` carry them) |
| 4.16.21c; 4.17.21b, 4.19.11b–c, 4.20.11b–c | F16 פירוק in three wordings | one wording (4.16's) | the copies' פירוק must be identical too |
| 4.16.1c note | Griffith, Geldner, Grassmann: "we have pressed" | each as `tr` prints it | not a `tr` wording |
| 4.18.2b gloss, note; 4.19.4d gloss | *pārśvá* "צד, צלע"; *kakúbh* "פאה, צלע" | "צד (של הגוף)"; "פאה, מדרון" | `צלע` reserved; *pārśvá* is `צד` |
| 4.18.13a note | "בשר הכלב טמא" | Manu's frame (dog's meat forbidden, Vāmadeva excused by hunger); the hymn's own "lowest want" | a biblical purity category the line does not have |
| 4.18.13d note | "הישועה" | "ההצלה" | biblical idiom |

**Rulings for the coordinator:**
- §11.47 and §11.48: *óha* `תרומה` (4.10.1d), *dátra* `שי` only.
- Part 1 (not changed here): 4.2.9c `בעמלו`, 4.2.13c `לעמל` render √*śam* (*śaśamāná*) – `טרח` in Books 2, 3 and now 4.16.15c; align them.
- *párvan* `פרק` (4.19.9d, "joints") beside 7.103.5c `חלק`; left by sense (Grassmann "Gelenk, Abschnitt").
- Kept as recorded: 4.18.13a `את מעי הכלב` (definite, as Geldner "des Hundes"; Griffith "a dog's"); 4.18.6c *pr̥cha* singular
  (the form is 2sg; Zurich's PL is an error); 4.19.9c ā́ √*dā* mid. `בקבלו` (reviewer 2's split, "receive / grasp").

## RV4.21–4.29 (part 4: the "how?" and "who?" litanies, Indra for sale, "I was Manu", the soma-falcon; translator 4, Round 10 run 1)

### Scope
RV 4.21–4.29, 297 pādas: 4.21 (44; the invitation, the obscure Auśija stanzas 6–8, "what is your sitting?" 9), 4.22 (44;
the Paruṣṇī worn as wool, "the udder of the bull", the released river-sisters), 4.23 (44; the *kathā́* litany 1–6, the
debt-collector 7, the *r̥tá* stanzas 8–10), 4.24 (44; both sides call him, the bargain 9, "who buys this Indra of mine
for ten cows?" 10), 4.25 (32; who is the friend of Indra?), 4.26 (28; "I was Manu, I was the sun" 1–3, the falcon 4–7),
4.27 (21; the falcon's own words, Kr̥śānu's shot, the feather; 5e repeats 5d), 4.28 (20; Indra and Soma), 4.29 (20).
F16 at 4.21.11, 4.22.11, 4.23.11, 4.24.11, copied character for character (`>` lines and פירוק) from 4.16.21. Nine
annotated files, nine intros, built (`build RV4.21-29`); `verify RV4.21-29 --strict`: no problems, 0 repeated-line
differences (also `verify RV4.1-29`: 0); `check_bible_quotes.py` on all my files: 0; `selftest`: 0 failures.

### Sources consulted
The Zurich text and morphology (`data`, the TSVs); `freq RV4.21-29`; `lexmap` for every lemma of each hymn, `grep`
(the tool's and a niqqud-stripping grep of every `>` line of the folder) for every new Hebrew word; a scratch split /
collision script run after each hymn (my Hebrew per lemma against all other RV files, and my Hebrew against the
lemmas that already hold it). Grassmann (`gra`) and Monier-Williams (`mw`) for the hapaxes (*púrīṣa*, *sthūrá*,
*dhiṣā́*, *góha*, *duróṣas*, *bhārvará*, *váras*, *gavayá*, *níṣatti*, *vŕ̥ṣandhi*, *paruṣá*, *prásiti*, *vasná*,
√*krī*, *kánīyas*, *vāṇá*, *dīná*, *tyāgá*, *néma*, √*kratūy*, √*indray*, √*bhr̥jj*, *manāyú*, *īrmā́*, *r̥ñjasāná*,
*ávivenant*). After drafting each hymn, `tr` (Griffith, Grassmann, Geldner, Elizarenkova; no Renou layer for these
hymns); every Latin-script wording in notes and intros was checked by script against the `tr` and dictionary output
(six misquotations of my own fixed before the hand-off). **Jamison not consulted** (not reachable); no wording
attributed to him. A scratch generator (compact draft + Zurich TSV → פירוק, with the glosses harvested from the drafted
files and overridden per lemma) wrote the files; every segment's Hebrew was checked by script against its `>` line.

### Decisions
- **F16** (4.21.11–4.24.11): the four entries copied from 4.16.21a–d (line and פירוק), the note replaced by
  `[מקבילה: RV4.16 21a–d]`. The name is unvocalized in the copies (vocalized earlier in each hymn), as in 4.16.
- **4.23, the litany:** *kathā́* `איך` in all seven places, *kím* / *kát* `מה`, *ká-* nominative `מי`, *kásya* `של איזה`
  (4.23.1a) – the questions stay one litany. The *r̥tá* stanzas 8–10 open every pāda with `הסדר` in its case (`של
  הסדר`, `בסדר`, `את הסדר`, `לסדר`), as 4.3.9–12. *r̥tā́nām* plural (4c) is `הסדרים` (one Hebrew for the lemma; the note
  gives Geldner's "meiner rechten (Worte)"). *návedas* `יודע` (from √*vid*; `ער` is *jā́gr̥vi*'s). The debts pushed
  "far, to the unknown dawns" (7c–d): *r̥ṇá* `חוב`, *r̥ṇayā́* `גובה־החוב` (§5.6), √*bādh* `לחץ`.
- **4.24.9–10, the bargain** – the commercial words exact and new: *vasná* `מחיר`, √*krī* `קנה`, *ávikrīta* `לא־נמכר`,
  *bhū́yas* / *kánīyas* `גדול יותר` / `קטן יותר` (as AB 7.16.13b, KSU 3.8.31a), *vasnám √car* `נקב (מחיר)` (√*car*'s
  commercial sense, said at the line), √*kan* `נתרציתי` (`תתרצה`, 3.28.5a), √*ric* "give up" `מסר` (9c; the same verb
  as 3b, *tanvàḥ ririkvā́ṃsaḥ* `במסרם את גופם` = 10.10.7c `אמסור את גופי`), *vāṇá* 2 "teat" `פטמה` (`עטין` is
  *ū́dhar*), *dhenúbhiḥ* instr. of price `בפרות`, *púnar* `שוב` ("back"). No speaker in the lines; the notes give
  Geldner's (Indra in 9, Vāmadeva in 10).
- **4.26.1–3 and 4.27.1–2, the speakers** – marked only as the source allows: 4.26.1–3 is an unnamed "I" (Geldner and
  Grassmann put it in Indra's mouth: notes and intro); 4.27.1 is the falcon, because *śyenáḥ* stands beside the 1sg
  *adīyam* ("I – a falcon – flew out"); 4.27.2a–b is the one carried (Geldner: Soma), and *āsa* is rendered 1sg
  `הייתי` (Geldner, Grassmann) against Zurich's 3sg tag. No quotation marks and no speaker words in the lines.
- **The falcon:** *śyená* `נץ` throughout (8×); *ví* `עוף`, *śakuná* `ציפור` (two lemmas for "bird" kept apart; 10.16.6a
  had *śakuná* `העוף`), *suparṇá* `יפה־הכנפיים`, *parṇá* `נוצה`, *patatrín* `המעופף`, √*pat* `עף`, √*dī* 2 `דאה`
  (`דוא` precedent), *r̥jīpín* / *r̥jipyá* `ישר־המעוף` (3.31.17d). Kr̥śānu `קְרִישָׁאנוּ` (§3.1), *ástar* `היורה`, *jyā́*
  "bowstring" `יתר` (`מיתר` is *raśmí*), √*kṣip* `זרק` (2.30.5a).
- **4.22.2c:** *páruṣṇīm* is read as the river Paruṣṇī worn "(as) wool" (Geldner, Griffith), although Zurich lemmatizes
  *paruṣá* "flaky" – the name stands in the line (`הפַּרוּשְׁנִי`), the double sense goes to the note.
- **4.22.7d:** *dīrghā́m … prásitim* `אחרי הרשת הארוכה` – *prásiti* `רשת` as 4.4.1a (Geldner "nach langer
  Gefangenschaft"); the other senses in the note.
- **New recurring words (grepped; no collision left):** *abhíbhūti* `המתגבר` (AB 8 `התגברות`); *sthūrá* `כבד` (`כביר`
  is *víhāyas*, `מוצק` *dr̥ḷhá*); *dhiṣā́* / √*dhiṣaṇy* `שקיקת־נתינה` / `שוקקי־נתינה` (`חשק` is *kā́ma*); *góha* `מחבוא`;
  *váras* `רוחב`; *níṣatti* `ישיבה`; *úpamāti* `הקצבה`; *pápuri* `הממלא` (√*pr̥*); *trā́* `מציל` (`מגן` is *várūtha*,
  `מגונן` √*rakṣ*); *tyāgá* `ויתור`; *néma* `מקצתם` (`אחד` is *éka*); *manāyú* `מתמסר`; *ávivenant* / *ávivenam*
  `בלא הסתייגות` (MW "not disaffected"); *duṣprāvī́* `עצל` (against *suprāvī́* `חרוץ`); *avahantár* `מכה־מטה`; √*khid*
  `חטף`; *nagná* `עירום`; *ápaciti* `גמול` (AB 8 *apaciti* "honour" `כבוד` – another sense); *vádhatra* `כלי־הכאה`
  (`כלי־ההרג` is *vádhar*); *sutīrthá* `מעברות טובים`; *ākāyyà* `מבוקש` (`נחשק` is *spārhá*, `נכסף` *uśénya*);
  *veśyà* `חווה` (`דירה` is *kṣáya*); *tvákṣas* `חיל` (`מרץ` is *váyas*); *īrmā́* `חיש` (`מיד` is *sadyás*); *turayā́*
  `*בהול*`; *kratūy-* `מפגינים־רצון`; *indray-* `נוהגים־כאִינְדְּרָה`.
- **Splits by sense, said at the line:** ā́ √*yam* "draw near" `ימשוך נא` (4.22.8c; √*yam* `הושיט`); √*ric* "exceed"
  `יעדוף` (4.24.5b, as 7.32.12a) beside "give up" `מסר` and "release" `פינה` (4.28.5d, as 2.15.8c); ā́ √*dā* "take"
  `לקח` (4.26.6d, 7a); *jániman* pl. `דורות` (4.27.1b, = 7.2.10d) beside sg. `לידה` (4.22.4b, as 4.17.2a); *ní* √*khid*
  `חטף מטה` (4.28.2a); √*car* `נקב` (with *vasná*) and *úd* √*car* `בעלותה` (4.25.4b).
- **A gate forced one phrase:** 4.25.4b *sū́ryam uccárantam* – the string `העולה` is blocked absolutely (עֹלָה), even
  vocalized `העוֹלֶה`; the line has `את השמש בעלותה`.
- **Mood:** the 3rd-person imperative without `נא` (4.21.1a–b, 3a, 4.26.4a); optatives, the precative and the 1st-person
  subjunctive with `נא` (4.21.4b, 5d, 10d; 4.22.8c; 4.23.6b; 4.24.5b–c; 4.25.4c; 4.29.5b); subjunctives otherwise as
  futures; injunctives by context (narrative past; a wish in 4.23.4c, 4.24.2d; 4.22.10c `תגייס`); a script checked
  every OPT / PREC / IMP / SBJV segment against its `נא`.
- **Repeated / similar lines:** 4.22.9d = 7.25.3c (copied); 4.22.10d after 3.30.21d; 4.24.3d after 7.82.9d (sg. here, no
  `ו`: said at the line); 4.24.7d after 7.24.4d (subjunctive, "in him"); 4.27.2c = 4.26.7c with *īrmā́* for *átra*;
  4.27.5e = 5d with *śū́raḥ*; 4.28.1c F2 `הרג את הנחש`.
- **Names:** Kakṣīvant `קַקְשִׁיוַנְט` (4.26.1b, new), Auśija `בן אָאוּשִׁיגָ'ה` (4.21.6b, 7c, new; *uśíj* is `החפץ`),
  Pūru `פּוּרוּ`, Uśanā `אוּשַׁנָא`, Ārjuneya `בן אַרְגֻ'נִי`, Atithigva `אַתִיתִיגְוָה`, Bhujyu `בְּהוּגְ'יוּ`, Āyu
  `אָיוּ`, *paṇí* `הַפַּנִי`, *púraṃdhi* `פּוּרַמְדְהִי` (Books 7, 2, 3); Vāyu as `הרוח (וָאיוּ)` (4.21.4c). Escapes:
  `[היתר שם: בְּהָארַטִי – bhárati]` (4.22.4c), `[היתר שם: יָמִי – yamyāḥ]` (4.22.8c), `[היתר שם: וְרִטְרָה – vr̥trā́]`
  (4.22.9c, 4.24.10c).

### Open decisions for the user
- 4.24.9–10 – who speaks? The lines have "I" (9b) and "mine" (10a) only; Geldner gives 9 to Indra and 10 to Vāmadeva.
- 4.26.1–3 – Indra (Geldner, Grassmann) or the poet speaking as Indra? Kept as an unnamed "I".
- 4.27.2b *āsa* – 1sg (Geldner, Grassmann; kept) or 3sg (Zurich)? 4.27.3b *vā átas* (Zurich, Geldner; kept) or
  *vā́tāḥ* "the winds" (Grassmann)?
- 4.22.2c – the river Paruṣṇī (kept, with Geldner and Griffith) or the adjective "flaky (wool)" (Zurich)?
- 4.21.6–8 – the Auśija stanzas are obscure in every translation; the lines follow the morphology, with the gaps open.

### Progress log
- Drafted hymn by hymn (4.21 → 4.29); each file written, `fill`-ed and `verify`-ed when drafted, then checked by the
  split / collision script and fixed (e.g. *pāstyá* off `משק־הבית` = *gáya*; *dhiṣā́* off `חשק`; *sthūrá* off `כביר`;
  *vŕ̥ṣandhi* off `ברק` = *vidyút*; *jyā́* off `מיתר`; √*taṃs* off `משך`; *veśyà* off `דירה`; √*dad* off `אוחז` =
  √*rabh*; *néma* off `אחד`; *kánīyas* aligned to `קטן יותר`; √*kram* aligned to `פסע`). `tr` read after each draft;
  revisions from it said at the lines (4.22.2c, 7b, 7d, 8c–d; 4.23.1a; 4.27.2b).
- **Pass (a) fidelity:** a script confirmed that every פירוק Hebrew is in its line and checked the moods against `נא`;
  one gloss fixed (4.27.1b). **Pass (b) consistency:** the split script over all nine hymns (the remaining hits are
  stemming noise or the recorded splits); the F16 copies by `verify`; a word-bounded scan of lines, notes and intros for
  the §7.4 and reserved words (two notes fixed in 4.26: a contrast with `נשר` and the word `פשע` removed); `; ` inside
  glosses (four fixed). **Pass (c) Hebrew:** the nine generated translations read through; the intros reduced to the
  lines' own words.
- `verify RV4.21-29 --strict`: no problems; `check_bible_quotes.py`: 0; `selftest`: 0 failures.

### The text on its own terms
- **The god who does not hurry** (4.21.9): "What is your sitting? … are you not excited, up, to give?" – generosity is
  an upsurge of joy and soma, and the poet teases the idle god.
- **The litany of questions** (4.23.1–6, 4.25.1–3): "how?", "who?", "what?" – the poet asks how a mortal reaches the
  god's feast, his friendship, his brotherhood; the questions themselves are the offering.
- **Debts sent to unknown dawns** (4.23.7): Indra, "the debt-collector", pushes our debts far away into a future no one
  knows – the Vedic picture of release.
- **The Order as a living force** (4.23.8–10): *r̥tá* has powers, a thought that kills crookedness, a call that pierced
  deaf ears; heaven and earth are two cows milked "for the Order".
- **War as a sacrifice of bodies** (4.24.3–4): both armies call Indra, "giving up their bodies", for children and
  offspring; some even "act like Indra" in the clash.
- **A god for sale** (4.24.9–10): the language of the market – price, more and less, unsold – and the offer: "who buys
  this Indra of mine for ten cows?", to be returned after the victory.
- **Friendship requires pressing** (4.25.4–7): the presser lives long and is loved; the rich *paṇí* who presses no soma
  is robbed and killed naked.
- **Everyone calls him** (4.25.8): far and near, travelling and resting, settled and fighting.
- **"I was Manu, I was the sun"** (4.26.1–3): a divine "I" that is many beings and the giver of land to the Ārya and
  rain to the offerer.
- **The theft of soma** (4.26.4–4.27.5): the falcon knew the gods' generations "in the womb", escaped a hundred iron
  forts, flew "without wheels, by its own power", was shot at by Kr̥śānu, lost a feather between heaven and earth,
  and brought the drink to Manu and to Indra.

### Key parallels
- 4.24.10 the god for ten cows – [divergence] `וְאָנֹכִי אֶתֶּן לְךָ עֲשֶׂרֶת כֶּסֶף לַיָּמִים` (שופטים יז:י): a priest hired for ten silver.
- 4.26.4d the falcon's theft – [divergence] `וּדְגַן-שָׁמַיִם נָתַן לָמוֹ` (תהילים עח:כד), and in this folder Anzû's theft of the
  Tablet of Destinies (`את לוח הגורלות – השיגה ידו`, Anzû I.b+77): there a crime a hero undoes, here a heroic gift.
- 4.27.1a knowledge in the womb – [divergence] `בַבֶּטֶן יְדַעְתִּיךָ` (ירמיהו א:ה).
- 4.26.1a the divine "I" – [divergence] `אָנֹכִי יְהוָה עֹשֶׂה כֹּל` (ישעיהו מד:כד).
- 4.21.9c the idle god roused – [equivalent] `עוּרָה לָמָּה תִישַׁן אֲדֹנָי` (תהילים מד:כד).
- 4.25.4b long life as reward – [equivalent] `אֹרֶךְ יָמִים אַשְׂבִּיעֵהוּ` (תהילים צא:טז); 4.25.8d – [equivalent]
  `קָרוֹב יְהוָה לְכָל-קֹרְאָיו` (תהילים קמה:יח).

### Proposals for the shared renderings
- **§5.9 rows:** *vasná* `מחיר`, √*krī* `קנה`, *ávikrīta* `לא־נמכר` (the commercial words of 4.24.9–10); *jyā́* "bowstring"
  `יתר`; *śakuná* `ציפור` (and align 10.16.6a `העוף`, which is now *ví*'s); √*dī* 2 "fly" `דאה`.
- **New words** (Decisions list): *sthūrá* `כבד`, *góha* `מחבוא`, *trā́* `מציל`, *néma* `מקצתם`, *manāyú* `מתמסר`,
  *duṣprāvī́* `עצל`, *ākāyyà* `מבוקש`, *tvákṣas* `חיל`, *īrmā́* `חיש`, *ávivenant* `בלא הסתייגות`, *vāṇá* 2 `פטמה`.
- **Names (§3.1 rows or files only):** Kakṣīvant `קַקְשִׁיוַנְט` (` kaksivan`); Auśija `אָאוּשִׁיגָ'ה` (` ausij`; as
  `בן אָאוּשִׁיגָ'ה`).
- **For the harmonization:** √*nādh* `המתחנן` (2.12.6b, 2.29.4b, 4.16.9b, here 4.29.4a) now collides with the binding
  √*yā* 2 `התחנן` (§11.45) – one of them should move (√*nādh* "be in need": `נזקק`?); √*ric* has four Hebrew words in the
  books (`פינה`, `עדף`, `מסר`, `מפנה`) – I used three by sense; √*tij* `השחיז` and √*śā* `השחיז` (7.3.5c, here 4.24.8d
  `המושחז`) share a Hebrew; *vŕ̥ṣan* and *vr̥ṣabhá* both `פר` (4.24.5d); *ródhas* "bank" `חומה` (4.22.4a, as 2.15.8c).
- **Tool:** the `units` title of RV4.27 is "הסומה והנשר" – `נשר` against §5.9; the annotated file and the intro use
  `הנץ`; the title should read "הסומה והנץ" (not edited: tools are the coordinator's).

### Lessons for the guidelines
- **Check every quotation by script against the `tr` and dictionary output**, not by eye: six of my own wordings
  (a lower case, a merged dictionary sense, an added verb) were wrong although read from `tr` minutes before.
- **A gate that blocks a bare string blocks it vocalized too** (`העולה` → `העוֹלֶה` still fails): rephrase at once.
- **A precedent's collocation outranks a lemma's majority Hebrew**: *tanvàḥ* + √*ric* is `מסר` in 10.10.7c, so 4.24.3b
  follows it, and the other senses of √*ric* keep their words.

### Review (reviewer 4)
Independent fidelity review of RV 4.21–4.29 (297 pādas), each `>` line against the Zurich text and morphology (`data`)
and its פירוק (by reading, and by script both ways: every פירוק Hebrew in its line, every line word covered by the
פירוק or by `( )`); the four F16 copies (4.21.11–4.24.11) diffed against 4.16.21 – `>` lines and פירוק identical;
4.24.9–10 word by word (word order kept; 3sg *acarat* `נקב`, 1sg *akāniṣam* `נתרציתי`, 3sg *arirecīt*, 3pl *duhanti*,
3sg *krīṇāti*, subj. *jáṅghanat* / *dadat*: all as the source); 4.26–4.27: no speaker words in the lines, *śyená* `נץ`
everywhere, the flight's tenses as the morphology (injunctives *bhárat*, *patat*, *sr̥ját*, *kṣipát* past; 4.26.5a
*bhárad yádi* `אם יביא` with Geldner / Elizarenkova "ob er … bringen werde"; 4.27.5d–e subj. `ישים`); `lexmap` both ways
(part 4's lemmas against Books 7, 2, 3, and every part-4 Hebrew against the lemmas that hold it); a word-bounded scan of
lines, notes, intros and תרגומים bullets for §7.4 / reserved words (חטא, `פשע`, `סליחה`, `וידוי`, `חרון`, `תהום`,
`רקיע`, `שאול`, `צלע`, `נשר`, confess / forgive / sin, Jamison) – clean (only `ונשרפו`); every Latin-script wording
checked by script against `tr`, and the dictionary ones against `gra` / `mw` (all exact). **6 `>` lines changed**, their
פירוק and notes, 1 heading, 7 intros; `build RV4.21-29`, `verify RV4.1-29 --strict` (no problems, 0 repeated-line
differences), `check_bible_quotes.py` (0). Jamison not consulted.

| Label | Before | After | Why |
|---|---|---|---|
| 4.21.4a | `של עושר כבד` | `של עושר עבה` | *sthūrá* `כבד` collided with *gurú* `כבד` / `כבדה` (7.56.19d, 4.5.6b); Grassmann "stark, dick, wuchtig"; `עבה` is free in the Vedic corpus |
| 4.21.6d | `אשר הוא הגדול שלנו` | `אשר (הוא) הגדול שלנו` | no copula in the source: an added word outside `( )` |
| 4.22.4d | `בגבריות` | `כגברים` | *nr̥vát* (adverb, Grassmann "nach Männer Art", Geldner "wie Männer") collided with *nr̥mṇá* `גבריות` (Book 7; 4.22.9b); the adjective is `רבת־גברים` (7.26.1d) |
| 4.25.5c | `אהוב על אִינְדְּרָה המתמסר` | `אהוב על אִינְדְּרָה – המתמסר` | *manāyúḥ* is the subject ("dear to Indra is the devoted one"), not an epithet of Indra |
| 4.28.4d | `גמול` | `פירעון` | *ápaciti* collided with *pratī́tya* `גמול` (7.68.6b); Grassmann "Bestrafung, Vergeltung"; `פירעון` is free |
| 4.28.5d | `אף כמו התבל` | `אף (כמו) התבל` | *cit* is "even"; the "as" (Geldner "wie die aufgebrochene Erde") is added: in `( )` |
| 4.27 heading 3–4 | `החץ של קְרִישָׁאנוּ` | `קְרִישָׁאנוּ היורה` | the lines have no arrow (*jyā́* bowstring, *ástar* archer) |
| intros 4.21, 4.22, 4.23, 4.25, 4.26, 4.27, 4.29 | "שותף־המשתה של המקריבים", "המקריבים יושבים", "האל הנח"; "הנשק"; "נהנה", "את חודיו", "שתי המחצות נחלבות"; "הנחים"; "עף", "מביא"; "נשא את הסוֹמָה", "הסוֹמָה כבר בכד"; "ולא אל זבחו של היריב" | the lines' own words (`יושבים (ליד) האבן`, `מחזיקת־הפר`, `על הזבח מתענג`, `את הפנים החדים`, `שתי הפרות העליונות`, `שפרקו (את הרתמה)`, `שולח`, `הביא`, `נשא אותו`, `העסיס הבוהק`); the 4.29 gloss removed | the intros say nothing the lines do not (the theft's object in 4.27.4 is only *īm*; 4.26.5b is *asarji* "was sent"; 4.26.6c *bharat* is past) |

**Rulings for the coordinator:**
- *sudhī́* `טובי־ההגות` (4.21.8d, and part 1's 4.2.14d) shares its Hebrew with *svādhī́* (7.2.5a, 2.28.2b, 3.8.4d) – one
  of them needs another word (not changed: two parts).
- *tuvyójas* `רב־החוסן` (4.22.8d) = Book 7's *svójas* (7.20.3c): Book 7's is the outlier (`רב־` is *tuvi-*'s).
- *ŕ̥ghāvan* `המתפרץ` (4.24.8a, from √*r̥ghāy* `התפרץ`, 4.16) = 7.42.1b *nabhanyà* `של המתפרץ`; *ākāyyà* `המבוקש`
  (4.29.5d) = 4.4.7d *iṣṭí* `המבוקש` (part 1; elsewhere *iṣṭí* is `חיפוש`); *r̥ñjasāná* `*המתקדם*` (italic hapax) beside
  3.2.11a √*ji* `מתקדם` – left as drafted.
- *áma* `באימה` (4.17.7b, 4.22.3d) against 7.34.19b `בהסתערויות` – kept: `הסתערות` is *sámr̥ti*'s (1.32.6c, 7.60.10a,
  4.16.17c), so Book 7's line is the one to move. *mūrá* `השוטות` (4.26.7d, with *ámūra* `שאינו שוטה`) against 3.43.6d
  `החפוזים`.
- 4.28 has a Renou layer in `tr` (the section above says none for these hymns); no note quotes him, the header is left.
- Kept as recorded: 4.27.2b *āsa* 1sg; 4.22.2c the Paruṣṇī; 4.21.8d *yádi* `כאשר` (6a `אם`; both in Books 2, 3).

## RV4.30–4.32 (part 5a: the catalogue of Indra's deeds and Dawn's cart, "with which help?", Indra and the Gotamas; translator 5, Round 10 run 1)

### Scope
RV 4.30–4.32, 191 pādas: 4.30 (74; the deeds, each opened by `שבו וגם` / `וגם`; Dawn's cart 8–11; the closing
blessing 24), 4.31 (45; "with which help?" 1–3, the `אותנו` stanzas 10–13), 4.32 (72; the Gotamas 9, 12; the gifts
17–21; the two bay horses 22–24). Part 5 continues in a later session with the Ṛbhu hymns 4.33–4.36. Three annotated
files, three intros, built (`build RV4.30-32`); `verify RV4.30-32 --strict`: 0 problems, 0 repeated-line differences;
`check_bible_quotes.py` on my files: 0 (no Bible verse quoted).

### Sources consulted
The Zurich text and morphology (`data`); `freq RV4.30-32`; `lexmap` for the uncommon lemmas (√*vadh*, √*muṣāy*, *vanú*,
√*śnath*, *manyú*, *agrū́*, *carṣaṇí*, *abhíṣṭi*, *cyautná*, *uttamá*, *várṣiṣṭha*, *bhūridā́*, √*śrath*, √*śubh*, *matí* …)
and `grep` for the new Hebrew words; the פירוק skeletons were generated from `data` with the commonest gloss of each
lemma in the drafted files (a scratch script), then every Hebrew word filled by hand. `tr` (Geldner) after drafting:
every German wording in the notes is from `tr`; first-draft quotations from memory were all replaced. Jamison not
consulted (not reachable); `gra` / `mw` not run (time).

### Decisions
- **4.30 refrain:** *yátrotá* `שבו וגם` (4a, 6a), *utá* opening stanzas 12–18 `וגם` throughout; *kím ā́d utā́si
  vr̥trahan* (7a) and *sá ghéd utā́si vr̥trahan* (22a) share `וגם אתה, הורג־ורטרה`; *ā́tiraḥ* `העברת` in 3c and 7c alike.
- √*vadh* `קטל` (RV 7.46.4a; 8d, 15b, 18c) – Book 2 `יכה`, 4.17.3c `הכה`: a split for the consistency pass.
  √*muṣāy* `בזז` (RV 7.18.19b); √*śnath* `דקר`; √*piṣ* `מעך` (Books 2, 3); *uṣás* `שַׁחַר` without the article.
- New names (vocalized at the first occurrence): Etaśa `אֵטַשָׁה`, Kulitara (*kaulitará* `בן קוּלִיטַרָה`), Varcin
  `וַרְצִ'ין`, Turvaśa and Yadu `טוּרְוַשָׁה ויַדוּ`, Sarayu `סַרַיוּ`, Arṇa and Citraratha `אַרְנָה וצִ'יטְרַרַתְהָה`; Vipāś
  `וִיפָּאשׁ` (§3.1 RV 3); Gotamas `בני גּוֹטַמָה` (§3.1 RV 4).
- *úttara* `גבוה` (`עליון` is *paramá*'s); *uttamá* `הגבוה ביותר` (Book 2) – the same Hebrew as *várṣiṣṭha* (Book 3),
  an existing split, noted at 4.31.15c. *carṣaṇí* `העמים` (`אדם` reserved).
- 4.32.16 = 3.52.3 copied character for character (`>` lines and פירוק). 4.32.4a, similar to 7.31.4a / 3.41.7a, differs
  where the source differs (*tvé sácā* `בך יחד`).
- New words: √*maṃh* `העניק` (*máṃhiṣṭha* `המעניק ביותר`); *āmúr* `משחית`; *bhūridā́* `רב־נתינה` (as *bhūridā́van*);
  *khārī́* `דלי`; *vyáti* `צמד` (?); *kanīnakā́* `בובה`; *drupadá* `כַּן־עץ`; *ánu √śrath* `קיפח` (by the compound;
  √*śrath* elsewhere `התיר`).

### Open decisions for the user
- 4.30.3ab: whether the gods fought Indra "not even for this" (Geldner: did not fight) – the Hebrew keeps the order of
  the source and the note says how to read it.
- 4.30.24a *ādure*: an epithet `*שומר*` (?) or a name (Geldner "Āduri").

### Progress log
- 10:38 start; 10:42 4.30 drafted and saved; 10:46 4.31; 10:49 4.32; then the checks, the `tr` corrections, this
  section. All three hymns done; no stanza left.

### The text on its own terms
- 4.30 is a list held together by one word (*utá* "and also") – the deeds are not narrated, only pointed to, as if the
  hearers knew each story. "There lies her cart, smashed, in the Vipāś" (11ab) points to a place: a story fixed to a
  landmark.
- A god strikes the Dawn, "the daughter of heaven", and the hymn counts it among his "manly deeds" (8ab) without a word
  of judgment; the same Indra guides "the blind and the lame" (19b). Might and kindness are one list.
- 4.31–4.32: the request is counted out – a hundred, a thousand, "ten jars of gold"; "much, not little, bring" (4.32.20b).
  The god is "common to all" (4.32.13), and so each family must call louder.

### Key parallels
- 4.30.17: Indra "who knows" brings across the river Turvaśa and Yadu "who could not swim" – compare the crossing of the
  sea in Exodus; a shared motif (a god leads a people over water) of cultures that never met. Not quoted.

### Proposals for the shared renderings
- Names for §3.1 (RV 4): Etaśa `אֵטַשָׁה`, Kulitara `קוּלִיטַרָה`, Varcin `וַרְצִ'ין`, Turvaśa `טוּרְוַשָׁה`, Yadu `יַדוּ`,
  Sarayu `סַרַיוּ`, Arṇa `אַרְנָה`, Citraratha `צִ'יטְרַרַתְהָה`.
- √*maṃh* `העניק` / *máṃhiṣṭha* `המעניק ביותר` (recurring in Books 1, 8); √*vadh* `קטל` for the merge (vs `הכה`, `יכה`).
- *paúṃsya* pl. `מעשי־הזכרות` (sg. `זכרות`); *uttamá* / *várṣiṣṭha* split to resolve.

### Lessons for the guidelines
- Generating the פירוק skeleton (lemma, commonest gloss, grammar in Hebrew) from `data` saves most of the drafting
  time; the Hebrew words stay hand-made. A `skel` command in `vedic_tools.py` would serve every translator.
- Never quote a rank-3 wording before running `tr`: most of my first-draft German quotations (4.30) were wrong and were replaced.

### Review (reviewer 5a)
All 191 pādas read against `data` (Zurich), in order 4.30, 4.31, 4.32; `lexmap` run over the part's lemmas. **12 lines
fixed** (and their פירוק / notes / intro), all for one Hebrew per lemma against Books 7, 2, 3, plus one פירוק:

| label | before | after | why |
|---|---|---|---|
| 4.30.2a, 2c | `לגמרי` | `כליל` | *satrā́*: `כליל` ×12 in Books 7/2/3 |
| 4.30.12b | `על הארץ` | `על התבל` | *kṣám* `תבל` (Books 7, 2, 3; 4.3.6c) |
| 4.30.16c | `במזמורים` | `באמירות` | *ukthá* `אמירה` throughout |
| 4.30.23a | `את אשר (הוא) אִינְדְּרִי` | `את כוח האִינְדְּרִי אשר` | *indriyá* noun, as RV 2.16.3a, 4.24.5a; "(הוא)" was a needless addition |
| 4.31.2b | `המעניק ביותר` | `המנדיב ביותר` | √*maṃh* is `הנדיב` in 7.52.2a, 2.17.7d, 3.52.6b – not a new lemma |
| 4.31.8c | `אתה מעניק` | `אתה מנדיב` | the same |
| 4.31.13b | `רבות־הפרות` | `בעלות־פרות` | *gómant* `בעל־פרות` (Book 7) |
| 4.32.12c | `רב־גיבורים` | `בעל־גיבורים` | *vīrávant* `בעל־גיבורים` ×5 |
| 4.32.13b | `משותף` | `כללי` | *sā́dhāraṇa* `הכללי` (7.63.1b); intro 4.32 too |
| 4.32.24a, 24b | `מוכנים`, `האדמומיות` | `ראויים`, `הוורודות` | *áram* `ראוי` (7.66.14d, 7.68.2b); *usrá-* `ורוד` (7.71.4b *usráyāman*) |
| 4.32.19b (פירוק) | אאוריסט בינוני | אאוריסט פעיל | as Zurich (*adhīmahi* IND.AOR.ACT) |

Checked and kept: the 4.30 refrain (`שבו וגם` 4a/6a, `וגם` 12–18, `וגם אתה, הורג־ורטרה` 7a/22a, `העברת` 3c/7c) is identical
where the source repeats; persons, tenses and moods (4.30.23b fut. subj. `תעשה`, 4.31.3c subj. `תהיה`, 4.32.6a opt. `נהיה
נא`, 22c prohibitive `אל תקפח`) are right; nothing added outside `( )`; no biblical idiom in notes or intros.

Rulings left for the coordinator:
- 4.30.6b √*rī* `הפרדת` (glossed "to cut, separate") vs 4.19.5d `הזרמת` – which √*rī* is meant here (`tr` gave nothing in time).
- 4.30.11c *sīm* rendered `היא` (it is an accusative particle; the subject is understood) – perhaps `(היא)`.
- 4.32.7b *gómataḥ* `רב־הפרות` and 6b `בעל־הפרות` – unify with `בעל־פרות`; 4.32.13a *śáśvatām* `של כל אחד ואחד` vs Book 7
  `לאין ספור`; 4.32.15b *ā́ yachatu* `ימשוך` vs √*yam* `הושיט` (sense with *ā́* arguably different).
- √*vadh* `קטל` / `הכה` / `יכה` and *uttamá* / *várṣiṣṭha* `הגבוה ביותר`: as the translator flagged.
- The translator's proposal "√*maṃh* `העניק`" is withdrawn by this review (Books 7/2/3 already have `הנדיב`).

Checks: `build RV4.30-32`; `verify RV4.1-32 --strict` – 0 problems, 0 repeated-line differences; `check_bible_quotes.py` on
the part's 9 files – 0. Jamison not consulted. Finished 10:57 UTC; no stanza left unreviewed.

## RV4.33 (part 5b; translator 5b, Round 10 run 1)
- Done: annotated, intro, build; `verify RV4.33 --strict` → 0 problems; Bible quotes: none (0 problems).
- Decisions: names וָאגַ'ה, וִיבְּהְוַן (as Book 3), רִבְּהוּ; *camasá* `כוס` (§5.9); *r̥bhukṣā́* `שליט־הרבהו` (as before); *apás* adj. `העושים`; *svadhā́* `כוח עצמי`; *takṣ* `חישל`; *póṣa*/*puṣṭí* both `שגשוג` (one root); *mitrá* 10d = "friend/pact" (name gate exempted in the note).
- 11b *ná r̥té śrāntásya*: read *r̥té* as "without" (Griffith, Geldner, Grassmann), not Zurich's *r̥tá* "rite" (Elizarenkova, Renou); both readings in the note.
- Open: 4c *bhā́sas* (`זוהר`; others "fodder", "dung"); 7a–b the 12 days with Agohya (`הבלתי־נסתר`); 5d *panayat*; 6d *ven* `ערג`.
- **Proposals:** new words – *vā́tajūta* `מונע ברוח`, *nareṣṭhā́* `שגבר עומד עליו`, *viśvajū́* `ממריץ־הכל` (reviewer 5bc; was `מניע־הכל`), *sukṣétra* `שדה טוב`, *ágohya* `בלתי־נסתר`, *mádhupsaras* `בעל טעם הדבש`, *páriviṣṭi* `שירות`, *veṣáṇa* `עבודה`; for 4.34–37 keep the three names and `כוס` as here.

## RV4.34–4.36 (part 5c; translator 5c, Round 10 run 1)

### Scope
RV 4.34–4.36, the Ṛbhu hymns after 4.33: **116 pādas** – 4.34 (44; the invitation to the Third Pressing, the seven
*sajóṣas* of 7–8, the catalogue of works in 9), 4.35 (36; the one cup made four 2–4, the three *śácyā* deeds 5, the
three pressings 7, "you became gods … immortal" 8), 4.36 (36; the horseless chariot, the parents made young, the cow
from the hide, immortality 1–4; the man the Ṛbhus help 5–6; the request 7–9). Three annotated files, three intros,
built (`build RV4.34-36`).

### Sources consulted
`data` (Zurich), `freq RV4.34-36`, `lexmap` for every uncommon lemma, `gra` (áṃsatra, agrepā́, navasū́, ániḥśasta,
gnā́spátnī, vā́jaratna, caturdhā́, kimmáya); the models 4.33, 3.60, 7.48. `tr` after drafting each hymn; **Jamison's
commentary read after the draft** (`../../sources/Jamison--Rigveda-commentary/IV-9-25-26.txt`, lines 5106–5400) and quoted
only from that file. Bible: Exod 31:3 printed with `check_bible_quotes.py --show`. The פירוק skeletons were generated by
a scratch script from `data` (lemma, commonest gloss of the drafted files, Zurich grammar in Hebrew); every Hebrew word
was then fixed by hand.

### Decisions
- **The Ṛbhu vocabulary of 4.33 kept:** `רִבְּהוּ`, `וָאגַ'ה`, `וִיבְּהְוַן`, *r̥bhukṣā́* `שליט־הרִבְּהוּ`, *camasá* `כוס`,
  *saudhanvaná* `בני סוּדְהַנְוַן` (3.60), *takṣ* `חישל` (also of wealth: *ā́ takṣata* `חַשְּׁלוּ (והביאו) הנה`, as
  4.33.8c), *suvŕ̥t* `קלת־גלגול` (4.36.2a = 4.33.8a's opening), *śávaso nápātaḥ* `נכדי העָצמה`.
- **The name plays:** plural *vājāḥ* (the three called by Vāja's name) is `וָאגַ'ה` in the line; *víbhū* pl. `המקיפים`
  (4.34.9d, 4.36.3b – the adjective that is Vibhvan's name), *vā́jaratna* `בעלי־אוצר־הפרס`, *vā́jaśruta*
  `מפורסמי־הפרס`, *vā́ja* "prize" `פרס` (4.36.8c, 9d – the hymn closes on it); each play explained in the note.
- **The cup:** *ékaṃ vicakrá camasáṃ caturdhā́* `את הכוס האחת עשיתם לארבעה חלקים` (4.35.2d, 3a; *ví* carried by
  `חלקים`); 4.35.4b *catúraḥ* `לארבע`; 4.36.4a *cáturvaya* `בת־ארבעה־ענפים` (a different word, a different Hebrew).
- **The cow from the hide** 4.36.4b copies 3.60.2b's `את הפרה מן העור הזרמתם` (√*rī* `הזרים`).
- **Immortality:** *amr̥tatvá* `האלמוות` (4.36.4c `את האלמוות השגתם`, as 4.33.4d); 4.35.8 *ábhavata* `הייתם לאֵלִים`,
  `הייתם לבני־אלמוות`; *amŕ̥tasya pánthām* `בדרך האלמוות`.
- **The year of Agohya** is not in 4.34–36 (only 4.33.7; Savitṛ appears in 4.34.8c without the story) – nothing to add.
- **The sajóṣas litany** (4.34.7–8): `מתענג־יחד` / `מתענגים־יחד` seven times, as Books 7, 2, 3.
- New words: *agrepā́* `שותי־ראשונה`; *gnā́spátnī* `גבירות־הנשים` (after 2.38.10b *gnā́spáti* `אדון־הנשים`);
  *áṃsatra* `שריונות`; *navasū́* `פרות שהמליטו זה עתה`; *ániḥśasta* `ללא דופי` (Grassmann; Jamison "nor banned at this sacrifice" in the
  note); *kimmáya* `ממה עשויה`; *indravā́h* `נושאי־אִינְדְּרָה`; *anaśvá* `בלי סוס`; *anabhīśú* `בלי מושכות`; *tricakrá*
  `תלת־גלגלית`; *devyà* `האלוהיות` (`האֵלוּת` is *devatvá*'s, 3.60.2d); *pravā́cana* `הכרזה` (as *pravā́cya*, *supravācaná*;
  the Upaniṣads' "teaching" `הוראה` is another sense); *ávihvarant* `שאינה סוטה`; *dhyā́* `הרהור`; *sanājúr*
  `בלויים־מקדם`; *cáturvaya* `בת־ארבעה־ענפים`; *prathamáśravastama* `שתהילתו הראשונה ביותר`; *vŕ̥ṣaśuṣma*
  `בעל־סער־הפר`; *vipaścít* `מביני־השראה` (see Proposals).
- Sense splits, said at the line: √*vid* 2 *vidānā́saḥ* `יודעים` (4.34.2a, "knowing (your) birth"; Zurich's √*vid* 2 is
  otherwise `מצא`); *ā́ vedayāmasi* `אנו מודיעים` (the ritual "notify, invite"); *idā́* `כעת` (as 4.10.5).
- Morphology corrected against Zurich, with a note: 4.34.11a *atītr̥ṣāma* is 1st **plural** (Zurich: sg.), a causative
  reduplicated aorist `הצמאנו`; 4.36.3d *tákṣatha* present `אתם מחשלים` (Zurich: aorist; Jamison: present); 4.35.5c
  *ataṣṭa* imperfect.
- Readings after Jamison: 4.34.6c *yásya ca sthá* left open (`אשר שלו גם אתם`: the honey – Geldner, Renou – or Indra –
  Jamison); 4.34.5b *maháḥ … dráviṇasaḥ* ablative of cause `בשל נכס גדול`; 4.35.8 *niṣedá* in the relative clause, the
  main clause in 8c (`(ו)כנצים … התיישבתם –` / `הם – אוצר שימו`); 4.35.9c a nominal clause `זו … יצוקה סביב, זו – לכם`;
  4.36.8b *vidvā́ṃsaḥ* absolute. 4.34.9d *svapatyá* `טוב־ולדות` (Books 7, 2; Grassmann's "schöne Werke" in the note).

### Open decisions for the user
- 4.34.3d *ábhūta víśve agriyótá vājāḥ*: `הייתם, כולכם, ראשונים – וגם, וָאגַ'ה!` (Geldner, Renou: "the first right");
  Jamison tentatively a dual "first two [=Ṛbhu and Vibhvan] and you Vāja(s)". The note gives both.
- 4.35.3b *sákhe ví śikṣa*: Zurich desiderative of √*śak* `עזור`; Oldenberg / Jamison √*śas* "cut it apart".
- 4.36.8a *dhiṣáṇābhyas pári*: kept as the goddess's name in the plural `הדְּהִישַׁנוֹת` (4.34.1c); Grassmann "bowls",
  Geldner "(priestly) works".

### Progress log
- Drafted and saved one hymn at a time: 4.34 → `fill`, `verify`, `tr`, Jamison, fixes; 4.35 the same; 4.36 the same.
- Pass (a) fidelity: 4.35.2c an added `אתם` removed; 4.34.3c `(הם)` dropped; intros trimmed to the lines' words (4.34
  "השבות" → "הבאות"; 4.35 "ובערב ישתה" → the line's imperative; 4.36 "בפלא", and a false "the last Ṛbhu hymn" – 4.37
  follows).
- Pass (b) consistency: `lexmap` over the part – *vā́javant* aligned to `בעל־הפרסים` (3.52.6c); lemma fields kept
  exactly Zurich's (`√kr̥-`, not `ví √kr̥-`) so `lexmap` reads them; the trap `אל` (4.35.3d) vocalized `אֶל`.
- Pass (c) Hebrew: the generated `translation-RV4.3[456].rtl.md` read through.
- `verify RV4.30-36 --strict` and `verify RV4.34-36 --strict`: 0 problems, 0 repeated-line differences;
  `check_bible_quotes.py` on the part's 9 files: 0 problems.

### The text on its own terms
- The Ṛbhus are men who became gods by their work (4.35.8a, 4.36.4c; with 4.33.4d): immortality is a wage for craft,
  and the hymns list the products – a chariot without horses, a cow out of a hide, two horses, armour, the parents made
  young, one cup made four.
- The poet and the craftsman are one figure: the cup was made "with the power of poets" (*kā́vya*, 4.35.4b), the Ṛbhus
  are "poets, understanders of inspiration" (4.36.7c), and the hymn is an ornament laid on them (*péśas*, 4.36.7a).
- The Third Pressing is theirs (4.34.4d, 4.35.9): morning and noon are Indra's (4.35.7ab), evening the Ṛbhus' – the
  newcomers to the gods get the last drink, "after Indra" (4.35.1d).
- The names are words: Vāja "prize", Vibhvan "far-reaching", and the hymns play on them – 4.36 ends on *vā́ja*.
- A litany built on one word (4.34.7–8 *sajóṣas*): the Ṛbhus are given company – Indra, Varuṇa, Maruts, Ādityas,
  Savitṛ, mountains, rivers, the gods' wives – the new gods placed among the old.
- 4.35.4ab asks "of what was this cup made?" and gives no answer – a riddle left open (Jamison).

### Key parallels
- 4.35.4b – craft as wisdom: Bezalel `בְּחָכְמָה וּבִתְבוּנָה וּבְדַעַת וּבְכָל מְלָאכָה` (שמות לא:ג) [equivalent]; a shared
  motif of cultures that never met – but Bezalel receives the skill, and the Ṛbhus win immortality by it.
- 4.36.4b – a craftsman makes a living being: Hephaestus kneads Pandora (Hesiod, Works and Days 60–61, in this folder)
  [divergence]; in the Bible only God makes the living.

### Proposals for the shared renderings
- **vipaścít `מביני־השראה`** (4.36.7c, beside *dhī́ra* `חכמים` in the same pāda): Book 3 renders both `חכם` (3.3.4a,
  3.26.9b, 3.27.2a) – a collision for the consistency pass; I propose *dhī́ra* `חכם` (the commoner, Books 7, 2, 3) and
  *vipaścít* `מבין־השראה` there too.
- New words for §5.9 (Ṛbhu cycle, 4.37 next): *agrepā́* `שותה־ראשונה`, *gnā́spátnī* `גבירת־הנשים`, *áṃsatra* `שריון`,
  *navasū́* `פרה שהמליטה זה עתה`, *ániḥśasta* `ללא דופי`, *vā́jaratna* `בעל־אוצר־הפרס`, *vā́jaśruta* `מפורסם־הפרס`,
  *indravā́h* `נושא־אִינְדְּרָה`, *devyà* `אלוהיות`, *pravā́cana* `הכרזה` (RV; `הוראה` stays the Upaniṣads'), *cáturvaya*
  `בת־ארבעה־ענפים`, *caturdhā́* `לארבעה חלקים`.
- For the 4.33 review (not my file): 4.33.11a *idā́* is `כאן` there but `כעת` in 4.10.5c–d, 4.34.1c, 4b – *idā́* is "now";
  `כאן` is *ihá*'s.

### Lessons for the guidelines
- A skeleton generator (`data` → פירוק with Zurich grammar in Hebrew and the drafted files' commonest gloss / Hebrew)
  saves most of the mechanical time, but its Hebrew is only a hint: many of its suggestions were another sense
  or another form, and its Zurich tag map must cover `IPRF` as well as `IMPF`.
- Zurich's morphology is sometimes wrong where the form is plain (*atītr̥ṣāma* 1pl, *tákṣatha* present): say so at the
  line rather than following the tag.
- Lemma fields must be Zurich's exactly (no preverb added), or `lexmap` splits the lemma.

### Review (reviewer 5bc)
Covers parts 5b and 5c: all 160 pādas of 4.33–4.36 read against `data` (Zurich) and Jamison's notes
(`../../sources/Jamison--Rigveda-commentary/IV-9-25-26.txt`, quoted only from that file); `lexmap` over every lemma of the
part, checked both ways against Books 7, 2, 3. **15 lines fixed** (with their פירוק, notes and intros):

| label | before | after | why |
|---|---|---|---|
| 4.33.2a; 3a; 4.34.9a; 4.35.5a; 4.36.3c | `(ל/את) שני האבות` | `(ל/את) שני ההורים` | dual *pitárā* is `שני ההורים` in Books 7, 2, 3 (7.53.2a, 3.7.6a …) |
| 4.33.2d | `נשאו` | `הובילו` | √*vah* `הוביל` (×60 in Books 7, 2, 3) |
| 4.33.4a | `שמרו על` | `גוננו על` | √*rakṣ* `גונן` (Books 7, 2, 3; 4.3, 4.4) |
| 4.33.7a–b | `כאשר בהכנסת־האורחים של הבלתי־נסתר` / `(שהו ו)עלזו …` | `כאשר, של הבלתי־נסתר,` / `בהכנסת־האורחים עלזו …` | *ātithyé* is in 7b: each word back in its own pāda; the added `(שהו ו)` dropped |
| 4.33.7c | `הובילו את הנהרות` | `הנהיגו את הנהרות` | √*nī* `הנהיג` (Books 7, 2, 3) |
| 4.33.8b | `מניעת־הכל` | `ממריצת־הכל` | *viśvajū́* is √*jū* `המריץ`; `הניע` is √*īr*'s (4.34.2d) |
| 4.33.10d | `לחבר` | `רֵעוּת` | *mitrá* "alliance" `רֵעוּת` (2.11.14a, 7.18.10b, 10.34.14a); Geldner, Renou, Jamison: a pact |
| 4.33.11a | `כאן, … נתנו` | `כעת – … – שמו` | *idā́* `כעת` (4.10.5c–d, 4.34.1c, 4b; Books 7/2/3 have no *idā́*); √*dhā* `שם` (as 10d, 11d) |
| 4.34.4a; 4.35.2b | `היתה` | `הייתה` | plene spelling, as the rest of the corpus |

Also: Jamison added where he decides or differs (4.33.2d, 3b, 4c "dung", 6d, 10a, 11a, 11b); the 4.33 header no longer
says Jamison was unavailable; the name plays (*r̥bhú* "skilful" with *vā́ja*, *víbhvan*) explained at 4.33.3c and 4.34.1a;
the 4.33 intro trimmed to the lines (not "the hymn's last line", not "Tvaṣṭar's cup / the old craftsman", not "a
contest"). The stale note on the hidden 4.33 section (5c's Proposals) deleted.
Checked and kept: the Ṛbhu vocabulary is one across 4.33–36, 3.60, 7.48 (names, *r̥bhukṣā́*, *camasá*, √*takṣ*,
*saudhanvaná*, *apás* `העושים`, √*piś* `עיצב`, *amr̥tatvá*); 4.36.4b = 3.60.2b; the 4.34.7–8 litany; 4.33's new compounds
*vā́tajūta* (`מונע` as *bráhmajūta*), *nareṣṭhā́*, *sukṣétra*, *mádhupsaras*, *páriviṣṭi* `שירות`, *veṣáṇa* `עבודה` (no
collision: `grep --all`); morphology corrections of 5c (4.34.11a, 4.36.3d) agree with Jamison.

Rulings left for the coordinator:
- 4.33.10d *kṣemayántaḥ* `מבקשים שלום` vs 3.7.2c `השוכן לבטח` (same denominative; the note calls it a sense split).
- 4.33.4c *bhā́sas* `זוהר` kept; Jamison (with Sieg, Renou) argues a homonym "dung" – a change of the line is yours.
- 4.36.7c *vipaścít* `מבין־השראה` vs Book 3 `חכם` (as §11.51 already says).
- 4.33.10b *suyújā yé áśvā*: the line follows Zurich (*suyújā* nom.); Geldner reads an apposition to *hárī*.

Checks: `build RV4.33-36`; `verify RV4.1-36 --strict` – 0 problems, 0 repeated-line differences;
`check_bible_quotes.py` on the part's 12 files – 0 problems.

## RV4.37–4.48 (part 6: the last Ṛbhu hymn, Dadhikrā the racehorse, Indra and Varuṇa – "I am king Varuṇa" and Trasadasyu's birth, the Aśvins' honey, Vāyu and the refrain F17; translator 6, Round 10 run 1)

### Scope
RV 4.37–4.48, **341 pādas** in 12 hymns: 4.37 (Ṛbhus, 32), 4.38–4.40 (Dadhikrā, 40 + 24 + 20), 4.41–4.42 (Indra and
Varuṇa, 44 + 40), 4.43–4.45 (Aśvins, 28 + 28 + 28), 4.46–4.47 (Vāyu and Indra, 21 + 16), 4.48 (Vāyu, 20). Twelve
annotated files, twelve intros, built (`build RV4.37-48`).

### Sources consulted
`data` (Zurich), `freq RV4.37-48`, `lexmap` (a full dump, checked by script both ways: my lemmas against the Hebrew of
Books 7, 2, 3, 4, and my Hebrew against the other lemmas that hold it), `gra` (tryudāyá, pī́voaśva, śucádratha,
áyaḥśipra, maghátti, hary), `grep --all` for every new Hebrew word. `tr` (Griffith, Grassmann, Geldner, Elizarenkova,
Renou) after each reading; **Jamison's commentary** (`../../sources/Jamison--Rigveda-commentary/IV-9-25-26.txt`, lines
5368–6390) read after my own reading of each hymn, quoted only from that file. Bible: Gen 6:4 printed with
`check_bible_quotes.py --show`. The Kaṭha's Hebrew of KU 5.2 (`../8-קטהה-אופנישד/annotated-KU2.rtl.md`) for 4.40.5.
The פירוק bullets were generated by a scratch script from `data` (form, Zurich lemma, Zurich grammar in Hebrew) and a
hand-written list of gloss | Hebrew per word, checked word for word against the line (count and order).

### Decisions
- **F17 fixed (4.48.1cd; 2cd, 3cd, 4cd copy it character for character):** c `רוּחַ, הנה, במרכבה הבהירה,` / d `בוא לשתיית
  הסחוט!` – *sutá* `הסחוט` (√*su* `סחט`; *sutásya pītáye* = 3.42.9a, 2.11.17d `לשתיית הסחוט`), not the draft's `הנסחט`;
  *ā́* `הנה` in c, *yāhí* `בוא` in d (each word in its own pāda; the draft had `בוא` in c); *candrá* `בהיר`. **The name
  in parentheses is dropped from the refrain**: the four copies must be identical, and Vāyu's name is given at his first
  occurrence in each file (4.46.1b, 4.47.1a `רוּחַ (וָאיוּ)`) and in 4.48.1c's note.
- **Vāyu:** *vāyú* `רוּחַ` without the article (Book 7); `רוּחַ (וָאיוּ)` at the first occurrence per file (as 4.21.4c);
  *índravāyū* `אִינְדְּרָה ורוח` (7.90); *índrasārathi* `שאִינְדְּרָה נהג־מרכבתו` (4.46.2b = 4.48.2b); *pūrvapā́*
  `השותה־ראשון`; *díviṣṭi* `שאיפות־השמים`; *niyút* `צמד`, *niyútvant* `בעל־הצמד`; √*yu* 1 "join" `חבר` (7.91.5a `יחברו`),
  *nír* √*yu* `מנתק (מן הצמד)` (Jamison's play on *niyútvān*).
- **4.37 (§11.51):** names `וָאגַ'ה`, `רִבְּהוּ`, *r̥bhukṣā́ / r̥bhukṣán* `שליט־ / שליטי־הרִבְּהוּ`; no *camasá* or √*takṣ* in
  the hymn. *tryudāyá* `*העלייה־המשולשת*` (a noun, with Grassmann and Jamison); *bhūtá* (4a) read with Jamison as a
  statement (`הייתם`), not Zurich's imperative; *índrasvant* `בעל־אִינְדְּרָה` (4.27.4a); 8d *śasta* `חתכו` (√*śas* "cut";
  the horse sacrifice only in the note); the injunctives of 2bcd read modally (Jamison).
- **Dadhikrā (4.38–4.40):** `דַּדְהִיקְרָא` (§3.1); *śyená* `נץ` (no "like" where the source has none: 4.38.2c); *ŕ̥jipya*
  `ישר־המעוף`; √*kr̥̄* 2 "commemorate" (new, 6×) `הזכיר`, with *carkŕ̥tya* `ראוי־להזכרה`; √*turaṇy* (new) `שעט`;
  *táturi* / *vr̥tratúr* `מכניע` / `מכניע־וְרִטְרָה` (one Hebrew for the √*tur* pair; `מכריע` is *tárutra*'s);
  *medhayú* `השואף ללשד־הזבח` (*médha*, with Grassmann and Jamison); *jánya* `שושבין` (the wedding sense, said at
  4.38.6c; elsewhere `בן־העם`); *aṅkasá / áṅkas* `כיפוף` (`עיקול` is *hvára*'s, 2.2.4b); *urvarā́* / *urvarāsā́* `ניר` /
  `זוכה־הניר` (`מזרע` was blocked by the זרע gate, rightly); √*bandh* `כפת` (§5.4). 4.38.7b copies 7.19.2b with the
  person changed (`בבקשו … בגופו`: the horse, not Indra; the one listed repeated-line difference, justified at the line).
- **4.40.5 = Kaṭha 5.2** copied from `annotated-KU2.rtl.md` pāda by pāda (the RV ends on *r̥tám* `הסדר`; the Kaṭha adds
  *br̥hat* `הגדול`).
- **Indra and Varuṇa (4.41–4.42):** Varuṇa's sovereign words as Book 7: *kṣatríya* `בעל־השלטון` (7.64.2b), *rāṣṭrá*
  `ממלכה`, √*rāj* `מלך`, *asuryà* `אדנות`, *krátu* `רצון`, *upamá* `עילאי`; *vavrí* (new) `כיסוי`; *ardhadevá* (new)
  `חצי־אֵל`. **Speakers:** quotation marks for the 1st-person speeches (1a–4b; 5a–6d), headings only where the source
  names the speaker ("אני המלך וַרוּנָה", "בעל־השפע, אני, אִינְדְּרָה"); 3a keeps the bare "אני – אִינְדְּרָה, וַרוּנָה"
  (speaker disputed: Jamison); 4cd third person, outside the quotation; 7 unattributed. *dhārayanta* passive
  (Geldner, Jamison); *vr̥tā́ḥ* 5b `החסומים` (Jamison, √*vr̥* 1; Zurich √*vr̥* 2); 1c/2c *sacante* plural (Zurich's DU is
  a slip). 4.41.4b ní √*vadh* with *vájra* as object `הנחיתו` (a sense split, said at the line: Book 7 `קטל`);
  4.41.2d *vā* = *vām* (Renou, Jamison).
- **Aśvins (4.43–4.45):** Book 7's vocabulary (*mā́dhvī* `בעלי־הדבש`, *dasrá* `עושי־הפלאות`, Sūryā `סוּרְיָא`, Nāsatya);
  4.44.7 copies 4.43.7; 4.44.5c copies 7.69.6d (with its Yama escape); 4.44.4d follows 7.75.6d (`תעמידו אוצר לאיש
  המכבד`); 4.44.3c *vanúṣe* personal with Geldner (`למען חומד`, Book 7's *vanús*); new: *dŕ̥ti* `נאד` (7.89.2b),
  *bhurájanta* `נקלים` (Jamison's √*bhr̥jj*), *ghr̥ṇá* `שרב` (`חום` is *ghraṃsá*'s), *yā́na* `רכב`, *uhū́* `*הקוראים
  "אוּהוּ"*`, *ākenipá* `*השותים־מקרוב*`, *niktáhasta* `רחוץ־הידיים`, *purubhū́* `רבי־המקומות`, Rasā `רַסָה` (10.121).
- Mood (§11.45): 3rd-person imperatives without `נא` (`יהיו`, `יובילו`, `יתלוו`, `תבוא`); optatives and the 1st person
  with `נא` (`נהיה נא`, `נקרא נא`, `תחלוב נא`, `נזכיר נא`).

### Open decisions for the user
- 4.42.3a "אני – אִינְדְּרָה, וַרוּנָה": Varuṇa claiming to be Indra (Jamison), Renou's Indra, or the human king
  claiming both (Schmidt) – the line keeps the three bare words.
- 4.42.8b *daurgahá*: "the son of Durgaha" (Purukutsa captive, the later tradition) or a horse (Jamison's
  Aśvamedha reading) – `בן־דּוּרְגַהָה` with both in the note.
- 4.38.4d is italic throughout (Jamison: "the most baffling of all").

### Progress log
- Drafted and saved one hymn at a time (4.37 → 4.48): reading, `tr`, Jamison, spec, generate, `fill`, `verify`.
- Pass (a) fidelity: added words put into `( )` (4.41.9d `כ(סוסות)`, 4.47.2a `ו(אתה)`); 4.41.5a `(אוהביה)` dropped (5b
  has the word); 4.42.6abc read as one clause (Jamison's subjunctive *mamádan*); intros trimmed to the lines' words
  (4.38 "king of the Pūrus", "every stanza", "like a thief"; 4.39 "in battle"; 4.40 "mane"; 4.48 "night and dawn").
- Pass (b) consistency: the lexmap script found `מכריע` (*tárutra*), `עיקול` (*hvára*), `לזכייה` (*saní*) – all
  replaced; √*yu* 1 aligned to `חבר`; Rasā without the article; *vájra* spelled `וַגְ'רָה` as in 4.16–22.
- Pass (c) Hebrew: the generated `translation-RV4.37…48.rtl.md` read through.
- `verify RV4.37-48 --strict`: **0 problems**, 1 repeated-line difference (4.38.7b, justified); `check_bible_quotes.py`
  on the part's 36 files: **0 problems**.

### The text on its own terms
- The Ṛbhus' hymn ends the cycle with what the craftsmen-gods gave: wealth, a horse, open paths; the horse is to be
  "cut" for a great gift-giving (4.37.8d) – the gods' share and the patrons' gifts are one economy.
- Dadhikrā is a real horse made a god: the Pūrus' racehorse, given by Mitra and Varuṇa to king Trasadasyu (4.38.1–2,
  4.39.2, 5). The hymns watch him as spectators at a race: the crowd "intoxicated" (3b), the hue-and-cry "as after a
  thief" (5ab), the garland "like a groomsman's" (6c), dust over the eyebrows (7d), the thousand who cannot stop him (8cd).
- 4.39 is a formal *praśasti*: one verb (√*kr̥̄* "commemorate") runs through it and returns in the last stanza – the
  praise itself is the act.
- 4.40 shows the poet's craft at its most playful: invented words and rhymes for speed (*dravó dravaráḥ*, *turaṇyasát*,
  intensives), the horse suddenly bound and whipped (4ab), then eight "sitting" words and four "born" words – total
  stillness – ending on *r̥tám*, the order (Jamison).
- 4.42: two gods each say "I": Varuṇa the king of the order (the kingdom, the holding of heaven), Indra the warrior
  of contests and dust; and a human mother, Purukutsānī, receives a son "half-god" through the seven seers' sacrifice.
- The Aśvins' hymns turn on questions answered by a chariot (4.43.1–2: only the Aśvins have the chariot Sūryā chose)
  and on honey: the honey-skin on the chariot, honey-drinking mouths, geese and flies at the pressings (4.45).
- Vāyu drinks first (4.46.1c *pūrvapā́*): the ritual order of the morning pressing is told as the god's privilege; his
  horses are "yoked by thought" (4.48.4a).

### Key parallels
- 4.42.8d, 9d – "half-god", a king born to a human mother by the gods' gift: `הֵמָּה הַגִּבֹּרִים אֲשֶׁר מֵעוֹלָם אַנְשֵׁי הַשֵּׁם` (בראשית ו:ד) [divergence] – a shared motif of cultures that never met; here no union of gods and women: the
  son is a sacrifice's reward, and "half-god" is a title of honour.
- 4.40.5 – the "goose seated in the bright" is the same stanza in two corpora (RV 4.40.5 = Kaṭha 5.2): the Rigveda's
  stillness after the race became the Upaniṣad's self.

### Proposals for the shared renderings
- **§8, F17 (as fixed here):**

| F | Source (folded regex) | Hebrew (regex on the unvocalized line) | Lines |
|---|---|---|---|
| F17 | `vayav a candrena rathena` | `רוח הנה במרכבה הבהירה` | RV 4.48.1c, 2c, 3c, 4c (the Vāyu refrain, pāda c; translator 6) |
| F17b | `yahi sutasya pitaye` | `בוא לשתיית הסחוט` | RV 4.48.1d, 2d, 3d, 4d (pāda d) |

- **§5.9, the F17 row:** revise the draft to the strings above (`הסחוט`, not `הנסחט`: *sutá* is `הסחוט` in Books 7, 2,
  3; `הנה` / `בוא` each in its own pāda; no name in parentheses inside a refrain).
- **New recurring words:** √*kr̥̄* 2 "commemorate" `הזכיר` (*carkŕ̥tya* `ראוי־להזכרה`); √*turaṇy* `שעט`; *táturi*
  `מכניע` (with *vr̥tratúr* `מכניע־וְרִטְרָה`); *kṣatríya* (RV) `בעל־השלטון` (7.64.2b; AB keeps `קשטריה` for the class);
  *ardhadevá* `חצי־אֵל`; *vavrí* `כיסוי`; *urvárā* `ניר`; *dŕ̥ti* `נאד`; *índrasārathi* `שאִינְדְּרָה נהג־מרכבתו`;
  *pūrvapā́* `השותה־ראשון`; √*yu* 1 `חבר` (√*yu* 2 keeps `הסיר`).
- **Names (§3.1, "(RV 4)", or files only):** Rasā `רַסָה` (10.121.4b; files only – the regex would catch *rasā́*
  "juice"); Daurgaha `בן־דּוּרְגַהָה`; the Ājamīḷhas `בני אָגַ'מִילְהָה`; Pūru `פּוּרוּ` (files only, §11.10).
- **For the consistency pass:** *abjā́*, *r̥tajā́* `הנולד מן המים / הסדר` (4.40.5d = KU 5.2b) against Book 7's
  `ילוד־המים`, `ילידת־הסדר` – align both copies together, or record the split; *ī́vant* `כאלה` (4.43.3a, "such") against
  7.56.18c `רב כל־כך`; *daurgahá*; Trasadasyu is translated in 7.19.3c (`המבהיל את הדסיו`) but transliterated in Book 4
  (§3.1) – align 7.19.3c or record it; *sudhī́* / *svādhī́* (reviewer 4) not met here.

### Lessons for the guidelines
- **Draft the פירוק from a spec, not by hand:** a one-line "gloss | Hebrew" list per pāda, merged by script with
  `data`'s form, lemma and grammar, made a count or order mismatch an error before the file was written, and kept
  every Hebrew in `("…")` identical to the line.
- **Check one Hebrew per lemma both ways by script before the hand-off**: the reverse check (my Hebrew → every other
  lemma that holds it) found three collisions the forward `lexmap` could not (`מכריע`, `עיקול`, `זכייה`).
- **A refrain's copies must be identical, so a first-occurrence device (a name in parentheses) belongs outside the
  refrain**: put it in the note or at the god's first occurrence in another line.

### Review (reviewer 6)
All 341 pādas of 4.37–4.48 read against `data` (Zurich) and Jamison's notes
(`../../sources/Jamison--Rigveda-commentary/IV-9-25-26.txt`, quoted only from that file); `lexmap` spot-checks of the
part's lemmas against Books 7, 2, 3 and 4.1–36. **4 lines fixed** (with their פירוק and notes), 1 פירוק fixed, 1 heading and 4 intros corrected:

| label | before | after | why |
|---|---|---|---|
| 4.39.1c | `השחרים המפציעים` | `השחרים המפציעות` | *uṣás* is feminine; Book 7 makes `השחרים` feminine (7.76.7b `המפציעה`, 7.78.3b, 7.79.2b) |
| 4.40.3b | `כנוצות עוף – … אחריהן` | `כנוצת עוף – … אחריה` | *parṇám* is singular (10.18.14b `כנוצת`); Jamison's collective reading is given in the note |
| 4.41.9b; 9c | `הלכו, אליכם` / `אליכם עמדו` | `הלכו אליהם` / `אליהם עמדו` | stanza 9 has no *vām*: *úpa* points to Indra and Varuṇa of 9a, in the 3rd person (*īm* in 9c); a note added at 9b |
| 4.38.10b (פירוק) | `("באורו")` | `("באור")` | the פירוק must match the line |
| 4.42, heading of 5–6 | `"אני אִינְדְּרָה, בעל־השפע"` | `"בעל־השפע, אני, אִינְדְּרָה"` | the line's own words and order (5c) |
| intros 4.40, 4.43, 4.46, 4.48 | 4.40.3b quoted in the old wording; `הנהר ורַסָה "יוצק(ים)…"`; `לסחיטת הבוקר`; `וסוסיו … באות` | the new 3b; `הנהר "עם רַסָה – יוצק…"`; dropped; `"זו אחר זו – … – נמתחו"`, `שיובילו אותו` | a quotation must be the line's words; the intro says no more than the lines |

Checked and kept: F17 / F17b – 4.48.1c–4c and 1d–4d identical, and their פירוק identical; 4.40.5 = KU 5.2 pāda by pāda
(the Kaṭha adds `הגדול`), so the Kaṭha file is unchanged; 4.44.7 = 4.43.7; 4.42 – quotation marks only around the
1st-person speeches (1a–4b, 5a–6d), 4cd (3rd person, *prathayat*) and 7 (2nd person to Indra) outside them;
4.37.4a `הייתם` (Jamison: "Since you have become/are"); 4.39.4a `(הזכרנו)` (Jamison supplies √*kṝ*); 4.43.4c–d (Jamison's
construal); 4.45.1c `זוג … שלושה` (Jamison: "the three who form a pair"). No reserved word in the lines, notes or intros.

Rulings left for the coordinator:
- 4.42.6a *cakaram* `עשיתי`: Zurich has a subjunctive; Jamison allows "I will do all these things" – the line keeps the
  preterite of the standard translations.
- 4.41.4d *mimāthām* (impf.) `מדדתם … !` – a past with an exclamation mark; an imperative reading would change the line.
- 4.38.1a *dātrā́ … pū́rvā* (pl.) `שי קדמון`: `שי` is collective in the corpus (7.56.21a, 3.36.9c); `מתנות קדומות` would split the lemma.

Checks: `build RV4.37-48`; `verify RV4 --strict` – 0 problems, 1 repeated-line difference (4.38.7b, justified);
`check_bible_quotes.py` on the part's 36 files – 0 problems.

## RV4.49–4.58 (part 7: Indra and Bṛhaspati, the purohita king, the Dawns, Savitṛ the Impeller, the All-Gods, Heaven and Earth, the lord of the field and the furrow, the ghee and its riddle; translator 7, Round 10 run 1)

### Scope
RV 4.49–4.58, **316 pādas** in 10 hymns: 4.49 (Indra–Bṛhaspati, 18), 4.50 (Bṛhaspati, 44), 4.51 (the Dawns, 44), 4.52
(Dawn, 21), 4.53–4.54 (Savitṛ, 28 + 24), 4.55 (All-Gods, 37), 4.56 (Heaven and Earth, 25), 4.57 (the agricultural gods,
31), 4.58 (the ghee, 44). Ten annotated files, ten intros, built (`build RV4.49-58`). The book is now drafted to its end.

### Sources consulted
`data` (Zurich), `freq RV4.49-58`, `lexmap` (a full dump, checked by script both ways against Books 7, 2, 3, 4 – translator
6's scratch scripts reused), `gra` (*phaligá*, *śunāsīra*, *lā́ṅgala*, *sī́tā*), `mw` (*phaliga*, *kīnā́śa*, *varatrā́*),
`grep --all` for every new Hebrew word; Book 2's Brahmaṇaspati hymn 2.24 (*valá* `וָלָה`, *avatá* `באר`, *úd* √*aj*
`גירש החוצה`, √*dham* `נפח`) and Book 7's Dawn and Savitṛ hymns (7.38, 7.45, 7.75–7.81; *prasavá* `האצה`). `tr` after
each reading; **Jamison's commentary** (`../../sources/Jamison--Rigveda-commentary/IV-9-25-26.txt`, lines 6414–7010) read
after my own reading of each hymn and quoted only from that file. Bible: Gen 1:1, Gen 2:5, Ezek 1:6 printed with
`check_bible_quotes.py --show`.

### Decisions
- **Bṛhaspati (4.49–4.50):** the dual dvandva *índrābŕ̥haspátī* `אִינְדְּרָה ובְּרִהַסְפַּתִי` (as *índrāváruṇā* `אינדרה
  וורונה`); the headless "Vāyav Indraś ca" *índraś ca* (4.49.3b, 4.50.10a) kept bare `ואִינְדְּרָה` with Jamison's note.
  The Vala vocabulary of 2.24: *valá* `וָלָה`, *úd* √*aj* `גירש החוצה`, √*dham* `נפח`, *avatá* `באר`; *ūrvá* `מכלאה`;
  √*taṃs* middle with *abhí* `הסתערו (אל)` (a sense split from 4.23.5d `טלטלו`, said at the line); *phaligá* `המיכל (?)`
  (Grassmann "Behälter"). 4.50.7–9 the king and his **brahmán** (m.) `כוהן־הנוסח` (the corpus's word); *prátijanya* /
  *sájanya* `המתנגדים` / `בני־עמו` (AB 8.26); *puró dadhire* `בראש שמו` with Jamison's purohita note. Copies: 3d = 7.101.4d,
  6b = 2.35.12b, 6d = 10.121.10d, 11c = 7.64.5c, 11d = 7.97.9d; 11b follows F14d in the dual (`יחד – יהי רצונכם הטוב הזה
  עמנו`).
- **Dawn (4.51–4.52):** *uṣás* `שחר` / pl. `השחרים` with feminine agreement (Book 7); *divó duhitár* `בת / בנות השמים`;
  √*vas* `הפציע`; *vi-bhā* `הזורחות לרווחה`; ví √*vr̥* `פתח` (4.51.2d, 4.52.6b, 4.54.2c); *raśmí* "rays" kept `מיתרים`
  (Book 7, 7.77.3c); √*jar* "awake" `ניעורות` (4.51.8d; Zurich's √*gr̥̄* rejected, as 7.68.9a); *citayanta* `מאירות`
  (Jamison: "make perceived"); *yā́ma* `מסע` with a name licence (Yama); Navagva, Daśagva, Aṅgira transliterated.
- **Savitṛ (4.53–4.54):** √*sū* "impel" `האיץ` through both hymns (Book 7's `הָאֵץ`, *prasavá* `האצה`, *prasavītár*
  `מאיץ`); *sávīman* `האצה`; *drāpí* `מעיל` (`גלימה` is *átka*'s); *prajā́pati* as Savitṛ's epithet keeps the §3.1 name
  `פְּרַגָ'אפַּתִי` (the verifier requires it; the note says it is an epithet here); práti √*muc* middle `לובש` (a sense split
  from `שחרר`, said at the line). 4.54.3 – the key case: *ácitti* `חוסר־הבחנה`, *ánāgas* `חסר־אשמה`, *suvatāt* `האץ` with
  Jamison's reading ("impel us to be without offense"); `(משהו)` for the missing object (Jamison: supply *ā́gaḥ*); **no
  word of the roots of §7.4 in lines, notes or intros** (an intro's "מודים" was removed at pass (c)). *jīvitá* `ימי־חיים`
  (`חיים` is *ā́yus*'s); *śréṣṭha* `המעולה ביותר` (`הטוב ביותר` is Book 7's *vásiṣṭha*).
- **All-Gods (4.55):** 1b copies 7.62.4a (`שמים ואדמה, אַדִיטִי – חַלְּצוּ נא אותנו`); *trātár* `מחלץ`, *varūtár* `סוכך`;
  *vidhātár* … ví √*dhā* `הקובעים … קבעו` (as 4.51.6b); *mitríya* `של הרֵעוּת` (the *mitró mitríyāt* play in the note);
  *áhi budhnyà* `הנחש של המעמקים` (the gate licenses *áhi*); *iṣṭá* `המבוקשים` (as *iṣṭí* `המבוקש` 4.4.7d; Jamison's √*yaj*
  in the note); *gharmásvaras* `בעלות־קול־החלב־החם`; *vasavyà* `הטובה` with a gate licence (as 2.13.13b).
- **Heaven and Earth (4.56):** 4d is F16d character for character; 3c copies 4.42.3b; √*rū* `נהם` (4.56.1d, 4.58.3c
  intensive `נוהם ונוהם`; √*krand* keeps `שאג`); *ūhyā́the* `הובלתם` with Geldner (√*vah*), Zurich's √*uh* in the פירוק.
- **The lord of the field (4.57):** §5.9 as pre-set – *kṣétrasya páti* `אדון השדה`, *sī́tā* `תֶּלֶם` (Grassmann: "Furche";
  a goddess, vocalized), *lā́ṅgala* `מחרשה`, *śunám* `למזל` (12×; Jamison: adverbial acc.), 8d the noun `מזל`,
  *bhū́mi* `אדמה` (gated, licensed). New: *śúnāsīrau* `שׁוּנָאסִירָה` (transliterated as one dual name; Grassmann: *sīra*
  the plough personified, *śuna* the prosperity-maker); *phā́la* `להבי־המחרשה`; *kīnā́śa* `האיכרים`; *vāhá*
  `בהמות־המשיכה` (KU's *vāhá* `הרכבים` is the vehicle); *varatrā́* `רצועות־העור` (`רצועות` is *yóktra*'s); *áṣṭrā*
  `מלמד` (Vd 2); √*kr̥ṣ* `חרש`; *hitá* (1b) `מוצב` with Jamison's supplied *mitréṇa* `(בעל־ברית)`.
- **The ghee (4.58):** *ghr̥tá* `חמאה מזוקקת`; *ghr̥tásya dhā́rāḥ* `זרמי החמאה המזוקקת` in 5–10; the riddle 3ab keeps every
  number and body word (`ארבע קרניים, שלוש רגליים לו, / שני ראשים, שבע ידיים לו`), √*vam* `הקיא` (2d) kept blunt
  (Jamison); Yāska's ritual reading and Patañjali's grammatical one only in the note, as later tradition. *vená* `העורג`
  (√*ven* `ערג`); *vetasá* `גומא` (`קנה` is *naḍá*'s); *śūghaná* italic `*המכים־המהירים*` (Jamison's placeholder);
  *vā́tapramī* `מפרי־הרוח` (√*mī* `הפר`); *sámana* `כנסים` (7.2.5d); *samithá* `חבירה` (Jamison "joining"; `עימות` /
  `מפגש` are taken – a sense split, said at the line).
- Mood (§11.45): 3rd-person imperatives without `נא` (`יהיו`, `ישימו`, `יגדיל`, `תושיט`); optatives and the 1st person
  with `נא` (`יהיה נא`, `נהיה נא`, `ישבח נא`, `ירחיב נא`, `נשיג נא`); the future imperatives *rákṣatāt* (4.50.2d) and
  *suvatāt* (4.54.3d) noted.

### Open decisions for the user
- 4.54.3a `(משהו)` – Jamison supplies *ā́gaḥ* ("If we have committed an offense"); `(אשמה)` would say it outright.
- 4.55.6 – Jamison: "close to impenetrable"; the line follows Zurich and Geldner (watery gods, `המבוקשים`); his reading
  (watery oblations, √*yaj*) is in the note.
- 4.57.5 *śúnāsīrau* transliterated as one name `שׁוּנָאסִירָה`; a translated pair ("המזל והמחרשה") is the alternative.
- 4.53.2a *prajā́pati* as Savitṛ's epithet carries the name `פְּרַגָ'אפַּתִי` because the §3.1 row requires it; a licence
  and the translation `אדון הצאצאים` would be truer to the line.

### Progress log
- Drafted and saved one hymn at a time (4.49 → 4.58): reading, spec, generate, `fill`, `verify`, then `tr` and Jamison,
  fix, intro. The פירוק bullets were generated by translator 6's scratch script from `data` and a hand-written gloss |
  Hebrew list per pāda (count and order checked by script).
- Pass (a) fidelity: 4.50.2b (*naḥ* dative "for us", not "on us"; `הסתערו אל` with Geldner); 4.51 words in their own
  pādas; 4.57.3d an added `ו` dropped; *suvási* (4.54.2b) parsed 2nd sg. against Zurich's PL; 4.57.5c *siñcatam* as an
  imperative.
- Pass (b) consistency: the two-way lexmap script found 14 collisions, all replaced: `גלימה` (*átka*), `תופס` / `יתפוס`
  (√*grabh*; √*i* 2 now `משתלט` / sám `יקבץ`), `הטוב ביותר` (*vásiṣṭha*), `חיים` (*ā́yus*), `בתווך` (*antár*), `בתוך יום`
  → `מיד` (*sadyás*, Jamison's ring 5b/7d), `מהרהרים` → `הוגים` (7.90.4b), `האֵלִים` → `האלוהי` (*daívya*), `הנחשקים`
  (*kāmya*), `הרצועות` (*yóktra*), `לראייה` → `לסקירה` (√*cakṣ*, 4.16.4c), `זורמים` (√*sr̥*), `במורד` (*nimná*), `החגיגות`
  → `הכנסים`, `במפגש` (*saṃgá*); gate and name licences: *yā́ma* (Yama), *bhāgá* (Bhaga), *vasavyà* (`טוב`).
- Pass (c) Hebrew: the generated translation read through; `אֶל` vocalized where *deva* is near; the 4.54 intro's "מודים"
  (a confession idiom) replaced by the line's own words.
- `verify RV4.49-58 --strict`: **0 problems, 0 repeated-line differences**; `check_bible_quotes.py` on the part's 30
  files: **0 problems**.

### The text on its own terms
- Bṛhaspati is the word made a god: he props the earth's ends apart "with roaring" (4.50.1), blows away the darkness and
  breaks Vala "with roaring" (4.50.4–5) – the Aṅgirases' cave-myth told of the formulation; in 4.50.7–9 the god becomes
  the king's *brahmán*, who "goes first" before the king, and the gods help the king who helps him: the purohita
  institution read back into the myth (Jamison).
- 4.51 is an omphalos hymn: "which of them is the ancient one?" (6a) stands in the middle, and the dawns "are not told
  apart – of like form, unaging" (6d): the sameness of every morning is the wonder (Jamison).
- Night is the dawns' sister (4.52.1b); dawn opens "the doors of the pen of darkness" (4.51.2c) – the Vala cave again,
  as light: the cows are the dawn's rays.
- Savitṛ, "the Impeller", sets the world moving at dawn and lays it to rest at night (4.53.3d); he gives the gods
  immortality and men "lifetimes one after another" (4.54.2). The one plea in the middle (4.54.3) is to be "impelled" to
  be without fault for what was done "through thoughtlessness … through weak skills, through excess (of strength),
  through human nature" – error as weakness and ignorance, the cure his cosmic power to set things back in balance.
- 4.55 asks "who is your rescuer?" and answers with a catalogue of protectors, ring-wise (Jamison).
- Heaven and Earth stand "in the beamless place" (4.56.3d): a craftsman "begot" them and set them going together.
- 4.57 is a ploughing charm: "luck" on every part of the work – oxen, men, plough, straps, goad, ploughshares, ploughmen
  – and the furrow herself addressed as a goddess who should yield milk "the next year and the next".
- 4.58: the ghee is a wave of honey from the sea, the "secret name" and "tongue of the gods"; the riddle-bull of four
  horns, three feet, two heads and seven hands asks the hearer to solve it; the streams flee "like wild animals from the
  hunter" and come to the fire "smiling, like girls to the festivals".

### Key parallels
- 4.56.3b – "who begot these Heaven and Earth": `בְּרֵאשִׁית בָּרָא אֱלֹהִים אֵת הַשָּׁמַיִם וְאֵת הָאָרֶץ` (בראשית א:א) [shared] – a
  shared motif of cultures that never met; here √*jan* "begot", an unnamed craftsman, and no `ברא`.
- 4.57.8a – the ploughing of the *bhū́mi*: `וְאָדָם אַיִן לַעֲבֹד אֶת הָאֲדָמָה` (בראשית ב:ה) [shared] – earth, rain and the one who
  works it; here the gods plough with the men.
- 4.58.3 – the bull of numbers: `וְאַרְבָּעָה פָנִים לְאֶחָת וְאַרְבַּע כְּנָפַיִם לְאַחַת לָהֶם` (יחזקאל א:ו) [divergence] – a creature of
  counted members that is a sign, not an animal; in Ezekiel a vision of glory, here a riddle to be solved.

### Proposals for the shared renderings
- **§3.1 names ("(RV 4)" or files only):** Śunāsīra `שׁוּנָאסִירָה` (dual, 4.57.5a, 8d); Sītā as the furrow-goddess `תֶּלֶם`
  (a common noun used as a name – files only); Navagva `נַוַגְוָה`, Daśagva `דַּשַׁגְוָה` (4.51.4c; 10.14.6a has
  `הַנַּוַגְוָה`); Aṅgira (sg.) under the Aṅgiras row `אַנְגִּירַס`; a licence for Prajāpati as an epithet (4.53.2a).
- **§5.9:** confirm *sī́tā* `תֶּלֶם`, *lā́ṅgala* `מחרשה`, *śunám* `למזל` (and the noun `מזל` in 4.57.8d), *ghr̥tá*
  `חמאה מזוקקת`, *kṣétrasya páti* `אדון השדה` – all used as pre-set.
- **New recurring words:** √*sū* "impel" `האיץ` (confirm across Books 7, 4: *savá*, *sávīman* `האצה`, *prasavītár*
  `מאיץ`); √*rū* `נהם` (7.101.1d `שואג ושואג` collides with √*krand* `שאג` – for the consistency pass); *brahmán* (m.)
  `כוהן־הנוסח`; *phā́la* `להבי־המחרשה`; *kīnā́śa* `איכר`; *vāhá* (draught animal) `בהמת־משיכה`; *áṣṭrā* `מלמד`;
  *drāpí* `מעיל`; *jīvitá* `ימי־חיים`; *śréṣṭha* `המעולה ביותר`; *vetasá* `גומא`; √*vam* `הקיא`; *sámana* `כנס`.
- **For the consistency pass:** *ūrvá* and *vrajá* both `מכלאה` (Books 7, 3, 4); *yajatá* / *yájatra* / *yajñíya* all
  `ראוי לזבח`; *aktú* / *kṣapā́* / *kṣáp* all `לילה`; √*naś* and √*aś* both `השיג` (and √*āp*); *yā́ma* `מסע` (4.51.4b)
  against 7.69's *yā́ma* `נסיעה`; *samāná* `הזהות` (4.51.9a) against 4.5.7a `אותו האחד`.

### Lessons for the guidelines
- **Reuse the previous translator's scratch generator**: a spec of "gloss | Hebrew" per pāda made ten hymns (316 pādas)
  safe to save one at a time, and every count or order error stopped the file before it was written.
- **Run the two-way lexmap check before the hand-off, not after**: 14 collisions in this part were found only by the
  reverse direction (my Hebrew → other lemmas), several of them words that "sound right" (`גלימה`, `חיים`, `תופס`).
- **§7.4 creeps into intros through verbs of speaking** ("the poets admit / confess"): describe a plea by quoting its
  own words.

### Review (reviewer 7)
All 316 pādas of 4.49–4.58 read against `data` (Zurich) and Jamison's notes
(`../../sources/Jamison--Rigveda-commentary/IV-9-25-26.txt`, quoted only from that file); a two-way `lexmap` check
(script) of every lemma of the part against Books 7, 2, 3 and 4.1–48. **13 lines fixed** (with their פירוק and notes),
2 פירוק fixed, 1 heading and 5 intros corrected:

| label | before | after | why |
|---|---|---|---|
| 4.49.2a | `הזה מוּצָק לכם סביב` | `הזה נוצק לכם סביב` | `מוצק` is √*dr̥h*'s ("firm", 4.17.10d); √*sic* passive as 4.1.19d `הנוצק` (intro too) |
| 4.51.4b | `יהיה נא המסע שלכן` | `תהיה נא הנסיעה שלכן` | *yā́ma* is `נסיעה` in Books 7 and 3 (7.56.6a, 7.69.2d, 3.53.19d); the name escape now names its word |
| 4.51.5d | `– לנוע, את החי` | `– לנדוד, את החי` | *carátha* `לנדוד` (4.18.10c, 4.36.3d); √*car* `נדד` in this hymn |
| 4.52.1a; 5a | `מולנו` | `לקראת (עינינו)` | the suffix was added outside `( )`; Book 7's *práti … adarśi* (7.81.1a, 7.78.1a) |
| 4.52.6a | `את, שמילאת` | `(את) שמילאת` | the pronoun is added |
| 4.53.2a | `פְּרַגָ'אפַּתִי של ההוויה` | `אדון־הצאצאים של ההוויה` | an epithet of Savitṛ (*prajā́* `צאצאים` as 4c); `[היתר שם: פְּרַגָ'אפַּתִי – *prajā́patiḥ* …]` in its notes |
| 4.54.2a | `הראויים לזבח` | `לראויי הזבח` | *yajñíya* is `ראוי הזבח` in Books 7 and 3 (7.39.6a); `ראוי לזבח` is *yájatra*'s |
| 4.54.5c | `כפי, כפי שהם` | `כפי, כפי ש(הם)` | the pronoun is added |
| 4.55.7d | `יכולים אנו להפר` | `ראויים אנו להפר` | √*arh* `ראוי` (2.14.2d, 4.47.2b) |
| 4.56.7b | `עוברות, מעבירות` | `עוברים, מעבירים` | Heaven and Earth are masculine in 6a–7a (`מטהרים`, `הגדולים … אתם`) |
| 4.57.6a | `פני הנה` | `פונה הנה` | *arvā́cī* is an adjective, not an imperative (Books 7, 3 `פונה הנה`) |
| 4.58.2b | `נחזיק אותו` | `נחזיק (אותו)` | the object (*nā́ma* of 2a) is added |
| 4.50.2d; 4.51.3a (פירוק) | *yónim*, *bhojā́n* tagged as verbs | `זכר יחסת המושא`, `זכר רבים יחסת המושא` | Zurich ACC |
| 4.54, heading of 4–6; intro | `התקנה של סַוִיטָר` | `אין להפר`; the line's words | *vratám* is Jamison's supply, not in the line |
| intros 4.49, 4.53, 4.56, 4.58 | `מוּצָק`; –; `כי הן "מטהרים"`; `באים אל אַגְנִי "כמו עלמות…"` | `נוצק`; 2a quoted; `הם "מטהרים"`; `"כמו אל הכנסים – הנערות" "אל אַגְנִי", "כמו עלמות…"` | the new lines; no causal link the lines lack; Agni is in 8b, not in the 9a simile |

Checked and kept: 4.56.4d = F16d character for character; 4.58.3 keeps every number and body word (four horns, three
feet, two heads, seven hands, three times bound) and Yāska / Patañjali stay in the note as later tradition; 4.54.3 –
no root חטא, no `פשע`, `סליחה`, `וידוי` or confession idiom in the lines, notes, heading or intro (`(משהו)`,
`חוסר־הבחנה`, `חסרי־אשמה` as Book 7); √*rū* `נהם` / √*krand* `שאג` – Books 7, 2, 3 give `שאג` to √*krand* (2.11, 2.42,
3.26, 7.5, 7.20, 7.36), so this part's √*rū* `נהם` (as 2.11.10a) and √*krand* `שאג` (4.50.5d) stand.

Rulings left for the coordinator:
- *ūrvá* / *vrajá* `מכלאה` (4.50.2c, 4.51.2c, 4.58.5b): both lemmas carry `מכלאה` in Books 7, 2 and 3 (*ūrvá* 8×, *vrajá*
  4×) and have no other Hebrew there – no change inside this part removes the collision without a split.
- *yajatá* / *yájatra* `ראוי לזבח` (4.56.2a, 4c): the same in Books 7, 2, 3 (*yájatra* ≈ 20×, *yajatá* 8×); 4.56.2a
  copies 7.75.7b's pattern (`ראויה לזבח עם הראויים לזבח`), so it is kept.
- √*naś* / √*aś* / √*āp* `השיג` (4.51.7d, 4.58.1b, 11d): all three carry `השיג` throughout Books 7, 2, 3; each line here
  follows its lemma's use there.
- Older collisions met but not of this part: *gaurá* / *mahiṣá* `תאו` (Books 7, 2); √*sru* "flow" `זרם` (7.49.2a) against
  √*sr̥* (4.58.6a keeps `קולחים`); *purāṇá* `הקדמונה` (4.51.6a, as KU 2.12a) against 4.18.1a `העתיקה`.
- 4.52.2c, 3a *sákhā* `חברה` reads like *saṃsád* `חֶבְרָה` (4.1.8d) – a homograph, not a lemma clash; vocalize if wanted.

Checks: `build RV4.49-58`; `verify RV4 --strict` – 0 problems, 1 repeated-line difference (4.38.7b, justified);
`check_bible_quotes.py` on the part's 30 files – 0 problems.

## Consistency pass (Round 10 run 1)
One Hebrew per lemma across Books 7, 2, 3 and 4 (★), on the model of Book 3's pass. Method: `lexmap`, then a scratch
script over the פירוק bullets of every `annotated-RV7.*`, `RV2.*`, `RV3.*`, `RV4.*` file (each segment tied to its Zurich
lemma with the homonym number), the Hebrew reduced to stems (prefixes ו ה ב ל כ מ ש, `את`, inflection folded): every Book-4
occurrence whose stem is absent from the earlier books' renderings (292 lemmas in a loose pass), or matches only a
minority of them, was read against its line; most were inflection, particles, preverb senses and Zurich homonyms folded
together. The reverse pass (one Book-4 Hebrew stem for several lemmas) was read the same way. Before each new word:
`grep --all`. Jamison (`../../sources/Jamison--Rigveda-commentary/IV-9-25-26.txt`) read for the 35 lines of 4.1–4.32
that carry italics or `(?)`; every "Jamison:" / "ג'מיסון:" quotation in the book checked by script against the file.
**19 `>` lines changed, all in Book 4** (none in Books 7, 2, 3), each with its פירוק and notes, and the intros of 4.17,
4.21, 4.29, 4.31 (ההקשר), 4.32; no changed line is a repeated line (F16, F17 and the `data` copies untouched). `build RV4`;
`verify RV4 --strict`: 0 problems (the one known repeated-line difference, 4.38.7b); `check_bible_quotes.py`: 0.

| Line | Before | After | Why |
|---|---|---|---|
| 4.16.9b, 4.29.4a | `המתחנן` | `הנזקק` | √*nādh* "be in need": `התחנן` is √*yā* 2's (§11.45); `נזקק` is free in the Vedic corpus (`grep --all`: only Akkadian and Egyptian texts) |
| 4.17.3c | `הכה את וְרִטְרָה` | `קטל את וְרִטְרָה` | √*vadh* `קטל` (7.46.4a; 4.30.8d, 15b, 18c); Vr̥tra is killed – no "strike" sense. 4.41.4b `הנחיתו` (the vajra as object, "hurl down") kept by sense, as its note says |
| 4.2.14d, 4.21.8d | `טובי־ההגות` | `טובי־העיון` | *sudhī́* collided with *svādhī́* `טובי־ההגות` (7.2.5a, 2.28.2b, 3.8.4d, 4.3.4b); `עיון` is free |
| 4.30.5a | `המשתוללים` | `המתפרצים` | √*r̥ghāy* `התפרץ` (2.25.3a, 4.17.2c, 4.38.8b; *ŕ̥ghāvan* 4.24.8a); `משתולל` is *rup*'s (4.5.7d) |
| 4.4.7d | `זה המבוקש!` | `זה החיפוש!` | *iṣṭí* `חיפוש` (Books 7, 2; 4.6.7b); `המבוקש` stays *ākāyyà*'s (4.29.5d). Jamison's "this desire will be" (= "will come true") in the note |
| 4.30.22c | `הנעת` | `הסעת` | √*cyu* `הסיע` (2.17.3c, 2.24.2c, 2.41.10b; 4.17.5a, 16d, 4.32.18b); `הניע` is √*īr*'s |
| 4.32.7b | `רב־הפרות` | `בעל־הפרות` | *gómant* `בעל־פרות` (Book 7; 4.32.6b) – reviewer 5a's ruling |
| 4.32.13a | `של כל אחד ואחד` | `של (רבים) לאין ספור` | *śáśvant* `לאין ספור` (Book 7 ×10, 3.35.5c) |
| 4.32.23c, 24c | `במסעות` | `בנסיעות` | *yā́ma* `נסיעה` (7.56.6a, 7.69.2d, 3.53.19d; 4.51.4b) |
| 4.31.9b, 4.32.8a | `יעצרו` | `יחסמו` | √*vr̥* 1 "hold back" `חסם` (§11.45) |
| 4.33.1a | `אני משלח` | `אני מזעיק` | √*iṣ* 1 `הזעיק` (Book 3's *iṣitá* `מוזעק`); `שילח` is √*sr̥j*'s (4.4.2d, Books 7, 2, 3) |
| 4.21.8b | `מרווה` | `מקדם` | √*ji* 2 (*jinv*) `קידם` (2.40.3d, 3.3.7c, 4.45.3c, 4.53.7c); Jamison's 1st-sg. reading in the note |
| 4.50.2c | `המבריקה` | `החלקלקה` | *sr̥prá* `חלקלק` (3.18.5d); `הבריק` is √*dyut*'s |
| 4.31.12b | `במלואו` | `בשפיעה` | *párīṇas* `שפיעה` (3.24.5b) |
| 4.33.4c | `את זוהרה,` | `את זוהרה (?),` | *bhā́sas* kept (the coordinator's ruling); the note now quotes Jamison's "I would substitute ‘dung’ here." |

**Jamison spot-check (parts 1–5a).** No line changed by it; his reading or alternative added to the notes of 4.4.1a
(*prásiti* "‘onslaught’ vel sim."), 4.4.7d, 4.5.5d (*ajanata* 2nd pl., "deep word"), 4.5.14b ("easy to counter"),
4.6.7a (*sā́tu*), 4.18.3b (the double negative "an emphatic positive"), 4.19.7d, 4.21.5c ("aiming straight at Indra
with hymns"), 4.21.8b, 4.22.2a (*vŕ̥ṣandhi*), 4.23.6b (*te* = the poet himself). Quotations corrected to the file:
4.58.7a (*śūghaná* – "swift smiters" is the publ. tr., not in the file: now "this interpr. is simply a place-holder"),
this file's part 5c section ("nor banned at this sacrifice"; "first two [=Ṛbhu and Vibhvan] and you Vāja(s)"). All
other quotations are in the file (variants of quotation marks only: 4.36.4b, 4.42.4c).

**Proposals for Books 7, 2 and 3 (not changed):**
- √*nādh*: 2.12.6b `המתחנן`, 2.29.4b `המתחנן`, 2.33.6b `(אותי) המתחנן` → `הנזקק`, `(אותי) הנזקק`.
- √*kr̥p*: 7.20.9b `התחנן` → `התגעגע` (§11.46; `התחנן` is √*yā* 2's).
- *svójas*: 7.20.3c `רב־החוסן` → `טוב־החוסן` (free; *su-* `טוב־`, while `רב־` is *tuvi-*'s – 4.22.8d *tuvyójas* keeps `רב־החוסן`).
- *nabhanyà*: 7.42.1b `של המתפרץ` collides with √*r̥ghāy* / *ŕ̥ghāvan* `התפרץ` (2.25.3a and Book 4) – another word for Book 7 (e.g. `של הבוקע`); *ŕ̥ghāvant* 3.30.3b `המתפרע` → `המתפרץ`.
- √*vadh*: 2.42.2a `יכה` → `יקטול` (Book 7, Book 4).

**Splits and collisions kept, with the reason:**
- *dúrya* f. pl. `מגורים` (4.1.18c, 4.2.12b): `בית` is fixed for *dáma*, *duroṇá*, *gr̥há* (and *pastyā̀*), so 7.1.11c's
  `בבתים` cannot be followed without a collision; 7.1.11c and 2.38.5a give the adjective *dúrya* `בן־הבית` (another sense).
- *tuvyójas* `רב־החוסן` (4.22.8d): Book 7's *svójas* is the outlier (proposal above).
- *ākāyyà* `המבוקש` (4.29.5d): now alone in it (4.4.7d moved). *dátra* `שי` / *óha* `תרומות`: settled (§11.48).
- Through Books 7, 2, 3 themselves (Book 4 with the majority, recorded): *ūrvá* / *vrajá* `מכלאה`; *yajatá* / *yájatra*
  `ראוי לזבח`; √*naś* / √*aś* (/ √*āp*) `השיג`; *vipaścít* `מבין־השראה` (4.36.7c) against Book 3's `חכם`, which is also
  *dhī́ra*'s (4.36.7c has both in one pāda); *abjā́* / *r̥tajā́* `הנולד מן …` (4.40.5d = KU 5.2b, kept as the Kaṭha's).
- By sense, said at the line: *mūrdhán* `קודקוד` (4.2.6b, a man's head; Books 7, 2, 3 `פסגה`); *prásiti* `רשת` (4.4.1a, c,
  4.22.7d; Books 7, 2, 3 "onslaught"); *sádam* `לעולם` under *mā́* (4.12.5c; Books 7, 2, 3 `בכל עת`); *samithá* `חבירה`
  (4.58.11c, "joining of the waters"); *ā́* √*yam* `משך` (4.22.8c, 4.32.15b); √*iṣ* 1 `מניף` (4.17.3a, 4.23.6d, the
  brandished vajra); *trā́* (noun) `מציל` (4.24.3b, as 2.23.8b); *janyá* `שושבין` (4.38.6c); *vanúṣ* `חומד` (4.44.3c,
  as 7.82.1c – Book 7 is split itself); *samāná* `זהה` (4.51.9a); √*śrath* `תקפח` (4.32.22c, the prohibitive of gifts);
  *jániman* `לידה` / `דורות` (Book 3's split); √*sā* "untie" (`פרום`, `פרוק` with the harness) and the preverb senses
  of √*ric*, √*tr̥̄*, √*vac*, √*pr̥c* (§11.47, §11.49).
- Older collisions met, not of this book: `רחם` (*yóni* / √*mr̥ḍ*, a homograph); `כבד` (*gurú* / √*vidh* `כיבד`);
  `עליז` (*raṇvá*, *ghŕ̥ṣvi*, *súmakha*); `זכה` (√*van* / √*san*); `לעולם` (*nú*, 7.32.5b, 4.16.20c, and *sádam* 4.12.5c).

## Parallels index
Generated by `../build_parallels_index.py` from the **הקבלה** bullets of the annotated files; merged by Bible verse into `../parallels-index.md`. Do not edit the tables by hand.

### Parallels index (RV4.1)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 10d | dyaúṣ pitā́ janitā́ satyám ukṣan | (וגם) שמים – האב, המוליד – לאמת, שור! | — | divergence | "שמים – האב" (*dyaúṣ pitā́*): השמים כאב המוליד הם מוטיב הודו־אירופי (Ζεὺς πατήρ); במקרא השמים אינם אב, ואין "אב" מוליד אלים. מוטיב שאין לו מקבילה במקרא – תרבויות שלא נפגשו. |
| 13d | úd usrā́ ājann uṣáso huvānā́ḥ | מעלה גירשו את הוורודות, את השחרים, בקוראם. | — | divergence | המוטיב של הוצאת האור והפרות מן המערה בשירה הוא מוטיב של "מעשה ראשית" שאין לו אח במקרא: שם האור נברא בדיבור (בראשית א:ג), וכאן הוא משוחרר מתוך האבן בידי בני אדם. מוטיב משותף רק במובן הרחב – האור כראשית – בתרבויות שלא נפגשו. |
| 17a | néśat támo dúdhitaṃ rócata dyaúr | נעלם החושך העכור; נצצו השמים; | `יְהִי אוֹר` (בראשית א:ג) | divergence | גם כאן החושך נעלם והאור בא – אבל לא בדבר האל, אלא בבקיעת הסלע בידי האבות ובשירתם. מוטיב משותף (האור הראשון שגובר על החושך), בתרבויות שלא נפגשו. |
| 17d | r̥jú márteṣu vr̥jinā́ ca páśyan | רואה בבני התמותה את הישר ואת העקום. | `בְּכָל-מָקוֹם עֵינֵי יְהוָה; צֹפוֹת רָעִים וְטוֹבִים` (משלי טו:ג) | equivalent | העין השמימית הרואה את ישרי הדרך ואת עקומיה. מוטיב משותף לתרבויות שלא נפגשו – בוודה השמש היא העין, במקרא האל. |

### Parallels index (RV4.2)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.3)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2b | jāyéva pátya uśatī́ suvā́sāḥ- | כאישה לבעלה – חפצה, טובת־הלבוש; | `וְכַכַּלָּה תַּעְדֶּה כֵלֶיהָ` (ישעיהו סא:י) | equivalent | הכלה המתקשטת כדימוי לדבר מוכן ויפה – מוטיב משותף לתרבויות שלא נפגשו. כאן הדימוי הוא למושב האש על המזבח. |
| 5b | kathā́ divé garhase kán na ā́gaḥ | איך לפני השמים תתלונן? מה אשמתנו? | `לִפְנֵי אָבִיךָ` (שמואל א כ:א) | equivalent | `מֶה עָשִׂיתִי מֶה עֲוֹנִי` … : דוד שואל את יהונתן, המתווך, מה אשמתו לפני אביו של יהונתן, המלך – וכאן המשורר שואל את אַגְנִי, המתווך בין האדם לאלים, מה יאמר עליו לפני וַרוּנָה ולפני השמים. אותה תבנית: הנאשם פונה אל מי שעומד בין שני הצדדים. מוטיב משותף לתרבויות שלא נפגשו; ההבדל – כאן השאלה היא גם חשש שהמתווך עצמו יתלונן. |

### Parallels index (RV4.4)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4d | nīcā́ táṃ dhakṣy atasáṃ ná śúṣkam | מטה אותו שרוף, כמו שיחים יבשים! | `וּבֵית עֵשָׂו לְקַשׁ` (עובדיה א:יח) | equivalent | `וְהָיָה בֵית יַעֲקֹב אֵשׁ` … : האש השורפת את האויב כקש – הדימוי משותף לתרבויות שלא נפגשו; כאן האש היא האל עצמו, ושם היא דימוי לעם. |
| 13b | páśyanto andháṃ duritā́d árakṣan | (בהיותם) רואים – את העיוור מן המכשול גוננו; | `וְלִפְנֵי עִוֵּר לֹא תִתֵּן מִכְשֹׁל` (ויקרא יט:יד) | equivalent | העיוור והמכשול – זוג מלים קבוע בשתי התרבויות; כאן האל שומר על העיוור מן המכשול, ושם החוק אוסר להניח לפניו מכשול. מוטיב משותף לתרבויות שלא נפגשו. |

### Parallels index (RV4.5)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.6)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.7)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.8)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.9)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.10)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.11)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.12)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4b | -ácittibhiś cakr̥mā́ kác cid ā́gaḥ | בחוסר־הבחנה עשינו – אשמה כלשהי – | `וְאָשֵׁמוּ` (ויקרא ד:יג) | equivalent | `יִשְׁגּוּ וְנֶעְלַם דָּבָר מֵעֵינֵי הַקָּהָל` …  – אשמה שנעשתה בלי ידיעה; מוטיב משותף לתרבויות שלא נפגשו: אשמה שאינה תלויה בכוונה. בוודה היא נקשרת כקשר ונפרמת. |

### Parallels index (RV4.13)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 5c | káyā yāti svadháyā kó dadarśa | באיזה כוח־עצמי הוא הולך? מי ראה? | `תֹּלֶה אֶרֶץ עַל-בְּלִימָה` (איוב כו:ז) | equivalent | התמיהה על הגוף השמימי התלוי בלי משען; מוטיב משותף לתרבויות שלא נפגשו. באיוב האל תולה את הארץ; כאן השאלה נשארת שאלה: "מי ראה?". |

### Parallels index (RV4.14)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2c | ā́prā dyā́vāpr̥thivī́ antárikṣaṃ | מילא את השמים והארץ, את חלל האוויר, | `אֶת הַשָּׁמַיִם וְאֶת הָאָרֶץ אֲנִי מָלֵא` (ירמיהו כג:כד) | equivalent | מוטיב משותף לתרבויות שלא נפגשו: האל ה"ממלא" את השמים והארץ; אצל ירמיהו האל עצמו, כאן אור השמש. |

### Parallels index (RV4.15)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.16)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 13d | -átkaṃ ná púro jarimā́ ví dardaḥ | כמו גלימה – את המבצרים – כזקנה הבקעת שוב ושוב. | `הֵן כֻּלָּם כַּבֶּגֶד יִבְלוּ` (ישעיהו נ:ט) | equivalent | `וְכֻלָּם כַּבֶּגֶד יִבְלוּ` (תהילים קב:כז);  – הבגד הבלה בזמן כדימוי לכיליון: מוטיב משותף לתרבויות שלא נפגשו. בתהילים הדבר הבלה הוא הבריאה מול האל הקיים; כאן האל הוא כמו הזקנה עצמה. |

### Parallels index (RV4.17)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.18)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 2b | tiraścátā pārśvā́n nír gamāṇi | באלכסון, מן הצד, אבוא החוצה. | `וַיִּקַּח אַחַת מִצַּלְעֹתָיו` (בראשית ב:כא) | divergence | בבראשית האישה נלקחת מצלעו של האדם; כאן הבן יוצא מצד אמו. ו־ |
| 2b | tiraścátā pārśvā́n nír gamāṇi | באלכסון, מן הצד, אבוא החוצה. | `מַה פָּרַצְתָּ עָלֶיךָ פָּרֶץ` (בראשית לח:כט) | divergence | תינוק שפורץ החוצה שלא בסדר הצפוי. מוטיב משותף לתרבויות שלא נפגשו: לידה חריגה כאות לגורל חריג. |
| 13a | ávartyā śúna āntrā́ṇi pece | בעוני בישלתי את מעי הכלב; | `עַד הֱיוֹת רֹאשׁ חֲמוֹר בִּשְׁמֹנִים כֶּסֶף` (מלכים ב ו:כה) | equivalent | ברעב אוכלים את מה שאסור או מאוס; מוטיב משותף לתרבויות שלא נפגשו. |
| 13b | ná devéṣu vivide marḍitā́ram | לא מצאתי בין הָאֵלִים מרחם; | `וְאַבִּיט וְאֵין עֹזֵר` (ישעיהו סג:ה) | equivalent | הדובר מביט ואין מי שיעזור. מוטיב משותף; בישעיהו הדובר הוא האל עצמו, כאן הדובר אינו מוצא איש בין הָאֵלִים. |

### Parallels index (RV4.19)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 7d | ádhog índra staryò dáṃsupatnīḥ | חלב אִינְדְּרָה את העקרות, *שאדונן מופלא*. | — | equivalent | `מוֹשִׁיבִי עֲקֶרֶת הַבַּיִת` (תהילים קיג:ט) – האל עושה את העקרה לאם; מוטיב משותף לתרבויות שלא נפגשו. כאן העקרות הן פרות – והמים – שאִינְדְּרָה "חולב". |

### Parallels index (RV4.20)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.21)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 9c | kā́ te níṣattiḥ kím u nó mamatsi | מה ישיבתך? מה, אינך מתבסם? | — | equivalent | `עוּרָה לָמָּה תִישַׁן אֲדֹנָי` (תהילים מד:כד) – האל הנח נקרא להתעורר ולפעול: מוטיב משותף לתרבויות שלא נפגשו. בתהילים – זעקה מתוך מצוקה; כאן – תמיהה כמעט משועשעת על אל שאינו ממהר לתת, והדחף שלו לתת הוא "עליזות" ושכרות הסוֹמָה. |

### Parallels index (RV4.22)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.23)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.24)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 10b | -índraṃ krīṇāti dhenúbhiḥ | את אִינְדְּרָה, קונה בפרות? | `וְאָנֹכִי אֶתֶּן לְךָ עֲשֶׂרֶת כֶּסֶף לַיָּמִים` (שופטים יז:י) | divergence | גם שם עסקה במספר עשר: מִיכָה שוכר כוהן בעשרה כסף. כאן המשורר מציע למכור (או להשכיר) את האל עצמו בעשר פרות, ומבקש אותו בחזרה אחרי הניצחון. מוטיב משותף לתרבויות שלא נפגשו – האל או כוהנו כנכס שאפשר לסחור בו – ובמקרא הוא מוצג בביקורת. |

### Parallels index (RV4.25)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4b | jyók paśyāt sū́ryam uccárantam | זמן רב יראה את השמש בעלותה, | — | equivalent | `אֹרֶךְ יָמִים אַשְׂבִּיעֵהוּ` (תהילים צא:טז) – חיים ארוכים כשכר למי שדבק באל: מוטיב משותף לתרבויות שלא נפגשו; כאן השכר הוא "לראות את השמש" זמן רב, והתנאי – לסחוט סוֹמָה. |
| 8d | índraṃ náro vājayánto havante | את אִינְדְּרָה הגברים, תאבי־הפרס, קוראים. | — | equivalent | `קָרוֹב יְהוָה לְכָל-קֹרְאָיו` (תהילים קמה:יח) – כל בני האדם קוראים לאל: מוטיב משותף. כאן הקוראים מפורטים לפי מצבם – רחוקים וקרובים, נוסעים ונחים, שוכנים ונלחמים – וכולם מבקשים ממנו פרס. |

### Parallels index (RV4.26)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1a | ahám mánur abhavaṃ sū́ryaś ca- | אני הייתי מָנוּ, וגם השמש; | `אָנֹכִי יְהוָה עֹשֶׂה כֹּל` (ישעיהו מד:כד) | divergence | הכרזה של "אני" אלוהי ומעשיו: מוטיב משותף לתרבויות שלא נפגשו. בישעיהו האל הוא היוצר היחיד; כאן ה"אני" מזדהה עם דמויות רבות – מָנוּ, השמש, קַקְשִׁיוַנְט, אוּשַׁנָא – ומונה מעשים של גבורה. |
| 4d | havyám bháran mánave devájuṣṭam | את התקרובת הביא למָנוּ, שהָאֵלִים מתענגים עליה. | — | divergence | `וּדְגַן-שָׁמַיִם נָתַן לָמוֹ` (תהילים עח:כד) – מזון מן השמים לבני האדם: מוטיב משותף לתרבויות שלא נפגשו. במקרא האל נותן את המן; כאן ציפור גונבת את המשקה מן השמים ומביאה אותו "למָנוּ", האדם הראשון המקריב. ההשוואה הקרובה יותר היא בקורפוס שלנו: באפוס אנזו הציפור־השד גונבת מאֵנְלִיל את לוח הגורלות (`את לוח הגורלות – השיגה ידו`, אנזו I.b+77) – שם הגניבה היא מעשה רע שאל גיבור מתקן, וכאן היא מעשה גבורה שמביא את הסוֹמָה לבני האדם ולאִינְדְּרָה. |

### Parallels index (RV4.27)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 1a | gárbhe nú sánn ánv eṣām avedam | בהיותי עתה בעובר, ידעתי, לאורכם, של אלה – | `בַבֶּטֶן יְדַעְתִּיךָ` (ירמיהו א:ה) | divergence | ידיעה שלפני הלידה: מוטיב משותף לתרבויות שלא נפגשו. בירמיהו האל יודע את הנביא שבבטן; כאן הנץ, "בעובר", יודע את דורות הָאֵלִים. |

### Parallels index (RV4.28)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.29)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.30)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.31)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.32)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.33)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.34)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.35)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4b | yáṃ kā́vyena catúro vicakrá | אשר בכוח־המשוררים לארבע עשיתם (אותה)? | `בְּחָכְמָה וּבִתְבוּנָה וּבְדַעַת וּבְכָל מְלָאכָה` (שמות לא:ג) | equivalent | מלאכת האומן כחוכמה: על בצלאל נאמר  – גם שם המלאכה היא דעת. מוטיב משותף לתרבויות שלא נפגשו; ההבדל: בצלאל מקבל את החוכמה כמתנה מלמעלה, לשם מלאכת המשכן, ורִבְּהוּ, בני אדם, זוכים באלמוות בזכות מלאכתם. |

### Parallels index (RV4.36)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 4b | níś cármaṇo gā́m ariṇīta dhītíbhir | החוצה מן העור את הפרה הזרמתם, בהגיות; | — | divergence | אומן שעושה יצור חי: בקורפוס של הסיודוס הֵפַיְסְטוֹס, אל האומנים, "לגבל אדמה במים, ולשים בה ניב אדם" (מעשים וימים 60–61) – אישה ראשונה מחומר; כאן אומנים בני אדם מוציאים פרה חיה מעור מת. במקרא רק האל עושה את החי, ומעשה האומן הוא כלים ומשכן. מוטיב משותף (יצירת חי בידי אומן) בתרבויות שלא נפגשו. |

### Parallels index (RV4.37)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.38)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.39)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.40)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.41)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.42)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 8d | índraṃ ná vr̥tratúram ardhadevám | כמו אִינְדְּרָה, מכניע־וְרִטְרָה, חצי־אֵל. | `וְיָלְדוּ לָהֶם: הֵמָּה הַגִּבֹּרִים אֲשֶׁר מֵעוֹלָם אַנְשֵׁי הַשֵּׁם` (בראשית ו:ד) | divergence | מוטיב משותף לתרבויות שלא נפגשו: אדם שהוא בחלקו אֵל. כאן אין איחוד של אֵלִים ובנות אדם: המלך הוא בן אנוש, שאמו קיבלה אותו מאִינְדְּרָה ווַרוּנָה בזכות הזבח, ו"חצי־אֵל" הוא תואר של כבוד. |

### Parallels index (RV4.43)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.44)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.45)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.46)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.47)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.48)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.49)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.50)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.51)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.52)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.53)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.54)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.55)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|

### Parallels index (RV4.56)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3b | yá imé dyā́vāpr̥thivī́ jajā́na | אשר הוליד את השמים והארץ האלה, | — | — | [shared] `בְּרֵאשִׁית בָּרָא אֱלֹהִים אֵת הַשָּׁמַיִם וְאֵת הָאָרֶץ` (בראשית א:א) – מוטיב משותף לתרבויות שלא נפגשו: אֵל אחד שהביא לעולם את השמים ואת הארץ. ההבדל גדול: כאן הפועל הוא √*jan* "להוליד" (`הוליד`), והאֵל אינו נקרא בשמו – הוא רק "טוב־המלאכה", אומן בין ההוויות, ובפאדה d הוא "הניע יחד" את שני העולמות "ביכולת", כמו אומן. ראו גם י 121 (`פְּרַגָ'אפַּתִי`) וי 72 בקורפוס הזה. |

### Parallels index (RV4.57)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 8a | śunáṃ naḥ phā́lā ví kr̥ṣantu bhū́miṃ | למזל יחרשו לנו להבי־המחרשה את האדמה לרווחה; | — | — | [shared] `וְאָדָם אַיִן לַעֲבֹד אֶת הָאֲדָמָה` (בראשית ב:ה) – מוטיב משותף לתרבויות שלא נפגשו: האדמה, הגשם ומי שעובד אותה. בבראשית האדמה מחכה לגשם ולעובד; כאן האֵלִים עצמם – אִינְדְּרָה, פּוּשָׁן, פַּרְגַ'נְיָה – לוחצים את המחרשה, מוליכים את התלם ומביאים את הגשם, יחד עם האיכרים. |

### Parallels index (RV4.58)
| Line | Source | Hebrew rendering | Bible | Tag | Comment |
|---|---|---|---|---|---|
| 3a | catvā́ri śŕ̥ṅgā tráyo asya pā́dāḥ- | ארבע קרניים, שלוש רגליים לו, | `וְאַרְבָּעָה פָנִים לְאֶחָת וְאַרְבַּע כְּנָפַיִם לְאַחַת לָהֶם` (יחזקאל א:ו) | divergence | על ארבע החיות – מוטיב משותף לתרבויות שלא נפגשו: יצור של מספרים, איברים כפולים ומרובים, שאינו בעל חיים אמיתי אלא סימן. אצל יחזקאל – מראה של כבוד האֵל; כאן – חידה על החמאה המזוקקת (או על הזבח, על הדיבור), שהשומע צריך לפתור. |
