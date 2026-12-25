# MASTERPLAN — UX Overhaul (2026-12-23)

> **Status:** ACTIVE — tasks claimable on `AGENT_STATUS.md`
> **Owner:** user-directed batch, decisions locked by CORE (Devin) per
> "make your own decisions on all else"
> **Drivers:** (1) mimic item purge, (2) THEME CREATOR replacing the
> over-complex studio, (3) fixed-layout home/settings, (4) particle
> optimization tests, (5) plain-language terminology, (6) DPS accuracy
> verification, (7) carried-over polish backlog.

## Context — why each workstream exists

User verdicts, verbatim intent:
- The Mimic Storage item still surfaces in active-run inventories even
  though the feature is hidden. Remove the item itself.
- "Re-assess if our customization options are too complex — need to
  always save presets, got multiple preview screens. It's too much.
  We have made it super complex and hard to use." — TRUE, verified:
  `experience_studio_screen.dart` is 5,166 lines with 5 stages
  (choose/gallery/source/wizard/editor), hub tabs, preset management,
  live-look, dashboard. `ThemeFlair` alone has ~30 knobs.
- "Home screen and settings screen must have fixed font and layout
  always so nothing can break."
- "Run optimization tests on particle and ambiance effects."
- "Total rework of all vague terms for customization — title and label
  things in a super simple way, tooltips needed." Current jargon
  sample: CURATED, AMBIANCE, CUSTOM LOOK, CLONE EXISTING PRESET, EQUIP,
  COPY FROM, LIVE LOOK.
- "DPS and damage calculations superbly accurate and verified for all
  in-game guns." Today: base DPS comes from a wiki-dumped string parsed
  by regex; the damage multiplier is regexed out of wiki flavor text.
  Neither is verified per-gun.

## Workstream summary

| WS | Title | Size | Depends on | Suggested owner |
|----|-------|------|------------|-----------------|
| WS1 | Mimic item purge | S | — | any agent |
| WS2 | THEME CREATOR | XL (phased TC1–TC5) | WS5 feeds TC3 | CORE (Devin) |
| WS3 | Home + settings hardening (layout lock + IA) | M | — | any agent |
| WS4 | Particle/ambiance optimization | M | — | any agent |
| WS5 | Plain-language terminology | M | — (feeds WS2) | any agent |
| WS6 | DPS accuracy verification | L | — | data-minded agent |
| WS7 | Polish backlog (carried watch items) | S–M each | — | filler tasks |
| WS8 | Save & data hardening (audit 2026-12-23) | M | — | any agent |
| WS9 | Codex & navigation repair (audit) | M | — | any agent |
| WS10 | Stats & tools bugfix batch (audit) | S–M | — | any agent |
| WS11 | Accessibility & feedback consistency (audit) | M | — | any agent |

Only real dependency: WS5's terminology map should land before WS2-TC3
so the new panels are born with final labels. Everything else is
parallel-safe. File collisions are small — coordination via the board's
Files-in-progress column per AC4.

---

## WS1 — Mimic item purge (S)

**Goal:** the 'Mimic Storage' item never appears in any inventory view,
MP peer view, quick-add result, detail nav, or save migration — while
the dormant backpack machinery stays intact behind
`RunProvider.kBackpackEnabled` for a possible future return.

**Decisions locked:**
1. **Stop granting the bag when the flag is off.** The run-start grant
   (`run_provider.dart` ~lines 443/565) becomes conditional on
   `kBackpackEnabled`.
2. **Strip on load.** Run-restore/save-migration removes any existing
   'Mimic Storage' items (and their stash flags) when the flag is off —
   the user's current saves must come up clean. Anything stowed inside
   the bag spills back into the open inventory (already the filter
   behavior — keep it).
3. **Peer snapshots** (`peer_snapshots.dart` lines 36/114) mirror the
   same purge so MP partners never see the tile either.
4. **Quick-add must never offer it** — verify the catalog filter; if
   the bag is app-granted-only this is automatic, but prove it with a
   test.
5. Flag-on behavior unchanged (the feature can still come back).

**Acceptance:** fresh run + restored legacy save + MP peer view show
zero Mimic tiles with flag off; `flutter test` green incl. new purge
tests; flag-on path still passes the 7 skip-gated backpack tests when
flipped locally (not committed).

---

## WS2 — THEME CREATOR (XL)

**Goal:** replace the 5-stage studio with ONE simple screen:

