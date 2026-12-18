# Handoff: The Unsinking, Book 4 (The Speaker's Silence)

**Current state (2026-12-18 IST):** the final read of all four books is COMPLETE and the KDP interior PDF of this book is BUILT (run `python3 -I tools/build_manuscript.py` from this folder; the PDF goes to build/ and is not stored in the repo). The live board (novels/the-unsinking-series/PROOFREAD_STATUS.md) and FINAL_READ.md are newer than everything below; where this file lists a proofread, a read or a KDP front-matter task as open, it is out of date. What is left is human: cover, blurb and KDP metadata, the AI-disclosure wording, author page, trademark, handles, and Zia's open decisions.

Read first: ../EDITORIAL_CHARTER.md, ../PACE_AND_VOICE_METHOD.md, ../the-unsinking-series/CANON_GUARD.md, ../the-unsinking-series/WRITER_RULES.md, then CANON_LOCK.md, BEAT_MAP.md, LEDGER.md and LEDGER_PART2.md in this folder. Verify every claim here against the live files before trusting it (LIVE_STATE.md first). Re-verify against live data; do not trust this doc at face value.

## State (2026-12-14, verified live from a fresh clone after the all-books run)
- 2026-12-14 batch 1 done (all four books): second contraction pass (I've ever, who's, What's, narration in word-count paragraphs); quoted and formal lines kept. Next: full read for clarity, Book 4 ch.35 to 40 (Zia), ch.17 to 23 done, ch.29 to 34 still to read.
- 2026-12-14 (verified live, commit c6461a5): natural-contraction pass run on Books 1 to 4, all speakers. All changes were read with nearby context; chapters match the tested copy. Italics, quoted Book wording, hall notices, the knock phrase and counted-word lines stay formal. Older notes saying formal speakers or Book 3 do not contract are superseded. Not a full line-by-line read of the books.
- All 40 chapters drafted and pushed. Book total about 94,000 words. Arc One complete (chapter 40 leaves one door open, Below).
- All-books run (commit 9d169df6, script `scripts/proofread_unsinking.py`, workflow `.github/workflows/proofread-unsinking.yml`, report `novels/the-unsinking-series/PROOFREAD_ALL_REPORT.md`): contractions now 87 to 100 per 10,000 words in all four books (before: B1 15, B2 0.1, B3 0, B4 95); narration "very" capped near five per chapter (now 15 to 20 per 10,000, before 19 to 30).
- Book 4 repairs confirmed live: ch.38 "*Did not.*" restored (the text says "two words more"); ch.35, 38, 40 knock phrase back to "it is I"; ch.8, 31, 38, 39 Ferrow notes and log formal again; ch.25 "words in it's" fixed; ch.36 "three words more carefully" (was "two"); ch.37 "the next five words" (was "four").
- Checked: no clash for any name in the four books against the rest of the repo (Obbe clear; Barley is the grain). No em dashes, digits, month or weekday names, or "particular" in any of the four books. Book 1 bells-as-hours are already gone.
- This was a mechanical and targeted check, NOT a full line-by-line read of all four books.
- 2026-12-14 read pass, Book 4 chapters 17 to 23, STAMPED (read in full, in order, against ch.16 and CANON_LOCK). Fixed in the files: ch.17 Sorrel's gaps now five, five, three (matches ch.16) and Linnea says "You're right" to Lowell's sum (was a garbled "It's on the right"); ch.18 headcount now 102 present of 103, four with the Warden (ch.17 and 18 both say 103); ch.19 "I passed the question over the wall" (the "it" had no clear referent); ch.20 "The man with the pen" replaces a loose "He", and Lucan, not Thale, holds the candle at the frame; ch.22 Fitch says "Cindra has put out the fire" (the "She" had no antecedent); ch.23 Thale untied the rope in the pipe, so Sorrel catches his ankle (not the scarf, which stayed with Anselm), "no rope" replaces "no one on the end of the rope", and the apple is no longer "hers" before Cindra appears. Ch.21 read, no change needed. Chapter 22 "the quarter of yourself" and ch.23 "the quarter of me" are the intended echo of the quarter rule; leave them.
- Slip logged for honesty: one push in this pass briefly replaced ch.19 with a placeholder (commit 4667fa8); restored in 6460b6f and verified identical to the intended text.
- CANON_LOCK style line updated to match the approved all-speakers contraction pass (it still said formal speakers do not contract).


## To do, in order
1. Zia: read chapters 35 to 40 (the ending) and say yes or change. The Speaker is not named on the page; BOOK_ARCS.md calls her Lady Harrowgate.
2. Full human-style read: Book 4 chapters 29 to 34 for he/she/it clarity and continuity (chapters 17 to 23 are done and stamped); check chapters 29 and 31 quote the paper the same way as chapter 25. Chapter 24 (about 2,080 words) is accepted; do not lengthen.
3. Zia decisions still open: Book 3 Rib-cut disagreements and the ch.6 "up/down" flag (Book 3 HANDOFF); Book 2 list B and list D (Book 2 HANDOFF).
4. Arc One gate (SERIES_BIBLE.md): decide Book 1 first, Book 5, or both. Do not write Book 5 before Zia confirms.
5. KDP front matter for Books 3 and 4 (publisher name "Voxel Publications"); not started.

## Do not
- Reveal anything about the Floor or the buried truth beyond chapters 28, 35 and 36. Big reveals stay in Books 6 to 8.
- Name the Speaker, the Slate boy, the girl with the plait or the young Warden without an audit over a full clone of the repo.
- Contract inside italic notes, logs or letters, or in a paragraph that counts words.
