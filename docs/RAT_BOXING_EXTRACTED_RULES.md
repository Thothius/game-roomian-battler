# Rat Boxing — Extracted Rules

Authoritative mechanics reference extracted from *Enter the Gungeon*.
This document supersedes wiki estimates, community memory, Gemini analysis,
and the pre-implementation Rat Gym plan wherever they conflict.

Source evidence:

- `Assembly-CSharp.dll` decompile via dnSpy/ILSpy from
  `X:\Games\Enter the Gungeon` (install verified 2026-12-30)
- UnityPy/tk2d asset extraction
- Classes: `PunchoutAIActor`, `PunchoutPlayerController`,
  `PunchoutGameActor`, `PunchoutController`
- Animation data: tk2d clip library `pid=-5247813725248651603` in
  `enemies_base_001` (257 clips)

The original unreconciled extraction dump is preserved at
`archive/RAT_BOXING_EXTRACTED_RULES_pre-reconciliation_2026-12-30.md`.
This live version separates **extracted facts**, **GungeonMate implementation
conformance**, and **remaining unknowns**.

Last reconciled: **2026-12-30**.

---

## 1. Frame data → milliseconds

Frame indices convert at each clip's fps. Durations below are the source
clip timing; implementation windows should cite these rows rather than
re-estimating.

| Clip | fps | frames | duration | Key frames / meaning |
|---|---:|---:|---:|---|
| `rat_punch_left/right` | 12 | 12 | 1000ms | flash f3 at 250ms for 2.5f; CanBeHit f3–5.5 = 250–458ms; impact f7 = 583ms |
| `rat_punch_*_miss` | 12 | 8 | 667ms | whiff recovery; hittable entire time |
| `rat_uppercut_left/right` | 12 | 14 | 1167ms | impact f8 = 667ms; CanBeHit only after f8 |
| `rat_super` (lunge) | 12 | 22 | 1833ms | far-away f2–15; flash f15 at 1250ms for 1f; CanBeHit f15 or f≥17; impact f16 = 1333ms |
| `rat_tailwhip` | 12 | 16 | 1333ms | impact f11 = 917ms; parry f8.5–10 = 708–833ms; no flash |
| `rat_tailwhip_hit` | 8 | 6 | 750ms | tail-daze reaction into DazeState |
| `rat_tailwhip_super` (pirouette) | 12 | 23 | 1917ms/loop | flash f15 = 1250ms; impact f18 = 1500ms per spin; parry f15–17 first spin only |
| `rat_brass_punch_left/right` | 11 | 33 | 3000ms | flash f23 = 2091ms for 2.5f; parry f24–25 = 2182–2273ms; impact f26 = 2364ms; far-away before f23 and after f25.5 |
| `rat_cheese_eat` | 11 | 17 | 1545ms | interrupt window f8.5–<10 = 773–909ms, RIGHT punch only; heal lands f10 = 909ms |
| `rat_cheese_interrupt` | 14 | 12 | 857ms | counter hit at f8 = 571ms; 3 damage + 1.45s exhaust |
| `rat_taunt` | 7 | 9 | 1286ms | flash f6 = 857ms for about 214ms |
| `rat_hit` | 10 | 6 | 600ms | per-hit reaction; chain timing reference |
| `rat_hit_super` | 11 | 10 | 909ms | survived-super reaction; CanBeHit false throughout |
| `rat_weak` | 4 | 9 | 2250ms | dizzy animation |
| `rat_knockdown` | 11 | 11 | 1000ms | normal fall |
| `rat_knockdown_cheat` | 11 | 21 | 1909ms | Casey swing; impact f11 = 1000ms into cheat animation; 10 damage |
| `rat_phase_change` | 12 | 30 | 2500ms | HP refill lerps over f16–24; untouchable/far-away |
| `rat_throw_left/right_intro` | 11 | 7 | 636ms | jump to corner |
| `rat_throw_left/right` | 12 | 26 | 2167ms | box release about f15 |
| `rat_throw_*_outro` | 11 | 5 | 455ms | return to center |
| `rat_throw_box_return` | 24 | 11 | 458ms | returned box flight |
| `rat_throw_laugh` | 8 | 10 | 1250ms | taunt after successful throw hit |
| `rat_throw_miss` | 8 | 9 | 1125ms | caught/dodged reaction |
| player super | 12 | 16 | 1333ms | damage frame f6 = 500ms |
| player super-final | 8 | 24–28 | about 3000ms | fight-ending cinematic |
| `rat_intro` | 10 | 79 | 7900ms | pre-fight cinematic |
| `rat_intro_tutorial` | 5 | 24 | 4800ms + 1.8s transition | tutorial/stun setup |

