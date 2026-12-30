---
description: Verify guns/items/synergies data integrity after edits or before release
---

# Data Verification Pipeline

Run when `guns.json`, `items.json`, or `synergies.json` content changes, or
when a release depends on data correctness.

## 1. Structural integrity sweep

```bash
cd X:\Studio\Projects\GungeonMate\gungeon_mate
C:\src\flutter\bin\flutter.bat test test\data_integrity_test.dart
```

This checks parseability, references, duplicate/identity invariants, icons,
required fields, and rich-token references. It must pass before continuing.

## 2. Scope-specific evidence

The old `cache_wikigg/` validation pipeline and removed scripts no longer
exist. Do not reference them as if they can be run. Current ground truth is:

- `tools/gungeon_dump.json` for raw game-data comparison where applicable;
- the official wiki for hand-verification;
- `docs/SYNERGY_AUDIT_2026.md` for the last broad synergy audit;
- targeted harnesses in `test/` and `tool/`, especially DPS verification.

For small edits, compare the exact entities changed. For broad edits, write
or reuse a targeted Python/Dart check and preserve its output in the commit
message or handoff.

## 3. Re-run structural sweep after repairs

```bash
cd X:\Studio\Projects\GungeonMate\gungeon_mate
C:\src\flutter\bin\flutter.bat test test\data_integrity_test.dart
```

## 4. Report precisely

Report what was verified structurally, what was compared against ground
truth, and what remains manual/unknown. Do not claim wiki-verified data when
only the structural test was run.
