import pathlib, sys
B = pathlib.Path("novels/the-unsinking-book-7")
S = pathlib.Path("novels/the-unsinking-series")

def swap(p, old, new):
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"{p.name}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")

C = B / "chapters"
swap(C / "chapter_09.md", "while Fitch laid his own coat over her,", "while Fitch laid one of the blankets over her,")
swap(C / "chapter_10.md", "Then he tore a button off the front of his shirt.", "Then he tore a button off the front of his coat.")
swap(C / "chapter_11.md", "There was a thing lying under Fitch's coat", "There was a thing lying under a blanket")
swap(C / "chapter_12.md", "He looked at the Keeper's place under the old coat.", "He looked at the Keeper's place under the blanket.")
swap(C / "chapter_16.md", "I've counted them for Tull since I was her size.", "I've counted them for Tull since I was ten.")

log = B / "PROOFREAD_LOG.md"
s = log.read_text(encoding="utf-8").rstrip("\n")
s += "\n\n## Fault read, ch.16 to 20 (2027-01-01 IST, chat with Zia, on Zia's order)\n\n"
s += "ch.09 to 12 FIXED (2027-01-01 IST). Fitch's coat was left over the Keeper in ch.9, but he wears it from ch.18 on. She is now under a blanket; the ch.10 button comes off his coat again.\n"
s += "ch.16 READ FIXED (2027-01-01 IST). Hesper had counted 'since I was her size'; now 'since I was ten', as in ch.6.\n"
s += "ch.17 READ (2027-01-01 IST). No change.\n"
s += "ch.18 READ (2027-01-01 IST). No change.\n"
s += "ch.19 READ (2027-01-01 IST). No change.\n"
s += "ch.20 READ (2027-01-01 IST). No change.\n"
log.write_text(s + "\n", encoding="utf-8")

board = S / "PROOFREAD_STATUS.md"
swap(board, "- 2027-01-01 IST: CLAIM (Claude, chat with Zia, on Zia's order). Book 7 ch.16 to 20, fault read.\n",
     "- 2027-01-01 IST: Book 7 ch.16 to 20 fault read DONE and closed (chat with Zia). Stamps in the Book 7 PROOFREAD_LOG.md. No claim held. Next is ch.21.\n")
swap(S / "HANDOFF.md", "**Next:** Book 7 fault read, ch.16 to 36 (ch.6 to 15 done 2027-01-01).",
     "**Next:** Book 7 fault read, ch.21 to 36 (ch.6 to 20 done 2027-01-01).")
