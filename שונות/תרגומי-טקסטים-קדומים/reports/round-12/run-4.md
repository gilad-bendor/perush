# Round 12, run 4 – Egyptian love songs, harpers' songs, papyrus Chester Beatty IV, the Aten hymns (report)

Session `Round12/Run4: Egyptian love songs, harpers' songs, Chester Beatty IV, Aten hymns`, branch `translation-round-12-run-4`; 2026-12-23, 17:08 – ≈ 21:10 UTC, outside the time ranges by the user's waiver; one agent at a time, two from 19:01 with the orchestrator's leave; one 5-hour stop (≈ 19:10–20:26).

## Done
Plan row EG5 (candidates egypt-11, -12, -14, -13): four projects in `חכמה-ובריאה-במצרים/`, nine keys, **739 lines, ≈ 12,400 words**, a first draft, every text independently reviewed.

| Project | Key | Text | Lines |
|---|---|---|---|
| `24-שירי-האהבה/` | LO1 | papyrus Harris 500, songs 1–19 | 76 |
| | LO2 | the Cairo vase; papyrus Turin 1966 (the speaking trees) | 59 |
| | LO3 | papyrus Chester Beatty I, three collections; four ostraca | 102 |
| `25-שירי-הנוגנים-בנבל/` | HR1 | the Antef song; Neferhotep's three; Paser; Inherkhau | 115 |
| | HR2 | six more tomb songs | 89 |
| `26-פפירוס-צסטר-ביטי-4/` | CB1 | the hymns to Amun-Re, recto 6–11 | 81 |
| | CB2 | the scribe's teaching, with the praise of the ancient writers, verso 1,1–7,2 | 84 |
| `27-הימנוני-האטון/` | AT1 | the Great Hymn (tomb of Ay), the Short Hymn (tomb of Apy): 23 long columns | 23 |
| | AT2 | the hymns and prayers of six tomb owners | 110 |

**Left out by a rule, measured by script:** a text is taken with at least 30 readable words (100 on the Amarna walls), at most 17 % of its words lost, at most 10 open gaps in 100 words. The list with the share lost is in `renderings.md` §17.1; the most substantial are the harper Djehutimes (TT 32, 26 %), Chester Beatty IV recto 1–5 and 12 (22–47 %) and verso 7,3–10,15 (35 %),
the hymns of Huya and Meryra's second prayer (27 %, 26 %), and love songs 19A–B (32 %). Taken near the limit: the Cairo vase (15 %, 9 gaps), Neferhotep's first song (14 %, 10–11 by how suffixes are counted), Paser (15 %), Apy's doorjamb (16 %); two of Ay's three ceiling lines stand at 16 % with 10 and 11 gaps.
**Not in the TLA's corpus:** the hymns of Tutu, May and Suty.

**Files.** Per key: `annotated-…`, `translation--intro-…`, `translation-…`; per project a head, `translation.rtl.md`, `project.md` (decisions, fixed strings, findings, review); four print stubs. Corpus: `renderings.md` §17, `corpus.md`, `parallels-index.md` (rebuilt, 2,852 rows; new key findings), `translator-brief--egyptian.md` §15. Sources: four folders in `AED-TEI/` (58 records), `Davies-1908--Rock-Tombs-of-El-Amarna-VI/` (public domain).
Tool: `egypt_tools.py` (nine keys, kind `aed-MX`, new gates and licences). Briefs: `run-4--translator-brief.md` (§7: the slips of all three reviews), `run-4--reviewer-brief.md`. Shared files once.

**Older lines changed:** *bn.t* "harp" is now `נֵבֶל` in the whole corpus (NH 14,2, IP 7,13, PI 134; it was `כינור`); IP 2,5 *jꜣd.t* `פֶּגַע` (was `שואה`, heard today as the Holocaust).

