#!/usr/bin/env python3
"""Apply one Keel and Comb chapter patch safely.

Run from novels/larkmere-book-3 (the Actions workflow does this):
    python3 -I tools/apply_patch.py patches/pending/NAME.md

A patch is a small text file. It replaces re-sending a whole chapter.

    chapter: 2
    blob: <git blob sha of chapters/chapter_02.md as read, at least 7 characters>
    note: one line saying what the beat is
    allow-over: yes        (optional, lets a chapter pass 3,000 words)
    ---
    @after: <start of the one paragraph to insert after>
    <new paragraph(s), blank line between paragraphs>
    @before: <start of the one paragraph to insert before>
    <new paragraph(s)>
    @replace: <exact old text, one line, must occur once in the chapter>
    @with: <new text; may continue on the following lines>

Safety: refuses if the chapter changed since it was read (blob), if an anchor does not
match exactly once, if the strict items of tools/check_chapter.py get worse, if the
chapter passes 3,000 words, or if the new text has markdown. On success it writes the
chapter, adds a stamp line to canon/REVIEW_LOG.md, and moves the patch to applied/.
On failure the chapter is untouched and the patch moves to failed/. A report is always
written to patches/reports/.
"""
import ast
import datetime
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BOOK = Path(__file__).resolve().parent.parent
CHECKER = BOOK / "tools" / "check_chapter.py"
ALLOWED_CAPS = {"Bryony", "Ewan", "Tobiah", "Ottoline", "Abel", "Trent", "Larkmere", "Marrick",
                "Rise", "Fairlie", "Heron", "Net", "Sheds", "Honey", "House", "Water", "Far",
                "Shore", "Lantern", "Street", "Leaving", "Jar", "I"}
TELLS = ["level", "flat", "the way", "did not ask", "did not look", "pink", "green", "breath through"]


def blob_sha(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def split_paras(text):
    return text.rstrip("\n").split("\n\n")


def join_paras(paras):
    return "\n\n".join(paras) + "\n"


def parse_patch(raw):
    lines = raw.replace("\r\n", "\n").split("\n")
    header = {}
    i = 0
    while i < len(lines) and lines[i].strip() != "---":
        if ":" in lines[i]:
            k, v = lines[i].split(":", 1)
            header[k.strip().lower()] = v.strip()
        i += 1
    if i >= len(lines):
        raise ValueError("the header must end with a line containing only ---")
    ops, cur = [], None
    for line in lines[i + 1:]:
        m = re.match(r"^@(after|before|replace|with):[ ]?(.*)$", line)
        if m:
            cur = {"op": m.group(1), "arg": m.group(2).rstrip(), "body": []}
            ops.append(cur)
        elif cur is not None:
            cur["body"].append(line)
    for o in ops:
        o["body"] = "\n".join(o["body"]).strip("\n")
    if not ops:
        raise ValueError("no operations in the patch")
    return header, ops


def apply_ops(text, ops):
    inserted = []
    i = 0
    while i < len(ops):
        o = ops[i]
        if o["op"] in ("after", "before"):
            if not o["arg"] or not o["body"]:
                raise ValueError("@%s needs an anchor and new text" % o["op"])
            paras = split_paras(text)
            hits = [k for k, p in enumerate(paras) if p.startswith(o["arg"])]
            if len(hits) != 1:
                raise ValueError("anchor matched %d paragraphs: %r" % (len(hits), o["arg"][:70]))
            k = hits[0] + (1 if o["op"] == "after" else 0)
            paras[k:k] = o["body"].split("\n\n")
            text = join_paras(paras)
            inserted.append(o["body"])
            i += 1
        elif o["op"] == "replace":
            if o["body"]:
                raise ValueError("@replace takes its old text on one line")
            if i + 1 >= len(ops) or ops[i + 1]["op"] != "with":
                raise ValueError("@replace must be followed by @with")
            old = o["arg"]
            w = ops[i + 1]
            new = "\n".join(x for x in (w["arg"], w["body"]) if x != "")
            if not old or text.count(old) != 1:
                raise ValueError("@replace text matched %d times: %r" % (text.count(old), old[:70]))
            text = text.replace(old, new)
            inserted.append(new)
            i += 2
        else:
            raise ValueError("@with without a @replace before it")
    return text, inserted


def run_checker(path):
    out = subprocess.run([sys.executable, "-I", str(CHECKER), str(path)],
                         capture_output=True, text=True, check=True).stdout
    s = {}
    m = re.search(r"em dashes: (\d+) en dashes: (\d+)", out)
    s["dashes"] = int(m[1]) + int(m[2])
    s["digits"] = int(re.search(r"digits in body: (\d+)", out)[1])
    s["banned words"] = ast.literal_eval(re.search(r"^banned words: (.*)$", out, re.M)[1])
    s["the specific"] = int(re.search(r"^the specific / the kind of: (\d+)", out, re.M)[1])
    s["banned names"] = ast.literal_eval(re.search(r"^banned-name substrings: (.*)$", out, re.M)[1])
    s["stock phrases"] = ast.literal_eval(re.search(r"^stock/tell phrases: (.*)$", out, re.M)[1])
    s["planning words"] = ast.literal_eval(re.search(r"^planning words: (.*)$", out, re.M)[1])
    s["british"] = ast.literal_eval(re.search(r"^british/gray check: (.*)$", out, re.M)[1])
    s["quotes ok"] = re.search(r"straight quotes ok: (\w+)", out)[1] == "True"
    s["words"] = int(re.search(r"^words: (\d+)", out, re.M)[1])
    return s


def worse(before, after):
    bad = []
    for k in ("dashes", "digits", "the specific"):
        if after[k] > before[k]:
            bad.append("%s: %d to %d" % (k, before[k], after[k]))
    for k in ("banned words", "banned names"):
        for w, c in after[k].items():
            if c > before[k].get(w, 0):
                bad.append("%s: %s %d to %d" % (k, w, before[k].get(w, 0), c))
    for k in ("stock phrases", "planning words", "british"):
        new = set(after[k]) - set(before[k])
        if new:
            bad.append("%s: %s" % (k, sorted(new)))
    if before["quotes ok"] and not after["quotes ok"]:
        bad.append("curly quotes introduced")
    return bad


def tokens(s):
    return re.findall(r"[a-z']+", s.lower())


def warnings(original, inserted_blocks):
    warn = []
    ins = "\n\n".join(inserted_blocks)
    low = ins.lower()
    for t in TELLS:
        n = low.count(t)
        if n:
            warn.append("habit word in new text: %r x%d" % (t, n))
    orig_tok, ins_tok = tokens(original), tokens(ins)
    grams = {tuple(orig_tok[k:k + 5]) for k in range(len(orig_tok) - 4)}
    echoes = {" ".join(ins_tok[k:k + 5]) for k in range(len(ins_tok) - 4)
              if tuple(ins_tok[k:k + 5]) in grams}
    if echoes:
        warn.append("new text repeats 5-word runs already in the chapter: %s" % sorted(echoes)[:4])
    caps = set()
    for sent in re.split(r"(?<=[.!?])\s+", ins.replace("\n", " ")):
        for m in re.finditer(r"[A-Za-z']+", sent):
            w = m.group(0)
            if m.start() == 0 or sent[m.start() - 1] == '"':
                continue
            if w[0].isupper() and w.strip("'") not in ALLOWED_CAPS:
                caps.add(w)
    if caps:
        warn.append("capitalized words not on the cast or place list: %s" % sorted(caps))
    return warn


def ist_now():
    now = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=5, minutes=30)
    return now.strftime("%Y-%m-%d %H:%M IST")


