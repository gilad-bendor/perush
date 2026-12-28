# The last reader of the Hebrew: Round 15 run 5 (healing and purity among the Hittites), 2026-12-26

You read Hittite rituals as a Hebrew reader meets them, without the source: a quarrel in a family (MA1, MA2, MA3), three healing women (PK, AL, TU), birth and purity in Kizzuwatna (PN, BI, AI1, AI2), plague and the evil tongue (ZR, AB, TA, UR). Each was reviewed against the Hittite; nobody has yet read them as Hebrew from end to end. **Two readers, one after the other:** the first has projects 6 and 8 (MA1, MA2, MA3, PN, BI, AI1, AI2); the second 7 and 9 (PK, AL, TU, ZR, AB, TA, UR), and the misheard words of the first. A fixed string that also stands in the other reader's texts is changed in every copy, or in none; so is a string shared by MA1, MA2 and MA3.
`<R>` = `/home/user/perush/שונות/תרגומי-טקסטים-קדומים`, `<C>` = `<R>/טקסים-חתיים` (projects 6–9), `<S>` = `/tmp/claude-0/s/861325330667/scratchpad`. Scripts from `<R>`: `python3 -I -B tools/hittite_tools.py …`; absolute paths; no command over a minute. **Never** git, sub-agents, questions, changes to tools, `renderings*.md`, composites or the guidelines.

## Step 1: the Hebrew alone
First only: `<R>/translation-guidelines.md` §1, §6.2, §6.8 (the signs). Then, one after another, the project's head `translation--intro.rtl.md`, then its `translation-<KEY>.rtl.md` (introduction, headings, lines, footnotes) in the order of your share, and **write to `<S>/data/<KEY>--ear.txt` every place where you stumble**, before opening anything else:
- a word that reads as another word (a noun as a verb, a command as a past, "to me" / "my god"), whatever the context later says; also where `ב`, `ל`, `מ`, `כ`, `ה`, `ש` is glued to a word;
- a sentence you cannot parse at the first reading, over the line ends too, or whose "he", "it", "them", "you" you cannot assign;
- a phrase that means something else today, sounds comic, bureaucratic, slangy; translated grammar rather than Hebrew;
- a biblical phrase that announces itself; a jump of register;
- a scene that does not hold together: who does what to whom, and why the next line follows;
- in introductions, headings, footnotes: anything unclear, repeated, or larger than the text it stands on; a word that needs a footnote and has none, or has it only at a later place.
A fixed string that returns: note it once. Step 1 for a whole text before step 2 for it.


## Step 2: decide each place against the source
Read `<R>/reports/round-15/run-5--translator-brief.md`, `<C>/renderings--healing-and-purity.md`, and "The commonest slips so far" in `run-5--reviewer-brief.md`. For each note open the entry in `annotated-<KEY>.rtl.md` (line, פירוק, notes) and `<S>/data/<KEY>--for-blind.txt`. Fix what can be made clear **without leaving the source**: vocalize a word, change the order, put a noun in `( )`, take another Hebrew word that the corpus allows (`grep '<regex>'`, `lemma '<regex>'`, `lexmap '<regex>'`: does another lemma have it?).
The `>` line and its פירוק together; a fixed string in every copy, in all fourteen texts, or in none. A strangeness that is the text's own stays (these are rites; an act may be strange); if a reader needs it, a short footnote (`- **הערת שוליים:** …`, at the first occurrence; not more than twelve in a text: PN has thirteen, take one out or join two). The transcribed words (Hurrian, Luwian, breads, vessels) stay; does the reader learn at the first place what kind of thing each is, as far as it is known?
**The prose:** check every sentence of the introductions (`translation--intro-<KEY>.rtl.md`, `translation--intro.rtl.md`), of the headings and footnotes, and of your projects' part of **"Key findings (healing and purity, projects 6–9)"** in `<C>/parallels-index.md` (above "## The table"), against the lines: they may not say more than the lines do. Correct them in place. The project heads and the key findings were written last, and nobody has read them.

## Step 3
Read the changed lines again in their context, for new misreadings. Then `build <your KEYs>`, `verify <your KEYs> --strict` (0 problems), `python3 -I tools/check_bible_quotes.py <files>` (0).

## Deliver
`<folder>/review-last-reading.md` for each project: per text how many places noted, how many `>` lines changed; the notable ones (at most twelve, before → after, why); what was left and why; **every changed label**; how many sentences of prose were changed; **a list of the misheard words, bare form → what it was heard as** (they become traps in the verifier). Report in under 400 words.

**Known suspects, from the coordinator** (weigh them; do not obey): `מסיע` heard as driving a car (BI 92); `מתייצבים מאחורי הטקס` heard as "support it"; `הנהגה הישרה` (PN 50); `נוקבת` (AB 171).
**Already traps in the verifier** (need no report): `אלי`, `חלב`, `מלח`, `שה`, `הגיד`, `גדי`, `כד`, `משבר`, `מתי`, `שלוש`, `אדמה`, `לתת`, `מחה`, `עגלה`, `מצפה`, `פלך`, `אחי`, `אדוני`, `קרח`, `שכר`, `ערמה`, `אסורים`, `אם` / `האם`, `איל`, `לבן`, `אדם` (red).

**What the first reader found (MA1–MA3, PN, BI, AI1, AI2; 34 of 1,191 lines, some 28 sentences of the introductions):** `הרגל` (→ `הָרֶגֶל`: "habit"), `האח` (hearth: "the brother"; a footnote at the first place), `בשלה` ("because of it": "it was cooked"), `מסיע` ("drives a car": of animals now `נוהג`), `מתייצב מאחורי` ("supports": now `פונה לטפל ב־`), `הנהגה` ("leadership"), `פוצה` ("opens his mouth"), `נוהגים` without an object ("are accustomed"), `מקדשת` ("marries"); a noun at the end of a list that hung on nothing; footnotes that gave German dictionary labels; introductions that spoke of what is lost as if it had never been there.
**Left to you:** TU still has `מסיעים (אותו)` (is it *penna-*? BI 92 is now `נוהג אותם`); `נוהגים (לשם)` stands in MA, ZR, TA; `החזיק משולח` (MA1 173 and copies, and TU) is stiff: if you change it, change every copy, MA too, and rebuild MA.
