# GungeonMate Agent Guidelines

Canonical coordination manual for every agent. Read this before editing.
Chat is ephemeral; this file plus `AGENT_STATUS.md` are the persistent
coordination system.

## 1. Canonical map

There are two independent git repositories:

| Repo | Path | Tracks | Remote |
|---|---|---|---|
| root | `X:\Studio\Projects\GungeonMate` | coordination, docs, workflows | `https://github.com/Thothius/game-roomian-battler.git` |
| app | `X:\Studio\Projects\GungeonMate\gungeon_mate` | Flutter app code/assets/tests | `https://github.com/Thothius/GungeonMate.git` |

`gungeon_mate/` is intentionally gitignored in the root repo. Always check
status and commit in the correct repo. Some tasks touch both and therefore
need one explicit-path commit in each.

Canonical reading order:

1. `AGENT_STATUS.md` — live slots, file locks, dirty-work ownership, queue.
2. `AGENTS.md` — this manual.
3. `gungeon_mate/AGENTS.md` — app-specific architecture and coding notes.
4. `docs/TECHNICAL_REFERENCE.md` — exact toolchain, commands, release rules.
5. `docs/USER_BUG_LIST.md` — live bug tracker.
6. Relevant active spec in `docs/` (Rat boxing, Theme Reborn, etc.).

If documents conflict, the order of truth is: direct user instruction,
live `AGENT_STATUS.md`, this file, technical reference, active spec,
reference doc, archived doc. Archived docs are evidence, not instructions.

## 2. Startup protocol — do this before editing

1. Run `git status --short --branch` and `git log --oneline -5` in every
   repo your task may touch.
2. Read `AGENT_STATUS.md` completely enough to know active slots, locks,
   and user decisions.
3. Inspect every dirty or untracked file you did not create. Treat it as
   foreign WIP until proven otherwise.
4. Claim one free slot on the board before editing. Fill start time,
   heartbeat, task, and file locks.
5. Declare exact file locks before editing. A lock can be a small group of
   related files, not a whole directory by default.
6. Read `docs/TECHNICAL_REFERENCE.md`, `docs/USER_BUG_LIST.md`, and the
   active spec for your lane.
7. Re-read the board after writing your claim. If your write raced another
   agent, stop and reconcile before touching code.

## 3. Four-slot roster

Slots are coordination hats, not permission to ignore domain boundaries.

| Slot | Name | Best fit |
|---|---|---|
| 1 | VISUAL | UI polish, motion, theme/art-facing implementation |
| 2 | CORE | primary feature work, architecture, migration, product logic |
| 3 | PARALLEL | second implementation lane, bug tail, data/fix batches |
| 4 | SUPPORT | extraction, tooling, verification, release mechanics, docs |

Only four agents should be active at once. If all slots are occupied and
none is stale, stop and ask the user instead of inventing a fifth lane.

## 4. File-lock protocol — the canonical parallel-work rule

Simple file locks are the default. Branches/worktrees are optional
escalation tools, not mandatory ceremony.

### Lock rules

1. Write exact paths in `AGENT_STATUS.md` before editing.
2. Never edit a file locked by another active slot.
3. Never edit a dirty or untracked file you did not create, even if the
   board forgot to list it. Unknown WIP is locked by default.
4. User-edited files are inviolable unless the user explicitly hands them
   to you.
5. Keep heartbeat current whenever the board changes. If your file set
   changes, update the lock immediately.
6. Release locks when committing or ending the session.
7. Do not use pipes (`|`) inside markdown table cells; one row per lock
   group keeps the board parseable.

### Shared-master discipline

Multiple agents may commit to `master` when their file sets are disjoint.
Because they share one git index and working tree:

- stage only explicit paths;
- never use `git add -A` or `git add .` when anything foreign is present;
- inspect `git diff --cached --name-only` before every commit;
- commit completed slices promptly instead of holding large mixed WIP;
- do not amend or reorder another agent's commit.

### Board-write race protocol

`AGENT_STATUS.md` is shared state, not personal WIP. Because several agents
may need to update it at once:

1. re-read the file immediately before editing;
2. patch only the rows you own or factual corrections you can verify — never
   rewrite the whole board from an older copy;
3. after saving, inspect `git diff -- AGENT_STATUS.md` and preserve concurrent
   rows written by another agent;
4. a commit of the board may include other agents' truthful current rows, but
   must not knowingly commit stale or false rows;
5. if you cannot tell whether a foreign board edit is current, leave the board
   uncommitted and say so in your handoff.

### When branches/worktrees are appropriate

Use a branch plus separate worktree only when work is long-lived, risky,
or overlaps the same files as another active lane. Examples: a multi-hour
refactor of `run_provider`, a migration that must stay unmerged, or two
agents needing different versions of the same file. Merge and clean up as
soon as the lane lands. Do not create branch/worktree overhead for a small
disjoint docs or widget change.

### Stale locks

A lock or slot is potentially stale when its heartbeat is more than 30
minutes old and there is no recent commit or visible activity. Ask the user
before taking it over. Never silently delete another agent's lock or WIP.

