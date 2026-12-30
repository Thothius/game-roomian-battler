# ARCHIVED — Rat Boxing Pre-Implementation Plan (2026-12-30)

This is a historical snapshot of the original research/implementation plan
before the first playable Rat Gym landed. It is preserved as evidence and
provenance only. It contains superseded wiki estimates, pre-decompile
assumptions, and Gemini triage claims later proven false by extraction.
For current implementation truth use `../RAT_BOXING_MINIGAME_PLAN.md` and
`../RAT_BOXING_EXTRACTED_RULES.md`.

---

# Rat Boxing Minigame — Research & Implementation Plan

> Status: **PLAN ONLY** — no implementation yet (user directive 2026-12-30).
> Purpose: a 1:1 practice replica of the Resourceful Rat Punch-Out phase,
> playable inside GungeonMate with on-screen buttons, so players can drill
> the fight without burning a rat key and a run.

---

## 1. Research digest — how the real fight works

Sources: wiki.gg `Resourceful_Rat_(Boss)` (fetched live 2026-12-30),
Steam community control-scheme threads, gameplay guides. Anything marked
*(estimate)* is not published as an exact number and must be tuned by feel.

### 1.1 Player actions (7 controls)

The real game exposes seven remappable Punch-Out inputs
(`#OPTIONS_PUNCHOUT_*` in the asset strings):

| Action | Keyboard/mouse default | Controller |
|---|---|---|
| Left Jab | LMB | A |
| Right Jab | RMB | B |
| Block | W | stick up |
| Duck | S | stick down |
| Dodge Left | A | stick left |
| Dodge Right | D | stick right |
| Super | Space | X |

Rules around the actions:
- **The first jab starts the fight timer** — before that the Rat taunts
  forever and the player can re-check controls. Great UX detail to copy.
- Punching while the Rat's guard is up does nothing (he blocks).
  **Spamming into his guard exhausts the player** — slow and vulnerable.
- After a first hit lands, the Rat is taken by surprise: **3–4 follow-up
  hits land** before he recovers. **Alternating left/right extends the
  opening** — the core skill expression of the fight.
- **Parry** = landing a punch inside a (usually yellow-flash) window
  during an enemy attack. Cancels the attack, stuns the Rat, **earns a
  star**.
- **Stars feed Super punches** — heavy damage + bonus loot. A super with
  **2+ stars during a Taunt** deals maximum damage and **skips the whole
  sub-phase**. Super during **Tail Whip** also skips ahead.
- Sidestep direction matters and is *counterintuitive per attack*:
  regular Punch → step **toward** the readying fist; Uppercut → step
  **away** from the raised fist. Wrong direction = guaranteed hit.
  Ducking works for both, which is why veterans "just duck".

### 1.2 Fight structure

- Three health bars ("sub-phases") of increasing difficulty; deplete all
  three to win. The player has their own health bar; knockout or the
  **mech timer** reaching zero ends the looting (player does not die).
- Loot literally drops off the Rat per hit and is collected after.
  (In-app: cosmetic only, or cheeky drop-table readout.)
- Co-op trivia: the Cultist can't participate (tied up on the mech) —
  flavor line worth an easter egg.

### 1.3 Attack script per sub-phase

| Attack | P1 | P2 | P3 | Tell | Correct response | Parry |
|---|---|---|---|---|---|---|
| **Taunt** | ✓ | | | no attack | free opening | optional flash window — free star; 2+ star super skips phase |
| **Punch** (L or R) | ✓ | | | arm draws back | duck / sidestep toward fist / block | flash near end of telegraph — star + stun |
| **Uppercut** | ✓ | | | slight crouch, fist angled up | duck / sidestep away / block | **cannot be parried** |
| **Combo** | | ✓ | ✓ | 3 alternating punches → uppercut | chain correct dodges per hit | each jab parryable; parry ends combo early, star + stun |
| **Lunge** | | ✓ | ✓ | leaps to mech rear, winds up | duck **or** parry | window at end of windup/start of lunge — slightly wider than the tell implies; star + stun |
| **Tail Whip** | | ✓ | ✓ | spins in place | **block or parry only** | parry at spin start — **no yellow flash, no star**, but cancels + stuns. Super during it = max damage + phase skip |
| **Heal** (cheese) | | ✓ | ✓ | pulls out cheese | nothing needed | **right punch on the exact frame** it hits his mouth — star, cancels heal. Early or left punch = retaliatory smack (small damage, player stunned, stars kept). Max 2×/phase, only when hurt |
| **Brass Knuckles** | | | ✓ | three arm swings windup | **parry or eat it** — no dodge | window at end of third rotation — star + stun |
| **Pirouette** | | | ✓ | spins in place | **block all 4 tail slaps individually** — all four = dizzy stun | flash at very start of spin — star, cancels all |
| **Ammo Toss** | | | ✓ | leaps to rear corner(s), lobs ammo box | duck / sidestep opposite its travel | punching the box returns it for damage — no flash, no star, no stun; cannot kill (leaves sliver) |
| **Casey swing** | counter | counter | counter | only after player super-ends a phase | duck or block | — |

