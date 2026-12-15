# START HERE: every Claude session reads this first

**Rule 0 (Zia, 2026-10-25): read `REPO_ACCESS_RULE.md` before any GitHub action. All work goes through the `aliwaziri10` account. Never read, write or push to `Wazzaboyzz/Voxel` or `adrian001234/upgraded-journey`. `aliwaziri10/Voxel` is a fork of `Wazzaboyzz/Voxel` and is the only live copy.**

**Rule 0b (Zia, 2026-10-27, after many days of failed runs): read `SECRETS_CHECK.md` and do its check EVERY session, before any run, test or API-key diagnosis. GitHub secrets do not copy to a fork: the live repo had no `NVIDIA_API_KEY`. Zia checks the secret NAMES at `https://github.com/aliwaziri10/Voxel/settings/secrets/actions`; Claude cannot see them. Never ask Zia to paste a key in chat.**

**Rule 0c (Zia, 2026-12-05): read `OPERATING_MANTRA.md` before EVERY task: think before you code, keep it simple, touch only what is required, do not stop until the goal is reached.**

**Rule 0d (Zia, 2026-12-08): the series is The Unsinking. The old name "The Weight of the Sky" has been removed from the repo; never create a file or folder with it. Read `LIVE_STATE.md` right after this file: a script rebuilds it after every push, so it shows what is really in the repo (chapter counts, last pushes, old-name guard, and a STALE flag when chapters were pushed after the last handoff). Before you end, update the `HANDOFF.md` or `STATUS.md` in the folder you worked in. If `LIVE_STATE.md` shows STALE for your folder, fixing that comes first. Zia must never have to explain what the previous session did.**

**Rule 0e (Zia, 2026-12-11, said many times before): NEVER tell Zia what is done, open, written, pushed or fixed from a HANDOFF, STATUS, LEDGER, a summary or your own memory. Those files go stale the moment the next profile pushes. Every status statement must come from the live repo read in THIS session: `LIVE_STATE.md`, the folder listing, the chapter files themselves, the commit you just made. Treat a HANDOFF or LEDGER as notes about WHY, never as proof of WHAT IS DONE. If a HANDOFF says "open" or "waiting", check the live repo for it first; another profile has probably done it. If something is genuinely open and you can do it, do it now, then report; do not announce a plan. Every fix must also be matched everywhere else the changed fact appears (other chapters, canon files, ledgers, beat maps, Book 1) in the same pass.**

**Rule 0f (Zia, 2026-12-12): NEVER answer in a rush. Before every answer, check each claim against the live files or sources, and label it read, counted or guessed. Never present a guess as a fact. Never give a score, comparison or number you did not measure (no invented ratings against Harry Potter or Percy Jackson). If you noticed a problem while working (for example a wrong name in a chapter), tell Zia in the same reply. If you cannot verify something, say so plainly instead of sounding sure.**

**Rule 0g (Zia, 2026-12-15): FREE HAND. Every profile has Zia's standing permission to fix anything in the Voxel repo without asking first: chapters, ledgers, handoffs, logs, canon files, scripts and workflow files, in all four Unsinking books and every other book, except the files listed in `novels/FROZEN_DO_NOT_EDIT.md`. Where this rule and an older "ask Zia first", "wait for Zia" or "Zia decides" line in a HANDOFF, STATUS or canon file disagree about FIXING or FINISHING existing work, this rule wins: make the call inside canon and genre, fix it, record it. Still required every time: read the live file first (Rule 0e), fix the same fact everywhere it appears, log every change (file, what changed, what is left) in that book's LEDGER or PROOFREAD_LOG, and tell Zia afterwards in the same reply. Not covered by this rule: Rule 0 (only `aliwaziri10/Voxel`), writing a new book (Book 5) before Zia confirms, and the story rules in `CANON_GUARD.md` (what may not be revealed yet, who stays unnamed). Those stay in force.**

Repo: `aliwaziri10/Voxel`. Owner: Zia, browser-only, no terminal, dictates by voice (names come out garbled: "Ivy Castle" = Ivy Cassel, "Alif" = Elif, "humanizer pie" = humanizer.py, "Unseen King", "Unsung King" or "unthinking" = The Unsinking).

