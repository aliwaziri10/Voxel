#!/usr/bin/env python3
base = "novels/the-unsinking-book-8/chapters/chapter_%02d.md"
fixes = {
    11: [("lowered himself on to one knee", "lowered himself onto one knee")],
    12: [("persons getting on to mules", "persons getting onto mules"),
         ("came out on to the top step", "came out onto the top step")],
    13: [("the lintel dropped an inch on to it", "the lintel dropped an inch onto it")],
    14: [("He turned the little drawer of the table by the front door until it stuck, pulled it, and dropped in the key.",
          "He tugged at the little drawer of the table by the front door, which stuck, got it open, and dropped in the key.")],
    16: [("He got one knee on to it", "He got one knee onto it"),
         ("He got back on to his box", "He got back onto his box"),
         ("drawn her feet up on to the beam", "drawn her feet up onto the beam")],
    19: [("Get off it on to what?", "Get off it onto what?")],
    20: [("by inches on to the lid", "by inches onto the lid")],
}
done = {}
for n, pairs in fixes.items():
    path = base % n
    text = open(path, encoding="utf-8").read()
    for old, new in pairs:
        assert text.count(old) == 1, (path, old)
        text = text.replace(old, new)
    done[path] = text
for path, text in done.items():
    open(path, "w", encoding="utf-8").write(text)

with open("novels/the-unsinking-series/SECOND_PASS.md", "a", encoding="utf-8") as f:
    f.write("""
## Stamp: 2027-01-01 IST, Book 8 ch.11 to 20
Read in full, last to first, lenses L2 and L4 by eye (no written per-scene table), plus the listed 'on to' spelling. L1 machine sweep re-run on all 320 chapters: only the known KEPT hits. Targeted checks against earlier books: Ferrow and the pillar, Lucan's knee, Fitch's brothers and sisters. Not a full copyedit or a full cross-book fact trace.
- FIXED L4: ch.14 'He turned the little drawer ... until it stuck, pulled it' -> 'He tugged at the little drawer ..., which stuck, got it open'.
- FIXED L5: movement 'on to' -> 'onto' (ch.11 one, ch.12 two, ch.13 one, ch.16 three, ch.19 one, ch.20 one).
- ch.15, 17, 18: no fault found.
- OPEN, not changed: ch.13 Cindra, 'since he was three'. CANON_LOCK says his mother went missing when he was five and his aunt raised him. No line found saying whether Cindra shared the table before that.
- OPEN, not changed (already on CROSS_BOOK_FACTS.md): CANON_LOCK says the name was cut on Ferrow's order; B4 ch.38 and B8 ch.17 say he cut it himself. CANON_LOCK is a locked file.
""")

with open("novels/the-unsinking-series/PROOFREAD_STATUS.md", "a", encoding="utf-8") as f:
    f.write("- 2027-01-01 IST: RP2 Book 8 ch.11 to 20 DONE and stamped, claim released. Book 8 ch.1 to 40 now stamped for RP2 (method per batch in SECOND_PASS.md). Next OPEN for RP2: Book 7, from ch.40 back.\n")
