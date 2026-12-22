# Book 5 proofread log (The Open Shaft)

One line per chapter: READ, what was fixed, what was checked and left. Format and rules: novels/the-unsinking-series/PROOFREAD_MASTER_PLAN.md. Board: novels/the-unsinking-series/PROOFREAD_STATUS.md. A chapter is DONE only when it was read in full from the live file, every change is pushed and verified, the stamp is here, and its facts were checked. Do not re-read a stamped chapter. A scan never counts as a read.

Started 2026-12-21 IST by the Zia chat session (claim line in PROOFREAD_STATUS.md, 11:45 IST). Live repo at the start: b3a99f77 (clone checked 2026-12-21 11:39 IST).

## Stamp line format
`ch.NN READ [FIXED] [VERIFIED] (commit abc1234, date IST). What changed. Checked and left: what was looked at and kept.`

## State at the start of this proofread (checked, not assumed)
- All 40 chapters are on main (101,649 words in all, per the auto block in HANDOFF.md). Every chapter was READ once by the session that wrote or pushed it and stamped READ, SCANNED, FACTS in the ledger parts (LEDGER.md and LEDGER_PART2 to LEDGER_PART18).
- Second reads by the writing sessions, recorded in the ledgers: ch.1 to 5 (PART8, PART11), ch.15 to 20 (PART8), ch.21 to 32 (PART11). No second read is recorded for ch.6 to 14 or ch.33 to 40, other than the fixes listed below. None of these was an independent proofreader's pass, so this proofread reads all 40 in order.
- scripts/unsinking_audit.py on Book 5 (clone b3a99f77): no dash, digit, month, weekday, bell or British-spelling finding; ten chapters carry hedge-word pointers (ch.1, 2, 6, 13, 18, 19, 22, 27, 28, 29), which are pointers to check by reading, not verdicts; 65 repeated 12-word runs, the long ones being the five-stone list (ch.17, 18, 22, 27, 34, 36, 39), Linnea's "Don't lift. Don't float. Don't be frightened." exchange (ch.14, 18) and the Order's name list (ch.9, 12). Word counts are inside the 2,000 to 3,300 range for every chapter.
- scripts/unsinking_facts.py (all five books): CANON 0, PRONOUN 2 (both Book 3, frozen, looked at: ch.4 line 41 and ch.22 line 85), DATE 0, NAME 0, ATTRIB 0. Self-test 5 of 5 planted errors caught. It checks five kinds only; story logic needs a reader.
- The ledger block in HANDOFF.md said "LEDGER STALE" at 06:10 UTC on 2026-12-21; LEDGER_PART17 and PART18 (ch.39 and ch.40 stamps) were pushed after that check.

## Already fixed before this proofread (from git history; not redone here)
- ch.3: pig simile removed (no pigs in the series). ch.4: Slate Warden uses Sealing not Standing; "fifth day of spring"; Speaker contracts; Lucan "since the autumn"; Ferrow's autumn talk was by the trough. ch.5: six continuity fixes against Books 1 to 4 (commit 741a23d6; an overwrite by another session was reverted in d3bdbd75). ch.6: river stones, rope short by sixty fathoms, Fitch line made safe (09a1bd53; overwrite reverted in 2e9a55ab). ch.9: nine fixes (fathom rod, Lowell as headmaster, Order wording, Cindra hands Fitch the coil, similes, Brindle's distance, staging); second cord back in Emrys's shirt. ch.12: muddled roll line, Warden count, Thin duration, pole staging, hauler's ramp line; gun simile replaced by a slammed trapdoor.
- ch.16: Dross's crooked arm is the right (Book 3); the ring is held through the night. ch.17: shelter timing matches ch.16. ch.18: "since she was eight" removed (now "since we were small"). ch.19: Thinning timing matches ch.17; the widened Order named correctly; narration contracted. ch.20: the unlit mile is the middle of the Gallery and the end is a lamp (not daylight); no tall Ferrow; "church service" replaced by "hearing" (no churches in the canon).
- ch.21: Ramp post at the head of the Ramp (Terrace 4 end). ch.25: Ferrow's bun is in his bag beside the kettle (agrees with ch.20). ch.26: US spelling; one reel line. ch.27: "the bridge" planted so ch.28's hook lands. ch.28: Ferrow's voice, US spelling, cup line, repeated "someone has to" removed; eleven days beside the Well; tether is Fitch's boot. ch.29: Fitch's skipped numbers are fifteen and sixteen; circle holds Emrys and Sorrel only; belt years removed; hedge removed. ch.31: "honour" to "honor". ch.32: pole is a spear on a rack (no rifles); Fitch's "Bread given" callback restored; Hesper explains the relief gap. ch.33: "bather" and "limpet" removed (no sea or bathing in the canon). ch.36: expanded to 2,717 words, fewer "very". ch.37: stones named "since the Spiller", "six months", Hesper beat added. ch.39: the fourth mark is his mother, white tablecloth, unverified Stair line removed.
- Canon decisions made on Zia's behalf and recorded: ARC_TWO_DECISIONS.md (2026-12-19); falling stone cut loose by a Gift can hurt or kill (series CANON_LOCK.md, commit 09c4cee0, 2026-12-21).

## How this proofread works
Batches of five chapters, in order. Each chapter: read in full from the live file in a fresh clone; check pronouns, numbers against neighbouring chapters and the ledgers, who is where and who holds what, days and counts (Deep Ache table in BEAT_MAP.md), names against APPROVED_NAMES.txt, Gift and Reserve rules, and the style bans in WRITER_RULES.md; fix, push, verify the pushed text, stamp here in the same turn; facts that a chapter sets are added to the newest LEDGER part. At the end of the session the board and this log are updated and any claim not finished is released.

## Stamps

ch.06 READ FIXED VERIFIED (commit 3f711390, 2026-12-22 IST, third Zia chat session). Read in full from the live file against ch.1 to 5 and Books 1 to 4. Fixed: three similes with no precedent in Books 1 to 4 (a "wagon spring" now a cart spring, "water over a weir" now through a drain, a "bad harp" now a humming wire) and one narration contraction. Checked and left: the Speaker's "Ask me again in a week" (ch.4), the four white faces on the ledge, Cindra's ninety-fathom line against seventy-one knots and the sixty-fathom shortfall, Dross's formal "I should like that written" (formal speaker, Book 3), the Draft that will not end (Thin heavy), Anselm's stone with four marks, the Spiller first named here.

## Open items (nothing is closed until it is stamped)
(none yet)