## 5. Safety rules — non-negotiable

These exist because previous sessions lost work to destructive git and
shell operations.

- **S1. Never run `git checkout --`, `git restore`, or a broad reset on
  files with uncommitted changes.** If reverting is truly needed, ask the
  user and name exactly what will be lost.
- **S2. Never do complex batch replacement through inline shell strings
  containing `$` or regex capture groups.** Write a Python/Node script file
  or use a here-doc deliberately, then verify the diff.
- **S3. Before any bulk rewrite script, commit your completed slice or make
  a scoped backup of only your files.** Never stash the whole tree when
  foreign WIP exists.
- **S4. Never delete files you did not create.** Archiving with `git mv`
  under an approved documentation plan is not deletion, but ad-hoc removal
  requires user approval.
- **S5. Pre-session sync is mandatory.** Read status, log, board, tracker,
  and relevant specs before editing. Pull only when the user asks; local
  unpushed history is currently significant.
- **S6. Verify your own work before claiming done.** The exact proof depends
  on the change: analyzer, tests, grep counts, screenshots, runtime traces,
  or documentation consistency checks.
- **S7. Commit after each completed task.** Do not accumulate unrelated
  fixes in one mixed dirty tree.
- **S8. Abort safely.** If an approach is wrong, preserve it with a branch,
  patch file, or pathspec-scoped stash. Never erase it with checkout/reset.
- **S9. Pre-commit clean-state check.** `git status` and
  `git diff --cached --name-only` must show only intended files.
- **S10. Proof over claims.** Report actual command output or counts, not
  “should be fine”. If you did not run a gate, say so.

## 6. Bug tracker rules

`docs/USER_BUG_LIST.md` is the only live bug tracker.

- **B1.** Log confirmed bugs immediately with the next `U-###` ID,
  severity, file/line evidence, root cause if known, and repro/fix notes.
  Do not log speculation.
- **B2.** When fixed, move or mark the entry fixed with commit SHA and date.
  Preserve enough detail for regression archaeology. Periodically archive
  old fixed history rather than letting the live tracker become unusable.
- **B3.** Read the tracker before work. If you touch a file with an open
  bug, tell the user or account for that bug in scope.
- **B4.** Do not maintain shadow bug lists in chat, memory, or specs.

## 7. Commit and release discipline

Commit style is scoped lowercase, matching recent history:

- `fix(mp): ...`
- `theme: ...`
- `ratbox: ...` / `Rat Gym: ...`
- `docs: ...`
- `board: ...`
- `test: ...`
- `release: ...`

Rules:

1. Commit in the repo that owns the files.
2. Use explicit paths when anything foreign is dirty or untracked.
3. Do not push unless the user explicitly asks. Push/backup is a standing
   user decision tracked on the board.
4. Version bumps are lockstep: `pubspec.yaml`, `VERSION_HISTORY.md`,
   `kAppVersion`, and any menu/version literals. See
   `.windsurf/rules/release-checklist.md`.
5. `VERSION_HISTORY.md` is the changelog of record. `changelog.json` is
   retired.
6. If editing `guns.json`, `items.json`, or `synergies.json`, follow
   `.devin/workflows/verify-data.md`.
7. Do not treat a build artifact or local test count as current truth
   unless it is timestamped in the handoff.

## 8. Coding standards summary

Detailed app conventions live in `gungeon_mate/AGENTS.md` and
`gungeon_mate/DESIGN.md`. The non-negotiable spirit:

- Ponytail: smallest correct diff, reuse first, no unasked abstraction.
- Smooth jazz: fluid UX, crisp modern Dart, no dead imports or noise.
- Dispose controllers/tickers/timers; check `context.mounted` after async.
- Use theme/flair tokens rather than hardcoded colors when the surface is
  thematic.
- Respect text scaling, responsive layout, reduced motion, haptics, and
  Android-first ergonomics.
- Add regression tests for non-trivial logic.
- Do not let aesthetic ambition defeat readability or performance.

## 9. PowerShell and Windows notes

- Canonical Flutter command: `C:\src\flutter\bin\flutter.bat`.
- PowerShell uses `;` rather than `&&` as a command separator.
- Git often writes normal progress to stderr; red text alone is not failure.
- PowerShell file writes can introduce BOM/mojibake. Prefer Python with
  explicit UTF-8 for bulk doc edits, then validate the diff.
- This shell environment often behaves like Git Bash even though the repo
  documentation is Windows-first. Do not blindly paste shell-specific
  snippets; verify with a small command first.

## 10. Documentation discipline

- `docs/README.md` classifies canonical, active, reference, and archived
  documentation.
- If reality changes, update the active spec in the same session when
  feasible. Do not leave “PLAN ONLY” banners on implemented systems.
- Historical plans go to `docs/archive/` with a banner. Do not treat them
  as current truth.
- Do not create a second permanent copy of the same operational truth.
  Link instead.
- The board is live state, not a diary. Keep durable lessons in technical
  reference or archived history.
