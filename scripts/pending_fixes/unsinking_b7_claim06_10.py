import pathlib, sys
board = pathlib.Path("novels/the-unsinking-series/PROOFREAD_STATUS.md")
h = "## Claim and takeover lines (newest first)\n"
b = board.read_text(encoding="utf-8")
if b.count(h) != 1:
    sys.exit("board header")
board.write_text(b.replace(h, h + "- 2027-01-01 IST: CLAIM (Claude, chat with Zia, on Zia's order). Book 7 ch.6 to 10, fault read. Note: ch.6 to 36 already carry 2026-12-28 stamps in the Book 7 PROOFREAD_LOG.md; this is the new fault-read round.\n"), encoding="utf-8")
