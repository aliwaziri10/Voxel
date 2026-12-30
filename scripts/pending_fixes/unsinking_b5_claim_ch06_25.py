import pathlib, sys
S = pathlib.Path("novels/the-unsinking-series")
L = pathlib.Path("novels/the-unsinking-book-5/PROOFREAD_LOG.md")
notes = {
 6: "lantern count logic (we go on 'Go', till eighty).", 7: "", 8: "", 9: "",
 10: "harp simile; Loam Stone matched to Book 1 (gray, table height, cracked; Emrys had sat there three springs).",
 11: "Ferrow is a former Examiner; the notice; station simile.", 12: "post box simile; 'Stenciled' to 'Painted'.",
 13: "days since the mill.", 14: "cord already handed back.", 15: "Warden count; line order on the Stair.",
 16: "Tarn's boy comes down the ramp; the Speaker, not Linnea, inked Dross's name; Ferrow back on the Shelf.",
 17: "", 18: "repeated line; three failed Rites; where Linnea said 'Don't lift'; the Stair callback.",
 19: "Old Wall heard of for one day; 'tallest of us'.", 20: "rope order (Linnea then Lucan); Dross's pace count; Ferrow's distance.",
 21: "'first laugh in a week'.", 22: "Haskell never gave the hauler's answer.",
 23: "they reach the Fifth in the afternoon (ch.24 has Ferrow there since noon).", 24: "station simile.", 25: "",
}
lines = []
for ch, note in notes.items():
    commit = "6b5929f" if (ch <= 9 or 11 <= ch <= 15) else "59116aa"
    if note:
        lines.append(f"ch.{ch:02d} READ FIXED VERIFIED (commit {commit}, 2026-12-31 IST, Claude chat with Zia). Fixed: {note}")
    else:
        lines.append(f"ch.{ch:02d} READ (2026-12-31 IST, Claude chat with Zia; live text at {commit}). No change.")
t = L.read_text(encoding="utf-8")
head = "\n## Open items"
if t.count(head) != 1:
    sys.exit("log: heading not found once")
block = "\n\n### Read-through of 2026-12-31 IST, ch.6 to 25 (read in full from the live files; facts script run; not a full CROSS_BOOK_FACTS.md check)\n" + "\n".join(lines) + "\n"
L.write_text(t.replace(head, block + head), encoding="utf-8")
B = S / "PROOFREAD_STATUS.md"
b = B.read_text(encoding="utf-8")
mark = "## Claim and takeover lines (newest first)\n"
if b.count(mark) != 1:
    sys.exit("board: heading not found once")
claim = "- 2026-12-31 IST: CLAIM (Claude, chat with Zia; Zia's order: keep fixing, push, and claim everything proofread). Book 5 ch.6 to 25, read in full, fixed, pushed and stamped in the Book 5 PROOFREAD_LOG.md (over the five-chapter limit of Rule 4 on Zia's order). Ch.1 to 5 were read by another session (READTHROUGH_LOG.md). Ch.26 to 40 are OPEN for this pass.\n"
B.write_text(b.replace(mark, mark + claim), encoding="utf-8")
