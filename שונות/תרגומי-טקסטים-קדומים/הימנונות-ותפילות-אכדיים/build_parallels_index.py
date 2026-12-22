"""Rebuild the table of parallels-index.md from every `### Parallels index (<part>)` table of the five project.md files.

    python3 -I build_parallels_index.py

The machinery is ../אגדות-מלכים/build_parallels_index.py (imported); the key findings above `## The table` are kept.
A Line cell carries its text key (`ISA 9`, `AGA v35'`). Written 2026-12-22 (Round 10 run 5).
"""
import glob
import importlib.util
import os
import re
import sys

A = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('kings_index', os.path.join(A, '..', 'אגדות-מלכים', 'build_parallels_index.py'))
ki = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ki)
TEXTS = ['AGA', 'AGB', 'ISA', 'ISL', 'MG', 'IB', 'AN', 'MD', 'MM', 'PG', 'HM', 'DA', 'DB']
ROMAN = {'i': 1, 'ii': 2, 'iii': 3, 'iv': 4, 'v': 5, 'vi': 6, 'vii': 7, 'viii': 8}


def nat(line):
    m = re.match(r"([A-Z]+)[ .](viii|vii|vi|iv|v|iii|ii|i)?(\d+)?", line)
    if not m or m.group(1) not in TEXTS:
        return (99, 0, 0, 0, line)
    return (TEXTS.index(m.group(1)), ROMAN.get(m.group(2), 0), int(m.group(3) or 0), 0, line)


ki.nat = nat
ki.OUT = os.path.join(A, 'parallels-index.md')
ki.SOURCES = [('', p) for p in sorted(glob.glob(os.path.join(A, '[1-5]-*', 'project.md')))]
ki.ORDER = []          # one order for all parts: nat() sorts by text, column, line
if __name__ == '__main__':
    sys.exit(ki.main())
