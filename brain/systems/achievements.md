---
name: achievements
description: Achievements: state, how it works, links, plan, today
---
# Achievements

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistopher
- Toolbox: task-board/achievements (guide L215)
- AutoReview: Achievements
- Planner: NONE (nothing checks this yet)
- Creator rows: 274
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 4 2026-11-27 (save 20261127T2212): not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Clear the open AutoReview achievements for respawn, divinity and shop bonuses"
coverage: partial   # audit 2026-11-28: r2 Pulse, r3 Griffy; r1 respawn pair = game data, order my_read
ladder:
  - {tier: 1, target: "W1 Two-Time Savior + W2 Two Desserts (5% respawn each)", source: "Toolbox", date: "2026-11-27"}
  - {tier: 2, target: "W5 Legendary Wormhole (+10% divinity pts)", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "W5 Sneaky Stealing + Perfect Trade Deal", source: "Toolbox", date: "2026-11-27"}
objective: {rung: 1, now: 0, target: 2, eta_days: null}
check: {cadence: weekly, who: "Autistopher", look_at: "AutoReview achievement list"}
buffs:
  - {source: "none (one-off unlocks)", world: 0, owned: null, now: null, next: null, owner: ""}
triggers:
  - {when: "Gaming Superbits unlocked", then: "achievements become major priority (Griffy 2026-10-16)"}
stall: {pulls_no_progress: 3, eta_over_days: 60}
tasks:
  - {kind: multiplier, do: "Do W1 Two-Time Savior and W2 Two Desserts", stat: "respawn", gain_pct: 5, unblocks: [], source: "Toolbox", active_min: null, wait_hr: null, cost: null, urgent: false}
# parser gives a flat 420 list; lookup shows no done/total count. Requirements per achievement not in data.
# audit 2026-11-28: r1 Two-Time Savior + Two Desserts: no creator claim on order; reward = game data (Toolbox), priority = my read.
# audit 2026-11-28: r2 Legendary Wormhole +10% divinity pts: Pulse 2026-11-09 HBSm_S8tUEY 00:10:44.
# audit 2026-11-28: r3 Sneaky Stealing: Griffy 2026-01-08 Rh_Oj08oB8A 00:21:32 (underground computer area); Griffy 2023-04-03 WsVRT090aPo 00:02:31 (run behind W5 merchant). Perfect Trade Deal: no claim.
# GAP: no creator order for W1/W2 respawn achievements or Perfect Trade Deal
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
# T249 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: 225 of 420 achievements done (count only, no single data path, so not a driver); r2 Legendary Wormhole DONE, r3 Sneaky Stealing DONE, Perfect Trade Deal open; r1 open
# Griffy 2026-10-16 trigger "achievements become major priority once Gaming Superbits unlock" is MET (35 superbits owned): flagged for spec review, ladder not changed
stages:
  - {stage: "Late W6", label: "Respawn pair", note: "W1 Two-Time Savior + W2 Two Desserts, 5% faster respawn each (order = my read, reward = game data)", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Two-Time Savior done", data: "account.achievements.44.completed"}, {name: "Two Desserts done", data: "account.achievements.109.completed"}]}
  - {stage: "Late W6", label: "Legendary Wormhole", note: "+10% Divinity points", source: "Pulse 2026-11-09 HBSm_S8tUEY 00:10:44", date: "2026-11-09",
     drivers: [{name: "Legendary Wormhole done", data: "account.achievements.304.completed"}]}
  - {stage: "Early W7", label: "W5 shop + sailing pair", note: "Sneaky Stealing (+25% town shop capacity; run behind the W5 merchant / underground computer area) + Perfect Trade Deal (+1 sailing treasure per chest, no creator claim)", source: "Griffy 2026-01-08 Rh_Oj08oB8A 00:21:32", date: "2026-01-08",
     drivers: [{name: "Sneaky Stealing done", data: "account.achievements.306.completed"}, {name: "Perfect Trade Deal done", data: "account.achievements.300.completed"}]}
```
<!-- STAGES:END -->
