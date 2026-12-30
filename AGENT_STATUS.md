# Agent Status Board

> Single source of truth for live multi-agent coordination.
> Read before editing. Update at session start, when file locks change, and at session end.
> This is a live board, not a diary. The pre-consolidation append-only board is archived at
> `docs/archive/AGENT_STATUS_2026-12-30_pre-consolidation.md`.

## Read-first snapshot

Snapshot rebuilt: **2026-12-30 12:17 FLEST** at documentation-consolidation closeout.

- Project root: `X:\Studio\Projects\GungeonMate`
- App repo: `X:\Studio\Projects\GungeonMate\gungeon_mate`
- App version: `4.1.0+172`
- Root repo: `master` 95+ commits ahead of origin before this closeout commit
- App repo: `master` 101 commits ahead of origin
- Backup/push risk: **critical and user-owned** — almost the entire v4 line is local-only
- Full app gate: **not rerun by this docs/tooling consolidation**; treat older test counts as timestamped lane evidence, not current truth
- BG Lab is genuinely active in an isolated worktree; file activity was observed through 12:20. Its branch predates the consolidation, so stale in-worktree app notes are superseded by the root canon and this board.

## Active slots

| Slot | Agent / owner | Status | Heartbeat | Working on | Last known commit |
|---|---|---|---|---|---|
| 1 VISUAL | Devin BG Lab session | active — file activity observed | 2026-12-30 12:20 | BG Lab visual prototype in isolated worktree | branch work uncommitted |
| 2 CORE | none | idle after documented closeout | — | — | root `eeb6b7b` |
| 3 PARALLEL | none | idle after consolidation closeout | — | documentation and board consolidation complete | root `30ae163` |
| 4 SUPPORT | none | idle after documented closeout | — | Rat Gym lane closed — see RATBOX row for pickup | app `16c6aab` |

Rules: only four slots. Continuing agents must keep their own row, heartbeat, and locks current before editing.

## File locks and dirty-work ownership

| Owner | Status | Files / scope | Notes |
|---|---|---|---|
| Devin BG Lab session | active branch-local ownership in `.worktrees/slot1-visual/gungeon_mate` | `gungeon_mate/lib/widgets/bg_lab/*`, `gungeon_mate/lib/screens/bg_lab_screen.dart`, `gungeon_mate/assets/images/bg_lab/*`, `gungeon_mate/test/bg_lab*`, `gungeon_mate/test/widget/bg_lab*`, `gungeon_mate/test/widget/goldens/*`, `gungeon_mate/tools/build_bg_lab_assets.py` | new lane files exist only in the isolated worktree; do not recreate or edit them in master |
| Devin BG Lab session | active shared-file ownership in the same worktree | `gungeon_mate/lib/screens/main_menu_screen.dart`, `gungeon_mate/lib/widgets/theme_overlay.dart`, `gungeon_mate/pubspec.yaml`, `gungeon_mate/test/widget/main_menu_test.dart` | shared files; coordinate before touching overlapping hunks in master |
| Devin BG Lab session | generated dependency side effects in the same worktree | `gungeon_mate/linux/flutter/generated_plugin_registrant.*`, `gungeon_mate/linux/flutter/generated_plugins.cmake`, `gungeon_mate/macos/Flutter/GeneratedPluginRegistrant.swift`, `gungeon_mate/windows/flutter/generated_plugin_registrant.*`, `gungeon_mate/windows/flutter/generated_plugins.cmake` | generated dirt is foreign lane state; do not copy it into master without review |

Any new dirty or untracked file not listed here is foreign by default. Do not stage it. Use explicit paths for all commits. Released lanes are recorded under Recent handoffs rather than kept as active locks.

## Open task queue

