# Translator brief: the writings of the Hittite kings (Round 12 run 3)

Written 2026-12-23 by the run's coordinator, before the first line. **Binding for every translator and reviewer** of the keys AT, HA,
HT, PC, TP, AH of `tools/hittite_tools.py` (and of the corpus's second part). It adds to `../translation-guidelines.md` (read it: the ★
rules of §5.2 bind you) and `../חוקים-ובריתות/translator-brief--hittite.md` (read it in full: the grammar mapping, the entry format, the
tools). Then read **`renderings.md` here in full**, and `../תפילות-חתיות/renderings.md` P0–P4.

## 1. The texts
| KEY | Text | Project | Entries | Base |
|---|---|---|---|---|
| AT | The text of Anitta (CTH 1), Old Script, 17th–16th c. BCE: the oldest Hittite (Indo-European) text | `1-אניתה/` | 79 | our composite |
| HA | The Annals of Ḫattušili I (CTH 4), Hittite version | `2-ימי-חתושילי-הראשון/` | 153 | our composite + the Akkadian KBo 10.1 |
| HT | The Testament of Ḫattušili I (CTH 6) | same | 158 | our composite (one bilingual tablet) |
| PC | The Palace Chronicle (CTH 8) | same | 121 | our composite |
| TP | The Proclamation of Telipinu (CTH 19), c. 1500 BCE | `3-הצהרת-תליפינו/` | 241 | our composite + the Akkadian KBo 71.215+ |
| AH | The Apology of Ḫattušili III (CTH 81), c. 1260 BCE | `4-האפולוגיה-של-חתושילי-השלישי/` | 377 | HPM (G. Stivala), German translation = rank 3 |

In the five composites the unit is the **tablet line**, not the clause: a sentence runs over line ends. Keep each line's own words in its
own Hebrew line (guidelines §6.1); end it with a comma or nothing. In AH the unit is the clause. The five have **no open modern
translation**: there is no rank 3 on disk, so say "קריאתנו" at a crux, and never quote a scholar's wording from memory. (You may know Hoffner,
Goedegebuure, Neu, van den Hout, Hoffmann, Steiner: do not cite them unless their text is in the repository.) The `note` column of the composites names
every restoration and every word taken from another copy.

**The Akkadian versions (HA, HT, TP)**: `data` shows them as `ms Akk. …`. Read them at every line. Where the Hittite is broken and the Akkadian
has the words, the Hebrew takes them with the tag `{אכדית: …}` (a whole line: `{אכדית}` at its start). Where both stand and differ (a number, a god's
name, a subject, a plus or minus), the line follows the Hittite and **נוסחים** gives the Akkadian (transliterated in backticks) with a Hebrew gloss.
At the hand-off list all such differences in `project.md` (in English) under `### The Hittite and the Akkadian versions: differences (<KEY>)`,
a table: line, Hittite, Akkadian, what it changes.

## 2. How to work
- Skeletons, with every label and heading, are in the folder named in your prompt (`<KEY>.md`). Append each finished section to
  `<project>/annotated-<KEY>.rtl.md`, **and save after every section** (a quota stop loses only what is not on disk). The file starts
  with `# <title> – תרגום מבואר` and one Hebrew paragraph (base, unit, signs); then the sections. Give each `## ` heading a short Hebrew title after the §.
- `python3 -I -B tools/hittite_tools.py data KEY FROM TO` before each section (one call for a whole section). `lemma '<regex>'` before you fix a new
  word: how the other Hittite texts rendered it. `lexmap '<regex of a lemma>'` on your finished file: one Hebrew per lemma (it takes a lemma, not a KEY).
- Write `` `@` `` for the base line and run `fill`. `verify KEY` after each section.
- **The entry**: `### label`, `` `@` ``, `> ` the Hebrew, then bullets **פירוק** (every content word: `` `form` – lemma "gloss", morphology
  ("Hebrew") ``) and, only where there is something to say, **נוסחים**, **תרגומים**, **הקבלה**, **הערות**, **הערת שוליים** (a footnote of the clean
  translation: at most a dozen per text). A line that repeats an earlier one gets the same Hebrew and `- **פירוק:** כמו <label>.` plus only its new words.
- ★ **Unvocalized, plene, from the first line**; vocalize a name at its first occurrence in the file, the ★ names and the traps always. Read your `>` lines
  alone at the end, without the source: does a word read as another word?
- ★ **Brackets** (renderings, the end of G1): a restored ending → none; a restored stem → the whole Hebrew word; never inside a Hebrew word.
- ★ **Print each verse before quoting it** (`python3 -I tools/check_bible_quotes.py --show <book> "<ch> <v>"`), and quote as
  `` `…` (ספר פרק:פסוק) ``; the reference follows the quotation. Run `check_bible_quotes.py` on your files.
