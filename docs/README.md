# GungeonMate Documentation Index

This index is the map. Do not treat every Markdown file in the repository as
current truth. If a document conflicts with the canonical startup pack, the
canonical startup pack wins.

## Canonical startup pack

Read these first:

1. `../AGENT_STATUS.md` — live slots, file locks, dirty-work ownership, queue.
2. `../AGENTS.md` — coordination, safety, commit discipline.
3. `../gungeon_mate/AGENTS.md` — app architecture and coding conventions.
4. `TECHNICAL_REFERENCE.md` — exact paths, toolchain, commands, release rules.
5. `USER_BUG_LIST.md` — live open-bug tracker.

## Active project specs

These describe live or currently relevant work:

| File | Current use |
|---|---|
| `THEME_SYSTEM_REBORN_MASTERPLAN.md` | Active Theme Reborn scope, status, and remaining coverage/Field Manual work. |
| `RAT_BOXING_MINIGAME_PLAN.md` | Current Rat Gym implementation reference, fidelity errata, and remaining roadmap. |
| `RAT_BOXING_EXTRACTED_RULES.md` | Decompiled Resourceful Rat mechanics evidence, adaptations, and conformance gaps. |
| `WALLPAPER_PROMPTS.md` | Canonical plaintext wallpaper-generation prompts. |

## Reference documents

Useful durable knowledge, but not necessarily a task queue:

| File | Use |
|---|---|
| `REWORK_LESSONS_LEARNED.md` | Hard-won implementation lessons and pitfalls. |
| `UX_DESIGN_PRINCIPLES.md` | Product/UX design principles. |
| `TERMINOLOGY_MAP.md` | Plain-language terminology mapping for user-facing copy. |
| `DPS_TRUTH_REFERENCE.md` | DPS evidence and verification reference. |
| `PERF_BASELINE.md` | Timestamped particle/performance baseline. |
| `SYNERGY_AUDIT_2026.md` | Last broad synergy audit and data-truth reference. |
| `../tools/README.md` | Classification of reusable utilities, reference snapshots, and historical one-off scripts. |

## Archive

`archive/` contains historical plans, audits, completed masterplans, old agent
instructions, and snapshots. These files are preserved for evidence and
archaeology. They are **not current instructions** even when they contain
useful implementation details.

Notable archived material:

| File | Why you might open it |
|---|---|
| `archive/AGENT_STATUS_2026-12-30_pre-consolidation.md` | Full old append-only board and session-log history. |
| `archive/USER_BUG_LIST_resolved_2026-12-30.md` | Resolved bug history with fix SHAs. |
| `archive/RAT_BOXING_MINIGAME_PLAN_preimplementation_2026-12-30.md` | Original pre-decompile Rat Gym research plan, including superseded estimates. |
| `archive/RAT_BOXING_EXTRACTED_RULES_pre-reconciliation_2026-12-30.md` | Original extraction dump before editorial reconciliation. |
| `archive/NEXT_STEPS_MASTERPLAN.md` | Parked future ideas, including online co-op mod context. |
| `archive/MP_HARDENING_PLAN.md` | Completed multiplayer hardening decisions and threat-model context. |
| `archive/THEME_CREATOR_DESIGN.md` | Historical design spec for the now-implemented Theme Creator. |
| `archive/COLOR_SYSTEM_PLAN.md` | Historical color-system design and palette expansion context. |
| `archive/MASTERPLAN_UX_OVERHAUL.md` | Completed UX-overhaul masterplan and evidence. |
| `archive/HOUSEKEEPING_MASTERPLAN.md` | Completed housekeeping audit history. |
| `archive/BACKPACK_MASTERPLAN.md` | Completed Backpack feature design. |
| `archive/ASSET_INVENTORY_2026.md` | Point-in-time asset inventory. |
| `archive/gungeon-mate-agents.html` | Old visual agent cheat sheet, superseded by `../AGENTS.md` and the live board. |

## Rules for documentation changes

1. Update the active spec when implementation reality changes.
2. Do not leave “plan only” banners on implemented systems.
3. Do not create duplicate copies of operational truth; link instead.
4. Move superseded plans to `archive/` with a banner rather than deleting them.
5. Keep `USER_BUG_LIST.md` small enough to scan; archive old resolved history.
6. Timestamp claims about tests, performance, and repo state.
