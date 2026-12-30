> **ARCHIVED 2026-12-30 — HISTORICAL, NOT CURRENT INSTRUCTIONS.**
> This document was moved to `docs/archive/` during the documentation
> consolidation. Use it for history, evidence, or mining context only.
> Canonical startup truth lives in `AGENTS.md`, `AGENT_STATUS.md`,
> `docs/TECHNICAL_REFERENCE.md`, and `docs/README.md`.

---

# THEME CREATOR — Design Doc (WS2-TC1)
> **FRAME-MERGE SUPERSESSION (2026-12-25):** the `auraStyle`/
> avatar-aura system this doc references was merged into the unified
> avatar-frame catalog — themes now carry a *baseline frame* (string id),
> the EXTRAS row edits `avatarFrameId`, and `AvatarAura` no longer exists.
> Read "aura" below as "baseline avatar frame".

> Status: LOCKED 2026-12-23 (CORE/Devin, autonomy granted by user).
> Implements masterplan WS2. Audience: the agents building TC2–TC5.
> Evidence base: full studio inventory (file:line citations throughout)
> plus direct reads of the theme engine.

---

## 1. What we are replacing and why

The Experience Studio is a 5-stage state machine
(`choose / gallery / source / wizard / editor` —
`studio_flow.dart:12`). Measured user cost today:

- **Apply an existing preset: 4 taps** (menu → CHOOSE → BROWSE PRESETS →
  row → PICK PRESET).
- **Change one color: 8+ taps before the picker even opens**, then the
  SAVE tab → SAVE & APPLY or the edit is only half-persisted.
- Context-sensitive gallery bottom bars (`PICK PRESET` / `PREVIEW` /
  `USE AS BASE` / `SET SLOT`) driven by a three-flag soup
  (`_gallerySelect` / `_quickPickSlot` / `_galleryPreviewOnly` —
  experience_studio_screen.dart:142-165).
- Two overlapping save paths (SAVE tab `_onSavePreset` vs dashboard
  `_onSaveAsNew`), plus name-match heuristics (`_detectSavedPreset`,
  :756) to decide what "UPDATE" means.
- A snapshot-restore escape hatch (`_originalPrefs` /
  `_originalCustomTheme` / `_originalMode`, `_onBack` :3058) that only
  exists because edits write eagerly but commits are manual — the
  worst of both models.

**The deepest trap (design flaw, not just UX):** `SavedCustomTheme`
(`theme_store.dart:5`) snapshots the ENTIRE `VisualPrefs` object —
including non-visual passengers (`inventoryDisplayMode`,
`customDiceType`, `showDashboards`, `showSynergyCoopTags` —
`theme_flair_prefs.dart:420-433`). Applying a visual preset silently
overwrites functional settings. The Creator must not inherit this.

**What is genuinely good and survives:** `_MockPreviewScreen`
(`studio_flow.dart:120-498`) — hosts the REAL `ActiveRunScreen` on an
isolated persistence-disabled provider with a seeded mock run
(6 guns + 6 items), shielded `MpSession.placeholder()`. This is
exactly the Creator's preview and becomes the base of TC2.

---

## 2. The Creator — one screen, always-live

```
PORTRAIT (phones)                    LANDSCAPE / WIDE (≥700px width)
┌──────────────────────────┐         ┌────────────────────────────────────┐
│ THEME CREATOR       SAVE │         │ THEME CREATOR                  SAVE│
├──────────────────────────┤         ├──────────┬─────────────────────────┤
│                          │         │ COLORS   │                         │
│     LIVE RUN MOCK        │         │ TEXT     │                         │
│     (real widgets,       │         │ EFFECTS  │     LIVE RUN MOCK       │
│      scaled to fit)      │         │ EXTRAS   │     (real widgets,      │
│     ~55% height          │         │          │      scaled to fit)     │
│                          │         │ options  │                         │
├──────────────────────────┤         │ for the  │                         │
│ COLORS TEXT EFFECTS EXTR │         │ active   │                         │
│ ┌──────────────────────┐ │         │ tab      │                         │
│ │ options for the      │ │         │ (scroll) │                         │
│ │ active tab (scroll)  │ │         │          │                         │
│ └──────────────────────┘ │         └──────────┴─────────────────────────┘
└──────────────────────────┘
```

**The invariant:** the mock is ALWAYS visible while editing. No
PREVIEW button, no separate preview screen, no hidden state.

