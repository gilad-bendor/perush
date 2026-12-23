"""Compare the source lines of the texts made from CAB – the Old Avestan Yasna (projects 1–3 here) and Vidēvdād 2
(../הוודה-והאווסטה/3-המבול/) – word by word with two e-texts of Geldner's edition: Joseph H. Peterson's transcription
(avesta.org, CC BY 4.0) and TITUS (local control only: print its words, never commit its text).

    python3 -I -B control_check.py OA | VD2       the differences: label | our word | Peterson | TITUS ("=" agrees)
    python3 -I -B control_check.py selftest

It is a check against Geldner as these two sites give him, not against CAB (that is `convert` + `verify`).
Letters that are only transcription habits are folded first (HABITS); `…` in Peterson = Geldner abbreviates.
Needs (tools/sources_sync.py fetch --only 'Avesta-org|TITUS/avest', twice: the .txt is made from the PDF):
sources/Avesta-org/{yasna,vendidad}_transcription.txt, sources/TITUS/avest/avest<NNN>.htm (Yasna: chapter + 1; Vd 2: 096).
"""
import collections
import difflib
import functools
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import avesta_tools as at
import ya_convert as yc

VD_OURS = os.path.join(at.ROOT, "הוודה-והאווסטה", "3-המבול", "annotated-VD2.rtl.md")
VD_PET = os.path.join(at.SRC, "Avesta-org", "vendidad_transcription.txt")
NFC = lambda s: unicodedata.normalize("NFC", s)
# CAB's spelling → Geldner's transcription: the same letter or sound, written otherwise
HABITS = [(NFC(a), b) for a, b in (("ɱ", "hm"), ("ń", "n"), ("š́", "š"), ("ṣ̌", "š"), ("ŋᵛh", "ŋh"), ("xᵛ", "xv"),
                                   ("x́", "xv"), ("aō", "ao"), ("ṇ", "n"), ("ŋ́", "ŋ"))]


def conv(w):
    w = re.sub(r"[⁺+†*.,:;()\[\]⟨⟩\d\s-]", "", NFC(w.lower()))
    for a, b in HABITS:
        w = w.replace(a, b)
    return w


def split(ws):
    return [x for w in ws for x in (["…"] if w == "…" else re.split(r"[.\-\s`]+", w)) if x == "…" or re.search(r"\w", x)]


@functools.lru_cache(None)
def sim(a, b):
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def align(a, b):
    """Cheapest word alignment: [(i, i2, j, j2)] – 1:1, a word on one side only, or two words written as one."""
    n, m = len(a), len(b)
    cost, back = {(0, 0): 0}, {}
    for i in range(n + 1):
        for j in range(m + 1):
            d = cost.get((i, j))
            if d is None:
                continue
            steps = []
            if i < n and j < m and b[j] != "…":
                steps.append((1, 1, 0 if a[i] == b[j] else 2 * (1 - sim(a[i], b[j]))))
            if i < n:
                steps.append((1, 0, .05 if "…" in b[max(j - 1, 0):j + 1] else .8))
            if j < m:
                steps.append((0, 1, 0 if b[j] == "…" else .8))
            if i + 1 < n and j < m and a[i] + a[i + 1] == b[j]:
                steps.append((2, 1, .01))
            if i < n and j + 1 < m and a[i] == b[j] + b[j + 1]:
                steps.append((1, 2, .01))
            for x, y, c in steps:
                k = (i + x, j + y)
                if d + c < cost.get(k, 1e9) - 1e-9:
                    cost[k], back[k] = d + c, (i, j)
    out, k = [], (n, m)
    while k != (0, 0):
        p = back[k]
        out.append((p[0], k[0], p[1], k[1]))
        k = p
    return out[::-1]


def diffs(ours, theirs):
    """[(label, index of our word, our word(s), theirs)]; what Geldner abbreviates is passed over."""
    a = [w for _, w in ours]
    res = []
    for i, i2, j, j2 in align([conv(w) for w in a], [w if w == "…" else conv(w) for w in theirs]):
        x, y = a[i:i2], theirs[j:j2]
        if y == ["…"] or (not y and "…" in theirs[max(j - 1, 0):j + 1]):
            continue
        if "".join(map(conv, x)) != "".join(map(conv, y)):
            res.append((ours[min(i, len(ours) - 1)][0], i if x else -1 - j, " ".join(x) or "–", " ".join(y) or "–"))
    return res


def titus(page):
    out = {}
    last = None
    for p, _, ws in yc.titus(page - 1):
        if p != last:
            last, key = p, "13" if page == 96 and p in out else p      # TITUS's Vd 2.13 is headed "9" again
            out.setdefault(key, [])
        out[key] += split([w for w, _ in ws])
    return out


