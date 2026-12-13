#!/usr/bin/env python3
"""The Unsinking, all four books. One pass, safe to run twice.
1. Book 4: repairs to the first pass (formal notes, knock phrase, a bad "it's", three counted-word slips).
2. Books 1 to 3: the same contraction rules as Book 4 (narration, and casual speakers only).
   Italic text, headings, and paragraphs that count words are never touched.
3. Books 1 to 4: trims narration "very" down to about five per chapter (dialogue is never touched).
Writes novels/the-unsinking-series/PROOFREAD_ALL_REPORT.md."""
import re, pathlib

ROOT = pathlib.Path("novels")
FORMAL = (r"Linnea|Ferrow|Lowell|headmaster|Headmaster|Speaker|Dross|clerk|Clerk|voice|surgeon|Anselm|"
          r"Vey|Vask|Haskell|Tarn|Garrick|Brindle|Examiner|Reckoner|Auditor|Surveyor|Valcourt|Lucan|Perrin")
CASUAL = r"Fitch|Sorrel|Cindra|my aunt|Brannoch|said I\b|I said|Wyn"
PAIRS = {"did not": "didn't", "do not": "don't", "does not": "doesn't", "was not": "wasn't",
         "were not": "weren't", "could not": "couldn't", "would not": "wouldn't",
         "should not": "shouldn't", "is not": "isn't", "are not": "aren't", "had not": "hadn't",
         "has not": "hasn't", "have not": "haven't", "will not": "won't", "cannot": "can't"}
FOLLOWED = {"I am": "I'm", "it is": "it's", "that is": "that's", "there is": "there's"}
NOCONTRACT = set("in on of at for with by from into about than where what how as when while if whether which who why whom".split())
COUNTS = re.compile(r"\b(?:one|two|three|four|five|six|seven|eight|nine|ten|single|first|last|next)\s+(?:\w+\s+)?words?\b", re.I)


def keep_case(old, new):
    return new[0].upper() + new[1:] if old[0].isupper() else new


def contract(text):
    for a, b in PAIRS.items():
        text = re.sub(r"\b%s\b" % a, lambda m: keep_case(m[0], b), text, flags=re.I)
    for a, b in FOLLOWED.items():
        def sub(m, b=b, a=a):
            if a != "I am":
                prev = re.findall(r"(\w+)\s*$", m.string[:m.start()])
                if prev and prev[0].lower() in NOCONTRACT:
                    return m[0]
            return keep_case(m[0], b)
        text = re.sub(r"\b%s\b(?= [A-Za-z])" % a, sub, text, flags=re.I)
    return text


def paragraph(p):
    if p.startswith("#") or p.startswith("<!--") or COUNTS.search(p):
        return p
    out = []
    # split on quotes first, then on italics, so italics are never touched
    for i, seg in enumerate(re.split(r'("[^"]*")', p)):
        outside = " ".join(re.split(r'("[^"]*")', p)[0::2])
        casual = bool(re.search(CASUAL, outside)) and not re.search(FORMAL, outside)
        if i % 2 == 0 or casual:
            bits = re.split(r"(\*[^*\n]+\*)", seg)
            seg = "".join(b if b.startswith("*") and b.endswith("*") and len(b) > 2 else contract(b) for b in bits)
        out.append(seg)
    return "".join(out)


VERY_EXC = r"(?:same|first|last|end|edge|top|bottom|best|worst|moment|thing|day|night|least|most|much|well|little|few|next|middle|back|front|idea|sight|heart|door|point|word|one|man|woman|house|wall|room|top)\b"
CAP = 5