---

## 2. Health, damage, and star economy

- Rat HP: **100 per phase × 3 phases**.
- Player HP: **100**.
- Player punch damage: **5**; damage frame 1, effectively immediate in
  the punch animation.
- Player super damage: **flat 15 × stars**:
  1★=15, 2★=30, 3★=45. The percentage-of-bar model is false.
- Star cap: **3**.
- Stars reset only when a hit deals **4 or more damage**:
  `if (Stars > 0 && damage >= 4f) RemoveStars()`.
- The cheese counter-smack deals **3 damage**, deliberately below the
  star-reset threshold. It is the only hit that spares stars.
- Whiffed super against a far-away rat: no damage, +1 exhaust.
- Connected super: exhaust resets to 0.
- Survived super hit puts the rat in `SuperHitState` for 909ms and is
  not hittable during that reaction.
- No post-super counter-jab was found in the decompile. Treat the Gemini
  post-super-parry rhythm claim as unsubstantiated/likely false.

---

## 3. Instant-KO and phase-skip rules

`ShouldInstantKO` is state-specific:

| Rat state | Super requirement | Result |
|---|---:|---|
| TailWhipState | 1★ or more | instant phase KO |
| BrassKnucklesPunchState | 3★ | instant phase KO |
| SuperTailWhipState / pirouette | 3★ | instant phase KO |
| LaughTauntState | 2★ or more | instant phase KO |
| all other states | no special instant-KO | normal HP depletion applies |

If a super ends a phase, the knockdown path can lead into the
`knockdown_cheat` Casey swing before the next phase. Casey impact is
1000ms into the cheat animation, deals 10 damage, can be ducked or
blocked, and cannot be dodged or counter-hit.

---

## 4. Chain and stun math

Extracted `HitState` math:

- Opening from a normal hit/parry stun: `remainingHits = 3`.
- Opening from DazeState: `remainingHits = 5`.
- Same-side repeat cap: **3 hits**, or **5** from daze.
- Strictly alternating cap: **6 hits**, or **10** from daze.
- Alternation starts true and flips false permanently for that chain the
  first time a side repeats.
- Exceeding the cap forces the rat into BlockState and ends the chain.
- `rat_hit` is 600ms. Chain sustain is input-driven: each hit must land
  inside the current hit-reaction window to keep the opening alive. It is
  not one flat 1200ms opening timer.

---

## 5. Defense matrix

| Attack | Duck | Block | Dodge | Parry/counter |
|---|---|---|---|---|
| punch/hook | avoids | bonks safely | avoided when `dodgeState.IsLeft != attack.IsLeft` | f3–5.5 flash window |
| uppercut | avoids | bonks safely | avoided when `dodgeState.IsLeft != attack.IsLeft` | not parryable pre-impact; punish recovery after f8 |
| super lunge | **only normal defense** | fails | fails | exact f15 window → DazeState; punish later recovery |
| tail whip | fails | blocks safely | fails | f8.5–10, no flash, no star; success leads toward daze |
| brass knuckles | fails | fails | fails | f24–25 mandatory |
| pirouette | cannot duck multi-hit | block all 4 spins | fails | f15–17 first spin only |
| Casey cheat swing | avoids | bonks safely | not applicable | cannot hit back |

Directional dodge caveat: the decompile predicates above are exact at the
state-variable level, but `IsLeft` is a facing/mirroring flag, not by
itself a user-facing “ready fist” label. Community/wiki guidance says a
straight punch is sidestepped toward the ready fist while an uppercut is
sidestepped away from it, and the current GungeonMate engine follows that
mapping. Treat that visual mapping as **not fully extraction-verified**
until a sprite-orientation pass maps `attack.IsLeft` to the on-screen fist.
Wrong-direction dodge remains a guaranteed hit once the mapping is fixed.

---

## 6. Player controller mechanics

### Defense inputs

The real game does **not** use hold-to-defend for these states. Inputs
are edge-triggered fixed commitments consumed through a short buffer:

- Input buffer: **100ms**.
- Duck: **700ms** fixed. Punch-cancel allowed at frame 6+ (about 600ms).
- Dodge: **400ms** fixed.
- Block: **600ms** fixed.
- Player hitstun: **417ms** input lockout. Inputs may buffer.

