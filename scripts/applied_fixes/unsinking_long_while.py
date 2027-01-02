#!/usr/bin/env python3
# Proofread: thin clustered "a long while/moment/time" (chapters with 4 or more), keep the first two.
import re, glob, hashlib
files = sorted(glob.glob("novels/the-unsinking-book-*/chapters/chapter_*.md"))
T = {f: open(f, encoding="utf-8").read() for f in files}
def h(): return hashlib.sha256("".join(T[f] for f in files).encode()).hexdigest()[:16]
assert h() == "d02ed5914b21c8d6"
rows = []
for f in files:
    m = list(re.finditer(r"\b(?:for )?a (?:very )?long (?:while|moment|time)\b", T[f], re.I))
    if len(m) >= 4:
        rows += [(f, x.start(), x.end()) for x in m[2:]]
assert len(rows) == 45
new = {1: "", 2: "some time", 3: "", 5: "some while", 6: "for a while", 7: "some time", 9: "some time", 10: "for some time", 15: "for a while", 17: "a while", 18: "for a while", 21: "for years", 22: "", 24: "", 25: "for a while", 26: "some time", 29: "a while", 30: "for a while", 33: "for some time", 34: "for some time", 35: "for a while", 36: "for some time", 39: "his time", 40: "some time", 42: "for a while", 43: "for some time", 44: "for a while"}
for i in sorted(new, reverse=True):
    f, a, b = rows[i]
    t = T[f]
    w = new[i]
    if not w:
        a -= 1
        assert t[a] == " "
    T[f] = t[:a] + w + t[b:]
assert h() == "9d1267ba3d494012"
for f in files:
    open(f, "w", encoding="utf-8").write(T[f])
with open("novels/the-unsinking-series/SECOND_PASS.md", "a", encoding="utf-8") as out:
    out.write("""
## Stamp: 2027-01-02 IST, repeated 'a long while / moment / time' (AI give-away check)
Only chapters with four or more were touched; the first two in each stayed, and literal uses stayed. 27 changed. This is one pattern, not a full give-away check or a proofread of those chapters.
""")
