#!/usr/bin/env python3
"""Build this book's KDP paperback interior (6 x 9 in PDF) from its chapter files.

Run from this book's folder:
    python3 -I tools/build_manuscript.py [--chapters chapters] [--out build]

This is a thin wrapper. The one real builder lives in novels/the-unsinking-book-1/tools/build_manuscript.py
(rules: novels/KDP_MANUSCRIPT_STANDARDS.md). The wrapper points it at this book's book_config.json and
chapters folder. Needs: reportlab, pypdf, Liberation Serif fonts; pyphen is optional (hyphenation).
"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SHARED = HERE.parent / "the-unsinking-book-1" / "tools" / "build_manuscript.py"

spec = importlib.util.spec_from_file_location("build_manuscript_shared", str(SHARED))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
mod.BOOK = HERE

if __name__ == "__main__":
    mod.main()
