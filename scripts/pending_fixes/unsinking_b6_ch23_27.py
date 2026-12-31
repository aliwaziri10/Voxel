import pathlib, sys
B = pathlib.Path("novels/the-unsinking-book-6")

def swap(p, old, new):
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"{p.name}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")

swap(B / "chapters" / "chapter_27.md", "two more nights to sit", "three nights to sit")

log = B / "PROOFREAD_LOG.md"
s = log.read_text(encoding="utf-8").rstrip("\n")
s += "\n\nFault read, ch.23 to 27 (2027-01-01 IST, second chat with Zia, on Zia's order).\n"
s += "ch.23 READ (2027-01-01 IST). No change.\n"
s += "ch.24 READ (2027-01-01 IST). No change.\n"
s += "ch.25 READ (2027-01-01 IST). No change.\n"
s += "ch.26 READ (2027-01-01 IST). No change.\n"
s += "ch.27 READ FIXED (2027-01-01 IST). The Gaffer had 'two more nights' before any of the three nights had passed; now 'three nights'.\n"
log.write_text(s + "\n", encoding="utf-8")

board = pathlib.Path("novels/the-unsinking-series/PROOFREAD_STATUS.md")
swap(board, "- 2027-01-01 IST: CLAIM (Claude, second chat with Zia, on Zia's order). Book 6 ch.23 to 27, fault read. Ch.18 to 22 is held by the other chat.\n",
     "- 2027-01-01 IST: Book 6 ch.23 to 27 fault read DONE and closed (second chat with Zia). Stamps in the Book 6 PROOFREAD_LOG.md. No claim held on these.\n- 2027-01-01 IST: CLAIM (Claude, second chat with Zia, on Zia's order). Book 6 ch.28 to 32, fault read.\n")
