#!/usr/bin/env python3
"""The Unsinking audit: read-only checks across Books 1 to 5.

Usage:  python scripts/unsinking_audit.py [--books 1 2 3 4 5] [--out report.md]
        python scripts/unsinking_audit.py --check new_chapter_01.md [more drafts]

It never edits a chapter. It reports, per chapter:
  MECHANICAL  dashes, digits in the body, month and weekday names, hedge words,
              British spellings, word count outside 2,000 to 3,300, scene-break lines
  REPEATS     long phrases (12 words) that occur in two or more chapters of the same book
  NAMES       capitalised names that occur only once in a whole book (possible typos
              or invented names, to be checked against the canon lock)
--check also lists capitalised words that no existing Unsinking file has.
Every finding is a pointer for a human or a Claude session to check, not a verdict.
Add a line to novels/the-unsinking-series/LESSONS.tsv whenever a mistake is found.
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
    lo, hi = 2000, 3300  # Zia 2026-12-21: floor 2000, ceiling 3300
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


def repeats(files):
    seen = defaultdict(set)
    for p in files:
        t = body(p.read_text())
        toks = re.findall(r"[A-Za-z']+", t.lower())
        for i in range(len(toks) - 11):
            seen[" ".join(toks[i:i + 12])].add(p.stem)
    return [(k, sorted(v)) for k, v in seen.items() if len(v) >= 2]


def names(files):
    cnt, where = Counter(), {}
    for p in files:
        for m in re.finditer(r"(?<![.!?\"“]\s)(?<!^)\b([A-Z][a-z]{3,})\b", body(p.read_text()), re.M):
            cnt[m.group(1)] += 1
            where.setdefault(m.group(1), p.stem)
    return [(n, where[n]) for n, k in cnt.items() if k == 1]


def lessons():
    f = ROOT / "the-unsinking-series" / "LESSONS.tsv"
    rows = f.read_text().splitlines() if f.exists() else []
    return [r.split("\t", 1) for r in rows if "\t" in r and not r.startswith("#")]


def lesson_hits(text, already):
    return [why for pat, why in lessons() if why not in already and re.search(pat, body(text), re.I)]


def new_names(path):
    """Capitalised words in a draft that no Unsinking chapter or canon file has."""
    target = Path(path).resolve()
    known = set()
    for f in ROOT.glob("the-unsinking*/**/*.md"):
        if f.resolve() != target and "AUDIT_REPORT" not in f.name:
            known |= set(re.findall(r"[A-Za-z]+", f.read_text().lower()))
    found = re.findall(r"\b[A-Z][a-z]{2,}\b", body(target.read_text()))
    return sorted({w for w in found if w.lower() not in known})


def check_draft(path):
    p = Path(path)
    text = p.read_text()
    issues = mechanical(0, p, text)
    issues += lesson_hits(text, issues)
    fresh = new_names(p)
    if fresh:
        issues.append("new names not in Books 1 to 5: " + ", ".join(fresh))
    return issues


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--books", nargs="*", type=int, default=[1, 2, 3, 4, 5])
    ap.add_argument("--out")
    ap.add_argument("--check", nargs="+", help="check new draft files; exit 1 if anything is flagged")
    a = ap.parse_args()
    if a.check:
        bad = 0
        for d in a.check:
            found = check_draft(d)
            bad += bool(found)
            print(f"{d}: " + ("; ".join(found) if found else "clean"))
        raise SystemExit(1 if bad else 0)
    lines = ["# Unsinking audit (read-only; pointers, not verdicts)\n"]
    total = 0
    for book in a.books:
        files = chapters(book)
        lines.append(f"\n## Book {book}: {len(files)} chapters\n")
        mech = 0
        for p in files:
            text = p.read_text()
            f = mechanical(book, p, text)
            f += lesson_hits(text, f)
            if f:
                mech += 1
                total += len(f)
                lines.append(f"- {p.stem}: " + "; ".join(f))
        if not mech:
            lines.append("- mechanical: clean")
        rp = repeats(files)
        lines.append(f"\nRepeated 12-word runs across chapters: {len(rp)}")
        for k, v in rp[:15]:
            lines.append(f"- \"{k}\" in {', '.join(v)}")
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
