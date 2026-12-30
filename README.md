# GungeonMate Project Workspace

This repository is the **coordination and documentation repo** for
GungeonMate. The Flutter application lives in the separate nested app repo:

```text
X:\Studio\Projects\GungeonMate\gungeon_mate
```

## Start here

1. `AGENT_STATUS.md` — live multi-agent board, slots, file locks, queue.
2. `AGENTS.md` — coordination, safety, commit discipline.
3. `docs/README.md` — documentation index and archive policy.
4. `docs/TECHNICAL_REFERENCE.md` — exact toolchain, architecture, commands.
5. `docs/USER_BUG_LIST.md` — live bug tracker.

## Repository layout

| Path | Purpose |
|---|---|
| `gungeon_mate/` | Independent Flutter app git repository (`Thothius/GungeonMate`) |
| `docs/` | Current technical, design, active-spec, and reference documentation |
| `docs/archive/` | Historical plans/audits/snapshots, preserved but not current instructions |
| `.devin/workflows/` | Operational workflows for agents |
| `.devin/skills/` | Project-specific Flutter/design skills |
| `tools/` | Reference snapshots, reusable asset/emulator utilities, and historical one-off scripts — read `tools/README.md` first |
| `app-releases/` | Local release APK archive when the user chooses to copy artifacts |

## Important operational facts

- Root remote: `https://github.com/Thothius/game-roomian-battler.git`
- App remote: `https://github.com/Thothius/GungeonMate.git`
- `gungeon_mate/` is intentionally gitignored here; commit app changes in
  the app repo, not this one.
- Use explicit paths when staging. Do not sweep foreign agent/user WIP.
- Do not push unless the user explicitly asks.
- Canonical Flutter command: `C:\src\flutter\bin\flutter.bat`.

For product features and download information, see
`gungeon_mate/README.md` or the public app repository.
