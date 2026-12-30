# THEME POLISH MATRIX — WS-PL rows 17–19 audit

> Compiled 2026-12-30 against `lib/services/theme/app_theme_modes.dart`.
> Verifies implementation against `THEME_SYSTEM_REBORN_MASTERPLAN.md` §2
> and reconciles every deviation as a deliberate, documented decision.

## Row 19 — number-styling matrix (locked)

| Theme | tabular | scale | weight | style | sparkle | glow |
|---|---|---|---|---|---|---|
| Brass Oath | yes | 1.00 | w700 | normal | off | none |
| Toxic Vespers | yes | 1.00 | w700 | normal | off | acid `#557FE035` |
| Cold Chamber | yes | 1.00 | w600 | normal | off | none |
| Neon Hymn | no | 1.05 | w700 | italic | ON | pink `#FFFF3D9A` |
| Void Litany | yes | 1.00 | w700 | normal | off | violet `#559D6FF0` |
| Field Manual | yes | 1.00 | w700 | normal | off | none |

Intent per plan: regulation tabular everywhere; Neon Hymn is the sole
peacock (sparkle + italic + oversized); Cold Chamber reads quieter at
w600 — the clinical register. Matches implementation exactly.

## Row 17 — font pairing matrix (locked)

| Theme | body | headings | plan match |
|---|---|---|---|
| Brass Oath | Fjalla One | Wallpoet | exact |
| Toxic Vespers | Lilita One | Germania One | exact |
| Cold Chamber | Orbitron | Orbitron (single-voice) | exact |
| Neon Hymn | Bungee | Monoton | exact |
| Void Litany | Fjalla One | Megrim | exact |
| Field Manual | Special Elite | none declared — single-voice by design | exact |

`headingFont == null` means no display-layer swap: the whole type scale
stays in the body family. For Field Manual that IS the design —
typewritten regulation issue, headings and body alike.

Small-size legibility: the pairing choices already respect the
readability rule discovered during execution (stylized faces — Megrim,
Monoton, Germania One, Wallpoet — are confined to the display layer;
body copy rides quieter workhorses). Bungee at body size is the loudest
body face in the roster, but Neon Hymn is deliberately maximalist —
reconciled as deliberate design. Final small-size verdict is part of
the row-20 user eyeball pass.

## Row 18 — avatar frame matrix (locked)

| Theme | frame id | catalog |
|---|---|---|
| Brass Oath | `brassConic` | exists (`BRASS`) |
| Toxic Vespers | `toxicOoze` | exists (`OOZE`) |
| Cold Chamber | `frostRing` | exists (`FROST`) |
| Neon Hymn | `neon` | exists (`NEON`) |
| Void Litany | `voidPulse` | exists (`VOID`) |
| Field Manual | `gold` | exists (`GOLD`) |

One signature frame per visible theme — done. Fork inheritance verified
at `theme_edit_engine.dart::_forkSeed`: frame id, font, colors copy into
the seed and `baseMode` carries glyphs/number-treatment/glow/radii.
Regression pin added in `theme_edit_engine_test.dart` — fork fidelity
now expects `avatarFrameId` parity (popriot `glitch` as fixture).

## Documented deviations (all deliberate)

1. **Toxic Vespers glyph** — plan shorthand `✜`; implementation splits
   the concept: quiet `•` bullet + `☣` header glyph. Reconciled: the
   biohazard reads venom-chapel stronger than a generic cross, and
   bullets need restraint at list sizes. `☣` has shipped without user
   complaint; keeping it. **Decision: implementation stands.**
2. **Field Manual headlineStat** — plan `#B0791F`, implementation
   `#8A5A10` — deepened for paper contrast during WS-COV-5 (same
   pattern as Void Litany secondary `#D05050`→`#C84545`, maxed at
   4.25:1 on-ink). **Decision: implementation stands; plan is stale.**
3. **Font substitutions** — Rajdhani→Fjalla One, Righteous→Lilita One,
   ShareTechMono→Orbitron, Audiowide→Bungee — forced by the bundled
   twelve-font roster; already documented in the masterplan itself.
4. **Cold Chamber numberWeight w600** — plan unspecified; the lighter
   weight is the clinical register, consistent with zero-glow minimalism.
   **Decision: deliberate.**

## What remains — row 20 (showcase, user eyeball)

Home menu, version plate, and splash pairing per visible theme. The
mechanical matrices above are locked; the open verdict is visual —
small-size font rendering on device, showcase surfaces per theme.
