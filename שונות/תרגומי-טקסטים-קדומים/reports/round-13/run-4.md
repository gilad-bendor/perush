# Round 13, run 4 – the royal inscriptions of the kings of Akkade (report)

Session `Round13/Run4`, branch `translation-round-13-run-4`, 2026-12-25.

## Done
| Project | Texts | Entries / case lines | Changed by the blind reviewer | by the last reader |
|---|---|---|---|---|
| `אגדות-מלכים/15-כתובות-סרגון-ובניו/` | Sargon S2 S3 S6 S8 S9 S11 S16 (Enḫeduana's disc); Rimuš R2 R4 R5 R6 R8 R9 R18; Maništušu M1 M6 | 247 entries | 19 | 51 |
| `אגדות-מלכים/16-כתובות-נרם-סין-ובנו/` | Narām-Sîn N6 N2 N3 N5 (the Great Revolt) | 159 | 34 | 17 |
| | N9 N10 N13 N23 N25 N26; Šar-kali-šarrī K2 K4 K5 K6 | 119 | 33 | 18 |

30 inscriptions, 525 entries, 2,327 case lines. Labels are RIME's numbers (N10 = RIME 2.1.4.10, the Bassetki statue). Clean translations, introductions, print stubs, 81 new rows in the parallels index.
- **The rule (by script, `akkade_tools.py damage`):** a king's own inscription (RIME numbers below 1000) of 12 case lines or more; at least 5/6 of its words on the monument or a copy, or, when it is broken inside, 9/10 and one piece of 20 case lines; less than two thirds identical to a longer text already taken. Of 58 such inscriptions 30 were taken, 17 are too damaged, 10 are near-copies (what differs is in the notes), and Narām-Sîn 30 is a list of towns.
- **Near misses:** N1 (86 % of the words, four breaks, longest piece 15), N29 (92.5 %, one break), S1 and S7 (80 % and 78 %, and mostly in S2), S15 (85 %, one break), S12 (80 %).
- **The size:** the plan's 4,546 lines counted every copy and every text of the five kings' time.

## Verification
- `akkade_tools.py verify all --strict` and `selftest`: 0 problems; `count`: no deviant copy of the 21 fixed strings; `check_bible_quotes.py` over the corpus, the guidelines and these reports: 0.
- `tools/verify_all.sh` after merging the round's branch: every check of this corpus passes but `kings-ET*` (eBL's changed edition, known). Eight others failed on this machine: `egypt`, `hymn`, `incant`, `kol`, `vedic`, `wisdom`, `maqlu*`, `neth-ER*`. Three stopped on a missing generated table or left it unread (`incant`, `vedic`, `kol`); I did not look for the cause of the others. This run changed no file of theirs. The parent runs them on its own machine.
- **Reviews.** One translator in three parts, who had the English in separate files and opened it after the Hebrew of each text (part 3: of all its texts) was on disk. Three fresh reviewers, each with a written reading of **every** entry before opening our Hebrew. A last reader who began with the clean Hebrew alone.
- **What was not as asked:** two reviewers (N1, N2K) saw the coordinator's guesses about some lines (§5 of the translator's brief) before their blind reading, through a failed filter; their readings were blind to our Hebrew and to the English, not to those guesses. The N2K reviewer saved the ten readings at once, not text by text. The SR and N2K reviewers only searched guidelines §5.2 instead of reading it.

## Key findings
**The ancient mind**
- **War is a verdict.** "When Enlil judged his case … he slew Uruk"; Narām-Sîn wins "by the judgement of Ištar-Annunītum". In the battle the verbs are dual: both sides "set" the fight and "seize each other", and only the last verb is one man's.
- **A city is slain** with the verb used of a man; only its wall is "destroyed". The captive king is led in a neck-stock not to Akkade but to Enlil's gate.
- **Victory is a count, sworn to:** "by Šamaš and Ilaba I swear: they are no lies". The sums we can read do not add up, and one is smaller than the fallen alone.
- **The crime is an exchange of names.** The image says "I" for whoever is written on it: the offender is the man who says "my image", or tells another "wipe out his name and set mine". The curse answers in its own verb: who *delays* the image, his name will be *delayed*. Each god withholds what is his: sceptre, kingship, son, field, river, understanding.
- **A king becomes a god by request:** the people of Akkade ask eight gods, each in his own city, that he be "the god of their city", and build his house. He does not proclaim it, and what the gods answered is not said.
- **The legend read the inscriptions** (project 9, RA and RB): it keeps the titles, the lists of cities in their order and the raising of Ipḫur-Kiš; it exchanges the offices of Enlil and Ilaba, splits one goddess into two, and makes the king say "I".
- **Not evidence:** "my father" (Sargon), "their despoiler", "their freedom" in N3, the "authority of Enlil" beside K5, and "god" in N13 are restorations; the first draft had built on all of them. The Euphrates is "filled with them": no line says "the dead".

**The Bible** (shared motifs and cognate words, not sources)
- The captive king in a neck-stock, *in šigārim* ↔ `בַסּוּגַר` (Ezek 19:9) [cognate]. The foundation torn out, *lissuḫā* ↔ the verb `נסח` (Deut 28:63) [cognate].
- An image that a man makes of himself, *ṣalamšu ibnī* ↔ `צֶלֶם` (Gen 1:27) [cognate]; "my image", a name and a son ↔ Absalom's monument (2 Sam 18:18).
- Eating bread daily before the king ↔ 2 Kgs 25:29. An event without its like "since the people were set" ↔ Deut 4:32. A cult object whose name is a sentence ↔ Exod 17:15.
- Parallels that fell in review: Gen 2:8, 2 Kgs 7:4, and Deut 17:15 at K6 (each stood on our own wording or on restored words).

