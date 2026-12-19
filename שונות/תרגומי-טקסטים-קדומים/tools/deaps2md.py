#!/usr/bin/env python3
"""DEAPS (Digital Editions of Aramaic and Phoenician Sources, deaps.osu.edu) record pages -> line data.

DEAPS states no licence: its editions are CONSULTED (git-ignored under sources/DEAPS/), never committed.

  python3 -I tools/deaps2md.py fetch <id>... [--dir sources/DEAPS/raw]   # raw HTML (a 500 page is retried)
  python3 -I tools/deaps2md.py parse <raw.html>                           # TSV: seq, part, side, column, line, text, translation
  python3 -I tools/deaps2md.py meta <raw.html>                            # title, TAD, Cowley references, line count

As a library: parse(path) -> (meta, lines); each line a dict with seq, part, side, column, line, text, tr.
The edition's words are joined by spaces; DEAPS writes no final letter forms (מלכ). The editor's translation lines
are paired with the edition's lines by order (DEAPS prints them as two parallel sequences of grid rows).
"""
import html, re, subprocess, sys, time, os

def fetch(ids, d):
    os.makedirs(d, exist_ok=True)
    for i in ids:
        p = os.path.join(d, f'{i}.html')
        for attempt in range(5):
            subprocess.run(['curl', '-s', '-m', '120', '-o', p, f'https://deaps.osu.edu/text_objects/{i}'])
            if os.path.getsize(p) > 10000 and '500 Internal Server Error' not in open(p, encoding='utf-8').read(3000):
                break
            time.sleep(3 + 3 * attempt)
        print(i, os.path.getsize(p))

def _txt(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()

def parse(path):
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'<script.*?</script>', '', s, flags=re.S)
    flat = [l.strip() for l in html.unescape(re.sub(r'<[^>]+>', '\n', s)).split('\n') if l.strip()]
    meta = {'name': flat[0] if flat else ''}
    meta['tad'] = next((l for l in flat if re.match(r'TAD [A-D]\.', l)), '')
    meta['cowley'] = sorted(set(re.findall(r'Cowley,? (?:no\.? ?)?(\d+)', _txt(s))))
    # edition rows: <div class='grid-text … grid-text-0 …' lang='oar'> … </div>; translation rows: grid-text-1 lang='en'
    rows = re.findall(r"<div class='grid-text [^']*grid-text-(\d)[^']*' dir='(?:rtl|ltr)' lang='([a-z]+)'>(.*?)</div>\s*(?=<div class='grid-text|<h3|</div>|<div)", s, re.S)
    ed, tr = [], []
    for kind, lang, body in rows:
        if kind == '0':
            info = re.search(r'part: ([^;<]*); side: ([^;<]*); column: ([^<]*)</span><span class="line_info d-block">\s*line: ([^<]*)<', body)
            words = [html.unescape(w).strip() for w in re.findall(r'highlightMe">(.*?)</button>', body, re.S)]
            part, side, col, line = (x.strip() for x in info.groups()) if info else ('', '', '', '')
            ed.append({'seq': len(ed) + 1, 'part': part, 'side': side, 'column': col, 'line': line, 'text': ' '.join(words)})
        elif lang == 'en':
            tr.append(_txt(body))
    for i, l in enumerate(ed):
        l['tr'] = tr[i] if i < len(tr) else ''
    meta['lines'] = len(ed); meta['translation_lines'] = len(tr)
    return meta, ed

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == 'fetch':
        d = 'sources/DEAPS/raw'
        if '--dir' in a:
            d = a[a.index('--dir') + 1]; a = a[:a.index('--dir')]
        fetch(a[1:], d)
    elif a[0] == 'parse':
        m, ed = parse(a[1])
        for l in ed:
            print('\t'.join(str(l[k]) for k in ('seq', 'part', 'side', 'column', 'line', 'text', 'tr')))
    elif a[0] == 'meta':
        for p in a[1:]:
            m, ed = parse(p)
            print(os.path.basename(p), m)
