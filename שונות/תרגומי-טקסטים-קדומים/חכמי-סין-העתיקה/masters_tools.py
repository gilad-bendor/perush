#!/usr/bin/env python3
"""masters_tools.py – the corpus tool of `חכמי-סין-העתיקה/` (the Masters: the Zhuangzi, the seven Inner Chapters; the Daodejing; the Liji's Tan gong).
A thin layer over `../שירי-הדרום-של-סין/chu_tools.py`: the draft format, compile, verify, build, lexmap, conc and grep are its own.

Usage (from any directory; KEY = ZZ1 … ZZ7, DJ1, DJ2, TG1, TG2, or `all`; the labels of DJ are <chapter>.<line>, of TG <section>.<line>):
    python3 -I -B masters_tools.py convert                 # rebuild base.tsv from sources/ (committed: rarely needed)
    python3 -I -B masters_tools.py units                   # lines, graphs, how much is drafted
    python3 -I -B masters_tools.py lines KEY [FROM [TO]]   # the text, the variants, new graphs in Unihan. No Hebrew, no translation
    python3 -I -B masters_tools.py text KEY [FROM [TO]]    # the text and the variants only
    python3 -I -B masters_tools.py comm KEY FROM [TO] [guo|cheng|lin …]  # the old commentaries at these lines (Chinese only): Guo Xiang (3rd c.) with
                                                           #   Lu Deming's glosses (6th–7th c.), Cheng Xuanying (7th c.), Lin Xiyi (13th c.)
                                                           #   DJ and TG: `comm KEY CHAPTER [TO] [河|王|傅 / 鄭|疏|陳]` prints the edition's text of the chapter or section with its commentary:
                                                           #   Heshang Gong, Wang Bi (3rd c.), Fu Yi (7th c., text only); Zheng Xuan (2nd c.), Kong Yingda (7th c.), Chen Hao (14th c.)
    python3 -I -B masters_tools.py modern KEY FROM [TO]  # DJ, TG: Legge 1891 / 1885 (the Tan gong: the whole half); refused in the same way
    python3 -I -B masters_tools.py modern KEY FROM [TO] [eno|mair|giles]  # rank 3: refused while a line of the range is undrafted
    python3 -I -B masters_tools.py conc REGEX [--blind]    # every occurrence, with our Hebrew (--blind: without it)
    python3 -I -B masters_tools.py grep REGEX | lexmap [KEY …] | compile KEY FILE | verify KEY|all [--strict] | build | selftest
The draft format: see chu_tools.py. The base's paragraph and Guo Qingfan's page stand in base.tsv, columns 5–6.
"""
import collections
import difflib
import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "sources"
_spec = importlib.util.spec_from_file_location("chu_tools", HERE.parent / "שירי-הדרום-של-סין" / "chu_tools.py")
chu = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(chu)
bare, cj, P, E = chu.bare, chu.cj, chu.P, chu.E

_spec = importlib.util.spec_from_file_location("masters_editions", HERE / "masters_editions.py")
ed = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ed)

