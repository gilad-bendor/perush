#!/usr/bin/env python3
"""Regenerate the parallels indexes of this corpus from the **הקבלה** bullets: python3 -I -B build_parallels_index.py

The builder of ../הסיודוס/ with this corpus's folder, texts and output (its docstring says what is written where)."""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mycenaean_tools as L  # noqa: E402

spec = importlib.util.spec_from_file_location("hesiod_index", os.path.join(HERE, "..", "הסיודוס", "build_parallels_index.py"))
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)
B.OUT = os.path.join(HERE, "parallels-index.md")
B.PROJECTS = [(k, os.path.join(HERE, t[0]), [f"annotated-{k}.rtl.md"]) for k, t in L.TEXTS.items()
              if os.path.exists(L.H.annotated_path(k))]
sys.exit(B.main())
