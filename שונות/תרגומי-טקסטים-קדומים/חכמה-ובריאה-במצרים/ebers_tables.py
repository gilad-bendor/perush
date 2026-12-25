"""Papyrus Ebers (project 33): the base table, and the entries whose Hebrew is composed from fixed tables.
Imported by egypt_tools.py (`rows` kind "aed-EB", `verify`); run alone with python3 -I -B:

    python3 -I -B ebers_tables.py skeleton KEY    print annotated-KEY's `##` / `###` skeleton (the headings: sections.tsv): composed entries filled
                                                  (marked by the bullet `- **מן הטבלה.**`), running ones left as `> …`
    python3 -I -B ebers_tables.py compose LABEL…  the Hebrew the tables give an entry
    python3 -I -B ebers_tables.py refill          after a change in the tables: the composed lines of all files again
    python3 -I -B ebers_tables.py check           every title, instruction and drug phrase of the papyrus is in a table
    python3 -I -B ebers_tables.py selftest

The base: 33-…/tables/base.tsv, one row per entry: key, label (`<Eb number>.<k>`), type, AED record, first and last word.
Types: T title, L drug list, I instructions, R running text. T and I are looked up whole, by their bracket-free
transliteration, in strings.tsv; L is cut into (drug phrase, measure) pairs, and the phrase is looked up in drugs.tsv.
exceptions.tsv (label, Hebrew, reason) overrules the tables for one entry: a word the scribe left out, a doubtful reading.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
P33 = "33-פפירוס-אברס"
TAB = os.path.join(HERE, P33, "tables")
EBERS_DIR = "Ebers--pLeipzig"
MARK = "- **מן הטבלה.**"
NUM = re.compile(r"^(rʾ-?\d+(ḥsb)?|rʾ,wj|\d+(/\d+)?|ḥsb|gs|⟨1⟩)$")
_T = {}


def tsv(name):
    """{first column: the other columns} of tables/<name>.tsv."""
    if name not in _T:
        d = {}
        for l in open(os.path.join(TAB, name + ".tsv"), encoding="utf-8"):
            if l.startswith("#") or not l.strip():
                continue
            c = l.rstrip("\n").split("\t")
            if c[0] in d:
                sys.exit(f"{name}.tsv: {c[0]} twice")
            d[c[0]] = c[1:]
        _T[name] = d
    return _T[name]


def norm(s):
    s = re.sub(r"\{[^}]*\}", "", s)
    return re.sub(r"[\[\]⸢⸣⟨⟩()?]", "", s).strip()


def string(words):
    return " ".join(x for x in (norm(w["surf"]) for w in words) if x)


def eb_rows(key, flat):
    """The rows of one key; `flat(path under AED-TEI)` gives a record's words, each with its papyrus line."""
    out, prev = [], None
    for lab, (k, typ, tid, i, j) in tsv("base").items():
        if k != key:
            continue
        ws = flat(f"{EBERS_DIR}/{tid}.xml")[int(i):int(j) + 1]
        text = []
        for w in ws:
            if w["lb"] != prev or not text and lab.endswith(".1"):   # the papyrus's own column,line, where it begins
                text.append(f"‹{w['lb']}›")
                prev = w["lb"]
            text.append(w["surf"])
        out.append({"label": lab, "text": " ".join(text), "words": ws, "type": typ, "tid": tid,
                    "sents": list(dict.fromkeys(w["sent"] for w in ws if w["sent"])), "orig": lab})
    return out


def _noun(w):
    return w["feats"].startswith(("substantive", "entity"))


