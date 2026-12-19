# Round 9 run 3 – the principal Upaniṣads and the Aitareya Brāhmaṇa 7–8 (report)

Session `Round9/Run3: the Upaniṣads`, branch `translation-round-9-run-3`, 2026-12-19, range A (02:00–≈06:40 UTC), one
agent at a time throughout; no quota stop.

## Done
All twelve texts of the plan row, each whole, as projects of the Vedic corpus beside the Kaṭha (`הוודה-והאווסטה/`):

| Project | KEY(s) | Text | Lines | Base |
|---|---|---|---|---|
| `11-איתרייה-ברהמנה-טקס-המלכות/` | AB7.1-12, AB7.19-34, AB8 (+ AB7) | Aitareya Brāhmaṇa, pañcikās 7–8 | 263 + 218 + 227 new; 250 (7.13–18, Round 5) moved here and aligned | DCS (7.13–18: TITUS lines as translated) |
| `12-איתרייה-אופנישד/` | AIU | Aitareya Upaniṣad | 141 | DCS |
| `13-טיתיריה-אופנישד/` | TU1–3 | Taittirīya Upaniṣad | 508 | DCS |
| `14-קאושיתקי-אופנישד/` | KSU1–4 | Kauṣītaki Upaniṣad (= ŚĀ 3–6) | 613 | DCS |
| `15-קנה-אופנישד/` | KENA | Kena Upaniṣad (= JUB 4.18–21) | 83 | DCS |
| `16-אישאוואסיה-אופנישד/` | ISA | Īśā Upaniṣad (Kāṇva) | 36 | GRETIL |
| `17-מונדקה-אופנישד/` | MUU | Muṇḍaka Upaniṣad | 143 | DCS |
| `18-פרשנה-אופנישד/` | PRU | Praśna Upaniṣad | 251 | GRETIL |
| `19-מנדוקיה-אופנישד/` | MAU | Māṇḍūkya Upaniṣad | 16 | GRETIL |
| `20-שווטאשווטרה-אופנישד/` | SVU | Śvetāśvatara Upaniṣad | 226 | GRETIL |

**2,725 new lines** (≈ 25,000 Sanskrit words). Files per project: `annotated-<KEY>.rtl.md`, `translation--intro-<KEY>.rtl.md`,
the built `translation-<KEY>.rtl.md` and `translation.rtl.md`, `project.md`, the review files; print stubs
`הדפסה/הוודה-והאווסטה/11-…` – `20-…`. Project 4 (`4-העקדה/`) now embeds AB7 from project 11 (`PROJECT_EMBEDS`).
New sources: `sources/DCS/` (seven TSVs, README), four GRETIL TEIs + four TSVs. Tool: `vedic_tools.py` (kind `tsv`,
`convert_dcs`, `convert_gretil_up`, the TITUS fallback, two gates widened). Briefs: `translator-brief--upanishads.md`,
`reviewer-brief--upanishads.md`. Renderings §1, §5.8, F5/F15, §11.36–§11.44.

Process: the coordinator set up the bases and renderings (≈ 1 h); translator U drafted the nine Upaniṣads in five
parts; translator B the AB in one; four independent reviewers – R1 (SVU, MAU, PRU, MUU: 53 lines), R2 (AB: 40 `>` lines,
9 misquoted Keith wordings, 71 `כפרה` glosses), R3 (ISA, KENA, AIU, TU: 44), R4 (KSU: 63) plus R4's consistency pass over
all twelve keys (69 `>` lines).

## Verification
- `python3 -I -B הוודה-והאווסטה/vedic_tools.py verify --strict` (all keys of the corpus): **0 problems**, 8 repeated-line
  differences, each justified in its entry (e.g. *ya evaṃ veda* after a dative, PRU 2.4c/e of two genders).
- `vedic_tools.py selftest`: 26 lines, 0 failures. `build_parallels_index.py`: 758 rows.
- `tools/check_bible_quotes.py` on every annotated, intro, built and project file of projects 4 and 11–20: **0 problems**.
- With TITUS down, the old TITUS keys (AB7, SB1.2.3, SB1.8.1) are verified against their own annotated lines (check 2 is
  then trivial; the tool says so on stderr).