```
┌─────────────────────────────────────────┐
│  THEME CREATOR                    [SAVE] │
├──────────────┬──────────────────────────┤
│  TABS        │                          │
│  ▸ Panels    │    LIVE ACTIVE-RUN MOCK  │
│  ▸ Colors    │    (real widgets, mock   │
│  ▸ Font      │     run, updates with    │
│  ▸ Effects   │     every change)        │
│  options for │                          │
│  active tab  │                          │
└──────────────┴──────────────────────────┘
```

**Locked decisions (user brief + CORE rulings):**

1. **Direct editing, no preset hoops.** Every control edits the ACTIVE
   look immediately. First edit of a built-in theme auto-forks it into
   the user's custom theme ("My Theme"); editing a custom theme
   overwrites in place. No "save preset to keep it" gates — persistence
   is automatic on every change.
2. **Live mock = real widgets.** The preview embeds the actual
   active-run player page (header, stat capsules, inventory tiles,
   dash capsules) driven by the existing mock RunProvider harness from
   the studio preview (`RunProvider.persistenceEnabled = false` —
   reuse, do not rebuild). It is NOT a screenshot and NOT a simplified
   mock — it is the real screen, so what you see is literally what you
   get.
3. **Layout.** Portrait phones: mock on top (~55% height, scaled to
   fit), tab bar + options below. Landscape/tablet/desktop: tabs left,
   mock right (matches the user's "left side shows tabbed options"
   mental model). TC1 confirms with a quick prototype — the invariant
   is *preview always visible while editing*, never behind a PREVIEW
   button.
4. **Four tabs, plain names** (terminology per WS5, these are the
   locked tab names): **COLORS** (panels/background/accents), **TEXT**
   (font + size), **EFFECTS** (particles, glow, ambiance), **EXTRAS**
   (bullets style, borders, misc). User said "panels, background, font,
   particles" — COLORS+TEXT+EFFECTS+EXTRAS covers exactly that space
   with room for the surviving knobs; final mapping in TC3.
5. **SAVE button** exports the current look as a named preset file —
   an optional share/backup gesture, never a requirement. **LOAD** is a
   simple flat list of presets + all built-in themes (one tap applies,
   then you keep editing freely).
6. **Active-run entry point.** During a run, the header menu (and the
   MP pause overlay menu) gains "Customize Theme" — opens the same
   Theme Creator. Edits overwrite the active theme live, mid-run.
7. **The old studio is retired.** `experience_studio_screen.dart` and
   its stage machinery are REMOVED once the Theme Creator covers the
   genuinely-used surface (theme pick, colors, font, particles,
   glow/ambiance, preset load/save). Features nobody used (per code
   archaeology: wizard stages, live-look drag pane, gallery/source
   split) die with it. This is the user's explicit direction —
   "it's too much."
8. **Theme application architecture** stays as-is underneath
   (AppTheme/ThemeFlair/VisualPrefs pipeline) — the Creator is a new
   simple UI over the existing engine, not a rewrite of the engine.

**Phases (claimable separately, in order):**

| Phase | Scope | Exit |
|-------|-------|------|
| TC1 ✅ DONE (2026-12-23, CORE) | Design doc + prototype: layout proportions at phone/landscape, edit-application model (auto-fork mechanics on `theme_custom_data`), what survives vs dies inventory | doc + throwaway proto, user nod not needed (autonomy granted) |
| TC2 — **DONE** (app `bdbca9b`, 2026-12-25) | Live-mock infrastructure: `ThemeMockRun` extracted to `lib/widgets/theme_creator/`, scale-to-fit 400px logical width, persistence-disabled provider, theme-reactive; studio repointed — zero duplication | isolation test green: renders scaled, re-rolls, zero persistence writes |
| TC3 — **DONE** (2026-12-25, CORE) | Four tab panels with working controls (uses WS5 terminology) | every control live-edits the mock — proven: fork-on-first-edit + effects-live assertions in `theme_creator_screen_test`; 320x568 + landscape overflow-free |
| TC4 — **DONE** (app `6a44a66`, 2026-12-25) | Direct-edit engine: auto-fork built-ins → My Theme, in-place overwrite, autosave, SAVE/LOAD preset sheets | 12/12 engine tests: fork fidelity (popriot flavor preserved), overwrite-in-place, debounce coalescing, atmosphere-filtered preset merge |
| TC5 — **DONE** (2026-12-25, CORE) | Entries (menu + settings + MP pause menu), studio retirement — 8,702 lines deleted | old studio gone, smoke migrated to Creator shell, suite green |

