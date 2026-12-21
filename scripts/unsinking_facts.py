#!/usr/bin/env python3
"""The Unsinking: cross-chapter claim checks for Books 1 to 5 (read-only, free, no network).

It adds what scripts/unsinking_audit.py does not do. The audit looks at one chapter's surface
(dashes, hedge words, word count). This script reads ALL chapters of all five books together and
looks for claims that disagree with each other or with the locked canon.

  python scripts/unsinking_facts.py                  report on Books 1 to 5
  python scripts/unsinking_facts.py --out FILE.md    same, written to a file
  python scripts/unsinking_facts.py --check DRAFT    check a new draft against everything already written
  python scripts/unsinking_facts.py --selftest       plant five known errors in memory and say how many are caught

Checks:
  CANON    a person with the wrong Terrace (Ferrow is Flint, Dross Slate, Brindle Granite, Anselm Basalt,
           Lucan Clay), Emrys wearing a Band, the Speaker or Harrowgate as a man
  PRONOUN  "Name ..., and he/she ..." where the pronoun is the other gender (no subordinate clause between)
  DATE     "It was ... the Nth day of <season>" that goes backwards from an earlier chapter of the same book
  NAME     a rare capitalised word one letter away from a common name (typo such as Hespar for Hesper)
  ATTRIB   one person's eyes or hair given two different colours
Every finding is a pointer for a human or a Claude session to check, not a verdict.
Add a canon rule by adding a line to GUARDS below, and a line to LESSONS.tsv for surface rules.
"""
import argparse
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "novels"
GENDER = {"Emrys": "m", "Fitch": "m", "Lucan": "m", "Anselm": "m", "Ferrow": "m", "Tull": "m", "Brindle": "m",
          "Dross": "m", "Lowell": "m", "Corwen": "m", "Linnea": "f", "Sorrel": "f", "Hesper": "f", "Cindra": "f",
          "Isaura": "f", "Harrowgate": "f", "Haskell": "f"}
RANKS = ["Loam", "Clay", "Shale", "Slate", "Granite", "Basalt", "Flint", "Adamant"]
TERRACE_OF = {"Ferrow": "Flint", "Dross": "Slate", "Brindle": "Granite", "Anselm": "Basalt", "Lucan": "Clay"}
GUARDS = [(re.compile(rf"\b{n}(?:'s (?:{'|'.join(r for r in RANKS if r != ok)}) Band|,? (?:was|is) (?:a |an |the )?"
                      rf"(?:{'|'.join(r for r in RANKS if r != ok)})\b|, (?:a |an |the )?(?:{'|'.join(r for r in RANKS if r != ok)})\b)"),
           f"{n} is {ok} in the canon") for n, ok in TERRACE_OF.items()]
GUARDS += [(re.compile(r"\bEmrys\b[^.\n]{0,20}\bhis (?:Loam|Clay|Shale|Slate|Granite) Band\b"), "Emrys wears no Band"),
           (re.compile(r"\b(?i:the) Speaker\b(?:'s)?(?: [A-Za-z']+)? (?:his|himself)\b"), "the Speaker is a woman"),
           (re.compile(r"\b(?:Lady )?Harrowgate(?:'s)?(?: [A-Za-z']+)? (?:his|himself)\b"), "Harrowgate is a woman")]
SUBORD = {"after", "before", "when", "while", "until", "as", "that", "because", "if", "though", "since", "what", "whom",
          "who", "which", "than", "where", "how", "why", "said", "told", "asked", "saw", "watched", "heard", "thought", "knew"}
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90}
ORD = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8, "ninth": 9,
       "tenth": 10, "eleventh": 11, "twelfth": 12, "thirteenth": 13, "fourteenth": 14, "fifteenth": 15, "sixteenth": 16,
       "seventeenth": 17, "eighteenth": 18, "nineteenth": 19, "twentieth": 20, "thirtieth": 30, "fortieth": 40,
       "fiftieth": 50, "sixtieth": 60, "seventieth": 70, "eightieth": 80, "ninetieth": 90}
DATE = re.compile(r"\b(?:it was|today was)(?: (?:noon|midnight|dusk|dawn|morning|evening|afternoon|night|early|late))? "
                  r"(?:on )?the ([a-z]+(?:[- ][a-z]+)?) day of "
                  r"(spring|summer|autumn|winter)\b", re.I)


def ordinal(words):
    ws = words.lower().replace("-", " ").split()
    if len(ws) == 1:
        return ORD.get(ws[0])
    if len(ws) == 2 and ws[0] in TENS and ORD.get(ws[1], 99) < 10:
        return TENS[ws[0]] + ORD[ws[1]]
    return None


def load(books=(1, 2, 3, 4, 5)):
    """Rows of (book, chapter, line number, text) for every chapter line after the heading."""
    rows = []
    for b in books:
        for p in sorted((ROOT / f"the-unsinking-book-{b}" / "chapters").glob("chapter_*.md")):
            ch = int(p.stem.split("_")[1])
            for n, line in enumerate(p.read_text().splitlines(), 1):
                if n > 1 and line.strip():
                    rows.append((b, ch, n, line))
    return rows


def where(b, ch, n):
    return f"B{b} ch{ch}:{n}"


def canon(rows):
    return [("CANON", where(b, c, n), why + ": " + line.strip()[:90]) for b, c, n, line in rows
            for pat, why in GUARDS if pat.search(line)]


