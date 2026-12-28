"""The tool of the corpus "law and death in Greece" (חוק-ומוות-ביוון/). Run: python3 -I -B greek_law_tools.py <command>

    units                      the texts (GT gold tablets, CY Cyrene, GO Gortyn), their units and words
    brief KEY [FROM [TO]]      the Greek of each unit, its words numbered with lemma and parse (no Hebrew): for a blind reading
    build [KEY…]               lines.md → annotated.rtl.md + translation.rtl.md; then the parallels index
    verify [KEY…] [--strict]   the checks below; exit code 1 on any error
    lexmap ['<lemma regex>']   lemma → its Hebrew, with counts; a lemma with several Hebrew words and a Hebrew word of
                               several lemmas show here
    grep '<regex>'             the unvocalized > lines
    missing KEY                the word forms that lexicon.tsv lacks
    selftest

Data (edit these only): <project>/base.tsv (made by make_bases.py; never by hand), lexicon.tsv (word form, lemma, parse code: see parse();
and, for a form that is parsed otherwise in one unit, a row "form@UNIT", the form spelled as in base.tsv, macrons kept),
<project>/lines.md, one entry per unit:
    ## heading
    ### B1.1
    > the Hebrew line
    = Hebrew for word 1 | word 2 | …          one item per Greek word; "-" = no Hebrew word of its own
    - **הקבלה:** … / - **הערות:** … / - **תרגומים:** … / - **הערת שוליים:** …
"= @B3.1" and "> @B3.1" copy the items or the line of an earlier unit.

verify: every unit once and in order; the count of items; every word in the lexicon; reserved words (Hesiod's, by the
lemmas of the unit, and this corpus's own); required LXX renderings; formulas (fixed strings by Greek regex); misheard
words; [ ] in the Hebrew only where the base has them; quoted labels exist; the built files equal lines.md.
Escapes in an entry: [היתר: <word>] [סטייה: <formula id>] [היתר סוגריים].
"""
import collections
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "הסיודוס"))
import hesiod_tools as H  # noqa: E402  its reserved words and traps bind this corpus too

P = {"GT": "1-לוחיות-הזהב", "CY": "2-חוק-הטהרה-של-קירנה", "GO": "3-חוקת-גורטין"}
NIQ = H.NIQ


def path(key, f):
    return os.path.join(HERE, P[key], f)


def base(key):
    return [l.rstrip("\n").split("\t") for l in open(path(key, "base.tsv"), encoding="utf-8")]


def words(g):
    """the word forms of a Greek unit: brackets, dots under letters, line marks and gaps removed"""
    g = re.sub(r"\{[^}]*\}", "", g).replace("|", "")
    g = re.sub(r"[\[\]⟨⟩()?“”]", "", g).replace("\u0323", "")
    g = unicodedata.normalize("NFC", unicodedata.normalize("NFD", g).replace("\u0323", ""))
    out = []
    for w in g.split():
        w = w.strip(".,·;:…‘")
        if re.search(r"[Α-Ωα-ωά-ώἀ-῾ϝhο]", w):
            out.append(w)
    return out


def fold(w):
    """lower case, one apostrophe, no macron: the key of a word in lexicon.tsv"""
    w = re.sub(r"[’'᾽ʼ]", "’", w.lower())
    return unicodedata.normalize("NFC", unicodedata.normalize("NFD", w).replace("\u0304", ""))


def at(w, lab):
    """the key of a row "form@UNIT": it keeps the macrons, so that ἄγει and ἄγε̄ι of one unit can differ"""
    return unicodedata.normalize("NFC", re.sub(r"[’'᾽ʼ]", "’", w.lower())) + "@" + lab


def look(lex, w, lab):
    """(lemma, parse code) of a word in its unit"""
    return lex.get(at(w, lab)) or lex.get(fold(w), ("", ""))


def lexicon(key):
    """{form: (lemma, parse code)}; the rows under "#@ GO" hold for that text only, and win there; "form@UNIT": see look()"""
    d, own, sec = {}, {}, None
    for l in open(os.path.join(HERE, "lexicon.tsv"), encoding="utf-8"):
        if l.startswith("#@"):
            sec = l[2:].split()[0]
        elif l.strip() and not l.startswith("#"):
            c = (l.split() + ["", ""])[:3]
            if "@" in c[0]:
                own[at(*c[0].split("@"))] = (c[1], c[2])
            elif sec is None:
                d[fold(c[0])] = (c[1], c[2])
            elif sec == key:
                own[fold(c[0])] = (c[1], c[2])
    return {**d, **own}


