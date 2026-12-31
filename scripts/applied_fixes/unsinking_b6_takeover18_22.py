import pathlib, sys
board = pathlib.Path("novels/the-unsinking-series/PROOFREAD_STATUS.md")
h = "## Claim and takeover lines (newest first)\n"
b = board.read_text(encoding="utf-8")
if b.count(h) != 1:
    sys.exit("board header")
board.write_text(b.replace(h, h + "- 2027-01-01 00:42 IST: TAKEOVER (Claude, second chat with Zia, on Zia's direct order). Book 6 ch.18 to 22, fault read; the 00:30 claim had no stamp.\n"), encoding="utf-8")
