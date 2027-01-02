#!/usr/bin/env python3
# Zia's order 2027-01-02: vary "onto" across The Unsinking, keep a few, keep meaning.
import re, glob, hashlib
files = sorted(glob.glob("novels/the-unsinking-book-*/chapters/chapter_*.md"))
T = {f: open(f, encoding="utf-8").read() for f in files}
def h(): return hashlib.sha256("".join(T[f] for f in files).encode()).hexdigest()[:16]
assert h() == "32ace7f23fc163f8"
rows = [(f, m) for f in files for m in re.finditer(r"\b(?:onto|on to)\b", T[f])]
assert len(rows) == 292
def s(x): return {int(i) for i in x.split()}
to = s("16 55 129 161 211 0 55 56 59 75 88 89 112 119 123 130 147 150 153 165 170 181 196 201 203 230 247 253 277")
over = s("108 127 172 208 219 280 290")
special = {44: "out on", 45: "up on", 220: "up", 13: "at", 114: "into", 133: "on to", 173: "up on", 178: "over", 282: "into", 249: "down on"}
keep = s("2 14 17 40 50 63 70 72 92 105 136 152 160 163 164 244 256 272")
idiom = s("202 205 227 278 283 1 28 34 35 36 46 49 54 57 71 80 81 84 95 96 102 106 111 121 122 124 125 126 131 132 137 140 151 159 166 171 176 177 179 180 183 184 185 186 187 188 192 194 195 197 206 209 212 215 216 217 222 232 233 234 235 238 239 240 251 252 255 259 260 263 264 266 267 276 281 284 285 288")
new = {}
for i, (f, m) in enumerate(rows):
    if i in keep or i in idiom:
        continue
    new.setdefault(f, []).append((m.start(), m.end(), special.get(i) or ("to" if i in to else "over on" if i in over else "on")))
for f, l in new.items():
    t = T[f]
    for a, b, w in reversed(l):
        t = t[:a] + w + t[b:]
    T[f] = t
assert h() == "d02ed5914b21c8d6"
for f in new:
    open(f, "w", encoding="utf-8").write(T[f])
with open("novels/the-unsinking-series/SECOND_PASS.md", "a", encoding="utf-8") as out:
    out.write("""
## Stamp: 2027-01-02 IST, 'onto' across Books 1 to 8 (Zia's order)
196 uses of 'onto' or 'on to' reworded (mostly to 'on' or 'to'). 19 'onto' kept on purpose. Idioms ('hold on to', 'hang on to', 'went on to') left as they were. This replaces the earlier rule of changing movement 'on to' to 'onto': do not change these back. Books 1 to 4 KDP files are older than the chapters and need rebuilding.
""")
