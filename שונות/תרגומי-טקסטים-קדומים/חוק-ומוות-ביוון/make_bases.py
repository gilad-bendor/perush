"""Make the three base.tsv files of this corpus from ../sources (python3 -I make_bases.py). Label TAB Greek.

1 gold tablets   Tzifopoulos 2010, appendix 1: one unit per verse (his " | "), label <tablet>.<verse>
2 Cyrene         IGCyr igcyr016700.xml: one unit per clause (full stop, raised dot), label = the stone's line where it starts
               (in 3 as in the others: ⟨ ⟩ letters the mason left out, { } letters he cut in error; Buck prints ( ) and ⟨ ⟩)
3 Gortyn         gortyn--buck-1910.txt (our transcription): one unit per clause, label <column>.<line where it starts>
"|" in the text of 2 and 3 marks the stone's line ends. Two units that start in one line: the second gets b, the third c.
"""
import os
import re
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "sources")
P = {"GT": "1-לוחיות-הזהב", "CY": "2-חוק-הטהרה-של-קירנה", "GO": "3-חוקת-גורטין"}


def save(key, rows):
    labs = [a for a, _ in rows]
    assert len(set(labs)) == len(labs), [a for a in labs if labs.count(a) > 1]
    with open(os.path.join(HERE, P[key], "base.tsv"), "w", encoding="utf-8") as f:
        f.write("".join(f"{a}\t{unicodedata.normalize('NFC', re.sub(r' +', ' ', b).strip())}\n" for a, b in rows))
    print(key, len(rows), "units")


# tablets whose verse ends Tzifopoulos does not mark with "|": the lines of the gold after which a unit ends
ENDS = {"A4": [1], "B3": [1, 2], "B4": [1, 2], "B5": [1, 2], "B7": [1, 2], "B6": [], "B10": range(1, 16),
        "B11": range(1, 21), "D3": [5], "D5": [1], "E3": [], "D4": [], "E5": [3], "B2": []}
SKIP = {"C1"}          # letters among which a few words can be read: described, not translated


def tablets():
    t = open(os.path.join(SRC, "Tzifopoulos-2010--Paradise-Earned", "appendix-1--all-texts.txt"), encoding="utf-8").read()
    out = []
    parts = re.split(r"^([A-F]\d{1,2}) ?(?=[A-Z][a-z]+)", t, flags=re.M)
    for sig, body in zip(parts[1::2], parts[2::2]):
        if sig in SKIP:
            continue
        body = body.split("Bibliography:", 1)[1].split("\n", 1)[1]
        lines = []
        for ln in body.split("\n"):
            s = ln.strip()
            if re.match(r"^(Group|Line|Lines|Tsantsan|This group|Εὐξένα Bern|\|)", s):
                break
            if not s or s in ("col. I", "col. II") or s.startswith("versus a dextra"):
                continue
            lines.append(re.sub(r"^\d+\s+", "", s))
        if sig == "D2":      # two leaves; Tzifopoulos prints them one after the other as A and B
            i = next(k for k, x in enumerate(lines) if x.startswith("Β "))
            sets = [("D2a", [re.sub(r"^[ΑA]\s+", "", lines[0])] + lines[1:i]), ("D2b", [re.sub(r"^Β\s+", "", lines[i])] + lines[i + 1:])]
        else:
            sets = [(sig, [re.sub(r"^(A|B|Ca|Cb)\s{2,}", "", x) for x in lines])]
        for s2, ls in sets:
            ends = ENDS.get(sig, [])
            txt = ""
            for k, x in enumerate(ls, 1):
                x = re.sub(r"^(Obverse|Reverse): ?", lambda m: "" if m[1] == "Obverse" else "| ", x)
                txt = (txt[:-1] if txt.endswith("-") and not txt.endswith(" -") else txt + " ") + x
                if k in ends:
                    txt += " |"
            txt = txt.replace("καρπασίμοισι· “", "καρπασίμοισι· | “").replace("Ἀνδρικεπα-", "Ἀνδρικεπα").replace("Βριμώ, εἴσιθ", "Βριμώ, | εἴσιθ")
            us = [u.strip() for u in txt.split("|") if u.strip()]
            for n, u in enumerate(us, 1):
                u = u.replace("«", "“").replace("»", "”").replace("- " * 3, "- ")
                u = re.sub(r"\{(\w*)\}", r"{\1}", re.sub(r"(?:- ?){2,}", "… ", u))
                for a, b in {"[o]": "[ο]", "õ": "ο͂", "v ": "", "ΑIΓIΔΔΩ": "ΑΙΓΙΔΔΩ", "Γ̣YΑ̣ΤΗΡ": "Γ̣ΥΑ̣ΤΗΡ", " (written upside down)": ""}.items():
                    u = u.replace(a, b)
                out.append((f"{s2}.{n}", re.sub(r"<\s*", "⟨", u).replace(">", "⟩")))
    save("GT", out)


