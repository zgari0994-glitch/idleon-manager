---
name: library
description: Library: state, how it works, links, plan, today
---
# Library

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistopher
- Toolbox: GAP: no Toolbox page mapped
- AutoReview: Library
- Planner: NONE (nothing checks this yet)
- Creator rows: 150
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 5 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Max book level up (328 now) and every priority talent at max; work single-digit ranks first (Zack 2026-11-21)"
coverage: sourced
ladder:
  - {tier: 1, target: "Book the card's #1-9 ranked talents to 328 (e.g. Archlord Of The Pirates 223, Dank Ranks 213)", source: "AutoReview", date: "2026-11-28"}
  - {tier: 2, target: "1000 checkouts for Checkout Takeout: +5 max book Lv", source: "Griffy", date: "2026-07-19"}
  - {tier: 3, target: "Talent Library building up for checkout speed (1362 now)", source: "Griffy", date: "2026-10-28"}
now_path: "libraryTimes.bookCount"
objective: {rung: 1, now: "58 books, max Lv 328, min 153", target: null, eta_days: null}
check: {cadence: daily, who: "Autistopher", look_at: "book count, card's rank list"}
buffs:
  - {source: "checkout time 1362: Talent Library construction (Tastic)", world: 3, owned: true, now: null, next: null, owner: "Autistastic"}
triggers:
  - {when: "a ranked talent hits 328", then: "it drops off; next rank moves up"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Spend books on the top ranked talent (always show #1-55 rank)", stat: "talent Lv", gain_pct: null, unblocks: [], source: "AutoReview + Griffy 2026-10-04", active_min: 3, wait_hr: null, cost: null, urgent: false}
# Zack tracks checkouts toward 1000 himself (2026-11-27); the card ranks the next best max talent #1-55 each pull. GAP: no Toolbox page mapped, no planner
```
<!-- GOAL:END -->

## How it works (mechanics, multipliers, formulas; cite source)

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Creator rule of thumb (Griffy > Pulse = Nocturne; newest wins)

## Plan
- Now:
- Next:
- Stop point (bottleneck / slow burn):
- Waiting on:

## Today (written by the decision layer each pull)
