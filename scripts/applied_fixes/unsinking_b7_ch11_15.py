import pathlib, sys
B = pathlib.Path("novels/the-unsinking-book-7")
S = pathlib.Path("novels/the-unsinking-series")

def swap(p, old, new):
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"{p.name}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")

C = B / "chapters"
swap(C / "chapter_10.md", "Then he tore a button off the front of his coat.", "Then he tore a button off the front of his shirt.")
swap(C / "chapter_11.md", "There was a thing lying under Cindra's old coat", "There was a thing lying under Fitch's coat")
swap(C / "chapter_15.md", "Hesper went first, being light and furious.", "Hesper went first, being light and furious. Linnea followed her with the book held on top of her head.")

log = B / "PROOFREAD_LOG.md"
s = log.read_text(encoding="utf-8").rstrip("\n")
s += "\n\n## Fault read, ch.11 to 15 (2027-01-01 IST, chat with Zia, on Zia's order)\n\n"
s += "ch.10 FIXED (2027-01-01 IST, second change). Fitch tore a button off his coat after leaving that coat over the Keeper; now his shirt.\n"
s += "ch.11 READ FIXED (2027-01-01 IST). The Keeper lay under 'Cindra's old coat'; in ch.9 it is Fitch's.\n"
s += "ch.12 READ (2027-01-01 IST). No change.\n"
s += "ch.13 READ (2027-01-01 IST). No change.\n"
s += "ch.14 READ (2027-01-01 IST). No change.\n"
s += "ch.15 READ FIXED (2027-01-01 IST). Linnea never crossed the flood; one sentence added.\n"
log.write_text(s + "\n", encoding="utf-8")

board = S / "PROOFREAD_STATUS.md"
swap(board, "- 2027-01-01 IST: CLAIM (Claude, chat with Zia, on Zia's order). Book 7 ch.11 to 15, fault read.\n",
     "- 2027-01-01 IST: Book 7 ch.11 to 15 fault read DONE and closed (chat with Zia). Stamps in the Book 7 PROOFREAD_LOG.md. No claim held. Next is ch.16.\n")
swap(S / "HANDOFF.md", "**Next:** Book 7 fault read, ch.11 to 36 (ch.6 to 10 done 2027-01-01).",
     "**Next:** Book 7 fault read, ch.16 to 36 (ch.6 to 15 done 2027-01-01).")
