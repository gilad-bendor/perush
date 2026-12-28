"""masters_editions.py – the bases of the Daodejing (DJ1, DJ2) and of the Tan gong (TG1, TG2), for `masters_tools.py convert`.

The Daodejing: the clause division is Kanripo's TLS text (KR5c0057), which is an eclectic modern text full of readings of the Mawangdui silks.
The graphs are those of the received text in Wang Bi's version: where his text (王, KR5c0073) has the support of Heshang Gong (河, KR5c0065) or
Fu Yi (傅, KR5c0046) against TLS, it is followed; where it stands alone, TLS is kept. `FIX` corrects by hand the places where two copies of a clause
misled the script. What TLS had is marked 底 in base.tsv.
The Tan gong: TLS (KR1d0052) is a received text; it is only compared: 鄭 Zheng Xuan's edition (KR1d0054), 疏 Kong Yingda's (KR1d0053), 陳 Chen Hao's (KR1d0059).
"""
import re

VAR = [set(x) for x in "久乆 閱閲 踈疏䟽 蹶蹷 已巳己 怕泊 耶邪 唯惟 象像 達逹 慎愼 惚忽 弊敝 無无 喪䘮 舍舎 后後 于於 踰逾 婦𡜏 脩修 斂歛 並竝 絰經 他佗 蓋盖 辟避 窆封 免絻 屨履 櫬榇 毋無 猶由 褻䙝 沐沭 蔞萎 禭襚 踴踊 莫暮 齊齋 椁槨 汙污 曾曽 顏顔 面靣 宿𪧐 世丗 圖圗 間閒 祭𥙊 隱隠 莊荘 鬭𨷖 皋皐 愨慤 鬣鬛 頹頽 汏汰 髮髪 錄録 寇㓂 柳桞 瑣𤨏 嗜𥊏 耆𦒿 銜衘 筓笄 祥詳 污汚 步歩 會㑹 歲嵗 點㸃 膝𦞃 冔哻 卯夘 穀榖 大太 毋母 廄廐 班斑 吶呐 泰㤗 聽聴 遂遂 𪏆䵍 亡無 恆恒 臯皋 棄弃 墻牆 飢饑 疏疎".split()]


def aligner(same):
    memo = {}

    def eq(a, b):
        if (a, b) not in memo:
            memo[a, b] = a == b or any(a in s and b in s for s in VAR) or same(a, b)
        return memo[a, b]

    def align(a, b):
        """The text `a` found inside `b` (an edition whose commentary may stand between the graphs): for each graph of a its graph in b ('' = lacking), the insertions, the end."""
        big, n, m = 1e9, len(a), len(b)
        D = [[big] * (m + 1) for _ in range(n + 1)]
        I = [[big] * (m + 1) for _ in range(n + 1)]
        B = [[None] * (m + 1) for _ in range(n + 1)]
        J = [["D"] * (m + 1) for _ in range(n + 1)]
        D[0] = [0.0] * (m + 1)
        for i in range(1, n + 1):
            for j in range(m + 1):
                opts = [(D[i - 1][j] + 1, "d", "D"), (I[i - 1][j] + 1, "d", "I")]
                if j:
                    c = 0 if eq(a[i - 1], b[j - 1]) else 1.6
                    opts = [(D[i - 1][j - 1] + c, "m", "D"), (I[i - 1][j - 1] + c, "m", "I")] + opts
                    o, e = D[i][j - 1] + .9, I[i][j - 1] + .004
                    I[i][j], J[i][j] = (o, "D") if o <= e else (e, "I")
                best = min(opts, key=lambda x: x[0])
                D[i][j], B[i][j] = best[0], best[1:]
        j = end = min(range(m + 1), key=lambda x: D[n][x])
        i, st, got, ins, run = n, "D", [""] * n, {}, ""
        while i > 0:
            if st == "I":
                run, st, j = b[j - 1] + run, J[i][j], j - 1
                if st == "D":
                    ins[i], run = run, ""
            else:
                k, s = B[i][j]
                if k == "m":
                    got[i - 1] = b[j - 1]; j -= 1
                i, st = i - 1, s
        return got, ins, end
    return align, eq


def tls_lines(f):
    """The clause lines; a line that ends without punctuation is the first half of a clause."""
    out = []
    for l in re.sub(r"<pb:[^>]*>", "", f.read_text(encoding="utf-8")).split("\n"):
        l = l.replace("¶", "").strip()
        if not l or l.startswith(("#", "**")):
            continue
        if out and not re.match(r"[34]\.\d", l) and not re.search(r"[。，；：？！」』]$", out[-1]):
            out[-1] += l
        else:
            out.append(l)
    return [y for x in out for y in re.split(r"(?<=[。！？])(?=[^」』）])", x)]


