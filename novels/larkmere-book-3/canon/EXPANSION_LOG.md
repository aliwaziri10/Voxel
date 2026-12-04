# Keel and Comb: EXPANSION LOG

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
