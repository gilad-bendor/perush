# Kanripo – the Kanseki Repository (the Zhouyi, the Chuci, their old commentaries; the Zhuangzi)
- **What:** plain texts of the Chinese canon, one GitHub repository per text (Christian Wittern, Kyoto University). https://github.com/kanripo – files read from `https://raw.githubusercontent.com/kanripo/<ID>/<branch>/<ID>_<NNN>.txt`. Retrieved 2026-12-23; the Chuci 2026-12-27.
- **Licence:** "Licensed as CC BY SA 4.0" (the organisation's page, seen by the survey of 2026-11-02); the texts themselves are public domain. Committed.
- **From a cloud session** the raw files answer; the repository pages and the GitHub API are refused by the proxy.

| Folder | Text | Branch | Use |
|---|---|---|---|
| `KR1a0001--Zhouyi/` | 周易, the TLS text: 001–064 one file per hexagram (statement, lines, and the *Tuan*, *Xiang*, *Wenyan* wings between them), 065–069 the other wings | master | **BASE** of `סין-של-תקופת-הברונזה/1-ספר-התמורות/` |
| `KR1a0006--Wang-Bi/` | 周易, Wang Bi's text and commentary (3rd c.), Sibu congkan print | SBCK | variants; rank 4 |
| `KR1a0008--Jijie/` | 周易集解, Li Dingzuo's collection of Han–Tang commentaries (8th c.) | WYG | variants; rank 4 |
| `KR1a0032--Benyi/` | 周易本義, Zhu Xi (12th c.) | WYG | variants; rank 4 |
| `KR4a0001--Chuci/` | 楚辭, the TLS text: 001 Li Sao, 002 Nine Songs, 003 Tianwen, 009 Summons of the Soul, 010 Great Summons | master | **BASE** of `שירי-הדרום-של-סין/` |
| `KR4a0002--Wang-Yi/` | 楚辭補注: Wang Yi's commentary (2nd c.) and Hong Xingzu's supplement (12th c.), Sibu congkan print; same numbers | SBCK | variants; rank 4 |
| `KR4a0004--Zhu-Xi/` | 楚辭集注, Zhu Xi (12th c.); 001–003, and 007 the two Summons | master (WYG text) | variants; rank 4 |
| `KR4a0007--Jiang-Ji/` | 山帶閣註楚辭, Jiang Ji (1727): 002 the Li Sao, 004 the Tianwen (the file numbers are one ahead of the book's own 卷) | master | rank 4; retrieved 2026-12-27 |
| `KR5c0051--Zhuangzi/` | 莊子, with Guo Xiang's notes in parentheses, Sibu congkan print | SBCK | saved on 2026-12-26 as the base of the waiting run ZH8 (the seven Inner Chapters); not yet used |
- `zhouyi-base.tsv` (label, text, variants): made by `zhou_tools.py convert`. **Traps in the TLS text:** the hexagram glyph in the headers of 18, 29 and 39 is wrong; hexagram 31 has a piece of the *Xiang* wing (君子以虛受人) after its statement; `&KRnnnn;` stands for a graph that Unicode lacked.
- **Traps in the Chuci:** the TLS text cuts eleven lines wrongly and prints one half-line of the Nine Songs twice (`MEND` in `chu_tools.py`); the file of Wang Yi has gaps in the Tianwen (at our lines 111, 159–164, 205–210, 298–303).
- **Numbering:** ours: `<hexagram>.<line><clause>`.
- **Other Chinese texts wait there** (the Shijing KR1c0001, the Shangshu KR1b0001, the Daodejing KR5c0057 …). The Shuowen (KR1j0018) lacks its head characters: of no use as a dictionary.
- **The Zhuangzi** (run ZH8, 2026-12-28): `KR5c0126--Zhuangzi-TLS/` (莊子, the punctuated TLS / CHANT text, `master`; files 001–007 = the seven Inner Chapters; its `# src` lines give the pages of Guo Qingfan and others): **BASE** of `חכמי-סין-העתיקה/1-…`. It prints some twenty modern emendations without a word: `RESTORE` in `masters_tools.py`. Second texts and rank 4: `KR5c0051--Zhuangzi/` (Guo Xiang, 3rd c., with Lu Deming's glosses, Sibu congkan; ⬤ = a graph not entered), `KR5c0138--Guo-Xiang/` (the Siku text), `KR5c0139--Cheng-Xuanying/` (注疏, 7th c., Daozang; `master`), `KR5c0128--Lin-Xiyi/` (口義, 13th c., Daozang; `master`).
- **The Daodejing** (run ZH9, 2026-12-28): `KR5c0057--Daodejing-TLS/` (老子, `master`, 001–081): the clause division of `חכמי-סין-העתיקה/2-…`. **It is an eclectic modern text** (恒 for 常, 弗 for 不, 安 in chapter 18, from the Mawangdui silks) without a note. The graphs translated are the received ones: `KR5c0073--Wang-Bi/` (道德真經注, Daozang 690: text and commentary run together, unmarked), `KR5c0065--Heshang-Gong/` (Sibu congkan; the second half of each double column stands first), `KR5c0046--Fu-Yi/` (道德經古本篇, Daozang 665, text only).
- **The Liji, Tan gong** (same run): `KR1d0052--Liji-TLS/` (003, 004 = 檀弓上, 下): **BASE** of `חכמי-סין-העתיקה/3-…`; fourteen emendations put back (`RESTORE_TG` in `masters_editions.py`). `KR1d0054--Liji-Zheng-Xuan/` (纂圖互註禮記, Sibu congkan: Zheng Xuan, 2nd c., and Lu Deming; **a leaf is missing** in 003, our TG2 46–48), `KR1d0053--Liji-zhushu/` (禮記註疏, Siku: Zheng Xuan and Kong Yingda, 7th c., complete), `KR1d0059--Chen-Hao/` (陳氏禮記集說, 14th c.).
