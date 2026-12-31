# Book 6 proofread log

Started 2026-12-23 IST by the Zia chat session (Claude Sonnet 5.5) that claimed Book 6 ch.1 to 5 on the board (PROOFREAD_STATUS.md, commit 9384c897). Protocol and stamp format: novels/the-unsinking-series/PROOFREAD_MASTER_PLAN.md. One stamp per chapter, each in its own push, after the chapter was read in full from the live file, every change was pushed and verified, and the facts were checked.

🔒 ch.07 and 08 claimed for READ by a Zia chat session, 2026-12-24 08:45 IST (ch.04 to 06 of that claim are stamped). Ch.09 to 13 are open.

## State at the start (checked, not assumed)
- Book 6 on main: chapters 1 to 9 (the live count is in HANDOFF.md). Chapters 1 to 3 were pushed on 2026-12-21, chapters 4 to 9 on 2026-12-23. Each was READ once by its writing session and fixed once after the audit (Book 6 LEDGER.md, Chapter log). No fresh session had read any of them and no stamp existed before this file.
- Baseline: scripts/unsinking_audit.py --books 6 reported "mechanical: clean", 0 findings, 0 repeated twelve-word runs.
- Book 6 has no CANON_LOCK.md; new canon is listed in LEDGER.md ("New canon placed"). The series CANON_LOCK.md, CROSS_BOOK_FACTS.md and the Book 5 ledgers are the checks.

## How this proofread works
Read each chapter in full from the live file, against the chapters before it, the Book 6 LEDGER.md, the end of Book 5 (ch.36 to 40) and Books 1 to 5 for any noun or simile with no precedent. Fix, push, verify byte for byte, then stamp.

## Stamps

