B = "novels/the-unsinking-book-1/"
S = "novels/the-unsinking-series/"
def swap(p, old, new):
    s = open(p, encoding="utf-8").read()
    assert s.count(old) == 1, (p, old)
    open(p, "w", encoding="utf-8").write(s.replace(old, new))
def add(p, t):
    open(p, "a", encoding="utf-8").write(t)
swap(B + "chapters/chapter_05.md", "I had been hopeful twice, two springs running,", "I had been hopeful three springs running,")
swap(B + "chapters/chapter_07.md", "by a man who weighed about as much as the belt and could still move me", "by an old man who could still move me")
swap(B + "chapters/chapter_10.md", "Master Lowell need never know, and Brannoch certainly wouldn't.", "Master Lowell need not trouble himself with it, and Brannoch certainly would never hear.")
add(S + "SECOND_PASS.md", "\n2027-01-02: Book 1 ch.4 to 10 read against CANON_LOCK and the beat maps (lenses L2, L4, L6). Fixed: ch.5 ('hopeful twice, two springs' but he has now failed three springs); ch.7 (Anselm said to weigh as much as the belt); ch.10 (Ferrow says Lowell 'need never know' with Lowell in the room). ch.4, 6, 8, 9: no change. NEXT: Book 1 ch.11 onward.\n")
add(S + "PROOFREAD_STATUS.md", "- 2027-01-02 IST: RP2 Book 1 ch.4 to 10 DONE and stamped, checked against canon and beat maps. Next OPEN for RP2: Book 1 ch.11 onward.\n")
