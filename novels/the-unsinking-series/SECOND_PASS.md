# The Unsinking: second proofread pass (RP2)

Zia's order, 2027-01-01 IST: every one of the eight books gets a second round, by a DIFFERENT method, fixed in the files, logged, so any profile can continue. This order reopens Books 1 to 5 for proven faults only. Standard: Chicago Manual of Style and Merriam-Webster (American), plus the series canon files.

## How it differs from round one
Round one read forward, chapter by chapter, looking at everything at once. Round two uses one narrow lens at a time.

| Lens | What is checked | How |
|---|---|---|
| L1 MACHINE | doubled words, quote marks, spacing, a/an, repeated paragraphs and long sentences | `python3 scripts/second_pass_sweep.py`, all 320 chapters |
| L2 PHYSICAL | per scene: who is present, where, what is in each hand, worn or carried, injuries, time of day, counts. Write the table down, then compare | read chapters in REVERSE order, Book 8 ch.40 first |
| L3 FACT TRACE | one thread at a time across all books (Gifts and their limits, names, ages, days, each key object) | search, then read every passage found |
| L4 COLD READER | is each action caused, is each he/she/it clear, does each payoff have a setup | per book, after L2 |
| L5 COPYEDIT | punctuation, tense, capitals, hyphenation against a style sheet | per book, last |

## Rules
1. Claim on PROOFREAD_STATUS.md before reading, five chapters at most. Never touch another session's claim under 12 hours old. RP2 works from the BACK of the series.
2. Stamp each batch in the ledger below in the same push as the fixes, or straight after. No stamp means not done.
3. Change proven faults only: quote both clashing lines. Do not hunt filler words. Deliberate echoes are recorded as KEPT.
4. A fault is CLOSED only when the fix is checked live, or it is recorded KEPT with the reason.
5. A stamp says which lens was run. One lens never counts as another.

## Ledger
| Date (IST) | Lens | Scope | Result |
|---|---|---|---|
| 2027-01-01 | L1 MACHINE | Books 1 to 8, all 320 chapters | 9 hits checked in context: 0 faults. KEPT: "Third third" (B5 ch.18), "looking for for a long time" (B5 ch.40), "What what costs?" (B8 ch.15), speech running over two paragraphs (B4 ch.25), callbacks B1 ch.2/28, B2 ch.33/39, B4 ch.13/15, shared cage line B1 ch.13 / B3 ch.9 |
| 2027-01-01 | L2 PHYSICAL | Book 8 ch.36 to 40, read last to first | 4 faults fixed (ch.36, ch.38 two, ch.39). ch.37 and 40: none found |
| 2027-01-01 | L2, L4, L5 | Book 8 ch.31 to 35 | 1 sentence fault (ch.31); spellings fixed. No other faults found |
| 2027-01-01 | L5 SPELLING (listed words only) | all 320 chapters | American forms applied. Not a full copyedit |
| 2027-01-01 | L2, L4 | Book 8 ch.26 to 30 | 1 fault (ch.26). ch.27 to 30: none found |
| 2027-01-01 | L2, L4 | Book 8 ch.21 to 25 | none found (ch.26 fix corrected against ch.23) |
| 2027-01-01 | L2, L4 | Book 8 ch.21 and 22 | 1 fault (ch.21). ch.22: none found |

