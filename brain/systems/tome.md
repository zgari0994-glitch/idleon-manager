---
name: tome
description: Tome: state, how it works, links, plan, today
---
# Tome

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: unassigned in jobs.yaml
- Toolbox: world-4/tome (guide L114)
- AutoReview: none (AutoReview does not rate it)
- Planner: model/tome.py
- Creator rows: 114
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 6 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent   # score aggregate, rises as other systems rise
goal: "Tome is a byproduct: close the biggest point gaps only when the owning system is already being worked (Griffy 2026-04-23: don't chase Tome rank)"
coverage: sourced
ladder:
  - {tier: 1, target: "No Tome-only pushes; rank follows account progress", source: "Griffy", date: "2026-04-23"}
  - {tier: 2, target: "Gaming is the main live score driver while others near caps", source: "Griffy", date: "2026-07-29"}
  - {tier: 3, target: "Biggest gaps: Total Bubble LV 310/1750, Lumi Menagerie Rank 144/1200, Arcade Gold Ball shop 155/1200, Menagerie boosts 139/1088, Resource Grade 0/870", source: "data", date: "2026-11-28"}
now_path: "tome.totalPoints"
objective: {rung: 1, now: "36,230 / 65,900 points", target: null, eta_days: null}
check: {cadence: weekly, who: "Zack (weekly review, no owner, Zack 2026-11-28)", look_at: "total points + top 5 gaps"}
buffs: []
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: qol, do: "None standalone. When working Bubbles/Menagerie/Arcade, note the Tome gain", stat: "tome points", gain_pct: null, unblocks: [], source: "Griffy 2026-04-23 kD7KZ5zX6Ss 00:42:49", active_min: null, wait_hr: null, cost: null, urgent: false}
# Resource Grade 0/870 = Royal Guardian resource grades (W7), rises with Royal Guardian work, not a Tome task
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
