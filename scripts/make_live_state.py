#!/usr/bin/env python3
"""
make_live_state.py: writes LIVE_STATE.md, a plain-text snapshot of the repo.

Run automatically by .github/workflows/live-state.yml after every push.
No AI, no API key, no cost. It only reads git history and file names, so it
cannot forget to update and cannot be wrong about what was pushed.

It also keeps one machine-owned block (between the AUTO:CHAPTERS markers) in
the HANDOFF.md of each active the-unsinking-book-N folder (book 5 and up) and
in the series STATUS.md, so the chapter count, the highest chapter,
per-chapter word counts and the ledger files are always current no matter
which session or profile pushed. Only the text between the markers is
rewritten; everything else in those files is left alone. Books 1 to 4 are
frozen and their files are never touched. The files are staged here and the
workflow commits them together with LIVE_STATE.md.
"""
import datetime
import os
import re
import subprocess

OLD_NAME = "weight-of-the-sky"
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))


def run(args):
    result = subprocess.run(args, capture_output=True, text=True)
    return result.stdout.strip()


def last_commit_time(paths):
    """Newest commit time (unix seconds) that touched any of the paths."""
    if not paths:
        return 0
    out = run(["git", "log", "-1", "--format=%ct", "--"] + paths)
    return int(out) if out.isdigit() else 0


def fmt(ts):
    if not ts:
        return "never"
    return datetime.datetime.fromtimestamp(ts, IST).strftime("%Y-%m-%d %H:%M IST")


def recent_commits(count=15):
    out = run(["git", "log", "-80", "--format=%h|%ct|%s"])
    rows = []
    for line in out.splitlines():
        sha, ts, subject = line.split("|", 2)
        if subject.startswith("LIVE_STATE:"):
            continue
        rows.append((sha, int(ts), subject[:150]))
        if len(rows) == count:
            break
    return rows


def scan_novels():
    rows = []
    if not os.path.isdir("novels"):
        return rows
    for name in sorted(os.listdir("novels")):
        folder = os.path.join("novels", name)
        if not os.path.isdir(folder):
            continue
        chapter_numbers = set()
        chapter_paths = []
        for root, _dirs, files in os.walk(folder):
            for filename in files:
                match = re.match(r"chapter[_-]?(\d+)\.md$", filename, re.I)
                if match:
                    chapter_numbers.add(int(match.group(1)))
                    chapter_paths.append(os.path.join(root, filename))
        notes = [
            os.path.join(folder, f)
            for f in sorted(os.listdir(folder))
            if os.path.isfile(os.path.join(folder, f))
            and re.search(r"HANDOFF|STATUS", f, re.I)
        ]
        chapter_time = last_commit_time(chapter_paths)
        notes_time = last_commit_time(notes)
        ledgers = ledger_files(folder)
        ledger_time = last_commit_time(ledgers)
        if not chapter_numbers:
            check = "no chapters here"
        elif FROZEN_BOOKS.search(folder.replace(os.sep, "/")):
            check = "frozen, final"
        elif not notes:
            check = "NO HANDOFF OR STATUS FILE in this folder"
        elif ledgers and chapter_time > ledger_time:
            check = "LEDGER STALE: a chapter was pushed after the newest ledger file"
        elif not ledgers and chapter_time > notes_time:
            check = "STALE: chapters changed after the last handoff or status update"
        else:
            check = "ok"
        rows.append(
            {
                "folder": folder.replace(os.sep, "/"),
                "count": len(chapter_numbers),
                "highest": max(chapter_numbers) if chapter_numbers else 0,
                "chapter_time": chapter_time,
                "notes_time": notes_time,
                "check": check,
            }
        )
    return rows


AUTO_START = "<!-- AUTO:CHAPTERS:START -->"
AUTO_END = "<!-- AUTO:CHAPTERS:END -->"
FROZEN_BOOKS = re.compile(r"the-unsinking-book-[1-4]$")


def word_count(path):
    try:
        with open(path, encoding="utf-8") as handle:
            return len(handle.read().split())
    except OSError:
        return 0


def chapter_files(folder):
    found = {}
    for root, _dirs, files in os.walk(folder):
        for filename in files:
            match = re.match(r"chapter[_-]?(\d+)\.md$", filename, re.I)
            if match:
                found[int(match.group(1))] = os.path.join(root, filename)
    return found


def ledger_files(folder):
    return [
        os.path.join(folder, f)
        for f in sorted(os.listdir(folder))
        if os.path.isfile(os.path.join(folder, f)) and re.match(r"LEDGER", f, re.I)
    ]


