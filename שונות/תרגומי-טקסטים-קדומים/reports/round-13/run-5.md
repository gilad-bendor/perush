# Round 13, run 5 – the Late Egyptian tales, Wenamun, Kadesh, the letter of Hori (report)

Session `Round13/Run5`, branch `translation-round-13-run-5`, 2026-12-23 21:08 to 2026-12-25 ≈ 10:45 UTC; one agent at a time.

## Done
Plan row EG6 (egypt-09, -10, -21, -15, -19): five projects in `חכמה-ובריאה-במצרים/`, twelve keys, **934 lines, ≈ 19,600 words**, a first draft, every line independently reviewed.

| Project | Key | Text | Lines | Changed by the blind reviewer | by the last reader |
|---|---|---|---|---|---|
| `28-מריבת-חורוס-וסת/` | HS1, HS2 | the Contendings of Horus and Seth, whole | 94, 105 | 32, 29 | 4, 12 |
| `29-סיפורי-הממלכה-החדשה/` | DP | the Doomed Prince | 72 | 7 | 6 |
| | TF | Truth and Falsehood | 71 | 13 | 2 |
| | JP | the Taking of Joppa | 41 | 3 | 1 |
| `30-מסע-ון-אמון/` | WN1, WN2 | the Report of Wenamun, all that is left | 60, 84 | 6, 13 | 3, 4 |
| `31-קרב-קדש/` | KD1, KD2 | the Poem of Kadesh (the papyrus; its lost opening from Luxor) | 73, 58 | 27, 19 | 5, 4 |
| | KB | the Bulletin (Abu Simbel) | 45 | 14 | 4 |
| `32-מכתבו-של-חורי/` | HO1, HO2 | the letter of Hori, pAnastasi I | 130, 101 | 46, 53 | 9, 4 |

