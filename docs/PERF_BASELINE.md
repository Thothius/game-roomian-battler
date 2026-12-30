# PERF BASELINE — particles & ambiance (WS4)

Captured 2026-12-25, harness `test/perf/particle_perf_test.dart` (run:
`flutter test test/perf/`). **Read the methodology section before
trusting any number in here.**

## What this harness can and cannot measure

Widget tests never touch a GPU rasterizer — `Canvas` ops are recorded,
not rasterized. The wall-clock cost below is therefore **CPU-side op
generation + build/layout pipeline work in the debug VM**, not device
frame time. Consequences:

- Numbers are **comparative within a run, noisy across repeats**:
  ±20% variance between identical measurements is normal, and the
  first measurements in a fresh process carry JIT warmup (the harness
  pre-warms 90 frames, which removes most — not all — of it).
- **Raster-bound costs are invisible here.** MaskFilter blurs, shader
  complexity, large soft shadows cost real GPU time on device but
  nearly nothing in this harness. True raster profiling needs
  `flutter run --profile` + the performance overlay on a device.
- What IS absolute and trustworthy in this harness: **ticker counts**
  (vsync registrations — the historical leak class) and **order-of-
  magnitude CPU blowups** (the 30 ms ceiling is ~400× the empty-frame
  floor; only genuine explosions trip it).

## Absolute findings (trustworthy)

| Probe | Result | Verdict |
|---|---|---|
| Tickers per mounted ParticleField | exactly 1 | clean |
| Ticker count with TickerMode disabled (covered route) | 0 | clean — passive cost zero |
| Ticker count after rebuild storm (2 stacked fields × 5 rebuilds) | 2, stable | no leak |
| Empty scaffold pump floor | ~75 µs/frame | harness noise floor |
| Marginal cost per particle (16→64, gungeonDust) | ~4 µs/particle/frame (debug VM) | fixed painter overhead dominates |

## Comparative CPU matrix (indicative, debug VM, count 16)

Cheap class (~350–600 µs/frame): moonlight, auroraVeil, heroicBlades,
gunpowderSmoke, circuitTraces, catPaws, rainbowConfetti, bulletKin,
heartContainers, cursedSkulls, jamHexes, paradoxShards, dragunScales,
unicornSparkles, cosmicDust, brassCasings, goldenSparkle, boneShards.

Hot class (~1100–2000 µs/frame): forgeEmbers, lightningBolts,
bulletHell, cursedSmoke, shellCasings, gungeonDust, masterRounds,
frostShards.

**The split does not correlate with any config feature** (shape,
links, size, glow — checked all). Repeat-measurement variance is the
same order as the class gap, so the "hot class" is **not condemned** —
it is noise-suspect. Nobody may be optimized on this evidence.
AmbientGlow reads ~370–420 µs/frame — same class as cheap presets.

## Waived suspects (with numbers/reasoning)

1. `_ParticlePainter.shouldRepaint => true` — **waived**. The field
   animates perpetually: every vsync tick moves particles, so every
   frame genuinely changes. A conditional repaint would never skip.
2. Preset-switch respawn cost — already guarded by regression tests
   (`particle_engine_test.dart`: "preset change respawns without
   exception", "same-content colorsOverride does not respawn") — the
   identity-compare fix holds; rebuild storms don't multiply tickers
   (proven above).
3. Debug-VM paint cost differences between presets — **waived pending
   device evidence**. If a device profile ever condemns a preset,
   record raster ms here and only then optimize.

## Regression tripwires (the harness's actual job)

- Any preset × 16 exceeding 30 ms/frame CPU in the harness = explode
  class bug (op-count explosion) — fail.
- Ticker counts other than exactly-N-per-visible-field = leak — fail.
- TickerMode-disabled ticking ≠ 0 = passive-cost regression — fail.

## Second measurement layer — painter-isolated cost probe (2026-12-29)

`debugMeasurePaintCost` (test-visible probe in `particle_engine.dart`)
complements the widget-pipeline harness above: it runs `_ParticlePainter`
in isolation over a recording canvas with a deterministic particle
distribution (count 28, 400×800, opacity 0.8, trails seeded). Same
caveat: CPU recording cost only, relative within a run, ±30% machine
variance observed — under parallel agent/build load observed spikes
exceed 2× (forgeEmbers 1738µs vs ~650µs baseline, 2026-12-30). The
tripwire test therefore takes the **best-of-3 minimum** per preset:
load only inflates wall-clock cost, so the minimum is the truest
signal and keeps the guard flake-free without masking real regressions.
**Regression pins live in `test/particle_perf_guard_test.dart`.**

### What the isolation bought that the pipeline harness could not show

- **Single-variable decomposition.** The comparative matrix above
  honestly could not condemn anything because cross-preset variance
  drowned the signal. A/B-ing the SAME config with one flag flipped
  isolates it: **line-links cost +313µs at count 28** (cosmicDust
  531µs with vs 218µs without) — the O(n²) pair loop with per-pair
  `LinearGradient.createShader` allocation is the single biggest
  cost factor in the system. Still small against the 16.6ms budget —
  documented, not condemned — but this is the number to watch if
  counts ever grow past 32 (spatial hashing, per the painter comment).
- **Count scaling curve (forgeEmbers):** 8→214µs, 16→535µs,
  28→655µs, 48→689µs — sublinear at high counts (alpha-culling skips
  work); curated counts ≤ 28 confirmed safe.
- **Glow cost ranking** (preset clustering): multi-circle glows
  (cursed/ripple/plasma/prism) > smokey's large blur radius >
  pulse/neon/aurora/ember > none.

### Real defect this layer caught — fixed

**Shimmer alpha overflow**: the shimmer peak boosts alpha up to ~1.5×,
then ember glow multiplies it past 1.0 — `HSLColor.fromAHSL` asserts
in debug, invalid color in release. All 19 shimmer-enabled presets
affected. Fixed with a clamp at the source; regression-pinned in the
guard test ("shimmer+alpha-amplification must not throw").

### Structural guards verified live (do not regress)

1. Ticker idle-stop — particle field stops at opacity 0; touch
   sparkles stop when empty and wake on next tap (verified: stop at
   `_onFrame`, wake at `_spawnTouchSparkles`).
2. Menu-hidden layers leave the widget tree entirely — controllers
   dispose with them.
3. Reduced-motion skips every animated layer.
4. Mud guard drops the second particle field at ambienceLoad ≥ 4.
5. Content-compare on colorsOverride prevents respawn churn.

## Recommendations for future perf work

- For real frame cost: `flutter run --profile` on the weakest target
  device, performance overlay on, active run + full effects.
- If blur-heavy presets (smoke classes) are ever suspected on device,
  measure raster thread ms specifically — invisible in this harness.
