# Theme System Reborn — Masterplan

> Compiled 2026-12-30 on user directive: own-initiative todo/fix list for
> customization coverage, a NEW 6-theme system (scrap the old), and 12
> premade color schemas for users who don't want to hand-pick.
> Artistic direction: **gun-cult liturgical × military precision** —
> the naming register of a religion that worships guns.

---

## Part 1 — The diagnosis (why this is right)

- **46 theme modes today**, with literal duplicates: Resourceful Rat ×2,
  The Breach ×2, Bullet Hell ×2, The Oubliette ×2, Unicorn ×4. Nobody can
  curate 46 themes; quality diluted across copies.
- **487 hardcoded `Color(0xFF…` sites** in screens/widgets + **656
  white/white70 text sites** — customization visually "works" on main
  surfaces but the app's deep surfaces (dialogs, meters, chips, sheets,
  MP UI) ignore it. Every dark-assumption also blocks a light theme.
- No middle path between "pick a premade" and "hand-tune 12+ colors in
  the fork editor" — the premade schemas fill exactly that gap.

## Part 2 — THE SIX (scrap all 46, ship these)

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
- ⚠ the hard one — depends on the white-text sweep (item C-2). Ships
  last, behind the coverage gate.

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
2. ◐ PARTIAL 2026-12-30 — **Excise the 46 legacy modes** (curation kits + particle defaults + ThemeRemix dead class excised; remaining: 22 orphan particle-preset enum values need v4 index migration surgery — deliberate, not hygiene) — enum cut plus every dead reference:
   curation tables, particle defaults, splash art pairing, avatar frames.
3. ✅ DONE 2026-12-30 — **Legacy migration** — persisted theme indices map to nearest of the
   six (or custom where the user had forked); migration matrix pinned
   computationally like the particle-preset audit.
4. ✅ DONE 2026-12-30 — **Per-theme atmosphere curation** (kits composed with T6-1: particles/schema/glow/shader per theme) — particle/ambient/liquid/shader/
   glow pairings per §2 — the out-of-box feel of each theme.
5. ✅ DONE 2026-12-30 — **Theme picker rebuild** — visual cards with live swatch strips and
   a one-line vibe, replacing the endless list.
6. **Field Manual inversion** — ink-on-paper token logic; the light
   theme ships only when its contrast harness passes (depends on C-2).

### WS-CS · color schemas
7. ✅ DONE 2026-12-30 — **Compose + verify the twelve** — implement as data, contrast harness
   (primary/secondary/headline on card ≥ 4.0, headline on scaffold ≥ 4.5).
8. ✅ DONE 2026-12-30 — **Schema picker in Theme Creator** — swatch cards in the colors tab,
   one-tap apply, live mock update.
9. ✅ DONE 2026-12-30 — **Fork-copy semantics** — applying a schema copies colors into the
   fork; subsequent individual edits win. Pinned by test.

### WS-COV · coverage (customization reaches EVERYTHING)
10. **Hardcoded-color triage** — the 487 `Color(0xFF` sites: classify
    semantic-vs-fixed (chest quality colors, rarity accents stay fixed
    by design); convert everything thematic to flair tokens.
11. **The white sweep** — 656 white/white70 text sites → onSurface/
    themed opacity tokens. This is the light-theme blocker.
12. **Dialogs, sheets, snackbars** — every overlay surface themed
    (several already partial; finish the species).
13. **MP/paradox surfaces parity** — lobby, paradox bar, emote/dice UI.
14. **Periodic tiles + dashboards** — deep audit of the highest-
    traffic widgets for bypassed tokens.
15. **Meters/bars/charts** — stat bars, DPS readouts, synergy graphs:
    semantic accent tokens, theme-aware.
16. **Contrast regression harness** — automated across all six themes:
    primary-on-card, text-on-scaffold, chip borders visible per theme.

### WS-PL · polish & finishing
17. **Font pairing finalization** — verify the §2 pairings render well
    at small sizes; adjust weights per theme.
18. **Avatar frame pairing** — one signature frame per theme.
19. **Number-styling matrix** — tabular/italic/sparkle/glow intent per
    theme locked + documented (some already sketched in §2).
20. **Showcase pass** — home menu, version plate, and splash pairing
    re-tuned to shine in each of the six; user eyeball review.

## Part 5 — sequencing

C-10/C-11 (coverage sweeps) enable everything downstream and carry no
design risk → start there. T6-1..5 is the creative core, independent
of coverage. T6-6 (Field Manual) gates on C-11. CS can ship any time
after T6-1 lands the fork architecture familiarity. Suggested order:
**10 → 11 → 1 → 2 → 3 → 7 → 8/9 → 4 → 5 → 12–16 → 17–20 → 6.**

---
*Creative direction, naming, and all compositions: agent initiative per
user directive 2026-12-30. Numbers are starting points — the contrast
harness (CS-1/COV-16) is the arbiter, not taste.*
