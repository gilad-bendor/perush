# Renderings – Western Zhou China (corpus-level; binding for every project here, and the start for every later Chinese corpus)

Fixed by the coordinator before the first line (Round 11 run 6, 2026-12-23); §8 holds what the translators added. The fixed strings, terms and
gates live as tables in `zhou_tools.py` (`FORMULAS`, `line_name`, `TERMS`, `NEVER`, `GATED`, `TRAPS`): this file says why. A place where a term is
rendered otherwise on purpose is one line in `exceptions.tsv` (key, label, term, reason).

**Status of the arguments below.** The dictionaries at hand are open ones: Unihan, Wiktionary, the old commentaries in Kanripo (Wang Bi, Li Dingzuo's
collection, Zhu Xi) and the usage of the texts themselves (`conc`). What is said about modern scholarship (Gao Heng, Li Jingchi, Qiu Xigui, Kunst, Rutt,
Shaughnessy) is **recalled, not opened**: it is named as "a modern reading", never quoted, and never the only ground of a rendering.

## 1. Grammar: Classical Chinese → Hebrew
The language does not mark tense, number, gender, or (often) the subject. Hebrew has to choose; the choice is ours and must stay cautious.

| Chinese | Hebrew | Note |
|---|---|---|
| no tense | Zhouyi images: **present participle or a noun clause** (`דרקון עף בשמים`); a command or advice only where the text has 勿, 利, 可, 用. Bronze narrative: past; royal speech: as the sense asks | never a narrative past in the Zhouyi, except where the line itself tells an event (高宗伐鬼方, 帝乙歸妹) |
| no subject | keep it open: participle, or an impersonal plural (`קושרים אותו`). An added subject stands in `( )` | "the superior man", "the subject of the line" are the commentators' |
| no number / gender | singular masculine by default; plural where a number, 群, 眾 or the sense asks | 女, 婦, 牝 are feminine |
| 不 · 弗 · 无/亡 · 勿/毋 · 匪 · 未 · 莫 | `לא` · `לא` (弗 has an object understood: `לא … אותו` where Hebrew needs it) · `אין` · `אַל` + future · `לא` before a noun · `טרם` · `אין איש`, `אין מי ש` | the kinds of negation stay visible |
| 其 · 厥 · 之 | `שלו` / suffix · `שלו` / suffix · object pronoun; "of" (construct or `של`) | 其 before a verb = a wish or "may well": `יהי ש…`, `אולי` |
| 于 · 以 · 用 | `ב`, `אל`, `על` · `ב`, `עם`, `על ידי` · `בזה`, `ועל כן` (用作 `ועשה בזה`) | 用 looks back to what was just said |
| 乃/廼 · 則 · 既 · 肆 · 亦 · 或 · 唯/隹/惟 | `אז`, `ואז` · `ואז`, `הרי` · `כבר`, `אחרי ש` · `על כן` · `גם` · `יש ש…`, `אולי` · opening a date `היה זה`, else `רק`, `אכן` | |
| X如 · X若 · X然 | an adverb or a state: `כרוך ואחוז` – no `כמו` | 如/若 after a word is a suffix; before it, "like / if" |
| doubled words (乾乾, 坦坦, 倉倉) | doubled Hebrew (`נמרץ ונמרץ`), or a sound word in the bronzes' bell-sounds | the doubling is the music of the line |
| 也 矣 焉 哉 者 兮 (for later corpora) | mostly unwritten: 也 a verbless clause; 矣 `כבר`, a change; 焉 `בו`, `שם`; 哉 `!`, `מה…`; 者 `אשר…`, `מי ש…`; 兮 the breath of the Songs: a dash | almost absent here |

## 2. The hexagram statements and lines
- **Line names** (`line_name`): 初九 / 初六 `תשע בהתחלה:` / `שש בהתחלה:`; 九二 `תשע במקום השני:` …; 上九 `תשע למעלה:`; 用九 / 用六 `השימוש בתשע:` / `השימוש בשש:`. The lines are counted
  from the bottom; nine = an unbroken line, six = a broken one.
- **The hexagram's name** opens its statement, with a colon, in the Hebrew of §4. Where the name's word comes back inside the lines, it keeps the name's Hebrew root.
- **The Ten Wings are not translated and not used as the meaning of a line.** Where the later moral reading parts from the older sense, **הערות** says so in one sentence.

## 3. The formulas – the disputed ones argued
One Chinese formula = one Hebrew string (`FORMULAS`; `verify` checks each). The words:

- **亨 `מנחה`** (offering). Received gloss: "to go through, success" (Legge: "progress and success"). But 亨, 享 and 烹 were one graph, and the text itself uses 亨 for offering:
  王用亨于西山 (17.6), 公用亨于天子 (14.3), 王用亨于岐山 (46.4, where Li Dingzuo's text has 享); 47.2 享祀 is 亨祀 there. So the formula, too, is about the offering: made, and received. The bare noun leaves both open.
  元亨 `מנחה עליונה`, 小亨 `מנחה קטנה`. The reading "success" is told in the notes at its first copy.
- **元 `עליון/ה`** ("head, first, great"): kept apart from 大 `גדול`: 元吉 / 大吉.
- **貞 `שאלת־אות`** (asking for a sign, divination), 可貞 `אפשר לערוך שאלת־אות` (`לשאול` reads "to Sheol": never). Received gloss: "correct and firm". Shuowen itself has 卜問也 ("to ask by the crack"), the sense of the Shang oracle bones, and only that sense
  explains 利牝馬之貞, 利女貞, 利武人之貞, 不可疾貞, 貞疾. So 利貞 `מועיל לשאלת־אות`; 貞吉 `שאלת־אות: לטובה`. `שָׁאַל בְּ־` is also the Bible's word for asking an oracle (a shared motif: the apparatus says it once).
- **利 `מועיל`**, always the same verb: 无攸利 `אין דבר שיועיל`, 无不利 `אין דבר שלא יועיל`, 利用 + verb `מועיל בזה ל…`.
- **吉 / 凶 `לטובה` / `לרעה`** (of an omen; not `מזל טוב`, a modern greeting). 有凶 `יש רעה`.
- **咎 `פגע`** ("harm that strikes one"): not "blame" (Legge: "error, blame"): the Zhouyi knows luck and harm, not guilt. 无咎 `אין פגע`.
- **悔 `חרטה`, 吝 `צער`, 厲 `סכנה`**: four degrees of ill with 凶. 悔亡 `החרטה חולפת`.
- **孚 `נאמנות`** – the hardest word. Three readings: (a) received: "trust, sincerity"; (b) a modern reading from the graph (孚 = 俘, a hand on a child): "captives, booty" – BIRD's 多友鼎 has 衣孚 in just that sense; (c) a modern reading from
  the oracle bones: the sign "proves true". `נאמנות` serves (a) and (c) – a sign that is `נאמן` holds. Where (b) is strong (9.4 有孚血去, 34.1, 43.0, 45.1, 61.5) **הערות** gives it.
- **征 `מסע־מלחמה`** (a campaign, as in the bronzes), 往 `הליכה`, 有攸往 `יש לאן ללכת`. **涉 `חצה`**, 濟 `השלים את החצייה`.
- **勿用 `אל תפעל בזה`** (do not act on this sign), the reverse of 利用.
- **君子 `האציל`** (the lord's son: a rank, not yet the "gentleman" of Confucius), **小人 `האיש הקטן`** (a commoner), **大人 `האיש הגדול`**, 丈夫 `גבר`, 夫 `בעל` / `איש`, 婦 `אישה` / `כלה`, 王 `המלך`, 公 `האדון`, 侯 `מושל`, 大君 `השליט הגדול`.

## 4. The sixty-four names
The number, the Chinese name, its reading, the Hebrew that opens the statement. Read by the tool; a translator may propose a better word with a reason (the lines that carry the word decide).

| No. | Name | Reading | Hebrew | Where the word stands in the lines; the other readings |
|---|---|---|---|---|
| 1 | 乾 | צְ׳יֵן | הנמרץ | 1.3 終日乾乾; later: Heaven |
| 2 | 坤 | קוּן | קוּן | the word is nowhere else: its old sense is not known, so it is not translated; later: Earth, the compliant |
| 3 | 屯 | ג׳וּן | הצבירה | 3.2, 3.5; also "hardship at the start" |
| 4 | 蒙 | מֶנְג | הסתום | 4.1–4.6; "covered, dim; a dim youth"; a creeper (dodder) in a modern reading |
| 5 | 需 | שׁוּ | ההמתנה | 5.1–5.5; "getting wet" in a modern reading |
| 6 | 訟 | סוֹנְג | הריב | 6.2–6.5 |
| 7 | 師 | שִׁי | הצבא | 7.1–7.5 |
| 8 | 比 | בִּי | ההיצמדות | 8.1–8.6 |
| 9 | 小畜 | שְׁיָאו־שׁוּ | המקנה הקטן | 畜 "to rear, to pen livestock"; 26; also "the small holds back" |
| 10 | 履 | לוּ | הדריכה | 10.1–10.6; 2.1; also "shoe" |
| 11 | 泰 | טָאי | הרווחה | not in the lines; "ample, at ease" |
| 12 | 否 | פִּי | החסימה | 12.2, 12.5, 12.6 |
| 13 | 同人 | טוֹנְג־רֶן | האנשים יחד | 13.1–13.6 |
| 14 | 大有 | דָא־יוֹאוּ | השפע הגדול | 有 "having, a rich harvest" |
| 15 | 謙 | צְ׳יֵן | הענווה | 15.1–15.6; a rodent (鼸) in a modern reading |
| 16 | 豫 | יוּ | השאננות | 16.1–16.6; also "elephant", "preparing" |
| 17 | 隨 | סְווֵי | ההליכה אחרי | 17.3, 17.4 |
| 18 | 蠱 | גוּ | הריקבון | 18.1–18.5; worms in a vessel, a poison-curse |
| 19 | 臨 | לִין | ההשקפה מלמעלה | 19.1–19.6; the bronzes: Heaven 臨 `משקיף` |
| 20 | 觀 | גְּוָואן | ההתבוננות | 20.1–20.6 |
| 21 | 噬嗑 | שִׁי־הֶה | הנשיכה | 21.2–21.5 |
| 22 | 賁 | בִּי | הקישוט | 22.1–22.6 |
| 23 | 剝 | בּוֹ | הקילוף | 23.1–23.6 |
| 24 | 復 | פוּ | השיבה | 24.1–24.6 |
| 25 | 无妄 | ווּ־וָאנְג | הלא־צפוי | 25.1–25.6; also "no falsehood" |
| 26 | 大畜 | דָא־שׁוּ | המקנה הגדול | the lines have a horse, a calf, a boar |
| 27 | 頤 | יִי | הלסתות | 27.1–27.6 |
| 28 | 大過 | דָא־גְווֹ | המעבר הגדול | 28.6 過涉; also "great excess" |
| 29 | 習坎 | שִׁי־קָאן | הבורות הכפולים | 29.1–29.5 |
| 30 | 離 | לִי | הלהט | 30.2, 30.3; also "net", "oriole", "to cling" |
| 31 | 咸 | שְׁיֵן | הנגיעה | 31.1–31.6; also "to feel, to stir", "to cut" |
| 32 | 恆 | הֶנְג | ההתמדה | 32.1–32.6 |
| 33 | 遯 | דוּן | הנסיגה | 33.1–33.6; a piglet (豚) in a modern reading |
| 34 | 大壯 | דָא־ג׳וָאנְג | העוצמה הגדולה | 34.1–34.4; also "a wound" |
| 35 | 晉 | גִ׳ין | ההתקדמות | 35.1–35.6 |
| 36 | 明夷 | מִינְג־יִי | האור הפצוע | 36.1–36.5, where it flies and has wings: a bird in a modern reading |
| 37 | 家人 | גְ׳יָה־רֶן | בני הבית | 37.3 |
| 38 | 睽 | קְווֵי | הניכור | 38.4, 38.6; "eyes that turn away" |
| 39 | 蹇 | גְ׳יֵן | הצליעה | 39.1–39.6 |
| 40 | 解 | גְ׳יֶה | ההתרה | 40.4, 40.5 |
| 41 | 損 | סוּן | הגריעה | 41.1–41.6 |
| 42 | 益 | יִי | ההוספה | 42.2–42.6 |
| 43 | 夬 | גְוָואי | הנחרצות | 43.3, 43.5; 10.5 |
| 44 | 姤 | גוֹאוּ | הפגישה | 44.6 |
| 45 | 萃 | צְווֵי | ההתקבצות | 45.1, 45.3, 45.5 |
| 46 | 升 | שֶׁנְג | העלייה | 46.1–46.6 |
| 47 | 困 | קוּן | המצוקה | 47.1–47.6; 4.4 |
| 48 | 井 | גִ׳ינְג | הבאר | 48.1–48.6 |
| 49 | 革 | גֶה | חילוף העור | 49.1–49.6; hide, and to change |
| 50 | 鼎 | דִינְג | הקדרה | 50.1–50.6; the tripod of the bronzes |
| 51 | 震 | גֶ׳ן | הרעם | 51.1–51.6 |
| 52 | 艮 | גֶן | העצירה | (no prefix in 52.0) the name is the sentence's first word: 艮其背; `עצר` |
| 53 | 漸 | גְ׳יֵן | ההתקרבות | 53.1–53.6 |
| 54 | 歸妹 | גְווֵי־מֵיי | נישואי האחות הצעירה | 54.1–54.5; 11.5 |
| 55 | 豐 | פֶנְג | המלאות | 55.2–55.6 |
| 56 | 旅 | לוּ | הנדודים | 56.1–56.6 |
| 57 | 巽 | שׁוּן | ההשתופפות | 57.2, 57.3, 57.6: crouching |
| 58 | 兌 | דְווֵי | העונג | 58.1–58.6 |
| 59 | 渙 | הְוָואן | ההתפזרות | 59.2–59.6; also "a gush" |
| 60 | 節 | גְ׳יֶה | המידה | 60.3–60.6 |
| 61 | 中孚 | ג׳וֹנְג־פוּ | הנאמנות שבלב | 61.5 |
| 62 | 小過 | שְׁיָאו־גְווֹ | המעבר הקטן | 62.2–62.6 |
| 63 | 既濟 | גִ׳י־גִ׳י | החצייה שהושלמה | |
| 64 | 未濟 | וֵיי־גִ׳י | החצייה שטרם הושלמה | 64.3 |

## 5. General terms (both projects, and later Chinese texts)
| Chinese | Hebrew | Reason; what is rejected |
|---|---|---|
| 天 | `השמים` | sky and highest power in one word, as in Hebrew; never `אלוהים`. 皇天 `השמים הנשגבים`; 旻天 `השמים` + the sense of 旻; 天子 `בן השמים`; 天命, 大命 `הצו הגדול` |
| 帝, 上帝 | `הריבון`, `הריבון אשר ממעל` | the high god of the Shang and Zhou; 上帝 is also the word of the Chinese Bibles for God: the Hebrew must not suggest it. 帝乙 (a Shang king) is a name: `דִי יִי` |
| 神, 鬼, 百神 | `רוח` / `רוחות`, `רוח־מת`, `מאה הרוחות` | never `אל`, `שד`; 鬼方 (a people) `גְווֵי־פָאנְג` |
| 命, 令 | `צו`, `ציווה` | charge, order, fate: one root; never `מצווה`, `ברית` |
| 德 | `מעלה` | inner power, virtue, a gift that binds; not `צדק`, not `סגולה` (Exod 19:5) |
| 休 | `חן` | grace shown by a lord; `חסד` never |
| 敬, 畏, 恭 | `בכובד ראש`, `ירא`, `בהכנעה` | 畏天威 `ירא את אימת השמים` |
| 孝 | `כיבוד אבות` | in the bronzes toward the dead, with offerings |
| 祖, 考, 妣, 母 | `סב`, `אב מנוח`, `סבתא מנוחה`, `אם` | 皇祖 `הסב הנשגב`; 文祖, 文考 `… המפואר` |
| 文, 武 (kings) | `המלך וֶן`, `המלך ווּ` | 文武 together `וֶן ווּ`: write `וֶן וְווּ` |
| 丕顯, 皇, 穆穆, 烈, 魯 | `הזוהר עד מאוד`, `הנשגב`, `ההדור`, `העז`, `הטוב` | |
| 民, 庶人, 百姓, 邦, 國, 四方 | `העם`, `פשוטי העם`, `מאה המשפחות`, `ממלכה`, `מדינה`, `ארבע הרוחות` | 中國 `המדינה שבמרכז` – a place, not yet "China" |
| 王若曰, 王曰 | `כך אמר המלך:`, `המלך אמר:` | never `כה אמר` (the prophets' formula; compared once in the notes) |
| 余一人, 余小子 | `אני, האיש האחד`, `אני, הבן הקטן` | the king of himself |
| 永, 萬年, 無疆 | `לעד`, `עשרת אלפים שנה`, `בלי גבול` | 永貞 `לימים רבים` |
| 對揚…休 | `להשיב ולרומם את חינו … של …` | 拜稽首 `השתחווה והניח ראשו על הקרקע` |
| 田, 野, 郊, 邑 | `שדה` (to hunt: `ציד`), `מרחבי הבר`, `קצה העיר`, `יישוב` | |
| 龍 | `דרקון` | a water-and-sky being, bringer of rain; never `תנין` |
| 鼎, 簋, 盤, 尊, 彝, 鐘 | `קדרה`, `קערה`, `אגן`, `גביע`, `כלי־טקס`, `פעמון` | |
| 封 (a boundary), 履 (a boundary) | `תל־גבול`, `דרך את הגבול` | the same 履 "to tread" as hexagram 10 |

## 6. Names: transcription from pinyin (the modern reading; the ancient sounds were other)
No Hebrew standard for Chinese was found (the Academy's rules cover foreign names in general), so this table is ours, for every Chinese corpus:
b `ב` · p `פּ` · m `מ` · f `פ` · d `ד` · t `ט` · n `נ` · l `ל` · g `ג` · k `ק` · h `ה` · **j, zh `ג׳`** · **q, ch `צ׳`** · **x, sh `שׁ`** · r `ר` · z `דְז` · c `צ` · s `ס` · y `י` · w `ו`;
a `ָא` · e `ֶ` (alone or final `ֶה`) · i `ִי` · -i after z, c, s, zh, ch, sh, r: `ְה` (子 `דְזְה`) or `ִי` (`שִׁי`) · o `וֹ` · u, ü `וּ` · ai `ָאי` · ei `ֵיי` · ao `ָאו` · ou `וֹאוּ` · ian `ְיֵן` · iang `ְיָאנְג` · ong `וֹנְג` · ui `ְווֵי` · uan `ְוָואן` · -n `ן`, -ng `נְג`.
Always vocalized at the first occurrence in a file; the ★ names (one or two letters: `יוּ`, `קֶה`, `הֶה`, `הוּ`, `בָּאן`) always. In a compound name the maqaf joins (`גִ׳י דְזְה`).

**The sixty-day cycle.** Stems: 甲 `גְ׳יָה` 乙 `יִי` 丙 `בִּינְג` 丁 `דִינְג` 戊 `ווּ` 己 `גִ׳י` 庚 `גֶנְג` 辛 `שִׁין` 壬 `רֶן` 癸 `גְווֵי`; branches: 子 `דְזְה` 丑 `צ׳וֹאוּ` 寅 `יִין` 卯 `מָאוֹ` 辰 `צֶ׳ן` 巳 `סְה` 午 `ווּ` 未 `וֵיי` 申 `שֶׁן` 酉 `יוֹאוּ` 戌 `שׁוּ` 亥 `הָאי`.
A day is `יום` + both (`יום גְ׳יָה־שׁוּ`), its number in the cycle in the notes. The month's quarters: 初吉 `הטוב הראשון`, 既生霸 `אחרי הולדת האור`, 既望 `אחרי המילוי`, 既死霸 `אחרי מות האור`.

Kings and people: 周 `ג׳וֹאוּ`, 殷 / 商 `יִין` / `שָׁאנְג`, 成周 `צֶ׳נְג־ג׳וֹאוּ`, 宗周 `דְזוֹנְג־ג׳וֹאוּ`, 高宗 `גָאו־דְזוֹנְג`, 箕子 `גִ׳י־דְזְה`, 康侯 `המושל של קָאנְג`, 岐山 `הר צִ׳י`, 成王, 康王, 昭王, 穆王, 恭王 `המלך צֶ׳נְג`, `… קָאנְג`, `… גָ׳או`, `… מוּ`, `… גוֹנְג`;
何 `הֶה`, 盂 `יוּ`, 班 `בָּאן`, 牆 `צְ׳יָאנְג`, 裘衛 `צְ׳יוֹאוּ־וֵיי`, 克 `קֶה`, 散 `סָאן`, 夨 `דְזֶה`, 㝬 `הוּ`, 毛公 `האדון מָאוֹ`, 父𢉩 `אבא יִין` (父 "father": a king's address to an elder kinsman), 兮甲 `שִׁי־גְ׳יָה`, 虢季子白 `גְווֹ־גִ׳י דְזְה־בָּאי`, 玁狁 `שְׁיֵן־יוּן`, 南淮夷 `יִי של הוָּאי הדרומי`.

## 7. Reserved words
`NEVER` and `GATED` in the tool, for `>` lines; **notes and intros obey them too**, except inside a quoted verse or where the note is about the word. The purpose: China never met Israel. Where a mandate from Heaven, a lost kingdom, an oath on a
boundary, a seventh day or a well recalls the Bible, the apparatus says "a shared motif", and the Hebrew line does not say it for the reader: no `ברית`, `תורה`, `נביא`, `כה אמר`, `חסד`, `צדיק`, `קדוש`, `חטא`, `עוון`, `ברא`, `תהום`, `תנין`.
Nor may the later Chinese cosmology speak in a line: no yin and yang, no "changes" as a doctrine.

## 8. Added by the translators, merged by the coordinator

### 8.1 Hexagrams 1–16 (Z1–Z2)
**Small words and patterns**
- 或 `יש ש…` (2.3, 6.3, 6.6, 7.3; 1.4 `יש שהוא קופץ`) · 用 as an adverb `בזה` (4.1, 8.5, 11.2, 14.3) · 終日 `כל היום` (1.3, 16.2; 63.4) · 何 `איזה` (9.1; 17.4, 38.5) · 其 before a verb `אולי` (12.5) · 匪人 `לא־אנשים` (8.3, 12.0).
- 貞 with a **person**: `שאלת־אות של …` (3.2, 9.6, 10.2, 12.0, 13.0; so 20.2, 37.0, 54.2, 56.2–3, 57.1); but where 貞 stands **before** the person and the verdict: `שאלת־אות: ל־X – לטובה` (7.0, 32.5, 47.0); with an animal, a thing or an act: `שאלת־אות על …` (2.0, 16.5; the formulas 居貞, 安貞; 36.3).
- `X – לטובה` / `X – לרעה` with a dash when the subject stands in the same clause.

**Four words of losing, kept apart:** 亡 `נעלם` (11.2, 12.5; 56.5, 61.4; only 悔亡 stays `חולפת`) · 喪 `מאבד` (2.0; 34.5, 38.1, 51.2, 56, 57.6, 63.2) · 失 `שומט` (8.5; 17.2–3 beside 係 "tie", 35.5, 64.6) · 遺 `מותיר` (11.2; 62.0).
**Going and coming:** 往 `הליכה / הולך` · 來 `בא` · 復 `שב` · 歸 `חוזר` (6.2) · 反 `מפנה, פונה` (9.3; 24.0, 39.3) · 旋 `סובב` (10.6) · 去 `מסתלק` (9.4; 59.6) · 出 `יוצא` · 入 `נכנס` · 升 `עולה` · 即 `ניגש אל` (3.3, 6.4; 43.0, 50.2, 56.2) · 從 `מצטרף` (2.3, 6.3; 17.6, 31.4, 42.4, 62.3; not `הולך אחרי`, which is 隨) · 遇 `פוגש` (13.5; 21.3, 38, 43.3, 55, 62: shares its root with the name of 44, 姤, an old synonym).
**Verbs:** 克 `מצליח` (4.2, 6.2, 6.4, 13.4, 13.5, 14.3; 24.6, 41.5, 63.3), against 能 `יכול` and 勝 `מנצח` · 得 `משיג` · 失 see above · 說 read 脫 `משיל` (4.1, 9.3; 26.2, 33.2, 38.6, 47.5) · 苞 / 包 `עוטף` (4.2, 11.2, 12.2, 12.3; 44.2, 44.4, 44.5; not 12.5 苞桑 `צפופים`) · 承 `נושא` (7.6, 12.2; 32.3, 54.6) · 求 `מבקש` · 惕 `חשש` (1.3, 6.0, 9.4; 43.2) · 戒 / 誡 `נזהר` (8.5, 11.4; 62.4, 63.4) · 攻 `להסתער`, 伐 `לתקוף` (15.5; 35.6, 63.3, 64.4), 侵 `לפשוט`, 擊 `מכה`, 戰 `נלחם` · 行師 `להצעיד צבא` (15.6, 16.0; 24.6) · 錫 `מעניק` (6.6, 7.2; 35.1) · 告 `מודיע` (4.0, 11.6; 42.3, 43.0) · 鳴 `קורא` (15.2, 15.6, 16.1; 61.2) · 號 `זועק` (13.5; 43, 45.1, 56.6) · 咥 `טורף`, since `נושך` belongs to 21.
**Things and people:** 朋 `חברים` (2.0, 11.2, 16.4; 24.0, 31.4, 39.5, 40.4), but 十朋 a string of cowries (41.5, 42.2, HE 20) · 主 `מארח` (2.0; 36.1, 38.2, 55) · 金 `ארד` (4.3; 21.4–5, 44.1, 47.4, 50.5) · 禽 `חיות` (7.5, 8.5; 32.4, 48.1) · 事 `עניין`, 王事 `ענייני המלך` · 躬 `עצמו` (4.3; 39.2, 51.6, 59.3) · 眚 `פורענות`, 災 `אסון` · 它 `דבר זר` (8.1; 28.4, 61.1) · 尚 `כבוד` (11.2; 29.0, 55.1, 60.5; 18.6), but 9.6 "still" · 中行 `אמצע הדרך` (11.2; 24.4, 42.3–4, 43.5) · 福 `ברכה`, 祉 `אושר`, 喜 `שמחה` · 章 `עיטור`, 含章 `העיטור אצור בפנים` (2.3; 44.5, 55.5) · 筮 `הטלת גבעולים` · 輿 `עגלה`, 車 `מרכבה` · 載 `טעון` (9.6, 14.2; 38.6) · 戎 `חמושים` (13.3; 43.0, 43.2) · 邑 `יישוב` · 陵 `גבעה` · 穴 `מערה` (5.4, 5.6; 62.5) · 茅 `חילף` · 酒 `שיכר` (5.5; 29.4, 47.2, 64.6, and the bronzes) · 幽 `אפלה` (10.2, 54.2, 47.1), 冥 `חשוך` (16.6, 46.6) · 成 `השלמה`, 終 `סיום` · 渝 `שינוי` (6.4, 16.6; 17.1).
**Whole clauses that come back:** 利禦寇 `מועיל להדוף שודדים` (4.6, 53.3) · 有孚攣如 `יש נאמנות, כרוכה ואחוזה` (9.5, 61.5) · 元永貞 `שאלת־אות עליונה, לימים רבים` (8.0, 45.5) · 輿說輻 / 輹 `העגלה משילה את …` (9.3, 26.2) · 不克訟, 履虎尾, 拔茅茹, 或從王事, 鳴謙 as drafted.

### 8.2 Hexagrams 17–40 (Z3–Z5)
**Verbs:** 係 / 繫 `קושר` (17, 25.3, 29.6, 33.3; 44.1) · 維 with an object "tie" `כובל` (17.6), but `רק` at the head of a clause, = 惟 (29.0, 35.6, 40.5) · 拘 `תופס` · 獲 `לוכד` (17.4, 30.6, 36.4, 40.2, 40.6; 52.0, 57.4) · 噬 `נושך` · 滅 `נבלע` (21.1, 21.2, 21.6, 28.6) · 何 = 荷 `עומס` (21.6, 26.6) · 承 `נושא` (32.3) · 剝 `מקלף` (23; 58.5) · 遂 "proceed" `קדימה, מקדם` (34.6, 37.2; 51.4) · 進退 `קדימה ואחורה` (20.3; 57.1), 退 `אחורה` (34.6) · 行 `צעידה, צועד` (25.6, 29.0, 36.1; 41.3, 43.3, 51.3, 52.0), but 行人 `עובר הדרך`, 中行 `אמצע הדרך` · 羸 `מסתבך` (34.3, 34.4, 34.6; 48.0) · 畜 `החזקה` (30.0, 33.3) · 執 `תופס` · 過 `עובר` (28.6; 62) · 解 `מתיר` · 假 `בא אל` (37.5; 45.0, 55.0, 59.0) · 祗 / 衹 "reach" `הגעה, מגיע אל` (24.1, 29.5: one word for both, after Zhu Xi's 抵) · 振 `מטלטל` · 幹 `מתקן`, 裕 `מרפה, ברפיון` (18.4, 35.1) · 笑 `צוחק`, 嘻嘻 `מצחקק`.
**Adjectives:** 敦 `איתן` (19.6, 24.5; 52.6) · 嘉 `משובח, שבח` (17.5, 30.6, 33.5) · 好 `יפה` (33.4; 61.2; not `טובה`, which is 吉) · 休 `רגוע, שוכך` (24.2 beside 12.5) · 宜 `ראוי` (19.5; 55.0, 62.0) · 壯 `עוצמה` (34, 36.2; 43.1, 43.3, 44.0, 59.1) · 甘 `מתוק` (19.3; 60.5) · 正 `נכון` · 夙 `מוקדם` · 碩 `גדול`, like 大.
**People and things:** 小子 `הבן הקטן` (17.2–3; 53.1, and the bronzes) · 士夫 / 夫子 `בעל` · 臣 `עבד`, 妾 `שפחה` (33.3, 39.2; 41.6, 50.1, 62.2) · 鬼 `רוח־מת` · 王母 `סבתו` · 官 `משרה` · 功 `הישג` (17.1; BG 27; GZ 4 戎功) · 獄 `משפט` · 校 `סד` · 趾 `כף הרגל` (21.1, 22.1, 34.1; 43.1, 50.1, 52.1), 拇 `בוהן הרגל`, 腓 `שוק`, 股 `ירך`, 輔 `מלתעה` (31.6; 52.5) · 膚 `עור`, the same Hebrew as 革 (hide of an animal) · 頤 `לסתות` · 藩 `גדר`, 閑 `בריח` (37.1), but "practise" in 26.3 · 輹 `תומך הציר` · 矢 `חץ`, 弧 `קשת` · 塗 `טיט`, 泥 `בוץ` · 險 `תלול` · 疾 `מחלה` · 晦 `עלטה` · 憂 `חרד` (19.3; 55.0), against 恤 `דואג`; 戚 `עצוב`, 愁 `קודר`, 嗟 `נאנח` (30.3, 30.5; 45.3, 60.3) · 之 between two nouns of gain and loss (25.3): `ל… – …`.
**Clauses that come back:** 用拯馬壯 `מחלצים בזה, הסוס בעוצמתו` (36.2, 59.1) · 至于十年 `עד עשר שנים`, 至于八月 `כשמגיע החודש השמיני` · 棟橈, 顛頤, 入于坎窞, 羝羊觸藩, 睽孤, 往蹇 as drafted.

### 8.3 Hexagrams 41–64 (Z6–Z8); coordinator: 57 is `ההשתופפות` (crouching), 49 己日 `יום גִ׳י` stands
**Verbs:** 損 `גורע`, 益 `מוסיף` · 改 `משנה` (48.0, 49.4) · 革 and 變 both `חילוף, מחליף` (49, 50.3) · 遷 `להעביר` (42.4; HE 1 遷宅, DY 44) · 惠 `מיטיב` · 引 `מוביל` (45.2, 58.6) · 牽 `מושך` (9.2, 43.4) · 渙 `מפזר` · 艮 `עוצר` · 漸 `מתקרב` · 折 `שובר`, but 折首 `ראשים כרותים` · 焚 `נשרף` · 濡 `מרטיב` · 曳 `גורר` · 濟 `משלים את החצייה` · 躋, 登 `מטפס` · 和 `עונה, נענה` (58.1, 61.2) · 歌 `שר`, 泣 `בוכה`, 笑 `צוחק` · 信 `מאמין`, apart from 孚 · 防 `נשמר` · 占 `פוענח האות`.
**The offerings:** 享 / 亨 `מנחה` · 禴 `קורבן דל` · 祭 `קורבן` · 祀 `זבח` · 用大牲 `לזבוח בהמה גדולה` · 鬯 `השיכר הריחני` (DY 37, MG 72) · 廟 `היכל האבות`, 宗 `בית האבות` · 假 (= 格) `בא אל`.
**Things:** 匕 `כף`, 斗 `מצקת` · 瓶 `כד`, 缶 `כד חרס`, 甕 `קנקן`, 爵 `כוס`, 尊 `גביע` · 圭 `לוח אבן ירקן`, 玉 `אבן ירקן` · 紱 `סינר`, 朱 `ארגמן`, 赤 `אדום` · 資斧 `רכוש וגרזן` (56.4, 57.6) · 次 `חנייה` · 童僕 `משרת צעיר` · 娣 `אחות נלווית` · 陸 `רמה` · 陰 `צל` (61.2) · 史 `סופר`, 巫 `שמאן` · 里 `מיל` (51.0) · 慶 `חגיגה` · 章 `עיטור` · 節 `מידה`.
**歸** of a woman is "marry" `נישואים, נישאת` (53.0, 54); else `חוזר` (6.2). **夷** is "wound" in 36, "level, ordinary" in 55.4 and 59.4. **方** is `ארצות` in 8.0, "about to" (`עומד ל…`) in 47.2 and 50.3.

### 8.4 The bronzes HE–W5
**Formulas:** 唯 (date) `היה זה …` · 在宗周 `בדְזוֹנְג־ג׳וֹאוּ` (DK 25) · 初吉 `(ברבע) "הטוב הראשון"` (GZ 1) · 唯王五祀 `היה זה בשנה החמישית למלך.` (HG 23) · 四方 `ארבע הרוחות`; 匍有 `אחז ב…` · 夙夕 `השכם והערב` (MG 30, 61), 夙夜 `משכם ועד לילה` (DK 44), 朝夕 `בבוקר ובערב` · 用作 X for Y `ועשה בזה … ל…` · 其萬年永寶用 `יהי ש… עשרת אלפים שנה ינצרהו לעד כאוצר וישתמש בו` (suffix after the vessel's gender: 盤 and 簋) · 賜汝 `אני מעניק לך` · 蔑𤯍 `*מנה את שבחו של*` (30 occurrences in BIRD; the sense is inferred from the gift that follows).
**The mandate:** 受命 `קיבל את הצו` · 墜 `הפיל` (DY 15, SQ 50; MG 60), beside 喪 `איבד` · 嗣 `בא אחרי` (not "inherit"; ZZ 9) · 臨 `השקיף` (MG 12) · 保 `שמר` · 徹 `עד תומו` · 德經 `מסלול המעלה` · 亡斁 `אינו נלאה` (MG 11) · 旻天 `השמים הסתוויים` (MG 14), 昊 `שמי הקיץ` · 上下 `העליונים והתחתונים` (DK 11, MG 26; `במעלה ובמטה` would trip the 德 gate).
**Rulers and people:** 辟, 君 `שליט` · 先王 `המלכים הקודמים` · 正 `ממונה` · 有司 / 司 `פקיד` · 服 `משרה` (DK 18, MG 60) · 公氏 `אדון הבית` · 宗小子 `הבן הקטן של בית האבות` · 伯 in a name `־בּוֹ`, explained once (XJ 19, GZ 14), as a counter `ראשים` · 毛父 `אבא מָאוֹ`, like 父𢉩 · 徒馭 `רגלים ורכבים` · 司徒 / 司土 `פקיד האדמות`, 司馬 `פקיד הסוסים`, 司工 `פקיד המלאכות` (SP 31–37) · 內史 `סופר הפנים` · 蠻 `נוכרים` (GZ 18, XJ 17) · 王姒 `סְה אשת המלך`.
**Verbs:** 乂 `הנהיג` (DK 7, 23; MG 9, 23) · 尹 `ניהל` (DK 24, MG 66) · 畯 `תמיד`, an adverb before the verb (DK 24, HG 21, ZZ 20) · 正 `הישיר` · 詔 `סייע` · 夾 `תמך מן הצדדים` · 逑 `עמד לצד` · 型 `דוגמה` (MG 62) · 遹 `סייר`, 省 `בחן` (ZZ 1) · 諫 `הוכיח` (DK 7) · 靜 `הרגיע` (MG 18) · 比 `נצמד`, 從 `הצטרף` · 競 `התחרה` (ZZ 8) · 纘 `המשיך` · 舍 `נתן` (SP 34; MG 48 otherwise) · 履 `דרך את הגבול`, 眔 `עם`, 付 `מסר` (SP) · 訊 `חקר` · 誓 `נשבע`, 使 / 俾 … 誓 `הביאו … להישבע` (SP) · 賈 `סחר` (XJ 12, 16, 17) · 咸 `נשלם`.
**Epithets and gifts:** 懿 `נאה` · 聖 `חכם` · 哲 `נבון` (DK 5, 15) · 烈 `עז` (HG 11) · 文 (father, ancestor) `המפואר` · 純 `שלמות`: 得純亡愍 `השיג שלמות בלי יגון` (DK 12) · 釐 `מתת` (DK 13) · 猷 `עצה` (DK 4, HG 17, ZZ 8, MG 31), 謀 / 謨 `תוכנית` · 眉壽 `גבות של זקנה` (XJ 20) · 屏 `מגן` (MG 25) · 極 `ציר` (MG 52) · 卣 `פך`, 韍 / 芾 `סינר`, 舃 `נעליים`, 旂 `דגל`, 勒 `רסן`, 鈴 `פעמוניות` (MG 72–78).
**Names:** 厲 is written `לִיי` in W5, since `לִי` reads "to me" (`הסכים לי`).

### 8.5 The bronzes DK–GZ
**Formulas:** 即位 `ניגש אל מקומו`; 入門，立中廷，北嚮 `נכנס בשער, עמד במרכז החצר, פניו לצפון` · 冊命 `למסור מן הכתב את הצו` · 拜稽首 as BG 22 · 其萬年無疆 `יהי ש… (יחיה) עשרת אלפים שנה בלי גבול` (DK 22, 49; ZZ 19) · 得純亡愍 `השיג שלמות בלי יגון`, 休亡愍 `חן בלי יגון` (**not `צער`**, which is 吝: §8.4 has to change) · 申固大命 `לשוב ולחזק את הצו הגדול` (HG 14, MG 35) · 欲…弗 `רצוני שלא…` · 毋敢 `אל תעז / יעז`, 毋敢不 `אל יעזו שלא` · 折首執訊 `ראשים כרותים, שבויים לחקירה` · 撲伐 `הכה ותקף` · 有唯小子 `גם אם בן קטן`.
**Heaven and the dead:** 配 `התאים` (HG 5, ZZ 9, MG 4, 13) · 前文人 `האנשים המפוארים שמלפנים` · 帝廷 `חצר הריבון`; 皇帝 `הריבון הנשגב`, not an emperor · 陟降 `לעלות ולרדת` · 嚴 `חמורי סבר` · 昭格 `להזמין לבוא`.
**The bell:** 倉倉悤悤，耑耑雍雍 `צָאנְג־צָאנְג, צוֹנְג־צוֹנְג, / דְוָואן־דְוָואן, יוֹנְג־יוֹנְג`; 勃勃豐豐 `בּוֹ־בּוֹ, פֶנְג־פֶנְג`.
**Fear (MG):** 懼 `נבהל`, 畏 `ירא`, 憂 `חרדה`, 虩 `פחד ופחד` (as 51), 威 `אימה`; 圂湛 `אשקע ואטבע`, 陷于艱 `לשקוע בצרה` · 虔 `באדיקות`, 恪 `במסירות`.
**Boundary and oath (SP):** 履 (heading) `דריכת הגבול` · 陟 `עולים`, 登 `מטפסים`, 降 `יורדים` · 剛 `רכס`, 陵 `גבעה` · 爽 `הפרה` · 爰 `משקלים`, as 鋝 (MG 71) · 罰千 `אלף קנס` · 圖 `מפה` · 凡 `בסך הכול`.
**Titles:** 師, 師氏 `המפקד` · 膳夫 `שר הסעודות` · 尹氏 `ראש המנהלים` · 虎臣 `עבדי הטיגריס` · 卿事寮, 太史寮 `לשכת השרים, לשכת הסופר הגדול` · 宰 `סוכן` · 伯父 `אבא הבכור`.
**Law (XJ):** 積 `המס הנאסף` · 次 `חנייה`, 市 `שוק` · 賈 `סוחרים, סחורה` · 刑 `עונש`, 即刑 `ניגשים אל העונש` (罰 is `קנס` in SP, `עונשים` in DY 34).
**Words:** 䵼 `להגשה` · 淑 `זך` · 柔 `ריכך`, 能 `פייס` · 康 `מנוחה` · 馘 `אוזניים כרותות` · 桓桓 `אדיר, אדיר` · 義 `יושר`.

### 8.6 The reviewers' rules (R1, R2)
用 is `בזה` only where it looks back to what was just said; "with, by means of" is `ב…`, `משתמשים ב…` · 艱 `בעת קושי` (never `בקושי`, "barely") · 以 of a companion `ועימה` · 大人否, 小人否 `לאיש … – …` · homographs vocalized or avoided: `בַּצֵּל`, `בָּרָמָה`, `הַבַּז`, `הדם שלהם`, `גדת הנהר`, `שׁוֹקוֹ`, `זְקָנוֹ`, `אבן ירקן`, `השגחה` (Providence) ·
**a fact about ancient China in a note stands on the text, a commentary on disk, a dictionary or a bronze – or it goes.**
虞 (an office, before a name; Zhouyi 3.3) `היערן` · 辰在 + day `והיום –` · 康 "rest" `מנוחה` (HG 3, MG 36) · 即 before a penalty or a place `ניגש אל`.
小子: of oneself or of one person `הבן הקטן` (HE, HG, ZZ, MG; 17.2–3, 53.1), of men in a house's service `הצעירים` (W5 27, SP 38, MG 68) · 小臣 `משרתים זוטרים` · 邛 `לצער` · 引 `רב` (MG 3).
良 `מעולה` (嘉 is `משובח`) · 往 + verdict `הליכה – …` · a verdict after its image takes a dash, the colon stays with `שאלת־אות: …` · 堪 `כשיר` · 惠 / 助 (the graph 叀) stays `עזר` in HE 17, MG 30.

2026-12-28 harmonization (after Round 15): batch C2. 功 `מפעל` → `הישג`, as in the Zhuangzi: Zhouyi 17.1c, BG 27, GZ 4 (`במפעל החמושים` was heard as an arms factory). 庸 stays `פועל` (HE 15).
