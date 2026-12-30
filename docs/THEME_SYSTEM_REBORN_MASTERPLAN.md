# Theme System Reborn — Masterplan

> Compiled 2026-12-30 on user directive: own-initiative todo/fix list for
> customization coverage, a NEW 6-theme system (scrap the old), and 12
> premade color schemas for users who don't want to hand-pick.
> Artistic direction: **gun-cult liturgical × military precision** —
> the naming register of a religion that worships guns.
>
> Implementation status updated 2026-12-30 (later same day): T6-1, T6-3,
> T6-4, T6-5, WS-CS, WS-COV-1/2/3/4/5 are committed in the app. THE SIX
> are all visible — the white sweep converted every non-excluded
> `Colors.white*` chrome site to theme-aware ink, the derived-scheme
> contrast harness passes on all six (it caught and fixed Field Manual
> onSecondary 2.81:1, coldChamber error 4.47, neonHymn/voidLitany
> on-accents, and deepened voidLitany secondary to 0xFFC84545), and
> Field Manual shipped at the T6-6 flip. Remaining: COV polish rows, user showcase review.

---

## Part 1 — The diagnosis (why this is right)

- **54 persisted theme modes before Reborn — 53 legacy modes plus custom**, with literal duplicates: Resourceful Rat ×2,
  The Breach ×2, Bullet Hell ×2, The Oubliette ×2, Unicorn ×4. Nobody can
  curate 53 overlapping legacy themes; quality diluted across copies.
- **Coverage is still the blocker.** Census rerun 2026-12-30 against the
  post-implementation `lib/` tree: 1,426 raw `Color(0xFF…` literals across
  65 files, but 1,021 of those live in theme/particle/token definition
  files rather than UI bypasses. Outside those definition files there are
  405 literals; after excluding fixed game/art identity candidates
  (quality/elemental colors, avatar-frame art data, dice colors, ratbox
  renderer colors), about **255 semantic-triage candidates** remain. For
  white ink, the narrow `TextStyle(color: Colors.white…)` census is
  **265 candidate sites** after the same fixed/art exclusions; the broad
  `Colors.white/white70` any-use count is 619 but includes borders,
  effects, and non-text uses. These are classifier inputs, not exact bug
  counts — use them as the starting inventory and re-run the census when
  claiming progress.
- No middle path between "pick a premade" and "hand-tune 12+ colors in
  the fork editor" — the premade schemas fill exactly that gap.

## Part 2 — THE SIX (retire the 53 legacy modes, ship these)

Naming register: liturgical-military — sacraments, oaths, hymns,
litanies — because the Gungeon is a gun-church. Each is a full identity:
palette, radii, glyph, number styling, font pairing, atmosphere pairing.

> **Font constraint discovered in execution (2026-12-30):** the app
> bundles exactly twelve fonts and `AppFontLabel.migrate()` rewrites
> anything else on application — fonts outside the roster silently
> become Fjalla One. THE SIX are therefore composed entirely within
> the bundled roster (gungeon, megrim, bungee, germaniaOne, anton,
> lilitaOne, fjallaOne, wallpoet, monoton, pressStart2p, specialElite,
> orbitron). Bundling new families is possible but re-expands the
> deliberately-curated picker — recompose first, bundle only if a
> voice is truly missing.

### 1. BRASS OATH — the default
*Hegemony regulation issue. Disciplined, warm, professional.*
- scaffold `#14131A` · card `#1E1C26` · primary `#E0A93E` (hegemony brass)
- secondary `#B8B3C7` (parade silver) · headlineStat `#FFD977` (shell gold)
- radii 8 (square-shouldered) · glyph `▸` · tabular figures, no sparkle
- font: **Fjalla One** body / **Wallpoet** headings — regulation workhorse
  sans + engraved plaque caps (the military plaque pairing)
  · original pick Rajdhani substituted: not in the bundled roster
- atmosphere: gungeonDust particles, faint brass glow, no liquid
- mood words: regulation, precision, the gungeon's own brasswork

