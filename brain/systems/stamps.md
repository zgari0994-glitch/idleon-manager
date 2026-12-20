---
name: stamps
description: Stamps: state, how it works, links, plan, today
---
# Stamps

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistopher
- Toolbox: world-1/stamps (guide L72)
- AutoReview: Stamps
- Planner: model/stamps.py
- Creator rows: 490
- Findings: none
- Checklist: [[stamps]]: which tab + which stamp; check the materials aren't needed elsewhere (souls for construction got bricked once)
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder            # Ladle stamp feeds cooking; my read on POW link
goal: "Total stamp levels 9,919 -> 11,000 -> 13,000 without spending reserved materials"
coverage: partial   # audit 2026-11-28: r1 Griffy Multitool strongest; r2-r3 stamp totals = my_read benchmarks; r4 already Griffy
ladder:
  - {tier: 1, target: "Ladle 160 -> 180, Multitool 180 -> 210", source: "Toolbox", date: "2026-11-27"}
  - {tier: 2, target: "Total stamp levels 11,000", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "Total stamp levels 13,000", source: "Toolbox", date: "2026-11-27"}
  - {tier: 4, target: "Crystalline Stamp exalted", source: "Griffy", date: "2026-10-28"}
now_path: "stamps.*[*].level|sum"
objective: {rung: 2, now: 9919, target: 11000, eta_days: null}
check: {cadence: daily, who: "Autistopher", look_at: "next stamp buy vs reserves.yaml (souls got bricked once)"}
buffs:
  - {source: "Prisma/exalted stamp talent, S tier (Pulse 2026-09-25)", world: 6, owned: null, now: null, next: null, owner: "Autistopher"}
triggers:
  - {when: "Ladle hits 180", then: "tell cooking owner, re-rank new-recipe speed"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Level Ladle stamp toward 180 if materials not reserved", stat: "cooking", gain_pct: null, unblocks: [cooking], source: "Toolbox", active_min: 2, wait_hr: null, cost: null, urgent: false}
# audit 2026-11-28: r1 Multitool 180 -> 210: Griffy 2026-04-23 kD7KZ5zX6Ss 00:09:40 (one of the strongest stamps, esp. exalted); Griffy 2026-10-28 C2oiRVIpmq8 00:29:51 (exalt candidate). Ladle: no claim.
# audit 2026-11-28: r2-r3 total 11K / 13K: Griffy 2024-10-17 x4_MMA9sNO4 00:04:40 (15K total is a bingo square). Steps = my read.
# GAP: no creator claim on Ladle stamp target
```
<!-- GOAL:END -->

<!-- STAGES:START -->
```yaml
# T248 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: total stamp levels 10,533 (code sum, no single data path, so not a driver); rung 1 open; rung 4 (Crystallin exalted) DONE, Multitool also exalted
stages:
  - {stage: "Early W6", label: "Ladle + Multitool", note: "Ladle 160 -> 180 (feeds cooking), Multitool 180 -> 210 (one of the strongest stamps)", source: "Toolbox (ladder r1); Griffy 2026-04-23 Multitool", date: "2026-11-27",
     drivers: [{name: "Ladle Stamp level", data: "account.stamps.skills.38.level", target: 180}, {name: "Multitool Stamp level", data: "account.stamps.skills.45.level", target: 210}]}
  - {stage: "Mid W6", label: "Total stamp levels", note: "Total 11,000 then 13,000 without spending reserved materials; 15,000 total is a bingo square", source: "Toolbox (ladder r2-r3); Griffy 2024-10-17 (15K bingo)", date: "2026-11-27",
     drivers: []}
  - {stage: "Late W6", label: "Exalt the strongest stamps", note: "Crystalline exalted first, Multitool an exalt candidate; more exalts come from Compass Moons", source: "Griffy", date: "2026-10-28",
     drivers: [{name: "Crystallin exalted", data: "account.compass.exaltedStamps.misc.2"}, {name: "Multitool exalted", data: "account.compass.exaltedStamps.skills.45"}, {name: "Exalted Stamps left", data: "account.compass.remainingExaltedStamps"}]}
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
