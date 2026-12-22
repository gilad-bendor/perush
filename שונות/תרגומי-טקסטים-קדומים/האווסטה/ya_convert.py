"""The Young Avestan Yasna's base table. Run by `avesta_tools.py convert-ya` (python3 -I -B).

Text: Joseph H. Peterson's transcription of Geldner 1886 (avesta.org, CC BY 4.0), decoded here from its ASCII font
encoding (FONT). Division and control: TITUS's Avestan corpus (local only) gives Geldner's paragraphs and the sense
lines; its words are aligned with Peterson's, and every reading where the two differ goes to the variants table.
What Geldner abbreviates ("…") stays abbreviated: the base never carries TITUS's expansions.

Out: ../sources/Avesta-org/yasna.tsv (key, label, text, "Pet") and yasna-variants.tsv (label, Peterson, TITUS).
"""
import difflib
import html
import os
import re
import unicodedata

import avesta_tools as at

PET = os.path.join(at.SRC, "Avesta-org", "yasna_transcription.txt")
OUT = os.path.join(at.SRC, "Avesta-org", "yasna.tsv")
VAR = os.path.join(at.SRC, "Avesta-org", "yasna-variants.tsv")
TIT = os.path.join(at.SRC, "TITUS", "avest")

FONT = {"q": "ϑ", "M": "ŋ", "V": "ə̄", "v": "ə", "C": "ṣ̌", "S": "š", "K": "š́", "A": "ā", "I": "ī", "U": "ū", "O": "ō",
        "E": "ē", "&": "ą", "l": "ā̊", "T": "t̰", "D": "δ", "G": "γ", "B": "β", "N": "ṇ", "F": "x́", "Z": "ž", "X": "xᵛ",
        "?": "ŋ́", "W": "v", "w": "uu", "Y": "y", "y": "ii", "-": "."}
# English footnotes and running heads inside Peterson's text
NOISE = [r"^\d*\s*Chapters 9-11 are known.*$", r"^\s*\d*\s*Chap\. 62.*?upon Y59\.\s*$", r"^AVESTA\s+\d+$", r"^\d+\s+AVESTA$",
         r"^\d+$", r"^\d\s+(?:Y4\.8-22 is here|Introd\. 8-12).*$", r".*(?:prayer|This is known).*", r"^Yasna \d+( .*?)?\s+\d+$", r"^Karde \d+\.?$", r"^(?:Ahunawad|Ushtawad|Spentomad|Wohukhshathra|Wahishtoisht)\s+Gatha\.?$"]
VERSE = {9, 10, 11, 12, 57, 65}         # verse: a unit is one TITUS verse line
MAX = 10                            # prose: sense lines are joined up to this many words
SCOPE = [*range(0, 28), 42, 52, *range(55, 73)]
# key FR: the Young Avestan frame lines around the Old Avestan texts – the preface Y 28.0, Y 35.1, Y 54.2, and the formula
# that closes each hymn ("we worship the chapter …"); the prayers and the Yeŋ́hē hātąm said there again are left out.
FRAMES = [28, 29, 30, 31, 32, 33, 34, 35, 41, 43, 44, 45, 46, 47, 48, 49, 50, 51, 53, 54]
FRAME_LINE = r"hāitīm .*yazamaide|haptaŋhāitīm|gāϑ|^28\.0|^35\.1|^54\.2"
BREAK_BEFORE = r"(?:xṣ̌nūmaine|hamistaiiaēca|hāuuanə̄e|sāuuaŋhə̄e|raϑβąm aiiara)"
BREAK_AFTER = r"(?:frasastaiiaēca|yazamaid[eē])"
JOIN_NEXT = {"27.4", "69.3"}
NFC = lambda s: unicodedata.normalize("NFC", s)


def decode(w):
    return NFC("".join(FONT.get(c, c) for c in w)).strip(".")


