import pathlib, sys
D = pathlib.Path("novels/the-unsinking-book-4")
FIXES = [
 (7, "and I had learned that night what happens when you spit one out.", "and I wasn't ready to spit these out."),
 (9, "and a hundred and three people who had nothing better to do.", "and everybody else who had nothing better to do."),
 (9, "and for the first time in my life I saw that he wasn't", "and I saw that he wasn't"),
 (15, "All of us together, forty hands on the stone,", "All forty of us together, with our hands on the stone,"),
 (16, "There were forty small hollows in a row", "There were eighty small hollows in a row"),
 (25, "through a wall of angry children", "through a wall that forty children were pushing"),
 (27, "at the six of us standing in a ring", "at the rest of us standing in a ring"),
 (28, "In red ink.", "In black ink."),
 (36, " It was the first time I ever heard him use his voice.", ""),
 (39, "On the twentieth day the Speaker came", "Twenty days later the Speaker came"),
 (40, "I had been reading her cord for fifty days.", "I had been reading her cord for a month."),
]
for ch, old, new in FIXES:
    p = D / "chapters" / f"chapter_{ch:02d}.md"
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"ch{ch}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")
log = D / "TRIM_LOG.md"
log.write_text(log.read_text(encoding="utf-8") + "- 2026-12-30 IST, full read of ch.1 to 40. FIXED ch.7, 9, 15, 16, 25, 27, 28, 36, 39, 40 (continuity, counting and timeline slips; see scripts/fix_unsinking_b4_readthrough.py). The Book 4 KDP PDF must be rebuilt.\n", encoding="utf-8")
claim = pathlib.Path("novels/the-unsinking-series/CLAIM_DEEP_READ.md")
claim.write_text(claim.read_text(encoding="utf-8").rstrip("\n") + "\nRELEASED 2026-12-30 IST: Book 4 ch.1 to 40 read in full; fixes in TRIM_LOG.md. Book 4 deep read COMPLETE. No claim held.\n", encoding="utf-8")