def segments(words):
    """A drug list -> [(words of the phrase, words of the measure)]."""
    out, cur, meas = [], [], []
    for w in words:
        s = re.sub(r"[\[\]⸢⸣⟨⟩()?]", "", w["surf"])
        if NUM.match(s):
            meas.append(w["surf"])
            continue
        if meas:
            out.append((cur, meas))
            cur, meas = [], []
        if cur:
            p = cur[-1]
            inside = p["feats"].startswith(("preposition", "adjective nisbe"))
            new = (_noun(w) and "st_absolutus" in p["feats"]
                   or w["feats"].startswith("substantive") and not p["feats"].startswith("substantive")
                   and "st_constructus" not in p["feats"])
            if new and not inside:
                out.append((cur, []))
                cur = []
        cur.append(w)
    if cur or meas:
        out.append((cur, meas))
    joined = []
    for ws, ms in out:   # "flour" + its grain, "the fat of the second" + "day", "the milk of one who bore" + "a male": one phrase
        if joined and not joined[-1][1] and string(joined[-1][0]) in ("qꜣw", "mrḥ,t 2,nw") \
                or joined and not joined[-1][1] and string(ws) == "ṯꜣ,y" and string(joined[-1][0]).startswith("jrt,t n"):
            joined[-1] = (joined[-1][0] + ws, ms)
        else:
            joined.append((ws, ms))
    return joined


def measure(ms):
    """Measure words -> Hebrew. `rʾ-8` is 1/8 (of a dja); a bare 1/16, 1/32, 1/64 is a fraction of the oipe."""
    if not ms:
        return ""
    omitted = any("⟨" in m for m in ms)
    doubt = "?" if any("?" in m for m in ms) else ""
    ms = [norm(m) for m in ms]
    if ms == ["gs", "1/64"]:
        r = "חצי של 1/64 (איפה)"
    elif ms == ["1/64", "gs", "1/64"]:
        r = "1/64 + חצי של 1/64 (איפה)"
    else:
        part, oipe = [], []
        for m in ms:
            if m == "rʾ,wj":
                part.append("שני שלישים")
            elif m.startswith("rʾ"):
                n = re.sub(r"^rʾ-?", "", m)
                part.append("1/" + n.replace("ḥsb", ""))
                if n.endswith("ḥsb"):
                    part.append("רבע")
            elif m in ("ḥsb", "gs"):
                part.append({"ḥsb": "רבע", "gs": "חצי"}[m])
            else:
                (oipe if "/" in m else part).append(m)
        a, b = " + ".join(part), " + ".join(oipe) + " (איפה)" if oipe else ""
        r = " + ".join(x for x in ((b, a) if "/" in ms[0] else (a, b)) if x)
    return (f"⟨{r}⟩" if omitted else r) + doubt


VESSEL = {"hnw": "הין", "hn": "הין", "hj~nw": "הין", "ꜥrq": "מידת־עֶרֶק"}


def drug_list(words):
    """(Hebrew, phrases missing from the table)."""
    items, bad = [], []
    table = tsv("drugs")
    for ws, ms in segments(words):
        p = string(ws)
        h = table[p][0] if p in table else None
        for w in ws:   # a homonym: `phrase#lemma id` overrules `phrase`
            h = table.get(f"{p}#{w['lemma'].replace('tla', '')}", [h])[0]
        if h is None:
            bad.append(p)
            h = "…"
        core = [w["surf"] for w in ws if len(norm(w["surf"])) > 2]
        if core and re.match(r"^⟨[^⟩]*⟩\??$", core[0]) and not h.startswith("⟨"):
            h = f"⟨{h}⟩"
        elif len(core) == 2 and re.match(r"^⟨[^⟩]*⟩\??$", core[1]) and " " in h:
            h = re.sub(r" (\S+)$", r" ⟨\1⟩", h)
        if any(w["surf"].endswith("?") and norm(w["surf"]) != "ꜣpd" for w in ws) and not h.endswith("?"):   # ꜣpd: 41 copies, one sign
            h += "?"
        n = measure(ms)
        if p in VESSEL and items and not items[-1][1]:
            v = VESSEL[p] + ("?" if ws[0]["surf"].endswith("?") else "")
            items[-1][1] = {"": v, "1": v, "חצי": "חצי " + v}.get(n, f"{n} {v}")
            continue
        items.append([h, n])
    t = ", ".join(h + (": " + n if n else "") for h, n in items)
    t = t.replace("נוסח אחר:,", "נוסח אחר:")
    return t if t.endswith((":", '?"')) else t + ".", bad