def peterson():
    """{chapter: [(kind, decoded text)]}; kind w = word, e = Geldner's abbreviation, n = a repetition count,
    d = the day / month name the priest puts in."""
    raw = open(PET, encoding="utf-8").read().replace("\f", "\n")
    raw = re.sub(r"(?ms)^[ \t]*(?:\d+[ \t]*)?Chap\. 62.*?upon Y59\.[ \t]*$", "", raw)
    chaps, cur = {}, None
    for ln in raw.split("\n"):
        s = ln.strip()
        m = re.fullmatch(r"Yasna (54|\d+)4?", s) or re.fullmatch(r"Yasna (5[78]) (?:— Srosh Yasht\.|- The Fshusho Mathra\.)", s)
        if m and int(m.group(1)) not in chaps:
            cur = int(m.group(1))
            chaps[cur] = []
        elif cur is not None and s and not any(re.fullmatch(r, s) for r in NOISE):
            chaps[cur].append(s)
    out = {}
    for c, ls in chaps.items():
        t = re.sub(r"(?<=[A-Za-z&])-\n", "-", "\n".join(ls)).replace("dai?\n", "dai?").replace("ai?\n", "ai?")
        t = re.sub(r"(?m)^\d+\.(?=\s)", " ", t).replace(",", ", ")
        toks = []
        for m in re.finditer(r"\(([^()]*)(\([^()]*\))?\)?|(\.{2,})|([^\s(.]+(?:\.(?!\.)[^\s(.]+)*)", t):
            if m.group(1) is not None:
                r = m.group(1) + (m.group(2) or "")
                n = re.findall(r"\d+(?: u \d+)*", r)
                if "rOz" in r or "mAh" in r:
                    toks.append(("d", "(rōz)" if "rOz" in r else "(māh)"))
                elif n:
                    toks.append(("n", "(" + n[-1].replace("u", "+") + ")"))
            elif m.group(3):
                toks.append(("e", "…"))
            elif re.search(r"[A-Za-z&]", m.group(4)):
                toks.append(("w", decode(re.sub(r"\d+$", "", m.group(4).strip(",;")))))
        out[c] = toks
    return out


def titus(c):
    """[(paragraph, level, [(word, printed in full by Geldner?)])] – the Avestan lines only (no Pahlavi, Sanskrit, rubrics)."""
    t = open(os.path.join(TIT, f"avest{c + 1:03d}.htm"), encoding="utf-8", errors="replace").read()
    t = re.sub(r"<SUP>v</SUP>", "ᵛ", t).replace("<SUP>̊</SUP>", "̊")
    out, para, cls = [], None, None
    for m in re.finditer(r"<span id=(\w+)>|</span>|<!Level 4>Paragraph: *([^<&]*)|<!Level 5>Verse: *([^<&]*)|<[^>]+>|([^<]+)", t, re.I):
        if m.group(1):
            cls = m.group(1)
        elif m.group(2) is not None:
            para = m.group(2).strip()
        elif m.group(3) is not None:
            out.append([para, 0, []])
        elif m.group(4) and para is not None:
            s = html.unescape(m.group(4))
            if not out or out[-1][0] != para:
                out.append([para, 0, []])
            if cls == "h5":
                if not s.strip() and s.count("\xa0") >= 3 and not out[-1][1]:
                    out[-1][1] = s.count("\xa0") // 3
            elif cls and re.match("ii(ja|aa|pz[^c])", cls):
                out[-1][2].append((s, "16" in cls))
            elif cls and cls != "h4":
                out[-1][2].append((" ", True))
    res = []
    for p, lev, runs in out:
        ws, cur, cf = [], "", None
        for s, big in runs + [(" ", True)]:
            for ch in s:
                if ch.isspace() or ch == ":":
                    if cur.strip(".*+†"):
                        ws.append((NFC(cur.strip(".*+†")), cf))
                    cur, cf = "", None
                else:
                    cf = big if not cur else cf
                    cur += ch
        if ws:
            res.append((p, lev or 1, ws))
    return res


def divide(c):
    us, cur = [], None
    for p, lev, ws in titus(c):
        n = len(ws)
        if cur is None or cur["p"] != p:
            new = True
        elif c in VERSE:
            new = not (n == 1 or len(cur["ws"]) == 1) or len(cur["ws"]) + n > 7
        else:
            line = " ".join(w for w, _ in ws)
            new = (lev <= 1 or len(cur["ws"]) + n > MAX or (len(cur["ws"]) > 2 and re.match(NFC(BREAK_BEFORE), line))
                   or re.fullmatch(NFC(BREAK_AFTER), cur["ws"][-1][0]))
            if (n == 1 or len(cur["ws"]) == 1) and len(cur["ws"]) + n <= MAX:
                new = False
        if new:
            cur = {"p": p, "ws": []}
            us.append(cur)
        cur["ws"] += ws
    return us


def letters(n):
    a = "abcdefghijklmnopqrstuvwxyz"
    return a[n] if n < 26 else "z" + a[n - 26]


