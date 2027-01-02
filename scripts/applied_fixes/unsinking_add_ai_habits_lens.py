def add(p, t):
    s = open(p, encoding="utf-8").read()
    assert t.strip().split("\n")[0] not in s, p
    open(p, "w", encoding="utf-8").write(s.rstrip("\n") + "\n" + t)
add("novels/HUMAN_WRITING.md", """
## Added from Wikipedia's "Signs of AI writing" (checked 2027-01-02)

Source: Wikipedia's field guide for editors, read through secondary summaries (the full guide page was not opened). It warns that no single sign proves anything, and that stripping surface signs does not cure weak writing. The list changes as models change, so look again every few months.

- **Inflated meaning.** A plain event said to mark, prove or stand for something larger. Let the event stand.
- **Sales-brochure description.** Praise words where a seen detail belongs.
- **Wider negative parallelism.** Also catch it split over two sentences ("It was not X. It was Y.") and in threes ("No X, no Y, only Z").
- **Vague sources.** "People said", "it was known", with nobody named, unless the vagueness is the point.
- **Habits of our own books, from counts.** "very", "a long while", "as though", "said nothing", "it was not X. It was Y". Thin them where they bunch up. Keep them where the narrator's voice needs them; never replace by search alone.
""")
add("novels/the-unsinking-series/SECOND_PASS.md", """
## Added 2027-01-02: lens L6 AI HABITS
Read against novels/HUMAN_WRITING.md, including its Wikipedia section. Do it in the same read as the other lenses, from Book 7 ch.40 back. Book 8 stamps made before this date do NOT include L6, so Book 8 still needs it. Change only where habits bunch up and the change keeps the narrator's voice.
""")