| Slug | Status | Owner | Summary / next action |
|---|---|---|---|
| OPS-PUSH | OPEN — user decision | user | Push/back up both repos and tags or explicitly accept local-only risk. App and root are far ahead of origin. |
| OPS-GATE | DONE 2026-12-30 | Devin Rat Gym checkup | Full gate at app `d21c457`+root `3ad0e39`: `flutter analyze` zero issues, `flutter test` 1329/1329 passed in 2m33s. Reopen after BG Lab lands or before next release. |
| OPS-RELEASE-ARTIFACT | OPEN — user decision | user | Decide whether to copy/publish a current v4.x arm64 APK. Existing release archive stops at v3.9.0. |
| MP-GRACE | DONE, optional validation | unassigned | Grace-window disconnect UX and ParadoxBar removal are committed with repaired tests. Optional: two-device validation while opening heavy customization surfaces. |
| THEME-REBORN | IN PROGRESS | unassigned / next CORE | T6-1, T6-3, T6-4, T6-5 and WS-CS are committed; T6-2 partial. Next: coverage grind, preset-migration surgery, remaining debris excise, Field Manual after light-surface contrast coverage. |
| RATBOX | READY FOR PICKUP | next free slot | Engine and sprite renderer are committed through app `d21c457`; U-063 fidelity errata fixed and pinned (83/83 ratbox tests green). Next: run the on-device feel pass (demo package + sideload instructions at gitignored `ratbox-demo/`), then follow the ordered polish/ungate roadmap in `docs/RAT_BOXING_MINIGAME_PLAN.md` §8. |
| HOME-REDESIGN | OPEN | unassigned | Redesign floating background clutter, menu item placement, and CONTINUE placement. Do not confuse Rat Gym entry work or BG Lab with this broader redesign. |
| BG-LAB | IN PROGRESS | Devin BG Lab session slot 1 | Quarter-res visual prototype approved by user: fullscreen session-only mixer, top-corner home entry, no persistence or production polish. Branch `slot1-visual/bg-lab-prototype`. |
| CUSTOM-UX | PARKED | user-scheduled | Dedicated customization UX overhaul session: color/font picking, real-context preview, compact controls, liquids reconsideration, paintbrush in/out preview idea. |
| AVATAR-VARIANTS | BLOCKED | user | Waiting for user's avatar index and GemGem/pipeline access. |
| FINAL-VERDICTS | OPEN — user decision | user | Decide build-or-kill for run-history/career-stats and loadout-aware synergy hints. |
| CODEX-NAV-REMAINDER | OPEN | unassigned | Old WS9 remainder: caching work and long-press entry decision. Re-scope against current app before implementation. |
| ONLINE-COOP-MOD | PARKED | user/future | Reference material exists in archived planning history; no current implementation lane. |

## User decisions needed

| Decision | Why it matters |
|---|---|
| Push/back up both repos and tags? | This is the highest operational risk; local history is large and still growing. |
| Publish/copy a current v4.x APK? | Testers do not have a current artifact; build output is stale relative to newest work. |
| Build or kill final deferred scopes? | Run-history/career-stats and loadout-aware synergy hints need explicit closure. |
| Schedule customization UX overhaul? | User explicitly wanted a dedicated session rather than folding it into parallel work. |

## Recent handoffs

| Time | Lane | Handoff |
|---|---|---|
| 2026-12-30 12:17 | consolidation | Canonical docs, workflows, bug tracker, Rat/Theme specs, wallpaper prompts, app notes, and root tooling references are consolidated. Slot 3 released. Full app gate intentionally not run for this docs/tooling-only lane. |
| 2026-12-30 closeout | Rat boxing | Lane released clean: app `16c6aab` gates the menu entry to debug builds, demo packaged at gitignored `ratbox-demo/`. U-063 landed same-day in `d21c457` — device validation is now the only gate. |
| 2026-12-30 | Theme Reborn | App commits through `2952b77` landed THE SIX, migration matrix, schemas, and picker rebuild. Coverage work remains. |
| 2026-12-30 | MP | App `96bc6a3` landed grace-window disconnect UX and ParadoxBar removal; grace tests now exist. |

## Board usage rules

1. Claim exactly one slot before editing.
2. Declare exact file locks before editing.
3. Update heartbeat whenever the board changes.
4. Keep rows short; no pipes inside cells.
5. Use semantic slugs in the task queue, not recycled row numbers.
6. Move long history to archive instead of appending forever.
7. Release your slot and locks when done.
8. If this board and reality disagree, fix the board in the same session.
9. For simultaneous board edits, follow the race protocol in `AGENTS.md` §4.
