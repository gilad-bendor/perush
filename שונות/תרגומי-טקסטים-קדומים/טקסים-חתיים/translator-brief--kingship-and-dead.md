# Translator brief: the rites of kingship and the dead (Round 11 run 4)

Written 2026-12-23 by the run's coordinator, before the first line. **Binding for every translator and reviewer** of the keys
RC, PB, D1, D8, D10, D12, BT, JS, DG, NG, OA, QV of `tools/hittite_tools.py`. It adds to `../translation-guidelines.md` (read it in
full: the ★ rules of §5.2 bind you) and `../חוקים-ובריתות/translator-brief--hittite.md` (read it in full: the grammar mapping, the
entry format, the tools). Then read `renderings--kingship-and-dead.md` (in full), `renderings.md` §R1–§R5 here, and
`../מיתוסים-חתיים-וחוריים/renderings.md` M1–M4.

## 1. The texts
| KEY | Text | Project | Entries | Base |
|---|---|---|---|---|
| RC | Four Old Hittite rituals for the royal couple (CTH 416) | `2-טקסי-המלוכה-הקדומים/` | 268 | HPM (Montuori, IT) |
| PB | The palace-building ritual (CTH 414.1) | same | 224 | HPM (Görke, DE) |
| D1, D8, D10, D12 | The royal funerary ritual *šalliš waštaiš*, days 1–2, 8–9, 10–11, 12–13 (CTH 450.1.1.1–4) | `3-טקסי-המתים-של-המלכים/` | 170, 139, 62, 271 | HPM (Kapełuś, EN) |
| BT | The bone-transfer rites (CTH 451) | same | 25 | HPM (Görke, DE) |
| JS | The Journey of the Soul (CTH 457.7.1–3, labels `1:`, `2:`, `3:`) | same | 132 | HPM (Fuscagni, DE) |
| DG | The ritual for the primeval gods (CTH 446) | `4-האלים-הקדמונים-ואלת-הלילה/` | 255 | our composite |
| NG | The new temple of the Deity of the Night (CTH 481) | same | 255 | our composite (KUB 29.4+) |
| OA | The oracle inquiry into the deity of Arušna (CTH 566) | `5-כעס-האל-ונדרי-המלכה/` | 486 | HPM (Christiansen, EN) |
| QV | Dreams and vows of the royal couple (CTH 584): A–F = six tablets | same | 402 | TLHdig |

In DG, NG, QV the unit is the **tablet line**, not the clause: a sentence runs over line ends. Keep each line's own words in its own
Hebrew line (guidelines §6.1); end it with a comma or nothing, not with a full stop. There is **no rank 3** for these three: say "our
reading" at a crux. The `note` column of the composites names every restoration. Sections left out as too damaged are listed in
`OMIT` (the tool) and in each `project.md`: do not translate them, and say in the intro that they are missing.

## 2. How to work
- Skeletons, with every label and heading, are in the folder named in your prompt (`<KEY>.md`). Append each finished section to
  `<project>/annotated-<KEY>.rtl.md`, **and save after every section** (a quota stop loses only what is not on disk). The file starts
  with `# <title> – תרגום מבואר` and one Hebrew paragraph; then the sections. Give each `## ` heading a short Hebrew title after the §.
- `python3 -I -B tools/hittite_tools.py data KEY FROM TO` before each section (one call for a whole section: words with glosses,
  manuscripts, the names / gates / formulas that apply, similar lines with their Hebrew). `lemma '<regex>'` before you fix a new word: how
  the other Hittite texts rendered it. These calls take several seconds: ask for ranges, and run independent ones in parallel.
- Write `` `@` `` for the base line and run `fill`. `verify KEY` after each section.
- **The entry**: `### label`, `` `@` ``, `> ` the Hebrew, then bullets **פירוק** (every content word: `` `form` – lemma "gloss", morphology
  ("Hebrew") ``) and, only where there is something to say, **נוסחים**, **תרגומים**, **הקבלה**, **הערות**. A line that repeats an earlier one
  gets the same Hebrew and `- **פירוק:** כמו <label>.` plus only its new words. Do not pad.
- ★ **Unvocalized, plene, from the first line**; vocalize a name at its first occurrence in the file, the ★ names and the traps always.
- ★ **Brackets** (renderings, after K1): a restored ending → none; a restored stem → the whole Hebrew word; never inside a Hebrew word.
  In these texts whole formulas are restored: bracket exactly the words whose stems are restored.
