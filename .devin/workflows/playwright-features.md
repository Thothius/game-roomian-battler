---
description: Web feature-flow checks — secondary end-to-end interactions in Flutter web
---

# Playwright Feature-Flow Checks

Use these as exploratory smoke flows, not as proof of Android behavior.
Adapt labels to the live UI before clicking; the app has evolved faster
than older workflow copies.

Useful flows:

1. start or continue a run through the current main-menu flow;
2. add a gun/item through browse/quick-add and verify it appears;
3. open a detail page and wiki reader if enabled;
4. adjust coolness/curse or another stat surface;
5. open settings and switch themes through the current picker/creator;
6. open Rat Gym beta and verify the fight/drill UI renders;
7. end or reset a run only in a disposable test state.

After each flow, check console errors and capture evidence. Do not test
multiplayer connection behavior in web Playwright: Nearby Connections is
Android-only. Do not test retired Surprise/emote/chat/ParadoxBar flows.