def base_chapter(c, toks):
    us = divide(c)
    T = [(at.fold(w), w, i, b) for i, u in enumerate(us) for w, b in u["ws"]]
    pw = [(j, at.fold(t)) for j, (k, t) in enumerate(toks) if k == "w"]
    unit, var = {}, []
    sm = difflib.SequenceMatcher(None, [f for _, f in pw], [t[0] for t in T], autojunk=False)
    for op, a, b, d, e in sm.get_opcodes():
        for q in range(b - a):
            if op == "equal":
                k = d + q
            elif op == "replace":
                k = d + q if b - a == e - d else min(e - 1, d + int(q * (e - d) / (b - a)))
            else:
                k = max(d - 1, 0)
            unit[pw[a + q][0]] = T[k][2]
        if op in ("replace", "delete") or (op == "insert" and any(t[3] for t in T[d:e])):
            p_ = " ".join(toks[pw[q][0]][1] for q in range(a, b))
            t_ = " ".join(t[1] for t in T[d:e] if t[3]) or "–"
            fp, ft = at.fold(p_).replace(" ", ""), at.fold(t_).replace(" ", "")
            if fp != ft and not (op == "replace" and len(ft) > len(fp) + 6 and fp in at.fold(" ".join(t[1] for t in T[d:e])).replace(" ", "")):
                var.append((f"{c}.{us[T[min(d, len(T) - 1)][2]]['p']}", p_ or "–", t_))
    text, last = {}, None
    nxt = [None] * len(toks)
    n = None
    for j in range(len(toks) - 1, -1, -1):
        n = unit.get(j, n)
        nxt[j] = n
    for j, (k, t) in enumerate(toks):
        u = unit.get(j)
        if u is None:
            u = nxt[j] if k == "d" or last is None else last
        if last is not None and u < last:
            u = last
        last = u
        text.setdefault(u, []).append(t)
    rows, cnt = [], {}
    for i, u in enumerate(us):
        if i in text:
            para = u["p"].split("_")[0]
            k = cnt.get(para, 0)
            cnt[para] = k + 1
            s = re.sub(r"(?:… )+…", "…", " ".join(text[i]))
            if rows and re.fullmatch(NFC(r"(?:tąscā )?tā̊scā yazamaid[eē]( …)?"), s) and "yeŋ́hē" in rows[-1][1] and "…" in rows[-1][1]:
                rows[-1] = (rows[-1][0], rows[-1][1] + " " + s)
                cnt[para] = k
                continue
            rows.append((f"{c}.{para}{letters(k)}", s))
    # a word left alone on its line joins its neighbour (compounds like dāitiiō.aēsmi.buiiā̊ stand alone)
    out, carry = [], ""
    for lab, s in rows:
        s, carry = (carry + s, "")
        para = lab.rstrip("abcdefghijklmnopqrstuvwxyz")
        if len(s.split()) == 1 and s.count(".") < 2:
            if para in JOIN_NEXT:
                carry = s + " "
                continue
            if out and out[-1][0].startswith(para) and out[-1][0].rstrip("abcdefghijklmnopqrstuvwxyz") == para:
                out[-1] = (out[-1][0], out[-1][1] + " " + s)
                continue
        out.append((lab, s))
    n, rows = {}, []
    for lab, s in out:                                  # letters again, without gaps
        para = lab.rstrip("abcdefghijklmnopqrstuvwxyz")
        rows.append((para + letters(n.get(para, 0)), s))
        n[para] = n.get(para, 0) + 1
    return rows, var


def convert():
    for p in (PET, TIT):
        if not os.path.exists(p):
            raise SystemExit(f"{p} is missing (tools/sources_sync.py fetch): the committed table is left as it is")
    pet = peterson()
    out, var = [], []
    for c in SCOPE:
        rows, v = base_chapter(c, pet[c])
        if c == 27:
            rows = [r for r in rows if not re.match(r"27\.(?:1[34]|15[c-z])", r[0])]      # the three prayers: key PR
            rows = [(l, s.replace(NFC(" yeŋ́hē hātąm"), "") if l == "27.15b" else s) for l, s in rows]
        out += [(f"Y{c}", *r) for r in rows]
        var += v
    for c in FRAMES:
        rows, _ = base_chapter(c, pet[c])
        out += [("FR", *r) for r in rows if re.search(NFC(FRAME_LINE), r[1] if not re.match(r"28\.0|35\.1[a-z]|54\.2", r[0]) else r[0])
                and "yeŋ́hē" not in r[1]]
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# The Young Avestan Yasna: key, label (Geldner's chapter.paragraph + our line letter), the base line, source.\n"
                 "# Text: Joseph H. Peterson's transcription of Geldner 1886, avesta.org, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/),\n"
                 "# decoded from its font encoding and divided into lines by האווסטה/ya_convert.py. '…' = Geldner abbreviates;\n"
                 "# (3) = said three times; (rōz) (māh) = the priest names the day / the month.\n")
        for r in out:
            fh.write("\t".join((*r, "Pet")) + "\n")
    with open(VAR, "w", encoding="utf-8") as fh:
        fh.write("# Where Peterson's transcription (our base) and TITUS's e-text of Geldner differ: paragraph, Peterson, TITUS.\n")
        for r in var:
            fh.write("\t".join(r) + "\n")
    cnt = {}
    for r in out:
        cnt.setdefault(r[0], [0, 0])
        cnt[r[0]][0] += 1
        cnt[r[0]][1] += len(r[2].split())
    print("; ".join(f"{k} {a}/{b}" for k, (a, b) in cnt.items()))
    print(f"total: {len(out)} lines, {sum(b for _, b in cnt.values())} words; {len(var)} differences from TITUS")