- ★ **Rank 3 (AH only) after drafting** (`tr AH FROM TO`), quoted only from the tool's output. Note a disagreement.
- ★ **Reserved words** (renderings §H3, §H4) bind the notes and intros too: a note may quote a verse, its own prose does not borrow
  (`בחר`, `משיח`, `עולם`, `ברית`, `יורש`, `צדק` …). A gate that blocks a correct word is reported (`[היתר שער: <word>]` in the entry, and in Proposals),
  never written around.
- **Tense:** preterite → past (never a consecutive `וַיֹּאמֶר`); -*ške-* → `היה + participle` or an adverb where it carries weight; present in laws and
  threats → future; imperative -*du*, -*ten* → jussive / imperative; prohibitive *lē* → `אל` + future; *natta* / *UL* → `לא`. The old particles *ta*, *šu*,
  *nu*, -*(a)šta*, -*(a)pa* are not translated one by one, but the פירוק names them.
- **Notes say what the lines say.** Background comes from the text, another text in this folder, or a dictionary: no claim from general knowledge
  ("the first constitution", "a coup", dates of battles) without a source on disk. A debated word is `?` or `*…*`. The words "propaganda" and "usurper"
  judge: say what he did.
- **Formulas**: fix the Hebrew of a repeated line at its first copy and copy it byte for byte (AT "at night, by force"; HA "I destroyed it … its gods I
  took up … to the Sun-goddess of Arinna I brought"; HT the bread and water; TP §§1–8 the refrain; AH "Ištar, my lady, held me by the hand").

## 3. What to look for (never "translate as"; read the transliteration first)
- **AT:** who speaks, to whom ("speak!"); father and son and "after my father"; the city taken at night, whose sons are spared, "he made them mothers and fathers"; the Storm-god, Šiu, the
  Throne; the curse on a king who resettles Ḫattuša and on whoever breaks the tablet; what is sown where the city stood; the hunt (count the
  animals); the man of Purušḫanda and the iron throne; who sits at the right. ↔ יהושע ו:כו; שופטים ט:מה; דברים כט:כב; מלכים א ה:ג; מלכים א י:יח–כ.
- **HA:** a year's formula; the gods of the conquered carried off to one goddess's house; "the Sun-goddess put me in her lap and took my hand"; the king as a lion;
  crossing the Euphrates, and Sargon; the kings harnessed to a wagon; the slave women whose hands he took from the millstone. ↔ שמואל א ה:א–ב;
  שמואל ב ח:ז–יב; ישעיהו מה:א; ישעיהו מו:א–ב; שמות יא:ה; יהושע כד:ב; איכה ה:יג.
- **HT:** a sick king speaks to the assembly and the nobles; the sister's son and his mother "the snake"; the new son, a child; the lion; the three years; "your
  heart"; the daughter; the grandfather's words that were not kept; "this tablet month by month"; the old women; the last line, "in the earth". ↔ מלכים א
  א–ב; שמואל ב יג–יח; דברים יז:יח–כ; דברים לא:י–יג; תהלים ב:ז; משלי א:ח; בראשית מז:כט–ל.
- **PC:** short stories of officials who erred and what the king did; the pebble in the bread; the salt in the cup; the seating; the archery and the wine. ↔ מלכים א י:ה;
  שמואל א כ:כה; בראשית מ:א–ב; אסתר א.
- **TP:** unity and disunity in one refrain; blood for blood, and the gods who seek it; the queen and her sons in Tagarama; the five brothers spared; the
  assembly; the law of succession; the assembly's power over a king; no evil to the house of the guilty; the storehouse towns; the lord of blood; sorcery. ↔
  שופטים ט; שמואל ב יד:ז, כא; מלכים א ב; מלכים ב יא; דברים כד:טז; במדבר לה:יט–לא; שמות כב:יז; בראשית מא:מח–מט.
- **AH:** a youngest son given to a goddess as a child to live; the envy of men; the "wheel"; the goddess who runs before him; witchcraft; the marriage; seven years of
  bearing; the challenge "come, Ištar and the Storm-god shall judge"; "like a pig in a sty"; the brother's respect as the reason; the house given to
  Ištar. ↔ שמואל א א–ג, טז–יח, כ, כד, כו; שמואל ב ב, ה; תהלים ב; דניאל ד:יג.
- **The ancient mind (הערות):** what makes a king right in his own eyes and in his gods'; the fear of blood; the god who holds a hand; the family as the
  measure of the land; the anger and tenderness of an old man.

## 4. Hand-off
In the project's `project.md`, under `## Proposals`, a section `### <your role>, <KEYS>`: the fixed strings, new renderings (word → Hebrew,
lines), pre-set rows you changed and why, gate or name bugs, cruxes, the version table. Also write `<project>/translation--intro-<KEY>.rtl.md` for each
key (a `# ` title, then a short Hebrew introduction: what the text is, its date and tablets, the base, what is missing, how to read the brackets
and the tag; no paragraph opens with bold). Then report in a few lines. **Do not run git; do not edit the renderings, the tool or another key's
files.**