# (chapter, what the script makes, the received text; "" drops a line)
FIX = [(1, "恒有欲", "常有欲"), (3, "恒使民", "常使民"), (10, "營魄抱一", "載營魄抱一"), (12, "是以聖人，為腹不為目", "是以聖人為腹不為目"), (14, "一者、其上不皦", "其上不皦"), (14, "是為惚恍", "是謂惚恍"),
       (15, "孰能安以動之徐生", "孰能安以久動之徐生"), (16, "歸根曰，", "歸根曰靜，"), (16, "靜、是謂復命", "是謂復命"), (17, "信不足，焉有不信（焉）？", "信不足焉，有不信焉。"), (20, "其未！", ""),
       (23, "信不足，焉有不信（焉）。", "信不足焉，有不信焉。"), (27, "善數者不用", "善數不用"), (28, "恒德不忒，恒德不忒，", "常德不忒，"), (28, "，", ""), (28, "德乃足，", "常德乃足，"),
       (34, "是以聖人大也，", ""), (37, "鎮之無名之樸", "無名之樸"), (38, "失道而後德，", ""), (38, "故。", "故失道而後德，"), (40, "反也者", "反者"), (41, "故建言有之：", "故建言有之："), (42, "故人之所教", "人之所教"),
       (47, "弗為而成", "不為而成"), (52, "啟其兌", "開其兌"), (53, "是謂。", "是謂盜夸。"), (53, "盜夸、非道也哉", "非道也哉"), (54, "以國觀邦", "以國觀國"), (61, "大邦者", "大國者"), (61, "以下小邦", "以下小國"),
       (61, "則取小邦", "則取小國"), (61, "則取大。", "則取大國。"), (62, "不日以求得", "不曰以求得"), (65, "故以智治，", "故以智治國，"), (65, "之賊也；", "國之賊；"), (65, "亦稽式也", "亦稽式"), (65, "恒知稽式", "常知稽式"),
       (74, "，有司殺者殺", "常有司殺者殺"), (74, "夫代司殺者，", "夫代司殺者殺，"), (74, "是代大匠斲", "是謂代大匠斲"), (75, "以其上之有為，是以難治", "以其上之有為，是以難治"), (76, "故：", "故"), (78, "受邦之不祥", "受國不祥"),
       (32, "樸雖小天下", "樸雖小，天下"), (22, "「曲則全者", "曲則全者"), (24, "「餘食、贅行」", "餘食贅行"), (24, "其在道也，曰", "其在道也，曰")]


def raw_stream(files, swap=False):
    """An edition with its small print in ( ); Heshang Gong's file gives the second half of each double column first."""
    t = "".join(l.replace("¶", "") for f in files for l in f.read_text(encoding="utf-8").split("\n") if not l.startswith(("#", "<pb", "　　")))
    if swap:
        t = re.sub(r"\(([^()/]*)/([^()/]*)\)", r"(\2\1)", t)
    return t.replace(")(", "").replace("/", "").replace("　", "")


def graphs(raw, cj):
    """(the graphs of the main text, their places in the raw stream)"""
    out, at, depth = [], [], 0
    for i, c in enumerate(raw):
        if c == "(":
            depth = 1
        elif c == ")":
            depth = 0
        elif not depth and cj(c):
            out.append(c)
            at.append(i)
    return "".join(out), at


def editions(K, key):
    """{siglum: (files, swap)}"""
    if key.startswith("DJ"):
        return {"王": ([K / "KR5c0073--Wang-Bi" / f"KR5c0073_00{i}.txt" for i in (1, 2, 3, 4)], False),
                "河": ([K / "KR5c0065--Heshang-Gong" / f"KR5c0065_00{i}.txt" for i in (1, 3)], True), "傅": ([K / "KR5c0046--Fu-Yi" / "KR5c0046_000.txt"], False)}
    i = int(key[2]) - 1
    return {"鄭": ([K / "KR1d0054--Liji-Zheng-Xuan" / f"KR1d0054_00{2 + i}.txt"], False),
            "疏": ([K / "KR1d0053--Liji-zhushu" / f"KR1d0053_0{j}.txt" for j in (("06", "07", "08"), ("09", "10"))[i]], False), "陳": ([K / "KR1d0059--Chen-Hao" / "KR1d0059_002.txt"], False)}