def compose(r):
    """The Hebrew the tables give an entry, or None (running text, or a phrase no table has)."""
    ex = tsv("exceptions").get(r["label"])
    if ex:
        return ex[0]
    if r["type"] == "L":
        h, bad = drug_list(r["words"])
        return None if bad else h
    if r["type"] in ("T", "I"):
        table = tsv("strings")
        parts, cur, sent = [], [], None
        for w in r["words"] + [{"sent": None, "surf": ""}]:
            if w["sent"] != sent and cur:
                parts.append(string(cur))
                cur = []
            sent = w["sent"]
            cur.append(w)
        if all(p in table for p in parts):
            return " ".join(table[p][0] for p in parts)
    return None


def _all_rows():
    sys.path.insert(0, HERE)
    import egypt_tools
    return {k: egypt_tools.rows(k) for k in dict.fromkeys(v[0] for v in tsv("base").values())}


def headings():
    """{first label of a section: `<Eb numbers>: <heading>`}."""
    labs, out = list(tsv("base")), {}
    starts = [labs.index(x) for x in tsv("sections")] + [len(labs)]
    for (lab, (h,)), i, j in zip(tsv("sections").items(), starts, starts[1:]):
        nums = [re.match(r"\d+", x) for x in labs[i:j]]
        nums = [int(m.group()) for m in nums if m]
        span = "" if not nums else f"{min(nums)}–{max(nums)}: " if min(nums) != max(nums) else f"{nums[0]}: "
        out[lab] = span + h
    return out


def skeleton(key):
    head = headings()
    for r in _all_rows()[key]:
        if r["label"] in head:
            print(f"## {head[r['label']]}\n")
        h = compose(r)
        print(f"### {r['label']}\n`{r['text']}`\n> {h or '…'}")
        if h:
            print(MARK)
        print()


def refill():
    """After a change in the tables: write the composed Hebrew again into every marked entry."""
    sys.path.insert(0, HERE)
    import egypt_tools
    for k, rows in _all_rows().items():
        p, n = egypt_tools.annotated_path(k), 0
        want = {r["label"]: compose(r) for r in rows}
        parts = re.split(r"(?m)^(?=### )", open(p, encoding="utf-8").read())
        for i, e in enumerate(parts):
            m = re.match(r"### (\S+)\n", e)
            if m and MARK in e and want.get(m.group(1)):
                new = re.sub(r"(?m)^> .*$", lambda _: "> " + want[m.group(1)], e, count=1)
                n += new != e
                parts[i] = new
        open(p, "w", encoding="utf-8").write("".join(parts))
        print(f"{k}: {n} composed lines changed")


def check():
    n, bad = {}, 0
    for k, rows in _all_rows().items():
        for r in rows:
            got = compose(r) is not None
            n[(r["type"], got)] = n.get((r["type"], got), 0) + 1
            if r["type"] != "R" and not got:
                bad += 1
                print(f"{r['label']} ({r['type']}): {r['text']}  {drug_list(r['words'])[1] if r['type'] == 'L' else ''}")
    print("composed / not:", n)
    return bad == 0


def selftest():
    assert measure(["rʾ-8"]) == "1/8" and measure(["1/16", "1/64"]) == "1/16 + 1/64 (איפה)"
    assert measure(["gs", "1/64"]) == "חצי של 1/64 (איפה)" and measure(["1/64", "gs"]) == "1/64 (איפה) + חצי"
    assert measure(["⟨1⟩"]) == "⟨1⟩" and measure(["1", "gs"]) == "1 + חצי" and measure(["1?"]) == "1?"
    assert norm("⟨ḥ(n)q,t⟩?") == "ḥnq,t" and norm("mw{t},yt") == "mw,yt"
    print("ebers_tables selftest: ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["skeleton"] and len(a) == 2:
        skeleton(a[1])
    elif a[:1] == ["compose"] and len(a) > 1:
        for rs in _all_rows().values():
            for r in rs:
                if r["label"] in a[1:]:
                    print(f"{r['label']}: `{r['text']}`\n    {compose(r) or '(not in the tables)'}")
    elif a == ["refill"]:
        refill()
    elif a == ["check"]:
        sys.exit(0 if check() else 1)
    elif a == ["selftest"]:
        selftest()
    else:
        sys.exit(__doc__)
