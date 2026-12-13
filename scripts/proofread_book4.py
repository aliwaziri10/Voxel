#!/usr/bin/env python3
"""Second pass: hand-judged trims of repeated words in Book 4. Safe to run twice."""
import pathlib

BOOK = pathlib.Path("novels/the-unsinking-book-4/chapters")
EDITS = {
 3: [("sat down, quite suddenly, on the floor", "sat down all at once on the floor"), ("It was also very useful", "It was also useful")],
 7: [("The night was very still.", "The night was still."), ("It was a long time coming, a long count of ninety", "It was slow in coming, a count of ninety")],
 8: [("She was silent for a long time.", "For a while she didn't speak."), ("had hoped very much", "had hoped hard")],
 11: [("a very small, very bleak smile", "a small, bleak smile"), ("It was a very slow dance, and a very silent one", "It was a slow dance, and a silent one"), ("He did it very slowly, and very carefully", "He did it slowly and with care")],
 12: [("made a very small, very distant sound", "made a small, distant sound"), ("began to sag, a very little", "began to sag, a little")],
 20: [("was very likely the worst thing", "was likely the worst thing")],
 29: [("The afternoon was very long.", "The afternoon dragged."), ("very small and very steady", "small and steady")],
 35: [("A very long way below me", "Far below me")],
 36: [("a very heavy thing at the end of a very long road", "a heavy thing at the end of a long road")],
 37: [("He nodded at me, very slowly", "He nodded at me, slowly")],
 39: [("It was very light. The cover", "It weighed almost nothing. The cover"), ("round and quick and very small", "round and quick and small")],
 40: [("It was very low and very far down", "It was low and far down"), ("It only lifted, very slightly,", "It only lifted, a little,")],
}
done = missing = 0
for n, pairs in EDITS.items():
    f = BOOK / ("chapter_%02d.md" % n)
    text = f.read_text(encoding="utf-8")
    for old, new in pairs:
        if old in text:
            text = text.replace(old, new, 1)
            done += 1
        elif new not in text:
            missing += 1
            print("NOT FOUND ch.%d: %s" % (n, old))
    f.write_text(text, encoding="utf-8")
print("applied", done, "not found", missing)