- The P4 layout module is rule-based (`rowBreak`): its line count did not change; nothing to repair. New projects have
  no layout module (the folder's default rule).

## Key findings
**The ancient mind.** The Aitareya Upaniṣad retells RV 10.90 backwards: the self pours out the cosmic man, his organs
give birth to faculties and gods, and the gods ask back into a body – the cow and the horse are refused, man is
accepted ("well made"); food flees from every faculty and is caught only by the in-breath; the self enters through the
suture of the skull and asks "if all this is done without me – who am I?". The Kena's paradox ("understood by him who
does not understand") ends in a myth in which a woman, Umā, tells the king of the gods what he cannot see. The
Taittirīya makes the school sacred (phonetics, the parting instruction "speak the truth, let your mother be a god"),
nests five selves each shaped like the bird-altar, measures bliss on a ladder where the desireless scholar already
stands on every rung, and ends in an ecstatic chant "I am food, I eat the eater of food". The Kauṣītaki sends the dead
to the moon to be questioned, hands a dying father's faculties to his son one by one, lets Indra boast of his crimes,
and has a king teach a brahmin. The Īśā closes with a dying man's prayer to the sun to lift its golden lid; the
Muṇḍaka demotes the Vedas themselves to "lower knowledge" and calls the sacrifices leaky boats; the Praśna reads the
cosmos as a mating pair (matter and breath) and the breath as a king bee; the Māṇḍūkya maps om onto waking, dream,
deep sleep and a fourth defined only by negations; the Śvetāśvatara turns to one god, Rudra, and to *bhakti*. The AB 7–8
show the king's rite: the sacrifice "is its own expiation"; the king drinks banyan juice, "because the gods love the
indirect"; brahman and kṣatra; an oath sworn to the priest on pain of losing all merit, enforced by a story of the king
who broke it; Indra anointed on a throne made of the Veda; the Earth refusing to be given away.

**The Bible parallels the apparatus records** (all shared motifs between cultures that never met): Gen 1:1–2 and 2:7,
2:19–20 [divergence] (AIU 1); Gen 1:28 [divergence] ("may I be many", TU 2.6); Ex 20 / Lev 19:3 (the parting
instruction, mother first, TU 1.11); Ex 20 `לֹא תַחְמֹד` (ISA 1); Ex 33:20 (the hidden face, ISA 15); Gen 3:19, Eccl
12:7 (ISA 17, TU, KSU); Deut 6:4 (SVU 3.2); Isa 40:18 (SVU 4.19); 2 Kgs 4:34 and 2:9 (the dying father, KSU 2.15);
Gen 27:27 (KSU 2.11); 1 Sam 10:1 `וַיִּצֹק עַל רֹאשׁוֹ`, 10:24 (the anointing and the acclamation, AB 8); 2 Kgs 11:17 (the
coronation oath); Judg 9:10–11 (the fig among the trees); Exod 3:14 [divergence] ("who I am, that I am", AB 8).

## Decisions taken (minor, by the coordinator)
- **Placement:** the plan named "a new corpus of the Upaniṣads"; they became projects 12–20 of the Vedic corpus beside
  the Kaṭha (project 8), because one renderings file and one tool bind them; the AB 7–8 is project 11, and AB 7.13–18
  moved into it (project 4 embeds it).
- **Base:** DCS (CC BY 4.0) for the AB, Kena, Kauṣītaki, Muṇḍaka, Taittirīya and Aitareya; GRETIL for the Īśā, Praśna,
  Māṇḍūkya, Śvetāśvatara. DCS's labels are its lines (the headings give Hume's numbers). DCS gaps are recorded, never
  filled.
- Renderings (all in §5.8 and §11.36–§11.44): *abhiṣeka* `יציקה` (not `משח`); *bráhman* `נֹסַח` kept from the Kaṭha;
  *upa-√ās* `סגד`; *śiva* `המיטיב`; the feminine self of AIU; *purohita* `המועמד־בראש`; *raśmi* of the sun `קרן`;
  *pāpman* `חטא` / *pāpa* `רע`; the present of √*bhū* `נעשה`; the wedding formula to the king masculine (AB 8.27.4a);
  splits by sense recorded (*kratu*, *apyaya*, *samṛdh*, *dhī* / *manas* for now).

## Questions for the user
- *bráhman* is `נֹסַח` ("formulation") in the Upaniṣads too, following the Kaṭha's decision of Round 5, so that one
  Hebrew runs from the Rigveda's formulation to the Upaniṣads' absolute (a note at each text's first occurrence). If you
  prefer a separate word for the Upaniṣads' brahman (`בְּרַהְמַן` transcribed, or another), it is a script-wide change.
- The royal anointing (*abhiṣeka*) is `יציקה` ("pouring"), to keep `משח` / `מָשִׁיחַ` out; the parallel with 1 Sam 10:1
  (`וַיִּצֹק`) shows in the apparatus. Confirm, or ask for `משיחה`.

## Problems and skipped items
- **TITUS down** (since 2026-12-14): nothing was left waiting for it – DCS covered the four texts the plan assigned to
  TITUS. The old TITUS bases (AB 7.13–18, ŚB 1.2.3, 1.8.1) are read from the annotated files on this VM.
- **DCS omits passages** (each marked at its line): Muṇḍaka 1.1.2ab, *satyavāhāya*, 1.1.6 *agrāhyam avarṇam*, 1.1.9
  *nāma*; Kena 4.1, 4.10, 4.15; Taittirīya 1.4.10, 2.1.19; Kauṣītaki 2.3, 2.9, 3.4.11, 4.19.15–16; AB 7.11.1, 8.11.2;
  and the Praśna (GRETIL) has seven copying slips, translated as corrected and noted. They wait for an edition (TITUS
  or a page scan) to be filled.
- The SVU פירוק mostly lacks lemmas (GRETIL has no morphology), so `lexmap` sees little of it.
- **Tool limit, left for a tool session:** a `[היתר שם: …]` escape silences every name check in its entry; one hid a
  failed check (fixed). The corpus's ≈ 70 escapes would need their word named before the rule can be tightened.
- No quota stop; no VM restart. Pre-review copies of four annotated files are in the scratchpad only.

## Cross-corpus splits left for the lead
- *śloka* `בית` (Upaniṣads) / RV `שמע`; *svārājya* `שלטון־עצמי` (TU) / `מלכות־עצמית` (AB); *śastra* `דברי השבח` /
  `דקלום`; *śarīra* `גוויה` (Kaṭha) / `גוף`; *avyaya* `שאינו פוחת` / KU1 `אינו כלה`; *varcas* `הדר` (AB) / RV `זוהר`;
  *payas* `חלב` (AB) / RV `לשד`; *indriya* `עוצמה` (AB) / KU `חוש`; *āditya* `שמש` (= *sūrya*); *samṛdh* `הצליח` /
  `קיים`; *dhī* / *manas* / *citta* all `מחשבה`; *vaiśvānara* transcribed in MAU (the name rule) beside translated
  *taijasa* / *prājña*.
