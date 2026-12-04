# Keel and Comb: EXPANSION LOG

Running stamp ledger for the work in `canon/REVISION_PLAN.md`. One short entry per chapter edited. This file is used instead of re-sending the 21 KB plan and the large REVIEW_LOG after every chapter (retyping big files risks slips); the plan's own status table is not updated per chapter. Check the live chapter files and this log for status.

Method per chapter: check live head, read the chapter and its neighbors, draft only whole sub-beats from the plan row, run `tools/check_chapter.py` (strict items must be clean), push one chapter, compare the pushed blob sha with `git hash-object` of the local file, then add a line here.

| Ch | Commit | Words (checker) | What was added | Checker strict items |
|---|---|---|---|---|
| 1 | 386ef31 | 2363 (was 2167) | Two short paragraphs after the yard line and after the empty-lane line: the ferry berth at the lake end empty (rusted rings, slack fender chain), two rowing boats hauled up on the shingle with one badly patched strake, and a door at the near end of the quay that opens on a small dark figure and shuts. Opening, swarm scene and ending untouched. Blob 6195f9d1 equals local `git hash-object`. | clean |

Notes for the next profile
- The head moved during this session: `2150f91` (AUDIT_REPORT.md, added 2026-12-04 08:17 UTC by a session this one did not see) sits between the plan commit `8227b8e` and ch.1. Its word counts match the plan's table exactly. Its flags worth acting on: ch.13 repeats the sentence "the Heron's keel is soft at the heel" word for word (real); ch.15 has "Papa" (Tobiah's address to the dead father, a title not a name; judgment call); ch.40 "locked line missing" is a false alarm (the line is split across dialogue: "Fairlie keel," ... "Marrick comb."); ch.33 (3032), ch.35 (3315) and ch.36 (3345) are over the 3,000 ceiling, left alone under Zia's no-trim instruction.
