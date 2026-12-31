import pathlib, re, sys
B = pathlib.Path("novels/the-unsinking-book-6")

p = B / "chapters/chapter_03.md"
t = p.read_text(encoding="utf-8")
new = "\"As long as we can stand it,\" said Linnea. \"Anselm's rule stops at the ache. Nothing's written past it.\" She turned the ledger over on her knee. \"I'd still like to be a Terrace shallower as soon as we can manage it.\""
t, n = re.subn(r"(?m)^\"Anselm said the rule stops at the ache,\" said Linnea\..*$", lambda m: new, t)
if n != 1:
    sys.exit(f"ch3: {n} matches")
p.write_text(t, encoding="utf-8")

log = B / "PROOFREAD_LOG.md"
s = log.read_text(encoding="utf-8").rstrip("\n")
s += "\n\nch.03 READ FIXED (2027-01-01 IST). Removed the Tull's twenty-two warning, which nothing paid off, and the repeated line.\n"
log.write_text(s, encoding="utf-8")

board = pathlib.Path("novels/the-unsinking-series/PROOFREAD_STATUS.md")
h = "## Claim and takeover lines (newest first)\n"
b = board.read_text(encoding="utf-8")
if b.count(h) != 1:
    sys.exit("board header")
board.write_text(b.replace(h, h + "- 2027-01-01 00:30 IST: CLAIM (Claude, chat with Zia, on Zia's order). Book 6 ch.13 to 17, fault read.\n"), encoding="utf-8")
