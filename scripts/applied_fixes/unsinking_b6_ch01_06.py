import pathlib, sys

B = pathlib.Path("novels/the-unsinking-book-6")

ch = B / "chapters/chapter_02.md"
t = ch.read_text(encoding="utf-8")
old = "Older than Lucan's father."
if t.count(old) != 1:
    sys.exit("ch.02 line not found once")
ch.write_text(t.replace(old, "Older than your fathers."), encoding="utf-8")

log = B / "PROOFREAD_LOG.md"
s = log.read_text(encoding="utf-8").rstrip("\n")
s += "\n\nFault read, ch.1 to 6 (2026-01-01 IST, chat with Zia, on Zia's order for six chapters).\n"
for n in range(1, 7):
    if n == 2:
        s += "ch.02 READ FIXED (2027-01-01 IST). The Keeper used Lucan's name before hearing it: now \"Older than your fathers.\"\n"
    else:
        s += f"ch.{n:02d} READ (2027-01-01 IST). No change.\n"
log.write_text(s.replace("(2026-01-01 IST,", "(2027-01-01 IST,") + "\n", encoding="utf-8")

board = pathlib.Path("novels/the-unsinking-series/PROOFREAD_STATUS.md")
b = board.read_text(encoding="utf-8")
mark = "## Claim and takeover lines (newest first)\n"
if b.count(mark) != 1:
    sys.exit("heading not found once")
note = "- 2027-01-01 IST: Book 6 ch.1 to 6 fault read DONE and closed (chat with Zia; six chapters on Zia's order). Stamps in the Book 6 PROOFREAD_LOG.md. No claim held.\n"
board.write_text(b.replace(mark, mark + note), encoding="utf-8")
