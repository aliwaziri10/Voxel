# Keel and Comb: handoff for chapter expansion (updated 2026-12-05, about 18:12 IST)

Read this together with `HANDOFF.md`. Its older state sections are out of date. Re-check live `main` before acting.

## Zia's standing instructions
- Every chapter at least 2,300 words (target 2,300 to 2,700). Add real sub-beats, never padding. No trimming of long chapters unless Zia asks.
- NO BLANKET WORD UPGRADE (Zia, 2026-12-05). It was tried, judged mostly worse or merely different, and undone.
- Fix wording only where there is a real fault: grammar, a repeated phrase, a wrong-voice comparison, a continuity slip.
- Go in chapter order. Report what is completed after every 4 or 5 chapters.
- Check live GitHub before expanding; other sessions also push.

## Done up to ch.12
- Ch.1 to ch.12 are all at 2,300 words or more.
- Fault check from ch.3 to ch.12 (own read, not a full canon comparison). Fixed: ch.3 doubled frame description; ch.4 wax block count; ch.8 veil continuity; ch.9 garbled measure of time; ch.11 broken sentence. No clear fault found in ch.5, 6, 7, 10.
- Ch.12 expanded to 2329 (plain count before patch 1461).
- Also expanded this session: ch.32, 33; ch.34 written.

## To do, in order
Expand ch.13, 16, 17, 18, 19, 20, 21, 22, 23, 24, 26, 28, 29, 30, 31, 37, 40. Fault check every chapter from ch.13 on, in order. See `canon/REVISION_PLAN.md` (rows are proposals; verify against the text). `AUDIT_REPORT.md` notes ch.13 repeats "the Heron's keel is soft at the heel"; check it.

## Open points, not verified
- Ch.1 and ch.2 had no fault check this session.
- Ch.7 addition gives Bryony's late mother a saying ("You've slopped it"). New family history; Zia has not approved it.
- Ch.8 and ch.12 additions bring in characters their briefs do not list (Ottoline and Tobiah in ch.8, Tobiah in ch.12); the revision plan asked for them.
- Ch.32, 33 and 34 were pushed without running the checker. Run `tools/check_chapter.py` on all three.
- Ch.32, 34 and 39 are over 2,700; ch.33, 35 and 36 are over 3,000.

## How to edit
Use the patch scheme in `patches/README.md`: push one file to `patches/pending/`, wait about 90 seconds, read `patches/reports/`. A FAILED patch leaves the chapter unchanged.
