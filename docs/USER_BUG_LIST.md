# User-Reported Bug List

> **Codeword: `bug list`** — say "bug list" and notes get appended here.
> This is the live open-bug tracker. Keep it small enough to scan.
> Resolved history through 2026-12-30 is archived at
> `archive/USER_BUG_LIST_resolved_2026-12-30.md`.
>
> IDs are never reused. Highest historical live-tracker ID: **U-062**.
> Next unused ID after the 2026-12-30 audit additions: **U-072**.

---

## Open

### U-063 — Rat Gym engine mismatched four extraction-backed rules

- **Reported/confirmed:** 2026-12-30 — documentation consolidation audit.
- **Severity:** Medium-high for a trainer: no crash, but several visible
  fight rules teach wrong outcomes or omit real phase-skip pressure.
- **Evidence:**
  1. `gungeon_mate/lib/services/ratbox/rat_ai.dart:866` still applies
     tail-whip damage 10; extraction says 20.
  2. `rat_ai.dart:488` returns the ammo box for
     `playerPunchDamage × 2` = 10; extraction says `ReturnDamage = 20`.
  3. `_resolveSuper` (`rat_ai.dart` around 560–576) special-cases only
     taunt and tail-whip instant KO; extraction requires Brass Knuckles
     3★ and Pirouette 3★ instant-KO rules too.
  4. `_healsUsedThisBar++` (`rat_ai.dart:773`) increments when a cheese
     heal starts; extraction caps **successful** heals, so interrupted
     attempts must not consume the cap.
- **Canonical truth:** `RAT_BOXING_EXTRACTED_RULES.md` §2, §3, §7, §8,
  and implementation conformance table §14.
- **Status:** FIXED 2026-12-30 in app `d21c457` — all four errata
  corrected (tail whip 20, box return flat 20, brass/pirouette 3★
  instant-KO, successful-only heal cap) with six regression pins in the
  U-063 test group including the 2★ brass boundary case; 83/83 ratbox
  suite green. Archive at next periodic cleanup.


### U-064 — Theme-curated particle presets are masked by the typed particle path

- **Reported/confirmed:** 2026-12-30 — read-only app audit.
- **Severity:** High theme-contract defect: premade themes do not render their
  documented particle identities for a fresh/default user.
- **Evidence:**
  1. `gungeon_mate/lib/services/theme/theme_data_tables.dart:191-260` says
     premades ship complete identities and assigns presets such as
     `brassCasings`, `toxicBubbles`, `frostShards`, `voidRift`, and
     `inkSplatter`.
  2. `gungeon_mate/lib/widgets/theme_overlay.dart:640-652` always builds a
     non-null typed config from `ParticleType.values[prefs.particleTypeIndex]`
     and passes it to `ParticleField`.
  3. `gungeon_mate/lib/widgets/particle_engine.dart:387-390` resolves
     `widget.config ?? widget.preset.config`, so the curated preset config is
     discarded whenever the typed config exists.
  4. `particleTypeIndex` defaults to 0 (`theme_flair_prefs.dart:568`), and
     `ParticleType` index 0 is `dot` (`particle_types.dart:20-23`).
- **Repro:** fresh/reset visual prefs, choose Brass Oath, observe the normal
  non-menu particle field: generic dots render where the curation contract
  advertises brass casings. User shape overrides may be valid product design,
  but the current default/spec mismatch is not.
- **Fix direction:** define theme-default versus user-override ownership, then
  test the actual resolved render config.
- **Status:** FIXED 2026-12-30 in app `f4e756b`; integrated through
  `92a2ed9`. Auto theme identity, explicit shape overrides, editor controls,
  JSON round-trip, and legacy v1 migration are regression-pinned. Archive at
  next periodic cleanup.

### U-065 — Live wiki reader is unreadable in Field Manual

- **Reported/confirmed:** 2026-12-30 — read-only app audit.
- **Severity:** High accessibility defect: body text effectively disappears on
  the light paper theme.
- **Evidence:** `_WikiReaderScreenState._loadEntity` passes the themed scaffold
  color as `bgHex` but hardcodes `textHex: '#E8E8EC'` and
  `hairlineHex: '#2A2A30'` in
  `gungeon_mate/lib/screens/wiki_reader_screen.dart:103-110`. Field Manual's
  scaffold is `#EFE8D8`; measured contrast of `#E8E8EC` body text against it
  is approximately 1.0:1 (about 1.09:1 against lifted cream `#F7F2E6`).
