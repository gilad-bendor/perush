# Brief for the independent reviewers of Round 9 run 3 (the Upaniṣads and AB 7–8)

You review texts another translator drafted. Corpus folder: `/home/user/perush/שונות/תרגומי-טקסטים-קדומים/הוודה-והאווסטה/`
(tools from there: `python3 -I -B vedic_tools.py …`). Never ask questions; do not commit; no sub-agents.

## Read first
`translator-brief--vedic.md` and `translator-brief--upanishads.md` (the rules the translators followed), `renderings.md`
§2, §5.8, §7, §8 and §11.36–§11.41 (what this run fixed), and the guidelines' §5.2 ★ rules and §6.8 (notation).

## What to do, for each key you are given
1. **Fidelity, line by line** against the base (`data <KEY>`: the DCS lemma and morphology, or the GRETIL line) and,
   for completeness, against the public-domain translation (Hume 1921 for the Upaniṣads, Keith 1920 for the AB, in
   `../sources/Archive-org--PD-translations/`): every content word rendered; nothing added outside `( )`; every
   negation, tense, mood, voice, person and number right; each base gap the translator listed really is a gap (and no
   other gap was missed). Fix the line (the `>` line and the פירוק / notes that go with it).
2. **Consistency:** `lexmap` on the key's lemmas – one Hebrew per lemma unless a split is recorded in renderings §11 or
   the entry; the formulas (renderings §8) and refrains copied exactly; the repeated and shared verses identical with
   their first copy (other Upaniṣads, the Kaṭha, the RV: `data` shows "identical"/"similar"); names vocalized at
   their first occurrence per file.
3. **Hebrew and echo control:** plene and unvocalized except names, ambiguous words and the §7.3 traps; no biblical
   phrase the source does not justify – in the `>` lines **and in the notes and intros** (the tool checks `>` lines
   only: scan notes for `ברא`, `נשמה`, `אלוהים`, `משיח`, `חטא`/`כפר` (in a Vedic sense), `רקיע`, `דמות`/`צלם`); the
   gates that passed by accident (a licence from another word in the line: `ברך`, `טוב`, `קדש`) – check each hit of
   `grep '<root>'` on your keys.
4. **Apparatus:** every **הקבלה** has a tag, a verse printed first (`python3 -I ../tools/check_bible_quotes.py --show
   <ספר> "<פרק> <פסוק>"`) and the words "a shared motif across cultures that never met".
5. After your fixes: `build <KEY>`, `verify <KEY> --strict` (0 problems), `python3 -I ../tools/check_bible_quotes.py` on
   the annotated, intro and built files (0).

## Report
Write `<project>/review--<KEY or group>.md` (English): the counts of lines fixed by kind (fidelity / brackets / tense-mood /
consistency / Hebrew / notes), a table of every fixed line (label, before, after, why), the base gaps confirmed or
added, the open questions. Final message (short): the counts, the three most important fixes, anything the
coordinator must decide.
