# Review of SVU (the Śvetāśvatara Upaniṣad) – Round 9 run 3, reviewer R1

Scope: all 226 lines. Chapters 2–6 compared with Hume 1921 line by line (the translator had compared only chapter 1 and
the borrowed verses); chapter 1 and the borrowed verses read for consistency. Base: GRETIL (no morphology; forms checked
with MW where a fix depended on them).

## Counts (lines fixed)
| Kind | Lines |
|---|---|
| fidelity (a word missing, doubled or misread) | 5 |
| tense / mood / voice / number | 5 |
| consistency (one Hebrew per lemma, corpus precedent) | 8 |
| Hebrew (spelling) | 1 |
| notes only | 1 |
| brackets | 0 |
| **total** | **20** |

After the fixes: `build SVU`; `verify SVU --strict` 0 problems; `check_bible_quotes.py` on the annotated, intro and built
files 0.

## Fixed lines
| Label | Before | After | Why |
|---|---|---|---|
| 2.5b | `ישמעו כל בני האלמוות` | `שומעים כל בני האלמוות` | *śṛṇvanti* is a present indicative (the RV 10.13.1 source has the imperative *śṛṇvantu*; the base does not) – noted in the פירוק |
| 2.6a | `במקום שבו משפשפים את האש` | `במקום שבו האש נחבצת` | *abhimathyate* is passive (voice); √*manth* is `חבץ` in RV 3.23 / 3.29 (fire-churning) |
| 2.8b | `ישוט היודע … על פני כל הזרמים` | `יעבור היודע … את כל הזרמים` | pra-√*tṝ* "cross over"; √*tṝ* `עבר` in the corpus (KU, RV) |
| 3.4a | `מקורם ומוצאם של הָאֵלִים` | `מוצאם והתהוותם של הָאֵלִים` | *udbhava* `התהוות` at 3.1b; *prabhava* `מוצא` as in KU2 6.11b (*prabhavāpyayau* `מוצא וכיליון`) – one Hebrew each |
| 4.12a | same | same | the parallel line, kept identical with 3.4a |
| 3.6b | `אל תפגע באדם, בעולם.` | `אל תפגע באדם, בעולם הנע.` | *jagat* `העולם הנע` (RV, KU, ISA) |
| 4.10b | `כל העולם הזה` | `כל העולם הנע הזה` | *jagat* (as above); `עולם` alone is *loka*'s |
| 6.17b | `בעולם הזה` | `בעולם הנע הזה` | *jagat* (as above) |
| 3.21b | `שאומרים עליו (שאין לו) לידה` | `שאומרים על עצירת לידתו` | *janmanirodha* "the stopping of birth": *nirodha* was only inside `( )` |
| 4.3b | `אתה, משנולדת, פניך לכל עבר.` | `אתה, משנולדת, נעשה בעל פנים לכל עבר.` | *bhavasi* "you become" was not rendered |
| 4.4a | `הפרפר הכחול … עב־הרעם` | `המעופף הכחול … (הענן) הרה־הברק` | *pataṅga* "the flier" (Hume "bird"; "butterfly" is a guess); *taḍidgarbha* "having lightning in its womb" – thunder is not in the word |
| 4.8a | `הפסוק – בבלתי־כלה` | `הפסוקים – בבלתי־כלה` | *ṛcaḥ* nominative plural (RV 1.164.39); the note adds *akṣara* "syllable" and Hume's genitive reading |
| 4.12b | `ראו את עֻבַּר הַזָּהָב בהיוולדו` | `שראה את עֻבַּר הַזָּהָב בהיוולדו` | *paśyata* inside the *yaḥ* clause is the augmentless 3 sg middle ("who saw"; Hume "who beheld"), not an imperative plural |
| 5.8b | `נראה גם אחר, נחות,` | `נראה גם הנחות,` | one word (*avaraḥ*) rendered twice |
| 6.4b | `כליון` | `כיליון` | plene spelling; the Kena's *vināśa* `כיליון` |
| 6.6b | `אדון המזל` | `שליט המזל` | *bhageśa* = *bhaga* + *īśa*; *īśa* is `השליט` (6.7b *bhuvaneśa* `שליט ההוויה`), `אדון` is *pati*'s |
| 6.8a | `ואין לו כלי` | `ואין לו איבר` | *karaṇa* is `איברים` at 6.9b (Hume "organ" both times) |
| 6.18a | `שהעמיד לפנים … ושגר לו` | `שמעמיד תחילה … ומשגר לו` | *vidadhāti*, *prahiṇoti* are presents (Hume "who of old creates … delivers"); `תחילה` = *pūrvam* as at 6.5b |
| 6.23b | `יאירו … יאירו` | `מאירים … מאירים` | *prakāśante* present indicative |
| 5.3b (note) | "הְיוּם: the Lords" | Hume reads *yatīn* "his Yatis" (RV 10.72.7); the base *patayaḥ* translated | the note misquoted Hume |

## Base gaps
- Confirmed: 1.1a (Hume's frame *brahmavādino vadanti* absent), 2.2b (three-pāda verse, `%` in the base), 6.13a
  (*nityo nityānām* – probably *nityo 'nityānām* with the avagraha dropped; the Kaṭha's Hebrew is right).
- Readings that differ from Hume's text but are not gaps (translated from the base, noted): 2.1a *tatvāya* (√*tan*) vs
  Hume *tattvāya*; 5.3b *patayaḥ* vs *yatīn*; 2.5b *śṛṇvanti* vs the RV's *śṛṇvantu*.
- No other gap: chapters 2–6 have Hume's verse counts and every pāda.

## Checked and kept
- The refrains (`כשיודעים את הָאֵל – משתחררים מכל החבלים.` ×5, `המקיף היחיד של הכול` ×4, `יחבר אותנו נא בשכל בהיר.` ×3)
  and the copies from KU / RV 10.90 / RV 10.121: identical (`verify`: 0 differences).
- Notes and intro scanned for `ברא`, `נשמה`, `אלוהים`, `משיח`, `חטא`, `כפר`, `רקיע`, `דמות`, `צלם`: only in "reserved" remarks
  and the printed Isa 40:18; `טוב` only in a "reserved" remark. The three הקבלה entries (3.2a Deut 6:4, 4.19b Isa 40:18,
  6.20a Isa 34:4) carry a tag and a printed verse (`check_bible_quotes` 0).
- 3.2a `לא עמדו לשני`: *tasthe* sg., read as an impersonal (Hebrew impersonal plural) – kept.

## Open questions (for the coordinator)
1. *kratu* `רצון` at 4.9a, in a list of rites (*chandāṃsi yajñāḥ kratavo vratāni*: Hume "ceremonies"): the one-Hebrew
   rule gives `הרצונות`, which reads oddly here (a split *kratu* "rite" was flagged `(?)` in §11.40).
2. The SVU פירוק mostly gives the form and the Hebrew without the lemma, so `lexmap` sees almost none of it; a lemma pass
   would let the tool check this text.
3. The optatives in relative clauses (5.2b *paśyet*, 5.5a–b, 6.4a) are rendered as presents (as Hume); kept as a
   systematic choice.
4. 6.7a *daivata* `האלוהות` – not a reserved string, but theological in tone; kept.
