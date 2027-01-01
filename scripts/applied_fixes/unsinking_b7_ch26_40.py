import pathlib, sys
B = pathlib.Path("novels/the-unsinking-book-7")
S = pathlib.Path("novels/the-unsinking-series")

EDITS = {
26: [("by a man who could not keep count of forty.", "by a man who could not stop counting.")],
28: [("waiting for one kind of noise, and he could not help having heard all the other kinds.", "waiting for one noise in particular, and he could not help having heard all the others.")],
30: [("through sixty yards of rock and nine terraces,", "through all the rock between this place and Cindra's roof,")],
31: [("She had eaten Fitch's bread. She had eaten it slowly", "The Speaker had eaten Fitch's bread. She had eaten it slowly")],
32: [("It was the kind of thing that a son says.", "It was a thing that a son says.")],
33: [("gathered the whole gray mass of it in her fist", "gathered the whole gray mass of her hair in her fist"),
     ("stood looking straight up, while the water ran out of the corners of his eyes and into his ears.", "stood looking straight up, so that nothing should run down his face."),
     ("It had turned out to be Tobin's, and I had wiped it off with my sleeve.", "The high one had turned out to be Tobin's, and I had wiped it off with my sleeve.")],
34: [("I had arranged them so nicely an hour before,", "I had arranged them so nicely not a quarter of an hour before,"),
     ("He had never, I think, in all his years at her Office, touched her further than the elbow.", "He had shared her weight with Tobin often enough, but he had never, I think, in all his years at her Office, taken her up alone.")],
35: [("as tall as a chapel door,", "as tall as a barn door,")],
36: [("\"And no wish,\" said Hesper.\n", "\"And no wish,\" said Hesper.\n\n\"Fitch has one arm. Maud is hardly older than we are. And somebody has to write it.\"\n")],
37: [("THEN A SORT OF FLOWER.", "THEN A LITTLE FLOWER.")],
38: [("She was alive. She had a sore wrist and a cold,", "The Speaker was alive. She had a sore wrist and a cold,")],
39: [("and the second time he came out one short.", "and both times he came out one short."),
     ("We passed the top of the stair, and after it the line.\n\nI knew the line by my ears, which rang, and by my mother, who did not change at all. Sorrel lifted her face. She had weather again.", "We passed the top of the stair.\n\nSorrel lifted her face into the rain.")],
}

NOTES = {
26: "the Counting Man 'could not keep count of forty'.",
27: None,
28: "banned phrase.",
29: None,
30: "'sixty yards of rock and nine terraces' (the Well has eight, and is far deeper).",
31: "unclear 'She' for the Speaker.",
32: "banned phrase.",
33: "unclear 'it' (hair; the Tobin mark); the water-into-ears image used three times.",
34: "Ferrow had 'never touched her further than the elbow' after carrying her for days; 'an hour before' was minutes.",
35: "'chapel door' in a world with no chapels.",
36: "Linnea called the turns list 'everyone' with Fitch, Maud and herself missing.",
37: "banned phrase.",
38: "unclear 'She' for the Speaker.",
39: "second count could not differ from the first; the hoist 'passed the line', which runs across the floor.",
40: None,
}

def swap(p, old, new):
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1:
        sys.exit(f"{p.name}: expected 1 match, got {t.count(old)}: {old}")
    p.write_text(t.replace(old, new), encoding="utf-8")

# check every swap before writing any
for n, es in EDITS.items():
    t = (B / "chapters" / f"chapter_{n}.md").read_text(encoding="utf-8")
    for old, new in es:
        if t.count(old) != 1:
            sys.exit(f"chapter_{n}: expected 1 match, got {t.count(old)}: {old}")
for n, es in EDITS.items():
    for old, new in es:
        swap(B / "chapters" / f"chapter_{n}.md", old, new)

log = B / "PROOFREAD_LOG.md"
s = log.read_text(encoding="utf-8").rstrip("\n")
s += "\n\n## Fault read, ch.26 to 40 (2027-01-01 IST, chat with Zia, on Zia's order)\n\n"
for n, note in NOTES.items():
    s += f"ch.{n} READ FIXED (2027-01-01 IST). Fixed: {note}\n" if note else f"ch.{n} READ (2027-01-01 IST). No change.\n"
log.write_text(s + "\n", encoding="utf-8")

swap(S / "PROOFREAD_STATUS.md", "- 2027-01-01 IST: CLAIM (Claude, chat with Zia, on Zia's order). Book 7 ch.26 to 30, fault read.\n",
     "- 2027-01-01 IST: Book 7 ch.26 to 40 fault read DONE and closed (chat with Zia, takeover on his order). Book 7 fault read complete. No claim held.\n")
swap(S / "HANDOFF.md", "**Next:** Book 7 fault read, ch.26 to 36 (ch.6 to 25 done 2027-01-01).",
     "**Next:** Book 8. The Book 7 fault read is complete (ch.6 to 40, 2027-01-01).")