**Tests:** TC2–TC4 each land widget/unit tests; TC5 ends with full
suite green and analyze zero.

---

## WS3 — Home + settings hardening (M)

**Goal:** home screen (menu host) and settings screen render with
fixed fonts/layout regardless of system text-scale or narrow widths —
"nothing can break" — AND the settings IA matches reality.

**Already landed (2026-12-23, app `d99f1fa`):** settings reachability
restored — quiet menu gear + run-tools APP row, regression tests
pinned. The layout lock must account for the new menu gear.

**Decisions locked:**
1. Apply the gungeoneer-header pattern: `MediaQuery` override with
   `TextScaler.noScaling` scoped to the SETTINGS and HOME chrome
   (justified for chrome screens the way games do it — these are not
   reading surfaces). Long-form reading surfaces (item detail,
   Ammonomicon entries) keep respecting scale — out of scope here.
2. Prove it: widget tests pumping both screens at textScaler 1.0/1.4/
   2.0 and widths 320/390/768 — zero overflow exceptions, identical
   layout extents.
3. Fix whatever the tests expose (there will be casualties: settings
   rows with long labels, the hero card).
4. Note the philosophical split for the record: chrome = fixed,
   content = scalable. Documented in DESIGN.md.

4. **Settings IA repair** (audit evidence): the class doc promises
   "multiplayer, account/data, developer" sections that don't exist —
   either build them or fix the doc; dice roller visibility decision
   (action currently buried inside the collapsed DICE STYLE prefs
   panel); summary capitalization consistency ('OFF' vs 'Off' vs
   label — settings_tab.dart:117,157).
5. **Asset Viewer decision: wire it.** `asset_viewer_screen.dart` +
   `asset_votes.dart` are unreachable dead code since the corner-chip
   hide — but the user actively used the yay/nay curation tool for
   the v3.9.0 avatar prune. Re-wire under Settings → DEV TOOLS and
   make DEV TOOLS always visible (not run-only). Alternative if the
   user objects: delete both files.

**Acceptance:** overflow-test matrix green; settings IA matches its
doc; asset viewer reachable (or deliberately deleted); visual
spot-check on one device build.

---

## WS4 — Particle/ambiance optimization (M)

**Goal:** evidence-based performance truth for particles and ambiance.
"Run optimization tests" = measure first, fix what the numbers condemn.

**Decisions locked:**
1. **Build a perf harness first**: widget-test frame-budget benchmarks
   for `ParticleField` (each preset × typical counts), `AmbientGlow`,
   the menu drift layers, and the shader layer — measure build/paint
   cost per frame at 60fps budget (16.6ms), plus ticker/controller
   counts (the historical leak class).
2. **Audit passive cost**: every ParticleField instance's repaint
   behavior when idle/offstage/hidden; confirm TickerMode muting works
   on covered routes; count simultaneous tickers on the heaviest real
   screen (active run with effects + MP overlays).
3. **Fix only what measurements condemn** — no speculative rewrites.
   Known suspects already documented: preset-switch respawn cost
   (fixed once — verify the regression tests still guard it), cacheKey
   reuse, unnecessary shouldRepaint-true painters.
4. Deliverable includes a `docs/PERF_BASELINE.md` table — preset ×
   cost — so future work has a budget reference.

**Acceptance:** harness committed under `test/perf/`, baseline doc,
every condemned hotspot fixed or explicitly waived with numbers.

---

## WS5 — Plain-language terminology (M)

**Goal:** every customization label a non-developer instantly
understands, with a tooltip for anything non-obvious.

**Decisions locked:**
1. **Produce `docs/TERMINOLOGY_MAP.md` first** — current jargon →
   plain replacement → tooltip text. Examples of the register shift:
   - CURATED → "Built-in themes"
   - AMBIANCE → "Background mood"
   - CUSTOM LOOK → "My theme"
   - EQUIP → "Use"
   - CLONE EXISTING PRESET → "Copy a preset"
   - PARTICLES → "Floating particles"
   - LIVE LOOK → gone with the studio
   The full map is the deliverable — every user-visible customization
   string audited, not just these.
2. Tooltips everywhere a label can't carry meaning alone — the user
   explicitly asked: "tooltips needed".
