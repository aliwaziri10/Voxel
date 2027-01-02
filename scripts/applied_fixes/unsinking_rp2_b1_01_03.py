# re-sent to start the apply job
B = "novels/the-unsinking-book-1/"
S = "novels/the-unsinking-series/"
def swap(p, old, new):
    s = open(p, encoding="utf-8").read()
    assert s.count(old) == 1, (p, old)
    open(p, "w", encoding="utf-8").write(s.replace(old, new))
def add(p, t):
    open(p, "a", encoding="utf-8").write(t)
swap(B + "chapters/chapter_02.md", "because I had once been allowed to lift it in the stores.", "because when I was small I had been allowed to try lifting it in the stores.")
swap(B + "chapters/chapter_03.md", "He stood behind the Witness's stool with the folding stool's legs in his hand and looked at the spilled sand", "He stood behind the Witness's stool and looked at the spilled sand")
add(S + "SECOND_PASS.md", "\n2027-01-02: order changed on Zia's word to FORWARD from Book 1 (only one profile works at a time). Book 1 ch.1 to 3 read, lenses L2, L4, L6. Fixed: ch.2 (he could only raise the proving sack to his knees, yet ch.3 has him hold it out at arm's length: now a childhood memory); ch.3 (Lucan held the legs of the stool the Witness was sitting on). NEXT: Book 1 ch.4 onward.\n")
add(S + "PROOFREAD_STATUS.md", "- 2027-01-02 IST: RP2 Book 1 ch.1 to 3 DONE and stamped. Book 8 L6 phrase thinning done. Next OPEN for RP2: Book 1 ch.4 onward.\n")
