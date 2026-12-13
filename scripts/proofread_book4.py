#!/usr/bin/env python3
"""One-pass mechanical proofread of The Unsinking, Book 4. Safe to run twice.
Contracts narration, and dialogue only where the paragraph shows a casual speaker.
Writes PROOFREAD_REPORT.md listing the lines that still need a human-style read."""
import re, glob, pathlib

BOOK = pathlib.Path("novels/the-unsinking-book-4")
FORMAL = r"Linnea|Ferrow|Lowell|headmaster|Speaker|Dross|clerk|voice|surgeon|Anselm"
CASUAL = r"Fitch|Sorrel|Cindra|my aunt|Brannoch|Lucan|said I\b|I said"
PAIRS = {"did not": "didn't", "do not": "don't", "does not": "doesn't", "was not": "wasn't",
         "were not": "weren't", "could not": "couldn't", "would not": "wouldn't",
         "should not": "shouldn't", "is not": "isn't", "are not": "aren't", "had not": "hadn't",
         "has not": "hasn't", "have not": "haven't", "will not": "won't", "cannot": "can't"}
# these only contract when another word follows ("there it is." must stay)
FOLLOWED = {"I am": "I'm", "it is": "it's", "that is": "that's", "there is": "there's"}

def keep_case(old, new):
    return new[0].upper() + new[1:] if old[0].isupper() else new

def contract(text):
    for a, b in PAIRS.items():
        text = re.sub(r"\b%s\b" % a, lambda m: keep_case(m[0], b), text, flags=re.I)
    for a, b in FOLLOWED.items():
        text = re.sub(r"\b%s\b(?= [A-Za-z])" % a, lambda m: keep_case(m[0], b), text, flags=re.I)
    return text

def paragraph(p):
    if p.startswith("#") or p.startswith("<!--"):
        return p
    parts = re.split(r'("[^"]*")', p)
    outside = " ".join(parts[0::2])
    casual = bool(re.search(CASUAL, outside)) and not re.search(FORMAL, outside)
    return "".join(contract(x) if (i % 2 == 0 or casual) else x for i, x in enumerate(parts))

FIXES = {
    1: [("in a sealed hall in autumn.", "in a sealed hall last autumn.")],
    2: [("It sat in my stomach like a stone.", "That sniff sat in my stomach like a stone."),
        ("the help of a very tall person's arms", "the help of Dross's long arms")],
}
FLAGS = r"\bvery\b|\ba long (?:while|time)\b|\bsome(?:thing|how|where)?\b|\bI did(?: not|n't) know\b"

report = ["# Book 4 proofread report", "", "Lines still to judge by reading. Format: chapter, line, text.", ""]
for n in range(1, 41):
    f = BOOK / "chapters" / ("chapter_%02d.md" % n)
    text = f.read_text(encoding="utf-8")
    for old, new in FIXES.get(n, []):
        if old in text:
            text = text.replace(old, new)
        elif new not in text and contract(new) not in text:
            report.append("- ch.%d: FIX NOT APPLIED: %s" % (n, old))
    text = "\n".join(paragraph(p) for p in text.split("\n"))
    f.write_text(text, encoding="utf-8")
    report.append("## Chapter %d (%d words)" % (n, len(text.split())))
    for i, line in enumerate(text.split("\n"), 1):
        hits = re.findall(FLAGS, line, re.I)
        if len(hits) >= 2:
            report.append("- line %d: %s" % (i, line))
(BOOK / "PROOFREAD_REPORT.md").write_text("\n".join(report) + "\n", encoding="utf-8")

lock = BOOK / "CANON_LOCK.md"
lock.write_text(lock.read_text(encoding="utf-8").replace(
    "No contractions in narration or dialogue.",
    "Contractions are used in narration and in casual speech; formal speakers do not contract (approved by Zia, 2026-12-14)."),
    encoding="utf-8")