### 1.4 Timing values (the part the wiki does NOT give)

No published frame data. The plan: a **timing constants table** in one
Dart file, all values in milliseconds, first-pass estimates to be tuned
on-device:

| Constant | Estimate | Notes |
|---|---|---|
| Punch telegraph | 900ms | draw-back → impact |
| Punch parry window | 200ms | near end of telegraph |
| Uppercut telegraph | 1000ms | |
| Combo hit spacing | 550ms | per jab, uppercut finisher |
| Lunge windup | 1400ms | parry window ~300ms (wiki: wider than tell) |
| Tail Whip spin-up | 700ms | parry only at start (~150ms) |
| Heal cheese-to-mouth | 1200ms | parry frame ~100ms, right jab only |
| Brass Knuckles rotations | 3×600ms | parry window at end (~200ms) |
| Pirouette slap spacing | 450ms | 4 slaps |
| Ammo Toss flight | 1100ms | |
| Player exhaustion duration | 2000ms | after spamming into guard |
| Opening window after hit | 1200ms | 3–4 alternating hits |
| Rat stun duration | 1500ms | after parry |
| Super input window | any time stars > 0 | |
| Mech timer | 180s | *(estimate)* — verify in-game |

Difficulty presets: **Coaching** (windows ×1.5, hints on),
**1:1** (best-estimate real timings), **Instagib** (windows ×0.75) —
names subject to user taste.

---

## 2. Product shape

### 2.1 What it is

A reaction/recognition trainer that reproduces the Punch-Out decision
loop faithfully: read the tell → pick the right response inside the
window → punish the opening. It is NOT a bullet-hell and does not need
physics, collision, or free movement — it's a timing state machine with
a theatrical presentation.

### 2.2 Modes (user-facing)

1. **Drill mode** — pick one attack (or "P1 only" etc.); the Rat cycles
   just that script. Infinite attempts, no timer, per-attempt verdict
   flash (`PARRIED! / BLOCKED / HIT — too early`). The practice value.
2. **Full Fight 1:1** — three bars, timer, exhaustion, heals, loot
   counter. The simulation.
3. **Coach overlay toggle** — names the incoming tell and the correct
   response in text while learning ("PUNCH LEFT — duck or step toward").
   Off in 1:1 for authenticity; on by default in drills.
4. **Timing preset selector** — Coaching / 1:1 / Instagib.

### 2.3 Screen anatomy (portrait, thumb-first)

```
┌─────────────────────────┐
│ [Rat HP bars]  [timer]  │  thin top strip
│                         │
│      RAT ARENA          │  ~55% — rat sprite/scene, telegraph
│   (flash effects,       │  animations, cheese, ammo box,
│    star meter, hit fx)  │  player glove flashes on jab
│                         │
│ [player HP] [exhaust?]  │  thin strip
├─────────────────────────┤
│  ◀DODGE  BLOCK  DODGE▶  │  button row 1 (defensive)
│     DUCK    SUPER       │  button row 2 — SUPER glows when armed
│   🥊JAB-L    JAB-R🥊    │  button row 3 — biggest, bottom corners
└─────────────────────────┘
```

- Jabs are the most-used inputs → biggest targets, bottom corners where
  thumbs rest. Defense row above. Super center, visually distinct,
  disabled/grey until a star exists.
- Every input fires haptics (light for jab, heavy for being hit,
  success buzz on parry). Reduced-motion respected.
- Landscape: arena left, buttons right rail — same component tree,
  responsive switch (app already does this pattern in Theme Creator).

### 2.4 Feedback language (the feel spec)

- Rat flashes **yellow** exactly where the real fight does — never for
  Tail Whip, never for Ammo Toss (faithfulness is the point).
- Verdict banners: `PARRIED ★`, `BLOCKED`, `DODGED`, `HIT!`, `EXHAUSTED`,
  `PERFECT CHEESE STEAL`.
- Screen shake on player hit (cheap Transform, reduced-motion off).
- Star meter with punch-out-y star icons; super button pulses when 2+
  stars during Taunt (the skip-window coaching moment).
- Sound: optional simple tick/impact blips — decision deferred to user
  (app currently ships no audio).

---

## 3. Technical design

### 3.1 Engine choice: none

**Plain Flutter, no game engine.** The whole game is a timed state
machine + sprite compositing. Flame would add a dependency, a big binary,
and zero needed capability. Rendering: `CustomPaint` for arena layering
or a plain `Stack` of positioned widgets; animation via a single
`Ticker` driving the clock, plus `AnimationController`s for effects.
This matches app conventions (Provider, no codegen) and keeps the test
surface clean.

