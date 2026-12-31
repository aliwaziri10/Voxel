import pathlib, sys
B = pathlib.Path("novels/the-unsinking-book-6")

def swap(p, old, new):
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"{p.name}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")

C = B / "chapters"
swap(C / "chapter_13.md", "But six loaves could be rolled", "But five loaves could be rolled")
swap(C / "chapter_13.md", "\"Six loaves,\" said Fitch", "\"Five loaves,\" said Fitch")
swap(C / "chapter_14.md", "*Five hundred and eight.*", "*Four hundred and eight.*")
swap(C / "chapter_15.md", "pointing at the plate with his chin, between one number and the next.", "pointing at the plate with his chin.")

log = B / "PROOFREAD_LOG.md"
s = log.read_text(encoding="utf-8").rstrip("\n")
s += "\n\nFault read, ch.13 to 17 (2027-01-01 IST, chat with Zia, on Zia's order).\n"
s += "ch.13 READ FIXED (2027-01-01 IST). Six loaves made and one broke, so five were rolled.\n"
s += "ch.14 READ FIXED (2027-01-01 IST). Count '508' came before the fifth notch (500); now '408'.\n"
s += "ch.15 READ FIXED (2027-01-01 IST). Lucan was not counting; 'between one number and the next' cut.\n"
s += "ch.16 READ (2027-01-01 IST). No change.\n"
s += "ch.17 READ (2027-01-01 IST). No change.\n"
log.write_text(s, encoding="utf-8")

board = pathlib.Path("novels/the-unsinking-series/PROOFREAD_STATUS.md")
swap(board, "- 2027-01-01 00:30 IST: CLAIM (Claude, chat with Zia, on Zia's order). Book 6 ch.13 to 17, fault read.\n",
     "- 2027-01-01 IST: Book 6 ch.13 to 17 fault read DONE and closed (chat with Zia). Stamps in the Book 6 PROOFREAD_LOG.md. Next is ch.18. No claim held.\n")
