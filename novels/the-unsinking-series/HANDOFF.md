# The Unsinking: session handoff (updated 2027-01-01)

**SECOND PASS RUNNING (2027-01-01): read SECOND_PASS.md in this folder for the method, ledger and next step.**

## START HERE (2027-01-01 IST, latest). This wins over every older note below.

**Book 8 ch.21 to 40:** read, fixed and stamped (Book 8 PROOFREAD_LOG_2.md). No claim held. The older Book 8 items below (old claim, belt, short ch.28 to 30) are closed. **Not done:** a matching fault read of Book 8 ch.1 to 20. For Zia to glance at: the rewritten crust passage in ch.33.

**Done:** Books 1 to 5 manuscripts are done for KDP (Zia's word, 2026-12-31). Do not reopen them without his order (the one exception: Book 2 ch.22 east wall to west wall, fixed 2027-01-01). Book 6 ch.1 to 40 are all stamped. No claim is held on Book 6.

**Next:** Book 8. The Book 7 fault read is complete (ch.6 to 40, 2027-01-01). Ch.6 to 36 do carry 2026-12-28 stamps in the Book 7 log; only the board table is out of date. Read the Book 7 PROOFREAD_LOG.md first: it says some were read before claim lines were written. After that, Book 8 (older notes below list open items, and an old claim file; check them live).

**Zia's order:** claim, read every line, fix every fault yourself (rewrite if needed), stamp, push, take the next batch. Do not stop to ask. Do not leave items for him.

**How:**
1. Pull, then read PROOFREAD_STATUS.md. Another chat may be working: never take a fresh claim. Claim at most five chapters.
2. To edit without retyping chapters, commit a small script to scripts/pending_fixes/ (see scripts/applied_fixes/ for examples). The apply-pending-fixes workflow runs it: exact-match swaps in chapters, stamp lines in the book's PROOFREAD_LOG.md, claim line in PROOFREAD_STATUS.md.
3. Pull after one to two minutes and check the fix is live. If the script is still in pending_fixes, push a small change to it to start the workflow again. A 409 on push means the bot pushed first: retry.
4. Before reporting a clash, check it against the full passage. Two earlier reports were wrong (the cistern irons, and the Book 2 ch.14 count).

## 2027-01-01 IST
Book 6 ch.1 to 40 fault read and stamped. The Book 2 east wall, ch.14 count and ch.4 pan items below are closed, as is the Book 6 day clash. See PROOFREAD_STATUS.md.

## Latest: 2026-12-30 (afternoon). Deep read at Book 3 ch.11

**Next step:** claim Book 3 ch.11 to 15 in CLAIM_DEEP_READ.md, read in full, fix in the chapter file, stamp the Book 3 PROOFREAD_LOG.md, push, release. No claim is held now.

**Done this session (committed by the session, one full careful pass each):**
- Book 2 is COMPLETE (ch.1 to 40). This session read ch.26 to 40: fixes in ch.27, 29, 30, 38, 40; the rest unchanged.
- Book 3 ch.1 to 10: fixes in ch.1, 3, 5, 8. Line fixes in ch.25 and 26 (burned thumb); those two are NOT yet deep read.

**Canon caught:** the burned thumb is Book 1's storekeeper (convicted, B1 ch.38). Perrin Vey has ten inky fingers and no burn. Check Books 4 to 8 for this mix-up while reading.

**Needs Zia:**
- Book 2 ch.22, 35, 36, 37, 40: afternoon or morning sun on the "east wall". Recommended: change to "west wall" in all five together.
- Book 2 ch.14 count of three hundred, and ch.4 pan on the dais (see the older note below).

**Still left:** Book 3 ch.11 to 40 and Books 4 to 8. The Book 8 items in the older notes below are still open.

## Earlier: 2026-12-30. Deep read at Book 2 ch.26

**Next step:** claim Book 2 ch.26 to 30 in CLAIM_DEEP_READ.md, read in full, fix in the chapter file, stamp the Book 2 PROOFREAD_LOG.md, commit, push, release. No claim is held now.

**Confirmed (checked live):**
- Book 2 ch.21 to 25 read in full once. Fixes in ch.22 and ch.23 pushed (no difference from the checked copies); ch.21, 24, 25 unchanged.
- Book 2 ch.16 to 20 read in full once. Fixes in ch.16 and ch.20 pushed; ch.17, 18, 19 unchanged.

**Open (read, not changed):**
- B2 ch.14: Anselm sets a count of three hundred at dusk; the dawn count on day twenty-four would be two hundred and thirty.
- B2 ch.4: the storekeeper says he hung the pan on the dais five times, but in ch.3 the pan is outside on the truck while the counting goes on inside.
- B2 ch.22, 35, 36, 37, 40: morning sun on the "east wall" (see the ch.22 stamp). Needs Zia's decision.

## Earlier: 2026-12-30. Deep read at Book 2 ch.16

**Confirmed (checked live):**
- Book 2 ch.11 to 15 read in full once. Fixes in ch.12, 13, 14, 15 pushed (no difference from the checked copies); ch.11 unchanged. Stamps in the Book 2 PROOFREAD_LOG.md.
- Ch.14: Lucan now says "two hand-spans". An earlier read had left "a hand's breadth" as his general rule; changed to match ch.14, 15, 33 and 39.

## Earlier: 2026-12-30 10:30 IST. Deep read at Book 2 ch.11

**Confirmed (checked live):**
- Book 2 ch.6 to 10 read in full once. Fixes in ch.6, 7, 9, 10 pushed (blob hashes match the checked copies); ch.8 unchanged. Stamps in the Book 2 PROOFREAD_LOG.md.
- Ch.8 oat scale return agrees with the ch.3 fix.

## Earlier: 2026-12-30 10:00 IST. Deep read at Book 2 ch.6

**Confirmed (checked live):**
- Book 1 ch.14 to 40 read once in full this session; ch.13 and earlier stamped by earlier sessions (ch.1 to 12 not reread here). Fixes pushed.
- Book 2 ch.1 to 5 read once in full; all five had small fixes, pushed (stamps in the Book 2 PROOFREAD_LOG.md).
- Book 1 and Book 2 ch.1 to 5 reads were ONE careful pass each, not ten.

**Checked only by word search (not a reread):** some changed Book 1 details against Books 2 to 8; no clash seen.

**Zia's order:** sessions commit fixes themselves; never hand him files to upload. Push needs the repo added with push access.

## Earlier: 2026-12-30 09:54 IST. Book 1 deep read finished (ch.1 to 40)
All 40 chapters read in full in this round; fixes pushed directly to main (stamps in the Book 1 PROOFREAD_LOG.md). Zia's order: sessions commit fixes themselves; do not hand him files to upload. Push needs the repo added to the session with push access.

## START HERE (2026-12-30 session). Where this and older notes below disagree, this wins.
Zia's order: fix EVERY flaw in all eight books (canon, beat maps, continuity, tempo, pitch, lexicon) and say honestly whether each is manuscript ready. NONE is certified ready yet.

### Done and checked live
- "grey" changed to "gray" in Books 1 to 7 (236 files matched after upload). Book 8 had none.
- Book 7 mother timeline: ch.21, 25, 30, 32 now say Emrys was FIVE. ch.2, 13, 33 stay SEVEN on purpose.

### Timeline, do not "fix" again
She LEFT home when Emrys was five, was still walking a year later (B5 ch.14: twelve years gone, seen eleven years ago), and went DOWN to the Floor later (about seven). "Eleven years" in Books 5 to 8 is deliberate. "since I was seven" in B7 ch.6 (Hesper) and ch.20 (Lucan) is about them.

### Open
1. Book 8 is claimed: the-unsinking-book-8/CLAIM_FULL_FIX.md (2026-12-30, not released). Ask Zia before editing.
2. Book 8 belt: B7 ch.1 and ARC_TWO_SPINE say the stone belt is gone and never replaced; B8 ch.5 to 35 has him wear one.
3. Book 8 ch.28, 29, 30 are about 1,400 to 1,500 words (floor 2,000). Add real sub-beats, no padding.
4. Book 8 ch.36 to 40 hold "Written by Ali" HTML comments; keep them out of manuscripts.
5. Book 6 (CRITICAL_REVIEW_2026-12-25.md; rows E, F, G show OPEN in LEDGER_18.md, chapters not rechecked): long night ch.11 to 18, repeated weight-and-door set piece ch.19, "Rule" and "Entered" jokes.
6. Full chapter-by-chapter read of all eight books, starting Book 1 ch.1. This session did scans and searches only, NOT a full read.
7. KDP PDFs for Books 1 to 4 are out of date (chapters changed). Rebuild after all fixes.

### How to work with Zia
Short plain answers, one step at a time, links in copy boxes. Chapter changes are given as files or a zip (one book at a time or one folder link each); he drags them into github.com/aliwaziri10/Voxel/upload/main/... and says "done"; then verify byte for byte with a fresh pull.

---
## Older notes (2026-12-28)

### Book 8 older files
- BOOK_8_DECISION.md (approved by Zia). BOOK_8_PROPOSAL.md (not approved). BOOK_8_REVIEW_HANDOFF.md (critical review). All 40 Book 8 chapters are now on main.

### Cross-book fixes through commit 23786e3 (2026-12-28)
- 73 changes in 53 chapter files, Books 1 to 7 (`git show --word-diff 23786e3`): American spelling (draught, kerb, cancelled, organised, towards, practising, burnt, offence, afterwards, backwards, manoeuvres); Sorrel's stated age removed (B3 ch.3, ch.11, B4 ch.24); Hesper "thirteen" (B7 ch.6); B7 ch.34 "cord-arm".
- Books 1 to 6 were fixed by search in that pass, not reread.

Check the live repo first. Only aliwaziri10/Voxel. Label each claim read, counted or guessed. No money suggestions.

## Decision (Zia, 2026-12-23)
Write Books 6 to 8 first, then run the full check and a story edit across all eight. Run the checker on every chapter and add new facts to that book's LEDGER.md.

## Tools
- scripts/unsinking_audit.py: word range 2,000 to 3,300, dashes, digits, month and weekday names, hedge words, British spelling. `--check FILE`. New rules go in LESSONS.tsv.
- scripts/unsinking_names.py: approved-name check (APPROVED_NAMES.txt) and index builder.
- FACT_INDEX_BOOK_1.md to _5.md: lookup only, not checked facts. CROSS_BOOK_FACTS.md and FINAL_READ.md hold earlier findings for Books 1 to 4.
- WRITING_PROCESS.md: steps for new chapters.

## Canon
- CANON_LOCK.md (series): stone cut loose by a Gift can hurt or kill.
- Sorrel's age (13) is never stated on the page.

## Test result and ratings (provisional)
Blind test on B5 ch.12, 5 planted errors: reading caught 4, name script 0. Ratings from chapters 1 and 20 only: B1 8, B2 7.5, B3 8, B4 8, B5 7.

## Before publishing
KDP counts AI-written text as AI-generated and the box must say so (Zia will handle it). Reported limit: two new titles per format a week.
