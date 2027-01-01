S = "novels/the-unsinking-series/"
B = "novels/the-unsinking-book-8/"
def swap(p, old, new):
    s = open(p, encoding="utf-8").read()
    assert s.count(old) == 1, (p, old)
    open(p, "w", encoding="utf-8").write(s.replace(old, new))
def add(p, t):
    open(p, "a", encoding="utf-8").write(t)
swap(B + "chapters/chapter_21.md", "She put one bare foot into the hollow", "She put one stockinged foot into the hollow")
p = S + "SECOND_PASS.md"
swap(p, "|---|---|---|---|---|\n", "|---|---|---|---|---|\n"
 "| B8 ch.21 | L2 | 'one bare foot' but she then stands 'in her stocking feet' | 'one stockinged foot' | CLOSED |\n")
swap(p, "\n\n## Findings", "\n| 2027-01-01 | L2, L4 | Book 8 ch.21 and 22 | 1 fault (ch.21). ch.22: none found |\n\n## Findings")
add(B + "PROOFREAD_LOG_2.md", "ch.22 RP2 READ 2027-01-01. No change.\nch.21 RP2 READ 2027-01-01. FIXED: bare foot against stocking feet.\n")
add(S + "PROOFREAD_STATUS.md", "- 2027-01-01 IST: RP2 Book 8 ch.21 and 22 DONE. Book 8 ch.21 to 40 complete for RP2 lens L2. RP2 CLAIM: Book 8 ch.11 to 20 (chat with Zia). Stale after 12 hours with no stamp.\n")
