#!/usr/bin/env python3
"""
make_live_state.py: writes LIVE_STATE.md, a plain-text snapshot of the repo.

Run automatically by .github/workflows/live-state.yml after every push.
No AI, no API key, no cost. It only reads git history and file names, so it
cannot forget to update and cannot be wrong about what was pushed.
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
        if not chapter_numbers:
            check = "no chapters here"
        elif not notes:
            check = "NO HANDOFF OR STATUS FILE in this folder"
        elif chapter_time > notes_time:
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


def old_name_paths():
    hits = []
    for line in run(["git", "ls-files"]).splitlines():
        if OLD_NAME in re.sub(r"[ _]", "-", line.lower()):
            hits.append(line)
    return hits


def main():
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


if __name__ == "__main__":
    main()