ch.01 READ FIXED VERIFIED (commit 83ac6f6f, 2026-12-23 IST, Zia chat session). Read in full from the live file against Book 5 ch.36 to 40, the Book 6 ledger and Books 1 to 5. Fixed: "like a sign outside an inn" had no precedent (the word "inn" occurs nowhere in Books 1 to 5), now "like a lantern on a hook" (both words are established). Checked and left: three mornings of ache (the counted dawns of April 1, 2 and 3 after the fourth counted dawn of Book 5, and Linnea's count "this morning was the third"); Linnea, Lucan and Fitch begin to ache at the dawn after (ch.3); "Emrys sheltered us every night up to the shaft" (six nights, S1 of March 25 to S6 of March 30, Book 5 ledger); "the wall with forty Granite men on it who had turned their backs" (Book 5 ch.40) and "Tull had raised one for Hesper" (Book 5 ch.39); four packs (Book 5 ch.39); Fitch's two draws, "it's like the end of a jar"; the pebble with five white lines; Lucan's rules six and seven (Book 6 ledger); the knock three and one; "forty" used for the count of dust and for the Gate men only. No dash, digit, month, weekday, "some" or uncontracted speech.

ch.02 READ (2026-12-23 IST, Zia chat session). Read in full; no change. Checked: Isaura vanished when Emrys was five (Books 1 to 5) and reached the Keeper when he was six, eleven years ago; both lines can stand. Band, sixteen draws and the fallen stair agree with ch.3 to 5.

ch.03 READ (2026-12-23 IST, Zia chat session). Read in full; no change. Checked: five people aching; the knock heard first without its end; a hundred and thirty-seven steps; sixteen draws, a wall three.

ch.04 READ (2026-12-24 IST, Zia chat session). Read in full; no change. Checked: ten draws, three for the door, leaves two closings; the slot, the bun, the two breathers and the end of the knock agree with ch.3 and 5.

ch.05 READ FIXED VERIFIED (commit 76463aaf, fix 2026-12-23, stamped 2026-12-24 IST, Zia chat session). Fixed: slab "as long as her arm" now forearm (cradles are tea-tray long); the line at the lintel made clear. Live diff checked: those two lines only.

ch.06 READ FIXED VERIFIED (commit ceba4066, 2026-12-24 IST, Zia chat session). Fixed: "a pale pillar" (the hall has none) now the pale path; "eleven more slabs" now eighty-nine (ninety-one to a wall, two read). Checked and left: the oats sum, five pebble lines, three days of oil.

ch.17 READ FIXED VERIFIED (2026-12-24 IST, Zia chat session, Claude Sonnet 5.6). "Entered what?" now "Enter what?".

ch.18 READ FIXED VERIFIED (2026-12-24 IST, same session). "moustache" now "mustache", as in ch.15 and 16.

ch.19 READ (2026-12-24 IST, same session). No change.

ch.20 READ FIXED VERIFIED (2026-12-24 IST, same session). "moustache" twice; the company list now includes Lucan, Linnea and Ferrow; "six people and two others" now "every one of us"; an unclear "he said" now names the Sergeant.

Limits of the ch.17 to 20 read: this session had added one scene to each chapter, so it is not a fresh read of that text. Checked against ch.16 and the Book 6 ledgers, not against Books 1 to 5 in full. Pushed together, not one stamp per push. Left for elsewhere: "gray" and "grey" are both used in other chapters of the book.

ch.21 READ (2026-12-24 IST, Zia chat session, Claude Sonnet 5.6, the writing session, not a fresh read). New text replacing the withdrawn ch.21. Checker: unapproved-name flags only (Tobin, Table).

ch.22 READ (2026-12-24 IST, Zia chat session, Claude Sonnet 5.6, the writing session, not a fresh read). Replaces the withdrawn ch.22. Checker: unapproved-name flags only (Oh, Treads).

Stamps filed late on 2026-12-25 (Zia chat session). The claim was not pushed before reading. Ch.29 to 34 were not checked against CROSS_BOOK_FACTS.md.

ch.29 READ (commit dbde22c4, 2026-12-25 IST). No change.

ch.30 READ (commit 9526accd, 2026-12-25 IST). No change.

ch.31 READ (commit bba4adec, 2026-12-25 IST). No change.

ch.32 READ (commit 9dfbe6f7, 2026-12-25 IST). No change.

ch.33 READ FIXED VERIFIED (commit b128374a, 2026-12-25 IST). Roll line, Ferrow years, bread count.

ch.34 READ (commit a29a69f1, 2026-12-25 IST). No change.

ch.35 SCANNED (commit fbefda38, 2026-12-25 IST). Written by this session; no fresh read.

ch.36 SCANNED (commit 1e2890b1, 2026-12-25 IST). Written by this session; no fresh read.

ch.37 SCANNED (2026-12-25 IST, Zia chat session, the writing session). Script check only; needs a fresh read.

## Fresh read, 2026-12-25 IST (Zia chat session, back-to-front; claim in LEDGER_16.md)
Checked against earlier Book 6 chapters and, for particular facts, by search of Books 1 to 5. Books 1 to 5 were not reread in full.

ch.07 READ FIXED VERIFIED (commit 9c785e4b). Hook notches now match cradle seventeen and cradle seven; "last link".
ch.08 READ. No change.
ch.09 READ. No change.
ch.10 READ. No change.
ch.11 READ. No change. Left: a remembered line ("It has been one warmth...") has no italics.
ch.12 READ. No change. Left: Lucan's reply about soft ground is split over two paragraphs.
ch.13 READ. No change.
ch.14 READ FIXED VERIFIED (commit bb7c93d8). "five people holding their breath" now six.
ch.15 READ. No change.
ch.16 READ. No change.
ch.23 READ. No change.
ch.24 READ. No change.
ch.25 READ. No change.
ch.26 READ. No change.
ch.27 READ. No change.
ch.28 READ. No change.
ch.35 READ. No change.
ch.36 READ. No change.
ch.37 READ. No change.
ch.38 READ. No change.

## 2026-12-25 night, chat session (Claude Sonnet 5.6): the chapters still without a fresh read
ch.11 READ FIXED (2026-12-25 IST). The Keeper's quoted line is now in italics.
ch.17 READ, ch.18 READ, ch.19 READ (2026-12-25 IST, fresh read by a helper of this session). No change.
ch.20 READ FIXED (2026-12-25 IST). "the girl with the chalk" was Linnea twice over; now "the child" (Sorrel).
ch.21 READ, ch.22 READ (2026-12-25 IST, fresh). No change.
ch.39 READ, ch.40 READ (2026-12-25 IST, fresh). No change.

## Line by line read, ch.1 to 40, 2026-12-25 IST (Zia chat session, Claude Sonnet 5.6)

ch.09, 12 and 16 were revised by another session after or during this read; their revised text is NOT covered by these stamps.

ch.01 READ (2026-12-25 IST). No change.
ch.02 READ (2026-12-25 IST). No change.
ch.03 READ (2026-12-25 IST). No change.
ch.04 READ (2026-12-25 IST). No change.
ch.05 READ (2026-12-25 IST). No change.
ch.06 READ (2026-12-25 IST). No change.
ch.07 READ (2026-12-25 IST). No change.
ch.08 READ (2026-12-25 IST). No change.
ch.09 READ (2026-12-25 IST). No change.
ch.10 READ (2026-12-25 IST). No change.
ch.11 READ FIXED VERIFIED (2026-12-25 IST). "thirtieth tread" after the sixtieth is now "ninetieth"; a remembered line italicised.
ch.12 READ FIXED VERIFIED (2026-12-25 IST). a split speech by Lucan joined.
ch.13 READ (2026-12-25 IST). No change.
ch.14 READ (2026-12-25 IST). No change.
ch.15 READ (2026-12-25 IST). No change.
ch.16 READ (2026-12-25 IST). No change.
ch.17 READ (2026-12-25 IST). No change.
ch.18 READ (2026-12-25 IST). No change.
ch.19 READ (2026-12-25 IST). No change.
ch.20 READ FIXED VERIFIED (2026-12-25 IST). the Anselm passage moved back after Tobin leaves, so Tobin answers the Sergeant directly again (restores the d4cc2273 order). The company-list slip was fixed first by another session ("the child").
ch.21 READ FIXED VERIFIED (2026-12-25 IST). the lifting of Anselm moved to the door, so the Sergeant's hand-in-shirt talk no longer happens while his arms are full.
ch.22 READ (2026-12-25 IST). No change.
ch.23 READ (2026-12-25 IST). No change.
ch.24 READ (2026-12-25 IST). No change.
ch.25 READ (2026-12-25 IST). No change.
ch.26 READ (2026-12-25 IST). No change.
ch.27 READ (2026-12-25 IST). No change.
ch.28 READ (2026-12-25 IST). No change.
ch.29 READ (2026-12-25 IST). No change.
ch.30 READ (2026-12-25 IST). No change.
ch.31 READ (2026-12-25 IST). No change.
ch.32 READ (2026-12-25 IST). No change.
ch.33 READ (2026-12-25 IST). No change.
ch.34 READ FIXED VERIFIED (2026-12-25 IST). "twenty-one names and a mule" is now "twenty names and a mule" (ch.33 counts the mule in the twenty-one).
ch.35 READ (2026-12-25 IST). No change.
ch.36 READ FIXED VERIFIED (2026-12-25 IST). "warden" capitalised.
ch.37 READ (2026-12-25 IST). No change.
ch.38 READ (2026-12-25 IST). No change.
ch.39 READ (2026-12-25 IST). No change.
ch.40 READ FIXED VERIFIED (2026-12-25 IST). "wardens" capitalised.

Checked and left: ch.39 Anselm asks for "fat one last but one" and Fitch goes through earlier (reads as banter); ch.40 "three nights after" (the day count allows it).

Fault read, ch.1 to 6 (2027-01-01 IST, chat with Zia, on Zia's order for six chapters).
ch.01 READ (2027-01-01 IST). No change.
ch.02 READ FIXED (2027-01-01 IST). The Keeper used Lucan's name before hearing it: now "Older than your fathers."
ch.03 READ (2027-01-01 IST). No change.
ch.04 READ (2027-01-01 IST). No change.
ch.05 READ (2027-01-01 IST). No change.
ch.06 READ (2027-01-01 IST). No change.

Fault read, ch.7 to 12 (2027-01-01 IST, chat with Zia, on Zia's order).
ch.03 READ FIXED (2027-01-01 IST). Story gap closed: 'Four dawns, and it starts' set a threat that never comes (Deep Ache has no later stage; Emrys and Sorrel were already on their fourth dawn).
ch.09 READ FIXED (2027-01-01 IST). Sorrel pushed up a scarf that Lucan was holding and only lends her in ch.10; the plate is 'not opened', not 'not touched', since the Keeper lays her hands on it.
ch.07 READ (2027-01-01 IST). No change.
ch.08 READ (2027-01-01 IST). No change.
ch.10 READ (2027-01-01 IST). No change.
ch.11 READ (2027-01-01 IST). No change.
ch.12 READ (2027-01-01 IST). No change.

ch.03 READ FIXED (2027-01-01 IST). Removed the Tull's twenty-two warning, which nothing paid off, and the repeated line.

Fault read, ch.13 to 17 (2027-01-01 IST, chat with Zia, on Zia's order).
ch.13 READ FIXED (2027-01-01 IST). Six loaves made and one broke, so five were rolled.
ch.14 READ FIXED (2027-01-01 IST). Count '508' came before the fifth notch (500); now '408'.
ch.15 READ FIXED (2027-01-01 IST). Lucan was not counting; 'between one number and the next' cut.
ch.16 READ (2027-01-01 IST). No change.
ch.17 READ (2027-01-01 IST). No change.

Fault read, ch.23 to 27 (2027-01-01 IST, second chat with Zia, on Zia's order).
ch.23 READ (2027-01-01 IST). No change.
ch.24 READ (2027-01-01 IST). No change.
ch.25 READ (2027-01-01 IST). No change.
ch.26 READ (2027-01-01 IST). No change.
ch.27 READ FIXED (2027-01-01 IST). The Gaffer had 'two more nights' before any of the three nights had passed; now 'three nights'.

Fault read, ch.28 to 32 (2027-01-01 IST, second chat with Zia, on Zia's order).
ch.28 READ (2027-01-01 IST). No change.
ch.29 READ (2027-01-01 IST). No change. OPEN: they reach the door on the forty-seventh day (ch.28), the stick is heard at once, and in the same visit it is Emrys's birthday, the fiftieth day. No line marks the days between. Needs Zia.
ch.30 READ (2027-01-01 IST). No change.
ch.31 READ FIXED (2027-01-01 IST). The loaf every second night was told by Ferrow (ch.29), not the Keeper.
ch.32 READ FIXED (2027-01-01 IST). Em had 'never' seen the Speaker take off her spectacles, but she did in ch.29.

Fault read, ch.33 to 37 (2027-01-01 IST, second chat with Zia, on Zia's order).
ch.33 READ (2027-01-01 IST). No change.
ch.34 READ FIXED (2027-01-01 IST). Em had not said his name 'three times already that day' (ch.30: answered once); Cindra was 'waiting at a blue shutter', which is the Sergeant's house.
ch.35 READ (2027-01-01 IST). No change.
ch.36 READ FIXED (2027-01-01 IST). The post carries three sheets (ch.24 to 27), not two.
ch.37 READ (2027-01-01 IST). No change.

Fault read, ch.38 to 40 (2027-01-01 IST, second chat with Zia, on Zia's order).
ch.38 READ (2027-01-01 IST). No change.
ch.39 READ (2027-01-01 IST). No change.
ch.40 READ (2027-01-01 IST). No change.
OPEN for Zia: (1) ch.28 to 29, forty-seventh day to birthday (see ch.29 stamp). (2) The cistern irons are taken out (ch.24, still out in ch.28) but ch.35 and ch.37 to 39 climb irons there.

Fault read, ch.18 to 22 (2027-01-01 IST, second chat with Zia, takeover on Zia's order).
ch.18 READ (2027-01-01 IST). No change.
ch.19 READ (2027-01-01 IST). No change.
ch.20 READ (2027-01-01 IST). No change.
ch.21 READ (2027-01-01 IST). No change.
ch.22 READ (2027-01-01 IST). No change.
CLOSED: ch.28 now reaches the post early on the fiftieth day, so ch.29 (birthday) follows. This replaces the forty-seventh day in LEDGER_5.md.
CLOSED, no change: the cistern irons. Tobin took only the top three and part of a fourth (ch.24); the irons below remain.
