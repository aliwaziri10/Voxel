# The Unsinking: session handoff (updated 2026-12-28)

## Book 8: start here
- novels/the-unsinking-series/BOOK_8_DECISION.md (2026-12-28): current decision sheet, read this first. Items 3 and 4 decided; 1 and 2 wait for Zia. The files below are older.
- novels/the-unsinking-series/BOOK_8_PROPOSAL.md: proposal, not approved.
- novels/the-unsinking-series/BOOK_8_REVIEW_HANDOFF.md: critical review, problems, read queue. Not all books were read.
- STATUS.md (script table, 2026-12-28) shows Books 1 to 7 at 40 chapters each. The older "Book 6 chapters 1 to 9" note was stale and is removed.

## Cross-book fixes done through commit 23786e3 (2026-12-28), please check
- Commit 23786e3: 73 changes in 53 chapter files, Books 1 to 7. See `git show --word-diff 23786e3`.
- Spelling to American: draught, kerb, cancelled, organised, towards, practising, burnt, offence, afterwards, backwards, manoeuvres.
- Sorrel's stated age removed: B3 ch.3, B3 ch.11, B4 ch.24. (B5 ch.2 "thirteen-year-old" is a boy candidate, not Sorrel; left.)
- Hesper's age: B7 ch.6 "twelve or thirteen" now "thirteen", matching B5 ch.23 and B6 ch.2.
- B7 ch.34: "Your pole-arm left" now "Your cord-arm left".
- Book 7 full read and its earlier fixes: the-unsinking-book-7/PROOFREAD_LOG.md.
- Books 1 to 6 were fixed by search and in-context check in this pass, NOT reread in full.
- Not changed: chapters outside the checker's word range, and its hedge-word notes (see scripts/unsinking_audit.py).
- To the next session: verify against the live files, then record what you checked here.

Check the live repo first. Only aliwaziri10/Voxel. Zia's rules: short answers, paths and links in copy boxes, one prefilled GitHub link if he must commit a file, no money suggestions, label each claim read, counted or guessed.

## Decision (Zia, 2026-12-23)
Write Books 6 to 8 first, then run the full check and a story edit across all eight. While writing: run the checker on every chapter and add its new facts to that book's LEDGER.md.

## Tools (all on main, verified 2026-12-21)
- scripts/unsinking_audit.py: word range 2,000 to 3,300, dashes, digits, month and weekday names, hedge words, British spelling. `--check FILE` for a new draft. New rules go in novels/the-unsinking-series/LESSONS.tsv.
- scripts/unsinking_names.py: approved-name check (APPROVED_NAMES.txt) and the index builder.
- novels/the-unsinking-series/FACT_INDEX_BOOK_1.md to _5.md: lookup only, rebuilt by .github/workflows/unsinking-index.yml. Not checked facts.
- novels/the-unsinking-series/WRITING_PROCESS.md: steps for new chapters.
- Proper nouns used in Book 6 that the name check flags (Mouth, Table, Altitudes, Rise, Sky, Work) are expected.

## Canon
- CANON_LOCK.md (series): stone cut loose by a Gift can hurt or kill (changed 2026-12-21, matches Book 3 chapter 20).
- Isaura has been gone eleven years in the published books. The Book 6 beat map says twelve. Chapters follow eleven.
- Sorrel's age (13) is never stated on the page.

## Test result and ratings (provisional)
Blind test, Book 5 ch.12 copy, 5 planted errors: reading caught 4, name script caught 0. Ratings from chapters 1 and 20 only: Book 1: 8, Book 2: 7.5, Book 3: 8, Book 4: 8, Book 5: 7.

## Not done
Checked fact sheet; ten-chapter thread read; a fresh-session proofread of Book 6 chapters 4 to 9; real human reader for Book 1; old writing pipeline not connected to the checker; the other older checkers in scripts/ not read by this session. Book 4 shows a push on 2026-12-22 by another session; not looked at.

## Before publishing
KDP counts AI-written text as AI-generated and the box must say so (Zia says he will handle the declaration). Reported limit: two new titles per format a week.