## 5. For the independent reviewers (one per text or pair of texts; never its translator)
**Three separate readings of the whole text, one after the other, each with its own count of changed `>` lines and its own list:**
1. **Fidelity, blind.** Section by section: open only `data KEY FROM TO --blind` (never the annotated file), parse every form, and **write your own plain reading of each line to a scratch
   file on disk**; when the section is written, open our Hebrew and compare. If you could not keep it blind somewhere, say where. Then decide each difference by the transliteration, the other copies, the Akkadian version, a dictionary headword.
   Look for: who acts and to whom; voice, tense and mood; a lost negation or question; a word left out or added without `( )`; a bracket on the wrong word, or inside a word; the tag `{אכדית: …}` (is it really only in the Akkadian? is the gloss
   right?); a guess without `*…*` or `?`; a פירוק gloss beside the neighbouring word.
2. **Consistency.** One Hebrew per lemma and per formula (`lexmap '<regex>'`, `lemma '<regex>'`), across all the texts of this corpus and against the renderings; the names; repeated lines byte for byte; `verify` lists "repeated lines".
3. **Hebrew, alone.** Print only the `>` lines and read them without the source: does it read as dignified Hebrew; is there a plene word that reads as another word; defective spelling; verb pushed to the end for no reason; `ואילו` where the Hittite -*ma* only
   links (use `ו־`); a name between commas heard as an address.
**Notes, intros, footnotes, headings:** cut what the line does not say (judgements, background from general knowledge, a scholar's view without a source on disk); reserved words in their own prose (`חסד`, `לעולם`, `תורה`, `בעל`, `יורש`, `ברית`, `משיח`, `צדק` …) unless a verse is quoted; each
[tag]: is the parallel really in the line, is the tag right; the footnotes (at most a dozen) are what a reader must know.
**The first translators' own list of slips:** glosses beside the wrong word in broken lines; glosses that rest only on the data's German; notes that interpret; brackets of half-preserved words; reserved words in notes; verb-final Hebrew; `ואילו` for every -*ma*; `הָאֵלָה` "the goddess" beside `האלה` "these".
Apply your corrections yourself (exact edits; keep the פירוק in step with the line), never rewrite what is only a matter of taste, and leave a crux open that the source leaves open. Then `verify KEY --strict`, `check_bible_quotes.py`. Report per pass: the count and the list of changed lines (label: old → new, reason in a few words), the
commonest slips (for the next reviewer), and what you doubted but left. Append the same, short, to `project.md` as `### Reviewer <n>, <KEYS>` under `## Proposals`.

**Reviewer 1's list of commonest slips (AT, HA; 2026-12-23):** notes that draw a moral or explain the king's motive; a sequence claimed in a note but contradicted a section later; `( )` around a word that is in fact written; a fully restored number without a bracket; a gap placed in the wrong line; an uncertain Akkadian
verb glossed with one meaning only; `האלה` for "the goddess" in notes and headings; verb-final lines that are not formulas; a heading left empty.

**Reviewer 2's list (HT, PC; 2026-12-23; 95 of 279 lines changed):** `( )` around words that are in the text, and `[ ]` around fills the composite does not have; `{אכדית}` on words the Hittite preserves; unbracketed words of which only a sign or two are left; present forms read as past (*šaggaḫḫi*, *arta*), and *nāwi* + present "had not yet";
possessive clitics (-*šmit* against -*mit*: "their" / "my"); subject and speaker wrongly carried on; an iterative or a participle read as a plain past; verb-final `X Y היה`; plene words that read as another word (`ליבו` "his heart" / `לִיבּוּ`).

**Reviewer 3's list (TP; 2026-12-23; 79 of 241 lines changed):** verb-final lines that are not formulas; `ממש` for a -*pat* that means "only"; brackets, tags or asterisks inside a word; `[ ]` or a tag on a word that another copy or the Hittite has; a gap `[…]` where the source has none; `?`, `!` or quotation marks that the source does not support;
Akkadian verbs glossed from the wrong root; notes that make the king's motives explicit.
