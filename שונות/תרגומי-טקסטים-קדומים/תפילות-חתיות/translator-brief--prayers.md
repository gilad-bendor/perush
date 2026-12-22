# Translator brief: the Hittite prayers (Round 10 run 4)

Written 2026-12-21 by the run's coordinator, before the first line. **Binding for every translator and reviewer of this
corpus** (keys ST, SH, KZ, KP, AA, AR, TL, PP, MP, GA, MW, MK, HP, PD, UT of `tools/hittite_tools.py`). It adds to – never
replaces – `../translation-guidelines.md` (read it in full: the ★ rules of §5.2 bind you),
`../חוקים-ובריתות/translator-brief--hittite.md` (read it in full: the grammar mapping, the entry format, the tools) and
`../מיתוסים-חתיים-וחוריים/translator-brief--myths.md` (§1 on broken lines and fragments, §2 the formulas). Read this
corpus's `renderings.md` **in full** (P0–P2, H2–H9) and the Hittite H-tables of the law, ritual and myth renderings (the
tool applies all four files to your lines).

## 1. The texts and keys (base: the HPM "Hymnen und Gebete" editions, Rieken et al., CC BY-SA 4.0)
| KEY | Text | Project folder | Entries |
|---|---|---|---|
| ST | Prayer to the Sun-goddess of the Earth (CTH 371.1, + 371.2 as `2:`) | `1-התפילות-לאלי-השמש/` | 101 |
| SH | Hymn and prayer to the Sun-god (CTH 372; a Hittite reworking of a Babylonian Šamaš hymn) | same | 211 |
| KZ | Kantuzili's prayer (CTH 373) | same | 103 |
| KP | A king's prayer to the Sun-god (CTH 374; reuses SH) | same | 113 |
| AA | Arnuwanda I and Ašmunikal on the Kaška (CTH 375.1–17: 375.1 and its sixteen parallel editions as `<n>:`) | same | 256 |
| AR | Muršili II to the Sun-goddess of Arinna (CTH 376.1–4; 376.1 reuses SH) | `2-תפילות-מורשילי-השני/` | 258 |
| TL | Muršili II to Telipinu (CTH 377) | same | 63 |
| PP | The Plague Prayers (CTH 378.1–8) | same | 533 |
| MP | A prayer of Muršili II (CTH 379) | same | 57 |
| GA | The prayers for Gaššuliyawiya (CTH 380.1–3) | same | 65 |
| MW | Muwatalli II to the assembly of the gods (CTH 381) | `3-תפילות-המלוכה-המאוחרות/` | 293 |
| MK | Muwatalli II to the Storm-god of Kummanni (CTH 382) | same | 153 |
| HP | Ḫattušili III and Puduḫepa (CTH 383.1–2) | same | 200 |
| PD | Puduḫepa (CTH 384.1–3) | same | 190 |
| UT | Muršili III / Urḫi-Teššub (CTH 387.1) | same | 112 |

Labels: an edition alone = HPM's clause number (`SH 17`); several editions = `<part>:<clause>` (`PP 2:43`, `AA 12:3`).
Every edition (part) gets its own `## ` heading with its CTH number, every HPM § too (`## CTH 378.2, § 4 – <short Hebrew
title>`). **The rank 3** is HPM's German: `python3 -I -B tools/hittite_tools.py tr KEY FROM TO`, **only after** drafting a
section; record every disagreement in **תרגומים**. A digit glued to a word in the composite (`iyazi1`, `]10`) is HPM's
footnote number, not text.

## 2. How to work
- **Skeletons** with every label and the composite filled are in the coordinator's scratchpad (`skel-<KEY>.md`, path in
  your prompt). Copy each section into `<project>/annotated-<KEY>.rtl.md` as you draft it, and **save after every
  section** (a quota stop loses only what is not on disk). The file starts with `# <title> – תרגום מבואר`, then a Hebrew
  intro paragraph, then the sections. Also write `<project>/translation--intro-<KEY>.rtl.md` (as
  `../מיתוסים-חתיים-וחוריים/5-טליפינו-והאלים-הנעלמים/translation--intro-SG.rtl.md`: a `# ` title line, then a short Hebrew
  introduction – what the text is, its date and tablets, the edition, how to read the brackets; never open a paragraph
  with bold text).
