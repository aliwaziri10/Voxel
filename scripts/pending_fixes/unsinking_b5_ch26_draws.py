import pathlib, sys
D = pathlib.Path("novels/the-unsinking-book-5")
def swap(p, old, new):
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"{p.name}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")
C = D / "chapters" / "chapter_26.md"
swap(C, "He had spent every draw he owned on a tunnel under four Slate walls, and a draw isn't a thing you borrow. It comes back with the first light and not a breath before. A hall with no windows has no first light.",
        "He had both his draws, but Clay wouldn't wake inside my cold, and my cold had to stay round all of us until the night was whole. Break it before first light and the night would count. A hall with no windows has no first light.")
swap(C, "Fitch's Clay couldn't wake inside my cold, and my cold was a pace and a half", "My cold was a pace and a half")
swap(D / "PROOFREAD_LOG.md", "OPEN: Fitch's draws are still spent from the ch.22 tunnel although a dawn has passed (needs Zia's yes on a story fix).",
        "Fitch's draws fixed on Zia's order: he has both, and waits for dawn so the sheltered night stays whole (script unsinking_b5_ch26_draws).")
with (D / "READTHROUGH_LOG.md").open("a", encoding="utf-8") as f:
    f.write("- 2026-12-31 IST, ch.26 FIXED on Zia's order: the open point on Fitch's draws is closed.\n")
B = pathlib.Path("novels/the-unsinking-series/PROOFREAD_STATUS.md")
swap(B, " One open item in ch.26 (Fitch's draws).", " The ch.26 item (Fitch's draws) was fixed the same day; nothing is open.")