## Verification
- `egypt_tools.py verify --strict` on all keys of the corpus: 0 problems (the two hits at UN7 271.6 and UN8 284.1 that runs 2 and 3 reported come from a missing generated table: after a fetch run `egypt_tools.py allen-convert`); `selftest`: 100 lines, 0 failures; the dossier's verifier: 0; `check_bible_quotes.py` over the four projects, IP, the index, the renderings and the shared files: 0.
- **The Great Hymn against Davies 1908:** Bouriant uncovered it in 1883, and his is the only complete copy; soon afterwards "a full third of the inscription was destroyed". Davies fills the lost parts from Bouriant, whom he does not wholly trust. The introduction and `project.md` say so.
- **The independent reviews.** Three fresh reviewers, none of whom had drafted; each wrote a reading of every line to disk from the Egyptian alone before opening our Hebrew or the German: the order was kept for all 739 lines.

| Text | Reviewer | Fidelity | Consistency | Hebrew | Lines changed |
|---|---|---|---|---|---|
| LO1–LO3 | R1 | 35 | 7 | 30 | 72 of 237 |
| HR1, HR2, CB2 | R2 | 54 | 2 | 18 | 69 of 288 (a line can count twice in the passes) |
| CB1, AT1, AT2 | R3 | 37 | 3 | 22 | 62 of 214 |

Together **203 of 739 lines (27 %)**. Then **a fourth agent read the clean Hebrew alone**, all nine keys, and only then looked at the source: 122 lines changed, most of them vowels on words that were heard as other words. Between the two readings the coordinator changed eleven lines (below, and two brackets); after the last one, three (CB1 6,6, 8,11, IP 2,5), which no reviewer saw.
- **What the blind pass found:** "you sought *me*, to touch" (LO1 1,2: a word was lost); the writers "hid their magic from everyone", where we had it *for* everyone (CB2 v3,9–10); the coffin passes, not the soul (HR1 J9); "beloved is he, the moon", not "like the moon" (CB1 8,7); the line does not name the *Teaching of Amenemhet*, though our note had said so (CB2 v6,13–14).
- **Not checked:** the HTML and PDF pages of the stubs; no layout modules were made. The standard editions (Mathieu, Fox, Lichtheim, Gardiner, Sandman) are in copyright or not on disk, and were not consulted.

## Key findings
The full list with verses: `חכמה-ובריאה-במצרים/parallels-index.md`, "Round 12 run 4".

**The ancient mind**
- **Love is told by both, and mostly by her.** In papyrus Harris 500 she speaks in fifteen of nineteen songs. The hunt turns round: he is a gosling caught by her forehead and hair; she goes out to trap birds and is caught herself. In Chester Beatty I she lassoes, binds and brands him like cattle.
- **A goddess gives the lovers to each other by command** (Hathor "assigned" them), and one word, "mistress", serves for her and for the beloved. Love is an illness that physicians cannot judge; the cure is that someone says "here she is".
- **Things are spoken to and speak:** trees threaten to tell what they saw, or promise silence; the bolt of her door is promised an ox, and then the carpenter gets the best cuts for a door of straw.
- **One tomb holds the doubt and the answer.** Neferhotep's first song repeats the Antef song ("their houses are ruined"); his second says "I have heard these songs that are in the tombs … why is the like done to the land of eternity?". For it, life on earth is the dream.
- **The writers answer the harper with the same two men.** The Antef song hears the words of Imhotep and Hardjedef and sees that their places are gone; the scribe's list of those who last opens with these two. The dead scribe's household is made of his tools: teachings for pyramids, a pen for a child, a stone for a wife.
- **The god is kin to those who have none:** widows ask to call Amun "our husband", the small "our father, our mother". And he "loves his servants more than the uttering of his name", in a text whose hope is the uttering of names.
- **The Aten's night is death because its maker is away.** He is far and in every face, and nobody knows his way but the king. "You rise, they live" stands letter for letter in the Great Hymn and, later, in a hymn to Amun-Re.

