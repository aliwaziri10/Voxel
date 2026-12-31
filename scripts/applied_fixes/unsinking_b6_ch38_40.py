import pathlib, sys
B = pathlib.Path("novels/the-unsinking-book-6")

def swap(p, old, new):
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"{p.name}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")

# re-run: the first push did not start the apply workflow
log = B / "PROOFREAD_LOG.md"
s = log.read_text(encoding="utf-8").rstrip("\n")
s += "\n\nFault read, ch.38 to 40 (2027-01-01 IST, second chat with Zia, on Zia's order).\n"
s += "ch.38 READ (2027-01-01 IST). No change.\n"
s += "ch.39 READ (2027-01-01 IST). No change.\n"
s += "ch.40 READ (2027-01-01 IST). No change.\n"
s += "OPEN for Zia: (1) ch.28 to 29, forty-seventh day to birthday (see ch.29 stamp). (2) The cistern irons are taken out (ch.24, still out in ch.28) but ch.35 and ch.37 to 39 climb irons there.\n"
log.write_text(s + "\n", encoding="utf-8")

board = pathlib.Path("novels/the-unsinking-series/PROOFREAD_STATUS.md")
swap(board, "- 2027-01-01 IST: CLAIM (Claude, second chat with Zia, on Zia's order). Book 6 ch.38 to 40, fault read.\n",
     "- 2027-01-01 IST: Book 6 ch.38 to 40 fault read DONE and closed (second chat with Zia). Ch.23 to 40 are now read and stamped. Two open items are in the Book 6 PROOFREAD_LOG.md. No claim held on these.\n")
