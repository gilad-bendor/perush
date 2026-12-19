#!/usr/bin/env python3
"""Fetch the page image of a printed page of an archive.org book (public-domain items only; guidelines §2.3).

  python3 -I tools/archive_page.py <identifier> <printed page | nLEAF> <out-dir> [--w 1600]

The printed page number is mapped to its leaf by the item's `<id>_page_numbers.json` (cached in <out-dir>);
`n247` asks for the leaf index directly (0-based, as archive.org's `page/n<i>` URLs). Prints the image path.
Images are working material: keep them in the scratchpad, never commit them.
"""
import json, os, subprocess, sys

def main(a):
    if len(a) < 3:
        sys.exit(__doc__)
    ident, page, out = a[0], a[1], a[2]
    w = a[a.index('--w') + 1] if '--w' in a else '1600'
    os.makedirs(out, exist_ok=True)
    if page.startswith('n'):
        idx = int(page[1:])
    else:
        pn = os.path.join(out, f'{ident}_page_numbers.json')
        if not os.path.exists(pn):
            subprocess.run(['curl', '-s', '-L', '-m', '60', '-o', pn,
                            f'https://archive.org/download/{ident}/{ident}_page_numbers.json'], check=True)
        pages = json.load(open(pn))['pages']
        hit = [p['leafNum'] for p in pages if p['pageNumber'] == page]
        if not hit:
            sys.exit(f'page {page} not in the page map')
        idx = hit[0] - 1
    path = os.path.join(out, f'{ident}_n{idx}_w{w}.jpg')
    if not os.path.exists(path) or os.path.getsize(path) < 5000:
        subprocess.run(['curl', '-s', '-L', '-m', '120', '-o', path,
                        f'https://archive.org/download/{ident}/page/n{idx}_w{w}.jpg'], check=True)
    print(path)

if __name__ == '__main__':
    main(sys.argv[1:])
