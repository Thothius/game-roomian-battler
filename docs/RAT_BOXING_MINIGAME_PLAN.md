# Rat Gym — Implementation Reference & Roadmap

> Status: **PLAYABLE DEBUG DEMO — NOT RELEASE-GATED YET**.
> Engine, full fight, drill picker, button deck, HUD, haptics, and the
> manifest-driven extracted-sprite renderer are committed in the app.
> The main-menu entry is `kDebugMode`-gated until an on-device feel pass
> validates the fight.
>
> Mechanics authority: `RAT_BOXING_EXTRACTED_RULES.md`.
> Original pre-implementation research plan:
> `archive/RAT_BOXING_MINIGAME_PLAN_preimplementation_2026-12-30.md`.
> Where either document conflicts with the extraction bible, extraction wins.

Last consolidated: **2026-12-30**, app head `16c6aab` plus later docs-only
commits.

---

## 1. Current implementation state

| Area | State | Evidence / notes |
|---|---|---|
| Rules engine | Implemented | Pure-Dart `RatAiController`, no game engine dependency. |
| Timing table | Implemented from extraction | `rat_timing.dart` uses decompiled frame timing and player-state constants. |
| Full fight | Implemented | Three phases, 120-second timer, HP/super/star economy, stochastic attack selection. |
| Drill mode | Implemented | Per-attack drills use effectively infinite HP/timer; picker groups attacks by round. |
| UI shell | Implemented | `rat_boxing_screen.dart`, arena, HUD, seven-input control deck, verdict flashes. |
| Sprite renderer | Implemented | `rat_sprite_library.dart` loads an external extracted bundle; shape fallback remains. |
| Player rendering | Partial | Player gloves are still shapes; rat can render as real pixel sprites. |
| Menu entry | Implemented but debug-gated | `kDebugMode` only until on-device validation. |
| Device validation | **Next gate** | Demo package exists at root `ratbox-demo/`; user/device feel pass is required. |
| Release readiness | Not ready | Do not ungate or advertise as finished before feel/polish/full gate. |

Key app commits in order:

- `3d60091` — pure-Dart rulebook/state machine and timing table.
- `452e49e` — drill UI shell and first extraction correction pass.
- `d29e36e` — main-menu entry and visual overhaul.
- `3c9529a` — player-side fidelity pass.
- `1da5992` — stochastic full-fight AI.
- `e611ef8` — seeded perfect-player simulation proof.
- `f78fdfc` — manifest-driven real sprite renderer.
- `16c6aab` — main-menu entry debug-gated pending device validation.

---

## 2. Product contract

Rat Gym is a reaction/recognition trainer for the Resourceful Rat
Punch-Out phase: read the tell, choose the correct defense inside the
window, punish the opening, and build toward super damage. It is not a
bullet-hell, physics game, or free-movement fighting game.

User-facing modes:

1. **Full Fight** — authentic three-phase fight, real HP, 120-second
   mech timer, stochastic weighted AI.
2. **Attack drills** — isolated attacks grouped by round, with infinite
   attempts and immediate verdict feedback.

Entry decision is already made: **main menu → Rat Gym**. The entry is
currently hidden outside debug builds. A codex link remains optional
future polish, not a requirement for validation.

Control decision is implemented: a seven-button thumb-first deck, not a
gesture-only layout.

---

## 3. Fidelity errata discovered during documentation consolidation

Consolidation audit 2026-12-30 found four extraction-backed mismatches
still present in the committed engine at app `16c6aab`. These must be
fixed or explicitly accepted before the menu entry is ungated:

1. **Tail whip damage is still 10** in `_impactDamage`; extraction says
   **20**.
2. **Box return damage is still 10** (`playerPunchDamage × 2`); extraction
   says `ReturnDamage = 20`.
3. **Brass Knuckles and Pirouette 3★ instant-KO rules are missing**;
   `_resolveSuper` handles taunt and tail-whip skips only.
