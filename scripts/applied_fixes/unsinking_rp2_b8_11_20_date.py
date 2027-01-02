#!/usr/bin/env python3
for path, old, new in [
    ("novels/the-unsinking-series/SECOND_PASS.md",
     "## Stamp: 2027-01-01 IST, Book 8 ch.11 to 20", "## Stamp: 2027-01-02 IST, Book 8 ch.11 to 20"),
    ("novels/the-unsinking-series/PROOFREAD_STATUS.md",
     "- 2027-01-01 IST: RP2 Book 8 ch.11 to 20 DONE", "- 2027-01-02 IST: RP2 Book 8 ch.11 to 20 DONE"),
]:
    text = open(path, encoding="utf-8").read()
    assert text.count(old) == 1, (path, old)
    open(path, "w", encoding="utf-8").write(text.replace(old, new))