### Offense gating

- Punches and supers can start only from idle or block states — not
  mid-dodge, mid-punch, or early duck.
- Player punch animation: 12fps × 3 = **250ms total**, damage frame 1.
- Practical maximum punch cadence is about 4 punches/second before
  buffering.
- Inputs in the final 100ms of punch recovery buffer and fire when the
  recovery clears.
- Punching a blocking or `CanBeHit=false` rat whiffs and adds exhaust.
- Punching a far-away rat uses the far-whiff reaction.

### Block/counter tension

`PlayerBlockState.Bonk()` sets `opponent.state.WasBlocked = true`, and
punch hittability requires `!WasBlocked`. Therefore:

> If the player blocks an attack, that attack's counter/parry opening is
> dead even if the punch lands inside the nominal window.

Blocking is safe but forgoes offense. This is central risk/reward design,
not an implementation detail.

### Super activation

- Requires idle/block state and at least 1 star.
- Consumes all stars immediately on activation, before impact.
- Player super pauses rat animators during the cinematic.

---

## 7. Cheese heal exact rules

- Heal amount: **30**, capped at 100.
- Maximum successful heals: **2 per phase**.
- `SuccessfulHeals` resets on phase change.
- Trigger requires taunt cooldown availability, rat HP below 100, and
  fewer than 2 successful heals.
- Hit before frame 9 (either punch side, before the valid interrupt
  window): counter-smack for 3 damage + 1.45s exhaust, and the counter
  version still completes the heal.
- Valid interrupt: **right punch only** during f8.5–<10, about 773–909ms
  (roughly 136ms wide).
- Successful interrupt cancels the heal, deals punch damage, and grants
  a star.
- Taunt cooldown: **5 seconds** after taunt states stop.

Implementation note: the cap is **successful** heals. Counting an
interrupted attempt as consumed is not faithful.

---

## 8. Ammo/box throw exact rules

- Ammo toss is **phase 3 only**. P2 weight is serialized as 0.0; P3 is 1.0.
- Sequence: 636ms intro jump → throw animation → box release around
  frame 15 → 480ms box flight → impact/landing.
- `BoxCounterStartTime` is 0.4s; return flight time is 0.233s.
- Punching the box at the correct landing moment returns it.
- `ReturnDamage = 20` — four normal punches worth.
- Returned box cannot kill; it leaves a sliver.
- Successful hit reaction: throw-laugh 1250ms. Miss/return reaction:
  throw-miss 1125ms.

---

## 9. Combo attack

`PunchBasicComboState` is a four-hit string:

```text
punch → punch → punch → uppercut
```

Sides alternate. Each component punch follows normal PunchState frame
rules: flash, parry window, impact, whiff behavior. PunishTime after the
string is 0.3s.

---

## 10. AI attack selection

The real fight is **not** a fixed scripted cycle.

`GetNextState` performs continuous stochastic selection while idle:
attack rolls fire at `SliceProbability(0.75, dt)`, then choose from the
phase pool by weighted slices. All ordinary weights are 1.0 except the
P3 taunt slice at 2.0.

| Phase | Pool |
|---|---|
| P1 | punch, uppercut, laugh taunt |
| P2 | lunge, combo, tail whip, cheese taunt |
| P3 | lunge, combo, tail whip, ammo toss, brass knuckles, pirouette, cheese taunt |

Additional rules:

- Taunt slices are excluded during the 5-second taunt cooldown.
- Cheese taunt is excluded when HP is full or the successful-heal cap is
  reached.
- Random ranges renormalize after excluded slices.
- Reactive defense: if the player is in an attack state while the rat is
  idle, the rat enters BlockState instead of attacking.
- Exception: during a player super, the rat can counter-punch with a
  whiff-capable PunchState.
- `m_punishTimer` / PunishTime 0.3s creates brief recovery beats before
  new attack rolls.

Drill mode may script attacks for training, but full-fight mode must use
the stochastic/reactive model.

---

## 11. Match flow

- Mech timer: **120.0 seconds**, prefab-serialized.
- Timer is frozen during intro and starts at control handoff / fight
  start. Expiry loses the fight.
- Intro cinematic: 7.9 seconds (or tutorial variant).
- Phase transition: 2.5 seconds, untouchable refill to 100.
- Player death triggers slow-motion death/rat-win presentation.
- At timer zero the mech clock plays its explode animation.

