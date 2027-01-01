# The Unsinking: cross-book facts

One row per fact that more than one chapter or book depends on. Seeded 2026-12-17 IST from facts already confirmed in the repo logs and ledgers. Status: SET (written once, source given), MATCHES (grepped over all four books, books and chapters listed), CLASH (found a disagreement; what was changed is logged). Phase D (2026-12-18 IST, Zia chat session, grep over a fresh clone at f317066) turned every SET row below into MATCHES or CLASH. Add a row whenever a chapter sets a new fact.

## Book 1 facts checked against Books 2 to 4 (2026-12-17 IST, Zia chat session, grep over a fresh clone at d397de4; the grep checks wording and numbers, the chapter reads are logged per book)
| Fact | Where checked | Status |
|---|---|---|
| The Speaker is a woman: "she", "her", "her stick", never "he" | All 160 chapters, sentence-level pronoun scan. B1 ch.23, 38; B3 ch.37; B4 ch.11, 13, 40. The six scan hits were the clerk, Ferrow and Brindle speaking, not the Speaker | MATCHES |
| Ferrow's Flint Band is pale and glassy | B1 ch.5, 10, 17, 21. B2 to 4 give no colour, so nothing to clash | MATCHES |
| The Winding House wheel is a circle, hub and eight spokes, burned into crates | B1 ch.9, 13, 15. B2 to 4 never describe the mark, so nothing to clash | MATCHES |
| Storekeeper (Perrin Vey): burned left thumb; he ties the cage hitch with the thumb in the turn, tucked tail | B1 ch.15, 32, 34, 36, 38; B3 ch.8, 25, 26 ("a year before, at a rail over the open dark" = B1 ch.32 at the court rail) | MATCHES |
| Eleven condemned crates in Ferrow's book, a twelfth found on the lip road | B1 ch.15, 18, 36, 38. B2 to 4 never restate the crate count (B2 ch.13 "eleven pounds light" is a weight) | MATCHES |
| Belt of river stones: eight pockets; eight stones until B1 ch.35; three lost in the Well; five from ch.36 on; one scratched | B1 ch.7, 12, 15, 25, 35 to 39; B2 ch.1 ("five stones and one mark"), 20, 24, 26, 27, 33, 36 (sixth pocket empty), B2 ch.37 (the pale stone is sewn into the sixth pocket; ch.38 counts six stones); B3 ch.8 (five and a sixth sewn shut), 39; B4 CANON_LOCK (five, the pale one in the sixth pocket, Sorrel's pebble in the seventh) | MATCHES (row corrected 2026-12-18: the sixth stone is set in B2 ch.37, not ch.38) |
| Linnea walks with a hauler's pole cut to her height (bad knee, three weeks in the infirmary); the pole has an iron cap | B1 ch.39, 40; B2 ch.26, 31, 33; B3 ch.5, 7, 10, 11, 13, 20, 32. The "stick" in B3 ch.23 and 27 is Haskell's bone stick, not Linnea's | MATCHES |
| Emrys is 15 in Book 1 and turns 16 on the fiftieth day of autumn | B1 ch.1, 3, 9; B2 ch.27; B4 CANON_LOCK | MATCHES |
| Three failed sittings before the audit, so the ch.20 sitting is the fourth | B1 ch.1 to 5, 19 to 21; no contrary count in B2 to 4 | MATCHES |
| Emrys has worn the cord since Book 1 (about a year by Book 4); the mother has been gone eleven years | B1 ch.11, 12, 19; B4 ch.1, 28, 34, 35, 37. B4 ch.35 said the cord had "lain against my skin for eleven years" | CLASH, fixed (B4 ch.35, commit d397de4: "all that year"). The other "eleven years" lines are about the mother's absence and are right |

## Books 2 to 4 facts (Phase D, 2026-12-18 IST, Zia chat session, grep over a fresh clone at f317066)

### Counts and people
| Fact | Where checked | Status |
|---|---|---|
| The House shelters 103 people (Book 4); about forty third-rank children come in at the end of ch.18; "more than a hundred and forty" in all | B4 ch.8, 9, 11, 13 (103, then 105 hands with Dross and the young Warden), 15, 17, 30 (103); ch.18 "a hundred people" is a loose count of 102 present; ch.25 "more than a hundred and forty people" (changed from "children" in commit 28ac94d, Phase D, stamped 2026-12-18) and ch.29 "more than a hundred and forty of them" = 103 plus about forty; ch.30 and ch.37 "a hundred and thirty-eight" in the Hall. B1 ch.38 "one hundred and four haulers" is the petition, a different count | MATCHES |
| Emrys 16, Lucan 16, Linnea 16, Fitch 16, Sorrel 12 or 13 | B2 ch.27 (Emrys "already sixteen" on day 50); B3 ch.16, 17 ("sixteen years"); Sorrel: age no longer stated in B3 or B4 (removed 2026-12-28; canon is 13 from B5); B4 ch.39, 40 (seventeenth birthday). B4 ch.16 "lived in it for sixteen years" | MATCHES |
| Anselm Brannoch: retired Basalt (T6) Delver, about 70 now, about 40 when he held the cord thirty years ago; his Gift came back thin and never whole | B4 ch.26 ("I was forty", "thirty years ago"), ch.27 ("It came back thin, and it never came back whole"; pension at forty-one), ch.39 (record "aged forty"), ch.25 (Ferrow: "never held his Gift whole again"). B4 ch.28 sums: secret kept 17 years, told Isaura 13 years ago (the autumn Emrys was three), 17 + 13 = 30; the Speaker was 28 then and is 58, and brooded 19 years, 30 - 19 = 11. B2 ch.22 "It's the best Gift I've left. It's on no list" is a dry joke about being in the way, not a Delver Gift | MATCHES |
| Dross: Slate T4; Brindle: Granite T5 | B3 ch.6 ("Dross is Slate. Brindle is Granite."), ch.16 (Dross "Warden of the Fourth Terrace, Slate"; Brindle "Warden of the Fifth Terrace, Granite"), ch.28 (Fifth Terrace); B4 ch.5, 9 ("Slate, fourth rank"), 17; both CANON_LOCKs | MATCHES |
| Dross's arm was broken on the Stair (B3 ch.37) and is healed by autumn | B3 ch.37 (right arm hung wrong); B4 ch.1 (hangs quite normally), ch.2 ("My arm hurts", after hauling Fitch), ch.29 and ch.31 ("his bad arm" = a lingering weakness, kept), B4 CANON_LOCK ("healed by autumn"). B4 ch.29 said "his broken arm seemed to hurt him" | CLASH, fixed (B4 ch.29, commit fdd7285: "his mended arm") |

### Days, counts and dates
| Fact | Where checked | Status |
|---|---|---|
| Long breath came on days 1, 6, 11 and 14; gaps five, five, three; the next on the night before dawn of day 16 | B4 ch.16 (Sorrel: "the first day, and the sixth, and the eleventh, and today ... Five nights, and five, and three ... The next gap is two ... the dawn of the sixteenth day"), ch.17, ch.18; B4 ch.15 ("the dawn of the sixteenth day") | MATCHES |
| Ch.20 is the night of day 16; ch.25's 33 days run from day 17 to day 50 | B4 ch.25 ("until the fiftieth day of autumn", "thirty-three days"), ch.29 ("sold thirty-three days for soup"), ch.37 (the fiftieth day) | MATCHES |
| Emrys's birthday is day 50; term ends day 81 | B2 ch.21 ("forty-four to the end of term, and the eighty-first day"), ch.27 (day 50), ch.40 (eighty-first day); B4 ch.25, 37, 38, 39 (fiftieth day, birthday) | MATCHES |
| Book 3: ch.4 is the seventh day of spring, ch.5 the tenth, ch.6 the thirteenth | B3 ch.4, 5, 6 (and ch.7 the sixteenth) | MATCHES |

### Objects and places
| Fact | Where checked | Status |
|---|---|---|
| Isaura's survey: depth "three thousand and thirty fathoms to the Floor", struck through, "depth not known" beside it; witnessed "by A. Brannoch" | B4 ch.20 (the figure, DEPTH NOT KNOWN, "Sounding witnessed, and the cord held, by A. Brannoch"), ch.22, ch.28 (struck through), ch.34 | MATCHES |
| Emrys's belt: five river stones, the pale stone in the sixth pocket (sewn shut), Sorrel's grey pebble sewn into the seventh; Isaura's cord above the elbow | B2 ch.37, 40; B3 ch.1, 8, 39, 40; B4 ch.1, 20, 26 (pebble in the seventh pocket); B4 CANON_LOCK. B4 ch.29 said the signed leaf was kept "in the sixth pocket, behind the pale stone" although that pocket is sewn shut | CLASH, fixed (B4 ch.29, commit 131e055: "folded small inside my shirt, flat against my ribs") |
| The Speaker's paper reads "as the Office is able" with "every day" written above the line | B4 ch.25 (Ferrow writes the sentence, Emrys says "Write every day", "He wrote every day"), ch.29 ("written above the line"), ch.31, ch.37 ("as the Office is able") | MATCHES |
| The Slate wall across the Upper Street, set in ch.18; the pipe from the House to the spring-house is a mile and a half | B4 ch.16, 17 (the plan), 18 (the wall "square across the Upper Street"); pipe: ch.14, 22, 23, 32 ("a mile and a half") | MATCHES |

### Rules
| Fact | Where checked | Status |
|---|---|---|
| The narrator never prints a Reserve total or a stat block; a character may count draws in dialogue | B2 ch.12, 26, 28; B3 ch.4, 6, 12, 28; B4 ch.26: only dialogue about draws and halved Reserves, no totals | MATCHES |
| Crush: three days of ache; a second Crush within a moon locks the Terrace for a season | Set in B1 ch.29 ("Three days of ache, and a second one this moon would lock her Terrace for a season"); B3 ch.4 ("Three days"), ch.38 ("the third day of his Crush"); nothing in B2 to 4 contradicts it | MATCHES |
| Sealed rock and tunnels cut Emrys's Lift and Thin ring to about a quarter | B2 ch.1, 4, 6, 7, 18, 21, 28, 38; B3 ch.19; B4 ch.10, 22, 23 | MATCHES |
| Style: no em dashes, no digits, no month or weekday names, no bells as hours; all speakers contract, formal notes do not | Phase E scan 2026-12-18 over all 160 chapters (see below) | MATCHES (scans clean) |

## Phase E mechanical scans (2026-12-18 IST, fresh clone at f317066, all four books, chapter files only)
- Em dashes: 0. En dashes: 0.
- Digits in body text (heading lines excluded): 0. Headings carry "Chapter N:" in the normal format.
- Month or weekday names: 0. The scan hit "march" (a verb, B1 ch.7) and "May I" (a polite phrase, B2 ch.16, 39; B3 ch.3, 5, 10; B4 ch.11), which are not months.
- The word "particular": 0.
- Bells as hours: 0. Bells in the text ring as events (warning bell, hall bell, "like a bell"); none gives the time of day.

## The 33 uncontracted forms (Zia asked for this list so another profile can finish it; 2026-12-18 IST)
The scan counts cannot / do not / does not / did not / will not / would not / could not / should not / is not / are not / was not / were not / has not / have not / had not in chapter bodies: Book 1 has 10, Book 2 has 6, Book 3 has 5, Book 4 has 12 (33 in all). Every one was read in context. Zia's rule (2026-12-18): do not over-correct; change only what a reader would notice as a slip.
- Allowed, no action (formal speakers and formal text): B1 ch.10 (Ferrow), ch.19 (Lowell's ruling), ch.30 (Lowell: "I cannot open a pen..."; "I will not write the word tunnel"), ch.37 and ch.38 (hall notices and rulings, 4 hits); B2 ch.1 (Ferrow), ch.25 (Lowell on the Gift rule), ch.27 (italic note); B3 ch.8 and ch.16 and ch.27 (italic notes and sayings), ch.14 (the Rite formula); B4 ch.8 (Ferrow's italic note and its two-line text), ch.9 (a written sign), ch.31 and ch.38 and ch.39 (italic notes and the record).
- Allowed, deliberate emphasis: B4 ch.30 ("I do not want to"), ch.34 ("Em, do not. Do not.").
- Judged and left (a flat, precise voice; the lines passed every earlier read; a reader would not mark them): B1 ch.14 (Anselm: "We were not finished."), B2 ch.12 (Anselm's italic supper line "It is not my shed"), B2 ch.21 (Linnea reading her findings: "I was not in a good position to see"; Linnea: "He did not turn."), B3 ch.6 (Linnea: "he does not need to cheat"), B4 ch.7 (Linnea: "I did not put it under FAULTS").
- Nothing was changed for contractions. If a later profile wants to change any of the five "judged and left" lines, it needs a new log line first.

## Book 8 facts set in ch.14 to 16 (2026-12-28 IST)
| Fact | Where set | Status |
|---|---|---|
| The Well votes to let the sky up, by seven persons; only Band wearers vote | B8 ch.16 | SET |
| Every line below the first landing was ordered cut | B8 ch.14, 15 | SET |
| Linnea has the book again | B8 ch.15 | SET |
| Below the Floor line a Gift is gone | B8 ch.18 | SET |
| Ferrow said three days, from Sep 18 | B8 ch.17 | SET |

## Rules
Where this sheet and a chapter disagree, the live chapter and the book's PROOFREAD_LOG.md win; fix the sheet.

## Findings and open items (every profile: read before editing, add a line after each batch)
| Finding | Where | Status |
|---|---|---|
| Stone hand: LEFT palm on the Stone, sack in the right; practice matches | B1 ch.2, 19, 20 | FIXED 2027-01-01 |
| Gifts never act on a living body ("bear" replaced) | B1 ch.1 | FIXED |
| Emrys wears boots on the scale; night load goes out over the rail | B1 ch.8 | FIXED |
| Red line under Emrys's name is unresolved ON PURPOSE; do not explain it | series STATUS.md | KEEP |
| Books 1 to 4 are final: change only proven errors, and check "checked and left" notes first | ARC_TWO_DECISIONS.md | RULE |
| Pillar name: CANON_LOCK says cut on Ferrow's order; B4 ch.38 and B8 ch.17 say he cut it himself | canon file | OPEN |
| ch.28, 29, 30 are under the word floor and need new scenes, not padding | B8 | OPEN |
| KDP files for Books 1 to 4 are older than the chapters; rebuild after proofreading | manuscripts | OPEN |
| Re-read progress: B1 ch.1 to 25 done; B1 ch.26 onward and Books 2 to 8 to do (B8 ch.11 to 20 done) | logs | IN PROGRESS |
