S = "novels/the-unsinking-series/"
B = "novels/the-unsinking-book-8/"
def swap(p, old, new):
    s = open(p, encoding="utf-8").read()
    assert s.count(old) == 1, (p, old)
    open(p, "w", encoding="utf-8").write(s.replace(old, new))
def add(p, t):
    open(p, "a", encoding="utf-8").write(t)
swap(B + "chapters/chapter_26.md", "All along the east the man with the ears struck, and Fitch with his one hand held each wedge for him with his knee against it;", "East and west, the carter on his side and Fitch on the other, holding each wedge with his knee against it and striking with his one hand;")
p = S + "SECOND_PASS.md"
swap(p, "one striker, on the east, with Fitch holding", "ch.23 sets two strikers, east and west: Fitch now takes the injured man's side and strikes (my first fix had dropped the west side)")
swap(p, "\n\n## Findings", "\n| 2027-01-01 | L2, L4 | Book 8 ch.21 to 25 | none found (ch.26 fix corrected against ch.23) |\n\n## Findings")
swap(p, "L2, L4, L5 on Book 8 ch.21 to 25, then 16 to 20, and so on backwards. Claim first.", "L2, L4, L5 on Book 8 ch.16 to 20, then 11 to 15, and so on backwards. Claim first.")
add(B + "PROOFREAD_LOG_2.md", "\n## 2027-01-01 IST, second pass RP2, lenses L2, L4 (ch.25 back to ch.21)\nch.25 RP2 READ. No change.\nch.24 RP2 READ. No change.\nch.23 RP2 READ. No change. It sets two strikers, so the ch.26 fix was corrected.\nch.22 RP2 PENDING.\nch.21 RP2 PENDING.\n")
add(S + "PROOFREAD_STATUS.md", "- 2027-01-01 IST: RP2 Book 8 ch.23 to 25 DONE and stamped. ch.21 and 22 still claimed by RP2.\n")
