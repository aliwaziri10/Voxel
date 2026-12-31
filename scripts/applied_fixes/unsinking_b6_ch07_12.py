import pathlib, sys
B = pathlib.Path("novels/the-unsinking-book-6")
def swap(p, old, new):
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"{p.name}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")

swap(B / "chapters/chapter_03.md", "\"Four dawns, and it starts. I'd like to be a Terrace shallower before I find out the rest.\"",
     "\"Nothing's written past it. I'd like to be a Terrace shallower before anybody finds out.\"")
swap(B / "chapters/chapter_09.md", "Sorrel had pushed the scarf up off one eye.", "Sorrel had lifted her hand off her eyes.")
swap(B / "chapters/chapter_09.md", "nobody has touched it in four hundred years, and I've fed that plate",
     "nobody has opened it in four hundred years, and I've fed that plate")

log = B / "PROOFREAD_LOG.md"
s = log.read_text(encoding="utf-8").rstrip("\n")
s += "\n\nFault read, ch.7 to 12 (2027-01-01 IST, chat with Zia, on Zia's order).\n"
s += "ch.03 READ FIXED (2027-01-01 IST). Story gap closed: 'Four dawns, and it starts' set a threat that never comes (Deep Ache has no later stage; Emrys and Sorrel were already on their fourth dawn).\n"
s += "ch.09 READ FIXED (2027-01-01 IST). Sorrel pushed up a scarf that Lucan was holding and only lends her in ch.10; the plate is 'not opened', not 'not touched', since the Keeper lays her hands on it.\n"
for n in (7, 8, 10, 11, 12):
    s += f"ch.{n:02d} READ (2027-01-01 IST). No change.\n"
log.write_text(s, encoding="utf-8")

board = pathlib.Path("novels/the-unsinking-series/PROOFREAD_STATUS.md")
swap(board, "## Claim and takeover lines (newest first)\n",
     "## Claim and takeover lines (newest first)\n- 2027-01-01 IST: Book 6 ch.7 to 12 fault read DONE and closed, with the ch.3 ache-threat gap fixed (chat with Zia). Stamps in the Book 6 PROOFREAD_LOG.md. No claim held.\n")
