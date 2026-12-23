# The Unsinking: session handoff (2026-12-23)

Check the live repo first. Only aliwaziri10/Voxel. Zia's rules: short answers, paths and links in copy boxes, one prefilled GitHub link if he must commit a file, no money suggestions, label each claim read, counted or guessed.

## Decision (Zia, 2026-12-23)
Write Books 6 to 8 first, then run the full check and a story edit across all eight. While writing: run the checker on every chapter and add its new facts to that book's LEDGER.md.

## Book 6 (The Founders' Ledger): chapters 1 to 6 on main
- novels/the-unsinking-book-6/chapters/chapter_01.md to chapter_06.md
- novels/the-unsinking-book-6/LEDGER.md: where they are, ache counts, new canon, clues placed, next steps. Read it before chapter 7.
- novels/the-unsinking-book-6/BEAT_MAP.md: plan for 1 to 10, blocks 11 to 40. Chapter 4 to 6 hooks changed it a little (see LEDGER.md).
- novels/the-unsinking-book-6/HANDOFF.md: short pointer for this book.
- Next: chapter 7 (decoding, the Keeper's conditions, Ferrow, word that Harrowgate is moving).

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
Checked fact sheet; ten-chapter thread read; real human reader for Book 1; old writing pipeline not connected to the checker; the other older checkers in scripts/ not read by this session. Book 4 shows a push on 2026-12-22 by another session; not looked at.

## Before publishing
KDP counts AI-written text as AI-generated and the box must say so (Zia says he will handle the declaration). Reported limit: two new titles per format a week.
