# The Unsinking: final read of Books 1 to 4

## STATUS: FINAL READ COMPLETE, ALL FOUR KDP INTERIORS BUILT (Phase E sign-off 2026-12-18 IST, manuscript builds 2026-12-18 IST, Zia chat session)
All 160 chapters are stamped READ in their book's log (Book 1 PROOFREAD_LOG.md; Book 2 PROOFREAD_LOG.md; Book 3 PROOFREAD_LOG.md; Book 4 LEDGER.md for ch.1, 3, 9 to 23 and Book 4 PROOFREAD_LOG.md for ch.2, 4 to 8, 24 to 40). Phase D is done: every row of CROSS_BOOK_FACTS.md is MATCHES or a fixed CLASH. The Phase E mechanical scans were repeated over all four books at commit f317066: em dashes 0, digits in body 0, month or weekday names 0, "particular" 0, bells as hours 0. Do not re-read any book. A further edit to any chapter needs a new log line first, and the KDP PDF of that book must be rebuilt after it.
Phase D found two clashes and fixed them (both in Book 4 ch.29, commits 131e055 and fdd7285): the signed leaf was kept in the sixth pocket, which is sewn shut, and Dross's healed arm was called "broken". One earlier edit by the Phase D session (Book 4 ch.25, "children" to "people", commit 28ac94d) is now stamped in the Book 4 log.
Phase F (manuscript builds, 2026-12-18 IST): the KDP paperback interior PDFs for Books 2, 3 and 4 are built and checked (see Manuscript builds, below). Book 1 was built earlier. No chapter file was changed by the builds.
Still open, and not editorial: Zia's decisions and the KDP human gates (see Where to go next, below). Judgment calls left on purpose, not errors: the 33 uncontracted forms (listed in CROSS_BOOK_FACTS.md with a verdict on each; nothing changed, Zia's rule is not to over-correct), the Book 2 "east wall" sun note (the Well's shaft has an east wall that is read as the wall facing east; ch.34 has the sun clearing it and ch.35 to 40 describe the sun on it later in the day; consistent, left), and the short chapters (not padded, per the charter).

This file is the place to see how far the final read has got. Where it disagrees with an older "open items" list in a book HANDOFF.md, this file is newer.

PROTOCOL (2026-12-17 IST, Zia: logging matters more than proofreading): read PROOFREAD_MASTER_PLAN.md first, then the live board PROOFREAD_STATUS.md, and use CROSS_BOOK_FACTS.md. Write a CLAIM line before reading, a stamp line after every chapter, and update the board. Claims with no stamp for 12 hours IST are STALE and can be taken over with a TAKEOVER line.

✅ Book 4 ch.24 to 40 DONE 2026-12-16 IST (ch.35 to 40 and 27 to 34 read and fixed, see Book 4 PROOFREAD_LOG.md). Do not read Book 4 again. Original claim: Book 4 ch.24 to 40 claimed by Claude (Zia profile), 2026-12-15 evening IST. A previous session read ch.25 to 34 in a container that was lost; none of its edits were pushed (Book 4 chapters last pushed 2026-12-14 05:37 IST), so every chapter was re-read from the live file. Per-chapter log: novels/the-unsinking-book-4/PROOFREAD_LOG.md.

✅ Book 1 ch.1 to 19 and the Book 1 cross-check DONE 2026-12-17 IST. Log: novels/the-unsinking-book-1/PROOFREAD_LOG.md. Book 1 ch.20 to 40 was done earlier. Do not read Book 1 again.

✅ Book 2 ch.1 to 40 DONE 2026-12-17 IST (ch.40 stamped in commit b5964d3). Per-chapter log: novels/the-unsinking-book-2/PROOFREAD_LOG.md.

✅ Book 3 ch.1 to 40 DONE 2026-12-17 IST. Log: novels/the-unsinking-book-3/PROOFREAD_LOG.md.

✅ KDP interiors for Books 2, 3 and 4 DONE 2026-12-18 IST (Phase F, see Manuscript builds).

## Manuscript builds (Phase F, 2026-12-18 IST, checked on a fresh clone of main)
Each PDF is 6 x 9 in, built straight from the chapter files by the one builder in novels/the-unsinking-book-1/tools/build_manuscript.py. Books 2, 3 and 4 each have a tools/build_manuscript.py wrapper (it loads the Book 1 builder and points it at that book's folder) and a book_config.json. Pen name Garrett Ridley, publisher Voxel Publications, copyright year 2026, no "A Novel" and no subtitle.

| Book | Title | Chapters | Words (body paragraphs) | PDF pages | Front matter | Chapter One |
|---|---|---|---|---|---|---|
| 2 | The Winding House | 40 | 94,519 | 256 | 6 | PDF page 7 |
| 3 | The Thin Place | 40 | 97,944 | 270 | 6 | PDF page 7 |
| 4 | The Speaker's Silence | 40 | 92,271 | 254 | 6 | PDF page 7 |

Checks run by the builder on every build: all pages 432 x 648 pt, all fonts embedded, even page count, Chapter One on a right-hand page, every chapter opens on a right-hand page (blank pages are added where needed, none carry a header or number). The front pages of Book 4 were rendered and looked at: half-title with the title only, blank page, title page with the author and Voxel Publications at the bottom, copyright block at the bottom left, Contents with page numbers, Chapter One with no header and a number at the bottom centre, running heads on the pages after it. Books 2 and 3 use the same code and passed the same automated checks; their rendered pages were not viewed.

To rebuild a book after any chapter edit (needs reportlab and pypdf; pyphen is optional and gives hyphenation; Liberation Serif fonts):
```
cd novels/the-unsinking-book-N
python3 -I tools/build_manuscript.py
```
The PDF goes to build/ inside that book's folder and is not stored in the repo. Book 4's title is set on two lines ("The Speaker's" / "Silence"); Books 2 and 3 are one line each.

## Where to go next (2026-12-18 IST)
1. KDP interior manuscripts: done for all four books (see Manuscript builds). If any chapter changes, log it first, then rebuild that book's PDF.
2. Human gates, all four books (see Book 1 HANDOFF.md): cover (4 prompts, author name big and bold at the top, per KDP_MANUSCRIPT_STANDARDS.md), back-cover blurb and KDP metadata, the AI-assistance disclosure wording, the author page, trademark, domain and social handles for Garrett Ridley.
3. Zia's open items (series STATUS.md): confirm the Book 4 ending (ch.35 to 40) and the eight added decisions in Book 4 LEDGER_PART2.md; the Arc One gate; Kindle Unlimited or wide.
4. The series STATUS.md is dated 2026-12-13 and out of date; this file and the board win.

## Standing rules for every profile (Zia, 2026-12-15, with 2026-12-18 additions)
1. Always check live status (repo, logs, files) before acting or reporting. Never trust memory.
2. Do not wait for Zia's input unless it is absolutely critical. Make story calls inside canon and genre, keep it interesting, record them.
3. Every profile records every change in the ledger and proofread log as it goes (file, what changed, what is done, what is left), so the next profile does not repeat the task.
4. FREE HAND (Zia, 2026-12-15, written into START_HERE.md as Rule 0g): fix anything, in any book, without asking. Frozen files and CANON_GUARD story rules still stand.
5. Do not over-correct (Zia, 2026-12-18): change only what a reader would notice as a slip. Leave voice, rhythm and formal-versus-contracted choices that a reader would not mark.

## Progress (2026-12-18, checked live, fresh clone at f317066)
- Phase D: every SET row of CROSS_BOOK_FACTS.md grepped over all four books; results and chapter numbers are in that file. Two clashes fixed (Book 4 ch.29, twice).
- Phase E: mechanical scans repeated (above). Contraction scan: 33 uncontracted forms (Book 1 has 10, Book 2 has 6, Book 3 has 5, Book 4 has 12), each read in context; formal speakers, notes and emphasis are allowed; five lines of a flat, precise voice were judged and left. Nothing changed.
- Loose ends from the 2026-12-17 check, all closed: the Book 4 ch.25 "people" edit is stamped; the Book 4 log's "Still to read" section is replaced with the live stamp map; the facts row that put the sixth stone in ch.38 now says ch.37; the east-wall sun note is decided (left); the series STATUS.md is flagged as out of date.
- Phase F: the Book 2, 3 and 4 builders, configs and PDFs, described above.

## Progress (2026-12-15, checked live in the second session of the day)
- Book 1 ch.1 to 19: read by another session (reported by Zia; that session logged nothing). Its one finding, the Flint Band color, is fixed. Re-read and stamped 2026-12-17.
- Book 1 ch.20 to 40: read in full. All the fixes prepared earlier are now LIVE: ch26, 27, 31, 35, 37, 39 (commits on 2026-12-15 10:5x IST), and ch33 and ch34 (this session: commits 3c90369 and 781e319). Ch33: the first crate's box "had gone over the edge after it" (it no longer "still hung under the shelf"), and "six draws", "Linnea said six" and "Five." no longer print Fitch's Reserve. Ch34: "a Loam boy's six" and "spent his six" now read "Reserve" and "all of it". A second session also read ch.23 to 40 on the same day against the same commit and found the same problems; its three pushes (ch26, ch28, ch29, listed under Fixed) are live and compatible with the above.
- Book 4 ch.14 to 16: checked live against the repo. They are the chapters written on 2026-12-13, with the contraction pass applied and Sorrel's gaps now five, five, three (days one, six, eleven, fourteen). Ledger already covers them. No change needed.
- Book 4 ch.17 to 23: read in full in order, fixed and stamped (commits 4667fa8 to 1e56646). Do not read them again.
- CANON_LOCK (series): the Reserve line now matches the page. Books 2 and 3 have characters count draws throughout ("three draws", "I have five more"), so the rule is: the narrator never prints a Terrace's daily total or a stat block, but a character may count draws in dialogue. Do not strip those counts out of finished books (commit 8070e36).

## Found and not yet fixed
- Book 3 ch.23 (1,866 words) and ch.24 (1,715 words), Book 4 ch.32, 33, 34 (1,843, 1,861, 1,758 words) are under the 2,300 floor. Charter: never pad to a number. Add a real sub-beat only if the read shows the chapter is thin. (Decision 2026-12-18: left, as the charter says.)
- Book 1 is also under 2,300 by wc in ch03, 04, 05, 06, 07, 11, 15, 17, 19, 20, 25, 35, 39, 40 (lowest ch03, 2,229, wc includes the heading line). Same rule: not padded, a decision logged in the Book 1 PROOFREAD_LOG.
- "something" hedges: about 48 hits across the four books, nearly all ordinary uses. Zia's rule: do not hunt filler words for their own sake. Only fix one if a chapter read shows it standing in for a named feeling (for example Book 1 ch.05 line 53, Book 3 ch.05 line 89).

## Fixed
- B4 ch29 (2026-12-18, Phase D): the signed leaf "inside my shirt" (the sixth pocket is sewn shut around the pale stone; commit 131e055); Dross's "mended arm" (healed by autumn; commit fdd7285).
- B4 ch25 (2026-12-17, Phase D): "more than a hundred and forty people" (the 103 in the House are mixed ages; commit 28ac94d).
- B4 ch35: "for eleven years" to "all that year" (the cord; commit d397de4).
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
- Month and weekday names: none in any chapter (counted again 2026-12-18 on all four books). Month names in beat maps and ledgers are allowed by CALENDAR.md.
- Em dashes: none in any chapter of the four books. Digits in body text: none (counted).
- B2 review lists B and D: their text is not in the repo, so they cannot be checked from it.