4. **Heal cap counts attempts, not successful heals**;
   `_healsUsedThisBar` increments when the heal attack begins. Extraction
   says the cap is `SuccessfulHeals`, so an interrupted cheese attempt
   should not consume one of the two successful heals.

These are engine fidelity bugs, not documentation ambiguity. They do not
invalidate the demo package as a feel prototype, but they do invalidate
any claim that the fight is fully faithful.

A fifth item is a validation task rather than a proven bug: the engine
follows the community/wiki visual dodge mapping (straight punch toward
the ready fist, uppercut away), but extraction only proves the underlying
`IsLeft` predicates. Validate sprite orientation before calling the
mapping exact.

---

## 4. Mechanics that must not regress

These are extraction-backed invariants. Treat them as regression-test
requirements, not tuning suggestions.

### Core fight state

- Rat HP: 100 per phase × 3 phases.
- Player HP: 100.
- Mech timer: 120 seconds; expiry loses the fight.
- First offensive input starts the fight loop after the intro/idle state.
- Phase transitions refill the rat to 100 over a 2.5-second untouchable
  transition.

### Player offense

- Jab damage: 5.
- Punch commitment/cadence: 250 ms.
- Input buffer: 100 ms.
- Super damage: flat 15 × stars consumed; 1★=15, 2★=30, 3★=45.
- Star cap: 3.
- Stars reset only on hits dealing 4+ damage. The cheese counter-smack
  deals 3 and therefore does not reset stars.
- Chain caps: 3 same-side or 6 alternating after normal openings; 5
  same-side or 10 alternating from dizzy openings.
- Chain sustain is input-driven: each hit must land within the rat's
  600 ms hit-reaction window. It is not a single flat opening timer.

### Player defense

- Duck: fixed 700 ms.
- Dodge: fixed 400 ms.
- Block: fixed 600 ms.
- Player hitstun: 417 ms input lockout; inputs may buffer.
- Blocking an attack marks it `WasBlocked` and prevents counter/parry
  hits on that attack. Block is safe but gives up offense.
- Defense inputs are tap-activated fixed commitments, matching the real
  game; do not redesign them as hold-to-defend without explicit user
  direction.

### Exhaustion

- Max exhaust: 4.35.
- Punching the rat's guard adds 1.0.
- Recovery: 0.2 per second.
- Exhausted state lasts about 3 seconds.
- Taking a hit resets the exhaust level.
- Cheese counter forces a 1.45-second exhaust state directly.

### AI selection

Full fight is not a scripted cycle. It uses the decoded stochastic model:

- attack rolls use SliceProbability-style timing;
- phase pools are weighted slices;
- taunts have a 5-second cooldown and heal constraints;
- the rat reactively blocks player attacks when idle;
- player supers can provoke counter-punches.

Drill mode intentionally uses scripted repetition because it is a
training mode.

### Instant-KO / phase-skip rules

- Tail whip: any super (1★+) instant-KOs the phase.
- Brass knuckles: 3★ instant-KO.
- Pirouette: 3★ instant-KO.
- Laugh taunt: 2★+ instant-KO.
- Instant-KO knockdowns trigger the Casey cheat swing: duck or block.

### Damage values worth remembering

- Punch: 10.
- Uppercut: 20.
- Lunge: 35.
- Tail whip: 20.
- Brass knuckles: 20.
- Casey: 10.
- Box return: 20.
- Cheese counter-smack: 3.

---

## 5. Architecture map

```text
lib/screens/rat_boxing_screen.dart       screen shell, picker, ticker, verdicts
lib/widgets/ratbox/arena.dart            fight theatre, sprite/shape rendering
lib/widgets/ratbox/controls.dart         seven-button input deck
lib/widgets/ratbox/hud.dart              HP, stars, timer, fight status
lib/services/ratbox/rat_ai.dart          pure-Dart rules engine / state machine
lib/services/ratbox/rat_timing.dart      extracted constants + preset scaling
lib/services/ratbox/rat_sprite_library.dart  external sprite bundle loader
```

Tests:

