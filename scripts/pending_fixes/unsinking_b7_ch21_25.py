import pathlib, sys
B = pathlib.Path("novels/the-unsinking-book-7")
S = pathlib.Path("novels/the-unsinking-series")

def swap(p, old, new):
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"{p.name}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")

C = B / "chapters"
swap(C / "chapter_22.md", "The Sergeant's two turns?", "The Sergeant's turn?")
swap(C / "chapter_22.md", "the one that had not been through the hatch or the flood or the slot.", "the one that had been held up out of the flood and never let get wet through.")
swap(C / "chapter_23.md", "ran past my shoe and on,", "ran past my boot and on,")
swap(C / "chapter_25.md", "I tried to lift the man a finger off the floor, which would have left his fist nothing to push against, and remembered that I may not lay a Gift on a living body, and would not if I might. I tried the slab. I put Lightness on it,", "I thought of taking his weight and lifting him off the floor, which would have left his fist nothing to push against, but I could not have got my cheek to him while it was swinging. I tried the slab instead, as it came round by my face. I put Lightness on it,")

log = B / "PROOFREAD_LOG.md"
s = log.read_text(encoding="utf-8").rstrip("\n")
s += "\n\n## Fault read, ch.21 to 25 (2027-01-01 IST, chat with Zia, on Zia's order)\n\n"
s += "ch.21 READ (2027-01-01 IST). No change.\n"
s += "ch.22 READ FIXED (2027-01-01 IST). Linnea could not yet know of a second turn by the Sergeant; the dry pack had been through the flood and the slot.\n"
s += "ch.23 READ FIXED (2027-01-01 IST). 'Shoe' to 'boot'.\n"
s += "ch.24 READ (2027-01-01 IST). No change.\n"
s += "ch.25 READ FIXED (2027-01-01 IST). Emrys said he may not lay a Gift on a living body; series canon lets Lift take a person's weight.\n"
log.write_text(s + "\n", encoding="utf-8")

board = S / "PROOFREAD_STATUS.md"
swap(board, "- 2027-01-01 IST: CLAIM (Claude, chat with Zia, on Zia's order). Book 7 ch.21 to 25, fault read.\n",
     "- 2027-01-01 IST: Book 7 ch.21 to 25 fault read DONE and closed (chat with Zia). Stamps in the Book 7 PROOFREAD_LOG.md.\n- 2027-01-01 IST: CLAIM (Claude, chat with Zia, on Zia's order). Book 7 ch.26 to 30, fault read.\n")
swap(S / "HANDOFF.md", "**Next:** Book 7 fault read, ch.21 to 36 (ch.6 to 20 done 2027-01-01).",
     "**Next:** Book 7 fault read, ch.26 to 36 (ch.6 to 25 done 2027-01-01).")
