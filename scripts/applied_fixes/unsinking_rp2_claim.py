def add(p, t):
    open(p, "a", encoding="utf-8").write(t)
add("novels/the-unsinking-series/PROOFREAD_STATUS.md", "\n- 2027-01-01 07:30 IST: CLAIM, second pass RP2 (chat with Zia, on his order), Book 8 ch.36 to 40, lens L2 PHYSICAL. Method and ledger: SECOND_PASS.md. Not touching the Book 1 ch.21 to 40 claim. Stale after 12 hours with no stamp.\n")
p = "novels/the-unsinking-series/HANDOFF.md"
s = open(p, encoding="utf-8").read()
s = s.replace("\n", "\n\n**SECOND PASS RUNNING (2027-01-01): read SECOND_PASS.md in this folder for the method, ledger and next step.**\n", 1)
open(p, "w", encoding="utf-8").write(s)
