import re, glob
S = "novels/the-unsinking-series/"
B = "novels/the-unsinking-book-8/"
def swap(p, old, new):
    s = open(p, encoding="utf-8").read()
    assert s.count(old) == 1, (p, old)
    open(p, "w", encoding="utf-8").write(s.replace(old, new))
def add(p, t):
    open(p, "a", encoding="utf-8").write(t)
swap(B + "chapters/chapter_31.md", "watched anything so slowly.", "watched anything go so slowly.")
PAIRS = [("draught", "draft"), ("offence", "offense"), ("afterwards", "afterward"), ("half way", "halfway"), ("for ever", "forever")]
for f in sorted(glob.glob("novels/the-unsinking-book-*/chapters/chapter_*.md")):
    s = t = open(f, encoding="utf-8").read()
    for a, b in PAIRS:
        t = re.sub(r"\b([%s%s])%s\b" % (a[0], a[0].upper(), a[1:]), lambda m: m.group(1) + b[1:], t)
    if t != s:
        open(f, "w", encoding="utf-8").write(t)
p = S + "SECOND_PASS.md"
swap(p, "|---|---|---|---|---|\n", "|---|---|---|---|---|\n"
 "| B8 ch.31 | L4 | 'I have not often watched anything so slowly' (says the watching was slow) | 'anything go so slowly' | CLOSED |\n"
 "| B6 to B8 | L5 | draught, offence, afterwards, half way, for ever (series is American: draft, offense, afterward, halfway, forever) | changed in every chapter that had them | CLOSED |\n")
swap(p, "\n\n## Findings", "\n| 2027-01-01 | L2, L4, L5 | Book 8 ch.31 to 35 | 1 sentence fault (ch.31); spellings fixed. No other faults found |\n| 2027-01-01 | L5 SPELLING (listed words only) | all 320 chapters | American forms applied. Not a full copyedit |\n\n## Findings")
swap(p, "L2 on Book 8 ch.31 to 35, then 26 to 30, and so on backwards. Claim first.", "L2, L4, L5 on Book 8 ch.26 to 30, then 21 to 25, and so on backwards. Claim first.")
add(B + "PROOFREAD_LOG_2.md", "\n## 2027-01-01 IST, second pass RP2, lenses L2, L4, L5 (ch.35 back to ch.31)\nch.35 RP2 READ. No change.\nch.34 RP2 READ. No change.\nch.33 RP2 READ. FIXED: spelling (draught).\nch.32 RP2 READ. No change beyond series spelling.\nch.31 RP2 READ. FIXED: 'watched anything so slowly'; series spelling.\n")
add(S + "PROOFREAD_STATUS.md", "- 2027-01-01 IST: RP2 Book 8 ch.31 to 35 DONE and stamped (claim line filed with the stamp, not before; no other claim on these chapters). No claim held. Next OPEN for RP2: Book 8 ch.26 to 30.\n")
