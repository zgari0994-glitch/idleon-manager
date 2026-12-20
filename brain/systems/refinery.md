---
name: refinery
description: Refinery: state, how it works, links, plan, today
---
# Refinery

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistastic
- Toolbox: world-3/refinery (guide L93)
- AutoReview: Refinery
- Planner: model/refinery.py
- Creator rows: 202
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 5 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Rank salts toward the next locked salt (7/9 unlocked) without starving gear crafts (Griffy 2026-10-04)"
coverage: sourced
ladder:
  - {tier: 1, target: "Fix AutoReview deficits: Red 39 (-164/cycle), Orange 29 (-236), Green 20 (-29), Purple 17 (-33)", source: "AutoReview", date: "2026-11-28"}
  - {tier: 2, target: "Purple auto-refine off to rank toward the next salt; Red + Green auto off", source: "Griffy", date: "2026-10-04"}
  - {tier: 3, target: "Salt 8 then 9 unlocked (void-tier gear)", source: "Griffy", date: "2026-10-04"}
objective: {rung: 1, now: "4 salts in deficit, 7/9 unlocked", target: "0 deficits", eta_days: null}
check: {cadence: daily, who: "Autistastic", look_at: "auto-refine toggles, salt balance vs next rank cost"}
buffs:
  - {source: "Connected lab bonus triples refinery (Griffy 2026-10-16); Doot Omniphau AFK progress", world: 3, owned: null, now: null, next: null, owner: "Autistocat (lab)"}
triggers:
  - {when: "a salt goes to excess", then: "rank it up or let it feed the next tier"}
  - {when: "gear craft needs salts", then: "hold refining that salt until crafted"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Set auto-refine: Red off, Green off, Purple off; cover the Orange deficit first (largest)", stat: "salts", gain_pct: null, unblocks: ["armor_sets"], source: "Griffy 2026-10-04 N5yJ4-tZLbY 19:26", active_min: 2, wait_hr: null, cost: null, urgent: false}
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

<!-- STAGES:START -->
```yaml
# T252 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: 7 of 9 salts unlocked; ranks Redox 56, Explosive 40, Spontaneity 35, Dioxide 22, Purple 19, Nullo 16, Crosslink 5; every auto-refine at 0%
# FLAGS for spec review (ladder not changed): r1 deficits gone (runner refinery.json on 20261220T1548: 0 deficits, every unlocked salt "hold"); r1 rank numbers stale (Red 39 / Orange 29 / Green 20 / Purple 17 now 56 / 40 / 22 / 19); objective line stale
# Salt colours by index = my read (Redox red, Explosive orange, Dioxide green, Purple purple)
stages:
  - {stage: "Mid W7", label: "Clear salt deficits", note: "Ladder r1: AutoReview deficits on Red, Orange, Green, Purple; ranks read live, deficits come from the runner refinery result", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Redox rank", data: "account.refinery.salts.0.rank"}, {name: "Explosive rank", data: "account.refinery.salts.1.rank"}, {name: "Dioxide rank", data: "account.refinery.salts.3.rank"}, {name: "Purple rank", data: "account.refinery.salts.4.rank"}]}
  - {stage: "Late W7", label: "Auto-refine off: Red, Green, Purple", note: "Ladder r2: red and green auto-refine always off; purple off to rank toward the next salt", source: "Griffy 2026-10-04 N5yJ4-tZLbY 00:19:26", date: "2026-10-04",
     drivers: [{name: "Redox auto-refine %", data: "account.refinery.salts.0.autoRefinePercentage", target: 0}, {name: "Dioxide auto-refine %", data: "account.refinery.salts.3.autoRefinePercentage", target: 0}, {name: "Purple auto-refine %", data: "account.refinery.salts.4.autoRefinePercentage", target: 0}]}
  - {stage: "True Max", label: "Salt 8 then 9", note: "Ladder r3: push toward void salts as gear approaches void and troll tiers", source: "Griffy 2026-10-04 N5yJ4-tZLbY 00:17:53", date: "2026-10-04",
     drivers: [{name: "Propagated Salt (8) unlocked", data: "account.refinery.salts.7.unlocked", target: true}, {name: "Anionic Salt (9) unlocked", data: "account.refinery.salts.8.unlocked", target: true}, {name: "Crosslink rank (salt 7)", data: "account.refinery.salts.6.rank"}]}
```
<!-- STAGES:END -->