def trim_very(text):
    lines = text.split("\n")
    total = len(re.findall(r"\bvery\b", text, re.I))
    cands = []  # (line index, start, end) of "very " in narration only
    for li, line in enumerate(lines):
        if line.startswith("#"):
            continue
        pos = 0
        for k, seg in enumerate(re.split(r'("[^"]*")', line)):
            if k % 2 == 0:
                for m in re.finditer(r"(?<![.!?]\s)(?<!^)(?<!not )(?<!so )(?<!too )(?<!how )(?<!n't )\bvery (?!%s)" % VERY_EXC, seg):
                    cands.append((li, pos + m.start(), pos + m.end()))
            pos += len(seg)
    need = total - CAP
    if need <= 0 or not cands:
        return text
    need = min(need, len(cands))
    step = len(cands) / need
    pick = sorted({int(i * step) for i in range(need)})
    for idx in reversed(pick):
        li, s, e = cands[idx]
        lines[li] = lines[li][:s] + lines[li][e:]
    return "\n".join(lines)


# Book 4: repairs to the first pass (line text is the exact current text)
B4 = {
    8: [("It isn't a thing that happens by chance, and I'm not a man who believes in chance. I find that I'm curious how it was done.",
         "It is not a thing that happens by chance, and I am not a man who believes in chance. I find that I am curious how it was done."),
        ("Please don't trouble yourself to be out.", "Please do not trouble yourself to be out.")],
    25: [("the line with the fewest words in it's the one that costs you", "the line with the fewest words is the one that costs you")],
    31: [("*I didn't keep it. H. Ferrow.*", "*I did not keep it. H. Ferrow.*")],
    35: [("All is well, it's I, you may open.", "All is well, it is I, you may open."),
         ("the one that meant *it's I.*", "the one that meant *it is I.*")],
    36: [("I have never heard a man say two words more carefully.", "I have never heard a man say three words more carefully.")],
    37: [("I should like to hear the next four words again", "I should like to hear the next five words again")],
    38: [("She didn't go over.", "She did not go over."), ("that it's I. Three and one.", "that it is I. Three and one."),
         ("*Didn't.*", "*Did not.*")],
    39: [("*Note. It wants a walker. I don't know what it does with one.*", "*Note. It wants a walker. I do not know what it does with one.*")],
    40: [("*It's I.*", "*It is I.*")],
}

report = ["# Unsinking proofread, all four books (2026-12-14)", "", "Per chapter: words, contraction changes, 'very' removed.", ""]
for b in (1, 2, 3, 4):
    report.append("## Book %d" % b)
    for n in range(1, 41):
        f = ROOT / ("the-unsinking-book-%d" % b) / "chapters" / ("chapter_%02d.md" % n)
        if not f.exists():
            continue
        text = f.read_text(encoding="utf-8")
        before = text
        if b == 4:
            for old, new in B4.get(n, []):
                if old in text:
                    text = text.replace(old, new)
                elif new not in text:
                    report.append("- ch.%d: B4 FIX NOT FOUND: %s" % (n, old[:60]))
        else:
            text = "\n".join(paragraph(p) for p in text.split("\n"))
        v0 = len(re.findall(r"\bvery\b", text, re.I))
        text = trim_very(text)
        v1 = len(re.findall(r"\bvery\b", text, re.I))
        if text != before:
            f.write_text(text, encoding="utf-8")
        c = len(re.findall(r"n't\b|\b(?:I|it|that|there)'(?:m|s)\b", text))
        report.append("- ch.%02d: %d words, contractions now %d, very %d to %d" % (n, len(text.split()), c, v0, v1))
    report.append("")

(ROOT / "the-unsinking-series" / "PROOFREAD_ALL_REPORT.md").write_text("\n".join(report) + "\n", encoding="utf-8")

# Style line in the locked files that said "no contractions" (approved by Zia, 2026-12-14)
for p in ("the-unsinking-book-3/BEAT_MAP.md",):
    f = ROOT / p
    t = f.read_text(encoding="utf-8")
    t = t.replace("No em dashes, no contractions, no digits", "No em dashes, contractions in narration and casual speech (formal speakers do not contract), no digits")
    f.write_text(t, encoding="utf-8")
print("done")
