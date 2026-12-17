# The Unsinking: proofread status board

One place to see every chapter. Update it with every stamp. Protocol: PROOFREAD_MASTER_PLAN.md. States: DONE (read, fixed, logged), OPEN (nobody has logged a read), CLAIMED (a session says it is working), STALE (claim with no stamp for 12 hours IST).

Board written 2026-12-17 IST from a fresh clone (HEAD 87a1fe7).

| Book | Chapters | State | Logged in | Last activity |
|---|---|---|---|---|
| 1 | 20 to 40 | DONE | PROOFREAD_LOG.md, FINAL_READ.md | 2026-12-15 |
| 1 | 1 to 19 | DONE (ch.1 to 18 read 2026-12-17; ch.19 read 2026-12-15; ch.14 fixed) | PROOFREAD_LOG.md (stamps per chapter) | 2026-12-17 |
| 1 | cross-check against Books 2 to 4 | DONE (10 facts: 9 MATCHES, 1 CLASH fixed in B4 ch.35) | CROSS_BOOK_FACTS.md | 2026-12-17 |
| 1 | KDP interior manuscript (6 x 9 PDF) | DONE 2026-12-17: 262 pages, built by novels/the-unsinking-book-1/tools/build_manuscript.py (commit d184fad); cover, blurb, KDP metadata, AI-disclosure wording and author-page checks are still open (see Book 1 HANDOFF.md) | Book 1 HANDOFF.md, PROOFREAD_LOG.md | 2026-12-17 |
| 2 | 1 to 27 | DONE (read) | PROOFREAD_LOG.md | 2026-12-17 |
| 2 | 28 to 37 | DONE (read) | PROOFREAD_LOG.md | 2026-12-17 |
| 2 | 38 to 40 | DONE (read; ch.39 and ch.40 fixed; ch.40 stamped in commit b5964d3) | PROOFREAD_LOG.md | 2026-12-17 |
| 3 | 1 to 40 | DONE (read) | PROOFREAD_LOG.md | 2026-12-17 |
| 4 | 1, 3, 9 to 16 | DONE (line-by-line read, before the facts sheet existed) | LEDGER.md stamps | 2026-12-13 |
| 4 | 17 to 23 | DONE | LEDGER.md, HANDOFF.md, FINAL_READ.md | 2026-12-15 |
| 4 | 24 to 40 | DONE | PROOFREAD_LOG.md, FINAL_READ.md | 2026-12-16 |
| 4 | 2, 4 to 8 | DONE | PROOFREAD_LOG.md | 2026-12-17 |
| 2 to 4 | Facts still marked SET in CROSS_BOOK_FACTS.md (Phase D, the Book 2 to 4 rows) | CLAIMED 2026-12-17 14:20 IST (Zia chat session, the Book 1 cross-check session), grep-only, no chapter reads | CROSS_BOOK_FACTS.md | 2026-12-17 |

Mechanical scans of all four books (em dashes, digits, month names, bells as hours, contraction pass): DONE 2026-12-14 and 2026-12-15 (PROOFREAD_ALL_REPORT.md, FINAL_READ.md).

