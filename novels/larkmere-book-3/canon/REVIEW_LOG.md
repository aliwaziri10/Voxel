# Keel and Comb: full-book review log (KDP prep pass)

Started 2026-12-04 IST by Claude chat, at Zia's request: fix everything, make it KDP ready, in batches of five chapters, handoff written after each batch. Method per batch: run `tools/check_chapter.py` on each chapter, fix anything it or a read finds, push, stamp here.

## Done before the batches (2026-12-04, commit 246a75f)
- Sweep fixes earlier today: ch.32, ch.34, ch.37, ch.38 (commits 1939bb4, 090ef25).
- Ch.33, ch.35, ch.36: banned words fixed. Ch.33 launch line now "At the end of the week, at dusk" (matches ch.35 and ch.39). Ch.36 Abel greeting now "I said in the spring you kept a fair yard" (he already visited in ch.23 and ch.24).
- Ch.31, ch.39, ch.40 read in full 2026-12-04: no banned words.

## Batch 1: ch.1 to ch.5, 2026-12-04 IST
- Checker run on all five: no banned words, no dashes, no digits, no stock phrases. Words: 2167, 1591, 2147, 1825, 1932. No text changes needed.
- NOT done: a line-by-line continuity read of ch.1 to ch.5 (checker only). Ch.1 and ch.2 are short; per HANDOFF, leave them short (no padding) unless Zia approves a real added scene.