- `python3 -I -B tools/hittite_tools.py data KEY FROM TO` before each section: the words with TLHdig's glosses, every
  manuscript, the names / gates / formulas that apply, and **the "identical" / "similar" lines of every other key with
  their Hebrew** – the prayers reuse each other (SH's hymn in KP and AR; the Plague Prayers' arguments in each other; AA's
  versions): **copy the earlier Hebrew byte for byte where the Hittite is the same**, and say in the note what differs.
- `verify KEY` after each section; `verify KEY --strict` and `python3 -I tools/check_bible_quotes.py <your files>` before
  the hand-off. `build KEY` is the coordinator's.
- ★ Unvocalized, plene, from the first line; vocalize names at their first occurrence in each file (★ names always) and
  the traps (`אֵל`, `אֵלִים`, `אֵלִי` "my god", `אֲמָתְךָ`, `אָנָּא` …).
- ★ Print every Bible verse before quoting it (`python3 -I tools/check_bible_quotes.py --show <book> "<ch> <v>"`); quote as
  `` `…` (ספר פרק:פסוק) `` with the book named.
- ★ The partial-restoration rule (renderings, after P2): a restored sign or ending → **no** bracket (`wa[š]dul=me[t]` =
  `חטאי`); a restored stem → the whole Hebrew word bracketed (`[mekki ḫand]āet` = `[הרבה ערך]`); never a bracket inside
  a Hebrew word (`חט[אי]` is wrong: either `חטאי` or `[חטאי]`); an empty lacuna `[…]`. **Look at your first saved
  section for exactly this** – the reviewers of four Hittite and Aramaic runs spent most of their fixes on it.
- Broken lines: translate what is there; an entry whose composite is only `[ ... ]` gets `> […]` and no apparatus.

## 3. The prayer's grammar (in addition to the Hittite brief §2)
- **Address.** The vocative opens many clauses (`{d}UTU-e`, `DINGIR{MEŠ} EN{MEŠ}-YA`): `אֵל הַשֶּׁמֶשׁ,` / `אֵלִים,
  אֲדוֹנַי,`. The emphatic *zik* / *zik=pat* "you (yourself)" = `אַתָּה` / `אַתָּה עַצְמְךָ` (-*pat*, the Hittite brief).
- **Tenses.** The hymn's present (*-zi*, *-ši*) of what the god always does → Hebrew present (participle or nominal:
  `אַתָּה מְקַיֵּם`); the plea's preterites → past; a promise or vow → future; imperatives and 3rd-person imperatives as
  wishes (`יִשְׁמְעוּ`, `תֵּרָגַע נַפְשׁוֹ`). Rhetorical questions stay questions.
- **The king's voice.** *ammuk* "I (myself)" = `אֲנִי`; the king names himself with his titles ({LÚ}SANGA `כֹּהֵן`, ARAD-
  `עֶבֶד`): keep them where they stand.
- **The plea as a lawsuit.** *arkuwar* / *arkuwai-* = `טַעֲנָה` / `טָעַן` (F40), *ḫanna-* `דָּן`, DI `דִּין`: the Hittite
  king argues his case; never `תְּפִלָּה`, `הִתְפַּלֵּל`, the root שפט (reserved).

## 4. What to look for (never "translate as"; read the transliteration first)
- **SH, KP, AR 1 (the Sun hymn):** the sun who rises from the sea, sees every land, judges man and animal, is father and
  mother of the oppressed, shepherd of all (`רוֹעֶה`, gated to SIPA); his court (Bunene, Mišaru); the Babylonian model
  (the Šamaš hymn) – ↔ Ps 19:5–7, 104:19–23, 33:13–15, 68:6, 82; Mal 3:20 (in the apparatus).
