---
name: achievements
description: Achievements: state, how it works, links, plan, today
---
# Achievements

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistopher
- Toolbox: task-board/achievements (guide L215)
- AutoReview: Achievements
- Planner: NONE (nothing checks this yet)
- Creator rows: 274
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 4 2026-11-27 (save 20261127T2212): not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Clear the open AutoReview achievements for respawn, divinity and shop bonuses"
coverage: partial
ladder:
  - {tier: 1, target: "W1 Two-Time Savior + W2 Two Desserts (5% respawn each)", source: "Toolbox", date: "2026-11-27"}
  - {tier: 2, target: "W5 Legendary Wormhole (+10% divinity pts)", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "W5 Sneaky Stealing + Perfect Trade Deal", source: "Toolbox", date: "2026-11-27"}
objective: {rung: 1, now: 0, target: 2, eta_days: null}
check: {cadence: weekly, who: "Autistopher", look_at: "AutoReview achievement list"}
buffs:
  - {source: "none (one-off unlocks)", world: 0, owned: null, now: null, next: null, owner: ""}
triggers:
  - {when: "Gaming Superbits unlocked", then: "achievements become major priority (Griffy 2026-10-16)"}
stall: {pulls_no_progress: 3, eta_over_days: 60}
tasks:
  - {kind: multiplier, do: "Do W1 Two-Time Savior and W2 Two Desserts", stat: "respawn", gain_pct: 5, unblocks: [], source: "Toolbox", active_min: null, wait_hr: null, cost: null, urgent: false}
# parser gives a flat 420 list; lookup shows no done/total count. Requirements per achievement not in data.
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
