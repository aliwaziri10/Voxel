import pathlib, sys
board = pathlib.Path("novels/the-unsinking-series/PROOFREAD_STATUS.md")
h = "## Claim and takeover lines (newest first)\n"
b = board.read_text(encoding="utf-8")
if b.count(h) != 1:
    sys.exit("board header")
board.write_text(b.replace(h, h + "- 2027-01-01 IST: CLAIM (Claude, second chat with Zia, on Zia's order). Book 6 ch.23 to 27, fault read. Ch.18 to 22 is held by the other chat.\n"), encoding="utf-8")
