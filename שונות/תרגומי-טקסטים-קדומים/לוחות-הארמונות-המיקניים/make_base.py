#!/usr/bin/env python3
"""The base of the Mycenaean corpus, from the files on disk. python3 -I -B make_base.py [fetch]

    fetch   ask LiBER for the pages of TABLETS that are missing on disk: only these, by name, one at a time, 4 s apart; stops at the
            first answer that is not 200. (Not through tools/sources_sync.py, which asks four at a time.)
    -       write base.tsv and ../sources/LiBER/units-local.tsv

Where each column comes from:
    base.tsv (committed)     key, label, ref: ours. text: DAMOS (University of Oslo, CC BY-NC-SA 4.0) for the three tablets in DAMOS below, from
                             ../sources/DAMOS/*.json, spaces and dividers normalized; for every other tablet only the pointer `@LiBER`.
    units-local.tsv (git-ignored)   text: LiBER (CNR Rome; all rights reserved, limited re-use in scholarly works permitted).
Tablet lines that hold no text (vacat, margo, angustum, a ruled blank) are left out. An addition above a line is read into its line (MERGE).
"""
import html
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, "..", "sources"))
# key: [(tablet, LiBER page)]: LiBER's page numbers are read from its own public list (https://liber.cnr.it/tablet/list)
TABLETS = {
    "TN": [("Tn316", 5357)],
    "UN": [("Un718", 5385), ("Un2", 5373), ("Un138", 5376), ("Un219", 5377), ("Fn187", 4986)],
    "EP": [("Eb297", 4857), ("Ep704", 4953)],
    "ES": [("Es650", 4967), ("Es644", 4961), ("Es646", 4963), ("Es649", 4966), ("Es645", 4962), ("Es647", 4964), ("Es653", 4970), ("Es703", 4971),
           ("Es728", 4974), ("Es726", 4972), ("Es648", 4965), ("Es729", 4975), ("Es727", 4973), ("Es651", 4968), ("Es652", 4969)],
    "SV": [("An1281", 4732), ("Ae303", 4684), ("Cn1287", 4783), ("Jn829", 5072)],
    "FR": [("Fr1224", 5025), ("Fr1236", 5037), ("Fr1217", 5018), ("Fr1225", 5026), ("Fr1206", 5011), ("Fr1202", 5007), ("Fr1220", 5021), ("Fr1226", 5027), ("Fr1232", 5033)],
    "FP": [("Fp1", 4088), ("Fp5", 4089), ("Fp6", 4090), ("Fp7", 4091), ("Fp13", 4092), ("Fp14", 4093), ("Fp15", 4094), ("Fp16", 4095), ("Fp48", 4098), ("Fp363", 4100)],
    "KN": [("V52", 658), ("Gg702", 4196), ("Gg705", 4514), ("M719", 4468), ("F51", 3900), ("Gq5", 5720), ("Oi701", 2367), ("Oi704", 2370)],
}
SITE = {"Fp": "KN", "V": "KN", "Gg": "KN", "M": "KN", "F": "KN", "Gq": "KH", "Oi": "MY"}
DAMOS = {"Tn316": "PY-Tn-316--4985.json", "Un718": "PY-Un-718--5012.json", "Fp1": "KN-Fp-1--1.json"}
MERGE = {"Fr1202": [("A", "Ba", "B")], "Fr1224": [("a", "")], "Ae303": [("a", "")], "Fp14": [("1a", "1b")], "Tn316": [("v3a", "v3b")], "Un718": [("11a", "11b")]}
EMPTY = re.compile(r"[\[\] ]*(?:vacat|vac\.|\]?vest\.\[?|margo(?: \[ \] margo)?|angustum|sup\. mut\.|inf\. mut\.|reliqua.*|prior.*|vestigia\[?|fr\. separatum.*)?[\[\] ]*")


def txt(x):
    x = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"(?s)<sup>(.*?)</sup>", r"^\1", x)))
    return re.sub(r"\s+", " ", x.replace("\xa0", " ")).strip()


def liber(page):
    t = open(os.path.join(SRC, "LiBER", "items", f"{page}.html"), encoding="utf-8").read()
    tb = re.search(r'(?s)<div id="table-text-container".*?</table>', t).group(0)
    out, side = [], ""
    for tr in re.findall(r"(?s)<tr>(.*?)</tr>", tb):
        td = re.findall(r"(?s)<td[^>]*>(.*?)</td>", tr)
        a, b = (txt(td[0]), txt(td[1])) if len(td) > 2 else ("", "")
        body = " ".join(x for x in map(txt, re.findall(r"(?s)<a [^>]*>(.*?)</a>", td[-1])) if x)
        side = "v" if a.startswith("v") else side
        out.append((side + b.strip(". "), re.sub(r"⸤|⸥", " ", body)))
    return out


