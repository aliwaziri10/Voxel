# Keel and Comb: handoff for chapter expansion (updated 2026-12-06, about 10:10 IST)

Read this together with `HANDOFF.md`. Its older state sections are out of date. Re-check live `main` before acting.

## Zia's standing instructions
- Every chapter at least 2,300 words (target 2,300 to 2,700). Add real sub-beats, never padding. No trimming of long chapters unless Zia asks.
- NO BLANKET WORD UPGRADE (Zia, 2026-12-05). It was tried, judged mostly worse or merely different, and undone.
- Fix wording only where there is a real fault: grammar, a repeated phrase, a wrong-voice comparison, a continuity slip.
- Go in chapter order. Report what is completed after every 4 or 5 chapters.
- Check live GitHub before expanding; other sessions also push.

## Done up to ch.26
- Ch.1 to ch.26 are all at 2,300 words or more (ch.22 is 2302, ch.21 2312, ch.26 2307, the closest to the floor).
- Fault check from ch.3 to ch.26 is my own read, not a full canon comparison. Fixed: ch.3 doubled frame description; ch.4 wax block count; ch.8 veil continuity; ch.9 garbled measure of time; ch.11 broken sentence; ch.17 garbled cloud sentence; ch.18 repeated "on the terrace"; ch.23 new keel mentioned as already scarfed (it goes in at ch.25).
- Expanded in this batch: ch.17, 18, 19, 20, 21, 22, 23, 24, 26. Ch.25 (2694) read, no fault found.
- Also expanded earlier: ch.12, 13, 16, 32, 33; ch.34 written.

## To do, in order
- Ch.21: patch ch21_c changes "that morning" to "that afternoon" in the paragraph about the quiet on the shingle; check `patches/reports/ch21_c.txt` applied.
- Expand ch.28, 29, 30, 31, 37, 40. Fault check every chapter from ch.27 on. See `canon/REVISION_PLAN.md` (rows are proposals; verify against the text).
- Possible continuity point to check: ch.27 has a swarm cast hanging under the Honey House eaves and "it's been the roof the whole afternoon"; ch.19 repairs a gable roof. Not verified.

## Open points, not verified
- Ch.1 and ch.2 had no fault check.
- Ch.7 addition gives Bryony's late mother a saying ("You've slopped it"). Zia has not approved it.
- Ch.8, 12 and 16 additions bring in characters their briefs do not list (Ottoline, Tobiah; ch.16 has her keys heard outside only); the revision plan asked for them.
- Ch.22 and 26 additions bring in Tobiah and Ottoline beyond what briefs list (the revision plan asked for Tobiah in ch.22; Ottoline's window line in ch.26 was allowed there).
- Ch.32, 33 and 34 were pushed without running the checker. Run `tools/check_chapter.py` on all three.
- Ch.32, 34 and 39 are over 2,700; ch.33, 35 and 36 are over 3,000.

## How to edit
Use the patch scheme in `patches/README.md`: push one file to `patches/pending/`, wait about 90 seconds, read `patches/reports/`. A FAILED patch leaves the chapter unchanged. Checker fails on: some/something/particular/kind/"the specific", "etched" (also in "stretched"), dashes, digits, curly quotes.
