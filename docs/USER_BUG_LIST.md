# User-Reported Bug List

> **Codeword: `bug list`** — say "bug list" and notes get appended here.
> This is the live open-bug tracker. Keep it small enough to scan.
> Resolved history through 2026-12-30 is archived at
> `archive/USER_BUG_LIST_resolved_2026-12-30.md`.
>
> IDs are never reused. Highest historical live-tracker ID: **U-062**.
> Next unused ID after this consolidation: **U-064**.

---

## Open

### U-063 — Rat Gym engine mismatched four extraction-backed rules

- **Reported/confirmed:** 2026-12-30 — documentation consolidation audit.
- **Severity:** Medium-high for a trainer: no crash, but several visible
  fight rules teach wrong outcomes or omit real phase-skip pressure.
- **Evidence:**
  1. `gungeon_mate/lib/services/ratbox/rat_ai.dart:866` still applies
     tail-whip damage 10; extraction says 20.
  2. `rat_ai.dart:488` returns the ammo box for
     `playerPunchDamage × 2` = 10; extraction says `ReturnDamage = 20`.
  3. `_resolveSuper` (`rat_ai.dart` around 560–576) special-cases only
     taunt and tail-whip instant KO; extraction requires Brass Knuckles
     3★ and Pirouette 3★ instant-KO rules too.
  4. `_healsUsedThisBar++` (`rat_ai.dart:773`) increments when a cheese
     heal starts; extraction caps **successful** heals, so interrupted
     attempts must not consume the cap.
- **Canonical truth:** `RAT_BOXING_EXTRACTED_RULES.md` §2, §3, §7, §8,
  and implementation conformance table §14.
- **Status:** FIXED 2026-12-30 in app `d21c457` — all four errata
  corrected (tail whip 20, box return flat 20, brass/pirouette 3★
  instant-KO, successful-only heal cap) with six regression pins in the
  U-063 test group including the 2★ brass boundary case; 83/83 ratbox
  suite green. Archive at next periodic cleanup.

---

## Carry-forward notes, not open bugs

- The narrow-viewport `quick_add_sheet` overflow seen once in a parallel
  full-suite run on 2026-12-23 is **not** carried as open: it passed
  standalone and on rerun. If it reproduces, log it with the next ID and
  exact viewport/test evidence.
- Rat dodge visual orientation is a validation task, not yet a bug:
  extraction proves the state-boolean predicates, while the engine follows
  the community/wiki visual mapping. Only log a bug if sprite-orientation
  validation disproves that mapping. See `RAT_BOXING_EXTRACTED_RULES.md` §5.
- Broad feature/task queues live in `../AGENT_STATUS.md`, not here. Theme
  coverage, home redesign, avatar variants, release/push decisions, and
  Rat Gym polish are tasks or decisions, not discrete confirmed bugs.

## Resolved

All U-001 through U-062 entries were already fixed, closed, or marked
won't-fix before consolidation. Their full evidence and fix SHAs are in
`archive/USER_BUG_LIST_resolved_2026-12-30.md`. Do not copy resolved rows
back into this file unless a regression is confirmed; regressions receive
the next unused ID.

## Tracker rules

1. Log confirmed bugs only; no speculation.
2. Use the next `U-###` ID and never reuse old IDs.
3. Include severity, evidence, file/line references, and repro or fix notes.
4. When fixed, mark the entry fixed with commit SHA/date, then archive it
   during the next periodic cleanup.
5. Do not maintain shadow bug lists in chat, memory, or feature specs.