def clauses(text, lab):
    """text with \x01<n>\x02 line marks → units ending in . or · ; the mark stays as | between words' letters."""
    out, line, seen = [], None, {}
    for seg in re.split(r"(?<=[.·;])(?=[\s\x01])|\x03", text):
        marks = re.findall(r"\x01([^\x02]*)\x02", seg)
        lead = re.match(r"^\s*(?:\x01([^\x02]*)\x02\s*)+", seg)
        if lead:
            line = re.findall(r"\x01([^\x02]*)\x02", lead.group(0))[-1]
            seg = seg[lead.end():]
        body = re.sub(r"\s*\x01[^\x02]*\x02\s*$", "", seg)
        body = re.sub(r"\x01[^\x02]*\x02", "|", body).strip()
        if re.search(r"[Α-Ωα-ωά-ώἀ-῾]", body):
            a = lab(line)
            seen[a] = seen.get(a, 0) + 1
            out.append((a + ("" if seen[a] == 1 else "abcdefg"[seen[a] - 1]), body))
        if marks:
            line = marks[-1]
    return out


def gortyn():
    txt = ""
    for l in open(os.path.join(SRC, "Gortyn--public-domain-editions", "gortyn--buck-1910.txt"), encoding="utf-8"):
        if l.startswith("#"):
            continue
        c, n, x = l.rstrip("\n").split("\t")
        mark = f"\x01{c}.{n}\x02"
        txt = (txt[:-1] + mark if txt.endswith("-") else txt + f" {mark} ") + x.replace("¶", "\x03").replace("⟨", "{").replace("⟩", "}").replace("(", "⟨").replace(")", "⟩")
    save("GO", clauses(re.sub(r" +", " ", txt), lambda a: a))


def cyrene():
    t = open(os.path.join(SRC, "IGCyr", "igcyr016700.xml"), encoding="utf-8").read()
    t = t[t.index('<div type="edition"'):]
    t = t[:t.index("</div>")]
    t = re.sub(r"<head>.*?</head>|<note.*?</note>", "", t, flags=re.S)
    t = re.sub(r"\s*\n\s*", " ", t)
    t = re.sub(r"<surplus>\s*<milestone[^>]*/>\s*</surplus>", "", t)       # a dividing stroke cut inside a word (31)
    t = re.sub(r'<lb n="31a"/>', "", t)
    t = re.sub(r'<supplied[^>]*>\s*<milestone[^>]*/>\s*</supplied>', "", t)
    t = re.sub(r'<lb n="\d+a"/>|<milestone unit="side"[^>]*/>', "\x03", t)      # paragraphoi and the second side open a unit
    t = t.replace("νομ ", "νομ").replace("ἀπò", "ἀπὸ").replace("δ' ", "δ’ ")
    t = re.sub(r'\s*<lb n="(\d+)" break="no"/>', "\x01\\1\x02", t)
    t = re.sub(r'\s*<lb n="(\d+)"/>', " \x01\\1\x02 ", t)
    t = re.sub(r"<choice>.*?<corr[^>]*>(.*?)</corr>.*?</choice>", r"⟨\1⟩", t)
    t = re.sub(r'<supplied reason="lost"[^>]*>(.*?)</supplied>', r"[\1]", t)
    t = re.sub(r'<supplied[^>]*>(.*?)</supplied>', r"⟨\1⟩", t)
    t = re.sub(r"<surplus>(.*?)</surplus>", r"{\1}", t)
    t = re.sub(r"<gap[^>]*/>", "[…]", t)
    t = re.sub(r"<[^>]+>", "", t)
    t = t.replace("][", "").replace("] [", " ").replace("·.", "·").replace("[ ", "[").replace(" ·", "·")
    t = re.sub(r"α⟨ὐ⟩τὸς", "α⟨ὐ⟩τὸς", t)
    save("CY", clauses(re.sub(r" +", " ", t), lambda a: a))


if __name__ == "__main__":
    tablets()
    cyrene()
    gortyn()
