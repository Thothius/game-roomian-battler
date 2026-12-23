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
| WS3 | Fixed-layout home + settings | M | — | any agent |
| WS4 | Particle/ambiance optimization | M | — | any agent |
| WS5 | Plain-language terminology | M | — (feeds WS2) | any agent |
| WS6 | DPS accuracy verification | L | — | data-minded agent |
| WS7 | Polish backlog (carried watch items) | S–M each | — | filler tasks |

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
| TC1 | Design doc + prototype: layout proportions at phone/landscape, edit-application model (auto-fork mechanics on `theme_custom_data`), what survives vs dies inventory | doc + throwaway proto, user nod not needed (autonomy granted) |
| TC2 | Live-mock infrastructure: embeddable mock player-page widget, scaled/letterboxed, persistence-disabled provider, theme-reactive | renders in isolation test |
| TC3 | Four tab panels with working controls (uses WS5 terminology) | every control live-edits the mock |
| TC4 | Direct-edit engine: auto-fork built-ins → My Theme, in-place overwrite, autosave, SAVE/LOAD preset sheets | editing built-in forks; editing custom overwrites; restart persists |
| TC5 | Entries (menu + active-run header menu), studio retirement, dead-code purge, tests migrated | old studio gone, suite green |

**Tests:** TC2–TC4 each land widget/unit tests; TC5 ends with full
suite green and analyze zero.

---

## WS3 — Fixed-layout home + settings (M)

**Goal:** home screen (menu host) and settings screen render with
fixed fonts/layout regardless of system text-scale or narrow widths —
"nothing can break."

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

**Acceptance:** overflow-test matrix green; visual spot-check on one
device build.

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
