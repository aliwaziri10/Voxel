#!/usr/bin/env python3
"""Read-only deep check, all eight Unsinking books. Pointers, not verdicts.
It cannot judge plot, pace or motive. Those need a full read."""
import re, glob, collections
TICS = {"which was worse": r"which was worse", "that was how I knew": r"that was how i knew",
  "as though": r"\bas though\b", "for a long (moment|while)": r"for a long (moment|while)",
  "did not say anything": r"(didn't|did not) say anything", "let it stand": r"\blet (it|that) stand\b",
  "I want (that|it) written/clear": r"i want (that|it|to be) (written|clear)", "the way a": r"\bthe way (a|an)\b"}
for b in range(1, 9):
    files = sorted(glob.glob(f"novels/the-unsinking-book-{b}/chapters/*.md"))
    tot = collections.Counter(); words = 0; flags = []
    for f in files:
        raw = open(f).read(); n = f[-5:-3]
        t = re.sub(r"<!--.*?-->", "", raw, flags=re.S); w = len(t.split()); words += w
        if w < 2000: flags.append(f"ch.{n} short ({w} words)")
        if "<!--" in raw: flags.append(f"ch.{n} hidden comment, strip before publishing")
        for k, p in TICS.items(): tot[k] += len(re.findall(p, t, re.I))
    print(f"\n## Book {b}: {len(files)} chapters, {words} words")
    print("Habit phrases per book: " + ", ".join(f"{k} {v}" for k, v in tot.most_common()))
    for x in flags: print("- " + x)
