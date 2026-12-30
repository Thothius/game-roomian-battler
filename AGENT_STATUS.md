# Agent Status Board

> Single source of truth for live multi-agent coordination.
> Read before editing. Update at session start, when file locks change, and at session end.
> This is a live board, not a diary. The pre-consolidation append-only board is archived at
> `docs/archive/AGENT_STATUS_2026-12-30_pre-consolidation.md`.

## Read-first snapshot

Snapshot rebuilt: **2026-12-30 10:52 FLEST** during the documentation consolidation session.

- Project root: `X:\Studio\Projects\GungeonMate`
- App repo: `X:\Studio\Projects\GungeonMate\gungeon_mate`
- App version: `4.1.0+172`
- Root repo at snapshot: `master` 85 commits ahead of origin, plus uncommitted consolidation edits
- App repo at snapshot: `master` 97+ commits ahead of origin; the foreign Rat sprite-loader WIP noted at consolidation is now identified (Devin Rat Gym lane) and committed as `f78fdfc`
- Backup/push risk: **critical and user-owned** — almost the entire v4 line is local-only
- Full app gate: **not rerun by this consolidation session**; treat any older test count as timestamped history, not current truth
- Board reset note: old slot state was unreliable. Slots below are the new canonical state; every continuing agent must re-claim or correct its row immediately.

## Active slots

| Slot | Agent / owner | Status | Heartbeat | Working on | Last known commit |
|---|---|---|---|---|---|
| 1 VISUAL | none | idle | — | — | — |
| 2 CORE | none | idle after documented closeout | — | — | root `eeb6b7b` |
| 3 PARALLEL | Devin consolidation session | active | 2026-12-30 10:52 | documentation and board consolidation | root `9d5d547` |
| 4 SUPPORT | Devin Rat Gym session (continuing lane owner) | active | 2026-12-30 | Rat Gym playable demo — sprite runtime loader landed `f78fdfc`; APK demo packaging + polish | app `f78fdfc` |

Rules: only four slots. If the Slot 4 owner is still active, it must replace “unknown” with its identity and heartbeat before editing further. If that WIP is finished or abandoned, the files remain foreign until the user or owner clarifies them.

## File locks and dirty-work ownership

| Owner | Status | Files / scope | Notes |
|---|---|---|---|
| Devin consolidation session | active lock | `AGENTS.md`, `.windsurfrules`, `.devin/workflows/*`, `AGENT_STATUS.md`, `docs/*` | approved full documentation sweep; do not race these files |
| Devin Rat Gym session | active lane ownership | `gungeon_mate/lib/services/ratbox/*`, `gungeon_mate/lib/widgets/ratbox/*`, `gungeon_mate/lib/screens/rat_boxing_screen.dart`, `gungeon_mate/test/rat_*` | all sprite-loader WIP from the snapshot is committed in app `f78fdfc`; capture PNGs are regenerated artifacts, now gitignored (`test/sprite_cap_*.png`) |

Any new dirty or untracked file not listed here is foreign by default. Do not stage it. Use explicit paths for all commits.

## Open task queue

| Slug | Status | Owner | Summary / next action |
|---|---|---|---|
| OPS-PUSH | OPEN — user decision | user | Push/back up both repos and tags or explicitly accept local-only risk. App and root are far ahead of origin. |
| OPS-GATE | OPEN | next free slot | After Rat sprite WIP and Theme coverage slices land, run full `flutter analyze` and `flutter test`; record timestamped counts here. |
| OPS-RELEASE-ARTIFACT | OPEN — user decision | user | Decide whether to copy/publish a current v4.x arm64 APK. Existing build output is stale relative to newest commits; `app-releases/` stops at v3.9.0. |
| MP-GRACE | DONE, optional validation | unassigned | Grace-window disconnect UX and ParadoxBar removal are committed with repaired tests. Optional: two-device validation while opening heavy customization surfaces. |
| THEME-REBORN | IN PROGRESS | unassigned / next CORE | T6-1, T6-3, T6-4, T6-5 and WS-CS are committed; T6-2 partial. Next: coverage grind, preset-migration surgery, remaining debris excise, Field Manual after light-surface contrast coverage. |
| RATBOX | IN PROGRESS | Devin Rat Gym session (slot 4) | Extraction, player-side fidelity, stochastic AI, main-menu entry, theatre pass, perfect-player simulation and the real sprite runtime renderer are committed (`f78fdfc`). Next: APK demo packaging with bundle-sideload instructions, on-device feel pass, exhaust meter UI, difficulty presets, combo-arm alternation polish. |
| HOME-REDESIGN | OPEN | unassigned | Redesign floating background clutter, menu item placement, and CONTINUE placement. Do not confuse Rat Gym entry work with this broader redesign. |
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
| 2026-12-30 10:52 | consolidation | Canonical docs/workflows are being rewritten; old board archived; do not race root docs until consolidation commits land. |
| 2026-12-30 late | Rat boxing | Demo packaged at `ratbox-demo/` (debug APK + sideload bundle + README). Lane pauses mid-polish; next: on-device feel pass, exhaust meter UI, combo-arm alternation. |
| 2026-12-30 | Rat boxing | App `e611ef8` added perfect-player simulation proof; `f78fdfc` landed the real sprite runtime renderer (rotation-corrected tk2d bundle, manifest-driven, sideloaded not shipped). Lane identified as Devin Rat Gym session, slot 4. |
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
