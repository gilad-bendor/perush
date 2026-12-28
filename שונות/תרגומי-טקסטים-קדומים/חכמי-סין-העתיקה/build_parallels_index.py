#!/usr/bin/env python3
"""Regenerate the parallels index of the Masters (Round 15 run 3): the script of the Western Zhou corpus with our keys.
Usage: python3 -I -B build_parallels_index.py   (reads the **הקבלה** bullets; rewrites the tables, keeps what stands above them)"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("b", HERE.parent / "סין-של-תקופת-הברונזה" / "build_parallels_index.py")
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
F = "1-הפרקים-הפנימיים-של-גואנג-דזה"
b.PROJECTS = [(f"ZZ{i}", str(HERE / F), [f"annotated-ZZ{i}.rtl.md"]) for i in range(1, 8)] + [
    (k, str(HERE / d), [f"annotated-{k}.rtl.md"]) for d, ks in (("2-ספר-הדרך-והמעלה", ("DJ1", "DJ2")), ("3-טאן-גונג", ("TG1", "TG2"))) for k in ks]
b.OUT = str(HERE / "parallels-index.md")
sys.exit(b.main())
