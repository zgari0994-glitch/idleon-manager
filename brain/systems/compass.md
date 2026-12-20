---
name: compass
description: Compass: state, how it works, links, plan, today
---
# Compass

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistacular
- Toolbox: class-specific/compass (guide L195)
- AutoReview: Compass
- Planner: model/compass.py
- Creator rows: 125
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 5 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: blocker   # masterclass duty, #3 account need
goal: "Dust gains first, then damage + accuracy to reach Walking Sticks (Griffy 2026-11-07)"
coverage: sourced
ladder:
  - {tier: 1, target: "Dust-gain upgrades before progressing (Elemental path 15/24)", source: "Griffy", date: "2026-11-07"}
  - {tier: 2, target: "Damage + accuracy to reach Walking Sticks; defer the 62K-cost upgrade", source: "Griffy", date: "2026-11-07"}
  - {tier: 3, target: "Moons -> another Exalted Stamp buy for the Crystalline Stamp", source: "Griffy", date: "2026-11-07"}
objective: {rung: 1, now: "Elemental 15/24, Medallion Drops 67, Ring Drops II 70", target: "Elemental 20", eta_days: null}
check: {cadence: daily, who: "Autistacular", look_at: "dust balances vs cheapest dust upgrade, medallions found"}
buffs:
  - {source: "Medallion Drops 67, Medallion Magnate 3, The Luck Factor 4/25", world: 7, owned: true, now: null, next: null, owner: "Autistacular"}
triggers:
  - {when: "Compass needed", then: "Tacular AFKs for Aethermoons (Zack 2026-11-27)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Short daytime Tempest session: spend dust on dust-gain first, then Tempest damage/accuracy", stat: "dust", gain_pct: null, unblocks: [], source: "Griffy 2026-11-07 __0_dvPFI_E 37:01", active_min: 15, wait_hr: null, cost: null, urgent: false}
# GAP: dust type per upgrade + locked unlock conditions not in parser
```
<!-- GOAL:END -->

<!-- STAGES:START -->
```yaml
# T245 queue 96 stages block. Stage tag per row = my read (Griffy named no AutoReview stage); rows from the approved GOAL ladder above
stages:
  - {stage: "Mid W6", label: "Dust first", note: "Buy dust-gain upgrades before pushing further (Elemental path to 24)", source: "Griffy", date: "2026-11-07",
     drivers: [{name: "Compass levels bought", data: "account.compass.totalUpgradeLevels"}, {name: "Dust collected all time", data: "account.compass.totalDustsCollected"}]}
  - {stage: "Late W6", label: "Damage + accuracy", note: "Push damage and accuracy to reach Walking Sticks; hold the 62K-cost upgrade", source: "Griffy", date: "2026-11-07",
     drivers: [{name: "Abominations killed", data: "account.compass.totalKilledAbominations"}, {name: "Medallions found", data: "account.compass.totalAcquiredMedallions"}]}
  - {stage: "Early W7", label: "Moons -> Exalted Stamp", note: "Moons feed another Exalted Stamp buy for the Crystalline Stamp", source: "Griffy", date: "2026-11-07",
     drivers: [{name: "Exalted Stamps used", data: "account.compass.usedExaltedStamps"}, {name: "Exalted Stamps left", data: "account.compass.remainingExaltedStamps"}]}
```
<!-- STAGES:END -->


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
