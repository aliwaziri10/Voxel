import pathlib, sys
D = pathlib.Path("novels/the-unsinking-book-5")
FIXES = [
 (1, "as one man nods to another across a church.", "as one man nods to another across a crowded hall."),
 (2, "I'd had the half bun in my pocket since the fiftieth day of autumn, the thirty-day bun he'd baked me for my birthday,", "I'd had a bun in my pocket since the fiftieth day of autumn, a spare from the same baking as my birthday one,"),
 (3, "in black pencil, rubbed to silver by a hundred scoops of flour.", "in blue chalk, rubbed to ghosts by a hundred scoops of flour."),
]
for ch, old, new in FIXES:
    p = D / "chapters" / f"chapter_{ch:02d}.md"
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"ch{ch}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")
with (D / "READTHROUGH_LOG.md").open("a", encoding="utf-8") as f:
    f.write("- 2026-12-31 IST, ch.1 to 5 read. FIXED ch.1 (church), ch.2 (bun, against Book 4 ch.39), ch.3 (lid marks are blue chalk, as in Book 4).\n")
