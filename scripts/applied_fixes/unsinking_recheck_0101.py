B="novels/the-unsinking-book-%d/"
def sub(b,f,a,c):
    p=B%b+f; s=open(p,encoding="utf-8").read()
    assert s.count(a)==1,(p,a); open(p,"w",encoding="utf-8").write(s.replace(a,c))
C="chapters/chapter_%s.md"
sub(1,C%"02","I didn't look at Lowell's list. I didn't have to. I could still see the other one, on the board at the gate, with the red line under my name. Nobody had scrubbed it off. In my head it had stopped","I didn't look at the list, which Lowell had pinned to a board beside the Stone. I didn't have to. My line was still there, in red, gone brown now as it dried. Nobody had scrubbed it off. It had stopped")
sub(1,C%"03","gone quiet, in the lull a yard gets between one cage and the next.","gone quiet in the way a yard does at the end of a long day.")
sub(1,C%"03","her Band catching the light","her Band catching the late light")
sub(1,C%"05","hopeful three times, three springs running,","hopeful twice, two springs running,")
sub(1,C%"05","I took that as a sign, because it never moved for anything that wasn't in earnest.","That was how I knew it had landed, because his face never changed for anything unless it was in earnest.")
sub(1,C%"08","an expression I hadn't known he owned.","an expression I hadn't seen on him in fifteen years.")
sub(1,C%"13","with the other candidates and my eyes shut","with a hundred candidates and my eyes shut")
sub(1,C%"19","my right palm laid on the cold metal","my left palm laid on the cold metal")
sub(4,C%"36",'\n"The list at the gate," I said. "Before the Rite. The red line under my name."\n\n"Mine." His eyes stayed on the floor. "Her son, at the Stone for the last time. I marked it so that I should not forget to watch you."\n',"")
sub(8,C%"19","a catch at the top, the two of them had been","a catch at the top. The two of them had been")
sub(1,"PROOFREAD_LOG.md","Red line (ch.1, ch.3): now answered in Book 4 ch.36, Ferrow drew it.","Red line: unresolved on purpose (series STATUS.md); the Book 4 ch.36 addition was removed.")
def add(b,f,t):
    open(B%b+f,"a",encoding="utf-8").write(t)
add(1,"PROOFREAD_LOG.md","\n2027-01-01 IST re-check: ch.2, 3, 5, 13 and one ch.8 line put back (not errors). ch.14 to 20 READ; ch.19 FIXED: practice palm is the left, as at the Stone.\n")
add(8,"PROOFREAD_LOG_2.md","\n## 2027-01-01 IST, ch.11 to 20 fault read (Claude, chat with Zia)\nREAD in full. ch.19 FIXED: two sentences run together. Others no change.\n")
