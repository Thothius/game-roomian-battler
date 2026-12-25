# TERMINOLOGY MAP — plain-language customization (WS5)

Locked 2026-12-25. This is the vocabulary the Theme Creator (WS2-TC3)
is born with, and the register every surviving customization surface
migrates to. Rule of thumb: **a non-developer instantly understands
every label; anything non-obvious carries a tooltip.**

## 1. Voice rules

1. Imperative verbs for actions ("Save look", not "Save action").
2. No nouns-as-verbs, no developer words. Banned in user-facing copy:
   `config`, `params`, `override` (as a noun), `curation`, `schema`,
   `preset` where "look" or "theme" reads better (see §2 — "preset"
   is *borderline-acceptable* only in "saved looks" contexts, never in
   the Creator's primary flow).
3. Sentence case for sentences, CAPS only for small section headers
   (the app's established chrome style).
4. Second person sparingly ("your colors"), never commanding
   ("you must").
5. Every control that isn't self-explaining gets a tooltip — the user
   explicitly asked: *tooltips needed*.

## 2. The concept map — jargon → plain → tooltip

### Theme identity (the Creator's COLORS / TEXT / EXTRAS tabs)

| Jargon (studio era) | Plain label | Tooltip |
|---|---|---|
| CANVAS / scaffold | **Background color** | "The main screen color behind everything." |
| PANEL / card color | **Panel color** | "Cards, tiles and sheets sit on this color." |
| PRIMARY / accent | **Main accent** | "The highlight color — buttons, borders, important numbers." |
| SECONDARY | **Second accent** | "A supporting highlight used for contrast details." |
| HEADLINE STAT | **Big number color** | "The color of your most important stats." |
| BULLET COLOR | **Bullet color** | "The color of list bullets and small markers." |
| bg mode: SOLID / GRADIENT / WALLPAPER / NONE | **Background style: Flat / Blend / Picture / Plain black** | "Flat: one color. Blend: smooth color fade. Picture: pick a wallpaper. Plain black: nothing behind the effects." |
| WALLPAPER picker | **Background picture** | "Artwork behind everything, dimmed so text stays readable." |
| IMMERSIVE (wallpaper) | **Moving wallpaper** | "The background picture slowly zooms and tilts as you move your phone." |
| FONT / TYPE | **Font** | — (self-explaining) |
| BASE FONT SIZE | **Text size** | "Makes all writing bigger or smaller." |
| DASHBOARD TEXT | **Inventory text size** | "Text size on your run screens, independent of everything else." |
| WEIGHT BIAS | **Text thickness** | "Thinner or thicker letters everywhere." |
| LETTER SPACING | **Letter spacing** | — (self-explaining) |
| BULLETS glyph style | **Bullet symbol** | "The little marker in front of list entries." |
| avatar AURA | **Avatar frame** | RETIRED 2026-12-25 — auras merged into the unified avatar-frame system: theme auras are now baseline frames. |
| CURATED | **Built-in themes** | — |
| CUSTOM LOOK | **My theme** | — |

### Effects (the EFFECTS tab — plain from birth)

| Jargon | Plain label | Tooltip |
|---|---|---|
| PARTICLES | **Floating particles** | "Tiny drifting shapes that float across the screen." |
| particle TYPE / schema | **Particle shape** | — |
| particle COUNT | **Particle amount** | "More particles look richer but use more battery." |
| SIZE & SPEED | **Size / speed** | — |
| particle PHYSICS: LINKS / BOUNCE / CHAOS / TILT | **Connections / Bounce / Wild motion / Tilt reactive** | Links: "Nearby particles connect with faint lines." Bounce: "Particles bounce off screen edges instead of wrapping around." Chaos: "Particles wander unpredictably instead of drifting straight." Tilt: "Particles react when you tilt your phone." |
| particle GLOW | **Particle glow** | "Particles shine with a soft halo." |
| ITEM ICONS / CUSTOM SPRITE | **Floating item icons** | "Float tiny gun and item icons instead of shapes." |
| SCREEN GLOW / ambient glow | **Screen glow** | "A soft colored light that breathes behind the screen." |
| GLOW STYLE (ORBIT/PULSE/HALO…) | **Glow motion** | "How the screen glow moves — orbiting, pulsing, or still." |
| GLOW COLOR | **Glow color** | — |
| VIGNETTE | **Edge shadow** | "Darkens the corners of the screen for a cinematic look." |
| GRAIN | **Film grain** | "A subtle old-film speckle over everything." |
| SHADER (FOG/RAIN) | **Animated backdrop** | "A moving fog or digital rain effect behind everything. Uses more battery." |
| LIQUID TANK | **Liquid fill** | "The bottom of the screen fills with bubbling liquid or sliding shells." |
| AMBIANCE | **Background mood** | "Painterly effects like god-rays, ash or scanlines behind everything." |
| CINEMA BARS | **Cinema bars** | "Soft black bars at the top and bottom, like a movie." |
| TAP FX: SPARKLES / RIPPLE | **Tap sparks / Tap ripple** | Sparks: "A tiny burst of particles wherever you tap." Ripple: "A small ring expands wherever you tap." |
| ATMOSPHERE LOAD | **Effects load** | "How many effects are on — heavy loads use more battery." |

### Actions and flow (the Creator chrome)

| Jargon | Plain label | Tooltip / note |
|---|---|---|
| EQUIP | **Use** | — |
| APPLY | — gone — | Direct editing means nothing needs applying. |
| SAVE / SAVE PRESET / SAVE & APPLY | **Save look** | "Keeps a copy you can come back to. Optional — your current look always saves itself." |
| LOAD / PICK PRESET / BROWSE PRESETS | **Load a look** | — |
| CLONE EXISTING PRESET | **Copy a saved look** | — |
| USE AS BASE | **Start from this** | — |
| NAME YOUR PRESET | **Name this look** | — |
| DELETE PRESET | **Delete** | — |
| LIVE PREVIEW / FULLSCREEN PREVIEW | **Preview** | In the Creator the preview is always visible, so this word mostly disappears. |
| START BLANK | **Start fresh** | — |
| UNSAVED | — gone — | Nothing is ever unsaved in the Creator. |
| QUICK SLOTS / SET SLOT | **Quick picks** | (TC5 decision — may not survive at all.) |

### Surviving settings-surface strings (updated in place)

| Current | Plain replacement | Tooltip |
|---|---|---|
| DICE STYLE | **Dice look** | "How the dice look when you roll for run buffs." |
| RUN DISPLAY | **Run screens** | — (section header) |
| SPECIAL PANELS | **Special item panels** | "Extra trackers for special guns and items, like Gunderfury's level." |
| SYNERGY READOUT | **Synergy info** | — (section header) |
| Show simulated synergies for all guns | **Show all possible gun synergies** | "Gun details list every synergy as if you owned Lich's Eye Bullets." |
| DANGER ZONE | **Danger zone** | — (already plain) |
| RESET ALL DATA | **Erase everything** | "Deletes all saves, themes and settings. This cannot be undone." |

### Dies with the studio — no action

CURATED/CLONE/EQUIP gallery machinery, LIVE LOOK, THIN STACK, DETAILS
wizard steps, START FROM, SAVE AS NEW / UPDATE PRESET, STUDIO entry
label (the entry becomes **Theme Creator** / plain "Themes" per TC5).

## 3. The one-sentence model explanation (in-app copy)

Shown once at the top of the Creator, per THEME_CREATOR_DESIGN.md §3.4:

> **"Colors and fonts belong to the theme. Particles and glow are
> yours — they stay until you pick a new theme."**

## 4. The effects-load honesty note

`ATMOSPHERE LOAD` survives in the Creator as **Effects load** — a
plain meter with the tooltip above. When the load is heavy the meter
says so in words ("heavy — uses more battery"), not just color.

## 5. Implementation status

- [x] Map locked (this doc)
- [ ] WS2-TC3 panels born with these labels
- [ ] Settings toggles updated in place (DICE STYLE→Dice look etc.)
- [ ] Studio strings die with the studio in TC5 — no migration work
