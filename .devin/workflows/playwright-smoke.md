---
description: Quick web smoke test — build Flutter web, serve locally, verify the app loads without console errors
---

# Playwright Smoke Test

Secondary web smoke check. This does not replace Android validation.

## Steps

```bash
cd X:\Studio\Projects\GungeonMate\gungeon_mate
C:\src\flutter\bin\flutter.bat build web --release
cd build\web
python -m http.server 8099
```

Then, with browser/Playwright tooling:

1. open `http://localhost:8099`;
2. resize to about 390x844;
3. wait for the GungeonMate main menu or recognizable home content;
4. capture an accessibility snapshot and screenshot;
5. read browser console errors.

## Pass criteria

- page loads and shows app content;
- zero console errors;
- no blank canvas or missing-asset failure.

## Failure handling

- blank page: verify the web build completed and assets exist;
- console errors: copy exact messages into the handoff;
- canvas/a11y mismatch: use screenshots plus text search rather than DOM-only
  assumptions.