### 2. TOXIC VESPERS
*Evening prayers in the poison chapel. Organic, wet, luminescent.*
- scaffold `#0D140F` · card `#16211A` · primary `#7FE035` (acid)
- secondary `#4ECDA0` (venom teal) · headlineStat `#C6FF5E` (lime flare)
- radii 16 (organic round) · glyph `✜` · slight number glow
- font: **Lilita One** body / **Germania One** headings — organic chunky
  rounds + blackletter liturgy (the vespers voice IS blackletter)
  · original pick Righteous substituted: not in the bundled roster
- atmosphere: venom liquid tank (low), spore-ish drifting particles
- mood words: irradiated, monastic, glowing fontanels

### 3. COLD CHAMBER
*A clean round in a cold breech. The minimalist's dark theme.*
- scaffold `#0E141B` · card `#17222E` · primary `#6FC3E8` (glacier)
- secondary `#A8C8DC` (frost silver) · headlineStat `#B5E8FF` (ice white)
- radii 6 (crisp angular) · glyph `·` · tabular, zero glow default
- font: **Orbitron** single-voice — geometric sci-fi HUD clinicals
  · original pick ShareTechMono substituted: roster has no tech-mono;
  Orbitron is the clinical cold voice
- atmosphere: ash/snow ambient at low density, no glow
- mood words: sterile, calm, double meaning (gun chamber / cold room)

### 4. NEON HYMN
*The loud one. Choir practice in an arcade cathedral.*
- scaffold `#150A14` · card `#241226` · primary `#FF3D9A` (hot pink)
- secondary `#B96BE8` (electric orchid) · headlineStat `#FF7BC5` (candy)
- radii 20 (full round) · glyph `✦` · sparkle numbers ON, italic numerals
- font: **Bungee** body / **Monoton** headings — fat arcade marquee +
  LITERAL neon-tube script (upgraded by the substitution: Monoton is
  neon tubing itself) · original pick Audiowide not in the roster
- atmosphere: neon fog shader, magenta glow, sparkle particles
- mood words: maximalist, joyful, the former-unicorn energy matured

### 5. VOID LITANY
*Scripture from the jammed side. Purple void + cursed red.*
- scaffold `#0E0A16` · card `#1A1226` · primary `#9D6FF0` (spectral violet)
- secondary `#D05050` (jammed crimson) · headlineStat `#C9A0FF` (bright spectral)
- radii 12 · glyph `◆` · faint violet number glow
- font: **Fjalla One** body / **Megrim** headings — thin wire scripture
  over a quiet sans (Megrim was already bundled — survives as picked)
- atmosphere: abyss ambient scene, violet glow, slow drift particles
- mood words: heretical, whispered, the cult's own theme

### 6. FIELD MANUAL — the light one
*Printed matter. Daylight-readable ink on aged paper.*
- scaffold `#EFE8D8` (aged paper) · card `#F7F2E6` (lifted cream)
- primary `#8A5A2B` (leather) · secondary `#5C5446` (ink brown)
- headlineStat `#B0791F` (dark gold — contrast-safe on paper)
- text ink `#1E1A14` · radii 10 · glyph `•` · tabular figures
- font: **Special Elite** single-voice — typewritten regulation issue;
  field manuals were literally typed (already bundled)
- atmosphere: NONE by default — paper doesn't glow; particles disabled
- ⚠ the hard one — depends on the white-text sweep (work item 11).
  Ships last, behind the coverage gate.

## Part 3 — THE TWELVE premade color schemas

Palette-only packs for the custom fork — one tap copies the five core
colors in, every individual color stays tweakable after. No lock-in.
All verified against a contrast harness before shipping (item CS-1).

