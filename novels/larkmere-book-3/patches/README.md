# Chapter patches (Keel and Comb)

Purpose: add or change text in a chapter without re-sending the whole chapter. A patch is a few lines of text; the repo applies it, checks it, stamps it and reports. This removes the retyping of 12 KB chapters (the main cost and the main risk of the expansion work).

How a chapter edit goes
1. Read the chapter (its blob sha is shown by the GitHub tool) and its neighbors.
2. Write one patch file `patches/pending/chNN_x.md` (format below) and push it. One chapter per push.
3. The workflow `.github/workflows/apply-keel-patch.yml` runs `tools/apply_patch.py`.
4. Read `patches/reports/chNN_x.txt` (APPLIED or FAILED, words before and after, warnings). On success the chapter is changed, a stamp line is added to `canon/REVIEW_LOG.md` above "OPEN FOR ZIA", and the patch moves to `patches/applied/`. On failure nothing changes and the patch moves to `patches/failed/`.

Patch format
```
chapter: 2
blob: <git blob sha of the chapter as read, 7 or more characters>
note: one line saying what the beat is
allow-over: yes          (optional, only to pass 3,000 words)
---
@after: <the first words of the one paragraph to insert after>
<new paragraph(s), blank line between paragraphs>
@before: <the first words of the one paragraph to insert before>
<new paragraph(s)>
@replace: <exact old text on one line, must occur once>
@with: <new text, may continue on following lines>
```

What the tool refuses (the chapter is left untouched)
- the chapter changed since it was read (blob mismatch, this replaces the "compare live head" step)
- an anchor that matches zero or several paragraphs, or old text that is not found exactly once
- any strict item of `tools/check_chapter.py` getting worse (dashes, digits, banned words, banned names, stock phrases, planning words, british spelling, curly quotes)
- the chapter passing 3,000 words
- markdown in the new text

What it only warns about (read the report)
- habit words in the new text: level, flat, the way, did not ask, did not look, pink, green, breath through
- a 5-word run in the new text that already occurs in the chapter (self-echo)
- capitalized words that are not on the cast or place list
- the chapter still under 2,300 words

Tested 2026-12-04 on six cases: a good patch (rebuilt the pushed ch.1 byte for byte, blob 6195f9d1), a stale blob, a missing anchor, an em dash plus a banned word, a clean replace, and the 3,000-word ceiling.

Rules that still apply to every patch: `canon/CANON_LOCK.md`, `novels/HUMAN_WRITING.md`, `novels/EDITORIAL_CHARTER.md`, `canon/REVISION_PLAN.md` (rows are proposals; verify against the text). A patch only adds whole beats that a reader would notice if they were cut. Never pad.
