# Keel and Comb: handoff for chapter expansion (updated 2026-12-05, about 17:35 IST)

Read this together with `HANDOFF.md`. Its older state sections are out of date. Re-check live `main` before acting.

## Zia's standing instructions
- Every chapter at least 2,300 words (target 2,300 to 2,700). Add real sub-beats, never padding. No trimming of long chapters unless Zia asks.
- NO BLANKET WORD UPGRADE (Zia, 2026-12-05, 17:34 IST). It was tried on ch.1 and ch.2, judged mostly worse or merely different, and undone. Do not swap words for the sake of swapping.
- Fix wording only where there is a real fault: grammar, a repeated phrase, a wrong-voice comparison, a continuity slip.
- In new writing use the most exact word, which is not the rarer or showier one.
- Report what is completed after every 4 or 5 chapters.
- Check live GitHub before expanding; other sessions also push.

## Done
- Length: ch.1 to ch.4 were expanded by earlier work. This session expanded ch.5, 7, 8, 9, 32, 33 and wrote ch.34.
- Ch.1 keeps five changes from the trial: "blanched", "jutted", "hauled", "chafed", "steady attention". The rest was restored (`patches/reports/ch01_undo.txt`).
- Ch.2 is restored to its text before the trial, blob 286bdbe (`patches/reports/ch02_undo.txt`).

## Plain word counts (wc, heading comment removed)
01=2412 02=2319 03=2462 04=2336 05=2329 06=2322 07=2384 08=2332 09=2400 10=2446
11=2243 12=1461 13=2145 14=2418 15=2370 16=2031 17=1873 18=2287 19=1888 20=1874
21=1571 22=1740 23=2118 24=2080 25=2694 26=1941 27=2365 28=1867 29=1555 30=1461
31=1418 32=2942 33=3032 34=2892 35=3315 36=3345 37=2123 38=2437 39=2787 40=2085

## To do, in order
Expand ch.11, 12, 13, 16, 17, 18, 19, 20, 21, 22, 23, 24, 26, 28, 29, 30, 31, 37, 40. See `canon/REVISION_PLAN.md` (rows are proposals; verify against the text). Fix real faults in each chapter while there.

## Open points, not verified
- Ch.2 to ch.4 were not reviewed for faults this session.
- Ch.7 addition gives Bryony's late mother a saying ("You've slopped it"). New family history; Zia has not approved it.
- Ch.8 addition puts Ottoline and Tobiah in a chapter whose brief lists neither (the revision plan asked for it).
- Ch.32, 33 and 34 were pushed without running the checker. Run `tools/check_chapter.py` on all three.
- Ch.32, 34 and 39 are over 2,700; ch.33, 35 and 36 are over 3,000.

## How to edit
Use the patch scheme in `patches/README.md`: push one file to `patches/pending/`, wait about 90 seconds, read `patches/reports/`. A FAILED patch leaves the chapter unchanged.
