#!/usr/bin/env python3
"""Regenerate the parallels indexes of the Songs of the South (Round 15 run 2): the script of the Western Zhou corpus with our keys.
Usage: python3 -I -B build_parallels_index.py   (reads the **הקבלה** bullets; rewrites the tables, keeps what stands above them)"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("b", HERE.parent / "סין-של-תקופת-הברונזה" / "build_parallels_index.py")
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
F = {"LS": "1-לי-סאו", "JG": "2-תשעת-השירים", "TW": "3-שאלות-השמים", "ZH": "4-הקריאות-לנפש", "DZ": "4-הקריאות-לנפש"}
b.PROJECTS = [(k, str(HERE / d), [f"annotated-{k}.rtl.md"]) for k, d in F.items()]
b.OUT = str(HERE / "parallels-index.md")
sys.exit(b.main())
