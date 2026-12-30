---
description: Post-session wrap — verify, update trackers and board, commit explicit paths, release slot and locks
---

# Post-Session Protocol

Run before ending a session, switching lanes, or handing work to another
agent.

## 1. Verify your own work

Use the proof appropriate to the change:

```bash
C:\src\flutter\bin\flutter.bat analyze
C:\src\flutter\bin\flutter.bat test
```

Run targeted tests when full tests are too slow, but say exactly what was
and was not run. For docs-only work, run consistency checks instead (stale
string scan, referenced-file existence, markdown/table sanity,
`git diff --check`). Paste or summarize actual outputs, not bare claims.

## 2. Update the bug tracker

If you confirmed a bug, add it to `docs/USER_BUG_LIST.md` with the next
`U-###` ID. If you fixed one, mark/move it fixed with commit SHA and date.
Do not create shadow bug lists.

## 3. Inspect the commit surface

In each touched repo:

```bash
git status --short --branch
git diff --name-only
git diff --cached --name-only
```

The staged list must contain only files you intended. Use explicit paths.
Never use `git add -A` or `git add .` when foreign WIP exists.

## 4. Commit completed slices

Commit each completed task separately with scoped lowercase style:
`fix(mp):`, `theme:`, `ratbox:`, `docs:`, `board:`, `test:`, `release:`.
Do not push unless the user explicitly asks.

## 5. Update and release the board

In `AGENT_STATUS.md`:

- update task status and user decisions;
- fill last commit(s) with SHA and one-line summary;
- clear released file locks;
- update heartbeat;
- if ending, set the slot to idle;
- leave a short handoff only when there is real next-session knowledge;
- inspect `git diff -- AGENT_STATUS.md` before committing it and preserve
  concurrent truthful rows written by other agents.

Keep the board live and concise. Long retrospectives belong in commit
messages or archived snapshots, not permanent board rows.

## 6. Report honestly

End with:

- tasks completed;
- commits by repo/SHA;
- verification run and result;
- verification not run;
- foreign WIP left untouched;
- next recommended action.