def damos(name):
    it = json.load(open(os.path.join(SRC, "DAMOS", DAMOS[name]), encoding="utf-8"))["item"]
    out, side = [], ""
    for l in it["content"].split("\n"):
        if l.strip() == "v.":
            side = "v"
            continue
        m = re.match(r"^\s*\.(\d+[ab]?)\s+(.*)$", l)
        if m:
            b = m.group(2).replace("\\/", "/").replace("⌞ ⌟", " ").replace("±", "+").replace(":m", "^m").replace(" vac.", " vacat")
            b = re.sub(r"(\*\d+)VAS", r"\1^VAS", re.sub(r",̣", ",", b)).replace("AUR+*", "AUR *")
            b = re.sub(r"(?<=[a-zA-Z])\d(?![\d^])", lambda x: "₀₁₂₃₄₅₆₇₈₉"[int(x.group(0))], b)  # a2 -> a₂, as LiBER
            out.append((side + m.group(1), re.sub(r"\s+", " ", re.sub(r"\]?vac\.|vacat", "", b)).strip()))
    return out


def lines(name, page):
    got = damos(name) if name in DAMOS else liber(page)
    for grp in MERGE.get(name, []):
        d = dict(got)
        if name in ("Tn316", "Un718"):  # the end of the word stands above the line: `ko-ma-we-te-` + `-ja`, `ka-` + `-ma`
            whole = d[grp[1]].rstrip("-") + d[grp[0]].strip()
        elif name == "Fr1202":
            whole = f"{d['B'].split(' OLE')[0]} {d['Ba']} OLE{d['B'].split(' OLE')[1]} {d['A']}"
        elif name == "Fp14":
            whole = f"{d['1b'].rsplit(' V ', 1)[0]} , {d['1a']} V {d['1b'].rsplit(' V ', 1)[1]}"
        elif name == "Ae303":  # i-je-ro-jo stands above ku-ru-so-jo
            whole = d[""].replace("ku-ru-so-jo", "ku-ru-so-jo " + d["a"])
        else:
            whole = f"{d[grp[1]].split(' OLE')[0]} , {d[grp[0]]} OLE{d[grp[1]].split(' OLE')[1]}"
        lab = re.sub(r"[abAB]", "", grp[-1]) or "1"
        i = next(i for i, x in enumerate(got) if x[0] in grp)
        got = [x for x in got if x[0] not in grp]
        got.insert(i, (lab, whole))
    n = 0
    for lab, body in got:
        body = re.sub(r"\s+", " ", re.sub(r"^\s*,\s*,|,\s*,", ",", re.sub(r"\bvacat\b", "", body))).strip(" ")
        if EMPTY.fullmatch(body):
            continue
        n += 1
        lab = lab or str(n)
        yield lab, body


def fetch():
    for name, page in (x for v in TABLETS.values() for x in v):
        p = os.path.join(SRC, "LiBER", "items", f"{page}.html")
        if os.path.exists(p):
            continue
        os.makedirs(os.path.dirname(p), exist_ok=True)
        r = subprocess.run(["curl", "-sS", "-m", "40", "-w", "%{http_code}", "-o", p + ".part", f"https://liber.cnr.it/tablet/view/{page}"], capture_output=True, text=True)
        if r.stdout != "200":
            sys.exit(f"{name}: {r.stdout} {r.stderr}: stopped")
        os.rename(p + ".part", p)
        print(name)
        time.sleep(4)


def main():
    if sys.argv[1:] == ["fetch"]:
        return fetch()
    pub, loc = ["key\tlabel\tref\ttext"], []
    for key, tabs in TABLETS.items():
        for name, page in tabs:
            ser, num = re.match(r"([A-Z][a-z]?)(\d+)", name).groups()
            for lab, body in lines(name, page):
                ref = f"{SITE.get(ser, 'PY')} {ser} {num} {lab.replace('v', 'v. ')}"
                pub.append(f"{key}\t{name}.{lab}\t{ref}\t{body if name in DAMOS else '@LiBER'}")
                if name not in DAMOS:
                    loc.append(f"{key}\t{name}.{lab}\t{body}")
    open(os.path.join(HERE, "base.tsv"), "w", encoding="utf-8").write("\n".join(pub) + "\n")
    open(os.path.join(SRC, "LiBER", "units-local.tsv"), "w", encoding="utf-8").write("\n".join(loc) + "\n")
    print(f"{len(pub) - 1} lines, {len(loc)} of them local")


if __name__ == "__main__":
    main()
