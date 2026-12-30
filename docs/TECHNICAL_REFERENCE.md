# GungeonMate — Technical Reference

Canonical technical facts for agents. Read after `AGENT_STATUS.md` and
`AGENTS.md`. This file is current-state reference, not a task queue.
Timestamped claims are facts only for their timestamp.

Last consolidated: **2026-12-30** during the documentation rebuild.
App version at consolidation: **4.1.0+172**.

---

## 1. Repositories and remotes

| Repo | Path | Remote | Tracks |
|---|---|---|---|
| root | `X:\Studio\Projects\GungeonMate` | `https://github.com/Thothius/game-roomian-battler.git` | coordination, docs, workflows |
| app | `X:\Studio\Projects\GungeonMate\gungeon_mate` | `https://github.com/Thothius/GungeonMate.git` | Flutter app code, assets, tests |

`gungeon_mate/` is gitignored by the root repo. The repos are independent;
many cross-cutting tasks need one explicit-path commit in each.

GitHub CLI is authenticated as `Thothius` and HTTPS remotes are expected.
If credentials are missing, use:

```powershell
& 'C:\Program Files\GitHub CLI\gh.exe' auth setup-git
```

Do not switch remotes to SSH. Do not push unless the user explicitly asks.
Red stderr text from git is often normal progress; judge by output and exit
code.

---

## 2. Toolchain and build commands

### Canonical Flutter

Use the full path everywhere:

```bash
C:\src\flutter\bin\flutter.bat
```

Verified toolchain facts from the v3.9/v4-era environment:

| Component | Current fact |
|---|---|
| Flutter | 3.47.9 stable |
| Dart | 3.13.7 |
| Flutter SDK location | `C:\src\flutter` junction to `X:\dev-cache\flutter` |
| Gradle cache | user `.gradle` junction to `X:\dev-cache\gradle` |
| Pub cache | user pub-cache junction to `X:\dev-cache\pub-cache` |
| Android SDK | user SDK junction to `X:\dev-cache\android-sdk` |
| Android toolchain | Gradle 9.8.0 wrapper, AGP 9.1.0, Kotlin 2.3.20, compileSdk 37, NDK 28.2 |
| Java for Gradle | Android Studio JBR / Java 21 via `JAVA_HOME`; system Java 1.8 is wrong |

Important junction note: if `X:\dev-cache` is wiped, Flutter, Gradle, pub
cache, and Android SDK all break together. Recovery notes are in §8.

### Essential commands

```bash
cd X:\Studio\Projects\GungeonMate\gungeon_mate
C:\src\flutter\bin\flutter.bat analyze
C:\src\flutter\bin\flutter.bat test
C:\src\flutter\bin\flutter.bat test test\data_integrity_test.dart
C:\src\flutter\bin\flutter.bat test test\version_lockstep_test.dart
C:\src\flutter\bin\flutter.bat build apk --release --split-per-abi
C:\src\flutter\bin\flutter.bat build windows
```

Analyzer/test counts change constantly. Do not copy old counts forward as
current truth; record new counts with a timestamp when you run them.

---

## 3. Release and changelog lockstep

`VERSION_HISTORY.md` is the changelog of record. `changelog.json` is retired.

Every version bump must update in one commit:

1. `pubspec.yaml` — `version: X.Y.Z+N`
2. `lib/utils/asset_paths.dart` — `kAppVersion`
3. `VERSION_HISTORY.md` — prepend newest-first entry
4. `lib/screens/main_menu_screen.dart` — any remaining literal versions
5. anything else required by `.windsurf/rules/release-checklist.md`

Build releases with `--split-per-abi`; testers normally receive only
`app-arm64-v8a-release.apk`, copied to `app-releases/gungeon-mate-vX.Y.Z.apk`.
The fat all-ABI APK is much larger and should not be distributed accidentally.
Use `.devin/workflows/release-build.md` for the full procedure.

---

## 4. Current app architecture

### Startup and state shell

- `lib/main.dart` hydrates theme, visual prefs, color favorites, custom
  themes, home customization, and MP store cleanup in parallel before UI.
- It registers the MP foreground service, sets the app version used in MP
  diagnostics, configures the wiki reader cache directory, and flushes
  debounced run/theme saves when the app backgrounds.
- `RunProvider` is the central `ChangeNotifier`; `MpSession` is provided
  through a proxy because it depends on the live `RunProvider`.
- `lib/providers/run_provider.dart` is now about 1.4k lines, with related
  persistence/synergy/tracker logic split into provider-side files/mixins.
  It still owns master game data, `RunState`, player inventories, special
  trackers, autosave, and run mutations.

### Screens currently present

Primary screens include: home/main menu, active run, browse, Ammonomicon,
item/synergy/gungeoneer detail, cool/curse, damage breakdown, effects
summary, character select, MP connect/lobby, settings, shrine picker,
stats, Theme Creator, wiki reader, asset viewer, and Rat Gym.

