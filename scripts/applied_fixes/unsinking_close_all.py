import pathlib, re, sys
N = pathlib.Path("novels")
B6 = N / "the-unsinking-book-6"
B2 = N / "the-unsinking-book-2"

def swap(p, old, new):
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"{p.name}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")

c28 = B6 / "chapters" / "chapter_28.md"
swap(c28, "It was the forty-seventh day when we came to the post.", "It was early on the fiftieth day when we came to the post.")
swap(c28, "I had the forty-seventh day in my head, and three clear days, and an old man to get down a stair",
     "I had the fiftieth day in my head, and most of it still to come, and an old man to get down a stair")

c22 = B2 / "chapters" / "chapter_22.md"
t = c22.read_text(encoding="utf-8")
t, n = re.subn(r"\bEast\b", "West", t)
t, m = re.subn(r"\beast\b", "west", t)
if (n, m) != (4, 2) and n + m != 5:
    sys.exit(f"ch22 east count {n} {m}")
c22.write_text(t, encoding="utf-8")

def add(p, text):
    p.write_text(p.read_text(encoding="utf-8").rstrip("\n") + "\n" + text, encoding="utf-8")

add(B6 / "PROOFREAD_LOG.md",
    "\nFault read, ch.18 to 22 (2027-01-01 IST, second chat with Zia, takeover on Zia's order).\n"
    "ch.18 READ (2027-01-01 IST). No change.\n"
    "ch.19 READ (2027-01-01 IST). No change.\n"
    "ch.20 READ (2027-01-01 IST). No change.\n"
    "ch.21 READ (2027-01-01 IST). No change.\n"
    "ch.22 READ (2027-01-01 IST). No change.\n"
    "CLOSED: ch.28 now reaches the post early on the fiftieth day, so ch.29 (birthday) follows. This replaces the forty-seventh day in LEDGER_5.md.\n"
    "CLOSED, no change: the cistern irons. Tobin took only the top three and part of a fourth (ch.24); the irons below remain.\n")
add(B2 / "PROOFREAD_LOG.md",
    "ch.22 FIXED (2027-01-01 IST). The dawn sun now lights the west wall. The east wall in ch.35 to 37 and 40 is noon or later and stays.\n"
    "CLOSED, no change (2027-01-01 IST): ch.14 count (Anselm set three hundred; Em lost it at two hundred and thirty). ch.4 pan (the five trials were before the pan went on the truck).\n")

board = N / "the-unsinking-series" / "PROOFREAD_STATUS.md"
swap(board, "- 2027-01-01 00:42 IST: TAKEOVER (Claude, second chat with Zia, on Zia's direct order). Book 6 ch.18 to 22, fault read; the 00:30 claim had no stamp.\n",
     "- 2027-01-01 IST: Book 6 ch.18 to 22 fault read DONE and closed (second chat with Zia, takeover on Zia's order; this also closes the 00:30 claim). Book 6 ch.1 to 40 are all stamped. No claim held.\n")

h = N / "the-unsinking-series" / "HANDOFF.md"
swap(h, "# The Unsinking: session handoff (updated 2026-12-30)\n",
     "# The Unsinking: session handoff (updated 2027-01-01)\n\n## 2027-01-01 IST\nBook 6 ch.1 to 40 fault read and stamped. The Book 2 east wall, ch.14 count and ch.4 pan items below are closed, as is the Book 6 day clash. See PROOFREAD_STATUS.md.\n")
