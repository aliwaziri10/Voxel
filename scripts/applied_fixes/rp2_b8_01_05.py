base = "novels/the-unsinking-book-8/chapters/chapter_%02d.md"
fixes = {
    1: [("and on to the dangling end", "and onto the dangling end"),
        ("last tread on to the roof", "last tread onto the roof")],
    2: [("rode up on to the rim", "rode up onto the rim")],
    3: [("got on to the warm rock", "got onto the warm rock"),
        ("last span on to my tailbone", "last span onto my tailbone"),
        ("bumped on to the landing", "bumped onto the landing")],
    4: [("behind me, on to my back", "behind me, onto my back")],
    2.5: [("the whole use of it was to split nothing", "the whole use of it was to split as little as possible")],
}
done = {}
for key, pairs in fixes.items():
    path = base % int(key)
    text = done.get(path) or open(path, encoding="utf-8").read()
    for old, new in pairs:
        assert text.count(old) == 1, (path, old)
        text = text.replace(old, new)
    done[path] = text
for path, text in done.items():
    open(path, "w", encoding="utf-8").write(text)

with open("novels/the-unsinking-series/SECOND_PASS.md", "a", encoding="utf-8") as f:
    f.write("""
## Stamp: 2027-01-01 IST, Book 8 ch.1 to 5
Read in full, forward (not reverse), for correctness, story logic, machine-like habits and rhythm (rhythm judged silently, not spoken aloud). Not a fact trace across books.
- FIXED L5: movement 'on to' changed to 'onto' (ch.1 two, ch.2 one, ch.3 three, ch.4 one).
- FIXED L4: ch.2 'the whole use of it was to split nothing' clashed with 'cut a short one' -> 'to split as little as possible'.
- OPEN, not changed: ch.3 'You said two. There was only the one before that' is hard to follow.
- OPEN, not changed: ch.4 hen is in 'the hen's basket', then comes off 'under the boy's shirt'.
- Machine-like habits: none rewritten.
- NOTE: Books 6 to 8 still use 'on to' for movement in places; Books 1 to 5 mostly use 'onto'.
""")
with open("novels/the-unsinking-series/PROOFREAD_STATUS.md", "a", encoding="utf-8") as f:
    f.write("- 2027-01-01 IST: RP2 Book 8 ch.1 to 5 DONE and stamped, claim released. RP2 CLAIM (chat with Zia): Book 8 ch.6 to 10. Stale after 12 hours with no stamp.\n")
