# The Unsinking: cross-book facts

One row per fact that more than one chapter or book depends on. Seeded 2026-12-17 IST from facts already confirmed in the repo logs and ledgers. Status: SET (written once, source given), MATCHES (grepped over all four books, books and chapters listed), CLASH (found a disagreement; what was changed is logged). Rows marked SET have not been grepped yet. Phase D turns each into MATCHES or CLASH. Add a row whenever a chapter sets a new fact.

## Book 1 facts checked against Books 2 to 4 (2026-12-17 IST, Zia chat session, grep over a fresh clone at d397de4; the grep checks wording and numbers, the chapter reads are logged per book)
| Fact | Where checked | Status |
|---|---|---|
| The Speaker is a woman: "she", "her", "her stick", never "he" | All 160 chapters, sentence-level pronoun scan. B1 ch.23, 38; B3 ch.37; B4 ch.11, 13, 40. The six scan hits were the clerk, Ferrow and Brindle speaking, not the Speaker | MATCHES |
| Ferrow's Flint Band is pale and glassy | B1 ch.5, 10, 17, 21. B2 to 4 give no colour, so nothing to clash | MATCHES |
| The Winding House wheel is a circle, hub and eight spokes, burned into crates | B1 ch.9, 13, 15. B2 to 4 never describe the mark, so nothing to clash | MATCHES |
| Storekeeper (Perrin Vey): burned left thumb; he ties the cage hitch with the thumb in the turn, tucked tail | B1 ch.15, 32, 34, 36, 38; B3 ch.8, 25, 26 ("a year before, at a rail over the open dark" = B1 ch.32 at the court rail) | MATCHES |
| Eleven condemned crates in Ferrow's book, a twelfth found on the lip road | B1 ch.15, 18, 36, 38. B2 to 4 never restate the crate count (B2 ch.13 "eleven pounds light" is a weight) | MATCHES |
| Belt of river stones: eight pockets; eight stones until B1 ch.35; three lost in the Well; five from ch.36 on; one scratched | B1 ch.7, 12, 15, 25, 35 to 39; B2 ch.1 ("five stones and one mark"), 20, 24, 26, 27, 33, 36 (sixth pocket empty), B2 ch.38 (the sixth stone); B3 ch.8 (five and a sixth sewn shut), 39; B4 CANON_LOCK (five, the pale one in the sixth pocket, Sorrel's pebble in the seventh) | MATCHES |
| Linnea walks with a hauler's pole cut to her height (bad knee, three weeks in the infirmary); the pole has an iron cap | B1 ch.39, 40; B2 ch.26, 31, 33; B3 ch.5, 7, 10, 11, 13, 20, 32. The "stick" in B3 ch.23 and 27 is Haskell's bone stick, not Linnea's | MATCHES |
| Emrys is 15 in Book 1 and turns 16 on the fiftieth day of autumn | B1 ch.1, 3, 9; B2 ch.27; B4 CANON_LOCK | MATCHES |
| Three failed sittings before the audit, so the ch.20 sitting is the fourth | B1 ch.1 to 5, 19 to 21; no contrary count in B2 to 4 | MATCHES |
| Emrys has worn the cord since Book 1 (about a year by Book 4); the mother has been gone eleven years | B1 ch.11, 12, 19; B4 ch.1, 28, 34, 35, 37. B4 ch.35 said the cord had "lain against my skin for eleven years" | CLASH, fixed (B4 ch.35, commit d397de4: "all that year"). The other "eleven years" lines are about the mother's absence and are right |

## Counts and people
| Fact | Source | Status |
|---|---|---|
| The House shelters 103 people (Book 4); about forty third-rank children come in at the end of ch.18; "more than a hundred and forty" in all | B4 ch.17, 18, 25, 29; B4 LEDGER | SET |
| Emrys 16, Lucan 16, Linnea 16, Fitch 16, Sorrel 12 or 13 | B4 CANON_LOCK | SET |
| Anselm Brannoch: retired Basalt (T6) Delver, about 70 now, about 40 when he held the cord thirty years ago; his Gift came back thin and never whole | B4 ch.22, 25, 26, 27 | SET (Book 2 ch.22 calls it "the best Gift he has left": check) |
| Dross: Slate T4; Brindle: Granite T5 | B3 ch.39; B4 CANON_LOCK | SET |

## Days, counts and dates (Book 4)
| Fact | Source | Status |
|---|---|---|
| Long breath came on days 1, 6, 11 and 14; gaps five, five, three; the next on the night before dawn of day 16 | B4 ch.16, 17; CANON_LOCK | SET |
| Ch.20 is the night of day 16; ch.25's 33 days run from day 17 to day 50 | B4 ch.20, 25; LEDGER | SET |
| Emrys's birthday is day 50; term ends day 81 | B4 CANON_LOCK; CALENDAR.md | SET |

| Book 3: ch.4 is the seventh day of spring, ch.5 the tenth, ch.6 the thirteenth | B3 ch.4 to 6 | SET |

## Objects and places
| Fact | Source | Status |
|---|---|---|
| Isaura's survey: depth "three thousand and thirty fathoms to the Floor", struck through, "depth not known" beside it; witnessed "by A. Brannoch" | B4 ch.20, 22 | SET |
| Emrys's belt: five river stones, the pale stone in the sixth pocket, Sorrel's grey pebble sewn into the seventh; Isaura's cord above the elbow | B4 CANON_LOCK | SET |
| The Speaker's paper reads "as the Office is able" with "every day" written above the line | B4 ch.25, 29, 31, 33, 37 | SET |
| The Slate wall across the Upper Street, set in ch.18; the pipe from the House to the spring-house is a mile and a half | B4 ch.18, 22, 23 | SET |

## Rules
| Fact | Source | Status |
|---|---|---|
| The narrator never prints a Reserve total or a stat block; a character may count draws in dialogue | series CANON_LOCK (commit 8070e36) | SET |
| Crush: three days of ache; a second Crush within a moon locks the Terrace for a season | B1 ch.29; series CANON_LOCK | SET |
| Sealed rock and tunnels cut Emrys's Lift and Thin ring to about a quarter | B4 CANON_LOCK, ch.10, 22, 23 | SET |
| Style: no em dashes, no digits, no month or weekday names, no bells as hours; all speakers contract, formal notes do not | WRITER_RULES.md; B4 CANON_LOCK | SET (scans clean 2026-12-14 and 2026-12-15) |