TENSE = {"P": "הווה", "I": "אימפרפקט", "A": "אאוריסט", "F": "עתיד", "R": "פרפקט", "L": "פלוסקוומפרפקט"}
MOOD = {"s": "סובייונקטיב", "o": "אופטטיב", "m": "ציווי", "n": "שם הפועל", "p": "בינוני", "i": ""}
CASE = {"N": "נושא", "G": "קניין", "D": "דאטיב", "A": "מושא", "V": "פנייה"}
NUM, GEN_ = {"s": "יחיד", "p": "רבים", "d": "זוגי"}, {"m": "זכר", "f": "נקבה", "n": "סתמי"}


def parse(c):
    """the codes of lexicon.tsv: noun "Gsf"; verb "As3s" (tense, mood, then M or V for the voice, person, number); participle "Ap.Nsm"."""
    m = re.fullmatch(r"([PIAFRL])([somnpi])([MV]?)(?:\.?(\d)([spd])|\.([NGDAV])([spd])([mfn]?)|)", c)
    if m:
        v = {"M": "מדיום", "V": "סביל", "": ""}[m[3]]
        r = f"{m[4]} {NUM[m[5]]}" if m[4] else f"{GEN_.get(m[8], '')} {NUM[m[7]]} {CASE[m[6]]}" if m[6] else ""
        return re.sub(r" +", " ", f"{TENSE[m[1]]} {MOOD[m[2]]} {v} {r}").strip()
    m = re.fullmatch(r"([NGDAV])([spd]?)([mfn]?)", c)
    if m:
        return re.sub(r" +", " ", f"{GEN_.get(m[3], '')} {NUM.get(m[2], '')} {CASE[m[1]]}").strip()
    if c in ("", "?"):
        return {"": "", "?": "אותיות שאינן מובנות"}[c]
    raise SystemExit("lexicon.tsv: unknown parse code " + c)


def read(key):
    """[(kind, …)]: ('h', heading) or ('l', label, hebrew, items, bullets)"""
    out, cur = [], None
    p = path(key, "lines.md")
    if not os.path.exists(p):
        return out
    for l in open(p, encoding="utf-8"):
        l = l.rstrip("\n")
        if l.startswith("## "):
            out.append(["h", l[3:]])
            cur = None
        elif l.startswith("### "):
            cur = ["l", l[4:].strip(), "", "", []]
            out.append(cur)
        elif cur and l.startswith("> "):
            cur[2] = l[2:].strip()
        elif cur and l.startswith("= "):
            cur[3] = l[2:].strip()
        elif cur and l.startswith("- "):
            cur[4].append(l)
        elif l.strip() and not l.startswith("<!--"):
            raise SystemExit(f"{key}: cannot read this line: {l}")
    by = {e[1]: e for e in out if e[0] == "l"}
    for e in out:
        if e[0] == "l":
            for i in (2, 3):
                m = re.fullmatch(r"@(\S+)", e[i])
                if m:
                    e[i] = by[m[1]][i]
    return out


def items(e):
    return [x.strip() for x in e[3].split("|")] if e[3] else []