3. Copy voice: second person rarely, imperative verbs for actions,
   no nouns-as-verbs, no developer words (preset/config/apply/params
   are borderline — judge per entry in the map).
4. WS2-TC3 consumes the map directly; surviving surfaces (settings
   toggles) get updated in-place.

**Acceptance:** map doc + zero jargon strings left in customization
surfaces (grep-verified list in the doc).

---

## WS6 — DPS accuracy verification (L)

**Goal:** every one of the 239 guns shows damage numbers a wiki-
checked player would call correct.

**Decisions locked:**
1. **Phase A — truth reference.** Write down the game mechanics as
   implemented: per-shot damage, shots per trigger pull, fire rate,
   clip size, reload time, charge time, burst mechanics, beam ticks —
   the sustained-DPS formula the EtG wiki uses. Source: wiki mechanics
   pages + existing verified special-case values (Gunderfury forms,
   Evolver stages etc. — already hand-verified, keep as goldens).
2. **Phase B — data audit.** For each of 239 guns: does guns.json
   carry the fields needed for mechanical computation (damage,
   fire_rate, reload_time, clip)? Produce the gap report — which guns
   can't be computed mechanically and must keep curated values.
3. **Phase C — verification harness.** Computed-vs-current-vs-wiki
   comparison table for all guns; classify mismatches (rounding,
   burst ignored, charge ignored, beam special-case, wiki wrong).
   Human-verified overrides live in a curated data file with a comment
   citing the wiki evidence — never silent magic numbers.
4. **Phase D — fix + pin.** Correct data/calculator; regression test
   that pins every gun's final DPS so future data merges can't
   silently regress accuracy.
5. Damage-multiplier audit (the regex-from-flavor-text path in
   `damage_calculator.dart`) is IN SCOPE — same verification standard
   for the top damage-affecting items.

**Acceptance:** per-gun verification table committed, mismatch count
zero or every mismatch individually documented + waived, pinning test
green.

---

## WS7 — Polish backlog (carried watch items, filler-sized)

Independent small tasks, claim individually:

| # | Task | Note |
|---|------|------|
| P1 | Reduced-motion sweep: flutter_animate has zero disableAnimations support — 33 `.animate()` sites need gating; design the helper then sweep | moderate care: chained-effects API constrains the helper shape |
| P2 | player_page vestigial excision: dead sort-pref writes, unreachable list-view/Dismissible branch, class-doc lies | internal only, zero user-visible change |
| P3 | Menu button grouping gap: commit to deliberate grouping (play actions vs tools, real visual separation) or normalize — pick grouping | taste call already locked: grouping |
| P4 | Home backdrop sprite bank dedup: both drift layers decode all 34 sprites independently — share one bank | small perf/memory hygiene |
| P5 | Synergy-scan recompute-per-build perf — the last live open-deferred from the old list (OPTIMIZATION_PLAN P1) | browse area |

---

## WS8 — Save & data hardening (M) — system audit 2026-12-23

Every finding verified against file:line by the audit. The save system
is fundamentally sound (double-buffer + tolerant migrations) — these
are the holes in the safety net.

| # | Finding (evidence) | Severity | Fix direction |
|---|--------------------|----------|---------------|
| S1 **DONE 2026-12-23** `305514a` — one-shot home dialog + widget tests | `_saveWasCorrupt` set but NO UI reads it — a user whose run silently died gets zero notice (run_provider.dart:128,185) | P1 | one-shot surfacing on HomeScreen after loadData |
| S2 **DONE 2026-12-23** `068f636` — flushSave on paused/inactive | No save flush on backgrounding — 400ms debounce + isolate encode window loses the last second of play if the OS kills the app (run_persistence.dart:37-43,130-147) | P1 | WidgetsBindingObserver: cancel debounce + synchronous flush on paused/inactive |
| S3 **DONE 2026-12-23** `068f636` — memory-seeded known-good backup | Backup promotion copies `current_run` without validating it parses — small double-loss window (run_persistence.dart:137-143) | P2 | validate before promotion, or back up last-known-good string |
| S4 **DONE 2026-12-23** `760cbb2` — trackers embedded in run blob `specials` | ~23 sequential prefs writes for special trackers OUTSIDE the atomic run blob — kill mid-sequence desyncs trackers from inventory (special_trackers.dart:724-755) | P2 | serialize specials into RunState.toJson or one JSON map write |
| S5 **DONE 2026-12-23** `068f636` — future-chain serialization | Concurrent `_saveRun` not serialized — out-of-order completion can land an older state last (run_persistence.dart:130-147) | P2 | future-chain or monotonic save counter |
| S6 **DONE 2026-12-23** `90af10b` — row salvage + offline copy | One bad row in guns/items.json bricks the app + error copy says "check your connection" on a fully offline app (run_provider.dart:290-293, home_screen.dart:78-87) | P2 | per-entry salvage into `_assetLoadFailures`; fix copy |
| S7 **DONE 2026-12-23** `760cbb2` — `'v': 2` envelope, migration branches on it | No save schema version — migration relies on field-presence heuristics (run_state.dart:107-114) | P3 | add 'v' key, branch migrations on it |
| S8 **DONE 2026-12-23** `90af10b` — per-row skip | Shrine parse hard-casts `j['name'] as String` — one malformed entry errors the whole codex (ammonomicon_screen.dart:270) | P3 | `as String? ?? ''`, skip empties |

