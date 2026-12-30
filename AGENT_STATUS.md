# Agent Status Board

> Single source of truth for live multi-agent coordination.
> Read before editing. Update at session start, when file locks change, and at session end.
> This is a live board, not a diary. The pre-consolidation append-only board is archived at
> `docs/archive/AGENT_STATUS_2026-12-30_pre-consolidation.md`.

## Read-first snapshot

Snapshot refreshed: **2026-12-30 15:36 FLEST** after home menu correction.

- Project root: `X:\Studio\Projects\GungeonMate`
- App repo: `X:\Studio\Projects\GungeonMate\gungeon_mate`
- App version: `4.1.0+172`
- Root repo: `master` 116 commits ahead of origin after this board update
- App repo: `master` 118 commits ahead of origin
- Backup/push risk: **critical and user-owned** — almost the entire v4 line is local-only
- Full app gate: **passed after THEME-REBORN closeout + run-UX batch** — app master 2026-12-30 17:20, `flutter analyze` zero issues, `flutter test --concurrency=2` **1350/1350 passed** in 2m53s
- BG Lab session-only visual prototype landed in app `master` at `197a5fa`; persistence or production polish would need a fresh user-approved pass.

## Active slots

| Slot | Agent / owner | Status | Heartbeat | Working on | Last known commit |
|---|---|---|---|---|---|
| 1 VISUAL | none | idle after home-finalization closeout | — | — | app `bf32e13` |
| 2 CORE | none — released after bughunt closeout | idle | 2026-12-30 17:45 | — | app `83b3383` |
| 3 PARALLEL | none | idle after consolidation closeout | — | documentation and board consolidation complete | root `30ae163` |
| 4 SUPPORT | Devin audit-fix session | active | 2026-12-30 15:12 | isolated U-064–U-071 fix lane; foreign home lane untouched | app `0a2d897` base |

Rules: only four slots. Continuing agents must keep their own row, heartbeat, and locks current before editing.

## File locks and dirty-work ownership

| Owner | Status | Files / scope | Notes |
|---|---|---|---|
| Devin slot 2 (theme/coverage) | active | `gungeon_mate/lib/screens/**`, `gungeon_mate/lib/widgets/**`, `gungeon_mate/lib/services/theme*/**`, `gungeon_mate/lib/services/app_theme.dart`, `gungeon_mate/test/theme*/**`, `gungeon_mate/test/widget/theme*/**` | WS-COV token conversions only — no structural/layout changes; color/text token swaps + test updates. Excluded foreign lanes: `lib/services/ratbox/**`, `lib/widgets/ratbox/**`, `lib/screens/rat_boxing_screen.dart`, `test/rat_*`, `lib/widgets/bg_lab/**`, `lib/screens/bg_lab_screen.dart`, `assets/images/bg_lab/**`, `tools/build_bg_lab_assets.py` |
| Devin slot 2 (theme/coverage) | active shared-file caution | `gungeon_mate/lib/screens/main_menu_screen.dart`, `gungeon_mate/lib/screens/home_screen.dart`, `gungeon_mate/lib/widgets/theme_overlay.dart` | BG-pieces agent may also touch these for animated backgrounds — coordinate before structural edits; token-only conversions are low-risk |
| Devin slot 4 (audit-fix) | active isolated worktree | `gungeon_mate/.worktrees/slot4-audit-fixes` branch `slot4/audit-fixes` | U-064–U-071 fixes only in the isolated app worktree; do not edit or stage the foreign dirty main checkout |

Any new dirty or untracked file not listed here is foreign by default. Do not stage it. Use explicit paths for all commits. Released lanes are recorded under Recent handoffs rather than kept as active locks.

## Open task queue

