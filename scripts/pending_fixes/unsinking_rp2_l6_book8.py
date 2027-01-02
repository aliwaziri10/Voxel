B = "novels/the-unsinking-book-8/"
S = "novels/the-unsinking-series/"
E = """07|For a long while my aunt looked|For some moments my aunt looked
10|looking at the frame for a long time.|looking at the frame.
14|He looked a long time at what|He stared at what
16|at his hands for a long while, and|at his hands, and
17|I waited quite a long while, with|I waited, with
18|For a long while there was nothing|Mile after mile there was nothing
20|did not speak for a long moment.|did not speak at once.
21|She had the words very nearly.|She nearly had the words.
22|She listened for a long while before|She listened closely before
22|it was in a very small voice|it was in a small voice
24|There was a very long pause.|There was a long pause.
24|thought about it for a long while, or else|thought about it, or else
24|They were very poor wedges.|They were poor wedges.
24|came one at a time, very carefully, as|came one at a time, carefully, as
25|He looked for a long while, as though|He looked and looked, as though
25|It took him a long while and it hurt him|It was slow work and it hurt him
25|she said that she very nearly told him|she said that she nearly told him
25|his hips were very nearly clear|his hips were all but clear
27|looked at Fitch for a long while, at the size|looked Fitch over, at the size
27|I sent the question up. It was a long while coming down|I sent the question up. It was slow coming down
27|the noise had become very great|the noise had grown great
27|the thing went off very quickly.|the thing went off quickly.
28|put his palms to the stone very willingly.|put his palms to the stone willingly.
28|stepped over it very neatly,|stepped over it neatly,
28|Then he got up, very red,|Then he got up, red in the face,
33|from one end to the other, very slowly,|from one end to the other, slowly,
33|The Counting Man had been a long while with|The Counting Man had been busy with
34|turning very slowly, over our heads|turning slowly, over our heads
35|Fitch looked at me for a long moment.|Fitch gave me a hard look.
37|She was a long while in answering,|She was slow to answer,
38|by daylight it took her a long while,|by daylight it was slow work for her,
40|Lucan turned it over for a long while and then|Lucan turned it over and over and then"""
done, missed = 0, []
for line in E.split("\n"):
    n, old, new = line.split("|")
    p = B + "chapters/chapter_%s.md" % n
    s = open(p, encoding="utf-8").read()
    if s.count(old) == 1:
        open(p, "w", encoding="utf-8").write(s.replace(old, new))
        done += 1
    else:
        missed.append(n + ": " + old)
with open(S + "SECOND_PASS.md", "a", encoding="utf-8") as f:
    f.write("\n2027-01-02, L6 on Book 8: counted all 40 chapters, thinned bunched 'very' and 'a long while/moment/time' (%d changes; not matched: %s). Negative parallelisms, 'as though' and 'said nothing' were counted but not yet read in context.\n" % (done, "; ".join(missed) or "none"))
