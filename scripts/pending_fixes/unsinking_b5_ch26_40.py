import pathlib, sys
D = pathlib.Path("novels/the-unsinking-book-5")
FIXES = [
 (26, "let thirty years of dust settle on it", "let the dust settle on it"),
 (26, "\"I haven't got one. I gave you three and the captain one.\"", "\"I've none to spare. I gave you three and the captain one.\""),
 (29, "in sixties, because sixty was all she had ever counted to:", "in sixties, because that was how she'd been taught to count a watch:"),
 (30, "I've no Gift to trouble you,", "I've no Gift that'd trouble a Granite man,"),
 (31, "my pole, which was strapped to mine,", "my pole, which was strapped to my pack,"),
 (33, "a gray curve as high as a church", "a gray curve as high as the Hall"),
 (33, "round the wool.", "round the silk."),
 (34, "It had never once been inside it.", "Not since the steps at Loam had it been inside it."),
 (37, "the green wool whipped out behind me", "the green silk whipped out behind me"),
 (38, " The first had been at Clay, the second the day after, the third on the Shelf.", ""),
 (39, "\"You said that at the table,\" I said.", "\"You said that in the hall,\" I said."),
 (40, "Sorrel, behind me, had stopped holding her head carefully.", "Sorrel, ahead of us, had stopped holding her head carefully."),
 (40, "She came forward and walked at my shoulder,", "She dropped back and walked at my shoulder,"),
 (40, "so Fitch lifted me by the belt,", "so Fitch lifted me under the arms,"),
 (40, "where the passage floor was swept thick and soft with fine gray dust,", "where the fine gray dust lay thick and soft,"),
]
for ch, old, new in FIXES:
    p = D / "chapters" / f"chapter_{ch:02d}.md"
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"ch{ch}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")
with (D / "READTHROUGH_LOG.md").open("a", encoding="utf-8") as f:
    f.write("- 2026-12-31 IST, ch.26 to 40 read in full. FIXED ch.26, 29, 30, 31, 33, 34, 37 to 40. ch.27, 28, 32, 35, 36: no change. OPEN: ch.26 says Fitch's draws are still spent from the ch.22 tunnel, but a dawn has passed since.\n")

notes = {
 26: "dust age; the bun line. OPEN: Fitch's draws are still spent from the ch.22 tunnel although a dawn has passed (needs Zia's yes on a story fix).",
 29: "Hesper's counting in sixties.", 30: "Lucan has a Gift.", 31: "the pole strapped to a pack.",
 33: "church simile; scarf is silk (ch.10).", 34: "Ferrow's knife had been inside the cold at Loam.",
 37: "scarf is silk.", 38: "repeated sentence on the counted dawns.", 39: "where Linnea said it.",
 40: "walking order; Emrys has no belt after ch.36; the dust on the floor.",
}
lines = []
for ch in range(26, 41):
    if ch in notes:
        lines.append(f"ch.{ch:02d} READ FIXED VERIFIED (fix script unsinking_b5_ch26_40, 2026-12-31 IST, Claude chat with Zia). {notes[ch]}")
    else:
        lines.append(f"ch.{ch:02d} READ (2026-12-31 IST, Claude chat with Zia). No change.")
L = D / "PROOFREAD_LOG.md"
t = L.read_text(encoding="utf-8")
head = "\n## Open items"
if t.count(head) != 1:
    sys.exit("log: heading not found once")
block = "\n\n### Read-through of 2026-12-31 IST, ch.26 to 40 (read in full from the live files; facts script run; not a full CROSS_BOOK_FACTS.md check)\n" + "\n".join(lines) + "\n"
L.write_text(t.replace(head, block + head), encoding="utf-8")
B = pathlib.Path("novels/the-unsinking-series/PROOFREAD_STATUS.md")
b = B.read_text(encoding="utf-8")
mark = "## Claim and takeover lines (newest first)\n"
if b.count(mark) != 1:
    sys.exit("board: heading not found once")
claim = "- 2026-12-31 IST: CLAIM (Claude, chat with Zia, on Zia's order). Book 5 ch.26 to 40, read in full, fixed and stamped in the Book 5 PROOFREAD_LOG.md. With the claim below, ch.6 to 40 are read. One open item in ch.26 (Fitch's draws).\n"
B.write_text(b.replace(mark, mark + claim), encoding="utf-8")