# ---------------------------------------------------------------- the rules of this corpus (renderings.md §4–§6)
W, E, alt = H.W, H.E, H.alt
RESERVED = [
    (W + alt("יבם", "יבמה", "ייבום", "יבום", "לייבם", "חליצה") + E, None, "the levirate only in the notes: the kinsman נושא"),
    (W + alt("אנס", "אונס", "נאנסה", "אנסה") + E, None, "κάρτει οἴφω = בא על … בכוח: the law's own words"),
    (W + alt("כפר", "כיפר", "כפרה", "חטאת", "שעיר", "נידה", "נדה", "עולה") + E, None, "Leviticus's own words never: θύω = זבח, χίμαρος = תיש"),
    (W + alt("אשם") + E, "αιτι", "אָשָׁם of Leviticus never; אָשֵׁם only for αἴτιος"),
    (W + alt("תורה", "חסד", "ישועה", "משיח", "גאולה", "גואל", "תחייה", "גן עדן", "גיהינום", "נשמה", "גלגול") + E, None, "never"),
    (W + alt("מוות יומת", "מות יומת", "יומת") + E, None, "never"),
]
# (lemma regex, Hebrew regex, why)
REQUIRED = [
    (r"^εἰ$", r"אם", "αἰ = אם"),
    (r"^βέβηλος$", r"חו?ל", "βέβηλος = חֹל (LXX Lev 10:10)"),
    (r"^μιαίνω$", r"טמא|טימא", "μιαίνω = טִמֵּא (LXX Lev 11:24)"),
    (r"^μιαρός$", r"טמא", "μιαρός = טָמֵא"),
    (r"^καθαρός$|^καθαίρω$|^καθαρμός$", r"טה[ו]?ר|טיהו?ר", "καθαρός = טָהוֹר (LXX Lev 10:10)"),
    (r"^δέκατος$|^δεκάτη$", r"מעשר|עשיר", "δεκάτη = מַעֲשֵׂר (LXX Lev 27:30)"),
    (r"^ἐλεύθερος$", r"חורין", "ἐλεύθερος = בן חורין (the law corpus)"),
    (r"^δοῦλος$", r"עבד", "δοῦλος = עֶבֶד"), (r"^δούλη$", r"אמ[התו]", "δούλη = אָמָה"),
    (r"^οἰκεύς$", r"צמית", "ϝοικεύς = צָמִית"),
    (r"^δικαστής$", r"שופט", "δικαστής = שׁוֹפֵט"),
    (r"^δικάζω$", r"פסק|יפסוק|לפסוק|פסיק|פוסק", "δικάζω = פָּסַק"),
    (r"^κρίνω$", r"הכריע|יכריע|להכריע|פרד|פרוד|מכריע", "κρίνω = הִכְרִיעַ"),
    (r"^μάρτυς$", r"עדי?|עדים", "μάρτυς = עֵד"),
    (r"^μοιχεύω$", r"נואף|נאף", "μοιχεύω = נָאַף (LXX Exod 20:13)"),
    (r"^ψυχή$", r"נפש", "ψυχή = נֶפֶשׁ"), (r"^νόμος$", r"חוק", "νόμος = חֹק"),
    (r"^φυλή$", r"שבט", "φυλή = שֵׁבֶט"), (r"^ὄμνυμι$|^ἀπόμνυμι$", r"שבוע|ישבע|תישבע|להישבע|נשבע", "ὄμνυμι = נִשְׁבַּע"),
]
# id: (Greek regex on the folded words joined by spaces, Hebrew the unvocalized line must hold)
FORMULAS = {
    "earth-sky": (r"(γῆς|γᾶς) (παῖς|υἱός|ἠμι).*ἀστ", "זרועי־הכוכבים"),
    "thirst": (r"^διψα?[^ ]* (δ’ )?.*(αὖος|αὔη).*ἀπόλλυμαι|^δίψαι αὖος", "אובד"),
    "written": (r"ἆι ἔγρατται", "ככתוב"),
    "in-suit": (r"ἔνδικον", "נתון לדין"),
    "prop": (r"ζαμίαν .*βοτὸν τέλευν", "כקנס בהמה בוגרת"),
    "same": (r"τῶν αὐτῶν δησ", "אותם הדברים יידרשו"),
}
MISHEARD = ["מבקשת־המקלט", "שבע־ה?טובה", "הזר", "מאיין", "חסר־חבורה", "הזכה", "ברצון", "יציקות", "ילדתם", "ויבשה", "הכרים", "ושומרים", "אל תהיה", "לטמאים", "לידיים", "קוסמוס", "קוסמוסים", "המאומץ", "מאומץ", "לאחר", "לבא", "שליט", "האם", "אובד עצות", "גזע מעולה"]


def plain(h):
    return H.strip_marks(h)


def licence(key, g, lex, lab):
    ws = words(g)
    return " ".join([H.flat(g)] + [H.flat(look(lex, w, lab)[0]) for w in ws])


