# The Unsinking: final read of Books 1 to 4

This file is the place to see how far the final read has got. Where it disagrees with an older "open items" list in a book HANDOFF.md, this file is newer.

PROTOCOL (2026-12-17 IST, Zia: logging matters more than proofreading): read PROOFREAD_MASTER_PLAN.md first, then the live board PROOFREAD_STATUS.md, and use CROSS_BOOK_FACTS.md. Write a CLAIM line before reading, a stamp line after every chapter, and update the board. Claims with no stamp for 12 hours IST are STALE and can be taken over with a TAKEOVER line. Book 4 ch.2 and ch.4 to 8 are claimed 2026-12-17 IST.

✅ Book 4 ch.24 to 40 DONE 2026-12-16 IST (ch.35 to 40 and 27 to 34 read and fixed, see Book 4 PROOFREAD_LOG.md). Do not read Book 4 again. Original claim: Book 4 ch.24 to 40 claimed by Claude (Zia profile), 2026-12-15 evening IST. A previous session read ch.25 to 34 in a container that was lost; none of its edits were pushed (Book 4 chapters last pushed 2026-12-14 05:37 IST), so every chapter is being re-read from the live file. Per-chapter log: novels/the-unsinking-book-4/PROOFREAD_LOG.md. After Book 4: Book 2, then Book 3.

🔒 Book 1 ch.1 to 19 (full re-read, because the earlier read of them was never logged) and the Book 1 cross-check against Books 2 to 4 claimed by a second Claude (Zia profile) session, 2026-12-15. Log: novels/the-unsinking-book-1/PROOFREAD_LOG.md. Do not start these in another session. Book 1 ch.20 to 40 is done, do not read it again.

🔒 Book 2 ch.1 to 40 (full read) claimed by a third Claude (Zia profile) session, 2026-12-15. Per-chapter log: novels/the-unsinking-book-2/PROOFREAD_LOG.md. Book 3 stays unclaimed.

🔒 Book 3 ch.1 to 40 (full read) claimed 2026-12-16 IST by the same Zia-profile session that finished Book 4. Log: novels/the-unsinking-book-3/PROOFREAD_LOG.md.

## Standing rules for every profile (Zia, 2026-12-15)
1. Always check live status (repo, logs, files) before acting or reporting. Never trust memory.
2. Do not wait for Zia's input unless it is absolutely critical. Make story calls inside canon and genre, keep it interesting, record them.
3. Every profile records every change in the ledger and proofread log as it goes (file, what changed, what is done, what is left), so the next profile does not repeat the task.
4. FREE HAND (Zia, 2026-12-15, written into START_HERE.md as Rule 0g): fix anything, in any book, without asking. Frozen files and CANON_GUARD story rules still stand.

## Progress (2026-12-15, checked live in the second session of the day)
- Book 1 ch.1 to 19: read by another session (reported by Zia; that session logged nothing). Its one finding, the Flint Band color, is fixed. Being re-read now (claim above).
- Book 1 ch.20 to 40: read in full. All the fixes prepared earlier are now LIVE: ch26, 27, 31, 35, 37, 39 (commits on 2026-12-15 10:5x IST), and ch33 and ch34 (this session: commits 3c90369 and 781e319). Ch33: the first crate's box "had gone over the edge after it" (it no longer "still hung under the shelf"), and "six draws", "Linnea said six" and "Five." no longer print Fitch's Reserve. Ch34: "a Loam boy's six" and "spent his six" now read "Reserve" and "all of it". A second session also read ch.23 to 40 on the same day against the same commit and found the same problems; its three pushes (ch26, ch28, ch29, listed under Fixed) are live and compatible with the above.
- Book 4 ch.14 to 16: checked live against the repo. They are the chapters written on 2026-12-13, with the contraction pass applied and Sorrel's gaps now five, five, three (days one, six, eleven, fourteen). Ledger already covers them. No change needed.
- Book 4 ch.17 to 23: read in full in order, fixed and stamped (commits 4667fa8 to 1e56646). Do not read them again.
- CANON_LOCK (series): the Reserve line now matches the page. Books 2 and 3 have characters count draws throughout ("three draws", "I have five more"), so the rule is: the narrator never prints a Terrace's daily total or a stat block, but a character may count draws in dialogue. Do not strip those counts out of finished books (commit 8070e36).
- NEXT: see PROOFREAD_STATUS.md. As of 2026-12-17 IST Book 4 is done except ch.2 and ch.4 to 8 (claimed); the Book 1 ch.1 to 19, Book 2 and Book 3 claims are stale.

