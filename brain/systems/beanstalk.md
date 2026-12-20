---
name: beanstalk
description: Beanstalk: state, how it works, links, plan, today
---
# Beanstalk

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autiszemo
- Toolbox: world-6/beanstalk (guide L155)
- AutoReview: Beanstalk
- Planner: model/beanstalk.py
- Creator rows: 60
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 7 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder   # golden food -> account-wide food bonuses
goal: "Every golden food deposited to the next tier, Griffy's 5 first (Ham, Cheese, Grilled Cheese, Hamsters, Dumplings)"
coverage: sourced
ladder:
  - {tier: 1, target: "Every owned golden food at 10K deposited (account-wide)", source: "Griffy", date: "2026-11-07"}
  - {tier: 2, target: "Griffy's 5 to 100K (Ham, Cheese, Grilled Cheese, Hamsters, Dumplings)", source: "Griffy", date: "2026-04-23"}
  - {tier: 3, target: "Every golden food to 100K, then 1M", source: "Griffy", date: "2026-11-07"}
objective: {rung: 1, now: "35 slots: 2 at 1M tier, 10 at 100K, 2 at 10K, 21 at 0", target: "the 21 at 0 reach 10K", eta_days: null}
check: {cadence: daily, who: "Autiszemo", look_at: "beanstalkData tiers + AutoReview Beanstalk rows"}
buffs: []
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Stack golden food on one character (the active farmer) and deposit at 10K", stat: "golden food tier", gain_pct: null, unblocks: [], source: "Griffy 2026-11-07 __0_dvPFI_E 00:20:30", active_min: 5, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Golden Cake 1.90K -> 10K (Smithing)", stat: "tier 1", gain_pct: null, unblocks: [], source: "AutoReview", active_min: null, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Golden Peanut 10.9K -> 100K and Golden Bread 15.2K -> 100K (Smithing; Bread W3 Colo efficient / W5 Colo fast)", stat: "tier 2", gain_pct: null, unblocks: [], source: "AutoReview + Nocturne 2024-03-02 2sZ62Yvmod4", active_min: null, wait_hr: null, cost: null, urgent: false}
# Names of the 21 empty slots aren't mapped in the parser; some may be foods he doesn't own yet. Golden-food swap advice lives with golden food (Zack 2026-11-27).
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
# T250 queue 96 stages block. Stage tag per row = my read, lined up with the AutoReview Beanstalk tiers (no creator named stages); rows from the approved GOAL ladder above
# Tier read = account.sneaking.beanstalkData slot value: 0 none, 1 = 10K deposited, 2 = 100K, 3 = 1M. Slot -> food checked against runner upgrades.json beanstalk_<slot> names on the same save
# Save 20261220T1548: 17 foods in slots 0-16; 12 at 1M, Peanut/Bread/Cake/Taffy at 10K, Sugar Cookie at 0. Slots 17-34 are 0 and unnamed (not known if they are foods he owns), so not drivers
# Ladder r2 (Griffy's 5 to 100K) already passed: all 5 at 1M. GOAL objective line (2 at 1M, 10 at 100K, 21 at 0) does not match the save. Both flagged for spec review, ladder not changed
stages:
  - {stage: "Early W7", label: "Every owned food at 10K", note: "Stack golden food on the active farmer and deposit at 10K: the bonus goes account-wide. Only Golden Sugar Cookie is short", source: "Griffy 2026-11-07 __0_dvPFI_E 00:20:30", date: "2026-11-07",
     drivers: [{name: "Golden Sugar Cookie tier", data: "account.sneaking.beanstalkData.16", target: 1}]}
  - {stage: "Early W7", label: "Griffy's 5 to 100K", note: "Ham, Cheese, Grilled Cheese, Hampter Gummy Candy, Dumplings to 100K (ladder r2; already past it, all at 1M)", source: "Griffy 2026-04-23 kD7KZ5zX6Ss 00:54:36", date: "2026-04-23",
     drivers: [{name: "Golden Ham tier", data: "account.sneaking.beanstalkData.6", target: 2}, {name: "Golden Cheese tier", data: "account.sneaking.beanstalkData.9", target: 2},
               {name: "Golden Grilled Cheese Nomwich tier", data: "account.sneaking.beanstalkData.10", target: 2}, {name: "Golden Hampter Gummy Candy tier", data: "account.sneaking.beanstalkData.11", target: 2},
               {name: "Golden Dumpling tier", data: "account.sneaking.beanstalkData.13", target: 2}]}
  - {stage: "Mid W7", label: "Every food to 100K, then 1M", note: "Tiers go 10K -> 100K -> 1M for every golden food. Open: Peanut (mining), Bread (coins), Cake (drop rate), Saltwater Taffy (spelunking EXP)", source: "Griffy 2026-11-07 __0_dvPFI_E 00:20:46", date: "2026-11-07",
     drivers: [{name: "Golden Peanut tier", data: "account.sneaking.beanstalkData.0", target: 3}, {name: "Golden Bread tier", data: "account.sneaking.beanstalkData.7", target: 3},
               {name: "Golden Cake tier", data: "account.sneaking.beanstalkData.14", target: 3}, {name: "Golden Saltwater Taffy tier", data: "account.sneaking.beanstalkData.15", target: 3}]}
```
<!-- STAGES:END -->