Retired product surfaces that must not be documented or tested as current:
Experience Studio, Surprise gifts/sheets/overlays, chat, emote UI, MP
Summary, ParadoxBar, old run display modes, and the static `design-lab`.

### Theme and customization

- Theme code is split under `lib/services/theme/` and included as parts of
  `lib/services/app_theme.dart`.
- Theme System Reborn is partially landed. `kVisibleThemes` currently exposes
  Brass Oath, Toxic Vespers, Cold Chamber, Neon Hymn, Void Litany, and
  custom. Field Manual exists in the enum but is hidden until light-surface
  coverage is safe.
- The 53 retired legacy enum values still exist for persistence compatibility,
  but are retired from the picker. The enum has 60 entries total: 53 retired
  legacy modes, custom, and THE SIX. `kThemeMigration` maps persisted legacy modes
  to the nearest visible theme at load.
- Twelve premade custom color schemas exist for the Theme Creator fork.
- The bundled font roster is deliberately finite. Theme Reborn compositions
  must use bundled fonts unless the user approves expanding the roster.
- `ThemeCreatorScreen` is the live customization surface. `ThemeEditEngine`
  handles fork/edit/persistence behavior; `ThemeMockRun` is the live mock
  preview harness.
- `theme_overlay.dart` renders the global visual stack: wallpaper/background,
  particles, ambient scenes/shaders, glow, grain, liquid effects, and tap
  effects according to `VisualPrefs` and theme curation.

### Multiplayer

- MP is Android-only because Nearby Connections has no desktop/web backend.
- Transport/service id: `com.saare.gungeon_mate.mp.v2` in
  `lib/services/mp/mp_link.dart`.
- Architecture:
  - `lib/services/mp_session.dart` — UI-facing facade/lifecycle coordinator
  - `lib/services/mp/mp_link.dart` — Nearby transport, advertising/discovery, heartbeat
  - `lib/services/mp/mp_sync.dart` — wire routing, hello/snapshots/gifts/shared state
  - `lib/services/mp/mp_recovery.dart` — reconnect and app-kill restore
  - `lib/services/mp/mp_store.dart` — persisted session/run recovery state
  - `lib/services/mp/mp_foreground_service.dart` — keeps the process alive during MP
  - `lib/services/session/mp_handlers.dart` — session-facing handler mixin/part
  - `lib/models/multiplayer_messages.dart` — sealed wire messages
- Paradox is a character pick with blank-start inventory, not a separate
  protocol/mode.
- There is no host migration. If the host leaves, the session ends.
- Session tokens are injector hygiene, not authentication. Nearby traffic
  is plaintext; physical proximity plus explicit accept is the real gate.
- Disconnect UX now has a roughly 10-second grace window before modal or
  banner surfacing, so brief transport/isolate blips can self-heal silently.
  Persistent banner copy escalates at long elapsed times and exposes an
  explicit LEAVE MP action.
- MP social/chat/surprise systems are retired. Do not reintroduce them from
  archived docs without a new user decision.

### Rat Gym / rat boxing

- Rat Gym is a committed beta/prototype feature. Its main-menu entry is
  currently debug-gated until the on-device demo validates feel.
- Core files: `lib/screens/rat_boxing_screen.dart`,
  `lib/widgets/ratbox/arena.dart`, `lib/widgets/ratbox/controls.dart`,
  `lib/widgets/ratbox/hud.dart`, `lib/services/ratbox/rat_ai.dart`,
  `lib/services/ratbox/rat_timing.dart`, and
  `lib/services/ratbox/rat_sprite_library.dart`.
- Mechanics truth comes from `docs/RAT_BOXING_EXTRACTED_RULES.md`, not wiki
  estimates. The committed engine includes exact defense timings, hitstun,
  punch cadence/input buffering, chain sustain, block/counter tension,
  exhaust behavior, weighted stochastic full-fight AI, reactive guard, and
  seeded simulation tests.
- Extracted EtG assets live only under gitignored local folders such as
  `etg-extract/` and the user-deliverable `ratbox-demo/`; copyrighted
  extracted sprites/data must not be bundled into app assets or committed.
  Runtime use must load locally supplied/extracted material, never ship it.
- The manifest-driven sprite runtime renderer is committed. The demo package
  under `ratbox-demo/` pairs a debug APK with sideload instructions for the
  external `ratbox_bundle`; without that bundle the shape fallback renderer
  still runs.

### Wiki reader

- `lib/screens/wiki_reader_screen.dart` plus
  `lib/services/wiki_reader_service.dart` provide an in-app themed wiki.gg
  reading surface.
- The service uses wiki parse output, disk-caches pages in the application
  cache directory, and keeps external-browser escape hatches where needed.