def add_stamp(line):
    p = BOOK / "canon" / "REVIEW_LOG.md"
    t = p.read_text(encoding="utf-8")
    marker = "\n## OPEN FOR ZIA"
    head, sep, tail = t.partition(marker)
    if sep:
        t = head.rstrip("\n") + "\n" + line + "\n" + sep + tail
    else:
        t = t.rstrip("\n") + "\n" + line + "\n"
    p.write_text(t, encoding="utf-8")


def finish(patch, name, ok, lines):
    rep = BOOK / "patches" / "reports"
    rep.mkdir(parents=True, exist_ok=True)
    (rep / (name + ".txt")).write_text("\n".join(lines) + "\n", encoding="utf-8")
    dest = BOOK / "patches" / ("applied" if ok else "failed")
    dest.mkdir(parents=True, exist_ok=True)
    shutil.move(str(patch), str(dest / patch.name))
    print("\n".join(lines))
    return 0 if ok else 1


def main():
    patch = Path(sys.argv[1]).resolve()
    name = patch.stem
    lines = ["patch: %s" % patch.name, "time: %s" % ist_now()]
    try:
        header, ops = parse_patch(patch.read_text(encoding="utf-8"))
        num = int(header["chapter"])
        chap = BOOK / "chapters" / ("chapter_%02d.md" % num)
        data = chap.read_bytes()
        have = blob_sha(data)
        want = header.get("blob", "")
        lines.append("chapter: %d  blob now: %s  blob expected: %s" % (num, have[:8], want[:8] or "none"))
        if len(want) < 7 or not have.startswith(want.lower()):
            raise ValueError("the chapter changed since the patch was written, or no blob was given")
        original = data.decode("utf-8")
        new_text, inserted = apply_ops(original, ops)
        if [x for x in inserted if re.search(r"\*\*|`|^#", x, re.M)]:
            raise ValueError("markdown in the new text")
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d) / "before.md", Path(d) / "after.md"
            a.write_text(original, encoding="utf-8")
            b.write_text(new_text, encoding="utf-8")
            sb, sa = run_checker(a), run_checker(b)
        lines.append("words: %d to %d" % (sb["words"], sa["words"]))
        problems = worse(sb, sa)
        if sa["words"] > 3000 and header.get("allow-over", "").lower() != "yes" and sa["words"] > sb["words"]:
            problems.append("chapter would pass 3,000 words")
        for w in warnings(original, inserted):
            lines.append("WARNING: " + w)
        if sa["words"] < 2300:
            lines.append("NOTE: still under 2,300 words")
        if problems:
            lines.append("STATUS: FAILED, chapter untouched")
            lines += ["  " + x for x in problems]
            return finish(patch, name, False, lines)
        chap.write_text(new_text, encoding="utf-8")
        after_sha = blob_sha(new_text.encode("utf-8"))
        lines.append("blob after: %s" % after_sha)
        lines.append("STATUS: APPLIED, strict items clean")
        add_stamp("- ch.%d EXPANDED %s (patch %s): %d to %d words; %s; checker strict items clean; blob %s."
                  % (num, ist_now(), patch.name, sb["words"], sa["words"], header.get("note", "no note"), after_sha[:8]))
        return finish(patch, name, True, lines)
    except Exception as e:
        lines.append("STATUS: FAILED, chapter untouched")
        lines.append("  %s: %s" % (type(e).__name__, e))
        return finish(patch, name, False, lines)


if __name__ == "__main__":
    sys.exit(main())