### 3.2 Core loop — deterministic, testable

```
RatAiController (pure Dart, no Flutter imports)
  ├─ state machine: idle → telegraph(attack) → impact → recover
  ├─ input events: jabL/jabR/duck/block/dodgeL/dodgeR/super
  ├─ tick(dtMs) advances timers; inputs resolve against current window
  ├─ emits events: parried/blocked/hit/stunned/exhausted/starGained/…
  └─ ALL timing constants injected → widget tests drive it with a fake
     clock and assert exact frame outcomes
```

The Flutter layer is a thin shell: buttons dispatch input events,
Ticker calls `tick`, events drive effects. Because resolution logic is
pure Dart, the entire rulebook (parry windows, heal-frame, pirouette
blocks, exhaustion, combo chaining) is unit-testable without pumping a
single widget — same seam style as the app's tracker logic.

### 3.3 File plan (proposed, ~8 new files)

```
lib/screens/rat_boxing_screen.dart        — shell, layout, mode picker
lib/widgets/ratbox/arena.dart             — rat scene compositing + fx
lib/widgets/ratbox/controls.dart          — the 7-button deck
lib/widgets/ratbox/hud.dart               — HP bars, timer, stars, verdicts
lib/services/ratbox/rat_ai.dart           — state machine + attack scripts
lib/services/ratbox/rat_timing.dart       — the constants table + presets
lib/services/ratbox/rat_progress.dart     — drill stats/best streaks (persisted)
test/rat_ai_test.dart                     — full rulebook verification
test/rat_boxing_widget_test.dart          — layout/overflow + smoke
```

Entry point: home menu tile ("RAT GYM" — name TBD) + possibly a link
from the Rat's codex/boss page. No run-state coupling — this is
out-of-run practice by nature.

### 3.4 Art plan (the honest constraint)

The app ships `Boss_Resourceful_Rat.png` (mech portrait) but no
Punch-Out pose sprites, and ripping the game's sprite sheets is both a
legal grey zone and a big asset pipeline. Three viable directions,
cheapest first:

1. **Emoji/geometric placeholder rat** — stylized flat-shapes rat face
   + gloves drawn in CustomPaint; telegraphs conveyed by pose transforms
   (lean-back, crouch, spin, flash). Cheap, zero asset risk, and the
   game is *readable* because tells are exaggerated by design.
   Recommended for v1 — gameplay correctness first, theatre second.
2. **Commissioned-style pixel art** — draw 6–8 poses as simple pixel
   sprites in-app style (Aseprite-class effort, agent or user).
3. **User-supplied sprites** — if the user owns the game and extracts
   sprites for personal use, drop-in folder (`assets/ratbox/`). Plan
   the loader so any of the three slots in without code changes.

### 3.5 Persistence

Lightweight `SharedPreferences` keys: best full-fight clear time, per-
attack drill counts (attempts/parries), last-used preset. No provider
surgery — self-contained service.

---

## 4. Implementation phases (when approved)

| Phase | Content | Exit proof |
|---|---|---|
| **R1 — skeleton** | screen + layout + button deck + HUD chrome, placeholder arena, navigation entry | overflow sweep at 320–400px/2.0x like the panel audit; widget smoke test |
| **R2 — the brain** | `rat_ai` full rulebook + timing presets + fake-clock unit tests for every attack/parry/exhaustion rule in §1.3 | rulebook test suite green |
| **R3 — the loop** | wire brain to arena + inputs; drills playable end-to-end with verdicts | drill mode manually playable; widget test drives a scripted parry |
| **R4 — full fight** | three bars, timer, heals, loot counter, super/phase-skip logic, Casey counter | scripted full-fight test: perfect player wins, passive player loses |
| **R5 — theatre** | flashes, shake, haptics, coach overlay, verdict banners, star meter | on-device feel pass with user |
| **R6 — polish** | persistence, art upgrade (if chosen), difficulty presets, codex link | full gate + user acceptance |

R1–R3 is the minimum useful trainer (drill mode is the actual practice
value); R4+ makes it a game.

## 5. Open questions for the user

1. **Art direction** — placeholder geometric rat (fast) vs pixel poses
   (slow) vs you supply sprites?
2. **Audio** — simple cue blips yes/no (app is currently silent)?
3. **Scope** — is drill-first (R1–R3 then evaluate) acceptable, or
   build the full fight in one push?
4. **Name/entry** — "Rat Gym" home tile? Link from boss codex page?
5. Timing verification — if you can capture real frame data (video of
   the fight), the 1:1 preset becomes genuinely 1:1 rather than
   estimated. Even rough stopwatch numbers would sharpen the table.

---

