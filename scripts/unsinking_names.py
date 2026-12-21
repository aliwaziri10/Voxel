#!/usr/bin/env python3
"""Approved-name check and Book index for The Unsinking.

  python scripts/unsinking_names.py approve      rebuild APPROVED_NAMES.txt (Books 1 to 5)
  python scripts/unsinking_names.py check DRAFT  list names not on the approved list
  python scripts/unsinking_names.py index 5      write FACT_INDEX_BOOK_5.md (name -> chapter:line)
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "novels"
SERIES = ROOT / "the-unsinking-series"
APPROVED = SERIES / "APPROVED_NAMES.txt"
CAP = re.compile(r"\b[A-Z][a-z]+\b")
START = re.compile(r"(^|[.!?:][\"”*]?\s+|[\"“*]\s*)$")


def lines(path):
    for n, line in enumerate(path.read_text().splitlines(), 1):
        if not line.startswith("#"):
            yield n, line


def mid_names(line):
    return [m.group() for m in CAP.finditer(line) if not START.search(line[:m.start()])]


def chapters(book):
    return sorted((ROOT / f"the-unsinking-book-{book}" / "chapters").glob("chapter_*.md"))


def approve():
    found = defaultdict(int)
    for b in range(1, 6):
        for p in chapters(b):
            for _, line in lines(p):
                for w in mid_names(line):
                    found[w] += 1
    APPROVED.write_text("# Approved names. Add a new one only on purpose.\n" + "\n".join(sorted(found)) + "\n")
    print(len(found), "names approved")


def check(draft):
    ok = set(APPROVED.read_text().split())
    lower = set()
    for b in range(1, 6):
        for p in chapters(b):
            lower |= set(re.findall(r"\b[a-z]+\b", p.read_text()))
    bad = []
    for n, line in lines(Path(draft)):
        words = CAP.findall(line)
        mids = set(mid_names(line))
        pairs = {a for a, b in re.findall(r"\b([A-Z][a-z]+) ([A-Z][a-z]+)\b", line) if b not in ok}
        for w in words:
            if w not in ok and (w in mids or w in pairs or w.lower() not in lower):
                bad.append(f"line {n}: {w}")
    print("\n".join(bad) if bad else "names: clean")
    return bad


def index(book):
    hits = defaultdict(list)
    for p in chapters(book):
        ch = int(p.stem.split("_")[1])
        for n, line in lines(p):
            for w in set(mid_names(line)):
                hits[w].append(f"{ch}:{n}")
    notes = defaultdict(list)
    canon = sorted((ROOT / f"the-unsinking-book-{book}").glob("*.md")) + [SERIES / "CANON_LOCK.md"]
    for f in canon:
        if f.name.startswith(("CANON", "LEDGER")):
            for n, line in enumerate(f.read_text().splitlines(), 1):
                for w in set(CAP.findall(line)):
                    notes[w].append(f"{f.parent.name.split('-')[-1]}/{f.name}:{n}")
    skip = {"The", "And", "But", "Page"}
    out = [f"# Book {book} lookup index (chapter:line). A finding aid, not a checked fact sheet.\n"]
    for w in sorted(hits):
        if w not in skip and len(w) > 2:
            h = hits[w]
            out.append(f"- **{w}** ({len(h)}): " + ", ".join(h[:60]) + (" ..." if len(h) > 60 else ""))
            if notes[w]:
                out.append("  - canon and ledger: " + ", ".join(notes[w][:15]) + (" ..." if len(notes[w]) > 15 else ""))
    (SERIES / f"FACT_INDEX_BOOK_{book}.md").write_text("\n".join(out) + "\n")
    print(len(out) - 1, "index entries")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "approve":
        approve()
    elif cmd == "check":
        raise SystemExit(1 if check(sys.argv[2]) else 0)
    else:
        index(int(sys.argv[2]))
