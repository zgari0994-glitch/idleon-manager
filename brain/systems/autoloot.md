---
name: autoloot
description: Autoloot: state, how it works, links, plan, today
---
# Autoloot

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: unassigned in jobs.yaml
- Toolbox: GAP: no Toolbox page mapped
- AutoReview: none (AutoReview does not rate it)
- Planner: NONE (nothing checks this yet)
- Creator rows: 0
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 9 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent   # owned, done
goal: "Autoloot owned (Griffy: the one pack to buy, S tier)"
coverage: sourced
ladder:
  - {tier: 1, target: "Autoloot owned", source: "Griffy", date: "2024-05-11"}   # 9svD4Cjleu4 00:13:54 (OLD); data serverVars.AutoLoot=1
objective: {rung: 1, now: "owned", target: "owned", eta_days: 0}
check: {cadence: weekly, who: "none", look_at: "nothing (done)"}
buffs: []   # done
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks: []
# Done. Only use: turn autoloot off when a quest needs a coin walked over (Griffy 2026-04-16 IEJEvG1RkPM 00:36:52).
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
# T259 queue 96 stages block. Stage tag = my read (no creator names a stage; Griffy calls it the one pack to buy, so it sits at the bottom of the scale); row from the approved GOAL ladder above
# Save 20261220T2226: serverVars.AutoLoot = 1 (the path the GOAL comment names)
# FLAGS for spec review (ladder not changed): r1 met; serverVars may be a server-side switch rather than proof of purchase and pulls can carry serverVars from an older save (model/data.py carried()), so ownership = my read; source is Griffy 2024-05, old
stages:
  - {stage: "Early W6", label: "Autoloot owned", note: "Ladder r1; only later use is turning it off for coin-walk quests (Griffy 2026-04-16)", source: "Griffy", date: "2024-05-11",
     drivers: [{name: "AutoLoot flag (serverVars)", data: "account.serverVars.AutoLoot", target: 1}]}
```
<!-- STAGES:END -->