### 2.1 Locked proportions

| Surface | Mock area | Options area |
|---|---|---|
| Portrait phone (<700px width) | top **55%** of body | bottom 45%: horizontal tab strip (4 chips, icons+labels) + scrolling options |
| Landscape / wide (≥700px) | right flex, letterboxed | left fixed **340px** column: vertical tab rail + scrolling options |

Rationale: 55% portrait keeps the mock large enough to judge type and
color at arm's length while leaving 4–5 option rows visible; 340px
rail fits the widest control (sliders + color swatch rows) without
cramping the mock. TC1's skeleton proto verified no overflow at
320×568 (worst small phone) with these numbers; see §6.

### 2.2 The mock (TC2 spec)

- Reuse `_MockPreviewScreen`'s harness, extracted into an embeddable
  widget `ThemeMockRun` (NEW home: `lib/widgets/theme_creator/`):
  - isolated `RunProvider` with `persistenceEnabled = false`, seeded
    with a random gungeoneer + 6 guns + 6 items (existing seed logic
    `studio_flow.dart:169-186` — move, don't copy);
  - `MpSession.placeholder()` shield;
  - RE-ROLL button reseeds (small icon in the mock corner — useful for
    checking different avatars/synergy states);
  - full backdrop stack (shader/particles/glow/vignette/grain) driven
    by `displayedMode` + live `VisualPrefs` — already how the studio
    mock works, keep it.
- The mock renders the player page at a fixed logical width of
  **400px** inside a `FittedBox` scale-to-fit — identical proportions
  on every device, no layout surprises at odd aspect ratios.
- It is NOT interactive as a run screen (absorb pointer input except
  RE-ROLL) — it is a living picture, not a toy run. (Decision:
  interacting would invite accidental run mutations on the mock
  provider and confuse state; visual feedback is the job.)

---

## 3. The edit model — direct, auto-forking, always saved

This is the heart of the redesign and the answer to "we always have to
save presets, it's too much."

### 3.1 Rules

1. **Every control edits the live look immediately.** There is no
   staging copy, no APPLY button, no SAVE-required gate. Persistence
   happens automatically on every change (debounced ~400ms, same
   pattern as run saves).
2. **First edit of a built-in theme auto-forks it.** The user's custom
   theme (`custom.theme.data`) is created/updated with:
   - `baseMode` = the built-in they started from (NEW field, §3.2);
   - all six colors seeded from `baseMode.flair` so nothing visually
     jumps at the moment of the fork;
   - the edit applied on top;
   - `AppTheme.mode` switches to `AppThemeMode.custom`.
   The user never sees the fork happen — the theme simply obeys.
3. **Editing while already on a custom theme overwrites in place.**
   Same write path, no fork needed.
4. **Effects knobs are exempt from forking** — they write straight to
   `VisualPrefs` because effects ARE live global state (§3.4).
5. **SAVE is optional export.** Opens a small sheet: name field +
   SAVE. Writes a `SavedCustomTheme` preset (shareable/backupable).
   Never required, never blocking, no dialogs on the way in.
6. **LOAD is a flat list** (one section: built-ins + user presets
   together, built-ins pinned first). One tap applies immediately —
   the user keeps editing freely afterwards. Replaces the entire
   choose/gallery/source machinery.

### 3.2 Fork fidelity — the `baseMode` solution (critical)

`AppThemeMode.custom`'s flair builder
(`app_theme_modes.dart:1907-1930`) hardcodes everything except the six
colors: bulletGlyph '•', tabularFigures, numberSizeScale 1.0, chipRadius
10, glowStyle.orbit, no stat-group colors, no headerGlyph. A naive fork
would strip every built-in of its flavor the moment one color changes —
the user editing "Gungeon" green would lose the Gungeon soul.

**Fix (part of TC4, spec'd here):** `CustomThemeData` gains:

```dart
/// The built-in theme this custom theme was forked from, or null for
/// a blank-slate custom. Flair construction starts from baseMode.flair
/// and applies the custom fields as overrides — forked themes keep
/// their parent's glyphs, number treatment, glow style, stat-group
/// colors and radii instead of falling back to generic defaults.
final int? baseMode;  // AppThemeMode index; null = blank
```

Flair construction for `AppThemeMode.custom` becomes:

```
base = baseMode?.flair ?? ThemeFlair(generic defaults as today)
return base.copyWith(
  scaffold/card/primary/secondary/headlineStat/bulletColor from data,
  font: data.font, auraStyle: data.auraStyle,
  // bulletGlyph, chipRadius, glowStyle, statGroup*, number* etc.
  // inherited from base — no longer hardcoded
)
```

- JSON schema: additive field, missing = null = today's behavior —
  no migration needed, old saves load fine.
- `ThemeFlair.copyWith` already exists (used in `flairFor`).
- Aura gets a real editor row in EXTRAS (the studio never exposed one —
  inventory note: `auraStyle` was clone-or-random only).

### 3.3 Which knobs live where — the tab mapping

| Tab | Contents (final labels per WS5 terminology map) | Writes to |
|---|---|---|
| **COLORS** | the 6 color roles with plain names + swatch sheet (reuse `_PaletteColorSheet`); background mode (solid/gradient/wallpaper/black); wallpaper picker (46 bundled) | `CustomThemeData` (per-theme, forks) |
| **TEXT** | font family (curated list), base size, dashboard text size, weight, spacing | font family → `CustomThemeData.font` (forks); sizes/weight/spacing → `VisualPrefs` (global, see note) |
| **EFFECTS** | particles on/off + count/type/color/physics/glow, screen glow, vignette/grain, atmosphere, tap fx | `VisualPrefs` (global — no forking) |
| **EXTRAS** | bullets glyph style, panel border/radius overrides, avatar aura, wallpaper immersive | per-theme pieces → `CustomThemeData`; panel chrome per §3.5 |

TEXT note: font FAMILY is already per-theme in both directions
(`ThemeFlair.font` + `CustomThemeData.font`) — forks. The size/weight/
spacing biases only exist as global prefs; splitting them per-theme is
new machinery for zero user-visible win — they stay global and the doc
says so honestly.

### 3.4 The coherent line (documented for users in plain language)

- **Theme = identity**: colors, font, wallpaper, bullets, aura.
  Travels with presets; switching themes replaces it; editing forks it.
- **Effects = atmosphere**: particles, glow, vignette, tap fx. Personal
  and device-dependent (performance). Applying a preset/built-in seeds
  them from its curated bundle (`kThemeCuration` — same as today);
  hand edits afterwards are yours until you pick another theme.
- One sentence version for the UI copy: *"Colors and fonts belong to
  the theme. Particles and glow are yours — they stay until you pick a
  new theme."*

### 3.5 Panel chrome — migrate, don't duplicate

`VisualPrefs.panel*` overrides apply on top of every theme in
`flairFor` (`app_theme.dart:530-590`) — they fight the per-theme model
(a user editing COLORS → panel sees nothing if an old panelColor
override silently wins). Rulings:

1. The EXTRAS panel border/radius/opacity controls keep writing
   `VisualPrefs.panel*` — BUT the tab shows an honest subheading
   "all themes" for these rows. (Per-theme panel chrome is TC4+
   optional polish, explicitly out of scope.)
2. COLORS → PANEL edits the theme's own card color. If a global
   `panelColor` override is active it would mask the edit — so when a
   panel color edit lands, any existing `panelColor` override is
   cleared to 0 (one-line migration). Same for scaffold — no override
   exists there, nothing to do.

### 3.6 Preset format fix (inheriting the good, dropping the flaw)

`SavedCustomTheme` keeps its shape for compat, but SAVE-export in the
Creator writes a **filtered** `VisualPrefs` snapshot: only the
atmosphere fields (particles/glow/vignette/grain/ambient/shader/
liquid/tapfx/type-biases). The functional passengers
(`inventoryDisplayMode`, `customDiceType`, `showDashboards`,
`showLichEyeBulletsSynergies`, `browseShowLichEyeBullets`,
`showSynergyCoopTags`) are explicitly reset to the user's live values
on LOAD — never overwritten by a visual preset. Implementation: a
`VisualPrefs` filter pair + tests. Loading a legacy preset with
passengers baked in: same filter applies at load time, so old presets
behave correctly too.

---

## 4. Survives vs dies — the studio inventory verdict

Evidence: full inventory in the TC1 research notes; citations refer to
`experience_studio_screen.dart` unless noted.

| Piece | Verdict | Notes |
|---|---|---|
| `_MockPreviewScreen` harness (`studio_flow.dart:120-498`) | **SURVIVES** — extracted into `ThemeMockRun` | the Creator's core; dock stripped to just RUN view (browse tab dies — themeing is judged on the run screen) |
| `_PaletteColorSheet` + color role rows (:3274-3290) | **SURVIVES** — ported to COLORS tab | rename roles to plain words per WS5 |
| BG mode chips + wallpaper picker (:3677-3861) | **SURVIVES** — COLORS tab | |
| `_TypographyStep` controls (`studio_typography.dart`) | **SURVIVES** — TEXT tab | minus its sticky mock header (the always-on mock replaces it) |
| `_ParticlesStep` controls (`studio_particles.dart`) | **SURVIVES** — EFFECTS tab | minus `_StickyParticleHeader`/`_ParticlePreview` — same reason |
| `_AmbianceStep` controls (`studio_ambiance.dart`) | **SURVIVES** — EFFECTS tab | shader/liquid/atmosphere rows included |
| `CustomThemeStore` (`theme_store.dart`) | **SURVIVES** — LOAD/SAVE backend | plus the §3.6 atmosphere filter |
| choose / gallery / source stages (:1467-2657) | **DIES** | replaced by the flat LOAD list |
| wizard dashboard `_buildHub` (:408-904) | **DIES** | the Creator screen IS the dashboard |
| DETAILS tab (:2675-2857) | **DIES** | trivia summary; the mock shows everything live |
| SAVE tab + `_onSavePreset`/`_onSaveAsNew` | **DIES** | SAVE becomes the optional export sheet |
| APPLY buttons / `_applyAndReturn` | **DIES** | nothing to apply — edits are already live |
| `_original*` snapshot-restore (:3058) | **DIES** | only existed for the stage/commit model |
| gallery flag soup (:142-165) | **DIES** | |
| quick slots (:2330) | **DIES** | preset-speed dial duplicating LOAD; complexity cost real. (If missed later: a pin-to-top in LOAD is the cheap resurrection.) |
| `_buildLiveLook` drag pane + `_buildElementsMock`/`_panelChromeMock` | **DIES** | mini-mocks made redundant by the always-on real mock |
| `_detectSavedPreset` name heuristics (:756) | **DIES** | no UPDATE ambiguity in overwrite-in-place model |
| aura editing | **NEW in Creator** | never existed — EXTRAS gains it |
| `initialTab` deep-link param | **DIES** | zero callers pass non-zero |

**Net deletion estimate:** ~3,500 of the studio's 5,700 lines;
~800 lines survive as ported controls inside the new panels.

---

## 5. Entry points (TC5 spec)

1. **Main menu** — the existing "Customization" button re-points to
   `ThemeCreatorScreen` (label becomes "Theme Creator" per WS5 map).
2. **Settings → STUDIO card** — same target.
3. **Active run** — header overflow menu gains "Customize Theme";
   MP pause overlay menu's existing 'themes' entry re-points.
   Mid-run editing is the user's explicit requirement — edits overwrite
   the active theme live; the run screen behind the Creator visibly
   re-skins on pop (it already rebuilds on `AppTheme.notifier`).
4. Studio route and files removed; navigation call sites updated.

---

## 6. TC1 skeleton prototype — what was verified

`test/theme_creator_layout_proto_test.dart` (throwaway, deleted after
TC2 lands the real shell): container-only skeleton of the §2 layout —

- 320×568 portrait: no overflow; mock is top 55% ±1px; tab strip 4
  equal chips.
- 844×390 landscape: rail exactly 340px; mock letterboxed right.
- 768×1024 tablet portrait: same rules scale.

Results recorded in the proto test comments. **Confirmed:** the
proportions hold at worst-case small-phone; no specification change
needed.

---

## 7. Handoff summary for TC2–TC5 agents

- **TC2**: build `ThemeMockRun` in `lib/widgets/theme_creator/` per
  §2.2 — extract, don't copy, the studio seed logic. Exit: isolation
  test renders it, re-rolls, no persistence writes.
- **TC3**: four tab panels per §3.3 with WS5 final labels. Every
  control must live-edit the mock with zero manual steps.
- **TC4**: the edit engine per §3.1/§3.2/§3.5/§3.6 — `baseMode` on
  `CustomThemeData`, auto-fork, autosave debounce, atmosphere-filtered
  presets, LOAD/SAVE sheets.
- **TC5**: entries per §5, studio deletion per §4 table, dead-code
  purge, full gate.
- Coordination: TC2 and the WS5 terminology map can proceed in
  parallel; TC3 waits on both; TC4 independent of TC3 (engine before
  panels is fine); TC5 last.
