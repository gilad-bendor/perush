# Brief supplement: the Upaniṣads and the Aitareya Brāhmaṇa 7–8 (Round 9 run 3)

Read `translator-brief--vedic.md` first: it binds you whole. This file adds what differs for these texts.

## 1. The texts, their keys, their bases
| Project | KEY(s) | Text | Base |
|---|---|---|---|
| `11-איתרייה-ברהמנה-טקס-המלכות/` | AB7.1-12, AB7 (7.13–18, done in Round 5), AB7.19-34, AB8 | the Aitareya Brāhmaṇa, pañcikās 7–8 whole: the king's sacrifice, Śunaḥśepa, the king's drink, the great anointing of Indra and of the king, the king's purohita | DCS (7.13–18: TITUS, as translated in Round 5) |
| `12-איתרייה-אופנישד/` | AIU | the Aitareya Upaniṣad | DCS |
| `13-טיתיריה-אופנישד/` | TU1, TU2, TU3 | the Taittirīya Upaniṣad (the three vallīs) | DCS |
| `14-קאושיתקי-אופנישד/` | KSU1–KSU4 | the Kauṣītaki Upaniṣad (= Śāṅkhāyana Āraṇyaka 3–6) | DCS |
| `15-קנה-אופנישד/` | KENA | the Kena Upaniṣad (= Jaiminīya Upaniṣad Brāhmaṇa 4.18–21) | DCS |
| `16-אישאוואסיה-אופנישד/` | ISA | the Īśā Upaniṣad (Kāṇva) | GRETIL |
| `17-מונדקה-אופנישד/` | MUU | the Muṇḍaka Upaniṣad | DCS |
| `18-פרשנה-אופנישד/` | PRU | the Praśna Upaniṣad | GRETIL |
| `19-מנדוקיה-אופנישד/` | MAU | the Māṇḍūkya Upaniṣad | GRETIL |
| `20-שווטאשווטרה-אופנישד/` | SVU | the Śvetāśvatara Upaniṣad | GRETIL |

- **DCS** (Hellwig's Digital Corpus of Sanskrit, CC BY 4.0): `data <KEY>` shows **every word with its DCS lemma and
  morphology** (`form` – lemma (UPOS; features)): a human-checked annotation, but check every form that carries a tense,
  a parallel or a gate (`mw <lemma>`). The text is the *analysed* text – sandhi resolved, compounds split (`sarva vidyā
  pratiṣṭhām` = *sarvavidyāpratiṣṭhām*): explain the compounds in the פירוק as compounds. A label is `<section>.<DCS
  line><sentence letter>` (`13.2b`, `1.2.3a`): a DCS line is usually one verse, half a verse, or a prose sentence group.
- **DCS can omit a passage.** Before drafting each section, read it beside Hume 1921 (Upaniṣads) or Keith 1920 (AB) and
  list every gap you find (Muṇḍaka 1.1.2ab is one). A gap is never filled from memory: write the entry of the line
  before or after as usual, and add `- **הערות:** חסר בבסיס (DCS): …` with what Hume/Keith show there; list all gaps in
  your project section ("Base problems"), for the coordinator.
- **GRETIL** texts have no morphology: parse every word yourself (`mw`). The Praśna's root text was extracted from the
  bold type inside Śaṅkara's commentary: if a section contains commentary (compare Hume), say so in the entry and in
  your final message – do not translate commentary as text.
- `tr` has no aligned translation for these texts: the rank-3 translations are the public-domain **Hume 1921** (`grep` in
  `../sources/Archive-org--PD-translations/Hume-1921--Upanishads_djvu.txt`; Hume's own numbering) and **Keith 1920**
  (HOS 25: AB 7–8 = his books xxxi–xl; the OCR writes ś as `9`, `q`, `f`, `j`). Read them **after drafting** each
  section. Olivelle 1998 and Roebuck 2003 are copyrighted and not in the folder: name a reading only when you are sure
  of it.

## 2. The line, the prose and the verse
- One base line (one label) = one Hebrew line. Verse halves (ISA, SVU, and the verses inside the prose texts) keep the
  sentence running over the line end, as the Kaṭha does.
- Particles as in renderings §2.1: `ha`, `vai`, `u` not translated; `iti` closes speech (a colon opens it, quotation
  marks only where needed).
- **Refrains and repeated sequences are the texture of these texts** ("he who knows thus …", the litanies of TU 1, the
  sheaths of TU 2, the twelve persons of KSU 4, the anointing formulas of AB 8, the oath of the king): fix the Hebrew of
  the first copy and copy it exactly; `data` shows identical and similar lines with their Hebrew, and `verify` lists every
  difference.

## 3. Renderings
Renderings §5.8 pre-sets the key terms (*ātman* `נֶפֶשׁ`, *bráhman* `בְּרַהְמַן`, *prāṇa* `נְשִׁימָה`, the faculties, *om*
`אוֹם` …) and F5 / F15 (`אמר`; *ya evaṃ veda* `מי שיודע כך`). They follow the Kaṭha (project 8), whose Hebrew binds
these texts wherever the Sanskrit is the same (`lexmap`, `grep`). **The first translator of this run fixes the open rows**
(*upa-√ās*) and records them in Proposals; every later part follows them.

## 4. Echo control for these texts
No contact with Israel. The Bible's vocabulary of creation (Aitareya 1: the self alone in the beginning creates the
worlds, the man, the guardians; TU 2.6: "he desired: may I be many"), of the breath of life (`נשמת חיים`), of the one
God (`ה' אחד`, Deut 6:4; Īśā "the Lord"), of wisdom and its fear (Prov 1:7) must not be manufactured: the reserved words
of §7 hold (`בָּרָא`, `נְשָׁמָה`, `בְּרֵאשִׁית`, `אֱלֹהִים` never); *īśa* `אדון`/`השליט` by sense, never `ה'`. Record a
real shared motif (the self alone and wishing for a second, Gen 2:18; the breath that is life, Gen 2:7; the king's
anointing, 1 Sam 10, 16; Ps 2) as a shared motif, in the apparatus, with the verse printed first.
