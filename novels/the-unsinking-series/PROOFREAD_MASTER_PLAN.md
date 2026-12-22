# The Unsinking: proofread master plan (all four books)

Written 2026-12-17 IST. Zia's order: logging matters more than proofreading, so that no session repeats finished work. This file is the protocol. The live board is PROOFREAD_STATUS.md. The shared facts are in CROSS_BOOK_FACTS.md. FINAL_READ.md stays the series diary.

## Claim rule: every profile, no exceptions (Zia, 2026-12-17)
1. Before reading or scanning anything, push a CLAIM line to PROOFREAD_STATUS.md: profile, book, chapters, kind of check, IST time.
2. After each chapter, push a stamp to that book's PROOFREAD_LOG.md, even when nothing needed fixing.
3. Say what was actually done: READ (read in full), SCANNED (script only) or FACTS (checked against CROSS_BOOK_FACTS.md). A scan never counts as a read.
4. Before ending or pausing, update the board: what is DONE, and release any claim not finished. Unstamped work counts as not done.

## Rule 1: check live, then log, then work
1. Fresh clone, never memory: `git clone https://github.com/aliwaziri10/Voxel.git`, then `git log --since=<yesterday> --format='%cI %s'` and read PROOFREAD_STATUS.md, FINAL_READ.md and the book's PROOFREAD_LOG.md.
2. Write a CLAIM line in PROOFREAD_STATUS.md (book, chapters, session, time in IST) and push it BEFORE reading a chapter.
3. After each chapter, in the same turn as the fix: push the fix, check the pushed text matches the local copy, and add one stamp line to the book's PROOFREAD_LOG.md.
4. A chapter is DONE only when all four are true: read in full from the live file; every change pushed and verified; stamp in the book log; facts checked against CROSS_BOOK_FACTS.md. Never stamp a chapter that was not read.
5. At the end of a session update PROOFREAD_STATUS.md and the Progress section of FINAL_READ.md.

## Stamp line format (one per chapter, in the book's PROOFREAD_LOG.md)
`ch.NN READ [FIXED] [VERIFIED] (commit abc1234, date IST). What changed. Checked and left: what was looked at and kept.`

## Rule 2: stale claims
A claim with no stamp for 12 hours (IST) is STALE. Any session may take it over by pushing a TAKEOVER line in PROOFREAD_STATUS.md first (who, when, what the old claim had logged). Take over only the chapters with no stamp. Do not undo a stamped chapter.

## Rule 4: claim size, stamp per chapter, no repeats (Zia, 2026-12-22)
Why: two claims of "Book 5 ch.1 to 40, full read" (2026-12-21 11:45 IST and 2026-12-22 10:00 IST) logged no stamp, so the second session started the same read again. A claim that big is never finished in one session.
1. A claim covers at most five chapters of one book. A larger claim counts only for its first five chapters that have no stamp; every other chapter in it is OPEN for any session.
2. Stamp each chapter in its own push the moment it is read: read, fix, push, verify, stamp, then the next chapter. Never keep stamps for the end of a batch.
3. Before claiming or reading a chapter, grep the book's PROOFREAD_LOG.md for "ch.NN" and read the board for a live claim (under 12 hours). A chapter with a stamp is never read again. A chapter inside another session's live claim is never claimed.
4. Take the first OPEN batch of five in order. If another session is working at the front of the book, take the first OPEN batch from the back. Two sessions never work the same batch.
5. A session that cannot finish its batch releases the unstamped chapters on the board before it ends.

## Rule 3: what a read checks
For each chapter: unclear he/she/it, numbers that disagree with the neighbouring chapters, who is where, who holds what, days and counts, names, Gift and Reserve rules, and the style bans in WRITER_RULES.md. Anything that sets a fact goes into CROSS_BOOK_FACTS.md with the chapter number. Do not pad short chapters; do not hunt filler words for their own sake.

## Phases
- Phase A, logging set-up (done 2026-12-17): this plan, the status board, the facts sheet, a claim pointer in FINAL_READ.md.
- Phase B, finish Book 4: ch.2 and ch.4 to 8 have no proofread stamp. Read them in order, then check ch.1 to 16 against the facts set in ch.17 to 40.
- Phase C, the claimed reads, in this order once their claims are stale or finished: Book 1 ch.1 to 19; Book 3 ch.1 to 40; Book 2 ch.1 to 40 (Book 2 has no PROOFREAD_LOG.md yet; create it with the header used in Book 3).
- Phase D, cross-book check. Build the facts sheet from the logs and ledgers, then grep each fact over a fresh clone of all 160 chapters. Log each result in CROSS_BOOK_FACTS.md as MATCHES (books and chapters) or CLASH (what, where, what was changed).
- Phase E, sign-off: every chapter DONE on the board, every fact MATCHES or fixed, mechanical scan repeated (em dashes, digits, month and weekday names, bells as hours, "particular"), FINAL_READ.md marked complete.

## Mechanical scans (already done 2026-12-14 and 2026-12-15, repeat only in Phase E)
Em dashes 0, digits in body 0, month or weekday names 0, bells as hours 0, in all four books. Contractions: all speakers contract; italic notes, logs, letters, hall notices, the knock phrase and word-count paragraphs stay formal (Book 4 CANON_LOCK).
