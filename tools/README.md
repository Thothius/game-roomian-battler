# Tools Index

This directory is intentionally mixed: reference data, reusable utilities,
and historical one-off extraction pipelines live together. Do not assume a
script is a supported repeatable pipeline just because it exists here.

## Current operational utilities

- `launch_emulator.bat` — boots/selects an emulator, finds the newest APK in
  the canonical workspace while excluding nested git worktrees, installs it,
  and launches the app.
- `import_avatar_drop.py` — imports a folder of avatar images into
  `gungeon_mate/assets/images/avatars` with cropping, dedupe, and sequential
  IDs. Requires Pillow.
- `reencode_wallpapers.py` — batch re-encodes custom wallpaper WebPs. Run
  from `gungeon_mate/` as documented in the script.
- `bug_report_pipeline.gs` — Google Apps Script backend for emailed in-app
  bug reports. It is setup reference, not something to execute locally.

## Reference data snapshots

Useful read-only evidence for data audits:

- `gungeon_dump.json`
- `encounter_db.json`
- `english_strings.txt`
- `en_items.txt`, `en_enemies.txt`, `en_synergies.txt`
- merge/probe/synergy report JSON files

Treat these as point-in-time extraction evidence, not automatically current
game truth. Cite timestamps and compare against the wiki or app data when it
matters.

## Historical one-off pipelines

`dump_gungeon.py`, `probe_more_data.py`, `probe2_deep.py`,
`merge_game_data.py`, `merge_stats.py`, `merge_round2.py`, `merge_round3.py`,
`merge_synergies.py`, `extract_sprites.py`, `strip_avatar_borders.py`, and
`gen_sigil_splashes.py` document how particular data/asset batches were once
produced. They may overwrite files, depend on obsolete schemas, or predate
Theme System Reborn. Read them fully before running; do not run them merely
because their paths now resolve.

Their stale absolute paths were repaired to the canonical workspace during
the 2026-12-30 consolidation. That was an auditability fix, not a promise
that every script is still product-current.

## Current repeatable app verification tools

The maintained DPS scripts live in the app repo at `../gungeon_mate/tool/`:

```bash
cd X:\Studio\Projects\GungeonMate\gungeon_mate
python tool\fetch_wiki_gunstats.py
python tool\verify_dps.py
```

Flutter verification remains the canonical gate documented in
`../docs/TECHNICAL_REFERENCE.md`.