F = "1-הפרקים-הפנימיים-של-גואנג-דזה"
F2, F3 = "2-ספר-הדרך-והמעלה", "3-טאן-גונג"
KEYS = {  # key: (folder, base file, Cheng's files, Lin's files, Hebrew title)
    "ZZ1": (F, "001", ["001"], ["001"], "פרק א: לשוטט באין דאגה (逍遙遊)"),
    "ZZ2": (F, "002", ["002", "003"], ["002", "003"], "פרק ב: דיון בהשוואת הדברים (齊物論)"),
    "ZZ3": (F, "003", ["004"], ["004"], "פרק ג: העיקר בהזנת החיים (養生主)"),
    "ZZ4": (F, "004", ["005"], ["005", "006"], "פרק ד: בין בני האדם, בתוך הדור (人間世)"),
    "ZZ5": (F, "005", ["006"], ["007"], "פרק ה: האות של מעלה מלאה (德充符)"),
    "ZZ6": (F, "006", ["007", "008"], ["008", "009"], "פרק ו: המורה הגדול, האב (大宗師)"),
    "ZZ7": (F, "007", ["009"], ["010"], "פרק ז: להיענות, לריבונים ולמלכים (應帝王)"),
    "DJ1": (F2, "", [], [], "החלק הראשון: הדרך (פרקים 1–37)"),
    "DJ2": (F2, "", [], [], "החלק השני: המעלה (פרקים 38–81)"),
    "TG1": (F3, "", [], [], "החלק הראשון (檀弓上)"),
    "TG2": (F3, "", [], [], "החלק השני (檀弓下)"),
}
NAMES = "逍遙遊 齊物論 養生主 人間世 德充符 大宗師 應帝王".split()
# places where the base cuts a clause wrongly or doubles a sign (no graph is touched)
MEND = [("其溺之所為\n之，", "其溺之所為之，"), ("奚必知代而心自取者\n有之？", "奚必知代而心自取者有之？"), ("有右，，", "有右，"), ("全牛\n也。", "全牛也。"),
        ("未可動\n也，\n而況諸侯乎！", "未可動也，\n而況諸侯乎！"), ("名之曰\n日漸之德\n不成，\n而況大德乎！", "名之曰日漸之德不成，\n而況大德乎！"), ("（之）", "之"),
        ("彼為己，以其知\n得其心，以其心\n得其常心，", "彼為己，\n以其知得其心，\n以其心得其常心，"), ("唯松柏獨也\n在冬夏青青；", "唯松柏獨也在，\n冬夏青青；"),
        ("孰知死生存亡\n之一體者，", "孰知死生存亡之一體者，"), ("且夫物不勝天\n久矣，\n吾又何惡焉！", "且夫物不勝天久矣，\n吾又何惡焉！"), ("吾師乎！𩐋\n萬物", "吾師乎！\n𩐋萬物"),
        ("大浸稽天而不溺，大旱", "大浸稽天而不溺，\n大旱"), ("粃穅，將猶陶鑄堯舜者也，孰肯", "粃穅，\n將猶陶鑄堯舜者也，\n孰肯"), ("其臥徐徐，\n其覺于于；", "其臥徐徐，其覺于于；"),
        ("今一朝而鬻技百金，\n", "今一朝而鬻技百金，\n"), ("謀曰：「『", "謀曰：『")]
# the base prints a modern emendation in silence; all the transmitted editions agree against it, and we translate them: (base, transmitted)
RESTORE = [("曰：\n「鵬之徙", "諧之言曰：\n「鵬之徙"), ("觀者如巿", "觀者如市"), ("形骸有聾瞽哉", "形骸有聾盲哉"), ("自喻則知之", "自知則知之"), ("有論，有議，", "有倫，有義，"), ("仁常而不周", "仁常而不成"),
           ("且苟為悅賢", "若殆為人菑夫！\n且苟為悅賢"), ("以傴拊人之民", "以下傴拊人之民"), ("若一汝志", "若一志"), ("吉祥止矣", "吉祥止止"), ("萬物之所化也", "萬物之化也"),
           ("寡有不道以成懽", "寡不道以懽成"), ("其大蔽數千牛", "其大蔽牛"), ("將隱芘其所藾", "隱將芘其所藾"), ("足以自反邪", "不足以自反邪"), ("不志其所始", "不忘其所始"), ("其心忘，", "其心志，"),
           ("徇名失己", "行名失己"), ("不震不止", "不震不正"), ("紛而封戎", "紛而封哉")]


def one(p):
    return p.read_text(encoding="utf-8")


def tls(key):
    """The base's lines of a key of the Zhuangzi: [(label, text, paragraph, page)]: the base's clause lines; a bare speech opening and a line of one or two graphs join the next line."""
    t = one(SRC / "Kanripo" / "KR5c0126--Zhuangzi-TLS" / f"KR5c0126_{KEYS[key][1]}.txt")
    t = re.sub(r"<pb:[^>]*>", "", t).replace("¶", "")
    para, page = "", ""
    lines = []
    for l in t.split("\n"):
        m = re.match(r"# src: ZHUANG ([\d.]+); (?:Guo Qingfan:? ?([\d.\-]+))?", l)
        if m:
            para, page = m.group(1), m.group(2) or ""
        elif l.strip() and not l.startswith(("#", "**")):
            lines.append([l.strip(), para, page])
    for a, b in MEND + RESTORE:
        s = "\n".join(x[0] for x in lines)
        if a in s:
            i, n = s[:s.index(a)].count("\n"), a.count("\n")
            old = lines[i:i + n + 1]
            joined = "\n".join(x[0] for x in old).replace(a, b, 1)
            lines[i:i + n + 1] = [[x, old[0][1], old[0][2]] for x in joined.split("\n")]
    return [(str(i + 1), a, b, c) for i, (a, b, c) in enumerate(join(lines))]