- **Added to the plan row:** Truth and Falsehood, the Taking of Joppa (the row's "other Late Egyptian tales") and the Bulletin (short, whole, and the same day told again).
- **Left out:** the scraps of Truth and Falsehood (1,5–1,7, 11,5–11,6, four fragments: at most four readable words a line); pLansing, as the task said.
- **Loss, by script:** Horus and Seth 0.8 %, Wenamun 3.2, Doomed Prince 11.5, Joppa 9.9, Truth and Falsehood 14.8, the Poem's papyrus 2.8, Luxor 9.6, the Bulletin 1.7, Hori 5.5. The Kadesh figures are upper bounds: twelve of the base's gap marks turned out to be no gaps.
- **Shared files:** `renderings.md` §18, `corpus.md`, the parallels index (rebuilt: 3,048 rows, 196 from this run; new key findings), brief §16, `egypt_tools.py`; guidelines §5.2 (a block) and §6.7 (a line); sources `AED-TEI/` (eight folders), Burchardt 1909, Gardiner 1911; print stubs.
- **Older lines changed:** Sinuhe B29, Byblos `כֶּפֶּנִי` → `גְּבַל` (as in every other text).

## Verification
- `egypt_tools.py verify --strict` on the whole corpus: 0 problems; `selftest`: 112 lines, 0 failures; the dossier's verifier: 0; `check_bible_quotes.py` over the five projects, Sinuhe, the index, the renderings and the shared files: 0. The other corpora's verifiers were not run here.
- **Reviews.** Three translators; three fresh reviewers, each of whom wrote a reading of every line to disk from the Egyptian before opening our Hebrew or the German: the order was kept for all 934 lines (the source file does show the TLA's word glosses). **262 lines changed (28 %)**. Then a fourth agent read the clean Hebrew: **58 lines (6 %)**; it had read the translators' brief before the first text, and the renderings table before the second, so its ear was not wholly fresh.
- **What was thinner than asked, as the agents say:** the translator's own closing readings of Wenamun were light, and lines O8–R11 of the Poem were drafted after the German had been seen; both reviewers were told and read them blind. Pages 25–28 of Hori had one drafting pass; the reviewer began there.
- **Not checked:** the papyri against photographs; the HTML and PDF pages of the stubs; no layout modules were made. The standard editions and translations (Gardiner 1932, Lichtheim, Wente, Schipper, Fischer-Elfert, Kitchen, Hoch 1994) are in copyright or not on disk, and were not consulted.

## Key findings
With the verses: `חכמה-ובריאה-במצרים/parallels-index.md`, "Round 13 run 5".

**The ancient mind**
- **A court of gods that cannot judge.** Eighty years of letters, insults and contests; the sun god lies down on his back, offended. Isis wins by a word: "herd" and "office" sound alike, Seth condemns the thief of a herd, and when he retells it he says "cattle", so the word that caught him is gone from his report. At the end the loser is not punished: he becomes the thunder.
- **A lie is undone in its own words.** "Is there an ox as big as you said?" answers "is there a blade as big as you said?", and Falsehood swears the sentence that is carried out on him.
- **Fate is known, and life goes on under it.** The prince asks to live "after his heart" until the god does "what is in his heart".
- **Who owns the sea?** Wenamun has lost his silver and has no letter. The ruler of Byblos asks for payment and has the day-books of his fathers read out; Wenamun answers that silver was only a substitute, and that the god gives life and health. In the end it is goods that move the trees.
- **A king reminds his god of a contract.** Alone at Kadesh Ramesses lists what he has given and asks "is a father a stranger to his son?". The answer is "I am your father" and a hand; the last word of the gods is "our son". His two horses are the only ones who stood by him, and he feeds them himself.
- **Learning as a duel.** Hori takes a colleague apart with sums he cannot do and a Canaan he has not seen. Against seven scribes he is "alone, no other with me", the words of the king at Kadesh. The ramp, the obelisk and the sand cannot be worked out from the figures the papyrus gives.

**The Bible** (shared motifs, unless a word is marked)
- The judge who condemns himself: 2 Sam 12:5–7, 1 Kgs 20:40. A great cry (Isis's, in joy) beside Esau's bitter one: Gen 27:34 (corrected by batch E).
- Words with a dictionary's equation (Burchardt 1909): `חֶבֶר` of a partnership in ships (2 Chr 20:36), `עֲלִיָּה`, `הֲדֹם` (Ps 110:1), `שִׁרְיוֹן`, `מֶרְכָּבָה`, and some twenty in Hori. **Two famous ones are not in him** and are tagged [equivalent]: `סופר מָהִיר` (Ps 45:2, Ezra 7:6) and the `מוֹעֵד` of Byblos.
- The prayer at Kadesh beside Ps 22, 44, 50 and Isa 41:10; "to tell my name to the ends of the lands" beside Exod 9:16, where God says it to a pharaoh. No miracle of the water.
- Ṭebaḥ and Taḥash, two lands in Hori, are brothers in Gen 22:24; Sidon and Zarephath stand in one line and in one verse (1 Kgs 17:9). Jerusalem and Israel are absent.

## Decisions taken (minor; in `renderings.md` §18)
- The enemy at Kadesh and Joppa `הַצַּר`, never a king; foreign *wr* `מושל`. *ḫpš* of the striking arm `כתף`, since one line has it beside *ꜥ* `זרוע`. Astarte `עַשְׁתַּרְת`, not the biblical vowels. A town of Hori's tour gets its Hebrew form only when Burchardt has it.
- The seized youth of Wenamun 1,38 is `עלם גדול`, by the letters; a footnote gives the TLA's reading (one word, a seer).
- Erotic and violent lines of Horus and Seth stand as they are, with one plain sentence in the note.

## Questions for the user
None.

## Problems and skipped items
- **Stops:** the weekly limit at ≈ 21:28 UTC on 23 December (nothing had been written yet), until the user's reset of 24 December, 06:59; the user's pause 24 December 07:20 – 25 December 07:18. No paid overage.
- **A wrong credit, corrected:** I had given a comparison in Wenamun 1,38 to Noegel 2006 from a search result; his article does not have it. It is Nissinen 2003, p. 8, seen in the publisher's online preview.
- **The index had lost verses:** 85 rows, most of them from earlier rounds, stood under "no verse" because the builder knew one spelling of Psalms and Joshua and not the loanword tag. Fixed; **other corpora's builders may have the same fault** (the Inana corpus's had it in Round 11).
- `sources_sync.py fetch` was cut off by a restart; nothing it lacked was needed here.
- **Hard or not understood**, marked in the lines: Horus and Seth 7,3, 8,12, 10,2, 10,4; Joppa 1,1–2,3; Wenamun 1,23–1,35, 2,83; Kadesh S2,5, S9,10; Hori 5.1–5.3, 7.2–7.3, 15.3–15.5, 23.3–23.5, 26.6–26.8, 28.8.

## Lines nobody read after the reviews
Every `>` line changed after its last independent reading:
- **The last reader's 58 lines.** I read each of them once in its new form, and 22 of them against the Egyptian; no independent reader has seen them.
  HS1 1,11, 6,4, 6,11, 6,14; HS2 9,6, 10,3, 10,10, 11,3, 11,8, 13,3, 13,5, 13,8, 14,7, 14,12, 15,4, 15,12; DP 4,12, 4,13, 5,6, 5,9, 6,1, 7,15; TF 6,1, 6,2; JP 1,5; WN1 1,48, 1,57, 1,58; WN2 2,18, 2,28, 2,52, 2,83; KD1 O3, O5, R7, S4,7, S4,8; KD2 S7,9, S9,3, S10,1, S11,1; KB 12, 19, 24, 31; HO1 1.2, 2.8, 5.8, 6.6, 8.4, 12.2, 13.2, 15.7, 16.1; HO2 20.1, 25.9, 26.5, 28.3.
- **Sinuhe B29** (the name of Byblos), changed by me.
- Lines I changed between a review and the last reading (KD1 O6, O8, KD2 S8,8, HO1 6.3, 10.2) were read by the last reader.

## Cross-corpus splits left for the lead
- *ꜥq,w* `פת` (bread given to eat, in a story) / `לחם` (provisions in a list): the older Egyptian texts have both too. Suggested: keep.
- *wꜥwꜥ* `קטל ב־` at Kadesh shares its Hebrew with Merikare's *sqr*.
- Chariot words: `חיל־הרכב`, `לוחם־רכב` here; `אנשי־הצמדים` in the Two Brothers, Piye and the letters to the dead (not in the Late Ramesside Letters: batch E), `קציני־מרכבה` in the letters to the dead.
- *jmw* `ספינה` (Horus and Seth) / `כלי־שיט` (Wenamun, where *br* is `ספינה`).
- *mhw,t* and the rest of the splits by sense: `renderings.md` §18.5.
