# ARCHIVED — Rat Boxing Extracted Rules Pre-Reconciliation Snapshot

This is the original extraction dump as it existed before editorial
reconciliation on 2026-12-30. It preserves the full evidence trail,
including the original correction queues and the contradictory stale
"still open" list. Use the live `../RAT_BOXING_EXTRACTED_RULES.md` for
current authoritative mechanics and `../RAT_BOXING_MINIGAME_PLAN.md` for
implementation status.

---

# Rat Boxing — Extracted Rules (Authoritative, from Enter the Gungeon decompile)

Source: `Assembly-CSharp.dll` decompile (dnSpy) + UnityPy asset extraction from
`X:\Games\Enter the Gungeon` (install verified present 2026-12-30).
Classes: `PunchoutAIActor`, `PunchoutPlayerController`, `PunchoutGameActor`,
`PunchoutController`. Anim data: tk2d clip library `pid=-5247813725248651603`
in `enemies_base_001` (257 clips). This document SUPERSEDES all wiki/Gemini
estimates wherever they conflict.

## 1. Frame data → milliseconds (clip fps × frames)

| Clip | fps | frames | duration | Key frames |
|---|---|---|---|---|
| rat_punch_left/right | 12 | 12 | 1000ms | flash f3 (250ms, 2.5f dur), CanBeHit f3–5.5 (250–458ms), impact f7 (583ms) |
| rat_punch_*_miss | 12 | 8 | 667ms | whiff recovery — hittable entire time |
| rat_uppercut_left/right | 12 | 14 | 1167ms | impact f8 (667ms), CanBeHit only f>8 (after impact) |
| rat_super (lunge) | 12 | 22 | 1833ms | far-away f2–15, flash f15 (1250ms, 1f dur), CanBeHit f15 or f≥17, impact f16 (1333ms) |
| rat_tailwhip | 12 | 16 | 1333ms | impact f11 (917ms), parry window f8.5–10 (708–833ms), NO flash |
| rat_tailwhip_hit | 8 | 6 | 750ms | TailDaze reaction → then DazeState |
| rat_tailwhip_super (pirouette) | 12 | 23 | 1917ms/loop | flash f15 (1250ms), impact f18 (1500ms) per spin, parry f15–17 first spin only |
| rat_brass_punch_left/right | 11 | 33 | 3000ms | flash f23 (2091ms, 2.5f), parry f24–25 (2182–2273ms), impact f26 (2364ms), far-away <f23 and ≥f25.5 |
| rat_cheese_eat | 11 | 17 | 1545ms | interrupt window f8.5–<10 (773–909ms, RIGHT only), heal lands f10 (909ms) |
| rat_cheese_interrupt (counter) | 14 | 12 | 857ms | player hit at f8 (571ms): 3 dmg + exhaust 1.45s |
| rat_taunt (laugh) | 7 | 9 | 1286ms | flash f6 (857ms, 1.5f dur ≈ 214ms) |
| rat_hit | 10 | 6 | 600ms | per-hit reaction; chain refs |
| rat_hit_super | 11 | 10 | 909ms | super-survived reaction |
| rat_weak (daze) | 4 | 9 | 2250ms | dizzy anim |
| rat_knockdown | 11 | 11 | 1000ms | fall |
| rat_knockdown_cheat | 11 | 21 | 1909ms | Casey swing, impact f11 (1000ms into cheat), 10 dmg |
| rat_phase_change | 12 | 30 | 2500ms | HP refills f16–24 (lerp to 100) |
| rat_throw_left/right_intro | 11 | 7 | 636ms | jump to corner |
| rat_throw_left/right | 12 | 26 | 2167ms | box release ~f15 |
| rat_throw_*_outro | 11 | 5 | 455ms | return to center |
| rat_throw_box_return | 24 | 11 | 458ms | returned box flight |
| rat_throw_laugh | 8 | 10 | 1250ms | taunt after successful throw hit |
| rat_throw_miss | 8 | 9 | 1125ms | box caught/dodged reaction |
| player super (all chars) | 12 | 16 | 1333ms | damage frame f6 (500ms) |
| player super_final | 8 | 24–28 | ~3000ms | fight-ending cinematic |
| rat_intro | 10 | 79 | 7900ms | pre-fight cinematic |
| rat_intro_tutorial | 5 | 24 | 4800ms + transition 1.8s | stun setup |