def join(lines):
    """A bare speech opening and a clause of one or two graphs join their neighbour."""
    out = []
    for x in lines:
        if out:
            p, n, m = out[-1][0], len(cj(out[-1][0])), len(cj(x[0]))
            opening = bool(re.search(r"曰：$", p)) and n <= 5
            short = n <= 2 and not re.search(r"[。？！；」：]$", p)
            chain = n <= 6 and m <= 2 and re.search(r"[，、]$", p) and all(len(cj(q)) <= 2 for q in re.split("[，、；]", p) if q)
            if (opening or short or chain) and n + m <= 16:
                out[-1][0] = p + x[0]
                if "→" in x[1]:  # the variants of a joined line (DJ)
                    out[-1][1] = "; ".join(filter(None, (out[-1][1], x[1])))
                continue
        out.append(list(x))
    return out


def sbck():
    t = "".join(one(SRC / "Kanripo" / "KR5c0051--Zhuangzi" / f"KR5c0051_00{i}.txt") for i in (1, 2, 3))
    return plain(t)


def plain(t):
    raw = "".join(l.replace("¶", "") for l in t.split("\n") if not l.startswith(("#", "<pb"))).replace("　", "")
    return raw.replace(")(", "").replace("/", "")


def chapter(whole, i):
    """The part of an edition in one string that holds chapter i (found by the chapters' headings)."""
    num = "一二三四五六七八"
    marks = [m.start() for n in num[:7] for m in list(re.finditer(rf"[遊㳺逰游論主世符師王]第{n}(?=\()", whole))[:1]]
    marks.append(len(whole))
    t = whole[marks[i - 1] + 3:marks[i]]
    return re.sub(r"[莊荘]子[內内]篇\w{2,4}$|[內内]篇\w{2,4}$|南華[眞真]經卷第\w.*$|莊子注[巻卷]\w.*$", "", t)


def witnesses(key):
    i = int(key[2])
    wy = plain("".join(one(SRC / "Kanripo" / "KR5c0138--Guo-Xiang" / f"KR5c0138_00{j}.txt") for j in (1, 2, 3)))
    w = one(next((SRC / "Wikisource-zh--Zhuangzi").glob(f"{i}-*.txt")))
    w = re.sub(r"\{\{另\|([^|}]*)\|[^}]*\}\}", r"\1", w)
    w = re.sub(r"\{\{[Hh]eader.*?\n\}\}|\{\{PD.*?\}\}|\{\{footer.*?\}\}", "", w, flags=re.S | re.I)
    w = re.sub(r"<ref.*?</ref>|<[^>]*>|\{\{[^}]*\}\}|\[\[[^\]]*\]\]|==+.*?==+", "", w, flags=re.S)
    c = "".join(l.replace("¶", "") for j in KEYS[key][2] for l in one(SRC / "Kanripo" / "KR5c0139--Cheng-Xuanying" / f"KR5c0139_{j}.txt").split("\n")
                if l.strip("¶") and not l.startswith(("#", "<pb", "　")))
    return {"郭": re.sub(r"\([^)]*\)", "", chapter(sbck(), i)), "庫": re.sub(r"\([^)]*\)", "", chapter(wy, i)), "成": c, "維": w}