def peterson_vd2():
    ls = open(VD_PET, encoding="utf-8").read().replace("\f", "\n").split("\n")
    a = next(i for i, l in enumerate(ls) if re.fullmatch(r"\s+2\.", l))
    b = next(i for i, l in enumerate(ls) if i > a and re.fullmatch(r"\s+3\.", l))
    out, cur = {}, None
    for l in ls[a + 1:b]:
        if re.search(r"AVESTA|Vend|= Parr", l):
            continue
        m = re.match(r"\s*(\d+)(-\d+)?\.\s", l)
        if m:
            cur, l = m.group(1), l[m.end():]
            out[cur] = []
        for m in re.finditer(r"(\.{2,})|([^\s(.,]+)", re.sub(r"(?<=[a-z])1(?=\s|$)", "", l)) if cur else ():
            if m.group(1):
                out[cur].append("…")
            elif re.search("[A-Za-z&]", m.group(2)):
                out[cur].append(yc.decode(m.group(2)))
    out = {k: split(v) for k, v in out.items()}
    # Geldner prints 12-14 as "= Parr. 8-10" (six hundred winters for three hundred)
    out["12"] = split(["xšuuaš.satō" if conv(w) == conv("ϑrisatō") else w for w in out["8"]])
    out["13"], out["14"] = out["9"], out["10"]
    return out


def ours_vd2():
    out, lab = {}, None
    for l in open(VD_OURS, encoding="utf-8"):
        m = re.match(r"### (\S+)", l)
        lab = m.group(1) if m else lab
        if lab and l.startswith("`") and lab not in out:
            out[lab] = [(lab, w) for w in split([l])]
    return out


def ours_oa():
    """{stanza: [(line label, word)]}"""
    out = {}
    for k in at.UNITS:
        if at.UNITS[k][2] != "ya":
            _, seq, src, _, _ = at.read_annotated(k)
            for lab in seq:
                out.setdefault(re.sub(r"[a-z]$", "", lab), []).extend((lab, w) for w in split([src[lab]]))
    return out


def run(which):
    found = collections.OrderedDict()

    def add(name, unit, rows):
        for lab, i, x, y in rows:
            found.setdefault((unit, i, lab, x) if x != "–" else (unit, name, i, lab, x), {})[name] = y
    if which == "VD2":
        ours, pet, tit = ours_vd2(), peterson_vd2(), titus(96)
        for k, o in ours.items():
            add("P", k, diffs(o, pet[k]))
            add("T", k, diffs(o, tit[k]))
    else:
        ours, pet = ours_oa(), yc.peterson()
        chapters = collections.OrderedDict()
        for k, o in ours.items():
            chapters.setdefault(int(k.split(".")[0]), []).append((k, o))
        for c, sts in chapters.items():
            tit = titus(c + 1)
            whole = [x for _, o in sts for x in o]                       # Peterson's paragraphs are not kept: the chapter
            add("P", c, diffs(whole, split([w if kd == "w" else "…" for kd, w in pet[c] if kd in "we"])))
            base = 0
            for k, o in sts:
                add("T", c, [(lab, i + base if i >= 0 else i, x, y) for lab, i, x, y in diffs(o, tit[k.split(".")[1]])])
                base += len(o)
    words = sum(len(o) for o in ours.values())
    n = collections.Counter()
    for key, d in found.items():
        x = key[-1]
        if x == "–":
            n["words only in " + "+".join(sorted(d))] += 1
            continue
        n["both e-texts against ours" if len(d) == 2 else "Peterson alone" if "P" in d else "TITUS alone"] += 1
        print(f"{key[-2]} | {x} | {d.get('P', '=')} | {d.get('T', '=')}")
    print(f"{which}: {words} words compared; " + "; ".join(f"{k}: {v}" for k, v in n.items()))


def selftest():
    o = [("1a", w) for w in split(["yə̄gūšahuuā. tū. dāiiāt̰. aɱāi. mazdā̊."])]
    r = diffs(o, split(["yə̄.ī", "dāiiāt̰", "ahmāi", "mazdā̊"]))
    assert "tū" in " ".join(x for _, _, x, _ in r) and not any("mazd" in x or "āi" in x for _, _, x, _ in r), r
    assert not diffs(o, ["…"]) and not diffs([("1", "maińiiō"), ("1", "paōiriiō")], ["mainiiō", "paoiriiō"])
    print("selftest: ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["selftest"]:
        selftest()
    elif a in (["OA"], ["VD2"]):
        run(a[0])
    else:
        sys.exit(__doc__)