| # | Name | scaffold | card | primary | secondary | headline |
|---|---|---|---|---|---|---|
| 1 | **Ember** | #16100E | #241812 | #FF7A45 | #E8A87C | #FFB84D |
| 2 | **Miasma** | #0E1410 | #182018 | #5EE8A0 | #3DA0A0 | #A0FFC8 |
| 3 | **Glacier** | #0C1218 | #16222E | #7CC8FF | #A8D8F0 | #C8ECFF |
| 4 | **Royal** | #120E18 | #1E1626 | #E8C85E | #9D6FF0 | #FFE89D |
| 5 | **Sakura** | #161014 | #241A20 | #F0A0B8 | #C8A0E8 | #FFC8D8 |
| 6 | **Static** | #0A0A0C | #161618 | #3DF0FF | #FF3DE8 | #A0F8FF |
| 7 | **Verdant** | #0E120C | #1A2014 | #A0D850 | #70B870 | #D8FF88 |
| 8 | **Crimson Oath** | #140E0E | #221414 | #E84040 | #E8D8C8 | #FF6E6E |
| 9 | **Brine** | #0C1418 | #142228 | #50E0C8 | #E8D8A8 | #88FFE8 |
| 10 | **Hollow** | #101012 | #1C1C20 | #E8E8EC | #888890 | #FFFFFF |
| 11 | **Solar** | #161208 | #241C0E | #FFC83D | #E89050 | #FFE088 |
| 12 | **Witchlight** | #100A18 | #1C1428 | #B86FF0 | #6FE8D8 | #DCA8FF |

Duotone discipline: every schema is dark (they are variants for custom
dark themes — Field Manual covers the light need). Hollow is the
deliberate monochrome outlier for purists.

---

## Part 4 — The 20-item work list

### WS-T6 · the six-theme system
1. ✅ DONE 2026-12-30 — **Implement the six flairs** — full ThemeFlair identity per §2
   (palette, radii, glyph, number styling, fonts, frames).
2. ✅ DONE 2026-12-30 — **Excise the 53 legacy modes + T6-2 preset surgery** (curation kits + particle defaults + ThemeRemix dead class excised; 22 orphan ParticlePresets cut 30→8 with v4→v5 index migration — kept presets keep identity, orphans land on gungeonDust auto) — enum cut plus every dead reference:
   curation tables, particle defaults, splash art pairing, avatar frames.
3. ✅ DONE 2026-12-30 — **Legacy migration** — persisted theme indices map to nearest of the
   six (or custom where the user had forked); migration matrix pinned
   computationally like the particle-preset audit.
4. ✅ DONE 2026-12-30 — **Per-theme atmosphere curation** (kits composed with T6-1: particles/schema/glow/shader per theme) — particle/ambient/liquid/shader/
   glow pairings per §2 — the out-of-box feel of each theme.
5. ✅ DONE 2026-12-30 — **Theme picker rebuild** — visual cards with live swatch strips and
   a one-line vibe, replacing the endless list.
6. ✅ DONE 2026-12-30 — **Field Manual inversion / T6-6 flip** — the
   white sweep (item 11) landed across all non-excluded files, the
   WS-COV-5 derived-scheme contrast harness passes on all six themes,
   and fieldManual joined kVisibleThemes + kPickerThemes. Ink-on-paper
   is live.

### WS-CS · color schemas
7. ✅ DONE 2026-12-30 — **Compose + verify the twelve** — implement as data, contrast harness
   (primary/secondary/headline on card ≥ 4.0, headline on scaffold ≥ 4.5).
8. ✅ DONE 2026-12-30 — **Schema picker in Theme Creator** — swatch cards in the colors tab,
   one-tap apply, live mock update.
9. ✅ DONE 2026-12-30 — **Fork-copy semantics** — applying a schema copies colors into the
   fork; subsequent individual edits win. Pinned by test.