- **KZ (Kantuzili):** the sick man's god "since my mother bore me", the oath of innocence (what he has not done), "life
  is bound up with death" – ↔ Ps 22:10–11, 71:6; Job 10:8–12, 31; Ps 39:5–6, 90:10; Job 14:5.
- **AA (Arnuwanda and Ašmunikal):** the temples of the north burned by the Kaška, the gods' bread and libations cut off;
  the king argues that only Ḫatti feeds the gods well – ↔ Ps 74:3–8, 79:1–4; Lam 1:10.
- **AR, TL (Muršili's hymn-prayers):** the god's portion and the plea against the enemies; the enemy lands that rob the
  gods.
- **PP (the Plague Prayers):** twenty years of plague; the oracles find two causes – the broken oath with Egypt
  (Kuruštamma) and the neglected offerings to the Euphrates; "the father's sin comes upon the son"; restitution; the
  bargain ("if you kill us, who will give you bread and libations?"); "the bird takes refuge in its nest" – ↔ 2 Sam
  21:1–14 (the famine for Saul's broken oath; the oracle; restitution), 2 Sam 24 (the plague), Exod 20:5, Jer 31:29,
  Ezek 18:2, Lam 5:7, Ps 30:10, 88:11–13, Isa 38:18, Num 14:13–16, Ps 84:4 (in the apparatus).
- **MP:** a long invocation of the gods of Ḫatti (379 §1), then broken. **GA:** the "Great Daughter" (Gaššuliyawiya)
  offers a fat cow and a ewe – "eat the fat, drink the blood" – and asks the goddess not to seek evil against her; ↔ 2 Sam
  12:16–23, 2 Kgs 20:1–6 in words only; the blood drunk by the goddess against Lev 17:10–14 [divergence].
- **MW, MK (Muwatalli):** the litany of the gods of every town, the ritual frame (the king's purity, the offerings), the
  case laid before the gods – ↔ 1 Kgs 8:22–53 (a king's prayer at the sanctuary) in words only.
- **HP, PD (Ḫattušili and Puduḫepa):** the king's illness, the queen's plea and her promises to the goddesses (Lelwani,
  Zintuḫi, Mezzulla) – ↔ 1 Sam 1:11, Gen 28:20–22, 2 Kgs 20:6, Ps 21:5. **A vow:** `נֶדֶר` is reserved in every Hittite
  line (law §H3): if the Hittite has the vow word (*malt-*), propose a licence in Proposals and use a plain word meanwhile
  (`הַבְטָחָה`).
- **UT:** Muršili III (Urḫi-Teššub): oracle inquiries reported in the plea (the answer "unfavourable"); a person
  (Šapili) to be taken – the king's case built from oracles (↔ 1 Sam 14:36–42, 28:6 in words only).
- **MK:** the gods invoked one by one, and before each "we let go the offence and the sin" (*peran tarna-*, the Hittite
  confession: renderings P2) and "loosen the anger" of the Storm-god.
- **The ancient mind (הערות):** the gods as masters fed by their land, and the king's leverage; guilt inherited and
  searched out by oracle; the court as the model of prayer; the personal god; the queen's piety and bargaining.

## 5. Hand-off
In the project's `project.md`, under `## Proposals`, a section `### Round 10 run 4, <your role>, <KEYS>`: the fixed
strings (copy byte for byte: the refrains, the opening address, the bargain), every new rendering (lemma → Hebrew, lines),
every pre-set row you changed (with the reason), gate or name bugs (escaped with `[היתר שער: …]` / `[היתר שם: …]` and
reported, never written around), cruxes, and the parallels for the index. Then report to the coordinator in a few lines
(lines drafted, verify result, the main proposals). **Do not run git; do not edit `renderings.md`, the tool, or another
key's files.**