def laozi(K, cj, same):
    """{chapter: [(line, notes)]} of the received text."""
    align, eq = aligner(same)
    W = {k: graphs(raw_stream(*v), cj)[0] for k, v in editions(K, "DJ").items()}
    pos, out, used = dict.fromkeys(W, 0), {}, set()
    for n in range(1, 82):
        L = tls_lines(K / "KR5c0057--Daodejing-TLS" / f"KR5c0057_{n:03}.txt")
        a, res = "".join(map(cj, L)), {}
        for k in W:
            got, ins, end = align(a, W[k][pos[k]:pos[k] + (len(a) * 9 + 400 if k == "王" else len(a) * 2 + 200)])
            res[k] = got, ins
            pos[k] += end
        i, rows = 0, []
        for l in L:
            new, notes = "", []
            for g in l:
                if not cj(g):
                    new += g
                    continue
                r = {k: res[k][0][i] for k in W}
                x = {k: v if len(v) <= 4 else "" for k in W for v in [res[k][1].get(i + 1, "")]}
                t, w = g, r["王"]
                if not eq(g, w or "〇") and any((w == r[o]) or (w and r[o] and eq(w, r[o])) for o in "河傅"):
                    t = w
                    notes.append(f"底 {w or '∅'}→{g}")
                by = {}
                for k, v in r.items():
                    if v != t and not (v and t and eq(v, t)):
                        by.setdefault(f"{t or '∅'}→{v or '∅'}", []).append(k)
                new += t
                if x["王"] and any(x["王"] == x[o] for o in "河傅"):
                    new += x["王"]
                    notes.append(f"底 {x['王']}→∅")
                else:
                    for k, v in x.items():
                        if v and k != "王":
                            by.setdefault(f"∅→{g}{v}", []).append(k)
                notes += [f"{''.join(v)} {k}" for k, v in by.items()]
                i += 1
            for q, (c, x, y) in enumerate(FIX):
                if c == n and (new == x if not y else x in new):
                    new = new.replace(x, y, 1)
                    used.add(q)
            if cj(new):
                rows.append((new, "; ".join(notes)))
        out[n] = rows
    left = [FIX[q] for q in range(len(FIX)) if q not in used]
    return out, left


# the Tan gong: TLS prints emendations here; the three editions agree against it: (key, section, TLS, received)
RESTORE_TG = [("TG1", "34", "不誠禮於", "不誠於"), ("TG1", "44", "喪顏淵也", "喪顏淵"), ("TG1", "63", "夫二人相", "二夫人相"), ("TG1", "92", "吾從若斧", "從若斧"), ("TG2", "15", "旗識識之", "旗識之"),
              ("TG2", "15", "是月也", "是日也"), ("TG2", "17", "所以難言", "所難言"), ("TG2", "20", "反服之有", "反服之禮之有"), ("TG2", "31", "亡君之疾", "忘君之疾"), ("TG2", "56", "使子貢問", "使子路問"),
              ("TG2", "59", "贏博", "嬴博"), ("TG2", "59", "住而觀", "往而觀"), ("TG2", "62", "餓者揚其目", "揚其目"), ("TG2", "74", "天久不雨", "天則不雨")]  # the last: at its second place only
# slips of the punctuation (no graph is touched)
MEND_TG = [("－為榆沈", "為榆沈"), ("子皋「曰", "子皋曰")]


def tangong(K, key):
    """[(section, clause line, note)] of one half of the Tan gong."""
    out, sec, drought = [], None, 0
    for l in tls_lines(K / "KR1d0052--Liji-TLS" / f"KR1d0052_00{2 + int(key[2])}.txt"):
        m = re.match(r"[34]\.(\d+)", l)
        if m:
            sec, l = m.group(1), l[m.end():].strip()
        for a, b in MEND_TG:
            l = l.replace(a, b)
        note = ""
        for k, n, a, b in RESTORE_TG:
            if (k, n) == (key, sec) and a in l:
                drought += n == "74"
                if drought == 1:
                    continue
                l, note = l.replace(a, b), f"底 {b}→{a}"
        out.append((sec, l, note))
    return out


def chunks(K, key, parts, cj, same):
    """For each part (a chapter, a section: its graphs) and each edition: (graph per graph, insertions, the raw text with the commentary)."""
    align, eq = aligner(same)
    out = [{} for _ in parts]
    for k, v in editions(K, key).items():
        raw = raw_stream(*v)
        g, at = graphs(raw, cj)
        pos = 0
        if k == "陳" and key == "TG2":
            pos = g.index("君之適長殤")
        if key == "DJ2":
            pos = [m.start() for m in re.finditer("上德不德", g)][0]
        for i, a in enumerate(parts):
            wide = len(a) * (9 if k in "王疏" else 2) + (400 if k in "王疏" else 200)
            got, ins, end = align(a, g[pos:pos + wide])
            if k == "鄭" and sum(bool(x) and eq(x, y) for x, y in zip(got, a)) < .8 * len(a):  # a leaf of the Sibu congkan print is lacking (TG2 46–48)
                out[i][k] = (list(a), {}, "(lacking: a missing leaf)")
                continue
            stop = pos + end
            nxt = at[stop] if stop < len(at) else len(raw)
            out[i][k] = (got, ins, raw[at[pos]:nxt] if pos < len(at) else "")
            pos = stop
    return out, eq
