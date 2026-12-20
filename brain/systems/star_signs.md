---
name: star_signs
description: Star Signs: state, how it works, links, plan, today
---
# Star Signs

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistopher
- Toolbox: misc/constellations (guide L186)
- AutoReview: Star Signs
- Planner: model/maint.py
- Creator rows: 0
- Findings: none
- Open gaps: 15: Demon Genie card row says 'minimum 3 star' but shows 6 -> 7: what is it really (6 star is max?)
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 8 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Every star sign infinite (passive, no equipping); DONE 80/81, the last one is 'unreachable for now'"
coverage: sourced
ladder:
  - {tier: 1, target: "All reachable star signs infinite via shiny pets after the Rift unlock", source: "Griffy", date: "2026-10-16"}   # yxgmoZQ59mY 01:04:18
objective: {rung: 1, now: "80/81 infinite", target: "81 (Glimmer of Beyond unreachable)", eta_days: null}
check: {cadence: weekly, who: "Autistopher", look_at: "starSigns infinite count; only matters when a patch adds signs"}
buffs: []
triggers:
  - {when: "a new star sign becomes reachable (count of unlocked rises)", do: "add it as a shiny-pet target on Tacular's breeding card"}
stall: {pulls_no_progress: 999, eta_over_days: 999}   # complete: no stall flag
tasks: []
# Griffy 2026-07-29: equipping ordinary signs stops mattering once infinite. Nothing to do now.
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
# T253 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder + objective above, then guidance claims
# Save 20261220T1548: 80 of 81 signs infinite (account.starSigns isInfiniteStar), all 80 unlocked ones; #81 Glimmer of Beyond locked (cost 999); breeding shiny passive Infinite Star Signs = 78; rift 66
# Toolbox alert: Tachio missingStarSigns 2 (empty equip slots); Griffy 2026-07-29 _maMoJLg6YE 02:48:54: infinite signs work without equipping, so not a move
# FLAG for spec review (ladder not changed): r1 passed (80/80 reachable infinite); objective "80/81" still matches
stages:
  - {stage: "Late W6", label: "All reachable signs infinite (shiny pets)", note: "Ladder r1: shiny pets in Breeding give more Infinite Star Signs after the Rift unlock; done at 80/80", source: "Griffy 2026-10-16 yxgmoZQ59mY 01:04:18", date: "2026-10-16",
     drivers: [{name: "Seraph Cosmos (#80) infinite", data: "account.starSigns.79.isInfiniteStar", target: true}, {name: "Infinite Star Signs from shiny pets", data: "account.breeding.passivesTotals.+{_Infinite_Star_Signs"}]}
  - {stage: "True Max", label: "Glimmer of Beyond (#81)", note: "GOAL objective: 81st sign unreachable for now; trigger: when it unlocks, make it a shiny-pet target on Tacular's breeding card", source: "GOAL objective (Zack 2026-11-28)", date: "2026-11-28",
     drivers: [{name: "Glimmer of Beyond unlocked", data: "account.starSigns.80.unlocked", target: true}, {name: "Glimmer of Beyond infinite", data: "account.starSigns.80.isInfiniteStar", target: true}]}
```
<!-- STAGES:END -->