- Web Playwright cannot validate Android-only MP, but it can smoke-test
  ordinary screens including the wiki shell.

---

## 5. Data architecture and verification

All core game data ships offline in `assets/data/*.json`: guns, items,
synergies, shrines, bosses, enemies, objects, pickups, NPCs, gungeoneers,
chapters, game modes, and synergy metadata.

When editing `guns.json`, `items.json`, or `synergies.json`:

1. establish the scope and baseline;
2. run `test/data_integrity_test.dart` after editing;
3. use `tools/gungeon_dump.json`, the official wiki, or targeted harnesses
   for truth comparison;
4. do not cite removed `cache_wikigg` validation scripts as runnable.

Useful references: `docs/SYNERGY_AUDIT_2026.md`,
`docs/DPS_TRUTH_REFERENCE.md`, `gungeon_mate/tool/verify_dps.py`, and
`gungeon_mate/test/dps_accuracy_pinning_test.dart`.

Root `tools/` contains reference snapshots plus historical extraction/merge
scripts. Treat merge/probe scripts as one-off archaeology until you have read
them; current repeatable DPS verification lives in `gungeon_mate/tool/`.
See `tools/README.md` before running anything there.

---

## 6. Testing and verification expectations

- Logic/runtime work: analyzer plus targeted tests, and full tests when the
  risk justifies it.
- Data work: data integrity test plus explicit ground-truth evidence.
- UI work: widget tests where practical, text-scale/overflow checks for
  dense surfaces, and Android device/emulator evidence for feel or touch.
- MP work: unit/widget tests with fake transport for protocol logic; real
  two-device validation for radio/reconnect claims.
- Rat boxing: seeded engine/rulebook tests, simulation tests, widget tests,
  and device feel validation before calling the fight faithful.
- Docs-only work: stale-reference scan, referenced-path checks,
  `git diff --check`, and board-table sanity.

Report exactly what was run. Never convert an old green count into a claim
about the current tree.

---

## 7. PowerShell and shell hazards

- PowerShell does not support bash heredocs. This shell environment often
  does run bash, but do not assume; verify with a small command.
- PowerShell uses `;` rather than `&&` to chain commands.
- PowerShell eats `$` in inline replacement strings. Write scripts to files
  or use Python with explicit UTF-8.
- PowerShell file writes can introduce BOM/mojibake. Validate UTF-8 after
  bulk documentation edits.
- `git push`/progress output often goes to stderr; red text alone is not
  failure.
- Long Flutter builds should be polled. Do not kill `dart.exe`/`java.exe`
  unless you have proven a build is stuck and no other agent is building.

---

## 8. Environment recovery notes

The development cache layout is deliberate:

- `C:\src\flutter` → `X:\dev-cache\flutter`
- user `.gradle` → `X:\dev-cache\gradle`
- user Pub cache → `X:\dev-cache\pub-cache`
- user Android SDK → `X:\dev-cache\android-sdk`

If the cache drive is wiped:

1. Re-extract Flutter stable using Python `zipfile`; Git-Bash `bsdtar` has
   failed on the Flutter zip before.
2. Recreate the junctions above.
3. Use sdkmanager for platform-tools, platforms 34–37.0, build-tools 36/37,
   and `ndk;28.2.13676358`.
4. sdkmanager license prompts may ignore piped echo; redirect stdin from a
   file containing many `y` lines.
5. Recreate the `platforms\android-37` junction to `android-37.0` because
   AGP looks for the former while sdkmanager installs the latter.
6. Set `JAVA_HOME` to the Android Studio JBR before Gradle builds.

---

## 9. Dependencies worth knowing

From `pubspec.yaml` at consolidation:

- `provider` — state management
- `shared_preferences` — local persistence
- `nearby_connections` — Android MP transport
- `permission_handler` — runtime permissions
- `flutter_foreground_task` — persistent MP foreground service
- `url_launcher` — external links
- `flutter_animate` — declarative animation
- `sensors_plus` — tilt/physics input
- `video_player`, `video_player_media_kit`, Windows media-kit libs — video
  wallpapers on mobile/desktop
- `wakelock_plus` — scoped screen-on behavior
- `share_plus` — shareable run summary
- `path_provider` — cache/storage paths
- `webview_flutter` — wiki reader shell

Do not add dependencies when an existing package or stdlib solution exists.
Prefer versions published at least a week; avoid floating/latest ranges.

---

## 10. Platform quirks

| Platform | Fact |
|---|---|
| Android | Primary target and only supported MP transport platform. |
| Windows/Linux | App can build; video uses media_kit backend. MP is unsupported. |
| Web | Useful only for secondary smoke/visual checks. Nearby Connections is unavailable and may throw missing-plugin errors. |
| All | Text scale, reduced motion, disposal, and `context.mounted` are product requirements, not optional polish. |