## Decisions taken
1. The last curse's DU is read GUB, `אַל יעמוד` ("may he not stand before his god"). 2. *uḫḫurum* `יְאַחֵר`, for the crime and its punishment, with a footnote (MAD 3 "changes?"). 3. ŠU-DU₈-A of the king's own city is `*החזיק*`, of enemies `אסר`. 4. N2.73 "a second time" against CDLI's "engaged and engaged". 5. N2.178 Kingia, a man's name, not "a messenger". 6. *ana karāšim* `לכיליון`; "to a camp" in a footnote. 7. Numbers follow CDLI, with its doubts. 8. *perʾum* `חוטר` (N3) and *šerʾum* `תלם` (N5) stand as two readings one sign apart. 9. The trap words of the last reader are checked by script (`MISHEARD`).

## Questions for the user
None that block. One to weigh when reading: `המשׂוחח עם אִשְׁתַּר` (*mutāwi*, "he who speaks with Ištar", a title) sounds like a chat to a modern ear; it follows the legend's line (RB.4).

## Problems and skipped items
- **One stop:** the 5-hour limit at about 10:51 UTC, in the second review; resumed at 12:12 after the reset. No paid overage. The time ranges of §5.1 were waived, as the brief said.
- **A base fault of mine:** the witness readings of S3 were matched against other inscriptions on the same collective tablet and gave four false variants in the notes. The first reviewer found them; `akkade_base.py` now matches only where the text stands. No other base table changed.
- **Not understood, and marked so:** N6.45′–62′, N2.8–34, N3.163–164, N26.110–118, S2.106–108, S9.38–49, R4.71–72, K5.35–40 (following CDLI), K6.26′–27′.
- **Open:** whether Sargon or Narām-Sîn crosses to Magan (N3.73–86); which god opens the path (N26.11–20); a river let "into" or "out of" Kiš (N6.181′); the heights in N26 (384 against 404).
- K4: CDLI links no copy, so its brackets could not be checked. No photographs were consulted.
- **Left out:** the servants' dedications to these kings; the Maništušu Obelisk (CDLI P213188 has no transliteration).
- RIME 2 and FAOS 7 are not open; the base is CDLI's text. The pages have no layout module; that is a layout session's work.

## Lines nobody read after the reviews
Changed by the last reader; I read them in the Hebrew only, not against the Akkadian. No independent reader has read them.
- **Words, order or punctuation (17):** S3 15–20; S8 74; S9 45–47; S11 17–23, x40–42; S16 12–13; R2 51–52, 56–57, 61–62; R4 24–29; R6 43–47; R8 1–3, 19–21, 42; N6 54′–55′; N3 71–72; K5 29–34.
- **Vowel signs only (69):** S2 31–34, 112–119, 120–123; S3 49–54; S6 47–54, 55–58; S8 11–19, 49–51; S9 12–19; S11 11–16; R2 9–11, 39–46, 48–50; R4 12–13, 30–37, 49–52, 90–97, 105–120; R5 7–10, 24–31; R6 19–21, 55–60, 96–103, 111–126, 132–136; R8 22–24, 34–36; R9 24–31; R18 4–8, 22–28; M1 37–41, 56–63; M6 11–18; N6 1–5, 31′–35′, 52′–53′, 81′–86′, 184′–188′; N2 48–52, 111–123; N3 20–23, 55–60, 65–70, 170–173; N5 9–15, 24–26; N9 19–23, 31–38; N10 20–23, 49–56, 67–74; N13 43′–50′; N23 24–31; N25 17–21, 54–62; N26 11–16, 30–33, 106–109, 160–162; K2 16–23; K5 61–70; K6 1–5.
- Also unread: 35 headings and 20 footnotes the last reader wrote, and one sentence of mine in each introduction (the figures of the rule).
- Worth a reader first: R6 43–47 and R8 19–21 (`גַּל (עפר)`), N6 54′–55′ (the closed quotation), N3 71–72.

## Cross-corpus splits left for the lead
| Akkadian | Here | Elsewhere | Proposal |
|---|---|---|---|
| *rābiṣum* as an office (MAŠKIM) | `נציב` | RB.7 `רובץ בורות אירנינה` | `נציב` in the legend: it is the same title |
| *šakkanakkum* (ŠAGINA) | `מצביא` | RB.5 `שַׂר` | `מצביא`, with Lagaš |
| *dunnum* | `חוזק` (N3.28) | hymns, Ludlul `עוצמה`; Gilgameš, Zimrī-Lîm `עוז` | `עוצמה` |
| *qiāšum* | `נתן במתנה`, beside *šarākum* `העניק` in one text (N26) | `העניק` for both (2026-10-23) | keep here |
| *šulputum* | `החריב` | LH `הרס`; Zimrī-Lîm `מחוללים` | by sense |
| *nagbum* of a river | `מקור` | LH, Ludlul, Theodicy `מעמקים` | keep, by sense |
| *rabiānum* | `נכבד` | LH `ראש העיר` | keep, by sense |
| *Rīš-Adad* (RB.31) / *Rīd-Adad* (N26) | as written | MAD 3 corrects N26 to *Rīš* | keep both, noted |