### WS-COV · coverage (customization reaches EVERYTHING)
10. **OPEN — Hardcoded-color triage** — start from the 2026-12-30 census:
    405 literals outside definition files, about 255 semantic-triage
    candidates after fixed game/art exclusions. Classify semantic-vs-fixed
    (chest quality colors, rarity accents, true game-art palettes stay
    fixed by design); convert everything thematic to flair tokens.

    **Per-file verdicts (Devin slot 2, 2026-12-30 deep census — 1398 raw
    `Color(0xFF` hits, 65 files):**

    *FIXED by design — do not convert (semantic content identity):*
    - Definition layer: `app_theme_modes.dart`, `particle_presets.dart`,
      `theme_data_tables.dart`, `theme_custom_data.dart`,
      `theme_flair_prefs.dart`, `tokens.dart`, `app_theme.dart`
    - Content identity: `avatar_frame.dart` (frame catalog colors),
      `dice_roll.dart` + `settings_sections.dart` (physical die faces),
      `liquid_tank.dart` (named LiquidKind palettes blood/venom/umbra),
      `run_log_entry.dart`, `multiplayer_messages.dart` (conn-status),
      `elemental_tagger.dart`, `quiz_data.dart`, `quality_badge.dart`,
      `contrast.dart`, `game_icon.dart` (S-ring), `codex_fav_button.dart`
      (heart), `synergy_glow.dart` + `browse_pills.dart` +
      `browse_screen.dart` meta pills (LEB/synergy purple identity),
      `dash_capsules.dart` (capsule-type colors), `rich_link_text.dart` +
      `rich_link/peek_sheets.dart` (link-category colors),
      `quiz_answers.dart` + quiz correct/wrong + streak golds,
      `effect_chips.dart` (status-effect categories),
      `item_detail/header.dart` + `gun_stats.dart` + `gun_synergies_tab.dart`
      gun-frame/S-rank/synergy accents, `inventory_list_row.dart` +
      `periodic_tile.dart` rarity colors, `ammonomicon_screen.dart` +
      `ammonomicon_widgets.dart` (AmmonomiconColors identity),
      `active_run_screen.dart` Windgunner cyan banner (character identity),
      `cool_curse_sheet.dart`/`cool_curse_screen.dart` jammed reds +
      CURSULA orange (action identity), `themed_number.dart` FF4757 halo,
      `ambient_field.dart` ember/plasma splits (effect-type colors,
      already primary-lerped), `page_frame.dart` (minimalist paper flag),
      `mp_lobby_screen.dart` + `paradox_player_panel.dart` +
      `avatar_picker.dart` player-identity accents, `mp_reconnect_banner.dart`
      (dark-on-bright already correct), `main.dart` ErrorWidget
      (context-free last resort)
    - Foreign lanes: `ratbox/*` (55 hits — Rat Gym agent),
      `bg_lab/*` (0 hits)

    *CONVERT — genuine chrome (surgical batch, ~12 sites):*
    - `active_run_helpers.dart` layout-picker chip bg `232326` → card token
    - `end_run_confirm_dialog.dart` fullscreen bg `08060A` → `flair.scaffold`
    - `home_screen.dart` AlertDialog bg `1E1E22` → remove (dialogTheme
      already themes)
    - `wiki_reader_screen.dart` card border `2A2A30` → flair border token
    - `character_select_screen.dart` luminance-dupe `1C1C1E`/white →
      `colorScheme.onSurface`
    - `huntress_dashboard.dart` panel bg `101408` → `flair.card`
      (keep lightGreen border = Huntress identity)
    - `periodic_tile.dart` `17150F` panel fallback → card token (verify)
    - `quiz_session_screen.dart` `1E1E22`/`8E6F3E` card colors → tokens
    - `mp_handlers.dart` `FFD54F` MP-event gold → `flair.headlineStat`
    - `palette_color_sheet.dart` `16161C`/`1A1A22` creator chrome → tokens
      (verify creator-preview semantics first)

    *The real volume is the white sweep below — hex chrome is surgical.*
