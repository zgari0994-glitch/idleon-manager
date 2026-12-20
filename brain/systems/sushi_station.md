---
name: sushi_station
description: Sushi Station: state, how it works, links, plan, today
---
# Sushi Station

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles
- Toolbox: world-7/sushi-station (guide L172)
- AutoReview: Sushi Station
- Planner: model/w7minis.py
- Creator rows: 88
- Findings: none
- Open gaps: 16: What to do at Sushi Station: keep combining? method?
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 6 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent   # feeds Spelunking (triple spelunking POW bonus) + Bubba
goal: "Stop wasting capped fuel, then push tiers for the Bubba meat and Spelunking POW bonuses (Griffy 2026-04-01)"
coverage: sourced
ladder:
  - {tier: 1, target: "Fuel off cap: Fuel Capacity III 0 -> 1 (319M), then Fuel Capacity II/I, Fastburn I/II", source: "data + AutoReview", date: "2026-11-28"}
  - {tier: 2, target: "Bonus tiers: triple Bubba meat slices (Griffy's top pick), triple spelunking POW", source: "Griffy", date: "2026-04-01"}
  - {tier: 3, target: "Griffy high-tier strategy (tier 54, Perfectos) needs research level 52 (Heat of the East Wind)", source: "Griffy", date: "2026-04-01"}
now_path: "sushiStation.currency.bucks"
objective: {rung: 1, now: "fuel 546K/546K cap, bucks 4.22T, +393B/hr, 0 Perfectos", target: "Fuel Capacity III 1", eta_days: 0}
check: {cadence: daily, who: "Autisticles", look_at: "fuel vs cap, bucks vs cheapest upgrade"}
buffs:
  - {source: "Phosphorus atom (Sushi Bucks Generator) 0/50, 187K particles", world: 3, owned: true, now: 0, next: 1, owner: "Autistastic"}
triggers:
  - {when: "fuel at cap", then: "buy fuel capacity/fastburn"}
  - {when: "research level 52", then: "start Griffy's high-tier sushi strategy"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Buy Fuel Capacity III (319M), Sushi Tier Vision (1.07B), Shake N' Bake (1.31B), then Fuel Capacity II/I + Fastburn I/II: 4.22T covers all", stat: "fuel cap, bucks", gain_pct: null, unblocks: [], source: "AutoReview + data", active_min: 5, wait_hr: null, cost: "~300B", urgent: true}
# Research is under level 50 (next unlock at 50), so the tier-54 strategy is 2+ levels away (Totle)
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
# T257 queue 96 stages block. Stage tag per row = my read (no creator named stages; AutoReview rates Sushi Station inside W7, not as its own stage here); rows from the approved GOAL ladder above, then Pulse 10-21 upgrade picks
# Save 20261220T1548: fuel 28.2M / 28.2M cap (at cap again, 231M over cap), Fuel Capacity III 146; 30 of 64 sushi bonuses unlocked, 3.00x Spelunking POW (Live Octopus) on, 2.00x Bubba meat (Bubba Grand Salmon) locked; Research 55, Heat of the East Wind bought; 16 Perfectos; bucks 3.61e18, +1.43e17/hr
# FLAGS for spec review (ladder not changed): r1 passed (Fuel Capacity III 146, not 0) but fuel is capped again; r2 half passed (spelunking POW bonus on; Bubba meat bonus still locked, and the save says 2.00x, not triple); r3 passed (Research 55 >= 52, Heat of the East Wind bought); objective stale (cap 28.2M, bucks 3.61e18, 16 Perfectos)
stages:
  - {stage: "Mid W7", label: "Fuel off cap: Fuel Capacity III 0 -> 1, then Fuel Capacity II/I, Fastburn I/II", note: "Ladder r1", source: "data + AutoReview", date: "2026-11-28",
     drivers: [{name: "Fuel now", data: "account.sushiStation.fuel.current"}, {name: "Fuel cap", data: "account.sushiStation.fuel.cap"}, {name: "Fuel Capacity III level", data: "account.sushiStation.upgrades[name=Fuel Capacity III].level", target: 1}]}
  - {stage: "Late W7", label: "Bonus tiers: Bubba meat slices (Griffy's top pick), spelunking POW", note: "Ladder r2", source: "Griffy", date: "2026-04-01",
     drivers: [{name: "Bubba meat bonus unlocked", data: "account.sushiStation.rogBonuses.39.unlocked"}, {name: "Spelunking POW bonus unlocked", data: "account.sushiStation.rogBonuses.20.unlocked"}, {name: "Unique sushi made", data: "account.sushiStation.uniqueSushi"}]}
  - {stage: "Late W7", label: "Griffy high-tier strategy (tier 54, Perfectos), needs Research 52 (Heat of the East Wind)", note: "Ladder r3", source: "Griffy", date: "2026-04-01",
     drivers: [{name: "Research level", data: "account.research.researchLevel", target: 52}, {name: "Heat of the East Wind level", data: "account.sushiStation.upgrades[name=Heat of the East Wind].level"}]}
  - {stage: "Late W7", label: "Upgrade picks: Bottomless Shakers, Wholesale Pricing, 3rd then 2nd Degree Searing, shakers", note: "Pulse 10-21: late sushi is about sushi EXP; buy the shakers and never look back", source: "Pulse", date: "2026-10-21",
     drivers: [{name: "Bottomless Shakers level", data: "account.sushiStation.upgrades[name=Bottomless Shakers].level"}, {name: "Wholesale Pricing level", data: "account.sushiStation.upgrades[name=Wholesale Pricing].level"}, {name: "3rd Degree Searing level", data: "account.sushiStation.upgrades[name=3rd Degree Searing].level"}, {name: "2nd Degree Searing level", data: "account.sushiStation.upgrades[name=2nd Degree Searing].level"}, {name: "Saffron Shaker level", data: "account.sushiStation.upgrades[name=Saffron Shaker].level"}]}
```
<!-- STAGES:END -->
