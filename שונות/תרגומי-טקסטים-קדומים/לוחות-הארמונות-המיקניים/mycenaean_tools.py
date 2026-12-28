#!/usr/bin/env python3
"""Tools of the Mycenaean corpus (`לוחות-הארמונות-המיקניים/`, Round 16 run 1). Run with python3 -I -B from any folder.

A thin layer over ../כתבי-המלכים-הפרסיים/persian_tools.py (itself a layer over ../הסיודוס/hesiod_tools.py): this corpus's folder,
texts, base and word reader in their place; commands, tables and file formats are the same.

    mycenaean_tools.py units | verify [KEY...] [--strict] | build [KEY...] | gates | selftest
    mycenaean_tools.py brief KEY [FROM [TO]] [--blind]      per tablet line: the text, its words (lemma, gloss, parse)
    mycenaean_tools.py compile KEY DRAFT                    a draft (`## heading @tablet`, `### label`, `> Hebrew`, bullets) -> entries
    mycenaean_tools.py repiruk [KEY...] | grep REGEX [--all] | lemma REGEX | lexmap [REGEX]
    mycenaean_tools.py rank3 TABLET                         Palaima's English of a tablet: refused until the tablet is compiled
    mycenaean_tools.py missing                              word forms that lexicon.tsv does not have

Base: base.tsv (key, label, ref, text), made by make_base.py. Text from DAMOS (CC BY-NC-SA 4.0) stands there; `@LiBER` = the text is read
from ../sources/LiBER/units-local.tsv, which is git-ignored (all rights reserved) and never printed into a committed file.
lexicon.tsv: lemma (the Greek word behind the spelling, or the spelling itself), gloss, forms with their parse: ours.
"""
import functools
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(ROOT, "כתבי-המלכים-הפרסיים"))
import persian_tools as L  # noqa: E402

H = L.H
LOCAL = os.path.join(ROOT, "sources", "LiBER", "units-local.tsv")
P1, P2, P3 = "1-פילוס--האלים-והארמון", "2-פילוס--שמן-הבושם", "3-כרתים-ומיקנה"
TEXTS = {
    "TN": (P1, "כלי הזהב (Tn 316)", "", ""),
    "UN": (P1, "מנחות ומשתאות (Un)", "", ""),
    "EP": (P1, "הכוהנת והקהל (Ep 704, Eb 297)", "", ""),
    "ES": (P1, "המתן השנתי לפוסידון (Es)", "", ""),
    "SV": (P1, "אנשי הגבירה ורכוש המקדשים", "", ""),
    "FR": (P2, "שמן הבושם (Fr)", "", ""),
    "FP": (P3, "קנוסוס: לוח השמן לפי חודשים (Fp)", "", ""),
    "KN": (P3, "קנוסוס, כאניה ומיקנה: דבש, צמר ושמות אלים", "", ""),
}
LOGO = r"[⟦⟧\[\]]*(?:\*\d+(?:\^VAS)?|[A-Z][A-Z₂±]*(?:\^[A-Zmfx]+)?)(?:\+[A-Z*\d₂^]+)*[\[\]⟦⟧]*"


def parse_words(text):
    """Words with their lexicon entry. `lost`: a word wholly inside [ ]; a break in the clay is a pseudo-word `…` (the Hebrew shows […])."""
    out, inside = [], False
    for t in text.split():
        bare = re.sub(r"[\[\]⟦⟧'⸤⸥‹›]", "", t)
        opened, closed = "[" in t, "]" in t
        whole = bool(bare) and (inside or t.startswith("[")) and (closed or "[" in t) and re.fullmatch(r"\[?[^\[\]]+\]?", t) is not None
        inside = t.rfind("[") > t.rfind("]") if (opened or closed) else inside
        if bare and re.search(r"[a-z]", bare):
            c = L.lexicon().get(bare, [("?", "?", "?")])[0]
            out.append({"form": bare, "lost": whole and closed, "unsure": "̣" in t, "lemma": c[0], "gloss": c[1], "postag": c[2], "parse": f"'{c[1]}' {c[2]}"})
        elif bare and bare not in ",/":
            out.append({"form": bare, "lost": False, "unsure": False, "lemma": bare, "gloss": "sign or number", "postag": "", "parse": ""})
    return out


@functools.lru_cache(None)
def base():
    loc = {}
    if os.path.exists(LOCAL):
        for l in open(LOCAL, encoding="utf-8"):
            k, lab, t = l.rstrip("\n").split("\t")
            loc[(k, lab)] = t
    out = {}
    for k, lab, ref, text in list(L.tsv("base.tsv"))[1:]:
        local = text == "@LiBER"
        full = loc.get((k, lab), "") if local else text
        out.setdefault(k, []).append({"label": lab, "line": ref, "text": f"{ref} (LiBER)" if local else text, "src": full, "local": local, "mark": "",
                                      "words": parse_words(full), "n": 0})
    return out


def flat(s):
    if not L._FLAT:
        for k in base():
            for r in base()[k]:
                L._FLAT[r["text"]] = L.fold(re.sub(r"[\[\]⟦⟧'⸤⸥,/]|̣", " ", r["src"]))
    return L._FLAT[s] if s in L._FLAT else L.fold(s)


def broken(src):
    return bool(re.search(r"(^|\s)\]|\[(\s|$)|[^\s\[]\[$|^\]|\[\s*\]|\S\[\s|\s\]\S", src.strip()))


_check = H.check_line


