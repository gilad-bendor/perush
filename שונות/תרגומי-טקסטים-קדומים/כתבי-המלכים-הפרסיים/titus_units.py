#!/usr/bin/env python3
"""Make the two git-ignored tables of this corpus from TITUS's pages: python3 -I -B titus_units.py

in:   ../sources/TITUS/apers/apers*.htm (tools/sources_sync.py fetch --only TITUS/apers)
out:  ../sources/TITUS/apers/units-local.tsv   the words of the units marked @TITUS in base.tsv
      ../sources/TITUS/apers/control.tsv       TITUS's words for all other units (persian_tools.py control)
TITUS may not be republished: nothing of this goes into a committed file. The units are cut by the word counts of base.tsv
(COUNTS: units where Tolman, our base, has a word more or fewer). `[word]`: no sign of it stands on the stone."""
import difflib
import glob
import html
import os
import re
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "sources", "TITUS", "apers")
COUNTS = {("DB", "50.10"): 14}
IDE=[(r'^XŠyanām$|^XŠānām$','xšāyaϑiyānām'),(r'^XŠhyā$|^XŠyahyā$|^XŠyā$','xšāyaϑiyahyā'),(r'^XŠy?a?m$','xšāyaϑiyam'),(r'^XŠ$','xšāyaϑiya'),
 (r'^AMh?ā$|^AMha$','Auramazdāhā'),(r'^AMm$','Auramazdām'),(r'^AMmaiy$','Auramazdāmaiy'),(r'^AM$','Auramazdā'),(r'^DHy?unām$|^DHnām$','dahyūnām'),(r'^DHum$','dahyāum'),(r'^BUyā$','būmiyā'),(r'^BU$','būmī')]
SUB=[('Kabūj','Kambūj'),('Gadār','Gandār'),('Zraka','Zranka'),('Hiduš','Hinduš'),('Hidauv','Hindauv'),('Hiduya','Hinduya'),('badak','bandak'),('hadugā','handugā'),
 ('Vidafarnā','Vindafarnā'),('Ciçataxm','Ciçantaxm'),('Naditabair','Nadintabair'),('Skuxa','Skunxa'),('Gadutava','Gandutava'),('ϑadayā','ϑandayā'),('ϑadaya','ϑandaya'),
 ('ragam','rangam'),('mgum','magum'),('Vištāspahya','Vištāspahyā')]
EX={'atar':'antar','hatiy':'hantiy','baratiy':'barantiy','abaratā':'abarantā','āhatā':'āhantā','āhata':'āhantā','āhāta':'āhantā','akunavayatā':'akunavayantā','akunavatā':'akunavantā',
 'aϑaha':'aϑanha','aϑaham':'aϑanham','abaraha':'abaranha','yaudatim':'yaudantim','raxϑatuv':'raxϑantuv','arika':'arīka','arikā':'arīkā','xšapavā':'xšapavā','āyatā':'āyantā',
 'parūvnām':'parūnām','dahyūvnām':'dahyūnām','vašnā':'vašnā','amuϑa':'amunϑa','bagāha':'bagāha','Dārayavahauš':'Dārayavahauš','uvāpašiyam':'uvāipašiyam','ufrastam':'ufrastam',
 'maniyāhay':'maniyāhaiy','apagaudaya':'apagaudaya','Uvārazmīy':'Uvārazmīy','Auramaz<d>ām':'Auramazdām','aϑiy':'abiy','8':'VIII','9':'IX','2':'II','23':'XXIII','14':'XIV','10':'X','1':'I','26':'XXVI','27':'XXVII','15':'XV','25':'XXV','22':'XXII','18':'XVIII','12':'XII','5':'V','7':'VII','13':'XIII','19':'XIX','40':'XL','20':'XX','avāja':'avājan','aja':'ajan','kartā':'kartā','viyakanam':'viyakanam','fraharavam':'fraharavam','āgariya':'āgariya',
 'dāraniyakarā':'daraniyakarā','xšnnutam':'xšnutam','nc̣Čՙyākama':'niyākama'}
def norm(w):
    w=w.strip('?!')
    for a,b in IDE:
        if re.match(a,w): return b
    if w in EX: return EX[w]
    for a,b in SUB[:-1]: w=w.replace(a,b)
    return w
KEYS=[('DB',['DB1','DB2','DB3','DB4','DB5']),('DC',['DBb','DBc','DBd','DBe','DBf','DBg','DBh','DBi','DBj','DBk']),('NA',['DNa']),('NB',['DNb']),('NC',['DNc','DNd']),('NE',['DN/Dne']),('PD',['DPd']),('PE',['DPe']),('PH',['DPh']),('SE',['DSe']),('SF',['DSf']),('SA',['DSab']),('ZC',['DZc']),('XH',['XPh']),('XF',['XPf']),('XA',['XPa']),('XL',['XPl']),('XV',['XV']),('DH',['D2Ha']),('AS',['A2Sa'])]


