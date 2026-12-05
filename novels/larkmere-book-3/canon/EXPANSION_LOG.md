# Keel and Comb: EXPANSION LOG

## CURRENT STATE (written 2026-12-06 02:50 IST, Claude chat; checked against live GitHub head fa5fb51 and a fresh clone)

THE EXPANSION PASS IS FINISHED. Every chapter is at or above 2,300 words except the three that were already over the 3,000 ceiling and were left alone on Zia's no-trim order (ch.33 3032, ch.35 3315, ch.36 3345).
- Expanded by patch: ch.1 to 5, 7 to 9, 11 to 13, 16 to 24, 26, 28 to 31, 37, 40. Each patch has a stamp line in `canon/REVIEW_LOG.md` and a report in `patches/reports/`.
- Left as they were, already long enough: ch.6, 10, 14, 15, 25, 27, 32 to 36, 38, 39.
- Ch.40 (patch ch40_a.md, 2085 to 2498 words, blob 0ff45b2b): the adze goes up on its pegs (Abel: a tool in a roll is a boat on the hard), Ottoline's chin lifted at the ring of keys, Tobiah and Bryony read a letter from the boot-box together (he ties the twine with the knot Ewan taught him in ch.26), the loft stair will be built from the elm the town brought in ch.17. The ending is untouched.
- Ch.27 (patch ch27_a.md, 2365 to 2367 words, blob 8352cecc): "her father's box" corrected to "the box of her letters" (it is Tobiah's boot-box of her letters).
- Whole-book checker run 2026-12-06: no dashes, digits, banned words, banned names, stock phrases or planning words anywhere. The only flag is the false alarm "etched" (inside "fetched") in ch.8, 11 and 32. Wrong-POV advice flags only ch.1 and ch.36 (both literal mentions). Prose-habit counts are no worse than on 2026-12-04. No stray character names, no month or weekday names. The two "days" phrases in ch.20 are the honey rule and a count of four jars, not time spans.
- NOT DONE: a read-through of the new passages in context. Every patch passed the checker, but the checker cannot see continuity. Only ch.29 and ch.40 got continuity fixes after drafting, and ch.27 got the box fix. A fresh read of the 26 expanded chapters, in order, is the remaining proofreading job.
- UNRESOLVED: `patches/failed/ch21_b.md` (a small ch.21 fix that failed and has no applied copy). Not opened. The other eight failed patches were redone under a new letter and applied.
- STALE LINES in other files (not edited, because those files are long): `REVISION_PLAN.md` STATUS table says "NOT STARTED"; the `REVIEW_LOG.md` "OPEN FOR ZIA" word-floor bullet still lists ch.37, ch.40, ch.31, ch.29 and ch.30 as short; the `HANDOFF.md` "NEXT JOB" paragraph. Trust this block and the REVIEW_LOG stamps instead.
- Still open for Zia (unchanged): ch.15 "Papa"; ch.1 opening-line hook; the launch timeline reads as Bryony's pessimism; ch.40 love scene against the closed-door rule (read twice, sensual not explicit); the KDP list at the bottom of REVIEW_LOG (cover, blurb, subtitle, keywords, front and back matter, paperback layout, AI-disclosure gate, Amazon title search).
- Noticed, not changed (judgment call): in ch.40 the kiss paragraph says "under both of them was honey, clean and plain". It is not clear whose honey that is, since Ewan cannot taste his own. Zia may want it clarified or cut.

Running ledger for the work in `canon/REVISION_PLAN.md`. Hand notes only. From the point the patch scheme is live (see `patches/README.md`), per-chapter stamps are added automatically to `canon/REVIEW_LOG.md` above "OPEN FOR ZIA", and each patch leaves a report in `patches/reports/`.

Method per chapter: check the live head, read the chapter and its neighbors, draft only whole sub-beats a reader would notice if cut, check with `tools/check_chapter.py` (strict items must be clean), push, compare the pushed blob sha with `git hash-object` of the local file, then log it.

| Ch | Commit | Words (checker) | What was added | Checker strict items |
|---|---|---|---|---|
| 1 | 386ef31 | 2363 (was 2167) | Two short paragraphs after the yard line and before "Boots hammered down the lane": the ferry berth at the lake end empty (rusted rings, slack fender chain), two rowing boats hauled up on the shingle with one badly patched strake, and a door at the near end of the quay that opens on a small dark figure and shuts. Opening, swarm scene and ending untouched. Blob 6195f9d1 equals local `git hash-object`. | clean |

Known issues in what was pushed
- Ch.1, second new paragraph: "thought once about the rest of the town" repeats the five-word run "about the rest of the" that the chapter already has ("about the rest of the afternoon"). The patch tool's self-echo warning found it. To be fixed by the first live patch.
- Ch.1, door paragraph: the weaker of the two additions. It exists mostly to clear the 2,300 floor (the berth paragraph alone leaves the chapter at about 2,294). Zia may cut it.

Notes for the next profile
- The head moved during the 2026-12-04 session: `2150f91` (`AUDIT_REPORT.md`, 08:17 UTC) sits between the plan commit `8227b8e` and ch.1. Its origin is unknown (the commit shows only Zia's account). Its word counts match the plan's table exactly. Flags worth acting on: ch.13 repeats the sentence "the Heron's keel is soft at the heel" (check whether the echo is deliberate); ch.15 has "Papa" (Tobiah addressing the dead father: a title, not a name; Zia's call); ch.40 "locked line missing" is a false alarm (the line is split across dialogue: "Fairlie keel," ... "Marrick comb."); ch.33 (3032), ch.35 (3315) and ch.36 (3345) are over the 3,000 ceiling, left alone under Zia's no-trim instruction.
- The patch workflow `.github/workflows/apply-keel-patch.yml` could not be created by the GitHub tool (403, no workflow scope). Until Zia adds that file in the browser, patches pushed to `patches/pending/` are NOT applied. `tools/apply_patch.py` and `patches/README.md` are in the repo.
- Rows in `REVISION_PLAN.md` are proposals. Ch.2's row (Ewan lights the lantern at dusk) is wrong: the lantern's first appearance is ch.3 (CANON_LOCK section 10). Do not use it.

Session notes, 2026-12-04 evening IST (Claude chat, checked against live GitHub and a fresh clone)
- CONFIRMED: Zia added `.github/workflows/apply-keel-patch.yml` in the browser (commit c53ffe5, 18:31 IST). It triggers only on a push to `patches/pending/`, has no schedule and no run button. `patches/` holds only README.md so far: no patch has been pushed yet, so the live workflow has NOT yet been run. UNVERIFIED: whether it succeeds on GitHub (first real patch will show it; look for `patches/reports/` and a commit by "keel-patch").
- CONFIRMED (run in a scratch copy of the repo, not on `main`): `tools/apply_patch.py` applied a good patch, and refused with the chapter untouched: a stale blob, a missing anchor, an em dash plus "something" plus "kind", a replace text that matches many times, markdown in the new text, and a patch that takes ch.33 over 3,000 words (the ceiling check also blocks any addition to a chapter already over 3,000 unless the patch says `allow-over: yes`).
- CONFIRMED: `tools/check_chapter.py` now also prints a "wrong-POV comparisons" line (advice only, not a failure): a simile marker followed by the other character's words (bee words in a Bryony chapter, boat and wood words in an Ewan chapter). Pushed in commit d16618a, blob fd688251, tested on all 40 chapters: it flags only ch.1 (a literal "skep" in a man-lifts-a-cover comparison) and ch.36 (a literal "hull going out"); judge both by ear. `apply_patch.py` still reads the checker output correctly after the change.
- NOT done: no chapter text was changed in this session. Ch.1 echo fix and the rest of REVISION_PLAN.md are still to do, one chapter per patch.
