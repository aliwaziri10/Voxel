# Keel and Comb: full-book review log (KDP prep pass)

Started 2026-12-04 IST by Claude chat, at Zia's request: fix everything, make it KDP ready, in batches of five chapters, handoff written after each batch. Method per batch: run `tools/check_chapter.py` on each chapter, fix anything it or a read finds, push, stamp here.

## Done before the batches (2026-12-04, commit 246a75f)
- Sweep fixes earlier today: ch.32, ch.34, ch.37, ch.38 (commits 1939bb4, 090ef25).
- Ch.33, ch.35, ch.36: banned words fixed. Ch.33 launch line now "At the end of the week, at dusk" (matches ch.35 and ch.39). Ch.36 Abel greeting now "I said in the spring you kept a fair yard" (he already visited in ch.23 and ch.24).
- Ch.31, ch.39, ch.40 read in full 2026-12-04: no banned words.

## Batch 1: ch.1 to ch.5, 2026-12-04 IST
- Checker run on all five: no banned words, no dashes, no digits, no stock phrases. Words: 2167, 1591, 2147, 1825, 1932. No text changes needed.
- NOT done: a line-by-line continuity read of ch.1 to ch.5 (checker only). Ch.1 and ch.2 are short; per HANDOFF, leave them short (no padding) unless Zia approves a real added scene.

## STAMPS (line-by-line read by Claude chat, 2026-12-04 IST; checker run on all 40 chapters first)
- ch.1 to ch.6: read in full against CANON_LOCK and HUMAN_WRITING. Clean. No change.
- ch.7: FIXED "gray" to "grey"; removed "as Ottoline had said" (she says it later in the chapter); "six years" (counted span) changed to "since you left".
- ch.8, ch.9, ch.10: read in full. Clean. No change.
- ch.11: FIXED creature comparison in Bryony's chapter ("wild creature" now "a plank that has begun to give").
- ch.12, ch.13, ch.15: read in full. Clean. No change.
- ch.14: FIXED month name "July" to "high summer" (the checker does not catch month names; grep for months across the whole book is still TO DO).
- Known false alarm: checker flags "etched" in ch.8, 11, 32 (it is "fetched").
- Word-floor note for Zia: memory says ch.35 must be 3,000+ and chapters after 35 over 2,300 words; live counts: ch.37 2121, ch.40 2085, ch.38 2437, ch.39 2787. HANDOFF (2026-11-24) relaxed the floor and the charter forbids padding, so no padding done. Zia to decide.
- Ceiling 3,000: ch.33 3033, ch.35 3310, ch.36 3342 are over. Not cut yet (canon says never cut a chapter that runs a little past). Zia to decide.

## Batches still to do (strict order)
- Batch 2: ch.6 to ch.10. Batch 3: ch.11 to ch.15. Batch 4: ch.16 to ch.20. Batch 5: ch.21 to ch.25. Batch 6: ch.26 to ch.30. Batch 7: ch.31 to ch.35 (31, 33, 35 already read; 32, 34 swept only). Batch 8: ch.36 to ch.40 (36, 39, 40 already read; 37, 38 swept only).

## Open editorial questions for Zia (do not decide for him)
- Ch.40 love scene: check against the closed-door rule.
- Ch.36 to ch.39 day count vs the ch.35 "seven days" and the launch.
- Items under OPEN ITEMS in HANDOFF.md still stand.

## KDP readiness checklist (nothing here is done yet)
- Zia: type "Keel and Comb" and "Elif Kessler" into Amazon search before publishing.
- KDP AI-generated-content disclosure: `ai_disclosure_included` gate in `book_config.json` still open.
- Cover (author name as large as title), blurb, subtitle, keywords, categories: not started.
- Paperback interior: running header, author name on even pages, book title on odd pages.
- Front matter (title page, copyright page) and back matter: not started.
- Merge CH18 to CH30 and CH39_CH40 stamps into STATUS.md and IMAGE_LEDGER.md.
- Release timing is Zia's call (see RELEASE_DATES.md).