## Findings (L2 to L5)
| Book, chapter | Lens | Fault (quoted) | Fix | State |
|---|---|---|---|---|
| B8 ch.21 | L2 | 'one bare foot' but she then stands 'in her stocking feet' | 'one stockinged foot' | CLOSED |
| B8 ch.26 | L2 | 'the carter on his side and Fitch ... on the other ... while the man with the ears struck' (the carter IS the man with the ears, so he is on both sides) | ch.23 sets two strikers, east and west: Fitch now takes the injured man's side and strikes (my first fix had dropped the west side) | CLOSED |
| B8 ch.31 | L4 | 'I have not often watched anything so slowly' (says the watching was slow) | 'anything go so slowly' | CLOSED |
| B6 to B8 | L5 | draught, offence, afterwards, half way, for ever (series is American: draft, offense, afterward, halfway, forever) | changed in every chapter that had them | CLOSED |
| B8 ch.36 | L2 | 'said Fitch' twice running, reads as a second speaker | 'he went on' | CLOSED |
| B8 ch.38 | L2 | 'a girl of thirteen' (Sorrel's age is never on the page) | 'a small girl' | CLOSED |
| B8 ch.38 | L2 | 'raised his face from the plate' but Fitch is 'still on his back' | 'lifted his head' | CLOSED |
| B8 ch.39 | L2 | 'Sorrel came back over the wall' though she had never gone over | added 'Sorrel took it to her.' | CLOSED |
| B8 ch.39 | L2 | checked: Clay Band worn 'since the autumn that he was sixteen' (Clay passed in Book 2) | none | KEPT |

## Next
L2, L4, L5 on Book 8 ch.16 to 20, then 11 to 15, and so on backwards. Claim first.

## Stamp: 2027-01-01 IST, Book 8 ch.1 to 5
Read in full, forward (not reverse), for correctness, story logic, machine-like habits and rhythm (rhythm judged silently, not spoken aloud). Not a fact trace across books.
- FIXED L5: movement 'on to' changed to 'onto' (ch.1 two, ch.2 one, ch.3 three, ch.4 one).
- FIXED L4: ch.2 'the whole use of it was to split nothing' clashed with 'cut a short one' -> 'to split as little as possible'.
- OPEN, not changed: ch.3 'You said two. There was only the one before that' is hard to follow.
- OPEN, not changed: ch.4 hen is in 'the hen's basket', then comes off 'under the boy's shirt'.
- Machine-like habits: none rewritten.
- NOTE: Books 6 to 8 still use 'on to' for movement in places; Books 1 to 5 mostly use 'onto'.

## Stamp: 2027-01-01 IST, Book 8 ch.6 to 10
Read in full, forward, for correctness, story logic, machine-like habits and rhythm (rhythm judged silently). Not a fact trace across books.
- FIXED L5: movement 'on to' changed to 'onto' (ch.6 two, ch.8 two, ch.9 one, ch.10 one).
- FIXED L4: ch.9 'She undid the first one' followed a stocking, so 'one' had no clear noun -> 'the first sack'.
- ch.7: no fault found.
- Machine-like habits: none rewritten.

## Stamp: 2027-01-02 IST, Book 8 ch.11 to 20
Read in full, last to first, lenses L2 and L4 by eye (no written per-scene table), plus the listed 'on to' spelling. L1 machine sweep re-run on all 320 chapters: only the known KEPT hits. Targeted checks against earlier books: Ferrow and the pillar, Lucan's knee, Fitch's brothers and sisters. Not a full copyedit or a full cross-book fact trace.
- FIXED L4: ch.14 'He turned the little drawer ... until it stuck, pulled it' -> 'He tugged at the little drawer ..., which stuck, got it open'.
- FIXED L5: movement 'on to' -> 'onto' (ch.11 one, ch.12 two, ch.13 one, ch.16 three, ch.19 one, ch.20 one).
- ch.15, 17, 18: no fault found.
- OPEN, not changed: ch.13 Cindra, 'since he was three'. CANON_LOCK says his mother went missing when he was five and his aunt raised him. No line found saying whether Cindra shared the table before that.
- OPEN, not changed (already on CROSS_BOOK_FACTS.md): CANON_LOCK says the name was cut on Ferrow's order; B4 ch.38 and B8 ch.17 say he cut it himself. CANON_LOCK is a locked file.

## Stamp: 2027-01-02 IST, 'onto' across Books 1 to 8 (Zia's order)
196 uses of 'onto' or 'on to' reworded (mostly to 'on' or 'to'). 19 'onto' kept on purpose. Idioms ('hold on to', 'hang on to', 'went on to') left as they were. This replaces the earlier rule of changing movement 'on to' to 'onto': do not change these back. Books 1 to 4 KDP files are older than the chapters and need rebuilding.

## Stamp: 2027-01-02 IST, repeated 'a long while / moment / time' (AI give-away check)
Only chapters with four or more were touched; the first two in each stayed, and literal uses stayed. 27 changed. This is one pattern, not a full give-away check or a proofread of those chapters.

## Added 2027-01-02: lens L6 AI HABITS
Read against novels/HUMAN_WRITING.md, including its Wikipedia section. Do it in the same read as the other lenses, from Book 7 ch.40 back. Book 8 stamps made before this date do NOT include L6, so Book 8 still needs it. Change only where habits bunch up and the change keeps the narrator's voice.

2027-01-02, L6 on Book 8: counted all 40 chapters, thinned bunched 'very' and 'a long while/moment/time' (31 changes; not matched: 25: she said that she very nearly told him). Negative parallelisms, 'as though' and 'said nothing' were counted but not yet read in context.

2027-01-02: order changed on Zia's word to FORWARD from Book 1 (only one profile works at a time). Book 1 ch.1 to 3 read, lenses L2, L4, L6. Fixed: ch.2 (he could only raise the proving sack to his knees, yet ch.3 has him hold it out at arm's length: now a childhood memory); ch.3 (Lucan held the legs of the stool the Witness was sitting on). NEXT: Book 1 ch.4 onward.

2027-01-02: Book 1 ch.4 to 10 read against CANON_LOCK and the beat maps (lenses L2, L4, L6). Fixed: ch.5 ('hopeful twice, two springs' but he has now failed three springs); ch.7 (Anselm said to weigh as much as the belt); ch.10 (Ferrow says Lowell 'need never know' with Lowell in the room). ch.4, 6, 8, 9: no change. NEXT: Book 1 ch.11 onward.

2027-01-02: Book 1 ch.11 to 16 read against CANON_LOCK and BEAT_MAP_11_40 (lenses L2, L4, L6). Fixed: ch.13 (Loam town called 'the bottom of the Well'; it is the first Terrace). KEPT: ch.16, Emrys speaks to Anselm of the lip road crate as if Anselm knows of it; Anselm may have heard off the page. ch.11, 12, 14, 15: no change. NEXT: Book 1 ch.17 onward.
