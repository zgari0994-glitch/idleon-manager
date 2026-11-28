---
name: legend_talents
description: Legend Talents: state, how it works, links, plan, today
---
# Legend Talents

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles
- Toolbox: world-7/legend-talents (guide L165)
- AutoReview: Legend Talents
- Planner: model/w7minis.py
- Creator rows: 310
- Findings: none
- Open gaps: 27: Held until transcripts reviewed; Blue Ribbon was an AutoReview target, not Griffy-certified
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 4 2026-11-27 (save 20261127T2212): not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Spend legend points down the Pulse tier list (S/A first), skip D tier"
coverage: sourced
ladder:
  - {tier: 1, target: "Inevitable Builder 2 -> 3 (Pulse A)", source: "Pulse", date: "2026-09-25"}
  - {tier: 2, target: "Picasso Gaming 4 -> 5 (Pulse A)", source: "Pulse", date: "2026-09-25"}
  - {tier: 3, target: "Best Story Ever Told 0 -> 3 (Pulse A)", source: "Pulse", date: "2026-09-25"}
objective: {rung: 1, now: 2, target: 3, eta_days: null}
check: {cadence: weekly, who: "Autisticles", look_at: "legend points left to spend"}
buffs:
  - {source: "legend talent points", world: 7, owned: true, now: 58, next: null, owner: "Autisticles"}
triggers:
  - {when: "points left > 0", then: "next rung"}
  - {when: "Zack finishes transcript review", then: "re-decide hold"}
  - {when: "legend points come up or are spendable", then: "full pick list from everything (tiers, goal chain, blockers), Zack 2026-11-27"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Next point: Inevitable Builder 3/3 (Construction slot, 2.5x faster)", stat: "construction", gain_pct: null, unblocks: [], source: "Pulse", active_min: 1, wait_hr: null, cost: null, urgent: false}
# Superb Gallerium is Pulse D: skip. Parser reads owned 58, spent 68, left -10: doesn't add up (needs fix).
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