def pronouns(rows):
    out, name_re = [], re.compile(r"^(" + "|".join(GENDER) + r")(?=\s)")
    for b, c, n, line in rows:
        text = re.sub(r"\*[^*]+\*", " ", re.sub(r"[\"“][^\"”]*[\"”]", " ", line))
        for sent in re.split(r"(?<=[.!?])\s+", text):
            m = name_re.match(sent.strip())
            if not m:
                continue
            rest = re.split(r"[;:]", sent.strip())[0][m.end():]
            for pm in re.finditer(r"(?:,\s+(?:and\s+)?|\s+and\s+)(he|she)\s+[a-z]", rest):
                before = re.findall(r"[A-Za-z']+", rest[:pm.start()])
                if any(w.lower() in SUBORD for w in before) or any(w[0].isupper() and w != "I" for w in before):
                    break
                if (pm.group(1) == "he") != (GENDER[m.group(1)] == "m"):
                    out.append(("PRONOUN", where(b, c, n), f"{m.group(1)} then '{pm.group(1)}': {sent.strip()[:90]}"))
                break
    return out


def dates(rows):
    seq, out = defaultdict(list), []
    for b, c, n, line in rows:
        for m in DATE.finditer(re.sub(r"[\"“][^\"”]*[\"”]", " ", line)):
            v = ordinal(m.group(1))
            if v:
                seq[b].append((c, n, v, m.group(2).lower()))
    for b, items in seq.items():
        top = {}
        for c, n, v, season in items:
            prior = top.get(season)
            if prior and c > prior[0] and v < prior[2]:
                out.append(("DATE", where(b, c, n), f"day {v} of {season} comes after day {prior[2]} in ch{prior[0]}:{prior[1]}"))
            if not prior or v > prior[2]:
                top[season] = (c, n, v)
    return out


def lev1(a, b):
    if a == b or abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    s, l = sorted((a, b), key=len)
    return any(l[:i] + l[i + 1:] == s for i in range(len(l)))


def near_names(rows, context=None):
    cnt, first, low = Counter(), {}, set()
    for b, c, n, line in (context or rows):
        low |= set(re.findall(r"\b[a-z]{3,}\b", line))
        for m in re.finditer(r"(?<=[a-z,] )\b([A-Z][a-z]{3,})\b", line):
            cnt[m.group(1)] += 1
    for b, c, n, line in rows:
        for m in re.finditer(r"(?<=[a-z,] )\b([A-Z][a-z]{3,})\b", line):
            first.setdefault(m.group(1), where(b, c, n))
    big = [w for w, k in cnt.items() if k >= 15]
    return [("NAME", first[w], f"{w} ({cnt[w]}x) is one letter from {g} ({cnt[g]}x)") for w, k in cnt.items()
            if w in first and k <= 3 and w.lower() not in low for g in big if lev1(w.lower(), g.lower())
            and not w.lower().rstrip("s") == g.lower()]


def attributes(rows):
    seen = defaultdict(lambda: defaultdict(list))
    for b, c, n, line in rows:
        for m in re.finditer(r"\b([A-Z][a-z]+)'s (eyes|hair) (?:were|was) (\w+)", line):
            if m.group(1) in GENDER:
                seen[(m.group(1), m.group(2))][m.group(3).lower()].append(where(b, c, n))
    return [("ATTRIB", ", ".join(v[0] for v in vals.values()), f"{k[0]}'s {k[1]}: {sorted(vals)}")
            for k, vals in seen.items() if len(vals) > 1]


def run(rows, context=None):
    return canon(rows) + pronouns(rows) + dates(rows) + near_names(rows, context) + attributes(rows)


def selftest():
    """Plant five known errors in an in-memory copy of Book 5 and count how many the checks find."""
    rows = load()
    last = max(c for b, c, n, l in rows if b == 5)
    planted = [("CANON", "Ferrow's Granite Band was cold on the table."),
               ("CANON", "The Speaker pressed his stick into the floor."),
               ("PRONOUN", "Linnea shut the ledger and set her pole against the wall, and he looked at me."),
               ("NAME", "I passed the lamp to Hespar and sat down."),
               ("DATE", "It was the second day of spring, and I was holding a broom.")]
    test = rows + [(5, last + 1, 900 + i, text) for i, (_, text) in enumerate(planted)]
    found = {(k, w) for k, w, d in run(test)}
    hit = 0
    for i, (kind, text) in enumerate(planted):
        ok = (kind, where(5, last + 1, 900 + i)) in found or any(k == kind and w.startswith(f"B5 ch{last + 1}") for k, w in found if kind == "NAME")
        hit += ok
        print(f"  {'CAUGHT' if ok else 'MISSED'}  {kind:8} {text}")
    print(f"\nSelf-test: {hit} of {len(planted)} planted errors caught. Real chapters give {len(run(rows))} findings. "
          "Five kinds only; story logic and who-knows-what need a reader or scripts/chapter_review.py.")
    return hit


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--check", help="a new draft file")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
        return
    rows = load()
    if a.check:
        draft = [(9, 0, n, l) for n, l in enumerate(Path(a.check).read_text().splitlines(), 1) if n > 1 and l.strip()]
        found = canon(draft) + pronouns(draft) + near_names(draft, rows + draft) + attributes(draft)
        print("\n".join(f"{k} {w}: {d}" for k, w, d in found) or "facts: clean")
        raise SystemExit(1 if found else 0)
    found = run(rows)
    lines = ["# Unsinking cross-chapter checks (read-only; pointers, not verdicts)\n"]
    for kind in ("CANON", "PRONOUN", "DATE", "NAME", "ATTRIB"):
        hits = [f for f in found if f[0] == kind]
        lines.append(f"\n## {kind}: {len(hits)}")
        lines += [f"- {w}: {d}" for _, w, d in hits]
    text = "\n".join(lines)
    if a.out:
        Path(a.out).write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
