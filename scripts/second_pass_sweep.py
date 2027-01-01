#!/usr/bin/env python3
"""Second-pass machine sweep (RP2 lens L1). Read-only. Run from repo root."""
import re, glob, collections
files = sorted(glob.glob("novels/the-unsinking-book-*/chapters/chapter_*.md"))
hits = collections.defaultdict(list)
sent_seen = collections.defaultdict(list)
for f in files:
    t = re.sub(r"<!--.*?-->", "", open(f, encoding="utf-8").read(), flags=re.S)
    tag = f"B{f.split('book-')[1][0]} ch.{f[-5:-3]}"
    for n, line in enumerate(t.split("\n"), 1):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        def add(k, m=None):
            a = max(0, m.start() - 50) if m else 0
            hits[k].append(f"{tag} line {n}: {s[a:a+110]}")
        for m in re.finditer(r"\b([A-Za-z']+) \1\b", s, re.I):
            if m.group(1).lower() not in ("had", "that"):
                add("doubled word", m)
        if (s.count('"') % 2) or (s.count("\u201c") - s.count("\u201d")) not in (0, 1):
            add("quote marks")
        for m in re.finditer(r" [,.;:!?]|,,|(?<!\.)\.\.(?!\.)|[,;:](?=[A-Za-z])|\S  +\S", s):
            add("punctuation or spacing", m)
        for m in re.finditer(r"\b(a) (?=[aeio][a-z])|\b(an) (?=[bcdfgjklmnpqrstvwxyz][a-z])", s):
            if not re.match(r"a (one|once|eu)|an (hour|honest|heir|honou?r)", s[m.start():]):
                add("a / an", m)
        for x in re.split(r"(?<=[.!?])\s+", s):
            if len(x.split()) >= 12:
                sent_seen[x].append(f"{tag} line {n}")
    ps = [p for p in t.split("\n\n") if len(p) > 80]
    if len(ps) != len(set(ps)):
        hits["repeated paragraph"].append(tag)
for s, w in sent_seen.items():
    if len(w) > 1:
        hits["repeated long sentence"].append(f"{' = '.join(w)}: {s[:100]}")
print(f"{len(files)} chapters swept")
for k, v in sorted(hits.items()):
    print(f"\n## {k}: {len(v)}")
    print("\n".join(v))
