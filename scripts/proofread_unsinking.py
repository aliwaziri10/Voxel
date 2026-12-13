#!/usr/bin/env python3
"""The Unsinking, Books 1 to 4: natural contractions for readers aged 10 to 18.
All speech and narration. Never touches italics (notes, logs, letters), headings,
word-counting paragraphs or the knock phrase "it is I". Safe to run twice."""
import re, pathlib

COUNTS = re.compile(r"\b(?:one|two|three|four|five|six|seven|eight|nine|ten|single|first|last|next)\s+(?:\w+\s+)?words?\b|\bfewest words\b", re.I)
NOT = {"did not":"didn't","do not":"don't","does not":"doesn't","was not":"wasn't","were not":"weren't",
 "could not":"couldn't","would not":"wouldn't","should not":"shouldn't","is not":"isn't","are not":"aren't",
 "had not":"hadn't","has not":"hasn't","have not":"haven't","will not":"won't","cannot":"can't","must not":"mustn't"}
TAG = {"is it not":"isn't it","is he not":"isn't he","is she not":"isn't she","are you not":"aren't you",
 "do you not":"don't you","did you not":"didn't you","will you not":"won't you","would you not":"wouldn't you"}
BE = {"I am":"I'm","it is":"it's","that is":"that's","there is":"there's","he is":"he's","she is":"she's",
 "you are":"you're","we are":"we're","they are":"they're","I will":"I'll","you will":"you'll","we will":"we'll",
 "they will":"they'll","it will":"it'll","I would":"I'd","you would":"you'd"}
HAVE = {"I have":"I've","you have":"you've","we have":"we've","they have":"they've"}
PART = r"(?:been|got|never|not|always|already|only|just|seen|heard|had|done|read|told|found|come|gone|made|given|taken|known|brought|kept|left|said|thought|\w{3,}ed)\b"
# a contraction is wrong where the verb carries the stress: "how cold it is today", "what you are"
STRESS = re.compile(r"\b(?:how|what|where|whatever|wherever|who|as|than)\b[^,.;:!?\"“”]*$", re.I)

def case(old, new):
    return new[0].upper() + new[1:] if old[0].isupper() else new

# quoted Book wording and notices read aloud stay formal
KEEP = ["matter of the weights you carry is not before the hall",
 "Wherever the Book says he, it is to be read as whoever", "but only that it is true",
 "It is for the safety of all", "Em, do not. *Do not.*", "because you will it to",
 "Would you have had me come round", "nobody in it will be asked",
 "It is not my shed", "What would you have told me", "Who is told", "One who is no Delver", "WHAT IS THERE", "what is there"]
KEEP_PARAGRAPH = ["who is not a Delver", "\"The sitting is lost,\""]

def swap(text, table, after="", guard=False):
    for a, b in table.items():
        def sub(m, b=b):
            if guard and STRESS.search(m.string[:m.start()]):
                return m[0]
            if guard:
                before, rest = m.string[:m.start()], m.string[m.end():]
                if re.search(r"\b(?:here|there|so|all|only|everything|nothing|of|in|tied|whoever)\s+$", before, re.I):
                    return m[0]
                if re.match(r"\s+(?:now|again|today|tonight|than|or)\b", rest):
                    return m[0]
            return case(m[0], b)
        pat = r"\b(?:%s|%s)\b" % (a, a[0].upper() + a[1:]) + after
        text = re.sub(pat, sub, text)
    return text

def contract(t):
    t = swap(t, TAG)
    t = swap(t, HAVE, after=r"(?= %s)" % PART, guard=True)
    t = swap(t, BE, after=r"(?= (?!I\b)[A-Za-z])", guard=True)
    t = re.sub(r"(^|[.!?\"“] )Let us\b", r"\1Let's", t)
    t = re.sub(r'(["“])Let us\b', r"\1Let's", t)
    return swap(t, NOT)

# second pass: "I have ever seen", "who is", "What is", "what I am doing"
PART2 = r"(?:(?:ever|never|just|only|already|also|since) )?(?:been|got|seen|heard|had|done|read|told|found|come|gone|made|given|taken|known|brought|kept|left|said|thought|put|burst|lost|swept|written|rewritten|spent|drawn|sworn|tied|felt|meant|caught|hung|run|lain|let|flown|sat|eaten|shown|worn|[a-z]{3,}ed)\b"
DOING = r"(?:afraid|doing|going|holding|called|handing|asked|about|thinking)\b"

def extra(t):
    for a, b in HAVE.items():
        t = re.sub(r"\b(?:%s|%s)\b(?= %s)" % (a, a[0].upper() + a[1:], PART2), lambda m, b=b: case(m[0], b), t)
    t = re.sub(r"\b([Ww]ho) is\b(?= [a-zA-Z])", r"\1's", t)
    t = re.sub(r'(^|["“] ?|[.?!] )What is\b(?= [a-zA-Z])', r"\1What's", t)
    for a, b in BE.items():
        t = re.sub(r"\b%s\b(?= %s)" % (a, DOING), lambda m, b=b: case(m[0], b), t)
    return t

def narration(p):
    # a paragraph that counts words: leave anything quoted exactly as it is
    bits = re.split(r'("[^"]*"|“[^”]*”)', p)
    return "".join(b if i % 2 else extra(contract(b)) for i, b in enumerate(bits))

def paragraph(p):
    counting = bool(COUNTS.search(p))
    if p.startswith(("#", "<!--")) or any(k in p for k in KEEP_PARAGRAPH):
        return p
    for i, k in enumerate(KEEP):
        p = p.replace(k, "\x00%d\x00" % i)
    bits = re.split(r"(\*[^*\n]+\*)", p)
    p = "".join(b if i % 2 else (narration(b) if counting else extra(contract(b))) for i, b in enumerate(bits))
    for i, k in enumerate(KEEP):
        p = p.replace("\x00%d\x00" % i, k)
    return p

report = ["# Unsinking natural-voice pass", ""]
for b in (1, 2, 3, 4):
    total = 0
    for f in sorted(pathlib.Path("novels/the-unsinking-book-%d/chapters" % b).glob("chapter_*.md")):
        old = f.read_text(encoding="utf-8")
        new = "\n".join(paragraph(p) for p in old.split("\n"))
        if new != old:
            total += len(re.findall(r"'", new)) - len(re.findall(r"'", old))
            f.write_text(new, encoding="utf-8")
    report.append("- Book %d: %d contractions added" % (b, total))
pathlib.Path("novels/the-unsinking-series/PROOFREAD_ALL_REPORT.md").write_text("\n".join(report) + "\n", encoding="utf-8")
print("\n".join(report))