def verify(keys, strict=False):
    bad = 0

    def err(*a):
        nonlocal bad
        bad += 1
        print(*a)
    for key in keys or list(P):
        lex, b, es = lexicon(key), base(key), [e for e in read(key) if e[0] == "l"]
        labs = [a for a, _ in b]
        seen = [e[1] for e in es]
        if len(set(seen)) != len(seen) or [x for x in labs if x in seen] != seen:
            err(key, "labels doubled, unknown or out of order:", [x for x in seen if x not in labs or seen.count(x) > 1][:9])
        miss = [x for x in labs if x not in seen]
        if miss:
            print(f"{key}: {len(miss)} units not drafted: {miss[:6]} …")
            bad += strict
        text = dict(b)
        for _, lab, heb, _, bul in [e for e in es]:
            pass
        same = {}
        for e in es:
            _, lab, heb, _, bul = e
            g = text.get(lab, "")
            ws, its, body = words(g), items(e), " ".join(bul)
            pl = plain(heb)
            if not heb:
                err(key, lab, "no Hebrew line")
            if len(ws) != len(its):
                err(key, lab, f"{len(ws)} words, {len(its)} items:", " ".join(f"{w}={i}" for w, i in zip(ws, its)))
            for w in ws:
                if fold(w) not in lex:
                    err(key, lab, "not in lexicon.tsv:", w)
            lems = [look(lex, w, lab)[0] for w in ws]
            lic = licence(key, g, lex, lab)
            for rx, allow, why in H.RESERVED + RESERVED:
                m = re.search(rx, pl)
                if m and not (allow and re.search(allow, lic)) and m.group(0).strip() not in H.WHOLE_WORDS and \
                        not re.search(r"\[היתר: [^\]]*" + re.escape(m.group(0).strip()), body):
                    err(key, lab, f"RESERVED «{m.group(0).strip()}»: {why}\n    {heb}")
            for lrx, hrx, why in REQUIRED:
                if any(re.search(lrx, x) for x in lems) and not re.search(hrx, pl) and "[סטייה" not in body:
                    err(key, lab, f"REQUIRED {why}\n    {heb}")
            jo = " ".join(fold(w) for w in ws)
            for fid, (grx, h) in FORMULAS.items():
                if re.search(grx, jo) and h not in pl and f"[סטייה: {fid}" not in body:
                    err(key, lab, f"FORMULA {fid} → {h}\n    {heb}")
            for rx, cond, why in H.TRAPS:
                if re.search(rx, heb) and cond != "." and re.search(cond, lic):
                    err(key, lab, f"UNVOCALIZED {why}\n    {heb}")
            for rx in H.MISHEARD + MISHEARD:
                if key == "GO" and rx.startswith("אם ה"):  # a law: bare אם is "if", and the mother is always vocalized
                    continue
                m = re.search(H.RW + rx + H.RE_, heb)
                if m and f"[היתר: {plain(m.group(0))}" not in body:
                    err(key, lab, f"MISHEARD «{m.group(0)}»\n    {heb}")
            hb = re.sub(r"\[…\]", "", heb)
            whole = re.search(r"(?:^|\s\|?|\s)\[[^\[\]…]*?[Α-ωἀ-ῼϝ]{2,}[^\[\]…]*\](?=[\s,.·;”]|\|\s|\|?$)", g)
            if "[היתר סוגריים]" not in body and (("[" in hb and "[" not in g) or (whole and "[" not in hb)):
                err(key, lab, f"BRACKETS: a lost word stands in [ ] in the Greek, or only in the Hebrew\n    {heb}\n    {g}")
            for m in re.finditer(r"(?<![A-Za-z0-9.])([A-F]\d+[ab]?\.\d+|[IVX]+\.\d+[bc]?)(?![0-9])", body):
                if key != "CY" and m[1] not in text and m[1] not in dict(base("GO" if m[1][0] in "IVX" else "GT")):
                    err(key, lab, "a label that does not exist:", m[1])
            k = " ".join(H.flat(w) for w in ws)
            if len(ws) > 2:
                same.setdefault(k, []).append((lab, pl))
        for k, v in same.items():
            if len({H.nopunct(x[1]) for x in v}) > 1:
                print("  same Greek, different Hebrew:", v)
        for f, make in (("annotated.rtl.md", annotated), ("translation.rtl.md", translation)):
            if os.path.exists(path(key, f)):
                if open(path(key, f), encoding="utf-8").read() != make(key):
                    err(key, f, "is not what build makes: run build")
            elif strict:
                err(key, f, "missing")
        print(f"{key}: {len(es)} of {len(b)} units")
    print("problems:", bad)
    return bad == 0


