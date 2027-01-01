S = "novels/the-unsinking-series/"
B = "novels/the-unsinking-book-8/"
def swap(p, old, new):
    s = open(p, encoding="utf-8").read()
    assert s.count(old) == 1, (p, old)
    open(p, "w", encoding="utf-8").write(s.replace(old, new))
def add(p, t):
    open(p, "a", encoding="utf-8").write(t)
swap(B + "chapters/chapter_26.md", "East and west, the carter on his side and Fitch with his one hand on the other, holding a wedge with his knee against it while the man with the ears struck;", "All along the east the man with the ears struck, and Fitch with his one hand held each wedge for him with his knee against it;")
p = S + "SECOND_PASS.md"
swap(p, "|---|---|---|---|---|\n", "|---|---|---|---|---|\n"
 "| B8 ch.26 | L2 | 'the carter on his side and Fitch ... on the other ... while the man with the ears struck' (the carter IS the man with the ears, so he is on both sides) | one striker, on the east, with Fitch holding | CLOSED |\n")
swap(p, "\n\n## Findings", "\n| 2027-01-01 | L2, L4 | Book 8 ch.26 to 30 | 1 fault (ch.26). ch.27 to 30: none found |\n\n## Findings")
swap(p, "L2, L4, L5 on Book 8 ch.26 to 30, then 21 to 25, and so on backwards. Claim first.", "L2, L4, L5 on Book 8 ch.21 to 25, then 16 to 20, and so on backwards. Claim first.")
add(B + "PROOFREAD_LOG_2.md", "\n## 2027-01-01 IST, second pass RP2, lenses L2, L4 (ch.30 back to ch.26)\nch.30 RP2 READ. No change.\nch.29 RP2 READ. No change.\nch.28 RP2 READ. No change.\nch.27 RP2 READ. No change.\nch.26 RP2 READ. FIXED: the hammering carter was placed on both sides of the round.\n")
add(S + "PROOFREAD_STATUS.md", "- 2027-01-01 IST: RP2 Book 8 ch.26 to 30 DONE and stamped. RP2 CLAIM: Book 8 ch.21 to 25 (chat with Zia). Stale after 12 hours with no stamp.\n")
