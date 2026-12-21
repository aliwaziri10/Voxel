#!/usr/bin/env python3
"""The Unsinking audit: read-only checks across Books 1 to 5.

Usage:  python scripts/unsinking_audit.py [--books 1 2 3 4 5] [--out report.md]

It never edits a chapter. It reports, per chapter:
  MECHANICAL  dashes, digits in the body, month and weekday names, hedge words,
              British spellings, word count outside 2,300 to 3,000, scene-break lines
  REPEATS     long phrases (6 words) that occur in two or more chapters of the same
              book, and stock similes ("like a man ...") that recur
  NAMES       capitalised names that occur only once in a whole book (possible typos
              or invented names, to be checked against the canon lock)
Every finding is a pointer for a human or a Claude session to check, not a verdict.
Add a new rule here whenever a mistake is found, so it is never missed again.
"""
import argparse
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "novels"
MONTHS = r"january|february|march|april|june|july|august|september|october|november|december"
DAYS = r"monday|tuesday|wednesday|thursday|friday|saturday|sunday"
HEDGE = r"particular|specific|some|something|somehow"
BRIT = ["colour", "honour", "favour", "neighbour", "harbour", "levelled", "travelled", "realise", "recognise", "centre", "metre", "defence", "cosy", "plough", "whilst", "tyre"]
FORBID_PHRASES = ["kind of", "sort of", "the specific"]


def chapters(book):
    d = ROOT / f"the-unsinking-book-{book}" / "chapters"
    return sorted(d.glob("chapter_*.md")) if d.exists() else []


def body(text):
    lines = text.splitlines()
    return "\n".join(lines[1:]) if lines and lines[0].startswith("#") else text


def mechanical(book, path, text):
    out = []
    b = body(text)
    words = len(b.split())
    n = int(re.search(r"(\d+)", path.stem).group(1))
    lo, hi = (2300, 3000) if book == 5 else (1800, 3200)
    if words < lo or words > hi:
        out.append(f"words {words} (target {lo} to {hi})")
    if re.search(r"[—–]", b):
        out.append("dash")
    if re.search(r"^---+$|^\* \* \*$", b, re.M):
        out.append("scene-break line")
    digits = re.findall(r"\b\d[\d,.]*\b", b)
    if digits:
        out.append(f"digits {digits[:4]}")
    for pat, label in ((MONTHS, "month"), (DAYS, "weekday"), (HEDGE, "hedge")):
        hits = re.findall(rf"\b({pat})\b", b, re.I)
        if hits:
            out.append(f"{label} {Counter(h.lower() for h in hits).most_common(3)}")
    for w in BRIT:
        if re.search(rf"\b{w}", b, re.I):
            out.append(f"british {w}")
    for ph in FORBID_PHRASES:
        if re.search(rf"\b{ph}\b", b, re.I):
            out.append(f"banned phrase '{ph}'")
    return out


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]


def repeats(book, files):
    seen = defaultdict(set)
    for p in files:
        t = body(p.read_text())
        toks = re.findall(r"[A-Za-z']+", t.lower())
        for i in range(len(toks) - 7):
            seen[" ".join(toks[i:i + 8])].add(p.stem)
    out = []
    for k, v in seen.items():
        if len(v) >= 2:
            out.append((k, sorted(v)))
    return out


def stock_similes(files):
    c = defaultdict(list)
    for p in files:
        for m in re.finditer(r"\b(like|as) an? (man|woman|boy|girl|child) (who|handing|reading|laying|hearing|lending)[^.,;]{0,30}", body(p.read_text()), re.I):
            c[m.group(0).lower()[:50]].append(p.stem)
    return {k: v for k, v in c.items() if len(v) >= 2}


def names(files):
    cnt, where = Counter(), {}
    for p in files:
        for m in re.finditer(r"(?<![.!?\"“]\s)(?<!^)\b([A-Z][a-z]{3,})\b", body(p.read_text()), re.M):
            cnt[m.group(1)] += 1
            where.setdefault(m.group(1), p.stem)
    return [(n, where[n]) for n, k in cnt.items() if k == 1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--books", nargs="*", type=int, default=[1, 2, 3, 4, 5])
    ap.add_argument("--out")
    a = ap.parse_args()
    lines = ["# Unsinking audit (read-only; pointers, not verdicts)\n"]
    total = 0
    for book in a.books:
        files = chapters(book)
        lines.append(f"\n## Book {book}: {len(files)} chapters\n")
        mech = 0
        for p in files:
            f = mechanical(book, p, p.read_text())
            if f:
                mech += 1
                total += len(f)
                lines.append(f"- {p.stem}: " + "; ".join(f))
        if not mech:
            lines.append("- mechanical: clean")
        rp = repeats(book, files)
        lines.append(f"\nRepeated 8-word runs across chapters: {len(rp)}")
        for k, v in rp[:15]:
            lines.append(f"- \"{k}\" in {', '.join(v)}")
        for k, v in stock_similes(files).items():
            lines.append(f"- stock simile \"{k}\" in {', '.join(v)}")
        nm = names(files)
        if nm:
            lines.append("\nNames that occur once in the whole book (check for typos): "
                         + ", ".join(f"{n} ({c})" for n, c in nm[:40]))
    lines.append(f"\nTotal mechanical findings: {total}")
    text = "\n".join(lines)
    if a.out:
        Path(a.out).write_text(text)
    print(text)


if __name__ == "__main__":
    main()