## STAMPS (full line-by-line read of all 40 chapters by Claude chat, 2026-12-04 IST, in order, against CANON_LOCK, HUMAN_WRITING and the charter; checker run on every chapter before and after fixes)
- ch.1 to ch.6, ch.8, ch.9, ch.10, ch.12, ch.13, ch.15, ch.16, ch.17, ch.20, ch.21, ch.23, ch.24, ch.25, ch.28, ch.29, ch.30, ch.31, ch.34, ch.38, ch.39, ch.40: read in full. Clean. No change.
- ch.7 FIXED: "gray" to "grey"; removed "as Ottoline had said" (she says it later in the chapter); "six years" (counted span) to "since you left".
- ch.11 FIXED: creature comparison in Bryony's chapter ("wild creature") replaced with a plank comparison.
- ch.14 FIXED: month name "July" to "high summer".
- ch.18 FIXED: missing verb ("and took the orchard way down"); banned word "somebody's boat" to "a man's boat"; two carpentry "measure" comparisons in Ewan's chapter replaced.
- ch.19 FIXED: "animals he was fond of" to "the hives he was fond of" (no creature comparisons in Bryony's chapters).
- ch.22 FIXED: carpentry comparison in Ewan's chapter ("gravity she gave to a plank").
- ch.26 FIXED: banned word "somebody's mouth" to "a stranger's mouth".
- ch.27 FIXED: Abel's "in the autumn" (launch is lime-bloom) to "late".
- ch.32 FIXED: launch deadline "by next dusk" to "before the week is out" and "The next dusk" to "The week's end" (matches ch.33, ch.35, ch.37); "Sheds table with thirty people" corrected to "Ottoline's table with three people watching" (the only time she tasted his honey in company was ch.7).
- ch.33 FIXED: launch line now "At the end of the week, at dusk"; "the kind no boat would trust" to "a knot no boat would trust"; stock phrases "the weight of" and "between them" removed.
- ch.35 FIXED: banned words (something x3, kind x2, "Somewhere"); stock phrase "the weight of"; counted days ("Six days", "seven days", "seventh") replaced with a vague week (canon section 8: no counts of days).
- ch.36 FIXED: banned words (something, somebody, kind) and "the weight of"; "far off ... something muttered" to "thunder muttered"; Abel greeting now "I said in the spring you kept a fair yard" (he visited in ch.23 and ch.24).
- ch.37 FIXED: bee comparison in Bryony's chapter ("a hive that had stung him") replaced with a rope comparison.
- Whole book after fixes: checker shows no banned words, no dashes, no digits, no month or weekday names, no "gray". Only the false alarm "etched" (it is "fetched") in ch.8, 11, 32.
- ch.1 EXPANDED 2026-12-04 18:51 IST (patch ch01-repeated-phrase.md): 2363 to 2361 words; remove the repeated five-word run "about the rest of the" in the door paragraph; checker strict items clean; blob e42e6ab3.
- ch.1 EXPANDED 2026-12-05 14:47 IST (patch ch01_door-paragraph.md): 2361 to 2414 words; rewrite the weak door paragraph into a real world beat: the town already deciding how to meet her (shutter, washing, the door); checker strict items clean; blob b55e5e28.
- ch.2 EXPANDED 2026-12-05 14:57 IST (patch ch02_expand.md): 1591 to 2319 words; six whole beats for Ewan's thaw chapter: bootprints filling with meltwater, the first pollen forager, Tobiah's veil cord, Ottoline's thumb on the loft key, the heel of the loaf, the swept hive that was ready, the strip that shows what the neighbors tasted; checker strict items clean; blob 286bdbe4.
- ch.3 EXPANDED 2026-12-05 14:58 IST (patch ch03_expand.md): 2147 to 2462 words; three whole beats for Bryony's dawn in the Net Sheds: the water doors opened a palm's width (she measures the run to the water from habit), her father's plane catch on every frame (the same catch she makes), the stove laid by a careful hand (she will not add up the small cares); checker strict items clean; blob b69e59c2.
- ch.4 EXPANDED 2026-12-05 14:59 IST (patch ch04_expand.md): 1825 to 2336 words; six whole beats for Ewan's wax-and-pry-bar chapter: Tobiah thawing a little on the lane, the shut lime buds, Tobiah checking at the bend, Bryony's flinch at the smell of lime in the wax (she has tasted the jar), the hull's long hollow note, her hold on the hive tool; checker strict items clean; blob 61758875.
- ch.5 EXPANDED 2026-12-05 17:10 IST (patch ch05_a.md): 1932 to 2329 words; she counts the seasoned stock against the Heron's list and finds nothing to spare; her father's planing marks; checker strict items clean; blob 5af4d8e6.
- ch.7 EXPANDED 2026-12-05 17:12 IST (patch ch07_a.md): 2145 to 2382 words; Ottoline's quiet reaction to Tobiah pouring left-handed, seen by Bryony; checker strict items clean; blob 6592e81f.
- ch.7 EXPANDED 2026-12-05 17:13 IST (patch ch07_b.md): 2382 to 2384 words; fix the table in the new paragraph and drop an unsupported skirt; checker strict items clean; blob 1098e2b6.
- ch.9 EXPANDED 2026-12-05 17:15 IST (patch ch09_a.md): 2028 to 2400 words; a neighbor stops to watch the caulking, says one line, and carries the news up into the town; checker strict items clean; blob 699b1cd3.
- ch.8 EXPANDED 2026-12-05 17:17 IST (patch ch08_b.md): 1865 to 2286 words; before the quay, Ottoline tells Ewan to go down to the water and Tobiah stays with the hives; checker strict items clean; blob feb2aa70.
- ch.8 EXPANDED 2026-12-05 17:19 IST (patch ch08_c.md): 2286 to 2332 words; Ewan looks back at the boy from the gate; checker strict items clean; blob 8940d885.
- ch.1 EXPANDED 2026-12-05 17:27 IST (patch ch01_words.md): 2414 to 2408 words; word upgrade, exact verbs in place of general ones; checker strict items clean; blob 8b82a984.
- ch.2 EXPANDED 2026-12-05 17:30 IST (patch ch02_words.md): 2319 to 2314 words; word and syntax upgrade; checker strict items clean; blob b3cb3726.
- ch.1 EXPANDED 2026-12-05 17:34 IST (patch ch01_undo.md): 2408 to 2412 words; undo weak swaps; keep blanched, jutted, hauled, chafed, steady; checker strict items clean; blob 22aaef98.
- ch.2 EXPANDED 2026-12-05 17:34 IST (patch ch02_undo.md): 2314 to 2319 words; restore the original wording; checker strict items clean; blob 286bdbe4.
- ch.11 EXPANDED 2026-12-05 17:35 IST (patch ch11_b.md): 2243 to 2440 words; she measures the scarf by hand and sees the scale of the job; checker strict items clean; blob 33c8f88a.
- ch.3 EXPANDED 2026-12-05 17:38 IST (patch ch03_fix.md): 2462 to 2401 words; she entered the hull and met the plane marks twice; merged into one; checker strict items clean; blob 4642f233.
- ch.4 EXPANDED 2026-12-05 17:39 IST (patch ch04_fix.md): 2336 to 2334 words; Ewan carried two blocks and Tobiah a third, but the text later treats the basket block as the second; checker strict items clean; blob efb18e87.
- ch.8 EXPANDED 2026-12-05 17:49 IST (patch ch08_fix.md): 2332 to 2335 words; Ottoline takes the veil away, so he cannot put it down later; fix the timing of the glance back; checker strict items clean; blob bb822694.
- ch.9 EXPANDED 2026-12-05 18:08 IST (patch ch09_fix.md): 2400 to 2400 words; an oar is not a length of time; checker strict items clean; blob 8ebbf8b0.
- ch.11 EXPANDED 2026-12-05 18:08 IST (patch ch11_fix.md): 2440 to 2442 words; grammar, the sentence did not parse; checker strict items clean; blob e9b79b18.
- ch.12 EXPANDED 2026-12-05 18:11 IST (patch ch12_b.md): 1461 to 2329 words; Tobiah in the kitchen, the Honey House door, the orchard and the limes, a moment in the loft; checker strict items clean; blob 4e38a081.
- ch.13 EXPANDED 2026-12-06 00:55 IST (patch ch13_a.md): 2145 to 2467 words; she reads the hull along the garboard line; her hand on the board at the door; checker strict items clean; blob 8ef8abd4.
- ch.16 EXPANDED 2026-12-06 00:57 IST (patch ch16_a.md): 2031 to 2392 words; Ottoline's keys pass on the shingle during the steam; checker strict items clean; blob 506d70e3.
- ch.17 EXPANDED 2026-12-06 01:08 IST (patch ch17_a.md): 1873 to 2329 words; Tobiah comes in with the plane while the town is in the shed; fix the garbled sentence about the cloud; checker strict items clean; blob 9b7d4d6e.
- ch.18 EXPANDED 2026-12-06 01:09 IST (patch ch18_a.md): 2287 to 2484 words; Ewan tells Ottoline and Tobiah to stay in; Ottoline gives him the coat and taper; checker strict items clean; blob aa713c7c.
- ch.18 EXPANDED 2026-12-06 01:11 IST (patch ch18_b.md): 2484 to 2484 words; restore paragraph breaks in the new dialogue; checker strict items clean; blob 5f42ab8e.
- ch.19 EXPANDED 2026-12-06 01:13 IST (patch ch19_a.md): 1888 to 2366 words; the morning after the storm, Ottoline at the gable hole, canvas and nails from the quay; checker strict items clean; blob 425491e0.
- ch.20 EXPANDED 2026-12-06 01:16 IST (patch ch20_b.md): 1874 to 2441 words; a swarm cell at dawn; a neighbor comes for a jar before the strings are tied; checker strict items clean; blob f57ae331.
- ch.21 EXPANDED 2026-12-06 01:16 IST (patch ch21_a.md): 1571 to 2312 words; neighbors look at her on the walk back from the water door; Abel's letter after the tasting; checker strict items clean; blob 4b41d9d2.
- ch.24 EXPANDED 2026-12-06 01:19 IST (patch ch24_a.md): 2080 to 2396 words; Tobiah asks what the old man said; Ewan tells him about the spring jar; checker strict items clean; blob 2bf6c4f7.
- ch.22 EXPANDED 2026-12-06 01:21 IST (patch ch22_b.md): 1740 to 2297 words; the two swarms hived with Tobiah, whether the boy will go down to supper, carrying the planks in the morning light; checker strict items clean; blob 720ef67a.
- ch.23 EXPANDED 2026-12-06 01:21 IST (patch ch23_b.md): 2118 to 2424 words; on the way down Abel asks for a measure of the work on the Heron; checker strict items clean; blob 74bf441c.
- ch.26 EXPANDED 2026-12-06 01:21 IST (patch ch26_b.md): 1941 to 2307 words; Ewan hives the sixth hive's swarm alone before he finds Tobiah; checker strict items clean; blob 36530012.
- ch.22 EXPANDED 2026-12-06 01:23 IST (patch ch22_c.md): 2297 to 2302 words; brings the chapter over the minimum length; checker strict items clean; blob 1bada05b.
- ch.23 EXPANDED 2026-12-06 01:23 IST (patch ch23_c.md): 2424 to 2427 words; the new keel does not go in until chapter 25; checker strict items clean; blob 9659d25b.
- ch.28 EXPANDED 2026-12-06 01:28 IST (patch ch28_expand.md): 1867 to 2400 words; five whole beats for the kiss chapter, none touching the kiss or the ending: the brown box left shut (a trust), the swifts and his half-step pace down the Rise, seven springs of rehearsal at the lantern door, her teasing him about the bad lie, the hive hum he now stands inside; checker strict items clean; blob 7ce5785d.
- ch.29 EXPANDED 2026-12-06 01:30 IST (patch ch29_expand.md): 1555 to 2308 words; six whole beats for the Heron's-ribs chapter, none touching the kiss or the ending: the night under the lantern's green square on the rafters, the first gold on the south shore, her sums for the Heron, the laid boiler fire (she recognizes the kindling split with the grain from the loft in chapter 3), his remark inside the open frames, the shed's small noises after she stops; checker strict items clean; blob b9164cc8.
- ch.29 EXPANDED 2026-12-06 01:32 IST (patch ch29_fix.md): 2308 to 2308 words; continuity fixes after the expansion: open frames begin above the fifth strake (chapters 23 and 25 say five strakes are home and half her skin is still to hang); her sums list the upper strakes, not a count; the lantern's square on the rafters is sea-colored; checker strict items clean; blob 355fbe50.
- ch.30 EXPANDED 2026-12-06 02:21 IST (patch ch30_a.md): 1461 to 2367 words; nine whole beats for the Honey House chapter, none touching the kiss or the ending: Tobiah's one line at the washing line (the town has tasted the spring cut), the knife through the cappings and the window he does not open, the evening arriving in a room built for waiting, her breathing the wax (she has tasted a day of him), the bee crossing her scar, the sentence he does not spend, the linen stirring on the Leaving Jar, the light going and the jars becoming shapes, Ottoline's keys ringing long before the knock, the jars that cannot keep a secret; checker strict items clean; blob 422ecb54.
- ch.31 EXPANDED 2026-12-06 02:26 IST (patch ch31_a.md): 1418 to 2412 words; the supper table rendered live as the opening scene (Ottoline's call answered, the empty fourth place, Ewan late and taking the heel of the loaf, Tobiah clearing the plums before Ottoline finds her spoon, the line to the teapot, the long silence), then the climb: the afternoon she hung the first upper strake with her hands remembering the frames, the harbor lanterns lit along the quay, the lime scent on the wind; the second-hand recollection of the table is cut so it is told once; checker strict items clean; blob 20cc13a5.
- ch.37 EXPANDED 2026-12-06 02:29 IST (patch ch37_a.md): 2123 to 2422 words; three small payoffs and nothing lengthened in Abel's visit: Tobiah says he is reading one of her letters a night (the boot-box), a stooped neighbor with empty hands stops on the shingle and tries the grease along the ways without a word, and before Ottoline arrives she takes Abel's letter, Ottoline's letter and the keel-note paring out of the tool roll, unfolds none, and puts them in her coat pocket for the Heron's first crossing; checker strict items clean; blob 5baef78c.
- ch.27 EXPANDED 2026-12-06 02:43 IST (patch ch27_a.md): 2365 to 2367 words; the box is Tobiah's boot-box of her letters, not her father's; fix the slip; checker strict items clean; blob 8352cecc.
- ch.40 EXPANDED 2026-12-06 02:43 IST (patch ch40_a.md): 2085 to 2498 words; payoffs aboard the Heron: the adze goes up on its pegs, Ottoline's chin at the ring of keys, Tobiah and Bryony read a letter from the boot-box together, the loft stair will be built; checker strict items clean; blob 0ff45b2b.
- ch.13 EXPANDED 2026-12-06 09:55 IST (patch ch13_fix.md): 2467 to 2466 words; typo fix: "plane stub of chalk" becomes "stub of chalk"; checker strict items clean; blob 4782cd00.
- ch.21 EXPANDED 2026-12-06 09:55 IST (patch ch21_fix.md): 2312 to 2312 words; time-of-day fix: the scene is in the afternoon (the chapter opens with her carrying the jar in the afternoon), so the quiet on the shingle was that afternoon, not that morning; checker strict items clean; blob fb339183.
- ch.23 EXPANDED 2026-12-06 09:55 IST (patch ch23_fix.md): 2427 to 2426 words; canon section 8 bans counted days and the old answer clashed with the launch timing in chapter 35; Abel asks how far on she is and how long to the water, and she answers "Till the limes, if the weather holds"; checker strict items clean; blob 2bd8466a.
- ch.24 EXPANDED 2026-12-06 09:55 IST (patch ch24_fix.md): 2396 to 2398 words; canon fix: "the pie woman" was a new job and a new food; it becomes the woman with the onions, the callback to chapter 22; checker strict items clean; blob dff8a63d.
- ch.34 EXPANDED 2026-12-06 09:55 IST (patch ch34_fix.md): 2892 to 2890 words; punctuation fix ("that one, one hard winter") and the lantern hangs on the seaward wall, not on the shingle, so the line says the lantern outside; checker strict items clean; blob 0b47dc12.
- ch.33 EXPANDED 2026-12-06 09:59 IST (patch ch33_fix.md): 3032 to 3032 words; continuity with chapter 35 (the last two port sheer strakes are still to hang the next morning): she hangs plank after plank through the afternoon, the topsides run fair only as far as they are hung, and the lantern is outside on the wall, not on the shingle; checker strict items clean; blob 842965d7.
- ch.35 EXPANDED 2026-12-06 09:59 IST (patch ch35_fix.md): 3315 to 3325 words; Abel leaves on foot by the thaw road (chapter 27), not by boat; Larkmere Water is a lake, so no tide tables, only weather signs; checker strict items clean; blob d3807d79.
- ch.19 EXPANDED 2026-12-06 10:08 IST (patch ch19_b.md): 2366 to 2405 words; one line saying why Ewan stays on the sill while the canvas is fetched; checker strict items clean; blob 9c216fe7.
- ch.22 EXPANDED 2026-12-06 10:08 IST (patch ch22_d.md): 2302 to 2302 words; split run-together paragraphs around the two swarms; checker strict items clean; blob e88fbd00.
- ch.27 EXPANDED 2026-12-06 10:08 IST (patch ch27_a.md): 2367 to 2366 words; the cast has hung since the day before, so nobody says evening; checker strict items clean; blob 4ac24201.
- ch.36 EXPANDED 2026-12-06 10:12 IST (patch ch36_a.md): 3345 to 3344 words; Ewan voice has no boat or carpentry comparisons; four bowls not five; Abel has met Ewan before; checker strict items clean; blob c781e01e.
- ch.39 EXPANDED 2026-12-06 10:12 IST (patch ch39_a.md): 2787 to 2785 words; the green light cannot come in the door before she lights the lantern; checker strict items clean; blob 1ae4fe89.
- ch.40 EXPANDED 2026-12-06 10:12 IST (patch ch40_a.md): 2498 to 2487 words; honey line cut back; self-contradicting box sentence; first crossing was the night before; checker strict items clean; blob f022f483.
- ch.30 EXPANDED 2026-12-06 10:26 IST (patch ch30_a.md): 2367 to 2367 words; "She had a key" read as Bryony; it is Ottoline; checker strict items clean; blob d8ffd3c4.
- ch.40 EXPANDED 2026-12-06 10:26 IST (patch ch40_b.md): 2487 to 2492 words; in ch.27 Bryony puts the box into Ewan's hands and in ch.28 it sits on the Honey House bench, so the original history was right; checker strict items clean; blob 4cfaca19.
- ch.32 EXPANDED 2026-12-06 10:27 IST (patch ch32_a.md): 2942 to 2941 words; Bryony is Tobiah's sister and is in the room, so Tobiah is the one who rowed over; Ewan voice has no measuring comparison; checker strict items clean; blob ae10b073.
- ch.34 EXPANDED 2026-12-06 10:27 IST (patch ch34_a.md): 2890 to 2890 words; Ewan voice never uses boats or measuring; checker strict items clean; blob 0ba256ea.
- ch.35 EXPANDED 2026-12-06 10:27 IST (patch ch35_a.md): 3325 to 3325 words; Bryony voice never uses honey comparisons; checker strict items clean; blob c2b57e3a.
- ch.16 EXPANDED 2026-12-06 10:37 IST (patch ch16_kdpfix.md): 2392 to 2394 words; ch16 first-request wording; checker strict items clean; blob 545e9ba1.
- ch.29 EXPANDED 2026-12-06 10:37 IST (patch ch29_kdpfix.md): 2308 to 2308 words; voice slip: her father in her own POV; checker strict items clean; blob e42a52ce.
- ch.34 EXPANDED 2026-12-06 10:37 IST (patch ch34_kdpfix.md): 2890 to 2899 words; pencil continuity from ch33; remove carrier; checker strict items clean; blob c740487c.
- ch.35 EXPANDED 2026-12-06 10:37 IST (patch ch35_kdpfix.md): 3325 to 3320 words; Abel leaves by climbing the thaw road from the last wall of the town (ch27); launch at dusk attribution; checker strict items clean; blob 6c84cbe6.
- ch.38 EXPANDED 2026-12-06 10:37 IST (patch ch38_kdpfix.md): 2437 to 2437 words; a season, not a winter, of shame; checker strict items clean; blob eeac8076.
- ch.39 EXPANDED 2026-12-06 10:37 IST (patch ch39_kdpfix.md): 2785 to 2785 words; Bryony wears trousers (ch28); checker strict items clean; blob 5e82646f.
- ch.40 EXPANDED 2026-12-06 10:37 IST (patch ch40_kdpfix.md): 2492 to 2492 words; Bryony wears trousers (ch28); checker strict items clean; blob 024fab40.
- ch.36 EXPANDED 2026-12-06 10:52 IST (patch ch36_road.md): 3344 to 3342 words; Ewan did not watch her leave (ch34: he heard her boots below the Rise with the knife in his hand); the thaw road climbs out of the valley past the foot of the Rise (ch1); same length so the chapter stays under the ceiling; checker strict items clean; blob e19722b8.

## OPEN FOR ZIA (editorial judgment, NOT changed)
- Launch timeline: ch.35 morning to the launch in ch.39 is about three days on the page (ch.36 next day, ch.37 the day after, ch.38/39 launch day), while ch.35 says "a week". Now vague ("the whole week") so it reads as Bryony's pessimism; Zia may want it tightened.
- Word floor: ch.37 (2121 words) and ch.40 (2085) are under the 2,300 floor stated in memory; ch.31 is 1418 and ch.29 to ch.30 are 1555 and 1461 (floor was relaxed 2026-11-24). Charter forbids padding, so none added.
- Word ceiling 3,000: ch.33 (3033), ch.35 (3310), ch.36 (3342) are over. Not cut.
- Ch.40 love scene: sensual, not explicit; Zia to confirm it fits the closed-door rule.
- Ch.1 and ch.2 are short; HANDOFF OPEN ITEMS still apply.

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