def compose(key):
    """The rows of base.tsv of a key of the Daodejing or the Tan gong."""
    K, rows = SRC / "Kanripo", []
    if key[:2] == "DJ":
        text, left = ed.laozi(K, cj, chu.zhou.same)
        if left:
            raise SystemExit(f"masters_editions.FIX: not used {left}")
        for n in (range(1, 38) if key == "DJ1" else range(38, 82)):
            for i, (t, note, _) in enumerate(join([[a, b, ""] for a, b in text[n]])):
                rows.append((key, f"{n}.{i + 1}", t, note, str(n), ""))
        return rows
    parts = collections.OrderedDict()
    for sec, l, note in ed.tangong(K, key):
        parts.setdefault(sec, []).append([l, note, ""])
    parts = {s: join(v) for s, v in parts.items()}
    got, eq = ed.chunks(K, key, ["".join(cj(x[0]) for x in v) for v in parts.values()], cj, chu.zhou.same)
    for (sec, v), res in zip(parts.items(), got):
        i = 0
        for n, x in enumerate(v):
            by = {}
            for g in cj(x[0]):
                for k, (r, ins, _) in res.items():
                    if not (r[i] and eq(g, r[i])):
                        by.setdefault(f"{g}→{r[i] or '∅'}", []).append(k)
                    if len(ins.get(i + 1, "")) in (1, 2, 3):
                        by.setdefault(f"∅→{g}{ins[i + 1]}", []).append(k)
                i += 1
            rows.append((key, f"{sec}.{n + 1}", x[0], "; ".join([x[1]] * bool(x[1]) + [f"{''.join(v)} {k}" for k, v in by.items() if len(v) > 1 or v == ["陳"]]), sec, ""))
    return rows


def cmd_convert():
    rows = []
    for key in KEYS:
        if key[:2] != "ZZ":
            got = compose(key)
            rows += got
            print(key, len(got), "lines", sum(len(cj(r[2])) for r in got), "graphs", sum(1 for r in got if r[3]), "lines with a variant")
            continue
        rs = tls(key)
        whole = "".join(cj(r[1]) for r in rs)
        notes = collections.defaultdict(list)
        for w, t in witnesses(key).items():
            t = "".join(c for c in t if c in "⬤" or cj(c))
            hole = t.replace("⬤", "〇")
            for a, b, x, y in chu.zhou.differences(whole, hole):
                if "〇" in y or len(y) > 6 or len(x) > 6:
                    continue
                notes[a].append(f"{w} {x or '∅'}→{y or '∅'}")
        pos = 0
        for lab, t, para, page in rs:
            size = len(cj(t))
            got = collections.OrderedDict()
            for a in sorted(notes):
                if pos <= a < pos + size:
                    for v in notes[a]:
                        got.setdefault(v[2:], []).append(v[0])
            mine = [f"底 {cj(a)}→{cj(b)}" for b, a in RESTORE if cj(a)[:len(cj(t))] in cj(t) and cj(a)[:4] in cj(t)]
            rows.append((key, lab, t, "; ".join(mine + ["".join(v) + " " + k for k, v in got.items()]), para, page))
            pos += size
        print(key, len(rs), "lines", len(whole), "graphs", sum(1 for r in rows if r[0] == key and r[3]), "lines with a variant")
    chu.BASE.write_text("".join("\t".join(r) + "\n" for r in rows), encoding="utf-8")


def base(key=None):
    return [tuple(l.split("\t")[1:4]) for l in one(chu.BASE).splitlines() if l.split("\t")[0] == key]


# ---- the commentaries, at a line -------------------------------------------------------------------------------------------
def blocks(key, who):
    """[(text graphs, note)] of one commentary in the order of the text."""
    if who == "guo":
        t = chapter(sbck(), int(key[2]))
        parts = re.findall(r"([^()]*)\(([^)]*)\)", t)
        return [(cj(a), b) for a, b in parts]
    d, i = {"cheng": ("KR5c0139--Cheng-Xuanying", 2), "lin": ("KR5c0128--Lin-Xiyi", 3)}[who]
    out, text, note = [], "", ""
    for j in KEYS[key][i]:
        for l in one(SRC / "Kanripo" / d / f"{d[:8]}_{j}.txt").split("\n"):
            l = l.replace("¶", "")
            if not l.strip() or l.startswith(("#", "<pb")):
                continue
            if l.startswith("　"):
                note += l.strip("　")
            else:
                if note:
                    out.append((cj(text), note)); text = note = ""
                text += l
    return out + [(cj(text), note)]