| Slug | Status | Owner | Summary / next action |
|---|---|---|---|
| OPS-PUSH | OPEN — user decision | user | Push/back up both repos and tags or explicitly accept local-only risk. App and root are far ahead of origin. |
| OPS-GATE | DONE 2026-12-30 | Devin home finalization | Full gate at app `bf32e13`: `flutter analyze` zero issues, `flutter test --concurrency=2` 1319/1319 passed in 3m43s. Reopen before next release or after the next broad feature merge. |
| APP-AUDIT | DONE 2026-12-30 | Devin slot 4 | Read-only full-app audit documented at `docs/APP_AUDIT_2026-12-30.md`; confirmed defects U-064 through U-071 logged in `docs/USER_BUG_LIST.md`. Fix waves await user assignment. |
| AUDIT-FIXES | IN PROGRESS | Devin slot 4 | Implement confirmed audit defects U-064–U-071 in isolated worktree, add regression tests, integrate after foreign home lane settles, then run full gate. |
| OPS-RELEASE-ARTIFACT | OPEN — user decision | user | Decide whether to copy/publish a current v4.x arm64 APK. Existing release archive stops at v3.9.0. |
| MP-GRACE | DONE, optional validation | unassigned | Grace-window disconnect UX and ParadoxBar removal are committed with repaired tests. Optional: two-device validation while opening heavy customization surfaces. |
| THEME-REBORN | DONE except row-20 eyeball | Devin slot 2 | All workstream rows closed 2026-12-30: WS-COV + T6 + WS-PL 16-19 landed (component contrast harness, leakage guard with 7 real fixes, polish matrix doc, fork-frame pin). Row 20 implementation done (glyph-emblem splash fallback); home/version-plate per-theme tuning superseded by fixed-home user direction. Only the user eyeball review remains. |
| RATBOX | READY FOR PICKUP | user-assigned agent incoming | Engine and sprite renderer committed through app `d21c457`; U-063 fidelity errata fixed and pinned (83/83 ratbox tests green). Next: on-device feel pass (demo package at gitignored `ratbox-demo/`), then polish/ungate roadmap in `docs/RAT_BOXING_MINIGAME_PLAN.md` §8. |
| HOME-REDESIGN | DONE 2026-12-30 | Devin home finalization | `7f9087c`: fixed static galaxy backdrop, fixed Brass Oath home identity, uniform rows, Continue only for restored unfinished runs, exact fixed entries Local Run, Multiplayer where supported, Themes, and Ammonomicon. BG Lab and Rat Gym entries are off home. |
| BG-LAB | DONE 2026-12-30 — pieces productionization incoming | user-assigned agent incoming | Session-only quarter-res prototype landed at app `197a5fa`. New lane: complete animated backgrounds from pieces (persistence/production polish). |
| CUSTOM-UX | PARKED | user-scheduled | Dedicated customization UX overhaul session: color/font picking, real-context preview, compact controls, liquids reconsideration, paintbrush in/out preview idea. |
| AVATAR-VARIANTS | BLOCKED | user | Waiting for user's avatar index and GemGem/pipeline access. |
| FINAL-VERDICTS | LEGWORK DONE — verdict user | user | Evidence memo at `docs/FINAL_VERDICTS_LEGWORK.md`: loadout-aware synergy hints already shipped (browse _completesFor + in-run partial panel — recommend KILL-and-document); career-stats is a genuine medium build (recommend minimal or kill). |
| CODEX-NAV-REMAINDER | DONE — verified stale | Devin slot 2 | Re-scoped 2026-12-30: C5 caching shipped (`e9b78fd`, `_cacheParsed`/`_cacheShrines` static cache in ammonomicon_screen.dart) and C10 long-press resolved (visible GUIDE chip in quick sheet header, long-press kept as shortcut). Nothing left to implement. |
| LEB-CROSSPLAYER | OPEN — low priority (user direction 2026-12-30) | unassigned | Gunslinger + Lich's Eye Bullets: display that LEB is activated and calculate cross-player gun synergy bonuses when applicable. Big job, explicitly deferred behind critical UX work. |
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
| 2026-12-30 17:45 | Bughunt closeout (slot 2, released) | Post-implementation bughunt, all with proof: (1) form-mode bands verified exact against `Gun.getDynamicDps` internals (Gunderfury 1-19/20-29/30-39/40-49/50-59/60, Triple 3 forms, Evolver 6 stages, Shellegun 3 modes); (2) leakage guard mutation-proven — raw-white probe file trips it, removal passes; (3) exact-name matching of the form-aware five verified against guns.json; (4) empty-loadout DPS capsule renders dimmed dash, no sprite; (5) always-on DPS logic dedupes correctly when user-pinned; (6) overflow probes at 320x568 + 1.4x text scaling clean for char-select (all pages) and breakdown (expanded armory, 6 guns incl. all form-aware, scrolled); (7) haptics verified on BACK/PICK/icon-strip. KNOWN LIMITATION documented for future lanes: `RunProvider.gunDps` is slot-blind — form-state trackers (gunderfury/triple/evolver/shellegun/chamber) are run-scoped singletons, so coop-owned form-aware guns read the shared tracker state. Pre-existing architecture, surfaced now that the paradox panel shows per-slot DPS; directly relevant to LEB-CROSSPLAYER when that lane opens. Full gate: analyze zero, 1350/1350. Slot 2 released; queue empty. |
| 2026-12-30 17:10 | Theme polish closeout (slot 2) | WS-PL rows 17-19 closed via `docs/THEME_POLISH_MATRIX.md` audit (root repo): font pairings exact-match plan, avatar frames verified + fork-inheritance pinned (`avatarFrameId` parity test), number matrix locked, deviations reconciled (Toxic Vespers glyph split stands, Field Manual headline deepening documented). WS-COV-16 closed: component-level contrast pins across THE SIX (chip composite labels, border/divider visibility floors, stat-group accents) + `theme_leakage_guard_test.dart` regression tripwire — writing it caught 7 real sweep survivors (dashboard inactive dimming, disabled button fill), all fixed same pass. Row 20 implementation: glyph-emblem splash fallback in settings strip; per-theme home tuning superseded by fixed-home user direction. Perf-test full-suite flakes confirmed CPU-contention noise (pass standalone). THEME-REBORN is now done except the user eyeball. |
| 2026-12-30 15:36 | Home correction | User follow-up landed in app `7f9087c`: Ammonomicon restored; fixed menu is Local Run, Multiplayer where supported, Themes, Ammonomicon, with Continue still conditional. Rat Gym removed from home. Targeted `main_menu_test` 12/12 green including 320x568 budget viewport; full gate not rerun because foreign active-run header WIP is dirty in the main checkout. |
| 2026-12-30 15:24 | Home finalization | Fixed-home slice landed in app `bf32e13`: static galaxy artwork, Brass Oath typography/palette independent of active theme, uniform rows, Themes label, no Ammonomicon or BG Lab home entries. Continue is only a normal row for a restored unfinished run; end-run remains in-run. Full gate green: analyze zero, 1319/1319 tests. Web visual pass at 390x844 confirmed fresh and restored-save states. |
| 2026-12-30 15:04 | App audit (slot 4) | Read-only audit completed: `docs/APP_AUDIT_2026-12-30.md` (animated backgrounds deepest, interactive scene concepts, wiki formatting, full-app breadth) plus U-064–U-071 in the canonical bug tracker. No app code touched. Slot 4 released; fixes await user assignment. |
| 2026-12-30 14:32 | Theme/coverage + home (slot 2) | T6-2 preset surgery landed `e45241a` (22 orphans excised, v4→v5 migration, 8 presets survive). FINAL-VERDICTS legwork memo at `docs/FINAL_VERDICTS_LEGWORK.md` (root `42c430c`) — awaiting user verdict. CODEX-NAV-REMAINDER verified already-shipped, row closed. Foreign HOME-REDESIGN WIP on main_menu reconciled + committed `0a2d897` (chrome reduction per user direction; home_screen_test quick-pick group removed). Full suite 1323/1323 green post-fix, analyze zero. Slot 4 audit lane found stale — marked idle. |
| 2026-12-30 14:30 | Theme/coverage (slot 2) | WS-COV complete + Field Manual live at app `2c84359`: white sweep all non-excluded files, WS-COV-4 parity fixes (S-rank surfaces, popup menu, asset viewer, MP on-color picks), WS-COV-5 six-theme derived-scheme contrast harness (caught+fixed 5 real bugs), T6-6 flip. Foreign agent actively editing main_menu_screen/home — left uncommitted. particle_perf_guard flake fixed via best-of-3. Next: T6-2 preset surgery. |
| 2026-12-30 13:01 | BG Lab | Session-only quarter-res parallax mixer landed in app `197a5fa`; visual rig and combo validation completed, full gate green, slot 1 released, worktree removed. |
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
