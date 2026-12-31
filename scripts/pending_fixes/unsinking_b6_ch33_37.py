import pathlib, sys
B = pathlib.Path("novels/the-unsinking-book-6")

def swap(p, old, new):
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"{p.name}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")

C = B / "chapters"
swap(C / "chapter_34.md", "I had said it three times already that day, in a hall full of lamps, to a woman with a pen, and it had stopped being a word.",
     "I had answered to it once already that day, in a hall full of lamps, to a woman with a pen, and now it had stopped being a word.")
swap(C / "chapter_34.md", "waiting at a blue shutter.", "waiting at her own door.")
swap(C / "chapter_36.md", "I have two sheets nailed to the post", "I have three sheets nailed to the post")

log = B / "PROOFREAD_LOG.md"
s = log.read_text(encoding="utf-8").rstrip("\n")
s += "\n\nFault read, ch.33 to 37 (2027-01-01 IST, second chat with Zia, on Zia's order).\n"
s += "ch.33 READ (2027-01-01 IST). No change.\n"
s += "ch.34 READ FIXED (2027-01-01 IST). Em had not said his name 'three times already that day' (ch.30: answered once); Cindra was 'waiting at a blue shutter', which is the Sergeant's house.\n"
s += "ch.35 READ (2027-01-01 IST). No change.\n"
s += "ch.36 READ FIXED (2027-01-01 IST). The post carries three sheets (ch.24 to 27), not two.\n"
s += "ch.37 READ (2027-01-01 IST). No change.\n"
log.write_text(s + "\n", encoding="utf-8")

board = pathlib.Path("novels/the-unsinking-series/PROOFREAD_STATUS.md")
swap(board, "- 2027-01-01 IST: CLAIM (Claude, second chat with Zia, on Zia's order). Book 6 ch.33 to 37, fault read.\n",
     "- 2027-01-01 IST: Book 6 ch.33 to 37 fault read DONE and closed (second chat with Zia). Stamps in the Book 6 PROOFREAD_LOG.md. No claim held on these.\n- 2027-01-01 IST: CLAIM (Claude, second chat with Zia, on Zia's order). Book 6 ch.38 to 40, fault read.\n")