def cmd_comm(key, a, b, who):
    if key[:2] != "ZZ":
        return cmd_comm2(key, a, b, who)
    rows = base(key)
    whole = "".join(cj(r[1]) for r in rows)
    pos, at = 0, {}
    for r in rows:
        at[r[0]] = (pos, pos + len(cj(r[1]))); pos += len(cj(r[1]))
    lo, hi = at[a][0], at[b or a][1]
    for w in who or ["guo", "cheng", "lin"]:
        bl = blocks(key, w)
        t, ends = "", []
        for x, n in bl:
            t += x; ends.append((len(t), n, len(x)))
        a2 = {}
        for m in difflib.SequenceMatcher(None, t, whole, autojunk=False).get_matching_blocks():
            for k in range(m.size):
                a2[m.a + k] = m.b + k
        print(f"==== {w}")
        for (end, n, size) in ends:
            got = [a2[k] for k in range(max(0, end - max(size, 1)), end) if k in a2]
            if got and max(got) >= lo and min(got) < hi:
                f = next((l for l, (p, q) in at.items() if p <= max(got) < q), "?")
                print(f"  [to {f}] {n}")


ENO = {"ZZ1": ("Chapter 1", "Chapter 2")}


def cmd_comm2(key, a, b, who):
    """DJ, TG: an edition's text of a chapter or section with its commentary."""
    parts = collections.OrderedDict()
    for l in one(chu.BASE).splitlines():
        r = l.split("\t")
        if r[0] == key:
            parts[r[4]] = parts.get(r[4], "") + cj(r[2])
    got, _ = ed.chunks(SRC / "Kanripo", key, list(parts.values()), cj, chu.zhou.same)
    for sec, res in zip(parts, got):
        if int(a) <= int(sec) <= int(b or a):
            for k in res:
                if not who or k in who:
                    print(f"[{sec}] {k}: {res[k][2]}")


def cmd_modern2(key, a, b):
    done = {e["label"] for e in chu.parse(key) if e["heb"]}
    want = [r[0] for r in base(key) if key[:2] == "TG" or int(a) <= int(r[0].split(".")[0]) <= int(b or a)]
    if any(l not in done for l in want):
        raise SystemExit("refused: rank 3 opens only for lines that are drafted (the Tan gong: only when the whole half is)")
    if key[:2] == "TG":
        t = one(SRC / "Legge-1885--Li-Ki" / "than-kung.txt")
        print(t[:t.index("Section II. Part I")] if key == "TG1" else t[t.index("Section II. Part I"):])
        return
    t = one(SRC / "Legge-1891--Tao-Teh-King" / "pg216.txt")
    at, last = {}, 0
    for n in range(1, 82):
        for r in (rf"(?m)^(?:Ch\. )?{n}\. 1\. ?", rf"(?m)^{n}\. "):
            m = re.compile(r).search(t, last)
            if m:
                at[n] = last = m.start()
                break
    for n in range(int(a), int(b or a) + 1):
        print(t[at[n]:min([v for k, v in at.items() if k > n] or [at[n] + 1500])] if n in at else f"{n}: not found")


def cmd_modern(key, a, b, who):
    if key[:2] != "ZZ":
        return cmd_modern2(key, a, b)
    done = {e["label"] for e in chu.parse(key) if e["heb"]}
    rows = base(key)
    labs = [r[0] for r in rows]
    i, j = labs.index(a), labs.index(b or a)
    if any(l not in done for l in labs[i:j + 1]):
        raise SystemExit("refused: rank 3 opens only for lines that are drafted")
    n = int(key[2])
    f, x, y = i / len(rows), (j + 1) / len(rows), 0.04
    for w in who or ["eno"]:
        if w == "eno":
            t = one(SRC / "Eno-2019--Zhuangzi-Inner-Chapters" / "eno.txt")
            heads = [m.start() for m in re.finditer(r"(?m)^\f?\s*(?:Chapter|CHAPTER) [1-7]\b(?!.*…)", t)]
        elif w == "giles":
            t = one(SRC / "Giles-1889--Chuang-Tzu" / "pg59709.txt")
            heads = [m.start() for m in re.finditer(r"(?m)^CHAPTER [IVX]+\.", t)]
        else:
            t = one(SRC / "Mair-1994--Zhuangzi-notes" / "spp048.txt")
            heads = []
        if len(heads) < 7:
            print(f"{w}: no chapters found ({len(heads)}): use grep in the file"); continue
        c = t[heads[n - 1]:heads[n] if len(heads) > n else heads[n - 1] + 80000]
        print(f"==== {w} (cut by proportion: the place is approximate)\n" + c[int(max(0, f - y) * len(c)):int(min(1, x + y) * len(c))])


