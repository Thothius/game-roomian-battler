# PERF_BASELINE — particle/ambiance cost audit (WS4, 2026-12-29)

Measurement methodology + results for the ambient effects stack.
**Rule honored: fix only what measurements condemn.**

## Methodology

`debugMeasurePaintCost` (test-visible probe in `particle_engine.dart`)
runs the real `_ParticlePainter` over a recording canvas for 60 synthetic
frames with a deterministic representative particle distribution
(count 28, 400×800 field, opacity 0.8, trails seeded when configured).

**What this measures:** CPU recording cost per frame — op emission,
per-frame allocations (notably `LinearGradient.createShader` per linked
pair), HSL conversions, trig. **What it does not:** GPU raster cost —
blur mask filters dominate there and scale with covered area. Treat
numbers as *relative comparisons within one run*, not absolute frame
truth: VM warmup variance across runs was observed at ±30%
(forgeEmbers measured 472µs and 655µs in separate processes).

Frame budget context: 16.6ms at 60fps. Even the worst preset's CPU
cost is ~4% of budget — the system is fundamentally healthy at
curated counts (16–28). The dangers are scaling and stacking, addressed
by structural guards below.

## Baseline table (count 28, µs/frame, sorted worst-first)

| µs | preset | glow | links | trail | notes |
|---:|---|---|---|---|---|
| ~470-650 | forgeEmbers | smokey | — | 0.4 | worst in catalog: trail+blur combo |
| ~365 | frostShards | pulse | — | — | |
| ~330 | cosmicDust | ripple | yes | — | links dominate — see decomposition |
| ~300 | cosmicStars / stainedGlass / voidRift | pulse/prism/ripple | yes | — | link-carried |
| ~220-270 | blankShells / lightningBolts / paradoxShards / jamHexes / solarFlare | mixed | mixed | some | |
| ~150-200 | cursed family, gungeonDust, toxicBubbles, unicornSparkles, moonlight, dragunScales | mixed | — | — | **the curated-theme band — all healthy** |
| ~50-110 | brassCasings, rainbowConfetti, heroicBlades, circuitTraces, hegemonyCredits, bulletHell, gunpowderSmoke, auroraVeil, shellCasings, bulletKin, heartContainers, crystalLattice, masterRounds | mostly none/smokey | — | — | no-glow presets are cheapest |

## Cost decomposition (isolated measurements)

- **Line links: +313µs at count 28** (cosmicDust 531 vs 218 without).
  The single biggest cost factor. O(n²) pair loop = 378 pairs at 28,
  each allocating a `LinearGradient` shader per frame. Painter comment
  already flags: above ~64 particles switch to spatial hashing.
- **Trails: heavy** — forgeEmbers (trail 0.4) is 2-3× its no-trail
  siblings. Each trail point is an extra blurred circle.
- **Glow effect cost ranking** (approximate, from preset clustering):
  cursed/ripple/plasma/prism (multi-circle) > smokey (large blur radius)
  > pulse/neon/aurora/ember > none.
- **Count scaling (forgeEmbers):** 8→214µs, 16→535µs, 28→655µs,
  48→689µs — sublinear at high counts (alpha-culling skips work), but
  the curve says: keep curated counts ≤ 28, never expose 48+.

## Real defect found and fixed during the audit

**Shimmer alpha overflow** — the shimmer peak boosted alpha to ~1.5×,
then ember glow multiplied it past 1.0: `HSLColor.fromAHSL` asserts in
debug, invalid color in release. Affects all 19 shimmer-enabled presets.
Fixed with a clamp at the source (`alpha.clamp(0.0, 1.0)` after the
shimmer boost) — the visual peak is unchanged since alpha can't exceed
opaque anyway. Regression-pinned in `particle_perf_guard_test`.

## Structural guards already in place (verified, do not regress)

1. **Ticker idle-stop** — particle field stops at opacity 0; touch
   sparkles stop when the last sparkle dies and wake on next tap.
2. **Menu-hidden layers leave the tree entirely** — controllers
   dispose, zero cost on the home menu.
3. **Reduced-motion** skips all animated layers (particles, shader,
   glow, sparkles, wobble, video).
4. **Mud guard** — with 4+ heavy ambience layers on, the second
   particle field is dropped as the most disposable layer.
5. **Content-compare on colorsOverride** — prevents respawn churn
   on every parent rebuild (identity-compare would clear the field
   every frame for schema users).

## Regression guard

`test/particle_perf_guard_test.dart` — three pins:
- no preset exceeds 1000µs/frame at count 28 (generous tripwire —
  catches catastrophic regressions, tolerant of machine variance)
- line-links delta stays under 600µs at count 28 (forces the
  spatial-hashing conversation if it balloons)
- shimmer+alpha-amplification combinations must not throw

## Guidance for future work

- Curated theme counts ≤ 28 are fine — do not "optimize" what the
  measurements don't condemn.
- Adding a preset? Run the guard; if it trips, prefer smaller blur
  radius or fewer multi-circle glow passes over compromising the look.
- If particle counts above 32 ever ship: implement spatial hashing for
  links FIRST (the painter comment marks the spot).
- GPU raster measurement requires on-device profiling (`flutter run
  --profile` + performance overlay) — out of CI scope by construction.
