import pathlib, sys
B = pathlib.Path("novels/the-unsinking-book-7")
S = pathlib.Path("novels/the-unsinking-series")

def swap(p, old, new):
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"{p.name}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")

C = B / "chapters"
swap(C / "chapter_07.md", "I had woken at the end of nine yards of line,", "I had woken at the end of all three yards of my line,")
swap(C / "chapter_08.md", "It was the longest she had spoken to me since the landing below the Fourth.", "It was the most she had done for me since the shelf above the Fourth.")
swap(C / "chapter_09.md", "\"That's early,\" said Linnea. Her voice was perfectly flat. \"That's four days. That's inside what I said, it's just at the wrong end of it.\"", "\"That's one gone,\" said Linnea. Her voice was perfectly flat. \"Four days. That's inside what I said.\"")
swap(C / "chapter_10.md", "put her arm into the cradle up to the shoulder.", "put her arm into the cradle up to the elbow.")

log = B / "PROOFREAD_LOG.md"
s = log.read_text(encoding="utf-8").rstrip("\n")
s += "\n\n## Fault read, ch.6 to 10 (2027-01-01 IST, chat with Zia, on Zia's order)\n\n"
s += "ch.06 READ (2027-01-01 IST). No change.\n"
s += "ch.07 READ FIXED (2027-01-01 IST). 'Nine yards of line' clashed with the three yards in ch.6; now three.\n"
s += "ch.08 READ FIXED (2027-01-01 IST). Sorrel's short remark was called her longest since the Fourth, but she said more in ch.7.\n"
s += "ch.09 READ FIXED (2027-01-01 IST). Linnea called a four-day stroke 'early' and 'the wrong end' of three or four days.\n"
s += "ch.10 READ FIXED (2027-01-01 IST). Sorrel reached to the shoulder into a cradle only a forearm deep; now to the elbow.\n"
log.write_text(s + "\n", encoding="utf-8")

board = S / "PROOFREAD_STATUS.md"
swap(board, "- 2027-01-01 IST: CLAIM (Claude, chat with Zia, on Zia's order). Book 7 ch.6 to 10, fault read. Note: ch.6 to 36 already carry 2026-12-28 stamps in the Book 7 PROOFREAD_LOG.md; this is the new fault-read round.\n",
     "- 2027-01-01 IST: Book 7 ch.6 to 10 fault read DONE and closed (chat with Zia). Stamps in the Book 7 PROOFREAD_LOG.md. No claim held. Next is ch.11.\n")
swap(S / "HANDOFF.md", "**Next:** Book 7 ch.6 to 36. The status board shows no stamp for them.",
     "**Next:** Book 7 fault read, ch.11 to 36 (ch.6 to 10 done 2027-01-01). Ch.6 to 36 do carry 2026-12-28 stamps in the Book 7 log; only the board table is out of date.")