def parse(f):
    s=open(f,encoding='utf-8',errors='replace').read()
    out=[];text=None;line=None;ver=''
    for m in re.finditer(r'<span id=h2><!Level 2>Text: (.*?)<A|<span id=h(\d)><!Level \d>(.*?)<A NAME|<span id=(utopx16|ceop16|ceopi16)>(.*?)</span>',s,re.S):
        if m.group(1): text=m.group(1).strip().rstrip('.');line=None;continue
        if m.group(2):
            lab=re.sub(r'<[^>]+>','',m.group(3)).strip(); line=lab; out.append({'text':text,'line':lab,'t':'','n':'','c':''}); continue
        k={'utopx16':'c','ceop16':'t','ceopi16':'n'}[m.group(4)]
        v=html.unescape(re.sub(r'<[^>]+>','',m.group(5))); v=re.sub(r'\s+',' ',v).strip()
        if not out or out[-1]['text']!=text: out.append({'text':text,'line':'?','t':'','n':'','c':''})
        out[-1][k]=(out[-1][k]+' '+v).strip()
    return out


def fold(s):
    return "".join(c for c in unicodedata.normalize("NFD", re.sub(r"[^\w]", "", s.lower().replace("ϑ", "th").replace("ç", "c"))) if not unicodedata.combining(c))


def align(a, b):
    """pairs (i, j) of the best common order, by likeness of the words"""
    best = [[0.0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) - 1, -1, -1):
        for j in range(len(b) - 1, -1, -1):
            r = difflib.SequenceMatcher(None, a[i], b[j], False).ratio() if abs(i - j) < 40 else 0
            best[i][j] = max(best[i + 1][j], best[i][j + 1], best[i + 1][j + 1] + r - 0.45 if r > 0.55 else 0)
    i = j = 0
    while i < len(a) and j < len(b):
        if best[i][j] == best[i + 1][j]:
            i += 1
        elif best[i][j] == best[i][j + 1]:
            j += 1
        else:
            yield i, j
            i, j = i + 1, j + 1


def words(recs, t):
    """[(word, unsure, wholly lost)]: the normalized words, with the loss marks of the sign transliteration beside them"""
    ws, dam, inb = [], [], False
    for r in recs:
        if r["text"] != t:
            continue
        for w in r["n"].replace("/", "").split(":"):
            for x in w.split():
                if re.search(r"\w", x):
                    x = x.strip("!")
                    m = re.match(r"^1(martiyam?)$", x)
                    ws += [(norm(y), "?" in x) for y in (["1", m.group(1)] if m else [x])]
        for w in r["t"].split(":"):
            full, some = True, False
            for ch in w:
                if ch == "[":
                    inb = True
                elif ch == "]":
                    inb = False
                elif ch.isalnum():
                    some, full = True, full and inb
            if some:
                dam.append((fold(w), full))
    if len(dam) != len(ws):  # align by content
        a, b, lost = [fold(w) for w, _ in ws], [d[0] for d in dam], [False] * len(ws)
        for i, j in align(a, b):
            lost[i] = dam[j][1]
    else:
        lost = [d[1] for d in dam]
    return [(w, u, x) for (w, u), x in zip(ws, lost)]


def main():
    recs = [r for f in sorted(glob.glob(os.path.join(D, "apers*.htm"))) for r in parse(f)]
    if not recs:
        raise SystemExit(f"no pages in {D}")
    rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(HERE, "base.tsv"), encoding="utf-8")][1:]
    loc, ctl, texts = ["key\tlabel\tline\ttext"], [], dict(KEYS)
    for key, ts in KEYS:
        ws, i = [w for t in ts for w in words(recs, t)], 0
        for k, lab, line, n, text in rows:
            if k != key:
                continue
            n = COUNTS.get((k, lab), int(n))
            seg, i = ws[i:i + n], i + n
            if text == "@TITUS":
                loc.append("\t".join([k, lab, line, " ".join((f"[{w}]" if x else w) + ("(?)" if u else "") for w, u, x in seg)]))
            else:
                ctl.append("\t".join([k, lab, " ".join(w for w, _, _ in seg)]))
        if i != len(ws):
            print(f"{key}: {len(ws)} words in TITUS, {i} in base.tsv")
    for name, out in (("units-local.tsv", loc), ("control.tsv", ctl)):
        with open(os.path.join(D, name), "w", encoding="utf-8") as f:
            f.write("\n".join(out) + "\n")
    print(f"{len(loc) - 1} local units, {len(ctl)} for the control")


if __name__ == "__main__":
    main()
