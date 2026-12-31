import pathlib, sys
h = pathlib.Path("novels/the-unsinking-series/HANDOFF.md")
t = h.read_text(encoding="utf-8")
top = "# The Unsinking: session handoff (updated 2027-01-01)\n"
if t.count(top) != 1:
    sys.exit("handoff header")
note = """
## START HERE (2027-01-01 IST, latest). This wins over every older note below.

**Done:** Books 1 to 5 manuscripts are done for KDP (Zia's word, 2026-12-31). Do not reopen them without his order (the one exception: Book 2 ch.22 east wall to west wall, fixed 2027-01-01). Book 6 ch.1 to 40 are all stamped. No claim is held on Book 6.

**Next:** Book 7 ch.6 to 36. The status board shows no stamp for them. Read the Book 7 PROOFREAD_LOG.md first: it says some were read before claim lines were written. After that, Book 8 (older notes below list open items, and an old claim file; check them live).

**Zia's order:** claim, read every line, fix every fault yourself (rewrite if needed), stamp, push, take the next batch. Do not stop to ask. Do not leave items for him.

**How:**
1. Pull, then read PROOFREAD_STATUS.md. Another chat may be working: never take a fresh claim. Claim at most five chapters.
2. To edit without retyping chapters, commit a small script to scripts/pending_fixes/ (see scripts/applied_fixes/ for examples). The apply-pending-fixes workflow runs it: exact-match swaps in chapters, stamp lines in the book's PROOFREAD_LOG.md, claim line in PROOFREAD_STATUS.md.
3. Pull after one to two minutes and check the fix is live. If the script is still in pending_fixes, push a small change to it to start the workflow again. A 409 on push means the bot pushed first: retry.
4. Before reporting a clash, check it against the full passage. Two earlier reports were wrong (the cistern irons, and the Book 2 ch.14 count).
"""
h.write_text(t.replace(top, top + note), encoding="utf-8")