def book_block(folder):
    chapters = chapter_files(folder)
    ledgers = ledger_files(folder)
    numbers = sorted(chapters)
    lines = [
        AUTO_START,
        "## Live chapter count (written by a script, never edit by hand)",
        "",
        "Rebuilt from the repo after every push by scripts/make_live_state.py, whichever",
        "session or profile pushed. If a hand-written line in this file disagrees with",
        "this block about chapter counts or files, this block is right.",
        "",
    ]
    if numbers:
        total = sum(word_count(chapters[n]) for n in numbers)
        gaps = [n for n in range(1, numbers[-1] + 1) if n not in chapters]
        lines.append(
            f"- Chapters on main: **{len(numbers)}** (highest: **{numbers[-1]}**), "
            f"{total:,} words in all."
        )
        lines.append(
            f"- Newest chapter file: `{chapters[numbers[-1]].replace(os.sep, '/')}` "
            f"(pushed {fmt(last_commit_time([chapters[numbers[-1]]]))})."
        )
        lines.append(
            "- Missing numbers below the highest: "
            + (", ".join(str(n) for n in gaps) if gaps else "none")
            + "."
        )
        chapter_time = last_commit_time(list(chapters.values()))
        ledger_time = last_commit_time(ledgers)
        if not ledgers:
            lines.append("- Ledger: NO LEDGER FILE in this folder.")
        elif chapter_time > ledger_time:
            lines.append(
                "- Ledger check: **LEDGER STALE.** A chapter was pushed after the newest "
                "ledger file. The next session must add the missing chapter facts and "
                "stamps before drafting."
            )
        else:
            lines.append("- Ledger check: ok (the newest ledger file is not older than the newest chapter).")
        if ledgers:
            lines.append(
                "- Ledger files: "
                + ", ".join(f"`{os.path.basename(p)}`" for p in ledgers)
                + ". New entries go in the newest part file."
            )
        lines += ["", "| Chapter | Words | Last pushed |", "|---|---|---|"]
        for n in numbers:
            lines.append(
                f"| {n} | {word_count(chapters[n]):,} | {fmt(last_commit_time([chapters[n]]))} |"
            )
    else:
        lines.append("- No chapter files in this folder yet.")
    lines.append(AUTO_END)
    return "\n".join(lines) + "\n"


def series_block():
    lines = [
        AUTO_START,
        "## Live chapter counts (written by a script, never edit by hand)",
        "",
        "Rebuilt from the repo after every push by scripts/make_live_state.py. If a",
        "hand-written line in this file disagrees with this table, this table is right.",
        "",
        "| Book folder | Chapters on main | Highest | Words | Newest chapter pushed |",
        "|---|---|---|---|---|",
    ]
    for name in sorted(os.listdir("novels")):
        if not re.match(r"the-unsinking-book-\d+$", name):
            continue
        folder = os.path.join("novels", name)
        chapters = chapter_files(folder)
        numbers = sorted(chapters)
        total = sum(word_count(chapters[n]) for n in numbers)
        newest = last_commit_time([chapters[numbers[-1]]]) if numbers else 0
        lines.append(
            f"| `{name}` | {len(numbers)} | {numbers[-1] if numbers else 0} | {total:,} | {fmt(newest)} |"
        )
    lines.append(AUTO_END)
    return "\n".join(lines) + "\n"


def write_block(path, block):
    if not os.path.isfile(path):
        return False
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    if AUTO_START in text and AUTO_END in text:
        head, rest = text.split(AUTO_START, 1)
        _old, tail = rest.split(AUTO_END, 1)
        new_text = head + block.rstrip("\n") + tail
    else:
        first, _sep, remainder = text.partition("\n")
        new_text = first + "\n\n" + block + "\n" + remainder.lstrip("\n")
    if new_text == text:
        return False
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(new_text)
    run(["git", "add", path])
    return True


def update_auto_blocks():
    changed = []
    if not os.path.isdir("novels"):
        return changed
    for name in sorted(os.listdir("novels")):
        if not name.startswith("the-unsinking-"):
            continue
        folder = os.path.join("novels", name)
        if not os.path.isdir(folder):
            continue
        if name == "the-unsinking-series":
            target = os.path.join(folder, "STATUS.md")
            if write_block(target, series_block()):
                changed.append(target)
        elif re.match(r"the-unsinking-book-\d+$", name) and not FROZEN_BOOKS.match(name):
            target = os.path.join(folder, "HANDOFF.md")
            if write_block(target, book_block(folder)):
                changed.append(target)
    return changed



def old_name_paths():
    hits = []
    for line in run(["git", "ls-files"]).splitlines():
        if OLD_NAME in re.sub(r"[ _]", "-", line.lower()):
            hits.append(line)
    return hits


def main():
    updated = update_auto_blocks()
    head_sha = run(["git", "rev-parse", "--short", "HEAD"])
    head_time = int(run(["git", "log", "-1", "--format=%ct"]) or 0)

    lines = [
        "# LIVE STATE (written by a script, never edit by hand)",
        "",
        "Every Claude session: read this file right after START_HERE.md. It is rebuilt",
        "automatically after every push, so it shows what is really in the repo now.",
        "If this file and a HANDOFF or STATUS file disagree, this file is right about",
        "files and chapter counts; the HANDOFF explains why and what comes next.",
        "",
        f"Built from commit `{head_sha}` ({fmt(head_time)}).",
        "",
        "## Old-name guard",
    ]

    hits = old_name_paths()
    if hits:
        lines.append(
            "WARNING: these files still use the old name `weight-of-the-sky`. "
            "Never push new work there. Move them into the matching `the-unsinking-*` folder."
        )
        lines.extend(f"- `{p}`" for p in hits[:40])
        if len(hits) > 40:
            lines.append(f"- ...and {len(hits) - 40} more")
    else:
        lines.append(
            "OK: no file or folder uses the old name. All work goes in `the-unsinking-*` folders."
        )

    lines += ["", "## Books and series folders", ""]
    lines.append("| Folder | Chapters | Highest | Chapters last pushed | Handoff/status last pushed | Check |")
    lines.append("|---|---|---|---|---|---|")
    for row in scan_novels():
        lines.append(
            f"| `{row['folder']}` | {row['count']} | {row['highest']} | "
            f"{fmt(row['chapter_time'])} | {fmt(row['notes_time'])} | {row['check']} |"
        )

    lines += ["", "## Last 15 pushes", ""]
    for sha, ts, subject in recent_commits():
        lines.append(f"- `{sha}` {fmt(ts)}: {subject}")

    with open("LIVE_STATE.md", "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")
    print("LIVE_STATE.md written")
    for path in updated:
        print("auto block updated:", path)


if __name__ == "__main__":
    main()