- **Fix direction:** derive reader text/hairline colors from theme
  on-surface/border tokens and pin all six themes in a contrast regression.
- **Status:** FIXED 2026-12-30 in app `1edf115`; integrated through
  `92a2ed9`. Live reader colors now derive from each theme and pass
  body/hairline contrast on card and scaffold surfaces across all six themes.
  Archive at next periodic cleanup.

### U-066 — Offline rich wiki reference colors fail contrast on Field Manual

- **Reported/confirmed:** 2026-12-30 — read-only app audit.
- **Severity:** High accessibility defect for inline reference readability.
- **Evidence:** `_colorForRef` in
  `gungeon_mate/lib/widgets/rich_link_text.dart:31-46` uses dark-theme accent
  colors. Measured against Field Manual paper `#F7F2E6`: item/gun amber
  `#FFB74D` ≈1.55:1, character cyan `#80DEEA` ≈1.39:1, shrine purple
  `#B39DDB` ≈2.15:1, stat yellow `#FFD54F` ≈1.26:1, synergy cyan `#00B3CE`
  ≈2.25:1; all far below WCAG AA 4.5:1.
- **Fix direction:** make reference colors theme-aware role tokens and add
  component-level contrast tests on card and scaffold surfaces.
- **Status:** FIXED 2026-12-30 in app `1edf115`; integrated through
  `92a2ed9`. Semantic wiki reference colors are surface-adjusted while
  preserving hue identity, with rendered and palette-level contrast pins.
  Archive at next periodic cleanup.

### U-067 — Custom-theme wallpaper can leak into premade themes while the editor says Flat

- **Reported/confirmed:** 2026-12-30 — read-only app audit.
- **Severity:** Medium-high state/UX defect: hidden visual state leaks across
  themes and cannot be corrected from the visible editor UI.
- **Evidence:**
  1. `gungeon_mate/lib/widgets/theme_overlay.dart:278-285` forces
     `customBgMode` to `bgWallpaper` for non-custom modes, then reads the
     cached custom theme wallpaper whenever that mode matches.
  2. The wallpaper layer mounts whenever `customWallpaper != null`
     (`theme_overlay.dart:318-334`).
  3. `gungeon_mate/lib/widgets/theme_creator/panels/colors_panel.dart:139-143`
     displays every non-custom mode as `bgSolid`, hiding the Picture picker.
- **Repro:** set a wallpaper in Custom, switch to Brass Oath, then inspect a
  non-menu screen: the custom wallpaper can remain behind the premade while
  the editor says the background style is Flat.
- **Fix direction:** either suppress wallpaper outside Custom or introduce an
  explicit truthful global-wallpaper setting.
- **Status:** FIXED 2026-12-30 in app `08cdaec`; integrated through
  `92a2ed9`. Wallpaper, gradient, and none are Custom-theme-owned states;
  premades and suppressed menu/inspector surfaces force solid. Mounted
  `ThemeOverlay` regression tests are green. Archive at next periodic cleanup.

### U-068 — Wiki reader malformed-response errors escape typed error UI

- **Reported/confirmed:** 2026-12-30 — read-only app audit.
- **Severity:** Medium-high error-handling defect: malformed network/API
  payloads can bypass the designed offline/not-found/unknown error card.
- **Evidence:** `WikiReaderService.fetch` catches timeout/socket/http errors
  but calls `jsonDecode(body)` outside that normalization in
  `gungeon_mate/lib/services/wiki_reader_service.dart`; the screen catches
  only `WikiReaderException`. The test named `malformed response maps to
  unknown` currently expects `throwsA(isA<FormatException>())` in
  `gungeon_mate/test/wiki_reader_service_test.dart:143-146`, proving the
  mismatch.
- **Fix direction:** normalize decode/payload failures to
  `WikiReaderException(kind: unknown)` and update service plus widget tests.
- **Status:** FIXED 2026-12-30 in app `165ba96`; integrated through
  `92a2ed9`. Transport, decode, malformed-payload, and WebView/platform
  failures now normalize into the typed reader error contract. Archive at
  next periodic cleanup.

