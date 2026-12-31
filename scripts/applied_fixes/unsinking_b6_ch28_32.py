import pathlib, sys
B = pathlib.Path("novels/the-unsinking-book-6")

def swap(p, old, new):
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"{p.name}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")

C = B / "chapters"
swap(C / "chapter_31.md", "Every second night since spring, the Keeper had said.", "Every second night, Ferrow had said.")
swap(C / "chapter_32.md", "which I had never seen her do", "which I had not seen her do since she first sat down on the sill")

log = B / "PROOFREAD_LOG.md"
s = log.read_text(encoding="utf-8").rstrip("\n")
s += "\n\nFault read, ch.28 to 32 (2027-01-01 IST, second chat with Zia, on Zia's order).\n"
s += "ch.28 READ (2027-01-01 IST). No change.\n"
s += "ch.29 READ (2027-01-01 IST). No change. OPEN: they reach the door on the forty-seventh day (ch.28), the stick is heard at once, and in the same visit it is Emrys's birthday, the fiftieth day. No line marks the days between. Needs Zia.\n"
s += "ch.30 READ (2027-01-01 IST). No change.\n"
s += "ch.31 READ FIXED (2027-01-01 IST). The loaf every second night was told by Ferrow (ch.29), not the Keeper.\n"
s += "ch.32 READ FIXED (2027-01-01 IST). Em had 'never' seen the Speaker take off her spectacles, but she did in ch.29.\n"
log.write_text(s + "\n", encoding="utf-8")

board = pathlib.Path("novels/the-unsinking-series/PROOFREAD_STATUS.md")
swap(board, "- 2027-01-01 IST: CLAIM (Claude, second chat with Zia, on Zia's order). Book 6 ch.28 to 32, fault read.\n",
     "- 2027-01-01 IST: Book 6 ch.28 to 32 fault read DONE and closed (second chat with Zia). Stamps in the Book 6 PROOFREAD_LOG.md. No claim held on these.\n- 2027-01-01 IST: CLAIM (Claude, second chat with Zia, on Zia's order). Book 6 ch.33 to 37, fault read.\n")
