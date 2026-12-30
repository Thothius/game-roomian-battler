# DPS truth reference (WS6 Phase A) — 2026-12-25

How Enter the Gungeon sustained DPS actually works, as validated
empirically against the live wiki's own numbers.

## The formula

    sustained_dps = damage_per_shot × magazine
                    ─────────────────────────────
                    (magazine − 1) × fire_rate + reload_time

Validated: this formula reproduces the wiki's displayed DPS for plain
weapons exactly when fed the wiki's own infobox numbers (e.g.
RUBE-ADYNE MK.II: 8 × 15 / (14 × 0.1 + 0.48) = 63.83 = wiki's 63.8).
The obvious alternatives fail: counting the first shot interval
(mag instead of mag−1) doubles the median error to ~15%; ignoring
reload entirely lands at ~56% median error.

## Where the formula stops applying (the wiki knows it)

| Mechanics | What the wiki does | Examples |
|---|---|---|
| Multi-projectile | damage field is per-pellet; DPS counts all pellets | shotguns, The Scrambler, Strafe Gun |
| Charged weapons | DPS amortizes charge-up time — no formula input exists for it | Bow, Casey, Bubble Blaster |
| Beams | damage is per-second already; magazine model meaningless | Demon Head, Abyssal Tentacle |
| Spin-up / ramp | sustained assumes full spin — ramp time ignored or noted | Alien Engine, Vulcan Cannon |
| Single-shot mags | reload-cycle convention varies per wiki editor | AU Gun, Dueling Pistol |
| Situational | the wiki prints annotated multi-values, no single truth | Chamber Gun, Blasphemy, Banana |

## Data pipeline truth

- `gungeon_mate/assets/data/guns.json` values were scraped from the wiki circa the
  game's last balance patch cycle — some fields rotted as the wiki
  modernized. The 2026-12-25 repair (`gungeon_mate/tool/dps_corrections_log.md`)
  fixed 29 fields on 21 guns, each backed by live-wiki
  self-consistency evidence (wiki numbers reproduce wiki DPS ≤12%
  error — the pre-fix json values did not).
- Beam `fire_rate: 1.0` in guns.json is an intentional normalization
  (wiki raw is 0.1/tick) — NOT an error. Never "correct" it.
- Compound damage strings (`7 x6 (42)`, `10 (Impact) + 25 (Explosion)`)
  are irreducible — portions mean different things per weapon. The
  app's `dpsValue` first-number parse is the documented sort contract.
- Re-verification starts from the app repo: `cd gungeon_mate`, then
  `python tool/fetch_wiki_gunstats.py` (cache-first, rate-limited) and
  `python tool/verify_dps.py` — the table regenerates at
  `gungeon_mate/tool/dps_verification_table.md`.

## Damage-multiplier audit (masterplan item 5)

The `gungeon_mate/lib/services/damage_calculator.dart` extraction path verified sound for flat
items: Broccoli +10%, Heavy Bullets +25%, Fat Bullets +30%, Magic
Sweet +15%, Rocket-Powered Bullets +10% — all correct vs wiki truth,
extraction pulls the right sentence-level number.

Known limitations (documented, not silent):
- **Cursed Bullets** extracts a flat 10% but truly scales 10%×curse
  (0–100%). The static loadout readout can't compute curse-dependent
  scaling — by design it lists conditional sources for transparency.
- **Gold Ammolet / Live Ammo** match the damage_up patterns but buff
  blank/roll damage, not gun damage. They extract 0% (no number in
  text) so they don't skew the multiplier, but they do appear in the
  contributions list — mild mislabel, cosmetic only.
- **Eyepatch (+35%), Galactic Medal (+30% vs bosses)** — items.json
  effect text carries these values; HARD-verified against the live wiki
  2026-12-25 (Eyepatch "Increases damage by 35%"; Galactic Medal "Deal
  30% more damage to Bosses" — both exact).