### U-069 — Six item names miss live wiki pages because no canonical-title mapping exists

- **Reported/confirmed:** 2026-12-30 — read-only app audit with live wiki.gg
  API batch query.
- **Severity:** Medium correctness/UX defect: affected entries cannot open
  their relevant live wiki article even though one exists.
- **Evidence:** querying all 509 item/gun display names returned exactly six
  missing exact titles: `C4 (Item)`, `Master Round I`, `Master Round II`,
  `Master Round III`, `Master Round IV`, and `Ser Junkan 1`. Wiki search shows
  canonical targets `C4`, `Master Round`, and `Ser Junkan`.
- **Fix direction:** add an explicit canonical wiki-title field or mapping,
  never runtime fuzzy matching; regression-test these six.
- **Status:** FIXED 2026-12-30 in app `165ba96`; integrated through
  `92a2ed9`. Exact canonical titles are mapped with no fuzzy runtime matching;
  live verification confirmed the old aliases are missingtitle and the canonical
  targets return pages. Archive at next periodic cleanup.

### U-070 — Tap sparkle motion is frame-rate dependent

- **Reported/confirmed:** 2026-12-30 — read-only app audit.
- **Severity:** Low-medium polish defect: tap feedback changes duration/speed
  with device refresh rate.
- **Evidence:** `gungeon_mate/lib/widgets/theme_overlay.dart:116-123` advances
  `p.pos += p.vel` and decrements life once per animation frame with no
  elapsed-time `dt`.
- **Fix direction:** use the same stopwatch/dt pattern as the main
  `ParticleField`.
- **Status:** FIXED 2026-12-30 in app `4c5b6a7`; integrated through
  `92a2ed9`. Tap sparkles now use fixed 60Hz simulation steps with 120fps,
  30fps, ring-decay, removal, and severe-hitch regression pins. Archive at
  next periodic cleanup.

### U-071 — BG Lab chrome controls are below the app's 40dp touch-target floor

- **Reported/confirmed:** 2026-12-30 — read-only app audit.
- **Severity:** Low accessibility/ergonomics defect in a prototype surface.
- **Evidence:** compact `ScaleButton` chrome in
  `gungeon_mate/lib/screens/bg_lab_screen.dart` uses explicit 30-36px
  widths/heights; the app's documented minimum target is 40dp.
- **Fix direction:** keep the visual glyphs compact but expand invisible hit
  padding to at least 40dp when BG Lab is productionized.
- **Status:** FIXED 2026-12-30 in app `358d2b7`; integrated through
  `92a2ed9`. Compact visual glyphs are unchanged while hit regions meet the
  app's 40dp floor, pinned by the BG Lab widget regression. Archive at next
  periodic cleanup.

---

## Carry-forward notes, not open bugs

- The narrow-viewport `quick_add_sheet` overflow seen once in a parallel
  full-suite run on 2026-12-23 is **not** carried as open: it passed
  standalone and on rerun. If it reproduces, log it with the next ID and
  exact viewport/test evidence.
- Rat dodge visual orientation is a validation task, not yet a bug:
  extraction proves the state-boolean predicates, while the engine follows
  the community/wiki visual mapping. Only log a bug if sprite-orientation
  validation disproves that mapping. See `RAT_BOXING_EXTRACTED_RULES.md` §5.
- Broad feature/task queues live in `../AGENT_STATUS.md`, not here. Theme
  coverage, home redesign, avatar variants, release/push decisions, and
  Rat Gym polish are tasks or decisions, not discrete confirmed bugs.

## Resolved

All U-001 through U-062 entries were already fixed, closed, or marked
won't-fix before consolidation. Their full evidence and fix SHAs are in
`archive/USER_BUG_LIST_resolved_2026-12-30.md`. Do not copy resolved rows
back into this file unless a regression is confirmed; regressions receive
the next unused ID.

## Tracker rules

1. Log confirmed bugs only; no speculation.
2. Use the next `U-###` ID and never reuse old IDs.
3. Include severity, evidence, file/line references, and repro or fix notes.
4. When fixed, mark the entry fixed with commit SHA/date, then archive it
   during the next periodic cleanup.
5. Do not maintain shadow bug lists in chat, memory, or feature specs.