**The Bible** (shared motifs; no line proves that one text knew another)
- **Song of Songs:** the wish to be the beloved's seal, with the word itself, an Egyptian loan (`חותם`: LO2 K21 ↔ 8:6); "the scent of your nose" (LO1 5,2 ↔ 7:9); "one is the sister" (LO3 C1,1 ↔ 6:9). Absent there: the goddess, the trap, the speech to the door. Absent here: the adjuration, the watchmen.
- **Psalm 104 and the Great Hymn, verse by verse:** closest at 104:20–23 (night, lions, sunrise, man to his work, in the same order). Only in the hymn: thieves, embryo and chick, the peoples' tongues and skins, two floods, the king. Only in the psalm: the waters driven back, bread and wine, Leviathan, the sinners. In the psalm God makes the darkness; in the hymn it is the god's absence.
  "The only god, there is no other but him" praises a maker who was alone when he made; it denies no god by name.
- **Qohelet:** generation, water and wind in one order (HR1 D ↔ 1:4–7), the good day (A ↔ 9:7–10, 11:9); absent here: judgement, vanity. The praise of the writers says the opposite of Qoh 2:16.
- 2 Sam 13:5 (the feigned illness, LO1 song 6); Ps 49:11–12 (HR2 F6–F8); Isa 40:12 (the sea by the handful, the mountains in the balance: AT2 A18–A19).

## Decisions taken (minor; recorded in `renderings.md` §17 and the `project.md` files)
- `אח` / `אחות` for the lovers, with a note that this is no kinship; the article where the Egyptian has no "my". The suffixes are vocalized so that the clean text always shows who speaks to whom; every song has its speaker in the heading, with `?` where the grammar does not decide.
- *bn.t* `נֵבֶל`, *ḏꜣḏꜣ.t* `כינור`. The tomb words one Hebrew each. *zbi̯* of generations `עבר`: `הֹלֵךְ` is Qohelet's and stays in the notes. *šfd* `מגילה`.
- The litany of CB1 is "how content *you* are": the coordinator's draft had read the pronoun as "yes".
- *ḏi̯ ꜥnḫ* after the god's name is active, `הנותן חיים`, after the king's passive, `נתון חיים` (S1, H3, M3, A1, D1, changed after the review). Also after the review: S6 `וחיים (הכול)`, P5 and P13 `טהור־הזרועות`, CB1 7,12 `והעלוב`, and `פֶּגַע` (CB1 6,6, 8,11; IP 2,5).
- Erotic lines stand as they are; the note says in one sentence what they say. LO3 N17,6 may be plainly sexual; the note says "perhaps".

## Questions for the user
None.

## Problems and skipped items
- **Quota:** the 5-hour limit stopped a translator and a reviewer at ≈ 19:10 UTC; both were resumed from their files, nothing lost. A weekly `allowed_warning` throughout (the user's instruction covers it); no overage. For that reason everything was drafted before most of the reviews.
- **The German was not always opened song by song**, but always after the stretch was on disk; one sentence of LO2 K21 was seen early. Ay's other hymn (AT2 `A`) was drafted after Davies's translation of it had been on screen; its reviewer was told, and read it blind.
- **Hard or not understood,** marked in the lines: LO1 2,2–2,5, 5,1–5,4, 5,9; LO3 N16,10–12; HR1 B17–B27, J3, J15; CB2 v1,4, v5,5–6; CB1 8,10, 11,7–11,15; AT1 G12's first sentence, which rests on Bouriant's copy alone; AT2 D3–D5, EM, EO, R4–R10.
- One translator ran a read-only `git status` although the brief forbade git; no effect.
- `sources_sync.py fetch` ended with 19 failures and 138 items "changed", none of them needed here.

## Cross-corpus splits left for the lead
- `אחוזת־קבר` is *ḥw.t* here and *ḥꜣ.t* in Ipuwer. Suggested: keep.
- *sfy* `נער` of the young man desired (LO3 C4,1) / `פעוט` elsewhere: by sense.
- Ramose `רַעְמֶס` here / Ramesses `רַעְמְסֵס` in the letters: two names, two spellings.
- `זר` "wreath" (*mꜣḥ*) is licensed in the songs, vocalized `זֵר`; "stranger" stays reserved.