```text
test/rat_ai_test.dart              rulebook/unit coverage
test/rat_boxing_widget_test.dart   widget smoke/layout coverage
test/rat_simulation_test.dart      seeded perfect-player/passive-player proofs
test/rat_sprite_library_test.dart  bundle parsing/lookup/runtime behavior
test/rat_sprite_visual_test.dart   visual harness, self-skipping without bundle
```

Engine boundary rule: `rat_ai.dart` and `rat_timing.dart` stay pure Dart
and deterministic/injectable. UI events, haptics, colors, and sprite
rendering belong in the Flutter shell.

---

## 6. Sprite bundle and copyright rules

The extracted Enter the Gungeon assets are copyrighted and must never be
committed or bundled into the app.

Current delivery model:

- `etg-extract/` is local-only research/extraction material, gitignored.
- `ratbox-demo/` is a local demo package, gitignored.
- `ratbox-demo/ratbox_bundle/` is copied manually to the device external
  files directory.
- Without the bundle, Rat Gym runs with the shape-drawn fallback rat.
- With the bundle, the picker shows the pixel-rat sprite mode and frame
  count.
- The rebuild script is `etg-extract/pack_ratbox_bundle.py`; it is also
  local-only because it depends on extracted assets.

Follow `ratbox-demo/README.txt` for the current demo install procedure.
Never “fix” copyright friction by copying the bundle into `assets/`.

---

## 7. Verification evidence

Timestamped closeout evidence from the Rat Gym lane:

- 77/77 ratbox-focused tests green at lane closeout.
- `flutter analyze` clean at lane closeout.
- Seeded perfect-player simulation wins inside the 120-second timer for
  seeds 11, 42, and 1337.
- Passive-player simulation loses on the timer.
- Sprite loader/unit tests cover manifest parsing and runtime behavior.
- Visual harness is self-skipping when no external bundle exists.

These are timestamped facts, not eternal current-suite claims. Re-run the
gate after any future engine/UI change and record the new timestamp.

---

## 8. Remaining work, in order

1. ✅ DONE 2026-12-30 in app `d21c457` — **Fix the four fidelity errata in §3** —
   small, objective engine corrections with regression pins: tail-whip
   damage, box-return damage, brass/pirouette instant-KO, successful-heal
   counting. Six pins in the U-063 test group; 83/83 ratbox suite green.
2. **On-device feel pass** — install the debug APK, push the external
   bundle according to `ratbox-demo/README.txt`, and play full fight plus
   drills. This is the gate for feel and release polish.
3. **Fix feel-pass findings first** — do not add new polish before
   correcting input feel, readability, timing perception, layout, or
   performance issues observed on-device.
4. **Combo visual fidelity** — alternate the correct punch clips per
   combo beat instead of repeating one side.
5. **Player-side rendering** — gloves are still shapes; decide whether
   extracted player sprites, stylized shapes, or a hybrid is correct.
6. **Exhaust meter UI** — the engine tracks exhaust level/state; the
   player needs legible feedback before guard-spam punishment feels fair.
7. **Difficulty preset UI** — timing scaling exists in `RatTiming`, but
   Coaching/1:1/Instagib selection is not yet a polished user flow.
8. **Audio decision** — the app currently ships no audio. Do not add
   sound assets casually; user decision required.
9. **Full verification gate** — analyze, full test suite, device pass.
10. **Ungate menu entry** — only after fidelity fixes, validation, and
    user acceptance.

Optional later polish: codex/boss-page link, cosmetic loot/key readouts,
accessibility pass, landscape tuning, persisted drill stats. None of
these blocks the first validation loop.

---

## 9. Historical research notes

The pre-implementation plan is archived because it contains useful
research provenance but also superseded claims:

- wiki/community estimates before decompilation;
- scripted-cycle assumptions later replaced by stochastic attack pools;
- percentage-based super damage claims later proven false;
- a post-super counter-jab claim not found in the decompile;
- early timing estimates replaced by exact frame data.

Use the archive to understand why decisions were made. Do not implement
from it directly.