## 2. Health, damage, economy

- Rat HP: **100 per phase × 3 phases**. Phase transition refills to 100 (lerp over f16–24 of rat_phase_change, untouchable `CanBeHit=false`, IsFarAway).
- Player HP: 100 (implied by heal cap logic).
- Player punch damage: **5**. Damage frame 1 (~instant).
- Player super damage: **flat 15 × stars** (1★=15, 2★=30, 3★=45). NOT percentage-based — Gemini's ½-bar/⅗-bar claims are FALSE.
- Star cap 3. CONFIRMED mechanic: `if (Stars > 0 && damage >= 4f) RemoveStars()` — stars reset only on hits dealing **4+ damage**. The cheese counter-smack (3 dmg) is deliberately below threshold — the ONLY hit that spares stars (corroborated by Steam community: "doesn't make you lose your supers").
- Whiffed super (rat IsFarAway): no damage, +1 exhaust. Connected super: exhaust resets to 0.
- Super hit survival → SuperHitState (hit_super, 909ms, CanBeHit false entire time).
  NO counter-jab found in decompile — Gemini's "post-super parryable jab" claim is UNSUBSTANTIATED (likely false).

## 3. Instant-KO rules (ShouldInstantKO, per state)

- **TailWhipState: 1★+ = instant KO** — ANY super during the tail whip ends the phase (the wiki's skip, exact).
- BrassKnucklesPunchState: 3★ = instant KO.
- SuperTailWhipState (pirouette): 3★ = instant KO.
- LaughTauntState: **2★+ = instant KO** (the taunt-skip!).
- Base ShouldInstantKO = false — every other state requires HP depletion.
- If super would drop phase HP ≤ 0 OR ShouldInstantKO: phase ends. In final phase (index 2) plays super_final cinematic.
- Instant KO → InstantKnockdownState: rat falls (rat_knockdown), then at frame 10 plays **knockdown_cheat — the Casey swing** (bat visual): impact frame 11 of cheat anim, 10 damage, duck avoids, block bonks, no dodge-out. Then next phase.
  CONFIRMS wiki: Casey counterattack only after super-ended phases.

## 4. Chain/stun math (HitState) — EXACT

- Hit out of normal attack opening: `remainingHits = 3` (m_maxHits).
- Hit out of **DazeState**: `remainingHits = 5`.
- Same-side repeat cap: m_maxHits → **3 hits** (or **5** from daze).
- Strictly alternating cap: m_maxHits × 2 → **6 hits** (or **10** from daze).
- `m_isAlternating` starts true and flips false PERMANENTLY the first time a side repeats.
- Exceeding → rat forced into BlockState (chain over).
- Each hit reaction is 600ms (rat_hit anim) but chain continuity is state-based, not timer-based: the player can keep hitting as long as HitState persists.

## 5. Defense matrix (player perspective)

| Attack | Duck | Block | Dodge | Parry |
|---|---|---|---|---|
| punch (hook) | ✓ avoids | bonks (no dmg) | must dodge AWAY (dodge.IsLeft != attack.IsLeft) — dodging into it hits | f3–5.5 flash window = parry |
| uppercut | ✓ avoids | bonks | dodge INTO it (matching side) hits | NOT parryable pre-impact; hittable after f8 (recovery punish) |
| super lunge | ✓ ONLY defense | USELESS — hits through block | USELESS — CanHitOpponent is `!(state is DuckState)` | f15 exactly (1250ms) → DazeState; hittable f≥17 as punish |
| tail whip (20 dmg) | USELESS — hits through duck | blocks safely (bonk) | USELESS | f8.5–10 no flash → TailDazeState → DazeState |
| brass punch | no | no | no | f24–25 MANDATORY — unblockable/unduckable per wiki + far-away design |
| pirouette | cannot duck (multi-hit) | block all 4 spins | no | f15–17 FIRST spin only |
| knockdown_cheat (Casey) | ✓ avoids | bonks | n/a | cannot hit back (CanBeHit false) |

## 6. Player defense mechanics

- InputBufferTime **0.1s** — the real game buffers inputs 100ms (exactly what Gemini advised for mobile).
- BlockStickyFriction 0.1.
- Punching rat's guard: +1 exhaust each. MaxExhaust **4.35** (prefab-serialized), recovery 0.2/s. Exhausted state: 3 anim cycles.
- Cheese counter also applies Exhaust(1.45s) directly.

## 7. Cheese heal — exact rules

- HealAmount 30, capped at 100. MaxHeals 2 per phase (SuccessfulHeals resets on phase change).
- Trigger condition: taunt cooldown ready + Health < 100 + SuccessfulHeals < 2.
- Hit BEFORE frame 9 (either side, any time f0–8.49) → counter-smack: player 3 dmg + 1.45s exhaust, and the counter version still heals.
- Window f8.5–<10 (≈136ms at 11fps) + RIGHT punch only (!isLeft) → CheeseHitState interrupt, no heal, rat takes punch damage.
- TauntCooldown 5.0s after taunt states stop.

## 8. Ammo/box throw — exact rules

- **Phase 3 ONLY**: prefab p2ThrowAmmoChance = 0.0, p3 = 1.0. Wiki is wrong about phase 2.
- Sequence: intro 636ms (jump to corner) → throw anim → box release f15 → box flight 0.48s (BoxThrowTime) → box lands.
- BoxCounterStartTime 0.4s, BoxCounterReturnTime 0.233s: punching the box at the right moment (RealFrame==0 window as it lands) returns it for ReturnDamage.
- After: outro 455ms; hit → rat_throw_laugh 1250ms; miss/returned → rat_throw_miss 1125ms.

## 9. Combo attack (phases 2+)

- PunchBasicComboState: punch / punch / punch / uppercut — 4-hit string, alternating sides, PunishTime 0.3f after.
- Each component punch follows the PunchState rules (flash f3, parry window, whiff logic).

## 10. AI attack selection — FULLY DECODED (GetNextState)

**NOT scripted cycles** — continuous stochastic selection: every idle frame, attack roll fires at `SliceProbability(0.75, dt)` ≈ 0.75 attacks/sec decaying rate. On success, pick from the phase pool by weighted slices; all weights 1.0 except p3TauntChance 2.0.

- **P1 pool**: punch, uppercut, laugh taunt — nothing else.
- **P2 pool**: lunge, combo, tail whip, cheese taunt. (throwAmmo weight 0.0 — disabled.)
- **P3 pool**: lunge, combo, tail whip, ammo toss, brass knuckles, pirouette, cheese taunt.
- Taunt slice: excluded when TauntCooldown active (5s after any taunt) or heal-capped (HP full / 2 heals used); the random range renormalizes smaller.
- **REACTIVE DEFENSE**: if the player is in any attack state when the rat is idle, the rat enters BlockState instead of attacking — EXCEPT during a player super, when he *counter-punches* (`PunchState(random, canWhiff: true)`). This is the core "he guards when you swing" pressure.
- `m_punishTimer` (PunishTime 0.3s after certain attacks) gates the next attack roll — brief recovery beats.
- Engine impact: replace the scripted-cycle model with weighted-random + reactive block for full-fight mode; drill mode unaffected.

## 11. Match flow

- Timer: **120.0s confirmed** (prefab serialized). Frozen during IntroState, starts at control handoff. Expiry = loss.
- Intro: rat_intro 7.9s cinematic (or tutorial variant); player must land opening hits to start.
- Phase transitions: HP refills, untouchable 2.5s.
- Loot (cosmetic for trainer): first star-hit drops A-quality item once; normal hits 15% chance of common drop; keys drop per-phase on knockdown; NumTimesTripleStarred tracked for bonus key.

## 12. Exhaustion

- MaxExhaust 4.35. +1 per punch into guard, +1 whiffed super. Recovery 0.2/s.
- At max: ExhaustState — vulnerable, 3 anim cycles.
- Cheese counter forces 1.45s exhaust directly.

## 13. Extracted assets (etg-extract/, gitignored — copyright)

- `textures/punchout_atlas.png` — 2048×2048 RGBA master punchout atlas (rat + all characters + VFX).
- `textures/PunchoutUIAtlas.png` — 256×256 UI atlas.
- `textures/resourceful_rat_bosscard_002.png` — boss card art.
- `punchout_sprite_defs.json` — 677 sprite definitions (names, UVs, bounds) for slicing the atlas.
- `punchout_clip_timing.json` — all 257 clips: fps, frame counts, wrap modes.
- `decompiled/Assembly-CSharp/` — full C# decompile (reference only).
- Sprite naming: `{character}_punch_{anim}_{frame###}` e.g. `rat_punch_right_003`, `convict_punch_punch_left_001`. Player chars: convict, hunter, marine, pilot, bullet, robot, slinger.

## 14. Engine correction checklist (vs current rat_ai.dart / rat_timing.dart)

1. Replace ALL estimated windows with §1 ms values.
2. Super damage: flat 15×stars (replace percentage model).
3. REMOVE post-super counter jab — not in decompile.
4. Ammo toss: phase 3 only.
5. Chain caps: 3/6 normal, 5/10 from daze (daze same-side cap is 5 — check current impl).
6. MaxExhaust 4.35.
7. Cheese window 136ms at 773–909ms of the eat anim; pre-window hit = counter + heal completes.
8. Laugh taunt: flash at 857ms of 1286ms anim, 2★+ instant KO.
9. Punch parry window 250–458ms (flash-synced); uppercut not parryable but punishable after 667ms.
10. Lunge: duck-only defense, parry at exactly 1250ms → DazeState.
11. Phase transition: 2.5s untouchable refill.
12. Casey cheat swing after instant-KO knockdowns: impact 1000ms into the cheat anim, duck or block.
13. Dodge directionality: wrong-way dodge into hooks, right-way (matching-side) dodge into uppercuts.
14. Input buffer 100ms (the real game already does this — match it in the "1:1" preset).


## 16. Player-side mechanics — DEEP DIG 2026-12-30 (PunchoutPlayerController)

### Defense durations — FIXED tap-activated, NOT hold (validates the mobile adaptation!)
- Inputs are edge-triggered timestamps consumed within InputBufferTime (0.1s) — no hold-to-defend anywhere.
- **Duck: 0.7s fixed** (convict_duck 10fps ×7, plays once). Punch-cancel allowed at frame 6+ (600ms in).
- **Dodge: 0.4s fixed** (10fps ×4).
- **Block: 0.6s fixed** (10fps ×6, plays once). Blocking is a timed commitment, same as ducking.
- Player hitstun: **0.417s lockout** (convict_hit 12fps ×5) — inputs dead during it.

### Offense gating — the chain cadence rules
- Punches/super only fire from **idle or block** states — never mid-dodge, never mid-punch, never early-duck.
- Player punch anim: **12fps ×3 = 250ms total**, damage frame 1 (83ms). Max chain cadence ≈ 4 punches/sec.
- Punching a blocking or CanBeHit-false rat = whiff +1 exhaust (punch_miss anim); punching a far-away rat = punch_miss_far.
- **Chain sustain window: each hit must land within the rat's 600ms hit-reaction anim** (rat_hit 10fps ×6) or HitState completes and he recovers — the chain is hit-resetting, not a flat opening. At 250ms cadence a clean chain has ~350ms slack per hit.
- Input buffer 0.1s means the next punch can be queued in the last 100ms of the current one — no dead frames needed.

### Blocked attacks disable counters
- PlayerBlockState.Bonk() sets `opponent.state.WasBlocked = true` — and PunchState.CanBeHit requires `!WasBlocked`. **If you block his punch, you cannot counter-hit it even inside the parry window.** Blocking is safe but forgoes offense — the core risk/reward tension.

### Exhaust — exact
- ExhaustState: **3 cycles × 1.0s anim = ~3.0s total** (ExhaustCycles getter = 3; convict_exhaust 4fps ×4 wrap-loop). Cheese counter override plays it for exactly 1.45s instead.
- Triggers only when the player reaches idle (`state == null && CurrentExhaust >= MaxExhaust`).
- On ExhaustState.Stop: CurrentExhaust resets to 0.
- **Mercy rule: taking a hit resets CurrentExhaust to 0** (in player Hit()).

### Super activation
- Requires idle/block state + Stars > 0; consumes ALL stars immediately on activation, before the hit lands.
- PlayerSuperState pauses the rat's animators during the cinematic — the world freezes for the super.

### Death/timeout flavor
- Player death: 0.25× slow-mo, DeathState, rat plays WinState.
- Timer at 0: the mech clock literally plays an "explode" animation; timer only counts while the rat lives and hasn't won.

## 17. Engine fidelity corrections queued from the deep dig (R4/R5 pass)

1. Chain sustain should be per-hit 600ms reset windows, not flat openingWindowMs — chain cadence becomes a real skill.
2. Defense windows to exact values: duck 700 (was 500), dodge 400 (was 450), block 600 (was 800).
3. Player hitstun 417ms lockout state (currently only the cheese retaliation stuns).
4. Exhaust duration ~3000ms (was 2000).
5. Punch-cadence modeling: min ~250ms between punches, input buffer 100ms — currently punches are instant-input.
6. Blocked-then-countered rule: blocking his attack should disable the counter-hit on that attack (WasBlocked).
7. Reactive AI for full-fight: rat blocks in response to player punches, counter-punches supers (§10).
8. Stochastic weighted attack selection replaces scripted cycle in full-fight mode (§10).

## 15. Resolved since first pass

- Box return damage: **ReturnDamage = 20f** (4 punches worth — worth practicing!).
- Tail whip damage: **20f** (not 10).
- DazeState duration: anim-driven, exits when aiAnimator idles — rat_weak 2.25s.
- State machine exits: states end on animation completion (IsDone when idle).
- Player punch whiff rules: punching a blocking/CanBeHit-false rat whiffs with +1 exhaust; punching a far-away rat plays punch_miss_far.
- Wiki attack organizer NOW matches decompile pools exactly (P3-only ammo toss corroborated 2026-12-30).

## 15b. Still open (minor)

- Player punch clip fps (chain cadence — mobile adaptation chooses anyway).
- BoxCounterStartTime/ReturnTime exact roles (mechanic already implemented faithfully).
- ExhaustState per-character durations.

- Player-side Hit() star-reset interaction with cheese counter (3 dmg).
- Base ShouldInstantKO default.
- TailWhipState CanHitOpponent (duck/block/dodge matrix for tail whip).
- GetNextState full attack-selection weights per phase.
- DazeState duration/exit logic (2.25s anim — but state exit timing unverified).
- ThrowAmmoState return-damage value.
- Player punch clip fps (damage frame 1 — effectively instant; recovery timing for chain cadence).
- ExhaustState exact duration per character.
