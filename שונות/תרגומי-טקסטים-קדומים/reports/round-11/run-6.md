# Round 11, run 6 – the Zhouyi and the Western Zhou bronzes (report)

Session `Round11/Run6: the Zhouyi and the Western Zhou bronzes`, branch `translation-round-11-run-6`; 2026-12-23, 06:31 – ≈ 09:00 UTC, outside the time ranges by the user's waiver
(their words of 2026-12-22, read again in the Round 10 session's transcript), one sub-agent at a time.

## Done
The new corpus **`סין-של-תקופת-הברונזה/`** (plan row ZH4; candidates east-asia-05, east-asia-14), the folder's first Classical Chinese. A first draft.

| Project | Text | Entries |
|---|---|---|
| `1-ספר-התמורות/` | The Zhouyi, the core of the Yijing: 64 hexagram + 386 line statements = 450, counted by script; the Ten Wings set apart (keys Z1–Z8) | 1,340 clauses, 4,167 graphs |
| `2-כתובות-הברונזה/` | Twelve inscriptions, each whole: He zun, Da Yu ding, Ban gui, Shi Qiang pan, the fifth-year ding of Qiu Wei, Da Ke ding, San shi pan, Hu gui, the Bell of Zhou, Mao Gong ding, Xi Jia pan, Guo Ji Zi Bai pan | 468 clauses, 2,731 graphs |

**The plan's size corrected:** its ≈ 1,780 clause-lines and 5,300 characters for the Zhouyi still held parts of the Wings.
**The bronzes were readable with control**, by a rule: at least 100 graphs, two independent open transcriptions, at most 2% of the graphs missing from either. The second transcription is BIRD (EMNLP 2025, open licence), found in this run.
**Left out:** the ninth-year ding of Qiu Wei (4.6% missing in one witness), Hu ding and Duo You ding (one open transcription each), the bells of Su of Jin (one, rated 25%), three texts under 100 graphs, and **Zhen yi, which the plan names: no open transcription was found**.

Files: per key `annotated-<KEY>.rtl.md`; per project `translation.rtl.md` (generated), its intro(s), `project.md`; `2-…/consensus.txt` (our transcription) and `bronzes-base.tsv` (its apparatus, by script);
corpus `corpus.md`, `renderings.md`, `exceptions.tsv`, two briefs, `zhou_tools.py`, `build_parallels_index.py`, `parallels-index.md` (11 rows). Sources, all committed: `Kanripo/`, `BIRD/`, `Wikisource-zh--Western-Zhou-bronzes/`, `Legge-1882--Yi-King/`, `Unihan/`.
Two print stubs. Shared files once: STATUS, the plan row, guidelines §5.2 and §6.7, history, tools.md, sources-registry §4.4af, domains.txt.

**For the later Chinese runs** `renderings.md` holds the grammar mapping (§1), the general terms (§5), the transcription table and the sixty-day cycle (§6), and the reserved words (§7).

Process: one translator for the Zhouyi (three parts), another for the bronzes (two parts); then readers who had drafted nothing:

| Review | Texts | `>` lines changed |
|---|---|---|
| R1 | hexagrams 1–32 | 25 of 638 |
| R2 | hexagrams 33–64 | 34 of 702 |
| R3 | the twelve bronzes | 13 of 468 |
| R4, blind | the twelve bronzes again | 22 of 468 |
| R5, consistency | the whole Zhouyi | 12 of 1,340 |

R4 was added because R3 reported that it had read the Chinese and the Hebrew side by side in eleven of the twelve texts, not in separate passes. R4 wrote its own reading of every clause to disk before it opened the Hebrew.

## Verification
- `zhou_tools.py verify all --strict` (20 keys): 0 problems. One note, justified: the "sons and grandsons" formula has feminine suffixes in the Mao Gong ding, whose vessel is a `קדרה`. `selftest`: OK.
- `tools/check_bible_quotes.py` on every `.md` of the corpus, the stubs, this report and the shared files: 0 problems.
- The count 64 + 386 is asserted in `convert`. The graphs of our transcription equal the number that the Wikisource / Wikipedia page gives in nine texts of eleven that state one (the Mao Gong ding 499 against 497–500, the Bell 122 against 123).
- **Not checked:** the HTML / PDF pages of the stubs; no layout module (they print by the default rule). No other corpus's verifier was run: this run changed nothing in another corpus.

## Key findings
**The ancient mind**
- *The Zhouyi asks what will happen, not what is right.* By its own usage its fixed words are an offering (亨), a question to the oracle (貞), luck and harm (吉, 凶, 咎). Guilt, virtue as a doctrine and the cosmos come with the Wings.
- *One sign, two verdicts*, by rank or sex: lasting is good for the wife and ill for the husband (32.5); the great fruit gives the noble a cart and strips the commoner's hut (23.6).
- *What is lost comes back by itself* (24.0, 38.1, 51.2, 63.2). The robbers may be suitors (3.2, 22.4, 38.6).
- *The last two hexagrams are one river crossing*, wheels dragged and the tail wet; the finished crossing ends in disorder.
- *The mandate is a thing that one holds and drops.* That Shang fell through drink (Da Yu ding) is the victor's "I have heard", in a speech of appointment whose first gift is ale.
- *A king is afraid* (Mao Gong ding): the Heaven that "does not weary" turns to autumn, and he fears for his dead as much as for the state. When a king makes his own vessel he is "the small son".
- *Land is walked* (Qiu Wei, San shi pan): the bounds are trodden, marked with mounds and sworn to.
- *中國* in the He zun is a place that King Wu points to before Heaven, "this one in the centre", not the name of a state. "The first land sale" (Qiu Wei) rests on one disputed graph; no price is told.

**The Bible in the apparatus** (11 rows: 10 [equivalent], 1 [divergence]; every one a shared motif, none a source)
- The gift that outweighs an ox (63.5 ↔ Ps 69:32); asking the oracle at the parting of the way (1.0 ↔ Ezek 21:26); the stick that answers (4.0 ↔ Hos 4:12); three uninvited guests (5.6 ↔ Gen 18:2).
- Kingship given and taken (Da Yu ding ↔ Dan 2:21), rulers and drink (↔ Prov 31:4–5), the king as a child who does not know (He zun ↔ 1 Kgs 3:7), presents and the widow (Mao Gong ding ↔ Isa 1:23), those who go up and down (Hu gui ↔ Gen 28:12), the mound and the oath (San shi pan ↔ Gen 31:52), the field with its bounds before witnesses (Qiu Wei ↔ Gen 23:17, where the price is weighed out and here none is named).

## Decisions taken (minor; argued in `renderings.md` §3–§5 and the `project.md` files)
- 亨 `מנחה`, 貞 `שאלת־אות`, 咎 `פגע`, 孚 `נאמנות` (the reading "captives" stands in the notes where it is strong), 征 `מסע־מלחמה`; 天 `השמים`, 帝 `הריבון`, 德 `מעלה`, 君子 `האציל`.
- Hexagram names in the sense the lines carry; 坤 is left as `קוּן`, since its old sense is not known. 33 `הנסיגה` is the weakest name (several of its lines suit a piglet), and its note says so.
- 49 己日 for the received 巳日, with the evidence. 51 statements divided into clauses otherwise than in the TLS text, never a graph changed.
- Base readings of ours in the bronzes, where W and B differ: He zun 17 (W), Da Yu ding 31 (而, seen on the rubbing), Shi Qiang pan 48–50 (W's division), San shi pan 28 (鮮且 one man), Mao Gong ding 7 (B), 20 (W).

## Questions for the user
None.

## Problems and skipped items
- **No quota stop**; `allowed` at every gate, no overage.
- **No open edition of the bronzes exists**, and no open translation into a Western language: the readings are ours. About a quarter of the bronze lines carry a mark of doubt; the hardest are Shi Qiang pan 13 and 24–28 and the chariot parts of the Mao Gong ding (74–78). Two graphs (Shi Qiang pan 25) are untranslated.
- **Not independent:** the Mao Gong ding was read beside a modern Chinese rendering (zh.wikipedia) before it was drafted; the notes name it where it decides or differs. The Xi Jia pan was not fully blind to R4.
- **Rubbings** were looked at for six vessels (Commons thumbnails); for the Mao Gong ding and the Xi Jia pan the pictures are too small, for the other four none was seen. The images are not in the repository.
- **The modern reading of the Zhouyi** (Gao Heng, Kunst, Rutt, Shaughnessy …) is ©: it is recalled as "a modern reading", never quoted and never the only ground. No excavated variant is cited, for want of an open source.
- The drafts' notes had background "facts" from general knowledge; the reviews removed or sourced about fifty. Some may remain: R5 compared the notes with one another, not again with their sources.
- `sources_sync.py fetch` ended with 137 CHANGED, 18 FAILED (web.archive.org, zora.uzh.ch and CAB do not answer) and 29 SKIP; nothing in this run needs those files.
- Wikimedia limits scripts: a page every few seconds passes.

## Cross-corpus splits left for the lead
None that needs a change: the cross-language principles of 2026-10-30 cover a corpus with no Semitic contact. For information:
- `מנחה` is here 亨 / 享, as SISKUR in the Hittite prayers (by sense). `דרקון` is 龍, as Hesiod's δράκων. `צו` is 命, as *ûrtu* in the wisdom corpus. `שאלת־אות` (貞) stands beside the Hittite `שאל באות` (*ariya-*).
- `אורח`, `תל־גבול`, `קדרה`: 鼎 is `קדרה`; the Sumerian *šen* is `קלחת`.
- For ZH7 onward: 君子 `האציל` and 德 `מעלה` fit the Bronze Age; the Confucian texts may need another word, and should then record the split.
