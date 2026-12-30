import pathlib, sys
D = pathlib.Path("novels/the-unsinking-book-5")
FIXES = [
 (6, '"When I say eighty, we go."', '"When I say go, we go. We have till eighty."'),
 (6, '"Eighty," said Linnea.\n\nWe went.', '"Go," said Linnea.\n\nWe went.'),
 (10, "The wind that had played it like a bad harp was gone", "The wind that had set it humming was gone"),
 (11, "I've been Examiner of the Terraces a long time, and I have never once found it necessary", "I was Examiner of the Terraces a long time, and I never once found it necessary"),
 (11, "Nobody looks at what an Examiner is having tea with.", "Nobody looks at what a man like that is having tea with."),
 (11, "I read the notice that the Office had posted at the Hall,", "I read the notice that the Office had posted,"),
 (11, "I've kept every book, Master Thale, for thirty-six years,", "I kept every book, Master Thale, for thirty-six years,"),
 (11, "as to a friend at a station.", "as to a friend across a market."),
 (12, "Lucan went down a sack chute like a letter into a post box.", "Lucan went down a sack chute feet first, without a word."),
 (12, '"Stenciled BEDDING, DAMP.', '"Painted BEDDING, DAMP.'),
 (13, "I had been waiting two days for the air to want me.", "I had been waiting a day for the air to want me."),
 (13, "for the first time in two days nobody was asking me anything.", "for the first time that day nobody was asking me anything."),
 (13, "arrange your guilt in alphabetical order.", "arrange your guilt in order."),
 (14, "She had put the cord down and taken out the ledger,", "She had taken out the ledger,"),
 (15, "Fitch had told us in the barrow how much Reserve", "Fitch had told us on the way to market how much Reserve"),
 (15, "and four gray coats behind him.", "and the other three gray coats behind him."),
 (15, "said Fitch, behind her.", "said Fitch, from farther up the line, without turning round."),
 (15, "and I was two behind her,", "and I was just behind her,"),
]
for ch, old, new in FIXES:
    p = D / "chapters" / f"chapter_{ch:02d}.md"
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"ch{ch}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")
with (D / "READTHROUGH_LOG.md").open("a", encoding="utf-8") as f:
    f.write("- 2026-12-31 IST, ch.6 to 15 read in full. FIXED ch.6 (lantern count), ch.10 (harp simile), ch.11 (Ferrow is a former Examiner; notice; station simile), ch.12 (post box, stenciled), ch.13 (days since the mill), ch.14 (cord already handed back), ch.15 (Warden count, line order). ch.7, 8, 9: no change.\n")