## Claim and takeover lines (newest first)
- 2026-12-17 IST: DONE and RELEASED (Zia chat session, Zia's order: "check everything latest, proof log, and continue") Book 2 ch.38 to 40. Ch.38 and ch.39 were stamped by the 18:45 IST takeover. Ch.40 had its fix pushed (commit 35b34e5) but no stamp; this session re-read the live ch.40 in full, confirmed the fix, and stamped it (commit b5964d3). Book 2 ch.1 to 40 are all stamped READ. The proofreading of Book 2 is closed. Book 2 items left OPEN in the log, none are clashes: the "east wall" sun note (ch.22, 35, 36, 37, 40, left consistent) and the CROSS_BOOK_FACTS row that says the sixth stone is set in ch.38 (it is ch.37; the Phase D claimant should correct the row). Next unclaimed work: Phase D (claimed above, grep-only), then the Phase E sign-off.
- 2026-12-17 18:45 IST: TAKEOVER and CLAIM (Zia chat session, the one that earlier read Book 4 ch.24 to 26 on 2026-12-15; Zia's direct order today: "Book 2, you can continue") Book 2 ch.38 to 40, full read. The 13:55 IST claim had stamps through ch.37 and none after (about 5 hours, under the 12-hour rule, so this rests on Zia's order). Before every stamp I re-read the live Book 2 PROOFREAD_LOG.md and skip any chapter another session has stamped. Does not touch the Phase D grep-only claim below.
- 2026-12-17 14:20 IST: CLAIM (Zia chat session, the one that did the Book 1 cross-check) Phase D: turn every row still marked SET in CROSS_BOOK_FACTS.md (Book 2 to 4 facts: House headcount, ages, Anselm's Gift, Dross and Brindle tiers, the long-breath days, ch.20 and ch.25 days, the birthday and term end, Book 3 day numbers, the survey, the belt, the Speaker's paper, the Slate wall and pipe, Reserve rule, Crush rule, sealed-rock quarter, style rules) into MATCHES or CLASH by grepping all four books. Clashes are fixed in the chapter, pushed, and stamped in that book's PROOFREAD_LOG.md. Does not touch Book 2 ch.28 to 40; any clash found there is logged here for the claimant.
- 2026-12-17 13:55 IST: TAKEOVER and CLAIM (Zia chat session, a new one, on Zia's direct order "continue with the second one") Book 2 ch.28 to 40, full read. The 12:00 IST claim had stamps through ch.27 and nothing after 12:03 IST. Under 12 hours, so this rests on Zia's order; before every stamp I re-read the live PROOFREAD_LOG.md and skip any chapter another session has stamped. Book 1 is closed (manuscript ready, per Zia).
- 2026-12-17 IST: DONE and RELEASED (Zia chat session, the one that fixed Book 1 ch.06, 26, 28 and 29) the Book 1 KDP interior manuscript: tools/build_manuscript.py and book_config.json pushed in the Book 1 folder (commits d184fad and ebb30c7). The PDF was built from the live chapter files at commit b8df6c9, checked (262 pages, 6 x 9 in, fonts embedded, Chapter One on page 1 on a right-hand page, Contents page numbers match the chapter starts, every paragraph of the 40 chapters found in the PDF text, no straight quotes left) and looked at page by page, then delivered to Zia as a file. No chapter text was changed by the build. Book 1 HANDOFF.md was rewritten to the live state. Next unclaimed Book 1 work: cover prompts, back-cover blurb and KDP metadata, the AI-disclosure wording, the author-page checks (all listed in Book 1 HANDOFF.md). Rebuild the PDF after any chapter edit.
- 2026-12-17 IST: CLAIM (Zia chat session, the one that fixed Book 1 ch.06, 26, 28 and 29) Book 1 KDP manuscript build: front matter and chapters built from the live chapter files, checked against the KDP standard, delivered as PDF. Does not touch any chapter text. Also SIGN-OFF of the Book 1 proofread: Book 1 ch.1 to 40 and the cross-check are all stamped DONE above; the fixes of this session (ch.06 bell, ch.26 coppers, ch.28 third lamp, ch.29 Crush rule) are live and logged in the Book 1 PROOFREAD_LOG.md and FINAL_READ.md. Book 1 is closed for proofreading; any further Book 1 edit needs a new log line.
- 2026-12-17 12:50 IST: DONE (Zia chat session, the one that took over Book 1) the Book 1 cross-check: ten facts grepped over a fresh clone of all four books, results in CROSS_BOOK_FACTS.md. One clash, fixed: Book 4 ch.35 said the cord had lain against Emrys's skin "for eleven years" (now "all that year", commit d397de4; stamped in the Book 4 PROOFREAD_LOG.md). The claim is released. Next unclaimed work: turning the remaining SET rows in CROSS_BOOK_FACTS.md (Book 2 to 4 facts) into MATCHES or CLASH, then the Phase E sign-off. Book 2 ch.28 to 40 stays with its claimant.
- 2026-12-17 12:40 IST: DONE (Zia chat session, the one that took over Book 1) Book 1 ch.1 to 19: stamped per chapter in the Book 1 PROOFREAD_LOG.md (ch.14 fixed, commit 0df70e7). TAKEOVER and CLAIM the Book 1 cross-check against Books 2 to 4 (the old claim of 2026-12-15 logged nothing).
- 2026-12-17 12:15 IST: TAKEOVER and CLAIM (Zia chat session, a different one from the Book 2 and Book 3 session) Book 1 ch.1 to 19, full read. The old claim (2026-12-15) logged no stamps; the only change since is the ch.06 bell fix, which stays. Stamps go in novels/the-unsinking-book-1/PROOFREAD_LOG.md. Not touching Book 2 ch.28 to 40.
- 2026-12-17 12:00 IST: TAKEOVER and CLAIM (Zia chat session) Book 2 ch.1 to 40, full read. Book 3 is fully read; its claim is closed.
- 2026-12-17 11:50 IST: CLAIM (Zia chat session) Book 3 ch.22 to 40, full read.
- 2026-12-17 IST: RELEASE (Zia chat session) Book 3 ch.22 to 40. Ch.1 to 21 read and stamped. Free to claim.
- 2026-12-17 11:45 IST: CLAIM (Zia chat session) Book 3 ch.7 to 40, full read, stamped in batches of five.
- 2026-12-17 IST: RELEASE (Zia chat session) Book 3 ch.7 to 40 and the Book 4 ch.1, 3, 9 to 16 facts check. Book 3 ch.1 to 6 read and stamped. Free to claim.
- 2026-12-17 11:00 IST: TAKEOVER (Zia chat session) Book 3 ch.1 to 40 (old claim logged no stamps), and CLAIM the Book 4 ch.1, 3, 9 to 16 facts check.
- 2026-12-17 IST: CLAIM Book 4 ch.2 and ch.4 to 8 (read, stamp in Book 4 PROOFREAD_LOG.md), then the Book 4 ch.1 to 16 check against CROSS_BOOK_FACTS.md.
- 2026-12-17 IST: the Book 1 ch.1 to 19, Book 2 and Book 3 claims above are STALE by the 12-hour rule. They are not taken over yet. Whoever takes one over writes a TAKEOVER line here first.
