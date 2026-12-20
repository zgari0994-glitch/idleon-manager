---
name: lab_jewels
description: Lab Jewels: state, how it works, links, plan, today
---
# Lab Jewels

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistocat
- Toolbox: world-4/laboratory (guide L112)
- AutoReview: none (AutoReview does not rate it)
- Planner: model/lab.py
- Creator rows: 623
- Findings: none
- Checklist: [[lab_chips]] / [[lab_jewels]] / [[lab_mainframe]]: what's missing, how to get there, blockers
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "All 24 jewels (21/24 now); North Winds + Eternal Energy boost the whole lab"
coverage: partial   # audit 2026-11-28: r2 Pulse Pure Opal Rhombol worth the farm; r1 my_read
ladder:
  - {tier: 1, target: "North Winds Jewel + Eternal Energy Jewel: 1000 Dark Lantern, 10M Sticky Bun, 10K Bamboo Forest spice each", source: "Toolbox", date: "2026-11-27"}
  - {tier: 2, target: "Pure Opal Rhombol (boosts Depot Studies PhD): 5000 Tottoise, 100M Bill Jack Pep, 10K Lullaby Airway spice", source: "Toolbox", date: "2026-11-27"}
objective: {rung: 1, now: "21/24", target: "23/24", eta_days: null}
check: {cadence: weekly, who: "Autistocat", look_at: "Dark Lantern, Sticky Bun and Bamboo Forest counts vs cost"}
buffs:
  - {source: "jewel spinner (Griffy: Sapphire Rhombol cost him 30 Golden Plops)", world: 4, owned: null, now: null, next: null, owner: "lab owner"}
triggers:
  - {when: "North Winds or Eternal Energy bought", then: "re-check which lab bonuses turn on (9 of 18 off now)"}
  - {when: "Pure Opal Rhombol bought", then: "Depot Studies PhD bonus becomes worth wiring"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Stock Sticky Bun (meal) + Bamboo Forest spice + Dark Lantern for the 2 lab-wide jewels", stat: "lab range", gain_pct: null, unblocks: ["lab_bonuses"], source: "Toolbox", active_min: null, wait_hr: null, cost: "2x (1000 / 10M / 10K)", urgent: false}
# GAP: no creator ranking of North Winds vs Eternal Energy vs Pure Opal; my read: lab-wide ones first
# audit 2026-11-28: r1 North Winds + Eternal Energy jewels: no creator claim found in tags; my read (Toolbox cost list).
# audit 2026-11-28: r2 Pure Opal Rhombol: Pulse 2026-10-28 PWk2JH4H7MU 00:07:12 (fantastic, hard to get, well worth the farm).
# GAP: no creator claim on North Winds / Eternal Energy jewel priority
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
# T254 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: 22 of 24 jewels acquired; North Winds Jewel acquired; Eternal Energy Jewel and Pure Opal Rhombol not acquired
# Material counts (Dark Lantern, Sticky Bun, Bamboo Forest spice, Tottoise, Bill Jack Pep, Lullaby Airway spice) have no single D.get path, so no drivers for them
# r1 priority is my read (no creator claim on North Winds / Eternal Energy, per GOAL audit); r2: Pure Opal Rhombol fantastic, well worth the farm (Pulse 2026-10-28)
# FLAGS for spec review (ladder not changed): r1 half passed (North Winds acquired, Eternal Energy not); objective stale (22/24, not 21/24)
stages:
  - {stage: "Early W7", label: "North Winds Jewel + Eternal Energy Jewel (lab-wide)", note: "Ladder r1; 1000 Dark Lantern, 10M Sticky Bun, 10K Bamboo Forest spice each", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "North Winds Jewel acquired", data: "account.lab.jewels.22.acquired", target: true}, {name: "Eternal Energy Jewel acquired", data: "account.lab.jewels.23.acquired", target: true}]}
  - {stage: "Mid W7", label: "Pure Opal Rhombol (boosts Depot Studies PhD)", note: "Ladder r2; 5000 Tottoise, 100M Bill Jack Pep, 10K Lullaby Airway spice", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Pure Opal Rhombol acquired", data: "account.lab.jewels.20.acquired", target: true}]}
```
<!-- STAGES:END -->
