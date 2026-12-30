---
description: Bump version, update version history, build the release APK, and optionally copy it for distribution
---

# GungeonMate Release Build

Use this when the user asks for a release build. Do not push unless the user
explicitly asks. Paths are relative to `X:\Studio\Projects\GungeonMate`.

## 1. Pre-checks

1. Read `AGENT_STATUS.md` and declare file locks for release files.
2. Confirm the app repo surface is clean except for your release edits.
3. Run the quality gate:

```bash
cd X:\Studio\Projects\GungeonMate\gungeon_mate
C:\src\flutter\bin\flutter.bat analyze
C:\src\flutter\bin\flutter.bat test
```

Do not silently release with a failing or unknown gate.

## 2. Version lockstep

Choose semantic version `X.Y.Z+N` and update all of these in the same commit:

1. `gungeon_mate/pubspec.yaml` — `version: X.Y.Z+N`
2. `gungeon_mate/lib/utils/asset_paths.dart` — `kAppVersion = 'X.Y.Z'`
3. `gungeon_mate/VERSION_HISTORY.md` — prepend newest-first entry
4. `gungeon_mate/lib/screens/main_menu_screen.dart` — any literal version
   strings that still exist
5. any additional file required by `.windsurf/rules/release-checklist.md`

`version_lockstep_test` pins the primary contract. `VERSION_HISTORY.md` is
the changelog of record; `assets/data/changelog.json` is retired.

## 3. Verify the lockstep

```bash
cd X:\Studio\Projects\GungeonMate\gungeon_mate
C:\src\flutter\bin\flutter.bat test test\version_lockstep_test.dart
```

Then run as much of the relevant suite as the release risk justifies.

## 4. Build the split APK

```bash
cd X:\Studio\Projects\GungeonMate\gungeon_mate
C:\src\flutter\bin\flutter.bat build apk --release --split-per-abi
```

Builds can take several minutes. Poll rather than assuming a hang. Do not
kill `dart.exe` or `java.exe` unless you have verified the process is truly
stuck and no other agent is building.

## 5. Copy the tester artifact

Copy only the arm64 split unless the user asks otherwise:

```powershell
copy "gungeon_mate\build\app\outputs\flutter-apk\app-arm64-v8a-release.apk" "app-releases\gungeon-mate-vX.Y.Z.apk"
```

Expected size is roughly half the fat all-ABI APK. Do not distribute the fat
APK by accident.

## 6. Commit explicitly

From `X:\Studio\Projects\GungeonMate\gungeon_mate`:

```bash
git add pubspec.yaml lib/utils/asset_paths.dart VERSION_HISTORY.md lib/screens/main_menu_screen.dart
git commit -m "release: vX.Y.Z"
```

Include any additional intentionally edited release files by explicit path.
Do not stage foreign WIP.

## 7. Optional push / release publication

Only if the user explicitly asks:

```bash
git push origin master
git tag vX.Y.Z
git push origin vX.Y.Z
```

Confirm the command output rather than treating red stderr text as failure.
