---
description: Playwright UI testing reference — secondary web smoke/visual checks for GungeonMate
---

# Playwright UI Testing Reference

Playwright is a secondary verification tool. GungeonMate is Android-first;
web rendering is useful for smoke, layout, and console-error discovery but
is not proof of Android behavior. Device/emulator validation remains the
high-confidence gate for touch, Nearby Connections, performance, and feel.

## Build and serve

```bash
cd X:\Studio\Projects\GungeonMate\gungeon_mate
C:\src\flutter\bin\flutter.bat build web --release
cd build\web
python -m http.server 8099
```

Open `http://localhost:8099` with the available browser/Playwright tooling.
Use a mobile viewport such as 390x844.

## What to check

1. App reaches the main menu without a blank canvas.
2. Browser console has zero errors.
3. Primary navigation destinations render: active run/character flow,
   browse, detail, settings, theme creator/picker, wiki reader where
   applicable, and Rat Gym if the lane touched it.
4. Text scaling/viewport changes do not create obvious overflow.
5. Screenshots are stored only as temporary evidence unless the user asks
   for a visual-regression library.

## Flutter web caveats

- Flutter often renders to canvas; accessibility snapshots are more useful
  than DOM assumptions.
- Nearby Connections multiplayer is Android-only and cannot be validated in
  browser Playwright.
- Visual effects and fonts can differ from Android. Treat web failures as
  evidence to investigate, not automatic proof of app failure.
- Do not write tests around retired screens/features such as Experience
  Studio, Surprise gifts, chat/emotes, or ParadoxBar.

## Tool naming

Exact browser tool names depend on the active MCP/client. Use the available
navigation, snapshot, click/type, resize, console, and screenshot primitives
rather than copying obsolete `mcp0_*` names literally.