## Found and not yet fixed
- Book 3 ch.23 (1,866 words) and ch.24 (1,715 words), Book 4 ch.32, 33, 34 (1,843, 1,861, 1,758 words) are under the 2,300 floor. Charter: never pad to a number. Add a real sub-beat only if the read shows the chapter is thin.
- Book 1 is also under 2,300 by wc in ch03, 04, 05, 06, 07, 11, 15, 17, 19, 20, 25, 35, 39, 40 (lowest ch03, 2,229, wc includes the heading line). Same rule: not padded, a decision logged in the Book 1 PROOFREAD_LOG.
- "something" hedges: about 48 hits across the four books, nearly all ordinary uses. Zia's rule: do not hunt filler words for their own sake. Only fix one if a chapter read shows it standing in for a named feeling (for example Book 1 ch.05 line 53, Book 3 ch.05 line 89).

## Fixed
- B1 ch06: "the bell rang for noon" (a bell used as an hour) now "with the sun standing over the yard" (commit 3177639).
- B1 ch26: the baker's payment is "Sixteen coppers, and a bun" (he counts fifteen, then a sixteenth) (commit f649899).
- B1 ch28: the third lamp is unlit in the wind, so the flame that leans is the second lamp's and the narrator stands "beside" the third lamp, not in its light (commit f767c8a).
- B1 ch29: the physician's Crush line now matches CANON_LOCK: "Three days of ache, and a second one this moon would lock her Terrace for a season" (was "no Bearing for a moon") (commit f767c8a).
- B1 ch10: Ferrow's Flint Band "black and glassy" to "pale and glassy" (matches ch5) (commit 949c057).
- B1 ch19, 20, 21: sitting count. Ch.1 to 5 give three failures before the audit, so the ch.20 sitting is the fourth (commits 939c46d, 357f483).
- B1 ch20: Anselm's "child on the ledge path" line was said "the morning before" (ch.19), not "that morning".
- B1 ch38: "can't be argued with by the man who wrote it" now "can't be argued with face to face" (the Speaker is a woman, and the old line did not make sense) (commit 33ae32e).
- B4 ch17: Sorrel's gaps five, five, three (ch.16 says five, five, three); Linnea "You're right" (was a garbled "It's on the right").
- B4 ch18: headcount 102 present of 103, four with the Warden (ch.17 and 18 both say 103).
- B4 ch19, 20, 22: unclear "it", "He" and "She" fixed (the question over the wall; the man with the pen; Cindra named).
- B4 ch20: Lucan holds the candle at the frame (he had taken it from Thale).
- B4 ch23: rope was untied in the pipe, so Sorrel catches his ankle, not the scarf; no "no one on the end of the rope".
- B4 CANON_LOCK style line: formal speakers now contract (matches the approved all-speakers pass).

## Older open items, checked against the live chapters
- B3 Rib cuts: resolved on the page. Ch.22 explains the greased plugs that make cut Ribs ring true.
- B3 Linnea's knee: ch.15 says "since the collapse". No change.
- B3 ch.27 gift: ch.27 calls back to the stick ("You have the stick"). No change.
- B3 ch.6 iron "up the Stair": left as is. The beat map says "down", but the iron is cut below and carried up.
- B3 HANDOFF "24 chapters" and missing BEAT_MAP_31_40: out of date. All 40 chapters and that beat map exist.
- B2 item 7 (Fitch holds a rope with Loam, ch.31): fits Bearing. Closed.
- B2 item 8 (intensity levels for ch.32 to 40): planning note for a finished book, and beat maps are locked. Closed.
- B2 item 9 ("didn't look at me"): 13 uses across the chapter files now, at most two in a chapter. Closed.
- Month and weekday names: none in any chapter (counted this session on all four books). Month names in beat maps and ledgers are allowed by CALENDAR.md.
- Em dashes: none in any chapter of the four books. Digits in body text: none (counted).
- B2 review lists B and D: their text is not in the repo, so they cannot be checked from it.