# ---- the checks ------------------------------------------------------------------------------------------------------------
SMALL = set("之而以其夫乎於于也矣焉哉者曰為乃則且所與歟邪耶故諸耳已爾兮")
W = r"(?<![א-ת׳])"
TERMS = [  # both ways: the Chinese word demands its Hebrew, the Hebrew word its Chinese. An exception: `[היתר: 天]` in a bullet, with the reason
    ("天", "天", P + r"(?:שמים|שמי)" + E),
    ("德", "德", W + r"ו?(?:ש|כש)?[לבמכ]?ה?(?:מעלה|מעלות|מעלתי|מעלתך|מעלת(?:ו|ם|ן|נו|כם|ה)?)" + E),
    ("魂", "魂", W + r"[ושהבלכמ]{0,3}נפש(?:ו|ם|ות|ותיהם)?" + E), ("魄", "魄", P + r"נשמ(?:ה|ות|ת)" + E),
    ("氣", "氣", r"נשימ"),     ("龍", "龍", r"דרקו[ןנ]"), ("鬼", "鬼", r"רוח(?:ות)?־ה?מת"),
]
ONEWAY = [("是非", "是非", r"זה.*לא זה"),   # the Chinese word demands one of its Hebrew forms (key words; the table is argued in renderings.md §2)
    ("天下", "天下", r"תחת השמים"), ("萬物", "萬物", r"עשרת אלפי (?:הדברים|דברים)"), ("神", "神", r"רוח"), ("道", "道", r"דר[כך]"), ("心", "心", r"(?:לב|ליב)"),
    ("知", "知", r"דע|יד[ו]?ע|ידיע"), ("忘", "忘", r"שו?כ[וי]?ח|נשתכח"), ("夢", "夢", r"חו?לו?[םמ]"), ("聖", "聖", r"חו?כמ|חכם"), ("真", "真", r"אמית|אמת"), ("化", "化", r"הו?פו?[ךכ]|היפו[ךכ]"),
    ("遊", "遊", r"שוטט|שיטוט"), ("形", "形", r"צור(?:ה|ת|ות)"), ("命", "命", r"צו(?![א-ת])|צו[וי]|ציו|צוו"), ("仁", "仁", r"אנושיות"), ("義", "義", r"יושר"), ("禮", "禮", r"טקס"),
    ("名", "名", r"שמ(?:[והםןך]|ות(?:יהם|יו)?|ו|ה)?(?![א-ת])|(?<![א-ת])ו?[בהלכמש]?ה?שם(?![א-ת])"), ("實", "實", r"ממש|פרי|פירות"), ("用", "用", r"תועלת|שימוש|שתמש|לשמש|משמש|מועיל"), ("虛", "虛", r"ריק|רוקנ|רוקן"),
    ("死", "死", r"מת|מות|מית|מוו"), ("物", "(?<![萬生])物", r"דבר"), ("明", "明(?!日)", r"בהיר"), ("吾喪我", "吾喪我", r"איבדתי אותי"), ("大塊", "大塊", r"הגוש הגדול"),
]
LIJI_WORDS = {"天下", "仁", "義", "禮", "心", "死", "聖", "忘", "夢", "真"}   # the only key words of the Zhuangzi that bind the Tan gong too: there 名, 用, 明, 命, 道 ... are everyday words
NEVER = [r for r in chu.NEVER if "ארבעת" not in r[0]] + [
    (P + r"(?:הבל|הבלים|הבלי)" + E, "Ecclesiastes' word"), (r"רעות רוח|רעיון רוח|תחת השמש|יתרון", "Ecclesiastes' words"),
    (W + r"ו?[בהלמ]?ה?(?:זן|זרימה|אנרגיות?|הרמוניה|הרמוני|מודעות|ספונטני|ספונטניות|(?<!גונג )טאו|(?<!האדון )(?<!ג׳י )דאו|מדיטציה|הארה|איזון|אגו|קוסמוס|יקום|טבעיות)" + E, "the modern lexicon of \"Taoism\""),
    (W + r"ו?[בלמ]?ה(?:אני|עצמי|טבע)" + E, "never: 我 is `אני`, `אותי`; 天 is `השמים`"), (r"איש רוח(?![א-ת])|איש הרוח(?![א-ת])|אנשי הרוח", "'an intellectual' / Hosea 9:7"),
    (P + r"(?:תוהו|תהו|כאוס)" + E, "never: 渾沌 is a name"), (P + r"(?:תכלית)" + E, "Job's word"),
]
GATED = [(P + r"(?:נחש|נחשים|נחשי)" + E, "蛇", "נחש only for 蛇"), (P + r"(?:קורבן|קרבן|זבח)" + E, "祭|祀|尸祝|牲|虞|禘|禱|繹|襚", "only for a sacrifice word"), (P + r"סגולה" + E, "(?!)", "never: 德 is `מעלה`")]
TRAPS = [t for t in chu.TRAPS if "לאן" not in t[0] and "misheard" not in (t[1] or "") and "one-syllable" not in (t[1] or "")] + [
    (r"(?<![א-ת֑-ׇ])(?:יו|יי|הו|יאו|שון|לו־|לינג|וו|וויי|יהה|יה)(?![א-ת֑-ׇ])", "a one-syllable name: vocalize"),
    (r"שלוש בבוקר|(?<![א-ת])קו השמים|(?<![א-ת])קו הרקיע", "'3 a.m.' / 'the skyline'"),
    (r"אלפי מילים|(?<![א-ת])[ובלמ]?הביצות(?![א-ת])|שבביצה|(?<![א-ת])כפה(?![א-ת])|בערותם|מאין יש|(?<![א-ת])[ו]?משכן את|אין־סוף|חיק בגד", "heard as another word (review of ZZ1–ZZ2)"),
    (r"(?<![א-ת])ו?השם(?= (מטלטל|הוא|–)|[.,?!]|$)|(?<![א-ת])שם ו(ממש|על פרסום)|(?<![א-ת])אחד את (רצונ|נשימת)|(?<![א-ת])בביצה|(?<![א-ת])ולהבה|לצומת|דיבורים ערומים|תהיה הפיכה|> הקרבה|(?<![א-ת])כלה את|נושא של|> היה ריק|קשרו .*קשר", "heard as another word (review of ZZ3, ZZ4, ZZ7)"),
    (r"לו תואר(?! פנים)|והישן לא|באת בימים|החוזה דבק|הנישא מכול|את הבודד|הולכים אחרי זה", "heard as another word (review of ZZ5, ZZ6)"),
    (r"הוא היום ה|(?<![א-ת])ומארב|(?<![א-ת])מפעל|(?<![א-ת])שכרוחות|(?<![א-ת])למדבר(?![א-ת])|כשפה אל|להצטנן|(?<![א-ת])פורש(?![א-ת])|מזוותים|חוסר פחד של ממש", "heard as another word (the last reader)"),
    (r"שליט ישן|מארח ישן|על שערו|(?<![א-ת])ו?ה?מוהל(?![א-ת])|(?<![א-ת])ה?סטייה|אשא עיני|עד הלום|(?<![א-ת])לשבת באבל|לב לבן|(?<![א-ת])ו?תפלה(?![א-ת])|(?<![א-ת])ל?העברים|כאילו ישנה|חוזרים לבכות|דקותם|בלי עסקים|לקשור קשרים|נכנס אל צבא|מחיים את חייהם|לא דומה לכלום|ביום המיתה|לדעת את הזכר", "heard as another word (Round 16 run 5)"),
    (r"(?<![א-ת])הסכם(?![א-ת])|(?<![א-ת])ו?[בל]?[כש]?במזל[וה](?![א-ת])|עוד כז(?:ה|את)(?![א-ת])|(?<![א-ת])ו?(?:י|ת)ינגעו?(?![א-ת])|נגמר בלב", "'an agreement' / 'in his zodiac sign' / 'one more like this' / 'be touched' / 'ended in the heart' (batch C2)"),
]


