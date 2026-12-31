# FINAL-VERDICTS — CLOSED (verdicts rendered 2026-12-31)

Two scopes deferred "not now" on 2026-12-29. Evidence gathered
2026-12-30; **user verdicts rendered 2026-12-31:**

- **Loadout-aware synergy hints → KILL & document.** The loadout-aware
  hinting shipped in the browse rework + in-run synergy panel; the
  proactive-nudge variant is an optional small additive feature, not a
  missing system.
- **Career-stats → KILL & document.** Companion app, not a stat
  tracker; `composeRunSummary` already produces the "remember this
  run" artifact at end-run.

This memo now serves as the closed record.

---

## 1. Run-history / career-stats

### What exists today

- `RunLogEntry` (`lib/models/run_log_entry.dart`) — per-run event log
  (pickups, stat deltas, shrines, manual actions). Lives inside
  `RunState.log`, autosaves **with the run**, dies at run end. It is a
  run-scoped journal, not a career record.
- `composeRunSummary` (`lib/services/run_lifecycle.dart`) — already
  produces a full shareable run card at end-run: character(s),
  guns/items, active synergies, coolness/curse, total worth,
  quality score, tracker notables. The data assembly for a career
  record largely exists.
- `stats_detail_screen` + `stats_detail/` — deep per-run stats view
  (meters, log, effects) — but only while a run is live/paused.

### What does NOT exist

- No cross-run persistence: no runs-played/won counter, no best-floor,
  no favorite-gun stats, no per-character records. `RunState` is wiped
  on run end by design.
- No UI surface for career data (no stats hub beyond the live run).

### Build cost if approved

- New `career_stats` prefs/JSON store (append run summary at end-run —
  `composeRunSummary` data is already assembled at that moment).
- Aggregation layer (counts, bests, per-character splits).
- One screen or settings section to display it.
- Estimate: medium — a focused session, mostly new-file work, low
  collision risk. Test surface: store round-trip + aggregation math.

### Recommendation

**KILL-and-document, or build minimal.** GungeonMate is a companion /
reference app, not a stat tracker — the in-game experience owns the
meaningful stats. The share-summary card already gives users the
"remember this run" artifact. If built, scope it to a single
append-only store + one compact card (runs, wins, best floor, top
synergy) — not a full analytics suite.

---

## 2. Loadout-aware synergy hints

### What exists today (already delivered)

- **Browse screen** (`lib/screens/browse_screen.dart`):
  - `_completesFor` — "synergies X would complete if you owned it",
    simulated against the live loadout, tagged per player
    (P1 / P2 / P1+P2 in co-op).
  - `_completedSynergies` — "already hits" section on top of results.
  - Owned piece icons highlighted vs missing outlined; tier/kind
    filters; `matchesOwnedSet` filtering.
- **In-run** (`lib/widgets/active_run/player_page.dart` +
  `lib/providers/synergy_queries.dart`): synergy panel lists active
  AND partial synergies against the live loadout, with memoized
  partial-cache queries.
- **Item detail**: synergies tab shows which pieces are owned/missing.

### What the 2026-12-29 deferral probably meant

Proactive "you're one item away" nudges unprompted (e.g., a banner
when a pickup completes a near-miss synergy). That specific
notification-style hint does not exist — but the informational
surface (browse simulation + in-run partial list) covers the same
player need without nagging.

### Recommendation

**KILL-and-document.** The loadout-aware hinting the scope asked for
shipped inside the browse rework and synergy panel — verified in code
2026-12-30. If the user wants the *proactive* variant later, it is a
small additive feature (diff owned-set vs near-complete set at pickup
time), not a missing system.
