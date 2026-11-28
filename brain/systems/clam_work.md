---
name: clam_work
description: Clam Work: state, how it works, links, plan, today
---
# Clam Work

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles
- Toolbox: world-7/clam-work (guide L168)
- AutoReview: Clam Work
- Planner: model/w7minis.py
- Creator rows: 34
- Findings: none
- Open gaps: 8: What is this character working toward for the account goal | 20: How to push Clam Work (likely active) | 24: Siege Breaker forge AFK: which map (Zack guesses Green Mushrooms) + how it works
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 7 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder   # pearls -> Clam Work upgrades; Scurge points -> Reckoning
goal: "Active Clam Work on a Royal Guardian; pearls into Pollen Faction-style pearl gain, Scurge points mostly into Reckoning"
coverage: partial
ladder:
  - {tier: 1, target: "Buy affordable pearl upgrades (Multi-Scalping 331K, Frugality 374K)", source: "my read (costs from parser)", date: "2026-11-28"}
  - {tier: 2, target: "Scurge: lion's share into Reckoning, few in Pearl Infection, Self Affliction as high as still one-shots", source: "Pulse", date: "2026-10-16"}
  - {tier: 3, target: "Worker class toward 12 (promotion 10M pearls, 12.5%)", source: "Pulse", date: "2026-10-19"}
now_path: "clamWork.ownedPearls"
objective: {rung: 1, now: "445K pearls, worker class 2, Scurge Lv1 (0 points)", target: "Multi-Scalping Lv23", eta_days: null}
check: {cadence: daily, who: "Autisticles", look_at: "clamWork pearls vs next upgrade costs"}
buffs: []
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Buy Multi-Scalping Lv23 (331K pearls) now", stat: "multikill", gain_pct: null, unblocks: [], source: "parser cost, my read", active_min: 1, wait_hr: null, cost: "331K pearls", urgent: false}
  - {kind: routine, do: "Active Clam Work on a Royal Guardian (late game)", stat: "pearls", gain_pct: null, unblocks: [], source: "Pulse 2026-10-19 DiimMepKdIs 00:15:26", active_min: 30, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Print the Clam Work resource on an early worker class before running (bigger print)", stat: "greenstack", gain_pct: null, unblocks: [greenstacks], source: "Pulse 2026-10-31 6JgdYbiEKus 00:05:07", active_min: null, wait_hr: null, cost: null, urgent: false}
# Pollen Faction (Pulse's top pearl upgrade) not found by that name in the parser. Locked upgrade unlock conditions not in parser. Owner Ticles (W7 minis) vs Pulse "use a Royal Guardian": Zack's call.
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