*Research base: wiki.gg attack organizer + Steam control threads,
2026-12-30. All mechanics above trace to those sources; all ms values
are marked estimates pending tuning.*

---

## 4. Research addendum 2026-12-30 (SUPPORT — deep-dive pass)

Fresh sources: TV Tropes, gameplay.tips punch-out guide, fandom wiki,
Steam control threads. Delta over sections 1-3 — these REFINE, not
replace, the plan:

### 4.1 Hard rules the plan missed or under-specified

- **Mech timer is 120s, not 180s** — TV Tropes: "the 2-minute timer
  won't start until you punch the Rat first". Correct the constants
  table.
- **Star charge RESETS when the Rat lands any attack on you** (fandom
  wiki, explicit). This is the core risk economy of the fight: banking
  stars means staying clean. Was missing from the plan entirely.
- **Star cap is 3** ("you can collect up to 3 super points").
- **Combo chain exact counts** (fandom wiki): without alternating L/R
  you land **3** hits before he guards; alternating lands **6**; after
  the pirouette dizzy-stun a chain can reach **10**. Replaces the vague
  "3-4 hits" estimate.
- **Ammo Toss return cannot kill** — always leaves a sliver (already in
  plan, re-confirmed by wiki.gg).

### 4.2 Scripted phase sequences (community consensus)

Punch-Out tradition holds: the Rat cycles a fixed script per sub-phase
rather than picking randomly. First-time order reported consistently:

| Sub-phase | Script cycle |
|---|---|
| P1 | Punch → Uppercut → Taunt |
| P2 | Combo → Tail Whip → Lunge → Heal |
| P3 | Pirouette → Ammo Toss → Brass Knuckles |

Whether strict-cycle or weighted-random is not conclusively documented;
the engine takes a `scriptMode` (cycle | weighted) so both are one-line
experiments. Default: cycle — faithful to the genre and better for a
trainer (learnable patterns are the point).

### 4.3 Guard/defense nuances worth modelling

- Blocking a P1 Punch or Uppercut makes the Rat go defensive
  immediately after (he blocks your counter); blocking combo jabs does
  NOT unless you also block the combo's uppercut finisher.
- Ducking is strictly dominant over sidesteps for everything duckable
  (community consensus) — but sidestep-direction rules still matter for
  players who use them, and the trainer should teach both.
- Casey counter confirmed by a second source: after a super-ended phase
  (P1/P2), duck it; loot-maximizer notes: finishing a phase with a
  super drops an extra key (cosmetic in trainer).

### 4.4 Precision path when the game install lands

ETG is Unity (mono). Exact constants — telegraph durations, parry
windows, damage values, chain limits — live in `Assembly-CSharp.dll`
as the Punch-Out controller logic. Studio already owns the toolchain:
dnSpy/ILSpy can decompile and read the state machine directly; the
Punch-Out manager class will name its timing fields. Extraction order:
(1) decompile for constants + attack scripts, (2) AssetRipper for
Punch-Out sprite sheets + mech background, (3) optionally audio blips
if user later wants sound. This turns every *(estimate)* in the timing
table into a verified number — do it BEFORE final tuning, not after.

### 4.5 Gemini analysis triage (2026-12-30, user-supplied)

User pasted a Gemini design breakdown. Triaged against primary sources:

**Integrated into the engine:**
- Super damage is percentage-of-bar: 2-star ~1/2 bar, 3-star ~3/5 bar
  (`superDamageFractions` table, tunable). 1-star = heavy burst (~30%
  estimate). Taunt/tailwhip skip-supers remain full-bar specials.
- Post-super counter jab: a survived super forces the Rat's next attack
  to a punch — the documented parry→super rhythm loop. Implemented.
- Mobile latency design: parry windows widened ~40-60ms on touch +
  100-150ms input buffering. Windows live in presets already; buffering
  is a widget-layer concern — implement when the UI lands.
- Input mapping direction: portrait tap-zones (tap left/right half =
  jab, swipe down = duck, hold = block) over clustered mini-buttons.
  Note: engine defenses are currently tap-window timed; block-as-hold
  needs `blockDown`/`blockUp` input pairs when the widget layer lands —
  small additive change, deferred to UI work.
- Key payout table (cosmetic coach flavor): +1 entering the fight,
  +1 per round finished with any star punch, +1 winning, +1 all-3-star
  bonus = 6 max.

**Rejected in favor of wiki.gg/fandom (primary sources win):**
- "No stamina system" — wiki documents guard-spam exhaustion; they
  coexist (no meter, but a penalty state). Exhaustion stays.
- "Cheese parry = same side as his face" — wiki specifies RIGHT punch
  only, left = retaliation. Right-only stays.
- Gemini's soft alternating-counter (decrement 1/2) — fandom's exact
  3/6/10 chain caps are implemented instead.