def check_line(key, lab, heb, body, out, first_seen=None):
    """The checks of the Hesiod tool and the Persian one's traps, without its bracket rule; ours: a break in the clay shows as […] or …"""
    r = H.row(key, lab)
    bad = L._check(key, lab, heb, body, out, first_seen)
    if not r or not r["src"]:
        return bad
    plain = H.strip_marks(heb)
    if broken(r["src"]) != ("…" in heb) and "[היתר סוגריים" not in body:
        out.append(f"BRACKETS {key} {lab}: base and Hebrew differ in a break\n    {heb}\n    src: {r['src']}")
        bad += 1
    if re.search(r"[א-ת]\[|\][א-ת]", re.sub(rf"[{H.NIQ}]", "", heb)):
        out.append(f"BRACKETS {key} {lab}: a bracket inside a Hebrew word\n    {heb}")
        bad += 1
    # numbers: every numeral of the line stands in the Hebrew
    want = sorted(re.findall(r"(?<![\w*-])\d+(?![\w-])", re.sub("̣", "", re.sub(r"⟦.*?⟧", "", r["src"]))))
    have = sorted(re.findall(r"\d+", re.sub(r"\[\^[^\]]*\]", "", heb)))
    if want != have and "[היתר מספר" not in body:
        out.append(f"NUMBERS {key} {lab}: {want} in the text, {have} in the Hebrew\n    {heb}\n    src: {r['src']}")
        bad += 1
    for w in r["words"]:
        rx = L.hebrew().get(w["lemma"], ("", ""))[1]
        if rx and not re.search(rx, plain) and f"[סטייה: {w['lemma']}" not in body:
            out.append(f"STEM {key} {lab}: {w['form']} ({w['lemma']}): none of {rx}\n    {heb}")
            bad += 1
    for lm, hv, hp, star, _ in L.names(key):
        if star and re.search(H.RW + re.escape(hp) + H.RE_, heb):
            out.append(f"UNVOCALIZED {key} {lab}: {hv} is always vocalized\n    {heb}")
            bad += 1
    for c in H._table("7.3"):
        m = re.search(H.RW + "(?:" + L.bt(c[0]) + ")" + H.RE_, heb) if c[0].startswith("`") else None
        if m and f"[היתר מלכודת: {H.strip_marks(m.group(0))}" not in body:
            out.append(f"MISHEARD {key} {lab}: «{m.group(0)}» is heard as another word ({c[1]})\n    {heb}")
            bad += 1
    return bad


def piruk(r):
    seg = []
    for w in r["words"]:
        if w["gloss"] == "sign or number":
            continue
        n = L.raw_names().get(w["lemma"])
        he = L.bt(n[1]) if n else L.hebrew().get(w["lemma"], ("?",))[0]
        par = L.heb_parse(w["postag"])
        seg.append(f"`{w['form']}` – {w['lemma']}" + (f", {par}" if par else "") + (" (המלה משוחזרת)" if w["lost"] else "") + f' ("{he}")')
    return "- **פירוק:** " + "; ".join(seg) + "."


def rank3(tablet):
    keys = [k for k in H.present_keys() if any(x.split(".")[0] == tablet for x in (H.read_annotated(k) or ({}, []))[1])]
    if not keys:
        sys.exit(f"{tablet} is not compiled yet: your own lines first")
    n = re.sub(r"^([A-Z][a-z]?)(\d+).*$", r"\1\\S* ?\2\\b", tablet)
    for f in ("palaima-sources.txt", "palaima-feasting-appendix.txt"):
        p = os.path.join(ROOT, "sources", "Palaima-2004--Linear-B-sources", f)
        ls = open(p, encoding="utf-8").read().split("\n") if os.path.exists(p) else []
        for i, l in enumerate(ls):
            if re.search(r"\b(?:PY|KN|MY|KH) " + n, l):
                print(f"--- {f}:{i + 1}\n" + "\n".join(re.sub(r" {2,}", "  ", x) for x in ls[i:i + 34] if x.strip()))


def missing():
    for f in sorted({w["form"] for k in base() for r in base()[k] for w in r["words"] if w["lemma"] == "?"}):
        print(f)


def selftest():
    ok = H.cmd_selftest()
    for lem in {x[0] for v in L.lexicon().values() for x in v}:
        if lem not in L.hebrew() and lem not in L.raw_names():
            print(f"SELFTEST FAIL: no Hebrew for the lemma {lem}")
            ok = False
    for k in base():
        for r in base()[k]:
            for w in r["words"]:
                if w["lemma"] == "?":
                    print(f"SELFTEST FAIL: {k} {r['label']}: {w['form']} is not in lexicon.tsv")
                    ok = False
    return ok


for name in ("HERE", "TEXTS", "LOCAL", "parse_words", "base", "flat", "check_line", "piruk", "selftest"):
    setattr(L, name, globals()[name])
L.ALT = {"פילוס": ["פילי"]}
for fn in (L.lexicon, L.hebrew, L.raw_names, L.names, L.formulas):
    fn.cache_clear()
H.HERE, H.UNITS = HERE, {k: (t[0], t[1], None, None) for k, t in TEXTS.items()}
H.flat, H.check_line = flat, check_line
H.GENERATED = H.GENERATED.replace("persian_tools", "mycenaean_tools")
L.load_gates()


def main():
    a = sys.argv[1:]
    if a[:1] == ["rank3"] and len(a) == 2:
        return rank3(a[1])
    if a[:1] == ["missing"]:
        return missing()
    if not a or a[0] == "control":
        sys.exit(__doc__)
    return L.main()


if __name__ == "__main__":
    main()
