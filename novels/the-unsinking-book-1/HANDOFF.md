# HANDOFF: The Unsinking, Book 1: The Boy Who Would Not Sink (folder the-unsinking-book-1)

Repo: aliwaziri10/Voxel. This file replaces all earlier handoff text. Rewritten 2026-12-17 IST because the older text (open bell, word-count and fix lists) was out of date. Where this file and the live board disagree, the board wins: novels/the-unsinking-series/PROOFREAD_STATUS.md. Always check the live repo first, never memory.

## Where we are (2026-12-17 IST)
- Book 1 is complete and PROOFREAD: all 40 chapters written, pushed, read in full, fixed and stamped. Per-chapter stamps and every fix are in PROOFREAD_LOG.md in this folder. The cross-check of Book 1 facts against Books 2 to 4 is done (ten facts, nine matches, one clash fixed in Book 4 ch.35; see novels/the-unsinking-series/CROSS_BOOK_FACTS.md). Do NOT read or re-proofread Book 1 again; a further edit needs a new log line first.
- Book 1 changes of the final read that are live: ch06 (bell for noon is now the sun overhead), ch10 (Ferrow's Band "pale and glassy"), ch14 (Fitch has one Band), ch19 to 21 (sitting counts), ch26 (thirty sacks at the landing; sixteen coppers), ch27, ch28 (third lamp unlit), ch29 (Crush rule per CANON_LOCK), ch31, ch33, ch34, ch35, ch37, ch38 (Speaker is a woman), ch39.
- Word counts: 40 chapters, 96,752 words (the builder's count of body paragraphs). 14 chapters are under 2,300 words by wc after the contraction pass. NOT padded: the charter says never pad to a number.
- KDP interior manuscript: BUILT 2026-12-17. tools/build_manuscript.py plus book_config.json in this folder make a 6 x 9 in PDF straight from the live chapter files, to novels/KDP_MANUSCRIPT_STANDARDS.md: half-title, blank, title page (Voxel Publications at the bottom), copyright page (bottom, left-aligned), Contents with page numbers, Chapter One on page 1 (a right-hand page), running heads (author on even pages, title on odd), no head on chapter openers, page numbers at the bottom centre, each chapter on a right-hand page. Result: 262 pages (6 front pages, 256 body pages, 9 blank pages before chapters), fonts embedded, all pages 432 x 648 pt. Run: `python3 -I tools/build_manuscript.py` from this folder (needs reportlab, pypdf, fonts-liberation, pyphen optional). The PDF itself is not stored in the repo (binary); rebuild it any time. Always rebuild after any chapter edit.
- Title and author used: "The Boy Who Would Not Sink" (series title and Book 1 title from BOOK_ARCS.md and STATUS.md), pen name Garrett Ridley (PEN_NAME_SHORTLIST.md), publisher Voxel Publications, copyright year 2026. The title page and copyright page carry no series line and no subtitle (standard).

## Still to do before upload (human gates, not done)
1. Cover: four cover prompts to choose from, author name big and bold at the top. Not started.
2. Back-cover blurb and KDP metadata (description, keywords, categories, price): scripts/kdp_metadata.py lists the fields. Not started. Reader promise and genre are in SERIES_BIBLE.md (progression fantasy; no age label on cover, blurb or marketing).
3. AI-assistance disclosure: the repo's gate "ai_disclosure_included" (scripts/book_config.py) and the KDP upload form both ask for it. The exact wording is Zia's decision; the copyright page currently carries none. Decide before upload.
4. KDP author page, trademark, domain and social handles for Garrett Ridley: still unchecked (PEN_NAME_SHORTLIST.md).
5. Optional: an EPUB for the Kindle edition (the Keel and Comb builder in novels/larkmere-book-3/tools has an EPUB writer to adapt).

## Where Book 1 ends (continuity for Book 2; every line is from the chapters)
- Emrys Thale, 15, no Band, narrator. Altitude 1 (Lightness) plus a new skill from chapter 39: lowering a load gently with Lift, up to about his own weight, wrist cold afterwards. Longest Float so far: about a day and a half (evening of May 6 to the grey before dawn on May 8), ended by the weight returning from the toes up.
- Belt of five river stones, one mark (three went down the Well in chapter 35). Isaura's cord with blank brass tags. A child's drawing of a boy among birds is in his shirt.
- The hall (chapter 38, May 12): the Rite is closed to Emrys for good, no Band, no Delver; he stays auditor while the headmaster finds him of use; "the matter of the weights he carries is not before the hall." Lift, Float and Thin were not named, so the sky was left open.
- The storekeeper confessed and goes to the lower cut gangs for life. The tall gloved man is never found. Ferrow was cleared and gracious, kept eleven crates in his book, and asked Emrys "Do you not wonder who has the rest?" Cindra's suspension is lifted on the petition of 104 haulers.
- Linnea (Loam) had a broken left leg, now walks with a cut-down hauler's pole; she keeps the ledger of Emrys's Thinning and hides the Float costs from Ferrow. Fitch (Loam) reads a Clay primer lent by Lowell. Lucan nodded to Emrys once, unexplained.
- Anselm taught the other direction (lowering). He admitted he knew a Surveyor who came for oil for twelve years but did not say it was Isaura. He will not go past the first pillar and will not say what is under the Crown.
- Last scene (chapter 40, May 31): the name ISAURA is freshly cut low on the rock side of the first pillar, the ground swept, flakes thrown on the dust side. Nobody explains it. Ferrow's part is not hinted (Book 4 reveal, see BOOK_ARCS.md).
- The red line under Emrys's name stays unresolved.

## Zia's rules
- Standing rules for every profile (Zia, 2026-12-15 and 2026-12-17): always check live status first; do not wait for Zia unless critical; make story calls inside canon and genre, keep it interesting, record them; record every change in the ledger and proofread log as you go; claim before you work (PROOFREAD_STATUS.md); free hand to fix anything; frozen files and CANON_GUARD story rules still stand.
- Style: seasons for dates, no digits in chapters, no em dashes, no bells as hours, the Speaker is not shown or named without asking. Publisher is always "Voxel Publications", never "Voxel".
- Open questions for Zia are listed in the series STATUS.md, Open items.

## Process notes
- LEDGER.md is about 91 KB. A full rewrite through the connector is unsafe. Add new rows and entries through a small helper file merged by a one-time workflow (the connector gets a 403 on workflow files; Zia pastes them in the web editor). LEDGER_PART2.md is retired. Do not write there. The proofread record for the final read lives in PROOFREAD_LOG.md and the series board, not in the ledger table.
- Before overwriting any file through the connector, read its live version: another session may have changed it (this happened to PROOFREAD_LOG.md on 2026-12-17).