11. ✅ DONE 2026-12-30 — **The white sweep** — 843 raw `Colors.white*`
    sites triaged; every non-excluded chrome site converted to themed
    ink (`_inkOf` → colorScheme.onSurface, `Contrast.pickOnColor` for
    on-accent text, ink params threaded through CustomPainters).
    Remaining 49 hits are foreign lanes (ratbox/bg_lab) or intentional
    (sheen default, particle palette, WHITE frame preset, picker
    swatch, theme spec).

    **White census (Devin slot 2):** 843 raw `Colors.white*` hits.
    Breakdown: `white`×650, `white38`×45, `white54`×42, `white70`×38,
    `white24`×31, `white60`×20, `white12`×12, `white30`×8, `white10`×6.
    Conversion convention already proven in `ammonomicon_widgets.dart`:
    `final onSurface = Theme.of(context).colorScheme.onSurface;` then
    `onSurface.withValues(alpha: X)` for dimmed/chrome uses,
    `onSurfaceVariant` for ~0.7 secondary text. EXCEPTIONS that stay
    white: text/icons on fixed-color semantic surfaces (rarity badges,
    colored buttons/chips, player-identity accents, dice faces) —
    triage per site, same FIXED/CONVERT logic as item 10.
12. **Dialogs, sheets, snackbars** — every overlay surface themed
    (several already partial; finish the species).
13. **MP surfaces parity** — connect, lobby, dice, reconnect chrome, and
    shared-run UI. ParadoxBar, emote UI, and chat are retired and must not
    be restored as coverage targets.
14. **Periodic tiles + dashboards** — deep audit of the highest-
    traffic widgets for bypassed tokens.
15. **Meters/bars/charts** — stat bars, DPS readouts, synergy graphs:
    semantic accent tokens, theme-aware.
16. ✅ DONE 2026-12-30 — **Contrast regression harness** — component-level
    pins landed: chip label on alpha-composited chip background, chip
    border visibility floor, divider quiet-but-present floor, stat-group
    accents at large-text — all across THE SIX in
    `theme_six_contrast_test.dart`. Automated light-surface leakage guard
    `theme_leakage_guard_test.dart` scans chrome for raw-white regressions
    against an exact defended allowlist; writing it caught seven real
    sweep survivors (dashboard inactive-state dimming + disabled button
    fill), all fixed in the same pass.

### WS-PL · polish & finishing
17. ✅ DONE 2026-12-30 — **Font pairing finalization** — matrix locked in
    `THEME_POLISH_MATRIX.md`: all six pairings match §2 exactly (incl.
    Field Manual single-voice by design). Deviations reconciled as
    deliberate; small-size verdict deferred to the row-20 eyeball pass.
18. ✅ DONE 2026-12-30 — **Avatar frame pairing** — one signature frame
    per theme verified in the catalog (`THEME_POLISH_MATRIX.md`); fork
    inheritance confirmed in `_forkSeed` and pinned by a new
    `avatarFrameId` parity expectation in `theme_edit_engine_test.dart`.
19. ✅ DONE 2026-12-30 — **Number-styling matrix** — locked in
    `THEME_POLISH_MATRIX.md`. Deviations reconciled as deliberate:
    Toxic Vespers glyph split (`•` bullet + `☣` header, implementation
    stands over plan `✜`), Field Manual headline deepened `#B0791F`→
    `#8A5A10` for paper contrast (plan is stale), Cold Chamber w600
    clinical register.
20. **◐ IMPLEMENTATION DONE — eyeball user** — **Showcase pass.** Scope
    reality-checked against the fixed-home decision (user direction
    2026-12-30): home menu + version plate are deliberately Brass Oath
    identity regardless of active theme, so per-theme tuning there is
    superseded. The splash surface (settings status strip) gained the
    glyph-emblem fallback — themes without literal art now show their
    own glyph glowing in primary instead of a bare gradient. Remaining:
    user eyeball review on device.

## Part 5 — sequencing

As of 2026-12-30 the creative core is already committed: T6-1, T6-3,
T6-4, T6-5, and WS-CS. Remaining sequencing should therefore be practical,
not the original pre-implementation order: **10/11 coverage sweeps →
12–15 surface parity → 16 component-level contrast harness → 17–19 polish
matrixes → 6 Field Manual visibility → 20 user showcase review.** T6-2
continues in parallel as careful preset-index migration surgery, not as
casual deletion of backward-compatible enum inventory.

---
*Creative direction, naming, and all compositions: agent initiative per
user directive 2026-12-30. Numbers are starting points — the contrast
harness (CS-1/COV-16) is the arbiter, not taste.*
