#!/usr/bin/env python3
# re-sent: the first push did not start the apply job
base = "novels/the-unsinking-book-8/chapters/chapter_%02d.md"
fixes = {
    6: [("lets out on to the leads", "lets out onto the leads"),
        ("jumped down on to the tanner", "jumped down onto the tanner")],
    8: [("I stepped down on to the plate", "I stepped down onto the plate"),
        ("walked out on to the plate", "walked out onto the plate")],
    9: [("the loaves on to the shelf", "the loaves onto the shelf"),
        ("She undid the first one and counted", "She undid the first sack and counted")],
    10: [("got up on to her bad knee", "got up onto her bad knee")],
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
## Stamp: 2027-01-01 IST, Book 8 ch.6 to 10
Read in full, forward, for correctness, story logic, machine-like habits and rhythm (rhythm judged silently). Not a fact trace across books.
- FIXED L5: movement 'on to' changed to 'onto' (ch.6 two, ch.8 two, ch.9 one, ch.10 one).
- FIXED L4: ch.9 'She undid the first one' followed a stocking, so 'one' had no clear noun -> 'the first sack'.
- ch.7: no fault found.
- Machine-like habits: none rewritten.
""")
with open("novels/the-unsinking-series/PROOFREAD_STATUS.md", "a", encoding="utf-8") as f:
    f.write("- 2027-01-01 IST: RP2 Book 8 ch.6 to 10 DONE and stamped, claim released. No claim held by this chat. Ch.11 to 20 claim was filed earlier today by a chat with Zia.\n")
