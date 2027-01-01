B = "novels/the-unsinking-book-8/"
S = "novels/the-unsinking-series/"
def swap(p, old, new):
    s = open(p, encoding="utf-8").read()
    assert s.count(old) == 1, (p, old)
    open(p, "w", encoding="utf-8").write(s.replace(old, new))
def add(p, t):
    open(p, "a", encoding="utf-8").write(t)
c = B + "chapters/chapter_%d.md"
swap(c % 36, '"I were big before," said Fitch. "Before', '"I were big before," he went on. "Before')
swap(c % 38, "There was a girl of thirteen, and", "There was a small girl, and")
swap(c % 38, "Fitch raised his face from the plate", "Fitch lifted his head from the plate")
swap(c % 39, "held out her hand for the line. That left Fitch.", "held out her hand for the line. Sorrel took it to her. That left Fitch.")
p = S + "SECOND_PASS.md"
swap(p, "|---|---|---|---|---|\n", "|---|---|---|---|---|\n"
 "| B8 ch.36 | L2 | 'said Fitch' twice running, reads as a second speaker | 'he went on' | CLOSED |\n"
 "| B8 ch.38 | L2 | 'a girl of thirteen' (Sorrel's age is never on the page) | 'a small girl' | CLOSED |\n"
 "| B8 ch.38 | L2 | 'raised his face from the plate' but Fitch is 'still on his back' | 'lifted his head' | CLOSED |\n"
 "| B8 ch.39 | L2 | 'Sorrel came back over the wall' though she had never gone over | added 'Sorrel took it to her.' | CLOSED |\n"
 "| B8 ch.39 | L2 | checked: Clay Band worn 'since the autumn that he was sixteen' (Clay passed in Book 2) | none | KEPT |\n")
swap(p, "\n\n## Findings", "\n| 2027-01-01 | L2 PHYSICAL | Book 8 ch.36 to 40, read last to first | 4 faults fixed (ch.36, ch.38 two, ch.39). ch.37 and 40: none found |\n\n## Findings")
swap(p, "L2 on Book 8 ch.36 to 40, then 31 to 35, and so on backwards.", "L2 on Book 8 ch.31 to 35, then 26 to 30, and so on backwards. Claim first.")
add(B + "PROOFREAD_LOG_2.md", "\n## 2027-01-01 IST, second pass RP2, lens L2 PHYSICAL (ch.40 back to ch.36)\nch.40 RP2-L2 READ. No change.\nch.39 RP2-L2 READ. FIXED: Sorrel 'came back' over a wall she had not crossed.\nch.38 RP2-L2 READ. FIXED: Sorrel's age removed from the page; Fitch face down while on his back.\nch.37 RP2-L2 READ. No change.\nch.36 RP2-L2 READ. FIXED: doubled 'said Fitch'.\n")
add(S + "PROOFREAD_STATUS.md", "- 2027-01-01 IST: RP2 claim on Book 8 ch.36 to 40 DONE and released. Next OPEN for RP2: Book 8 ch.31 to 35.\n")
