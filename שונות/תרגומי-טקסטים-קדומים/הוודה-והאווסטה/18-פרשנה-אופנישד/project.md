# 18-פרשנה-אופנישד – the Praśna Upaniṣad, whole (PRU)

Part of the Vedic and Avestan corpus (`../corpus.md`); renderings `../renderings.md` (§5.8 for these texts, and the
Kaṭha's precedents §11.7, §11.21); briefs `../translator-brief--vedic.md` + `../translator-brief--upanishads.md`.
Round 9 run 3 (plan: `../../translation-program.md`, "Round 9", run 3; report `../../reports/round-9/run-3.md`).

## Scope
Six seekers, six questions to Pippalāda: the creatures (matter and breath), the gods of the body, the breath's birth, sleep and dream, the syllable om, the person of sixteen parts. Base GRETIL (the bold root text in Śaṅkara's commentary; `gretil_prasna.tsv`; 2.9 corrected, `PRASNA_FIX`).

Line data: `python3 -I -B ../vedic_tools.py data <KEY>`; the units and line counts: `units`.

## Decisions (Round 9 run 3, the coordinator)
- **Where:** the plan proposed a new corpus of the Upaniṣads; they became projects of this corpus beside the Kaṭha
  (project 8), because one renderings file and one tool (`vedic_tools.py`) bind them, as they bind the Kaṭha.
- **The base** (TITUS, which the plan named for the Kena, the Muṇḍaka, the Kauṣītaki and the AB, has not answered since
  2026-12-14): DCS (CC BY 4.0) or GRETIL (CC BY-NC-SA 4.0), converted by `vedic_tools.py convert` into committed TSVs
  (`../renderings.md` §1).

## Progress log

## PRU 1.1a–6.8b (Round 9 run 3, translator U, part 5)

### Scope
The whole Praśna Upaniṣad, 251 lines: `annotated-PRU.rtl.md`, intro, head; built `translation-PRU.rtl.md` + `translation.rtl.md`. Headings by praśna (Hume's numbers = the base's).

### Sources consulted
- Base: GRETIL (`../../sources/GRETIL/gretil_prasna.tsv`), the bold root text extracted from Śaṅkara's commentary (2.9 corrected in `PRASNA_FIX`); no morphology – parsed by hand (MW).
- Hume 1921 (OCR ≈ 23302–24060): every section compared after drafting.

### Decisions
- Names (proposals): Sukeśan Bhāradvāja `סוּקֵשַׁן בְּהָארַדְוָאגַ'ה`, Śaibya Satyakāma `שַׁיְבְּיָה סַטְיַקָאמָה`, Sauryāyaṇin Gārgya `סָאוּרְיָאיַנִין גָּארְגְּיָה`, Kausalya Āśvalāyana `קָאוּסַלְיָה אָשְׁוַלָאיַנָה`, Bhārgava Vaidarbhi `בְּהָארְגַּוָה וַיְדַרְבְּהִי`, Kabandhin Kātyāyana `קַבַּנְדְּהִין קָאטְיָאיַנָה`, Pippalāda `פִּיפַּלָאדָה`, Hiraṇyanābha `הִירַנְיַנָאבְּהָה`; *vrātya* `וְרָאטְיָה`; the three fires `גָּארְהַפַּתְיָה`, `אַנְוָאהָארְיַפַּצַ'נַה`, `אָהַוַנִייָה` (glossed).
- Formulas (copied): `ואז שאל אותו X:` (2.1a, 3.1a, 4.1a, 5.1a, 6.1a; 1.3a `ואז בא X ושאל:`); `אמר לו:` (×6, = MUU 1.1.5a); `על כך – בית זה:` (×3); `כחישורים בטבור המרכבה` (2.6a, 6.6a, MUU 2.2.11a); *tad etad ṛcābhyuktam* `זה נאמר בפסוק:` (= MUU 3.2.18a); *bhagavan* `נכבד`; *somya* `יקירי` (`[היתר שם]` at every line).
- *rayi* `עושר` (RV precedent, one Hebrew, "matter" in the note) and *prāṇa* `נשימה`; the hymn 2.5–2.13 addresses the breath in the 2nd person feminine.
- The five breaths with TU's words (*apāna* `הנשימה־הנכנסת` against Hume's "out-breath", noted); *mātrā* `יסוד` (MAU); *kalā* `חלק` (SVU); *oṃkāra* `צליל־האוֹם`.
- *puṇya* `כשר` (`טוב` is gated, the root ברך is *āśis*'s); **KSU2 2.3.2a changed from `מבורך` to `כשר`** to match (it had passed the gate only because *jānu* in the same line licenses ברך).
- Others: *svadhā* (the fathers) `סְוַדְהָא`; *vahni* `מוביל`; *raśmi* `מיתר` (RV, ISA); *grāma* `יישוב`; *iṣṭāpūrta* `הזבחים ומעשי הנדיבות`; *pitṛyāṇa* `דרך־האבות`; *brahmacarya* `הליכה־בנֹּסַח`; *śraddhā* `אמונה`; *pādodara* `הזוחל` (`נחש` is *ahi*'s).

### Base problems (GRETIL against Hume 1921)
- No commentary words found inside the root text.
- Typos, translated as corrected and noted: 1.7b *dacābhyuktam* = *ṛcābhyuktam*; 1.10b *ayam* = *abhayam* (Hume "the fearless"); 2.1a *ata* = *atha*; 4.4b *vāvana* = *vāva*; 4.5b *dṛṣṭaṃ iṣṭam* = *dṛṣṭaṃ dṛṣṭam*; 5.5e *jīvadhanāt* = *jīvaghanāt*; 6.4b *śadvāṃ* = *śraddhāṃ*.
- Order/segmentation: 4.10a stands before its conditional (Hume after); *yas tu somya* of 4.11 has slipped to the end of 4.10b; 4.10c *sa sarvaḥ* for *sa sarvajñaḥ* (Hume).
- 5.7a: the base keeps Yajus → atmosphere, Sāman → beyond (as 5.4–5.5); Hume's translation swaps them.
- PRU 2.4c / 2.4e: the same Sanskrit, different Hebrew gender (the breath / the king bee) – justified in the apparatus; `verify` lists it.

### Open decisions
- *rayi* `עושר` for "matter" (keeps the RV word; a reader may need the note).
- *puṇya* `כשר` (new) – also in MUU 1.2.9a, 3.1.4a and KSU2.

### Key parallels
None tagged in this text.

## Parallels index