**Acceptance:** kill-mid-save fault-injection tests for S1/S2/S3;
corrupt-row fixtures for S6/S8; suite green.

---

## WS9 — Codex & navigation repair (M) — codex audit 2026-12-23

| # | Finding (evidence) | Severity | Fix direction |
|---|--------------------|----------|---------------|
| C1 **DONE 2026-12-23** `480f9c3` — per-player + SPLIT state | SynergyDetailScreen marks cross-player synergies "ACTIVE IN LOADOUT" — evaluates combined P1+P2 inventory while every other surface correctly evaluates per-player (synergy_detail_screen.dart:31-37,95) | P1 | per-player completion + optional "SPLIT P1+P2" state |
| C2 | AllSynergiesScreen cards are dead-ends — no tap-through to detail, effect text hard-truncated at 2 lines (all_synergies_screen.dart:359-431) | P2 | ScaleButton → SynergyDetailScreen |
| C3 ✅ **DONE 2026-12-23** `ce78929` | Ammonomicon system-back pops the whole screen from any depth — in-app back steps up one level, hardware back doesn't (no PopScope; browse_screen.dart:122-128 has the pattern) | P2 | PopScope step-up conversion |
| C4 ✅ **DONE 2026-12-23** | Browse FAVS filter + heart badges go stale after toggling a heart in item detail — build selects only runState, not the favourites revision (browse_screen.dart:119) | P2 | select favourites-revision too |
| C5 | Ammonomicon re-parses 7 JSONs on every open — no caching (ammonomicon_screen.dart:219-263); EmoteSpriteCatalog re-parses guns/items on the UI thread instead of using provider data (emote_sprite_catalog.dart:59-75) | P2 | static cache after first load; build catalog from RunProvider |
| C6 | DestroyBanner uses the popped screen's context for the snackbar (item_detail_screen.dart:374-393) | P3 | capture messenger before pop |
| C7 | Wiki button swallows launch failures silently — gungeoneer detail already has the clipboard-fallback pattern (item_detail_screen.dart:474-484 vs gungeoneer_detail_screen.dart:237-253) | P3 | unify on the fallback pattern |
| C8 | `_SynergyRow` is StatefulWidget with zero state (entity_synergies_view.dart:249-276) | P3 | convert to Stateless |
| C9 | Misleading empty-state copy under FAVS/type filters — "The Gungeon keeps its secrets" when the user just has no favourites yet (browse_screen.dart:1230-1241) | P3 | branch message on filter kind |
| C10 — semantics half **DONE 2026-12-23**; long-press entry OPEN | CoolCurse ± buttons announce wrong semantics — Unicode minus vs ASCII check, `'+.5'` reads as `'+5'` (cool_curse_screen.dart:409-411); solo entry is a hidden long-press | P3 | explicit semantic labels; tap-vs-longpress decision |

**Acceptance:** co-op fixture test for C1; navigation tests for C2/C3;
rebuild-count test proving C4; suite green.

---

## WS10 — Stats & tools bugfix batch (S–M) — chrome audit 2026-12-23

