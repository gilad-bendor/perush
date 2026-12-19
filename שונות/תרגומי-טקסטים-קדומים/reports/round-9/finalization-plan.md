# Round 9 – the lead's finalization: plan (2026-12-19 ≈ 06:30 UTC)

All six runs are done and merged into `translation-round-9` (runs 1–6; run 3 found its four "TITUS" texts in DCS).
The finalization runs in range A (until Sat 19 Dec 11:19 UTC): **one agent at a time**, so the three batches run one
after another (each owns its corpora and files, writes, never runs git; the lead commits each batch as it reports).
What does not fit goes on in range B (Sun 20 Dec 22:00 UTC).

## 1. Before the agents
- Sources restored on the parent VM (`tools/sources_sync.py fetch`, then `vedic_tools.py convert`, `avesta_tools.py
  convert`).
- The table: `harmonization--2026-12-19.md`, the format of `harmonization--2026-11-15.md`; the brief:
  `reports/round-9/harmonization-brief.md`.

## 2. The items (the runs' "Cross-corpus splits left for the lead")
**Batch A – Egyptian** (`חכמה-ובריאה-במצרים/`; run 4): AM 27.10–11 `הבער` → `הבור` (ḫm); skn `רעבתן` (PH) / AM 8.2
ḥnwtj; ḫsf `ייסר` (PH, MR) / `הרחיק` (AH) / `דחה` (NF, KP); jm.t-pr `צוואה` (PH) / NU1 `שטר־הבית`; nḥm `הציל` / `נטל`;
wṯs `הכריז` / `המפארת` / `ירים`; hꜣd `פלש` (AM) / `הפריז` (AN); zni̯ `חרג` / `חולפת`; ky-ḏd `נוסח אחר` (BD) / `במלים
אחרות`; dwꜣ.t `מעמקים` (AD 7.6) / the netherworld's `הַדּוּאַת`; ḏnd / ꜣd both `זעם`; nḏnḏ `התייעץ` (PH 5,8) / `שאל`;
sḫpr's earlier renderings. Also run 4's gate workarounds in `egypt_tools.py` (fix the tool, restore the plain words):
`בעוני` trips the Deut 26:14 `באוני` gate (AN 18.10 `במצוקה`); `כרע` "kneel" trips the Re trap; the refusal-verb
gate's prefix class lacks the imperfect prefixes; `lexmap` misses surfaces with editorial marks. And the 2 + 1
pre-existing problems of the whole-corpus verify (UN7 271.6 `סולם`, UN8 284.1 `נשך`, NU5 132.1 / 132-2.1).

**Batch B – Sumerian, Akkadian, Ugaritic, Aramaic** (runs 2, 5, 6): *nam-lugal* `מלוכה` (KL, the flood references) /
`מלכות` (the hymns, the canon); *šukur* `חנית` (the Šulgi hymns) / `רומח` (the proverbs); *mitum* `מִתּוּם` (run 2) /
`מֵפִיץ` (the Lament for Ur); Ninsumun `נִינְסוּמוּן` (Sumerian) / `נִינְסוּן` (Akkadian epic, Bilgameš poems) – a name
across languages: record or align; *unken* `כינוס` / Akk. *puḫrum* `אספה`; the canon's inherited pairs *ra* / *sag₃*
`הכה`, *tud* / *ugu* `ילד`, *tillug* / *am-si* `פיל`, *uš₂* / *u₃-mun* `דם`, *ki-ur₃* / *šubtum* `מאורה`; Aramaic *ḥṭr*
`חֹטֶר` (the cognate) against Akk. *perʾu* `חֹטֶר` (2026-11-15); `עִזְקָה` (*ʿzqh*) beside the Egyptian loanword
`חוֹתָם` (ḫtm) – record; Ugaritic: `נאבק` (*mḫṣ* Gt) beside the Vedic corpus's `נאבק` (non-cognate, record); the
letter address `אל X אמור:` shared with `קולות-היום-יום/` (record as one formula across languages); *sglt* `סְגוּלָּה` =
Akk. *sikiltu* (consistent, record). Run 2's layout note: the flood references' layout `SOURCE_MD5` is obsolete (a
layout session's work – record only).

**Batch C – Vedic** (`הוודה-והאווסטה/`; runs 1 and 3): run 1's proposals for Books 7 / 2 – 7.25.5b, 7.29.1d, 7.32.5a,
7.91.2c, 7.94.9b, 7.95.4c √*yā* 2 → `התחנן`; 2.3.10c, 2.10.6a √*jñā* → `הכיר`; 2.10.1b `במדרך הרוויה` → `בעקבות
הרוויה`; 7.32.16d √*vr̥* → `חוסמים`; 7.2.5d → `כרווקות`; 7.21.3c √*vañc* → `התפתלו`; 2.14.3d *vástra* → `בבגדים`; Book
2's `נוסע` (5 lines) for √*yā*; a corpus rule on `נא` with 3rd-person imperatives (Book 2: 26 with it, Book 7: 15
outside the Āprī copies). Run 1's kept splits (record or align): *jániman*, *yogyā́*, *sápti*, *pakvá*, *padá*, *védas*,
ví √*muc* / √*muc*, `משכן` for *ásta* and *sadhástha*, *sunīthá* / *supráṇīti*, *subhága* / *śuná*; *araṇí*
`עצי־השפשוף` (RV) / KU2 4.8a `מקלות האש`. Run 3's: *śloka* `בית` / RV `שמע`; *svārājya* `שלטון־עצמי` (TU) /
`מלכות־עצמית` (AB); *śastra* `דברי השבח` / `דקלום`; *śarīra* `גוויה` (Kaṭha) / `גוף`; *avyaya* `שאינו פוחת` / KU1
`אינו כלה`; *varcas* `הדר` (AB) / RV `זוהר`; *payas* `חלב` (AB) / RV `לשד`; *indriya* `עוצמה` (AB) / KU `חוש`; *āditya*
`שמש` (= *sūrya*); *samṛdh* `הצליח` / `קיים`; *dhī* / *manas* / *citta* all `מחשבה`; *vaiśvānara* transcribed in MAU
beside translated *taijasa* / *prājña*.

## 3. The lead's rulings on the runs' questions (the user's standing rule; the user may overrule)
- Run 3: *bráhman* `נֹסַח` in the Upaniṣads too (the Kaṭha's decision of Round 5) – kept; *abhiṣeka* `יציקה` (keeps
  `משח` / `מָשִׁיחַ` out; 1 Sam 10:1 `וַיִּצֹק` in the apparatus) – kept. Both listed in `questions-for-user.md`.
- Runs 1, 2, 4, 5, 6: their open readings stay as drafted, with the alternatives in the notes.

## 4. After the agents
Every verifier (each corpus's tool, `--strict`), `tools/check_bible_quotes.py` over the folder; guidelines §6.7 (a
"Cross-corpus harmonization after Round 9" line) and §5.2 (one lesson block: the Round 9 finalization – the four-week
gap and the one-agent finalization); STATUS, history (changelog; the gap story), `reports/round-9/final.md`;
`branches.py finish --into-main -m "Ancient-texts translations: Round 9 – …"`; title `Round9/Done: …`; one message to
the user; then launch Round 10 (`create_session`, `source_revision: main`, `ancient-translations: orchestrate Round 10`).