Cosmetic loot truth, if ever surfaced:

- first star-hit can drop an A-quality item once;
- normal hits have a small common-drop chance;
- keys drop per phase on knockdown;
- triple-star count affects bonus key logic.

---

## 12. Exhaustion exact rules

- MaxExhaust: **4.35**.
- +1 per punch into the rat's guard.
- +1 for a whiffed super.
- Recovery: **0.2/second**.
- Exhaustion triggers only when the player returns to idle at/above max.
- Normal ExhaustState: 3 loops of the 1-second exhaust animation, about
  **3 seconds**.
- Cheese counter override: exactly **1.45 seconds**.
- On ExhaustState stop, exhaust level resets to 0.
- Mercy rule: taking a hit resets current exhaust level to 0.

---

## 13. Extracted asset inventory

Local-only extraction output, gitignored for copyright reasons:

- `textures/punchout_atlas.png` — 2048×2048 RGBA master punchout atlas
- `textures/PunchoutUIAtlas.png` — 256×256 UI atlas
- `textures/resourceful_rat_bosscard_002.png` — boss card art
- `punchout_sprite_defs.json` — 677 sprite definitions (names, UVs, bounds)
- `punchout_clip_timing.json` — all 257 clips with fps/frame/wrap data
- `decompiled/Assembly-CSharp/` — reference decompile

Sprite naming pattern:

```text
{character}_punch_{anim}_{frame###}
```

Examples: `rat_punch_right_003`, `convict_punch_punch_left_001`.
Player character families include convict, hunter, marine, pilot, bullet,
robot, and slinger.

Copyright rule: these extracted assets are research/runtime-side input
only. Never commit them, never bundle them in app assets, and never treat
the extraction folder as distributable product content.

---

## 14. GungeonMate implementation conformance

App implementation reference: `RAT_BOXING_MINIGAME_PLAN.md`.
As of app `16c6aab` (2026-12-30), the engine implements the major frame
timing, player defense durations, hitstun, punch cadence/input buffering,
chain reaction windows, exhaust behavior, stochastic attack pools,
reactive guard, and seeded perfect-player simulations.

Extraction-backed mismatches present at `16c6aab` were corrected in
`d21c457` (U-063) with regression pins — at `d21c457` no known
extraction-backed mismatches remain:

| Extraction fact | State at `16c6aab` | Resolution in `d21c457` |
|---|---|---|
| Tail whip damage 20 | engine applied 10 | `timing.tailWhipDamage = 20`, pinned |
| Box return damage 20 | engine applied 10 (`playerPunchDamage × 2`) | `timing.boxReturnDamage = 20` flat, pinned |
| Brass/pirouette 3★ instant-KO | `_resolveSuper` only special-cased taunt and tail whip | both instant-KO states implemented, pinned incl. 2★ boundary |
| Cap counts successful heals | incremented when the heal attack started | increments at heal completion only; interrupted attempts free, pinned |

Documented adaptations rather than mismatches:

- Drill mode scripts attacks deliberately for isolated practice.
- `openingWindowMs` / `parryStunMs` bound source state-driven openings so
  the mobile game cannot remain permanently open; chainReactionMs is the
  extraction-backed 600ms per-hit sustain rule.
- The seven-button deck preserves tap-activated fixed defense commitments;
  it is not a hold-to-defend redesign.
- Shape fallback rendering is a renderer choice, not a mechanics change.

---

## 15. Remaining extraction unknowns / low-priority gaps

These are not blockers for the current trainer but should not be silently
treated as exact:

- Exact semantic role of every box-counter timer field beyond the
  implemented landing/return behavior.
- Exact animator-driven exit edge cases for daze/hit states; current app
  uses bounded timings where a state machine needs deterministic ends.
- Per-character player animation variants beyond the generic convict
  timings already extracted.
- Exact presentation/VFX/audio event names. These are theatre details,
  not core rules.
- Whether minor serialized friction/stickiness values have visible
  gameplay effect worth modeling.

If a new extraction pass answers one of these, update this document and
the implementation reference in the same commit or document why code is
intentionally deferred.

---

## 16. Evidence hygiene

- Do not reintroduce wiki/Gemini numbers contradicted here.
- Do not claim full fidelity while §14 has open mismatches.
- When correcting the engine, pin each correction with a focused test.
- When changing this document, keep extraction facts separate from
  GungeonMate implementation adaptations.
