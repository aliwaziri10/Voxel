import pathlib, sys
D = pathlib.Path("novels/the-unsinking-book-5")
FIXES = [
 (10, "a plain block of brown stone, as tall as a man, with a hollow worn in its face the shape of a hand.", "a plain block of gray stone, the height of a table, with a crack across the top."),
 (10, "I had never seen it, and I had thought about it more than any other object in the world.", "I had laid my hand on it three springs running, and I had thought about it more than any other object in the world."),
 (16, "Tarn's boy came up the cart ramp at noon yesterday", "Tarn's boy came down the cart ramp at noon yesterday"),
 (16, "Ferrow's been on this Shelf since the middle of the month,", "Ferrow's back on this Shelf,"),
 (16, "In the window, in a hand that was not Linnea's, in ink that had gone dry a week ago, stood the printed line. And under it, written in Linnea's own ink,", "Below the window, in a clerk's perfect hand, stood the printed line. And under it, written in the Speaker's own ink, dry this week past,"),
 (18, "She had taken the crack from me. She's the smallest of us and she has the best eyes, and she kept", "She had taken the crack from me, and she kept"),
 (18, "I had come within a stone's throw of the middle of a Rite once before, and I had failed it.", "I had been in the middle of a Rite before, three times, and failed every one."),
 (18, "Then I remembered what Linnea had said to me in the kiln room in Clay town, in the dark, with her pencil in her hand.", "Then I remembered what Linnea had said to me on the rock outside Tarn's door, in the first gray, with her pencil in her hand."),
 (18, "It was leaning the way the Stair had leaned the day I let go of Linnea's hand.", "It was leaning the way the brace on the Stair had leaned under Linnea's foot."),
 (19, "I had heard about it for a day and a half,", "I had heard about it for a day,"),
 (19, "towing the tallest of us on a string", "towing one of us on a string"),
 (20, "then Lucan, then Linnea, then me,", "then Linnea, then Lucan, then me,"),
 (20, "\"I have counted twelve hundred and six paces of the Dark Mile to the last wall.", "\"It is twelve hundred and six paces by my count to the last wall."),
 (20, "very level, very near, and a good deal farther away than I'd thought.", "very level, and a good deal farther away than I'd thought."),
 (21, "I had my first laugh in a week.", "I had my first good laugh in days."),
 (22, "\"Haskell said that the Well breathes in and out. Tarn said it goes the way the Well goes.", "\"Every hauler says that the Well breathes in and out. Tarn said they all told her it goes the way the Well goes."),
 (23, "It was Sorrel who went across first, in the end,", "It was Sorrel who went across first of us, in the end,"),
 (23, "onto the open shelf of the Fifth Terrace in the full white light of the morning.", "onto the open shelf of the Fifth Terrace in the full white light of the afternoon."),
 (24, "as a man rises for ladies at a station,", "as a man rises for a Keeper,"),
]
for ch, old, new in FIXES:
    p = D / "chapters" / f"chapter_{ch:02d}.md"
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"ch{ch}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")
with (D / "READTHROUGH_LOG.md").open("a", encoding="utf-8") as f:
    f.write("- 2026-12-31 IST, ch.16 to 25 read in full. FIXED ch.16, 18 to 24, and ch.10 again (Loam Stone against Book 1: Emrys had sat there three springs). ch.17, 25: no change.\n")