ESC = re.compile(r" ?\[(?:היתר|סטייה)[^\]]*\]")
GEN = "<!--\nGENERATED FILE. Do not edit by hand.\nBuilt by ../greek_law_tools.py build from {}.\n-->\n\n"


def annotated(key):
    lex, text = lexicon(key), dict(base(key))
    head = open(path(key, "annotated--head.rtl.md"), encoding="utf-8").read().rstrip("\n") if os.path.exists(path(key, "annotated--head.rtl.md")) else "# " + P[key]
    out = [GEN.format("lines.md, base.tsv and ../lexicon.tsv") + head]
    for e in read(key):
        if e[0] == "h":
            out.append(f"\n## {e[1]}")
            continue
        _, lab, heb, _, bul = e
        ps = []
        for w, i in zip(words(text[lab]), items(e)):
            lem, prs = look(lex, w, lab)
            ps.append(f"`{w}`" + (f" – {lem}" if lem not in ("", "—") else "") + (f", {parse(prs)}" if prs else "") + (f' ("{i}")' if i != "-" else ""))
        out.append(f"\n### {lab}\n`{text[lab]}`\n> {heb}\n- **פירוק:** " + "; ".join(ps) + "." + "".join("\n" + re.sub(r" ?\[(?:היתר|סטייה)[^\]]*\]", "", b) for b in bul if re.sub(r"\[(?:היתר|סטייה)[^\]]*\]|- ", "", b).strip()))
    return "\n".join(out) + "\n"


def translation(key):
    intro = open(path(key, "translation--intro.rtl.md"), encoding="utf-8").read().rstrip("\n") if os.path.exists(path(key, "translation--intro.rtl.md")) else "# " + P[key]
    out, notes = [GEN.format("translation--intro.rtl.md and lines.md") + intro], []
    for e in read(key):
        if e[0] == "h":
            out.append(f"\n## {e[1]}\n")
            continue
        ref = ""
        for b in e[4]:
            if b.startswith("- **הערת שוליים:**"):
                notes.append(ESC.sub("", b.split(":**", 1)[1]).strip())
                ref = f"[^{len(notes)}]"
        out.append(f"**{e[1]}** {e[2]}{ref}  ")
    return "\n".join(out) + "\n" + ("\n---\n\n" + "\n\n".join(f"[^{n}]: {x}" for n, x in enumerate(notes, 1)) + "\n" if notes else "")


BOOKS = "בראשית שמות ויקרא במדבר דברים יהושע שופטים ישעיהו ירמיהו יחזקאל הושע יואל עמוס יונה מיכה נחום חבקוק צפניה חגי זכריה מלאכי תהלים תהילים משלי איוב רות איכה קהלת אסתר דניאל עזרא נחמיה".split()
BOOKRX = r"(?:שמואל [אב]|מלכים [אב]|דברי הימים [אב]|שיר השירים|" + "|".join(BOOKS) + r") [א-ת]+:[א-ת]+(?:[–-][א-ת]+)?"


def index(keys):
    p = os.path.join(HERE, "parallels-index.md")
    head = open(p, encoding="utf-8").read().split("## The table")[0] if os.path.exists(p) else "# Parallels index\n\n"
    rows = []
    for key in keys:
        for e in read(key):
            if e[0] == "l":
                for b in e[4]:
                    if b.startswith("- **הקבלה:**"):
                        t = ESC.sub("", b.split(":**", 1)[1]).strip()
                        tag = re.match(r"\[(\w+)\]", t)
                        vs = re.findall(BOOKRX, t)
                        rows.append(f"| {key} {e[1]} | {tag[1] if tag else '**no tag**'} | {'; '.join(dict.fromkeys(vs)) or '**no verse**'} | {re.sub(r'^\[\w+\] ?', '', t).replace('|', '/')} |")
    open(p, "w", encoding="utf-8").write(head + "## The table (built by `greek_law_tools.py build`)\n\n| Unit | Tag | Verses | Note |\n|---|---|---|---|\n" + "\n".join(rows) + "\n")
    print(len(rows), "index rows;", sum("**no" in r for r in rows), "without a tag or a verse")