- ★ **Print each verse before quoting it** (`python3 -I tools/check_bible_quotes.py --show <book> "<ch> <v>"`), and quote as
  `` `…` (ספר פרק:פסוק) ``; the reference follows the quotation. Run `check_bible_quotes.py` on your files.
- ★ **Rank 3 only after drafting** (`tr KEY FROM TO`), quoted only from the tool's output, never from memory. Note a disagreement.
- **Tense:** a prescription (*-zi*, *-anzi*) → participle (`שוחטים`, `הוא שותה`); RC's "I" → `אני לוקח`; preterite → past; imperative →
  imperative or jussive. OA's protocol: question → future or plain question; report → past.
- **Notes say what the lines say.** No claim from the literature ("scapegoat", "sacred marriage", "séance", "shaman") without a line that
  carries it, or the scholar's name. A debated word is `?` or `*…*`.
- **Formulas**: fix the Hebrew of a repeated line at its first copy and copy it byte for byte (the funerary ritual's drinking rounds; the
  house's list of evils in DG; the offering lists of NG; OA's exta reports; QV's vow openings).

## 3. What to look for (never "translate as"; read the transliteration first)
- **RC:** an "I" (who?) who spits, waves an eagle and clay soldiers over the king and queen, takes away their pain, and buries the evil.
  The old particles *ta*, *šu*; OS spellings. ↔ ויקרא יד:ד–ז (the released bird); ויקרא טז:כב; זכריה ה:ה–יא.
- **PB:** the king, the Throne, the eagle, the Sun-god and the Storm-god speak; the netherworld goddesses spin the king's years; the king
  is remade of tin and iron; the hearth says "this is good for me". ↔ תהלים כא:ה, סא:ז, עב; שמות כא:ו no; משלי ט:א; דניאל ב:לב–לג (an image
  of metals); תהלים קכז:א.
- **D1–D12:** the king "becomes a god"; the ox killed at his head, "as you have become, let this one become"; the image on a chariot; the
  rounds of drinking the gods, the grandparents and "his soul"; the plough, the hoe and the spade broken and burned; the meadow given him, which none
  may contest; the vine cut; the birds. ↔ שמואל א לא:יב–יג; עמוס ו:ט–י; ירמיהו טז:ה–ז, ט:טז–יט; דברים כו:יד; ישעיהו יד:ט–יא; דברי הימים ב טז:יד.
- **BT, JS:** the bones brought from far away; "whose soul is great? The mortal's soul is great"; in the netherworld no one knows the other:
  they eat *šalwinu-*, they drink *mirmirru-* (clay? muddy water?: check). ↔ קהלת ט:ה–י; איוב י:כא–כב; תהלים פח:יא–יג.
- **DG:** a bloodstained house; the diviner digs, calls the gods below, offers birds, for no ox or sheep is laid out for them since the Storm-god drove them down;
  "as a reed is cut …", "as the wind drives chaff" (↔ תהלים א:ד), the ram and the ewe. ↔ שמואל א כח; ויקרא יד:לג–נג (a stricken house); בראשית ד:י.
- **NG:** a goddess is divided; she is "pulled" by roads of wool and oil from the city, the river, the sea; the blood at the end. ↔ שמואל ב ו;
  מלכים א ח; שמות כט:יב, לו–לז; יחזקאל מג:יח–כז.
- **OA:** a court asks why a god is angry; the queen, the slighted woman, the hidden jewels. ↔ שמואל א יד:לו–מב; שמואל ב כא:א; יחזקאל כא:כו.
- **QV:** the queen vows for her husband's life; dreams of horses, a dead father, storerooms. ↔ בראשית כח:כ–כב; שמואל א א:יא; במדבר ל; קהלת ה:ג–ד.
- **The ancient mind (הערות):** where the text opens it – the fear for the king's body, the dead who must be fed and must not be angry, a god
  one bargains with question by question.

## 4. Hand-off
In the project's `project.md`, under `## Proposals`, a section `### <your role>, <KEYS>`: the fixed strings, new renderings (word → Hebrew,
lines), pre-set rows you changed and why, gate or name bugs (escaped with `[היתר שער: …]` / `[היתר שם: …]`, never written around), cruxes. Also
write `<project>/translation--intro-<KEY>.rtl.md` for each key (a `# ` title, then a short Hebrew introduction: what the text is, its date and
tablets, the edition, what is missing, how to read the brackets; no paragraph opens with bold). Then report in a few lines. **Do not run git; do
not edit the renderings, the tool or another key's files.**
