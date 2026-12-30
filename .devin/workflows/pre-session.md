---
description: Pre-session sync — inspect repos, read the live board, claim a slot and file locks, load canonical context
---

# Pre-Session Protocol

Run this before editing anything.

## 1. Inspect both repositories

Relevant repo paths:

- root: `X:\Studio\Projects\GungeonMate`
- app: `X:\Studio\Projects\GungeonMate\gungeon_mate`

Run in each repo your task may touch:

```bash
git status --short --branch
git log --oneline -5
git diff --name-only
git ls-files --others --exclude-standard
```

Do not assume dirty files are yours. Unknown dirty/untracked files are
foreign WIP and therefore locked.

## 2. Read the canonical startup pack

1. `AGENT_STATUS.md`
2. `AGENTS.md`
3. `gungeon_mate/AGENTS.md` when touching app code
4. `docs/TECHNICAL_REFERENCE.md`
5. `docs/USER_BUG_LIST.md`
6. the active spec for your lane (`docs/RAT_BOXING_*`,
   `docs/THEME_SYSTEM_REBORN_MASTERPLAN.md`, etc.)

## 3. Claim a slot and file locks

In `AGENT_STATUS.md`:

1. choose one free slot (VISUAL, CORE, PARALLEL, SUPPORT);
2. fill agent, start time, heartbeat, and task;
3. write exact file locks before editing;
4. re-read the board to confirm your claim survived any race;
5. patch only your rows/factual corrections — never overwrite the board from
   an older copy. The race protocol is in `AGENTS.md` §4.

If all slots are full, ask the user. If a slot looks stale (heartbeat older
than 30 minutes and no activity), ask before taking it over.

## 4. Choose the isolation level

Default is shared `master` plus exact file locks. Use a branch/worktree only
when the work is long-lived, risky, or overlaps another active lane. Never
switch the shared working tree's branch out from under another agent.

## 5. Establish the verification baseline

Before editing, decide what proof will count as done:

- Dart/UI change: `C:\src\flutter\bin\flutter.bat analyze` and relevant tests
- data change: `.devin/workflows/verify-data.md`
- docs-only change: stale-reference scan, path checks, `git diff --check`
- runtime/feel change: device or simulator evidence where possible

Do not start implementation without knowing the gate you intend to run.