def lexmap(rx="."):
    m, r = collections.defaultdict(collections.Counter), collections.defaultdict(set)
    for key in P:
        lex, text = lexicon(key), dict(base(key))
        for e in read(key):
            if e[0] == "l":
                for w, i in zip(words(text[e[1]]), items(e)):
                    m[look(lex, w, e[1])[0]][plain(i)] += 1
                    r[plain(i)].add(look(lex, w, e[1])[0])
    for l in sorted(m):
        if re.search(rx, l):
            print(l, "→", "; ".join(f"{h} {n}" for h, n in m[l].most_common()), "" if len(m[l]) == 1 else " ◄")
    if rx == ".":
        print("\nOne Hebrew, several lemmas:")
        for h in sorted(r):
            if len(r[h]) > 1 and h != "-":
                print(f"  {h}: {', '.join(sorted(r[h]))}")


def main():
    a = sys.argv[1:]
    cmd, rest = (a[0] if a else ""), [x for x in a[1:] if not x.startswith("--")]
    if cmd == "units":
        for k in P:
            b = base(k)
            print(k, P[k], len(b), "units,", sum(len(words(x[1])) for x in b), "words")
    elif cmd == "missing":
        lex = lexicon(rest[0])
        for w in dict.fromkeys(fold(w) for _, g in base(rest[0]) for w in words(g)):
            if w not in lex:
                print(w)
    elif cmd == "brief":
        lex, b = lexicon(rest[0]), base(rest[0])
        labs = [x for x, _ in b]
        i = labs.index(rest[1]) if len(rest) > 1 else 0
        j = labs.index(rest[2]) + 1 if len(rest) > 2 else (i + 1 if len(rest) > 1 else len(b))
        for lab, g in b[i:j]:
            print(f"### {lab}\n{g}\n  " + "  ".join(f"{n}.{w}" + (f"[{look(lex, w, lab)[0]}]" if fold(w) in lex else "") for n, w in enumerate(words(g), 1)))
    elif cmd == "build":
        for k in rest or list(P):
            open(path(k, "annotated.rtl.md"), "w", encoding="utf-8").write(annotated(k))
            open(path(k, "translation.rtl.md"), "w", encoding="utf-8").write(translation(k))
        index(list(P))
        sys.exit(0 if verify(rest) else 1)
    elif cmd == "verify":
        sys.exit(0 if verify(rest, "--strict" in a) else 1)
    elif cmd == "lexmap":
        lexmap(rest[0] if rest else ".")
    elif cmd == "grep":
        for k in P:
            for e in read(k):
                if e[0] == "l" and re.search(rest[0], plain(e[2])):
                    print(k, e[1], e[2])
    elif cmd == "selftest":
        assert words("[Ἀπ]ὸ γυναικὸς {ιι} ὅ [τ|ι κα] … λα|γάσει· . .") == ["Ἀπὸ", "γυναικὸς", "ὅ", "τι", "κα", "λαγάσει"]
        assert words("τὸν | κόσμ[ο]ν") == ["τὸν", "κόσμον"] and re.search(RESERVED[0][0], "ולייבם אותה") and not re.search(RESERVED[2][0], "יכפור")
        assert re.findall(BOOKRX, "`x` (ויקרא ד:יב) ו(מלכים ב ד:א)") == ["ויקרא ד:יב", "מלכים ב ד:א"]
        gl = lexicon("GO")  # one form, two parses
        assert look(gl, "ἐς", "V.9")[0] == "ἐκ" and look(gl, "ἐς", "I.23")[0] == "εἰς"
        assert look(gl, "ἄγει", "I.2")[1] == "Pi3s" and look(gl, "ἄγε̄ι", "I.2")[1] == "Ps3s"
        for k, rx in (("GT", 157), ("CY", 59), ("GO", 166)):
            assert len(base(k)) == rx
        print("selftest: ok")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