| # | Finding (evidence) | Severity | Fix direction |
|---|--------------------|----------|---------------|
| T1 **DONE 2026-12-23** `058cccc` — scoped resets, dead combined removed | `resetManualStats()` zeroes BOTH coolness+curse from a single-stat screen — resetting manual coolness silently wipes manual curse (stats_detail_screen.dart:43-47; scoped resetCoolness/resetCurse exist unused) | P1 | call the scoped reset |
| T2 **DONE 2026-12-23** `d48460d` — dynamic range, no snap | Stats slider snaps values >15 down to 15 on first touch — curse range is ±100 in the provider but the slider maxes at 15 (stats_detail_screen.dart:114-207) | P2 | extend range or out-of-range state |
| T3 **DONE 2026-12-23** `d48460d` — commit-on-release both controls | Slider drag spams the event log — every tick writes a RunLogEntry, a 0→10 drag writes ~20 entries (run_provider.dart:1229-1261) | P2 | commit onChangeEnd or debounce logging |
| T4 | ~~Robot cross-slot inflation~~ **VERDICT 2026-12-23: false positive** — `_autoTrackRobotJunk` is gated on the PICKING player's character, so single-robot co-op is correct in both slots (pinned by `robot_junk_tracking_test.dart`). Residual edge: DUAL-robot co-op shares one counter — per-slot trackers would be a data-model refactor; deferred as not worth it | RESOLVED | documented + tests pinned |
| T5 | Quiz home shows blank body while progress loads — elsewhere the app uses skeletons (quiz_home_screen.dart:136-170) | P3 | loader/skeleton |
| T6 ✅ **DONE 2026-12-23** — scale-aware cell height; verdict: fit at 1.4× cap, overflowed at 2.0× | Shrine tile grid likely overflows at 320px/1.4× — fixed aspect 0.78 with rigid column content (shrine_picker_screen.dart:124-141) | P3 | verify with overflow test, then fix |
| T7 | Effects-summary screen unreachable in the empty case — dead-ish state (active_run_helpers.dart:142-157) | P3 | open always or cut the state |
| T8 | Settings IA/doc mismatches + summary capitalization — folded into WS3 item 4 | — | see WS3 |

Each fix lands with a regression test. Batchable in any order.

---

## WS11 — Accessibility & feedback consistency (M) — cross-cutting audit

| # | Finding (evidence) | Severity | Fix direction |
|---|--------------------|----------|---------------|
| A1 | ScaleButton — the app's primary interactive widget (56 usages incl. every menu button) — has zero semantics support: no button role, no labels, no long-press hints for screen readers (scale_button.dart) | P2 | optional semanticLabel/onLongPressHint params + Semantics wrapper; sweep top surfaces |
| A2 | Haptics coverage inconsistent — several interactive screens never call Haptics (shrine_picker, damage_breakdown, all_synergies); verify per-screen whether interaction widgets compensate | P3 | audit + unify on the smooth-jazz standard |
| A3 | Bug-report affordance patchy — present on Settings/Quiz/StatsDetail, absent on CharacterSelect/ShrinePicker/DamageBreakdown/EffectsSummary | P3 | shared AppBar action helper or deliberate cut |
| A4 | Semantics usage thin overall — ~18 Semantics widgets in 201 files; core interactions rely on text content alone | P3 | fold into A1 sweep priorities |
| A5 | Wakelock held unconditionally app-wide forever (main.dart:27) — comment scopes intent to runs/MP but implementation is global; battery cost on menu/browse | P2 | scope wakelock to active-run/MP surfaces via route observer |
| A6 | Avatar picker/frame decodes lack cacheWidth — ~320 full-res decodes through imageCache on a fast picker swipe (avatar_picker.dart:415, avatar_frame.dart:91) | P3 | cacheWidth 256 for consistency |

---

## Execution notes for claiming agents

- Read `AGENTS.md` (root) + `gungeon_mate/AGENTS.md` FIRST — board
  protocol AC1–AC7 applies. Claim a slot, update Files-in-progress
  before touching shared surfaces.
- Flutter: `C:\src\flutter\bin\flutter.bat` (never bare `flutter`).
  JAVA_HOME for builds: `C:\Program Files\Android\Android Studio\jbr`.
- Gate per workstream: `flutter analyze` zero + `flutter test` green.
- Commit style: scoped prefix (`feat(theme-creator):`, `fix(dps):`,
  `perf(particles):`, `docs:`). Commit after each task, push nothing.
- The user is playing the v3.9.0 APK — UX feedback loops are fast;
  prefer small verifiable increments over big-bang rewrites (WS2
  phases enforce this).
