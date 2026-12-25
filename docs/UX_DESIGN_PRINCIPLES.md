# GungeonMate UX & Color Design Principles

Distilled from three reference sheets (Laws of UX, Science of Color in UI,
Color Combination Cheatsheet) and mapped onto the app's existing patterns.
Use this as the checklist when building or polishing a screen — especially
the Customization hub.

---

## 0. Text scale — the chrome/content split (locked WS3, 2026-12-25)

Chrome screens are **fixed-font**: the menu host and settings render at
`TextScaler.noScaling` regardless of the system text-scale setting —
they are game chrome, not reading surfaces, and their layouts are
hand-tuned grids that ballooning text would wreck (measured: the menu
title nearly doubles in width at 2.0× scale without the lock).
Long-form reading surfaces (item detail, Ammonomicon entries) keep
respecting the user's scale preference — legibility matters there.

Rule of thumb: if a screen is navigated by glancing, lock it; if it's
read like a book, respect scale. The matrix test
(`test/layout_lock_matrix_test.dart`) pins zero overflow at
1.0/1.4/2.0 × 320/390/768px plus identical extents across scales.

Whose scale? — the composition rule (locked D1, 2026-12-25): the system
accessibility scale is the baseline and is NEVER discarded; the in-app
"Text size" slider is a relative adjustment ON TOP of it. They multiply
(`effectiveTextScale` in `lib/utils/text_scale.dart`), clamped to [0.7, 2.0] — 2.0 is the WCAG resize reference point. Before this lock
the app replaced the system scale with its own slider, so a
vision-impaired user at system 2.0× got 1.0× unless they found the
in-app setting. No migration reset: multiplication is what users mean —
"system bigger" × "this app bigger still" — and the worst case
(compensating users who cranked the slider because the system setting
was ignored) self-corrects with one drag.

---


## 1. The laws that matter for GungeonMate

| Law | What it says | Where it applies in the app |
|-----|--------------|------------------------------|
| **Hick's Law** | Decision time grows with choice count | Why the hub is 5 tabs, not one wall of options. Swatch grids are curated (64+32), not an infinite picker. Particle palettes are 18 named sets, not RGB sliders |
| **Miller's Law** | ~7±2 items in working memory | Tab strip stays ≤5. Preset grid is 6. Physics is 3 toggles. If a section wants >9 items → group or scroll, never a dump |
| **Fitts's Law** | Big near targets are fast to hit | Action bar is full-width APPLY. Tab pills are full-width. Swatches are tappable circles, not points. Min touch ~40px |
| **Jakob's Law** | Users expect familiar patterns | Bottom-sheet picker, drag handle, page dots, tab strip — all stock mobile patterns, no bespoke gestures to learn |
| **Doherty Threshold** | <400ms feedback or users feel wait | Every tap writes VisualPrefs → LIVE LOOK re-renders same frame. AnimatedContainer 140-200ms everywhere. Never a silent state change |
| **Aesthetic-Usability** | Pretty reads as usable | The dark neon token system + glow/particles IS the polish — keep every surface skinned, nothing default-gray |
| **Law of Proximity** | Near = related | `_StepLabel` + tight gap + grouped controls. Related controls live inside one bordered container |
| **Law of Common Region** | Bounded = grouped | Palette panels, slider cards, section borders — every cluster gets a rounded container with hairline border |
| **Von Restorff** | The different thing is remembered | ACTIVE badge (green), preview border (accent), selected rings (white + glow) — exactly one standout state per element |
| **Cognitive Load** | Working memory is finite | Progressive disclosure: role descriptions under labels ('app background'), swatch sheet only on tap, Unicorn variants only when relevant |
| **Postel's Law** | Liberal in what you accept | `loadOr('[]')` asset fallbacks, `?? defaultTheme` on every pref read, errorBuilder on every Image, clamped indices on persisted enums |
| **Peak-End Rule** | Users judge by peak + end | APPLY is the last tap → make it feel good (haptic + state commit). First impression = LIVE LOOK renders instantly |
| **Selective Attention** | One focus at a time | One accent color leads per screen (flair.primary); secondary stuff at 40-60% white. Never two screaming elements competing |
| **Occam's Razor** | Simplest complete form | BACK+APPLY only (the PREVIEW button died for this). CUSTOM tab: 6 rows + save. No feature exists twice |
| **Law of Similarity** | Same look = same function | All selectable chips share: rounded rect + border + accent-fill-when-active. Users learn the pattern once |

---

## 2. Color rules for GungeonMate

From the Science of Color sheet, adapted to a dark-neon game UI:

### The 60-30-10 rule, translated
- **60% = scaffold + surface darks** (flair.scaffold, flair.card) — the canvas. Deep desaturated, never pure black.
- **30% = secondary/structure** (borders, secondary text, divider tones) — ~0.08-0.4 alpha whites + flair.secondary.
- **10% = accent energy** (flair.primary, headlineStat) — the neon. Buttons, selection rings, stats. Restraint is what makes it feel premium.

### Accent discipline
- ONE primary accent per theme leads the eye. headlineStat is the second voice (numbers only). Secondary fills structure, not another accent.
- Dark-mode contrast: never pure #000 backgrounds or pure #FFF body text — off-dark surfaces + off-white text (tokens already enforce).
- Glow = atmosphere, not information. It should be felt at the edges (vignette/ambient), never wash over text (that's why effectiveGlow caps at 1.8).

### Curated-choice principle
Users pick from *designed* palettes, never raw color space:
- Theme presets = complete identities (6 now)
- Particle palettes = named curated sets (18)
- Swatch sheet = 64 general + 32 metallic, arranged by family
- This is Hick's + Color Psychology together: every offered option is already good, so any choice looks intentional.

### Emotional palette mapping (for future themes)
- Trust/calm → blues, teals (moonlit/paperInk family)
- Energy/loot-tier → amber, gold, orange (forge/dragunfire)
- Danger/curse → crimson, dark red (lichs/jammed)
- Mystic/rare → violet, magenta (unicorn/void)
- Nature/organic → jade, moss, olive

---

## 3. The customization-hub checklist

When touching the hub, verify against this list:

- [ ] Every option visibly changes the LIVE LOOK (or its own preview) in the same frame — no dead controls
- [ ] Every label has a plain-English description where the name is jargon
- [ ] Curated sets over free-form inputs (swatches > raw pickers)
- [ ] ≤7 items per ungrouped section; scroll/page for more
- [ ] Selected/active states are unmistakable (ring + fill + optional badge)
- [ ] Affordances animate: drag handles bob, pagers show dots, sheets slide
- [ ] Nothing persists silently — staged until APPLY, restored on BACK
- [ ] Off-white text, off-black surfaces, single accent lead
- [ ] Tap targets ≥40px, touch feedback within 200ms
- [ ] Falls back gracefully on every asset/pref/index (Postel)


---

## 4. Contrast audit (ran 2026-10-31 on all 6 presets)

WCAG ratios computed on every preset flair:

| Layer | Ratio | Verdict |
|-------|-------|---------|
| primary/card | 5.4 - 15.9 | pass |
| secondary/card | 6.9 - 14.5 | pass |
| headlineStat/card | 5.2 - 18.4 | pass |
| 70% white body | ~9.5 | pass |
| 55% white | ~6.0 | pass (AA) |
| **40% white** | **~3.8** | **FAIL — was our muted label alpha** |
| **35% white** | **~3.2** | **FAIL — subtitles/descriptions used it** |

**Rule adopted:** informational text floors at 0.5 alpha (~4.8:1).
Decorative-only elements (placeholder dots, hint glyphs) may sit below.
Hub labels/descriptions bumped accordingly — when adding muted text,
use `alpha: 0.5` minimum for anything a user needs to read.

## Still on the table

- **Paradox of the Active User** — nobody reads manuals; teach through
  affordances (done: pull-handle bob, page dots; future: first-open
  pulse on the swatch sheet, one-shot drag demo on LIVE LOOK)
- **Tesler's Law** — hide irreducible complexity: CUSTOM's 6 roles are
  the full color system compressed; don't add rows, add meaning
- **Goal-Gradient** — save-theme flow could show "1 of 2 steps" (name →
  confirm) so completion feels near
- **Color harmony patterns** — new palettes should pick from analogous
  (calm), complementary (punch), or triadic (vibrant) families, not
  random pretty colors — that's what makes each set feel designed


## Applied — post-review additions (2026-11)

- **Paradox of the Active User** → LIVE LOOK pull handle plays a one-shot
  3-bounce demo on first open (`experienceStudioDragDemoSeen` pref) —
  discoverable drag affordance, no manual.
- **Goal-gradient** → evaluated for the save-theme dialog and REJECTED:
  the dialog is a single screen; a fake "1 of 2" would add UI debt with
  no real progress signal (Occam's wins).
- **Dashboard triage** → mode-switcher trackers (Shellegun, Chamber Gun,
  Polaris, Triple Gun) removed — "user has to toggle it = useless".
  Surviving trackers are evolving counters only.
