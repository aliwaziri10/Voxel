B = "novels/the-unsinking-book-1/"
S = "novels/the-unsinking-series/"
def swap(p, old, new):
    s = open(p, encoding="utf-8").read()
    assert s.count(old) == 1, (p, old)
    open(p, "w", encoding="utf-8").write(s.replace(old, new))
def add(p, t):
    open(p, "a", encoding="utf-8").write(t)
swap(B + "chapters/chapter_13.md", "This one is at the bottom of the Well, in a rope shop, at night,", "This one is down in Loam town, in a rope shop, at night,")
add(S + "SECOND_PASS.md", "\n2027-01-02: Book 1 ch.11 to 16 read against CANON_LOCK and BEAT_MAP_11_40 (lenses L2, L4, L6). Fixed: ch.13 (Loam town called 'the bottom of the Well'; it is the first Terrace). KEPT: ch.16, Emrys speaks to Anselm of the lip road crate as if Anselm knows of it; Anselm may have heard off the page. ch.11, 12, 14, 15: no change. NEXT: Book 1 ch.17 onward.\n")
add(S + "PROOFREAD_STATUS.md", "- 2027-01-02 IST: RP2 Book 1 ch.11 to 16 DONE and stamped, checked against canon and beat map. Next OPEN for RP2: Book 1 ch.17 onward.\n")