def check(key, e, tabs):
    out = chu._check(key, e, tabs)
    t, h = cj(e["src"] or ""), re.sub(r"[\[\]*?()]", "", bare(e["heb"]))
    ok = {x for l in e["body"] for x in re.findall(r"\[היתר: ([^\]]+)\]", l)}
    for name, zh, he in ONEWAY:
        if key[:2] == "TG" and name not in LIJI_WORDS:
            continue
        if name not in ok and re.search(zh, t) and not re.search(he, h):
            out.append(f"key word {name}: its Hebrew is missing")
    return out


def cmd_selftest():
    e = lambda src, heb: {"label": "1", "src": src, "heb": heb, "body": ['- **פירוק:** x']}
    ok = lambda src, heb: not check("ZZ1", e(src, heb), [("堯", ["יאו"])])
    assert ok("天地一指也，", "השמים והארץ הם אצבע אחת,") and not ok("天地一指也，", "הטבע הוא אצבע אחת,")
    assert ok("今者吾喪我，", "עכשיו אני איבדתי אותי,") and not ok("今者吾喪我，", "עכשיו איבדתי את האני,")
    assert not ok("道通為一。", "הטאו עושה אותם אחד.") and ok("道通為一。", "הדרך מחברת אותם לאחד.")
    assert not ok("堯問，", "הוא שאל,") and ok("堯問，", "יָאוֹ שאל,") and not ok("朝三", "שלוש בבוקר")
    assert not ok("澤雉", "פסיון הביצות") and ok("澤雉", "פסיון הַבִּצּוֹת") and ok("以", "אלפי מיל, בכפו")
    assert not ok("名", "השם הוא האורח") and ok("名", "שֵׁם הוא האורח") and ok("名", "השם לזה: להוסיף")
    assert not ok("順物", "הסכם לדברים") and ok("順物", "הַסְכֵּם לדברים") and not ok("幸能", "ובמזלו יכול") and not ok("猶若是", "עוד כזה!") and ok("猶若是", "עדיין כזה!")
    assert not ok("舊君", "שליט ישן") and not ok("倚門", "נשען על שערו") and ok("倚門", "נשען על השער שלו")
    tg = lambda src, heb: not check("TG1", e(src, heb), [("孔子", ["מורה קונג"])])
    assert tg("用", "לקח") and not ok("用", "לקח") and not tg("禮", "מנהג") and tg("禮", "הטקס") and not tg("孔子", "הוא אמר") and tg("虞", "קורבן ההרגעה") and not tg("飲", "קורבן")
    n = {k: len(base(k)) for k in KEYS if k[:2] == "ZZ"}
    assert n == {k: len(tls(k)) for k in n} and sum(n.values()) > 2400, n
    assert {k: len(base(k)) for k in ("DJ1", "DJ2", "TG1", "TG2")} == {"DJ1": 499, "DJ2": 581, "TG1": 916, "TG2": 907}
    print("selftest: OK", n, sum(n.values()))


