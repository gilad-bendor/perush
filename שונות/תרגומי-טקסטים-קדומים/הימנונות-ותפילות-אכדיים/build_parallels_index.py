"""Rebuild the table of parallels-index.md from every `### Parallels index (<part>)` table of the project.md files.

    python3 -I build_parallels_index.py

The machinery is ../אגדות-מלכים/build_parallels_index.py (imported); the key findings above `## The table` are kept.
A Line cell carries its text key (`ISA 9`, `AGA v35'`). Written 2026-12-22 (Round 10 run 5);
the order taken from the annotated headings since 2026-12-23 (Round 12 run 5).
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
PROJECTS = sorted((p for p in glob.glob(os.path.join(A, '[0-9]*-*')) if os.path.isdir(p)), key=lambda p: int(os.path.basename(p).split('-')[0]))
TEXTS = ['AGA', 'AGB', 'ISA', 'ISL', 'MG', 'IB', 'AN', 'MD', 'MM', 'PG', 'HM', 'DA', 'DB']


def entries():
    """Every `### TEXT.label` heading, in the order of the projects and of the tablet: {'TEXT label': position}."""
    out = {}
    for p in PROJECTS:
        for f in sorted(glob.glob(os.path.join(p, 'annotated-*.rtl.md'))):
            t = os.path.basename(f)[len('annotated-'):-len('.rtl.md')]
            if t not in TEXTS:
                TEXTS.append(t)
            for h in re.findall(r'^### ' + t + r'\.(\S+)', open(f, encoding='utf-8').read(), re.M):
                out[f'{t} {h}'] = (TEXTS.index(t), len(out))
    return out


POS = entries()


def nat(line):
    """Sort key of a Line cell (`ISA 9`, `SI13 x+11`, `BG 4–5`): the place of its first line in the annotated file."""
    m = re.match(r"(\S+) ([^\s,;–]+)", line)
    return POS.get(f'{m.group(1)} {m.group(2)}', (99, 0)) + (line,) if m else (99, 0, line)


ki.nat = nat
ki.OUT = os.path.join(A, 'parallels-index.md')
ki.SOURCES = [('', p) for p in (os.path.join(q, 'project.md') for q in PROJECTS)]
ki.ORDER = []          # one order for all parts: nat() sorts by text and line
if __name__ == '__main__':
    sys.exit(ki.main())
