---
name: slab
description: Slab: state, how it works, links, plan, today
---
# Slab

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistabish
- Toolbox: world-5/slab (guide L125)
- AutoReview: Slab
- Planner: model/slab.py
- Creator rows: 95
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 6 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Easy missing Slab items to the next 100 (1,600): Slabo bonuses + Jade Coin Magnetism scale per item"
coverage: sourced
ladder:
  - {tier: 1, target: "1,600 items (Slabo bonuses per 100)", source: "Griffy", date: "2026-09-21"}
  - {tier: 2, target: "Easy grabs: new fish, cheap catching tool, marbles, Bone Meal, Icebreaker", source: "Griffy", date: "2026-10-28"}
  - {tier: 3, target: "Quest items: Walupiggy Treasure Hunts 1-4, Royal Worm, Whattso, Worldo", source: "AutoReview", date: "2026-11-28"}
now_path: "looty.lootedItems"
objective: {rung: 1, now: "1,560 / 1,938 (357 missing)", target: "1,600", eta_days: null}
check: {cadence: weekly, who: "Autistabish", look_at: "looted count"}
buffs: []
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Grab 40 easy Slab items (fish, catching tool, marbles, Bone Meal, Icebreaker)", stat: "slab items", gain_pct: null, unblocks: [sailing, sneaking], source: "Griffy 2026-04-23 kD7KZ5zX6Ss 00:47:59", active_min: 20, wait_hr: null, cost: null, urgent: false}
# GAP: no "cheapest missing items" list in lookup (only AutoReview quest items)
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