def setup():
    chu.HERE, chu.KEYS, chu.BASE, chu.BREATH, chu.SMALL = HERE, {k: (v[0], v[1], "", v[4]) for k, v in KEYS.items()}, HERE / "base.tsv", "", SMALL
    chu.PROJECTS = {d: [k for k in KEYS if KEYS[k][0] == d] for d in (F, F2, F3)}
    chu.base, chu.tls, chu.wang = base, tls, lambda key, full=False: {}
    chu.TERMS, chu.NEVER, chu.GATED, chu.TRAPS = TERMS, NEVER, GATED, TRAPS
    if chu.check is not check:
        chu._check, chu.check = chu.check, check


def main(a):
    setup()
    cmd, rest = (a[0] if a else ""), [x for x in a[1:] if not x.startswith("--")]
    if cmd == "convert": cmd_convert()
    elif cmd == "text":
        for r in chu.pick(rest[0], *(rest[1:] + [None, None])[:2]):
            print(r[0], r[1] + (f"    ‖ {r[2]}" if r[2] else ""))
    elif cmd in ("comm", "modern"):
        nums = [x for x in rest[1:] if x.isdigit()]
        (cmd_comm if cmd == "comm" else cmd_modern)(rest[0], nums[0], nums[1] if len(nums) > 1 else None, [x for x in rest[1:] if not x.isdigit()])
    elif cmd in ("units", "lines", "conc", "grep", "lexmap", "compile", "verify", "build"): return chu.main(a)
    elif cmd == "selftest": cmd_selftest()
    else: print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
