import pathlib, sys, re
B = pathlib.Path("novels/the-unsinking-series/PROOFREAD_STATUS.md")
t = B.read_text(encoding="utf-8")
lines = t.split("\n")
rows = [i for i, l in enumerate(lines) if l.startswith("| 5 | ")]
if len(rows) != 4:
    sys.exit(f"expected 4 Book 5 rows, got {len(rows)}")
lines[rows[0]] = "| 5 | 1 to 40 | DONE. Zia, 2026-12-31 IST: the manuscripts of Books 1 to 5 are done for KDP. Ch.1 to 40 also had a read-through on 2026-12-31 (READTHROUGH_LOG.md). Do not reopen without Zia's order | novels/the-unsinking-book-5/PROOFREAD_LOG.md | 2026-12-31 |"
for i in reversed(rows[1:]):
    del lines[i]
t = "\n".join(lines)
mark = "## Claim and takeover lines (newest first)\n"
if t.count(mark) != 1:
    sys.exit("heading not found once")
note = "- 2026-12-31 IST: ZIA'S WORD: the KDP manuscripts of Books 1 to 5 are done. All earlier Book 5 claims are closed. Work moves to Book 6.\n"
B.write_text(t.replace(mark, mark + note), encoding="utf-8")
