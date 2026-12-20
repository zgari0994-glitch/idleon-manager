---
name: construction_buildings
description: Construction Buildings: state, how it works, links, plan, today
---
# Construction Buildings

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistastic
- Toolbox: world-3/buildings (guide L96); world-3/construction (guide L102)
- AutoReview: Buildings
- Planner: model/buildings.py
- Creator rows: 97
- Findings: none
- Checklist: [[construction_buildings]]: only leveling worship towers. Should something else be first
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 6 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent   # owned duty for Tastic
goal: "Talent Library + Death Note + Trapper Drone first, shrines to 200 next (Griffy 2026-10/11)"
coverage: sourced
ladder:
  - {tier: 1, target: "Talent Book Library 132 -> 201 (checkout speed)", source: "Griffy", date: "2026-10-28"}
  - {tier: 2, target: "Death Note building while cheap; Trapper Drone 27 -> 50", source: "Griffy", date: "2026-11-07"}
  - {tier: 3, target: "Shrines to 200 (Undead 72, Clover 100, Crescent 102, Pantheon 100, Summereading 100); Voidinator 67 -> 240", source: "AutoReview", date: "2026-11-28"}
objective: {rung: 1, now: "Talent Book Library 132", target: "201", eta_days: null}
check: {cadence: daily, who: "Autistastic", look_at: "build queue, build rate 6.62T"}
buffs:
  - {source: "Shrine Collective Agreement (shrines keep XP when moved)", world: null, owned: null, now: null, next: null, owner: "Autistastic"}
triggers:
  - {when: "a building finishes", then: "queue the next from the ladder"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Keep Talent Book Library + Death Note + Trapper Drone in the build slots", stat: "library speed, multikill", gain_pct: null, unblocks: [library, death_note], source: "Griffy 2026-10-28 C2oiRVIpmq8 01:02:26", active_min: 5, wait_hr: null, cost: null, urgent: false}
# GAP: building costs/build time not in lookup; cog board optimization not covered; Poisonic towers salt-gated (Griffy)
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
# T259 queue 96 stages block. Stage tag per row = my read (no creator names building stages; AutoReview does not rate it here); rows from the approved GOAL ladder above
# Save 20261220T2226: Talent Book Library 201, Death Note 51 (its max), Trapper Drone 45, Voidinator 77, shrine buildings Undead/Clover/Crescent/Summereading/Primordial 210, Pantheon 230, Woodular 254, Isaccian 246, Crystal 268
# FLAGS for spec review (ladder not changed): r1 passed (Library 201); r2 Death Note done (51 = its max), Trapper Drone 45 of 50; r3 shrines passed (all 210+), Voidinator 77 of 240; objective stale (Library 132)
stages:
  - {stage: "Mid W6", label: "Talent Book Library 132 -> 201 (checkout speed)", note: "Ladder r1", source: "Griffy", date: "2026-10-28",
     drivers: [{name: "Talent Book Library level", data: "account.towers.data[name=Talent_Book_Library].level", target: 201}]}
  - {stage: "Late W6", label: "Death Note building while cheap; Trapper Drone 27 -> 50", note: "Ladder r2", source: "Griffy", date: "2026-11-07",
     drivers: [{name: "Death Note building level", data: "account.towers.data[name=Death_Note].level"}, {name: "Death Note building max", data: "account.towers.data[name=Death_Note].maxLevel"}, {name: "Trapper Drone level", data: "account.towers.data[name=Trapper_Drone].level", target: 50}]}
  - {stage: "Early W7", label: "Shrines to 200 (Undead 72, Clover 100, Crescent 102, Pantheon 100, Summereading 100); Voidinator 67 -> 240", note: "Ladder r3", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Undead Shrine building level", data: "account.towers.data[name=Undead_Shrine].level", target: 200}, {name: "Clover Shrine building level", data: "account.towers.data[name=Clover_Shrine].level", target: 200}, {name: "Crescent Shrine building level", data: "account.towers.data[name=Crescent_Shrine].level", target: 200}, {name: "Pantheon Shrine building level", data: "account.towers.data[name=Pantheon_Shrine].level", target: 200}, {name: "Summereading Shrine building level", data: "account.towers.data[name=Summereading_Shrine].level", target: 200}, {name: "Voidinator level", data: "account.towers.data[name=Voidinator].level", target: 240}]}
```
<!-- STAGES:END -->
