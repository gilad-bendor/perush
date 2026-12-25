#!/usr/bin/env python3
"""How the folder rendered a word: every annotated entry whose source line or פירוק bullet matches a regex, with its Hebrew.

  python3 -I -B tools/akk_prec.py [N] '<regex>' …     N (default 8): about N/4 examples from each corpus, and the total

Give a lemma as the פירוק writes it (`nêru`), a spelling (`ne-er-tam`) or a logogram (`É\\.GAL`); any language. For whole Sumerian
words over the Sumerian corpora, `sux_companions.py src` is better.
"""
import glob
import os
import re
import sys

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
N=8
E=[]
for f in glob.glob(R+'*/**/annotated*.rtl.md',recursive=True):
    lab=src=heb=''; par=''
    def push():
        if heb: E.append((f[len(R):].split('/')[0][:14]+'/'+os.path.basename(f)[10:-7],lab,src,heb,par))
    for l in open(f,encoding='utf-8'):
        if l.startswith('### '): push(); lab=l[4:].strip(); src=heb=par=''
        elif l.startswith('`') and not src: src=l.strip()
        elif l.startswith('> ') and not heb: heb=l[2:].strip()
        elif 'פירוק' in l[:14]: par=l.strip()
    push()
for q in sys.argv[1:]:
    if q.isdigit(): N=int(q); continue
    rx=re.compile(q); n=0; seen={}
    print('=====',q)
    for f,lab,src,heb,par in E:
        m=rx.search(src) or rx.search(par)
        if m:
            c=f.split('/')[0]; seen[c]=seen.get(c,0)+1; n+=1
            if seen[c]<=max(2,N//4) :
                i=par.find(m[0]); print(f'{f} {lab} | {src[:110]} | {heb[:120]}'+(f' | …{par[max(0,i-10):i+110]}' if i>=0 else ''))
    print('  total',n)