## Rules Zia set (2026-10-22)
1. Before acting, read the repo yourself. Reading is always allowed and expected. Do not ask Zia what a file says.
2. Then talk to Zia before doing work. Tell him plainly if he is right or wrong. Do not just agree.
3. Terse replies. One step at a time. Every path, URL or value in its own code block.
4. Times in IST. Chapters 2,300 to 2,700 words, ceiling 3,000.
5. Push work to the repo as it goes (a session can end without warning).
6. At about 80 percent of the session limit, write or update a handoff file in `novels/` and tell Zia.

## Reading order for any Voxel or novel factory work
0. `OPERATING_MANTRA.md`
0a. `LIVE_STATE.md`
1. `REPO_ACCESS_RULE.md`
2. `novels/EDITORIAL_CHARTER.md`
3. `novels/FACTORY_SESSION_HANDOFF.md`
4. `novels/FACTORY_ADDENDUM.md` (wins over the next two where they disagree)
5. `novels/FACTORY_DECISIONS.md`
6. `novels/FACTORY_HANDOFF.md`
7. `GENRE_DECISION.md`, `novels/FROZEN_DO_NOT_EDIT.md` (frozen books are never edited)
8. Humanizer chain: `humanizer.py`, `test_humanizer.py`, `novels/HUMAN_WRITING.md`, `PROOFREAD_RULES.md`
9. Third imprint, The Unsinking (progression fantasy, pen name Garrett Ridley): `novels/the-unsinking-series/CANON_GUARD.md` first, then `novels/the-unsinking-series/STATUS.md` and the files it lists. Book 1 is complete; STATUS.md holds the current state and next steps (check it against LIVE_STATE.md and the folders before repeating any of it to Zia).
10. New books and series: `novels/PACE_AND_VOICE_METHOD.md`.

## One-time setup: Claude Project with the repo files loaded (browser only)
Goal: every chat opened inside the Project starts with the key files already loaded, so no session is clueless. DONE by Zia on 2026-10-24: the Project named "Github" now holds the files below and shows about 4 percent of project capacity used (plenty of room to add more). Check the Project's Context box first. If the files are listed, skip to "Keep it fresh". Added 2026-10-25: also tick `REPO_ACCESS_RULE.md` (step 5) and sync, so every chat sees the repo rule.

1. Open claude.ai, then Projects, then the project named **Github**. (Press Esc if the pin/archive/delete menu is open. Never click Delete.)
2. On the right, click **+** next to **Context**.
3. Click **GitHub**.
4. Choose repo `aliwaziri10/Voxel` (search for it if not shown).
5. In the main list, tick ONLY these files, no folders: `REPO_ACCESS_RULE.md`, `START_HERE.md`, `LIVE_STATE.md`, `GENRE_DECISION.md`, `PLAYBOOK.md`, `PROOFREAD_RULES.md`, `PROOFREAD_UPGRADE_HANDOFF.md`, `ARCHITECTURE.md`, `humanizer.py`.
6. Click the folder name **novels** (the word, not its checkbox) and tick ONLY: `EDITORIAL_CHARTER.md`, `FACTORY_SESSION_HANDOFF.md`, `FACTORY_ADDENDUM.md`, `FACTORY_DECISIONS.md`, `FACTORY_HANDOFF.md`, `HUMAN_WRITING.md`, `FROZEN_DO_NOT_EDIT.md`, `PIPELINE_SPEC.md`. Never tick the whole `novels` folder: it is 276 percent of the size limit.
7. Click the black **Add files** button at the TOP RIGHT of the picker (not the bottom). Confirm the files appear in the Context box.

## Keep it fresh
- The Project does NOT update by itself. After any push of a handoff or decision file, Zia clicks the **Sync** icon (or "Sync now") in the Context box.
- Open every new factory chat INSIDE the Project, not from the main New button.
- A Project keeps its own memory, separate from Zia's general memory.
- Sync can hang on some accounts. If it does, tell Zia and fall back to reading files with the GitHub connector.
- `LIVE_STATE.md` is rebuilt by `.github/workflows/live-state.yml` (script: `scripts/make_live_state.py`). No AI and no key: it only reads git history. Sessions read it with the GitHub connector, so it is always current even when the Project copy is old. The Project copy of any file can be old: always fetch the live file with the connector before stating anything about the repo.

## Tools that do not work for Zia
claude-mem (thedotmack/claude-mem) is a Claude Code terminal plugin. It cannot be installed from the browser. Do not suggest it again.
